"""What became of the AI's work when more AIs reviewed it and the AI revised it (the "factory": loop.py in /mnt/shared/loop/code): on the 200 tasks of the test, and later on every task (/mnt/shared/factory/<level>/r).
usage: team_site.py <records root> <site dir>      writes data/team.json and the texts, data/rv<hash>.json
Which kinds of assignment the map shows for the team as a whole (the switch "One try / Team of AIs") stands in state.py, TEAM_ON, and which of them are still being filled in TEAM_GOING. Without them only the pages of the reviewed tasks show the steps.
A task is shown only if the work that was reviewed is the very work on the map, graded with the AI's message and with the very same mistakes as in its first grading. So an everyday task of the test waits until the map has its grade from the second grading.
data/team.json: c: the files with the texts; on, going: as above; rounds: the most rounds of each kind; check: first tries that were graded once more beside the revised work, [how many, the share that needed no human effort, the share the second time]; sum: for the kinds in on, how many pieces stayed as they were, and what became of the mistakes that matter; e, h: for each task [number of its file, mistakes that matter, of 100 professionals would do better, minutes left, how many of three judges say nothing is left, minutes to read the work, harmless slips, minutes of the AIs after the first try, rounds that changed the work], all for the last version.
A file with texts: for each task r: the rounds, each with p: the comments of the two reviewers [what, must it be put right, what the AI did (2 done, 1 in part, 0 not), its words], or stay: 1 if neither of them had anything that must be put right, g: the grade of the revised work [minutes left, mistakes that matter, slips, better of 100, judges who say nothing is left, minutes to read] (in the run on all tasks the version after the first of two rounds is graded for some tasks only, so it can be missing), s: seconds of the reviews and the revision; m: what became of the first try's mistakes that matter, as another AI says who laid both versions side by side [what, 0 put right, 1 in part, 2 still there, 3 worse, do the new graders name it too]; and for the last version x: the mistakes our testers confirmed [what, matters, kind, 0 was there before, 1 new, 2 worse than before, 3 was there before but nobody had found it], todo: what a person still has to do [what, minutes], why: the middle judge's words about it, fix: 1 if the judges left nothing to do and the minutes are those for confirmed mistakes, c: what changed in the files since the first try (whatchanged.py: /mnt/shared/changed/<e or h>/<id>.json with "to": the version, or in the record itself as "changed")."""
import collections, hashlib, json, os, pathlib, sys, time
from concurrent.futures import ThreadPoolExecutor
P = pathlib.Path('/mnt/shared'); LOOP = pathlib.Path(os.environ.get('LOOP') or P / 'loop'); REC = pathlib.Path(sys.argv[1]); SITE = pathlib.Path(sys.argv[2]); D = SITE / 'data'; CHUNK = 40; BIG = 2.2e6; ROUNDS = ('F1', 'F2', 'F3'); DONE = dict(yes=2, partly=1, no=0); CH = P / 'changed'
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); import state; ON, GOING, PROS = getattr(state, 'TEAM_ON', ''), getattr(state, 'TEAM_GOING', ''), state.PROS
# where the records of reviewed work are, the richest first: the third round of the test holds the first two as well
FACT = {k: P / 'factory' / v / 'r' for k, v in (('e', 'everyday'), ('h', 'demanding'))}; FROM = dict(e=[LOOP / 'everyday/r'], h=[LOOP / 'third/demanding/r', LOOP / 'demanding/r'])
TEST = {k: set(json.loads((LOOP / v / 'order.json').read_text())[:100]) for k, v in (('e', 'everyday'), ('h', 'demanding'))}


def load(p):
    for n in range(8):
        try: return json.loads(p.read_text())
        except FileNotFoundError: return None
        except OSError:  # the shared folder did not answer (seen once): wait, and ask again
            if n == 7: raise
            time.sleep(3)
