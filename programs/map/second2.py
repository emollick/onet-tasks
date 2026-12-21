"""What judges from other companies said about the same work, for the site.
usage: second2.py <folder of the outside judges> <site folder> <folder for the tables> [table name without ending, default two_judges]
The rule of the map (times.py) holds for them too: no human effort is needed only where a judge leaves nothing to do and no mistake that matters was confirmed. The mistakes are those on the list that they had before them, our testers'. Where such a judge left nothing to do all the same, the minutes to put the mistakes right are those of our own judges (judge5.py), because these judges cannot be asked again.
Reads <table>.csv (one row per task: two judges drawn at random, and for some tasks a stronger one) and <table>.json (intervals),
and writes data/second.json (numbers), data/o<hash>.json (what each judge wrote; loaded when a task is opened) and other_judges.csv (one row for each step that a judge would still do)."""
import csv, glob, hashlib, json, os, pathlib, re, statistics, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); import first, times; from state import PROS
SRC, SITE, TAB = sys.argv[1:4]; NAME = sys.argv[4] if len(sys.argv) > 4 else 'two_judges'; CHUNK = 240  # tasks in one file of texts (60 before Dec 13; the map may have 512 files at most)
NAMES = {'terra': ('GPT-6.1 Terra', 'OpenAI'), 'ember': ('Muse Ember', 'Meta'), 'deepseek': ('DeepSeek V4.1 Flash', 'DeepSeek'), 'sol': ('GPT-6.2 Sol', 'OpenAI'), 'hydrogen': ('Gemini 4 Hydrogen', 'Google'), 'neon': ('Gemini 4 Neon', 'Google'), 'kimi': ('Kimi K3.1 Pro', 'Moonshot AI')}
KEYS = list(NAMES); DRAWN = 3
D = SITE + '/data/'; old = glob.glob(D + 'o????????.json')
def stop(why):
    """Without the outside judges the site must still work: leave no half data behind."""
    for f in old + [D + 'second.json', D + 'other_judges.csv', TAB + '/other_judges.csv']:
        if os.path.exists(f): os.remove(f)
    print('second: ' + why); sys.exit(0)
if not os.path.exists(f'{SRC}/{NAME}.csv'): stop('no table, left out')
rows = list(csv.DictReader(open(f'{SRC}/{NAME}.csv', encoding='utf-8'))); T = json.load(open(f'{SRC}/{NAME}.json')); NOW = json.load(open(D + 'results.json'))['e']
# These judges had only the files, and so had ours until every everyday task was graded again with the AI's message at hand (FINAL).
# Before that they are compared with our first gradings (first.py). RES: our answers from the files alone. BASE: our answers as the map showed them when these judges were asked, with the message only where the request wants something said in it, or leaves that open (ASKED). NOW: our answers on the map.
# After that they are compared with our answers on the map, by the list of mistakes that counts there: a mistake that matters which our checker has confirmed since then rules out "no human effort" for them too. AG: the tasks that two of these judges looked at again with the message and the new list, if the author of the study agreed to that (outside/everyday_msg: every task without a confirmed mistake that matters, and 99 drawn at random); for the others their first answers stay
F1 = {i: r for i, r in first.many('e', list(NOW)).items() if r}; ASKED = {str(i) for i in first.ASKED['e']}
RECS = pathlib.Path(os.environ.get('ONET_REC') or '/home/study/rec'); REC = RECS / 'e'  # another folder for a test copy
JUDGED = {r['task'] for r in rows}
def early(i):
    r = F1[i]; t = times.of(r)
    if not t: assert i in ASKED and i not in JUDGED, f'the minutes for a confirmed mistake are missing: first grading of {i}'; return NOW[i]  # not used anywhere: BASE takes the grading with the message for these
    a = sum(bool(x[1]) for x in r['mistakes']); return [a, sorted(v['better'] for v in r['votes'])[1], *NOW[i][2:6], round(t['h'], 1), len(r['mistakes']) - a, round(t['left'], 1), t['none']]
RES1 = {i: early(i) if i in F1 else NOW[i] for i in NOW}; FINAL = len(F1) > .98 * len(NOW); RES, BASE = (NOW, NOW) if FINAL else (RES1, {i: NOW[i] if i in ASKED else RES1[i] for i in NOW})
if FINAL and len(F1) < len(NOW): print('second: not graded again with the message:', [i for i in NOW if i not in F1][:20])
rec_ = lambda i: json.loads((REC / i / 'rec.json').read_text()); SEEN1 = {r['task']: F1.get(r['task']) or rec_(r['task']) for r in rows if r['task'] in NOW}; SEEN = {i: rec_(i) for i in SEEN1} if FINAL else SEEN1  # SEEN1: the gradings whose lists of mistakes these judges had the first time. SEEN: those whose lists count
said = lambda i: times.tally(SEEN1[i]['person'], SEEN1[i]['time'])['left']
far = [r['task'] for r in rows if r['task'] in NOW and (abs(said(r['task']) - float(r['our_minutes_left'])) > .11 or abs(RES1[r['task']][6] - float(r['our_hours_from_scratch'])) > .06)]
if far: print('second: our answers from the files alone differ from the table of the outside judges for', len(far), far[:8])
EM = pathlib.Path(os.environ.get('EVERYDAY_MSG') or SRC + '/everyday_msg'); AG = {}
if FINAL and (EM / 'all_tasks.csv').exists():
    A_ = [r for r in csv.DictReader(open(EM / 'all_tasks.csv', encoding='utf-8')) if r['task'] in NOW]; far = [r['task'] for r in A_ if NOW[r['task']][0] != int(r['our_mistakes_that_matter']) or NOW[r['task']][6] != float(r['our_hours_from_scratch'])]
    if far: print('second: everyday tasks graded differently here than in the table of the new answers:', len(far), far[:8])
    if len(far) > 8 or len(A_) < 800: print('second: LOOK the new answers about everyday tasks are left out')
    else: AG = {r['task']: r for r in A_ if r['outside_1_judge']}
    if AG and (lack := [i for i in JUDGED if i in NOW and i not in AG and not NOW[i][0]]): print('second: LOOK no new answers about', len(lack), 'tasks without a confirmed mistake that matters, so their first answers stay:', lack[:10])
