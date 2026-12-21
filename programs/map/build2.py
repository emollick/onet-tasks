"""Pack finished tasks into the files the site loads, for both kinds of assignment.
usage: build2.py <records root> <site dir> [--repack] [--about f.html] [--lede text] [--findings f.json] [--pro f.json]
Records are <root>/e/<task id>/ (everyday) and <root>/h/<task id>/ (demanding), each with rec.json, th.webp, p*.webp and perhaps audio.mp3 (siterec2.py).
Page sheets (img/a*) and text chunks (data/e*, data/h*) only ever grow, so an update uploads little. A task that was graded again gets a new text but keeps its pictures. A chunk that is mostly out of date, or never was full, is dissolved, and files that nothing points at any more are removed. --repack starts over. Thumbnails (img/t*) are packed again in map order."""
import argparse, collections, functools, hashlib, json, pathlib, re, statistics as st, sys
W = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(W))
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFont
import times
from state import GOING
ap = argparse.ArgumentParser(); ap.add_argument('rec'); ap.add_argument('site'); ap.add_argument('--repack', action='store_true'); ap.add_argument('--about', default=''); ap.add_argument('--lede', default=''); ap.add_argument('--findings', default=''); ap.add_argument('--pro', default=''); ap.add_argument('--base', type=int, default=0, help='with --repack: number the new files from here, so that none replaces a published one')
A = ap.parse_args(); REC = pathlib.Path(A.rec); SITE = pathlib.Path(A.site); (SITE / 'img').mkdir(parents=True, exist_ok=True); (SITE / 'data').mkdir(exist_ok=True)
D = json.load(open(W / 'onet.json')); T = {t['id']: t for t in D['tasks']}; SW, SHH = 4096, 4090; PERCHUNK = dict(e=48, h=40)  # tasks per file of texts: one version on claude.ai holds at most 512 files
# BUDGET, COVER, FONT, lead() and slim() are also read from this file by the public copy's tool (/mnt/shared/netlify/tool/team.py): keep their names
BUDGET = dict(e=3, h=3, four=4); TW, TH = 288, 232; SIZE = (700, 900)
WG = {}
for l in open(next(p for p in (W / 'wages.jsonl', pathlib.Path('/home/study/onetmap/wages.jsonl')) if p.exists())): r = json.loads(l); WG[r['code']] = r
LED = SITE.parent / (SITE.name + '_pack.json'); HIGH = SITE.parent / (SITE.name + '_high.json'); top = max([A.base, *(json.load(open(HIGH)).values() if HIGH.exists() else [])])  # a name that was ever used is never used again: browsers keep these files for a year
L = json.load(open(LED)) if LED.exists() and not A.repack else dict(chunk={}, na=top, nc=dict(e=top, h=top))
if A.repack:
    for p in list((SITE / 'img').glob('*.webp')) + list((SITE / 'data').glob('[eh][0-9]*.json')): p.unlink()


class Sheet:
    """Fills sheets row by row, writes each when full."""
    def __init__(s, kind, n): s.kind = kind; s.n = n; s.items = []; s.x = s.y = s.row = 0
    def put(s, im):
        w, h = im.size
        if s.x + w > SW: s.x = 0; s.y += s.row; s.row = 0
        if s.y + h > SHH and s.items: s.flush()
        r = [s.x, s.y, w, h, f'{s.kind}{s.n}']; s.items.append((im, s.x, s.y)); s.x += w; s.row = max(s.row, h); return r
    def flush(s):
        if not s.items: return
        im = Image.new('RGB', (max(x + i.width for i, x, y in s.items), max(y + i.height for i, x, y in s.items)), 'white')
        for i, x, y in s.items: im.paste(i, (x, y))
        im.save(SITE / 'img' / f'{s.kind}{s.n}.webp', quality=40, method=6); s.n += 1; s.items = []; s.x = s.y = s.row = 0


