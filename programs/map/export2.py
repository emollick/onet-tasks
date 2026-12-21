"""The results as plain tables. usage: export2.py <records root> <site dir> <kinds.json> <out dir> [folder for the site's copies]
tasks.csv: every O*NET task with its everyday and demanding results. mistakes.csv: every confirmed mistake. jobs.csv: every job. votes.csv: every judge's vote. README.md explains the columns."""
import csv, json, os, sys, pathlib, statistics as st, time
W = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(W)); import times; from model_name import MODEL; REC, SITE, KINDS, OUT = map(pathlib.Path, sys.argv[1:5]); OUT.mkdir(parents=True, exist_ok=True)
M = json.load(open(SITE / 'data/map.json')); D = json.load(open(W / 'onet.json')); T = {t['id']: t for t in D['tasks']}; KIND = json.loads(KINDS.read_text()) if KINDS.exists() else {}; PF = KINDS.parent / 'partly.json'; PART = json.loads(PF.read_text()) if PF.exists() else {}
WORK = dict(record='records and forms', calc='calculation and analysis', plan='plans and schedules', judge='reviews and decisions', write='writing', draw='drawing and design', code='software and data'); NAME = dict(e='everyday', h='demanding')
R = {k: {int(p.parent.name): r for p in (REC / k).glob('*/rec.json') if times.of(r := json.loads(p.read_text()))} for k in 'eh'}; TM = {k: {i: times.of(r) for i, r in R[k].items()} for k in 'eh'}; job = {i: M['jobs'][M['j'][k]] for k, i in enumerate(M['id'])}
for q, v in json.loads((pathlib.Path(__file__).resolve().parent / 'titles.json').read_text()).items():  # titles in the usual spelling (build2.py)
    if int(q[1:]) in R[q[0]]: R[q[0]][int(q[1:])]['title'] = v
m = lambda r: sum(x[1] for x in r['mistakes']); b = lambda r: sorted(v['better'] for v in r['votes'])[1]; g = lambda r: sorted(v['grade'] for v in r['votes'])[1]
OPEN = []
def table(name, head):
    OPEN.append(f := open(OUT / name, 'w', newline='', encoding='utf-8-sig')); w = csv.writer(f); w.writerow(head.split()); return w
C = 'assignment no_human_effort_needed hours_for_a_person_from_scratch minutes_left_for_a_person minutes_left_by_the_judges_answer time_saved_percent judges_of_3_who_say_nothing_is_left minutes_to_read_the_work mistakes_that_matter harmless_slips professionals_better_of_100 grade_1_to_5 kind_of_work ai_minutes graders_had_the_reply verdict'.split()
w = table('tasks.csv', ' '.join(['onet_task_id onet_soc_code job job_family onet_task computer_work computer_part_percent_of_time computer_part other_part'] + [f'{NAME[l]}_{c}' for l in 'eh' for c in C]))
for k, i in enumerate(M['id']):
    j = M['jobs'][M['j'][k]]; cells = []
    for l in 'eh': r = R[l].get(i); t = TM[l].get(i); cells += [r['title'], 'no' if t['left'] else 'yes', t['h'], t['left'], t['said'], round(100 * (1 - t['share']), 1), t['none'], t['reading'], m(r), len(r['mistakes']) - m(r), b(r), g(r), WORK.get(KIND.get(f'{l}{i}'), ''), round(r['secs'] / 60, 1), 'yes' if r.get('msg') else 'no', r['verdict']] if r else [''] * len(C)
    w.writerow([i, j['c'], j['t'], M['fam'][j['f']]['s'], T[i]['text'], ['yes', 'partly', 'no'][M['k'][k]]] + ([round(x['percent']), x['computer'], x['other']] if M['k'][k] == 1 and (x := PART.get(str(i))) else [''] * 3) + cells)
w = table('mistakes.csv', 'onet_task_id job level assignment mistake matters kind'); n = 0
for l in 'eh':
    for i, r in sorted(R[l].items()):
        for x in r['mistakes']: n += 1; w.writerow([i, job[i]['t'], NAME[l], r['title'], x[0], 'yes' if x[1] else 'no', x[2]])
