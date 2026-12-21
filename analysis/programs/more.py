"""Exploratory looks at the first pass, decided on after its results were read (06:00 UTC). usage: more.py <results folder> [folder of the GDPval coding] -> more.json
rate      mistakes that matter for every ten hours of a professional's work, by kind of worker and size of task
grow      how the number of mistakes grows with the hours (1 = in proportion)
kind      the kinds of work compared at the same size: each kind against all others, with log2 hours and job zone in the regression, standard errors clustered by occupation
hours     our hours by job family against the durations that workers reported to Mertens and colleagues (families with at least 20 of our tasks)
human     our share of work without a mistake by job family against the share of AI answers that the same workers called usable, also with the hours of the family held fixed (partial rank correlation)
twice     the pieces graded twice, one by one
same_count  do our judges let an AI's piece pass more often than a professional's when both have the same number of mistakes that matter? On GDPval's requests, pieces with one to five of them; also with the number and the kinds of all confirmed mistakes held fixed; without the mistakes that a coder called a different reading of the request; and the votes of the outside judges who saw the same lists
as_people   the share of the AI's work with nothing left to do if its pieces with mistakes passed as often as professionals' pieces with as many of them (none; one to three; four or five; six or more)
look_at     what tells a manager most before the work is handed over: the share of the differences between everyday assignments that can be predicted from the job family, the kind of product, the size, the preparation or GPT-4's exposure score alone and together, with whole occupations left out (ridge regression, mean of 20 splits into ten parts)
mix_by_kind what goes wrong in each kind of work (everyday), as mistakes that matter for every 100 pieces
start       where to begin and where to look hardest: records, forms and calculations of up to a day against written documents, plans and reviews of more than a day (everyday)
prep        mistakes that matter for each step of the job zone, alone and at the same size
answers     the answers that the authors had worked out in advance
people_kind  are documents, plans and reviews harder than calculations and records for people too? GDPval's requests sorted with the same codebook; ratios of mistakes that matter from Poisson regressions, with robust standard errors
hurry       the work done in a hurry next to the careful work on the same assignments
chain       five everyday assignments in a row, all without a mistake that matters, or all with nothing left to do, if they are independent; the first if a person puts right whatever is wrong after the third; and how often single pieces would have to be without one to match that"""
import json, pathlib, sys, numpy as np, pandas as pd, core as C, sample as S
X = pathlib.Path(sys.argv[1]); d = S.Data(X); E, Q, G = d.E, d.Q, d.G; R = {}
def rate(f, groups, k):
    n, h = f.n_matter.to_numpy(float), f.person.to_numpy(float); W = C.cluster_draws(groups, k=k); B = 10 * (W @ n) / (W @ h); return dict(n=len(f), est=float(10 * n.sum() / h.sum()), ci=C.ci(B), hours_for_one=float(h.sum() / n.sum()), mean_hours=float(h.mean()))
R['rate'] = {'everyday': rate(E, E.occ, 1), 'hard': rate(Q, Q.occ, 2), **{v: rate(g.reset_index(), np.arange(len(g)), 3) for v, g in G.items()}}
cut = lambda h: pd.cut(h, [0, 4, 8, 16, 1e9], labels=['up to 4', '4 to 8', '8 to 16', 'over 16'])      # 4 hours belong to the first group, as in analyse2.py
R['rate_by_hours'] = {n: {str(s): rate(g, g[c] if c else np.arange(len(g)), 4) for s, g in f.groupby(cut(f.person), observed=True) if len(g) >= 10} for n, f, c in (('everyday', E, 'occ'), ('hard', Q, 'occ'), ('claude-opus-5-6', G['claude-opus-5-6'].reset_index(), None), ('professional', G['professional'].reset_index(), None))}
def grow(f, groups):
    """Poisson regression of the number of mistakes on the log of the hours: 1 means a constant number for every hour of work; standard errors clustered"""
    y = f.n_matter.to_numpy(float); X_ = np.c_[np.ones(len(f)), np.log(f.person.to_numpy(float))]; b = np.array([np.log(y.mean()), 0.])
    for _ in range(60): m_ = np.exp(X_ @ b); st = np.linalg.solve((X_ * m_[:, None]).T @ X_, X_.T @ (y - m_)); b = b + st
    B_ = np.linalg.inv((X_ * m_[:, None]).T @ X_); u, ix = np.unique(np.asarray(groups), return_inverse=True); S_ = np.zeros((len(u), 2)); np.add.at(S_, ix, X_ * (y - m_)[:, None]); V = B_ @ S_.T @ S_ @ B_ * len(u) / (len(u) - 1); se = float(np.sqrt(V[1, 1])); return dict(n=len(f), power=float(b[1]), se=se, ci=[float(b[1] - 1.96 * se), float(b[1] + 1.96 * se)])
