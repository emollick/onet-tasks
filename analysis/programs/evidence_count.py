"""What shows that a mistake is one, counted (point 1 of the plan of 2026-12-13, 20:28 UTC, additions.md; asked by evidence.py).
usage: evidence_count.py <results folder>   needs data/evidence/{items,codes,match}.jsonl -> evidence.json, evidence_pieces.csv
A mistake counts as demonstrable with the mean of its two codes (0, a half or 1): working it out (sum), beside what was given (given), or the work against itself (inside). A share of pieces is the mean of the shares by either coder.
agree      how often the two coders gave the same of the five codes, and agreed on demonstrable or not
shares     what the mistakes that matter consist of, by source (large: those that matter; GDPval and the repair test also all, large and small)
level      demonstrable mistakes that matter per piece, the share of pieces with one, and the share that would pass if only these counted (our judges leave nothing to do, and no demonstrable mistake that matters)
people     (a) GDPval's requests with both pieces: professionals minus the AI
repair     (b) the versions of the repair test against the first try. A version in which nothing was changed is the one before it
twice      (c) of the mistakes, large and small, that one of our inspectors had found, the share that the other had found too: 2 both / (first + second), demonstrable ones alone and all of them, by who did the work and by version
kinds      (d) documents against calculations at the same size and preparation (more.py, write_calc), and the kinds in order
interaction  who makes mistakes in what (lower.py), demonstrable ones alone
Intervals: occupations, requests or pieces drawn again"""
import collections, json, os, pathlib, sys, numpy as np, pandas as pd, core as C, sample as S
from lower import interaction
X = pathlib.Path(sys.argv[1]); ST = pathlib.Path(os.environ.get('EVIDENCE', pathlib.Path(__file__).resolve().parent.parent / 'data/evidence')); lines = lambda n: [json.loads(l) for l in (ST / n).read_text().splitlines() if l.strip()]; DEM = ('sum', 'given', 'inside'); CODES = DEM + ('fact', 'judgment'); pt = lambda e, b: dict(est=float(e), ci=C.ci(b)); NEW, MEN = 'claude-opus-5-6', 'professional'
I = pd.DataFrame(lines('items.jsonl')).set_index('key'); K = pd.DataFrame(lines('codes.jsonl')).drop_duplicates(['key', 'coder']).pivot(index='key', columns='coder', values='code'); I = I.join(K); miss = int(I[['a', 'b']].isna().any(axis=1).sum()); R = dict(n=dict(mistakes=len(I), without=miss, matter=int(I.matters.sum()), pieces=int(I.groupby(['src', 'id', 'v']).ngroups)))
if miss: print(miss, 'mistakes have no two codes yet'); I = I[I[['a', 'b']].notna().all(axis=1)]
for c in 'ab': I['d' + c] = I[c].isin(DEM).astype(float)
I['d'] = (I.da + I.db) / 2; I['both'] = I.da * I.db


def kappa(x, y): u = sorted(set(x) | set(y)); p = (x == y).mean(); e = sum((x == k).mean() * (y == k).mean() for k in u); return dict(same=float(p), kappa=float((p - e) / (1 - e)))
def parts(q, g, k):
    """shares of the codes among these mistakes, groups g drawn again"""
    u, ix = np.unique(g, return_inverse=True); W = np.stack([np.bincount(z, minlength=len(u)) for z in C.rng(k).integers(0, len(u), (C.NB, len(u)))]).astype(float); n = np.bincount(ix, minlength=len(u)).astype(float); o = dict(n=len(q))
    for c in CODES + ('shown',):
        y = ((q.a == c).astype(float) + (q.b == c).astype(float)) / 2 if c != 'shown' else q.d; s = np.bincount(ix, y.to_numpy(float), minlength=len(u)); o[c] = pt(s.sum() / n.sum(), W @ s / (W @ n)); 
    o['B'] = W @ np.bincount(ix, q.d.to_numpy(float), minlength=len(u)) / (W @ n); return o


