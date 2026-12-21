"""How much of the reviewers' gain is real? The second reckoning, planned on 2026-12-14 at 10:03 UTC (additions.md), after the first one (factory_match.py) had been read and before this one was computed.
usage: factory_fate.py <results folder> --factory DIR      -> factory_fate.json
For the pieces whose reports have been matched (factory_match.py): the agent that laid the last version beside the first try says of every confirmed mistake which of the two has it ("partly" counts as half). So there are three groups of mistakes, and each is reckoned by itself, as first search times second search over what both found:
gone      put right: in the first try and not in the last version. The two searches are the two inspectors of the first try
new       in the last version and not in the first try. The two inspectors of the last version
kept      in both. The two searches are the list of the first try and the list of the last version (each made by two inspectors and the checker)
same      mistakes of pieces that came back unchanged, with the inspectors of the first try
before = gone + kept + same, after = new + kept + same. matter: those that matter by the word of the agent with both versions (for unchanged pieces by the checker's). all: large and small. A mistake that the checker had added itself counts as found by neither inspector, one that only the comparing agent saw is left out. Intervals from drawing whole occupations again
four      the same, with the kept ones reckoned from all four inspectors (Chao's lower bound for four searches)
Added at 10:10 UTC, after the first numbers of the above had been read, and after a look at the counts that it draws on:
followed  a third way that needs no reckoning, for the 50 pieces that went on to round ten (--more). Two agents for each had looked in every version for every mistake that matters that had been confirmed in any. before, after: how many the first try and the version after the test's planned rounds have by the mean of both. graders: mistakes that our graders had found in any of the eleven versions. both: also those that the reviewers had pointed out and our checker upheld. The ones that stay had many more searches than the ones that were put right at once, so the fall comes out too small
agree     how often those two agents put the same mistake into the same of the groups above (or say that neither version has it)"""
import argparse, collections, json, pathlib, sys, numpy as np
ap = argparse.ArgumentParser(); ap.add_argument('data'); ap.add_argument('--factory', required=True); ap.add_argument('--last', action='append', default=[]); ap.add_argument('--more', default='/mnt/shared/loop/more'); ap.add_argument('--people', action='store_true'); A = ap.parse_args(); sys.argv = ['factory_match.py', 'count', A.data, '--factory', A.factory, *(y for x in A.last for y in ('--last', x)), *(['--people'] if A.people else [])]      # --people: GDPval's requests, added to factory_fate.json
import factory_match as F, evidence as E, core as C
X, D, P = F.X, F.D, F.P; HALF = dict(yes=1., partly=.5, no=0.); GR = ('gone', 'new', 'same')


def finders(q):
    """{number of a confirmed mistake, from 1: the inspectors who had reported it}"""
    by = collections.defaultdict(set); [by[m].add(w) for _, w, m in q['reports'] if m]; return by


def piece(lv, i, G, last):
    r = json.loads((D / lv / 'r' / f'{i}.json').read_text()); w = F.own(r, last); g = {v: G.get((lv, i, v)) for v in {'O', w}}
    if not all(g.values()): return None
    by = {v: finders(q) for v, q in g.items()}; o = {c: {k: np.zeros(4) for k in (*GR, 'kept')} | dict(freq=np.zeros(5), odd=np.zeros(2)) for c in ('all', 'matter')}      # groups: first, second, both, on the list. freq: kept mistakes by how many of the four inspectors had them
    if w == 'O':
        for m, x in enumerate(r['versions']['O']['mistakes']):
            a, b = (float(k in by['O'][m + 1]) for k in (1, 2))
            for c in ('all', *(['matter'] if x[2] else [])): o[c]['same'] += [a, b, a * b, 1]
        return o
    c_ = r['cmp'].get(f'trace_{w}')
    if not c_: return None
    old, new = ('A', 'B') if c_['A'] == 'O' else ('B', 'A')
    for m in c_['mistakes']:
        src = [c_['reports'][j - 1] for j in m['reports'] if c_['reports'][j - 1]['of'] != 'first']
        if not src: continue
        a, b = HALF[m[old]], HALF[m[new]]; so, sn = ([x['k'] + 1 for x in src if x['of'] == s] for s in ('O', 'new')); fo, fn = (set().union(*(by[v][k] for k in ks)) if ks else set() for v, ks in (('O', so), (w, sn)))
        for c in ('all', *(['matter'] if m['matters'] else [])):
            z = o[c]; h = max(0., a - b); z['gone'] += h * np.array([1 in fo, 2 in fo, {1, 2} <= fo, bool(so)], float); h = max(0., b - a); z['new'] += h * np.array([1 in fn, 2 in fn, {1, 2} <= fn, bool(sn)], float); h = min(a, b); z['kept'] += h * np.array([bool(so), bool(sn), bool(so and sn), 1], float); z['freq'][len(fo) + len(fn)] += h; z['odd'] += [float(not (a or b)), float((h == 0 and a > b and not so) or (h == 0 and b > a and not sn))]
    return o


