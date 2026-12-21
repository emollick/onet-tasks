"""Why do outside judges and ours differ? Two looks at the pieces that an outside judge graded from scratch (exploratory; described in additions.md before it was run).
usage: swap.py match|check|match2|match3 [--votes DIR] [--conc 8] [--judges terra,ember,deepseek]        out: /home/study/paper/data/outside/match.json and swap/<judge>.<set>.<id>.<variant>.json
match   an agent without tools gets two lists of confirmed mistakes, ours and theirs, called A and B in random order, and says which points are about the same fault
match3  second round, where two outside judges went through the same piece: what our checker confirmed of the one against what it confirmed of the other (the same question to the same kind of agent)
check   our own checking step (judge3.py, word for word, with its tools) rules on the reports of the outside judge's two inspectors instead of ours"""
import argparse, asyncio, hashlib, json, os, pathlib, random, shutil, sys
H = pathlib.Path(__file__).resolve().parent; ROOT = pathlib.Path('/home/study/paper/swap'); ROOT.mkdir(exist_ok=True); os.environ.setdefault('ONET_ROOT', str(ROOT)); os.environ.setdefault('OUTSIDE_ROOT', str(ROOT / 'pieces_root')); sys.path.insert(0, str(H)); from runagent import run_agent, Gate
ap = argparse.ArgumentParser(); ap.add_argument('what'); ap.add_argument('--votes', default='/mnt/shared/outside/votes'); ap.add_argument('--conc', type=int, default=8); ap.add_argument('--only'); ap.add_argument('--judges'); A = ap.parse_args(); V = pathlib.Path(A.votes); OUT = pathlib.Path('/home/study/paper/data/outside'); (OUT / 'swap').mkdir(parents=True, exist_ok=True); g = Gate(A.conc); TOOLS = 'Bash,Read,Write,Edit,Glob,Grep'  # as in the run
js = lambda f: json.loads(pathlib.Path(f).read_text())
CP = H / 'outside_code'; CP.mkdir(exist_ok=True)
for n in ('pieces.py',): shutil.copy2(f'/mnt/shared/outside/code/{n}', CP / n)
sys.path.insert(0, str(CP)); import pieces as P
W = sorted((f.parents[4].name, f.parents[3].name, int(f.parents[2].name), f.parents[1].name) for f in V.glob('*/*/*/*/chain/c.json')); W = [w for w in W if (not A.only or A.only in '.'.join(map(str, w))) and (not A.judges or w[0] in A.judges.split(','))]

MATCH = '''Two people tested the same piece of work, each alone, and each wrote down the mistakes they could show. The work was done for this job: {job}.

# List A
{a}

# List B
{b}

For each of the {n} points in list B, give the number of the point in list A that is about the same fault, or 0 if there is none. Two points are about the same fault if putting one right would also put the other right, or if one is a part of the other. A point about the same file, table or topic is not enough. If several points in A fit, give the one that fits best.'''


async def match(second=False):
    f = OUT / ('match2.json' if second else 'match.json'); R = js(f) if f.exists() else {}      # second: our list against what our checker confirmed of the outside inspectors' reports (one standard, two searches)
    async def one(w):
        j, s, i, v = w; k = '.'.join(map(str, w)); p = P.Piece(f'{s}/{i}/{v}'); p.ready() if s != 'gdp' and not (p.base / 'a/ok').exists() else None
        theirs = js(OUT / 'swap' / f'{k}.json' if second else V / j / s / str(i) / v / 'chain/c.json')['mistakes'] if not second or (OUT / 'swap' / f'{k}.json').exists() else None; ours = p.ours()['c']['mistakes']; swap = int(hashlib.sha1(k.encode()).hexdigest(), 16) % 2; X, Y = (theirs, ours) if swap else (ours, theirs)
        if k in R or theirs is None: return
        if X and Y:
            q = MATCH.format(job=p.occ['title'], a='\n'.join(f'{n + 1}. {m["what"]}' for n, m in enumerate(X)), b='\n'.join(f'{n + 1}. {m["what"]}' for n, m in enumerate(Y)), n=len(Y)); S = {'type': 'object', 'properties': {'items': {'type': 'array', 'items': {'type': 'object', 'properties': {'n': {'type': 'integer'}, 'about': {'type': 'integer', 'minimum': 0, 'maximum': len(X)}}, 'required': ['n', 'about'], 'additionalProperties': False}}}, 'required': ['items'], 'additionalProperties': False}; a = None
            for _ in range(3):
                r = await run_agent(q, system='You are a careful research coder. You apply a codebook literally.', effort='high', schema=S, tag=f'match:{k}', gate=g, timeout=600); d = {x['n']: x['about'] for x in r['structured']['items']} if r and r['ok'] else {}
                if set(d) >= set(range(1, len(Y) + 1)): a = [d[n + 1] for n in range(len(Y))]; break
            if a is None: print('no answer', k); return
        else: a = [0] * len(Y)
        pairs = [(n, b - 1) if swap else (b - 1, n) for n, b in enumerate(a) if b]      # (number in our list, number in theirs)
        R[k] = dict(ours=[[m['what'], int(m['matters']), m['kind']] for m in ours], theirs=[[m['what'], int(m['matters']), m['kind']] for m in theirs], pairs=pairs, b='ours' if swap else 'theirs'); f.write_text(json.dumps(R, ensure_ascii=False))
    await asyncio.gather(*[one(w) for w in W]); print(len(R), 'pieces matched')


