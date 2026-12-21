"""The agentic factory on all tasks (the author of the study, 2026-12-12), after the test on 200 tasks in /mnt/shared/loop. Same steps, same prompts (loop_prompts.py, unchanged), same graders (run/, a copy of the run's own programs).

For every piece: the finished first try is taken from the run, with the grades it has. Two reviewers, who know no grades and no answer key, look through the work, and the AI that made it gets their comments and revises it. That is one round, and the next round works on its result. Then the run's graders grade the last version as they graded the first try, not knowing that there was one, and one agent compares the last version with the first try line by line: which mistakes were put right, and which are new.
If no reviewer has anything that must be put right, or if the AI hands back exactly what it got, the work stays as it is, and keeps its grades.

A stage is a shared folder, such as /mnt/shared/factory/demanding:
  settings.json   what is done with every piece: {"level": "demanding", "versions": ["F1", "F2"], "from": ["run3/t"], "middle": 5, "trace": true}
                  versions: the rounds, F1, F2, F3. ["A"] is one more look by the AI itself, without reviewers
                  from: folders with finished pieces, searched in this order. The first one that can be used counts: graded with the AI's message, and no other model took part
                  middle: the versions before the last are graded too for one piece in so many, picked by chance (0: for none)
                  trace: compare the last version with the first try
                  control: for one piece in so many, picked by chance, the first try is graded once more, by the same machines at the same time. It shows whether the graders are still as they were days before (0: for none)
                  fresh: grade every first try anew, by the same machines, instead of taking the grades it has (for pieces that were graded without the AI's message)
                  site: make the small record for the map (default true)      fix: the folder in /mnt/shared/fix with the run's own answers on how long mistakes take to put right
                  tasks: a file in the stage with tasks that are not O*NET's, [{"id", "occ", "text"}]. Their pieces can hold a/fetch.json, a list of files to load into a/assignment/inputs. These do not go into the archive
  order.json      the task numbers (read again every half minute)
  plan.json       {"m3": {"ranges": [[start, stop, step], ...], "conc": 14}}: which positions of the order a machine takes, and how many agents it may have at once. Read again every half minute. "tasks": pieces in work at once, if not 0.85 times conc
  c/<id>.<machine>   a piece that was begun, and where      status/, logs/, failed/   what each machine says
Results: r/<id>.json (everything the analysis needs), s/<id>.tar (rec.json and page images of the last version, as in run2/s and run3/s, for the map), t/<id>.tar.zst (the whole folder; it marks the piece as finished)

usage: ONET_ROOT=<local folder> [ONET_CODE=<folder with the run's programs>] python3 factory.py --order <stage>/order.json --name m3 --shared <stage> --conc 0      (go.sh does this)"""
import asyncio, hashlib, json, os, pathlib, random, re, shutil, signal, statistics as st, sys, time, traceback, urllib.parse, urllib.request
HERE = pathlib.Path(__file__).resolve().parent; CODE = pathlib.Path(os.environ.get('ONET_CODE', HERE / 'run')); FILES = pathlib.Path('/mnt/shared'); SET = json.loads((pathlib.Path(sys.argv[sys.argv.index('--shared') + 1]) / 'settings.json').read_text())
for x in ('ONET_MSG', 'ONET_LEVEL', 'ONET_REPEAT'): os.environ.pop(x, None)
if SET['level'] == 'demanding': os.environ['ONET_LEVEL'] = 'hard'   # run2.py looks at this when it is loaded
sys.path[:0] = [str(HERE), str(CODE)]; os.chdir(CODE)
import run2 as N, run_all as R, common, prompts as P, judge3 as J, judge4 as J4, judge5 as J5, loop_prompts as Q, stream
from run_all import A, D, T, SH, TASKS, TOOLS, STAT, ROOT, ARC
HARD = N.HARD; LEVEL = SET['level']; assert HARD == (LEVEL == 'demanding') and LEVEL in ('demanding', 'everyday'); ONLY = {'claude-opus-5-6'}; VERSIONS = SET['versions']; LAST = VERSIONS[-1]; FROM = [FILES / x for x in SET['from']]; MIDDLE = SET.get('middle', 0); TRACE = SET.get('trace', True); CONTROL = SET.get('control', 0); FRESH = SET.get('fresh', False); SITE = SET.get('site', True); FIX = FILES / 'fix' / SET.get('fix', 'h' if HARD else 'e'); HF = 'https://huggingface.co/datasets/openai/gdpval/resolve/main/'
for t in json.loads((SH / SET['tasks']).read_text()) if SET.get('tasks') else []: T[t['id']] = t
for x in ('r', 's', 'c', 'failed', 'status'): (SH / x).mkdir(parents=True, exist_ok=True)
sha = lambda f: hashlib.sha1(f.read_bytes()).hexdigest()[:10]
MADE = {**{n: sha(CODE / n) for n in ('run2.py', 'run_all.py', 'common.py', 'prompts.py', 'standing.py', 'judge3.py', 'judge4.py', 'judge5.py', 'views.py', 'siterec2.py')}, **{n: sha(HERE / n) for n in ('factory.py', 'loop_prompts.py', 'stream.py')}, 'settings': SET}
if not N.MSG: N.MSG = True; N.add_line()   # everyday pieces are graded with the message too
assert J.FOLDER.count('message.md') == 1 and J4.FOLDER.count('message.md') == 1
_views = R.views; LOCK = {}; coin = lambda *a: int(hashlib.sha1(':'.join(map(str, a)).encode()).hexdigest(), 16)

