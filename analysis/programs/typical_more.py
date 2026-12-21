"""The parts of the check of the tasks (typical.py, plan of 2026-12-13, 20:00 UTC) that rest on agents' answers: 3 the kind of work of the lines, 4 software, 6 GDPval's requests beside ours, 8 tasks that the list lacks. Called by typical.py count when the answers are there."""
import collections, itertools, json, pathlib, numpy as np, pandas as pd, core as C
H = pathlib.Path(__file__).resolve().parent; ST = H.parent / 'data/typical'; KINDS = ('record', 'calc', 'plan', 'judge', 'write', 'draw', 'code'); WHERE = ('file', 'system', 'machine', 'other')
def answers(name): f = ST / f'{name}.jsonl'; return pd.DataFrame([json.loads(l) for l in f.read_text().splitlines() if l.strip()]) if f.exists() else pd.DataFrame()
def votes(d, key, col, codes):
    """share of each code for every item: the code that two of three give counts as one; if all three differ, a third each"""
    c = d.groupby([key, col]).size().unstack(fill_value=0).reindex(columns=codes, fill_value=0); assert (c.sum(1) == 3).all(), (c.sum(1) != 3).sum(); top = c.max(1) >= 2; v = c.div(3.); v[top] = (c[top] >= 2).astype(float); return v
def agreement(d, key, col, who='coder'):
    w = d.pivot(index=key, columns=who, values=col); p = list(itertools.combinations(w.columns, 2)); return dict(n=len(w), agree=float(np.mean([(w[a] == w[b]).mean() for a, b in p])), kappa=float(np.mean([C.kappa(w[a], w[b]) for a, b in p])), all=float((w.nunique(axis=1) == 1).mean()), none=float((w.nunique(axis=1) == 3).mean()))
pt = lambda x, b: dict(est=float(x), ci=C.ci(b))


def part3(E, Q):
    d = answers('kinds')
    if not len(d): return None
    V = votes(d, 'id', 'kind', KINDS); R = dict(coders=agreement(d, 'id', 'kind'), all_lines={k: float(V[k].mean()) for k in KINDS})
    for name, d in (('everyday', E), ('demanding', Q)):
        d = d[d.id.isin(V.index) & d.kind.isin(KINDS)].reset_index(drop=True); v = V.loc[d.id].to_numpy(float); a = np.stack([(d.kind == k).to_numpy(float) for k in KINDS], 1); W = C.cluster_draws(d.occ, k=1340).astype(float); s = W.sum(1)[:, None]; p, q, P, A = v.mean(0), a.mean(0), W @ v / s, W @ a / s
        o = dict(n=len(d), lines={k: pt(p[j], P[:, j]) for j, k in enumerate(KINDS)}, assignments={k: pt(q[j], A[:, j]) for j, k in enumerate(KINDS)}, more={k: pt(q[j] - p[j], A[:, j] - P[:, j]) for j, k in enumerate(KINDS)}, same=float((v * a).sum(1).mean()), moved=float(np.abs(p - q).sum() / 2), into={k: {m: float((v[:, i] * a[:, j]).sum() / max(1e-9, v[:, i].sum())) for j, m in enumerate(KINDS)} for i, k in enumerate(KINDS)})
        def mean(y): y = d[y].to_numpy(float) if isinstance(y, str) else y; return (a * y[:, None]).sum(0) / a.sum(0), (W @ (a * y[:, None])) / (W @ a)
        (n, N), (m, M), (l, L), (h, T) = mean('none'), mean('n_matter'), mean('left'), mean(60 * d.person.to_numpy(float)); z = lambda p, x: (p * x).sum(-1); o['counted'] = dict(none=pt(z(p, n), z(P, N)), n_matter=pt(z(p, m), z(P, M)), saved=pt(1 - z(p, l) / z(p, h), 1 - z(P, L) / z(P, T))); o['as reported'] = dict(none=float(d.none.mean()), n_matter=float(d.n_matter.mean()), saved=float(1 - d.left.sum() / (60 * d.person).sum())); o['change'] = {k: pt(o['counted'][k]['est'] - o['as reported'][k], b) for k, b in (('none', z(P, N) - C.wmean(d.none, W)), ('n_matter', z(P, M) - C.wmean(d.n_matter, W)))}
        o['by line'] = {k: dict(n=float(v[:, j].sum()), none=float(np.average(d.none, weights=v[:, j])), n_matter=float(np.average(d.n_matter, weights=v[:, j]))) for j, k in enumerate(KINDS)}; R[name] = o
    return R


