"""A second count of what the page says about the judges from other companies, from their original answers (outside/*/answers.jsonl, the neutral judge's rulings), without any code of the site and without the tables it reads.
usage: pages2.py <findings as text> <method as text>"""
import collections, io, itertools, json, math, os, pathlib, random, re, statistics as st, sys, tarfile
from concurrent.futures import ThreadPoolExecutor
TX = {n: re.sub(r'\s+', ' ', open(f, encoding='utf-8').read().replace(' ', ' ')) for n, f in zip(('findings', 'method'), sys.argv[1:3])}
sys.path.insert(0, '/home/study/recount'); sys.argv = ['x', 'none']; import recount
P = pathlib.Path('/mnt/shared'); O = P / 'outside'; HERE = pathlib.Path('/home/study/recount'); good = bad = 0; mean, med = st.mean, st.median
up = lambda x, d=0: f'{math.floor(x * 10 ** d + .5 + 1e-9) / 10 ** d:,.{d}f}'; pc = lambda a, b=1: up(100 * a / b) + '%'
WORD = dict(enumerate('none one two three four five six seven eight nine'.split())); word = lambda n: WORD.get(n, str(n))
def say(page, s, *more):
    global good, bad
    for q in (s, *more):
        if q in TX[page]: good += 1; return
    bad += 1; shape = re.escape(s); shape = re.sub(r'(\\\-)?\d[\d,]*(\\\.\d+)?', r'(?:none|one|two|three|four|five|six|seven|eight|nine|[\\d,.]+)', shape); m = re.search(shape, TX[page]); print(f'  DIFFERENT ({page}): counted "{s}"' + (f'\n             the page says "{m[0]}"' if m else '   NOT FOUND on the page'))
S = json.load(open('/home/study/v/data/results.json')); R = {}
for k in 'eh':
    q = recount.rows(k); R[k] = {i: q[i] for i in S[k] if i in q and 'err' not in q[i]}; print(k, len(R[k]), 'of ours')
TASKS = {t['id']: t['occ'] for t in (lambda T: T['tasks'] if isinstance(T, dict) else T)(json.load(open(P / 'data/onet31.json')))}; JOB = lambda i: TASKS[int(i)]
lines = lambda f: [json.loads(l) for l in open(f, encoding='utf-8')]; load = lambda f: json.loads(pathlib.Path(f).read_text())
NAME = dict(terra='GPT-6.1 Terra', ember='Muse Ember', deepseek='DeepSeek V4.1 Flash')

# ---------- their answers: (judge, set, task, way, step) -> answer. Where one was asked twice the last answer stands
A = {}
for f in ('answers.jsonl', 'everyday_msg/answers.jsonl', 'demanding/answers.jsonl'):
    for x in lines(O / f): s, i, *v = x['piece'].split('/'); A[x['judge'], s, i, x['way'], x['step']] = x['answer'] if not v or v[0] == 'real' else A.get((x['judge'], s, i, x['way'], x['step']))
PLAN = {str(u['task']): u['judges'] for u in load(O / 'plans/onejob.json')['units']}; PH = {}
for n in ('quick', 'open'): PH.update({str(u['task']): u['judges'] for u in load(O / f'demanding/plans/{n}.json')['units']})
PM = {}
for n in ('quick', 'open'): PM.update({str(u['task']): u['judges'] for u in load(O / f'everyday_msg/plans/{n}.json')['units']})
FX = {k: collections.defaultdict(list) for k in 'eh'}
def fixes(k, ids):
    ids = set(ids); fs = [P / 'fix' / k / n for n in os.listdir(P / 'fix' / k) if n.endswith('.json') and n.split('.')[0] in ids]
    with ThreadPoolExecutor(24) as ex:
        for f, t in ex.map(lambda f: (f, f.read_text()), fs): FX[k][f.name.split('.')[0]].append(json.loads(t))
