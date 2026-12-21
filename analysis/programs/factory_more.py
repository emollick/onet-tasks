"""All assignments through the reviewers: what the log entry of 2026-12-14, 09:24 UTC says will be looked at beside the ten tests. Written at 09:30 UTC that day, before any result of that run had been read.
usage: factory_more.py <results folder> --factory DIR [--loop DIR] [--code DIR] [--last demanding=F3]      -> factory_more.json (after factory.py, whose factory_pieces.csv it reads)
aside    pieces in which the AI had put a file that was asked for beside the folder that is handed over, and a grader found it missing (the run's own program aside.py finds them): the level with and without them
bound    the level if every piece that has no reviewed version (stopped by the safety filter, or still at work) had stayed as it was at the first try
again    the pieces of the repair test, which went through the factory once in the test and once in this run: the share that passes in each, and how often both give the same answer
moved    have the graders changed? The control group (first tries graded again during this run), the pieces that were graded twice on 13 December (regraded.csv), and both together: second grading minus first
found    of the mistakes that one inspector finds, the share that the other finds too, by version (as in test 3), large and small: all pieces, and those that were graded after the first round as well (by lot). total: how many there are if those that both must have missed are added, a b / m (too low, because some are harder to find than others). gone_listed and gone_total: by how much the list of the two inspectors, and this number, get shorter from the first try to the reviewed version
hour     the gain of the pieces whose first try was graded before and after 22:00 UTC on 12 December, when our judges moved
start    what comes out by the number of mistakes that matter at the first try: the share that passes afterwards, and the mistakes left
who      the reviewers: how many comments that had to be put right per piece and round, how many of them the AI followed, and whether the checker confirmed a mistake in the version that they saw
words    words of the AI's message, and number of files, before and after"""
import argparse, calendar, collections, concurrent.futures as cf, importlib.util, json, pathlib, subprocess, tarfile, io, time, numpy as np, pandas as pd, core as C, sample as S
ap = argparse.ArgumentParser(); ap.add_argument('data'); ap.add_argument('--factory', required=True); ap.add_argument('--loop', default='/mnt/shared/loop'); ap.add_argument('--code', default='/mnt/shared/factory/code'); ap.add_argument('--last', action='append', default=[]); A = ap.parse_args()
X, D, L = map(pathlib.Path, (A.data, A.factory, A.loop)); LAST = dict(everyday='F1', demanding='F2') | dict(x.split('=') for x in A.last); js = lambda f: json.loads(f.read_text()) if f.exists() else None; LV = dict(everyday='everyday', demanding='hard'); CUT = calendar.timegm((2026, 12, 12, 22, 0, 0))
q = importlib.util.spec_from_file_location('aside', pathlib.Path(A.code) / 'aside.py'); aside = importlib.util.module_from_spec(q); q.loader.exec_module(aside)
P = pd.read_csv(X / 'factory_pieces.csv'); d = S.Data(X, prefix=False); FIRST = dict(everyday=d.E, demanding=d.Q); R = {}


def own(r, v):
    while r['versions'][v].get('same', v) != v: v = r['versions'][v]['same']
    return v


def mean(x, occ, k): x = np.asarray(x, float); W = C.cluster_draws(occ, k=k).astype(float); return dict(est=float(x.mean()), ci=C.ci((W @ x) / W.sum(1)), n=len(x))


def reports(lv, i):
    """{version: [found by the first, by the second, by both, listed]} from the reports that the checker upheld"""
    z = subprocess.run(['zstd', '-dc', str(D / lv / 't' / f'{i}.tar.zst')], capture_output=True); G = {}
    if z.returncode: return {}
    with tarfile.open(fileobj=io.BytesIO(z.stdout)) as t:
        for m in t:
            q = m.name.split('/')
            if len(q) == 4 and q[2] in ('g3', 'g3b') and q[3] in ('i1.json', 'i2.json', 'c.json'): G.setdefault(q[1] + ('' if q[2] == 'g3' else ' again'), {})[q[3][:-5]] = json.load(t.extractfile(m))
    def f(g): a, b, c = g['i1'], g['i2'], g['c']; k, n = len(a['mistakes']), len(a['mistakes']) + len(b['mistakes']); r = {x['n']: bool(x['real']) for x in c['rulings']}; u, w = sum(r.get(j, False) for j in range(1, k + 1)), sum(r.get(j, False) for j in range(k + 1, n + 1)); return [u, w, max(0, u + w - len(c['mistakes'])), len(c['mistakes'])]
    return {v: f(g) for v, g in G.items() if len(g) == 3}


