"""The full run: assignment -> attempt -> two inspectors -> referee -> site record -> archive, for one share of the tasks.
Every finished stage leaves a file, so a stopped run picks up where it was. Finished tasks go to the shared folder as one archive each.

usage: run_all.py --order order.json --name m2 --shared /mnt/shared/run1
env ONET_ROOT = local work folder
What each machine does is set in <shared>/plan.json, read again every half minute, so work can be added while it runs:
{"m2": {"ranges": [[400, 780]], "conc": 60}, "m3": {...}}   ranges are positions in the order file; "stop": true ends a machine after the work in hand;
"authors": false starts no new assignments but carries on with those already written; "conc": 0 pauses. Settings under "v2" replace the others here (older copies of this program do not read them)"""
import asyncio, json, sys, os, time, shutil, pathlib, argparse, re, subprocess, random, signal, heapq, itertools, hashlib, traceback
W = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(W))
import common, prompts as P, seeds as S, inspect_prompts as Q
from common import ROOT, LEDGER
ap = argparse.ArgumentParser(); ap.add_argument('--order', required=True); ap.add_argument('--name', required=True); ap.add_argument('--conc', type=int, default=60); ap.add_argument('--shared', required=True)
ap.add_argument('--author-effort', default='high'); ap.add_argument('--worker-effort', default='high'); ap.add_argument('--grader-effort', default='high'); ap.add_argument('--check-share', type=int, default=30, help='one task in this many also gets a hurried twin, a sabotaged twin and a second panel')
ap.add_argument('--keep', action='store_true'); ap.add_argument('--hours', type=float, default=0, help='stop starting new tasks after this long')
A = ap.parse_args()
D = json.load(open(W / 'onet.json')); T = {t['id']: t for t in D['tasks']}; F = json.load(open(W / 'final.json')) if (W / 'final.json').exists() else json.load(open('/home/study/onetmap/sort/final.json'))
SH = pathlib.Path(A.shared); (SH / 't').mkdir(parents=True, exist_ok=True); (SH / 'status').mkdir(exist_ok=True); TASKS = ROOT / 'tasks'; TASKS.mkdir(parents=True, exist_ok=True); ARC = ROOT / 'arc'; ARC.mkdir(exist_ok=True)
TOOLS = 'Bash,Read,Write,Edit,Glob,Grep'; CPU = asyncio.Semaphore(3); T00 = time.time(); STAT = dict(done=0, failed=0, had=0, level={}, fails=[]); STOP = False; PLAN = {}
LEAK = re.compile(r'the-account-that-runs-this|the-name-that-runs-this|session_01|claude\.ai|anthropic', re.I); INS = {'i1': 'claude-opus-5-6', 'i2': 'claude-opus-5-5'}; LV = {5: (90, 100), 4: (75, 89), 3: (50, 74), 2: (25, 49), 1: (0, 24)}
picked = lambda i, n: int(hashlib.sha1(f'check{i}'.encode()).hexdigest(), 16) % n == 0


class Gate:
    """One queue for all agents. Later stages go first, so work in hand is finished before new work starts. Backs off on rate limits and when the machine is full."""
    def __init__(s, n): s.max = n; s.cur = float(n); s.active = 0; s.h = []; s.c = itertools.count(); s.hold = 0; s.by = {}; s.authors = True; s.stuck = False
    def full(s, pr):
        if pr == 3 and not s.authors: return True
        if pr < 2: return False
        try:
            load = float(open('/proc/loadavg').read().split()[0]); mem = int(re.search(r'MemAvailable:\s+(\d+)', open('/proc/meminfo').read()).group(1)) / 1024
        except Exception: return False
        return load > (14 if pr == 3 else 24) or mem < (2200 if pr == 3 else 1500)
    def wake(s):
        while s.h and s.active < int(s.cur) and time.time() >= s.hold and not s.full(s.h[0][0]):
            pr, _, f = heapq.heappop(s.h)
            if not f.done(): s.active += 1; s.by[pr] = s.by.get(pr, 0) + 1; f.set_result(None)
    def at(s, pr): return Slot(s, pr)
    async def limited(s, w): s.cur = min(s.max, max(8, s.cur * .85)); s.hold = max(s.hold, time.time() + w)
    async def ok(s):
        if s.stuck: s.stuck = False; s.hold = 0; s.cur = s.max
        else: s.cur = min(s.max, s.cur + .34)
    async def blocked(s): s.stuck = True; s.cur = 1.0; s.hold = max(s.hold, time.time() + 600)  # the account takes no calls for now


