#!/usr/bin/env python3
"""Draws the NightShelf sequence sheets.

Reads sheets/*.puml (PlantUML syntax) and writes one 11 x 17 inch landscape PDF
and one SVG per sheet.

    python3 draw_sheets.py            writes NightShelf_sequence_diagrams.pdf and svg/
    python3 draw_sheets.py out.pdf    writes the PDF under another name

Needs Python 3.9+, the reportlab package, and the Liberation Sans fonts
(or Arial: set FONT_DIR and FONT_FILES below).
"""
import glob, html, os, re, sys
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = "/usr/share/fonts/truetype/liberation"
FONT_FILES = {"R": "LiberationSans-Regular.ttf", "B": "LiberationSans-Bold.ttf",
              "I": "LiberationSans-Italic.ttf"}
for k, f in FONT_FILES.items():
    p = os.path.join(FONT_DIR, f)
    if not os.path.exists(p):
        hits = glob.glob("/usr/share/fonts/**/" + f, recursive=True)
        p = hits[0] if hits else p
    pdfmetrics.registerFont(TTFont(k, p))

W, H = 1224, 792                       # 17 x 11 in, points
MX, TOP, BOT = 34, 64, 30              # page margins / title strip / foot strip
NAVY, TEAL, RED, AMBER = "#1F3A4D", "#2B7A75", "#A03325", "#FFDF94"
GREY, LINE, PALE = "#5B6770", "#9AA5AD", "#F3F6F7"
FS, FN = 8.8, 8.5                      # message and note text sizes
SET = {"project": "NightShelf after-hours pickup, Tazewell Pike Drug", "issue": "", "foot": ""}


def sw(t, f, s):
    return pdfmetrics.stringWidth(t, f, s)


# ---------------------------------------------------------------- drawing list
class Page:
    def __init__(self):
        self.ops = []
        self.title = ""

    def rect(self, x, y, w, h, fill=None, stroke=None, lw=.7, r=0, dash=None):
        self.ops.append(("rect", x, y, w, h, fill, stroke, lw, r, dash))

    def line(self, x1, y1, x2, y2, col=NAVY, lw=.9, dash=None):
        self.ops.append(("line", x1, y1, x2, y2, col, lw, dash))

    def poly(self, pts, fill=None, stroke=None, lw=.7):
        self.ops.append(("poly", pts, fill, stroke, lw))

    def text(self, x, y, t, f="R", s=FS, col="#111111", anchor="l"):
        if anchor == "c":
            x -= sw(t, f, s) / 2
        elif anchor == "r":
            x -= sw(t, f, s)
        self.ops.append(("text", x, y, t, f, s, col))

    def to_pdf(self, c):
        c.setPageSize((W, H))
        c.bookmarkPage(self.title); c.addOutlineEntry(self.title, self.title, 0)
        for o in self.ops:
            k = o[0]
            if k == "text":
                _, x, y, t, f, s, col = o
                c.setFillColor(col); c.setFont(f, s); c.drawString(x, H - y, t)
            elif k == "line":
                _, x1, y1, x2, y2, col, lw, d = o
                c.setStrokeColor(col); c.setLineWidth(lw); c.setDash(*(d and (d, 0) or ()))
                c.line(x1, H - y1, x2, H - y2); c.setDash()
            elif k == "rect":
                _, x, y, w, h, fi, st, lw, r, d = o
                if fi: c.setFillColor(fi)
                if st: c.setStrokeColor(st)
                c.setLineWidth(lw); c.setDash(*(d and (d, 0) or ()))
                a = dict(fill=int(bool(fi)), stroke=int(bool(st)))
                (c.roundRect(x, H - y - h, w, h, r, **a) if r else c.rect(x, H - y - h, w, h, **a))
                c.setDash()
            elif k == "poly":
                _, pts, fi, st, lw = o
                if fi: c.setFillColor(fi)
                if st: c.setStrokeColor(st)
                c.setLineWidth(lw)
                p = c.beginPath(); p.moveTo(pts[0][0], H - pts[0][1])
                for a, b in pts[1:]: p.lineTo(a, H - b)
                p.close(); c.drawPath(p, fill=int(bool(fi)), stroke=int(bool(st)))
        c.showPage()

    def to_svg(self, path):
        o2 = [f'<svg xmlns="http://www.w3.org/2000/svg" width="17in" height="11in" viewBox="0 0 {W} {H}" '
              'font-family="Liberation Sans, Arial, Helvetica, sans-serif">', f"<title>{html.escape(self.title)}</title>",
              f'<rect width="{W}" height="{H}" fill="#ffffff"/>']
        fc = lambda v: v or "none"
        for o in self.ops:
            k = o[0]
            if k == "text":
                _, x, y, t, f, s, col = o
                st = {"B": ' font-weight="bold"', "I": ' font-style="italic"'}.get(f, "")
                o2.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{s}"{st} fill="{col}" xml:space="preserve">{html.escape(t)}</text>')
            elif k == "line":
                _, x1, y1, x2, y2, col, lw, d = o
                da = f' stroke-dasharray="{" ".join(map(str, d))}"' if d else ""
                o2.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{lw}"{da}/>')
            elif k == "rect":
                _, x, y, w, h, fi, st, lw, r, d = o
                da = f' stroke-dasharray="{" ".join(map(str, d))}"' if d else ""
                o2.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{fc(fi)}" stroke="{fc(st)}" stroke-width="{lw}"{da}/>')
            else:
                _, pts, fi, st, lw = o
                o2.append('<polygon points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) +
                          f'" fill="{fc(fi)}" stroke="{fc(st)}" stroke-width="{lw}"/>')
        with open(path, "w", encoding="utf-8") as fh:
            fh.write("\n".join(o2 + ["</svg>"]))


