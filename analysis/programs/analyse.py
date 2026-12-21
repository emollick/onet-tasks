"""The paper's analysis. usage: analyse.py <data dir> [--quick] [--no-prefix]     reads pieces.csv, mistakes.csv, kinds.csv; writes results.json, occupations.csv, families.csv, predictions.csv
Sections follow analysis_plan_v1.md (locked 2026-12-11 01:59 UTC) and its dated additions. Anything else is marked exploratory in results.json."""
import argparse, json, pathlib, re, sys, warnings, numpy as np, pandas as pd, core as C
warnings.filterwarnings('ignore')
a = argparse.ArgumentParser(); a.add_argument('data'); a.add_argument('--quick', action='store_true'); a.add_argument('--no-prefix', action='store_true'); a.add_argument('--out'); A = a.parse_args()
if A.quick: C.NB = 400
H = pathlib.Path(__file__).resolve().parent; X = pathlib.Path(A.data); OUT = pathlib.Path(A.out or A.data); P = pathlib.Path('/mnt/shared'); R = {}; NB = C.NB
D = json.load(open(P / 'data/onet31.json')); TASK = {int(t['id']): t for t in D['tasks']}; S = json.load(open(P / 'data/task_sort.json')); ORDER = json.load(open(P / 'code/order.json')); POS = {int(i): k for k, i in enumerate(ORDER)}
FAM = {'11': 'Management', '13': 'Business and finance', '15': 'Computer and mathematical', '17': 'Architecture and engineering', '19': 'Science', '21': 'Community and social service', '23': 'Legal', '25': 'Education and library', '27': 'Arts, design and media', '29': 'Healthcare practitioners', '31': 'Healthcare support', '33': 'Protective service', '35': 'Food preparation and serving', '37': 'Building and grounds', '39': 'Personal care and service', '41': 'Sales', '43': 'Office and administrative', '45': 'Farming, fishing and forestry', '47': 'Construction and extraction', '49': 'Installation and repair', '51': 'Production', '53': 'Transportation'}
money = lambda s: float(m.group(1).replace(',', '')) if (m := re.search(r'\$([\d,]+(?:\.\d+)?)\s*annual', s or '')) else np.nan
num = lambda s: float(m.group(1).replace(',', '')) if (m := re.search(r'([\d,]{2,})', s or '')) else np.nan
W = {}
for l in open(P / 'data/wages.jsonl'): w = json.loads(l); W[w['code']] = (money(w.get('wage')), num(w.get('emp')))

p = pd.read_csv(X / 'pieces.csv'); M = pd.read_csv(X / 'mistakes.csv'); K = pd.read_csv(X / 'kinds.csv') if (X / 'kinds.csv').exists() else None
for c in ('grade', 'standing', 'matter', 'n_matter', 'n_mistakes', 'hours'): p[c] = pd.to_numeric(p[c], errors='coerce')
p['std'] = (p.grade >= 4).astype(int); p['lh'] = np.log2(p.hours.clip(lower=.25))
from sample import first_grades; F = first_grades(p)      # changed on 2026-12-12: pieces graded twice, hurried pieces and sabotaged ones were all graded without the AI's message, so what they are compared with has to be as well


def layer(name):
    e = p[(p.layer == name) & (p.variant == 'careful') & (p.grading == 1)].drop_duplicates('id').copy()
    if not len(e): return e
    e['pos'] = e.id.map(POS); e['zone'] = pd.to_numeric(e.occ.map(lambda o: D['occ'][o].get('zone')), errors='coerce'); e['wage'] = e.occ.map(lambda o: W.get(o, (np.nan,) * 2)[0]); e['emp'] = e.occ.map(lambda o: W.get(o, (np.nan,) * 2)[1]); e['im'] = pd.to_numeric(e.id.map(lambda i: TASK[i].get('im')), errors='coerce'); e['rt'] = pd.to_numeric(e.id.map(lambda i: TASK[i].get('rt')), errors='coerce'); e['fam'] = e.occ.str[:2]
    if K is not None: e = e.merge(K[K.layer == name][['id', 'kind']], on='id', how='left')
    else: e['kind'] = np.nan
    return e


