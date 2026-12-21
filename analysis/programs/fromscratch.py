"""The everyday assignments that two judges from other companies graded from the start, in the second round (written before any of these grades had been read).
usage: fromscratch.py <results folder> [--outside DIR] [--ours DIR] -> fromscratch.json, fromscratch_pieces.csv
Who: for the first 100 tasks of the second round's random order, the same two cheaper models that had been drawn for the question about time (GPT-6.1 Terra, Muse Ember, DeepSeek V4.1 Flash) did every step on their own, as two inspectors, a checker and a judge, and saw nothing of ours.
level    theirs (the mean of the two) and ours on the same pieces: mistakes that matter, share of pieces with one, how many of 100 professionals would do better, nothing left to do, minutes left, share of the hours saved (each judge with its own hours). 'set' is our mean over all everyday pieces of the first pass plus the mean difference on these, which is what our total becomes if the outside judges are right
judges   the same for each judge
seen     the same judge on the same piece twice: with our list of mistakes in hand, and after its own search. Does our list make them stricter?
Then, if swap.py has run (check, match2, match3), with OUR checker ruling on the reports of THEIR inspectors, so that all searches are held to one standard:
check    the share of their reports that each checker upholds, and the mistakes that matter per piece by their search and our checker
match    the share of their mistakes that matter that is on our list, the share of ours that is on theirs, and the number per piece that this points to (ours divided by the share of theirs that we have as mattering), as in swap_sum.py
three    three searches of the same piece (ours and the two outside ones): how many mistakes that matter were found by one, two or all three; how many are known after all three; and Chao's lower bound for the number there are, S + (2/3) n1(n1-1) / (2(n2+1)). A fault counts as mattering if at least one of the three lists says that it matters, and as found by a search if it is on that list in any form
groups   documents, plans and reviews against calculations and records, by every count
Intervals: occupations drawn again, 5,000 times."""
import argparse, collections, json, pathlib, numpy as np, pandas as pd, core as C, sample as S
ap = argparse.ArgumentParser(); ap.add_argument('data'); ap.add_argument('--outside', default='/mnt/shared/outside'); ap.add_argument('--ours', default='/home/study/paper/data/outside'); A = ap.parse_args(); X, V, U = pathlib.Path(A.data), pathlib.Path(A.outside), pathlib.Path(A.ours); R = {}
js = lambda f: json.loads(f.read_text()) if f.exists() else None; plan = {int(u['task']): u['judges'] for u in json.loads((V / 'plans/onejob_scratch.json').read_text())['units']}; d = S.Data(X, first=True); E = d.E[d.E.left.notna()].copy().reset_index(drop=True); ids = set(E.id); sp = lambda s: [float(x) for x in str(s).split()]
MEAS = ('n_matter', 'any', 'better', 'nothing', 'left', 'said')      # since 2026-12-12 nothing = nothing is left by the judge's word AND the list of the same side has no mistake that matters (additions, 05:35); said = the word alone


def minutes(t, h): return 0. if t['left'] == 'nothing' else h * 60. if t['left'] == 'start again' else min(h * 60., float(sum(float(x['minutes']) for x in t['todo'])))


def vote(j, i):
    q = V / 'votes' / j / 'everyday' / str(i); h = js(q / 'a/hours/h1.json'); c, p, t = (js(q / 'real/chain' / f'{k}.json') for k in ('c', 'j1', 't1')); two = [js(q / 'real/chain' / f'{k}.json') for k in ('i1', 'i2')]; t0 = js(q / 'real/time/t1.json')
    if not (h and c and p and t and all(two)): return None
    m = minutes(t, h['hours']); n = sum(bool(x['matters']) for x in c['mistakes']); return dict(judge=j, id=i, n_matter=float(n), any=float(n > 0), n_mistakes=len(c['mistakes']), reports=sum(len(x['mistakes']) for x in two), upheld=sum(bool(x['real']) for x in c['rulings']), better=float(p['better']), nothing=float(t['left'] == 'nothing' and (n == 0 or not S.strict(X))), said=float(t['left'] == 'nothing'), left=m, hours=float(h['hours']), nothing_with_list=float(t0['left'] == 'nothing') if t0 else np.nan, left_with_list=minutes(t0, h['hours']) if t0 else np.nan)


