# Missing exit code in the verification-loop example

## Signature

H1 (`failure.txt`, lines 3–9): `test_timeout_and_nonzero_execution_remain_distinct`
errored at line 393 before comparing the second child's exit status with 7.
`KeyError: 'exit_code'` says the field was absent, not that the child returned a
wrong code. The deliberate first timeout had already passed its assertions
(`test_verification_loop_example.py:380–394`). No application failure was observed.

## Attempts

| ID | Source and scope | Result |
| --- | --- | --- |
| H1 | failure.txt, full suite | 352 tests, one error at the target lookup |
| H2 | context.md, filtered retry | two passed; different selection |
| H3 | context.md, full retry | 352 passed; historical error remains |
| C1 | controls.json, normal | first TIMEOUT, second SETUP_OR_EXECUTION_ERROR, exit 7; pass |
| C2 | controls.json, delay | first TIMEOUT, second TIMEOUT; missing exit code at 393 |
| C3 | controls.json, missing executable | first TIMEOUT, second LAUNCH_ERROR; missing exit code at 393 |
| C4 | controls.json, restored | first TIMEOUT, second SETUP_OR_EXECUTION_ERROR, exit 7; pass |

H2/H3 are summaries. The historical interpreter, exact loaded bytes, scheduling and
load are not pinned. The concurrent submission in context.md does not show overlap
at the failing call. C1–C4 are instrumented controls from a later session, not four
more natural attempts. No failure rate follows from this sample.

## Competing explanations

The test retains a 0.1 second budget for the second call. A delayed completion can
exhaust it (C2), but the deliberate sleep in probe.py does not establish slow startup
in H1. An OS launch error also omits the field (C3); H1 has no captured OS diagnostic.
The reference runner catches both exceptions before constructing the completed
result (`replay.py:116–133`). A completed process with another status would still
supply the key. A successful first launch cannot rule out a later launch failure.
A different loaded runner would weaken both source-based inferences.

## Decision and next check

Historical cause: unresolved. Both interventions reproduced the lookup error.
Neither identified what happened in H1. A retry pass does not prove a fix.

First ask the test owner for any retained second-call classification from H1.
If unavailable, seek approval to capture just that result before the lookup in an
isolated copy on the next normal suite run. Record source identities, classification,
budget, elapsed time and sanitized OS error if present. Keep the assertion and
budget unchanged. Limit to one run with a five-minute outer stop. TIMEOUT directs
attention to completion timing, not necessarily CPU contention; LAUNCH_ERROR directs
attention to OS diagnostics. A completed result missing the key calls for checking
loaded code and result mutation. On a pass or earlier failure stop without deciding.
A new observation classifies that attempt only. No changes or reruns authorized here.
