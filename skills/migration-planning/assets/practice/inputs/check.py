"""One cell per invocation; only for explicitly authorized isolated local replay."""
import hashlib
import importlib.metadata as md
import json
import os
from pathlib import Path
import platform
import subprocess
import sys


def main(version, layout):
    if layout not in ('legacy', 'bridge') or version not in ('0.5.1', '0.6.0'):
        raise ValueError('unknown cell')
    import intpot
    from intpot import runtime
    if md.version('intpot') != version or not Path(intpot.__file__).resolve().is_relative_to(Path(sys.prefix).resolve()):
        raise RuntimeError('wrong installation')
    entry = Path(__file__).with_name('shop.py').resolve()
    row = dict(version=version, layout=layout, python=platform.python_version(), system=platform.system(),
               packages={d.name: d.version for d in md.distributions()},
               runtime_sha256=hashlib.sha256(Path(runtime.__file__).read_bytes()).hexdigest(), calls=[])
    direct = ['-c', "import runpy; print(runpy.run_path('shop.py')['total'](10, 20, 12))"]
    for args in (direct, ['shop.py', 'status'], ['shop.py', 'pair', '10', '32'],
                 ['shop.py', 'total', '10', '32'], ['shop.py', 'pair', 'bad', '32']):
        result = subprocess.run([sys.executable, '-I', '-B', *args], cwd=entry.parent,
                                env={**os.environ, 'SHOP_LAYOUT': layout, 'NO_COLOR': '1'},
                                capture_output=True, timeout=20)
        err = result.stderr.decode('utf-8')
        markers = [s for s in ("ValueError: Tool 'total' has variadic parameter 'prices'",
                               'Got unexpected extra argument', 'No such command', 'valid integer') if s in err]
        row['calls'].append(dict(args=args, exit=result.returncode, stdout=result.stdout.decode('utf-8'),
                                 stderr_bytes=len(result.stderr), markers=markers))
    print(json.dumps(row, sort_keys=True))


if __name__ == '__main__':
    main(*sys.argv[1:])
