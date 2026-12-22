# MNCP — Cram sheet v0.1

The last-day review (the Pearson *Exam Cram* artifact): everything below is
assumed at exam time.

## The toolchain

- `metanorma-release package` — package compiled documents
- `metanorma-release release --platform github --token $GITHUB_TOKEN` — publish
- `metanorma-release aggregate` — registry: file tree + `index.json`
- per-repo `metanorma.release.yml` (routing), per-site `metanorma.aggregate.yml`
  (discovery, channels, display categories, file routing, output_dir)

## Channels and routing

- channels: `public/standards`, `public/reports`, `internal`
- routing matches slug pattern, stage, doctype
- drafts → a non-public channel; `include_drafts: false` keeps drafts out
- members-only channel → not in a public aggregate's subscription

## Identifiers

- identifier comes from the RXL metadata compiled from the document header
- slug strategies: default, and `version` (versioned publisher documents)
- non-default document → its own rule and slug strategy
- the tag name conforming to the strategy is the proof

## Lifecycle

- stage 60 → `public/standards`
- errata/amendment: its own release, with its version and relation to the original
- withdrawal: recorded (withdrawn entry); the identifier is not silently reused

## Adoption and collections

- adoption mode: embedded / referenced / co-published
- co-publication records both identifiers and the shared channel
- collection: member list and order; cross-links resolve
- discovery: organisation + topic

## Registry

- `index.json` validated against the JSON Schema — `validate_schema` is critical
- file routing: by-document / flat / by-format
- display categories map doctypes to site sections

## CI and cache

- reusable release workflow: triggers, permissions, secrets; path triggers
- aggregate cache → incremental: unchanged repositories skipped (log shows it)
- proof: push → release → aggregate → site, no manual steps

## Exam

- 8 tasks, 4 h
- critical gates: schema-valid registry with the expected document set; CI loop
  green end to end with the cache persisted; ≥80% of points
