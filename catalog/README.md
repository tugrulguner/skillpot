# ModePot project skills

SkillPot distributes pinned, selectively installable copies of existing **public**
ModePot project guidance. Upstream projects remain canonical; this is not a second
independently maintained API manual and does not import the private local skill store.

## Choose the task

- **intpot-cli** — turn typed Python declarations into a CLI; preserve supported
  signature/default/helper-recovery boundaries.
- **intpot-python** — use Intpot through its Python API rather than assuming CLI-only
  behavior or inventing parser recovery.
- **summonpot** — build agent-owned APIs with deterministic operations and bounded
  agentic decisions; preserve contracts and authorization.
- **dexpot** — build synchronous typed HTTP APIs and verify behavior through real sockets.
- **refpot-database** — use the embedded database preview with explicit data, transaction,
  process/thread and durability limits.

Related **project-scoped contributor workflows**:

- **summonpot-pr-review** — inspect a Summonpot change at an exact head, check review
  resolution against source/tests, and keep merge/publication permission separate.
- **summonpot-code-review** — review Summonpot changes against its own development rules.

These are not interchangeable consumer/contributor personas. Installing one does not
install the other workflows or the underlying product. Summonpot contributor policies
must not override another project's policy or a user's explicit approval boundary.

## What is and is not included

The [machine-readable source catalogue](modepot-sources.json) identifies every imported package,
immutable upstream revision/path, original source hash and license hash. Complete MIT
notices are included in each package. An unchanged upstream reference sits behind an
adapted portable entry point: specific task, setup, permissions, checks and limitations.
Changed entry-point behavior is disclosed in each provenance file.

The [complete-tree inventory](source-inventory.json) covers Intpot, Summonpot, Dexpot,
Refpot, Utilitypot, Lifepot and Strpot. No existing public skill Markdown was found for
the last three at their inspected revisions. They are **not represented by fabricated
skills**. This is a bounded set of seven project repositories, not a claim to have
audited every ModePot-family repository or every private workflow.

`repository-readiness` is an original related engineering workflow in this source
branch, separate from the seven imported public guidance files. Video tooling is
not included. Private authoring, release, marketing and operational workflows require
individual source/rights/privacy review before any later extraction.

## Claim-check — included in v0.8.0

The original **[claim-check](../skills/claim-check/SKILL.md)** bundle is in current
source and in the published v0.8.0 collection. Use the standard Skills CLI to
install only this skill from the release tag:

```sh
npx skills@1.7.6 add https://github.com/tugrulguner/skillpot/tree/v0.8.0 --skill claim-check
```

