"""whole.py <stage>: the main figures of a stage over ALL its pieces, with the pieces of the test (results.py and insight.py count those apart). The list is order.json. Own count, written apart from results.py."""
import json, sys, statistics as st
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import random
S = Path('/mnt/shared/factory') / sys.argv[1]; L = json.loads((S / 'order.json').read_text())
with ThreadPoolExecutor(12) as ex: R = list(ex.map(lambda i: json.loads((S / 'r' / f'{i}.json').read_text()) if (S / 'r' / f'{i}.json').exists() else None, L))
miss = [i for i, r in zip(L, R) if r is None]; R = [r for r in R if r]; last = list(R[0]['versions'])[-1]
def final(r):
    v = last
    while r['versions'][v].get('same', v) != v: v = r['versions'][v]['same']
    return r['versions'][v]
A = [r['versions']['O'] for r in R]; B = [final(r) for r in R]; n = len(R); m = st.fmean; rnd = random.Random(1)
print(f'{sys.argv[1]}: {n} pieces of {len(L)} on the list' + (f', WITHOUT A RECORD: {miss[:20]}' if miss else ''))
def line(name, f, d=1):
    a = [f(x) for x in A]; b = [f(x) for x in B]; diff = [y - x for x, y in zip(a, b)]; bs = sorted(m(rnd.choices(diff, k=n)) for _ in range(400)); print(f'  {name}: {m(a):.{d}f} then {m(b):.{d}f} ({m(diff):+.{d}f}, {bs[10]:.{d}f} to {bs[389]:.{d}f}); middle {st.median(a):g} then {st.median(b):g}')
line('no human effort needed, %', lambda g: 100. * bool(g['free'])); line('no mistake that matters, %', lambda g: 100. * (g['matter'] == 0)); line('mistakes that matter', lambda g: g['matter'], 2); line('minutes left', lambda g: g['left']); line('time saved, %', lambda g: 100 * (1 - min(1, g['left'] / (60 * g['hours']))), 2)
h = sum(g['hours'] for g in A); print(f"  hours from scratch {h:.0f}; hours left {sum(g['left'] for g in A) / 60:.0f} then {sum(g['left'] for g in B) / 60:.0f}; share of all hours saved {100 * (1 - sum(min(60 * g['hours'], g['left']) for g in A) / 60 / h):.2f}% then {100 * (1 - sum(min(60 * g['hours'], g['left']) for g in B) / 60 / h):.2f}%")
print(f"  better / worse: needed some effort, then none {100 * m((not a['free']) and bool(b['free']) for a, b in zip(A, B)):.1f}%; none, then some {100 * m(bool(a['free']) and not b['free'] for a, b in zip(A, B)):.1f}%; fewer mistakes {100 * m(b['matter'] < a['matter'] for a, b in zip(A, B)):.1f}%, more {100 * m(b['matter'] > a['matter'] for a, b in zip(A, B)):.1f}%")
C = [r for r in R if 'again' in r['versions']['O']]; print(f"  control, {len(C)} first tries graded again: no effort {100 * m(bool(r['versions']['O']['free']) for r in C):.1f}% then {100 * m(bool(r['versions']['O']['again']['free']) for r in C):.1f}%; mistakes {m(r['versions']['O']['matter'] for r in C):.2f} then {m(r['versions']['O']['again']['matter'] for r in C):.2f}; minutes {m(r['versions']['O']['left'] for r in C):.1f} then {m(r['versions']['O']['again']['left'] for r in C):.1f}")