def part4(E):
    d = answers('software')
    if not len(d): return None
    V = votes(d, 'category', 'where', WHERE); s = pd.read_csv(H / 'ext/onet31_software.csv'); R = dict(coders=agreement(d, 'category', 'where'), categories=len(V), all_jobs={k: float(V.loc[s.category][k].mean()) for k in WHERE}); s = s[s.occ.isin(set(E.occ))].reset_index(drop=True); v = V.loc[s.category].to_numpy(float); W = C.cluster_draws(s.occ, k=1341).astype(float); n = s.groupby('occ').category.transform('size').to_numpy(float)
    for name, w in dict(entries=np.ones(len(s)), jobs_alike=1 / n, in_demand=(s.demand == 'Y').to_numpy(float), hot=(s.hot == 'Y').to_numpy(float), tasks=s.occ.map(E.groupby('occ').size()).to_numpy(float) / n).items(): B = W * w; R[name] = dict(n=int((w > 0).sum()), jobs=int(s.occ[w > 0].nunique())) | {k: pt((w * v[:, j]).sum() / w.sum(), (B @ v[:, j]) / B.sum(1)) for j, k in enumerate(WHERE)}
    sy = pd.Series(v[:, 1]).groupby(s.occ).sum(); R['jobs with a system'] = float((sy > 0).mean()); top = s.assign(w=v[:, 1]).groupby('category').w.sum().sort_values(ascending=False); R['largest'] = {k: int(x) for k, x in top[top > 0].head(12).items()}; R['examples'] = {w: [k for k in s.category.value_counts().index if V.loc[k, w] == 1][:10] for w in WHERE}; return R


def part8(L):
    d = answers('missing')
    if not len(d): return None
    w = d.pivot(index='k', columns='coder', values='cls'); m = d.drop_duplicates('k').set_index('k'); third = w[3] if 3 in w else pd.Series(index=w.index, dtype=object); m['cls'] = np.where(w[1] == w[2], w[1], third); miss = m.cls.isna(); R = dict(n=int(len(m)), open=int(miss.sum()), agree=float((w[1] == w[2]).mean()), kappa=float(C.kappa(w[1], w[2]))); m = m[~miss]; old = L[L.occ.isin(set(m.occ)) & L.cls.isin(['computer', 'part', 'not'])]; cls = ('computer', 'part', 'not')
    def shares(g): W = C.cluster_draws(g.occ, k=1342).astype(float); return dict(n=len(g), jobs=int(g.occ.nunique())) | {c: pt((g.cls == c).mean(), C.wmean((g.cls == c).to_numpy(float), W)) for c in cls}
    R['proposed'] = shares(m); R['the same jobs, the list'] = shares(old); R['by status'] = {k: shares(g) for k, g in m.groupby('new')}; R['by source'] = {k: shares(g) for k, g in m.groupby('source')}; u = sorted(set(m.occ)); pos = {o: i for i, o in enumerate(u)}; r = C.rng(1343); D = np.stack([np.bincount(r.integers(0, len(u), len(u)), minlength=len(u)) for _ in range(C.NB)]).astype(float); f = lambda g: (lambda ix, y: (D[:, ix] @ y) / D[:, ix].sum(1))(g.occ.map(pos).to_numpy(), (g.cls == 'computer').to_numpy(float)); R['more computer work'] = pt((m.cls == 'computer').mean() - (old.cls == 'computer').mean(), f(m) - f(old)); return R


