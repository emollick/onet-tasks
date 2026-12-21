"""The human yardstick: real tasks with the work a professional handed in (OpenAI's GDPval), through the same grading as the run, beside AI attempts at the same tasks.
usage: gdp.py --ids 900000,900006 [--ai real=claude-opus-5-6,o41=claude-opus-4-1] [--conc 30] [--steps guide,attempt,grade,panel,standing,side]
Every step leaves a file, so a stopped run picks up where it was. Results also go to /mnt/shared/gdp/r/<id>/."""
import argparse, asyncio, hashlib, json, os, pathlib, re, shutil, sys, time, urllib.parse, urllib.request, traceback
ap = argparse.ArgumentParser(); ap.add_argument('--ids', required=True); ap.add_argument('--ai', default='real=claude-opus-5-6'); ap.add_argument('--conc', type=int, default=30); ap.add_argument('--steps', default='guide,attempt,human,grade,panel,standing,side'); ap.add_argument('--root', default='/home/study/gdp/run'); A = ap.parse_args()
W = pathlib.Path(__file__).resolve().parent; os.chdir(W); sys.path.insert(0, str(W)); os.environ['ONET_ROOT'] = A.root; sys.argv = ['run_all.py', '--order', 'order.json', '--name', 'gdp', '--shared', '/mnt/shared/run1']
import run_all as R, common, prompts as P, panel as J, standing as Z
R.A.check_share = 10 ** 9; AI = dict(x.split('=') for x in A.ai.split(',') if x); STEPS = A.steps.split(','); SH = pathlib.Path('/mnt/shared/gdp'); (SH / 'r').mkdir(parents=True, exist_ok=True); G = {r['id']: r for r in json.load(open(W / 'gdpval.json'))}
code = {o['title']: c for c, o in R.D['occ'].items()}; code['Buyers and Purchasing Agents'] = '13-1023.00'; HF = 'https://huggingface.co/datasets/openai/gdpval/resolve/main/'
GUIDE_SYSTEM = """You write private marking guides for professional assignments. You know how work in each occupation is really done. """ + P.PRIVATE
GUIDE_PROMPT = """The current directory holds brief.md (a request someone will be given) and inputs/ (the files that come with it, if any). Nobody has done the work yet. Read both with care, work out the answers that can be worked out, and write guide.json, the private guide for whoever marks the work:
{"deliverable": "what has to be handed in, in a few words", "expert_hours": <hours an experienced professional would need>, "criteria": [{"id": "c1", "points": 10, "kind": "substance", "test": "what to check", "full": "what earns full points", "partial": "what earns half"}], "fatal": ["what would make the work useless or harmful"], "complications": ["what in the request or the files is easy to miss"], "answers": ["each checkable answer with its value and how it follows from the files"]}
10 to 14 criteria whose points add up to 100, at most 15 of them for tidy presentation. Ask only for what the request calls for. Check that the file is valid JSON."""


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
    g = G[i]; b = R.TASKS / str(i); a = b / 'a/assignment'; (a / 'inputs').mkdir(parents=True, exist_ok=True); (b / 'a/key').mkdir(exist_ok=True); (a / 'brief.md').write_text(g['prompt']); R.T[i] = dict(id=i, occ=code[g['occ']], text=g['prompt'][:200])
    for p in g['ref']: fetch(p, a / 'inputs' / p.rsplit('/', 1)[-1])
    for p in g['dl']: fetch(p, b / 'human/sub' / p.rsplit('/', 1)[-1])
    (b / 'human/ok').write_text('')


def save(i, rel):
    q = SH / 'r' / str(i) / rel; q.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(R.TASKS / str(i) / rel, q)


async def guide(i, g):
    d = R.TASKS / str(i) / 'a'; f = d / 'key/guide.json'
    if f.exists(): return True
    q = SH / 'r' / str(i) / 'a/key/guide.json'
    if q.exists(): shutil.copyfile(q, f); return True  # written on another machine
    for k in range(3):
        w = d / 'w'; shutil.rmtree(w, ignore_errors=True); shutil.copytree(d / 'assignment', w)
        r = await common.run_agent(GUIDE_PROMPT, system=GUIDE_SYSTEM, effort='high', tools=R.TOOLS, box=w, timeout=2400, tag=f'guide:{i}', gate=g.at(1), meta={'stage': 'guide', 'task': i})
        try:
            j = json.loads((w / 'guide.json').read_text()); assert all(x in j for x in ('deliverable', 'expert_hours', 'criteria', 'fatal', 'complications', 'answers')); assert all('id' in c and 'points' in c for c in j['criteria'])
            f.write_text(json.dumps(j, ensure_ascii=False)); shutil.rmtree(w, ignore_errors=True); save(i, 'a/key/guide.json'); return True
        except Exception as x: print('guide', i, repr(x)[:200], flush=True)
    return False


