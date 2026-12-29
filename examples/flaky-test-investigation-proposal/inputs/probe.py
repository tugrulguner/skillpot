"""Run four local controls against the real test. Never run as a CI timing gate."""
import hashlib
import importlib.util
import json
from pathlib import Path
import platform
import subprocess
import traceback
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[3]
TEST = ROOT / 'tests/test_verification_loop_example.py'
RUNNER = ROOT / 'examples/verification-loop/replay.py'
NAME = 'test_timeout_and_nonzero_execution_remain_distinct'


def trial(tests, case):
    runner = tests.load_replay()
    original = runner.invoke
    launch = subprocess.run
    calls = []

    def instrument(argv, **kwargs):
        if Path(argv[1]).name == 'broken.py':
            if case == 'delay':
                argv = [argv[0], '-c', 'import time; time.sleep(1); raise SystemExit(7)']
            elif case == 'missing':
                argv = [argv[1] + '.absent', argv[1]]
        return launch(argv, **kwargs)

    def observe(path, value):
        assert runner.TIMEOUT_SECONDS == 0.1
        result = original(path, value)
        calls.append((path.name, result))
        return result

    row = {'case': case, 'outcome': 'pass'}
    with patch.object(tests, 'load_replay', return_value=runner), patch.object(runner, 'invoke', observe), \
            patch.object(subprocess, 'run', instrument):
        try:
            getattr(tests.VerificationLoopExampleTests(NAME), NAME)()
        except KeyError as exc:
            frame = traceback.extract_tb(exc.__traceback__)[-1]
            assert Path(frame.filename) == TEST and frame.name == NAME
            row.update(outcome=f'KeyError: {exc}', line=frame.lineno)
    assert [name for name, _ in calls] == ['slow.py', 'broken.py']
    second = calls[1][1]
    row.update(first=calls[0][1]['classification'], second=second['classification'])
    if 'exit_code' in second:
        row['exit_code'] = second['exit_code']
    return row


if __name__ == '__main__':
    spec = importlib.util.spec_from_file_location('subject', TEST)
    tests = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(tests)
    hashes = {p.relative_to(ROOT).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
              for p in [TEST, RUNNER, Path(__file__).resolve()]}
    print(json.dumps({'python': platform.python_version(), 'platform': platform.system(), 'sha256': hashes,
                      'runs': [trial(tests, case) for case in ('normal', 'delay', 'missing', 'restored')]}, indent=2))
