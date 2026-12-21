"""GDPval pieces by AIs graded again with the message that came back with the files (message.md), so that the comparison with professionals follows the same rule as the O*NET tasks since 2026-12-12 (asked for by the paper's thread).
The nine requests that want something said in the reply have this grading already (paper/gdp_note). Professionals' pieces have no message and keep their one grading. First gradings stay where they are (gdp/r/<id>/<variant>/g3).
Same steps and prompts as the run (grade3 of run2.py): two inspectors, a checker, three judges, three judges of what is left. Nothing tells the graders that a piece was graded before.
usage: gdp_again.py [--variants real,op45,op47] [--conc 24] [--ids 900000,...]      results: /mnt/shared/regrade/gdp/<id>/<variant>/{i1,i2,c,j1,j2,j3,t1,t2,t3}.json and clean"""
import argparse, asyncio, json, os, pathlib, shutil, sys, time, traceback, urllib.parse, urllib.request
ap = argparse.ArgumentParser(); ap.add_argument('--ids', default=''); ap.add_argument('--variants', default='real,op45,op47'); ap.add_argument('--conc', type=int, default=24); ap.add_argument('--root', default='/home/study/gdp/again'); B = ap.parse_args()
W = pathlib.Path(__file__).resolve().parent; os.chdir(W); sys.path.insert(0, str(W)); os.environ['ONET_ROOT'] = B.root; os.environ.pop('ONET_LEVEL', None); sys.argv = ['run2.py', '--order', 'order.json', '--name', 'gdp', '--shared', B.root + '/sh']
import run2 as N, run_all as R
assert not N.MSG; N.MSG = True; N.add_line()  # grade3 and box look at N.MSG when an agent starts
SH = pathlib.Path('/mnt/shared/gdp'); OUT = pathlib.Path('/mnt/shared/regrade/gdp'); DONE = pathlib.Path('/mnt/shared/paper/gdp_note'); G = {r['id']: r for r in json.load(open(W / 'gdpval.json'))}; HF = 'https://huggingface.co/datasets/openai/gdpval/resolve/main/'
code = {o['title']: c for c, o in R.D['occ'].items()}; code['Buyers and Purchasing Agents'] = '13-1023.00'; NAMES = ('i1', 'i2', 'c', 'j1', 'j2', 'j3', 't1', 't2', 't3')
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
    g = G[i]; a = R.TASKS / str(i) / 'a/assignment'; (a / 'inputs').mkdir(parents=True, exist_ok=True); (a / 'brief.md').write_text(g['prompt']); R.T[i] = dict(id=i, occ=code[g['occ']], text=g['prompt'][:200])
    for p in g['ref']: fetch(p, a / 'inputs' / p.rsplit('/', 1)[-1])


def worked(i):
    x = json.loads((SH / 'r' / str(i) / 'a/key/guide.json').read_text())['answers']; x = x if isinstance(x, list) else [x]
    return [a if isinstance(a, str) else json.dumps(a, ensure_ascii=False) for a in x][:10]


async def piece(i, v, g):
    d = R.TASKS / str(i) / v; q = SH / 'r' / str(i) / v; out = OUT / str(i) / v
    if (DONE / str(i) / v / 'clean').exists() or all((out / f'{n}.json').exists() for n in NAMES): return True
    if not (q / 'sub.tar.zst').exists() or not (q / 'g3/j3.json').exists(): print('not graded before', i, v, flush=True); return None
    if not (d / 'sub').exists():
        d.mkdir(parents=True, exist_ok=True); rc, o, e = await R.sh('tar', '-I', 'zstd -d', '-xf', q / 'sub.tar.zst', '-C', d)
        if rc: print('tar', i, v, e[-200:], flush=True); return False
    if not (d / 'sub/note.md').exists(): print('no message', i, v, flush=True); return None
    if not await R.views(i, v): print('no views', i, v, flush=True); return False
    ok = await N.grade3(i, v, g, R.D['occ'][R.T[i]['occ']], '', worked(i)); p = d / 'g3'
    if ok:
        out.mkdir(parents=True, exist_ok=True)
        for n in NAMES: shutil.copyfile(p / f'{n}.json', out / f'{n}.json')
        shutil.copyfile(p / 'clean', out / 'clean'); shutil.rmtree(d, ignore_errors=True)
    print(time.strftime('%T'), i, v, 'ok' if ok else 'FAILED', flush=True); return ok


async def main():
    g = R.Gate(B.conc); room = asyncio.Semaphore(max(4, B.conc // 2)); n = [0, 0, 0]
    async def tick():
        while True: g.wake(); await asyncio.sleep(3)
    async def one(i, v):
        async with room:
            for k in range(2):
                try: await asyncio.to_thread(setup, i); ok = await piece(i, v, g)
                except Exception: print(i, v, traceback.format_exc()[-700:], flush=True); ok = False
                if ok is not False: break
            n[0 if ok else 1 if ok is None else 2] += 1
    t = asyncio.create_task(tick()); await asyncio.gather(*(one(i, v) for v in B.variants.split(',') for i in IDS)); t.cancel(); print(time.strftime('%T'), 'ALL DONE:', n[0], 'graded,', n[1], 'without a message or a first grading,', n[2], 'failed', flush=True)
if __name__ == '__main__': asyncio.run(main())
