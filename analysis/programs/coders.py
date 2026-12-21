"""Three small coding jobs, done by agents that have no tools and are not told what the paper expects. usage: coders.py reading|planted|kinds|fill|gdpkinds <data dir> [--conc 6] [--coder A|B]
reading   each mistake that matters in GDPval work by professionals and by the new model, mixed and unlabeled: an error, or a different reading of the request? (additions 02:57, point 3)   -> reading_<coder>.csv
planted   which of the mistakes planted in sabotaged work did the checker confirm? (plan, section 6)                                                                                      -> planted.csv
kinds     kind of work for one finished assignment in ten, coded a second time and with the O*NET statement in view (additions 04:06)                                                      -> kinds_second.csv"""
import argparse, asyncio, csv, hashlib, json, os, pathlib, random, sys
os.environ.setdefault('ONET_ROOT', '/home/study/paper/coders'); H = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(H)); from runagent import run_agent, Gate
ap = argparse.ArgumentParser(); ap.add_argument('what'); ap.add_argument('data'); ap.add_argument('--conc', type=int, default=6); ap.add_argument('--coder', default='A'); ap.add_argument('--show', action='store_true'); A = ap.parse_args(); X = pathlib.Path(A.data); P = pathlib.Path('/mnt/shared'); g = Gate(A.conc)
SYS = 'You are a careful research coder. You apply a codebook literally and give every item exactly one code.'
def schema(n, field, kind): return {'type': 'object', 'properties': {'items': {'type': 'array', 'items': {'type': 'object', 'properties': {'n': {'type': 'integer'}, field: kind}, 'required': ['n', field], 'additionalProperties': False}}}, 'required': ['items'], 'additionalProperties': False}
async def ask(prompt, n, field, kind, tag):
    for _ in range(3):
        r = await run_agent(prompt, system=SYS, model='claude-opus-5-6', effort='high', schema=schema(n, field, kind), tag=tag, gate=g, timeout=600)
        if r and r['ok']:
            d = {x['n']: x[field] for x in r['structured']['items']}
            if set(d) >= set(range(1, n + 1)): return [d[k + 1] for k in range(n)]
    print('no answer', tag, flush=True)
def save(name, head, rows):
    with open(X / name, 'w', newline='') as f: w = csv.writer(f); w.writerow(head); w.writerows(rows)
    print(name, len(rows), 'rows')


READ = '''# The request
Someone who works as "{occ}" was sent this request, together with files that you do not have.

<request>
{req}
</request>

# Points raised against finished work
Several people did this work, each alone. Graders raised the points below against one or another of them. You are not told whose work a point is about.

{items}

# Codebook
- **reading**: a different reading of the request. The request leaves open what the point demands, and a competent person in this occupation could defend the work as it is.
- **error**: an error of fact, calculation, omission or form. On any fair reading of the request the work is wrong, incomplete or broken here.

Code all {n} points. Ask only whether the request, fairly read, settles the point. Whether the point is important does not matter.'''
async def reading():
    G = {int(x['id']): x for x in json.load(open(P / 'code/gdpval.json'))}; M = {}
    for r in csv.DictReader(open(X / 'mistakes.csv')):
        if r['layer'] == 'gdpval' and r['grading'] == '1' and r['matters'] == '1' and r['variant'] in ('professional', 'claude-opus-5-6'): M.setdefault(int(r['id']), []).append(r)
    async def one(i, L):
        L = L[:]; random.Random(f'{A.coder}{i}').shuffle(L); p = READ.format(occ=G[i]['occ'], req=G[i]['prompt'], items='\n'.join(f'{k + 1}. {r["what"]}' for k, r in enumerate(L)), n=len(L)); a = await ask(p, len(L), 'code', {'type': 'string', 'enum': ['reading', 'error']}, f'reading{A.coder}{i}'); return [[i, r['variant'], r['n'], r['kind'], c] for r, c in zip(L, a or [''] * len(L))]
    save(f'reading_{A.coder}.csv', ['id', 'variant', 'n', 'kind', 'code'], sorted(sum(await asyncio.gather(*[one(i, L) for i, L in sorted(M.items())]), []), key=lambda r: (r[0], r[1], int(r[2]))))