class OutOfTime(Exception): pass
def only_ours(ask):
    """a way to ask an agent in which an answer does not count if another model took part. If all goes of a call are used up and the last one ran out of time, the piece is given up at once, because more of them would take a day: long.py does such pieces, with more time"""
    async def run_agent(prompt, **k):
        r = await ask(prompt, **k)
        if r and not r['ok'] and r['rec'].get('rc') == 'timeout': raise OutOfTime(f"OUT OF TIME: {k.get('tag')}, {k.get('retries', 4) + 1} goes of {k.get('timeout')} s")
        if r and r['ok'] and set(r['rec'].get('models') or ONLY) != ONLY: print(time.strftime('%T'), 'another model answered', k.get('tag'), r['rec'].get('models'), flush=True); r = dict(r, ok=False, error='another model answered: ' + ', '.join(r['rec']['models']))
        return r
    return run_agent
common.run_agent = only_ours(common.run_agent)   # the run's own way, also for grade3 and everything else in run2.py
write = only_ours(stream.run_agent)   # for the agent that revises: the same, but its message to the client is not lost if it leaves a command running (see stream.py)


async def views0(i, v):
    """readable copies of a version, made once"""
    async with LOCK.setdefault((i, v), asyncio.Lock()): return await _views(i, v)


def occ(i): return D['occ'][T[i]['occ']]
def load(f): return json.loads(pathlib.Path(f).read_text())
def keep(f, x): t = f.with_name('.' + f.name + '.part'); t.write_text(json.dumps(x, ensure_ascii=False)); os.replace(t, f); return x
def same(i, v):
    """the version that v is identical with, followed back to one that has files of its own"""
    while (f := TASKS / str(i) / v / 'same').exists(): v = f.read_text()
    return v
def before(v): return 'O' if v in ('A', 'F1') else f'F{int(v[1:]) - 1}'
def stop(i, why): (TASKS / str(i)).mkdir(exist_ok=True); (TASKS / str(i) / 'why_failed.txt').write_text(why[:1500]); return False
def wanted(i, v):
    """is this version graded? The last one always, one before it for one piece in MIDDLE"""
    return v == LAST or bool(MIDDLE) and coin('middle', LEVEL, i) % MIDDLE == 0
def control(i): return bool(CONTROL) and coin('control', LEVEL, i) % CONTROL == 0


