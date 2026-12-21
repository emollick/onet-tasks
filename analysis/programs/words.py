"""How much does the share of work that needs no human effort depend on the words in which the checker is asked what matters? (exploratory, thought of on 2026-12-12 at 13:01 UTC; the plan is in additions.md)
Since 05:35 UTC that day a piece needs no human effort only if our checker confirmed no mistake that matters, so the main measure hangs on one sentence of the checker's instructions. Here new agents of the same model go through the mistakes that were confirmed, with the work open, and say of each whether it matters, in one of three wordings:
same   the checker's own sentence. What changes here is what asking again changes, outside of the checking
other  other words that are meant to say the same
hold   a stricter test of the mistake: does the work have to wait until it has been put right?
Each agent sees one piece and one wording. The mistakes come in an order drawn by lot and without the checker's mark.
usage: words.py ask <results folder> [--conc 18] [--wording same,other,hold] [--only 3]      -> data/words/answers.jsonl
       words.py count <results folder>                                                       -> words.json
The pieces are drawn by a hash from the tables in the folder at the first call (data/words/sample.json) and stay the same: 300 everyday and 150 demanding ones, and on GDPval's requests all those by the new model and by professionals for the same requests. A piece without a confirmed mistake needs no question."""
import argparse, asyncio, collections, fcntl, hashlib, json, os, pathlib, shutil, sys, pandas as pd
H = pathlib.Path(__file__).resolve().parent; ROOT = pathlib.Path('/home/study/paper/swap'); os.environ.setdefault('ONET_ROOT', str(ROOT)); os.environ.setdefault('OUTSIDE_ROOT', str(ROOT / 'pieces_root')); sys.path[:0] = [str(H), str(H / 'outside_code')]
ap = argparse.ArgumentParser(); ap.add_argument('what'); ap.add_argument('data'); ap.add_argument('--conc', type=int, default=6); ap.add_argument('--wording', default='same,other,hold'); ap.add_argument('--only', type=int); ap.add_argument('--store', default='/home/study/paper/data/words'); A = ap.parse_args(); X = pathlib.Path(A.data); ST = pathlib.Path(A.store); ST.mkdir(parents=True, exist_ok=True)
K = ['id', 'layer', 'variant', 'grading']; ML, PEOPLE = 'claude-opus-5-6', 'professional'; sha = lambda *a: hashlib.sha1('|'.join(map(str, a)).encode()).hexdigest(); SIZE = dict(everyday=300, hard=150)
SYSTEM = 'You settle how much the mistakes in finished pieces of professional work matter. They have been checked and confirmed, so the question is not whether they are real. '
ASK = dict(same=('matters', 'whether it matters: true if someone relying on the work would be misled, held up or harmed by it, false for a slip that would do no harm'),
    other=('serious', 'whether it is serious: true if it would cost somebody who uses the work time, money, trust or safety, false if nobody would be any worse off for it'),
    hold=('wait', 'whether the work has to wait for it: true if the work should not be used before this has been put right, false if the work can be used as it is and this can be put right later or never'))
PROMPT = '''# The job
{title}. {desc}

# The folder
{folder}
Files in views/ and submission/:
{listing}

# Mistakes that were confirmed in this work
{lst}

# What to do
Read the request, open what was handed in, and find {place}. Then say for {each} {words}. Do not change anything. Leave out other faults, even if you see some.'''
LINE = '\n- message.md, the message that came back with the files. It went to the person who asked and is part of what was handed in. Where it says output/, it means the folder submission/.'      # as in the run, for work that was graded with its message
CODE = hashlib.sha1(json.dumps([SYSTEM, ASK, PROMPT], ensure_ascii=False).encode()).hexdigest()[:10]
F = ST / 'answers.jsonl'; rows = lambda: [json.loads(x) for x in F.read_text().splitlines() if x.strip()] if F.exists() else []


