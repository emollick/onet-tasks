"""Write everything in the repository that is not an assignment's own folder: pages for jobs and families, the front page, the prompts, the tables, the checks on the graders.
usage: pages.py <working folder> <repository>     (after build.py, whose rows.json it reads)"""
import ast, csv, json, pathlib, re, shutil, statistics as st, sys, types, collections
A = sys.argv[1:3]; sys.argv = sys.argv[:1]
import build as B, names as N, unfinished as U, judge5 as J5
from build import D, T, F, FAM, inline, cell, quote, details, hours, mins, plural, url, put, up, slug, Task, J4, P, E, S, SCALE, ASPECTS
import judge3 as J3, standing as Z, classify_text as C
sys.modules['common'] = types.ModuleType('common'); import message as MSG   # only its texts are used, and those do not need the program that runs agents
W, R = pathlib.Path(A[0]).resolve(), pathlib.Path(A[1]).resolve(); ALL = json.loads((W / 'rows.json').read_text()); ROWS = [r for r in ALL if r['l'] in 'eh']; TWICE = {l: {r['i']: r for r in ALL if r['l'] == l} for l in 'an'}; B.load_kinds(W); B.load_outside(W); B.load_noted(W); B.load_fix(W); J = Task.J
BY = collections.defaultdict(dict)
for r in ROWS: BY[r['i']][r['l']] = r
JOBS = {c: o for c, o in D['occ'].items() if any(F[i]['cls'] == 'computer' for i in o['tasks'])}; HAVE = {r['occ'] for r in ROWS}; NAME = dict(e='Everyday', h='Demanding'); WAGE = {x['code']: x for x in map(json.loads, (B.SHARED / 'wages.jsonl').open()) if x.get('code')}
PART = {int(k): v for k, v in json.loads((W / 'partly.json').read_text()).items()} if (W / 'partly.json').exists() else {}   # how the tasks that are partly computer work split


def total(L):
    """what a group of assignments comes to"""
    if not L: return None
    r = [x['result'] for x in L]; m = [x['minutes_left'] for x in r]; left = None if None in m else sum(m) / 60; h = sum(x['hours_from_scratch'] for x in r)   # None: gradings that do not count, where nobody was asked for the minutes to put a confirmed mistake right
    return dict(n=len(r), none=sum(map(B.free, r)), alone=sum(x.get('minutes_left_by_the_judges_alone') == 0 for x in r), hours=h, left=left, saved=None if left is None else 100 * (1 - left / h), mistakes=st.mean(x['mistakes_that_matter'] for x in r), clean=sum(not x['mistakes_that_matter'] for x in r), med=st.median(x['hours_from_scratch'] for x in r), each=None if left is None else 60 * left / len(r))


def pct(a, b): return f'{100 * a / b:.0f}%'
def some(a, b): return f'all {b:,}' if a == b else f'{a:,} of the {b:,}'
def outcome(r): return B.short(r['result'])
def yes(v): return ('yes' if v else 'no') if isinstance(v, bool) else '' if v is None else v
def cut(t, n): return t if len(t) <= n else t[:n].rsplit(' ', 1)[0] + ' …'


# ---------------------------------------------------------------- jobs and families
def paid(w):
    """pay and employment in words; some jobs only have the numbers of the group they belong to"""
    if not (w.get('wage') and w.get('emp')): return ''
    of = re.match(r'data for (.+?)\.', w.get('note') or ''); pay = w['wage'].replace(' hourly', ' an hour').replace(' annual', ' a year').replace(', $', ', or $')
    return f' Median pay in the U.S.: {inline(pay)}. People employed: {w["emp"].replace(" employees", "")}.' + (f' Both numbers are for {inline(of.group(1))}, the group that this job belongs to.' if of else '')


def job_page(c):
    o = D['occ'][c]; n = collections.Counter(F[i]['cls'] for i in o['tasks']); comp = [i for i in o['tasks'] if F[i]['cls'] == 'computer']; done = [i for i in comp if i in BY]; todo = [i for i in comp if i not in BY and not any(l == 'e' for l, _ in U.of(i))]; none = [(i, l, x) for i in comp for l, x in U.of(i)]; rest = [i for i in o['tasks'] if F[i]['cls'] != 'computer']; w = WAGE.get(c, {})
    L = [f'# {o["title"]}', f'[All jobs]({up(2)}README.md) › [{FAM[c[:2]]}](../README.md) › O*NET code {c} ([this job on O*NET OnLine](https://www.onetonline.org/link/summary/{c}))', f'> {inline(o["desc"])}',
         f'O*NET lists {plural(len(o["tasks"]), "task")} for this job. {n["computer"]} can be done at a computer from start to finish, {n["part"]} partly and {n["not"]} not.' + paid(w),
         '## Assignments' + (' done so far' if todo else ''), 'Everything in the assignments is simulated, and AI agents graded the work.']
    rows = ['| O*NET task | Assignment | Time from scratch | Left for a person | Mistakes that matter |', '|:---|:---|---:|---:|---:|']
    for i in done:
        for k, l in enumerate(x for x in 'eh' if x in BY[i]):
            r = BY[i][l]; x = r['result']; rows.append(f'| {cell(T[i]["text"]) if not k else ""} | {NAME[l]}: [{cell(r["title"])}]({url(pathlib.Path(r["folder"]).name)}/){twice(i) if l == "e" else ""} | {hours(x["hours_from_scratch"])} | {outcome(r)} | {x["mistakes_that_matter"]} |')
    L.append('\n'.join(rows))
    if none: L.append('## Without a result\n\n' + '\n'.join(U.line(W, i, l, x) for i, l, x in none))
    if todo: L.append(f'## Computer tasks still to come\n\n' + '\n'.join(f'- {inline(T[i]["text"])} (O*NET task {i})' for i in todo))
    if rest: L.append(details(f'{plural(len(rest), "task")} that need more than a computer and were not tried', ('The share of the time is an estimate by AI agents.\n\n' if any(i in PART for i in rest) else '') + '| O*NET task | At a computer | What can be done there | What cannot |\n|:---|:---|:---|:---|\n' + '\n'.join(split_row(i) for i in rest)))
    put(R / B.job_folder(c) / 'README.md', '\n\n'.join(L) + '\n')


def twice(i):
    """links to what was done a second time with a task, for its job's page"""
    L = [f'[{t}]({up(3)}{url(TWICE[l][i]["folder"])}/)' for l, t in (('a', 'second attempt'), ('n', 'second assignment')) if i in TWICE[l]]; return f' ({", ".join(L)})' if L else ''


def split_row(i):
    x = PART.get(i) if F[i]['cls'] == 'part' else None
    return f'| {cell(T[i]["text"])} | ' + (f'about {x["percent"]:.0f}% of the time | {cell(x["computer"])} | {cell(x["other"])} |' if x else f'{dict(part="partly", **{"not": "no"})[F[i]["cls"]]} | | {MISSING.get(F[i]["missing"], "")} |')


MISSING = dict(hands='physical work', place='being there', people='live contact with people', lead='supervising people')


def family_page(f):
    js = sorted((c for c in JOBS if c[:2] == f), key=lambda c: D['occ'][c]['title']); rows = ['| Job | Computer tasks | Everyday done | No human effort needed | Time saved | Demanding done | No human effort needed | Time saved |', '|:---|---:|---:|---:|---:|---:|---:|---:|']; L = [f'# {FAM[f]}', f'[All jobs](../README.md) › {FAM[f]} (O*NET codes {f}-)']
    for c in js:
        o = D['occ'][c]; n = sum(F[i]['cls'] == 'computer' for i in o['tasks']); q = []
        for l in 'eh': t = total([BY[i][l] for i in o['tasks'] if l in BY.get(i, {})]); q += [str(t['n']), str(t['none']), f'{t["saved"]:.0f}%'] if t else ['', '', '']
        rows.append(f'| {f"[{cell(o["title"])}]({url(B.job_folder(c).name)}/)" if c in HAVE else cell(o["title"])} | {n} | ' + ' | '.join(q) + ' |')
    none = [o['title'] for c, o in sorted(D['occ'].items()) if c[:2] == f and c not in JOBS and o['tasks']]
    L += [f'{plural(len(js), "job")} in this family {"has" if len(js) == 1 else "have"} at least one task that can be done at a computer from start to finish.' + ('' if all(c in HAVE for c in js) else ' Jobs without a link have no finished assignment yet.'), '\n'.join(rows)]
    if none: L.append(f'Jobs in this family without any such task: {", ".join(none)}.')
    put(R / B.fam_folder(f) / 'README.md', '\n\n'.join(L) + '\n')


