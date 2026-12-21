"""The human yardstick: the graders of the full run (judge3.py) on GDPval tasks, for the professionals' work and for AI work done earlier (gdp.py).
usage: gdp3.py --ids 900000,900006 --variants human,real,op45 [--conc 30]     results: /mnt/shared/gdp/r/<id>/<variant>/g3/{i1,i2,c,j1,j2,j3}.json
The checker also gets the first ten answers of the private guide (written before anyone did the work), as in the full run. Pieces graded before 2026-12-11 02:05Z went without them:
their check and judges are kept in <variant>/g3plain/ and done again; the inspectors' reports do not depend on the answers and stay."""
import argparse, asyncio, hashlib, json, os, pathlib, shutil, sys, time, traceback, urllib.parse, urllib.request
ap = argparse.ArgumentParser(); ap.add_argument('--ids', default=''); ap.add_argument('--variants', default='human,real'); ap.add_argument('--conc', type=int, default=30); ap.add_argument('--sfx', default=''); ap.add_argument('--root', default='/home/study/gdp/run3'); ap.add_argument('--side', type=int, default=0, help='instead of grading pieces one by one: this many votes on each AI piece beside the professional one, neither with a covering note; results in <id>/side3_human_<variant>_<k>.json'); ap.add_argument('--wait', type=int, default=0, help='minutes to wait for AI work that is not in the shared folder yet'); B = ap.parse_args()
W = pathlib.Path(__file__).resolve().parent; os.chdir(W); sys.path.insert(0, str(W)); os.environ['ONET_ROOT'] = B.root; sys.argv = ['run2.py', '--order', 'order.json', '--name', 'gdp3', '--shared', B.root + '/sh']
import run2 as N, run_all as R, common, standing as Z
SH = pathlib.Path('/mnt/shared/gdp'); G = {r['id']: r for r in json.load(open(W / 'gdpval.json'))}; HF = 'https://huggingface.co/datasets/openai/gdpval/resolve/main/'
code = {o['title']: c for c, o in R.D['occ'].items()}; code['Buyers and Purchasing Agents'] = '13-1023.00'
S = json.load(open(SH / 'sample.json')); IDS = [int(x) for x in B.ids.split(',')] if B.ids else S['first'] + S['rest']


def fetch(path, dest):
    if dest.exists(): return
    dest.parent.mkdir(parents=True, exist_ok=True)
    for k in range(4):
        try:
            with urllib.request.urlopen(HF + urllib.parse.quote(path), timeout=120) as r: b = r.read()
            dest.write_bytes(b); return
        except Exception as x: err = x; time.sleep(3 * (k + 1))
    raise err


def setup(i):
    g = G[i]; b = R.TASKS / str(i); a = b / 'a/assignment'; (a / 'inputs').mkdir(parents=True, exist_ok=True); (a / 'brief.md').write_text(g['prompt']); R.T[i] = dict(id=i, occ=code[g['occ']], text=g['prompt'][:200])
    for p in g['ref']: fetch(p, a / 'inputs' / p.rsplit('/', 1)[-1])
    if 'human' in B.variants.split(','):
        for p in g['dl']: fetch(p, b / 'human/sub' / p.rsplit('/', 1)[-1])


def save(i, v, name):
    q = SH / 'r' / str(i) / v / name; q.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(R.TASKS / str(i) / v / name, q)


def worked(i):
    x = json.loads((SH / 'r' / str(i) / 'a/key/guide.json').read_text())['answers']; x = x if isinstance(x, list) else [x]
    return [a if isinstance(a, str) else json.dumps(a, ensure_ascii=False) for a in x][:10]


def set_aside(i, v):
    """a check made without the guide's answers, and the judges that followed it"""
    q = SH / 'r' / str(i) / v / f'g3{B.sfx}'; c = q / 'c.json'
    if c.exists() and 'answers' not in json.loads(c.read_text()):
        o = q.parent / f'g3{B.sfx}plain'; o.mkdir(exist_ok=True)
        for n in ('c', 'j1', 'j2', 'j3'):
            if (q / f'{n}.json').exists(): shutil.copyfile(q / f'{n}.json', o / f'{n}.json'); (q / f'{n}.json').unlink()
            (R.TASKS / str(i) / v / f'g3{B.sfx}' / f'{n}.json').unlink(missing_ok=True)


def noted(i, v):
    """AI work graded before 2026-12-11 02:15Z, when the graders could read its covering note (the professionals' work has none): kept in g3note/ and graded again"""
    q = SH / 'r' / str(i) / v / f'g3{B.sfx}'
    if v == 'human' or not q.exists() or (q / 'clean').exists(): return
    o = q.parent / f'g3note{B.sfx}'; o.mkdir(exist_ok=True)
    for f in list(q.glob('*.json')): shutil.copyfile(f, o / f.name); f.unlink()
    shutil.rmtree(R.TASKS / str(i) / v / f'g3{B.sfx}', ignore_errors=True)