async def match3():
    f = OUT / 'match3.json'; R = js(f) if f.exists() else {}; T = {}
    for j, s, i, v in W:
        if s == 'everyday' and (OUT / 'swap' / f'{j}.{s}.{i}.{v}.json').exists(): T.setdefault(i, []).append(j)
    order = {int(u['task']): u['judges'] for u in js(V.parent / 'plans/onejob_scratch.json')['units']}
    async def one(i):
        J = order.get(i); k = str(i)
        if k in R or not J or not set(J) <= set(T[i]): return
        p = P.Piece(f'everyday/{i}/real'); first, second = (js(OUT / 'swap' / f'{j}.everyday.{i}.real.json')['mistakes'] for j in J); swap = int(hashlib.sha1(f'match3.{k}'.encode()).hexdigest(), 16) % 2; X, Y = (second, first) if swap else (first, second)
        if X and Y:
            q = MATCH.format(job=p.occ['title'], a='\n'.join(f'{n + 1}. {m["what"]}' for n, m in enumerate(X)), b='\n'.join(f'{n + 1}. {m["what"]}' for n, m in enumerate(Y)), n=len(Y)); S = {'type': 'object', 'properties': {'items': {'type': 'array', 'items': {'type': 'object', 'properties': {'n': {'type': 'integer'}, 'about': {'type': 'integer', 'minimum': 0, 'maximum': len(X)}}, 'required': ['n', 'about'], 'additionalProperties': False}}}, 'required': ['items'], 'additionalProperties': False}; a = None
            for _ in range(3):
                r = await run_agent(q, system='You are a careful research coder. You apply a codebook literally.', effort='high', schema=S, tag=f'match3:{k}', gate=g, timeout=600); d = {x['n']: x['about'] for x in r['structured']['items']} if r and r['ok'] else {}
                if set(d) >= set(range(1, len(Y) + 1)): a = [d[n + 1] for n in range(len(Y))]; break
            if a is None: print('no answer', k); return
        else: a = [0] * len(Y)
        R[k] = dict(judges=J, pairs=[(n, b - 1) if swap else (b - 1, n) for n, b in enumerate(a) if b]); f.write_text(json.dumps(R))      # (number in the first judge's list, number in the second's)
    await asyncio.gather(*[one(i) for i in T]); print(len(R), 'pieces with two outside lists matched')


async def check():
    async def one(w):
        j, s, i, v = w; k = '.'.join(map(str, w)); f = OUT / 'swap' / f'{k}.json'
        if f.exists(): return
        async with sem: p = P.Piece(f'{s}/{i}/{v}'); await asyncio.to_thread(p.ready)
        q = V / j / s / str(i) / v / 'chain'; L = [m for n in ('i1', 'i2') for m in js(q / f'{n}.json')['mistakes']]; ans = p.answers; b = ROOT / 'box' / k
        def build(): shutil.rmtree(b, ignore_errors=True); b.mkdir(parents=True); p.build(b); return b
        for _ in range(2):
            r = await run_agent(P.J.check_prompt(p.occ, p.listing(), L, ans), system=P.J.CHECK_SYSTEM, effort='high', tools=TOOLS, schema=P.J.check_schema(ans), box=build, timeout=2400, tag=f'swap:{k}', gate=g); shutil.rmtree(b, ignore_errors=True); x = r['structured'] if r and r['ok'] else None
            if x and len(x['rulings']) == len(L): f.write_text(json.dumps(dict(x, reports=len(L), theirs=js(q / 'c.json')), ensure_ascii=False)); print('done', k, flush=True); return
        print('no answer', k, flush=True)
    sem = asyncio.Semaphore(3); await asyncio.gather(*[one(w) for w in W]); print(len(list((OUT / 'swap').glob('*.json'))), 'checks')


print(len(W), 'pieces judged from scratch by an outside judge', flush=True); asyncio.run(dict(match=match, match2=lambda: match(True), match3=match3, check=check)[A.what]())
