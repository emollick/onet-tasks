"""A quick look at the finished pieces of the factory: do they look as they did in the test? For the first hours of a run, and for every check-in. usage: look.py [--base /mnt/shared/factory] [--stage demanding] [--since <hours>] [--last F2] [--names]
Nothing here is a result: what is finished part way is no random sample. The results are made by results.py when a stage is complete."""
import argparse, collections, json, pathlib, statistics as st, time
from concurrent.futures import ThreadPoolExecutor
ap = argparse.ArgumentParser(); ap.add_argument('--base', default='/mnt/shared/factory'); ap.add_argument('--stage', default=''); ap.add_argument('--since', type=float, default=0); ap.add_argument('--last', default=''); ap.add_argument('--names', action='store_true'); B = ap.parse_args(); S = pathlib.Path(B.base); now = time.time()
CACHE = {}
def real(r, v):
    while r['versions'][v].get('same', v) != v: v = r['versions'][v]['same']
    return v
def pct(a, b): return f'{100 * a / b:.0f}%' if b else '-'
def med(x): x = [y for y in x if y is not None]; return round(st.median(x), 1) if x else None
def mean(x): x = list(x); return round(st.fmean(x), 2) if x else None
for s in [B.stage] if B.stage else [x for l in (S / 'stages.txt').read_text().splitlines() if l[:1] != '#' for x in l.split()]:
    d = S / s / 'r'; F = [f for f in d.glob('*.json') if f.name[0] != '.'] if d.exists() else []
    if B.since: F = [f for f in F if f.stat().st_mtime > now - 3600 * B.since]
    if not F: continue
    def get(f):
        for k in range(3):
            try: return json.loads(f.read_text())
            except (OSError, ValueError): time.sleep(1)
    with ThreadPoolExecutor(12) as ex: R = [r for r in ex.map(get, F) if r]
    V = [v for v in R[0]['versions'] if v != 'O' and (not B.last or v <= B.last and v[0] == B.last[0])]; last = B.last or V[-1]; n = len(R); g = lambda r, v: r['versions'][real(r, v)]; stay = sum(real(r, last) == 'O' for r in R)
    print(f"\n{s}: {n} pieces" + (f' of the last {B.since:g} hours' if B.since else '') + f", {stay} stayed as they were ({pct(stay, n)}; in the test 3% demanding, 32% everyday)")
    for name, f in (('no human effort, %', lambda x: 100 * x['free']), ('mistakes that matter', lambda x: x['matter']), ('minutes left', lambda x: x['left']), ('professionals better', lambda x: x['better'])): print(f"  {name}: first {mean(f(g(r, 'O')) for r in R)}, last {mean(f(g(r, last)) for r in R)}")
    M = [r for r in R for v in V[:-1] if 'matter' in g(r, v)] if len(V) > 1 else []
    if M: print(f"  middle version {V[-2]} graded in {len(M)} ({pct(len(M), n)}; one in five is planned, plus the unchanged ones): no human effort {mean(100 * g(r, 'O')['free'] for r in M)}, {mean(100 * g(r, V[-2])['free'] for r in M)}, {mean(100 * g(r, last)['free'] for r in M)}; matter {mean(g(r, 'O')['matter'] for r in M)}, {mean(g(r, V[-2])['matter'] for r in M)}, {mean(g(r, last)['matter'] for r in M)}")
    C = [r for r in R if 'again' in r['versions']['O']]
    if C: print(f"  control {len(C)} ({pct(len(C), n)}; one in {json.loads((S / s / 'settings.json').read_text()).get('control')} is planned): no human effort {mean(100 * r['versions']['O']['free'] for r in C)} then {mean(100 * r['versions']['O']['again']['free'] for r in C)}; matter {mean(r['versions']['O']['matter'] for r in C)} then {mean(r['versions']['O']['again']['matter'] for r in C)}")
    for v in V:
        own = [r for r in R if real(r, v) == v]; X = [r['versions'][v] for r in own]; P = [p for x in X for p in x.get('points') or []]; A = [a for x in X for a in x.get('answers') or [] if isinstance(a, dict)]; done = collections.Counter(str(a.get('done')).lower() for a in A)
        runs = [x['run'] for x in X if x.get('run')]; print(f"  {v}: {len(own)} changed; revising took {med(q['secs'] for q in runs)} s in the middle, longest {max((q['secs'] for q in runs), default=0):.0f}, more than one try {sum((q.get('tries') or 1) > 1 for q in runs)}; comments {mean(len(x.get('points') or []) for x in X)} a piece, {pct(sum(p['must'] for p in P), len(P))} must; answers {pct(done['yes'], len(A))} yes, {pct(done['partly'], len(A))} partly, {pct(done['no'], len(A))} no, without answers {sum(not x.get('answers') for x in X)}; message speaks of an earlier version in {sum(bool(x.get('tell')) for x in X)}")
        why = collections.Counter(r['versions'][v].get('why') for r in R if real(r, v) != v); print('     unchanged because:', dict(why)) if why else None
        short = []
        for r in own:
            w = r['versions'][v].get('words'); b = g(r, 'O' if v in ('A', 'F1') else f'F{int(v[1]) - 1}').get('words')
            if w is not None and (w < 150 and (b or 999) >= 150 or b and w < .4 * b): short.append((r['id'], b, w))
        if short: print(f'     SHORT MESSAGES ({len(short)}), piece, words before, words now:', short[:20])
    T = [(r, c) for r in R for k, c in r['cmp'].items() if k == f'trace_{real(r, last)}']; miss = [r['id'] for r in R if real(r, last) != 'O' and not r['cmp'].get(f'trace_{real(r, last)}')]
    if T:
        z = collections.Counter()
        for r, c in T:
            o, w = ('A', 'B') if c['A'] == 'O' else ('B', 'A'); H = dict(yes=1, partly=.5, no=0)
            for m in c['mistakes']:
                if m['matters']: a, b = H[m[o]], H[m[w]]; z['gone'] += max(0, a - b); z['new'] += max(0, b - a); z['still'] += min(a, b)
        print(f"  compared {len(T)}: mistakes that matter put right {z['gone'] / len(T):.2f}, new {z['new'] / len(T):.2f}, still there {z['still'] / len(T):.2f} a piece")
    if miss: print('  NOT COMPARED although changed:', miss[:20])
    made = collections.Counter((r['made']['factory.py'], r['made']['loop_prompts.py'], r['made']['judge3.py'], r['made']['judge4.py'], r['made']['judge5.py']) for r in R if 'factory.py' in r.get('made', {})); print('  programs (factory, prompts, judges):', {' '.join(x[:6] for x in k): v for k, v in made.items()}); print('  by machine:', dict(sorted(collections.Counter(r['made'].get('machine') for r in R).items(), key=lambda x: str(x[0]))))
    bad = [r['id'] for r in R if not r['first'].get('mistakes') is not None]
    if B.names: print('  pieces:', [(r['id'], r['title'][:50], g(r, 'O')['left'], g(r, last)['left']) for r in R[:40]])
