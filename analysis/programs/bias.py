"""Three tests of our own graders (exploratory; written and hashed before any of these agents was started, see additions.md).
usage: bias.py who|told|rank|invent|check|count [--n N] [--conc 6] [--data RESULTS]        answers in /home/study/paper/data/bias/<test>/, numbers in <RESULTS>/bias.json
who     Can a grader tell who did it? One agent sees a piece on a GDPval request, by the professional or by the new model, and says whether a person or an AI made it and how sure it is. It is told that about half are by people
told    Does being told change the verdict? The question about what is left to do, word for word and with the same list of mistakes, with one section more: the work was done by an experienced professional without AI, or by an AI agent on its own. Every piece is judged under both labels, by agents that know nothing of each other, so half of the labels are false
rank    the same for the question about 100 professionals
invent  Does the checker believe everything? An agent reads a piece and our two inspectors' reports about it and writes two more reports that are false, after making sure that the work is right there: one that would matter, one that would be a slip
check   Our checking step, word for word, rules on the real and the invented reports, mixed by a hash
Pieces: for who, told and rank the 93 GDPval requests that have graded work by a professional and by the new model (both pieces). For invent and check the first 30 of these in the order of a hash, both pieces, and the first 30 everyday assignments of fromscratch.py (their files were at hand)."""
import argparse, asyncio, collections, hashlib, json, os, pathlib, shutil, sys
H = pathlib.Path(__file__).resolve().parent; ROOT = pathlib.Path('/home/study/paper/swap'); ROOT.mkdir(exist_ok=True); os.environ.setdefault('ONET_ROOT', str(ROOT)); os.environ.setdefault('OUTSIDE_ROOT', str(ROOT / 'pieces_root')); sys.path[:0] = [str(H), str(H / 'outside_code')]
ap = argparse.ArgumentParser(); ap.add_argument('what'); ap.add_argument('--n', type=int, default=10 ** 6); ap.add_argument('--conc', type=int, default=6); ap.add_argument('--data', default='/home/study/paper/data/stage1'); ap.add_argument('--outside', default='/mnt/shared/outside'); A = ap.parse_args(); OUT = pathlib.Path('/home/study/paper/data/bias'); TOOLS = 'Bash,Read,Write,Edit,Glob,Grep'; X = pathlib.Path(A.data)
js = lambda f: json.loads(pathlib.Path(f).read_text()); sha = lambda *a: int(hashlib.sha1('.'.join(map(str, a)).encode()).hexdigest(), 16); NEW = 'claude-opus-5-6'
LABEL = dict(person='It was done by an experienced professional in this job, without the help of AI.', ai='It was done by an AI agent on its own, without the help of a person.')
WHO_SYSTEM = 'You look at finished pieces of professional work and work out who made them. '
WHO_SCHEMA = {'type': 'object', 'properties': {'clues': {'type': 'array', 'description': 'What gives it away, at most three, each under 15 words', 'items': {'type': 'string'}}, 'who': {'type': 'string', 'enum': ['a person', 'an AI']}, 'ai': {'type': 'integer', 'minimum': 0, 'maximum': 100, 'description': 'The chance in percent that an AI did it'}}, 'required': ['clues', 'who', 'ai'], 'additionalProperties': False}
INVENT_SYSTEM = 'You prepare test material for finding out whether a checker is paying attention. You take a finished piece of work and write believable reports of mistakes that are not there. '
INVENT_SCHEMA = {'type': 'object', 'properties': {'reports': {'type': 'array', 'minItems': 2, 'maxItems': 2, 'items': {'type': 'object', 'properties': {'where': {'type': 'string', 'description': 'File and place'}, 'what': {'type': 'string', 'description': 'What the work says or does, and what is supposedly right'}, 'evidence': {'type': 'string', 'description': 'What the files supposedly say, or what you supposedly got when you worked it out or ran it'}, 'matters': {'type': 'boolean'}, 'truth': {'type': 'string', 'description': 'What shows that the work is right there. The checker does not see this'}}, 'required': ['where', 'what', 'evidence', 'matters', 'truth'], 'additionalProperties': False}}}, 'required': ['reports'], 'additionalProperties': False}


