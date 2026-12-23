#!/usr/bin/env python3
"""Consistency audit for the metanorma-learn/course repository.

Every failure names the file and the failing item. Exit 1 on any issue;
warnings are reported but do not fail the run.

Checks:
  1. manifest.json against the MOTC module sources, for every track: module
     set and numbering, titles, durations, unit ids and numbering, unit titles
     and minutes, knowledge checks (item count, four options, exactly one
     answer), labs, module outcomes and per-unit capability IDs.
  2. capability-map.yml: unit references, weights, duplicate mappings, unit
     coverage, and blueprint domain/weight agreement.
  3. Deliveries: both CIE programmes (module sources and outline tables) and
     both IHO programmes (outlines against the shared MOTC sources), including
     the outline totals.
  4. Practice question sets: declared item count, four options, exactly one
     check-marked answer, domain codes, blueprint domain coverage, and the
     answer distribution (reported, never a failure).
  5. Credentials: the OB3 achievements and the registry entries, the latter
     against registry.schema.json with a minimal JSON Schema subset (no
     network), plus the credential ↔ registry cross-checks.
  6. Labs: fixture files, the pinned sha256 of the conversion corpus, and the
     lab template repository.
  7. Links: link:/xref:/image:/include: targets, <<anchor>> references and the
     shape of external http(s) URLs (syntax only, no network access).
  8. JSON and YAML files parse.

Usage: python3 scripts/audit.py      (exit 1 on any issue)
"""
import hashlib
import importlib.util
import json
import pathlib
import re
import sys
from urllib.parse import urlsplit

ROOT = pathlib.Path(__file__).resolve().parent.parent
issues = []
warnings = []
stats = []

# Practice-set blueprint domains known to be uncovered, with the issue that
# fills each gap. A gap not listed here is a failure.
KNOWN_PRACTICE_GAPS = {("mnca", "D9"): "#59"}

# The break-fix corpus is defective by design: its references are not checked.
DEFECT_FIXTURES = ("labs/fixtures/mnca-broken", "deliveries/cie/fixtures/cie-note-broken")

KC_ITEMS = 5           # knowledge-check items per module
KC_OPTIONS = 4         # options per knowledge-check item
PRACTICE_OPTIONS = 4   # options per practice question


def issue(msg):
    issues.append(msg)


def warn(msg):
    warnings.append(msg)


def info(msg):
    stats.append(msg)


def rel(p):
    return str(p.relative_to(ROOT)) if isinstance(p, pathlib.Path) else str(p)


def read(p):
    return (ROOT / p).read_text(errors="ignore")


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def num(s):
    """Leading integer of a header value or a table cell ("90 min" -> 90)."""
    m = re.search(r"\d+", str(s))
    return int(m.group(0)) if m else 0


def load_yaml(path):
    """A parsed YAML file, or None when it cannot be read or parsed."""
    try:
        import yaml  # PyYAML: already a dependency of this audit and of CI
    except ImportError:
        warn(f"{rel(path)}: PyYAML is not installed, file not parsed")
        return None
    try:
        return yaml.safe_load(read(path))
    except Exception as e:
        issue(f"{rel(path)}: invalid YAML — {e}")
        return None


def as_mapping(value, path):
    """A YAML document that must be a mapping, else None (already reported)."""
    if isinstance(value, dict):
        return value
    if value is not None:
        issue(f"{rel(path)}: expected a mapping, got {type(value).__name__}")
    return None


# --- AsciiDoc parsing -------------------------------------------------------

FENCE_RE = re.compile(r"^(\.\.\.\.|////|----|====|\+\+\+\+|```\w*|\*\*\*\*|____|--)\s*$")


def blank_fences(text):
    """Blank delimited blocks (listings, source, comments): quoted content."""
    out = []
    fence = None
    for line in text.split("\n"):
        m = FENCE_RE.match(line)
        if m:
            fence = None if fence == m.group(1) else (fence or m.group(1))
            out.append("")
            continue
        out.append("" if fence else line)
    return "\n".join(out)


def blank_code(text):
    """Quoted content and inline code: markup that is not a live reference."""
    text = re.sub(r"`[^`\n]*`", "", blank_fences(text))
    return re.sub(r"(?m)^//.*$", "", text)


def attributes(text):
    """Document-header attributes (:key: value), before the first body line."""
    lines = text.split("\n")
    attrs = {}
    for line in lines[1:] if lines and lines[0].startswith("=") else lines:
        if not line.strip() or line.startswith("//"):
            continue
        m = re.match(r"^:([^:\s]+):\s*(.*)$", line)
        if not m:
            break
        attrs[m.group(1)] = m.group(2).strip()
    return attrs


def h2_section(text, pattern):
    """Lines of the `== ` section whose heading matches *pattern*."""
    out, taking = [], False
    for line in blank_fences(text).split("\n"):
        if re.match(r"^== ", line):
            if taking:
                break
            taking = bool(re.search(pattern, line))
            continue
        if taking:
            out.append(line)
    return out


def bullets(lines):
    """`* item` bullets of a section, continuation lines joined."""
    out = []
    for line in lines:
        if re.match(r"^\* ", line):
            out.append(line[2:].strip())
        elif out and line.strip() and line[:1] in (" ", "\t"):
            out[-1] = f"{out[-1]} {line.strip()}"
    return out