def page(p):
    im = Image.open(p).convert('RGB'); w = SIZE[im.width > im.height]
    if im.width > w: im = im.resize((w, max(1, round(im.height * w / im.width))), Image.LANCZOS)
    return im if im.height < 2200 else im.crop((0, 0, im.width, 2200))


COVER = re.compile(r'cover|(^|_)notes?(_|$)|letter_to|memo_to|transmittal|readme')
def lead(fs):
    """The main piece first: covering notes after it, and single parts after the score."""
    def late(f): n = re.sub(r'[^a-z0-9]+', '_', f['n'].lower().rsplit('.', 1)[0]); return 2 if COVER.search(n) else 1 if re.search(r'(^|_)parts?(_|$)', n) else 0
    return sorted(fs, key=late)
def short(s, n): return s if len(s) <= n else s[:n].rsplit('\n', 1)[0].rstrip() + '\n… (the rest is not shown here)'
REST = '\n… (the rest is not shown here)'
ABBR = re.compile(r'(?:^|[\s(])(?:[A-Za-z]|Mr|Mrs|Ms|Dr|St|Nos?|Secs?|Figs?|vs|approx|max|min|incl|est|Inc|Co|Corp|Jr|Sr|Rev|Ave|e\.g|i\.e|a\.m|p\.m|U\.S|ft|in|sq|dept|pp?|art)\.$', re.I)
def whole(s, n):
    """At most n characters of a note, up to the end of a sentence if that keeps most of it, or else of a word, with a sign that there was more."""
    more = len(s) > n or s.endswith(REST); s = s.removesuffix(REST)[:n].rstrip()
    if not more: return s
    for m in reversed(list(re.finditer(r'[.!?][)"\'’”]*(?=\s+[A-Z0-9"\'(“‘])', s))):
        if m.end() < .6 * n: break
        if not ABBR.search(s[:m.start() + 1]): return s[:m.end()] + ' …'
    return re.sub(r'[\s,;:(–-]*\S*$', '', s) + ' …'
def alone(s):
    """the checker's reason without "Same point as report 2", since the page has no such numbers"""
    t = re.sub(r"^Same (?:\S+ )?(?:point )?as report \d+\s*[:.,;]\s*", '', s); return s if t == s else t[:1].upper() + t[1:]


SLIM = 2  # raise it when slim() changes: all files of texts are then written again, the pictures stay
def slim(r, k, pages):
    """Every file stays, but not every page: one page for each of the first files, the rest of the allowance to the leading ones."""
    fs = [f for f in r['files'] if f.get('pages')]; give = [0] * len(fs); left = pages
    for n in range(len(fs)):
        if left: give[n] = 1; left -= 1
    for n, f in enumerate(fs):
        more = min(left, len(f['pages']) - give[n]) if give[n] else 0; give[n] += more; left -= more
    for n, f in enumerate(fs):
        cut = len(f['pages']) - give[n]
        if cut > 0: f['pages'] = f['pages'][:give[n]]; f['morep'] = f.get('morep', 0) + cut
        if not f['pages']: del f['pages']
    for n, f in enumerate(r['files']):
        if 'text' in f: f['text'] = short(f['text'], (5200 if n == 0 else 2600) if not f.get('pages') else 2600)
        if 'sheets' in f: f['sheets'] = [dict(s, rows=[x[:10] for x in s['rows'][:26 if q == 0 else 12]], **({'more': 1} if len(s['rows']) > (26 if q == 0 else 12) or s.get('more') else {})) for q, s in enumerate(f['sheets'][:3 if n == 0 else 1])]
        if not any(x in f for x in ('sheets', 'pages', 'text', 'note')): f['note'] = 'Not pictured here.'
        f.pop('err', None)
    for n, f in enumerate(r['inputs']):
        if n > 5: f.pop('sheets', None); f.pop('text', None); f.pop('md', None); f['note'] = 'Not shown here.'
        if 'sheets' in f: f['sheets'] = [dict(n=s['n'], rows=[x[:7] for x in s['rows'][:8]], **({'more': 1} if len(s['rows']) > 8 or s.get('more') else {})) for s in f['sheets'][:1]]
        if 'text' in f: f['text'] = short(f['text'], 1000)
    r['tests'] = [whole(t, 260) for t in (r['tests'][:5] + r['tests'][12:16] if len(r['tests']) > 12 else r['tests'][:9])]; r['dropped'] = [[whole(a, 299), b] for a, b in r['dropped']]; r['brief'] = short(r['brief'], 5200); r['note'] = short(r['note'], 2600)
    if 'comp' in r: r['comp'] = [whole(x, 500) for x in r['comp']]
    return r


