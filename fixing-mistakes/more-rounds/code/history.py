"""Follows every mistake that matters through all versions of a piece (plan/more_rounds.md, "Old mistakes and new ones").
Why: a grader who sees one version misses things. So a mistake that was found in round seven can have been there since the first try. Only somebody who looks for the same mistakes in all versions can say what is new, what was put right and what comes back.

First the reviewers' comments are checked (asked for by the paper's thread; additions.md, point 16). For every round the run's checker (judge3.py: same prompt, same answers worked out beforehand) gets the comments of both reviewers that "have to be put right" in the place of the two inspectors' reports, with the version that they were made about. It rules on every comment and lists the real mistakes among them, each once.
The list: every mistake that matters that was confirmed in any version, from all gradings (first/c.json, <v>/g3/c.json, <v>/g3b/c.json) and from the checks of the comments. The record says for each where it comes from, so the count can be made with the graders' mistakes alone or with both.
Two agents per piece, who do not know of each other. Each gets all different versions under shuffled letters and the list in another random order. They do not know that the versions were made one after the other. They put reports of the same mistake together and say for every version whether it has the mistake: yes, partly, no.

usage: ONET_ROOT=<local folder> [ONET_LEVEL=hard] python3 history.py --order <ids.json> --name L1 --shared /mnt/shared/loop/more/<level> --conc 8
It takes pieces whose folder is on this machine (more.py --keep) and whose last version is graded, and waits for the others. <shared>/history.json: {"conc": 8}, read again every half minute; {"stop": true} ends it when the agents at work are done.
Results: <shared>/comments/<id>.json and <shared>/h/<id>.<1|2>.json
To try it out on a piece of the test: HISTORY_TRIAL=O,A,T,F1,F2,F3 names the versions, and nothing is waited for."""
import asyncio, json, os, pathlib, random, shutil, string, sys, time
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); import more as M
from more import A, N, Q, TASKS, TOOLS, LEVEL, SH, common, coin, load, keep, same, occ
LAST = os.environ.get('HISTORY_LAST', M.LAST); TRIAL = os.environ.get('HISTORY_TRIAL'); ALL = TRIAL.split(',') if TRIAL else ['O', *M.VERSIONS[:M.VERSIONS.index(LAST) + 1]]; [(SH / x).mkdir(exist_ok=True) for x in ('h', 'comments')]; J = N.J; ROUNDS = [v for v in ALL if v[0] == 'F']
COUNT = {2: 'two', 3: 'three', 4: 'four', 5: 'five', 6: 'six', 7: 'seven', 8: 'eight', 9: 'nine', 10: 'ten', 11: 'eleven'}

SYSTEM = """You have several versions of a piece of professional work in front of you, and you find out which mistakes are in which of them. You have twenty years in the trade. You open the files and check, and you say only what you can show. You do not know who made the versions, or in which order, and it makes no difference to you. """ + Q.PRIVATE


def schema(L):
    has = {"type": "string", "enum": ["yes", "partly", "no"]}
    return {"type": "object", "properties": {"mistakes": {"type": "array", "description": "One line for every different mistake", "items": {"type": "object", "properties": {
        "what": {"type": "string", "description": "One or two plain sentences under 45 words for a reader from outside the trade: what the work says or does, and what is right. Do not mention the letters"},
        "reports": {"type": "array", "items": {"type": "integer"}, "description": "The numbers of the reports that describe it"},
        "found_in": {"type": "object", "description": "For every version: is this mistake in it?", "properties": {x: has for x in L}, "required": list(L), "additionalProperties": False},
        "matters": {"type": "boolean", "description": Q.MATTERS}, "evidence": {"type": "string", "description": "Under 50 words: where you looked, and what you found in the versions that have it and in those that do not"}},
        "required": ["what", "reports", "found_in", "matters", "evidence"], "additionalProperties": False}}}, "required": ["mistakes"], "additionalProperties": False}