def jobs_index():
    rows = ['| Family | Jobs | Everyday done | No human effort needed | Time saved | Demanding done | No human effort needed | Time saved |', '|:---|---:|---:|---:|---:|---:|---:|---:|']
    for f in FAM:
        js = [c for c in JOBS if c[:2] == f]
        if not js: continue
        q = []
        for l in 'eh': t = total([r for r in ROWS if r['l'] == l and r['occ'][:2] == f]); q += [f'{t["n"]:,}', pct(t['none'], t['n']), f'{t["saved"]:.0f}%'] if t else ['', '', '']
        rows.append(f'| [{FAM[f]}]({url(B.fam_folder(f).name)}/) | {len(js)} | ' + ' | '.join(q) + ' |')
    az = ['| Job | Family | Everyday | Demanding |', '|:---|:---|---:|---:|']
    for c in sorted(JOBS, key=lambda c: D['occ'][c]['title'].lower()):
        n = {l: sum(l in BY.get(i, {}) for i in D['occ'][c]['tasks']) for l in 'eh'}; az.append(f'| {f"[{cell(D["occ"][c]["title"])}]({url(B.job_folder(c).relative_to("jobs"))}/)" if c in HAVE else cell(D["occ"][c]["title"])} | {FAM[c[:2]]} | {n["e"] or ""} | {n["h"] or ""} |')
    put(R / 'jobs/README.md', '\n\n'.join(['# All jobs', f'[Front page](../README.md)', f'{len(JOBS)} jobs in O*NET have at least one task that can be done at a computer from start to finish. ' + (f'{len(HAVE)} of them have a finished assignment here so far.' if len(HAVE) < len(JOBS) else 'Each of them has at least one finished assignment here.') + ' Open a job to see its tasks and assignments.', '## By family', '\n'.join(rows), '## From A to Z', 'The last two columns count the finished assignments.', '\n'.join(az)]) + '\n')


# ---------------------------------------------------------------- tables
def table(name, head, rows):
    p = R / 'data' / name; p.parent.mkdir(exist_ok=True)
    with p.open('w', newline='', encoding='utf-8') as f: w = csv.writer(f, lineterminator='\n'); w.writerow(head); w.writerows(rows)
    return len(rows)


def asked(r):
    L = B.once(B.OUTSIDE.get(f'{r["l"]}{r["i"]}', [])); return [len(L), sum(x['left'] == 'nothing' for x in L), round(st.mean(x['minutes_left'] for x in L), 1)] if L else ['', '', '']


def split(i):
    x = PART.get(i) if F[i]['cls'] == 'part' else None
    return [round(x['percent']), x['computer'], x['other'], *(x['votes'] + [''] * 3)[:3]] if x else [''] * 6


def tables():
    n = {}; base = lambda r: [r['i'], N.LEVEL[r['l']]]; order = sorted(ROWS, key=lambda r: (r['i'], r['l'] != 'e')); REC = lambda r: json.loads((R / r['folder'] / 'record.json').read_text())
    n['assignments.csv'] = table('assignments.csv', 'onet_task_id level job_code job job_family onet_task assignment summary employer_invented deliverable kind_of_work hours_from_scratch minutes_left_for_a_person time_saved_percent no_human_effort_needed minutes_left_by_the_judges_alone judges_of_3_who_say_nothing_is_left minutes_to_read_the_work mistakes_that_matter harmless_slips grade_1_to_5 ai_minutes internet_blocked something_wanted_in_the_reply graders_saw_covering_note complaints_answered_by_covering_note verdict folder outside_judges outside_judges_who_say_nothing_is_left outside_minutes_left_average'.split(),
        [base(r) + [r['occ'], D['occ'][r['occ']]['title'], FAM[r['occ'][:2]], T[r['i']]['text'], r['title'], r['summary'], r['employer'], r['deliverable'], N.WORK.get(B.KINDS.get(f'{r["l"]}{r["i"]}'), '')] + [yes(r['result'][k]) for k in ('hours_from_scratch', 'minutes_left', 'time_saved_percent', 'no_human_effort_needed', 'minutes_left_by_the_judges_alone', 'judges_who_say_nothing_is_left', 'minutes_to_read', 'mistakes_that_matter', 'harmless_slips', 'grade')] + [r['minutes'], 'yes' if r['blocked'] else 'no', r['reply'], 'yes' if r['told'] else 'no', len(r['answered']) or '', r['verdict'], r['folder']] + asked(r) for r in order])
    n['onet_tasks.csv'] = table('onet_tasks.csv', 'onet_task_id job_code job job_family onet_task onet_type onet_importance_1_to_5 at_a_computer what_a_computer_cannot_supply digital_product sorters_agreed everyday_done demanding_done why_no_result computer_part_percent_of_time computer_part other_part percent_1 percent_2 percent_3'.split(),
        [[t['id'], t['occ'], D['occ'][t['occ']]['title'], FAM[t['occ'][:2]], t['text'], t['type'] or '', t['im'] or '', dict(computer='yes', part='partly').get(F[t['id']]['cls'], 'no'), MISSING.get(F[t['id']]['missing'], ''), F[t['id']]['product'], 'yes' if F[t['id']]['agreed'] else 'no', 'yes' if 'e' in BY.get(t['id'], {}) else '', 'yes' if 'h' in BY.get(t['id'], {}) else '', ' '.join(f'{N.LEVEL[l]}: {x["label"].lower()}. {x["why"]}' for l, x in U.of(t['id'])), *split(t['id'])] for t in sorted(D['tasks'], key=lambda t: (t['occ'], t['id']))])
    H, L, M, V, Q, X = [], [], [], [], [], []
    for r in order:
        x = REC(r); b = base(r); h = x['result']['hours_from_scratch']; met = {B.norm(z['complaint']) for z in r['answered']}; note = lambda t: 'yes' if B.norm(t) in met else ''
        H += [b + [k, y['hours'], y['why']] for k, y in enumerate(x['hours_from_scratch'], 1)]
        for k, y in enumerate(x['left_for_a_person'], 1):
            for what, m in [(z['what'], z['minutes']) for z in y['todo']] or [('', round(J4.minutes(y, h), 1))]: L.append(b + [k, y['left'], what, m, y['why'], y['reading'], note(what)])
        bad = [y['what'] for y in x['check']['mistakes'] if y['matters']]; X += [b + [k, z['mistake'], bad[z['mistake'] - 1], z['what'], z['minutes']] for k, y in enumerate(x.get('putting_mistakes_right', []), 1) for z in sorted(y['fixes'], key=lambda z: z['mistake'])]
        M += [b + [k, y['what'], 'yes' if y['matters'] else 'no', y['kind'], note(y['what'])] for k, y in enumerate(x['check']['mistakes'], 1)]; V += [b + [k, y['grade'], *[y[a] for a in ASPECTS], y['strength'], y['weakness'], y['why']] for k, y in enumerate(x['judges'], 1)]
        rep = [(k, m) for k, i in enumerate(x['inspectors'], 1) for m in i['mistakes']]; Q += [b + [z['n'], rep[z['n'] - 1][0], rep[z['n'] - 1][1]['what'], 'yes' if rep[z['n'] - 1][1]['matters'] else 'no', 'yes' if z['real'] else 'no', z['why']] for z in x['check']['rulings'] if 0 < z['n'] <= len(rep)]
    n['hours.csv'] = table('hours.csv', 'onet_task_id level estimate hours_from_scratch why'.split(), H); n['left_for_a_person.csv'] = table('left_for_a_person.csv', 'onet_task_id level judge answer what_is_left minutes why minutes_to_read covering_note_answers_it'.split(), L)
    n['putting_mistakes_right.csv'] = table('putting_mistakes_right.csv', 'onet_task_id level judge number mistake what_has_to_be_done minutes'.split(), X)
    n['mistakes.csv'] = table('mistakes.csv', 'onet_task_id level number mistake matters kind covering_note_answers_it'.split(), M); n['reports.csv'] = table('reports.csv', 'onet_task_id level number inspector report inspector_says_it_matters confirmed why'.split(), Q)
    n['judges.csv'] = table('judges.csv', ['onet_task_id', 'level', 'judge', 'grade_1_to_5', *ASPECTS, 'what_it_does_best', 'what_holds_it_back', 'why'], V)
    q = []
    for c in sorted(D['occ']):
        o = D['occ'][c]; k = collections.Counter(F[i]['cls'] for i in o['tasks']); w = WAGE.get(c, {}); row = [c, o['title'], FAM.get(c[:2], ''), len(o['tasks']), k['computer'], k['part'], k['not']]
        for l in 'eh': t = total([BY[i][l] for i in o['tasks'] if l in BY.get(i, {})]); row += [t['n'], round(t['each'], 1), round(t['saved'], 1), t['none'], round(t['mistakes'], 2)] if t else [0] + [''] * 4
        q.append(row + [o.get('zone') or '', w.get('wage') or '', w.get('emp') or '', str(B.job_folder(c)) if c in HAVE else ''])
    n['jobs.csv'] = table('jobs.csv', ['job_code', 'job', 'job_family', 'onet_tasks', 'computer_tasks', 'partly_computer_tasks', 'other_tasks'] + [f'{l}_{k}' for l in ('everyday', 'demanding') for k in ('done', 'minutes_left_per_assignment', 'time_saved_percent', 'no_human_effort_needed', 'mistakes_that_matter_per_assignment')] + ['onet_job_zone_1_to_5', 'median_pay', 'people_employed', 'folder'], q)
    return n


