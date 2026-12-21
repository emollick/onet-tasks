"""Does the curve go on? (the study's author, 2026-12-12 19:53Z: "can we take a sample of 25 hard and easy tasks and see how much even more rounds help? it would be interesting to see if the curve continues")
Takes finished pieces of the test (loop.py, with rounds F1 and F2, on demanding tasks also F3) and goes on to round F10. The steps, prompts and graders are those of the test. What is different here, and why, stands in plan/more_rounds.md:

1. Nobody stops. In the test a piece was finished as soon as two reviewers had nothing that must be put right, and no further reviewers looked at it. Here two new reviewers look in every round, whatever the last two said. Rounds that the test had left out for that reason are made up for. Where a round changes nothing, the version is the same piece as the one before (file same) and keeps its grades. What the old rule would have given can be read from the same records: the first version that two reviewers let pass.
2. The message of the AI that revises cannot get lost (stream.py of the factory on all tasks).
3. Two versions are graded twice (g3, g3b), each time from scratch: the last one, and the one where the comparison starts (START: F3 on demanding tasks, F2 on everyday ones).
4. Only the last version is laid beside the first try line by line (cmp/trace_F10.json). Every mistake is followed through all versions afterwards, by history.py.

usage: ONET_ROOT=<local folder> [ONET_LEVEL=hard] python3 more.py --order <stage>/order.json --name L1 --shared /mnt/shared/loop/more/<everyday|demanding> --conc 0 --keep
  MORE_ROUNDS=10   the last round      MORE_FROM=<folder>   where the pieces of the test are (default: loop/third/demanding/t or loop/everyday/t)
<shared>/plan.json: {"L1": {"ranges": [[0, 25]], "conc": 14, "tasks": 25}}, read again every half minute. "conc": 0 pauses.
With --keep the folder of a piece stays on this machine, with the readable copies of every version: history.py and the judges from other companies need them.
Results: <shared>/t/<id>.tar.zst (everything) and <shared>/r/<id>.json (what the analysis needs)."""
import asyncio, hashlib, json, os, pathlib, random, re, shutil, signal, statistics as st, sys, time, traceback
HERE = pathlib.Path(__file__).resolve().parent; CODE = pathlib.Path(os.environ.get('ONET_CODE', 'ONETCODE')); sys.path[:0] = [str(HERE), str(CODE)]; os.chdir(CODE)
import run2 as N, run_all as R, common, prompts as P, judge3 as J, judge4 as J4, judge5 as J5, loop_prompts as Q, stream
from run_all import A, D, T, SH, TASKS, TOOLS, STAT, ROOT, ARC
HARD = N.HARD; LEVEL = 'demanding' if HARD else 'everyday'; FILES = pathlib.Path('/mnt/shared'); ONLY = {'claude-opus-5-6'}; ROUNDS = int(os.environ.get('MORE_ROUNDS', 10)); VERSIONS = [f'F{k}' for k in range(1, ROUNDS + 1)]; LAST = VERSIONS[-1]; START = 'F3' if HARD else 'F2'
FROM = [FILES / x for x in os.environ.get('MORE_FROM', 'loop/third/demanding/t' if HARD else 'loop/everyday/t').split(':')]; SKIPPED = 'nothing was changed in the round before'   # what loop.py wrote where the old rule left a round out
for x in ('r', 'c', 'failed', 'status'): (SH / x).mkdir(parents=True, exist_ok=True)
sha = lambda f: hashlib.sha1(f.read_bytes()).hexdigest()[:10]
MADE = {**{n: sha(CODE / n) for n in ('run2.py', 'run_all.py', 'common.py', 'prompts.py', 'standing.py', 'judge3.py', 'judge4.py', 'judge5.py', 'views.py')}, **{n: sha(HERE / n) for n in ('more.py', 'loop_prompts.py', 'stream.py')}}
if not N.MSG: N.MSG = True; N.add_line()   # everyday pieces are graded with the message too
assert J.FOLDER.count('message.md') == 1 and J4.FOLDER.count('message.md') == 1
_views = R.views; LOCK = {}; coin = lambda *a: int(hashlib.sha1(':'.join(map(str, a)).encode()).hexdigest(), 16)


