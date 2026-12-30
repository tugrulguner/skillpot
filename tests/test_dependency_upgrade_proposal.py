import hashlib
import json
import re
import unittest
from pathlib import Path

CASE = Path(__file__).resolve().parents[1] / 'examples/dependency-upgrade-proposal'
INPUT = CASE / 'inputs'


def affected(lock, advisories):
    # Only the simple stable numeric intervals in this frozen case, not general npm semver.
    def version(s):
        if not re.fullmatch(r'[0-9]+\.[0-9]+\.[0-9]+', s):
            raise ValueError(s)
        return tuple(map(int, s.split('.')))

    hits = set()
    for row in advisories:
        copies = [v for path, v in lock.items() if path.split('node_modules/')[-1] == row['package']]
        if not copies:
            raise ValueError('missing evidence')
        for copy in copies:
            v = version(copy['version'])
            checks = []
            for part in row['range'].split(', '):
                op, bound = part.split()
                b = version(bound)
                checks.append({'<': v < b, '<=': v <= b, '>=': v >= b}[op])
            if all(checks):
                hits.add(row['id'])
    return hits


class DependencyUpgradeCase(unittest.TestCase):
    def test_original_inputs(self):
        self.assertTrue((INPUT / 'case.json').is_file())
        self.assertEqual({p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in INPUT.iterdir()},
                         DIGESTS)
        data = json.loads((INPUT / 'case.json').read_text())
        self.assertEqual(len(data['alerts']), 11)
        self.assertEqual([len(data[k]['findings']) for k in ['base', 'attempt']], [11, 7])
        self.assertEqual(data['candidate']['overrides'],
                         {'svgo@4.1.0': {'css-select': '7.0.0', 'css-what': '8.1.0'}})
        log = (INPUT / 'deploy.txt').read_text()
        self.assertIn('ok 14 - SVG style inlining', log)
        self.assertIn('29 passed', log)
        self.assertIn('found 0 vulnerabilities', log)

    def test_ranges_and_nested_control(self):
        data = json.loads((INPUT / 'case.json').read_text())
        rows = data['alerts']
        self.assertEqual(len({r['id'] for r in rows}), 9)
        for name, count in [('base', 9), ('attempt', 5), ('candidate', 0)]:
            self.assertEqual(len(affected(data[name]['nodes'], rows)), count)
        nodes = data['candidate']['nodes'].copy()
        path = 'node_modules/example/node_modules/vite'
        for v, matches in [('8.3.0', True), ('8.3.6', True), ('8.3.7', False)]:
            nodes[path] = {'version': v}
            self.assertEqual(affected(nodes, rows), {'GHSA-p4f5-76q4-ffq7'} if matches else set())
        del nodes[path]
        self.assertFalse(affected(nodes, rows))
        del nodes['node_modules/vite']
        with self.assertRaisesRegex(ValueError, 'missing evidence'):
            affected(nodes, rows)

    def test_review_contract(self):
        report = (CASE / 'expected/dependency-upgrade.md').read_text()
        self.assertEqual([line for line in report.splitlines() if line.startswith('## ')],
                         ['## Decision and scope', '## Resolution and advisory coverage',
                          '## Consumer checks', '## Rollback and handoff'])
        for key in ('Defer', 'Proceed', '8.1.0', '7.0.0', 'svgo@4.1.0', 'not established'):
            self.assertIn(key, report)


DIGESTS = {
    'case.json': 'a9101bd3384f291fadbbdb74e286e9aca1dfca9b803bf2ce619f61a2a07449ec',
    'deploy.txt': '26f74ec33e1f7cd7cfb7a7b8875f3217612ffc5edb0ab34f253c7c29ef0818d9',
    'sources.md': 'be64b3bf5abc5953fedc1689d9bb3391d1f112814b26d0fbf1337d544faffb6c',
    'svg-selectors.test.mjs': '0dc2f7795831ece84d9c8b7f8584ac48424547dd96ad6a6669c045b57ecffbee',
}
