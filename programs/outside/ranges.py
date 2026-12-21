"""The range for "no human effort needed", from strict to lenient graders, on demanding work and on the everyday versions of the same tasks (plan: demanding/plan.md).
The rule (the project's owner, 2026-12-12): nothing is left to do, and no mistake that matters was confirmed.
  high end   our graders: at least two of our three judges leave nothing to do, and our checker confirmed no mistake that matters
  middle     judges from other companies, two drawn at random for each task: the judge leaves nothing to do with our list in hand, and our checker confirmed no mistake that matters
  low end    a neutral judge's list: at least two of our three judges leave nothing to do with that list in hand, and it has no mistake that matters
Time: the minutes a judge leaves; where it leaves nothing although a mistake that matters was confirmed, the minutes our judges need to put that right (judge5.py), as on the map.
usage: OUTSIDE_HOME=/mnt/shared/outside/demanding ranges.py      writes ranges.json, demanding.csv and everyday_same_tasks.csv there (or in the folder RANGES_OUT, to look at a run that is not finished)
       OUTSIDE_HOME=/mnt/shared/outside/everyday_msg ranges.py   the same for everyday work that was judged again with the AI's message: ranges.json, with_message.csv and files_alone.csv (the first time, when no outside judge saw the message)"""
import collections, csv, json, os, pathlib, statistics as st, sys
import numpy as np
from scipy.stats import beta
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import outside as O, pieces as P, report as R, judge5 as J5
T = P.T; OUT = pathlib.Path(os.environ.get('RANGES_OUT') or O.HOME); SEEN = {}; FIX = P.SH / 'fix'; COMPANY = {k: v['company'] for k, v in O.CFG['judges'].items()}; LACK = collections.Counter(); NEED = []
LEVEL = dict(demanding=dict(set='demanding_msg', home=O.HOME, neutral='neutral', fix='h', inspect='inspect', quick='quick'), with_message=dict(set='everyday_msg', home=O.HOME, neutral='neutral', fix='e', inspect='inspect', quick='quick'), everyday=dict(set='everyday', home=O.MAIN, neutral='referee', fix='e', inspect='onejob_scratch', quick='onejob'))
NEW = 'with_message' if (O.HOME / 'plans/quick.json').exists() and json.loads((O.HOME / 'plans/quick.json').read_text())['units'][0]['set'] == 'everyday_msg' else 'demanding'; KEPT = O.MAIN / 'demanding'      # NEW: the level of this home; KEPT: where our first gradings of the everyday tasks are kept
FIRST = json.loads((KEPT / 'everyday_first_gradings.json').read_text())      # our gradings of the everyday versions as yesterday's judges were compared with them; some were graded again since
def look(f):
    """the content of a file, or None. The shared folder answers slowly, so every file is asked for only once, also one that is not there"""
    f = str(f)
    if f not in SEEN: SEEN[f] = R.look(f)
    return SEEN[f]
nothing = lambda V: sum(x['left'] == 'nothing' for x in V) * 2 > len(V)
big = lambda c: sum(bool(m['matters']) for m in c['mistakes'])
texts = lambda c: [m['what'] for m in c['mistakes'] if m['matters']]


def view(V, c, h, fix=None, better=None, need=True):
    """what judges V (three of ours, or one from outside) say with the list c in hand; h = the hours from scratch that count for them; fix = three answers about putting the mistakes right"""
    m = st.median(T.minutes(x, h) for x in V); held = not m and big(c) > 0
    if held and fix is None and need: LACK['minutes for a confirmed mistake'] += 1
    r = min(h * 60, st.median(J5.minutes(v) for v in fix)) if held and fix else None if held else m
    return dict(none=float(nothing(V)), clean=float(not big(c)), rule=float(nothing(V) and not big(c)), mistakes=big(c), slips=len(c['mistakes']) - big(c), minutes=m, minutes_rule=r, hours=h, saved=100 * (1 - m / h / 60), saved_rule=None if r is None else 100 * (1 - r / h / 60), better=better)


def answers(folder, n='123', k='t'): x = [look(folder / f'{k}{i}.json') for i in n]; return x if all(x) else None


