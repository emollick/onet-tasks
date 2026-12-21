"""How many mistakes that matter are really in a version? Two groups look at every version without knowing of each other: the graders (two inspectors and a checker) and the two reviewers of the next round (and the checker). history.py says which of their findings are the same mistake. From the overlap follows an estimate of the number in the work (Lincoln-Petersen, summed over the pieces). It is too low where some mistakes are hard to find for both. usage: stock.py <more>/<level>   [--serious: only mistakes with real or serious harm]"""
import json, pathlib, statistics as st, sys, random
D = pathlib.Path(sys.argv[1]); SER = '--serious' in sys.argv; V = ['O'] + [f'F{k}' for k in range(1, 11)]; X = {}
for f in sorted((D / 'h').glob('[0-9]*.json')):
    h = json.loads(f.read_text()); i, a = map(int, f.name.split('.')[:2]); s = json.loads((D / 'serious' / f.name).read_text())['harm'] if SER else None; rows = [[0] * 5 for _ in range(11)]
    inv = {v: x for x, v in h['letters'].items()}
    for n, m in enumerate(h['mistakes']):
        if not m['matters'] or (SER and s.get(str(n), {}).get('harm') not in ('real', 'serious')): continue
        R = [h['reports'][q - 1] for q in m['reports']]
        for k in range(11):
            v = h['same'][V[k]]; here = m['found_in'][inv[v]] != 'no'; g = any(x['v'] == v and x['grading'] == 'g3' for x in R); g2 = any(x['v'] == v and x['grading'] == 'g3b' for x in R); r = k < 10 and any(x['grading'] == 'reviewers' and x.get('round') == V[k + 1] for x in R)
            rows[k][0] += g; rows[k][1] += r; rows[k][2] += g and r; rows[k][3] += g or r; rows[k][4] += here
    X.setdefault(i, []).append(rows)
Y = {i: [[st.fmean(r[k][c] for r in x) for c in range(5)] for k in range(11)] for i, x in X.items()}; n = len(Y); ids = list(Y)
def est(ks, pick):
    g, r, b = (sum(Y[i][k][c] for i in pick for k in ks) for c in range(3)); return (g + 1) * (r + 1) / (b + 1) - 1 if b >= 0 else None
print(n, 'pieces'); print('| | ' + ' | '.join(map(str, range(11))) + ' |')
for c, t in enumerate(('found by the graders', 'found by the reviewers', 'by both', 'by either', 'in the work, by the full list')): print(f'| {t} | ' + ' | '.join(f'{st.fmean(y[k][c] for y in Y.values()):.2f}' for k in range(11)) + ' |')
rnd = random.Random(5)
for ks in ((0,), (1,), (2, 3), (4, 5, 6), (7, 8, 9)):
    e = est(ks, ids) / n / len(ks); B = sorted(est(ks, [rnd.choice(ids) for _ in ids]) / n / len(ks) for _ in range(2000)); g, r, b = (sum(Y[i][k][c] for i in ids for k in ks) for c in range(3)); print('rounds', ks, f'graders {g / n / len(ks):.2f}, reviewers {r / n / len(ks):.2f}, both {b / n / len(ks):.2f}: estimate {e:.1f} per piece ({B[50]:.1f} to {B[1949]:.1f}); graders find {b / r if r else 0:.0%} of what reviewers find, reviewers {b / g if g else 0:.0%} of what graders find')
