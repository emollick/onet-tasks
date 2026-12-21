"""The agents' parts of the check whether the tasks are representative (plan of 2026-12-13, 20:00 UTC, additions.md). Every agent works alone, sees no result and is not told what the study expects.
usage: typical_ask.py kinds|software|missing [--conc 8]        parts 3, 4 and 8: what kind of work each of our 5,327 lines describes; what becomes of the work in each category of software; tasks that O*NET's list lacks
       typical_ask.py draw <results folder>                    part 6: the 98 requests of GDPval, the 311 everyday assignments in the same jobs and 98 demanding ones from there -> sample.json (written once)
       typical_ask.py try|requests <results folder> [--conc 12]     part 6: three agents read each request and its files (try: eight that are not in the sample)
       typical_ask.py measure <results folder>                 part 6: words, files and formats, counted by this program -> measured.csv
Answers: data/typical/*.jsonl, one line for each answer."""
import argparse, asyncio, collections, csv, hashlib, json, os, pathlib, random, re, shutil, subprocess, sys
H = pathlib.Path(__file__).resolve().parent; ROOT = pathlib.Path('/home/study/paper/swap'); os.environ.setdefault('ONET_ROOT', str(ROOT)); os.environ.setdefault('OUTSIDE_ROOT', str(ROOT / 'pieces_root')); sys.path[:0] = [str(H), str(H / 'outside_code')]
ST = pathlib.Path(os.environ.get('TYPICAL', '/home/study/paper/data/typical')); PF = pathlib.Path('/mnt/shared'); SETS = dict(everyday='everyday', demanding='hard', gdp='gdpval'); sha = lambda *x: hashlib.sha1(json.dumps(x, ensure_ascii=False).encode()).hexdigest()[:10]
CODER = 'You are a careful research coder. You sort items with a fixed codebook, apply it literally, and give every item exactly one code.'
WORK = dict(calc='The heart of it is working out numbers or answers from data: estimates, budgets, forecasts, reconciliations, engineering or statistical analysis.', plan='It sets out who does what, when, where or with what: schedules, rosters, routes, work plans, lesson plans, orders and purchasing plans.', judge='It weighs a case against criteria and reaches a finding or a choice: reviews, inspections, grading, diagnoses, eligibility, legal opinions, choosing a supplier.', write='The words are the product: articles, briefs, letters, guides, policies, scripts, training material, translations.', draw='The product is seen or heard: drawings, layouts, artwork, diagrams, maps, page design, models, music.', code='The product runs or is run on: programs, databases, queries, configuration, machine programs.', record='It enters, codes, checks, compiles or keeps records: forms, logs, registers, filings, ledgers, catalogs.')      # word for word as for the assignments (coders.py)
KINDS = '\n'.join(['# Codebook: the kind of work, by what the main product is', *[f'- **{a}**: {v}' for a, v in WORK.items()], '', '# The tasks', 'Each line is a task from a list of what people in an occupation do.', '{items}', '', 'Suppose that each task is done once, for one case, by somebody at a computer. Sort it by the main thing that this person then has in hand. If a line names several things, take the one that it is mostly about. Sort all {n} tasks: give each its number and one code.'])
WHERE = dict(file='The work of such a program ends in a file that can be passed on, and that somebody else can open without the program or system it was made in, or with an ordinary program of the same sort: a spreadsheet, a document, a drawing, a picture, source code, the output of an analysis.', system='One signs in to it and works on records that live inside it, and what is done stays there or goes out from there: patient records, orders, bookings, accounts, customer records, messages, tickets, calendars.', machine='It runs, steers or reads a machine or an instrument, or works on live signals.', other='It is not where the work itself is done: operating systems, protection against viruses, backup, connections, other utilities.')
SOFT = '\n'.join(['# Codebook: what becomes of the work that is done in a program', *[f'- **{a}**: {v}' for a, v in WHERE.items()], '', '# Categories of software', 'These are the categories in which a list of occupations files the programs that people in each job use, with the examples that come up most often.', '{items}', '', 'Sort all {n} categories by how people in most jobs use the programs in them: give each its number and one code.'])


def add(name, rows):
    with open(ST / f'{name}.jsonl', 'a') as o: o.write(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in rows))
