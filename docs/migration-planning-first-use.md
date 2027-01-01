# Plan a migration one change at a time

`migration-planning` 0.1.0 is included in published SkillPot v0.9.0.
The [stable quickstart](quickstart.md) selects from the published 27-skill collection.

## Install just this skill

From the intended project with Git and Node.js 22.20+ available, inspect existing project and agent skill directories first. Back up local edits and stop on a conflict: the installer can replace files. Select your agent and project scope when prompted.

```sh
npx skills@1.7.6 add https://github.com/tugrulguner/skillpot/tree/v0.9.0 --skill migration-planning
```

Keep the whole directory. Check that the project lock selects `v0.9.0`. The distribution record below covers the earlier source pin; see the [publication record](releases/v0.9.0.md) for tag verification. Follow the [host setup](https://skillpot.modepot.io/host-setup/) to load the skill explicitly. To remove it after saving edits, use `npx skills@1.7.6 remove migration-planning` in the project and confirm only the intended scope and agent.

## Try the installed case

Supply a fresh destination outside the project, evidence and skill folders. Replace the bracketed path before use.

> Use migration-planning. Read the installed assets/practice task and inputs as text only. Can the shop upgrade its runtime first? Trace mixed versions and rollback after the first new caller. Identify the first blocker, its owner and the evidence needed to clear it. Do not run code, fetch anything or change the project. Write only [approved external directory]/migration-plan.md using the five template sections. Stop if the destination is unsafe or occupied.

Compare your plan with the [worked case](../examples/migration-planning-proposal/README.md) after practice. For a real migration, supply the contracts, supported versions, deployment units, consumer inventory, retained state, recovery objectives and available observations. Ask for a plan, not execution.

## What was verified

The [distribution record](migration-planning-distribution.json) covers a project-local selection with `--agent codex --yes` in an isolated directory. All 11 installed files matched the source pin. Listing, lock scope, selective removal and preservation of an unrelated skill passed. The installed records showed the registration failure and the adapter behavior across both versions. This check did not run a native agent, grade a generated plan or migrate a deployment.
