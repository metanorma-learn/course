# MNCA — Official practice question set v0.2 (20 items)

Free on-ramp (AWS Skill Builder pattern). Domain-scored diagnostics: each item
maps to a blueprint domain; review mode shows the answer + per-option
explanation immediately; the timed mock (30 min, domain-scored) runs on the
learn-site practice page.

Coverage: all nine MNCA blueprint domains, in blueprint order, under the
canonical domain names of `capability-map.yml`. Item counts track the
weightings: three items for the 15% domains (D3, D5), two for each 10% domain
(D2, D4, D6, D7, D8), and two each for D9 and D1 — the compile-and-outputs items
sit under D9 (5%), so D1 (15%) keeps the flavor-vs-taste and review-loop items.
The key is balanced: five correct answers per letter (a–d).

## D1 — Fundamentals, toolchain & collaboration

**Q1.** An organization wants its standards to carry its own covers, brand
colors, notices, and translated labels — while using the ISO flavor's document
structure unchanged. What is the correct mechanism?
- a) fork the ISO flavor and edit its code
- b) override styles inside each document's source
- c) **define a taste on the ISO base flavor** ✓
- d) modify flavor settings in `metanorma.yml`
*Explanation:* tastes are configuration-only overlays (attributes, i18n,
notices, stylesheets) on a base flavor; they cannot change document structure
or validation — and no code is written. (c) is exactly that surface, and the
organization's taste is consumed, never edited.

**Q2.** Your changes are on a feature branch and a reviewer requested a fix.
What is the correct flow?
- a) **push a new commit to the branch addressing the comment** ✓
- b) delete the branch and open a new PR
- c) commit directly to main, then update the PR
- d) force-push a rewritten history over the review comments
*Explanation:* reviews iterate on the branch; (c) bypasses review, (d) destroys
review context.

## D2 — Document structure & metadata

**Q3.** Which attribute drives the document's identifier (e.g. `ISO 12345:2026`)?
- a) `:title:`
- b) `:id:`
- c) the filename of the `.adoc` source
- d) **`:docnumber:`** (with edition/date attributes) ✓
*Explanation:* the identifier derives from docnumber + part + edition +
stage/year, per flavor rules — not from title or filename.

**Q4.** Where does the *Scope* of a standard belong?
- a) front matter, unnumbered
- b) **clause 1 of the body** ✓ (per usual standards layout, flavor-controlled)
- c) an informative annex
- d) the abstract
*Explanation:* Scope is the first numbered body clause; foreword/abstract are
front matter, annexes are back matter.

## D3 — Content authoring (blocks, tables, figures, formulas, terms)

**Q5.** Which is a correctly formed numbered formula block?
- a) `[equation]` with the formula in prose
- b) `` `x = y` `` inline code
- c) **`[stem]` delimited block containing the LaTeX/AsciiMath** ✓
- d) an image of the equation
*Explanation:* `stem` blocks are the mechanism; they number and render via
MathML.

**Q6.** A definition is reused from another standard. Correct encoding?
- a) copy the definition text into the term
- b) a footnote on the term
- c) a comment marking it as external
- d) **the term with a `[.source]` block citing the reference and locality** ✓
*Explanation:* sourced terms cite provenance; unattributed reuse is both wrong
editorially and rejected by validation.

**Q7.** Difference between an admonition note and an EXAMPLE block?
- a) notes carry auxiliary statements; EXAMPLE is an illustration block, both
  rendered and numbered distinctly ✓
- b) none — interchangeable
- c) EXAMPLE is a formal requirements artifact
- d) notes are never allowed in annexes
*Explanation:* block kinds carry document-model meaning; the flavor renders
them differently.

## D4 — Bibliography & citations (Relaton)

**Q8.** Correct bibliography entry with anchor?
- a) `[ref] ISO 123:2020`
- b) `.. [iso123] ISO 123:2020`
- c) **`* [[[iso123,ISO 123:2020]]], _Standard title_`** ✓
- d) `:ref-iso123: ISO 123:2020`
*Explanation:* the triple-bracket anchor defines the citation id and display
form; the others are not Metanorma bibliography syntax.

**Q9.** When is a reference *normative*?
- a) when it appears in the Bibliography
- b) **when compliance with the document requires compliance with it** ✓
- c) when it is published by the same body
- d) when it has a DOI
*Explanation:* normativity follows from use, not provenance; normative
references live in their own clause.

