"""The covering note, hidden from our graders: which of GDPval's requests want something said in the reply, and what do the grades of the AI's work become if the graders see the note there?
The fault was found in the run on 2026-12-11 at about 12:20 UTC. The worker agents are told that their last message is read as the covering note, the graders never see it (since 02:11, because professionals' work has none), and where a request wants something said in the reply, they called it missing.
usage: note.py ask|grade|count [--conc 6] [--data RESULTS]        answers in /home/study/paper/data/note/
ask     the question of code/message.py, word for word, about GDPval's requests: one reader sees the requests only, eight at a time, no work and no grade, and says whether something is to be said in the message (yes), may be said there (maybe) or not (no). Asked three times, the majority counts (no majority: maybe)
grade   the AI's pieces (the new model and the two older ones) on the requests with yes or maybe, graded again from the inspectors on with the note in the folder as message.md, the same way as the run does it for our own assignments (code/regrade.py)
count   -> <RESULTS>/note.json (as fixed in the entry of 12:57, written before any new grade was read)
        asked   how many requests want something said in the reply, or leave it open, in each layer
        check   150 random everyday tasks whose request is a "no", graded once without and once with the note: the mean difference in each measure, with and without
        fixed   the pieces graded again because of their request: how many, and each measure before and after
        in_note how much of the work that was graded with its message has a confirmed mistake in the message itself
        all     each layer as a whole before and after, with the sample that the paper uses (none_ci, since 2026-12-12 08:25: an interval for the share that needs no human effort, from a bootstrap over occupations, for GDPval over requests)
        with_message   the share of our own pieces whose grades in use were given with the message (since 2026-12-12 08:25)"""
import argparse, ast, asyncio, collections, csv, json, os, pathlib, re, shutil, sys
H = pathlib.Path(__file__).resolve().parent; ROOT = pathlib.Path('/home/study/paper/swap'); os.environ.setdefault('ONET_ROOT', str(ROOT)); os.environ.setdefault('OUTSIDE_ROOT', str(ROOT / 'pieces_root')); sys.path[:0] = [str(H), str(H / 'outside_code')]
ap = argparse.ArgumentParser(); ap.add_argument('what'); ap.add_argument('--conc', type=int, default=6); ap.add_argument('--data', default='/home/study/paper/data/stage1'); A = ap.parse_args(); OUT = pathlib.Path('/home/study/paper/data/note'); OUT.mkdir(parents=True, exist_ok=True); X = pathlib.Path(A.data); js = lambda f: json.loads(pathlib.Path(f).read_text())
NAME = dict(real='claude-opus-5-6', op45='claude-opus-4-5', op47='claude-opus-4-7'); TOOLS = 'Bash,Read,Write,Edit,Glob,Grep'


def wording():
    """the prompts of message.py and the one line of regrade.py, read from the source so that nothing else of those programs runs"""
    import prompts; env = dict(PRIVATE=prompts.PRIVATE, N=8)
    for n in ast.parse(pathlib.Path('/mnt/shared/code/message.py').read_text()).body:
        if (isinstance(n, ast.Assign) and n.targets[0].id in ('ASK_SYSTEM', 'ASK_SCHEMA')) or (isinstance(n, ast.FunctionDef) and n.name == 'ask_prompt'): exec(compile(ast.Module([n], []), 'message.py', 'exec'), env)
    for n in ast.parse(pathlib.Path('/mnt/shared/code/regrade.py').read_text()).body:
        if isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', '') == 'LINE': env['LINE'] = ast.literal_eval(n.value)
    return env


def requests():
    import pandas as pd; P = pd.read_csv(X / 'pieces.csv'); ids = sorted(set(P[(P.layer == 'gdpval') & (P.variant == 'professional')].id.astype(int))); return ids


