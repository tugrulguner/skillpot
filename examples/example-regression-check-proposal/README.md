# A valid order summary and an invalid one

This is an executed, retrospective comparison of two published Dexpot versions, not an agent trial. For offline review provide only [the task](task.md), `inputs/` and a fresh approved report destination. The [worked answer](expected/example-regression.md) and [review cases](expected/acceptance.md) stay outside the inputs. See the [design proposal](../../docs/example-regression-check-proposal.md).

## Provenance

The [repeated query example](inputs/examples/repeated_query.py) and [MIT notice](inputs/LICENSE) are unchanged from [Dexpot 0.11.1](https://github.com/tugrulguner/dexpot/tree/339acdf54293692bc805af223fc0e67fc4344491) and [0.11.2](https://github.com/tugrulguner/dexpot/tree/3fc1b457044df4b464af80a247dd2e5fc87eeec1). The [order example](inputs/examples/order_summary.py) and [HTTP client](inputs/check.py) are authored for this proposal. The [filter guide](https://github.com/tugrulguner/dexpot/blob/3fc1b457044df4b464af80a247dd2e5fc87eeec1/examples/README.md#repeated-query-filters), [release fix](https://github.com/tugrulguner/dexpot/blob/3fc1b457044df4b464af80a247dd2e5fc87eeec1/CHANGELOG.md#0112---2026-12-21) and [response tests](https://github.com/tugrulguner/dexpot/blob/3fc1b457044df4b464af80a247dd2e5fc87eeec1/tests/test_response_preparation.py#L55) informed the contract. This is not a blind discovery.

## Checker revision

The [original receipts](history/a009b53/observations.json) belong to the [original checker](https://github.com/tugrulguner/skillpot/blob/a009b531f0b6fe21ca74ae5c1fc477abf11c2974/examples/example-regression-check-proposal/inputs/check.py). Offline review found that a repeated JSON key could hide an earlier value and malformed JSON could interrupt the run. These were simulated checker failures, not observed leaks in Dexpot. The current observations come from a fresh run on both installations with duplicate-key rejection and per-response diagnostics. The case results did not change.

## Optional authorized reproduction

Only on a trusted POSIX machine with explicit installation, execution and loopback permission. Start in `inputs/` with `ENV_ROOT` set to a new absolute directory path outside the checkout under an owned parent, CPython 3.14.7 available and uv installed. Inspect the scripts first. Keep the environments separate. This installs public wheels into fresh environments and starts short-lived local servers. No external API, credential or database is needed. Run each command separately, checking setup before continuing.

```sh
mkdir "$ENV_ROOT"
uv venv --python 3.14.7 "$ENV_ROOT/0.11.1"
uv venv --python 3.14.7 "$ENV_ROOT/0.11.2"
uv pip install --python "$ENV_ROOT/0.11.1/bin/python" --only-binary :all: dexpot==0.11.1 msgspec==0.20.0
uv pip install --python "$ENV_ROOT/0.11.2/bin/python" --only-binary :all: dexpot==0.11.2 msgspec==0.20.0
"$ENV_ROOT/0.11.1/bin/python" -IB check.py 0.11.1
"$ENV_ROOT/0.11.2/bin/python" -IB check.py 0.11.2
"$ENV_ROOT/0.11.2/bin/python" -IB check.py 0.11.1
```

The last command deliberately supplies the wrong identity. Exit 0 means all listed assertions passed; 1 means inspect the completed case rows; 2 with the identity diagnostic means setup was refused. Other incomplete runs require diagnosis. Deliberate invalid responses can produce server tracebacks on stderr. Capture streams separately in fresh external files. Never infer which assertion failed from the exit alone.

[Observations](inputs/observations.json) preserve parsed stdout, command arguments with environment prefixes replaced by version tokens, relative working directory, exits and original stream digests. Server stderr is withheld because it contains local paths; the path-free identity diagnostic is included. Package entries are relative to the environment. After execution the Dexpot package trees excluding bytecode caches matched the contents under `dexpot/` in the respective PyPI wheels. The initial metadata fetch failed certificate validation; the comparison used the system trust store on retry and checked each downloaded wheel against the PyPI SHA-256. These are post-run checks, not continuous monitoring or proof of wheel build provenance. The public packet does not contain raw logs or wheels.