def only_ours(ask):
    """a way to ask an agent in which an answer does not count if another model took part"""
    async def run_agent(prompt, **k):
        r = await ask(prompt, **k)
        if r and r['ok'] and set(r['rec'].get('models') or ONLY) != ONLY: print(time.strftime('%T'), 'another model answered', k.get('tag'), r['rec'].get('models'), flush=True); r = dict(r, ok=False, error='another model answered: ' + ', '.join(r['rec']['models']))
        return r
    return run_agent
common.run_agent = only_ours(common.run_agent)   # also for grade3 and everything else in run2.py
write = only_ours(stream.run_agent)   # for the agent that revises


async def views0(i, v):
    """readable copies of a version, made once"""
    async with LOCK.setdefault((i, v), asyncio.Lock()): return await _views(i, v)


class Gate(R.Gate):
    """the run's queue. If the machine is full, nobody starts, whatever the turn"""
    def full(s, pr): return R.Gate.full(s, 2)


class Turn:
    """the same queue, with earlier rounds first. So all pieces go through the rounds in step, and after each round there is a whole curve up to there"""
    def __init__(s, g, v): s.g = g; s.k = 0 if v == 'O' else int(v[1:])
    def at(s, pr): return s.g.at(pr + s.k / 100)


def occ(i): return D['occ'][T[i]['occ']]
def load(f): return json.loads(pathlib.Path(f).read_text())
def keep(f, x): t = f.with_name('.' + f.name + '.part'); t.write_text(json.dumps(x, ensure_ascii=False)); os.replace(t, f); return x
def same(i, v):
    """the version that v is identical with, followed back to one that has files of its own"""
    while (f := TASKS / str(i) / v / 'same').exists(): v = f.read_text()
    return v
def before(v): return 'O' if v == 'F1' else f'F{int(v[1:]) - 1}'
def stop(i, why): (TASKS / str(i) / 'why_failed.txt').write_text(why[:1500]); return False


async def unpack(i, g):
    """a finished piece of the test. Rounds that were left out there under the old rule are taken away, so that they are made now"""
    d = TASKS / str(i)
    if (d / 'unpacked').exists(): return True
    shutil.rmtree(d, ignore_errors=True); src = next((f for x in FROM if (f := x / f'{i}.tar.zst').exists()), None); d.mkdir(parents=True)
    if not src: return stop(i, 'no finished piece in ' + ', '.join(map(str, FROM)))
    async with R.CPU: rc, o, e = await R.sh('tar', '-I', 'zstd -d', '-xf', src, '-C', TASKS)
    if rc: return stop(i, f'tar: {rc} {e.decode(errors="replace")[-300:]}')
    if not (d / 'first/from').exists() or not (d / 'O/g3/t3.json').exists() or not (d / 'F2/ok').exists(): return stop(i, 'not a finished piece of the test')
    out = [v for v in VERSIONS if (d / v / 'why').exists() and (d / v / 'why').read_text() == SKIPPED]
    for v in out: shutil.rmtree(d / v)
    had = [v for v in VERSIONS if (d / v / 'ok').exists()]; assert had == VERSIONS[:len(had)], had
    for x in ('A', 'T'): shutil.rmtree(d / x, ignore_errors=True)   # not needed here. They stay in the test's own folder
    (d / 'loop.json').unlink(missing_ok=True); keep(d / 'unpacked', dict(src=str(src), had=had, made_up_for=out)); return True


def looked(i, v, part):
    """where the answer of a reviewer of round v is kept: beside the version that was looked at. The first two who look at a version are review_<part>.json, as in the test, later ones carry the round"""
    b = same(i, before(v)); return TASKS / str(i) / b / (f'review_{part}.json' if b == before(v) else f'review_{part}.{v}.json')


async def review(i, v, part, g):
    """one reviewer of round v, who looks at the version before it and knows nothing of earlier rounds"""
    b = same(i, before(v)); d = TASKS / str(i) / b; f = looked(i, v, part); r = None
    if f.exists(): return load(f)
    if not await views0(i, b): return None
    for k in range(3):
        r = await common.run_agent(Q.review_prompt(occ(i), N.listing(d), part), system=Q.REVIEW_SYSTEM, effort='high', tools=TOOLS, schema=Q.REVIEW_SCHEMA, box=N.box(i, b, f'r_{part}'), timeout=2400, tag=f'review_{part}:{v}:{i}', gate=Turn(g, v).at(1), meta=dict(stage='review', variant=v, task=i), retries=4); shutil.rmtree(d / f'box_r_{part}', ignore_errors=True)
        if r and r['ok']: return keep(f, dict(r['structured'], secs=round(r['secs']), out=r['rec']['out']))
    stop(i, f'review {part} for {v}: ' + str((r or {}).get('error'))); return None


