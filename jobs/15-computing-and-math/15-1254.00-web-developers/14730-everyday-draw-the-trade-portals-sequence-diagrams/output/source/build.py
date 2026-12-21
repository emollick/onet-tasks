#!/usr/bin/env python3
"""Draws the .puml files in this folder as one 11x17 PDF, in the SEQ-01 house style.

    pip install reportlab
    python3 build.py            -> ../SEQ-02-to-04-trade-portal.pdf

Reads the plain part of PlantUML's sequence syntax:
  participant "Name" as X [<<outside>>]     -> call   ->> hand-off   -->> answer
  activate / deactivate   alt / opt / loop / break / else / end
  note right|left : text            beside the message just above it
  note right of X : text            on its own line
  ||20||  extra space     \\n  new line     **bold**     autonumber N
Lines starting with '@ are for this script only (PlantUML sees a comment):
  '@ subtitle: grey line under the title
  '@ gap: X 2.0        make the space to the right of X twice as wide
"""
import re, sys
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

VERSION, DATE, BY = '1.0', '2026-12-11', ''      # title block. BY prints under the date
COMPANY, SYSTEM = 'Claverick Casting Co.', 'Trade Portal'

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / 'SEQ-02-to-04-trade-portal.pdf'
for n, f in (('R', ''), ('B', '-Bold'), ('I', '-Oblique')):
    pdfmetrics.registerFont(TTFont(n, str(HERE / 'fonts' / f'DejaVuSansCondensed{f}.ttf')))
W = pdfmetrics.stringWidth
INK, GREY, BLUE, PALE, NOTE = '#1F2933', '#7B8794', '#20558A', '#E8EFF7', '#FDF6D8'
X0, X1, TOP, FLOOR = 110, 1114, 669, 78          # first/last lifeline, box bottom, lowest lifeline end
BAR, FS, LH = 5, 9, 11
warnings = []


def parse(path):
    d = dict(file=path.name, parts=[], items=[], gaps={}, sub='', title='', start=1)
    for raw in path.read_text(encoding='utf-8').splitlines():
        s = raw.strip()
        if m := re.match(r"'@\s*(\w+):\s*(.*)", s):
            if m[1] == 'subtitle': d['sub'] = m[2]
            if m[1] == 'gap': k, v = m[2].split(); d['gaps'][k] = float(v)
        elif not s or s[0] in "'@!" or s.startswith(('skinparam', 'hide')): pass
        elif s.startswith('title '): d['title'] = s[6:]
        elif s.startswith('autonumber'): d['start'] = int((s.split() + ['1'])[1])
        elif m := re.match(r'participant "(.+?)" as (\w+)(.*)', s):
            d['parts'].append((m[2], m[1], '<<outside>>' in m[3]))
        elif m := re.match(r'(\w+) (-->>|->>|->) (\w+)\s*: (.*)', s):
            d['items'].append(('msg', m[1], m[2], m[3], m[4].split('\\n')))
        elif m := re.match(r'(activate|deactivate) (\w+)', s): d['items'].append((m[1], m[2]))
        elif m := re.match(r'(alt|opt|loop|break|else)\s+(.*)', s):
            d['items'].append(('else', m[2]) if m[1] == 'else' else ('open', m[1], m[2]))
        elif s == 'end': d['items'].append(('end',))
        elif m := re.match(r'note (right|left) of (\w+)\s*: (.*)', s):
            d['items'].append(('noteof', m[1], m[2], m[3].split('\\n')))
        elif m := re.match(r'note (right|left)\s*: (.*)', s):
            d['items'].append(('note', m[1], m[2].split('\\n')))
        elif m := re.match(r'\|\|(\d+)\|\|', s): d['items'].append(('space', int(m[1])))
        else: sys.exit(f'{path.name}: cannot read this line: {s}')
    return d


def runs(line):
    return [(t, 'B' if i % 2 else 'R') for i, t in enumerate(line.split('**')) if t]


def width(line): return sum(W(t, f, FS) for t, f in runs(line))


