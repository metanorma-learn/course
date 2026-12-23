#!/usr/bin/env python3
"""Verify an example MNC Open Badges 3.0 credential (and its registry entry).

Usage: python3 scripts/verify-credential.py <credential.json> [<registry-entry.json>]

Checks the credential shape (W3C VC 2.0 / OB3), that the achievement it names
exists in credentials/ob3/, and (when given) that the registry entry matches
the registry.schema.json required fields.
"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    cred = json.loads(pathlib.Path(sys.argv[1]).read_text())
    errors = []

    def need(cond, msg):
        if not cond:
            errors.append(msg)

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
    need(ach_id.startswith("https://learn.metanorma.org/achievements/"), f"achievement.id invalid: {ach_id}")

    # the achievement must be defined in credentials/ob3/
    code = ach_id.rsplit("/", 1)[-1] if ach_id else ""
    path = ROOT / "credentials" / "ob3" / f"achievement-{code}.json"
    if code and path.exists():
        defined = json.loads(path.read_text())
        need(defined.get("name") == ach.get("name"), "achievement name differs from the definition")
    else:
        errors.append(f"achievement definition not found: {path}")

    if len(sys.argv) > 2:
        reg = json.loads(pathlib.Path(sys.argv[2]).read_text())
        required = ["id", "recipient", "achievement", "issued", "expires", "status"]
        for k in required:
            need(k in reg, f"registry entry missing {k}")
        need(reg.get("id") == cred.get("id"), "registry id != credential id")
        need(reg.get("recipient") == subj.get("id"), "registry recipient != credentialSubject.id")
        need(reg.get("achievement") == ach_id, "registry achievement != credential achievement")
        need(reg.get("status") in ("active", "revoked"), "registry status invalid")
        need(reg.get("expires") == cred.get("validUntil", "")[:10], "registry expires != credential validUntil date")

    if errors:
        print("INVALID:", len(errors), "problem(s)")
        for e in errors:
            print(" -", e)
        sys.exit(1)
    print("OK: credential valid (achievement:", code + ")")


if __name__ == "__main__":
    main()