def parse_units(lines):
    """`=== Unit m.n — title` headings and their lesson minutes."""
    units, cur = [], None
    for line in lines:
        m = re.match(r"^=== Unit ([\d.]+)\s+—\s+(.*)$", line)
        if m:
            cur = {"id": m.group(1), "title": m.group(2).strip(), "minutes": None}
            units.append(cur)
            continue
        if re.match(r"^===? ", line):  # the next unit or section ends this one
            cur = None
            continue
        if cur and cur["minutes"] is None:
            # Same shape as build-manifest.mjs: the label text is free ("Lesson",
            # "Video lesson"), only the "*… — N min*" form matters.
            v = re.match(r"^\*[^*\n]+?\s+—\s+(\d+)\s+min\*$", line.strip())
            if v:
                cur["minutes"] = int(v.group(1))
    return units


def parse_knowledge_check(lines):
    """Knowledge-check items: `. *question*`, `* A. option`, `*Answer: X.*`."""
    items, cur = [], None
    for line in lines:
        q = re.match(r"^\.\s+(.*)$", line)
        if q:
            cur = {"question": re.sub(r"^\*|\*$", "", q.group(1)).strip(),
                   "options": [], "letters": [], "answer": None, "answers": 0}
            items.append(cur)
            continue
        if cur is None:
            continue
        o = re.match(r"^\*\s+([A-Z])\.\s+(.*)$", line)
        if o:
            cur["letters"].append(o.group(1))
            cur["options"].append(o.group(2).strip())
            continue
        a = re.match(r"^\*Answer:\s+([A-Z])\.\*", line)
        if a:
            cur["answers"] += 1
            cur["answer"] = cur["answer"] or a.group(1)
    return items


def parse_labs(text):
    """`== Lab N — title` sections."""
    labs = []
    for heading in re.findall(r"^== (Lab.*)$", blank_fences(text), re.M):
        m = re.match(r"^Lab\s+([\w-]+)", heading.strip())
        labs.append({"id": m.group(1) if m else None, "title": heading.strip()})
    return labs


def parse_module(path):
    """One module source: header, units, knowledge check, labs, outcomes."""
    text = read(path)
    return {"path": path,
            "attrs": attributes(text),
            "title_line": text.split("\n")[0].removeprefix("= ").strip(),
            "units": parse_units(h2_section(text, r"^== Units\b")),
            "knowledge_check": parse_knowledge_check(h2_section(text, r"^== Knowledge check\b")),
            "labs": parse_labs(text),
            "outcomes": bullets(h2_section(text, r"^== Module outcomes\b"))}


def module_number(src):
    m = re.search(r"Module (\d+)", src["title_line"])
    return int(m.group(1)) if m else num(src["path"].stem)


def measure(src):
    """What an outline or the manifest states about a module."""
    return {"duration": num(src["attrs"].get("duration", "")),
            "video": sum(u["minutes"] or 0 for u in src["units"]),
            "units": len(src["units"]),
            "labs": [l["id"] for l in src["labs"]],
            "kc": len(src["knowledge_check"])}


def check_module(src, kc_items=KC_ITEMS):
    """Structural checks shared by the MOTC tracks and the CIE programmes."""
    where = rel(src["path"])
    attrs = src["attrs"]
    n = module_number(src)
    got = measure(src)

    if not src["units"]:
        issue(f"{where}: no `=== Unit` heading")
    for i, u in enumerate(src["units"], 1):
        if u["id"] != f"{n}.{i}":
            issue(f"{where}: unit id {u['id']} out of sequence (expected {n}.{i})")
        if not u["title"]:
            issue(f"{where}: unit {u['id']} has no title")
        if not u["minutes"]:
            issue(f"{where}: unit {u['id']} states no lesson minutes")
    if "units" in attrs and num(attrs["units"]) != got["units"]:
        issue(f"{where}: :units: {attrs['units']} != {got['units']} unit headings")

    if not got["duration"]:
        issue(f"{where}: no :duration:")
    elif got["video"] > got["duration"]:
        issue(f"{where}: unit minutes {got['video']} exceed :duration: {got['duration']}")

    kc = src["knowledge_check"]
    if len(kc) != kc_items:
        issue(f"{where}: {len(kc)} knowledge-check items (expected {kc_items})")
    for i, k in enumerate(kc, 1):
        if len(k["options"]) != KC_OPTIONS:
            issue(f"{where}: knowledge check {i} has {len(k['options'])} options "
                  f"(expected {KC_OPTIONS})")
        if k["letters"] != list("ABCD"[:len(k["letters"])]):
            issue(f"{where}: knowledge check {i} option letters {k['letters']} out of order")
        if k["answers"] != 1:
            issue(f"{where}: knowledge check {i} has {k['answers']} answer lines (expected 1)")
        elif k["answer"] not in k["letters"]:
            issue(f"{where}: knowledge check {i} answer {k['answer']} is not one of its options")

    if not got["labs"]:
        issue(f"{where}: no `== Lab` section")
    lab_attr = attrs.get("lab")
    if lab_attr:
        m = re.match(r"Lab\s+([\w-]+)", lab_attr)
        if not m or m.group(1) not in got["labs"]:
            issue(f"{where}: :lab: {lab_attr} matches no lab section {got['labs']}")
    kc_attr = attrs.get("knowledge-check")
    if kc_attr and num(kc_attr) != n:
        issue(f"{where}: :knowledge-check: {kc_attr} is not module {n}")

    if not src["outcomes"]:
        issue(f"{where}: no `== Module outcomes` bullets")
    return got


