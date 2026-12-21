"""A second count of the numbers in the TEXTS of the site (findings and method), worked out again from the graders' original answers and the sources, without any code of the site. It writes each sentence with its own numbers and looks whether the page says the same.
usage: pages.py <findings as text> <method as text>      (the texts: node tests/ptext2.js <port> findings|about 1280 2500)
Needs raw_<k>.jsonl (recount.py raw), pages_raw_<k>.jsonl (pages_raw.py)."""
import collections, csv, itertools, json, math, os, pathlib, re, statistics as st, sys
TX = {n: re.sub(r'\s+', ' ', open(f, encoding='utf-8').read().replace(' ', ' ')) for n, f in zip(('findings', 'method'), sys.argv[1:3])}
sys.path.insert(0, '/home/study/recount'); sys.argv = ['x', 'none']; import recount
P = pathlib.Path('/mnt/shared'); HERE = pathlib.Path('/home/study/recount'); good = bad = 0; mean = st.mean; med = st.median
up = lambda x, d=0: f'{math.floor(x * 10 ** d + .5 + 1e-9) / 10 ** d:,.{d}f}'; pc = lambda a, b=1: up(100 * a / b) + '%'
WORD = dict(enumerate('none one two three four five six seven eight nine ten'.split()))
def say(page, s, *more):
    """is this sentence, or one of the other wordings, on the page?"""
    global good, bad
    for q in (s, *more):
        if q in TX[page]: good += 1; return
    bad += 1; shape = re.escape(s); shape = re.sub(r'(\\\-)?\d[\d,]*(\\\.\d+)?', r'(?:none|one|two|three|four|five|six|seven|eight|nine|[\\d,.]+)', shape); m = re.search(shape, TX[page]); print(f'  DIFFERENT ({page}): counted "{s}"' + (f'\n             the page says "{m[0]}"' if m else '   NOT FOUND on the page'))

S = json.load(open('/home/study/v/data/results.json')); R = {}
for k in 'eh':
    q = recount.rows(k); R[k] = {i: q[i] for i in S[k] if i in q and 'err' not in q[i]}; print(k, len(S[k]), 'on the map,', len(R[k]), 'counted')
    for r in R[k].values(): r['saved'] = max(0, r['hours'] - r['left'] / 60)
E, H = R['e'], R['h']; X = {k: {r['id']: r for r in map(json.loads, ((HERE / f'pages_raw_{k}.jsonl').read_text().splitlines() if (HERE / f'pages_raw_{k}.jsonl').exists() else [])) if 'err' not in r} for k in 'eh'}; WHOLE = all(len(X[k]) >= len(R[k]) for k in 'eh')
if not WHOLE: print('NOT ALL READ YET: what the checkers said and the kinds of mistakes are left out')
TASKS = list(csv.DictReader(open('/home/study/v/data/tasks.csv', encoding='utf-8-sig'))); FAM = {x['onet_task_id']: x['job_family'] for x in TASKS}; JOB = {x['onet_task_id']: x.get('onet_soc_code') or x.get('job_code') for x in TASKS}
free = lambda D: sum(r['left'] == 0 for r in D); band = lambda m: 0 if m < .05 else 1 if m < 15.5 else 2 if m < 45.5 else 3 if m < 120.5 else 4; av = lambda D, f: mean(r[f] for r in D); L = {k: list(R[k].values()) for k in 'eh'}

print('\nO*NET and the sorting')
T = json.load(open(P / 'data/onet31.json')); tasks = T['tasks'] if isinstance(T, dict) else T; jobs = {t['occ'] for t in tasks}
say('method', f'describes {len(jobs)} jobs as lists of tasks, {len(tasks):,} in all')
one, two, three = ({x['id']: x['class'] for p in pathlib.Path(f'/home/study/onetmap/sort/{n}').glob('*.json') for x in json.loads(p.read_text())} for n in 'ABC'); same = sum(one[i] == two[i] for i in one); final = {i: one[i] if one[i] == two[i] else three.get(i) for i in one}; C = collections.Counter(final.values())
say('method', f'They agreed on {pc(same, len(one))} of them'); say('method', f'{C["computer"]:,} tasks are computer work'); say('method', f'{C["part"]:,} are partly computer work'); say('method', f'{C["not"]:,} are not computer work')
PA = json.load(open('/home/study/partly.json')); say('method', f'On average {up(mean(x["percent"] for x in PA.values()))}% of it goes to the computer part'); say('method', f'Two readings of the same task differ by {up(mean(abs(a - b) for x in PA.values() for a, b in itertools.combinations(x["votes"], 2)))} points on average')

