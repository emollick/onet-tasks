"""Are the tasks representative? Planned on 2026-12-13 at 20:00 UTC (additions.md), after all results had been read. Exploratory throughout.
usage: typical.py ratings <folder with task_ratings.csv, task_statements.csv and software_skills.csv of O*NET 31.0>   -> ext/onet31_ratings.csv, ext/onet31_software.csv
       typical.py timeshares <task_time_share_estimates.xlsx of Hatgis-Kessell and colleagues>   -> data/typical/timeshares.csv
       typical.py count <results folder> [--out <folder>] [--only time,kinds]    parts 1, 2, 5 and 7, and those of 3, 4, 6 and 8 whose answers are there   -> typical.json, typical_lines.csv
       typical.py test                                        invented data with a known outcome
The agents' parts are asked by typical_ask.py. "Share" is the share of assignments that need no human effort (column none of sample.py)."""
import json, os, pathlib, sys, numpy as np, pandas as pd, core as C
H = pathlib.Path(__file__).resolve().parent; NB = C.NB
TIMES = np.array([1, 4, 24, 104, 260, 780, 2080.]); FLAT = np.array([1, 2, 5, 10, 25, 50, 100.]); YEAR = 2080      # times a year for the seven classes (Bouquet and Sheffi 2026), their flatter scale, and the hours of a working year
GROUPS = ('a few times a year or less', 'monthly', 'weekly', 'daily or more'); group = lambda m: GROUPS[0] if m <= 2 else GROUPS[1] if m == 3 else GROUPS[2] if m == 4 else GROUPS[3]
F = [f'f{k}' for k in range(1, 8)]; OUT = ('none', 'saved', 'n_matter'); MERTENS = (.5, 2.75, 25.)      # hours at the 10th, 50th and 90th percentile of the tasks that workers timed (Mertens et al. 2026, Table 3)


def ratings(src):
    """one row for each of the 18,838 lines: core or supplemental, the share of workers for whom it belongs to the job, importance, the seven classes of frequency in percent, how many answered, when, and who (workers, experts or analysts)"""
    r = pd.read_csv(src / 'task_ratings.csv', dtype={'Category': str}); s = pd.read_csv(src / 'task_statements.csv'); s = s.rename(columns={'Task ID': 'id', 'O*NET-SOC Code': 'occ', 'Task Type': 'type'})[['id', 'occ', 'type']]
    one = lambda k: r[r['Scale ID'] == k].set_index('Task ID')['Data Value']; s['rt'], s['im'] = s.id.map(one('RT')), s.id.map(one('IM')); f = r[r['Scale ID'] == 'FT'].assign(c=lambda d: d.Category.str.replace(r'\.0$', '', regex=True).astype(int)).pivot_table(index='Task ID', columns='c', values='Data Value')
    for k in range(1, 8): s[f'f{k}'] = s.id.map(f[k])
    q = r[r['Scale ID'] == 'RT'].set_index('Task ID'); s['n'], s['date'], s['source'] = s.id.map(q.N), s.id.map(q.Date), s.id.map(q['Domain Source']); s.to_csv(H / 'ext/onet31_ratings.csv', index=False); print(len(s), 'lines,', int(s.f1.notna().sum()), 'with frequencies')
    w = pd.read_csv(src / 'software_skills.csv').rename(columns={'O*NET-SOC Code': 'occ', 'Workplace Example': 'example', 'Element Name': 'category', 'Element ID': 'code', 'Hot Technology': 'hot', 'In Demand': 'demand'}); w[['occ', 'code', 'category', 'example', 'hot', 'demand']].to_csv(H / 'ext/onet31_software.csv', index=False); print(len(w), 'entries of software in', w.category.nunique(), 'categories')