async def attempt(i, v, model, g):
    b = R.TASKS / str(i); d = b / v
    if (d / 'ok').exists(): return True
    occ = R.D['occ'][R.T[i]['occ']]; brief = (b / 'a/assignment/brief.md').read_text()
    for k in range(3):
        shutil.rmtree(d, ignore_errors=True); w = d / 'w'; w.mkdir(parents=True); shutil.copytree(b / 'a/assignment/inputs', w / 'inputs'); (w / 'brief.md').write_text(brief); (w / 'output').mkdir()
        r = await common.run_agent(P.worker_prompt(brief), system=P.worker_system(occ), model=model, effort='high' if not re.search(r'opus-4-1', model) else None, tools=R.TOOLS, box=w, timeout=4200, tag=f'{v}:{i}', gate=g.at(2), meta={'stage': 'attempt', 'variant': v, 'task': i})
        files = [f for f in (w / 'output').rglob('*') if f.is_file()]
        if r and r['ok'] and files:
            shutil.copytree(w / 'output', d / 'sub', ignore=shutil.ignore_patterns('__pycache__', '.~lock*', 'node_modules')); (d / 'sub/note.md').write_text(r['result'] or '(no covering note)'); (d / 'run.json').write_text(json.dumps(r['rec'])); shutil.rmtree(w, ignore_errors=True); (d / 'ok').write_text(''); save(i, f'{v}/run.json'); return True
        print('attempt', i, v, str((r or {}).get('error'))[:200], len(files), 'files', flush=True)
    return False


def graded(i, v):
    d = R.TASKS / str(i) / v; ref, i1, i2 = (json.loads((d / f'{n}.json').read_text()) for n in ('ref', 'i1', 'i2')); K = {r['n']: r for r in ref['rulings']}
    g = dict(faults=ref['faults'], alleged=[dict(y, by='i1' if k < len(i1['faults']) else 'i2', ruling=K.get(k + 1, {}).get('ruling', ''), why=K.get(k + 1, {}).get('why', '')) for k, y in enumerate(i1['faults'] + i2['faults'])]); (d / 'g.json').write_text(json.dumps(g, ensure_ascii=False)); save(i, f'{v}/g.json'); save(i, f'{v}/ref.json'); return g


async def panel(i, v, g):
    d = R.TASKS / str(i) / v; f = d / 'p.json'; q = graded(i, v); p = json.loads(f.read_text()) if f.exists() else dict(votes={})
    if not q['faults']: p['votes'] = {m: dict(faults=[], total=0, verdict='') for m in J.JUDGES}
    gd = json.loads((R.TASKS / str(i) / 'a/key/guide.json').read_text()); rec = dict(brief=(R.TASKS / str(i) / 'a/assignment/brief.md').read_text(), deliv=gd['deliverable'], files=[dict(n=x.name) for x in sorted((d / 'sub').rglob('*')) if x.is_file()]); occ = R.D['occ'][R.T[i]['occ']]
    async def one(m):
        for k in range(3):
            r = await common.run_agent(J.prompt(occ, rec, q), system=J.SYSTEM, model=m, effort='high', schema=J.SCHEMA, timeout=1500, tag=f'panel:{m}:{v}:{i}', gate=g.at(0), meta={'stage': 'panel', 'variant': v, 'task': i}); s = r and r['ok'] and r['structured']
            if s and [x['n'] for x in s['faults']] == list(range(1, len(q['faults']) + 1)): p['votes'][m] = s; return
    await asyncio.gather(*(one(m) for m in J.JUDGES if m not in p['votes'])); f.write_text(json.dumps(p, ensure_ascii=False)); save(i, f'{v}/p.json'); return len(p['votes']) == 3


def listing(d):
    vs = sorted(p.name for p in (d / 'views').iterdir() if p.name != 'index.json'); ss = sorted(str(p.relative_to(d / 'sub')) for p in (d / 'sub').rglob('*') if p.is_file()); return ss, vs


async def standing(i, v, g, mode):
    """mode s: the judge sees only the work; mode l: also what the checkers confirmed"""
    b = R.TASKS / str(i); d = b / v; occ = R.D['occ'][R.T[i]['occ']]; faults = [x['what'] for x in json.loads((d / 'g.json').read_text())['faults']] if mode == 'l' else None
    async def one(m):
        f = d / f'st_{mode}_{m}.json'
        if f.exists(): return True
        box, li = R.box_for(i, v, f'st_{mode}_{m}'); (box / 'submission/note.md').unlink(missing_ok=True); (box / 'views/note.md').unlink(missing_ok=True); li = re.sub(r'(, )?note\.md(?=,|\n|$)', '', li)
        r = await common.run_agent(Z.standing_prompt(occ, li, faults), system=Z.SYSTEM, model=m, effort='high', tools=R.TOOLS, schema=Z.SCHEMA, box=box, timeout=1800, tag=f'st_{mode}:{m}:{v}:{i}', gate=g.at(0), meta={'stage': f'standing_{mode}', 'variant': v, 'judge': m, 'task': i}, retries=3); shutil.rmtree(box, ignore_errors=True)
        if r and r['ok']: f.write_text(json.dumps(r['structured'], ensure_ascii=False)); save(i, f'{v}/{f.name}'); return True
    return all(await asyncio.gather(*(one(m) for m in Z.MODELS)))


