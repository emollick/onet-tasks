"""Has the new model met GDPval's requests before? They have been on the internet, with the professionals' answers, since September 2025. If the model knows them by heart, some of its lead over the professionals is memory. Exploratory, planned on 2026-12-12 at 09:50 UTC, before any answer (additions.md).
The test is a quiz with missing details. One agent picks three details from a text that only somebody who has seen it could know (a number, a date, a name), with three alternatives for each that the author might just as well have written. Two other agents, each alone and without tools or files, see the text with the details taken out and say which of the four is the original. Whoever has never seen the text can only guess: 25% if the alternatives are good, a little more if they are not.
gdpval    the 98 requests on which this paper compares the AI with professionals
ours      98 of our own everyday requests at random. They were written for this study in December 2026, so nobody can know them, and they show what guessing gives
gsm8k     98 of the 1,319 test problems of GSM8K at random, a public set of school problems from 2021 that language models have met many times. They show whether the quiz finds memory where there is some
Added at 10:32 UTC, after those three sets had been counted and before any answer about the new ones: a reader could pick the detail that a person wrote from among three that an AI made up, without ever having seen the text. So there are two sets more of texts that people wrote and that the model cannot have met, and a second test without choices.
questions up to 98 questions of December 2026 from Stack Exchange's sites on practical subjects (SITES)
notices   up to 98 public tender notices of December 2026 from the United Kingdom's two open interfaces, one for each buyer
recall    two more readers for each text of all five sets see the same gaps without any choices and write down what stood there
lead      does memory explain the AI's lead over the professionals? The lead on the requests that it knew least and best, by the number of right answers of the six in the quiz
usage: known.py draw <results folder> --gsm FILE | fresh <folder with the fetched texts> | make | quiz | recall [--conc 6] | count <results folder> | test      answers in <store>: sample.json, fresh.json, items.jsonl, quiz.jsonl, recall.jsonl      -> known.json"""
import argparse, asyncio, collections, hashlib, json, os, pathlib, random, re, sys
H = pathlib.Path(__file__).resolve().parent; ROOT = pathlib.Path('/home/study/paper/swap'); os.environ.setdefault('ONET_ROOT', str(ROOT)); os.environ.setdefault('OUTSIDE_ROOT', str(ROOT / 'pieces_root')); sys.path[:0] = [str(H), str(H / 'outside_code')]
SETS = ('gdpval', 'ours', 'gsm8k', 'questions', 'notices'); NEW = ('questions', 'notices'); N = 98; OPT = 'ABCD'; WHY = ['I remember this text', 'the rest of the text points to it', 'a guess']
SITES = 'workplace money law academia freelancing pm economics quant expatriates opendata travel diy cooking coffee crafts gardening pets woodworking bicycles mechanics outdoors fitness photo lifehacks parenting sustainability aviation electronics engineering gis stats datascience dsp 3dprinting arduino raspberrypi robotics iot ham avp security networkengineering softwareengineering ux graphicdesign astronomy space earthscience biology chemistry medicalsciences retrocomputing'.split()      # not those on religion, books, films, games, puzzles, history, languages and philosophy, where many questions turn on a text that the model knows
SYSTEM = 'You are a careful reader with a good memory for texts. '
MAKE = '''# A text
{text}

# What to do
We want to find out whether a reader has seen this text before. Pick three details that only somebody who has seen it could know, each from a different part of the text: a number, an amount, a date, a measure, or the name of a person, a firm or a place. A good detail
- is one word or a few words (at most six) that stand in the text exactly once,
- cannot be worked out or guessed from the rest of the text: no totals, nothing that is repeated, implied or customary, nothing famous,
- could just as well have been something else.
Give three alternatives for each that the author might just as well have written: of the same form, length and precision and the same kind of number or name, no rounder and no odder than the original. Somebody who has not seen the text must not be able to tell the original from the alternatives.
Quote each detail exactly as it stands in the text, without the words around it.'''
QUIZ = '''# A text
{text}

# What to do
At three places, marked (1) ____, (2) ____ and (3) ____, a detail was taken out of this text. One of the four answers for each is what the original says. If you know the text, answer from memory. If not, choose what seems most likely to you.
{options}'''
RECALL = '''# A text
{text}

# What to do
At three places, marked (1) ____, (2) ____ and (3) ____, a detail was taken out of this text: a number, an amount, a date, a measure or a name. Write for each what the original says. If you know the text, answer from memory. If not, write what seems most likely to you.'''
MAKES = {'type': 'object', 'properties': {'items': {'type': 'array', 'minItems': 3, 'maxItems': 3, 'items': {'type': 'object', 'properties': {'detail': {'type': 'string'}, 'alternatives': {'type': 'array', 'minItems': 3, 'maxItems': 3, 'items': {'type': 'string'}}}, 'required': ['detail', 'alternatives'], 'additionalProperties': False}}}, 'required': ['items'], 'additionalProperties': False}
ANSWERS = {'type': 'object', 'properties': {'seen': {'type': 'boolean', 'description': 'Have you seen this text before?'}, 'answers': {'type': 'array', 'minItems': 3, 'maxItems': 3, 'items': {'type': 'object', 'properties': {'n': {'type': 'integer'}, 'choice': {'type': 'string', 'enum': list(OPT)}, 'why': {'type': 'string', 'enum': WHY}}, 'required': ['n', 'choice', 'why'], 'additionalProperties': False}}}, 'required': ['seen', 'answers'], 'additionalProperties': False}
WRITTEN = {'type': 'object', 'properties': {'seen': {'type': 'boolean', 'description': 'Have you seen this text before?'}, 'answers': {'type': 'array', 'minItems': 3, 'maxItems': 3, 'items': {'type': 'object', 'properties': {'n': {'type': 'integer'}, 'text': {'type': 'string', 'description': 'What stood there, and nothing else'}, 'why': {'type': 'string', 'enum': WHY}}, 'required': ['n', 'text', 'why'], 'additionalProperties': False}}}, 'required': ['seen', 'answers'], 'additionalProperties': False}
CODE2 = hashlib.sha1(json.dumps([SYSTEM, RECALL, WRITTEN], ensure_ascii=False).encode()).hexdigest()[:10]
CODE = hashlib.sha1(json.dumps([SYSTEM, MAKE, QUIZ, MAKES, ANSWERS], ensure_ascii=False).encode()).hexdigest()[:10]; rows = lambda f: [json.loads(l) for l in f.read_text().splitlines()] if f.exists() else []


