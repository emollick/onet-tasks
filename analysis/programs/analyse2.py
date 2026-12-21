"""Time saved, and the analyses written down after the lock. usage: analyse2.py <data dir> [--quick] [--no-prefix]
Reads pieces.csv, mistakes.csv, kinds.csv, times.csv, todo.csv, hours.csv (load.py) and, if there, notes.csv, planted.csv; writes results2.json, predictions2.csv, occupations2.csv, families2.csv.
Since 2026-12-12 'none' (no human effort needed) holds only for work without a confirmed mistake that matters (additions, 05:35; sample.strict); 'said' is the judges' word alone, the measure that all earlier entries mean. The tests as they were fixed are run in the folder said/ (said.py).
Every block names the entry of additions.md that fixed it. Blocks marked x are exploratory and were not written down beforehand."""
import argparse, json, pathlib, warnings, numpy as np, pandas as pd, core as C
warnings.filterwarnings('ignore'); a = argparse.ArgumentParser(); a.add_argument('data'); a.add_argument('--quick', action='store_true'); a.add_argument('--no-prefix', action='store_true'); a.add_argument('--out'); A = a.parse_args()
if A.quick: C.NB = 400
import sample as Z; NB = C.NB; X = pathlib.Path(A.data); OUT = pathlib.Path(A.out or A.data); DD = Z.Data(X, not A.no_prefix); E0, Q0, G, p = DD.E, DD.Q, DD.G, DD.p; R = {}
PEOPLE, ML, O45, O47 = Z.PEOPLE, Z.ML, Z.O45, Z.O47; H = Z.H
has = lambda d: d[d.saved.notna()].copy() if len(d) else d
E, Q = has(E0), has(Q0); GT = {v: has(g) for v, g in G.items()}; hp = GT[PEOPLE]
R['n'] = dict(everyday=len(E0), everyday_time=len(E), hard=len(Q0), hard_time=len(Q), positions=DD.positions, **{v: len(g) for v, g in G.items()}, **{v + '_time': len(g) for v, g in GT.items()})
seed = dict(E=1, Q=41, **{v: 2 for v in G})      # the GDPval pieces share their draws of tasks, so that differences are paired


def groups(d, gdp=False): return d.index if gdp else d.occ.to_numpy()
def total(d, w=None): w = np.ones(len(d)) if w is None else w; return 1 - (w * d.left).sum() / (w * d.person * 60).sum()
def totals(d, B): L, T = d.left.to_numpy(float), 60 * d.person.to_numpy(float); return 1 - (B @ L) / (B @ T)
def both(d, gdp=False, k=1):
    """level of one group of work, with bootstrap intervals (additions 03:30: definitions and ways of reporting)"""
    if not len(d): return None
    B = C.cluster_draws(groups(d, gdp), NB, k).astype(float); L, T, r = d.left.to_numpy(float), 60 * d.person.to_numpy(float), d.reading.to_numpy(float); s = lambda num: 1 - num.sum() / T.sum(); b = lambda num: C.ci(1 - (B @ num) / (B @ T)); fx = {m: np.full(len(d), float(m)) for m in (54.5, 109., 218.)}
    o = dict(n=len(d), none=float(d.none.mean()), none_ci=C.ci(C.wmean(d.none, B)), said=float(d.said.mean()), said_ci=C.ci(C.wmean(d.said, B)), none_k=int(d.none.sum()), said_k=int(d.said.sum()), any_judge_none=float((d.nothing > 0).mean()), all_judges_none=float((d.nothing == 3).mean()), again=float((d.left >= 60 * d.person - 1e-6).mean()), again_ci=C.ci(C.wmean((d.left >= 60 * d.person - 1e-6), B)), saved=float(s(L)), saved_ci=b(L), saved_mean=float(d.saved.mean()), saved_mean_ci=C.ci(C.wmean(d.saved, B)), saved_median=float(d.saved.median()), left_median=float(d.left.median()), left_mean=float(L.mean()), left_mean_ci=C.ci(C.wmean(L, B)), left_if_any=float(d.left[d.left > 0].median()) if (d.left > 0).any() else 0., hours_median=float(d.person.median()), hours_mean=float(d.person.mean()), hours_total=float(d.person.sum()), left_total=float(L.sum() / 60), reading_median=float(d.reading.median()), reading_total=float(r.sum() / 60),
             saved_reading=float(s(L + r)), saved_reading_ci=b(L + r), saved_review=float(s(L + T * 109 / 404)), saved_review_ci=b(L + T * 109 / 404), saved_fixed={f'{m:g}': float(s(L + v)) for m, v in fx.items()}, saved_fixed_ci=b(L + fx[109.]), worth={f'{m:g}': float((T - L > v).mean()) for m, v in fx.items()})
    return o


LEV = dict(everyday=both(E), hard=both(Q, k=41), **{v: both(GT[v], True, 2) for v in G}); R['time'] = LEV

