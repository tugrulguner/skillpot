# Release verification: <named target>

## Decision and boundary

Owner, decision, version/revision, channel, consumer/environment, checkpoints, aggregate verdicts, required scope and justified exclusions.

## Identities and evidence

Evidence IDs with precise locators, observed and expected identities, checkpoint/time, source, drift, freshness and provenance limits. Distinguish ref, commit, build, digest and receipt.

## Published artifacts and upstream gates

Publication, artifacts and applicable source/build/CI gates, once per applicable checkpoint. Record exclusions separately.

## Discovery and deployment

Current instructions/selection, deployment, observed serving and applicability. Separate old channels, source checkpoints and served content.

## Consumer result

Exact route, environment, outcome, selected artifact and verification assertion; state what was not exercised.

## Disposition and next check

Why the aggregate holds; preserve prior failures; smallest next check and conditional subsequent gates with owner, authorization, observable evidence and stop condition, or no further check.

<!-- For each gate include unique checkpoint ID, applicability, expected proposition, observation + evidence IDs, verdict and reason. Keep one row per gate in its assigned H2. Remove placeholders. -->