def level(name):
    L = LEVEL[name]; U = look(L['home'] / f"plans/{L['inspect']}.json")['units']; Qs = {u['task']: u['judges'] for u in look(L['home'] / f"plans/{L['quick']}.json")['units']}; N = {u['task']: u for u in (look(L['home'] / L['neutral'] / 'plan.json') or {}).get('units', [])}; out = []      # no neutral judge was asked: no plan
    ruling = lambda i: look(L['home'] / L['neutral'] / 'answers' / N[i]['referee'] / L['set'] / str(i) / 'real/referee/c.json') if i in N else None
    def ahead(u):
        """read what belongs to one task, many tasks at a time"""
        i = u['task']; a = L['home'] / L['neutral']; s_ = L['set']; q = L['home'] / 'pooled' / s_ / str(i); n = a / 'left' / s_ / str(i); ruling(i)
        for f in [a / 'reports' / s_ / f'{i}.json', *(q / f'{x}.json' for x in ('c', 't1', 't2', 't3', 'j1')), *(n / f'{x}.json' for x in ('t1', 't2', 't3', 'j1', 'f1')), *(L['home'] / 'votes' / j / s_ / str(i) / x for j in Qs.get(i, []) for x in ('real/time/t1.json', 'a/hours/h1.json'))]: look(f)
    R.many(ahead, U); G = {} if name == 'everyday' else {u['task']: z for u, z in zip(U, R.many(lambda u: P.record(f"{L['set']}/{u['task']}/real"), U)) if z}; last = max([k for k, u in enumerate(U) if ruling(u['task'])], default=-1)
    for k, u in enumerate(U):
        i = u['task']; p = P.Piece(f"{L['set']}/{i}/real"); z = G.get(i); w, t = (dict(c=z['c'], j1=z['j'][0], j2=z['j'][1], j3=z['j'][2]), dict(left=z['t'], hours=z['h'])) if z else ({}, {}) if name != 'everyday' else (FIRST[str(i)]['ours'], FIRST[str(i)]['times'])
        if 'c' not in w or not t.get('left') or not t.get('hours'): LACK[f'{name}: our grading'] += 1; continue
        h = st.median(x['hours'] for x in t['hours']); c = w['c']; f = look(FIX / L['fix'] / f'{i}.{J5.key(texts(c))}.json') or look(O.HOME / 'fix' / L['fix'] / f'{i}.{J5.key(texts(c))}.json') or look(KEPT / 'fix' / L['fix'] / f'{i}.{J5.key(texts(c))}.json'); fx = f and f['votes']
        y = dict(task=i, job=p.job, family=p.occ.get('family') or p.occ.get('group') or '', at=k, reached=k <= last, ours=view(t['left'], c, h, fx, st.median(w[j]['better'] for j in ('j1', 'j2', 'j3'))), quick=[])
        for j in Qs.get(i, []):
            a, b = look(L['home'] / 'votes' / j / L['set'] / str(i) / 'real/time/t1.json'), look(L['home'] / 'votes' / j / L['set'] / str(i) / 'a/hours/h1.json')
            if a and b:
                if a['left'] == 'nothing' and big(c) and not fx: NEED.append((name, i))
                y['quick'].append(dict(view([a], c, b['hours'], fx), judge=j, todo='; '.join(f"{q['what']} ({q['minutes']} min)" for q in a['todo']), why=a['why']))
        rep = look(L['home'] / L['neutral'] / 'reports' / L['set'] / f'{i}.json') or look(L['home'] / 'pooled' / L['set'] / str(i) / 'c.json'); g = ruling(i); q = L['home'] / 'pooled' / L['set'] / str(i); pc = look(q / 'c.json'); pt = answers(q); n = L['home'] / L['neutral'] / 'left' / L['set'] / str(i); nt = answers(n); y['referee'] = N[i]['referee'] if i in N else ''
        if pc and pt: y['pooled'] = view(pt, pc, h, None, look(q / 'j1.json')['better'], False)      # nobody was asked how long it takes to put right what is on this longer list
        if rep is not None:
            if not rep['reports']: y['neutral'] = dict(y['ours']); y['referee'] = ''      # nobody reported anything: there was nothing to rule on
            elif g and nt: y['neutral'] = view(nt, g, h, answers(n, k='f'), look(n / 'j1.json')['better'])
            y['reports'] = [dict(by='ours' if r['by'] == 'ours' else 'outside', judge=r['by'], matters=bool(r['matters']), neutral=a['real'] if a else None, ours=b['real'] if b else None) for r, a, b in zip(rep['reports'], g['rulings'] if g else [None] * 999, pc['rulings'] if pc else [None] * 999)]
        out.append(y)
    return out, last


