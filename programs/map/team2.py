"""For the findings page: what became of 200 tasks, drawn at random, when the AI's first try was revised (the side experiment in /mnt/shared/loop; its plan and its rules are there).
read() gives None until all pieces are there, else (figure, heading, paragraphs, notes). The numbers are those of loop/results/results.json; the bands come from the records of the pieces, by the rule of the map (times.py)."""
import hashlib, json, os, pathlib, random, sys, time
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); import state
from concurrent.futures import ThreadPoolExecutor
LOOP = pathlib.Path(os.environ.get('LOOP') or '/mnt/shared/loop')
ROWS = dict(O=('One try', 'the work as on this map'), A=('Another look', 'the AI goes over it once more'), T=('Told its mistakes', 'those our testers had confirmed'), F1=('One round of review', 'two AIs comment, the AI revises'), F2=('Two rounds of review', 'two new AIs, one more revision'), F3=('Three rounds of review', 'and once more the same'))
BAND = lambda v: 5 if v < .05 else 4 if v < 15.5 else 3 if v < 45.5 else 2 if v < 120.5 else 1
# read in the records and in the files on 2026-12-12: task, kind of assignment, and what happened. MORE: the same once the third round is in (its work and its comments were looked at: the file with the picture is the same as after two rounds, and no comment names the picture)
EX = [['Found and put right', 16054, 'h', 'A look-up tool said “not in this register” when somebody pasted the full email address of a known impostor. Both reviewers tried that. The revised tool says “do not load”.'],
      ['Missed by four reviewers', 6557, 'h', 'A math page shows 403 in blocks and tells children to “count and see”. But each hundred has 25 squares, so they would count 103. After two rounds the picture is still the same.'],
      ['Brought in by a revision', 14741, 'e', 'The revised recovery plan used one placeholder for two things. Anyone who followed the line on finding a good backup would have found none. One of the next reviewers noticed, and the AI mended it.']]


# the same from the run on all tasks, once the map shows a kind of assignment for the team as a whole (TEAM_ON in state.py): then the page of such a task shows the two rounds of that run and not those of the test, so the examples must come from there too. Read in the records and in the files on 2026-12-13, the second one on 2026-12-14 (an/team_examples.py lists candidates)
ALL = [['Found and put right', 2392, 'h', 'A sign for the door sent parents to the Studio on two days when some of the children would be in the pool. A reviewer noticed, and the new sign names both places.'],
       ['Missed by four reviewers', 79, 'h', 'A memo on competitors’ ads gives $15.99 as one rival’s lowest price for bags. The memo’s own table has $12.99. None of the reviewers’ 25 comments mentions it, and after two rounds the memo still says so.'],
       ['Brought in by a revision', 11922, 'h', 'Two reviewers objected that the biscuits for a brunch would sit raw for hours. In the revised plan they are baked fresh, but now the last 30 of 420 breakfast biscuits come out at 9:10, twenty minutes before breakfast ends.']]

# once the map shows the team's everyday work too, the first of the three comes from there. Read in the record and in both versions of the plan on 2026-12-14
EVERY = ['Found and put right', 279, 'e', 'A treatment plan for a man of 71 on aspirin and an antidepressant said that black stools or vomiting blood mean “a medical call that day”. A reviewer objected, and the revised plan says 911 or the nearest emergency room.']


MORE = {6557: ['Missed by six reviewers', 6557, 'h', 'A math page shows 403 in blocks and tells children to “count and see”. But each hundred has 25 squares, so they would count 103. After three rounds the picture is still the same.']}


def load(p):
    for n in range(8):
        try: return json.loads(p.read_text())
        except FileNotFoundError: return None
        except OSError:  # the shared folder did not answer: wait, and ask again
            if n == 7: raise
            time.sleep(3)
def grade(r, w):
    while r['versions'][w].get('same', w) != w: w = r['versions'][w]['same']
    return r['versions'][w]
