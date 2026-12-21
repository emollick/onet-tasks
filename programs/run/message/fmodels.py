"""every agent call of the factory in which another model than ours answered, from the logs copied to the shared folder; and whether that piece is among the finished ones. usage: python3 fmodels.py [demanding|everyday|...]"""
import json, glob, collections, sys, os
from concurrent.futures import ThreadPoolExecutor as T
lev = sys.argv[1] if len(sys.argv) > 1 else 'demanding'; D = f'/mnt/shared/factory/{lev}/'
def rd(f):
    r = []
    for l in open(f, errors='replace'):
        try: r.append(json.loads(l))
        except ValueError: pass
    return f, r
F = sorted(glob.glob(D + 'logs/*/ledger.jsonl')); c = collections.Counter(); bad = []; n = 0; ok = collections.Counter()
with T(8) as p:
    for f, r in p.map(rd, F):
        for d in r:
            n += 1; ms = d.get('models') or []; c[tuple(ms)] += 1; ok[(bool(d.get('ok')), str(d.get('sub')), str(d.get('status')), str(d.get('rc')))] += 1
            if ms and ms != ['claude-opus-5-6']: bad.append((f.split('/')[-2], d['t'], d.get('tag'), d.get('ok'), ms, d.get('turns'), d.get('out')))
print(len(F), 'logs', n, 'calls'); print(c); print(ok.most_common(12))
done = {x[:-5] for x in os.listdir(D + 'r') if x.endswith('.json')}
for b in sorted(bad, key=lambda b: b[1]): print(*b, '| FINISHED PIECE' if str(b[2]).split(':')[-1].split('.')[0] in done else '')
