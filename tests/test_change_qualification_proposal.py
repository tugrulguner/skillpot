"""Replay the arithmetic and identities offline; never benchmark as a CI gate."""
import hashlib
import json
import re
import runpy
import statistics
import unittest
from pathlib import Path

CASE = Path(__file__).resolve().parents[1] / 'examples/change-qualification-proposal'
DATA = CASE / 'inputs'
RUN = runpy.run_path(str(DATA / 'run.py'))
RAW = (DATA / 'observations.json').read_bytes()
RECORD = json.loads(RAW)
REPORT = (CASE / 'expected/change-qualification.md').read_text()


def digest(data):
    return hashlib.sha256(data).hexdigest()


class QualificationProposal(unittest.TestCase):
    def test_frozen_inputs(self):
        self.assertEqual(digest(RAW), '9244ba88764e3d08910e125a9dffb020dac4fff2010bb94bde8733d698d0a66b')
        paths = [DATA / 'run.py', DATA / 'measure.mjs', CASE / 'task.md']
        self.assertEqual(RECORD['inputs'], {p.name: digest(p.read_bytes()) for p in paths})
        scripts = RUN['variants']((DATA / 'baseline.mjs').read_text())
        self.assertEqual(RECORD['scripts'], {k: digest(v.encode()) for k, v in scripts.items()})
        for identity in RECORD['scripts'].values():
            self.assertIn(identity, REPORT)
        self.assertEqual(list(RECORD['files']), RUN['FILES'])
        self.assertEqual(len(RECORD['files']), 19)

    def test_controls(self):
        rows = RECORD['controls']
        self.assertEqual([r['case'] for r in rows], ['intact', 'html', 'png', 'missing', 'restored', 'warm'])
        for k in ['base', 'candidate']:
            self.assertEqual([r[k]['exit'] for r in rows], [0, 1, 1, 1, 0, 0])
            self.assertEqual([r[k]['requests'] for r in rows], [19, 1, 8, 12, 19, 19])
            self.assertEqual([r[k]['message'] for r in rows[1:4]], [
                'Error: / does not match this built artifact',
                'Error: assets/skillpot-lockup.png byte mismatch', 'Error: robots.txt: HTTP 404'])
        for row, path in zip(rows[1:3], ['index.html', 'assets/skillpot-lockup.png']):
            self.assertNotEqual(row['altered_sha256'], RECORD['files'][path])

    def test_decision(self):
        pairs = RECORD['pairs']
        self.assertEqual(len(pairs), 10)
        for i, row in enumerate(pairs):
            self.assertEqual(row['order'], ['base', 'candidate'][::1 if i % 2 == 0 else -1])
            for k in row['order']:
                for n in row[k].values():
                    self.assertIs(type(n), int)
                    self.assertGreater(n, 0)
        for metric in ['compare_ns', 'cli_ns']:
            ratios = [r['candidate'][metric] / r['base'][metric] for r in pairs]
            wins = [i for i, v in enumerate(ratios, 1) if v < 1]
            mid = statistics.median(ratios)
            self.assertIn(f'| {mid:.4f} | {min(ratios):.4f}–{max(ratios):.4f} | {len(wins)}/10 |', REPORT)
            if metric == 'compare_ns':
                self.assertLessEqual(mid, 0.8)
            else:
                self.assertGreater(mid, 0.9)
                self.assertEqual(wins, [1, 2, 4])
                for group in (ratios[::2], ratios[1::2]):
                    self.assertIn(f'{statistics.median(group):.4f}', REPORT)
        self.assertIn('**No-ship**', REPORT)
        self.assertEqual(re.findall('^## (.+)$', REPORT, re.M), ['Decision', 'Agreed gates',
            'Builds and controls', 'Paired evidence', 'Limits', 'Handoff'])
