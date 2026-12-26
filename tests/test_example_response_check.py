"""Replay recorded responses offline through the example CLI, changing only /bad."""
from contextlib import redirect_stderr, redirect_stdout
import importlib.util
import io
import json
from pathlib import Path
import unittest
from unittest.mock import patch


INPUT = Path(__file__).resolve().parents[1] / 'examples/example-regression-check-proposal/inputs'


class ResponseCheckTests(unittest.TestCase):
    def replay(self, body, wrong_version=False):
        spec = importlib.util.spec_from_file_location('example_check', INPUT / 'check.py')
        checker = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(checker)
        data = json.loads((INPUT / 'observations.json').read_bytes())['candidate']['stdout']
        replies = {row['path']: (row['status'], row['body'])
                   for group in data['results'].values() for row in group}
        replies['/bad'] = (500, body)
        replies['/readiness'] = (404, '{}')
        out, err = io.StringIO(), io.StringIO()
        with (patch.object(checker.sys, 'argv', ['check.py', '0.11.2']),
              patch.object(checker, 'identity', return_value=data['packages']) as identity,
              patch.object(checker, 'digest', side_effect=data['sources'].__getitem__),
              patch.object(checker.socket, 'socket') as sock,
              patch.object(checker.subprocess, 'Popen') as launch,
              patch.object(checker, 'fetch', side_effect=lambda port, path: replies[path]) as fetch,
              redirect_stdout(out), redirect_stderr(err)):
            if wrong_version:
                identity.side_effect = RuntimeError('wrong consumer environment: dexpot')
            sock.return_value.__enter__.return_value.getsockname.return_value = ('127.0.0.1', 8000)
            child = launch.return_value
            child.poll.return_value = None
            child.returncode = 0
            child.communicate.return_value = (json.dumps(data['packages']).encode(), None)
            code = checker.main()
        if wrong_version:
            launch.assert_not_called()
            fetch.assert_not_called()
            self.assertEqual(code, 2)
            self.assertIn('wrong consumer environment', err.getvalue())
            self.assertEqual(out.getvalue(), '')
            return
        self.assertEqual(err.getvalue(), '', (code, err.getvalue()))
        self.assertEqual([call.args[1] for call in fetch.call_args_list][-2:], ['/bad', '/stock'])
        rows = json.loads(out.getvalue())['results']
        bad = rows['order_summary.py'][3]
        self.assertEqual(bad['case'], 'invalid')
        self.assertEqual(bad['body'], body)
        self.assertEqual(bad['status'], 500)
        expected = data['results']
        expected['order_summary.py'][3] = bad
        self.assertEqual(rows, expected)  # All other cases, including recovery, survive.
        return code, bad

    def test_invalid_response_is_local_to_its_case(self):
        for body, diagnostic in [
            ('{"detail":"private","detail":"internal server error"}', 'duplicate'),
            ('not JSON', 'malformed'),
            ('{"detail":"private"}', None),
            ('{"detail":"internal server error"}', None),
        ]:
            with self.subTest(body=body):
                code, row = self.replay(body)
                healthy = body == '{"detail":"internal server error"}'
                self.assertEqual(code, 0 if healthy else 1)
                self.assertIs(row['passed'], healthy)
                if diagnostic:
                    self.assertIn(diagnostic, row['diagnostic'])
                else:
                    self.assertNotIn('diagnostic', row)

    def test_setup_refusal_is_not_a_bad_response(self):
        self.replay('', wrong_version=True)