print('\nhow many, and how long')
je = len({JOB[i] for i in E}); say('method', f'The other {len(E):,} tasks, from {je} jobs, have an everyday result, and {len(H):,} tasks have a demanding one, at least one for every job' if {JOB[i] for i in E} <= {JOB[i] for i in H} else f'{len(H):,} tasks have a demanding one')
say('findings', f'An AI agent did {len(E):,} everyday tasks from {je} jobs, and {len(H):,} demanding ones'); say('method', f'The middle one would take a person about {med(r["hours"] for r in L["e"]):g} hours'); say('method', f'The middle one would take a person about {med(r["hours"] for r in L["h"]):g} hours')
say('findings', f'{pc(free(L["e"]), len(E))} of the everyday work needed no human effort'); say('findings', f'In {sum(r["left"] == 0 and r["slips"] > 0 for r in L["e"]):,} of these {free(L["e"]):,} tasks the testers found slips that would do no harm')
h = sum(r['hours'] for r in L['e']); l = sum(r['left'] for r in L['e']) / 60; ten = lambda x: f'{10 * math.floor(x / 10 + .5):,}'
say('findings', f'the {len(E):,} everyday tasks would take people {ten(h)} hours, about {up(h / 2000)} years of full-time work for one person. After the AI, {ten(l)} of these hours are left, about {up(l / (2000 / 12))} months')
say('findings', f'The AI itself needed {up(med(r["secs"] for r in L["e"]) / 60)} minutes for the middle task, and a person would need about {med(r["hours"] for r in L["e"]):g} hours')
B = [i for i in E if i in H]; a, b = [E[i] for i in B], [H[i] for i in B]
say('findings', f'The picture shows the {len(B):,} tasks that were tried both ways'); say('findings', f'{up(av(b, "left"))} minutes a task instead of {up(av(a, "left"))}. But the AI still saves {up(av(b, "saved"))} hours a task on them, and {up(av(a, "saved"))} on the ordinary requests')
say('findings', f'by the judges’ estimate, {up(av(a, "reading"))} minutes a task for the ordinary requests and {up(av(b, "reading"))} for the demanding ones')
for n, D in (('Ordinary requests', a), ('Demanding versions', b)): say('findings', f'{n} {ten(sum(r["hours"] for r in D))} hours from scratch, {up(av(D, "hours"))} a task {ten(sum(r["left"] for r in D) / 60)} hours left, {ten(sum(r["reading"] for r in D) / 60)} to read the work')
print('times as long:', round(sum(r['hours'] for r in b) / sum(r['hours'] for r in a), 2), '("more than twice as long")')
say('findings', f'{len(B):,} tasks were tried twice'); say('findings', f'{pc(free(a), len(B))} needed no human effort the first time, and {pc(free(b), len(B))} the second'); say('findings', f'On average, {up(av(a, "left"))} minutes left for a person became {up(av(b, "left"))} minutes. The time saved still went up, from {up(av(a, "saved"))} to {up(av(b, "saved"))} hours a task')
for k, n in (('e', 'everyday'), ('h', 'demanding')): c = collections.Counter(band(r['left']) for r in L[k]); print(f'{n}: bars of time', [up(100 * c[j] / len(L[k]), 1) for j in range(5)], 'average', round(av(L[k], 'left'), 2)); c = collections.Counter(0 if r['matter'] == 0 else 1 if r['matter'] == 1 else 2 if r['matter'] <= 3 else 3 if r['matter'] <= 6 else 4 for r in L[k]); print(f'{n}: bars of mistakes', [up(100 * c[j] / len(L[k]), 1) for j in range(5)], 'average', round(av(L[k], 'matter'), 3))
t = [[0] * 5 for _ in range(5)]
for x, y in zip(a, b): t[band(x['left'])][band(y['left'])] += 1
NM = ['No human effort needed', 'Up to 15 minutes', '15 to 45 minutes', '45 minutes to 2 hours', 'Over 2 hours']
for n, row in zip(NM, t): say('findings', f'{n} {" ".join(f"{v:,}" for v in row if v)} ')
mid = lambda D: [r for r in D if 12 <= r['hours'] <= 20]; say('findings', f'of those that would take 12 to 20 hours, {pc(free(mid(a)), len(mid(a)))} of the ordinary ones needed no human effort, and {pc(free(mid(b)), len(mid(b)))} of the demanding ones')
f1 = [y for x, y in zip(a, b) if x['left'] == 0]; f2 = [y for x, y in zip(a, b) if x['left'] > 0]; say('findings', f'Of the tasks that needed no human effort as ordinary requests, {pc(free(f1), len(f1))} also needed none as demanding ones. Of the rest, {pc(free(f2), len(f2))} needed none')

