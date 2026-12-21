"""Numbers and texts for the findings page. usage: findings2.py <records root> <gdp copy> <kinds.json> <map.json> <say.json or -> <out findings.json> <out pro.json>
Four measures run through it: t = minutes of a person's time that are left (the headline), s = hours saved, m = mistakes that matter, b = of 100 professionals, how many would do better (only with PROS in state.py).
say.json, written by hand after reading the results, may hold: {"lead", "head": {section: title}, "say": {section: [paragraphs]}, "picks": [[task, caption, level]], "ex": {kind: [[task, level, mistake number]]}, "tour": [...]}. Everything else is written from the numbers, so it stays true as results come in. A section's text for one kind of assignment only goes under "section.e" or "section.h", and one for a single measure as well under "section.e.s"."""
import collections, itertools, json, math, os, pathlib, random, statistics as st, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import first, times
from model_name import MODEL
from state import GOING, PROS
REC, GDP, KINDS, MAP, SAY, OUT, PRO = [pathlib.Path(x) for x in sys.argv[1:8]]
X2 = json.loads(f.read_text()) if (f := OUT.parent / 'twice.json').exists() else {}  # twice.py: tasks that were done twice more
X3 = json.loads(f.read_text()) if (f := OUT.parent / 'twice_msg.json').exists() else {}  # twice_sum.py: finished pieces that were graded a second time
W3 = dict(e='everyday', h='demanding')
M = json.load(open(MAP)); SAY = json.load(open(SAY)) if str(SAY) != '-' else {}; KIND = json.load(open(KINDS)) if KINDS.exists() else {}
job = {t: M['jobs'][M['j'][k]] for k, t in enumerate(M['id'])}; fam = [f['s'] for f in M['fam']]; ASP = ['accuracy', 'coverage', 'judgment', 'clarity', 'finish']
LV = {'e': 'everyday', 'h': 'demanding'}; OUTSIDE = pathlib.Path('/mnt/shared/outside/two_judges.json')  # what judges from other companies said
def load(p):
    r = json.loads(p.read_text()); t = times.of(r)
    if not t: return None  # nobody has said yet what is left to do
    r['m'] = sum(x[1] for x in r['mistakes']); r['b'] = sorted(v['better'] for v in r['votes'])[1]; r['t'] = t['left']; r['h'] = t['h']; r['s'] = max(0, t['h'] - t['left'] / 60); r['read'] = t['reading']; r['asp_'] = [sorted(v['asp'][k] for v in r['votes'])[1] for k in range(5)]; return r
R = {k: {int(p.parent.name): r for p in sorted((REC / k).glob('*/rec.json')) if (r := load(p))} for k in 'eh'}
SIGN = {'better': 1, 'about the same': 0, 'worse': -1}
def piece(q):
    """one piece of work on a GDPval request; None until it has every answer"""
    if not all(x.exists() for x in (q / 'j3.json', q / 'time.json', q.parent / 'hours.json')): return None
    J = {n: json.loads((q / f'{n}.json').read_text()) for n in ('c', 'j1', 'j2', 'j3')}; V = [J[f'j{k}'] for k in (1, 2, 3)]
    ms = [[x['what'], int(x['matters']), x['kind']] for x in J['c']['mistakes']]
    t = times.rule(times.tally([[x['hours'], ''] for x in json.loads((q.parent / 'hours.json').read_text())['votes']], [times.slim(x) for x in json.loads((q / 'time.json').read_text())['votes']]), ms, times.answers('gdp', q.parent.name, ms))
    if not t: print('findings: the minutes for a confirmed mistake are missing:', q.parent.name, q.name); return None
    return dict(m=sum(x[1] for x in ms), b=sorted(v['better'] for v in V)[1], t=t['left'], h=t['h'], mistakes=ms, asp_=[sorted(SIGN[v[a]] for v in V)[1] for a in ASP])
G = {v: {q.parent.name: r for q in sorted(GDP.glob(f'*/{v}')) if (r := piece(q))} for v in ('human', 'real', 'op45', 'op47')}
BANDS = dict(t=lambda v: 5 if v < .05 else 4 if v < 15.5 else 3 if v < 45.5 else 2 if v < 120.5 else 1, m=lambda v: 5 if v < .5 else 4 if v < 1.5 else 3 if v < 3.5 else 2 if v < 6.5 else 1, b=lambda v: 5 if v < 9.5 else 4 if v < 14.5 else 3 if v < 24.5 else 2 if v < 49.5 else 1)
def lv(rs, w):
    c = [0] * 6
    for r in rs: c[BANDS[w](r[w])] += 1
    return c
SHOWN = 'tmb' if PROS else 'tm'
def three(rs): rs = list(rs); return dict(n=len(rs), lv={w: lv(rs, w) for w in SHOWN}, av={w: round(st.mean(r[w] for r in rs), 4) for w in SHOWN}, saved=round(1 - sum(r['t'] for r in rs) / 60 / sum(r['h'] for r in rs), 4))
def rank(x):
    o = sorted(x); return [(o.index(v) + len(o) - 1 - o[::-1].index(v)) / 2 for v in x]
def rho(a, b):
    a, b = rank(a), rank(b); ma, mb = st.mean(a), st.mean(b); d = (sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b)) ** .5; return sum((x - ma) * (y - mb) for x, y in zip(a, b)) / d if d else 0
