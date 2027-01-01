# Architecture planning: published first use

`architecture-planning` 0.1.0 turns a design question into one `architecture-plan.md`. It is **included in published SkillPot v0.9.0**.

## Install only this skill

With Git and Node.js 22.20+ in an owned project, run the command and choose your agent. Inspect the destination and back up edits before confirming; an update can replace local work.

```sh
npx skills@1.7.6 add https://github.com/tugrulguner/skillpot/tree/v0.9.0 --skill architecture-planning
```

The original receipt below records the pre-release source pin, not the tag. The [publication record](releases/v0.9.0.md) covers the tag.

The [installation receipt](architecture-planning-distribution.json) covers project-local Codex selection on macOS 26.5.2 arm64 with Node v26.12.1. All nine files matched the pinned source. Listing, lock identity, selective removal, lock cleanup and preservation of a sibling passed. This is filesystem evidence, not native activation, task evaluation or a guarantee for other hosts.

## Try the offline case

Find `assets/practice/` in the installed directory. Pick an existing, trusted parent you own outside your checkout, inputs and active agent state. Supply its path and a new child name to the agent. Do not pre-create that child. If the skill is not discovered, provide its installed `SKILL.md` explicitly and record this as manual use.

> Use architecture-planning to decide where to catch conflicting SkillPot installation advice. Read only the bundled practice request and its input packet as case material. Use the fresh external destination I approved. Produce one architecture-plan.md. Do not run the recorded commands, change the site or implement the plan.

Check the six headings against the installed template. Does the recommendation explain why the selected check missed the conflict, preserve legitimate history, assign verification and rollback to owners, and distinguish evidence from proposed checks? Compare with the [worked example](../examples/architecture-planning-proposal/README.md) only after writing. A different design can meet the same requirements. If creation fails, preserve any partial report and request a fresh destination. The [proposal](architecture-planning-proposal.md) documents the decision boundaries.
