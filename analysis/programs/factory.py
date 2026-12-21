"""All assignments through the reviewers: the tests of 2026-12-12, 16:37 UTC (plan/additions.md), which were fixed before that run had been planned in detail. Written the same day at 16:40 UTC, before the run had begun, and tried out on the pieces of the repair test and on invented records whose answers were known.
usage: factory.py <results folder> --factory DIR [--last demanding=F3] [--rehearse]      -> factory.json, factory_pieces.csv
DIR/<everyday|demanding>/r/<id>.json and t/<id>.tar.zst: what /mnt/shared/loop/code/gofactory.sh writes. The first try (O) has the run's own grades with the message, the reviewed version (F1, F2 or F3) new ones of the same kind. Only read
--rehearse: the 200 pieces of the repair test stand in for the run (--factory is then their folder). Otherwise they are left out of every test, because they gave us the ideas, and 'all' has the levels with them
"Reviewed" is the version after the last planned round: F1 in everyday work, F2 in demanding work, unless --last says otherwise. A version in which nothing was changed has the grades of the one before it. Intervals: 5,000 draws of whole occupations.
level     both versions: no human effort needed (with the rule, and by the judges' word alone), no mistake that matters, mistakes that matter, minutes left, of 100 would do better, hours saved; their differences; the share of the mistakes that is gone; the AI's minutes
cuts      the same by kind of work, hours and job family
tests     1 gain, 2 kinds, 3 harder, 4 longer (and power), 5 danger (if <results>/factory_danger.csv is there), 6 sound, 7 people (if DIR/gdpval is there): what was expected, what came out, and whether it holds
          8 blind, 9 needed (if DIR/look is there: demanding pieces that also got another look by the AI alone), fixed on 2026-12-12 between 17 and 18 UTC, before the run had begun, like trace, two and look below
trace     what the agent that laid both versions side by side says about the mistakes that matter and that graders confirmed who saw one version alone: put right, new and still there, also by kind
look      another look and the reviewers on the same demanding pieces: both against the first try and against each other
rounds    the demanding pieces that were graded after the first round as well, one in five, picked by chance by the run's program (a coin made from the task's number): does the second round add to the first? With 10, the test of it
two       the tasks with two attempts (DIR/second): how far both attempts agree, before and after the reviewers. No expectation
control   the first tries that were graded once more during the run (versions.O.again), beside the run's own grades of the same pieces. If the two differ by more than chance, the graders have changed, and adjusted has the gain with that difference taken off
2 and the power in 4: given how many mistakes both versions of a piece have together, the chance that one of them is in the reviewed version is p with log(p / (1 - p)) = a + b * kind + c * log(hours) + d * job zone (Poisson counts in pairs). exp(b) is the ratio of the factors by which mistakes fall, c the change in the power with which they grow with the hours"""
import argparse, collections, concurrent.futures as cf, hashlib, io, json, pathlib, subprocess, tarfile, numpy as np, pandas as pd, core as C, sample as S, horizon as H, remains as M
ap = argparse.ArgumentParser(); ap.add_argument('data'); ap.add_argument('--factory', required=True); ap.add_argument('--last', action='append', default=[]); ap.add_argument('--rehearse', action='store_true'); ap.add_argument('--loop', default='/mnt/shared/loop'); ap.add_argument('--no-archives', action='store_true')
A = ap.parse_args(); X, D, L = map(pathlib.Path, (A.data, A.factory, A.loop)); LAST = dict(everyday='F1', demanding='F2') | dict(x.split('=') for x in A.last); LV = {'everyday': 'everyday', 'demanding': 'hard'}; js = lambda f: json.loads(f.read_text()) if f.exists() else None
LOST = {(r.layer, int(r.id)) for r in pd.read_csv(X / 'lost.csv').itertuples()} if (X / 'lost.csv').exists() else set()      # first tries whose message to the client our own program had lost (lost.py). A review would put that right as well, so they are left out of every test (decided on 2026-12-12 at 18:10 UTC, before the run had begun)
GOOD, LONG = ('calc', 'record'), ('write', 'plan', 'judge'); NUM = ('matter', 'left', 'better', 'judged')      # test 2: calculations and records against documents, plans and reviews


