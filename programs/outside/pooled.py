"""What do our own judges say when they know everything that anybody found? For each task of the plan, the reports of all inspections (two of ours and two by each of the two outside judges) go to one checker of ours, mixed and without names. The checker opens the files and keeps what is right, as in the normal course. Then three of our judges say what is left to do, and one places the work among 100 professionals, with that longer list in hand.
Everything here runs on our own model in the project's normal way (common.py of the shared code), so it costs nothing at OpenRouter.
usage: OUR_MODEL=<model of our own judges> pooled.py [--plan onejob_scratch] [--conc 20] [--most 99]
writes pooled/<set>/<task>/{c,t1,t2,t3,j1}.json and pooled.json in /mnt/shared/outside; the same line goes on where it stopped"""
import argparse, asyncio, collections, hashlib, json, os, pathlib, shutil, statistics as st, sys, tempfile, time
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import pieces as P, report as R
LOCAL = P.ROOT / 'pooled'; os.environ['ONET_ROOT'] = str(LOCAL / 'root'); C_ = P.OURS / 'common.py'
if not C_.exists() or (P.CODE / 'common.py').stat().st_mtime > C_.stat().st_mtime + 1: shutil.copy2(P.CODE / 'common.py', C_)
import common
J, T = P.J, P.T; OUT = R.HOME / 'pooled'; TOOLS = 'Bash,Read,Write,Edit,Glob,Grep'


def reports(u, p):
    """all reports on one piece as [(whose, report)], in an order that chance decides"""
    n = p.name; L = [('ours', m) for k in ('i1', 'i2') for m in p.ours()[k]['mistakes']] + [(j, m) for j in u['judges'] for k in ('i1', 'i2') for m in R.look(R.HOME / 'votes' / j / n / 'chain' / f'{k}.json')['mistakes']]
    return [x for _, x in sorted(enumerate(L), key=lambda e: hashlib.sha256(f'{n} {e[0]}'.encode()).hexdigest())]


def question(p, L, k):
    """our normal check of reported mistakes, with the reports of k inspections instead of two"""
    ask = J.check_prompt(p.occ, p.listing(), [m for _, m in L], p.answers); x = 'Two inspectors went through this work separately, so the same mistake can appear twice:'
    if x not in ask: raise RuntimeError('the wording of the check has changed')
    return p.words(ask).replace(x, f'{"Six" if k == 6 else k} inspections of this work were made separately, so the same mistake can appear several times:').replace('Neither of them found a mistake.', 'None of them found a mistake.')


async def agent(f, p, prompt, system, schema, gate, model, fits=lambda x: True):
    if f.exists(): return json.loads(f.read_text())
    for k in range(3):
        box = pathlib.Path(tempfile.mkdtemp(prefix='box_', dir=LOCAL))
        def build(): p.build(box); return box
        try: r = await common.run_agent(prompt, system=system, model=model, effort='high', tools=TOOLS, schema=schema, box=build, timeout=2400, tag=f'{f.stem}:{p.name}', gate=gate, meta={'stage': 'pooled'}, retries=4)
        finally: shutil.rmtree(box, ignore_errors=True)
        if r and r['ok'] and fits(r['structured']): x = dict(r['structured'], secs=round(r['secs'])); f.parent.mkdir(parents=True, exist_ok=True); f.write_text(json.dumps(x, ensure_ascii=False)); return x
    raise RuntimeError(f'{f.stem}: no usable answer ({str((r or {}).get("error"))[:200]})')