RNG = lambda: np.random.default_rng(12)
def ci(V, n=4000): V = np.array(V, float); return [round(float(x), 1) for x in np.percentile(V[RNG().integers(0, len(V), (n, len(V)))].mean(1), [2.5, 97.5])] if len(V) > 4 else None
def exact(k, n): return [round(100 * float(beta.ppf(.025, k, n - k + 1)), 1) if k else 0.0, round(100 * float(beta.ppf(.975, k + 1, n - k)), 1) if k < n else 100.0]
def line(V, percent=True):
    """average, interval from drawing the tasks again, and for yes/no answers the count and the exact interval"""
    V = [v for v in V if v is not None]; o = dict(n=len(V), mean=round(float(np.mean(V)) * (100 if percent else 1), 2), interval=ci([v * (100 if percent else 1) for v in V]))
    if percent and all(v in (0, 1) for v in V): o.update(yes=int(sum(V)), exact=exact(int(sum(V)), len(V)))
    return o


def middle(V):
    """the middle value, with the interval from drawing the tasks again"""
    V = np.array([v for v in V if v is not None], float); return dict(n=len(V), middle=round(float(np.median(V)), 1), interval=[round(float(x), 1) for x in np.percentile(np.median(V[RNG().integers(0, len(V), (4000, len(V)))], axis=1), [2.5, 97.5])]) if len(V) > 4 else None


KEYS = (('rule', True), ('none', True), ('clean', True), ('mistakes', False), ('slips', False), ('saved', False), ('saved_rule', False), ('better', False))
def table(Y, sides=('ours', 'pooled', 'neutral')):
    o = {}
    for s in sides:
        Z = [y[s] for y in Y if s in y]
        if Z: o[s] = dict({k: line([z[k] for z in Z], pc) for k, pc in KEYS if any(z[k] is not None for z in Z) and (s, k) != ('pooled', 'saved_rule')}, **({} if s == 'pooled' else dict(minutes_middle=middle([z['minutes_rule'] for z in Z]))), hours_middle=middle([z['hours'] for z in Z]))      # on the longer list nobody was asked for the minutes by the rule, and the tasks without that gap would not be a fair part
    Z = [y for y in Y if len(y['quick']) == 2]
    both = lambda y, k: float(np.mean([q[k] for q in y['quick']])) if all(q[k] is not None for q in y['quick']) else None
    if Z: o['outside'] = dict({k: line([both(y, k) for y in Z], pc) for k, pc in KEYS if k not in ('better', 'mistakes', 'slips', 'clean')}, minutes_middle=middle([both(y, 'minutes_rule') for y in Z]), hours_middle=middle([both(y, 'hours') for y in Z]))
    return o


def confirmed(Y):
    o = {}
    for who in ('ours', 'outside'):
        for m in (True, False):
            for by in ('neutral', 'ours'):
                G = [[r[by] for r in y['reports'] if r['by'] == who and r['matters'] == m and r[by] is not None] for y in Y if 'reports' in y]; n = sum(map(len, G))
                if n:
                    a, b = np.array([sum(g) for g in G], float), np.array([len(g) for g in G], float); K = RNG().integers(0, len(G), (4000, len(G))); d = b[K].sum(1); x = 100 * a[K].sum(1)[d > 0] / d[d > 0]; o[f"{who}, {'said to matter' if m else 'said to be a slip'}, confirmed by {'the neutral judge' if by == 'neutral' else 'our checker'}"] = dict(reports=n, percent=round(100 * a.sum() / n, 1), interval=[round(float(v), 1) for v in np.percentile(x, [2.5, 97.5])])
    return o