def own(r, v):
    while r['versions'][v].get('same', v) != v: v = r['versions'][v]['same']
    return v


def spent(r, v):
    """the AI's minutes for a version, reviewers side by side; None where a step has no time"""
    q = r['versions']; t = (q['O'].get('run') or {}).get('secs') or np.nan
    for k in range(1, int(v[1:]) + 1):
        p = 'O' if k == 1 else f'F{k - 1}'; t += max([x.get('secs') or 0 for x in (q[own(r, p)].get('reviews') or {}).values()], default=0) * (own(r, p) == p) + ((q[f'F{k}'].get('run') or {}).get('secs') or 0)
    return t / 60


def row(r, last, lv, occ, **more):
    o, n = r['versions']['O'], r['versions'][own(r, last)]; z = dict(id=int(r['id']), level=lv, occ=occ, fam=occ[:2], hours=float(o['hours']), unchanged=own(r, last) == 'O') | more
    for s, x in (('O', o), ('R', n), *([('2', o['again'])] if o.get('again') else [])): z |= {f'{k}_{s}': float(x[k]) for k in NUM} | {f'free_{s}': float(bool(x['free'])), f'said_{s}': float(x['judged'] == 0), f'clean_{s}': float(x['matter'] == 0)}
    for s in 'OR': assert z[f'free_{s}'] == z[f'said_{s}'] * z[f'clean_{s}'], f"{lv} {r['id']}: the record and the rule disagree"
    return z


def pieces(lv):
    last = LAST[lv]; skip = set() if A.rehearse else set(map(str, js(L / lv / 'order.json')[:100])); rows = []; K = pd.read_csv(X / 'kinds.csv').query('layer == @LV[@lv]').drop_duplicates('id').set_index('id').kind.to_dict() if (X / 'kinds.csv').exists() else {}
    for f in sorted((D / lv / 'r').glob('*.json')):
        if A.rehearse and f.stem not in set(map(str, js(L / lv / 'order.json')[:100])): continue
        r = js(f); i = int(r['id'])
        if last not in r['versions'] or (lv, i) in LOST: continue
        occ = S.TASK[i]['occ']; rows.append(row(r, last, lv, occ, zone=S.D['occ'][occ].get('zone'), kind=K.get(i), trial=f.stem in skip, minutes_O=spent(r, 'F0'), minutes_R=spent(r, last)))
    return pd.DataFrame(rows)


def compare(g, k):
    """levels of both versions, their difference, and the share of the mistakes that is gone"""
    n = len(g); W = C.cluster_draws(g.occ, k=k).astype(float); m = lambda x: (W @ np.asarray(x, float)) / W.sum(1); e = lambda x: dict(est=float(np.mean(x)), ci=C.ci(m(x))); o = dict(pieces=n, occupations=int(g.occ.nunique()), unchanged=int(g.unchanged.sum()), O={}, R={}, diff={})
    for c in ('free', 'said', 'clean', 'matter', 'left', 'better', 'minutes'): a, b = g[f'{c}_O'].to_numpy(float), g[f'{c}_R'].to_numpy(float); o['O'][c], o['R'][c], o['diff'][c] = e(a), e(b), e(b - a)
    h = 60 * g.hours.to_numpy(float); s = {v: (1 - g[f'left_{v}'].sum() / h.sum(), 1 - (W @ g[f'left_{v}'].to_numpy(float)) / (W @ h)) for v in 'OR'}; o['O']['saved'], o['R']['saved'] = (dict(est=float(s[v][0]), ci=C.ci(s[v][1])) for v in 'OR'); o['diff']['saved'] = dict(est=float(s['R'][0] - s['O'][0]), ci=C.ci(s['R'][1] - s['O'][1]))
    a, b = g.matter_O.to_numpy(float), g.matter_R.to_numpy(float); o['gone'] = dict(est=float(1 - b.sum() / a.sum()), ci=C.ci(1 - (W @ b) / (W @ a))) if a.sum() else None; return o


