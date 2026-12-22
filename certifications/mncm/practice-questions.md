# MNCM — Official practice question set v0.1 (20 items)

Free on-ramp (AWS Skill Builder pattern). Domain-scored diagnostics: each item
maps to a blueprint domain; review mode shows the answer + per-option
explanation immediately; the timed mock (30 min, domain-scored) runs on the
learn-site practice page.

## D1 — LutaML platform fundamentals

**Q1.** What is lutaml-model?
- a) a web server
- b) a PDF renderer
- c) a font manager
- d) **the typed model layer with serialization mappings** ✓
*Explanation:* lutaml-model provides typed model classes and mappings.

**Q2.** What is LML?
- a) a flavor
- b) a browser
- c) **a modelling DSL** ✓
- d) a database
*Explanation:* LML is the modelling DSL of the LutaML platform.

**Q3.** What is lutaml-path for?
- a) releasing
- b) **querying a model by path** ✓
- c) drawing diagrams
- d) setting fonts
*Explanation:* lutaml-path queries model nodes by path.

## D2 — EA integration with lutaml/ea

**Q4.** What format is an Enterprise Architect native model?
- a) **.qea (or .eap)** ✓
- b) .docx
- c) .pdf
- d) .adoc
*Explanation:* EA stores its model natively in .qea/.eap.

**Q5.** What does lutaml/ea do?
- a) renders PDFs
- b) manages fonts
- c) runs a registry
- d) **parses native .qea/.eap models** ✓
*Explanation:* lutaml/ea reads the native EA model.

**Q6.** What status does XMI have for the EA integration?
- a) unsupported
- b) a flavor
- c) **legacy interop** ✓
- d) the only format
*Explanation:* XMI is supported as legacy interop.

**Q7.** What does lutaml-uml bridge?
- a) the exam to the course
- b) **UML models to the LutaML model layer** ✓
- c) PDF to HTML
- d) YAML to JSON
*Explanation:* lutaml-uml bridges UML models into the LutaML model layer.

## D3 — EXPRESS and Expressir

**Q8.** What is EXPRESS?
- a) **a data-modelling language** ✓
- b) a PDF template
- c) a flavor
- d) a font
*Explanation:* EXPRESS is the data-modelling language of information standards.

**Q9.** What does Expressir do?
- a) renders HTML
- b) publishes releases
- c) manages fonts
- d) **parses and queries EXPRESS schemas** ✓
*Explanation:* Expressir parses and queries EXPRESS schemas.

**Q10.** What is generated from an EXPRESS schema?
- a) fonts
- b) exam tasks
- c) **definitions and tables** ✓
- d) release channels
*Explanation:* Term definitions, attribute tables, rules are generated from the schema.

## D4 — Glossarist vocabularies

**Q11.** What is a Glossarist concept set?
- a) a release channel
- b) **a managed vocabulary of concepts with definitions and sources** ✓
- c) a font collection
- d) a CI workflow
*Explanation:* A concept set is a managed vocabulary.

**Q12.** What does a Glossarist dataset carry?
- a) **the concepts of a vocabulary in portable data form** ✓
- b) rendered PDFs
- c) release tags
- d) exam answers
*Explanation:* The dataset is the portable form of the vocabulary.

**Q13.** How does a document use a managed vocabulary?
- a) it copies definitions by hand
- b) it screenshots the glossary
- c) it cannot
- d) **its terms resolve from the concept set** ✓
*Explanation:* Terms resolve from the managed concept set.

## D5 — Document integration (metanorma-plugin-lutaml)

**Q14.** What does metanorma-plugin-lutaml do?
- a) publishes releases
- b) runs the registry
- c) **connects a document to a model and generates content from it** ✓
- d) renders fonts
*Explanation:* The plugin integrates model-driven content into a document.

**Q15.** What does a diagram block render?
- a) a table of contents
- b) **a UML view of the queried entities** ✓
- c) a font list
- d) a release history
*Explanation:* A diagram block renders the queried entities.

**Q16.** What determines a generated table's columns?
- a) **the model entities' attributes** ✓
- b) the flavor
- c) the page size
- d) the reviewer
*Explanation:* The entity attributes become the table columns.

**Q17.** What happens to generated content when the model changes?
- a) it stays fixed
- b) it is deleted
- c) it becomes a footnote
- d) **it is regenerated on rebuild** ✓
*Explanation:* Generated content regenerates from the model.

## D6 — Model change and regeneration workflow

**Q18.** What is the regeneration delta?
- a) a font metric
- b) a release channel
- c) **the before/after difference in the document after a model change** ✓
- d) a git branch
*Explanation:* The delta is the document difference caused by the model change.

**Q19.** Why is the regeneration delta important?
- a) it sets the language
- b) **it is the proof of model-drivenness and a critical gate** ✓
- c) it makes PDFs smaller
- d) it signs commits
*Explanation:* It proves the document really regenerates from the model.

**Q20.** A document change appears with no model reason. What is it?
- a) **a defect** ✓
- b) a feature
- c) a release
- d) a credential
*Explanation:* An unexplained document change is a defect.