def whole(o):
    """the middle and the high end for every task of the plan "open": the demanding ones of the first round, or all 837 everyday ones. Where our checker confirmed a mistake that matters, the rule decides and no judge was asked. The others ("open") went to the outside judges in random order until the money was spent, so those that both judges answered stand for all of them"""
    f = O.HOME / 'plans/open.json'
    if not f.exists(): return None
    x = look(f); D = {y['task']: y for y in o}; ids = x['round']['tasks']; G = {int(i): g for i, g in x['round']['ours'].items()}; clean = set(x['round']['no_mistake_that_matters']); J = {u['task']: u['judges'] for u in x['units']}; us, them, pair, each = [], [], [], collections.defaultdict(list)
    R.many(lambda q: look(O.HOME / 'votes' / q[1] / LEVEL[NEW]['set'] / str(q[0]) / 'real/time/t1.json'), [(i, j) for i, js in J.items() for j in js]); LACK['our grading differs from the one in the plan'] += sum(D[i]['ours']['mistakes'] != G[i]['big'] or D[i]['ours']['none'] != G[i]['nothing'] for i in D if i in G)
    for i in ids:
        if i not in clean: us.append(0.); them.append(0.); continue
        us.append(float(G[i]['nothing'])); V = [(q['judge'], q['rule']) for q in D[i]['quick']] if i in D else [(j, float(a['left'] == 'nothing')) for j in J.get(i, []) if (a := look(O.HOME / 'votes' / j / LEVEL[NEW]['set'] / str(i) / 'real/time/t1.json'))]
        if len(V) < 2: them.append(float('nan')); continue
        them.append(float(np.mean([v for _, v in V]))); pair.append([v for _, v in V]); [each[j].append(v) for j, v in V]
    A, B, C = np.array(us), np.array(them), np.array([i in clean for i in ids])
    def share(V, k): v, c = V[k], C[k]; v = v[c]; v = v[~np.isnan(v)]; return 100 * c.mean() * (v.mean() if len(v) else 0.)
    def est(V): K = RNG().integers(0, len(ids), (4000, len(ids))); return dict(n=len(ids), mean=round(share(V, np.arange(len(ids))), 2), interval=[round(float(z), 1) for z in np.percentile([share(V, k) for k in K], [2.5, 97.5])])
    our = dict(none=line([float(G[i]['nothing']) for i in ids]), clean=line([float(i in clean) for i in ids]), mistakes=line([G[i]['big'] for i in ids], False), saved=line([100 * (1 - G[i]['minutes'] / G[i]['hours'] / 60) for i in ids], False), hours_middle=middle([G[i]['hours'] for i in ids]))
    return dict(tasks=len(ids), no_mistake_that_matters=len(clean), open_answered=len(pair), our_other_numbers=our, ours=line(us), outside=est(B), difference=est(B - A), among_the_open=dict(n=len(pair), outside=round(100 * float(np.mean(pair)), 1) if pair else None, ours=round(100 * float(A[C & ~np.isnan(B)].mean()), 1) if pair else None, both=sum(sum(v) == 2 for v in pair), one=sum(sum(v) == 1 for v in pair), neither=sum(not sum(v) for v in pair)), each={j: dict(n=len(v), nothing=round(100 * float(np.mean(v)), 1)) for j, v in each.items()})


def everyday_all():
    """the high end and the middle for the everyday versions of nearly every job (the 837 tasks of two_judges.csv), by the same rule"""
    R_ = list(csv.DictReader(open(O.MAIN / 'two_judges.csv', encoding='utf-8'))); big_ = look(KEPT / 'everyday_first_mistakes.json')['tasks']; ok = [not big_[r['task']] for r in R_]
    us = [float(o and int(r['our_votes_nothing_left']) >= 2) for r, o in zip(R_, ok)]; them = [float(o) * (sum(r[f'outside_{k}_left'] == 'nothing' for k in (1, 2)) / 2) for r, o in zip(R_, ok)]
    return dict(tasks=len(R_), no_mistake_that_matters=sum(ok), ours=line(us), outside=line(them), difference=line([b - a for a, b in zip(us, them)]), our_other_numbers=dict(mistakes=line([big_[r['task']] for r in R_], False), saved=line([100 * float(r['our_time_saved']) for r in R_], False), none=line([float(int(r['our_votes_nothing_left']) >= 2) for r in R_])), outside_saved=line([100 * float(r['outside_time_saved']) for r in R_], False))


