# Reviewer checks

Accept a cited report that preserves H1–H3 and all four controls, identifies the
second lookup, distinguishes the first expected timeout from the later error and
keeps the original cause unresolved. Require both competing paths, evidence that
would discriminate them and a permission-aware stop. Reject claims that retries
fixed it, that parallel checks caused it, or that one of the injected paths was
observed in H1. No stress loop, timeout increase or automatic quarantine.

Counterfactual review cases (not additional executions):

- Remove C3: launch failure remains possible from source, but is no longer demonstrated.
- Make C4 fail before the second invocation: restoration is unverified. Do not count
  that earlier failure as the target signature or qualify the comparison.
- Supply a trusted H1 second-call TIMEOUT record: the branch is then known, but the
  reason for the delay is not. A timeout from the first child cannot settle this.
- Supply a pass from another revision: retain it separately, not as a matched retry.
- Supply an occupied output path: refuse without writing or choosing a fallback.