def hit(a, b): return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def layout(d, k):
    """k = 1 is SEQ-01's own spacing. Rects are (left, bottom, right, top)."""
    names = [p[0] for p in d['parts']]
    w = [d['gaps'].get(n, 1) for n in names[:-1]]
    xs, acc = {}, 0
    for n, g in zip(names, w + [0]):
        xs[n] = X0 + (X1 - X0) * acc / sum(w); acc += g
    side = min(64, 0.42 * min(abs(xs[a] - xs[b]) for a, b in zip(names, names[1:])))
    P = 19 * k
    y, no = TOP - 20, d['start']
    L = dict(x=xs, msgs=[], notes=[], frames=[], bars=[], texts=[])
    open_bar, stack, pend = {}, [], []
    last = None

    def touch(a, b):
        for f in stack: f['l'] = min(f['l'], a); f['r'] = max(f['r'], b)

    for i, it in enumerate(d['items']):
        kind = it[0]
        if kind == 'activate':
            if last is not None and d['items'][i-1][0] in ('msg', 'activate', 'note'): open_bar[it[1]] = y
            else: open_bar[it[1]] = y - 2 * k
        elif kind == 'deactivate':
            L['bars'].append((it[1], open_bar.pop(it[1]), y - 4))
        elif kind == 'space': y -= it[1] * k
        elif kind == 'msg':
            _, a, arr, b, lines = it
            num = f'{no}  '; no += 1
            nw = W(num, 'B', FS); tw = max(map(width, lines))
            extra = (len(lines) - 1) * LH
            def bar(n): return BAR if n in open_bar or any(
                q == ('activate', n) for q in d['items'][i+1:i+3]) and n == b else 0
            if a == b:
                x = xs[a] + (BAR if a in open_bar else 0)
                y -= 15 * k
                rect = (x + 26, y - 14 - extra, x + 30 + nw + tw, y + 1)
                for n in L['notes']:
                    if hit(rect, n['rect']): y = n['rect'][1] - 4
                L['msgs'].append(dict(self=1, x=x, y=y, num=num, nw=nw, lines=lines, n=no-1))
                L['texts'].append((no-1, (x + 26, y - 13 - extra, x + 30 + nw + tw, y)))
                touch(xs[a] - side, max(xs[a] + side, x + 38 + nw + tw)); y -= max(12, extra + 10)
            else:
                s = 1 if xs[b] > xs[a] else -1
                xa, xb = xs[a] + s * bar(a), xs[b] - s * bar(b)
                y -= P + extra
                lx = min(xa, xb) + 12
                def R(y): return (lx - 2, y + 3, lx + nw + tw + 2, y + 13 + extra)
                def A(y): return (min(xa, xb), y - 4, max(xa, xb), y + 4)
                for _ in range(3):
                    for n in L['notes']:
                        if hit(R(y), n['rect']) or hit(A(y), n['rect']): y = n['rect'][1] - 14 - extra
                L['msgs'].append(dict(x=xa, x2=xb, y=y, num=num, nw=nw, lines=lines, arr=arr, lx=lx, n=no-1))
                L['texts'].append((no-1, R(y)))
                if lx + nw + tw > max(xa, xb) - (10 if s > 0 and arr == '->' and extra == 0 else 0):
                    warnings.append(f"{d['file']}: label {no-1} is longer than its arrow")
                touch(min(xa, xb) - side, max(xa, xb) + side)
            last = L['msgs'][-1]
        elif kind == 'open':
            y -= 10 * k
            stack.append(dict(op=it[1], cond=it[2], top=y, l=9e9, r=-9e9, elses=[], depth=len(stack)))
            y -= max(13 * k, 30.5 - P)          # room for the heading above the first label
        elif kind in ('else', 'end'):
            f = stack[-1]
            low = min([y] + [n['rect'][1] + 3 for n in L['notes'] if n['rect'][3] < f['top']])
            y = low - (12 if kind == 'else' else 4 if d['items'][i-1] == ('end',) else 10) * k
            if kind == 'else': f['elses'].append((y, it[1])); y -= max(15 * k, 29.5 - P)
            else:
                heads = [max(34, W(f['op'], 'B', FS) + 14) + W(f"[{f['cond']}]", 'B', FS)] + [W(f'[{t}]', 'B', FS) for _, t in f['elses']]
                f['r'] = max(f['r'], f['l'] + max(heads) + 14)
                f['bot'] = y; stack.pop(); L['frames'].append(f); y -= 4 * k
                if stack:
                    p = stack[-1]; p['l'] = min(p['l'], f['l'] - 8); p['r'] = max(p['r'], f['r'] + 8)
        elif kind in ('note', 'noteof'):
            lines = it[-1]
            nw = max(W(t, 'I', FS) for t in lines) + 20
            nh = LH * len(lines) + 6
            if kind == 'note':
                m = last
                if m.get('self'): hi = m['x'] + 36 + m['nw'] + max(map(width, m['lines'])); lo = m['x'] - 8
                else: lo, hi = min(m['x'], m['x2']), max(m['x'], m['x2'])
                nx = hi + 14 if it[1] == 'right' else lo - 14 - nw
                top = m['y'] + (6 if m.get('self') else 8)
                while any(hit((nx, top - nh, nx + nw, top), n['rect']) for n in L['notes']): top -= 2
            else:
                nx = xs[it[2]] + 10 if it[1] == 'right' else xs[it[2]] - 10 - nw
                top = y - 8 * k
                y = top - nh + 2
            r = (nx, top - nh, nx + nw, top)
            L['notes'].append(dict(rect=r, lines=lines)); touch(r[0] - 8, r[2] + 8)
    low = min([y] + [n['rect'][1] for n in L['notes']])
    for n, t in open_bar.items(): L['bars'].append((n, t, y - 4))
    L['end'] = low - 12
    L['k'] = k
    return L