async def ask():
    from runagent import run_agent, Gate
    import pieces as P; w = wording(); g = Gate(A.conc); ids = requests(); B = {i: (ROOT / 'pieces_root/pieces/gdp' / str(i) / 'a/assignment/brief.md') for i in ids}
    for i in ids:
        if not B[i].exists(): await asyncio.to_thread(P.Piece(f'gdp/{i}/human').ready)
    async def one(k, L):
        f = OUT / f'ask{k}.{L[0]}.json'
        if f.exists(): return
        for _ in range(3):
            r = await run_agent(w['ask_prompt']([B[i].read_text() for i in L]), system=w['ASK_SYSTEM'], effort='medium', tools='', schema=w['ASK_SCHEMA'], timeout=600, tag=f'ask:{k}:{L[0]}', gate=g); x = r['structured'] if r and r['ok'] else None
            if x and [y['n'] for y in x['requests']] == list(range(1, len(L) + 1)): f.write_text(json.dumps([dict(id=i, message=y['message'], quote=y['quote'], models=r['rec']['models']) for i, y in zip(L, x['requests'])], ensure_ascii=False)); return
        print('no answer', k, L[0])
    W = [(k, ids[a:a + 8]) for k in range(3) for a in range(0, len(ids), 8)]; await asyncio.gather(*(one(*q) for q in W)); V = collections.defaultdict(list); [V[y['id']].append(y) for f in sorted(OUT.glob('ask*.json')) for y in js(f)]
    def vote(y): c = collections.Counter(a['message'] for a in y).most_common(); return c[0][0] if c[0][1] > 1 else 'maybe'
    R = {i: dict(message=vote(V[i]), votes=[a['message'] for a in V[i]], quote=next((a['quote'] for a in V[i] if a['quote']), '')) for i in ids}; (OUT / 'asked.json').write_text(json.dumps(R, indent=1, ensure_ascii=False)); print(collections.Counter(r['message'] for r in R.values()), collections.Counter(m for y in V.values() for a in y for m in a['models']))
    for i, r in R.items():
        if r['message'] != 'no' or len(set(r['votes'])) > 1: print(i, r['message'], r['votes'], '|', r['quote'][:200])



async def grade():
    """grade3 of code/run2.py for one piece, with the note in the folder and the line that says what it is"""
    from runagent import run_agent, Gate
    import pieces as P; J, T = P.J, P.T; line = wording()['LINE']; g = Gate(A.conc); un = asyncio.Semaphore(3)
    for m in (J, T): assert m.FOLDER.endswith('check something.'); m.FOLDER += line
    R = js(OUT / 'asked.json'); W = [(i, v) for i, r in R.items() if r['message'] != 'no' for v in NAME]
    async def one(i, v):
        async with un:
            p = P.Piece(f'gdp/{i}/{v}')
            try: await asyncio.to_thread(p.ready)
            except RuntimeError as e: print('no work', i, v, flush=True); return
        note = p.dir / 'sub/note.md'
        if not p.ours().get('c') or not note.exists(): print('not graded before, or no note', i, v, flush=True); return
        q = OUT / 'g3' / i / v; q.mkdir(parents=True, exist_ok=True); (q / 'clean').write_text('graded with the message that came back with the files (message.md)'); occ, li, answers = p.occ, p.listing(), p.answers
        async def agent(n, prompt, system, schema, fits=lambda x, last: True):
            f = q / f'{n}.json'; b = ROOT / 'box' / f'note.{i}.{v}.{n}'
            if f.exists(): return js(f)
            def build(): shutil.rmtree(b, ignore_errors=True); b.mkdir(parents=True); p.build(b); shutil.copy(note, b / 'message.md'); return b
            for k in range(3):
                r = await run_agent(prompt, system=system, effort='high', tools=TOOLS, schema=schema, box=build, timeout=2400, tag=f'note:{n}:{v}:{i}', gate=g, retries=4); shutil.rmtree(b, ignore_errors=True)
                if r and r['ok'] and fits(r['structured'], k == 2): x = dict(r['structured'], secs=round(r['secs']), out=r['rec']['out'], models=r['rec']['models']); f.write_text(json.dumps(x, ensure_ascii=False)); return x
        I = await asyncio.gather(*(agent(f'i{k + 1}', J.inspect_prompt(occ, li), J.INSPECT_SYSTEM, J.INSPECT_SCHEMA) for k in range(2)))
        if not all(I): print('no inspection', i, v, flush=True); return
        L = [m for x in I for m in x['mistakes']]
        def fits(x, last):
            a = {y['n']: y for y in reversed(x['rulings'])}; b = {y['n']: y for y in reversed(x.get('answers', []))}; x['rulings'] = [a[k] for k in sorted(a) if 0 < k <= len(L)]
            if answers: x['answers'] = [b[k] for k in sorted(b) if 0 < k <= len(answers)]
            return len(x['rulings']) == len(L) and (not answers or len(x['answers']) == len(answers) or last)
        c = await agent('c', J.check_prompt(occ, li, L, answers), J.CHECK_SYSTEM, J.check_schema(answers), fits)
        if not c: print('no check', i, v, flush=True); return
        done = all(await asyncio.gather(*(agent(f'j{k + 1}', J.judge_prompt(occ, li, c['mistakes']), J.SYSTEM, J.JUDGE_SCHEMA) for k in range(3)), *(agent(f't{k + 1}', T.left_prompt(occ, li, c['mistakes']), T.SYSTEM, T.LEFT_SCHEMA, T.sound) for k in range(3)))); print('done' if done else 'not complete', i, v, flush=True)
    await asyncio.gather(*(one(*w) for w in W)); print(len(W), 'pieces asked for', flush=True)