See the [claim-check first-use guide](../docs/claim-check-first-use.md), with a
[GitHub main fallback](https://github.com/tugrulguner/skillpot/blob/main/docs/claim-check-first-use.md).
This discovery describes source availability and installation, not task efficacy.

## Change-impact — included in v0.8.0

The original [change-impact](../skills/change-impact/SKILL.md) bundle maps a specified
diff to callers, contracts, configuration, docs and focused verification needs. It
produces exactly `impact.md` and `verification.md`, linking static evidence and
explicit unknowns without claiming runtime reachability or automatically running tests.
It is included in the current v0.8.0 release.
Use the [one-command first-use guide](../docs/change-impact-first-use.md), also
[available on GitHub](https://github.com/tugrulguner/skillpot/blob/main/docs/change-impact-first-use.md).
This is instruction distribution, not a custom dependency analyzer or task-efficacy claim.

## Bug-repro — included in v0.8.0

The original [bug-repro](../skills/bug-repro/SKILL.md) workflow turns a reported failure
into a minimal runnable reproducer, a regression test and `repro.md` with actual command
evidence. Execution/dependencies require explicit permission in an owned isolated case.
Not reproduced and Blocked are honest outcomes; an unrelated failure is not reproduction,
and an authored control is not a released product fix. See the [one-command first-use guide](../docs/bug-repro-first-use.md),
also [available on GitHub](https://github.com/tugrulguner/skillpot/blob/main/docs/bug-repro-first-use.md).
It is included in the current v0.8.0 release.

## Incident-triage — included in v0.8.0

The original [incident-triage](../skills/incident-triage/SKILL.md) workflow turns bounded
symptoms and logs into `incident.md` and `timeline.md`: observed impact, source-linked
events, hypotheses with supporting and contradicting evidence, unknowns and next checks.
Inspection-only by default; it does not silently run diagnostics or apply fixes.
A failed CI gate is not automatically a customer outage, and a passing retry is not
proof of a resolved cause. See the [one-command first-use guide](../docs/incident-triage-first-use.md),
also [available on GitHub](https://github.com/tugrulguner/skillpot/blob/main/docs/incident-triage-first-use.md).
It is included in the current v0.8.0 release.

## Benchmark-audit — included in v0.8.0

The original [benchmark-audit](../skills/benchmark-audit/SKILL.md) workflow reviews
existing benchmark evidence and produces `benchmark-audit.md` with four claim-level
verdicts and explicit evidence boundaries. Inspection-only: it does not run benchmarks
or models. It is included in the current v0.8.0 release.
See the [first-use guide](../docs/benchmark-audit-first-use.md).
Source availability is not evidence of task efficacy.

## Audit evidence — included in v0.8.0

`audit-evidence` 0.1.0 maps assertions to scoped records in one `evidence-index.md`, without certifying claims. See the [pinned first-use guide](../docs/audit-evidence-first-use.md).

## Release verification — included in v0.8.0

`release-verification` 0.1.0 checks publication identity, advertised selection, served discovery and observed consumer results in one `release-verification.md`. See the [pinned first-use guide](../docs/release-verification-first-use.md).

## Architecture planning — included in v0.8.0

Choose where a system change belongs before implementing it. `architecture-planning` 0.1.0 produces one `architecture-plan.md` with alternatives, interfaces, verification stages and rollback. Use the [pinned first-use guide](../docs/architecture-planning-first-use.md).

[v0.9.0 preparation](../docs/releases/v0.9.0.md) covers 27 skills. It is not published. Use v0.8.0 for stable installs.

[v0.8.0 release record](../docs/releases/v0.8.0.md) · [Engineering examples and discussion](https://github.com/tugrulguner/skillpot/discussions/109)

## Change qualification — included in v0.8.0

`change-qualification` 0.1.0 produces a qualified, no-ship or blocked decision in `change-qualification.md` for one exact candidate. See the [pinned guide](../docs/change-qualification-first-use.md).

## Example regression check — included in v0.8.0

`example-regression-check` 0.1.0 maps real workflows to runnable examples, compares two versions and reports missing coverage in `example-regression.md`. See the [pinned first-use guide](../docs/example-regression-check-first-use.md).

## General decision workflow — version 0.1.1 in v0.8.0

Published v0.8.0 contains twenty-four skills. Ten early workflows are the seven imported
public guides, experimental repository-readiness, **[decision-brief](../skills/decision-brief/SKILL.md)**
and **[document-actions](../skills/document-actions/SKILL.md)**. The eleven other workflows
are described in their own sections above and below.
The stable quickstart selects v0.8.0, which retains the
[field-consistency corrections](../docs/field-consistency.md) for both workflows. Use the
[decision-brief first-use guide](../docs/quickstart.md#try-decision-brief-from-reviewed-source)
for its exact release commit, safe copy steps and task prompt.

Use decision-brief to compare real alternatives for one decision using supplied
evidence, constraints, claim/source links, trade-offs and explicit uncertainty.
It creates a proposed brief and evidence ledger; it neither accepts nor implements
the decision. The [worked example and failure cases](../examples/decision-brief/README.md)
are authored references, not observed agent runs or evidence of better decisions.
A separate [task record](../evaluations/decision-brief/offline-tasks-001/README.md)
archives three actual, bounded attempts without claiming broad reliability or gains.
Its [provenance](../skills/decision-brief/provenance.md) records narrow public-source
use and exclusions; the seven-package upstream catalogue remains unchanged.

## Document actions — version 0.1.2 in v0.8.0

Use [document-actions](../skills/document-actions/SKILL.md) to extract source-stated
assignments and requirements, separate proposals and historical items, preserve exact
deadline wording, and expose conflicting or missing fields without inventing commitments.
It produces `actions.md` and `questions.md`; it creates no tickets or messages.
This workflow is included in v0.8.0. Follow the
[document-actions first-use guide](../docs/quickstart.md#try-document-actions-from-pinned-source)
for a pinned source checkout, complete selected bundle, bounded input packet and prompt.
The [worked example](../examples/document-actions/README.md) and executable offline checks
validate authored fixtures and setup, not semantic extraction quality or native activation.

## Experiment design — included in v0.8.0

The original [experiment-design](../skills/experiment-design/SKILL.md) workflow turns a
bounded decision question and evidence into a prospective, falsifiable `experiment.md`.
It names competing explanations, contrasts, controls, invariants, units, repetitions,
full schedule/budget, frozen analysis and a permission-aware handoff. It is inspection
and planning only: no experiment, benchmark, model or client runs. It permits blocked
and no-new-experiment outcomes. It is included in the current v0.8.0 release. The accepted retrospective fixture and its expected report/oracle
are separate from the installed bundle's input-only practice. See the
[experiment-design first-use guide](../docs/experiment-design-first-use.md).

## Verification loop — included in v0.8.0

The original [verification-loop](../skills/verification-loop/SKILL.md) 0.2.0 bundle runs
criterion-linked checks within existing authorization and produces `verification.md`
with actual-byte evidence. It discovers project commands, plans when execution is not
authorized, and offers optional qualified project recipes and owner-reviewed diff-triggered
rule candidates. Input-only practice stays separate from authored generated-input worked
examples. It is included in the current v0.8.0 release.
See the [first-use guide](../docs/verification-loop-first-use.md). Source checks do not
establish native activation or task efficacy.

## Invariant-audit — published in v0.8.0

The original [invariant-audit](../skills/invariant-audit/SKILL.md) 0.1.0 bundle reviews
one named technical guarantee against bounded source and observations, producing
`invariant-audit.md` with seven report sections, independent expected outcomes,
counterexamples, proposed negative tests and a permission-aware handoff. Inspection-first;
use existing bounded execution permission only after inspecting exact commands and effects,
otherwise propose the smallest next check. It is not formal proof, broad security
certification or an automatic update. It is included in published v0.8.0. Existing
installations are not automatically updated. The separately pinned
nine-file bundle passed isolated installation, source/installed hashes, exact lock, listing,
selected removal and sibling-preservation checks. See the
[invariant-audit first-use guide](../docs/invariant-audit-first-use.md) and
[distribution record](../docs/invariant-audit-distribution.json). These are filesystem
checks, not native activation or task-efficacy evidence.

## Performance-investigation — published in v0.8.0

The original [performance-investigation](../skills/performance-investigation/SKILL.md)
0.1.0 workflow investigates one measured symptom, producing seven-section
`investigation.md` with competing explanations, discriminating checks, known and
unresolved findings, and a prioritized permission-aware handoff. It is distinct from
benchmark-audit: it diagnoses a bottleneck rather than auditing whether a performance
claim is supported. Inspection-first; diagnostic execution requires bounded authority and does not authorize optimization or target edits.
Included in published v0.8.0; existing installations are not automatically updated. Its separately pinned eleven-file bundle passed isolated installation, hash, source-lock, listing, selected-removal and sibling-preservation checks. See the [first-use guide](../docs/performance-investigation-first-use.md) and [distribution record](../docs/performance-investigation-distribution.json). Filesystem qualification is not native activation or task-efficacy evidence.

## Dependency upgrade — source only

`dependency-upgrade` 0.1.0 helps decide whether to take an update. **Source only:** [The pinned workflow](../docs/dependency-upgrade-first-use.md) compares resolved versions, advisory ranges and consumer checks in `dependency-upgrade.md`. It is not in v0.8.0.

## Migration planning — source only

`migration-planning` 0.1.0 helps plan a breaking change. **Source only:** [The pinned workflow](../docs/migration-planning-first-use.md) maps mixed versions, rollout gates and rollback order in `migration-plan.md`. It is not in v0.8.0.

## Flaky test investigation — source only

`flaky-test-investigation` 0.1.0 compares intermittent failures and passing retries. **Source only:** [The pinned workflow](../docs/flaky-test-investigation-first-use.md) compares a failure with its retries and records what to capture next in `flaky-test.md`. It is not in v0.8.0.

## Selective installation

Start with the [harness-neutral quickstart](../docs/quickstart.md). Use documented
project skill directories or the host's established installer, not a new SkillPot
package manager. For Hermes,
see [installation and verification](../docs/project-skill-installation.md). The seven
packages expose their necessary reference and license files through explicit relative
links under `references/`, so a direct SKILL.md URL can fetch the complete runtime
instruction bundle. Root provenance/compatibility files remain source-review records.

No all-skills auto-install or hidden product dependency installation is performed.
Other Agent Skills consumers can use the directories, but format compatibility is
not a tested-host claim. Actual host and task results must be recorded separately.
The [native Hermes verification](../evaluations/modepot-project-skills/native-install-001/README.md)
records successful individual install/list/removal and complete reference/license
byte parity for every listed package, without bypassing scans. Model activation and
product execution are separate from those checks.
One [Refpot consumer task](../evaluations/modepot-project-skills/refpot-consumer-001/README.md)
also executed against its exact pinned source with a separately replayed
[portable example](../examples/modepot-project-skills/README.md). No other project's
runtime or the whole collection's usefulness is established by that result.
Later [Intpot/Dexpot/Summonpot consumer replays](../evaluations/modepot-project-skills/consumer-tasks-001/README.md)
add bounded installed-artifact checks and runnable examples while preserving original
worker failures and parent interventions. Native model loading remains unverified;
these are not baseline comparisons or broad compatibility results.

## Maintenance

The [current published-guide correction](../docs/published-upstream-refresh.md) selects
Dexpot v0.8.1 for instruction 0.3.0, included in published SkillPot v0.5.0.
The earlier v0.4.1 archive keeps instruction 0.2.0. Other imported guide pins are
unchanged; existing installations are not automatically updated.

The historical [public-guide refresh audit](../docs/public-guide-refresh.md) records four
changed consumer guides and three unchanged imported guides. The refreshed source
packages are included in published SkillPot v0.3.0; v0.2.0 retains its older
snapshots. Published v0.4.0 added the two original workflows; v0.4.1 distributed bounded
corrections to those workflows. v0.5.0 retains those corrections and adds seven workflows.
The stable quickstart selects v0.8.0. Each package distinguishes published upstream
features from newer-main-only instructions. Historical examples remain at their
original pins rather than becoming fresh execution evidence.

Review `modepot-sources.json` before updating a package. Fetch both the source and
license at the **same immutable upstream revision**. Compare API/command changes and
rights before replacing the pinned reference. Update the entry point only where the
new behavior requires it, record adaptations, update hashes and rerun catalogue,
Markdown and source checks. Native client trials are not required for source refreshes
or documented harness support; scope them separately if explicitly requested.
Follow the [release policy](../docs/release-policy.md). Never silently rewrite a user's
installed copy or imply that a pinned snapshot follows current main automatically.
