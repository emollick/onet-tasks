"""Turn one finished task into what the site shows: a small JSON record and a few page images.
usage: siterec.py <task dir> <variant> <out dir>"""
import json, re, sys, pathlib, collections, shutil, datetime, io, subprocess, tempfile, warnings
warnings.filterwarnings('ignore')
W = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(W))
from PIL import Image
CODE = {'.py', '.js', '.ts', '.jsx', '.tsx', '.sql', '.r', '.sh', '.css', '.json', '.yaml', '.yml', '.java', '.c', '.cpp', '.h', '.cs', '.go', '.rs', '.rb', '.php', '.kt', '.swift', '.m', '.do', '.sas', '.ini', '.toml', '.cfg', '.xml', '.scss', '.vue', '.conf', '.ps1', '.bat', '.tf', '.st', '.nc', '.gcode', '.scad', '.ly', '.geojson', '.kml', '.jsonl', '.ndjson', '.ipynb', '.mmd', '.dot', '.log', '.ged', '.vcf', '.rtf', '.tex', '.bib'}
PROSE = {'.md', '.txt', '.eml', '.csv', '.tsv', '.srt', '.vtt', '.ics', '.rst', '.abc'}
PICTURE = {'.png', '.jpg', '.jpeg', '.gif', '.webp', '.bmp', '.tif', '.tiff', '.svg', '.dxf', '.html', '.htm'}
MUSIC = {'.musicxml', '.mxl', '.mid', '.midi', '.krn', '.mei'}
SLIDES = {'.pptx', '.ppt', '.odp'}; SHEETS = {'.xlsx', '.xlsm'}; DOCS = {'.docx', '.doc', '.odt'}
ORDER = [SLIDES, PICTURE, {'.pdf'}, MUSIC, DOCS, SHEETS, PROSE, CODE]
BAND = {5: (94, 100), 4: (75, 92), 3: (50, 74), 2: (25, 49), 1: (3, 24)}


def settle(r):
    """Level and score from the referee's list of real faults, so that colour, number and list always agree."""
    c = collections.Counter(x['severity'] for x in r['faults']); f, s, m = c['fatal'], c['serious'], c['minor']; l = r['level']
    l = min(l, 2) if f else min(l, 3) if s else max(l, 4)
    if l == 5 and m > 1: l = 4
    raw = {5: 100 - 4 * m, 4: 92 - 2 * m, 3: 80 - 6 * s - 1.5 * m, 2: 56 - 12 * f - 3 * s - m, 1: 24 - 4 * f - 2 * s - m}[l]; lo, hi = BAND[l]
    return l, round(max(lo, min(hi, raw)))


def cut(t, n):
    t = t.replace('\x00', '').strip(); return t if len(t) <= n else t[:n].rsplit('\n', 1)[0] + '\n… (the rest is not shown here)'


def cellv(v, bold):
    if v is None: return None
    if isinstance(v, bool): v = str(v).upper()
    elif isinstance(v, (int, float)): v = round(v, 4) if v == v and abs(v) < 1e15 else str(v)
    elif isinstance(v, (datetime.datetime, datetime.date)): v = v.strftime('%Y-%m-%d') if not getattr(v, 'hour', 0) and not getattr(v, 'minute', 0) else v.strftime('%Y-%m-%d %H:%M')
    else: v = str(v); v = v if len(v) < 260 else v[:257] + '…'
    return [v] if bold else v


def sheets(src, maxr, maxc, maxs):
    import openpyxl
    from views import recalc
    with tempfile.TemporaryDirectory() as t:
        wb = openpyxl.load_workbook(recalc(src, pathlib.Path(t)), data_only=True); out = []; ns = len(wb.worksheets)
        for ws in wb.worksheets[:maxs]:
            rows = []; n = 0
            for row in ws.iter_rows(max_row=min(ws.max_row, maxr + 40), max_col=min(ws.max_column, maxc)):
                r = [cellv(c.value, bool(c.font and c.font.b)) for c in row]
                while r and r[-1] is None: r.pop()
                rows.append(r)
            while rows and not rows[-1]: rows.pop()
            if rows: out.append(dict(n=ws.title, rows=rows[:maxr], **({'more': 1} if len(rows) > maxr or ws.max_row > maxr + 40 else {})))
    return out, ns


def squeeze(im, path):
    """Text and flat art pack smaller and sharper without loss; photographs and shading do not. Returns 'l' or 'p'."""
    flat = im.quantize(16, dither=0).convert('RGB'); b = io.BytesIO(); flat.save(b, 'WEBP', lossless=True, quality=60, method=3); a = io.BytesIO(); im.save(a, 'WEBP', quality=52, method=4)
    if b.tell() < a.tell() * 1.05: path.write_bytes(b.getvalue()); return 'l'
    im.save(path, quality=80, method=4); return 'p'


def fitw(im, w, h=1500):
    im = im.convert('RGB'); z = min(1, w / im.width, h / im.height); return im if z > .93 else im.resize((round(im.width * z), round(im.height * z)), Image.LANCZOS)


