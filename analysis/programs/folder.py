"""What it takes to get the folder ready. Thought of on 2026-12-12 at 09:40 UTC, after the results had been read (additions.md). The hours from scratch and the minutes left begin when somebody has written the request and put the files together, so the time saved leaves out what comes before.
usage: folder.py draw <results folder>                 the sample: 240 everyday and 120 demanding assignments of our own at random, and the 98 GDPval requests of the paper -> <store>/sample.json (written once)
       folder.py try|ask <results folder> [--conc 6]   three agents, each alone, see the request and its files, not the work: where would a professional have every file from, how long does it take to get, how long does the request take to write, and does it cover the line of O*NET that it was written for (try: six assignments that are not in the sample)
       folder.py count <results folder>                -> folder.json and folder_tasks.csv
       folder.py test                                  invented answers with a known outcome
The minutes of an assignment are the middle one of the three agents' totals, where a file comes from and how well the request fits the line is the middle one of their three answers (there < others < own; whole < part < other)."""
import argparse, asyncio, collections, hashlib, json, os, pathlib, random, shutil, statistics as st, sys
H = pathlib.Path(__file__).resolve().parent; ROOT = pathlib.Path('/home/study/paper/swap'); os.environ.setdefault('ONET_ROOT', str(ROOT)); os.environ.setdefault('OUTSIDE_ROOT', str(ROOT / 'pieces_root')); sys.path[:0] = [str(H), str(H / 'outside_code')]
SETS = dict(everyday=('everyday', 'careful'), demanding=('hard', 'careful'), gdp=('gdpval', 'professional')); NUM = dict(everyday=240, demanding=120, gdp=10 ** 6); SRC = ('there', 'others', 'own'); FIT = ('whole', 'part', 'other'); REVIEW = 109 / 404
ASK = '''# The job
{title}. {desc}

# The folder
- brief.md, the request
{files}

# What to do
A typical professional in this job has to do this request, and the folder already holds what they need for it. In real life somebody has to get that together first, and we want to know what it takes. Read the request and look through the files. Do not do the work itself.

{first}**2. Facts and decisions in the request.** Does the request say things that the professional would otherwise have had to find out or settle before starting? Give the minutes of their own working time for that. It is 0 if there is nothing of the kind, or if the request only says what the person who asks wants.

**3. Handing it over.** Now suppose that the professional does not do this piece of work but gives it to an assistant who knows the trade and nothing about this case. The files are ready. How many minutes does it take the professional to write a request that says as much as brief.md does?
{line}
Count working time only, at the pace of a normal day.'''
FILES = '''**1. The files.** Say for each of the {n} files where a professional in this job would normally have the contents from, if nobody had put this folder together.
- **there**: they exist whether this piece of work is done or not, and the professional can lay their hands on them: a record or an export from a system, a policy, a price list, last year's version, a message that they were sent.
- **others**: somebody else makes them for this piece of work, as a part of their own job, and passes them on.
- **own**: there would be nothing of the kind unless the professional collected it or wrote it up, by measuring, observing, examining, talking to people, asking around or looking things up.
Then say how many minutes of the professional's own working time it takes until they have them. For *there* and *others* this is finding them or asking for them, often a few minutes. For *own* it is all the time it takes to collect and write down what the file says, to the ordinary standard of the trade. Leave out travel. Where one effort gives several files, divide its time among them.

'''
NONE = '''**1. The files.** None came with this request, so leave the list empty.

'''
LINE = '''
**4. The task.** A list of what people in this job do has this line: "{line}" Compare the request with it.
- **whole**: whoever does this request has done, for one case, what the line describes.
- **part**: the request belongs to the line, but something that the line names or plainly includes is not asked for.
- **other**: the request is a different kind of work.
If something is missing, say what, and what it would take to do it: a computer, other people, or hands and presence.
'''
num = lambda d: {'type': 'integer', 'minimum': 0, 'description': d}; text = lambda d: {'type': 'string', 'description': d}


def schema(n, line):
    p = dict(files={'type': 'array', 'minItems': n, 'maxItems': n, 'items': {'type': 'object', 'properties': {'n': {'type': 'integer'}, 'source': {'type': 'string', 'enum': list(SRC)}, 'minutes': num('Minutes of the professional\'s own working time'), 'how': text('How they come by it, in under 12 words')}, 'required': ['n', 'source', 'minutes', 'how'], 'additionalProperties': False}}, facts_minutes=num('Question 2'), request_minutes=num('Question 3'))
    if line: p |= dict(fit={'type': 'string', 'enum': list(FIT)}, missing=text('What is missing or different, in under 20 words; empty if nothing is'), takes={'type': 'string', 'enum': ['nothing', 'a computer', 'other people', 'hands or presence'], 'description': 'What it would take to do what is missing'})
    return {'type': 'object', 'properties': p, 'required': list(p), 'additionalProperties': False}


