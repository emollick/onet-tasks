"""The full run on everyday assignments: assignment -> attempt -> two inspectors -> check of what they reported -> three judges; three estimates of a person's hours and three judges of what is left for a person to do (judge4.py) -> site record -> archive.
Same machinery as run_all.py (queue, status, resuming). usage: run2.py --order order.json --name m2 --shared /mnt/shared/run2
<shared>/plan.json: {"m2": {"ranges": [[start, stop, step]], "conc": 60}}; a change takes effect within half a minute, also for tasks handed out but not begun.
"more" in the same form holds tasks that only a program with MSG (below) may begin, so that older copies of this program leave them alone.
Finished tasks: <shared>/t/<id>.tar.zst (everything) and <shared>/s/<id>.tar (what the site and the tables need).
A task that is begun leaves <shared>/c/<id>.<machine>, so that no other machine starts it when the shares change.
ONET_LEVEL=hard (go3.sh): the same steps on demanding assignments, written with the first round's prompt. What the first round finished (run1/t) keeps its assignment and attempt and is graded anew.
Each finished task carries version.json (when, where, which code); tasks given up are listed in <shared>/failed/<machine>.jsonl; ledgers and logs are copied to /mnt/shared/logs every half hour."""
import asyncio, json, os, pathlib, re, shutil, signal, sys, time, hashlib
import run_all as R, common, everyday as E, judge3 as J, judge4 as J4, seeds as S
from run_all import A, D, T, F, SH, TASKS, TOOLS, STAT, ROOT, W, ARC
(SH / 's').mkdir(exist_ok=True); (SH / 'c').mkdir(exist_ok=True); (SH / 'failed').mkdir(exist_ok=True)
HARD = os.environ.get('ONET_LEVEL') == 'hard'; RUN1 = pathlib.Path('/mnt/shared/run1'); OLD = RUN1 / 't' if HARD else SH / 't2'; hard_author = R.author; picked = R.picked
CODE = {n: hashlib.sha1((W / n).read_bytes()).hexdigest()[:10] for n in ('run2.py', 'run_all.py', 'common.py', 'everyday.py', 'prompts.py', 'seeds.py', 'standing.py', 'judge3.py', 'judge4.py', 'views.py', 'siterec2.py')}


MSG = HARD and os.environ.get('ONET_MSG', '1') == '1'  # since 2026-12-12 01:10Z (the author of the study's choice): everyone who grades a demanding piece also reads the message that came back with the files. Pieces graded before that are graded again with it (regrade.py)
LINE = '\n- message.md, the message that came back with the files. It went to the person who asked and is part of what was handed in. Where it says output/, it means the folder submission/.'
WITH = 'graded with the message that came back with the files (message.md)'
def add_line():
    for m in (J, J4): assert m.FOLDER.endswith('check something.'); m.FOLDER += LINE
if MSG: add_line(); CODE['message'] = True


def check_author(d):
    errs = []; b = d / 'assignment/brief.md'; inp = d / 'assignment/inputs'
    if not b.exists() or len(b.read_text(errors='replace')) < 200: errs.append('assignment/brief.md is missing or too short')
    files = [f for f in inp.rglob('*') if f.is_file()] if inp.exists() else []
    if not files: errs.append('assignment/inputs/ is empty')
    if sum(f.stat().st_size for f in files) > 6e6: errs.append('assignment/inputs/ is over 3 MB')
    extra = [str(f.relative_to(d)) for f in (d / 'assignment').rglob('*') if f.is_file() and f != b and inp not in f.parents]
    if extra: errs.append(f'unexpected files in assignment/: {extra[:5]}')
    try:
        j = json.loads((d / 'key/card.json').read_text())
        for k in ('title', 'summary', 'employer', 'deliverable', 'expert_hours', 'answers'):
            if k not in j: errs.append(f'card.json has no "{k}"')
        if not isinstance(j.get('expert_hours'), (int, float)): errs.append('expert_hours must be a number')
        if not (isinstance(j.get('answers'), list) and all(isinstance(x, str) for x in j['answers'])): errs.append('answers must be a list of strings')
    except Exception as e: errs.append(f'key/card.json cannot be read: {e!r}'[:200])
    for f in ([b] if b.exists() else []) + files:
        if f.suffix.lower() in ('.txt', '.csv', '.eml', '.md', '.json', '.html', '.xml') and R.LEAK.search(f.read_text(errors='replace')): errs.append(f'{f.name} contains something from your session context; remove it')
    return errs


