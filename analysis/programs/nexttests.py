"""The tests that were fixed on 2026-12-12 at 01:16 UTC (log, entry of that time), before any of the 4,432 further demanding assignments was finished.
usage: nexttests.py <results folder> [--first <JSON list of ids>] [--out file] [--quick] [--no-prefix]      reads the tables of load.py and kinds.csv, writes nexttests.json and prints which tests held
In the tables grading 1 is the grading with the AI's message at hand, and grading 3 is the first one of the same piece, without it.
first round: the 895 tasks in data/first_round.json. new: the demanding assignments for all other tasks.
A   the plan's predictions 3, 4, 5, 7 and 8 on the new assignments alone, for standing and for time saved, each family with Holm's correction; and prediction 6 on all tasks with both versions and on the new ones alone (bootstrap over statements, as in the plan)
B1  at the same number of hours demanding assignments have more mistakes that matter: Poisson regression of their number on log hours and a mark for demanding, everyday and new demanding assignments together; the factor's interval lies above 1
B2  Cohen's kappa between the two versions of a task for "nothing left to do" is below 0.2
B3  records and forms have the largest share with nothing left and the fewest mistakes that matter of the kinds with at least 20 new assignments
B4  documents minus calculations in the share with nothing left, at the same size (log2 hours) and preparation (job zone): the gap is smaller in demanding than in everyday work, and the interval of the difference lies above 0
B5  demanding minus everyday version in the number of 100 professionals who would do better: the upper end of the interval is below 1
B6  the power with which mistakes that matter grow with the hours among the new assignments: the interval lies below 1
B7  the share without a mistake that matters is below one half in every kind with at least 20 new assignments
B8  the share with nothing left among the new assignments is within 5 points of the share in the first round
C1  job family and occupation together account for less than 25% of the variance of log(1 + mistakes that matter) among all demanding assignments that is not grading noise (REML, bootstrap over occupations, upper end below 25%). Noise: pieces of demanding work graded twice, with the message and without
C2  across occupations with at least five tasks in both versions, the rank correlation of the average number of mistakes that matter: the interval lies above 0. Also with the occupation's tasks split in halves, so that the two averages rest on different tasks
D   the everyday work whose request wants nothing said in the reply, without the 150 pieces of the check of 2026-12-11: with the message minus without
D1  the share with nothing left falls, and the interval leaves out 0          D2  the number of mistakes that matter rises, and the interval leaves out 0
D3  with the message at hand, in all everyday work: (a) records and forms have the fewest and written documents the most mistakes that matter of the seven kinds, and each of the two differs from the other kinds together with an interval that leaves out 0; (b) documents have nothing left less often than calculations, and more mistakes, at the same size and preparation; (c) more hours, more mistakes; (d) family and occupation together below 25% of what is not grading noise, for standing and for log(1 + mistakes that matter), upper end of the interval. Noise: the pieces graded twice without the message
Intervals are 95% and come from a bootstrap over occupations or, in regressions, from standard errors clustered by occupation.
If the demanding round is stopped early, the new assignments count up to the last position of the order before which 99% of them are finished (the plan's rule)."""
import argparse, json, os, pathlib, warnings, numpy as np, pandas as pd, core as C, sample as S
warnings.filterwarnings('ignore'); HERE = pathlib.Path(__file__).resolve().parent; KINDS = ('calc', 'code', 'draw', 'judge', 'plan', 'record', 'write')


def poisson(y, Z, groups):
    """coefficients and clustered standard errors"""
    y, Z = np.asarray(y, float), np.asarray(Z, float); q = np.r_[np.log(y.mean()), np.zeros(Z.shape[1] - 1)]
    for _ in range(80): m = np.exp(Z @ q); q = q + np.linalg.solve((Z * m[:, None]).T @ Z, Z.T @ (y - m))
    m = np.exp(Z @ q); B = np.linalg.inv((Z * m[:, None]).T @ Z); u, ix = np.unique(np.asarray(groups), return_inverse=True); U = np.zeros((len(u), Z.shape[1])); np.add.at(U, ix, Z * (y - m)[:, None]); V = B @ U.T @ U @ B * len(u) / (len(u) - 1); return q, np.sqrt(np.diag(V))