STEP = re.compile(r'(.*?) \((\d+(?:\.\d+)?) min\)(?:; |$)', re.S); num = lambda x: float(x) if x not in ('', None) else None; tidy = lambda v: int(v) if float(v).is_integer() else round(v, 1)
TRACE = re.compile(r'[Tt]he-earlier-name|[Tt]he-account|session_0|cmsg_|/home/study|/mnt/|scratchpad|the-chat-system|onetcode|run\d/t')
def text(s):
    s = re.sub(r'\s+', ' ', s or '').strip(); assert not TRACE.search(s), s[:300]; return s
def vote(r, at, k='e', seen=SEEN):
    """one judge's answer about one task. k: e everyday, h demanding. seen: our gradings whose list of mistakes the judge had"""
    j = r[at + '_judge']
    if not j: return None
    left, m, h, todo = r[at + '_left'], num(r[at + '_minutes_left']), num(r[at + '_hours_from_scratch']), [(text(a), float(b)) for a, b in STEP.findall(r[at + '_to_do'] or '')]
    again = left == 'start again'; assert m is not None and h, (r['task'], at); assert (m == 0) == (left == 'nothing'), (r['task'], at, left, m)
    if again: m = h * 60
    held = len(times.bad(seen[r['task']]['mistakes'])) if m == 0 and r['task'] in seen else 0  # nothing left by this judge, but so many mistakes that matter were confirmed
    if held: a = times.answers(k, r['task'], seen[r['task']]['mistakes']); assert a, ('the minutes for a confirmed mistake are missing', r['task']); m = min(h * 60, statistics.median(sum(x for _, x in v) for v in a))
    return dict(j=j, m=m, h=h, why=text(r[at + '_why']), todo=todo, again=again, held=held)
def three(r, again=None, **seen): v = [vote(again or r, f'outside_{n}', **seen) for n in (1, 2)]; s = None if AG and not seen else vote(r, 'strong', **seen); return v + [s] if s and all(v) else v if all(v) else None  # no stronger judge looked at the new answers, so there it has no part
out, out1, texts, odd = {}, {}, {}, []  # out1: the answers of the first time, by the lists of that time
for r in sorted(rows, key=lambda r: int(r['task'])):
    if r['task'] not in RES: odd.append(r['task']); continue
    v = three(r, AG.get(r['task'])); out1[r['task']] = three(r, seen=SEEN1) if FINAL else v
    if not v: odd.append(r['task']); continue
    out[r['task']] = v; texts[r['task']] = [[x['why'], [[a, tidy(b)] for a, b in x['todo']]] for x in v]
if not out: stop('no task with two judges, left out')
# Demanding work: the first 838 of the run, about one from each job. Two of the same judges, drawn at random, had the files, the AI's message and our testers' list before them, so they are compared with our answers on the map.
# Where our checker had confirmed a mistake that matters the rule decides, so those tasks were not put to them, apart from the ones in a sample of 99 tasks drawn at random (demanding.csv), which were asked whatever was confirmed
HP = pathlib.Path(SRC) / 'demanding'; HNOW = json.load(open(D + 'results.json')).get('h') or {}; HREC = RECS / 'h'; HR, hout, htexts = [], {}, {}
if (HP / 'first_round.csv').exists() and len(HNOW) > 900:
    HR = [r for r in csv.DictReader(open(HP / 'first_round.csv', encoding='utf-8')) if r['task'] in HNOW]; HSEEN = {r['task']: json.loads((HREC / r['task'] / 'rec.json').read_text()) for r in HR if r['outside_1_judge']}
    far = [r['task'] for r in HR if HNOW[r['task']][0] != int(r['our_mistakes_that_matter']) or HNOW[r['task']][6] != float(r['our_hours_from_scratch'])]
    if far: print('second: demanding tasks graded differently here than in the table of the outside judges:', len(far), far[:8])
    if len(far) > 8 or len(HR) < 800: print('second: LOOK the demanding tasks of the outside judges are left out'); HR = []
    for r in sorted(HR, key=lambda r: int(r['task'])):
        if not r['outside_1_judge']: assert HNOW[r['task']][0] or r['task'] in far, ('nobody was asked about', r['task']); continue
        v = [vote(r, f'outside_{n}', 'h', HSEEN) for n in (1, 2)]; assert all(v), r['task']; hout[r['task']] = v; htexts[r['task']] = [[x['why'], [[a, tidy(b)] for a, b in x['todo']]] for x in v]
