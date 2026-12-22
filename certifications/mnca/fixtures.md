# MNCA — Lab & exam fixture specification v0.1

What the labs and the exam run against. Fixtures are ordinary repositories
built from the org template pattern; nothing in them is product code.

## Fixture A — `mnca-doc` (document repo, most author-track labs)

A document repository in the standard layout:

```
metanorma.yml            # collection config (single doc)
metanorma.release.yml    # routing stub (unused by MNCA; present for realism)
sources/
  cc-18011.adoc          # partially authored document (header complete, body stubs)
  sections/*.adoc        # include stubs
  data.yaml              # dataset for the yaml2text lab
  data.json              # dataset for the json2text lab
taste/                   # the org taste, consumed read-only
```

Labs state which stubs to complete; the pristine build must pass *before* the
first lab instruction ("toolchain builds the pristine fixture").

## Fixture B — `legacy-draft.docx` (conversion corpus, Module 10 lab, exam task)

A deliberately realistic Word draft containing: 6+ pages; 2 tables (one with
spanning cells and a footnote); 1 figure with caption; 3 footnotes; 5
bibliographic references (2 with localities cited in text); prose requirements
not yet in ModSpec form; one bilingual passage; at least two conversion traps
(mis-styled headings, an unstyled cross-reference). Generated once, versioned,
checksum-pinned — candidates must not regenerate it.

## Fixture C — `mnca-broken` (break-fix corpus, Module 4 lab)

The fixture A document with five seeded defects, one per top validation-failure
class (unresolved Xref, unresolved reference, malformed terms section,
requirement missing from extraction, undeclared language pair). The lab is
"make it build and explain each fix".

## Exam environment

- GitHub Codespace (or local pinned toolchain) from the **exam fixture repo**:
  Fixture A variant with the exam drafts, plus Fixture B.
- Devcontainer: Metanorma toolchain image, required fonts pre-provisioned
  (Fontist), git identity configured, no network dependencies beyond the toolchain.
- Deliverables: a pushed branch containing sources, build outputs, and the
  conversion report; graded against [blueprint.md](blueprint.md) rubrics.

## Build status

| Item | Where | Status |
|---|---|---|
| Fixture A repo | `labs/fixtures/mnca-doc/` | done |
| Fixture B DOCX | `labs/fixtures/legacy-draft.docx` (generator: `generate-fixture-b.py`) | done — sha256 `1bfd16882b74fda7d9367ce4bce1f6a061ce333ed1a3826d382c45201e504752` |
| Fixture C defects | `labs/fixtures/mnca-broken/` | done |
| Devcontainer | `labs/template/.devcontainer/devcontainer.json` | done (Metanorma image) |