def fetch(a):
    """the files of a request that are not ours to pass on: loaded from where they are published, and never put into an archive"""
    for p in load(a / 'fetch.json'):
        to = a / 'assignment/inputs' / p.rsplit('/', 1)[-1]; to.parent.mkdir(parents=True, exist_ok=True); err = None
        if to.exists(): continue
        for k in range(4):
            try:
                with urllib.request.urlopen(HF + urllib.parse.quote(p), timeout=120) as r: b = r.read()
                to.write_bytes(b); break
            except Exception as x: err = x; time.sleep(3 * (k + 1))
        else: raise err


async def unpack(i, g):
    """the finished first try with its grades, as version O"""
    d = TASKS / str(i); why = []
    if (d / 'a/ok').exists() and (d / 'O/ok').exists(): return True
    for x in FROM:
        src = x / f'{i}.tar.zst'
        if not await asyncio.to_thread(src.exists): why.append(f'not in {x}'); continue
        shutil.rmtree(d, ignore_errors=True); d.mkdir(parents=True)
        async with R.CPU: rc, o, e = await R.sh('tar', '-I', 'zstd -d', '-xf', src, '-C', TASKS)
        if rc: why.append(f'{src}: tar {rc} {e.decode(errors="replace")[-200:]}'); continue
        try: rec = load(d / 'site/rec.json'); other = set(rec.get('models') or ()) - ONLY
        except (OSError, ValueError) as y: why.append(f'{src}: no record, {y!r}'); continue
        if other: why.append(f'{src}: another model took part, {sorted(other)}'); continue
        if not rec.get('msg') and not FRESH: why.append(f'{src}: graded without the message'); continue
        if not all((d / f'a/hours/{k}.json').exists() for k in '123') or not ((d / 'real/g3/t3.json').exists() or FRESH) or not (d / 'real/sub/note.md').exists(): why.append(f'{src}: hours, grades or message missing'); continue
        break
    else: return stop(i, 'NOT USABLE: ' + '; '.join(why))
    (d / 'first').mkdir(); (d / 'real').rename(d / 'O'); shutil.move(d / 'site/rec.json', d / 'first/rec.json'); (d / 'first/from').write_text(str(src))
    if (d / 'version.json').exists(): (d / 'version.json').rename(d / 'first/version.json')
    if FRESH and (d / 'O/g3').exists(): shutil.move(d / 'O/g3', d / 'first/g3')
    for x in [y for y in (d / 'O').glob('g3*') if y.name != 'g3'] + [d / 'site', d / 'weak', d / 'doctored', d / 'O/views']: shutil.rmtree(x, ignore_errors=True)
    (d / 'a/assignment/inputs').mkdir(exist_ok=True)
    if (d / 'a/fetch.json').exists(): await asyncio.to_thread(fetch, d / 'a')
    (d / 'O/ok').write_text(''); return True


async def review(i, v, part, g):
    """one reviewer of the factory on version v. A piece that begins waits until nothing else does, and until the machine has room"""
    d = TASKS / str(i) / v; f = d / f'review_{part}.json'; r = None
    if f.exists(): return load(f)
    if not await views0(i, v): return None
    for k in range(3):
        r = await common.run_agent(Q.review_prompt(occ(i), N.listing(d), part), system=Q.REVIEW_SYSTEM, effort='high', tools=TOOLS, schema=Q.REVIEW_SCHEMA, box=N.box(i, v, f'r_{part}'), timeout=2400, tag=f'review_{part}:{v}:{i}', gate=g.at(3 if v == 'O' else 1), meta=dict(stage='review', variant=v, task=i), retries=4); shutil.rmtree(d / f'box_r_{part}', ignore_errors=True)
        if r and r['ok']: return keep(f, dict(r['structured'], secs=round(r['secs']), out=r['rec']['out']))
    stop(i, f'review {part} of {v}: ' + str((r or {}).get('error'))); return None


async def both(*a):
    """waits for all of them, also when one breaks off. Nothing may go on in a piece's folder after the piece has failed, because it is tried again there"""
    out = await asyncio.gather(*a, return_exceptions=True); bad = [x for x in out if isinstance(x, BaseException)]
    if bad: raise bad[0]
    return out