class Slot:
    def __init__(s, g, pr): s.g = g; s.pr = pr
    async def __aenter__(s):
        f = asyncio.get_running_loop().create_future(); heapq.heappush(s.g.h, (s.pr, next(s.g.c), f)); s.g.wake()
        await f
    async def __aexit__(s, *a): s.g.active -= 1; s.g.by[s.pr] -= 1; s.g.wake()
    async def limited(s, w=20): await s.g.limited(w)
    async def ok(s): await s.g.ok()
    async def blocked(s): await s.g.blocked()


async def sh(*cmd, t=420):
    p = await asyncio.create_subprocess_exec(*map(str, cmd), stdout=subprocess.PIPE, stderr=subprocess.PIPE, start_new_session=True)
    try: o, e = await asyncio.wait_for(p.communicate(), t)
    except asyncio.TimeoutError:
        try: os.killpg(p.pid, signal.SIGKILL)
        except ProcessLookupError: pass
        await p.wait(); return 124, b'', b'timeout'
    return p.returncode, o, e


def check_author(d):
    errs = []; b = d / 'assignment/brief.md'; inp = d / 'assignment/inputs'; g = d / 'key/guide.json'
    if not b.exists() or len(b.read_text(errors='replace')) < 250: errs.append('assignment/brief.md is missing or too short')
    files = [f for f in inp.rglob('*') if f.is_file()] if inp.exists() else []
    if not files: errs.append('assignment/inputs/ is empty')
    if sum(f.stat().st_size for f in files) > 8e6: errs.append('assignment/inputs/ is over 5 MB')
    extra = [str(f.relative_to(d)) for f in (d / 'assignment').rglob('*') if f.is_file() and f != b and inp not in f.parents]
    if extra: errs.append(f'unexpected files in assignment/: {extra[:5]}')
    try:
        j = json.loads(g.read_text()); c = j['criteria']; pts = sum(x['points'] for x in c)
        if pts != 100: errs.append(f'criteria points add up to {pts}, not 100')
        if not 7 <= len(c) <= 16: errs.append(f'{len(c)} criteria; there should be 10 to 14')
        if len({x['id'] for x in c}) != len(c): errs.append('criterion ids are not unique')
        for k in ('title', 'summary', 'employer', 'deliverable', 'expert_hours', 'fatal', 'complications', 'answers'):
            if k not in j: errs.append(f'guide.json has no "{k}"')
        if not isinstance(j.get('expert_hours'), (int, float)): errs.append('expert_hours must be a number')
        if not all(isinstance(x, str) for x in j.get('complications', [])): errs.append('complications must be a list of strings')
        for x in c:
            for k in ('id', 'points', 'kind', 'test', 'full', 'partial'):
                if k not in x: errs.append(f'criterion {x.get("id")} has no "{k}"')
    except Exception as e: errs.append(f'key/guide.json cannot be read: {e!r}'[:200])
    for f in ([b] if b.exists() else []) + files:
        if f.suffix.lower() in ('.txt', '.csv', '.eml', '.md', '.json', '.html', '.xml') and LEAK.search(f.read_text(errors='replace')): errs.append(f'{f.name} contains something from your session context; remove it')
    return errs


