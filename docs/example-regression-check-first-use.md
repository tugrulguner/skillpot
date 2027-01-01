# Example regression check: published first use

`example-regression-check` 0.1.0 maps real consumer workflows to assertions, compares two package versions and produces `example-regression.md`. It is **included in published SkillPot v0.9.0**.

## Install only this skill

Run in an owned project with Git and Node.js 22.20+ and select your agent. Inspect the destination and preserve edits before confirming: installation can replace local content.

```sh
npx skills@1.7.6 add https://github.com/tugrulguner/skillpot/tree/v0.9.0 --skill example-regression-check
```

The original receipt below records the pre-release source pin, not the tag. The [publication record](releases/v0.9.0.md) covers the tag.

The [distribution record](example-regression-check-distribution.json) covers an isolated project-local Codex selection on macOS 26.5.2 arm64 with Node v26.12.1. All 12 files matched. The list and lock contained only this selection; removal cleared it and preserved a sibling. This does not establish automatic activation or agent task quality.

## Review the included checkout case offline

Choose an existing trusted parent outside the target, skill installation and active agent state. Give the agent its path and an unused child name. Do not create the child yourself. If automatic discovery fails, explicitly supply the installed `SKILL.md` and record manual use.

> Use example-regression-check. Read the installed assets/practice/task.md and assets/practice/inputs/ as case data. Review the recorded Dexpot comparison, identify the cases missing paired evidence and explain whether each difference meets the consumer requirement. Create only example-regression.md in the fresh external directory I approved. Do not execute scripts, open listeners, install dependencies or edit the target.

Check the six headings against the template. Can you trace every decision to an assertion and both observations? Check that expected rejection, actual failure and wrong-version setup refusal remain separate. Compare with the [worked case](../examples/example-regression-check-proposal/README.md) only after completing the report. If writing fails, retain the partial output and request a new destination.

## Compare your own package

Supply exact artifacts, supported runtimes, essential journeys and versioned expectations. State permitted commands, edits, data, resources, time limits and cleanup. For example:

> Compare the two builds in the isolated environments I supplied. Reuse our runnable examples and the approved local test commands. Map every required journey to its assertion, including rejected inputs and recovery. Record actual loaded versions and preserve failed attempts. Report missing examples rather than changing the repository. No new dependencies, network calls or listeners. Write the report and redacted receipts only to the approved fresh location.

Allow example edits or service startup separately if needed. The optional Dexpot replay uses Python, isolated packages and local HTTP servers; the [case instructions](../examples/example-regression-check-proposal/README.md) explain its setup. The [design record](example-regression-check-proposal.md) defines the comparison rules.
