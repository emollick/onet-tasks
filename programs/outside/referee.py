"""Whose mistakes are real? Every side's checker stands by its own inspectors. So a referee decides: a strong model from a company that made neither the work nor any of the inspections, drawn at random for each task. It gets the reports of all inspections (two of ours and two by each of the two outside judges) in the same mixed order and the same words as our own checker did in pooled.py, without names, opens the files and rules on each report. Then three of our own judges say what is left to do, and one places the work, with the referee's list of mistakes in hand.
  referee.py plan                                              writes referee/plan.json: which task goes to which referee. Spends nothing
  referee.py check --cap <dollars> [--conc 12] [--most 99]     the referee's rulings, paid through OpenRouter. Stops at the cap; the same line goes on where it stopped
  OUR_MODEL=<model of our own judges> referee.py left          what is left, by our own judges, at no cost
  OUR_MODEL=<model of our own judges> referee.py fix           how long it takes to put the mistakes right (the third question about time, judge5.py), where our judges leave nothing to do although the referee confirmed a mistake that matters
  referee.py count                                             the numbers: referee.json
All answers are in /mnt/shared/outside/referee. On everyday tasks the reports come from the files of pooled.py; where those are not there, from the inspections themselves.
For another sample: --name <name of its own> --plan <plan whose judges inspected the work>; its folder is then <home>/<name>, where <home> is OUTSIDE_HOME. --hold is the money held back for each check at work."""
import argparse, asyncio, collections, concurrent.futures as cf, hashlib, json, os, pathlib, shutil, statistics as st, sys, threading, time
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import agent as A, outside as O, pieces as P, pooled as Q, report as R, steps as S
NAME, SOURCE, HOME, NEUTRAL, MOST = 'referee', 'onejob_scratch', R.HOME / 'referee', ('hydrogen', 'kimi'), .6      # MOST: dollars held back for each check at work
J, T = P.J, P.T; name = lambda u: f"{u['set']}/{u['task']}/{u['variants'][0]}"; NEVER = R.CFG['never_send']


def plan():
    f = HOME / 'plan.json'
    if f.exists(): return json.loads(f.read_text())['units']
    U = [dict(set=u['set'], task=u['task'], variants=u['variants'], inspected_by=u['judges'], referee=NEUTRAL[int(hashlib.sha1(f"referee-1:{u['task']}".encode()).hexdigest(), 16) % len(NEUTRAL)]) for u in json.loads((R.HOME / f'plans/{SOURCE}.json').read_text())['units'] if u['way'] in ('chain', 'inspect')]
    x = dict(name=NAME, made=time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime()), referees=NEUTRAL, what='On the tasks that two outside judges inspected from scratch: a strong model from a third company rules on the reports of all six inspections, mixed and without names. The order of the tasks is the random order of the plan "' + SOURCE + '", so what is done when the money runs out is a fair sample.',
             compare=['the share of reports the referee confirms, for our inspectors and for the outside judges, over the reports said to matter and over all', 'how often the referee agrees with our checker and with the outside judge\'s own checker about the same reports', 'mistakes that matter per task on the referee\'s list, on our normal list and on the longer list of our own checker', 'no human effort needed, at most 30 minutes left, time saved and the place among 100, by our own judges with the referee\'s list in hand'], units=U)
    f.parent.mkdir(parents=True, exist_ok=True); f.write_text(json.dumps(x, indent=1)); return U


def reports(u, p=None):
    """everybody's reports on one piece, [(whose, report)], in the mixed order in which the referee reads them. Written down when they are first needed, so that a later grading cannot change them. None if an inspection is missing"""
    f = HOME / 'reports' / u['set'] / f"{u['task']}.json"; x = R.look(f) or R.look(Q.OUT / u['set'] / str(u['task']) / 'c.json')
    if not x:
        if not p or 'i2' not in p.ours() or not all(O.there(j, p.name, 'inspect') for j in u['inspected_by']): return None
        L = Q.reports(dict(judges=u['inspected_by']), p); x = dict(reports=[dict(m, by=w) for w, m in L]); S.save(f, x)
    return [(r['by'], {k: v for k, v in r.items() if k != 'by'}) for r in x['reports']]
