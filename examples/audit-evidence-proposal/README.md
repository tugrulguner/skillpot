# Audit-evidence proposal: SkillPot v0.6.0 evidence index

This is retrospective authoring, not a live evaluation. The only inputs are [task.md](task.md), [assertions.json](assertions.json), and [sources/records.json](sources/records.json). [Expected index](expected/evidence-index.md) and [acceptance conditions](expected/acceptance.json) are authoring material, not inputs.

## Capture and limits

- **S1:** bounded release metadata and literal remote tag ref names/values retrieved retrospectively. The plain annotated tag ref is not its peeled commit. `publishedAt` is provider metadata; the readback date is separate.
- **S2:** bounded projection of the linked immutable preparation record; digest is for the full original, not this JSON projection. No execution or public-tag proof is inferred from it.
- **S3:** exact public installer arguments, normal exit and reported selection recovered from the retained completion record. The retained project lock and selected files were reopened for this packet and their hashes matched against the corresponding preparation map and tagged Git blobs. The notification time is not command completion time; local paths and unrelated stdout are omitted. This is a derived projection, not a second independent installation or full raw journal.
- **S4:** one retained cache-busted rendered browser read, with the actionable command, retrieval URL/time and no deployed-revision claim. Workspace metadata omitted. It is not evidence of a `claim-check` installation.
- **S5:** exact source line at an immutable checkpoint, with full source blob identity and file digest. It is not a capture of that earlier deployed page.

The tests check the frozen packet/authoring bindings offline; no network or private history is needed to use the exported packet. No new install, deployment or agent evaluation formed part of authoring.
