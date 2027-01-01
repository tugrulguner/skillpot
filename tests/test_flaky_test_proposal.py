import hashlib
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
CASE = ROOT / 'examples/flaky-test-investigation-proposal'


class Proposal(unittest.TestCase):
    def test_current_and_proposed(self):
        roadmap = (ROOT / 'ROADMAP.md').read_text()
        self.assertEqual([s for s in roadmap.splitlines() if s.startswith('Latest published collection:')],
                         ['Latest published collection: [v0.9.0](https://github.com/tugrulguner/skillpot/releases/tag/v0.9.0),'])
        self.assertEqual(roadmap.count('- [x] Implement `flaky-test-investigation`'), 1)
        self.assertEqual(roadmap.count('- [x] Implement `dependency-upgrade`'), 1)
        self.assertEqual(roadmap.count('- [x] Implement `migration-planning`'), 1)

    def test_recorded_contrasts(self):
        folder = CASE / 'inputs'
        self.assertTrue((folder / 'controls.json').is_file())
        data = json.loads((folder / 'controls.json').read_text())
        for file, digest in data['sha256'].items():
            self.assertEqual(hashlib.sha256((ROOT / file).read_bytes()).hexdigest(), digest)
        self.assertEqual(set(data['sha256']), {'tests/test_verification_loop_example.py',
                         'examples/verification-loop/replay.py', str((folder / 'probe.py').relative_to(ROOT))})
        self.assertIn("KeyError: 'exit_code'", (folder / 'failure.txt').read_text())
        self.assertIn('line 393', (folder / 'failure.txt').read_text())
        self.assertEqual([r['case'] for r in data['runs']], ['normal', 'delay', 'missing', 'restored'])
        for run, label in zip(data['runs'], ['SETUP_OR_EXECUTION_ERROR', 'TIMEOUT', 'LAUNCH_ERROR', 'SETUP_OR_EXECUTION_ERROR']):
            self.assertEqual(run['first'], 'TIMEOUT')
            self.assertEqual(run['second'], label)
            if label == 'SETUP_OR_EXECUTION_ERROR':
                self.assertEqual(run['exit_code'], 7)
                self.assertEqual(run['outcome'], 'pass')
            else:
                self.assertNotIn('exit_code', run)
                self.assertEqual(run['outcome'], "KeyError: 'exit_code'")
                self.assertEqual(run['line'], 393)
        report = (CASE / 'expected/flaky-test.md').read_text()
        self.assertEqual([s for s in report.splitlines() if s.startswith('## ')],
                         ['## Signature', '## Attempts', '## Competing explanations', '## Decision and next check'])
        self.assertIn('Historical cause: unresolved', report)