E, Q = layer('everyday'), layer('hard'); G = {v: p[(p.layer == 'gdpval') & (p.variant == v) & (p.grading == 1)].drop_duplicates('id').set_index('id') for v in ('professional', 'claude-opus-5-6', 'claude-opus-4-5', 'claude-opus-4-7')}
# ---- an unfinished run: positions up to the last one before which 99% are finished
done = np.array([i in set(E.id) for i in ORDER]); f = np.cumsum(done) / np.arange(1, len(done) + 1); cut = int(np.flatnonzero(f >= .99).max() + 1) if (f >= .99).any() else 0; R['run'] = dict(tasks=len(ORDER), finished=int(done.sum()), prefix=cut, finished_in_prefix=int(done[:cut].sum()))
if not A.no_prefix and done.mean() < .99: E = E[E.pos < cut].copy()
occs = E.occ.to_numpy(); R['run'].update(used=len(E), occupations=int(E.occ.nunique()), families=int(E.fam.nunique()), multi=int((E.occ.value_counts() > 1).sum()))
WE = C.cluster_draws(occs, NB, 1); hp = G['professional']; WG = C.cluster_draws(hp.index, NB, 2)


def two(col):
    b1, b2 = C.wmean(E[col], WE), C.wmean(hp[col], WG); d = b1 - b2; return dict(everyday=float(E[col].mean()), everyday_ci=C.ci(b1), people=float(hp[col].mean()), people_ci=C.ci(b2), est=float(E[col].mean() - hp[col].mean()), ci=C.ci(d), p=C.pboot(d), n=len(E), n_people=len(hp))


T = {}
T['1 level, standard'] = two('std'); T['2 level, mistakes'] = two('matter')
# ---- 3 where the variance lies
g2 = F[(F.layer == 'everyday') & (F.variant == 'careful') & (F.grading == 2)].drop_duplicates('id').merge(F[(F.layer == 'everyday') & (F.variant == 'careful') & (F.grading == 1)].drop_duplicates('id'), on='id', suffixes=('2', '1'))
def jag(col, k):
    q = ((g2[col + '1'] - g2[col + '2']) ** 2 / 2).to_numpy(float)
    if len(q) < 5 or (E.occ.value_counts() > 1).sum() < 20: return None
    nd = C.pair_boot(lambda z: z.mean(), q, nb=500, k=k); r, d = C.jagged(E[col].to_numpy(float), E.fam, E.occ, q.mean(), nd, nb=NB, k=k); r.update(n_twice=len(q), p=float(max(1, (d >= .25).sum()) / len(d))); return r
T['3 jagged inside jobs'] = jag('standing', 3) or dict(note='needs occupations with more than one task')
# ---- 4 kinds of work
if K is not None and E.kind.notna().all():
    ks = sorted(E.kind.unique()); Z = np.c_[[(E.kind == k).to_numpy(float) for k in ks]].T; b, V, df = C.ols(E.standing, Z, occs); sh = E.kind.value_counts()
    def versus(k): c = np.array([1. if x == k else -sh[x] / sh.drop(k).sum() for x in ks]); return C.contrast(b, V, df, c)
    x, y = versus('draw'), versus('record'); T['4 kind of work'] = dict(draw=x, record=y, p=max(x['p'], y['p']), means={k: C.contrast(b, V, df, [float(k == x) for x in ks]) for k in ks}, n={k: int(sh[k]) for k in ks})
# ---- 5 size
b, V, df = C.ols(E.standing, np.c_[np.ones(len(E)), E.lh], occs); T['5 size'] = dict(C.contrast(b, V, df, [0, 1]), n=len(E))
# ---- 6 demanding against everyday, same statement
if len(Q):
    both = Q.merge(p[(p.layer == 'everyday') & (p.variant == 'careful') & (p.grading == 1)].drop_duplicates('id'), on='id', suffixes=('_h', '_e')); old = {int(x.name.split('.')[0]) for x in (P / 'run1/t').glob('*.zst')}
    def pair(q, k): d = (q.standing_h - q.standing_e).to_numpy(float); bt = C.wmean(d, C.cluster_draws(q.id, NB, k)); return dict(est=float(d.mean()), ci=C.ci(bt), p=C.pboot(bt), n=len(q), hard=float(q.standing_h.mean()), everyday=float(q.standing_e.mean()), matter_hard=float(q.matter_h.mean()), matter_everyday=float(q.matter_e.mean()), std_hard=float(q.std_h.mean()), std_everyday=float(q.std_e.mean()))
    f1 = both[both.id.isin(old)]; T['6 difficulty'] = pair(f1 if len(f1) >= 30 else both, 6); R['difficulty_all'] = pair(both, 7)
