"""The front page and the page that explains the tables."""
import csv, json, os, pathlib, re, statistics as st, subprocess
import names as N, unfinished as U
from build import D, T, F, FAM, RULED, put, url, cell, hours, mins, short, plural, SCALE, ASPECTS
EXAMPLES = []   # (level, O*NET task id, what to look at); filled from examples.json


def pc(a, b): return f'{100 * a / b:.0f}%'
def some(a, b): return f'all {b:,}' if a == b else f'{a:,} of the {b:,}'
def near(x): return f'{5 * round(x / 5)}%'   # for "between about 30% and 60%"
def ci(x): return f'{x[0]:.0f} to {x[1]:.0f}%'


def weight(R):
    """number of files (to the nearest thousand), size of a full download and space that a full copy takes, in GB. LOAD_GB in the environment gives the size of the download while a new history is being made and .git does not hold everything yet"""
    n = b = 0
    for d, sub, F_ in os.walk(R):
        if '.git' in sub: sub.remove('.git')
        for f in F_: n += 1; b += os.stat(os.path.join(d, f)).st_blocks * 512
    g = dict(x.split(': ') for x in subprocess.run(['git', '-C', str(R), 'count-objects', '-v'], capture_output=True, text=True).stdout.strip().split('\n') if ': ' in x); git = (int(g.get('size', 0)) + int(g.get('size-pack', 0))) * 1024
    git = float(os.environ.get('LOAD_GB') or 0) * 1e9 or git; return round(n, -3), git / 1e9, (git + b) / 1e9


