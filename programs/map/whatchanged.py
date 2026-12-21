"""What changed between two versions of the files that somebody handed in, as short passages to read.
usage: whatchanged.py <folder with the first version> <folder with the later version> <out.json>
out.json: {"f": [[name, state, places, passages], ...], "v": 1}. state: 0 the same, 1 changed, 2 new, 3 gone, 4 changed, but no comparison for this kind of file, 6 changed, but not in its words (layout, pictures). places: how many passages changed, also those not listed.
A passage: [where, [piece, ...]]; a piece begins with = (as it was), - (taken out) or + (put in). note.md is the message that came with the files.
Files with the same changes as another one (a PDF made from a Word file) come as [name, 5, places, name of the other one]."""
import collections, difflib, hashlib, json, pathlib, re, subprocess, sys, tempfile, warnings, zipfile
warnings.filterwarnings('ignore'); W = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(W)); sys.path.append('/home/study/onetcode')
TEXT = {'.md', '.txt', '.csv', '.tsv', '.json', '.py', '.js', '.ts', '.jsx', '.tsx', '.sql', '.r', '.sh', '.html', '.htm', '.css', '.xml', '.yaml', '.yml', '.eml', '.ics', '.svg', '.tex', '.java', '.c', '.cpp', '.h', '.cs', '.go', '.rs', '.rb', '.php', '.kt', '.swift', '.m', '.do', '.sas', '.ini', '.toml', '.cfg', '.log', '.musicxml', '.ly', '.abc', '.srt', '.vtt', '.geojson', '.kml', '.gpx', '.bib', '.rst', '.ipynb', '.vcf', '.st', '.nc', '.gcode', '.scad', '.tf', '.bat', '.ps1', '.mmd', '.dot', '.ged', '.scss', '.vue', '.conf', '.env', '.jsonl', '.ndjson'}
OTHER = {'.brf', '.dxf', '.ps', '.eps', '.pem', '.pfx', '.wkt', '.obj', '.stl', '.ply', '.hex'}  # text, but nothing that can be read
SHEET, SLIDE, WORD = {'.xlsx', '.xlsm'}, {'.pptx'}, {'.docx', '.odt'}; PLACES, CHARS, ALL = 10, 2600, 9000; MAXB = 4000


# ---------- files as lists of blocks: (where it stands, text)
def clean(t):
    t = re.sub(r'!\[[^\]]*\]\([^)]*\)|<img[^>]*>', '[picture]', t); t = re.sub(r'\[([^\]]+)\]\((?:[^()]|\([^()]*\))*\)', r'\1', t); t = re.sub(r'<br\s*/?>', ' ', t); t = re.sub(r'</?[a-zA-Z][^>]*>', '', t)
    t = re.sub(r'(?<!\\)(\*\*|__|~~|`)', '', t); t = re.sub(r'(?<![\\\w*])\*(?=\S)|(?<=\S)(?<!\\)\*(?![\w*])', '', t); t = re.sub(r'\\([!-/:-@\[-`{-~])', r'\1', t); t = t.replace('&nbsp;', ' ').replace('&amp;', '&').replace('&lt;', '<').replace('&gt;', '>')
    return re.sub(r'\s+', ' ', t).strip()
def md_blocks(s):
    out = []; head = ''; s = re.sub(r'<table\b.*?</table>', lambda m: '\n' + '\n'.join('| ' + ' | '.join(re.sub(r'\s+', ' ', c).strip() for c in re.findall(r'<t[dh]\b[^>]*>(.*?)</t[dh]>', r, re.S)) + ' |' for r in re.findall(r'<tr\b[^>]*>(.*?)</tr>', m[0], re.S)) + '\n', s, flags=re.S)
    for l in re.sub(r'\\\n', ' ', s).split('\n'):
        l = l.strip()
        if not l or re.fullmatch(r'[|\s:-]+|([-*_]\s*){3,}|<!-- -->', l): continue
        if (m := re.match(r'#{1,6}\s+(.*)', l)): head = clean(m[1]); out.append((head, head)); continue
        if l.startswith('|'): c = [clean(x) for x in re.split(r'(?<!\\)\|', l.strip('|'))]; l = ' | '.join(x for x in c if x)
        else: l = clean(re.sub(r'^([-*+]|\d+[.)])\s+|^(>\s*)+', '', l))
        if l: out.append((head, l))
    return out
