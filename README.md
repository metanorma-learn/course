# metanorma-learn/course — Metanorma training & certification

Home of the Metanorma learning programme: the **Metanorma Official Training
Course (MOTC)** — the course — and the **Metanorma Certified (MNC)** programme —
the credentials. Deliveries (IHO, CIE, the self-serve site, instructor-led
bootcamps) are renderings of the MOTC.

Programme architecture: [docs/architecture.adoc](docs/architecture.adoc).

Program definition: issues #7–#12 (start at
[#12 — program overview](https://github.com/metanorma-learn/course/issues/12)):
doctrine, portfolio, specialty tier, supersession of the 2024 drafts (#1–#6).

## Repository layout

| Path | What |
|---|---|
| `motc/` | MOTC — the course content: `author/`, `editorial/`, `publisher/`, `model-driven/`, `developer/` tracks |
| `certifications/` | MNC — blueprints, handbook, exam tasks, practice sets, cram sheets per credential |
| `deliveries/` | Delivery renderings: `iho/` (IHO) and `cie/` (CIE) programme outlines, modules and specs |
| `credentials/` | Open Badges 3.0 achievement definitions, registry schema |
| `instructor-kit/` | Instructor-led bootcamp, answer key, RC- trainer programme |
| `labs/` | Lab model and fixtures |
| `docs/` | Programme architecture, versioning, release checklist, governance, records |
| `scripts/` | `build-manifest.mjs` (build `manifest.json`), `audit.py` (consistency audit) |
| `manifest.json` | Generated MOTC manifest: tracks → modules → units → knowledge checks → labs |
| `capability-map.yml` | MNC blueprint domains ↔ MOTC units |

## The MNC Program Kit — what every credential ships

Each credential gets all seven artifacts. SOTA sources in parentheses.

| # | Artifact | Pattern |
|---|----------|---------|
| 1 | **Exam blueprint** — versioned, in this repo (domains, weightings, task list, sample task, scoring) | CNCF versioned curriculum (`cncf/curriculum`): the blueprint is a repo artifact candidates can trust |
| 2 | **Official learning path** — modular units (5–15 min) + knowledge checks, free | Microsoft Learn unit model |
| 3 | **Lab environment** — browser workspace per module + exam fixture repos | Killercoda/Codepaces pattern |
| 4 | **Free official practice question set (20) + full timed mock** | AWS Skill Builder prep sequence |
| 5 | **Cram sheet + cram session** — condensed last-day review, exam alerts inline | Pearson *Exam Cram* |
| 6 | **Instructor-led bootcamp kit** — slides + timed labs for a 1–2 day live format | Red Hat / AWS classroom tracks |
| 7 | **Badge & issuance spec** — Open Badges 3.0 / VC-JWT, validity period | Credly-era + Verifiable Credentials |

Exam engines adopt the practice-mode standard (Tutorials Dojo/KodeKloud):
timed mode, review mode (explanation per option), section drills, and
**domain-scored diagnostics** mapped to the blueprint.

## Status

| Credential | Blueprint | MOTC track | Certification artifacts |
|---|---|---|---|
| MNCA — Author | **v1.0** | `motc/author/` — 11 modules | handbook, exam tasks; 20-item practice set + timed mock (site); cram sheet; capability map D1–D9 |
| MNCP — Publisher | **v1.0** | `motc/publisher/` — 9 modules | handbook; 20-item practice set + timed mock (site); cram sheet; capability map D1–D8 |
| MNCM — Model-driven Engineer | **v1.0** | `motc/model-driven/` — 7 modules | handbook; 20-item practice set + timed mock (site); cram sheet; capability map D1–D6 |
| MNCD — Developer | **v1.0** | `motc/developer/` — 7 modules | handbook; 20-item practice set + timed mock (site); cram sheet; capability map D1–D6 |
| MNCX — Expert | **v1.0** capstone spec | — (assessment-only) | capstone spec |

The `motc/editorial/` track (7 modules) is a delivery-oriented track (IHO
Programme 2) and is not mapped to an MNC credential.

Build the manifest with `node scripts/build-manifest.mjs`; run the consistency
audit with `python3 scripts/audit.py`.

## Delivery renderings

The canonical curriculum is the MOTC (`motc/`). Delivery formats are renderings
of it: the self-serve site, instructor-led bootcamps, and LMS deployments
(e.g. the IHO e-Learning Centre: one LMS topic per module, one lesson per unit —
the unit videos are planned, not yet produced — unit quizzes as knowledge
checks, the exam's hands-on tasks run in the lab environment with submissions
graded against the same rubric).
Rendering specs live in `deliveries/`.
