# Release-verification proposal: historical SkillPot default drift

This retrospective packet was authored after the correction. It is not a live replay,
agent evaluation, or record of what an earlier web request returned. The task input
is [task.md](task.md) and [observations.json](sources/observations.json) only. The
[worked report](expected/release-verification.md) and [acceptance cases](expected/acceptance.json)
are kept outside task inputs. The supplied records alone are sufficient; no network or
repository history is needed for the task.

## Provenance and limits

- `release_api` is a bounded projection of the [GitHub release endpoint](https://api.github.com/repos/tugrulguner/skillpot/releases/tags/v0.6.0).
  `tag_refs` is the matching `git ls-remote` public tag response; the entrypoint
  names come from the resolved commit tree. This is retrospective public readback,
  not a contemporaneous pre-alignment release API response or archive-download receipt.
- `discovery_source` retains literal Git-blob lines and line numbers for the README
  quick-start and website homepage example before and after
  [the alignment change](https://github.com/tugrulguner/skillpot/pull/86).
  It does not contain rendered historical captures.
- `preparation_receipt` projects the repository's published
  [preparation record](https://github.com/tugrulguner/skillpot/blob/98475fb636a31c562adc2ef4071cdaf8df61ec35/docs/releases/v0.6.0-distribution.json).
  The scoped `skills/` diff was empty between the recorded source and tag. The receipt
  is not an independent replay and its successful preparation commands did not
  select the v0.6.0 public tag. No exact-route receipts are supplied for the two
  commands audited here; this does not assert that nobody ever ran them.

The offline fixture tests guard these committed example records and report bindings.
They do not authenticate an arbitrary provider, grade a new report, or verify current production.
