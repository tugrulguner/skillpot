# Audit-evidence: source-only first use

`audit-evidence` 0.1.0 produces a five-section `evidence-index.md` that maps assertions to scoped records. It tracks provenance, freshness, gaps, conflicts and omissions without certifying the underlying claims. It is **not included in published SkillPot v0.6.0**.

## Install only this skill

With Node.js 22.20+ and Git, run this in your agent's project and choose your agent when prompted:

```sh
npx skills@1.7.6 add https://github.com/tugrulguner/skillpot/tree/0522adf14d86dfe255eb479683b2ac681af14b07 --skill audit-evidence
```

Keep the full pinned URL and exact selector. Inspect installed destinations and preserve any local edits before confirming updates; the installer can replace selected content. See the [distribution record](audit-evidence-distribution.json) for the measured Codex project filesystem placement. That record does not establish native loading or model/task efficacy.

## Try the offline case

Use `assets/practice/request.md`, `assets/practice/assertions.json` and `assets/practice/sources/records.json` from the installed bundle. Choose a fresh external report directory under a parent you own and approve, outside the target and active profile. Ask:

> Use audit-evidence to map the six assertions in the installed offline packet to their source records. Follow the supplied request and use only its inputs. Write one `evidence-index.md` in the fresh external directory I approved. Do not browse, rerun the install or change the records. Distinguish a real contradiction from a change across checkpoints or missing evidence, and preserve omissions without restoring private values.

Read the report back against the input assertions and exact source locators. A displayed install command is not an install receipt and an excerpt is not an independent observation. The [design and worked index](audit-evidence-proposal.md) are separate from the installed inputs.