def timeshares(f):
    """hours for one time and hours a day of every line (Hatgis-Kessell and colleagues 2026, task_time_share_estimates.xlsx; their table has no license, so it is kept apart and not passed on)"""
    t = pd.read_excel(f); t.columns = ['id', 'text', 'occ', 'title', 'hours_a_day', 'hours_each', 'times_a_day']; t[['id', 'occ', 'hours_a_day', 'hours_each', 'times_a_day']].to_csv(H.parent / 'data/typical/timeshares.csv', index=False); print(len(t), 'lines with a share of the working time, in', t.occ.nunique(), 'occupations')


def middle(f):
    """the class of the middle worker among those who do the task"""
    c = np.cumsum(np.asarray(f, float), 1); return np.where(np.isnan(c[:, -1]), np.nan, (c < c[:, -1:] / 2 - 1e-9).sum(1) + 1)


def lines():
    d = pd.read_csv(H / 'ext/onet31_ratings.csv'); e = pd.read_csv(H / 'ext/externals.csv')[['id', 'cls', 'web_n', 'api_n', 'use_n', 'web_human_hours', 'api_human_hours']]; d = d.merge(e, on='id'); f = d[F].to_numpy(float); d['m'] = middle(f); d['often'] = [group(m) if m == m else None for m in d.m]; tot = f.sum(1)
    d['flow'] = d.rt / 100 * (f @ TIMES) / tot; d['flat'] = d.rt / 100 * (f @ FLAT) / tot; d['middle_times'] = [TIMES[int(m) - 1] if m == m else np.nan for m in d.m]; d['year'] = pd.to_numeric(d.date.str[-4:]); d['old'] = (pd.to_numeric(d.date.str[-4:]) * 12 + pd.to_numeric(d.date.str[:2])) < 2016 * 12 + 12      # answers from before December 2016
    d['use'] = d[['web_n', 'api_n']].fillna(0).sum(axis=1); d['use_hours'] = d[['web_human_hours', 'api_human_hours']].mean(axis=1).where(d.use_n >= 50); t = H.parent / 'data/typical/timeshares.csv'
    if t.exists(): d = d.merge(pd.read_csv(t)[['id', 'occ', 'hours_a_day', 'hours_each']], on=['id', 'occ'], how='left')
    else: d['hours_a_day'] = d['hours_each'] = np.nan
    return d


def split_employment(occ):
    """people in each occupation; a published figure that stands for several occupations of O*NET is divided among them, as in whole.py"""
    import sample as S
    o = pd.Series(sorted(set(occ))); w = o.map(lambda c: str(S.WAGE.get(c, c))); e = o.map(lambda c: S.WAGE.get(c, (np.nan, np.nan))[1]) / w.groupby(w).transform('size'); return dict(zip(o, e))


def measured(d, w, W):
    """the three main results of the assignments in d with weights w; W: bootstrap draws"""
    w = np.asarray(w, float); k = np.isfinite(w) & (w >= 0); d, w, W = d[k], w[k], W[:, k] * w[k]; h = 60 * d.person.to_numpy(float); o = np.argsort(h, kind='stable'); r = dict(n=int(k.sum()), like=float(w.sum() ** 2 / (w ** 2).sum()), middle_hours=float(h[o][np.searchsorted(np.cumsum(w[o]), w.sum() / 2)] / 60))      # middle_hours: the length of the assignment in the middle, with the weights
    for c in ('none', 'n_matter'): v = d[c].to_numpy(float); r[c] = dict(est=float((w * v).sum() / w.sum()), ci=C.ci((W @ v) / W.sum(1)))
    v = d.left.to_numpy(float); r['saved'] = dict(est=float(1 - (w * v).sum() / (w * h).sum()), ci=C.ci(1 - (W @ v) / (W @ h))); return r


def within(d, y, parts, groups='occ'):
    """coefficients of the columns in parts, with a constant for every occupation, and the hours and the kind of work held constant; errors clustered by occupation"""
    X = pd.concat([d[p].astype(float) for p in parts] + [d.lp.rename('lp')] + [(d.kind == k).astype(float).rename(k) for k in sorted(d.kind.dropna().unique())[1:]], axis=1); X = X - X.groupby(d[groups]).transform('mean'); v = d[y].astype(float); v = v - v.groupby(d[groups]).transform('mean'); b, V, df = C.ols(v, X, d.occ)
    return {p: C.contrast(b, V, df, np.eye(X.shape[1])[j]) for j, p in enumerate(parts)}


