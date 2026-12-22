# MNCD — Metanorma Certified Developer — Exam Blueprint v1.0

- **Credential:** Metanorma Certified Developer (MNCD) — [issue #10](https://github.com/metanorma-learn/course/issues/10)
- **Claim:** take an organization's brand and design system and deliver a versioned, reusable taste + theme package on a base flavor that every authoring team's builds reproduce — with no product code.
- **Boundary (doctrine):** this credential covers the **external extension surface only**. Flavor gems, processors, XSLT, plugins, `metanorma-core` are core product development — internal training or upstream contribution, never publicly certified.
- **Blueprint version:** 1.0 (2026-09-30).

## Exam format

| Aspect | Specification |
|---|---|
| Model | Performance-based: deliver a complete taste package from a brand brief onto a base-flavor fixture corpus |
| Duration | One session, 4 hours |
| Tasks | 6 (below) |
| Scoring | Rubric; **critical gates**: rendering QA green across the corpus AND the product-code diff is empty (objective proof the work stayed on the extension surface) |
| Prerequisites | MNCA |
| Validity | TODO (issue #12) |

## Domains and weightings

| # | Domain | Weight |
|---|--------|--------|
| 1 | Customization tier decisioning (taste vs theme vs flavor) | 15% |
| 2 | Taste engineering (`TasteConfig`, `base-flavor`/`base-taste` inheritance, packaging) | 30% |
| 3 | HTML renderer theming (CSS/theme layer) | 15% |
| 4 | Presentation assets & i18n dictionaries | 10% |
| 5 | Fontist: manifests, licensing, embedding | 15% |
| 6 | Versioning, distribution, upgrade QA | 15% |

## Exam tasks

1. **Decision memo:** from the brief, choose the tier (taste vs theme-only vs escalate to flavor) and justify against the taste limitations (no structure/validation changes). *D1* — **critical**
2. **Taste:** implement `TasteConfig` on the correct base (or a documented `base-taste` chain): attribute overrides, i18n dictionaries, copyright/notice assets. *D2*
3. **Theme:** implement the brand in the HTML theme/CSS layer. *D3*
4. **Fonts:** Fontist manifest for the brand fonts; licensing accounted; embedding verified in outputs. *D5*
5. **Apply & QA:** the corpus builds with the package; rendering QA checklist green (covers, headers/footers, bilingual labels, stage/doctype styling). *D2–D5* — **critical**
6. **Package & version:** versioned taste + consuming-repo instructions; survive a base-flavor minor-upgrade test. *D6*

## Learning path (summary, ~10h)

| Module | Domain | Hours |
|---|---|---|
| M1 The customization tier map: what a taste can and cannot change | D1 | 1.5 |
| M2 `metanorma-taste` deep dive: config, inheritance, packaging | D2 | 2.5 |
| M3 HTML theming: CSS/theme layer | D3 | 1.5 |
| M4 Assets & i18n dictionaries | D4 | 1 |
| M5 Fontist: manifests, licensing | D5 | 1.5 |
| M6 Versioning, distribution, upgrade QA | D6 | 1 |
| M7 Rehearsal: full 6-task mock | all | 1 |

## Out of scope

Everything requiring product code — per the boundary doctrine; organizations
needing capabilities beyond a taste (new structures, new validation) route to
upstream contribution or a product engagement.
