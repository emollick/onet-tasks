"""Draws 25 of the 100 demanding and 25 of the 100 everyday tasks of the test, for rounds up to ten (more.py). Writes <out>/<level>/order.json: the 25, in random order.
Left out before the draw: 21607 (everyday) and 754 (demanding), whose last version had lost its message to the client (additions.md, point 14). So 99 of each.
The draw: the 99 are put in order of the mistakes that matter after the last round of the test (F3 on demanding tasks, F2 on everyday ones), then of those in the first try, ties by hash. Then every 3.96th is taken, with a start that comes from a hash. So every task has the same chance, and the 25 are spread over good and bad pieces as the 99 are. Nobody chose.
usage: draw_more.py <folder of the records: has everyday/r and third/demanding/r> <out>"""
import hashlib, json, math, pathlib, statistics as st, sys
SRC, OUT = map(pathlib.Path, sys.argv[1:3]); N = 25; num = lambda s: int(hashlib.sha1(s.encode()).hexdigest(), 16)
for lv, src, last, out in (('demanding', 'third/demanding/r', 'F3', 754), ('everyday', 'everyday/r', 'F2', 21607)):
    order = json.loads((pathlib.Path('.') / lv / 'order.json').read_text())[:100]; R = {i: json.loads((SRC / src / f'{i}.json').read_text()) for i in order}; assert out in order
    def own(r, v): return r['versions'][r['versions'][v]['same']]
    L = sorted((i for i in order if i != out), key=lambda i: (own(R[i], last)['matter'], own(R[i], 'O')['matter'], num(f'more-1:{lv}/{i}'))); assert len(L) == 99
    u = num(f'more-1:{lv}') / 2 ** 160 * len(L) / N; pick = [L[math.floor(u + k * len(L) / N)] for k in range(N)]; assert len(set(pick)) == N
    pick.sort(key=lambda i: num(f'more-1:turn:{lv}/{i}')); (OUT / lv).mkdir(parents=True, exist_ok=True); (OUT / lv / 'order.json').write_text(json.dumps(pick))
    vs = [v for v in ('O', 'F1', 'F2', 'F3') if v in R[L[0]]['versions']]; show = lambda ids: ', '.join(f"{v} {st.mean(own(R[i], v)['matter'] for i in ids):.2f} / {st.mean(own(R[i], v)['free'] for i in ids):.0%}" for v in vs)
    print(f'{lv}: start {u:.3f}\n  the 25: {pick}\n  mistakes that matter / no human effort: the 25: {show(pick)}\n                                         all 99: {show(L)}')
    print('  rounds left out by the old rule:', {v: sum(R[i]['versions'][v].get('why') == 'nothing was changed in the round before' for i in pick) for v in vs[1:]}, ' passed by two reviewers:', {v: sum((R[i]['versions'][v].get('why') or '').startswith('neither') for i in pick) for v in vs[1:]}, ' changed nothing:', {v: sum((R[i]['versions'][v].get('why') or '').startswith('the AI') for i in pick) for v in vs[1:]})
