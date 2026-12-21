"""Second count of the everyday results with the AI's message, with code of its own: our gradings straight from the archives, all other answers straight from the files. Compares with ranges.json, all_tasks.csv and changes.json.
usage: check_everyday.py <home> [rehearsal | before]      rehearsal = the first answers dressed as the new ones, so our gradings are the first ones too; before = before the second gradings were moved into run2/t"""
import csv, hashlib, io, json, pathlib, statistics as st, subprocess, sys, tarfile
from concurrent.futures import ThreadPoolExecutor
P = pathlib.Path('/mnt/shared'); M = P/'outside'; D = pathlib.Path(sys.argv[1]); REH = sys.argv[2:3] == ['rehearsal']; BEFORE = sys.argv[2:3] == ['before']; bad = []
def rd(f):
    try: return json.loads(pathlib.Path(f).read_text())
    except FileNotFoundError: return None
def tar(i, new):
    """our grading of an everyday task: new = the one with the message, else the first one"""
    c = [P/f'{d}/{i}.tar.zst' for d in ['regrade/everyday_all/t', 'regrade/check/t'] * BEFORE + ['run2/t']] if new and not REH else [P/f'run2/t_nomsg/{i}.tar.zst', P/f'run2/t/{i}.tar.zst']; f = next(x for x in c if x.exists())
    b = subprocess.run(['zstd', '-dc', str(f)], capture_output=True, check=True).stdout; o = {}
    with tarfile.open(fileobj=io.BytesIO(b)) as t:
        for m in t.getmembers():
            n = m.name.split('/', 1)[-1]
            if m.isfile() and n.startswith(('real/g3/', 'a/hours/')): o[n] = t.extractfile(m).read().decode()
    msg = 'message' in o['real/g3/clean']
    if msg != (new and not REH): return None
    g = lambda n: json.loads(o[n]) if n in o else None; hrs = [g(f'a/hours/{k}.json') for k in (1, 2, 3)]; T = [g(f'real/g3/t{k}.json') for k in (1, 2, 3)]
    if not all(hrs): hrs = rd(P/f'time/e/{i}.hours.json')['votes']
    if not all(T): assert not new or REH, i; T = rd(P/f'time/e/{i}.real.json')['votes']
    return dict(c=g('real/g3/c.json'), t=T, h=st.median(x['hours'] for x in hrs), b=st.median(g(f'real/g3/j{k}.json')['better'] for k in (1, 2, 3)), i1=g('real/g3/i1.json'), i2=g('real/g3/i2.json'))
def mins(x, h): return 0 if x['left'] == 'nothing' else h*60 if x['left'] == 'start again' else min(h*60, sum(t['minutes'] for t in x['todo']))
nbig = lambda c: sum(1 for m in c['mistakes'] if m['matters']); key = lambda c: hashlib.sha1(json.dumps([m['what'] for m in c['mistakes'] if m['matters']], ensure_ascii=False).encode()).hexdigest()[:8]; fixm = lambda v: sum(f['minutes'] for f in v['fixes'])
FIRST = rd(M/'demanding/everyday_first_gradings.json')
def lev(new):
    home, s, ref, plan, q = (D, 'everyday_msg', 'neutral', 'inspect', 'quick') if new else (M, 'everyday', 'referee', 'onejob_scratch', 'onejob'); U = rd(home/f'plans/{plan}.json')['units']; N = {u['task']: u for u in rd(home/ref/'plan.json')['units']}; J = {u['task']: u['judges'] for u in rd(home/f'plans/{q}.json')['units']}
    def one(u):
        i = u['task']; n = N.get(i); a = tar(i, new); lf = home/ref/'left'/s/str(i)
        if not a: return None
        r = rd(home/ref/'answers'/n['referee']/s/str(i)/'real/referee/c.json') if n else None; L = rd(home/ref/'reports'/s/f'{i}.json') or rd(home/'pooled'/s/str(i)/'c.json'); t = [rd(lf/f't{k}.json') for k in (1, 2, 3)]; f = [rd(lf/f'f{k}.json') for k in (1, 2, 3)]; k = f"{i}.{key(a['c'])}.json"; mine = rd(P/'fix/e'/k) or rd(D/'fix/e'/k) or rd(M/'demanding/fix/e'/k); Q = []
        for j in J[i]:
            x, h = rd(home/'votes'/j/s/str(i)/'real/time/t1.json'), rd(home/'votes'/j/s/str(i)/'a/hours/h1.json')
            if x and h: Q.append((j, x, h['hours']))
        TH = {j: sorted(m['what'] for k in ('i1', 'i2') for m in rd(home/'votes'/j/s/str(i)/f'real/chain/{k}.json')['mistakes']) for j in u['judges']} if r else {}
        return dict(i=i, a=a, r=r, L=L, t=t, f=f, j1=rd(lf/'j1.json'), Q=Q, mine=mine, TH=TH)
    with ThreadPoolExecutor(12) as ex: X = list(ex.map(one, U))
    last = max([k for k, x in enumerate(X) if x and x['r']], default=-1); print('with the message' if new else 'files alone', ':', sum(x is None for x in X), 'of', len(X), 'without our grading; ruled up to place', last + 1); return [x for x in X[:last + 1] if x]
