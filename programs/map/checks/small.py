"""The two small stages of the factory, counted again from the graders' original answers in its archives, without any code of the run, of the factory or of the site.
look: on demanding tasks the AI went over its first try once more by itself (version A). Beside it the first try and the team's last version of the same tasks, and the team's work after one round (F1) on those that the factory's coin had picked to be graded at that point.
gdpval: the AI's work on the requests of real professionals, after two rounds of review.
usage: small.py raw [workers]                                    reads the archives, writes small_raw.jsonl (reads again what has changed)
       small.py all <site folder> [<findings as text> <method as text>]     compares with data/findings.json and with the sentences on the pages
Needs raw_h.jsonl and team_raw_h.jsonl of today (recount.py raw, team.py raw h)."""
import hashlib, json, math, multiprocessing as mp, os, pathlib, re, subprocess, sys, tarfile
P = pathlib.Path('/mnt/shared/factory'); HERE = pathlib.Path('/home/study/recount'); OUT = HERE / 'small_raw.jsonl'; sys.path.insert(0, str(HERE))
WANT = re.compile(r'^(O|A|F\d)/g3/(c|t[123]|f[123])\.json$|^a/hours/[123]\.json$')


def read(a):
    s, i = a; f = P / s / 't' / f'{i}.tar.zst'; got = {}; subs = set()
    try:
        p = subprocess.Popen(['zstd', '-dc', str(f)], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        with tarfile.open(fileobj=p.stdout, mode='r|') as t:
            for m in t:
                n = m.name.split('/', 1)[1] if '/' in m.name else ''
                if m.isfile() and WANT.match(n): got[n] = json.loads(t.extractfile(m).read())
                elif m.isfile() and (x := re.match(r'^(O|A|F\d)/sub/', n)): subs.add(x[1])
        p.wait()
    except Exception as e: return dict(s=s, id=i, err=repr(e)[:200])
    J = got.get; o = dict(s=s, id=i, at=f.stat().st_mtime, made=sorted(subs), hours=[(J(f'a/hours/{n}.json') or {}).get('hours') for n in (1, 2, 3)], v={})
    for v in subs:
        c = J(f'{v}/g3/c.json'); T = [J(f'{v}/g3/t{n}.json') for n in (1, 2, 3)]; F = [J(f'{v}/g3/f{n}.json') for n in (1, 2, 3)]
        if c: o['v'][v] = dict(matter=sum(bool(x['matters']) for x in c['mistakes']), time=[t and [t['left'], [x['minutes'] for x in t['todo']]] for t in T], fix=[x and [y['minutes'] for y in x['fixes']] for x in F])
    return o


def left(g, h):
    """minutes of a person's time: the middle of three judges, and where that is nothing although a mistake that matters was confirmed, the middle of three who say how long it takes to put it right"""
    cost = lambda t: 0 if t[0] == 'nothing' else 60 * h if t[0] == 'start again' else min(60 * h, sum(t[1])); m = sorted(map(cost, g['time']))[1]
    return sorted(min(60 * h, sum(x)) for x in g['fix'])[1] if m == 0 and g['matter'] else m


picked = lambda i: int(hashlib.sha1(f'middle:demanding:{i}'.encode()).hexdigest(), 16) % 5 == 0  # the factory's plan: one in five, by a coin that depends on nothing but the number of the task


def raw(n):
    had = {(r['s'], r['id']): r for r in map(json.loads, OUT.read_text().splitlines())} if OUT.exists() else {}; want = [(s, e.name.split('.')[0]) for s in ('look', 'gdpval') for e in os.scandir(P / s / 't') if e.name[0].isdigit() and e.name.endswith('.tar.zst')]
    want += [('demanding', i) for s, i in want if s == 'look' and picked(i) and (P / 'demanding/t' / f'{i}.tar.zst').exists()]; todo = [a for a in want if had.get(a, {}).get('at') != (P / a[0] / 't' / f'{a[1]}.tar.zst').stat().st_mtime]; print(len(want), 'archives,', len(todo), 'to read', flush=True)
    with mp.Pool(n) as pool:
        for r in pool.imap_unordered(read, todo, chunksize=2): had[r['s'], r['id']] = r
    OUT.write_text('\n'.join(json.dumps(had[a]) for a in want) + '\n'); print('done; cannot be read:', [(r['s'], r['id'], r['err']) for r in had.values() if r.get('err')][:5])


def compare(site, *texts):
    import recount, team
    X = {(r['s'], r['id']): r for r in map(json.loads, OUT.read_text().splitlines())}; D = json.load(open(pathlib.Path(site) / 'data/findings.json')); H = {i: r for i, r in recount.rows('h').items() if 'err' not in r}; T = team.rows('h', H); up = lambda x, d=0: f'{math.floor(x * 10 ** d + .5 + 1e-9) / 10 ** d:,.{d}f}'; mean = lambda L: sum(L) / len(L); bad = 0
    def same(name, a, b):
        nonlocal bad; ok = all(abs(x - y) < .00011 for x, y in zip(a, b)) and len(a) == len(b); bad += not ok; print(f'  {name}: counted {[round(x, 4) for x in a]}, on the site {b}: {"SAME" if ok else "DIFFERENT"}')
    # the AI by itself
    L = [r for (s, i), r in X.items() if s == 'look' and i in H and i in T and 'err' not in T[i]]; print(len(L), 'of', sum(s == 'look' for s, i in X), 'tasks of the stage look can be counted')
    O = [(H[r['id']]['left'], H[r['id']]['matter']) for r in L]; A = [(left(r['v']['A'], H[r['id']]['hours']), r['v']['A']['matter']) if 'A' in r['v'] else o for r, o in zip(L, O)]; Z = [(T[r['id']]['left'], T[r['id']]['matter']) for r in L]; q = D['team'].get('look') or {}; print('  left as it was by the AI itself:', sum('A' not in r['v'] for r in L), '| the first try differs from the archive in', sum('O' in r['v'] and None not in r['v']['O']['time'] and abs(left(r['v']['O'], H[r['id']]['hours']) - o[0]) > .06 if not (r['v'].get('O') and r['v']['O']['matter'] and None in r['v']['O']['fix']) else 0 for r, o in zip(L, O)))
    f = lambda V: mean([v[0] == 0 for v in V]); free = [f(V) for V in (O, A, Z)]; m = [mean([v[1] for v in V]) for V in (O, A, Z)]; same('how many', [len(L)], [q.get('n')]); same('no human effort', free, q.get('free', [])); same('minutes left', [mean([v[0] for v in V]) for V in (O, A, Z)], q.get('t', [])); same('mistakes that matter', m, q.get('m', []))
    # one look against one round
    C = [(o, a, r['id']) for r, o, a in zip(L, O, A) if picked(r['id'])]; R1 = []
    for o, a, i in C: x = X['demanding', i]; R1.append((left(x['v']['F1'], H[i]['hours']), x['v']['F1']['matter']) if 'F1' in x['v'] else o if 'F1' not in x['made'] else (None, None))
    print('  without grades after one round although picked:', [c[2] for c, r in zip(C, R1) if r[0] is None]); q1 = q.get('one') or {}; V3 = ([c[0] for c in C], [c[1] for c in C], R1); m1 = [mean([v[1] for v in V]) for V in V3]; same('picked for the first round', [len(C)], [q1.get('n')]); same('no human effort', [f(V) for V in V3], q1.get('free', [])); same('mistakes that matter', m1, q1.get('m', []))
    # the requests of professionals
    G = [r for (s, i), r in X.items() if s == 'gdpval']; B = []
    for r in G: h = sorted(r['hours'])[1]; g = r['v'][max(r['v'], key=lambda v: 'OF'.index(v[0]) * 10 + int(v[1:] or 0))]; B.append((left(g, h), g['matter'], h))
    b = next((b for b in D['bars'] if b['k'].startswith('A team of AIs, the same requests')), None); band = lambda v: 5 if v < .05 else 4 if v < 15.5 else 3 if v < 45.5 else 2 if v < 120.5 else 1; lv = [0] * 6
    for v in B: lv[band(v[0])] += 1
    if b: same('requests of professionals: how many', [len(B)], [b['n']]); same('by minutes left', lv, b['lv']['t']); same('minutes and mistakes', [mean([v[0] for v in B]), mean([v[1] for v in B])], [b['av']['t'], b['av']['m']])
    else: bad += 1; print('  no bar for the professionals\' requests on the site')
    if texts:
        TX = [re.sub(r'\s+', ' ', open(t, encoding='utf-8').read().replace(' ', ' ')) for t in texts]; pc = lambda x: up(100 * x) + '%'
        for page, s in ((0, f'On {len(L)} of the demanding tasks the AI also went over its first try once more by itself. That raised the share that needs no human effort from {pc(free[0])} to {pc(free[1])}, and two rounds of review raised it to {pc(free[2])}.'), (0, f'the work on {len(C)} of these tasks, drawn at random, was also graded after the first round. Our testers then found {pc(1 - m1[2] / m1[0])} fewer mistakes that matter than in the first try, against {pc(1 - m1[1] / m1[0])} fewer after another look by the AI itself.'), (0, f'After two rounds of review by other AIs, {pc(lv[5] / len(B))} needed none, and {up(mean([v[0] for v in B]))} minutes were left.'), (1, f'On {len(L)} of the demanding tasks, drawn at random, the AI also went over its first try once more by itself'), (1, f'For {len(C)} of these, again drawn at random, they judged the work after the first round of review too'), (1, f'The AI’s work on {len(B)} requests from the GDPval study went through two rounds of review in the same way')):
            ok = s in TX[page]; bad += not ok; print('  on the page:' if ok else '  NOT ON THE PAGE:', s)
    print(f'{bad} differ')


if __name__ == '__main__': raw(int(sys.argv[2]) if len(sys.argv) > 2 else 3) if sys.argv[1] == 'raw' else compare(*sys.argv[2:])
