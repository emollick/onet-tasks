"""How a task that is partly computer work splits: what can be done alone at a computer, what cannot, and which share of the time the first part takes. Three coders, each alone; the middle share counts.
usage: partly.py <out.json> [--conc 8] [--limit n]     answers are kept in ONET_ROOT/partly/<coder>/, so it can be run again"""
import argparse, asyncio, json, pathlib, random, statistics as st, time
import common
W = pathlib.Path(__file__).parent; A = argparse.ArgumentParser(); A.add_argument('out'); A.add_argument('--conc', type=int, default=8); A.add_argument('--limit', type=int); A = A.parse_args()
D = json.load(open(W / 'onet.json')); F = json.load(open(W / 'final.json')); ROOT = common.ROOT / 'partly'; CODERS = 'ABC'
SYSTEM = "You are a careful research coder. You split task statements from the U.S. O*NET occupational database into the part that can be done at a computer and the part that cannot."
HOW = """# What to do

Every task below was sorted as partly computer work. A substantial piece of it could be done alone at a computer, but it also needs something that cannot: handling things, being somewhere in person, live conversation, or directing people. Say for each one how it splits.

- **computer**: the work that a capable person could do sitting alone at a computer, provided the information they need reaches them as files: writing, calculating, designing, planning, analyzing, keeping records, sending messages. 3 to 12 words that begin with an -ing verb, such as "writing the lecture notes, slides and exercises".
- **other**: what cannot be done that way, in the same form, such as "giving the lectures and answering students' questions".
- **percent**: of all the working time that people in this job usually spend on this task, the share that goes to the computer part as defined above. Count everything the statement covers, with preparation and follow-up. From 5 to 95, in steps of 5.

Judge the words of the statement in the light of what the job is. Do not lean to the middle: where one part clearly takes most of the time, say so. Write the two phrases plainly, for a reader who does not know the job."""
SCHEMA = {"type": "object", "properties": {"tasks": {"type": "array", "items": {"type": "object", "properties": {"n": {"type": "integer"}, "computer": {"type": "string"}, "other": {"type": "string"}, "percent": {"type": "integer", "minimum": 5, "maximum": 95}}, "required": ["n", "computer", "other", "percent"], "additionalProperties": False}}}, "required": ["tasks"], "additionalProperties": False}
BY = {}
for t in D['tasks']:
    if F[str(t['id'])]['cls'] == 'part': BY.setdefault(t['occ'], []).append(t)


def batches(coder):
    """about twenty tasks at a time, whole jobs only; every coder gets the jobs and their tasks in another order"""
    R = random.Random('partly' + coder); J = sorted(BY); R.shuffle(J); out = [[]]
    for o in J:
        L = list(BY[o]); R.shuffle(L)
        if out[-1] and sum(len(x[1]) for x in out[-1]) + len(L) > 22: out.append([])
        out[-1].append((o, L))
    return out


async def one(coder, k, b, g):
    f = ROOT / coder / f'{k}.json'
    if f.exists(): return True
    n = 0; q = HOW; ids = []
    for o, L in b:
        q += f"\n\n# The job: {D['occ'][o]['title']}\n{D['occ'][o]['desc']}\n"
        for t in L: n += 1; ids.append(t['id']); q += f"\n{n}. {t['text']}"
    q += f"\n\nReturn one entry for each of the {n} statements, with its number."
    for _ in range(3):
        r = await common.run_agent(q, system=SYSTEM, effort='medium', schema=SCHEMA, tag=f'partly{coder}:{k}', gate=g, timeout=500, meta={'stage': 'partly'})
        if r and r['ok']:
            got = {x['n']: x for x in r['structured']['tasks']}
            if set(got) == set(range(1, n + 1)): f.write_text(json.dumps([dict(id=i, percent=got[j + 1]['percent'], computer=got[j + 1]['computer'].strip().rstrip('.'), other=got[j + 1]['other'].strip().rstrip('.')) for j, i in enumerate(ids)], ensure_ascii=False)); return True
    return False


async def main():
    g = common.Gate(A.conc); jobs = [(c, k, b) for c in CODERS for k, b in enumerate(batches(c))]; random.Random(1).shuffle(jobs); jobs = jobs[:A.limit]
    for c in CODERS: (ROOT / c).mkdir(parents=True, exist_ok=True)
    t = time.time(); r = await asyncio.gather(*[one(c, k, b, g) for c, k, b in jobs]); print(sum(r), 'of', len(r), 'batches,', round(time.time() - t), 's')
    V = {}
    for c in CODERS:
        for f in (ROOT / c).glob('*.json'):
            for x in json.loads(f.read_text()): V.setdefault(x['id'], []).append(x)
    out = {}
    for i, v in V.items():
        m = st.median(x['percent'] for x in v); x = min(v, key=lambda x: abs(x['percent'] - m)); out[i] = dict(percent=m, computer=x['computer'], other=x['other'], votes=[x['percent'] for x in v])
    pathlib.Path(A.out).write_text(json.dumps(out, ensure_ascii=False)); full = [x for x in out.values() if len(x['votes']) == 3]
    print(len(out), 'tasks,', len(full), 'with three answers; middle share', st.median(x['percent'] for x in out.values()), 'mean', round(st.mean(x['percent'] for x in out.values()), 1))
asyncio.run(main())
