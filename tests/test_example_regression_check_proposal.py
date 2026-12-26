"""Offline integrity of the recorded case, without installing or serving Dexpot."""
import ast
import hashlib
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1] / 'examples/example-regression-check-proposal'
INPUT = ROOT / 'inputs'
HEADINGS = ['Scope and identities', 'Coverage map', 'Execution record',
            'Paired findings', 'Coverage gaps', 'Next checks']


def digest(data):
    return hashlib.sha256(data).hexdigest()


def table(text, columns):
    rows = [line.split('|')[1:-1] for line in text.splitlines() if line.startswith('|')]
    if not all(len(row) == columns for row in rows):
        raise ValueError('ragged table')
    return [[v.strip() for v in row] for row in rows[2:]]


class ExampleRegressionProposal(unittest.TestCase):
    def test_original_receipts_are_not_relabelled_as_the_strict_replay(self):
        original = (ROOT / 'history/a009b53/observations.json').read_bytes()
        self.assertEqual(digest(original), '05ee72d9a6fa1399906887256315e20505c9d161016d27fc65597e115d462614')
        old = json.loads(original)
        new = json.loads((INPUT / 'observations.json').read_bytes())
        for side in ('baseline', 'candidate'):
            previous = old[side]['stdout']
            self.assertEqual(previous['sources']['check.py'],
                             '9611fe407762f550191f3ee095f3773bb153d49129d99ec9ec4a6522d3a936b1')
            self.assertNotEqual(previous['sources']['check.py'], new[side]['stdout']['sources']['check.py'])
            self.assertEqual(previous['results'], new[side]['stdout']['results'])

    def test_recorded_consumers_and_physical_coverage(self):
        raw = (INPUT / 'observations.json').read_bytes()
        self.assertEqual(digest(raw), 'a1d675d8b7ef88423976592d0c6dbbb1aefae6e4a718b13f81458a1bb98a4334')
        record = json.loads(raw)
        tree = ast.parse((INPUT / 'check.py').read_text())
        cases, = [ast.literal_eval(n.value) for n in tree.body if isinstance(n, ast.Assign)
                  and isinstance(n.targets[0], ast.Name) and n.targets[0].id == 'CASES']
        paths = ['check.py'] + ['examples/' + name for name in cases]
        sources = {name: digest((INPUT / name).read_bytes()) for name in paths}
        report = (ROOT / 'expected/example-regression.md').read_text()
        parts = re.split(r'^## (.+)$', report, flags=re.M)
        self.assertEqual(parts[1::2], HEADINGS)
        sections = dict(zip(HEADINGS, parts[2::2]))
        coverage = table(sections['Coverage map'], 3)
        results = table(sections['Paired findings'], 4)
        ids = [case[0] for group in cases.values() for case in group]
        self.assertEqual(len(set(ids)), 8)
        self.assertEqual([row[0] for row in coverage], ids + ['delayed'])
        self.assertEqual([row[0] for row in results], ids)
        for side, version, code, col in [('baseline', '0.11.1', 1, 1), ('candidate', '0.11.2', 0, 2)]:
            run = record[side]
            self.assertEqual(run['argv'], [f'<{version}>/bin/python', '-IB', 'check.py', version])
            self.assertEqual(run['exit'], code)
            data = run['stdout']
            self.assertEqual(digest((json.dumps(data, sort_keys=True) + '\n').encode()), run['stdout_sha256'])
            self.assertEqual(data['sources'], sources)
            self.assertEqual(data['packages']['dexpot'][0], version)
            self.assertEqual(data['packages']['msgspec'][0], '0.20.0')
            self.assertEqual(set(data['results']), set(cases))
            for name, group in cases.items():
                for spec, obs in zip(group, data['results'][name], strict=True):
                    key, path, status, expected = spec
                    self.assertEqual([obs['case'], obs['path']], [key, path])
                    i = ids.index(key)
                    self.assertEqual(coverage[i][2], f'{status} `{json.dumps(expected, separators=(",", ":"))}`')
                    ok = obs['status'] == status and json.dumps(json.loads(obs['body'])) == json.dumps(expected)
                    self.assertIs(obs['passed'], ok)
                    self.assertEqual(ok, not (side == 'baseline' and key == 'mixed'))
                    self.assertEqual(results[i][col], str(obs['status']) + (' pass' if ok else ' fail'))
        control = record['wrong-version']
        self.assertEqual(control['exit'], 2)
        self.assertIsNone(control['stdout'])
        self.assertIn('wrong consumer environment: dexpot', control['diagnostic'])
        self.assertEqual(digest(control['diagnostic'].encode()), control['stderr_sha256'])
        self.assertNotIn('expected/', (ROOT / 'task.md').read_text())