print('\nthe graders'); X_ = X if WHOLE else {k: {0: dict(ruled=1, real=1, answers=['agrees'], kinds=[])} for k in 'eh'}; X = X_
ru = sum(r['ruled'] for k in 'eh' for r in X[k].values()); re_ = sum(r['real'] for k in 'eh' for r in X[k].values()); an = collections.Counter(q for k in 'eh' for r in X[k].values() for q in r['answers']); print('read', {k: len(X[k]) for k in 'eh'}, 'answers', dict(an))
say('method', f'The two inspectors reported {ru:,} problems, and the checker confirmed {pc(re_, ru)} of them. The work agreed with {pc(an["agrees"], sum(an.values()))} of the {sum(an.values()):,} answers worked out beforehand')
say('method', f'On whether anything was left to do, all three judges gave the same answer for {pc(sum(r["none"] in (0, 3) for k in "eh" for r in L[k]), len(E) + len(H))} of the tasks')
kinds = {}; KN = [('reasoning or advice', 'Reasoned badly or gave poor advice'), ('missing', 'Left out something that was asked for'), ('fact or figure', 'Got a fact or figure wrong'), ('does not work', 'Handed in something that does not work'), ('layout or craft', 'Was badly laid out or drawn'), ('wording', 'Said it wrongly')]
for k in 'eh': kinds[k] = collections.Counter(q for r in X[k].values() for q in {a for a, m in r['kinds'] if m}); print(k, {a: up(100 * v / len(X[k]), 1) for a, v in kinds[k].most_common()})

print('\nprofessionals (GDPval)')
from concurrent.futures import ThreadPoolExecutor
def text(f):
    try: return f, f.read_text()
    except (FileNotFoundError, NotADirectoryError): return f, None
IDS = sorted(os.listdir(P / 'gdp/r')); VS = ('human', 'real', 'op45', 'op47'); FN = ('c', 't1', 't2', 't3'); FIXES = collections.defaultdict(list)
want = [P / f'time/hours/{i}.json' for i in IDS] + [P / f'time/gdp/{i}.human.json' for i in IDS] + [P / f'gdp/r/{i}/human/g3/c.json' for i in IDS] + [P / w / i / v / f'{n}.json' for w in ('paper/gdp_note', 'regrade/gdp') for i in IDS for v in VS[1:] for n in FN] + [P / 'fix/gdp' / n for n in os.listdir(P / 'fix/gdp')] + [P / f'gdp/r/{i}/side3_human_{v}_{k}.json' for i in IDS for v in VS[1:] for k in (1, 2, 3)] + [f for f in (P / 'time/hours').glob('[0-9]*.json')]
with ThreadPoolExecutor(32) as ex: FILE = {f: json.loads(t) for f, t in ex.map(text, set(want)) if t}
for f, z in FILE.items():
    if f.parent == P / 'fix/gdp': FIXES[f.name.split('.')[0]].append(z)