class Tests:
    def __init__(s, folder, first, quick=False, noask=None, check=None, prefix=True):
        s.nb = 400 if quick else C.NB; C.NB = s.nb; s.X = pathlib.Path(folder); s.d = S.Data(s.X); s.E, s.Q = (f[f.saved.notna()].copy() for f in (s.d.E, s.d.Q)); s.first = {int(i) for i in first}; s.N = s.Q[~s.Q.id.isin(s.first)].copy(); s.O = s.Q[s.Q.id.isin(s.first)].copy(); s.p = s.d.p; s.cut = None
        order = [int(i) for i in S.ORDER if int(i) not in s.first]; have = set(s.d.Q.id); done = np.array([i in have for i in order]); f = np.cumsum(done) / np.arange(1, len(done) + 1)
        if prefix and done.mean() < .99 and (f >= .99).any(): s.cut = int(np.flatnonzero(f >= .99).max() + 1); s.N = s.N[s.N.id.isin(order[:s.cut])].copy(); s.Q = pd.concat([s.O, s.N])      # the demanding round was stopped early: the plan's rule for an unfinished run
        s.noask, s.check = noask, check; s.Y = pd.read_csv(HERE / 'ext/occ_external.csv'); s.R = dict(n=dict(everyday=len(s.E), demanding=len(s.Q), new=len(s.N), first=len(s.O), new_occupations=int(s.N.occ.nunique()), occupations=int(s.Q.occ.nunique()), nb=s.nb, finished_of_new=float(done.mean()), cut=s.cut, without_message={n: int((f.msg != 1).sum()) if 'msg' in f else None for n, f in (('everyday', s.E), ('demanding', s.Q))})); s.held = {}

    # ---- pairs of gradings of the same piece
    def two(s, layer, a, b):
        """careful pieces with gradings a and b, one row each"""
        f = lambda g: s.p[(s.p.layer == layer) & (s.p.variant == 'careful') & (s.p.grading == g)].drop_duplicates('id'); return f(a).merge(f(b), on='id', suffixes=('_a', '_b'))

    def noise(s, layer, col):
        """variance of a single grading. everyday: both gradings without the message (codes 1 and 2, or 3 and 4 when the piece was graded again with it). demanding: those, and the first grading against the one with the message"""
        g = [s.two(layer, 1, 2), s.two(layer, 3, 4)] + ([s.two(layer, 1, 3)] if layer == 'hard' else []); g = pd.concat([x[['id', col + '_a', col + '_b']] for x in g if len(x)]); g = g.dropna(); return ((g[col + '_a'] - g[col + '_b']) ** 2 / 2).to_numpy(float)

    # ---- the tests of the plan (the same as in analyse.py and analyse2.py)
    def jag(s, d, layer, col, k):
        q = s.noise(layer, col)
        if len(q) < 5 or (d.occ.value_counts() > 1).sum() < 20: return None
        nd = C.pair_boot(lambda z: z.mean(), q, nb=500, k=k); r, b = C.jagged(d[col].to_numpy(float), d.fam, d.occ, q.mean(), nd, nb=s.nb, k=k); v = float(d[col].var()); r.update(n=len(d), n_twice=len(q), variance=v, noise_share=float(q.mean() / v), p=float(max(1, (b >= .25).sum()) / len(b))); return r

    def kinds(s, d, col):
        d = d[d.kind.notna()]; ks = sorted(d.kind.unique()); sh = d.kind.value_counts()
        if not {'draw', 'record'} <= set(ks) or min(sh['draw'], sh['record']) < 5: return None
        M = np.array([(d.kind == k).to_numpy(float) for k in ks]).T; b, V, df = C.ols(d[col], M, d.occ); vs = lambda k: C.contrast(b, V, df, [1. if x == k else -sh[x] / sh.drop(k).sum() for x in ks]); x, y = vs('draw'), vs('record'); return dict(draw=x, record=y, p=max(x['p'], y['p']), means={k: C.contrast(b, V, df, [float(k == x) for x in ks]) for k in ks}, n={k: int(sh[k]) for k in ks}, versus={k: vs(k) for k in ks})

    def slope(s, d, col, x): d = d[d[col].notna() & d[x].notna()]; b, V, df = C.ols(d[col], np.c_[np.ones(len(d)), d[x]], d.occ); return dict(C.contrast(b, V, df, [0, 1]), n=len(d))

    def by_occ(s, d, col):
        o = d.groupby('occ').agg(m=(col, 'mean'), n=('id', 'size'), zone=('zone', 'first'), fam=('fam', 'first')).reset_index(); vv = C.Nested(d[col], d.fam, d.occ).fit() if (o.n > 1).sum() >= 20 else np.array([0, 0, d[col].var()]); o['w'] = 1 / (vv[1] + vv[2] / o.n) if vv[1] + vv[2] > 0 else 1.; return o

    def zone(s, d, col): z = s.by_occ(d, col); z = z[z.zone.notna()]; b, V, df = C.ols(z.m, np.c_[np.ones(len(z)), z.zone], None, z.w); return dict(C.contrast(b, V, df, [0, 1]), n=len(z))

    def expo(s, d, col, k): z = s.by_occ(d, col).merge(s.Y[['occ', 'dv_rating_beta']], on='occ'); z = z[z.dv_rating_beta.notna()]; b = C.pair_boot(C.spearman, z.m, z.dv_rating_beta, nb=s.nb, k=k); return dict(est=C.spearman(z.m, z.dv_rating_beta), ci=C.ci(b), p=float(max(1, (abs(b) > .2).sum()) / len(b)), n=len(z))

    def family(s, T, sign):
        T = {k: v for k, v in T.items() if v}; adj = C.holm({k: v['p'] for k, v in T.items()})
        for k, v in T.items(): g = sign[k]; right = v['est'] < 0 if g == '<' else v['draw']['est'] < 0 < v['record']['est'] if g == 'both' else v['between'] < .25 if g == 'share' else abs(v['est']) < .2; v.update(p_holm=adj[k], direction_as_predicted=bool(right), held=bool(right and adj[k] < .05), family_size=len(T))
        return T

    def A(s):
        SG = {'3': 'share', '4': 'both', '5': '<', '7': '<', '8': 'range'}; o = {}
        for name, col, x, k in (('standing', 'standing', 'lh', 0), ('time', 'S', 'lp', 1)):
            N = s.N; o[name] = s.family({'3': s.jag(N, 'hard', col, 143 + k), '4': s.kinds(N, col), '5': s.slope(N, 'none' if col == 'S' else col, x), '7': s.zone(N, col), '8': s.expo(N, col, 148 + k)}, SG); s.held.update({f'A{i} {name}': v['held'] for i, v in o[name].items()})
        for n, q in (('all', s.Q), ('new', s.N)):
            b = q.merge(s.E, on='id', suffixes=('_h', '_e')); W = C.cluster_draws(b.id, s.nb, 106).astype(float); o[f'6 {n}'] = dict(n=len(b))
            for name, col in (('standing', 'standing'), ('time', 'S')): d = (b[col + '_h'] - b[col + '_e']).to_numpy(float); t = C.wmean(d, W); o[f'6 {n}'][name] = dict(est=float(d.mean()), ci=C.ci(t), p=C.pboot(t), demanding=float(b[col + '_h'].mean()), everyday=float(b[col + '_e'].mean())); s.held[f'A6 {name}, {n}'] = bool(d.mean() < 0 and C.pboot(t) < .05)
        s.R['A'] = o

    def B(s):
        N, E, O = s.N, s.E, s.O; R = {}; b = N.merge(E, on='id', suffixes=('_h', '_e')); b['occ'] = b.occ_h; W = C.cluster_draws(b.occ, s.nb, 161).astype(float)
        def size(N): a = pd.concat([E.assign(hard=0.), N.assign(hard=1.)]); q, se = poisson(a.n_matter, np.c_[np.ones(len(a)), np.log(a.person.to_numpy(float)), a.hard], a.occ); return dict(n=len(a), factor=float(np.exp(q[2])), ci=[float(np.exp(q[2] - 1.96 * se[2])), float(np.exp(q[2] + 1.96 * se[2]))], power=float(q[1]), power_ci=[float(q[1] - 1.96 * se[1]), float(q[1] + 1.96 * se[1])])
        R['1'] = dict(size(N), first_round=size(O) if len(O) else None); s.held['B1 more mistakes at the same hours'] = R['1']['ci'][0] > 1; R['1']['forecast'] = [1.2, 1.7]; R['1']['in_forecast'] = bool(1.2 <= R['1']['factor'] <= 1.7)
        h, e = b.none_h.to_numpy(float), b.none_e.to_numpy(float); by = h.mean() * e.mean() + (1 - h.mean()) * (1 - e.mean()); R['2'] = dict(n=len(b), kappa=C.kappa(h, e), kappa_ci=C.ci(C.pair_boot(C.kappa, h, e, nb=min(s.nb, 2000), k=162)), same=float((h == e).mean()), by_chance=float(by), if_passed=float(h[e == 1].mean()), if_not=float(h[e == 0].mean()), clean_kappa=C.kappa(b.matter_h, b.matter_e), rho_mistakes=C.spearman(b.n_matter_h, b.n_matter_e), rho_mistakes_ci=C.ci(C.pair_boot(C.spearman, b.n_matter_h, b.n_matter_e, nb=min(s.nb, 2000), k=163))); s.held['B2 the everyday version says little'] = R['2']['kappa'] < .2
        g = lambda f: {k: dict(n=len(x), none=float(x.none.mean()), n_matter=float(x.n_matter.mean()), clean=float(1 - x.matter.mean()), clean_ci=C.wilson(int((x.matter == 0).sum()), len(x)), worse=float(x.worse.mean()), hours=float(x.person.median()), saved=float(x.S.mean())) for k, x in f.groupby('kind')}; K = g(N); big = {k: v for k, v in K.items() if v['n'] >= 20}; top = max(big, key=lambda k: big[k]['none']); few = min(big, key=lambda k: big[k]['n_matter']); R['3'] = dict(kinds=K, first_round=g(O), most_nothing=top, fewest_mistakes=few); s.held['B3 records come back best'] = top == few == 'record'
        def lead(N):
            a = pd.concat([E.assign(hard=0.), N.assign(hard=1.)]); f = a[a.kind.isin(['write', 'calc']) & a.zone.notna()]; one = np.ones(len(f)); wr, hd = (f.kind == 'write').to_numpy(float), f.hard.to_numpy(float); o = {}
            for y in ('none', 'n_matter', 'matter'): q, V, df = C.ols(f[y], np.c_[one, wr, hd, wr * hd, f.lp, f.zone], f.occ); o[y] = dict(everyday=C.contrast(q, V, df, [0, 1, 0, 0, 0, 0]), hard=C.contrast(q, V, df, [0, 1, 0, 1, 0, 0]), change=C.contrast(q, V, df, [0, 0, 0, 1, 0, 0]))
            return dict(o, n=dict(f.groupby(['hard', 'kind']).size().rename(lambda k: 'demanding' if k else 'everyday', level=0).pipe(lambda z: {f'{a} {b}': int(v) for (a, b), v in z.items()})))
        R['4'] = dict(lead(N), all=lead(s.Q)); s.held['B4 calculations lose their lead'] = R['4']['none']['change']['ci'][0] > 0
        d = (b.worse_h - b.worse_e).to_numpy(float); R['5'] = dict(est=float(d.mean()), ci=C.ci(C.wmean(d, W)), n=len(b), demanding=float(b.worse_h.mean()), everyday=float(b.worse_e.mean())); s.held['B5 no slip in rank'] = R['5']['ci'][1] < 1
        def grow(f): q, se = poisson(f.n_matter, np.c_[np.ones(len(f)), np.log(f.person.to_numpy(float))], f.occ); return dict(n=len(f), power=float(q[1]), ci=[float(q[1] - 1.96 * se[1]), float(q[1] + 1.96 * se[1])])
        R['6'] = dict(grow(N), first_round=grow(O) if len(O) else None, everyday=grow(E), forecast=[.4, .7]); R['6']['in_forecast'] = bool(.4 <= R['6']['power'] <= .7); s.held['B6 mistakes grow more slowly than hours'] = R['6']['ci'][1] < 1
        R['7'] = {k: dict(n=v['n'], clean=v['clean'], ci=v['clean_ci']) for k, v in big.items()}; s.held['B7 no kind is half without a mistake'] = max(v['clean'] for v in big.values()) < .5
        WN, WO = (C.wmean(f.none, C.cluster_draws(f.occ, s.nb, k).astype(float)) for f, k in ((N, 164), (O, 165))); R['8'] = dict(new=float(N.none.mean()), new_ci=C.ci(WN), first=float(O.none.mean()), first_ci=C.ci(WO), difference=float(N.none.mean() - O.none.mean()), ci=C.ci(WN - WO), everyday_of_new=float(E[E.id.isin(N.id)].none.mean()), everyday_of_first=float(E[E.id.isin(O.id)].none.mean())); s.held['B8 the first round was representative'] = abs(R['8']['difference']) < .05; s.R['B'] = R

    def C_(s, least=5):
        Q, E = s.Q, s.E; R = {}; R['1'] = {c: s.jag(Q, 'hard', c, 170 + k) for k, c in enumerate(('logn', 'standing', 'S', 'none', 'matter'))}; s.held['C1 jagged inside jobs in demanding work'] = bool(R['1']['logn'] and R['1']['logn']['ci'][1] < .25)
        ne, nq = E.groupby('occ').size(), Q.groupby('occ').size(); oc = sorted(set(ne[ne >= least].index) & set(nq[nq >= least].index)); R['2'] = dict(occupations=len(oc), least=least)
        if len(oc) >= 20:
            m = lambda f, c: f[f.occ.isin(oc)].groupby('occ')[c].mean().reindex(oc).to_numpy(float)
            for c in ('n_matter', 'logn', 'none', 'worse', 'S'): x, y = m(E, c), m(Q, c); R['2'][c] = dict(rho=C.spearman(x, y), ci=C.ci(C.pair_boot(C.spearman, x, y, nb=s.nb, k=175)))
            both = E[E.occ.isin(oc)][['id', 'occ', 'n_matter', 'none']].merge(Q[['id', 'n_matter', 'none']], on='id', suffixes=('_e', '_h')); r = C.rng(176); H = {c: [] for c in ('n_matter', 'none')}
            for _ in range(200):
                u = r.random(len(both)); half = pd.Series(u).groupby(both.occ.to_numpy()).rank().to_numpy() <= both.groupby('occ').id.transform('size').to_numpy() / 2; a, z = both[half].groupby('occ'), both[~half].groupby('occ')
                for c in H: x, y = a[c + '_e'].mean(), z[c + '_h'].mean(); k = x.index.intersection(y.index); H[c].append(C.spearman(x[k], y[k]))
            R['2']['different_tasks'] = {c: dict(rho=float(np.mean(v)), least=float(np.min(v)), most=float(np.max(v))) for c, v in H.items()}; s.held['C2 the same jobs are hard in both versions'] = R['2']['n_matter']['ci'][0] > 0
        s.R['C'] = R

    def D(s):
        g = s.two('everyday', 1, 3); no = g.id.isin(s.noask) if s.noask is not None else np.ones(len(g), bool); g = g[no & ~g.id.isin(s.check or [])]; g = g[g.left_a.notna() & g.left_b.notna()].reset_index(drop=True); R = dict(n=len(g)); ch = lambda g, y, W, n=('with_message', 'without'): dict({n[0]: float(g[y + '_a'].mean()), n[1]: float(g[y + '_b'].mean())}, change=float((g[y + '_a'] - g[y + '_b']).mean()), ci=C.ci(C.wmean(g[y + '_a'] - g[y + '_b'], W)), more=int((g[y + '_a'] > g[y + '_b']).sum()), fewer=int((g[y + '_a'] < g[y + '_b']).sum())); M = ('none', 'n_matter', 'n_mistakes', 'matter', 'left', 'worse')
        if len(g) >= 30:
            W = C.cluster_draws(g.occ_a, s.nb, 181).astype(float); R['message'] = {y: ch(g, y, W) for y in M}; s.held['D1 fewer pieces need nothing'] = R['message']['none']['ci'][1] < 0; s.held['D2 more mistakes that matter'] = R['message']['n_matter']['ci'][0] > 0
            R['message']['none']['forecast'] = [-.09, -.02]; R['message']['n_matter']['forecast'] = [.05, .35]
            for y in ('none', 'n_matter'): lo, hi = R['message'][y]['forecast']; R['message'][y]['in_forecast'] = bool(lo <= R['message'][y]['change'] <= hi)
        t = pd.concat([s.two('everyday', 2, 1), s.two('everyday', 4, 3)]); t = t[t.left_a.notna() & t.left_b.notna()].reset_index(drop=True)
        if len(t) >= 10: R['grading_again_alone'] = dict(n=len(t), **{y: ch(t, y, C.cluster_draws(t.occ_a, s.nb, 182).astype(float), ('second', 'first')) for y in M})
        E = s.E; k = s.kinds(E, 'n_matter'); means = {a: v['est'] for a, v in k['means'].items()}; least, most = min(means, key=means.get), max(means, key=means.get); a = dict(means=means, fewest=least, most=most, record=k['versus']['record'], write=k['versus']['write'], none={x: float(f.none.mean()) for x, f in E.groupby('kind')}); s.held['D3a records best, documents worst'] = bool(least == 'record' and most == 'write' and a['record']['ci'][1] < 0 < a['write']['ci'][0])
        f = E[E.kind.isin(['write', 'calc']) & E.zone.notna()]; c = {}
        for y in ('none', 'n_matter'): q, V, df = C.ols(f[y], np.c_[np.ones(len(f)), f.kind == 'write', f.lp, f.zone], f.occ); c[y] = C.contrast(q, V, df, [0, 1, 0, 0])
        s.held['D3b documents behind calculations'] = bool(c['none']['ci'][1] < 0 < c['n_matter']['ci'][0]); q, se = poisson(E.n_matter, np.c_[np.ones(len(E)), np.log(E.person.to_numpy(float))], E.occ); w = dict(power=float(q[1]), ci=[float(q[1] - 1.96 * se[1]), float(q[1] + 1.96 * se[1])]); s.held['D3c more hours, more mistakes'] = w['ci'][0] > 0
        j = {x: s.jag(E, 'everyday', x, 185 + n) for n, x in enumerate(('standing', 'logn', 'S'))}; s.held['D3d jagged inside jobs'] = bool(all(j[x] and j[x]['ci'][1] < .25 for x in ('standing', 'logn'))); R['stands'] = dict(kinds=a, documents_calculations=c, hours=w, jagged=j); s.R['D'] = R

    def run(s):
        for f in (s.A, s.B, s.C_, s.D): f()
        s.R['held'] = {k: bool(v) for k, v in s.held.items()}; return s.R


if __name__ == '__main__':
    a = argparse.ArgumentParser(); a.add_argument('data'); a.add_argument('--first', default=str(HERE.parent / 'data/first_round.json')); a.add_argument('--out'); a.add_argument('--quick', action='store_true'); a.add_argument('--no-prefix', action='store_true'); A = a.parse_args(); X = pathlib.Path(A.data); RG = pathlib.Path(os.environ.get('REGRADE', '/mnt/shared/regrade'))
    f = RG / 'everyday/ask_everyday.jsonl'; no = {int(x['id']) for x in map(json.loads, filter(str.strip, f.read_text().splitlines())) if x['message'] == 'no'} if f.exists() else None; f = RG / 'check/sample.json'; check = [int(x['id'] if isinstance(x, dict) else x) for x in json.loads(f.read_text())] if f.exists() else []
    T = Tests(X, json.loads(pathlib.Path(A.first).read_text()), A.quick, no, check, not A.no_prefix); R = T.run(); o = pathlib.Path(A.out) if A.out else X / 'nexttests.json'; o.write_text(json.dumps(R, indent=1, default=float)); print('wrote', o, json.dumps(R['n']))
    for k, v in R['held'].items(): print('held  ' if v else 'FAILED', k)
