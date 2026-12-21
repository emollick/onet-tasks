"""Where the differences between single results come from: the O*NET statement, the assignment written for it, the attempt, or the grading.
Section 4 of the plan: "a random 150 statements get a second, independent assignment and attempt, and the same 150 get a second attempt at the first assignment. The variance will then be split into statement, assignment, attempt and grading."
Written before any of the second assignments or attempts was made (entry in additions.md).

usage: split.py X [--from /mnt/shared/paper/repeats]     X holds pieces.csv and times.csv of all everyday tasks; writes X/split.json and X/repeats.csv
       split.py test                                            invented data with known shares

The three results of one statement: first (the run's), new (another assignment, another attempt), again (the first assignment, another attempt). The graded-twice pieces of the run (1 everyday task in 40) give the grading.
   cov(first, new) and cov(again, new)  = statement
   cov(first, again)                    = statement + assignment
   correlation of two gradings x total  = statement + assignment + attempt
   total                                = mean variance of the three
Shares are not forced to be positive, so a share of about nothing can come out below zero. Intervals: 5,000 draws of statements, and of graded-twice pieces on their own."""
import sys, json, pathlib, tarfile, io, numpy as np, pandas as pd
from core import rng, ci
NB = 5000
Y = dict(mistakes='mistakes that matter', clean='free of mistakes that matter', none='no human effort needed', said='nothing left by the judges\' word alone', left='minutes left (log)', standing='professionals who would not do better', size='hours a professional would need (log)', logn='mistakes that matter (log of 1 + number)', S='share of the hours saved')      # the last two were added at 20:35 UTC on 11 December: the scales on which alltasks.py splits the differences between jobs and tasks


STRICT = True      # since 2026-12-12 a piece with a confirmed mistake that matters always needs human effort (sample.strict); set in main


def measures(n_matter, left, standing, person):
    n, l, s, p = (np.asarray(x, float) for x in (n_matter, left, standing, person))
    return pd.DataFrame(dict(mistakes=n, clean=(n == 0).astype(float), none=np.where(np.isnan(l), np.nan, (l == 0) & ((n == 0) | (not STRICT))), said=np.where(np.isnan(l), np.nan, l == 0), left=np.log1p(l), standing=s, size=np.log2(p), logn=np.log1p(n), S=100 * (1 - l / (60 * p)).clip(min=0)))


def cov(a, b, W): w = W / W.sum(1, keepdims=True); ma, mb = w @ a, w @ b; return w @ (a * b) - ma * mb


def split(first, new, again, g1, g2, nb=NB, k=40):
    """arrays of one measure -> shares of the variance, each with a 95% interval"""
    ok = ~(np.isnan(first) | np.isnan(new) | np.isnan(again)); f, n, a = first[ok], new[ok], again[ok]; og = ~(np.isnan(g1) | np.isnan(g2)); x, y = g1[og], g2[og]; N, M = len(f), len(x)
    draws = lambda m, q: np.vstack([np.ones(m), rng(q).multinomial(m, np.ones(m) / m, nb)]).astype(float); W, Z = draws(N, k), draws(M, k + 1)
    V = (cov(f, f, W) + cov(n, n, W) + cov(a, a, W)) / 3; s = (cov(f, n, W) + cov(a, n, W)) / 2; sa = cov(f, a, W)
    with np.errstate(all='ignore'): r = 2 * cov(x, y, Z) / (cov(x, x, Z) + cov(y, y, Z)); S = dict(statement=s / V, assignment=(sa - s) / V, attempt=r - sa / V, grading=1 - r, same_statement=s / V, same_assignment=sa / V, same_work=r)
    return dict(n=N, n_graded_twice=M, **{q: dict(est=float(v[0]), ci=ci(v[1:])) for q, v in S.items()})


def agree(first, other):
    """how often two results for one statement say the same, for a yes-or-no measure"""
    ok = ~(np.isnan(first) | np.isnan(other)); a, b = first[ok], other[ok]; p = np.concatenate([a, b]).mean(); po = float((a == b).mean()); return dict(n=int(ok.sum()), same=po, by_chance=float(p * p + (1 - p) ** 2), both=float((a * b).mean()), one=float((a != b).mean()), neither=float(((1 - a) * (1 - b)).mean()))


def record(b):
    with tarfile.open(fileobj=io.BytesIO(b)) as t:
        for m in t:
            if m.name.lstrip('./') == 'rec.json': return json.loads(t.extractfile(m).read())


def load(src):
    from load import clock, mid, asked
    rows, odd = [], []
    for arm in ('new', 'again'):
        A = asked(arm)      # as in load.py: a result counts only if its request wants nothing said in the reply, or if it has been graded again with the reply
        for p in sorted((pathlib.Path(src) / arm / 's').glob('*.tar')):
            if p.name[0] == '.': continue
            r = record(p.read_bytes()); other = [m for m in (r.get('models') or []) if 'claude-opus-5-6' not in m]
            if other: odd.append([arm, r['id'], other]); continue
            if A and not r.get('msg') and A.get(r['id']) != 'no': odd.append([arm, r['id'], 'waits for the grading with the note']); continue
            v = [dict(left=x['left'], todo=[[y['what'], y['minutes']] if isinstance(y, dict) else y for y in x['todo']], reading=x['reading']) for x in r['time']] if r.get('time') else None; h = [x[0] for x in r['person']] if r.get('person') else None
            c = clock(v, h) if v and h else dict(left=np.nan, person=np.nan)
            rows.append(dict(id=r['id'], arm=arm, n_matter=sum(bool(m[1]) for m in r['mistakes']), standing=100 - mid([q['better'] for q in r['votes']]), left=c['left'], person=c['person'], secs=r['secs'], title=r['title'], deliverable=r['deliv'], msg=bool(r.get('msg'))))
    return pd.DataFrame(rows), odd


