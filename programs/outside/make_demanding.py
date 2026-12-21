"""The plans for the outside judges on demanding work (2026-12-12). The tasks are those of the everyday test from scratch, in the same random order and with the same two judges each, now in their demanding version and with the AI's message.
usage: OUTSIDE_HOME=/mnt/shared/outside/demanding make_demanding.py      writes plans/inspect.json and plans/quick.json
       OUTSIDE_HOME=... make_demanding.py open [now | more]                                writes plans/open.json: every other demanding task of the first round in which our checker confirmed no mistake that matters. Only there can the answer of an outside judge change the result of the rule. now = with the tasks that are graded so far; more = add those graded since"""
import json, os, pathlib, statistics as st, sys, time
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); import outside as O, pieces as P
SET = 'demanding_msg'; NOW = time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime()); OUT = ('3596', '7375', '9724', '16332')      # no result, or not for good
def write(name, ask, units, **more):
    f = O.HOME / 'plans' / f'{name}.json'; f.parent.mkdir(parents=True, exist_ok=True)
    if f.exists(): sys.exit(f'{f} is there already')
    f.write_text(json.dumps(dict(name=name, ask=ask, judges=sorted({j for u in units for j in u['judges']}), seed='outside-1', made=NOW, **more, units=units), indent=1)); print(f, len(units), 'tasks')
U = json.loads((O.MAIN / 'plans/onejob_scratch.json').read_text())['units']; cheap = ['terra', 'ember', 'deepseek']
if len(sys.argv) < 2:
    for name, way in (('inspect', 'inspect'), ('quick', 'time')):
        ask = [[SET, ['real'], way, len(U), 'draw', cheap, cheap]]
        write(name, ask, [dict(u, ask=0, set=SET, way=way) for u in U], order='as in the plan "onejob_scratch"')
else:
    from concurrent.futures import ThreadPoolExecutor
    order = json.loads((P.CODE / 'order.json').read_text())[:838]; had = {u['task'] for u in U}; left = [i for i in order if str(i) not in OUT]
    def look(i):
        """our grading with the message, read straight from the archive: None if there is none yet, or {big: mistakes that matter, nothing: at least two of our three judges leave nothing to do, minutes: what the middle judge leaves, hours: what the work takes a person from scratch}"""
        p = P.Piece(f'{SET}/{i}/real'); src = p.archive()
        if not src: return None
        o = P.peek(src, 'real/g3/', 'a/hours/', 'a/key/'); g = lambda n: json.loads(o[n]) if n in o else None; c = g('real/g3/c.json'); t = [g(f'real/g3/t{k}.json') for k in '123']; h = [g(f'a/hours/{k}.json') for k in '123']
        if 'message' not in o.get('real/g3/clean', '') or not c or not all(t) or ('answers' not in c and any(n.startswith('a/key/') for n in o)): return None
        if not all(h): h = json.loads((P.SH / 'time/h' / f'{i}.hours.json').read_text())['votes']
        h = st.median(x['hours'] for x in h); return dict(big=sum(bool(m['matters']) for m in c['mistakes']), nothing=int(sum(x['left'] == 'nothing' for x in t) >= 2), minutes=round(st.median(P.T.minutes(x, h) for x in t), 1), hours=h)
    with ThreadPoolExecutor(12) as ex: N = {i: x for i, x in zip(left, ex.map(look, left)) if x}
    miss = [i for i in left if i not in N]; print(len(left), 'tasks of the first round;', len(miss), 'without a grading with the message:', miss[:40])
    if miss and 'now' not in sys.argv: sys.exit('wait for them, or add "now"')
    clean = [i for i in left if i in N and not N[i]['big']]; L = sorted([i for i in clean if i not in had], key=lambda i: P.rank(f'everyday/{i}')); ask = [[SET, ['real'], 'time', len(L), 'draw', cheap, cheap]]
    print(len(clean), 'tasks with no mistake that matters,', len(clean) - len(L), 'of them asked before')
    new = lambda L: [dict(at=(k + .5) / len(L), ask=0, set=SET, task=i, variants=['real'], way='time', judges=O.drawn(P, f'everyday/{i}', [cheap, cheap])) for k, i in enumerate(L)]; round_ = dict(tasks=list(N), no_mistake_that_matters=clean, missing=miss, ours=N); f = O.HOME / 'plans/open.json'
    if 'more' in sys.argv and f.exists():      # the tasks that were graded since the plan was made come behind the others; the cap of the run counts for all together
        x = json.loads(f.read_text()); have = {u['task'] for u in x['units']}; gone = [i for i in have if i not in clean]; add = new([i for i in L if i not in have]); x['units'] += add; x['round'] = round_; x.setdefault('more', []).append([NOW, len(add)]); x['ask'][0][3] = len(x['units']); f.write_text(json.dumps(x, indent=1)); print(f, len(add), 'tasks added,', len(x['units']), 'in all;', 'no longer without a mistake that matters:', gone)
    else: write('open', ask, new(L), round=round_)