R['grow'] = {'everyday': grow(E, E.occ), 'hard': grow(Q, Q.occ), **{v: grow(g.reset_index(), np.arange(len(g))) for v, g in G.items()}}
K = {}
for n, f in (('everyday', E), ('hard', Q)):
    f = f[f.kind.notna() & f.zone.notna()].copy(); f['clean'] = 1 - f.matter; f['logn'] = np.log1p(f.n_matter); K[n] = {}
    for y in ('n_matter', 'clean', 'none', 'worse', 'logn'):
        K[n][y] = {}
        for k in sorted(f.kind.unique()):
            if (f.kind == k).sum() < 10: continue
            b, V, df = C.ols(f[y], np.c_[np.ones(len(f)), f.kind == k, f.lp, f.zone], f.occ); b0, V0, df0 = C.ols(f[y], np.c_[np.ones(len(f)), f.kind == k], f.occ); K[n][y][k] = dict(n=int((f.kind == k).sum()), raw=C.contrast(b0, V0, df0, [0, 1]), at_same_size=C.contrast(b, V, df, [0, 1, 0, 0]))
R['kind'] = K
w, c = E[E.kind == 'write'], E[E.kind == 'calc']; f = E[E.kind.isin(['write', 'calc'])].copy(); b, V, df = C.ols(f.n_matter, np.c_[np.ones(len(f)), f.kind == 'write', f.lp, f.zone], f.occ); R['write_calc'] = dict(write=float(w.n_matter.mean()), calc=float(c.n_matter.mean()), clean_write=float(1 - w.matter.mean()), clean_calc=float(1 - c.matter.mean()), at_same_size=C.contrast(b, V, df, [0, 1, 0, 0]))
mt = pd.read_csv(S.H / 'ext/mertens_table2.csv'); mt['fam'] = mt.soc2.astype(str); g = E.groupby('fam').agg(n=('id', 'size'), clean=('matter', lambda v: 1 - v.mean()), none=('none', 'mean'), hours=('person', 'median'), n_matter=('n_matter', 'mean'), worse=('worse', 'mean')).reset_index().merge(mt[['fam', 'success', 'hours']].rename(columns={'hours': 'mh'}), on='fam'); z = g[g.n >= 20]
def part(a, b, c): r = [pd.Series(x).rank().to_numpy() for x in (a, b, c)]; res = lambda u: u - np.polyval(np.polyfit(r[2], u, 1), r[2]); return float(np.corrcoef(res(r[0]), res(r[1]))[0, 1])
sp = lambda a, b, k: dict(families=len(z), rho=C.spearman(a, b), ci=C.ci(C.pair_boot(C.spearman, a, b, k=k)))
R['hours'] = sp(z.hours, z.mh, 31); R['human'] = dict(clean=sp(z.clean, z.success, 32), none=sp(z.none, z.success, 33), n_matter=sp(-z.n_matter, z.success, 34), worse=sp(-z.worse, z.success, 35), clean_given_our_hours=part(z.clean, z.success, z.hours), clean_given_their_hours=part(z.clean, z.success, z.mh), low=z.sort_values('clean').head(4)[['fam', 'clean', 'success']].values.tolist(), high=z.sort_values('clean').tail(4)[['fam', 'clean', 'success']].values.tolist())
t = d.twice(); R['twice'] = dict(n=len(t), pairs=t[['id', 'worse1', 'worse2', 'n_matter1', 'n_matter2', 'none1', 'none2', 'left1', 'left2']].values.tolist(), spearman=C.spearman(t.worse1, t.worse2), icc=C.icc(t.worse1, t.worse2), within3=float((abs(t.worse1 - t.worse2) <= 3).mean()), spearman_n=C.spearman(t.n_matter1, t.n_matter2))
# ---- at the same number of mistakes: what the judges say is left to do (said), whatever the list holds. These comparisons are about the judges, so the rule of 2026-12-12 (no human effort only without a mistake that matters) is not applied; they are one of its reasons
KM = ['missing', 'fact or figure', 'reasoning or advice', 'does not work']; mk = d.M[(d.M.grading == 1) & (d.M.layer == 'gdpval') & (d.M.matters == 1)]; cnt = mk.pivot_table(index=['id', 'variant'], columns='kind', values='n', aggfunc='size', fill_value=0)
A_ = pd.concat([g.reset_index().assign(who=v) for v, g in G.items()]); A_ = A_.merge(cnt.reset_index().rename(columns={'variant': 'who'}), on=['id', 'who'], how='left').fillna({k: 0 for k in KM}); SC = {}
for lo, hi in ((1, 3), (1, 5)):
    f = A_[A_.n_matter.between(lo, hi)]; o = {}
    for v in G: g = f[f.who == v]; k = int(g.said.sum()); o[v] = dict(n=len(g), nothing=float(g.said.mean()), ci=C.wilson(k, len(g)), n_matter=float(g.n_matter.mean()), n_mistakes=float(g.n_mistakes.mean()), left=float(g.left_said.mean()), share_left=float((g.left_said.sum() / 60) / g.person.sum()))
    for v in ('claude-opus-5-6', 'claude-opus-4-5', 'claude-opus-4-7'):
        g = f[f.who.isin([v, 'professional'])]; D1 = [(g.n_matter == k).astype(float) for k in range(lo + 1, hi + 1)]; one = np.ones(len(g)); t1 = (g.who == v).astype(float)
        b, V, df = C.ols(g.said, np.c_[(one, t1, *D1)], g.id); b2, V2, df2 = C.ols(g.said, np.c_[(one, t1, *D1, g.n_mistakes - g.n_matter, g.lp, *[g[k] for k in KM[:3]])], g.id); o[v + ' minus professional'] = dict(same_count=C.contrast(b, V, df, [0, 1] + [0] * len(D1)), also_kinds=C.contrast(b2, V2, df2, [0, 1] + [0] * (b2.size - 2)))
    SC[f'{lo} to {hi}'] = o
