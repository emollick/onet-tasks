"""What the outside judges say when every task goes to two of them at random. Reads the votes of three plans and our own judges' votes on the same tasks. Spends nothing.
  the pair     two judges drawn at random from the cheap ones, on every task of the sample (plan --pair)
  the check    one judge drawn at random from the strong ones, on a random part of those tasks (plan --check)
  from scratch the same two cheap judges doing every step themselves, on a smaller random part (plan --scratch)
  the same     all cheap judges doing every step themselves on tasks that a strong judge has also done from scratch (plan --same)
usage: two_judges.py [--pair onejob] [--check onejob_strong] [--scratch onejob_scratch] [--same scratch_same]
writes two_judges.csv (one row per task), two_judges.json (the numbers) and two_judges.md (the tables) in /mnt/shared/outside"""
import argparse, collections, csv, itertools, json, pathlib, statistics as st, sys, time
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import pieces as P, report as R
HOME, CFG = R.HOME, R.CFG
FAM = {'11': 'Management', '13': 'Business and finance', '15': 'Computing and math', '17': 'Engineering', '19': 'Science', '21': 'Community service', '23': 'Legal', '25': 'Education', '27': 'Arts and media', '29': 'Healthcare', '31': 'Health support', '33': 'Protective service', '35': 'Food service', '37': 'Cleaning and grounds',
       '39': 'Personal care', '41': 'Sales', '43': 'Office support', '45': 'Farming', '47': 'Construction', '49': 'Repair', '51': 'Production', '53': 'Transport', '55': 'Military'}
MEASURES = (('none', 'No human effort needed'), ('m15', 'At most 15 minutes left'), ('m30', 'At most 30 minutes left'), ('m60', 'At most an hour left'), ('saved', 'Time saved'))
D = 'everyday'


def vote(t, hours):
    """one judge's answer about what is left -> numbers; hours = a person's hours from scratch that count for this judge"""
    m = P.T.minutes(t, hours); return dict(none=float(t['left'] == 'nothing'), again=float(t['left'] == 'start again'), m15=float(m <= 15), m30=float(m <= 30), m60=float(m <= 60), minutes=m, hours=hours, saved=1 - m / (hours * 60), todo='; '.join(f"{x['what']} ({x['minutes']} min)" for x in t['todo']), why=t.get('why', ''))


def outside(j, i, way='time', s=D):
    d = HOME / 'votes' / j / s / str(i); t, h = R.look(d / 'real' / way / 't1.json'), R.look(d / 'a/hours/h1.json')
    if not t or not h: return None
    v = vote(t, h['hours']); v['cost'] = (t.get('made') or {}).get('cost') or 0
    if way == 'chain':
        c, p = R.look(d / 'real/chain/c.json'), R.look(d / 'real/chain/j1.json')
        if not c or not p: return None
        v.update(mistakes=float(sum(m['matters'] for m in c['mistakes'])), better=float(p['better']), any=float(any(m['matters'] for m in c['mistakes'])))
    return v


def ours(i, s=D):
    q = P.Piece(f'{s}/{i}/real')
    if not (q.base / 'a/ok').exists(): q.ready()
    t, o = q.times(), q.ours()
    if len(t.get('left', [])) < 3: return None
    h = st.median(x['hours'] for x in t['hours']); L = [vote(x, h) for x in t['left']]; m = {k: st.mean(x[k] for x in L) for k, _ in MEASURES}
    return dict(m, votes=L, minutes=st.median(x['minutes'] for x in L), hours=h, nothing=sum(int(x['none']) for x in L), slips=sum(not m['matters'] for m in o['c']['mistakes']) if 'c' in o else None, mistakes=float(sum(m['matters'] for m in o['c']['mistakes'])) if 'c' in o else None, any=float(any(m['matters'] for m in o['c']['mistakes'])) if 'c' in o else None, better=st.median(o[k]['better'] for k in ('j1', 'j2', 'j3') if k in o) if 'j1' in o else None)


def plan(name):
    f = HOME / 'plans' / f'{name}.json'; return {u['task']: u['judges'] for u in json.loads(f.read_text())['units'] if u['set'] == D} if f.exists() else {}