def held(name): f = ST / f'{name}.jsonl'; return [json.loads(l) for l in f.read_text().splitlines() if l.strip()] if f.exists() else []
def items(n, props): return {'type': 'object', 'properties': {'items': {'type': 'array', 'minItems': n, 'maxItems': n, 'items': {'type': 'object', 'properties': {'n': {'type': 'integer'}, **props}, 'required': ['n', *props], 'additionalProperties': False}}}, 'required': ['items'], 'additionalProperties': False}
async def coded(prompt, n, props, tag, gate, system=CODER, effort='medium'):
    from runagent import run_agent
    for _ in range(4):
        r = await run_agent(prompt, system=system, effort=effort, schema=items(n, props), tag=tag, gate=gate, timeout=600)
        if r and r['ok'] and set(r['rec']['models']) <= {'claude-opus-5-6'}:
            d = {x['n']: x for x in r['structured']['items']}
            if set(d) == set(range(1, n + 1)) and len(r['structured']['items']) == n: return [d[k + 1] for k in range(n)]
    print('no answer', tag, flush=True)


async def kinds(conc):
    from runagent import Gate
    D = json.load(open(PF / 'data/onet31.json')); F = json.load(open(PF / 'data/task_sort.json')); L = [t for t in D['tasks'] if F[str(t['id'])]['cls'] == 'computer']; g = Gate(conc); have = {(r['id'], r['coder']) for r in held('kinds')}; W = sha(CODER, KINDS); J = []
    for c in (1, 2, 3):
        q = [t for t in L]; random.Random(f'typical kinds {c}').shuffle(q); J += [(c, k, b) for k in range(0, len(q), 25) if (b := [t for t in q[k:k + 25] if (t['id'], c) not in have])]
    print(len(L), 'lines,', len(J), 'sets to ask; wording', W, flush=True); done = [0]
    async def one(c, k, b):
        a = await coded(KINDS.format(n=len(b), items='\n'.join(f"{i + 1}. {D['occ'][t['occ']]['title']}: {t['text']}" for i, t in enumerate(b))), len(b), dict(work={'type': 'string', 'enum': list(WORK)}), f'typical:kinds{c}:{k}', g); done[0] += 1
        if a: add('kinds', [dict(id=t['id'], coder=c, kind=x['work'], wording=W) for t, x in zip(b, a)])
        if done[0] % 50 == 0: print(done[0], 'of', len(J), flush=True)
    await asyncio.gather(*(one(*j) for j in J))


async def software(conc):
    from runagent import Gate
    S = list(csv.DictReader(open(H / 'ext/onet31_software.csv'))); n = collections.Counter(r['category'] for r in S); ex = collections.defaultdict(collections.Counter); [ex[r['category']].__setitem__(r['example'], ex[r['category']][r['example']] + 1) for r in S]; C = sorted(n); g = Gate(conc); have = {(r['category'], r['coder']) for r in held('software')}; W = sha(CODER, SOFT)
    async def one(c):
        q = C[:]; random.Random(f'typical software {c}').shuffle(q)
        for k in range(0, len(q), 34):
            b = [x for x in q[k:k + 34] if (x, c) not in have]
            if b and (a := await coded(SOFT.format(n=len(b), items='\n'.join(f"{i + 1}. {x} ({', '.join(e for e, _ in ex[x].most_common(4))})" for i, x in enumerate(b))), len(b), dict(where={'type': 'string', 'enum': list(WHERE)}), f'typical:software{c}:{k}', g, effort='high')): add('software', [dict(category=x, coder=c, where=y['where'], wording=W) for x, y in zip(b, a)])
    await asyncio.gather(*(one(c) for c in (1, 2, 3))); print(len(C), 'categories,', len(held('software')), 'answers')


