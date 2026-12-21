"""Some tasks near the end of a list were begun by several machines, each with its own assignment, and the last one to finish stands in the shared folder (found by the thread on m3, 18:52Z on 2026-12-11).
The readers of round.py look at each task once, so what they said may belong to a version that was replaced later. This compares what they read with what stands now, and with --fix forgets the ones that differ, so that the next round.py reads them again.
usage: recheck.py everyday|demanding|new|again [--fix]"""
import concurrent.futures as cf, json, os, pathlib, pickle, shutil, sys, tarfile, time
K = sys.argv[1]; FROM = pathlib.Path('/mnt/shared') / dict(everyday='run2', demanding='run3', new='paper/repeats/new', again='paper/repeats/again')[K]; M = pathlib.Path('/home/study/msg'); S = pathlib.Path('/mnt/shared/regrade') / K; C = M / f'recs_{K}.pkl'
L = pickle.load(open(C, 'rb')) if C.exists() else []
def rd(d, i):
    for k in range(4):
        p = FROM / d / f'{i}.tar'
        try:
            with tarfile.open(p) as t: return json.loads(t.extractfile(next(m for m in t.getmembers() if m.name.endswith('rec.json'))).read())
        except FileNotFoundError: return None
        except Exception: time.sleep(1)
def one(r):
    now = rd('s', r['id']); was = json.loads(r['./rec.json'])
    if now is None: return r['id'], 'gone'
    if now.get('msg'): now = rd('s_nomsg', r['id'])  # graded again and put in place: compare with the first grading, which was set aside
    if now is None: return r['id'], 'no first grading kept'
    key = lambda x: json.dumps([x.get('title'), x.get('brief'), x.get('note'), x.get('mistakes')], sort_keys=True, ensure_ascii=False)
    return r['id'], None if key(now) == key(was) else 'another version'
with cf.ThreadPoolExecutor(12) as p: out = dict(p.map(one, L))
bad = {i: w for i, w in out.items() if w}; print(time.strftime('%T'), K, len(L), 'compared;', len(bad), 'differ:', sorted(bad.items()))
(S / 'later_version.json').write_text(json.dumps(sorted(bad))) if bad else None
if '--fix' in sys.argv and bad:
    b = M / 'before_recheck' / f'{K}.{time.strftime("%H%M%S")}'; b.mkdir(parents=True); shutil.copy(C, b)
    tmp = C.with_suffix('.tmp'); pickle.dump([r for r in L if r['id'] not in bad], open(tmp, 'wb')); os.replace(tmp, C)
    for n in ('ask', 'told', 'falls'):
        f = M / f'{n}_{K}.jsonl'
        if not f.exists(): continue
        shutil.copy(f, b); rows = [l for l in f.read_text().splitlines() if l.strip()]; keep = [l for l in rows if json.loads(l)['id'] not in bad]; f.write_text('\n'.join(keep) + '\n' if keep else ''); print(n, len(rows), 'rows,', len(keep), 'kept')
    for i in bad:  # a second grading of the version that was replaced
        for q in [*S.glob(f'c/{i}.*'), *S.glob(f't/{i}.*'), *S.glob(f's/{i}.*')]: (b / q.parent.name).mkdir(exist_ok=True); shutil.move(str(q), b / q.parent.name / q.name); print('set aside', q)
        d = pathlib.Path('/home/study/regrade_' + K) / 'tasks' / str(i)
        if d.exists(): shutil.move(str(d), b / f'task_{i}'); print('set aside', d)