FONT = {k: ImageFont.truetype(p, 9) for k, p in (('mono', '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'), ('sans', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))}
def textthumb(f):
    """A small page drawn from the opening lines, for work that has no picture of its own."""
    im = Image.new('RGB', (216, TH), 'white'); d = ImageDraw.Draw(im); prose = f.get('md') or f['n'].lower().endswith(('.txt', '.eml', '.md')); font = FONT['sans' if prose else 'mono']; y = 10
    for raw in f.get('text', '').split('\n'):
        raw = raw.expandtabs(2).rstrip(); words = raw if not prose else re.sub(r'[#*`|>_]+', '', raw).strip(); lines = [words]
        if prose:
            lines = []; l = ''
            for w in words.split():
                if d.textlength((l + ' ' + w).strip(), font=font) > 194 and l: lines.append(l); l = w
                else: l = (l + ' ' + w).strip()
            lines.append(l)
        for l in lines[:6]:
            if y > TH - 14: return im
            d.text((11, y), l[:80], font=font, fill='#24343c'); y += 11.5
    return im


def thumb(key, r):
    """The face of a task on the map: its first pictured page, its first sheet, or its opening lines."""
    q = REC / key[0] / key[1:]; p = q / 'face.png'; src = q / 'rec.json'
    if p.exists() and p.stat().st_mtime >= src.stat().st_mtime: return p
    pg = next((f['pages'][0] for f in r['files'] if f.get('pages')), None) or r.get('thumb'); im = None
    if pg and (q / pg[0]).exists(): im = Image.open(q / pg[0]).convert('RGB')
    else:
        f = next((f for f in r['files'] if (f.get('text') or '').strip()), None)
        if f: im = textthumb(f)
    if im is None: return None
    if im.height > im.width * 1.45: im = im.crop((0, 0, im.width, round(im.width * 1.45)))
    if im.width > im.height * 2.4: im = im.crop((0, 0, round(im.height * 2.4), im.height))
    z = min(TW / im.width, TH / im.height, 1); im = im.resize((max(1, round(im.width * z)), max(1, round(im.height * z))), Image.LANCZOS) if z < 1 else im; im.save(p); return p


SAID = {k: json.loads(f.read_text()) if (f := pathlib.Path('/mnt/shared/regrade') / n / 'falls.json').exists() else {} for k, n in (('e', 'everyday'), ('h', 'demanding'))}  # complaints that the covering note answers (message.py): the task's page says so
TT = json.loads((pathlib.Path(__file__).resolve().parent / 'titles.json').read_text())  # titles written with capitals throughout, set in the usual way
HBY = {'h7376'}  # our model declined to estimate a person's hours, and another one stepped in, in all 15 tries. Everything else about the task is our model's own, so it stays, and its page says so
ONLY = {'claude-opus-5-6'}; RC = {}; LOST = []; mixed = []; late = []; wait = []; TM = {}
ASK = {k: {r['id']: r['message'] for r in map(json.loads, f.open())} if (f := pathlib.Path('/home/study/msg') / f'ask_{n}.jsonl').exists() else None for k, n in (('e', 'everyday'), ('h', 'demanding'))}  # does the request want something said in the reply? yes and maybe are graded again with the reply at hand (message.py), and only then shown
for k in 'eh':
    for p in (REC / k).iterdir() if (REC / k).exists() else []:
        if not (p / 'rec.json').exists() or not p.name.isdigit(): continue
        r = json.loads((p / 'rec.json').read_text())
        if set(r.get('models') or ONLY) - ONLY: mixed.append(k + p.name); continue  # another model did part of the work
        lost = (r.get('out') or 9e9) < 3000  # only a later message is there, the answer to a notice from its computer: the real one, written with the files, was not kept (claude -p --output-format json gives the last turn only)
        if ASK[k] is not None and not r.get('msg') and ASK[k].get(int(p.name)) != 'no': wait.append(k + p.name); continue
        t = times.of(r)
        if not t: late.append(k + p.name); continue  # nobody has said yet what is left to do
        TM[k + p.name] = t
        if p.name in SAID[k] and not r.get('msg') and not lost: r['said'] = [x['what'] for x in SAID[k][p.name]]
        if lost: r['note'] = '*The message that the AI wrote to go with these files was not kept. A small job was still running on its computer when it handed in the work. Later it was told that the job had ended, and this is its answer' + ('. The graders had only this answer.' if r.get('msg') else '.') + '*\n\n' + r['note']; LOST.append(k + p.name)
        if k + p.name in HBY: r['hby'] = 1
        r['files'] = lead(r['files']); r['dropped'] = [[a, alone(b)] for a, b in r['dropped']]; RC[k + p.name] = r