def check(d, L):
    f = d['file']
    T = L['texts']
    for i, (a, ra) in enumerate(T):
        for b, rb in T[i+1:]:
            if hit(ra, rb): warnings.append(f'{f}: labels {a} and {b} overlap')
        for n in L['notes']:
            if hit(ra, n['rect']): warnings.append(f'{f}: label {a} overlaps note "{n["lines"][0]}"')
    for n in L['notes']:
        if n['rect'][0] < 30 or n['rect'][2] > 1194: warnings.append(f'{f}: note off page "{n["lines"][0]}"')
        for m in L['msgs']:
            if not m.get('self') and hit((min(m['x'], m['x2']), m['y']-3, max(m['x'], m['x2']), m['y']+3), n['rect']):
                warnings.append(f'{f}: arrow {m["n"]} runs through note "{n["lines"][0]}"')
    for fr in L['frames']:
        for n in L['notes']:
            a, b, r, t = n['rect']
            if a < fr['r'] and r > fr['l'] and any(b < e < t for e in [fr['top'], fr['bot']] + [e for e, _ in fr['elses']]):
                warnings.append(f'{f}: frame [{fr["cond"]}] cuts note "{n["lines"][0]}"')
        if fr['l'] < 28 or fr['r'] > 1196: warnings.append(f'{f}: frame off page [{fr["cond"]}]')


def draw(c, d, L, sheet, sheets):
    S, F = c.setStrokeColor, c.setFillColor
    def text(x, y, t, f='R', s=FS, col=INK): F(col); c.setFont(f, s); c.drawString(x, y, t)
    def head(x, y, s, solid):
        S(INK); F(INK); c.setDash()
        if solid:
            p = c.beginPath(); p.moveTo(x, y); p.lineTo(x - 9*s, y + 4); p.lineTo(x - 9*s, y - 4); p.close()
            c.drawPath(p, fill=1)
        else: c.line(x, y, x - 8*s, y + 4); c.line(x, y, x - 8*s, y - 4)
    def arrow(x, x2, y, arr):
        S(INK); c.setLineWidth(1.1)
        c.setDash([5, 3] if arr == '-->>' else [])
        c.line(x, y, x2, y); head(x2, y, 1 if x2 > x else -1, arr == '->')
    def box(x, y, w, h, r, outside, dash):
        F('#FFFFFF' if outside else PALE); S(BLUE); c.setDash(dash if outside else [])
        c.roundRect(x, y, w, h, r, fill=1); c.setDash()
    no, name = d['title'].split(None, 1)
    c.setLineWidth(1); S(INK); c.rect(24, 24, 1176, 744)
    text(40, 740, f'{no}  {name}' + (f', sheet {sheet} of {sheets}' if sheets > 1 else ''), 'B', 17)
    text(40, 724, d['sub'], 'R', 10, GREY)
    end = max(L['end'], FLOOR)
    gap = min(abs(a - b) for a in L['x'].values() for b in L['x'].values() if a != b)
    bw = min(104, gap - 14)
    for n, label, out in d['parts']:
        x = L['x'][n]
        S(GREY); c.setLineWidth(.8); c.setDash([4, 3]); c.line(x, 670, x, end)
        c.setLineWidth(1.2); box(x - bw/2, 670, bw, 34, 4, out, [5, 2])
        F(INK); c.setFont('B', 11); c.drawCentredString(x, 683, label)
    c.setLineWidth(1)
    for n, t, b in L['bars']:
        F('#FFFFFF'); S(BLUE); c.rect(L['x'][n] - BAR, b, 2*BAR, t - b, fill=1)
    def mask(x, y, w, h): F('#FFFFFF'); c.rect(x, y, w, h, stroke=0, fill=1)
    for m in L['msgs']:
        if m.get('self'):
            x, y = m['x'], m['y']
            S(INK); c.setLineWidth(1.1); c.lines([(x, y, x+22, y), (x+22, y, x+22, y-12), (x+22, y-12, x, y-12)])
            head(x, y - 12, -1, True); tx, ty = x + 28, y - 9
        else: arrow(m['x'], m['x2'], m['y'], m['arr']); tx, ty = m['lx'], m['y'] + 4.5 + LH*(len(m['lines'])-1)
        for j, ln in enumerate(m['lines']):
            mask(tx - 2 + (m['nw'] if j else 0), ty - 1.5, width(ln) + 4 + (0 if j else m['nw']), 10)
            if j == 0: text(tx, ty, m['num'], 'B', FS, BLUE)
            x = tx + m['nw']
            for t, f in runs(ln): text(x, ty, t, f); x += W(t, f, FS)
            ty -= LH
    for n in L['notes']:
        a, b, r, t = n['rect']
        F(NOTE); S(GREY); c.setLineWidth(.8)
        p = c.beginPath(); p.moveTo(a, t); p.lineTo(r-7, t); p.lineTo(r, t-7); p.lineTo(r, b); p.lineTo(a, b); p.close()
        c.drawPath(p, fill=1)
        for j, ln in enumerate(n['lines']): text(a + 7, t - 12 - j*LH, ln, 'I')
    def tab(x, y, word):
        w = max(34, W(word, 'B', FS) + 14); F(INK); S(INK)
        p = c.beginPath(); p.moveTo(x, y); p.lineTo(x+w, y); p.lineTo(x+w, y-9); p.lineTo(x+w-6, y-15); p.lineTo(x, y-15); p.close()
        c.drawPath(p, fill=1); text(x + 6, y - 11, word, 'B', FS, '#FFFFFF'); return w
    for f in L['frames']:
        c.setLineWidth(1); S(INK); c.setDash()
        c.rect(f['l'], f['bot'], f['r'] - f['l'], f['top'] - f['bot'])
        w = tab(f['l'], f['top'], f['op'])
        def cond(x, y, t): mask(x - 2, y - 2, W(t, 'B', FS) + 4, 11); text(x, y, t, 'B')
        cond(f['l'] + w + 6, f['top'] - 11, f"[{f['cond']}]")
        for y, t in f['elses']:
            S(INK); c.setDash([6, 3]); c.line(f['l'], y, f['r'], y); c.setDash()
            cond(f['l'] + 6, y - 11, f'[{t}]')
    # legend
    x = 40
    for arr, t in (('->', 'call, waits for answer'), ('->>', 'hand-off, does not wait'), ('-->>', 'answer')):
        arrow(x, x + 36, 52, arr); text(x + 42, 49, t); x += 42 + W(t, 'R', FS) + 20
    for out, t in ((False, 'ours'), (True, 'outside or separate system')):
        c.setLineWidth(1.1); box(x, 46, 26, 13, 2, out, [4, 2]); text(x + 32, 49, t); x += 32 + W(t, 'R', FS) + 20
    if any(f['op'] == 'break' for f in L['frames']):
        w = tab(x, 60, 'break'); text(x + w + 5, 49, 'stops here')
    # title block
    S(INK); c.setLineWidth(1); F('#FFFFFF'); c.rect(780, 24, 420, 44, fill=1)
    num = no + (f', sheet {sheet} of {sheets}' if sheets > 1 else '')
    for x, a, b in ((780, COMPANY, SYSTEM), (930, name, num), (1080, 'Version', VERSION), (1130, DATE, BY)):
        if x > 780: S(INK); c.line(x, 24, x, 68)
        text(x + 7, 51, a, 'B', 9.5); text(x + 7, 35, b, 'R', 9.5)


