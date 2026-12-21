"""Two further facts about the judges from other companies (exploratory, after their votes were read). usage: outside_more.py <votes.csv of the outside thread> <results folder> -> outside3.json
setup    Claude Opus 5.6 also answered the time question inside the program that the outside judges used, about pieces that our own graders had judged before. Same model, same question, same list of mistakes, so the difference is the program's and not the model's.
little   How small is what the outside judges want done: the share of single votes that leave at most 0, 15, 30 or 60 minutes, theirs and ours on the same pieces, and the middle amount where something is left.
Intervals: pieces drawn again, 5,000 times."""
import csv, json, pathlib, sys, collections, statistics as st, numpy as np, core as C
R = list(csv.DictReader(open(sys.argv[1]))); X = pathlib.Path(sys.argv[2]); OUT = {'sol', 'hydrogen', 'kimi'}; OURS, HERE = 'Claude Opus 5.6', 'Claude Opus 5.6, in this program'
G = lambda r: 'everyday' if r['set'] == 'everyday' else 'demanding' if r['set'] == 'demanding' else 'professional' if 'professional' in r['work_by'].lower() or r['work_by'] == 'human' else 'ai'
T = [r for r in R if r['left_to_do']]; print(len(T), 'votes about time;', collections.Counter((r['judge'], r['way'], r['asked']) for r in T).most_common(14)); print(collections.Counter((r['set'], r['work_by']) for r in T).most_common(12))
V = collections.defaultdict(lambda: collections.defaultdict(list))
for r in T: V[(r['set'], r['task'], r['work_by'])][(r['judge'], r['way'])].append((r['left_to_do'].strip() == 'nothing', float(r['minutes_left'] or 0)))
group = {k: G(dict(set=k[0], work_by=k[2])) for k in V}
def ours(v): return [x for (j, w), l in v.items() if j == OURS for x in l]
def boot(a, b, k=0): a, b = np.array(a, float), np.array(b, float); g = C.rng(k); n = len(a); d = np.array([(a[i] - b[i]).mean() for i in (g.integers(0, n, n) for _ in range(C.NB))]); return dict(n=n, theirs=float(a.mean()), ours=float(b.mean()), diff=float((a - b).mean()), ci=C.ci(d), p=C.pboot(d))
S = {}
for g in ('all', 'everyday', 'ai', 'professional'):
    L = [(k, v) for k, v in V.items() if (g == 'all' or group[k] == g) and ours(v) and v.get((HERE, 'time'))]
    if len(L) > 2: S[g] = {n: boot([np.mean([f(x) for x in v[(HERE, 'time')]]) for _, v in L], [np.mean([f(x) for x in ours(v)]) for _, v in L]) for n, f in (('nothing', lambda x: x[0]), ('left', lambda x: x[1]))}
Q = {}
for g in ('everyday', 'ai', 'professional', 'demanding'):
    L = [(k, v) for k, v in V.items() if group[k] == g and ours(v) and any(j in OUT for j, _ in v)]; th = [[x for (j, w), l in v.items() if j in OUT for x in l] for _, v in L]; us = [ours(v) for _, v in L]
    if L: Q[g] = {str(m): boot([np.mean([x[1] <= m for x in l]) for l in th], [np.mean([x[1] <= m for x in l]) for l in us]) for m in (0, 15, 30, 60)} | dict(pieces=len(L), middle_theirs=st.median([x[1] for l in th for x in l if x[1] > 0]), middle_ours=(st.median(m) if (m := [x[1] for l in us for x in l if x[1] > 0]) else None))
json.dump(dict(setup=S, little=Q), open(X / 'outside3.json', 'w'), indent=1)
for g, v in S.items(): print('setup', g, {n: {a: (round(b, 3) if isinstance(b, float) else [round(c, 3) for c in b] if isinstance(b, list) else b) for a, b in d.items()} for n, d in v.items()})
for g, v in Q.items(): print('little', g, v['pieces'], {m: (round(v[m]['theirs'], 2), round(v[m]['ours'], 2)) for m in ('0', '15', '30', '60')}, v['middle_theirs'], v['middle_ours'])
