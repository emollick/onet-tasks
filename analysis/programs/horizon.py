"""How long can a task be before half of the work comes back with a mistake, and are the tasks that trouble people the ones that trouble the AI? Both questions are exploratory: they were asked after the grades of the first pass had been read, and this program was written after a first look at both answers (additions of 07:40 UTC).
usage: horizon.py <results folder> -> horizon.json
half      the hours of a professional's work at which half (and four in five) of the pieces come back without a mistake that matters, from a logistic regression on log2(hours), which is how METR measures AI. For everyday and demanding work, for each kind of everyday work (with its own slope, and with one slope for all kinds), and for each worker on GDPval's requests. 'nothing': the same for work with nothing left to do, by our graders and, if onejob_tasks.csv is there, by the pairs of outside judges on the same tasks.
together  across GDPval's requests that have all four pieces: the rank correlation between two workers' numbers of mistakes that matter, as it is and with the hours held constant. For scale, the same two figures for everyday pieces that were graded twice: noise in the grading alone keeps a correlation below these.
Intervals: occupations (O*NET) or requests (GDPval) drawn again, 2,000 times. 'beyond' marks an estimate outside the middle 90% of the hours in its group. 'curve' is for the figure: the fitted share with its interval, and the share seen in bins of the hours."""
import itertools, json, pathlib, sys, numpy as np, pandas as pd, core as C, sample as S
from scipy import stats
NB = 2000; KINDS = ('record', 'calc', 'write', 'judge', 'plan', 'draw'); WHO = {S.PEOPLE: 'professional', S.ML: 'new', S.O45: 'o45', S.O47: 'o47'}


def newton(X, y, W, it=100):
    """weighted logistic regression for many sets of weights at once, on centred columns and with steps that are halved until the fit improves; a small ridge keeps separated samples finite"""
    b = np.zeros((len(W), X.shape[1])); R = 1e-4
    def loss(b): e = b @ X.T; return (W * (np.logaddexp(0, e) - y * e)).sum(1) + R / 2 * (b ** 2).sum(1)
    f = loss(b)
    for _ in range(it):
        m = 1 / (1 + np.exp(-np.clip(b @ X.T, -30, 30))); g = np.einsum('bn,nk->bk', W * (y - m), X) - R * b; H = np.einsum('bn,nj,nk->bjk', W * m * (1 - m), X, X) + R * np.eye(X.shape[1]); s = np.linalg.solve(H, g[:, :, None])[:, :, 0]; k = np.ones(len(W))
        for _ in range(30):
            z = loss(b + k[:, None] * s); bad = z > f + 1e-10
            if not bad.any(): break
            k = np.where(bad, k / 2, k)
        b = b + k[:, None] * s; f = loss(b)
        if np.abs(k[:, None] * s).max() < 1e-8: break
    return b


def q(d, lv=.95):
    """quantiles that may be infinite"""
    d = np.sort(np.asarray(d, float)); n = len(d); return [float(d[int(round((1 - lv) / 2 * (n - 1)))]), float(d[int(round((1 + lv) / 2 * (n - 1)))])]


def at(a, s, p):
    """hours at which the curve passes p; never, if the share does not fall with the hours"""
    with np.errstate(over='ignore', divide='ignore', invalid='ignore'): h = np.where(s < 0, (np.log(p / (1 - p)) - a) / np.where(s < 0, s, -1), np.inf); return 2 ** np.minimum(h, 1000)