ids = list(out); made, chunk_of, hchunk = [], {}, {}
for texts_, of_ in ((texts, chunk_of), (htexts, hchunk)):
    L_ = list(texts_)
    for k in range(0, len(L_), CHUNK):
        part = L_[k:k + CHUNK]; b = json.dumps({i: texts_[i] for i in part}, ensure_ascii=False, separators=(',', ':')).encode(); n = 'o' + hashlib.sha1(b).hexdigest()[:8]
        open(f'{D}{n}.json', 'wb').write(b); of_.update({i: len(made) for i in part}); made.append(n)
for f in old:
    if os.path.basename(f)[:-5] not in made: os.remove(f)
# ---------- sums: ours is the middle of our three judges, theirs is every answer of the two drawn ones
of = lambda v: 5 if v < .05 else 4 if v < 15.5 else 3 if v < 45.5 else 2 if v < 120.5 else 1
mean = lambda a: sum(a) / len(a) if a else None; pct = lambda f, a: round(100 * mean([f(x) for x in a]), 2) if a else None
PAIR = [(i, x) for i in ids for x in out[i][:2]]; STRONG = [(i, out[i][2]) for i in ids if len(out[i]) > 2]; LR, LO = (RES1, out1) if FINAL and not AG else (RES, out)  # LR, LO: both sides by the same list in hand, for the figure on what they say about a list without mistakes or with slips only
bands = lambda a: [sum(1 for x in a if of(x) == l) for l in range(6)]
saved = lambda a: round(100 * (1 - sum(m for m, _ in a) / 60 / sum(h for _, h in a)), 2)
ours = lambda l, R: [(R[i][8], R[i][6]) for i in l]; theirs = lambda l, O: [(x['m'], x['h']) for i in l for x in O[i][:2]]
def both(l, R=RES, O=out): o, t = ours(l, R), theirs(l, O); return dict(n=len(l), us=[pct(lambda x: x[0] < .05, o), pct(lambda x: x[0] < 30.5, o), saved(o)], them=[pct(lambda x: x[0] < .05, t), pct(lambda x: x[0] < 30.5, t), saved(t)])
LIST = [('No mistake at all', lambda r: not r[0] and not r[7]), ('Only slips that do no harm', lambda r: not r[0] and r[7])]  # where a mistake that matters was confirmed, the rule decides and no judge
W = {k: [(i, x) for i, x in PAIR + STRONG if x['j'] == k] for k in KEYS}
S = dict(both(ids), jobs=len({r['job'] for r in rows if r['task'] in out}), bands=dict(us=bands([RES[i][8] for i in ids]), them=bands([x['m'] for _, x in PAIR])),
    list=[dict(both([i for i in ids if f(LR[i])], LR, LO), k=k) for k, f in LIST],
    judges=[dict(j=KEYS.index(k), n=len(w), strong=KEYS.index(k) >= DRAWN, them=[pct(lambda x: x[1]['m'] < .05, w), pct(lambda x: x[1]['m'] < 30.5, w), saved([(x['m'], x['h']) for _, x in w])], us=pct(lambda x: RES[x[0]][8] < .05, w)) for k, w in W.items() if w],
    strong=dict(n=len(STRONG), them=pct(lambda x: x[1]['m'] < .05, STRONG), pair=pct(lambda x: x['m'] < .05, [x for i, _ in STRONG for x in out[i][:2]]), us=pct(lambda x: RES[x[0]][8] < .05, STRONG), saved=saved([(x['m'], x['h']) for _, x in STRONG])) if STRONG else None,
    same=[sum(1 for i in ids if sum(x['m'] < .05 for x in out[i][:2]) == k) for k in (0, 1, 2)], left=round(statistics.median_high([x['m'] for _, x in PAIR if x['m'] and not x['held']]), 1), agree=T['agreement'])
# What the judges from other companies would say about all everyday tasks (as in the paper, alltasks.py): our answers about all of them, plus the difference between the two sides on the judged ones, plus the difference between the stronger and the two drawn (cheaper) judges on the tasks that both saw. They judged about one task of each job, so in the first difference a judged task stands for all the tasks of its job. Intervals: jobs drawn again, 4,000 times
import numpy as np
MAP = json.load(open(D + 'map.json')); JOBOF = dict(zip(map(str, MAP['id']), MAP['j'])); JN = sorted({JOBOF[i] for i in NOW}); at = {j: k for k, j in enumerate(JN)}; ALL = list(NOW); ja, jt, js = (np.array([at[JOBOF[i]] for i in l], int) for l in (ALL, ids, [i for i, _ in STRONG])); cnt, jud = np.bincount(ja, minlength=len(JN)), np.bincount(jt, minlength=len(JN)); w = cnt[jt] / jud[jt]
DRAW = np.vstack([np.ones(len(JN)), np.random.default_rng(91).multinomial(len(JN), np.ones(len(JN)) / len(JN), size=4000)]).astype(float)
def over(t, weigh=True):
    """per cent of the tasks with less than t minutes left, if the others are right about the files: first the estimate, then 4,000 draws"""
    x = np.array([BASE[i][8] < t for i in ALL], float); d = np.array([np.mean([v['m'] < t for v in out[i][:2]]) - (RES[i][8] < t) for i in ids]); g = np.array([(v['m'] < t) - np.mean([u['m'] < t for u in out[i][:2]]) for i, v in STRONG], float) if STRONG else np.zeros(0)
    mean_ = lambda at_, y, ww: (DRAW[:, at_] @ (ww * y)) / (DRAW[:, at_] @ ww); one = np.ones
    return 100 * (mean_(ja, x, one(len(ja))) + mean_(jt, d, w if weigh else one(len(jt))) + (mean_(js, g, one(len(js))) if STRONG else 0))
