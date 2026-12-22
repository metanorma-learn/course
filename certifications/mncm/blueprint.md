# MNCM — Metanorma Certified Model-driven Engineer — Exam Blueprint v1.0

- **Credential:** Metanorma Certified Model-driven Engineer (MNCM) — [issue #9](https://github.com/metanorma-learn/course/issues/9)
- **Claim:** make a document whose diagrams, data tables, definitions, and vocabularies are *generated from models* — Sparx EA models (native `.qea`, or XMI as legacy interop) and EXPRESS schemas — and regenerate correctly when the model changes.
- **Blueprint version:** 1.0 (2026-09-30).

## Exam format

| Aspect | Specification |
|---|---|
| Model | Performance-based on a model fixture (EA `.qea` + EXPRESS schema + document skeleton) |
| Duration | One session, 4 hours |
| Tasks | 6 (below) |
| Scoring | Rubric; the **regeneration delta** (task 5) is the critical gate — the proof of model-drivenness |
| Prerequisites | MNCA |
| Validity | TODO (issue #12) |

## Domains and weightings

| # | Domain | Weight |
|---|--------|--------|
| 1 | LutaML platform fundamentals (`lutaml-model`, `lutaml-lml`, `lutaml-path`, `lutaml-uml`) | 15% |
| 2 | EA integration with `lutaml/ea` (native QEA parsing; XMI as legacy interop) | 20% |
| 3 | EXPRESS & Expressir | 15% |
| 4 | Glossarist vocabularies | 15% |
| 5 | Document integration (`metanorma-plugin-lutaml`) | 20% |
| 6 | Model change & regeneration workflow | 15% |

## Exam tasks

1. Configure EA integration: parse the `.qea` model, wire diagram/table generation into the document. *D2, D5*
2. Integrate the EXPRESS schema: schema-derived definitions/tables. *D3, D5*
3. Integrate the Glossarist dataset: document terms resolve from the managed concept set. *D4* — **critical**
4. Author the connecting prose/structure around generated artifacts. *D5*
5. **Mutate the model** (supplied change: add a class/attribute; change a schema type); regenerate; the rebuilt document must reflect the change. *D6* — **critical gate**
6. Build all outputs; validation passes. *D5*

## Learning path (summary, ~12h)

| Module | Domain | Hours |
|---|---|---|
| M1 The LutaML platform: models, LML DSL, path queries | D1 | 2 |
| M2 `lutaml/ea`: native QEA/EAP, XMI legacy, `lutaml-uml` bridge | D2 | 2 |
| M3 EXPRESS & Expressir | D3 | 1.5 |
| M4 Glossarist: concepts, datasets, integration | D4 | 1.5 |
| M5 `metanorma-plugin-lutaml`: document integration patterns | D5 | 2.5 |
| M6 Change management: regeneration, diff discipline | D6 | 1.5 |
| M7 Rehearsal: full 6-task mock | all | 1 |

Case study thread throughout: model-driven documentation sites / UML browsing generated from models.

## Out of scope

Developing the LutaML libraries or parsers themselves (internal/upstream);
authoring basics (MNCA).