def prompt(o, files, reports):
    """files: {letter: names of the files in submission/}. reports: texts of the confirmed mistakes, in random order"""
    L = list(files)
    return f"""# The job
{o['title']}. {o['desc']}

# The folder
- brief.md, the request
- inputs/, the files that came with it
{f'- {L[0]}/ to {L[-1]}/, {COUNT[len(L)]} versions of the work that was asked for. The letters were dealt out at random. In each, ' if len(L) > 1 else '- A/, the work that was asked for. Here there is only one version of it. In A/, '}submission/ holds the files and message.md the message that came back with them (where it says output/, it means submission/). views/ holds the same files converted for reading: text versions of documents and spreadsheets (with formulas), and page images. Start with views/, and open the originals when you need to check something.
Files in each submission/:
{chr(10).join(f'{x}: ' + ', '.join(n[:40]) for x, n in files.items())}

# What was reported
Several people tested this work, each on their own. Each of them saw only one version, and the list does not say which. The same mistake can be on it more than once, in other words.
{chr(10).join(f'{k + 1}. {x}' for k, x in enumerate(reports))}

# What to do
1. Read the request and look through the files that came with it.
2. Get an overview of how the versions differ. Much of them can be the same. The text versions in views/ and the messages can be compared line by line.
3. Put reports of the same mistake together. Two reports are about the same mistake if putting the one right would put the other right too. Every report has to be in one line, and in only one.
4. Take the mistakes one by one, and look in every version whether the mistake is in it. Look at the place itself each time, in the files and in the message, and do not go by how alike two versions are. "partly" means that some of it is there, or that it is there in a milder form. If a version has put the matter in another way that is right, or has left the wrong passage out where nothing is missed, it does not have the mistake. If a report is wrong and no version has the mistake, say no for all of them.
5. Write one line for every different mistake."""


async def comments(i, v, g):
    """are the comments of the two reviewers of round v right? The run's checker says so, as it does for the inspectors' reports"""
    b = same(i, M.before(v)); d = TASKS / str(i) / b; f = d / f'comments.{v}.json'
    if f.exists(): return load(f)
    two = {p: load(M.looked(i, v, p)) for p in Q.PART}; L = [dict(x, by=p) for p, r in two.items() for x in r['points'] if x['must']]
    if not L: return keep(f, dict(round=v, version=b, comments=[], rulings=[], mistakes=[], none=True))
    answers = N.worked(i); li = N.listing(d); assert await M.views0(i, b)
    for t in range(3):
        r = await common.run_agent(J.check_prompt(occ(i), li, L, answers), system=J.CHECK_SYSTEM, effort='high', tools=TOOLS, schema=J.check_schema(answers), box=N.box(i, b, f'k{v}'), timeout=2400, tag=f'comments:{v}:{i}', gate=g.at(1), meta=dict(stage='comments', variant=v, task=i), retries=4); shutil.rmtree(d / f'box_k{v}', ignore_errors=True)
        if not (r and r['ok']): continue
        x = r['structured']; a = {y['n']: y for y in reversed(x['rulings'])}; x['rulings'] = [a[k] for k in sorted(a) if 0 < k <= len(L)]
        if len(x['rulings']) == len(L) or t == 2: return keep(f, dict(x, round=v, version=b, comments=L, secs=round(r['secs']), out=r['rec']['out']))
    raise RuntimeError(f'{i} {v}: the comments were not checked: {(r or {}).get("error")}')


def pool(i):
    """every mistake that matters that was confirmed in any version: by the graders, or by the checker among the reviewers' comments"""
    b = TASKS / str(i); L = []
    for v, c in [('O', b / 'first/c.json')] + [(v, b / v / g / 'c.json') for v in ALL if same(i, v) == v for g in ('g3', 'g3b')]:
        if c.exists(): L += [dict(v=v, grading=c.parent.name, k=k, what=m['what'], kind=m['kind']) for k, m in enumerate(load(c)['mistakes']) if m['matters']]
    for v in ROUNDS: w = same(i, M.before(v)); L += [dict(v=w, grading='reviewers', round=v, k=k, what=m['what'], kind=m['kind']) for k, m in enumerate(load(b / w / f'comments.{v}.json')['mistakes']) if m['matters']]
    return L


def ready(i):
    """is the last version made, and is everything graded?"""
    b = TASKS / str(i)
    return bool(TRIAL) or (b / LAST / 'ok').exists() and all((b / v / 'g3' / f'{k}.json').exists() for v in ALL if same(i, v) == v for k in ('c', 'j1', 'j2', 'j3', 't1', 't2', 't3')) and (b / same(i, LAST) / 'g3b/c.json').exists() and (b / same(i, M.START) / 'g3b/c.json').exists()


