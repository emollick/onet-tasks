"""Outside judges for the project's grades, through OpenRouter.

  python3 outside.py check                        is the key there, what may it spend, does every judge work
  python3 outside.py models                       models that could judge, with today's prices
  python3 outside.py plan --size small            what a run would ask and what it should cost; spends nothing
  python3 outside.py run  --size small --cap 25   the run; it stops at the cap; give the same line again to go on where it stopped
  python3 outside.py report                       all votes in one table, and a page of results

Options: --judges sol,hydrogen,kimi (names from config.json)   --name <name of the plan>   --ask gdp:human,real:chain:30 (instead of --size; can be given more than once: set:variants:way:number of tasks. Each task goes to one judge, in turn; add :each to put every task to every judge, :mixed to do so with the first three, or :skip24 to leave out the first 24 tasks of the order; a last part such as :turns:sol+hydrogen leaves this question to some of the judges; :draw:sol+hydrogen+kimi+neon:terra+ember draws one judge at random from each group for every task)
         --tasks <file with task numbers>   only these tasks      --more   add the tasks that were finished since the plan was written down      --first 60   only the first 60 tasks of the plan
Ways to ask: chain (the judge's model does every step itself), inspect (only its two inspections, for a neutral judge to rule on), time (only how long the request takes a person and what is left to do, with our list of mistakes), place (only the place among 100 professionals, with our list), side (AI work next to a professional's, not told which is which; in a set of your own, next to the work that the set names under "against", for example a revision next to the first version).
OUTSIDE_HOME=<folder> keeps the plans, votes, costs and results of a piece of work of its own apart from the others."""
import argparse, concurrent.futures as cf, hashlib, json, os, pathlib, random, re, shutil, socket, sys, threading, time, traceback
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import agent as A, prices as R
CFG = json.loads((HERE / 'config.json').read_text()); SETS = CFG.get('sets', {})
MAIN = pathlib.Path('/mnt/shared/outside'); HOME = pathlib.Path(os.environ.get('OUTSIDE_HOME', MAIN)); LOCAL = pathlib.Path(os.environ.get('OUTSIDE_ROOT', '/home/study/outside_work'))
NOKEY = """There is no OpenRouter key here yet. It belongs in the environment of this project, where no agent and no file can see it:
Project settings > Environment > Cloud environment > the gear > Network secrets > Add secret. Type Bearer, allowed website openrouter.ai, header Authorization with the prefix Bearer, and the key as the value.
README.md has the steps. If the key was added while this thread was running and this message still comes, start a new thread."""
SAID = []      # where a run also writes what it says
def say(*a):
    l = ' '.join([time.strftime('%H:%M:%S'), *map(str, a)]) + '\n'; sys.stdout.write(l); sys.stdout.flush()
    for f in SAID:
        try:
            with f.open('a') as o: o.write(l)
        except OSError: pass


def judges(names):
    L = []
    for n in names:
        if n not in CFG['judges']: sys.exit(f'There is no judge called {n} in config.json. There are: {", ".join(CFG["judges"])}')
        L.append(dict(dict(effort=CFG['effort'], provider=CFG['provider']), **CFG['judges'][n], name=n))
    return L


def priced(router, J):
    for j in J:
        p = R.look(router, j['id'], j.get('tier')); j.update(look=p, plan=p['price'], price=p['hold'])
        if not p['image'] or not p['tools']: sys.exit(f"{j['id']} cannot look at pictures or use tools, so it cannot judge this work.")
        j['provider'] = dict(j['provider'], max_price=dict(prompt=str(round(p['hold'][0] * 1.3e6, 4)), completion=str(round(p['hold'][1] * 1.3e6, 4))))
    return J


def key_line(k):
    if k['code'] == 401: return None
    if not k['ok']: return f"OpenRouter answered {k['code']} when asked about the key."
    have = '' if k.get('credits') is None else f" The account itself has ${max(0, k['credits']):.2f} of credits left" + (', so add credits at openrouter.ai/settings/credits before a run.' if k['credits'] < 1 else '.')
    return (f"The key works. It may still spend ${k['left']:.2f} of ${k['limit']:.2f}" + (f" (the limit starts again {k['reset']})" if k['reset'] else ' (and then it stops for good)') + '.' if k['limit'] is not None else 'The key works, but it has no credit limit of its own.') + have