def sample():
    """the pieces, with their confirmed mistakes as they were when the sample was drawn"""
    f = ST / 'sample.json'
    if f.exists(): return json.loads(f.read_text())
    p = pd.read_csv(X / 'pieces.csv', low_memory=False).merge(pd.read_csv(X / 'times.csv').drop_duplicates(K)[K + ['none']], on=K); p = p[p.grading == 1]; m = pd.read_csv(X / 'mistakes.csv', low_memory=False, keep_default_na=False); m = m[m.grading.astype(int) == 1]; M = {k: list(zip(g.what, g.matters.astype(int))) for k, g in m.groupby(['id', 'layer', 'variant'])}; L = []
    for layer, n in SIZE.items(): q = p[(p.layer == layer) & (p.variant == 'careful')]; L += sorted(q.itertuples(), key=lambda r: sha('words', layer, int(r.id)))[:n]
    q = p[p.layer == 'gdpval']; both = set(q[q.variant == ML].id) & set(q[q.variant == PEOPLE].id); L += [r for r in q.itertuples() if r.id in both and r.variant in (ML, PEOPLE)]
    S = [dict(id=int(r.id), layer=r.layer, variant=r.variant, occ=r.occ, said=int(r.none), msg=int(r.msg == 1), mistakes=[list(x) for x in M.get((r.id, r.layer, r.variant), [])]) for r in L]; assert all(sum(b for _, b in s['mistakes']) == int(r.n_matter) for s, r in zip(S, L)); f.write_text(json.dumps(S, ensure_ascii=False)); return S


class Held:
    """the pictures of a piece, which programs that run side by side share: the last one that needs them deletes them (as in danger.py)"""
    def __init__(s, name): d = ROOT / 'locks'; d.mkdir(exist_ok=True); s.f = open(d / name, 'w'); fcntl.flock(s.f, fcntl.LOCK_SH)
    def free(s, p):
        try: fcntl.flock(s.f, fcntl.LOCK_EX | fcntl.LOCK_NB); shutil.rmtree(p.dir / 'views', ignore_errors=True)
        except OSError: pass
        s.f.close()