def ruling(u): return R.look(HOME / 'answers' / u['referee'] / name(u) / 'referee/c.json')


def check(a):
    U = plan()[:a.most]; H = O.history(); before = sum(x['cost'] for x in H if x.get('plan') == NAME and x['here']); tag = f"{NAME}_{time.strftime('%Y%m%dT%H%M%S', time.gmtime())}"; led = O.LOCAL / 'spent' / f'{tag}.jsonl'; O.SAID.append(R.HOME / 'runs' / f'{tag}.log')
    money = A.Money(a.cap, led, spent=before); money.extra = dict(plan=NAME); (R.HOME / 'runs').mkdir(parents=True, exist_ok=True); (R.HOME / 'spent').mkdir(parents=True, exist_ok=True); router = A.Router(money, NEVER); k0 = router.key(); O.say(O.key_line(k0)); JJ = {j['name']: j for j in O.priced(router, O.judges(NEUTRAL))}; ask = S.Asker(router, HOME / 'answers', HOME / 'logs', None, O.say); halt, gate, work, n_ = [], threading.Condition(), set(), collections.Counter()
    def copy():
        if led.exists(): shutil.copyfile(led, R.HOME / 'spent' / led.name)
    def one(u):
        n = name(u); ans = None
        if ruling(u): n_['done before'] += 1; return
        try: p = P.Piece(n, NEVER).ready(); L = reports(u, p)
        except Exception as x: n_['could not be opened'] += 1; O.say(n, 'could not be opened:', repr(x)[:300]); return
        if L is None: n_['waits for an inspection'] += 1; return
        if not L: n_['nothing was reported'] += 1; return
        with gate:
            while True:
                if halt: n_['not reached'] += 1; return
                if money.spent + a.hold * (len(work) + 1) <= a.cap: work.add(n); break
                if not work: halt.append(f'the cap of ${a.cap:.2f} is near (${money.spent:.2f} spent)'); n_['not reached'] += 1; return
                gate.wait(3)
        try:
            ans = p.answers
            if p.private: O.say(n, 'is left out: it holds something private'); n_['left out'] += 1; return
            def fits(x):
                if len(x['rulings']) != len(L): return f"rulings: there were {len(L)} reports, so there must be {len(L)} rulings, one for each in the order given"
                if ans and len(x['answers']) != len(ans): return f"answers: there were {len(ans)} answers worked out beforehand, so there must be {len(ans)} entries"
            x = ask.step(JJ[u['referee']], f'{n}/referee', 'c', p.build, J.CHECK_SYSTEM, Q.question(p, L, 2 + 2 * len(u['inspected_by'])), J.check_schema(ans), fits); n_['done'] += 1
            O.say(f"{u['referee']} {n}: {len(L)} reports, {sum(r['real'] for r in x['rulings'])} real; {sum(m['matters'] for m in x['mistakes'])} matter; ${x['made']['cost']:.3f}, {x['secs']} s. Spent ${money.spent:.2f}")
        except A.Stop as x: halt.append(str(x)); n_['not reached'] += 1
        except A.Failed as x: n_['failed'] += 1; O.say(n, 'failed:', x)
        finally:
            with gate: work.discard(n); gate.notify_all()
            if sum(n_.values()) % 10 == 0: copy()
    with cf.ThreadPoolExecutor(a.conc) as ex: list(ex.map(one, U))
    copy(); k1 = router.key(); O.say(dict(n_), f'the referee has cost ${money.spent:.2f};', f"OpenRouter's own count for this run is ${(k1['used'] or 0) - (k0['used'] or 0):.2f}", *halt[:1])