big = I[I.matters == 1]; R['agree'] = dict(all=kappa(I.a, I.b) | {'two': kappa(I.da, I.db)}, matter=kappa(big.a, big.b) | {'two': kappa(big.da, big.db)}); d = S.Data(X); E, Q = d.E[d.E.none.notna()].reset_index(drop=True), d.Q[d.Q.none.notna()].reset_index(drop=True); OCC = pd.concat([E, Q]).drop_duplicates('id').set_index('id').occ
NAMES = {('everyday', 'careful'): 'everyday', ('hard', 'careful'): 'demanding', ('gdpval', MEN): 'professional', ('gdpval', NEW): 'new', ('gdpval', 'claude-opus-4-5'): 'opus45', ('gdpval', 'claude-opus-4-7'): 'opus47'}; R['shares'], R['shares_all'], B_ = {}, {}, {}
for (src, v), n in NAMES.items():
    q = big[(big.src == src) & (big.v == v)]
    if not len(q): continue
    g = OCC.reindex(q.id).fillna('?').to_numpy() if src in ('everyday', 'hard') else q.id.to_numpy(); R['shares'][n] = parts(q, g, 160); B_[n] = R['shares'][n].pop('B')
    if src == 'gdpval': q = I[(I.src == src) & (I.v == v)]; R['shares_all'][n] = parts(q, q.id.to_numpy(), 160); R['shares_all'][n].pop('B')
R['shares']['professional_less_new'] = None
# ---- pieces: everyday, demanding
F = {}; per = lambda src, v, col: big[(big.src == src) & (big.v == v)].groupby('id')[col].sum(); R['level'] = {}
def piece(T, src, v):
    T = T.copy()
    for c in ('d', 'da', 'db'): T[c] = T.id.map(per(src, v, c)).fillna(0.).to_numpy(float)
    T['all_'] = T.id.map(big[(big.src == src) & (big.v == v)].groupby('id').size()).fillna(0).to_numpy(float); return T
for n, T, src, k in (('everyday', E, 'everyday', 161), ('demanding', Q, 'hard', 162)):
    T = F[n] = piece(T, src, 'careful'); off = int((T.all_ != T.n_matter).sum()); W = C.cluster_draws(T.occ, k=k); m = lambda x: pt(np.mean(x), C.wmean(x, W)); say = T.said.to_numpy(float)
    R['level'][n] = dict(pieces=len(T), off=off, all=m(T.n_matter), shown=m(T.d), any=m(((T.da > 0).astype(float) + (T.db > 0)) / 2), any_all=m(T.matter), passes=m(T.none), passes_shown=m(say * ((T.da == 0).astype(float) + (T.db == 0)) / 2), a=dict(passes=float((say * (T.da == 0)).mean()), shown=float(T.da.mean())), b=dict(passes=float((say * (T.db == 0)).mean()), shown=float(T.db.mean())))
# ---- (a) professionals against the AI on the same requests
G = {}
for v in (MEN, NEW, 'claude-opus-4-5', 'claude-opus-4-7'):
    g = d.G[v].copy(); g['id'] = g['id'] if 'id' in g.columns else g.index; g = g[g.none.notna()] if v in (MEN, NEW) else g; G[v] = piece(g.reset_index(drop=True), 'gdpval', v).set_index('id', drop=False)
