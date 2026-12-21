"""Text in scanned pages and pictures, read by a program (tesseract), for the agents that read every assignment before it is published: they see files as text, so a court order that was handed over as a scan would pass them unseen.
text(path) gives the recognized text of a PDF's pages without text, or of a picture, '' if there is none. Kept by the file's checksum in ocr/. usage: ocr.py <working folder>     reads everything in the unpacked tasks that has not been read yet"""
import hashlib, io, json, multiprocessing as mp, os, pathlib, re, subprocess, sys, zipfile
W = pathlib.Path(__file__).resolve().parent.parent; KEEP = W / 'ocr'; PIC = {'.png', '.jpg', '.jpeg', '.tif', '.tiff', '.webp', '.bmp', '.gif'}; MOST = 400   # pages of one file
BOX = {'.docx', '.pptx', '.xlsx', '.xlsm', '.odt', '.epub', '.zip', '.eml'}   # files with pictures and scans inside


def read(im):
    """one picture (PIL). Small ones are enlarged, big ones made smaller, because the program likes letters of about 25 pixels"""
    from PIL import Image
    im = im.convert('L'); z = 1700 / max(im.size)
    if z < .9 or z > 1.3: im = im.resize((max(1, round(im.width * min(z, 3))), max(1, round(im.height * min(z, 3)))), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, 'PNG')
    try: r = subprocess.run(['tesseract', '-', '-', '--psm', '3', '-l', 'eng'], input=b.getvalue(), capture_output=True, timeout=120, env=dict(os.environ, OMP_THREAD_LIMIT='1'))
    except subprocess.TimeoutExpired: return ''
    return re.sub(r'\n{3,}', '\n\n', r.stdout.decode(errors='replace')).strip()


def seen(raw, e):
    """the texts in one PDF's pages without text, or in one picture"""
    from PIL import Image
    out = []
    if e == '.pdf':
        import pymupdf
        pymupdf.TOOLS.mupdf_display_errors(False); n = 0
        for i, g in enumerate(pymupdf.open(stream=raw, filetype='pdf')):
            if len(g.get_text().strip()) >= 60 or not (g.get_images() or len(g.get_drawings()) > 200): continue
            n += 1
            if n > MOST: break
            x = g.get_pixmap(dpi=max(40, min(200, round(72 * 1700 / max(g.rect.width, g.rect.height))))); t = read(Image.frombytes('RGB' if x.n >= 3 else 'L', (x.width, x.height), x.samples if x.n in (1, 3) else pymupdf.Pixmap(pymupdf.csRGB, x).samples))
            if len(t) > 25: out.append(f'[page {i + 1}]\n{t}')
    else:
        Image.MAX_IMAGE_PIXELS = None; im = Image.open(io.BytesIO(raw))
        if min(im.size) >= 200: t = read(im); out = [t] if len(t) > 25 else []
    return out


def inside(raw, e):
    """name and bytes of the pictures and PDFs in an Office file, an archive or a mail; small ones (logos, icons) and the thumbnail of Word's template are left out"""
    if e == '.eml':
        import email, email.policy
        for a in email.message_from_bytes(raw, policy=email.policy.default).walk():
            n = a.get_filename() or ''
            if pathlib.Path(n).suffix.lower() in PIC | {'.pdf'}: yield n, a.get_payload(decode=True) or b''
    else:
        z = zipfile.ZipFile(io.BytesIO(raw))
        for i in z.infolist():
            if pathlib.Path(i.filename).suffix.lower() in PIC | {'.pdf'} and 8000 < i.file_size < 2e8 and 'thumbnail' not in i.filename.lower(): yield i.filename, z.read(i)


def text(p):
    p = pathlib.Path(p); e = p.suffix.lower()
    if e not in PIC | BOX and e != '.pdf': return ''
    raw = p.read_bytes(); k = KEEP / (hashlib.sha256(raw).hexdigest()[:24] + '.json')
    if k.exists(): return json.loads(k.read_text())
    out = []
    try:
        for n, b in inside(raw, e) if e in BOX else [('', raw)]:
            try: x = seen(b, pathlib.Path(n).suffix.lower() if n else e)
            except Exception as y: print(p, n, repr(y)[:120], flush=True); continue
            out += ([f'[inside: {n}]'] if n and x else []) + x
    except Exception as x: print(p, repr(x)[:120], flush=True)
    s = '\n\n'.join(out); KEEP.mkdir(exist_ok=True); tmp = k.with_suffix(f'.{os.getpid()}'); tmp.write_text(json.dumps(s, ensure_ascii=False)); os.replace(tmp, k); return s


def job(p):
    try: return p, len(text(p))
    except FileNotFoundError: return p, 0   # moved to its place in the meantime (take_next.sh)


if __name__ == '__main__':
    sys.path.insert(0, str(pathlib.Path(__file__).parent)); import names as N
    F = [p for r in [*N.DIR.values(), 'run3_next'] if (W / 'x' / r).exists() for d in (W / 'x' / r).iterdir() for s in ('a/assignment/inputs', 'real/sub') if (d / s).exists() for p in (d / s).rglob('*') if p.is_file() and p.suffix.lower() in PIC | BOX | {'.pdf'}]; print(len(F), 'PDFs, pictures and files that can hold them', flush=True); n = m = 0
    with mp.Pool(int(sys.argv[2]) if len(sys.argv) > 2 else 3) as P:
        for p, c in P.imap_unordered(job, F, 4):
            n += 1; m += c > 0
            if n % 1000 == 0: print(n, 'looked at,', m, 'with text in pictures', flush=True)
    print('DONE', n, m)