def try_judge(router, j):
    """A question that can only be answered by using both tools: a number in a picture and a number in a file"""
    from box import Box
    a, b = random.randint(1000, 9999), random.randint(1000, 9999)
    def build(w):
        from PIL import Image, ImageDraw, ImageFont
        im = Image.new('RGB', (600, 240), 'white'); ImageDraw.Draw(im).text((90, 50), str(a), fill='black', font=ImageFont.load_default(120)); im.save(w / 'picture.png'); (w / 'number.txt').write_text(f'{b}\n')
    S = {'type': 'object', 'properties': {'picture': {'type': 'integer', 'description': 'the number shown in picture.png'}, 'file': {'type': 'integer', 'description': 'the number in number.txt'}}, 'required': ['picture', 'file'], 'additionalProperties': False}
    with Box(build) as bx: r, f = A.run(router, dict(j, max_turns=8, max_tokens=4000, effort='low'), 'You check numbers.', 'There are two files in /work: picture.png shows a number, and number.txt holds another. Hand in both numbers.', S, bx, f"{j['name']}:try")
    return r == dict(picture=a, file=b), r, f


def check(a):
    r = A.Router(A.Money(a.cap or 1.0, LOCAL / 'ledger_check.jsonl'), CFG['never_send']); k = r.key(); t = key_line(k)
    if not t: print(NOKEY); return 1
    print(t)
    if not k['ok']: return 1
    if k['management']: print('This is a management key. Please use an ordinary key.'); return 1
    if k['limit'] is None: print('Please give it one at openrouter.ai (Keys, then the key, then Credit limit), so that nothing can spend more than you decided.')
    bad = 0
    for j in priced(r, judges(a.judges)):
        try: ok, x, f = try_judge(r, j); print(f"  {j['name']:10} {j['look']['name']:34} {'works' if ok else 'answered wrongly: ' + json.dumps(x)}  (${f['cost']:.4f}, {f['turns']} turns, served by {', '.join(f['by'])})"); bad += not ok
        except A.Stop as x: print(' ', j['name'], x); return 1
        except A.Failed as x: print(f"  {j['name']:10} does not work: {x}"); bad += 1
    print(f'This check cost ${r.money.spent:.3f}.'); return bad


def models(a):
    r = A.Router(A.Money(0, LOCAL / 'ledger_check.jsonl')); print(f"{'name':10} {'model':36} {'company':12} {'dollars per million tokens: in':>30} {'again':>7} {'out':>7}  companies that serve it")
    for n in CFG['judges']:
        j = judges([n])[0]
        try: p = R.look(r, j['id'], j.get('tier')); print(f"{n:10} {j['id']:36} {j['company']:12} {p['price'][0] * 1e6:30.2f} {p['price'][2] * 1e6:7.3f} {p['price'][1] * 1e6:7.2f}  {p['companies']}" + (f" ({j['tier']} tier)" if j.get('tier') else ''))
        except A.Failed as x: print(f'{n:10} {x}')


def twins():
    """demanding tasks of the first round that also have a twin with planted mistakes"""
    import pieces as P
    return [i for i in P.finished('demanding', True) if int(hashlib.sha1(f'check{i}'.encode()).hexdigest(), 16) % 30 == 0 and (P.SH / 'run1/t' / f'{i}.tar.zst').exists()]


def units(a):
    """The sample and the questions, fixed and written down before the first vote. Task by task, so that a run that is stopped early still has a fair sample.
    "turns": each task goes to one judge, in turn, so the same money covers three times as many tasks. "each": every judge gets every task. "mixed": the first three tasks go to every judge, to see how far they agree among themselves, and the others in turn."""
    import pieces as P
    f = HOME / 'plans' / f'{a.name}.json'; only = [int(x) for x in re.findall(r'\d+', pathlib.Path(a.tasks).read_text())] if a.tasks else None
    if f.exists():
        x = json.loads(f.read_text())
        if a.ask_given and x['ask'] != json.loads(json.dumps(a.ask)): sys.exit(f'The plan "{a.name}" already exists and asks something else. Choose another --name.')
        if a.judges_given and x['judges'] != a.judges: sys.exit(f'The plan "{a.name}" already exists with the judges {", ".join(x["judges"])}. Choose another --name.')
        a.judges = x['judges']
        if a.more:
            a.ask = [tuple(q) for q in x['ask']]; had = {(u['ask'], u['task']) for u in x['units']}; new = [u for u in draw_up(a, P, only or x.get('tasks')) if (u['ask'], u['task']) not in had]
            if new: x['units'] += new; x.setdefault('more', []).append([time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime()), len(new)]); f.write_text(json.dumps(x, indent=1)); say(f'{len(new)} tasks finished since then are added to the plan')
        return x, f
    return dict(name=a.name, ask=a.ask, judges=a.judges, seed='outside-1', made=time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime()), **({'tasks': only} if only else {}), units=draw_up(a, P, only)), f


