"""Turn whatever a worker hands in into text and page images that a grader (and later the site) can read.
usage: views.py <submission dir> <views dir>"""
import sys, os, subprocess, pathlib, json, shutil, tempfile, csv, re, zipfile, html
import warnings; warnings.filterwarnings('ignore')
MAX_TEXT = 60_000; MAX_PAGES = 14; DPI = 96
TEXT = {'.md', '.txt', '.csv', '.tsv', '.json', '.py', '.js', '.ts', '.jsx', '.tsx', '.sql', '.r', '.sh', '.html', '.htm', '.css', '.xml', '.yaml', '.yml', '.eml', '.ics', '.svg', '.tex',
        '.java', '.c', '.cpp', '.h', '.cs', '.go', '.rs', '.rb', '.php', '.kt', '.swift', '.m', '.do', '.sas', '.ini', '.toml', '.cfg', '.log', '.musicxml', '.ly', '.abc', '.srt', '.vtt', '.geojson',
        '.kml', '.gpx', '.bib', '.rst', '.ipynb', '.vcf', '.st', '.nc', '.gcode', '.scad', '.tf', '.bat', '.ps1', '.rtf', '.mmd', '.dot', '.ged', '.scss', '.vue', '.conf', '.env', '.jsonl', '.ndjson'}
OFFICE = {'.docx', '.doc', '.odt', '.pptx', '.ppt', '.odp', '.xlsx', '.xls', '.xlsm', '.ods', '.dotx', '.potx', '.rtf'}


def run(cmd, t=90, **k):
    return subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=t, **k)


def to_pdf(src, outdir):
    with tempfile.TemporaryDirectory() as prof:
        run(['soffice', f'-env:UserInstallation=file://{prof}', '--headless', '--convert-to', 'pdf', '--outdir', str(outdir), str(src)], 120)
    p = outdir / (src.stem + '.pdf')
    return p if p.exists() else None


def pdf_views(pdf, base, out, dpi=DPI, text=True):
    import pymupdf
    made = []
    d = pymupdf.open(pdf); n = len(d)
    if text:
        body = '\n\n'.join(f'--- page {i+1} of {n} ---\n{d[i].get_text()}' for i in range(min(n, 60)))
        (out / f'{base}.txt').write_text(body[:MAX_TEXT]); made.append(f'{base}.txt')
    for i in range(min(n, MAX_PAGES)):
        pm = d[i].get_pixmap(dpi=dpi)
        if max(pm.width, pm.height) > 1500:
            pm = d[i].get_pixmap(dpi=max(20, int(dpi * 1500 / max(pm.width, pm.height))))
        f = f'{base}.p{i+1}.png'; pm.save(out / f); made.append(f)
    if n > MAX_PAGES: made.append(f'({n - MAX_PAGES} more pages of {base} not imaged)')
    return made


def plain(v):
    """Array formulas and data tables come as objects; without this a reader sees '<openpyxl... object at 0x7f..>' in place of the value."""
    k = type(v).__name__
    return (v.text or '=') if k == 'ArrayFormula' else f'=TABLE({v.r1 or ""},{v.r2 or ""})' if k == 'DataTableFormula' else v


def xlsx_text(src, f):
    import openpyxl, collections
    from openpyxl.reader.workbook import WorkbookParser
    WorkbookParser.pivot_caches = property(lambda s: collections.defaultdict(lambda: None))  # the stored source rows of pivot tables can be huge (80 MB in one workbook), are read once per sheet, and nothing here shows them
    a = openpyxl.load_workbook(src); v = openpyxl.load_workbook(src, data_only=True)
    out = []; total = 0
    for ws in a.worksheets:
        wv = v[ws.title]; out.append(f'=== sheet "{ws.title}" {ws.dimensions}' + (' [hidden]' if ws.sheet_state != 'visible' else '') + ' ===')
        for row in ws.iter_rows():
            cells = []
            for c in row:
                if c.value is None: continue
                val = wv[c.coordinate].value; raw = plain(c.value)
                if isinstance(raw, str) and raw.startswith('='):
                    cells.append(f'{c.coordinate}: {val!s} [{raw}]' if val is not None else f'{c.coordinate}: (not calculated) [{raw}]')
                else: cells.append(f'{c.coordinate}: {raw!s}')
                if c.comment: cells.append(f'(comment: {c.comment.text[:200]})')
            if cells:
                line = ' | '.join(cells); out.append(line); total += len(line)
            if total > MAX_TEXT: out.append('... (cut here; open the original for the rest)'); break
        if ws._charts: out.append(f'({len(ws._charts)} chart(s) on this sheet)')
        if total > MAX_TEXT: break
    f.write_text('\n'.join(out))