# ---- 7 preparation
o = E.groupby('occ').agg(m=('standing', 'mean'), n=('id', 'size'), zone=('zone', 'first'), lh=('lh', 'mean'), matter=('matter', 'mean'), fam=('fam', 'first'), wage=('wage', 'first'), emp=('emp', 'first')).reset_index(); vv = C.Nested(E.standing, E.fam, E.occ).fit() if (o.n > 1).sum() >= 20 else np.array([0, 0, E.standing.var()]); o['w'] = 1 / (vv[1] + vv[2] / o.n); z = o[o.zone.notna()]
b, V, df = C.ols(z.m, np.c_[np.ones(len(z)), z.zone], None, z.w); T['7 preparation'] = dict(C.contrast(b, V, df, [0, 1]), n=len(z)); b, V, df = C.ols(z.m, np.c_[np.ones(len(z)), z.zone, z.lh], None, z.w); R['preparation_given_hours'] = dict(C.contrast(b, V, df, [0, 1, 0]), n=len(z))
b, V, df = C.ols(z.m, np.c_[np.ones(len(z)), z.zone], z.fam, z.w); fe = sorted(set(z.fam)); b2, V2, df2 = C.ols(z.m, np.c_[z.zone, np.array([(z.fam == k).to_numpy(float) for k in fe]).T], z.fam, z.w); R['preparation_by_family'] = dict(clustered=C.contrast(b, V, df, [0, 1]), within=C.contrast(b2, V2, df2, [1] + [0] * len(fe)))
# ---- 8 exposure
Y = pd.read_csv(H / 'ext/occ_external.csv'); o = o.merge(Y[['occ', 'dv_rating_beta', 'human_rating_beta']], on='occ', how='left'); z = o[o.dv_rating_beta.notna()]; d = C.pair_boot(C.spearman, z.m, z.dv_rating_beta, nb=NB, k=8); T['8 exposure is not performance'] = dict(est=C.spearman(z.m, z.dv_rating_beta), ci=C.ci(d), p=float(max(1, (abs(d) > .2).sum()) / len(d)), n=len(z))
# ---- 9 AI-written against human-written assignments
q = G['claude-opus-5-6'].reset_index(); s = E[E.occ.isin(set(q.occ))]; u = pd.concat([q.assign(gdp=1), s.assign(gdp=0)]); u = u[u.hours.notna()]; oc = sorted(set(u.occ)); Z = np.c_[u.gdp, u.lh, np.array([(u.occ == k).to_numpy(float) for k in oc]).T]; b, V, df = C.ols(u.matter, Z, u.occ); T['9 AI-written assignments'] = dict(C.contrast(b, V, df, [1, 0] + [0] * len(oc)), n_gdpval=len(q), n_everyday=len(s), raw_gdpval=float(q.matter.mean()), raw_everyday=float(s.matter.mean()) if len(s) else None, occupations=int(len(set(q.occ) & set(s.occ))))
adj = C.holm({k: v['p'] for k, v in T.items() if 'p' in v}); SIGN = {'1': '>', '2': '<', '3': 'range', '4': 'both', '5': '<', '6': '<', '7': '<', '8': 'range', '9': '>'}
for k, v in T.items():
    if 'p' not in v: continue
    v['p_holm'] = adj[k]; s = SIGN[k[0]]; right = dict(zip('12345679', [0] * 8)) and (v['est'] > 0 if s == '>' else v['est'] < 0 if s == '<' else v['draw']['est'] < 0 < v['record']['est'] if s == 'both' else v['between'] < .25 if k[0] == '3' else abs(v['est']) < .2); v['direction_as_predicted'] = bool(right); v['held'] = bool(right and adj[k] < .05)
R['predictions'] = T