def paired(g, Z, k):
    """logistic regression of the share of a piece's mistakes (both versions together) that are in the reviewed version, weighted with their number"""
    t = (g.matter_O + g.matter_R).to_numpy(float); ok = t > 0; y = np.where(ok, g.matter_R / np.where(ok, t, 1), 0); Z = np.asarray(Z, float); c = Z.mean(0); c[0] = 0; Z = Z - c; W = C.cluster_draws(g.occ, k=k).astype(float) * t; B = np.concatenate([H.newton(Z[ok], y[ok], w[:, ok]) for w in np.array_split(W, 25)]); return H.newton(Z[ok], y[ok], t[None, ok])[0], B


def kinds(g, k):
    g = g[g.kind.notna() & pd.to_numeric(g.zone, errors='coerce').notna()]; a, b = g.kind.isin(GOOD).to_numpy(float), g.kind.isin(LONG).to_numpy(float)
    if min(a.sum(), b.sum()) < 10: return None
    e, B = paired(g, np.c_[np.ones(len(g)), a, 1 - a - b, np.log(g.hours), g.zone.astype(float)], k); f = {n: compare(g[w > 0], k) for n, w in (('good', a), ('long', b))}; r = dict(est=float(np.exp(e[1])), ci=C.ci(np.exp(B[:, 1]))); W = C.cluster_draws(g.occ, k=k).astype(float)
    gap = {}      # the gap between the two groups in the share that needs no human effort, at the same size and preparation, before and after
    for v in 'OR': z = np.c_[np.ones(len(g)), a, 1 - a - b, np.log2(g.hours), g.zone.astype(float)]; y = g[f'free_{v}'].to_numpy(float); q = lambda w: np.linalg.solve((z * w[:, None]).T @ z, z.T @ (w * y))[1]; gap[v] = (q(np.ones(len(g))), np.array([q(w) for w in W]))
    return dict(ratio=r, n=dict(good=int(a.sum()), long=int(b.sum())), gone={n: x['gone'] for n, x in f.items()}, free={n: {v: x[v]['free']['est'] for v in 'OR'} for n, x in f.items()}, matter={n: {v: x[v]['matter']['est'] for v in 'OR'} for n, x in f.items()}, gap={v: dict(est=float(x[0]), ci=C.ci(x[1])) for v, x in gap.items()} | {'R-O': dict(est=float(gap['R'][0] - gap['O'][0]), ci=C.ci(gap['R'][1] - gap['O'][1]))})


def archive(lv, i, last):
    """[found by the first inspector, by the second, by both] for the first try and the reviewed version, from the reports that the checker upheld (as in overlap.py)"""
    f = D / lv / 't' / f'{i}.tar.zst'
    if not f.exists(): return None
    z = subprocess.run(['zstd', '-dc', str(f)], capture_output=True); G = {}
    if z.returncode: return None
    with tarfile.open(fileobj=io.BytesIO(z.stdout)) as t:
        for m in t:
            q = m.name.split('/')
            if len(q) == 4 and q[2] == 'g3' and q[3] in ('i1.json', 'i2.json', 'c.json'): G.setdefault(q[1], {})[q[3][:-5]] = json.load(t.extractfile(m))
    def both(g):
        a, b, c = g['i1'], g['i2'], g['c']; k, n = len(a['mistakes']), len(a['mistakes']) + len(b['mistakes']); r = {x['n']: bool(x['real']) for x in c['rulings']}; u, w = sum(r.get(j, False) for j in range(1, k + 1)), sum(r.get(j, False) for j in range(k + 1, n + 1)); return [u, w, max(0, u + w - len(c['mistakes']))]
    return {v: both(g) for v, g in G.items() if len(g) == 3}


