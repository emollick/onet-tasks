"""What shows that a confirmed mistake is one? Asked for on 2026-12-13 by a reader of the version of that day (additions.md): mistakes that can be shown with the request, its files and the work in hand, and points that rest on an opinion, so that the main comparisons can be made again with the first kind alone.
usage: evidence.py gather <results folder>            -> data/evidence/items.jsonl, one line for each mistake that is to be sorted (written once)
       evidence.py try [--conc 6]                     a trial of the codebook on 100 mistakes of an earlier grading, which count nowhere
       evidence.py code [--conc 8]                    two coders, each alone, 25 mistakes at a time, all sources mixed
       evidence.py match [--conc 8]                   which of the upheld reports of our two inspectors are about which confirmed mistake (GDPval's requests and the repair test)
The coders see the job and the words in which our checker wrote the mistake down, and nothing about who did the work or which version it was."""
import argparse, asyncio, collections, hashlib, io, json, os, pathlib, random, subprocess, sys, tarfile
H = pathlib.Path(__file__).resolve().parent; ROOT = pathlib.Path('/home/study/paper/swap'); os.environ.setdefault('ONET_ROOT', str(ROOT)); os.environ.setdefault('OUTSIDE_ROOT', str(ROOT / 'pieces_root')); sys.path[:0] = [str(H), str(H / 'outside_code')]
from typical_ask import coded, items, sha, CODER
ST = pathlib.Path(os.environ.get('EVIDENCE', '/home/study/paper/data/evidence')); PF = pathlib.Path('/mnt/shared'); LOCAL = pathlib.Path('/home/study/paperdata'); LOOP = PF / 'loop'; GDP = {'professional': 'human', 'claude-opus-5-6': 'real', 'claude-opus-4-5': 'op45', 'claude-opus-4-7': 'op47'}
KINDS = dict(sum='working it out. A number in the work is wrong or is missing from a total, a count or a measurement does not come out, or a formula, a link, a program or a file does not do what it should. Whoever does the calculation again, or opens and runs the thing, sees it.',
    given='laying the work beside what was given. The request, or a file that came with it, states a fact, a figure, an instruction or a limit, and the work says something else, breaks it, or leaves out something that was asked for.',
    inside='laying two places in the work side by side. One says something that the other denies.',
    fact='looking it up somewhere else. The work gets a fact, a law, a standard, a price or an established rule of the trade wrong that is neither in the request nor in the files.',
    judgment='weighing it. Even with everything on the table, people could differ on whether this is a fault at all: whether advice is sound, whether a risk is told clearly enough or in the right place, whether a claim is too strong, whether something should have been said that nobody had asked for, whether the wording or the look is good enough.')
ASK = '\n'.join(['# The points', 'A checker raised the points below against finished pieces of professional work. Each piece was made for a written request that came with files. You have neither the request nor the work, only the job and the words of the checker.', '', '{items}', '', '# The question', 'Suppose that somebody doubts a point. They have the request, the files that came with it and the finished work in front of them. What would settle it?', *[f'- **{a}**: {v}' for a, v in KINDS.items()], '',
    '# How to decide', 'Ask what shows that something is wrong, not how much it matters. If several would do, take the one that settles the point most directly. Take judgment only if none of the others settles it. But if the facts behind a point can be checked and only an opinion makes a fault of them, it is judgment. "The plan never warns that the road is closed on Friday" is judgment, unless the point says that the request, a file or a rule calls for such a warning.', '', 'Sort all {n} points: give each its number and one code.'])
WORDING = sha(CODER, ASK)


def js(f): return json.loads(pathlib.Path(f).read_text())
def lines(name): f = ST / name; return [json.loads(l) for l in f.read_text().splitlines() if l.strip()] if f.exists() else []
def add(name, rows):
    with open(ST / name, 'a') as o: o.write(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in rows))
def jobs():
    D = js(PF / 'data/onet31.json'); G = {int(x['id']): x['occ'] for x in js(PF / 'code/gdpval.json')}; return {int(t['id']): D['occ'][t['occ']]['title'] for t in D['tasks']} | G
