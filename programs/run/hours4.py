"""Are our estimates of a person's hours right? GDPval publishes no time for single tasks, but a summary for its 220 public ones (Table 3 of the paper: mean 9.49 hours, SD 13.75, min 0.5, quartiles 2.38, 5.00, 10.00, max 100), given by people in those jobs.
Here three agents, each alone, estimate the hours for each of the same 220 tasks, with the same words as in judge4.py, from the request and its files only. Nobody sees any work that was handed in.
usage: hours4.py [--conc 30] [--ids ..]     result: /mnt/shared/time/hours/<id>.json = {"votes": [{"hours", "why"}, ..]}"""
import argparse, asyncio, json, os, pathlib, shutil, sys, time, traceback, urllib.parse, urllib.request
ap = argparse.ArgumentParser(); ap.add_argument('--conc', type=int, default=30); ap.add_argument('--ids', default=''); ap.add_argument('--out', default='/mnt/shared/time/hours'); ap.add_argument('--root', default='/home/study/hours4'); ap.add_argument('--fetch', action='store_true', help='only download the files'); B = ap.parse_args()
W = pathlib.Path(__file__).resolve().parent; os.chdir(W); sys.path.insert(0, str(W)); os.environ['ONET_ROOT'] = B.root; sys.argv = ['run2.py', '--order', 'order.json', '--name', 'hours4', '--shared', B.root + '/sh']
import run_all as R, common, judge4 as J4
OUT = pathlib.Path(B.out); OUT.mkdir(parents=True, exist_ok=True); G = {r['id']: r for r in json.load(open(W / 'gdpval.json'))}; HF = 'https://huggingface.co/datasets/openai/gdpval/resolve/main/'
code = {o['title']: c for c, o in R.D['occ'].items()}; code['Buyers and Purchasing Agents'] = '13-1023.00'; IDS = [int(x) for x in B.ids.split(',')] if B.ids else sorted(G)
BIG = 80e6


def get(i):
    g = G[i]; b = R.ROOT / 'in' / str(i); (b / 'inputs').mkdir(parents=True, exist_ok=True); (b / 'brief.md').write_text(g['prompt']); skipped = []
    for p in g['ref']:
        n = p.rsplit('/', 1)[-1]; d = b / 'inputs' / n; u = HF + urllib.parse.quote(p)
        if d.exists(): continue
        for k in range(4):
            try:
                with urllib.request.urlopen(u, timeout=120) as r:
                    size = int(r.headers.get('content-length') or 0)
                    if size > BIG: skipped.append(f'{n} ({size / 1e6:.0f} MB)'); break
                    d.write_bytes(r.read()); break
            except Exception as x: err = x; time.sleep(3 * (k + 1))
        else: raise err
    if skipped: (b / 'inputs/LARGE_FILES.txt').write_text('These files also came with the request. They are too large to be copied here:\n' + '\n'.join(skipped) + '\n')
    return b


async def one(i, g):
    f = OUT / f'{i}.json'
    if f.exists(): return True
    try:
        b = await asyncio.to_thread(get, i)
        if B.fetch: return True
        occ = R.D['occ'][code[G[i]['occ']]]; names = sorted(p.name for p in (b / 'inputs').iterdir())
        async def vote(k):
            def build(): x = R.ROOT / 'box' / f'{i}_{k}'; shutil.rmtree(x, ignore_errors=True); shutil.copytree(b, x); return x
            for t in range(3):
                r = await common.run_agent(J4.hours_prompt(occ, names), system=J4.SYSTEM, effort='high', tools=R.TOOLS, schema=J4.HOURS_SCHEMA, box=build, timeout=1500, tag=f'hours{k}:{i}', gate=g.at(0), meta={'stage': 'hours', 'task': i}, retries=4); shutil.rmtree(R.ROOT / 'box' / f'{i}_{k}', ignore_errors=True)
                if r and r['ok'] and r['structured']['hours'] > 0: return dict(r['structured'], secs=round(r['secs']))
        V = await asyncio.gather(*(vote(k) for k in (1, 2, 3)))
        if not all(V): print('votes missing', i, flush=True); return False
        f.write_text(json.dumps(dict(votes=V, occ=G[i]['occ']), ensure_ascii=False)); print(time.strftime('%T'), i, [v['hours'] for v in V], flush=True); return True
    except Exception: print(i, traceback.format_exc()[-600:], flush=True); return False


async def main():
    g = R.Gate(B.conc)
    async def tick():
        while True: g.wake(); await asyncio.sleep(3)
    t = asyncio.create_task(tick()); room = asyncio.Semaphore(max(8, B.conc // 2))
    async def guarded(i):
        async with room: return await one(i, g)
    r = await asyncio.gather(*(guarded(i) for i in IDS)); t.cancel(); print(time.strftime('%T'), 'ALL DONE', sum(r), 'of', len(r), flush=True)
asyncio.run(main())