# ---- as good as a professional's (additions 03:38)
if len(hp):
    bar = float(hp.share_left.median()); r = C.rng(60); ids = np.array(sorted(hp.index)); out = {}
    def bars(nb): return np.array([np.median(hp.share_left.loc[ids[r.integers(0, len(ids), len(ids))]]) for _ in range(nb)])
    bb = bars(NB)
    for n, d, g, k in (('everyday', E, False, 1), ('hard', Q, False, 41), (PEOPLE, GT[PEOPLE], True, 2), (ML, GT[ML], True, 2), (O45, GT[O45], True, 2), (O47, GT[O47], True, 2)):
        if not len(d): continue
        B = C.cluster_draws(groups(d, g), NB, k).astype(float); x = d.share_left.to_numpy(float); out[n] = dict(est=float((x <= bar).mean()), ci=C.ci(np.array([(B[b] * (x <= bb[b])).sum() / B[b].sum() for b in range(NB)])), n=len(d))
    R['as_good'] = dict(bar=bar, bar_minutes=float(hp.left.median()), **out); PR = {}
    for v in (ML, O45, O47):
        j = GT[v].join(hp, how='inner', lsuffix='_a', rsuffix='_h')
        if not len(j): continue
        less = np.where(j.left_a < j.left_h, 1., np.where(j.left_a == j.left_h, .5, 0.)); no = (j.left_a <= j.left_h).to_numpy(float); B = C.cluster_draws(j.index, NB, 2); dm = (j.left_a - j.left_h).to_numpy(float); dn = (j.none_a - j.none_h).to_numpy(float); PR[v] = dict(n=len(j), less=float(less.mean()), less_ci=C.ci(C.wmean(less, B)), no_more=float(no.mean()), ties=int((less == .5).sum()), left_gap=float(dm.mean()), left_gap_ci=C.ci(C.wmean(dm, B)), none_gap=float(dn.mean()), none_gap_ci=C.ci(C.wmean(dn, B)), none_p=C.pboot(C.wmean(dn, B)))
    R['pairs'] = PR


# ---- tests, written once for all families
def noise(layer, col):
    g = DD.twice(layer); c = [col + '1', col + '2']; g = g[g[c[0]].notna() & g[c[1]].notna()]; return ((g[c[0]] - g[c[1]]) ** 2 / 2).to_numpy(float)
def jag(d, layer, col, k):
    q = noise(layer, col); src = layer
    if len(q) < 5 and layer == 'hard': q = noise('everyday', col); src = 'everyday'      # no demanding task was graded twice if this is used, and the text says so
    if len(q) < 5 or (d.occ.value_counts() > 1).sum() < 20: return None
    nd = C.pair_boot(lambda z: z.mean(), q, nb=500, k=k); r, b = C.jagged(d[col].to_numpy(float), d.fam, d.occ, q.mean(), nd, nb=NB, k=k); v = float(d[col].var()); r.update(n=len(d), n_twice=len(q), noise_from=src, variance=v, p=float(max(1, (b >= .25).sum()) / len(b))); return r
def kinds(d, col):
    if 'kind' not in d or not d.kind.notna().any(): return None
    d = d[d.kind.notna()]; ks = sorted(d.kind.unique()); sh = d.kind.value_counts()
    if not {'draw', 'record'} <= set(ks) or min(sh['draw'], sh['record']) < 5: return None
    M = np.array([(d.kind == k).to_numpy(float) for k in ks]).T; b, V, df = C.ols(d[col], M, d.occ); vs = lambda k: C.contrast(b, V, df, [1. if x == k else -sh[x] / sh.drop(k).sum() for x in ks]); x, y = vs('draw'), vs('record'); return dict(draw=x, record=y, p=max(x['p'], y['p']), means={k: C.contrast(b, V, df, [float(k == x) for x in ks]) for k in ks}, n={k: int(sh[k]) for k in ks})
def slope(d, col, x): d = d[d[col].notna() & d[x].notna()]; b, V, df = C.ols(d[col], np.c_[np.ones(len(d)), d[x]], d.occ); return dict(C.contrast(b, V, df, [0, 1]), n=len(d))
def by_occ(d, col):
    o = d.groupby('occ').agg(m=(col, 'mean'), n=('id', 'size'), zone=('zone', 'first'), fam=('fam', 'first'), lh=('lh', 'mean')).reset_index(); vv = C.Nested(d[col], d.fam, d.occ).fit() if (o.n > 1).sum() >= 20 else np.array([0, 0, d[col].var()]); o['w'] = 1 / (vv[1] + vv[2] / o.n) if vv[1] + vv[2] > 0 else 1.; return o, vv
def zone(d, col): o, _ = by_occ(d, col); z = o[o.zone.notna()]; b, V, df = C.ols(z.m, np.c_[np.ones(len(z)), z.zone], None, z.w); return dict(C.contrast(b, V, df, [0, 1]), n=len(z))
Y = pd.read_csv(H / 'ext/occ_external.csv')
def expo(d, col, k): o, _ = by_occ(d, col); z = o.merge(Y[['occ', 'dv_rating_beta']], on='occ'); z = z[z.dv_rating_beta.notna()]; b = C.pair_boot(C.spearman, z.m, z.dv_rating_beta, nb=NB, k=k); return dict(est=C.spearman(z.m, z.dv_rating_beta), ci=C.ci(b), p=float(max(1, (abs(b) > .2).sum()) / len(b)), n=len(z))
def family(T, sign):
    """Holm within the family; held = in the direction predicted and adjusted p below .05"""
    T = {k: v for k, v in T.items() if v}; adj = C.holm({k: v['p'] for k, v in T.items()})
    for k, v in T.items(): s = sign[k]; right = v['est'] > 0 if s == '>' else v['est'] < 0 if s == '<' else v['draw']['est'] < 0 < v['record']['est'] if s == 'both' else v['between'] < .25 if s == 'share' else abs(v['est']) < .2; v.update(p_holm=adj[k], direction_as_predicted=bool(right), held=bool(right and adj[k] < .05), family_size=len(T))
    return T