def part1(E, Q, L):
    R = {}; c = L[L.cls.isin(['computer', 'part', 'not'])]
    R['lines'] = {k: dict(n=len(g), rated=int(g.m.notna().sum()), monthly=float((g.m >= 3)[g.m.notna()].mean()), weekly=float((g.m >= 4)[g.m.notna()].mean()), daily=float((g.m >= 5)[g.m.notna()].mean()), yearly=float((g.m <= 1)[g.m.notna()].mean()), groups={o: float((g.often == o)[g.m.notna()].mean()) for o in GROUPS}, relevant=float(g.rt.mean()), importance=float(g.im.mean()), core=float((g.type == 'Core')[g.type.notna()].mean()), old=float(g.old[g.m.notna()].mean()), year=float(g.year.median()), answers=float(g.n.median()), source={s: float(v) for s, v in g.source.value_counts(normalize=True).items()}) for k, g in [*c.groupby('cls'), ('all', c)]}
    B = {}; R['results'] = B
    for name, d in (('everyday', E), ('demanding', Q)):
        W = C.cluster_draws(d.occ, k=1300).astype(float); one = np.ones(len(d)); B[name] = dict(all=measured(d, one, W), by={g: measured(d, (d.often == g).to_numpy(float), W) | dict(n=int((d.often == g).sum()), hours=float(d.person[d.often == g].median())) for g in GROUPS}, unrated=int(d.m.isna().sum())); r = d[d.m.notna()].copy(); a, z = (r.often == GROUPS[3]).to_numpy(float), (r.often == GROUPS[0]).to_numpy(float); Wr = C.cluster_draws(r.occ, k=1301).astype(float)
        B[name]['daily less yearly'] = {y: dict(est=float(np.average(r[y], weights=a) - np.average(r[y], weights=z)), ci=C.ci((Wr @ (a * r[y])) / (Wr @ a) - (Wr @ (z * r[y])) / (Wr @ z))) for y in ('none', 'n_matter')}
        for g in GROUPS[1:]: r[g] = (r.often == g).astype(float)
        B[name]['the same, inside occupations'] = {y: within(r, y, list(GROUPS[1:])) for y in ('none', 'n_matter')}; o, n = r.old.to_numpy(float), (~r.old).to_numpy(float)
        r['old_'] = o; B[name]['old less new'] = {y: dict(old=float(np.average(r[y], weights=o)), new=float(np.average(r[y], weights=n)), est=float(np.average(r[y], weights=o) - np.average(r[y], weights=n)), ci=C.ci((Wr @ (o * r[y])) / (Wr @ o) - (Wr @ (n * r[y])) / (Wr @ n))) for y in ('none', 'n_matter')}; B[name]['old less new, inside job families'] = {y: within(r, y, ['old_'], 'fam')['old_'] for y in ('none', 'n_matter')}
        emp = d.occ.map(split_employment(L.occ)); share = d.flow / d.groupby('occ').flow.transform('sum')
        B[name]['counted'] = {k: measured(d, w, W) for k, w in dict(relevant=d.rt, occasions=emp * d.flow, occasions_flat=emp * d.flat, occasions_jobs_alike=share, occasions_lines_alike=d.flow, importance_and_occasions=emp * d.flow * d.im, use=d.use.where(d.use > 0)).items()}
    z = c[c.flow.notna()].copy(); z['emp'] = z.occ.map(split_employment(L.occ)); R['computer share'] = {k: {s: float(w[z.cls == s].sum() / w.sum()) for s in ('computer', 'part', 'not')} for k, w in dict(lines=pd.Series(1., z.index), occasions=z.emp.fillna(0) * z.flow, occasions_flat=z.emp.fillna(0) * z.flat, occasions_jobs_alike=z.flow / z.groupby('occ').flow.transform('sum'), employment=z.emp.fillna(0) / z.groupby('occ').id.transform('size')).items()}
    return R


