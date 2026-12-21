"""The check in which finished work was graded a second time from the start: 150 everyday and 150 demanding assignments (the main run's folders regrade/twice_e and twice_h).
usage: twice.py <working folder> <repository>     before pages.py, which links the page and counts the new table
Writes data/graded_twice.csv and grader-tests/graded-twice.md. These second grades are a check only: no result anywhere else in the repository uses them.
The first side of every pair is read from the build's own rows.json, which holds the grading that counts. The second side is worked out with the run's own rule (code/times.py of the shared folder, so that
both sides are judged the same way): the middle judge must leave nothing to do and no mistake that matters may be confirmed.
"""
import csv, json, pathlib, statistics as st, sys, tarfile
sys.path.insert(0, '/mnt/shared/code'); import times   # the run's own rule, so the two gradings are judged alike
W, R = pathlib.Path(sys.argv[1]).resolve(), pathlib.Path(sys.argv[2]).resolve()
Q = pathlib.Path(sys.argv[3] if len(sys.argv) > 3 else '/mnt/shared/regrade')
LEVEL = dict(everyday='e', demanding='h')
COLS = ('no_human_effort_needed', 'minutes_left', 'minutes_left_by_the_judges_alone', 'judges_of_3_who_say_nothing_is_left', 'mistakes_that_matter', 'grade_1_to_5')


def rows():
    """one row for each assignment of the check: what the grading that counts said, and what the second graders said"""
    A = {(r['l'], str(r['i'])): r for r in json.loads((W / 'rows.json').read_text()) if r['l'] in 'eh' and r.get('result')}
    JOB = {c: o['title'] for c, o in json.load(open('/mnt/shared/code/onet.json'))['occ'].items()}
    out, miss = {}, {}
    for k, level in (('e', 'everyday'), ('h', 'demanding')):
        f = Q / f'twice_{k}/order.json'
        if not f.exists(): continue
        L, away = [], []
        for i in json.loads(f.read_text()):
            p, a = Q / f'twice_{k}/s/{i}.tar', A.get((k, str(i)))
            if not p.exists() or a is None: away.append(i); continue
            with tarfile.open(p) as t: r = json.loads(next(t.extractfile(m).read() for m in t if m.name.endswith('rec.json')))
            times.mend(k, i, r); y = times.of(r)
            if y is None: away.append(i); continue   # the minutes for a confirmed mistake are not in yet
            second = dict(no_human_effort_needed='yes' if times.free(r) else 'no', minutes_left=y['left'], minutes_left_by_the_judges_alone=y['said'],
                          judges_of_3_who_say_nothing_is_left=y['none'], mistakes_that_matter=len(times.bad(r['mistakes'])), grade_1_to_5=st.median(v['grade'] for v in r['votes']))
            g = a['result']; first = dict(no_human_effort_needed='yes' if g['no_human_effort_needed'] else 'no', minutes_left=g['minutes_left'], minutes_left_by_the_judges_alone=g['minutes_left_by_the_judges_alone'],
                                           judges_of_3_who_say_nothing_is_left=g['judges_who_say_nothing_is_left'], mistakes_that_matter=g['mistakes_that_matter'], grade_1_to_5=g['grade'])
            L.append(dict(id=str(i), level=level, job=JOB[a['occ']], folder=a['folder'], first=first, second=second))
        out[k], miss[k] = L, away
    return out, miss


def figures(L):
    """the two gradings side by side, as the main run's twice_sum.py counts them"""
    free = [(x['first']['no_human_effort_needed'] == 'yes', x['second']['no_human_effort_needed'] == 'yes') for x in L]
    q = st.mean(v for x in free for v in x); mean = lambda w, c: st.mean(float(x[w][c]) for x in L)
    return dict(n=len(L), same=100 * sum(a == b for a, b in free) / len(L), chance=100 * (q * q + (1 - q) ** 2),
                none=[100 * sum(x[j] for x in free) / len(L) for j in (0, 1)], mistakes=[mean(w, 'mistakes_that_matter') for w in ('first', 'second')],
                left=[mean(w, 'minutes_left') for w in ('first', 'second')], grade=[mean(w, 'grade_1_to_5') for w in ('first', 'second')])