def followed(lv, last, M):
    js = lambda f: json.loads(f.read_text()); ids = [i for i in js(M / lv / 'order.json') if all((M / lv / 'h' / f'{i}.{k}.json').exists() for k in (1, 2))]; Z = {g: [] for g in ('graders', 'both')}; pairs = collections.Counter(); side = [collections.Counter(), collections.Counter()]; name = lambda a, b: 'neither' if not (a or b) else 'kept' if a and b else 'gone' if a else 'new'
    for i in ids:
        r = js(M / lv / 'r' / f'{i}.json'); o, w = F.own(r, 'O'), F.own(r, last); z = {g: np.zeros(3) for g in Z}; q = []
        for k in (1, 2):
            h = js(M / lv / 'h' / f'{i}.{k}.json'); back = {v: x for x, v in h['letters'].items()}; s = {}
            for m in h['mistakes']:
                a, b = (HALF[m['found_in'][back[v]]] for v in (o, w)); src = [h['reports'][j - 1] for j in m['reports']]; s |= {(x['of'] if 'of' in x else x.get('v'), x.get('k'), x['what']): name(a, b) for x in src}
                if m['matters']: [z[g].__iadd__(np.array([max(0, a - b), max(0, b - a), min(a, b)]) / 2) for g in Z if g == 'both' or any(x.get('grading') != 'reviewers' for x in src)]
            q.append(s)
        [Z[g].append(z[g]) for g in Z]
        for x in set(q[0]) & set(q[1]): a, b = q[0][x], q[1][x]; pairs[a == b] += 1; side[0][a] += 1; side[1][b] += 1
    n = len(ids); W = C.cluster_draws(np.arange(n), k=740 + (lv == 'everyday')).astype(float); N = sum(pairs.values()); by_chance = sum(side[0][x] * side[1][x] for x in side[0]) / N ** 2; o = dict(pieces=n, agree=dict(reports=N, same=pairs[True] / N, kappa=(pairs[True] / N - by_chance) / (1 - by_chance)))
    for g, z in Z.items():
        z = np.array(z); s = lambda w, c: (w @ z[:, c].sum(1)) / w.sum(-1); w1 = np.ones(n); cols = dict(gone=[0], new=[1], kept=[2], before=[0, 2], after=[1, 2]); o[g] = {k: dict(est=float(s(w1, c)), ci=C.ci(s(W, c))) for k, c in cols.items()} | dict(fall=dict(est=float(1 - s(w1, [1, 2]) / s(w1, [0, 2])), ci=C.ci(1 - s(W, [1, 2]) / s(W, [0, 2]))))
    return o


def main():
    G = {tuple(r['of']): r for r in E.lines(F.NAME)}; R = {}; occ = P.drop_duplicates('id').set_index('id').occ
    for j, (lv, last) in enumerate(F.LAST.items()):
        if not (P.level == lv).any(): continue
        ids = F.drawn(lv, True); first = set(F.drawn(lv)); T = {i: x for i in ids if (x := piece(lv, i, G, last))}
        for name, use in (('last', [i for i in T if i in first]), ('lot', [i for i in T if F.lot(dict(level=lv, id=i), 5)] if last == 'F2' and not A.people else []), ('every', list(T))):
            if len(use) < 20: continue
            W = C.cluster_draws(occ.loc[use].to_numpy(), k=720 + j).astype(float); w1 = np.ones((1, len(use))); o = R.setdefault(lv, {})[name] = dict(pieces=len(use), of=len(ids) if name == 'every' else len(first) if name == 'last' else None)
            for c in ('all', 'matter'):
                def reckon(w):
                    n = w.sum(1); z = {k: w @ np.array([T[i][c][k] for i in use]) / n[:, None] for k in (*GR, 'kept', 'freq', 'odd')}; t = {k: np.divide(z[k][:, 0] * z[k][:, 1], z[k][:, 2], out=np.zeros(len(n)), where=z[k][:, 2] > 0) for k in (*GR, 'kept')}; f = z['freq']; k4 = f[:, 1:].sum(1) + 3 * f[:, 1] ** 2 / (8 * f[:, 2]); s = t['same']
                    q = {f'{k}_total': t[k] for k in t} | {f'{k}_known': z[k][:, 3] for k in t} | {f'{k}_share': np.divide(2 * z[k][:, 2], z[k][:, 0] + z[k][:, 1], out=np.zeros(len(n)), where=z[k][:, 2] > 0) for k in t} | dict(before=t['gone'] + t['kept'] + s, after=t['new'] + t['kept'] + s, kept_four=k4, before_four=t['gone'] + k4 + s, after_four=t['new'] + k4 + s, on_first=z['kept'][:, 0] + z['gone'][:, 3] + z['same'][:, 3], on_last=z['kept'][:, 1] + z['new'][:, 3] + z['same'][:, 3], kept_seen_first=z['kept'][:, 2] / z['kept'][:, 1], kept_seen_last=z['kept'][:, 2] / z['kept'][:, 0], odd=z['odd'][:, 0], wrong_side=z['odd'][:, 1])
                    return q | dict(fall=1 - q['after'] / q['before'], fall_four=1 - q['after_four'] / q['before_four'], fall_known=1 - q['on_last'] / q['on_first'], seen_first=q['on_first'] / q['before'], seen_last=q['on_last'] / q['after'], less=q['before'] - q['after'])
                e, B = reckon(w1), reckon(W); o[c] = {k: dict(est=float(e[k][0]), ci=C.ci(B[k])) for k in e}
        if pathlib.Path(A.more).exists() and not A.people: R[lv]['followed'] = followed(lv, last, pathlib.Path(A.more))
    if A.people: R = json.loads((X / 'factory_fate.json').read_text()) | R
    (X / 'factory_fate.json').write_text(json.dumps(R, indent=1))
    for lv, q in R.items():
        if 'followed' in q: print(lv, json.dumps(q['followed'], default=float)[:1800])
        for name, o in q.items():
            if name == 'followed': continue
            for c in ('matter', 'all'): print(f"{lv} {name} ({o['pieces']} pieces), {c}"); print('   ' + '\n   '.join(f"{k:16s} {x['est']:7.3f}  ({x['ci'][0]:.3f} to {x['ci'][1]:.3f})" for k, x in o[c].items()))


if __name__ == '__main__': main()
