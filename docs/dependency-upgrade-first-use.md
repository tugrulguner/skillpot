# Compare dependency upgrades before changing a lockfile

`dependency-upgrade` 0.1.0 is included in published SkillPot v0.9.0.
The [stable quickstart](quickstart.md) selects from the published 27-skill collection.

## Install just this skill

From the intended project with Git and Node.js 22.20+ available, inspect existing project and agent skill directories first. Back up local edits and stop on a conflict: the installer can replace files. Select your agent and project scope when prompted.

```sh
npx skills@1.7.6 add https://github.com/tugrulguner/skillpot/tree/v0.9.0 --skill dependency-upgrade
```

Keep the whole directory. Check that the project lock selects `v0.9.0`. The distribution record below covers the earlier source pin; see the [publication record](releases/v0.9.0.md) for tag verification. Follow the [host setup](https://skillpot.modepot.io/host-setup/) to load the skill explicitly. To remove it after saving edits, use `npx skills@1.7.6 remove dependency-upgrade` in the project and confirm only the intended scope and agent.

## Try the installed case

Supply a fresh destination outside the project, evidence and skill folders. Replace the bracketed path before use.

> Use dependency-upgrade. Read only the installed assets/practice task and inputs as text. Compare all three website resolutions against the recorded advisory ranges and consumer checks. Explain whether to retain the merged candidate and why a clean audit alone would be insufficient. Include the override removal condition and rollback risk. Do not run code, install packages, query services or change files other than [approved external directory]/dependency-upgrade.md. Use the four template sections. Refuse an existing or unsafe destination.

Check the result against the [worked case](../examples/dependency-upgrade-proposal/README.md) after practice. For your own update, supply the actual manifests, lockfiles, advisory snapshots, target environments and consumer expectations. Say which decision you need and which checks matter.

## What was verified

The [distribution record](dependency-upgrade-distribution.json) covers an isolated project-local selection with `--agent codex --yes`. All 11 installed files matched the source pin. Listing, lock scope, removal and preservation of a sibling skill passed. The installed records supported an offline comparison of the advisory intervals and SVG checks. No fresh website audit, native agent activation or task evaluation is claimed.