## D5 — Requirements encoding (ModSpec)

**Q10.** Where does a requirement's identifier go?
- a) the `[%metadata]` definition list inside the `[requirement]` block
  (`identifier:: /req/…`) ✓
- b) the block title
- c) a document attribute
- d) the filename
*Explanation:* `[%metadata]` with `identifier::` is the verified encoding;
identifiers are what get cross-referenced and extracted.

**Q11.** Which block declares a conformance class and binds it to a
requirements class?
- a) `[requirement,type=conformance]`
- b) `[%conf]`
- c) a table mapping tests to requirements
- d) **`[conformance_class]` with `target::` pointing at the requirements class** ✓
*Explanation:* `[conformance_class]` blocks carry identifier, target,
classification, and `conformance-test::` entries.

**Q12.** Which are the three directive block types Metanorma supports?
- a) must / should / may
- b) **requirement / recommendation / permission** ✓
- c) mandatory / optional / deprecated
- d) test / class / suite
*Explanation:* the ModSpec-derived triad; `type=` attributes refine further
(e.g. `conformance_test`).

## D6 — Data-driven authoring (yaml2text / json2text)

**Q13.** Correct yaml2text block opening?
- a) `[yaml2text]` alone with the path in the body
- b) `:yaml2text: data.yaml`
- c) **`[yaml2text,data.yaml,data]`** ✓
- d) `include::data.yaml[data]`
*Explanation:* the block attribute list carries file path and context name;
the body is the template.

**Q14.** Which template language do yaml2text/json2text bodies use?
- a) **Liquid** ✓
- b) ERB
- c) Mustache
- d) plain string interpolation
*Explanation:* full Liquid — variables, `if/case`, filters, loops.

## D7 — Localization & multilingual documents

**Q15.** A bilingual column-format document requires —
- a) two separate documents linked by an index
- b) **the language pair declared and both languages entered per block** ✓
- c) post-processing in the PDF renderer
- d) a taste
*Explanation:* column format is a document-level construct driven by declared
languages, not external tooling.

**Q16.** The org taste localizes "Foreword" into your working language, but the
build shows the English label. Where do localized labels come from, and what is
the likely cause?
- a) hand-written in each document — the author has not translated them
- b) the build system's locale — the runner is set to English
- c) the renderer's bundled strings — the PDF renderer needs a language pack
- d) the flavor's i18n resources plus the taste's overrides, keyed by the
  document's `:language:` — which is wrong here ✓
*Explanation:* labels resolve from flavor/taste dictionaries keyed on the
document language: fix the `:language:` header attribute, never the labels.

## D8 — Legacy conversion (CoraDoc)

**Q17.** After converting a DOCX, what must accompany the resulting source?
- a) **a conversion-decision report: losses, decisions, follow-ups** ✓
- b) nothing — the build passing is sufficient
- c) the original DOCX committed alongside
- d) a note in the foreword
*Explanation:* the report is the accountability artifact; a green build does
not prove equivalence.

**Q18.** How is a conversion verified?
- a) diff of the `.adoc` against the `.docx` text
- b) reviewer opinion
- c) build both and compare rendered outputs + structural spot checks against
  the original ✓
- d) it cannot be verified
*Explanation:* verification compares rendered artifacts and structure against
the original — content, structure, references.

## D9 — Build, outputs & validation

**Q19.** Which command produces HTML, PDF, DOCX and the semantic XML in one
run?
- a) `metanorma build doc.adoc --formats html,pdf,docx,xml`
- b) **`metanorma compile -t iso -x html,pdf,docx,xml doc.adoc`** ✓
- c) `mn compile doc.adoc -f html -f pdf -f docx -f xml`
- d) `metanorma -x html,pdf,docx,xml --type iso doc.adoc`
*Explanation:* `compile` with `-t` (flavor) and `-x` (the extension list); `-o`
sets the output directory. A repository holding several documents declares them
in `metanorma.yml` and builds the collection with `metanorma site generate`.

**Q20.** The build fails and the log lists five errors. Which do you fix first?
- a) the last one — it is the error that stopped the build
- b) the one in the generated XML — validation reads the outputs
- c) all five in one pass, then rebuild once at the end
- d) **the first one — later errors are usually consequences of it** ✓
*Explanation:* read the log from the first error, fix the cause in the source
(not in the output), rebuild; the fix usually clears the cascade.