FAMS = {}
# ---- the nine predictions asked of time (additions 03:30)
if len(E) and len(hp):
    BE, BG = C.cluster_draws(E.occ, NB, 1).astype(float), C.cluster_draws(hp.index, NB, 2).astype(float); T = {}; d = C.wmean(E.none, BE) - C.wmean(hp.none, BG); T['1'] = dict(everyday=LEV['everyday']['none'], people=LEV[PEOPLE]['none'], est=LEV['everyday']['none'] - LEV[PEOPLE]['none'], ci=C.ci(d), p=C.pboot(d), n=len(E), n_people=len(hp))
    d = (1 - totals(E, BE)) - (1 - totals(hp, BG)); T['2'] = dict(everyday=1 - LEV['everyday']['saved'], people=1 - LEV[PEOPLE]['saved'], est=LEV[PEOPLE]['saved'] - LEV['everyday']['saved'], ci=C.ci(d), p=C.pboot(d), n=len(E), n_people=len(hp)); T['3'] = jag(E, 'everyday', 'S', 3); T['4'] = kinds(E, 'S'); T['5'] = slope(E, 'none', 'lp')
    if len(Q):
        e1 = p[(p.layer == 'everyday') & (p.variant == 'careful') & (p.grading == 1) & p.saved.notna()].drop_duplicates('id'); b2 = Q.merge(e1, on='id', suffixes=('_h', '_e')); old = {int(x.name.split('.')[0]) for x in (Z.P / 'run1/t').glob('*.zst')}
        def pair(q, k): d = (q.S_h - q.S_e).to_numpy(float); B = C.cluster_draws(q.id, NB, k).astype(float); bt = C.wmean(d, B); tt = lambda s: 1 - q['left_' + s].sum() / (60 * q['person_' + s].sum()); return dict(est=float(d.mean()), ci=C.ci(bt), p=C.pboot(bt), n=len(q), none_hard=float(q.none_h.mean()), none_everyday=float(q.none_e.mean()), said_hard=float(q.said_h.mean()), said_everyday=float(q.said_e.mean()), saved_hard=float(tt('h')), saved_everyday=float(tt('e')), matter_hard=float(q.matter_h.mean()), matter_everyday=float(q.matter_e.mean()), n_matter_hard=float(q.n_matter_h.mean()), n_matter_everyday=float(q.n_matter_e.mean()), worse_hard=float(q.worse_h.mean()), worse_everyday=float(q.worse_e.mean()), hours_hard=float(q.person_h.median()), hours_everyday=float(q.person_e.median()))
        f1 = b2[b2.id.isin(old)]
        if len(b2) >= 10: T['6'] = pair(f1 if len(f1) >= 30 else b2, 6); R['difficulty_time'] = dict(all=pair(b2, 7), first_round=pair(f1, 6) if len(f1) >= 10 else None, new=pair(b2[~b2.id.isin(old)], 8) if (~b2.id.isin(old)).sum() >= 10 else None)
    T['7'] = zone(E, 'S'); T['8'] = expo(E, 'S', 8); q = GT[ML].reset_index()
    if len(q): s = E[E.occ.isin(set(q.occ))]; u = pd.concat([q.assign(gdp=1), s.assign(gdp=0)]); oc = sorted(set(u.occ)); b, V, df = C.ols(u.none, np.c_[u.gdp, u.lp, np.array([(u.occ == k).to_numpy(float) for k in oc]).T], u.occ); T['9'] = dict(C.contrast(b, V, df, [1, 0] + [0] * len(oc)), n_gdpval=len(q), n_everyday=len(s), raw_gdpval=float(q.none.mean()), raw_everyday=float(s.none.mean()) if len(s) else None, occupations=int(len(set(q.occ) & set(s.occ))))
    FAMS['time'] = family(T, {'1': '>', '2': '<', '3': 'share', '4': 'both', '5': '<', '6': '<', '7': '<', '8': 'range', '9': '<'})
# ---- the demanding assignments as families of their own: grades (additions 02:57, point 2) and time (03:30)
if len(Q0) > 40:
    old = {int(x.name.split('.')[0]) for x in (Z.P / 'run1/t').glob('*.zst')}; SG = {'3': 'share', '4': 'both', '5': '<', '7': '<', '8': 'range'}
    def five(d, col, x, k): return {'3': jag(d, 'hard', col, 43 + k), '4': kinds(d, col), '5': slope(d, 'none' if col == 'S' else col, x), '7': zone(d, col), '8': expo(d, col, 48 + k)}
    FAMS['demanding'] = family(five(Q0, 'standing', 'lh', 0), SG)
    if len(Q) > 40: FAMS['demanding_time'] = family(five(Q, 'S', 'lp', 1), SG)
    R['demanding_rounds'] = {n: {c: {k: (v.get('between', v.get('est', [v['draw']['est'], v['record']['est']] if 'draw' in v else None))) for k, v in five(d, c, x, 2).items() if v} for c, x in (('standing', 'lh'), ('S', 'lp')) if d[c].notna().sum() > 30} for n, d in (('first', Q0[Q0.id.isin(old)]), ('new', Q0[~Q0.id.isin(old)])) if len(d) > 40}
R['families_of_tests'] = FAMS