def part_time(E, Q, L):
    """counted by the time that people spend on each line, and our hours next to the hours for one time (Hatgis-Kessell and colleagues 2026); planned at 20:12 UTC"""
    R = {}; emp = split_employment(L.occ); d = E[E.hours_each > 0]; q = np.log2(d.person / d.hours_each); W = C.cluster_draws(d.occ, k=1340).astype(float); v, w = np.log2(d.person) - np.log2(d.person).groupby(d.occ).transform('mean'), np.log2(d.hours_each) - np.log2(d.hours_each).groupby(d.occ).transform('mean')
    R['size'] = dict(n=len(d), jobs=int(d.occ.nunique()), missing=int((~(E.hours_each > 0)).sum()), zero=int((E.hours_each == 0).sum()), ours=float(d.person.median()), theirs=float(d.hours_each.median()), theirs_quartiles=[float(x) for x in d.hours_each.quantile([.1, .25, .75, .9])], ratio=float(2 ** q.median()), ci=[float(2 ** x) for x in C.ci((W @ q) / W.sum(1))], mean_ratio=float(2 ** q.mean()), longer=float((q > 0).mean()), rho=C.spearman(d.person, d.hours_each), rho_inside=C.spearman(v, w))
    R['counted'] = {}
    for name, d in (('everyday', E), ('demanding', Q)):
        W = C.cluster_draws(d.occ, k=1341).astype(float); e = d.occ.map(emp); share = d.hours_a_day / d.groupby('occ').hours_a_day.transform('sum'); R['counted'][name] = {k: measured(d, w, W) for k, w in dict(time=e * d.hours_a_day, time_jobs_alike=share, time_hours_alike=d.hours_a_day).items()}
    c = L[L.cls.isin(['computer', 'part', 'not']) & L.hours_a_day.notna()].copy(); e = c.occ.map(emp).fillna(0); R['computer share'] = {k: {s: float(w[c.cls == s].sum() / w.sum()) for s in ('computer', 'part', 'not')} for k, w in dict(lines=pd.Series(1., c.index), time=e * c.hours_a_day, time_jobs_alike=c.hours_a_day / c.groupby('occ').hours_a_day.transform('sum')).items()} | dict(n=len(c), jobs=int(c.occ.nunique())); return R


def logit(d, y='none'):
    """share without human effort, or number of mistakes, as a smooth function of the hours (logarithm and its square)"""
    from scipy import optimize
    x = d.lp.to_numpy(float); c, s = x.mean(), x.std(); Z = lambda h: np.column_stack([np.ones(len(h)), (h - c) / s, ((h - c) / s) ** 2]); X, v = Z(x), d[y].to_numpy(float)
    if y == 'none': f = lambda b: (lambda e: np.sum(np.logaddexp(0, e) - v * e))(X @ b); g = lambda b: X.T @ (1 / (1 + np.exp(-X @ b)) - v); link = lambda e: 1 / (1 + np.exp(-e))
    else: f = lambda b: (lambda e: np.sum(np.exp(e) - v * e))(X @ b); g = lambda b: X.T @ (np.exp(X @ b) - v); link = np.exp
    b = optimize.minimize(f, np.zeros(3), jac=g, method='BFGS').x; return lambda h: link(Z(np.asarray(h, float)) @ b)