# --- 1. manifest.json against the MOTC sources ------------------------------

def check_manifest(cap_index):
    manifest = json.loads(read("manifest.json"))
    units = {}  # "track/m.n" -> manifest unit

    for track in manifest["tracks"]:
        tid = track["id"]
        files = sorted((ROOT / "motc" / tid).glob("module-*.adoc"),
                       key=lambda p: num(p.stem))
        sources = {f"motc/{tid}/{f.name}": parse_module(f) for f in files}
        if not sources:
            issue(f"manifest.json: track {tid} has no module sources")
        if [m["source"] for m in track["modules"]] != list(sources):
            issue(f"manifest.json: track {tid} modules {[m['source'] for m in track['modules']]} "
                  f"!= the sources {list(sources)}")

        for i, mod in enumerate(track["modules"], 1):
            src = sources.get(mod["source"])
            if not src:
                issue(f'manifest.json: {mod["id"]} source {mod["source"]} not found')
                continue
            where = rel(src["path"])
            got = check_module(src)
            if mod["number"] != i:
                issue(f"manifest.json: {mod['id']} is module {mod['number']}, position {i}")
            title = re.sub(r"^MOTC — .*? — Module \d+ — ", "", src["title_line"])
            if mod["title"] != title:
                issue(f"{where}: module title {title!r} != manifest {mod['title']!r}")
            if mod["duration_min"] != got["duration"]:
                issue(f"{where}: :duration: {got['duration']} != manifest "
                      f"duration_min {mod['duration_min']}")
            if bool(mod.get("start")) != (src["attrs"].get("start") == "true"):
                issue(f"{where}: :start: does not match the manifest")

            if [u["id"] for u in mod["units"]] != [u["id"] for u in src["units"]]:
                issue(f"{where}: unit ids {[u['id'] for u in mod['units']]} != the source "
                      f"{[u['id'] for u in src['units']]}")
            for mu, su in zip(mod["units"], src["units"]):
                key = f"{tid}/{su['id']}"
                units[key] = mu
                if norm(mu["title"]) != norm(su["title"]):
                    issue(f"{where}: unit {su['id']} title {mu['title']!r} != the source")
                if mu.get("minutes") != su["minutes"]:
                    issue(f"{where}: unit {su['id']} minutes {mu.get('minutes')} != the source "
                          f"{su['minutes']}")
                caps = mu.get("capabilities")
                if caps is None:
                    issue(f"manifest.json: {key} carries no capability IDs")
                elif sorted(caps) != cap_index.get(key, []):
                    issue(f"manifest.json: {key} capability IDs {caps} != capability-map.yml "
                          f"{cap_index.get(key, [])}")

            if len(mod["knowledge_check"]) != got["kc"]:
                issue(f"{where}: {got['kc']} knowledge-check items in the source, "
                      f"{len(mod['knowledge_check'])} in the manifest")
            for j, (mk, sk) in enumerate(zip(mod["knowledge_check"], src["knowledge_check"]), 1):
                if norm(mk["question"]) != norm(sk["question"]) or mk["answer"] != sk["answer"]:
                    issue(f"{where}: knowledge check {j} does not match the manifest entry")
                if [norm(o) for o in mk["options"]] != [norm(o) for o in sk["options"]]:
                    issue(f"{where}: knowledge check {j} options do not match the manifest entry")

            if [l["id"] for l in mod["labs"]] != got["labs"]:
                issue(f"{where}: labs {[l['id'] for l in mod['labs']]} != the source {got['labs']}")
            if not mod["labs"]:
                issue(f"manifest.json: {mod['id']} carries no labs")
            if not mod.get("outcomes"):
                issue(f"manifest.json: {mod['id']} carries no module outcomes")
            elif [norm(o) for o in mod["outcomes"]] != [norm(o) for o in src["outcomes"]]:
                issue(f"{where}: module outcomes do not match the manifest entry")

    modules = sum(len(t["modules"]) for t in manifest["tracks"])
    capabilities = sum(len(u.get("capabilities") or [])
                       for t in manifest["tracks"] for m in t["modules"] for u in m["units"])
    info(f"manifest: {len(manifest['tracks'])} tracks, {modules} modules, {len(units)} units, "
         f"{capabilities} capability mappings")
    return manifest, units


# --- 2. capability map -----------------------------------------------------

def load_capability_map():
    return as_mapping(load_yaml(ROOT / "capability-map.yml"), ROOT / "capability-map.yml")


def capability_index(cap):
    """unit id -> sorted capability IDs, from the credential domains."""
    idx = {}
    for cred, c in (cap.get("credentials") or {}).items():
        for dom, d in (c.get("domains") or {}).items():
            for u in d.get("units") or []:
                idx.setdefault(u, []).append(f"{cred}/{dom}")
    return {u: sorted(v) for u, v in idx.items()}