def alike(x, y):
    """the same files, byte for byte, and the same message?"""
    a, b = ({str(p.relative_to(d)): p.read_bytes().strip() if p.name == 'note.md' else p.read_bytes() for p in d.rglob('*') if p.is_file()} for d in (x, y)); return a == b


def stays(i, v, b, why):
    d = TASKS / str(i) / v; d.mkdir(exist_ok=True); (d / 'why').write_text(why); (d / 'same').write_text(b); (d / 'ok').write_text(''); return True


async def revise(i, v, g):
    """makes version v from the one before it"""
    base = TASKS / str(i); d = base / v; b = same(i, before(v))
    if (d / 'ok').exists(): return True
    brief = (base / 'a/assignment/brief.md').read_text(errors='replace'); points = None
    if v[0] == 'F':
        if v != 'F1' and (base / before(v) / 'same').exists(): return stays(i, v, b, 'nothing was changed in the round before')
        two = await both(*(review(i, b, p, g) for p in Q.PART))
        if not all(two): return False
        points = [dict(p, by=k) for k, x in zip(Q.PART, two) for p in x['points']]
        if not any(p['must'] for p in points): return stays(i, v, b, 'neither reviewer had anything that must be put right')
    prompt = Q.again_prompt(brief) if points is None else Q.points_prompt(brief, points); r = None; w = d / 'w'
    def build():
        """the AI's desk as it left it, built afresh for every try"""
        shutil.rmtree(w, ignore_errors=True); w.mkdir(parents=True); (w / 'brief.md').write_text(brief); shutil.copytree(base / 'a/assignment/inputs', w / 'inputs'); shutil.copytree(base / b / 'sub', w / 'output'); shutil.move(w / 'output/note.md', w / 'message.md'); return w
    d.mkdir(exist_ok=True)
    if points is not None: keep(d / 'points.json', points)
    for k in range(4):
        r = await write(prompt, system=P.worker_system(occ(i)), effort=A.worker_effort, tools=TOOLS, net=False, box=build, timeout=4200, tag=f'{v}:{i}', gate=g.at(2), meta=dict(stage='revise', variant=v, task=i), retries=2)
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
    """the run's nine graders, then judge5.py where the judges leave nothing to do although a mistake that matters was confirmed. The first try has its grades (only the minutes of judge5.py are added, the run keeps those elsewhere), except with sfx 'b': the control, a second grading of the first try"""
    d = TASKS / str(i) / v; q = d / f'g3{sfx}'
    if not await views0(i, v): return False
    if (v != 'O' or sfx or FRESH) and not await N.grade3(i, v, g, occ(i), sfx, N.worked(i)): return stop(i, f'grading {v}{sfx}')
    h = st.median(load(TASKS / str(i) / f'a/hours/{k}.json')['hours'] for k in '123'); big = [m['what'] for m in load(q / 'c.json')['mistakes'] if m['matters']]
    if not big or st.median(J4.minutes(load(q / f't{k}.json'), h) for k in '123'): return True
    if v == 'O' and not sfx and not FRESH and (a := mended(i, big)): [keep(q / f'f{k + 1}.json', x) for k, x in enumerate(a)]
    async def fix(k):
        f = q / f'f{k}.json'
        if f.exists(): return True
        for t in range(3):
            r = await common.run_agent(J5.prompt(occ(i), N.listing(d), big, True), system=J5.SYSTEM, effort='high', tools=TOOLS, schema=J5.SCHEMA, box=N.box(i, v, f'f{k}{sfx}'), timeout=2400, tag=f'f{k}{sfx}:{v}:{i}', gate=g.at(0), meta=dict(stage='fix', variant=v + sfx, task=i), retries=4); shutil.rmtree(d / f'box_f{k}{sfx}', ignore_errors=True)
            if r and r['ok'] and J5.sound(r['structured'], len(big)): keep(f, dict(r['structured'], secs=round(r['secs']), out=r['rec']['out'])); return True
        return stop(i, f'minutes for the mistakes in {v}{sfx}')
    return all(await asyncio.gather(*(fix(k + 1) for k in range(J5.N_FIX))))