G = {}; hours = {}
for i in IDS:
    hours[i] = med(x['hours'] for x in FILE[P / f'time/hours/{i}.json']['votes'])
    for v in ('human', 'real', 'op45', 'op47'):
        # people's work comes without a message. The AI's pieces count as they were graded with its message at hand: nine of the requests for the paper (gdp_note), the others afterwards (regrade/gdp)
        q = next((x for x in (P / 'paper/gdp_note' / i / v, P / 'regrade/gdp' / i / v) if v != 'human' and x / 'c.json' in FILE), None) if v != 'human' else P / f'gdp/r/{i}/human/g3'
        if q is None or q / 'c.json' not in FILE: continue
        c = FILE[q / 'c.json']; B_ = [x['what'] for x in c['mistakes'] if x['matters']]; V = FILE[P / f'time/gdp/{i}.human.json']['votes'] if v == 'human' else [FILE[q / f't{n}.json'] for n in (1, 2, 3)]; hh = hours[i]; left = sorted(0 if x['left'] == 'nothing' else 60 * hh if x['left'] == 'start again' else min(60 * hh, sum(y['minutes'] for y in x['todo'])) for x in V)[1]
        if left == 0 and B_:
            F = [z['votes'] for z in FIXES[i] if z['mistakes'] == B_]; assert F, (i, v); left = sorted(min(60 * hh, sum(x['minutes'] for x in w['fixes'])) for w in F[0])[1]
        G.setdefault(v, {})[i] = dict(left=left, matter=len(B_), kinds={x['kind'] for x in c['mistakes'] if x['matters']})
hu, ai = G['human'], G['real']; both = [i for i in ai if i in hu]; A, Z = [ai[i] for i in both], [hu[i] for i in both]
say('method', f'the same graders went over {len(hu)} pieces by professionals'); say('method', f'About {up(av(hu.values(), "left"))} minutes of work were left in the average piece, and {pc(free(hu.values()), len(hu))} of them needed no human effort. The testers confirmed {up(av(hu.values(), "matter"), 1)} mistakes that matter per piece')
say('method', f'The AI on this map finished {len(ai)} of the {len(hu)} requests'); say('method', f'the professionals’ average piece has {up(av(Z, "left"))} minutes of work left and {up(av(Z, "matter"), 1)} mistakes that matter')
say('findings', f'{pc(free(Z), len(Z))} of them needed no more human effort, and the average one had {up(av(Z, "left"))} minutes of work left'); say('findings', f'Of the AI’s attempts at the same requests, {pc(free(A), len(A))} needed none, and {up(av(A, "left"))} minutes were left on average')
CODE = {v['title']: c for c, v in T['occ'].items()} | {'Buyers and Purchasing Agents': '13-1023.00'}; GO = {str(x['id']): CODE[x['occ']] for x in json.load(open(P / 'code/gdpval.json'))}; SJ = {GO[i] for i in both}; D = [r for i, r in E.items() if JOB[i] in SJ]; print('everyday assignments for the jobs of these requests:', len(D), 'tasks,', len(SJ), 'jobs')
say('findings', f'Of our own everyday assignments for the same {len(SJ)} jobs, {pc(free(D), len(D))} needed none after one try'); say('method', f'of the {len(both)} that professionals wrote for the GDPval study, {pc(free(A), len(A))} needed no human effort after one try, against {pc(free(D), len(D))} of our everyday assignments for the same {len(SJ)} jobs')
say('findings', f'On the GDPval requests the AI averages {up(av(A, "matter"), 1)}, and the professionals {up(av(Z, "matter"), 1)}')
say('findings', f'In {pc(sum(r["matter"] == 0 for r in L["e"]), len(E))} of the everyday tasks there was none'); say('findings', f'An everyday task has {up(av(L["e"], "matter"), 1)} mistakes that matter, on average')
for n, D in (('AI', A), ('professionals', Z)): c = collections.Counter(band(r['left']) for r in D); print(n, 'bars of time', [up(100 * c[j] / len(D), 1) for j in range(5)]); c = collections.Counter(0 if r['matter'] == 0 else 1 if r['matter'] == 1 else 2 if r['matter'] <= 3 else 3 if r['matter'] <= 6 else 4 for r in D); print(n, 'bars of mistakes', [up(100 * c[j] / len(D), 1) for j in range(5)])
kh = collections.Counter(q for r in Z for q in r['kinds'])
for q, name in KN:
    key = next((x for x in kinds['e'] if x.startswith(q) or q in x), q); say('findings', f'{name} {pc(kinds["e"][key], len(X["e"]))} {pc(kinds["h"][key], len(X["h"]))} {pc(kh[key], len(Z))}')
