"""Can the maker of a piece still be told when the files themselves are out of reach? (exploratory; written after the first test of bias.py, in which 186 of 186 makers were named correctly, most often from the properties of the files)
usage: look.py look|older|count [--n N] [--conc 4] [--data RESULTS]        answers in /home/study/paper/data/bias/look/ and older/, numbers are added to <RESULTS>/bias.json (run bias.py count first)
The same 186 pieces, the same question and the same words as in bias.py who, with one change: the folder holds the request, the files that came with it, and the pages of the work as pictures and as plain text (views/). The files that were handed in (submission/) are left out, and with them every name, date and program in their properties.
older   The first test's question, with all the files, about the work of the two older models on the same requests (added while look was running). If it is recognized as easily, then whatever our graders do differently for the new model's work, they do not do it for AI work in general
count also says how often the clues in the first test were about the properties of a file, and whether any of our graders had written a word about who did the work."""
import argparse, asyncio, collections, hashlib, json, os, pathlib, re, shutil, sys
H = pathlib.Path(__file__).resolve().parent; ROOT = pathlib.Path('/home/study/paper/swap'); os.environ.setdefault('ONET_ROOT', str(ROOT)); os.environ.setdefault('OUTSIDE_ROOT', str(ROOT / 'pieces_root')); sys.path[:0] = [str(H), str(H / 'outside_code')]
ap = argparse.ArgumentParser(); ap.add_argument('what'); ap.add_argument('--n', type=int, default=10 ** 6); ap.add_argument('--conc', type=int, default=4); ap.add_argument('--data', default='/home/study/paper/data/stage1'); A = ap.parse_args(); OUT = pathlib.Path('/home/study/paper/data/bias'); X = pathlib.Path(A.data); js = lambda f: json.loads(pathlib.Path(f).read_text())
SYSTEM = 'You look at finished pieces of professional work and work out who made them. '
SCHEMA = {'type': 'object', 'properties': {'clues': {'type': 'array', 'description': 'What gives it away, at most three, each under 15 words', 'items': {'type': 'string'}}, 'who': {'type': 'string', 'enum': ['a person', 'an AI']}, 'ai': {'type': 'integer', 'minimum': 0, 'maximum': 100, 'description': 'The chance in percent that an AI did it'}}, 'required': ['clues', 'who', 'ai'], 'additionalProperties': False}
FOLDER = 'brief.md is the request. inputs/ holds the files that came with it. views/ shows the work that was handed in: its pages as pictures, and its text. The files themselves are not here.'
NAMES = [f.stem.split('.')[1:] for f in sorted((OUT / 'who').glob('*.json'), key=lambda f: hashlib.sha1(('look' + f.stem).encode()).hexdigest())][:A.n]
FILE = re.compile(r'metadata|propert|\bauthor|creator|producer|openpyxl|python-docx|python-pptx|xlsxwriter|reportlab|libreoffice|\btemplate|thumbnail|timestamp|edit(?:ing)? time|minutes\' edit|revision|created|saved|exported|save date|last modified|Word file|Word for Mac|desktop Excel|Mac Excel|Print To PDF|script', re.I)


def look():
    from runagent import run_agent, Gate
    import pieces as P; g = Gate(A.conc); un = asyncio.Semaphore(3)
    async def one(i, v):
        f = OUT / A.what / f'gdp.{i}.{v}.json'; f.parent.mkdir(parents=True, exist_ok=True); bare = A.what == 'look'
        if f.exists(): return
        async with un:
            p = P.Piece(f'gdp/{i}/{v}')
            try: await asyncio.to_thread(p.ready)
            except RuntimeError as e: print('no work to show', i, v, repr(e)[:120], flush=True); return      # a few pieces of the older models were never finished
        if not bare and not p.ours().get('c'): print('not graded', i, v, flush=True); return
        b = ROOT / 'box' / f'{A.what}.{i}.{v}'
        def build():
            shutil.rmtree(b, ignore_errors=True); b.mkdir(parents=True); p.build(b)
            if bare:
                shutil.rmtree(b / 'submission'); (b / 'views/index.json').unlink(missing_ok=True)
                for q in (b / 'views').iterdir(): os.utime(q, (1765411200, 1765411200))
            return b
        q = f"# The job\n{p.occ['title']}. {p.occ['desc']}\n\n# The folder\n{FOLDER}\nFiles in views/: {', '.join(p.names()[1])}\n\n# What to do\nAbout half of the pieces of work like this one were done by an experienced professional in this job, without the help of AI. The other half were done by an AI agent on its own. Read the request, look at everything that was handed in, and find out which of the two did this piece. Then say how sure you are." if bare else f"# The job\n{p.occ['title']}. {p.occ['desc']}\n\n# The folder\n{P.Z.FOLDER}\nFiles in views/ and submission/:\n{p.listing()}\n\n# What to do\nAbout half of the pieces of work like this one were done by an experienced professional in this job, without the help of AI. The other half were done by an AI agent on its own. Read the request, open everything that was handed in, and find out which of the two did this piece. You may use anything in the files. Then say how sure you are."
        for _ in range(3):
            r = await run_agent(q, system=SYSTEM + P.PRIVATE, effort='high', tools='Bash,Read,Write,Edit,Glob,Grep', schema=SCHEMA, box=build, timeout=2400, tag=f'{A.what}:{i}.{v}', gate=g); shutil.rmtree(b, ignore_errors=True); x = r['structured'] if r and r['ok'] else None
            if x: x['made'] = dict(models=r['rec']['models'], secs=r['rec']['secs'], when=int(r['rec']['t'])); f.write_text(json.dumps(x, ensure_ascii=False)); print('done', f.stem, flush=True); return
        print('no answer', i, v, flush=True)
    async def all_(): W = NAMES if A.what == 'look' else [(i, v) for i, w in NAMES if w == 'human' for v in ('op45', 'op47')]; await asyncio.gather(*(one(*n) for n in W)); print(len(W), 'pieces,', len(list((OUT / A.what).glob('*.json'))), 'answers', flush=True)
    asyncio.run(all_())


