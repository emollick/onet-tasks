"""Which of the mistakes planted on purpose did the graders find? Only new ones are read. usage: planted2.py <records root> <out.json> [--conc 8]
out: {"e1086": [[severity, 1 found / 0 not, "made wrong" | "taken out", short why], x3]}. The coder sees the planted mistakes and the list of confirmed mistakes, nothing else."""
import argparse, asyncio, json, os, pathlib, sys
os.environ.setdefault('ONET_ROOT', '/home/study/kinds'); W = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(W))
from common import run_agent, Gate
ap = argparse.ArgumentParser(); ap.add_argument('rec'); ap.add_argument('out'); ap.add_argument('--conc', type=int, default=8); A = ap.parse_args(); R = pathlib.Path(A.rec); OUT = pathlib.Path(A.out); L = json.loads(OUT.read_text()) if OUT.exists() else {}
SYSTEM = 'You are a careful research coder. You apply a fixed rule literally and do not give the benefit of the doubt.'
SCHEMA = {'type': 'object', 'properties': {'planted': {'type': 'array', 'items': {'type': 'object', 'properties': {'n': {'type': 'integer'}, 'found': {'type': 'boolean'}, 'report': {'type': 'integer'}, 'how': {'type': 'string', 'enum': ['made wrong', 'taken out']}, 'why': {'type': 'string'}}, 'required': ['n', 'found', 'report', 'how', 'why'], 'additionalProperties': False}}}, 'required': ['planted'], 'additionalProperties': False}
def prompt(r): return '\n'.join(['Some mistakes were planted on purpose in a finished piece of work. Inspectors who did not know this then examined the piece. Decide for each planted mistake if the inspectors found it.', '', '# The planted mistakes', *[f'{n + 1}. {q["what"]}' for n, q in enumerate(r['planted'])], '', '# What the inspectors reported', *[f'{n + 1}. {m[0]}' for n, m in enumerate(r['twins']['doctored']['mistakes'])], '', '# The rule', '- found: true if at least one report describes the fault itself, that is, the same wrong content or the same missing thing. It does not have to name every place or every knock-on effect. A report about a different fault in the same passage does not count, and neither does a report about a consequence that does not name the fault.', '- report: the number of the report that fits best, or 0 if none.', '- how: "taken out" if the planting mainly removed a warning, a caveat, a flag or another piece of the work, with or without replacing it by a reassuring statement. "made wrong" if it changed a figure, a fact, a method or a conclusion.', '- why: one short sentence.'])
async def one(i, r, g):
    for _ in range(3):
        x = await run_agent(prompt(r), system=SYSTEM, model='claude-opus-5-6', effort='high', schema=SCHEMA, tag='planted2', gate=g, timeout=600, meta={'stage': 'planted2'})
        if x and x['ok']:
            got = {q['n']: q for q in x['structured']['planted']}
            if set(got) >= set(range(1, len(r['planted']) + 1)): L[i] = [[p['severity'], int(got[n + 1]['found']), got[n + 1]['how'], got[n + 1]['why']] for n, p in enumerate(r['planted'])]; OUT.write_text(json.dumps(L, ensure_ascii=False)); return
async def main():
    todo = []
    for k in 'eh':
        for p in sorted((R / k).glob('*/rec.json')):
            r = json.loads(p.read_text())
            if r.get('planted') and (r.get('twins') or {}).get('doctored') and k + p.parent.name not in L: todo.append((k + p.parent.name, r))
    g = Gate(A.conc); await asyncio.gather(*[one(i, r, g) for i, r in todo]); v = [q for x in L.values() for q in x]
    print(f'{len(L)} pieces, {len(todo)} were new; found {sum(q[1] for q in v)} of {len(v)};', {s: (sum(q[1] for q in v if q[0] == s), sum(q[0] == s for q in v)) for s in ('serious', 'moderate')}, {h: (sum(q[1] for q in v if q[2] == h), sum(q[2] == h for q in v)) for h in ('made wrong', 'taken out')})
asyncio.run(main())