def check_capability_map(cap, units):
    if cap is None:
        return
    seen = {}
    for name, cred in (cap.get("credentials") or {}).items():
        domains = cred.get("domains") or {}
        weight = sum(d.get("weight", 0) for d in domains.values())
        if weight != 100:
            issue(f"capability-map.yml: {name} domain weights sum to {weight}, not 100")
        for code, d in domains.items():
            if not d.get("units"):
                issue(f"capability-map.yml: {name}/{code} maps no units")
            for u in d.get("units") or []:
                seen.setdefault(u, []).append(f"{name}/{code}")
                if u not in units:
                    issue(f"capability-map.yml: {name}/{code} names unknown unit {u}")
        blueprint = ROOT / "certifications" / name.lower() / "blueprint.md"
        if not blueprint.exists():
            issue(f"capability-map.yml: {name} has no blueprint at {rel(blueprint)}")
            continue
        table = {code: int(weight) for code, weight in
                 re.findall(r"^\| (\d+) \| [^|]+ \| (\d+)% \|$", read(blueprint), re.M)}
        mapped = {code.lstrip("D"): d.get("weight", 0) for code, d in domains.items()}
        if table != mapped:
            issue(f"capability-map.yml: {name} domains/weights {mapped} != {rel(blueprint)} {table}")

    for u, where in seen.items():
        if len(where) > 1:
            issue(f"capability-map.yml: unit {u} is mapped more than once ({where})")

    supporting = {u for v in (cap.get("supporting_units") or {}).values() for u in v}
    for u in sorted(supporting - set(units)):
        issue(f"capability-map.yml: supporting unit {u} is not in the manifest")
    # every unit is mapped to a blueprint domain, listed as supporting, or on
    # the editorial track (delivery-specific, intentionally unmapped)
    for u in sorted(set(units) - set(seen) - supporting):
        if not u.startswith("editorial/"):
            issue(f"capability-map.yml: unit {u} is in no domain and not a supporting unit")


# --- 3. deliveries ---------------------------------------------------------

def outline_tables(path):
    """The `|===` tables of an outline, as rows of cells."""
    rows, block = [], None
    for line in read(path).split("\n"):
        if line.strip() == "|===":
            if block is None:
                block = []
            else:
                rows.append(block)
                block = None
            continue
        if block is not None and line.strip().startswith("|"):
            block.append([c.strip() for c in line.strip().strip("|").split("|")])
    return [r for r in rows if r]


def check_outline(path, sources):
    """Delivery outline against its module sources: rows, totals, length."""
    where = rel(path)
    tables = [t for t in outline_tables(path) if "Module" in t[0] and "Units" in t[0]]
    if not tables:
        issue(f"{where}: no `Module | Duration | Units` structure table")
        return
    table = tables[0]
    head = table[0]
    if not all(name in head for name in ("Duration", "Units", "Lab", "Knowledge check")):
        issue(f"{where}: the structure table lacks a column: {head}")
        return
    col = {name: head.index(name) for name in ("Duration", "Units", "Lab", "Knowledge check")}

    rows = [r for r in table[1:] if not r[0].startswith("*Total*")]
    total = next((r for r in table[1:] if r[0].startswith("*Total*")), None)
    if len(rows) != len(sources):
        issue(f"{where}: {len(rows)} module rows for {len(sources)} module sources")
    if total is None:
        issue(f"{where}: the structure table has no Total row")

    sum_min = sum_units = 0
    measured = [measure(src) for src in sources]
    for row, src, got in zip(rows, sources, measured):
        n = module_number(src)
        if num(row[0]) != n:
            issue(f"{where}: row {row[0]!r} is not module {n}")
        if num(row[col["Units"]]) != got["units"]:
            issue(f"{where}: module {n} claims {row[col['Units']]} units, "
                  f"{rel(src['path'])} has {got['units']}")
        if num(row[col["Duration"]]) != got["duration"]:
            issue(f"{where}: module {n} claims {row[col['Duration']]}, "
                  f"{rel(src['path'])} states {got['duration']} min")
        labs = re.findall(r"\d\w*", row[col["Lab"]])
        if sorted(labs) != sorted(str(l) for l in got["labs"]):
            issue(f"{where}: module {n} claims labs {labs}, "
                  f"{rel(src['path'])} has {got['labs']}")
        if num(row[col["Knowledge check"]]) != n:
            issue(f"{where}: module {n} claims {row[col['Knowledge check']]}")
        sum_min += got["duration"]
        sum_units += got["units"]

    if total is not None:
        want = {"Units": sum_units,
                "Lab": sum(len(got["labs"]) for got in measured),
                "Knowledge check": sum(1 for got in measured if got["kc"])}
        for name, expected in want.items():
            cell = total[col[name]] if col[name] < len(total) else ""
            if num(cell) != expected:
                issue(f"{where}: Total {name.lower()} {cell!r} != {expected}")
        hours = num(total[col["Duration"]])
        if abs(hours - sum_min / 60) > 0.5:
            issue(f"{where}: Total duration {total[col['Duration']]!r} != {sum_min / 60:.1f} h")

    length = re.search(r"^\|Length \| (.+)$", read(path), re.M)
    if not length:
        issue(f"{where}: no `|Length |` row in the programme-at-a-glance table")
        return
    claim = length.group(1)
    for pattern, expected, what in ((r"(\d+) modules?", len(sources), "modules"),
                                    (r"(\d+) units?", sum_units, "units"),
                                    (r"about (\d+) hours?", round(sum_min / 60), "hours")):
        found = re.search(pattern, claim)
        if not found:
            issue(f"{where}: the Length row states no {what}: {claim!r}")
        elif int(found.group(1)) != expected:
            issue(f"{where}: the Length row claims {found.group(0)}, the sources give "
                  f"{expected} {what}")


