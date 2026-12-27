"""Run in an isolated POSIX venv from this directory. No installs or file writes."""
import hashlib
import http.client
import importlib.metadata as metadata
import json
import os
from pathlib import Path
import platform
import runpy
import socket
import subprocess
import sys
import time

CASES = {
    'repeated_query.py': [
        ('both', '/items?category=food&category=drinks', 200, {'items': ['tea', 'bread']}),
        ('omitted', '/items', 200, {'items': ['tea', 'bread', 'soap']}),
        ('empty', '/items?category=', 200, {'items': []}),
    ],
    'order_summary.py': [
        ('plain', '/stock', 200, {'available': 2}),
        ('mixed', '/order', 200, {'available': 2}),
        ('tagged', '/packed', 200, ['packed', 2]),
        ('invalid', '/bad', 500, {'detail': 'internal server error'}),
        ('recovery', '/stock', 200, {'available': 2}),
    ],
}


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def identity(version):
    import dexpot
    import msgspec
    result = {}
    for module, expected in [(dexpot, version), (msgspec, '0.20.0')]:
        name = module.__name__
        entry = Path(module.__file__).resolve()
        dist = metadata.distribution(name)
        if (dist.version != expected or sys.prefix == sys.base_prefix
                or not entry.is_relative_to(Path(sys.prefix).resolve())
                or entry != Path(dist.locate_file(name + '/__init__.py')).resolve()):
            raise RuntimeError('wrong consumer environment: ' + name)
        result[name] = [dist.version, str(entry.relative_to(Path(sys.prefix).resolve())), digest(entry)]
    return result


def fetch(port, path):
    conn = http.client.HTTPConnection('127.0.0.1', port, timeout=3)
    try:
        conn.request('GET', path)
        response = conn.getresponse()
        return response.status, response.read().decode('utf-8')
    finally:
        conn.close()


def canonical(value):
    return json.dumps(value, sort_keys=True, allow_nan=False)


class DuplicateKey(ValueError):
    pass


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise DuplicateKey
        result[key] = value
    return result


def check_response(case, path, status, expected, actual, body):
    row = dict(case=case, path=path, status=actual, body=body, passed=False)
    try:
        decoded = canonical(json.loads(body, object_pairs_hook=unique_object))
    except DuplicateKey:
        row['diagnostic'] = 'duplicate JSON object key'
    except (ValueError, RecursionError):
        row['diagnostic'] = 'malformed JSON or decoder limit exceeded'
    else:
        row['passed'] = actual == status and decoded == canonical(expected)
    return row


def run(script, version, packages):
    with socket.socket() as sock:
        sock.bind(('127.0.0.1', 0))
        port = sock.getsockname()[1]
    env = {**os.environ, 'DEXPOT_EXAMPLE_PORT': str(port), 'DEXPOT_WORKERS': '1',
           'DEXPOT_EXAMPLE_HOST': '127.0.0.1'}
    child = subprocess.Popen([sys.executable, '-IB', 'check.py', version, script],
                             stdout=subprocess.PIPE, env=env)
    try:
        end = time.monotonic() + 8
        while True:
            if child.poll() is not None or time.monotonic() >= end:
                raise RuntimeError('server setup failed: ' + script)
            try:
                fetch(port, '/readiness')
                break
            except ConnectionRefusedError:
                time.sleep(0.05)
        rows = []
        for case, path, status, expected in CASES[script]:
            actual, body = fetch(port, path)
            if child.poll() is not None:
                raise RuntimeError('server exited during case')
            rows.append(check_response(case, path, status, expected, actual, body))
    finally:
        if child.poll() is None:
            child.terminate()
        try:
            out, _ = child.communicate(timeout=6)
        except subprocess.TimeoutExpired:
            child.kill()
            child.communicate()
            raise
    if child.returncode or json.loads(out.splitlines()[0]) != packages:
        raise RuntimeError('server provenance or cleanup failed')
    return rows


def main():
    try:
        version = sys.argv[1]
        packages = identity(version)
        if len(sys.argv) == 3:
            script = sys.argv[2]
            if script not in CASES:
                raise ValueError('unknown example')
            print(json.dumps(packages), flush=True)
            runpy.run_path('examples/' + script, run_name='__main__')
            return 0
        sources = ['check.py'] + ['examples/' + name for name in CASES]
        before = {name: digest(name) for name in sources}
        results = {name: run(name, version, packages) for name in CASES}
        if before != {name: digest(name) for name in sources}:
            raise RuntimeError('source changed')
        print(json.dumps(dict(python=platform.python_version(), os=platform.system(),
                              machine=platform.machine(), packages=packages, sources=before,
                              results=results), sort_keys=True))
        return int(not all(row['passed'] for rows in results.values() for row in rows))
    except Exception as exc:
        print('Incomplete comparison:', type(exc).__name__, str(exc), file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