CODE = hashlib.sha1(json.dumps([ASK, FILES, NONE, LINE, schema(1, True)], ensure_ascii=False).encode()).hexdigest()[:10]


def careful(X, s):
    import pandas as pd
    p = pd.read_csv(X / 'pieces.csv', low_memory=False); l, v = SETS[s]; return sorted(set(map(int, p[(p.layer == l) & (p.variant == v) & (p.grading == 1)].id)))
def draw(X, ST):
    f = ST / 'sample.json'
    if f.exists(): print('the sample is there already'); return
    S = {}
    for s in SETS: ids = careful(X, s); random.Random(f'folder {s} 2026-12-12').shuffle(ids); S[s] = ids[:NUM[s]]; S[f'{s}, to try'] = ids[NUM[s]:][:3] if s != 'gdp' else []; S[f'{s}, drawn from'] = len(ids)
    f.write_text(json.dumps(S, indent=1)); print({k: len(v) if isinstance(v, list) else v for k, v in S.items()})
def answers(f):
    g = collections.defaultdict(dict)
    for l in (f.read_text().splitlines() if f.exists() else []): r = json.loads(l); g[r['set'], r['id']][r['judge']] = r
    return g


async def ask(X, ST, trial, conc):
    from runagent import run_agent, Gate
    import pieces as P
    S = json.loads((ST / 'sample.json').read_text()); f = ST / ('try.jsonl' if trial else 'answers.jsonl'); have = answers(f); g = Gate(conc); un = asyncio.Semaphore(3); ahead = asyncio.Semaphore(conc); done = [0]
    W = [(s, i) for s in SETS for i in S[f'{s}, to try' if trial else s]]; W = [w for w in sorted(W, key=lambda w: hashlib.sha1(f'{w}'.encode()).hexdigest()) if len(have[w]) < 3]; print(len(W), 'assignments; wording', CODE, flush=True)
    async def one(s, i):
        async with ahead:
            p = P.Piece(f"{s}/{i}/{'human' if s == 'gdp' else 'real'}")
            async with un:
                if not (p.base / 'a/ok').exists(): await asyncio.to_thread(p._assignment)
            N = p.came_with(); n = len(N); line = '' if s == 'gdp' else P.TASK[i].get('text') or P.TASK[i]['task']
            files = '- inputs/, the files that came with it:\n' + '\n'.join(f'  {k + 1}. {x}' for k, x in enumerate(N)) if n else '- no files came with it'
            q = ASK.format(title=p.occ['title'], desc=p.occ['desc'], files=files, first=(FILES.format(n=n) if n > 1 else FILES.replace('each of the {n} files', 'the file')) if n else NONE, line=LINE.format(line=line) if line else '')
            async def judge(j):
                b = ROOT / 'box' / f'folder.{s}.{i}.{j}'
                def build(): shutil.rmtree(b, ignore_errors=True); b.mkdir(parents=True); p.lay(b); return b
                for _ in range(3):
                    r = await run_agent(q, system=P.J.SYSTEM, effort='high', tools='Bash,Read,Glob,Grep', schema=schema(n, bool(line)), box=build, timeout=1500, tag=f'folder:{s}:{i}:{j}', gate=g); shutil.rmtree(b, ignore_errors=True); x = r['structured'] if r and r['ok'] else None
                    if x and sorted(y['n'] for y in x['files']) == list(range(1, n + 1)) and set(r['rec']['models']) <= {'claude-opus-5-6'}:
                        with open(f, 'a') as o: o.write(json.dumps(dict(set=s, id=i, judge=j, wording=CODE, names=N, **x), ensure_ascii=False) + '\n')
                        return
                print('no answer', s, i, j, flush=True)
            await asyncio.gather(*(judge(j) for j in (1, 2, 3) if j not in have[s, i])); done[0] += 1; print(done[0], 'of', len(W), s, i, flush=True)
    async def safe(*w):
        try: await one(*w)
        except Exception as e: print('failed', w, repr(e)[:300], flush=True)
    await asyncio.gather(*(safe(*w) for w in W))