WHO = dict(human='professional', real=N.ID, op45='Claude Opus 4.5', op47='Claude Opus 4.7')


ALLNOTES = len(list((W / 'gdp_again').glob('*/*/clean'))) >= 255   # all 286 pieces by AIs have been graded with the covering note (27 of them are in gdp_note), not only those for nine requests
def gdpval():
    """our graders' numbers on GDPval work, by GDPval's own task ids; no text, because the requests and the work are not ours to publish"""
    G = {int(r['id']): r for r in json.load(open(B.SHARED / 'gdpval.json'))}; rows = []; side = []; mark = {'A clearly': 2, 'A slightly': 1, 'equal': 0, 'B slightly': -1, 'B clearly': -2}; out = collections.defaultdict(list); pairs = collections.defaultdict(list)
    for d in sorted((W / 'gdp/r').iterdir()):
        i = int(d.name); h = J(W / f'time/hours/{i}.json')
        if not h: continue
        hs = [x['hours'] for x in h['votes']]; hh = st.median(hs)
        for v in WHO:
            g = {n: J(d / v / f'g3/{n}.json') for n in ('c', 'j1', 'j2', 'j3')}; t = J(W / f'time/gdp/{i}.{v}.json')
            if not all(g.values()) or not t: continue
            q = W / f'gdp_note/{i}/{v}'; q = W / f'gdp_again/{i}/{v}' if ALLNOTES and not (q / 'clean').exists() else q; new = (q / 'clean').exists()   # graded again with the covering note: at first only where the request wants something said in the reply or leaves it open
            for g, votes, counts in [(g, t['votes'], not new)] + ([({n: J(q / f'{n}.json') for n in ('c', 'j1', 'j2', 'j3')}, [J(q / f't{k}.json') for k in (1, 2, 3)], True)] if new else []):
                left = [J4.minutes(x, hh) for x in votes]; m = g['c']['mistakes']; bad = [x['what'] for x in m if x['matters']]; alone = round(st.median(left), 1); more = J(W / f'fix/gdp/{i}.{J5.key(bad)}.json') if bad and not alone else None; fix = [J5.minutes(x) for x in more['votes']] if more else ['', '', '']; a = [g[f'j{k}']['grade'] for k in (1, 2, 3)]; res = dict(hours_from_scratch=hh, minutes_left=alone if alone or not bad else round(J5.settle(more['votes'], hh), 1) if more else None, mistakes_that_matter=len(bad))
                if counts: out[v].append(dict(result=res))
                rows.append([G[i]['task'], G[i]['occ'], WHO[v], 'there is none' if v == 'human' else 'shown to the graders' if new and counts else 'not shown', 'yes' if counts else 'no', *hs, hh, *[round(x, 1) for x in left], alone, *fix, yes(res['minutes_left']), yes(B.free(res)), res['mistakes_that_matter'], len(m) - res['mistakes_that_matter'], *a, B.mid(a)])
        for p in sorted(d.glob('side3_human_*.json')):
            x = J(p); v, k = p.stem.split('_')[2:4]; s = mark[x['prefer']] * (1 if x['A'] == v else -1); pairs[v].append(s); side.append([G[i]['task'], G[i]['occ'], WHO[v], k, 'A' if x['A'] == v else 'B', s, *[0 if x[a] == 'same' else 1 if x[x[a]] == v else -1 for a in ASPECTS]])
    rows.sort(key=lambda r: (r[0], list(WHO.values()).index(r[2]), r[4])); side.sort(key=lambda r: (r[0], r[2], r[3]))
    n = {'gdpval_grades.csv': table('gdpval_grades.csv', 'gdpval_task_id occupation work_by covering_note counts hours_1 hours_2 hours_3 hours_from_scratch minutes_left_1 minutes_left_2 minutes_left_3 minutes_left_by_the_judges_alone minutes_to_put_mistakes_right_1 minutes_to_put_mistakes_right_2 minutes_to_put_mistakes_right_3 minutes_left_for_a_person no_human_effort_needed mistakes_that_matter harmless_slips grade_1 grade_2 grade_3 grade_1_to_5'.split(), rows),
         'gdpval_side_by_side.csv': table('gdpval_side_by_side.csv', ['gdpval_task_id', 'occupation', 'ai_work_by', 'vote', 'ai_shown_as', 'preference', *ASPECTS], side), **(dict(gdp_again=1) if ALLNOTES else {})}
    return n, {v: total(L) for v, L in out.items()}, {v: 100 * sum(s >= 0 for s in L) / len(L) for v, L in pairs.items()}


# ---------------------------------------------------------------- judges from other companies
CONTROL = True   # also publish the study's own model asked through the same program (repeated by 08:27Z on 2026-12-11; final, says the thread with the outside judges)
OWN = {'a new Claude model': N.ID, "a professional": 'professional', 'professional': 'professional'}


def outside():
    """the answers of judges from other companies (from the thread that runs them), on this repository's assignments in full and on GDPval work as numbers only"""
    p = W / 'outside/votes.csv'; G = {int(r['id']): r for r in json.load(open(B.SHARED / 'gdpval.json'))}; rows = []
    if not p.exists(): return {}, None
    V = [r for q in (p, W / 'outside/votes_demanding.csv', W / 'outside/votes_everyday_msg.csv') if q.exists() for r in csv.DictReader(q.open())]   # the later files hold the sample of demanding work and the everyday work judged again with the covering note
    cols = 'minutes_left hours_from_scratch minutes_to_read grade accuracy coverage judgment clarity finish mistakes_that_matter slips'.split(); say = {'what is left to do': 'what is left', 'place among 100 professionals': 'comparison with professionals', 'hours from scratch': 'hours from scratch', 'side by side': 'side by side'}
    LEV = dict(everyday='e', demanding='h', demanding_msg='h', everyday_msg='e')
    for r in V:
        if r['judge_kind'] not in (('outside model', 'control') if CONTROL else ('outside model',)): continue
        g = r['set'] == 'gdp'; i = int(r['task']); mine = r['judge_kind'] == 'control'
        if not g and LEV.get(r['set'], r['set'][0]) not in BY.get(i, {}): continue
        rows.append(['GDPval' if g else 'demanding' if r['set'] == 'demanding_msg' else 'everyday' if r['set'] == 'everyday_msg' else r['set'], G[i]['task'] if g else i, OWN.get(r['work_by'], r['work_by']), N.ID + ' (through the same program)' if mine else N.JUDGE.get(r['judge'], r['judge']), r['judge_company'], say.get(r['asked'], r['asked']), ('its own' if r['way'] == 'chain' else '' if r['way'] not in ('time', 'place') else 'from the first graders' if r['set'] in ('everyday', 'demanding') else 'from the graders whose answers count'), r['left_to_do'], *[r[k] for k in cols], OWN.get(r['prefers'], r['prefers']), r['strength_of_preference'], *(['', '', '', ''] if g else [r['to_do'], r['strength'], r['weakness'], r['why']]), r.get('run', '')])
    rows.sort(key=lambda r: (r[0], str(r[1]), r[5], r[3], r[2]))
    n = table('outside_judges.csv', ['set', 'task_id', 'work_by', 'judge', 'company', 'question', 'list_of_mistakes', 'answer', 'minutes_left', 'hours_from_scratch', 'minutes_to_read', 'grade_1_to_5', *ASPECTS, 'mistakes_that_matter', 'harmless_slips', 'prefers', 'how_clearly', 'what_is_left', 'what_it_does_best', 'what_holds_it_back', 'why', 'run'], rows)
    x = J(W / 'outside/results.json'); left = {a['on']: a for a in x['time']['left'] if a['judge'] == 'outside judges together' and a['way'] == 'both'}
    k, ref = ruled()
    return {'outside_judges.csv': n, **k}, dict(control=CONTROL, ref=ref, two=J(W / 'outside/two_judges.json'), strict=stricter(), neutral=neutral(), left=left, side={a['judge']: a for a in x['side'] if a['kind'] == 'outside model' and a['work_by'] == 'Claude Opus 4.5'}, own={a['judge']: a for a in x['side'] if a['kind'] == "project's own" and a['work_by'] == 'Claude Opus 4.5'})


