"""Does it matter that some demanding assignments count with a long attempt? usage: longer.py <results folder>   -> longer.json there. Written on 2026-12-13 at 05:00 UTC, before anybody here had read a grade of either kind of attempt.
An assignment whose attempt had run out of time in all five of its turns got one more attempt, with six hours at a stretch, and that one counts if it finishes (the run's rule of 2026-12-12, 13:15 and 13:50 UTC). The ordinary attempt went on in a new folder, and where it came to an end it was graded too, by the same steps. Those grades are kept (run3/s_redo) and do not count.
pairs       the assignments with both: mistakes that matter, and how many need no human effort by the rule of 2026-12-12, for the attempt that counts (long) and the other one (ordinary)
whole       all demanding assignments as they count, and what the two averages would be with the ordinary attempts in their place
Not used: results that were replaced for another reason (another model had stepped in, a content filter, graders who had run out of time), and the attempts of assignments that have no long one."""
import json, pathlib, statistics as st, sys, pandas as pd, load as L
X = pathlib.Path(sys.argv[1]); P = L.P; OTHER = {14629, 16323}      # these two had an ordinary attempt that finished by itself; only their graders got more time
long_ = set(); took = {}      # took: the hours of the attempt that counts (for one that needed a second go, those of the second)
for f in sorted((P / 'regrade').glob('long*/s/*.tar')):      # a long attempt counts only if it is the one that stands among the results: since 2026-12-13, 00:42 UTC, some began before the fifth turn had run out, and were dropped if that one came to an end (22567)
    i = int(f.name.split('.')[0]); g = P / 'run3/s' / f.name; a, b = (L.rec(q) if q.exists() else {} for q in (f, g))
    if i not in OTHER and a and (a.get('secs'), a.get('out')) == (b.get('secs'), b.get('out')): long_.add(i); took[i] = round((b.get('secs') or 0) / 3600, 2)
p = pd.read_csv(X / 'pieces.csv', low_memory=False); t = pd.read_csv(X / 'times.csv', low_memory=False); of = lambda d: d[(d.layer == 'hard') & (d.variant == 'careful') & (d.grading == 1)].set_index('id'); p, t = of(p), of(t); free = (t.left.reindex(p.index) == 0) & (p.n_matter == 0); rows = []
for i in sorted(long_ & set(p.index)):
    f = P / 'run3/s_redo' / f'{i}.tar'
    if not f.exists(): continue
    r = L.rec(f); n = sum(bool(m[1]) for m in r['mistakes'])
    if any('claude-opus-5-6' not in m for m in r.get('models') or []) or not r.get('time') or not r.get('person'): continue
    left = L.clock([dict(left=v['left'], todo=[[x['what'], x['minutes']] if isinstance(x, dict) else x for x in v['todo']], reading=v['reading']) for v in r['time']], [x[0] for x in r['person']])['left']; rows.append(dict(id=i, long_matter=int(p.n_matter[i]), ordinary_matter=n, long_free=bool(free[i]), ordinary_free=bool(left == 0 and n == 0), ended=r.get('out') is not None))
q = pd.DataFrame(rows); n = p.n_matter.astype(float).copy(); f_ = free.astype(float).copy()
for r in rows: n[r['id']], f_[r['id']] = r['ordinary_matter'], float(r['ordinary_free'])
R = dict(counted=sorted(long_ & set(p.index)), hours={i: h for i, h in sorted(took.items()) if i in p.index}, pairs=dict(n=len(q), ended=int(q.ended.sum()) if len(q) else 0, long=dict(matter=float(q.long_matter.mean()), free=int(q.long_free.sum())), ordinary=dict(matter=float(q.ordinary_matter.mean()), free=int(q.ordinary_free.sum())), rows=rows) if len(q) else dict(n=0), whole=dict(n=len(p), matter=float(p.n_matter.mean()), free=float(free.mean()), matter_ordinary=float(n.mean()), free_ordinary=float(f_.mean())))
(X / 'longer.json').write_text(json.dumps(R, indent=1)); print(json.dumps({k: v if k != 'pairs' else {a: b for a, b in v.items() if a != 'rows'} for k, v in R.items()}, indent=1))
