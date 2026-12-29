# When a newer direct dependency leaves the same transitive risk

Start with the [task](task.md). The [worked report](expected/dependency-upgrade.md)
and [acceptance cases](expected/acceptance.md) are for reviewers after the exercise.
See the [proposed workflow](../../docs/dependency-upgrade-proposal.md).

This is a retrospective analysis of [#108](https://github.com/tugrulguner/skillpot/pull/108).
The [parent](https://github.com/tugrulguner/skillpot/tree/2c430e1fcc0448abba863c7eab5e8b3c9737a42a/website)
and [merged tree](https://github.com/tugrulguner/skillpot/tree/80ddf5097020553e53a5cc29d6c1150cc60fb52e/website)
are immutable references. No new dependency installation, audit or deployment is
part of the exercise. Historical conclusions do not establish current safety.

For maintainers, from the repository root run `python3 -m unittest discover -s tests -p test_dependency_upgrade_proposal.py`.
This checks frozen inputs, the recorded numeric intervals and copy-level controls
offline. It is not a general range evaluator or an agent performance test.
