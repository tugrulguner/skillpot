# Shop tool registration migration

## Decision and scope

Hold rollout. The shop owner must first account for callers of the registered
`total` command. If that gate clears, change the declaration on 0.5.1 before
upgrading Intpot. Never restart the legacy layout under 0.6.0. A working target
alone does not make a runtime-first update safe.

Evidence: `context.md`, `shop.py`, `check.py` and `observations.json` at the recorded
wheel and fixture hashes. The decision covers these local Python and CLI invocations,
not arbitrary prices, real fleet readiness, ejected code, API or MCP behavior.
No deployment or migration was attempted.

## Consumers and state

- Operations depends on `status` printing `ready`. Tool registration happens while
  loading the application, before selecting a command. An unrelated tool can prevent startup.
- Python callers need `total(10, 20, 12)` to return 42. Keep that variadic helper
  outside the registry. The two-argument wrapper is not a drop-in replacement for it.
- Automation owners must identify old scripts, command discovery, cached wrappers
  and scheduled jobs. An argument error on one legacy request does not prove no
  consumer relies on the command name, help or another request shape.
- The new caller sends exactly two integer prices in cents. Keep it disabled until
  every reachable instance accepts `pair`. There is no persisted shop data in the
  fixture to backfill. Retained binaries, configuration and queued requests can
  still outlive a rollout; their real lifetimes are unknown.

## Compatibility matrix

Rows refer to `observations.json` by version and layout. Calls 1–5 in each row are
Python helper, status, valid pair, old total and invalid pair respectively.

| Configuration | Helper / status | Valid pair | Old total 10 32 | Invalid pair |
| --- | --- | --- | --- | --- |
| 0.5.1 + legacy | 42 / ready | unknown command | extra argument | unknown command |
| 0.5.1 + bridge | 42 / ready | 42 | unknown command | integer rejection |
| 0.6.0 + legacy | registration failure | registration failure | registration failure | registration failure |
| 0.6.0 + bridge | 42 / ready | 42 | unknown command | integer rejection |

Success means exit 0 and the stated output. CLI usage errors exit 2 with empty
stdout. The bad-input control must reach integer validation; missing-command errors
do not count. Every runtime-first legacy call instead exits 1 with the `total` /
`prices` registration ValueError. The legacy two-price CLI already failed on 0.5.1;
the new break is earlier failure, including loss of status and Python access.

## Rollout gates

These are proposed checks under separate authority, not executed fleet tests.

1. Shop owner: request a read-only inventory of scheduled commands, discovery
   clients and retained job formats. Obtain owner sign-off on removing `total`.
   If any dependency or unknown remains, stop on the original pair. Design and
   test an explicit compatible adapter or migrate callers separately. Do not
   silently map arbitrary positional calls to two prices.
2. Release owner: pin the tested artifacts and rehearse recovery in isolation.
   Canary the bridge on 0.5.1 with new traffic disabled. Run all five probes on
   each layout at startup and after a restart within ten minutes. Compare against
   the matching matrix row. Any mismatch, unreachable instance or missed deadline
   stops expansion. Return the canary to 0.5.1 legacy before enabling new callers.
3. Operations: roll the bridge across 0.5.1 in batches. Require the same checks
   per batch, including standby and restart templates. Block the runtime update
   until inventory proves zero reachable legacy configurations. Stop on a single
   discrepancy; keep or restore the tested 0.5.1 configuration.
4. Runtime owner: canary 0.6.0 with the bridge unchanged, then expand by batch.
   Both bridge versions must pass the same probes before and after restart within
   ten minutes per batch. On any failure revert only the runtime to 0.5.1 bridge.
5. Caller owner: enable one new caller after fleet checks. Verify the valid and
   invalid pair requests and status on each target within ten minutes. On any
   mismatch disable new admissions and drain outstanding calls before further
   changes. Expand only after all checks pass. Simultaneous traffic and restarts
   were not tested by the isolated matrix.

## Recovery and retirement

The last simple return to legacy is before new callers depend on `pair`, and only
on 0.5.1. After adoption, keep the bridge: restoring the legacy declaration first
on 0.6.0 breaks startup, while restoring both old components strands new calls.
Recover to 0.5.1 + bridge and recheck the five results. Before any later legacy
restore, disable and drain pair producers, account for saved requests and confirm
no remaining pair client. If the recovery artifact is missing or rechecks fail,
isolate affected instances and seek a forward repair rather than guessing.

Keep the named wrapper as the target interface. Retire old artifacts only after
operations verifies zero dependencies over the longest confirmed job, cache and
rollback lifetime and the owner separately approves retirement. An unknown lifetime
blocks removal. No durable rewrite or irreversible data operation is justified.