def stricter():
    """the judges from other companies by the rule that counts here: no human effort is needed only where nothing is left to do and no mistake that matters was confirmed. They had the files alone and the list of mistakes from the grading here that had the files alone too, so they are compared with that one.
    Where they left nothing to do although that list has a mistake that matters, the minutes to put it right are those of the judges here, because they cannot be asked again. -> all: the share of all everyday assignments if they are right, which is what the graders here say about all of them, plus the difference between the two sides on the judged ones, plus the difference between the stronger and the two drawn judges. They judged about one assignment of each job, so in the first difference a judged one stands for all assignments of its job. The interval comes from drawing the jobs again 4,000 times"""
    p = W / 'outside/two_judges.csv'; E = {r['i']: r for r in ROWS if r['l'] == 'e'}
    if not p.exists(): return None
    import numpy as np
    alone = lambda r: r['first'] or r['result']; base = lambda r: r['result'] if r['reply'] in ('yes', 'maybe') else alone(r)   # base: with the covering note where the request wants something said in the reply, as these gradings were when the others were asked
    L = []; own = []
    for x in csv.DictReader(p.open()):
        i = int(x['task'])
        if i not in E: continue
        r = E[i]; a = alone(r); more = None
        if a['mistakes_that_matter']: c = json.loads((R / r['folder'] / 'record.json').read_text()); c = c.get('first_grading', c); more = B.FIX.get(('e', i), {}).get(J5.key([m['what'] for m in c['check']['mistakes'] if m['matters']])); more = J(more)['votes'] if more else None
        def left(k):
            h, m = float(x[k + '_hours_from_scratch']), float(x[k + '_minutes_left']); m = h * 60 if x[k + '_left'] == 'start again' else m
            return (None if not more else J5.settle(more, h)) if not m and a['mistakes_that_matter'] else m, h
        L.append(dict(at=r['occ'], job=x['job'], us=(a['minutes_left'], a['hours_from_scratch']), pair=[left('outside_1'), left('outside_2')], strong=left('strong') if x['strong_judge'] else None, held=a['mistakes_that_matter'], slips=a['harmless_slips']))
        if x.get('scratch_1_left') and x.get('scratch_2_left'): own.append((a['minutes_left'] == 0, [x[f'scratch_{n}_left'] == 'nothing' and not float(x[f'scratch_{n}_mistakes_that_matter'] or 0) for n in (1, 2)]))
    none = lambda v: v[0] is not None and v[0] < .05; some_ = lambda V: 100 * st.mean(map(none, V)); kept = lambda V: None if any(m is None for m, _ in V) else 100 * (1 - sum(m for m, _ in V) / 60 / sum(h for _, h in V)); P_ = [v for x in L for v in x['pair']]; Z_ = [x for x in L if x['strong']]
    at = {j: k for k, j in enumerate(sorted({r['occ'] for r in E.values()}))}; n = len(at); every = np.bincount([at[r['occ']] for r in E.values()], minlength=n); jt = np.array([at[x['at']] for x in L]); w = every[jt] / np.bincount(jt, minlength=n)[jt]; draws = np.vstack([np.ones(n), np.random.default_rng(91).multinomial(n, np.ones(n) / n, size=4000)]).astype(float)
    mean = lambda jobs, y, w: (draws[:, jobs] @ (w * np.array(y, float))) / (draws[:, jobs] @ w); d = [st.mean(map(none, x['pair'])) - none(x['us']) for x in L]; g = [none(x['strong']) - st.mean(map(none, x['pair'])) for x in Z_]
    y = 100 * (mean(np.array([at[r['occ']] for r in E.values()]), [B.free(base(r)) for r in E.values()], np.ones(len(E))) + mean(jt, d, w) + (mean(np.array([at[x['at']] for x in Z_]), g, np.ones(len(g))) if g else 0)); q = [st.mean(o[n] for _, o in own) for n in (0, 1)] if own else None
    return dict(tasks=len(L), jobs=len({x['job'] for x in L}), checked=len(Z_), all_tasks=len(E), here=100 * st.mean(B.free(base(r)) for r in E.values()), us=some_([x['us'] for x in L]), pair=some_(P_), level=some_(P_) + 100 * st.mean(g) if g else some_(P_), saved_us=kept([x['us'] for x in L]), saved_pair=kept(P_), strong=some_([x['strong'] for x in Z_]) if Z_ else None, pair_strong=some_([v for x in Z_ for v in x['pair']]) if Z_ else None, all=float(y[0]), interval=[float(v) for v in np.percentile(y[1:], [2.5, 97.5])],
                clean={k: (some_([x['us'] for x in G]), some_([v for x in G for v in x['pair']])) for k, f in (('none', lambda x: not x['held'] and not x['slips']), ('slips', lambda x: not x['held'] and x['slips'])) for G in [[x for x in L if f(x)]]},
                own=dict(tasks=len(own), us=100 * st.mean(u for u, _ in own), them=100 * st.mean(v for _, o in own for v in o), agree=100 * st.mean(o[0] == o[1] for _, o in own), chance=100 * (q[0] * q[1] + (1 - q[0]) * (1 - q[1]))) if len(own) >= 50 else None)


def neutral():
    """the same rule by the list of a strong model from a third company that had neither done nor graded the work and ruled on everybody's reports. The judges here had this list when they said what is left"""
    o = W / 'outside'; E = {r['i']: r for r in ROWS if r['l'] == 'e'}; plan = J(o / 'referee/plan.json')
    if not plan: return None
    said = lambda u: J(o / f"referee/answers/{u['referee']}/everyday/{u['task']}/real/referee/c.json"); last = max(k for k, u in enumerate(plan['units']) if said(u)); X = []   # it went through the assignments in an order drawn at random, until the money was used up
    for u in plan['units'][:last + 1]:
        i = u['task']; reports = J(o / f'pooled/everyday/{i}/c.json')['reports']; c = said(u); t = [J(o / f'referee/left/everyday/{i}/t{k}.json') for k in (1, 2, 3)]
        if i not in E or reports and not (c and all(t)): continue
        us = B.free(E[i]['first'] or E[i]['result']); X.append((us, sum(x['left'] == 'nothing' for x in t) >= 2 and not any(m['matters'] for m in c['mistakes']) if reports else us, not reports))   # where nobody had reported anything there was nothing to rule on
    import numpy as np
    d = 100 * np.random.default_rng(7).choice(np.array([float(b) for _, b, _ in X]), (100000, len(X))).mean(1); return dict(tasks=len(X), silent=sum(q for _, _, q in X), us=100 * st.mean(a for a, _, _ in X), neutral=100 * st.mean(b for _, b, _ in X), interval=[float(v) for v in np.percentile(d, [2.5, 97.5])])


def ruled():
    """every mistake that anybody reported on the tasks which two outside judges inspected themselves, with the rulings of two checkers"""
    B.load_ruled(W); f = lambda v: {True: 'yes', False: 'no', None: ''}.get(v, v) if not isinstance(v, str) else v; L = [(int(k[1:]), n, r) for k, x in B.RULED.items() if 'e' in BY.get(int(k[1:]), {}) for n, r in enumerate(x, 1)]
    if not L: return {}, None
    return {'reports_ruled_on.csv': table('reports_ruled_on.csv', ['onet_task_id', 'level', 'report', *L[0][2]], [[i, 'everyday', n, *[f(v) for v in r.values()]] for i, n, r in L])}, J(W / 'outside/referee.json')