def half(hours, y, groups, k, edges=None):
    hours, y = np.asarray(hours, float), np.asarray(y, float); x = np.log2(hours); c = x.mean(); X = np.c_[np.ones(len(x)), x - c]; W = C.cluster_draws(groups, nb=NB, k=k).astype(float); b, B = newton(X, y, np.ones((1, len(x)))), newton(X, y, W); (b, B) = (np.c_[z[:, 0] - c * z[:, 1], z[:, 1]] for z in (b, B)); b = b[0]; lo, hi = np.quantile(hours, [.05, .95]); r = dict(n=len(y), clean=int(y.sum()), share=float(y.mean()), slope=float(b[1]), slope_ci=C.ci(B[:, 1]), hours_low=float(lo), hours_high=float(hi))
    for p, n in ((.5, 'half'), (.8, 'four_in_five')): e = float(at(b[0], b[1], p)); r[n] = dict(est=e, ci=q(at(B[:, 0], B[:, 1], p)), beyond=bool(not lo <= e <= hi))
    if edges: g = np.geomspace(hours.min(), hours.max(), 41); s = lambda z: 1 / (1 + np.exp(-np.clip(z, -50, 50))); D = s(B @ np.c_[np.ones(41), np.log2(g)].T); w = np.digitize(hours, edges); r['curve'] = dict(hours=g.tolist(), share=s(b[0] + b[1] * np.log2(g)).tolist(), low=np.quantile(D, .025, 0).tolist(), high=np.quantile(D, .975, 0).tolist(), seen=[dict(n=int((w == i).sum()), hours=float(np.exp(np.log(hours[w == i]).mean())), share=float(y[w == i].mean())) for i in np.unique(w)])
    return r


def one_slope(E, k):
    """a level for each kind and the same slope for all of them"""
    x = np.log2(E.person.to_numpy(float)); X = np.c_[[(E.kind == i).to_numpy(float) for i in KINDS]].T; c = x.mean(); X = np.c_[X, x - c]; y = E.clean.to_numpy(float); W = C.cluster_draws(E.occ, nb=NB, k=k).astype(float); b, B = newton(X, y, np.ones((1, len(y)))), newton(X, y, W); (b, B) = (np.c_[z[:, :-1] - c * z[:, -1:], z[:, -1]] for z in (b, B)); b = b[0]; H = {i: at(B[:, j], B[:, -1], .5) for j, i in enumerate(KINDS)}; e = {i: float(at(b[j], b[-1], .5)) for j, i in enumerate(KINDS)}
    r = {i: dict(n=int((E.kind == i).sum()), half=dict(est=e[i], ci=q(H[i]), beyond=bool(not E[E.kind == i].person.quantile(.05) <= e[i] <= E[E.kind == i].person.quantile(.95)))) for i in KINDS}; t = H['calc'] / H['write']; return dict(kinds=r, slope=float(b[-1]), slope_ci=C.ci(B[:, -1]), calc_over_write=dict(est=e['calc'] / e['write'], ci=q(t)))


def partial(a, b, c): (x, y, z) = (stats.rankdata(v) for v in (a, b, c)); R = np.corrcoef([x, y, z]); return (R[0, 1] - R[0, 2] * R[1, 2]) / np.sqrt((1 - R[0, 2] ** 2) * (1 - R[1, 2] ** 2))


