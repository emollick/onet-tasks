"""Do the graders of one machine judge otherwise than those of the others? One line for each machine, with the pieces finished so far. usage: by_machine.py <stage>"""
import json, os, pathlib, sys, statistics as st
from concurrent.futures import ThreadPoolExecutor
S = pathlib.Path('/mnt/shared/factory') / sys.argv[1] / 'r'
def get(f):
    try: return json.loads((S / f).read_text())
    except (OSError, ValueError): return None
with ThreadPoolExecutor(16) as ex: R = [r for r in ex.map(get, [f for f in os.listdir(S) if f[0].isdigit()]) if r]
last = {}; 
for r in R:
    v = list(r['versions'])[-1]
    while r['versions'][v]['same'] != v: v = r['versions'][v]['same']
    if v == 'O': continue
    last.setdefault(r['made']['machine'], []).append((r['versions'][v], r['versions']['O']))
m = lambda x: sum(x) / len(x)
print('machine pieces | first try: free %, matter | last: free %, matter, slips, minutes, reports of the inspectors, share of reports that ended as mistakes, hours')
for k in sorted(last, key=lambda x: (x[0], int(x[1:]))) + ['all']:
    L = [y for q in last.values() for y in q] if k == 'all' else last[k]; n = len(L)
    print(f"{k:>4} {n:>5} | {100 * m([o['free'] for _, o in L]):5.1f} {m([o['matter'] for _, o in L]):5.2f} | {100 * m([a['free'] for a, _ in L]):5.1f} {m([a['matter'] for a, _ in L]):5.2f} {m([a['slips'] for a, _ in L]):5.2f} {m([a['left'] for a, _ in L]):6.1f} {m([sum(a['reports']) for a, _ in L]):5.2f} {sum(len(a['mistakes']) for a, _ in L) / max(1, sum(sum(a['reports']) for a, _ in L)):5.2f}")