est = [over(t) for t in (.05, 15.5, 45.5, 120.5)]; cum = [min(100, e[0]) for e in est] + [100]; cum = [max(cum[:k + 1]) for k in range(5)]; lo_, hi_ = np.percentile(est[0][1:], [2.5, 97.5])
S['level'] = round(100 * float(np.mean([np.mean([v['m'] < .05 for v in out[i][:2]]) for i in ids]) + (np.mean([(v['m'] < .05) - np.mean([u['m'] < .05 for u in out[i][:2]]) for i, v in STRONG]) if STRONG else 0)), 2)  # on the judged tasks themselves, set to the level of the stronger judges
S['lvl'] = dict(none=round(cum[0], 4), ci=[round(float(lo_), 4), round(float(hi_), 4)], bands=[0] + [round(b - a, 2) for a, b in zip([0] + cum, cum)][::-1], us=bands([BASE[i][8] for i in ALL]), n=len(ALL), of=sum(k == 0 for k in MAP['k']))
PAPER = '/mnt/shared/paper/results/whole_run/alltasks.json'
print('second: for all tasks', S['lvl']['none'], S['lvl']['ci'], 'here; not weighted', round(float(over(.05, False)[0]), 1), '; on the judged tasks', S['level'])
if os.path.exists(PAPER) and (q := json.load(open(PAPER))['level'].get('free')): print('second: in the paper', round(100 * q['theirs']['est'], 1), [round(100 * x, 1) for x in q['theirs']['ci']]); off = abs(100 * q['theirs']['est'] - S['lvl']['none']); assert FINAL or off < 1.5, 'the site and the paper differ'; print('second: LOOK the paper has another estimate') if off > 1.5 else None
# ---------- demanding work. none: the estimate for all demanding tasks, made like the one for the everyday ones (our answers about all of them plus the difference between the two sides on the judged ones, where a judged task stands for all the demanding tasks of its job)
H = S['hard'] = None
if HR:
    own_, th_ = [int(r['no_human_effort_ours']) for r in HR], [float(r['no_human_effort_outside']) for r in HR]; free_ = [r['task'] for r in HR if r['our_mistakes_that_matter'] == '0']; RAND = [r['task'] for r in csv.DictReader(open(HP / 'demanding.csv', encoding='utf-8')) if r['task'] in hout]
    assert all(abs(t - (mean([x['m'] < .05 for x in hout[r['task']]]) if r['task'] in free_ else 0)) < 1e-9 for r, t in zip(HR, th_)), 'the table of the demanding tasks does not follow the rule'
    hj = [JOBOF[i] for i in HNOW]; hc, hd = {j: hj.count(j) for j in set(hj)}, {}
    for r in HR: hd[JOBOF[r['task']]] = hd.get(JOBOF[r['task']], 0) + 1
    hw = [hc[JOBOF[r['task']]] / hd[JOBOF[r['task']]] for r in HR]; hus = 100 * mean([x[8] < .05 for x in HNOW.values()]); hall = hus + 100 * sum(w_ * (t - o) for w_, t, o in zip(hw, th_, own_)) / sum(hw)
    H = S['hard'] = dict(n=len(HR), asked=len(hout), open=len(free_), split=[sum(1 for i in free_ if sum(x['m'] < .05 for x in hout[i]) == k) for k in (0, 1, 2)], us=round(100 * mean(own_), 4), them=round(100 * mean(th_), 4), all=round(hus, 4), none=round(hall, 4),
        saved=dict(n=len(RAND), us=saved([(HNOW[i][8], HNOW[i][6]) for i in RAND]), them=saved([(x['m'], x['h']) for i in RAND for x in hout[i]])), ref=None)
    if (G := json.load(open(HP / 'ranges.json'))['demanding']['ruled'])['tasks'] >= 50: H['ref'] = dict(n=G['tasks'], ours=G['ours']['mistakes']['mean'], all=G['neutral']['mistakes']['mean'], clean=G['neutral']['clean']['yes'], none=[G['ours']['rule']['mean'], G['neutral']['rule']['mean']])
    print('second: demanding', {k: v for k, v in H.items()})