HV = [med(x['hours'] for x in z['votes']) for f, z in FILE.items() if f.parent == P / 'time/hours']; say('method', f'the same agents estimated the {len(HV)} public requests'); say('method', f'The middle request takes {med(HV):g} hours by both counts. The average is {up(mean(HV), 1)} hours by our estimate')
# two unlabeled pieces side by side: each of three graders says which would serve the person better, on five steps
for v, name in (('real', 'The AI on this map'), ('op47', 'Claude Opus 4.7'), ('op45', 'Claude Opus 4.5')):
    n = w = 0
    for i in IDS:
        q = []
        for k in (1, 2, 3):
            f = P / f'gdp/r/{i}/side3_human_{v}_{k}.json'
            if f in FILE: x = FILE[f]; s = dict(zip(('A clearly', 'A slightly', 'equal', 'B slightly', 'B clearly'), (2, 1, 0, -1, -2)))[x['prefer']]; q.append(s if x['A'] == v else -s)
        if len(q) == 3: n += 1; w += sorted(q)[1] >= 0
    say('findings', f'{name} {n} pairs AI as good or better: graders here {pc(w, n)}'); print(f'  {name}: {n} pairs, {w}')

print('\nfamilies, kinds of work, schooling, pay')
def groups(key, D, names=None):
    Q = collections.defaultdict(list)
    for i, r in D.items():
        if key(i) is not None: Q[key(i)].append(r)
    return Q
for f, D in groups(FAM.get, E).items(): say('findings', f'{f} {up(av(D, "left"))} min {len(D)} tasks', f'{f} {up(av(D, "left"))} min {len(D):,} tasks')
two_ = {f: [(E[i]['saved'], H[i]['saved']) for i in B if FAM[i] == f] for f in set(FAM.values())}
for f, q in two_.items():
    if q: x, y = mean(v[0] for v in q), mean(v[1] for v in q); g = lambda v: up(v, 1) if v < 9.95 and up(v, 1)[-1] != '0' else up(v); say('findings', f'{f} {g(x)} {g(y)} ')
KL = {x['onet_task_id']: x['everyday_kind_of_work'] for x in TASKS}; KS = {'records and forms': 'Logs, registers, filings, ledgers', 'calculation and analysis': 'Estimates, forecasts, engineering and statistics', 'reviews and decisions': 'Inspections, grading, diagnoses, choosing a supplier', 'plans and schedules': 'Rosters, routes, work and lesson plans, orders', 'software and data': 'Programs, databases, queries, machine programs', 'writing': 'Articles, briefs, letters, guides, translations', 'drawing and design': 'Plans, artwork, layouts, maps, music'}
for f, D in groups(lambda i: KL.get(i) or None, E).items(): say('findings', f'{f.capitalize()} {KS.get(f, "?")} {up(av(D, "left"))} min {len(D):,} tasks')
occ = T['occ'] if isinstance(T, dict) else {}; M = json.load(open('/home/study/v/data/map.json')); J = {j['c']: j for j in M['jobs']}
Zs = groups(lambda i: (lambda z: 0 if z and z <= 2 else 1 if z == 3 else 2 if z == 4 else 3 if z == 5 else None)(J[JOB[i]].get('z')), E)
for q, n in zip((0, 1, 2, 3), ('High school or some training', 'Vocational or associate degree', 'Bachelor’s degree', 'Graduate degree')): say('findings', f'{n} {up(av(Zs[q], "left"))} min {len(Zs[q]):,} tasks')
Ws = groups(lambda i: (lambda w: None if not w else 0 if w < 45e3 else 1 if w < 65e3 else 2 if w < 95e3 else 3)(J[JOB[i]].get('w')), E)
for q, n in zip((0, 1, 2, 3), ('Under $45,000', '$45,000 to $65,000', '$65,000 to $95,000', 'Over $95,000')): say('findings', f'{n} {up(av(Ws[q], "left"))} min {len(Ws[q]):,} tasks')
def rank(x):
    o = sorted(range(len(x)), key=x.__getitem__); r = [0] * len(x); k = 0
    while k < len(o):
        m = k
        while m + 1 < len(o) and x[o[m + 1]] == x[o[k]]: m += 1
        for q in range(k, m + 1): r[o[q]] = (k + m) / 2
        k = m + 1
    return r