def stats(X):
    rows = []
    for x in X:
        a = x['a']; h = a['h']; m = st.median(mins(v, h) for v in a['t']); o = dict(none=m == 0, big=nbig(a['c']), min=m, better=a['b']); o['rmin'] = min(h*60, st.median(map(fixm, x['mine']['votes']))) if m == 0 and o['big'] and x['mine'] else None if m == 0 and o['big'] else m
        if x['L'] is None: continue
        if not x['L']['reports']: n = dict(o)
        elif x['r'] and all(x['t']): m = st.median(mins(v, h) for v in x['t']); n = dict(none=m == 0, big=nbig(x['r']), min=m, better=x['j1']['better']); n['rmin'] = (min(h*60, st.median(map(fixm, x['f']))) if all(x['f']) else None) if m == 0 and n['big'] else m
        else: continue
        rows.append((x['i'], h, o, n, x))
    avg = lambda f: round(100*sum(map(f, rows))/len(rows), 2); num = lambda f: round(st.mean(map(f, rows)), 2); out = dict(tasks=len(rows))
    for nme, k in (('ours', 2), ('neutral', 3)):
        out[nme] = dict(rule=avg(lambda r: r[k]['none'] and not r[k]['big']), none=avg(lambda r: r[k]['none']), clean=avg(lambda r: not r[k]['big']), mistakes=num(lambda r: r[k]['big']), saved=num(lambda r: 100*(1-r[k]['min']/60/r[1])), better=num(lambda r: r[k]['better'])); V = [100*(1-r[k]['rmin']/60/r[1]) for r in rows if r[k]['rmin'] is not None]; out[nme]['saved_rule'] = (round(st.mean(V), 2) if V else None, len(V))
    Z = [r for r in rows if len(r[4]['Q']) == 2]
    if Z: out['outside'] = dict(n=len(Z), rule=round(100*st.mean(st.mean(q[1]['left'] == 'nothing' and not r[2]['big'] for q in r[4]['Q']) for r in Z), 2), none=round(100*st.mean(st.mean(q[1]['left'] == 'nothing' for q in r[4]['Q']) for r in Z), 2), saved=round(st.mean(st.mean(100*(1-mins(q[1], q[2])/60/q[2]) for q in r[4]['Q']) for r in Z), 2))
    C = {}
    for r in rows:
        x = r[4]
        if not x['r']: continue
        assert len(x['L']['reports']) == len(x['r']['rulings'])
        for p, g in zip(x['L']['reports'], x['r']['rulings']): k = ('ours' if p['by'] == 'ours' else 'outside', p['matters']); C.setdefault(k, [0, 0]); C[k][0] += g['real']; C[k][1] += 1
        own = [m['what'] for v in (x['a']['i1'], x['a']['i2']) for m in v['mistakes']]; assert sorted(own) == sorted(p['what'] for p in x['L']['reports'] if p['by'] == 'ours'), ('our reports differ', x['i'])
        for j, th in x['TH'].items(): assert th == sorted(p['what'] for p in x['L']['reports'] if p['by'] == j), ('their reports differ', x['i'], j)
    out['confirmed'] = {f"{a} {'matters' if b else 'slip'}": (n, round(100*k/n, 1)) for (a, b), (k, n) in C.items()}; return out
def same(a, b, w, tol=.011):
    if a is None or b is None or abs(a-b) > tol: bad.append((w, a, b)); print('DIFFERENT', w, a, b)