# ---- 6: GDPval's requests beside ours
ALIKE, LOOKS, OFTEN, USUAL, WHO = (('nearly all', 'most', 'about half', 'little'), ('little', 'some', 'a lot'), ('once a year or less', 'a few times a year', 'every month', 'every week', 'every day'), ('smaller', 'about the same size', 'bigger', 'much bigger'), ('beginner', 'experienced', 'best'))
SCALES = dict(alike=ALIKE, looks=LOOKS, often=OFTEN, usual=USUAL, who=WHO); COUNTS = ('parts', 'demands', 'questions', 'conflicts'); FEATURES = ('parts', 'demands', 'questions', 'conflicts', 'facts', 'trade', 'alike', 'looks', 'often', 'usual', 'who', 'strange', 'brief', 'files', 'material', 'pictures')      # what is held constant in b and c
import re      # added after the answers had been read: what the remarks under question 11 have in common, by their words. tidy: the folder is unusually complete, tidy or consistent, or leaves nothing to chase. role: the request tells people what their own job or company is
THEMES = dict(tidy=re.compile(r"(unusual\w*|very|so|too|suspiciously|remarkabl\w*|nearly every|every|all|already|everything|nothing|neatly|fully|exactly)\b.{0,60}\b(complete|tidy|tidily|clean|cleanly|consistent|neat|neatly|reconcil\w*|ties?|agree|settle[sd]?|gathered|documented|supplied|explained|missing)\b|\b(gaps|to chase|messier)\b", re.I), role=re.compile(r"\b(their|his|her|the (?:reader|manager|preparer|secretary|supervisor|broker|director)'s|your) own (role|job|branch|company|business|firm|clinic|store|plant|team|position|work|employer)|\bwho (they|he|she|you) (is|are)\b|\b(own role|assigns? a role|sets? (?:it |up )?a role|role (?:is|and scene))\b", re.I))
def features():
    """one row for each request: counts as the middle of three answers, log2(1 + n); the scales as the mean of three answers from 0; facts, trade: the share of the three who say that facts have to be looked up, or that the trade's knowledge is needed; strange: the share who name something that people in the job would find unlike their requests. From the files: words of the request, number of files, words and filled cells in them (log2(1 + n)), and whether there are pictures"""
    d = answers('requests'); n = d.groupby(['set', 'id']).size(); assert (n == 3).all(), n[n != 3]; g = d.groupby(['set', 'id']); F = pd.DataFrame({c: np.log2(1 + g[c].median()) for c in COUNTS}); raw = pd.DataFrame({c: g[c].median() for c in COUNTS})
    for c, s in SCALES.items(): d['_'] = d[c].map({k: i for i, k in enumerate(s)}); F[c] = d.groupby(['set', 'id'])._.mean()
    for c in ('facts', 'trade', 'nothing'): d['_'] = (d.outside == c).astype(float); F[c] = d.groupby(['set', 'id'])._.mean()
    d['_'] = (d.strange.fillna('').str.strip().str.len() > 3).astype(float); F['strange'] = d.groupby(['set', 'id'])._.mean(); m = pd.read_csv(ST / 'measured.csv').set_index(['set', 'id']); assert set(m.index) == set(F.index), (len(m), len(F)); m = m.reindex(F.index)
    for a, c in (('brief', 'brief'), ('files', 'files')): F[a] = np.log2(1 + m[c])
    F['material'] = np.log2(1 + m.words + m.cells); F['pictures'] = ((m.pictures + m.scans) > 0).astype(float); raw = raw.join(m[['brief', 'files', 'words', 'cells']]); return d, F.drop(columns=['nothing']), raw