async def one(u, gate, model):
    n = f"{u['set']}/{u['task']}/{u['variants'][0]}"; t0 = time.time(); d = LOCAL / 'answers' / n
    try:
        p = await asyncio.to_thread(P.Piece(n, R.CFG['never_send']).ready); L = await asyncio.to_thread(reports, u, p); ans = p.answers; k = 2 + 2 * len(u['judges'])
        def fits(x):
            a = {y['n']: y for y in reversed(x['rulings'])}; x['rulings'] = [a[k] for k in sorted(a) if 0 < k <= len(L)]; return len(x['rulings']) == len(L)
        c = await agent(d / 'c.json', p, question(p, L, k), J.CHECK_SYSTEM, J.check_schema(ans), gate, model, fits)
        *t, j = await asyncio.gather(*(agent(d / f't{k}.json', p, p.words(T.left_prompt(p.occ, p.listing(), c['mistakes'])), T.SYSTEM, T.LEFT_SCHEMA, gate, model, T.sound) for k in (1, 2, 3)), agent(d / 'j1.json', p, p.words(J.judge_prompt(p.occ, p.listing(), c['mistakes'])), J.SYSTEM, J.JUDGE_SCHEMA, gate, model))
        print(time.strftime('%T'), n, f"{len(L)} reports, {sum(r['real'] for r in c['rulings'])} real; {sum(m['matters'] for m in c['mistakes'])} matter (ours alone {sum(m['matters'] for m in p.ours()['c']['mistakes'])}); {[x['left'] for x in t]}; place {j['better']}; {time.time() - t0:.0f} s", flush=True); return dict(n=n, L=L, c=c, t=t, j=j, o=p.ours(), h=p.times())
    except Exception as x: print(time.strftime('%T'), n, 'FAILED', repr(x)[:300], flush=True)


def numbers(Y):
    C = collections.defaultdict(lambda: [0, 0])
    for y in Y:
        for (who, r), g in zip(y['L'], y['c']['rulings']):
            for k in {(who, r['matters']), ('ours' if who == 'ours' else 'outside judges', r['matters'])}: C[k][0] += g['real']; C[k][1] += 1
    def left(t, h): m = T.minutes(t, h); return dict(none=100. * (t['left'] == 'nothing'), m30=100. * (m <= 30), saved=100 * (1 - m / h / 60))
    V = []
    for y in Y:
        h = st.median(x['hours'] for x in y['h']['hours']); A, B = ([left(x, h) for x in L] for L in (y['h']['left'], y['t'])); big, ob = (sum(m['matters'] for m in x['c']['mistakes']) for x in (y, y['o']))
        V.append(dict(mistakes=(ob, big), any=(100. * (ob > 0), 100. * (big > 0)), clean=(100. * (not y['o']['c']['mistakes']), 100. * (not y['c']['mistakes'])), better=(st.median(y['o'][k]['better'] for k in ('j1', 'j2', 'j3')), y['j']['better']), **{k: (st.mean(x[k] for x in A), st.mean(x[k] for x in B)) for k in A[0]}))
    f = lambda k: (lambda L: float(st.mean(V[i][k][1] - V[i][k][0] for i in L))); N = list(range(len(V)))
    return dict(tasks=len(Y), reports={f"{who}, {'said to matter' if m else 'said to be a slip'}": dict(reports=n, real=round(100 * r / n, 1)) for (who, m), (r, n) in sorted(C.items(), key=str)}, change={k: dict(ours=round(st.mean(v[k][0] for v in V), 2), pooled=round(st.mean(v[k][1] for v in V), 2), difference=round(f(k)(N), 2), interval=R.boot(f(k), N)) for k in V[0]})


async def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument('--plan', default='onejob_scratch'); ap.add_argument('--conc', type=int, default=20); ap.add_argument('--most', type=int, default=10 ** 6); a = ap.parse_args(); model = os.environ.get('OUR_MODEL') or sys.exit('set OUR_MODEL to the model of our own judges'); (LOCAL / 'root').mkdir(parents=True, exist_ok=True)
    U = [u for u in json.loads((R.HOME / 'plans' / f'{a.plan}.json').read_text())['units'] if u['way'] in ('chain', 'inspect')][:a.most]; print(len(U), 'tasks', flush=True); gate = common.Gate(a.conc); hold = asyncio.Semaphore(a.conc)
    async def go(u):
        async with hold: return await one(u, gate, model)
    Y = [y for y in await asyncio.gather(*(go(u) for u in U)) if y]; o = numbers(Y)
    for y in Y:
        d = OUT / y['n'].rsplit('/', 1)[0]; d.mkdir(parents=True, exist_ok=True); (d / 'c.json').write_text(json.dumps(dict(y['c'], reports=[dict(m, by=w) for w, m in y['L']]), ensure_ascii=False)); (d / 'j1.json').write_text(json.dumps(y['j'], ensure_ascii=False))
        for k, x in enumerate(y['t'], 1): (d / f't{k}.json').write_text(json.dumps(x, ensure_ascii=False))
    (R.HOME / 'pooled.json').write_text(json.dumps(o, indent=1)); print(json.dumps(o, indent=1))


if __name__ == '__main__': asyncio.run(main())