# ---- do the answers mean anything (additions 03:30)
V = {}; F = Z.first_grades(p)      # without the AI's message on either side: the hurried and the sabotaged pieces were graded without it
for lay in ('everyday', 'hard'):
    t = F[(F.layer == lay) & F.saved.notna()]; c0 = t[t.grading == 1].pivot_table(index='id', columns='variant', values='left', aggfunc='first'); n0, q0 = (t[t.grading == 1].pivot_table(index='id', columns='variant', values=c, aggfunc='first') for c in ('none', 'said'))
    for v in ('hurried', 'sabotaged'):
        if v in c0 and 'careful' in c0:
            x = c0[['careful', v]].dropna(); y, u = n0.loc[x.index], q0.loc[x.index]; w = np.where(x.careful < x[v], 1., np.where(x.careful == x[v], .5, 0.))
            if len(w) > 4: V[f'{lay}: careful over {v}'] = dict(share=float(w.mean()), ties=int((w == .5).sum()), n=len(w), ci=C.ci(C.pair_boot(lambda q: q.mean(), w, nb=NB, k=11)), none=float(y[v].mean()), none_k=int(y[v].sum()), none_ci=C.wilson(int(y[v].sum()), len(y)), none_careful=float(y.careful.mean()), said=float(u[v].mean()), said_k=int(u[v].sum()), said_careful=float(u.careful.mean()), left=float(x[v].median()), left_careful=float(x.careful.median()))
    g = DD.twice(lay); g = g[g.saved1.notna() & g.saved2.notna()]
    if len(g) > 9: V[f'{lay}: graded twice'] = dict(n=len(g), icc=C.icc(g.S1, g.S2), icc_ci=C.ci(C.pair_boot(C.icc, g.S1, g.S2, nb=NB, k=12)), kappa_none=C.kappa(g.none1, g.none2), same_none=float((g.none1 == g.none2).mean()), kappa_said=C.kappa(g.said1, g.said2), same_said=float((g.said1 == g.said2).mean()), none_both=[float(g.none1.mean()), float(g.none2.mean())], said_both=[float(g.said1.mean()), float(g.said2.mean())], icc_left=C.icc(np.log1p(g.left1), np.log1p(g.left2)), mean_abs_minutes=float((g.left1 - g.left2).abs().mean()))
    s = V.get(f'{lay}: careful over sabotaged'); z = LEV[lay]
    if s and z: V[f'{lay}: truly fine, at least'] = dict(seen=z['none'], wrong_nothing=s['none'], est=float(max(0, (z['none'] - s['none']) / max(1 - s['none'], 1e-9))))
R['validity_time'] = V

# ---- are the hours right (additions 03:30)
hr = pd.read_csv(X / 'hours.csv') if (X / 'hours.csv').exists() else pd.DataFrame(columns='id layer occ author h1 h2 h3'.split()); hr['mid'] = hr[['h1', 'h2', 'h3']].median(axis=1) if len(hr) else []
g = hr[hr.layer == 'gdpval']
if len(g) > 50:
    q = [float(x) for x in g.mid.quantile([.25, .5, .75])]; m = float(g.mid.mean()); k = 9.49 / m; LG = np.log(g[['h1', 'h2', 'h3']].to_numpy(float)); msb = 3 * LG.mean(1).var(ddof=1); msw = ((LG - LG.mean(1, keepdims=True)) ** 2).sum() / (2 * len(LG)); ours = [g.mid.mean(), *np.quantile(g.mid, [0, .25, .5, .75, 1])]
    up = lambda d: None if not len(d) else float(1 - np.minimum(d.left, 60 * d.person * k).sum() / (60 * d.person * k).sum()); R['hours_check'] = dict(n=len(g), mean=m, sd=float(g.mid.std()), quartiles=q, low=float(g.mid.min()), high=float(g.mid.max()), published=dict(mean=9.49, sd=13.75, quartiles=[2.38, 5., 10.], low=.5, high=100., authors_mean=404 / 60), factor=float(k), factor_authors=float(404 / 60 / m), icc_log=float((msb - msw) / (msb + 2 * msw)), total_published=9.49 * 220, saved_if_only_hours_wrong={n: up(d) for n, d in (('everyday', E), ('hard', Q), *GT.items())}, saved_if_shorter={n: None if not len(d) else float(1 - np.minimum(d.left, 30 * d.person).sum() / (30 * d.person).sum()) for n, d in (('everyday', E), ('hard', Q), *GT.items())})
for lay in ('everyday', 'hard'):
    g = hr[(hr.layer == lay)]; g = g[pd.to_numeric(g.author, errors='coerce').notna()]
    if len(g) > 20: R.setdefault('hours_author', {})[lay] = dict(n=len(g), rho=C.spearman(g.author.astype(float), g.mid), author_median=float(g.author.astype(float).median()), ours_median=float(g.mid.median()), author_mean=float(g.author.astype(float).mean()), ours_mean=float(g.mid.mean()))
ex = pd.read_csv(H / 'ext/externals.csv'); z = E.merge(ex[['id', 'web_human_hours', 'api_human_hours', 'use_n', 'use_success', 'beta_gpt4', 'beta_human']], on='id', how='left'); hh = z[['web_human_hours', 'api_human_hours']].mean(axis=1); k = hh.notna() & (z.use_n >= 50)
if k.sum() > 20: R['hours_index'] = dict(n=int(k.sum()), rho=C.spearman(z.person[k], hh[k]), rho_ci=C.ci(C.pair_boot(C.spearman, z.person[k], hh[k], nb=NB, k=61)), index_median=float(hh[k].median()), ours_median=float(z.person[k].median()))