async def missing(conc):
    """with the codebook of Appendix B, word for word, two agents for each occupation, and a third one that settles what they sort differently, as in the run"""
    from runagent import run_agent, Gate
    src = (PF / 'code/classify.py').read_text(); ns = {}; exec(src[src.index('SYSTEM='):src.index('async def one')], ns); D = json.load(open(PF / 'data/onet31.json')); R = list(csv.DictReader(open(ST / 'emerging_tasks.csv', encoding='utf-8-sig'))); T = collections.defaultdict(list); [T[r['O*NET-SOC Code']].append(dict(k=i, text=r['Task'], new=r['Category'], source=r['Domain Source'])) for i, r in enumerate(R)]; g = Gate(conc); have = {(r['k'], r['coder']): r for r in held('missing')}
    async def ask(o, ts, c, body):
        for _ in range(4):
            r = await run_agent(ns['CODEBOOK'] + f"\n\n# The job\n{D['occ'][o]['title']}: {D['occ'][o]['desc']}\n\n" + body, system=ns['SYSTEM'], effort='medium' if c < 3 else 'high', schema=ns['SCHEMA'], tag=f'typical:missing{c}:{o}', gate=g, timeout=400); d = {x['n']: x for x in r['structured']['tasks']} if r and r['ok'] and set(r['rec']['models']) <= {'claude-opus-5-6'} else {}
            if set(d) == set(range(1, len(ts) + 1)): rows = [dict(k=t['k'], occ=o, coder=c, cls=d[i + 1]['class'], lacks=d[i + 1]['missing'], product=d[i + 1]['product'], new=t['new'], source=t['source'], text=t['text']) for i, t in enumerate(ts)]; add('missing', rows); [have.__setitem__((x['k'], c), x) for x in rows]; return
        print('no answer', o, c, flush=True)
    async def one(o):
        async def coder(c):
            ts = [t for t in T[o] if (t['k'], c) not in have]; random.Random(f'typical {c}{o}').shuffle(ts)
            if ts: await ask(o, ts, c, '# Task statements\n' + '\n'.join(f"{i + 1}. {t['text']}" for i, t in enumerate(ts)) + f'\n\nSort all {len(ts)} statements. Return one entry per statement, with its number.')
        await asyncio.gather(coder(1), coder(2)); ts = [t for t in T[o] if (t['k'], 3) not in have and (t['k'], 1) in have and (t['k'], 2) in have and have[t['k'], 1]['cls'] != have[t['k'], 2]['cls']]
        if ts:
            L = []
            for i, t in enumerate(ts): c = [have[t['k'], 1]['cls'], have[t['k'], 2]['cls']]; random.Random(f"{o}{t['k']}").shuffle(c); L.append(f"{i + 1}. {t['text']}\n   (one coder said {c[0]}, the other said {c[1]})")
            await ask(o, ts, 3, '# Contested statements\nTwo coders disagreed on these. Settle each one by the codebook. You may choose any class.\n' + '\n'.join(L))
    await asyncio.gather(*(one(o) for o in T)); print(len(R), 'statements,', len(held('missing')), 'answers')


ASK = '''# The job
{title}. {desc}

# The folder
- brief.md, the request
{files}

# What to do
Somebody in this job has been sent this request. Read it and look through the files, as they would before they start. Do not do the work itself. Then answer the questions below. Answer each one for itself, by what is there.

1. **parts**: How many separate things are to be handed in? Count the files, or the documents that could stand on their own where several are asked for in one file.
2. **demands**: How many requirements are stated that one could tick off once the work is there: something it must contain, a figure it must give, a format, a length, an order, a style? Count what the request says, and what the files say about how the result has to look.
3. **outside**: What does the work need that is neither in the request nor in the files?
   - nothing: it is all there, and care is enough
   - trade: what anybody trained in this job carries in their head
   - facts: particular facts that this person would have to look up, such as the text of a rule, a price, the data of a product, or what is going on in the world
4. **questions**: How many questions would a careful person have to put to whoever sent this before they could do it, because the answer changes the result and neither the request nor the files give it?
5. **conflicts**: In how many places do the request and the files contradict each other or themselves?
6. **alike**: Two experienced people do this, each alone, and both do it well. How much of what they hand in says the same?
   - nearly all, most, about half, little
7. **looks**: How much depends on how the result looks or sounds?
   - little: clean and readable is enough
   - some: it goes to people outside and has to look the part
   - a lot: the look or the sound is what is being made
8. **often**: How often does one person in this job get a piece of work of this kind and about this size?
   - every day, every week, every month, a few times a year, once a year or less
9. **usual**: Next to the pieces of this kind that come up most often in the job, is this one
   - smaller, about the same size, bigger, much bigger
10. **who**: Who would normally be given this?
   - beginner: somebody new to the job
   - experienced: somebody with some years in it
   - best: one of the few who know this best
11. **strange**: What in this request would strike somebody in this job as unlike the requests they really get? Say it in under 25 words, or leave it empty if nothing would.'''
SYSTEM = 'You know how work is really done in many occupations. You read a request and its files closely and answer questions about the request, plainly and by what is there.'
num = lambda d: {'type': 'integer', 'minimum': 0, 'description': d}; pick = lambda *x: {'type': 'string', 'enum': list(x)}
ANS = dict(parts=num('Question 1'), demands=num('Question 2'), outside=pick('nothing', 'trade', 'facts'), questions=num('Question 4'), conflicts=num('Question 5'), alike=pick('nearly all', 'most', 'about half', 'little'), looks=pick('little', 'some', 'a lot'), often=pick('every day', 'every week', 'every month', 'a few times a year', 'once a year or less'), usual=pick('smaller', 'about the same size', 'bigger', 'much bigger'), who=pick('beginner', 'experienced', 'best'), strange={'type': 'string', 'description': 'Question 11, under 25 words, or empty'})
SCHEMA = {'type': 'object', 'properties': ANS, 'required': list(ANS), 'additionalProperties': False}; CODE = sha(SYSTEM, ASK, SCHEMA)