T = pd.read_csv(X / 'outside_pieces.csv'); T = T.assign(nothing=T.said, our_nothing=T.our_said) if 'said' in T else T; T = T[(T.way == 'time') & (T.set == 'gdp') & T.our_n_matter.between(1, 5)]; P = T.groupby(['id', 'group'], as_index=False)[['nothing', 'our_nothing', 'our_n_matter', 'left', 'our_left']].mean()
SC['outside, 1 to 5'] = {g: dict(n=len(x), outside=float(x.nothing.mean()), ours=float(x.our_nothing.mean()), n_matter=float(x.our_n_matter.mean()), left=float(x.left.mean()), our_left=float(x.our_left.mean())) for g, x in P.groupby('group')}
for c in ('nothing', 'our_nothing'): b, V, df = C.ols(P[c], np.c_[np.ones(len(P)), P.group == 'ai', P.our_n_matter], P.id); SC['outside, 1 to 5'][c + ', AI minus professional at the same count'] = C.contrast(b, V, df, [0, 1, 0])
Y = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else X.parent / 'gdp'
if (Y / 'reading_A.csv').exists():      # the same without the mistakes that either coder called a different reading of the request
    kk = ['id', 'variant', 'n']; ra, rb = (pd.read_csv(Y / f'reading_{c}.csv') for c in 'AB'); rm = ra.merge(rb[kk + ['code']], on=kk, suffixes=('_a', '_b')); rm['other'] = ((rm.code_a == 'reading') | (rm.code_b == 'reading')).astype(int); rq = rm.groupby(['id', 'variant']).other.sum().reset_index().rename(columns={'variant': 'who'})
    g = A_[A_.who.isin(['claude-opus-5-6', 'professional']) & A_.id.isin(set(G['claude-opus-5-6'].index) & set(G['professional'].index))].merge(rq, on=['id', 'who'], how='left').fillna({'other': 0}); g['err'] = g.n_matter - g.other; g = g[g.err.between(1, 5)]; b, V, df = C.ols(g.said, np.c_[(np.ones(len(g)), (g.who == 'claude-opus-5-6').astype(float), *[(g.err == k).astype(float) for k in range(2, 6)])], g.id)
    SC['1 to 5, errors only'] = {**{v: dict(n=len(x), nothing=float(x.said.mean())) for v, x in g.groupby('who')}, 'claude-opus-5-6 minus professional': C.contrast(b, V, df, [0, 1, 0, 0, 0, 0])}