def draw_up(a, P, only):
    U = []; keep = set(only or [])
    for q, (set_, vs, way, n, by, *some) in enumerate(a.ask):
        team = [j for j in a.judges if not some or j in some[0]] or a.judges; L = []; skip = int(by[4:]) if by[:4] == 'skip' else 0
        for i in twins() if 'doctored' in vs or 'weak' in vs else P.finished(set_):
            if keep and i not in keep: continue
            V = [v for v in vs if P.there(set_, i, v)]
            if V if way == 'side' else V == vs: L.append((i, V))      # side by side each pair stands alone; otherwise only tasks with every kind of work asked for
            if len(L) == n + skip: break
        L = L[skip:]
        if len(L) < n: say(f'only {len(L)} of {n} {set_} tasks are finished')
        U += [dict(at=(k + .5) / len(L), ask=q, set=set_, task=i, variants=V, way=way, judges=drawn(P, f'{set_}/{i}', some or [a.judges]) if by == 'draw' else team if by == 'each' or (by == 'mixed' and k < 3) else [team[k % len(team)]]) for k, (i, V) in enumerate(L)]
    U.sort(key=lambda u: (u['at'], u['set'], u['way'])); return U


def drawn(P, task, groups):
    """one judge at random from each group, never the same one twice. The draw hangs on the task and the judges' names alone, so it stays the same when tasks are added later"""
    L = []
    for g in groups: L.append(min([j for j in g if j not in L], key=lambda j: P.rank(task, 'draw:' + j)))
    return L


def history(name=None):
    """earlier costs: this plan's spending, and how each judge's real cost compares with the estimate"""
    L = []
    for f in [f for d in dict.fromkeys((HOME / 'spent', MAIN / 'spent')) if d.exists() for f in d.glob('*.jsonl')]:
        for l in f.open():
            try: L.append(dict(json.loads(l), here=f.parent == HOME / 'spent'))      # the costs of the main folder only help to estimate; a plan's own spending is counted in its own folder
            except ValueError: pass
    return L


def files(judge, piece, way):
    """the answers that finish a judgment"""
    d = HOME / 'votes' / judge / piece / ('chain' if way == 'inspect' else way); h = HOME / 'votes' / judge / piece.rpartition('/')[0] / 'a/hours/h1.json'
    return dict(chain=[d / 'j1.json', d / 't1.json', h], time=[d / 't1.json', h], place=[d / 'j1.json'], side=[d / 'v.json'], inspect=[d / 'i1.json', d / 'i2.json'])[way]
def there(*a): return all(f.exists() for f in files(*a))


def table(J, plan, H):
    """expected cost by judge and question, for what has not been judged yet"""
    T = R.measured(); rows = []; Q = sorted({(j['name'], f"{x['set']}/{x['task']}/{v}", x['way']) for j in J for x in plan['units'] if j['name'] in x['judges'] for v in x['variants']})
    with cf.ThreadPoolExecutor(40) as e: have = dict(zip(Q, e.map(lambda q: there(*q), Q)))      # many at a time, because the shared folder answers slowly
    for j in J:
        for q, (set_, vs, way, n, by, *_) in enumerate(plan['ask']):
            L = [f"{set_}/{x['task']}/{v}" for x in plan['units'] if x['ask'] == q and j['name'] in x['judges'] for v in x['variants']]; had = sum(have[j['name'], p, way] for p in L); ra = R.own(H, j['name'], way, set_); lo, e, hi = R.estimate(way, set_, j['plan'], T, ra, 1 / len(vs)); k = len(L) - had
            if L: rows.append(dict(judge=j['name'], set=set_, variants=vs, way=way, pieces=k, had=had, each=e, total=e * k, low=lo * k, high=hi * k, own=ra))
    return rows


