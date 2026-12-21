"""Does our own checker turn down reports on the AI's work more readily than reports on the professionals', set against the neutral judge on the same reports?
usage: OUTSIDE_HOME=/mnt/shared/outside/gdp_pairs partial.py      prints the counts of the reports of a mistake that matters, for the outside inspectors and for ours. Nothing is written. Intervals: requests drawn again 10,000 times"""
import json, math, os, pathlib, random
H = pathlib.Path(os.environ.get('OUTSIDE_HOME', '/mnt/shared/outside/gdp_pairs')); U = json.loads((H / 'neutral/plan.json').read_text())['units']; look = lambda f: json.loads(f.read_text()) if f.exists() else None
T = list(dict.fromkeys(u['task'] for u in U)); N = {}
for u in U:
    v = u['variants'][0]; L = look(H / 'neutral/reports' / u['set'] / f"{u['task']}.json")['reports']
    if not L: N[u['task'], v] = {k: [0] * 5 for k in ('outside', 'ours')}; continue
    c = look(H / 'neutral/answers' / u['referee'] / u['set'] / str(u['task']) / v / 'referee/c.json'); q = look(H / 'pooled' / u['set'] / str(u['task']) / 'c.json'); a = {r['n']: r['real'] for r in c['rulings']}; b = {r['n']: r['real'] for r in q['rulings']}; o = {}
    for who in ('outside', 'ours'):
        R = [(a[k], b[k]) for k, r in enumerate(L, 1) if r['matters'] and (r['by'] == 'ours') == (who == 'ours')]; o[who] = [len(R), sum(not x for x, _ in R), sum(not y for _, y in R), sum(x and not y for x, y in R), sum(y and not x for x, y in R)]
    N[u['task'], v] = o
lo = lambda k, n: math.log((k + .5) / (n - k + .5)); rnd = random.Random(11)
for who in ('outside', 'ours'):
    S = lambda V, v: [sum(N[t, v][who][j] for t in V) for j in range(5)]
    def stat(V):
        A, B = S(V, 'real'), S(V, 'human'); return [(lo(A[2], A[0]) - lo(A[1], A[0])) - (lo(B[2], B[0]) - lo(B[1], B[0])), A[3] / max(1, A[0] - A[1]) - B[3] / max(1, B[0] - B[1]), (A[3] - A[4] - B[3] + B[4]) / len(V)]
    for n, v in (('AI', 'real'), ('professionals', 'human')): x = S(T, v); print(f"{who:8}{n:14} reports {x[0]}, turned down by the neutral judge {x[1]} ({100*x[1]/x[0]:.1f}%), by our checker {x[2]} ({100*x[2]/x[0]:.1f}%), only by ours {x[3]}, only by the neutral judge {x[4]}")
    e = stat(T); B = [stat([rnd.choice(T) for _ in T]) for _ in range(10000)]; ci = [sorted(b[j] for b in B) for j in range(3)]; q = lambda j, f=lambda x: x: f"{f(e[j]):.2f} ({f(ci[j][249]):.2f} to {f(ci[j][9749]):.2f})"
    print('   times as ready on the AI as on the professionals, beyond the neutral judge (ratio of odds ratios):', q(0, math.exp)); print('   of what the neutral judge upholds, our checker turns down more on the AI by (share):', q(1)); print('   per piece, net turned down beyond the neutral judge, AI less professionals:', q(2))