occ = lambda key: T[int(key[1:])]['occ']; keys = sorted(RC, key=lambda q: (q[0], occ(q), int(q[1:])))
SUM = {q: hashlib.sha1((json.dumps(RC[q], sort_keys=True) + json.dumps(TM[q], sort_keys=True, default=str)).encode()).hexdigest()[:10] for q in RC}; S_ = L.setdefault('sum', {})
FOUR = set(L.setdefault('four', sorted(q for q in L['chunk'] if q[0] == 'h')))  # the first round of demanding tasks has four pages of each, later ones have three: all pictures together may take 1 GB on claude.ai
odd = [q for q in L['chunk'] if q in S_ and q in SUM and S_[q] != SUM[q]]; OLD = {}  # graded again, or two machines finished the same task
for q in odd: OLD[q] = L['chunk'].pop(q)
if odd: print(len(odd), 'changed since they were packed, packed again:', *odd[:8], '…' if len(odd) > 8 else '')
if L.get('slim') != SLIM: OLD.update({q: L['chunk'].pop(q) for q in [q for q in L['chunk'] if q in RC]}); L['slim'] = SLIM; print('all texts are packed again')
@functools.lru_cache(None)
def entries(k, n): p = SITE / 'data' / f'{k}{n}.json'; return json.loads(p.read_text()) if p.exists() else {}
live = collections.Counter((q[0], n) for q, n in L['chunk'].items() if q in RC); away = []
for k in 'eh':
    more = sum(q[0] == k and q not in L['chunk'] for q in keys); few = [(int(p.stem[1:]), p) for p in (SITE / 'data').glob(k + '[0-9]*.json') if live[k, int(p.stem[1:])] <= .6 * PERCHUNK[k]]  # too little of it still holds, or it was never full: what does goes into a new one
    if len(few) == 1 and not more and live[k, few[0][0]] == len(entries(k, few[0][0])): continue  # nothing to join it with
    for n, p in few: away.append(p); OLD.update({q: L['chunk'].pop(q) for q in [q for q, m in L['chunk'].items() if q[0] == k and m == n and q in RC]})
if away: print(len(away), 'files of texts dissolved')
S_.update(SUM)
gone = [q for q in L['chunk'] if q not in RC]; new = [q for q in keys if q not in L['chunk']]
with ThreadPoolExecutor(4) as ex: faces = dict(zip(keys, ex.map(lambda q: thumb(q, RC[q]), keys)))
a = Sheet('a', L['na']); chunk = {}
DROP = ('answers', 'verdict', 'emp', 'deliv', 'id', 'level', 'thumb', 'title', 'out', 'cost', 'models', 'tries', 'ext', 'inext', 'planted', 'time', 'person', 'twins', 'hours', 'late', 'fix')
def clock(t, r): return dict(left=[[round(m, 1), x['why'], x['todo']] for m, x in t['votes']], **(dict(fix=[[round(m, 1), v] for m, v in t['fix']]) if t.get('fix') else {}), hrs=sorted(x[0] for x in r['person']), read=t['reading'])  # fix: the judges left nothing to do, but confirmed mistakes have to be put right (judge5.py)
def close(k):
    global chunk
    if chunk: (SITE / 'data' / f'{k}{L["nc"][k]}.json').write_text(json.dumps(chunk, ensure_ascii=False, separators=(',', ':'))); L['nc'][k] += 1; chunk = {}
