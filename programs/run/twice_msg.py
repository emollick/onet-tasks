"""Would the same work get the same answer from graders who look at it afresh? (planned on 2026-12-13, 07:55Z, for the method page and the paper; all earlier tests of this were made without the AI's message)
Finished work is graded once more, with the same prompts and with the AI's message, exactly like the grading that counts: two inspectors, a checker, three judges, three judges of what is left. Assignment, work and hours stay. Nobody is told.
Which tasks: at each level the first 150 by the SHA-1 of "twice<id>" that have a result of our model alone. The grading that counts stays in the archive as real/g3first; the new one is real/g3. NOTHING of this goes into run2 or run3: the grading on the map stays what it is.
usage: twice_msg.py pick [150]      writes /mnt/shared/regrade/twice_{e,h}/order.json and plan.json (for m1)
       REGRADE_FROM=/mnt/shared/run2 ONET_ROOT=/home/study/regrade_twice_e python3 twice_msg.py --order /mnt/shared/regrade/twice_e/order.json --name m1 --shared /mnt/shared/regrade/twice_e --conc 12
       demanding: run3, regrade_twice_h, twice_h and ONET_LEVEL=hard"""
import asyncio, hashlib, json, pathlib, shutil, sys
P = pathlib.Path('/mnt/shared')
if len(sys.argv) > 1 and sys.argv[1] == 'pick':
    import tarfile
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 150
    for k, run in (('e', 'run2'), ('h', 'run3')):
        ids = sorted((int(f.name.split('.')[0]) for f in (P / run / 's').glob('[0-9]*.tar')), key=lambda i: hashlib.sha1(f'twice{i}'.encode()).hexdigest()); out = []; left = []
        for i in ids:
            if len(out) == n: break
            if not (P / run / 't' / f'{i}.tar.zst').exists(): left.append([i, 'no archive']); continue
            with tarfile.open(P / run / 's' / f'{i}.tar') as t: r = json.loads(t.extractfile(next(m for m in t.getmembers() if m.name.endswith('rec.json'))).read())
            if r.get('msg') != 1 or set(r.get('models') or []) != {'claude-opus-5-6'}: left.append([i, f"message {r.get('msg')}, models {r.get('models')}"]); continue
            out.append(i)
        d = P / f'regrade/twice_{k}'; d.mkdir(parents=True, exist_ok=True); (d / 'order.json').write_text(json.dumps(out)); (d / 'plan.json').write_text(json.dumps({'m1': {'ranges': [[0, len(out)]], 'conc': 12, 'authors': True}})); (d / 'passed_over.json').write_text(json.dumps(left))
        print(k, len(ids), 'results;', len(out), 'tasks,', len(left), 'passed over', left[:6])
    sys.exit()
import regrade as G  # sets the graders' folder with message.md, the site record marked msg, and no new twins
M, R = G.M, G.R; M.CODE['twice_msg.py'] = hashlib.sha1(pathlib.Path(__file__).read_bytes()).hexdigest()[:10]


async def author(i, g):
    """unpack the finished task and set the grading that counts aside"""
    d = R.TASKS / str(i); real = d / 'real'
    if (d / 'a/ok').exists() and (real / 'g3first').exists(): return True
    shutil.rmtree(d, ignore_errors=True)
    async with R.CPU: rc, o, e = await R.sh('tar', '-I', 'zstd -d', '-xf', G.FROM / 't' / f'{i}.tar.zst', '-C', R.TASKS)
    if rc or not (d / 'a/ok').exists() or not (real / 'sub/note.md').exists() or not (real / 'g3/j3.json').exists(): d.mkdir(exist_ok=True); (d / 'why_failed.txt').write_text(f'tar: {rc} {e.decode(errors="replace")[-300:]}'); return False
    h = P / 'time' / ('h' if M.HARD else 'e') / f'{i}.hours.json'; q = d / 'a/hours'
    if not (q / '3.json').exists() and h.exists():
        q.mkdir(exist_ok=True)
        for k, x in enumerate(json.loads(h.read_text())['votes']): (q / f'{k + 1}.json').write_text(json.dumps(x, ensure_ascii=False))
    shutil.rmtree(d / 'site', ignore_errors=True); (d / 'version.json').rename(d / 'version_before.json'); (real / 'g3').rename(real / 'g3first'); return True


R.author = author
if __name__ == '__main__': asyncio.run(M.main())