def found(T, occ, V, k):
    """T: for each piece {version: [a, b, both, listed]}; V: the versions that each piece must have"""
    keep = [j for j, t in enumerate(T) if all(v in t for v in V)]
    if len(keep) < 20: return None
    W = C.cluster_draws(np.asarray(occ)[keep], k=k).astype(float); n = len(keep); w1 = np.ones(n); o = dict(pieces=n, by={}, diff={}); B = {}
    for v in V:
        a, b, m, c = np.array([T[j][v] for j in keep], float).T; s = lambda w: 2 * (w @ m) / (w @ (a + b)); t = lambda w: (w @ a) * (w @ b) / (w @ m) / w.sum(-1); l = lambda w: (w @ c) / w.sum(-1); B[v] = {n_: (float(f(w1)), f(W)) for n_, f in (('share', s), ('total', t), ('listed', l))}; o['by'][v] = {n_: dict(est=x[0], ci=C.ci(x[1])) for n_, x in B[v].items()}
    for u, v in zip(V, V[1:]): o['diff'][f'{v}-{u}'] = dict(share=dict(est=B[v]['share'][0] - B[u]['share'][0], ci=C.ci(B[v]['share'][1] - B[u]['share'][1])))
    a, z = V[0], V[-1]; o['diff'][f'{z}-{a}'] = dict(share=dict(est=B[z]['share'][0] - B[a]['share'][0], ci=C.ci(B[z]['share'][1] - B[a]['share'][1])))
    for n_ in ('listed', 'total'): o[f'gone_{n_}'] = dict(est=1 - B[z][n_][0] / B[a][n_][0], ci=C.ci(1 - B[z][n_][1] / B[a][n_][1]))
    o['less'] = dict(est=o['gone_listed']['est'] - o['gone_total']['est'], ci=C.ci((1 - B[z]['listed'][1] / B[a]['listed'][1]) - (1 - B[z]['total'][1] / B[a]['total'][1]))); return o


