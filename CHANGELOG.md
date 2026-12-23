# Changelog

All notable changes to the metanorma-learn/course repository.
(The version number is not yet assigned; releases are the owner's decision.)

## 2026-12-23 — content quality fixes

- MNCA practice question set v0.2: all nine blueprint domains covered (D9
  *Build, outputs & validation* added), canonical `capability-map.yml` domain
  names in the headings, and the answer key rebalanced to 5/5/5/5.
- Open Badges 3.0 achievements: each `alignment.targetDescription` now
  describes its own credential (MNCD, MNCM, MNCP, MNCX) instead of repeating the
  MNCA wording.
- MOTC author modules 3 and 10, editorial modules 4 and 5: inline AsciiDoc
  cross-reference examples are escaped, so they render as literal `<<…>>` text
  rather than links.
- `docs/release-checklist.adoc`: how the first release is prepared and cut, per
  the versioning policy.
- Per-option explanations: the docs, practice-set headers and IHO delivery
  wording now state the decided scope — one explanation per question (#60).

## 2026-12-23 — audit coverage and manifest capability IDs

- `scripts/audit.py` validates the manifest against the module sources of every
  track, both CIE programmes and both IHO outlines (units, numbering, durations,
  knowledge checks, labs, outline totals), the capability map and the
  blueprints, the practice question sets, the OB3 credentials and registry
  entries, the lab fixtures (including the pinned sha256) and the lab template,
  and every `link:`/`xref:`/`image:`/`include:` target and `<<anchor>>`.
- `manifest.json` (additive): modules carry `outcomes` (the `== Module
  outcomes` bullets of the module source) and units carry `capabilities` (the
  capability IDs `capability-map.yml` maps to them). Per-unit objectives are not
  authored in the sources and are not emitted.
- `scripts/verify-credential.py` gained a dependency-free JSON Schema subset
  validator; `audit.py` imports it instead of duplicating the checks.

## 2026-12-23 — programme implementation

- MOTC tracks: author (11 modules), publisher (9), model-driven (7),
  developer (7), editorial (7) — 41 modules, 133 units, 205 knowledge checks.
- `manifest.json` (generated) and `capability-map.yml`: MNCA, MNCP, MNCM, MNCD
  blueprint domains ↔ MOTC units.
- Certification artifacts for all four credentials: blueprints, handbooks,
  exam tasks, 20-item practice sets, cram sheets, Open Badges 3.0 achievements.
- Deliveries: IHO (outlines, delivery spec) and CIE (two programmes, outlines,
  modules, delivery plan, runbook).
- CIE delivery fixtures: synthetic Publication Register export, lead-database
  extract, the CIE note and its sabotaged copy; `deliveries/cie/manifest.json`
  (`scripts/build-delivery-manifest.mjs`, with a `--check` mode) and the cohort
  record schema with an example.
- Labs: template repo, graders, fixtures A/B/C.
- Instructor kit (bootcamps for all tracks, answer key, RC- trainer);
  versioning, governance, records and FAQ docs.
- Scripts: `build-manifest.mjs`, `build-answer-key.mjs`, `audit.py`,
  `verify-credential.py`; CI audit gate.
- Docs: unit labels read "Lesson — N min" (no video, caption or transcript
  asset exists yet), and the architecture and records docs mark each capability
  implemented / in progress / planned with the open audit issues (#62, #56).

## 2026-12-22 — MOTC restructure and architecture

- MOTC content restructured as the shared source (`motc/author`,
  `motc/editorial`), IHO delivery moved to `deliveries/iho/`.
- `docs/architecture.adoc` (programme model), PRs #13, #14, #16.
