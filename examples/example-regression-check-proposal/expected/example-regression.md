# Checkout service: one valid response recovered

## Scope and identities

The candidate corrects the observed mixed-response failure. No new failure appeared in the paired cases. Delayed orders remain untested, so this is not a release recommendation.

Offline review of `inputs/observations.json` and supplied source, not a new execution. The version records identify Dexpot 0.11.1 and 0.11.2 wheels by SHA-256 and list the separate tag commits. Each reports 23 matched package files. Both stdout records identify Darwin arm64, Python 3.14.7 and msgspec 0.20.0. The `packages` records point into their respective environments. The client checks the server import identities too. The same `sources` digests cover the checker and both examples. These records do not independently authenticate absent wheels or server logs.

## Coverage map

The task defines required behavior. Q = `examples/repeated_query.py` (reused); O = `examples/order_summary.py` (new). Each row references the same ID in `check.py` CASES and in both `stdout.results` groups. Require HTTP status and complete decoded JSON, not merely parseability.

| Case | Consumer and input | Required status and JSON |
| --- | --- | --- |
| both | Q, food then drinks | 200 `{"items":["tea","bread"]}` |
| omitted | Q, no category | 200 `{"items":["tea","bread","soap"]}` |
| empty | Q, category= | 200 `{"items":[]}` |
| plain | O, /stock without a union | 200 `{"available":2}` |
| mixed | O, /order with the same mapping in a union | 200 `{"available":2}` |
| tagged | O, /packed | 200 `["packed",2]` |
| invalid | O, /bad returns a string instead of an integer | 500 `{"detail":"internal server error"}` |
| recovery | O, /stock after /bad | 200 `{"available":2}` |
| delayed | O declares Delayed but never returns it | No assertion or observation; gap |

## Execution record

From `inputs`, the baseline ran `<0.11.1>/bin/python -IB check.py 0.11.1` (exit 1); the candidate ran `<0.11.2>/bin/python -IB check.py 0.11.2` (exit 0). Prefixes denote separate virtual environments. The checker starts one loopback child per example, waits for an HTTP response, makes fresh connections, terminates the child and requires clean exit and matching package identity before reporting. The `wrong-version` control ran `<0.11.2>/bin/python -IB check.py 0.11.1` (exit 2, wrong consumer environment: dexpot). This was a setup refusal before HTTP, not another failed product case.

## Paired findings

See each case under `baseline` and `candidate` in the coverage map's corresponding example group. The status columns summarize the recorded bodies against the expectations above.

| Case | Baseline | Candidate | Interpretation |
| --- | --- | --- | --- |
| both | 200 pass | 200 pass | Preserved category membership and catalogue order |
| omitted | 200 pass | 200 pass | Preserved no-filter default |
| empty | 200 pass | 200 pass | Explicit empty still differs from omission |
| plain | 200 pass | 200 pass | Same valid mapping works alone |
| mixed | 500 fail | 200 pass | Correction: baseline returned `{"detail":"internal server error"}` instead of stock; candidate matches plain |
| tagged | 200 pass | 200 pass | Packed array tag and integer count preserved |
| invalid | 500 pass | 500 pass | Expected rejection; sanitized HTTP body on both, not a logging guarantee |
| recovery | 200 pass | 200 pass | Later independent request works in the same example process |

The paired plain and mixed cases narrow the discrepancy to the tested declaration contrast. They do not identify an internal mechanism. The invalid case shows why treating every 500 as a regression would be wrong.

## Coverage gaps

Eight of nine named cases have paired observations. The delayed variant is declared, not exercised. No evidence for connection reuse, other union orders, inverse shapes, other runtimes or concurrent traffic. The query example tests membership and output order, not the ordering of bound parameters. One run per side cannot establish stability.

## Next checks

First have the service owner confirm the delayed wire format. With separate example-edit and loopback execution approval, add a delayed-order route and a fixed expected tag and minute count. Run identical revised files on both pinned environments with the existing controls, retaining new receipts separately. Stop if identity or control checks fail. If successful, the maintainer still needs the supported runtime matrix and any other release gates before a ship decision.
