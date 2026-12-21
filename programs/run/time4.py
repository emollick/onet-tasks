"""Ask the two questions about time (judge4.py) for tasks that were finished before the run asked them itself (2026-12-11, about 03:50Z), and for the GDPval pieces.
usage: time4.py --source e|h|gdp [--ids 1,2] [--variants real,again,weak,doctored,human,op45,op47] [--conc 30] [--out DIR] [--loop MINUTES]
e: everyday tasks (run2/t)   h: demanding tasks (run3/t)   gdp: GDPval pieces (their hours come from hours4.py)
result: <out>/<source>/<id>.<variant>.json = {"votes": [three answers on what is left]} and <out>/<source>/<id>.hours.json = {"votes": [three estimates]}
"again" is the second, separate grading of the same work (g3b), made for 1 task in 40."""
import argparse, asyncio, collections, hashlib, json, os, pathlib, shutil, sys, time, traceback, urllib.parse, urllib.request
ap = argparse.ArgumentParser(); ap.add_argument('--source', default='e'); ap.add_argument('--ids', default=''); ap.add_argument('--variants', default='real'); ap.add_argument('--conc', type=int, default=30); ap.add_argument('--out', default='/mnt/shared/time'); ap.add_argument('--root', default='/home/study/time4'); ap.add_argument('--keep', action='store_true'); ap.add_argument('--part', default='0/1'); ap.add_argument('--loop', type=int, default=0, help='minutes to keep looking for newly finished tasks'); B = ap.parse_args()
W = pathlib.Path(__file__).resolve().parent; os.chdir(W); sys.path.insert(0, str(W)); os.environ['ONET_ROOT'] = B.root; sys.argv = ['run2.py', '--order', 'order.json', '--name', 'time4', '--shared', B.root + '/sh']
import run2 as N, run_all as R, common, judge4 as J4
P = pathlib.Path('/mnt/shared'); OUT = pathlib.Path(B.out) / B.source; OUT.mkdir(parents=True, exist_ok=True); CODE = hashlib.sha1((W / 'judge4.py').read_bytes()).hexdigest()[:10]; V = B.variants.split(','); HF = 'https://huggingface.co/datasets/openai/gdpval/resolve/main/'
ARCS = {'e': P / 'run2/t', 'h': P / 'run3/t', 'one': P / 'run1/t'}; room = asyncio.Semaphore(max(6, B.conc // 3)); look = collections.defaultdict(asyncio.Lock); k_, n_ = map(int, B.part.split('/'))
if B.source == 'gdp':
    G = {r['id']: r for r in json.load(open(W / 'gdpval.json'))}; code = {o['title']: c for c, o in R.D['occ'].items()}; code['Buyers and Purchasing Agents'] = '13-1023.00'
done = lambda i, v: (OUT / f'{i}.{v}.json').exists(); had = lambda d, g: all((d / g / f't{k}.json').exists() for k in (1, 2, 3))


def ids():
    if B.ids: return [int(x) for x in B.ids.split(',')]
    if B.source == 'gdp': s = json.load(open(P / 'gdp/sample.json')); return s['first'] + s['rest']
    if B.source == 'one': return sorted(int(x) for x in os.listdir(P / 'run1/j3') if x.isdigit())
    return sorted(int(x.split('.')[0]) for x in os.listdir(ARCS[B.source]) if x.endswith('.zst') and x[0] != '.')


def fetch(path, dest):
    if dest.exists(): return
    dest.parent.mkdir(parents=True, exist_ok=True)
    for k in range(4):
        try:
            with urllib.request.urlopen(HF + urllib.parse.quote(path), timeout=120) as r: b = r.read()
            dest.write_bytes(b); return
        except Exception as x: err = x; time.sleep(3 * (k + 1))
    raise err


async def bring(i):
    """the assignment, the work and its confirmed mistakes, on this machine"""
    b = R.TASKS / str(i)
    if B.source == 'gdp':
        g = G[i]; a = b / 'a/assignment'; (a / 'inputs').mkdir(parents=True, exist_ok=True); (a / 'brief.md').write_text(g['prompt']); R.T[i] = dict(id=i, occ=code[g['occ']], text=g['prompt'][:200])
        for p in g['ref']: await asyncio.to_thread(fetch, p, a / 'inputs' / p.rsplit('/', 1)[-1])
        for v in V:
            q = P / 'gdp/r' / str(i) / v; d = b / v
            if not (q / 'g3/c.json').exists(): continue
            if v == 'human':
                for p in g['dl']: await asyncio.to_thread(fetch, p, d / 'sub' / p.rsplit('/', 1)[-1])
            elif not (d / 'sub').exists():
                d.mkdir(parents=True, exist_ok=True); rc, o, e = await R.sh('tar', '-I', 'zstd -d', '-xf', q / 'sub.tar.zst', '-C', d)
                if rc: print('tar', i, v, e[-200:], flush=True)
            (d / 'g3').mkdir(parents=True, exist_ok=True); shutil.copyfile(q / 'g3/c.json', d / 'g3/c.json')
        return
    if not (b / 'a/assignment/brief.md').exists():
        async with R.CPU: rc, o, e = await R.sh('tar', '-I', 'zstd -d', '-xf', ARCS[B.source] / f'{i}.tar.zst', '-C', R.TASKS)
        if rc: raise RuntimeError(f'tar: {e[-200:]}')
    if B.source == 'one':
        for v in V:
            q = P / 'run1/j3' / str(i) / v / 'g3/c.json'
            if q.exists(): (b / v / 'g3').mkdir(parents=True, exist_ok=True); shutil.copyfile(q, b / v / 'g3/c.json')


async def piece(i, v, g):
    if done(i, v): return True
    u = 'real' if v == 'again' else v; g3 = 'g3b' if v == 'again' else 'g3'; d = R.TASKS / str(i) / u; c = d / g3 / 'c.json'
    if not c.exists() or not (d / 'sub').exists() or had(d, g3): return True  # no such version of this task, or it has the answers already
    async with look[i, u]:
        if not await R.views(i, u): print('no views', i, u, flush=True); return False
    occ = R.D['occ'][R.T[i]['occ']]; q = J4.left_prompt(occ, N.listing(d), json.loads(c.read_text())['mistakes'])
    async def vote(k):
        f = d / f'{g3}.t{k}.{CODE}.json'
        if f.exists(): return json.loads(f.read_text())
        for t in range(3):
            r = await common.run_agent(q, system=J4.SYSTEM, effort='high', tools=R.TOOLS, schema=J4.LEFT_SCHEMA, box=N.box(i, u, f'{g3}t{k}'), timeout=2400, tag=f't{k}:{v}:{i}', gate=g.at(0), meta={'stage': 'left', 'variant': v, 'task': i, 'source': B.source}, retries=4); shutil.rmtree(d / f'box_{g3}t{k}', ignore_errors=True)
            if r and r['ok'] and J4.sound(r['structured']): x = dict(r['structured'], secs=round(r['secs']), out=r['rec']['out']); f.write_text(json.dumps(x, ensure_ascii=False)); return x
    votes = await asyncio.gather(*(vote(k + 1) for k in range(J4.N_LEFT)))
    if not all(votes): print('votes missing', i, v, flush=True); return False
    x = OUT / f'.{i}.{v}.part'; x.write_text(json.dumps(dict(votes=votes, code=CODE, t=round(time.time())), ensure_ascii=False)); os.replace(x, OUT / f'{i}.{v}.json'); print(time.strftime('%T'), i, v, [x['left'] if x['left'] != 'some work' else sum(y['minutes'] for y in x['todo']) for x in votes], flush=True); return True


async def hours(i, g):
    """a person's hours for the assignment, once for all versions of the work"""
    if B.source == 'gdp' or done(i, 'hours') or all((R.TASKS / str(i) / 'a/hours' / f'{k}.json').exists() for k in (1, 2, 3)): return True
    ok = await N.hours3(i, g, R.D['occ'][R.T[i]['occ']]); q = R.TASKS / str(i) / 'a/hours'
    if ok: x = OUT / f'.{i}.hours.part'; V4 = [json.loads((q / f'{k}.json').read_text()) for k in (1, 2, 3)]; x.write_text(json.dumps(dict(votes=V4, code=CODE, t=round(time.time())), ensure_ascii=False)); os.replace(x, OUT / f'{i}.hours.json'); print(time.strftime('%T'), i, 'hours', [v['hours'] for v in V4], flush=True)
    return ok


async def one(i, g):
    async with room:
        try:
            if all(done(i, v) for v in V + ([] if B.source == 'gdp' else ['hours'])): return True
            await bring(i); r = all(await asyncio.gather(*(piece(i, v, g) for v in V), hours(i, g)))
            if r and not B.keep: shutil.rmtree(R.TASKS / str(i), ignore_errors=True)
            return r
        except Exception: print(i, traceback.format_exc()[-700:], flush=True); return False


async def main():
    g = R.Gate(B.conc)
    async def tick():
        while True: g.wake(); await asyncio.sleep(3)
    t = asyncio.create_task(tick()); seen = set(); end = time.time() + B.loop * 60; jobs = []
    while True:
        new = [i for i in await asyncio.to_thread(ids) if i not in seen and i % n_ == k_]; seen |= set(new); jobs += [asyncio.create_task(one(i, g)) for i in new]
        if time.time() > end: break
        await asyncio.sleep(60)
    r = await asyncio.gather(*jobs); t.cancel(); print(time.strftime('%T'), 'ALL DONE', sum(r), 'of', len(r), flush=True)
asyncio.run(main())
