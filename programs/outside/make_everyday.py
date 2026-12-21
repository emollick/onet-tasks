"""The plans for the outside judges on everyday work, asked again with the AI's message (12 December 2026, for the second gradings of everyday work). The tasks, their order and the two judges of each are those of the first time (plans/onejob.json and plans/onejob_scratch.json in the main folder).
usage: OUTSIDE_HOME=/mnt/shared/outside/everyday_msg make_everyday.py      writes plans/quick.json and plans/inspect.json: the 99 tasks of the test from scratch
       OUTSIDE_HOME=... make_everyday.py open [now | more]                                  writes plans/open.json: every other one of the 837 tasks in which our checker, with the message at hand, confirmed no mistake that matters. Only there can the answer of an outside judge change the result of the rule. now = with the tasks that are graded so far; more = add those graded since
The hours from scratch come from the request alone, so the judges' answers of the first time are copied here and not paid for again."""
import json, pathlib, shutil, sys, time
from concurrent.futures import ThreadPoolExecutor
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); import outside as O, pieces as P
SET = 'everyday_msg'; NOW = time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime()); old = lambda n: json.loads((O.MAIN / f'plans/{n}.json').read_text())['units']; CHEAP = ['terra', 'ember', 'deepseek']


def write(name, way, units, **more):
    f = O.HOME / 'plans' / f'{name}.json'; f.parent.mkdir(parents=True, exist_ok=True)
    if f.exists(): sys.exit(f'{f} is there already')
    f.write_text(json.dumps(dict(name=name, ask=[[SET, ['real'], way, len(units), 'draw', CHEAP, CHEAP]], judges=sorted(CHEAP), seed='outside-1', made=NOW, **more, units=units), indent=1)); print(f, len(units), 'tasks')


def hours(units):
    """the judges' hours from scratch of the first time"""
    def one(q):
        i, j = q; a, b = (h / 'votes' / j / s / str(i) / 'a/hours/h1.json' for h, s in ((O.MAIN, 'everyday'), (O.HOME, SET)))
        if b.exists() or not a.exists(): return int(b.exists())
        b.parent.mkdir(parents=True, exist_ok=True); t = b.with_name('.part'); shutil.copyfile(a, t); t.replace(b); return 1
    L = [(u['task'], j) for u in units for j in u['judges']]
    with ThreadPoolExecutor(24) as ex: n = sum(ex.map(one, L))
    print(n, 'of', len(L), 'answers about the hours from scratch are there')


def main():
    A, U = {u['task']: u['judges'] for u in old('onejob')}, old('onejob_scratch')
    if len(sys.argv) < 2:
        for name, way in (('quick', 'time'), ('inspect', 'inspect')): write(name, way, [dict(u, ask=0, set=SET, way=way) for u in U], order='as in the plan "onejob_scratch"')
        return hours(U)
    ids = list(A); had = {u['task'] for u in U}
    with ThreadPoolExecutor(12) as ex: N = {i: dict(big=x['big'], nothing=int(x['votes'] >= 2), minutes=x['minutes'], hours=x['hours']) for i, x in zip(ids, ex.map(lambda i: P.grading(f'{SET}/{i}/real'), ids)) if x}
    miss = [i for i in ids if i not in N]; clean = [i for i in ids if i in N and not N[i]['big']]; L = sorted([i for i in clean if i not in had], key=lambda i: P.rank(f'everyday/{i}')); print(len(ids), 'tasks;', len(miss), 'without a grading with the message:', miss[:30]); print(len(clean), 'with no mistake that matters,', len(clean) - len(L), 'of them in the sample of 99')
    if miss and len(sys.argv) < 3: sys.exit('wait for them, or add "now"')
    new = lambda L: [dict(at=(k + .5) / len(L), ask=0, set=SET, task=i, variants=['real'], way='time', judges=A[i]) for k, i in enumerate(L)]; round_ = dict(tasks=list(N), no_mistake_that_matters=clean, missing=miss, ours=N); f = O.HOME / 'plans/open.json'
    if 'more' in sys.argv and f.exists():      # tasks graded since come behind the others
        x = json.loads(f.read_text()); have = {u['task'] for u in x['units']}; gone = [i for i in have if i not in clean]; add = new([i for i in L if i not in have]); x['units'] += add; x['round'] = round_; x.setdefault('more', []).append([NOW, len(add)]); x['ask'][0][3] = len(x['units']); f.write_text(json.dumps(x, indent=1)); print(len(add), 'tasks added,', len(x['units']), 'in all; no longer without a mistake that matters:', gone); return hours(add)
    write('open', 'time', new(L), round=round_); hours(new(L))


if __name__ == '__main__': main()