last = None; kept_ = 0
for q in new:
    k = q[0]
    if last and k != last: close(last)
    last = k; r = slim(json.loads(json.dumps(RC[q])), k, BUDGET['four' if q in FOUR else k]); d = REC / k / q[1:]; was = entries(k, OLD[q]).get(q[1:]) if q in OLD else None; look = lambda x: (x['secs'], [(f['n'], len(f.get('pages', []))) for f in x['files']])
    if was and look(was) == look(r):  # the same attempt, graded again: its pictures are there
        for f, o in zip(r['files'], was['files']):
            if 'pages' in f: f['pages'] = o['pages']
        kept_ += 1
    else:
        for f in r['files']:
            if 'pages' in f: f['pages'] = [a.put(page(d / p[0])) for p in f['pages']]
    L['chunk'][q] = L['nc'][k]; chunk[q[1:]] = {**{x: v for x, v in r.items() if x not in DROP and v is not None}, **clock(TM[q], RC[q])}
    if len(chunk) >= PERCHUNK[k]: close(k)
if last: close(last)
a.flush(); kept = set()
for p in away: p.unlink()
used = {p[4] for f in (SITE / 'data').glob('[eh][0-9]*.json') for i, x in json.loads(f.read_text()).items() if L['chunk'].get(f.stem[0] + i) == int(f.stem[1:]) for y in x['files'] for p in y.get('pages', [])}; bare = [p for p in (SITE / 'img').glob('a*.webp') if p.stem not in used]
for p in bare: p.unlink()
print(f'{kept_} tasks keep their pictures, {len(bare)} sheets of pictures that nothing shows any more removed')
for q in keys:
    m = REC / q[0] / q[1:] / 'audio.mp3'
    if m.exists(): (SITE / 'audio').mkdir(exist_ok=True); kept.add(q + '.mp3'); o = SITE / 'audio' / f'{q}.mp3'; o.exists() and o.stat().st_size == m.stat().st_size or o.write_bytes(m.read_bytes())
for o in (SITE / 'audio').glob('*.mp3'): o.name in kept or o.unlink()
L['na'] = a.n; json.dump(L, open(LED, 'w')); h_ = json.load(open(HIGH)) if HIGH.exists() else {}; json.dump({q: max(h_.get(q, 0), v) for q, v in (('a', a.n), ('e', L['nc']['e']), ('h', L['nc']['h']))}, open(HIGH, 'w'))

# thumbnails, in map order
M = json.load(open(SITE / 'data/map.json')); pos = {t: (M['q'][n] + M['r'][n] / 2, M['r'][n] * .866) for n, t in enumerate(M['id'])}; fam = {t: M['jobs'][M['j'][n]]['f'] for n, t in enumerate(M['id'])}; TSW, TSH = 2048, 2400
where = {}; old = {p.name for p in (SITE / 'img').glob('t*.webp')}; made = set(); cur = []; x = y = row = 0
def flush():
    global cur, x, y, row
    if not cur: return
    im = Image.new('RGB', (max(c[1] + c[3] for c in cur), max(c[2] + c[4] for c in cur)), 'white')
    for q, cx, cy, w, h in cur: im.paste(Image.open(faces[q]).convert('RGB'), (cx, cy))
    key = 't' + hashlib.sha1(im.tobytes()).hexdigest()[:8]; made.add(key + '.webp')
    if key + '.webp' not in old: im.save(SITE / 'img' / (key + '.webp'), quality=56, method=4)
    for q, *r in cur: where[q] = [*r, key]
    cur = []; x = y = row = 0