# ---- graders that lean toward AI (plan, section 5)
RATE = {'claude-opus-4-5': (.631, 220), 'claude-opus-4-7': (.803, 220)}; L = {}; B = {}; r = C.rng(50)
def diffs(v, col='standing'): j = G[v].join(hp, how='inner', lsuffix='_a', rsuffix='_h'); return (j[col + '_a'] - j[col + '_h']).dropna()
DF = {v: diffs(v) for v in RATE}; ML = diffs('claude-opus-5-6'); med = float(hp.standing.median())
if all(len(x) > 20 for x in DF.values()) and len(ML) > 20:
    for v, (rate, n) in RATE.items(): L[v] = dict(n=len(DF[v]), judged=C.above(DF[v], 0), published=rate, take_off=C.lean(DF[v], rate))
    d0 = np.mean([x['take_off'] for x in L.values()]); ids = sorted(set(ML.index) | set(DF['claude-opus-4-5'].index) | set(DF['claude-opus-4-7'].index)); out = []
    for b in range(NB):
        s = pd.Index(r.choice(ids, len(ids))); t = [C.lean(x[s[s.isin(x.index)]], np.clip(r.binomial(n, rate) / n, .02, .98)) for x, (rate, n) in ((DF[v], RATE[v]) for v in RATE)]; m = ML[s[s.isin(ML.index)]]; w = WE[b % len(WE)]; hm = np.median(hp.standing[s[s.isin(hp.index)]]); td = np.mean(t); out.append([*t, td, C.smooth_above(m, td), (w * ((E.standing - td) >= hm)).sum() / w.sum(), np.median(m)])
    out = np.array(out); R['lean'] = dict(anchors=L, take_off=float(d0), take_off_ci=C.ci(out[:, 2]), gdpval_raw=C.above(ML, 0), gdpval_corrected=C.smooth_above(ML, d0), gdpval_corrected_ci=C.ci(out[:, 3]), everyday_raw=float((E.standing >= med).mean()), everyday_corrected=float((E.standing - d0 >= med).mean()), everyday_corrected_ci=C.ci(out[:, 4]), median_professional=med, tipping_gdpval=float(np.median(ML)), tipping_everyday=float(np.median(E.standing) - med), by_anchor={v: dict(gdpval=C.smooth_above(ML, x['take_off']), everyday=float((E.standing - x['take_off'] >= med).mean())) for v, x in L.items()}, wins_only_opus45=C.lean(DF['claude-opus-4-5'], .48))
R['gdpval'] = {v: dict(n=len(g), matter=float(g.matter.mean()), matter_ci=C.wilson(int(g.matter.sum()), len(g)), n_matter=float(g.n_matter.mean()), std=float(g['std'].mean()), std_ci=C.wilson(int(g['std'].sum()), len(g)), standing=float(g.standing.mean()), hours=float(g.hours.median()), grades={int(k): int(n) for k, n in g.grade.value_counts().sort_index().items()}) for v, g in G.items() if len(g)}
j = G['claude-opus-5-6'].join(hp, how='inner', lsuffix='_a', rsuffix='_h')
if len(j): dm = (j.matter_a - j.matter_h).to_numpy(float); bt = C.wmean(dm, C.cluster_draws(j.index, NB, 9)); dn = (j.n_matter_a - j.n_matter_h).to_numpy(float); bn = C.wmean(dn, C.cluster_draws(j.index, NB, 9)); R['gdpval_pair'] = dict(n=len(j), est=float(dm.mean()), ci=C.ci(bt), p=C.pboot(bt), count=float(dn.mean()), count_ci=C.ci(bn), only_ai=int(((j.matter_a == 1) & (j.matter_h == 0)).sum()), only_human=int(((j.matter_a == 0) & (j.matter_h == 1)).sum()), both=int(((j.matter_a == 1) & (j.matter_h == 1)).sum()))
pl = p[(p.layer == 'gdpval') & (p.grading == 0)].merge(p[(p.layer == 'gdpval') & (p.grading == 1)], on=['id', 'variant'], suffixes=('_0', '_1'))
if len(pl): R['answers_matter'] = {v: dict(n=len(x), before=float(x.n_matter_0.mean()), after=float(x.n_matter_1.mean()), any_before=float(x.matter_0.mean()), any_after=float(x.matter_1.mean())) for v, x in pl.groupby('variant')}

