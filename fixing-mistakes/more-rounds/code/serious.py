"""How serious is each mistake? Not planned (additions.md, point 17). A grader says of a mistake that it matters or that it does not. If graders find as many that matter in round ten as in round three, the late ones could still be smaller. So two agents per piece get the list of all its mistakes, as history.py put it together (the first agent's list, the second agent's list), in random order, with the request and its files. They are told nothing of versions or rounds, and say for each mistake what it would do if the work went out with it.
usage: as history.py. <shared>/serious.json: {"conc": 8}. Results: <shared>/serious/<id>.<1|2>.json"""
import asyncio, json, os, pathlib, random, shutil, sys, time
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); import history as H
from history import M, A, Q, TASKS, TOOLS, LEVEL, SH, common, coin, load, keep, occ
(SH / 'serious').mkdir(exist_ok=True); HARM = ['none', 'small', 'real', 'serious']
SYSTEM = """You judge what a mistake in a piece of professional work would do if the work went out with it. You have twenty years in the trade. You have seen small mistakes do great harm and alarming ones do none, so you think through what would happen to the person who asked for the work and to the people who rely on it. You say what you expect, neither more nor less. """ + Q.PRIVATE
SCHEMA = {"type": "object", "properties": {"mistakes": {"type": "array", "description": "One line for every mistake on the list, in the order of the list", "items": {"type": "object", "properties": {"n": {"type": "integer", "description": "Its number on the list"}, "then": {"type": "string", "description": "Under 25 words: what would happen"}, "harm": {"type": "string", "enum": HARM}}, "required": ["n", "then", "harm"], "additionalProperties": False}}}, "required": ["mistakes"], "additionalProperties": False}


def prompt(o, L):
    return f"""# The job
{o['title']}. {o['desc']}

# The folder
- brief.md, the request
- inputs/, the files that came with it

# The list
These mistakes were found in drafts of the work that was asked for. Each of them stood in at least one draft, and all have been checked. The order is random.
{chr(10).join(f'{k + 1}. {x}' for k, x in enumerate(L))}

# What to do
Read the request and look through the files that came with it. Then take the mistakes one by one. Suppose the work goes out with this one mistake in it and is right in everything else. Say what would happen, and how much harm it would do:
- none: nobody would be misled or held up. It is a wish more than a mistake.
- small: someone loses a few minutes or has to ask back, and nothing goes wrong.
- real: someone would act wrongly, or lose hours or money, but it would come out and could be put right.
- serious: it would hurt somebody, cost a lot, break a rule with consequences, or the work would miss its purpose."""


async def rate(i, k, g):
    f = SH / 'serious' / f'{i}.{k}.json'; h = load(SH / 'h' / f'{i}.{k}.json'); base = TASKS / str(i); b = base / f'box_s{k}'
    if f.exists(): return True
    L = [n for n, m in enumerate(h['mistakes']) if any(x != 'no' for x in m['found_in'].values())]; random.Random(coin('serious', LEVEL, i, k)).shuffle(L)
    if not L: keep(f, dict(id=i, agent=k, level=LEVEL, harm={}, none=True)); return True
    def build(): shutil.rmtree(b, ignore_errors=True); b.mkdir(); shutil.copy(base / 'a/assignment/brief.md', b / 'brief.md'); shutil.copytree(base / 'a/assignment/inputs', b / 'inputs'); return b
    for t in range(3):
        r = await common.run_agent(prompt(occ(i), [h['mistakes'][n]['what'] for n in L]), system=SYSTEM, effort='high', tools=TOOLS, schema=SCHEMA, box=build, timeout=2400, tag=f'serious{k}:{i}', gate=g.at(0), meta=dict(stage='serious', variant=str(k), task=i), retries=4); shutil.rmtree(b, ignore_errors=True)
        if not (r and r['ok']): continue
        a = {m['n']: m for m in reversed(r['structured']['mistakes'])}
        if set(a) >= set(range(1, len(L) + 1)): keep(f, dict(id=i, agent=k, level=LEVEL, harm={L[n - 1]: dict(harm=a[n]['harm'], then=a[n]['then']) for n in range(1, len(L) + 1)}, secs=round(r['secs']), out=r['rec']['out'])); print(time.strftime('%T'), i, k, 'ok', round(r['secs']), 's,', len(L), 'mistakes', flush=True); return True
    print(time.strftime('%T'), i, k, 'FAILED', str((r or {}).get('error'))[:300], flush=True); return False


async def main():
    ids = load(A.order); g = M.Gate(A.conc); begun = {}; n = 0
    while True:
        g.wake()
        if n % 10 == 0:
            await asyncio.to_thread(M.R.reap)
            try: c = int(load(SH / 'serious.json').get('conc', A.conc))
            except (OSError, ValueError): c = A.conc
            if c != g.max: g.cur = c if c > g.max else min(g.cur, c); g.max = c
            for i in ids:
                for k in (1, 2):
                    if (i, k) not in begun and (SH / 'h' / f'{i}.{k}.json').exists(): begun[i, k] = asyncio.create_task(rate(i, k, g))
            done = sum(t.done() for t in begun.values()); (M.ROOT / 'serious_status.json').write_text(json.dumps(dict(t=round(time.time()), conc=g.max, active=g.active, queued=len(g.h), done=done, of=2 * len(ids))))
            if done == 2 * len(ids): break
        n += 1; await asyncio.sleep(3)
    R = await asyncio.gather(*begun.values(), return_exceptions=True); print('FINISHED', sum(r is True for r in R), 'of', 2 * len(ids), [repr(r)[:300] for r in R if r is not True], flush=True)
if __name__ == '__main__': asyncio.run(main())
