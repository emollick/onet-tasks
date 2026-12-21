"""Which finished pieces of the factory began from a first try that the run has replaced since? Near the end of the run two machines can do the same task (the last one to finish counts), and a long attempt takes the place of an ordinary one.
usage: stale.py demanding|everyday [--base /mnt/shared/factory] [--do]
Compares what the factory took as the first try (its confirmed mistakes and the three answers on what is left) with the run's own site record (run3/s or run2/s). For everyday tasks only after the second gradings were put in place there.
--do   puts the results of such pieces into <stage>/replaced/ and deletes their marks, so that another machine does them again from the first try that counts"""
import argparse, json, os, pathlib, tarfile, time
from concurrent.futures import ThreadPoolExecutor
ap = argparse.ArgumentParser(); ap.add_argument('stage', choices=['demanding', 'everyday']); ap.add_argument('--base', default='/mnt/shared/factory'); ap.add_argument('--do', action='store_true'); B = ap.parse_args(); S = pathlib.Path(B.base) / B.stage; RUN = pathlib.Path('/mnt/shared') / dict(demanding='run3', everyday='run2')[B.stage] / 's'
def one(f):
    for k in range(3):
        try:
            r = json.loads(f.read_text()); i = r['id']; p = RUN / f'{i}.tar'
            if not p.exists(): return i, 'the run has no record of it now'
            with tarfile.open(p) as t: n = next(m for m in t.getnames() if m.endswith('rec.json')); q = json.load(t.extractfile(n))
            o = r['versions']['O']; a = (sorted(m[0] for m in r['first']['mistakes']), sorted(x[2] for x in o['votes']['left'])); b = (sorted(m[0] for m in q['mistakes']), sorted(x['why'] for x in q.get('time') or []))
            return i, None if a == b else ('only regraded' if r.get('title') == q.get('title') and o['run'] and round(o['run']['secs'] or 0) == round(q.get('secs') or 0) else 'another try') + f": {len(a[0])} mistakes then, {len(b[0])} now" + ('' if q.get('msg') else ', and now without the message')
        except (OSError, ValueError, tarfile.TarError) as x: err = x; time.sleep(2)
    return int(f.stem), f'not read: {err!r}'
F = [f for f in (S / 'r').glob('*.json') if f.stem.isdigit()]
with ThreadPoolExecutor(16) as ex: R = sorted(ex.map(one, F))
bad = [(i, w) for i, w in R if w]; print(f'{B.stage}: {len(F)} finished pieces, {len(bad)} of them began from a first try that does not count any more')
for i, w in bad[:60]: print('  ', i, w)
if B.do:
    to = S / 'replaced'; to.mkdir(exist_ok=True)
    for i, w in bad:
        if w.startswith('not read'): continue
        for d, e in (('t', '.tar.zst'), ('s', '.tar'), ('r', '.json')):
            if (S / d / f'{i}{e}').exists(): os.replace(S / d / f'{i}{e}', to / f'{i}{e}')
        for c in (S / 'c').glob(f'{i}.*'): c.unlink()
    print('put aside, to be done again:', len(bad))