# ---- do the grades mean anything (plan, section 6)
V = {}
for lay in ('everyday', 'hard'):
    c0 = F[(F.layer == lay) & (F.grading == 1)].pivot_table(index='id', columns='variant', values='standing', aggfunc='first')
    for v in ('hurried', 'sabotaged'):
        if v in c0: x = c0[['careful', v]].dropna(); w = np.where(x.careful > x[v], 1., np.where(x.careful == x[v], .5, 0.)); V[f'{lay}: careful over {v}'] = dict(share=float(w.mean()), ties=int((w == .5).sum()), n=len(w), ci=C.ci(C.pair_boot(lambda q: q.mean(), w, nb=NB, k=11)), gap=float((x.careful - x[v]).mean()))
    c2 = F[(F.layer == lay) & (F.variant == 'careful') & (F.grading == 2)].drop_duplicates('id').merge(F[(F.layer == lay) & (F.variant == 'careful') & (F.grading == 1)].drop_duplicates('id'), on='id', suffixes=('2', '1'))
    if len(c2) > 9: V[f'{lay}: graded twice'] = dict(n=len(c2), icc=C.icc(c2.standing1, c2.standing2), icc_ci=C.ci(C.pair_boot(C.icc, c2.standing1, c2.standing2, nb=NB, k=12)), kappa_standard=C.kappa(c2.std1, c2.std2), kappa_matter=C.kappa(c2.matter1, c2.matter2), same_matter=float((c2.matter1 == c2.matter2).mean()), mean_abs=float((c2.standing1 - c2.standing2).abs().mean()), icc_count=C.icc(c2.n_matter1, c2.n_matter2))
R['validity'] = V
if (X / 'planted.csv').exists(): q = pd.read_csv(X / 'planted.csv'); R['planted'] = {str(k): dict(n=len(x), found=float(x.found.mean()), ci=C.wilson(int(x.found.sum()), len(x)), as_matter=float(x.found_matters.mean())) for k, x in q.groupby('size')}; se = R['planted'].get('serious', {}).get('found'); R['matter_rogan'] = C.rogan(E.matter.mean(), se) if se else None

# ---- levels, weights, missing results (plan, section 7)
lev = {}
for c, n in (('matter', 'with a mistake that matters'), ('std', 'at professional standard'), ('n_matter', 'mistakes that matter, mean'), ('n_mistakes', 'confirmed mistakes, mean'), ('standing', 'standing, mean')): bt = C.wmean(E[c], WE); lev[c] = dict(label=n, est=float(E[c].mean()), ci=C.ci(bt))
lev['good_enough'] = float((E.grade >= 3).mean()); lev['unsafe'] = float((E.grade == 1).mean()); lev['grades'] = {int(k): int(v) for k, v in E.grade.value_counts().sort_index().items()}; lev['clean'] = float((E.n_mistakes == 0).mean()); lev['counts'] = {str(k): float(((E.n_matter == k) if k < 4 else (E.n_matter >= 4)).mean()) for k in range(5)}; lev['standing_median'] = float(E.standing.median())
w1 = (E.im * E.rt).fillna((E.im * E.rt).median()); w1 = w1 / w1.groupby(E.occ).transform('sum'); soc = E.occ.str[:7]; per = E.groupby(soc).occ.transform('nunique'); w2 = (E.emp / per).fillna(0) * w1
lev['weighted'] = {n: {c: float((E[c] * w).sum() / w.sum()) for c in ('matter', 'std', 'standing', 'n_matter')} for n, w in (('importance within occupations', w1), ('employment', w2), ('each occupation equal', 1 / E.groupby('occ').id.transform('size')))}; lev['employment_missing'] = int(E[E.emp.isna()].occ.nunique()); R['level'] = lev
fails = []
for q in sorted((P / 'run2/failed').glob('*.jsonl')) if (P / 'run2/failed').exists() else []: fails += [json.loads(l) for l in open(q)]
fin = set(p[p.layer == 'everyday'].id); last = {x['id']: x['stage'] for x in fails if x['id'] not in fin}; lo = pd.read_csv(X / 'left_out.csv') if (X / 'left_out.csv').exists() else pd.DataFrame(dict(what=[], why=[])); miss = (cut if done.mean() < .99 and not A.no_prefix else len(ORDER)) - len(E); R['missing'] = dict(never_finished=len(last), stages=dict(pd.Series(last).value_counts()) if last else {}, left_out=len(lo), not_in_data=int(miss), matter_worst_case=float((E.matter.sum() + miss) / (len(E) + miss)), std_worst_case=float(E['std'].sum() / (len(E) + miss))); R['missing']['stages'] = {k: int(v) for k, v in R['missing']['stages'].items()}