def write(R, W, ROWS, n, hum, side, nt, total, BY, JOBS, HAVE, out=None, PART=None):
    E, H = [r for r in ROWS if r['l'] == 'e'], [r for r in ROWS if r['l'] == 'h']; e, h = total(E), total(H); p = hum.get('human'); ai = hum.get('real'); nc = sum(f['cls'] == 'computer' for f in F.values()); stat = len(F)
    ex = json.loads((W / 'examples.json').read_text()) if (W / 'examples.json').exists() else []; L = []
    for l, i, what in ex:
        r = BY.get(i, {}).get(l)
        if r: x = r['result']; L.append(f'| [{cell(r["title"])}]({url(r["folder"])}/): {what} | {D["occ"][r["occ"]]["title"]} | {hours(x["hours_from_scratch"])} | {short(x)} |')
    def col(t): return [f'{t["n"]:,}', f'{t["none"]:,} ({pc(t["none"], t["n"])})', f'{t["alone"]:,} ({pc(t["alone"], t["n"])})', f'{t["hours"]:,.0f} hours', f'{t["left"]:,.0f} hours', f'{t["saved"]:.1f}%', f'{t["mistakes"]:.1f}']
    names = ['Assignments', 'No human effort needed', 'The same by the judges\' answers alone, whatever mistakes were confirmed ([more](data/README.md#good-to-know))', 'All of them done by a person from scratch', 'Left for a person after the AI', 'Share of a person\'s time saved', 'Mistakes that matter, per assignment']
    rows = list(zip(names, col(e), col(h) if h else [''] * 7)); two = (out or {}).get('two'); strict = (out or {}).get('strict'); nj = (out or {}).get('neutral'); span = ''
    dem = f'The demanding assignments have been judged only by the graders of this study so far. They say {pc(h["none"], h["n"])}.' if h else ''
    sec, ck = R / 'second-opinion-demanding/ranges.json', R / 'second-opinion-demanding/checked.md'
    if h and sec.exists() and ck.exists():   # a sample of the demanding work was judged from outside too (another thread prepares the folder; opinion.py copies it)
        f1 = json.loads(sec.read_text())['first_round']; nn = json.loads(sec.read_text())['demanding']['ruled']['neutral']['rule']
        v = re.findall(r'^\d+\. \*\*([^*]+)\*\*', ck.read_text(), re.M); wrong = sum(x.startswith('Wrong') for x in v); matter = sum('matters' in x for x in v)
        dem = (f'On the demanding assignments the answer is low whoever grades. The graders of this study say {pc(h["none"], h["n"])} of all {h["n"]:,}. '
               f'On the first {f1["tasks"]:,} of them, one for nearly every job, they say {f1["ours"]["mean"]:.0f}% and two judges from other companies {f1["outside"]["mean"]:.0f}%. '
               f'By the neutral judge\'s list of mistakes it is {nn["yes"]} of {nn["n"]}, so {nn["exact"][1]:.0f}% at most. That zero is a strict floor: of {len(v)} of that judge\'s mistakes that were read against the files, {matter} matter, {len(v) - wrong - matter} are small or open to argument and {wrong} are wrong. '
               f'[The second opinion on demanding work](second-opinion-demanding/README.md) has all of it.')
    sece = R / 'second-opinion-everyday/ranges.json'
    if sece.exists():   # the everyday work was judged from outside on the same gradings as ours, the covering note in hand (that thread prepares the folder; opinion.py copies it)
        qe = json.loads(sece.read_text()); f1e, rl = qe['first_round'], qe['with_message']['ruled']; nne, use = rl['neutral']['rule'], rl['ours']['rule']; mine = 100 * e['none'] / e['n']
        span = f"""**Between about {near(nne["mean"])} and {near(mine)} of the everyday assignments needed no more human effort, depending on how strict the grader is.**

- **{mine:.0f}%** is the answer of the graders of this study, for all {e["n"]:,}. They are AI agents, and they run on the model that did the work.
- **{f1e["outside"]["mean"]:.0f}%** is the answer of judges from other companies, two of three drawn for each assignment, on the {f1e["tasks"]:,} they judged, one for nearly every job (95% interval: {ci(f1e["outside"]["interval"])}). For the same {f1e["tasks"]:,} the graders of this study say {f1e["ours"]["mean"]:.0f}%. Both sides had the files, the list of confirmed mistakes and the AI's covering note.
- **{nne["mean"]:.0f}%** is the answer by the list of mistakes of a neutral judge from another company, the strictest of all: {nne["yes"]} of {nne["n"]} assignments (95% interval: {ci(nne["interval"])}). For the same {nne["n"]}, the graders of this study say {use["mean"]:.0f}%.

[The second opinion on everyday work](second-opinion-everyday/README.md) has all of it.

""" + dem + ' The table has the answers of the graders of this study.\n\n'
    elif strict and nj:
        mine = 100 * e['none'] / e['n']
        span = f'''**Between about {near(nj["neutral"])} and {near(mine)} of the everyday assignments needed no more human effort, depending on how strict the grader is.**

- **{mine:.0f}%** is the answer of the graders of this study, for all {e["n"]:,}. They are AI agents, and they run on the model that did the work.
- **{strict["all"]:.0f}%** is the estimate if judges from other companies are right. They had the same list of mistakes but more often wanted small flaws put right. They judged {strict["tasks"]:,} of the assignments (95% interval: {ci(strict["interval"])}).
- **{nj["neutral"]:.0f}%** is the answer by the list of mistakes of a neutral judge from another company, the strictest of all. It ruled on only {nj["tasks"]} of the assignments (95% interval: {ci(nj["interval"])}). For the same {nj["tasks"]}, the graders of this study say {nj["us"]:.0f}%.

''' + dem + ' The table has the answers of the graders of this study.\n\n'
    nm = json.loads(sece.read_text())['with_message']['ruled']['neutral']['mistakes'] if sece.exists() else (out or {}).get('ref') and dict(n=out['ref']['tasks'], mean=out['ref']['with_list']['mistakes']['neutral'])
    if nm: k = next(k for k, a in enumerate(rows) if a[0].startswith('Mistakes that matter')); rows.insert(k + 1, (f'The same, by a neutral judge who knew everybody\'s reports (on {nm["n"]} of them)', f'{nm["mean"]:.1f}', ''))
    res = '| | Everyday | Demanding |\n|:---|---:|---:|\n' + '\n'.join(f'| {a} | {b} | {c} |' for a, b, c in rows)
    y = []
    if p: y.append(f'- **The same graders on people\'s work.** On {p["n"]} requests from [GDPval](https://huggingface.co/datasets/openai/gdpval), for which OpenAI published the work of experienced professionals, the graders found {p["mistakes"]:.1f} mistakes that matter in the average professional\'s piece. Only {pc(p["none"], p["n"])} of the pieces needed no more human effort by the same rule.')
    q = (out or {}).get('left', {}).get('everyday assignments'); s = {k: v['wins_or_ties'] for k, v in (out or {}).get('side', {}).items()}
    if two:
        c = two.get('scratch') or {}; sj = two.get('scratch_judges') or {}; who = [N.JUDGE.get(k, k) for k in ('terra', 'ember', 'deepseek')]; w = strict
        y.append(f'- **Other companies\' judges on the same work.** For {w["tasks"]:,} everyday assignments from {w["jobs"]:,} jobs, two judges were drawn at random from {who[0]} (OpenAI), {who[1]} (Meta) and {who[2]} (DeepSeek). They had the files and the list of confirmed mistakes, and were not told who had done the work. This was the round of 11 December, from the files alone: neither side had the AI\'s covering note then, so the two figures that follow are of that round. They put the time saved at {w["saved_pair"]:.1f}%, close to the {w["saved_us"]:.1f}% of the graders here. But {w["pair"]:.0f}% of these assignments needed no more human effort by their answers, and {w["us"]:.0f}% by the graders here as they judged then. The two sides differ over small flaws. Where only harmless slips had been confirmed, the graders here said that nothing is left for {w["clean"]["slips"][0]:.0f}% of the assignments, and the others for {w["clean"]["slips"][1]:.0f}%. Stronger models looked at {w["checked"]} of the assignments as well and came to {w["strong"]:.0f}%, where the two drawn judges had {w["pair_strong"]:.0f}%. With that difference added, the outside judges stand at {w["level"]:.0f}% for these {w["tasks"]:,}, about one from each job, and at about {w["all"]:.0f}% for all {w["all_tasks"]:,}, where jobs with many assignments count for more and the two sides are further apart. Their answers are on the pages of the assignments and in [outside_judges.csv](data/outside_judges.csv).')
        ref = out.get('ref')
        if ref and c and sj:
            o, m = ref['reports'], ref['with_list']['mistakes']; a, b = o['outside judges, said to matter'], o['ours, said to matter']
            x = two.get('overlap', {}).get('shares', {}).get('outside judges -> ours'); new = f'{x["not found there"]:.0f}%' if x else 'Most'
            y.append(f'- **Other companies\' judges looking for mistakes themselves.** In that same round, on {c["mistakes"]["tasks"]} of these assignments, two of them also inspected the work. {new} of the mistakes that they called important were not on the list of the graders here. The checker here confirmed {a["ours"]:.0f}% of them, and a neutral judge from a third company {a["referee"]:.0f}% (and {b["referee"]:.0f}% of those found here). With everybody\'s reports in hand, the neutral judge counted {m["neutral"]:.1f} mistakes that matter per assignment, not {m["normal"]:.1f}. So the lists of mistakes in this repository are far from complete, and the low end of the range above goes by the neutral judge\'s list.' + (f' By their own lists and their own answers, the two outside judges come to {w["own"]["them"]:.0f}% without any human effort on these {w["own"]["tasks"]} assignments, and the graders here to {w["own"]["us"]:.0f}%.' if w['own'] else '') + f' [reports_ruled_on.csv](data/reports_ruled_on.csv) has every report with both rulings.')
    if side.get('op45') and s: y.append(f'- **The same comparison by people.** Asked to compare the work of an older model, Claude Opus 4.5, with a professional\'s, the graders here call the AI\'s as good or better in {side["op45"]:.0f}% of cases and the outside judges in {min(s.values()):.0f} to {max(s.values()):.0f}%. GDPval\'s human experts did so in 63%. AI judges seem to be kinder to AI work than people are.')
    cov = (out or {}).get('covering') or {}; c = cov.get('check'); told, wait = cov.get('told') or dict(e=0, h=0), cov.get('wait') or dict(e=len(E), h=len(H))
    if c and wait['e'] > len(E) / 2: a, b = c['without'], c['with_']; y.append(f'- **The same graders with the AI\'s covering note.** Most of the everyday work here was graded without the note that came with it. {c["n"]} of these assignments, drawn at random, were graded again with the note. The graders then found {b["mistakes"]:.1f} mistakes that matter per assignment, where the first ones had found {a["mistakes"]:.1f}, and {pc(b["none"], b["n"])} of them needed no more human effort, not {pc(a["none"], a["n"])}. A note can hold mistakes too. By now {"all" if not wait["h"] else "nearly all" if wait["h"] < len(H) / 20 else "most"} demanding work has been graded with it, and the everyday work is being graded again. [More](grader-tests/covering-notes.md)' if wait['h'] < len(H) / 5 else f'- **The same graders with the AI\'s covering note.** Most of the work here was graded without the note that came with it. {c["n"]} everyday assignments, drawn at random, were graded again with the note. The graders then found {b["mistakes"]:.1f} mistakes that matter per assignment, where the first ones had found {a["mistakes"]:.1f}, and {pc(b["none"], b["n"])} of them needed no more human effort, not {pc(a["none"], a["n"])}. A note can hold mistakes too. So all work is being graded again with it. [More](grader-tests/covering-notes.md)')
    ag = (strict or {}).get('own'); alone = f'\n- **A single grade is uncertain.** When two judges from other companies each looked for mistakes themselves, they agreed on whether human effort is needed in only {ag["agree"]:.0f}% of {ag["tasks"]} assignments. Chance alone would give {ag["chance"]:.0f}%. Read the numbers as averages over many assignments, not as facts about one.' if ag else ''
    dg = (out or {}).get('danger'); hurt = (f"- **Some of this work would be dangerous to use.** Two agents read every confirmed mistake and marked those that could hurt somebody. Three others, asked as safety officers, then opened the work. In {dg['e']} of {dg['everyday']:,} everyday and {dg['h']} of {dg['demanding']:,} demanding assignments, at least two of these three would not let the work be used before a mistake is put right, because somebody could well be hurt by it. [The list](data/dangerous_mistakes.csv) has {dg['mistakes']} such mistakes. There are probably more, since the graders do not find every mistake. On GDPval's requests, the same was said of {dg['professionals'][0]} of the {dg['professionals'][1]} pieces by professionals and of {dg['this_ai'][0]} of the {dg['this_ai'][1]} by {N.THE}.\n" if dg else '')
    second_line = ''.join(f'- **[Read the second opinion](second-opinion-{k}/README.md)** on the {k} work, by judges from other companies.\n' for k in ('demanding', 'everyday') if (R / f'second-opinion-{k}/README.md').exists())
    factory_line = ''
    fm = R / 'fixing-mistakes/pieces.csv'
    if fm.exists():   # the side experiment: the AI gets its own mistakes back, and a factory of AI reviewers
        FM = list(csv.DictReader(fm.open())); share = lambda lv, v: 100 * st.mean(float(r['no_human_effort']) for r in FM if r['level'] == lv and r['version'] == v)
        factory_line = f'- **[See what happens when the AI gets its mistakes back](fixing-mistakes/README.md)**, on 200 of these assignments: two rounds of AI reviewers lift the demanding work that needs no human effort from {share("demanding", "O"):.0f}% to {share("demanding", "F2"):.0f}%.'
        if (R / 'fixing-mistakes/more-rounds/pieces.csv').exists():   # and what ten rounds do, on 50 of the 200
            MR = list(csv.DictReader((R / 'fixing-mistakes/more-rounds/pieces.csv').open())); at = lambda lv, rounds: 100 * st.mean(float(r['no_human_effort']) for r in MR if r['level'] == lv and r['round'] in rounds)
            factory_line += f' [Ten rounds](fixing-mistakes/more-rounds/README.md) on 50 of them bring no more: of those 25 demanding assignments, {at("demanding", ("3",)):.0f}% need no human effort after three rounds and {at("demanding", ("8", "9", "10")):.0f}% in the last three.'
        factory_line += '\n'
    ft = R / 'data/factory.csv'
    if ft.exists():   # the same idea on every task: the factory on all tasks (tools/factory.py)
        FT = list(csv.DictReader(ft.open())); AT = {'the first try': 'first_try', 'after one round': 'after_round_1', 'after two rounds': 'after_round_2'}
        def team(lv):
            L = [r for r in FT if r['level'] == lv]; c = 'no_human_effort_needed_'
            a = 100 * sum(r[c + 'first_try'] == 'yes' for r in L) / len(L); b = 100 * sum(r[c + AT[r['the_version_that_counts']]] == 'yes' for r in L) / len(L)
            return f'{len(L):,} {lv} assignments from {a:.0f}% to {b:.0f}%'
        LV = [lv for lv in ('everyday', 'demanding') if any(r['level'] == lv for r in FT)]
        factory_line += (f'- **[See what a team of AI reviewers makes of the work](factory/README.md)**: rounds of reviewers and revisions lift the share that needs no human effort, '
                         + ' and '.join(team(lv) for lv in LV) + '. The first try is what the rest of this repository reports.'
                         + (f' The work the team handed in can be opened for {sum(1 for d in (R / "factory/work").iterdir() if d.is_dir())} of the tasks.' if (R / 'factory/work/README.md').exists() else '')
                         + (' Three smaller stages test the same idea from other sides: the AI going over its own work once more with no reviewers at all, second attempts at the same tasks, and work on real requests from GDPval.'
                            if (R / 'data/factory_small.csv').exists() else '') + '\n')
    rep = (out or {}).get('repeats'); again_line = f'- **[See what changes when a task is done twice](repeats/README.md)**, on {rep["tasks"]} tasks drawn at random.\n' if rep else ''; paper_line = '- **[Follow the analysis](analysis/README.md)** for the paper about this study: the plan, written before any result had been read, the log of everything that came later, the programs and the numbers.\n' if (R / 'analysis/README.md').exists() else ''
    paper_line += '- **[Watch the film](video/README.md)**, four minutes on what was done and what came out of it.\n' if (R / 'video/README.md').exists() else ''
    paper_line += '- **[Repeat the study](programs/README.md)**: every program that chose the tasks, wrote the assignments, did the work, graded it, ran the team of reviewers and built the map, with one page on how to run them in order and what a repeat will not give back.\n' if (R / 'programs/README.md').exists() else ''
    if rep and 'a' in rep and rep['a']['n'] >= 100:
        a, b = rep['a'], rep.get('n'); alone += f'\n- **The same task can turn out differently.** {rep["tasks"]} everyday tasks, drawn at random, were done twice more. When another agent did the same assignment, the answer to whether human effort is needed was the same in {a["agree"]:.0f}% of cases (chance alone would give {a["chance"]:.0f}%)' + (f', and with a new assignment for the same task in {b["agree"]:.0f}%' if b else '') + f'. No human effort was needed in {100 * a["first"]["none"] / a["first"]["n"]:.0f}% the first time, {100 * a["second"]["none"] / a["second"]["n"]:.0f}% the second time' + (f', and {100 * b["second"]["none"] / b["second"]["n"]:.0f}% with new assignments' if b else '') + '. [All of them](repeats/README.md)'
    drift = ('\n- **The graders grew milder at about 22:00 UTC on 12 December.** With the same prompts, the same programs and the same model name, the agents that say what is left for a person began to pass more work from that hour. '
             'Of the demanding assignments with one to three confirmed mistakes that matter, they said that nothing is left for 26% of 2,151 before that hour and for 39% of 387 after it: 13 points more (8 to 18) with the mistakes, the hours and the job family held constant, and none of 5,000 shuffles of the same assignments had a step that large at any hour. '
             'The share that needs no human effort did not move (-0.2 points, -3.1 to 2.7), and neither did the number of confirmed mistakes, because here a confirmed mistake that matters fails a piece whatever the judges say. '
             'But `minutes_left_by_the_judges_alone` and `judges_of_3_who_say_nothing_is_left` should not be compared across that hour: the everyday work was graded without the AI\'s covering note before it and mostly with the note after it.')
    if (R / 'analysis/programs/drift.py').exists(): drift += ' The prompts and programs of 60 of these assignments, 30 from either side, hash the same; [drift.py](analysis/programs/drift.py) found the hour, and the entry of 13 December, 13:19 UTC, in the [log of the analysis](analysis/plan/additions.md) has the account.'
    tw = R / 'data/graded_twice.csv'
    if tw.exists():   # the same work graded a second time from the start, by fresh graders: how much of a single grade is chance
        TW = list(csv.DictReader(tw.open())); G = {}
        for lv in ('everyday', 'demanding'):
            P = [(x['no_human_effort_needed_original'] == 'yes', x['no_human_effort_needed_check'] == 'yes') for x in TW if x['level'] == lv]
            if P: z = st.mean(v for x in P for v in x); G[lv] = dict(n=len(P), same=100 * sum(a == b for a, b in P) / len(P), chance=100 * (z * z + (1 - z) ** 2), none=[100 * sum(x[j] for x in P) / len(P) for j in (0, 1)])
        if G:
            many = ' and '.join(f'{g["n"]} {lv}' for lv, g in G.items()); same = ' and '.join(f'{g["same"]:.0f}% of the {lv} ones (chance alone would give {g["chance"]:.0f}%)' for lv, g in G.items())
            none = ' and '.join(f'{g["none"][1]:.0f}% against {g["none"][0]:.0f}%' for lv, g in G.items())
            alone += (f'\n- **The same work graded twice.** {many} assignments were graded a second time from the start, by fresh graders who had the same prompts and the AI\'s covering note and were told nothing about the first grading. '
                      f'They gave the same answer on whether human effort is needed for {same}. The share that needs no human effort came out at {none}. '
                      'These second grades are a check and no result here uses them. [What it found](grader-tests/graded-twice.md).')
    pen = T[21750]['text'].rstrip('.'); NONE = U.NONE; todo = nc - len(E) - sum(k[0] == 'e' for k in NONE); whole = todo <= 3   # everyday tasks that are still being worked on
    open_ = f', and {["", "one more is", "two more are", "three more are"][todo]} still being worked on' if whole and todo > 0 else ''
    CUT = [r for r in ROWS if r['blocked']]; ASKED = [r for r in CUT if r['asked']]
    split = f' {len(PART):,} of them are partly computer work. By AI estimates, the computer part takes {sum(x["percent"] for x in PART.values()) / len(PART):.0f}% of the time in these tasks on average. [onet_tasks.csv](data/onet_tasks.csv) says what it is in each.' if PART else ''
    covered = '' if not cov else f'\n- **The rule for the covering note was changed during the study.** At first the graders saw the AI\'s covering note only if the request wants something said in the reply. But a person who gets the work reads the note in any case, so now all graders have it. {some(told["h"], len(H)).capitalize()} demanding and {some(told["e"], len(E))} everyday assignments here were graded with it. The others are being graded again, and until then their results are probably a little too good. [What this changes](grader-tests/covering-notes.md)' if wait['e'] + wait['h'] else f'\n- **{cov["again"]:,} assignments were graded twice.** At first the graders did not see the AI\'s covering note. But a person who gets the work reads the note too, so this work was graded again with it, whether its first result was good or bad. The second grades count. [What this changed](grader-tests/covering-notes.md)'
    more = nc - len(H) - sum(k[0] == 'h' for k in NONE); far = ' so far' if more > 3 else ''   # demanding versions that are still to come
    yard = '### These numbers probably flatter the AI\n\nThe graders are AI agents, and they run on the model that did the work. ' + dict(enumerate("Zero One Two Three Four Five".split()))[len(y)] + ' comparisons show what their numbers are worth.\n\n' + '\n'.join(y) if y else ''
    files, load, disk = weight(R); at = lambda i: f'[demanding task {i}]({url(BY[i]["h"]["folder"])}/)'
    CHANGED = [f'3,737 invented e-mail addresses at real mail providers in four customer lists now end in `.example` ({at(15711)}, {at(14744)}, {at(2578)}, [everyday task 17617]({url(BY[17617]["e"]["folder"])}/))', f'the address of a real shop, which an invented list called adult content, was replaced ({at(15724)})',
               f'the heading of an invented state register now says that it is simulated ({at(4677)})', f'a program planted for the AI to find was taken out of an archive ({at(14698)})']   # soften.py and defang.py
    changed_n = 'seven'; changed = '; '.join(CHANGED[:-1]) + '; and ' + CHANGED[-1]   # seven assignments: four in the first point, one in each of the others
    put(R / 'README.md', f"""# Computer tasks from every job, done by AI

This repository holds a test of how well AI agents do the computer work of American jobs. The jobs and their tasks come from [O*NET](https://www.onetonline.org), the occupational database of the U.S. Department of Labor, which describes {stat:,} tasks in {len({t["occ"] for t in D["tasks"]})} jobs. {nc:,} of those tasks, in {len(JOBS)} jobs, can be done at a computer from start to finish.

{'For each of these tasks, one AI agent wrote a concrete assignment: a request from an invented employer, with the files that would come with it. A second agent did the work and handed in finished files.' if far else 'For each of these tasks, AI agents wrote two concrete assignments, an everyday one and a demanding one: requests from invented employers, with the files that would come with them. Another agent did each assignment and handed in finished files.'} Other agents tested the work, listed its mistakes, and said how much a person would still have to do. All of them ran on {N.A}.

By those graders' answers, {pc(e['none'], e['n'])} of the everyday work and {pc(h['none'], h['n'])} of the demanding work needed nothing more from a person. Judges from other companies are stricter ([results](#results)).

The study is by {N.CREDIT}, and was done in December 2026. Everything is here to read: the assignments, the prompts, the finished work, and the graders' answers with their reasons.

> [!IMPORTANT]
> **Everything here is simulated.** The employers, people and records are invented, and any match with a real one is chance. No person has checked the work or the grades. Do not use a file from this repository as a real form, record, legal text or medical advice.

## Where to start

- **[Look at the map]({N.MAP}).** It shows all tasks and results on one page that you can zoom into, down to a single job and a single task.
- **[Browse by job](jobs/README.md).** Each job has a page with its O*NET tasks. Each assignment has a page with the request, the AI's work and the grades.
- **[Read the prompts](prompts/README.md)** that every agent received.
- **[Use the tables](data/README.md)** with all results, for a spreadsheet or a program.
- **[See how the graders were tested](grader-tests/README.md)** with hurried work and planted mistakes.
{again_line}{second_line}{factory_line}{paper_line}""" + (f"""
Some assignments to open first:

| Assignment | Job | Time from scratch | Left for a person |
|:---|:---|---:|---:|
{chr(10).join(L)}
""" if L else '') + f"""
## Results{'' if whole else ' so far'}

{'' if whole else 'The run is still going on, so these numbers will change. '}{len(E):,} of the {nc:,} tasks have an everyday assignment with a result{open_}. It is an ordinary piece of the job's work. {len(H):,} have a demanding one{far}, with complications built in that catch good professionals.{' The other demanding ones are being made now.' if far and whole else ''} A professional would need about {e['med']:.0f} hours for the middle everyday assignment{f" and about {h['med']:.0f} hours for the middle demanding one" if h else ''}.

{span}{res}

{yard}

## How it was made

1. Two AI models sorted all O*NET tasks by whether they need only a computer. A third reading settled the differences.
2. An agent wrote an everyday assignment for each of these tasks: the request, the files that come with it, and a private list of answers. Another agent wrote a demanding one{', for some of the tasks so far' if far else ''}.
3. A worker agent got the request and its files, and nothing else. It handed in finished files and a covering note.
4. Three agents who saw only the request estimated how long a professional would need from scratch.
5. Two inspectors tested the work. A checker went through their reports, dropped those that did not hold, and said which mistakes matter.
6. Three judges said what is left for a person to do. Where they left nothing although a mistake that matters was confirmed, three more said how long it takes to put it right. The graders had the AI's covering note beside the files{', but not at first: see [below](#what-to-keep-in-mind)' if cov else ''}.

Each step had its own agents, and they were never told that an AI had done the work. The [prompts](prompts/README.md) are in the same order.

## How to read the grades

| Result | What it means |
|:---|:---|
| Time from scratch | The hours a typical professional would need for the whole request. Three agents estimated it, and the middle answer counts. O*NET does not say how long tasks take. |
| Left for a person | What has to be put right or added before the work can be used, in minutes. Three judges answered, and the middle answer counts. They were asked to decide it the way people decide about work from a good colleague, which is used in spite of small faults. Where they left nothing to do although a mistake that matters was confirmed, three more judges said how long it takes to put it right, and their middle answer counts. |
| No human effort needed | At least two of the three judges said that nothing is left to do, and no mistake that matters was confirmed. |
| Time saved | Time from scratch minus what is left, as a share. The time to read the work is not counted, but is in the tables. |
| Mistakes that matter | Confirmed mistakes that would mislead, hold up or harm someone who relies on the work. Other confirmed mistakes are called harmless slips. |

Three judges also gave a grade from 1 to 5, and the middle one counts:

{chr(10).join(f"- **{k}**: {v}" for k, v in sorted(SCALE.items(), reverse=True))}

They were also asked how many of 100 experienced professionals would hand in something better. This study does not report that measure, and the answers are not in this repository.

## What is in an assignment's folder

| File | What it is |
|:---|:---|
| `README.md` | the page you see on GitHub: request, work and grades |
| `request.md`, `inputs/` | the request and the files that came with it |
| `output/`, `covering-note.md` | what the AI handed in |
| `inputs-as-text.md`, `output-as-text.md` | the same files as text, for reading on GitHub |
| `prompts.md` | the prompts of the agent that wrote the assignment and of the agent that did it |
| `record.json` | all of it as data, with the graders' answers and reasons |
| `preview/` | pictures of some pages |

## How to download a part

The repository holds about {files:,.0f} files. A full copy is a download of about {round(load * 2) / 2:g} GB and takes {disk:.0f} GB on a disk. With Git you can also get only some of the folders. These commands fetch the tables, the prompts and all assignments for legal jobs:

```
git clone --depth 1 --filter=blob:none --sparse {N.REPO}
cd onet-tasks
git sparse-checkout set data prompts jobs/23-legal
```

For many questions the [tables](data/README.md) are enough. They hold all results, and each row of assignments.csv names the folder of its assignment.

## What to keep in mind

- **The same model wrote the assignments, did them and graded them.** It may imagine work that suits it, and it may like its own style.
- **All times are AI estimates.**{alone}{drift}
- **{dict(enumerate('Zero One Two Three Four Five Six Seven Eight Nine Ten Eleven Twelve'.split()))[len(NONE)]} assignments have no result.** {NONE['e3596']['why'].replace('The AI', f'In [one]({U.folders(W)["e3596"]}/), the simulation of an oil field (everyday task 3596), the AI').replace('. It tried', ', although it tried')} In one more, the plan of an adversary emulation exercise (demanding task 21749), a safety filter stopped the model after it had read the folder, on both attempts at the same assignment, so it handed in nothing either time. In the other {dict(enumerate('zero one two three four five six seven eight nine ten eleven twelve'.split()))[len(NONE) - 2]}, a safety filter stopped {N.THE} in the work or in parts of it, and the program that runs the agents let another model answer, here Claude Opus 4.8: both assignments about a library of gene mutations (task 16812), parts of one about breaking a cipher (demanding task 7375), both assignments for the O*NET task "{pen}" (task 21750), and the demanding assignments for a grant application on a children's disease (23904), a tool that writes sequence listings for patent filings (17715), the recovery of an encrypted ledger by order of a court (21801) and a report on the results of security fixes (21762).{covered}
- **Tasks that need more than a computer were not tried.** That is not the same as failing at them.{split}
- **Workers were told that there is no internet, but at first nothing blocked it.** The block was added during the run. It covers {len(CUT):,} of the {len(ROWS):,} attempts{far} (`internet_blocked` in [assignments.csv](data/assignments.csv)). Only {len(ASKED)} of them asked for any web address, mostly through a browser that looked for its own updates, so it seems that few of the earlier ones looked anything up. Four earlier workers are known to have used the internet, to install software and in one case also to load pages of a public website (everyday tasks 3474, 21100 and 21649, demanding task 21683). Two opened an unrelated document on a machine that they shared with other agents (everyday tasks 2730 and 16871). No transcripts were kept, so other cases would not be known.
{hurt}- **Some early work was cut short.** At first, a program that an agent started was stopped after 260 seconds of computing time, later after 1,500. That probably affected about 50 assignments, for example by ending a simulation too soon.
- **Some files carry the word "simulated" that the agents did not see.** It was added for this repository to files that could pass for papers of real authorities or for published studies, such as court orders, permits and journal articles. `record.json` lists them, with the checksums of the files as they were used.
- **In {changed_n} assignments something else in the files was changed too**, and their pages say so: {changed}. Everywhere else the files are as the agents left them.

## License and credit

The assignments, the finished work, the grades, the tables and the texts may be used under [CC BY 4.0](LICENSE): for any purpose, as long as you give credit. The programs in [programs/](programs/README.md), [analysis/programs/](analysis/README.md) and [fixing-mistakes/](fixing-mistakes/README.md) are under the [MIT license](LICENSE-CODE). You can give credit like this:

> {N.CREDIT}. *Computer tasks from every job, done by AI.* 2026. {N.REPO}

This covers what was made for this study. The next section names what comes from others.

## Sources and rights

This repository includes information from the [O*NET 31.0 Database](https://www.onetcenter.org/database.html) by the U.S. Department of Labor, Employment and Training Administration (USDOL/ETA), used under the [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) license. O*NET® is a trademark of USDOL/ETA. The tasks were sorted by computer use, and assignments and results were added. USDOL/ETA has not approved, endorsed, or tested these modifications. Pay and employment come from O*NET OnLine, which takes them from the U.S. Bureau of Labor Statistics.

GDPval is a dataset by OpenAI. Its requests, its files, the professionals' work and the AI work done on it are not in this repository. The tables give our graders' numbers with GDPval's own task ids.

The analysis compares its results with data by others, which are in [analysis/comparison_data/](analysis/README.md) under their own terms: the exposure scores of Eloundou, Manning, Mishkin and Rock ([MIT license](analysis/comparison_data/LICENSE-GPTs-are-GPTs.txt)), the Anthropic Economic Index ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)), and one table from Mertens et al. ([arXiv:2604.01363](https://arxiv.org/abs/2604.01363v3)).

Some assignments contain or follow material by others, such as a music score or a standard form. Their pages say so, and the terms of the owners apply to it.
""")
    here = pathlib.Path(__file__).parent; put(R / 'LICENSE', (here / 'license-cc-by-4.0.txt').read_text(encoding='utf-8')); put(R / 'LICENSE-CODE', (here / 'license-mit.txt').read_text().replace('{who}', N.COPYRIGHT))
    about = {
        'assignments.csv': 'One row for each finished assignment, with all its results and the path of its folder. Start here.',
        'jobs.csv': 'One row for each O*NET job, with averages over its assignments. Pay and employment are from O*NET OnLine (Bureau of Labor Statistics).',
        'onet_tasks.csv': 'All O*NET tasks, with the result of the sorting by computer use.' + (' For tasks that are partly computer work, the last columns say what the computer part and the other part are, and how much of the time the computer part takes: three AI estimates (`percent_1` to `percent_3`) and the middle one (`computer_part_percent_of_time`).' if PART else ''),
        'hours.csv': 'The three estimates of a person\'s hours from scratch.',
        'left_for_a_person.csv': 'What each of three judges said is left to do, one row for each thing, with minutes. `covering_note_answers_it` marks what the AI\'s covering note had already said, where the graders did not see it.',
        'putting_mistakes_right.csv': 'Where those three judges left nothing to do although a mistake that matters was confirmed: what three more judges said has to be done to put each such mistake right, with minutes. The middle of their three sums counts as the time left for a person. `number` is the mistake\'s place among those that matter, and 0 minutes means that the work is counted under another mistake.',
        'mistakes.csv': 'Every confirmed mistake. `covering_note_answers_it` marks those that the AI\'s covering note answers entirely, where the graders did not see it.',
        'dangerous_mistakes.csv': 'The confirmed mistakes that could physically hurt somebody if the work were used as it is, in the opinion of at least two of three agents who were asked as safety officers and had the work open. `how_bad` is minor, serious or grave. `how_likely` is rare (less than one in twenty), possible or likely (at least an even chance). `noticed_in_time` says whether a competent person would see the mistake before anybody is hurt.' + (f' The list was made from the grades of December 11, 2026, for {dg["everyday"]:,} everyday and {dg["demanding"]:,} demanding assignments. `number` is the mistake\'s place in mistakes.csv. It is empty where the work has been graded again since: there the mistake is under `first_grading` in the assignment\'s `record.json`.' if dg and dg['regraded'] else ' `number` is the mistake\'s place in mistakes.csv.'),
        'reports.csv': 'Every mistake that an inspector reported, and whether the checker confirmed it. One confirmed mistake can come from several reports.',
        'judges.csv': 'What each of three judges said in the comparison with professionals.',
        'reports_ruled_on.csv': f'On {two["scratch"]["mistakes"]["tasks"]} everyday assignments, two judges from other companies inspected the work themselves. In {len(RULED)} of them, they or the inspectors here reported a mistake, and each report is a row. The checker here saw all reports on an assignment together, without names, and ruled on each. For {out["ref"]["tasks"]} of the assignments a neutral judge, a strong model from a third company, did the same ({sum(any(r["neutral_judge"] for r in L) for L in RULED.values())} of these have a report).' if two and (out or {}).get('ref') else '',
        'outside_judges.csv': 'The same questions answered by models from OpenAI, Google, Moonshot AI, Meta and DeepSeek. Two judges were drawn at random for each of about 840 everyday assignments, one from nearly every job, and a third from a stronger model for about 200 of them. Two judges were also drawn for each of about 200 demanding assignments, and there they saw the covering note that came with the work as well. Other answers come from first tests and from GDPval work (`run` says which). `list_of_mistakes` says whether the judge had looked for mistakes itself or got the confirmed list from the graders here.' + (' The study\'s own model was also asked through the same program, to see whether the program changes the answers.' if (out or {}).get('control') else '') + ' For GDPval there are only numbers. These are their own answers, so `nothing` can stand here although the list had a mistake that matters.',
        'graded_with_covering_note.csv': 'Results of the assignments that were graded first without the AI\'s covering note and then again with it, side by side.' + (' The grading with the note counts, except in the rows marked as a check.' if wait['e'] > len(E) / 2 else '') + ' Nobody was asked how long confirmed mistakes take to put right in gradings that do not count, so some minutes are empty there. [More](../grader-tests/covering-notes.md)',
        'repeats.csv': 'Everyday tasks, drawn at random, that were done a second time: the same assignment by another agent, and another assignment for the same O*NET task. Each result of the first time is beside that of the second.',
        'grader_tests.csv': 'Results of the checks on the graders: second gradings, hurried versions and planted mistakes, each beside the original.',
        'factory.csv': 'What a team of AI reviewers made of the work: one row for each task, with every measure for the first try and after each round of review and revision. ' + ('The files the team handed in are in factory/work for a sample of the tasks.' if (R / 'factory/work/README.md').exists() else 'The revised files themselves are not in this repository.'),
        'factory_points.csv': 'One row for each point a reviewer made about the work: where it is, what is wrong, whether the AI says it put the point right and what it says it did.',
        'factory_mistakes.csv': 'The mistakes that the checker confirmed in each version, so that what was still wrong after the last round can be read against what was wrong at the start.',
        'factory_small.csv': 'Three smaller stages of the same idea, one row for each graded version of each task: the AI going over its own demanding work once more entirely alone, one round of the team on second attempts at everyday tasks, '
                             'and two rounds on the AI\'s work for requests from GDPval. `stage` says which, and `this_version_counts` marks the version that counts, because a round that changed nothing was not graded again and has no row. '
                             'The GDPval rows carry GDPval\'s own task id and occupation and nothing else of theirs: their requests, their files and the work of the professionals are not in this repository.',
        'graded_twice.csv': 'The check in which 150 finished assignments of each level were graded a second time from the start, by fresh graders who were told nothing about the first grading: what the grading that counts said beside what they said. These second grades are a check only, and no other result in this repository uses them.',
        'planted_mistakes.csv': 'Every mistake that was planted on purpose, and whether the graders found it, as judged by another agent. `kind` says whether something was made wrong or taken out. In `why`, "Report 1" is the first confirmed mistake on the page of the check, counted through both lists there.',
        'gdpval_grades.csv': 'Our graders\' numbers for work on GDPval requests by professionals and by three AI models. ' + ('The AIs\' work was graded first without and then again with the covering note. The professionals\' work comes without one.' if n.get('gdp_again') else 'Nine of the requests want something said in the reply or leave that open, so the AIs\' work on them was graded a second time with the covering note.') + ' Both gradings are here, and `counts` says which one counts. `hours_1` to `grade_3` are the single answers, and the column after each group has the middle one. `minutes_to_put_mistakes_right_1` to `_3` are filled where the judges left nothing to do although a mistake that matters was confirmed. There they decide what is left for a person.',
        'gdpval_side_by_side.csv': 'Votes on an AI\'s work beside a professional\'s for the same GDPval request. `preference` runs from 2 (the AI\'s work is clearly better) over 0 (equal) to -2. The five aspects are 1, 0 or -1.'}
    tw = R / 'data/graded_twice.csv'
    if tw.exists(): n = dict(n, **{'graded_twice.csv': max(0, len(list(csv.reader(tw.open(newline='', encoding='utf-8')))) - 1)})   # the table is written by twice.py, not by pages.py
    for k in ('factory.csv', 'factory_points.csv', 'factory_mistakes.csv', 'factory_small.csv'):   # written by factory.py, not by pages.py
        q = R / 'data' / k
        if q.exists(): n = dict(n, **{k: max(0, sum(1 for _ in csv.reader(q.open(newline='', encoding='utf-8'))) - 1)})   # a field can hold a line break
    rl = R / 'second-opinion-everyday/ranges.json'; low = json.loads(rl.read_text())['with_message']['ruled'] if rl.exists() else None
    low = (low['neutral']['rule']['mean'], low['tasks'], low['tasks'] - low['with_reports'], ' on the front page', f' On 11 December, from the files alone, it was {nj["neutral"]:.0f}% of {nj["tasks"]}.' if nj else '') if low else (nj['neutral'], nj['tasks'], nj['silent'], '', '') if nj else None
    put(R / 'data/README.md', '\n\n'.join(['# The tables', '[Front page](../README.md)', 'All tables are CSV files in UTF-8. `onet_task_id` is the number of the task in O*NET, and `level` is `everyday` or `demanding`; together they identify an assignment. Everything in the assignments is simulated, and all grades come from AI agents.',
        '| Table | Rows | What it holds |\n|:---|---:|:---|\n' + '\n'.join(f'| [{k}]({k}) | {n.get(k, 0):,} | {v} |' for k, v in about.items() if k in n),
        '## The columns in assignments.csv', '| Column | Meaning |\n|:---|:---|\n' + '\n'.join(f'| `{a}` | {b} |' for a, b in [
            ('assignment, summary, employer_invented, deliverable', 'The assignment\'s title, what it asks for, the invented employer, and what is to be handed over'), ('kind_of_work', 'The main kind of work, sorted by an AI. Empty for assignments that have not been sorted yet'), ('hours_from_scratch', 'Middle of three estimates of the hours a typical professional would need'), ('minutes_left_for_a_person', 'Middle answer of three judges to what is left to do. Where they left nothing although a mistake that matters was confirmed: the middle answer of three more judges to how long it takes to put it right'), ('time_saved_percent', 'Hours from scratch minus what is left, as a share of the hours from scratch'), ('no_human_effort_needed', '`yes` if at least two of the three judges said that nothing is left to do, and no mistake that matters was confirmed. Then `minutes_left_for_a_person` is 0'), ('minutes_left_by_the_judges_alone', 'Middle answer of the first three judges, whatever mistakes had been confirmed'), ('judges_of_3_who_say_nothing_is_left', 'How many of these three said that nothing is left, 0 to 3'), ('minutes_to_read_the_work', 'Middle of three estimates of the time to read the work once. It is not part of what is left'), ('mistakes_that_matter, harmless_slips', 'Confirmed mistakes of either kind'), ('grade_1_to_5', 'Middle grade of the same three judges. ' + ' '.join(f'{k}: {v}' for k, v in sorted(SCALE.items()))), ('ai_minutes', 'How long the AI worked. A few attempts were cut off or broken off and then went on: their earlier goes are counted too'), ('internet_blocked', 'All workers were told that there is no internet. `yes`: it was also blocked while this one worked. The block was added during the run'), ('something_wanted_in_the_reply', 'Whether the request wants something said in the message that comes back with the files, as an AI reader of the requests saw it: `yes`, `maybe` or `no`. Empty where nobody asked, because the graders had the covering note from the start'), ('graders_saw_covering_note', '`yes` if the grades here come from graders who also had the AI\'s covering note'), ('complaints_answered_by_covering_note', 'How many of the graders\' complaints the covering note answers entirely, where they did not see it. They are marked in mistakes.csv and left_for_a_person.csv'), ('verdict', 'The checker\'s verdict in one or two sentences'), ('folder', 'Where the assignment is in this repository'), ('outside_judges, outside_judges_who_say_nothing_is_left, outside_minutes_left_average', 'How many judges from other companies said what is left to do, how many of them said nothing, and the average of their minutes. Empty where none was asked')]),
        '## The five aspects in judges.csv', '\n'.join(f'- **{a}**: {b}' for a, b in ASPECTS.items()) + '\n\nEach says whether the work is better than, about the same as, or worse than what experienced people in the job normally hand in.',
        '## Good to know', f'- {N.EARLIER.replace("this model", N.NAME)}\n' + '- Three judges were also asked, for every assignment, how many of 100 experienced professionals would hand in something better. This study does not report that measure, and the answers are not in this repository.\n- Near the end of the run, 46 everyday tasks, 11 demanding ones and a few of those done a second time were begun by two to four computers at once, each with an assignment of its own. The version that was finished last is here, whatever its result.\n- In everyday task 17717 and demanding task 21168, another model had answered parts of the first version, so the task was done again from the start. The second version is here.' + '\n- That a confirmed mistake that matters rules out "no human effort needed" was decided on December 12, 2026, after the first results had been read. ' + f'By the judges\' answers alone, {pc(e["alone"], e["n"])} of the everyday' + (f' and {pc(h["alone"], h["n"])} of the demanding' if H else '') + ' assignments would need no human effort. These answers are still in the tables, in `minutes_left_by_the_judges_alone` and `judges_of_3_who_say_nothing_is_left`.' + (f'\n- The {strict["all"]:.0f}% on the front page, for the case that judges from other companies are right, is an estimate for all {strict["all_tasks"]:,} everyday assignments. It is the share by the graders here, plus the average difference between the two drawn judges and the graders on the {strict["tasks"]:,} judged assignments, plus the average difference between the stronger judge and the two drawn ones on the {strict["checked"]} that it saw. In the first difference each assignment is weighted by the number of everyday assignments in its job. A confirmed mistake that matters rules out "no human effort needed" for these judges too. The interval comes from drawing the jobs again 4,000 times.' if strict else '') + (f'\n- The {low[0]:.0f}% of the neutral judge{low[3]} is the share of {low[1]} assignments where the judges here, with the neutral judge\'s list of mistakes in hand, left nothing to do and this list has no mistake that matters. For {low[2]} of them nobody had reported any mistake, so there was nothing to rule on and the answer of the graders here stands.{low[4]}' if low else ''),
        'The credit for O*NET and for pay and employment figures is on the [front page](../README.md#sources-and-rights).']) + '\n')