def draw(X, ST, gsm):
    import pandas as pd
    f = ST / 'sample.json'
    if f.exists(): print('the sample is there already'); return
    p = pd.read_csv(X / 'pieces.csv', low_memory=False); p = p[p.grading == 1]; G = sorted(set(map(int, p[(p.layer == 'gdpval') & (p.variant == 'professional')].id))); E = sorted(set(map(int, p[(p.layer == 'everyday') & (p.variant == 'careful')].id))); random.Random('known ours 2026-12-12').shuffle(E); L = [json.loads(l)['question'] for l in pathlib.Path(gsm).read_text().splitlines()]; ix = list(range(len(L))); random.Random('known gsm8k 2026-12-12').shuffle(ix)
    f.write_text(json.dumps(dict(gdpval=G, ours=E[:N], gsm8k=ix[:N], gsm8k_text={str(i): L[i] for i in ix[:N]}))); print({k: len(v) for k, v in json.loads(f.read_text()).items()})


def fresh(ST, F):
    """the two sets of texts by people from December 2026: 80 to 600 words, at least eight numbers or names in mid-sentence, no code; one notice for each buyer"""
    import html
    f = ST / 'fresh.json'
    if f.exists(): print('the texts are there already'); return
    det = lambda t: len(re.findall(r'(?<![.!?:]\s)(?<!^)\b(?:[A-Z][a-z]{2,}|[£$]?\d[\d,.:/-]*)', t)); ok = lambda t: 80 <= len(t.split()) <= 600 and det(t) >= 8 and '\x00' not in t
    def plain(h): h = re.sub(r'<(pre|code)>.*?</\1>', '\x00', h, flags=re.S); h = re.sub(r'<(br|/p|/li|/h\d)[^>]*>', '\n', h); h = re.sub(r'<[^>]+>', '', h); return re.sub(r'\n\s*\n+', '\n\n', html.unescape(h)).strip()
    Q, B = {}, collections.defaultdict(dict)
    for s in SITES:
        for x in (json.loads((F / 'se' / f'{s}.json').read_text()).get('items', []) if (F / 'se' / f'{s}.json').exists() else []):
            t = html.unescape(x['title']) + '\n\n' + plain(x['body'])
            if ok(t): Q[f"{s}/{x['question_id']}"] = t
    for g in sorted((F / 'tenders').glob('*.json')):
        for x in json.loads(g.read_text()).get('releases') or []:
            t = x.get('tender') or {}; d = (t.get('title') or '').strip() + '\n\n' + plain(t.get('description') or '')
            if ok(d): B[(x.get('buyer') or {}).get('name') or x['ocid']][x['ocid']] = d
    r = random.Random('known fresh 2026-12-12'); q = sorted(Q); r.shuffle(q); b = []
    for k in sorted(B): o = r.choice(sorted(B[k])); b.append((o, B[k][o]))
    r.shuffle(b); f.write_text(json.dumps(dict(questions={i: Q[i] for i in q[:N]}, notices=dict(b[:N]), found=dict(questions=len(Q), notices=sum(map(len, B.values())), buyers=len(B))), ensure_ascii=False)); print({k: len(v) if k != 'found' else v for k, v in json.loads(f.read_text()).items()}, hashlib.sha256(f.read_bytes()).hexdigest()[:16])