async def author(i, g):
    d = TASKS / str(i) / 'a'
    if (d / 'ok').exists(): return True
    t = T[i]; o = D['occ'][t['occ']]; sib = [T[k]['text'] for k in o['tasks'] if k != i and F[str(k)]['cls'] == 'computer'][:12]; prompt = P.author_prompt(t, o, S.seeds(i), sib, 'hard'); r = None
    for k in range(3):
        if k == 0 or not d.exists(): shutil.rmtree(d, ignore_errors=True); d.mkdir(parents=True)
        errs = check_author(d) if k else None
        q = prompt if not errs or not (d / 'key/guide.json').exists() else prompt + '\n\n# Note\nMost of this has already been built in the current directory, but these problems remain. Fix them and keep the rest:\n- ' + '\n- '.join(errs)
        r = await common.run_agent(q, system=P.AUTHOR_SYSTEM, effort=A.author_effort, tools=TOOLS, net=False, box=d, timeout=3000, tag=f'author:{i}', gate=g.at(3), meta={'stage': 'author', 'task': i}, retries=3)
        if r and (r['ok'] or (d / 'key/guide.json').exists()) and not check_author(d): shutil.rmtree(d / 'scratch', ignore_errors=True); (d / 'ok').write_text(''); return True
    (TASKS / str(i) / 'why_failed.txt').write_text('author: ' + '\n'.join(check_author(d)) + '\n' + str((r or {}).get('error'))); return False


def leaks(d):
    for f in d.rglob('*'):
        if f.is_file() and f.stat().st_size < 3e6:
            b = f.read_bytes()
            if f.suffix.lower() in ('.docx', '.xlsx', '.pptx'):
                try:
                    import zipfile; b = b''.join(zipfile.ZipFile(f).read(n) for n in zipfile.ZipFile(f).namelist() if n.endswith('.xml'))
                except Exception: pass
            if re.search(rb'the-account-that-runs-this|the-name-that-runs-this|session_01|claude\.ai/code', b, re.I): return f.name
    return None


async def attempt(i, v, g):
    base = TASKS / str(i); d = base / v
    if (d / 'ok').exists(): return True
    occ = D['occ'][T[i]['occ']]; brief = (base / 'a/assignment/brief.md').read_text(errors='replace'); r = None
    for k in range(3):
        shutil.rmtree(d, ignore_errors=True); w = d / 'w'; w.mkdir(parents=True); shutil.copytree(base / 'a/assignment/inputs', w / 'inputs'); (w / 'brief.md').write_text(brief)
        if v == 'doctored':
            shutil.copytree(base / 'real/sub', w / 'submission')
            r = await common.run_agent(P.DOCTOR_PROMPT, system=P.DOCTOR_SYSTEM, effort='high', tools=TOOLS, box=w, timeout=1800, tag=f'doctor:{i}', gate=g.at(2), meta={'stage': 'doctor', 'task': i})
            if r and r['ok'] and (w / 'planted.json').exists(): shutil.copytree(w / 'submission', d / 'sub'); shutil.copy(w / 'planted.json', d / 'planted.json'); shutil.rmtree(w, ignore_errors=True); (d / 'ok').write_text(''); return True
            continue
        (w / 'output').mkdir(); model, eff, extra = ('claude-opus-5-6', A.worker_effort, '') if v == 'real' else ('claude-opus-5-6', 'low', P.weak_note())
        r = await common.run_agent(P.worker_prompt(brief) + extra, system=P.worker_system(occ), model=model, effort=eff, tools=TOOLS, net=False, box=w, timeout=4200, tag=f'{v}:{i}', gate=g.at(2), meta={'stage': 'attempt' if v == 'real' else v, 'task': i})
        files = [f for f in (w / 'output').rglob('*') if f.is_file()]
        if r and (r['ok'] or (files and k)):
            shutil.copytree(w / 'output', d / 'sub', ignore=shutil.ignore_patterns('__pycache__', '.~lock*', 'node_modules')); (d / 'sub' / 'note.md').write_text(r['result'] or '(no covering note)')
            bad = leaks(d / 'sub')
            if bad and k < 2: continue
            if bad: break
            (d / 'run.json').write_text(json.dumps({**r['rec'], 'tries': k + 1})); shutil.rmtree(w, ignore_errors=True); (d / 'ok').write_text(''); return True
    (base / 'why_failed.txt').write_text(f'{v}: ' + str((r or {}).get('error'))); return False


