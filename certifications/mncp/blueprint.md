# MNCP — Metanorma Certified Publisher — Exam Blueprint v1.0

- **Credential:** Metanorma Certified Publisher (MNCP) — [issue #8](https://github.com/metanorma-learn/course/issues/8)
- **Claim:** operate an SDO publishing program end-to-end on the standard toolchain — route documents to distribution channels, release editions under correct identifier strategies, automate the build, aggregate a multi-repo corpus into a schema-validated registry, and manage adoption, collections, lifecycle, and obsolescence.
- **Blueprint version:** 1.0 (2026-09-30).
- **Reference deployment:** the CalConnect Standards Registry pattern — document repos (topic `metanorma-release`) → releases → `metanorma-release aggregate` → registry site. The exam fixture IS a miniature of it.

## Exam format

| Aspect | Specification |
|---|---|
| Model | Performance-based: build and operate a miniature publishing registry |
| Duration | One session, 4 hours |
| Environment | Fixture corpus of three document repositories (template pattern) + registry-site skeleton, in a browser workspace |
| Tasks | 8 (below) |
| Scoring | Rubric: all critical gates (schema validation, channel map, tag naming, CI loop green) AND ≥80% of points |
| Prerequisites | MNCA recommended |
| Validity | TODO (issue #12) |

## Domains and weightings

| # | Domain | Weight |
|---|--------|--------|
| 1 | Publication architecture & toolchain (`metanorma-release`: package / release / aggregate) | 15% |
| 2 | Channels & distribution governance | 15% |
| 3 | Identifiers & slug strategies | 10% |
| 4 | Lifecycle: stage-based routing, errata & withdrawal | 15% |
| 5 | Adoption & cross-SDO co-publication | 10% |
| 6 | Collections & cross-linking | 10% |
| 7 | Registry sites & display categories | 10% |
| 8 | CI automation & caching | 15% |

## Exam tasks

1. **Routing:** author `metanorma.release.yml` per repo — slug-pattern / stage / doctype rules (drafts → `internal`, stage-60 standards → `public/standards`, reports → `public/reports`). *D2, D4*
2. **Identifiers:** configure tag/slug strategy, including one non-default publisher document (forces the `version` strategy). *D3*
3. **Release:** run `metanorma-release release`; verify tags and release-embedded channel metadata. *D1*
4. **Aggregation:** author `metanorma.aggregate.yml` — org+topic discovery, channel subscription, display categories incl. amendments/corrigenda, file routing, `data_dir`. *D1, D7*
5. **Registry:** run `metanorma-release aggregate`; verify incremental cache skips unchanged repos; pass `validate_schema` (index vs JSON schema). *D7* — **critical gate**
6. **Automation:** wire the reusable release CI workflow (path triggers, permissions, secrets); persist the aggregate cache; prove push → release → registry → site with no manual steps. *D8* — **critical gate**
7. **Governance:** members-only channel exclusion; `include_drafts` policy; process an errata/amendment release; adopt an external standard (embed, declared mode) into a cross-linked collection. *D2, D4, D5, D6*
8. **Obsolescence:** execute a withdrawal flow end-to-end. *D4*

## Sample rubric extract

- every document's channel assignment matches the routing spec (critical)
- tag names conform to the configured slug strategies (critical)
- `documents.json` passes schema validation with the expected document set (critical)
- second aggregation run skips unchanged repos (observable log/behavior)
- CI run green end-to-end; cache persisted between runs
- governance decisions present in config and documented in the run log

## Learning path (summary, ~12h)

| Module | Domain | Hours |
|---|---|---|
| M1 Publication architecture: the release lifecycle, platforms, CLI | D1 | 1.5 |
| M2 Channels & distribution governance | D2 | 1.5 |
| M3 Identifiers & slug strategies | D3 | 1 |
| M4 Lifecycle: stages, routing, errata, withdrawal | D4 | 1.5 |
| M5 Adoption & co-publication | D5 | 1 |
| M6 Collections & cross-linking | D6 | 1 |
| M7 Registry sites & display categories | D7 | 1.5 |
| M8 CI automation & caching | D8 | 1.5 |
| M9 Rehearsal: full 8-task mock in the fixture corpus | all | 1.5 |

## Out of scope

Authoring (MNCA), model integration (MNCM), taste/theme construction (MNCD),
product internals (none of the above).
