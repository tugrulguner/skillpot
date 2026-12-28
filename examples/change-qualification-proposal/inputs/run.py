"""Print JSON to stdout. Run from the website directory with an existing dist."""
import hashlib
import json
import platform
import subprocess
import sys
import tempfile
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from time import perf_counter_ns

HERE = Path(__file__).resolve().parent
PAGES = ["quickstart", "catalogue", "host-setup", "authoring", "provenance-refresh", "limits"]
ROUTES = ["/"] + [f"/{p}/" for p in PAGES] + [
    "/assets/skillpot-lockup.png", "/assets/skillpot-mark.svg", "/assets/skillpot-workflow.png",
    "/llms.txt", "/robots.txt", "/sitemap.xml"] + [f"/downloads/{p}.md" for p in PAGES]
FILES = [p[1:] + ("index.html" if p.endswith("/") else "") for p in ROUTES]


def sha(b):
    return hashlib.sha256(b).hexdigest()


def variants(source):
    candidate = source.replace("import { createHash } from 'node:crypto';\n", "").replace(
        "const digest = bytes => createHash('sha256').update(bytes).digest('hex');\n", "").replace(
        "digest(actual) !== digest(expected)", "actual !== expected").replace(
        "digest(Buffer.from(await response.arrayBuffer())) !== digest(await readFile(`dist/${path}`))",
        "!Buffer.from(await response.arrayBuffer()).equals(await readFile(`dist/${path}`))")
    if 'digest(' in candidate or '.equals(' not in candidate or 'actual !== expected' not in candidate:
        raise ValueError('unexpected verifier')
    return {'base': source, 'candidate': candidate}


def main():
    if not __debug__:
        raise RuntimeError('checks require assertions')
    files = {p: (Path('dist') / p).read_bytes() for p in FILES}
    original = dict(zip(ROUTES, files.values()))
    scripts = variants(Path('scripts/verify-site.mjs').read_text())
    measure = HERE / 'measure.mjs'
    result = dict(node=subprocess.check_output(['node', '-v'], text=True).strip(),
                  python=platform.python_version(), system=platform.system(), machine=platform.machine(),
                  scripts={k: sha(v.encode()) for k, v in scripts.items()},
                  files={p: sha(b) for p, b in files.items()}, controls=[], pairs=[],
                  inputs={p.name: sha(p.read_bytes()) for p in [Path(__file__), measure, HERE.parent/'task.md']})
    seen = []
    served = original.copy()

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def do_GET(self):
            seen.append(self.path)
            data = served.get(self.path)
            self.send_response(404 if data is None else 200)
            self.send_header('Content-Length', str(len(data or b'')))
            self.end_headers()
            self.wfile.write(data or b'')

    with tempfile.TemporaryDirectory() as folder, HTTPServer(('127.0.0.1', 0), Handler) as server:
        origin = 'http://127.0.0.1:' + str(server.server_port)
        worker = threading.Thread(target=server.serve_forever, daemon=True)
        worker.start()
        paths = {k: Path(folder) / (k + '.mjs') for k in scripts}
        for k, path in paths.items():
            path.write_text(scripts[k])

        def cli(k, expected='', route=''):
            seen.clear()
            start = perf_counter_ns()
            proc = subprocess.run(['node', str(paths[k]), origin], capture_output=True, text=True, timeout=30)
            elapsed = perf_counter_ns() - start
            assert seen == (ROUTES[:ROUTES.index(route)+1] if route else ROUTES), seen
            if expected:
                assert proc.returncode == 1 and 'Error: ' + expected in proc.stderr and not proc.stdout, proc
                message = next(line for line in proc.stderr.splitlines() if line.startswith('Error: '))
            else:
                assert proc.returncode == 0 and not proc.stderr, proc
                message = proc.stdout.strip().replace(origin, 'LOCAL')
                assert message == 'Verified 7 pages and 12 assets/downloads at LOCAL against this exact build.'
            return dict(ns=elapsed, exit=proc.returncode, requests=len(seen), message=message)

        for case, route, error in [('', '', ''), ('html', '/', '/ does not match this built artifact'),
                ('png', ROUTES[7], 'assets/skillpot-lockup.png byte mismatch'),
                ('missing', '/robots.txt', 'robots.txt: HTTP 404'), ('restored', '', ''), ('warm', '', '')]:
            served = original.copy()
            if case == 'missing':
                del served[route]
            elif route:
                data = original[route]
                i = data.index(b'SkillPot') if case == 'html' else len(data)-1
                served[route] = data[:i] + bytes([data[i] ^ 1]) + data[i+1:]
                assert len(served[route]) == len(data) and served[route] != data
            result['controls'].append(dict(case=case or 'intact', route=route,
                altered_sha256=sha(served[route]) if route in served else None,
                **{k: cli(k, error, route) for k in paths}))
        for i in range(10):
            order = list(paths)[::1 if i % 2 == 0 else -1]
            row = dict(order=order)
            for k in order:
                row[k] = dict(compare_ns=int(subprocess.check_output(
                    ['node', str(measure), k, *FILES], timeout=30)), cli_ns=cli(k)['ns'])
            result['pairs'].append(row)
            print(json.dumps(row), file=sys.stderr, flush=True)
        server.shutdown()
        worker.join()
        assert all((Path('dist') / p).read_bytes() == data for p, data in files.items())
        assert all(p.read_text() == scripts[k] for k, p in paths.items())
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