# ---------------------------------------------------------------- checks on the graders
AGAIN = []   # everyday work that was graded twice without the covering note: both results
PLANTED = [0, 0]   # versions with planted mistakes whose graders did not have the covering note, and those whose graders had it
def tests():
    L = []; X = []
    for p in sorted((R / 'grader-tests').glob('*/record.json'), key=lambda p: int(p.parent.name.split('-')[0])):
        x = json.loads(p.read_text()); a = x['first_grading']; L.append((p.parent.name, x))
        for k, v in (('second_grading', 'second grading'), ('with_covering_note', 'second grading with the covering note'), ('hurried', 'hurried version'), ('sabotaged', 'planted mistakes')):
            if k in x: b = x[k]['result']; X.append([x['onet_task_id'], x['level'], v] + [yes(y[z]) for z in ('minutes_left', 'no_human_effort_needed', 'minutes_left_by_the_judges_alone', 'mistakes_that_matter', 'harmless_slips', 'grade') for y in (a, b)] + [f'grader-tests/{p.parent.name}'])
    PLANTED[:] = [sum('sabotaged' in x and bool(x['sabotaged'].get('graders_saw_covering_note')) == k for _, x in L) for k in (False, True)]
    n = table('grader_tests.csv', ['onet_task_id', 'level', 'check'] + [f'{z}_{w}' for z in ('minutes_left', 'no_human_effort_needed', 'minutes_left_by_the_judges_alone', 'mistakes_that_matter', 'harmless_slips', 'grade') for w in ('original', 'check')] + ['folder'], X)
    P_ = [(x, n_, k + 1, q) for n_, x in L for k, q in enumerate((x.get('sabotaged') or {}).get('planted') or []) if 'found' in q]; m = table('planted_mistakes.csv', 'onet_task_id level number severity kind where planted found why graders_saw_covering_note folder'.split(), [[x['onet_task_id'], x['level'], k, q['severity'], q['kind'], q['where'], q['what'], 'yes' if q['found'] else 'no', q['why'], 'yes' if x['sabotaged'].get('graders_saw_covering_note') else 'no', f'grader-tests/{n_}'] for x, n_, k, q in P_])
    of = lambda c: (lambda Y: f'{sum(q["found"] for q in Y):,} of {len(Y):,}')([q for _, _, _, q in P_ if c(q)]); caught = f' One by one, they found {of(lambda q: True)} planted mistakes, and {of(lambda q: q["severity"] == "serious")} serious ones. Something that had been made wrong was found more often ({of(lambda q: q["kind"] == "made wrong")}) than something that had been taken out, such as a warning ({of(lambda q: q["kind"] == "taken out")}). [Every planted mistake](../data/planted_mistakes.csv)' if P_ else ''
    worse = lambda k: [(x['first_grading'], x[k]['result']) for _, x in L if k in x]; s = []; AGAIN[:] = [(x['first_grading'], x['second_grading']['result']) for _, x in L if 'second_grading' in x and x['level'] == 'everyday']
    if y := worse('second_grading'): s.append(f'- **Second grading** ({len(y)}): fresh graders got the same work. On average the two gradings differ by {st.mean(abs(a["mistakes_that_matter"] - b["mistakes_that_matter"]) for a, b in y):.1f} mistakes that matter. They agree on whether human effort is needed in {sum(B.free(a) == B.free(b) for a, b in y)} of {len(y)}.')
    if y := worse('with_covering_note'): s.append(f'- **Second grading with the covering note** ({len(y)}): fresh graders got the same work together with the AI\'s covering note, which the first graders had not seen. [What this showed](covering-notes.md)')
    small = [x for _, x in L if 'hurried' in x and x['hurried']['attempt']['model'] != N.ID]
    for k, t in (('hurried', 'the assignment was done again in a hurry, at low effort' + (f', by the same model for everyday assignments and by a smaller one, {small[0]["hurried"]["attempt"]["model"]}, for demanding ones' if small else ' by the same model')), ('sabotaged', 'an AI planted three mistakes in the finished work, one serious and two moderate' + (f'. For the last {PLANTED[1]}, the graders had the covering note as well, changed to match the mistakes' if PLANTED[1] else ''))):
        if y := worse(k): s.append(f'- **{dict(hurried="Hurried version", sabotaged="Planted mistakes")[k]}** ({len(y)}): {t}. The graders found more mistakes that matter than in the original in {sum(b["mistakes_that_matter"] > a["mistakes_that_matter"] for a, b in y)} of {len(y)}.' + (caught if k == 'sabotaged' else ''))
    kinds = [k for k in (('second_grading', 'again'), ('with_covering_note', 'with note'), ('hurried', 'hurried'), ('sabotaged', 'planted')) if any(k[0] in x for _, x in L)]; f = lambda x, k, z: str(x[k]['result'][z]) if k in x else ''
    rows = ['| Assignment | Level | ' + ' | '.join(['Mistakes that matter: first grading'] + [v for _, v in kinds]) + ' |', '|:---|:---|' + '---:|' * (1 + len(kinds))] + [f'| [{cell(x["assignment"])}]({url(n_)}/) | {x["level"]} | ' + ' | '.join([str(x['first_grading']['mistakes_that_matter'])] + [f(x, k, 'mistakes_that_matter') for k, _ in kinds]) + ' |' for n_, x in L]
    put(R / 'grader-tests/README.md', '\n\n'.join(['# Checks on the graders', '[Front page](../README.md) · [the same as a table](../data/grader_tests.csv)' + (' · [the same work graded twice](graded-twice.md)' if (R / 'grader-tests/graded-twice.md').exists() else ''), f'With {sum(x["level"] == "everyday" for _, x in L)} of the {sum(r["l"] == "e" for r in ROWS):,} everyday assignments and {sum(x["level"] == "demanding" for _, x in L)} of the {sum(r["l"] == "h" for r in ROWS):,} demanding ones here, the graders were tested. They were never told that a piece was a test. How the AI\'s covering note changes the grades is on [a page of its own](covering-notes.md). Everything here is simulated, and the files in the `sabotaged` folders are wrong on purpose.', '\n'.join(s), '## Every check', 'The table shows the original first, then the second grading of the same work ("again")' + (', the second grading by graders who also had the covering note ("with note")' if any('with_covering_note' in x for _, x in L) else '') + ', the hurried version and the version with planted mistakes.', '\n'.join(rows)]) + '\n')
    return {'grader_tests.csv': n, **({'planted_mistakes.csv': m} if m else {})}, len(L)


# ---------------------------------------------------------------- the covering note and the grades
GROUPS = (('e', 'yes', 'Everyday | yes'), ('e', 'maybe', 'Everyday | open'), ('e', 'no', 'Everyday | no'), ('h', 'yes', 'Demanding | yes'), ('h', 'maybe', 'Demanding | open'), ('h', 'no', 'Demanding | no'))


def covering():
    """how the graders came to have the AI's covering note: work that was graded without it and then with it, the check on 150 assignments that led to this, and the graders' complaints that a note answers"""
    K = ('minutes_left', 'time_saved_percent', 'no_human_effort_needed', 'minutes_left_by_the_judges_alone', 'judges_who_say_nothing_is_left', 'mistakes_that_matter', 'harmless_slips', 'grade'); by = lambda r: (r['l'] != 'e', ('yes', 'maybe', 'no', '').index(r['reply']), r['i']); drawn = set(json.loads((W / 'regrade/check_sample.json').read_text()))
    both = [(r, r['first'], r['result']) for r in sorted((r for r in ROWS if r['noted']), key=by)]; chk = [(r, r['first'], r['result']) if r['noted'] else (r, r['result'], r['checked']) for r in sorted(ROWS, key=by) if r['l'] == 'e' and r['i'] in drawn and (r['noted'] or r['checked'])]; only = [x for x in chk if not x[0]['noted']]   # only: graded with the note as a check, and the grading without it still counts
    A = sorted((r for r in ROWS if r['answered']), key=lambda r: (r['l'] != 'e', r['i'])); Q = collections.Counter((r['l'], r['reply']) for r in ROWS if r['reply']); read = {l: sum(v for (a, _), v in Q.items() if a == l) for l in 'eh'}; size, told = ({l: sum(r['l'] == l and (k or r['told']) for r in ROWS) for l in 'eh'} for k in (1, 0)); wait = {l: size[l] - told[l] for l in 'eh'}
    n = table('graded_with_covering_note.csv', ['onet_task_id', 'level', 'something_wanted_in_the_reply', 'words_of_the_request', 'which_grading_counts'] + [f'{k}_{w}' for k in K for w in ('without_note', 'with_note')] + ['folder'],
              [[r['i'], N.LEVEL[r['l']], r['reply'], r['words'], 'the one with the note' if L is both else 'the one without the note (this is a check)'] + [yes(x[k]) for k in K for x in (a, b)] + [r['folder']] for L in (both, only) for r, a, b in L])
    if not (both or chk or A): return {}, None
    two = lambda L: [total([dict(result=x[k]) for x in L]) for k in (1, 2)]; none = B.free; link = lambda r: f'[{cell(r["title"])}](../{url(r["folder"])}/)'
    def line(name, L): a, b = two(L); return f'| {name} | {a["n"]:,} | ' + ' | '.join((pct(a['none'], a['n']), pct(b['none'], b['n']), f'{a["mistakes"]:.2f}', f'{b["mistakes"]:.2f}')) + ' |'
    groups = [(name, [x for x in both if (x[0]['l'], x[0]['reply']) == (l, m)]) for l, m, name in GROUPS]; tab = ['| Level | Something wanted in the reply | Assignments | No human effort needed: without the note | with it | Mistakes that matter, per assignment: without | with |', '|:---|:---|' + '---:|' * 5] + [line(name, L) for name, L in groups + [('Everyday, the check | no', only)] if L]
    share = lambda l, m: f'{Q[(l, m)]:,} ({100 * Q[(l, m)] / read[l]:.1f}%)' if read[l] else ''
    L = ['# The covering note and the grades', '[Front page](../README.md) · [Checks on the graders](README.md) · [every assignment that was graded both ways, as a table](../data/graded_with_covering_note.csv)',
         'The AI that did the work was told that its last message would be read as the covering note. At first the graders did not see this note, because the work of professionals with which the AI\'s is compared comes without one. But a person who gets the work reads the note too. It can say something that was asked for, and it can hold mistakes of its own. So the rule was changed, in three steps.',
         '## How the rule was changed', '**1. Requests that want something said in the reply.** Some do, such as "When you send it back, just tell me in the email how many adds, updates and deletes there are". Where the AI had said it there, the graders called it missing. So an AI reader looked at each request alone, without the work and the grades, and said whether it wants something said in the reply ([prompt](../prompts/' + N.prompt('read-what-the-reply-should-say') + ')). Where the answer was yes or open, new graders went through the work from the start, with the note.',
         f'| | Everyday | Demanding{f" (the first {read['h']:,})" if size["h"] > read["h"] + 5 else ""} |\n|:---|---:|---:|\n' + '\n'.join(f'| {t} | {share("e", m)} | {share("h", m)} |' for m, t in (('yes', 'The request wants something said in the reply'), ('maybe', 'It leaves open whether something is to be said there'), ('no', 'Everything it asks for belongs in the files')))]
    if chk:
        a, b = two(chk); c, d = (total([dict(result=x[k]) for x in AGAIN]) if AGAIN else None for k in (0, 1)); worse = b['mistakes'] > a['mistakes'] and b['none'] < a['none']
        L.append(f'**2. A check on the others.** {len(chk)} everyday assignments, drawn at random from those where everything belongs in the files, were graded again with the note as well. The new graders found {b["mistakes"]:.2f} mistakes that matter per assignment, where the first ones had found {a["mistakes"]:.2f}, and no human effort was needed for {pct(b["none"], b["n"])} of the assignments, not {pct(a["none"], a["n"])}.' + (' A note can hold mistakes, such as a figure that differs from the files. So leaving it out makes the AI look a little better than it is.' if worse else '')
                 + (f' Grading twice alone does not do this: where other everyday work was graded twice without the note ({c["n"]} assignments, see [Checks on the graders](README.md)), no human effort was needed for {pct(c["none"], c["n"])} the first time and {pct(d["none"], d["n"])} the second, with {c["mistakes"]:.2f} and {d["mistakes"]:.2f} mistakes that matter.' if c and worse and d['mistakes'] <= c['mistakes'] + .05 else ''))
    L.append('**3. All work.** Now the graders have the note with every assignment. New work gets it from the start, and ' + (f'the work from before is being graded again with it, whether its first result was good or bad. So far {some(told["h"], size["h"])} demanding and {some(told["e"], size["e"])} everyday assignments here have been graded with the note. The others still show their first grades, which are probably a little too good.' if wait['e'] + wait['h'] else 'the work from before was graded again with it, whether its first result was good or bad.') + ' Where there are two gradings, the one with the note counts. The first one is kept on the assignment\'s page and in its `record.json`.')
    if A: L.append(f'In {plural(len(A), "assignment")} that {"has" if len(A) == 1 else "have"} not been graded again yet, the note answers a complaint of the graders entirely. The complaint is marked on the assignment\'s page and [listed below](#complaints-that-the-covering-note-answers).')
    L += ['## What it changed', 'Two gradings of the same work always differ a little, so single results can go either way. The two also lie on either side of an hour in which our judges of what is left grew milder, at about 22:00 UTC on 12 December ([the front page](../README.md) tells of it): the first grades are mostly from before it and the second from after. That step was in the judges\' own answers. Across it the share that needs no human effort and the number of confirmed mistakes stayed where they were, and those are the two measures in the table.', '\n'.join(tab)]
    if both: L.append(f'In {sum(not none(a) and none(b) for _, a, b in both):,} of the {len(both):,} assignments that were graded again for this, no human effort is needed by the new grades but some was by the first. In {sum(none(a) and not none(b) for _, a, b in both):,} it is the other way round.')
    L.append('In their first round, on 11 December, the judges from other companies did not see the note either. They were asked again with the note later ([the second opinion on everyday work](../second-opinion-everyday/README.md)). The graders of the hurried versions'  + (f' and of the first {PLANTED[0]} versions with planted mistakes' if PLANTED[1] else ' and of those with planted mistakes') + ' did not see it, so their answers are compared with the first grading of the work.')
    if A: L += ['## Complaints that the covering note answers', 'One agent compared the note with every complaint of the graders, and a second, stricter one looked at what it had found. Only complaints that fall entirely are listed.', '| Assignment | Level | Complaint | What it was | Why the note answers it |\n|:---|:---|:---|:---|:---|\n' + '\n'.join(f'| {link(r) if not k else ""} | {N.LEVEL[r["l"]] if not k else ""} | {cell(x["complaint"])} | {x["kind"]} | {cell(x["why"])} |' for r in A for k, x in enumerate(r['answered']))]
    put(R / 'grader-tests/covering-notes.md', '\n\n'.join(L) + '\n')
    return {'graded_with_covering_note.csv': n}, dict(again=len(both), answered=len(A), told=told, wait=wait, check=dict(n=len(chk), without=two(chk)[0], with_=two(chk)[1]) if chk else None)