# ---------------------------------------------------------------- rich text
TOK = re.compile(r"(\*\*|</?b>|<back:#?\w+>|</back>|<color:#?\w+>|</color>)")
SCR = re.compile(r"^(S-\d\d\*?)([.,:;)]*)$")


def runs(txt):
    """-> list of lines, each a list of words (text, bold, back, colour)."""
    out = []
    bold = back = col = None
    txt = re.sub(r"(\d) (s|h|min|ms|cents)\b", "\\1\u00a0\\2", txt)       # keep a number and its unit together
    for para in txt.replace("\\n", "\n").split("\n"):
        words = []
        for part in TOK.split(para):
            if part in ("**", "<b>", "</b>"): bold = not bold
            elif part.startswith("<back:"): back = part[6:-1]
            elif part == "</back>": back = None
            elif part.startswith("<color:"): col = part[7:-1]
            elif part == "</color>": col = None
            elif part:
                if back:
                    words.append((part, bold, back, col))
                else:
                    words += [(w, bold, None, col) for w in re.findall(r"[^ ]+ *| +", part)]
        out.append(words)
    return out


def wwidth(w, s):
    t, b, back, _ = w
    f = "B" if b else "R"
    m = SCR.match(t.strip())
    if b and m:
        return sw(m[1], "B", s) + 4.6 + sw(m[2], "B", s) + (sw(" ", "R", s) if t.endswith(" ") else 0)
    return sw(t, f, s) + (5 if back else 0)


def wrap(txt, width, s):
    lines = []
    for words in runs(txt):
        cur, cw = [], 0
        for w in words:
            ww = wwidth(w, s); bare = wwidth((w[0].rstrip(),) + w[1:], s)
            if cur and cw + bare > width:
                lines.append(cur); cur, cw = [], 0
            cur.append(w); cw += ww
        lines.append(cur)
    return lines


def lwidth(line, s):
    if not line: return 0
    return sum(wwidth(w, s) for w in line[:-1]) + wwidth((line[-1][0].rstrip(),) + line[-1][1:], s)


def draw_lines(pg, x, y, lines, s, col="#111111", lh=None, halo=False):
    """y = top of the first line."""
    lh = lh or s * 1.2
    for ln in lines:
        if halo and ln:
            pg.rect(x - 1, y + .6, lwidth(ln, s) + 2, lh - .2, fill="#FFFFFF")
        cx, base = x, y + s * .92
        for i, w in enumerate(ln):
            t, b, back, c = w
            m = SCR.match(t.strip()) if b else None
            if m:
                new = int(m[1][2:4]) >= 22
                ww = sw(m[1], "B", s) + 4
                chg = m[1].endswith("*")
                pg.rect(cx, y + .2, ww, lh - .9, fill="#FFFFFF" if chg else (TEAL if new else NAVY),
                        stroke=NAVY if chg else None, lw=.9, r=2.2)
                pg.text(cx + 2, base, m[1], "B", s, NAVY if chg else "#FFFFFF")
                if m[2]: pg.text(cx + ww + .5, base, m[2], "B", s, col)
            else:
                if back:
                    pg.rect(cx, y + .4, sw(t, "B" if b else "R", s) + 4, lh - 1, fill=back, r=2)
                    pg.text(cx + 2, base, t, "B" if b else "R", s, c or col)
                else:
                    pg.text(cx, base, t.rstrip() if i == len(ln) - 1 else t, "B" if b else "R", s, c or col)
            cx += wwidth(w, s)
        y += lh
    return y