def alike(x, y):
    """the same files, byte for byte, and the same message?"""
    a, b = ({str(p.relative_to(d)): p.read_bytes().strip() if p.name == 'note.md' else p.read_bytes() for p in d.rglob('*') if p.is_file()} for d in (x, y)); return a == b


def stays(i, v, b, why):
    d = TASKS / str(i) / v; d.mkdir(exist_ok=True); (d / 'why').write_text(why); (d / 'same').write_text(b); (d / 'ok').write_text(''); return True


async def revise(i, v, g):
    """round v: two reviewers look at the version before it, then the AI revises"""
    base = TASKS / str(i); d = base / v; b = same(i, before(v))
    if (d / 'ok').exists(): return True
    brief = (base / 'a/assignment/brief.md').read_text(errors='replace'); two = await asyncio.gather(*(review(i, v, p, g) for p in Q.PART))
    if any(x is None for x in two): return False
    points = [dict(p, by=k) for k, x in zip(Q.PART, two) for p in x['points']]; d.mkdir(exist_ok=True); keep(d / 'points.json', points)
    if not any(p['must'] for p in points): return stays(i, v, b, 'neither reviewer had anything that must be put right')
    prompt = Q.points_prompt(brief, points); r = None; w = d / 'w'
    def build():
        """the AI's desk as it left it, built afresh for every try"""
        shutil.rmtree(w, ignore_errors=True); w.mkdir(parents=True); (w / 'brief.md').write_text(brief); shutil.copytree(base / 'a/assignment/inputs', w / 'inputs'); shutil.copytree(base / b / 'sub', w / 'output'); shutil.move(w / 'output/note.md', w / 'message.md'); return w
    for k in range(4):
        r = await write(prompt, system=P.worker_system(occ(i)), effort=A.worker_effort, tools=TOOLS, net=False, box=build, timeout=4200, tag=f'{v}:{i}', gate=Turn(g, v).at(1), meta=dict(stage='revise', variant=v, task=i), retries=2)
        files = [f for f in (w / 'output').rglob('*') if f.is_file()]
        if not (r and r['ok'] and files): continue
        try: ans = load(w / 'answers.json')
        except (OSError, ValueError): ans = None
        shutil.rmtree(d / 'sub', ignore_errors=True); shutil.copytree(w / 'output', d / 'sub', ignore=shutil.ignore_patterns('__pycache__', '.~lock*', 'node_modules')); (d / 'sub/note.md').write_text(r['result'] or '(no covering note)'); bad = R.leaks(d / 'sub')
        if bad: print(time.strftime('%T'), i, v, 'something private in', bad, flush=True); continue
        if ans is not None: keep(d / 'answers.json', ans)
        keep(d / 'run.json', {**r['rec'], 'tries': k + 1}); shutil.rmtree(w, ignore_errors=True)
        if alike(d / 'sub', base / b / 'sub'): shutil.rmtree(d / 'sub'); return stays(i, v, b, 'the AI changed nothing')
        (d / 'ok').write_text(''); return True
    return stop(i, f'revise {v}: ' + str((r or {}).get('error') or 'nothing in output/'))


