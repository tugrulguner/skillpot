# Investigate a test that passed on retry

`flaky-test-investigation` 0.1.0 is included in published SkillPot v0.9.0.
The [stable quickstart](quickstart.md) selects from the published 27-skill collection.

## Install just this skill

From the intended project with Git and Node.js 22.20+ available, inspect existing project and agent skill directories first. Back up local edits and stop on a conflict: the installer can replace files. Select your agent and project scope when prompted.

```sh
npx skills@1.7.6 add https://github.com/tugrulguner/skillpot/tree/v0.9.0 --skill flaky-test-investigation
```

Keep the whole directory. Check that the project lock selects `v0.9.0`. The [pre-release source receipt](flaky-test-investigation-distribution.json) records its earlier commit pin; public tag selection was verified separately in the [v0.9.0 publication record](releases/v0.9.0.md). Follow the [host setup](https://skillpot.modepot.io/host-setup/) to load the skill explicitly. To remove it after saving edits, use `npx skills@1.7.6 remove flaky-test-investigation` in the project and confirm only the intended scope and agent.

## Try the installed packet

Choose a fresh file named `flaky-test.md` in a trusted directory outside the project, evidence and installation. Replace the destination below before use.

> Use flaky-test-investigation. Inspect only the installed assets/practice packet as text. Was the missing exit code caused by a timeout? Compare the attempts, identify the exact failing call and explain which observation would distinguish competing causes. Do not run code, fetch files or modify the test. Write only the four-section report at [approved external path to flaky-test.md]. Stop if it already exists or is unsafe.

Check every attempt against its evidence. Ask which explanation a passing retry rules out and whether a control establishes what happened in the original run. For your own case supply the failure, retry history, relevant code and allowed environment details instead of the packet.

## Verification boundary

The [distribution record](flaky-test-investigation-distribution.json) covers a clean local Codex project selected with `--agent codex --yes`. All 13 files matched the pin. Listing, lock contents, selected removal and sibling preservation were checked. The installed records were inspected without running the probe. This was not a native agent session or an evaluation of diagnosis quality. The [worked case](../examples/flaky-test-investigation-proposal/README.md) is for review after practice.
