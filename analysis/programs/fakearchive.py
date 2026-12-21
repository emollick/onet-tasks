"""A rehearsal at full size, from the archives on: a project folder in which every everyday assignment has been graded again with the AI's message and every task has a demanding version. The results are invented: a second grading is the first one with a known change, and a new demanding assignment has the results of some finished one, drawn at random among those of the same kind of work.
usage: fakearchive.py <new project folder>      then: PROJECT_FILES=<folder> PAPER_LOCAL=<another folder> python3 load.py tables <results folder>
Known changes: a piece gets one more mistake that matters with probability .15 (everyday) or .05 (demanding); of the pieces with nothing left to do, .07 get something to do."""
import sys, json, io, tarfile, pathlib, copy, collections, numpy as np, load as L
B = pathlib.Path(sys.argv[1]); P = pathlib.Path('/mnt/shared'); r = np.random.default_rng(7); B.mkdir(parents=True, exist_ok=True)
for n in ('data', 'code', 'gdp', 'time', 'paper', 'run1', 'outside', 'results2'): (B / n).exists() or (B / n).symlink_to(P / n)
K = {k: v for k, v in json.load(open(P / 'results2/kinds.json')).items()}; first = set(json.load(open(L.pathlib.Path('/home/study/paper/data/first_round.json')))); order = [int(i) for i in json.load(open(P / 'code/order.json'))]; kinds = {}


def put(f, rec):
    t = io.BytesIO(json.dumps(rec, ensure_ascii=False).encode()); i = tarfile.TarInfo('rec.json'); i.size = len(t.getvalue())
    with tarfile.open(f, 'w') as z: z.addfile(i, t)


def again(x, more, work, d):
    """the same piece graded again with the message"""
    y = copy.deepcopy(x); y['msg'] = 1
    if 'time' not in y: y['time'] = json.loads((L.LOCAL / 'time' / d / f"{x['id']}.real.json").read_text())['votes']      # the first answers about time lie in a folder of their own
    if r.random() < more: y['mistakes'].append(['The message says that all totals were checked, but one of them was not.', 1, 'reasoning or advice', *x['mistakes'][0][3:]] if x['mistakes'] else ['The message says that all totals were checked, but one of them was not.', 1, 'reasoning or advice']); [v.__setitem__('better', min(99, v['better'] + 5)) for v in y['votes']]
    if all(v['left'] == 'nothing' for v in y['time']) and r.random() < work:
        for v in y['time']: v['left'] = 'some work'; v['todo'] = [['Correct the message', 10]]
    return y


for run, pre, more, work in (('run2', 'e', .15, .07), ('run3', 'h', .05, .07)):
    for d in ('s', 's_nomsg'): (B / run / d).mkdir(parents=True, exist_ok=True)
    for n in ('t2', 'failed', 'plan.json'):
        if (P / run / n).exists() and not (B / run / n).exists(): (B / run / n).symlink_to(P / run / n)
    own = {int(f.stem): f for f in (L.LOCAL / run).glob('*.tar')}; was = {int(f.stem): f for f in (L.LOCAL / f'{run}_nomsg').glob('*.tar')}; by = collections.defaultdict(list)
    for i, f in own.items():
        x = L.rec(f); k = K.get(f'{pre}{i}'); by[k].append(i); kinds[f'{pre}{i}'] = k
        if x.get('msg'): put(B / run / 's' / f.name, x); put(B / run / 's_nomsg' / f.name, L.rec(was[i]))
        else: put(B / run / 's' / f.name, again(x, more, work, pre)); put(B / run / 's_nomsg' / f.name, x)
    if run == 'run3':
        none = set(L.NONE['hard']); n = 0
        for i in order:
            if i in own or i in none or i in first: continue
            k = K.get(f'e{i}'); g = by.get(k) or sum(by.values(), []); j = int(r.choice(g)); x = L.rec(own[j]); x['time'] = x.get('time') or json.loads((L.LOCAL / 'time' / pre / f'{j}.real.json').read_text())['votes']; x['person'] = x.get('person') or [[v['hours'], v.get('why', '')] for v in json.loads((L.LOCAL / 'time' / pre / f'{j}.hours.json').read_text())['votes']]; x['id'] = i; x['msg'] = 1; [x.pop(q, None) for q in ('twins', 'planted')]; put(B / run / 's' / f'{i}.tar', x); kinds[f'h{i}'] = kinds[f'h{j}']; n += 1
        print(n, 'invented demanding assignments')
    print(run, len(list((B / run / 's').iterdir())), 'records,', len(list((B / run / 's_nomsg').iterdir())), 'first gradings')
(B / 'kinds_extra.json').write_text(json.dumps(kinds)); (B / 'MEANINGLESS').write_text('Invented results, for trying the programs.\n')