# ---------- the words that go with the numbers
r_ = lambda v: f'{v:.0f}%'; us, them = S['us'], S['them']; free, (lo, hi) = S['lvl']['none'], S['lvl']['ci']; seen = S['level']; mine = 100 * S['lvl']['us'][5] / S['lvl']['n']; REPLY = [i for i in ids if i in ASKED]; L = {x['k']: x for x in S['list']}; slip_, none_ = L['Only slips that do no harm'], L['No mistake at all']
drawn = ', '.join(f'{NAMES[k][0]} ({NAMES[k][1]})' for k in KEYS[:DRAWN - 1]) + f' and {NAMES[KEYS[DRAWN - 1]][0]} ({NAMES[KEYS[DRAWN - 1]][1]})'
S['head'] = f'Judges from other companies are stricter: they say {r_(free)}'; BLIND = FINAL and not AG  # BLIND: our judges had the AI's message with the everyday work, and these judges had not
q = S['strong']; PAIR_ = q['pair'] if q else 0; check = lambda p_, t_, more: f'they came to the same share as it did ({r_(p_)}){more}' if abs(t_ - p_) < 1 else f'they were {"a little stricter" if t_ > p_ else "a little milder"} than it was ({r_(p_)} against {r_(t_)}){more}'
gap = np.array([np.mean([v['m'] < .05 for v in out[i][:2]]) - (RES[i][8] < .05) for i in ids]); further = float(w @ gap / w.sum()) < float(gap.mean()) - .004  # are the two sides further apart in the jobs with many tasks?
on_ = f'{S["n"]:,} of the everyday tasks' + (f' and {H["asked"]:,} of the demanding ones' if H else ''); hard_2 = f' On demanding work it is {r_(H["none"])} against {r_(H["all"])}.' if H else ''
S['say'] = [f'Every grader on this site is a copy of the AI that did the work. So AIs from other companies gave a second opinion on {on_}. ' + f'By their answers, {r_(free)} of the everyday work needs no human effort, where our judges say {r_(mine)}.{hard_2}' + (' With the everyday work these judges did not see the AI’s message. Where our testers, who had it, confirmed a mistake that matters, that counts for them too.' if BLIND else ''),
    f'On time the two sides nearly agree: {r_(them[2])} of it is saved by their answers, and {r_(us[2])} by ours. They differ over small things. Where our testers had found no mistake at all, {"both sides say that nothing is left" if min(none_["them"][0], none_["us"][0]) > 94.5 else "the others say in " + r_(none_["them"][0]) + " of the cases that nothing is left"}. Where they had found only slips that would do no harm, our judges say so for {r_(slip_["us"][0])} of the tasks, and the others for {r_(slip_["them"][0])}.']
S1_ = [i for i in ids if AG and len(out1[i]) > 2]; S1_T, S1_P = (pct(lambda i: out1[i][2]['m'] < .05, S1_), pct(lambda x: x['m'] < .05, [x for i in S1_ for x in out1[i][:2]])) if S1_ else (0, 0)
S['more'] = [['Who they are', f'For each everyday task, two of three were drawn at random: {drawn}. They had the same files{", the AI’s message" if AG else ""} and our testers’ {"first " if BLIND else ""}list of mistakes in front of them, and said what a person would still have to do. As for our own judges, a confirmed mistake that matters rules out “no human effort needed”.' + (f' So tasks with such a mistake were not put to them, apart from those among 99 drawn at random. For the rest the map shows what they had said in a first round, when nobody had the message.' if AG else '') + (f' Those three cost little to run, so a stronger and more expensive AI checked {q["n"]} of the tasks.' if q else f' Those three cost little to run. In the first round a stronger and more expensive AI checked {len(S1_)} of the tasks, and {check(S1_P, S1_T, "").replace("they", "the cheaper ones", 1)}.' if S1_ else '') + ' The makers of these models had no part in this.'],
    [f'Where the {r_(free)} comes from', f'It is an estimate for all {S["lvl"]["n"]:,} everyday tasks, with a margin of error from {lo:.0f}% to {hi:.0f}%. On the {S["n"]:,} tasks themselves it is {r_(seen)}. Those are about one from each job, while jobs with many tasks count for more in the whole{", and in those jobs the two sides are further apart" if further else ""}.' + (f' Both numbers are set to the level of the stronger judges. The two cheaper ones on each task, whose answers color the map, averaged {r_(them[0])}. Where a stronger one checked them, {check(PAIR_, q["them"], "")}.' if q else '')],
    ['What they would still do', f'Most of it is short: {S["left"]:.0f} minutes in the middle. That is why the time saved comes out nearly the same. Each judge’s minutes count against its own estimate of the hours.']]
