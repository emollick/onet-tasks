#!/usr/bin/env python3
"""
Draws the interaction-diagram set from the text files in sheets/.

    python3 render.py                 writes ../C-0412_Interaction-Diagrams.pdf and svg/*.svg
    python3 render.py out.pdf A-D1    draws only the sheets named

Needs Python 3.9+ and reportlab. The Roboto Condensed fonts are in fonts/. The notation is described in README.md.
"""
import os, re, sys, glob, html
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = os.environ.get('FONT_DIR', os.path.join(HERE, 'fonts'))
for name, f in (('R', 'RobotoCondensed-Regular'), ('B', 'RobotoCondensed-Bold'), ('I', 'RobotoCondensed-Italic')):
    pdfmetrics.registerFont(TTFont(name, os.path.join(FONT_DIR, f + '.ttf')))

W, H = 1224.0, 792.0                        # ANSI B landscape, points
M = 26.0                                    # border
INK, GREY, PALE = '#16202a', '#5d6b78', '#eef1f4'
RED, BLUE, GREEN, CREAM = '#b3261e', '#1f4e79', '#1d6b45', '#fdf6dd'
MSG, SMALL = 7.6, 7.3                       # no lettering below 7 pt
PROJECT = {}


def tw(s, size, font='R'):
    return pdfmetrics.stringWidth(s, font, size)


# ------------------------------------------------------------------ surfaces
class Surface:
    """One page, drawn to PDF and to SVG with the same calls. y runs downward."""
    def __init__(self, c):
        self.c, self.svg, self.minfont = c, [], 99

    def _rgb(self, h):
        return tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))

    def line(self, x1, y1, x2, y2, col=INK, w=.8, dash=None):
        c = self.c
        c.setStrokeColorRGB(*self._rgb(col)); c.setLineWidth(w); c.setDash(*( [dash] if dash else [[]] ))
        c.line(x1, H - y1, x2, H - y2); c.setDash()
        d = f' stroke-dasharray="{",".join(map(str, dash))}"' if dash else ''
        self.svg.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{w}"{d}/>')

    def poly(self, pts, fill=None, col=INK, w=.8, closed=True):
        c = self.c; p = c.beginPath(); p.moveTo(pts[0][0], H - pts[0][1])
        for x, y in pts[1:]: p.lineTo(x, H - y)
        if closed: p.close()
        if fill: c.setFillColorRGB(*self._rgb(fill))
        if col: c.setStrokeColorRGB(*self._rgb(col)); c.setLineWidth(w)
        c.drawPath(p, stroke=1 if col else 0, fill=1 if fill else 0)
        tag = 'polygon' if closed else 'polyline'
        self.svg.append(f'<{tag} points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{fill or "none"}" stroke="{col or "none"}" stroke-width="{w}"/>')

    def rect(self, x, y, w, h, fill=None, col=INK, lw=.8, r=0, dash=None):
        c = self.c
        if fill: c.setFillColorRGB(*self._rgb(fill))
        if col: c.setStrokeColorRGB(*self._rgb(col)); c.setLineWidth(lw)
        if dash: c.setDash(dash)
        (c.roundRect(x, H - y - h, w, h, r, stroke=1 if col else 0, fill=1 if fill else 0) if r
         else c.rect(x, H - y - h, w, h, stroke=1 if col else 0, fill=1 if fill else 0))
        c.setDash()
        d = f' stroke-dasharray="{",".join(map(str, dash))}"' if dash else ''
        self.svg.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{fill or "none"}" stroke="{col or "none"}" stroke-width="{lw}"{d}/>')

    def circle(self, x, y, r, fill=INK, col=INK):
        c = self.c; c.setFillColorRGB(*self._rgb(fill)); c.setStrokeColorRGB(*self._rgb(col))
        c.circle(x, H - y, r, stroke=1, fill=1)
        self.svg.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{col}"/>')

    def text(self, x, y, s, size=MSG, font='R', col=INK, anchor='l', rot=False):
        if not s: return
        self.minfont = min(self.minfont, size)
        c = self.c; c.setFillColorRGB(*self._rgb(col)); c.setFont(font, size)
        if rot:
            c.saveState(); c.translate(x, H - y); c.rotate(90)
            (c.drawCentredString if anchor == 'm' else c.drawString)(0, 0, s); c.restoreState()
        else:
            {'l': c.drawString, 'm': c.drawCentredString, 'r': c.drawRightString}[anchor](x, H - y, s)
        a = {'l': 'start', 'm': 'middle', 'r': 'end'}[anchor]
        st = {'R': '', 'B': ' font-weight="700"', 'I': ' font-style="italic"'}[font]
        tr = f' transform="rotate(-90 {x:.1f} {y:.1f})"' if rot else ''
        self.svg.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{col}" text-anchor="{a}"{st}{tr} xml:space="preserve">{html.escape(s)}</text>')

    def save_svg(self, path):
        with open(path, 'w') as f:
            f.write(f'<svg xmlns="http://www.w3.org/2000/svg" width="17in" height="11in" viewBox="0 0 {W:.0f} {H:.0f}" '
                    f'font-family="\'Roboto Condensed\',\'Arial Narrow\',Arial,sans-serif">\n<rect width="100%" height="100%" fill="#fff"/>\n'
                    + '\n'.join(self.svg) + '\n</svg>\n')


# ------------------------------------------------------------------ rich text
def words(s):
    """'a **b c** d' -> [(word, font)]"""
    out, bold = [], False
    for i, part in enumerate(re.split(r'(\*\*)', s)):
        if part == '**': bold = not bold; continue
        for m in re.finditer(r'\S+\s*', part):
            out.append((m.group(0).rstrip(), 'B' if bold else 'R', m.group(0) != m.group(0).rstrip()))
        if part and part[0].isspace() and len(out) and i: pass
    return out


