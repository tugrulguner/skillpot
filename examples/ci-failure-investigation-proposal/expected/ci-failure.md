# CI investigation

## Decision

Do not edit a browser test on this evidence. CI at c71bc4a failed before the
browser suite ran. CI at 27ab3af passed, but its separate deployment failed before
publication. These runs do not establish what visitors saw.

## Execution record

All are pushes. IDs and selected step results below refer to `inputs/runs.json`;
revision prefixes identify the full heads there. The original browser logs also
show c71bc4a checked out each time. Other checkout identities are not independently
confirmed here. The CI matrix in `inputs/workflows.md` requires Python 3.11 through
3.14; all four jobs passed in each listed CI attempt.

| Run / attempt | Head | Browser job | Browser test | Verify job |
| --- | --- | --- | --- | --- |
| 43033462032 / 1 | c71bc4a | 130566125170 failed | skipped | 130571661885 failed |
| 43033462032 / 2 | c71bc4a | 130572221291 failed | skipped | 130578586736 failed |
| 43033462032 / 3 | c71bc4a | 130579579223 failed | skipped | 130585514058 failed |
| 43040174437 / 1 | 27ab3af | 130589536402 passed | passed | 130590302220 passed |

Deploy website 43040174398 / 1 at 27ab3af: job 130589536405 failed.
Build, browser test, deploy and public verification were skipped in this job.

## Failure chain

Each original website build passed. During Playwright installation with
`--with-deps`, package retrieval reported `Temporary failure resolving 'security.ubuntu.com'`.
The installer reported code 100 and the enclosing step exited 1. The next command,
`npm run test:browser`, was skipped. The CI `verify` step runs even on failure and
requires both checks and browser success. Its three failures follow from those
three setup failures, not three additional defects.

At 27ab3af the website workflow uses a pinned browser image and omits the runtime
installation. The deployment uses that image too but separately installs Python
requirements (deployment lines 36–39). Its PyYAML index certificate diagnostic at
14:37:44.2229562Z precedes the no-matching-distribution message. That message
does not establish that the version was unavailable. Deployment did not reach
line 49. This is not a propagation of the old CI failure.

## Competing explanations

The original failures show name resolution trouble, not whether a runner resolver
or a wider service failed. Successful contemporaneous resolution from independent
runners would weaken a broad outage explanation; matching failures across independent
networks would weaken a single-runner explanation. The later CI bypassed that fetch;
it did not demonstrate DNS recovery. Its workflow and workflow tests changed, so it
is not a fourth attempt. A browser regression could coexist but cannot explain a
skipped test. Only execution against the original target could check that behavior.

The deployment may lack trusted certificates or may have encountered an upstream
chain problem. A valid chain accepted by peer environments but rejected in that
image favors local trust configuration; independent rejection of the same invalid
chain points away from an image-only explanation. Neither cause is established.

## Next check

For the historical CI diagnosis, stop retrying. Ask the runner owner for retained,
redacted resolver comparisons at the three log times under approved read access.
If absent, leave attribution open. For delivery, ask the deployment owner first for
the certificate chain and trust-store evidence from the failed environment. If
missing, request approval for a non-deploying, certificate-validating index check
in the pinned image and a trusted control. Compare as above. If both pass today,
the historical cause remains unknown; check version availability only after a
successful index read. Stop on a trust failure. Never disable verification.

Require a separately authorized successful deployment and public artifact check
at the intended revision before declaring delivery. No commands, retries, edits
or deployments were performed for this report. Returned inline.