R['same_count'] = SC
BIN = lambda n: np.select([n == 0, n <= 3, n <= 5], [0, 1, 2], 3); ph = G['professional']; pb = BIN(ph.n_matter.to_numpy()); pn = ph.said.to_numpy(float)
def as_people(f, groups, k):
    b, y = BIN(f.n_matter.to_numpy()), f.said.to_numpy(float); W1, W2 = C.cluster_draws(groups, k=k).astype(float), C.cluster_draws(np.arange(len(ph)), k=k + 1).astype(float)
    def run(w, v): r = [None] + [float((v * (pb == j) * pn).sum() / max((v * (pb == j)).sum(), 1e-9)) for j in (1, 2, 3)]; return float(((b == 0) * w * y).sum() + sum((w * (b == j)).sum() * r[j] for j in (1, 2, 3))) / w.sum()
    return dict(n=len(f), seen=float(y.mean()), as_people=run(np.ones(len(f)), np.ones(len(ph))), ci=C.ci(np.array([run(a, v) for a, v in zip(W1, W2)])), by_count={str(j): [int((b == j).sum()), float(y[b == j].mean()) if (b == j).any() else None, int((pb == j).sum()), float(pn[pb == j].mean())] for j in range(4)})
R['as_people'] = {'everyday': as_people(E, E.occ, 51), 'hard': as_people(Q, Q.occ, 53), **{v: as_people(G[v].reset_index(), np.arange(len(G[v])), 55) for v in G if v != 'professional'}}
ex = pd.read_csv(S.H / 'ext/externals.csv')[['id', 'beta_gpt4']]; f = E.merge(ex, on='id', how='left').reset_index(drop=True); f['logn'] = np.log1p(f.n_matter); dm = lambda c: pd.get_dummies(f[c].astype(str)).astype(float).to_numpy(); sc = lambda x: ((x.fillna(x.median()) - x.mean()) / x.std()).to_numpy()[:, None]
PART = dict(family=[dm('fam')], kind=[dm('kind')], size=[sc(f.lp)], preparation=[sc(f.zone)], exposure=[sc(f.beta_gpt4)]); PART['kind and size'] = PART['kind'] + PART['size']; PART['kind, size and family'] = PART['kind and size'] + PART['family']; PART['all'] = [x for k in ('family', 'kind', 'size', 'preparation', 'exposure') for x in PART[k]]
def cv(y, X, gr, reps=20, lam=(1, 3, 10, 30, 100, 300, 1000)):
    u, g = np.unique(gr, return_inverse=True); r = C.rng(57); out = []
    def fit(A, b, l): m, v = A.mean(0), b.mean(); Z = A - m; return m, v, np.linalg.solve(Z.T @ Z + l * np.eye(A.shape[1]), Z.T @ (b - v))
    for _ in range(reps):
        fo = (r.permutation(len(u)) % 10)[g]; p = np.zeros(len(y))
        for j in range(10):
            tr = fo != j; h = fo % 5; er = []
            for l in lam: er.append(sum(((y[tr & (h == q)] - (lambda t: t[1] + (X[tr & (h == q)] - t[0]) @ t[2])(fit(X[tr & (h != q)], y[tr & (h != q)], l))) ** 2).sum() for q in range(5) if (tr & (h == q)).any()))
            t = fit(X[tr], y[tr], lam[int(np.argmin(er))]); p[~tr] = t[1] + (X[~tr] - t[0]) @ t[2]
        out.append(1 - ((y - p) ** 2).sum() / ((y - y.mean()) ** 2).sum())
    return float(np.mean(out))