def loop():
    """the versions of the repair test, each with the grading that counts there: [(level, id, version, {'mistakes': [[words, kind, matters]]}, archive)]. A version in which nothing was changed is the one before it"""
    for lv, root, VS in (('everyday', LOOP, ('O', 'A', 'T', 'F1', 'F2')), ('demanding', LOOP, ('O', 'A', 'T', 'F1', 'F2')), ('demanding', LOOP / 'third', ('F3',))):
        for i in js(LOOP / lv / 'order.json')[:100]:
            r = js(root / lv / 'r' / f'{i}.json')
            for v in VS:
                q = r['versions'][v]
                if q.get('same', v) == v: yield lv, i, v, q, root / lv / 't' / f'{i}.tar.zst'


def gather(X):
    import pandas as pd
    f = ST / 'items.jsonl'
    if f.exists(): print('the list is there already:', len(lines('items.jsonl'))); return
    J = jobs(); m = pd.read_csv(X / 'mistakes.csv', low_memory=False, keep_default_na=False); m = m[m.grading == 1]; R = []
    for r in m[(m.variant == 'careful') & (m.matters == 1)].itertuples(): R.append(dict(src=r.layer, id=int(r.id), v='careful', n=int(r.n), matters=1, kind=r.kind, what=r.what))
    for r in m[(m.layer == 'gdpval') & m.variant.isin(list(GDP))].itertuples(): R.append(dict(src='gdpval', id=int(r.id), v=r.variant, n=int(r.n), matters=int(r.matters), kind=r.kind, what=r.what))
    for lv, i, v, q, _ in loop(): R += [dict(src=f'loop {lv}', id=int(i), v=v, n=k + 1, matters=int(x[2]), kind=x[1], what=x[0]) for k, x in enumerate(q['mistakes'])]
    for r in R: r['job'] = J[r['id']]; r['key'] = hashlib.sha1(json.dumps([r['src'], r['id'], r['v'], r['n'], r['what']]).encode()).hexdigest()[:12]
    assert len({r['key'] for r in R}) == len(R); f.write_text(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in R)); print(len(R), collections.Counter((r['src'], r['v'], r['matters']) for r in R))


async def sort(L, name, coders, conc, effort):
    """25 at a time, mixed, each coder in an order of its own"""
    from runagent import Gate
    g = Gate(conc); have = {(r['key'], r['coder']) for r in lines(name)}; W = []; done = [0]
    for c in coders:
        q = L[:]; random.Random(f'evidence {c}').shuffle(q); W += [(c, k, b) for k in range(0, len(q), 25) if (b := [x for x in q[k:k + 25] if (x['key'], c) not in have])]
    print(len(L), 'mistakes,', len(W), 'sets to ask; wording', WORDING, flush=True)
    async def one(c, k, b):
        a = await coded(ASK.format(n=len(b), items='\n'.join(f"{i + 1}. ({x['job']}) {x['what']}" for i, x in enumerate(b))), len(b), dict(shown={'type': 'string', 'enum': list(KINDS)}), f'evidence:{c}:{k}', g, effort=effort(c)); done[0] += 1
        if a: add(name, [dict(key=x['key'], coder=c, code=y['shown'], wording=WORDING) for x, y in zip(b, a)])
        if done[0] % 50 == 0: print(done[0], 'of', len(W), flush=True)
    await asyncio.gather(*(one(*w) for w in sorted(W, key=lambda w: w[1])))


def trial(X, conc):
    """100 mistakes that matter from gradings of everyday work that count nowhere"""
    import pandas as pd
    J = jobs(); m = pd.read_csv(X / 'mistakes.csv', low_memory=False, keep_default_na=False); m = m[(m.grading == 3) & (m.layer == 'everyday') & (m.variant == 'careful') & (m.matters == 1)].sample(100, random_state=1213); L = [dict(key=f'try{r.id}-{r.n}', job=J[int(r.id)], what=r.what) for r in m.itertuples()]
    (ST / 'try_items.jsonl').write_text(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in L)); asyncio.run(sort(L, 'try.jsonl', ('a', 'b', 'c'), conc, lambda c: 'high' if c == 'c' else 'medium'))


