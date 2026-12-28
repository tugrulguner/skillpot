# Challenge the decision

- Can another reviewer tell which criteria existed before the patch? If the threshold came from the winning run, ask for a new agreed experiment.
- Did the negative control exercise the relevant assertion or just crash the harness? Could both versions produce the same wrong answer? Use an independent expected outcome.
- Check sample IDs before pairing. A missing run, reordered label or duplicate attempt must not silently shift the remaining pairs. Preserve failures and apply the agreed missing-data policy.
- For a lower-is-better time ratio, divide candidate by positive baseline within each pair. A strict win is below one. A tie is not a strict win. Do not substitute a ratio of totals for a median of ratios. Compare unrounded values. For throughput, explicitly state which direction wins.
- Inspect order effects, workload strata, cold starts and worst losses. Separate an observed threshold miss from evidence of a universal slowdown. Never infer which component caused a change by subtracting unrelated timings.
- Ask who pays elsewhere: an index may speed searches but increase ingestion time, disk use and rollback cost. Test any agreed caps independently. Mark missing resource evidence rather than claiming no change.
- Before submission, match the reviewed identities and current integration tree. Separate a qualified artifact from permission to publish and from successful delivery.
