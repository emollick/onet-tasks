"""Can the confirmed mistakes be shown? (Written on 2026-12-13, before any of these answers was seen: additions.md of that evening, point 2.) evidence.py sorts mistakes by the checker's words alone. Here one agent for each piece has the request, its files and the work open and has to show every mistake that matters on our list: what settles it, and the exact words or numbers that do. A program then looks for these words in the files that the agent named (quotes.py).
usage: show.py draw <results folder>     all pieces on GDPval's requests by the professionals and by the new model that have a mistake that matters, and 100 everyday and 100 demanding ones drawn by a hash from those that have one -> data/show/sample.json (written once)
       show.py try|ask <results folder> [--conc 8]     -> data/show/try.jsonl, shown.jsonl (try: four pieces that are not in the sample)
       show.py count <results folder>    -> show.json. Needs evidence.py's codes
Who did the work is not said."""
import argparse, asyncio, collections, hashlib, json, pathlib, sys
H = pathlib.Path(__file__).resolve().parent; sys.path[:0] = [str(H), str(H / 'outside_code')]
ap = argparse.ArgumentParser(); ap.add_argument('what'); ap.add_argument('data'); ap.add_argument('--conc', type=int, default=8); A = ap.parse_args(); X = pathlib.Path(A.data); ST = pathlib.Path('/home/study/paper/data/show'); ST.mkdir(parents=True, exist_ok=True)
keep, sys.argv = sys.argv, ['evidence.py', 'none']; import evidence as Ev; sys.argv = keep; import pandas as pd
SYSTEM = 'You are called in when people disagree about a finished piece of professional work. You take nobody\'s word for anything, neither that of the person who found fault with it nor that of the person who made it. You open the files, find the place, and show what is there. '
ASK = '\n'.join(['# The job', '{title}. {desc}', '', '# The folder', '{folder}', 'Files in views/ and submission/:', '{listing}', '', '# Points that were raised against this work', '{lst}', '', '# What to do', 'Somebody doubts each of these points. They have the request, the files that came with it and the finished work in front of them, as you do.',
    '1. Read the request and look through the files that came with it. Then open what was handed in and find the place that each point is about.', '2. Say whether the point is true of this work (**there**). If the work does not say, do or lack what the point claims, it is not. That can happen.', '3. Say what would settle the point for somebody who doubts it:', *[f'   - **{a}**: {v}' for a, v in Ev.KINDS.items()],
    '   Ask what shows that something is wrong, not how much it matters. If several would do, take the one that settles the point most directly. Take judgment only if none of the others settles it. But if the facts behind a point can be checked and only an opinion makes a fault of them, it is judgment.',
    '4. Give the evidence, so that they can look for themselves: up to four quotes, each word for word as it stands in the file, as short as will do and at most 30 words, with the file and the place in it. For something that has to be laid beside the request or a file, quote both places. For two places in the work, quote both. For a calculation, quote the figures that go into it and the figure in the work. From a spreadsheet, quote what stands in the cell. Where something is missing, quote what calls for it.',
    '5. Say in one sentence how this shows the point, or why the point is not true. Write a calculation out.', 'Answer for every point, with its number. Do not change anything.'])
QUOTE = dict(file={'type': 'string', 'description': 'The file as it is named in the folder, such as inputs/rates.xlsx, submission/plan.docx or brief.md'}, place={'type': 'string', 'description': 'Page, section, sheet and cell, or line'}, words={'type': 'string', 'description': 'Word for word as it stands there'})
def schema(n): it = dict(n={'type': 'integer', 'minimum': 1, 'maximum': n}, there={'type': 'boolean'}, settled_by={'type': 'string', 'enum': list(Ev.KINDS)}, quotes={'type': 'array', 'maxItems': 4, 'items': {'type': 'object', 'properties': QUOTE, 'required': list(QUOTE), 'additionalProperties': False}}, how={'type': 'string', 'description': 'One sentence, or the calculation, under 50 words'}); return {'type': 'object', 'properties': {'items': {'type': 'array', 'minItems': n, 'maxItems': n, 'items': {'type': 'object', 'properties': it, 'required': list(it), 'additionalProperties': False}}}, 'required': ['items'], 'additionalProperties': False}
WORDING = hashlib.sha1(json.dumps([SYSTEM, ASK, schema(2)], ensure_ascii=False).encode()).hexdigest()[:10]