def part2(E, L, gdp_hours, nb=400):
    from scipy import stats
    R = {}; d = E[E.m.notna()].copy(); t = d.middle_times * d.person; f = d.flow * d.person; R['too long to come up each time'] = dict(n=len(d), lines=float((t > YEAR).mean()), half=float((t > YEAR / 2).mean()), daily=float((d.person[d.m >= 5] > 8).mean()), n_daily=int((d.m >= 5).sum()), by={g: float((t > YEAR)[d.often == g].mean()) for g in GROUPS}); j = (d.rt / 100 * t).groupby(d.occ).sum() / YEAR; k = f.groupby(d.occ).sum() / YEAR; R['a job, in working years'] = dict(jobs=len(j), over=float((j > 1).mean()), median=float(j.median()), over_by_all_answers=float((k > 1).mean()), median_by_all_answers=float(k.median()))
    u = E[E.use_hours.notna()]; q = np.log2(u.person / u.use_hours); W = C.cluster_draws(u.occ, k=1310).astype(float); R['next to what people bring to Claude'] = dict(n=len(u), ours=float(u.person.median()), theirs=float(u.use_hours.median()), ratio=float(2 ** q.median()), mean_ratio=float(2 ** q.mean()), ci=[2 ** x for x in C.ci((W @ q) / W.sum(1))], longer=float((q > 0).mean()), rho=C.spearman(u.person, u.use_hours))
    M = pd.read_csv(H / 'ext/mertens_table2.csv', dtype={'soc2': str}).set_index('soc2').hours; o = E.groupby(E.occ.str[:2]).person.agg(['mean', 'median', 'size']); r = (o['mean'] / M).dropna(); R['next to Mertens and colleagues'] = dict(families=len(r), median=float(r.median()), low=float(r.min()), high=float(r.max()), by={k: [float(o['mean'][k]), float(M[k]), float(r[k])] for k in r.index}, ours_mean=float(E.person.mean()), ours_median=float(E.person.median()), theirs=dict(p10=.5, p50=2.75, p90=25., mean=10.61), same_mix=float((M.reindex(o.index) * o['size']).sum() / o['size'].sum()))
    lo, me, hi = np.log2(MERTENS); z = stats.norm.ppf((np.arange(2000) + .5) / 2000); sd = (hi - lo) / (2 * stats.norm.ppf(.9)); mid = (hi + lo) / 2; SIZES = dict(ours=E.lp.to_numpy(), gdpval=np.log2(gdp_hours), workers=mid + sd * z, workers_split=np.where(z < 0, me + z * (me - lo) / stats.norm.ppf(.9), me + z * (hi - me) / stats.norm.ppf(.9)), claude=np.log2(u.use_hours.to_numpy()))
    g = C.rng(1311); oc, code = np.unique(E.occ, return_inverse=True); rows = [np.flatnonzero(code == k) for k in range(len(oc))]; S = {k: {y: float(logit(E, y)(h).mean()) for y in ('none', 'n_matter')} | dict(median=float(2 ** np.median(h)), shorter_than_ours=float((h < np.quantile(E.lp, .01)).mean())) for k, h in SIZES.items()}; D = {k: {y: [] for y in ('none', 'n_matter')} for k in SIZES}
    for b in range(nb):
        e = E.iloc[np.concatenate([rows[i] for i in g.integers(0, len(oc), len(oc))])]
        for y in ('none', 'n_matter'):
            m = logit(e, y)
            for k, h in SIZES.items(): D[k][y].append(float(m(g.choice(h, len(h))).mean() if k == 'gdpval' else m(h).mean()))
    for k in SIZES:
        for y in ('none', 'n_matter'): S[k][y] = dict(est=S[k][y], ci=C.ci(np.array(D[k][y])))
    R['with other sizes'] = S; R['small'] = {f'up to {h}': dict(n=int((E.person <= h).sum()), none=float(E.none[E.person <= h].mean())) for h in (2, 3, 4)}; return R


def settings(ids, layer):
    """the random settings of every assignment, made again from the number of its task (seeds.py of the run)"""
    sys.path.insert(0, '/mnt/shared/code'); import seeds as Z
    big = {p for p, w in Z.PLACES if w >= 2}; place = lambda p: 'rural' if p.startswith('a small town') else 'big' if p in big else 'city'; r = []
    for i in ids: s = Z.seeds(f'everyday-{i}' if layer == 'everyday' else int(i)); r.append(dict(id=i, place=place(s['place']), month=s['month'].split()[0], employer=s['size'], channel=s['channel'], tone=s['tone']))
    return pd.DataFrame(r)


