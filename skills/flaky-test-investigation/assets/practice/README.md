# Offline practice: a missing subprocess result

Read the [task](task.md), [attempt notes](inputs/context.md), [failure](inputs/failure.txt), [recorded controls](inputs/controls.json), [probe source](inputs/probe.py), [test excerpt](test.txt) and [runner excerpt](runner.txt). All are inspection inputs. Do not run the probe: it references a full checkout, which is intentionally not required or included here.

`test.txt` reproduces tests/test_verification_loop_example.py lines 380–394 and `runner.txt` reproduces examples/verification-loop/replay.py lines 116–133. Count from those starting lines. The recording hashes identify whole source files, not excerpts. The probe itself is included verbatim. The first three attempts are historical; the four probe cases are later controls.
