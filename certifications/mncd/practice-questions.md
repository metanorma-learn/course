# MNCD — Official practice question set v0.1 (20 items)

Free on-ramp (AWS Skill Builder pattern). Domain-scored diagnostics: each item
maps to a blueprint domain; review mode shows the answer + per-option
explanation immediately; the timed mock (30 min, domain-scored) runs on the
learn-site practice page.

## D1 — Customization tier decisioning

**Q1.** What is a taste?
- a) a new document model
- b) a CSS file only
- c) a fork of Metanorma
- d) **an organisation's configuration overlay on a base flavor** ✓
*Explanation:* A taste is a configuration overlay on a base flavor.

**Q2.** What can a taste change?
- a) the product code
- b) the standard's clauses
- c) **configuration: attributes, labels, notices, stylesheets** ✓
- d) document structure and validation
*Explanation:* A taste changes configuration, not structure or validation.

**Q3.** A brief needs a new clause structure. What do you do?
- a) ignore it
- b) **escalate - beyond a taste** ✓
- c) write a taste anyway
- d) change the CSS
*Explanation:* New structure escapes the taste surface: escalate to upstream or engagement.

## D2 — Taste engineering (TasteConfig, inheritance, packaging)

**Q4.** What declares a taste?
- a) **TasteConfig - the attributes and defaults** ✓
- b) a PDF template
- c) a flavor gem
- d) a processor
*Explanation:* TasteConfig declares the taste's overrides and defaults.

**Q5.** What does base-taste mean?
- a) a separate flavor
- b) a font
- c) a release channel
- d) **a taste chained on another taste** ✓
*Explanation:* base-taste chains a taste on another taste.

**Q6.** In an inheritance chain, which value wins?
- a) the oldest
- b) the default always
- c) **the nearest declared value** ✓
- d) the first ever declared
*Explanation:* The nearest declaration wins.

**Q7.** How is a taste consumed?
- a) by a commit message
- b) **as a referenced package** ✓
- c) by copying it into each repo
- d) by editing the flavor
*Explanation:* Consumers reference the taste package.

**Q8.** Where is the taste tested?
- a) **on the whole fixture corpus** ✓
- b) on one document only
- c) never
- d) in the exam only
*Explanation:* Rendering QA runs on the whole corpus.

**Q9.** What does a taste package contain?
- a) only a CSS file
- b) only the font
- c) only the exam task
- d) **config, theme, assets and dictionaries** ✓
*Explanation:* A taste package is the config, theme, assets and dictionaries.

## D3 — HTML renderer theming

**Q10.** What is the theme layer?
- a) the release process
- b) the exam
- c) **the presentation: CSS tokens, typography, colours** ✓
- d) the document model
*Explanation:* The theme is the presentation layer of the HTML output.

**Q11.** What should the theme change?
- a) the flavor
- b) **design tokens and presentation** ✓
- c) document structure
- d) validation rules
*Explanation:* The theme changes presentation only.

**Q12.** What belongs on the rendering QA checklist?
- a) **covers, headers/footers, labels, stage styling** ✓
- b) commit messages
- c) the exam score
- d) the font license
*Explanation:* Rendering QA covers cover, headers/footers, labels and stage styling.

## D4 — Presentation assets and i18n dictionaries

**Q13.** What presentation assets does a taste carry?
- a) fonts only
- b) exam tasks
- c) release channels
- d) **covers, notices, logos, copyright block** ✓
*Explanation:* Covers, notices, logos and the copyright block are presentation assets.

**Q14.** What is an i18n dictionary in a taste?
- a) a template
- b) a release
- c) **the mapping of label keys to localized wording** ✓
- d) a font file
*Explanation:* It maps label keys to the organization's localized wording.

## D5 — Fontist: manifests, licensing, embedding

**Q15.** What does a Fontist manifest declare?
- a) the exam
- b) **the fonts a document needs - family, styles, source** ✓
- c) the document text
- d) the release channel
*Explanation:* Fontist declares fonts and styles, and the build provisions them.

**Q16.** What must be recorded with a brand font?
- a) **its license and embedding permission** ✓
- b) the author name
- c) the page count
- d) the color
*Explanation:* The font license and embedding permission must be recorded.

**Q17.** How do you verify the font is in the PDF?
- a) look at page 1 only
- b) trust the build machine
- c) ask the reviewer
- d) **check that the PDF embeds it, in the document properties** ✓
*Explanation:* Verify embedding in the PDF document properties.

## D6 — Versioning, distribution, upgrade QA

**Q18.** What does the taste package's version name?
- a) the document count
- b) the exam score
- c) **the state of the brand configuration** ✓
- d) the font size
*Explanation:* The version names the brand configuration state.

**Q19.** What must accompany the distributed package?
- a) a license key
- b) **consuming-repo instructions** ✓
- c) a password
- d) a certificate
*Explanation:* Consumers need instructions: base, declaration, update path.

**Q20.** What is the upgrade QA?
- a) **building the corpus against an upgraded base flavor** ✓
- b) renaming the taste
- c) deleting old versions
- d) changing the color
*Explanation:* Test the corpus with the base-flavor minor upgrade.