def worked(i):
    """the author's worked answers, for the checker"""
    k = TASKS / str(i) / 'a/key'; a = json.loads((k / ('guide.json' if HARD else 'card.json')).read_text())['answers']
    if not isinstance(a, list): return sections(a if isinstance(a, str) else json.dumps(a, ensure_ascii=False))
    return [x if isinstance(x, str) else json.dumps(x, ensure_ascii=False) for x in a][:10]


def sections(text, most=14):
    """the demanding guides write their answers as one text with a paragraph per subject; the checker gets them one by one"""
    L = [x.strip() for x in re.split(r'\n\s*\n', text) if x.strip()]; L = L if len(L) > 1 else [x.strip() for x in text.split('\n') if x.strip()]
    while len(L) > most: k = min(range(len(L) - 1), key=lambda k: len(L[k]) + len(L[k + 1])); L[k:k + 2] = [L[k] + '\n' + L[k + 1]]
    return L


async def author(i, g):
    d = TASKS / str(i) / 'a'
    if (d / 'ok').exists(): return True
    old = OLD / f'{i}.tar.zst'  # assignment and attempt are there already; only the grading is done again
    if await asyncio.to_thread(old.exists):
        async with R.CPU: rc, o, e = await R.sh('tar', '-I', 'zstd -d', '-xf', old, '-C', TASKS)
        shutil.rmtree(TASKS / str(i) / 'site', ignore_errors=True)
        if rc == 0 and (d / 'ok').exists(): return True
    if HARD: return await hard_author(i, g)
    t = T[i]; o = D['occ'][t['occ']]; sib = [T[k]['text'] for k in o['tasks'] if k != i and F[str(k)]['cls'] == 'computer'][:12]; prompt = E.author_prompt(t, o, S.seeds(f'everyday-{i}'), sib); r = None
    for k in range(3):
        if k == 0 or not d.exists(): shutil.rmtree(d, ignore_errors=True); d.mkdir(parents=True)
        errs = check_author(d) if k else None
        q = prompt if not errs or not (d / 'key/card.json').exists() else prompt + '\n\n# Note\nMost of this has already been built in the current directory, but these problems remain. Fix them and keep the rest:\n- ' + '\n- '.join(errs)
        r = await common.run_agent(q, system=E.AUTHOR_SYSTEM, effort=A.author_effort, tools=TOOLS, net=False, box=d, timeout=2700, tag=f'author:{i}', gate=g.at(3), meta={'stage': 'author', 'task': i}, retries=3)
        if r and (r['ok'] or (d / 'key/card.json').exists()) and not check_author(d): shutil.rmtree(d / 'scratch', ignore_errors=True); (d / 'ok').write_text(''); return True
    (TASKS / str(i) / 'why_failed.txt').write_text('author: ' + '\n'.join(check_author(d)) + '\n' + str((r or {}).get('error'))); return False


def listing(d):
    vs = sorted(p.name for p in (d / 'views').iterdir() if p.name != 'index.json' and not p.name.startswith('note.md')); ss = sorted(str(p.relative_to(d / 'sub')) for p in (d / 'sub').rglob('*') if p.is_file() and str(p.relative_to(d / 'sub')) != 'note.md')
    return 'submission/: ' + ', '.join(ss[:60]) + '\nviews/: ' + ', '.join(vs[:120])


def box(i, v, name):
    """The judges see the work and, in the everyday run, not the covering note, as with the professionals' work they are compared with. With MSG they get it as message.md. The folder is built when the agent's turn comes."""
    def build():
        b, _ = R.box_for(i, v, name); ix = b / 'views/index.json'; m = json.loads(ix.read_text()); m.pop('note.md', None); ix.write_text(json.dumps(m))
        for x in [b / 'submission/note.md', *(b / 'views').glob('note.md*')]: x.unlink(missing_ok=True)
        left = [str(x.relative_to(b)) for x in b.rglob('note.md*') if x.parent in (b / 'submission', b / 'views')]; assert not left, left
        if MSG: shutil.copy(TASKS / str(i) / v / 'sub/note.md', b / 'message.md')
        return b
    return build