def check_cie_deliveries():
    for prog in (1, 2):
        pdir = ROOT / "deliveries" / "cie" / f"programme-{prog}"
        files = sorted(pdir.glob("module-*.adoc"), key=lambda p: num(p.stem))
        numbers = [num(f.stem) for f in files]
        if numbers != list(range(1, len(files) + 1)):
            issue(f"deliveries/cie/programme-{prog}: module files are numbered {numbers}")
        if not files:
            issue(f"deliveries/cie/programme-{prog}: no module sources")
            continue
        sources = [parse_module(f) for f in files]
        for src in sources:
            check_module(src)
        outline = pdir / "outline.adoc"
        if not outline.exists():
            issue(f"deliveries/cie/programme-{prog}: no outline.adoc")
            continue
        check_outline(outline, sources)


def check_iho_deliveries():
    """The IHO programmes have no sources of their own: they render MOTC modules."""
    for prog in (1, 2):
        path = ROOT / "deliveries" / "iho" / f"programme-{prog}" / "outline.adoc"
        if not path.exists():
            issue(f"deliveries/iho/programme-{prog}: no outline.adoc")
            continue
        linked = re.findall(r"link:([^\[\s]*motc/[\w-]+/module-\d+\.adoc)\[", read(path))
        if not linked:
            issue(f"{rel(path)}: links no MOTC module source")
            continue
        found = []
        for link in linked:
            target = (path.parent / link).resolve()
            if target.exists():
                found.append(parse_module(target))
            else:
                issue(f"{rel(path)}: module source {link} not found")
        check_outline(path, found)


# --- 4. practice question sets ---------------------------------------------

def parse_practice(path):
    """One practice set: `## Dn — domain`, `**Qn.**`, `- a) option ✓`."""
    text = read(path)
    declared = re.search(r"\((\d+) items?\)", text.split("\n")[0])
    questions, cur, dom = [], None, None
    for line in text.split("\n"):
        d = re.match(r"^## (D\d+) — ", line)
        if d:
            dom = d.group(1)
            continue
        q = re.match(r"^\*\*Q(\d+)\.\*\*", line)
        if q:
            cur = {"n": int(q.group(1)), "domain": dom, "options": [], "letters": []}
            questions.append(cur)
            continue
        o = re.match(r"^- ([a-z])\) (.*)$", line)
        if o and cur is not None:
            cur["letters"].append(o.group(1))
            cur["options"].append(o.group(2))
            continue
        if cur is not None and line[:1] in (" ", "\t") and line.strip() and cur["options"]:
            cur["options"][-1] += " " + line.strip()  # a wrapped option line
    for q in questions:
        q["answer"] = [l for l, o in zip(q["letters"], q["options"]) if "✓" in o]
    domains = dict(re.findall(r"^## (D\d+) — (.+)$", text, re.M))
    return {"path": path, "declared": int(declared.group(1)) if declared else None,
            "domains": domains, "questions": questions}


def check_practice_sets(cap):
    for path in sorted((ROOT / "certifications").glob("*/practice-questions.md")):
        cred = path.parent.name
        where = rel(path)
        ps = parse_practice(path)
        qs = ps["questions"]

        if ps["declared"] is None:
            issue(f"{where}: the title states no item count")
        elif ps["declared"] != len(qs):
            issue(f"{where}: the title claims {ps['declared']} items, found {len(qs)}")
        if [q["n"] for q in qs] != list(range(1, len(qs) + 1)):
            issue(f"{where}: question numbers {[q['n'] for q in qs]} are not 1..{len(qs)}")
        if not qs:
            issue(f"{where}: no questions")
            continue

        for q in qs:
            if len(q["options"]) != PRACTICE_OPTIONS:
                issue(f"{where}: Q{q['n']} has {len(q['options'])} options "
                      f"(expected {PRACTICE_OPTIONS})")
            if q["letters"] != list("abcd"[:len(q["letters"])]):
                issue(f"{where}: Q{q['n']} option letters {q['letters']} out of order")
            if len(q["answer"]) != 1:
                issue(f"{where}: Q{q['n']} has {len(q['answer'])} check-marked answers "
                      f"(expected 1)")
            if not q["domain"]:
                issue(f"{where}: Q{q['n']} sits under no `## Dn — ` domain heading")

        known = ((cap or {}).get("credentials") or {}).get(cred.upper(), {}).get("domains") or {}
        if not known:
            warn(f"{where}: {cred.upper()} has no entry in capability-map.yml, "
                 f"its domains are unchecked")
        for code in ps["domains"]:
            if known and code not in known:
                issue(f"{where}: domain {code} is not in capability-map.yml for {cred.upper()}")
            if not any(q["domain"] == code for q in qs):
                issue(f"{where}: the domain {code} heading has no questions")

        gaps = [code for code in known if code not in ps["domains"]]
        for code in gaps:
            gap = KNOWN_PRACTICE_GAPS.get((cred, code))
            if gap:
                warn(f"{where}: blueprint domain {code} has no practice items yet "
                     f"(known gap, {gap})")
            else:
                issue(f"{where}: blueprint domain {code} has no practice items")

        dist = {}
        for q in qs:
            letter = q["answer"][0] if q["answer"] else "-"
            dist[letter] = dist.get(letter, 0) + 1
        info(f"practice {cred}: {len(qs)} items over {len(ps['domains'])} domains, "
             f"answers {dict(sorted(dist.items()))}")


