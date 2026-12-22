# MNCA — Metanorma Certified Author — Exam Blueprint v1.0

- **Credential:** Metanorma Certified Author (MNCA) — [issue #7](https://github.com/metanorma-learn/course/issues/7)
- **Claim:** given a source draft, the style guide, and the org taste, the credential holder authors and maintains a compliant Metanorma document end-to-end and delivers validated outputs through the standard build and a PR review; converts ordinary legacy documents; uses (not builds) the org taste.
- **Blueprint version:** 1.0 (2026-09-30). Versioned per the CNCF curriculum pattern; changes bump the version and are announced in this repo.
- **Derived from:** the MNCA job/task analysis (issue #7 + delivery engagements); formal JTA interview round tracked under the ISO/IEC 17024 roadmap (issue #12).

## Exam format

| Aspect | Specification |
|---|---|
| Model | Performance-based: complete real tasks in a fixture repository; graded by artifact rubric |
| Duration | One session, 4 hours |
| Environment | Exam fixture repo in a browser workspace (or local pinned toolchain); candidate pushes a branch with deliverables |
| Tasks | 7 tasks (see Sample task for the task shape) |
| Scoring | Rubric checklist: all **critical** items must pass AND ≥80% of rubric points |
| Terminology gate | Optional, for delivery at scale: ≤30 MCQ, ≥70%, LMS-hostable. The rubric is the credential |
| Prerequisites | None |
| Validity | TODO (owner decision, issue #12) |

## Domains and weightings

| # | Domain | Weight |
|---|--------|--------|
| 1 | Fundamentals, toolchain & collaboration | 15% |
| 2 | Document structure & metadata | 10% |
| 3 | Content authoring (blocks, tables, figures, formulas, terms) | 15% |
| 4 | Bibliography & citations (Relaton) | 10% |
| 5 | Requirements encoding (ModSpec) | 15% |
| 6 | Data-driven authoring (yaml2text / json2text) | 10% |
| 7 | Localization & multilingual documents | 10% |
| 8 | Legacy conversion (CoraDoc) | 10% |
| 9 | Build, outputs & validation | 5% |

## Task list ("the examinee can…")

### Domain 1 — Fundamentals, toolchain & collaboration (15%)
- explain what Metanorma is and distinguish **flavor** vs **taste**; select the correct flavor for a document type
- set up the toolchain in a provided environment and compile a document with the Metanorma CLI (multi-format output)
- work in the provided Git repository: branch, commit, open a PR, and address a review comment
- consume the org taste correctly (document attributes, i18n strings, copyright/notice assets) without modifying it
- locate authoritative documentation for authoring and development topics

### Domain 2 — Document structure & metadata (10%)
- author a complete document header: identifier/docnumber, title, doc type, edition, stage, organization, language/script attributes per the target flavor
- assemble multi-file documents with includes; place boilerplate and acts_as-y sections correctly
- structure sections: Scope, Terms & definitions, annexes (normative/informative), foreword, abstract

### Domain 3 — Content authoring (15%)
- author blocks: paragraphs, ordered/unordered/definition lists, admonitions, notes and examples
- author tables: headers, styles, spanning cells, footnotes
- insert and caption figures; author formulas (stem/LaTeX) with numbering
- author a Terms & definitions section: terms, term sources, abbreviations

### Domain 4 — Bibliography & citations (10%)
- create normative and informative bibliography entries, including identifiers resolved through Relaton
- cite references in text (including locality-specific citations) and from footnotes
- distinguish normative vs informative referencing correctly

### Domain 5 — Requirements encoding (ModSpec) (15%)
- encode requirements, permissions, and recommendations as ModSpec models with subjects and directives
- define conformance classes and conformance targets
- cross-reference requirements and classes from other parts of the document
- render the machine-readable requirements extraction and verify it matches the authored set

### Domain 6 — Data-driven authoring (10%)
- generate document content (tables, lists) from a supplied YAML file with yaml2text
- generate content from JSON with json2text
- iterate and access nested attributes; keep sources and document in sync

### Domain 7 — Localization & multilingual documents (10%)
- set language/script correctly; produce localized labels (e.g. "Foreword", stage names)
- produce a bilingual document in column format
- handle locale-specific formatting basics

### Domain 8 — Legacy conversion (CoraDoc) (10%)
- ingest a supplied DOCX with CoraDoc into Metanorma AsciiDoc
- repair the converted source: structure, styles→blocks mapping, references
- produce a conversion-decision report: what was lossy, what was decided, what needs human follow-up
- verify the conversion against the original (build + content comparison)

### Domain 9 — Build, outputs & validation (5%)
- compile HTML, PDF, DOCX, and semantic XML; select output formats via the CLI
- read Metanorma validation/parse errors, locate the offending construct, and fix it
- configure a document collection (`metanorma.yml`) at a basic level

## Sample task (representative shape)

> *Fixture:* a 6-page DOCX draft (2 tables, 1 figure, 3 footnotes, 5 references,
> prose requirements), the org taste, and a YAML data file.
> *Task:* author `sources/cc-18011.adoc` with a correct header (identifier, edition,
> stage 60, doc type `standard`); Terms & definitions with 3 terms (1 sourced);
> normative bibliography with 2 Relaton-resolved entries cited with localities;
> one ModSpec requirement with a conformance class and a cross-reference; one
> yaml2text table from the supplied YAML; compile PDF; open a PR.
> *Rubric (extract):* header fields correct (critical); terms section renders with
> source link; both references resolve; requirement appears in the machine-readable
> extraction; table values match the YAML; PDF builds; PR has a clean history.

## Out of scope (boundary doctrine, issue #12)

Flavor gems, processors, XSLT, plugins, `metanorma-core` internals — core
product development. Building (not consuming) tastes beyond configuration is
MNCD scope. CI/release/registry operations are MNCP scope.
