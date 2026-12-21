"""Do both inspectors find the same mistake? A check of what the paper's thread found (paper/next/overlap.json), counted anew from the archives. usage: both_find.py
For every version: confirmed reports of inspector 1 and 2, and the mistakes the checker wrote down once each. What is over was found by both."""
import io, json, subprocess, sys, tarfile
from concurrent.futures import ThreadPoolExecutor
import numpy as np
S = '.'
def one(a):
    lv, i = a; r = json.load(open(f'{S}/{lv}/r/{i}.json')); t = tarfile.open(fileobj=io.BytesIO(subprocess.run(['zstd', '-dc', f'{S}/{lv}/t/{i}.tar.zst'], stdout=subprocess.PIPE).stdout)); G = lambda v, n: json.load(t.extractfile(f'{i}/{v}/g3/{n}.json')); out = {}
    def real(v):
        while r['versions'][v].get('same', v) != v: v = r['versions'][v]['same']
        return v
    for v in ('O', 'A', 'T', 'F1', 'F2'): w = real(v); x, y, c = G(w, 'i1'), G(w, 'i2'), G(w, 'c'); k = len(x['mistakes']); ok = {z['n']: z['real'] for z in c['rulings']}; a_ = sum(bool(ok[n]) for n in range(1, k + 1)); b_ = sum(bool(ok[n]) for n in range(k + 1, k + len(y['mistakes']) + 1)); out[v] = (a_, b_, len(c['mistakes']))
    return out
rng = np.random.default_rng(1)
for lv in ('everyday', 'demanding'):
    ids = json.load(open(f'{S}/{lv}/order.json'))[:100]
    with ThreadPoolExecutor(6) as ex: R = list(ex.map(one, [(lv, i) for i in ids]))
    ix = rng.integers(0, 100, (5000, 100)); sh = {}
    for v in R[0]: a, b, d = np.array([r[v] for r in R], float).T; m = np.maximum(0, a + b - d); f = lambda q: 2 * m[q].sum(-1) / (a + b)[q].sum(-1); sh[v] = (f(np.arange(100)), f(ix)); print(lv, v, f'found by both: {sh[v][0]:.0%} ({np.quantile(sh[v][1], .025):.0%} to {np.quantile(sh[v][1], .975):.0%})', '' if v == 'O' else f'minus first try {100 * (sh[v][0] - sh["O"][0]):+.0f} points ({100 * np.quantile(sh[v][1] - sh["O"][1], .025):+.0f} to {100 * np.quantile(sh[v][1] - sh["O"][1], .975):+.0f})')