# ---------------------------------------------------------------- mistakes that could hurt somebody
def danger():
    """the paper's list of mistakes that could physically hurt somebody (danger.csv; danger.json says how many pieces were looked at). Each mistake is looked up in its assignment's record, so that a list that does not fit the repository is noticed"""
    if not (W / 'danger.csv').exists(): return {}, None
    level = dict(everyday='e', demanding='h'); by = {(r['l'], str(r['i'])): r for r in ROWS}; rows, lost, hit = [], [], collections.defaultdict(set); find = lambda g, t: next((k for k, y in enumerate(((g or {}).get('check') or {}).get('mistakes', []), 1) if B.norm(y['what']) == B.norm(t)), None)
    for d in sorted(csv.DictReader((W / 'danger.csv').open(newline='', encoding='utf-8-sig')), key=lambda d: (int(d['task']), d['level'] != 'everyday')):
        l = level[d['level']]; r = by.get((l, d['task'])); x = json.loads((R / r['folder'] / 'record.json').read_text()) if r else {}; k = find(x, d['mistake'])
        if not k and not find(x.get('first_grading'), d['mistake']): lost.append(f'{l}{d["task"]}'); continue
        hit[l].add(r['i']); rows.append([r['i'], d['level'], k or '', d['mistake'], d['who_could_be_hurt'], d['what_could_happen'], d['how_bad'], d['how_likely'], d['noticed_in_time'], d['judges_who_would_stop_it'], D['occ'][r['occ']]['title'], r['title'], r['folder']])
    if lost: print('dangerous mistakes that are in no record (left out):', len(lost), ' '.join(lost[:20]))
    n = table('dangerous_mistakes.csv', 'onet_task_id level number mistake who_could_be_hurt what_could_happen how_bad how_likely noticed_in_time judges_of_3_who_would_stop_it job assignment folder'.split(), rows)
    return {'dangerous_mistakes.csv': n}, dict(json.loads((W / 'danger.json').read_text()), mistakes=n, **{l: len(hit[l]) for l in 'eh'}, regraded=sum(not x[2] for x in rows))


# ---------------------------------------------------------------- tasks done a second time
def repeats():
    """everyday tasks that were done twice: the same assignment by another agent, and another assignment for the same O*NET task"""
    P_ = [(l, i) for l in 'an' for i in sorted(TWICE[l]) if 'e' in BY.get(i, {})]
    if not P_: return {}, None
    K = ('hours_from_scratch', 'minutes_left', 'time_saved_percent', 'no_human_effort_needed', 'minutes_left_by_the_judges_alone', 'judges_who_say_nothing_is_left', 'mistakes_that_matter', 'harmless_slips', 'grade'); what = dict(a='same assignment', n='new assignment'); both = sorted({i for _, i in P_}); first = {i: BY[i]['e'] for i in both}
    plain = sum(r['told'] for r in first.values()) > len(first) / 2   # the first time has been graded again with the covering note, the second has not: then both sides count without the note
    if plain: old = lambda r: dict(r, result=r['first'] or r['result']); first = {i: old(r) for i, r in first.items()}; TWICE.update({l: {i: old(r) for i, r in TWICE[l].items()} for l in 'an'})
    n = table('repeats.csv', ['onet_task_id', 'job', 'second_time'] + [f'{k}_{w}' for k in K for w in ('first', 'second')] + ['internet_blocked_first', 'internet_blocked_second', 'folder_first', 'folder_second'],
              [[i, D['occ'][T[i]['occ']]['title'], what[l]] + [yes(r['result'][k]) for k in K for r in (first[i], TWICE[l][i])] + ['yes' if r['blocked'] else 'no' for r in (first[i], TWICE[l][i])] + [first[i]['folder'], TWICE[l][i]['folder']] for l, i in P_])
    s = {}
    for l in 'an':
        X = [(first[i]['result'], r['result']) for i, r in sorted(TWICE[l].items()) if i in first]
        if not X: continue
        z = B.free; p, q = (sum(z(x[k]) for x in X) / len(X) for k in (0, 1))
        s[l] = dict(n=len(X), first=total([first[i] for i in TWICE[l] if i in first]), second=total([r for i, r in TWICE[l].items() if i in first]), agree=100 * sum(z(a) == z(b) for a, b in X) / len(X), chance=100 * (p * q + (1 - p) * (1 - q)), mistakes=st.mean(abs(a['mistakes_that_matter'] - b['mistakes_that_matter']) for a, b in X))
    t0 = total(list(first.values())); C = [('First time', t0, None)] + [(dict(a='Same assignment again', n='New assignment')[l], s[l]['second'], s[l]) for l in 'an' if l in s]
    rows = ['| | ' + ' | '.join(c[0] for c in C) + ' |', '|:---|' + '---:|' * len(C)] + [f'| {a} | ' + ' | '.join(f(c) for c in C) + ' |' for a, f in (
        ('Assignments', lambda c: str(c[1]['n'])), ('No human effort needed', lambda c: f'{100 * c[1]["none"] / c[1]["n"]:.0f}%'), ('Share of a person\'s time saved', lambda c: '' if c[1]['saved'] is None else f'{c[1]["saved"]:.1f}%'), ('Mistakes that matter, per assignment', lambda c: f'{c[1]["mistakes"]:.1f}'),
        ('Same answer as the first time on whether human effort is needed', lambda c: f'{c[2]["agree"]:.0f}%' if c[2] else ''), ('Chance alone would give', lambda c: f'{c[2]["chance"]:.0f}%' if c[2] else ''), ('Difference from the first time in mistakes that matter (average)', lambda c: f'{c[2]["mistakes"]:.1f}' if c[2] else ''))]
    get = lambda l, i: first.get(i) if l == 'e' else TWICE[l].get(i); link = lambda r, t: f'[{t}](../{url(r["folder"])}/)' if r else ''
    every = ['| O*NET task | Left for a person: first time | same again | new assignment | Mistakes that matter: first time | same again | new assignment |', '|:---|' + '---:|' * 6] + [f'| {D["occ"][T[i]["occ"]]["title"]}: {cell(cut(T[i]["text"], 110))} | ' + ' | '.join([link(get(l, i), outcome(get(l, i))) if get(l, i) else '' for l in 'ean'] + [str(get(l, i)['result']['mistakes_that_matter']) if get(l, i) else '' for l in 'ean']) + ' |' for i in both]
    put(R / 'repeats/README.md', '\n\n'.join(['# Tasks done a second time', '[Front page](../README.md) · [the same as a table](../data/repeats.csv)', f'{len(both)} everyday tasks were drawn at random and done twice more, to see how much a result depends on chance.', '- **Same assignment again:** another agent got the same request and the same files.\n- **New assignment:** another author wrote a different assignment for the same O*NET task, with another employer, place and people, and another agent did it.', 'Nobody was told of the first time: not the author, not the worker, and not the graders. Everything here is simulated, and AI agents graded the work.' + (' They did not have the AI\'s covering note. The first attempts were graded again later with the note, but here they are shown with the grades from before, so that both sides were graded in the same way.' if plain else ''), '\n'.join(rows), '## Every task', 'Each answer leads to the assignment.', '\n'.join(every)]) + '\n')
    return {'repeats.csv': n}, dict(tasks=len(both), **s)


