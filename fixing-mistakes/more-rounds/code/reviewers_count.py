"""A second measure with the same number of looks for every version: what the two reviewers of round k+1 found in the version after round k, as far as the run's checker called it a mistake that matters (history.py, comments/). New reviewers look at every version in every round, also where nothing had changed. usage: reviewers_count.py"""
import json, math, pathlib, statistics as st
M = pathlib.Path('more')
def ci(x): m = st.fmean(x); h = 2.064 * st.stdev(x) / math.sqrt(len(x)); return f'{m:+.2f} ({m - h:+.2f} to {m + h:+.2f})'
for lv, s in (('everyday', 2), ('demanding', 3)):
    C = {int(p.stem): json.loads(p.read_text())['rounds'] for p in (M / lv / 'comments').glob('[0-9]*.json')}; n = lambda i, k: sum(m['matters'] for m in C[i][f'F{k + 1}']['mistakes']); must = lambda i, k: len(C[i][f'F{k + 1}']['comments']); right = lambda i, k: sum(u['real'] for u in C[i][f'F{k + 1}']['rulings'])
    G = {i: json.loads((M / lv / 'r' / f'{i}.json').read_text()) for i in C}; g = lambda i, k: (lambda x: st.fmean([x['matter']] + ([x['again']['matter']] if 'again' in x else [])))(G[i]['versions'][G[i]['versions'][f'F{k}' if k else 'O']['same']])
    print(f'\n# {lv}, {len(C)} tasks, version after round 0 to 9')
    for t, f in (('mistakes that matter found by the reviewers', n), ('comments that must be put right', must), ('of these right', right), ('mistakes that matter found by the graders', g)): print(f'| {t} | ' + ' | '.join(f'{st.fmean(f(i, k) for i in C):.2f}' for k in range(10)) + f' | after rounds 7 to 9 minus after round {s}: {ci([st.fmean(f(i, k) for k in (7, 8, 9)) - f(i, s) for i in C])}; after 4 to 6 minus after {s}: {ci([st.fmean(f(i, k) for k in (4, 5, 6)) - f(i, s) for i in C])}')
    both = lambda i, k: (n(i, k) + g(i, k)) / 2
    print(f'  mean of graders and reviewers: after rounds 7 to 9 minus after round {s}: {ci([st.fmean(both(i, k) for k in (7, 8, 9)) - both(i, s) for i in C])}; minus rounds {s} and {s + 1}: {ci([st.fmean(both(i, k) for k in (7, 8, 9)) - st.fmean(both(i, k) for k in (s, s + 1)) for i in C])}')
    # slope over all rounds from the start on
    sl = lambda y: (lambda xs: sum((x - st.fmean(xs)) * (v - st.fmean(y)) for x, v in zip(xs, y)) / sum((x - st.fmean(xs)) ** 2 for x in xs))(list(range(len(y))))
    for t, f, e in (('reviewers', n, 9), ('graders', g, 10)): print(f'  slope per round from round {s} on, {t}: {ci([sl([f(i, k) for k in range(s, e + 1)]) for i in C])}')