def table(out):
    """data/graded_twice.csv: the pairs, in the order of the tasks"""
    head = ['onet_task_id', 'level', 'job'] + [f'{c}_{w}' for c in COLS for w in ('original', 'check')] + ['folder']
    L = sorted((x for k in out for x in out[k]), key=lambda x: (int(x['id']), x['level'] != 'everyday'))
    with (R / 'data/graded_twice.csv').open('w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(head)
        for x in L: w.writerow([x['id'], x['level'], x['job']] + [x[s][c] for c in COLS for s in ('first', 'second')] + [x['folder']])
    return len(L)


def page(out, miss):
    """grader-tests/graded-twice.md"""
    F = {k: figures(out[k]) for k in out if out[k]}
    if not F: return 0
    name = dict(e='Everyday', h='Demanding'); K = [k for k in 'eh' if k in F]
    head = '| | ' + ' | '.join(name[k] for k in K) + ' |\n|:---|' + '---:|' * len(K)
    line = lambda t, f: f'| {t} | ' + ' | '.join(f(F[k]) for k in K) + ' |'
    tab = [head, line('Assignments', lambda x: f'{x["n"]}'),
           line('Same answer on whether human effort is needed', lambda x: f'{x["same"]:.1f}%'),
           line('Chance alone would give', lambda x: f'{x["chance"]:.1f}%'),
           line('No human effort needed: the grading that counts', lambda x: f'{x["none"][0]:.1f}%'),
           line('&nbsp;&nbsp;&nbsp;&nbsp;the second grading', lambda x: f'{x["none"][1]:.1f}%'),
           line('Mistakes that matter, per assignment: the grading that counts', lambda x: f'{x["mistakes"][0]:.2f}'),
           line('&nbsp;&nbsp;&nbsp;&nbsp;the second grading', lambda x: f'{x["mistakes"][1]:.2f}'),
           line('Minutes left for a person, on average: the grading that counts', lambda x: f'{x["left"][0]:.0f}'),
           line('&nbsp;&nbsp;&nbsp;&nbsp;the second grading', lambda x: f'{x["left"][1]:.0f}')]
    L = ['# The same work graded twice', '[Front page](../README.md) · [Checks on the graders](README.md) · [every pair, as a table](../data/graded_twice.csv)',
         f'{" and ".join(f"{F[k]['n']} {name[k].lower()}" for k in K)} assignments were graded a second time from the start. The second graders were fresh agents with the same prompts and the same files, '
         'they had the AI\'s covering note, as the graders who count do now, and nobody told them that the work had been graded before. Their answers went through the same rule: no human effort is needed only '
         'where the middle judge leaves nothing to do and no mistake that matters was confirmed.',
         '**These second grades are a check. No figure anywhere else in this repository uses them**, and the pages of the assignments do not show them. They say how much of a single grade is chance.',
         '\n'.join(tab),
         'The answers agree more often than chance would give at both levels, but a single grade is not firm: at the everyday level, where the two sides of the answer are about equally likely, '
         'they differ on about one assignment in eight. Read the results as averages over many assignments.']
    for k in K:
        D = [x for x in out[k] if (x['first']['no_human_effort_needed'] == 'yes') != (x['second']['no_human_effort_needed'] == 'yes')]
        if not D: continue
        L += [f'## The {len(D)} {name[k].lower()} assignments where the two answers differ',
              '| Assignment | Job | The grading that counts | The second grading |\n|:---|:---|:---|:---|'
              + ''.join(f'\n| [{x["id"]}](../{x["folder"]}/) | {x["job"]} | {say(x["first"])} | {say(x["second"])} |' for x in sorted(D, key=lambda x: int(x['id'])))]
    how = ['## How the 300 were chosen',
           'At each level the first 150 tasks by the SHA-1 of "twice" and the task\'s number, among those that this AI finished by itself. What would be counted was written down before the first of these '
           'gradings was looked at. The pairs here are those whose second grading was complete when this page was last made'
           + (''.join(f'; of the {k == "e" and "everyday" or "demanding"} 150, {len(miss[k])} {"is" if len(miss[k]) == 1 else "are"} not in yet' for k in K if miss.get(k)) if any(miss.get(k) for k in K) else '') + '.']
    (R / 'grader-tests/graded-twice.md').write_text('\n\n'.join(L + how) + '\n')
    return F


def say(s):
    """how one grading came out, in a cell"""
    m = int(s['mistakes_that_matter'])
    return ('no human effort needed' if s['no_human_effort_needed'] == 'yes' else f'{float(s["minutes_left"]):.0f} minutes left') + f', {m} mistake{"" if m == 1 else "s"} that matter{"s" if m == 1 else ""}'


if __name__ == '__main__':
    out, miss = rows(); n = table(out); F = page(out, miss) or {}
    print('graded twice:', n, 'pairs;', {k: dict(n=F[k]['n'], same=round(F[k]['same'], 1), chance=round(F[k]['chance'], 1), none=[round(v, 1) for v in F[k]['none']]) for k in F},
          '; not in yet:', {k: len(v) for k, v in miss.items() if v} or 'none')
