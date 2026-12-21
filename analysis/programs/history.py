"""Numbers for the section on how the grading changed: methods 1 and 2 on GDPval, the first (demanding) run, and the sorting of statements.
usage: history.py <folder with the sort codes unpacked> <out.json>     reads only results of methods 1 and 2 (seen before the plan was locked) and nothing of method 3"""
import json, pathlib, sys, collections, statistics as st, csv, math, random
SORT, OUT = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]); P = pathlib.Path('/mnt/shared'); R = P / 'gdp/r'; J = ('claude-opus-5-5', 'claude-sonnet-5-5', 'claude-opus-5-6'); SEV = ['fatal', 'serious', 'minor', 'trivial']; H = {}
rd = lambda f: json.loads(f.read_text())
ids = sorted(d.name for d in R.iterdir() if d.name.isdigit())
def wilson(k, n, z=1.96): p = k / n; d = 1 + z * z / n; c = p + z * z / 2 / n; h = z * math.sqrt(p * (1 - p) / n + z * z / 4 / n / n); return [(c - h) / d, (c + h) / d]
# ---- sorting
L = lambda c: {x['id']: x for f in (SORT / c).glob('*.json') for x in json.load(open(f))}
A, B, C = L('A'), L('B'), L('C'); n = len(A); ag = sum(A[i]['class'] == B[i]['class'] for i in A); pa, pb = (collections.Counter(x[i]['class'] for i in A) for x in (A, B)); pe = sum(pa[c] * pb[c] for c in pa) / n / n; po2 = sum((A[i]['class'] == 'computer') == (B[i]['class'] == 'computer') for i in A) / n; q1, q2 = pa['computer'] / n, pb['computer'] / n; pe2 = q1 * q2 + (1 - q1) * (1 - q2)
H['sort'] = dict(n=n, agree=ag / n, kappa=(ag / n - pe) / (1 - pe), disagree=n - ag, kappa_computer=(po2 - pe2) / (1 - pe2), third_with_a=sum(C[i]['class'] == A[i]['class'] for i in C), third_with_b=sum(C[i]['class'] == B[i]['class'] for i in C))
# ---- method 1 on GDPval: minutes to fix (the panel's rule: middle of the judges' totals, or the sum of the middle minutes of the faults that must be fixed, whichever is less)
def fix(f):
    V = [x for m, x in rd(f)['votes'].items() if m in J]
    if len(V) < 3: return None
    k = len(V[0]['faults']); sev = [sorted(SEV.index(v['faults'][j]['severity']) for v in V)[1] for j in range(k)]; mins = [st.median(v['faults'][j]['minutes'] for v in V) for j in range(k)]; must = [m for s, m in zip(sev, mins) if s < 2]
    return min(st.median(v['total'] for v in V), sum(must)) if must else 0
M1 = {v: {i: t for i in ids if (R / i / v / 'p.json').exists() and (t := fix(R / i / v / 'p.json')) is not None} for v in ('human', 'real')}; both = [i for i in M1['human'] if i in M1['real']]
H['m1_minutes'] = {v: dict(n=len(x), median=st.median(x.values()), mean=st.mean(x.values()), over60=sum(t >= 60 for t in x.values()) / len(x)) for v, x in M1.items()}; H['m1_pairs'] = dict(n=len(both), human_more=sum(M1['human'][i] > M1['real'][i] for i in both), same=sum(M1['human'][i] == M1['real'][i] for i in both))
# ---- side by side, three judges who do not know which is which
val = {'clearly': 2, 'slightly': 1}; H['side'] = {}
for v in ('real', 'op45', 'op47'):
    per = collections.defaultdict(list); S = []
    for i in ids:
        xs = []
        for m in J:
            f = R / i / f'side_human_{v}_{m}.json'
            if not f.exists(): continue
            d = rd(f); p = d['prefer']; s = 0 if p == 'equal' else (1 if p[0] == 'A' else -1) * val[p.split()[1]]; s *= 1 if d['A'] == v else -1; per[m].append(s); xs.append(s)
        if len(xs) == 3: S.append(sorted(xs)[1])
    H['side'][v] = dict(n=len(S), ai_preferred=sum(s > 0 for s in S), share=sum(s > 0 for s in S) / len(S), share_or_tie=sum(s >= 0 for s in S) / len(S), ci=wilson(sum(s > 0 for s in S), len(S)), by_judge={m: dict(n=len(x), share=sum(s > 0 for s in x) / len(x)) for m, x in per.items()})
# ---- method 2 on GDPval: how many of 100 professionals would do better, after a quick look
H['m2'] = {}
for v in ('human', 'real', 'op45', 'op47'):
    for m in J:
        x = {i: rd(R / i / v / f'j_{m}.json') for i in ids if (R / i / v / f'j_{m}.json').exists()}
        if len(x) > 20: H['m2'].setdefault(v, {})[m] = dict(n=len(x), better=st.mean(y['better'] for y in x.values()), secs=st.median([y['secs'] for y in x.values() if 'secs' in y] or [0]), grade4=sum(y['grade'] >= 4 for y in x.values()) / len(x))
c = [i for i in ids if all((R / i / 'real' / f'j_{m}.json').exists() for m in J)]; H['m2_same_pieces'] = dict(n=len(c), **{m: st.mean(rd(R / i / 'real' / f'j_{m}.json')['better'] for i in c) for m in J})
# ---- the first run: demanding assignments, method 1
T = [r for r in csv.DictReader(open(P / 'results/tasks.csv', encoding='utf-8-sig')) if r['tried'] == 'yes']; m = [float(r['minutes_to_fix']) for r in T]; g = collections.defaultdict(list); [g[r['kind_of_work']].append(float(r['minutes_to_fix'])) for r in T]; hrs = [float(r['estimated_person_hours']) for r in T if r['estimated_person_hours']]
def eta(key):
    rk = {}; s = sorted(m); N = len(m)
    for x in set(m): a = [k for k, y in enumerate(s) if y == x]; rk[x] = st.mean(a)
    y = [rk[float(r['minutes_to_fix'])] for r in T]; mu = st.mean(y); G = collections.defaultdict(list); [G[r[key]].append(z) for r, z in zip(T, y)]; return sum(len(x) * (st.mean(x) - mu) ** 2 for x in G.values()) / sum((z - mu) ** 2 for z in y)
H['run1'] = dict(n=len(T), jobs=len({r['onet_soc_code'] for r in T}), median_minutes=st.median(m), under30=sum(x < 30 for x in m) / len(m), over240=sum(x >= 240 for x in m) / len(m), fatal=sum(r['fatal_flaw'] == 'yes' for r in T) / len(T), median_hours=st.median(hrs), by_kind={k: dict(n=len(x), median=st.median(x)) for k, x in sorted(g.items(), key=lambda z: st.median(z[1]))}, eta_family=eta('job_family'), eta_kind=eta('kind_of_work'), ai_minutes=st.median(float(r['ai_minutes']) for r in T if r['ai_minutes']))
OUT.write_text(json.dumps(H, indent=1)); print(json.dumps(H, indent=1)[:6500])
