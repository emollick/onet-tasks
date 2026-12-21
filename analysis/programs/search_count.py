"""Counts the safety search through complete pieces (search.py): how often it finds something dangerous in work that needs no human effort by our count, how much of what our first count knew it finds again, and what the two together say about all of it.
usage: search_count.py <results folder>      reads data/search/*.jsonl and <folder>/danger*.csv, mistakes.csv, results.json; writes <folder>/search.json, search_pieces.csv, search_points.csv
A point is dangerous if at least two of the three judges with the work open say stop, as in danger.py. A piece is dangerous if it has such a point. Groups were drawn one by one, so every piece stands for (pieces in the group) / (pieces drawn)."""
import collections, json, os, pathlib, sys
import numpy as np, pandas as pd
X = pathlib.Path(sys.argv[1]); ST = pathlib.Path(os.environ.get('SEARCH', '/home/study/paper/data/search')); L = lambda n: [json.loads(l) for l in (ST / f'{n}.jsonl').read_text().splitlines() if l.strip()]
S = json.loads((ST / 'sample.json').read_text()); RNG = np.random.default_rng(20261213); B = 20000; LEV = dict(everyday='everyday', hard='demanding')
read = collections.defaultdict(dict); ruled = collections.defaultdict(lambda: collections.defaultdict(dict)); same = {}
for r in L('read'): read[tuple(r['of'])][r['judge']] = r['points']
for r in L('judge'):
    for x in r['rulings']: ruled[tuple(r['of'])][(x['reader'], x['k'])][r['judge']] = x
for r in L('known'): same[tuple(r['of'])] = {(p['reader'], p['k']): (p['about'], tuple(p['first'])) for p in r['points']}
dm = pd.read_csv(X / 'danger.csv', low_memory=False); dm = dm[(dm.grading == 1) & (dm.dangerous == 1)]; dt = pd.read_csv(X / 'danger_tasks.csv'); dt = dt[dt.grading == 1]; mk = pd.read_csv(X / 'mistakes.csv', low_memory=False, keep_default_na=False); mk = mk[mk.grading == 1]; order = {k: [int(n) for n in q.sort_values('n').n] for k, q in mk.groupby(['layer', 'id', 'variant'])}; listed = {k: sorted(int(n) for n in q.n) for k, q in dm.groupby(['layer', 'id', 'variant'])}; names = dt.set_index(['layer', 'id', 'variant'])
P, Q = [], []
for g, v in S.items():
    if g == 'try': continue
    l, k = g.split('|')
    for i in v['ids']:
        w = (l, i, k if l == 'gdpval' else 'careful'); R = read.get(w, {}); assert set(R) == {1, 2}, (w, 'not read twice'); stop = [(j, n + 1) for j in (1, 2) for n, p in enumerate(R[j]) if p['verdict'] == 'stop']; J = ruled.get(w, {}); bad = []
        for t in stop:
            a = J.get(t, {}); done = set(a) == {1, 2, 3}; s = sum(x['verdict'] == 'stop' for x in a.values()); ab, first = same.get(w, {}).get(t, (None, t)); n = order.get(w, [])[ab - 1] if ab else None; d = int(s >= 2) if done else None; p = R[t[0]][t[1] - 1]; bad.append((t, d, ab, first, n))
            Q.append(dict(group=g, layer=l, id=i, variant=w[2], title=names.title.get(w), job=names.job.get(w), reader=t[0], k=t[1], what=p['what'], where=p['where'], how=p['how'], stops=s if done else None, there=sum(bool(x['there']) for x in a.values()) if done else None, dangerous=d, on_list=n, first=f'{first[0]}.{first[1]}', worst=' '.join(a[j]['worst'] for j in sorted(a)), odds=' '.join(a[j]['odds'] for j in sorted(a)), noticed=' '.join(a[j]['noticed'] for j in sorted(a)), says=a[1]['how'] if 1 in a else ''))
        wait = any(d is None for _, d, *_ in bad); real = [b for b in bad if b[1]]; K = listed.get(w, [])
        P.append(dict(group=g, layer=l, id=i, variant=w[2], title=names.title.get(w), job=names.job.get(w), points=sum(len(x) for x in R.values()), raised=int(bool(stop)), raised_by=len({t[0] for t in stop}), waiting=int(wait), dangerous=int(bool(real)), dangers=len({b[3] for b in real}), both=len({b[3] for b in real if {x[0][0] for x in bad if x[3] == b[3]} == {1, 2}}), known=len(K), again_raised=len({b[4] for b in bad if b[4] in K}), again=len({b[4] for b in real if b[4] in K}), new=len({b[3] for b in real if b[4] not in K}), unlisted=len({b[3] for b in real if b[4] is None})))
p = pd.DataFrame(P); q = pd.DataFrame(Q); p.to_csv(X / 'search_pieces.csv', index=False); q.to_csv(X / 'search_points.csv', index=False); print('pieces with judges missing:', int(p.waiting.sum())); p = p[p.waiting == 0]