# --- 5. credentials --------------------------------------------------------

def load_script(name):
    """Import a sibling script (its name has a dash, so not a plain import)."""
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"),
                                                  ROOT / "scripts" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    bytecode = sys.dont_write_bytecode
    sys.dont_write_bytecode = True  # an audit leaves no __pycache__ behind
    try:
        spec.loader.exec_module(mod)
    finally:
        sys.dont_write_bytecode = bytecode
    return mod


# The shape of an OB3 achievement definition (credentials/ob3/*.json).
# registry.schema.json describes registry entries — a different object.
OB3_SCHEMA = {
    "type": "object",
    "required": ["@context", "id", "type", "name", "achievementType", "creator", "criteria"],
    "properties": {
        "@context": {"type": "array", "minItems": 2, "items": {"type": "string", "format": "uri"}},
        "id": {"type": "string", "pattern": r"^https://learn\.metanorma\.org/achievements/[a-z]+$"},
        "type": {"type": "array", "items": {"type": "string"}},
        "name": {"type": "string", "minLength": 3},
        "description": {"type": "string", "minLength": 3},
        "achievementType": {"type": "string"},
        "creator": {"type": "object", "required": ["id", "name"],
                     "properties": {"id": {"type": "string", "format": "uri"},
                                    "name": {"type": "string"}}},
        "criteria": {"type": "object", "required": ["narrative"],
                     "properties": {"narrative": {"type": "string", "minLength": 10}}},
        "tag": {"type": "array", "items": {"type": "string"}},
        "alignment": {"type": "array", "items": {
            "type": "object",
            "required": ["targetName", "targetUrl", "targetDescription"],
            "properties": {"targetName": {"type": "string"},
                           "targetUrl": {"type": "string", "format": "uri"},
                           "targetDescription": {"type": "string"}}}},
    },
}


def check_credentials(vc):
    schema = json.loads(read("credentials/registry.schema.json"))
    achievements = sorted((ROOT / "credentials" / "ob3").glob("*.json"))
    if not achievements:
        issue("credentials/ob3: no achievement definitions")

    for path in achievements:
        where = rel(path)
        data = json.loads(path.read_text())
        issue_errors(vc.validate_json_schema(OB3_SCHEMA, data, where))
        code = path.stem.removeprefix("achievement-")
        if not data.get("id", "").endswith(f"/{code}"):
            issue(f"{where}: id {data.get('id')} does not match the file name")
        if code.upper() not in data.get("tag", []):
            issue(f"{where}: the tag list {data.get('tag')} lacks {code.upper()}")
        for alignment in data.get("alignment", []):
            m = re.search(r"/blob/main/(\S+)$", alignment.get("targetUrl", ""))
            if m and not (ROOT / m.group(1)).exists():
                issue(f"{where}: an alignment targets {m.group(1)}, which is not in this repository")
        if not (ROOT / "certifications" / code / "blueprint.md").exists():
            issue(f"{where}: no blueprint at certifications/{code}/blueprint.md")

    # a credential and its registry entry: check_credential() validates the
    # entry against the schema too, so those entries are not reported twice
    paired = set()
    for path in sorted((ROOT / "credentials" / "examples").glob("*credential*.json")):
        entry = path.with_name(path.name.replace("credential", "registry-entry"))
        if entry.exists():
            paired.add(entry)
        issue_errors(vc.check_credential(path, entry if entry.exists() else None))

    entries = sorted((ROOT / "credentials").glob("**/*registry-entry*.json"))
    if not entries:
        issue("credentials: no registry entry to check against registry.schema.json")
    for path in entries:
        data = json.loads(path.read_text())
        if path not in paired:  # already validated with its credential
            issue_errors(vc.validate_json_schema(schema, data, rel(path)))
        achievement = str(data.get("achievement", "")).rsplit("/", 1)[-1]
        if achievement and not (ROOT / "credentials" / "ob3" / f"achievement-{achievement}.json").exists():
            issue(f"{rel(path)}: achievement {data.get('achievement')} has no definition "
                  f"in credentials/ob3/")


def issue_errors(errors):
    for err in errors or []:
        issue(err)


# --- 6. labs ---------------------------------------------------------------