def part5(E, Q, perms=10000):
    R = {}; P = {}
    for name, d in (('everyday', E), ('demanding', Q)):
        s = settings(d.id, name); d = d.merge(s, on='id'); y = (d.none - d.groupby('occ').none.transform('mean')).to_numpy(float); g = C.rng(1320 if name == 'everyday' else 1321); order = [g.permutation(len(y)) for _ in range(perms)]; R[name] = {}
        for f in ('place', 'month', 'employer', 'channel', 'tone'):
            u, code = np.unique(d[f], return_inverse=True); n = np.bincount(code); ss = lambda v: (np.bincount(code, v) ** 2 / n).sum(); a = ss(y); P[f'{name}, {f}'] = (1 + sum(ss(y[o]) >= a - 1e-12 for o in order)) / (perms + 1); v = d.groupby(f).none.agg(['mean', 'size']); R[name][f] = dict(p=P[f'{name}, {f}'], levels={k: dict(n=int(x['size']), none=float(x['mean']), ci=C.wilson(int(round(x['mean'] * x['size'])), int(x['size']))) for k, x in v.iterrows()}, spread=float(v['mean'].max() - v['mean'].min()), expected=float(np.mean([(lambda m: m.max() - m.min())(np.bincount(code, d.none.to_numpy(float)[o]) / n) for o in order[:500]])))
    h = C.holm(P); [R[k.split(', ')[0]][k.split(', ')[1]].__setitem__('holm', v) for k, v in h.items()]; return R


def part7(E, Q, G, nb=2000):
    """the same jobs: everyday, GDPval's requests, demanding; and at the length of GDPval's requests (between two thirds and one and a half times the hours), as in samelength.py"""
    R = {}; oc = set(G.occ)
    for name, d in (('everyday', E[E.occ.isin(oc)]), ('gdpval', G.reset_index()), ('demanding', Q[Q.occ.isin(oc)])):
        W = C.cluster_draws(d.occ, k=1330).astype(float); R[name] = measured(d, np.ones(len(d)), W) | dict(hours=float(d.person.median()), jobs=int(d.occ.nunique()))
    for name, d in (('everyday', E[E.occ.isin(oc)]), ('demanding', Q[Q.occ.isin(oc)]), ('demanding, all jobs', Q)):
        d = d.reset_index(drop=True); g = G.reset_index(); h, p = d.person.to_numpy(), g.person.to_numpy(); near = ((h[None] >= p[:, None] / 1.5 - 1e-9) & (h[None] <= p[:, None] * 1.5 + 1e-9)).astype(float); u, code = np.unique(d.occ, return_inverse=True); r = np.random.default_rng(133)
        def run(wg, we, y): n = near @ we; ok = (n > 0) & (wg > 0); w = wg[ok]; return (w * g[y].to_numpy(float)[ok]).sum() / w.sum(), (w * ((near[ok] * we) @ d[y].to_numpy(float)) / n[ok]).sum() / w.sum()
        draws = [(np.bincount(r.integers(0, len(g), len(g)), minlength=len(g)).astype(float), np.bincount(r.integers(0, len(u), len(u)), minlength=len(u)).astype(float)[code]) for _ in range(nb)]; R[f'{name}, at the length of GDPval'] = dict(requests=int((near.sum(1) > 0).sum()), assignments=int((near.sum(0) > 0).sum())) | {y: (lambda a, b: dict(gdpval=float(a[0]), ours=float(a[1]), est=float(a[0] - a[1]), ci=C.ci(b)))(run(np.ones(len(g)), np.ones(len(d)), y), np.array([(lambda a: a[0] - a[1])(run(wg, we, y)) for wg, we in draws])) for y in ('none', 'n_matter')}
    return R


