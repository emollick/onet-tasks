"""An independent recount of the second layer (what a team of AIs made of the work): every number of a task's last version, worked out again from the reviewers', graders' and comparers' original answers in the factory's archives, without any code of the run, of the factory or of the site.
usage: team.py raw [e|h] [workers]        reads /mnt/shared/factory/<level>/t/*.tar.zst, writes team_raw_<k>.jsonl (goes on where it stopped, and reads again what has changed)
       team.py all <site folder> [e|h]    compares with data/team.json, data/team.csv and the sums behind the findings, and prints what differs
The hours for a person and the first tries come from recount.py (its raw_<k>.jsonl must be up to date)."""
import csv, hashlib, io, json, multiprocessing as mp, os, pathlib, re, statistics as st, subprocess, sys, tarfile
P = pathlib.Path('/mnt/shared/factory'); HERE = pathlib.Path('/home/study/recount'); NAME = dict(e='everyday', h='demanding'); sys.path.insert(0, str(HERE))
WANT = re.compile(r'^(O|F\d)/(review_(right|use)|points|answers|run|g3b?/(c|i1|i2|j[123]|t[123]|f[123]))\.json$|^cmp/trace_F\d\.json$|^first/rec\.json$')


def read(a):
    k, i = a; f = P / NAME[k] / 't' / f'{i}.tar.zst'; got = {}; sub = {}
    try:
        p = subprocess.Popen(['zstd', '-dc', str(f)], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        with tarfile.open(fileobj=p.stdout, mode='r|') as t:
            for m in t:
                n = m.name.split('/', 1)[1] if '/' in m.name else ''
                if not m.isfile(): continue
                if WANT.match(n): got[n] = json.loads(t.extractfile(m).read())
                elif (x := re.match(r'^(O|F\d)/sub/(.+)$', n)): sub.setdefault(x[1], {})[x[2]] = hashlib.sha1(t.extractfile(m).read()).hexdigest()[:12]
        p.wait()
    except Exception as e: return dict(id=i, k=k, err=repr(e)[:200])
    J = got.get; V = sorted(v for v in sub if v != 'O'); last = V[-1] if V else 'O'; out = dict(id=i, k=k, at=f.stat().st_mtime, made=V, last=last)
    # which round found something that had to be put right, and how long the AIs took
    R = {}; secs = 0
    for v in ['O', *V]:
        rv = [J(f'{v}/review_{w}.json') for w in ('right', 'use')]; R[v] = [None if x is None else [bool(q['must']) for q in x['points']] for x in rv]; secs += max([x.get('secs') or 0 for x in rv if x], default=0) if v != 'F2' or any(rv) else 0
        if v != 'O': secs += (J(f'{v}/run.json') or {}).get('secs') or 0
    out.update(reviews=R, secs=secs, changed={v: sub[v] != sub.get(dict(F1='O', F2='F1', F3='F2')[v]) for v in V}, done={v: [x['done'] for x in (J(f'{v}/answers.json') or [])] for v in V})
    if last != 'O':
        g = f'{last}/g3/'; c = J(g + 'c.json'); T = [J(g + f't{n}.json') for n in (1, 2, 3)]; F = [J(g + f'f{n}.json') for n in (1, 2, 3)]; B = [J(g + f'j{n}.json') for n in (1, 2, 3)]
        out.update(mistakes=c and [[x['what'], bool(x['matters'])] for x in c['mistakes']], time=[t and [t['left'], [x['minutes'] for x in t['todo']], t['reading']] for t in T], fix=[x and sum(y['minutes'] for y in x['fixes']) for x in F], better=[b and b['better'] for b in B], trace=J(f'cmp/trace_{last}.json'))
    g = 'O/g3b/'; c = J(g + 'c.json'); T = [J(g + f't{n}.json') for n in (1, 2, 3)]; F = [J(g + f'f{n}.json') for n in (1, 2, 3)]  # the control: one first try in 35 was graded once more by the factory's graders
    out['again'] = c and dict(mistakes=[[x['what'], bool(x['matters'])] for x in c['mistakes']], time=[t and [t['left'], [x['minutes'] for x in t['todo']], t['reading']] for t in T], fix=[x and sum(y['minutes'] for y in x['fixes']) for x in F])
    fr = J('first/rec.json'); out['first'] = fr and [[x[0] if isinstance(x, list) else x['what'], bool(x[1] if isinstance(x, list) else x['matters'])] for x in fr['mistakes']]
    return out


def raw(k, n):
    out = HERE / f'team_raw_{k}.jsonl'; had = {}
    if out.exists():
        for r in map(json.loads, out.read_text().splitlines()): had[r['id']] = r
    late = json.loads((P / 'apart.json').read_text()).get('open', {}).get(NAME[k], [])  # the level was closed without them
    now = {e.name.split('.')[0]: e.stat().st_mtime for e in os.scandir(P / NAME[k] / 't') if e.name[0].isdigit() and e.name.endswith('.tar.zst') and int(e.name.split('.')[0]) not in late}; ids = [i for i in now if had.get(i, {}).get('at') != now[i] or 'again' not in had[i] and 'err' not in had[i]]; print(k, len(now), 'archives,', len(ids), 'to read', flush=True)
    with mp.Pool(n) as pool:
        for c, r in enumerate(pool.imap_unordered(read, [(k, i) for i in ids], chunksize=4), 1):
            had[r['id']] = r
            if c % 250 == 0: print(k, c, flush=True)
    out.write_text('\n'.join(json.dumps(r, ensure_ascii=False) for i, r in had.items() if i in now) + '\n'); print(k, 'done', flush=True)


def control(k, H, on):
    """-> [id, the first try's minutes, its minutes when it was graded again, its mistakes that matter, and those found again]"""
    C = []
    for r in map(json.loads, (HERE / f'team_raw_{k}.jsonl').read_text().splitlines()):
        i, a = r['id'], r.get('again')
        if str(i) not in on: continue  # finished after the site was built
        if not a or i not in H: continue
        h = H[i]['hours']; n = sum(m for t, m in a['mistakes'])
        if not all(a['time']): print('  control', i, 'has no time'); continue
        left = sorted(0 if v[0] == 'nothing' else 60 * h if v[0] == 'start again' else min(60 * h, sum(v[1])) for v in a['time'])[1]
        if left == 0 and n:
            if any(x is None for x in a['fix']): print('  control', i, 'has no minutes for a confirmed mistake'); continue
            left = sorted(min(60 * h, x) for x in a['fix'])[1]
        C.append([i, H[i]['left'], left, H[i]['matter'], n])
    return C


def rows(k, H):
    """H: {id: hours for a person from scratch, the first try's numbers} from recount.py"""
    R = {}
    for r in map(json.loads, (HERE / f'team_raw_{k}.jsonl').read_text().splitlines()):
        i = r['id']
        if r.get('err') or i not in H: R[i] = dict(err=r.get('err') or 'no hours'); continue
        # the factory's own rule: a round is worked only if a reviewer said that something must be put right
        must = {v: any(any(x or []) for x in R_) for v, R_ in r['reviews'].items()}; chain = ['O'] + [v for v in ('F1', 'F2', 'F3') if v in r['made']]; bad = [v for v, w in zip(chain, chain[1:]) if not must[v]]; h = H[i]['hours']; o = dict(rounds=len(r['made']), secs=r['secs'], bad=bad, unchanged=[v for v, c in r['changed'].items() if not c])
        if r['last'] == 'O': R[i] = dict(o, stay=1, matter=H[i]['matter'], slips=H[i]['slips'], left=H[i]['left'], none=H[i]['none'], reading=H[i]['reading'], better=H[i]['better'], fate=[0, 0, H[i]['matter'], 0], source=[H[i]['matter'], 0, 0, 0]); continue
        if not r['mistakes'] and r['mistakes'] != []: R[i] = dict(err='no ruling'); continue
        if not all(r['time']): R[i] = dict(err='no time'); continue
        B = [t for t, m in r['mistakes'] if m]; cost = lambda v: 0 if v[0] == 'nothing' else 60 * h if v[0] == 'start again' else min(60 * h, sum(v[1])); left = sorted(map(cost, r['time']))[1]; how = 'judges'
        if left == 0 and B:
            if not all(x is not None for x in r['fix']): R[i] = dict(err='no minutes for a confirmed mistake'); continue
            left = sorted(min(60 * h, x) for x in r['fix'])[1]; how = 'fix'
        # what became of the mistakes: the comparer laid both versions side by side. For each of the first try's mistakes that matter, the worst of what it says
        t = r['trace']; fate = source = None
        if t:
            L = dict(no=0, partly=1, yes=2); o1, o2 = ('A', 'B') if t['A'] == 'O' else ('B', 'A'); F, N = {}, {}; mine = 'first' if any(q['of'] == 'first' for q in t['reports']) else 'O'  # how the comparer's list names the mistakes of the first try
            for m in t['mistakes']:
                a, b = L[m[o1]], L[m[o2]]; rep = [t['reports'][n - 1] for n in m['reports']]
                for q in rep:
                    if q['of'] == mine and a: F[q['k']] = max(F.get(q['k'], 0), 0 if b == 0 else 1 if b < a else 2 if b == a else 3)
                    if q['of'] == 'new' and b: N[q['k']] = max(N.get(q['k'], 0), 1 if a == 0 else 2 if b > a else 0 if any(x['of'] == mine for x in rep) else 3)
            fate = [sum(1 for n, (w, m) in enumerate(r['first']) if m and F.get(n) == v) for v in range(4)]; source = [sum(1 for n, (w, m) in enumerate(r['mistakes']) if m and N.get(n) == v) for v in range(4)]
        R[i] = dict(o, stay=0, matter=len(B), slips=len(r['mistakes']) - len(B), left=left, none=sum(v[0] == 'nothing' for v in r['time']), reading=sorted(v[2] for v in r['time'])[1], better=sorted(r['better'])[1] if all(x is not None for x in r['better']) else None, fate=fate, source=source, how=how)
    return R


def compare(site, ks):
    import recount
    D = pathlib.Path(site) / 'data'; T = json.load(open(D / 'team.json')); RES = json.load(open(D / 'results.json')); CSV = {}
    if (D / 'team.csv').exists():
        for x in csv.DictReader(open(D / 'team.csv', encoding='utf-8-sig')): CSV[dict(everyday='e', demanding='h')[x['level']], x['onet_task_id']] = x
    for k in ks:
        H = {i: r for i, r in recount.rows(k).items() if 'err' not in r}; R = rows(k, H); L = T[k]; bad = {}; n = 0; put = lambda w, x: bad.setdefault(w, []).append(x)
        print(f'\n{k}: {len(L)} on the map for the team, {len(R)} counted again; without a recount:', [i for i in L if i not in R][:8], {i: R[i]['err'] for i in L if i in R and 'err' in R[i]}, '| not on the map:', [i for i in R if i not in L][:12])
        for i, c in L.items():
            r = R.get(i)
            if not r or 'err' in r: continue
            n += 1; one = RES[k].get(i)
            if r['bad']: put('a round was worked although nobody asked for it', (i, r['bad']))
            if r['unchanged']: put('a revision left all files as they were', (i, r['unchanged']))
            if c[1] is None:
                if not r['stay']: put('stayed on the map, not here', i)
            else:
                for name, a, b in (('matter', c[1], r['matter']), ('better', c[2], r['better']), ('left', c[3], r['left']), ('none', c[4], r['none']), ('reading', c[5], r['reading']), ('slips', c[6], r['slips'])):
                    if b is None or abs(a - b) > (.51 if name in ('better', 'reading') else .051): put(name, (i, a, b))
            if abs(c[7] - r['secs'] / 60) > .08: put('minutes of the AIs', (i, c[7], round(r['secs'] / 60, 2)))
            if c[8] != r['rounds']: put('rounds', (i, c[8], r['rounds']))
            x = CSV.get((k, i))
            if CSV and not x: put('not in team.csv', i)
            if x:
                for col, v in (('minutes_left_first_try', one[8]), ('minutes_left_team', r['left']), ('mistakes_that_matter_first_try', one[0]), ('mistakes_that_matter_team', r['matter']), ('harmless_slips_team', r['slips']), ('rounds_that_changed_the_work', r['rounds'])):
                    if abs(float(x[col]) - v) > .06: put('csv ' + col, (i, x[col], v))
                if x['no_human_effort_needed_team'] != ('yes' if r['left'] == 0 else 'no'): put('csv no effort', (i, x['no_human_effort_needed_team'], r['left']))
                if r['fate'] is not None:
                    a = [int(x['first_mistakes_' + w]) for w in ('put_right', 'put_right_in_part', 'still_there', 'worse')]; b = [int(x['last_mistakes_' + w]) for w in ('there_before', 'new', 'worse_than_before', 'there_before_but_not_found')]
                    if a != r['fate']: put('csv what became of the mistakes', (i, a, r['fate']))
                    if b != r['source']: put('csv where the last mistakes come from', (i, b, r['source']))
        for w, v in bad.items(): print('  differs:', w, len(v), v[:10])
        if not bad: print(f'  nothing differs in {n} tasks')
        G = [(R[i], RES[k][i]) for i in L if i in R and 'err' not in R[i] and i in RES[k]]; m = len(G) or 1; pc = lambda f: f'{100 * sum(map(f, G)) / m:.2f}%'; mean = lambda f: sum(map(f, G)) / m
        print(f"  {m} tasks: no effort {pc(lambda g: g[1][8] == 0)} after one try, {pc(lambda g: g[0]['left'] == 0)} for the team; left {mean(lambda g: g[1][8]):.2f} and {mean(lambda g: g[0]['left']):.2f} min; mistakes {mean(lambda g: g[1][0]):.3f} and {mean(lambda g: g[0]['matter']):.3f}; less left {pc(lambda g: g[0]['left'] < g[1][8] - .05)}, more {pc(lambda g: g[0]['left'] > g[1][8] + .05)}; stayed {sum(g[0]['stay'] for g in G)}; minutes by the third question {sum(g[0].get('how') == 'fix' for g in G)}")
        C = control(k, H, L); c = len(C) or 1; own = [len(C), *[round(sum(x[j] == 0 for x in C) / c, 4) for j in (1, 2)]]; web = (T.get('check') or {}).get(k)
        print(f'  control: {own[0]} first tries graded once more, no effort {100 * own[1]:.2f}% and then {100 * own[2]:.2f}%, left {sum(x[1] for x in C) / c:.2f} and {sum(x[2] for x in C) / c:.2f} min, mistakes {sum(x[3] for x in C) / c:.3f} and {sum(x[4] for x in C) / c:.3f} | on the site', web, '' if not web else 'SAME' if web == own else 'DIFFERENT')
        S = (T.get('sum') or {}).get(k); fate = [sum(g[0]['fate'][v] for g in G if g[0]['fate']) for v in range(4)]; source = [sum(g[0]['source'][v] for g in G if g[0]['source']) for v in range(4)]
        print('  what became of the first mistakes', fate, 'where the last ones come from', source, '| on the site', S, '' if not S else 'SAME' if [*S['m'], *S['x'], S['stay']] == [*fate, *source, sum(g[0]['stay'] for g in G)] else 'DIFFERENT')


if __name__ == '__main__':
    if sys.argv[1] == 'raw':
        os.nice(10)
        for k in (sys.argv[2] if len(sys.argv) > 2 else 'h'): raw(k, int(sys.argv[3]) if len(sys.argv) > 3 else 3)
    else: compare(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else 'h')
