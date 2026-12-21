"""Another look by the AI alone beside ONE round with reviewers. Written on 2026-12-14 at 18:20 UTC, after tests 8 and 9 (factory.py) had been read, so it is exploratory.
usage: factory_look.py <results folder> --factory DIR      -> factory_look.json
Tests 8 and 9 set one more look against two rounds with reviewers. Here both sides get one turn. The version after the first round was graded for one demanding piece in five, by lot, so the comparison is possible for those of the stage "look" that are also in that fifth (lot), and for the 100 demanding pieces of the repair test (test), which had been drawn at random from all in the same way; both = the two together.
Pieces whose first round was graded only because the second one changed nothing are left out. The reviewers had let those pass, so they are the better ones, and they would favor the reviewers.
level      O first try, A another look, F1 one round, F2 two: pass, mistakes that matter, minutes left
diff       F1-A, A-O, F1-O, with the share of the mistakes that is gone
time       the AI's minutes for the first try, for another look at it, and for each round (reviewers side by side, then the revision), over all pieces of the stage
alone      over all pieces of the stage: unchanged by another look, and mistakes put right for each new one"""
import argparse, hashlib, json, pathlib, numpy as np, core as C, sample as S
ap = argparse.ArgumentParser(); ap.add_argument('results'); ap.add_argument('--factory', required=True); ap.add_argument('--loop', default='/mnt/shared/loop'); A = ap.parse_args(); X, D, L = pathlib.Path(A.results), pathlib.Path(A.factory), pathlib.Path(A.loop)
js = lambda f: json.loads(f.read_text()) if f.exists() else None; coin = lambda *a: int(hashlib.sha1(':'.join(map(str, a)).encode()).hexdigest(), 16); HALF = dict(yes=1., partly=.5, no=0.)
LOST = {(a, int(b)) for a, b, *_ in (l.split(',') for l in (X / 'lost.csv').read_text().splitlines()[1:])}; V = ('O', 'A', 'F1', 'F2')


def own(r, v):
    while r['versions'][v].get('same', v) != v: v = r['versions'][v]['same']
    return v


def pairs():
    """(record with the first try and the look, record with the reviewers)"""
    for f in sorted((D / 'look/r').glob('*.json')):
        b = js(D / 'demanding/r' / f.name)
        if b and 'F2' in b['versions'] and not {('hard', int(f.stem)), ('demanding', int(f.stem))} & LOST: yield js(f), b
def lot(b): m = (b['made'].get('settings') or {}).get('middle') or 0; return bool(m) and coin('middle', b['level'], b['id']) % m == 0 and 'matter' in b['versions'][own(b, 'F1')]


def compare(P, k):
    W = C.cluster_draws([S.TASK[int(a['id'])]['occ'] for a, _ in P], k=k).astype(float); e = lambda x: dict(est=float(x.mean()), ci=C.ci((W @ x) / W.sum(1))); q = {v: {c: np.array([float(r['versions'][own(r, v)][c]) for r in ((a if v in 'OA' else b) for a, b in P)]) for c in ('free', 'matter', 'left')} for v in V}
    return dict(pieces=len(P), level={v: {c: e(x) for c, x in y.items()} for v, y in q.items()}, diff={f'{v}-{w}': {c: e(q[v][c] - q[w][c]) for c in q[v]} | dict(gone=dict(est=float(1 - q[v]['matter'].sum() / q[w]['matter'].sum()), ci=C.ci(1 - (W @ q[v]['matter']) / (W @ q[w]['matter'])))) for v, w in (('F1', 'A'), ('A', 'O'), ('F1', 'O'), ('F2', 'F1'), ('F2', 'A'))})


P = list(pairs()); Q = [(a, b) for a, b in P if lot(b)]; T = [(r, r) for i in js(L / 'demanding/order.json')[:100] if (r := js(L / f'demanding/r/{i}.json')) and {'A', 'F1', 'F2'} <= set(r['versions'])]
R = dict(lot=compare(Q, 900), test=compare(T, 901), both=compare(Q + T, 902)); sec = lambda x: ((x.get('run') or {}).get('secs') or np.nan) / 60; rev = lambda x: max([y.get('secs') or 0 for y in (x.get('reviews') or {}).values()], default=0) / 60
R['time'] = {k: float(np.nanmean(v)) for k, v in dict(first=[sec(a['versions']['O']) for a, _ in P], look=[sec(a['versions']['A']) for a, _ in P], round_1=[rev(b['versions']['O']) + (sec(b['versions']['F1']) if own(b, 'F1') == 'F1' else 0) for _, b in P], round_2=[(rev(b['versions'][own(b, 'F1')]) if own(b, 'F1') == 'F1' else 0) + (sec(b['versions']['F2']) if own(b, 'F2') == 'F2' else 0) for _, b in P]).items()}
g = n = 0.
for a, _ in P:      # mistakes that matter by a grader who saw one version alone, by the word of the agent that laid both side by side, as in factory.py's trace
    c = a['cmp'].get('trace_A')
    if own(a, 'A') == 'O' or not c: continue
    o, w = ('A', 'B') if c['A'] == 'O' else ('B', 'A')
    for m in c['mistakes']:
        if any(c['reports'][j - 1]['matters'] for j in m['reports']): d = HALF[m[o]] - HALF[m[w]]; g += max(d, 0); n += max(-d, 0)
R['alone'] = dict(pieces=len(P), unchanged=sum(own(a, 'A') == 'O' for a, _ in P), right=g, new=n, for_each_new=g / n if n else None)
(X / 'factory_look.json').write_text(json.dumps(R, indent=1)); r3 = lambda x: {k: r3(v) for k, v in x.items()} if isinstance(x, dict) else [round(v, 3) for v in x] if isinstance(x, list) else round(x, 3) if isinstance(x, float) else x; print(json.dumps(r3(R), indent=None))