# ---- weights and missing results, as in the plan's section 7
def weights(d):
    w1 = (d.im * d.rt).fillna((d.im * d.rt).median()); w1 = w1 / w1.groupby(d.occ).transform('sum'); per = d.groupby(d.occ.str[:7]).occ.transform('nunique'); return {'importance within occupations': w1, 'employment': (d.emp / per).fillna(0) * w1, 'each occupation equal': 1 / d.groupby('occ').id.transform('size')}
if len(E): R['weighted'] = {n: dict(saved=float(total(E, w)), none=float((E.none * w).sum() / w.sum()), n_matter=float((E.n_matter * w).sum() / w.sum()), worse=float((E.worse * w).sum() / w.sum())) for n, w in weights(E).items()}; miss = DD.positions - len(E); R['missing_time'] = dict(not_in_data=int(miss), none_worst=float(E.none.sum() / (len(E) + miss)), saved_worst=float(1 - (E.left.sum() + miss * 60 * E.person.mean()) / (60 * E.person.sum() + miss * 60 * E.person.mean())))

# ---- the three measures side by side, for every way of cutting the sample (x)
def three(d):
    """the three measures for one group of work, with bootstrap intervals over occupations (for GDPval over tasks) where the group has at least 5 of them"""
    d1 = d[d.saved.notna()]; n = len(d); g = 'occ' if d.layer.iloc[0] != 'gdpval' else None; nb = min(NB, 2000)
    o = dict(n=n, occupations=int(d.occ.nunique()), saved=float(total(d1)) if len(d1) else None, none=float(d1.none.mean()) if len(d1) else None, none_ci=C.wilson(int(d1.none.sum()), len(d1)) if len(d1) else None, said=float(d1.said.mean()) if len(d1) else None, n_matter=float(d.n_matter.mean()), clean=float(1 - d.matter.mean()), clean_ci=C.wilson(int(n - d.matter.sum()), n), worse=float(d.worse.mean()), worse_median=float(d.worse.median()), hours=float(d1.person.median()) if len(d1) else None, left_mean=float(d1.left.mean()) if len(d1) else None, left_median=float(d1.left.median()) if len(d1) else None)
    if (d.occ.nunique() if g else n) >= 5: B = C.cluster_draws(d.occ if g else np.arange(n), nb, 90).astype(float); o.update(n_matter_ci=C.ci(C.wmean(d.n_matter, B)), worse_ci=C.ci(C.wmean(d.worse, B)))
    if len(d1) and (d1.occ.nunique() if g else len(d1)) >= 5: B = C.cluster_draws(d1.occ if g else np.arange(len(d1)), nb, 91).astype(float); o.update(saved_ci=C.ci(totals(d1, B)))
    return o
R['three'] = {n: three(d) for n, d in (('everyday', E0), ('hard', Q0), *G.items()) if len(d)}; CUT = {}
EXT = (('spreadsheet', '.xlsx .xls .ods .csv'), ('slides', '.pptx .odp'), ('document', '.docx .odt .pdf .rtf'), ('drawing or image', '.dxf .svg .png .jpg .stl .step .dwg'), ('program', '.py .sql .js .ts .java .c .cpp .sh .r .ps1 .html'), ('sound', '.mp3 .wav .mid .musicxml'))
for n, d in (('everyday', E0), ('hard', Q0)):
    if not len(d): continue
    d['main'] = d.ext.fillna('').map(lambda s: next((m for m, k in EXT if set(k.split()) & set(s.split())), 'other')); band = pd.cut(d.person, [0, 2, 4, 8, 16, 1e9], labels=['up to 2', '2 to 4', '4 to 8', '8 to 16', 'over 16']); CUT[n] = dict(kind={str(k): three(x) for k, x in d.groupby('kind')} if d.kind.notna().any() else {}, hours={str(k): three(x) for k, x in d.groupby(band, observed=True)}, zone={str(int(k)): three(x) for k, x in d.groupby('zone')}, file={k: three(x) for k, x in d.groupby('main')}, fam={k: three(x) for k, x in d.groupby('fam')})
R['cuts'] = CUT
# ---- ceiling (additions 02:57, point 1): how much variance there is, and its split, for each measure
R['variance'] = {f'{n}: {c}': jag(d, n, c, 30 + k) or dict(variance=float(d[c].var()), n=len(d), note='no split: too few occupations with several tasks or too few pieces graded twice') for n, d in (('everyday', E0), ('hard', Q0)) if len(d) for k, c in enumerate(('standing', 'matter', 'logn')) if d[c].notna().all()}
for n, d in (('everyday', E), ('hard', Q)):
    for k, c in enumerate(('S', 'none')):
        if len(d): R['variance'][f'{n}: {c}'] = jag(d, n, c, 36 + k) or dict(variance=float(d[c].var()), n=len(d), note='no split: too few occupations with several tasks or too few pieces graded twice')