def recalc(src, tmp):
    """Formulas written by scripts have no cached values until something calculates them."""
    import openpyxl
    try:
        a = openpyxl.load_workbook(src, read_only=True); v = openpyxl.load_workbook(src, read_only=True, data_only=True)
        need = False
        for ws in a.worksheets:
            wv = v[ws.title]
            for r, rv in zip(ws.iter_rows(values_only=True), wv.iter_rows(values_only=True)):
                if any(isinstance(plain(x), str) and plain(x).startswith('=') and y is None for x, y in zip(r, rv)): need = True; break
            if need: break
        if not need: return src
        with tempfile.TemporaryDirectory() as prof:
            run(['soffice', f'-env:UserInstallation=file://{prof}', '--headless', '--convert-to', 'xlsx:Calc MS Excel 2007 XML', '--outdir', str(tmp), str(src)], 120)
        p = tmp / (src.stem + '.xlsx')
        return p if p.exists() else src
    except Exception: return src


def view(src, rel, out):
    ext = src.suffix.lower(); base = re.sub(r'[^A-Za-z0-9._-]+', '_', rel); made = []
    with tempfile.TemporaryDirectory() as td:
        tmp = pathlib.Path(td)
        try:
            if ext == '.pdf': made = pdf_views(src, base, out)
            elif ext in ('.xlsx', '.xlsm', '.xls', '.ods'):
                s = recalc(src, tmp) if ext in ('.xlsx', '.xlsm') else src
                if ext in ('.xlsx', '.xlsm'): xlsx_text(s, out / f'{base}.txt'); made.append(f'{base}.txt')
                p = to_pdf(s, tmp)
                if p: made += pdf_views(p, base, out, dpi=60, text=ext not in ('.xlsx', '.xlsm'))[:8]
            elif ext in OFFICE:
                p = to_pdf(src, tmp)
                if ext in ('.docx', '.pptx', '.doc', '.odt', '.rtf'):
                    r = run(['pandoc', str(src), '-t', 'gfm', '--wrap=none']) if ext in ('.docx', '.odt') else None
                    if r and r.returncode == 0: (out / f'{base}.md').write_text(r.stdout.decode(errors='replace')[:MAX_TEXT]); made.append(f'{base}.md')
                if p: made += pdf_views(p, base, out, text=ext not in ('.docx', '.odt'))
            elif ext in ('.png', '.jpg', '.jpeg', '.gif', '.bmp', '.tif', '.tiff', '.webp'):
                from PIL import Image
                im = Image.open(src); im = im.convert('RGBA') if im.mode in ('P', 'LA') else im; size = im.size
                im.thumbnail((1400, 1400)); bg = Image.new('RGB', im.size, 'white'); bg.paste(im, mask=im.split()[-1] if im.mode == 'RGBA' else None)
                bg.save(out / f'{base}.png'); made.append(f'{base}.png'); (out / f'{base}.info.txt').write_text(f'{rel}: {size[0]} x {size[1]} px, mode {im.mode}, {src.stat().st_size} bytes')
            elif ext == '.svg':
                r = run(['inkscape', str(src), '--export-type=png', f'--export-filename={out / (base + ".png")}', '--export-width=1200', '--export-background=white'], 60)
                if (out / f'{base}.png').exists(): made.append(f'{base}.png')
            elif ext in ('.html', '.htm'):
                js = "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:900}});await p.goto('file://'+process.argv[1]);await p.waitForTimeout(600);await p.screenshot({path:process.argv[2],fullPage:true,clip:undefined});await b.close()})().catch(e=>{console.error(e);process.exit(1)})"
                run(['node', '-e', js, str(src.resolve()), str(out / f'{base}.png')], 60)
                if (out / f'{base}.png').exists():
                    from PIL import Image
                    im = Image.open(out / f'{base}.png')
                    if im.height > 3600: im.crop((0, 0, im.width, 3600)).save(out / f'{base}.png')
                    made.append(f'{base}.png')
            elif ext == '.dxf':
                import ezdxf, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
                from ezdxf.addons.drawing import RenderContext, Frontend
                from ezdxf.addons.drawing.matplotlib import MatplotlibBackend
                doc = ezdxf.readfile(src); fig = plt.figure(figsize=(14, 10)); ax = fig.add_axes([0, 0, 1, 1])
                Frontend(RenderContext(doc), MatplotlibBackend(ax)).draw_layout(doc.modelspace(), finalize=True); fig.savefig(out / f'{base}.png', dpi=100); made.append(f'{base}.png')
                ents = {}
                for e in doc.modelspace(): ents[e.dxftype()] = ents.get(e.dxftype(), 0) + 1
                tx = [getattr(e.dxf, 'text', None) or (e.text if hasattr(e, 'text') else '') for e in doc.modelspace() if e.dxftype() in ('TEXT', 'MTEXT')]
                (out / f'{base}.txt').write_text(f'layers: {[l.dxf.name for l in doc.layers]}\nentities: {ents}\ntext:\n' + '\n'.join(map(str, tx))[:20000]); made.append(f'{base}.txt')
            elif ext in ('.musicxml', '.mxl', '.mid', '.midi', '.xml', '.mei', '.abc', '.krn') and (ext != '.xml' or b'score-partwise' in src.read_bytes()[:4000]):
                xml = src
                if ext in ('.mid', '.midi', '.abc', '.krn'):
                    import music21; s = music21.converter.parse(str(src)); xml = tmp / 'x.musicxml'; s.write('musicxml', str(xml))
                import verovio, cairosvg
                tk = verovio.toolkit(); tk.setOptions({'pageWidth': 2100, 'pageHeight': 2970, 'scale': 40, 'adjustPageHeight': False})
                if tk.loadFile(str(xml)):
                    for i in range(1, min(tk.getPageCount(), 8) + 1):
                        svg = tk.renderToSVG(i); f = f'{base}.p{i}.png'; cairosvg.svg2png(svg.encode(), write_to=str(out / f), output_width=1000, background_color='white'); made.append(f)
            elif ext in ('.wav', '.mp3', '.ogg', '.flac', '.m4a', '.mp4', '.mov', '.webm', '.avi'):
                r = run(['ffprobe', '-v', 'error', '-show_format', '-show_streams', '-of', 'json', str(src)]); (out / f'{base}.info.txt').write_text(r.stdout.decode()[:4000]); made.append(f'{base}.info.txt')
                if ext in ('.mp4', '.mov', '.webm', '.avi'):
                    run(['ffmpeg', '-v', 'error', '-i', str(src), '-vf', 'fps=1/4,scale=480:-1,tile=4x3', '-frames:v', '1', str(out / f'{base}.frames.png')], 60); made.append(f'{base}.frames.png')
                elif ext in ('.wav', '.mp3', '.ogg', '.flac', '.m4a'):
                    run(['ffmpeg', '-v', 'error', '-i', str(src), '-lavfi', 'showspectrumpic=s=900x400', str(out / f'{base}.spectrum.png')], 60); made.append(f'{base}.spectrum.png')
            elif ext == '.zip':
                z = zipfile.ZipFile(src); (out / f'{base}.list.txt').write_text('\n'.join(f'{i.filename} {i.file_size}' for i in z.infolist()[:300])); made.append(f'{base}.list.txt')
        except Exception as e:
            (out / f'{base}.error.txt').write_text(f'could not convert {rel}: {e!r}'[:600]); made.append(f'{base}.error.txt')
        if ext in TEXT:
            t = src.read_bytes()[:MAX_TEXT * 2].decode(errors='replace')
            if ext in ('.csv', '.tsv', '.jsonl', '.ndjson') and len(t) > 30000: t = t[:30000] + '\n... (cut here; open the original for the rest)'
            (out / f'{base}.txt').write_text(t[:MAX_TEXT]); made.append(f'{base}.txt')
    return made


def main(sub, out):
    sub = pathlib.Path(sub); out = pathlib.Path(out); shutil.rmtree(out, ignore_errors=True); out.mkdir(parents=True)
    idx = {}; n = 0
    for p in sorted(sub.rglob('*')):
        if not p.is_file() or '__pycache__' in p.parts or p.name.startswith('.~lock') or p.name == '.DS_Store': continue
        n += 1
        rel = str(p.relative_to(sub))
        if n > 40: idx[rel] = ['(not converted)']; continue
        idx[rel] = view(p, rel, out)
    (out / 'index.json').write_text(json.dumps(idx, indent=1))
    return idx


if __name__ == '__main__': print(json.dumps(main(sys.argv[1], sys.argv[2])))
