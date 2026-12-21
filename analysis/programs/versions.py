"""Exploratory, decided on 2026-12-11 at 23:15 UTC, when the demanding round was complete: what does the everyday version of a task tell about its demanding version? usage: versions.py <results folder> [out.json] [--without <earlier results folder, or a JSON list of ids>] -> versions.json; with --without only the demanding assignments that are not in the earlier folder or list
carry   the demanding version among tasks whose everyday version passed and among the others, how often both give the same answer and how often they would by chance, for "nothing left to do" and "no mistake that matters"; also with the size of both versions held fixed
rank    rank correlations of the two versions (mistakes, place, share of the hours left), raw and with both sizes held fixed
kind    the two versions by kind of work, for the tasks that stay in the same kind, and how many do
family  the two versions by job family
mix     what goes wrong in each kind of work, in both versions; write_calc: documents against calculations at the same size and preparation, in both versions
power   how mistakes grow with the hours when both versions are put together, and whether the demanding version has more mistakes than its size explains
Intervals come from a bootstrap over occupations, as everywhere else."""
import json, pathlib, sys, numpy as np, pandas as pd, core as C, sample as S
old = pathlib.Path(sys.argv[sys.argv.index('--without') + 1]) if '--without' in sys.argv else None; a_ = sys.argv[1:] if old is None else sys.argv[1:sys.argv.index('--without')]
X = pathlib.Path(a_[0]); out = pathlib.Path(a_[1]) if len(a_) > 1 else X / 'versions.json'; d = S.Data(X); E, Q = d.E, d.Q; R = {}
if old: h = [int(i) for i in json.loads(old.read_text())] if old.suffix == '.json' else (lambda t: t[(t.layer == 'hard') & (t.grading == 1)].id)(pd.read_csv(old / 'pieces.csv')); Q = Q[~Q.id.isin(h)].copy()
b = Q.merge(E, on='id', suffixes=('_h', '_e')); b['clean_h'], b['clean_e'] = 1 - b.matter_h, 1 - b.matter_e; b['occ'] = b.occ_h; W = C.cluster_draws(b.occ, k=61); R['n'] = len(b); R['occupations'] = int(b.occ.nunique())


def carry(y):
    h, e = b[y + '_h'].to_numpy(float), b[y + '_e'].to_numpy(float); f = lambda w: (w @ (h * e) / (w @ e), w @ (h * (1 - e)) / (w @ (1 - e)), w @ ((h == e).astype(float)) / w.sum(), w @ h / w.sum(), w @ e / w.sum())
    a, n, same, mh, me = f(np.ones(len(b))); B = np.array([f(w) for w in W]); by = lambda m1, m2: m1 * m2 + (1 - m1) * (1 - m2)
    z = np.c_[np.ones(len(b)), e, b.lp_h, b.lp_e]; q, V, df = C.ols(h, z, b.occ)
    return dict(if_passed=dict(est=float(a), ci=C.ci(B[:, 0]), n=int(e.sum())), if_not=dict(est=float(n), ci=C.ci(B[:, 1]), n=int((1 - e).sum())), difference=dict(est=float(a - n), ci=C.ci(B[:, 0] - B[:, 1])), same=float(same), by_chance=float(by(mh, me)), same_ci=C.ci(B[:, 2]), kappa=C.kappa(h, e), demanding=float(mh), everyday=float(me), given_size=C.contrast(q, V, df, [0, 1, 0, 0]),
                both=float((h * e).mean()), only_everyday=float(((1 - h) * e).mean()), only_demanding=float((h * (1 - e)).mean()), neither=float(((1 - h) * (1 - e)).mean()))


R['carry'] = {'nothing': carry('none'), 'clean': carry('clean')}


def part(a, c, *given):
    r = lambda v: pd.Series(np.asarray(v, float)).rank().to_numpy(); Z = np.c_[(np.ones(len(a)), *map(r, given))]; res = lambda u: u - Z @ np.linalg.lstsq(Z, u, rcond=None)[0]; return float(np.corrcoef(res(r(a)), res(r(c)))[0, 1])


def rank(y):
    h, e, lh, le = (b[k].to_numpy(float) for k in (y + '_h', y + '_e', 'lp_h', 'lp_e')); return dict(raw=dict(est=C.spearman(h, e), ci=C.ci(C.pair_boot(C.spearman, h, e, k=62))), same_size=dict(est=part(h, e, lh, le), ci=C.ci(C.pair_boot(part, h, e, lh, le, k=63))))


R['rank'] = {k: rank(v) for k, v in (('n_matter', 'n_matter'), ('better', 'worse'), ('share_left', 'share_left'))}


