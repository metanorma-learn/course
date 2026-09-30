# MNCA — Cram sheet v0.2

The last-day review (the Pearson *Exam Cram* artifact): everything below is
assumed at exam time. Syntax verified against the metanorma.org author docs
(automation/yaml-to-text, blocks/requirements-modspec) on 2026-09-30.

## Build

```sh
metanorma compile -t <flavor> -x html,pdf,docx,xml document.adoc
metanorma compile --continue-with-failure document.adoc   # keep going past errors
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

- term + definition; sourced terms carry a source block:

```
=== term
definition text

[.source]
<<iso123,clause=3.1>>
```

- hand-typed duplicates of sourced definitions are wrong; abbreviations follow terms

## Bibliography & citations

- entry + anchor + display form:

```
* [[[iso123,ISO 123:2020]]], _Standard title_
```

- cite `<<iso123>>`; with locality `<<iso123,clause=5.2>>`
- normative = compliance requires it; everything else informative

## ModSpec (requirements) — verified form

```
[requirement]
====
[%metadata]
identifier:: /req/world/hello
====

The system shall …
```

- three directive types: `[requirement]`, `[recommendation]`, `[permission]`
- richer types via attribute: `[requirement,type=conformance_test]`
- conformance classes are their own block:

```
[conformance_class]
====
[%metadata]
identifier:: /conf/world/hello
target:: /req/world/hello
classification:: Target Type:Web API
conformance-test:: /conf/world/some-test
====
```

- rich-text fields (`part`, `conditions`, `guidance`) encode as
  `[.component,class=part]` blocks inside the requirement
- cross-reference requirements by identifier, never by prose
- the machine-readable extraction is the truth — generate it and diff against intent

## Data-driven content — verified form

```
[yaml2text,data.yaml,data]
----
{% for item in data.items %}
| {{ item.name }} | {{ item.value }}
{% endfor %}
----
```

- full Liquid syntax: variables, `if/case`, filters, loops
- `json2text` is the JSON equivalent; data lives outside the document — a data
  change regenerates the table on rebuild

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
| requirement not in extraction | identifier missing / not a ModSpec block |
| bilingual renders wrong | language pair not declared at header level |

## Exam-day checklist

- [ ] toolchain builds the pristine fixture before you touch anything
- [ ] branch first; commit per task; PR at the end
- [ ] every task's artifact builds before you move on
- [ ] conversion report written while decisions are fresh
- [ ] reserve the last 20 minutes: rebuild everything from clean, verify the extraction, push