def main(folder):
    X = pathlib.Path(folder); d = S.Data(X); R = {}; H = R['half'] = {}; E = d.E[d.E.person.notna()].copy(); Q = d.Q[d.Q.person.notna()].copy(); E['clean'], Q['clean'] = (E.n_matter == 0).astype(float), (Q.n_matter == 0).astype(float)
    H['everyday'] = half(E.person, E.clean, E.occ, 81, (4, 6, 8, 12, 16, 24)); H['hard'] = half(Q.person, Q.clean, Q.occ, 82); H['kinds'] = {k: half(g.person, g.clean, g.occ, 83) for k in KINDS if len(g := E[E.kind == k]) >= 20}; H['one_slope'] = one_slope(E[E.kind.isin(KINDS)], 84); H['gdpval'] = {WHO[v]: half(g.person, g.n_matter == 0, g.index, 85, (1.5, 2.5, 3.5, 5, 8)) for v, g in ((v, g[g.person.notna()]) for v, g in d.G.items()) if len(g)}; N = H['nothing'] = {'ours': half(E.person, E.none, E.occ, 86)}; f = X / 'onejob_tasks.csv'
    if f.exists(): T = pd.read_csv(f); N |= {'n': len(T), 'ours_same': half(T.person, T.ours_nothing, T.occ, 87), 'pair': half(T.person, T.two_nothing, T.occ, 87)}
    G = pd.DataFrame({WHO[v]: g.n_matter for v, g in d.G.items()}).dropna(); h = d.G[S.PEOPLE].person.reindex(G.index); ok = h.notna(); G, h = G[ok], h[ok].to_numpy(float); P = R['together'] = dict(n=len(G), mean={k: float(G[k].mean()) for k in G}, with_hours={}, pairs={}); ix = C.rng(88).integers(0, len(G), (NB, len(G))); A = {k: G[k].to_numpy(float) for k in G}; P['with_hours'] = {k: dict(est=C.spearman(A[k], h), ci=C.ci([C.spearman(A[k][i], h[i]) for i in ix])) for k in A}
    for a, b in itertools.combinations(sorted(A), 2): P['pairs'][f'{a} {b}'] = dict(raw=dict(est=C.spearman(A[a], A[b]), ci=C.ci([C.spearman(A[a][i], A[b][i]) for i in ix])), same_size=dict(est=float(partial(A[a], A[b], h)), ci=C.ci([partial(A[a][i], A[b][i], h[i]) for i in ix])))
    t = d.twice('everyday'); t = t[t.person1.notna()]; P['same piece graded twice'] = dict(n=len(t), raw=C.spearman(t.n_matter1, t.n_matter2), same_size=float(partial(t.n_matter1, t.n_matter2, t.person1)))
    dif = lambda a, b: dict(est=P['pairs'][a]['same_size']['est'] - P['pairs'][b]['same_size']['est'], ci=C.ci([partial(*(A[k][i] for k in a.split()), h[i]) - partial(*(A[k][i] for k in b.split()), h[i]) for i in ix])); P['older minus new'] = {o: dif(f'{o} professional', 'new professional') for o in ('o45', 'o47')}; json.dump(R, open(X / 'horizon.json', 'w'), indent=1); return R


def test():
    """made-up data with a known answer"""
    r = np.random.default_rng(5); n = 4000; h = 2 ** r.uniform(1, 5, n); y = (r.random(n) < 1 / (1 + np.exp(-(4. - 1.2 * np.log2(h))))).astype(float); x = half(h, y, np.arange(n) // 2, 1); print('half of them at', round(2 ** (4 / 1.2), 2), 'found', round(x['half']['est'], 2), [round(v, 2) for v in x['half']['ci']])
    h = 2 ** r.uniform(0, 4, 4000); u = r.normal(size=4000); a, b = r.poisson(.5 * h), r.poisson(.5 * h); print('two counts that share only the size: ranks', round(C.spearman(a, b), 2), 'at equal size', round(float(partial(a, b, h)), 2)); a, b = r.poisson(.5 * h * np.exp(u)), r.poisson(.5 * h * np.exp(u)); print('two that share more: ranks', round(C.spearman(a, b), 2), 'at equal size', round(float(partial(a, b, h)), 2))


if __name__ == '__main__':
    if sys.argv[1] == 'test': test(); sys.exit()
    R = main(sys.argv[1]); g = lambda x: f'{x:.1f}' if x < 1000 else 'never'; f = lambda v: ' to '.join(map(g, v))
    for k, v in (('everyday', R['half']['everyday']), ('demanding', R['half']['hard']), *R['half']['kinds'].items(), *R['half']['gdpval'].items(), *((f'nothing left, {a}', b) for a, b in R['half']['nothing'].items() if a != 'n')): print(f"{k:24} n {v['n']:4} share {v['share']:.2f}  half at {g(v['half']['est'])} h ({f(v['half']['ci'])}){' beyond' if v['half']['beyond'] else ''}  four in five at {g(v['four_in_five']['est'])} h ({f(v['four_in_five']['ci'])}){' beyond' if v['four_in_five']['beyond'] else ''}  hours {v['hours_low']:.1f} to {v['hours_high']:.1f}")
    print('one slope', json.dumps(R['half']['one_slope'])[:1500]); P = R['together']; print(P['n'], P['mean'], P['with_hours'], P['same piece graded twice'])
    for k, v in P['pairs'].items(): print(f'{k:20}', {a: (round(b['est'], 2), [round(x, 2) for x in b['ci']]) for a, b in v.items()})
    print(P['older minus new'])
