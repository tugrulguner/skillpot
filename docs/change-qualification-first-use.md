# Change qualification: source-only first use

`change-qualification` 0.1.0 helps a maintainer decide whether a specific change meets agreed requirements. It is **not included in published SkillPot v0.7.0**. Use this exact source revision.

## Install one skill

From an owned project with Git and Node.js 22.20+, inspect the intended target and preserve local edits before confirming replacement. Select your agent.

```sh
npx skills@1.7.6 add https://github.com/tugrulguner/skillpot/tree/e789a0adcb3998f3f3b273f2daa80b838f7391c4 --skill change-qualification
```

The [distribution record](change-qualification-distribution.json) covers project-local Codex placement in an isolated environment with Node v26.12.1. All 11 installed files matched source. Listing and lock selected only this skill. Removal cleared the selection and preserved a sibling. This checks placement, not automatic activation or agent task quality.

## Try the offline decision

Choose a trusted existing parent outside the project, installed files and agent state. Supply its path and an unused child name. If needed, point your agent directly to the installed `SKILL.md` and record manual use.

> Use change-qualification. Read assets/practice/task.md first, then the inputs as text. Decide whether the proposed comparison change qualifies. Trace the controls, recompute both metrics from paired rows and explain what the results cannot establish. Do not run the example scripts, fetch targets or modify the project. Create only change-qualification.md in the approved fresh directory.

Check the six report sections, raw sample references, losing cases and submission boundary. Compare with the [worked trial](../examples/change-qualification-proposal/README.md) only after the report is complete. Keep partial output if creation fails and choose a fresh destination. This is a review of recorded observations, not a benchmark rerun.

## Use on a real change

> Before editing, agree with me on the user workflow, exact baseline, minimum gain, maximum losses and rollback trigger. Identify independent correctness checks and the cost of measurement. Stop for approval before implementation or execution. No submission, merge or release.

After agreement, provide exact permissions and evidence locations. Require a new decision when the candidate or relevant inputs change. See the [design](change-qualification-proposal.md) for the distinction between a failed gate and missing evidence.
