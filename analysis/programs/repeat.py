"""A second assignment and a second attempt for a random 150 statements, as the paper's plan has it (analysis_plan_v1.md, section 4):
"a random 150 statements get a second, independent assignment and attempt, and the same 150 get a second attempt at the first assignment".
Only the author's step is different. The attempt, the inspectors, the checker, the judges, the hours and the records are those of the everyday run (run2.py, imported and not changed).

ONET_REPEAT=new     a new assignment for the same statement, from other random settings (place, month, employer, channel, tone, names), by an author who is not told of the first one
ONET_REPEAT=again   the first assignment, unpacked from run2/t without its attempt and its grades

usage: ONET_ROOT=<local folder> ONET_REPEAT=new|again python3 repeat.py --order <folder>/repeat_order.json --name m2 --shared /mnt/shared/paper/repeats/new|again
       gorep.sh does this for both. ONET_CODE: the machine's copy of the run's code (default /home/study/onetcode). What each machine takes is in <shared>/plan.json, as in the run."""
import asyncio, hashlib, os, pathlib, shutil, sys
ARM = os.environ['ONET_REPEAT']; assert ARM in ('new', 'again'), ARM
assert os.environ.get('ONET_LEVEL') != 'hard', 'everyday assignments only'
sys.path.insert(0, os.environ.get('ONET_CODE', '/home/study/onetcode'))
import run2 as M, run_all as R, seeds as S
FIRST = pathlib.Path('/mnt/shared/run2/t')
M.CODE['repeat.py'] = hashlib.sha1(pathlib.Path(__file__).read_bytes()).hexdigest()[:10]; M.CODE['arm'] = ARM
R.picked = lambda i, n: False  # no hurried or sabotaged twins here
assert not M.OLD.exists(), M.OLD  # or the author's step would take an earlier round's assignment


async def first_assignment(i, g):
    d = R.TASKS / str(i) / 'a'; old = FIRST / f'{i}.tar.zst'; why = R.TASKS / str(i) / 'why_failed.txt'
    if (d / 'ok').exists(): return True
    (R.TASKS / str(i)).mkdir(exist_ok=True)
    if not await asyncio.to_thread(old.exists): why.write_text('the first assignment is not finished yet'); return False
    async with R.CPU: rc, o, e = await R.sh('tar', '-I', 'zstd -d', '-xf', old, '-C', R.TASKS, f'{i}/a')
    if rc or not (d / 'ok').exists(): why.write_text(f'tar: {rc} {e.decode(errors="replace")[-300:]}'); shutil.rmtree(d, ignore_errors=True); return False
    return True


if ARM == 'new': seeds = S.seeds; M.S.seeds = lambda key: seeds(f'second-{key}')  # run2.author asks for seeds('everyday-<number>')
else: R.author = first_assignment
if __name__ == '__main__': asyncio.run(M.main())
