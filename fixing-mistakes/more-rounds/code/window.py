"""Mistakes that matter in version k that were found in it or in one of the next two versions (graders and reviewers), so that every version gets the same number of looks. usage: window.py <more>/<level> [--serious]"""
import json, pathlib, statistics as st, sys, math
D = pathlib.Path(sys.argv[1]); SER = '--serious' in sys.argv; V = ['O'] + [f'F{k}' for k in range(1, 11)]; X = {}; AGE = {}
for f in sorted((D / 'h').glob('[0-9]*.json')):
    h = json.loads(f.read_text()); i, a = map(int, f.name.split('.')[:2]); s = json.loads((D / 'serious' / f.name).read_text())['harm'] if SER else None; inv = {v: x for x, v in h['letters'].items()}; W = [[0] * 4 for _ in range(11)]; A = [[0, 0] for _ in range(11)]
    for n, m in enumerate(h['mistakes']):
        if not m['matters'] or (SER and s.get(str(n), {}).get('harm') not in ('real', 'serious')): continue
        R = [h['reports'][q - 1] for q in m['reports']]; p = [m['found_in'][inv[h['same'][v]]] != 'no' for v in V]
        looks = {k for k in range(11) if any((x['v'] == h['same'][V[k]] and x['grading'] == 'g3') or (k < 10 and x['grading'] == 'reviewers' and x.get('round') == V[k + 1]) for x in R)}
        for k in range(11):
            if not p[k]: continue
            W[k][0] += k in looks; W[k][1] += bool(looks & {k, k + 1}); W[k][2] += bool(looks & {k, k + 1, k + 2}); W[k][3] += bool(looks & {k, k + 1, k + 2, k + 3})
            if k in looks: A[k][0] += 1; A[k][1] += p[0]
    X.setdefault(i, []).append(W); AGE.setdefault(i, []).append(A)
Y = {i: [[st.fmean(w[k][c] for w in x) for c in range(4)] for k in range(11)] for i, x in X.items()}; Z = {i: [[st.fmean(w[k][c] for w in x) for c in range(2)] for k in range(11)] for i, x in AGE.items()}
print(len(Y), 'pieces'); print('| version after round | ' + ' | '.join(map(str, range(11))) + ' |')
for c, t in enumerate(('found in it', 'in it or the next', 'in it or the next two', 'in it or the next three')): print(f'| {t} | ' + ' | '.join(f'{st.fmean(y[k][c] for y in Y.values()):.2f}' if k + c <= 9 else '' for k in range(11)) + ' |')
print('| of those found in it, already in the first try | ' + ' | '.join(f'{sum(z[k][1] for z in Z.values()) / max(1e-9, sum(z[k][0] for z in Z.values())):.0%}' for k in range(10)) + ' |')
def ci(x): m = st.fmean(x); h = 2.064 * st.stdev(x) / math.sqrt(len(x)); return f'{m:+.2f} ({m - h:+.2f} to {m + h:+.2f})'
s = 3 if 'demanding' in str(D) else 2; print('in it or the next two: version 7 minus version', s, ':', ci([y[7][2] - y[s][2] for y in Y.values()]), '; found in it, versions 7 to 9 minus version', s, ':', ci([st.fmean(y[k][0] for k in (7, 8, 9)) - y[s][0] for y in Y.values()]))