# ---- exploratory
XP = {}
M1 = M[(M.layer == 'everyday') & (M.variant == 'careful') & (M.grading == 1) & M.id.isin(E.id)]; XP['mistakes'] = dict(total=len(M1), matter=int(M1.matters.sum()), kinds={k: dict(all=int(len(x)), matter=int(x.matters.sum()), per100=float(100 * x.matters.sum() / len(E)), tasks=float(x[x.matters == 1].id.nunique() / len(E))) for k, x in M1.groupby('kind')})
for c in ('matter', 'n_matter'): XP[f'jagged_{c}'] = jag(c, 30 + len(c))
XP['hours'] = dict(median=float(E.hours.median()), q=[float(x) for x in E.hours.quantile([.1, .25, .75, .9])], mean=float(E.hours.mean())); XP['minutes'] = dict(median=float(E.secs.median() / 60), q=[float(x / 60) for x in E.secs.quantile([.25, .75, .95])]); XP['speed'] = float((E.hours * 3600 / E.secs).median()); XP['out_tokens'] = float(E.out.median())
XP['cost'] = dict(median=float(E.cost.median()), mean=float(E.cost.mean())); wg = E.hours * E.wage / 2080; XP['wage_cost'] = dict(median=float(wg.median()), mean=float(wg.mean()), n=int(wg.notna().sum()))
band = pd.cut(E.hours, [0, 1, 2, 4, 8, 1e9], labels=['up to 1', '1 to 2', '2 to 4', '4 to 8', 'over 8']); XP['by_hours'] = {str(k): dict(n=len(x), matter=float(x.matter.mean()), ci=C.wilson(int(x.matter.sum()), len(x)), std=float(x['std'].mean()), standing=float(x.standing.mean()), n_matter=float(x.n_matter.mean())) for k, x in E.groupby(band, observed=True)}; XP['by_zone'] = {str(int(k)): dict(n=len(x), matter=float(x.matter.mean()), ci=C.wilson(int(x.matter.sum()), len(x)), standing=float(x.standing.mean()), hours=float(x.hours.median())) for k, x in E.groupby('zone')}
if E.kind.notna().any(): XP['by_kind'] = {k: dict(n=len(x), matter=float(x.matter.mean()), ci=C.wilson(int(x.matter.sum()), len(x)), std=float(x['std'].mean()), standing=float(x.standing.mean()), n_matter=float(x.n_matter.mean()), hours=float(x.hours.median())) for k, x in E.groupby('kind')}
import statsmodels.api as sm
try: lg = sm.Logit(1 - E.matter, sm.add_constant(np.log10(E.hours.clip(lower=.25)))).fit(disp=0, cov_type='cluster', cov_kwds=dict(groups=pd.factorize(E.occ)[0])); XP['logit_hours'] = dict(slope=float(lg.params.iloc[1]), se=float(lg.bse.iloc[1]), mertens=-.27, kwa=-1.08)
except Exception as x: XP['logit_hours'] = dict(error=repr(x)[:80])
aa = E[['ans_agree', 'ans_right', 'ans_wrong', 'ans_none']].sum(); XP['answers'] = {k: int(v) for k, v in aa.items()}
# external comparisons fixed on 2026-12-11 at 02:16 UTC
mt = pd.read_csv(H / 'ext/mertens_table2.csv'); mt['fam'] = mt.soc2.astype(str); fm = E.groupby('fam').agg(n=('id', 'size'), ok=('matter', lambda x: 1 - x.mean()), standing=('standing', 'mean'), std=('std', 'mean'), hours=('hours', 'median'), matter=('matter', 'sum'), occupations=('occ', 'nunique'), n_matter=('n_matter', 'mean')).reset_index(); z = fm.merge(mt[['fam', 'success', 'hours']].rename(columns={'hours': 'mertens_hours'}), on='fam'); zz = z[z.n >= 20]
XP['mertens'] = dict(families=len(zz), rho_ok=C.spearman(zz.ok, zz.success), rho_ok_ci=C.ci(C.pair_boot(C.spearman, zz.ok, zz.success, nb=NB, k=21)), rho_standing=C.spearman(zz.standing, zz.success), rho_hours=C.spearman(zz.hours, zz.mertens_hours)) if len(zz) > 5 else None
ex = pd.read_csv(H / 'ext/externals.csv'); z = E.merge(ex[['id', 'beta_gpt4', 'beta_human', 'use_n', 'use_success', 'web_human_hours', 'api_human_hours', 'penetration']], on='id', how='left'); u = z[z.use_n >= 50]; XP['real_use'] = dict(n=len(u), rho_ok=C.spearman(1 - u.matter, u.use_success), rho_ok_ci=C.ci(C.pair_boot(C.spearman, 1 - u.matter, u.use_success, nb=NB, k=22)), rho_standing=C.spearman(u.standing, u.use_success)) if len(u) > 20 else None; hh = z[['web_human_hours', 'api_human_hours']].mean(axis=1); k = hh.notna() & (z.use_n >= 50); XP['hours_check'] = dict(n=int(k.sum()), rho=C.spearman(z.hours[k], hh[k])) if k.sum() > 20 else None
XP['exposure_task'] = {c: dict(n=int(z[c].notna().sum()), rho_standing=C.spearman(z.standing[z[c].notna()], z[c].dropna()), rho_ok=C.spearman(1 - z.matter[z[c].notna()], z[c].dropna())) for c in ('beta_gpt4', 'beta_human', 'penetration')}
for c in ('wage', 'emp'): q = o[o[c].notna()]; XP[f'rank_{c}'] = dict(n=len(q), standing=C.spearman(q.m, q[c]), matter=C.spearman(q.matter, q[c]))
E['ext1'] = E.ext.fillna('').map(lambda s: next((n for n, k in (('spreadsheet', '.xlsx .xls .ods .csv'), ('slides', '.pptx .odp'), ('document', '.docx .odt .pdf .rtf'), ('drawing or image', '.dxf .svg .png .jpg .stl .step .dwg'), ('program', '.py .sql .js .ts .java .c .cpp .sh .r .ps1 .html'), ('sound', '.mp3 .wav .mid .musicxml')) if set(k.split()) & set(s.split())), 'other')); XP['by_file'] = {k: dict(n=len(x), matter=float(x.matter.mean()), standing=float(x.standing.mean())) for k, x in E.groupby('ext1')}
if len(Q): Q['matterc'] = Q.n_matter; XP['hard_level'] = dict(n=len(Q), occupations=int(Q.occ.nunique()), matter=float(Q.matter.mean()), matter_ci=C.wilson(int(Q.matter.sum()), len(Q)), n_matter=float(Q.n_matter.mean()), std=float(Q['std'].mean()), standing=float(Q.standing.mean()), hours=float(Q.hours.median()), grades={int(k): int(v) for k, v in Q.grade.value_counts().sort_index().items()}, minutes=float(Q.secs.median() / 60))
R['exploratory'] = XP