J = sorted(set(G[MEN].index) & set(G[NEW].index)); W = C.cluster_draws(np.array(J), k=163); p, a = G[MEN].loc[J], G[NEW].loc[J]; m = lambda x: pt(np.mean(x), C.wmean(x, W)); ok = lambda t, c: t.said.to_numpy(float) * (t[c] == 0).to_numpy(float); both = lambda t: (ok(t, 'da') + ok(t, 'db')) / 2
R['people'] = dict(requests=len(J), all=dict(professional=m(p.n_matter), ai=m(a.n_matter), less=m(p.n_matter.to_numpy() - a.n_matter.to_numpy())), shown=dict(professional=m(p.d), ai=m(a.d), less=m(p.d.to_numpy() - a.d.to_numpy())), passes=dict(professional=m(p.none), ai=m(a.none)), passes_shown=dict(professional=m(both(p)), ai=m(both(a)), more=m(both(a) - both(p))))
for c in 'ab': R['people'][f'by_{c}'] = dict(professional=float(p['d' + c].mean()), ai=float(a['d' + c].mean()), less=m(p['d' + c].to_numpy() - a['d' + c].to_numpy()))
sh = lambda t, W_: (W_ * t.d.to_numpy()).sum(1) / (W_ * t.all_.to_numpy()).sum(1); o1 = np.ones((1, len(J))); R['people']['share'] = dict(professional=pt(sh(p, o1)[0], sh(p, W)), ai=pt(sh(a, o1)[0], sh(a, W)), more=pt(sh(p, o1)[0] - sh(a, o1)[0], sh(p, W) - sh(a, W))); R['shares'].pop('professional_less_new'); R['models'] = {}
for v, n in (('claude-opus-4-5', 'opus45'), ('claude-opus-4-7', 'opus47')): j = sorted(set(G[v].index) & set(G[NEW].index)); w = C.cluster_draws(np.array(j), k=164); x, y = G[v].loc[j], G[NEW].loc[j]; R['models'][n] = dict(requests=len(j), shown=float(x.d.mean()), new=float(y.d.mean()), less=pt((x.d - y.d).mean(), C.wmean((x.d - y.d).to_numpy(), w)))
# ---- (b) the repair test
LOOP = pathlib.Path('/mnt/shared/loop'); js = lambda f: json.loads(pathlib.Path(f).read_text()); VS = ('O', 'A', 'T', 'F1', 'F2'); OWN, R['repair'] = {}, {}
for lv, k in (('everyday', 165), ('demanding', 166)):
    ids = js(LOOP / lv / 'order.json')[:100]; V = {i: js(LOOP / lv / 'r' / f'{i}.json')['versions'] for i in ids}
    if lv == 'demanding':
        for i in ids: f = LOOP / 'third/demanding/r' / f'{i}.json'; V[i] = V[i] | ({'F3': js(f)['versions']['F3']} if f.exists() else {})
    def own(i, v):
        while V[i][v].get('same', v) != v: v = V[i][v]['same']
        return v
    U = VS + (('F3',) if lv == 'demanding' and all('F3' in V[i] for i in ids) else ()); OWN[lv] = {(i, v): own(i, v) for i in ids for v in U}; q = big[big.src == f'loop {lv}'].groupby(['id', 'v']).d.sum(); D = {v: np.array([q.get((i, OWN[lv][i, v]), 0.) for i in ids], float) for v in U}; W = C.cluster_draws(np.array(ids), k=k); m = lambda x: pt(np.mean(x), C.wmean(x, W)); al = big[big.src == f'loop {lv}'].groupby(['id', 'v']).size(); L = {v: np.array([al.get((i, OWN[lv][i, v]), 0.) for i in ids], float) for v in U}
    R['repair'][lv] = dict(pieces=len(ids), shown={v: m(D[v]) for v in U}, all={v: m(L[v]) for v in U}, change={v: m(D[v] - D['O']) for v in U[1:]}, cut={v: pt(1 - D[v].mean() / D['O'].mean(), 1 - C.wmean(D[v], W) / C.wmean(D['O'], W)) for v in U[1:]}, cut_all={v: pt(1 - L[v].mean() / L['O'].mean(), 1 - C.wmean(L[v], W) / C.wmean(L['O'], W)) for v in U[1:]})
# ---- (c) found by both
H = {}
for r in lines('match.jsonl'):
    s = {1: set(), 2: set()}; [s[w].add(z) for _, w, z in r['reports'] if z]; H[tuple(r['of'])] = s
C_ = {(r.src, int(r.id), r.v, int(r.n)): (r.d, r.da, r.db, r.matters) for r in I.itertuples()}; R['twice'] = dict(by={}, less={}); lost = collections.Counter()
def found(of):
    """[both, found by one or the other counted once each] for demonstrable mistakes and for all"""
    s = H.get(of); o = np.zeros(6)
    if s is None: lost[of[0]] += 1; return o
    for z in s[1] | s[2]:
        w = C_.get((*of, z)); 
        if w is None: lost['mistake'] += 1; continue
        b, t = float(z in s[1] and z in s[2]), float(z in s[1]) + float(z in s[2]); o += [w[0] * b, w[0] * t, b, t, w[3] * b, w[3] * t]
    return o
def share(Z, W): return {n: 2 * (W @ Z[:, i]) / (W @ Z[:, i + 1]) for n, i in (('shown', 0), ('all', 2), ('matter', 4))}
def twice(name, Z, k):
    W = np.stack([np.bincount(z, minlength=len(Z)) for z in C.rng(k).integers(0, len(Z), (C.NB, len(Z)))]).astype(float); e, b = share(Z, np.ones((1, len(Z)))), share(Z, W); R['twice']['by'][name] = {n: pt(e[n][0], b[n]) for n in e} | dict(pieces=len(Z), mistakes=float(Z[:, 3].sum() - Z[:, 2].sum())); return e, b
