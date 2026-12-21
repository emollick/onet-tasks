"""Asks the third question about time (judge5.py) for the pieces of work on a list: where the judges left nothing to do although a mistake that matters was confirmed, how long does it take to put that right?
usage: fix5.py [--list /mnt/shared/fix/list.json] [--conc 30] [--loop MINUTES] [--only e,h] [--part 0/1]
The list is made by fixlist.py: {"set": e | h | e1 | h1 | gdp, "id", "key", "msg": the graders had the AI's message, "v": variant (of a GDPval piece, or weak, doctored, again), "mistakes": [texts]}. e, h: the grading that counts now (run2/t, run3/t). e1, h1: the first grading of a piece that was graded again (t_nomsg). e2, e3, h2: a second grading that is not in its place yet (regrade/; fixahead.py). e4, h4: the same work graded once more, which only tests the graders (twice_msg.py).
result: /mnt/shared/fix/<e|h|gdp>/<id>.<key>.json = {"votes": [three answers], "mistakes": [texts], ...}. The key names the list of mistakes (judge5.key), so a grading finds its own answers."""
import argparse, asyncio, collections, hashlib, json, os, pathlib, shutil, sys, time, traceback, urllib.parse, urllib.request
ap = argparse.ArgumentParser(); ap.add_argument('--list', default='/mnt/shared/fix/list.json'); ap.add_argument('--conc', type=int, default=30); ap.add_argument('--root', default='/home/study/fix5'); ap.add_argument('--loop', type=int, default=0, help='minutes to keep looking at the list for more'); ap.add_argument('--only', default=''); ap.add_argument('--part', default='0/1'); ap.add_argument('--keep', action='store_true'); ap.add_argument('--out', default='/mnt/shared/fix'); B = ap.parse_args()
W = pathlib.Path(os.environ.get('ONET_CODE') or pathlib.Path(__file__).resolve().parent); os.chdir(W); sys.path.insert(0, str(W)); os.environ['ONET_ROOT'] = B.root; os.environ.pop('ONET_LEVEL', None); sys.argv = ['run2.py', '--order', 'order.json', '--name', 'fix5', '--shared', B.root + '/sh']
import run2 as N, run_all as R, common, judge4 as J4, judge5 as J5
P = pathlib.Path('/mnt/shared'); OUT = pathlib.Path(B.out); CODE = hashlib.sha1((W / 'judge5.py').read_bytes()).hexdigest()[:10]; HF = 'https://huggingface.co/datasets/openai/gdpval/resolve/main/'; k_, n_ = map(int, B.part.split('/'))
ARC = {'e': P / 'run2/t', 'h': P / 'run3/t', 'e1': P / 'run2/t_nomsg', 'h1': P / 'run3/t_nomsg', 'e2': P / 'regrade/everyday_all/t', 'e3': P / 'regrade/check/t', 'h2': P / 'regrade/demanding/t', 'e4': P / 'regrade/twice_e/t', 'h4': P / 'regrade/twice_h/t'}; room = asyncio.Semaphore(max(6, B.conc * 3 // 4)); STATE = collections.Counter()
G = {r['id']: r for r in json.load(open(W / 'gdpval.json'))}; code = {o['title']: c for c, o in R.D['occ'].items()}; code['Buyers and Purchasing Agents'] = '13-1023.00'
place = lambda x: OUT / x['set'][0 if x['set'] != 'gdp' else slice(None)] / f"{x['id']}.{x['key']}.json"


def fetch(path, dest):
    if dest.exists(): return
    dest.parent.mkdir(parents=True, exist_ok=True)
    for k in range(4):
        try:
            with urllib.request.urlopen(HF + urllib.parse.quote(path), timeout=120) as r: b = r.read()
            dest.write_bytes(b); return
        except Exception as x: err = x; time.sleep(3 * (k + 1))
    raise err


async def bring(x, n):
    """the request, its files and the work, in a folder of this machine. n: the folder's name. -> the variant's name there"""
    b = R.TASKS / n; shutil.rmtree(b, ignore_errors=True); b.mkdir(parents=True)
    if x['set'] == 'gdp':
        g = G[x['id']]; a = b / 'a/assignment'; (a / 'inputs').mkdir(parents=True); (a / 'brief.md').write_text(g['prompt']); q = P / 'gdp/r' / str(x['id']) / x['v']; d = b / x['v']; d.mkdir()
        for p in g['ref']: await asyncio.to_thread(fetch, p, a / 'inputs' / p.rsplit('/', 1)[-1])
        if x['v'] == 'human':
            for p in g['dl']: await asyncio.to_thread(fetch, p, d / 'sub' / p.rsplit('/', 1)[-1])
        else:
            rc, o, e = await R.sh('tar', '-I', 'zstd -d', '-xf', q / 'sub.tar.zst', '-C', d)
            if rc: raise RuntimeError(f'tar: {e[-200:]}')
        c = json.loads((q / x.get('g3', 'g3') / 'c.json').read_text())
    else:
        t = b / 'x'; t.mkdir()
        async with R.CPU: rc, o, e = await R.sh('tar', '-I', 'zstd -d', '-xf', ARC[x['set']] / f"{x['id']}.tar.zst", '-C', t)
        if rc: raise RuntimeError(f'tar: {e[-200:]}')
        for y in (t / str(x['id'])).iterdir(): y.rename(b / y.name)
        v = x.get('v') or 'real'; u = 'real' if v == 'again' else v  # again: the same work, graded a second time; weak, doctored: the hurried and the spoiled version
        c = json.loads((b / u / ('g3b' if v == 'again' else 'g3') / 'c.json').read_text())
    if J5.key([m['what'] for m in c['mistakes'] if m['matters']]) != x['key']: raise LookupError('the archive holds another grading than the list')
    return x['v'] if x['set'] == 'gdp' else u


def box(n, v, name, msg):
    """the folder of the first judges (run2.py), with the message where they had it"""
    b0 = N.box(n, v, name)
    def build():
        b = b0()
        if msg: shutil.copy(R.TASKS / n / v / 'sub/note.md', b / 'message.md')
        return b
    return build


async def one(x, g):
    f = place(x); n = f"{x['set']}_{x['id']}_{x['key']}"
    if f.exists(): return True
    async with room:
        try:
            if f.exists(): return True  # another program did it meanwhile
            v = await bring(x, n); d = R.TASKS / n / v
            if not await R.views(n, v): print('no views', n, flush=True); return False
            occ = R.D['occ'][code[G[x['id']]['occ']] if x['set'] == 'gdp' else R.T[int(x['id'])]['occ']]; q = J5.prompt(occ, N.listing(d), x['mistakes'], bool(x.get('msg')))
            async def vote(k):
                for t in range(3):
                    r = await common.run_agent(q, system=J5.SYSTEM, effort='high', tools=R.TOOLS, schema=J5.SCHEMA, box=box(n, v, f'f{k}', x.get('msg')), timeout=2400, tag=f"f{k}:{v}:{x['set']}:{x['id']}", gate=g.at(0), meta={'stage': 'fix', 'task': x['id'], 'set': x['set']}, retries=4); shutil.rmtree(d / f'box_f{k}', ignore_errors=True)
                    if r and r['ok'] and J5.sound(r['structured'], len(x['mistakes'])) and set(r['rec'].get('models') or ['claude-opus-5-6']) == {'claude-opus-5-6'}: return dict(r['structured'], secs=round(r['secs']), out=r['rec']['out'])
                    print('not counted', n, k, t, json.dumps((r or {}).get('structured'))[:300], (r or {}).get('rec', {}).get('models'), str((r or {}).get('error'))[:200], flush=True)
            votes = await asyncio.gather(*(vote(k + 1) for k in range(J5.N_FIX)))
            if not all(votes): print('votes missing', n, flush=True); return False
            f.parent.mkdir(parents=True, exist_ok=True); y = f.with_name(f'.{f.name}.{os.getpid()}.part'); y.write_text(json.dumps(dict(votes=votes, mistakes=x['mistakes'], set=x['set'], msg=int(bool(x.get('msg'))), **(dict(v=x['v']) if x.get('v') else {}), code=CODE, t=round(time.time())), ensure_ascii=False)); y.unlink() if f.exists() else os.replace(y, f); STATE['done'] += 1; print(time.strftime('%T'), STATE['done'], n, [J5.minutes(z) for z in votes], flush=True); return True
        except Exception as e: STATE['failed'] += 1; print(n, traceback.format_exc()[-500:], flush=True); return False
        finally:
            if not B.keep: shutil.rmtree(R.TASKS / n, ignore_errors=True)


async def main():
    g = R.Gate(B.conc)
    async def tick():
        while True:
            try: g.max = int(open(B.root + '/conc').read()); g.cur = min(g.cur, g.max) if g.cur > g.max else max(g.cur, g.max * .6)  # the number of agents can be changed while it runs: write it to <root>/conc
            except (OSError, ValueError): pass
            g.wake(); await asyncio.sleep(3)
    t = asyncio.create_task(tick()); seen = {}; end = time.time() + B.loop * 60; jobs = []
    while True:
        try: L = json.loads(pathlib.Path(B.list).read_text())
        except (OSError, ValueError): L = []
        for x in L:
            a = (x['set'], str(x['id']), x['key'])
            if (a in seen and not (seen[a].done() and not seen[a].result() and time.time() - seen[a].began > 1500)) or B.only and x['set'] not in B.only.split(',') or int(hashlib.sha1(str(x['id']).encode()).hexdigest(), 16) % n_ != k_ or place(x).exists(): continue
            seen[a] = asyncio.create_task(one(x, g)); seen[a].began = time.time()
        if time.time() > end: break
        await asyncio.sleep(60)
    r = await asyncio.gather(*seen.values()); t.cancel(); print(time.strftime('%T'), 'ALL DONE', sum(r), 'of', len(r), flush=True)
asyncio.run(main())