L = pd.DataFrame([v for i, J in plan.items() if i in ids for j in J if (v := vote(j, i))]); full = L.groupby('id').judge.nunique(); full = set(full[full == 2].index); L = L[L.id.isin(full)].merge(E[['id', 'occ', 'fam', 'kind', 'person', 'zone']], on='id')
E['o_n_matter'], E['o_any'] = E.n_matter.astype(float), (E.n_matter > 0).astype(float); E['o_better'] = E.betters.map(lambda s: np.mean(sp(s))); E['o_said'] = E.lefts.map(lambda s: np.mean([x == 0 for x in sp(s)])); E['o_nothing'] = E.o_said * ((E.n_matter == 0) if S.strict(X) else 1); E['o_left'] = E.lefts.map(lambda s: np.mean(sp(s))); E['o_hours'] = E.person.astype(float)
P = L.groupby('id')[list(MEAS) + ['hours', 'n_mistakes']].mean().add_prefix('t_'); E = E.merge(P, left_on='id', right_index=True, how='left'); c = E.t_n_matter.notna().to_numpy(); W = C.cluster_draws(E.occ, k=81).astype(float); print(int(c.sum()), 'tasks with two judges from scratch;', len(L), 'gradings')
wm = lambda w, v: (w * v).sum(-1) / w.sum(-1); R['n'] = dict(tasks=int(c.sum()), occupations=int(E.occ[c].nunique()), all=len(E)); R['level'] = {}
for k in MEAS:
    o, t = E['o_' + k].to_numpy(float), np.where(c, E['t_' + k].to_numpy(float), 0.); run = lambda w: dict(theirs=wm(w * c, t), ours=wm(w * c, o), all_ours=wm(w, o), set=wm(w, o) + wm(w * c, t - np.where(c, o, 0.))); e, b = run(np.ones(len(E))), run(W); R['level'][k] = {a: dict(est=float(v), ci=C.ci(b[a])) for a, v in e.items()} | dict(diff=dict(est=float(e['theirs'] - e['ours']), ci=C.ci(b['theirs'] - b['ours'])), rank=C.spearman(E['t_' + k][c], E['o_' + k][c]))
