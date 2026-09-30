# MNCA — Cram sheet v0.1

The last-day review (the Pearson *Exam Cram* artifact): everything below is
assumed at exam time. Syntax snippets marked ⚠ are to be verified against the
current flavor docs during review of this PR.

## Build

```sh
metanorma compile -t <flavor> -x html,pdf,docx,xml document.adoc   # multi-format
metanorma compile --continue-with-failure document.adoc            # keep going past errors
```

Read errors bottom-up: the first parse error cascades — fix the earliest, rebuild.

## Document header (must-know attributes)

- id/title/docnumber/edition/stage/language/script/doctype — the flavor's
  required set; the fixture header is the reference (know it cold)
- includes: relative paths; boilerplate comes from the flavor/taste, not the document
- the org taste supplies branding attributes/i18n — never edit taste files in the exam

## Sections every standard has

Scope → Normative references → Terms & definitions → Body → Annexes
(normative vs informative marked) · Bibliography last.

## Terms & definitions

- term + definition + (optional) source entry
- sourced terms link the definition to its reference — hand-typed duplicates are wrong
- abbreviations section follows terms

## Bibliography & citations

- normative references cited in the body; everything else informative
- references carry identifiers resolvable through Relaton — resolve, don't free-type
- cite with localities (clause/table/figure) where the claim needs precision

## ModSpec (requirements)

- three directives: requirement / permission / recommendation
- every requirement: subject + statement; conformance classes group testable targets
- cross-reference requirements by id, never by prose
- the machine-readable extraction is the truth — generate it and diff against intent

## Data-driven content

- yaml2text / json2text: point at the source file, bind a tag, iterate nested attributes
- data lives outside the document — a data change regenerates the table on rebuild

## Localization

- language + script are header-level
- bilingual = column format (both languages in one document)
- localized labels (Foreword, stage names) come from the flavor/taste — not hand-written

## Conversion (CoraDoc)

- ingest → repair → report → verify; the report is a deliverable, not optional
- account for every source element: content, structure, references — or declare the loss

## Top validation failures and their fixes

| Symptom | Usual cause |
|---|---|
| unresolved Xref | id typo / reference before definition |
| missing reference resolution | identifier not in Relaton form |
| terms section rejected | term without definition, or unsourced reuse |
| requirement not in extraction | missing subject/directive attributes |
| bilingual renders wrong | language pair not declared at header level |

## Exam-day checklist

- [ ] toolchain builds the pristine fixture before you touch anything
- [ ] branch first; commit per task; PR at the end
- [ ] every task's artifact builds before you move on
- [ ] conversion report written while decisions are fresh
- [ ] reserve the last 20 minutes: rebuild everything from clean, verify the extraction, push
