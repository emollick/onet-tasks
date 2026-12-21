"""One piece of the factory outside the lists, on any machine, with the program, the prompts, the graders and the rules as they are: either it goes on from where its machine gave it up, or it begins here.
usage: go_on.py <stage> <id> --name <this machine, such as m7> [--long] [--dry] [--from <machine>] [--grade F2]
--long   the limits for long computations (long.py: six hours for a revision, three for reviewers and graders, no limit on processor time), for a piece that ran OUT OF TIME or stands on the long list. Start it with "nice -n 19" beside other work
--dry    only says what it would do: programs, limits, finished steps, marks
--from   the piece was given up on another machine, which packed its folder: tar -I 'zstd -6' -cf /mnt/shared/factory/trial/<machine>/<id>.tar.zst -C /home/study/factory/<stage>/tasks <id>. That machine's mark is taken away
--grade  only the grading of that version. Nothing goes into the stage
The piece gets a folder of its own, /home/study/go_on/<stage>.<id> (a copy of this machine's folder of the piece, if there is one). Finished steps are kept there, so after a restart of the machine start the same command again. The result goes into the stage as from every machine. Every answer of the checker is kept in answers/.
Used first for 9307 and 16368 (Dec 13, see PLAN.md, "Seen while it runs", 4 and 5)"""
import asyncio, json, os, pathlib, shutil, subprocess, sys, time
a = sys.argv[1:]; val = lambda k, d=None: a[a.index(k) + 1] if k in a else d; STAGE, i = a[0], int(a[1]); NAME = val('--name'); LONG = '--long' in a; DRY = '--dry' in a; only = val('--grade'); far = val('--from'); assert NAME, 'say which machine this is: --name m7'
S = pathlib.Path('/mnt/shared/factory'); SH = S / STAGE; B = next(b for b in (pathlib.Path('/home/study/factory_long'), pathlib.Path('/home/study/factory')) if (b / 'code/factory.py').exists()); ROOT = pathlib.Path(os.environ.get('GO_ON', '/home/study/go_on')) / f'{STAGE}.{i}'; to = ROOT / 'tasks' / str(i); (ROOT / 'tasks').mkdir(parents=True, exist_ok=True)
if not to.exists():
    part = ROOT / 'tasks' / f'.{i}.part'; shutil.rmtree(part, ignore_errors=True); part.mkdir(); own = B / STAGE / 'tasks' / str(i)
    if far: subprocess.run(['tar', '-I', 'zstd -d', '-xf', S / 'trial' / far / f'{i}.tar.zst', '-C', part], check=True); (part / str(i)).rename(to)
    elif own.exists(): shutil.copytree(own, part / str(i), symlinks=True); (part / str(i)).rename(to)
    shutil.rmtree(part, ignore_errors=True)
os.environ.update(ONET_ROOT=str(ROOT), ONET_CODE=f'{B}/run'); sys.argv = ['factory.py', '--order', f'{SH}/order.json', '--name', NAME, '--shared', str(SH), '--conc', '6', '--keep']; sys.path[:0] = [f'{B}/code']; sys.path.append(str(S / 'code')); sys.dont_write_bytecode = True
if LONG: import long as longer   # changes the limits of factory.py, and nothing else
import factory as F
OUT = ROOT / 'answers'; OUT.mkdir(exist_ok=True); ask = F.common.run_agent
async def kept(prompt, **k):
    r = await ask(prompt, **k)
    if (k.get('meta') or {}).get('stage') == 'check': (OUT / f"{i}.{k['meta']['variant']}.{round(time.time())}.json").write_text(json.dumps(dict(prompt=prompt, structured=r and r['structured'], ok=r and r['ok'], error=r and r['error'], result=r and r['result']), ensure_ascii=False, indent=1)); x = r and r['structured']; print(time.strftime('%T'), 'checker: rulings for', x and [y['n'] for y in x['rulings']], 'worked answers', x and [y['n'] for y in x.get('answers', [])], flush=True)
    return r
F.common.run_agent = kept
mark = SH / 'c' / f'{i}.{NAME}'; others = [p.name.split('.', 1)[1] for p in (SH / 'c').glob(f'{i}.*') if p.name != mark.name]
def same_programs():
    """are these the programs of the pieces that are finished? The newest record of ten"""
    q = [p for p in os.scandir(SH / 'r') if p.name[0].isdigit()][:10]
    if not q: return 'no finished piece to compare with'
    m = json.loads(pathlib.Path(max(q, key=lambda p: p.stat().st_mtime).path).read_text())['made']; return {k: m.get(k) == v for k, v in F.MADE.items() if k not in ('long',)}
def state(): return sorted(str(p.relative_to(to)) for p in to.rglob('*') if p.is_file() and (p.name in ('ok', 'same') or p.name.startswith('review_')) and p.relative_to(to).parts[0] != 'a') if to.exists() else 'nothing yet, it begins with the first try of the run'
def say(g, **more):
    """a sign of life in the shared folder, once a minute: factory/go_on/<stage>.<id>.<machine>.json"""
    try:
        d = S / 'go_on'; d.mkdir(exist_ok=True); f = d / f'{STAGE}.{i}.{NAME}.json'; t = f.with_name('.' + f.name + '.part'); t.write_text(json.dumps(dict(stage=STAGE, id=i, machine=NAME, t=round(time.time()), began=BEGAN, agents=g.active, steps=state(), load=open('/proc/loadavg').read().split()[:3], **more))); os.replace(t, f)
    except OSError: pass
BEGAN = round(time.time())
async def beat(g):
    """what keeper does in factory.py, with a sign of life of its own"""
    n = 0
    while True:
        g.wake(); await asyncio.sleep(3); n += 1
        if n % 10 == 0: await asyncio.to_thread(F.R.reap)
        if n % 20 == 1: await asyncio.to_thread(say, g)
async def main():
    q = same_programs(); print(time.strftime('%F %T'), STAGE, i, 'on', NAME, '| programs as in the finished pieces:', q if isinstance(q, str) else all(q.values()) or [k for k, v in q.items() if not v], '| limits:', F.MADE.get('long', 'the ordinary ones'), '| finished steps:', state(), '| marks of others:', others, flush=True)
    if DRY: return
    g = F.R.Gate(6); b = asyncio.create_task(beat(g))
    if only: print('graded:', await F.graded(i, only, g)); return
    gone = {p.stem for p in (SH / 'failed').glob('*.jsonl') for l in p.read_text().splitlines() if json.loads(l)['id'] == i}
    if set(others) - ({far} & gone): sys.exit(f'{others} has begun this piece')
    mark.touch(); [(SH / 'c' / f'{i}.{m}').unlink(missing_ok=True) for m in others]; w = to / 'why_failed.txt'
    why = None
    for k in range(3):
        if await F.R.one(i, g): print(time.strftime('%T'), 'FINISHED', i, flush=True); why = None; break
        why = w.read_text() if w.exists() else '?'; print(time.strftime('%T'), 'NOT FINISHED', i, why[-300:], flush=True)
        if 'OUT OF TIME' in why or why.startswith('NOT USABLE'): break
        await asyncio.sleep(45)
    L = SH / 'logs' / NAME; L.mkdir(parents=True, exist_ok=True); shutil.copyfile(ROOT / 'ledger.jsonl', L / f'go_on.{i}.jsonl'); b.cancel(); say(g, ended=True, finished=why is None, why=why and why[-300:])
asyncio.run(main())
