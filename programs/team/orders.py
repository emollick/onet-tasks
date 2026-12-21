"""Makes order.json and plan.json for the stages of the factory. Run it once more when the main run is complete, so that tasks without a result are left out (the programs read the new files by themselves; places and marks stay).
usage: orders.py [--base /mnt/shared/factory] [--machines m2,m3,...] [--dry]
The order is the run's own (code/order.json), so that what is finished at any time is a sample of all tasks. Tasks without a result (code/noresult.json) and those the map holds back (code/state.py, HOLD) are left out. The 200 tasks of the test come last: they are done a second time, as a check of how much the factory's result depends on luck.
Every machine takes every n-th position, from the front, and then helps the others from the end backwards.
apart.json beside stages.txt (made by longlist.py): "wait" are tasks that are left out for now, because the run may do them again. "long" are tasks whose long computations ran out of time in the run: they stand at the very end of the order, and only the machine L2 takes them, with more time (long.py)."""
import argparse, importlib.util, json, os, pathlib
ap = argparse.ArgumentParser(); ap.add_argument('--base', default='/mnt/shared/factory'); ap.add_argument('--machines', default=''); ap.add_argument('--dry', action='store_true'); B = ap.parse_args()
F = pathlib.Path('/mnt/shared'); S = pathlib.Path(B.base); load = lambda f: json.loads(pathlib.Path(f).read_text()); LONG = 'L2'
no = load(F / 'code/noresult.json'); q = importlib.util.spec_from_file_location('state', F / 'code/state.py'); state = importlib.util.module_from_spec(q); q.loader.exec_module(state); order = load(F / 'code/order.json'); apart = load(S / 'apart.json') if (S / 'apart.json').exists() else {}


def put(f, x):
    t = f.with_name('.' + f.name + '.part'); t.write_text(json.dumps(x)); os.replace(t, f)


def shares(N, ms):
    """{machine: ranges}. Its own share first, then the shares of the others, beginning at the end of the list"""
    n = len(ms); out = {}
    for k, m in enumerate(ms):
        R = [[k, N, n]] if k < N else []
        for j in range(1, n):
            p = (k + j) % n; last = N - 1 - (N - 1 - p) % n
            if last >= 0 and p < N: R.append([last, -1, -n])
        out[m] = R
    return out


ms = B.machines.split(',') if B.machines else sorted(load(F / 'run3/plan.json'), key=lambda m: int(m[1:]))
for lv, k in (('demanding', 'h'), ('everyday', 'e')):
    d = S / lv; d.mkdir(parents=True, exist_ok=True); wait = set(apart.get('wait', {}).get(lv, [])); out = {int(x) for x in no[k]} | {int(x) for x in state.HOLD.get(k, [])} | wait; slow = {int(x) for x in apart.get('long', {}).get(lv, [])} - out; test = load(F / 'loop' / lv / 'order.json')[:100]
    far = [i for i in order if i in slow]; L = [i for i in order if i not in out | slow | set(test)] + [i for i in test if i not in out | slow]; N = len(L); L += far
    assert len(set(L)) == len(L) and set(L) == set(order) - out, (len(L), len(set(L)))
    old = load(d / 'plan.json') if (d / 'plan.json').exists() else {}; R = shares(N, ms); plan = {m: {**old.get(m, {'conc': 0}), 'ranges': R[m]} for m in ms}
    if far or LONG in old: plan[LONG] = {**old.get(LONG, {'conc': 0}), 'ranges': [[N, len(L)]] if far else []}
    seen = [q for m in ms for r in plan[m]['ranges'][:1] for q in range(*r)]; assert sorted(seen) == list(range(N)); every = {q for r in plan[ms[0]]['ranges'] for q in range(*r)}; assert every == set(range(N))
    print(lv, len(L), 'tasks,', N, 'for', len(ms), 'machines,', len(far), 'with long computations for', LONG, '; left out:', sorted(out - wait), '; waiting:', sorted(wait), '; first:', L[:6], '; last of the machines (the test):', L[N - 3:N])
    if not B.dry: put(d / 'order.json', L); put(d / 'plan.json', plan)
