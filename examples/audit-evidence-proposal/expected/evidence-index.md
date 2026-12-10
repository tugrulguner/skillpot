# Evidence index: SkillPot v0.6.0

## Scope and handling

For the SkillPot maintainer's shareable review. Index A1–A6 against the supplied
records only; release, preparation, observed install, rendered readback and earlier
source are distinct. Event and retrieval times are not interchangeable. No request to
qualify release or assess compliance. No withheld values reconstructed.

## Records and provenance

| Record | Origin and identity | Time and freshness | Form and limits |
| --- | --- | --- | --- |
| S1 | GitHub release metadata and `refs/tags/v0.6.0` plus peeled row | `publishedAt` is provider event metadata; retrospective retrieval date is in `/collected_date_utc` | Metadata projection and refs; no archive or install evidence |
| S2 | Immutable `docs/releases/v0.6.0-distribution.json`, recorded preparation commit and full-file digest | Historical preparation; no fresh install implied | Projection, not original full record or public-tag replay |
| S3 | Retained selected CLI completion, lock and later read of copied files | `/notification_at_utc` is notification, not completion; not evidence of a current replay | Derived receipt, not independent of the captured run; private paths and unrelated stdout omitted |
| S4 | Rendered browser command at the recorded cache-busted URL | `2026-12-10T04:42:05+00:00`; only that retrieval | Bounded projection, no deployed commit observed; workspace data omitted |
| S5 | Earlier homepage source at `/commit`, exact `/path`, blob identity and line 20 | Earlier source checkpoint, not historical serving | Literal source-line selection; remainder of blob not supplied |

## Assertion map

- **A1:** The public v0.6.0 release resolves to the named peeled commit and is neither a draft nor a prerelease.
- **A2:** The preparation receipt itself is a completed public v0.6.0 tag-based installation record.
- **A3:** The selected public-tag check installed only performance-investigation in the tested Codex project, matching eleven files.
- **A4:** The later cache-busted homepage retrieval showed the v0.6.0 claim-check command.
- **A5:** The earlier production homepage served the commit-pinned claim-check command shown in the earlier source snapshot.
- **A6:** All nineteen bundles were installed from the public tag across supported hosts, including the homepage claim-check route.

Each ID is registered once above. The edges below preserve partial support without
converting it to an overall assertion verdict. Pointers are relative to the named record.

| Assertion | Record | Locators | Relation | Scope and reason |
| --- | --- | --- | --- | --- |
| A1 | S1 | /release/isDraft; /release/isPrerelease; /refs/refs~1tags~1v0.6.0^{} | corroborates within scope | False/false; peeled commit `98475fb636a31c562adc2ef4071cdaf8df61ec35`. Retrospective readback only. |
| A2 | S2 | /source_commit; /scope | conflicts within scope | The receipt explicitly calls itself a preparation baseline, not a published tag. It names `d91297f4d388a5c98a069e70dc3d7e7ea752479f`. |
| A3 | S3 | /command; /exit_code; /lock_entry/ref; /selected_bundle_count; /retained_sha256 | corroborates within scope | Exit zero, one selected Codex project bundle and eleven matching files; only performance-investigation. |
| A4 | S4 | /retrieved_at; /served_command | corroborates within scope | Rendered command selects `v0.6.0 --skill claim-check` at the captured URL and time; not a cache-wide or runtime claim. |
| A5 | S5 | /commit; /path; /line_number; /line | context only | Earlier blob shows the old pin at line 20. Source is not an earlier production response. |
| A6 | S2 | /scope; /skill_count | context only | All nineteen preparation installs used the preparation baseline, not the public tag. |
| A6 | S3 | /command; /selected_bundle_count | corroborates within scope | Only the narrower performance-investigation public-tag check in one Codex project; not the universal assertion. |
| A6 | S4 | /served_command | context only | The displayed claim-check command is not a receipt for its execution. |

## Contradictions, gaps and exceptions

- **A2 — direct record-attribution conflict:** S2's stated scope contradicts the
  claim about S2 itself. S3 is a separate public-tag install, not an amendment to S2.
- **A5 — historical serving gap:** S5 and S4 differ across time and evidence type;
  do not call that a same-scope contradiction or use the later retrieval to prove
  what the earlier production page served. A dated preserved earlier page is absent.
- **A6 — coverage gap:** no public-tag all-bundle/all-host receipt and no matching
  install receipt for S4's homepage command. This is not evidence those installs failed.
- **Handling:** S3 and S4 omit local details; their absence is disclosed, not treated
  as zero events. No documented exception or waiver was supplied.

## Handoff

Use S1 for retrospective target identity, S2 for preparation scope, S3 only for the
selected installed bundle, S4 for the observed homepage command and S5 for earlier
source. Ask the maintainer first for any already retained exact `claim-check` public-tag
receipt with environment, lock and hashes, permission to share it, and its observed
checkpoint. If none exists, retain the gap; this index grants no replay or release
permission. Ask for dated earlier serving evidence separately if A5 still matters.