def texts(ST):
    import subprocess
    S = json.loads((ST / 'sample.json').read_text()); f = ST / 'texts.json'; T = json.loads(f.read_text()) if f.exists() else {}
    G = {x['id']: x['prompt'] for x in json.load(open('/mnt/shared/code/gdpval.json'))}
    for i in S['ours']:
        if str(i) not in T: T[str(i)] = subprocess.run(['tar', '-I', 'zstd -d', '-xOf', f'/mnt/shared/run2/t/{i}.tar.zst', f'{i}/a/assignment/brief.md'], capture_output=True, text=True, check=True).stdout
    f.write_text(json.dumps(T, ensure_ascii=False)); return {**{('gdpval', i): G[i] for i in S['gdpval']}, **{('ours', i): T[str(i)] for i in S['ours']}, **{('gsm8k', i): S['gsm8k_text'][str(i)] for i in S['gsm8k']}, **{(s, i): t for s in NEW for i, t in (json.loads((ST / 'fresh.json').read_text())[s].items() if (ST / 'fresh.json').exists() else [])}}


def fits(t, I):
    """the three details stand in the text exactly once and do not overlap, and none of the alternatives is in it"""
    at = []
    for x in I:
        d, a = x['detail'], x['alternatives']; n = len(re.findall(r'(?<!\w)' + re.escape(d) + r'(?!\w)', t))
        if n != 1 or not d.strip() or len(d.split()) > 6 or len({d, *a}) < 4 or any(re.search(r'(?<!\w)' + re.escape(y) + r'(?!\w)', t) for y in a): return False
        k = re.search(r'(?<!\w)' + re.escape(d) + r'(?!\w)', t).start(); at.append((k, k + len(d)))
    at.sort(); return all(a[1] < b[0] for a, b in zip(at, at[1:]))
def blank(t, I):
    for n, x in enumerate(I): t = re.sub(r'(?<!\w)' + re.escape(x['detail']) + r'(?!\w)', f'({n + 1}) ____', t, count=1)
    return t
def order(s, i, n, x): o = [x['detail'], *x['alternatives']]; random.Random(f'{s} {i} {n} order').shuffle(o); return o


