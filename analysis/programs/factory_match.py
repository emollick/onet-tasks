"""How many mistakes are there that both inspectors missed, in first tries and after the reviewers? Planned on 2026-12-14 at 09:39 UTC, after test 3 and the count of all mistakes, large and small, had been read (additions.md), and before any of these answers.
usage: factory_match.py ask|count <results folder> --factory DIR [--n 400] [--lot] [--conc 8] [--last demanding=F3]
--lot    (since 09:55 UTC the same day, when the first 400 had been counted) besides those n, every demanding piece that was graded after the first round as well, by lot (about 1,080, of which 81 were among the 400): too few to say anything about the second round. For everyday work, where no piece has a grade in between, the next 1,100 in the same order, so that there are 1,500 (decided at 16:22 UTC the same day, before any of the everyday results had been counted here: a piece of everyday work has a third as many mistakes)
--people (since 16:43 UTC the same day, when that stage had been released and its totals were known, and before any of its reports had been matched) the AI's work on GDPval's requests instead of the two levels: all 93 pieces with all three versions. count then adds them to factory_match.json
ask      for the first n pieces of each level that is there, in the order of a hash and without those of the repair test and the lost messages: an agent says for every upheld report of the two inspectors which confirmed mistake it is about, in the words of evidence.py (match), for the first try, the version after the first round where it was graded by lot, and the last one. Answers: data/evidence/factory_match.jsonl
count    -> factory_match.json. By level, for all confirmed mistakes and for those that matter: listed (per piece, those that at least one inspector had reported), share (of those that one had found, the other found too), total (first times second over both: so many there must be at least, because this would be right if all were equally easy to find and is too low if they are not), missed (total less listed), and by how much the list and the total are shorter after the reviews. Intervals from drawing whole occupations again"""
import argparse, asyncio, collections, concurrent.futures as cf, hashlib, io, json, pathlib, random, subprocess, sys, tarfile, numpy as np
ap = argparse.ArgumentParser(); ap.add_argument('what', choices=['ask', 'count']); ap.add_argument('data'); ap.add_argument('--factory', required=True); ap.add_argument('--n', type=int, default=400); ap.add_argument('--conc', type=int, default=8); ap.add_argument('--last', action='append', default=[]); ap.add_argument('--lot', action='store_true'); ap.add_argument('--people', action='store_true'); A = ap.parse_args(); sys.argv = sys.argv[:1]
import pandas as pd, evidence as E, core as C
X, D = pathlib.Path(A.data), pathlib.Path(A.factory); LAST = dict(everyday='F1', demanding='F2') | dict(x.split('=') for x in A.last); NAME = 'factory_match.jsonl'; js = lambda f: json.loads(f.read_text()); P = pd.read_csv(X / 'factory_pieces.csv'); sha = lambda *a: hashlib.sha1(':'.join(map(str, a)).encode()).hexdigest()
if A.people: P = pd.DataFrame([dict(level='gdpval', trial=False, id=x['id'], occ=x['occ']) for x in js(D / 'gdpval/tasks.json')]); LAST = dict(gdpval='F2')


def own(r, v):
    while r['versions'][v].get('same', v) != v: v = r['versions'][v]['same']
    return v
def drawn(lv, more=False):
    q = sorted(P[(P.level == lv) & ~P.trial].id.astype(int), key=lambda i: sha('match', lv, i)); return q[:1500] if more and LAST[lv] == 'F1' else q[:A.n] + [i for i in q[A.n:] if more and LAST[lv] == 'F2' and lot(r := js(D / lv / 'r' / f'{i}.json'), (r['made'].get('settings') or {}).get('middle'))]
def lot(r, m): return bool(m) and int(sha('middle', r['level'], r['id']), 16) % m == 0      # the coin of the run's own program
def versions(r, last): return {'O': 'O'} | ({'F1': own(r, 'F1')} if last == 'F2' and lot(r, (r['made'].get('settings') or {}).get('middle')) else {}) | {'R': own(r, last)}
def reports(lv, i, vs):
    z = subprocess.run(['zstd', '-dc', str(D / lv / 't' / f'{i}.tar.zst')], capture_output=True); assert z.returncode == 0, i; o = collections.defaultdict(dict)
    with tarfile.open(fileobj=io.BytesIO(z.stdout)) as t:
        for m in t:
            q = m.name.split('/')
            if len(q) == 4 and q[1] in vs and q[2] == 'g3' and q[3] in ('i1.json', 'i2.json', 'c.json'): o[q[1]][q[3][:-5]] = json.load(t.extractfile(m))
    return o


