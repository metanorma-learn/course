# metanorma/course — Metanorma training & certification

Home of the **Metanorma Certified (MNC)** program: use-case credentials, each
stating one claim — *"can do X end-to-end"* — certified by a performance exam
graded on artifacts, never by course attendance.

Program definition: issues #7–#12 (start at
[#12 — program overview](https://github.com/metanorma/course/issues/12)):
doctrine, portfolio, specialty tier, supersession of the 2024 drafts (#1–#6).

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

| Credential | Blueprint | Learning path | Labs | Practice set | Cram sheet |
|---|---|---|---|---|---|
| MNCA — Author | **v1.0** | **v0.1** (`syllabus.md`) | spec v0.1 (`fixtures.md`); repos TODO | **v0.1** (20 items, `practice-questions.md`); mock TODO | **v0.2** (syntax verified 2026-09-30) |
| MNCP — Publisher | **v1.0** (incl. learning-path summary) | in blueprint | fixture = miniature registry TODO | TODO | TODO |
| MNCM — Model-driven Engineer | **v1.0** (incl. learning-path summary) | in blueprint | model fixture TODO | TODO | TODO |
| MNCD — Developer | **v1.0** (incl. learning-path summary) | in blueprint | brand-brief fixture TODO | TODO | TODO |
| MNCX — Expert | **v1.0** capstone spec | — (assessment-only) | inherits the four | — | — |

## Delivery renderings

The canonical curriculum lives here. Delivery formats are renderings of it:
self-paced site (this repo), instructor-led bootcamps, and LMS deployments
(e.g. the IHO e-Learning Centre: one LMS topic per module, one video lesson
per unit, unit quizzes as knowledge checks, the exam's hands-on tasks run in
the lab environment with submissions graded against the same rubric).
