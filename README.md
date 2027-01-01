# skillpot

<p align="center">
  <img src="assets/skillpot-lockup.png" alt="SkillPot — practical agent skills, from task to finished work" width="600">
</p>

<p align="center">Part of <a href="https://modepot.io/">ModePot</a>. &nbsp; <a href="https://skillpot.modepot.io/">Documentation</a> &nbsp; <a href="https://tugrul.modepot.io/">Created by Tugrul Guner</a></p>

<p align="center"><strong>Give your agent a workflow. Get work you can inspect.</strong></p>

<p align="center">Task-focused skills with project knowledge, practical procedures and explicit checks.<br>Use the same instruction bundles through Claude Code, Cursor, Codex or Hermes.</p>

<p align="center">
  <a href="https://github.com/tugrulguner/skillpot/releases/latest"><img src="https://img.shields.io/github/v/release/tugrulguner/skillpot" alt="Collection release"></a>
  <a href="https://github.com/tugrulguner/skillpot/actions/workflows/skill-source.yml"><img src="https://github.com/tugrulguner/skillpot/actions/workflows/skill-source.yml/badge.svg" alt="Source checks"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-yellow.svg" alt="MIT License"></a>
  <a href="https://discord.gg/u3AANZr6RG"><img src="https://img.shields.io/badge/Discord-Join%20ModePot-5865F2?logo=discord&amp;logoColor=white" alt="Join the ModePot Discord"></a>
  <a href="https://github.com/tugrulguner/skillpot"><img src="https://img.shields.io/github/stars/tugrulguner/skillpot?style=social" alt="GitHub stars"></a>
</p>

<p align="center">
  <a href="#quick-start">Quick start</a> ·
  <a href="catalog/README.md">Catalogue</a> ·
  <a href="docs/quickstart.md">Host setup</a> ·
  <a href="docs/skill-contract.md">Authoring reference</a> ·
  <a href="examples/modepot-project-skills/README.md">Examples</a> ·
  <a href="#boundaries">Boundaries</a> ·
  <a href="ROADMAP.md">Roadmap</a> ·
  <a href="CONTRIBUTING.md">Contributing</a>
</p>

## Quick start

