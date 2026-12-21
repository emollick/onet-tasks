"""clocks.py <stage>: are all durations in the finished records possible? Finds those that were measured while a machine's clock was set to another day (below zero, or longer than our own limits allow). Reads only.
Looked at: secs of every revision, review and comparison, the date of the record, and the time between the first try and the record. Put right with fix_secs.py."""
import concurrent.futures as cf, json, sys, time
from pathlib import Path
S = Path('/mnt/shared/factory') / sys.argv[1]; now = time.time()
def walk(x, w=''):
    if isinstance(x, dict):
        for k, v in x.items():
            if k == 'secs' and isinstance(v, (int, float)): yield f'{w}/secs', v
            else: yield from walk(v, f'{w}/{k}')
    elif isinstance(x, list):
        for k, v in enumerate(x): yield from walk(v, f'{w}/{k}')
def one(f):
    for _ in range(3):
        try: d = json.loads(f.read_text()); break
        except (OSError, ValueError) as e: err = e; time.sleep(2)
    else: return f.stem, [('cannot be read', repr(err)[:100])], 0
    L = list(walk(d)); most = lambda k: 93600 if (d.get('made') or {}).get('long') or k.startswith('/versions/O/run') else 4300   # our own limits: 70 minutes for a revision, 40 for the others; the first try and L2's long tasks may take longer
    bad = [(k, v) for k, v in L if not 0 <= v <= most(k)]; t = (d.get('made') or {}).get('t') or 0; a = (d.get('first') or {}).get('t') or 0
    if not 1797100000 < t < now + 300: bad.append(('made/t', t))
    if a and not 1796800000 < a < now + 300: bad.append(('first/t', a))
    return f.stem, bad, len(L)
F = sorted(f for f in (S / 'r').glob('*.json') if f.name[0] != '.')
with cf.ThreadPoolExecutor(16) as ex: R = list(ex.map(one, F))
B = [(i, b) for i, b, n in R if b]
print(f'{S.name}: {len(F)} records, {sum(n for *_, n in R)} durations looked at, {len(B)} records with one that cannot be right')
for i, b in B: print(' ', i, b)