def both(g): return dict(n=len(g), none_everyday=float(g.none_e.mean()), none_hard=float(g.none_h.mean()), clean_everyday=float(g.clean_e.mean()), clean_hard=float(g.clean_h.mean()), n_matter_everyday=float(g.n_matter_e.mean()), n_matter_hard=float(g.n_matter_h.mean()), worse_everyday=float(g.worse_e.mean()), worse_hard=float(g.worse_h.mean()), hours_everyday=float(g.person_e.median()), hours_hard=float(g.person_h.median()))


same = b[b.kind_h == b.kind_e]; R['kind'] = dict(same_kind=float((b.kind_h == b.kind_e).mean()), kinds={k: both(g) for k, g in same.groupby('kind_e')}, everyday_mix=b.kind_e.value_counts(normalize=True).to_dict(), demanding_mix=b.kind_h.value_counts(normalize=True).to_dict())
R['family'] = {k: both(g) for k, g in b.groupby('fam_e')}; big = {k: v for k, v in R['family'].items() if v['n'] >= 20}; w = list(big.values())
R['family_rank'] = {m: dict(families=len(w), rho=C.spearman([v[f'{m}_everyday'] for v in w], [v[f'{m}_hard'] for v in w]), ci=C.ci(C.pair_boot(C.spearman, np.array([v[f'{m}_everyday'] for v in w]), np.array([v[f'{m}_hard'] for v in w]), k=64))) for m in ('none', 'n_matter')}


def poisson(y, Z, groups):
    q = np.r_[np.log(y.mean()), np.zeros(Z.shape[1] - 1)]
    for _ in range(80): m = np.exp(Z @ q); q = q + np.linalg.solve((Z * m[:, None]).T @ Z, Z.T @ (y - m))
    m = np.exp(Z @ q); Bi = np.linalg.inv((Z * m[:, None]).T @ Z); u, ix = np.unique(np.asarray(groups), return_inverse=True); U = np.zeros((len(u), Z.shape[1])); np.add.at(U, ix, Z * (y - m)[:, None]); V = Bi @ U.T @ U @ Bi * len(u) / (len(u) - 1); return q, np.sqrt(np.diag(V))


a = pd.concat([E.assign(hard=0.), Q.assign(hard=1.)]); Z = np.c_[np.ones(len(a)), np.log(a.person.to_numpy(float)), a.hard]; q, se = poisson(a.n_matter.to_numpy(float), Z, a.occ)
R['power'] = dict(n=len(a), power=float(q[1]), power_ci=[float(q[1] - 1.96 * se[1]), float(q[1] + 1.96 * se[1])], times_same_size=float(np.exp(q[2])), times_ci=[float(np.exp(q[2] - 1.96 * se[2])), float(np.exp(q[2] + 1.96 * se[2]))])
# what goes wrong in each kind of work, in both versions (as in more.py: mix_by_kind)
def mix(layer, f):
    m = d.M[(d.M.grading == 1) & (d.M.layer == layer) & (d.M.variant == 'careful') & (d.M.matters == 1) & d.M.id.isin(f.id)].merge(f[['id', 'kind']].rename(columns={'kind': 'work'}), on='id'); size = f.kind.value_counts(); o = {}
    for w, g in list(m.groupby('work')) + [('all', m)]: n = len(f) if w == 'all' else int(size[w]); o[w] = dict(pieces=n, total=len(g), share={k: float(v) for k, v in g.kind.value_counts(normalize=True).items()}, per100={k: float(100 * v / n) for k, v in g.kind.value_counts().items()})
    return o


R['mix'] = {'everyday': mix('everyday', E), 'hard': mix('hard', Q)}
# calculations against written documents at the same size and preparation, in both versions
f = a[a.kind.isin(['write', 'calc']) & a.zone.notna()]; o = np.ones(len(f)); wr = (f.kind == 'write').to_numpy(float); hd = f.hard.to_numpy(float); R['write_calc'] = {}
for y in ('n_matter', 'none', 'matter'):
    q, V, df = C.ols(f[y], np.c_[o, wr, hd, wr * hd, f.lp, f.zone], f.occ); R['write_calc'][y] = dict(everyday=C.contrast(q, V, df, [0, 1, 0, 0, 0, 0]), hard=C.contrast(q, V, df, [0, 1, 0, 1, 0, 0]), change=C.contrast(q, V, df, [0, 0, 0, 1, 0, 0]))
over = lambda f, lo, hi: f[(f.person >= lo) & (f.person <= hi)]; R['same_hours'] = {f'{lo} to {hi}': {n: dict(n=len(g), n_matter=float(g.n_matter.mean()), none=float(g.none.mean()), clean=float(1 - g.matter.mean()), hours=float(g.person.median())) for n, g in (('everyday', over(E, lo, hi)), ('hard', over(Q, lo, hi)))} for lo, hi in ((12, 16), (12, 20), (16, 24), (24, 40))}
out.write_text(json.dumps(R, indent=1)); print('wrote', out, len(b), 'tasks in both versions')