async def ask():
    import pieces as Pc      # first, because it finds prompts.py
    from runagent import Gate, run_agent; from prompts import PRIVATE; W = A.wording.split(','); S = [s for s in sample() if s['mistakes']]; have = {(r['layer'], r['id'], r['variant'], r['wording']) for r in rows() if r['code'] == CODE}; todo = {i: [w for w in W if (s['layer'], s['id'], s['variant'], w) not in have] for i, s in enumerate(S)}; L = [i for i in sorted(todo, key=lambda i: sha('order', S[i]['layer'], S[i]['id'], S[i]['variant'])) if todo[i]][:A.only]
    print(len(L), 'pieces,', sum(len(todo[i]) for i in L), 'questions; wording', CODE, flush=True); g, un, ahead, done = Gate(A.conc), asyncio.Semaphore(3), asyncio.Semaphore(A.conc // 2 + 5), [0]
    async def one(i):
        s = S[i]; l, n, v = s['layer'], s['id'], s['variant']
        async with ahead:
            async with un:
                p = Pc.Piece(f"{dict(everyday='everyday', hard='demanding', gdpval='gdp')[l]}/{n}/{'human' if v == PEOPLE else 'real'}"); held = await asyncio.to_thread(Held, f'{l}.{n}.{v}')
                try: await asyncio.to_thread(p.ready)
                except Exception as e: print('could not unpack', l, n, v, repr(e)[:200], flush=True); held.free(p); return
            async def judge(w):
                q = sorted(range(len(s['mistakes'])), key=lambda k: sha('lot', w, l, n, v, k)); t = '\n'.join(f"{a + 1}. {s['mistakes'][k][0]}" for a, k in enumerate(q)); field, words = ASK[w]; b = ROOT / 'box' / f'words.{l}.{n}.{v}.{w}'; m = len(q)
                def build():
                    shutil.rmtree(b, ignore_errors=True); b.mkdir(parents=True); p.build(b)
                    if s['msg'] and (p.dir / 'sub/note.md').exists(): shutil.copy(p.dir / 'sub/note.md', b / 'message.md')
                    return b
                schema = {'type': 'object', 'properties': {'items': {'type': 'array', 'minItems': m, 'maxItems': m, 'items': {'type': 'object', 'properties': {'n': {'type': 'integer'}, field: {'type': 'boolean'}, 'why': {'type': 'string', 'description': 'One plain sentence under 20 words'}}, 'required': ['n', field, 'why'], 'additionalProperties': False}}}, 'required': ['items'], 'additionalProperties': False}
                prompt = PROMPT.format(title=p.occ['title'], desc=p.occ['desc'], folder=Pc.Z.FOLDER + (LINE if s['msg'] else ''), listing=p.listing(), lst=t, place='the place' if m == 1 else 'the places', each='this mistake' if m == 1 else 'each of them', words=words)
                for _ in range(3):
                    r = await run_agent(prompt, system=SYSTEM + PRIVATE, effort='high', tools='Bash,Read,Write,Edit,Glob,Grep', schema=schema, box=build, timeout=2400, tag=f'words:{w}:{l}:{n}:{v}', gate=g); shutil.rmtree(b, ignore_errors=True)
                    if r and r['ok'] and set(r['rec']['models']) <= {ML} and sorted(x['n'] for x in r['structured']['items']) == list(range(1, m + 1)):
                        a = {x['n']: x for x in r['structured']['items']}; z = [None] * m; y = [''] * m
                        for c, k in enumerate(q): z[k] = int(a[c + 1][field]); y[k] = a[c + 1]['why']
                        with open(F, 'a') as f: f.write(json.dumps(dict(layer=l, id=n, variant=v, wording=w, yes=z, why=y, secs=round(r['secs']), code=CODE), ensure_ascii=False) + '\n')
                        return
                print('no answer', l, n, v, w, flush=True)
            try: await asyncio.gather(*map(judge, todo[i])); done[0] += 1; print(done[0], 'of', len(L), 'pieces', flush=True)
            finally: held.free(p)
    async def alone(i):
        try: await one(i)
        except Exception as e: print('failed', S[i]['layer'], S[i]['id'], S[i]['variant'], repr(e)[:300], flush=True)
    await asyncio.gather(*map(alone, L)); print(len(rows()), 'answers', flush=True)


def count():
    """Written before any answer had been read. Intervals come from drawing occupations (GDPval: requests) again, as everywhere in the paper"""
    import core as C, numpy as np; from scipy.stats import beta
    S = sample(); V = {(r['layer'], r['id'], r['variant'], r['wording']): r['yes'] for r in rows() if r['code'] == CODE}; NAME = {('everyday', 'careful'): 'everyday', ('hard', 'careful'): 'demanding', ('gdpval', PEOPLE): 'professional', ('gdpval', ML): 'new'}; R = dict(code=CODE, groups={}); D = []
    for s in S:
        y = {w: ([] if not s['mistakes'] else V.get((s['layer'], s['id'], s['variant'], w))) for w in ASK}; D.append(dict(group=NAME[s['layer'], s['variant']], unit=s['occ'] if s['layer'] != 'gdpval' else s['id'], id=s['id'], said=s['said'], asked=bool(s['mistakes']), complete=all(x is not None for x in y.values()), ours=[b for _, b in s['mistakes']], **y))
    d = pd.DataFrame(D); R['drawn'] = len(d); R['before_message'] = float(np.mean([not x['msg'] for x in S if x['layer'] == 'everyday'])); R['missing'] = int((~d.complete).sum()); d = d[d.complete].reset_index(drop=True); R['questions'] = len(ASK) * int(d.asked.sum()); G = ('ours', *ASK)
    for w in G: d['n_' + w] = d[w].map(sum); d['free_' + w] = d.said * (d['n_' + w] == 0)
    d['n_any'] = d.ours.map(len); d['free_any'] = d.said * (d.n_any == 0)      # not a single confirmed mistake, however small
    def edge(e, x):      # with fewer than ten pieces on one side drawing again says too little (nothing at all at 0 of 93): the exact binomial interval, as in neutral.py
        k, n = int(x.sum()), len(x); return e if min(k, n - k) >= 10 else e | dict(ci=[0. if k == 0 else float(beta.ppf(.025, k, n - k + 1)), 1. if k == n else float(beta.ppf(.975, k + 1, n - k))])
    def one(q, seed):
        W = C.cluster_draws(q.unit.to_numpy(), k=seed).astype(float); est = lambda x: dict(est=float(np.mean(x)), ci=C.ci(C.wmean(np.asarray(x, float), W))); o = dict(pieces=len(q), asked=int(q.asked.sum()), mistakes=int(q.n_any.sum()), said=float(q.said.mean()), free={w: edge(est(q['free_' + w]), q['free_' + w]) for w in (*G, 'any')}, matter={w: est(q['n_' + w]) for w in (*G, 'any')})
        o['change'] = {f'{a} minus {b}': est(q['free_' + a] - q['free_' + b]) for a, b in (('same', 'ours'), ('other', 'same'), ('hold', 'same'), ('other', 'ours'), ('hold', 'ours'))}; f = {w: np.array(sum(q[w], [])) for w in G}; o['agree'] = {f'{a} and {b}': dict(same=float((f[a] == f[b]).mean()), kappa=float(C.kappa(f[a], f[b]))) for a, b in (('ours', 'same'), ('same', 'other'), ('same', 'hold'), ('ours', 'other'), ('ours', 'hold'))}; o['yes'] = {w: float(f[w].mean()) for w in G}; o['stricter'] = dict(same_not_other=int(((f['same'] == 1) & (f['other'] == 0)).sum()), other_not_same=int(((f['same'] == 0) & (f['other'] == 1)).sum()), same_not_hold=int(((f['same'] == 1) & (f['hold'] == 0)).sum()), hold_not_same=int(((f['same'] == 0) & (f['hold'] == 1)).sum())); return o
    for k, n in enumerate(('everyday', 'demanding', 'professional', 'new')): R['groups'][n] = one(d[d.group == n], 301 + k)
    a, b = (d[d.group == n].set_index('id') for n in ('new', 'professional')); ids = sorted(set(a.index) & set(b.index)); W = C.cluster_draws(np.array(ids), k=305).astype(float); dif = lambda c: (lambda x: dict(est=float(x.mean()), ci=C.ci(C.wmean(x, W))))((a.loc[ids, c] - b.loc[ids, c]).to_numpy(float)); R['lead'] = dict(requests=len(ids), free={w: dif('free_' + w) for w in (*G, 'any')}, fewer={w: {k: (-v if k == 'est' else [-v[1], -v[0]]) for k, v in dif('n_' + w).items()} for w in (*G, 'any')})
    (X / 'words.json').write_text(json.dumps(R, indent=1)); pc = lambda v: f"{100 * v['est']:.1f} ({100 * v['ci'][0]:.1f} to {100 * v['ci'][1]:.1f})"; print('drawn', R['drawn'], 'missing', R['missing'])
    for n, o in R['groups'].items(): print(n, o['pieces'], 'pieces |', ' | '.join(f"{w}: free {pc(v)}, {o['matter'][w]['est']:.2f} a piece" for w, v in o['free'].items()), '\n   ', {k: pc(v) for k, v in o['change'].items()}, '\n   ', {k: (round(v['same'], 3), round(v['kappa'], 2)) for k, v in o['agree'].items()}, o['stricter'])
    print('lead of the new model', {w: pc(v) for w, v in R['lead']['free'].items()}, {w: round(v['est'], 2) for w, v in R['lead']['fewer'].items()})


if __name__ == '__main__': count() if A.what == 'count' else asyncio.run(ask())
