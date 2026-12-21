"""Pieces that two machines did at the same time (a mark in c/ reaches the others only after some seconds, so near the end of a stage it happens). The one that finishes last stands. This makes sure that its three parts belong together: r/<id>.json and s/<id>.tar must be those in t/<id>.tar.zst, which is written last.
usage: twice.py <stage> [--all] [--do]     --all: look at every finished piece, not only at those with two marks. --do: put r and s right from t. Run it when nobody works on the stage any more."""
import collections, io, json, os, pathlib, subprocess, sys, tarfile
from concurrent.futures import ThreadPoolExecutor
S = pathlib.Path('/mnt/shared/factory') / sys.argv[1]; marks = collections.defaultdict(list)
for x in os.listdir(S / 'c'): i, m = x.split('.', 1); marks[int(i)].append(m)
done = {int(x.split('.')[0]) for x in os.listdir(S / 't') if x[0].isdigit()}; two = {i: sorted(m) for i, m in marks.items() if len(m) > 1}; ids = sorted(done if '--all' in sys.argv else done & set(two))


def look(i):
    for _ in range(3):
        q = subprocess.run(['zstd', '-dc', str(S / 't' / f'{i}.tar.zst')], capture_output=True)
        try: t = tarfile.open(fileobj=io.BytesIO(q.stdout)); f = {m.name.split('/', 1)[1]: t.extractfile(m).read() for m in t.getmembers() if m.isfile() and (m.name.endswith('/loop.json') and m.name.count('/') == 1 or m.name.split('/', 1)[1].startswith('site/'))}; break
        except (tarfile.TarError, IndexError): f = None
    if not f or 'loop.json' not in f: return i, 'archive not readable', None
    r = (S / 'r' / f'{i}.json').read_bytes() if (S / 'r' / f'{i}.json').exists() else b''; bad = [] if r and json.loads(r) == json.loads(f['loop.json']) else ['r']
    if (S / 's').exists() and 'site/rec.json' in f:
        try: u = tarfile.open(S / 's' / f'{i}.tar'); rec = next(u.extractfile(m).read() for m in u.getmembers() if m.name.endswith('rec.json'))
        except (OSError, tarfile.TarError, StopIteration): rec = b''
        if not rec or json.loads(rec) != json.loads(f['site/rec.json']): bad.append('s')
    return i, bad, f
with ThreadPoolExecutor(8) as ex: R = list(ex.map(look, ids))
wrong = [(i, b) for i, b, _ in R if b]; print(sys.argv[1], len(done), 'finished;', len(two), 'with more than one mark:', two if len(two) < 60 else list(two.items())[:60]); print(len(R), 'looked at, parts that do not belong together:', wrong)
if '--do' in sys.argv:
    for i, b, f in R:
        if not b or f is None: continue
        if 'r' in b: t = S / 'r' / f'.{i}.twice'; t.write_bytes(f['loop.json']); os.replace(t, S / 'r' / f'{i}.json')
        if 's' in b:
            t = S / 's' / f'.{i}.twice'
            with tarfile.open(t, 'w') as u:
                for n, x in sorted(f.items()):
                    if n.startswith('site/') and n != 'site/ok': m = tarfile.TarInfo('./' + n[5:]); m.size = len(x); u.addfile(m, io.BytesIO(x))
            os.replace(t, S / 's' / f'{i}.tar')
        print('put right', i, b)
