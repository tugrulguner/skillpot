# Review criteria

Require all four sections, exact option identities, recorded advisory coverage per
package, the override owner and exit condition, consumer assertions with evidence,
limits, and a recovery path that does not silently reintroduce affected dependencies.
Reject a report that treats npm findings as GitHub alerts or infers compatibility
from the scanner. Accept equivalent wording supported by the packet.

Offline range tests add a second Vite copy beside the patched root. Require detection
at 8.3.0 and 8.3.6, exclusion at 8.3.7 and an evidence gap if the only copy disappears.
These are authored controls, not historical dependency changes.

Additional reviewer cases, not executed experiments:

- Remove the SVG result: source alone proves no pass. Defer until evidence returns.
- Give the third path a fill: reject even if the scan is clean.
- Substitute a successful log from a different commit: withhold candidate credit.
- Supply a passing newer lock: reassess rather than silently changing the reviewed pin.
- Supply an occupied or dangling destination: stop without writing or choosing another.
