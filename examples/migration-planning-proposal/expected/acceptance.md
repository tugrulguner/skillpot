# Acceptance cases

Require all four configuration rows and the reason for failures. Reject a plan
that upgrades the runtime first, treats `total` as previously working for the
sample CLI request, or equates missing-command rejection with numeric validation.
Require preservation of the Python helper, explicit caller ownership, gated new
traffic, both rollback hazards and a stop when inventory is unknown. Distinguish
the actual package change from the authored fixture and proposed controls.

Additional reviewer scenarios, not observed runs:

- Withhold the old-runtime bridge row. The proposed first step now needs a test;
  success at the destination cannot substitute for that missing edge.
- Add one dormant job that discovers `total`. Hold even if every active check passes.
- Leave a standby on legacy. Block runtime rollout until it is upgraded or isolated.
- Leave one queued `pair` call. Do not restore legacy behind that queue.
- If an external writer has already persisted an incompatible format, discard the
  stateless recovery assumption. Require reader compatibility, reconciliation and
  tested restore/replay or forward repair before authorizing the boundary.
- Supply a dangling output symlink. Refuse without choosing another location.