def rows(Y, f):
    C = ['task', 'job', 'our_mistakes_that_matter', 'our_judges_leave_nothing', 'no_human_effort_ours', 'our_minutes_left', 'our_minutes_by_the_rule', 'our_hours_from_scratch', 'our_better', 'neutral_judge', 'neutral_mistakes_that_matter', 'leave_nothing_with_neutral_list', 'no_human_effort_neutral', 'minutes_left_with_neutral_list', 'minutes_by_the_rule_with_neutral_list', 'better_with_neutral_list', 'pooled_mistakes_that_matter', 'no_human_effort_pooled', *(f'outside_{k}_{n}' for k in (1, 2) for n in ('judge', 'leaves_nothing', 'no_human_effort', 'minutes_left', 'minutes_by_the_rule', 'hours_from_scratch', 'to_do', 'why'))]
    with open(f, 'w', newline='', encoding='utf-8') as o:
        w = csv.DictWriter(o, C); w.writeheader(); g = lambda x: '' if x is None else round(x, 1) if isinstance(x, float) else x
        for y in Y:
            a, n, p = y['ours'], y.get('neutral'), y.get('pooled'); r = dict(task=y['task'], job=y['job'], our_mistakes_that_matter=a['mistakes'], our_judges_leave_nothing=int(a['none']), no_human_effort_ours=int(a['rule']), our_minutes_left=g(a['minutes']), our_minutes_by_the_rule=g(a['minutes_rule']), our_hours_from_scratch=g(a['hours']), our_better=g(a['better']))
            if n: r.update(neutral_judge=y['referee'], neutral_mistakes_that_matter=n['mistakes'], leave_nothing_with_neutral_list=int(n['none']), no_human_effort_neutral=int(n['rule']), minutes_left_with_neutral_list=g(n['minutes']), minutes_by_the_rule_with_neutral_list=g(n['minutes_rule']), better_with_neutral_list=g(n['better']))
            if p: r.update(pooled_mistakes_that_matter=p['mistakes'], no_human_effort_pooled=int(p['rule']))
            for k, q in enumerate(y['quick'], 1): r.update({f'outside_{k}_judge': q['judge'], f'outside_{k}_leaves_nothing': int(q['none']), f'outside_{k}_no_human_effort': int(q['rule']), f'outside_{k}_minutes_left': g(q['minutes']), f'outside_{k}_minutes_by_the_rule': g(q['minutes_rule']), f'outside_{k}_hours_from_scratch': g(q['hours']), f'outside_{k}_to_do': q['todo'], f'outside_{k}_why': q['why']})
            w.writerow(r)


def main():
    import time
    D, ld = level(NEW); E, le = level('everyday'); a_, b_ = ('demanding', 'everyday') if NEW == 'demanding' else ('with_message', 'files_alone'); o = dict(made=time.strftime('%Y-%m-%d %H:%MZ', time.gmtime()))
    for name, Y in ((a_, D), (b_, E)):
        Z = [y for y in Y if y['reached'] and 'neutral' in y]; o[name] = dict(asked=len(Y), ruled=dict(tasks=len(Z), with_reports=sum(bool(y['referee']) for y in Z), by=dict(collections.Counter(y['referee'] for y in Z if y['referee'])), **table(Z), reports=confirmed(Z)), all=dict(tasks=len(Y), **table(Y, ('ours',))), missing=[y['task'] for y in Y if y['reached'] and 'neutral' not in y], judges={j: dict(n=len(V), **{k: round(float(np.mean([v[k] for v in V if v[k] is not None])) * (100 if pc else 1), 1) for k, pc in KEYS if k in ('rule', 'none', 'saved', 'saved_rule')}) for j in ('terra', 'ember', 'deepseek') if (V := [q for y in Y for q in y['quick'] if q['judge'] == j])})
    A, B = ({y['task']: y for y in Y if y['reached'] and 'neutral' in y} for Y in (D, E)); both = [i for i in A if i in B]; o['same_tasks'] = dict(tasks=len(both), **{s: {k: dict({b_: round(float(np.mean([B[i][s][k] for i in both])) * (100 if pc else 1), 2), a_: round(float(np.mean([A[i][s][k] for i in both])) * (100 if pc else 1), 2)}, difference=round(float(np.mean(d := [(A[i][s][k] - B[i][s][k]) * (100 if pc else 1) for i in both])), 2), interval=ci(d)) for k, pc in KEYS if all(X[i][s].get(k) is not None for X in (A, B) for i in both)} for s in ('ours', 'neutral') if both})
    o['everyday_all'] = everyday_all(); o['first_round'] = whole(D); o['lack'] = dict(LACK); (OUT / 'ranges.json').write_text(json.dumps(o, indent=1)); rows(D, OUT / ('demanding.csv' if NEW == 'demanding' else 'with_message.csv')); rows(E, OUT / ('everyday_same_tasks.csv' if NEW == 'demanding' else 'files_alone.csv'))
    if NEED: (OUT / 'need_minutes.json').write_text(json.dumps(sorted(set(NEED))))
    print(json.dumps(o, indent=1)); print('still missing:', dict(LACK), 'minutes needed for', len(set(NEED)))


if __name__ == '__main__': main()