def load(X):
    import sample as S
    D = S.Data(X); L = lines(); cut = L.drop(columns=['occ', 'rt', 'im']); E, Q = (d.drop(columns=['rt', 'im', 'fr'], errors='ignore').merge(cut, on='id', how='left').merge(L[['id', 'rt', 'im']], on='id') for d in (D.E, D.Q)); return E, Q, D.G[S.ML], L
def count(X, out, only=()):
    import typical_more as T
    E, Q, G, L = load(X); h = pd.read_csv(X / 'hours.csv'); g = h[h.layer == 'gdpval'][['h1', 'h2', 'h3']].median(axis=1).to_numpy(float); f = out / 'typical.json'; R = json.loads(f.read_text()) if f.exists() else {}
    for k, v in (('lines', lambda: part1(E, Q, L)), ('size', lambda: part2(E, L, g)), ('time', lambda: part_time(E, Q, L)), ('settings', lambda: part5(E, Q)), ('jobs', lambda: part7(E, Q, G)), ('kinds', lambda: T.part3(E, Q)), ('software', lambda: T.part4(E)), ('requests', lambda: T.part6(E, Q, G)), ('missing', lambda: T.part8(L))):
        if only and k not in only: continue
        r = v()
        if r is None: print(k, 'has no answers yet'); continue
        R[k] = r; print(k, 'done', flush=True); f.write_text(json.dumps(R, indent=1))
    L.drop(columns=F).to_csv(out / 'typical_lines.csv', index=False)


def test():
    f = np.array([[60, 40, 0, 0, 0, 0, 0], [0, 0, 49, 51, 0, 0, 0], [0, 0, 0, 0, 0, 50, 50], [np.nan] * 7], float); m = middle(f); assert list(m[:3]) == [1, 4, 6] and np.isnan(m[3]), m
    r = np.random.default_rng(1); n = 4000; d = pd.DataFrame(dict(occ=[f'o{i % 400}' for i in range(n)], person=2 ** r.normal(3, 1, n), left=0., n_matter=0.)); d['lp'] = np.log2(d.person); p = 1 / (1 + np.exp(1.2 * (d.lp - 3))); d['none'] = (r.random(n) < p).astype(float); d['n_matter'] = r.poisson(.5 * d.person ** .5); d['left'] = 60 * d.person * .1
    e = logit(d)(np.array([2., 3., 4.])); assert np.allclose(e, 1 / (1 + np.exp(1.2 * np.array([-1, 0, 1]))), atol=.05), e; e = logit(d, 'n_matter')(np.array([2., 3., 4.])); assert np.allclose(e, .5 * 2 ** np.array([1, 1.5, 2]), rtol=.12), e
    W = C.cluster_draws(d.occ, nb=300).astype(float); w = np.where(np.arange(n) < n / 2, 1., 3.); a = measured(d, w, W); assert abs(a['saved']['est'] - .9) < 1e-9 and abs(a['none']['est'] - np.average(d.none, weights=w)) < 1e-12 and a['none']['ci'][0] < a['none']['est'] < a['none']['ci'][1], a
    d['kind'] = 'x'; d['g'] = (r.random(n) < .5).astype(float); d['y'] = .3 * d.g + r.normal(0, 1, n) + d.occ.str[1:].astype(int) / 100; b = within(d, 'y', ['g'])['g']; assert abs(b['est'] - .3) < .1, b; print('test passed')


if __name__ == '__main__':
    a = sys.argv[1:]; out = pathlib.Path(a[a.index('--out') + 1]) if '--out' in a else None
    if a[0] == 'ratings': ratings(pathlib.Path(a[1]))
    elif a[0] == 'timeshares': timeshares(a[1])
    elif a[0] == 'count': count(pathlib.Path(a[1]), out or pathlib.Path(a[1]), a[a.index('--only') + 1].split(',') if '--only' in a else ())
    else: test()