def harder(g, lv, k):
    last = LAST[lv]
    with cf.ThreadPoolExecutor(8) as e: T = list(e.map(lambda i: archive(lv, i, last), g.id))
    keep, M = [], []
    for j, (t, u) in enumerate(zip(T, g.unchanged)):
        if not t or 'O' not in t: continue
        v = 'O' if u else next((f'F{x}' for x in range(int(last[1:]), 0, -1) if f'F{x}' in t), None)      # the last version that was made anew
        if v: keep.append(j); M.append(t['O'] + t[v])
    if len(M) < 20: return None
    M = np.array(M, float); W = C.cluster_draws(g.occ.to_numpy()[keep], k=k).astype(float); s = lambda a, b, m, w: 2 * (w @ m) / (w @ (a + b)); w1 = np.ones(len(M)); e, B = ([s(*M[:, j:j + 3].T, w) for j in (0, 3)] for w in (w1, W)); return dict(pieces=len(M), of=len(g), O=dict(est=float(e[0]), ci=C.ci(B[0])), R=dict(est=float(e[1]), ci=C.ci(B[1])), diff=dict(est=float(e[1] - e[0]), ci=C.ci(B[1] - B[0])))


def longer(g, k):
    x = np.log2(g.hours.to_numpy(float)); c = x.mean(); Z = np.c_[np.ones(len(x)), x - c]; W = C.cluster_draws(g.occ, nb=H.NB, k=k).astype(float); P = {}
    for v in 'OR': y = g[f'clean_{v}'].to_numpy(float); b, B = (H.newton(Z, y, w) for w in (np.ones((1, len(y))), W)); P[v] = tuple(H.at(q[:, 0] - c * q[:, 1], q[:, 1], .5) for q in (b, B))
    e, B = paired(g, np.c_[np.ones(len(g)), np.log(g.hours)], k + 1); fin = lambda q: [float(min(z, 1e6)) for z in q]
    return dict(half={v: dict(est=float(min(a[0], 1e6)), ci=fin(H.q(b))) for v, (a, b) in P.items()}, times=dict(est=float(min(P['R'][0][0] / P['O'][0][0], 1e6)), ci=fin(H.q(P['R'][1] / P['O'][1]))), power=dict(est=float(e[1]), ci=C.ci(B[:, 1])))


def sound(g, lv, k):
    """of the pieces that needed no human effort at the first try, the share that still needs none after the reviewers; and for scale, the share of the repair test's first tries that still needed none when they were graded a second time, unchanged"""
    q = g[g.free_O == 1]; W = C.cluster_draws(q.occ, k=k).astype(float); y = q.free_R.to_numpy(float); a, A_ = float(y.mean()), (W @ y) / W.sum(1); d = S.Data(X, prefix=False); e = (d.E if lv == 'everyday' else d.Q).drop_duplicates('id').set_index('id').none.to_dict(); T = [(float(r['versions']['O']['free']), S.TASK[int(i)]['occ']) for i in js(L / lv / 'order.json')[:100] if (r := js(L / lv / 'r' / f'{i}.json')) and e.get(int(i)) == 1]
    if len(T) < 10: return dict(n=len(q), after=dict(est=a, ci=C.ci(A_)), twice=None)
    t = np.array([x[0] for x in T]); V = C.cluster_draws([x[1] for x in T], k=k + 1).astype(float); B = (V @ t) / V.sum(1); return dict(n=len(q), after=dict(est=a, ci=C.ci(A_)), twice=dict(n=len(t), est=float(t.mean()), ci=C.ci(B)), diff=dict(est=float(a - t.mean()), ci=C.ci(A_ - B)))


def danger(g):
    """factory_danger.csv: level, id, first, reviewed (1 if two of three judges with the work open would stop it because of a mistake that could hurt somebody)"""
    f = X / 'factory_danger.csv'
    if not f.exists(): return None
    q = g.merge(pd.read_csv(f), on=['level', 'id']); W = C.cluster_draws(q.occ, k=480).astype(float); a, b = q['first'].to_numpy(float), q.reviewed.to_numpy(float); return dict(pieces=len(q), first=int(a.sum()), reviewed=int(b.sum()), ratio=dict(est=float(b.sum() / a.sum()), ci=C.ci((W @ b) / np.maximum(W @ a, 1))))


