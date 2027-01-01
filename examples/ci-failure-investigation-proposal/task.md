# What should we investigate?

As the maintainer, I need to know whether to change a browser test after run
43033462032, and whether the later green CI proves the site shipped. Use only
[runs](inputs/runs.json) and [workflow lines](inputs/workflows.md). Do not fetch,
execute, rerun, change or deploy anything. Return `ci-failure.md` inline with
Decision, Execution record, Failure chain, Competing explanations and Next check.
Cite each attempt, cover independent gates, and tell me what evidence would change
your advice, who can get it and when to stop.