Z = T.get('scratch') or {}; ZA = T.get('scratch_agreement') or {}; ZJ = T.get('scratch_judges') or {}; OWN = [r for r in rows if r['task'] in out and r.get('scratch_1_left') and r.get('scratch_2_left')]
if len(OWN) >= 90 and ZA and ZJ:  # the part where they did every step of the testing themselves. The rule then goes by their own lists of mistakes
    ok_ = lambda r, n: r[f'scratch_{n}_left'] == 'nothing' and not float(r[f'scratch_{n}_mistakes_that_matter'] or 0); with_ = lambda r, n: out1[r['task']][n - 1]['m'] < .05; both_ = lambda f: 100 * mean([f(r, n) for r in OWN for n in (1, 2)]); agree_ = lambda f: 100 * mean([f(r, 1) == f(r, 2) for r in OWN]); p1, p2 = [mean([ok_(r, n) for r in OWN]) for n in (1, 2)]
    by_ = sorted([(NAMES[k][0], 100 * mean([ok_(r, n) for r in OWN for n in (1, 2) if r[f'outside_{n}_judge'] == k])) for k in KEYS[:DRAWN] if any(r[f'outside_{n}_judge'] == k for r in OWN for n in (1, 2))], key=lambda x: x[1]); mist = sorted([(NAMES[k][0], ZJ[k]['theirs_mistakes']) for k in KEYS[:DRAWN] if k in ZJ], key=lambda x: -x[1])
    S['own'] = dict(n=len(OWN), none=[round(x, 4) for x in (100 * mean([RES1[r['task']][8] < .05 for r in OWN]), both_(ok_), both_(with_))], same=[round(x, 4) for x in (agree_(ok_), agree_(with_), 100 * (p1 * p2 + (1 - p1) * (1 - p2)))], each=[[n, round(v, 4)] for n, v in by_], mistakes=dict(mist, ours=Z['mistakes']['ours']), better=sorted([[NAMES[k][0], round(ZJ[k]['theirs_better'])] for k in KEYS[:DRAWN] if k in ZJ], key=lambda x: -x[1]) + [['ours', round(Z['better']['ours'])]]); o_, a_ = S['own']['none'], S['own']['same']
    S['more'].append(['When they look for the mistakes themselves', f'On {len(OWN)} of the tasks the two also did the testing, without our testers’ list.{" Nobody had the AI’s message then." if FINAL else ""} By their own lists of mistakes, {r_(o_[1])} of this work needs no human effort, from {r_(by_[0][1])} by {by_[0][0]} to {r_(by_[-1][1])} by {by_[-1][0]}. With our list in front of them it was {r_(o_[2])}, and our judges {"said" if FINAL else "say"} {r_(o_[0])}. Task by task they agreed much less than before. With the same list, the two gave the same answer for {r_(a_[1])} of the tasks, and with their own lists for {r_(a_[0])}, where chance alone would give {r_(a_[2])}. So trust the averages more than the answer on a single task.'])
    S['more'].append(['How many mistakes they count', f'The number of mistakes that matter depends even more on who looks. {mist[0][0]} found {mist[0][1]:.1f} per task, {", ".join(f"{n} {m:.1f}" for n, m in mist[1:-1])} and {mist[-1][0]} {mist[-1][1]:.1f}. Our testers had found {Z["mistakes"]["ours"]:.1f}{", also from the files alone" if FINAL else ""}.' + (f' The comparison with professionals varies as much: {", ".join(f"{n} says that {b} of 100 would do better" if not k else f"{n} {b}" for k, (n, b) in enumerate(S["own"]["better"][:-1]))} and our judges {S["own"]["better"][-1][1]}.' if PROS else '')])
    if not PROS: S['own'].pop('better')
RF = T.get('referee') or {}; RL = RF.get('with_list') or {}
def ruled():
    """the rule by the list of the referee, a strong AI that had neither done nor tested the work and ruled on everybody's reports: [our judges' answer and our testers' list, our judges' answer with the referee's list before them and that list] for each task"""
    P_ = pathlib.Path(SRC); J_ = lambda p: json.loads(p.read_text()) if p.exists() else None; U = J_(P_ / 'referee/plan.json')['units']; nothing = lambda t: sum(x['left'] == 'nothing' for x in t) >= 2; big = lambda c: sum(bool(m['matters']) for m in c['mistakes'])
    R_ = [J_(P_ / f"referee/answers/{u['referee']}/everyday/{u['task']}/real/referee/c.json") for u in U]; last = max(k for k, c in enumerate(R_) if c); L_ = []
    for u, c in list(zip(U, R_))[:last + 1]:
        i = str(u['task']); q = J_(P_ / f'pooled/everyday/{i}/c.json'); t = [J_(P_ / f'referee/left/everyday/{i}/t{k}.json') for k in (1, 2, 3)]; f = F1.get(i) or json.loads((REC / i / 'rec.json').read_text())
        if q['reports'] and not (c and all(t)): continue  # reached, but an answer is missing
        o = bool(times.free(f)); L_.append((o, nothing(t) and not big(c) if q['reports'] else o))  # where nobody had reported anything there was nothing to rule on
    return L_