# ---- how much a manager could have known (additions 02:40, point 1)
def known(d, col, layer, k=70):
    """out-of-fold R2 of a ridge regression on what is visible before the work is handed over, divided by the share of variance that is not grading noise"""
    d = d[d[col].notna()].merge(ex[['id', 'beta_gpt4', 'beta_human']], on='id', how='left', suffixes=('', '_x')).reset_index(drop=True); y = d[col].to_numpy(float); n = len(d)
    if n < 200 or y.var() == 0: return None
    num = d[['lh', 'zone', 'im', 'fr', 'beta_gpt4', 'beta_human']].astype(float); num = num.fillna(num.median()).fillna(0); num = (num - num.mean()) / num.std().replace(0, 1); cat = pd.get_dummies(d[['fam', 'kind', 'main']].astype(str)).astype(float); Xb = np.c_[num, cat]; q = noise(layer, col); rel = 1 - (q.mean() / y.var() if len(q) > 4 else 0); r = C.rng(k); lam = np.array([1, 3, 10, 30, 100, 300, 1000.])
    def ridge(Xt, yt, Xv, l): m, v = Xt.mean(0), yt.mean(); Xc = Xt - m; return v + (Xv - m) @ np.linalg.solve(Xc.T @ Xc + l * np.eye(Xt.shape[1]), Xc.T @ (yt - v))
    def oof(gr, peers):
        u = np.unique(gr); fo = dict(zip(u, r.permutation(len(u)) % 10)); f = np.array([fo[g] for g in gr]); pred = np.zeros(n)
        def feats(tr):
            if not peers: return Xb
            s = pd.Series(np.where(tr, y, np.nan)).groupby(d.occ); tot, cnt = s.transform('sum').to_numpy(), s.transform('count').to_numpy(); own = np.where(tr, y, 0); c = cnt - tr; mu = y[tr].mean(); pm = np.where(c > 0, (tot - own + 2 * mu) / np.maximum(c + 2, 1), mu); return np.c_[Xb, (pm - mu) / max(np.std(y[tr]), 1e-9), c > 0]
        for j in range(10):
            tr = f != j; Xf = feats(tr); g2 = np.array([fo[g] for g in gr]) % 5; er = []
            for l in lam: er.append(sum(((y[(g2 == h) & tr] - ridge(Xf[tr & (g2 != h)], y[tr & (g2 != h)], Xf[tr & (g2 == h)], l)) ** 2).sum() for h in range(5) if (tr & (g2 == h)).any()))
            pred[~tr] = ridge(Xf[tr], y[tr], Xf[~tr], lam[int(np.argmin(er))])
        return 1 - ((y - pred) ** 2).sum() / ((y - y.mean()) ** 2).sum()
    a, b = oof(d.occ.to_numpy(), False), oof(np.arange(n), True); ok = rel > .1; return dict(n=n, r2_new_occupation=float(a), r2_with_peers=float(b), reliable=float(rel), known_new_occupation=float(min(1, max(a, 0) / rel)) if ok else None, known_with_peers=float(min(1, max(b, 0) / rel)) if ok else None, n_twice=len(q))
R['known'] = {f'{n}: {c}': known(d, c, n) for n, d in (('everyday', E0), ('hard', Q0)) if len(d) for c in ('standing', 'n_matter', 'S')}

# ---- different mistakes, or only fewer (additions 02:40, point 2)
M = DD.M; mm = M[(M.layer == 'gdpval') & (M.grading == 1) & (M.matters == 1)]; ids = sorted(set(G[ML].index) & set(G[PEOPLE].index)); MIX = {}
if len(ids) > 20:
    kn = sorted(mm.kind.dropna().unique()); tab = {v: mm[(mm.variant == v) & mm.id.isin(ids)].groupby(['id', 'kind']).size().unstack(fill_value=0).reindex(index=ids, columns=kn, fill_value=0).to_numpy(float) for v in (PEOPLE, ML)}; B = C.cluster_draws(np.array(ids), NB, 2).astype(float)
    for v, t in tab.items(): b = B @ t; MIX[v] = dict(total=int(t.sum()), per_piece=float(t.sum() / len(ids)), kinds={k: dict(n=int(t[:, i].sum()), share=float(t[:, i].sum() / max(t.sum(), 1)), ci=C.ci(b[:, i] / b.sum(1)), per_piece=float(t[:, i].mean()), pieces=float((t[:, i] > 0).mean())) for i, k in enumerate(kn)})
    ba, bh = B @ tab[ML], B @ tab[PEOPLE]; MIX['difference in shares'] = {k: dict(est=MIX[ML]['kinds'][k]['share'] - MIX[PEOPLE]['kinds'][k]['share'], ci=C.ci(ba[:, i] / ba.sum(1) - bh[:, i] / bh.sum(1))) for i, k in enumerate(kn)}; MIX['ratio'] = {k: float(tab[PEOPLE][:, i].sum() / max(tab[ML][:, i].sum(), 1)) for i, k in enumerate(kn)}; MIX['n'] = len(ids)
m1 = M[(M.layer == 'everyday') & (M.variant == 'careful') & (M.grading == 1) & M.id.isin(E0.id)]; MIX['everyday'] = dict(total=int(m1.matters.sum()), all=len(m1), kinds={k: dict(n=int(x.matters.sum()), share=float(x.matters.sum() / max(m1.matters.sum(), 1)), pieces=float(x[x.matters == 1].id.nunique() / max(len(E0), 1))) for k, x in m1.groupby('kind')})
if len(Q0): m2 = M[(M.layer == 'hard') & (M.variant == 'careful') & (M.grading == 1) & M.id.isin(Q0.id)]; MIX['hard'] = dict(total=int(m2.matters.sum()), all=len(m2), kinds={k: dict(n=int(x.matters.sum()), share=float(x.matters.sum() / max(m2.matters.sum(), 1)), pieces=float(x[x.matters == 1].id.nunique() / max(len(Q0), 1))) for k, x in m2.groupby('kind')})
R['mix'] = MIX