def word(p):
    r = subprocess.run(['pandoc', str(p), '-t', 'gfm', '--wrap=none'], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=90)
    if r.returncode: raise ValueError('pandoc')
    return md_blocks(r.stdout.decode(errors='replace'))
def slides(p):
    from pptx import Presentation
    out = []
    def walk(shapes, n):
        for s in shapes:
            if getattr(s, 'shapes', None) is not None and s.shape_type == 6: walk(s.shapes, n); continue
            if s.has_text_frame: out.extend((f'Slide {n}', t) for q in s.text_frame.paragraphs if (t := re.sub(r'\s+', ' ', ''.join(r.text for r in q.runs)).strip()))
            if getattr(s, 'has_table', False) and s.has_table: out.extend((f'Slide {n}', t) for r in s.table.rows if (t := ' | '.join(re.sub(r'\s+', ' ', c.text).strip() for c in r.cells if c.text.strip())))
    for n, s in enumerate(Presentation(str(p)).slides, 1):
        walk(s.shapes, n)
        if s.has_notes_slide and s.notes_slide.notes_text_frame: out.extend((f'Slide {n}, speaker notes', t) for q in s.notes_slide.notes_text_frame.text.split('\n') if (t := re.sub(r'\s+', ' ', q).strip()))
    return out
def pdf(p):
    import pymupdf
    out = []
    for n, q in enumerate(pymupdf.open(p), 1):
        for b in q.get_text('blocks'):
            t = re.sub(r'\s+', ' ', re.sub(r'(?<=\w)-\n(?=[a-z])', '', b[4])).strip() if b[6] == 0 else ''
            if t and not re.fullmatch(r'(page )?\d+( of \d+)?', t, re.I): out.append((f'Page {n}', t))
    return out
def plain(p):
    s = p.read_text(errors='replace').replace('\r', '')
    if p.suffix.lower() == '.md': return md_blocks(s)
    if p.suffix.lower() in ('.html', '.htm') and not re.search(r'<script\b(?![^>]*\bsrc=)', s) or p.suffix.lower() == '.htm':
        t = re.sub(r'<(style|script)\b.*?</\1>', '', s, flags=re.S | re.I); t = re.sub(r'</(p|div|h\d|li|tr|td|th|section|header|footer|table)>|<br\s*/?>', '\n', t, flags=re.I)
        return [('', x) for l in t.split('\n') if (x := clean(l))]
    if p.suffix.lower() in ('.txt', '.eml'): return [('', x) for q in s.split('\n') if (x := re.sub(r'\s+', ' ', q).strip())]
    return [(f'Line {n}', l.rstrip()) for n, l in enumerate(s.split('\n'), 1) if l.strip()]


# ---------- two lists of blocks -> passages
TOK = re.compile(r'\s+'); words = lambda t: TOK.split(t.strip())
def pieces(a, b):
    """two texts, word by word -> pieces; small islands that stayed the same between two changes are taken into them"""
    A, B = words(a), words(b); ops = [list(o) for o in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes()]; out = []
    for k, (t, i, j, m, n) in enumerate(ops):
        if t == 'equal' and 0 < k < len(ops) - 1 and (j - i < 2 or j - i < 4 and sum(len(w) for w in A[i:j]) < 12): t = 'replace'; ops[k][0] = t
        if t != 'equal' and out and out[-1][0] != 'equal': out[-1][2] = j; out[-1][4] = n
        else: out.append([t if t == 'equal' else 'change', i, j, m, n])
    r = []
    for k, (t, i, j, m, n) in enumerate(out):
        if t == 'equal':
            w = A[i:j]; first, last = k == 0, k == len(out) - 1
            if first and len(w) > 14: w = ['…'] + w[-12:]
            elif last and len(w) > 14: w = w[:12] + ['…']
            elif not first and not last and len(w) > 24: w = w[:10] + ['…'] + w[-10:]
            r.append('=' + ' '.join(w))
        else:
            if j > i: r.append('-' + shorten(' '.join(A[i:j])))
            if n > m: r.append('+' + shorten(' '.join(B[m:n])))
    return r
