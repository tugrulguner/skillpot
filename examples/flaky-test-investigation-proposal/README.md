# One missing field, two possible outcomes

Start with the [inspection task](task.md). The [proposal](../../docs/flaky-test-investigation-proposal.md)
describes the workflow. The [worked report](expected/flaky-test.md) and
[acceptance cases](expected/acceptance.md) are for reviewers only.

The original failure occurred during preparation of the v0.8.0 documentation
alignment. `inputs/failure.txt` retains the unittest output with the checkout prefix
replaced by `<checkout>`. The retry summaries in `inputs/context.md` are secondary
observations, not reconstructed logs. The later `inputs/controls.json` is a projection
of real calls, not a capture of the historical subprocess.

## Optional maintainer replay

Only with permission to run the reviewed local test and spawn child interpreters,
use a disposable copy of this proposal checkout. Check the three SHA-256 values
in the recording against the files first. The two subject files are from
[892e745](https://github.com/tugrulguner/skillpot/tree/892e745db14b53d2640433f1f9f10ec49a764b7d).
From the checkout root, allow one invocation, four cases and 15 seconds total:

```sh
python3 -B examples/flaky-test-investigation-proposal/inputs/probe.py
```

The standard-library probe observes both calls in the original test method.
The first child deliberately times out in every case. The second normally exits 7.
For `delay` the probe substitutes a child sleeping one second before exit 7;
for `missing` it attempts a nonexistent executable in the test's temporary directory.
It restores the original launch arguments for the final case. No persistent source
edits. Compare the ordered rows with the saved observations, keeping new output
separate. If startup is too slow even for a healthy control or an assertion fails
earlier, keep the failed attempt and stop. Never require timing reproduction in CI.
