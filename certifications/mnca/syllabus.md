# MNCA — Official learning path (syllabus) v0.1

Self-paced path for the [MNCA blueprint v1.0](blueprint.md). Microsoft Learn
unit model: units of 5–15 minutes, one knowledge check per module, one guided
lab per module. The path runs entirely in the lab environment (browser
workspace or local pinned toolchain) against the MNCA fixture repository.

Total: ~15 hours self-paced. Delivery renderings (bootcamp, LMS) map onto
these modules — see [Delivery](#delivery).

## Modules

### M1 — Orientation & toolchain (~90 min) → Domain 1
| Unit | Min |
|---|---|
| What Metanorma is (and is not) | 10 |
| Flavors and tastes: the customization map | 10 |
| The Metanorma CLI: compile, formats, output selection | 15 |
| Anatomy of a document repository (`sources/`, `metanorma.yml`, outputs) | 10 |
| Git/GitHub for document work: branches, PRs, review | 15 |
| Knowledge check | 10 |
| **Lab 1:** build the fixture document in all formats; open a PR | 20 |

### M2 — Document structure & metadata (~75 min) → Domain 2
Header anatomy (identifier, docnumber, title, edition, stage, language) ·
doc types and flavor attributes · sections of a standard · multi-file
documents and includes · Knowledge check · **Lab 2:** complete the fixture
header and section skeleton

### M3 — Content authoring (~120 min) → Domain 3
Paragraphs, lists, admonitions (20) · tables: headers, styles, spanning,
footnotes (25) · figures and captions (15) · formulas with stem/LaTeX (15) ·
Terms & definitions: terms, sources, abbreviations (30) · Knowledge check ·
**Lab 3:** author the content set against the fixture draft (15)

### M4 — Bibliography & citations (~75 min) → Domain 4
The Relaton model (20) · bibliography entries and identifiers (20) ·
in-text citations, localities, footnotes (15) · normative vs informative (5) ·
Knowledge check · **Lab 4:** resolve and cite the fixture references (15)

### M5 — Requirements with ModSpec (~105 min) → Domain 5
The requirements model: requirements, permissions, recommendations (25) ·
syntax: subjects, directives, labels (30) · conformance classes & targets (20) ·
cross-references and the machine-readable extraction (10) · Knowledge check ·
**Lab 5:** encode the fixture requirements; verify the extraction (20)

### M6 — Data-driven authoring (~75 min) → Domain 6
yaml2text (30) · json2text (15) · iteration and nested attribute patterns (10) ·
Knowledge check · **Lab 6:** generate the fixture tables from YAML/JSON (20)

### M7 — Localization & multilingual (~60 min) → Domain 7
Language/script attributes and localized labels (20) · bilingual column format (20) ·
locale formatting basics (5) · Knowledge check · **Lab 7:** produce the bilingual variant (15)

### M8 — Legacy conversion with CoraDoc (~105 min) → Domain 8
DOCX ingestion (25) · the repair workflow: structure, styles→blocks, references (30) ·
the conversion-decision report (20) · verification: build + comparison (10) ·
Knowledge check · **Lab 8:** convert the messy fixture DOCX (20)

### M9 — Outputs, validation & troubleshooting (~60 min) → Domain 9
Output formats and selection (15) · reading validation errors (25) ·
document collections: `metanorma.yml` basics (10) · Knowledge check ·
**Lab 9:** break-fix exercise on a sabotaged document (10)

### M10 — Exam rehearsal (~90 min)
Walk the [cram sheet](cram-sheet.md) (20) · full mock: the 7 blueprint tasks
under the clock in the lab environment (60) · self-score against the rubric (10)

## Knowledge checks and the practice set

Each module's knowledge check is 5 items with per-option explanations
(review-mode style). A free **official practice question set (20 items,
blueprint-domain-scored)** and one **full timed mock** ship with the credential
(AWS Skill Builder pattern) — TODO, tracked in the repo issues.

## Delivery

| Rendering | Mapping |
|---|---|
| Self-paced site (this repo, rendered) | this document; units are pages |
| Instructor-led bootcamp (2 days) | Day 1: M1–M4 (+ labs); Day 2: M5–M9, rehearsal; instructor kit TODO |
| LMS deployment (e.g. IHO e-Learning Centre) | module → LMS topic/section; unit → video lesson; knowledge check → module quiz; labs run in the workspace, submissions graded against the same rubric |