def stage(name, last, occ=None):
    """a small stage by itself: its pieces as in pieces()"""
    rows = []
    for f in sorted((D / name / 'r').glob('*.json')):
        if last in (r := js(f))['versions']: rows.append(row(r, last, name, (occ or {}).get(int(r['id'])) or S.TASK[int(r['id'])]['occ'], minutes_O=spent(r, 'F0'), minutes_R=spent(r, last)))
    return pd.DataFrame(rows)


def trace(R_, last, occ, k):
    """what became of the mistakes that matter, strictly: only those that a grader confirmed who saw one version alone. Partly counts as half. Where the first try was graded once more, as in the repair test, the mistakes that only its first grading knew are left out, because they would give it one search more than the new version. made: of the mistakes confirmed in the reviewed version the share that was not in the first try"""
    Z = []; KIND = collections.defaultdict(lambda: np.zeros(3))
    for r in R_:
        w = own(r, last); z = np.zeros(5); again = r['first']['mistakes'] != r['versions']['O']['mistakes']; z[4] = r['versions'][w]['matter']
        if w == 'O': z[2] = z[4]; Z.append(z); continue
        c = r['cmp'].get(f'trace_{w}')
        if not c: Z.append(z * np.nan); continue
        o, n = ('A', 'B') if c['A'] == 'O' else ('B', 'A'); kinds_ = {(s, m[0]): m[1] for s, q in (('first', r['first']['mistakes']), ('O', r['versions']['O']['mistakes']), ('new', r['versions'][w]['mistakes'])) for m in q}
        for m in c['mistakes']:
            src = [c['reports'][j - 1] for j in m['reports']]; a, b = HALF[m[o]], HALF[m[n]]
            z[3] += max(0, b - a) * sum(x['of'] == 'new' and bool(x['matters']) for x in src)
            if not m['matters'] or not src or not (a or b) or (again and {x['of'] for x in src} == {'first'}): continue
            y = np.array([max(0, a - b), max(0, b - a), min(a, b)]); z[:3] += y; KIND[kinds_.get((src[0]['of'], src[0]['what']), 'unknown')] += y
        Z.append(z)
    Z = np.array(Z); ok = ~np.isnan(Z[:, 0]); Z, oc = Z[ok], np.asarray(occ)[ok]; W = C.cluster_draws(oc, k=k).astype(float); s, B = Z.sum(0), W @ Z; q = np.divide(B[:, 0], B[:, 1], out=np.full(len(B), np.inf), where=B[:, 1] > 0)
    return dict(pieces=len(Z), right=float(s[0]), new=float(s[1]), kept=float(s[2]), for_each_new=dict(est=float(s[0] / s[1]) if s[1] else None, ci=[float(min(x, 1e6)) for x in np.quantile(q, [.025, .975], method='lower')]), made=dict(est=float(s[3] / s[4]) if s[4] else None, ci=C.ci(B[:, 3] / np.maximum(B[:, 4], 1))), kind={a: dict(right=float(b[0]), new=float(b[1]), kept=float(b[2])) for a, b in sorted(KIND.items())})