async def graded(i, v, g, sfx=''):
    """the run's nine graders, then judge5.py where the judges leave nothing to do although a mistake that matters was confirmed. sfx 'b': a second grading of the same version, from scratch"""
    d = TASKS / str(i) / v; q = d / f'g3{sfx}'
    if not await views0(i, v): return False
    g = Turn(g, v)
    if not await N.grade3(i, v, g, occ(i), sfx, N.worked(i)): return stop(i, f'grading {v}{sfx}')
    h = st.median(load(TASKS / str(i) / f'a/hours/{k}.json')['hours'] for k in '123'); big = [m['what'] for m in load(q / 'c.json')['mistakes'] if m['matters']]
    if not big or st.median(J4.minutes(load(q / f't{k}.json'), h) for k in '123'): return True
    async def fix(k):
        f = q / f'f{k}.json'
        if f.exists(): return True
        for t in range(3):
            r = await common.run_agent(J5.prompt(occ(i), N.listing(d), big, True), system=J5.SYSTEM, effort='high', tools=TOOLS, schema=J5.SCHEMA, box=N.box(i, v, f'f{k}{sfx}'), timeout=2400, tag=f'f{k}{sfx}:{v}:{i}', gate=g.at(0), meta=dict(stage='fix', variant=v + sfx, task=i), retries=4); shutil.rmtree(d / f'box_f{k}{sfx}', ignore_errors=True)
            if r and r['ok'] and J5.sound(r['structured'], len(big)): keep(f, dict(r['structured'], secs=round(r['secs']), out=r['rec']['out'])); return True
        return stop(i, f'minutes for the mistakes in {v}{sfx}')
    return all(await asyncio.gather(*(fix(k + 1) for k in range(J5.N_FIX))))


def pair(i, x, y, name):
    """two versions side by side. x goes to A/, y to B/. -> (builder of the folder, list of files in A, in B)"""
    base = TASKS / str(i); b = base / f'box_{name}'
    def build():
        shutil.rmtree(b, ignore_errors=True); b.mkdir(); shutil.copy(base / 'a/assignment/brief.md', b / 'brief.md'); shutil.copytree(base / 'a/assignment/inputs', b / 'inputs')
        for n, v in (('A', x), ('B', y)):
            hide = shutil.ignore_patterns('note.md*'); (b / n).mkdir(); shutil.copytree(base / v / 'sub', b / n / 'submission', ignore=hide); shutil.copytree(base / v / 'views', b / n / 'views', ignore=hide); shutil.copy(base / v / 'sub/note.md', b / n / 'message.md')
            ix = b / n / 'views/index.json'; m = load(ix); m.pop('note.md', None); ix.write_text(json.dumps(m))
        return b
    return build, *(N.listing(base / v).replace('submission/: ', f'{n}/submission/: ', 1).replace('\nviews/: ', f'\n{n}/views/: ', 1) for n, v in (('A', x), ('B', y)))


async def compare(i, v, g):
    """version v beside the first try, in random places, with the mistakes that were confirmed in either, shuffled (trace_prompt, as in the test)"""
    base = TASKS / str(i); f = base / f'cmp/trace_{v}.json'; w = same(i, v); r = None
    if f.exists() or w == 'O': return True
    x, y = (w, 'O') if coin('place', LEVEL, i, v, 'trace') % 2 else ('O', w)
    if not (await views0(i, 'O') and await views0(i, w)): return False
    build, la, lb = pair(i, x, y, f'trace_{v}'); L = []
    for s, c in (('first', 'first/c.json'), ('O', 'O/g3/c.json'), ('new', f'{w}/g3/c.json'), ('new', f'{w}/g3b/c.json')): L += [dict(of=s, k=k, what=m['what'], matters=m['matters'], **(dict(again=1) if 'g3b' in c else {})) for k, m in enumerate(load(base / c)['mistakes'])]
    random.Random(coin('order', LEVEL, i, v)).shuffle(L)
    for t in range(4):
        r = await common.run_agent(Q.trace_prompt(occ(i), la, lb, [m['what'] for m in L]), system=Q.PAIR_SYSTEM, effort='high', tools=TOOLS, schema=Q.TRACE_SCHEMA, box=build, timeout=2400, tag=f'trace:{v}:{i}', gate=g.at(0), meta=dict(stage='trace', variant=v, task=i), retries=4); shutil.rmtree(base / f'box_trace_{v}', ignore_errors=True)
        if not (r and r['ok']): continue
        s = r['structured']
        for m in s['mistakes']: m['reports'] = sorted({n for n in m['reports'] if 0 < n <= len(L)})
        if {n for m in s['mistakes'] for n in m['reports']} != set(range(1, len(L) + 1)) and t < 3: print(time.strftime('%T'), i, 'trace', v, 'a report is missing in the answer', flush=True); continue
        f.parent.mkdir(exist_ok=True); keep(f, dict(s, A=x, B=y, reports=L, secs=round(r['secs']), out=r['rec']['out'])); return True
    return stop(i, f'trace {v}: ' + str((r or {}).get('error')))