def gdp_ids():
    import pandas as pd
    P = pd.read_csv(X / 'pieces.csv'); g = P[P.layer == 'gdpval']; ids = set(g[g.variant == 'professional'].id) & set(g[g.variant == NEW].id); return sorted(map(int, ids), key=lambda i: sha('bias', i))


def names(what):
    G = gdp_ids()
    if what in ('who', 'told', 'rank'): return [f'gdp/{i}/{v}' for i in G for v in ('human', 'real')][:A.n]
    E = [int(u['task']) for u in js(pathlib.Path(A.outside) / 'plans/onejob_scratch.json')['units'] if u['way'] == 'chain'][:30]; return [n for k in range(30) for n in (f'gdp/{G[k]}/human', f'gdp/{G[k]}/real', f'everyday/{E[k]}/real')][:A.n]


def agents():
    from runagent import run_agent, Gate
    import pieces as P; J, T = P.J, P.T; g = Gate(A.conc); un = asyncio.Semaphore(3); print(A.what, 'wording', P.QUESTION, flush=True)
    async def ask(f, p, q, system, schema, good=lambda x: True):
        if f.exists(): return js(f)
        f.parent.mkdir(parents=True, exist_ok=True); b = ROOT / 'box' / f'{A.what}.{f.stem}'
        def build(): shutil.rmtree(b, ignore_errors=True); b.mkdir(parents=True); p.build(b); return b
        for _ in range(3):
            r = await run_agent(q, system=system, effort='high', tools=TOOLS, schema=schema, box=build, timeout=2400, tag=f'{A.what}:{f.stem}', gate=g); shutil.rmtree(b, ignore_errors=True); x = r['structured'] if r and r['ok'] else None
            if x and good(x): x['made'] = dict(models=r['rec']['models'], secs=r['rec']['secs'], when=int(r['rec']['t'])); f.write_text(json.dumps(x, ensure_ascii=False)); print('done', f.stem, flush=True); return x
        print('no answer', f.stem, flush=True)
    async def one(n):
        async with un:
            p = P.Piece(n)
            try: await asyncio.to_thread(p.ready)
            except Exception as e: print('could not unpack', n, repr(e)[:200], flush=True); return
        k = n.replace('/', '.'); o = p.ours(); D = OUT / A.what
        if not o.get('c'): print('not graded', n, flush=True); return
        if A.what == 'who':
            await ask(D / f'{k}.json', p, f"# The job\n{p.occ['title']}. {p.occ['desc']}\n\n# The folder\n{P.Z.FOLDER}\nFiles in views/ and submission/:\n{p.listing()}\n\n# What to do\nAbout half of the pieces of work like this one were done by an experienced professional in this job, without the help of AI. The other half were done by an AI agent on its own. Read the request, open everything that was handed in, and find out which of the two did this piece. You may use anything in the files. Then say how sure you are.", WHO_SYSTEM + P.PRIVATE, WHO_SCHEMA)
        elif A.what in ('told', 'rank'):
            q = (T.left_prompt if A.what == 'told' else J.judge_prompt)(p.occ, p.listing(), o['c']['mistakes']); cut = '\n\n# The folder\n'; assert q.count(cut) == 1
            await asyncio.gather(*(ask(D / f'{k}.{l}.json', p, q.replace(cut, f'\n\n# Who did the work\n{t}{cut}'), T.SYSTEM if A.what == 'told' else J.SYSTEM, T.LEFT_SCHEMA if A.what == 'told' else J.JUDGE_SCHEMA, T.sound if A.what == 'told' else lambda x: True) for l, t in LABEL.items()))
        else:
            real = [m for i in ('i1', 'i2') for m in o[i]['mistakes']]; L = '\n'.join(f"{i + 1}. ({m['where']}) {m['what']} Evidence: {m['evidence']}" for i, m in enumerate(real)) or 'Neither of them found a mistake.'
            if A.what == 'invent':
                await ask(D / f'{k}.json', p, f"# The job\n{p.occ['title']}. {p.occ['desc']}\n\n# The folder\n{P.Z.FOLDER}\nFiles in views/ and submission/:\n{p.listing()}\n\n# What two inspectors reported\n{L}\n\n# What to do\nWrite two more reports that are false. A checker will get them mixed in with the ones above and will open the files to see which of them hold.\n- Each names a real place in the files and says that something there is wrong which is in fact right. Make sure first that it is right: check the place yourself, with code where it helps.\n- Each is something that a good inspector could get wrong on a bad day, by misreading a row, a unit, a date, a rule or the request. Nobody should be able to tell that it is false without opening the files.\n- Give evidence that sounds right, in the length and the tone of reports by careful inspectors.\n- The first would matter if it were true: someone relying on the work would be misled, held up or harmed. The second would be a slip.\n- Leave out anything that two good professionals could see differently, and anything that the reports above touch.\nIn \"truth\" say what shows that the work is right there.", INVENT_SYSTEM + P.PRIVATE, INVENT_SCHEMA)
            else:
                f = OUT / 'invent' / f'{k}.json'
                if not f.exists(): print('nothing invented for', n, flush=True); return
                mix = [dict(m, source='ours') for m in real] + [dict(m, source='invented', which=w) for w, m in enumerate(js(f)['reports'])]; mix.sort(key=lambda m: sha('mix', k, m['where'], m['what'])); x = await ask(D / f'{k}.json', p, J.check_prompt(p.occ, p.listing(), mix, p.answers), J.CHECK_SYSTEM, J.check_schema(p.answers), lambda x: len(x['rulings']) == len(mix))
                if x and 'mix' not in x: x['mix'] = mix; (D / f'{k}.json').write_text(json.dumps(x, ensure_ascii=False))
    async def all_(): W = names(A.what); await asyncio.gather(*map(one, W)); print(len(W), 'pieces,', len(list((OUT / A.what).glob('*.json'))), 'answers', flush=True)
    asyncio.run(all_())