for k in 'eh':
    for q in sorted((q for q in keys if q[0] == k and faces[q]), key=lambda q: (fam[int(q[1:])], round(pos[int(q[1:])][0] / 11), pos[int(q[1:])][1])):
        w, h = Image.open(faces[q]).size
        if x + w > TSW: x = 0; y += row; row = 0
        if y + h > TSH: flush()
        cur.append((q, x, y, w, h)); x += w; row = max(row, h)
    flush()
for n in old - made: (SITE / 'img' / n).unlink()

jobs = {}
for c, o in D['occ'].items():
    if o['tasks']: m = re.search(r'data for ([^.]+?)\.', WG.get(c, {}).get('note') or ''); jobs[c] = [o['desc'], m.group(1) if m else None]
(SITE / 'data/jobs.json').write_text(json.dumps(jobs, ensure_ascii=False, separators=(',', ':')))
def row_of(q):
    r = RC[q]; m = sum(x[1] for x in r['mistakes']); return [m, sorted(v['better'] for v in r['votes'])[1], TT.get(q, r['title']), L['chunk'][q], where.get(q), round(r['secs'] / 60, 1), TM[q]['h'], len(r['mistakes']) - m, TM[q]['left'], TM[q]['none'], round(TM[q]['reading'])]
out = {k: {q[1:]: row_of(q) for q in keys if q[0] == k} for k in 'eh'}
if A.pro: out['pro'] = json.load(open(A.pro))
NR = json.loads((W / 'noresult.json').read_text()); out['not'] = {k: {i: x['page'] for i, x in NR[k].items() if i not in out[k]} for k in 'eh'}  # computer tasks that were tried but will stay without a result, and why
out.update(lede=A.lede, about=open(A.about).read() if A.about else '')
if GOING: out['going'] = GOING
if A.about and (tw := pathlib.Path(A.about).parent / 'twice.json').exists(): out['twice'] = json.loads(tw.read_text())  # how often a second try gave the same answer (about2.py)
if A.findings: f = json.load(open(A.findings)); out['findings'] = 1; (SITE / 'data/findings.json').write_text(json.dumps(f, ensure_ascii=False, separators=(',', ':'))); out.update(tour=1) if f.get('tour') else None
if (pt := {n: k for n in ('tasks', 'left', 'mistakes', 'jobs') if (k := len([*(SITE / 'data').glob(f'{n}.csv'), *(SITE / 'data').glob(f'{n}.[0-9]*.csv')])) > 1}): out['parts'] = pt  # tables that lie there in parts, so that the page fetches them whole. export2.py, which writes the tables, says it again
(SITE / 'data/results.json').write_text(json.dumps(out, ensure_ascii=False, separators=(',', ':')))
sz = lambda g: round(sum(p.stat().st_size for p in SITE.glob(g)) / 1e6, 1)
for k in 'eh':
    v = list(out[k].values())
    if v: print(k, len(v), 'tasks in', len({T[int(i)]['occ'] for i in out[k]}), 'jobs; nothing left', sum(not x[8] for x in v), 'mean left', round(st.mean(x[8] for x in v), 1), 'hours', round(sum(x[6] for x in v)), '; mistakes that matter', dict(sorted(collections.Counter(x[0] for x in v).items())), 'better median', st.median(x[1] for x in v))
print(f'{len(new)} new, {len(gone)} gone, {len(mixed)} left out because another model helped {mixed[:8]}, {len(late)} without answers about time {late[:8]}, {len(wait)} wait for the second pass {wait[:8]}; {len(LOST)} without their message {sorted(LOST)}; pages {a.n} files {sz("img/a*.webp")} MB, thumbs {len(made)} files {sz("img/t*.webp")} MB, chunks {L["nc"]} {sz("data/[eh][0-9]*.json")} MB, results {sz("data/results.json")} MB')
