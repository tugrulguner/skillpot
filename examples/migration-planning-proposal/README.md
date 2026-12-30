# A runtime change that breaks an unrelated command

Start with the [task](task.md) and [evidence notes](inputs/context.md).
The [worked plan](expected/migration-plan.md) and [acceptance cases](expected/acceptance.md)
are for subsequent review. See the [workflow proposal](../../docs/migration-planning-proposal.md).

The release change is real. The shop is an authored consumer, not a reported
production incident. CI checks frozen evidence with the standard library and
does not install either historical release.

## Optional isolated maintainer replay

Only with permission to fetch packages and execute the reviewed example, use a
fresh disposable working directory outside the checkout. Copy `inputs/` there,
enter the copy and run the following with uv and Python 3.11.12. The two environments
must be new. Inspect the PyPI wheel hashes and resolved distributions against the
recording before treating results as comparable. A fresh install can drift.

```sh
set -e
for v in 0.5.1 0.6.0; do
  uv venv --python 3.11.12 "../env-$v"
  uv pip install --python "../env-$v/bin/python" "intpot==$v" 'typer==0.33.0'
  for layout in legacy bridge; do
    "../env-$v/bin/python" -I -B check.py "$v" "$layout"
  done
done
```

Budget one round, five fresh subprocesses per cell, 20 seconds per subprocess.
Keep new rows separately. Compare version, layout, environment, runtime digest,
arguments, exit codes, exact stdout and marker lists. The driver emits observed rows,
not pass/fail grades. Wheel and tag comparisons were independent capture checks;
the driver does not perform them. Stop on identity drift or missing output. Remove
only the owned environments after preserving the results.