async def views(i, v):
    d = TASKS / str(i) / v
    if (d / 'views/index.json').exists(): return True
    async with CPU: rc, o, e = await sh(sys.executable, W / 'views.py', d / 'sub', d / 'views')
    if rc: (TASKS / str(i) / 'why_failed.txt').write_text(f'views {v}: {rc} {e.decode(errors="replace")[-600:]}')
    return rc == 0


def box_for(i, v, name):
    base = TASKS / str(i); d = base / v; box = d / f'box_{name}'; shutil.rmtree(box, ignore_errors=True); box.mkdir()
    shutil.copy(base / 'a/assignment/brief.md', box / 'brief.md'); shutil.copytree(base / 'a/assignment/inputs', box / 'inputs'); shutil.copytree(d / 'sub', box / 'submission'); shutil.copytree(d / 'views', box / 'views')
    vs = sorted(p.name for p in (d / 'views').iterdir() if p.name != 'index.json'); ss = sorted(str(p.relative_to(d / 'sub')) for p in (d / 'sub').rglob('*') if p.is_file())
    return box, 'submission/: ' + ', '.join(ss[:60]) + '\nviews/: ' + ', '.join(vs[:120])


async def grade(i, v, g, sfx=''):
    base = TASKS / str(i); d = base / v; occ = D['occ'][T[i]['occ']]; guide = json.loads((base / 'a/key/guide.json').read_text()); f = d / f'ref{sfx}.json'
    if f.exists(): return True
    async def insp(n):
        q = d / f'{n}{sfx}.json'
        if q.exists(): return json.loads(q.read_text())
        box, li = box_for(i, v, n + sfx)
        r = await common.run_agent(Q.inspect_prompt(occ, li), system=Q.INSPECT_SYSTEM, model=INS[n], effort=A.grader_effort, tools=TOOLS, schema=Q.INSPECT_SCHEMA, box=box, timeout=2400, tag=f'{n}{sfx}:{v}:{i}', gate=g.at(1), meta={'stage': n, 'variant': v + sfx, 'task': i}, retries=3)
        shutil.rmtree(box, ignore_errors=True)
        if not (r and r['ok']): return None
        s = r['structured']; s.update(secs=round(r['secs']), out=r['rec']['out'], model=INS[n]); q.write_text(json.dumps(s, ensure_ascii=False)); return s
    a, b = await asyncio.gather(insp('i1'), insp('i2'))
    if not a or not b: (base / 'why_failed.txt').write_text(f'inspectors {v}{sfx}'); return False
    al = [dict(n=k + 1, **x) for k, x in enumerate(a['faults'] + b['faults'])]; box, li = box_for(i, v, 'ref' + sfx)
    for k in range(3):
        r = await common.run_agent(Q.referee_prompt(occ, guide, li, al), system=Q.REFEREE_SYSTEM, effort=A.grader_effort, tools=TOOLS, schema=Q.REFEREE_SCHEMA, box=box, timeout=2400, tag=f'ref{sfx}:{v}:{i}', gate=g.at(0), meta={'stage': 'ref', 'variant': v + sfx, 'task': i}, retries=3)
        if r and r['ok']:
            s = r['structured']; lo, hi = LV[s['level']]; s['score'] = max(lo, min(hi, s['score'])); s.update(secs=round(r['secs']), out=r['rec']['out'], n1=len(a['faults']), n2=len(b['faults'])); f.write_text(json.dumps(s, ensure_ascii=False)); break
    shutil.rmtree(box, ignore_errors=True)
    if not f.exists(): (base / 'why_failed.txt').write_text(f'referee {v}{sfx}: ' + str((r or {}).get('error')))
    return f.exists()


