"""Sort finished tasks by the kind of work. Only new ones are read. usage: kinds2.py <records root> <out.json> [--coder A|B] [--conc 8] [--share N]"""
import asyncio, json, sys, pathlib, argparse, random, hashlib, os
os.environ.setdefault('ONET_ROOT', '/home/study/kinds')
W = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(W))
from common import run_agent, Gate
ap = argparse.ArgumentParser(); ap.add_argument('rec'); ap.add_argument('out'); ap.add_argument('--coder', default='A'); ap.add_argument('--conc', type=int, default=8); ap.add_argument('--share', type=int, default=1); A = ap.parse_args()
R = pathlib.Path(A.rec); OUT = pathlib.Path(A.out); L = json.loads(OUT.read_text()) if OUT.exists() else {}
WORK = dict(calc='The heart of it is working out numbers or answers from data: estimates, budgets, forecasts, reconciliations, engineering or statistical analysis.',
            plan='It sets out who does what, when, where or with what: schedules, rosters, routes, work plans, lesson plans, orders and purchasing plans.',
            judge='It weighs a case against criteria and reaches a finding or a choice: reviews, inspections, grading, diagnoses, eligibility, legal opinions, choosing a supplier.',
            write='The words are the product: articles, briefs, letters, guides, policies, scripts, training material, translations.',
            draw='The product is seen or heard: drawings, layouts, artwork, diagrams, maps, page design, models, music.',
            code='The product runs or is run on: programs, databases, queries, configuration, machine programs.',
            record='It enters, codes, checks, compiles or keeps records: forms, logs, registers, filings, ledgers, catalogs.')
SYSTEM = 'You are a careful research coder. You sort items with a fixed codebook, apply it literally, and give every item exactly one code.'
SCHEMA = {'type': 'object', 'properties': {'pieces': {'type': 'array', 'items': {'type': 'object', 'properties': {'n': {'type': 'integer'}, 'work': {'type': 'string', 'enum': list(WORK)}}, 'required': ['n', 'work'], 'additionalProperties': False}}}, 'required': ['pieces'], 'additionalProperties': False}
def prompt(b): return '\n'.join(['# Codebook: the kind of work, by what the main product is', *[f'- **{k}**: {v}' for k, v in WORK.items()], '', '# The pieces of work', *[f'{n + 1}. {r["title"]}. {r["sum"]} Handed in: {r["deliv"]}.' for n, (_, r) in enumerate(b)], '', f'Sort all {len(b)} pieces: give each its number and one code.'])
async def one(b, g):
    for _ in range(3):
        r = await run_agent(prompt(b), system=SYSTEM, model='claude-opus-5-6', effort='medium', schema=SCHEMA, tag='kinds2', gate=g, timeout=600, meta={'stage': 'kinds2' + A.coder})
        if r and r['ok']:
            got = {x['n']: x['work'] for x in r['structured']['pieces']}
            if set(got) >= set(range(1, len(b) + 1)): L.update({i: got[n + 1] for n, (i, _) in enumerate(b)}); OUT.write_text(json.dumps(L)); return
async def main():
    todo = [(k + p.name, json.loads((p / 'rec.json').read_text())) for k in 'eh' if (R / k).exists() for p in sorted((R / k).iterdir()) if k + p.name not in L and (p / 'rec.json').exists() and int(hashlib.sha1(p.name.encode()).hexdigest(), 16) % A.share == 0]
    random.Random(5 if A.coder == 'A' else 6).shuffle(todo); g = Gate(A.conc); await asyncio.gather(*[one(todo[k:k + 20], g) for k in range(0, len(todo), 20)]); print(f'{len(L)} sorted, {len(todo)} were new')
if __name__ == '__main__': asyncio.run(main())