def mended(i, big):
    """the run's own answers on how long the mistakes of the first try take to put right (fix5.py), if they are there"""
    f = FIX / f'{i}.{J5.key(big)}.json'
    try: v = load(f)['votes']; return v if len(v) == J5.N_FIX and all(J5.sound(x, len(big)) for x in v) else None
    except (OSError, ValueError, KeyError): return None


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


async def compare(i, w, g):
    """version w beside the first try, in random places, with the mistakes that were confirmed in either, shuffled"""
    base = TASKS / str(i); f = base / f'cmp/trace_{w}.json'; name = f'trace_{w}'; r = None
    if f.exists(): return True
    x, y = (w, 'O') if coin('place', LEVEL, i, w, 'trace') % 2 else ('O', w)
    if not (await views0(i, 'O') and await views0(i, w)): return False
    build, la, lb = pair(i, x, y, name); L = [dict(of=s, k=k, what=m['what'], matters=m['matters']) for s, v in (('O', 'O'), ('new', w)) for k, m in enumerate(load(base / v / 'g3/c.json')['mistakes'])]; random.Random(coin('order', LEVEL, i, w)).shuffle(L)
    for t in range(4):
        r = await common.run_agent(Q.trace_prompt(occ(i), la, lb, [m['what'] for m in L]), system=Q.PAIR_SYSTEM, effort='high', tools=TOOLS, schema=Q.TRACE_SCHEMA, box=build, timeout=2400, tag=f'trace:{w}:{i}', gate=g.at(0), meta=dict(stage='trace', variant=w, task=i), retries=4); shutil.rmtree(base / f'box_{name}', ignore_errors=True)
        if not (r and r['ok']): continue
        s = r['structured']
        for m in s['mistakes']: m['reports'] = sorted({n for n in m['reports'] if 0 < n <= len(L)})
        if {n for m in s['mistakes'] for n in m['reports']} != set(range(1, len(L) + 1)) and t < 3: print(time.strftime('%T'), i, 'trace', w, 'a report is missing in the answer', flush=True); continue
        f.parent.mkdir(exist_ok=True); keep(f, dict(s, A=x, B=y, reports=L, secs=round(r['secs']), out=r['rec']['out'])); return True
    return stop(i, f'trace {w}: ' + str((r or {}).get('error')))


async def work(i, _v, g):
    """all rounds of one piece, one after the other. The grading of a round begins as soon as it is made"""
    asked = {'O': asyncio.create_task(graded(i, 'O', g))}; ok = True
    def grade(v):
        w = same(i, v)
        if w not in asked: asked[w] = asyncio.create_task(graded(i, w, g))
    if control(i): asked['again'] = asyncio.create_task(graded(i, 'O', g, 'b'))
    try:
        for v in VERSIONS:
            ok = await revise(i, v, g)
            if not ok: break
            if wanted(i, v): grade(v)
    finally: done = await both(*asked.values())
    if not ok or not all(done): return False
    w = same(i, LAST); return w == 'O' or not TRACE or await compare(i, w, g)


# ---------------------------------------------------------------- what the analysis and the map need
def spent(d):
    """what the version cost. ends, ends_words, took: only if the AI ended its turn more than once (see stream.py)"""
    x = load(d / 'run.json') if (d / 'run.json').exists() else None; return x and {**{k: x.get(k) for k in ('secs', 'out', 'turns', 'cost', 'tries')}, **{k: x[k] for k in ('ends', 'ends_words', 'took') if k in x}}
def words(d): return len((d / 'sub/note.md').read_text(errors='replace').split())


