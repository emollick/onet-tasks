"""Turn one finished everyday task into what the site and the tables need: rec.json, a small picture and a few page images.
usage: siterec2.py <task dir> <out dir> [variant]"""
import json, re, sys, pathlib, shutil, subprocess, warnings
warnings.filterwarnings('ignore')
W = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(W))
from PIL import Image
from siterec import CODE, PROSE, PICTURE, MUSIC, SLIDES, SHEETS, DOCS, ORDER, cut, sheets, squeeze, fitw
import judge3 as J3
SIGN = {'better': 1, 'about the same': 0, 'worse': -1}


def previews(sub, vw, idx, out, budget=6, long=6500, short=2200):
    rank = lambda p: next((k for k, s in enumerate(ORDER) if p.suffix.lower() in s), 9)
    subs = sorted((p for p in sub.rglob('*') if p.is_file() and str(p.relative_to(sub)) != 'note.md' and '__pycache__' not in p.parts and not p.name.startswith('.')), key=lambda p: (rank(p), str(p))); files = []; k = 0; thumb = None
    ndoc = sum(p.suffix.lower() in DOCS | {'.pdf'} for p in subs)
    for p in subs[:12]:
        rel = str(p.relative_to(sub)); ext = p.suffix.lower(); e = dict(n=rel); made = idx.get(rel, []); png = [m for m in made if m.endswith('.png')]; take = 0; text = None
        try:
            if ext in SHEETS:
                e['sheets'], ns = sheets(p, 34, 12, 4)
                if ns > 4: e['ms'] = ns - 4
                if png and thumb is None: t = fitw(Image.open(vw / png[0]), 420, 560); kind = squeeze(t, out / 'th.webp'); thumb = ['th.webp', t.width, t.height, kind]
            elif ext in SLIDES: take = 5
            elif ext in DOCS:
                take = 2 if ndoc == 1 else 1; m = next((x for x in made if x.endswith('.md')), None)
                if m: text = re.sub(r'<img[^>]*>|!\[[^\]]*\]\([^)]*\)', '', (vw / m).read_text(errors='replace')); e['md'] = 1
            elif ext == '.pdf':
                import pymupdf
                pd = pymupdf.open(p); ch = [len(x.get_text()) for x in pd]; n = len(ch) or 1; e['np'] = n
                if sum(ch) / n > 1500: take = 2 if ndoc == 1 else 1; text = '\n\n'.join(x.get_text() for x in pd)
                else: take = 4
            elif ext in PICTURE: take = 1 if ext not in ('.html', '.htm') else 2; text = p.read_text(errors='replace') if ext in ('.html', '.htm') and not png else None
            elif ext in MUSIC: take = 3
            elif ext in PROSE | CODE or (p.stat().st_size < 300000 and b'\0' not in p.read_bytes()[:4000]): text = p.read_text(errors='replace'); e.update(md=1) if ext == '.md' else None
            elif ext == '.zip':
                import zipfile; text = '\n'.join(i.filename for i in zipfile.ZipFile(p).infolist()[:80])
            else: e['note'] = f'{ext[1:].upper() or "Binary"} file, {max(1, p.stat().st_size // 1024):,} KB. There is no preview for this kind of file.'
            take = min(take, budget); pg = []
            for m in png[:take]:
                im = Image.open(vw / m); im = fitw(im, 1000 if im.width > im.height else 800); f = f'p{k}.webp'; kind = squeeze(im, out / f); pg.append([f, im.width, im.height, kind]); k += 1; budget -= 1
            if pg: e['pages'] = pg
            if len(png) > len(pg) and ext not in SHEETS and pg: e['morep'] = max(len(png), e.get('np', 0)) - len(pg)
            if text is not None and text.strip(): e['text'] = cut(text, long if ext not in ('.csv', '.tsv', '.json', '.geojson', '.xml') else short)
            if not any(x in e for x in ('sheets', 'pages', 'text', 'note')): e['note'] = 'There is no preview for this file.'
        except Exception as x: e['note'] = 'This file could not be previewed.'; e['err'] = repr(x)[:160]
        files.append(e)
    if len(subs) > 12: files.append(dict(n=f'{len(subs) - 12} more files', note='\n'.join(str(p.relative_to(sub)) for p in subs[12:60])))
    return files, thumb


def input_previews(folder, n=1800):
    inputs = []
    for p in sorted(x for x in folder.rglob('*') if x.is_file())[:12]:
        ext = p.suffix.lower(); e = dict(n=p.name)
        try:
            if ext in SHEETS: e['sheets'], _ = sheets(p, 12, 10, 2)
            elif ext == '.pdf':
                import pymupdf; e['text'] = cut('\n\n'.join(x.get_text() for x in pymupdf.open(p)), n)
            elif ext in ('.docx', '.odt'): e['text'] = cut(subprocess.run(['pandoc', str(p), '-t', 'gfm', '--wrap=none'], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=60).stdout.decode(errors='replace'), n); e['md'] = 1
            elif ext in PROSE | CODE | {'.html', '.htm', '.svg'}: e['text'] = cut(p.read_text(errors='replace'), n)
            else: e['note'] = f'{ext[1:].upper()} file. Not shown here.'
            if 'text' in e and not e['text'].strip(): e = dict(n=p.name, note='A scanned or drawn page. Not shown here.')
        except Exception: e = dict(n=p.name, note='This file could not be previewed.')
        inputs.append(e)
    return inputs


