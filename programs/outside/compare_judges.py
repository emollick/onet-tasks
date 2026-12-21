"""Can a cheap judge stand in for a strong one? Compares judges that answered the quick questions (way "time": hours from scratch, what is left to do with our list of mistakes) on the same pieces. Spends nothing.
usage: compare_judges.py [--strong sol,hydrogen,kimi,neon] [--cheap terra,ember,deepseek] [--plans cheap,neon]      writes tables to the screen; the pieces are those of the named plans"""
import argparse, collections, itertools, json, math, os, pathlib, statistics as st, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import pieces as P, report as R
HOME = R.HOME; STRONG, CHEAP = [], []
kind = lambda p: {'everyday': 'everyday tasks', 'demanding': 'demanding tasks'}.get(p.split('/')[0]) or ("professionals' work" if p.endswith('/human') else 'AI work on GDPval tasks'); task = lambda p: p.rsplit('/', 1)[0]
KINDS = ('all', 'everyday tasks', 'AI work on GDPval tasks', "professionals' work", 'demanding tasks')


def vote(j, p):
    d = HOME / 'votes' / j; t, h = R.look(d / p / 'time/t1.json'), R.look(d / task(p) / 'a/hours/h1.json')
    if not t or not h: return None
    m = P.T.minutes(t, h['hours']); a, b = t.get('made') or {}, h.get('made') or {}
    return dict(none=float(t['left'] == 'nothing'), again=float(t['left'] == 'start again'), minutes=m, small=float(m <= 30), hours=h['hours'], saved=1 - m / (h['hours'] * 60), todo=len(t['todo']), cost=a.get('cost') or 0, hours_cost=b.get('cost') or 0, turns=a.get('turns') or 0, pictures=a.get('images') or 0, seconds=a.get('secs') or t.get('secs') or 0)


