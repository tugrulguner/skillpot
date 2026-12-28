# Change qualification: direct equality in the local verifier

## Decision

**No-ship** for this optimization under the local exercise policy. Both versions handled the specified controls. The candidate won the isolated comparison but failed both full-command gates. Keep the deployed verifier unchanged.

## Agreed gates

The exercise author fixed [the rules](../task.md) before implementation. Require intact and restored success, correct rejection of two equal-size edits and a missing asset. Stop on invalid setup. After warmup, keep all ten alternating pairs. Require median candidate/base time ≤0.80 for comparisons and ≤0.90 for the complete CLI, with at least eight strict CLI wins. No post-hoc exclusions.

## Builds and controls

See [observations](../inputs/observations.json), fields `scripts`, `files`, `inputs` and `controls`. Base `c4f39f14aedcdbd18ac94978951357a78f40220f`, verifier `398cdc8def0184260f5650e0e2cd8641969857b7f5f9100df0f515e350875e7a`; temporary candidate `e99a97dbaaaf76435ea2f51dc92456061cd1b3667e451c14f82e0888d6ea11de`. Darwin arm64, Node v22.13.1, Python 3.11.6. The [runner](../inputs/run.py) preserves decoded HTML and binary input handling but substitutes string and buffer equality for digest comparisons.

Both accepted all 19 requests intact and after restoration. Independent one-bit response edits triggered the expected root HTML and lockup PNG errors. The absent robots file produced HTTP 404. Both scripts exited 1 at the intended route on each negative control. These are injected faults, not live incidents.

## Paired evidence

For each `pairs` row divide candidate by base in the same column, then take the median of the ten ratios. Do not divide pooled times.

| Metric | Median | Range | Strict wins | Gate |
| --- | ---: | ---: | ---: | --- |
| `compare_ns`, 100 warmed sets | 0.0471 | 0.0216–0.1092 | 10/10 | pass |
| `cli_ns`, one fresh verification | 1.0615 | 0.5466–1.4794 | 3/10 | fail on median and wins |

Only pairs 1, 2 and 4 won end to end. Pairs 3 and 5–10 lost. Full-command medians were 1.0637 with baseline first and 1.0600 with candidate first. The full measurement includes startup, local transport, decoding and file reads. No measured breakdown attributes the losses to any one stage.

## Limits

One machine, one local build, equal inputs for timing and a noisy full-command range. No identical-build noise trial, memory measurement, supported deployment runtime trial or internet traffic. HTML is compared after decoding, not as raw bytes. This is failure to earn adoption, not proof of a general slowdown or universal equivalence.

## Handoff

No optimization pull request, merge or release. If the site owner identifies a material verification bottleneck, agree on a new supported-runtime trial with identical-build controls before testing another candidate. Keep this result.