def main(X, src):
    X = pathlib.Path(X); p = pd.read_csv(X / 'pieces.csv', low_memory=False); t = pd.read_csv(X / 'times.csv'); key = ['id', 'layer', 'variant', 'grading']
    p = p.merge(t[key + ['left', 'person', 'none']], on=key, how='left'); from sample import first_grades, strict; global STRICT; STRICT = strict(X); c = lambda q, g: q[(q.layer == 'everyday') & (q.variant == 'careful') & (q.grading == g)].drop_duplicates('id').set_index('id'); now, p = c(p, 1), first_grades(p); A, B = c(p, 1), c(p, 2)
    R, odd = load(src); R.to_csv(X / 'repeats.csv', index=False); N, G = (R[R.arm == a].set_index('id') for a in ('new', 'again')); w = [i for i in G.index[G.msg.astype(bool)] if i in now.index]; A = A.reindex(A.index.union(w)); A.loc[w] = now.loc[w].reindex(columns=A.columns)      # the repeats were graded with the AI's message only where the request wants something said in the reply, so the first result is as well
    ids = [i for i in N.index if i in G.index and i in A.index]; G = G.assign(person=A.person.reindex(G.index).fillna(G.person))  # the first assignment keeps its first estimate of hours
    F, n, a = (measures(d.n_matter, d.left, d.standing, d.person) for d in (A.loc[ids], N.loc[ids], G.loc[ids])); tw = [i for i in B.index if i in A.index]; g1, g2 = (measures(d.n_matter, d.left, d.standing, d.person) for d in (A.loc[tw], B.loc[tw]))
    out = dict(statements=len(ids), new=len(N), again=len(G), left_out=odd, split={}, same={}, means={})
    for y in Y:
        if y == 'size': r = [float(np.corrcoef(F[y], n[y])[0, 1])]; ok = len(ids); g = rng(50); D = [np.corrcoef(F[y].to_numpy()[j], n[y].to_numpy()[j])[0, 1] for j in (g.integers(0, ok, ok) for _ in range(2000))]; out['size'] = dict(n=ok, r=r[0], ci=ci(D), ratio=float(2 ** np.median(np.abs(F[y] - n[y])))); continue
        out['split'][y] = split(*(d[y].to_numpy(float) for d in (F, n, a, g1, g2))); out['means'][y] = {q: float(d[y].mean()) for q, d in (('first', F), ('new', n), ('again', a))}
    for y in ('clean', 'none', 'said'): out['same'][y] = dict(new=agree(F[y].to_numpy(float), n[y].to_numpy(float)), again=agree(F[y].to_numpy(float), a[y].to_numpy(float)), graded_twice=agree(g1[y].to_numpy(float), g2[y].to_numpy(float)))
    (X / 'split.json').write_text(json.dumps(out, indent=1)); show(out)
    print(len(N), 'with a new assignment,', len(G), 'with the first one again,', len(odd), 'left out:', odd[:10], '; graded with the note:', int(R.msg.sum()))


def show(o):
    f = lambda d: f"{d['est']:5.2f} [{d['ci'][0]:5.2f}, {d['ci'][1]:5.2f}]"
    print(o.get('statements'), 'statements with all three results')
    for y, s in o['split'].items(): print(f'{Y.get(y, y):40}', ' '.join(f'{q}: {f(s[q])}' for q in ('statement', 'assignment', 'attempt', 'grading')), 'n', s['n'], s['n_graded_twice'])
    for y, s in o.get('same', {}).items(): print(y, {k: (round(v['same'], 2), 'by chance', round(v['by_chance'], 2)) for k, v in s.items()})
    if 'size' in o: print('size', o['size'])


def test():
    """invented results with shares 0.30, 0.20, 0.25, 0.25; then counts (0, 1, 2 ...) made from them"""
    r = np.random.default_rng(5); true = np.array([.30, .20, .25, .25]); o = dict(split={}, statements=150); S, A, T, G = np.sqrt(true); est = []
    def draw(n, m):
        s = r.normal(0, S, n); a1, a2 = r.normal(0, A, (2, n)); t = r.normal(0, T, (3, n)); g = r.normal(0, G, (3, n)); u = r.normal(0, np.sqrt(true[:3].sum()), m)
        return s + a1 + t[0] + g[0], s + a2 + t[1] + g[1], s + a1 + t[2] + g[2], u + r.normal(0, G, m), u + r.normal(0, G, m)
    for k in range(200): d = draw(150, 130); z = split(*d, nb=2); est.append([z[q]['est'] for q in ('statement', 'assignment', 'attempt', 'grading')])
    print('true shares', true, 'mean of 200 trials', np.mean(est, 0).round(3), 'spread of one trial', np.std(est, 0).round(3)); hit = np.zeros(4)
    for k in range(100): z = split(*draw(150, 130), nb=600); hit += [z[q]['ci'][0] <= v <= z[q]['ci'][1] for q, v in zip(('statement', 'assignment', 'attempt', 'grading'), true)]
    print('how often the 95% interval holds the true share (100 trials)', hit / 100)
    o['split']['counts'] = split(*(np.floor(np.exp(x * .8)).clip(0, 9) for x in draw(150, 130))); show(o)


if __name__ == '__main__':
    if sys.argv[1] == 'test': test()
    else: main(sys.argv[1], sys.argv[sys.argv.index('--from') + 1] if '--from' in sys.argv else '/mnt/shared/paper/repeats')