def whole():
    B = rd(M/'demanding/everyday_first_mistakes.json')['tasks']; T2 = {int(r['task']): r for r in csv.DictReader(open(M/'two_judges.csv', encoding='utf-8'))}; ids = sorted(T2)
    with ThreadPoolExecutor(16) as ex: G = dict(zip(ids, ex.map(lambda i: tar(i, True), ids)))
    miss = [i for i in ids if not G[i]]; have = [i for i in ids if G[i]]; g = {i: (nbig(G[i]['c']), st.median(mins(v, G[i]['h']) for v in G[i]['t']) == 0) for i in have}; clean = [i for i in have if not g[i][0]]; S = {u['task']: u['judges'] for n in ('quick', 'open') for u in rd(D/f'plans/{n}.json')['units']}
    def ask(i): return [rd(D/'votes'/j/'everyday_msg'/str(i)/'real/time/t1.json') for j in S.get(i, [])]
    with ThreadPoolExecutor(16) as ex: V = {i: [x['left'] == 'nothing' for x in v] for i, v in zip(clean, ex.map(ask, clean)) if len(v) == 2 and all(v)}
    us = {i: float(g[i][1] and not g[i][0]) for i in have}; them = {i: 0. if g[i][0] else st.mean(V[i]) if i in V else None for i in have}; mean = lambda v: round(100*sum(v)/len(v), 2)
    o = dict(tasks=len(have), clean=len(clean), answered=len(V), ours=mean(us.values()), outside=round(100*len(clean)/len(have)*st.mean(st.mean(v) for v in V.values()), 2), both=sum(map(all, V.values())), one=sum(sum(v) == 1 for v in V.values()), none=mean([g[i][1] for i in have]), mistakes=round(st.mean(g[i][0] for i in have), 2))
    old = {i: (float(not B[str(i)] and int(T2[i]['our_votes_nothing_left']) >= 2), 0. if B[str(i)] else sum(T2[i][f'outside_{k}_left'] == 'nothing' for k in (1, 2))/2) for i in have}; o['change_ours'] = mean([us[i]-old[i][0] for i in have]); U = [i for i in have if them[i] is not None]; o['change_outside'] = mean([them[i]-old[i][1] for i in U]); print(o, 'missing', len(miss)); R = rd(D/'ranges.json')['first_round']; C = rd(D/'changes.json')
    for k, v in dict(tasks=R['tasks'], clean=R['no_mistake_that_matters'], answered=R['open_answered'], ours=R['ours']['mean'], outside=R['outside']['mean'], both=R['among_the_open']['both'], one=R['among_the_open']['one'], none=R['our_other_numbers']['none']['mean'], mistakes=R['our_other_numbers']['mistakes']['mean'], change_ours=C['ours']['mean'], change_outside=C['outside']['mean']).items(): same(o[k], v, 'all tasks: ' + k)
    A = {int(r['task']): r for r in csv.DictReader(open(D/'all_tasks.csv', encoding='utf-8'))}; w = [i for i in have if i not in A or float(A[i]['no_human_effort_ours']) != us[i] or (them[i] is not None and abs(float(A[i]['no_human_effort_outside'])-them[i]) > 1e-9) or int(A[i]['our_mistakes_that_matter']) != g[i][0]]; print('rows of all_tasks.csv that differ:', w); bad.extend(w)
    f1 = [i for i in ids if str(i) in FIRST and nbig(FIRST[str(i)]['ours']['c']) != B[str(i)]]; print('first gradings that differ from the kept ones:', f1)
R = rd(D/'ranges.json')
for new, name in ((True, 'with_message'), (False, 'files_alone')):
    o = stats(lev(new)); print(name, json.dumps(o)); q = R[name]['ruled']; same(o['tasks'], q['tasks'], name + ' tasks')
    for s in ('ours', 'neutral', 'outside'):
        for k, v in o.get(s, {}).items():
            if k == 'n': same(v, q[s]['rule']['n'], f'{name} {s} n')
            elif k == 'saved_rule': same(v[0], q[s][k]['mean'], f'{name} {s} {k}'); same(v[1], q[s][k]['n'], f'{name} {s} {k} n')
            else: same(v, q[s][k]['mean'], f'{name} {s} {k}')
    for k, v in o['confirmed'].items(): a, b = k.split(); z = q['reports'][f"{a}, {'said to matter' if b == 'matters' else 'said to be a slip'}, confirmed by the neutral judge"]; same(v[0], z['reports'], name + k + ' n'); same(v[1], z['percent'], name + k, .06)
whole(); print('problems:', len(bad))
