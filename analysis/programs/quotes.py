"""Are these words in these files? Run by show.py as a program of its own (python3 -I), because it opens files that others have made.
stdin: {"base": folder of the piece, "dir": folder of this version of the work, "quotes": [{"file": ..., "words": ...}]}   stdout: one of these for each quote
  file       the words stand in the file that was named (or in the version of it that was converted for reading)
  numbers    the words do not, but every number in them does (a cell that shows 1,250.00 and holds 1250)
  elsewhere  the words stand in another file of the folder
  picture    the named file holds no text that a program could read (a drawing, a photo, a scan, a sound)
  no         not found"""
import json, pathlib, re, subprocess, sys, zipfile
q = json.load(sys.stdin); BASE, DIR = pathlib.Path(q['base']), pathlib.Path(q['dir']); TEXT = {}
PICT = {'.png', '.jpg', '.jpeg', '.gif', '.webp', '.tif', '.tiff', '.bmp', '.mp3', '.wav', '.mp4', '.mov', '.ogg', '.flac', '.mid', '.midi', '.dwg', '.stl', '.step', '.stp'}
def plain(t): return re.sub(r'\s+', ' ', re.sub(r'[|*_`#>\\]+', ' ', t.translate({0x2018: "'", 0x2019: "'", 0x201c: '"', 0x201d: '"', 0x2013: '-', 0x2014: '-', 0x2212: '-', 0x2011: '-', 0xa0: ' ', 0x202f: ' ', 0x2009: ' ', 0xad: None, 0xfeff: None, 0x200b: None}))).strip().lower()
def nums(t): return {round(float(x), 4) for x in re.findall(r'\d+(?:\.\d+)?', re.sub(r'(?<=\d),(?=\d{3}(?!\d))', '', t))}
def strip(x, para): return re.sub(r'<[^>]+>', '', re.sub(rf'</{para}>|<w:tab/>|<w:br/>|<a:br/>', ' \n', x)).replace('&amp;', '&').replace('&lt;', '<').replace('&gt;', '>').replace('&quot;', '"').replace('&apos;', "'")
def raw(f):
    s = f.suffix.lower()
    try:
        if s in PICT or f.stat().st_size > 6e7: return ''
        if s == '.pdf': return '\n'.join(subprocess.run(['pdftotext', *o, str(f), '-'], capture_output=True, timeout=120).stdout.decode('utf-8', 'ignore') for o in (['-layout'], []))
        if s in ('.docx', '.docm', '.dotx', '.pptx', '.potx', '.ppsx'):
            z = zipfile.ZipFile(f); return '\n'.join(strip(z.read(n).decode('utf-8', 'ignore'), 'w:p' if n.startswith('word') else 'a:p') for n in z.namelist() if n.endswith('.xml') and n.split('/')[0] in ('word', 'ppt') and z.getinfo(n).file_size < 3e7)
        if s in ('.xlsx', '.xlsm', '.xltx'):
            import openpyxl, warnings; warnings.simplefilter('ignore'); o = []
            for d in (True, False):
                for w in openpyxl.load_workbook(f, data_only=d, read_only=False).worksheets:
                    for r in w.iter_rows():
                        v = [c.value for c in r if c.value is not None]
                        if v: o.append(' | '.join(x.strftime('%Y-%m-%d %m/%d/%Y %-m/%-d/%Y %B %-d, %Y') if hasattr(x, 'year') else f'{x:.6g} {x:,.2f} {x:,.0f} {100 * x:.1f}% {100 * x:.0f}%' if isinstance(x, float) else f'{x} {x:,}' if isinstance(x, int) and not isinstance(x, bool) else str(x) for x in v))
            return '\n'.join(o)
        if s == '.zip': z = zipfile.ZipFile(f); return '\n'.join([*z.namelist(), *(z.read(n).decode('utf-8', 'ignore') for n in z.namelist() if n.lower().endswith(('.txt', '.md', '.csv', '.json', '.py', '.xml', '.html', '.js', '.sql', '.r')) and z.getinfo(n).file_size < 1e7)])
        b = f.read_bytes(); return '' if b'\0' in b[:4000] else b.decode('utf-8', 'ignore')
    except Exception: return ''
def text(f):
    if f not in TEXT: t = raw(f); TEXT[f] = (plain(t), nums(plain(t)))
    return TEXT[f]
def holds(w, t):
    P = [p for p in (plain(x).strip(' ."\';,:') for x in re.split(r'\.\.\.|…|\[[^\]]*\]', w)) if p]; at = 0
    if not P: return False
    for p in P:
        k = t.find(p, at)
        if k < 0: return False
        at = k + len(p)
    return True
ROOTS = [(n, d) for n, d in (('inputs', BASE / 'a/assignment/inputs'), ('submission', DIR / 'sub'), ('views', DIR / 'views')) if d.is_dir()]; ALL = [f for _, d in ROOTS for f in d.rglob('*') if f.is_file() and f.name not in ('index.json',)] + [BASE / 'a/assignment/brief.md']
def named(n):
    n = n.strip().strip('./'); b = n.rsplit('/', 1)[-1].lower()
    if b in ('brief.md', 'brief', 'request'): return [BASE / 'a/assignment/brief.md']
    if b == 'message.md': return [DIR / 'sub/note.md']
    L = [f for r, d in ROOTS if n.startswith(r) for f in ALL if d in f.parents and f.name.lower() == b] or [f for f in ALL if f.name.lower() == b]; stem = b if b.count('.') < 2 else b.rsplit('.', 1)[0]
    return L + [f for f in ALL if (DIR / 'views') in f.parents and f not in L and f.name.lower().startswith(stem.rsplit('.', 1)[0])] if L else []
out = []
for x in q['quotes']:
    L = named(x['file']); w = x['words']; t = [text(f) for f in L]; n = nums(plain(w))
    if any(holds(w, a) for a, _ in t): out.append('file')
    elif n and any(n <= b for _, b in t): out.append('numbers')
    elif any(holds(w, text(f)[0]) for f in ALL if f not in L): out.append('elsewhere')
    elif L and not any(a for a, _ in t): out.append('picture')
    else: out.append('no')
print(json.dumps(out))