R['look_at'] = {y: {k: cv(f[y].to_numpy(float), np.hstack(X_), f.occ.to_numpy()) for k, X_ in PART.items()} for y in ('n_matter', 'logn', 'matter', 'none', 'standing')}
m = d.M[(d.M.grading == 1) & (d.M.layer == 'everyday') & (d.M.variant == 'careful') & (d.M.matters == 1)].merge(E[['id', 'kind']].rename(columns={'kind': 'work'}), on='id'); size = E.groupby('work' if 'work' in E else 'kind').size()
R['mix_by_kind'] = {w: dict(pieces=int(size[w]), total=len(g), per100={k: float(100 * n / size[w]) for k, n in g.kind.value_counts().items()}, share={k: float(n / len(g)) for k, n in g.kind.value_counts().items()}) for w, g in m.groupby('work')}; R['mix_by_kind']['all'] = dict(total=len(m), wording=int((m.kind == 'wording').sum()), layout=int((m.kind == 'layout or craft').sum()))
grp = lambda g: dict(n=len(g), clean=float(1 - g.matter.mean()), none=float(g.none.mean()), n_matter=float(g.n_matter.mean()), worse=float(g.worse.mean()), hours=float(g.person.median()))
R['start'] = dict(easy=grp(E[E.kind.isin(['record', 'calc']) & (E.person <= 8)]), hard=grp(E[E.kind.isin(['write', 'plan', 'judge']) & (E.person > 8)]))
f = E[E.zone.notna()]; o = np.ones(len(f)); R['prep'] = {y: dict(alone=C.contrast(*C.ols(f[y], np.c_[o, f.zone], f.occ), [0, 1]), at_same_size=C.contrast(*C.ols(f[y], np.c_[o, f.zone, f.lp], f.occ), [0, 1, 0])) for y in ('n_matter', 'none')}
R['answers'] = dict(total=int(sum(E[c].fillna(0).sum() for c in ('ans_agree', 'ans_right', 'ans_wrong', 'ans_none'))))
cl = float(1 - E.matter.mean()); R['chain'] = dict(clean=cl ** 5, none=float(E.none.mean() ** 5), checked_after_third=cl ** 2, needed_to_match=cl ** .4)
def pois(y, X_, groups):
    """Poisson regression with standard errors clustered by group; returns the coefficients and their variance"""
    y = np.asarray(y, float); X_ = np.asarray(X_, float); b = np.zeros(X_.shape[1]); b[0] = np.log(y.mean())
    for _ in range(80): m_ = np.exp(X_ @ b); b = b + np.linalg.solve((X_ * m_[:, None]).T @ X_, X_.T @ (y - m_))
    m_ = np.exp(X_ @ b); B_ = np.linalg.inv((X_ * m_[:, None]).T @ X_); u, ix = np.unique(np.asarray(groups), return_inverse=True); S_ = np.zeros((len(u), len(b))); np.add.at(S_, ix, X_ * (y - m_)[:, None]); return b, B_ @ S_.T @ S_ @ B_ * len(u) / (len(u) - 1)