def mistakes(): m = pd.read_csv(X / 'mistakes.csv', low_memory=False, keep_default_na=False); m = m[(m.grading == 1) & (m.matters == 1)]; return {(l, int(i), v): [(int(r.n), r.what) for r in q.sort_values('n').itertuples()] for (l, i, v), q in m.groupby(['layer', 'id', 'variant'])}
def draw():
    f = ST / 'sample.json'
    if f.exists(): print('the sample is there already'); return
    M = mistakes(); o = lambda l: sorted((i for (a, i, v) in M if a == l and v == 'careful'), key=lambda i: hashlib.sha1(f'shown {l} {i}'.encode()).hexdigest()); S = dict(ask=[], of={}, **{'try': []})
    for v in ('professional', 'claude-opus-5-6'): L = sorted(i for (a, i, w) in M if a == 'gdpval' and w == v); S['ask'] += [['gdpval', i, v] for i in L]; S['of'][v] = len(L)
    for l in ('everyday', 'hard'): L = o(l); S['ask'] += [[l, i, 'careful'] for i in L[:100]]; S['try'] += [[l, i, 'careful'] for i in L[100:102]]; S['of'][l] = len(L)
    f.write_text(json.dumps(S)); print(len(S['ask']), 'pieces,', sum(len(M[tuple(w)]) for w in S['ask']), 'mistakes that matter; drawn from', S['of'])


def ask(name, W):
    keep, sys.argv = sys.argv, ['search.py', 'none', str(X), '--conc', str(A.conc)]; import search as Se; sys.argv = keep; import pieces as Pc
    from runagent import run_agent; from prompts import PRIVATE
    Se.ST, Se.CODE, M = ST, WORDING, mistakes()
    async def one(w, words, j, run):
        L = M[w]; n = len(L)
        for _ in range(4):
            r = await run_agent(ASK.format(**{k: words[k] for k in ('title', 'desc', 'folder', 'listing')}, lst='\n'.join(f'{k + 1}. {t}' for k, (_, t) in enumerate(L))), system=SYSTEM + PRIVATE, effort='high', schema=schema(n), tag=f"show:{':'.join(map(str, w))}", **run)
            if r and r['ok'] and set(r['rec']['models']) <= {'claude-opus-5-6'} and sorted(x['n'] for x in r['structured']['items']) == list(range(1, n + 1)):
                T = sorted(r['structured']['items'], key=lambda x: x['n']); base = Pc.ROOT / 'pieces' / Se.SET[w[0]] / str(w[1]); Q = [q for x in T for q in x['quotes']]
                p = await asyncio.create_subprocess_exec('python3', '-I', str(H / 'quotes.py'), stdin=-1, stdout=-1, stderr=-1); o, e = await p.communicate(json.dumps(dict(base=str(base), dir=str(base / Se.VAR[w[2]]), quotes=Q)).encode()); found = json.loads(o) if p.returncode == 0 else [f'failed: {e.decode()[-200:]}'] * len(Q); f = iter(found)
                return dict(items=[dict(x, n=L[x['n'] - 1][0], quotes=[dict(q, found=next(f)) for q in x['quotes']]) for x in T], secs=round(r['secs']))
        print('no answer', w, flush=True)
    asyncio.run(Se.work(name, [tuple(w) for w in W], one, (1,)))


if __name__ == '__main__':
    if A.what == 'draw': draw()
    elif A.what in ('try', 'ask'): S = json.loads((ST / 'sample.json').read_text()); ask('try' if A.what == 'try' else 'shown', S[A.what])
    elif A.what == 'count': import show_count