# ---------------------------------------------------------------- PlantUML subset
ARROW = re.compile(r"^(\w+)\s*(<?)(-{1,2})(?:\[(#\w+)\])?(>>?|>?x|>)?\s*(\w+)\s*(?::\s*(.*))?$")


def parse_uml(src):
    d = dict(title="", parts=[], items=[], gaps=None)
    num = None
    block = None
    for raw in src.split("\n"):
        ln = raw.strip()
        if block is not None:
            if ln in ("end note", "endrnote", "end ref"):
                block["text"] = "\\n".join(block.pop("buf")); d["items"].append(block); block = None
            else: block["buf"].append(ln)
            continue
        if ln.startswith("' lanes:"):
            d["gaps"] = [float(v) for v in ln[8:].split()]; continue
        if not ln or ln[0] in "'!" or ln.startswith(("skinparam", "hide", "@")): continue
        if ln.startswith("title "): d["title"] = ln[6:]; continue
        m = re.match(r'^(participant|actor)\s+"([^"]+)"\s+as\s+(\w+)(?:\s+(#\w+))?', ln)
        if m: d["parts"].append(dict(kind=m[1], name=m[2], id=m[3])); continue
        m = re.match(r"^autonumber\s+(\d+)\.(\d+)", ln)
        if m: num = [int(m[1]), int(m[2])]; continue
        m = re.match(r"^(alt|opt|loop|break|group|else|end)\b\s*(.*)$", ln)
        if m and m[1] != "end": m = (None, m[1], m[2].replace("**", ""))
        if m and not ln.startswith("end "): d["items"].append(dict(t=m[1], text=m[2])); continue
        m = re.match(r"^==\s*(.+?)\s*==$", ln)
        if m: d["items"].append(dict(t="div", text=m[1])); continue
        if ln.startswith("|||"): d["items"].append(dict(t="gap")); continue
        m = re.match(r"^(rnote|note|ref)\s+over\s+(\w+)(?:\s*,\s*(\w+))?\s*(#\w+)?\s*(?::\s*(.*))?$", ln)
        if m:
            it = dict(t=m[1], a=m[2], b=m[3] or m[2], fill=m[4], text=m[5])
            if m[5] is None: it["buf"] = []; block = it
            else: d["items"].append(it)
            continue
        m = re.match(r"^note\s+(right|left)\s*(#\w+)?\s*:\s*(.*)$", ln)
        if m: d["items"][-1]["side"] = (m[1], m[2], m[3]); continue
        m = ARROW.match(ln)
        if m:
            it = dict(t="msg", a=m[1], b=m[6], dash=m[3] == "--", col=m[4], lost="x" in (m[5] or ""), both=m[2] == "<", text=m[7] or "")
            if num: it["n"] = "%d.%d" % tuple(num); num[1] += 1
            d["items"].append(it); continue
        raise SystemExit("cannot read: " + ln)
    return d


