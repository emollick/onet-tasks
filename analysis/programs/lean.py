"""A light copy of a stage of the run of all assignments through the reviewers, on this machine's own disk: the records, and archives with the answers of inspectors, checker, judges and reviewers and the AI's messages, but without the files of the work (14 GB for demanding work). factory.py and overlap.py read it like the original.
usage: lean.py <stage> [--from /mnt/shared/factory] [--to /home/study/factory] [--again]      Only reads the original. A piece is copied anew if its record is newer than the copy"""
import argparse, concurrent.futures as cf, io, json, pathlib, shutil, subprocess, sys, tarfile
ap = argparse.ArgumentParser(); ap.add_argument('stage'); ap.add_argument('--from', dest='src', default='/mnt/shared/factory'); ap.add_argument('--to', default='/home/study/factory'); ap.add_argument('--again', action='store_true'); A = ap.parse_args(); F, T = pathlib.Path(A.src) / A.stage, pathlib.Path(A.to) / A.stage
for d in ('r', 't'): (T / d).mkdir(parents=True, exist_ok=True)
for n in ('order.json', 'settings.json', 'tasks.json'):
    if (F / n).exists(): shutil.copy(F / n, T / n)
for n in ('apart.json', 'noteam.json'):
    if (F.parent / n).exists(): shutil.copy(F.parent / n, T.parent / n)


def keep(n):
    q = n.split('/'); return n.endswith('.json') or q[-1] == 'note.md' and len(q) == 4


def one(f):
    i = f.stem; g, t = T / 'r' / f.name, F / 't' / f'{i}.tar.zst'; u = T / 't' / t.name
    if not A.again and g.exists() and u.exists() and g.stat().st_mtime >= f.stat().st_mtime: return None
    if not t.exists(): return i
    p = subprocess.Popen(['zstd', '-dc', str(t)], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL); b = io.BytesIO()
    try:
        with tarfile.open(fileobj=p.stdout, mode='r|') as z, tarfile.open(fileobj=b, mode='w') as o:
            for m in z:
                if m.isreg() and keep(m.name): o.addfile(m, io.BytesIO(z.extractfile(m).read()))
        for _ in iter(lambda: p.stdout.read(1 << 20), b''): pass
        assert p.wait() == 0
    except Exception as e: return f'{i}: {type(e).__name__} {e}'[:120]
    r = subprocess.run(['zstd', '-q', '-3', '-c'], input=b.getvalue(), capture_output=True); assert r.returncode == 0; u.write_bytes(r.stdout); x = f.read_bytes(); json.loads(x); g.write_bytes(x); return None


L = sorted((F / 'r').glob('*.json'), key=lambda f: int(f.stem)); bad = []
with cf.ThreadPoolExecutor(8) as e:
    for n, x in enumerate(e.map(one, L), 1):
        if x: bad.append(x)
        if n % 500 == 0: print(n, 'of', len(L), 'bad', len(bad), flush=True)
print(A.stage, len(L), 'records; here', len(list((T / 'r').glob('*.json'))), 'and', len(list((T / 't').glob('*.zst'))), 'archives; not copied', bad[:20])