# a level can be closed without some tasks that the team is still at work on (long computations): "open" in the factory's apart.json. They come with the next version, also if one of them is finished while this one is built
APART = load(pathlib.Path(os.environ.get('APART') or P / 'factory/apart.json')) or {}; OPEN = {k: set(map(int, APART.get('open', {}).get(v, []))) for k, v in (('e', 'everyday'), ('h', 'demanding'))}
def grade(g): return [round(g['left'], 1), g['matter'], g['slips'], round(g['better']), g['nothing'], round(g['reading'])]
def told(r):
    """-> the rounds, the last version that has a grade of its own (None if the first try stayed as it was), and its name"""
    V = r['versions']; out = []; was = 'O'; last = None
    for v in ROUNDS:
        g = V.get(v)
        if not g or g.get('why') == 'nothing was changed in the round before': break
        rev = V[was].get('reviews') or {}; s = max([x.get('secs') or 0 for x in rev.values()], default=0) + ((g.get('run') or {}).get('secs') or 0)
        if g.get('same', v) != v:
            out.append(dict(stay=1 if g['why'].startswith('neither reviewer') else 2, s=round(s))); break
        p = [[x['what'], int(bool(x['must'])), DONE[a['done']], a.get('why') or ''] for x, a in zip(g['points'], g['answers'])]; assert len(g['points']) == len(g['answers'])
        out.append(dict(p=p, **(dict(g=grade(g)) if g.get('graded', True) else {}), s=round(s))); was = v; last = g
    assert last is None or 'g' in next(q for q in reversed(out) if 'p' in q), (r['id'], 'the last version has no grade')
    return out, last, was