async def finish(i):
    base = TASKS / str(i); rc, o, e = 0, b'', b''
    if not (base / 'site/rec.json').exists():
        async with CPU: rc, o, e = await sh(sys.executable, W / 'siterec.py', base, 'real', base / 'site')
        if rc: (base / 'why_failed.txt').write_text(f'site record: {rc} {e.decode(errors="replace")[-600:]}'); return False
    for x in list(base.glob('*/views')) + list(base.glob('*/w')) + list(base.glob('*/box_*')) + [base / 'a/scratch']: shutil.rmtree(x, ignore_errors=True)
    tar = ARC / f'{i}.tar.zst'
    async with CPU: rc, o, e = await sh('tar', '-I', 'zstd -6', '-cf', tar, '-C', TASKS, str(i))
    if rc: (base / 'why_failed.txt').write_text(f'tar: {e.decode(errors="replace")[-300:]}'); return False
    for k in range(5):
        try:
            tmp = SH / 't' / f'.{i}.part'; await asyncio.to_thread(shutil.copyfile, tar, tmp); await asyncio.to_thread(os.replace, tmp, SH / 't' / f'{i}.tar.zst'); break
        except OSError as x: err = x; await asyncio.sleep(10 * (k + 1))
    else: (base / 'why_failed.txt').write_text(f'copy: {err!r}'); return False
    rec = json.loads((base / 'site/rec.json').read_text()); STAT['level'][rec['level']] = STAT['level'].get(rec['level'], 0) + 1
    (ROOT / 'done.jsonl').open('a').write(json.dumps(dict(id=i, level=rec['level'], score=rec['score'], t=round(time.time()))) + '\n')
    if not A.keep: shutil.rmtree(base, ignore_errors=True)
    return True


async def one(i, g):
    if (SH / 't' / f'{i}.tar.zst').exists(): STAT['had'] += 1; STAT['fails'] = [f for f in STAT['fails'] if f[0] != i]; STAT['failed'] = len(STAT['fails']); return True  # finished here or on any other machine
    t0 = time.time(); why = 'failed'
    try:
        if STOP: return
        ok = await author(i, g) and await attempt(i, 'real', g) and await views(i, 'real') and await grade(i, 'real', g)
        if ok and picked(i, A.check_share):
            await grade(i, 'real', g, 'b')
            for v in ('doctored', 'weak'):
                if await attempt(i, v, g) and await views(i, v): await grade(i, v, g)
        ok = ok and await finish(i)
    except Exception as x: ok = False; (TASKS / str(i)).mkdir(exist_ok=True); (TASKS / str(i) / 'why_failed.txt').write_text(traceback.format_exc()[-1500:])
    if ok: STAT['done'] += 1; STAT['fails'] = [f for f in STAT['fails'] if f[0] != i]; STAT['failed'] = len(STAT['fails']); print(time.strftime('%T'), i, 'ok', round(time.time() - t0), 's', flush=True)
    else:
        w = TASKS / str(i) / 'why_failed.txt'; why = w.read_text()[:300] if w.exists() else '?'; STAT['fails'] = [f for f in STAT['fails'] if f[0] != i] + [[i, why]]; STAT['failed'] = len(STAT['fails']); print(time.strftime('%T'), i, 'FAILED', why.replace('\n', ' ')[:200], flush=True)
    return ok


async def keeper(g):
    """Once a minute: wake the queue, stop runaway helpers, write a status file others can read."""
    n = 0
    while True:
        g.wake(); await asyncio.sleep(3); n += 1
        if n % 10 == 0: await asyncio.to_thread(reap)
        if n % 20 == 0:
            L = [json.loads(l) for l in open(LEDGER)] if LEDGER.exists() else []; st = {}
            for r in L:
                q = st.setdefault(r.get('stage'), dict(n=0, bad=0, out=0, secs=0, cost=0)); q['n' if r['ok'] else 'bad'] += 1; q['out'] += r.get('out') or 0; q['secs'] += r['secs']; q['cost'] += r.get('cost') or 0
            s = dict(name=A.name, t=round(time.time()), mins=round((time.time() - T00) / 60), total=STAT.get('given', 0), **{k: STAT[k] for k in ('done', 'had', 'failed', 'level')}, active=g.active, by={str(k): v for k, v in g.by.items()}, wait={str(k): sum(h[0] == k for h in g.h) for k in range(4)}, authors=g.authors, queued=len(g.h), cur=round(g.cur), stuck=g.stuck, left=STAT.get('left'), load=open('/proc/loadavg').read().split()[:3], stages={k: {a: round(b) for a, b in v.items()} for k, v in st.items()}, fails=STAT['fails'][-12:], bad=[[r['tag'], r.get('status') or r['rc'], (r.get('err') or '')[:90]] for r in L if not r['ok']][-6:])
            try: (SH / 'status' / f'{A.name}.json').write_text(json.dumps(s))
            except OSError: pass
            (ROOT / 'status.json').write_text(json.dumps(s))