The published collection is **[v0.8.0](https://github.com/tugrulguner/skillpot/releases/tag/v0.8.0)**,
with twenty-four skills, including architecture-planning, example-regression-check and change-qualification.
Its immutable release commit is `df0ddd0f4bfe7d9d13bd53531e39acaf86c75ca4`.
The earlier published v0.5.0 release contained seventeen skills; its
[historical publication record](docs/releases/v0.5.0.md) preserves that snapshot.
Per-package prerequisites and upstream unreleased-feature boundaries still apply.
See the [preparation/publication record](docs/releases/v0.8.0.md).

Install one skill with one command (Node.js 22.20+ and Git):

```sh
npx skills@1.7.6 add https://github.com/tugrulguner/skillpot/tree/v0.8.0 --skill decision-brief
```

The existing open-source skills CLI downloads the selected complete bundle, creates
its agent links and records its source in `skills-lock.json`. It supports Claude
Code, Cursor, Codex and Hermes among other hosts. Installation is project-local by
default; choose global installation explicitly only if that is what you want.
You do not need to clone this repository or manage skill folders yourself.
See the [automated installation guide](docs/quickstart.md) for choosing one skill,
agent, updates and removal. Installed instructions grant no extra task authority.

<details>
<summary>Advanced: inspect and place the files manually</summary>

Choose one task, inspect its instructions and copy the **complete selected directory**
into your host's documented skill location. This optional example uses Claude Code's
project scope and the published collection. Run it from a new source location you own:

```sh
(
  set -eu
  git clone --branch v0.8.0 --depth 1 https://github.com/tugrulguner/skillpot.git skillpot-source
  cd skillpot-source
  # Replace with an existing project you own.
  SKILL_ROOT="/absolute/owned-project/.claude/skills"
  mkdir -p "$SKILL_ROOT"
  mkdir "$SKILL_ROOT/intpot-python"
  cp -R skills/intpot-python/. "$SKILL_ROOT/intpot-python/"
)
```

The plain `mkdir` refuses an existing destination, including a same-name symlink.
The immutable v0.8.0 archive retains older setup commands that select v0.7.0 and
prepublication metadata. Keep the selected v0.8.0 checkout; use this current host guide
instead of rerunning an older checkout command from tagged docs.
Preserve local edits rather than merging over them. The selected bundle includes
`SKILL.md`, its pinned upstream guide and complete license notices; downloading the
source does not activate every other skill or install Intpot.

Open Claude Code in the target project and invoke `/intpot-python` with your task,
trusted input and allowed actions. For example:

> Use this skill to export my trusted Intpot App as a standalone CLI. Preserve existing
> files, ask before installing missing dependencies, and explain how to check the result.

Cursor supports `.cursor/skills/` and `.agents/skills/`; Codex uses `.agents/skills/`.
Hermes has an existing selective URL installer. Follow the
[harness-neutral host setup](docs/quickstart.md) for exact placement, invocation,
updates and removal. The host supplies tools and enforces permissions; installing
instructions grants no additional authority.

</details>

**Source only:** [Dependency upgrade](docs/dependency-upgrade-first-use.md) compares resolved versions, advisory ranges and consumer checks in `dependency-upgrade.md`. It is not in v0.8.0.

**Source only:** [Migration planning](docs/migration-planning-first-use.md) maps mixed versions, rollout gates and rollback order in `migration-plan.md`. It is not in v0.8.0.

**Source only:** [Flaky test investigation](docs/flaky-test-investigation-first-use.md) compares a failure with its retries and records what to capture next in `flaky-test.md`. It is not in v0.8.0.

## Choose a workflow

[v0.9.0 preparation](docs/releases/v0.9.0.md) covers 27 skills. It is not published. Use v0.8.0 for stable installs.

[v0.8.0 release record](docs/releases/v0.8.0.md) · [Engineering examples and discussion](https://github.com/tugrulguner/skillpot/discussions/109)

**New in v0.8.0:** [Change qualification](docs/change-qualification-first-use.md) weighs correctness and end-to-end costs against agreed criteria in `change-qualification.md`.

**New in v0.8.0:** [Example regression check](docs/example-regression-check-first-use.md) compares runnable examples across two versions and identifies coverage gaps in `example-regression.md`.

**New in v0.8.0:** [Architecture planning](docs/architecture-planning-first-use.md) compares designs and maps requirements to staged checks and rollback in `architecture-plan.md`.

[Audit-evidence](docs/audit-evidence-first-use.md) maps assertions to records, provenance and limits. It is included in v0.8.0.

[Release-verification](docs/release-verification-first-use.md) is included in v0.8.0. It checks publication, discovery and consumer delivery without granting release authority.

Published v0.8.0 contains twenty-four skills, including `decision-brief`,
`document-actions`, `invariant-audit`, and `performance-investigation`. Existing
installations are not automatically updated. The bundles retain their construction-time publication labels so their bytes match the immutable release; collection availability is recorded here and in the Release. The original `verification-loop` 0.2.0 bundle runs
acceptance-linked checks within existing local authorization, producing `verification.md`
and actual-byte evidence. Without execution permission it plans only. Optional setup
qualifies reusable project recipes; recurring misses become owner-reviewed diff-triggered
rule candidates. An input-only practice packet is included; authored example execution
is not task-efficacy evidence. See the
[verification-loop first-use guide](docs/verification-loop-first-use.md).

Published workflows are described in their individual first-use guides:
[claim-check](docs/claim-check-first-use.md), [change-impact](docs/change-impact-first-use.md),
[bug-repro](docs/bug-repro-first-use.md), [incident-triage](docs/incident-triage-first-use.md),
and [benchmark-audit](docs/benchmark-audit-first-use.md). Benchmark-audit produces
`benchmark-audit.md` with four claim-level verdicts, and reviews existing evidence
without running benchmarks or models. The stable v0.8.0 release contains these workflows.
The original two workflows retain
[published field-consistency corrections](docs/field-consistency.md) to those two
skills. The stable clone above selects their published snapshot; the first-use guides
select v0.8.0.
Publication does not promote repository-readiness beyond its experimental scope.

The original `experiment-design` bundle turns a decision and bounded evidence into a
falsifiable, permission-aware `experiment.md` plan; it separates decision/design,
execution authority and evidence, and permits blocked or no-new-experiment outcomes.
Inspection/planning only; no experiment, model or benchmark is run. Its accepted
retrospective fixture and its expected oracle remain outside the installed input-only practice.
See the [experiment-design first-use guide](docs/experiment-design-first-use.md).

Published `invariant-audit` 0.1.0 reviews one named technical guarantee against
bounded source/observations and produces seven-section `invariant-audit.md`. Inspection-
first, not formal proof; use existing bounded execution permission only after inspecting
commands and side effects, otherwise propose the smallest next check. It does not update existing installs. Its complete nine-file installation, exact source lock, listing and selected removal were verified in an isolated project; see the [first-use guide](docs/invariant-audit-first-use.md).

```sh
npx skills@1.7.6 add https://github.com/tugrulguner/skillpot/tree/v0.8.0 --skill invariant-audit
```

Published **performance-investigation 0.1.0** is a
inspection-first workflow for diagnosing one measured symptom. It produces a
seven-section `investigation.md` with competing hypotheses, discriminators, known
and unresolved findings, and a smallest permission-aware follow-up. It is distinct
from benchmark-claim auditing and does not optimize systems. Existing installations are
not automatically updated.
See the [performance-investigation first-use guide](docs/performance-investigation-first-use.md).

```sh
npx skills@1.7.6 add https://github.com/tugrulguner/skillpot/tree/v0.8.0 --skill performance-investigation
```

The published v0.8.0 source above contains the complete eleven-file bundle.
Its isolated installation, exact eleven-file hashes, source lock, listing, removal and sibling preservation were verified; see the first-use guide.
Inspect existing installation destinations before confirming: installation may
replace local edits, and existing copies are not automatically updated.

The [collection hardening guide](docs/skill-hardening.md) records a review of all
fourteen bundles at the historical snapshot it records, corrected standalone references
and worked-output consistency, and a fresh individual-installation matrix for every
bundle at that historical snapshot. The published v0.8.0 collection contains twenty-four bundles, including `invariant-audit` and `performance-investigation`.

Current source also contains a [Dexpot-only published-guide refresh](docs/published-upstream-refresh.md):
instruction version 0.3.0 targets Dexpot v0.8.1's path-annotation correction and is included
in v0.5.0. The earlier v0.4.1 archive retains instruction 0.2.0 and its v0.8.0 pin.
Existing installations are not automatically updated.

| Task | Skill |
| --- | --- |
| Scaffold, inspect or export through the Intpot CLI | [intpot-cli](skills/intpot-cli/SKILL.md) |
| Define, inspect or convert through Intpot's Python API | [intpot-python](skills/intpot-python/SKILL.md) |
| Build typed APIs with bounded agent-owned decisions | [summonpot](skills/summonpot/SKILL.md) |
| Build synchronous typed HTTP APIs | [dexpot](skills/dexpot/SKILL.md) |
| Use the embedded database preview with explicit limits | [refpot-database](skills/refpot-database/SKILL.md) |
| Prepare/review changes specifically in Summonpot | [summonpot-pr-review](skills/summonpot-pr-review/SKILL.md), [summonpot-code-review](skills/summonpot-code-review/SKILL.md) |
| Audit a repository against an exact delivery goal | [repository-readiness](skills/repository-readiness/SKILL.md), experimental |
| Extract stated actions and unresolved questions from documents | [document-actions](skills/document-actions/SKILL.md) 0.1.2, included in v0.5.0; [first-use steps](docs/quickstart.md#try-document-actions-from-pinned-source) |
| Compare alternatives against a bounded evidence packet | [decision-brief](skills/decision-brief/SKILL.md) 0.1.1, included in v0.5.0 |
| Triage symptoms and logs into an evidence-backed investigation handoff | [incident-triage](skills/incident-triage/SKILL.md) 0.1.0, published in v0.5.0; `incident.md` and `timeline.md`; [one-command setup](docs/incident-triage-first-use.md); inspection-only by default |
| Minimize a reported failure into a runnable reproducer and regression test | [bug-repro](skills/bug-repro/SKILL.md) 0.1.0, published in v0.5.0; [one-command setup](docs/bug-repro-first-use.md); execution requires explicit permission |
| Map a code change to evidenced impacts and focused checks | [change-impact](skills/change-impact/SKILL.md) 0.1.0, published in v0.5.0; produces `impact.md` and `verification.md`; [one-command setup](docs/change-impact-first-use.md) |
| Audit a performance claim against existing benchmark evidence, without rerunning trials | [benchmark-audit](skills/benchmark-audit/SKILL.md) 0.1.0, published in v0.5.0; inspection-only; [first-use guide](docs/benchmark-audit-first-use.md) |
| Audit a named technical guarantee against bounded source and observations | [invariant-audit](skills/invariant-audit/SKILL.md) 0.1.0, published in v0.6.0; produces `invariant-audit.md`; inspection-first; [first-use guide](docs/invariant-audit-first-use.md) |
| Diagnose one measured performance symptom and distinguish plausible causes | [performance-investigation](skills/performance-investigation/SKILL.md) 0.1.0, published in v0.6.0; produces seven-section `investigation.md`; [first-use guide](docs/performance-investigation-first-use.md) |
| Compare designs and plan rollback | [architecture-planning](skills/architecture-planning/SKILL.md) 0.1.0; `architecture-plan.md` |
| Check real examples across versions | [example-regression-check](skills/example-regression-check/SKILL.md) 0.1.0; `example-regression.md` |
| Decide whether a change qualifies | [change-qualification](skills/change-qualification/SKILL.md) 0.1.0; `change-qualification.md` |
| Check what was published, advertised and delivered | [release-verification](skills/release-verification/SKILL.md) 0.1.0, first published in v0.7.0; `release-verification.md`; [first-use guide](docs/release-verification-first-use.md) |
| Map assertions to records, gaps and conflicts | [audit-evidence](skills/audit-evidence/SKILL.md) 0.1.0, first published in v0.7.0; `evidence-index.md`; [first-use guide](docs/audit-evidence-first-use.md) |
| Plan a falsifiable, permission-aware experiment before new observations | [experiment-design](skills/experiment-design/SKILL.md) 0.1.0, published in v0.5.0; `experiment.md`; [first-use guide](docs/experiment-design-first-use.md); no execution by default |
| Verify a code change against user-visible criteria | [verification-loop](skills/verification-loop/SKILL.md) 0.2.0, published in v0.5.0; `verification.md`, optional qualified recipe and rule candidates; executes within authorization, plans otherwise; [first-use guide](docs/verification-loop-first-use.md) |
| Review a draft's factual claims against bounded evidence | [claim-check](skills/claim-check/SKILL.md) 0.1.1, published in v0.5.0; [one-command setup](docs/claim-check-first-use.md) |

Consumer guidance and contributor policies are separate choices. Summonpot's review
policies do not govern unrelated projects or authorize a merge. See the
[task-first catalogue](catalog/README.md) for source ownership and scope.

## How the collection works

A skill combines a `SKILL.md` entry point with directly linked references, scripts or
assets where useful. The entry point explains triggers, prerequisites, the procedure,
failure handling and completion checks. Supporting material loads when needed.

Public ModePot project guides remain canonical upstream. SkillPot distributes
reviewed immutable snapshots, preserves complete notices and source hashes, and
records adaptations instead of independently inventing product APIs. The
[machine-readable catalogue](catalog/modepot-sources.json) identifies the exact pins.
Private skill stores are not copied into this library.

The original repository-readiness skill produces a cited report rather than changing
or publishing its target. Its [task and report example](examples/repository-readiness/README.md)
and [compatibility record](skills/repository-readiness/compatibility.md) explain its
experimental scope.

### Original workflow design

<p align="center">
  <img src="assets/skillpot-workflow.png" alt="Original planned workflow overview: real inputs and constraints, a reusable procedure, then artifacts with checks. This is conceptual design artwork, not a runtime trace or proof of execution." width="960">
</p>

This preserved illustration describes the project's original planned workflow. It is
conceptual design history, not an additional shipped skill, a live agent run or a
requirement to produce videos. The catalogue above describes what is available now.

## Examples and reference

- [Document actions worked example](examples/document-actions/README.md): fictional documents, expected classifications and offline acceptance checks. These are authored fixtures, not observed agent extractions. Included in v0.5.0.
- [Decision brief worked example](examples/decision-brief/README.md): a parent-authored CSV/SQLite comparison, pinned documentation excerpts and four failure cases. Its offline checker validates artifact integrity, not agent performance. Included in v0.5.0.
- [Product consumer examples](examples/modepot-project-skills/README.md): actual sources,
  setup, expected checks and explicit product pins. v0.14.0 Intpot provenance examples
  are distinguished from older runtime records.
- [Host installation guide](docs/project-skill-installation.md): selective resources,
  source inspection and the existing Hermes installer.
- [Skill authoring contract](docs/skill-contract.md): metadata, procedure, permissions,
  resources and maintenance requirements.
- [Release and refresh policy](docs/release-policy.md): immutable collection tags,
  upstream freshness, user-edit preservation and publication readback.
- [Website source](website/): product-owned documentation and build/deployment setup.
  The documentation is live at [skillpot.modepot.io](https://skillpot.modepot.io/).

## Boundaries

- SkillPot distributes instructions, not an agent runtime, MCP replacement, custom
  installer or marketplace. Product dependencies and paid services require separate setup.
- Documented harness integration follows official skill specifications and offline
  source validation. Local account state and live model trials are not integration gates.
- Refpot remains a preview; repository-readiness remains experimental. Keep each
  product's actual prerequisites and supported subset rather than inferring broad support.
- Source checks do not establish universal runtime behavior, safety or improved model
  performance. Skills cannot enforce the host's permission boundary.
- Existing [installation records](evaluations/modepot-project-skills/native-install-001/README.md),
  [consumer replays](evaluations/modepot-project-skills/consumer-tasks-001/README.md) and
  [host observations](evaluations/harness-portability/explicit-codex-001/README.md)
  retain their original pins, failures and assistance. They are historical observations,
  not prerequisites for users of another harness.

## Community and contributing

Join the [ModePot Discord](https://discord.gg/u3AANZr6RG) for questions and exploratory
discussion. Use [GitHub Issues](https://github.com/tugrulguner/skillpot/issues) for
reproducible problems and scoped proposals. Do not include private data or credentials.

Read [CONTRIBUTING.md](CONTRIBUTING.md) for setup/check commands and the
[roadmap](ROADMAP.md) for current work. Useful contributions include clearer procedures,
public examples, source/notice checks and fixes for real failure cases. Discuss
substantial scope before implementation. Repository contributors and coding agents
should read [AGENTS.md](AGENTS.md).

[Star the repository](https://github.com/tugrulguner/skillpot) or bring a concrete task
with inputs, expected output and permissions. Broad usefulness is earned through
maintained workflows, not catalogue size.

## License

[MIT](LICENSE). Incorporated sources retain their complete notices. Third-party tools
and services retain their own licenses and terms.