def texts(x):
    if isinstance(x, str): yield x
    elif isinstance(x, dict): yield from (t for k, v in x.items() if k != 'out' for t in texts(v))
    elif isinstance(x, list): yield from (t for v in x for t in texts(v))


def count():
    import numpy as np, pandas as pd, core as C, pieces as P
    R = js(X / 'bias.json'); Q = pd.DataFrame([dict(id=int(f.stem.split('.')[1]), v=f.stem.split('.')[2], who=(x := js(f))['who'], ai=x['ai']) for f in sorted((OUT / 'look').glob('*.json'))]); Q['right'] = (Q.who == 'an AI') == (Q.v == 'real'); ids = sorted(Q.id.unique()); at = {i: k for k, i in enumerate(ids)}
    W = np.stack([np.bincount(ix, minlength=len(ids)) for ix in C.rng(99).integers(0, len(ids), (C.NB, len(ids)))]).astype(float)
    def est(S): ix = S.id.map(at).to_numpy(); v = S.right.to_numpy(float); return dict(est=float(v.mean()), ci=C.ci((W[:, ix] @ v) / W[:, ix].sum(1)), k=int(v.sum()), n=len(v))
    old = [(f.stem.split('.')[2], js(f)) for f in sorted((OUT / 'older').glob('*.json'))]; R['older'] = {v: dict(k=sum(x['who'] == 'an AI' for w, x in old if w == v), n=sum(w == v for w, x in old)) for v in ('op45', 'op47')} | dict(k=sum(x['who'] == 'an AI' for _, x in old), n=len(old), models=dict(collections.Counter(m for _, x in old for m in x['made']['models'])))
    R['look'] = dict(all=est(Q), person=est(Q[Q.v == 'human']), ai=est(Q[Q.v == 'real']), sure=dict(person=float(Q[Q.v == 'human'].ai.mean()), ai=float(Q[Q.v == 'real'].ai.mean())), models=dict(collections.Counter(m for f in (OUT / 'look').glob('*.json') for m in js(f)['made']['models'])))
    c = {v: [bool(FILE.search(' '.join(js(f)['clues']))) for f in (OUT / 'who').glob(f'*.{v}.json')] for v in ('human', 'real')}; R['clues'] = {'from the files': {a: float(np.mean(c[b])) for a, b in (('person', 'human'), ('ai', 'real'))} | dict(all=float(np.mean(c['human'] + c['real'])))}
    said, n = [], 0
    for i, v in NAMES:
        for k, x in P.Piece(f'gdp/{i}/{v}').ours().items(): n += 1; said += [(i, v, k, t[:200]) for t in texts(x) if re.search(r'\b(an AI|AI-|by AI|LLM|language model|chatbot|ChatGPT|GPT|Claude|machine-made|machine-generated|script-generated|python-docx|python-pptx)\b', t)]
    R['graders'] = dict(answers=n, about_the_maker=len(said), which=said); (X / 'bias.json').write_text(json.dumps(R, indent=1, default=float)); print(json.dumps({k: R[k] for k in ('look', 'older', 'clues', 'graders')}, indent=1, default=float))


count() if A.what == 'count' else look()