def total(r): return sum(y['minutes'] for y in r['files']) + r['facts_minutes']
def middle(v, order): return sorted(v, key=order.index)[len(v) // 2]
def count(X, ST, S=None, G=None, T=None, say=True):
    """Written and tried on invented answers before any real one was read. g: minutes to get the folder ready over the minutes from scratch; r: minutes to write the request, likewise. Both come from the sample. The minutes left come from all assignments of the kind (l, as everywhere in the paper)"""
    import core as C, numpy as np, pandas as pd
    S = S or json.loads((ST / 'sample.json').read_text()); G = G or answers(ST / 'answers.jsonl'); out, rows = dict(wording=CODE), []
    if T is None:
        T = pd.read_csv(X / 'times.csv', low_memory=False); T = T[T.grading == 1]; F = pd.read_csv(X / 'fix.csv')[['id', 'layer', 'variant', 'grading', 'said', 'fix']]; T = T.merge(F, on=['id', 'layer', 'variant', 'grading'], how='left'); T['left'] = T['left'].where(~((T.left == 0) & (T.said == 1)), T.fix)
    for s, (layer, variant) in SETS.items():
        t = T[(T.layer == layer) & (T.variant == variant) & T.person.notna()].drop_duplicates('id').set_index('id'); ids = [i for i in S[s] if len(G[s, i]) == 3 and i in t.index]; R = dict(planned=len(S[s]), tasks=len(ids)); out[s] = R
        if not ids: continue
        A = [[G[s, i][j] for j in (1, 2, 3)] for i in ids]; d = pd.DataFrame(dict(id=ids, occ=t.occ.reindex(ids).to_numpy(), hours=t.person.reindex(ids).to_numpy(float), ready=[st.median(map(total, a)) for a in A], request=[st.median(r['request_minutes'] for r in a) for a in A], facts=[st.median(r['facts_minutes'] for r in a) for a in A]))
        W = C.cluster_draws(d.id if s == 'gdp' else d.occ, k=970).astype(float); m = 60 * d.hours.to_numpy(); ratio = lambda v: dict(est=float(v.sum() / m.sum()), ci=C.ci((W @ v) / (W @ m))); mean = lambda v: dict(est=float(np.mean(v)), ci=C.ci((W @ np.asarray(v, float)) / W.sum(1)))
        L = t['left'].to_numpy(float).sum() / (60 * t.person).sum(); g, r = d.ready.to_numpy(float), d.request.to_numpy(float); gs, rs = (W @ g) / (W @ m), (W @ r) / (W @ m); g_, r_ = g.sum() / m.sum(), r.sum() / m.sum()
        kept = lambda c, q: dict(est=float(1 - (L + g_ + q * r_ + c) / (1 + g_)), ci=C.ci(1 - (L + gs + q * rs + c) / (1 + gs)))
        R |= dict(ready=mean(g / 60) | dict(median=float(np.median(g)), quartiles=[float(x) for x in np.quantile(g, [.25, .75])]), request=mean(r) | dict(median=float(np.median(r))), facts=mean(d.facts), share=ratio(g), request_share=ratio(r), hours=float(d.hours.mean()), hour=mean(g >= 60), half=mean(g >= m / 2), saved=dict(before=float(1 - L), before_review=float(1 - L - REVIEW), folder=kept(0, 0), folder_request=kept(0, 1), folder_request_review=kept(REVIEW, 1)))
        R['by_hours'] = {}      # small jobs pay the same for a folder and a request? (added at 09:50 UTC, before any answer of the sample was read)
        for name, lo, hi in (('up to 4', 0, 4), ('4 to 8', 4, 8), ('8 to 16', 8, 16), ('over 16', 16, 10 ** 6)):
            q = (d.hours.to_numpy() > lo) & (d.hours.to_numpy() <= hi)
            if q.sum() >= 10: mm = np.where(q, m, 0.); R['by_hours'][name] = dict(n=int(q.sum()), share=dict(est=float(g[q].sum() / m[q].sum()), ci=C.ci((W @ np.where(q, g, 0.)) / np.maximum(W @ mm, 1e-9))), request_share=dict(est=float(r[q].sum() / m[q].sum()), ci=C.ci((W @ np.where(q, r, 0.)) / np.maximum(W @ mm, 1e-9))), ready=float(g[q].mean()), request=float(r[q].mean()))
        one = [[total(r) for r in a] for a in A]; k = np.array(one, float); lk = np.log(k + 5); R['agree'] = dict(rank=float(np.mean([pd.Series(k[:, a]).corr(pd.Series(k[:, b]), method='spearman') for a, b in ((0, 1), (0, 2), (1, 2))])), share=sorted(float(k[:, a].sum() / m.sum()) for a in range(3)), within_factor_2=float(np.mean(np.abs(lk[:, [0, 0, 1]] - lk[:, [1, 2, 2]]) <= np.log(2))))
        src, mins = [], []
        for n, (i, a) in enumerate(zip(ids, A)):
            for x in range(len(a[0]['files'])): y = [next(z for z in r['files'] if z['n'] == x + 1) for r in a]; src.append((n, middle([z['source'] for z in y], SRC), st.median(z['minutes'] for z in y), len({z['source'] for z in y})))
        q = pd.DataFrame(src, columns=['n', 'source', 'minutes', 'kinds']); R['files'] = dict(n=len(q), none=int(sum(not a[0]['files'] for a in A)))
        if len(q): R['files'] |= {c: dict(share=float((q.source == c).mean()), ci=C.ci(np.array([(W @ np.bincount(q.n[q.source == c], minlength=len(ids))) / (W @ np.bincount(q.n, minlength=len(ids)))])[0]), minutes=float(q.minutes[q.source == c].sum() / q.minutes.sum()) if q.minutes.sum() else 0.) for c in SRC} | dict(all_three_same=float((q.kinds == 1).mean()))
        own = [int((q[q.n == n].source == 'own').any()) if len(q) else 0 for n in range(len(ids))]; R['files']['tasks_with_own'] = mean(own)
        if s != 'gdp':
            fit = [middle([r['fit'] for r in a], FIT) for a in A]; takes = [collections.Counter(r['takes'] for r in a if r['fit'] != 'whole').most_common(1)[0][0] if f != 'whole' else '' for a, f in zip(A, fit)]; R['fit'] = {c: mean([int(f == c) for f in fit]) | dict(k=fit.count(c)) for c in FIT} | dict(takes=dict(collections.Counter(t for t in takes if t)), all_three_same=float(np.mean([len({r['fit'] for r in a}) == 1 for a in A])))
        rows += [dict(set=s, id=i, hours=h, ready=x, request=y, ready3=' '.join(map(str, o)), own=w) for i, h, x, y, o, w in zip(ids, d.hours, g, r, one, own)]
    if all('share' in out[s] for s in SETS):      # do our own requests leave as much for the person to get ready as those that professionals wrote?
        dd = pd.DataFrame(rows); rng = np.random.default_rng(971); boot = {}
        for s in ('everyday', 'gdp'): v = dd[dd.set == s]; h_, r_ = v.hours.to_numpy() * 60, v.ready.to_numpy(float); ix = rng.integers(0, len(v), (C.NB, len(v))); boot[s] = r_[ix].sum(1) / h_[ix].sum(1)
        out['everyday against GDPval'] = dict(est=out['everyday']['share']['est'] - out['gdp']['share']['est'], ci=C.ci(boot['everyday'] - boot['gdp']))
    if X is not None: (X / 'folder.json').write_text(json.dumps(out, indent=1)); pd.DataFrame(rows).to_csv(X / 'folder_tasks.csv', index=False)
    if say: print(json.dumps(out, indent=1))
    return out


def test():
    """240 + 120 + 98 invented assignments: a person needs 10 hours, the folder 2, the request a quarter of an hour, 1% of the hours are left; two judges say 2 hours, one says 9"""
    import pandas as pd
    S = {s: list(range(1, n + 1)) for s, n in (('everyday', 240), ('demanding', 120), ('gdp', 98))}; G = collections.defaultdict(dict)
    for s in S:
        for i in S[s]:
            for j in (1, 2, 3): G[s, i][j] = dict(files=[dict(n=1, source='own' if j < 3 else 'there', minutes=110 if j < 3 else 500), dict(n=2, source=SRC[j - 1], minutes=5 if j < 3 else 40)], facts_minutes=5 if j < 3 else 0, request_minutes=15, fit='part' if i % 4 == 0 else 'whole', takes='other people' if i % 4 == 0 else 'nothing')
    T = pd.concat([pd.DataFrame(dict(id=S[s], layer=l, variant=v, occ=[f'o{i % 50}' for i in S[s]], person=10., left=6.)) for s, (l, v) in SETS.items()]); o = count(None, None, S, G, T, say=False); e = o['everyday']; near = lambda a, b: abs(a - b) < 1e-9
    assert near(e['ready']['est'], 2) and near(e['share']['est'], .2) and near(e['request_share']['est'], .025), e; assert near(e['saved']['folder']['est'], 1 - .21 / 1.2) and near(e['saved']['folder_request_review']['est'], 1 - (.01 + .2 + .025 + REVIEW) / 1.2), e['saved']
    assert near(e['files']['own']['share'], .5) and near(e['files']['others']['share'], .5) and near(e['fit']['part']['est'], .25) and e['fit']['takes'] == {'other people': 60}, (e['files'], e['fit']); assert near(o['everyday against GDPval']['est'], 0); print('test passed')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('what'); ap.add_argument('data', nargs='?'); ap.add_argument('--conc', type=int, default=6); ap.add_argument('--store', default='/home/study/paper/data/folder'); A = ap.parse_args(); X = pathlib.Path(A.data) if A.data else None; ST = pathlib.Path(A.store); ST.mkdir(parents=True, exist_ok=True)
    if A.what == 'draw': draw(X, ST)
    elif A.what in ('try', 'ask'): asyncio.run(ask(X, ST, A.what == 'try', A.conc))
    elif A.what == 'count': count(X, ST)
    else: test()
