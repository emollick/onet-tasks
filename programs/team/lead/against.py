"""against.py: what the reviewers add. The 400 demanding tasks of the stage "look" (the AI goes over its own work once more, alone: A) beside the team's versions of the same tasks (F1, F2 in demanding/r).
Every figure is a comparison of the same tasks. The team's first round has a table of its own, with only the pieces that were picked by chance for that (one in five). The first round is also graded where round two changed nothing, and those are the better pieces, so they must not be in it (found by the map thread on Dec 14, 18:16Z; see sample.py). Shows nothing before the stage is complete (pieces that the safety filter stopped for good count as done: failed/). usage: python3 against.py [--without <id>,<id>: pieces that are still at work and are left out]"""
import hashlib, json, random, statistics as st, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
F = Path('/mnt/shared/factory'); L = json.loads((F / 'look/order.json').read_text())
get = lambda s: lambda i: json.loads((F / s / 'r' / f'{i}.json').read_text()) if (F / s / 'r' / f'{i}.json').exists() else None
with ThreadPoolExecutor(12) as ex: K = dict(zip(L, ex.map(get('look'), L))); T = dict(zip(L, ex.map(get('demanding'), L)))
gone = {int(json.loads(l)['id']) for p in (F / 'look/failed').glob('*.jsonl') for l in p.read_text().splitlines() if l.strip()}
late = {int(x) for x in sys.argv[sys.argv.index('--without') + 1].split(',')} if '--without' in sys.argv else set()
done = {i for i in L if (F / 'look/t' / f'{i}.tar.zst').exists()}; open_ = [i for i in L if i not in done and i not in gone and i not in late]
def ver(r, v):
    while r['versions'][v].get('same', v) != v: v = r['versions'][v]['same']
    return r['versions'][v]
P = [i for i in L if K[i] and i in done and T[i]]; coin = lambda *a: int(hashlib.sha1(':'.join(map(str, a)).encode()).hexdigest(), 16); MID = json.loads((F / 'demanding/settings.json').read_text())['middle']; P1 = [i for i in P if coin('middle', 'demanding', i) % MID == 0]; assert all('free' in ver(T[i], 'F1') for i in P1)
print(f'look: {len(done)} of {len(L)} finished, {len([i for i in gone if i not in done])} stopped for good, {len(open_)} open, left out because they are still at work: {sorted(late - done)}; with both results of the team {len(P)}, picked by chance for the round-by-round comparison {len(P1)} (a graded first round, but not picked: {sum("free" in ver(T[i], "F1") for i in P) - len(P1)})')
if open_: sys.exit('nothing is shown before the stage is complete')
m = st.fmean; rnd = random.Random(7)
def ci(d, k=4000): s = sorted(m(rnd.choices(d, k=len(d))) for _ in range(k)); return s[int(.025 * k)], s[int(.975 * k) - 1]
M = {'no human effort, %': lambda g: 100. * bool(g['free']), 'no mistake that matters, %': lambda g: 100. * (g['matter'] == 0), 'mistakes that matter': lambda g: g['matter'], 'minutes left': lambda g: g['left'], 'time saved, %': lambda g: 100 * (1 - min(1, g['left'] / (60 * g['hours'])))}
print('first try differs between the two stages in', sum(any(ver(K[i], 'O')[k] != ver(T[i], 'O')[k] for k in ('free', 'matter', 'left')) for i in P), 'tasks (must be 0)'); out = {'stopped': sorted(i for i in gone if i not in done), 'at work': sorted(late - done)}
for title, Q, vs in ((f'ALL {len(P)} TASKS', P, (('team, two rounds', 'F2'),)), (f'THE {len(P1)} TASKS PICKED BY CHANCE FOR THE ROUND-BY-ROUND COMPARISON', P1, (('team, one round', 'F1'), ('team, two rounds', 'F2')))):
    G = {'first try': [ver(K[i], 'O') for i in Q], 'AI alone, once more': [ver(K[i], 'A') for i in Q], **{n: [ver(T[i], v) for i in Q] for n, v in vs}}; print('\n' + title); out[title] = {}
    for name, f in M.items():
        V = {k: [f(g) for g in v] for k, v in G.items()}; print(f' {name}')
        for k, v in V.items(): d = [b - a for a, b in zip(V['first try'], v)]; c = ci(d); out[title].setdefault(k, {})[name] = round(m(v), 3); print(f'   {k:20} {m(v):7.2f}  middle {st.median(v):6.1f}' + ('' if k == 'first try' else f'   against the first try {m(d):+.2f} ({c[0]:+.2f} to {c[1]:+.2f})'))
        for k, _ in vs: d = [b - a for a, b in zip(V['AI alone, once more'], V[k])]; c = ci(d); print(f'      {k} against the AI alone {m(d):+.2f} ({c[0]:+.2f} to {c[1]:+.2f})')
    a, o = G['AI alone, once more'], G['first try']; print(f"  mistakes: fewer / more than in the first try: AI alone {100 * m(y['matter'] < x['matter'] for x, y in zip(o, a)):.0f}% / {100 * m(y['matter'] > x['matter'] for x, y in zip(o, a)):.0f}%" + ''.join(f"; {n} {100 * m(y['matter'] < x['matter'] for x, y in zip(o, G[n])):.0f}% / {100 * m(y['matter'] > x['matter'] for x, y in zip(o, G[n])):.0f}%" for n, _ in vs))
E = Path('/home/study/lead/end/look'); E.mkdir(parents=True, exist_ok=True); (E / 'against.json').write_text(json.dumps(out, indent=1))