ids = sorted({o[1] for o in H if o[0] == 'gdpval'}); Z = {v: np.array([found(('gdpval', i, v)) if ('gdpval', i, v) in H else np.zeros(6) for i in ids]) for v in NAMES_ } if (NAMES_ := (MEN, NEW, 'claude-opus-4-5', 'claude-opus-4-7')) else {}
T = {n: twice(n, Z[v], 167) for v, n in zip(NAMES_, ('professional', 'new', 'opus45', 'opus47'))}; dif = lambda x, y: {n: pt(x[0][n][0] - y[0][n][0], x[1][n] - y[1][n]) | dict(p=C.pboot(x[1][n] - y[1][n])) for n in x[0]}; R['twice']['less']['professional_new'] = dif(T['professional'], T['new'])
for lv, k in (('everyday', 168), ('demanding', 169)):
    ids = sorted({i for i, _ in OWN[lv]}); U = [v for v in VS + ('F3',) if (ids[0], v) in OWN[lv]]; t = {v: twice(f'{lv} {v}', np.array([found((f'loop {lv}', i, OWN[lv][i, v])) for i in ids]), k) for v in U}; R['twice']['less'][lv] = {v: dif(t['O'], t[v]) for v in U[1:]}
R['twice']['lost'] = dict(lost)
# ---- (d) the kinds
R['kinds'] = {}
for n, T in F.items():
    f = T[T.kind.isin(['write', 'calc'])]; o = {}
    for c in ('d', 'da', 'db', 'n_matter'): b, V_, df = C.ols(f[c], np.c_[np.ones(len(f)), f.kind == 'write', f.lp, f.zone], f.occ); o[c] = C.contrast(b, V_, df, [0, 1, 0, 0])
    g = T.groupby('kind'); say = T.said * ((T.da == 0).astype(float) + (T.db == 0)) / 2; R['kinds'][n] = dict(write_calc=o, by={k: dict(n=len(x), shown=float(x.d.mean()), all=float(x.n_matter.mean()), share=float(x.d.sum() / x.n_matter.sum()), passes=float(say[x.index].mean()), passes_all=float(x.none.mean())) for k, x in g}, order=list(g.d.mean().sort_values().index), order_all=list(g.n_matter.mean().sort_values().index))
R['interaction'] = interaction({v: G[v].drop(columns='kind', errors='ignore') for v in (MEN, NEW)}, 'd')
R['held'] = dict(a=R['people']['shown']['less']['ci'][0] > 0, b={lv: R['repair'][lv]['change']['F2']['ci'][1] < 0 for lv in R['repair']}, c=dict(people=R['twice']['less']['professional_new']['shown']['ci'][0] > 0, demanding=R['twice']['less']['demanding']['F2']['shown']['ci'][0] > 0), d=dict(write_calc=R['kinds']['everyday']['write_calc']['d']['ci'][0] > 0, ends=R['kinds']['everyday']['order'][0] == 'record' and R['kinds']['everyday']['order'][-1] == 'write')); json.dump(R, open(X / 'evidence.json', 'w'), indent=1, default=float)
pd.concat([t.assign(level=n)[['level', 'id', 'n_matter', 'd', 'da', 'db', 'said', 'none']] for n, t in F.items()] + [G[v].reset_index(drop=True).assign(level=f'gdpval {n}')[['level', 'id', 'n_matter', 'd', 'da', 'db', 'said', 'none']] for v, n in zip(NAMES_, ('professional', 'new', 'opus45', 'opus47'))]).to_csv(X / 'evidence_pieces.csv', index=False)
r = lambda v: {k: r(x) for k, x in v.items()} if isinstance(v, dict) else [r(x) for x in v] if isinstance(v, (list, tuple)) else round(float(v), 3) if isinstance(v, (float, np.floating)) else v
for k, v in r(R).items(): print('==', k); [print('  ', a, json.dumps(b, default=str)) for a, b in v.items()] if isinstance(v, dict) else print(v)
