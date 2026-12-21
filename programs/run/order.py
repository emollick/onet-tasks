"""Order of work for the full run. Pilot tasks come first, then one task from every job, then a second from every job, and so on, jobs shuffled each round.
Wherever the run stops, what is done is a fair spread over jobs. usage: order.py <out.json> [first ids file]"""
import json, random, sys, pathlib, collections
W = pathlib.Path(__file__).resolve().parent; D = json.load(open(W / 'onet.json')); F = json.load(open(next(p for p in (W / 'final.json', pathlib.Path('/home/study/onetmap/sort/final.json')) if p.exists())))
first = [int(x) for x in open(sys.argv[2]).read().split()] if len(sys.argv) > 2 else []; R = random.Random('order-1'); by = collections.defaultdict(list)
for t in D['tasks']:
    if F[str(t['id'])]['cls'] == 'computer': by[t['occ']].append(t['id'])
out = list(dict.fromkeys(first)); had = set(out)
for c in by: R.shuffle(by[c]); by[c] = [i for i in by[c] if i in had] + [i for i in by[c] if i not in had]
for k in range(max(map(len, by.values()))):
    l = [by[c][k] for c in sorted(by) if len(by[c]) > k]; R.shuffle(l); out += [i for i in l if i not in had]; had.update(l)
assert len(out) == len(set(out)) == sum(map(len, by.values())); json.dump(out, open(sys.argv[1], 'w')); n = collections.Counter(len(v) for v in by.values())
print(len(out), 'tasks in', len(by), 'jobs; first', len(first), '; tasks needed for k per job:', {k: sum(min(k, len(v)) for v in by.values()) for k in (1, 2, 3, 4, 6)})