fixes('e', PLAN); fixes('h', PH)
raw = {k: {(r := json.loads(l))['id']: r for l in (HERE / f'raw_{k}.jsonl').read_text().splitlines()} for k in 'eh'}
def minutes(k, i, a, h, held):
    """what one of their judges leaves, in minutes, by the rule of the map. held: so many mistakes that matter are on our list"""
    m = 0 if a['left'] == 'nothing' else 60 * h if a['left'] == 'start again' else min(60 * h, sum(x['minutes'] for x in a['todo']))
    if m or not held: return m, False
    F = [z['votes'] for z in FX[k][i] if len(z['mistakes']) == held]; assert F, ('no minutes for the mistakes of', k, i)
    return min(60 * h, sorted(sum(x['minutes'] for x in w['fixes']) for w in F[-1])[1]), True
E, H = R['e'], R['h']; V = {}; lack = []
for i, js in PLAN.items():
    if i not in E: continue
    v = []
    for j in js:
        a = A.get((j, 'everyday_msg', i, 'time', 't1')) or A.get((j, 'everyday', i, 'time', 't1')); h = A.get((j, 'everyday_msg', i, 'hours', 'h1')) or A.get((j, 'everyday', i, 'hours', 'h1'))
        if a and h: m, held = minutes('e', i, a, h['hours'], E[i]['matter']); v.append(dict(j=j, m=m, h=h['hours'], held=held))
    if len(v) == 2: V[i] = v
    else: lack.append(i)
print(len(V), 'everyday tasks with two of their judges, without:', lack, '; asked again with the message:', len(PM))
say('findings', f'gave a second opinion on {len(V)} of the everyday tasks and {len(PH)} of the demanding ones'); say('method', f'{len(V)} everyday tasks also went to two such judges each')
mine = lambda D: 100 * mean(r['left'] == 0 for r in D); L = list(E.values()); theirs = {i: mean(x['m'] < .05 for x in v) for i, v in V.items()}
cnt, jud = collections.Counter(JOB(i) for i in E), collections.Counter(JOB(i) for i in V)
def whole(t, jobs=None):
    """the share of all everyday tasks with less than t minutes left, by their answers: ours on all tasks, plus the difference on the judged ones, where a judged task stands for all the tasks of its job"""
    n = jobs or {j: 1 for j in cnt}; base = sum(n.get(JOB(i), 0) * (r['left'] < t) for i, r in E.items()) / sum(n.get(JOB(i), 0) for i in E); w = {i: n.get(JOB(i), 0) * cnt[JOB(i)] / jud[JOB(i)] for i in V}
    return 100 * (base + sum(w[i] * (mean(x['m'] < t for x in V[i]) - (E[i]['left'] < t)) for i in V) / sum(w.values()))
