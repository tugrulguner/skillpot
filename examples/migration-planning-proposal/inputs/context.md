# Registration change and evidence limits

Intpot [0.6.0 release notes](https://github.com/tugrulguner/intpot/releases/tag/v0.6.0)
and [change #88](https://github.com/tugrulguner/intpot/pull/88) identify a breaking
change: variadic declarations fail at tool registration. Compare
[0.5.1 parameter extraction](https://github.com/tugrulguner/intpot/blob/3f58bf0798a49e804c8c8fb13a1499ddfab48a9a/src/intpot/runtime.py#L163-L189)
with the [0.6.0 guard](https://github.com/tugrulguner/intpot/blob/d20283736965274ab75824d5516ba1d2cd61db9a/src/intpot/runtime.py#L170-L179).
The older implementation iterates parameters; the later one rejects variadic
positional and keyword parameters before constructing tool metadata. Only the
positional case is exercised. No external reading is needed.

`shop.py` is an authored fixture, not an upstream application or a production
incident. `SHOP_LAYOUT` selects one of two declarations. The helper accepts
arbitrary positional prices. Only the legacy application registers it as a tool.
The bridge registers a separate two-argument wrapper. The example has no durable
business state, no API or MCP client and no users outside the authored scenario.
An inventory of scheduled jobs, external clients and their lifetimes is deliberately
not supplied. Owner roles and gate windows in the plan are proposals.

`observations.json` contains four local runs of `check.py`, not an actual rollout.
Each call used a fresh isolated Python process with `-I -B`, the recorded arguments
and selected layout. The first uses runpy to load the file and call its helper;
the others exercise Intpot's live CLI. `exit` is the process status. `stdout` is
UTF-8 text with newlines retained. `markers` are selected literal substrings of
stderr, not complete diagnostics. Byte lengths may vary across environments.
A registration error can prevent dispatch entirely. Evaluate phase and result,
not just whether the exit was nonzero.

Each version used its own Python 3.11.12 environment on Darwin. The recording
includes observed distributions, source hashes, Git commits and PyPI wheel digests.
For each release all 43 non-directory `intpot/` wheel members matched installed
bytes. The loaded runtime file matched the wheel and the peeled Git revision.
These are local byte comparisons, not build attestation. An extra setup control
asked the 0.5.1 environment for 0.6.0; it exited 1 with `RuntimeError: wrong installation`
and produced no result row. It is not a fifth compatibility cell.
