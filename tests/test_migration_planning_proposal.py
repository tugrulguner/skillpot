import hashlib
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
CASE = ROOT / 'examples/migration-planning-proposal'
INPUT = CASE / 'inputs'
PINS = {
    '0.5.1': ('3f58bf0798a49e804c8c8fb13a1499ddfab48a9a',
              '2c12feef96718e0e223fa5fe1676af156057de8fdf0a264108ecb6cd110a5ae4'),
    '0.6.0': ('d20283736965274ab75824d5516ba1d2cd61db9a',
              '37909d2a4172fe435571d7e711a0264c363058c40f46836be305f6c164ad98d2'),
}


class MigrationPlanningProposal(unittest.TestCase):
    def test_provenance(self):
        raw = (INPUT / 'observations.json').read_bytes()
        self.assertEqual(hashlib.sha256(raw).hexdigest(), 'af24ac77251fe6c80f0d5e290b1166259a594e9c6fd4979d9a9b86985ce4bc54')
        packet = json.loads(raw)
        self.assertEqual(set(packet['inputs']), {'shop.py', 'check.py'})
        for name, digest in packet['inputs'].items():
            self.assertEqual(hashlib.sha256((INPUT / name).read_bytes()).hexdigest(), digest)
        for r in packet['rows']:
            self.assertEqual((r['commit'], r['wheel_sha256']), PINS[r['version']])
            self.assertEqual(r['matched_files'], 43)
            self.assertEqual(r['packages'].pop('intpot'), r['version'])
            self.assertEqual(r['packages'], packet['rows'][0]['packages'])

    def test_matrix(self):
        rows = json.loads((INPUT / 'observations.json').read_bytes())['rows']
        self.assertCountEqual([(r['version'], r['layout']) for r in rows],
                              [(v, mode) for v in PINS for mode in ('legacy', 'bridge')])
        ok = (0, '42\n', [])
        ready = (0, 'ready\n', [])
        missing = (2, '', ['No such command'])
        refusal = (1, '', ["ValueError: Tool 'total' has variadic parameter 'prices'"])
        for r in rows:
            calls = r['calls']
            self.assertIn("['total'](10, 20, 12)", calls[0]['args'][1])
            self.assertEqual([c['args'][1:] for c in calls[1:]],
                             [['status'], ['pair', '10', '32'], ['total', '10', '32'], ['pair', 'bad', '32']])
            if r['layout'] == 'bridge':
                expected = [ok, ready, ok, missing, (2, '', ['valid integer'])]
            elif r['version'] == '0.5.1':
                expected = [ok, ready, missing, (2, '', ['Got unexpected extra argument']), missing]
            else:
                expected = [refusal] * 5
            self.assertEqual([(c['exit'], c['stdout'], c['markers']) for c in calls], expected)

    def test_decision(self):
        self.assertTrue((CASE / 'expected/migration-plan.md').is_file())
        report = (CASE / 'expected/migration-plan.md').read_text()
        self.assertEqual([line for line in report.splitlines() if line.startswith('## ')],
                         ['## Decision and scope', '## Consumers and state', '## Compatibility matrix',
                          '## Rollout gates', '## Recovery and retirement'])
        self.assertIn('Hold', report)
        self.assertIn('0.5.1 + bridge', report)
        self.assertIn('0.6.0 + legacy', report)
        self.assertIn('docs/migration-planning-proposal.md', (ROOT / 'ROADMAP.md').read_text())