# ---------------------------------------------------------------- prompts
occ = dict(title='[occupation]', desc='[its description in O*NET]'); task = dict(text='[the task statement]'); seed = dict(place='[place]', month='[month and year]', size='[size of the employer]', channel='[how the request arrives]', tone='[tone]', names=['[nine names]']); LIST = '[list of the files]'
REP = [dict(where='[file and place]', what='[what the work says or does, and what is right]', evidence='[what the files say]')]; MIS = [dict(what='[a confirmed mistake that matters]', matters=True), dict(what='[a slip that would do no harm]', matters=False)]; ANS = ['[an answer the author worked out beforehand]']


def constants(name, *want):
    """texts from a program of the run that cannot be imported without starting it"""
    out = {}
    for x in ast.parse((B.SHARED / name).read_text()).body:
        if isinstance(x, ast.Assign) and isinstance(x.targets[0], ast.Name) and x.targets[0].id in want: out[x.targets[0].id] = ast.literal_eval(x.value)
    return [out[k] for k in want]


def parts(name, *want):
    """the same for texts and functions that build on each other"""
    X = [x for x in ast.parse((B.SHARED / name).read_text()).body if getattr(x, 'name', None) in want or isinstance(x, ast.Assign) and isinstance(x.targets[0], ast.Name) and x.targets[0].id in want]; out = {}
    exec(compile(ast.Module(X, []), name, 'exec'), out); return [out[k] for k in want]


def steps():
    """file, title, who, what it sees, texts [(label, text)], answer form, more; in the order of N.STEPS"""
    PS, PH, PF = constants('partly.py', 'SYSTEM', 'HOW', 'SCHEMA'); NOTE = ('Added to the list of what is in the folder since the graders have the covering note', constants('run2.py', 'LINE')[0].strip()); SEES = ', with the covering note ([not at first](../grader-tests/covering-notes.md))'; sib = ['[the job\'s other computer tasks, up to twelve]']; KS, KP, KF, KW = parts('kinds2.py', 'SYSTEM', 'prompt', 'SCHEMA', 'WORK'); QS, QP, QF = parts('planted2.py', 'SYSTEM', 'prompt', 'SCHEMA')
    return [
        ('sort-the-tasks', 'Sort every O*NET task by computer use', f'{N.CAP} and Claude Opus 5.5, each alone; {N.THE} again where they differ', 'a job and its task statements', [('System prompt', C.SYSTEM), ('Prompt', C.CODEBOOK + '\n\n# The job\n[occupation]: [its description in O*NET]\n\n# Task statements\n1. [task statement]\n\nSort all [number] statements. Return one entry per statement, with its number.'), ('The end of the prompt for the third reading, where the two differ', '# Contested statements\nTwo coders disagreed on these. Settle each one by the codebook. You may choose any class.\n1. [task statement]\n   (one coder said [class], the other said [class])')], C.SCHEMA, 'Both sorted all 18,838 statements and agreed on 93.3% of them (kappa 0.90). The third reading settled the other 1,267.'),
        ('write-an-everyday-assignment', 'Write an everyday assignment', N.CAP, 'one task statement and a setting drawn at random', [('System prompt', E.AUTHOR_SYSTEM), ('Prompt', E.author_prompt(task, occ, seed, sib))], None, 'The author built the request, its files and a private list of answers. The run checked that the files were there and that nothing from the private list had leaked, and sent the author back if not.'),
        ('write-a-demanding-assignment', 'Write a demanding assignment', N.CAP, 'one task statement and a setting drawn at random', [('System prompt', P.AUTHOR_SYSTEM), ('Prompt', P.author_prompt(task, occ, seed, sib, 'hard'))], None, 'The marking guide was used for a first way of grading that has been replaced. Its answers are still used in step ' + str(N.step('check-the-reports')) + '.'),
        ('do-the-work', 'Do the work', f'{N.CAP}, effort "high"', 'the request and its files, nothing else', [('System prompt', P.worker_system(occ)), ('Prompt', P.worker_prompt('[the request]')), ('Added at the end for the hurried version, in the checks on the graders (effort "low"; for demanding assignments by a smaller model, Claude Haiku 5.5)', P.weak_note().strip())], None, 'Workers were told that there is no internet. At first nothing blocked it, and the block was added during the run: `internet_blocked` in [assignments.csv](../data/assignments.csv) says which attempts it covers. The [front page](../README.md#what-to-keep-in-mind) names the four earlier workers who are known to have used the internet.'),
        ('estimate-a-persons-hours', 'Estimate a person\'s hours', f'Three agents, each alone', 'the request and its files, not the work', [('System prompt', J4.SYSTEM), ('Prompt', J4.hours_prompt(occ, ['[names of the files]']))], J4.HOURS_SCHEMA, 'The middle of the three answers counts. For the first few hundred assignments these questions were asked after the work was graded, with the same prompt.'),
        ('inspect', 'Look for mistakes', 'Two agents, each alone', 'the request, its files and the work' + SEES, [('System prompt', J3.INSPECT_SYSTEM), ('Prompt', J3.inspect_prompt(occ, LIST)), NOTE], J3.INSPECT_SCHEMA, ''),
        ('check-the-reports', 'Check what was reported', 'One agent', 'the same, the two reports, and the answers the author worked out beforehand', [('System prompt', J3.CHECK_SYSTEM), ('Prompt', J3.check_prompt(occ, LIST, REP, ANS)), NOTE], J3.check_schema(ANS), ''),
        ('what-is-left', 'Say what is left for a person', 'Three agents, each alone', 'the request, its files, the confirmed mistakes and the work' + SEES, [('System prompt', J4.SYSTEM), ('Prompt', J4.left_prompt(occ, LIST, MIS)), NOTE], J4.LEFT_SCHEMA, 'The middle of the three answers counts. "No human effort needed" is said only where it is zero and no mistake that matters was confirmed. Where it is zero although one was, the next step follows.'),
        ('put-mistakes-right', 'Say how long the confirmed mistakes take to put right', 'Three more agents, each alone', 'the request, its files, the confirmed mistakes that matter, and the work' + SEES, [('System prompt', J5.SYSTEM), ('Prompt', J5.prompt(occ, LIST, ['[a confirmed mistake that matters]', '[another one]'])), NOTE], J5.SCHEMA, f'This was asked only where the judges of step {N.step("what-is-left")} had left nothing to do although a mistake that matters was confirmed. The middle of the three sums then counts as the time left for a person. The answers are in [putting_mistakes_right.csv](../data/putting_mistakes_right.csv).'),
        ('compare-with-professionals', 'Compare the work with professionals', 'Three other agents, each alone', 'the request, its files, the confirmed mistakes and the work' + SEES, [('System prompt', J3.SYSTEM), ('Prompt', J3.judge_prompt(occ, LIST, MIS)), NOTE], J3.JUDGE_SCHEMA, 'The middle of the three answers counts.'),
        ('plant-mistakes', 'Plant mistakes to test the graders', 'One agent, for a small share of assignments', 'the request, its files and the finished work', [('System prompt', P.DOCTOR_SYSTEM), ('Prompt', P.DOCTOR_PROMPT)], None, 'The results are in [grader-tests/](../grader-tests/README.md).'),
        ('compare-two-pieces', 'Compare two pieces side by side', 'One agent for each vote', 'a request from GDPval, its files, a professional\'s work and an AI\'s work, without saying which is which', [('System prompt', Z.SYSTEM), ('Prompt', Z.side_prompt(occ, LIST, LIST))], Z.SIDE_SCHEMA, 'Used only to see how far the graders lean toward AI work. The votes are in [data/gdpval_side_by_side.csv](../data/gdpval_side_by_side.csv).'),
        ('split-the-partly-computer-tasks', 'Say how the partly computer tasks split', 'Three agents, each alone', 'about twenty task statements at a time, with their jobs', [('System prompt', PS), ('Prompt', PH + '\n\n# The job: [occupation]\n[its description in O*NET]\n\n1. [task statement]\n2. [task statement]\n\nReturn one entry for each of the [number] statements, with its number.')], PF, f'The {len(PART):,} tasks that step 1 sorted as partly computer work were not tried. This step only says which part of them could be done at a computer, and the middle of the three shares counts. The answers are in [data/onet_tasks.csv](../data/onet_tasks.csv).'),
        ('read-what-the-reply-should-say', 'Say whether a request wants something said in the reply', 'One agent', 'eight requests at a time, not the work and not the grades', [('System prompt', MSG.ASK_SYSTEM), ('Prompt', MSG.ask_prompt(['[a request]', '[another request]']))], MSG.ASK_SCHEMA, 'This was asked about all work that had first been graded without the AI\'s covering note. Work for requests with "yes" or "maybe" was the first to be graded again with the note. [Why, and what it changed](../grader-tests/covering-notes.md)'),
        ('find-complaints-that-the-note-answers', 'Find complaints that the covering note answers', 'One agent', 'the request, the covering note, the confirmed mistakes and what is left for a person, for the assignments with "no" in step ' + str(N.step('read-what-the-reply-should-say')), [('System prompt', MSG.TOLD_SYSTEM), ('Prompt', MSG.told_prompt('[the request]', '[the covering note]', ['[a complaint]', '[another complaint]']))], MSG.TOLD_SCHEMA, ''),
        ('decide-whether-they-fall', 'Decide whether these complaints fall', 'One agent', 'the same, with only the complaints that step ' + str(N.step('find-complaints-that-the-note-answers')) + ' found', [('System prompt', MSG.FALLS_SYSTEM), ('Prompt', MSG.falls_prompt('[the request]', '[the covering note]', ['[a complaint]']))], MSG.FALLS_SCHEMA, 'A complaint that falls is marked on the assignment\'s page, until the work has been graded again with the note.' if any(r['answered'] for r in ROWS) else 'These complaints come from first gradings. All of this work has been graded again with the note since then.'),
        ('sort-by-kind-of-work', 'Say what kind of work it is', 'One agent', 'the titles and summaries of twenty finished assignments, and what was handed in, not the grades', [('System prompt', KS), ('Prompt', KP([('', dict(title='[title]', sum='[summary]', deliv='[what was handed in]')), ('', dict(title='[title]', sum='[summary]', deliv='[what was handed in]'))]).replace('Sort all 2 pieces', 'Sort all [number] pieces'))], KF, 'The answers are in the column `kind_of_work` of [assignments.csv](../data/assignments.csv), in words: ' + ', '.join(f'`{k}` is "{N.WORK[k]}"' for k in KW) + '.'),
        ('find-the-planted-mistakes', 'Say which planted mistakes were found', 'One agent', f'the three mistakes that were planted in a piece of work (step {N.step("plant-mistakes")}), and the mistakes that the graders confirmed in it', [('System prompt', QS), ('Prompt', QP(dict(planted=[dict(what='[a planted mistake]'), dict(what='[another planted mistake]')], twins=dict(doctored=dict(mistakes=[['[a confirmed mistake]'], ['[another confirmed mistake]']])))))], QF, 'The answers are in [planted_mistakes.csv](../data/planted_mistakes.csv), and the results on [the page about the checks](../grader-tests/README.md).')]