async def work(i, _v, g):
    """all rounds of one piece, one after the other. The grading of a round begins as soon as it is made"""
    asked = {}; ok = True
    def grade(v):
        w = same(i, v)
        if w not in asked: asked[w] = asyncio.create_task(graded(i, w, g))
    grade('O')
    try:
        for v in VERSIONS:
            ok = await revise(i, v, g)
            if not ok: break
            grade(v)
            if v in (START, LAST) and (w := same(i, v)) + 'b' not in asked: asked[w + 'b'] = asyncio.create_task(graded(i, w, g, 'b'))
    finally: done = await asyncio.gather(*asked.values(), return_exceptions=True)
    bad = [x for x in done if isinstance(x, BaseException)]
    if bad: raise bad[0]
    return ok and all(done) and await compare(i, LAST, g)


# ---------------------------------------------------------------- what the analysis needs, in one small file
def spent(d):
    x = load(d / 'run.json') if (d / 'run.json').exists() else None; return x and {**{k: x.get(k) for k in ('secs', 'out', 'turns', 'cost', 'tries')}, **{k: x[k] for k in ('ends', 'ends_words', 'took') if k in x}}


def summary(i, v, sfx=''):
    """word for word as in loop.py"""
    d = TASKS / str(i) / v; q = d / f'g3{sfx}'; c = load(q / 'c.json'); H = [load(TASKS / str(i) / f'a/hours/{k}.json')['hours'] for k in '123']; h = st.median(H); t = [load(q / f't{k}.json') for k in '123']; j = [load(q / f'j{k}.json') for k in '123']; F = [load(q / f'f{k}.json') for k in '123' if (q / f'f{k}.json').exists()]
    left = st.median(J4.minutes(x, h) for x in t); big = sum(m['matters'] for m in c['mistakes']); files = [f for f in (d / 'sub').rglob('*') if f.is_file() and f.name != 'note.md']
    return dict(mistakes=[[m['what'], m['kind'], m['matters']] for m in c['mistakes']], matter=big, slips=len(c['mistakes']) - big, judged=left, left=J5.settle(F, h) if F else left, free=not left and not big, hours=h, nothing=sum(x['left'] == 'nothing' for x in t), better=st.median(x['better'] for x in j), grade=st.median(x['grade'] for x in j), reading=st.median(x['reading'] for x in t),
                reports=[len(load(q / f'i{k}.json')['mistakes']) for k in '12'], votes=dict(left=[[J4.minutes(x, h), x['left'], x['why']] for x in t], better=[x['better'] for x in j], grade=[x['grade'] for x in j]), todo=[[y['what'], y['minutes']] for y in sorted(t, key=lambda x: J4.minutes(x, h))[1]['todo']], fix=[[J5.minutes(x), [[y['what'], y['minutes']] for y in x['fixes']]] for x in F],
                verdict=c['verdict'], files=len(files), bytes=sum(f.stat().st_size for f in files), words=len((d / 'sub/note.md').read_text(errors='replace').split()), run=spent(d))


def finish_record(i):
    """as in loop.py. New: versions[v].round holds the two reviewers of round v, also where they let the piece pass; versions[v].again is the second grading of the last version and of the one where the comparison starts"""
    base = TASKS / str(i); V = {}
    for v in ['O', *VERSIONS]:
        s = same(i, v); V[v] = dict(same=s, why=(base / v / 'why').read_text(), run=spent(base / v)) if s != v else dict(same=v, **summary(i, v))
        if v != 'O': V[v].update({k: load(f) if (f := base / v / f'{k}.json').exists() else None for k in ('points', 'answers')}, round={p: load(f) for p in Q.PART if (f := looked(i, v, p)).exists()})
    for w in {same(i, START), same(i, LAST)}: V[w]['again'] = summary(i, w, 'b')
    first = load(base / 'first/c.json'); card = load(base / 'a/key' / ('guide.json' if HARD else 'card.json'))
    return dict(id=i, level=LEVEL, job=occ(i)['title'], task=T[i]['text'], title=card.get('title'), first=dict(mistakes=[[m['what'], m['kind'], m['matters']] for m in first['mistakes']], source=(base / 'first/from').read_text()), unpacked=load(base / 'unpacked'), versions=V, cmp={f.stem: load(f) for f in sorted((base / 'cmp').glob('*.json'))} if (base / 'cmp').exists() else {}, made=dict(MADE, t=round(time.time()), machine=A.name))