class Panel:
    LH = FS * 1.2

    def __init__(self, d, w):
        self.d, self.w = d, w
        n = len(d["parts"])
        g = d["gaps"] or [1] * (n - 1)
        if len(g) == n - 1: g = [.5] + g + [.5]
        self.gut = 0
        for it in d["items"]:                         # clock times at the start of a message go in a left margin
            m = re.match(r"^(\d\d:\d\d:\d\d)\s+(.*)$", it.get("text") or "") if it["t"] == "msg" else None
            if m: it["clock"], it["text"] = m[1], m[2]; self.gut = 40
        tot = sum(g); x = self.gut; self.x = {}
        for i, p in enumerate(d["parts"]):
            x += g[i] / tot * (w - self.gut); self.x[p["id"]] = x
        self.hh = max(len(p["name"].split("\\n")) for p in d["parts"]) * 11 + 8
        self.measure()

    def measure(self):
        dep = 0
        self.rows = 0
        for it in self.d["items"]:
            t = it["t"]
            if t in ("alt", "opt", "loop", "break", "group"):
                dep += 1; it["dep"] = dep
                it["lines"] = wrap("**" + it["text"] + "**", self.w - dep * 8 - 60, FS); it["h"] = len(it["lines"]) * self.LH + 7
            elif t == "else":
                it["dep"] = dep; it["lines"] = wrap("**" + it["text"] + "**", self.w - dep * 8 - 30, FS); it["h"] = len(it["lines"]) * self.LH + 7
            elif t == "end":
                it["dep"] = dep; dep -= 1; it["h"] = 5
            elif t == "div": it["h"] = 17
            elif t == "gap": it["h"] = 8
            elif t in ("note", "rnote", "ref"):
                xa, xb = sorted((self.x[it["a"]], self.x[it["b"]]))
                inset = dep * 4 + 3
                if it["a"] == it["b"]:
                    want = max(lwidth(l, FN) for l in wrap(it["text"], 225, FN)) + 14
                    x0 = xa - want / 2
                    x0 = max(inset, min(x0, self.w - inset - want)); x1 = x0 + want
                else:
                    x0, x1 = max(inset, xa - 42), min(self.w - inset, xb + 42)
                it["x0"], it["x1"] = x0, x1
                it["lines"] = wrap(it["text"], x1 - x0 - 12, FN)
                it["h"] = len(it["lines"]) * FN * 1.2 + 8 + (9 if t == "ref" else 0) + 3
            elif t == "msg":
                xa, xb = self.x[it["a"]], self.x[it["b"]]
                nw = sw(it.get("n", ""), "R", 7.4) + 4 if it.get("n") else 0
                it["nw"] = nw
                self_ = it["a"] == it["b"]
                room = (min(190, self.w - xa - 30 - dep * 4) if self_ else abs(xa - xb) - 12) - nw
                it["lines"] = wrap(it["text"], room, FS)
                it["h"] = len(it["lines"]) * self.LH + (6 if not self_ else 5)
                if self_: it["h"] = max(it["h"], 16)
                if "side" in it:
                    pos, fill, txt = it["side"]
                    hi, lo = max(xa, xb), min(xa, xb)
                    if pos == "right": sx0, sx1 = hi + 8 , self.w - dep * 4 - 3
                    else: sx0, sx1 = dep * 4 + 3, lo - 8
                    sl = wrap(txt, min(sx1 - sx0 - 12, 240), FN)
                    ww = max(lwidth(l, FN) for l in sl) + 12
                    if pos == "right": sx1 = sx0 + ww
                    else: sx0 = sx1 - ww
                    it["sl"] = (sx0, sx1, sl, fill)
                    it["h"] = max(it["h"], len(sl) * FN * 1.2 + 9)
            self.rows += 1
        self.natural = self.hh + 20 + sum(i["h"] for i in self.d["items"]) + 1.4 * self.rows + 8

    def draw(self, pg, ox, oy, h):
        extra = 1.4 + max(0, min(6.5, (h - self.natural) / max(1, self.rows)))
        title = self.d["title"]
        m = re.match(r"^(\d+[A-F])\s+(.*)$", title)
        if m:
            bw = sw(m[1], "B", 10.5) + 8
            pg.rect(ox, oy, bw, 15, fill=NAVY, r=2.5); pg.text(ox + 4, oy + 11.3, m[1], "B", 10.5, "#FFFFFF")
            pg.text(ox + bw + 6, oy + 11.6, m[2], "B", 11.5, NAVY)
        else:
            pg.text(ox, oy + 11.6, title, "B", 11.5, NAVY)
        y = oy + 20
        end = y + self.hh + sum(i["h"] for i in self.d["items"]) + extra * self.rows + 6
        for p in self.d["parts"]:                                    # lifelines first
            pg.line(ox + self.x[p["id"]], y + self.hh, ox + self.x[p["id"]], end, LINE, .8, (3, 3))
        xs = [self.x[p["id"]] for p in self.d["parts"]]
        for i, p in enumerate(self.d["parts"]):
            nm = p["name"].split("\\n")
            bw = max(sw(nm[0], "B", 9.2), *(sw(t, "R", 7.6) for t in nm[1:] or [""])) + 12
            cx = min(max(ox + self.x[p["id"]], ox + bw / 2), ox + self.w - bw / 2)
            own = p["id"] in ("K", "C")
            pg.rect(cx - bw / 2, y, bw, self.hh - 2, fill=NAVY if own else "#FFFFFF", stroke=NAVY, lw=1, r=9 if p["kind"] == "actor" else 1.5)
            ty = y + (self.hh - 2 - len(nm) * 10.5) / 2 + 8.6
            for j, t in enumerate(nm):
                pg.text(cx, ty + j * 10.5, t, "R" if j else "B", 7.6 if j else 9.2, "#FFFFFF" if own else NAVY, "c")
        y += self.hh + 2
        stack = []
        for it in self.d["items"]:
            t = it["t"]
            if t in ("alt", "opt", "loop", "break", "group"):
                k = it["dep"]; fx0 = ox + (k - 1) * 4; fx1 = ox + self.w - (k - 1) * 4
                stack.append((fx0, fx1, y))
                lab = {"break": "stop"}.get(t, t)
                tw = sw(lab, "B", 8) + 12
                pg.rect(fx0, y, fx1 - fx0, it["h"] - 1, fill="#E9EEF1")
                pg.poly([(fx0, y), (fx0 + tw, y), (fx0 + tw, y + 8), (fx0 + tw - 5, y + 13), (fx0, y + 13)], fill=GREY)
                pg.text(fx0 + 4, y + 9.4, lab, "B", 8, "#FFFFFF")
                draw_lines(pg, fx0 + tw + 5, y + 2, it["lines"], FS, NAVY)
            elif t == "else":
                fx0, fx1, _ = stack[-1]
                pg.rect(fx0, y, fx1 - fx0, it["h"] - 1, fill="#E9EEF1")
                pg.line(fx0, y, fx1, y, GREY, .9, (4, 2.5))
                draw_lines(pg, fx0 + 6, y + 2, it["lines"], FS, NAVY)
            elif t == "end":
                fx0, fx1, y0 = stack.pop()
                pg.rect(fx0, y0, fx1 - fx0, y + 3 - y0, stroke=GREY, lw=.9)
            elif t == "div":
                pg.rect(ox, y + 2, self.w, 12.5, fill="#DDE5E9")
                pg.text(ox + 6, y + 11.6, it["text"], "B", 8.8, NAVY)
            elif t in ("note", "rnote", "ref"):
                x0, x1 = ox + it["x0"], ox + it["x1"]; hh = it["h"] - 3
                f = it["fill"] or ("#FFFFFF" if t == "ref" else "#FBF6E3")
                pg.rect(x0, y, x1 - x0, hh, fill=f, stroke=NAVY if t == "ref" else "#B5B9AE", lw=1.1 if t == "ref" else .6)
                yy = y + 3.5
                if t == "ref":
                    pg.poly([(x0, y), (x0 + 24, y), (x0 + 24, y + 7), (x0 + 19, y + 11.5), (x0, y + 11.5)], fill=NAVY)
                    pg.text(x0 + 4, y + 8.6, "ref", "B", 8, "#FFFFFF"); yy += 10
                draw_lines(pg, x0 + 6, yy, it["lines"], FN)
            elif t == "msg":
                self.msg(pg, it, ox, y)
            y += it["h"] + extra
        self.end = y
        return y

    def msg(self, pg, it, ox, y):
        if it.get("clock"): pg.text(ox, y + it["h"] - 3, it["clock"], "B", 8, GREY)
        xa, xb = ox + self.x[it["a"]], ox + self.x[it["b"]]
        col = it["col"] or NAVY
        dash = (4.5, 2.6) if it["dash"] else None
        th = len(it["lines"]) * self.LH
        if it["a"] == it["b"]:
            pg.line(xa, y + 4, xa + 14, y + 4, col, 1); pg.line(xa + 14, y + 4, xa + 14, y + 12, col, 1); pg.line(xa + 14, y + 12, xa + 3, y + 12, col, 1)
            pg.poly([(xa, y + 12), (xa + 6, y + 9.2), (xa + 6, y + 14.8)], fill=col)
            tx = xa + 19
            if it.get("n"): pg.rect(tx - 1, y + .5, it["nw"], 10, fill="#FFFFFF"); pg.text(tx, y + 8.2, it["n"], "R", 7.4, GREY)
            draw_lines(pg, tx + it["nw"], y, it["lines"], FS, halo=True)
        else:
            yb = y + (it["h"] - 2.5 if "sl" not in it else min(it["h"] - 2.5, max(th + 3.5, it["h"] / 2)))
            s = 1 if xb > xa else -1
            ty = yb - th - 1.6
            lx = min(xa, xb) + (6 if s > 0 else 9)
            if it.get("n"):
                pg.rect(lx - 1, ty + .5, it["nw"], 10, fill="#FFFFFF"); pg.text(lx, ty + 8.2, it["n"], "R", 7.4, GREY)
            draw_lines(pg, lx + it["nw"], ty, it["lines"], FS, halo=True)
            tip = xb - s * (1.5 if not it["lost"] else 16)
            pg.line(xa + (s * 5 if it.get("both") else 0), yb, tip - s * (4 if not it["lost"] else 0), yb, col, 1.05, dash)
            if it["lost"]:
                pg.line(tip - 4, yb - 4, tip + 4, yb + 4, RED, 1.6); pg.line(tip - 4, yb + 4, tip + 4, yb - 4, RED, 1.6)
            elif it["dash"]:
                pg.line(tip - s * 6.5, yb - 3.2, tip, yb, col, 1.05); pg.line(tip - s * 6.5, yb + 3.2, tip, yb, col, 1.05); pg.line(tip - s * 4, yb, tip, yb, col, 1.05)
            else:
                pg.poly([(tip, yb), (tip - s * 7, yb - 3.3), (tip - s * 7, yb + 3.3)], fill=col)
            if it.get("both"): pg.poly([(xa + s * 1.5, yb), (xa + s * 8.5, yb - 3.3), (xa + s * 8.5, yb + 3.3)], fill=col)
        if "sl" in it:
            x0, x1, sl, fill = it["sl"]
            pg.rect(ox + x0, y + .5, x1 - x0, len(sl) * FN * 1.2 + 6.5, fill=fill or "#FBF6E3", stroke="#B5B9AE", lw=.6)
            draw_lines(pg, ox + x0 + 6, y + 3.3, sl, FN)