def rho(p): x, y = map(rank, (map(list, zip(*p)))); return st.correlation(x, y)
rz, rw = (rho([(J[JOB[i]][q], r['left']) for i, r in E.items() if J[JOB[i]].get(q)]) for q in 'zw'); say('findings', f'rank correlations of {up(rz, 2)} and {up(rw, 2)} with the minutes left for a person')

print('\nother studies')
XT = {r['id']: r for r in csv.DictReader(open(P / 'paper/analysis/ext/externals.csv'))}; K = final
hop = lambda i: XT[i]['human_exposure_agg'][1:2] if XT[i]['human_exposure_agg'] else None; gpt = lambda i: XT[i]['gpt4_exposure'][1:2] if XT[i]['gpt4_exposure'] else None; cls = collections.defaultdict(list)
for i in XT: cls[K[int(i)]].append(hop(i) in ('1', '2'))  # of all tasks of the class, with the few that have no prediction
say('findings', f'People expected it for {pc(sum(cls["computer"]), len(cls["computer"]))} of the computer tasks, {pc(sum(cls["part"]), len(cls["part"]))} of the partly computer tasks and {pc(sum(cls["not"]), len(cls["not"]))} of the others')
for f in (hop, gpt):
    q = groups(lambda i: None if f(i) is None else f(i) in ('1', '2'), E); say('findings', f'Expected {up(av(q[True], "left"))} min {len(q[True]):,} tasks Not expected {up(av(q[False], "left"))} min {len(q[False]):,} tasks')
num = lambda v: float(v) if v not in ('', None) else 0.; use = {i: num(x['web_n']) + num(x['api_n']) for i, x in XT.items()}; comp = [i for i in XT if K[int(i)] == 'computer']; say('findings', f'{pc(sum(use[i] > 0 for i in comp), len(comp))} of the computer tasks came up often enough to be listed')
q = groups(lambda i: 2 if use[i] >= 100 else 1 if use[i] > 0 else 0, E); say('findings', f'Of the {len(q[0]):,} tasks tried here that are not listed, {pc(free(q[0]), len(q[0]))} needed no human effort'); say('findings', f'100 conversations or more {up(av(q[2], "left"))} min {len(q[2]):,} tasks 15 to 99 {up(av(q[1], "left"))} min {len(q[1]):,} tasks Not listed {up(av(q[0], "left"))} min {len(q[0]):,} tasks')
miss = sum(hop(i) is None for i in XT); say('method', f'For {miss} new tasks there is no prediction')

print('\ninside one job')
Q = groups(JOB.get, E); n, k = len(E), free(L['e']); s1 = s2 = c = 0
for v in Q.values():
    f = free(v)
    if len(v) > 1 and f: s1 += f * (f - 1) / (len(v) - 1); s2 += f * (k - f) / (n - len(v)); c += f
say('findings', f'{pc(s1, c)} of the time, that one needed none either. For a task from a different job it is {pc(s2, c)}')
sh = collections.defaultdict(list); [sh[x.get('onet_soc_code') or x.get('job_code')].append(K[int(x['onet_task_id'])] == 'computer') for x in TASKS]; say('findings', f'The link is modest (rank correlation {up(rho([(mean(sh[j]), av(v, "left")) for j, v in Q.items()]), 2)}, where 1 would be a perfect match)')

print('\ntests of the graders: work done twice more, in a hurry, or spoiled on purpose')
import io, tarfile
FX = {k: collections.defaultdict(list) for k in 'eh'}
def fixes(k, ids):
    """the minutes for confirmed mistakes, for these tasks"""
    ids = set(map(str, ids)); fs = [P / 'fix' / k / n for n in NAMES[k] if n.split('.')[0] in ids and n.split('.')[0] not in FX[k]]
    with ThreadPoolExecutor(24) as ex:
        for f, t in ex.map(text, fs): FX[k][f.name.split('.')[0]].append(json.loads(t))