est = [whole(t) for t in (.05, 15.5, 45.5, 120.5)]; print('for all everyday tasks', [round(x, 2) for x in est], 'on the judged ones', round(100 * mean(theirs.values()), 2), 'ours there', round(mine([E[i] for i in V]), 2))
random.seed(5); JN = sorted(cnt); base_ = {j: [0, 0] for j in JN}; dif = {j: [0., 0.] for j in JN}
for i, r in E.items(): base_[JOB(i)][0] += r['left'] < .05; base_[JOB(i)][1] += 1
for i in V: w = cnt[JOB(i)] / jud[JOB(i)]; dif[JOB(i)][0] += w * (theirs[i] - (E[i]['left'] < .05)); dif[JOB(i)][1] += w
B = []
for _ in range(2000): q = random.choices(JN, k=len(JN)); a, b, c, d = (sum(D[j][n] for j in q) for D, n in ((base_, 0), (base_, 1), (dif, 0), (dif, 1))); B.append(100 * (a / b + c / d))
B.sort(); lo, hi = B[50], B[1949]; print('margin', round(lo, 2), round(hi, 2))
free = est[0]; ours = mine(L)
say('findings', f'Judges from other companies are stricter: they say {up(free)}%'); say('findings', f'By their answers, {up(free)}% of the everyday work needs no human effort, where our judges say {up(ours)}%'); say('method', f'By their answers, {up(free)}% of all {len(E):,} everyday tasks need no human effort. Our judges say {up(ours)}%')
say('findings', f'It is an estimate for all {len(E):,} everyday tasks, with a margin of error from {up(lo)}% to {up(hi)}%. On the {len(V)} tasks themselves it is {up(100 * mean(theirs.values()))}%')
save = lambda D: 100 * (1 - sum(m for m, _ in D) / 60 / sum(h for _, h in D)); us = save([(E[i]['left'], E[i]['hours']) for i in V]); them = save([(x['m'], x['h']) for v in V.values() for x in v])
say('findings', f'On time the two sides nearly agree: {up(them)}% of it is saved by their answers, and {up(us)}% by ours'); say('method', f'On the time saved the two sides are close: {up(them)}% by their answers, and {up(us)}% by ours')
bars = [est[0]] + [b - a for a, b in zip(est, est[1:])] + [100 - est[3]]; print('bars of their minutes', [up(x, 1) for x in bars])
say('findings', f'AIs from other companies an estimate for the same tasks, from the {len(V)} they judged ' + ' '.join(f'{up(x)}%' for x in bars[:4]) + f' {up(them)}% of the time saved')
none_, slip = [i for i in V if not E[i]['matter'] and not E[i]['slips']], [i for i in V if not E[i]['matter'] and E[i]['slips']]; a, b = ([100 * mean(f(i) for i in q) for f in (lambda i: E[i]['left'] == 0, theirs.get)] for q in (none_, slip)); print('no mistake at all', len(none_), [round(x, 1) for x in a], '; only slips', len(slip), [round(x, 1) for x in b])
say('findings', 'Where our testers had found no mistake at all, both sides say that nothing is left' if min(a) > 94.5 else f'the others say in {up(a[1])}% of the cases that nothing is left'); say('findings', f'our judges say so for {up(b[0])}% of the tasks, and the others for {up(b[1])}%'); say('findings', f'No mistake at all {len(none_)} tasks Only slips that do no harm {len(slip)} tasks')
for j, c in (('terra', 'OpenAI'), ('ember', 'Meta'), ('deepseek', 'DeepSeek')): q = [(i, x) for i, v in V.items() for x in v if x['j'] == j]; say('findings', f'{NAME[j]} {c}, {len(q)} tasks'); print('  ', NAME[j], up(100 * mean(x['m'] < .05 for _, x in q), 1), 'ours on the same', up(100 * mean(E[i]['left'] == 0 for i, _ in q), 1))
say('findings', f'Most of it is short: {up(st.median_high([x["m"] for v in V.values() for x in v if x["m"] and not x["held"]]))} minutes in the middle')

# ---------- the first round, when nobody had the message
def tar(f):
    try: b = f.read_bytes()
    except FileNotFoundError: return None
    with tarfile.open(fileobj=io.BytesIO(b)) as t: return json.loads(next(t.extractfile(m).read() for m in t if m.name.endswith('rec.json')))
with ThreadPoolExecutor(24) as ex: FIRST = dict(zip(V, ex.map(lambda i: tar(P / 'run2/s_nomsg' / f'{i}.tar') or tar(P / 'run2/s' / f'{i}.tar'), V)))
LATE = {n for n in os.listdir(P / 'time/e')} if (P / 'time/e').exists() else set()
def left_first(i):
    """our middle judge of the first round: nothing left?"""
    r = FIRST[i]; t = r.get('time') or ([dict(left=x['left'], todo=[[y['what'], y['minutes']] for y in x['todo']]) for x in load(P / 'time/e' / f'{i}.real.json')['votes']] if f'{i}.real.json' in LATE else None); return sum(x['left'] == 'nothing' for x in t) >= 2
