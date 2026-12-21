"""Do graders who have the AI's message still find mistakes that were planted on purpose? (asked for by the paper's thread on 2026-12-12; the 155 pieces of the first round were graded without the message)
Takes new demanding tasks (after position 837 of order.json, graded once, with the message), plants three mistakes in the finished work with the first round's prompt (one serious, two moderate; the prompt also asks for the message to be changed where it repeats what was changed),
and has the spoiled piece graded like every other: two inspectors, a checker, three judges, three judges of what is left, all with message.md. The careful piece keeps the grading it has. Nobody is told.
Which tasks: the first 50 by the SHA-1 of "planted<id>" that have a result of our model alone (pick). Records in the form of the first round's: twins.doctored and planted in rec.json, real/ and doctored/ in the archive.
usage: planted_msg.py pick [50]      writes /mnt/shared/regrade/planted/order.json and plan.json (for m1)
       ONET_ROOT=/home/study/regrade_planted ONET_LEVEL=hard python3 planted_msg.py --order /mnt/shared/regrade/planted/order.json --name m1 --shared /mnt/shared/regrade/planted --conc 24"""
import asyncio, hashlib, json, os, pathlib, shutil, sys, time, traceback
P = pathlib.Path('/mnt/shared'); FROM = P / 'run3'; SHARED = P / 'regrade/planted'
if len(sys.argv) > 1 and sys.argv[1] == 'pick':
    import tarfile
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 50; order = json.load(open(P / 'code/order.json'))[838:]; L = sorted(order, key=lambda i: hashlib.sha1(f'planted{i}'.encode()).hexdigest()); out = []; left = []
    for i in L:
        if len(out) == n: break
        f = FROM / 's' / f'{i}.tar'
        if not f.exists() or not (FROM / 't' / f'{i}.tar.zst').exists(): left.append([i, 'no result']); continue
        with tarfile.open(f) as t: r = json.loads(t.extractfile(next(m for m in t.getmembers() if m.name.endswith('rec.json'))).read())
        if r.get('msg') != 1 or r.get('twins') or set(r.get('models') or []) != {'claude-opus-5-6'}: left.append([i, 'not a new one of our model alone']); continue
        out.append(i)
    SHARED.mkdir(parents=True, exist_ok=True); (SHARED / 'order.json').write_text(json.dumps(out)); (SHARED / 'plan.json').write_text(json.dumps({'m1': {'ranges': [[0, len(out)]], 'conc': 24, 'authors': True}})); (SHARED / 'passed_over.json').write_text(json.dumps(left))
    print(len(out), 'tasks,', len(left), 'passed over', left[:6]); sys.exit()
sys.path.insert(0, os.environ.get('ONET_CODE', '/home/study/onetcode')); assert os.environ.get('ONET_LEVEL') == 'hard'
import run2 as M, run_all as R
assert M.MSG; M.CODE['planted_msg.py'] = hashlib.sha1(pathlib.Path(__file__).read_bytes()).hexdigest()[:10]; M.copy_logs = lambda: None


async def ready(i):
    """unpack the finished task. Its grading stays as it is"""
    d = R.TASKS / str(i)
    if (d / 'a/ok').exists() and (d / 'real/g3/j3.json').exists(): return True
    shutil.rmtree(d, ignore_errors=True)
    async with R.CPU: rc, o, e = await R.sh('tar', '-I', 'zstd -d', '-xf', FROM / 't' / f'{i}.tar.zst', '-C', R.TASKS)
    if rc or not (d / 'real/g3/j3.json').exists() or not (d / 'real/sub/note.md').exists(): d.mkdir(exist_ok=True); (d / 'why_failed.txt').write_text(f'tar: {rc} {e.decode(errors="replace")[-300:]}'); return False
    shutil.rmtree(d / 'site', ignore_errors=True); (d / 'version.json').rename(d / 'version_first.json'); return True


async def one(i, g):
    if (R.SH / 't' / f'{i}.tar.zst').exists(): return True
    t0 = time.time(); occ = R.D['occ'][R.T[i]['occ']]; why = '?'
    try: ok = await ready(i) and await R.attempt(i, 'doctored', g) and await R.views(i, 'doctored') and await M.grade3(i, 'doctored', g, occ, '', M.worked(i)) and await R.views(i, 'real') and await M.finish(i)
    except Exception: ok = False; (R.TASKS / str(i) / 'why_failed.txt').write_text(traceback.format_exc()[-1500:])
    if not ok: w = R.TASKS / str(i) / 'why_failed.txt'; why = w.read_text()[:300] if w.exists() else why
    R.STAT['done'] += bool(ok); R.STAT['fails'] = [f for f in R.STAT['fails'] if f[0] != i] + ([] if ok else [[i, why]]); R.STAT['failed'] = len(R.STAT['fails']); print(time.strftime('%T'), i, 'ok' if ok else 'FAILED ' + why.replace('\n', ' ')[:200], round(time.time() - t0), 's', flush=True); return bool(ok)


R.one = one
if __name__ == '__main__': asyncio.run(M.main())