async def left(a):
    import common
    model = os.environ.get('OUR_MODEL') or sys.exit('set OUR_MODEL to the model of our own judges'); (Q.LOCAL / 'root').mkdir(parents=True, exist_ok=True); gate = common.Gate(a.conc); hold = asyncio.Semaphore(a.conc); U = [u for u in plan() if ruling(u)]; print(len(U), 'tasks', flush=True)
    async def one(u):
        async with hold:
            n = name(u); d = Q.LOCAL / NAME / n; c = ruling(u)
            try:
                p = await asyncio.to_thread(P.Piece(n, NEVER).ready); t0 = time.time()
                *t, j = await asyncio.gather(*(Q.agent(d / f't{k}.json', p, p.words(T.left_prompt(p.occ, p.listing(), c['mistakes'])), T.SYSTEM, T.LEFT_SCHEMA, gate, model, T.sound) for k in (1, 2, 3)), Q.agent(d / 'j1.json', p, p.words(J.judge_prompt(p.occ, p.listing(), c['mistakes'])), J.SYSTEM, J.JUDGE_SCHEMA, gate, model))
                o = HOME / 'left' / u['set'] / str(u['task']); o.mkdir(parents=True, exist_ok=True)
                for k, x in (*((f't{k}', x) for k, x in enumerate(t, 1)), ('j1', j)): (o / f'{k}.json').write_text(json.dumps(x, ensure_ascii=False))
                print(time.strftime('%T'), n, [x['left'] for x in t], j['better'], f'{time.time() - t0:.0f} s', flush=True)
            except Exception as x: print(time.strftime('%T'), n, 'FAILED', repr(x)[:300], flush=True)
    await asyncio.gather(*(one(u) for u in U))


async def fix(a):
    import common, judge5 as J5
    model = os.environ.get('OUR_MODEL') or sys.exit('set OUR_MODEL to the model of our own judges'); (Q.LOCAL / 'root').mkdir(parents=True, exist_ok=True); gate = common.Gate(a.conc); hold = asyncio.Semaphore(a.conc); W = []
    for u in plan():
        c = ruling(u); t = [R.look(HOME / 'left' / u['set'] / str(u['task']) / f't{k}.json') for k in (1, 2, 3)]
        if c and all(t) and sum(x['left'] == 'nothing' for x in t) >= 2 and any(m['matters'] for m in c['mistakes']): W.append((u, [m['what'] for m in c['mistakes'] if m['matters']]))
    print(len(W), 'tasks where nothing was left although a mistake that matters is on the list', flush=True)
    async def one(u, B):
        async with hold:
            n = name(u); d = Q.LOCAL / NAME / n; o = HOME / 'left' / u['set'] / str(u['task'])
            try:
                p = await asyncio.to_thread(P.Piece(n, NEVER).ready); V = await asyncio.gather(*(Q.agent(d / f'f{k}.json', p, J5.prompt(p.occ, p.listing(), B, p.message), J5.SYSTEM, J5.SCHEMA, gate, model, lambda x: J5.sound(x, len(B))) for k in (1, 2, 3)))
                for k, x in enumerate(V, 1): (o / f'f{k}.json').write_text(json.dumps(x, ensure_ascii=False))
                print(time.strftime('%T'), n, [J5.minutes(x) for x in V], flush=True)
            except Exception as x: print(time.strftime('%T'), n, 'FAILED', repr(x)[:300], flush=True)
    await asyncio.gather(*(one(*w) for w in W))