async def piece(i, v, g):
    d = R.TASKS / str(i) / v; q = SH / 'r' / str(i) / v; names = [f'g3{B.sfx}/{n}.json' for n in ('i1', 'i2', 'c', 'j1', 'j2', 'j3')]; ans = worked(i)
    await asyncio.to_thread(noted, i, v)
    if ans: await asyncio.to_thread(set_aside, i, v)
    if all((q / n).exists() for n in names): return True
    if v != 'human' and not (d / 'sub').exists():
        t0 = time.time()
        while not (q / 'sub.tar.zst').exists():
            if time.time() - t0 > B.wait * 60: print('no work yet', i, v, flush=True); return False
            await asyncio.sleep(20)
        await asyncio.sleep(3); d.mkdir(parents=True, exist_ok=True); rc, o, e = await R.sh('tar', '-I', 'zstd -d', '-xf', q / 'sub.tar.zst', '-C', d)
        if rc: print('tar', i, v, e[-200:], flush=True); return False
    for n in names + [f'g3{B.sfx}/clean']:
        if (q / n).exists() and not (d / n).exists(): (d / n).parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(q / n, d / n)
    if not await R.views(i, v): print('no views', i, v, flush=True); return False
    occ = R.D['occ'][R.T[i]['occ']]; ok = await N.grade3(i, v, g, occ, B.sfx, ans)
    for n in names + [f'g3{B.sfx}/clean']:
        if (d / n).exists(): save(i, v, n)
    print(time.strftime('%T'), i, v, 'ok' if ok else 'FAILED', flush=True); return ok


async def work_of(i, v):
    """the piece and its readable copies on this machine"""
    d = R.TASKS / str(i) / v; q = SH / 'r' / str(i) / v
    if v != 'human' and not (d / 'sub').exists():
        if not (q / 'sub.tar.zst').exists(): return False
        d.mkdir(parents=True, exist_ok=True); rc, o, e = await R.sh('tar', '-I', 'zstd -d', '-xf', q / 'sub.tar.zst', '-C', d)
        if rc: return False
    return await R.views(i, v)


async def side(i, v, k, g):
    """one vote: the same request answered by a professional and by an AI, as A and B; the order alternates between votes"""
    f = SH / 'r' / str(i) / f'side3_human_{v}_{k}.json'; b = R.TASKS / str(i); occ = R.D['occ'][R.T[i]['occ']]; flip = int(hashlib.sha1(f'{i}human{v}'.encode()).hexdigest(), 16) % 2
    if f.exists(): return True
    a, c = (v, 'human') if (k + flip) % 2 else ('human', v)
    def build():
        box = b / f'box_side_{v}_{k}'; shutil.rmtree(box, ignore_errors=True); box.mkdir(); shutil.copy(b / 'a/assignment/brief.md', box / 'brief.md'); shutil.copytree(b / 'a/assignment/inputs', box / 'inputs')
        for n, x in (('A', a), ('B', c)):
            shutil.copytree(b / x / 'sub', box / n / 'submission'); shutil.copytree(b / x / 'views', box / n / 'views'); ix = box / n / 'views/index.json'; m = json.loads(ix.read_text()); m.pop('note.md', None); ix.write_text(json.dumps(m))
            for y in [box / n / 'submission/note.md', *(box / n / 'views').glob('note.md*')]: y.unlink(missing_ok=True)
        return box
    la, lb = (N.listing(b / x).replace('submission/: ', f'{n}/submission/: ', 1).replace('views/: ', f'{n}/views/: ', 1) for n, x in (('A', a), ('B', c)))
    for t in range(3):
        r = await common.run_agent(Z.side_prompt(occ, la, lb), system=Z.SYSTEM, effort='high', tools=R.TOOLS, schema=Z.SIDE_SCHEMA, box=build, timeout=2400, tag=f'side3:{v}:{k}:{i}', gate=g.at(0), meta={'stage': 'side', 'variant': f'human-{v}', 'task': i}, retries=4); shutil.rmtree(b / f'box_side_{v}_{k}', ignore_errors=True)
        if r and r['ok']: f.write_text(json.dumps(dict(r['structured'], A=a, B=c, secs=round(r['secs'])), ensure_ascii=False)); return True
    print('no vote', i, v, k, flush=True); return False


async def sides(i, g):
    await asyncio.to_thread(setup, i); V = [v for v in B.variants.split(',') if v != 'human']; have = await asyncio.gather(*(work_of(i, v) for v in ['human', *V]))
    if not have[0]: print('no professional work', i, flush=True); return [False]
    r = await asyncio.gather(*(side(i, v, k, g) for v, h in zip(V, have[1:]) if h for k in range(1, B.side + 1))); print(time.strftime('%T'), i, sum(r), 'votes', flush=True); return r


async def one(i, g):
    try:
        if B.side: return await sides(i, g)
        await asyncio.to_thread(setup, i); return await asyncio.gather(*(piece(i, v, g) for v in B.variants.split(',')))
    except Exception: print(i, traceback.format_exc()[-700:], flush=True); return [False]


async def main():
    g = R.Gate(B.conc)
    async def tick():
        while True: g.wake(); await asyncio.sleep(3)
    t = asyncio.create_task(tick()); r = await asyncio.gather(*(one(i, g) for i in IDS)); t.cancel(); print(time.strftime('%T'), 'ALL DONE', sum(all(x) for x in r), 'of', len(r), flush=True)
asyncio.run(main())
