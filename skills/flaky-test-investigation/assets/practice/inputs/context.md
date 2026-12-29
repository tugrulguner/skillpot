# Evidence notes

Local alignment run, not hosted CI. The full Python suite and website checks were
submitted together. No per-child overlap, CPU load, interpreter identity or second
call result was captured for the failure. The suite command was
`uv run --no-project --with-requirements requirements-ci.txt python -m unittest discover -s tests`.

- H1: full suite, see `failure.txt`.
- H2: later filtered run with `-k timeout_and_nonzero`, two tests passed.
- H3: subsequent standalone full suite, 352 tests passed.

H2 and H3 summarize terminal output. No change to the target test or runner was
reported between attempts. No per-attempt loaded file hashes were captured.
The v0.8.0 tag and alignment merge 892e745 contain identical test and runner files;
use those as reference source, not proof of what executed in H1.

The ordered controls in `controls.json` are a later local experiment with the
adjacent `probe.py`. They did not run alongside a deliberately generated workload.
Rows show the first and second runner classifications, second exit code when
available and test outcome. `pass` means the test method completed its assertions.