def mean(L): L = list(L); return float(np.mean(L)) if L else None
def pc(x, d=0): return '' if x is None else f'{100 * x:.{d}f}%'
def iv(b, unit='', sign=False, d=0): return '' if not b else (f'{b[0]:+.{d}f} to {b[1]:+.{d}f}{unit}' if sign else f'{b[0]:.{d}f}{unit} to {b[1]:.{d}f}{unit}')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument('--pair', default='onejob'); ap.add_argument('--check', default='onejob_strong'); ap.add_argument('--scratch', default='onejob_scratch'); ap.add_argument('--same', default='scratch_same'); ap.add_argument('--out', default='two_judges'); a = ap.parse_args()
    pair, check, scratch = plan(a.pair), plan(a.check), plan(a.scratch); V = {}
    jobs = [(j, i, 'time') for i, L in [*pair.items(), *check.items()] for j in L] + [(j, i, 'chain') for i, L in scratch.items() for j in L]
    for k, v in zip(jobs, R.many(lambda k: outside(*k), jobs)):
        if v: V[k] = v
    both = [i for i, L in pair.items() if all((j, i, 'time') in V for j in L)]; O = {i: o for i, o in zip(both, R.many(ours, both)) if o}
    two = {i: [V[j, i, 'time'] for j in L] for i, L in pair.items() if i in O and all((j, i, 'time') in V for j in L)}; names = {i: pair[i] for i in two}
    one = {i: (L[0], V[L[0], i, 'time']) for i, L in check.items() if i in two and (L[0], i, 'time') in V}; deep = {i: [V[j, i, 'chain'] for j in L] for i, L in scratch.items() if i in O and all((j, i, 'chain') in V for j in L)}
    N, S, X = sorted(two), sorted(one), sorted(deep); print(len(pair), 'tasks planned;', len(N), 'with both votes;', len(S), 'of', len(check), 'checked by a strong judge;', len(X), 'of', len(scratch), 'from scratch')
    occ = {i: P.TASK[i]['occ'] for i in N}; avg = lambda i, k: (two[i][0][k] + two[i][1][k]) / 2; out = dict(made=time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime()), tasks=len(N), jobs=len(set(occ.values())), checked=len(S), from_scratch=len(X), plans=dict(pair=a.pair, check=a.check, scratch=a.scratch)); T = []
    def table(title, head, rows, note=''): T.append(f'\n## {title}\n' + (note + '\n\n' if note else '\n') + '| ' + ' | '.join(head) + ' |\n|' + '---|' * len(head) + '\n' + '\n'.join('| ' + ' | '.join('' if x is None else str(x) for x in r) + ' |' for r in rows) + '\n')

    # 1. the main numbers
    inS = set(S); rows = []; out['main'] = {}
    for k, name in MEASURES:
        own = lambda L: 100 * mean(O[i][k] for i in L); prs = lambda L: 100 * mean(avg(i, k) for i in L); gap = lambda L: 100 * mean(one[i][1][k] - avg(i, k) for i in L if i in inS); cor = lambda L: min(100.0, max(0.0, prs(L) + gap(L)))
        x = dict(ours=own(N), ours_interval=R.boot(own, N), pair=prs(N), pair_interval=R.boot(prs, N), difference=prs(N) - own(N), difference_interval=R.boot(lambda L: prs(L) - own(L), N))
        if len(S) > 9: x.update(corrected=cor(N), corrected_interval=R.boot(cor, N))
        out['main'][k] = {a_: round(b, 2) if isinstance(b, float) else b for a_, b in x.items()}; rows.append([name, f"{x['ours']:.1f}%", f"{x['pair']:.1f}%", iv(x['pair_interval'], '%'), f"{x['difference']:+.1f}", iv(x['difference_interval'], '', True), f"{x['corrected']:.1f}%" if 'corrected' in x else '', iv(x.get('corrected_interval'), '%')])
    table('The main numbers', ['On all tasks', 'Our three judges', 'Two random outside judges', 'Interval', 'Difference in points', 'Interval', 'Set to the level of the strong judges', 'Interval'], rows, f'{len(N)} everyday tasks from {out["jobs"]} jobs. "Set to the level of the strong judges" adds the average difference between the strong judge and the two cheap ones, measured on {len(S)} of these tasks.')

    # 2. the check by a strong judge
    if S:
        rows = []; out['check'] = {}
        for k, name in MEASURES:
            f = lambda L: 100 * mean(avg(i, k) - one[i][1][k] for i in L); x = dict(ours=100 * mean(O[i][k] for i in S), pair=100 * mean(avg(i, k) for i in S), strong=100 * mean(one[i][1][k] for i in S), difference=f(S), difference_interval=R.boot(f, S), rank_agreement_pair=R.spearman([avg(i, k) for i in S], [one[i][1][k] for i in S]), rank_agreement_ours=R.spearman([O[i][k] for i in S], [one[i][1][k] for i in S]))
            out['check'][k] = {a_: round(b, 2) if isinstance(b, float) else b for a_, b in x.items()}; rows.append([name, f"{x['ours']:.1f}%", f"{x['pair']:.1f}%", f"{x['strong']:.1f}%", f"{x['difference']:+.1f}", iv(x['difference_interval'], '', True), x['rank_agreement_pair'], x['rank_agreement_ours']])
        table('Are the cheap judges as strict as the strong ones?', [f'On the {len(S)} checked tasks', 'Our three judges', 'Two cheap outside judges', 'One strong outside judge', 'Cheap minus strong, in points', 'Interval', 'Rank agreement, cheap and strong', 'Rank agreement, ours and strong'], rows)

    # 3. every judge by itself; who got which task was drawn at random, so these rows can be compared
    by = collections.defaultdict(list)
    for i in N:
        for j, v in zip(names[i], two[i]): by[j].append((i, v))
    for i in S: by[one[i][0]].append((i, one[i][1]))
    rows = []; out['judges'] = {}
    for j, L in sorted(by.items(), key=lambda x: -len(x[1])):
        M = {k: 100 * mean(v[k] for _, v in L) for k, _ in MEASURES}; w = [v['minutes'] for _, v in L if not v['none'] and not v['again']]; r = np.exp(np.mean([np.log(v['hours'] / O[i]['hours']) for i, v in L])); o = 100 * mean(O[i]['none'] for i, _ in L)
        out['judges'][j] = dict({k: round(v, 1) for k, v in M.items()}, tasks=len(L), ours_none=round(o, 1), middle_minutes=st.median(w) if w else None, hours_percent_of_ours=round(100 * float(r)), dollars=round(sum(v['cost'] for _, v in L) / len(L), 4))
        rows.append([j, CFG['judges'][j]['company'], len(L), f"{M['none']:.0f}%", f'{o:.0f}%', f"{M['m30']:.0f}%", f"{M['saved']:.1f}%", f'{st.median(w):.0f}' if w else '', f'{100 * r:.0f}%'])
    table('Judge by judge', ['Judge', 'Company', 'Tasks', 'No human effort needed', 'Our judges on the same tasks', 'At most 30 minutes left', 'Time saved', 'Middle minutes, where some work is left', 'Hours from scratch, in percent of ours'], rows, 'Chance decided which judge got which task, so the rows can be compared with each other.')

    # 4. do two judges agree?
    pairs = {'two of our judges': lambda i: [(x, y) for x, y in itertools.combinations(O[i]['votes'], 2)], 'the two cheap outside judges': lambda i: [tuple(two[i])], 'one of ours and a cheap outside judge': lambda i: [(x, y) for x in O[i]['votes'] for y in two[i]],
             'a cheap and a strong outside judge': lambda i: [(x, one[i][1]) for x in two[i]] if i in one else [], 'one of ours and a strong outside judge': lambda i: [(x, one[i][1]) for x in O[i]['votes']] if i in one else []}
    rows = []; out['agreement'] = {}
    for n, f in pairs.items():
        Q = {i: f(i) for i in N}; Q = {i: q for i, q in Q.items() if q}
        if not Q: continue
        g = lambda L, k='none': 100 * mean(float(x[k] == y[k]) for i in L for x, y in Q[i]); p0, p1 = (mean(v['none'] for i in Q for v in (q[z] for q in Q[i])) for z in (0, 1)); e = 100 * (p0 * p1 + (1 - p0) * (1 - p1)); b = R.boot(g, sorted(Q)); ap_ = 100 * mean(abs(x['saved'] - y['saved']) for i in Q for x, y in Q[i])
        out['agreement'][n] = dict(tasks=len(Q), agree=round(g(Q), 1), interval=b, by_chance=round(e, 1), half_hour=round(g(Q, 'm30'), 1), apart_on_time_saved=round(ap_, 1)); rows.append([n, len(Q), f'{g(Q):.0f}%', iv(b, '%'), f'{e:.0f}%', f"{g(Q, 'm30'):.0f}%", f'{ap_:.1f}'])
    table('How often two judges agree on the same task', ['Pair', 'Tasks', 'Agree on "no human effort needed"', 'Interval', 'Would agree by chance', 'Agree on "at most 30 minutes"', 'Apart on time saved, in points'], rows)
    c = collections.Counter(int(two[i][0]['none'] + two[i][1]['none']) for i in N); q = collections.Counter((O[i]['nothing'], int(two[i][0]['none'] + two[i][1]['none'])) for i in N); out['both'] = {str(k): c[k] for k in (0, 1, 2)}; out['by_our_votes'] = {f'{x} of ours, {y} of theirs': n for (x, y), n in sorted(q.items())}
    table('How many of the two say that nothing is left', ['Of our three judges, this many say nothing is left', 'Tasks', 'Neither outside judge says so', 'One of the two', 'Both'], [[x, (n := sum(q[x, y] for y in (0, 1, 2))), *(f'{q[x, y]} ({100 * q[x, y] / n:.0f}%)' if n else '' for y in (0, 1, 2))] for x in (3, 2, 1, 0)] + [['all', len(N), *(f'{c[y]} ({100 * c[y] / len(N):.0f}%)' for y in (0, 1, 2))]])

    # where the difference comes from: by what our own checker had found
    G = [('no mistakes at all', lambda o: o['mistakes'] == 0 and o['slips'] == 0), ('only slips, none that matters', lambda o: o['mistakes'] == 0 and o['slips']), ('one mistake that matters', lambda o: o['mistakes'] == 1), ('two or more that matter', lambda o: o['mistakes'] > 1)]; rows = []; out['by_our_list'] = {}
    for n, f in G:
        L = [i for i in N if O[i]['mistakes'] is not None and f(O[i])]
        if not L: continue
        x = {f'{w}_{k}': 100 * mean(g(i, k) for i in L) for w, g in (('ours', lambda i, k: O[i][k]), ('pair', avg)) for k in ('none', 'm30', 'saved')}; out['by_our_list'][n] = {k: round(v, 1) for k, v in x.items()} | dict(tasks=len(L)); rows.append([n, len(L), f"{x['ours_none']:.0f}%", f"{x['pair_none']:.0f}%", f"{x['ours_m30']:.0f}%", f"{x['pair_m30']:.0f}%", f"{x['ours_saved']:.1f}%", f"{x['pair_saved']:.1f}%"])
    table('Where the difference comes from', ['On our own judges\' list of mistakes', 'Tasks', 'No human effort needed, ours', 'Two outside judges', 'At most 30 minutes, ours', 'Two outside judges', 'Time saved, ours', 'Two outside judges'], rows, 'Both sides had this list when they said what is left to do.')

    rows = []; out['line'] = {}      # which flaws does each judge want fixed before the work is used?
    for j, L in [('our judges', [(i, O[i]) for i in N]), *sorted(by.items(), key=lambda x: -mean(v['none'] for _, v in x[1]))]:
        g = {n: [v['none'] for i, v in L if O[i]['mistakes'] is not None and f(O[i])] for n, f in G}; out['line'][j] = {n: dict(tasks=len(v), none=round(100 * mean(v), 1)) for n, v in g.items() if v}; rows.append([j, *(f'{100 * mean(v):.0f}% ({len(v)})' if v else '' for v in g.values())])
    table('Where each judge draws the line', ['Says that nothing is left, if our list of mistakes has', *(n for n, _ in G)], rows, 'The number of tasks is in brackets.')

    # 5. job families
    fam = collections.defaultdict(list)
    for i in N: fam[occ[i][:2]].append(i)
    rows = []; out['families'] = {}
    for f, L in sorted(fam.items(), key=lambda x: -mean(avg(i, 'saved') for i in x[1])):
        x = dict(tasks=len(L), ours_none=100 * mean(O[i]['none'] for i in L), pair_none=100 * mean(avg(i, 'none') for i in L), ours_m30=100 * mean(O[i]['m30'] for i in L), pair_m30=100 * mean(avg(i, 'm30') for i in L), ours_saved=100 * mean(O[i]['saved'] for i in L), pair_saved=100 * mean(avg(i, 'saved') for i in L)); b = R.boot(lambda Z: 100 * mean(avg(i, 'none') for i in Z), L)
        out['families'][FAM[f]] = {k: round(v, 1) if isinstance(v, float) else v for k, v in x.items()} | dict(pair_none_interval=b); rows.append([FAM[f], len(L), f"{x['ours_none']:.0f}%", f"{x['pair_none']:.0f}%", iv(b, '%'), f"{x['ours_m30']:.0f}%", f"{x['pair_m30']:.0f}%", f"{x['ours_saved']:.1f}%", f"{x['pair_saved']:.1f}%"])
    big = [v for v in out['families'].values() if v['tasks'] >= 10]; out['families_rank_agreement'] = {k: R.spearman([v['ours_' + k] for v in big], [v['pair_' + k] for v in big]) for k in ('none', 'm30', 'saved')}; ra = out['families_rank_agreement']
    table('By job family', ['Job family', 'Tasks', 'No human effort needed, ours', 'Two outside judges', 'Interval', 'At most 30 minutes, ours', 'Two outside judges', 'Time saved, ours', 'Two outside judges'], rows, f'Sorted by the outside judges\' time saved. Rank agreement between our judges and theirs over the families with at least ten tasks: {ra["none"]} on "no human effort needed", {ra["m30"]} on "at most 30 minutes" and {ra["saved"]} on time saved.')

    # 6. from scratch
    if X:
        rows = []; out['scratch'] = {}; dm = lambda i, k: (deep[i][0][k] + deep[i][1][k]) / 2; Y = [i for i in X if O[i]['mistakes'] is not None and O[i]['better'] is not None]
        for k, name, unit in (('mistakes', 'Mistakes that matter, per task', 1), ('any', 'Tasks with at least one', 100), ('better', 'Of 100 professionals, would do better', 1), ('none', 'No human effort needed', 100), ('m30', 'At most 30 minutes left', 100), ('saved', 'Time saved', 100)):
            f = lambda L: unit * mean(dm(i, k) - O[i][k] for i in L); u = '%' if unit == 100 else ''; with_ours = unit * mean(avg(i, k) for i in Y if i in two) if k in ('none', 'm30', 'saved') else None
            x = dict(tasks=len(Y), ours=unit * mean(O[i][k] for i in Y), pair=unit * mean(dm(i, k) for i in Y), difference=f(Y), interval=R.boot(f, Y), rank_agreement=R.spearman([O[i][k] for i in Y], [dm(i, k) for i in Y]), pair_with_our_list=with_ours); out['scratch'][k] = {a_: round(b, 2) if isinstance(b, float) else b for a_, b in x.items()}
            rows.append([name, f"{x['ours']:.1f}{u}", f"{x['pair']:.1f}{u}", f"{x['difference']:+.1f}", iv(x['interval'], '', True, 1), x['rank_agreement'], '' if with_ours is None else f'{with_ours:.1f}%'])
        table('From scratch', [f'On {len(Y)} tasks', 'Our judges', 'Two cheap outside judges with their own inspection', 'Difference', 'Interval', 'Rank agreement', 'The same two with our list of mistakes'], rows, 'Here the two outside judges inspected the work themselves, made their own list of mistakes and saw nothing from our judges.')
        rows = []; out['scratch_judges'] = {}; per = collections.defaultdict(list)      # the average of two hides how far the judges are apart
        for (j, i, way), v in V.items():
            if way == 'chain' and i in scratch and (o := O.get(i)) and o['mistakes'] is not None and o['better'] is not None: per[j].append((v, o))
        for j, L in sorted(per.items(), key=lambda x: -mean(v['mistakes'] for v, _ in x[1])):
            x = {f'{w}_{k}': round(u * mean((v, o)[n][k] for v, o in L), 2) for n, w in enumerate(('theirs', 'ours')) for k, u in (('mistakes', 1), ('any', 100), ('better', 1), ('none', 100), ('m30', 100), ('saved', 100))}; out['scratch_judges'][j] = dict(x, tasks=len(L))
            rows.append([j, len(L), f"{x['theirs_mistakes']:.1f} / {x['ours_mistakes']:.1f}", *(f"{x['theirs_' + k]:.0f}% / {x['ours_' + k]:.0f}%" for k in ('any',)), f"{x['theirs_better']:.0f} / {x['ours_better']:.0f}", *(f"{x['theirs_' + k]:.0f}% / {x['ours_' + k]:.0f}%" for k in ('none', 'm30')), f"{x['theirs_saved']:.1f}% / {x['ours_saved']:.1f}%"])
        table('From scratch, judge by judge', ['Judge', 'Tasks', 'Mistakes that matter, per task: theirs / ours', 'Tasks with at least one', 'Of 100 professionals, would do better', 'No human effort needed', 'At most 30 minutes left', 'Time saved'], rows, 'Each cell gives the outside judge first and then our judges on the same tasks. The average of two judges hides how far they are apart when each makes its own list.')

        # do they agree task by task when each makes its own list?
        co = lambda i: [(deep[i][0], deep[i][1])]; QS = {'the two outside judges, each with its own list': co, 'the same two, both with our list': lambda i: [tuple(two[i])], 'one of ours and one of the two with its own list': lambda i: [(x, y) for x in O[i]['votes'] for y in deep[i]]}; rows = []; out['scratch_agreement'] = {}
        for n, q in QS.items():
            L = [i for i in Y if i in two]; g = lambda L, k='none': 100 * mean(float(x[k] == y[k]) for i in L for x, y in q(i)); p0, p1 = (mean(v['none'] for i in L for v in (z[e] for z in q(i))) for e in (0, 1)); own = n.startswith('the two')
            x = dict(tasks=len(L), agree=round(g(L), 1), interval=R.boot(g, L), by_chance=round(100 * (p0 * p1 + (1 - p0) * (1 - p1)), 1), half_hour=round(g(L, 'm30'), 1), apart_on_time_saved=round(100 * mean(abs(x['saved'] - y['saved']) for i in L for x, y in q(i)), 1), any_mistake=round(g(L, 'any'), 1) if own else None, rank_mistakes=R.spearman([deep[i][0]['mistakes'] for i in L], [deep[i][1]['mistakes'] for i in L]) if own else None, rank_better=R.spearman([deep[i][0]['better'] for i in L], [deep[i][1]['better'] for i in L]) if own else None); out['scratch_agreement'][n] = x
            rows.append([n, f"{x['agree']:.0f}%", iv(x['interval'], '%'), f"{x['by_chance']:.0f}%", f"{x['half_hour']:.0f}%", f"{x['apart_on_time_saved']:.1f}", '' if not own else f"{x['any_mistake']:.0f}%", x['rank_mistakes'], x['rank_better']])
        table('From scratch, do two judges agree on the same task?', [f'On {len(Y)} tasks', 'Agree on "no human effort needed"', 'Interval', 'Would agree by chance', 'Agree on "at most 30 minutes"', 'Apart on time saved, in points', 'Agree on whether any mistake matters', 'Rank agreement on the number of mistakes', 'Rank agreement on the place among 100'], rows)

        f = HOME / 'overlap.json'      # made by overlap.py: are the mistakes on one list also on the other?
        if f.exists():
            o_ = json.loads(f.read_text()); out['overlap'] = o_; rows = []; W_ = {'ours': 'our checkers', 'outside judges': 'the two outside judges'}
            for a_, b_ in [('outside judges', 'ours'), *((j, 'ours') for j in out['scratch_judges']), ('outside judges', 'outside judges'), ('ours', 'at least one of the two')]:
                x = o_['shares'].get(f'{a_} -> {b_}')
                if x: rows.append([W_.get(a_, a_), x['mistakes'], {'ours': 'our list', 'outside judges': "the other outside judge's list"}.get(b_, 'the list of at least one outside judge'), *(f"{x.get(k, 0):.0f}%" for k in ('also matters there', 'a slip there', 'not found there'))])
            table('From scratch, do the judges find the same mistakes?', ['Mistakes that matter, found by', 'Number', 'Looked for on', 'There as one that matters', 'There as a slip', 'Not there'], rows, f"The lists for {o_['tasks']} tasks were laid side by side without names, and our own model paired the entries that name the same fault.")

        f, g, r = HOME / 'pooled.json', HOME / 'overlap_pooled.json', HOME / 'referee.json'      # made by pooled.py and referee.py: whose mistakes are real, and what do our own judges say when they know them?
        if f.exists():
            p_ = json.loads(f.read_text()); out['pooled'] = p_; f_ = json.loads(r.read_text()) if r.exists() else None; out['referee'] = f_; rows = []; W_ = {'ours': 'our inspectors', 'outside judges': 'the two outside judges'}
            if f_:
                for who in ('ours', 'outside judges', *out['scratch_judges']):
                    x = f_['reports'].get(f'{who}, said to matter')
                    if x: rows.append([W_.get(who, who), x['reports'], f"{x['own']:.0f}%", f"{x['ours']:.0f}%", f"{x['referee']:.0f}%", iv(x['interval'], '%')])
                d = f_['agreement']['outside judges, said to matter']; J_ = ' and '.join(f"{j} on {n} tasks" for j, n in sorted(f_['referees'].items()))
                table('From scratch, whose mistakes are real?', ['Mistakes reported as mattering, by', 'Number', 'Confirmed by the checker of the same side', 'Confirmed by our checker', 'Confirmed by the neutral judge', 'Interval'], rows, f"All reports on a task, two inspections by ours and two by each outside judge, went to one checker in a mixed order and without names. It opened the files and ruled on each report. First our own checker did this on 99 tasks, and then a neutral judge: a strong model of a company that made neither the work nor any of the inspections, drawn at random for each task ({J_}). The numbers below are from the tasks that the neutral judge had ruled on when the credits on the OpenRouter account were used up. Of the {d['disputed']} reports that the outside judge's own checker had confirmed and ours had not, the neutral judge confirmed {d['disputed_confirmed']:.0f}%.")
            C_ = (('mistakes', 'Mistakes that matter, per task', '', 1), ('better', 'Of 100 professionals, would do better', '', 0), ('none', 'No human effort needed', '%', 0), ('m30', 'At most 30 minutes left', '%', 0), ('saved', 'Time saved', '%', 1)); rows = []
            for k, name, u, d in C_:
                x = p_['change'][k]; y = f_['with_list'][k] if f_ else None; rows.append([name, f"{x['ours']:.{d}f}{u}", f"{x['pooled']:.{d}f}{u}", f"{x['difference']:+.1f} ({iv(x['interval'], '', True, 1)})", *([f"{y['normal']:.{d}f}{u}", f"{y['neutral']:.{d}f}{u}", f"{y['difference']:+.1f} ({iv(y['interval'], '', True, 1)})"] if y else [])])
            text = 'Here our own judges answered, each time with another list of mistakes in hand: our normal one, the longer one that our own checker made when it knew the reports of everybody\'s inspections' + (', and the one that the neutral judge made from the same reports.' + (f" The neutral judge's list is there for {f_['tasks']} of the {p_['tasks']} tasks, with those where nobody had reported anything." if f_['tasks'] < p_['tasks'] else '') if f_ else '.')
            if g.exists():
                q_ = json.loads(g.read_text()); out['overlap_pooled'] = q_; x = q_['shares'].get('outside judges -> ours')
                if x: text += f" Of the {x['mistakes']} mistakes that matter on the outside judges' own final lists, {x.get('also matters there', 0):.0f}% are on our checker's longer list as mattering, {x.get('a slip there', 0):.0f}% as a slip and {x.get('not found there', 0):.0f}% not at all."
            table('If our own judges know what everybody found', [f"Our own judges, on {p_['tasks']} tasks", 'With our normal list', 'With the longer list of our checker', 'Difference to normal', *([f"On {f_['tasks']} of them: with our normal list", "With the neutral judge's list", 'Difference to normal'] if f_ else [])], rows, text)

    # 7. do cheap judges find what strong ones find? every step by each judge itself, on the same tasks
    f = HOME / 'plans' / f'{a.same}.json'; U = json.loads(f.read_text())['units'] if f.exists() else []; cheap = json.loads(f.read_text())['judges'] if U else []; strong = [j for j in CFG['judges'] if j not in cheap]
    jobs = [(j, u['task'], 'chain', u['set']) for u in U for j in cheap + strong]; W = {(j, s, i): v for (j, i, _, s), v in zip(jobs, R.many(lambda k: outside(*k), jobs)) if v}
    Z = [(u['set'], u['task']) for u in U if all((j, u['set'], u['task']) in W for j in cheap) and any((j, u['set'], u['task']) in W for j in strong)]; OZ = {z: o for z, o in zip(Z, R.many(lambda z: ours(z[1], z[0]), Z)) if o}; Z = [z for z in Z if z in OZ and OZ[z]['mistakes'] is not None]
    if len(Z) > 4:
        COL = (('mistakes', 1), ('any', 100), ('better', 1), ('none', 100), ('m30', 100), ('saved', 100)); who = {'our judges': lambda z, k: OZ[z][k], 'a strong outside judge': lambda z, k: mean(W[j, *z][k] for j in strong if (j, *z) in W), 'the cheap judges together': lambda z, k: mean(W[j, *z][k] for j in cheap), **{j: lambda z, k, j=j: W[j, *z][k] for j in cheap}}; rows = []; out['same'] = dict(tasks=len(Z), judges={})
        for n, g in who.items():
            x = {k: round(u * mean(g(z, k) for z in Z), 2) for k, u in COL}; x['rank_agreement_on_mistakes_with_the_strong'] = R.spearman([g(z, 'mistakes') for z in Z], [who['a strong outside judge'](z, 'mistakes') for z in Z]) if n != 'a strong outside judge' else None; out['same']['judges'][n] = x
            rows.append([n, f"{x['mistakes']:.1f}", f"{x['any']:.0f}%", f"{x['better']:.0f}", f"{x['none']:.0f}%", f"{x['m30']:.0f}%", f"{x['saved']:.1f}%", x['rank_agreement_on_mistakes_with_the_strong']])
        d = lambda k, u=1: (lambda L: u * mean(who['the cheap judges together'](z, k) - who['a strong outside judge'](z, k) for z in L)); out['same']['cheap_minus_strong'] = {k: dict(difference=round(d(k, u)(Z), 2), interval=R.boot(lambda L, g=d(k, u): g([Z[n] for n in L]), list(range(len(Z))))) for k, u in COL}; q = out['same']['cheap_minus_strong']
        table('Do the cheap judges find what the strong ones find?', [f'{len(Z)} tasks, every step by the judge itself', 'Mistakes that matter, per task', 'Tasks with at least one', 'Of 100 professionals, would do better', 'No human effort needed', 'At most 30 minutes left', 'Time saved', 'Rank agreement with the strong judge on the mistakes'], rows, f'{sum(s == D for s, _ in Z)} everyday and {sum(s != D for s, _ in Z)} demanding tasks that a strong judge had also gone through from scratch. The cheap judges together minus the strong one: {q["mistakes"]["difference"]:+.1f} mistakes that matter per task ({iv(q["mistakes"]["interval"], "", True, 1)}), {q["better"]["difference"]:+.0f} of 100 professionals ({iv(q["better"]["interval"], "", True)}), {q["none"]["difference"]:+.0f} points on "no human effort needed" ({iv(q["none"]["interval"], "", True)}).')

    # one row per task, for the map and for the paper
    with (HOME / f'{a.out}.csv').open('w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow('task job soc_code job_family our_votes_nothing_left our_minutes_left our_hours_from_scratch our_time_saved outside_votes_nothing_left outside_time_saved outside_minutes_left'.split() + [f'{p}_{c_}' for p in ('outside_1', 'outside_2', 'strong') for c_ in ('judge', 'left', 'minutes_left', 'hours_from_scratch', 'time_saved', 'to_do', 'why')] + [f'scratch_{n}_{c_}' for n in (1, 2) for c_ in ('mistakes_that_matter', 'better', 'left', 'minutes_left', 'time_saved', 'to_do')])
        word = lambda v: 'nothing' if v['none'] else 'start again' if v['again'] else 'some work'; cell = lambda j, v: [j, word(v), round(v['minutes'], 1), v['hours'], round(v['saved'], 4), v['todo'], v['why']]
        for i in N:
            o = O[i]; w.writerow([i, P.OCC[occ[i]]['title'], occ[i], FAM[occ[i][:2]], o['nothing'], round(o['minutes'], 1), o['hours'], round(o['saved'], 4), int(two[i][0]['none'] + two[i][1]['none']), round(avg(i, 'saved'), 4), round(avg(i, 'minutes'), 1), *cell(names[i][0], two[i][0]), *cell(names[i][1], two[i][1]), *(cell(*one[i]) if i in one else [''] * 7), *(z for v in deep.get(i, []) for z in (int(v['mistakes']), v['better'], word(v), round(v['minutes'], 1), round(v['saved'], 4), v['todo']))])
    (HOME / f'{a.out}.json').write_text(json.dumps(out, indent=1, ensure_ascii=False)); rd = HERE / 'reading_two.md'; rd = rd if rd.exists() else HOME / 'reading_two.md'; text = rd.read_text().strip() if rd.exists() else ''
    (HOME / f'{a.out}.md').write_text(f"# Two outside judges per task, drawn at random\n\nMade {time.strftime('%Y-%m-%d %H:%MZ', time.gmtime())} from the plans \"{a.pair}\", \"{a.check}\" and \"{a.scratch}\". Everyday tasks done by {CFG['our_model']}. The outside judges answered two questions: how long the request takes a person from scratch, and what a person still has to do before the work can be used. They got our judges' list of mistakes, except in the parts from \"From scratch\" on. Intervals are 95% intervals from drawing the tasks again.\n" + (f'\n{text}\n' if text else '') + ''.join(T)); print('written:', HOME / f'{a.out}.md')


if __name__ == '__main__': main()