PLANT = '''# Changes made on purpose
Someone took a finished piece of work and planted {m} mistakes in it:

{planted}

# Mistakes that a checker confirmed
A checker who did not know this confirmed these mistakes in the changed work:

{found}

For each of the {m} planted mistakes give the number of the confirmed mistake that is about it, or 0 if none is. A confirmed mistake is about it if it describes the same fault, in other words or as part of a broader point. If several do, give the one that describes it best.'''
async def planted():
    L = [(f.stem, json.loads(f.read_text())) for f in sorted((pathlib.Path(os.environ.get('PAPER_LOCAL', '/home/study/paperdata')) / 'planted').glob('*.json'))]; L = [(n, d) for n, d in L if isinstance(d.get('found'), list)]
    async def one(n, d):
        pl = d['planted'] if isinstance(d['planted'], list) else d['planted'].get('planted') or list(d['planted'].values())[0]; layer, i = n.split('_'); fo = d['found']; txt = lambda x: f"{x.get('where', '')}: {x.get('what', '')}" if isinstance(x, dict) else str(x)
        a = await ask(PLANT.format(m=len(pl), planted='\n'.join(f'{k + 1}. {txt(x)}' for k, x in enumerate(pl)), found='\n'.join(f'{k + 1}. {m[0]}' for k, m in enumerate(fo)) or '(none)'), len(pl), 'about', {'type': 'integer', 'minimum': 0, 'maximum': len(fo)}, f'planted{n}') if fo else [0] * len(pl)
        return [[i, layer, k + 1, (x.get('severity') if isinstance(x, dict) else '') or '', int(c > 0), int(c > 0 and bool(fo[c - 1][1])), c] for k, (x, c) in enumerate(zip(pl, a))] if a else []
    save('planted.csv', ['id', 'layer', 'k', 'size', 'found', 'found_matters', 'about'], sum(await asyncio.gather(*[one(n, d) for n, d in L]), []))


WORK = dict(calc='The heart of it is working out numbers or answers from data: estimates, budgets, forecasts, reconciliations, engineering or statistical analysis.', plan='It sets out who does what, when, where or with what: schedules, rosters, routes, work plans, lesson plans, orders and purchasing plans.', judge='It weighs a case against criteria and reaches a finding or a choice: reviews, inspections, grading, diagnoses, eligibility, legal opinions, choosing a supplier.', write='The words are the product: articles, briefs, letters, guides, policies, scripts, training material, translations.', draw='The product is seen or heard: drawings, layouts, artwork, diagrams, maps, page design, models, music.', code='The product runs or is run on: programs, databases, queries, configuration, machine programs.', record='It enters, codes, checks, compiles or keeps records: forms, logs, registers, filings, ledgers, catalogs.')
async def kinds():
    D = json.load(open(P / 'data/onet31.json')); T = {int(t['id']): t for t in D['tasks']}; L = [r for r in csv.DictReader(open(X / 'cards.csv')) if int(hashlib.sha1(f"paper{r['id']}".encode()).hexdigest(), 16) % 10 == 0]; random.Random(7).shuffle(L); B = [L[k:k + 15] for k in range(0, len(L), 15)]
    async def one(k, b):
        p = '\n'.join(['# Codebook: the kind of work, by what the main product is', *[f'- **{a}**: {v}' for a, v in WORK.items()], '', '# The pieces of work', *[f"{n + 1}. Occupation: {D['occ'][r['occ']]['title']}. Task: {T[int(r['id'])]['text']} Assignment: {r['title']}. {r['summary']} Handed in: {r['deliverable']}." for n, r in enumerate(b)], '', f'Sort all {len(b)} pieces: give each its number and one code. Sort by the assignment. The task statement is there for context.']); a = await ask(p, len(b), 'work', {'type': 'string', 'enum': list(WORK)}, f'kinds{k}'); return [[r['id'], r['layer'], c] for r, c in zip(b, a or [])]
    save('kinds_second.csv', ['id', 'layer', 'kind'], sum(await asyncio.gather(*[one(k, b) for k, b in enumerate(B)]), []))