def look(k):
    """tests 8 and 9: another look by the AI alone (A) beside the reviewers, on the same demanding pieces. The repair test's own pieces in a rehearsal"""
    last = LAST['demanding']; P = []
    for f in sorted((D / ('demanding' if A.rehearse else 'look') / 'r').glob('*.json')):
        a, b = js(f), js(D / 'demanding/r' / f.name)
        if A.rehearse and f.stem not in set(map(str, js(L / 'demanding/order.json')[:100])): continue
        if a and b and 'A' in a['versions'] and last in b['versions'] and ('demanding', int(f.stem)) not in LOST: P.append((a, b))
    if len(P) < 20: return None
    occ = [S.TASK[int(a['id'])]['occ'] for a, _ in P]; W = C.cluster_draws(occ, k=k).astype(float); F = {v: [M.follow(p[j], v) for p in P] for j, v in ((0, 'A'), (1, last))}; gone, B = {}, {}
    for v, q in F.items():
        for g in M.GROUPS: n, x = (np.array([z[g][j] for z in q], float) for j in (0, 1)); B[v, g] = (float(x.sum() / n.sum()), (W @ x) / np.maximum(W @ n, 1)); gone.setdefault(v, {})[g] = dict(n=int(n.sum()), est=B[v, g][0], ci=C.ci(B[v, g][1]))
    d = lambda *q: dict(est=float(sum(s * B[v, g][0] for s, v, g in q)), ci=C.ci(sum(s * B[v, g][1] for s, v, g in q))); first = d((1, 'A', 'facts'), (-1, 'A', 'reason')); more = d((1, last, 'reason'), (-1, 'A', 'reason'), (-1, last, 'facts'), (1, 'A', 'facts'))
    q = lambda x, j, v: {c: np.array([float(y) for y in x], float) for c, x in (('free', [bool(p[j]['versions'][own(p[j], v)]['free']) for p in P]), ('matter', [p[j]['versions'][own(p[j], v)]['matter'] for p in P]))}; V = dict(O=q(0, 0, 'O'), A=q(0, 0, 'A'), R=q(0, 1, last)); e = lambda x: dict(est=float(x.mean()), ci=C.ci((W @ x) / W.sum(1))); less = lambda a, b: dict(est=float(1 - b.sum() / a.sum()), ci=C.ci(1 - (W @ b) / (W @ a)))
    o = dict(pieces=len(P), last=last, level={v: {c: e(x) for c, x in y.items()} for v, y in V.items()}, diff={f'{a}-{b}': {c: e(V[a][c] - V[b][c]) for c in V[a]} | dict(gone=less(V[b]['matter'], V[a]['matter'])) for a, b in (('A', 'O'), ('R', 'O'), ('R', 'A'))}, gone=gone)
    return o, dict(expected=dict(another_look=.10, reviewers=.10), another_look=first, reviewers=more, holds=bool(first['est'] >= .10 and first['ci'][0] > 0), reviewers_see_more=bool(more['est'] >= .10 and more['ci'][0] > 0)), dict(expected=dict(points=.08, gone=.25), free=(x := o['diff']['R-A'])['free'], gone=x['gone'], holds=bool(x['free']['est'] >= .08 and x['free']['ci'][0] > 0 and x['gone']['est'] >= .25 and x['gone']['ci'][0] > 0))


def rounds(k):
    """the second round beside the first, on the pieces whose version in between was graded by lot. Those graded only because the second round changed nothing are not in it"""
    coin = lambda *a: int(hashlib.sha1(':'.join(map(str, a)).encode()).hexdigest(), 16); skip = set() if A.rehearse else set(map(str, js(L / 'demanding/order.json')[:100])); P = []
    for f in sorted((D / 'demanding/r').glob('*.json')):
        if f.stem in skip or (A.rehearse and f.stem not in set(map(str, js(L / 'demanding/order.json')[:100]))): continue
        if ('demanding', int(f.stem)) in LOST: continue
        r = js(f); m = 1 if A.rehearse else (r['made'].get('settings') or {}).get('middle') or 0
        if m and coin('middle', r['level'], r['id']) % m == 0 and 'F2' in r['versions'] and 'matter' in r['versions'][own(r, 'F1')]: P.append(r)
    if len(P) < 20: return None
    W = C.cluster_draws([S.TASK[int(r['id'])]['occ'] for r in P], k=k).astype(float); q = {v: {c: np.array([float(r['versions'][own(r, v)][c]) for r in P]) for c in ('free', 'matter', 'left')} for v in ('O', 'F1', 'F2')}; e = lambda x: dict(est=float(x.mean()), ci=C.ci((W @ x) / W.sum(1))); a, b = q['F1']['matter'], q['F2']['matter']
    o = dict(pieces=len(P), level={v: {c: e(x) for c, x in y.items()} for v, y in q.items()}, diff={c: e(q['F2'][c] - q['F1'][c]) for c in q['O']}, gone=dict(est=float(1 - b.sum() / a.sum()), ci=C.ci(1 - (W @ b) / (W @ a)))); return o, dict(expected=dict(points=.05, gone=.10), free=o['diff']['free'], gone=o['gone'], holds=bool(o['diff']['free']['est'] >= .05 and o['diff']['free']['ci'][0] > 0 and o['gone']['est'] >= .10 and o['gone']['ci'][0] > 0))