def chance(lab, val, n=2000):
    """how often shuffled labels set the groups as far apart as they are"""
    rk = rank(val); m = st.mean(rk); tot = sum((x - m) ** 2 for x in rk); rnd = random.Random(1); lab = list(lab); hit = 0
    def apart(l):
        s, c = collections.Counter(), collections.Counter()
        for a, b in zip(l, rk): s[a] += b; c[a] += 1
        return sum(s[k] ** 2 / c[k] for k in c)
    h = apart(lab)
    for _ in range(n): rnd.shuffle(lab); hit += apart(lab) >= h - 1e-9
    return (hit + 1) / (n + 1), (h - len(rk) * m * m) / tot if tot else 0
def mates(jobs):
    """of the other tasks of the same job, and of the tasks of other jobs, how many needed no human effort where one task needed none. jobs: lists of results. Every such task counts once, however many its job has"""
    n, k = sum(map(len, jobs)), sum(not r['t'] for v in jobs for r in v); same, rest = [], []
    for v in jobs:
        f = sum(not r['t'] for r in v)
        if len(v) > 1: same += [(f - 1) / (len(v) - 1)] * f; rest += [(k - f) / (n - len(v))] * f
    return (st.mean(same), st.mean(rest)) if same else (0, 0)
pc = lambda k, n: f'{round(100 * k / n)}%'; one = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.') if v < 9.95 else f'{v:.0f}'
def real(r, n): return abs(r) > 2.58 / max(1, n - 1) ** .5
def size(r): return 'weak' if abs(r) < .2 else 'modest' if abs(r) < .4 else 'clear' if abs(r) < .6 else 'strong'
NUM = ['no', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten']; num = lambda k: NUM[k] if k < 11 else f'{k:,}'
H, P, N, out = {}, {}, {}, {}; E, D = R['e'], R['h']; gr = {k: list(v.values()) for k, v in G.items()}; free = lambda rs: sum(not r['t'] for r in rs); av = lambda rs, x='t': st.mean(r[x] for r in rs)
mns = lambda v: 'no minutes' if v < .05 else 'less than a minute' if v < .95 else '1 minute' if v < 1.5 else f'{round(v)} minutes' if v < 89.5 else f'{one(v / 60)} hours'
some = lambda v: 'nothing' if v < .05 else mns(v)
hrs = lambda v: mns(60 * v) if v < .95 else '1 hour' if one(v) == '1' else f'{one(v)} hours'
out['n'] = {k: len(v) for k, v in R.items()}; out['jobs'] = {k: len({job[i]['c'] for i in v}) for k, v in R.items()}

# ---- people and AI by the same measures
import team2
bars = []; long = lambda R: f'typically {st.median(r["h"] for r in R.values()):g} hours each'  # for a person, by the estimates
if E: bars.append(dict(who='ai', k='The AI, everyday work', sub=f'{len(E):,} O*NET tasks, {long(E)}', **three(E.values())))
if D: bars.append(dict(who='ai', k='The AI, demanding work', sub=f'{len(D):,} O*NET tasks, {long(D)}', **three(D.values())))
both = [i for i in G['human'] if i in G['real']]
if len(both) > 20:
    bars += [dict(who='ai pro', k='The AI, requests from real professionals', sub=f'{len(both)} GDPval tasks', **three(G['real'][i] for i in both)), dict(who='people', k='Professionals, the same requests', sub=f'{len(both)} GDPval tasks', **three(G['human'][i] for i in both))]
    few = lambda hu: dict(n=len(hu), t=round(av(hu), 4), left=round(av(hu), 4), m=round(av(hu, 'm'), 1), **(dict(b=round(av(hu, 'b'))) if PROS else {}), free=round(free(hu) / len(hu), 3)); json.dump(dict(few(gr['human']), pair=few([G['human'][i] for i in both])), open(PRO, 'w'))  # all pieces by professionals; pair: those on the requests that this AI finished too, as in the figure
    AP, HU = bars[-2:]; TP = team2.pro(both)  # what the factory made of the AI's pieces on these requests
    if TP: bars.insert(-1, dict(who='ai', k='A team of AIs, the same requests', sub=f'{"the same tasks" if len(TP) == len(both) else f"{len(TP)} of these tasks"}, after two rounds of review', **three(TP.values()))); TP = bars[-2]
    # our own everyday assignments for the jobs of these requests: are they easier for the AI than what professionals are asked to do?
    code_ = {j['t']: j['c'] for j in M['jobs']} | {'Buyers and Purchasing Agents': '13-1023.00'}; asked_ = {str(x['id']): code_.get(x['occ']) for x in json.load(open(pathlib.Path(__file__).resolve().parent / 'gdpval.json'))}
    like_ = {asked_[i] for i in both} - {None}; ours_ = [r for i, r in E.items() if job[i]['c'] in like_]
    if len(ours_) > 100: out['alike'] = dict(jobs=len(like_), n=len(ours_), free=round(free(ours_) / len(ours_), 4), asked=len(both), pro=round(free([G['real'][i] for i in both]) / len(both), 4))
out['bars'] = bars
H['all'] = f'{pc(free(E.values()), len(E))} of the everyday work needed no human effort' if E else 'What is left for a person to do'
P['all'] = ['Two things have to be true of a piece that needs no human effort. Three AI judges, each alone, said what a person would still have to do before it could be used, and the middle answer was “nothing”. And our testers had confirmed no mistake that matters. Where the judges left nothing to do but such a mistake was confirmed, the minutes to put it right count.']
let = sum(1 for r in E.values() if not r['t'] and r['mistakes'])
if let: P['all'].append(f'It does not mean flawless. In {let:,} of these {free(E.values()):,} tasks the testers found slips that would do no harm.')
CK = pathlib.Path('/home/study/msg/sum_check.json'); CK = json.loads(CK.read_text()) if CK.exists() else []  # random tasks that were graded a second time with the AI's message at hand (code/message/sum.py check)
WM = {k: st.mean(bool(r.get('msg')) for r in R[k].values()) if R[k] else 0 for k in 'eh'}; helps = 0  # how many of the results were graded with the message at hand
if len(CK) >= 100 and WM['e'] < .5:
    u, v = [100 * sum(bool(x[q]['none']) and not x[q]['m'] for x in CK) / len(CK) for q in ('g3nomsg', 'g3')]; helps = u - v
    if v < u - 2: N.setdefault('all', []).append(f'In most everyday tasks the graders did not see the message that comes with the files, because work by people has none. That helps the AI. When {len(CK)} random tasks were graded again with the message, {v:.0f}% needed no human effort, against {u:.0f}% without it. A message can hold mistakes too. The other everyday tasks will be graded again in the same way.')
elif WM['e'] > .98:
    N.setdefault('all', []).append('The graders had the AI’s message in front of them as well as its files, and a message can hold mistakes too. Work by people comes without one.')  # the earlier figures, from the files alone, are for the paper (the author of the study, 2026-12-12)
if len(bars) > 2: P['all'].append(f'Work by people went through the same test. Experienced professionals made these {HU["n"]} pieces for OpenAI’s GDPval study. {pc(HU["lv"]["t"][5], HU["n"])} of them needed no more human effort, and the average one had {mns(HU["av"]["t"])} of work left. So the bar is high. Of the AI’s attempts at the same requests, {pc(AP["lv"]["t"][5], AP["n"])} needed none, and {mns(AP["av"]["t"])} were left on average.' + (f' After two rounds of review by other AIs, {pc(TP["lv"]["t"][5], TP["n"])} needed none, and {mns(TP["av"]["t"])} were left.' if TP else '') + (f' Of our own everyday assignments for the same {AL["jobs"]} jobs, {100 * AL["free"]:.0f}% needed none after one try, so they are probably easier for an AI than real requests are.' if (AL := out.get('alike')) and AL['free'] > AP['lv']['t'][5] / AP['n'] + .1 else ''))

if E:
    H['all2'] = f'An everyday task has {"about one mistake" if one(av(E.values(), "m")) == "1" else one(av(E.values(), "m")) + " mistakes"} that matter{"s" if one(av(E.values(), "m")) == "1" else ""}, on average'
    P['all2'] = [f'A mistake matters if someone who relies on the work would be misled, held up or harmed by it. Two AI inspectors look for mistakes, and a third AI checks every report against the files. In {pc(sum(not r["m"] for r in E.values()), len(E))} of the everyday tasks there was none.' + (f' On the GDPval requests the AI averages {one(AP["av"]["m"])}, and the professionals {one(HU["av"]["m"])}.' if len(bars) > 2 else '')] + ([f'Three more judges pictured 100 experienced people doing the same task, and said how many of them would hand in something better. For the middle everyday task the answer is {st.median(r["b"] for r in E.values()):.0f}.'] if PROS else [])
    RF = (json.loads(OUTSIDE.read_text()).get('referee') or {}) if OUTSIDE.exists() else {}; RM = (RF.get('with_list') or {}).get('mistakes')
    R3 = pathlib.Path(os.environ.get('EVERYDAY_MSG') or OUTSIDE.parent / 'everyday_msg') / 'ranges.json'; R3 = ((json.loads(R3.read_text()).get('with_message') or {}).get('ruled') or {}) if WM['e'] > .98 and R3.exists() else {}; new3 = R3.get('tasks', 0) >= 50 and bool(R3.get('neutral'))  # asked again with the AI's message (second2.py)
    if new3: RF, RM = dict(tasks=R3['tasks']), dict(neutral=R3['neutral']['mistakes']['mean'], normal=R3['ours']['mistakes']['mean'])
    if RF.get('tasks', 0) >= 50 and RM: P['all2'].insert(1, f'This count is low. For {RF["tasks"]} of the tasks, a strong AI from another company went through everybody’s reports, those of our testers and those of testers from other companies. By its ruling there are {RM["neutral"]:.1f} mistakes that matter per task, where ours had {RM["normal"]:.1f}{", both from the files alone" if WM["e"] > .98 and not new3 else ""}.')

# ---- the work after another look, and after review by more AIs (a test on 200 tasks drawn at random)
if E and D and (q := team2.read(WM['e'] > .98, R)): out['team'], H['team'], P['team'], N['team'] = q
if X3: out['again'] = {k: dict(n=v['n'], moves=v['moves']) for k, v in X3.items() if v.get('moves')}  # what grading the same work a second time does to the minutes, for the team's section (team_more.js)

# ---- side by side
PF = {'A clearly': 2, 'A slightly': 1, 'equal': 0, 'B slightly': -1, 'B clearly': -2}; side = []; HUMAN = dict(op45=.631, op47=.803); NAME = dict(real='The AI on this map', op47='Claude Opus 4.7', op45='Claude Opus 4.5')
for v in ('real', 'op47', 'op45'):
    mid = []
    for d in GDP.iterdir():
        s = []
        for k in (1, 2, 3):
            f = d / f'side3_human_{v}_{k}.json'
            if f.exists(): x = json.loads(f.read_text()); z = PF[x['prefer']]; s.append(z if x['A'] == v else -z)
        if len(s) == 3: mid.append(sorted(s)[1])
    if len(mid) > 20: n = len(mid); side.append(dict(v=v, k=NAME[v], n=n, win=round(sum(m > 0 for m in mid) / n, 4), tie=round(sum(m == 0 for m in mid) / n, 4), lose=round(sum(m < 0 for m in mid) / n, 4), **({'human': HUMAN[v]} if v in HUMAN else {})))
if side:
    out['side'] = side; w = {s['v']: s['win'] + s['tie'] for s in side}; H['side'] = 'Side by side, the graders nearly always prefer this AI’s work' if w.get('real', 0) > .9 else 'Side by side with a professional’s work'
    P['side'] = ['On each GDPval task, three graders saw two unlabeled pieces, one by a professional and one by an AI, and chose the one that would serve the person who asked better.']
    gap = [round(100 * (w[v] - HUMAN[v])) for v in HUMAN if v in w]
    if len(gap) == 2: lo, hi = sorted(gap); P['side'].append(f'For two older models, human experts have made the same choice. The graders here sided with the AI {f"{lo} to {hi}" if lo != hi else lo} points more often than those experts did.' + (' So they lean toward AI work, and the comparisons with people on this page flatter the AI somewhat.' if lo > 3 else ' That is close, so the graders seem to judge much as people do.' if hi < 6 else '') + ' This AI has not been compared by human experts yet, and the graders are the same model as the worker.')
    if len(gap) == 2 and lo > 3 and len(bars) > 2:  # the first comparison with people on the page says so too
        own = ' Of our own everyday assignments'; lean = ' The judges lean toward AI work, so the real gap to the professionals is probably smaller.'; P['all'] = [q if not q.startswith('Work by people went through the same test') else q.replace(own, lean + own) if own in q else q + lean for q in P['all']]

# ---- the same tasks, everyday and demanding
two = [i for i in E if i in D]
if len(two) >= 40:
    T = {w: [[0] * 6 for _ in range(6)] for w in SHOWN}
    for i in two:
        for w in SHOWN: T[w][BANDS[w](E[i][w])][BANDS[w](D[i][w])] += 1
    out['pairs'] = T; a, b = free(E[i] for i in two), free(D[i] for i in two); H['hard'] = 'Make the same task harder, and people have more left to do' if b < .7 * a else 'The same tasks, made harder'
    P['hard'] = [f'{len(two):,} tasks were tried twice: once as an ordinary request, and once as the most demanding version of that work, with complications hidden in the files. {pc(a, len(two))} needed no human effort the first time, and {pc(b, len(two))} the second.', f'On average, {mns(av([E[i] for i in two]))} left for a person became {mns(av([D[i] for i in two]))}.' + (f' The time saved still went up, from {one(av([E[i] for i in two], "s"))} to {hrs(av([D[i] for i in two], "s"))} a task.' if av([D[i] for i in two], 's') > 1.2 * av([E[i] for i in two], 's') else '')]
    if WM['h'] > .5 > WM['e'] and helps > 2: N.setdefault('hard', []).append(f'{"A small part" if helps < 5 else "Part"} of the gap between the two comes from the grading. {"The" if WM["h"] == 1 else "Most of the"} demanding work was graded with the AI’s message at hand, and most of the ordinary work without it, which is worth about {helps:.0f} points.')
    # longer, or also harder? requests of the same size from both kinds; and what one version says about the other (checked against the paper's versions.py)
    lo, hi = 12, 20; near = lambda R: [r for r in R.values() if lo <= r['h'] <= hi]; x, y = near(E), near(D); hx, hy = (st.median(R[i]['h'] for i in two) for R in (E, D))
    if min(len(x), len(y)) >= 100 and free(x) / len(x) > free(y) / len(y) + .1: N.setdefault('hard', []).append(f'Part of {"it" if N.get("hard") else "the gap between the two"} is size. The middle demanding request would take a person about {one(hy)} hours, the middle ordinary one {one(hx)}. But at the same size, demanding requests still come out worse: of those that would take {lo} to {hi} hours, {pc(free(x), len(x))} of the ordinary ones needed no human effort, and {pc(free(y), len(y))} of the demanding ones.')
    x, y = [D[i] for i in two if not E[i]['t']], [D[i] for i in two if E[i]['t']]
    if min(len(x), len(y)) >= 100 and free(x) / len(x) > free(y) / len(y) + .03: N.setdefault('hard', []).append(f'One version says only a little about the other. Of the tasks that needed no human effort as ordinary requests, {pc(free(x), len(x))} also needed none as demanding ones. Of the rest, {pc(free(y), len(y))} needed none.')

# ---- against typical work, one aspect at a time
TELL = dict(accuracy='facts and figures are right', coverage='everything asked for is there', judgment='the right priorities, and advice that would work', clarity='the reader finds what matters', finish='layout, drawing, sound and wording')
if E and PROS:
    rs = list(E.values()); out['asp'] = sorted([[a.capitalize(), TELL[a], [round(sum(r['asp_'][k] == s for r in rs) / len(rs), 4) for s in (1, 0, -1)]] for k, a in enumerate(ASP)], key=lambda x: -x[2][0]); t, u = out['asp'][0], out['asp'][-1]
    H['asp'] = f'Strongest in {t[0].lower()}, weakest in {u[0].lower()}'; P['asp'] = [f'Three judges compared each everyday piece with what experienced people in that job usually hand in. They put the AI ahead on {t[0].lower()} in {round(100 * t[2][0])}% of the tasks, and on {u[0].lower()} in {round(100 * u[2][0])}%.', 'This rests on an AI’s idea of usual work, not on a real piece beside it.']

# ---- kinds of mistakes
KD = {'fact or figure': ['Got a fact or figure wrong', 'A miscalculation, or a source misread.'], 'reasoning or advice': ['Reasoned badly or gave poor advice', 'A conclusion the files do not support, or a plan that would not work.'], 'missing': ['Left out something that was asked for', 'A part, a warning or an answer was not there.'], 'does not work': ['Handed in something that does not work', 'Formulas, code, links or files that fail when used.'], 'layout or craft': ['Was badly laid out or drawn', 'Overlaps, unreadable parts, drawing or sound below the standard of the trade.'], 'wording': ['Said it wrongly', 'Wording that misleads or confuses.']}
cols = [('The AI, everyday work', 'e', E.values())] + ([('The AI, demanding work', 'h', D.values())] if len(D) > 30 else []) + ([('Professionals, GDPval', 'p', [G['human'][i] for i in both])] if len(both) > 20 else [])  # the requests that this AI finished too, as everywhere on this page
if E:
    rows = []
    for k, (n, d) in KD.items():
        v = [round(sum(any(x[1] and x[2] == k for x in r['mistakes']) for r in rs) / len(rs), 4) for *_, rs in cols]; pick = [[i, x[0], l] for i, l, q in SAY.get('ex', {}).get(k, []) if i in R[l] for x in R[l][i]['mistakes'] if x[1] and x[2] == k and q in x[0]][:1]
        used = {r['ex'][0][0] for r in rows if r['ex']}; pick = pick or [[i, x[0], l] for l in 'eh' for i, r in R[l].items() for x in r['mistakes'] if x[1] and x[2] == k and 90 < len(x[0]) < 260 and i not in used][:1]; rows.append(dict(k=n, d=d, v=v, ex=pick, id=k))
    rows.sort(key=lambda r: -r['v'][0]); out['kinds'] = dict(cols=[c[:2] for c in cols], rows=rows); a, b = rows[0], rows[1]; low = lambda r: r['k'][0].lower() + r['k'][1:]
    H['kinds'] = 'What kinds of mistakes'; P['kinds'] = [f'The bars show how many pieces had at least one mistake of each kind that matters. In everyday work, the AI most often {low(a)} ({round(100 * a["v"][0])}% of tasks), then {low(b)} ({round(100 * b["v"][0])}%).']
    if len(cols) > 1 and cols[-1][0].startswith('Prof'): c = max(rows, key=lambda r: r['v'][-1]); P['kinds'].append(f'The professionals most often {low(c)} ({round(100 * c["v"][-1])}% of pieces).')

# ---- time
if E:
    hs, left = sum(r['h'] for r in E.values()), sum(r['t'] for r in E.values()) / 60; mid = lambda k: st.median(r[k] for r in E.values()); about = lambda v: f'{round(v, -1 if v > 99 else 0):,.0f}'
    out['time'] = dict(h=round(hs, 1), left=round(left, 1), ai=round(sum(r['secs'] for r in E.values()) / 3600, 1), n=len(E), read=round(sum(r['read'] for r in E.values()) / 60, 1)); HH = [st.median(x['hours'] for x in json.loads(p.read_text())['votes']) for p in pathlib.Path('/mnt/shared/time/hours').glob('[0-9]*.json')]
    if len(HH) == 220: out['time']['check'] = [['Three AI agents', [round(x, 2) for x in st.quantiles(HH, n=4, method='inclusive')]], ['The study’s professionals', [2.38, 5, 10]]]  # GDPval paper, table 3
    full = lambda h: f'{h / 2000:.0f} years' if h > 19000 else f'{h / 2000:.1f} years' if h > 2900 else 'a year' if 1900 < h < 2100 else f'{round(h * 12 / 2000)} months'  # one person's full-time work, 2,000 hours a year
    H['time'] = f'{about(hs)} hours of work, {about(left)} left for people'; P['time'] = [f'By the estimates of AI judges, the {len(E):,} everyday tasks would take people {about(hs)} hours, about {full(hs)} of full-time work for one person. After the AI, {about(left)} of these hours are left, about {full(left)}. The AI itself needed {round(mid("secs") / 60)} minutes for the middle task, and a person would need about {one(mid("h"))} hours.']
    if len(two) >= 100:  # the same tasks, everyday and demanding; the picture is drawn in the page (hoursFig in findings.js)
        x, y = [E[i] for i in two], [D[i] for i in two]; gx, gy, q = av(x, 's'), av(y, 's'), av(y, 'h') / av(x, 'h'); longer = 'more than twice as long' if 2 < q < 2.75 else 'about twice as long' if 1.8 < q <= 2 else f'{q:.1f} times as long'
        if gy > 1.2 * gx: H['time'] = 'On harder work, the AI saves more hours'; P['time'].append(f'The picture shows the {len(two):,} tasks that were tried both ways. The demanding versions would take people {longer}. They also leave more to do, {mns(av(y))} a task instead of {round(av(x))}. But the AI still saves {hrs(gy)} a task on them, and {one(gx)} on the ordinary requests.')
        P['time'].append(f'Reading the AI’s work takes time too: by the judges’ estimate, {round(av(x, "read"))} minutes a task for the ordinary requests and {round(av(y, "read"))} for the demanding ones. The picture shows that in gray. Here and on the map, it is not taken off the hours saved.')
    P['time'] += ['O*NET does not say how long tasks take. The hours for a person are estimates by three AI agents who saw only the request. The same agents also put a time on the 220 public GDPval requests, for which that study <a href="https://arxiv.org/html/2510.04374v1" target="_blank" rel="noopener">reports hours from professionals</a>. The middle request comes out at 5 hours in both. The longest ones were estimated too short.'] + ([] if len(two) >= 100 else [f'Reading the AI’s work is not counted. The judges put that at about {round(mid("read"))} minutes for the middle task, or {about(out["time"]["read"])} hours for all of them.'])

# ---- kind of work
WORK = dict(record=['Records and forms', 'Logs, registers, filings, ledgers'], calc=['Calculation and analysis', 'Estimates, forecasts, engineering and statistics'], plan=['Plans and schedules', 'Rosters, routes, work and lesson plans, orders'], judge=['Reviews and decisions', 'Inspections, grading, diagnoses, choosing a supplier'], write=['Writing', 'Articles, briefs, letters, guides, translations'], draw=['Drawing and design', 'Plans, artwork, layouts, maps, music'], code=['Software and data', 'Programs, databases, queries, machine programs'])
type_ = {}; LIM = .01; out['test'] = {}
for l, RR in R.items():
    if len(RR) < 60: continue
    ids = list(RR); B = [RR[i]['t'] for i in ids]
    pf = chance([job[i]['f'] for i in ids], B); gf = collections.defaultdict(list); [gf[job[i]['f']].append(RR[i]) for i in ids]; big = sorted((av(v), av(v, 'm'), k) for k, v in gf.items() if len(v) >= 8); out['test'][l] = dict(fam=[round(x, 4) for x in pf])
    if pf[0] > LIM or len(big) < 3:
        H['fam.' + l] = 'No field of work stands out' if pf[0] > .1 else 'No field of work clearly stands out'
        P['fam.' + l] = ['Tasks inside one family differ far more than the families do. Gaps as wide as these would ' + ('often turn up by chance, so this is not a ranking.' if pf[0] > .1 else f'turn up by chance about {max(2, round(100 * pf[0]))} times in 100, so the order is not firm.')]
    else: H['fam.' + l] = f'{fam[big[0][2]]} at the top, {fam[big[-1][2]].lower()} at the bottom'; P['fam.' + l] = [f'Left for a person, per task: {some(big[0][0])} in {fam[big[0][2]].lower()}, {some(big[-1][0])} in {fam[big[-1][2]].lower()}. Differences this large between families would rarely come up by chance, but tasks inside one family still differ far more.']
    # the same three sections by the hours saved: nearly all of the time is saved almost everywhere, so the hours follow how long the work takes
    sv = sorted((av(v, 's'), k) for k, v in gf.items() if len(v) >= 8); part = [1 - sum(r['t'] for r in v) / 60 / sum(r['h'] for r in v) for v in gf.values() if len(v) >= 8]; low_ = math.floor(100 * min(part) + .5) if part else 0; hi_ = math.floor(100 * max(part) + .5) if part else 0; name = lambda k: fam[k][0].lower() + fam[k][1:]; spread = f'{low_}% or more' if low_ >= 95 else f'{low_} to {hi_}%'
    if len(sv) >= 3: H[f'fam.{l}.s'] = f'Most hours saved in {name(sv[-1][1])}, fewest in {name(sv[0][1])}'; P[f'fam.{l}.s'] = [f'Saved on each task: {hrs(sv[-1][0])} in {name(sv[-1][1])}, {hrs(sv[0][0])} in {name(sv[0][1])}.' + (f' The share of the time that the AI saves is much the same everywhere, {spread} in every family. So the hours follow how long the work takes.' if hi_ - low_ <= 8 else f' The share of the time that the AI saves goes from {low_}% to {hi_}%.')]
    K = {i: KIND[f'{l}{i}'] for i in ids if f'{l}{i}' in KIND}
    if len(K) > .95 * len(ids):
        g = collections.defaultdict(list); [g[k].append(i) for i, k in K.items()]; o = sorted(g, key=lambda k: av([RR[i] for i in g[k]])); type_[l] = [[*WORK[k], g[k]] for k in o]; pt = chance([K[i] for i in K], [RR[i]['t'] for i in K]); out['test'][l]['type'] = [round(x, 4) for x in pt]; bg = [k for k in o if len(g[k]) >= 12] or o; a, b = bg[0], bg[-1]
        H['type.' + l] = f'{WORK[a][0]} at the top, {WORK[b][0].lower()} at the bottom' if pt[0] <= LIM else 'Kinds of work differ little'; P['type.' + l] = [f'Left for a person, per task: {some(av([RR[i] for i in g[a]]))} for {WORK[a][0].lower()}, {some(av([RR[i] for i in g[b]]))} for {WORK[b][0].lower()}.' + (' Gaps as wide as these would rarely come up by chance.' if pt[0] <= LIM else ' Gaps as wide as these would often come up by chance.')]
        bs = sorted((av([RR[i] for i in g[k]], 's'), k) for k in bg); H[f'type.{l}.s'] = f'Most hours saved on {WORK[bs[-1][1]][0].lower()}, fewest on {WORK[bs[0][1]][0].lower()}'; P[f'type.{l}.s'] = [f'Saved on each task: {hrs(bs[-1][0])} for {WORK[bs[-1][1]][0].lower()}, {hrs(bs[0][0])} for {WORK[bs[0][1]][0].lower()}.']
    z = [(job[i]['z'], RR[i]['t']) for i in ids if job[i]['z']]; w = [(job[i]['w'], RR[i]['t']) for i in ids if job[i]['w']]; qz, qw = rho(*zip(*z)), rho(*zip(*w)); out['test'][l].update(zone=round(qz, 3), pay=round(qw, 3)); rz, rw = real(qz, len(z)), real(qw, len(w))
    H['who.' + l] = 'More schooling, harder for the AI' if rz and qz > 0 else 'Better paid work is harder for the AI' if rw and qw > 0 else 'Schooling and pay make little difference' if not (rz or rw) else 'Less schooling, harder for the AI' if rz else 'Worse paid work is harder for the AI'
    P['who.' + l] = [f'{f"Both links are {size(qz)}" if size(qz) == size(qw) else f"The link is {size(qz)} for schooling and {size(qw)} for pay"} (rank correlations of {qz:.2f} and {qw:.2f} with the minutes left for a person, where 1 would be a perfect match).' if rz or rw else f'Work for highly trained or well paid jobs comes out about as well as the rest (rank correlations of {qz:.2f} for schooling and {qw:.2f} for pay).']
    zs, ws = ([(job[i][k], RR[i]['s']) for i in ids if job[i][k]] for k in 'zw'); sz, sw = rho(*zip(*zs)), rho(*zip(*ws)); least, most = ([s for p, s in ws if c(p)] for c in (lambda p: p < 45e3, lambda p: p >= 95e3))
    if min(sz, sw) > .2 and min(len(least), len(most)) >= 20: H[f'who.{l}.s'] = 'More schooling, more hours saved'; P[f'who.{l}.s'] = [f'Jobs that ask for more schooling or pay more have longer tasks, and the AI saves nearly all of that time. In jobs that pay under $45,000 it saves {hrs(st.mean(least))} a task, and in jobs over $95,000 {hrs(st.mean(most))}.', f'Both links are {size(sz)} (rank correlations of {sz:.2f} and {sw:.2f} with the hours saved).' if size(sz) == size(sw) else f'The link is {size(sz)} for schooling and {size(sw)} for pay (rank correlations of {sz:.2f} and {sw:.2f} with the hours saved).']
    J = collections.defaultdict(list); [J[job[i]['c']].append(RR[i]) for i in ids]; multi = [v for v in J.values() if len(v) > 1]
    if len(multi) >= 12:
        inn, ous = mates(list(J.values())); tie = (inn - ous) / (1 - ous) if ous < 1 else 0; out['test'][l]['jag'] = [round(x, 4) for x in (inn, ous, tie)]  # tie: 0 if the job says nothing, 1 if all tasks of a job come out alike
        H['jag.' + l] = 'Results swing inside a single job'; P['jag.' + l] = [f'Take a task that needed no human effort, and then another task from the same job. {pc(inn, 1)} of the time, that one needed none either. For a task from a different job it is {pc(ous, 1)}. So the job says {"very little" if tie < .05 else "little" if tie < .2 else "something, but not much," if tie < .4 else "a good deal"} about how the next task will go.']
        if l == 'e' and X2.get('n', 0) >= 100: P['jag.e'].append(f'A good part of this is luck, in the work or in the grading. {X2["n"]} tasks drawn at random were done twice more. When another agent did the same assignment, whether any human effort was needed came out the same for {X2["again"]}% of them, and with a newly written assignment for the same task for {X2["new"]}%. Answers dealt out at random would agree for {X2["chance"]}%.' + (f' The averages hold: {X2["none"][0]:.0f}% of these tasks needed no human effort the first time, and {X2["none"][1]:.0f}% and {X2["none"][2]:.0f}% the other times{", all by the files alone" if WM["e"] > .98 else ""}.' if max(X2['none']) - min(X2['none']) < 4 else ''))
        if l in X3: P['jag.' + l].append(f'{"Part of it lies in the grading alone" if len(P["jag." + l]) > 1 else "Part of this is luck in the grading"}. When {X3[l]["n"]} finished {W3[l]} pieces, drawn at random, were graded a second time from the start, whether any human effort was needed came out the same for {X3[l]["same"]:.0f}% of them. Answers dealt out at random would agree for {X3[l]["chance"]:.0f}%.')
    sh = {}; [sh.setdefault(M['jobs'][M['j'][k]]['c'], []).append(M['k'][k] == 0) for k in range(len(M['id']))]; js = list(J); dot = ' Each dot is a job' + (', and most rest on a single task, so one dot alone says little.' if st.median(len(v) for v in J.values()) < 2 else '.')
    size_ = rho([st.mean(sh[c]) for c in js], [av(J[c], 'h') for c in js]) if len(js) > 30 else 0
    for w, k, what, how in (('t', '', 'how much is left for a person', '{} of a person’s time is left'), ('s', '.s', 'the hours that the AI saves', '{} hours the AI saves'), ('m', '.m', 'the mistakes that matter', '{} mistakes that matter the AI makes')):  # the height of the dots follows the chosen measure
        q = rho([st.mean(sh[c]) for c in js], [av(J[c], w) for c in js]) if len(js) > 30 else 0; rq = real(q, len(js)); out['test'][l]['share' + k] = round(q, 3); on = 'in' if w == 'm' else 'on'
        H[f'jobs.{l}{k}'] = ('Desk jobs do not save more hours' if not rq else 'More hours saved in desk jobs' if q > 0 else 'Fewer hours saved in desk jobs') if w == 's' else 'Desk jobs are not easier for it' if not rq or q > 0 else 'It does better in jobs that are mostly at a desk'
        P[f'jobs.{l}{k}'] = [(f'How much of a job happens at a computer says little about {what} {on} its computer tasks (rank correlation {q:.2f}).' if not rq else f'The more of a job happens at a computer, the {how.format("more" if q > 0 else "less" if w == "t" else "fewer")} {on} each of its computer tasks. The link is {size(q)} (rank correlation {abs(q):.2f}, where 1 would be a perfect match).' + (' Those tasks are also longer.' if w != 's' and q > 0 and size_ > .2 else '')) + dot]
if type_: out['type'] = type_
H['who'] = 'By schooling and pay'; P['picks'] = ['Some that show the range.']; H['picks'] = 'Worth a look'
out['lead'] = SAY.get('lead') or f'An AI agent did {len(E):,} everyday tasks from {out["jobs"]["e"]:,} jobs' + (f', and {len(D):,} demanding ones' if D else '') + '. Other agents tested the work and said what a person would still have to do. All of them run on ' + MODEL + ', and no person has checked the results.'
out['head'] = {**H, **SAY.get('head', {})}; out['say'] = {**P, **SAY.get('say', {})}; out['note'] = N; out['picks'] = [x for x in SAY.get('picks', []) if x[0] in R[x[2] if len(x) > 2 else 'e']]
ok = lambda a: not a.startswith('task-') or int(a[5:].split('-')[0]) in R['h' if a.endswith('-demanding') else 'e']
NB = dict(free=pc(free(E.values()), len(E)), e_t=mns(av(E.values())), e_m=one(av(E.values(), 'm')), **(dict(e_b=f'{st.median(r["b"] for r in E.values()):.0f}') if PROS else {}), hours=about(hs), left=about(left), saved=f'{100 * (1 - left / hs):.0f}%') if E else {} # numbers the hand-written texts may ask for
if D: NB.update(h_free=pc(free(D.values()), len(D)), h_t=mns(av(D.values())), h_n=f'{len(D):,}'); NB['harder'] = (f'The AI is now trying a much more demanding version of each of these tasks: typically {st.median(r["h"] for r in D.values()):g} hours of work for a person, with complications hidden in the files. It has done {NB["h_n"]} so far.' if 'h' in GOING else f'The AI also tried a much more demanding version of these tasks: typically {st.median(r["h"] for r in D.values()):g} hours of work for a person, with complications hidden in the files.') + f' {NB["h_free"]} of them needed no human effort. The average one had {NB["h_t"]} left.'
if len(bars) > 2: NB.update(pro_n=HU['n'], pro_t=mns(HU['av']['t']), ai_t=mns(AP['av']['t']), pro_free=pc(HU['lv']['t'][5], HU['n']), pro_m=one(HU['av']['m']), ai_m=one(AP['av']['m']))
if E and D and av(D.values(), 's') > 1.2 * av(E.values(), 's'): NB['gains'] = f'Harder work also takes people longer, so there is more time to save. The colors now show how many hours the AI saves on each task. By the estimates of AI judges, the average is about {hrs(av(D.values(), "s"))} on these versions, and {one(av(E.values(), "s"))} on the everyday requests.'
todo = sum(k == 0 for k in M['k']) - len(E); never = len(json.loads((pathlib.Path(__file__).resolve().parent / 'noresult.json').read_text())['e']); done = 0 <= todo <= max(5, never)  # a handful that is still open, or stays without a result, does not make the run unfinished for a reader
NB['progress'] = ('An AI did every one of them.' if not todo else f'An AI did all but {["none", "one", "two", "three", "four", "five"][todo]} of them.') if done else f'An AI has done {len(E):,} of them so far, starting with one from every job.'
if E: NB['freeline'] = f'{NB["free"]} of the tasks it did came out that way.' if done else f'So far, {NB["free"]} of the tasks have come out that way.'
class Known(dict):
    def __missing__(s, k): raise KeyError(k)
def fill(x):
    try: return {**x, **{k: x[k].format_map(Known(NB)) for k in ('h', 'p') if k in x}}
    except KeyError: return None # a number that is not there yet: leave the stop out
tour = [y for y in (fill(x) for x in SAY.get('tour', []) if ok(x.get('at', ''))) if y]; out['tour'] = tour if len(tour) > 3 else None
out = {k: v for k, v in out.items() if v}; json.dump(out, open(OUT, 'w'), ensure_ascii=False, separators=(',', ':'))
print({k: out[k] for k in ('n', 'jobs', 'test', 'side', 'time') if k in out}); [print(f'\n## {k}: {h}\n' + '\n'.join(out['say'].get(k, []) + N.get(k, []))) for k, h in out['head'].items() if k in out['say']]
