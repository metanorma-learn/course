# MNCA — Official practice question set v0.1 (20 items)

Free on-ramp (AWS Skill Builder pattern). Domain-scored diagnostics: each item
maps to a blueprint domain; review mode shows the answer + per-option
explanation immediately; timed mode simulates the gate. A full 30-item mock
(timed, domain-scored) ships alongside — see TODOs in the README.

## D1 — Fundamentals, toolchain & collaboration

**Q1.** An organization wants its standards to carry its own covers, brand
colors, notices, and translated labels — while using the ISO flavor's document
structure unchanged. What is the correct mechanism?
- a) fork the ISO flavor and edit its code
- b) **define a taste on the ISO base flavor** ✓
- c) override styles inside each document's source
- d) modify flavor settings in `metanorma.yml`
*Explanation:* tastes are configuration-only overlays (attributes, i18n,
notices, stylesheets) on a base flavor; they cannot change document structure
or validation — and no code is written. (b) is exactly that surface.

**Q2.** Which command compiles a document to HTML and PDF?
- a) `metanorma build doc.adoc --formats html,pdf`
- b) `metanorma compile -t iso -x html,pdf doc.adoc` ✓
- c) `mn compile doc.adoc -f html -f pdf`
- d) `metanorma -x html,pdf --type iso doc.adoc`
*Explanation:* `compile` with `-t` (flavor) and `-x` (extension list). The
others are not the CLI's grammar.

**Q3.** Your changes are on a feature branch and a reviewer requested a fix.
What is the correct flow?
- a) push a new commit to the branch addressing the comment ✓
- b) delete the branch and open a new PR
- c) commit directly to main, then update the PR
- d) force-push a rewritten history over the review comments
*Explanation:* reviews iterate on the branch; (c) bypasses review, (d) destroys
review context.

**Q4.** The organization's taste localizes "Foreword" into your working
language, but your build shows English. Most likely cause?
- a) the document's `:language:` header attribute is wrong ✓
- b) Metanorma does not localize UI labels
- c) the PDF renderer ignores i18n dictionaries
- d) you must hand-translate every label in the document body
*Explanation:* label localization follows the document's declared language;
hand-typed labels are the anti-pattern.

## D2 — Document structure & metadata

**Q5.** Which attribute drives the document's identifier (e.g. `ISO 12345:2026`)?
- a) `:title:`
- b) `:docnumber:` (with edition/date attributes) ✓
- c) `:id:`
- d) the filename of the `.adoc` source
*Explanation:* the identifier derives from docnumber + part + edition +
stage/year, per flavor rules — not from title or filename.

**Q6.** Where does the *Scope* of a standard belong?
- a) front matter, unnumbered
- b) **clause 1 of the body** ✓ (per usual standards layout, flavor-controlled)
- c) an informative annex
- d) the abstract
*Explanation:* Scope is the first numbered body clause; foreword/abstract are
front matter, annexes are back matter.

## D3 — Content authoring

**Q7.** Which is a correctly formed numbered formula block?
- a) `[equation]` with the formula in prose
- b) `[stem]` delimited block containing the LaTeX/AsciiMath ✓
- c) `` `x = y` `` inline code
- d) an image of the equation
*Explanation:* `stem` blocks are the mechanism; they number and render via
MathML.

**Q8.** A definition is reused from another standard. Correct encoding?
- a) copy the definition text into the term
- b) the term with a `[.source]` block citing the reference and locality ✓
- c) a footnote on the term
- d) a comment marking it as external
*Explanation:* sourced terms cite provenance; unattributed reuse is both wrong
editorially and rejected by validation.

**Q9.** Difference between an admonition note and an EXAMPLE block?
- a) none — interchangeable
- b) EXAMPLE is a formal requirements artifact
- c) notes carry auxiliary statements; EXAMPLE is an illustration block, both
  rendered and numbered distinctly ✓
- d) notes are never allowed in annexes
*Explanation:* block kinds carry document-model meaning; the flavor renders
them differently.

## D4 — Bibliography & citations

**Q10.** Correct bibliography entry with anchor?
- a) `[ref] ISO 123:2020`
- b) `* [[[iso123,ISO 123:2020]]], _Standard title_` ✓
- c) `.. [iso123] ISO 123:2020`
- d) `:ref-iso123: ISO 123:2020`
*Explanation:* the triple-bracket anchor defines the citation id and display
form; the others are not Metanorma bibliography syntax.

**Q11.** When is a reference *normative*?
- a) when it appears in the Bibliography
- b) when compliance with the document requires compliance with it ✓
- c) when it is published by the same body
- d) when it has a DOI
*Explanation:* normativity follows from use, not provenance; normative
references live in their own clause.

## D5 — Requirements encoding (ModSpec)

**Q12.** Where does a requirement's identifier go?
- a) the block title
- b) the `[%metadata]` definition list inside the `[requirement]` block (`identifier:: /req/…`) ✓
- c) a document attribute
- d) the filename
*Explanation:* `[%metadata]` with `identifier::` is the verified encoding;
identifiers are what get cross-referenced and extracted.

**Q13.** Which block declares a conformance class and binds it to a
requirements class?
- a) `[requirement,type=conformance]`
- b) `[conformance_class]` with `target::` pointing at the requirements class ✓
- c) `[%conf]`
- d) a table mapping tests to requirements
*Explanation:* `[conformance_class]` blocks carry identifier, target,
classification, and `conformance-test::` entries.

**Q14.** Which are the three directive block types Metanorma supports?
- a) must / should / may
- b) requirement / recommendation / permission ✓
- c) mandatory / optional / deprecated
- d) test / class / suite
*Explanation:* the ModSpec-derived triad; `type=` attributes refine further
(e.g. `conformance_test`).

## D6 — Data-driven authoring

**Q15.** Correct yaml2text block opening?
- a) `[yaml2text]` alone with the path in the body
- b) `[yaml2text,data.yaml,data]` ✓
- c) `:yaml2text: data.yaml`
- d) `include::data.yaml[data]`
*Explanation:* the block attribute list carries file path and context name;
the body is the template.

**Q16.** Which template language do yaml2text/json2text bodies use?
- a) ERB
- b) Liquid ✓
- c) Mustache
- d) plain string interpolation
*Explanation:* full Liquid — variables, `if/case`, filters, loops.

## D7 — Localization & multilingual

**Q17.** A bilingual column-format document requires —
- a) two separate documents linked by an index
- b) the language pair declared and both languages entered per block ✓
- c) post-processing in the PDF renderer
- d) a taste
*Explanation:* column format is a document-level construct driven by declared
languages, not external tooling.

**Q18.** Where do localized section labels (e.g. "Foreword") come from?
- a) hand-written per document
- b) the flavor's i18n resources (and the org taste's overrides) ✓
- c) the build system's locale
- d) Relaton
*Explanation:* labels resolve from flavor/taste dictionaries keyed by the
document language.

## D8 — Legacy conversion

**Q19.** After converting a DOCX, what must accompany the resulting source?
- a) nothing — the build passing is sufficient
- b) a conversion-decision report: losses, decisions, follow-ups ✓
- c) the original DOCX committed alongside
- d) a note in the foreword
*Explanation:* the report is the accountability artifact; a green build does
not prove equivalence.

**Q20.** How is a conversion verified?
- a) diff of the `.adoc` against the `.docx` text
- b) build both and compare rendered outputs + structural spot checks against the original ✓
- c) reviewer opinion
- d) it cannot be verified
*Explanation:* verification compares rendered artifacts and structure against
the original — content, structure, references.
