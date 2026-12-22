# MNCM — Cram sheet v0.1

The last-day review (the Pearson *Exam Cram* artifact): everything below is
assumed at exam time.

## LutaML platform

- `lutaml-model`: typed model classes + serialization mappings
- LML: the modelling DSL
- `lutaml-path`: query the model by path

## EA integration

- native EA model: `.qea` / `.eap`; `lutaml/ea` parses packages, classes, diagrams
- XMI: legacy interop
- `lutaml-uml`: the UML → LutaML model bridge

## EXPRESS

- EXPRESS: the data-modelling language; Expressir parses and queries a schema
- from the schema: definitions and attribute tables, regenerated on change

## Glossarist

- concept set: term, definition, sources, relations — a managed vocabulary
- dataset: the vocabulary in portable data form
- the document's terms resolve from the concept set

## Document integration (metanorma-plugin-lutaml)

- blocks declare what is generated from the model
- diagram block: UML view of the queried entities
- table block: entities → rows, attributes → columns
- prose is authored; generated parts are declared
- change the model → rebuild → the generated content follows

## Change management

- regeneration delta = before/after difference after the model change
- the delta is the proof of model-drivenness — the critical gate
- document change with no model reason = defect
- model change with no document change = missed regeneration

## Exam

- 6 tasks, 4 h; fixture: EA .qea + EXPRESS schema + document skeleton
- critical: Glossarist integration; the regeneration delta after the mutation