def wrap(s, width, size, indent=0.0, base='R'):
    """Greedy wrap. Returns lines, each a list of (text, font)."""
    lines, cur, x = [], [], indent
    toks = words(s)
    sp = tw(' ', size)
    # join tokens that had no space between them (e.g. **bold**,)
    groups, g = [], []
    src = re.sub(r'\*\*', '\x00', s)
    bold = False; buf = ''; runs = []
    for ch in src + ' ':
        if ch == '\x00':
            if buf: runs.append((buf, 'B' if bold else base)); buf = ''
            bold = not bold
        elif ch.isspace():
            if buf: runs.append((buf, 'B' if bold else base)); buf = ''
            if runs: groups.append(runs); runs = []
        else: buf += ch
    for g in groups:
        gw = sum(tw(t, size, f) for t, f in g)
        if cur and x + sp + gw > width + .01:
            lines.append(cur); cur, x = [], 0.0
        if cur:
            cur.append((' ', cur[-1][1])); x += sp
        cur.extend(g); x += gw
    if cur or not lines: lines.append(cur)
    return lines


def lw(line, size): return sum(tw(t, size, f) for t, f in line)


def draw_runs(S, x, y, line, size, col=INK):
    merged = []
    for t, f in line:
        if merged and merged[-1][1] == f: merged[-1][0] += t
        else: merged.append([t, f])
    for t, f in merged:
        S.text(x, y, t, size, f, col); x += tw(t, size, f)


def para(S, x, y, width, s, size=8, lead=None, col=INK, dry=False):
    """Draw a paragraph; y is its top. Returns height."""
    lead = lead or size * 1.2
    L = wrap(s, width, size)
    if not dry:
        for i, l in enumerate(L): draw_runs(S, x, y + size * .92 + i * lead, l, size, col)
    return len(L) * lead


def table(S, x, y, widths, rows, size=7.6, head=True, dry=False, pad=3.2, lead=None, shade=None, headfill=INK):
    lead = lead or size * 1.17
    yy = y
    for ri, r in enumerate(rows):
        hd = head and ri == 0
        cells = [[w for part in str(c).split(' // ') for w in wrap(('**%s**' % part) if hd else part, cw - 2 * pad, size)] for c, cw in zip(r, widths)]
        h = max(len(c) for c in cells) * lead + 2 * pad - (lead - size) * .6
        if not dry:
            fill = headfill if hd else (PALE if (ri % 2 == 0) else '#ffffff')
            S.rect(x, yy, sum(widths), h, fill=fill, col='#9aa7b3', lw=.4)
            xx = x
            for ci, (c, cw) in enumerate(zip(cells, widths)):
                if ci: S.line(xx, yy, xx, yy + h, '#9aa7b3', .4)
                for i, l in enumerate(c):
                    cc = '#ffffff' if hd else INK
                    t = ''.join(a for a, _ in l)
                    if not hd and shade: cc = shade(ri, ci, str(r[ci])) or INK
                    draw_runs(S, xx + pad, yy + pad + size * .86 + i * lead, l, size, cc)
                xx += cw
        yy += h
    return yy - y


# ------------------------------------------------------------------ parsing
def parse(path):
    d = {'life': [], 'body': [], 'side': [], 'foot': [], 'page': []}
    sec = 'head'
    for raw in open(path, encoding='utf-8'):
        l = raw.rstrip('\n')
        if l.startswith('%'): continue
        m = re.match(r'---\s*(\w+)', l)
        if m: sec = m[1]; continue
        if sec == 'head':
            if ':' not in l: continue
            k, v = l.split(':', 1); v = v.strip()
            if k == 'life':
                p = [x.strip() for x in v.split('|')]
                d['life'].append(dict(id=p[0], name=p[1], sub=p[2] if len(p) > 2 else '', kind=p[3] if len(p) > 3 else 'proc', w=float(p[4]) if len(p) > 4 else 1.0))
            else: d[k.strip()] = v
        elif sec in ('body',):
            if l.strip(): d['body'].append(l.strip())
        else:
            if l.strip() or sec == 'page': d[sec].append(l.rstrip())
    d['path'] = path
    return d


OPS = [('-->x', 'reply', True), ('->>x', 'async', True), ('->x', 'sync', True), ('-->', 'reply', False), ('->>', 'async', False), ('->', 'sync', False)]


def parse_body(lines):
    out = []
    for l in lines:
        opts = {}
        m = re.search(r'\[\[(.*)\]\]\s*$', l)
        if m:
            for kv in m[1].split(';'):
                kv = kv.strip()
                if '=' in kv: k, v = kv.split('=', 1); opts[k.strip()] = v.strip()
                elif kv: opts[kv] = True
            l = l[:m.start()].strip()
        m = re.match(r'(alt|opt|loop|par|critical|else|and|end|timer|stop|commit|state|note|ref|gap|down|up|time)\b\s*:?\s*(.*)$', l)
        if m and not re.match(r'\w+\s*-', l):
            out.append(dict(t=m[1], arg=m[2], o=opts)); continue
        for tok, kind, lost in OPS:
            m = re.match(r'(\w+)\s*' + re.escape(tok) + r'\s*(\w+)\s*:\s*(.*)$', l)
            if m:
                out.append(dict(t='msg', kind=kind, lost=lost, a=m[1], b=m[2], text=m[3], o=opts)); break
        else: raise SystemExit(f'cannot read: {l}')
    return out