# ---- what each part of the grading does (additions 02:40, point 3). Gradings: 0 = the checker of a GDPval piece had no worked answers, -1 = the checker had them and graders could still read the AI's covering note, 1 = final.
# For the AI's pieces both things changed, one after the other: 0 -> -1 is the effect of the answers, -1 -> 1 that of hiding the note and 0 -> 1 both together. The professionals have no note, so for them 0 -> 1 is the effect of the answers.
PT = {}
def step(a, b, name):
    q = F[F.grading == a].merge(F[F.grading == b], on=['id', 'layer', 'variant'], suffixes=('_b', '_a'))      # F: the gradings as they were before any piece was graded again with the AI's message
    for (lay, v), x in q.groupby(['layer', 'variant']):
        if len(x) < 8: continue
        nm = 'worked answers and note hidden' if a == 0 and b == 1 and v != PEOPLE else name
        dn, ds = (x.n_matter_a - x.n_matter_b).to_numpy(float), (x.standing_b - x.standing_a).to_numpy(float); B = C.cluster_draws(x.id, NB, 80); PT[f'{nm}: {lay}: {v}'] = dict(n=len(x), mistakes_before=float(x.n_matter_b.mean()), mistakes_after=float(x.n_matter_a.mean()), change=float(dn.mean()), change_ci=C.ci(C.wmean(dn, B)), worse_before=float(100 - x.standing_b.mean()), worse_after=float(100 - x.standing_a.mean()), worse_change=float(ds.mean()), worse_change_ci=C.ci(C.wmean(ds, B)))
step(0, -1, 'worked answers'); step(0, 1, 'worked answers'); step(-1, 1, 'covering note hidden'); R['repairs'] = PT

# ---- when checking pays (additions 02:40, point 5): every piece is checked for 54.5, 109 or 218 minutes, or for 27% of its hours; then only what is left is mended, or (worst case) all work with a mistake that matters is done again from scratch
def pays(d):
    T_, L_, m = 60 * d.person.to_numpy(float), d.left.to_numpy(float), d.matter.to_numpy(float); o = {}
    for n, c in (('none', 0.), ('read', d.reading.to_numpy(float)), ('54.5', 54.5), ('109', 109.), ('218', 218.), ('27%', T_ * 109 / 404)): mend, redo = c + L_, c + m * T_; o[n] = dict(mend_saved=float(1 - mend.sum() / T_.sum()), mend_pays=float((mend < T_).mean()), redo_saved=float(1 - redo.sum() / T_.sum()), redo_pays=float((redo < T_).mean()), only_if_it_pays=float(1 - np.minimum(mend, T_).sum() / T_.sum()))
    return dict(n=len(d), hours=float(d.person.median()), **o)
HB = [0, 2, 4, 8, 16, 1e9]; HL = ['up to 2', '2 to 4', '4 to 8', '8 to 16', 'over 16']
R['checking'] = {n: dict(all=pays(d), by_hours={str(k): pays(x) for k, x in d.groupby(pd.cut(d.person, HB, labels=HL), observed=True)}) for n, d in (('everyday', E), ('hard', Q), *GT.items()) if len(d)}

# ---- same jobs only (additions 02:40, point 4): predictions 1 and 2 on the everyday assignments of the occupations that GDPval covers
if len(hp):
    jobs = set(G[PEOPLE].occ); s, st_ = E0[E0.occ.isin(jobs)], E[E.occ.isin(jobs)]
    if len(s) > 10:
        Bs, Bt, Bg, Bh = C.cluster_draws(s.occ, NB, 81).astype(float), C.cluster_draws(st_.occ, NB, 81).astype(float), C.cluster_draws(G[PEOPLE].index, NB, 2).astype(float), C.cluster_draws(hp.index, NB, 2).astype(float); o = dict(n=len(s), occupations=int(s.occ.nunique()))
        for c, d, b1, g, b2 in (('std', s, Bs, G[PEOPLE], Bg), ('matter', s, Bs, G[PEOPLE], Bg), ('n_matter', s, Bs, G[PEOPLE], Bg), ('worse', s, Bs, G[PEOPLE], Bg), ('none', st_, Bt, hp, Bh)): z = C.wmean(d[c], b1) - C.wmean(g[c], b2); o[c] = dict(everyday=float(d[c].mean()), people=float(g[c].mean()), est=float(d[c].mean() - g[c].mean()), ci=C.ci(z), p=C.pboot(z))
        z = totals(st_, Bt) - totals(hp, Bh); o['saved'] = dict(everyday=float(total(st_)), people=float(total(hp)), est=float(total(st_) - total(hp)), ci=C.ci(z), p=C.pboot(z)); R['same_jobs'] = o