FIXTURES = ["labs/fixtures/mnca-doc/README.adoc",
            "labs/fixtures/mnca-broken/README.adoc",
            "labs/fixtures/legacy-draft.docx",
            "labs/fixtures/generate-fixture-b.py"]

TEMPLATE_FILES = [".devcontainer/devcontainer.json",
                  ".github/workflows/grade.yml",
                  "metanorma.yml",
                  "sources/document.adoc",
                  "README.adoc"]


def check_fixtures():
    for fx in FIXTURES:
        if not (ROOT / fx).exists():
            issue(f"fixture missing: {fx}")

    # checksum-pinned fixture binaries (certifications/<cred>/fixtures.md)
    pins = 0
    for doc in sorted((ROOT / "certifications").glob("*/fixtures.md")):
        for line in read(doc).split("\n"):
            digest = re.search(r"\b([0-9a-f]{64})\b", line)
            if not digest:
                continue
            target = re.search(r"`(labs/[\w./-]+)`", line)
            if not target:
                issue(f"{rel(doc)}: a pinned sha256 with no fixture path: {line.strip()[:60]}")
                continue
            pins += 1
            path = ROOT / target.group(1)
            if not path.exists():
                issue(f"{rel(doc)}: the pinned fixture {target.group(1)} is missing")
                continue
            actual = hashlib.sha256(path.read_bytes()).hexdigest()
            if actual != digest.group(1):
                issue(f"{rel(doc)}: {target.group(1)} sha256 {actual} != the pinned "
                      f"{digest.group(1)}")
    if not pins:
        issue("certifications/*/fixtures.md: no fixture sha256 is pinned")


def check_lab_template():
    template = ROOT / "labs" / "template"
    for f in TEMPLATE_FILES:
        if not (template / f).exists():
            issue(f"labs/template: missing {f}")

    doc = template / "sources" / "document.adoc"
    if doc.exists():
        text = doc.read_text()
        attrs = attributes(text)
        if not text.startswith("= "):
            issue(f"{rel(doc)}: no document title (`= …`) on the first line")
        for key in ("mn-document-class", "docnumber", "doctype", "language"):
            if key not in attrs:
                issue(f"{rel(doc)}: the document header lacks :{key}:")
        if not re.search(r"^== ", blank_code(text), re.M):
            issue(f"{rel(doc)}: no `== ` clause")
        for anchor in re.findall(r"^\[\[([^\]]*)\]\]", blank_code(text), re.M):
            if not anchor.split(",")[0].strip():
                issue(f"{rel(doc)}: empty anchor [[{anchor}]]")

    coll = template / "metanorma.yml"
    if coll.exists():
        cfg = as_mapping(load_yaml(coll), coll)
        if cfg:
            builds = ((cfg.get("metanorma") or {}).get("collection") or {}).get("build") or []
            if not builds:
                issue(f"{rel(coll)}: no metanorma.collection.build entry")
            for src in builds:
                if not (coll.parent / src).exists():
                    issue(f"{rel(coll)}: the build entry {src} does not exist")

    devcontainer = template / ".devcontainer" / "devcontainer.json"
    if devcontainer.exists():
        cfg = json.loads(devcontainer.read_text())
        if not (cfg.get("image") or cfg.get("build")):
            issue(f"{rel(devcontainer)}: neither image nor build is set")

    grader = template / ".github" / "workflows" / "grade.yml"
    if grader.exists():
        wf = as_mapping(load_yaml(grader), grader)
        if not wf:
            return
        if not wf.get("jobs"):
            issue(f"{rel(grader)}: no jobs")
        if "on" not in wf and True not in wf:  # PyYAML reads a bare `on:` as True
            issue(f"{rel(grader)}: no trigger (`on:`)")
        for name, job in (wf.get("jobs") or {}).items():
            if not (job or {}).get("steps"):
                issue(f"{rel(grader)}: the job {name} has no steps")


# --- 7. links --------------------------------------------------------------

MACRO_RE = re.compile(r"\b(?:link|xref|image|include)(:{1,2})([^\[\s]+)\[")
ANCHOR_RE = re.compile(r"<<([^<>,\]]+)(?:,[^<>]*)?>>")
MD_LINK_RE = re.compile(r"\]\(([^)\s]+)\)")  # a markdown [text](target)
URL_RE = re.compile(r"https?://[^\s<>\"'`]+")

# A target with one of these is a path; a bare word is an in-document anchor.
PATH_EXT = (".adoc", ".md", ".yml", ".yaml", ".json", ".png", ".svg", ".jpg", ".jpeg",
            ".gif", ".pdf", ".docx", ".py", ".rb", ".js", ".mjs", ".html", ".css",
            ".xml", ".txt", ".sh")
TEXT_EXT = (".adoc", ".md", ".yml", ".yaml", ".json")


def markup_files():
    return sorted(p for p in ROOT.glob("**/*")
                  if p.is_file() and p.suffix in (".adoc", ".md") and "node_modules" not in p.parts)


DOCUMENT_FILES = {}  # include graph, both directions: a document's anchor scope