big1 = {i: sum(bool(x[1]) for x in FIRST[i]['mistakes']) for i in V}
def nothing1(i, j): return A[j, 'everyday', i, 'time', 't1']['left'] == 'nothing' and not big1[i]
STRONG = {str(u['task']): u['judges'][0] for u in load(O / 'plans/onejob_strong.json')['units']}; q = [i for i, j in STRONG.items() if i in V and (j, 'everyday', i, 'time', 't1') in A]; s_, p_ = 100 * mean(nothing1(i, STRONG[i]) for i in q), 100 * mean(nothing1(i, j) for i in q for j in PLAN[i]); print('stronger judges', len(q), round(s_, 1), 'the two others there', round(p_, 1))
say('findings', f'In the first round a stronger and more expensive AI checked {len(q)} of the tasks, and the cheaper ones came to the same share as it did ({up(p_)}%)')
OWN = [str(u['task']) for u in load(O / 'plans/onejob_scratch.json')['units']]; OWN = [i for i in OWN if i in V and all((j, 'everyday', i, 'chain', 't1') in A and (j, 'everyday', i, 'chain', 'c') in A for j in PLAN[i])]; big = lambda i, j: sum(bool(m['matters']) for m in A[j, 'everyday', i, 'chain', 'c']['mistakes']); alone = lambda i, j: A[j, 'everyday', i, 'chain', 't1']['left'] == 'nothing' and not big(i, j)
o = 100 * mean(left_first(i) and not big1[i] for i in OWN); a = 100 * mean(alone(i, j) for i in OWN for j in PLAN[i]); b = 100 * mean(nothing1(i, j) for i in OWN for j in PLAN[i]); each = {j: 100 * mean(alone(i, j) for i in OWN if j in PLAN[i]) for j in NAME}; mn, mx = min(each, key=each.get), max(each, key=each.get)
say('findings', f'On {len(OWN)} of the tasks the two also did the testing'); say('findings', f'By their own lists of mistakes, {up(a)}% of this work needs no human effort, from {up(each[mn])}% by {NAME[mn]} to {up(each[mx])}% by {NAME[mx]}. With our list in front of them it was {up(b)}%, and our judges said {up(o)}%')
p1, p2 = (mean(alone(i, PLAN[i][n]) for i in OWN) for n in (0, 1)); say('findings', f'With the same list, the two gave the same answer for {up(100 * mean(nothing1(i, PLAN[i][0]) == nothing1(i, PLAN[i][1]) for i in OWN))}% of the tasks, and with their own lists for {up(100 * mean(alone(i, PLAN[i][0]) == alone(i, PLAN[i][1]) for i in OWN))}%, where chance alone would give {up(100 * (p1 * p2 + (1 - p1) * (1 - p2)))}%')
cm = sorted(((mean(big(i, j) for i in OWN if j in PLAN[i]), NAME[j]) for j in NAME), reverse=True); say('findings', f'{cm[0][1]} found {up(cm[0][0], 1)} per task, {cm[1][1]} {up(cm[1][0], 1)} and {cm[2][1]} {up(cm[2][0], 1)}. Our testers had found {up(mean(big1[i] for i in OWN), 1)}, also from the files alone')

# ---------- the neutral judge: everybody's reports, without names
def neutral(d, s, k):
    N = O / d / 'neutral'; U = load(N / 'plan.json')['units']; out = []; RE = collections.defaultdict(list)
    for u in U:
        i = str(u['task']); c = N / f"answers/{u['referee']}/{s}/{i}/real/referee/c.json"; rp = next((x for x in (N / f'reports/{s}/{i}.json', O / d / f'pooled/{s}/{i}/c.json') if x.exists()), None); rep = load(rp)['reports'] if rp else None  # for some tasks the list of everybody's reports lies only beside the ruling of our own checker
        if rep is None: continue
        if rep and not c.exists(): continue
        cc = load(c) if rep else dict(rulings=[], mistakes=[]); real = {x['n']: x['real'] for x in cc['rulings']}
        for n, x in enumerate(rep, 1):
            if x['matters'] and n in real: RE['ours' if x['by'] == 'ours' else 'others'].append(real[n])
        B_ = sum(bool(m['matters']) for m in cc['mistakes']); T = [N / f'left/{s}/{i}/t{n}.json' for n in (1, 2, 3)]; r = R[k][i]
        nothing = sum(load(t)['left'] == 'nothing' for t in T) >= 2 if rep else r['left'] == 0
        out.append(dict(i=i, ours=r['matter'], all=B_, us=r['left'] == 0, them=nothing and not B_, rep=len(rep)))
    return out, {a: 100 * mean(v) for a, v in RE.items()}
