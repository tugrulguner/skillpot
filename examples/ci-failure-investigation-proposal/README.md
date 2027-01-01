# Two red jobs, no browser assertions

Start with the [task](task.md) and the two inputs only. Compare with the
[worked report](expected/ci-failure.md) and [review criteria](expected/acceptance.md)
afterwards. This is retrospective analysis, not a rerun or a measured agent trial.

[Run records](inputs/runs.json) project public GitHub Actions metadata for SkillPot
[original CI](https://github.com/tugrulguner/skillpot/actions/runs/43033462032),
[later CI](https://github.com/tugrulguner/skillpot/actions/runs/43040174437) and
[later deployment](https://github.com/tugrulguner/skillpot/actions/runs/43040174398).
For each run ID, the source is `repos/tugrulguner/skillpot/actions/runs/{id}` and
its `attempts/{attempt}/jobs` endpoint. Job heads matched their run. All jobs are
listed per attempt; `steps` selects build, browser test, failures and selected
deployment skips. An empty selection does not mean zero steps ran. Run conclusion
is the latest, not a substitute for earlier job outcomes. Timestamped fragments
come from `actions/jobs/{id}/logs`; deployment lines retain only the first 125
characters at most. Logs may expire. [Workflow excerpts](inputs/workflows.md)
are from the linked commits. Source and records concern this repository only.