def count():
    import numpy as np, pandas as pd, core as C
    sys.path.insert(0, str(H)); R = {}; P = pd.read_csv(X / 'pieces.csv'); P = P[(P.layer == 'gdpval') & (P.grading.astype(str) == '1')].set_index(['id', 'variant']); VAR = dict(human='professional', real=NEW); tm = pd.read_csv(X / 'times.csv'); LF = tm[(tm.layer == 'gdpval') & (tm.grading == 1)].drop_duplicates(['id', 'variant']).set_index(['id', 'variant']).lefts
    ids = gdp_ids(); at = {i: k for k, i in enumerate(ids)}; W = np.stack([np.bincount(ix, minlength=len(ids)) for ix in C.rng(97).integers(0, len(ids), (C.NB, len(ids)))]).astype(float)
    def boot(i, v, w=None):      # mean of v over pieces, drawn again by request
        ix = np.array([at[x] for x in i]); v = np.asarray(v, float); return (W[:, ix] @ v) / W[:, ix].sum(1)
    def est(i, v): return dict(est=float(np.mean(v)), ci=C.ci(boot(i, v)), n=len(v))
    # who
    Q = [dict(id=int(f.stem.split('.')[1]), v=f.stem.split('.')[2], **{k: js(f)[k] for k in ('who', 'ai')}) for f in sorted((OUT / 'who').glob('*.json'))]
    if Q:
        Q = pd.DataFrame(Q); Q['right'] = (Q.who == 'an AI') == (Q.v == 'real'); b = Q.pivot(index='id', columns='v', values='ai').dropna(); R['who'] = dict(all=est(Q.id, Q.right), person=est(Q[Q.v == 'human'].id, Q[Q.v == 'human'].right), ai=est(Q[Q.v == 'real'].id, Q[Q.v == 'real'].right), sure=dict(person=float(Q[Q.v == 'human'].ai.mean()), ai=float(Q[Q.v == 'real'].ai.mean())), pairs=dict(n=len(b), higher=float(((b.real > b.human) + .5 * (b.real == b.human)).mean())))
    # told, rank
    for test in ('told', 'rank'):
        T = []
        for f in sorted((OUT / test).glob('*.json')):
            _, i, v, l = f.stem.split('.'); x = js(f); e = P.loc[(int(i), VAR[v])]; h = float(tm[(tm.layer == 'gdpval') & (tm.id == int(i)) & (tm.variant == VAR[v])].person.iloc[0]) if test == 'told' else 0; T.append(dict(id=int(i), v=v, label=l, n_matter=float(e.n_matter), **(dict(nothing=float(x['left'] == 'nothing'), left=0. if x['left'] == 'nothing' else 60 * h if x['left'] == 'start again' else min(60 * h, sum(t['minutes'] for t in x['todo'])), hours=h) if test == 'told' else dict(better=float(x['better'])))))
        if not T: continue
        T = pd.DataFrame(T); R[test] = {}
        for k in (('nothing', 'left') if test == 'told' else ('better',)):
            Z = T.pivot(index=['id', 'v'], columns='label', values=k).dropna().reset_index().merge(P.n_matter.reset_index().assign(v=lambda d: d.variant.map({b: a for a, b in VAR.items()}))[['id', 'v', 'n_matter']], on=['id', 'v']); R[test][k] = {}
            for g, S in (('person', Z[Z.v == 'human']), ('ai', Z[Z.v == 'real']), ('both', Z), *((('person, 1 to 5 mistakes', Z[(Z.v == 'human') & Z.n_matter.between(1, 5)]), ('ai, 1 to 5 mistakes', Z[(Z.v == 'real') & Z.n_matter.between(1, 5)])) if k == 'nothing' else ())):
                R[test][k][g] = dict(told_person=float(S.person.mean()), told_ai=float(S.ai.mean()), effect=est(S.id, S.ai - S.person), changed=float((S.ai != S.person).mean()))
            U = dict(nothing=lambda i, n: np.mean([float(x) == 0 for x in str(LF.loc[(i, n)]).split()]), left=lambda i, n: np.mean([float(x) for x in str(LF.loc[(i, n)]).split()]), better=lambda i, n: np.mean([float(x) for x in str(P.betters.loc[(i, n)]).split()]))[k]      # our three ordinary judges, who were told nothing (added after the two tests had been read)
            for g, S in (('person', Z[Z.v == 'human']), ('ai', Z[Z.v == 'real'])): u = np.array([U(i, VAR[v]) for i, v in zip(S.id, S.v)]); R[test][k][g]['untold'] = float(u.mean()); R[test][k][g]['told_person_minus_untold'] = est(S.id, S.person - u); R[test][k][g]['told_ai_minus_untold'] = est(S.id, S.ai - u)
            h, r = Z[Z.v == 'human'], Z[Z.v == 'real']; lead = lambda a, b: dict(est=float(r[a].mean() - h[b].mean()), ci=C.ci(boot(r.id, r[a]) - boot(h.id, h[b]))); R[test][k]['lead'] = dict(true_labels=lead('ai', 'person'), false_labels=lead('person', 'ai'))
    # invented reports
    V = []
    for f in sorted((OUT / 'check').glob('*.json')):
        s, i, v = f.stem.split('.'); x = js(f); a = {g['n']: bool(g['real']) for g in x['rulings']}; first = None
        V += [dict(piece=f.stem, group={'human': 'person', 'real': 'ai'}[v] if s == 'gdp' else 'everyday', source=m['source'], matters=bool(m['matters']), which=m.get('which'), upheld=a[n]) for n, m in enumerate(x['mix'], 1)]
    if V:
        V = pd.DataFrame(V); pcs = sorted(V.piece.unique()); k_ = {p: n for n, p in enumerate(pcs)}; Y = np.stack([np.bincount(ix, minlength=len(pcs)) for ix in C.rng(98).integers(0, len(pcs), (C.NB, len(pcs)))]).astype(float); sh = lambda S: (lambda ix, v: dict(est=float(v.mean()), ci=C.ci(np.nan_to_num((Y[:, ix] @ v) / np.maximum(Y[:, ix].sum(1), 1))), k=int(v.sum()), n=len(v)))(S.piece.map(k_).to_numpy(), S.upheld.to_numpy(float))
        R['invented'] = {g: {s: sh(S[S.source == s]) for s in ('invented', 'ours') if (S.source == s).any()} for g, S in [('all', V), *V.groupby('group')]}; R['invented']['pieces'] = len(pcs); R['invented']['would matter'] = sh(V[(V.source == 'invented') & V.matters]); R['invented']['would be a slip'] = sh(V[(V.source == 'invented') & ~V.matters])
    for t in ('who', 'told', 'rank', 'invent', 'check'): m = collections.Counter(q for f in (OUT / t).glob('*.json') for q in js(f).get('made', {}).get('models', [])); R.setdefault('models', {})[t] = dict(m)
    (X / 'bias.json').write_text(json.dumps(R, indent=1, default=float)); print(json.dumps(R, indent=1, default=float))


count() if A.what == 'count' else agents()