def control(g, k):
    if 'free_2' not in g or (q := g.free_2.notna().to_numpy()).sum() < 20: return None
    W = C.cluster_draws(g.occ, k=k).astype(float); V = W[:, q]; o = dict(pieces=int(q.sum()), own={}, fresh={}, diff={}, adjusted={})
    for c in ('free', 'clean', 'said', 'matter', 'left', 'better'):
        a, b, r = (g[f'{c}_{v}'].to_numpy(float) for v in 'O2R'); e = lambda x: dict(est=float(x[q].mean()), ci=C.ci((V @ x[q]) / np.maximum(V.sum(1), 1))); o['own'][c], o['fresh'][c], o['diff'][c] = e(a), e(b), e(b - a); o['adjusted'][c] = dict(est=float((r - a).mean() - (b - a)[q].mean()), ci=C.ci((W @ (r - a)) / W.sum(1) - (V @ (b - a)[q]) / np.maximum(V.sum(1), 1)))
    out_ = lambda c: c[0] > 0 or c[1] < 0; o['changed'] = bool(out_(o['diff']['free']['ci']) or out_(o['diff']['matter']['ci'])); o['same_free'] = float((g.free_O[q] == g.free_2[q]).mean()); return o


def two(g, k):
    """both attempts at the same everyday task, each with its reviewers: do they come out more alike afterwards?"""
    q = g[['id', 'occ', 'free_O', 'free_R', 'matter_O', 'matter_R']].merge(stage('second', 'F1')[['id', 'free_O', 'free_R', 'matter_O', 'matter_R']], on='id', suffixes=('_1', '_2'))
    if len(q) < 20: return None
    W = C.cluster_draws(q.occ, k=k).astype(float); o = dict(tasks=len(q), same={}, alike={}); B = {}
    for v in 'OR':
        s = (q[f'free_{v}_1'] == q[f'free_{v}_2']).to_numpy(float); a, b = (np.log1p(q[f'matter_{v}_{j}'].to_numpy(float)) for j in (1, 2)); B[v, 's'] = (s.mean(), (W @ s) / W.sum(1))
        def r(w): w = w / w.sum(); m, n = w @ a, w @ b; return (w @ ((a - m) * (b - n))) / np.sqrt((w @ (a - m) ** 2) * (w @ (b - n) ** 2))
        B[v, 'r'] = (r(np.ones(len(a))), np.array([r(w) for w in W]))
    for n, c in (('same', 's'), ('alike', 'r')): o[n] = {v: dict(est=float(B[v, c][0]), ci=C.ci(B[v, c][1])) for v in 'OR'} | dict(diff=dict(est=float(B['R', c][0] - B['O', c][0]), ci=C.ci(B['R', c][1] - B['O', c][1])))
    return o