IN_NOTE = re.compile(r'^(?:In )?(?:the |its )?(?:cover(?:ing)? )?message\b(?! (?:and|to|for|on|in) )', re.I)      # a confirmed mistake whose sentence begins with the message lies in the message (the graders' folder has it as message.md; "the note" is mostly something else, a note on a drawing for instance)
MEAS = dict(n_mistakes='mistakes of any weight', n_matter='mistakes that matter', matter='a piece with one', none='no human effort needed', said='nothing left by the judges\' word alone', left='minutes left', better='of 100 professionals, would do better', missing='mistakes that matter of the type missing')


def count():
    import numpy as np, pandas as pd, tarfile, core as C, load as L, sample as S
    k = ['id', 'layer', 'variant', 'grading']; p = pd.read_csv(X / 'pieces.csv', low_memory=False); t = pd.read_csv(X / 'times.csv').drop_duplicates(k); m = pd.read_csv(X / 'mistakes.csv', low_memory=False); p = p.merge(t[k + ['person', 'left', 'none', 'hours3']], on=k, how='left'); strict = lambda q: q.assign(said=q.none, none=q.none * (q.n_matter == 0) if S.strict(X) else q.none); p = strict(p)      # since 2026-12-12 a piece with a confirmed mistake that matters always needs human effort (sample.strict)
    p = p.merge(m[(m.matters == 1) & (m.kind == 'missing')].groupby(k).size().rename('missing').reset_index(), on=k, how='left'); p['missing'] = p.missing.fillna(0); R = dict(asked={}, fixed={}, all={}); G = pathlib.Path(os.environ.get('REGRADE', '/mnt/shared/regrade'))
    def both(a, b, occ, seed):
        """a with, b without the note: the same pieces in the same order"""
        W = C.cluster_draws(occ, k=seed).astype(float); o = dict(n=len(a), occupations=int(len(set(occ))))
        for y in MEAS: x, z = a[y].to_numpy(float), b[y].to_numpy(float); o[y] = {'with': float(np.mean(x)), 'without': float(np.mean(z)), 'change': float(np.mean(x - z)), 'ci': C.ci(C.wmean(x - z, W)), 'more': int((x > z).sum()), 'fewer': int((x < z).sum())}
        h = a.person.to_numpy(float) * 60; s = lambda q, w: 1 - (w * q.left.to_numpy(float)).sum(-1) / (w * h).sum(-1); one = np.ones(len(a)); o['saved'] = {'with': float(s(a, one)), 'without': float(s(b, one)), 'change': float(s(a, one) - s(b, one)), 'ci': C.ci(s(a, W) - s(b, W))}; return o
    # ---- requests
    for layer, f in (('everyday', G / 'everyday/why.json'), ('hard', G / 'demanding/why.json'), ('gdpval', OUT / 'asked.json')):
        ids = set(p[(p.layer == layer) & (p.variant == ('professional' if layer == 'gdpval' else 'careful')) & (p.grading == 1)].id.astype(int)); a = L.ASK.get(layer) or {}      # the reader's answers about our own requests are in ask_everyday.jsonl and ask_demanding.jsonl
        if a or f.exists(): w = [a.get(i, 'not asked') for i in ids] if a else [v if isinstance(v, str) else v['message'] for v in js(f).values()]; n = len(ids); R['asked'][layer] = dict(yes=w.count('yes'), maybe=w.count('maybe'), n=n, yes_share=w.count('yes') / n, maybe_share=w.count('maybe') / n, share=(w.count('yes') + w.count('maybe')) / n)
    # ---- the random check
    CHECK = 'note_check' if 'REGRADE' not in os.environ else 'note_check_test'
    if (G / 'check/s').exists():
        L.local(G / 'check/s', L.LOCAL / CHECK); f0, m0 = S.first_grades(p), S.first_grades(m, p); E = f0[(f0.layer == 'everyday') & (f0.variant == 'careful') & (f0.grading == 1)].drop_duplicates('id').set_index('id'); rows = []; odd = []; texts = []
        for f in sorted((L.LOCAL / CHECK).glob('*.tar')):
            r = L.rec(f); i = r['id']
            if not r.get('msg') or i not in E.index or not r.get('time') or any('claude-opus-5-6' not in q for q in r.get('models') or []): odd.append(i); continue
            e = E.loc[i]; rows.append(dict(L.row(i, 'everyday', 'careful', 1, r, dict(occ=e.occ)), **L.clock(r['time'], [float(x) for x in str(e.hours3).split()]), missing=sum(bool(q[1]) and q[2] == 'missing' for q in r['mistakes']), in_note=sum(bool(IN_NOTE.match(q[0])) for q in r['mistakes']), in_note_matter=sum(bool(q[1]) and bool(IN_NOTE.match(q[0])) for q in r['mistakes']))); texts += [[i, int(bool(q[1])), q[2], int(bool(IN_NOTE.match(q[0]))), q[0]] for q in r['mistakes']]
        if rows: a = strict(pd.DataFrame(rows)); R['check'] = dict(both(a, E.loc[a.id], a.occ.to_numpy(), 101), drawn=len(js(G / 'check/sample.json')), left_out=odd)
        if rows:
            c = R['check']; f = m0[(m0.layer == 'everyday') & (m0.variant == 'careful') & (m0.grading == 1) & m0.id.isin(a.id)]; f = f[f.what.map(lambda q: bool(IN_NOTE.match(str(q))))]; n0, n1 = len(f) / len(a), int((f.matters == 1).sum()) / len(a)      # the same rule for the grading without the message
            c['in_note'] = dict(matter=float(a.in_note_matter.mean()), all=float(a.in_note.mean()), matter_before=n1, all_before=n0, share_matter=float((a.in_note_matter.mean() - n1) / c['n_matter']['change']) if c['n_matter']['change'] > 0 else None, share_all=float((a.in_note.mean() - n0) / c['n_mistakes']['change']) if c['n_mistakes']['change'] > 0 else None, pieces=float((a.in_note > 0).mean()), pieces_matter=float((a.in_note_matter > 0).mean()))
            with open(X / 'note_texts.csv', 'w', newline='') as f: csv.writer(f).writerows([('id', 'matters', 'kind', 'in_note', 'what'), *texts])
    # ---- mistakes in the messages, over all the work that was graded with its message
    if 'msg' in p:
        for name, layer, variant in (('everyday', 'everyday', 'careful'), ('hard', 'hard', 'careful'), *((v, 'gdpval', v) for v in NAME.values())):      # the work on GDPval's requests, too, since all of it was graded again with the message (12 December)
            q = p[(p.layer == layer) & (p.variant == variant) & (p.grading == 1)]; R.setdefault('with_message', {}).update({name: float((q.msg == 1).mean())} if len(q) else {}); q = q[q.msg == 1]; f = m[(m.layer == layer) & (m.variant == variant) & (m.grading == 1) & m.id.isin(q.id)]; w = f[f.what.map(lambda y: bool(IN_NOTE.match(str(y))))]
            if len(q): R.setdefault('in_note', {})[name] = dict(n=len(q), pieces=float(q.id.isin(w.id).mean()), pieces_matter=float(q.id.isin(w[w.matters == 1].id).mean()), per_piece=len(w) / len(q), per_piece_matter=float((w.matters == 1).sum()) / len(q), share=len(w) / max(len(f), 1), share_matter=float((w.matters == 1).sum()) / max(int((f.matters == 1).sum()), 1))
    # ---- what was graded again because of its request
    new, old = (p[p.grading == g].drop_duplicates(k[:3]) for g in (1, 3)); has = set(map(tuple, new[k[:3]].to_numpy())); old = old[[tuple(x) in has for x in old[k[:3]].to_numpy()]]; j = [tuple(x) for x in old[k[:3]].to_numpy()]      # not the hurried and sabotaged versions, which keep their one grading
    if j:
        a, b = new.set_index(k[:3]).loc[j].reset_index(), old.reset_index(drop=True); ok = (a.left.notna() & b.left.notna()).to_numpy(); R['no_time'] = int((~ok).sum())
        for n, w in (('everyday', b.layer == 'everyday'), ('hard', b.layer == 'hard'), *((v, (b.layer == 'gdpval') & (b.variant == v)) for v in NAME.values())):
            w = w.to_numpy() & ok
            if w.sum() > 1: R['fixed'][n] = both(a[w], b[w], b.occ[w].to_numpy(), 102)
    for n, d in (('after', S.Data(X)), ('before', S.Data(X, first=True))):
        for layer, e in (('everyday', d.E), ('hard', d.Q), *((v, d.G[v]) for v in (S.PEOPLE, *NAME.values()))):
            if len(e): e = e[e.left.notna()]; R['all'].setdefault(layer, {})[n] = dict(n=len(e), n_matter=float(e.n_matter.mean()), matter=float(e.matter.mean()), clean=float(1 - e.matter.mean()), none=float(e.none.mean()), none_ci=C.share(e.none.to_numpy(float), np.asarray(e.occ if layer in ('everyday', 'hard') else e.id if 'id' in e else e.index), k=103)[0]['ci'], said=float(e.said.mean()), left=float(e.left.mean()), saved=float(1 - e.left.sum() / (e.person.sum() * 60)), better=float(e.worse.mean()), better_median=float(e.worse.median()))
    (X / 'note.json').write_text(json.dumps(R, indent=1, default=float)); f = lambda y, v: f"{MEAS.get(y, y)}: {v['without']:.3g} -> {v['with']:.3g} ({v['change']:+.3g} [{v['ci'][0]:.3g}, {v['ci'][1]:.3g}])"; print(json.dumps(R['asked'])); print('mistakes in the note itself, per piece of the check:', R.get('check', {}).get('in_note'))
    for n, o in ([('check', R['check'])] if 'check' in R else []) + list(R['fixed'].items()): print(n, o['n'], '|', ' | '.join(f(y, o[y]) for y in (*MEAS, 'saved')))
    for n, o in R['all'].items(): print(n, {y: (round(o['before'][y], 4), round(o['after'][y], 4)) for y in ('n', 'n_matter', 'clean', 'none', 'saved', 'better_median')})


if __name__ == '__main__': count() if A.what == 'count' else asyncio.run(dict(ask=ask, grade=grade)[A.what]())