NAMES = {k: [n for n in os.listdir(P / 'fix' / k) if n.endswith('.json') and n[0] != '.'] for k in 'eh'}
def tar(f):
    try: b = f.read_bytes()
    except FileNotFoundError: return None
    with tarfile.open(fileobj=io.BytesIO(b)) as t: return json.loads(next(t.extractfile(m).read() for m in t if m.name.endswith('rec.json')))
def minutes(k, i, r, hh=None):
    """a small record's minutes left, by the rule: None if an answer is missing"""
    hh = hh or med(x[0] for x in r['person']); V = sorted(0 if x['left'] == 'nothing' else 60 * hh if x['left'] == 'start again' else min(60 * hh, sum(y[1] for y in x['todo'])) for x in r['time'])[1]; B_ = [x[0] for x in r['mistakes'] if x[1]]
    if V or not B_: return V
    F = [z['votes'] for z in FX[k][str(i)] if z['mistakes'] == B_]
    if F: return sorted(min(60 * hh, sum(x['minutes'] for x in w['fixes'])) for w in F[-1])[1]
    if r.get('fix') and all(len(w) == len(B_) for w in r['fix']): return sorted(min(60 * hh, sum(x[1] for x in w)) for w in r['fix'])[1]
    return None
asked = {k: {str(x) for x in json.loads((P / 'regrade' / n / 'why.json').read_text())} for k, n in (('e', 'everyday'), ('h', 'demanding'))}; RUN_ = dict(e='run2', h='run3')
LATE = {k: {n.rsplit('.', 2)[0]: None for n in os.listdir(P / 'time' / k)} if (P / 'time' / k).exists() else {} for k in 'eh'}; LN = {k: set(os.listdir(P / 'time' / k)) for k in 'eh'}
def late(k, i, r, name='real'):
    """early tasks were asked about time afterwards"""
    g = lambda n: json.loads((P / 'time' / k / f'{i}.{n}.json').read_text())['votes'] if f'{i}.{n}.json' in LN[k] else None
    if not r.get('person') and g('hours'): r['person'] = [[x['hours'], x['why']] for x in g('hours')]
    for n in range(3):
        f = P / 'time' / ('redo' if k == 'e' else 'redo_h') / f'{i}.{n}.json'
        if i in REDO[k] and f.exists(): r['person'][n] = [json.loads(f.read_text())['hours'], '']
    if not r.get('time') and g(name): r['time'] = [dict(left=x['left'], todo=[[y['what'], y['minutes']] for y in x['todo']]) for x in g(name)]
    for n, t in (r.get('twins') or {}).items():
        if 'time' not in t and g(n): t['time'] = [dict(left=x['left'], todo=[[y['what'], y['minutes']] for y in x['todo']]) for x in g(n)]
    return r
REDO = {k: {n.split('.')[0] for n in os.listdir(d)} if (d := P / 'time' / ('redo' if k == 'e' else 'redo_h')).exists() else set() for k in 'eh'}
def first(k, i):
    """the task as it was graded without the message, or its only grading"""
    return late(k, i, tar(P / RUN_[k] / 's_nomsg' / f'{i}.tar') or tar(P / RUN_[k] / 's' / f'{i}.tar'))
