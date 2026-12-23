# Learn programme — improvements audit (5-pass)

Audit of metanorma-learn/course + learn-site. Started 2026-12-23.

## Pass 1 — initial sweep

### Website (learn-site)

1. **Mobile nav missing.** `Nav.astro` renders links in `hidden ... md:flex`; below
   md there is no menu at all (only the logo). Add a mobile menu.
2. **No 404 page** (`src/pages/404.astro` absent).
3. **No canonical / OG / Twitter meta;** `<title>` on home renders
   "Learn Metanorma | Metanorma Learn" (suffix duplication).
4. **Certificate page has two `<h1>`** (pending heading + certificate heading)
   — hidden one remains in the DOM.
5. **Progress accessibility:** progress bar has no `role=progressbar` / aria
   values; the mark-complete button has no `aria-pressed`.
6. **No robots.txt / sitemap.**
7. **No search** (architecture lists search among the self-serve features).
8. Track module list has no done/undone indicator (progress only at the top).

### Content / design (course)

9. Instructor kit covers the author track only (bootcamp agenda); no
   instructor-led material for publisher / model-driven / developer / editorial.
10. Candidate-facing `exam-tasks.adoc` exists only for MNCA; MNCP/MNCM/MNCD
    have task lists only inside their blueprints.
11. No course release / tag / CHANGELOG (versioning policy exists, no release).
12. Capability map has no mapping for the editorial track (documented as
    delivery-specific; could state it in the map file).
13. No FAQ document.
14. Credentials: definitions + procedure exist, but no issuance/verification
    implementation (a script or checked example credential).
15. No tests for `scripts/build-manifest.mjs` / `scripts/audit.py`.
16. Learn-site data is committed; nothing checks it is fresh relative to
    `course` (no sync check in CI).

### Docs

17. architecture "current state / next" may be stale after later work — recheck.
18. Certification page details only MNCA (domains table); the other three cards
    just show claim + track links.

## Pass 2 — website deep check (re-read list; probed dist)

19. **`aria-current` never set** on the active nav link (0 pages) — add for orientation.
    Home `<title>` duplication confirmed: "Learn Metanorma | Metanorma Learn".
20. Confirmed healthy: 0 duplicate ids, all pages have description, all `<img>`
    have alt, html lang set, 1513 internal links / 0 broken, h1=1 except the
    certificate pages (item 4).
21. No `<link rel="canonical">`, no og:title/description/url, no twitter meta
    (BaseLayout only sets title + description).
22. No robots.txt and no sitemap in dist — confirmed.
23. Nav links lack an explicit `aria-label` per link (fine) but no mobile menu;
    site search absent (architecture lists search).
24. `dist/404.html` absent.
25. BaseLayout has no `astropage` OG image; no structured data (schema.org
    Course/CourseInstance) — nice-to-have for discovery.

## Pass 3 — implementation check (scripts, data, CI)

26. **Site data freshness is not checked in CI.** `manifest.json` and
    `capability-map.json` in learn-site are verified equal to course now, but
    nothing enforces it (no cross-repo sync check). Also the sync script requires
    `asciidoctor` on PATH; CI does not run it.
27. **No `astro check` / type check script** in `package.json`
    (no `@astrojs/check`); CI runs build only.
28. **No tests** for `scripts/build-manifest.mjs`, `scripts/audit.py`,
    `src/lib/progress.ts`.
29. `scripts/audit.py` checks manifest↔sources, capability-map refs, links, JSON
    but does not check: CIE delivery module structure (units/KC lists),
    duplicate capability-map unit references across credentials, or that
    `labs/fixtures` match the fixtures spec.
30. `build-manifest.mjs` hard-codes TRACK_ORDER/TRACK_TITLES (adding a track
    needs an edit); acceptable but a convention worth documenting.
31. `docs/architecture.adoc` is stale: `:rev: 2026-12-22`; "Current state" still
    says "the MNCA certification artifacts ... and the other credential
    blueprints" (the other three now have handbooks, practice, cram, badges) and
    omits the progress/certificate and per-credential practice additions.
32. `docs/architecture.adoc` "Next" section is dated (says "Publish learn-site
    once visibility is decided" — ok — but no mention of the remaining
    improvements).
33. No `CHANGELOG.md`/release tags despite the versioning policy
    (releases: none in either repo).
34. `credentials/README.adoc` procedure is prose only; no issuance script or
    sample credential file to validate the schema — a small verifier/issuer
    helper would complete it.
35. `learn-site` has no fallback for `<noscript>` on the quiz/progress buttons
    (still renders questions but buttons no-op without JS — acceptable; note).
36. `site.webmanifest` came from metanorma.org; its name/short_name/icons may
    not match "Metanorma Learn" — check.

## Pass 4 — design/content check (re-read; cross-checks)

37. **Stale generated artifact: `instructor-kit/knowledge-check-answers.adoc`**
    covers only the original author+editorial modules — it is missing author
    Module 11 and the publisher / model-driven / developer tracks (it was
    generated when the manifest had 18 modules). Regenerate after manifest changes.
