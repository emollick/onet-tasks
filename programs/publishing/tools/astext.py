"""A readable text version of any file of an assignment, in Markdown, so that people can read it on GitHub and an agent can check it.
text_of(path) -> (kind, text): kind is 'md' (Markdown as it stands), 'code' (to be put in a fenced block) or 'none' (nothing to read; text says why)."""
import csv, datetime, email, email.policy, html, io, json, pathlib, re, sqlite3, subprocess, sys, tempfile, warnings, zipfile, logging
warnings.filterwarnings('ignore'); logging.disable(logging.CRITICAL)
PLAIN = {'.md', '.txt', '.json', '.py', '.js', '.ts', '.jsx', '.tsx', '.sql', '.r', '.sh', '.css', '.xml', '.yaml', '.yml', '.ics', '.tex', '.java', '.c', '.cpp', '.h', '.cs', '.go', '.rs', '.rb', '.php', '.kt', '.swift', '.m', '.do', '.sas', '.ini', '.toml', '.cfg', '.log', '.ly', '.abc', '.srt', '.vtt', '.geojson', '.kml', '.gpx', '.bib', '.rst', '.ipynb', '.vcf', '.st', '.nc', '.gcode', '.scad', '.tf', '.bat', '.ps1', '.mmd', '.dot', '.ged', '.scss', '.vue', '.conf', '.env', '.jsonl', '.ndjson', '.ris', '.diff', '.patch', '.yar', '.rules', '.service', '.properties', '.csl', '.mjs', '.cjs', '.pl', '.lua', '.v', '.vhd', '.sv', '.inp', '.dat', '.prn', '.pgn', '.asc', '.qmd', '.rmd', '.tpl', '.jinja', '.j2', '.dockerfile', '.htaccess', '.reg', '.bas', '.vba', '.g', '.tap', '.mpf', '.spf', '.scr', '.lsp', '.cls', '.ttl', '.owl', '.rdf', '.xsd', '.xsl', '.dtd', '.sty', '.po', '.strings', '.plist', '.hl7', '.edi', '.x12', '.837', '.835', '.ack', '.mrk', '.mrc'}
PIC = {'.png', '.jpg', '.jpeg', '.gif', '.webp', '.tif', '.tiff', '.bmp', '.heic'}; SOUND = {'.wav', '.mp3', '.ogg', '.flac', '.m4a', '.mid', '.midi', '.mp4', '.mov', '.webm', '.avi'}; MUSIC = {'.musicxml', '.mxl', '.krn', '.mei'}


def cut(t, n, what='the rest is in the original file'):
    t = t.replace('\x00', '').strip('\n'); return t if len(t) <= n else t[:n].rsplit('\n', 1)[0] + f'\n\n… ({what})'


def cellv(v):
    if v is None: return ''
    if isinstance(v, bool): return str(v).upper()
    if isinstance(v, float): return f'{round(v, 4):g}' if v == v and abs(v) < 1e6 else f'{v:,.2f}' if v == v and abs(v) < 1e15 else str(v)
    if isinstance(v, datetime.datetime): return v.strftime('%Y-%m-%d') if not (v.hour or v.minute) else v.strftime('%Y-%m-%d %H:%M')
    if isinstance(v, datetime.time): return v.strftime('%H:%M')
    if isinstance(v, (datetime.date,)): return v.isoformat()
    return str(v)


def esc(s, n=300):
    s = re.sub(r'\s*[\r\n]+\s*', '<br>', html.escape(s.strip(), quote=False)) if s else ''
    if len(s) > n: s = s[:n].rsplit(' ', 1)[0] + ' …'
    return re.sub(r'([|*_`~$\[\]\\])', r'\\\1', s)