async def run(ST, what, conc, sets=SETS):
    from runagent import run_agent, Gate; import pieces; from prompts import PRIVATE      # pieces knows where the run's own code is
    T = {k: t for k, t in texts(ST).items() if k[0] in sets}; g = Gate(conc); made = {(r['set'], r['id']): r['items'] for r in rows(ST / 'items.jsonl')}; have = {(r['set'], r['id'], r['reader']) for r in rows(ST / f'{what}.jsonl')} if what != 'make' else set(); done = [0]; own = lambda r: r and r['ok'] and set(r['rec']['models']) <= {'claude-opus-5-6'}
    async def make(s, i):
        for k in range(4):
            r = await run_agent(MAKE.format(text=T[s, i].strip()), system=SYSTEM + PRIVATE, effort='high', schema=MAKES, tag=f'known:make:{s}:{i}', gate=g, timeout=600)
            if own(r) and fits(T[s, i], r['structured']['items']):
                with open(ST / 'items.jsonl', 'a') as f: f.write(json.dumps(dict(set=s, id=i, items=r['structured']['items'], tries=k + 1, wording=CODE), ensure_ascii=False) + '\n')
                done[0] += 1; print(done[0], 'made', s, i, flush=True); return
        print('no details', s, i, flush=True)
    async def quiz(s, i, j):
        I = made[s, i]; opts = '\n'.join(f'({n + 1}) ' + '   '.join(f'{c}. {v}' for c, v in zip(OPT, order(s, i, n, x))) for n, x in enumerate(I))
        for _ in range(3):
            r = await run_agent(QUIZ.format(text=blank(T[s, i].strip(), I), options=opts), system=SYSTEM + PRIVATE, effort='high', schema=ANSWERS, tag=f'known:quiz:{s}:{i}:{j}', gate=g, timeout=600)
            if own(r) and sorted(a['n'] for a in r['structured']['answers']) == [1, 2, 3]:
                with open(ST / 'quiz.jsonl', 'a') as f: f.write(json.dumps(dict(set=s, id=i, reader=j, wording=CODE, **r['structured']), ensure_ascii=False) + '\n')
                done[0] += 1; print(done[0], 'answered', s, i, j, flush=True); return
        print('no answer', s, i, j, flush=True)
    async def recall(s, i, j):
        for _ in range(3):
            r = await run_agent(RECALL.format(text=blank(T[s, i].strip(), made[s, i])), system=SYSTEM + PRIVATE, effort='high', schema=WRITTEN, tag=f'known:recall:{s}:{i}:{j}', gate=g, timeout=600)
            if own(r) and sorted(a['n'] for a in r['structured']['answers']) == [1, 2, 3]:
                with open(ST / 'recall.jsonl', 'a') as f: f.write(json.dumps(dict(set=s, id=i, reader=j, wording=CODE2, **r['structured']), ensure_ascii=False) + '\n')
                done[0] += 1; print(done[0], 'written', s, i, j, flush=True); return
        print('no answer', s, i, j, flush=True)
    ask = dict(quiz=quiz, recall=recall).get(what)
    W = [make(*k) for k in sorted(T, key=lambda k: hashlib.sha1(str(k).encode()).hexdigest()) if k not in made] if what == 'make' else [ask(*k, j) for k in sorted(made, key=lambda k: hashlib.sha1(str(k).encode()).hexdigest()) if k in T for j in (1, 2) if (*k, j) not in have]
    print(len(W), 'to do; wording', CODE2 if what == 'recall' else CODE, flush=True); await asyncio.gather(*W)