38. **Track ordering:** the author track's Orientation module is numbered 6
    (after modules 1–5), so both the track page and the site show orientation
    sixth. Either renumber or make the order explicit (manifest `order`, or a
    "start here" marker).
39. **Content overlap:** author module 6 unit 6.4 (Anatomy of a document
    repository) repeats module 1 unit 1.2 (what lives in a repository).
40. **CIE delivery is not covered by the audit script** — its 12 modules were
    checked by hand (19 units each, 30 answers: 6×5) but `scripts/audit.py`
    doesn't validate them (structure, KC counts, links, outline totals).
41. `public/site.webmanifest` still says name "Metanorma" (from metanorma.org) —
    should be "Metanorma Learn".
42. `/tracks/` lists the editorial (IHO delivery) track alongside credential
    tracks with no note that it is not tied to a credential.
43. Certification page detail: MNCA has the full domain table; MNCP/MNCM/MNCD
    cards show only claim + links (no domains/weights).
44. `astroad`/docs: the "Next" list in architecture does not include this
    improvements backlog.
45. No `<link rel=preload>` for the two logo SVGs / font display note (minor).
46. No **table of contents / prev-next inside module** beyond top/bottom nav (ok).
47. The site has no `favicon` `sizes` issue; fine.
48. No **sitemap/robots** (dup of 22) — dedupe in pass 5.

## Pass 5 — consolidated, prioritised (dedupe of all passes)

Legend: P0 = correctness / quick + visible; P1 = valuable next; P2 = nice-to-have.

### P0 — fix now (correctness / finish the unfinished)

| # | Where | Item |
|---|---|---|
| A1 | course `instructor-kit/knowledge-check-answers.adoc` | **stale**: missing author Module 11 + publisher/model-driven/developer tracks (generated at 18 modules). Regenerate from manifest. |
| A2 | learn-site `tracks/[track]/certificate.astro` | two `<h1>` (pending + certificate); use h2 for pending block. |
| A3 | learn-site `BaseLayout` | home title renders "Learn Metanorma \| Metanorma Learn" — avoid suffix when title already names the site. |
| A4 | learn-site `public/site.webmanifest` | name "Metanorma" → "Metanorma Learn". |
| A5 | learn-site `Nav.astro` | no mobile navigation below md (links hidden, no menu). Add a mobile menu. |
| A6 | learn-site | no 404 page; add `src/pages/404.astro`. |
| A7 | learn-site BaseLayout | add canonical URL, og:title/description/url (+ twitter:card). |
| A8 | learn-site | progress bar: role=progressbar/aria-valuenow; mark-complete: aria-pressed; nav: aria-current="page". |
| A9 | course `docs/architecture.adoc` | `:rev:` date and "Current state" stale (other-credential artifacts now exist; progress/certificate + per-credential practice missing). |

### P1 — next improvements

| # | Where | Item |
|---|---|---|
| B1 | course `scripts/audit.py` | validate CIE delivery modules (structure, KC count 5, outline totals) + duplicate capability-map refs + fixtures presence. |
| B2 | course | candidate-facing `exam-tasks.adoc` for MNCP/MNCM/MNCD (only MNCA has one). |
| B3 | course `instructor-kit/` | instructor kits for publisher/model-driven/developer/editorial tracks. |
| B4 | course manifest / site | author-track ordering: Orientation is Module 6 — add an explicit order/"start here", or renumber. |
| B5 | course `motc/author` | 6.4 duplicates 1.2 (repository anatomy) — dedupe. |
| B6 | learn-site | robots.txt + sitemap. |
| B7 | learn-site CI | freshness check: site data vs course `manifest.json`/`capability-map.yml`; or document the sync procedure. |
| B8 | learn-site | `astro check` script + run in CI; add tests for progress lib / scripts. |
| B9 | learn-site | module list per track: show done state (check mark) per module. |
| B10 | course | credentials: an issuance/verifier helper or a validated sample credential (schema exists, no consumer). |
| B11 | course | CHANGELOG / release tag (versioning policy exists; no releases). |
| B12 | learn-site `/tracks/` | note the editorial track is delivery-specific (not credential-mapped). |

### P2 — nice to have

| # | Where | Item |
|---|---|---|
| C1 | learn-site | search page (architecture lists search). |
| C2 | course | FAQ document. |
| C3 | learn-site `/certification/` | show domain tables for MNCP/MNCM/MNCD, not just MNCA. |
| C4 | course `capability-map.yml` | state in the file that the editorial track is not mapped. |
| C5 | learn-site | schema.org structured data; preload logos. |
| C6 | course | CHANGELOG note for build-manifest hard-coded TRACK_ORDER convention. |
| C7 | learn-site | `<noscript>` note for quiz/progress controls. |
| C8 | course docs | reference this improvements list from architecture "Next". |

Counts: P0 9, P1 12, P2 8 — 29 actionable items after dedupe.