sv = lambda w, side: 1 - (w * c * np.where(c, E[side + 'left'], 0.)).sum(-1) / (60 * (w * c * np.where(c, E[side + 'hours'], 0.)).sum(-1)); R['level']['saved'] = {n: dict(est=float(sv(np.ones(len(E)), s)), ci=C.ci(sv(W, s))) for n, s in (('theirs', 't_'), ('ours', 'o_'))}
own = E.set_index('id'); R['judges'] = {j: dict(n=len(g), reports=float(g.reports.mean()), upheld=float(g.upheld.sum() / g.reports.sum()) if g.reports.sum() else None, **{k: float(g[k].mean()) for k in MEAS}, saved=float(1 - g.left.sum() / (60 * g.hours.sum())), **{'ours_' + k: float(own.loc[g.id, 'o_' + k].mean()) for k in MEAS}) for j, g in L.groupby('judge')}
z = L[L.nothing_with_list.notna()]; B = C.cluster_draws(z.occ, k=82).astype(float); dd = (z.said - z.nothing_with_list).to_numpy(); R['seen'] = dict(n=len(z), from_scratch=float(z.said.mean()), with_our_list=float(z.nothing_with_list.mean()), diff=dict(est=float(dd.mean()), ci=C.ci(C.wmean(dd, B))), same=float((z.said == z.nothing_with_list).mean()), kappa=C.kappa(z.said, z.nothing_with_list), left=float(z.left.mean()), left_with_list=float(z.left_with_list.mean()))
q_ = E[c]; R['by_matter'] = {n: dict(theirs={j: dict(n=len(g), k=int(g.said.sum()), share=float(g.said.mean()) if len(g) else None) for j, g in [('all', t), *t.groupby('judge')]}, ours=dict(n=len(o), share=float(o.o_said.mean()))) for n, t, o in (('without', L[L.n_matter == 0], q_[q_.n_matter == 0]), ('with', L[L.n_matter > 0], q_[q_.n_matter > 0]))}      # what each says when a mistake that matters is on its own list
DOC, NUM = ('write', 'plan', 'judge'), ('calc', 'record')
def groups(T, cols): return {n: dict(n=int(m.sum()), **{k: float(T[k][m].mean()) for k in cols}) for n, m in (('documents', T.kind.isin(DOC)), ('numbers', T.kind.isin(NUM)))}
R['groups'] = groups(E[c], ['o_n_matter', 't_n_matter', 'o_nothing', 't_nothing', 'o_better', 't_better', 'person'])
# ---- one checker for all searches, and what the lists share
M2, M3 = js(U / 'match2.json') or {}, js(U / 'match3.json') or {}; K = []; T3 = []
for i in sorted(full):
    keys = [f'{j}.everyday.{i}.real' for j in plan[i]]; sw = [js(U / 'swap' / f'{k}.json') for k in keys]
    if not all(sw) or not all(k in M2 for k in keys): continue
    occ, kind = own.loc[i, 'occ'], own.loc[i, 'kind']
    for j, k, s in zip(plan[i], keys, sw):
        q = M2[k]; o, t, pr = q['ours'], q['theirs'], q['pairs']; to, tt = collections.defaultdict(list), collections.defaultdict(list); [(to[a].append(b), tt[b].append(a)) for a, b in pr]
        K.append(dict(judge=j, id=i, occ=occ, kind=kind, reports=s['reports'], ours_real=sum(bool(r['real']) for r in s['rulings']), theirs_real=sum(bool(r['real']) for r in s['theirs']['rulings']), n_swap=sum(bool(x['matters']) for x in s['mistakes']), n_theirs=sum(bool(x['matters']) for x in s['theirs']['mistakes']), n_ours=sum(x[1] for x in o),
                      seen=sum(1 for b, m in enumerate(t) if m[1] and tt[b]), seen_matter=sum(1 for b, m in enumerate(t) if m[1] and any(o[a][1] for a in tt[b])), back=sum(1 for a, m in enumerate(o) if m[1] and to[a]), back_matter=sum(1 for a, m in enumerate(o) if m[1] and any(t[b][1] for b in to[a]))))
    if str(i) not in M3: continue
    lists = [M2[keys[0]]['ours'], M2[keys[0]]['theirs'], M2[keys[1]]['theirs']]; node = [(s, n) for s, l in enumerate(lists) for n in range(len(l))]; up = {v: v for v in node}
    def root(v):
        while up[v] != v: v = up[v]
        return v
    for (s1, s2), pr in (((0, 1), M2[keys[0]]['pairs']), ((0, 2), M2[keys[1]]['pairs']), ((1, 2), M3[str(i)]['pairs'])):
        for a, b in pr: up[root((s1, a))] = root((s2, b))
    g = collections.defaultdict(list); [g[root(v)].append(v) for v in node]; f = [0, 0, 0, 0]; by = collections.Counter()
    for v in g.values():
        if any(lists[s][n][1] for s, n in v): who = tuple(sorted({s for s, _ in v})); f[len(who)] += 1; by[''.join('OAB'[s] for s in who)] += 1
    T3.append(dict(id=i, occ=occ, kind=kind, n1=f[1], n2=f[2], n3=f[3], **{f'by_{k}': by.get(k, 0) for k in ('O', 'A', 'B', 'OA', 'OB', 'AB', 'OAB')}))
