"""Offline checks of the historical packet, not an evaluation of an agent."""

import hashlib
import json
from pathlib import Path
import unittest


CASE = Path(__file__).resolve().parents[1] / 'examples/ci-failure-investigation-proposal'
INPUT = CASE / 'inputs'


class InvestigationPacket(unittest.TestCase):
    def test_retained_inputs(self):
        pins = {
            'runs.json': '652dd69470ead176248004c1a76f30945884e39899c5ee8b6fa51dadf3f56eeb',
            'workflows.md': '4f99d04c9d04d90ad966e96d7bc9b5df9d16f9037b0aab957d14288f4e16abd1',
        }
        self.assertEqual(set(pins), {p.name for p in INPUT.iterdir()})
        for name, digest in pins.items():
            self.assertEqual(hashlib.sha256((INPUT / name).read_bytes()).hexdigest(), digest)

    def test_attempt_bindings(self):
        old, later, deploy = json.loads((INPUT / 'runs.json').read_text(encoding='utf-8'))
        self.assertNotEqual(old['head_sha'], later['head_sha'])
        self.assertEqual(later['head_sha'], deploy['head_sha'])
        report = (CASE / 'expected/ci-failure.md').read_text(encoding='utf-8')
        rows = []
        for run in (old, later):
            for attempt in run['attempts']:
                jobs = {job['name']: job for job in attempt['jobs']}
                self.assertEqual(len(jobs), 6)
                for minor in range(11, 15):
                    self.assertEqual(jobs[f'checks (py3.{minor})']['conclusion'], 'success')
                browser, gate = jobs['browser / website'], jobs['verify']
                steps = dict(browser['steps'])
                self.assertEqual(steps['Run npm run build'], 'success')
                if run is old:
                    self.assertIn('Temporary failure resolving', browser['log_fragments'][1])
                    self.assertEqual(browser['steps'][1][1], 'failure')
                    self.assertEqual(steps['Run npm run test:browser'], 'skipped')
                    status, label, test = 'failure', 'failed', 'skipped'
                else:
                    self.assertEqual(steps['Run npm run test:browser'], 'success')
                    status, label, test = 'success', 'passed', 'passed'
                self.assertEqual(browser['conclusion'], status)
                self.assertEqual(gate['conclusion'], status)
                rows.append(f"| {run['id']} / {attempt['attempt']} | {run['head_sha'][:7]} | "
                            f"{browser['id']} {label} | {test} | {gate['id']} {label} |")
        self.assertEqual([line for line in report.splitlines() if line.startswith('| 4')], rows)
        job, = deploy['attempts'][0]['jobs']
        self.assertIn(f"{deploy['id']} / 1 at {deploy['head_sha'][:7]}: job {job['id']} failed.", report)
        self.assertEqual(job['conclusion'], 'failure')
        self.assertEqual(dict(job['steps'])['Deploy the verified static artifact'], 'skipped')
        self.assertIn('confirming the ssl', job['log_fragments'][0])
