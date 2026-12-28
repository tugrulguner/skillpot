# Offline verifier decision

Read [the exercise policy](task.md) first. Then inspect the [baseline](inputs/baseline.mjs), [trial runner](inputs/run.py), [comparison loop](inputs/measure.mjs) and [observations](inputs/observations.json) as text only. Do not run the verifier, create a listener or fetch any target. Use the supplied records to write a decision; no reviewer answer is installed.

The exercise author fixed these rules before the experiment. They are not production policy. The checkout was `603b750ebace2d9836941089470d5e51a5480994`, identical tree `097318675daaee979b40cc34d3af2ea2d32321ba` to the merge named in the task. Website assets were built with Node 22.23.4. The standalone trial runtime is recorded separately. From the website directory the original command was `python3 -IB ../../skillpot-qualification/examples/change-qualification-proposal/inputs/run.py`.

The observations identify generated files but do not contain them. The runner generated both temporary scripts. Control messages retain normalized output or the exception line, not full streams. Each comparison sample times a batch; each CLI sample times one fresh child. The CLI uses the local server, not a public deployment. Treat the records as supplied, not independently rerun.