def careful(X):
    import pandas as pd
    p = pd.read_csv(X / 'pieces.csv', low_memory=False); p = p[p.grading == 1]; g = p[(p.layer == 'gdpval') & (p.variant == 'professional')]; oc = set(g.occ); one = lambda l: p[(p.layer == l) & (p.variant == 'careful')]; return sorted(map(int, g.id)), {s: sorted(map(int, one(l)[one(l).occ.isin(oc)].id)) for s, l in (('everyday', 'everyday'), ('demanding', 'hard'))}, {s: sorted(map(int, one(l)[~one(l).occ.isin(oc)].id)) for s, l in (('everyday', 'everyday'), ('demanding', 'hard'))}
def draw(X):
    f = ST / 'sample.json'
    if f.exists(): print('the sample is there already'); return
    g, same, rest = careful(X); G = json.load(open(PF / 'code/gdpval.json')); r = random.Random('typical requests 2026-12-13'); d = same['demanding'][:]; r.shuffle(d); more = [int(x['id']) for x in G if int(x['id']) not in set(g) and len(x['ref']) in (1, 2, 3) and all(y.rsplit('.', 1)[-1].lower() in ('pdf', 'docx', 'xlsx', 'pptx', 'png', 'jpg', 'txt') for y in x['ref'])]; r.shuffle(more); e, h = rest['everyday'][:], rest['demanding'][:]; r.shuffle(e); r.shuffle(h)
    S = dict(gdp=g, everyday=same['everyday'], demanding=d[:98]) | {'gdp, to try': more[:2], 'everyday, to try': e[:3], 'demanding, to try': h[:3]}; f.write_text(json.dumps(S, indent=1)); print({k: len(v) for k, v in S.items()})


async def requests(X, trial, conc):
    from runagent import run_agent, Gate
    import pieces as P
    S = json.loads((ST / 'sample.json').read_text()); name = 'try' if trial else 'requests'; have = collections.defaultdict(dict); [have[r['set'], r['id']].__setitem__(r['judge'], r) for r in held(name)]; g = Gate(conc); un = asyncio.Semaphore(3); ahead = asyncio.Semaphore(conc); done = [0]
    W = [(s, i) for s in SETS for i in S[f'{s}, to try' if trial else s]]; W = [w for w in sorted(W, key=lambda w: hashlib.sha1(f'typical{w}'.encode()).hexdigest()) if len(have[w]) < 3]; print(len(W), 'requests; wording', CODE, flush=True)
    async def one(s, i):
        async with ahead:
            p = P.Piece(f"{s}/{i}/{'human' if s == 'gdp' else 'real'}")
            async with un:
                if not (p.base / 'a/ok').exists(): await asyncio.to_thread(p._assignment)
            N = p.came_with(); q = ASK.format(title=p.occ['title'], desc=p.occ['desc'], files='- inputs/, the files that came with it:\n' + '\n'.join(f'  {k + 1}. {x}' for k, x in enumerate(N)) if N else '- no files came with it')
            async def judge(j):
                b = ROOT / 'box' / f'typical.{s}.{i}.{j}'
                def build(): shutil.rmtree(b, ignore_errors=True); b.mkdir(parents=True); p.lay(b); return b
                for _ in range(3):
                    r = await run_agent(q, system=SYSTEM, effort='high', tools='Bash,Read,Glob,Grep', schema=SCHEMA, box=build, timeout=1500, tag=f'typical:{s}:{i}:{j}', gate=g); shutil.rmtree(b, ignore_errors=True)
                    if r and r['ok'] and set(r['rec']['models']) <= {'claude-opus-5-6'}: add(name, [dict(set=s, id=i, judge=j, wording=CODE, **r['structured'])]); return
                print('no answer', s, i, j, flush=True)
            await asyncio.gather(*(judge(j) for j in (1, 2, 3) if j not in have[s, i])); done[0] += 1
            if done[0] % 10 == 0 or trial: print(done[0], 'of', len(W), flush=True)
    async def safe(*w):
        try: await one(*w)
        except Exception as e: print('failed', w, repr(e)[:300], flush=True)
    await asyncio.gather(*(safe(*w) for w in W))


