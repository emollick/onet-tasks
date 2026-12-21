"""The questions put to an outside judge, step by step. Each answer is saved as soon as it is there, so a stopped run goes on where it was.
Ways to ask:
  chain  the judge's model does everything itself, as the present judges do: inspect the work twice, check what was reported, then say where the work stands among 100 professionals and what a person still has to do before it can be used. Apart from that it says how long the request would take a person from scratch, before it has seen any work
  time   only the two questions about time, with the list of mistakes the present judges were given; much cheaper
  place  only the place among 100 professionals, with that same list
  inspect  only the two inspections of the chain, for a neutral judge to rule on (referee.py). A later chain goes on from them
  side   AI work next to a professional's, not told which is which: which would you rather have received? This is the question GDPval put to its human experts"""
import collections, concurrent.futures as cf, hashlib, json, pathlib, threading, time
import agent as A, pieces as P
from box import Box
J, Z, T = P.J, P.Z, P.T


def save(f, x): f.parent.mkdir(parents=True, exist_ok=True); t = f.with_name('.' + f.name); t.write_text(json.dumps(x, ensure_ascii=False)); t.replace(f)


class Asker:
    def __init__(s, router, out, logs, root=None, say=print): s.r, s.out, s.logs, s.root, s.say = router, pathlib.Path(out), pathlib.Path(logs), root, say; s.once = collections.defaultdict(threading.Lock)

    def step(s, judge, where, name, build, system, prompt, schema, fits=None, extra=None):
        f = s.out / judge['name'] / where / f'{name}.json'
        if f.exists(): return json.loads(f.read_text())
        for k in range(2):
            try:
                with Box(build, s.root) as b: x, facts = A.run(s.r, judge, P.system(system), prompt, schema, b, f"{judge['name']}:{where}:{name}", fits, s.logs / judge['name'] / where / f'{name}{"" if not k else "_again"}.json.gz')
                x = dict(x, **(extra or {}), secs=facts['secs'], out=facts['o'], made=dict(facts, question=P.QUESTION + ('+message' if P.LINE in prompt else ''), when=time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime()))); save(f, x); return x
            except A.Leak: raise
            except A.Failed as x: s.say(f"{judge['name']} {where} {name}: {x}"); err = x
        raise err

    def hours(s, judge, p):
        """a person's hours from scratch, from the request and its files alone; asked once for all the work on one request"""
        w = f'{p.set}/{p.id}/a/hours'
        with s.once[judge['name'], w]: return s.step(judge, w, 'h1', p.lay, T.SYSTEM, T.hours_prompt(p.occ, p.came_with()), T.HOURS_SCHEMA, lambda x: None if T.sound_hours(x) else 'hours: this must be more than 0')

    def left(s, judge, p, w, mistakes): return s.step(judge, w, 't1', p.build, T.SYSTEM, p.words(T.left_prompt(p.occ, p.listing(), mistakes)), T.LEFT_SCHEMA, lambda x: None if T.sound(x) else 'todo: you said that some work is left, so list each thing that has to be done, with its minutes')

    def inspect(s, judge, p, inspectors=2):
        with cf.ThreadPoolExecutor(inspectors) as ex: return list(ex.map(lambda k: s.step(judge, f'{p.name}/chain', f'i{k + 1}', p.build, J.INSPECT_SYSTEM, p.words(J.inspect_prompt(p.occ, p.listing())), J.INSPECT_SCHEMA), range(inspectors)))

    def chain(s, judge, p, inspectors=2):
        w = f'{p.name}/chain'; li = p.listing(); occ = p.occ; ans = p.answers
        with cf.ThreadPoolExecutor(1) as ex: h = ex.submit(s.hours, judge, p); I = s.inspect(judge, p, inspectors); h.result()
        L = [m for x in I for m in x['mistakes']]
        def fits(x):
            if len(x['rulings']) != len(L): return f"rulings: there were {len(L)} reports, so there must be {len(L)} rulings, one for each in the order given"
            if ans and len(x['answers']) != len(ans): return f"answers: there were {len(ans)} answers worked out beforehand, so there must be {len(ans)} entries"
        c = s.step(judge, w, 'c', p.build, J.CHECK_SYSTEM, p.words(J.check_prompt(occ, li, L, ans)), J.check_schema(ans), fits)
        with cf.ThreadPoolExecutor(2) as ex: a, b = ex.submit(s.place, judge, p, w, c['mistakes']), ex.submit(s.left, judge, p, w, c['mistakes']); return a.result(), b.result()

    def place(s, judge, p, w, mistakes): return s.step(judge, w, 'j1', p.build, J.SYSTEM, p.words(J.judge_prompt(p.occ, p.listing(), mistakes)), J.JUDGE_SCHEMA)

    def short(s, judge, p, way):
        """only the last questions, with our list of mistakes"""
        c = p.ours().get('c'); w = f'{p.name}/{way}'
        if c is None: raise A.Failed(f'{p.name} has no checked list of mistakes from the present judges yet')
        return s.place(judge, p, w, c['mistakes']) if way == 'place' else (s.hours(judge, p), s.left(judge, p, w, c['mistakes']))

    def side(s, judge, p, q):
        """p = the professional's work, q = the AI work. Which of them is A is drawn for each judge and pair."""
        a, b = (q, p) if int(hashlib.sha1(f"{judge['name']}:{q.name}".encode()).hexdigest(), 16) % 2 else (p, q); build, L = P.pair(a, b)
        return s.step(judge, f'{q.name}/side', 'v', build, Z.SYSTEM, Z.side_prompt(p.occ, *L), Z.SIDE_SCHEMA, extra=dict(A=a.v, B=b.v))