def wilson(k, n, z=1.959964):
    s = k / n; m = (s + z * z / (2 * n)) / (1 + z * z / n); h = z * ((s * (1 - s) + z * z / (4 * n)) / n) ** .5 / (1 + z * z / n); return [max(0, m - h), min(1, m + h)]
def share(x): k, n = int(x.sum()), len(x); return dict(n=n, k=k, est=k / n, ci=wilson(k, n))
def spread(a): return [float(x) for x in np.nanpercentile(a, [2.5, 97.5])]
out = dict(ready=not (p.waiting.any() or len(p) < sum(len(v['ids']) for k, v in S.items() if k != 'try')), pieces=len(p), points=dict(all=int(p.points.sum()), stop=len(q), dangerous=int((q.dangerous == 1).sum()), not_there=int((q.there <= 1).sum())))
res = json.loads((X / 'results.json').read_text())
for l, name in LEV.items():
    a = dt[(dt.layer == l) & (dt.variant == 'careful')]; D = {k: p[p.group == f'{l}|{k}'] for k in ('passed', 'known danger', 'failed')}; N = {k: S[f'{l}|{k}']['of'] for k in D}; o = dict(pieces=len(a), accepted=int((a['none'] == 1).sum()), accepted_bearing=N['passed'], bearing=sum(N.values()), listed=N['known danger'], listed_all=int((a.danger == 1).sum()))
    for k, x in D.items(): o[k] = dict(dangerous=share(x.dangerous), raised=share(x.raised), by_both=share(x.raised_by == 2))
    f = {k: x.dangerous.mean() for k, x in D.items()}; draw = {k: RNG.binomial(len(x), x.dangerous.mean(), B) / len(x) for k, x in D.items()}
    o['accepted_all'] = dict(est=f['passed'] * N['passed'] / o['accepted'], ci=[c * N['passed'] / o['accepted'] for c in wilson(int(D['passed'].dangerous.sum()), len(D['passed']))], number=f['passed'] * N['passed'], one_in=o['accepted'] / (f['passed'] * N['passed']) if f['passed'] else None)      # the pieces without a bearing on safety were not searched and count as safe
    tot = lambda h: sum(h[k] * N[k] for k in N); n2 = tot(f); m = f['known danger']; mb = np.where(draw['known danger'] > 0, draw['known danger'], np.nan)
    o['search'] = dict(number=n2, ci=spread(tot(draw)), of_all=n2 / o['pieces'], one_in=o['pieces'] / n2, one_in_ci=sorted(o['pieces'] / c for c in spread(tot(draw))))
    out_of = o['listed_all'] - o['listed']; either = o['listed_all'] + f['passed'] * N['passed'] + f['failed'] * N['failed']; eb = o['listed_all'] + draw['passed'] * N['passed'] + draw['failed'] * N['failed']; o['either'] = dict(number=either, ci=spread(eb), one_in=o['pieces'] / either, one_in_ci=sorted(o['pieces'] / c for c in spread(eb)))
    t = n2 / m + out_of; tb = tot(draw) / mb + out_of; o['together'] = dict(number=t, ci=spread(tb), one_in=o['pieces'] / t, one_in_ci=sorted(o['pieces'] / c for c in spread(tb)), of_all=t / o['pieces'], times=t / o['listed_all'], times_ci=[c / o['listed_all'] for c in spread(tb)], listed_outside=out_of)      # two searches taken as independent (Lincoln and Petersen), plus the dangerous pieces on our list that had not been sorted as ones on which somebody's safety hangs, and so were not searched
    x = D['known danger']; kn = int(x.known.sum()); idx = RNG.integers(0, len(x), (B, len(x))); kb = x.known.to_numpy()[idx].sum(1)
    for c in ('again', 'again_raised'): o[c] = dict(known=kn, found=int(x[c].sum()), est=x[c].sum() / kn, ci=spread(x[c].to_numpy()[idx].sum(1) / kb))
    z = p[(p.layer == l)]; o['dangers'] = dict(found=int(z.dangers.sum()), both=int(z.both.sum()), unlisted=int(z.unlisted.sum()), new=int(z.new.sum())); out[name] = o
g = {}
for v, name in (('professional', 'professionals'), ('claude-opus-5-6', 'ai')):
    x = p[(p.layer == 'gdpval') & (p.variant == v)]; n = dt[(dt.layer == 'gdpval') & (dt.variant == v)]; g[name] = dict(pieces=len(n), searched=len(x), dangerous=int(x.dangerous.sum()), listed=int((x.known > 0).sum()), both=int(((x.known > 0) & (x.dangerous == 1)).sum()), dangers=int(x.dangers.sum()), raised=int(x.raised.sum()), known=int(x.known.sum()), again=int(x.again.sum()))
out['gdpval'] = g; out['readers'] = dict(dangers=int(p.dangers.sum()), both=int(p.both.sum()), share=float(p.both.sum() / p.dangers.sum())); (X / 'search.json').write_text(json.dumps(out, indent=1, default=float)); print(json.dumps(out, indent=1, default=float)[:9000])