# ---------------------------------------------------------------- tables, key, screens
class Table:
    def __init__(self, title, widths, rows, w, size=8.5):
        self.title, self.rows, self.s = title, rows, size
        tot = sum(widths); self.cw = [v / tot * w for v in widths]; self.w = w
        self.cells = [[wrap(("**%s**" % c if i == 0 and c else c), self.cw[j] - 8, size) for j, c in enumerate(r)] for i, r in enumerate(rows)]
        self.hs = [max(len(c) for c in r) * size * 1.2 + 5.5 for r in self.cells]
        if not any(rows[0]): self.cells[0], self.hs[0] = [], 2
        self.natural = 20 + sum(self.hs)

    def draw(self, pg, ox, oy, h):
        pad = max(0, min(5, (h - self.natural) / len(self.hs)))
        pg.text(ox, oy + 11.6, self.title, "B", 11.5, NAVY); y = oy + 18
        for i, (r, rh) in enumerate(zip(self.cells, self.hs)):
            rh += pad if r else 0
            if i == 0 and r: pg.rect(ox, y, self.w, rh, fill="#DDE5E9")
            x = ox
            for j, c in enumerate(r):
                draw_lines(pg, x + 4, y + 2.8 + pad / 2, c, self.s); x += self.cw[j]
            y += rh
            pg.line(ox, y, ox + self.w, y, "#C3CBD0", .6)
        return y