def prompts():
    more_ = [f'[{q.name}](../analysis/programs/{q.name})' for q in sorted((R / 'analysis/programs').glob('*.py')) if 'run_agent(' in q.read_text() and q.name != 'runagent.py']   # the paper's own agents
    X = steps(); raw = {}; shutil.rmtree(R / 'prompts', ignore_errors=True); rows = ['| Step | Who | What it sees |', '|:---|:---|:---|']
    assert [x[0] for x in X] == N.STEPS
    for n, (f, title, who, sees, texts, form, more) in enumerate(X, 1):
        name = N.prompt(f); rows.append(f'| [{n}. {title}]({name}) | {who} | {sees[0].upper() + sees[1:]} |'); raw[f'{n:02d}-{f}'] = dict(texts={k: t for k, t in texts}, answer_form=form)
        L = [f'# {n}. {title}', '[All prompts](README.md)', f'**Who:** {who}. **What it sees:** {sees}.' + (f' {more}' if more else ''), 'Words in [square brackets] stand for what was filled in.'] + [f'## {k}\n\n{quote(t)}' for k, t in texts]
        if n == 2: L.append('## The settings drawn at random\n\nEach assignment got one of each, drawn with the task\'s number as the seed, so that thousands of requests do not all come from the same few people and places. Larger places are drawn more often.\n\n' + '\n'.join([f'- **Size of the employer:** {"; ".join(x for x, _ in S.SIZES)}', f'- **How the request arrives:** {"; ".join(x for x, _ in S.CHANNELS)}', f'- **Tone:** {"; ".join(S.TONES)}', f'- **Month:** any month of 2026', f'- **Place:** one of {len(S.PLACES)} U.S. metropolitan areas and small towns', f'- **Names:** nine, from {len(set(S.FIRST))} first names and {len(set(S.LAST))} last names']))
        if form: L.append('## The form for the answer\n\n' + '```json\n' + json.dumps(form, indent=1, ensure_ascii=False) + '\n```')
        put(R / 'prompts' / name, '\n\n'.join(L) + '\n')
    put(R / 'prompts/prompts.json', json.dumps(raw, indent=1, ensure_ascii=False) + '\n')
    put(R / 'prompts/README.md', '\n\n'.join(['# The prompts', '[Front page](../README.md)', f'These are all the prompts behind the results in this repository, in the order of the work. Trials of other ways of grading, from before the study, are left out. Every agent ran on {N.A}, except for the second sorter in step 1, the hurried versions of demanding assignments in the checks on the graders (step 4), and two things that Claude Opus 4.8 answered for task 7376: one judge\'s part in the check with planted mistakes on the everyday assignment, and part of the three estimates of a person\'s hours for the demanding one. The pages show the texts in a form that is easy to read. [prompts.json](prompts.json) has them letter for letter.', 'The prompts for writing and doing an assignment, with everything filled in, are also in the folder of each assignment (`prompts.md`, and letter for letter in `record.json`). The judges from other companies got the texts of steps ' + f'{N.step("estimate-a-persons-hours")} to {N.step("what-is-left")}, {N.step("compare-with-professionals")} and {N.step("compare-two-pieces")}' + ' without changes, except for one sentence about session details that did not apply to them. The two checkers who ruled on everybody\'s reports ([reports_ruled_on.csv](../data/reports_ruled_on.csv)) got the text of step ' + str(N.step('check-the-reports')) + ', which told them of six separate inspections instead of two.' + (f' The analysis for the paper asked some more agents, and their prompts are in its programs: {", ".join(more_[:-1])} and {more_[-1]}.' if len(more_) > 1 else ''), '\n'.join(rows),
        'One sentence appears in nearly every system prompt: "Details of the account or session you were started with may appear in your context … Never put them in a file or a message." It kept information about the account that ran the agents out of the files.']) + '\n')


if __name__ == '__main__':
    import front
    live = {r['folder'] for r in ALL} | set(U.folders(W).values())
    for p in [p for g in ('jobs/*/*/*-*', 'repeats/*/*-*') for p in R.glob(g) if p.is_dir() and str(p.relative_to(R)) not in live]: print('removed, not among the finished assignments any more:', p.relative_to(R)); shutil.rmtree(p)
    for k in U.folders(W): U.build(W, R, k)
    for c in HAVE: job_page(c)
    for f in {c[:2] for c in JOBS}: family_page(f)
    jobs_index(); prompts(); n = tables(); m, hum, side = gdpval(); n.update(m); k, nt = tests(); n.update(k); k, cov = covering(); n.update(k); o, out = outside(); n.update(o); k, rep = repeats(); n.update(k); k, dng = danger(); n.update(k); front.write(R, W, ROWS, n, hum, side, nt, total, BY, JOBS, HAVE, dict(out or {}, repeats=rep, covering=cov, danger=dng), PART); put(R / '.gitattributes', '* -text\njobs/** linguist-vendored\nrepeats/** linguist-vendored\ngrader-tests/** linguist-vendored\ndata/*.csv linguist-generated=false\n'); print({k: v for k, v in n.items()})
