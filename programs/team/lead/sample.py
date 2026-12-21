"""sample.py <stage>: first try, after one round, after two, on the pieces whose middle version was graded because they were picked by chance (one in settings.middle). Only these may be compared round by round: F1 is also graded where round two changed nothing, and those are the better pieces."""
import hashlib, json, sys, statistics as st, collections
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
s = sys.argv[1]; S = Path('/mnt/shared/factory') / s; L = json.loads((S / 'order.json').read_text()); k = json.loads((S / 'settings.json').read_text()).get('middle')
coin = lambda *a: int(hashlib.sha1(':'.join(map(str, a)).encode()).hexdigest(), 16)
with ThreadPoolExecutor(12) as ex: R = list(ex.map(lambda i: json.loads((S / 'r' / f'{i}.json').read_text()), L))
def g(r, v):
    while r['versions'][v].get('same', v) != v: v = r['versions'][v]['same']
    return r['versions'][v], v
Q = [r for r in R if coin('middle', s, r['id']) % k == 0]; test = set(json.loads(Path(f'/mnt/shared/loop/{s}/order.json').read_text())[:100])
print(s, len(R), 'pieces; picked by chance', len(Q), 'of them in the test', sum(r['id'] in test for r in Q))
for name, X in (('picked by chance, all', Q), ('picked by chance, without the test', [r for r in Q if r['id'] not in test])):
    print(name, len(X))
    for lab, f in (('no human effort, %', lambda x: 100. * bool(x['free'])), ('mistakes that matter', lambda x: x['matter']), ('slips', lambda x: x['slips']), ('minutes left', lambda x: x['left']), ('minutes to read', lambda x: x['reading'])): print(f'  {lab}:', ' then '.join(f"{st.fmean(f(g(r, v)[0]) for r in X):.2f}" for v in ('O', 'F1', 'F2')))
print('where the last version comes from:', collections.Counter(g(r, 'F2')[1] for r in R)); print('F1 has grades of its own:', sum('free' in r['versions']['F1'] and r['versions']['F1'].get('same', 'F1') == 'F1' for r in R), '; of these picked by chance', sum('free' in r['versions']['F1'] and r['versions']['F1'].get('same', 'F1') == 'F1' for r in Q), '; round two changed nothing:', sum(g(r, 'F2')[1] == 'F1' for r in R))