class Key:
    """Explains the marks used on every sheet."""
    ROWS = [("solid", "A call, or something a person does"), ("dash", "The answer to a call"), ("lost", "A message that does not arrive"),
            ("scr", "A screen in the inventory, as drawn"), ("chg", "A screen in the inventory whose wording or buttons must change (Sheet 14)"),
            ("new", "A screen that is not in the inventory yet (Sheet 14)"), ("wait", "A wait, and its limit"),
            ("page", "A text message to the on-call pharmacist"), ("ml", "An entry on the Morning List; nobody is paged"),
            ("money", "Where the money stands"), ("lock", "Where the ScriptLedger lock stands"), ("alt", "One of these happens"), ("ref", "Drawn on another sheet")]

    def __init__(self, w): self.w = w; self.natural = 20 + 16.5 * len(self.ROWS)

    def draw(self, pg, ox, oy, h):
        pg.text(ox, oy + 11.6, "Key", "B", 11.5, NAVY); y = oy + 20
        for k, t in self.ROWS:
            cy = y + 7
            if k in ("solid", "dash", "page", "lost"):
                col = RED if k == "page" else NAVY
                pg.line(ox + 2, cy, ox + 48, cy, col, 1.1, (4.5, 2.6) if k == "dash" else None)
                if k == "dash": pg.line(ox + 44, cy - 3.2, ox + 50, cy, col, 1.1); pg.line(ox + 44, cy + 3.2, ox + 50, cy, col, 1.1)
                elif k == "lost": pg.line(ox + 44, cy - 4, ox + 52, cy + 4, RED, 1.6); pg.line(ox + 44, cy + 4, ox + 52, cy - 4, RED, 1.6)
                else: pg.poly([(ox + 54, cy), (ox + 47, cy - 3.3), (ox + 47, cy + 3.3)], fill=col)
            elif k in ("scr", "chg", "new"):
                draw_lines(pg, ox + 14, y + 1, wrap("<b>%s</b>" % {"scr": "S-07", "chg": "S-16*", "new": "S-22"}[k], 60, FS), FS)
            elif k == "wait": draw_lines(pg, ox + 8, y + 1, wrap("<back:%s>max 12 s</back>" % AMBER, 80, FS), FS)
            elif k in ("money", "lock", "ml"):
                f = {"money": "#DCEFE3", "lock": "#DCE8F5", "ml": "#E9E2F2"}[k]
                pg.rect(ox + 2, y + 1, 54, 11.5, fill=f, stroke="#B5B9AE", lw=.6); pg.text(ox + 29, y + 9.6, {"money": "MONEY", "lock": "LOCK", "ml": "MORNING"}[k], "B", 7.6, "#111111", "c")
            elif k in ("alt", "ref"):
                pg.rect(ox + 2, y + 1, 54, 11.5, fill="#FFFFFF", stroke=NAVY if k == "ref" else GREY); pg.rect(ox + 2, y + 1, 22, 11.5, fill=NAVY if k == "ref" else GREY)
                pg.text(ox + 13, y + 9.6, k, "B", 8, "#FFFFFF", "c")
            yy = draw_lines(pg, ox + 66, y + 1.5, wrap(t, self.w - 68, FN), FN)
            y = max(y + 16.5, yy + 4)
        return y