async def grade3(i, v, g, occ, sfx='', answers=None):
    """Two inspectors, a check of their reports, three judges (judge3.py), and since 2026-12-11 three judges of what is left to do (judge4.py). Also used for GDPval (gdp3.py) and for the extra hard tasks (rejudge3.py). Leaves <variant>/g3/{i1,i2,c,j1,j2,j3,t1,t2,t3}.json"""
    d = TASKS / str(i) / v; q = d / f'g3{sfx}'; li = listing(d); seen = d / f'g3note{sfx}'
    if q.exists() and not (q / 'clean').exists() and (d / 'sub/note.md').exists(): shutil.rmtree(seen, ignore_errors=True); q.rename(seen)  # before 2026-12-11 02:15Z the graders could read the covering note (views/note.md.txt), which the professionals' work does not have: kept for the record, and graded again
    q.mkdir(exist_ok=True); (q / 'clean').write_text(WITH if MSG else 'graded without the covering note')
    async def agent(n, prompt, system, schema, pr, stage, fits=lambda x, last: True):
        f = q / f'{n}.json'
        if f.exists(): return json.loads(f.read_text())
        for k in range(3):
            r = await common.run_agent(prompt, system=system, effort='high', tools=TOOLS, schema=schema, box=box(i, v, n + sfx), timeout=2400, tag=f'{n}{sfx}:{v}:{i}', gate=g.at(pr), meta={'stage': stage, 'variant': v + sfx, 'task': i}, retries=4); shutil.rmtree(d / f'box_{n}{sfx}', ignore_errors=True)
            if r and r['ok'] and fits(r['structured'], k == 2): x = dict(r['structured'], secs=round(r['secs']), out=r['rec']['out']); f.write_text(json.dumps(x, ensure_ascii=False)); return x
    I = await asyncio.gather(*(agent(f'i{k + 1}', J.inspect_prompt(occ, li), J.INSPECT_SYSTEM, J.INSPECT_SCHEMA, 1, 'inspect') for k in range(J.N_INSPECT)))
    if not all(I): return False
    L = [m for x in I for m in x['mistakes']]
    def fits(x, last):
        """one ruling for each report and one line for each worked answer; the third time, the answers may be incomplete"""
        a = {y['n']: y for y in reversed(x['rulings'])}; b = {y['n']: y for y in reversed(x.get('answers', []))}; x['rulings'] = [a[k] for k in sorted(a) if 0 < k <= len(L)]
        if answers: x['answers'] = [b[k] for k in sorted(b) if 0 < k <= len(answers)]
        return len(x['rulings']) == len(L) and (not answers or len(x['answers']) == len(answers) or last)
    c = await agent('c', J.check_prompt(occ, li, L, answers), J.CHECK_SYSTEM, J.check_schema(answers), 0, 'check', fits)
    if not c: return False
    return all(await asyncio.gather(*(agent(f'j{k + 1}', J.judge_prompt(occ, li, c['mistakes']), J.SYSTEM, J.JUDGE_SCHEMA, 0, 'judge') for k in range(J.N_JUDGE)),
                                    *(agent(f't{k + 1}', J4.left_prompt(occ, li, c['mistakes']), J4.SYSTEM, J4.LEFT_SCHEMA, 0, 'left', J4.sound) for k in range(J4.N_LEFT))))


async def hours3(i, g, occ):
    """three estimates, each alone, of the hours a person would need; they see the request and its files and no work. Leaves a/hours/{1,2,3}.json"""
    a = TASKS / str(i) / 'a'; q = a / 'hours'; q.mkdir(exist_ok=True); names = sorted(str(p.relative_to(a / 'assignment/inputs')) for p in (a / 'assignment/inputs').rglob('*') if p.is_file())
    async def one(k):
        f = q / f'{k}.json'; b = a / f'box_h{k}'
        if f.exists(): return True
        def build(): shutil.rmtree(b, ignore_errors=True); b.mkdir(); shutil.copy(a / 'assignment/brief.md', b / 'brief.md'); shutil.copytree(a / 'assignment/inputs', b / 'inputs'); return b
        for t in range(3):
            r = await common.run_agent(J4.hours_prompt(occ, names), system=J4.SYSTEM, effort='high', tools=TOOLS, schema=J4.HOURS_SCHEMA, box=build, timeout=1500, tag=f'h{k}:{i}', gate=g.at(0), meta={'stage': 'hours', 'task': i}, retries=4); shutil.rmtree(b, ignore_errors=True)
            if r and r['ok'] and J4.sound_hours(r['structured']): f.write_text(json.dumps(dict(r['structured'], secs=round(r['secs']), out=r['rec']['out']), ensure_ascii=False)); return True
    return all(await asyncio.gather(*(one(k + 1) for k in range(J4.N_HOURS))))