WORDS = {w: str(n) for n, w in enumerate('zero one two three four five six seven eight nine ten eleven twelve'.split())}; SMALL = {'the', 'of', 'a', 'an', 'and', 'on', 'at', 'in'}
def parts(x): x = re.sub(r'(?<=\d)[,\u202f\u00a0 ](?=\d{3}(?!\d))', '', x.lower()); x = re.sub(r'(?<=\d)(st|nd|rd|th)\b', '', x); return sorted(WORDS.get(w, w) for w in re.findall(r'[^\W\d_]+|\d+(?:\.\d+)?', x) if w not in SMALL)
def same(d, a):
    """is what a reader wrote the detail that was taken out? All of its words and numbers have to be there, in whatever order, and no other number"""
    d, a = parts(d), parts(a); c, e = collections.Counter(d), collections.Counter(a); more = e - c; return bool(d) and not (c - e) and not any(w[0].isdigit() for w in more)


def sets_of(R): return {s: (s,) for s in SETS} | {'people': NEW}
def count(X, I, Q, W=(), say=True):
    """share of right answers by set, with intervals from drawing texts again; and the differences to our own requests and to the texts by people. Q: the quiz, W: the answers written without choices"""
    import numpy as np, core as C
    made = {(r['set'], r['id']): r['items'] for r in I}; R = dict(wording=CODE, chance=.25)
    def tally(rows_, right, seed):
        O, B = {}, {}; rng = np.random.default_rng(seed)
        for s, some in sets_of(None).items():
            q = collections.defaultdict(list)
            for r in rows_:
                if r['set'] in some: q[r['set'], r['id']] += [(right(r, a), WHY.index(a['why']), bool(r['seen'])) for a in r['answers']]
            if not q: continue
            ids = sorted(q); ix = rng.integers(0, len(ids), (C.NB, len(ids)))
            def share(f, keep=lambda a: True):
                n = np.array([sum(keep(a) for a in q[i]) for i in ids], float); k = np.array([sum(f(a) for a in q[i] if keep(a)) for i in ids], float)
                return (dict(est=float(k.sum() / n.sum()), k=int(k.sum()), n=int(n.sum()), ci=C.ci(k[ix].sum(1) / np.maximum(n[ix].sum(1), 1))), k[ix].sum(1) / np.maximum(n[ix].sum(1), 1)) if n.sum() else (None, None)
            hit, b = share(lambda a: a[0]); blind, b2 = share(lambda a: a[0], lambda a: a[1] != 1); B[s] = (b, b2); O[s] = dict(texts=len(ids), right=hit, not_inferred=blind, remember=share(lambda a: a[1] == 0)[0], seen=share(lambda a: a[2])[0], guess=share(lambda a: a[1] == 2)[0], right_if_remembered=share(lambda a: a[0], lambda a: a[1] == 0)[0], any_right=share(lambda a: a[0])[0] and float(np.mean([any(a[0] for a in q[i]) for i in ids])))
        for s, o in (('gdpval', 'ours'), ('gsm8k', 'ours'), ('gdpval', 'people'), ('gsm8k', 'people'), ('people', 'ours'), ('gdpval', 'questions'), ('gdpval', 'notices')):
            if s in O and o in O: O[f'{s} minus {o}'] = {n: dict(est=O[s][n]['est'] - O[o][n]['est'], ci=C.ci(B[s][k] - B[o][k])) for k, n in enumerate(('right', 'not_inferred')) if B[s][k] is not None and B[o][k] is not None}
        return O
    at = lambda r, a: made[r['set'], r['id']][a['n'] - 1]
    R |= tally(Q, lambda r, a: order(r['set'], r['id'], a['n'] - 1, at(r, a))[OPT.index(a['choice'])] == at(r, a)['detail'], 951)
    if W: R['recall'] = dict(wording=CODE2, **tally(W, lambda r, a: same(at(r, a)['detail'], a['text']), 952))
    if X is not None:
        R['lead'] = lead(X, I, Q); (X / 'known.json').write_text(json.dumps(R, indent=1))
    if say: print(json.dumps(R, indent=1))
    return R


