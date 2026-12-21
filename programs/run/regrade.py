"""Grade finished tasks again, this time with the message that came back with the files in the graders' folder (since 2026-12-11 13:00Z; which tasks: message.py).
The assignment, the attempt, the hours and the hurried and spoiled twins stay as they are. The two inspectors, the checker, the three judges and the three judges of what is left work as in the run (run2.py, judge3.py, judge4.py, imported and not changed);
the only difference is the file message.md in their folder and one line that says what it is. The first grading stays in the archive as real/g3nomsg.

usage: ONET_ROOT=<local folder> REGRADE_FROM=/mnt/shared/run2 [ONET_LEVEL=hard] python3 regrade.py --order <ids.json> --name m1 --shared <results folder> --conc 30
The results go to <results folder>/t and /s in the form of the run's own archives. merge (below) puts them in the place of the first ones and keeps those in <from>/t_nomsg and <from>/s_nomsg.
       python3 regrade.py merge <results folder> <from>"""
import asyncio, hashlib, json, os, pathlib, shutil, sys, time
if len(sys.argv) > 1 and sys.argv[1] == 'merge':
    NEW, OLD = map(pathlib.Path, sys.argv[2:4]); n = 0
    for k in ('t_nomsg', 's_nomsg'): (OLD / k).mkdir(exist_ok=True)
    for f in sorted((NEW / 't').glob('*.tar.zst')):
        i = f.name.split('.')[0]; s = NEW / 's' / f'{i}.tar'
        if i.startswith('.') or not s.exists() or (OLD / 't_nomsg' / f.name).exists(): continue
        for kind, x in (('s', s), ('t', f)):
            keep = OLD / f'{kind}_nomsg' / x.name; tmp = keep.with_name(f'.{x.name}.part'); shutil.copyfile(OLD / kind / x.name, tmp); os.replace(tmp, keep)
            tmp = OLD / kind / f'.{x.name}.part'; shutil.copyfile(x, tmp); os.replace(tmp, OLD / kind / x.name)
        n += 1
    print(n, 'tasks put in place'); sys.exit()
FROM = pathlib.Path(os.environ['REGRADE_FROM']); sys.path.insert(0, os.environ.get('ONET_CODE', '/home/study/onetcode'))
import run2 as M, run_all as R
M.CODE['regrade.py'] = hashlib.sha1(pathlib.Path(__file__).read_bytes()).hexdigest()[:10]; M.CODE['message'] = True
R.picked = lambda i, n: False  # no new twins
if not M.MSG: M.add_line()  # run2.py does it by itself for demanding work since 2026-12-12 01:10Z
plain = M.box


def box(i, v, name):
    b0 = plain(i, v, name)
    def build(): b = b0(); shutil.copy(R.TASKS / str(i) / v / 'sub/note.md', b / 'message.md'); return b
    return build


async def author(i, g):
    """unpack the finished task and set its first grading aside"""
    d = R.TASKS / str(i); real = d / 'real'
    if (d / 'a/ok').exists() and (real / 'g3nomsg').exists(): return True
    shutil.rmtree(d, ignore_errors=True)
    async with R.CPU: rc, o, e = await R.sh('tar', '-I', 'zstd -d', '-xf', FROM / 't' / f'{i}.tar.zst', '-C', R.TASKS)
    if rc or not (d / 'a/ok').exists() or not (real / 'sub/note.md').exists(): d.mkdir(exist_ok=True); (d / 'why_failed.txt').write_text(f'tar: {rc} {e.decode(errors="replace")[-300:]}'); return False
    h = pathlib.Path('/mnt/shared/time') / ('h' if M.HARD else 'e') / f'{i}.hours.json'; q = d / 'a/hours'
    if not (q / '3.json').exists() and h.exists():  # tasks finished before 03:35Z have their hours there
        q.mkdir(exist_ok=True)
        for k, x in enumerate(json.loads(h.read_text())['votes']): (q / f'{k + 1}.json').write_text(json.dumps(x, ensure_ascii=False))
    shutil.rmtree(d / 'site', ignore_errors=True); (d / 'version.json').rename(d / 'version_first.json'); (real / 'g3').rename(real / 'g3nomsg'); return True


async def grade(i, v, g, sfx=''):
    ok = await first(i, v, g, sfx)
    if ok: (R.TASKS / str(i) / v / f'g3{sfx}/clean').write_text('graded with the message that came back with the files (message.md)')
    return ok


async def finish(i):
    """the site's record is made anew and marked; a time answer that stood in the shared folder time/ is not needed any more"""
    base = R.TASKS / str(i)
    if not (base / 'site/rec.json').exists():
        async with R.CPU: rc, o, e = await R.sh(sys.executable, R.W / 'siterec2.py', base, base / 'site')
        if rc: (base / 'why_failed.txt').write_text(f'site record: {rc} {e.decode(errors="replace")[-600:]}'); return False
        f = base / 'site/rec.json'; r = json.loads(f.read_text()); r['msg'] = 1; f.write_text(json.dumps(r, ensure_ascii=False))
    return await last(i)


def copy_logs():
    """the ledger and the log of a helper machine outlive it (goall.sh)"""
    if R.A.name == 'm1': return
    q = pathlib.Path('/mnt/shared/logs') / R.ROOT.name / R.A.name
    try:
        q.mkdir(parents=True, exist_ok=True)
        for n in ('ledger.jsonl', 'run.log'):
            if (R.ROOT / n).exists(): shutil.copyfile(R.ROOT / n, q / n)
    except OSError as x: print(time.strftime('%T'), 'log not copied:', repr(x)[:120], flush=True)


first, last = R.grade, R.finish; M.box = box; R.author, R.grade, R.finish = author, grade, finish; M.copy_logs = copy_logs
if __name__ == '__main__': asyncio.run(M.main())