def show(plan, rows):
    W = dict(chain='all steps itself', inspect='two inspections', time='only time saved', place='only the place', side='side by side'); print(f"Plan \"{plan['name']}\"\n\n{'judge':10} {'question':18} {'pieces of work':34} {'to do':>6} {'done':>6} {'each':>8} {'total':>9}")
    for r in rows: print(f"{r['judge']:10} {W[r['way']]:18} {r['set'] + ': ' + ', '.join(r['variants']):34} {r['pieces']:6} {r['had']:6} {r['each']:8.3f} {r['total']:9.2f}")
    t, lo, hi = (sum(r[k] for r in rows) for k in ('total', 'low', 'high'))
    print(f"\nExpected cost ${t:.0f}, between about ${lo:.0f} and ${hi:.0f}. " + ("This uses the judges' own costs so far." if all(r['own'] for r in rows) else "Nobody has measured these judges on this work yet. The numbers come from the project's own judges' model doing the same steps in two ways, one quick and one thorough. The run measures the real cost on the first tasks and tells you.")); return t


def plan(a):
    r = A.Router(A.Money(0, LOCAL / 'ledger_check.jsonl')); p, f = units(a); J = priced(r, judges(a.judges)); H = history(); t = show(p, table(J, p, H)); s = sum(x['cost'] for x in H if x.get('plan') == a.name and x['here'])
    if s: print(f'Already spent on this plan: ${s:.2f}.')
    if a.save and not f.exists(): f.parent.mkdir(parents=True, exist_ok=True); f.write_text(json.dumps(p, indent=1)); print('Written to', f)
    return t


class Status:
    def __init__(s, f): s.f = f; s.x = {}; s.l = threading.Lock()
    def set(s, **k):
        with s.l:
            s.x.update(k, at=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), host=socket.gethostname(), pid=os.getpid())
            try: s.f.parent.mkdir(parents=True, exist_ok=True); s.f.write_text(json.dumps(s.x, indent=1))
            except OSError: pass