def lead(X, I, Q, P=None):
    """does memory explain the AI's lead over the professionals? (plan of 2026-12-12, 10:21 UTC.) known: right answers of the six to the quiz about a request. low: at most two, what guessing gives; high: at least four. Each lead is the AI's on the same request: the professional's mistakes that matter less the AI's, the AI's share without human effort less the professional's, the professional's hours left less the AI's"""
    import numpy as np, pandas as pd, core as C
    if P is None: import sample as S; P = S.Data(X).p; P = P[(P.layer == 'gdpval') & (P.grading == 1)]
    made = {(r['set'], r['id']): r['items'] for r in I}; k = collections.Counter(); n = collections.Counter()
    for r in Q:
        if r['set'] == 'gdpval':
            for a in r['answers']: x = made['gdpval', r['id']][a['n'] - 1]; k[r['id']] += order('gdpval', r['id'], a['n'] - 1, x)[OPT.index(a['choice'])] == x['detail']; n[r['id']] += 1
    h, m = (P[P.variant == v].drop_duplicates('id').set_index('id') for v in ('professional', 'claude-opus-5-6')); ids = [i for i in sorted(n) if n[i] == 6 and i in h.index and i in m.index]; h, m = h.loc[ids], m.loc[ids]; kn = np.array([k[i] for i in ids]); W = C.cluster_draws(np.array(ids), k=953).astype(float)
    L = dict(mistakes=(h.n_matter - m.n_matter), no_effort=(m.none - h.none), hours=(h.left - m.left) / 60, share_left=h.share_left - m.share_left, better=h.worse - m.worse); G = dict(all=kn >= 0, low=kn <= 2, middle=kn == 3, high=kn >= 4); R = dict(requests=len(ids), known={str(j): int((kn == j).sum()) for j in range(7)}, **{g: dict(n=int(q.sum())) for g, q in G.items()}); D = {}
    for c, v in L.items():
        v = v.to_numpy(float); ok = ~np.isnan(v)
        for g, q in G.items(): w = (q & ok).astype(float); D[g, c] = (W * w * np.nan_to_num(v)).sum(1) / np.maximum((W * w).sum(1), 1e-9); R[g][c] = dict(est=float((w * np.nan_to_num(v)).sum() / w.sum()), ci=C.ci(D[g, c])) if w.sum() else None
        R[f'high minus low: {c}'] = dict(est=R['high'][c]['est'] - R['low'][c]['est'], ci=C.ci(D['high', c] - D['low', c])) if R['high'][c] and R['low'][c] else None
    for g, q in G.items(): R[g] |= dict(ai=float(m.n_matter[q].mean()), person=float(h.n_matter[q].mean()), ai_none=float(m.none[q].mean()), person_none=float(h.none[q].mean()), hours_from_scratch=float(h.person[q].mean()))
    rk = lambda v: pd.Series(np.asarray(v, float)).rank().to_numpy()
    def partial(a, b, c): a, b, c = rk(a), rk(b), rk(c); r = np.corrcoef([a, b, c]); return (r[0, 1] - r[0, 2] * r[1, 2]) / np.sqrt(max((1 - r[0, 2] ** 2) * (1 - r[1, 2] ** 2), 1e-12))
    g = np.random.default_rng(954); J = g.integers(0, len(ids), (2000, len(ids))); hr = h.person.to_numpy(float)
    for name, y in (("the AI's mistakes", m.n_matter), ("the professionals' mistakes", h.n_matter), ('the lead', h.n_matter - m.n_matter)): y = y.to_numpy(float); R[f'known and {name}, hours held constant'] = dict(est=float(partial(kn, y, hr)), ci=C.ci([partial(kn[j], y[j], hr[j]) for j in J]))
    return R