async def fill():
    """finished tasks that the run's kinds2.py has not sorted yet, with its wording, its batches of 20 and its effort -> kinds_extra.json (kinds_csv.py prefers the run's own code)"""
    R = {(r['id'], r['layer']): r for r in csv.DictReader(open(X / 'cards.csv'))}; L = [R[str(i), l] for i, l in json.load(open(X / 'kinds_missing.json')) if (str(i), l) in R]; random.Random(5).shuffle(L); B = [L[k:k + 20] for k in range(0, len(L), 20)]; f = X / 'kinds_extra.json'; O = json.loads(f.read_text()) if f.exists() else {}
    sys_ = 'You are a careful research coder. You sort items with a fixed codebook, apply it literally, and give every item exactly one code.'
    async def one(k, b):
        p = '\n'.join(['# Codebook: the kind of work, by what the main product is', *[f'- **{a}**: {v}' for a, v in WORK.items()], '', '# The pieces of work', *[f"{n + 1}. {r['title']}. {r['summary']} Handed in: {r['deliverable']}." for n, r in enumerate(b)], '', f'Sort all {len(b)} pieces: give each its number and one code.'])
        for _ in range(3):
            r = await run_agent(p, system=sys_, model='claude-opus-5-6', effort='medium', schema=schema(len(b), 'work', {'type': 'string', 'enum': list(WORK)}), tag=f'fill{k}', gate=g, timeout=600); d = {x['n']: x['work'] for x in r['structured']['items']} if r and r['ok'] else {}
            if set(d) >= set(range(1, len(b) + 1)): O.update({('e' if c['layer'] == 'everyday' else 'h') + c['id']: d[n + 1] for n, c in enumerate(b)}); f.write_text(json.dumps(O)); return
    await asyncio.gather(*[one(k, b) for k, b in enumerate(B)]); print(len(L), 'without a code;', len(O), 'codes in kinds_extra.json')


async def gdpkinds():
    """the GDPval requests sorted with the codebook of our own assignments, from the request and the description of what is handed in (additions 06:42) -> gdpkinds_<coder>.csv"""
    G = {int(x['id']): x for x in json.load(open(P / 'code/gdpval.json'))}; D = {}
    for r in csv.DictReader(open(X / 'pieces.csv')):
        if r['layer'] == 'gdpval' and r['variant'] == 'professional' and r['grading'] == '1': D[int(r['id'])] = r['deliverable']
    L = sorted(D); random.Random(f'gdpkinds{A.coder}').shuffle(L); B = [L[k:k + 10] for k in range(0, len(L), 10)]
    async def one(k, b):
        p = '\n'.join(['# Codebook: the kind of work, by what the main product is', *[f'- **{a}**: {v}' for a, v in WORK.items()], '', '# The pieces of work', *[f"## {n + 1}\nOccupation: {G[i]['occ']}\nRequest:\n{G[i]['prompt'][:3000]}\nHanded in: {D[i]}\n" for n, i in enumerate(b)], '', f'Sort all {len(b)} pieces: give each its number and one code.']); a = await ask(p, len(b), 'work', {'type': 'string', 'enum': list(WORK)}, f'gdpkinds{A.coder}{k}'); return [[i, 'gdpval', c] for i, c in zip(b, a or [])]
    save(f'gdpkinds_{A.coder}.csv', ['id', 'layer', 'kind'], sorted(sum(await asyncio.gather(*[one(k, b) for k, b in enumerate(B)]), [])))


asyncio.run(dict(reading=reading, planted=planted, kinds=kinds, fill=fill, gdpkinds=gdpkinds)[A.what]())