async def fix_ours(a):
    """the same question about our own list, for the pieces on which an outside judge left nothing although our checker had confirmed a mistake that matters, and which the map's own run (fix5.py) did not ask about. ranges.py writes the list need_minutes.json; the answers have the form of fix5.py"""
    import common, judge5 as J5
    model = os.environ.get('OUR_MODEL') or sys.exit('set OUR_MODEL to the model of our own judges'); (Q.LOCAL / 'root').mkdir(parents=True, exist_ok=True); gate = common.Gate(a.conc); hold = asyncio.Semaphore(a.conc); first = json.loads((O.MAIN / 'demanding/everyday_first_gradings.json').read_text())
    async def one(level, i):
        async with hold:
            s, kind = dict(demanding=('demanding_msg', 'h'), everyday=('everyday', 'e'), with_message=('everyday_msg', 'e'))[level]; n = f'{s}/{i}/real'
            try:
                p = await asyncio.to_thread(P.Piece(n, NEVER).ready); c = (first[str(i)]['ours'] if level == 'everyday' else p.ours())['c']; B = [m['what'] for m in c['mistakes'] if m['matters']]; k_ = J5.key(B); o = R.HOME / 'fix' / kind / f'{i}.{k_}.json'
                if o.exists(): return
                V = await asyncio.gather(*(Q.agent(Q.LOCAL / 'fix' / n / f'{k_}_{k}.json', p, J5.prompt(p.occ, p.listing(), B, p.message), J5.SYSTEM, J5.SCHEMA, gate, model, lambda x: J5.sound(x, len(B))) for k in (1, 2, 3)))
                S.save(o, dict(votes=V, mistakes=B, set=o.parent.name, msg=int(p.message))); print(time.strftime('%T'), n, [J5.minutes(x) for x in V], flush=True)
            except Exception as x: print(time.strftime('%T'), n, 'FAILED', repr(x)[:300], flush=True)
    await asyncio.gather(*(one(*x) for x in json.loads((R.HOME / 'need_minutes.json').read_text())))


def own_checker(u):
    """what each outside judge's own checker had said about the reports of its two inspections"""
    out = {}
    for j in u['inspected_by']:
        d = R.HOME / 'votes' / j / name(u) / 'chain'; L = [m for k in ('i1', 'i2') for m in R.look(d / f'{k}.json')['mistakes']]; a = {g['n']: g['real'] for g in R.look(d / 'c.json')['rulings']}
        for k, m in enumerate(L, 1): out[j, m['what'], m['where']] = a.get(k)
    return out