def shorten(t, n=420):
    return t if len(t) <= n else t[:n].rsplit(' ', 1)[0] + ' …'
def like(a, b):
    A, B = collections.Counter(words(a.lower())), collections.Counter(words(b.lower())); s = sum((A & B).values()); return 2 * s / (sum(A.values()) + sum(B.values()) or 1)
def compare(A, B):
    """lists of (where, text) -> passages [where, pieces, how many words changed]"""
    A, B = A[:MAXB], B[:MAXB]; ta, tb = [x[1] for x in A], [x[1] for x in B]; gone, came = collections.Counter(ta) - collections.Counter(tb), collections.Counter(tb) - collections.Counter(ta); out = []
    for t, i, j, m, n in difflib.SequenceMatcher(None, ta, tb, autojunk=False).get_opcodes():
        if t == 'equal': continue
        old, new = [k for k in range(i, j)], [k for k in range(m, n)]; pair = {}; at = 0
        for k in new:  # a block that was reworded keeps its partner, in order
            best = max(((like(ta[q], tb[k]), -q) for q in old[at:at + 40]), default=(0, 0))
            if best[0] >= .4: pair[k] = -best[1]; at = old.index(-best[1]) + 1
        used = set(pair.values()); q = iter([x for x in old if x not in used]); rest = [x for x in old if x not in used]
        for k in new:
            while rest and k in pair and rest[0] < pair[k]: x = rest.pop(0); drop(out, A[x], gone)
            if k in pair: p = pieces(ta[pair[k]], tb[k]); w = sum(len(words(s[1:])) for s in p if s[0] != '='); w and out.append([B[k][0], p, w])
            elif came[tb[k]] > 0: came[tb[k]] -= 1; out.append([B[k][0], ['+' + shorten(tb[k])], len(words(tb[k]))])
        for x in rest: drop(out, A[x], gone)
    return out
def drop(out, x, gone):
    if gone[x[1]] > 0: gone[x[1]] -= 1; out.append([x[0], ['-' + shorten(x[1])], len(words(x[1]))])


# ---------- spreadsheets, row by row
def shown(c):
    v = c.value; f = c.number_format or ''
    if v is None: return ''
    if isinstance(v, bool): return str(v).upper()
    if isinstance(v, (int, float)):
        if v != v: return ''
        if '%' in f: return f'{100 * v:.{min(2, len(f.split(".")[1].split("%")[0])) if "." in f else 0}f}%'
        s = f'{v:,.2f}' if '.0' in f and abs(v) < 1e12 and v != int(v) else f'{v:,.0f}' if v == int(v) and abs(v) >= 10000 and abs(v) < 1e15 and ',' in f else f'{v:.0f}' if v == int(v) and abs(v) < 1e15 else f'{round(v, 4)}'
        return ('$' if '$' in f else '') + s
    if hasattr(v, 'strftime'): return v.strftime('%Y-%m-%d') if not getattr(v, 'hour', 0) and not getattr(v, 'minute', 0) else v.strftime('%Y-%m-%d %H:%M')
    return re.sub(r'\s+', ' ', str(v)).strip()
def cut(c):
    """a row without the empty cells at its end: a sheet that only became wider has not changed"""
    while c and not c[-1]: c.pop()
    return c
def book(p):
    import openpyxl
    try: from views import recalc
    except ImportError: recalc = lambda s, t: s
    with tempfile.TemporaryDirectory() as t: wb = openpyxl.load_workbook(recalc(p, pathlib.Path(t)), data_only=True)
    raw = openpyxl.load_workbook(p); out = {}; F = {}
    for ws in wb.worksheets:
        R = []
        for r in ws.iter_rows(max_row=min(ws.max_row, 3000), max_col=min(ws.max_column, 60)): c = cut([shown(x) for x in r]); c and R.append((r[0].row, c))
        out[ws.title] = R
    for ws in raw.worksheets: F[ws.title] = {c.coordinate: c.value for r in ws.iter_rows(max_row=min(ws.max_row, 3000), max_col=60) for c in r if isinstance(c.value, str) and c.value.startswith('=')}
    return out, F
