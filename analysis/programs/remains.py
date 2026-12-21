"""Which mistakes does another look get rid of, and which do reviewers? By the kind that our checker gave to each confirmed mistake. From the records of the repair test; exploratory: first looked at on 2026-12-12 at 16:45 UTC, after the count of the test.
usage: remains.py <results folder> [--loop DIR]      -> remains.json
By level (and both together) and version: the mistakes that matter by kind, and the part of them that is gone compared with the first try, for faulty reasoning or bad advice ('reason') and for wrong facts and figures and things left out ('facts'), and the difference between the two. Also for what does not work ('works'). All versions were graded afresh, so a mistake that is gone was either put right or not found again, and a new one counts against the version.
followed: the same question asked of single mistakes. Of those that the first grading had confirmed and that are in the first try, by the word of the agent that laid both versions side by side, the part that is gone from the version (added at 16:46 UTC, to see whether the first answer holds when it is put in another way).
A version in which nothing was changed counts as the one before it, as in repair.py. Intervals from drawing whole pieces again (5,000 times), each level for itself"""
import argparse, collections, json, pathlib, numpy as np, core as C
js = lambda f: json.loads(f.read_text()) if f.exists() else None
GROUPS = dict(reason=('reasoning or advice',), facts=('fact or figure', 'missing'), works=('does not work',))


def own(r, v):
    while r['versions'][v].get('same', v) != v: v = r['versions'][v]['same']
    return v


def pieces(lv, L, root, VS): return [r for i in js(L / lv / 'order.json')[:100] if (r := js(root / lv / 'r' / f'{i}.json')) and all(v in r['versions'] for v in VS)]
def counts(P, v): return [collections.Counter(m[1] for m in r['versions'][own(r, v)]['mistakes'] if m[2]) for r in P]


def follow(r, v):
    """{group: [mistakes of the first grading that are in the first try, how many of them are gone from the version]}"""
    w = own(r, v); first = [m for m in r['first']['mistakes'] if m[2]]; z = {g: [0, 0] for g in GROUPS}; group = lambda k: next((g for g, K in GROUPS.items() if k in K), None)
    if w == 'O':
        for m in first: g = group(m[1]); z.get(g, [0, 0])[0] += 1
        return z
    c = r['cmp'][f'trace_{w}']; o, n = ('A', 'B') if c['A'] == 'O' else ('B', 'A'); kind = {m[0]: m[1] for m in first}; src = 'O' if r['first']['mistakes'] == r['versions']['O']['mistakes'] and all(x['of'] != 'first' for x in c['reports']) else 'first'      # a first try that was graded once has its mistakes in the list once, under O (the run over all assignments)
    for m in c['mistakes']:
        for x in (c['reports'][k - 1] for k in m['reports']):
            if x['of'] == src and x['matters'] and m[o] != 'no': g = group(kind[x['what']]); z.get(g, [0, 0])[0] += 1; z.get(g, [0, 0])[1] += m[n] == 'no'
    return z


def table(parts, VS):
    """parts: [(pieces of one level, seed)]"""
    W = [np.stack([np.bincount(ix, minlength=len(P)) for ix in C.rng(k).integers(0, len(P), (C.NB, len(P)))]).astype(float) for P, k in parts]; N = {v: [counts(P, v) for P, _ in parts] for v in VS}; o = dict(pieces=sum(len(P) for P, _ in parts), by_kind={v: dict(sum((c for q in N[v] for c in q), collections.Counter())) for v in VS}, gone={}); s = {}
    for v in VS:
        for g, K in GROUPS.items(): x = [np.array([sum(c[k] for k in K) for c in q], float) for q in N[v]]; s[v, g] = (sum(y.sum() for y in x), sum(w @ y for w, y in zip(W, x)))
    for v in VS[1:]:
        e = {g: (1 - s[v, g][0] / s['O', g][0], 1 - s[v, g][1] / np.maximum(s['O', g][1], 1)) for g in GROUPS}; o['gone'][v] = {g: dict(est=float(a), ci=C.ci(b)) for g, (a, b) in e.items()} | dict(diff=dict(est=float(e['facts'][0] - e['reason'][0]), ci=C.ci(e['facts'][1] - e['reason'][1]), p=C.pboot(e['facts'][1] - e['reason'][1])))
    o['followed'] = {}
    for v in VS[1:]:
        F = [[follow(r, v) for r in P] for P, _ in parts]; e = {}
        for g in GROUPS: n, k = ([np.array([z[g][j] for z in q], float) for q in F] for j in (0, 1)); e[g] = (sum(x.sum() for x in n), sum(x.sum() for x in k), sum(w @ x for w, x in zip(W, k)) / np.maximum(sum(w @ x for w, x in zip(W, n)), 1))
        d = e['facts'][2] - e['reason'][2]; o['followed'][v] = {g: dict(n=int(n), gone=int(k), est=float(k / n), ci=C.ci(b)) for g, (n, k, b) in e.items()} | dict(diff=dict(est=float(e['facts'][1] / e['facts'][0] - e['reason'][1] / e['reason'][0]), ci=C.ci(d), p=C.pboot(d)))
    o['first'] = {g: int(s['O', g][0]) for g in GROUPS} | dict(all=int(sum(o['by_kind']['O'].values()))); return o


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('data'); ap.add_argument('--loop', default='/mnt/shared/loop'); A = ap.parse_args(); X, L = pathlib.Path(A.data), pathlib.Path(A.loop); VS = ['O', 'A', 'T', 'F1', 'F2']
    E, Q = pieces('everyday', L, L, VS), pieces('demanding', L, L, VS); R = dict(everyday=table([(E, 311)], VS), demanding=table([(Q, 312)], VS), both=table([(E, 311), (Q, 312)], VS))
    if (L / 'third/demanding/r').exists() and len(T := pieces('demanding', L, L / 'third', VS + ['F3'])) >= 90: R['third'] = table([(T, 312)], VS + ['F3'])
    (X / 'remains.json').write_text(json.dumps(R, indent=1)); show = lambda q: {v: {g: f"{x['est']:.2f} ({x['ci'][0]:.2f} to {x['ci'][1]:.2f})" + (f" of {x['n']}" if 'n' in x else '') for g, x in d.items()} for v, d in q.items()}
    for k, o in R.items(): print(k, o['pieces'], o['first']); print('  followed', show(o['followed'])); print('  gone', show(o['gone']))


if __name__ == '__main__': main()