def run(a):
    if not a.cap: sys.exit('Say how much this run may spend, for example --cap 25')
    import pieces as P, steps as S
    H = history(); before = sum(x['cost'] for x in H if x.get('plan') == a.name and x['here']); tag = f"{a.name}_{time.strftime('%Y%m%dT%H%M%S', time.gmtime())}"; led = LOCAL / 'spent' / f'{tag}.jsonl'
    money = A.Money(a.cap, led, spent=before); money.extra = dict(plan=a.name); router = A.Router(money, CFG['never_send']); k = router.key(); t = key_line(k)
    if not t: print(NOKEY); return 1
    say(t)
    if not k['ok'] or k['management']: return 1
    if k.get('credits') is not None and k['credits'] < a.cap - before and not a.force: print(f"The account has less than the ${a.cap - before:.2f} that this run may still spend. Add credits at openrouter.ai/settings/credits, lower the cap, or add --force to go on until the credits are used up."); return 1
    if k['limit'] is None and not a.no_limit: print('The key has no credit limit. Please give it one at openrouter.ai, or add --no-limit if you are sure.'); return 1
    st = HOME / 'status.json'; me = f'{socket.gethostname()}:{HERE}'
    try:
        o = json.loads(st.read_text())
        if o.get('state') == 'running' and time.time() - st.stat().st_mtime < 300 and o.get('pid') != os.getpid() and not a.force: print(f"Another run is at work ({o.get('plan')}). Wait for it, or add --force."); return 1
    except (OSError, ValueError): pass
    (HOME / 'runs').mkdir(parents=True, exist_ok=True); SAID.append(HOME / 'runs' / f'{tag}.log'); stat = Status(st); pl, f = units(a); J = priced(router, judges(a.judges)); T = R.measured()
    for j in list(J):
        try:
            ok, x, fa = try_judge(router, j); say(f"{j['name']} {'works' if ok else 'gave a wrong answer to the test and is left out'}, served by {', '.join(fa['by'])}")
            if not ok: J.remove(j)
        except A.Stop: raise
        except A.Failed as x: say(f"{j['name']} does not work and is left out: {x}"); J.remove(j)
    if not J: return 1
    show(pl, table(J, pl, H))
    if not f.exists(): f.parent.mkdir(parents=True, exist_ok=True); f.write_text(json.dumps(pl, indent=1))
    ask = S.Asker(router, HOME / 'votes', HOME / 'logs', None, say); lock = threading.Condition(); ratio = {}; share = (HOME / 'spent'); share.mkdir(parents=True, exist_ok=True); done = dict(ok=0, had=0, failed=0, skipped=0, waiting=0); active = {}; halt = []; costs = []
    def copy():
        try: shutil.copyfile(led, share / led.name)
        except OSError: pass
    def keep():
        while not halt or active:
            copy(); stat.set(state='running', plan=a.name, spent=round(money.spent, 2), cap=a.cap, **done, active=len(active), stopping=halt[:1]); time.sleep(20)
            if halt and not active: break
    def jobs():
        for u in pl['units']:
            for v in u['variants']:
                for j in J:
                    if j['name'] in u['judges']: yield j, u, v
    if a.first: pl = dict(pl, units=pl['units'][:a.first])
    L = list(jobs()); say(f'{len(L)} judgments to make, up to {a.conc} at a time, cap ${a.cap:.2f}' + (f' (${before:.2f} of it spent earlier)' if before else ''))
    OWN = {}
    def own(*k):      # from the runs before this one, so it is looked up only once
        if k not in OWN: OWN[k] = R.own(H, *k)
        return OWN[k]
    def guess(j, u): k = (j['name'], u['way'], u['set']); r = ratio.get(k, []); return R.estimate(u['way'], u['set'], j['plan'], T, sum(r) / len(r) if len(r) >= 3 else own(*k), 1 / len(u['variants']))[1]
    def rest(L):      # what the judgments still to come should cost
        C = {}
        for j, u, v in L: C.setdefault((j['name'], u['way'], u['set'], len(u['variants'])), [0, j, u])[0] += 1
        return sum(n * guess(j, u) for n, j, u in C.values())
    def one(job):
        j, u, v = job; n = f"{u['set']}/{u['task']}/{v}"; key = f"{j['name']}:{n}/{u['way']}"
        if there(j['name'], n, u['way']):
            with lock: done['had'] += 1
            return
        with lock:
            while True:      # wait while the judgments at work might still use up the rest of the cap
                if halt: return
                g = guess(j, u); room = a.cap - money.spent - sum(max(0, x - money.by.get(k, 0)) for k, x in active.items())
                if g <= room: active[key] = g; break
                if not active: halt.append(f'the next judgment would cost about ${g:.2f} and would take the spending past the cap of ${a.cap:.2f}'); return
                lock.wait(3)
        try:
            p = P.Piece(n, CFG['never_send']).ready()
            if u['way'] in ('place', 'time') and 'c' not in p.ours(): done['waiting'] += 1; return
            if p.private: say(f'{n} is left out: it holds something private ({", ".join(p.private[:3])})'); done['skipped'] += 1; return
            if u['way'] == 'chain': ask.chain(j, p, CFG.get('inspectors', 2))
            elif u['way'] == 'inspect': ask.inspect(j, p, CFG.get('inspectors', 2))
            elif u['way'] in ('place', 'time'): ask.short(j, p, u['way'])
            else: ask.side(j, P.Piece(f"{u['set']}/{u['task']}/{P.SETS.get(u['set'], {}).get('against', 'human')}", CFG['never_send']).ready(), p)
            e = R.estimate(u['way'], u['set'], j['plan'], T, share=1 / len(u['variants']))[1]; F = files(j['name'], n, u['way']); c = sum(json.loads(x.read_text())['made']['cost'] for x in F[0].parent.glob('*.json') if x.name[0] != '.') + (json.loads(F[-1].read_text())['made']['cost'] / len(u['variants']) if F[-1].parent.name == 'hours' else 0)
            with lock: ratio.setdefault((j['name'], u['way'], u['set']), []).append(c / e); done['ok'] += 1; costs.append(c)
            with led.open('a') as fo: fo.write(json.dumps(dict(t=round(time.time(), 1), cost=0, judge=j['name'], piece=n, way=u['way'], dollars=round(c, 5), ratio=round(c / e, 3))) + '\n')
            left = rest(L[sum(done.values()):])
            say(f"{j['name']} {n} {u['way']} done for ${c:.3f}. Spent ${money.spent:.2f}; the whole plan should end at about ${money.spent + left:.0f}")
        except A.Stop as x:
            if not halt: halt.append(str(x))
        except A.Failed as x: done['failed'] += 1; say(f"{j['name']} {n} {u['way']} failed: {x}")
        except Exception: done['failed'] += 1; say(f"{j['name']} {n} {u['way']} failed: {traceback.format_exc()[-500:]}")
        finally:
            with lock: active.pop(key, None); lock.notify_all()
    kt = threading.Thread(target=keep, daemon=True); kt.start()
    with cf.ThreadPoolExecutor(a.conc) as ex: list(ex.map(one, L))
    left = len(L) - done['ok'] - done['had'] - done['skipped']; real = router.key(); used = (real['used'] or 0) - (k['used'] or 0) if real['ok'] and k['ok'] else None
    halt.append('finished'); copy(); stat.set(state='stopped' if left else 'done', plan=a.name, spent=round(money.spent, 2), cap=a.cap, **done, active=0, why=halt[0])
    say(f"{'Stopped: ' + halt[0] if halt[0] != 'finished' else 'Finished'}. {done['ok'] + done['had']} of {len(L)} judgments are in, {done['failed']} failed, {done['skipped']} left out, {done['waiting']} wait until the project's own graders have made the list of mistakes. This plan has cost ${money.spent:.2f}" + (f"; OpenRouter's own count for this run is ${used:.2f}" if used is not None else '') + '.'); return 0 if not left else 2


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument('do', choices=['check', 'models', 'plan', 'run', 'report']); ap.add_argument('--size', choices=list(CFG['sizes']) or None); ap.add_argument('--judges', default=''); ap.add_argument('--ask', action='append', default=[]); ap.add_argument('--name', default='')
    ap.add_argument('--cap', type=float); ap.add_argument('--conc', type=int, default=12); ap.add_argument('--no-limit', action='store_true'); ap.add_argument('--force', action='store_true'); ap.add_argument('--save', action='store_true'); ap.add_argument('--tasks'); ap.add_argument('--more', action='store_true'); ap.add_argument('--first', type=int, help='only the first so many tasks of the plan'); a = ap.parse_args(); a.judges_given = bool(a.judges); a.judges = [x for x in a.judges.split(',') if x] or CFG['panel']
    a.ask_given = bool(a.ask or a.size); L = a.ask or (CFG['sizes'][a.size]['ask'] if a.size else [])
    try: a.ask = [(s, v.split(','), w, int(n), by, *(t.split('+') for t in some)) for s, v, w, n, by, *some in ((x if x.count(':') > 3 else x + ':turns').split(':') for x in L)]
    except ValueError: sys.exit('--ask looks like gdp:human,real:chain:30 or gdp:human,real:chain:30:each')
    if not a.judges_given and any(q[4] == 'draw' and len(q) > 5 for q in a.ask): a.judges = list(dict.fromkeys(j for q in a.ask for g in (q[5:] if q[4] == 'draw' else [CFG['panel']]) for j in g))
    if any(w not in R.STEPS or not re.fullmatch(r'turns|mixed|each|draw|skip\d+', by) or s not in ('gdp', 'demanding', 'everyday', *SETS) or (w == 'side' and (s != 'gdp' and 'against' not in SETS.get(s, {}) or SETS.get(s, {}).get('against', 'human') in v)) for s, v, w, n, by, *_ in a.ask): sys.exit(f'--ask: the sets are {", ".join(["gdp", "demanding", "everyday", *SETS])}; the ways are chain, inspect, time, place and side; side is for AI work on gdp tasks, and for sets that name under "against" what to compare with')
    if a.do in ('plan', 'run'):
        a.name = a.name or a.size or ('ask_' + hashlib.sha1(json.dumps([a.ask, a.judges]).encode()).hexdigest()[:6])
        if not a.ask and not (HOME / 'plans' / f'{a.name}.json').exists(): sys.exit('Say what to ask: --size small, or --ask gdp:human,real:chain:30')
    if a.do == 'report': import report; return report.main()
    try: return dict(check=check, models=models, plan=plan, run=run)[a.do](a)
    except A.Stop as x: print('Stopped:', x); return 1


if __name__ == '__main__': r = main(); sys.exit(r if isinstance(r, int) else 0)
