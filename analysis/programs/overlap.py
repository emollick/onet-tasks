"""What one inspector finds, does the other find it too? By version of the work: the first try, and what came out of the repair test. Exploratory: first looked at on 2026-12-12 at 16:31 UTC, after the count of the test, so its first real test is the run of the reviewers over all assignments.
usage: overlap.py <results folder> [--loop DIR] [--n 100]      -> overlap.json
--loop    a folder with <level>/order.json and <level>/t/<id>.tar.zst as the program of the repair test writes them (default /mnt/shared/loop). Only read
Both inspectors work alone. Their reports that the checker upheld are a and b, and it then writes each mistake down once (d of them, among them now and then one of its own), so at least a + b - d reports were about a mistake that both had found.
share     2 (a + b - d) / (a + b), from the sums: how often a mistake that one of them found was found by the other. If every mistake were equally easy to find it would be the chance that a search turns up a mistake that is there, whatever their number
each      confirmed mistakes that one inspector turns up per piece, large and small. listed: both together
total     a b / (a + b - d): how many there would be if all were equally easy to find. They are not, so it is too low, and more so while the easy ones are still in the work
A version in which nothing was changed counts as the one before it, as in repair.py. Intervals from drawing whole pieces again (5,000 times), the same draws for all versions of a level"""
import argparse, concurrent.futures as cf, io, json, pathlib, subprocess, tarfile, numpy as np, core as C
ap = argparse.ArgumentParser(); ap.add_argument('data'); ap.add_argument('--loop', default='/mnt/shared/loop'); ap.add_argument('--n', type=int, default=100); A = ap.parse_args(); X, L = pathlib.Path(A.data), pathlib.Path(A.loop); js = lambda f: json.loads(f.read_text()) if f.exists() else None; NEED = ('i1', 'i2', 'c')


def read(p):
    """{version: {i1, i2, c}} from one archive, and which version each one is the same as"""
    r = subprocess.run(['zstd', '-dc', str(p)], capture_output=True); assert r.returncode == 0, p; o = {}
    with tarfile.open(fileobj=io.BytesIO(r.stdout)) as t:
        for m in t:
            q = m.name.split('/')
            if len(q) == 4 and q[2] == 'g3' and q[3][:-5] in NEED: o.setdefault(q[1], {})[q[3][:-5]] = json.load(t.extractfile(m))
    return o


def count(g):
    a, b, c = (g[k] for k in NEED); k = len(a['mistakes']); r = {x['n']: bool(x['real']) for x in c['rulings']}; n = k + len(b['mistakes']); assert set(range(1, n + 1)) <= set(r) or not n, 'a report without a ruling'
    u, w = sum(r[i] for i in range(1, k + 1)), sum(r[i] for i in range(k + 1, n + 1)); d = len(c['mistakes']); return [u, w, max(0, u + w - d), d, n]


def level(lv, root, VS):
    D = root / lv; ids = js(D / 'order.json')[:A.n] if (D / 'order.json').exists() else js(L / lv / 'order.json')[:A.n]; P = [(i, r) for i in ids if (r := js(D / 'r' / f'{i}.json')) and all(v in r['versions'] for v in VS) and (D / 't' / f'{i}.tar.zst').exists()]
    with cf.ThreadPoolExecutor(4) as e: T = list(e.map(lambda x: read(D / 't' / f'{x[0]}.tar.zst'), P))
    def own(r, v):
        while r['versions'][v].get('same', v) != v: v = r['versions'][v]['same']
        return v
    M, bad = {}, []
    keep = []
    for k, ((i, r), t) in enumerate(zip(P, T)):
        if all(len(t.get(own(r, v), {})) == 3 for v in VS): keep.append(k)
        else: bad.append(i)
    n = len(keep); W = np.stack([np.bincount(ix, minlength=n) for ix in C.rng(301 if lv == 'everyday' else 302).integers(0, n, (C.NB, n))]).astype(float); o = dict(pieces=n, left_out=bad, by={}, diff={})
    S = {}
    for v in VS:
        a, b, m, d, rep = np.array([count(T[k][own(P[k][1], v)]) for k in keep], float).T; s = lambda x: W @ x; sh = 2 * s(m) / s(a + b); tot = s(a) * s(b) / s(m) / n; S[v] = (sh, tot, 2 * m.sum() / (a + b).sum(), a.sum() * b.sum() / m.sum() / n)
        o['by'][v] = dict(reports=float(rep.mean()), upheld=float((a + b).sum() / rep.sum()), each=float((a + b).mean() / 2), listed=float(d.mean()), share=dict(est=float(S[v][2]), ci=C.ci(sh)), total=dict(est=float(S[v][3]), ci=C.ci(tot)))
    for v in VS[1:]: o['diff'][v] = dict(share=dict(est=float(S[v][2] - S['O'][2]), ci=C.ci(S[v][0] - S['O'][0]), p=C.pboot(S[v][0] - S['O'][0])), total=dict(est=float(S[v][3] - S['O'][3]), ci=C.ci(S[v][1] - S['O'][1])))
    return o


if __name__ == '__main__':
    R = {lv: level(lv, L, ['O', 'A', 'T', 'F1', 'F2']) for lv in ('everyday', 'demanding')}
    if (L / 'third/demanding/t').exists() and len(list((L / 'third/demanding/t').glob('*.tar.zst'))) >= 90: R['third'] = level('demanding', L / 'third', ['O', 'A', 'T', 'F1', 'F2', 'F3'])
    (X / 'overlap.json').write_text(json.dumps(R, indent=1))
    for lv, o in R.items():
        print(lv, o['pieces'], 'pieces, left out', o['left_out'])
        for v, x in o['by'].items(): print(f"  {v:3s} reports {x['reports']:.1f} upheld {x['upheld']:.2f} each {x['each']:.2f} listed {x['listed']:.2f} share {x['share']['est']:.3f} {[round(z, 3) for z in x['share']['ci']]} total {x['total']['est']:.1f} {[round(z, 1) for z in x['total']['ci']]}" + (f"   minus O {o['diff'][v]['share']['est']:+.3f} {[round(z, 3) for z in o['diff'][v]['share']['ci']]} p {o['diff'][v]['share']['p']:.4f}, total {o['diff'][v]['total']['est']:+.1f} {[round(z, 1) for z in o['diff'][v]['total']['ci']]}" if v != 'O' else ''))