if K:
    K = pd.DataFrame(K); B = C.cluster_draws(K.occ, k=83).astype(float); s = lambda n: ((B * K[n].to_numpy(float)).sum(1), float(K[n].sum())); rt = lambda a, b: dict(est=s(a)[1] / s(b)[1], ci=C.ci(s(a)[0] / s(b)[0]), k=int(s(a)[1]), n=int(s(b)[1])) if s(b)[1] else None; mean = lambda n: dict(est=float(K[n].mean()), ci=C.ci(C.wmean(K[n], B)))
    R['check'] = dict(pieces=len(K), tasks=int(K.id.nunique()), reports=int(K.reports.sum()), ours_real=rt('ours_real', 'reports'), theirs_real=rt('theirs_real', 'reports'), n_ours=mean('n_ours'), n_swap=mean('n_swap'), n_theirs=mean('n_theirs'), judges={j: dict(n=len(g), ours_real=float(g.ours_real.sum() / g.reports.sum()), theirs_real=float(g.theirs_real.sum() / g.reports.sum()), n_swap=float(g.n_swap.mean()), n_theirs=float(g.n_theirs.mean()), n_ours=float(g.n_ours.mean()), seen=float(g.seen.sum() / g.n_swap.sum()) if g.n_swap.sum() else None) for j, g in K.groupby('judge')}, groups=groups(K, ['n_ours', 'n_swap', 'n_theirs']))
    R['match'] = dict(seen=rt('seen', 'n_swap'), seen_matter=rt('seen_matter', 'n_swap'), back=rt('back', 'n_ours'), back_matter=rt('back_matter', 'n_ours'))
    with np.errstate(all='ignore'): q = s('n_ours')[0] / B.sum(1) / (s('seen_matter')[0] / s('n_swap')[0]); R['match']['total'] = dict(est=float(K.n_ours.mean() / R['match']['seen_matter']['est']) if R['match']['seen_matter']['est'] else None, ci=C.ci(np.where(np.isfinite(q), q, np.nan)), ours=float(K.n_ours.mean()))
if T3:
    T = pd.DataFrame(T3); B = C.cluster_draws(T.occ, k=84).astype(float); N = len(T); chao = lambda n1, n2, n3: n1 + n2 + n3 + 2 / 3 * n1 * np.maximum(n1 - 1, 0) / (2 * (n2 + 1)); b = [(B * T[k].to_numpy(float)).sum(1) for k in ('n1', 'n2', 'n3')]; e = [float(T[k].sum()) for k in ('n1', 'n2', 'n3')]; w = B.sum(1)
    R['three'] = dict(tasks=N, found_by=dict(one=int(e[0]), two=int(e[1]), three=int(e[2])), by={k[3:]: int(T[k].sum()) for k in T if k.startswith('by_')}, known=dict(est=sum(e) / N, ci=C.ci(sum(b) / w)), chao=dict(est=float(chao(*e)) / N, ci=C.ci(chao(*b) / w)), share_one=dict(est=e[0] / sum(e), ci=C.ci(b[0] / sum(b))) if sum(e) else None)
E[c][['id', 'occ', 'kind', 'person', *[f'{a}_{k}' for a in 'ot' for k in MEAS]]].to_csv(X / 'fromscratch_pieces.csv', index=False); json.dump(R, open(X / 'fromscratch.json', 'w'), indent=1, default=float)
if __name__ == '__main__':
    r = lambda v: {k: r(x) for k, x in v.items()} if isinstance(v, dict) else [r(x) for x in v] if isinstance(v, (list, tuple)) else round(float(v), 3) if isinstance(v, (float, np.floating)) else v
    for k, v in r(R).items():
        print('##', k)
        for a, b_ in v.items(): print('  ', a, json.dumps(b_)[:700])
