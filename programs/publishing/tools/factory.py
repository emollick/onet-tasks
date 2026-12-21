"""What the team of AI reviewers made of the work: the factory on all tasks (/mnt/shared/factory/<level>/, one folder for each level).
usage: factory.py <working folder> <repository> [<factory folder>]     before pages.py, which counts the new tables
Writes data/factory.csv (one row for each task), data/factory_points.csv (what the reviewers asked and what the AI did about it), data/factory_mistakes.csv (the confirmed mistakes
after each round), data/factory_small.csv (the three smaller stages: the AI's own second look, second attempts, and GDPval requests) and factory/README.md.
Left out, as everywhere here: the models, the machines, what the runs cost, how many tokens they took, and the answers to the question about 100 professionals.
"""
import collections, concurrent.futures as cf, csv, hashlib, json, pathlib, random, statistics as st, sys
W, R = pathlib.Path(sys.argv[1]).resolve(), pathlib.Path(sys.argv[2]).resolve()
Q = pathlib.Path(sys.argv[3] if len(sys.argv) > 3 else '/mnt/shared/factory')
STAGE = (('demanding', 'demanding'), ('everyday', 'everyday'))   # the factory's folder and the level of the assignments in it
SAY = dict(O='first_try', A='after_another_look', F1='after_round_1', F2='after_round_2')
WHAT = dict(O='the first try', A='after another look by the AI alone', F1='after one round', F2='after two rounds')
SMALL = (('look', 'h', ('O', 'A')), ('second', 'a', ('O', 'F1')), ('gdpval', '', ('O', 'F1', 'F2')))   # the smaller stages: the folder, the letter of their assignments in rows.json, and their versions
GDPVAL = pathlib.Path('/mnt/shared/code/gdpval.json')   # only the number of a request and its occupation are read from this file. GDPval's requests, its files and the professionals' work are not in this repository
MEASURE = (('no_human_effort_needed', lambda g: 'yes' if g['free'] else 'no'), ('minutes_left', lambda g: g['left']), ('minutes_left_by_the_judges_alone', lambda g: g['judged']),
           ('judges_of_3_who_say_nothing_is_left', lambda g: g['nothing']), ('mistakes_that_matter', lambda g: g['matter']), ('harmless_slips', lambda g: g['slips']),
           ('grade_1_to_5', lambda g: g['grade']), ('minutes_to_read_the_work', lambda g: g['reading']), ('words_in_the_covering_note', lambda g: g['words']), ('files_handed_in', lambda g: g['files']))


def rows_of_the_repository():
    """where each assignment is in this repository: everyday, demanding, and the tasks that were done a second time with the same assignment"""
    return {(r['l'], str(r['i'])): r for r in json.loads((W / 'rows.json').read_text()) if r['l'] in 'eha'}


def read():
    """the records of every stage that is complete, with the folder of each assignment in this repository"""
    BY = rows_of_the_repository()
    out = {}
    for stage, level in STAGE:
        d = Q / stage
        if not (d / 'order.json').exists(): continue
        P = [d / f'r/{i}.json' for i in json.loads((d / 'order.json').read_text())]
        with cf.ThreadPoolExecutor(16) as ex: X = list(ex.map(lambda q: json.loads(q.read_text()) if q.exists() else None, P))   # the shared folder answers slowly, one file at a time
        L = []
        for x in X:
            if x is None: continue
            r = BY.get(('e' if level == 'everyday' else 'h', str(x['id'])))
            L.append(dict(x, folder=r['folder'] if r else '', job=x['job']))
        out[stage] = dict(level=level, rows=L, planned=len(P), versions=[v for v in ('O', 'F1', 'F2') if any(v in x['versions'] for x in L)],
                          none=(json.loads((Q / 'noteam.json').read_text()) if (Q / 'noteam.json').exists() else {}).get('e' if level == 'everyday' else 'h', {}),
                          open_=(json.loads((Q / 'apart.json').read_text()) if (Q / 'apart.json').exists() else {}).get('open', {}).get(stage, []),
                          drift=next((v for k, v in (json.loads((d / 'drift.json').read_text()) if (d / 'drift.json').exists() else {}).items() if k.startswith('control')), None),
                          middle=(json.loads((d / 'settings.json').read_text()).get('middle') if (d / 'settings.json').exists() else (L[0]['made'].get('settings') or {}).get('middle') if L else None))
    return out