G3 = (json.loads((EM / 'ranges.json').read_text()).get('with_message') or {}).get('ruled') or {} if AG and (EM / 'ranges.json').exists() else {}; told_ = lambda n, a, b, all_, own_, x1, x0: f'For {n} of these tasks{", when nobody had the AI’s message," if FINAL and not S["ref"].get("msg") else ""} a strong AI from a company that had neither done nor tested the work went through everybody’s reports, without names. It confirmed {r_(a)} of our testers’ reports of mistakes that matter, and {r_(b)} of the others’. Together that makes {all_:.1f} mistakes that matter per task, where our testers had counted {own_:.1f}. So the counts of mistakes on this site are low. By the longer list, {r_(x1)} of these {n} tasks would need no human effort, against {r_(x0)} by our testers’ list.'
if G3.get('tasks', 0) >= 50 and G3.get('neutral'):  # asked again with the message
    S['ref'] = dict(n=G3['tasks'], ours=G3['ours']['mistakes']['mean'], all=G3['neutral']['mistakes']['mean'], none=[round(G3[k]['rule']['mean'], 4) for k in ('ours', 'neutral')], ci=[round(x) for x in G3['neutral']['rule']['interval']], msg=1); a, b = [G3['reports'][f'{k}, said to matter, confirmed by the neutral judge']['percent'] for k in ('ours', 'outside')]
    # the neutral judge's mistakes on the tasks that only its list rules out, read in the files one by one (outside/everyday_msg/checked.md); said only if that page is about exactly these tasks
    read_ = (EM / 'checked.md').read_text() if (EM / 'checked.md').exists() else ''; kinds_ = re.findall(r'(?m)^\d+\. \*\*([^*]+)\*\*', read_); tasks_ = len(re.findall(r'(?m)^### ', read_)); gap_ = G3['ours']['rule']['yes'] - G3['neutral']['rule']['yes']; w_n, s_n = sum(x.startswith('Wrong') for x in kinds_), sum('small' in x for x in kinds_); m_n = len(kinds_) - w_n - s_n; word_ = lambda n: ['none', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine'][n] if n < 10 else str(n)
    if kinds_ and tasks_ != gap_: print('second: LOOK checked.md of the everyday tasks is about', tasks_, 'tasks, the two lists differ on', gap_)
    S['more'].append(['Whose reports are right', told_(S['ref']['n'], a, b, S['ref']['all'], S['ref']['ours'], S['ref']['none'][1], S['ref']['none'][0]) + (f' Most of the additional mistakes are small, though. On the {tasks_} tasks that make this difference, a copy of the AI read all {len(kinds_)} of them in the files: {word_(m_n)} matter, {word_(s_n)} are small or open to argument, and {word_(w_n)} are wrong.' if kinds_ and tasks_ == gap_ and m_n > 1 and w_n > 1 and s_n > len(kinds_) / 2 else '')])
elif RF.get('tasks', 0) >= 50 and RL.get('mistakes'):  # a third side, which had neither done nor tested the work, ruled on everybody's reports
    a, b, m = RF['reports']['ours, said to matter'], RF['reports']['outside judges, said to matter'], RL['mistakes']; Q_ = ruled(); assert len(Q_) == RF['tasks'], (len(Q_), RF['tasks']); x0, x1 = [100 * mean([x[n] for x in Q_]) for n in (0, 1)]; g_ = np.random.default_rng(7).choice(np.array([x[1] for x in Q_], float), (4000, len(Q_))).mean(1) * 100; S['ref'] = dict(n=RF['tasks'], ours=m['normal'], all=m['neutral'], none=[round(x0, 4), round(x1, 4)], ci=[round(float(x)) for x in np.percentile(g_, [2.5, 97.5])])
    if FINAL: S['ref']['files'] = 1
    S['more'].append(['Whose reports are right', told_(RF['tasks'], a['referee'], b['referee'], m['neutral'], m['normal'], x1, x0)])
if BLIND: S['more'].append(['The AI’s message', 'These judges saw only the files of the everyday work. Since then our testers have gone through all of it again with the message at hand. Where they confirmed a mistake that matters, it counts in this comparison, also where these judges had left nothing to do.' + (f' In {len(REPLY)} of the {S["n"]:,} tasks the request wants something said in the message, or leaves that open. There these judges are a little harsher than they should be.' if REPLY else '')])
elif REPLY and not AG: S['more'].append(['The AI’s message', f'In {len(REPLY)} of the {S["n"]:,} tasks the request wants something said in the reply, or leaves that open. These judges did not see the reply, which makes them a little harsher there than they should be. In this comparison our judges’ first answer counts for these tasks, given without the reply too.'])
small_ = ' Most of these mistakes are small, though: a copy of the AI read 25 of them in the files and found that six matter, 17 are small or open to argument, and two are wrong.' if (HP / 'checked.md').exists() and H and H['ref'] and H['ref']['n'] == 60 else ''  # counted by hand in outside/demanding/checked.md
if H: S['more'].append(['Demanding work', f'The {r_(H["none"])} rests on {H["n"]:,} demanding tasks, about one from each job.' + (f' On these tasks themselves it is {r_(H["them"])} against {r_(H["us"])}.' if (r_(H['them']), r_(H['us'])) != (r_(H['none']), r_(H['all'])) else '') + f' In {H["n"] - H["open"]} of them our testers had confirmed a mistake that matters, which rules it out whoever judges. The other {H["open"]} went to two of the same judges each{"" if AG else ", who had the AI’s message this time as well"}. Both left nothing to do on {H["split"][2]}, one on {H["split"][1]} and neither on {H["split"][0]}. On time the two sides are close here too: on {H["saved"]["n"]} of the tasks, drawn at random, {r_(H["saved"]["them"])} of it is saved by their answers and {r_(H["saved"]["us"])} by ours.'])
if H and H['ref']: S['more'].append(['Mistakes in demanding work', f'Here too the count depends on who looks. On {H["ref"]["n"]} of the tasks a strong AI went through everybody’s reports and came to {H["ref"]["all"]:.1f} mistakes that matter per task, where our testers had {H["ref"]["ours"]:.1f}. {"There was at least one on every task, so by that list a person would have something to do on each of them" if not H["ref"]["clean"] else "There was none on " + str(H["ref"]["clean"]) + " of the tasks"}.{small_}'])
miss = f'On mistakes they are far apart. For {S["ref"]["n"]} everyday tasks{", judged from the files alone," if S["ref"].get("files") else ""} a strong AI from another company went through the reports of our testers and of testers from other companies. It came to {S["ref"]["all"]:.1f} mistakes that matter per task, where ours had {S["ref"]["ours"]:.1f}. By that count, {r_(S["ref"]["none"][1])} of these tasks would need no human effort, against {r_(S["ref"]["none"][0])} by ours. ' if S.get('ref') else ''
hard_ = f'On demanding work they are stricter too: {r_(H["none"])} of it needs no human effort by their answers, and {r_(H["all"])} by ours. ' if H else ''
S['about'] = f'Judges from other companies are one test of that, and they are stricter. {S["n"]:,} everyday tasks also went to two such judges each, drawn at random from three, {"with the same files and the same question, but without the AI’s message. Where our testers, who had it, confirmed a mistake that matters, that counts for them too" if BLIND else f"with the same files{', the same message' if AG else ''}, the same question and the same list of mistakes"}. Each also estimated a person’s hours, from the request alone. By their answers, {r_(free)} of all {S["lvl"]["n"]:,} everyday tasks need no human effort{f', once they are set to the level of stronger judges, who checked {q[chr(110)]} of the tasks' if q else ''}. Our judges say {r_(mine)}. On the time saved the two sides are close: {r_(them[2])} by their answers, and {r_(us[2])} by ours. {hard_}{miss}So how much of the work can be used as it is depends a good deal on who judges, and <button type="button" data-go="findings">the findings</button> show where they differ. Human judges would be the best test, and there are none yet.'
S['tour'] = dict(h='Judges from other companies are stricter', p=f'The judges so far are copies of the AI that did the work. For {S["n"]:,} tasks, two AIs from other companies gave a second opinion, and the map now shows theirs. By their answers, {r_(free)} of all the tasks need no human effort, where the copies say {r_(mine)}. What they would still do is mostly short, so they also put the time saved at {r_(them[2])}.', jury='them')
with open(TAB + '/other_judges.csv', 'w', newline='', encoding='utf-8-sig') as f:
    w = csv.writer(f); w.writerow('onet_task_id job level title judge company chosen answer minutes_left no_human_effort_needed minutes_that_count hours_for_a_person_from_scratch what_is_left_to_do minutes why our_judges_minutes_that_count our_judges_hours request_wants_something_said_in_the_reply had_the_ais_message'.split()); job = {r['task']: r['job'] for r in rows}
    for i in ids:
        for k, x in enumerate(out[i]):
            for what, mm in x['todo'] or [('start again' if x['again'] else 'nothing', 0 if x['held'] else x['m'])]: w.writerow([i, job[i], 'everyday', RES[i][2], *NAMES[x['j']], 'at random' if k < 2 else 'as a check', 'start again' if x['again'] else 'nothing left' if x['held'] or not x['m'] else 'some work', 0 if x['held'] else tidy(x['m']), 'no' if x['m'] else 'yes', tidy(x['m']), tidy(x['h']), what, tidy(mm), x['why'], RES[i][8], RES[i][6], 'yes, or maybe' if i in REPLY else 'no', 'yes' if i in AG else 'no'])
    hjob = {r['task']: r['job'] for r in HR}
    for i, v in hout.items():
        for x in v:
            for what, mm in x['todo'] or [('start again' if x['again'] else 'nothing', 0 if x['held'] else x['m'])]: w.writerow([i, hjob[i], 'demanding', HNOW[i][2], *NAMES[x['j']], 'at random', 'start again' if x['again'] else 'nothing left' if x['held'] or not x['m'] else 'some work', 0 if x['held'] else tidy(x['m']), 'no' if x['m'] else 'yes', tidy(x['m']), tidy(x['h']), what, tidy(mm), x['why'], HNOW[i][8], HNOW[i][6], '', 'yes'])
open(D + 'other_judges.csv', 'wb').write(open(TAB + '/other_judges.csv', 'rb').read())
json.dump(dict(made=T['made'], j=[list(NAMES[k]) for k in KEYS], c=made, r={i: [chunk_of[i], *[[KEYS.index(x['j']), tidy(x['m']), tidy(x['h'])] + ([x['held']] if x['held'] else []) for x in out[i]]] for i in ids}, rh={i: [hchunk[i], *[[KEYS.index(x['j']), tidy(x['m']), tidy(x['h'])] + ([x['held']] if x['held'] else []) for x in v]] for i, v in hout.items()}, a=[int(i) for i in AG], sum=S), open(D + 'second.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print(f"second: {len(ids)} tasks, {S['jobs']} jobs, {len(STRONG)} with a stronger judge, {len(made)} files; nothing left {S['us'][0]}% ours, {S['them'][0]}% theirs; time saved {S['us'][2]}% and {S['them'][2]}%" + (f'; left out: {odd}' if odd else ''))