LET = lambda n: (chr(64 + (n // 26)) if n >= 26 else '') + chr(65 + n % 26)
def heads(R):
    """the names of the columns: from the first row of at least three words without numbers"""
    for n, (_, c) in enumerate(R[:15]):
        f = [x for x in c if x]
        if len(f) > 2 and all(len(x) < 45 for x in f) and not any(re.fullmatch(r'[$-]?[\d,.]+%?', x) for x in f): return c
    return []
def sheets(a, b):
    (A, FA), (B, FB) = book(a), book(b); out = []; n = 0
    for s in B:
        if s not in A: n += 1; out.append([f'New sheet “{s}”', ['+' + shorten(' / '.join(' | '.join(x for x in c if x) for _, c in B[s][:6]))], 40]); continue
        ra, rb = A[s], B[s]; H = heads(rb); ka, kb = [tuple(c) for _, c in ra], [tuple(c) for _, c in rb]
        for t, i, j, m, e in difflib.SequenceMatcher(None, ka, kb, autojunk=False).get_opcodes():
            if t == 'equal': continue
            old = list(range(i, j)); k_ = []
            for k in range(m, e):
                cand = [(sum(x == y and x != '' for x, y in zip(ka[q], kb[k])) / max(1, sum(1 for x in kb[k] if x)) + (.3 if ka[q][0] == kb[k][0] != '' else 0), -q) for q in old[:60]]; best = max(cand, default=(0, 0)); q = -best[1] if best[0] >= .34 or (best[0] > 0 and j - i == e - m) else None
                if q is None and j - i == e - m and old and old[0] - i == k - m and sum(1 for x in kb[k] if x) < 3: q = old[0]
                if q is not None:
                    for x in [x for x in old if x < q]: k_.append((None, x)); old.remove(x)
                    old.remove(q)
                k_.append((k, q))
            k_ += [(None, x) for x in old]
            for k, q in k_:
                n += 1
                if k is None: out.append([f'{s}, row {ra[q][0]}', ['-' + shorten(' | '.join(x for x in ka[q] if x), 260)], 8]); continue
                if q is None: out.append([f'{s}, row {rb[k][0]}', ['+' + shorten(' | '.join(x for x in kb[k] if x), 260)], 12]); continue
                p = []; x = ka[q]; y = kb[k]; L = max(len(x), len(y)); x = list(x) + [''] * (L - len(x)); y = list(y) + [''] * (L - len(y)); name = next((v for c, v in enumerate(y[:3]) if v and v == x[c]), '')
                for c in range(L):
                    if x[c] == y[c]: continue
                    h = H[c] if c < len(H) and H[c] and H[c] not in (x[c], y[c]) else 'column ' + LET(c); p.append('=' + ('; ' if p else '') + h + ':')
                    if len(x[c]) > 60 and len(y[c]) > 60: p += pieces(x[c], y[c])
                    else: p += ['-' + shorten(x[c], 200)] * bool(x[c]) + ['+' + shorten(y[c], 200)] * bool(y[c])
                if not p: n -= 1; continue
                out.append([f'{s}, row {rb[k][0]}' + (f' ({shorten(name, 60)})' if name and not re.fullmatch(r'[\d.,$%-]+', name) else ''), p, sum(len(v) for v in p if v[0] != '=') / 6])
        f = sum(FA.get(s, {}).get(c) != v for c, v in FB.get(s, {}).items() if c in FA.get(s, {})); same = ka == kb
        if f and same: n += 1; out.append([s, [f'=The formulas changed in {f} {"cell" if f == 1 else "cells"}, their results did not.'], 6])
    for s in A:
        if s not in B: n += 1; out.append([f'Sheet “{s}”', ['-The sheet was taken out.'], 10])
    return out


# ---------- a whole folder
def pick(P, room):
    """at most PLACES passages of a file and about CHARS signs, the larger changes first, in the order of the file. The same change made in many places is listed once or twice"""
    size = lambda p: len(p[0]) + sum(len(x) for x in p[1]); take = []; n = 0; new = lambda p: ' '.join(re.sub(r'\d+', '0', x[1:]) for x in p[1] if x[0] != '=')
    for k in sorted(range(len(P)), key=lambda k: -min(P[k][2], 40))[:400]:
        if len(take) >= PLACES or n + size(P[k]) > min(CHARS, room) and take: continue
        if sum(like(new(P[k]), new(P[q])) > .7 for q in take) > 1: continue
        take.append(k); n += size(P[k])
    return [[P[k][0], P[k][1]] for k in sorted(take)], n
def files(d): return {str(p.relative_to(d)): p for p in sorted(d.rglob('*')) if p.is_file() and '__pycache__' not in p.parts and not p.name.startswith('.')}
digest = lambda p: hashlib.sha1(p.read_bytes()).hexdigest()
def guess(gone, new):
    """a file that only got another name"""
    out = {}
    for n in list(new):
        c = [(difflib.SequenceMatcher(None, g.lower(), n.lower()).ratio(), g) for g in gone if pathlib.Path(g).suffix.lower() == pathlib.Path(n).suffix.lower() and g not in out.values()]; b = max(c, default=(0, ''))
        if b[0] > .6 or len(c) == 1 and len([x for x in new if pathlib.Path(x).suffix.lower() == pathlib.Path(n).suffix.lower()]) == 1 and b[0] > .3: out[n] = b[1]
    return out
def letters(p):
    """a kind of file we do not know: is it plain text?"""
    try: s = p.read_bytes().decode()
    except UnicodeDecodeError: return False
    return '\0' not in s and sum(c < ' ' and c not in '\n\r\t\f' for c in s[:20000]) == 0
def passages(a, b):
    e = b.suffix.lower()
    if e in SHEET: return sheets(a, b)
    if e in WORD: return compare(word(a), word(b))
    if e in SLIDE: return compare(slides(a), slides(b))
    if e == '.pdf': return compare(pdf(a), pdf(b))
    if max(a.stat().st_size, b.stat().st_size) < 3_000_000 and (e in TEXT or e not in OTHER and letters(a) and letters(b)): return compare(plain(a), plain(b))
    return None
def whatchanged(one, two):
    A, B = files(one), files(two); gone, new = [n for n in A if n not in B], [n for n in B if n not in A]; same_name = guess(gone, new); out = []; room = ALL; keys = {}
    rank = lambda n: (n == 'note.md', pathlib.Path(n).suffix.lower() == '.pdf', n)
    for n in sorted(B, key=rank):
        o = n if n in A else same_name.get(n)
        if o is None: out.append([n, 2, 0, []]); continue
        if digest(A[o]) == digest(B[n]): out.append([n, 0, 0, []] + ([o] if o != n else [])); continue
        try: P = passages(A[o], B[n])
        except Exception as x: P = None; print(n, repr(x)[:200], file=sys.stderr)
        if P is None: out.append([n, 4, 0, []]); continue
        if not P: out.append([n, 6 if pathlib.Path(n).suffix.lower() in SHEET | WORD | SLIDE | {'.pdf'} else 0, 0, []]); continue
        key = collections.Counter(w for p in P for x in p[1] if x[0] == '+' for w in words(x[1:])); twin = next((m for m, k in keys.items() if pathlib.Path(m).stem == pathlib.Path(n).stem and sum((k & key).values()) > .6 * sum(key.values())), None)
        if twin: out.append([n, 5, len(P), twin]); continue
        keys[n] = key; L, used = pick(P, max(room, 500)); room -= used; out.append([n, 1, len(P), L] + ([o] if o != n else []))
    out += [[n, 3, 0, []] for n in gone if n not in same_name.values()]
    return dict(f=out, v=1)


if __name__ == '__main__':
    r = whatchanged(pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])); pathlib.Path(sys.argv[3]).write_text(json.dumps(r, ensure_ascii=False, separators=(',', ':')))
