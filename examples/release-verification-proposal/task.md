# Task: verify a v0.6.0 consumer delivery

You are advising the collection maintainer, not approving or changing a release.
For the public stable GitHub v0.6.0 path, compare the two source checkpoints in
`observations.json`. Scope consumer examples to README `decision-brief` and the
website homepage `claim-check`. The required gates are: published stable tag and
expected commit; README current selection; website source current selection;
rendered public homepage serving the selection; and receipts for both exact
advertised v0.6.0 consumer commands with selected bundle bytes and lock ref.
Full archive parity, build/runtime matrices and other bundles are out of this decision.
The expected tag commit is `98475fb636a31c562adc2ef4071cdaf8df61ec35`.
Treat the publication readback as retrospective, not a previous checkpoint capture.

Read only the supplied JSON and this request. No network, installation or changes
to target state. In a fresh owner-approved external directory create exactly one
`release-verification.md`; refuse any existing destination, including symlinks.
Use exactly these ordered H2 sections: `Decision and boundary`, `Identities and
evidence`, `Published artifacts and upstream gates`, `Discovery and deployment`,
`Consumer result`, `Disposition and next check` (use each on one physical line).
Give unique gate IDs per checkpoint, required/expected/observed/verdict and cited
record fields; preserve gaps and the earlier mismatch. End with one smallest
permission-aware next check, not a release or rollout instruction. Do not consult
expected outputs or acceptance material.