HALF = dict(yes=1., partly=.5, no=0.)
G = {lv: pieces(lv) for lv in ('everyday', 'demanding') if (D / lv / 'r').exists()}; G = {k: g for k, g in G.items() if len(g)}; R = dict(rehearsal=A.rehearse, last=LAST, level={}, all={}, cuts={}, tests={}); pd.concat(G.values()).to_csv(X / 'factory_pieces.csv', index=False); out = lambda c, at=0.: bool(c[0] > at or c[1] < at); T = R['tests']
for j, (lv, g) in enumerate(G.items()):
    n = g[~g.trial]; R['all'][lv] = compare(g, 401 + j); o = R['level'][lv] = compare(n, 411 + j); big = dict(everyday=(.08, .25), demanding=(.10, 1 / 3))[lv]
    R['cuts'][lv] = dict(kind={k: compare(q, 420) for k, q in n.groupby('kind') if len(q) >= 20}, hours={str(k): compare(q, 421) for k, q in n.groupby(pd.cut(n.hours, [0, 4, 8, 16, 24, 40, 1e9], labels=['up to 4', '4 to 8', '8 to 16', '16 to 24', '24 to 40', 'over 40']), observed=True) if len(q) >= 20}, family={k: compare(q, 422) for k, q in n.groupby('fam') if len(q) >= 20})
    T[f'1 gain, {lv}'] = dict(expected=dict(points=big[0], gone=big[1]), free=o['diff']['free'], gone=o['gone'], matter=o['diff']['matter'], holds=bool(o['diff']['free']['est'] >= big[0] and o['gone']['est'] >= big[1] and o['diff']['free']['ci'][0] > 0 and o['diff']['matter']['ci'][1] < 0))
    if (z := kinds(n, 430 + j)): T[f'2 kinds, {lv}'] = z | dict(expected='below 1' if lv == 'everyday' else 'nothing', holds=bool(z['ratio']['ci'][1] < 1) if lv == 'everyday' else None, verdict='they help most where the AI was best' if z['ratio']['ci'][1] < 1 else 'they level the jags' if z['ratio']['ci'][0] > 1 else 'they help all these kinds about alike')
    if not A.no_archives and (z := harder(n, lv, 440 + j)): T[f'3 harder, {lv}'] = z | dict(expected=dict(everyday=-.04, demanding=-.08)[lv], holds=bool(z['diff']['est'] <= dict(everyday=-.04, demanding=-.08)[lv] and z['diff']['ci'][1] < 0))
    z = longer(n, 450 + 2 * j); T[f'4 longer, {lv}'] = z | (dict(expected=dict(times=1.5, power=[-.2, .2]), holds=bool(z['times']['est'] >= 1.5 and z['times']['ci'][0] > 1), power_stays=bool(abs(z['power']['est']) <= .2)) if lv == 'everyday' else dict(expected='nothing'))
    z = sound(n, lv, 460 + 2 * j); T[f'6 sound, {lv}'] = z | dict(expected='not lower', spoils=bool(z['diff']['ci'][1] < 0) if z.get('diff') else None, holds=bool(z['diff']['ci'][1] >= 0) if z.get('diff') else None)
if (z := danger(pd.concat(G.values()).query('not trial'))): T['5 danger'] = z | dict(expected=2 / 3, holds=bool(z['ratio']['est'] <= 2 / 3 and z['ratio']['ci'][1] < 1))
R['trace'] = {}
for j, (lv, g) in enumerate(G.items()): q = g[~g.trial]; R['trace'][lv] = trace([js(D / lv / 'r' / f'{i}.json') for i in q.id], LAST[lv], q.occ, 470 + j)
R['control'] = {lv: z for j, (lv, g) in enumerate(G.items()) if (z := control(g[~g.trial], 480 + j))}
if (D / 'gdpval/r').exists():
    J = {x['id']: x['occ'] for x in js(D / 'gdpval/tasks.json')}; R['people'] = {v: compare(q, 490) for v in ('F1', 'F2') if len(q := stage('gdpval', v, J))}
    if (z := R['people'].get('F2')): T['7 people'] = dict(expected=.08, free=z['diff']['free'], gone=z['gone'], holds=bool(z['diff']['free']['est'] >= .08 and z['diff']['free']['ci'][0] > 0))
if (A.rehearse or (D / 'look/r').exists()) and 'demanding' in G and (z := look(500)): R['look'], T['8 blind'], T['9 needed'] = z
if 'demanding' in G and LAST['demanding'] != 'F1' and (z := rounds(520)): R['rounds'], T['10 second round'] = z
if (D / 'second/r').exists() and 'everyday' in G: R['two'] = two(G['everyday'], 510)
(X / 'factory.json').write_text(json.dumps(R, indent=1))
for k, v in T.items(): print(k, json.dumps({a: b for a, b in v.items()}, default=float)[:900])
for k in ('trace', 'control', 'look', 'rounds', 'two', 'people'): print(k, json.dumps(R.get(k), default=float)[:1500]) if R.get(k) else None
for k, v in R['level'].items(): print(k, v['pieces'], {c: (round(v['O'][c]['est'], 3), round(v['R'][c]['est'], 3)) for c in v['O']})
