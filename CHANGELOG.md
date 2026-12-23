# Changelog

All notable changes to the metanorma-learn/course repository.
(The version number is not yet assigned; releases are the owner's decision.)

## 2026-12-23 — programme implementation

- MOTC tracks: author (11 modules), publisher (9), model-driven (7),
  developer (7), editorial (7) — 41 modules, 133 units, 205 knowledge checks.
- `manifest.json` (generated) and `capability-map.yml`: MNCA, MNCP, MNCM, MNCD
  blueprint domains ↔ MOTC units.
- Certification artifacts for all four credentials: blueprints, handbooks,
  exam tasks, 20-item practice sets, cram sheets, Open Badges 3.0 achievements.
- Deliveries: IHO (outlines, delivery spec) and CIE (two programmes, outlines,
  modules, delivery plan, runbook).
- Labs: template repo, graders, fixtures A/B/C.
- Instructor kit (bootcamps for all tracks, answer key, RC- trainer);
  versioning, governance, records and FAQ docs.
- Scripts: `build-manifest.mjs`, `build-answer-key.mjs`, `audit.py`,
  `verify-credential.py`; CI audit gate.

## 2026-12-22 — MOTC restructure and architecture

- MOTC content restructured as the shared source (`motc/author`,
  `motc/editorial`), IHO delivery moved to `deliveries/iho/`.
- `docs/architecture.adoc` (programme model), PRs #13, #14, #16.