def measure(X):
    """what can be counted without an opinion: words of the request, number and formats of the files, words and filled cells in them, pictures and scans"""
    import pieces as P
    S = json.loads((ST / 'sample.json').read_text()); rows = []; words = lambda t: len(re.findall(r"\w[\w'’-]*", t)); bad = collections.Counter()
    for s in SETS:
        for i in S[s]:
            p = P.Piece(f"{s}/{i}/{'human' if s == 'gdp' else 'real'}")
            if not (p.base / 'a/ok').exists(): p._assignment()
            d = p.base / 'a/assignment'; r = dict(set=s, id=i, occ=next(k for k, o in P.OCC.items() if o is p.occ), brief=words((d / 'brief.md').read_text()), files=0, words=0, cells=0, pictures=0, scans=0, bytes=0, formats='')
            F = [f for f in sorted((d / 'inputs').rglob('*')) if f.is_file()]; r['files'] = len(F); r['bytes'] = sum(f.stat().st_size for f in F); r['formats'] = ' '.join(sorted({f.suffix.lower().lstrip('.') for f in F}))
            for f in F:
                e = f.suffix.lower()
                try:
                    if e in ('.xlsx', '.xlsm'):
                        import openpyxl
                        for w in openpyxl.load_workbook(f, read_only=True, data_only=True).worksheets: r['cells'] += sum(c is not None and str(c).strip() != '' for x in w.iter_rows(values_only=True) for c in x)
                    elif e == '.docx':
                        import docx
                        q = docx.Document(f); r['words'] += sum(words(x.text) for x in q.paragraphs) + sum(words(c.text) for t in q.tables for x in t.rows for c in x.cells)
                    elif e == '.pptx':
                        import pptx
                        r['words'] += sum(words(h.text_frame.text) for x in pptx.Presentation(f).slides for h in x.shapes if h.has_text_frame)
                    elif e == '.pdf':
                        t = subprocess.run(['pdftotext', '-q', str(f), '-'], capture_output=True, text=True, timeout=60).stdout; n = words(t); r['words'] += n; r['scans'] += int(n < 20 * max(1, t.count('\f')))
                    elif e in ('.png', '.jpg', '.jpeg', '.tif', '.tiff', '.gif', '.webp', '.bmp', '.heic'): r['pictures'] += 1
                    elif e == '.csv': r['cells'] += sum(len([c for c in x if c.strip()]) for x in csv.reader(f.open(errors='replace', newline='')))
                    elif e in ('.mp3', '.wav', '.mp4', '.mov', '.zip'): pass
                    else: r['words'] += words(f.read_text(errors='replace')[:2_000_000])
                except Exception as x: bad[e] += 1; print(s, i, f.name, repr(x)[:120], flush=True)
            rows.append(r)
    with open(ST / 'measured.csv', 'w', newline='') as o: w = csv.DictWriter(o, rows[0].keys()); w.writeheader(); w.writerows(rows)
    print(len(rows), 'requests measured; not read:', dict(bad))


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('what'); ap.add_argument('data', nargs='?'); ap.add_argument('--conc', type=int, default=8); A = ap.parse_args(); X = pathlib.Path(A.data) if A.data else None; ST.mkdir(parents=True, exist_ok=True)
    if A.what == 'draw': draw(X)
    elif A.what == 'measure': measure(X)
    elif A.what in ('try', 'requests'): asyncio.run(requests(X, A.what == 'try', A.conc))
    else: asyncio.run(dict(kinds=kinds, software=software, missing=missing)[A.what](A.conc))