def tables(out):
    """the three tables, in the order of the tasks"""
    n = {}
    V = sorted({v for s in out.values() for v in s['versions']}, key=lambda v: ('O', 'F1', 'F2').index(v))
    head = ['onet_task_id', 'level', 'job', 'hours_from_scratch'] + [f'{c}_{SAY[v]}' for c in [a for a, _ in MEASURE] for v in V] + ['the_version_that_counts', 'the_middle_round_was_graded_by_the_draw', 'folder']
    rows = sorted(((st_, s['level'], x) for st_, s in out.items() for x in s['rows']), key=lambda t: (int(t[2]['id']), t[1] != 'everyday'))
    with (R / 'data/factory.csv').open('w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(head)
        for st_, level, x in rows:
            g0 = next((g for v in V if 'hours' in (g := x['versions'].get(v) or {})), {})
            sample = 'yes' if drawn(st_, x['id'], out[st_]['middle']) else 'no'
            w.writerow([x['id'], level, x['job'], g0.get('hours', '')] + [get(x, v, fn) for _, fn in MEASURE for v in V]
                       + [WHAT.get(where(x, V), ''), sample if len(out[st_]['versions']) > 2 else '', x['folder']])
    n['factory.csv'] = len(rows)

    with (R / 'data/factory_points.csv').open('w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(['onet_task_id', 'level', 'round', 'number', 'where', 'what', 'the_ai_did_it', 'what_the_ai_says'])
        k = 0
        for st_, level, x in rows:
            for v in V[1:]:
                g = x['versions'].get(v) or {}; A = {a.get('n'): a for a in (g.get('answers') or [])}
                for j, q in enumerate(g.get('points') or [], 1):
                    a = A.get(j) or {}; w.writerow([x['id'], level, v.lstrip('F'), j, q.get('where', ''), q.get('what', ''), a.get('done', ''), a.get('why', '')]); k += 1
    n['factory_points.csv'] = k

    with (R / 'data/factory_mistakes.csv').open('w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(['onet_task_id', 'level', 'version', 'mistake', 'kind', 'matters'])
        k = 0
        for st_, level, x in rows:
            for v in V:
                for m in ((x['versions'].get(v) or {}).get('mistakes') or []):
                    w.writerow([x['id'], level, WHAT[v], m[0], m[1], 'yes' if m[2] else 'no']); k += 1
    n['factory_mistakes.csv'] = k
    return n


WORD = dict(enumerate('Zero One Two Three Four Five Six Seven Eight Nine Ten Eleven Twelve'.split()))


def plural(n):
    return f'{WORD.get(n, f"{n:,}")} task' + ('' if n == 1 else 's')


def get(x, v, fn):
    """empty where a version was made but not graded (the middle round was graded for a sample of the tasks only)"""
    g = x['versions'].get(v)
    return fn(g) if g and 'free' in g else ''


def stat(G):
    return dict(n=len(G), free=100 * sum(g['free'] for g in G) / len(G), matter=st.mean(g['matter'] for g in G), slips=st.mean(g['slips'] for g in G),
                left=st.mean(g['left'] for g in G), reading=st.mean(g['reading'] for g in G), grade=st.mean(g['grade'] for g in G), hours=st.mean(g['hours'] for g in G))


def chain(x, v):
    """the version whose grading applies to v: a round that changed nothing points at the round before it ('same'), as in the factory's own programs. -> (grading, which version it is)"""
    seen = set()
    while (y := x['versions'].get(v) or {}).get('same', v) != v and v not in seen: seen.add(v); v = y['same']
    return (x['versions'].get(v) or {}), v


def graded(x, v):
    g, _ = chain(x, v)
    return g if 'free' in g else None


def last(x, V):
    """the version of this task that counts: the last round, or the round before it where the last one changed nothing, or the first try where no round did."""
    return next((g for v in reversed(V) if (g := graded(x, v))), None)


def where(x, V):
    """which version that is"""
    return next((v2 for v in reversed(V) if 'free' in chain(x, v)[0] for v2 in [chain(x, v)[1]]), '')


def drawn(stage, i, k):
    """was this task's middle round graded because it was drawn by chance? The factory's rule (code/lead/sample.py), so that the rounds can be compared on the same tasks."""
    return k and int(hashlib.sha1(f'middle:{stage}:{i}'.encode()).hexdigest(), 16) % k == 0


def figures(L, V, stage, middle):
    """the first try against the version that counts, over every task; and round by round over the tasks whose middle round was graded because they were drawn by chance"""
    both = [(graded(x, 'O'), last(x, V)) for x in L if graded(x, 'O') and last(x, V)]
    f = dict(start=stat([a for a, _ in both]), final=stat([b for _, b in both]), where=collections.Counter(where(x, V) for x in L if last(x, V)))
    f['moved'] = dict(n=len(both), won=100 * sum(not a['free'] and b['free'] for a, b in both) / len(both), lost=100 * sum(a['free'] and not b['free'] for a, b in both) / len(both),
                      fewer=100 * sum(b['matter'] < a['matter'] for a, b in both) / len(both), more=100 * sum(b['matter'] > a['matter'] for a, b in both) / len(both))
    S = [x for x in L if drawn(stage, x['id'], middle) and all(graded(x, v) for v in V)]
    if len(V) > 2 and S: f['sample'] = {v: stat([graded(x, v) for x in S]) for v in V} | dict(n=len(S))
    return f


def work(out):
    """whether the revised files themselves are here, which is so for a sample of the tasks"""
    w = R / 'factory/work'; F = [d for d in w.iterdir() if d.is_dir() and (d / 'record.json').exists()] if w.exists() else []
    if not F: return '**The revised work itself is not in this repository.** It is about 20 GB of files, more than everything else in this repository. What is here is what the reviewers asked, what the AI said it did, and how the new versions were graded.'
    return (f'**The revised work itself is here for {len(F)} of the tasks**, in [factory/work](work/README.md): the files as the team handed them in at the end, the covering note, and the same files as text, so that they can be read without '
            'downloading anything. Which tasks those are was settled by the checksum of the task number alone, and that page gives the rule, so anyone can repeat the draw. All the revised work together would be about 20 GB, more than '
            'everything else in this repository, so for every other task what is here is what the reviewers asked, what the AI said it did, and how the new versions were graded.')


def small():
    """the three smaller stages, each of which tests the idea from another side: the AI's own second look, second attempts at everyday tasks, and work on GDPval's requests"""
    BY = rows_of_the_repository()
    ids = {str(r['id']): str(r['task']) for r in json.loads(GDPVAL.read_text())} if GDPVAL.exists() else {}   # our number for a GDPval request -> GDPval's own task id
    out = {}
    for stage, letter, V in SMALL:
        d = Q / stage
        if not (d / 'order.json').exists(): continue
        order = [str(i) for i in json.loads((d / 'order.json').read_text())]
        with cf.ThreadPoolExecutor(16) as ex: X = list(ex.map(lambda i: json.loads(q.read_text()) if (q := d / f'r/{i}.json').exists() else None, order))
        L = [dict(x, folder=(BY.get((letter, str(x['id']))) or {}).get('folder', ''), gdpval=ids.get(str(x['id']), '')) for x in X if x]
        out[stage] = dict(rows=L, versions=[v for v in V if any(v in x['versions'] for x in L)], planned=len(order), missing=[i for i, x in zip(order, X) if x is None])
    return out


def small_table(S):
    """one row for each graded version of each task of the smaller stages. A round that changed nothing has no row: there the round before it is the one that counts"""
    k = 0
    with (R / 'data/factory_small.csv').open('w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(['stage', 'onet_task_id', 'gdpval_task_id', 'job', 'version', 'this_version_counts', 'hours_from_scratch'] + [a for a, _ in MEASURE] + ['folder'])
        for stage, s in S.items():
            V = s['versions']
            for x in sorted(s['rows'], key=lambda y: int(y['id'])):
                counts = where(x, V)
                for v in V:
                    g = x['versions'].get(v) or {}
                    if 'free' not in g: continue
                    w.writerow([stage, '' if stage == 'gdpval' else x['id'], x['gdpval'], x['job'], WHAT[v], 'yes' if v == counts else 'no', g.get('hours', '')]
                               + [fn(g) for _, fn in MEASURE] + [x['folder']])
                    k += 1
    return {'factory_small.csv': k}


def spread(d):
    """the average of the differences between two versions of the same tasks, with a 95% interval from 4,000 draws of those tasks"""
    r = random.Random(7); B = sorted(st.mean(r.choices(d, k=len(d))) for _ in range(4000))
    return st.mean(d), B[100], B[3900]


def small_page(S, out):
    """the sections for the smaller stages"""
    if not S: return []
    L = ['## Three smaller stages',
         'Three further runs test the same idea from other sides. They are not in the figures above or in `factory.csv`: their numbers are in [factory_small.csv](../data/factory_small.csv), one row for each graded version of each task. '
         'As above, a round that changed nothing was not graded again: there the grading of the round before it stands, which is how the factory counts, and the table has no row for that round.']
    row = lambda name, g, K: '| ' + name + ' | ' + ' | '.join(g(x) for x in K) + ' |'
    MEA = (('No human effort needed', lambda x: f'{x["free"]:.1f}%'), ('Mistakes that matter, per assignment', lambda x: f'{x["matter"]:.2f}'), ('Harmless slips', lambda x: f'{x["slips"]:.2f}'),
           ('Minutes left for a person', lambda x: f'{x["left"]:.0f}'))
    table = lambda head, cols: '| | ' + ' | '.join(head) + ' |\n|:---|' + '---:|' * len(head) + '\n' + '\n'.join(row(name, g, cols) for name, g in MEA)

    if (s := S.get('look')) and s['rows']:
        V = s['versions']; DEM = {str(x['id']): x for x in (out.get('demanding') or {}).get('rows', [])}; DV = (out.get('demanding') or {}).get('versions', [])
        T = [(F0, A, last(DEM[str(x['id'])], DV) if str(x['id']) in DEM else None) for x in s['rows'] if (F0 := graded(x, 'O')) and (A := graded(x, 'A'))]
        T = [t for t in T if t[2]] or [(a, b, None) for a, b, _ in T]
        a, b = stat([t[0] for t in T]), stat([t[1] for t in T]); team = stat([t[2] for t in T]) if T[0][2] else None
        L += [f'### Another look by the AI alone, on {len(T):,} demanding tasks',
              'How much of the gain is the reviewers, and how much is simply looking again? The same AI was given its own demanding work back, with the request and its own files, no reviewers and nothing pointing at a mistake, '
              f'and asked to go over it once more. The share needing no human effort went from {a["free"]:.1f}% at the first try to {b["free"]:.1f}% after that second look'
              + (f', against {team["free"]:.1f}% after the two rounds with the team on the same tasks.' if team else '.')]
        if team:
            m, lo, hi = spread([100 * (t[2]['free'] - t[1]['free']) for t in T])
            L += [table(['The first try', 'After another look by the AI alone', "After the team's rounds"], (a, b, team)),
                  f'The team is {m:.1f} points ahead of the AI alone ({lo:.1f} to {hi:.1f}, from 4,000 draws of the same tasks). But the AI alone had one look and the team two rounds, so the comparison on the same footing is the one below.']
            mid = (out.get('demanding') or {}).get('middle')
            P = [(graded(x, 'O'), graded(x, 'A'), graded(DEM[str(x['id'])], 'F1'), graded(DEM[str(x['id'])], 'F2')) for x in s['rows'] if str(x['id']) in DEM and drawn('demanding', x['id'], mid)]
            P = [t for t in P if all(t)]
            if len(P) >= 50:
                K = [stat([t[i] for t in P]) for i in range(4)]
                f1, flo, fhi = spread([100 * (t[2]['free'] - t[1]['free']) for t in P]); m1, mlo, mhi = spread([t[2]['matter'] - t[1]['matter'] for t in P])
                L += [f'#### One round each, on {len(P):,} of these tasks',
                      f'For one task in {mid} of the demanding level, drawn by the number of the task, the first round was graded as well (the rule is above), so on those tasks one round of the team can be held against one look by the AI alone. '
                      f'One round is {f1:.1f} points of no human effort ahead of the AI alone, which could be chance ({flo:.1f} to {fhi:.1f}), and {abs(m1):.2f} mistakes that matter fewer, which is clear of it ({mlo:.2f} to {mhi:.2f}).',
                      table(['The first try', 'A look by the AI alone', 'The team, one round', 'The team, two rounds'], K),
                      'On everyday work the [earlier test on 200 assignments](../fixing-mistakes/README.md) found a second look by the AI alone doing about as well as the team (63% against 64%). On demanding work it does not: a look '
                      'alone closes part of the distance, and after the same single round the team leaves fewer mistakes that matter than the AI does on its own.']
        L.append(gone('look', s, 'this second look'))

    if (s := S.get('second')) and s['rows']:
        T = [(a, b) for x in s['rows'] if (a := graded(x, 'O')) and (b := graded(x, 'F1'))]
        a, b = stat([t[0] for t in T]), stat([t[1] for t in T])
        E = out.get('everyday'); ev = figures(E['rows'], E['versions'], 'everyday', E['middle']) if E else None
        L += [f'### One round on second attempts at everyday tasks, {len(T):,} tasks',
              f'The {s["planned"]} everyday tasks that were [done a second time](../repeats/README.md) by another agent, with the same assignment, went through one round with the team as well, so the gain can be read on work that is not a '
              f'first attempt. '
              f'No human effort was needed for {a["free"]:.1f}% of them before the round and {b["free"]:.1f}% after it, mistakes that matter fell from {a["matter"]:.2f} to {b["matter"]:.2f}, and the minutes left for a person from '
              f'{a["left"]:.0f} to {b["left"]:.0f}.' + (f' That is the everyday level itself again ({ev["start"]["free"]:.1f}% to {ev["final"]["free"]:.1f}%), so the gain does not depend on which attempt is revised.' if ev else ''),
              table(['The first try of the second attempt', 'After one round'], (a, b)), gone('second', s, 'the round')]

    if (s := S.get('gdpval')) and s['rows']:
        V = s['versions']; T = [t for x in s['rows'] if all(t := tuple(graded(x, v) for v in V))]
        K = [stat([t[i] for t in T]) for i in range(len(V))]
        wh = collections.Counter(where(x, V) for x in s['rows'] if last(x, V)); ROUND = dict(F2='the second round', F1='the first round only', O='the first try itself, because neither round found anything that had to be put right')
        L += [f'### Two rounds on the AI\'s work for {len(T):,} GDPval requests',
              '[GDPval](https://huggingface.co/datasets/openai/gdpval) is OpenAI\'s set of real requests from experienced professionals, with the professionals\' own work beside them. The AI\'s work on these requests was graded here by the '
              'same rule as everything else ([the numbers](../data/gdpval_grades.csv)), and it went through two rounds with the team as well. Every request went through both rounds, so the three columns are the same pieces of work.',
              table([WHAT[v].capitalize() for v in V], K),
              '**The version that counts** is the last one that was graded: ' + ', '.join(f'for {wh[v]:,} {"requests" if wh[v] != 1 else "request"} {ROUND[v]}' for v in reversed(V) if wh.get(v)) + '.',
              'Only our graders\' numbers are here, under GDPval\'s own task id and occupation. GDPval\'s requests, the files that come with them and the work of the professionals are not in this repository: the request files carry no '
              'licence that would let us republish them.']
    return [b for b in L if b]


def gone(stage, s, what):
    """the tasks of a smaller stage that have no result at all, and those still being revised. A task without a record has either failed for good (the stage's failed/*.jsonl says why) or is still at work"""
    bad = {}
    for f in sorted((Q / stage / 'failed').glob('*.jsonl')) if (Q / stage / 'failed').exists() else []:
        for line in f.read_text().splitlines():
            if line.strip():
                r = json.loads(line); i = str(r.get('id'))
                bad[i] = 'safeguards' in str(r.get('why', '')) or any('flagged' in q.read_text() for q in (Q / stage / 'logs').glob(f'*/go_on.{i}.jsonl'))   # whether the safety filter stopped it, from the one word: the messages name the model and stay out. Where an inspector was stopped, the failure itself says only which step it was, and the task's own ledger shows the stopped calls
    M = sorted((i for i in s['missing'] if i in bad), key=int); o = sorted((i for i in s['missing'] if i not in bad), key=int); k = sum(bad[i] for i in M)
    L = []
    if M: L.append(f'{plural(len(M))} of this stage {"has" if len(M) == 1 else "have"} no result from {what}: '
                   + ('a safety filter stopped a step every time it was tried' if k == len(M) else f'a step failed every time it was tried, a safety filter in {k} of the {len(M)} cases')
                   + f' ({", ".join(M)}).')
    if o: L.append(f'{plural(len(o))} with very long computations {"is" if len(o) == 1 else "are"} still being revised and will follow ({", ".join(o)}).')
    return ' '.join(L)


def page(out, later=None, smalls=None):
    L = ['# What a team of AI reviewers made of the work', '[Front page](../README.md) · [the tasks as a table](../data/factory.csv) · [what the reviewers asked](../data/factory_points.csv) · [the mistakes after each round](../data/factory_mistakes.csv)',
         'After the run was graded, every task was given back to the AI with a team of AI reviewers: the reviewers read the work against the request and wrote down what they found, the AI answered each point and handed in a new version, '
         'and fresh graders then judged that version exactly as they had judged the first try. Demanding assignments went through two such rounds, everyday ones through one. The first try and its grades were never changed, and they are what '
         'the rest of this repository reports. A [smaller test of the same idea on 200 assignments](../fixing-mistakes/README.md) came first, and its page has the design, the prompts and ten rounds on 50 of them.',
         work(out)]
    for stage, s in out.items():
        V, F = s['versions'], figures(s['rows'], s['versions'], stage, s['middle'])
        a, b = F['start'], F['final']; m = F['moved']; row = lambda name, g, K: '| ' + name + ' | ' + ' | '.join(g(x) for x in K) + ' |'
        MEA = (('Assignments', lambda x: f'{x["n"]:,}'), ('No human effort needed', lambda x: f'{x["free"]:.1f}%'), ('Mistakes that matter, per assignment', lambda x: f'{x["matter"]:.2f}'),
               ('Harmless slips', lambda x: f'{x["slips"]:.2f}'), ('Minutes left for a person', lambda x: f'{x["left"]:.0f}'), ('Minutes to read the work', lambda x: f'{x["reading"]:.0f}'))
        L += [f'## {s["level"].capitalize()} assignments',
              f'{a["n"]:,} tasks went through {"two rounds" if len(V) > 2 else "one round"} of review and revision. By the rule used throughout this repository, where no human effort is needed only if the judges '
              f'leave nothing to do and no mistake that matters was confirmed, the share needing no human effort went from **{a["free"]:.0f}% to {b["free"]:.0f}%**. Mistakes that matter fell from {a["matter"]:.2f} '
              f'to {b["matter"]:.2f} per assignment, as far as our graders can find them, harmless slips from {a["slips"]:.2f} to {b["slips"]:.2f}, and the minutes left for a person from {a["left"]:.0f} to '
              f'{b["left"]:.0f}. The work takes longer to '
              f'read afterwards: {b["reading"]:.0f} minutes against {a["reading"]:.0f}.',
              '| | The first try | The version that counts |\n|:---|---:|---:|\n' + '\n'.join(row(name, g, (a, b)) for name, g in MEA),
              f'The gain is not the same thing as every task becoming good: of the {m["n"]:,} tasks, {m["won"]:.1f}% needed human effort at the start and none at the end, while {m["lost"]:.1f}% went the other way. '
              f'The number of mistakes that matter fell in {m["fewer"]:.0f}% of the tasks and rose in {m["more"]:.0f}%.']
        if len(V) == 2:
            L.append('**One round, and how much of it is the reviewers.** In the [earlier test on 200 assignments](../fixing-mistakes/README.md) the same everyday work was also given back to the AI with no reviewers at all, '
                     'only the request and its own files, and that second look did about as well as the team: 63% of those tasks needed no human effort afterwards against 64% with the team. So for this level the gain should not '
                     'be put down to the reviewers alone. A second look of any kind is most of it.')
        if len(V) > 2:
            wh = F['where']; ROUND = dict(F2='the second round', F1='the first round only', O='the first try itself, because neither round found anything that had to be put right')
            L.append('**The version that counts** is the last one that was graded: ' + ', '.join(f'for {wh[v]:,} {"tasks" if wh[v] != 1 else "task"} {ROUND[v]}' for v in reversed(V) if wh.get(v)) + '.')
        if 'sample' in F:
            S = F['sample']; L += [f'### Round by round, on {S["n"]:,} of these tasks',
                                   f'Only the last version of each task was graded, except for one task in {s["middle"]}, drawn by the number of the task, whose middle version was graded as well. The rounds can be compared on those '
                                   f'{S["n"]:,} tasks alone: every other task that has a grade for the middle round has it because the second round changed nothing there, and those are the tasks that were already good, so a column of '
                                   'all the middle grades together would flatter the first round and make the second look worse than it is.',
                                   '| | ' + ' | '.join(WHAT[v].capitalize() for v in V) + ' |\n|:---|' + '---:|' * len(V) + '\n' + '\n'.join(row(name, g, [S[v] for v in V]) for name, g in MEA[1:])]
        if s['drift']:
            d = s['drift']; fr, ma = d['free'], d['matter']
            L.append(f'**How much of this is the graders?** {d["n"]} of the first tries were graded a second time with nothing changed about them, as a control. {fr["first"]:.1f}% of those needed no human '
                     f'effort the first time and {fr["then"]:.1f}% the second (95% interval for the difference: {fr["ci"][0]:.1f} to {fr["ci"][1]:.1f} points), and the mistakes that matter hardly moved '
                     f'({ma["first"]:.2f} against {ma["then"]:.2f}). ' + ('So the graders of the revised versions are if anything a little milder than those of the first tries, which could account for a small part '
                     'of the gain above but not for most of it.' if fr['then'] > fr['first'] else 'So the graders of the revised versions were no milder than those of the first tries, and the gain above does not come from them.'))
        if s['none']:
            L += [f'{plural(len(s["none"]))} of this level {"has" if len(s["none"]) == 1 else "have"} no result from the team at all, and {"is" if len(s["none"]) == 1 else "are"} not in the tables. '
                  'A safety filter stopped a step every time it was tried, so there is nothing to show. The table says which step it was for each of them.',
                  '| Task | What it is | Why there is nothing |\n|:---|:---|:---|\n' + '\n'.join(f'| {i} | {v.get("short", "")} | {v.get("page", "").replace(" So there is no result of the team to show.", "")} |' for i, v in sorted(s['none'].items(), key=lambda kv: int(kv[0])))]
        if s['open_']: L.append(f'{plural(len(s["open_"]))} with very long computations {"is" if len(s["open_"]) == 1 else "are"} still being revised and will follow: {", ".join(str(i) for i in sorted(s["open_"]))}.')
    for stage, (done, planned) in (later or {}).items():
        L.append(f'## {stage.capitalize()} assignments\n\nThe {stage} level is still being revised: {done:,} of {planned:,} tasks are through. Nothing of it is in the tables yet, and it will follow when the level is complete.')
    L += small_page(smalls or {}, out)
    L += ['## What the tables hold',
          '`factory.csv` has one row for each task, with every measure for the first try and after each round. `factory_points.csv` has one row for each point a reviewer made, with the place in the work, what was wrong, whether the AI says it '
          'put it right and what it says it did. `factory_mistakes.csv` has the confirmed mistakes of each version, so what was still wrong after the last round can be read against what was wrong at the start.'
          + (' `factory_small.csv` has the three smaller stages, one row for each graded version of each task; the reviewers\' points and the mistakes themselves are not in the tables for those stages.' if smalls else ''),
          'The graders of the new versions had the same prompts and the same rule as the graders of the first tries, and did not know that a version came from a revision. What the runs cost, how many tokens they took, the names of the models '
          'and of the machines are not in the tables, as everywhere in this repository.']
    (R / 'factory').mkdir(exist_ok=True); (R / 'factory/README.md').write_text('\n\n'.join(L) + '\n')


if __name__ == '__main__':
    all_ = read()
    out = {s: v for s, v in all_.items() if len(v['rows']) == v['planned']}   # a level goes in only when every task of it has been revised and graded
    later = {s: (len(v['rows']), v['planned']) for s, v in all_.items() if s not in out}
    if not out: raise SystemExit(f'factory: no level is complete yet {later}')
    S = small() if out else {}
    n = tables(out) | (small_table(S) if S else {}); page(out, later, S)
    print('factory:', {s: dict(tasks=len(v['rows']), versions=v['versions']) for s, v in out.items()}, n, '; still at work:', later or 'none')
    print('smaller stages:', {s: dict(tasks=len(v['rows']), versions=v['versions'], missing=v['missing']) for s, v in S.items()})