async def ask():
    from runagent import Gate
    g = Gate(A.conc); have = {tuple(r['of']) for r in E.lines(NAME)}; W, bad = [], []
    for lv in LAST:
        ids = drawn(lv, A.lot)
        def one_(i): r = js(D / lv / 'r' / f'{i}.json'); vs = set(versions(r, LAST[lv]).values()); return i, vs, reports(lv, i, vs)
        with cf.ThreadPoolExecutor(6) as e: Z = list(e.map(one_, ids))
        for i, vs, o in Z:
            for v in vs: W.append(((lv, i, v), [o[v][k] for k in ('i1', 'i2', 'c')])) if len(o.get(v, {})) == 3 else bad.append((lv, i, v))
    W = [w for w in W if w[0] not in have]; random.Random('factory match').shuffle(W); print(len(W), 'versions to match, without all three files:', bad, flush=True); done = [0]
    async def one(of, f):      # as in evidence.py, match
        a, b, c = f; R = [dict(who=1 + (k >= len(a['mistakes'])), k=k + 1, **{x: r.get(x, '') for x in ('where', 'what', 'evidence')}) for k, r in enumerate(a['mistakes'] + b['mistakes'])]; real = {x['n']: x['real'] for x in c['rulings']}; U = [r for r in R if real.get(r['k'])]; M = c['mistakes']; random.Random(str(of)).shuffle(U)
        if not U or not M: ans = [0] * len(U)
        else:
            q = await E.coded(E.MATCH.format(n=len(U), mistakes='\n'.join(f"{i + 1}. {m['what']}" for i, m in enumerate(M)), reports='\n'.join(f"{i + 1}. {r['what']} (Where: {r['where']})" for i, r in enumerate(U))), len(U), dict(about={'type': 'integer', 'minimum': 0, 'maximum': len(M)}), f"match:{':'.join(map(str, of))}", g)
            if not q: return
            ans = [x['about'] for x in q]
        E.add(NAME, [dict(of=list(of), mistakes=len(M), reports=[[r['k'], r['who'], z] for r, z in zip(U, ans)])]); done[0] += 1
        if done[0] % 50 == 0: print(done[0], 'of', len(W), flush=True)
    await asyncio.gather(*(one(*w) for w in W))


def count():
    G = {tuple(r['of']): r for r in E.lines(NAME)}; R = {}; occ = P.drop_duplicates('id').set_index('id').occ
    for j, (lv, last) in enumerate(LAST.items()):
        ids = drawn(lv, True) if (P.level == lv).any() else []; T = {}; first = set(drawn(lv))
        for i in ids:
            r = js(D / lv / 'r' / f'{i}.json'); vs = versions(r, last); z = {}
            for n, v in vs.items():
                q = G.get((lv, i, v))
                if not q: break
                big = [bool(m[2]) for m in r['versions'][v]['mistakes']]; assert len(big) == q['mistakes'], (lv, i, v); by = collections.defaultdict(set); [by[m].add(w) for _, w, m in q['reports'] if m]
                for c, keep in (('all', lambda m: True), ('matter', lambda m: big[m - 1])): s = [w for m, w in by.items() if keep(m)]; a, b, k = sum(1 in w for w in s), sum(2 in w for w in s), sum(len(w) == 2 for w in s); z[n, c] = [a, b, k, len(s), sum(keep(m + 1) for m in range(len(big)))]
            else: T[i] = z
        for name, V in (('last', ('O', 'R')), ('lot', ('O', 'F1', 'R')), ('every', ('O', 'R'))):      # last: the n that were drawn first. lot: those with a grade after the first round. every: both together, where the answers for all of the lot are there
            use = [i for i in T if all((v, 'all') in T[i] for v in V) and (name != 'last' or i in first)]
            if len(use) < 20 or name == 'every' and len(T) < len(ids): continue
            W = C.cluster_draws(occ.loc[use].to_numpy(), k=700 + j).astype(float); w1 = np.ones(len(use)); o = R.setdefault(lv, {})[name] = dict(pieces=len(use), not_asked=len([i for i in ids if i not in T and (name != 'last' or i in first)]))
            for c in ('all', 'matter'):
                B = {}; y = o[c] = dict(by={})
                for v in V:
                    a, b, m, l, whole = np.array([T[i][v, c] for i in use], float).T; f = dict(share=lambda w: 2 * (w @ m) / (w @ (a + b)), total=lambda w: (w @ a) * (w @ b) / (w @ m) / w.sum(-1), listed=lambda w: (w @ l) / w.sum(-1), confirmed=lambda w: (w @ whole) / w.sum(-1)); B[v] = {n: (float(h(w1)), h(W)) for n, h in f.items()}; B[v]['missed'] = tuple(p - q for p, q in zip(B[v]['total'], B[v]['listed'])); y['by'][v] = {n: dict(est=x[0], ci=C.ci(x[1])) for n, x in B[v].items()}
                for u, v in [(V[0], V[-1])] + ([(V[1], V[2])] if len(V) == 3 else []): g = {n: (1 - B[v][n][0] / B[u][n][0], 1 - B[v][n][1] / B[u][n][1]) for n in ('listed', 'total')}; y[f'{v}-{u}'] = dict(share=dict(est=B[v]['share'][0] - B[u]['share'][0], ci=C.ci(B[v]['share'][1] - B[u]['share'][1])), gone_listed=dict(est=g['listed'][0], ci=C.ci(g['listed'][1])), gone_total=dict(est=g['total'][0], ci=C.ci(g['total'][1])), real=dict(est=g['total'][0] / g['listed'][0], ci=C.ci(g['total'][1] / g['listed'][1])))
    if A.people: R = js(X / 'factory_match.json') | R
    (X / 'factory_match.json').write_text(json.dumps(R, indent=1)); print(json.dumps(R, indent=1)[:6000])


if __name__ == '__main__': asyncio.run(ask()) if A.what == 'ask' else count()