# ---- graders that lean toward AI, in terms of time (x): the plan's correction (section 5) with the share of hours left in place of standing. d = points of the share of hours to add to what is left of the AI's work, so that the older models' work leaves no more to do than the professional's on the published share of tasks
RATE = {O45: (.631, 220), O47: (.803, 220)}; DJ = {v: (lambda j: j.share_left_h - j.share_left_a)(GT[v].join(hp, how='inner', lsuffix='_a', rsuffix='_h')) for v in (ML, O45, O47)} if len(hp) else {}
if DJ and all(len(x) > 20 for x in DJ.values()):
    an = {v: dict(n=len(DJ[v]), no_more=C.above(DJ[v], 0), published=r_, take_off=C.lean(DJ[v], r_)) for v, (r_, n_) in RATE.items()}; d0 = float(np.mean([x['take_off'] for x in an.values()])); ids = sorted(set().union(*(set(x.index) for x in DJ.values()))); r = C.rng(82); o = []
    for b in range(NB): s = pd.Index(r.choice(ids, len(ids))); o.append(np.mean([C.lean(DJ[v][s[s.isin(DJ[v].index)]], np.clip(r.binomial(n_, r_) / n_, .02, .98)) for v, (r_, n_) in RATE.items()]))
    R['lean_time'] = dict(anchors=an, take_off=d0, take_off_ci=C.ci(o), gdpval_no_more=C.above(DJ[ML], 0), gdpval_no_more_corrected=C.above(DJ[ML], d0), saved_gdpval=LEV[ML]['saved'], saved_gdpval_corrected=LEV[ML]['saved'] - d0, saved_everyday=LEV['everyday']['saved'] if LEV['everyday'] else None, saved_everyday_corrected=LEV['everyday']['saved'] - d0 if LEV['everyday'] else None, tipping_gdpval=float(np.median(DJ[ML])))

# ---- how the three measures go together, how time saved is spread, and what is left to do (x)
R['together'] = {n: {f'{a} and {b}': C.spearman(d[a], d[b]) for a, b in (('S', 'n_matter'), ('S', 'worse'), ('n_matter', 'worse'), ('said', 'matter'))} | dict(said_if_clean=float(d.said[d.matter == 0].mean()) if (d.matter == 0).any() else None, said_if_mistake=float(d.said[d.matter == 1].mean()) if (d.matter == 1).any() else None, clean_but_work_left=float(((d.matter == 0) & (d.said == 0)).mean()), said_with_mistake=int((d.said * d.matter).sum()), all_three_with_mistake=int(((d.nothing == 3) & (d.matter == 1)).sum()), n=len(d)) for n, d in (('everyday', E), ('hard', Q), *GT.items()) if len(d) > 10}
R['spread'] = {n: dict(n=len(d), **{f'at least {int(100 * c)}%': float((d.saved >= c - 1e-9).mean()) for c in (.5, .75, .9, .95, .99)}, under_half=float((d.saved < .5).mean()), quartiles=[float(x) for x in d.saved.quantile([.05, .1, .25, .5, .75])], left_minutes=[float(x) for x in d.left.quantile([.25, .5, .75, .9, .95])]) for n, d in (('everyday', E), ('hard', Q), *GT.items()) if len(d)}
if (X / 'todo.csv').exists(): td = pd.read_csv(X / 'todo.csv'); td = td[(td.left == 'some work') & (td.grading == 1) & td.variant.isin(['careful', *G])].copy(); td['g'] = np.where(td.layer == 'gdpval', td.variant, td.layer); td = td[(td.layer == 'gdpval') | td.id.isin(set(E.id) | set(Q.id))]; R['todo'] = {k: dict(judgments=int(x.groupby(['id', 'judge']).ngroups), things_per_judgment=float(x.groupby(['id', 'judge']).size().mean()), minutes_per_thing=float(x.minutes.median()), minutes_quartiles=[float(y) for y in x.minutes.quantile([.25, .5, .75])]) for k, x in td.groupby('g')}

# ---- tables for the appendix and the figures
rows = []
for n, d, k in (('everyday', E0, 1), ('hard', Q0, 41)):
    if not len(d): continue
    for f, x in CUT[n]['fam'].items(): rows.append(dict(layer=n, fam=f, family=Z.FAM[f], **{k: v for k, v in x.items() if not k.endswith('_ci')}, **{k[:-2] + e: v[j] for k, v in x.items() if k.endswith('_ci') and v for j, e in enumerate(('lo', 'hi'))}))
pd.DataFrame(rows).round(4).to_csv(OUT / 'families2.csv', index=False); oc = []
for n, d in (('everyday', E), ('hard', Q)):
    if not len(d): continue
    o, vv = by_occ(d, 'S'); o['shrunk'], o['lo'], o['hi'] = C.shrink(o.m, o.n, o.fam.map(d.groupby('fam').S.mean()), vv[1], vv[2]); x = d.groupby('occ').agg(none=('none', 'mean'), left=('left', 'sum'), person=('person', 'sum'), n_matter=('n_matter', 'mean'), worse=('worse', 'mean'), emp=('emp', 'first'), wage=('wage', 'first')).reset_index(); x['saved'] = 1 - x.left / (60 * x.person); oc.append(o.merge(x, on='occ').assign(layer=n, title=lambda q: q.occ.map(lambda c: Z.D['occ'][c]['title']), family=lambda q: q.fam.map(Z.FAM)).drop(columns='w'))
if oc: pd.concat(oc).round(4).to_csv(OUT / 'occupations2.csv', index=False)
def plain(x): return {str(k): plain(v) for k, v in x.items()} if isinstance(x, dict) else [plain(v) for v in x] if isinstance(x, (list, tuple, np.ndarray)) else (None if isinstance(x, float) and np.isnan(x) else x.item() if isinstance(x, np.generic) else x)
(OUT / 'results2.json').write_text(json.dumps(plain(R), indent=1)); print('written', OUT / 'results2.json', R['n'])