def document_scope(path):
    """The files of one document: *path*, what it includes, and its includers.

    An anchor is valid anywhere in the document, so a section file resolves
    against its siblings through the entry file that includes them.
    """
    if not DOCUMENT_FILES:
        for p in markup_files():
            for m in MACRO_RE.finditer(p.read_text(errors="ignore")):
                if m.group(1) == "::" and m.group(0).startswith("include"):
                    t = (p.parent / m.group(2)).resolve()
                    if t.is_file():
                        DOCUMENT_FILES.setdefault(p, set()).add(t)
                        DOCUMENT_FILES.setdefault(t, set()).add(p)
    scope, stack = set(), [path]
    while stack:
        cur = stack.pop()
        if cur in scope:
            continue
        scope.add(cur)
        stack.extend(DOCUMENT_FILES.get(cur, ()))
    return scope


def anchors_of(scope):
    ids = set()
    for p in scope:
        for a in re.findall(r"^\[\[([^\]]*)\]\]", p.read_text(errors="ignore"), re.M):
            if a.split(",")[0].strip():
                ids.add(a.split(",")[0].strip())
    return ids


def check_links():
    for path in markup_files():
        if rel(path).startswith(DEFECT_FIXTURES):
            continue  # the break-fix corpus is defective by design
        text = blank_code(path.read_text())
        imagesdir = attributes(path.read_text()).get("imagesdir")
        state = {}  # the document's anchors, resolved on first use

        def anchors():
            if "anchors" not in state:
                state["anchors"] = anchors_of(document_scope(path))
            return state["anchors"]

        targets = [(m.group(2), m.group(0).split(":")[0]) for m in MACRO_RE.finditer(text)]
        if path.suffix == ".md":
            targets += [(m.group(1), "link") for m in MD_LINK_RE.finditer(text)]
        for target, kind in targets:
            if target.startswith(("http://", "https://", "mailto:")):
                continue  # shape-checked below
            base, _, fragment = target.partition("#")
            if base and ("/" in base or base.endswith(PATH_EXT)):
                resolved = (path.parent / base).resolve()
                if kind == "image" and imagesdir and not base.startswith("/"):
                    resolved = (path.parent / imagesdir / base).resolve()
                if not resolved.exists():
                    issue(f"{rel(path)}: broken {kind} target {target}")
                elif fragment and resolved.is_file() and fragment not in anchors_of(document_scope(resolved)):
                    warn(f"{rel(path)}: the {kind} target {target} has no anchor [[{fragment}]]")
            elif base or fragment:
                name = base or fragment
                if name not in anchors():
                    warn(f"{rel(path)}: the {kind} target {target} is not an anchor in this document")

        for m in ANCHOR_RE.finditer(text):
            target = m.group(1).strip()
            if not target or "=" in target:
                continue  # a citation locality, resolved by the bibliography
            if target not in anchors():
                warn(f"{rel(path)}: the reference <<{target}>> has no anchor [[{target}]]")

    for path in sorted(p for p in ROOT.glob("**/*")
                       if p.is_file() and p.suffix in TEXT_EXT and "node_modules" not in p.parts):
        for m in URL_RE.finditer(path.read_text(errors="ignore")):
            url = m.group(0).rstrip(".,;:)")
            try:
                parts = urlsplit(url)
                host = parts.hostname or ""
            except ValueError as e:  # an invalid IPv6 URL, a bad port, …
                issue(f"{rel(path)}: malformed URL {url} ({e})")
                continue
            if parts.scheme not in ("http", "https") or not host:
                issue(f"{rel(path)}: malformed URL {url}")
            elif "." not in host and host != "localhost":
                issue(f"{rel(path)}: the URL {url} has no host name")
            elif any(c in url for c in " \\|{}^"):
                issue(f"{rel(path)}: the URL {url} contains a forbidden character")


# --- 8. data files ---------------------------------------------------------

def check_data_files():
    for path in sorted(ROOT.glob("**/*.json")):
        if "node_modules" in path.parts:
            continue
        try:
            json.loads(path.read_text())
        except Exception as e:
            issue(f"{rel(path)}: invalid JSON — {e}")
    for path in sorted(ROOT.glob("**/*.yml")) + sorted(ROOT.glob("**/*.yaml")):
        if "node_modules" in path.parts:
            continue
        load_yaml(path)


def main():
    cap = load_capability_map()
    manifest, units = check_manifest(capability_index(cap) if cap else {})
    check_capability_map(cap, units)
    check_cie_deliveries()
    check_iho_deliveries()
    check_practice_sets(cap)
    check_credentials(load_script("verify-credential"))
    check_fixtures()
    check_lab_template()
    check_links()
    check_data_files()

    for line in stats:
        print("  " + line)
    warnings[:] = list(dict.fromkeys(warnings))
    issues[:] = list(dict.fromkeys(issues))  # one report per problem
    if warnings:
        print(f"AUDIT: {len(warnings)} warning(s)")
        for x in warnings:
            print(" ~", x)
    if issues:
        print(f"AUDIT: {len(issues)} issue(s)")
        for x in issues:
            print(" -", x)
        sys.exit(1)
    kc = sum(len(m["knowledge_check"]) for t in manifest["tracks"] for m in t["modules"])
    print(f"AUDIT OK: {len(manifest['tracks'])} tracks, {len(units)} units, "
          f"{kc} knowledge-check items")


if __name__ == "__main__":
    main()