# ---- tables for the map and the appendix
fv = vv[1]; gm = E.groupby('fam').standing.mean(); o['shrunk'], o['lo'], o['hi'] = C.shrink(o.m, o.n, o.fam.map(gm), vv[1], vv[2]); vm = C.Nested(E.matter.astype(float), E.fam, E.occ).fit() if (o.n > 1).sum() >= 20 else np.array([0, 0, E.matter.var()]); o['matter_shrunk'], o['matter_lo'], o['matter_hi'] = C.shrink(o.matter, o.n, o.fam.map(E.groupby('fam').matter.mean()), vm[1], vm[2]); o['title'] = o.occ.map(lambda c: D['occ'][c]['title']); o['family'] = o.fam.map(FAM); o.drop(columns='w').round(4).to_csv(OUT / 'occupations.csv', index=False)
fm['family'] = fm.fam.map(FAM); fm[['lo', 'hi']] = [C.wilson(int(k), int(n)) for k, n in zip(fm.matter, fm.n)]; fm['matter_share'] = fm.matter / fm.n; fm = fm.merge(mt[['fam', 'success']], on='fam', how='left'); fm.round(4).to_csv(OUT / 'families.csv', index=False); R['families'] = fm.round(4).to_dict('records')
pd.DataFrame([dict(prediction=k, estimate=v.get('between', v.get('est', v.get('draw', {}).get('est'))), ci=v.get('ci', v.get('draw', {}).get('ci')), p=v.get('p'), p_holm=v.get('p_holm'), held=v.get('held'), direction=v.get('direction_as_predicted')) for k, v in T.items()]).to_csv(OUT / 'predictions.csv', index=False)
def plain(x): return {str(k): plain(v) for k, v in x.items()} if isinstance(x, dict) else [plain(v) for v in x] if isinstance(x, (list, tuple)) else x.item() if isinstance(x, np.generic) else x
(OUT / 'results.json').write_text(json.dumps(plain(R), indent=1)); print('written', OUT / 'results.json'); print(json.dumps(plain(R['run'])))