LV = dict(no=0, partly=1, yes=2)
def became(r, v):
    """-> what became of each of the first try's mistakes {number: (0 put right .. 3 worse, named by the new graders?)}, and where those of version v come from {number: 0 to 3}; from the AI that laid both versions side by side (cmp, trace_<version>)"""
    t = (r.get('cmp') or {}).get('trace_' + v); A, B = {}, {}
    if not t: return A, B
    one, two = ('A', 'B') if t['A'] == 'O' else ('B', 'A'); mine = 'first' if any(q['of'] == 'first' for q in t['reports']) else 'O'  # in the test the first try was graded once more (O); the map has the first grades
    for m in t['mistakes']:
        a, b = LV[m[one]], LV[m[two]]; R = [t['reports'][n - 1] for n in m['reports']]; old = any(q['of'] == mine for q in R)
        for q in R:
            if q['of'] == mine and a: A[q['k']] = max(A.get(q['k'], (0, 0)), (0 if not b else 1 if b < a else 3 if b > a else 2, int(any(x['of'] == 'new' for x in R))))
            if q['of'] == 'new' and b: B[q['k']] = max(B.get(q['k'], 0), 1 if not a else 2 if b > a else 0 if old else 3)
    return A, B
def closed(stage):
    """the small stages of the factory (gdpval, look) show on the pages only once its thread has closed and checked them: TEAM_SMALL in state.py (env SMALL for tests)"""
    return stage in (os.environ.get('SMALL') or getattr(state, 'TEAM_SMALL', '')).split()
def pro(both):
    """the factory on the requests of real professionals (the AI's own pieces, two rounds): {id: minutes left, mistakes that matter, of 100 would do better, hours from scratch} for the last version. None until all but a few are there"""
    d = pathlib.Path(os.environ.get('FACTORY') or '/mnt/shared/factory') / 'gdpval/r'; L = {i: r for i in both if (r := load(d / f'{i}.json'))}
    if not closed('gdpval') or len(L) < max(60, len(both) - 4): return None
    return {i: dict(t=g['left'], m=g['matter'], b=g['better'], h=g['hours']) for i, r in L.items() for g in [grade(r, 'F2')]}
def look():
    """what the reviewers add: on some of the demanding tasks (drawn at random, not those of the test) the AI also went over its first try once more by itself (factory/look). {'n', 'r': rounds of review, 'free', 't', 'm': [one try, another look, after the reviews]}, all three for the same tasks. 'one': {'n', 'free', 'm': [one try, another look, after ONE round]} for those whose work after the first round was graded too because the factory's coin had picked them (one in five). The other tasks with grades for that round are those that round two left as they were, the better ones, so they stay out. None until that stage and the demanding level are there"""
    d = pathlib.Path(os.environ.get('FACTORY') or '/mnt/shared/factory'); ids = load(d / 'look/order.json') or []; get = lambda s: ex.map(load, [d / s / 'r' / f'{i}.json' for i in ids])
    with ThreadPoolExecutor(24) as ex: L = [(a, b) for a, b in zip(get('look'), get('demanding')) if a and b]
    if not closed('look') or not ids or len(L) < .98 * len(ids): return None
    G = [[grade(a, 'O') for a, _ in L], [grade(a, 'A') for a, _ in L], [grade(b, 'F2') for _, b in L]]; mean = lambda q: [round(sum(q(g) for g in R) / len(R), 4) for R in G]
    one = [[grade(a, 'O'), grade(a, 'A'), grade(b, 'F1')] for a, b in L if int(hashlib.sha1(f'middle:demanding:{b["id"]}'.encode()).hexdigest(), 16) % 5 == 0]; part = lambda q: [round(sum(q(x[k]) for x in one) / len(one), 4) for k in range(3)]
    return dict(n=len(L), r=2, free=mean(lambda g: g['left'] < .05), t=mean(lambda g: g['left']), m=mean(lambda g: g['matter']), **({'one': dict(n=len(one), free=part(lambda g: g['left'] < .05), m=part(lambda g: g['matter']))} if len(one) >= 50 else {}))