# ------------------------------------------------------------------ sequence diagram
class Seq:
    def __init__(self, sheet, x0, x1, y0, y1):
        self.s, self.x0, self.x1, self.y0, self.y1 = sheet, x0, x1, y0, y1
        self.items = parse_body(sheet['body'])
        self.gutter = 46 if any('t' in i['o'] for i in self.items) else 4
        L = sheet['life']; n = len(L)
        edge = 44.0; el = edge + (36 if L[0]['kind'] == 'person' and self.gutter < 10 else 0)
        tot = sum(l['w'] for l in L[1:])
        span = (x1 - x0) - self.gutter - 56 - el
        x = x0 + self.gutter + el
        self.x = {}
        for i, l in enumerate(L):
            if i: x += span * l['w'] / tot
            self.x[l['id']] = x
        self.order = [l['id'] for l in L]
        self.num()

    def num(self):
        n, ids = 0, {}
        for it in self.items:
            if it['t'] == 'msg':
                n += 1; it['n'] = n
                if 'id' in it['o']: ids[it['o']['id']] = n
        self.ids = ids

    def sub(self, s):
        def far(m):                             # #D-P1.name : a message on another sheet
            p = os.path.join(os.path.dirname(self.s['path']), m[1] + '.txt')
            n = 0
            for it in parse_body(parse(p)['body']):
                if it['t'] == 'msg':
                    n += 1
                    if it['o'].get('id') == m[2]: return str(n)
            raise SystemExit(f"{self.s['sheet']}: no message {m[0]}")
        s = re.sub(r'#([A-Z]\d*-[A-Z]?\d+)\.(\w+)', far, s)
        def r(m):
            if m[1] not in self.ids: raise SystemExit(f"{self.s['sheet']}: no message called #{m[1]}")
            return str(self.ids[m[1]])
        return re.sub(r'#([a-z]\w*)', r, s)

    # ---- geometry of one item: returns height above line, height below, bbox, paint function
    def label(self, it, width):
        num = f"{it['n']}" if it['t'] == 'msg' else ''
        crs = [c for c in it['o'].get('cr', '').split(',') if c]
        ind = (tw(num, MSG, 'B') + 3 if num else 0) + sum(tw(c, 7, 'B') + 8 for c in crs)
        L = wrap(self.sub(it['text']), max(width, ind + 12), MSG, ind)
        w = max([lw(L[0], MSG) + ind] + [lw(l, MSG) for l in L[1:]])
        return num, crs, ind, L, w

    def tags(self, S, x, y, crs):
        for c in crs:
            w = tw(c, 7, 'B') + 5
            S.rect(x, y - 7.2, w, 9, fill=RED, col=RED, r=1.5); S.text(x + 2.5, y, c, 7, 'B', '#ffffff'); x += w + 3
        return x

    def paint_label(self, S, x, ytop, num, crs, ind, L, w, centre=False):
        lead = MSG * 1.13
        for i, l in enumerate(L):
            y = ytop + MSG * .88 + i * lead
            xx = x
            if centre and i: xx = x + (w - lw(l, MSG)) / 2
            if i == 0:
                if num: S.text(xx, y, num, MSG, 'B', BLUE); xx += tw(num, MSG, 'B') + 3
                xx = self.tags(S, xx, y, crs)
            draw_runs(S, xx, y, l, MSG)

    def layout(self, extra):
        y = self.y0 + 40                       # below heads
        lead = MSG * 1.13
        rows, stack, frags, timers, acts, downs = [], [], [], {}, [], []
        self.timerlist, self.frags, self.downs, self.acts = [], [], [], []
        items = self.items
        XL, XR = self.x0 + self.gutter + 2, self.x1 - 3
        def grow(a, b):
            for f in stack: f['a'] = min(f['a'], a); f['b'] = max(f['b'], b)
        for idx, it in enumerate(items):
            t, o = it['t'], it['o']
            g = extra * float(o.get('gap', 1))
            if t == 'msg':
                xa, xb = self.x[it['a']], self.x[it['b']]
                if it['a'] == it['b']:
                    ia = self.order.index(it['a'])
                    right = self.x[self.order[ia + 1]] if ia + 1 < len(self.order) else self.x1
                    width = float(o.get('w', max(right - xa - 30, 62)))
                    lb = self.label(it, width); h = max(len(lb[3]) * lead, 13)
                    y += 1.5 + g; it['y'] = y; it['lb'] = lb
                    grow(xa - 8, xa + 24 + lb[4]); y += h + 2
                else:
                    if it['lost']: xb = xb - (12 if xb > xa else -12)
                    span = abs(xb - xa)
                    width = float(o.get('w', min(max(span - 12, 112), 340)))
                    lb = self.label(it, width)
                    h = len(lb[3]) * lead
                    y += 1 + g + h + 1.2
                    it['y'] = y; it['lb'] = lb; it['h'] = h
                    mid = (xa + xb) / 2; lx = mid - lb[4] / 2
                    if o.get('at') == 'b': lx = (xb + 8) if xb < xa else (xb - 8 - lb[4])
                    if o.get('at') == 'a': lx = (xa + 8) if xb > xa else (xa - 8 - lb[4])
                    lx = min(max(lx, XL + 3 + 3 * len(stack)), XR - lb[4] - 3 - 3 * len(stack)); it['lx'] = lx
                    grow(min(xa, xb, lx) - 6, max(xa, xb, lx + lb[4]) + 6); y += 1.8
            elif t in ('alt', 'opt', 'loop', 'par', 'critical'):
                y += 2.5 + g * .6
                f = dict(op=t, y=y, a=1e9, b=-1e9, parts=[(y, self.sub(it['arg']))], depth=len(stack), cr=o.get('cr'))
                if 'over' in o:
                    a, b = o['over'].split('..'); f['a'], f['b'] = self.x[a] - 12, self.x[b] + 12
                stack.append(f); self.frags.append(f)
                f['gw'] = []; y += self.guard_h(f, it['arg']) + 1
            elif t in ('else', 'and'):
                y += 2.5 + g * .5; f = stack[-1]; f['parts'].append((y, self.sub(it['arg']))); y += self.guard_h(f, it['arg']) + 1
            elif t == 'end':
                y += 2.5 + g * .4; f = stack.pop(); f['y2'] = y
                if stack:
                    p = stack[-1]; p['a'] = min(p['a'], f['a'] - 4); p['b'] = max(p['b'], f['b'] + 4)
                y += 2
            elif t == 'timer':
                nm, lf, lab = [x.strip() for x in it['arg'].split('|')]
                timers[nm] = dict(x=self.x[lf] + float(o.get('dx', -9)), y=y + 1, lab=lab, o=o, i=idx)
            elif t == 'stop':
                p = [x.strip() for x in it['arg'].split('|')]
                tm = timers.pop(p[0]); tm['how'] = p[1] if len(p) > 1 else ''
                tm['short'] = y - tm['y'] < tw(tm['lab'], 7.2, 'B') + 12
                y = max(y, tm['y'] + 11); tm['y2'] = y; self.timerlist.append(tm)
                if tm['how'].startswith('runs out'):
                    it['y'] = y + 6; it['tm'] = tm; y += 11
            elif t in ('commit', 'state', 'note', 'ref'):
                lf, txt = [x.strip() for x in it['arg'].split('|', 1)]
                txt = self.sub(txt)
                ab = lf.split('..'); xa, xb = self.x[ab[0]], self.x[ab[-1]]
                crs = [c for c in o.get('cr', '').split(',') if c]
                cw = sum(tw(c, 7, 'B') + 8 for c in crs)
                if t == 'commit':
                    width = float(o.get('w', 104)); L = wrap('**PERMANENT.** ' + txt, width, MSG); bw = max(lw(l, MSG) for l in L) + 8
                    left = o.get('side') == 'l'
                    bx = xa - 9 - bw if left else xa + 9
                    if bx + bw > XR: bx = xa - 9 - bw
                elif len(ab) > 1:
                    bw = xb - xa + float(o.get('pad', 30)); bx = (xa + xb) / 2 - bw / 2
                    L = wrap(txt, bw - 10 - (22 if t == 'ref' else 0), MSG, cw)
                else:
                    width = float(o.get('w', 100)); L = wrap(txt, width, MSG, cw); bw = max([lw(L[0], MSG) + cw] + [lw(l, MSG) for l in L]) + 10
                    bx = xa - bw / 2
                    if o.get('side') == 'r': bx = xa + 8
                    if o.get('side') == 'l': bx = xa - 8 - bw
                bx = min(max(bx, XL + 2 + 4 * len(stack)), XR - bw - 2 - 4 * len(stack))
                h = len(L) * lead + 3.6
                y += 2 + g * .7; it.update(y=y, bx=bx, bw=bw, h=h, L=L, crs=crs, xa=xa); grow(min(bx, xa) - 4, max(bx + bw, xa) + 4); y += h + 1.5
            elif t == 'gap': y += float(it['arg'])
            elif t == 'time': y += 2 + g; it['y'] = y; y += 9
            elif t == 'down':
                self.downs.append([it['arg'].split('|')[0].strip(), y + 6, None]); it['y'] = y + 6; y += 12
            elif t == 'up':
                for dn in self.downs:
                    if dn[0] == it['arg'].strip() and dn[2] is None: dn[2] = y + 4
                y += 6
        if stack: raise SystemExit(self.s['sheet'] + ': fragment not closed')
        for nm, tm in timers.items(): raise SystemExit(f"{self.s['sheet']}: timer {nm} never stopped")
        # activations
        for i, it in enumerate(items):
            if it['t'] == 'msg' and it['kind'] == 'sync' and not it['lost'] and it['a'] != it['b']:
                last = None
                for jt in items[i + 1:]:
                    if jt['t'] != 'msg': continue
                    if jt['kind'] == 'sync' and jt['a'] == it['a'] and jt['b'] == it['b']: break
                    if jt['kind'] == 'reply' and jt['a'] == it['b'] and jt['b'] == it['a']: last = jt['y']
                    if jt['kind'] == 'reply' and jt['a'] == it['b'] and 'closes' in jt['o']: last = jt['y']
                self.acts.append((it['b'], it['y'], last or it['y'] + 8))
        return y + 6

    def guard_h(self, f, g):
        w = float(self.s.get('guardw', 520))
        if not g.strip(): return 10.5 if len(f['parts']) == 1 else 1
        return max(len(wrap(self.sub(g), w, MSG)) * MSG * 1.13, 9.5) + 1.5

    def fit(self):
        nat = self.layout(0)
        cnt = sum(1 for i in self.items if i['t'] in ('msg', 'note', 'state', 'commit', 'alt', 'opt', 'loop', 'par', 'else', 'and', 'end'))
        free = self.y1 - nat
        self.over = -free
        e = max(0, min(13, free / max(cnt, 1)))
        for _ in range(6):
            end = self.layout(e)
            if end <= self.y1 or e == 0: break
            e = max(0, e - (end - self.y1) / cnt - .05)
        self.end = end
        return end

    def draw(self, S):
        s = self.s; lead = MSG * 1.13
        bottom = self.end
        # sd frame
        S.rect(self.x0, self.y0, self.x1 - self.x0, bottom - self.y0, col=INK, lw=.9)
        t = f"sd {s['sheet']}"; w = tw(t, 8.6, 'B') + 14
        S.poly([(self.x0, self.y0), (self.x0 + w, self.y0), (self.x0 + w, self.y0 + 8), (self.x0 + w - 5, self.y0 + 13), (self.x0, self.y0 + 13)], fill='#ffffff')
        S.text(self.x0 + 5, self.y0 + 9.8, t, 8.6, 'B')
        hy = self.y0 + 5; hh = 30
        for l in s['life']:
            x = self.x[l['id']]
            segs = [(hy + hh, bottom - 4)]
            for dn in self.downs:
                if dn[0] == l['id']:
                    a, b = segs.pop(); segs.append((a, dn[1]))
                    if dn[2]: segs.append((dn[2], b))
            for a, b in segs: S.line(x, a, x, b, GREY, .7, [4, 2.5])
        for lf, y1, y2 in self.acts: S.rect(self.x[lf] - 2.6, y1, 5.2, max(y2 - y1, 5), fill='#dfe6ec', col=INK, lw=.5)
        for dn in self.downs:
            x = self.x[dn[0]]; S.line(x - 5, dn[1] - 5, x + 5, dn[1] + 5, RED, 1.6); S.line(x - 5, dn[1] + 5, x + 5, dn[1] - 5, RED, 1.6)
        for f in self.frags:
            a, b = f['a'], f['b']
            a = max(a, self.x0 + self.gutter + 2 * f['depth']); b = min(b, self.x1 - 3 - 2 * f['depth'])
            gmax = max(tw(g.replace('**', ''), MSG) for _, g in f['parts']); b = min(max(b, a + min(gmax, float(s.get('guardw', 520))) + 44), self.x1 - 3 - 2 * f['depth'])
            f['a'], f['b'] = a, b
            S.rect(a, f['y'], b - a, f['y2'] - f['y'], col=BLUE, lw=.9)
            ow = tw(f['op'], 8, 'B') + 12
            for i, (py, g) in enumerate(f['parts']):
                gx = a + (ow + 5 if i == 0 else 8)
                if i: S.line(a, py, b, py, BLUE, .8, [5, 3])
                if i == 0:
                    S.poly([(a, py), (a + ow, py), (a + ow, py + 7), (a + ow - 4, py + 11), (a, py + 11)], fill='#e3ecf5', col=BLUE)
                    S.text(a + 4, py + 8.3, f['op'], 8, 'B', BLUE)
                L = wrap(g if g.startswith('[') else f'[{g}]' if g else '', min(b - gx - 4, float(s.get('guardw', 520))), MSG, base='B')
                for k, l in enumerate(L):
                    S.rect(gx - 1, py + 1 + k * lead, lw(l, MSG) + 2, lead, fill='#ffffff', col=None)
                    draw_runs(S, gx, py + 8.2 + k * lead, l, MSG, BLUE)
        for tm in self.timerlist:
            x, y1, y2 = tm['x'], tm['y'], tm['y2']; bad = tm['how'].startswith('runs out'); col = RED if bad else GREEN
            S.line(x, y1, x, y2, col, 1.1); S.line(x - 3, y1, x + 3, y1, col, 1.1); S.line(x - 3, y2, x + 3, y2, col, 1.1)
            S.poly([(x - 2, y2 - 4), (x, y2), (x + 2, y2 - 4)], col=col, closed=False)
            S.poly([(x - 2, y1 + 4), (x, y1), (x + 2, y1 + 4)], col=col, closed=False)
        for it in self.items:                  # white ground behind every label, before any arrow
            if it['t'] == 'msg':
                num, crs, ind, L, w = it['lb']
                if it['a'] == it['b']: hx, hy2 = self.x[it['a']] + 21, it['y']
                else: hx, hy2 = it['lx'], it['y'] - it['h'] - 1.2
                S.rect(hx - 1.5, hy2 - .3, w + 3, len(L) * lead + .4, fill='#ffffff', col=None)
        for it in self.items:
            o = it['o']
            if 't' in o and 'y' in it:
                S.text(self.x0 + 4, it['y'] + (2 if it['t'] == 'msg' else 8), o['t'], 7.2, 'R', GREY)
            if it['t'] == 'msg': self.draw_msg(S, it)
            elif it['t'] == 'stop' and 'tm' in it:
                x, y = it['tm']['x'], it['y'] - 3
                S.line(x - 3.5, y - 3.5, x + 3.5, y + 3.5, RED, 1.5); S.line(x - 3.5, y + 3.5, x + 3.5, y - 3.5, RED, 1.5)
                how = it['tm']['how']; wd = tw(how, 7.2, 'B')
                left = it['tm']['o'].get('say') == 'l'
                xx = x - 7 - wd if left else x + 7
                S.rect(xx - 1, y - 4.5, wd + 2, 9, fill='#ffffff', col=None); S.text(xx, y + 2.5, how, 7.2, 'B', RED)
            elif it['t'] == 'commit':
                x, y = it['xa'], it['y'] + it['h'] / 2
                S.poly([(x, y - 6), (x + 6, y), (x, y + 6), (x - 6, y)], fill=INK)
                S.rect(it['bx'], it['y'], it['bw'], it['h'], fill='#ffffff', col=INK, lw=1.2)
                for i, l in enumerate(it['L']): draw_runs(S, it['bx'] + 4, it['y'] + 2 + MSG * .88 + i * lead, l, MSG)
            elif it['t'] in ('note', 'state', 'ref'):
                x, y, w, h = it['bx'], it['y'], it['bw'], it['h']
                if it['t'] == 'note':
                    fill = '#fbe9e7' if it['crs'] else CREAM
                    S.poly([(x, y), (x + w - 5, y), (x + w, y + 5), (x + w, y + h), (x, y + h)], fill=fill, col=RED if it['crs'] else '#a08a3c', w=.6)
                elif it['t'] == 'state': S.rect(x, y, w, h, fill='#e8f1ea', col=GREEN, lw=.8, r=5)
                else:
                    S.rect(x, y, w, h, fill='#ffffff', col=BLUE, lw=.9)
                    S.poly([(x, y), (x + 20, y), (x + 20, y + 6), (x + 16, y + 10), (x, y + 10)], fill='#e3ecf5', col=BLUE); S.text(x + 4, y + 7.6, 'ref', 7.6, 'B', BLUE)
                for i, l in enumerate(it['L']):
                    xx = x + (27 if it['t'] == 'ref' else 5)
                    if i == 0: xx = self.tags(S, xx, y + 2 + MSG * .88, it['crs'])
                    draw_runs(S, xx, y + 2 + MSG * .88 + i * lead, l, MSG)
            elif it['t'] == 'time':
                S.text(self.x0 + 4, it['y'] + 6, it['arg'], 7.2, 'R', GREY)
        boxes = []                              # places already taken by words
        for it in self.items:
            if it['t'] == 'msg':
                w_ = it['lb'][4]
                boxes.append((self.x[it['a']] + 20, it['y'], w_ + 4, it['h'] if 'h' in it else 18) if it['a'] == it['b'] else (it['lx'] - 2, it['y'] - it['h'] - 2, w_ + 4, it['h'] + 4))
            elif 'bx' in it: boxes.append((it['bx'], it['y'], it['bw'], it['h']))
        for tm in self.timerlist:
            w = tw(tm['lab'], 7.2, 'B'); x = tm['x']; y = (tm['y'] + tm['y2']) / 2; bad = tm['how'].startswith('runs out')
            if not tm['short']:
                def hit(yy): return sum(max(0, min(yy + w / 2 + 1, b[1] + b[3]) - max(yy - w / 2 - 1, b[1])) for b in boxes if b[0] < x + 5 and b[0] + b[2] > x - 5)
                room = (tm['y2'] - tm['y'] - w) / 2 - 5
                cand = sorted([y + k * 2 for k in range(int(-room // 2), int(room // 2) + 1)] or [y], key=lambda v: (round(hit(v)), abs(v - y))); y = cand[0]
            if tm['o'].get('lab') == 'top': y = tm['y'] + 6 + w / 2
            if tm['o'].get('lab') == 'low': y = tm['y2'] - 6 - w / 2
            if tm['short']:
                xx = x - 5 - w if tm['o'].get('say') == 'l' else x + 5
                S.rect(xx - 1, y - 4.5, w + 2, 9, fill='#ffffff', col=None); S.text(xx, y + 2.6, tm['lab'], 7.2, 'B', RED if bad else GREEN); continue
            S.rect(x - 4, y - w / 2 - 1.5, 8, w + 3, fill='#ffffff', col=None)
            S.text(x + 2.6, y, tm['lab'], 7.2, 'B', RED if bad else GREEN, 'm', rot=True)
        for l in s['life']:
            x = self.x[l['id']]; i = self.order.index(l['id']); xs = [self.x[k] for k in self.order]
            room = min([abs(x - a) for j, a in enumerate(xs) if j != i]) - (20 if l['kind'] == 'person' else 14); room = max(48, min(room, 96))
            nm = wrap(l['name'], room, 8.2, base='B'); sb = wrap(l['sub'], room, 7.1) if l['sub'] else []
            w = max([lw(a, 8.2) for a in nm] + [lw(a, 7.1) for a in sb]) + 8; w = max(w, 40)
            tot = len(nm) * 9 + len(sb) * 7.8
            if l['kind'] == 'person':
                S.rect(x - w / 2, hy, w, hh, fill='#ffffff', col=None)
                px = x - w / 2 - 1; S.circle(px, hy + 7, 2.8, '#ffffff'); S.line(px, hy + 9.8, px, hy + 17); S.line(px - 4, hy + 12.5, px + 4, hy + 12.5)
                S.line(px, hy + 17, px - 3.5, hy + 23); S.line(px, hy + 17, px + 3.5, hy + 23)
            else:
                S.rect(x - w / 2, hy, w, hh, fill={'ext': '#dde7f1', 'db': '#e9e4d8'}.get(l['kind'], '#ffffff'), col=INK, lw=1)
            yy = hy + (hh - tot) / 2 + 7.2
            for a in nm: draw_runs(S, x - lw(a, 8.2) / 2, yy, a, 8.2); yy += 8.8
            for a in sb: draw_runs(S, x - lw(a, 7.1) / 2, yy - .6, a, 7.1, GREY); yy += 7.8

    def draw_msg(self, S, it):
        xa, xb, y = self.x[it['a']], self.x[it['b']], it['y']
        dash = [3.5, 2.5] if it['kind'] == 'reply' else None
        num, crs, ind, L, w = it['lb']
        col = RED if it['lost'] else INK
        if it['a'] == it['b']:
            x = xa + 3
            S.line(x, y + 2, x + 13, y + 2, col, .9, dash); S.line(x + 13, y + 2, x + 13, y + 10, col, .9, dash); S.line(x + 13, y + 10, x, y + 10, col, .9, dash)
            self.head(S, x, y + 10, -1, it['kind'], col); self.paint_label(S, x + 18, y, num, crs, ind, L, w); return
        dr = 1 if xb > xa else -1
        x1 = xa + 2.6 * dr; x2 = xb - 2.8 * dr
        if it['lost']:
            x2 = xb - 14 * dr; S.circle(x2 + 3 * dr, y, 2.6, RED, RED)
        S.line(x1, y, x2, y, col, .95, dash); self.head(S, x2, y, dr, it['kind'], col)
        self.paint_label(S, it['lx'], y - it['h'] - 1.2, num, crs, ind, L, w, centre=True)

    def head(self, S, x, y, dr, kind, col):
        pts = [(x - 6 * dr, y - 2.9), (x, y), (x - 6 * dr, y + 2.9)]
        if kind == 'sync': S.poly(pts, fill=col, col=col, w=.6)
        else: S.poly(pts, col=col, w=1, closed=False)


# ------------------------------------------------------------------ sheet furniture
def titleblock(S, d, n, N):
    h = 34; y = H - M - h
    cells = [('Applicant', PROJECT['applicant'], 200), ('Application', PROJECT['application'], 62), ('Sheet title', d['title'], 0),
             ('Sheet', d['sheet'], 62), ('Status', d['status'], 92), ('Release', d['release'], 128), ('Date', PROJECT['date'], 76), ('Page', f'{n} of {N}', 48)]
    rest = W - 2 * M - sum(c[2] for c in cells); x = M
    S.rect(M, y, W - 2 * M, h, fill='#ffffff', lw=1.2)
    for lab, val, w in cells:
        w = w or rest
        if lab == 'Status':
            col = {'DEPLOYED': '#7a3b12', 'PROPOSED': GREEN}.get(val.split()[0], INK)
            S.rect(x, y, w, h, fill=col, lw=1.2)
        else: S.rect(x, y, w, h, lw=.7)
        cc = '#ffffff' if lab == 'Status' else GREY
        S.text(x + 5, y + 10, lab, 7.2, 'R', cc)
        sz = 15 if lab == 'Sheet' else 10
        while tw(val, sz, 'B') > w - 9 and sz > 7.4: sz -= .25
        S.text(x + 5, y + 26, val, sz, 'B', '#ffffff' if lab == 'Status' else INK); x += w
    S.rect(M, M, W - 2 * M, H - 2 * M, lw=1.2)
    return y


def side(S, lines, x, y, w, dry=False, size=8):
    y0 = y; tab = []; widths = None
    def flush():
        nonlocal tab, y
        if tab:
            n = len(tab[0]); ws = widths or [w / n] * n; k = w / sum(ws)
            y += table(S, x, y, [a * k for a in ws], tab, size - .5, dry=dry) + 5; tab = []
    for l in lines:
        if l.startswith('widths:'): flush(); widths = [float(a) for a in l[7:].split(',')]; continue
        if l.startswith('|'): tab.append([c.strip() for c in l.strip('|').split('|')]); continue
        flush()
        if not l.strip(): continue
        if l.startswith('# '):
            y += 4
            if not dry: S.text(x, y + 8, l[2:].upper(), max(8.2, size * .95), 'B', BLUE); S.line(x, y + 10.5, x + w, y + 10.5, BLUE, .6)
            y += 14
        elif l.startswith('! '):
            hh = para(S, x + 5, y + 4, w - 10, l[2:], size + .4, dry=True) + 8
            if not dry: S.rect(x, y, w, hh, fill='#fff4d6', col=INK, lw=1); para(S, x + 5, y + 4, w - 10, l[2:], size + .4)
            y += hh + 5
        elif l.startswith('- '):
            m = re.match(r'- (CR-\d+)\s+(.*)', l)
            if m:
                tg = tw(m[1], 7, 'B') + 5
                if not dry: S.rect(x, y + .5, tg, 9, fill=RED, col=RED, r=1.5); S.text(x + 2.5, y + 7.6, m[1], 7, 'B', '#ffffff')
                y += para(S, x + 33, y, w - 33, m[2], size, dry=dry) + 2.2
            else:
                if not dry: S.circle(x + 2.5, y + size * .62, 1.2)
                y += para(S, x + 8, y, w - 8, l[2:], size, dry=dry) + 2
        else: y += para(S, x, y, w, l, size, dry=dry) + 3.5
    flush()
    return y - y0


FOOTHEAD = ['Outcome', 'What the Gallery’s record holds', 'What the Exchange holds', 'What becomes of the bidder’s offer']


def draw_sheet(c, d, n, N):
    S = Surface(c)
    ty = titleblock(S, d, n, N)
    x0, x1 = M + 9, W - M - 9
    S.text(x0, M + 18, f"{d['sheet']}", 14, 'B', BLUE); tx = x0 + tw(d['sheet'], 14, 'B') + 9
    S.text(tx, M + 18, d['title'], 14, 'B')
    y = M + 24 + para(S, x0, M + 24, x1 - x0, d['brief'], 8.8)
    y += 4
    msgs = []
    if d['page']:
        sizes = float(d.get('size', 8))
        cols, cur = [], None
        for l in d['page']:
            if l.startswith('column:'): cols.append([float(l[7:]), []]); continue
            cols[-1][1].append(l)
        tot = sum(c_[0] for c_ in cols); gap = 14; avail = (x1 - x0) - gap * (len(cols) - 1); x = x0
        for wt, ls in cols:
            w = avail * wt / tot; yy = y
            blk = []
            def out():
                nonlocal yy, blk
                if blk: yy += side(S, blk, x, yy, w, size=sizes); blk = []
            for l in ls:
                if l.startswith('legend:'): out(); yy += legend(S, x, yy + 4, w)
                elif l.startswith('bigtable:'): out(); bt = [float(a) for a in l[9:].split(',')]; rows = []; mode = True
                elif l.startswith('+'): rows.append([c_.strip() for c_ in l[1:].split('|')])
                elif l.startswith('endtable'):
                    k = w / sum(bt)
                    yy += table(S, x, yy, [a * k for a in bt], rows, float(d.get('tsize', 7.8)), shade=lambda r, c_, t: (RED if t.startswith('Not met') else GREEN if t.startswith('Met') else '#8a5a00') if re.match(r'(Not met|Met|Only under)', t) and c_ in (1, 4) else None) + 6
                else: blk.append(l)
            out()
            if yy > ty - 4: msgs.append(f'column over by {yy - ty + 4:.0f}')
            else: msgs.append(f'col free {ty - 4 - yy:.0f}')
            x += w + gap
    else:
        ref = Seq(d, 0, 900, 0, 500)
        d['side'] = [ref.sub(l) if not l.startswith('# ') else l for l in d['side']]; d['foot'] = [ref.sub(l) for l in d['foot']]
        rows = [FOOTHEAD] + [[p.strip() for p in l.split('|')] for l in d['foot']]
        fw = [float(a) for a in d.get('footw', '20,27,27,26').split(',')]; k = (x1 - x0) / sum(fw); fw = [a * k for a in fw]
        fh = table(S, x0, 0, fw, rows, dry=True)
        fy = ty - 6 - fh; table(S, x0, fy, fw, rows)
        sw = float(d.get('sidew', 236)); sx = x1 - sw
        z = 8.0                                 # as large as the panel allows
        while z < 9.6 and side(S, d['side'], sx, y, sw, dry=True, size=z + .2) < fy - 6 - y: z += .2
        sh = side(S, d['side'], sx, y, sw, size=round(z, 1))
        q = Seq(d, x0, sx - 10, y, fy - 6)
        end = q.fit(); q.draw(S)
        msgs.append(f'diagram {"OVER by %.0f" % (end - (fy - 6)) if end > fy - 5 else "free %.0f" % (fy - 6 - end)}; side {"OVER by %.0f" % (y + sh - fy + 4) if y + sh > fy - 4 else "free %.0f" % (fy - 4 - y - sh)}')
    print(f"{d['sheet']:7s} min font {S.minfont:.1f}  " + '; '.join(msgs))
    return S


def legend(S, x, y, w):
    """Drawn key to the notation."""
    y0 = y
    def row(h): nonlocal y; y += h
    a, b, tx = x + 4, x + 74, x + 88
    def lab(t): para(S, tx, y - 7.5, w - 88, t, 10)
    fake = Seq.__new__(Seq)
    row(13); S.line(a, y, b, y, INK, .95); Seq.head(fake, S, b, y, 1, 'sync', INK); lab('**Waiting call.** The sender stops until the answer comes. A bare “done” is not drawn.')
    row(28); S.line(a, y, b, y, INK, .95); Seq.head(fake, S, b, y, 1, 'async', INK); lab('**Message sent without waiting.** The sender goes on at once.')
    row(28); S.line(a, y, b, y, INK, .95, [3.5, 2.5]); Seq.head(fake, S, b, y, 1, 'reply', INK); lab('**Reply** to a waiting call.')
    row(22); S.line(a, y, b - 12, y, RED, .95); Seq.head(fake, S, b - 12, y, 1, 'async', RED); S.circle(b - 9, y, 2.6, RED, RED); lab('**Lost message.** Sent, and reaches nobody.')
    row(22); S.rect(a + 20, y - 5, 5.2, 14, fill='#dfe6ec', lw=.5); lab('**Bar on a lifeline:** that process is at work on a call.')
    row(28); S.poly([(a + 23, y - 5), (a + 29, y + 1), (a + 23, y + 7), (a + 17, y + 1)], fill=INK); lab('**PERMANENT.** Written to the Gallery’s record in PostgreSQL. From here it survives a restart.')
    row(33); S.line(a + 15, y - 5, a + 15, y + 12, GREEN, 1.1); S.line(a + 45, y - 5, a + 45, y + 12, RED, 1.1); S.text(a + 19, y + 6, 'met', 7.2, 'B', GREEN); S.text(a + 49, y + 6, 'runs out', 7.2, 'B', RED); lab('**Time limit,** with its value, drawn over the stretch in which it runs.')
    row(36); Seq.tags(fake, S, a + 10, y + 3, ['CR-5']); lab('**Departure from that rule** of Part 3, at that point. Deployed sheets only.')
    row(32); S.rect(a, y - 6, 68, 14, fill='#e8f1ea', col=GREEN, r=5); S.text(a + 8, y + 3, 'belief or state', 7.4); lab('**State.** What that party holds or believes from here on.')
    row(29); S.rect(a, y - 6, 68, 16, col=BLUE); S.rect(a, y - 6, 18, 9, fill='#e3ecf5', col=BLUE); S.text(a + 3, y + 1, 'alt', 7.6, 'B', BLUE); lab('**Frame.** alt: one branch of several. opt: only if. loop: repeated. par: at the same time, in no fixed order. ref: drawn on another sheet.')
    row(36); S.line(a + 20, y - 5, a + 30, y + 5, RED, 1.6); S.line(a + 20, y + 5, a + 30, y - 5, RED, 1.6); lab('**Process stops** (on a lifeline), or a time limit runs out (on a limit).')
    return y - y0 + 30


def main():
    global PROJECT
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'C-0412_Interaction-Diagrams.pdf')
    only = sys.argv[2:]
    PROJECT = dict(l.strip().split(':', 1) for l in open(os.path.join(HERE, 'sheets', 'set.txt')) if ':' in l and not l.startswith('%'))
    PROJECT = {k: v.strip() for k, v in PROJECT.items()}
    order = PROJECT['order'].split()
    ds = [parse(os.path.join(HERE, 'sheets', s + '.txt')) for s in order]
    sel = [(i, d) for i, d in enumerate(ds) if not only or d['sheet'] in only]
    c = canvas.Canvas(out, pagesize=(W, H)); c.setTitle(PROJECT['settitle']); c.setAuthor(PROJECT['applicant']); c.setSubject('Application ' + PROJECT['application'])
    os.makedirs(os.path.join(HERE, 'svg'), exist_ok=True)
    for i, d in sel:
        S = draw_sheet(c, d, i + 1, len(ds))
        c.bookmarkPage(d['sheet']); c.addOutlineEntry(f"{d['sheet']}  {d['title']}", d['sheet'], 0); c.showPage()
        if not only: S.save_svg(os.path.join(HERE, 'svg', d['sheet'] + '.svg'))
    c.save()


if __name__ == '__main__': main()