class Screens:
    """Small wireframes in the style of the screen inventory.
    row: code | name | bar colour | headline | body | buttons (comma list, last is primary) | bay grid yes/no | what changes"""
    def __init__(self, rows, w, cols): self.rows, self.w, self.cols = rows, w, cols; self.natural = 0

    def draw(self, pg, ox, oy, h):
        n = -(-len(self.rows) // self.cols); gw = 22
        cw = (self.w - gw * (self.cols - 1)) / self.cols; ch = h / n
        for i, (code, name, bar, head, body, btn, grid, why) in enumerate(self.rows):
            x, y = ox + (i % self.cols) * (cw + gw), oy + (i // self.cols) * ch
            draw_lines(pg, x, y, wrap(f"<b>{code}</b>  <b>{name}</b>", cw, 11), 11)
            y += 16; sh = cw * .5625
            pg.rect(x, y, cw, sh, fill="#FFFFFF", stroke=NAVY, lw=1.2, r=4)
            pg.rect(x, y + 3, cw, 13, fill={"red": RED, "teal": TEAL}.get(bar, NAVY))
            pg.text(x + 7, y + 12.2, "NightShelf   Tazewell Pike Drug", "R", 7, "#FFFFFF"); pg.text(x + cw - 7, y + 12.2, "English | Español", "R", 7, "#FFFFFF", "r")
            gr = grid.isdigit(); tw = cw - 18 - (116 if gr else 0)
            yy = draw_lines(pg, x + 9, y + 24, wrap("**%s**" % head, tw, 18), 18, NAVY) + 5
            draw_lines(pg, x + 9, yy, wrap(body, tw, 12), 12)
            if gr:
                for r in range(4):
                    for c in range(6):
                        pg.rect(x + cw - 114 + c * 17.5, y + 27 + r * 18.5, 16, 17, fill=TEAL if r * 6 + c + 1 == int(grid) else "#F1F4F5", stroke=GREY, lw=.5)
            bs = [b.strip() for b in btn.split(",") if b.strip()]
            bx = x + cw - 9
            for j, b in enumerate(reversed(bs)):
                bw = max(96, sw(b, "B", 10.5) + 20); bx -= bw
                prim = j == 0
                pg.rect(bx, y + sh - 33, bw, 24, fill=NAVY if prim else "#FFFFFF", stroke=NAVY, r=3); pg.text(bx + bw / 2, y + sh - 17.3, b, "B", 10.5, "#FFFFFF" if prim else NAVY, "c"); bx -= 6
            draw_lines(pg, x, y + sh + 7, wrap(why, cw, 10), 10)
        return oy + h


# ---------------------------------------------------------------- sheets
def read_sheet(path):
    src = open(path, encoding="utf-8").read()
    for k in sorted(SET, key=len, reverse=True): src = src.replace("$" + k, SET[k])
    meta = dict(re.findall(r"^' sheet-(\w+):\s*(.*)$", src, re.M))
    el = {}
    for m in re.finditer(r"^@startuml\s+(\w+)\n(.*?)^@enduml", src, re.S | re.M): el[m[1]] = ("uml", m[2])
    for m in re.finditer(r"^@table\s+(\w+)\s*\|\s*(.*?)\s*\|\s*([\d. ]+?)(?:\|\s*([\d.]+)\s*)?\n(.*?)^@endtable", src, re.S | re.M):
        el[m[1]] = ("table", m[2], [float(v) for v in m[3].split()], [[c.strip() for c in r.split("|")] for r in m[5].strip("\n").split("\n")], float(m[4] or 8.5))
    for m in re.finditer(r"^@screens\s+(\w+)\s+(\d+)\n(.*?)^@endscreens", src, re.S | re.M):
        el[m[1]] = ("screens", int(m[2]), [[c.strip() for c in r.split(" | ")] for r in m[3].strip().split("\n")])
    return meta, el


def build(path, n, total):
    meta, el = read_sheet(path)
    pg = Page(); pg.title = f"Sheet {n}. {meta['title']}"
    pg.rect(0, 0, W, 8, fill=NAVY)
    pg.text(MX, 32, meta["title"], "B", 18, NAVY)
    draw_lines(pg, MX, 38.5, wrap(meta["purpose"], W - 2 * MX - 90, 9.6), 9.6, "#333333")
    pg.text(W - MX, 33, f"Sheet {n} of {total}", "B", 13, NAVY, "r")
    pg.line(MX, H - 25, W - MX, H - 25, LINE, .7)
    pg.text(MX, H - 14, SET["project"], "R", 8, GREY)
    pg.text(W / 2, H - 14, SET["foot"], "R", 8, GREY, "c")
    pg.text(W - MX, H - 14, SET["issue"], "R", 8, GREY, "r")
    cols = [c.split() for c in meta["layout"].split("|")]
    gap = 26; tot = sum(float(c[0]) for c in cols); avail = W - 2 * MX - gap * (len(cols) - 1)
    x = MX; warn = []; fill = []
    for ci, c in enumerate(cols):
        w = float(c[0]) / tot * avail
        objs = []
        for name in c[1:]:
            if name == "key": objs.append(Key(w)); continue
            e = el[name]
            objs.append(Panel(parse_uml(e[1]), w) if e[0] == "uml" else Table(e[1], e[2], e[3], w, e[4]) if e[0] == "table" else Screens(e[2], w, e[1]))
        h = H - TOP - BOT - 6; y = TOP
        need = sum(o.natural for o in objs) + 12 * (len(objs) - 1)
        if need > h: warn.append(f"column {ci + 1} is {need - h:.0f} pt too tall")
        fill.append(f"{need / h:.0%}")
        spare = max(0, h - need)
        for o in objs:
            share = o.natural + (spare * (o.natural / need) if len(objs) > 1 else spare)
            y = o.draw(pg, x, y, share if o.natural else h) + 12
        if ci: pg.line(x - gap / 2, TOP, x - gap / 2, H - BOT - 4, "#D5DBDF", .7)
        x += w + gap
    print(f"{os.path.basename(path):44s}", "; ".join(warn) or "fits", "(" + ", ".join(fill) + " full)")
    return pg


def main():
    for k, v in re.findall(r'^!\$(\w+)\s*=\s*"(.*)"', open(os.path.join(HERE, "sheets", "style.iuml"), encoding="utf-8").read(), re.M):
        SET[k] = v
    files = sorted(glob.glob(os.path.join(HERE, "sheets", "*.puml")))
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "NightShelf_sequence_diagrams.pdf")
    c = canvas.Canvas(out, pagesize=(W, H)); c.setTitle("NightShelf pickup: sequence diagrams"); c.setAuthor("Third Creek Kiosk Company"); c.setSubject(SET["issue"])
    os.makedirs(os.path.join(HERE, "svg"), exist_ok=True)
    for i, f in enumerate(files, 1):
        pg = build(f, i, len(files)); pg.to_pdf(c)
        pg.to_svg(os.path.join(HERE, "svg", os.path.basename(f).replace(".puml", ".svg")))
    c.save()


if __name__ == "__main__":
    main()
