# Catch competing defaults before release

## Decision and constraints

Keep the existing publication pipeline. Give the release maintainer a blocking check for the complete set of instructions in each default slot, starting with the agent map. The question is whether a reader could reasonably copy the wrong command, not whether the right string exists somewhere on the page.

The task sets three hard requirements. R1: each named slot offers just the approved claim-check command, once. R2: unrelated choices and historical warnings stay intact. R3: checks run locally without altering bundles or adding a service. Prefer a small reviewable test over changing how authors publish Markdown. This is a proposed decision, not permission to edit or release.

## Current path

Baseline: tugrulguner/skillpot at `fcdb87aaf70e30eea46180f10a56d8327b2fd540`. Source references below are packet IDs and line numbers.

- CAT:48–56 supplies the shell example. SYNC:7–19 reads the catalogue, selects its body, rewrites links and writes generated Markdown. BUILD:10–14 synchronizes before unit tests, then builds the site, emits downloads and tests output. DOWNLOAD:6–16 reads generated guides and writes a separate Markdown file. Editing only that file would be lost on regeneration.
- HOME:20 and MAP:5–6 carry separate copies. UNIT:9–20 reads the homepage source, generated catalogue and public map. BROWSER:5–10 checks the rendered homepage command. DEPLOY:44–62 orders build, browser checks, deployment and verification. VERIFY:4–18 compares served pages and assets to local output. Matching bytes could faithfully distribute an ambiguous instruction.
- Observed in the supplied probe: baseline and restored passed; stale-only failed; conflict passed. The isolated conflict presents v0.6.0 before v0.7.0. The inclusion check still finds the expected string. A reader might take the first command. No reader action, whole-suite escape or live defect was observed. The supplied CAT and HOME ranges do not establish uniqueness outside those excerpts.

## Alternatives

1. Keep the existing check and require a manual reading. No added machinery, but the observed conflict defeats the selected test. If another mandatory gate already rejects every competing default, keep it and extend its controls rather than duplicating it.
2. Add scoped assertions in the existing website tests. This covers the demonstrated ambiguity without changing authoring or delivery. It costs one maintained reader per distinct format and requires explicit updates when the layout changes.
3. Generate all three defaults from a single release record. This reduces repeated edits but adds a publication dependency for currently hand-authored surfaces. A bad record propagates everywhere and extra prose can still introduce another command. Reconsider if promotion history shows repeated independent drift and owners accept generated sections. A generator still needs an independent expectation.

## Recommended design

Use option 2. Keep the approved command in a release-maintainer-reviewed test expectation, independent of the candidate text. For this case the complete value comes from the task, not a version scraped from the page. Do not follow a moving release API or infer a tag from the source revision.

- R1 → website test owner: each reader takes a document and a slot identity, returns the ordered list of command candidates with locations, or a boundary error. Require a single Start heading through the next peer heading in the map; one rendered `.install` box on the homepage; one Claim-check section through the next peer heading in the catalogue and its download. Read the full slot, not the first matching code element. Inspect inline, fenced and plain command text, including repeated identical examples. Reject missing or repeated boundaries, unrecognized command-like fragments and ambiguous multiline forms for review. Never execute text. Compare the list to a singleton containing the approved literal; do not deduplicate. A mismatch reports the slot, reason and locations, not arbitrary document contents. A valid command elsewhere cannot rescue an empty slot.
- R2 → documentation owner: leave canonical content and guide generation unchanged. GUIDE:77–79 intentionally warns about older setup. Limit automated checks to the named slots; review prose for contradictory non-command advice. A bare historical version is not an installer. Test with a legitimate second task outside the slot and a stale command inside it.
- R3 → build owner: use existing Node tests for source and downloads and browser assertions for rendered slots. Consume local artifacts only, keep decisions in test results, and let failing checks stop promotion before the deploy step. No new persisted state, migration, credential or runtime service. Retain production byte comparisons as a separate delivery check.

## Delivery and verification

Proposed checks below are unrun. Each stage depends on the previous one; a failed stage blocks further promotion.

1. **Map first (R1, R3).** After authorization, the test owner identifies any equivalent required guard. If absent, reproduce the supplied conflict in an isolated copy, add the Start reader and test the actual map plus controlled variants. Original and restored must pass; stale-only, stale-first, stale-last, identical duplicates and missing Start must fail for their specific reasons. A setup failure is not a rejection. Stop if detection depends on order. Revert the test change and hold promotion if legitimate content is blocked.
2. **Complete the reader paths (R1, R2).** With the documentation owner confirming slot boundaries, regenerate guides, build and inspect rendered homepage and catalogue plus the emitted catalogue download. Seed a wrong selector in only one surface at a time and add an extra plain command beside a correct code block. Each must fail locally at that surface. A valid warning and another workflow outside the slot must pass unchanged. If generated and rendered paths disagree, trace the transformation before changing expectations. Revert the affected reader, not the historical record.
3. **Integration (R1–R3).** Build owner runs the existing offline checks with dependencies provisioned, compares bundle bytes to baseline and confirms the required job cannot advance a seeded failure to deployment using a non-deploying rehearsal. Require clean controls and no bundle diff. Stop on network dependence or bypass. Keep the last approved site in place; if already published incorrectly, seek separate rollback authority and verify restored pages and downloads against their approved build.

## Open decisions

Choose a bounded test extension provisionally. First ask the release maintainer for the required-check inventory and any existing full-conflict result. That read-only comparison could eliminate new work. If insufficient, request an isolated replay of the remaining gates with publishing disabled. A rejection there changes the task to strengthening the incumbent; acceptance supports the staged extension. Confirm the supported command syntax with the docs owner before enforcing ambiguous forms. No finite parser here proves free-form advice correct. Release approval, public tag resolution and actual installation remain separate gates for the maintainer; none follows from this plan.
