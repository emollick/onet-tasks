"""Give out the second grading of the everyday tasks, with the AI's message at hand, for all helper machines (the author of the study's choice of 2026-12-12 00:52Z: after the demanding tasks).
Every everyday task whose request was a "no" is done again, whatever its first result was, except the 150 of the check (regrade/check), which have such a grading already.
Writes /mnt/shared/regrade/everyday_all/order.json (the tasks, in the order of code/order.json, which is random) and plan.json: every machine its own eleventh first, then the shares of the others from the back.
usage: all_everyday.py          run it again when more tasks have come: new ones are added at the end, so that the positions of the others stay"""
import json, os, pathlib, time
P = pathlib.Path('/mnt/shared'); D = P / 'regrade/everyday_all'; D.mkdir(parents=True, exist_ok=True)
ids = lambda d: {int(f.split('.')[0]) for f in os.listdir(d) if f.endswith('.tar.zst') and f[0] != '.'}
ask = {r['id']: r['message'] for r in map(json.loads, open(P / 'regrade/everyday/ask_everyday.jsonl'))}; why = {int(i) for i in json.load(open(P / 'regrade/everyday/why.json'))}
have = ids(P / 'run2/t'); check = ids(P / 'regrade/check/t'); order = json.load(open(P / 'code/order.json')); gone = {int(i) for i in json.load(open(P / 'code/noresult.json'))['e']}
no = [i for i in order if i in have and ask.get(i) == 'no' and i not in gone]; unsorted = [i for i in have if i not in ask]
print('finished', len(have), '| no', len(no), '| yes or maybe', len(why), '| in the check', len(check), 'of them no', len(check & set(no)), '| not sorted yet', unsorted, '| check and why', check & why, '| without a result but in run2/t', gone & have)
todo = [i for i in no if i not in check]; f = D / 'order.json'; old = json.load(open(f)) if f.exists() else []; new = old + [i for i in todo if i not in set(old)]
def put(p, x): t = p.with_name('.' + p.name + '.part'); t.write_text(json.dumps(x)); os.replace(t, p)
put(f, new); N = len(new); K = 11; ms = ['m2', 'm3', 'm4', 'm6', 'm7', 'm8', 'm9', 'm10', 'm11', 'm12', 'm13']; q = D / 'plan.json'; was = json.load(open(q)) if q.exists() else {}; plan = {}
for j, m in enumerate(ms):
    L = [[j, N, K]]
    for k in range(1, K): s = (j + k) % K; L.append([s + K * ((N - 1 - s) // K), -1, -K])
    x = [y for r in L for y in range(r[0], min(r[1], N), r[2])]; assert sorted(x) == list(range(N)), m
    plan[m] = {'ranges': L, 'conc': was.get(m, {}).get('conc', 0), 'authors': True}
put(q, plan); print(time.strftime('%T', time.gmtime()), 'to grade again', N, 'of them new', N - len(old), '| written for', len(ms), 'machines', new[:5])