def ratio(b, V, j): se = float(np.sqrt(V[j, j])); return dict(est=float(np.exp(b[j])), ci=[float(np.exp(b[j] - 1.96 * se)), float(np.exp(b[j] + 1.96 * se))])
PK = {}
for c in 'AB':                                       # the same sorting by two coders; A is the one reported
    if not (X / f'gdpkinds_{c}.csv').exists(): continue
    k = pd.read_csv(X / f'gdpkinds_{c}.csv').set_index('id').kind; D_ = {}
    for v in ('professional', 'claude-opus-5-6'):
        g = G[v].join(k); g = g[g.kind.isin(['write', 'judge', 'plan', 'calc', 'record'])].copy(); g['doc'] = g.kind.isin(['write', 'judge', 'plan']).astype(float); D_[v] = g
    st_ = pd.concat([g.assign(ai=float(v == 'claude-opus-5-6'), task=g.index) for v, g in D_.items()]); st_ = st_[st_.task.isin(set(D_['claude-opus-5-6'].index) & set(D_['professional'].index))]; o = np.ones(len(st_))
    PK[c] = {v: dict(documents=dict(n=int(g.doc.sum()), n_matter=float(g[g.doc == 1].n_matter.mean()), none=float(g[g.doc == 1].none.mean()), hours=float(g[g.doc == 1].person.median()), clean=float((g[g.doc == 1].n_matter == 0).mean())), numbers=dict(n=int((1 - g.doc).sum()), n_matter=float(g[g.doc == 0].n_matter.mean()), none=float(g[g.doc == 0].none.mean()), hours=float(g[g.doc == 0].person.median()), clean=float((g[g.doc == 0].n_matter == 0).mean())),
                        times=ratio(*pois(g.n_matter, np.c_[np.ones(len(g)), g.doc], np.arange(len(g))), 1), times_same_size=ratio(*pois(g.n_matter, np.c_[np.ones(len(g)), g.doc, np.log(g.person)], np.arange(len(g))), 1)) for v, g in D_.items()}
    PK[c]['times, AI against people'] = ratio(*pois(st_.n_matter, np.c_[o, st_.doc, st_.ai, st_.doc * st_.ai, np.log(st_.person)], st_.task), 3); PK[c]['requests'] = int(st_.task.nunique())
if len(PK) == 2:
    a_, b_ = (pd.read_csv(X / f'gdpkinds_{c}.csv').set_index('id').kind for c in 'AB'); po = float((a_ == b_).mean()); pe = float(sum((a_ == k).mean() * (b_ == k).mean() for k in set(a_) | set(b_))); PK['agree'], PK['kappa'] = po, (po - pe) / (1 - pe)
R['people_kind'] = PK
hu0 = pd.read_csv(X / 'pieces.csv', low_memory=False); hu = S.first_grades(hu0); tm = S.first_grades(pd.read_csv(X / 'times.csv'), hu0); ids = set(hu[hu.variant == 'hurried'].id); ha = lambda f, v: f[(f.layer == 'everyday') & (f.variant == v) & (f.grading == 1) & f.id.isin(ids)]
ht = {v: ha(tm, v).merge(ha(hu, v)[['id', 'n_matter']], on='id') for v in ('careful', 'hurried')}; R['hurry'] = {v: dict(n=len(ha(hu, v)), n_matter=float(ha(hu, v).n_matter.mean()), none=float(((t.left == 0) & ((t.n_matter == 0) | (not S.strict(X)))).mean()), said=float((t.left == 0).mean())) for v, t in ht.items()}
json.dump(R, open(X / 'more.json', 'w'), indent=1, default=float)
if __name__ == '__main__':
    r = lambda v: {k: r(x) for k, x in v.items()} if isinstance(v, dict) else [r(x) for x in v] if isinstance(v, list) else round(v, 3) if isinstance(v, float) else v
    for k in ('rate', 'rate_by_hours', 'grow', 'write_calc', 'hours', 'human', 'twice', 'same_count', 'as_people', 'look_at', 'mix_by_kind', 'start', 'prep', 'chain', 'people_kind', 'hurry'): print(k, json.dumps(r(R[k]))[:2600])
    for n in K:
        for y in ('n_matter', 'clean', 'none', 'worse'): print(n, y, {k: (round(v['raw']['est'], 2), [round(x, 2) for x in v['raw']['ci']], '| same size', round(v['at_same_size']['est'], 2), [round(x, 2) for x in v['at_same_size']['ci']]) for k, v in K[n][y].items()})