def table(rows, maxr=60, maxc=16, total=None):
    """rows of strings -> a Markdown table; empty rows and columns are dropped"""
    rows = [r[:maxc + 40] for r in rows]; keep = sorted({c for r in rows for c, v in enumerate(r) if v.strip()}); wide = len(keep) > maxc; keep = keep[:maxc]
    body = [[r[c] if c < len(r) else '' for c in keep] for r in rows]; body = [r for r in body if any(v.strip() for v in r)]
    if not body or not keep: return '(empty)'
    more = max(0, (total if total is not None else len(body)) - maxr); body = body[:maxr]
    if len(keep) == 1: out = '\n'.join(f'- {esc(r[0], 900)}' for r in body)
    else:
        L = ['| ' + ' | '.join(esc(v) or ' ' for v in body[0]) + ' |', '|' + '---|' * len(keep)] + ['| ' + ' | '.join(esc(v) or ' ' for v in r) + ' |' for r in body[1:]]; out = '\n'.join(L)
    notes = ([f'{more:,} more rows'] if more else []) + (['more columns'] if wide else [])
    return out + (f'\n\n… ({" and ".join(notes)} in the original file)' if notes else '')


def recalc(p, tmp):
    with tempfile.TemporaryDirectory() as prof: subprocess.run(['soffice', f'-env:UserInstallation=file://{prof}', '--headless', '--convert-to', 'xlsx:Calc MS Excel 2007 XML', '--outdir', str(tmp), str(p)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=150)
    q = pathlib.Path(tmp) / (p.stem + '.xlsx'); return q if q.exists() else p


def book(p, maxr, maxs, again=False):
    import openpyxl, collections
    from openpyxl.reader.workbook import WorkbookParser
    WorkbookParser.pivot_caches = property(lambda s: collections.defaultdict(lambda: None))
    src = p
    with tempfile.TemporaryDirectory() as t:
        if p.suffix.lower() in ('.xls', '.ods'): src = recalc(p, t)
        raw = src.read_bytes()
        if not again and p.suffix.lower() in ('.xlsx', '.xlsm'):  # formulas that nothing has calculated yet have no stored value
            z = zipfile.ZipFile(io.BytesIO(raw)); S = [n for n in z.namelist() if n.startswith('xl/worksheets/sheet')]
            if any(re.search(rb'<f(?:\s[^>]*)?(?:>[^<]*</f>|/>)\s*(?:<v\s*/>|<v></v>)?\s*</c>', z.read(n)) for n in S): src = recalc(p, t); raw = src.read_bytes()
        wb = openpyxl.load_workbook(io.BytesIO(raw), data_only=True, read_only=False)
    out = []
    for ws in wb.worksheets[:maxs]:
        n = ws.max_row or 0; rows = [[cellv(c) for c in r] for r in ws.iter_rows(max_row=min(n, maxr + 60), max_col=min(ws.max_column or 1, 60), values_only=True)]
        full = [r for r in rows if any(v.strip() for v in r)]; tot = len(full) if n <= maxr + 60 else n - (len(rows) - len(full))
        out.append(f'**Sheet: {esc(ws.title)}**' + (' (hidden)' if ws.sheet_state != 'visible' else '') + '\n\n' + table(full, maxr, total=tot) + (f'\n\n({len(ws._charts)} chart{"s" * (len(ws._charts) > 1)} on this sheet)' if ws._charts else ''))
    if len(wb.worksheets) > maxs: out.append(f'… ({len(wb.worksheets) - maxs} more sheets in the original file: ' + ', '.join(esc(w.title) for w in wb.worksheets[maxs:]) + ')')
    return '\n\n'.join(out)


def slides(p):
    from pptx import Presentation
    out = []
    def walk(shapes):
        for s in shapes:
            if s.shape_type == 6: yield from walk(s.shapes); continue
            if s.has_text_frame and s.text_frame.text.strip(): yield '\n'.join(esc(x.text, 900) for x in s.text_frame.paragraphs if x.text.strip()).replace('\n', '  \n')
            if getattr(s, 'has_table', False) and s.has_table: yield table([[c.text for c in r.cells] for r in s.table.rows])
            if getattr(s, 'has_chart', False) and s.has_chart: yield '(chart)'
    for k, s in enumerate(Presentation(str(p)).slides, 1):
        n = s.notes_slide.notes_text_frame.text.strip() if s.has_notes_slide and s.notes_slide.notes_text_frame else ''
        out.append(f'**Slide {k}**\n\n' + '\n\n'.join(walk(s.shapes)) + (f'\n\n*Speaker notes:* {esc(n, 3000)}' if n else ''))
    return '\n\n---\n\n'.join(out)


def mail(p):
    m = email.message_from_bytes(p.read_bytes(), policy=email.policy.default); head = '\n'.join(f'{k}: {m[k]}' for k in ('From', 'To', 'Cc', 'Date', 'Subject') if m[k]); b = m.get_body(('plain', 'html')); t = b.get_content() if b else ''
    if b and b.get_content_type() == 'text/html': t = strip(t)
    a = [x.get_filename() or x.get_content_type() for x in m.iter_attachments()]; return head + '\n\n' + t.strip() + (f'\n\n[Attachments: {", ".join(a)}]' if a else '')


def strip(t): return re.sub(r'\n\s*\n\s*\n+', '\n\n', html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?is)<(script|style)\b.*?</\1>', ' ', re.sub(r'(?i)<br\s*/?>|</p>|</tr>|</div>|</h\d>|</li>', '\n', t)))).replace('\xa0', ' ')).strip()


def base(p, maxr):
    c = sqlite3.connect(f'file:{p}?mode=ro&immutable=1', uri=True); out = []
    for (n,) in c.execute("select name from sqlite_master where type='table' and name not like 'sqlite_%' and name not like 'rtree_%' and name not like 'gpkg_%'").fetchall()[:20]:
        try: k = c.execute(f'select count(*) from "{n}"').fetchone()[0]; q = c.execute(f'select * from "{n}" limit {min(maxr, 15)}'); rows = [[d[0] for d in q.description]] + [['(binary)' if isinstance(v, bytes) else cellv(v) for v in r] for r in q]; out.append(f'**Table: {esc(n)}** ({k:,} rows)\n\n' + table(rows, 16, total=k + 1))
        except sqlite3.Error: pass
    return '\n\n'.join(out)


def text_of(p, maxr=60, maxs=12, n=40000):
    p = pathlib.Path(p); ext = p.suffix.lower(); kb = f'{max(1, round(p.stat().st_size / 1024)):,} KB'
    try:
        if ext in ('.xlsx', '.xlsm', '.xls', '.ods'): return 'md', cut(book(p, maxr, maxs), n * 2)
        if ext in ('.csv', '.tsv'):
            t = p.read_bytes().decode('utf-8-sig', 'replace'); rows = list(csv.reader(io.StringIO(t), delimiter='\t' if ext == '.tsv' else max(',;|\t', key=lambda d: t[:4000].count(d)))); return 'md', cut(table(rows, maxr, total=len(rows)), n)
        if ext in ('.docx', '.odt', '.rtf', '.dotx'):
            r = subprocess.run(['pandoc', '-f', {'.odt': 'odt', '.rtf': 'rtf'}.get(ext, 'docx'), str(p), '-t', 'gfm-raw_html+pipe_tables', '--wrap=none', '--track-changes=all' if ext in ('.docx', '.dotx') else '--wrap=none'], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=90)
            t = r.stdout.decode(errors='replace'); t = re.sub(r'!\[([^\]]*)\]\([^)]*\)(\{[^}]*\})?', lambda m: f'(picture{": " + m.group(1) if m.group(1) and "/" not in m.group(1) else ""})', t); return ('md', cut(re.sub(r'^(#+) ', lambda m: '#' * min(6, len(m.group(1)) + 3) + ' ', t, flags=re.M), n)) if t.strip() else ('none', f'No text in this file ({kb}).')
        if ext == '.doc' or ext in ('.ppt', '.odp'):
            with tempfile.TemporaryDirectory() as t:
                with tempfile.TemporaryDirectory() as prof: subprocess.run(['soffice', f'-env:UserInstallation=file://{prof}', '--headless', '--convert-to', 'pdf', '--outdir', t, str(p)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=150)
                q = next(pathlib.Path(t).glob('*.pdf'), None); return text_of(q, maxr, maxs, n) if q else ('none', f'No preview ({kb}).')
        if ext in ('.pptx', '.potx'): return 'md', cut(slides(p), n)
        if ext == '.pdf':
            import pymupdf
            pymupdf.TOOLS.mupdf_display_errors(False); d = pymupdf.open(p); T = [x.get_text().strip() for x in d]; m = sum(map(len, T))
            if m < 40 * max(1, len(T)) and m < 200: return 'none', f'{len(T)} drawn or scanned page{"s" * (len(T) > 1)} ({kb}).' + (f' Text on it: {" / ".join(" ".join(T).split())[:300]}' if m > 3 else '')
            return 'code', cut('\n\n'.join(f'--- page {k} of {len(T)} ---\n{t}' for k, t in enumerate(T, 1)) if len(T) > 1 else T[0], n)
        if ext == '.eml': return 'code', cut(mail(p), n)
        if ext in ('.html', '.htm', '.svg'):
            t = strip(p.read_text(errors='replace')); return ('code', cut(t, n)) if t else ('none', f'A drawing without text ({kb}).')
        if ext == '.dxf':
            import ezdxf
            d = ezdxf.readfile(p); M = d.modelspace(); tx = [(e.plain_text() if e.dxftype() == 'MTEXT' else e.dxf.text) for e in M.query('TEXT MTEXT')]; return 'code', cut(f'Drawing with {len(M):,} objects on the layers {", ".join(l.dxf.name for l in d.layers)}\nText in the drawing:\n' + '\n'.join(tx), min(n, 12000))
        if p.open('rb').read(15) == b'SQLite format 3': return 'md', cut(base(p, maxr), n)
        if ext in ('.zip', '.kmz'): return 'code', cut('\n'.join(f'{i.filename}  ({i.file_size:,} bytes)' for i in zipfile.ZipFile(p).infolist() if not i.is_dir()), min(n, 8000))
        if ext in MUSIC:
            t = p.read_text(errors='replace') if ext != '.mxl' else ''; w = re.findall(r'<(?:work-title|movement-title|creator[^>]*|part-name|words[^>]*|text)>([^<]+)<', t); return ('code', cut(f'Music notation ({kb}). Words in the score:\n' + ' '.join(html.unescape(x) for x in w), min(n, 8000)))
        if ext in PIC:
            from PIL import Image
            Image.MAX_IMAGE_PIXELS = None; im = Image.open(p); return 'none', f'Picture, {im.width} x {im.height} pixels ({kb}).'
        if ext in SOUND: return 'none', f'{"Film" if ext in (".mp4", ".mov", ".webm", ".avi") else "Sound"} file ({kb}).'
        b = p.read_bytes()
        if ext in PLAIN or b'\0' not in b[:8000]:
            t = b.decode('utf-8-sig', 'replace')
            if t.count('�') < max(4, len(t) / 200): return ('md' if ext == '.md' else 'code'), cut(t, n if ext not in ('.json', '.geojson', '.jsonl', '.ndjson', '.xml', '.log', '.nc') else min(n, 12000))
        return 'none', f'{ext[1:].upper() or "Binary"} file ({kb}).'
    except Exception as x: return 'none', f'This file could not be turned into text ({kb}).' if not isinstance(x, KeyboardInterrupt) else ''


def fence(t):
    k = max([2] + [len(m) for m in re.findall(r'`{3,}', t)]) + 1; return '`' * k + '\n' + t + '\n' + '`' * k


if __name__ == '__main__':
    for f in sys.argv[1:]: k, t = text_of(f); print('#####', f, k, len(t)); print(t[:3000])