MATCH = '''# Mistakes that were confirmed in a finished piece of work
{mistakes}

# Reports
Two inspectors had gone through the same work before, each alone. These are the reports of theirs that were upheld, in a random order.

{reports}

# What to do
Say for each of the {n} reports which of the confirmed mistakes it is about. A report is about a mistake if it describes the same fault, in other words or as part of a broader point. If it fits several, take the one that it describes best. Give 0 if it is about none of them.'''
async def match(conc):
    from runagent import Gate
    g = Gate(conc); have = {tuple(r['of']) for r in lines('match.jsonl')}; W = []; bad = []
    def folder(q, d):
        """the grading that counts: an AI's piece was graded again with its message (load.py, note_dir), a professional's has none"""
        return next((x for x in (LOCAL / 'gdp_again' / q.name / d, PF / 'paper/gdp_note' / q.name / d) if d != 'human' and all((x / f'{k}.json').exists() for k in ('i1', 'i2', 'c', 't3'))), q / d / 'g3')
    for v, d in GDP.items():
        for q in sorted((LOCAL / 'gdp').iterdir()):
            f = [folder(q, d) / f'{k}.json' for k in ('i1', 'i2', 'c')]
            if all(x.exists() for x in f): W.append((('gdpval', int(q.name), v), [js(x) for x in f]))
    def archive(z):
        p, vs = z; r = subprocess.run(['zstd', '-dc', str(p)], capture_output=True); assert r.returncode == 0, p; o = collections.defaultdict(dict)
        with tarfile.open(fileobj=io.BytesIO(r.stdout)) as t:
            for m in t:
                q = m.name.split('/')
                if len(q) == 4 and q[1] in vs and q[2] == 'g3' and q[3][:-5] in ('i1', 'i2', 'c'): o[q[1]][q[3][:-5]] = json.load(t.extractfile(m))
        return o
    T = collections.defaultdict(list); [T[p].append((lv, i, v)) for lv, i, v, _, p in loop()]
    import concurrent.futures as cf
    with cf.ThreadPoolExecutor(6) as e: Z = list(e.map(archive, [(p, {x[2] for x in L}) for p, L in T.items()]))
    for (p, L), o in zip(T.items(), Z):
        for lv, i, v in L: W.append(((f'loop {lv}', int(i), v), [o[v][k] for k in ('i1', 'i2', 'c')])) if len(o.get(v, {})) == 3 else bad.append((lv, i, v))
    W = [w for w in W if w[0] not in have]; random.Random('evidence match').shuffle(W); print(len(W), 'pieces, without all three files:', bad, flush=True); done = [0]
    async def one(of, f):
        a, b, c = f; R = [dict(who=1 + (k >= len(a['mistakes'])), k=k + 1, **{x: r.get(x, '') for x in ('where', 'what', 'evidence')}) for k, r in enumerate(a['mistakes'] + b['mistakes'])]; real = {x['n']: x['real'] for x in c['rulings']}; U = [r for r in R if real.get(r['k'])]; M = c['mistakes']; random.Random(str(of)).shuffle(U)
        if not U or not M: ans = [0] * len(U)
        else:
            q = await coded(MATCH.format(n=len(U), mistakes='\n'.join(f"{i + 1}. {m['what']}" for i, m in enumerate(M)), reports='\n'.join(f"{i + 1}. {r['what']} (Where: {r['where']})" for i, r in enumerate(U))), len(U), dict(about={'type': 'integer', 'minimum': 0, 'maximum': len(M)}), f"match:{':'.join(map(str, of))}", g)
            if not q: return
            ans = [x['about'] for x in q]
        add('match.jsonl', [dict(of=list(of), mistakes=len(M), reports=[[r['k'], r['who'], z] for r, z in zip(U, ans)])]); done[0] += 1
        if done[0] % 50 == 0: print(done[0], 'of', len(W), flush=True)
    await asyncio.gather(*(one(*w) for w in W))


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('what'); ap.add_argument('data', nargs='?', default='data/final'); ap.add_argument('--conc', type=int, default=8); A = ap.parse_args(); X = pathlib.Path(A.data); ST.mkdir(parents=True, exist_ok=True)
    if A.what == 'gather': gather(X)
    elif A.what == 'try': trial(X, A.conc)
    elif A.what == 'code': asyncio.run(sort(lines('items.jsonl'), 'codes.jsonl', ('a', 'b'), A.conc, lambda c: 'medium'))
    elif A.what == 'match': asyncio.run(match(A.conc))