async def grade(i, v, g, sfx=''):
    occ = D['occ'][T[i]['occ']]; ok = all(await asyncio.gather(grade3(i, v, g, occ, sfx, worked(i)), *([hours3(i, g, occ)] if v == 'real' and not sfx else [])))
    if not ok: (TASKS / str(i) / 'why_failed.txt').write_text(f'grading {v}{sfx}')
    return ok


async def finish(i):
    base = TASKS / str(i)
    if not (base / 'site/rec.json').exists():
        async with R.CPU: rc, o, e = await R.sh(sys.executable, W / 'siterec2.py', base, base / 'site')
        if rc: (base / 'why_failed.txt').write_text(f'site record: {rc} {e.decode(errors="replace")[-600:]}'); return False
        if MSG: f = base / 'site/rec.json'; r = json.loads(f.read_text()); r['msg'] = 1; f.write_text(json.dumps(r, ensure_ascii=False))
    for x in list(base.glob('*/views')) + list(base.glob('*/w')) + list(base.glob('*/box_*')) + [base / 'a/scratch']: shutil.rmtree(x, ignore_errors=True)
    (base / 'version.json').write_text(json.dumps(dict(t=round(time.time()), machine=A.name, level='demanding' if HARD else 'everyday', code=CODE))); (base / 'why_failed.txt').unlink(missing_ok=True)
    tar = ARC / f'{i}.tar.zst'; small = ARC / f'{i}.tar'
    async with R.CPU:
        rc, o, e = await R.sh('tar', '-I', 'zstd -6', '-cf', tar, '-C', TASKS, str(i)); rc2, o, e2 = await R.sh('tar', '-cf', small, '-C', base / 'site', '.')
    if rc or rc2: (base / 'why_failed.txt').write_text(f'tar: {(e + e2).decode(errors="replace")[-300:]}'); return False
    for k in range(5):
        try:
            for src, to in ((small, SH / 's' / small.name), (tar, SH / 't' / tar.name)):  # the full archive last: it is what marks a task as finished
                tmp = to.parent / f'.{i}.{A.name}.part'; await asyncio.to_thread(shutil.copyfile, src, tmp); await asyncio.to_thread(os.replace, tmp, to)
            break
        except OSError as x: err = x; await asyncio.sleep(10 * (k + 1))
    else: (base / 'why_failed.txt').write_text(f'copy: {err!r}'); return False
    rec = json.loads((base / 'site/rec.json').read_text()); l = sorted(x['grade'] for x in rec['votes'])[1]; STAT['level'][l] = STAT['level'].get(l, 0) + 1
    with (ROOT / 'done.jsonl').open('a') as fo: fo.write(json.dumps(dict(id=i, level=l, better=sorted(x['better'] for x in rec['votes'])[1], t=round(time.time()))) + '\n')
    tar.unlink(missing_ok=True); small.unlink(missing_ok=True)
    if not A.keep: shutil.rmtree(base, ignore_errors=True)
    return True


R.author, R.grade, R.finish = author, grade, finish
if HARD: R.picked = lambda i, n: picked(i, n) or (TASKS / str(i) / 'weak/ok').exists() or (TASKS / str(i) / 'doctored/ok').exists()  # the first round's hurried and sabotaged twins are graded again too
else: R.check_author = check_author
if MSG: R.picked = lambda i, n: False  # no more hurried and sabotaged twins: 154 pieces with planted mistakes have tested the graders, and a sabotaged piece would not fit its message


def gave_up(i):
    """one line for a task that was tried twice and not finished: the stage and the reason"""
    b = TASKS / str(i); w = b / 'why_failed.txt'; stage = 'assignment' if not (b / 'a/ok').exists() else 'attempt' if not (b / 'real/ok').exists() else 'grading or record'
    with (SH / 'failed' / f'{A.name}.jsonl').open('a') as f: f.write(json.dumps(dict(id=i, t=round(time.time()), stage=stage, why=(w.read_text()[:400] if w.exists() else '?'))) + '\n')