for j, lv in enumerate(('everyday', 'demanding')):
    g = P[P.level == lv]
    if not len(g): continue
    last = LAST[lv]; RR = {int(f.stem): js(f) for f in sorted((D / lv / 'r').glob('*.json'))}; n = g[~g.trial].reset_index(drop=True); o = R[lv] = {}
    two = lambda q, k: dict(pieces=len(q), **{f'{c}_{v}': mean(q[f'{c}_{v}'], q.occ, k) for c in ('free', 'matter') for v in 'OR'}, **{f'{c}_diff': mean(q[f'{c}_R'] - q[f'{c}_O'], q.occ, k) for c in ('free', 'matter')}, gone=float(1 - q.matter_R.sum() / q.matter_O.sum()))
    hit = {i for i, r in RR.items() if (a := aside.aside(r)) and a[2]}; o['aside'] = dict(ids=sorted(hit), all=two(n, 601), without=two(n[~n.id.isin(hit)], 601))
    f = FIRST[lv].drop_duplicates('id').set_index('id'); miss = sorted(set(f.index) - set(RR)); wait = (js(D / 'apart.json') or {}).get('wait', {}).get(lv, []); m = f.loc[miss]; b = pd.concat([n[['occ', 'free_O', 'free_R', 'matter_O', 'matter_R']], pd.DataFrame(dict(occ=m.occ, free_O=m.none, free_R=m.none, matter_O=m.n_matter if 'n_matter' in m else m.matter, matter_R=m.n_matter if 'n_matter' in m else m.matter))]); o['bound'] = dict(missing=[int(x) for x in miss], waiting=wait, **two(b, 602))
    t = g[g.trial]; old = {int(i): js(L / lv / 'r' / f'{i}.json') for i in t.id}; t = t[[bool(old.get(i)) and last in old[i]['versions'] for i in t.id]].reset_index(drop=True)
    if len(t) >= 20:
        x = np.array([float(old[i]['versions'][own(old[i], last)]['free']) for i in t.id]); y = np.array([float(old[i]['versions'][own(old[i], last)]['matter']) for i in t.id]); s = (x == t.free_R).to_numpy(float); pa, p1, p2 = s.mean(), x.mean(), t.free_R.mean(); ch = p1 * p2 + (1 - p1) * (1 - p2); clean = ((y == 0) == (t.matter_R == 0)).to_numpy(float)
        o['again'] = dict(pieces=len(t), test=mean(x, t.occ, 603), run=mean(t.free_R, t.occ, 603), diff=mean(t.free_R - x, t.occ, 603), same=mean(s, t.occ, 603), kappa=float((pa - ch) / (1 - ch)), clean_same=mean(clean, t.occ, 603), matter_test=float(y.mean()), matter_run=float(t.matter_R.mean()), matter_diff=mean(t.matter_R - y, t.occ, 603), first=float(t.free_O.mean()), unchanged=[sum(own(old[i], last) == 'O' for i in t.id), int(t.unchanged.sum()), sum(own(old[i], last) == 'O' and bool(u) for i, u in zip(t.id, t.unchanged))], rank=float(pd.Series(y).corr(t.matter_R, method='spearman')))
    if 'free_2' in n and (c := n[n.free_2.notna()]).shape[0] >= 20:
        u = pd.DataFrame(dict(occ=c.occ, free=c.free_2 - c.free_O, matter=c.matter_2 - c.matter_O, said=c.said_2 - c.said_O, of='control')); o['moved'] = dict(control={k: mean(u[k], u.occ, 604) for k in ('free', 'matter', 'said')})
        if (X / 'regraded.csv').exists():
            z = pd.read_csv(X / 'regraded.csv'); z = z[z.layer == LV[lv]]; fr = lambda a, b: ((a == 0) & (b == 0)).astype(float); v = pd.DataFrame(dict(occ=[S.TASK[int(i)]['occ'] for i in z.id], free=fr(z.n2, z.left2) - fr(z.n1, z.left1), matter=z.n2.astype(float) - z.n1, said=(z.left2 == 0).astype(float) - (z.left1 == 0), of='map')); w = pd.concat([u, v]); o['moved'] |= dict(map={k: mean(v[k], v.occ, 604) for k in ('free', 'matter', 'said')}, both={k: mean(w[k], w.occ, 604) for k in ('free', 'matter', 'said')}, in_both=int(len(set(c.id) & set(z.id))))
            for c_ in ('free', 'matter'): e, W = o['moved']['both'][c_], None; gain = n[f'{c_}_R'] - n[f'{c_}_O']; Wa, Wb = C.cluster_draws(n.occ, k=605).astype(float), C.cluster_draws(w.occ, k=606).astype(float); o['moved'][f'adjusted_{c_}'] = dict(est=float(gain.mean() - e['est']), ci=C.ci((Wa @ gain) / Wa.sum(1) - (Wb @ w[c_]) / Wb.sum(1)))
    with cf.ThreadPoolExecutor(6) as e: T = dict(zip(n.id, e.map(lambda i: reports(lv, i), n.id)))
    name = {i: own(RR[i], last) for i in n.id}; V = []
    for i in n.id:
        t_ = T[i]; r = RR[i]; z = {'O': t_.get('O')} | {v: t_.get(own(r, v)) for v in ('F1', 'F2', 'F3') if v in r['versions']}; z['R'] = z.get(last); z['2'] = t_.get('O again'); V.append({k: x for k, x in z.items() if x})
    o['found'] = dict(all=found(V, n.occ, ['O', 'R'], 607)); lot = [i for i, r in RR.items() if last == 'F2' and 'F1' in r['versions'] and (m_ := (r['made'].get('settings') or {}).get('middle')) and int(__import__('hashlib').sha1(f"middle:{r['level']}:{r['id']}".encode()).hexdigest(), 16) % m_ == 0]
    if lot: o['found']['lot'] = found([v if i in set(lot) else {} for i, v in zip(n.id, V)], n.occ, ['O', 'F1', 'F2'], 608)
    o['found']['control'] = found(V, n.occ, ['O', '2'], 609)
    h = np.array([RR[i]['first']['t'] for i in n.id]); o['hour'] = {k: two(n[m_], 610) for k, m_ in (('before', h < CUT), ('after', h >= CUT)) if m_.sum() >= 20}
    b_ = pd.cut(n.matter_O, [-1, 0, 1, 2, 3, 5, 99], labels=['0', '1', '2', '3', '4 or 5', '6 or more']); o['start'] = {str(k): dict(pieces=len(q), free=float(q.free_R.mean()), clean=float((q.matter_R == 0).mean()), matter_O=float(q.matter_O.mean()), matter_R=float(q.matter_R.mean())) for k, q in n.groupby(b_, observed=True)}
    W = collections.defaultdict(list)
    for i in n.id:
        r = RR[i]
        for k in range(1, int(last[1:]) + 1):
            p, v = 'O' if k == 1 else f'F{k - 1}', f'F{k}'; c = own(r, p); y = r['versions'][c].get('reviews') or {}; pts = r['versions'][v].get('points') if own(r, v) == v else None; a = r['versions'][v].get('answers') if own(r, v) == v else None; W[f'round {k}, revised'].append(float(own(r, v) == v)); must = [x for x in pts or [] if x.get('must')]; W[f'round {k}, must'].append(len(must)); W[f'round {k}, small'].append(len(pts or []) - len(must))
            if a: W[f'round {k}, followed'].append(np.mean([str(x.get('done')) == 'yes' for x in a if isinstance(x, dict)]))
    o['who'] = {k: dict(mean=float(np.mean(x)), n=len(x)) for k, x in W.items()}; O_, N_ = [RR[i]['versions']['O'] for i in n.id], [RR[i]['versions'][name[i]] for i in n.id]; o['words'] = {k: [float(np.mean([y[k] for y in Z if y.get(k) is not None])) for Z in (O_, N_)] for k in ('words', 'files', 'reading', 'slips') if all(k in y for y in O_[:5])}
(X / 'factory_more.json').write_text(json.dumps(R, indent=1)); print(json.dumps(R, indent=1)[:9000])