N1, c1 = neutral('everyday_msg', 'everyday_msg', 'e'); print('neutral judge, everyday:', len(N1), 'tasks', {a: round(x, 1) for a, x in c1.items()}, 'without any report', sum(not x['rep'] for x in N1)); f = lambda n, k: 100 * mean(x[k] for x in n)
say('findings', f'For {len(N1)} of these tasks a strong AI from a company that had neither done nor tested the work went through everybody’s reports, without names. It confirmed {up(c1["ours"])}% of our testers’ reports of mistakes that matter, and {up(c1["others"])}% of the others’. Together that makes {up(f(N1, "all") / 100, 1)} mistakes that matter per task, where our testers had counted {up(f(N1, "ours") / 100, 1)}')
say('findings', f'By the longer list, {up(f(N1, "them"))}% of these {len(N1)} tasks would need no human effort, against {up(f(N1, "us"))}% by our testers’ list'); say('method', f'By that count, {up(f(N1, "them"))}% of these tasks would need no human effort, against {up(f(N1, "us"))}% by ours'); say('findings', f'By its ruling there are {up(f(N1, "all") / 100, 1)} mistakes that matter per task, where ours had {up(f(N1, "ours") / 100, 1)}')
gap = sum(x['us'] and not x['them'] for x in N1); print('only its list rules out', gap, 'and the other way', sum(x['them'] and not x['us'] for x in N1), 'mistakes there', sum(x['all'] for x in N1 if x['us'] and not x['them'])); say('findings', f'On the {gap} tasks that make this difference, a copy of the AI read all {sum(x["all"] for x in N1 if x["us"] and not x["them"])} of them in the files')

# ---------- demanding work
HD = [str(x) for x in load(O / 'demanding/plans/open.json')['round']['tasks']]; HD = [i for i in HD if i in H]; W = {}
for i in PH:
    v = []
    for j in PH[i]:
        a, h = A.get((j, 'demanding_msg', i, 'time', 't1')), A.get((j, 'demanding_msg', i, 'hours', 'h1'))
        if a and h: m, held = minutes('h', i, a, h['hours'], H[i]['matter']); v.append(dict(j=j, m=m, h=h['hours'], held=held))
    if len(v) == 2: W[i] = v
print(len(HD), 'demanding tasks of the round,', len(W), 'asked'); th = {i: mean(x['m'] < .05 for x in W[i]) if i in W else 0 for i in HD}; nob = [i for i in HD if i not in W and not H[i]['matter']]; print('nobody asked although no mistake that matters is on our list:', nob)
open_ = [i for i in HD if not H[i]['matter']]; hc, hd = collections.Counter(JOB(i) for i in H), collections.Counter(JOB(i) for i in HD); hw = {i: hc[JOB(i)] / hd[JOB(i)] for i in HD}; hus = mine(H.values()); hall = hus + 100 * sum(hw[i] * (th[i] - (H[i]['left'] == 0)) for i in HD) / sum(hw.values()); print('demanding: for all', round(hall, 2), 'ours', round(hus, 2), 'on these tasks', round(100 * mean(th.values()), 2), round(mine([H[i] for i in HD]), 2))
say('findings', f'On demanding work it is {up(hall)}% against {up(hus)}%'); say('method', f'{up(hall)}% of it needs no human effort by their answers, and {up(hus)}% by ours'); say('findings', f'The {up(hall)}% rests on {len(HD)} demanding tasks, about one from each job. On these tasks themselves it is {up(100 * mean(th.values()))}% against {up(mine([H[i] for i in HD]))}%')
sp = collections.Counter(sum(x['m'] < .05 for x in W[i]) for i in open_); say('findings', f'In {len(HD) - len(open_)} of them our testers had confirmed a mistake that matters, which rules it out whoever judges. The other {len(open_)} went to two of the same judges each. Both left nothing to do on {sp[2]}, one on {sp[1]} and neither on {sp[0]}')
RA = [str(u['task']) for u in load(O / 'demanding/plans/quick.json')['units']]; RA = [i for i in RA if i in W]; say('findings', f'on {len(RA)} of the tasks, drawn at random, {up(save([(x["m"], x["h"]) for i in RA for x in W[i]]))}% of it is saved by their answers and {up(save([(H[i]["left"], H[i]["hours"]) for i in RA]))}% by ours')
N2, c2 = neutral('demanding', 'demanding_msg', 'h'); print('neutral judge, demanding:', len(N2), {a: round(x, 1) for a, x in c2.items()}); say('findings', f'On {len(N2)} of the tasks a strong AI went through everybody’s reports and came to {f(N2, "all") / 100:.1f} mistakes that matter per task, where our testers had {up(f(N2, "ours") / 100, 1)}. ' + ('There was at least one on every task' if all(x['all'] for x in N2) else f'There was none on {sum(not x["all"] for x in N2)} of the tasks'))
print(f'\n{good} sentences say the same, {bad} differ')