def summary(i, v, sfx=''):
    """as in the test (loop.py), so the same programs can read it"""
    d = TASKS / str(i) / v; q = d / f'g3{sfx}'; c = load(q / 'c.json'); H = [load(TASKS / str(i) / f'a/hours/{k}.json')['hours'] for k in '123']; h = st.median(H); t = [load(q / f't{k}.json') for k in '123']; j = [load(q / f'j{k}.json') for k in '123']; F = [load(q / f'f{k}.json') for k in '123' if (q / f'f{k}.json').exists()]
    left = st.median(J4.minutes(x, h) for x in t); big = sum(m['matters'] for m in c['mistakes']); files = [f for f in (d / 'sub').rglob('*') if f.is_file() and f.name != 'note.md']
    return dict(mistakes=[[m['what'], m['kind'], m['matters']] for m in c['mistakes']], matter=big, slips=len(c['mistakes']) - big, judged=left, left=J5.settle(F, h) if F else left, free=not left and not big, hours=h, nothing=sum(x['left'] == 'nothing' for x in t), better=st.median(x['better'] for x in j), grade=st.median(x['grade'] for x in j), reading=st.median(x['reading'] for x in t),
                reports=[len(load(q / f'i{k}.json')['mistakes']) for k in '12'], votes=dict(left=[[J4.minutes(x, h), x['left'], x['why']] for x in t], better=[x['better'] for x in j], grade=[x['grade'] for x in j]), todo=[[y['what'], y['minutes']] for y in sorted(t, key=lambda x: J4.minutes(x, h))[1]['todo']], fix=[[J5.minutes(x), [[y['what'], y['minutes']] for y in x['fixes']]] for x in F],
                verdict=c['verdict'], files=len(files), bytes=sum(f.stat().st_size for f in files), words=words(d), run=spent(d))


TELL = re.compile(r'\b(?:(?:earlier|previous|prior|first|original|old|last) (?:version|draft|pass|attempt)|(?:revised|corrected|updated|amended|new|second|final) (?:version|draft)|re-?checked|reviewers?|corrections?|I (?:have )?(?:also )?(?:corrected|fixed|revised|changed|updated)|now (?:fixed|corrected)|v[2-9]|rev(?:ision)? ?[2-9b-d])\b', re.I)
def finish_record(i):
    base = TASKS / str(i); V = {}
    for v in ['O', *VERSIONS]:
        s = same(i, v); V[v] = dict(same=s, why=(base / v / 'why').read_text(), run=spent(base / v)) if s != v else dict(same=v, **summary(i, v)) if (base / v / 'g3/t3.json').exists() else dict(same=v, graded=False, words=words(base / v), run=spent(base / v))   # graded: False stands for a version in the middle that nobody was asked to grade
        if s == v and v != 'O': note = (base / v / 'sub/note.md').read_text(errors='replace'); old = {x.lower() for x in TELL.findall((base / 'O/sub/note.md').read_text(errors='replace'))}; V[v]['tell'] = sorted({x for x in TELL.findall(note) if x.lower() not in old})
        if v != 'O': V[v].update({k: load(f) if (f := base / v / f'{k}.json').exists() else None for k in ('points', 'answers')})
        for p in Q.PART:
            if (f := base / v / f'review_{p}.json').exists(): V[v].setdefault('reviews', {})[p] = load(f)
    if control(i): V['O']['again'] = summary(i, 'O', 'b')
    # first.t: when the run finished the first try. If run2/t or run3/t holds a later one now, the first try was made or graded again since
    card = load(base / 'a/key' / ('guide.json' if HARD else 'card.json'))
    return dict(id=i, level=LEVEL, job=occ(i)['title'], task=T[i]['text'], title=card.get('title'), first=dict(mistakes=V['O']['mistakes'], source=(base / 'first/from').read_text(), t=load(x).get('t') if (x := base / 'first/version.json').exists() else None), versions=V, cmp={f.stem: load(f) for f in sorted((base / 'cmp').glob('*.json'))} if (base / 'cmp').exists() else {}, made=dict(MADE, t=round(time.time()), machine=A.name))


