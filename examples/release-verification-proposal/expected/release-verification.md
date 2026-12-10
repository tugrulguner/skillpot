# Release verification: SkillPot stable v0.6.0

## Decision and boundary

Maintainer decision: can a public reader use the designated README and homepage routes
to get the expected SkillPot v0.6.0 bundle? Scope: stable GitHub delivery, README
`decision-brief` and homepage `claim-check` only. **Before alignment: NOT QUALIFIED.**
**After alignment: UNVERIFIED.** Earlier source mismatches fail the former; corrected
source does not replace the missing rendered and exact-route receipts for the latter.
Archive parity, build/runtime matrices and other bundles are outside this decision;
no registry or native agent behavior is asserted.

## Identities and evidence

- **E1:** `release_api`, `tag_refs`, `tag_commit`, `tag_skill_entrypoints`: retrospective
  published release readback (publication field `2026-11-24T02:15:01Z`), peeled to
  `98475fb636a31c562adc2ef4071cdaf8df61ec35`, with 19 entrypoints. Not a contemporaneous pre-alignment API capture.
- **E2:** `discovery_source[pre_alignment]`, commit `903b076b3c9707d89e4f0177a6d796fbfb148220`.
- **E3:** `discovery_source[post_alignment]`, commit `24b22e5b82d7b022517463430cad2f276756a365`.
- **E4:** `preparation_receipt`, commit `d91297f4d388a5c98a069e70dc3d7e7ea752479f`, and
  `preparation_to_tag_skill_diff_names`: source-only installation receipt at its own
  pin, with unchanged skill-tree bytes at the tag, not the public tag route.
- **E5:** supplied packet boundary: no historical served capture, no after-alignment
  served capture, and no receipt for either requested exact v0.6.0 user path.

## Published artifacts and upstream gates

| Gate | Applicability | Expected | Observed | Verdict |
| --- | --- | --- | --- | --- |
| P-before | Required | Public stable v0.6.0 at `98475fb636a31c562adc2ef4071cdaf8df61ec35` | E1: matching tag commit, neither draft nor prerelease | PASS |
| P-after | Required | Public stable v0.6.0 at `98475fb636a31c562adc2ef4071cdaf8df61ec35` | E1: matching tag commit, neither draft nor prerelease | PASS |

Both publication rows use the same retrospective target readback. It does not
qualify complete public archives or establish what the API returned earlier.

## Discovery and deployment

| Gate | Applicability | Expected | Observed | Verdict |
| --- | --- | --- | --- | --- |
| D1-before | Required | README decision-brief selects v0.6.0 | E2 README.md:44 selects v0.5.0 | FAIL |
| D2-before | Required | Homepage source claim-check selects v0.6.0 | E2 index.mdx:20 selects commit `044213fd00343e94b4d389c3ca2c0f2909feb79f`, not the stable tag | FAIL |
| D3-before | Required | Served homepage advertises v0.6.0 | E5: no served evidence; E2 is source only | UNVERIFIED |
| D1-after | Required | README decision-brief selects v0.6.0 | E3 README.md:45 selects v0.6.0 | PASS |
| D2-after | Required | Homepage source claim-check selects v0.6.0 | E3 index.mdx:20 selects v0.6.0 | PASS |
| D3-after | Required | Served homepage advertises v0.6.0 | E5: no served evidence; E3 is source only | UNVERIFIED |

## Consumer result

| Gate | Applicability | Expected | Observed | Verdict |
| --- | --- | --- | --- | --- |
| C1-before | Required | Exact v0.6.0 selection of decision-brief with lock ref and bytes | E2/E4/E5: stale README; no qualifying consumer receipt | UNVERIFIED |
| C2-before | Required | Exact v0.6.0 selection of claim-check with lock ref and bytes | E2/E4/E5: old homepage source pin; no qualifying consumer receipt | UNVERIFIED |
| C1-after | Required | Exact v0.6.0 selection of decision-brief with lock ref and bytes | E3/E4/E5: corrected command, but receipt is not a public tag consumer replay | UNVERIFIED |
| C2-after | Required | Exact v0.6.0 selection of claim-check with lock ref and bytes | E3/E4/E5: corrected command, but receipt is not a public tag consumer replay | UNVERIFIED |

A working old selection would not pass D1-before or D2-before. Nothing was installed
or executed while assembling this report.

## Disposition and next check

Keep the earlier failed source gates; the alignment fixes them without changing the
release. Work through the remaining gates in this order:

1. **D3-after — homepage first.** Ask the maintainer to authorize a read-only public
   check. Capture the rendered command, URL, retrieval time and any exposed revision.
   An observed wrong selection makes this checkpoint NOT QUALIFIED; stop before
   spending effort on installs. If evidence is unavailable, keep it UNVERIFIED and
   stop this sequence. A match clears only D3-after, not the aggregate verdict.
2. **C1-after and C2-after — exact routes, only if D3-after passes.** Ask the maintainer
   for separate, bounded authorization to run the v0.6.0 README `decision-brief` and
   verified homepage `claim-check` commands in separate fresh disposable projects,
   without touching active profiles or launching a client. For each, retain command,
   environment, exit status, selected files and their hashes against the tag, and the
   literal lock ref. Stop on a wrong ref or file mismatch (FAIL), missing authorization,
   unavailable evidence, or a setup failure without a demonstrated mismatch (UNVERIFIED).
   Both valid receipts are needed for QUALIFIED. Do not retag or redeploy.
