"""Prepares the work shown on the rating page for people: pictures of every page, text files, every cell of a workbook with its formula, the points our graders confirmed in each work, and a list (data.json). Who made what goes into a separate key that never leaves the project.
usage: human_page.py <out folder> [--pairs 12]
Pairs: the professional's work and the AI's on the same GDPval task, the same tasks and order as the outside judges get. Which one is called x or y is drawn per task; the page draws again for each person which of them is A."""
import argparse, hashlib, io, json, pathlib, re, shutil, subprocess, sys, tempfile
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import pymupdf
from PIL import Image, ImageChops
import pieces as P
WIDE, TALL, MOST = 1240, 5200, 16      # pixels across a page, down a sheet, and pages shown of one file
PLAIN = {'.txt', '.md', '.csv', '.tsv', '.py', '.json', '.js', '.html', '.xml', '.yaml', '.yml', '.sql', '.r', '.ipynb', '.log', '.css', '.sh', '.tex', '.srt', '.vtt'}
GIST = {900175: 'Slides that ask a skeptical county board to try a first partnership with the Chamber of Commerce', 900103: 'Slides on how well three processes of a processing center perform, worked out from its data', 900184: "A year of dialysis patients' lab results in a tracker, with the treatment changes that the orders call for",
        900111: 'A thermal analysis of a heat shield panel: report, plots and a verdict', 900196: 'An Excel recap of cosmetics set sales and stock against expected sales', 900193: "A proposal for new order types in a sportswear company's order system", 900017: 'A negotiation strategy for a tail lamp supplier that wants to stop deliveries',
        900121: 'A tracking sheet and an email template for patients whose payments were declined', 900048: 'Slides on whether identity theft payouts fit the policy, and what to do about it', 900197: "A one-page Excel recap of a retailer's makeup sales in 2023", 900095: 'A short training document on overcoming objections in bridal sales', 900137: 'An Excel table and chart of stock levels for five best-selling fragrances'}      # one line for the list; without one the page shows the start of the request
PIC = {'.png', '.jpg', '.jpeg', '.gif', '.webp', '.bmp', '.tif', '.tiff'}; SOUND = {'.mp3', '.wav', '.ogg', '.mp4', '.webm'}


def pdf_of(src, tmp):
    f = 'pdf:calc_pdf_Export:{"SinglePageSheets":{"type":"boolean","value":"true"}}' if src.suffix.lower() in ('.xlsx', '.xlsm', '.xls', '.ods') else 'pdf'      # a sheet stays in one piece instead of being cut into printed pages
    subprocess.run(['soffice', f'-env:UserInstallation=file://{tmp}/prof', '--headless', '--convert-to', f, '--outdir', str(tmp), str(src)], capture_output=True, timeout=240); p = tmp / (src.stem + '.pdf')
    if not p.exists() and src.suffix.lower() in ('.docx', '.odt', '.rtf'):      # a file LibreOffice cannot open: through pandoc
        c = tmp / 'copy.docx'; subprocess.run(['pandoc', str(src), '-o', str(c)], capture_output=True, timeout=120)
        if c.exists(): subprocess.run(['soffice', f'-env:UserInstallation=file://{tmp}/prof', '--headless', '--convert-to', 'pdf', '--outdir', str(tmp), str(c)], capture_output=True, timeout=240); p = tmp / 'copy.pdf'
    return p if p.exists() else None


def put(im, dest, q=74):
    im = im.convert('RGB')
    if im.width > WIDE: im = im.resize((WIDE, round(im.height * WIDE / im.width)), Image.LANCZOS)
    cut = im.height > TALL; im = im.crop((0, 0, im.width, TALL)) if cut else im; dest.parent.mkdir(parents=True, exist_ok=True); im.save(dest, 'WEBP', quality=q, method=5); return [im.width, im.height], cut


