# Evidence boundaries

Historical SkillPot website update, December 2026. `case.json` is a projection,
not a complete lock or an installed dependency inventory. The base is `2c430e1fcc0448abba863c7eab5e8b3c9737a42a`;
the candidate is `80ddf5097020553e53a5cc29d6c1150cc60fb52e`. The latter is the merge of #108. SHA-256 values identify
raw website/package-lock.json and, when available, website/package.json bytes.
The unmerged attempt uses the retained intermediate lock only. Its commit and
manifest are unavailable. Do not infer override policy from absence of a field.

Direct requirements come from each lock's root. For each of the twelve selected
package names the projection retains all lock paths, resolved versions and ordinary
dependency requests to other selected names. Other packages, optional and peer edges,
registry details and platform-specific installation results are outside the projection.
`overrides` comes from the repository manifests. `alerts` retains the public advisory
IDs, package names, affected intervals and manifest locations from the pre-update
GitHub snapshot. Each row is one alert, not necessarily one unique advisory. These
are the intervals recorded for this project, not all branches of each advisory.
Versions in scope are stable numeric triples. Comma-separated bounds must all hold.

`findings` lists npm audit vulnerability keys from the retained baseline and first
attempt reports, associated by run history rather than embedded lock digests. The
candidate audit result comes from npm ci in the deployment log, not those two reports.
No hosted post-merge alert list is supplied. No exploitation or runtime reachability
was tested. The archived [deployment run](https://github.com/tugrulguner/skillpot/actions/runs/52419876547)
was successful at the candidate commit. `deploy.txt` preserves selected lines in order
from its GitHub CLI log. The two build summaries concern unit and generated-output
tests respectively. The SVG test is an unchanged copy from website/tests/unit at
that candidate. All inputs are for inspection; no installation is required.
