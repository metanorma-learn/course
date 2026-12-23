#!/usr/bin/env python3
"""Verify an example MNC Open Badges 3.0 credential (and its registry entry).

Usage: python3 scripts/verify-credential.py <credential.json> [<registry-entry.json>]

Checks the credential shape (W3C VC 2.0 / OB3), that the achievement it names
exists in credentials/ob3/, and (when given) that the registry entry matches
registry.schema.json.

`scripts/audit.py` imports this module: `validate_json_schema()` is a minimal,
dependency-free JSON Schema validator (a subset of draft 2020-12: type,
required, properties, additionalProperties, enum, const, items, min/max items,
min/max length, pattern and the date, date-time, uri and email formats), and
`check_credential()` runs the checks above and returns the problems found.
"""
import json
import pathlib
import re
import sys
from urllib.parse import urlsplit

ROOT = pathlib.Path(__file__).resolve().parent.parent


def validate_json_schema(schema, instance, where="$"):
    """Problems of *instance* against *schema*, as "file: item" strings."""
    errors = []

    def report(at, msg):
        item = "the document" if at == "$" else at.lstrip(".$")
        errors.append(f"{where}: {item} {msg}")

    def check(node, value, at):
        if not isinstance(node, dict):
            return
        kind = node.get("type")
        if kind:
            kinds = kind if isinstance(kind, list) else [kind]
            if not any(_is(k, value) for k in kinds):
                report(at, f"is not of type {'/'.join(kinds)}")
                return
        if "const" in node and value != node["const"]:
            report(at, f"is not the constant {node['const']!r}")
        if "enum" in node and value not in node["enum"]:
            report(at, f"{value!r} is not one of {node['enum']}")
        if isinstance(value, str):
            if len(value) < node.get("minLength", 0):
                report(at, f"is shorter than {node['minLength']} characters")
            if len(value) > node.get("maxLength", len(value)):
                report(at, f"is longer than {node['maxLength']} characters")
            if node.get("pattern") and not re.search(node["pattern"], value):
                report(at, f"{value!r} does not match {node['pattern']}")
            if node.get("format"):
                problem = _format(node["format"], value)
                if problem:
                    report(at, f"{value!r} is not a valid {node['format']} ({problem})")
        if isinstance(value, dict):
            for key in node.get("required", []):
                if key not in value:
                    report(at, f"lacks the required key {key!r}")
            properties = node.get("properties", {})
            for key, item in value.items():
                if key in properties:
                    check(properties[key], item, f"{at}.{key}")
                elif node.get("additionalProperties") is False:
                    report(at, f"has the unexpected key {key!r}")
        if isinstance(value, list):
            if len(value) < node.get("minItems", 0):
                report(at, f"has fewer than {node['minItems']} items")
            if "maxItems" in node and len(value) > node["maxItems"]:
                report(at, f"has more than {node['maxItems']} items")
            if "items" in node:
                for i, item in enumerate(value):
                    check(node["items"], item, f"{at}[{i}]")

    check(schema, instance, "$")
    return errors


def _is(kind, value):
    return {"object": isinstance(value, dict),
            "array": isinstance(value, list),
            "string": isinstance(value, str),
            "integer": isinstance(value, int) and not isinstance(value, bool),
            "number": isinstance(value, (int, float)) and not isinstance(value, bool),
            "boolean": isinstance(value, bool),
            "null": value is None}.get(kind, True)


def _format(fmt, value):
    """A shape check only: no network access, no schema retrieval."""
    if fmt in ("date", "date-time"):
        pattern = r"^\d{4}-\d{2}-\d{2}$" if fmt == "date" else r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}"
        return None if re.match(pattern, value) else "expected an ISO 8601 value"
    if fmt == "uri":
        parts = urlsplit(value)
        if parts.scheme and parts.netloc:
            return None
        return "expected an absolute URL"
    if fmt == "email":
        return None if re.match(r"^[^@\s]+@[^@\s]+\.\S+$", value) else "expected name@host"
    return None  # an unknown format is not an error


def check_credential(cred_path, entry_path=None):
    """Problems of a credential file, and of its registry entry when given."""
    cred = json.loads(pathlib.Path(cred_path).read_text())
    errors = []

    def need(cond, msg):
        if not cond:
            errors.append(f"{_rel(cred_path)}: {msg}")

    ctx = cred.get("@context", [])
    if isinstance(ctx, str):
        ctx = [ctx]
    need(any("credentials/v2" in c for c in ctx), "missing W3C credentials v2 context")
    need(any("ob/v3p0" in c for c in ctx), "missing Open Badges 3.0 context")
    need("VerifiableCredential" in cred.get("type", []), "type lacks VerifiableCredential")
    need("OpenBadgeCredential" in cred.get("type", []), "type lacks OpenBadgeCredential")
    issuer = cred.get("issuer", {})
    need(issuer.get("id") and "issuers/" in issuer.get("id", ""), "issuer.id missing/invalid")
    need(cred.get("validFrom") and cred.get("validUntil"), "validFrom/validUntil missing")
    need(cred.get("validFrom", "") < cred.get("validUntil", ""), "validUntil is not after validFrom")
    subj = cred.get("credentialSubject", {})
    ach = subj.get("achievement", {})
    ach_id = ach.get("id", "")
    need(ach_id.startswith("https://learn.metanorma.org/achievements/"),
         f"achievement.id invalid: {ach_id}")

    # the achievement must be defined in credentials/ob3/
    code = ach_id.rsplit("/", 1)[-1] if ach_id else ""
    path = ROOT / "credentials" / "ob3" / f"achievement-{code}.json"
    if code and path.exists():
        defined = json.loads(path.read_text())
        need(defined.get("name") == ach.get("name"), "achievement name differs from the definition")
    else:
        errors.append(f"achievement definition not found: {path}")

    if entry_path:
        entry = json.loads(pathlib.Path(entry_path).read_text())
        schema = json.loads((ROOT / "credentials" / "registry.schema.json").read_text())
        errors.extend(validate_json_schema(schema, entry, _rel(entry_path)))
        required = ["id", "recipient", "achievement", "issued", "expires", "status"]
        for k in required:
            need(k in entry, f"registry entry missing {k}")
        need(entry.get("id") == cred.get("id"), "registry id != credential id")
        need(entry.get("recipient") == subj.get("id"), "registry recipient != credentialSubject.id")
        need(entry.get("achievement") == ach_id, "registry achievement != credential achievement")
        need(entry.get("status") in ("active", "revoked"), "registry status invalid")
        need(entry.get("expires") == cred.get("validUntil", "")[:10],
             "registry expires != credential validUntil date")

    return errors


def _rel(path):
    path = pathlib.Path(path)
    return str(path.relative_to(ROOT)) if path.is_absolute() and ROOT in path.parents else str(path)


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    entry = sys.argv[2] if len(sys.argv) > 2 else None
    errors = check_credential(sys.argv[1], entry)
    if errors:
        print("INVALID:", len(errors), "problem(s)")
        for e in errors:
            print(" -", e)
        sys.exit(1)
    cred = json.loads(pathlib.Path(sys.argv[1]).read_text())
    code = cred.get("credentialSubject", {}).get("achievement", {}).get("id", "").rsplit("/", 1)[-1]
    print("OK: credential valid (achievement:", code + ")")


if __name__ == "__main__":
    main()