def main():
    docs = [parse(p) for p in sorted(HERE.glob('SEQ-*.puml'))]
    groups = {}
    for d in docs: groups.setdefault(d['title'].split()[0], []).append(d)
    c = canvas.Canvas(str(OUT), pagesize=(1224, 792), initialFontName='R')
    c.setTitle('Trade Portal sequence diagrams SEQ-02 to SEQ-04'); c.setAuthor(''); c.setCreator('')
    c.setSubject('Trade Portal sequence diagram')
    for no, ds in groups.items():
        nxt = None
        for i, d in enumerate(ds, 1):
            if nxt and d['start'] != nxt: warnings.append(f"{d['file']}: autonumber should be {nxt}")
            k = 1.0
            while layout(d, k)['end'] < FLOOR and k > .7: k -= .01
            warnings[:] = [w for w in warnings if not w.startswith(d['file'] + ': label ')]
            L = layout(d, k); check(d, L)
            if k < .85: warnings.append(f"{d['file']}: cramped, spacing {k:.2f} of SEQ-01's. Move some steps to another sheet")
            if L['end'] < FLOOR: warnings.append(f"{d['file']}: too tall for the page by {FLOOR - L['end']:.0f} pt")
            nxt = d['start'] + len(L['msgs'])
            print(f"{d['file']}: steps {d['start']}-{nxt-1}, spacing {k:.2f}, ends at {L['end']:.0f}")
            c.bookmarkPage(f'{no}-{i}')
            c.addOutlineEntry(d['title'] + (f', sheet {i} of {len(ds)}' if len(ds) > 1 else ''), f'{no}-{i}')
            draw(c, d, L, i, len(ds)); c.showPage()
    c.save()
    for w in dict.fromkeys(warnings): print('  CHECK', w)
    print('wrote', OUT.name)


if __name__ == '__main__': main()