def ours(p):
    q = P.Piece(p); t = q.times()
    if len(t.get('left', [])) < 3: return None
    h = st.median(x['hours'] for x in t['hours']); L = [(x['left'] == 'nothing', P.T.minutes(x, h)) for x in t['left']]; return dict(none=st.mean(float(a) for a, _ in L), small=st.mean(float(m <= 30) for _, m in L), saved=st.mean(1 - m / h / 60 for _, m in L), hours=h)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument('--strong', default='sol,hydrogen,kimi,neon'); ap.add_argument('--cheap', default='terra,ember,deepseek'); ap.add_argument('--plans', default='cheap,neon'); a = ap.parse_args(); S, C = a.strong.split(','), a.cheap.split(',')
    N = sorted({f"{u['set']}/{u['task']}/{v}" for n in a.plans.split(',') for u in json.loads((HOME / 'plans' / f'{n}.json').read_text())['units'] for v in u['variants']}); D = collections.defaultdict(dict)
    J = [(j, p) for j in S + C for p in N]
    for (j, p), v in zip(J, R.many(lambda x: vote(*x), J)):
        if v: D[p][j] = v
    O = {p: v for p, v in zip(N, R.many(ours, N)) if v}; row = lambda *x: print('| ' + ' | '.join(map(str, x)) + ' |')
    def head(*x): print(); row(*x); print('|' + '---|' * len(x))
    iv = lambda f, by: (lambda b: f'{b[0]:+.0f} to {b[1]:+.0f}' if b else '')(R.boot(f, sorted(by)))
    print(f'{sum(map(len, D.values()))} judgments on {len(N)} pieces: ' + ', '.join(f'{j} {sum(j in v for v in D.values())}' for j in S + C))
    print('\n### Each judge against the strong judges on the same pieces\nThe strong side is the average of the strong judges that had the piece, the judge itself left out. Differences in percentage points, with 95% intervals.')
    head('Judge', 'On', 'Pieces', 'No effort needed', 'Strong judges', 'Difference', 'At most half an hour', 'Strong judges', 'Difference', 'Time saved', 'Strong judges', 'Difference', 'Rank agreement', 'Hours from scratch, in percent of the strong judges')
    for j in C + S + ['ours']:
        for k in KINDS:
            Q = [p for p in N if (p in O if j == 'ours' else j in D[p]) and any(s in D[p] and s != j for s in S) and k in ('all', kind(p))]
            if len(Q) < 5: continue
            me = {p: O[p] if j == 'ours' else D[p][j] for p in Q}; ref = {p: {x: st.mean(D[p][s][x] for s in S if s in D[p] and s != j) for x in ('none', 'small', 'saved', 'hours')} for p in Q}; by = collections.defaultdict(list); L = []
            for p in Q: by[task(p)].append(p)
            for x in ('none', 'small', 'saved'): f = lambda T, x=x: 100 * float(np.mean([me[p][x] - ref[p][x] for t in T for p in by[t]])); L += [f'{100 * st.mean(me[p][x] for p in Q):.0f}%', f'{100 * st.mean(ref[p][x] for p in Q):.0f}%', f'{f(list(by)):+.0f} ({iv(f, by)})']
            row(j if j != 'ours' else 'our own judges', k, len(Q), *L, R.spearman([me[p]['saved'] for p in Q], [ref[p]['saved'] for p in Q]), f"{100 * math.exp(st.mean(math.log(me[p]['hours'] / ref[p]['hours']) for p in Q)):.0f}%")
    print('\n### Two judges on the same piece\nIf a cheap and a strong judge agree as often as two strong ones do, the cheap one can stand in.')
    head('Pair', 'On', 'Pairs', 'Agree on "no effort needed"', 'Interval', 'Agree on "at most half an hour"', 'Apart on time saved', 'Hours differ by a factor of')
    for k in KINDS:
        for name, A, B in [('two strong judges', S, S), *((f'{c} and a strong one', [c], S) for c in C), ('two different cheap ones', C, C), *((f'{x} and {y}', [x], [y]) for x, y in itertools.combinations(C, 2))]:
            by = collections.defaultdict(list)
            for p in N:
                if k in ('all', kind(p)): by[task(p)] += [(float(D[p][x]['none'] == D[p][y]['none']), float(D[p][x]['small'] == D[p][y]['small']), abs(D[p][x]['saved'] - D[p][y]['saved']), abs(math.log(D[p][x]['hours'] / D[p][y]['hours']))) for x, y in sorted({tuple(sorted((x, y))) for x in A for y in B if x != y and x in D[p] and y in D[p]})]
            by = {t: v for t, v in by.items() if v}; n = sum(map(len, by.values()))
            if n < 8: continue
            f = lambda i: lambda T: 100 * float(np.mean([x[i] for t in T for x in by[t]])); b = R.boot(f(0), sorted(by)); row(name, k, n, f'{f(0)(list(by)):.0f}%', f'{b[0]:.0f}% to {b[1]:.0f}%' if b else '', f'{f(1)(list(by)):.0f}%', f'{f(2)(list(by)):.0f} points', f'{math.exp(f(3)(list(by)) / 100):.2f}')
    print('\n### Cost and care\nThe cost of one judgment holds the question about the hours (asked once for both works on a GDPval request).')
    head('Judge', 'On', 'Pieces', 'Cost of one judgment', 'Middle', 'Steps', 'Pictures looked at', 'Things to do, where some are left', 'Middle minutes left, where some are', 'Start again')
    for j in C + S:
        for k in KINDS[1:]:
            Q = [(p, D[p][j]) for p in N if j in D[p] and kind(p) == k]; share = lambda p: 2 if p.startswith('gdp/') else 1
            if Q: c = [v['cost'] + v['hours_cost'] / share(p) for p, v in Q]; some = [v for _, v in Q if not v['none'] and not v['again']]; row(j, k, len(Q), f'${st.mean(c):.3f}', f'${st.median(c):.3f}', f"{st.mean(v['turns'] for _, v in Q):.0f}", f"{st.mean(v['pictures'] for _, v in Q):.0f}", f"{st.mean(v['todo'] for v in some):.1f}" if some else '', f"{st.median(v['minutes'] for v in some):.0f}" if some else '', f"{100 * st.mean(v['again'] for _, v in Q):.0f}%")


if __name__ == '__main__': main()
