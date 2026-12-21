"""Of the mistakes that matter which our graders found in the version after round k: how many were already in the first try, and how many did a revision bring in? From the lists of the two agents per task (history.py): a mistake is new if it is not in the first try at all, half new if it is only partly there. Scaled to the graders' count, because a list puts reports of the same mistake together.
usage: old_new_more.py [everyday|demanding ...]   (--json out.json)"""
import json, pathlib, statistics as st, sys
M = pathlib.Path('more'); V = ['O'] + [f'F{k}' for k in range(1, 11)]; A = [a for a in sys.argv[1:] if a in ('everyday', 'demanding')]; OUT = {}
for lv in A or ('everyday', 'demanding'):
    D = M / lv; T = [[0.0, 0.0, 0.0] for _ in V]; n = 0
    for i in json.loads((D / 'order.json').read_text()):
        r = json.loads((D / 'r' / f'{i}.json').read_text()); L = [json.loads(p.read_text()) for a in (1, 2) if (p := D / 'h' / f'{i}.{a}.json').exists()]
        if not L: continue
        n += 1
        for k, v in enumerate(V):
            s = r['versions'][v]['same']; g = r['versions'][s]; c = st.fmean([g['matter']] + ([g['again']['matter']] if 'again' in g else [])); q = []
            for h in L:
                inv = {x: y for y, x in h['letters'].items()}
                for x in h['mistakes']:
                    w = sum(h['reports'][y - 1]['v'] == s and h['reports'][y - 1]['grading'] in ('g3', 'g3b') for y in x['reports'])
                    if w and x['matters']: q += [{'no': 1.0, 'partly': .5, 'yes': 0.0}[x['found_in'][inv['O']]]] * w
            T[k][0] += c; T[k][1] += c * (st.fmean(q) if q else 0); T[k][2] += c if c and not q else 0
    print(f'\n# {lv}: {n} tasks\n| after round | ' + ' | '.join(map(str, range(11))) + ' |'); OUT[lv] = {k: dict(all=t[0] / n, new=t[1] / n, old=(t[0] - t[1]) / n) for k, t in enumerate(T)}
    for t, f in (('mistakes that matter', 'all'), ('already in the first try', 'old'), ('brought in by a revision', 'new')): print(f'| {t} | ' + ' | '.join(f'{OUT[lv][k][f]:.2f}' for k in range(11)) + ' |')
    s = 2 if lv == 'everyday' else 3; m = lambda f, a, b: st.fmean(OUT[lv][k][f] for k in range(a, b + 1)); print(f"round {s}: {OUT[lv][s]['new'] / OUT[lv][s]['all']:.0%} new; rounds 4 to 6: {m('new', 4, 6) / m('all', 4, 6):.0%}; rounds 8 to 10: {m('new', 8, 10) / m('all', 8, 10):.0%} new ({m('old', 8, 10):.2f} old, {m('new', 8, 10):.2f} new per task); counted but not on a list: {sum(t[2] for t in T):.1f}")
if '--json' in sys.argv: pathlib.Path(sys.argv[sys.argv.index('--json') + 1]).write_text(json.dumps(OUT, indent=1))