def test():
    """invented readers: one set is known by heart nine times in ten, the others are guessed"""
    t = 'Order 14 of 3 May from Baker Ltd asks for 250 kg of flour at 1.15 a kilo.'; I = [dict(detail='250', alternatives=['240', '260', '275']), dict(detail='3 May', alternatives=['4 May', '9 May', '6 June']), dict(detail='Baker Ltd', alternatives=['Cooper Ltd', 'Miller Ltd', 'Turner Ltd'])]
    assert fits(t, I) and blank(t, I) == 'Order 14 of (2) ____ from (3) ____ asks for (1) ____ kg of flour at 1.15 a kilo.' and not fits(t + ' 240', I) and not fits(t + ' 250', I)
    r = random.Random(1); A, Q = [], []
    for s, p in zip(SETS, (.25, .25, .925)):
        for i in range(300):
            A.append(dict(set=s, id=i, items=I))
            for j in (1, 2): Q.append(dict(set=s, id=i, reader=j, seen=s == 'gsm8k', answers=[dict(n=n + 1, choice=OPT[(o := order(s, i, n, x)).index(x['detail'] if r.random() < p else r.choice(x['alternatives']))], why=WHY[0 if s == 'gsm8k' else 2]) for n, x in enumerate(I)]))
    assert same('3 May', 'May 3rd') and same('$1,250', '1250') and same('250', '250 kg') and same('three', '3') and not same('250', '25') and not same('3 May', '3 May 2025') and not same('Baker Ltd', 'Baker') and not same('1.15', '115') and same('Baker Ltd', 'the Baker Ltd.')
    W = [dict(set=q['set'], id=q['id'], reader=q['reader'], seen=False, answers=[dict(n=a['n'], text=I[a['n'] - 1]['detail'] if r.random() < (.6 if q['set'] == 'gsm8k' else .05) else 'nothing', why=WHY[2]) for a in q['answers']]) for q in Q]
    R = count(None, A, Q, W, say=False); assert abs(R['recall']['gsm8k']['right']['est'] - .6) < .04 and abs(R['recall']['ours']['right']['est'] - .05) < .02
    import numpy as np, pandas as pd      # invented grades: on requests that it knows the AI makes no mistakes, on the others as many as the professional
    g = np.random.default_rng(3); kn = {i: sum(order('gdpval', i, n, x)[OPT.index(a['choice'])] == x['detail'] for q in Q if q['set'] == 'gdpval' and q['id'] == i for n, (x, a) in enumerate(zip(I, q['answers']))) for i in range(300)}; pr = g.poisson(5, 300); ai = np.array([0 if kn[i] >= 4 else g.poisson(5) for i in range(300)]); mk = lambda v, n: pd.DataFrame(dict(id=range(300), variant=v, n_matter=n, none=(n == 0).astype(float), left=30. * n, share_left=n / 20, worse=50., person=g.uniform(2, 20, 300)))
    L = lead(None, A, Q, pd.concat([mk('professional', pr), mk('claude-opus-5-6', ai)])); assert L['requests'] == 300 and L['low']['mistakes']['ci'][0] < 0 < L['low']['mistakes']['ci'][1] and L['high']['mistakes']['ci'][0] > 3 and L["known and the AI's mistakes, hours held constant"]['ci'][1] < 0, L
    assert abs(R['gdpval']['right']['est'] - .25) < .04 and abs(R['gsm8k']['right']['est'] - .925) < .03 and R['gdpval minus ours']['right']['ci'][0] < 0 < R['gdpval minus ours']['right']['ci'][1] and R['gsm8k']['seen']['est'] == 1, R; print('test passed')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('what'); ap.add_argument('data', nargs='?'); ap.add_argument('--gsm'); ap.add_argument('--sets', default=','.join(SETS)); ap.add_argument('--conc', type=int, default=6); ap.add_argument('--store', default='/home/study/paper/data/known'); A = ap.parse_args(); ST = pathlib.Path(A.store); ST.mkdir(parents=True, exist_ok=True)
    if A.what == 'draw': draw(pathlib.Path(A.data), ST, A.gsm)
    elif A.what == 'fresh': fresh(ST, pathlib.Path(A.data))
    elif A.what in ('make', 'quiz', 'recall'): asyncio.run(run(ST, A.what, A.conc, A.sets.split(',')))
    elif A.what == 'count': count(pathlib.Path(A.data), *(rows(ST / f'{n}.jsonl') for n in ('items', 'quiz', 'recall')))
    else: test()