from team2 import became  # what became of each mistake of the first try
def texts(r, out, g, name):
    """what the page of a task says about the rounds and about the last version g, called name"""
    if not g: return dict(r=out)
    fix = sorted(g['fix'], key=lambda q: q[0])[len(g['fix']) // 2][1] if g['fix'] else None; A, B = became(r, name)
    return dict(r=out, x=[[a, int(bool(b)), c] + ([B[n]] if n in B else []) for n, (a, c, b) in enumerate(g['mistakes'])], m=[[a, *A[n]] for n, (a, c, b) in enumerate(r['first']['mistakes']) if b and n in A], todo=[[a, b] for a, b in (fix if fix else g['todo'])], why=sorted(g['votes']['left'], key=lambda q: q[0])[1][2], **(dict(fix=1) if fix else {}))

done = {}; skip = collections.Counter(); text = {}; SUM = {k: dict(stay=0, m=[0] * 4, x=[0] * 4) for k in ON}; AGAIN = {k: [] for k in ON}
for k in 'eh':
    ids = sorted(int(p.name) for p in (REC / k).iterdir() if p.name.isdigit()) if (REC / k).exists() else []; have = {i: d / f for d in ([FACT[k]] if k in ON + GOING else [*reversed(FROM[k])]) if d.exists() for f in os.listdir(d) if f.endswith('.json') and not f.startswith('.') for i in [int(f[:-5])] if (i in TEST[k] or d == FACT[k]) and not (k in ON and i in OPEN[k])}  # the pieces on which the programs were tried out do not count. A kind of assignment that the map shows for the team as a whole takes every record from the run on all tasks, also those of the 200 tasks of the test: otherwise some would have had a third round
    with ThreadPoolExecutor(12) as ex: R = dict(zip(ids, ex.map(lambda i: (load(have[i]), load(REC / k / str(i) / 'rec.json'), load(CH / k / f'{i}.json')) if i in have else None, ids)))
    for i, x in R.items():
        if not x: continue
        r, m, ch = x
        if not m or not m.get('msg') or r['title'] != m['title'] or sorted(q[0] for q in r['first']['mistakes']) != sorted(q[0] for q in m['mistakes']): skip[k] += 1; continue
        out, g, name = told(r)
        if not out: continue
        t = texts(r, out, g, name)
        if g:
            w = r.get('changed') or ch
            if w and w.get('to') == name: t['c'] = w['f']
            else: skip['no list of changes'] += 1
        if k in SUM:  # the mistakes that matter: what became of those of the first try [put right, in part, still there, worse], and where the last version's come from [there before, new, worse, there but not found]
            a = SUM[k]; c = r['versions']['O'].get('again')
            if c: AGAIN[k].append([int(not r['versions']['O']['left']), int(not c['left']), r['versions']['O']['matter'], c['matter']])  # the control: a first try that the factory's graders graded once more
            if not g: n = sum(bool(b) for _, _, b in r['first']['mistakes']); a['stay'] += 1; a['m'][2] += n; a['x'][0] += n  # nothing was changed
            else:
                for q in t['m']: a['m'][q[1]] += 1
                for q in t['x']:
                    if q[1] and len(q) > 3: a['x'][q[3]] += 1
        text[k + str(i)] = t; s = sum(q['s'] for q in out) / 60
        done[k + str(i)] = [*([g['matter'], round(g['better']), round(g['left'], 1), g['nothing'], round(g['reading']), g['slips']] if g else [None] * 6), round(s, 1), sum('p' in q for q in out)]
# The texts stand in files of their own, so that the files with the tasks' other texts stay as they are and need not be uploaded again. claude.ai allows 512 files and 256 MiB, so for all tasks a file holds about 2.2 MB (1 MB packed). A task keeps its file (team_chunks.json): a later version adds files and leaves the old ones alone
KEEP = pathlib.Path(os.environ.get('CHUNKS') or '/home/study/team_chunks.json'); keys = sorted(text, key=lambda q: (q[0], int(q[1:]))); body = {q: json.dumps(text[q], ensure_ascii=False, separators=(',', ':')).encode() for q in keys}; old = {p.name for p in D.glob('rv????????.json')}; names = []; now = set(); at = {}
def put(qs): b = b'{' + b','.join(json.dumps(q).encode() + b':' + body[q] for q in qs) + b'}'; f = 'rv' + hashlib.sha1(b).hexdigest()[:8]; (D / (f + '.json')).write_bytes(b); at.update({q: len(names) for q in qs}); names.append(f); now.add(f + '.json')
few = [q for q in keys if q[0] not in ON]; [put(few[n:n + CHUNK]) for n in range(0, len(few), CHUNK)]
many = [q for q in keys if q[0] in ON]
if many:
    where = load(KEEP) or {}; size = collections.Counter(); [size.update({n: len(body[q]) + 10}) for q, n in where.items() if q in body]; n = max(where.values(), default=0)
    for q in many:
        if q in where: continue
        if size[n] + len(body[q]) > BIG: n += 1
        where[q] = n; size[n] += len(body[q]) + 10
    KEEP.write_text(json.dumps(where)); groups = collections.defaultdict(list); [groups[where[q]].append(q) for q in many]; [put(groups[n]) for n in sorted(groups)]
for f in old - now: (D / f).unlink()
# tasks whose first try is on the map, but for which the team has no result for good: a safety filter stopped one of the AIs on every try. The factory's thread names them, with words for the page, in noteam.json (like noresult.json: {"h": {id: {"short", "page"}}})
LACK = load(pathlib.Path(os.environ.get('NOTEAM') or P / 'factory/noteam.json')) or {}; HERE = load(D / 'results.json') if ON else {}; NOT = {k: {i: x['page'] for i, x in LACK.get(k, {}).items() if i in HERE[k] and k + i not in done} for k in 'eh' if k in ON}
# and tasks that the team is still at work on although the level was closed (long computations): "wait" in the factory's apart.json
LATE = APART.get('wait', {}); WAIT = {k: [int(i) for i in map(str, LATE.get(dict(e='everyday', h='demanding')[k], [])) if i in HERE[k] and k + i not in done and i not in NOT[k]] for k in NOT}
for k in NOT: gap = [i for i in HERE[k] if k + i not in done and i not in NOT[k] and int(i) not in WAIT[k]]; print(f'without a result of the team, {k}: {len(NOT[k])} explained in noteam.json' + (f', still at work on {WAIT[k]}' if WAIT[k] else '') + (f'; LOOK: {len(gap)} more on the map without one and without a word about it: {gap[:12]}' if gap else ''))
# how much of what one inspector found the other found too, in the first try and in the last version (overlap.py, from the archives): for the method page, once it covers the pieces that were graded anew
BOTH = load(pathlib.Path('/home/study/overlap.json')) or {}; SEEN = {}
for k in NOT:
    new = sum(1 for q in many if q[0] == k and done[q][0] is not None); b = BOTH.get(k, {}); n_ = b.get('n', 0) + b.get('odd', 0)
    if n_ >= .97 * new > 0: SEEN[k] = [round(b['first_both'], 4), round(b['last_both'], 4)]
    else: print(f'LOOK: overlap.json covers {n_} of {new} pieces, {k}: run overlap.py {k}')
if ON: pathlib.Path(os.environ.get('TEAMSUM') or '/home/study/team_sum.json').write_text(json.dumps({k: dict(n=len(v), **{q: round(sum(x[j] for x in v) / len(v), 4) for j, q in enumerate(('free', 'free2', 'matter', 'matter2'))}, **({'not': {i: LACK[k][i]['short'] for i in NOT[k]}} if NOT[k] else {}), **({'wait': len(WAIT[k])} if WAIT[k] else {}), **({'seen': SEEN[k]} if k in SEEN else {})) if v else {} for k, v in AGAIN.items()}))  # for the method page (about2.py), so run this once before the build that shows a level for the first time
# on everyday work one round of review did about as well in the test of 200 tasks as another look by the AI itself: the map says so next to the result
def alone():
    v = (load(LOOP / 'results/results.json') or {}).get('everyday', {}); s = [v.get('versions', {}).get(q, {}).get('levels', {}).get('free') for q in ('A', 'F1')]; return {'alone': {'e': [v['of'], *[round(x / 100, 4) for x in s]]}} if 'e' in ON and None not in s else {}
out = dict(c=names, n=sum(len(v) for v in TEST.values()), on=[k for k in 'eh' if k in ON], going=GOING, **({'not': NOT} if any(NOT.values()) else {}), **({'wait': WAIT} if any(WAIT.values()) else {}), **alone(), sum=SUM, check={k: [len(v), *[round(sum(x[j] for x in v) / len(v), 4) for j in (0, 1)]] for k, v in AGAIN.items() if len(v) >= 50}, rounds={k: max([len(text[q]['r']) for q in keys if q[0] == k], default=0) for k in 'eh'}, **{k: {q[1:]: [at.get(q, 0), *done[q]] for q in keys if q[0] == k} for k in 'eh'}); (D / 'team.json').write_text(json.dumps(out, separators=(',', ':')))
if ON:  # the same as a table (export2.py has the others): every task that the team has done, first try and last version side by side
    import csv; RES = load(D / 'results.json'); yes = lambda b: 'yes' if b else 'no'; NAME = dict(e='everyday', h='demanding'); n = 0
    with (D / 'team.csv').open('w', newline='', encoding='utf-8-sig') as f:
        w = csv.writer(f); w.writerow(('onet_task_id level assignment rounds_that_changed_the_work minutes_of_the_ais_after_the_first_try no_human_effort_needed_first_try no_human_effort_needed_team minutes_left_first_try minutes_left_team mistakes_that_matter_first_try mistakes_that_matter_team harmless_slips_first_try harmless_slips_team ' + ('professionals_better_of_100_first_try professionals_better_of_100_team ' if PROS else '') + 'first_mistakes_put_right first_mistakes_put_right_in_part first_mistakes_still_there first_mistakes_worse last_mistakes_there_before last_mistakes_new last_mistakes_worse_than_before last_mistakes_there_before_but_not_found').split())
        for q in many:
            r = RES[q[0]].get(q[1:]); d = done[q]
            if not r: continue
            t = text[q]; two = [r[0], r[1], r[8], r[9], r[10], r[7]] if d[0] is None else d[:6]; a = [sum(x[1] == v for x in t['m']) for v in range(4)] if 'm' in t else [0, 0, r[0], 0]; b = [sum(bool(x[1]) and len(x) > 3 and x[3] == v for x in t['x']) for v in range(4)] if 'x' in t else [r[0], 0, 0, 0]
            w.writerow([q[1:], NAME[q[0]], r[2], d[7], d[6], yes(not r[8]), yes(not two[2]), r[8], two[2], r[0], two[0], r[7], two[5], *([r[1], two[1]] if PROS else []), *a, *b]); n += 1
    if SITE.name == 'v' and (SITE.parent / 'results2').exists(): (SITE.parent / 'results2/team.csv').write_bytes((D / 'team.csv').read_bytes())
    print('team.csv:', n, 'rows')
print('team:', {k: len(out[k]) for k in 'eh'}, 'tasks with their reviews,', dict(skip), 'left out because the map has another grade of them;', len(names), 'files', round(sum((D / (f + '.json')).stat().st_size for f in names) / 1e6, 2), 'MB; rounds', dict(sorted(collections.Counter(len(t['r']) for t in text.values()).items())))