w = table('votes.csv', 'onet_task_id level judge professionals_better_of_100 grade_1_to_5 accuracy coverage judgment clarity finish strength weakness why'); S = {1: 'better', 0: 'about the same', -1: 'worse'}
for l in 'eh':
    for i, r in sorted(R[l].items()):
        for q, v in enumerate(r['votes']): w.writerow([i, NAME[l], q + 1, v['better'], v['grade'], *[S[a] for a in v['asp']], v['strength'], v['weakness'], v['why']])
left = table('left.csv', 'onet_task_id job level assignment question judge middle_judge minutes_left what_is_left minutes why')
for l in 'eh':
    for i, r in sorted(R[l].items()):
        for q, (mi, x) in enumerate(TM[l][i]['votes']):
            for k, (what, mm) in enumerate(x['todo'] or [['nothing' if x['left'] == 'nothing' else 'start again', round(mi, 1)]]): left.writerow([i, job[i]['t'], NAME[l], r['title'], 'what is left', q + 1, 'yes' if q == 1 else 'no', round(mi, 1), what, mm, '' if k else x['why']])
        for q, (mi, v) in enumerate(TM[l][i].get('fix') or []):  # nothing was left by the middle judge, but mistakes that matter were confirmed (judge5.py)
            for what, mm in v: left.writerow([i, job[i]['t'], NAME[l], r['title'], 'the confirmed mistakes', q + 1, 'yes' if q == 1 else 'no', round(mi, 1), what, mm, ''])
w = table('jobs.csv', 'onet_soc_code job job_family tasks computer_tasks partly_computer_tasks everyday_tasks_tried everyday_minutes_left_per_task everyday_time_saved_percent everyday_tasks_with_no_human_effort_needed everyday_mistakes_per_task everyday_professionals_better_of_100 demanding_tasks_tried demanding_minutes_left_per_task demanding_time_saved_percent demanding_tasks_with_no_human_effort_needed demanding_mistakes_per_task demanding_professionals_better_of_100 usual_preparation_1_to_5 median_pay people_employed'); by = {}
for k, i in enumerate(M['id']): by.setdefault(M['j'][k], []).append((i, M['k'][k]))
for q, j in enumerate(M['jobs']):
    L = by.get(q, []); c = []
    for l in 'eh': f = [R[l][i] for i, _ in L if i in R[l]]; t = [TM[l][i] for i, _ in L if i in R[l]]; c += [len(f), round(st.mean(x['left'] for x in t), 1), round(100 * (1 - sum(x['left'] for x in t) / 60 / sum(x['h'] for x in t)), 1), sum(not x['left'] for x in t), round(st.mean(map(m, f)), 2), round(st.mean(map(b, f)), 1)] if f else [0] + [''] * 5
    w.writerow([j['c'], j['t'], M['fam'][j['f']]['s'], len(L), sum(k == 0 for _, k in L), sum(k == 1 for _, k in L), *c, j['z'] or '', j['w'] or '', j['e'] or ''])
