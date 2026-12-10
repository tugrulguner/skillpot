# Release-verification: source-only first use

`release-verification` 0.1.0 checks what was published, what users are told to select, and what the selected route delivers. It writes one six-section `release-verification.md`. It is **not included in published SkillPot v0.6.0**; ordinary stable setup is unchanged.

## Install only this skill

With Node.js 22.20+ and Git, run in your agent's project:

```sh
npx skills@1.7.6 add https://github.com/tugrulguner/skillpot/tree/b341d6aff2c1a68d079e3cd3cc5e06d39764ff05 --skill release-verification
```

Select your agent in the installer. Keep the full immutable URL and explicit skill selector. Inspect existing destinations and preserve your edits before confirming an update; the installer can replace selected content. The [distribution record](release-verification-distribution.json) documents eight byte-identical files, exact source lock, project listing, selected removal and sibling preservation with the Codex project layout. This is filesystem evidence, not native loading or task efficacy.

## Try the offline case

From the selected installation, use `assets/practice/request.md` and `assets/practice/sources/observations.json`. Choose a fresh report directory outside the target and active profile, under a parent you own and approve. Ask:

> Use release-verification to review the two SkillPot v0.6.0 checkpoints in the bundled practice packet. Follow the supplied request, use only its inputs, and create one `release-verification.md` in the fresh external directory I approved. Do not browse, install, deploy, or change target state. Keep the prior mismatch separate from the later evidence gaps, and identify the next check and any remaining gates.

Read back the report: it should distinguish the published target, the source and served instructions, and the consumer receipts; a missing receipt is not proof of a bad install. Stop if the output path exists or is a symlink. See the [accepted proposal](release-verification-proposal.md) for the design and separate authored answers.