def record(d, v, out):
    d = pathlib.Path(d); out = pathlib.Path(out); shutil.rmtree(out, ignore_errors=True); out.mkdir(parents=True); J = lambda p: json.loads((d / p).read_text())
    G = J('a/key/guide.json'); run = J(f'{v}/run.json'); r = J(f'{v}/ref.json'); al = [x for n in ('i1', 'i2') for x in J(f'{v}/{n}.json')['faults']]
    sub = d / v / 'sub'; vw = d / v / 'views'; idx = J(f'{v}/views/index.json'); lv, sc = settle(r); rul = {x['n']: x for x in r['rulings']}; pts = {c['id']: c for c in r['criteria']}
    rank = lambda p: next((k for k, s in enumerate(ORDER) if p.suffix.lower() in s), 9)
    subs = sorted((p for p in sub.rglob('*') if p.is_file() and str(p.relative_to(sub)) != 'note.md' and '__pycache__' not in p.parts and not p.name.startswith('.')), key=lambda p: (rank(p), str(p))); files = []; k = 0; thumb = None; budget = 7
    ndoc = sum(p.suffix.lower() in DOCS | {'.pdf'} for p in subs)
    for p in subs[:14]:
        rel = str(p.relative_to(sub)); ext = p.suffix.lower(); e = dict(n=rel); made = idx.get(rel, []); png = [m for m in made if m.endswith('.png')]; take = 0; text = None
        try:
            if ext in SHEETS:
                e['sheets'], ns = sheets(p, 40, 12, 4)
                if ns > 4: e['ms'] = ns - 4
                if png and thumb is None: t = fitw(Image.open(vw / png[0]), 420, 560); kind = squeeze(t, out / 'th.webp'); thumb = ['th.webp', t.width, t.height, kind]
            elif ext in SLIDES: take = 6
            elif ext in DOCS:
                take = 2 if ndoc == 1 else 1; m = next((x for x in made if x.endswith('.md')), None)
                if m: text = re.sub(r'<img[^>]*>|!\[[^\]]*\]\([^)]*\)', '', (vw / m).read_text(errors='replace')); e['md'] = 1
            elif ext == '.pdf':
                import pymupdf
                pd = pymupdf.open(p); ch = [len(x.get_text()) for x in pd]; n = len(ch) or 1; e['np'] = n
                if sum(ch) / n > 1500: take = 2 if ndoc == 1 else 1; text = '\n\n'.join(x.get_text() for x in pd)
                else: take = 5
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
            if text is not None and text.strip(): e['text'] = cut(text, 9000 if ext not in ('.csv', '.tsv', '.json', '.geojson', '.xml') else 2500)
            if not any(x in e for x in ('sheets', 'pages', 'text', 'note')): e['note'] = 'There is no preview for this file.'
        except Exception as x: e['note'] = 'This file could not be previewed.'; e['err'] = repr(x)[:160]
        files.append(e)
    if len(subs) > 14: files.append(dict(n=f'{len(subs) - 14} more files', note='\n'.join(str(p.relative_to(sub)) for p in subs[14:60])))
    inputs = []
    for p in sorted(x for x in (d / 'a/assignment/inputs').rglob('*') if x.is_file())[:14]:
        ext = p.suffix.lower(); e = dict(n=p.name)
        try:
            if ext in SHEETS: e['sheets'], _ = sheets(p, 14, 10, 2)
            elif ext == '.pdf':
                import pymupdf; e['text'] = cut('\n\n'.join(x.get_text() for x in pymupdf.open(p)), 2600)
            elif ext in ('.docx', '.odt'): e['text'] = cut(subprocess.run(['pandoc', str(p), '-t', 'gfm', '--wrap=none'], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=60).stdout.decode(errors='replace'), 2600); e['md'] = 1
            elif ext in PROSE | CODE | {'.html', '.htm', '.svg'}: e['text'] = cut(p.read_text(errors='replace'), 2200)
            else: e['note'] = f'{ext[1:].upper()} file. Not shown here.'
            if 'text' in e and not e['text'].strip(): e = dict(n=p.name, note='A scanned or drawn page. Not shown here.')
        except Exception: e = dict(n=p.name, note='This file could not be previewed.')
        inputs.append(e)
    sev = ['fatal', 'serious', 'minor']
    rec = dict(id=int(d.name), level=lv, score=sc, title=G['title'], sum=G['summary'], emp=G['employer'], deliv=G['deliverable'], hours=G['expert_hours'], secs=run['secs'], out=run['out'],
               brief=cut((d / 'a/assignment/brief.md').read_text(errors='replace'), 7000), note=cut((sub / 'note.md').read_text(errors='replace'), 5000), files=files, inputs=inputs, traps=[cut(x, 900) for x in G['complications']],
               verdict=r['verdict'], best=r['best'], faults=[sev.index(x['severity']) for x in r['faults']], fw=[x['what'] for x in r['faults']],
               alleged=[[x['what'], rul.get(n + 1, {}).get('ruling', ''), rul.get(n + 1, {}).get('why', '')] for n, x in enumerate(al)],
               crit=[[c['test'], c['points'], pts.get(c['id'], {}).get('points'), pts.get(c['id'], {}).get('why', '')] for c in G['criteria']], prob=r['assignment_problem'], thumb=thumb)
    (out / 'rec.json').write_text(json.dumps(rec, ensure_ascii=False)); return rec


if __name__ == '__main__': x = record(*sys.argv[1:4]); print(x['level'], x['score'], x['title'])
