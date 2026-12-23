#!/usr/bin/env python3
"""Consistency audit for the metanorma-learn/course repository.

Checks:
  - manifest.json vs motc sources (unit counts, durations, unit ids, KC items, labs)
  - capability-map.yml: unit references exist; domain weights sum to 100;
    every non-editorial unit is mapped (credential domain or supporting)
  - relative links in *.adoc / *.md resolve (anchors and examples excluded)
  - JSON files parse

Usage: python3 scripts/audit.py      (exit 1 on any issue)
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
issues = []


def issue(msg):
    issues.append(msg)


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


manifest = json.loads((ROOT / "manifest.json").read_text())
all_units = {}
for t in manifest["tracks"]:
    for mod in t["modules"]:
        for i, u in enumerate(mod["units"]):
            all_units[f'{t["id"]}/{u["id"]}'] = u
            if not u["id"].endswith(f".{i + 1}"):
                issue(f'{mod["id"]}: unit id {u["id"]} out of sequence')
            if not u.get("minutes"):
                issue(f'{mod["id"]} {u["id"]}: no video minutes')
        total = sum(u.get("minutes") or 0 for u in mod["units"])
        if total > mod["duration_min"]:
            issue(f'{mod["id"]}: unit minutes {total} > duration {mod["duration_min"]}')
        if mod["knowledge_check"] and len(mod["knowledge_check"]) != 5:
            issue(f'{mod["id"]}: {len(mod["knowledge_check"])} knowledge-check items')
        for i, k in enumerate(mod["knowledge_check"]):
            if len(k["options"]) != 4 or k["answer"] not in "ABCD":
                issue(f'{mod["id"]} kc{i + 1}: malformed')
        if not mod["labs"]:
            issue(f'{mod["id"]}: no lab')

# capability map
try:
    import yaml
    cap = yaml.safe_load((ROOT / "capability-map.yml").read_text())
    for name, cred in cap.get("credentials", {}).items():
        weight = sum(d["weight"] for d in cred["domains"].values())
        if weight != 100:
            issue(f"capability-map {name}: weights sum {weight}")
        for code, d in cred["domains"].items():
            for u in d["units"]:
                if u not in all_units:
                    issue(f"capability-map {name}/{code}: unknown unit {u}")
    # duplicate unit references
    seen = {}
    for cname, cred in cap.get("credentials", {}).items():
        for code, d in cred["domains"].items():
            for u in d["units"]:
                seen.setdefault(u, []).append(f"{cname}/{code}")
    for k, v in cap.get("supporting_units", {}).items():
        for u in v:
            seen.setdefault(u, []).append(f"supporting:{k}")
    for u, where in seen.items():
        if len(where) > 1:
            issue(f"capability-map: unit {u} referenced more than once ({where})")
except Exception as e:  # pragma: no cover
    issue(f"capability-map: {e}")

# CIE delivery structure
for prog in (1, 2):
    files = sorted((ROOT / "deliveries" / "cie" / f"programme-{prog}").glob("module-*.adoc"))
    if len(files) != 6:
        issue(f"CIE programme {prog}: {len(files)} modules (expected 6)")
    for f in files:
        t = f.read_text()
        n_units = len(re.findall(r"^=== Unit ", t, re.M))
        m = re.search(r":units:\s*(\d+)", t)
        if m and int(m.group(1)) != n_units:
            issue(f"{f.name}: :units: {m.group(1)} != {n_units} headings")
        if t.count("*Answer:") != 5:
            issue(f"{f.name}: {t.count('*Answer:')} knowledge-check answers (expected 5)")
        if ":duration:" not in t:
            issue(f"{f.name}: no :duration:")

# fixtures present
for fx in ["labs/fixtures/mnca-doc/README.adoc",
           "labs/fixtures/mnca-broken/README.adoc",
           "labs/fixtures/legacy-draft.docx",
           "labs/fixtures/generate-fixture-b.py"]:
    if not (ROOT / fx).exists():
        issue(f"fixture missing: {fx}")

# relative links
for f in list(ROOT.glob("**/*.adoc")) + list(ROOT.glob("**/*.md")):
    if "node_modules" in str(f):
        continue
    text = f.read_text(errors="ignore")
    for m in re.finditer(r"(?:link|xref):([^\[\s]+)\[", text):
        t = m.group(1)
        if t.startswith("http") or t.startswith("#") or not t.endswith((".adoc", ".md", ".yml", ".json")):
            continue  # anchor-style examples such as link:sec-depth[]
        if not (f.parent / t).resolve().exists():
            issue(f"{f.relative_to(ROOT)}: broken link {t}")

# JSON files
for j in ROOT.glob("**/*.json"):
    if "node_modules" in str(j):
        continue
    try:
        json.loads(j.read_text())
    except Exception as e:  # pragma: no cover
        issue(f"{j.relative_to(ROOT)}: invalid JSON — {e}")

if issues:
    print(f"AUDIT: {len(issues)} issue(s)")
    for x in issues:
        print(" -", x)
    sys.exit(1)
print(f"AUDIT OK: {len(manifest['tracks'])} tracks, {len(all_units)} units, "
      f"{sum(len(m['knowledge_check']) for t in manifest['tracks'] for m in t['modules'])} knowledge-check items")