async def copies():
    """the ledgers (tokens, times, tries, the model that answered) and the logs outlive the machine"""
    while True:
        await asyncio.sleep(1800 if STAT['done'] else 600); await asyncio.to_thread(copy_logs)


def copy_logs():
    for r in ('run2', 'run3'):
        for n in ('ledger.jsonl', 'run.log'):
            f = pathlib.Path('/home/study') / r / n; q = pathlib.Path('/mnt/shared/logs') / r / A.name
            try:
                if f.exists(): q.mkdir(parents=True, exist_ok=True); shutil.copyfile(f, q / n)
            except OSError as x: print(time.strftime('%T'), 'log not copied:', repr(x)[:120], flush=True)


async def main():
    order = json.load(open(A.order)); g = R.Gate(A.conc); kp = asyncio.create_task(R.keeper(g)); begun = {}; room = int(A.conc * 1.5); busy = [0]; waiting = []; n = 0; taken = set()
    def claim(i):
        try: (SH / 'c' / f'{i}.{A.name}').touch()
        except OSError: pass
    def stop(*a): R.STOP = True
    signal.signal(signal.SIGUSR1, stop)
    async def guarded(i):
        try:
            for k in range(2):
                if R.STOP: return
                if await R.one(i, g): break
                if not k: await asyncio.sleep(45)
            else: await asyncio.to_thread(gave_up, i)
        finally: busy[0] -= 1
    def others(): return {int(x.split('.')[0]) for x in os.listdir(SH / 'c') if x.split('.')[0].isdigit() and x.split('.', 1)[1] != A.name}  # begun by other machines
    had = set(); cp = asyncio.create_task(copies()); ready = set(int(x.split('.')[0]) for x in await asyncio.to_thread(os.listdir, OLD) if x.endswith('.zst') and x[0] != '.') if OLD.exists() else set()
    while not R.STOP:
        if n % 10 == 0:
            try:
                p = json.loads(await asyncio.to_thread((SH / 'plan.json').read_text)); me = p.get(A.name, {}); c = int(me.get('conc', A.conc)); g.authors = me.get('authors', True)
                if c != g.max: g.cur = c if c > g.max else min(g.cur, c); g.max = c; room = int(c * 1.5)
                if n % 60 == 0: had = set(await asyncio.to_thread(os.listdir, SH / 't'))  # finished anywhere
                if n % 20 == 0: taken = await asyncio.to_thread(others)
                todo = [order[q] for r in me.get('ranges', []) + (me.get('more', []) if MSG else []) for q in range(r[0], min(r[1], len(order)), r[2] if len(r) > 2 else 1)]; STAT['given'] = len(todo)
                waiting = sorted((i for i in dict.fromkeys(todo) if i not in begun and i not in taken and f'{i}.tar.zst' not in had), key=lambda i: not (i in ready or (TASKS / str(i) / 'a/ok').exists()))
                STAT['left'] = len(waiting)
                if p.get('stop') or me.get('stop'): R.STOP = True
            except (OSError, ValueError) as x: print(time.strftime('%T'), 'plan not read:', repr(x)[:120], flush=True)
        if waiting and busy[0] < room and not R.STOP:  # look again right before starting: near the end of a list all machines draw from the same tasks, and once a minute was too seldom (42 everyday tasks were done by two to four machines)
            try: taken = await asyncio.to_thread(others); waiting = [i for i in waiting if i not in taken]
            except OSError: pass
        while waiting and busy[0] < room and not R.STOP: i = waiting.pop(0); await asyncio.to_thread(claim, i); busy[0] += 1; begun[i] = asyncio.create_task(guarded(i))
        n += 1; await asyncio.sleep(3)
    await asyncio.gather(*begun.values()); await asyncio.sleep(62); kp.cancel(); cp.cancel(); await asyncio.to_thread(copy_logs)
    print('FINISHED', STAT['done'], 'new,', STAT['had'], 'already done,', STAT['failed'], 'failed, in', round((time.time() - R.T00) / 60), 'min', STAT['level'], [i for i, _ in STAT['fails']], flush=True)
if __name__ == '__main__': asyncio.run(main())