def show(src, name, out, rel):
    """one file -> what the page shows of it"""
    e = src.suffix.lower(); r = dict(name=name, size=src.stat().st_size, pages=[]); base = hashlib.sha1(name.encode()).hexdigest()[:8]
    if e in PIC:
        im = Image.open(src); im = im.convert('RGBA') if im.mode in ('P', 'LA', 'RGBA') else im; bg = Image.new('RGB', im.size, 'white'); bg.paste(im, mask=im.split()[-1] if im.mode == 'RGBA' else None); wh, cut = put(bg, out / rel / f'{base}.webp', 82); r['pages'].append([f'{rel}/{base}.webp', *wh])
    elif e in SOUND: shutil.copy(src, out / rel / f'{base}{e}'); r['media'] = f'{rel}/{base}{e}'
    elif e in PLAIN: (out / rel).mkdir(parents=True, exist_ok=True); (out / rel / f'{base}.txt').write_text(src.read_text(errors='replace')[:400_000]); r['text'] = f'{rel}/{base}.txt'
    else:
        with tempfile.TemporaryDirectory() as t:
            t = pathlib.Path(t); pdf = src if e == '.pdf' else pdf_of(src, t)
            if pdf:
                d = pymupdf.open(pdf); r['of'] = len(d); sheet = e in ('.xlsx', '.xlsm', '.xls', '.ods')
                for k in range(min(len(d), MOST)):
                    pg = d[k]; b = pg.rect; clip = None
                    if sheet:      # only the part with something on it
                        bb = pymupdf.Rect()
                        for x in pg.get_bboxlog(): bb |= pymupdf.Rect(x[1])
                        if bb.is_empty: continue
                        clip = pymupdf.Rect(b.x0, b.y0, min(b.x1, bb.x1 + 12), min(b.y1, bb.y1 + 12))
                    w = (clip or b).width; z = min(3.0, (WIDE if not sheet else min(2200, max(WIDE, w * 1.25))) / w); h = (clip or b).height
                    if h * z > TALL: clip = pymupdf.Rect((clip or b).x0, (clip or b).y0, (clip or b).x1, (clip or b).y0 + TALL / z); r['cut'] = True
                    pm = pg.get_pixmap(matrix=pymupdf.Matrix(z, z), clip=clip); im = Image.open(io.BytesIO(pm.tobytes('png'))).convert('RGB')
                    if sheet:      # no empty paper to the right and below
                        bb = ImageChops.difference(im, Image.new('RGB', im.size, 'white')).getbbox()
                        if not bb: continue
                        im = im.crop((0, 0, min(im.width, bb[2] + 16), min(im.height, bb[3] + 16)))
                        if im.width < 700 and clip.width * z > im.width * 1.4: zz = min(3.0, z * 1.8); im = im.resize((round(im.width * zz / z), round(im.height * zz / z)), Image.LANCZOS) if im.height * zz / z <= TALL else im
                    f = out / rel / f'{base}_{k + 1}.webp'; f.parent.mkdir(parents=True, exist_ok=True); im.save(f, 'WEBP', quality=74, method=5); r['pages'].append([f'{rel}/{base}_{k + 1}.webp', im.width, im.height])
                if sheet:
                    try: import openpyxl; r['sheets'] = [w.title for w in openpyxl.load_workbook(src, read_only=True).worksheets if w.sheet_state == 'visible'][:len(r['pages'])]
                    except Exception: pass
    return r


def files(d): return sorted((p for p in d.rglob('*') if p.is_file() and not p.name.startswith('note.md') and p.name[0] != '.'), key=lambda p: str(p).lower())


def main():
    a = argparse.ArgumentParser(); a.add_argument('out'); a.add_argument('--pairs', type=int, default=12); a = a.parse_args(); out = pathlib.Path(a.out); (out / 'w').mkdir(parents=True, exist_ok=True); items = []; key = {}; orig = {}
    for i in [i for i in P.finished('gdp') if P.there('gdp', i, 'real')][:a.pairs]:
        p, q = (P.Piece(f'gdp/{i}/{v}').ready() for v in ('human', 'real')); n = 'p' + hashlib.sha1(f'rating:{i}'.encode()).hexdigest()[:5]; flip = int(hashlib.sha1(f'xy:{i}'.encode()).hexdigest(), 16) % 2; x, y = (q, p) if flip else (p, q); key[n] = dict(set='gdp', task=i, x=x.v, y=y.v); it = dict(id=n, kind='pair', job=p.job, about=p.occ['desc'], gist=GIST.get(i, ''), request=(p.base / 'a/assignment/brief.md').read_text().strip(), inputs=[], x=[], y=[], found={k: [m['what'] for m in w.ours()['c']['mistakes']] for k, w in (('x', x), ('y', y))}); src = p.base / 'a/assignment/inputs'
        for part, d in (('inputs', src), ('x', x.dir / 'sub'), ('y', y.dir / 'sub')):
            for k, f in enumerate(files(d)):
                r = show(f, str(f.relative_to(d)), out, f'w/{n}/{part[0]}'); it[part].append(r); orig[f'{n}/{part}/{k}'] = str(f); c = d.parent / 'views' / (re.sub(r'[^A-Za-z0-9._-]+', '_', str(f.relative_to(d))) + '.txt')
                if part != 'inputs' and f.suffix.lower() in ('.xlsx', '.xlsm') and c.exists(): t = out / f'w/{n}/{part[0]}' / (hashlib.sha1(f.name.encode()).hexdigest()[:8] + '_cells.txt'); t.write_text(c.read_text()[:600_000]); r['cells'] = str(t.relative_to(out)); r['formulas'] = c.read_text().count(' [=')
        items.append(it); print(n, i, it['job'], *(f"{part}: {len(it[part])} files, {sum(len(r['pages']) for r in it[part])} pictures" for part in ('inputs', 'x', 'y')), flush=True)
    (out / 'data.json').write_text(json.dumps(dict(question=P.QUESTION, items=items), ensure_ascii=False, indent=1)); (out.parent / 'key.json').write_text(json.dumps(key, indent=1)); (out.parent / 'originals.json').write_text(json.dumps(orig, indent=1))
    fs = [f for f in out.rglob('*') if f.is_file()]; print(len(fs), 'files', round(sum(f.stat().st_size for f in fs) / 1e6, 1), 'MB')


if __name__ == '__main__': main()
