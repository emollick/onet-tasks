"""The third question about time (judge5.py), asked as soon as a task is graded and not only at the next version of the map. It looks every few minutes at the records that machines have finished and writes a list of its own for fix5.py:
where the judges left nothing to do although a mistake that matters was confirmed, also where only a judge from another company had left nothing (the two sides are compared by the same list of mistakes, second2.py). An answer is kept under the task and its list of mistakes, so it is found again when the grading is put in its place.
usage: fixahead.py <minutes to run> [seconds between looks]     list: /mnt/shared/fix/list_ahead.json     answered by: fix5.py --list <list> --root /home/study/fix5a --conc N --loop 100000"""
import csv, io, json, os, pathlib, sys, tarfile, time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
W = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(W)); import judge5 as J5, times
P = pathlib.Path('/mnt/shared'); OUT = P / 'fix/list_ahead.json'; KEEP = pathlib.Path('/home/study/fixahead.json'); END = time.time() + 60 * float(sys.argv[1]); GAP = float(sys.argv[2]) if len(sys.argv) > 2 else 240
SETS = {'h': 'run3/s', 'h2': 'regrade/demanding/s', 'e2': 'regrade/everyday_all/s', 'e3': 'regrade/check/s', 'e4': 'regrade/twice_e/s', 'h4': 'regrade/twice_h/s'}  # the names are those of fix5.py (ARC)
seen = json.loads(KEEP.read_text()) if KEEP.exists() else {}
OTHERS = {int(r['task']) for r in csv.DictReader(open(P / 'outside/two_judges.csv', encoding='utf-8')) if any(r[a + '_left'] == 'nothing' for a in ('outside_1', 'outside_2', 'strong'))}; AGAIN = {'e2', 'e3'}
def look(a):
    """-> [set, id, key, message, mistakes] where the third question is needed, [] where it is not"""
    s, e, stamp = a
    for n in range(3):
        try:
            with tarfile.open(fileobj=io.BytesIO(pathlib.Path(e).read_bytes())) as t: r = json.loads(t.extractfile(next(m for m in t.getmembers() if m.name.endswith('rec.json'))).read())
            b = times.bad(r['mistakes']); i = int(os.path.basename(e).split('.')[0])
            return a, [s, i, J5.key(b), int(bool(r.get('msg'))), b] if times.asked(r) and b and (not times.tally(r['person'], r['time'])['left'] or s in AGAIN and i in OTHERS) else []
        except FileNotFoundError: return a, None
        except (OSError, tarfile.TarError, ValueError, StopIteration, KeyError) as x: err = x; time.sleep(2)
    print(time.strftime('%T'), 'not read:', e, repr(err)[:120], flush=True); return a, None
while True:
    new = []
    for s, d in SETS.items():
        try: L = [(s, x.path, int(x.stat().st_mtime)) for x in os.scandir(P / d) if x.name.endswith('.tar') and x.name[0].isdigit()]
        except OSError: continue
        new += [a for a in L if (seen.get(a[1]) or [0])[0] != a[2]]
    with ThreadPoolExecutor(8) as ex:
        for a, q in ex.map(look, new):
            if q is not None: seen[a[1]] = [a[2], q]
    if new or not OUT.exists():
        t = KEEP.with_suffix('.part'); t.write_text(json.dumps(seen, ensure_ascii=False)); os.replace(t, KEEP); L = [q for _, q in seen.values() if q]; have = {k: set(os.listdir(P / 'fix' / k)) for k in 'eh'}; gone = {(q[0][0], q[1], q[2]) for q in L if f'{q[1]}.{q[2]}.json' in have[q[0][0]]}
        L = [q for q in L if (q[0][0], q[1], q[2]) not in gone]; o = [dict(set=q[0], id=q[1], key=q[2], msg=q[3], mistakes=q[4]) for q in L]
        t = OUT.with_name('.' + OUT.name + '.part'); t.write_text(json.dumps(o, ensure_ascii=False)); os.replace(t, OUT); print(time.strftime('%T'), len(new), 'new records read;', len(seen), 'known;', dict(Counter(x['set'] for x in o)), 'wait for an answer', flush=True)
    if time.time() > END: break
    time.sleep(GAP)