# 25 tasks of each kind that went on, up to ten rounds (asked for on 2026-12-12). The words were written on Dec 13, 02:40 UTC, for the final numbers in loop/results/more/results.json, by the rule fixed beforehand (loop/plan/more_rounds.md: "the curve has flattened, as far as 25 tasks can show"). fits() says whether they still hold
NUM = ('no', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten')
def fits(X):
    """the verdict of the plan for both kinds: the interval of rounds eight to ten minus the start includes zero, and the best guess is a fall of less than a quarter of what was left"""
    return all(a[1] < 0 < a[2] and a[0] > -.25 * x['rounds'][str(x['start'])]['matter'] for x in X.values() for a in [x['compare']['main']['matter']])
def curve(root=None):
    """{'r': rounds, 'sets': [name, [[% without human effort, minutes left, mistakes that matter, of these already in the first try, brought in by a revision], for each round]], 'from': the round where each comparison starts, 'n': tasks of each kind, 'head', 'say'}. None until every one of them is through and the analysis is there. A piece that stopped early (nothing left to revise) keeps its last grade"""
    d = pathlib.Path(root or LOOP / 'more'); X = load(LOOP / 'results/more/results.json'); S = []
    if not X: return None
    for lv, k in (('everyday', 'Everyday work'), ('demanding', 'Demanding work')):
        ids = (load(d / lv / 'order.json') or [])[:25]
        with ThreadPoolExecutor(12) as ex: R = [r for r in ex.map(load, [d / lv / 'r' / f'{i}.json' for i in ids]) if r]
        if len(ids) < 25 or len(R) < len(ids): return None
        S.append((k, R, X[lv]))
    high = min(max(int(v[1:]) for r in R for v in r['versions'] if v[0] == 'F') for _, R, _ in S); at = lambda r, n: grade(r, 'O' if not n else max((v for v in r['versions'] if v[0] == 'F' and int(v[1:]) <= n), key=lambda v: int(v[1:]), default='O'))
    def worth(g): L = [g, *[x for x in [g.get('again')] if isinstance(x, dict)]]; return [sum(q(x) for x in L) / len(L) for q in (lambda x: 100 * (x['left'] < .05), lambda x: x['left'], lambda x: x['matter'])]  # a version that was graded twice counts with the mean of both, as in the plan
    sets = [[k, [[round(sum(c) / len(R), d) for c, d in zip(zip(*[worth(at(r, n)) for r in R]), (1, 1, 2))] + [round(x['rounds'][str(n)][q], 2) for q in ('old_mistakes', 'new_mistakes')] for n in range(high + 1)]] for k, R, x in S]
    for (k, V), (_, _, x) in zip(sets, S):  # worked out here from the records, and compared with the table of the test
        for n, v in enumerate(V): q = x['rounds'][str(n)]; assert abs(v[0] - q['free']) < .06 and abs(v[1] - q['left']) < .06 and abs(v[2] - q['matter']) < .006 and abs(v[3] + v[4] - v[2]) < .016, (k, n, v)
    if not fits(X): print('LOOK: the words about more rounds no longer fit (CURVE in team2.py)'); return None
    (ea, ez, es), (ha, hz, hs) = ((V[0][2], V[x['start']][2], x['start']) for (_, V), (_, _, x) in zip(sets, S)); late = [sum(v[4] for v in V[-3:]) / sum(v[2] for v in V[-3:]) for _, V in sets]; votes = [x['outside'][j] for _, _, x in S for j in ('terra', 'ember')]; part = lambda v: min([(abs(v - a), w) for a, w in ((.5, 'half'), (.6, 'six in ten'), (2 / 3, 'two in three'), (.75, 'three in four'), (.8, 'four in five'), (.9, 'nine in ten'))])[1]
    head = f'After {NUM[es]} or {NUM[hs]} rounds, the gain stops' if es != hs else f'After {NUM[es]} rounds, the gain stops'
    say = [f'How far does this go? To find out, {len(S[0][1])} everyday and {len(S[1][1])} demanding tasks, drawn at random, went through {NUM[high]} rounds. On everyday work the mistakes that matter fell from {ea:.1f} to {ez:.1f} a task in {NUM[es]} rounds, and on demanding work from {ha:.1f} to {hz:.1f} in {NUM[hs]}. After that, as far as {len(S[0][1])} tasks can show, they stayed at that level, and so did the share of tasks that need no human effort.',
           f'The old mistakes do go, but each revision brings in new ones. Of those that are left after {NUM[high - 2]} to {NUM[high]} rounds, about {part(late[0])} on everyday work and {part(late[1])} on demanding work were not in the first try.']
    note = f'Judges from two other companies still preferred the work after {NUM[high]} rounds to the work after {NUM[es]} or {NUM[hs]}, in {"all " if all(v["last"] == v["votes"] for v in votes) else f"""{sum(v["last"] for v in votes)} of """}{sum(v["votes"] for v in votes)} answers. But when one of them judged each version by itself, it saw no clear gain either.'
    return dict(r=list(range(high + 1)), sets=sets, n=len(S[0][1]), head=head, say=say, note=note, **{'from': [es, hs]})
def read(message=True, have=None):
    """message: the everyday work on the map was graded with the AI's message at hand. have: {'e': ids, 'h': ids} with a page on the map, for the examples"""
    f = LOOP / 'results/results.json'
    if not f.exists(): return None
    X = json.loads(f.read_text()); sets = []; ALL_ = []; P2 = lambda v: f'{v:.0f}%'; third = None
    for lv, k in (('everyday', 'Everyday work'), ('demanding', 'Demanding work')):
        x = X.get(lv) or {}
        if x.get('pieces', 0) < 95: return None
        ids = json.loads((LOOP / lv / 'order.json').read_text())[:x['of']]
        with ThreadPoolExecutor(12) as ex: R = [r for r in ex.map(load, [LOOP / lv / 'r' / f'{i}.json' for i in ids]) if r]
        assert len(R) == x['pieces'], (lv, len(R), x['pieces']); rows = []; ALL_.append(R)
        for v, (name, sub) in ROWS.items():
            if v not in x['versions']: continue
            G = [grade(r, v) for r in R]; lv_ = [0] * 6
            for g in G: lv_[BAND(g['left'])] += 1
            L = x['versions'][v]['levels']; assert abs(100 * lv_[5] / len(G) - L['free']) < .01 and abs(sum(g['left'] for g in G) / len(G) - L['left']) < .01, (lv, v); rows.append(dict(v=v, k=name, sub=sub, lv=lv_, t=round(L['left'], 3), m=round(L['matter'], 4)))
        # the third round, which only the demanding tasks have: shown once all of them are through
        with ThreadPoolExecutor(12) as ex: R3 = [r for r in ex.map(load, [LOOP / 'third' / lv / 'r' / f'{i}.json' for i in ids]) if r]
        if len(R3) == len(R):
            two, G = ([grade(r, v) for r in R3] for v in ('F2', 'F3')); lv_ = [0] * 6; n = len(G); mean = lambda L, q: sum(g[q] for g in L) / n
            for g in G: lv_[BAND(g['left'])] += 1
            assert abs(100 * mean(two, 'free') - x['versions']['F2']['levels']['free']) < .01 and abs(mean(two, 'left') - x['versions']['F2']['levels']['left']) < .01, 'the third round starts from other work'
            rows.append(dict(v='F3', k=ROWS['F3'][0], sub=ROWS['F3'][1], lv=lv_, t=round(mean(G, 'left'), 3), m=round(mean(G, 'matter'), 4))); rnd = random.Random(1)
            def sure(q):  # is the difference to two rounds more than chance? The middle 95% of 2,000 draws with replacement
                d = [b[q] - a[q] for a, b in zip(two, G)]; B = sorted(sum(rnd.choices(d, k=n)) / n for _ in range(2000)); return B[50] > 0 or B[1949] < 0
            third = dict(free=P2(100 * mean(G, 'free')), matter=f"{mean(G, 'matter'):.1f}", clear=sure('free') or sure('matter'))
        sets.append(dict(k=k, n=len(R), rows=rows))
    e, h = (X[k]['versions'] for k in ('everyday', 'demanding')); free = lambda x, v: P2(x[v]['levels']['free']); matter = lambda x, v: f"{x[v]['levels']['matter']:.1f}"; n = sum(s['n'] for s in sets)
    F = [q[0] for R in ALL_ for r in R for A in [became(r, 'T')[0]] for n, m in enumerate(r['first']['mistakes']) if m[2] and (q := A.get(n))]; told, gone = len(F), F.count(0); part = lambda v: sum(X[k]['versions'][v]['trace']['told_gone'] * X[k]['pieces'] for k in X) / sum(X[k]['versions'][v]['trace']['told'] * X[k]['pieces'] for k in X); new = [X[k]['versions']['F2']['found'] for k in X]; new = sum(q['new'] for q in new) / sum(q['all'] for q in new)
    words = lambda v: min([(abs(v - a), w) for a, w in ((.25, 'one in four'), (1 / 3, 'one in three'), (.4, 'four in ten'), (.5, 'half'), (.6, 'six in ten'), (2 / 3, 'two in three'), (.75, 'three in four'), (.8, 'four in five'), (.9, 'nine in ten'))])[1]
    near = e['A']['levels']['free'] > e['F2']['levels']['free'] - 6; half = h['F2']['levels']['matter'] < .55 * h['O']['levels']['matter']
    say = [f'Everywhere else on this site, the AI’s first try is what counts. On {n} tasks drawn at random it also got to improve that work, in several ways. In one, it went over the work once more by itself. In another, two more AIs, who knew neither the grades nor the answers, reviewed the work, and the AI revised it: a small “agentic factory”.',
           f'On demanding work, two rounds of that raised the share that needs no human effort from {free(h, "O")} to {free(h, "F2")}, and {"halved the mistakes that matter" if half else "cut the mistakes that matter"}, from {matter(h, "O")} to {matter(h, "F2")} a task.' + ('' if not third else f' A third round brought that to {third["free"]} and {third["matter"]} mistakes{"" if third["clear"] else ", a step too small to tell from chance"}.') + f' On everyday work the share rose from {free(e, "O")} to {free(e, "F2")}' + (f', but another look without any review did nearly as well ({free(e, "A")}).' if near else '.'),
           f'Finding mistakes is the hard part, not mending them. When it was told what was wrong, the AI put right {gone} of {told} mistakes. Reviewers who had to find the mistakes got rid of about {words(part("F1"))} in one round, and about {words(part("F2"))} in two. Revising also brings in new ones. Of the mistakes that are left after two rounds, about {words(new)} were not in the first try.']
    a, b = X['everyday']['outside_F2'], X['demanding']['outside_F2']; t = {k: X[k]['left_terra_F2'] for k in X}; q = {k: v['and our checker confirmed no mistake that matters, %'] for k, v in t.items()}
    note = ['New graders, who did not know that there were versions, graded every version, the first try too.' + ('' if message else ' They had the AI’s message in front of them as well as the files, so the first try at everyday work comes out lower here than in the picture at the top.') + f' With {sets[0]["n"]} tasks of each kind, a share can be ten points off either way.',
            f'Judges from other companies preferred the work after two rounds to the first try in {a["new"] + b["new"]} of {a["votes"] + b["votes"]} answers. One of them, GPT-6.1 Terra, also judged both versions one at a time. By its answers the gain is smaller: from {P2(q["everyday"][0])} to {P2(q["everyday"][1])} on everyday work, and from {P2(q["demanding"][0])} to {P2(q["demanding"][1])} on demanding work.']
    ex = [[k, i, t, l] for k, i, l, t in ([EVERY, *ALL[1:]] if set('eh') <= set(getattr(state, 'TEAM_ON', '')) else ALL if 'h' in getattr(state, 'TEAM_ON', '') else (third and MORE.get(q[1]) or q for q in EX)) if have is None or i in have[l]]
    test = f'This test came first. Its {n} tasks were drawn at random and done in more ways than the rest. In one, the AI went over its work once more by itself. In another, it was told the mistakes that our testers had confirmed.' + (f' On everyday work, going over it once more did as well as a round of review ({free(e, "A")} against {free(e, "F1")} without human effort).' if abs(e['A']['levels']['free'] - e['F1']['levels']['free']) < 4 else '') + ('' if not third else f' On demanding work, a third round of review brought {third["free"]} after {free(h, "F2")}{"" if third["clear"] else ", a step too small to tell from chance"}.')
    more = curve()
    if more: note.append(more.pop('note'))
    alone = look() if 'h' in getattr(state, 'TEAM_ON', '') else None
    return dict(sets=sets, ex=ex, test=test, told=[gone, told], **(dict(look=alone) if alone else {}), **(dict(curve=more) if more else {})), 'When AIs check and revise the work, less is left to do', say, note


if __name__ == '__main__':
    f, h, say, note = read(False); print('##', h); print('\n'.join(say)); print('--'); print('\n'.join(note)); [print(s['k'], s['n'], *[f"\n   {r['k']:24} {r['lv'][5]:3} none  {r['lv'][1:]}  {r['t']} min  {r['m']} mistakes" for r in s['rows']]) for s in f['sets']]
