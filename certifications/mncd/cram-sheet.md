# MNCD — Cram sheet v0.1

The last-day review (the Pearson *Exam Cram* artifact): everything below is
assumed at exam time.

## The tier map

- flavor = document model; taste = configuration overlay; theme = presentation
- a taste changes configuration only (attributes, labels, notices, stylesheets)
  — never structure or validation
- a brief → decision memo: taste / theme-only / escalate (a critical task)
- no product code: the extension surface only

## Taste engineering

- `TasteConfig`: overrides and defaults; configuration only
- `base-flavor`; `base-taste` chains; the nearest declaration wins
- the package: config, theme, assets, dictionaries — consumers reference it
- tested on the whole fixture corpus

## Theming

- design tokens: CSS, typography, colours — presentation only
- templates and components: configuration and templates, no product code
- QA checklist: covers, headers/footers, labels, stage styling

## Assets and i18n

- assets: cover, notices, logos, copyright block
- i18n dictionary: label key → localized wording (data, not code)

## Fontist

- manifest: family, styles, source — the build provisions them
- record the license and the embedding permission
- verify the font is embedded in the PDF properties

## Versioning and upgrade

- the taste package is versioned; consumers pin it
- distribute with consuming-repo instructions
- upgrade QA: build the corpus against a base-flavor upgrade; fix in the taste only

## Exam

- 6 tasks, 4 h; fixture: brand brief + fixture corpus
- critical gates: rendering QA green across the corpus; the product-code diff
  is empty; ≥80% of points