def part6(E, Q, G, nb=2000):
    if not len(answers('requests')) or not (ST / 'measured.csv').exists(): return None
    d, F, raw = features(); R = dict(requests={k: int(v) for k, v in F.groupby(level=0).size().items()}, coders={}); d['key'] = d.set + d.id.astype(str)
    for c in ('outside', 'alike', 'looks', 'often', 'usual', 'who'): R['coders'][c] = agreement(d, 'key', c, 'judge')
    for c in COUNTS: w = d.pivot(index='key', columns='judge', values=c); R['coders'][c] = dict(n=len(w), rho=float(np.mean([w[a].corr(w[b], method='spearman') for a, b in itertools.combinations(w.columns, 2)])))
    T = {'gdp': G.reset_index(), 'everyday': E, 'demanding': Q}; D = pd.concat([t[t.id.isin(F.loc[s].index) & t.none.notna()][['id', 'occ', 'none', 'n_matter', 'person', 'left']].assign(set=s) for s, t in T.items()], ignore_index=True).merge(F.reset_index(), on=['set', 'id']); D['lp'] = np.log2(D.person); R['graded'] = {s: int((D.set == s).sum()) for s in T}; u = sorted(set(D.occ)); pos = {o: i for i, o in enumerate(u)}; ix = D.occ.map(pos).to_numpy(); r = C.rng(1350); DR = np.stack([np.bincount(r.integers(0, len(u), len(u)), minlength=len(u)) for _ in range(nb)]).astype(float); s_ = D.set.to_numpy(); is_ = {s: (s_ == s).astype(float) for s in T}
    # (a) the three sets feature by feature; intervals over occupations
    def mean(y, s): w = is_[s]; return (w * y).sum() / w.sum(), ((DR[:, ix] * w) @ y) / np.maximum(1e-9, (DR[:, ix] @ w))
    R['features'] = {}
    for c in FEATURES + ('lp',):
        y = D[c].to_numpy(float); m = {s: mean(y, s) for s in T}; sd = float(np.sqrt(np.mean([y[is_[s] > 0].var(ddof=1) for s in ('gdp', 'everyday')]))); R['features'][c] = {s: float(m[s][0]) for s in T} | dict(gdp_more=pt(m['gdp'][0] - m['everyday'][0], m['gdp'][1] - m['everyday'][1]), demanding_more=pt(m['demanding'][0] - m['everyday'][0], m['demanding'][1] - m['everyday'][1]), sd=sd, in_sd=float((m['gdp'][0] - m['everyday'][0]) / sd) if sd else None)
    R['middle'] = {s: {c: float(raw.loc[s][c].median()) for c in raw.columns} for s in T}; R['answers'] = {s: {c: {k: float((d[d.set == s][c] == k).mean()) for k in v} for c, v in (SCALES | dict(outside=('nothing', 'trade', 'facts'))).items()} for s in T}
    # (b) the gap between GDPval and everyday work at the same length and in the same occupation, then with the features held constant; occupations drawn again
    B = D[D.set != 'demanding'].reset_index(drop=True); bx = B.occ.map(pos).to_numpy(); O = (bx[:, None] == np.arange(len(u))).astype(float); gd = (B.set == 'gdp').to_numpy(float); Z = B[list(FEATURES)].to_numpy(float); Z = (Z - Z.mean(0)) / np.where(Z.std(0) > 0, Z.std(0), 1)
    def gap(y, X, w): k = np.sqrt(w); return np.linalg.lstsq(X * k[:, None], y * k, rcond=None)[0][0]
    R['gap'] = {}
    for c in ('none', 'n_matter'):
        y = B[c].to_numpy(float); X0, X1, X2 = np.column_stack([gd, O]), np.column_stack([gd, O, B.lp]), np.column_stack([gd, O, B.lp, Z]); e = [gap(y, X, np.ones(len(y))) for X in (X0, X1, X2)]; b = np.array([[gap(y, X, w[bx]) for X in (X0, X1, X2)] for w in DR[:nb // 2]]); R['gap'][c] = dict(same_job=pt(e[0], b[:, 0]), same_job_and_length=pt(e[1], b[:, 1]), and_features=pt(e[2], b[:, 2]), explained=pt(1 - e[2] / e[1], 1 - b[:, 2] / b[:, 1]), closed=pt(e[2] - e[1], b[:, 2] - b[:, 1]))
        one = {}      # each feature by itself, beside length and occupation: how much of the gap goes
        for j, n in enumerate(FEATURES): one[n] = float(1 - gap(y, np.column_stack([gd, O, B.lp, Z[:, j]]), np.ones(len(y))) / e[1])
        R['gap'][c]['one at a time'] = one
    # (c) our everyday assignments weighted until their length and features have the averages of GDPval's (entropy balancing, Hainmueller 2012); a feature is left out if the two sets hardly overlap on it
    ev, gp = D[D.set == 'everyday'].reset_index(drop=True), D[D.set == 'gdp'].reset_index(drop=True); names = ['lp', *FEATURES]; sdv = np.array([max(1e-9, np.sqrt((ev[n].var(ddof=1) + gp[n].var(ddof=1)) / 2)) for n in names])
    def balance(A, t, w0, pen):
        """weights w0 exp(A b) with A'w = t as nearly as a small penalty on b allows"""
        from scipy.optimize import minimize
        def f(b): s = A @ b; m = s.max(); e = w0 * np.exp(s - m); z = e.sum(); return m + np.log(z) - t @ b + pen * b @ b / 2, A.T @ (e / z) - t + pen * b
        o = minimize(f, np.zeros(A.shape[1]), jac=True, method='L-BFGS-B', options=dict(maxiter=2000)); s = A @ o.x; e = w0 * np.exp(s - s.max()); return e / e.sum()
    def weighted(we, wg, use, pen=.01): A = (ev[[names[j] for j in use]].to_numpy(float)) / sdv[use]; t = (wg[:, None] * gp[[names[j] for j in use]].to_numpy(float)).sum(0) / wg.sum() / sdv[use]; return balance(A, t, we / we.sum(), pen)
    R['weighted'] = {}; ei, gi = ev.occ.map(pos).to_numpy(), gp.occ.map(pos).to_numpy()
    for nme, use in (('length', [0]), ('length and features', list(range(len(names))))):
        w = weighted(np.ones(len(ev)), np.ones(len(gp)), use); A = ev[names].to_numpy(float) / sdv; off = float(np.abs(w @ A - gp[names].to_numpy(float).mean(0) / sdv)[use].max()); bw = [weighted(q[ei] + 1e-12, q[gi], use) for q in DR[:400]]; R['weighted'][nme] = dict(effective=float(1 / (w ** 2).sum()), largest=float(w.max()), farthest=off) | {c: pt(w @ ev[c].to_numpy(float), [q @ ev[c].to_numpy(float) for q in bw]) for c in ('none', 'n_matter')} | dict(hours=float(np.average(ev.person, weights=w)))
    R['plain'] = {s: dict(none=float(D[D.set == s].none.mean()), n_matter=float(D[D.set == s].n_matter.mean()), hours=float(D[D.set == s].person.median()), n=int((D.set == s).sum())) for s in T}
    # (d) can agents tell how often a piece of work comes up? Their answers beside the workers' for the same lines
    L = {'everyday': E, 'demanding': Q}; R['often'] = {}
    for s, t in L.items():
        a = F.loc[s].often.rename('agents'); m = t.set_index('id')['m'].reindex(a.index); ok = m.notna(); x, y = a[ok].to_numpy(float), m[ok].to_numpy(float); rr = C.rng(1351); i = rr.integers(0, len(x), (nb, len(x))); rho = lambda p, q: float(pd.Series(p).corr(pd.Series(q), method='spearman')); R['often'][s] = dict(n=int(ok.sum()), rho=pt(rho(x, y), [rho(x[k], y[k]) for k in i]))
    R['strange'] = {s: float(F.loc[s].strange.mean()) for s in T}; x = d.assign(strange=d.strange.fillna('')); R['remarks'] = {k: {s: float(np.mean([bool(p.search(v)) for v in x[x.set == s].strange])) for s in T} for k, p in THEMES.items()}; return R