async def follow(i, k, g):
    f = SH / 'h' / f'{i}.{k}.json'; base = TASKS / str(i)
    if f.exists(): return True
    P = pool(i); own = [v for v in ALL if same(i, v) == v]; random.Random(coin('reports', LEVEL, i, k)).shuffle(P); letters = dict(zip(string.ascii_uppercase, random.Random(coin('letters', LEVEL, i, k)).sample(own, len(own)))); meta = dict(id=i, agent=k, level=LEVEL, letters=letters, same={v: same(i, v) for v in ALL}, reports=P)
    if not P: keep(f, dict(meta, mistakes=[], none=True)); return True
    for v in own: assert await M.views0(i, v), v
    b = base / f'box_h{k}'; hide = shutil.ignore_patterns('note.md*')
    def build():
        shutil.rmtree(b, ignore_errors=True); b.mkdir(); shutil.copy(base / 'a/assignment/brief.md', b / 'brief.md'); shutil.copytree(base / 'a/assignment/inputs', b / 'inputs')
        for x, v in letters.items():
            (b / x).mkdir(); shutil.copytree(base / v / 'sub', b / x / 'submission', ignore=hide); shutil.copytree(base / v / 'views', b / x / 'views', ignore=hide); shutil.copy(base / v / 'sub/note.md', b / x / 'message.md')
            ix = b / x / 'views/index.json'; m = load(ix); m.pop('note.md', None); ix.write_text(json.dumps(m))
        return b
    files = {x: sorted(str(p.relative_to(base / v / 'sub')) for p in (base / v / 'sub').rglob('*') if p.is_file() and p.name != 'note.md') for x, v in letters.items()}
    for t in range(4):
        r = await common.run_agent(prompt(occ(i), files, [m['what'] for m in P]), system=SYSTEM, effort='high', tools=TOOLS, schema=schema(letters), box=build, timeout=4200, tag=f'history{k}:{i}', gate=g.at(0), meta=dict(stage='history', variant=str(k), task=i), retries=4); shutil.rmtree(b, ignore_errors=True)
        if not (r and r['ok']): continue
        s = r['structured']
        for m in s['mistakes']: m['reports'] = sorted({n for n in m['reports'] if 0 < n <= len(P)})
        seen = [n for m in s['mistakes'] for n in m['reports']]
        if sorted(seen) != list(range(1, len(P) + 1)) and t < 3: print(time.strftime('%T'), i, k, 'a report is missing in the answer, or stands in two lines', flush=True); continue
        keep(f, dict(meta, mistakes=s['mistakes'], secs=round(r['secs']), out=r['rec']['out'])); print(time.strftime('%T'), i, k, 'ok', round(r['secs']), 's,', len(P), 'reports,', len(s['mistakes']), 'mistakes in', len(own), 'versions', flush=True); return True
    print(time.strftime('%T'), i, k, 'FAILED', str((r or {}).get('error'))[:300], flush=True); return False


async def piece(i, g):
    """the comments of all rounds, then the two agents"""
    C = await asyncio.gather(*(comments(i, v, g) for v in ROUNDS)); keep(SH / 'comments' / f'{i}.json', dict(id=i, level=LEVEL, rounds={c['round']: c for c in C})); print(time.strftime('%T'), i, 'comments checked:', sum(len(c['comments']) for c in C), 'right:', sum(r['real'] for c in C for r in c['rulings']), 'mistakes that matter:', sum(m['matters'] for c in C for m in c['mistakes']), flush=True)
    return all(await asyncio.gather(*(follow(i, k, g) for k in (1, 2))))


async def main():
    ids = load(A.order); g = M.Gate(A.conc); begun = {}; n = 0
    while True:
        g.wake()
        if n % 10 == 0:
            await asyncio.to_thread(M.R.reap)
            try: p = load(SH / 'history.json'); c = int(p.get('conc', A.conc))
            except (OSError, ValueError): p = {}; c = A.conc
            if c != g.max: g.cur = c if c > g.max else min(g.cur, c); g.max = c
            if p.get('stop'): break
            for i in ids:
                if i not in begun and (TASKS / str(i)).exists() and ready(i): begun[i] = asyncio.create_task(piece(i, g))
            left = [i for i in ids if i not in begun or not begun[i].done()]; (M.ROOT / 'history_status.json').write_text(json.dumps(dict(t=round(time.time()), conc=g.max, active=g.active, queued=len(g.h), begun=len(begun), done=len(ids) - len(left), of=len(ids))))
            if not left: break
        n += 1; await asyncio.sleep(3)
    R = await asyncio.gather(*begun.values(), return_exceptions=True); print('FINISHED', sum(r is True for r in R), 'of', len(ids), [repr(r)[:300] for r in R if r is not True], flush=True)
if __name__ == '__main__': asyncio.run(main())