HAS = dict(yes=2, partly=1, no=0)
def changes(c):
    """[what, does it matter, what became of it] for every mistake of the comparison: gone, better (partly put right), still, new, worse (partly there before). A report that fits neither version is left out"""
    o, n = ('A', 'B') if c['A'] == 'O' else ('B', 'A'); out = []
    for m in c['mistakes']:
        a, b = HAS[m[o]], HAS[m[n]]
        if a or b: out.append([m['what'], int(m['matters']), 'gone' if not b else 'new' if not a else 'better' if b < a else 'worse' if b > a else 'still'])
    return sorted(out, key=lambda x: (-x[1], ('new', 'worse', 'still', 'better', 'gone').index(x[2])))


def factory(i, rec):
    """what the map can say about the factory's work on this piece. minutes: how long the AI took, with the first try and with reviewers who work at the same time"""
    V = rec['versions']; w = same(i, LAST); secs = (V['O']['run'] or {}).get('secs') or 0; rounds = []
    for v in VERSIONS:
        b = before(v); rv = V[b].get('reviews') or {} if v[0] == 'F' and same(i, b) == b else {}; P_ = [p for x in rv.values() for p in x['points']]   # a round after one that changed nothing has no reviewers
        secs += max((x['secs'] for x in rv.values()), default=0) + ((V[v]['run'] or {}).get('secs') or 0)
        rounds.append(dict(version=v, stayed=V[v].get('why'), points=[sum(p['must'] for p in P_), sum(not p['must'] for p in P_)], done=[sum(str(a.get('done')).lower() == k for a in V[v].get('answers') or [] if isinstance(a, dict)) for k in ('yes', 'partly', 'no')]))
    c = rec['cmp'].get(f'trace_{w}'); return dict(version=w, changed=w != 'O', minutes=round(secs / 60, 1), rounds=rounds, changes=changes(c) if c else [])


