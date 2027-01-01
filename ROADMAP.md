# SkillPot roadmap

SkillPot is a harness-neutral library of practical, selectively installable agent
skills. Start with the [catalogue](catalog/README.md) and [quickstart](docs/quickstart.md).
Its reach is not limited to ModePot projects.

Checked items describe implemented source, not an unpublished tag or a claim that
skills improve every model. Implementation, merge approval and release publication
remain separate steps.

## 1. Foundation and public collection — implemented

- [x] Publish project direction, contribution guidance and canonical family artwork.
- [x] Define the portable [Agent Skills contract](docs/skill-contract.md).
- [x] Audit public sources and redistribution rights in the bounded
      [seven-repository inventory](catalog/source-inventory.json).
- [x] Package seven public project skills: five consumer workflows and two
      Summonpot-specific contributor workflows, with immutable pins and full notices.
- [x] Keep upstream product guidance canonical; preserve source snapshots, hashes,
      adaptations and per-package compatibility/provenance records.
- [x] Provide the original experimental repository-readiness skill and report template.
- [x] Publish runnable [consumer examples](examples/modepot-project-skills/README.md)
      and retain bounded results, failures and assisted replays separately.
- [x] Validate catalogue identity, metadata, source/license hashes, local Markdown
      destinations and source regressions through offline checks and CI.

No skill was fabricated for Utilitypot, Lifepot or Strpot at their inspected revisions.
Private skill stores are not an input to this collection.

## 2. Harness integration — documented and implemented

- [x] Document complete-directory installation, explicit invocation and relevance-based
      selection according to official Claude Code, Cursor and Codex docs.
- [x] Document the existing selective Hermes URL installer as one host option.
- [x] Keep required references and license notices with each selected skill.
- [x] Explain project scope, refusal to overwrite an existing destination, updates,
      removal and the distinction between instructions and product dependencies.
- [x] Keep historical installation/task observations separate from setup instructions.

**Integration gate:** follow the host's published format/discovery contract and
validate package metadata/resources offline. A live model session, local account login,
activation benchmark or repeated harness trial is not required to document/support
that integration. Do not infer universal runtime behavior from format support either.

Do not build a custom installer, runtime, registry or mandatory plugin merely to copy
standard skill directories. Add other host instructions when their official contract
is known; proprietary client availability is not a collection-wide gate.

## 3. First versioned collection — published

