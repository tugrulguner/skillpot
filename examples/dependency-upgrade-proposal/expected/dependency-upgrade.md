# SkillPot website: review of #108

## Decision and scope

Proceed with retaining the merged candidate for the historical website checks only.
Defer the first attempt: it fails the range and audit requirements, even before
considering missing compatibility evidence. Do not restore the affected baseline.
This is a retrospective recommendation, not approval to deploy today.

`inputs/sources.md` and `case.json` identify the parent 2c430e1 and candidate
80ddf50 by commit and lock hashes. The intermediate lock has a digest but no commit
or manifest. Scanner data and behavior checks have different scopes. Current safety,
hosted alert closure and runtime exposure are not established by these inputs.

## Resolution and advisory coverage

The root pins Astro as a dependency and Wrangler as a development dependency.
The attempt moves Astro 7.4.2 to 7.5.3; the merged choice is 7.4.14. Both move
Wrangler 4.154.0 to 4.177.0. Follow `case.json` nodes under `node_modules/`:

| Package and advisory IDs (GHSA suffixes) | Base | Attempt | Candidate | Matching options |
| --- | --- | --- | --- | --- |
| astro: mh32-jxcr-mh9f, r3h5-4585-7x3w | 7.4.2 | 7.5.3 | 7.4.14 | base |
| vite: p4f5-76q4-ffq7 | 8.3.5 | 8.4.6 | 8.4.6 | base |
| postcss-selector-parser: 67xj-gfww-g738 | 7.1.7 | 7.2.1 | 7.2.1 | base |
| css-what: 2xp8-p559-r942, 4x64-245j-54h4, 9j36-46c5-8qff | 7.0.0 | 7.0.0 | 8.1.0 | base and attempt |
| domutils: 67qx-9g9r-35qr, qx47-vpjg-465w | 3.2.2 | 3.2.2 | 4.1.2 | base and attempt |

Each Astro ID appears against both the manifest and lock. Thus 11 alert rows
represent nine distinct IDs. Applying their recorded intervals to every supplied
copy gives nine, five and zero distinct matches. For example Vite's interval starts
at 8.3.0 and excludes 8.3.7; css-what 8.1.0 is outside all three upper bounds.
The npm reports instead list 11 and seven package keys, including parents such as
SVGO. Candidate npm ci reports zero vulnerabilities (`deploy.txt`, lines 1–2).
That is not a GitHub closure receipt or a like-for-like trend in advisory counts.

Astro requests Vite and SVGO. SVGO stays at 4.1.0 in all three locks. Its requests
for css-select ^6.0.0 and css-what ^7.0.0 explain why a higher Astro version alone
is insufficient here. Only the candidate manifest documents overrides scoped to
`svgo@4.1.0`, resolving css-select 7.0.0 and css-what 8.1.0 outside those ranges.
The former requests domutils ^4.0.2 instead of ^3.2.2. Separately, follow
@expressive-code/core through postcss-nested to postcss-selector-parser, and
Wrangler through Miniflare to ws (8.21.0 to 8.23.1). Neither the override nor
Wrangler alone explains the entire lock diff. This is not proof of minimality.

## Consumer checks

The override crosses two major-version constraints. `svg-selectors.test.mjs`
resolves SVGO from Astro and exercises inlineStyles. Of three paths the first
must be red, the second blue, and the matching attribute outside the group must
receive no fill or style. The stylesheet must disappear. Checking only that the
optimizer returned would miss incorrect scope. `deploy.txt` lines 3–10 record
that assertion passing, 14 unit and five output tests with no failures, 29 browser
passes and verification of seven pages and twelve assets/downloads. These are
candidate results, not comparative runs on all options. They do not cover every
selector, platform, development server or future dependency resolution.

## Rollback and handoff

If styles leak, assets differ or the install fails, the website maintainer should
halt promotion. Preserve the failing artifact and logs. With approval, serve a
previously verified static artifact after checking its own risk; none is qualified
here for automatic rollback. Do not rebuild or expose the affected old toolchain
by blindly reverting its manifest and lock. Prefer a corrected forward resolution.

For a new decision, first have the dependency owner verify the exact manifest,
lock and current advisory status with authorized registry and GitHub access. Stop
on drift or an affected copy. Then have the build owner run an approved isolated
clean install, inspect actual resolutions, rerun selector controls and build/browser
checks. Stop on mismatch. After separately approved deployment, compare served
bytes and verify default-branch alerts. Retire the override when SVGO accepts
patched versions directly and the same checks pass without it. No changes authorized.