async def side(i, u, v, g):
    b = R.TASKS / str(i); occ = R.D['occ'][R.T[i]['occ']]; flip = int(hashlib.sha1(f'{i}{u}{v}'.encode()).hexdigest(), 16) % 2
    async def one(k, m):
        f = b / f'side_{u}_{v}_{m}.json'
        if f.exists(): return True
        a, c = (v, u) if (k + flip) % 2 else (u, v); box = b / f'box_side_{u}_{v}_{m}'; shutil.rmtree(box, ignore_errors=True); box.mkdir(); shutil.copy(b / 'a/assignment/brief.md', box / 'brief.md'); shutil.copytree(b / 'a/assignment/inputs', box / 'inputs'); L = []
        for n, x in (('A', a), ('B', c)):
            shutil.copytree(b / x / 'sub', box / n / 'submission'); shutil.copytree(b / x / 'views', box / n / 'views'); (box / n / 'submission/note.md').unlink(missing_ok=True); (box / n / 'views/note.md').unlink(missing_ok=True)
            ss, vs = listing(b / x); L.append(f'{n}/submission/: ' + ', '.join(y for y in ss[:60] if y != 'note.md') + f'\n{n}/views/: ' + ', '.join(y for y in vs[:120] if y != 'note.md'))
        r = await common.run_agent(Z.side_prompt(occ, *L), system=Z.SYSTEM, model=m, effort='high', tools=R.TOOLS, schema=Z.SIDE_SCHEMA, box=box, timeout=2400, tag=f'side:{m}:{u}:{v}:{i}', gate=g.at(0), meta={'stage': 'side', 'variant': f'{u}-{v}', 'judge': m, 'task': i}, retries=3); shutil.rmtree(box, ignore_errors=True)
        if r and r['ok']: f.write_text(json.dumps(dict(r['structured'], A=a, B=c), ensure_ascii=False)); save(i, f.name); return True
    return all(await asyncio.gather(*(one(k, m) for k, m in enumerate(Z.MODELS))))


async def work(i, v, g):
    """everything for one piece of work on its own"""
    if not await R.views(i, v): print('no views', i, v, flush=True); return False
    async def marks():
        if 'grade' in STEPS and not await R.grade(i, v, g): return print('not graded', i, v, flush=True)
        if (R.TASKS / str(i) / v / 'ref.json').exists():
            if 'panel' in STEPS: await panel(i, v, g)
            if 'standing' in STEPS: await standing(i, v, g, 'l')
    await asyncio.gather(marks(), standing(i, v, g, 's') if 'standing' in STEPS else asyncio.sleep(0)); return True


async def one(i, g):
    try:
        await asyncio.to_thread(setup, i)
        if 'guide' in STEPS and not await guide(i, g): return print('no guide', i, flush=True)
        async def ai(v, m):
            if not await attempt(i, v, m, g): return print('no attempt', i, v, flush=True)
            save_tar = SH / 'r' / str(i) / v; save_tar.mkdir(parents=True, exist_ok=True); await R.sh('tar', '-I', 'zstd -6', '-cf', save_tar / 'sub.tar.zst', '-C', R.TASKS / str(i) / v, 'sub')
            if not await R.views(i, v) or not await R.views(i, 'human'): return
            await asyncio.gather(work(i, v, g) if 'grade' in STEPS or 'standing' in STEPS else asyncio.sleep(0), side(i, 'human', v, g) if 'side' in STEPS else asyncio.sleep(0))
        await asyncio.gather(work(i, 'human', g) if 'human' in STEPS else asyncio.sleep(0), *(ai(v, m) for v, m in AI.items())); print(time.strftime('%T'), i, G[i]['occ'][:40], 'done', flush=True)
    except Exception: print(i, traceback.format_exc()[-900:], flush=True)


async def main():
    g = R.Gate(A.conc); ids = [int(x) for x in A.ids.split(',')]
    async def tick():
        while True: g.wake(); await asyncio.sleep(3)
    t = asyncio.create_task(tick()); await asyncio.gather(*(one(i, g) for i in ids)); t.cancel(); print(time.strftime('%T'), 'ALL DONE', flush=True)
asyncio.run(main())
