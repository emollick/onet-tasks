"""others.py: calls in which another model took part, or that the safeguards stopped, by piece, over all stages and machines. Reads only."""
import collections, json, time
from pathlib import Path
F = Path('/mnt/shared/factory'); P = collections.defaultdict(list); n = 0
for f in F.glob('*/logs/*/ledger.jsonl'):
    for l in f.open():
        try: r = json.loads(l)
        except ValueError: continue
        n += 1; m = r.get('models') or []; flag = 'safeguard' in (r.get('err') or '') or 'flagged' in (r.get('err') or '')
        if [x for x in m if x != 'claude-opus-5-6'] or flag: P[(f.parts[-4], str(r.get('task') or r.get('tag', '').split(':')[-1]), f.parts[-2])].append((r['t'], r.get('tag'), [x for x in m if x != 'claude-opus-5-6'], r['ok'], flag, r.get('cost'), round(r.get('secs') or 0)))
done = {s: {x.split('.')[0] for x in __import__('os').listdir(F / s / 't')} for s in ('demanding', 'everyday', 'gdpval', 'second', 'look')}
print(n, 'calls,', sum(map(len, P.values())), 'with another model or stopped, in', len(P), 'pieces')
for k, L in sorted(P.items(), key=lambda x: -len(x[1])): print(k, len(L), 'finished' if k[1] in done[k[0]] else 'OPEN', time.strftime('%d %H:%M', time.gmtime(max(x[0] for x in L))), collections.Counter((x[1].split(':')[0] + ':' + x[1].split(':')[1] if x[1] else '?', ','.join(x[2]) or '-', 'ok' if x[3] else 'no', 'flag' if x[4] else '') for x in L).most_common(6))