The first collection release is [v0.1.0](https://github.com/tugrulguner/skillpot/releases/tag/v0.1.0),
at commit `86ce1b3c7afedc6144b53777ce462ec46f3df36f`. It is not a product-package
version or certification of agent performance. See the [release policy](docs/release-policy.md).

- [x] Define collection versioning and immutable source-pin/freshness rules.
- [x] Define offline preparation checks, release contents and publication readback.
- [x] Review and merge the release-policy change.
- [x] Pin the approved main commit and rerun source checks at that commit.
- [x] Publish `v0.1.0` at the approved commit with scoped contents and limitations.
- [x] Verify tag, release, source links and public archive against that commit;
      existing CI covers main pushes, not tag/release events.

These checkboxes do not authorize merging a future change or publishing from an
unreviewed branch. A collection release distributes instructions; it neither installs
all skills nor changes existing user copies.

Latest published collection: [v0.9.0](https://github.com/tugrulguner/skillpot/releases/tag/v0.9.0),
at commit `a2bc648f47549344922279e508210ad3b3119e67`. The [publication record](docs/releases/v0.9.0.md)
covers 27 skills, including flaky test investigation, dependency upgrades and
migration planning. Use the [current quickstart](docs/quickstart.md); the tagged
archive retains earlier setup commands.

## 3a. Published v0.4.0 collection

The [v0.4.0 publication record](docs/releases/v0.4.0.md) records ten skills, adding
`decision-brief` and `document-actions` to the eight in v0.3.0. It preserves reviewed
upstream pins and existing maturity/evidence boundaries. The v0.4.0 tag is unchanged;
setup later moved to v0.5.0. Family discovery deploys independently.

## 3b. Published v0.5.0 collection

The [v0.5.0 publication record](docs/releases/v0.5.0.md) covers seventeen skills,
including corrections to decision-brief and document-actions. The v0.5.0 tag remains
unchanged. Family discovery deploys independently.

## 4. Maintain and expand the library

- [x] Add `document-actions`, released in v0.4.0 and corrected in v0.5.0, for source-stated actions and focused questions,
      with assigned/required/proposed/historical classifications, verbatim deadlines,
      explicit conflicts, an authored offline example and pinned first-use instructions.
      Included in v0.4.0; source checks are not observed agent extraction results.

- [x] Implement [decision-brief](skills/decision-brief/SKILL.md) in current source,
      with a bounded evidence procedure, parent-authored worked example and offline
      artifact checks. [Three bounded task observations](evaluations/decision-brief/offline-tasks-001/README.md)
      record conditional recommendation, missing-evidence deferral and collision refusal.
      The skill was introduced in v0.4.0 and corrected in v0.5.0; these
      observations do not establish broad model performance or automatic discovery.

- [ ] Apply the source-refresh process when upstream commands, APIs, notices or host
      specifications change; review diffs rather than silently tracking moving main.
  - [x] Prepare the [Dexpot v0.8.1 guide correction](docs/published-upstream-refresh.md)
        in current source, with released-source parity, version/pin/notice consistency
        and explicit separation from published SkillPot v0.5.0. No new collection
        release or runtime qualification is implied.
- [x] Review the [claim-check proposal](docs/claim-check-proposal.md) and its authored
      draft/source/review packet; design accepted in [#46](https://github.com/tugrulguner/skillpot/issues/46).
- [x] Implement the original [claim-check bundle](skills/claim-check/SKILL.md) (published in v0.5.0). Source checks and authored examples
      do not establish task efficacy.
- [x] Implement original `change-impact`: evidence-linked `impact.md` and
      `verification.md`, read-only default, an authored change packet, selective
      automated installation and bounded source/distribution checks. No runtime
      reachability, full-compatibility or task-efficacy claim.
- [x] Implement original `bug-repro`: a minimized runnable reproducer, regression
      test and evidence-backed guide, with explicit execution permissions, isolated
      case artifacts and honest failed/blocked outcomes.
- [x] Implement original `incident-triage`: bounded evidence-linked `incident.md`
      and `timeline.md`, observed impact and supporting/contradicting hypotheses,
      inspection-only default, a source-derived historical CI example and selective
      installation. No automatic diagnostics, remediation or task-efficacy claim.
- [x] Implement original `verification-loop`: map a specific code change to user-visible
      acceptance criteria and exact-head, evidence-producing checks; provide a practical
      report/checklist, bounded generated-input example and optional reusable recipe/rule
      resources. Execution uses existing scoped authorization; otherwise it plans only.
      Repairs, recipe/project writes and rule adoption require their own permission. No
      release audit or task-efficacy claim; see [first use](docs/verification-loop-first-use.md).

### Pending skill backlog

This consolidates the earlier engineering/audit candidates with the later additions;
new suggestions do not replace or automatically outrank existing candidates.
`incident-triage`, originally a first-wave candidate, is implemented above.
`benchmark-audit` was the other first-wave candidate. Its proposal/design is accepted
in [#56](https://github.com/tugrulguner/skillpot/issues/56); publication does not establish task efficacy or qualify benchmark results. Work one
bounded skill at a time; further ordering depends on evidence readiness and explicit scope.
Names and output filenames for remaining backlog items remain provisional until reviewed.
These entries do not claim completed evaluations or authorize implementation.

- [x] Implement `benchmark-audit` (published in v0.5.0): review whether a performance claim is supported
      by raw trials, matched workloads/contracts, source and environment identities,
      complete comparison cells, errors and retained losses. Produce
      `benchmark-audit.md` with claim-level verdicts and evidence gaps;
      review existing evidence by default, without implicitly rerunning benchmarks.
      The [accepted proposal and worked packet](docs/benchmark-audit-proposal.md)
      specify verdicts, provenance, comparison limits and acceptance cases. These checks are not
      evidence of task efficacy.
- [x] Implement original `experiment-design` as a portable, inspection-first bundle
      producing the exact eight-section `experiment.md` plan, with permission and fresh
      destination guards, controls/units/repetition reasoning, full-schedule and budget
      consistency, frozen decision rules, input-only practice, and report/checklist
      resources. The accepted retrospective example remains unchanged and its expected
      report/oracle are excluded from installation. Offline tests check bundle and
      fixture integrity, not experiment execution, causal validity or task efficacy.
      See [first use](docs/experiment-design-first-use.md).
- [x] Implement `invariant-audit` 0.1.0 (published in v0.6.0): inspect a named technical guarantee
      against bounded source/observations; produce `invariant-audit.md` with seven report
      sections, independent expected outcomes, counterexamples and a permission-aware
      handoff. The [accepted proposal](docs/invariant-audit-proposal.md) remains unchanged.
      First use selects v0.9.0; at the recorded qualification pin, the complete nine-file
      bundle passed isolated installer/hash/lock/list/removal/sibling checks. No formal
      proof, target execution, task-efficacy or native-runtime claim. See [first use](docs/invariant-audit-first-use.md).
- [x] Implement `performance-investigation` 0.1.0 (published in v0.6.0): use a measured symptom, comparable
      baseline and permitted traces to produce `investigation.md`, separating
      observations, eliminated hypotheses, supported mechanisms and remaining
      qualification. Diagnosis does not silently authorize optimization or system changes.
      The [proposal and worked packet](docs/performance-investigation-proposal.md) define
      the diagnostic procedure, seven-section report and bounded integrity checks. The
      [first-use guide](docs/performance-investigation-first-use.md) selects v0.9.0; the eleven-file bundle
      passed isolated install/hash/lock/list/removal and sibling-preservation checks at
      its recorded qualification pin.
- [x] Implement `release-verification` 0.1.0 (published in v0.7.0): produce `release-verification.md` binding
      applicable source/build/install/consumer/CI/publication/deployment gates to
      exact candidate identities and explicit gaps. Verify the package's actual
      delivery boundary without granting merge, publication or deployment authority.
      See the [design proposal and worked packet](docs/release-verification-proposal.md)
      and [pinned first use](docs/release-verification-first-use.md).
- [x] Implement `audit-evidence` 0.1.0 (published in v0.7.0): assemble `evidence-index.md` mapping named
      assertions to scoped, source-linked records with provenance, freshness,
      contradictions, exceptions and declared redactions. Preserve original/assisted
      distinctions; indexing evidence does not establish the underlying claim.
      See the [design proposal and worked index](docs/audit-evidence-proposal.md) and
      [pinned first use](docs/audit-evidence-first-use.md).
- [x] Implement `architecture-planning` 0.1.0 (published in v0.8.0): turn project goals, current code, public
      contracts and constraints into an evidence-linked architecture plan covering
      component responsibilities, data flow, dependencies, alternatives/trade-offs,
      risks and incremental implementation/verification steps. Keep assumptions and
      open decisions explicit; planning does not authorize implementation.
      See the [design proposal and worked plan](docs/architecture-planning-proposal.md) and
      [pinned first use](docs/architecture-planning-first-use.md). Isolated installation
      passed; no agent task evaluation is claimed.
- [x] Implement `example-regression-check` 0.1.0 (published in v0.8.0): reuse and create runnable examples under
      `examples/` covering the package's functionalities and real use cases. Maintain
      a feature/use-case-to-example coverage map with expected outcomes and assertions;
      compare baseline and candidate versions, including failure and boundary cases.
      Record actual commands, package/runtime versions and results, distinguish setup
      failures from regressions, and name coverage gaps. Execution, dependency changes
      and external-service access require explicit scope; example presence alone does
      not establish coverage or a passing regression check. See the
      [design proposal and executed Dexpot comparison](docs/example-regression-check-proposal.md)
      and [pinned first use](docs/example-regression-check-first-use.md). Isolated
      installation and example replay passed; no agent task evaluation is claimed.
- [x] Implement `change-qualification` 0.1.0 (published in v0.8.0): agree on scope, baseline, and ship/no-ship
      criteria before implementation. For authorized work, compare exact baseline
      and candidate builds with independent correctness checks, relevant failure
      cases, controlled experiments, and repeated paired benchmarks. Measure the
      full workflow as well as the targeted operation; retain raw results, losing
      cases, and costs shifted elsewhere. Produce `change-qualification.md` with
      the decision, decisive evidence, and limits. Open and verify a pull request
      only for a qualified change and when authorized; otherwise report an
      evidence-backed no-ship decision or an explicit blocker, not a placeholder
      pull request. Merge and release require separate approval. See the
      [design proposal and executed verifier trial](docs/change-qualification-proposal.md)
      and [pinned first use](docs/change-qualification-first-use.md). Installation and
      recorded decision arithmetic verified; no agent task evaluation claimed.
### Published v0.9.0 workflows

These three workflows first shipped in v0.9.0.

- [x] Implement `flaky-test-investigation` 0.1.0 (published in v0.9.0): compare failures and passes at the same
      assertion, distinguish test, environment and product explanations, and record
      the smallest discriminating check in `flaky-test.md`. A retry cannot erase
      a failure. See the [design and worked case](docs/flaky-test-investigation-proposal.md).
- [x] Implement `dependency-upgrade` 0.1.0 (published in v0.9.0): compare current and proposed dependency graphs,
      advisory ranges and affected consumer paths. Record compatibility checks, unresolved
      risks and rollback in `dependency-upgrade.md`. No installs, network lookups or
      lockfile changes by default; a clean audit alone does not prove compatibility.
      See the [accepted design and website case](docs/dependency-upgrade-proposal.md).
- [x] Implement `migration-planning` 0.1.0 (published in v0.9.0): map breaking changes to affected callers, data and
      owners in `migration-plan.md`. Define rollout order, mixed-version checks, stop
      conditions and recovery before irreversible steps. Planning does not authorize
      migration, deployment or data changes. See the [accepted design and Intpot compatibility matrix](docs/migration-planning-proposal.md).

### Proposed v0.10.0 workflows

These are candidates, not a release commitment. Review one design and its
worked evidence before separately deciding whether to implement it.

- [ ] `ci-failure-investigation` — use workflow definitions, job attempts and
      logs to identify which checks actually ran and what blocked the rest.
      Produce `ci-failure.md` with evidence and the smallest useful next check.
      See the [proposal](docs/ci-failure-investigation-proposal.md). No implicit reruns.
- [ ] `compatibility-audit` — compare versioned API and configuration contracts
      with existing caller examples and supported environments. Map breaks and
      untested combinations in `compatibility.md` before planning a migration.
      Do not execute consumers or change dependencies without approval.
- [ ] `rollback-planning` — work from a deployment inventory, recovery objectives
      and restore evidence to define triggers, owners, reversal steps and checks
      in `rollback-plan.md`. Flag irreversible writes and stop where recovery is
      unproved. Planning does not authorize restoration or traffic changes.

### Conditional extension

- [ ] Evaluate `control-evidence-map` as a later, conditional extension: first select
      an exact framework/customer checklist, version, applicability scope, owners and
      assessment period, and review authoritative requirements. Produce `control-map.md`
      and `gaps.md` distinguishing documented policy, implemented controls and evidence
      of operation. Retain unsupported/not-assessed items; engineering checks do not
      establish organizational compliance, certification, attestation or legal conclusions.

### Library maintenance and delivery

- [ ] Add useful skills with concrete inputs, outputs, permissions, public source
      rights and a named maintenance owner.
- [ ] Improve task examples and failure guidance when users report actual gaps.
- [ ] Consider native plugin/marketplace packaging only for a requested distribution
      channel that requires it; preserve plain-directory use.
- [x] Implement product-owned website source with canonical generated guides,
      family presentation and build/browser checks.
- [x] Deploy the approved website, verify custom HTTPS routing/assets, and point
      the GitHub homepage at the verified site.
- [x] Merge and deploy the separate umbrella discovery correction; verify its
      public collection status and links independently of the product website
      ([ModePot #58](https://github.com/tugrulguner/modepot/pull/58),
      [live directory entry](https://modepot.io/#skillpot)).

Potential later tasks include sourced interactive explanations and further general
engineering workflows. They are opportunities,
not committed features or permission to copy private procedures.

## Optional research — not installation or release gates

Repeated paired trials, held-out tasks, non-trigger behavior, model/harness comparisons,
setup-cost measurements and incumbent comparisons can support specific improvement
claims. Run them only as an explicitly scoped evaluation, not as incidental work for
a format integration or documentation release. Preserve failures and interventions;
never invent results or attribute parent-assisted replays to an unassisted agent.

Existing readiness studies and historical demo proposals remain records, not the
mandatory next product milestone. No video, recording system or evaluation framework
is required to ship this collection.

## Non-goals and contribution boundary

- No new agent runtime, skill format, marketplace or custom package manager.
- No hidden dependency installation, paid service use, permission bypass or publication.
- No bulk private exports, unlicensed packs or catalogue-size targets.
- No guaranteed safety, task improvement or universal runtime claims.

Use [CONTRIBUTING.md](CONTRIBUTING.md) for proposed tasks and verification commands.
Keep implementation scoped; publishing, merging and modifying user installations
remain explicit maintainer/user decisions.