async def finish(i):
    base = TASKS / str(i); rec = finish_record(i); (base / 'why_failed.txt').unlink(missing_ok=True); w = same(i, LAST); site = base / 'site'; f = site / 'rec.json'
    if SITE and not (site / 'ok').exists():   # the same small record as for the first try, made from the last version. Where nothing was changed it only says so
        shutil.rmtree(site, ignore_errors=True)
        if w == 'O': site.mkdir(); x = dict(id=i, level=LEVEL)
        else:
            async with R.CPU: rc, o, e = await R.sh(sys.executable, CODE / 'siterec2.py', base, site, w)
            if rc: return stop(i, f'site record: {rc} {e.decode(errors="replace")[-600:]}')
            x = load(f); F = [load(q) for k in '123' if (q := base / w / f'g3/f{k}.json').exists()]
            if F: x['fix'] = [[[y['what'], y['minutes']] for y in sorted(v['fixes'], key=lambda y: y['mistake'])] for v in F]
        keep(f, dict(x, msg=1, factory=factory(i, rec))); (site / 'ok').write_text('')
    keep(base / 'loop.json', rec)
    for x in [*base.glob('*/views'), *base.glob('*/w'), *base.glob('*/box_*'), *base.glob('box_*')]: shutil.rmtree(x, ignore_errors=True)
    tar = ARC / f'{i}.tar.zst'; small = ARC / f'{i}.tar'; rc2 = 0; e2 = b''; leave = [f'--exclude={i}/a/assignment/inputs/*'] if (base / 'a/fetch.json').exists() else []
    async with R.CPU:
        rc, o, e = await R.sh('tar', *leave, '-I', 'zstd -6', '-cf', tar, '-C', TASKS, str(i))
        if SITE: rc2, o, e2 = await R.sh('tar', '--exclude=./ok', '-cf', small, '-C', site, '.')
    if rc or rc2: return stop(i, f'tar: {(e + e2).decode(errors="replace")[-300:]}')
    for k in range(6):
        try:
            for src, to in ((base / 'loop.json', SH / 'r' / f'{i}.json'), *([(small, SH / 's' / small.name)] if SITE else []), (tar, SH / 't' / tar.name)): tmp = to.parent / f'.{i}.{A.name}.part'; await asyncio.to_thread(shutil.copyfile, src, tmp); await asyncio.to_thread(os.replace, tmp, to)   # the full archive last: it marks the piece as finished
            break
        except OSError as x: err = x; await asyncio.sleep(10 * (k + 1))
    else: return stop(i, f'copy: {err!r}')
    tar.unlink(missing_ok=True); small.unlink(missing_ok=True)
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
    g = R.Gate(A.conc); kp = asyncio.create_task(R.keeper(g)); begun = {}; busy = [0]; waiting = []; taken = set(); had = set(); n = 0; room = 0
    def stop_(*a): R.STOP = True
    signal.signal(signal.SIGUSR1, stop_)
    async def guarded(i):
        w = TASKS / str(i) / 'why_failed.txt'
        try:
            for k in range(3):
                if R.STOP: return
                if await R.one(i, g): return
                why = w.read_text() if w.exists() else '?'; late = re.findall('OUT OF TIME.*', why); why = late[-1] if late else why   # the last one: a traceback also shows the line of the program
                if late or why.startswith('NOT USABLE'): STAT['fails'] = [f for f in STAT['fails'] if f[0] != i]; STAT['failed'] = len(STAT['fails']); break   # another try would change nothing. It is listed in failed/, and is no fault of this machine
                await asyncio.sleep(45)
            with (SH / 'failed' / f'{A.name}.jsonl').open('a') as f: f.write(json.dumps(dict(id=i, t=round(time.time()), why=why[:600])) + '\n')
        finally: busy[0] -= 1
    def others(): return {int(x.split('.')[0]) for x in os.listdir(SH / 'c') if x.split('.')[0].isdigit() and x.split('.', 1)[1] != A.name}   # begun by other machines
    while not R.STOP:
        if n % 10 == 0:
            try:
                order = await asyncio.to_thread(load, A.order); me = (await asyncio.to_thread(load, SH / 'plan.json')).get(A.name, {}); c = int(me.get('conc', A.conc)); room = int(me.get('tasks') or (max(2, round(c * .85)) if c else 0))
                if c != g.max: g.cur = c if c > g.max else min(g.cur, c); g.max = c
                if n % 20 == 0: taken = await asyncio.to_thread(others)
                if n % 60 == 0: had = {int(x.split('.')[0]) for x in await asyncio.to_thread(os.listdir, SH / 't') if x.split('.')[0].isdigit()}   # finished anywhere
                todo = [order[q] for r in me.get('ranges', []) for q in range(r[0], min(r[1], len(order)), r[2] if len(r) > 2 else 1) if q < len(order)]; STAT['given'] = len(set(todo)); waiting = [i for i in dict.fromkeys(todo) if i not in begun and i not in taken and i not in had]; STAT['left'] = len(waiting)
                if me.get('stop'): R.STOP = True
            except (OSError, ValueError) as x: print(time.strftime('%T'), 'plan not read:', repr(x)[:120], flush=True)
            if n % 300 == 0: await asyncio.to_thread(copy_logs)
        if waiting and busy[0] < room and not R.STOP:   # look again right before starting: near the end of a list all machines draw from the same pieces
            try: taken = await asyncio.to_thread(others); waiting = [i for i in waiting if i not in taken]
            except OSError: pass
        while waiting and busy[0] < room and not R.STOP:
            i = waiting.pop(0)
            try: await asyncio.to_thread((SH / 'c' / f'{i}.{A.name}').touch)
            except OSError as x: print(time.strftime('%T'), 'mark not made:', repr(x)[:120], flush=True); break   # the shared folder does not answer. The piece is still on the list in half a minute
            busy[0] += 1; begun[i] = asyncio.create_task(guarded(i))
        n += 1; await asyncio.sleep(3)
    await asyncio.gather(*begun.values()); copy_logs(); kp.cancel(); print('FINISHED', STAT['done'], 'new,', STAT['had'], 'already done,', STAT['failed'], 'failed', [i for i, _ in STAT['fails']], flush=True)
if __name__ == '__main__': asyncio.run(main())
