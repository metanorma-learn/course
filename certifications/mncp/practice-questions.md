# MNCP — Official practice question set v0.1 (20 items)

Free on-ramp (AWS Skill Builder pattern). Domain-scored diagnostics: each item
maps to a blueprint domain; review mode shows the answer + per-option
explanation immediately; the timed mock (30 min, domain-scored) runs on the
learn-site practice page.

## D1 — Publication architecture and toolchain (metanorma-release)

**Q1.** Which command publishes the packaged documents as a release?
- a) metanorma-release package
- b) metanorma-release aggregate
- c) metanorma compile
- d) **metanorma-release release** ✓
*Explanation:* The release command publishes the package to the platform with channel metadata.

**Q2.** Which command packages compiled documents without publishing?
- a) metanorma-release aggregate
- b) metanorma compile
- c) **metanorma-release package** ✓
- d) metanorma-release release
*Explanation:* package builds the archives without publishing.

**Q3.** What is the output of metanorma-release aggregate?
- a) a ZIP only
- b) **a registry: a file tree plus index.json** ✓
- c) a PDF
- d) a git tag
*Explanation:* Aggregation writes the registry file tree and index.json.

## D2 — Channels and distribution governance

**Q4.** What is a channel?
- a) **a distribution label that says who may see the release** ✓
- b) a git branch
- c) a flavor
- d) a document chapter
*Explanation:* A channel is the distribution label of a release.

**Q5.** Which fields can a routing rule match?
- a) page count, font, colour
- b) the author's email
- c) the commit hash
- d) **slug pattern, stage, doctype** ✓
*Explanation:* Routing rules match slug pattern, stage or doctype.

**Q6.** What does include_drafts: false do in aggregation?
- a) publishes drafts
- b) ignores channels
- c) **excludes draft releases** ✓
- d) deletes drafts
*Explanation:* It keeps draft releases out of the aggregation.

## D3 — Identifiers and slug strategies

**Q7.** Where does a document's release identifier come from?
- a) the README
- b) **the bibliographic record (RXL) compiled from the document header** ✓
- c) the tag name typed by the release manager
- d) the repository name
*Explanation:* The identifier comes from the metadata compiled from the document header.

**Q8.** When is the version slug strategy used?
- a) **when the identifier alone does not identify the release - a versioned publisher document** ✓
- b) every time
- c) never
- d) for internal drafts only
*Explanation:* The version strategy adds the version component for versioned publisher documents.

## D4 — Lifecycle: stage-based routing, errata and withdrawal

**Q9.** Which stage routes a document to the public standards channel?
- a) stage 10 draft
- b) stage 0
- c) never - stage is not a routing criterion
- d) **stage 60 - the published standard** ✓
*Explanation:* The published standard stage routes to the public channel.

**Q10.** How is an amendment released?
- a) by a comment
- b) by deleting the original
- c) **as its own release, with its version and relation to the original** ✓
- d) by editing the original release
*Explanation:* An amendment is its own release, related to the original it corrects.

**Q11.** What happens to a withdrawn identifier?
- a) it is replaced by a new number
- b) **the document stays as a withdrawn entry; the identifier is not silently reused** ✓
- c) it is deleted and may be reused immediately
- d) nothing is recorded
*Explanation:* Withdrawal is recorded; a published identifier is not silently reused.

## D5 — Adoption and cross-SDO co-publication

**Q12.** What does an adoption's declared mode state?
- a) **whether the adopted text is embedded, referenced or co-published** ✓
- b) the file format
- c) the price
- d) the page count
*Explanation:* The mode declares how the adopted standard is included.

**Q13.** What does a co-publication record?
- a) only the title
- b) only the author
- c) nothing
- d) **both identifiers and the shared channel** ✓
*Explanation:* Co-publication records both parties' identifiers and the shared channel.

## D6 — Collections and cross-linking

**Q14.** What is a collection?
- a) a git branch
- b) a theme
- c) **a group of related documents that cross-reference each other** ✓
- d) a single PDF
*Explanation:* A collection groups related documents and their cross-links.

**Q15.** How does aggregation discover repositories?
- a) by commit hash
- b) **by organisation and topic** ✓
- c) by manual list only
- d) by file name
*Explanation:* Discovery scans organisations filtered by a topic.

## D7 — Registry sites and display categories

**Q16.** What does validate_schema check?
- a) **index.json against the registry JSON Schema** ✓
- b) PDF fonts
- c) commit signatures
- d) release notes
*Explanation:* validate_schema validates the registry index against the schema.

**Q17.** Which is a file routing mode?
- a) by-author
- b) by-font
- c) by-mail
- d) **by-document** ✓
*Explanation:* File routing modes include by-document, flat, by-format.

## D8 — CI automation and caching

**Q18.** What makes aggregation incremental?
- a) a faster network
- b) deleting old releases
- c) **a cache that skips unchanged repositories** ✓
- d) a smaller file
*Explanation:* The aggregate cache skips unchanged repositories.

**Q19.** What are the three configuration points of a release workflow?
- a) tags, branches, commits
- b) **triggers, permissions, secrets** ✓
- c) fonts, colours, logos
- d) pages, margins, headers
*Explanation:* Triggers, permissions and secrets.

**Q20.** What is the proof of a publishing pipeline?
- a) **the full loop push, release, aggregate, site runs without manual steps** ✓
- b) the config looks good
- c) one command works
- d) a release note
*Explanation:* The loop from push to site is the proof.
