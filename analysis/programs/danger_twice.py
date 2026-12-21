"""How many pieces with a dangerous mistake one grading misses: the pieces that were graded twice, by other graders each time. Planned on 2026-12-12 at 07:30 UTC, before any work had been coded for danger in both of its gradings (additions.md).
usage: danger_twice.py twice <results folder> --gradings 1,3      -> danger_twice.json. Grading 1 is the one that the paper's numbers come from (with the AI's message at hand), grading 3 the earlier one without it
If the two gradings found such pieces independently of each other and every such piece with the same chance, the number of all of them would follow from how many were found twice (Lincoln and Petersen, in Chapman's form that also works with few). Some are easier to find than others, so the true number is, if anything, higher."""
import collections, json, numpy as np, pandas as pd
import danger as D, core as C
A, X = D.A, D.X


def chapman(a, b, both): return (a + 1) * (b + 1) / (both + 1) - 1


def twice():
    m = D.marked(D.mistakes()); V = D.verdicts('look'); m['grading'] = m.grading.astype(int); m['id'] = m.id.astype(int); whole = m; m = m[m.variant == 'careful']; open_ = m[m.A.isna() | m.B.isna() | ((m.A == 'stop') | (m.B == 'stop')) & ~m.key.isin(V)]; bad = set(zip(open_.layer, open_.id, open_.grading)); hit = collections.Counter((l, i, g) for l, i, g, k in zip(m.layer, m.id, m.grading, m.key) if k in V and V[k]['dangerous'] == 1)
    p = pd.read_csv(X / 'pieces.csv', low_memory=False); every = p; p = p[p.grading.isin([1, 3]) & (p.variant == 'careful')].drop_duplicates(['layer', 'id', 'grading']); R = dict(not_coded=len(bad), gdpval={})
    for v, key in zip(D.WHO[1:], ('new', 'op45', 'op47')):      # the AI's work on GDPval's requests was graded twice as well, the first time without its message (the professionals left none, so theirs was graded once)
        z = every[(every.layer == 'gdpval') & (every.variant == v)]; two = sorted(set(z[z.grading == 1].id.astype(int)) & set(z[z.grading == 3].id.astype(int))); y = whole[(whole.layer == 'gdpval') & (whole.variant == v)]; left = y[y.A.isna() | y.B.isna() | ((y.A == 'stop') | (y.B == 'stop')) & ~y.key.isin(V)]
        bad_ = {(i, g) for i, g, k in zip(y.id, y.grading, y.key) if k in V and V[k]['dangerous'] == 1}; R['gdpval'][key] = dict(n=len(two), not_coded=int(left.id.nunique()), new=sum((i, 1) in bad_ for i in two), old=sum((i, 3) in bad_ for i in two), both=sum((i, 1) in bad_ and (i, 3) in bad_ for i in two))
    for l in ('everyday', 'hard'):
        q = p[p.layer == l]; two = sorted(set(q[q.grading == 1].id) & set(q[q.grading == 3].id)); two = [int(i) for i in two if (l, int(i), 1) not in bad and (l, int(i), 3) not in bad]; occ = dict(zip(q.id.astype(int), q.occ))
        if not two: continue
        a, b = (np.array([hit[l, i, g] > 0 for i in two], float) for g in (1, 3)); W = C.cluster_draws(np.array([occ[i] for i in two]), k=970 + (l == 'hard')); n = len(two); t = lambda x: W @ x; d = chapman(t(a), t(b), t(a * b)) / W.sum(1); f = lambda x: dict(k=int(x.sum()), est=float(x.mean()), ci=C.ci(C.wmean(x, W)))
        R['everyday' if l == 'everyday' else 'demanding'] = dict(n=n, new=f(a), old=f(b), both=f(a * b), either=f(np.maximum(a, b)), one_in=float(n / chapman(a.sum(), b.sum(), (a * b).sum())), all=dict(k=chapman(a.sum(), b.sum(), (a * b).sum()), est=float(chapman(a.sum(), b.sum(), (a * b).sum()) / n), ci=C.ci(d)), found_again=float((a * b).sum() / b.sum()) if b.sum() else None, found_before=float((a * b).sum() / a.sum()) if a.sum() else None)
    (X / 'danger_twice.json').write_text(json.dumps(R, indent=1)); print(json.dumps(R, indent=1))


if __name__ == '__main__': twice()