async def finish(i):
    base = TASKS / str(i); rec = finish_record(i); (base / 'why_failed.txt').unlink(missing_ok=True); keep(base / 'loop.json', rec)
    for x in [*base.glob('*/w'), *base.glob('*/box_*'), *base.glob('box_*')]: shutil.rmtree(x, ignore_errors=True)
    tar = ARC / f'{i}.tar.zst'; hide = [f'--exclude={i}/{v}/views' for v in ['O', *VERSIONS]]   # the readable copies stay on this machine
    async with R.CPU: rc, o, e = await R.sh('tar', *hide, '-I', 'zstd -6', '-cf', tar, '-C', TASKS, str(i))
    if rc: return stop(i, f'tar: {e.decode(errors="replace")[-300:]}')
    for k in range(6):
        try:
            for src, to in ((base / 'loop.json', SH / 'r' / f'{i}.json'), (tar, SH / 't' / tar.name)): tmp = to.parent / f'.{i}.{A.name}.part'; await asyncio.to_thread(shutil.copyfile, src, tmp); await asyncio.to_thread(os.replace, tmp, to)
            break
        except OSError as x: err = x; await asyncio.sleep(10 * (k + 1))
    else: return stop(i, f'copy: {err!r}')
    tar.unlink(missing_ok=True)
    if not A.keep: shutil.rmtree(base, ignore_errors=True)
    return True


async def yes(*a): return True
R.author, R.attempt, R.views, R.grade, R.finish, R.picked = unpack, yes, yes, work, finish, lambda i, n: False


def copy_logs():
    q = SH / 'logs' / A.name
    try:
        q.mkdir(parents=True, exist_ok=True)
        for n in ('ledger.jsonl', 'run.log'):
            if (ROOT / n).exists(): shutil.copyfile(ROOT / n, q / n)
    except OSError as x: print(time.strftime('%T'), 'log not copied:', repr(x)[:120], flush=True)


async def main():
    order = load(A.order); g = Gate(A.conc); kp = asyncio.create_task(R.keeper(g)); begun = {}; busy = [0]; waiting = []; n = 0; room = 0
    def stop_(*a): R.STOP = True
    signal.signal(signal.SIGUSR1, stop_)
    async def guarded(i):
        try:
            for k in range(3):
                if R.STOP: return
                if await R.one(i, g): break
                await asyncio.sleep(45)
            else: w = TASKS / str(i) / 'why_failed.txt'; (SH / 'failed' / f'{A.name}.jsonl').open('a').write(json.dumps(dict(id=i, t=round(time.time()), why=w.read_text()[:600] if w.exists() else '?')) + '\n')
        finally: busy[0] -= 1
    while not R.STOP:
        if n % 10 == 0:
            try:
                me = load(SH / 'plan.json').get(A.name, {}); c = int(me.get('conc', A.conc)); room = int(me.get('tasks', 25)) if c else 0
                if c != g.max: g.cur = c if c > g.max else min(g.cur, c); g.max = c
                todo = [order[q] for r in me.get('ranges', []) for q in range(r[0], min(r[1], len(order)), r[2] if len(r) > 2 else 1)]; STAT['given'] = len(todo); waiting = [i for i in dict.fromkeys(todo) if i not in begun]; STAT['left'] = len(waiting)
                if me.get('stop'): R.STOP = True
            except (OSError, ValueError) as x: print(time.strftime('%T'), 'plan not read:', repr(x)[:120], flush=True)
            if n % 100 == 0: await asyncio.to_thread(copy_logs)
        while waiting and busy[0] < room and not R.STOP: i = waiting.pop(0); (SH / 'c' / f'{i}.{A.name}').touch(); busy[0] += 1; begun[i] = asyncio.create_task(guarded(i))
        n += 1; await asyncio.sleep(3)
    await asyncio.gather(*begun.values()); copy_logs(); kp.cancel(); print('FINISHED', STAT['done'], 'new,', STAT['had'], 'already done,', STAT['failed'], 'failed', [i for i, _ in STAT['fails']], flush=True)
if __name__ == '__main__': asyncio.run(main())