def count(a):
    U = plan(); last = max(k for k, u in enumerate(U) if ruling(u)); U = U[:last + 1]      # the tasks up to the last one that was reached, in their random order: a fair sample
    def one(u):
        L = reports(u); c = ruling(u); q = R.look(Q.OUT / u['set'] / str(u['task']) / 'c.json'); p = P.Piece(name(u)); o = HOME / 'left' / u['set'] / str(u['task']); t = [R.look(o / f't{k}.json') for k in (1, 2, 3)]; own = own_checker(u); w = p.ours(); h = p.times()
        if L and not (c and all(t)): return None
        rows = [dict(by='ours' if b == 'ours' else 'outside', judge=b, matters=m['matters'], referee=g['real'], ours=e['real'], own=(e['real'] if b == 'ours' else own.get((b, m['what'], m['where'])))) for (b, m), g, e in zip(L, c['rulings'] if c else [], q['rulings'])]
        hours = st.median(x['hours'] for x in h['hours']); f = lambda V: (lambda M: dict(none=100 * st.mean(x['left'] == 'nothing' for x in V), m30=100 * st.mean(m <= 30 for m in M), saved=100 * st.mean(1 - m / hours / 60 for m in M)))([T.minutes(x, hours) for x in V]); big = lambda x: sum(m['matters'] for m in x['mistakes'])
        A_ = dict(f(h['left']), mistakes=big(w['c']), better=st.median(w[k]['better'] for k in ('j1', 'j2', 'j3'))); z = Q.OUT / u['set'] / str(u['task']); B = dict(f([R.look(z / f't{k}.json') for k in (1, 2, 3)]), mistakes=big(q), better=R.look(z / 'j1.json')['better'])
        C = dict(f(t), mistakes=big(c), better=R.look(o / 'j1.json')['better']) if L else dict(A_)      # where nobody had reported anything there was nothing to rule on: our judges' normal answer stands
        return dict(task=u['task'], referee=u['referee'] if L else None, rows=rows, normal=A_, longer=B, neutral=C, slips=len(c['mistakes']) - big(c) if c else 0)
    Y = [y for y in R.many(one, U) if y]; N = list(range(len(Y))); share = lambda L, sel, k: (lambda V: 100 * sum(V) / len(V) if V else None)([bool(r[k]) for i in L for r in Y[i]['rows'] if sel(r)])
    o = dict(tasks=len(Y), planned=len(plan()), reached=len(U), with_reports=sum(bool(y['rows']) for y in Y), referees=dict(collections.Counter(y['referee'] for y in Y if y['referee'])), reports={}, agreement={}, with_list={})
    SEL = {'ours, said to matter': lambda r: r['by'] == 'ours' and r['matters'], 'outside judges, said to matter': lambda r: r['by'] != 'ours' and r['matters'], 'ours, said to be a slip': lambda r: r['by'] == 'ours' and not r['matters'], 'outside judges, said to be a slip': lambda r: r['by'] != 'ours' and not r['matters']}
    for j in sorted({r['judge'] for y in Y for r in y['rows']} - {'ours'}): SEL[f'{j}, said to matter'] = lambda r, j=j: r['judge'] == j and r['matters']
    for n, sel in SEL.items(): o['reports'][n] = dict(reports=sum(sel(r) for y in Y for r in y['rows']), **{k: round(share(N, sel, k), 1) for k in ('own', 'ours', 'referee')}, interval=R.boot(lambda L: share(L, sel, 'referee'), N))
    for j in NEUTRAL:
        for n in ('ours, said to matter', 'outside judges, said to matter'): W = [i for i in N if Y[i]['referee'] == j]; o['reports'][f'{n}; referee {j}'] = dict(reports=sum(SEL[n](r) for i in W for r in Y[i]['rows']), referee=round(share(W, SEL[n], 'referee') or 0, 1), ours=round(share(W, SEL[n], 'ours') or 0, 1))
    for n, sel in SEL.items():
        V = [r for y in Y for r in y['rows'] if sel(r)]; o['agreement'][n] = dict(with_our_checker=round(100 * st.mean(r['referee'] == r['ours'] for r in V), 1), with_its_own_checker=round(100 * st.mean(r['referee'] == bool(r['own']) for r in V), 1), disputed=sum(bool(r['own']) and not r['ours'] for r in V), disputed_confirmed=round(100 * st.mean(r['referee'] for r in V if r['own'] and not r['ours']), 1) if any(r['own'] and not r['ours'] for r in V) else None)
    for k in ('mistakes', 'none', 'm30', 'saved', 'better'):
        d = lambda e: (lambda L: float(st.mean(Y[i][e][k] - Y[i]['normal'][k] for i in L))); o['with_list'][k] = {e: round(float(st.mean(y[e][k] for y in Y)), 2) for e in ('normal', 'longer', 'neutral')} | dict(difference=round(d('neutral')(N), 2), interval=R.boot(d('neutral'), N))
    (R.HOME / f'{NAME}.json').write_text(json.dumps(o, indent=1)); print(json.dumps(o, indent=1))


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument('what', choices=('plan', 'check', 'left', 'fix', 'fix_ours', 'count')); ap.add_argument('--cap', type=float); ap.add_argument('--conc', type=int, default=12); ap.add_argument('--most', type=int, default=10 ** 6); ap.add_argument('--name', default=NAME); ap.add_argument('--plan', default=SOURCE); ap.add_argument('--hold', type=float, default=MOST); a = ap.parse_args(); NAME, SOURCE, HOME = a.name, a.plan, R.HOME / a.name
    if a.what == 'plan': U = plan(); print(len(U), 'tasks;', dict(collections.Counter(u['referee'] for u in U)))
    elif a.what == 'check': check(a) if a.cap else sys.exit('Say how much this may spend, for example --cap 20')
    elif a.what == 'left': asyncio.run(left(a))
    elif a.what == 'fix': asyncio.run(fix(a))
    elif a.what == 'fix_ours': asyncio.run(fix_ours(a))
    else: count(a)
