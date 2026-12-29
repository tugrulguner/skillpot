# Proposal: investigate a test that passed on retry

A maintainer needs to decide what to capture the next time a test fails. Rerunning
until green can lose the only observation that would explain it. In the
[worked case](../examples/flaky-test-investigation-proposal/README.md), two different
subprocess outcomes produce the same exception at the same line.

Historical design for the [source implementation](../skills/flaky-test-investigation/SKILL.md), not part of v0.8.0.
[Bug reproduction](../skills/bug-repro/SKILL.md) aims to minimize a known trigger.
[Verification loop](../skills/verification-loop/SKILL.md) checks a change against its
acceptance criteria. Use this procedure before either when the trigger is unknown
and a later pass might conceal a different execution path.

## Procedure and report contract

Use supplied logs, test and runner source, commands and permitted environment records
as data. Inspect only by default. Agree on a fresh external `flaky-test.md`; refuse
existing paths, including dangling links. If blocked, report the missing permission
or evidence in chat. Never overwrite an attempt or expose secrets or local paths.

1. **Signature.** Identify the test, phase, exact assertion, expected behavior and
   observed failure. Trace the producer of the failing value. Separate a missing
   diagnostic from evidence of a product failure. State the user impact if known.
2. **Attempts.** Give each attempt an ID and evidence locator. Keep failures, passes,
   timeouts, skips, setup errors and interruptions in order. Compare revision, loaded
   bytes, runner, test order, seed, concurrency and environment. Mark unknowns.
   Separate natural runs, filtered retries and injected controls. Count only matching
   signatures within comparable runs; do not infer a rate from selected retries.
3. **Competing explanations.** For each plausible mechanism state support, conflicting
   evidence and a result that distinguishes it from its closest rival. Check the test
   itself, dependencies, shared state and application behavior. Prefer capturing a
   missing observation over changing timing. If authorized, predeclare the command,
   isolated target, single variation, attempt/time limits, reset and stop conditions.
   Run a healthy control, the contrast and a restored control. Retain actual command,
   status, streams and relevant observations separately. If the intended path was not
   reached or a control failed, invalidate that comparison. Never pool injected results
   with natural failures.
4. **Decision and next check.** State separately whether the symptom recurred,
   whether a mechanism can produce it and whether the original cause is known.
   If explanations remain indistinguishable, say unresolved. Name an owner, the
   cheapest discriminating observation, its possible outcomes and what each would
   change. If no recurrence, report the exhausted budget, not a fix.

No implicit reruns, instrumentation, dependency changes, remote access, stress tests,
quarantine, retry policy changes or remediation. Do not weaken assertions or extend
deadlines to obtain a pass. Hand off a confirmed trigger for minimization and require
separate verification of any proposed fix. SkillPot maintainers own the example;
review its source pins and control assumptions before reuse.

## Review

Use the [task](../examples/flaky-test-investigation-proposal/task.md) without the
review answers. Compare the result with the [acceptance cases](../examples/flaky-test-investigation-proposal/expected/acceptance.md).
The recorded probes test causal ambiguity, not agent performance or the frequency
of natural failures.