had = {l: sum(bool(r.get('msg')) for r in R[l].values()) for l in 'eh'}
EM_ = pathlib.Path(os.environ.get('EVERYDAY_MSG') or '/mnt/shared/outside/everyday_msg') / 'all_tasks.csv'; final_ = had['e'] > .98 * len(R['e'])
OTH = ('For the everyday tasks without a confirmed mistake that matters, and for 99 drawn at random, they also had the message that came back with the files. For the other everyday tasks their answers from a first round stand, when they had only the files.' if EM_.exists() else 'For everyday work they did not see the message that came back with the files, and our judges did. Where our testers confirmed a mistake that matters with the message at hand, some human effort counts as needed whoever judges.') if final_ else 'For everyday work they did not see the message that came back with the files. Where the request wants something said in it, or leaves that open (`request_wants_something_said_in_the_reply`), our judges’ first answer stands beside theirs, given without the message too, so it can differ from tasks.csv.'
HF = pathlib.Path('/mnt/shared/outside/demanding/first_round.csv'); HR = list(csv.DictReader(open(HF, encoding='utf-8'))) if HF.exists() else []; asked_ = [r for r in HR if r['outside_1_judge']]; free_ = [r for r in HR if r['our_mistakes_that_matter'] == '0']
HARD = f' For demanding work they had the message. Of the first {len(HR)} demanding tasks they were asked about the {len(free_)} where no mistake that matters had been confirmed, and about {len(asked_) - len(free_)} of the others, drawn at random. Where such a mistake was confirmed, some human effort is needed whoever judges.' if HR else ''
other = f'- **other_judges.csv**: what AI judges from other companies said about the same work, one row for each step they would still do. Two were drawn at random for each task{" (`chosen`: at random)" if final_ and EM_.exists() else f" (`chosen`: at random), and a stronger one looked at some of the {'everyday ' if HR else ''}tasks (as a check)"}. They had the same files, the same question and the same list of mistakes as our judges. Each judge also estimated the hours for a person, from the request alone. {OTH}{HARD} The last column says for each task whether they had the message.\n' if pathlib.Path('/mnt/shared/outside/two_judges.csv').exists() else ''
NO = json.loads((W / 'noresult.json').read_text()) if (W / 'noresult.json').exists() else {}
import state; ON_ = getattr(state, 'TEAM_ON', '')
if ON_: other += f'- **team.csv**: what a team of AIs made of the same {" and ".join(NAME[k] for k in "eh" if k in ON_)} assignments, one row for each. Two more agents reviewed the first try without knowing its grades, and another agent revised the work with their comments at hand. `rounds_that_changed_the_work` is 0 where neither reviewer had anything that must be put right, and then the first try counts. The columns come in pairs, for the first try and for the last version. `first_mistakes_...` says what became of the mistakes that matter in the first try, `last_mistakes_...` where those of the last version come from, both by an agent that laid the two versions side by side. Mistakes that it did not mention are in neither.\n'
none = 'Tried, but without a result:\n\n' + '\n'.join(f"- {NAME[l]} {i}: {x['page']}" for l in 'eh' for i, x in NO.get(l, {}).items()) + '\n\n' if any(NO.values()) else ''
HADE = 'It is yes for every task.' if all(had[l] == len(R[l]) for l in 'eh') else f'It is yes for all but {sum(len(R[l]) - had[l] for l in "eh")} tasks.' if min(had[l] / len(R[l]) for l in 'eh') > .98 else f'For everyday work it is yes where the request wants something said in the reply, or leaves that open. Of the {len(R["h"]):,} demanding results it is yes for {had["h"]:,}. Where it is no, the task will be graded again with the message.'
(OUT / 'README.md').write_text(f"""# Results of the O*NET agent run

{len(R['e']):,} of the 5,327 O*NET tasks that need only a computer have an everyday result and {len(R['h']):,} a demanding one. Written {time.strftime('%Y-%m-%d')}.

- **tasks.csv**: all {len(M['id']):,} O*NET tasks. `computer_work` says if the task can be done at a computer from start to finish (two AI models sorted them, a third reading settled differences). For tasks that are partly computer work, the next three columns say how much of the time the computer part takes (the middle of three AI estimates), what that part is and what the other part is. This part was not tried. The `everyday_` columns hold the result for an ordinary request, the `demanding_` columns the result for the most demanding version of the task, with complications hidden in the files. They are empty where the task was not tried or has no result (see below).
- **left.csv**: what each of three judges said a person would still have to do before the work could be used, step by step with minutes (`question`: what is left). The judges are sorted from least to most work left. The middle one counts. `why` is the judge's reason, given once, in the first of their lines. Where the middle judge left nothing to do although a mistake that matters was confirmed, three more judges said how long it takes to put it right (`question`: the confirmed mistakes), and the middle one of these counts instead.
- **mistakes.csv**: the {n:,} mistakes the graders confirmed. `matters` is yes if someone who relies on the work would be misled, held up or harmed by it.
- **votes.csv**: what each of the three judges said about each piece.
- **jobs.csv**: one row for each job.
{other}
{none}`hours_for_a_person_from_scratch` is the middle of three AI estimates made from the request alone. `no_human_effort_needed` is yes where two things hold: the middle one of three AI judges left nothing for a person to do, and no mistake that matters was confirmed. `minutes_left_for_a_person` is the middle judge's answer, or, where that is nothing but a mistake that matters was confirmed, the minutes to put it right. So 0 means no human effort needed. `minutes_left_by_the_judges_answer` is the middle judge's answer alone. `time_saved_percent` compares the hours with the minutes left for a person. Reading the work (`minutes_to_read_the_work`) is not counted. `professionals_better_of_100` is how many of 100 experienced professionals would hand in something better, the middle answer of three judges. `grade_1_to_5` runs from 1 (wrong or unsafe) to 5 (better than most professionals). {'' if state.PROS else 'Both rest on professionals that the judges only imagined, and the map does not show them. '}`graders_had_the_reply` is yes where the graders also had the message that came back with the files, and no where they saw only the files. {HADE} Every agent, graders included, runs on {MODEL}, and no person has checked the results. The assignments are invented.

This folder includes information from the O*NET 31.0 Database by the U.S. Department of Labor, Employment and Training Administration (USDOL/ETA), used under the CC BY 4.0 license (https://creativecommons.org/licenses/by/4.0/). O*NET is a trademark of USDOL/ETA. The tasks were sorted by computer use and results were added. USDOL/ETA has not approved, endorsed, or tested these modifications. Pay and employment come from O*NET OnLine, which takes them from the Bureau of Labor Statistics.
""")
for f in OPEN: f.close()  # the copies below need whole files
if len(sys.argv) > 5:
    import io; TO = pathlib.Path(sys.argv[5]); parts = {}
    HIDE = () if state.PROS else ('professionals_better_of_100', 'grade_1_to_5')  # the full tables keep these columns
    for f in ('tasks.csv', 'left.csv', 'mistakes.csv', 'jobs.csv'):  # a table over 9.5 MB goes to the site in parts (left.csv, left.2.csv ...), which the page puts together again (app.js): some hosts want no file over 10 MB
        raw = (OUT / f).read_bytes()
        if HIDE and f in ('tasks.csv', 'jobs.csv'):
            rows_ = list(csv.reader(io.StringIO(raw.decode('utf-8-sig'), newline=''))); keep = [k for k, c in enumerate(rows_[0]) if not c.endswith(HIDE)]; assert len(rows_[0]) - len(keep) == (4 if f == 'tasks.csv' else 2), f
            b_ = io.StringIO(newline=''); csv.writer(b_).writerows([r[k] for k in keep] for r in rows_); raw = b'\xef\xbb\xbf' + b_.getvalue().encode()
        P_ = [raw]
        if len(raw) > 9.5e6:
            P_ = []; b_ = io.StringIO(newline=''); cw = csv.writer(b_)
            for row_ in csv.reader(io.StringIO(raw.decode('utf-8-sig'), newline='')):
                cw.writerow(row_)
                if b_.tell() > 8.5e6: P_.append(b_.getvalue().encode()); b_ = io.StringIO(newline=''); cw = csv.writer(b_)
            if b_.tell(): P_.append(b_.getvalue().encode())
            P_[0] = b'\xef\xbb\xbf' + P_[0]; assert b''.join(P_) == raw, f
            parts[f[:-4]] = len(P_)
        for k in range(1, 30):
            o = TO / (f if k == 1 else f'{f[:-4]}.{k}.csv')
            if k > len(P_): o.unlink(missing_ok=True)
            elif not o.exists() or o.read_bytes() != P_[k - 1]: o.write_bytes(P_[k - 1])
    if (rj := TO / 'results.json').exists():
        z = json.loads(rj.read_text()); z.pop('parts', None); z.update({'parts': parts} if parts else {}); rj.write_text(json.dumps(z, ensure_ascii=False, separators=(',', ':')))
print({k: len(v) for k, v in R.items()}, n, 'mistakes written to', OUT)