def graded(d, sfx=''):
    """everything the graders said about one piece: the judges' votes, the confirmed mistakes, what was tested"""
    q = d / f'g3{sfx}'; J = lambda n: json.loads((q / f'{n}.json').read_text())
    if not all((q / f'{n}.json').exists() for n in ('i1', 'i2', 'c', 'j1', 'j2', 'j3')): return None
    c = J('c'); V = [J(f'j{k}') for k in (1, 2, 3)]; L = [m for k in (1, 2) for m in J(f'i{k}')['mistakes']]
    T = [J(f't{k}') for k in (1, 2, 3)] if all((q / f't{k}.json').exists() for k in (1, 2, 3)) else None  # how much of a person's time is left (judge4.py); tasks finished before 2026-12-11 03:45Z have these votes in the shared folder time/ instead
    return dict(**({'time': [dict(left=x['left'], todo=[[y['what'], y['minutes']] for y in x['todo']], why=x['why'], reading=x['reading']) for x in T]} if T else {}), votes=[dict(grade=x['grade'], better=x['better'], asp=[SIGN[x[a]] for a in J3.ASPECTS], strength=x['strength'], weakness=x['weakness'], why=x['why']) for x in V],
                mistakes=[[x['what'], int(x['matters']), x['kind']] for x in c['mistakes']], verdict=c['verdict'], right=[[x['result'], x['why']] for x in c['answers']] if 'answers' in c else None,
                tests=[cut(str(t), 260) for k in (1, 2) for t in J(f'i{k}')['tests'][:12]], reports=len(L), upheld=sum(x['real'] for x in c['rulings']), dropped=[[L[x['n'] - 1]['what'][:300], x['why']] for x in c['rulings'] if not x['real'] and 0 < x['n'] <= len(L)][:8])


def record(d, out, v='real'):
    d = pathlib.Path(d); out = pathlib.Path(out); shutil.rmtree(out, ignore_errors=True); out.mkdir(parents=True); J = lambda p: json.loads((d / p).read_text())
    hard = (d / 'a/key/guide.json').exists(); G = J('a/key/guide.json') if hard else J('a/key/card.json'); ans = G['answers'] if isinstance(G['answers'], list) else [G['answers']]; run = J(f'{v}/run.json'); sub = d / v / 'sub'; gr = graded(d / v)
    files, thumb = previews(sub, d / v / 'views', J(f'{v}/views/index.json'), out)
    rec = dict(id=int(d.name), title=G['title'], sum=G['summary'], emp=G['employer'], deliv=G['deliverable'], hours=G['expert_hours'], answers=[cut(x if isinstance(x, str) else json.dumps(x, ensure_ascii=False), 2400 if len(ans) < 3 else 600) for x in ans[:10]], secs=run['secs'], out=run['out'], cost=run.get('cost'), models=run.get('models'), tries=run.get('tries'),
               brief=cut((d / 'a/assignment/brief.md').read_text(errors='replace'), 6000), note=cut((sub / 'note.md').read_text(errors='replace'), 3500), files=files, inputs=input_previews(d / 'a/assignment/inputs'), thumb=thumb,
               level='demanding' if hard else 'everyday', **({'comp': [cut(str(x), 500) for x in G.get('complications', [])[:6]]} if hard else {}), **gr,
               ext=sorted({p.suffix.lower() for p in sub.rglob('*') if p.is_file() and p.name != 'note.md'}), inext=sorted({p.suffix.lower() for p in (d / 'a/assignment/inputs').rglob('*') if p.is_file()}))
    tw = {'again': graded(d / v, 'b'), **{x: graded(d / x) for x in ('weak', 'doctored') if (d / x).exists()}}; tw = {k: {a: x[a] for a in ('votes', 'mistakes', 'verdict', 'time') if a in x} for k, x in tw.items() if x}
    if tw: rec['twins'] = tw
    hv = [d / f'a/hours/{k}.json' for k in (1, 2, 3)]
    if all(p.exists() for p in hv): rec['person'] = [[x['hours'], x['why']] for x in (json.loads(p.read_text()) for p in hv)]
    if (d / 'doctored/planted.json').exists(): rec['planted'] = J('doctored/planted.json')
    snd = [p for p in sub.rglob('*') if p.suffix.lower() in ('.mp3', '.wav', '.ogg', '.flac', '.m4a', '.aiff', '.opus')]; sco = [p for p in sub.rglob('*') if p.suffix.lower() in ('.musicxml', '.mxl', '.mid', '.midi')]
    src = (sorted(snd, key=lambda p: -p.stat().st_size) or sorted(sco, key=lambda p: ('part' in p.name.lower(), -p.stat().st_size)) or [None])[0]
    if src:
        try:
            q = subprocess.run([sys.executable, str(W / 'audio.py'), str(src), str(out / 'audio.mp3'), '90'], stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=300)
            if q.returncode == 0 and (out / 'audio.mp3').exists(): rec['audio'] = ['sound' if snd else 'score', src.name]
        except subprocess.TimeoutExpired: (out / 'audio.mp3').unlink(missing_ok=True)
    (out / 'rec.json').write_text(json.dumps(rec, ensure_ascii=False)); return rec


if __name__ == '__main__': x = record(*sys.argv[1:4]); print([y['grade'] for y in x['votes']], [y['better'] for y in x['votes']], len(x['mistakes']), x['title'])
