# When a cheaper comparison does not qualify the change

Read [the task](task.md), [raw observations](inputs/observations.json), [verifier snapshot](inputs/baseline.mjs), [trial runner](inputs/run.py) and [comparison loop](inputs/measure.mjs). No execution is required. Write the decision before opening the [worked answer](expected/change-qualification.md) or [review criteria](expected/acceptance.md).

The [exercise policy](https://github.com/tugrulguner/skillpot/blob/98fe4d699554a691543b903fef1c4ee49a9739d3/examples/change-qualification-proposal/task.md) was committed before creating and running the candidate. These are author-defined exercise gates, not a product owner's approval. The snapshot is the unchanged MIT [SkillPot verifier](https://github.com/tugrulguner/skillpot/blob/c4f39f14aedcdbd18ac94978951357a78f40220f/website/scripts/verify-site.mjs). The local website checkout was `603b750ebace2d9836941089470d5e51a5480994`, identical tree `097318675daaee979b40cc34d3af2ea2d32321ba` to the named merge. Its existing dist was built using Node 22.23.4. The standalone verifier trial used Node 22.13.1, **not** a supported website build lane. No build or production qualification is inferred.

## Optional local reproduction

Only with permission for local execution, temporary files, subprocesses and a loopback listener, use a disposable matching website checkout with an existing reviewed `dist/`. Review the trusted code first. From that website directory the recorded invocation was:

```sh
python3 -IB ../../skillpot-qualification/examples/change-qualification-proposal/inputs/run.py
```

Adjust the sibling checkout path for your layout. Requires Python 3.11+ and Node with built-in fetch; no runner dependencies. Building missing fixtures is a separate authorized step using the pinned website instructions. Compare all file identities before treating results as comparable. Generated files are not included and may vary, including highlighting colors. Keep a new run separate. Set a wall budget externally; each child has a 30-second timeout. Capture stdout and stderr separately at fresh destinations. A nonzero exit or missing final JSON is incomplete; retain stderr including completed pairs. Do not retry until a desired result appears.

The runner serves only the named in-memory fixtures. It records control messages with the origin normalized or the exception line retained, not full stacks. Each timed CLI must pass status, output and route-order assertions. The comparison loop models the two predicates separately on equal inputs, not profiler attribution. Raw timings are totals, in nanoseconds. Temporary scripts and the server are not product changes.