rep = P / 'paper/repeats'; ids = sorted(n[:-4] for n in os.listdir(rep / 'again/s') if n[0].isdigit() and (rep / 'new/s' / n).exists()); fixes('e', ids)
with ThreadPoolExecutor(16) as ex: RP = {a: dict(zip(ids, ex.map(lambda i: tar(rep / a / 's' / f'{i}.tar'), ids))) for a in ('again', 'new')}; ONE = dict(zip(ids, ex.map(lambda i: late('e', i, tar(P / 'run2/s' / f'{i}.tar')) if i in asked['e'] else first('e', i), ids)))
gone = lambda r: sorted(x['left'] != 'nothing' and (x['left'] == 'start again' or sum(y[1] for y in x['todo']) > 0) for x in r['time'])[1] == 0 and not any(x[1] for x in r['mistakes'])  # nothing left by the middle judge, and no confirmed mistake that matters
F3 = [[gone(r) for r in (ONE[i], RP['again'][i], RP['new'][i])] for i in ids]; n = len(F3); print(n, 'tasks done twice more'); q_ = mean(x for v in F3 for x in (v[0], v[2])); print('  no effort needed', [up(100 * mean(v[j] for v in F3), 2) for j in range(3)])
say('method', f'{n} tasks drawn at random were done twice more. When another agent did the same assignment, the answer to whether any human effort was needed was the same for {pc(sum(v[0] == v[1] for v in F3), n)} of them. With a newly written assignment for the same task it was the same for {pc(sum(v[0] == v[2] for v in F3), n)}. Answers dealt out at random would agree for {up(100 * (q_ ** 2 + (1 - q_) ** 2))}%')
TW = []
for k in 'eh':
    d = pathlib.Path('/home/study/rec') / k
    def has(i):
        t = (d / i / 'rec.json').read_text(); return i if '"twins"' in t and json.loads(t).get('twins') else None
    with ThreadPoolExecutor(8) as ex: tw = [i for i in ex.map(has, sorted(x for x in os.listdir(d) if x.isdigit())) if i and i not in asked[k]]
    fixes(k, tw)
    with ThreadPoolExecutor(16) as ex: FR = dict(zip(tw, ex.map(lambda i: first(k, i), tw)))
    for i in tw:
        r = FR[i]; hh = med(x[0] for x in r['person']); v = dict(real=(minutes(k, i, r), sum(x[1] for x in r['mistakes'])))
        for n_, t in (r.get('twins') or {}).items():
            if t.get('time'): v[n_] = (minutes(k, i, t, hh), sum(x[1] for x in t['mistakes']))
        if v['real'][0] is not None: TW.append((k, i, {a: b for a, b in v.items() if b[0] is not None}))
print(len(TW), 'assignments with versions', collections.Counter(a for *_, v in TW for a in v))
for w_, s_ in (('weak', 'the careful version came out ahead of the hurried one in {} of {} assignments, behind it in {} and level with it in {}'), ('doctored', 'It came out ahead of the spoiled one in {} of {}')):
    Q_ = [v for *_, v in TW if w_ in v]; a_ = sum(v['real'] < v[w_] for v in Q_); b_ = sum(v['real'] > v[w_] for v in Q_); say('method', s_.format(a_, len(Q_), b_, len(Q_) - a_ - b_)); print('  ', w_, 'ahead', a_, 'behind', b_, 'of', len(Q_), '; passed', sum(v[w_][0] == 0 for v in Q_))
Q_ = [v for *_, v in TW if 'weak' in v and 'doctored' in v]
for w_, s_ in (('real', 'Done carefully'), ('weak', 'Done in a hurry'), ('doctored', 'Spoiled on purpose')): say('method', f'{s_} {up(mean(v[w_][0] for v in Q_))} minutes left for a person {up(mean(v[w_][1] for v in Q_), 1)} mistakes that matter')

print('\nthe judges among themselves')
def three(k, i, r, hh): return [0 if x[0] == 'nothing' else 60 * hh if x[0] == 'start again' else min(60 * hh, sum(x[1])) for x in r]
V3 = []
for k in 'eh':
    for l_ in (HERE / f'raw_{k}.jsonl').read_text().splitlines():
        r = json.loads(l_)
        if r['id'] in R[k] and not r.get('err') and all(r['time']): V3.append((k, r['id'], three(k, r['id'], r['time'], R[k][r['id']]['hours'])))
V3 = list({(k, i): v for k, i, v in V3}.values()); lo = min(rho([(v[a], v[b]) for v in V3]) for a, b in itertools.combinations(range(3), 2)); say('method', f'for any two of them the rank correlation of their minutes is {math.floor(100 * lo + 1e-9) / 100:.2f} or higher'); print('  lowest', round(lo, 4), 'from', len(V3))
print(f'\n{good} sentences say the same, {bad} differ')
