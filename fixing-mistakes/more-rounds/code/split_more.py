"""Which tasks get finished and which never do? A task counts as finished if no grading of rounds eight, nine and ten found a mistake that matters. Not planned (additions.md, point 18); the groups are made from the late rounds, so the fall of the first group to zero is partly made by the choice.
usage: split_more.py [everyday|demanding ...]"""
import json, pathlib, statistics as st, sys
M = pathlib.Path('more'); V = ['O'] + [f'F{k}' for k in range(1, 11)]
def G(r, k): return r['versions'][r['versions'][V[k]]['same']]
def val(r, k, f): g = G(r, k); return st.fmean([f(g)] + ([f(g['again'])] if 'again' in g else []))
for lv in sys.argv[1:] or ('everyday', 'demanding'):
    R = [json.loads((M / lv / 'r' / f'{i}.json').read_text()) for i in json.loads((M / lv / 'order.json').read_text())]
    late = {r['id']: st.fmean(val(r, k, lambda g: g['matter']) for k in (8, 9, 10)) for r in R}; A = [r for r in R if late[r['id']] == 0]; B = [r for r in R if late[r['id']] > 0]
    print(f'\n# {lv}: {len(A)} finished, {len(B)} not')
    for n, Q in (('finished', A), ('not finished', B)):
        if not Q: continue
        print(f'## {n} ({len(Q)})')
        for t, f, d in (('mistakes that matter', lambda g: g['matter'], 2), ('no human effort, %', lambda g: 100 * g['free'], 0), ('minutes to read', lambda g: g['reading'], 0)): print(f'| {t} | ' + ' | '.join(f'{st.fmean(val(r, k, f) for r in Q):.{d}f}' for k in range(11)) + ' |')
        print('| words of the message | ' + ' | '.join(f"{st.fmean(G(r, k)['words'] for r in Q):.0f}" for k in range(11)) + ' |')
        print('| stayed as they were | ' + ' | '.join(str(sum(G(r, k) is G(r, k - 1) for r in Q)) if k else '' for k in range(11)) + ' |')
        print('hours a professional needs:', round(st.fmean(G(r, 0)['hours'] for r in Q), 1), '; never changed at all:', sum(all(G(r, k) is G(r, 0) for k in range(11)) for r in Q))
        for r in Q: print('  ', r['id'], r['job'][:44], '|', r['title'], '|', ' '.join(f"{val(r, k, lambda g: g['matter']):g}" for k in range(11)))