def reap():
    """Agents sometimes leave a search or script spinning. Stop any helper process of ours that has burned 30 minutes of processor time (tidy.py stops them at 25, whole pools together) or grown past 3 GB."""
    me = os.getpid(); pp = {}; info = {}
    for p in os.listdir('/proc'):
        if p.isdigit():
            try: s = open(f'/proc/{p}/stat').read(); r = s.rindex(')'); f = s[r + 2:].split(); pp[int(p)] = int(f[1]); info[int(p)] = (s[s.index('(') + 1:r], (int(f[11]) + int(f[12])) / 100, int(f[21]) * 4096 / 1e9)
            except (OSError, ValueError): pass
    for p, (n, cpu, gb) in info.items():
        q = p
        while q and q != me: q = pp.get(q, 0)
        if q == me and p != me and n not in ('claude', 'node', 'unshare') and (cpu > 1800 or gb > 3):
            try: os.kill(p, signal.SIGKILL); print(time.strftime('%T'), 'stopped runaway', n, round(cpu), 's', round(gb, 1), 'GB', flush=True)
            except ProcessLookupError: pass


async def main():
    global STOP
    order = json.load(open(A.order)); g = Gate(A.conc); kp = asyncio.create_task(keeper(g)); given = {}; seen = set(); room = [int(A.conc * 2.2)]; busy = [0]; waiting = []
    def stop(*a):
        global STOP
        STOP = True
    signal.signal(signal.SIGUSR1, stop)
    async def guarded(i):
        try:
            for k in range(2):
                if STOP: return
                if await one(i, g): break
                if not k: await asyncio.sleep(45)
        finally: busy[0] -= 1
    n = 0
    while not STOP:
        if n % 10 == 0:
            try:
                p = json.loads(await asyncio.to_thread((SH / 'plan.json').read_text)); me = p.get(A.name, {}); me = {**me, **me.get('v2', {})}; c = int(me.get('conc', A.conc)); g.authors = me.get('authors', True)
                if c != g.max: g.cur = c if c > g.max else min(g.cur, c); g.max = c; room[0] = int(c * 2.2)
                for a, b in me.get('ranges', []):
                    for q in range(a, min(b, len(order))):
                        if q not in seen: seen.add(q); waiting.append(order[q])
                waiting.sort(key=lambda i: not (TASKS / str(i) / 'a/ok').exists())  # assignments already written come first (a stable sort, so the order is kept otherwise)
                STAT['given'] = len(seen)
                if p.get('stop') or me.get('stop'): STOP = True
            except (OSError, ValueError) as x: print(time.strftime('%T'), 'plan not read:', repr(x)[:120], flush=True)
        while waiting and busy[0] < room[0] and not STOP: i = waiting.pop(0); busy[0] += 1; given[i] = asyncio.create_task(guarded(i))
        n += 1; await asyncio.sleep(3)
    await asyncio.gather(*given.values())
    await asyncio.sleep(62); kp.cancel(); print('FINISHED', STAT['done'], 'new,', STAT['had'], 'already done,', STAT['failed'], 'failed, in', round((time.time() - T00) / 60), 'min', STAT['level'], [i for i, _ in STAT['fails']], flush=True)
if __name__ == '__main__': asyncio.run(main())
