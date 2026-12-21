# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## C-0412\_Covering-Letter.docx

[Open the file](output/C-0412_Covering-Letter.docx) · Word document, 39 KB

**Baggs Square Auction Gallery**

Utica, New York

June 26, 2026

Ms. Astrid Clark

Director of Saleroom Connections

Northway Auction Exchange, Albany, New York

**Application C-0412: interaction diagrams for certification**

Dear Ms. Clark,

I enclose the diagram set, 26 sheets with the conformance schedule bound in, and its editable source. The system rehearsed on June 11, Rostrum 4.6.1, meets one of your twelve rules, meets two only under conditions, and does not meet nine. We propose nine changes, called release 4.7.0 on the sheets. They are designed but not yet built. The Gallery will not connect for Sale 2607 until they have been shown to work in a second rehearsal with you, for which I ask for a date in the week of July 6.

##### Lot 214

**Paddle 117 should have had the lot, at \$1,400, and did.** Your bidder’s NX-7E52F8 and the room bid came in 9 thousandths of a second apart at the same figure. Paragraph 8 of our Terms prefers the room unless the auctioneer has already called the next figure, and he could not yet have seen the internet bid. The fault is that we did not tell you your bid had been displaced.

**NX-7E5331, at \$1,500, was not in time.** The two times you quote come from two clocks. The podium computer, which timed the hammer, was 1.402 seconds fast. The hammer fell at 14:06:28.501 and the bid reached us at 28.559, 58 thousandths of a second later. Your own trace shows it sent at 28.520. Your bidder has been told otherwise, and I ask you to correct that. Told promptly of the \$1,400, the bidder might have bid again in time. We cannot know, and I am sorry for it. (Sheets R214-1, R214-2.)

##### Two lots you did not ask about

**Lot 211 went to the wrong bidder.** NX-7E4B90, \$2,500, reached us 0.70 seconds before the hammer, waited for a credit limit, and was refused as closed. It should have had the lot (D-D1). **On lot 209** your bidder 88‑4471 was told that a bid of \$1,200 was refused when it was leading, bid \$1,300 against it, and so took the lot at one step too much (B-D1).

##### The rules not met, and our position on opening day

| **Rule**                               | **Release 4.6.1**                                                            | **On July 18, with release 4.7.0**                                                   |
|----------------------------------------|------------------------------------------------------------------------------|--------------------------------------------------------------------------------------|
| **CR-2 One disposition**               | A bid sent twice while undecided is decided twice.                           | Met. Each reference is entered once and has one recorded answer.                     |
| **CR-4 Displacement**                  | A room bid never names the Exchange bid it displaces.                        | Met while the line is up and our sending process is running.                         |
| **CR-5 One leader**                    | Equal bids can both be taken. Paragraph 8 is not in the system.              | Met. Room and internet bids take turns under one procedure that applies paragraph 8. |
| **CR-6, CR-7 Sequence, delivery**      | The count restarts at 1 after a restart. Events are dropped after 6 seconds. | Met. Events are kept in the permanent record and sent until you answer.              |
| **CR-8 Snapshot**                      | It does not say which event it runs to.                                      | Met.                                                                                 |
| **CR-9 Closing**                       | A bid in time can be refused. lot.closing is not sent.                       | Met, with two limits given below.                                                    |
| **CR-11 Corrections**                  | UNDO is reported as an ordinary price, which you do not apply.               | Met. lot.correction is sent, with the reason and full state.                         |
| **CR-12 Time**                         | Console events were 1.4 seconds ahead.                                       | Met. All times come from one server, kept to UTC.                                    |
| **CR-1, CR-10 (met under conditions)** | A slow limit enquiry, a restart or a failed event can make us late.          | Met while the line is up and your first transmission reaches us.                     |

**The two limits on CR-9.** A bid of \$1,000 or more is refused if you have given us no credit limit for the bidder in the last 15 minutes, though we ask every 8. A bid in time is also refused if both our receiving processes fail together in the last moment before the hammer; the auctioneer may then reopen the lot.

##### What becomes of a bidder’s offer, from July 18

- **Received.** An offer is made when our public address receives it (paragraph 9 of the Terms), not when it is sent. One that never reaches us was never made, and is reported as refused when the lot closes.

- **Accepted.** We say so only once the bid is in our permanent record. It leads until a higher bid, or a room bid at the same figure taken before the next figure is called. You are told of either at once.

- **Refused.** The refusal is final for that reference. The bidder may bid again under a new one.

- **Pending.** This is rare. One final answer follows, within five seconds of your first sending it.

- **At the hammer.** An offer received before the hammer is decided on its merits, even if the decision comes after it. One received later is refused.

##### Where a rule and our own practice or Terms pull against each other

1.  **Closing (CR-9).** The rule lets us close your intake at fair warning. Paragraph 7 of our Terms keeps internet bidding open until the hammer, and a good third of our last bids come after fair warning. We close at the hammer.

2.  **The SOLD board (CR-9).** The rule makes the result wait for bids in flight. Our auctioneer does not wait for a machine, and the board lights within one second. We decide every bid received before the hammer within 0.6 seconds and light the board from our own record. Your lot.sold follows, usually at about one second.

3.  **Equal bids (CR-5).** The system must apply paragraph 8, but that turns on what the auctioneer has said aloud. The clerk, who until now had nothing to do on a tie, will press a key when the next figure is called.

4.  **Withdrawals (CR-11).** Our practice puts the earlier bid back. We understand section 2-328(3) of the Uniform Commercial Code to say that a retraction does not revive an earlier bid. After a withdrawal the lot will therefore stand with no leader. After a clerk’s mistake the earlier bid does lead again, because it was never truly outbid. I should be glad of Ms. Guzman’s view (F-P1, F-P2).

I shall have our written saleroom procedures amended to match before the second rehearsal.

##### What we ask of you

Besides the rehearsal date and the word to your bidder, please confirm that your event count for Sale 2607 has been set back to zero. Our system used that sale number on June 11 and left your count at 57; unless it is cleared, our first 57 events on July 18 would be ignored. Two smaller points on lot.closing and bid.disposition are on sheet G-3.

Yours sincerely,

Beverly Papadakis

Owner, Baggs Square Auction Gallery

Enclosures: diagram set (PDF, 26 sheets); editable source of the diagrams. Copy: Tuan Wood

## C-0412\_Interaction-Diagrams.pdf

[Open the file](output/C-0412_Interaction-Diagrams.pdf) · PDF, 243 KB

```
--- page 1 of 26 ---
Applicant
Baggs Square Auction Gallery, Utica, NY
Application
C-0412
Sheet title
Index, and the rehearsal lot by lot
Sheet
G-1
Status
INDEX
Release
4.6.1 and 4.7.0 (planned)
Date
June 26, 2026
Page
1 of 26
G-1 Index, and the rehearsal lot by lot
Read first. Deployed sheets (D) show Rostrum 4.6.1 as it stands on the date of submission. Proposed sheets (P) show one design, release 4.7.0, which the Gallery will operate on July 18, 2026. It is not yet built.
SHEETS
Sheet
Shows
Example used
G-1, G-2, G-3
Index; who takes part and how to read the drawings; the proposed design
on one page
A-D1, A-P1
A. An Exchange bid received, decided and published
Lot 208
B-D1
B. The edge’s timer runs out; one bid decided twice
Lot 209, as it happened
B-D2
B. All other timers; the Exchange sends again; the engine does not answer
Worked from the code
B-P1, B-P2
B. One bid, one decision; a bid that has to wait
Lot 209
C-D1, C-P1
C. A room bid and an Exchange bid for the same amount
Lot 214
R214-1,
R214-2
Lot 214 reconstructed, with the finding on who should have had it
Lot 214, as it happened
D-D1
D. Fair warning, hammer, result, with a bid in hand
Lot 211, as it happened
D-P1, D-P2
D. The same; and the closing interrupted, or the lot reopened
Lot 211
E-D1, E-P1
E. The Exchange does not answer
Lot 208
E-D2, E-P2
E. The relay restarts; the snapshot
Lots 216 and 217, as they
happened
F-D1, F-P1
F (i). A bidder withdraws the leading bid
Worked from the code
F-D2, F-P2
F (ii). The clerk has entered a bid that was never made
Lot 212, as it happened
S-1, S-2
Conformance schedule, CR-1 to CR-12
FOR A READER WHO DOES NOT READ CODE
Each sheet can be read from its right-hand panel and from the table at its foot. The last column of that table says, for
each outcome, what becomes of the bidder’s offer.
EVIDENCE
“Log” is the Gallery’s rehearsal log of June 11; “trace” is the Exchange’s. File names with line numbers refer to the
Rostrum 4.6.1 source. In the log the console’s lines carry a clock that was 1.402 s fast. On these sheets they are
corrected, with the original in parentheses. The proof is on R214-2.
JUNE 11, LOT BY LOT
On the bids made, two lots went wrong: 211 went to the wrong bidder, and 209 at one step too much. In seven others the Exchange held
something untrue or was not told of a displacement. Only lots 208 and 210 show no fault.
Lot
Gallery’s record
Exchange’s record
Finding
Sheet
207
Sold, $300, paddle 131
The same
Right buyer. NX-7E41C2 was displaced and not
named
C-D1
208
Sold, $750, website W-2031
The same
Right. NX-7E42A9 was named when a website
bid displaced it
A-D1
209
Sold, $1,300, NX-7E474A
The same, but NX-7E4713
“rejected”
Right bidder, wrong price. NX-7E4713 led at
$1,200, was reported refused, and the bidder bid
again against it
B-D1
210
Passed
The same
Right
211
Sold, $2,250, paddle 142
The same
Wrong buyer. NX-7E4B90, $2,500, arrived 0.70 s
before the hammer and was refused. It should
have had the lot
D-D1
212
Sold, $850, paddle 125
The same
Right buyer. For 15.6 s the Exchange held a bid
of $850 that was never made, or no longer stood
F-D2
213
Sold, $475, NX-7E5038
The same
Right. NX-7E5011 was displaced earlier and not
named
C-D1
214
Sold, $1,400, paddle 117
$1,400, saleroom, “disputed”
Right buyer. NX-7E52F8 was displaced and not
named. NX-7E5331 arrived 58 ms after the
hammer
R214-1, R214-2
215
Sold, $325, paddle 133
The same
Right buyer. NX-7E5540 was displaced and not
named
C-D1
216
Sold, $400, website W-2017
Open at $325
Right buyer. The feed had died; NX-7E570C was
invited to bid a figure already passed
E-D2
217
Sold, $100, website W-2044
Never opened
Exchange bidders could not bid
E-D2
NAMES USED IN THE EXAMPLES
Bid references such as NX-7E52F8 are real, from June 11. NX-a, NX-b, NX-1, NX-2 and NX-3 are invented for cases that did not arise.
ABBREVIATIONS
H: the moment of the hammer. ms: thousandths of a second. Accepted, rejected, pending: the dispositions of the Connect reference.
Displaced: accepted, and then outbid, or overtaken by a bid that the Terms prefer.

--- page 2 of 26 ---
Applicant
Baggs Square Auction Gallery, Utica, NY
Application
C-0412
Sheet title
Who takes part, and how to read the drawings
Sheet
G-2
Status
KEY
Release
4.6.1 and 4.7.0 (planned)
Date
June 26, 2026
Page
2 of 26
G-2 Who takes part, and how to read the drawings
The notation is UML 2.5 sequence notation. Time runs down the page. Each vertical line is one process or one person.
NOTATION
Waiting call. The sender stops until the answer comes. A bare “done” is not drawn.
Message sent without waiting. The sender goes on at once.
Reply to a waiting call.
Lost message. Sent, and reaches nobody.
Bar on a lifeline: that process is at work on a call.
PERMANENT. Written to the Gallery’s record in PostgreSQL. From here it survives a
restart.
met
runs out
Time limit, with its value, drawn over the stretch in which it runs.
CR-5
Departure from that rule of Part 3, at that point. Deployed sheets only.
belief or state
State. What that party holds or believes from here on.
alt
Frame. alt: one branch of several. opt: only if. loop: repeated. par: at the same time,
in no fixed order. ref: drawn on another sheet.
Process stops (on a lifeline), or a time limit runs out (on a limit).
PROCESSES AND PEOPLE
Lifeline
Runs on
What it does now (4.6.1)
What changes (4.7.0)
Northway Exchange
The Exchange
Sends bids; takes events; holds its bidders’ limits
Nothing
edge
Office server
The Gallery’s public address (nginx). Passes each request to a
gateway. “Received” means received here
Stamps the time of receipt; shorter waits
gateway-1, gateway-2
Office server
Two copies of one program, used in turn. Take in bids and give
the answers; answer the snapshot; feed the website
Enter each bid in the register; answer from it
redis
Office server
The queue of internet bids, and the announcements from
process to process. An announcement is heard only by those
listening at that instant
Wake-up calls only. Nothing depends on it
engine
Office server
Decides internet bids, one at a time. Asks the Exchange for limits Decides by the shared procedure; never holds up
other bids
postgres
Office server
The permanent record: lots, bids, approved bidders
Also the register of bids, the ledger of events, the
limits, and the shared procedure
relay
Office server
Sends events to the Exchange
Sends from the ledger; fetches limits ahead;
carries out the closing
console
Podium computer
The clerk’s screen and the auctioneer’s hammer button. Writes
to postgres directly, so that the room never waits for the internet
The same, by the shared procedure; keys NEXT,
WITHDRAWN, ENTRY ERROR, REOPEN
SOLD board
Saleroom
Shows the result
Nothing
Clerk
Podium
Enters room bids, fair warning, corrections
Presses NEXT; picks the bid to be taken out
Auctioneer
Podium
Takes bids, presses the hammer button
May reopen a lot
Internet desk
Back office
Watches the system
Is alerted if the Exchange does not answer
WHAT IS LEFT OUT OF SOME DRAWINGS
A-D1, A-P1 and B-D1 show the whole path: edge, gateway, redis, engine, postgres. Elsewhere, where a process only hands a message on and nothing turns on it, its line is
left out and the next lifeline says so: “through the edge”, “queue in redis not drawn”. Nothing is left out where its failure or delay would change the outcome. The second
gateway is drawn where it matters which one acts.
WHAT “PERMANENT” MEANS
PERMANENT marks the commit in postgres. Before it, a bid can vanish in a restart and no one has been told that it was accepted. After it, the bid is in the Gallery’s
record of the sale, which by paragraph 11 of the Terms is prima facie evidence of the bids made.
GUARANTEED, AND ONLY HAPPENS TO BE SO
Each sheet separates the two. “Guaranteed” means that the design allows nothing else. “Only happens to be so” means that it was seen, or is usual, but a delay of a few
thousandths of a second could make it otherwise.

--- page 3 of 26 ---
Applicant

… (the rest is in the original file)
```

## diagram-source/fonts/RobotoCondensed-Bold.ttf

[Open the file](output/diagram-source/fonts/RobotoCondensed-Bold.ttf) · TTF file, 297 KB

TTF file (297 KB).

## diagram-source/fonts/RobotoCondensed-Italic.ttf

[Open the file](output/diagram-source/fonts/RobotoCondensed-Italic.ttf) · TTF file, 322 KB

TTF file (322 KB).

## diagram-source/fonts/RobotoCondensed-Regular.ttf

[Open the file](output/diagram-source/fonts/RobotoCondensed-Regular.ttf) · TTF file, 294 KB

TTF file (294 KB).

## diagram-source/README.md

[Open the file](output/diagram-source/README.md) · text, 2 KB

# Source of the interaction diagrams, application C-0412

| Folder or file | What it is |
|---|---|
| `sheets/*.txt` | One plain-text file per sheet. This is the source: edit these. |
| `sheets/set.txt` | Applicant, application number, date, and the order of the sheets. |
| `render.py` | Draws the sheets. |
| `svg/*.svg` | Each sheet as drawn, for anyone who prefers to edit in Inkscape, Illustrator or Visio. |
| `fonts/` | Roboto Condensed (Apache License 2.0). |

## To redraw the set

    pip install reportlab
    python3 render.py                    # the whole set, one folder up, and svg/
    python3 render.py draft.pdf D-P1     # one sheet, to draft.pdf

For each sheet the program prints the smallest lettering used and the space left.
"OVER" means that the text no longer fits and has to be shortened.

## A sheet file

The head gives title block, summary and lifelines, from left to right:

    life: ID | name | second line | proc, db, ext or person | relative spacing

`--- body` is the drawing, from top to bottom:

| Line | Draws |
|---|---|
| `EX -> GW: text` | waiting call |
| `EX ->> GW: text` | message sent without waiting |
| `GW --> EX: text` | reply |
| `->x`, `->>x`, `-->x` | the same, lost |
| `alt: guard`, `else: guard`, `end` | combined fragment; also `opt`, `loop`, `par` with `and` |
| `ref: A..B \| text` | reference to another sheet |
| `timer: name \| ID \| label`, then `stop: name` or `stop: name \| runs out` | time limit |
| `commit: ID \| text` | the PERMANENT mark |
| `state: ID \| text`, `note: ID \| text`, `note: A..B \| text` | state, note |
| `down: ID`, `up: ID` | process stops, starts |

Options go at the end of a line in `[[ ]]`, separated by semicolons: `t=` time at the left,
`cr=CR-2,CR-4` rule marks, `id=` a name, `w=` width of the text, `side=l` or `r`, `gap=` spacing.

Messages are numbered by the program. `#name` in any text becomes the number of the message
with that `id`; `#D-P1.name` refers to a message on another sheet.

`--- side` is the right-hand panel and `--- foot` the table of outcomes. G and S sheets use `--- page`.

## diagram-source/render.py

[Open the file](output/diagram-source/render.py) · Python code, 38 KB

```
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

… (the rest is in the original file)
```

## diagram-source/sheets/A-D1.txt

[Open the file](output/diagram-source/sheets/A-D1.txt) · text, 5 KB

```
sheet: A-D1
status: DEPLOYED
release: Rostrum 4.6.1
title: An Exchange bid is received, decided and published
brief: The figures are those of lot 208 on June 11: bid NX-7E42A9 at $600, over $550 in the room. The frame for bids of $1,000 and more did not run for that bid and is drawn from the code.
sidew: 208
life: BID | Exchange bidder | | person | 1
life: EX | Northway Exchange | | ext | .9
life: EDGE | edge | nginx, the public address | proc | 1.1
life: GW | gateway-1 | or gateway-2, in turn | proc | .95
life: RED | redis | queue and feed | proc | 1.15
life: ENG | engine | decides bids, one at a time | proc | .95
life: PG | postgres | the permanent record | db | 1.15
life: REL | relay | sends events to the Exchange | proc | 1.15
life: CON | console | on the podium computer | proc | .95
life: AUC | Auctioneer | reads the clerk’s screen | person | .9
life: WEB | Website bidders | browsers | person | .9
--- body
BID ->> EX: bids $600 on lot 208
EX -> EDGE: POST /connect/v2/bids: NX-7E42A9, $600
timer: ex | EX | Exchange waits 2,500 ms
EDGE -> GW: the same request
timer: ed | EDGE | edge waits 2,000 ms
GW -> PG: is this bidder approved for the sale? [[at=a]]
PG --> GW: yes (if not: rejected, unknown_bidder) [[at=b]]
GW -> RED: add the bid to the queue [[id=queue]]
GW -> RED: wait for the decision
timer: gw | GW | gateway 3,000 ms
RED --> ENG: next bid in the queue [[id=take]]
opt: the bid is $1,000 or more, and no limit for this bidder has been fetched in the last 15 minutes
ENG -> EX: GET limit for this bidder. Until it answers, no other bid on any lot is decided [[cr=CR-1,CR-9; id=limit]]
timer: lim | ENG | 2,500 ms [[dx=9]]
EX --> ENG: limit (median 310 ms, 99th percentile 2,300 ms). None, or 503: the bid is rejected, limit_unavailable [[id=limans]]
stop: lim
end
ENG -> PG: lock the lot and read it [[id=lock]]
PG --> ENG: open, $550; next figure $600
alt: lot is open, and the bid is at least the next figure
ENG -> PG: write the bid; NX-7E42A9 leads at $600; commit [[id=write; w=180]]
commit: PG | NX-7E42A9 accepted at $600
ENG ->> RED: publish lot.price $600; stored nowhere [[cr=CR-7; id=pub; w=200]]
par:
RED ->> REL: lot.price
REL -> EX: POST event, next seq from the relay’s own memory [[cr=CR-6; id=event; w=220]]
timer: rel | REL | 1,500 ms [[dx=9]]
EX --> REL: 200 received
stop: rel
and:
RED ->> CON: lot.price
CON ->> AUC: blue line: $600. He calls it and asks $650 [[w=130]]
and:
RED ->> GW: lot.price (both gateways)
GW ->> WEB: $600, next figure $650, over the live socket
and:
ENG ->> RED: decision: accepted
RED --> GW: accepted [[id=ans]]
stop: gw
GW -> RED: keep this answer 600 s, for a repeat [[id=keep; w=160]]
GW --> EDGE: 200 accepted
stop: ed
EDGE --> EX: 200 accepted
stop: ex
EX ->> BID: accepted [[id=told]]
end
else: otherwise: lot not open (lot_closed), or bid below the next figure (below_minimum)
ENG ->> RED: rejected, with the reason. Nothing is written to postgres or published [[w=250]]
ref: BID..RED | answered as in messages #ans to #told, but “rejected”. The bidder is told at once and invited to bid the asking price
end
--- side
# What happens
The Exchange’s request passes through two processes to a queue. The engine takes bids from the queue one by one, checks each against the lot, and writes an accepted bid to the permanent record. Only then is anyone told.
# Guaranteed
- “Accepted” is sent only after the commit. No road leads to it that does not pass the PERMANENT mark. (engine.js 102, 114)
- While the engine holds the lot (message #lock), no other process can change that lot until the commit.
# Only happens to be so
- The event (#event) and the answer (#told) are sent by different processes and race. On June 11 the event reached the Exchange from 1 ms after to 4 ms before the answer on every bid answered first time.
- The room, the website and the relay hear of the bid only if each is listening at that instant.
- Two internet bids are decided in the order they join the queue, which is not always the order they arrived.
# How long each party waits
Exchange 2,500 ms, then sends again (B-D2). Edge 2,000 ms, then tries the other gateway (B-D1). Gateway 3,000 ms. Engine 2,500 ms for a limit. Relay 1,500 ms, three attempts (E-D1).
# Departures from the rules
- CR-1 Met while limits are held. A limit enquiry, for this bidder or for one ahead in the queue, can use up the 2,500 ms.
- CR-9 A bid in time can wait here until after the hammer and be refused. It happened on lot 211: sheet D-D1.
- CR-7 A message published while the relay is down is lost: E-D2.
- CR-6 The count is in memory and starts again from 1 at a restart: E-D2.
# Not checked
Bids under $1,000 are not checked against the limit. This is by configuration (LIMIT_THRESHOLD) and will not change.
--- foot
Accepted | $600. Leader NX-7E42A9. NX-7E42A9 accepted. | $600. Leader NX-7E42A9. NX-7E42A9 accepted. | It is made and recorded, and leads the lot until a higher bid, or a room bid of the same amount (C-D1), displaces it.
Rejected: below_minimum, lot_closed or unknown_bidder | $550. Leader paddle 128. The refusal is in the log only, not in the record. | $550. Leader saleroom. NX-7E42A9 rejected, with the reason. | It is refused for good. The bidder is told at once and may bid again under a new reference.
Rejected: over_limit or limit_unavailable (bids of $1,000 and more) | The lot as it was before. No entry for the bid. | The lot as it was before. The bid_ref rejected, with the reason. | It is refused for good. With limit_unavailable, only because the limit did not come back in 2,500 ms; the bid was never compared with the lot.
```

## diagram-source/sheets/A-P1.txt

[Open the file](output/diagram-source/sheets/A-P1.txt) · text, 5 KB

```
sheet: A-P1
status: PROPOSED
release: Rostrum 4.7.0 (planned)
title: An Exchange bid is received, decided and published
brief: The bid of sheet A-D1, through the design the Gallery will operate on July 18. Changes 1 to 9 are listed on G-3 and are carried through every proposed sheet.
sidew: 208
life: BID | Exchange bidder | | person | 1
life: EX | Northway Exchange | | ext | .9
life: EDGE | edge | nginx, the public address | proc | 1.1
life: GW | gateway-1 | or gateway-2, in turn | proc | .95
life: RED | redis | carries wake-up calls only | proc | 1.15
life: ENG | engine | decides internet bids | proc | .95
life: PG | postgres | the permanent record | db | 1.15
life: REL | relay | events and limits | proc | 1.15
life: CON | console | on the podium computer | proc | .95
life: CLK | Clerk | | person | .8
life: AUC | Auctioneer | | person | .75
life: WEB | Website bidders | browsers | person | .9
--- body
loop: for every approved bidder: on approval, then every 8 minutes; not more than 5 enquiries a second in all
REL -> EX: GET limit, before any bid needs it [[id=lim]]
timer: l | REL | 2,500 ms [[dx=9]]
EX --> REL: limit and as_of
stop: l
REL -> PG: store it; relied on for 15 minutes from as_of [[w=200]]
end
BID ->> EX: bids $600 on lot 208
EX -> EDGE: POST: NX-7E42A9, $600
timer: ex | EX | Exchange waits 2,500 ms
EDGE -> GW: stamped with time of receipt [[w=140; id=stamp]]
timer: ed | EDGE | 400 ms
GW -> PG: enter NX-7E42A9 in the register of bids: received, not decided. A reference can be entered once only [[id=reg; at=a; w=400]]
GW ->> RED: wake the engine
timer: gw | GW | 250 ms
RED ->> ENG: wake
ENG -> PG: take oldest undecided bid; lock its lot; read lot and limit [[id=lock; w=240]]
PG --> ENG: open, $550; next figure $600; limit on file
alt: the bid is good
ENG -> PG: in one commit: the bid, the lot at $600, “accepted” in the register, event seq 9 [[id=write; w=330]]
commit: PG | NX-7E42A9 accepted, with its event
ENG ->> RED: wake all: lot 208 has changed
par:
RED ->> REL: wake. If this is lost, the relay looks for itself within 250 ms
REL -> EX: POST seq 9, read from the ledger of events in postgres [[id=event]]
timer: rel | REL | 1,500 ms [[dx=9]]
EX --> REL: 200: seq 9 is marked delivered
stop: rel
and:
RED ->> GW: wake
GW -> PG: read the decision in the register
PG --> GW: accepted [[at=b]]
stop: gw
GW --> EDGE: 200 accepted [[id=ans]]
stop: ed
EDGE --> EX: 200 accepted
stop: ex
EX ->> BID: accepted [[id=told]]
and:
RED ->> CON: lot 208 at $600
CON ->> AUC: blue line, $600, on the clerk’s screen. He calls $650 [[w=190]]
CLK -> CON: NEXT: the next figure has been called (see C-P1) [[w=190; id=next]]
and:
GW ->> WEB: $600, next figure $650
end
else: lot not open, below the next figure, or over the limit
ENG -> PG: “rejected” and the reason in the register; commit. Also permanent [[w=330; id=rej]]
ref: BID..PG | answered as in messages #ans to #told, but “rejected” with the reason. No event is sent: the lot has not changed
else: $1,000 or more, and no limit from the last 15 minutes
ref: BID..PG | sheet B-P2: the Exchange is told “pending”, and the decision follows as bid.disposition
end
--- side
# What happens
Every internet bid is first entered in a register in the permanent record. The engine then decides it and writes four things together: the bid, the lot, the answer and the event. Either all four exist or none does. Everyone is told from that record.
# Guaranteed
- One bid_ref has one entry and one answer, however often it is sent. (change 1)
- No call to the Exchange is made while a bid with a limit on file is being decided. (2)
- The lot is held from the reading to the commit. (3)
- An accepted bid always has its event, numbered in the order of the commits. (4)
# Only happens to be so
- The event (#event) and the answer (#told) still race. It does not matter: both are read from one record and agree.
- The room’s blue line and the website hear by redis. A lost message there is put right by the next change. The decision and the hammer never rely on it.
# How long each party waits
Exchange 2,500 ms. Edge 400 ms, then the other gateway. Gateway 250 ms, then answers 202. Relay 1,500 ms, then again without end (E-P1). The usual time to answer is about 0.1 s, as on June 11.
# Changes on this sheet
1 register of bids. 2 limits fetched ahead. 3 one locked step, and the clerk’s NEXT key (#next). 4 ledger of events. 5 nested time limits. 8 one clock: the edge stamps the time of receipt, and occurred_at is taken from the office server.
--- foot
Accepted | $600. Leader NX-7E42A9. NX-7E42A9 accepted. Event 9 on file. | $600. Leader NX-7E42A9. NX-7E42A9 accepted. | It is made and recorded, and leads until displaced. If it is displaced the bidder is told by name within 1,000 ms.
Rejected | $550. Leader paddle 128. NX-7E42A9 rejected, with the reason. | $550. Leader saleroom. NX-7E42A9 rejected, same reason. | It is refused for good, on its merits. A repeat of the same reference gets the same answer.
Pending (rare) | $550 until decided. NX-7E42A9 received, not decided. | $550. NX-7E42A9 pending. | The bidder is shown “waiting for the saleroom” and has a final answer within 5,000 ms: B-P2.
```

## diagram-source/sheets/B-D1.txt

[Open the file](output/diagram-source/sheets/B-D1.txt) · text, 5 KB

```
sheet: B-D1
status: DEPLOYED
release: Rostrum 4.6.1
title: The edge’s timer runs out, and one bid is decided twice (lot 209)
brief: As it happened on June 11, from the rehearsal log and the Exchange’s trace. The limit enquiry took 2.19 s; the edge waits 2 s. The other timers on the path are on B-D2.
sidew: 222
life: BID | Exchange bidder | 88-4471 | person | 1
life: EX | Northway Exchange | | ext | .9
life: EDGE | edge | nginx, the public address | proc | 1.05
life: GW2 | gateway-2 | | proc | .85
life: GW1 | gateway-1 | | proc | .8
life: RED | redis | queue, and kept answers | proc | 1.0
life: ENG | engine | one bid at a time | proc | 1
life: PG | postgres | the permanent record | db | 1.15
life: REL | relay | sends events to the Exchange | proc | 1.15
--- body
note: PG | Lot 209 is open at $1,100. Leader: paddle 117 [[w=150]]
BID ->> EX: bids $1,200
EX -> EDGE: NX-7E4713, $1,200 [[t=14:02:41.104]]
timer: ex | EX | Exchange 2,500 ms
EDGE -> GW2: copy 1 [[t=41.144]]
timer: ed | EDGE | edge 2,000 ms
GW2 -> RED: queue copy 1; wait up to 3,000 ms [[t=41.149; w=190]]
RED --> ENG: copy 1 [[t=41.151]]
ENG -> EX: GET limit for 88-4471. The queue stands still behind it [[t=41.152; id=lim; cr=CR-1]]
timer: li | ENG | engine 2,500 ms [[dx=9]]
stop: ed | runs out [[say=l]]
EDGE -> GW1: copy 2. The edge takes the silence for a stuck gateway, drops the first connection and asks the other gateway [[t=43.145; cr=CR-2; id=copy2; w=300]]
GW1 -> RED: has this bid_ref been answered? No: copy 1 is undecided. Queue copy 2 [[t=43.151; id=look; w=330]]
EX --> ENG: limit $5,000, after 2,192 ms [[t=43.344]]
stop: li
ENG -> PG: copy 1: lock and read. $1,100; next figure $1,200. Good [[t=43.347; w=240]]
ENG -> PG: write NX-7E4713; it leads at $1,200; commit [[t=43.356; w=210; id=write]]
commit: PG | NX-7E4713 accepted, $1,200
ENG ->> REL: lot.price $1,200, leader NX-7E4713 [[w=200; id=pub]]
RED --> ENG: copy 2 [[t=43.361]]
ENG ->> GW2: copy 1: accepted
GW2 -->x EDGE: accepted. Nobody is listening [[t=43.362; id=lost; w=120]]
ENG -> PG: copy 2: lock and read. $1,200; next figure $1,300 [[t=43.365; w=240; id=second]]
note: ENG | The bid is measured against itself and refused: below_minimum [[cr=CR-2; w=165; id=self]]
ENG ->> GW1: copy 2: rejected [[t=43.367]]
GW1 -> RED: keep “rejected” as the answer for this bid_ref. It replaces “accepted” [[t=43.371; w=330]]
REL -> EX: seq 18: $1,200, leader NX-7E4713  [[t=43.398; id=ev; w=360]]
GW1 --> EDGE: 200 rejected, below_minimum [[w=150]]
EDGE --> EX: 200 rejected, below_minimum [[t=43.412; id=rej; w=160]]
stop: ex
EX ->> BID: refused; bid $1,300 if you wish
BID ->> EX: bids $1,300, against own bid [[t=48.870]]
ref: EX..REL | as A-D1: NX-7E474A, $1,300, accepted at 48.927. Sold to it at $1,300 at 14:03:02.0
--- side
# What happens
One request became two. The edge gave up on the first gateway after 2 seconds and sent the bid to the second, not knowing that the first copy was still in hand. The engine accepted copy 1, then refused copy 2 because $1,200 was already bid, by the same bid.
Only the refusal reached the Exchange. The bidder was told “refused” while the Gallery’s record had the bid leading.
# What it cost the bidder
! The bidder was invited to bid $1,300 and did, against the same bidder’s own $1,200. No one else bid after $1,200. On the bids made, lot 209 should have gone to 88-4471 at $1,200, not $1,300.
# Guaranteed
Nothing that protects the bidder here. The check for a repeated bid_ref (#look) finds only bids already **answered**, not bids in hand.
# Only happens to be so
That the copy accepted was the one whose answer was lost. Whenever the edge’s timer runs out on a bid that is then accepted, the same follows.
# How long each party waits
The edge 2,000 ms per gateway, two gateways: up to 4,000 ms, longer than the Exchange’s 2,500. The answer took 2,308 ms, 192 ms inside the limit.
# Departures from the rules
- CR-2 One bid_ref, two dispositions: accepted in the record and in event 18, rejected in the answer. (nginx.conf 51–53; gateway.js 128–145)
- CR-1 Met this time. One slower enquiry would break it.
# Evidence
Rehearsal log 14:02:41.145 to 43.441. Exchange trace: NX-7E4713 “rejected: below_minimum”, 2,308 ms; seq 18 “leader_ref on file as rejected”.
--- foot
At 14:02:43.5 | $1,200. Leader NX-7E4713. NX-7E4713 accepted. | $1,200. Leader NX-7E4713. NX-7E4713 **rejected**. | It was accepted and led, and the bidder was told that it was refused.
At the hammer, 14:03:02.0 | Sold, $1,300. Leader NX-7E474A. Both bids accepted. | Sold, $1,300. Leader NX-7E474A, accepted. NX-7E4713 rejected. | The bidder bought at $1,300. On the bids made, $1,200 was enough.
```

## diagram-source/sheets/B-D2.txt

[Open the file](output/diagram-source/sheets/B-D2.txt) · text, 5 KB

```
sheet: B-D2
status: DEPLOYED
release: Rostrum 4.6.1
title: The remaining timers: the Exchange sends again, and the engine does not answer
brief: Worked out from the code and the configured values; neither case arose on June 11. Times are from the Exchange’s first transmission, with 40 ms allowed for the line. Example: a bid of $1,200 over $1,100, from a bidder with no limit on file.
sidew: 258
life: BID | Exchange bidder | | person | 1
life: EX | Northway Exchange | | ext | 1
life: EDGE | edge | nginx, the public address | proc | 1.0
life: GW1 | gateway-1 | | proc | .85
life: GW2 | gateway-2 | | proc | .85
life: ENG | engine | queue in redis not drawn | proc | 1.2
life: PG | postgres | the permanent record | db | 1.1
life: REL | relay | | proc | .9
--- body
alt: the limit enquiry is slow
EX -> EDGE: NX-a, $1,200, first transmission [[t=0.000 s]]
timer: e1 | EX | 2,500 ms
EDGE -> GW1: copy 1
timer: d1 | EDGE | 2,000 ms
GW1 -> ENG: queue copy 1; wait up to 3,000 ms [[t=0.045]]
ENG -> EX: GET limit [[t=0.048]]
timer: l1 | ENG | 2,500 ms [[dx=9]]
stop: d1 | runs out
EDGE -> GW2: copy 2 [[t=2.041]]
GW2 ->> ENG: queue copy 2
stop: e1 | runs out [[say=l]]
EX -> EDGE: same bid_ref, second transmission [[t=2.500; cr=CR-1]]
EDGE -> GW1: copy 3. No answer is on file yet, so it too is queued [[t=2.540; w=230]]
stop: l1 | runs out
ENG ->> GW1: copy 1: rejected, limit_unavailable. The request it answers has been closed, so no one hears it [[t=2.548; w=300; cr=CR-9]]
ENG -> EX: copy 2: GET limit, afresh
EX --> ENG: limit $5,000 [[t=2.860]]
ENG -> PG: copy 2: write NX-a; it leads at $1,200; commit
commit: PG | NX-a accepted [[w=110]]
ENG ->> GW1: copy 3: rejected, below_minimum, against itself [[t=2.880; cr=CR-2; w=240]]
GW1 --> EX: 200 rejected, below_minimum [[t=2.925; cr=CR-1,CR-2; w=220]]
EX ->> BID: refused
REL -> EX: lot.price $1,200, leader NX-a
else: the engine is stopped for 8 seconds
loop: 3 transmissions, 2,500 ms apart
EX -> EDGE: NX-a [[t=0, 2.5, 5.0]]
EDGE -> GW1: one copy, then after 2,000 ms another to gateway-2. Each is queued [[w=270]]
end
EX ->> BID: “not placed”, and listed for manual enquiry [[t=7.500; cr=CR-1; w=130]]
GW1 -->x EDGE: 504 after 3,000 ms. The edge has long gone [[w=130]]
ENG -> PG: on restart: first copy accepted; the five others are refused against it [[t=8.0; cr=CR-2; w=240; gap=1.5]]
commit: PG | NX-a accepted, after the bidder was told “not placed”
REL -> EX: lot.price $1,200, leader NX-a
end
--- side
# Every timer on the path
widths: 34,15,51
| Who waits, for what | Value | When it runs out
| Exchange, for our answer | 2,500 ms | Closes, sends again; 3 times in all
| Edge, to connect to a gateway | 1,000 ms | Tries the other gateway
| Edge, for a gateway’s answer | 2,000 ms | Sends a second copy to the other gateway (B-D1)
| Gateway, for the engine | 3,000 ms | Answers 504. Never heard: the edge leaves first
| Gateway, for a free connection on which to wait | none | Waits without limit; 60 bids may wait at once in each gateway
| Engine, for the limit | 2,500 ms | Rejects: limit_unavailable
| Exchange, for its own limit figure | 2,500 ms | 503. Arrives after the engine’s own timer has run out
| Decision left for a gateway | 30 s | Discarded
| Answer kept for repeats | 600 s | A later repeat would be decided afresh
| Website bidder’s request, at the edge | 10 s | Error shown
# The fault
The limits are the wrong way round: the inner parties wait longer than the outer. Each outer timer therefore makes a new copy while the old one is alive, and each copy is decided on its own.
# Only happens to be so
Which copy is accepted, and which answer is heard. If the second enquiry failed too, the Exchange would hear “limit_unavailable” and a later copy could still be accepted.
# Departures from the rules
- CR-1 First answer 2.9 s after the first transmission, or none. (compose 36, 58; nginx.conf 51)
- CR-2 Several dispositions for one bid_ref. After a restart the engine also decides again any bid it had not signed off. (engine.js 122–131)
- CR-9 A bid refused because a timer ran out has not been decided on its merits. (engine.js 57)
--- foot
Slow limit | $1,200. Leader NX-a. NX-a accepted (copies 1 and 3 refused, in the log only). | $1,200. Leader NX-a by the event; NX-a **rejected** by the answer. | It leads, and the bidder has been told that it was refused.
Engine stopped | $1,200. Leader NX-a. NX-a accepted, about 8 s late. | Leader NX-a by the event; NX-a “not placed”, with the enquiry desk. | It leads, and the bidder has been told that it was never placed. If no one bids higher, the bidder has bought the lot.
```

## diagram-source/sheets/B-P1.txt

[Open the file](output/diagram-source/sheets/B-P1.txt) · text, 4 KB

```
sheet: B-P1
status: PROPOSED
release: Rostrum 4.7.0 (planned)
title: A gateway does not answer, or the answer is lost: one bid, one decision
brief: The bid of B-D1 (lot 209, $1,200 over $1,100). The bidder’s limit has been fetched ahead, so nothing waits for it. Times are from the Exchange’s first transmission.
sidew: 252
life: BID | Exchange bidder | 88-4471 | person | 1
life: EX | Northway Exchange | | ext | 1
life: EDGE | edge | nginx, the public address | proc | 1
life: GW2 | gateway-2 | | proc | .85
life: GW1 | gateway-1 | | proc | .85
life: ENG | engine | woken through redis | proc | 1.1
life: PG | postgres | the permanent record | db | 1.15
life: REL | relay | | proc | 1
--- body
EX -> EDGE: NX-7E4713, $1,200 [[t=0.000 s]]
timer: e1 | EX | Exchange 2,500 ms
EDGE -> GW2: copy 1, stamped received at 0.040
timer: d1 | EDGE | 400 ms
alt: gateway-2 is stuck before it can enter the bid
note: GW2 | nothing is done [[w=60]]
else: gateway-2 enters the bid, then falls silent
GW2 -> PG: enter NX-7E4713: received 0.040, not decided
end
stop: d1 | runs out
EDGE -> GW1: copy 2, with the same stamp: received at 0.040 [[t=0.440; id=c2; w=190]]
timer: d2 | EDGE | 400 ms
GW1 -> PG: enter NX-7E4713. If it is there already, this changes nothing [[w=260; id=reg]]
GW1 ->> ENG: wake
timer: g | GW1 | 250 ms [[dx=9]]
ENG -> PG: lock the lot, decide, and commit: bid, lot at $1,200, “accepted”, event [[w=250]]
commit: PG | NX-7E4713 accepted, once
GW1 -> PG: read the decision [[gap=.6]]
PG --> GW1: accepted [[at=b]]
stop: g
GW1 --> EDGE: 200 accepted
stop: d2
alt: the answer arrives
EDGE --> EX: 200 accepted [[t=0.51; id=ok]]
stop: e1
EX ->> BID: accepted
else: the answer is lost on the line, and the Exchange sends again
EDGE -->x EX: 200 accepted
EX -> EDGE: NX-7E4713 again: second transmission [[t=2.500; w=180]]
EDGE -> GW2: (or gateway-1: it makes no difference) [[w=150]]
GW2 -> PG: enter NX-7E4713: already there, and decided [[w=250; id=again]]
PG --> GW2: accepted [[at=b]]
GW2 --> EDGE: 200 accepted
EDGE --> EX: 200 accepted [[t=2.60; id=ok2]]
EX ->> BID: accepted
end
note: GW2..PG | If the stuck gateway wakes later and enters its old copy, it finds the same entry and the same answer. Nothing is decided twice.
REL -> EX: lot.price $1,200, leader NX-7E4713: agrees with the answer [[w=260]]
--- side
# What happens
The bid is entered in the register under its bid_ref, and postgres allows one entry for each. Copies and repeats all find that one entry and are given its one answer.
# The limits now nest
widths: 46,20,34
| Who waits, for what | Value | Was
| Exchange, for our answer | 2,500 ms | same
| Edge, two gateways in turn | 2 × 400 ms | 2 × 2,000 ms
| Edge, to connect | 100 ms | 1,000 ms
| Gateway, for the decision | 250 ms, then 202 | 3,000 ms, then 504
| Gateway takes over the decision | 1,800 ms after receipt | none
| Engine, for a limit not on file | 1,500 ms (B-P2) | 2,500 ms
| Last moment to decide; after it the bid is refused | 2,200 ms after receipt | none
| Answer kept for repeats | permanently | 600 s
Each limit ends before the one outside it. If one gateway is stuck, the Exchange still has its answer in under 1 s.
# Guaranteed
- One bid_ref has one disposition. (change 1)
- A repeat can never be measured against itself.
- The time of receipt is the first arrival at the edge, even if the second gateway does the work.
# Not in the Gallery’s hands
If the Exchange’s first transmission never arrives, or our answer is lost, the answer follows the second transmission at about 2.6 s. The bid is still decided once, but CR-1’s 2,500 ms is missed.
# What this would have meant for lot 209
NX-7E4713 is accepted at $1,200 in about 0.1 s. The bidder is told that the bid leads, has no reason to bid $1,300, and buys at $1,200.
# Changes on this sheet
1 register. 2 limits ahead. 5 nested time limits. 8 one clock.
--- foot
Answered at 0.5 s, by the other gateway | $1,200. Leader NX-7E4713. NX-7E4713 accepted. | $1,200. Leader NX-7E4713. NX-7E4713 accepted. | It is accepted and leads, and the bidder is told so.
First answer lost; answered at 2.6 s | $1,200. Leader NX-7E4713. NX-7E4713 accepted. | $1,200. Leader NX-7E4713. NX-7E4713 accepted. | The same. The bidder waits 2 s longer to hear it.
```

## diagram-source/sheets/B-P2.txt

[Open the file](output/diagram-source/sheets/B-P2.txt) · text, 4 KB

```
sheet: B-P2
status: PROPOSED
release: Rostrum 4.7.0 (planned)
title: A bid that cannot be decided at once: pending, then one final answer
brief: This arises only if the Exchange has given no limit for the bidder in the last 15 minutes although asked repeatedly, or if the engine is stopped. Times are from the Exchange’s first transmission. Example: $1,200 over $1,100.
sidew: 236
life: BID | Exchange bidder | | person | 1
life: EX | Northway Exchange | | ext | 1
life: EDGE | edge | nginx, the public address | proc | .95
life: GW | gateway-1 | or gateway-2, in turn | proc | 1
life: ENG | engine | woken through redis | proc | 1.1
life: PG | postgres | the permanent record | db | 1.15
life: REL | relay | | proc | 1
--- body
EX -> EDGE: NX-a, $1,200 [[t=0.000 s]]
timer: e1 | EX | 2,500 ms
EDGE -> GW: stamped received at 0.040
timer: d | EDGE | 400 ms
GW -> PG: enter NX-a: received 0.040, not decided
GW ->> ENG: wake
timer: g | GW | 250 ms
opt: the engine is running
ENG -> PG: lock and read: $1,200 is the next figure, but there is no limit on file. Release the lot [[w=270]]
ENG ->> EX: GET limit. The engine goes on with other bids while it waits [[t=0.06; w=270; id=ask]]
timer: li | ENG | engine 1,500 ms [[dx=9]]
end
stop: g | runs out
GW -> PG: mark NX-a “told pending” [[w=170; id=mark]]
GW --> EDGE: 202 pending
stop: d
EDGE --> EX: 202 pending [[t=0.34; id=p202]]
stop: e1
timer: pe | EX | pending: 5,000 ms from first transmission
EX ->> BID: waiting for the saleroom
alt: the limit arrives in time
EX ->> ENG: limit $5,000 [[t=0.4 to 1.5]]
stop: li
ENG -> PG: lock the lot, read it afresh, decide, and commit: bid, lot, “accepted”, events [[w=270]]
commit: PG | NX-a accepted
else: no limit comes: 503, or 1,500 ms run out
ENG -> PG: “rejected, limit_unavailable” in the register; event; commit [[t=1.56; w=270; id=nolim]]
commit: PG | NX-a rejected
else: the engine is stopped
GW -> PG: the gateway decides by the same procedure, 1,800 ms after receipt. With no limit on file: limit_unavailable [[t=1.84; w=290; id=take]]
commit: PG | NX-a accepted or rejected, once
end
REL -> EX: bid.disposition for NX-a, as recorded; then lot.price, if accepted [[w=300; id=disp]]
EX --> REL: 200 received
stop: pe
EX ->> BID: accepted, or refused [[t=by 1.9; id=fin]]
--- side
# What happens
The bidder is told at once that the bid has arrived and is waiting. The final answer follows as an event. It comes from the register, so it is the only one there will ever be.
# Guaranteed
- The slow enquiry holds up nobody else’s bid. (change 2)
- A bid is decided against the lot as it stands at that moment, not as it stood when the bid arrived.
- Whoever decides (engine, gateway, or console at the hammer), the same procedure runs inside postgres, under the same lock, and finds the bid decided if another was first. (3)
- If the gateway finds the bid already decided when it goes to mark it pending (#mark), it gives the final answer instead.
# How long each party waits
Engine 1,500 ms for the limit. The final answer is sent about 1.9 s after the first transmission at the latest.
If the first transmission was lost and the bid came with the second, everything above happens 2.5 s later: by about 4.4 s, still inside the Exchange’s 5,000 ms.
No bid is decided in the bidder’s favor more than 2,200 ms after receipt. After that it is refused, because the Exchange may by then have shown “not placed”.
# If the hammer falls while a bid is pending
The console settles it within 600 ms of the hammer: D-P1. With still no limit on file it is refused, limit_unavailable.
# Not in the Gallery’s hands
A bid that first reaches us with the third transmission, at 5.0 s, is answered, but too late for CR-1.
# Changes on this sheet
1 register. 2 limits. 3 one locked step. 4 ledger. 5 nested time limits.
--- foot
Limit arrives, bid good | $1,200. Leader NX-a. NX-a accepted. | $1,200. Leader NX-a. NX-a accepted (by event). | It is accepted and leads from the commit, not from the time it was sent.
Limit arrives, bid over the limit or overtaken | The lot as it then stands. NX-a rejected: over_limit or below_minimum. | The same, NX-a rejected (by event). | It is refused on its merits. The bidder may bid again.
No limit | $1,100. Leader paddle 117. NX-a rejected: limit_unavailable. | $1,100. Leader saleroom. NX-a rejected (by event). | It is refused because the Exchange could not vouch for it. The lot goes on.
```

## diagram-source/sheets/C-D1.txt

[Open the file](output/diagram-source/sheets/C-D1.txt) · text, 4 KB

```
sheet: C-D1
status: DEPLOYED
release: Rostrum 4.6.1
title: A room bid and an Exchange bid for the same amount at the same moment
brief: Three orders are possible, a few thousandths of a second apart. The published Terms (paragraph 8) give one answer for all of them; the system gives three. Figures are those of lot 214, where the first order occurred. Full times are on R214-1.
sidew: 226
life: BID | Exchange bidder | | person | 1
life: EX | Northway Exchange | | ext | 1
life: GW | gateway-2 | through the edge | proc | .95
life: ENG | engine | queue in redis not drawn | proc | 1.1
life: PG | postgres | the permanent record | db | 1.2
life: CON | console | on the podium computer | proc | 1.1
life: CLK | Clerk | enters bids the auctioneer takes | person | 1
life: REL | relay | sends events to the Exchange | proc | 1
--- body
note: PG | $1,300 is bid. Next figure $1,400 [[w=150]]
par: the two bids arrive together
BID ->> EX: bids $1,400
EX -> GW: NX-7E52F8, $1,400
GW -> ENG: queue, and wait
and:
CLK -> CON: ENTER, paddle 117, $1,400
end
alt: 1. the console reads the lot while the engine is deciding (this happened on lot 214)
ENG -> PG: lock the lot; read $1,300
CON -> PG: read the lot, without a lock: $1,300 too [[cr=CR-5; id=r1; w=190]]
ENG -> PG: NX-7E52F8 leads at $1,400; commit [[w=180]]
commit: PG | NX-7E52F8 accepted, $1,400 [[side=l]]
CON -> PG: without looking again: paddle 117 leads at $1,400 [[cr=CR-5; id=w1; w=190]]
commit: PG | Paddle 117, $1,400, in its place [[side=l]]
ENG --> GW: accepted
GW --> EX: 200 accepted
REL -> EX: lot.price $1,400, NX-7E52F8 leads: applied
REL -> EX: lot.price $1,400, saleroom, no outbid_ref: not applied [[cr=CR-4; id=e1]]
else: 2. the engine has committed before the console reads
ENG -> PG: lock the lot; NX-7E52F8 leads at $1,400; commit [[w=230]]
commit: PG | NX-7E52F8 accepted, $1,400 [[side=l]]
CON -> PG: read the lot
PG --> CON: $1,400; next figure $1,500
CON --> CLK: refused: below_minimum, $1,500 is asked [[cr=CR-5; id=r2; w=190]]
REL -> EX: lot.price $1,400, NX-7E52F8 leads: applied
else: 3. the console has written before the engine reads
CON -> PG: paddle 117 leads at $1,400
commit: PG | Paddle 117, $1,400 [[side=l]]
REL -> EX: lot.price $1,400, saleroom: applied
ENG -> PG: lock the lot; read $1,400; next figure $1,500
ENG --> GW: rejected: below_minimum
GW --> EX: 200 rejected, below_minimum. Correct
end
--- side
# What the Terms say
Paragraph 8: the room bid is preferred, provided the auctioneer has not already called for the next figure. In all three orders drawn here he has not.
# What happens
1. Both bids are accepted and the room ends in front, but the Exchange is not told so.
2. The room bid is refused, although the Terms prefer it.
3. The room bid leads and the Exchange bid is refused. This is the only order in which record, Exchange and Terms agree.
# Guaranteed
The engine holds the lot while it decides, so two internet bids can never both be taken at one figure.
# Only happens to be so
Who leads. It depends on which process reads first. Nothing in the system knows paragraph 8, or whether the next figure has been called.
# How long each party waits
As on A-D1 for the Exchange bid. The console waits for the lock if the engine has it: 4 ms longer on lot 214. The clerk’s screen has no time limit.
# Departures from the rules
- CR-5 The console reads and writes the lot in separate steps, without holding it, so the last to write leads (console.js 56–71). Equal bids are not ranked by the Terms.
- CR-4 No room bid names the Exchange bid it displaces (console.js 73–75). This is so at **every** amount, not only at equal ones. On June 11 it happened on lots 207, 212, 213, 214 and 215.
# Also possible from the same cause
A room bid entered as the hammer is pressed can be written after the lot is sold, because the write does not check that the lot is still open (console.js 65–71).
--- foot
1. Read together | $1,400. Leader paddle 117. NX-7E52F8 accepted. | $1,400. Leader NX-7E52F8. NX-7E52F8 accepted. | Accepted and displaced, and the bidder is not told. If sold, the lot is marked “disputed”.
2. Exchange first | $1,400. Leader NX-7E52F8. NX-7E52F8 accepted. Paddle 117 not recorded. | $1,400. Leader NX-7E52F8. NX-7E52F8 accepted. | It leads, though the Terms prefer the room. The room bidder must go to $1,500.
3. Room first | $1,400. Leader paddle 117. NX-7E52F8 refused (in the log only). | $1,400. Leader saleroom. NX-7E52F8 rejected: below_minimum. | It is refused at once, as the Terms require, and the bidder is asked for $1,500.
```

## diagram-source/sheets/C-P1.txt

[Open the file](output/diagram-source/sheets/C-P1.txt) · text, 5 KB

```
sheet: C-P1
status: PROPOSED
release: Rostrum 4.7.0 (planned)
title: A room bid and an Exchange bid for the same amount at the same moment
brief: The two bids of lot 214 again. Each takes its turn at the lot, and the one procedure that both use applies paragraph 8 of the Terms. Whichever comes first, the same bidder leads.
sidew: 244
life: BID | Exchange bidder | | person | 1
life: EX | Northway Exchange | | ext | 1
life: GW | gateway-2 | through the edge | proc | .95
life: ENG | engine | woken through redis | proc | 1.1
life: PG | postgres | the permanent record | db | 1.2
life: CON | console | on the podium computer | proc | 1.1
life: CLK | Clerk | enters bids, presses NEXT | person | 1
life: AUC | Auctioneer | | person | .8
life: REL | relay | sends events to the Exchange | proc | .9
--- body
note: PG | $1,300 is bid. Next figure $1,400 [[w=150]]
par: the two bids arrive together
BID ->> EX: bids $1,400
EX -> GW: NX-7E52F8, $1,400
GW -> PG: enter it in the register
GW ->> ENG: wake
and:
AUC ->> CLK: takes $1,400 from paddle 117
CLK -> CON: ENTER, paddle 117, $1,400
end
alt: the Exchange bid reaches the lot first
ENG -> PG: lock the lot; NX-7E52F8 leads at $1,400; event 47; commit [[w=240]]
commit: PG | NX-7E52F8 accepted, $1,400 [[side=l]]
GW --> EX: 200 accepted [[id=acc]]
CON ->> CLK: blue line: $1,400. The figure beside ENTER stays at $1,400 until NEXT is pressed [[id=blue; w=230]]
alt: the auctioneer has not called $1,500: the room bid is preferred
CON -> PG: lock the lot (waiting its turn); paddle 117 leads at $1,400; event 48 names NX-7E52F8 as displaced; commit [[w=230; id=tie]]
commit: PG | Paddle 117, $1,400. NX-7E52F8 displaced [[side=l]]
REL -> EX: seq 47: $1,400, leader NX-7E52F8: applied
REL -> EX: seq 48: $1,400, saleroom, outbid_ref NX-7E52F8: applied [[id=out]]
EX ->> BID: outbid at $1,400; $1,500 is asked
else: he has called $1,500 over the blue line
AUC ->> CLK: “fifteen hundred?”
CLK -> CON: NEXT [[id=next]]
CON -> PG: next figure called on this lot; commit
note: PG..CLK | A room bid at $1,400 is now refused. The room must bid $1,500, and NX-7E52F8 leads until it does.
end
else: the room bid reaches the lot first
CON -> PG: lock the lot; paddle 117 leads at $1,400; event 47; commit [[w=230]]
commit: PG | Paddle 117, $1,400 [[side=l]]
ENG -> PG: lock the lot; “rejected, below_minimum”; commit [[w=230]]
GW --> EX: 200 rejected, below_minimum
EX ->> BID: refused; $1,500 is asked
end
--- side
# What happens
Engine and console use one procedure, kept inside postgres: lock the lot, read it, apply the Terms, write the bid, the lot and the event, commit. The second to arrive waits a few thousandths of a second and then sees what the first did.
# Guaranteed
- One leader at every moment. (change 3)
- At an equal amount the room bid is preferred until NEXT has been pressed. Between two internet bids the first **received at the edge** is preferred, even if the other was decided first. These are the two limbs of paragraph 8.
- The bid displaced is named in the same commit, and sent by the relay within 1,000 ms while the line is up. (4)
# What the clerk must do
The system cannot hear the auctioneer. When Mr. Hunt calls the next figure over a blue bid, the clerk presses NEXT. Paragraph 3 of the saleroom procedures now says that on a tie the clerk need do nothing; that sentence has to change.
If NEXT is forgotten, the room keeps its preference. The Exchange bidder is then told at once of being outbid, and may go on.
# Only happens to be so
The Exchange may hear “outbid” (#out) before “accepted” (#acc). Both are true and neither undoes the other.
# How long each party waits
Exchange bid: as on A-P1. The room waits only for the lock, never for the Exchange.
# What this would have meant for lot 214
The same buyer, paddle 117, but the bidder would have known by about 14:06:23.5 of being outbid, with some five seconds left to bid $1,500.
# Changes on this sheet
1 register. 3 one locked step, with the Terms in it. 4 ledger.
--- foot
Room preferred (next figure not called) | $1,400. Leader paddle 117. NX-7E52F8 accepted, displaced. | $1,400. Leader saleroom. NX-7E52F8 accepted, displaced at the same amount. | It is accepted, then loses its place to the room at the same figure. The bidder is told within 1,000 ms and may bid $1,500.
Next figure already called | $1,400. Leader NX-7E52F8. NX-7E52F8 accepted. | $1,400. Leader NX-7E52F8. NX-7E52F8 accepted. | It leads. A room bidder must bid $1,500 to displace it.
Room bid there first | $1,400. Leader paddle 117. NX-7E52F8 rejected: below_minimum. | $1,400. Leader saleroom. NX-7E52F8 rejected: below_minimum. | It is refused at once. The bidder may bid $1,500.
```

## diagram-source/sheets/D-D1.txt

[Open the file](output/diagram-source/sheets/D-D1.txt) · text, 5 KB

```
sheet: D-D1
status: DEPLOYED
release: Rostrum 4.6.1
title: Fair warning, hammer and result, with an Exchange bid in hand (lot 211)
brief: As it happened on June 11. Times on the left are on the office server’s clock; the console’s own figures (1.402 s fast, see R214-2) are in parentheses. The bid arrived 0.7 s before the hammer and was refused as too late.
sidew: 236
life: BID | Exchange bidder | 90-1187 | person | .95
life: EX | Northway Exchange | | ext | 1
life: GW | gateway-2 | through the edge | proc | .9
life: ENG | engine | one bid at a time | proc | 1.05
life: PG | postgres | the permanent record | db | 1.15
life: CON | console | on the podium computer | proc | 1.15
life: CLK | Clerk | | person | .8
life: AUC | Auctioneer | | person | .8
life: BRD | SOLD board | | proc | .7
life: REL | relay | | proc | .8
--- body
note: PG | Lot 211 is open at $2,250. Leader: paddle 142 [[w=160]]
AUC ->> CLK: gives fair warning
CLK -> CON: FAIR WARNING
CON ->> REL: fair warning. The relay skips it: the Exchange is not told, and its bidders may go on bidding [[t=14:04:06.238 (07.640); w=270]]
BID ->> EX: bids $2,500
EX -> GW: NX-7E4B90, $2,500 [[t=08.462]]
timer: ex | EX | Exchange 2,500 ms
GW -> ENG: received, 0.70 s before the hammer, and queued [[t=08.502; id=recv; w=150]]
ENG -> EX: GET limit for 90-1187 [[t=08.509; id=lim]]
timer: li | ENG | 2,500 ms [[dx=9]]
note: ENG | W-5c07e1ab, a website bid of $2,500, arrives at 08.847 and waits in the queue behind it [[w=150; side=r]]
AUC -> CON: hammer [[t=09.201 (10.603); id=ham]]
CON -> PG: sell the lot to its leader. The console does not know that a bid is in hand [[cr=CR-9; id=sold; w=230]]
commit: PG | Lot 211 sold to paddle 142 at $2,250 [[side=l]]
par:
CON ->> REL: lot.sold $2,250, dated 10.608 by the podium clock [[t=09.206 (10.608); cr=CR-12; w=230]]
REL -> EX: seq 27: lot.sold, with no lot.closing before it [[t=09.253; cr=CR-9; id=s27]]
EX --> REL: 200, applied
and:
CON ->> BRD: SOLD, $2,250
end
EX --> ENG: limit $7,500, after 1,138 ms [[t=09.647; id=limans]]
stop: li
ENG -> PG: lock the lot and read it [[t=09.650]]
PG --> ENG: sold
ENG --> GW: rejected: lot_closed [[t=09.652; cr=CR-9; id=rej]]
GW --> EX: 200 rejected: lot_closed [[t=09.694]]
stop: ex
EX ->> BID: refused: the lot is closed
note: ENG | W-5c07e1ab is then refused in the same way, at 09.660 [[w=120; side=r]]
--- side
# What happens
The bid was in time, within the bidder’s limit, and at the figure asked. It waited 1.14 s for an answer about the limit, and the hammer fell meanwhile. The engine then found the lot sold.
# Who should have had lot 211
! **NX-7E4B90, at $2,500.** Internet bids are open until the hammer (Terms, paragraph 7), are made when received (9), and the lot goes to the highest bidder at the hammer (10). W-5c07e1ab, at the same figure, came second and yields to the first received (8).
The Exchange did not ask about this lot. We raise it because the bidder was wrongly refused.
# If the bid arrives after the hammer
It finds the lot sold and is refused, lot_closed. That is right: see NX-7E5331 on R214-2.
# Guaranteed
- The hammer and the engine cannot both act on the lot at the same instant: the first to lock it is done first.
# Only happens to be so
Whether a bid in time is decided before the hammer. It depends on how quickly the limit comes back and on how many bids are ahead.
# How long each party waits
The auctioneer waits for nothing, as he should. About 3 s pass from fair warning to hammer; a limit enquiry may take 2.5 s.
# Departures from the rules
- CR-9 A bid in time is not decided on its merits (engine.js 54–59, 74). lot.closing is never sent (relay.js 26–31). lot.sold goes out with a bid in hand (console.js 85–102).
- CR-12 occurred_at is 1.4 s ahead of UTC (console.js 33).
# Evidence
Rehearsal log 14:04:08.502 to 09.665; console lines at 14:04:10.603 and 10.608. Trace: seq 27, NX-7E4B90.
--- foot
As it happened | Sold, $2,250. Leader paddle 142. NX-7E4B90 refused (in the log only). | Sold, $2,250. Leader saleroom. NX-7E4B90 rejected: lot_closed. | **A good bid, made in time, was refused.** The two records agree with each other, and both are wrong under the Terms.
What should have been held | Sold, $2,500. Leader NX-7E4B90, accepted. | Sold, $2,500. Leader NX-7E4B90, accepted. | It should have bought the lot, on the bids received before the hammer.
Bid received after the hammer | Sold, $2,250. Leader paddle 142. The late bid refused (in the log only). | Sold, $2,250. Leader saleroom. The late bid rejected: lot_closed. | It is refused, rightly. It was made after the sale was complete.
```

## diagram-source/sheets/D-P1.txt

[Open the file](output/diagram-source/sheets/D-P1.txt) · text, 5 KB

```
sheet: D-P1
status: PROPOSED
release: Rostrum 4.7.0 (planned)
title: Fair warning, hammer and result, with Exchange bids on their way
brief: Lot 211 again, with three bids about the hammer: NX-1, received 10 ms before it; NX-2, sent before it but received 30 ms after; NX-3, sent before it and lost on the line. Times are from the hammer (H), all on the office server’s clock.
sidew: 250
life: BID | Exchange bidders | | person | .9
life: EX | Northway Exchange | | ext | 1
life: GW | gateway-1 | through the edge | proc | .95
life: ENG | engine | woken through redis | proc | .95
life: PG | postgres | the permanent record | db | 1.2
life: CON | console | on the podium computer | proc | 1.1
life: CLK | Clerk | | person | .75
life: AUC | Auctioneer | | person | .75
life: BRD | SOLD board | | proc | .7
life: REL | relay | | proc | .9
--- body
AUC ->> CLK: gives fair warning
CLK -> CON: FAIR WARNING. Room and website only: the Exchange stays open to the hammer, as paragraph 7 promises [[t=H − 3 s; w=250; id=fw]]
EX -> GW: NX-1, $2,500 [[t=H − 0.01 s]]
GW -> PG: enter NX-1: received H − 0.01
EX -> GW: NX-2, $2,750: on its way
EX ->x GW: NX-3, $2,750: lost on the line
AUC -> CON: hammer [[t=H; id=ham]]
CON -> PG: record the hammer at H, by the server’s clock; commit [[id=hcom; w=170]]
timer: set | CON | settling time, 600 ms [[dx=9]]
timer: brd | BRD | board within 1,000 ms [[dx=9]]
timer: res | REL | result within 5,000 ms of the hammer [[dx=9]]
ENG -> PG: NX-1 was received before H: decided on its merits; leads at $2,500; event n; commit [[t=H + 0.02; w=250; id=nx1]]
commit: PG | NX-1 accepted, $2,500 [[side=l]]
GW -> PG: enter NX-2: received H + 0.03 [[t=H + 0.03; gap=.5]]
REL -> EX: seq n: lot.price, $2,500, NX-1 leads
ENG -> PG: NX-2 was received after H: “rejected, lot_closed”; commit [[w=230; id=nx2]]
GW --> EX: NX-1 accepted; NX-2 rejected: lot_closed [[w=180]]
stop: set
CON -> PG: decide any bid received before H and still undecided; fix the result; event n+1, lot.closing; commit [[t=H + 0.60; w=250; id=settle]]
commit: PG | Result of lot 211: NX-1, $2,500 [[side=l]]
CON ->> BRD: SOLD, $2,500, internet [[t=H + 0.62; w=130]]
stop: brd
REL -> EX: seq n+1: lot.closing [[t=H + 0.65; id=closing]]
EX --> REL: 200: intake closed; in_flight: NX-3 (median 120 ms, 1,000 ms at most) [[w=290; id=inf]]
loop: for every bid_ref in in_flight
REL -> PG: read its decision. If it was never received, enter it as “rejected, lot_closed”. Event: bid.disposition; commit [[w=290; id=disp]]
REL -> EX: bid.disposition: NX-3 rejected, lot_closed
EX --> REL: 200 received
end
REL -> PG: every bid listed is settled: lot sold; event lot.sold; commit [[w=230; id=sold]]
REL -> EX: lot.sold, $2,500, NX-1 [[t=about H + 1 s; id=ls]]
stop: res
EX ->> BID: NX-1 bought; NX-2 and NX-3 too late
opt: NX-3 is sent again, 2,500 ms after the first time
EX -> GW: NX-3: already in the register
GW --> EX: 200 rejected: lot_closed, the same answer
end
--- side
# What happens
The hammer fixes one moment, H. A bid received before H is decided on its merits, even if the decision comes after it. A bid received after H is refused. Nothing else matters: not when it was sent, and not how long we took.
# Why 600 ms
A bid that reached the edge just before H is in the register within 500 ms even if one gateway is stuck (B-P1). So after 600 ms no bid in time is still to come, unless both gateways have failed, and the board can light inside the Gallery’s one second. The room never waits for the Exchange.
# Why lot.closing at the hammer
The rule allows it at fair warning. A third of the last bids come after fair warning, and the Terms keep the bidding open to the hammer, so we choose the hammer. It leaves 0.6 s after H, once the late decisions are made, because a lot.price sent after it would open the intake again.
# Guaranteed
- Every bid received before H and registered is decided before the board lights. (changes 5, 6)
- lot.sold is written only when each bid in in_flight has its final disposition with the Exchange.
- Once lit, the board is not changed by the system.
# Two limits, stated openly
- A bid in time, of $1,000 or more, from a bidder for whom the Exchange has given no limit is refused 600 ms after H: limit_unavailable.
- If both gateways fail at once, a bid in time may not be registered by H + 600 ms. It is refused, the internet desk is alerted, and the auctioneer may reopen the lot (D-P2).
# How long each party waits
Board: 0.6 s. Exchange’s result: about 1 s; under 2.5 s if it takes its full 1,000 ms over lot.closing.
# If the podium computer fails in those 600 ms
The relay completes the settlement by the same procedure.
# Changes on this sheet
1 register. 2 limits. 3 one locked step. 4 ledger. 5 nested time limits. 6 closing. 8 one clock.
--- foot
NX-1, received before the hammer | Sold, $2,500. Leader NX-1. NX-1 accepted. | Sold, $2,500. Leader NX-1. NX-1 accepted. | It was made in time, is decided on its merits, and buys the lot. (NX-7E4B90, also in time, was refused on June 11.)
NX-2, received after the hammer | Sold, $2,500. Leader NX-1. NX-2 rejected: lot_closed. | Sold, $2,500. Leader NX-1. NX-2 rejected: lot_closed. | It was made after the sale was complete (Terms, 9). The bidder is told at once.
NX-3, never received | Sold, $2,500. Leader NX-1. NX-3 rejected: lot_closed. | Sold, $2,500. Leader NX-1. NX-3 rejected: lot_closed (by event). | It was never made, since it never arrived (Terms, 9). The bidder has a definite answer in about 1 s.
```

## diagram-source/sheets/D-P2.txt

[Open the file](output/diagram-source/sheets/D-P2.txt) · text, 5 KB

```
sheet: D-P2
status: PROPOSED
release: Rostrum 4.7.0 (planned)
title: The closing interrupted: list of bids in flight lost, line down, lot reopened
brief: What follows D-P1 when the answer to lot.closing is lost, when there is no line to the Exchange at all, and when the auctioneer reopens a lot he has sold. Times are from the hammer (H).
sidew: 236
life: BID | Exchange bidders | | person | .9
life: EX | Northway Exchange | | ext | 1.1
life: REL | relay | the process that sends events | proc | 1.2
life: PG | postgres | the permanent record | db | 1.2
life: CON | console | on the podium computer | proc | 1.1
life: AUC | Auctioneer | | person | .9
life: BRD | SOLD board | | proc | .8
--- body
alt: the answer to lot.closing is lost, or the relay restarts before it has kept the list
REL -> EX: lot.closing, seq n [[t=H + 0.65 s]]
timer: a | REL | 1,500 ms [[dx=9]]
EX -->x REL: 200, with the list of bids in flight
stop: a | runs out
REL -> EX: lot.closing, seq n, again [[t=H + 2.65; id=again]]
EX --> REL: 200 {"ignored": n}. No list: the Exchange already has seq n [[id=ign]]
REL -> PG: write a fresh lot.closing, seq n+1; commit [[id=fresh; w=170]]
REL -> EX: lot.closing, seq n+1 [[t=H + 2.75]]
EX --> REL: 200, with the list of bids in flight
ref: EX..PG | D-P1, messages #D-P1.disp to #D-P1.ls: settle each bid listed, then lot.sold, by about H + 4 s at the latest
else: the line to the Exchange is down when the hammer falls
AUC -> CON: hammer [[t=H]]
CON -> PG: settle and fix the result from the Gallery’s own record; commit [[w=240]]
commit: PG | The lot is sold to its leader
CON ->> BRD: SOLD, within one second as always [[t=H + 0.62; w=170]]
loop: until the Exchange answers 200; the sale goes on meanwhile
REL ->x EX: lot.closing, seq n
end
EX ->> BID: awaiting result (its own timer, 5,000 ms)
note: EX..REL | The line returns. Events go out in order from the first one not answered: D-P1 from lot.closing on.
REL -> EX: lot.closing; bid.disposition for each bid listed; lot.sold [[id=late; w=240]]
end
opt: the auctioneer himself reopens the lot, within 50 s of lot.sold being written
AUC -> CON: REOPEN [[id=reo]]
CON -> PG: lock the lot; open again in the same state; event lot.reopened; commit [[w=240]]
commit: PG | Lot open again; same leader, same amount
CON ->> BRD: OPEN
REL -> EX: lot.reopened: amount, next figure, leader, leader_ref
EX --> REL: 200 received
EX ->> BID: bidding has resumed
end
--- side
# The lost list
The Exchange gives the list of bids in flight only once for each seq. Sending the same event again brings back “ignored” and no list. The relay reads that answer and asks again under the next number. It does the same for a bid.disposition that comes back “ignored” (E-P2).
# The line down
The room sells on, as paragraph 7 of the procedures requires. The result is final in the Gallery. It reaches the Exchange when the line does, so CR-4 and CR-10 cannot be met in time for as long as the line is down. Nothing is lost and nothing is sent out of order.
Bids that the Exchange sent and we never received are refused, lot_closed, when the line returns. Those that we did receive keep the answer in the register.
# Reopening
Only the auctioneer may do it (procedures, paragraph 2), with a REOPEN key on the console. The Exchange accepts lot.reopened for 60 s after lot.sold. The key works for 50 s, then the sale stands. Release 4.6.1 has no such key and no such event.
# Guaranteed
- Every bid listed in flight gets a final answer before lot.sold, however often the closing is interrupted. (change 6)
- The board is never held up by the line.
# Only happens to be so
That the answer to lot.closing arrives first time. Nothing depends on it.
# How long each party waits
Relay 1,500 ms for each answer, then 500 ms, 1,000 ms, and 2,000 ms from then on, without end (E-P1).
# Changes on this sheet
4 ledger. 6 closing. 7 reopening.
--- foot
List lost, then asked for again | Sold to the leader at H. Every bid_ref in the register has its disposition. | The same, about 2 s later than usual and within 5,000 ms. | As on D-P1. Nothing changes but the wait.
Line down | Sold to the leader at H, at the amount then bid. | “Awaiting result” until the line returns; then the same as the Gallery’s record. | A bid already accepted stands and may buy. A bid that never arrived was never made, and is refused when the line returns.
Reopened | Open, at the same amount and leader. The earlier dispositions stand. | Open, the same amount, leader and leader_ref. | The leading bid still leads and may be displaced. A bid refused as too late stays refused; the bidder may bid again under a new reference.
```

## diagram-source/sheets/E-D1.txt

[Open the file](output/diagram-source/sheets/E-D1.txt) · text, 4 KB

```
sheet: E-D1
status: DEPLOYED
release: Rostrum 4.6.1
title: The event feed is interrupted: the Exchange does not answer
brief: Worked out from the code; the Exchange answered every event on June 11. The example takes lot 208: at $600 NX-7E42A9 leads, then a website bid of $650 displaces it, and the Exchange does not answer for some seconds. Times are from the first attempt.
sidew: 240
life: BID | Exchange bidder | | person | .9
life: EX | Northway Exchange | | ext | 1.1
life: GW | gateway-1 | through the edge | proc | 1.0
life: PG | postgres | the permanent record | db | 1.1
life: ENG | engine | decides internet bids | proc | 1
life: CON | console | on the podium computer | proc | .9
life: RED | redis | passes messages on, keeps none | proc | 1.2
life: REL | relay | list of waiting events and last seq: in memory | proc | 1.2
--- body
ENG -> PG: website bid leads at $650; commit
commit: PG | $650, website bidder W-2031 [[side=l]]
ENG ->> RED: lot.price $650, displaces NX-7E42A9
RED ->> REL: lot.price $650
REL ->x EX: seq 10: $650, outbid_ref NX-7E42A9 [[t=0.0 s; id=a1]]
timer: t1 | REL | 1,500 ms [[dx=9]]
stop: t1 | runs out
note: REL | waits 500 ms [[w=70]]
REL ->x EX: seq 10, second attempt [[t=2.0]]
timer: t2 | REL | 1,500 ms [[dx=9]]
stop: t2 | runs out
note: REL | waits 1,000 ms [[w=70]]
REL ->x EX: seq 10, third attempt [[t=4.5]]
timer: t3 | REL | 1,500 ms [[dx=9]]
stop: t3 | runs out
note: REL | Gives up. Seq 10 is never sent again [[t=6.0; cr=CR-7,CR-4; w=110; id=give]]
par: while the relay was trying
CON ->> RED: room bid: lot.price $700
RED ->> REL: lot.price $700. It waits behind seq 10, up to 6 s [[w=190; cr=CR-10]]
end
REL -> EX: seq 11: $700, saleroom [[t=after 6.0; cr=CR-6; id=s11]]
EX --> REL: 200 received. Held: seq 10 is missing
EX -> GW: GET snapshot of the sale [[id=snap]]
GW -> PG: read all lots
PG --> GW: lots
GW --> EX: every lot as it now stands, but no as_of_seq. A lot with no bid is shown with leader “saleroom” [[cr=CR-8; id=ans; w=270]]
note: EX | The snapshot cannot be placed in the feed. The sale is marked “unsynchronized” [[w=170]]
EX ->> BID: bidding on this sale is suspended until an operator steps in
--- side
# What happens
The relay tries three times over 6 seconds and then drops the event. The next event leaves a gap. The Exchange asks for the whole position, as it should, but our answer does not say which event it is up to date with. The Exchange cannot use it and suspends the sale.
# Guaranteed
- Room bidding and the hammer go on. They do not depend on the line.
- If an attempt did reach the Exchange and only its answer was lost, the repeat is ignored and answered 200. No harm is done.
# Only happens to be so
That June 11 went without this. An interruption of more than 6 s during a lot loses at least one event; a longer one loses an event every 6 s.
# How long each party waits
Relay: 1,500 ms for each answer; 500 ms, then 1,000 ms between attempts; 6,000 ms in all. The Exchange sets no limit for the snapshot in the Guide or the reference.
# Departures from the rules
- CR-7 The event is abandoned after three attempts (relay.js 15, 62–78).
- CR-4 The Exchange is not told that NX-7E42A9 was displaced.
- CR-6 Its number is used up and never delivered, which the Exchange sees as a number skipped.
- CR-8 The snapshot has no as_of_seq (gateway.js 159–178).
- CR-10 A lot.sold waiting behind a failing event is late, or is itself abandoned.
--- foot
From 6.0 s until the snapshot | $700. Leader the room. NX-7E42A9 accepted, displaced. | $600. Leader NX-7E42A9. NX-7E42A9 accepted. Seq 11 held. | It no longer leads, and the bidder is shown that it does.
After the snapshot | $700. Leader the room. NX-7E42A9 accepted, displaced. | Lot as last applied, $600, NX-7E42A9; sale “unsynchronized”. NX-7E42A9 accepted. | The bidder can neither bid nor learn the true position until an operator intervenes. The lot may be sold meanwhile.
Exchange had in fact received it; only its answer was lost | $650, then $700. NX-7E42A9 displaced. | The same. NX-7E42A9 displaced. | Displaced, and the bidder was told.
```

## diagram-source/sheets/E-D2.txt

[Open the file](output/diagram-source/sheets/E-D2.txt) · text, 4 KB

```
sheet: E-D2
status: DEPLOYED
release: Rostrum 4.6.1
title: The event feed is interrupted: the relay restarts (lots 216 and 217)
brief: As it happened on June 11. The relay stopped some time after 14:07:28.65 and was running again at 14:07:37.93; the log does not show why it stopped. Times are on the office server’s clock, with the console’s own figures in parentheses.
sidew: 240
life: BID | Exchange bidder | 71-0093 | person | .9
life: EX | Northway Exchange | | ext | 1.1
life: GW | gateway-1 | through the edge | proc | 1
life: PG | postgres | the permanent record | db | 1.1
life: ENG | engine | decides internet bids | proc | 1
life: CON | console | on the podium computer | proc | .9
life: RED | redis | passes messages on, keeps none | proc | 1.1
life: REL | relay | last seq: in memory | proc | 1.1
--- body
REL -> EX: seq 57: lot 216, $325, saleroom [[t=14:07:28.600; id=s57]]
EX --> REL: 200, applied
state: EX | lot 216: $325; $350 is asked [[w=130]]
down: REL | 
ENG -> PG: website bid leads at $350; commit [[t=33.426]]
commit: PG | $350 [[side=l]]
ENG ->> RED: lot.price $350
RED ->x REL: no one is listening; redis keeps nothing [[t=33.429; cr=CR-7; w=190; id=l1]]
CON -> PG: paddle 119 leads at $375; commit [[t=36.097 (37.499)]]
commit: PG | $375 [[side=l]]
CON ->> RED: lot.price $375
RED ->x REL: lost in the same way [[cr=CR-7; id=l2]]
up: REL
note: REL | starts with seq = 0 [[t=37.930; cr=CR-6; w=90]]
BID ->> EX: bids $350, as asked
EX -> GW: NX-7E570C, $350 [[t=43.215]]
GW --> EX: 200 rejected, below_minimum: $400 is asked in the room [[t=43.31; w=170; id=rej]]
EX ->> BID: refused; invited to bid $350 again
ENG ->> RED: website bid leads at $400: lot.price [[t=49.524]]
RED ->> REL: lot.price $400
REL -> EX: seq 1: lot 216, $400. The Exchange had a different seq 1 at 14:01:02 [[t=49.566; cr=CR-6; w=340; id=s1]]
EX --> REL: 200 {"ignored": 1}. The relay does not read it, and logs “sent” [[cr=CR-7; id=ign]]
loop: every later event: lot 216 sold (seq 2); lot 217 opened, $90, $100, sold (seq 3 to 6)
REL -> EX: seq 2 to 6 [[t=to 14:08:33.4; cr=CR-7,CR-10]]
EX --> REL: 200, ignored
end
state: EX | lot 216: $325, still open. Lot 217: never opened [[w=200]]
--- side
# What happens
Events published while the relay was down are gone. When it came back it began to count again from 1. The Exchange had already reached 57, so it ignored everything that followed, and said so each time. The relay took “200” for success. Nobody at the Gallery could see that the feed was dead.
# Why it does not heal
A gap would make the Exchange ask for a snapshot. Here there is no gap, only old numbers. Had the sale gone on, seq 58 would have been taken as the event after 57, though 59 other changes lay between the two.
# Guaranteed
Nothing in the feed survives a restart. The sale itself goes on, correctly, in the permanent record.
# Only happens to be so
That the relay restarted between bids and not at a hammer.
# How long each party waits
The Exchange waits for no event: it has no timer on silence, except “awaiting result”, 5,000 ms from a hammer of which it has heard.
# Departures from the rules
- CR-6 Seq starts again at 1 after a restart (relay.js 33, 39). Numbers 1 to 6 were each used for two events.
- CR-7 Two events lost; six more sent but not taken in. No one was warned (relay.js 58–59, 94–98).
- CR-10 The results of lots 216 and 217 were sent in time, but under numbers the Exchange ignores.
# Evidence
Log 14:07:28.648 (seq 57 sent), 37.930 (start seq=0), 49.614 (seq 1). Trace: the last six lines, “ignored: seq at or below held”.
--- foot
Lot 216 | Sold, $400. Leader website bidder W-2017. NX-7E570C refused (in the log only). | $325. Leader saleroom. Still open. NX-7E570C rejected: below_minimum. | It is refused, rightly, since $375 was already bid. But the bidder was asked for $350 by an Exchange that did not know, and would be asked for it again.
Lot 217 | Sold, $100. Leader website bidder W-2044. No Exchange bids. | Not opened. | No Exchange bidder could bid on it.
```

## diagram-source/sheets/E-P1.txt

[Open the file](output/diagram-source/sheets/E-P1.txt) · text, 4 KB

```
sheet: E-P1
status: PROPOSED
release: Rostrum 4.7.0 (planned)
title: The event feed is interrupted: the Exchange does not answer
brief: The case of E-D1 again. Each event is kept in the ledger, in the permanent record, until the Exchange has answered 200 for it. Times are from the first attempt.
sidew: 240
life: BID | Exchange bidder | | person | .9
life: EX | Northway Exchange | | ext | 1.1
life: REL | relay | keeps nothing in memory that matters | proc | 1.2
life: PG | postgres | the permanent record, with the ledger of events | db | 1.2
life: ENG | engine | decides internet bids | proc | 1
life: CON | console | on the podium computer | proc | .9
life: DSK | Internet desk | Mr. Wood | person | .8
life: AUC | Auctioneer | | person | .8
--- body
ENG -> PG: website bid leads at $650; event seq 10 names NX-7E42A9 as displaced; one commit [[w=230]]
commit: PG | $650, and event 10 [[side=l]]
REL -> PG: read the first event not yet delivered
PG --> REL: seq 10
REL ->x EX: seq 10: $650, outbid_ref NX-7E42A9 [[t=0.0 s]]
timer: t1 | REL | 1,500 ms [[dx=9]]
stop: t1 | runs out
note: REL | waits 500 ms [[w=70]]
REL ->x EX: seq 10, second attempt [[t=2.0]]
note: REL | 1,500 ms run out; waits 1,000 ms [[w=130]]
REL ->x EX: seq 10, third attempt [[t=4.5]]
REL ->> DSK: alert: the Exchange has not answered for 6 s [[t=6.0; id=alert; w=230]]
DSK ->> AUC: the line is down
note: AUC | Announces that internet bidding is suspended, and sells on (procedures, 7) [[w=120]]
par: the room goes on
CON -> PG: room bid leads at $700; event seq 11; commit
commit: PG | $700, and event 11, waiting its turn [[side=l]]
and:
loop: every 2,000 ms, without end, until the answer is 200
REL ->x EX: seq 10
end
end
alt: the line returns and the Exchange had not had seq 10
REL -> EX: seq 10: $650, outbid_ref NX-7E42A9 [[id=ok]]
EX --> REL: 200 {"received": 10}: applied
else: the Exchange had taken it in, and only its answer was lost
REL -> EX: seq 10 again
EX --> REL: 200 {"ignored": 10}: it has it already [[id=ign]]
end
EX ->> BID: outbid at $650
REL -> PG: seq 10 delivered
REL -> EX: seq 11: $700, saleroom, and so on, in order, about 0.1 s each [[id=rest]]
EX --> REL: 200 {"received": 11}: applied
--- side
# What happens
An event cannot be lost, because it is written in the same commit as the change it reports. The relay sends the oldest undelivered event and goes to the next only when that one is answered 200. It never gives up.
# Guaranteed
- No event is abandoned, and none is sent out of order. (change 4)
- Seq has no gap: the number is taken in the commit itself, so a change that fails uses up no number.
- The Exchange’s position is a true earlier position of the sale, never a wrong one.
- The room does not wait for the line.
# Only happens to be so
How soon the Exchange hears. While the line is up it is about 0.1 s.
# How long each party waits
Relay 1,500 ms for each answer. Between attempts 500 ms, 1,000 ms, then 2,000 ms each time.
# Not in the Gallery’s hands
While the line is down, CR-4’s 1,000 ms and CR-10’s 5,000 ms cannot be met. After it returns, each minute of outage takes about a second to clear: a lot is some eight events, at 0.1 s each.
# Changes on this sheet
4 ledger. The alert to the internet desk is part of it.
--- foot
While the line is down | $700. Leader the room. NX-7E42A9 accepted, displaced. Events 10 and 11 waiting. | $600. Leader NX-7E42A9. NX-7E42A9 accepted. | It no longer leads, and the bidder cannot yet be told. Mr. Hunt asks the Exchange to tell its bidders that bidding is suspended.
Line restored | $700. Leader the room. NX-7E42A9 accepted, displaced. | $700. Leader saleroom. NX-7E42A9 accepted, displaced. | The bidder learns in order: outbid at $650, then $700 bid. If the lot is still open, the bidder may bid again.
```

## diagram-source/sheets/E-P2.txt

[Open the file](output/diagram-source/sheets/E-P2.txt) · text, 4 KB

```
sheet: E-P2
status: PROPOSED
release: Rostrum 4.7.0 (planned)
title: The event feed is interrupted: the relay restarts; the Exchange asks for a snapshot
brief: The events of lot 216 again (E-D2), with the relay stopping after seq 57, followed by a request for a snapshot, which the Exchange may make at any time.
sidew: 240
life: BID | Exchange bidder | 71-0093 | person | .9
life: EX | Northway Exchange | | ext | 1.1
life: GW | gateway-1 | through the edge | proc | 1.0
life: CON | console | on the podium computer | proc | .9
life: ENG | engine | decides internet bids | proc | .9
life: PG | postgres | the permanent record, with the ledger of events | db | 1.3
life: REL | relay | keeps nothing in memory that matters | proc | 1.2
--- body
REL -> EX: seq 57: lot 216, $325, saleroom
EX --> REL: 200 received
REL -> PG: seq 57 delivered
down: REL | 
ENG -> PG: website bid leads at $350; event 58; commit
commit: PG | $350, and event 58 [[side=l]]
CON -> PG: paddle 119 leads at $375; event 59; commit
commit: PG | $375, and event 59 [[side=l]]
up: REL
REL -> PG: on starting: which is the first event not yet delivered? [[id=ask]]
PG --> REL: seq 58
loop: 58, then 59
REL -> EX: lot 216: $350; then $375 [[id=catch]]
EX --> REL: 200 received
REL -> PG: delivered
end
EX ->> BID: $375 is bid; $400 is asked
opt: the Exchange, or its operator, asks for the whole position
EX -> GW: GET snapshot
GW -> PG: in a single reading: the last seq, and every lot [[id=one; w=200]]
PG --> GW: last seq 63, and the lots as event 63 left them
GW --> EX: snapshot, as_of_seq 63; leader “none” where no bid stands [[id=snap; w=300]]
note: EX | Sets every lot, and counts 63 as its highest seq [[w=170]]
REL -> EX: seq 62, which was on its way when the snapshot was read
EX --> REL: 200 {"ignored": 62}: its effect is in the snapshot already [[id=ign]]
opt: the event ignored was a lot.closing or a bid.disposition, which a snapshot does not carry
REL -> PG: write it again under the next number; commit [[id=again]]
REL -> EX: the same content, as a new event
EX --> REL: 200 received
end
end
--- side
# What happens
The relay can stop and start at any moment. Its place in the feed is in the permanent record, so it goes on from the first event that has not been answered. An event answered just before the stop, but not yet ticked off, is sent once more and ignored.
# Guaranteed
- Seq runs from 1 to the last event of the sale, whatever is restarted. (change 4)
- Order of seq is the order of the commits: each commit takes its number while it holds the counter.
- The snapshot and its as_of_seq are one reading of the record, so it holds every event up to that number and none after. (9)
# The small print of a snapshot
A snapshot carries lots, not answers to bids. If the Exchange passes over a bid.disposition or a lot.closing because it is below as_of_seq, the answer or the list of bids in flight would be lost. The relay reads “ignored” and sends the content again under a new number. Repeating a disposition does no harm: it is the same one.
# Other restarts
**Engine:** undecided bids are in the register; it takes them up again, and after 1,800 ms the gateway does so (B-P2). **Redis:** only wake-up calls are lost; relay and gateways look for themselves every 250 ms. **Gateway:** the edge goes to the other one.
# Only happens to be so
How long a restart takes: 4.5 s or more on June 11. CR-4’s 1,000 ms is missed for an event that falls in it.
# How long each party waits
As on E-P1. The snapshot is one short reading.
# Changes on this sheet
4 ledger. 9 snapshot.
--- foot
After the restart | $375. Leader paddle 119. Events 58 and 59 delivered. | $375. Leader saleroom. Next figure $400. | An Exchange bidder is asked for $400, the true figure. NX-7E570C would not have been invited at $350.
After the snapshot | The lots as at seq 63. | The same, as at seq 63; later events then apply one by one. | No offer changes. Each bid_ref keeps the disposition it had.
```

## diagram-source/sheets/F-D1.txt

[Open the file](output/diagram-source/sheets/F-D1.txt) · text, 4 KB

```
sheet: F-D1
status: DEPLOYED
release: Rostrum 4.6.1
title: (i) A bidder withdraws the leading bid before the hammer
brief: Worked out from the code; there was no withdrawal on June 11. The system has one UNDO key for a withdrawal and for a mistake, and it acts on the last bid entered, whichever that is. The three cases below differ only in what else has been bid. Example: opened at $600; NX-a bids $700; paddle 125 bids $750 and then calls out that he withdraws.
sidew: 240
life: BID | Exchange bidders | | person | .9
life: EX | Northway Exchange | | ext | 1.1
life: REL | relay | sends events to the Exchange | proc | 1.3
life: ENG | engine | | proc | .9
life: PG | postgres | the permanent record | db | 1.2
life: CON | console | on the podium computer | proc | 1.2
life: CLK | Clerk | | person | .8
life: AUC | Auctioneer | | person | .8
life: RM | Paddle 125 | in the room | person | .85
--- body
RM ->> AUC: “I withdraw”
AUC ->> CLK: allows it
alt: 1. nothing has been bid since, and there is an earlier bid
CLK -> CON: UNDO
CON -> PG: strike out the last bid, $750; put back the one before: NX-a leads at $700 [[w=230; cr=CR-5; id=back1]]
commit: PG | $700, NX-a leads again, though outbid [[side=l]]
REL -> EX: lot.price $700, NX-a leads [[cr=CR-11; id=c1]]
EX --> REL: 200. Not applied: the amount is not higher
state: EX | still $750, saleroom leads [[w=130]]
else: 2. an internet bid has come in over it before the clerk presses UNDO
BID ->> EX: bids $800
ENG -> PG: NX-b leads at $800; commit [[w=150]]
commit: PG | NX-b accepted, $800 [[side=l]]
REL -> EX: lot.price $800, NX-b leads: applied
CLK -> CON: UNDO, meaning the $750
CON -> PG: strike out the last bid: that is NX-b. Put back $750, the withdrawn bid [[w=250; cr=CR-4; id=wrong]]
commit: PG | NX-b struck out; paddle 125 leads at $750 [[side=l]]
REL -> EX: lot.price $750, saleroom: not applied. NX-b is still shown as leading [[cr=CR-11; id=c2; w=340]]
else: 3. it is the only bid on the lot
CLK -> CON: UNDO
CON -> PG: strike out the last bid, $750; commit [[id=lone]]
commit: PG | The bid is struck out, but the lot still names paddle 125 as leader [[side=l]]
CON --> CLK: refused: nothing to undo [[id=no]]
note: PG..CLK | No event is sent. At the hammer the lot is sold to paddle 125 at $750, on a bid that he withdrew. [[cr=CR-11,CR-7]]
end
--- side
# What happens
1. The earlier bid is put back in the lead. The Exchange is not effectively told.
2. The wrong bid is struck out: a good Exchange bid goes, and the withdrawn one leads again.
3. The bid is struck out but the lot is not put back, and the withdrawn bid buys it.
# The earlier bid should not come back
We understand the law of New York to be that a bidder may retract until the hammer, and that a retraction **does not revive any earlier bid** (Uniform Commercial Code, section 2-328(3)). If so, case 1 wrongly binds the bidder behind NX-a. The Gallery’s Terms are silent. We should be glad of Ms. Guzman’s view; F-P1 is drawn on this footing.
# Guaranteed
UNDO is refused once the lot is sold (console.js 111), unless the hammer falls in the instant between that check and the write.
# Only happens to be so
That UNDO removes the bid the clerk means. It is right only if nothing has arrived since.
# How long each party waits
There is no time limit. An Exchange or website bidder has no way of withdrawing through the system.
# Departures from the rules
- CR-11 Never reported by lot.correction (console.js 131–138).
- CR-7 In case 3 nothing is sent at all (console.js 112–123).
- CR-4 In case 2 NX-b was answered “accepted”, is then void in the record, and the Exchange is not told that it no longer leads.
- CR-5 UNDO writes the lot without holding it; a bid arriving in between can be overwritten.
--- foot
1. Earlier bid put back | $700. Leader NX-a. NX-a accepted. | $750. Leader saleroom. NX-a accepted, outbid. | It was outbid and the bidder was free; it is made to lead again, without the bidder knowing.
2. Internet bid struck out | $750. Leader paddle 125. NX-b accepted, then void. NX-a accepted. | $800. Leader NX-b. NX-b accepted. | NX-b’s bidder is shown as leading and is out. If the lot is sold to paddle 125, the Exchange marks it “disputed”.
3. The only bid | $750. Leader paddle 125, though the bid is struck out. | $750. Leader saleroom. | No Exchange offer is involved. The withdrawn bid buys the lot.
```

## diagram-source/sheets/F-D2.txt

[Open the file](output/diagram-source/sheets/F-D2.txt) · text, 4 KB

```
sheet: F-D2
status: DEPLOYED
release: Rostrum 4.6.1
title: (ii) The clerk has entered a bid that was never made (lot 212)
brief: As it happened on June 11: $850 was entered for paddle 125 when $750 was asked, and was undone 3.4 s later. Times are on the office server’s clock, with the console’s own figures in parentheses. Withdrawal, case (i), is on F-D1.
sidew: 240
life: BID | Exchange bidders | | person | .9
life: EX | Northway Exchange | | ext | 1.2
life: REL | relay | sends events to the Exchange | proc | 1.3
life: PG | postgres | the permanent record | db | 1.3
life: CON | console | on the podium computer | proc | 1.2
life: CLK | Clerk | | person | .9
life: WEB | Website bidder | W-2044 | person | .9
--- body
note: PG | $700 is bid. Leader: NX-7E4D06. Next figure $750 [[w=190]]
CLK -> CON: ENTER, paddle 125, $850 (asked: $750) [[t=14:04:34.740 (36.142); w=150]]
CON -> PG: write the bid; paddle 125 leads at $850 [[w=180]]
commit: PG | $850, a bid that was never made [[side=l]]
CON ->> REL: lot.price $850, floor [[w=170]]
REL -> EX: seq 31: $850, saleroom; no outbid_ref [[t=34.797; cr=CR-4; id=s31]]
EX --> REL: 200, applied
EX ->> BID: $850 bid; $900 asked
CLK -> CON: UNDO [[t=38.118 (39.520); id=undo]]
CON -> PG: strike out the last bid; put back the one before it: $700, NX-7E4D06 leads again [[w=230; id=back]]
commit: PG | $700, NX-7E4D06 leads again [[side=l]]
CON ->> REL: lot.price $700, NX-7E4D06. Not a correction [[cr=CR-11; id=corr; w=190]]
REL -> EX: seq 32: lot.price $700, NX-7E4D06 leads [[t=38.167; cr=CR-11; id=s32]]
EX --> REL: 200. Not applied: the amount is not higher
state: EX | still $850, saleroom leads [[w=130]]
CLK -> CON: ENTER, paddle 125, $750 [[t=41.653 (43.055)]]
CON -> PG: paddle 125 leads at $750
commit: PG | $750, paddle 125 [[side=l]]
REL -> EX: seq 33: $750. Not applied [[t=41.708; cr=CR-7]]
WEB ->> PG: $800, through gateway and engine (A-D1) [[t=46.224]]
REL -> EX: seq 34: $800. Not applied [[t=46.271; cr=CR-7]]
CLK -> CON: ENTER, paddle 125, $850, a true bid [[t=50.315 (51.717)]]
REL -> EX: seq 35: $850. Not applied, but now the figures agree [[t=50.371]]
REL -> EX: seq 36: lot.sold $850, saleroom: applied [[t=14:05:01.170]]
--- side
# What happens
UNDO puts the lot back correctly in the Gallery’s record. The Exchange is told with an ordinary lot.price at a lower figure, and by its own rules an ordinary price may only rise. So it keeps the false $850.
# What it did to Exchange bidders
! From 14:04:34.8 to 14:04:50.4, 15.6 s, they were shown $850 and asked for $900. For the last 12 s of that the room was really at $700 to $800. No Exchange bidder could have made a good bid at the true figure.
NX-7E4D06 was leading again for 3.5 s from 14:04:38.1, and its bidder was not told.
# Guaranteed
UNDO works only while the lot is open. After the hammer the record stands.
# Only happens to be so
That the lot ended at $850, the same figure as the mistake. Had it sold at $800, the Exchange bidders would have been kept out to the end.
# How long each party waits
No time limit on UNDO. Three to four seconds here.
# Departures from the rules
- CR-11 The change is reported as lot.price, not lot.correction, and with no reason (console.js 131–138; relay.js 26–31).
- CR-7 Changes in the lot that the Exchange never came to hold.
- CR-4 NX-7E4D06’s displacement was never named.
# Evidence
Log: “undo lot=212 off=850.00 back_to=700.00” at 14:04:39.520 on the console’s clock. Trace: seq 31 to 36; 32 to 35 “not applied: amount not higher”.
--- foot
After the false bid | $850. Leader paddle 125. NX-7E4D06 accepted. | $850. Leader saleroom. NX-7E4D06 accepted. | It is displaced by a bid that nobody made.
After UNDO | $700. Leader NX-7E4D06. NX-7E4D06 accepted. | $850. Leader saleroom. NX-7E4D06 accepted. | It leads again and could buy the lot, and its bidder does not know.
At the hammer | Sold, $850. Leader paddle 125. NX-7E4D06 accepted, displaced. | Sold, $850. Leader saleroom. NX-7E4D06 accepted. | It was outbid in the end by true bids of $750, $800 and $850, of which its bidder saw none as it was made.
```

## diagram-source/sheets/F-P1.txt

[Open the file](output/diagram-source/sheets/F-P1.txt) · text, 4 KB

```
sheet: F-P1
status: PROPOSED
release: Rostrum 4.7.0 (planned)
title: (i) A bidder withdraws the leading bid before the hammer
brief: The case of F-D1. Opened at $600; NX-a bids $700; paddle 125 bids $750 and then withdraws. The clerk picks the bid itself and presses WITHDRAWN. The earlier bid is not brought back to life.
sidew: 240
life: BID | Exchange bidders | | person | .9
life: EX | Northway Exchange | | ext | 1.1
life: REL | relay | sends events to the Exchange | proc | 1.3
life: ENG | engine | | proc | .9
life: PG | postgres | the permanent record | db | 1.2
life: CON | console | on the podium computer | proc | 1.2
life: CLK | Clerk | | person | .8
life: AUC | Auctioneer | | person | .8
life: RM | Paddle 125 | in the room | person | .85
--- body
RM ->> AUC: “I withdraw”
AUC ->> CLK: allows it
CLK -> CON: WITHDRAWN, on the line “paddle 125, $750” [[id=key; w=160]]
CON -> PG: lock the lot; is that bid still leading? [[w=180]]
alt: it leads
CON -> PG: mark it withdrawn. No one leads; $700 is asked; event lot.correction; commit [[w=250; id=wd]]
commit: PG | $750 withdrawn. Lot open with no leader [[side=l]]
REL -> EX: lot.correction, reason retracted: amount $600, asking $700, leader none [[id=corr; w=330]]
EX --> REL: 200, applied
EX ->> BID: no bid stands; $700 is asked
AUC ->> CLK: asks $700 again
alt: someone bids $700 or more
ref: BID..CON | A-P1 or C-P1. NX-a’s bidder may bid $700 again, under a new reference, like anyone else
else: no one bids
AUC -> CON: hammer
CON -> PG: no leader: lot passed, by the steps of D-P1; commit [[w=200]]
REL -> EX: lot.closing, then lot.passed [[id=pass]]
end
else: a higher bid has come in over it meanwhile, for example NX-b at $800
CON -> PG: mark $750 withdrawn; the lot and its leader are untouched; commit [[w=250; id=over]]
commit: PG | $750 withdrawn. NX-b still leads at $800 [[side=l]]
CON --> CLK: done; NX-b leads at $800
note: EX..REL | No event: the leading bid was neither removed nor lowered
else: the hammer has fallen
CON --> CLK: refused: the lot is sold
end
--- side
# What happens
The withdrawn bid is taken out by name. If it was leading, the lot has no leader and bidding resumes at the figure of the last earlier bid. The Exchange is told by lot.correction, which sets the lot outright.
# Why NX-a is not put back
NX-a was displaced at $750 and its bidder was told so. Its offer ended there. As we read section 2-328(3) of the Uniform Commercial Code, a retraction does not revive it. Paragraph 5 of the saleroom procedures now says that UNDO “puts the lot back to the one before”; for a withdrawal, that has to change. This is put to Ms. Guzman in the covering letter.
**If she advises otherwise,** only message #wd changes: the correction would name NX-a as leader at $700, as on F-P2.
# Why the amount is $600
The Exchange applies a new price only if it is higher than the amount it holds. Holding the opening figure, $600, lets a bid of $700 be taken. The next figure is sent separately as asking.
# Guaranteed
- The clerk’s key acts on the bid shown on that line and on no other. (change 7)
- The removal, the new state and the event are one commit. (3, 4)
# Only happens to be so
Whether a higher bid arrives first. Both cases are drawn and both end cleanly.
# If the leading bid is an Exchange bid
Connect has no message by which an Exchange bidder withdraws. If the auctioneer allows it on word from the Exchange, the same key is used on that bid; the correction removes it, and its disposition stays “accepted, then retracted”.
# How long each party waits
No limit but the hammer. The Exchange hears in about 0.1 s.
# Changes on this sheet
3 one locked step. 4 ledger. 7 corrections.
--- foot
Withdrawn while leading | $600, no leader, $700 asked. NX-a accepted, displaced. Paddle 125’s bid withdrawn. | $600, leader none, $700 asked. NX-a accepted, displaced. | NX-a ended when it was outbid and does not revive. Its bidder is shown the new position and is free to bid or not.
Overtaken before the key is pressed | $800. Leader NX-b. NX-b and NX-a accepted. | $800. Leader NX-b. NX-b and NX-a accepted. | NX-b leads, unaffected. NX-a stays outbid.
No further bid | Passed. NX-a accepted, displaced. | Passed. NX-a accepted, displaced. | No offer stands, and the lot is not sold.
```

## diagram-source/sheets/F-P2.txt

[Open the file](output/diagram-source/sheets/F-P2.txt) · text, 4 KB

```
sheet: F-P2
status: PROPOSED
release: Rostrum 4.7.0 (planned)
title: (ii) The clerk has entered a bid that was never made
brief: The case of F-D2, lot 212: $850 entered for paddle 125 when $750 was bid. The clerk picks the false entry and presses ENTRY ERROR. Since no such bid was ever made, the bid before it was never truly displaced, and it leads again.
sidew: 240
life: BID | Exchange bidders | | person | .9
life: EX | Northway Exchange | | ext | 1.2
life: REL | relay | sends events to the Exchange | proc | 1.3
life: PG | postgres | the permanent record | db | 1.3
life: CON | console | on the podium computer | proc | 1.2
life: CLK | Clerk | | person | .85
life: AUC | Auctioneer | | person | .85
--- body
note: PG | $700 is bid. Leader: NX-7E4D06. Next figure $750 [[w=190]]
CLK -> CON: ENTER, paddle 125, $850, by mistake [[w=150]]
CON -> PG: paddle 125 leads at $850; event names NX-7E4D06 as displaced; commit [[w=250]]
commit: PG | $850 (a false entry) [[side=l]]
REL -> EX: lot.price $850, saleroom, outbid_ref NX-7E4D06
EX ->> BID: outbid; $900 is asked
CLK -> CON: ENTRY ERROR, on the line “paddle 125, $850” [[id=key; w=170]]
CON -> PG: lock the lot; is that entry still leading? [[w=180]]
alt: it leads, and there is an earlier bid
CON -> PG: strike it out; NX-7E4D06 leads at $700; event lot.correction; commit [[w=240; id=fix]]
commit: PG | $700, NX-7E4D06 leads, as it always should have [[side=l]]
REL -> EX: lot.correction, reason entry_error: $700, asking $750, leader exchange, NX-7E4D06 [[id=corr; w=370]]
EX --> REL: 200, applied
EX ->> BID: NX-7E4D06 leads; $750 is asked
CLK -> CON: ENTER, paddle 125, $750, the true bid
CON -> PG: paddle 125 leads at $750; event; commit [[w=200]]
commit: PG | $750, paddle 125 [[side=l]]
REL -> EX: lot.price $750, saleroom, outbid_ref NX-7E4D06: applied [[id=true]]
else: it leads, and it is the only bid
CON -> PG: strike it out; no leader, opening figure; event lot.correction; commit [[w=250; id=only]]
commit: PG | Lot open with no leader [[side=l]]
REL -> EX: lot.correction, entry_error: amount $600, asking $650, leader none
else: an internet bid has come in over it, for example NX-b at $900
CON -> PG: strike it out; the leader is untouched; commit [[w=200; id=over]]
CON --> CLK: struck out. NX-b, $900, was made over the false figure [[w=170]]
CLK ->> AUC: tells him
note: CON..AUC | NX-b stands unless Mr. Hunt refuses it (Terms, 5). If he does, the clerk strikes it out in the same way, and the Exchange has a lot.correction. [[pad=40]]
end
--- side
# What happens
The false entry is struck out by name, the true position is restored, and the Exchange is set to it outright by lot.correction. From then on ordinary prices apply again.
# Why the earlier bid leads here but not on F-P1
A withdrawn bid was really made, and while it stood it ended the bid below it. An entry made by mistake was never a bid and displaced nobody. NX-7E4D06 was the highest bid all along.
# Guaranteed
- The key strikes out the entry on that line and no other. UNDO as it was, “the last bid”, is gone. (change 7)
- The correction carries the full state of the lot: amount, next figure, leader, leader_ref.
- A struck-out entry can never be the leader at the hammer.
# Only happens to be so
That the mistake is seen before anyone bids over it. If not, the auctioneer decides, not the system.
# How long each party waits
No limit but the hammer. After the hammer only the auctioneer can act, by reopening (D-P2).
# What this would have meant for lot 212
The Exchange bidders would have been asked for the true $750 at 14:04:38.2, within 0.1 s of the correction.
# Changes on this sheet
3 one locked step. 4 ledger. 7 corrections.
--- foot
Struck out, earlier bid restored | $700. Leader NX-7E4D06. NX-7E4D06 accepted. | $700. Leader NX-7E4D06. NX-7E4D06 accepted. | It leads, as it did before the mistake, and its bidder is told. It may then be outbid by the true $750.
Struck out, no other bid | $600, no leader, $650 asked. | $600, leader none, $650 asked. | No offer stands. Anyone may bid $650.
Overtaken by NX-b | $900. Leader NX-b. NX-b accepted. | $900. Leader NX-b. NX-b accepted. | It stands as made, unless the auctioneer refuses it. If he does, the Exchange is told by lot.correction and the bidder may bid again.
```

## diagram-source/sheets/G-1.txt

[Open the file](output/diagram-source/sheets/G-1.txt) · text, 4 KB

```
sheet: G-1
status: INDEX
release: 4.6.1 and 4.7.0 (planned)
title: Index, and the rehearsal lot by lot
brief: Read first. Deployed sheets (D) show Rostrum 4.6.1 as it stands on the date of submission. Proposed sheets (P) show one design, release 4.7.0, which the Gallery will operate on July 18, 2026. It is not yet built.
size: 11.2
tsize: 10.8
--- page
column: 46
# Sheets
bigtable: 12,62,26
+ Sheet | Shows | Example used
+ G-1, G-2, G-3 | Index; who takes part and how to read the drawings; the proposed design on one page | 
+ A-D1, A-P1 | A. An Exchange bid received, decided and published | Lot 208
+ B-D1 | B. The edge’s timer runs out; one bid decided twice | Lot 209, as it happened
+ B-D2 | B. All other timers; the Exchange sends again; the engine does not answer | Worked from the code
+ B-P1, B-P2 | B. One bid, one decision; a bid that has to wait | Lot 209
+ C-D1, C-P1 | C. A room bid and an Exchange bid for the same amount | Lot 214
+ R214-1, R214-2 | **Lot 214 reconstructed, with the finding on who should have had it** | Lot 214, as it happened
+ D-D1 | D. Fair warning, hammer, result, with a bid in hand | Lot 211, as it happened
+ D-P1, D-P2 | D. The same; and the closing interrupted, or the lot reopened | Lot 211
+ E-D1, E-P1 | E. The Exchange does not answer | Lot 208
+ E-D2, E-P2 | E. The relay restarts; the snapshot | Lots 216 and 217, as they happened
+ F-D1, F-P1 | F (i). A bidder withdraws the leading bid | Worked from the code
+ F-D2, F-P2 | F (ii). The clerk has entered a bid that was never made | Lot 212, as it happened
+ S-1, S-2 | Conformance schedule, CR-1 to CR-12 | 
endtable
# For a reader who does not read code
Each sheet can be read from its right-hand panel and from the table at its foot. The last column of that table says, for each outcome, what becomes of the bidder’s offer.
# Evidence
“Log” is the Gallery’s rehearsal log of June 11; “trace” is the Exchange’s. File names with line numbers refer to the Rostrum 4.6.1 source. **In the log the console’s lines carry a clock that was 1.402 s fast.** On these sheets they are corrected, with the original in parentheses. The proof is on R214-2.
column: 54
# June 11, lot by lot
On the bids made, two lots went wrong: 211 went to the wrong bidder, and 209 at one step too much. In seven others the Exchange held something untrue or was not told of a displacement. Only lots 208 and 210 show no fault.
bigtable: 6,23,23,35,13
+ Lot | Gallery’s record | Exchange’s record | Finding | Sheet
+ 207 | Sold, $300, paddle 131 | The same | Right buyer. NX-7E41C2 was displaced and not named | C-D1
+ 208 | Sold, $750, website W-2031 | The same | Right. NX-7E42A9 was named when a website bid displaced it | A-D1
+ 209 | Sold, $1,300, NX-7E474A | The same, but NX-7E4713 “rejected” | **Right bidder, wrong price.** NX-7E4713 led at $1,200, was reported refused, and the bidder bid again against it | B-D1
+ 210 | Passed | The same | Right | 
+ 211 | Sold, $2,250, paddle 142 | The same | **Wrong buyer.** NX-7E4B90, $2,500, arrived 0.70 s before the hammer and was refused. It should have had the lot | D-D1
+ 212 | Sold, $850, paddle 125 | The same | Right buyer. For 15.6 s the Exchange held a bid of $850 that was never made, or no longer stood | F-D2
+ 213 | Sold, $475, NX-7E5038 | The same | Right. NX-7E5011 was displaced earlier and not named | C-D1
+ 214 | Sold, $1,400, paddle 117 | $1,400, saleroom, “disputed” | **Right buyer.** NX-7E52F8 was displaced and not named. NX-7E5331 arrived 58 ms after the hammer | R214-1, R214-2
+ 215 | Sold, $325, paddle 133 | The same | Right buyer. NX-7E5540 was displaced and not named | C-D1
+ 216 | Sold, $400, website W-2017 | Open at $325 | Right buyer. The feed had died; NX-7E570C was invited to bid a figure already passed | E-D2
+ 217 | Sold, $100, website W-2044 | Never opened | Exchange bidders could not bid | E-D2
endtable
# Names used in the examples
Bid references such as NX-7E52F8 are real, from June 11. **NX-a, NX-b, NX-1, NX-2 and NX-3 are invented** for cases that did not arise.
# Abbreviations
H: the moment of the hammer. ms: thousandths of a second. Accepted, rejected, pending: the dispositions of the Connect reference. Displaced: accepted, and then outbid, or overtaken by a bid that the Terms prefer.
```

## diagram-source/sheets/G-2.txt

[Open the file](output/diagram-source/sheets/G-2.txt) · text, 3 KB

```
sheet: G-2
status: KEY
release: 4.6.1 and 4.7.0 (planned)
title: Who takes part, and how to read the drawings
brief: The notation is UML 2.5 sequence notation. Time runs down the page. Each vertical line is one process or one person.
size: 10.8
tsize: 10.4
--- page
column: 37
# Notation
legend:
column: 63
# Processes and people
bigtable: 15,17,38,30
+ Lifeline | Runs on | What it does now (4.6.1) | What changes (4.7.0)
+ Northway Exchange | The Exchange | Sends bids; takes events; holds its bidders’ limits | Nothing
+ edge | Office server | The Gallery’s public address (nginx). Passes each request to a gateway. “Received” means received here | Stamps the time of receipt; shorter waits
+ gateway-1, gateway-2 | Office server | Two copies of one program, used in turn. Take in bids and give the answers; answer the snapshot; feed the website | Enter each bid in the register; answer from it
+ redis | Office server | The queue of internet bids, and the announcements from process to process. An announcement is heard only by those listening at that instant | Wake-up calls only. Nothing depends on it
+ engine | Office server | Decides internet bids, one at a time. Asks the Exchange for limits | Decides by the shared procedure; never holds up other bids
+ postgres | Office server | The permanent record: lots, bids, approved bidders | Also the register of bids, the ledger of events, the limits, and the shared procedure
+ relay | Office server | Sends events to the Exchange | Sends from the ledger; fetches limits ahead; carries out the closing
+ console | Podium computer | The clerk’s screen and the auctioneer’s hammer button. Writes to postgres directly, so that the room never waits for the internet | The same, by the shared procedure; keys NEXT, WITHDRAWN, ENTRY ERROR, REOPEN
+ SOLD board | Saleroom | Shows the result | Nothing
+ Clerk | Podium | Enters room bids, fair warning, corrections | Presses NEXT; picks the bid to be taken out
+ Auctioneer | Podium | Takes bids, presses the hammer button | May reopen a lot
+ Internet desk | Back office | Watches the system | Is alerted if the Exchange does not answer
endtable
# What is left out of some drawings
A-D1, A-P1 and B-D1 show the whole path: edge, gateway, redis, engine, postgres. Elsewhere, where a process only hands a message on and nothing turns on it, its line is left out and the next lifeline says so: “through the edge”, “queue in redis not drawn”. Nothing is left out where its failure or delay would change the outcome. The second gateway is drawn where it matters which one acts.
# What “permanent” means
PERMANENT marks the commit in postgres. Before it, a bid can vanish in a restart and no one has been told that it was accepted. After it, the bid is in the Gallery’s record of the sale, which by paragraph 11 of the Terms is prima facie evidence of the bids made.
# Guaranteed, and only happens to be so
Each sheet separates the two. “Guaranteed” means that the design allows nothing else. “Only happens to be so” means that it was seen, or is usual, but a delay of a few thousandths of a second could make it otherwise.
```

## diagram-source/sheets/G-3.txt

[Open the file](output/diagram-source/sheets/G-3.txt) · text, 5 KB

```
sheet: G-3
status: PROPOSED
release: Rostrum 4.7.0 (planned)
title: The proposed design on one page
brief: Nine changes, read together. Each is carried through every proposed sheet. Release 4.7.0 is a working number: at the date of submission the changes are designed, not built. The Gallery will not connect for Sale 2607 until they have been shown to work in a second rehearsal.
size: 11.2
tsize: 10.8
--- page
column: 62
# The nine changes
bigtable: 4,17,52,14,13
+ No. | Change | In plain words | Answers | Shown on
+ 1 | Register of bids | Every internet bid is entered in postgres under its bid_ref, once, with the time the edge received it, before anything else is done. Its decision, accepted or rejected, is written there in the same commit as the bid. Every answer is read from there. | CR-1, CR-2 | A-P1, B-P1
+ 2 | Limits fetched ahead | The relay asks for each approved bidder’s limit on approval and every 8 minutes, at most 5 enquiries a second. A limit is relied on for 15 minutes from as_of, as the reference allows. No bid waits in line behind an enquiry. | CR-1, CR-9 | A-P1, B-P2
+ 3 | One locked step | Every change to a lot, from room or internet, goes through one procedure in postgres: lock the lot, read it, apply paragraph 8 of the Terms, write everything, commit. | CR-2, CR-3, CR-5 | C-P1, F-P1
+ 4 | Ledger of events | Each event is written in the same commit as the change it reports, with the next seq and the bid it displaces. The relay sends them in order until each is answered 200, for ever if need be, and reads what the answer says. | CR-4, CR-6, CR-7 | E-P1, E-P2
+ 5 | Nested time limits | Edge 400 ms, twice; gateway 250 ms, then “pending”; final decision within 2,200 ms of receipt. Each inner limit ends before the one outside it. | CR-1, CR-2 | B-P1, B-P2
+ 6 | The closing | The hammer is timed by the office server. 600 ms later every bid received before it has been decided and the board lights. Then lot.closing, the bids in flight, and lot.sold. | CR-9, CR-10 | D-P1, D-P2
+ 7 | Corrections | UNDO is replaced by WITHDRAWN and ENTRY ERROR, each acting on a bid picked by the clerk and reported by lot.correction. REOPEN, for the auctioneer only. | CR-11, CR-7 | F-P1, F-P2, D-P2
+ 8 | One clock | All times are taken on the office server, kept to UTC by network time, with an alarm at 100 ms. The podium computer’s clock is no longer used for anything that leaves the room. | CR-12, CR-9 | D-P1
+ 9 | Snapshot | One reading of the record gives every lot and as_of_seq. Leader is “none” where no bid stands. | CR-8 | E-P2
endtable
# What does not change
Bids under $1,000 are not checked against a limit. The room bids and the hammer falls with no internet line at all. The board, once lit, is changed only if the auctioneer reopens the lot.
# Order of the locks
Every procedure locks the lot first and the event counter second, so that no two can block each other.
column: 38
# What the saleroom must do differently
These change Ms. Watson’s saleroom procedures of June 2, 2026, and need her agreement and Mr. Hunt’s.
- **NEXT.** When the auctioneer calls the next figure over a blue bid, the clerk presses NEXT. (Paragraph 3 now says that on a tie the clerk need do nothing.)
- **WITHDRAWN and ENTRY ERROR** in place of UNDO. After a withdrawal the earlier bid does not come back. (Paragraph 5 now says that it does.)
- **The board** lights about 0.6 s after the hammer. It lit at once before; paragraph 2 allows one second.
- **REOPEN** works for 50 s after the result has gone out.
- **The line down.** The internet desk is alerted after 6 s and tells Mr. Hunt, who does as paragraph 7 says.
# What we ask of the Exchange
- **The count for Sale 2607.** Our system ran the rehearsal under sale number 2607, and the Exchange was left holding seq 57. If that is not cleared, it will ignore the first 57 events on July 18. Please confirm that it has been set back to zero.
- **A repeated lot.closing.** Our design sends a second lot.closing, with a new seq, if the answer to the first is lost (D-P2). The reference does not forbid it. Please confirm that it returns a fresh in_flight list.
- **A bid.disposition without a 202.** We send one for every bid in in_flight, including bids we never received (D-P1). Please confirm that it is applied.
- **A second rehearsal** with 4.7.0 before July 18.
# To be shown in the second rehearsal
- An equal bid from room and Exchange, in each order.
- A gateway stopped, and the engine stopped, with a bid in hand.
- A bid sent in the last tenth of a second before the hammer.
- The relay restarted during a lot, and during a closing.
- The line pulled out for five minutes.
- A withdrawal and a false entry, each with and without a later internet bid.
- The podium computer’s clock set wrong on purpose.
```

## diagram-source/sheets/R214-1.txt

[Open the file](output/diagram-source/sheets/R214-1.txt) · text, 5 KB

```
sheet: R214-1
status: DEPLOYED
release: Rostrum 4.6.1 (as run June 11)
title: Lot 214 reconstructed, part 1: two bids at $1,400
brief: Rehearsal of June 11, 2026. Every time is on the office server’s clock, which agrees with the Exchange’s. Console times have been corrected by 1.402 s, because the podium computer ran fast (proof on R214-2). Where the console’s own log reads differently, its figure is given in parentheses.
sidew: 218
life: BID | Exchange bidder | 88-4471 | person | 1
life: EX | Northway Exchange | | ext | 1
life: GW | gateway-2 | through the edge | proc | 1
life: ENG | engine | queue in redis not drawn | proc | 1.2
life: PG | postgres | the permanent record | db | 1.2
life: CON | console | on the podium computer | proc | 1
life: CLK | Clerk | Ms. Watson’s post | person | .8
life: RM | Paddle 117 | in the room | person | .85
life: REL | relay | sends events to the Exchange | proc | 1.0
--- body
note: PG | Lot 214 is open at $1,300. Leader: website bidder W-2017 [[w=150]]
BID ->> EX: bids $1,400
EX -> GW: NX-7E52F8, $1,400 [[t=14:06:23.240]]
RM ->> CLK: bids $1,400; the auctioneer takes it [[gap=.5]]
GW -> ENG: received and queued [[t=23.281; id=recv]]
ENG -> PG: lock the lot and read it [[t=23.287; id=elock]]
PG --> ENG: $1,300; next figure $1,400 [[t=23.291]]
CLK -> CON: ENTER, paddle 117, $1,400 [[t=23.290 (24.692); id=enter]]
CON -> PG: read the lot, without a lock [[id=cread; cr=CR-5]]
PG --> CON: still $1,300; next figure $1,400
note: ENG..CON | Both have now read $1,300. Both will find $1,400 to be good. [[pad=10]]
ENG -> PG: write NX-7E52F8; set the lot to $1,400, leader NX-7E52F8; commit [[t=23.300; id=ew]]
commit: PG | NX-7E52F8 accepted, $1,400 [[side=l]]
CON -> PG: write paddle 117 at $1,400, and set the lot to $1,400, leader paddle 117. This had to wait for the engine’s lock; it does not look again [[t=23.301 (24.703); id=cw; cr=CR-5]]
commit: PG | Paddle 117, $1,400. It replaces NX-7E52F8 as leader [[side=l]]
par: the two results are published by two processes, neither aware of the other
ENG ->> REL: lot.price $1,400, leader NX-7E52F8 [[t=23.302; w=240]]
REL -> EX: seq 47: $1,400, leader exchange, NX-7E52F8 [[t=23.341; id=s47]]
EX --> REL: 200, applied
and:
ENG --> GW: accepted [[t=23.306]]
GW --> EX: 200 accepted [[t=23.345; id=acc]]
EX ->> BID: accepted: you lead
and:
CON ->> REL: lot.price $1,400, leader floor. No outbid_ref: the console does not know whom it displaced [[t=23.306; cr=CR-4; id=cpub; w=250]]
REL -> EX: seq 48: $1,400, leader saleroom, no outbid_ref [[t=23.431; id=s48; cr=CR-4]]
EX --> REL: 200. Not applied: the amount is not higher, and no displaced bid is named
and:
ENG ->> CON: lot.price $1,400, internet [[t=23.303 (24.705); id=blue]]
CON ->> CLK: blue line, 13 ms after ENTER [[w=130]]
end
state: EX | Exchange: $1,400, NX-7E52F8 leads [[w=110]]
state: PG | Gallery: $1,400, paddle 117 leads [[w=110]]
--- side
# How this result came about
The Exchange’s bid reached the Gallery at 23.281. The clerk entered paddle 117 at the same figure at 23.290, 9 ms later. The engine was already deciding the first bid, but the console read the lot without waiting (#cread) and was shown the old price. So both bids were taken as good.
The console then wrote last, and its bidder became the leader. The Exchange bid stayed in the record as accepted, but nobody told the Exchange that it had been displaced.
The Exchange **was** sent an event (#s48). It did not say which bid it displaced, so by the Connect reference the Exchange was right to treat it as a stray.
# Who should have led at $1,400
! Paddle 117. Paragraph 8 of the Terms: where a room bid and an internet bid are for the same amount, the room bid is preferred, provided the auctioneer has not already called for the next figure.
**Had he called $1,500?** The log does not record what is said at the podium. But an internet bid of $1,400 could only have prompted him through the blue line, and that appeared at 23.303, 13 ms after the clerk had entered paddle 117. He had not called past a bid he could not yet see.
That the Exchange bid arrived 9 ms earlier does not matter. Order of receipt ranks two internet bids, not a room bid against an internet one.
# Right result, by accident
The system did not apply paragraph 8. The room won because its write came second. In other orders it gives other results: sheet C-D1.
# What went wrong
- CR-5 The console reads and writes the lot without holding it (console.js 56–71).
- CR-4 Within 1,000 ms the Exchange should have been told that NX-7E52F8 was displaced. It never was.
# Evidence
Rehearsal log 14:06:23.281 to 23.478, and console lines at 24.692 to 24.709. Exchange trace seq 47 and 48. The room’s write took 11 ms; every other room bid that day took 7.
--- foot
At 14:06:23.5, after both bids | $1,400. Leader paddle 117. NX-7E52F8 accepted, still on file, not marked as displaced. | $1,400. Leader NX-7E52F8. NX-7E52F8 accepted. | **It was accepted, led for a few thousandths of a second, and was displaced.** The bidder went on believing that the bid led.
What should have been held | $1,400. Leader paddle 117. NX-7E52F8 accepted, then displaced. | $1,400. Leader saleroom. NX-7E52F8 accepted, then displaced at the same amount by an event naming it in outbid_ref. | By about 14:06:24.3 at the latest the bidder should have been told: outbid at $1,400, $1,500 is asked. Some four seconds of bidding remained.
```

## diagram-source/sheets/R214-2.txt

[Open the file](output/diagram-source/sheets/R214-2.txt) · text, 4 KB

```
sheet: R214-2
status: DEPLOYED
release: Rostrum 4.6.1 (as run June 11)
title: Lot 214 reconstructed, part 2: the hammer and the bid of $1,500
brief: Times on the left are on the office server’s clock, which agrees with the Exchange’s. The console’s own figures, from the podium computer’s clock, are in parentheses: that clock was 1.402 s fast.
sidew: 300
life: BID | Exchange bidder | 88-4471 | person | 1
life: EX | Northway Exchange | | ext | 1
life: GW1 | gateway-1 | through the edge | proc | 1
life: ENG | engine | queue in redis not drawn | proc | 1.05
life: PG | postgres | the permanent record | db | 1.15
life: CON | console | on the podium computer | proc | 1.15
life: AUC | Auctioneer | | person | .85
life: BRD | SOLD board | | proc | .7
life: REL | relay | | proc | .9
--- body
state: PG | $1,400, paddle 117 leads [[w=130]]
state: EX | $1,400, NX-7E52F8 leads [[w=130]]
CON ->> REL: fair warning (the clerk’s key). Not passed on to the Exchange [[t=14:06:26.016 (27.418); w=270]]
AUC -> CON: hammer [[t=28.501 (29.903); id=ham]]
CON -> PG: the lot is sold to its leader; commit [[t=28.50; w=180; id=sold]]
commit: PG | Lot 214 sold to paddle 117 at $1,400
CON ->> BRD: SOLD, $1,400
CON ->> REL: lot.sold $1,400. lot.closing is never sent [[t=28.506 (29.908); cr=CR-9; w=180]]
BID ->> EX: bids $1,500
EX -> GW1: NX-7E5331, $1,500: sent 19 ms after the hammer [[t=28.520; id=send; w=150]]
REL -> EX: seq 49: lot.sold $1,400, saleroom; occurred_at 14:06:29.908 [[t=28.557; cr=CR-12; id=s49; w=300]]
note: EX | Applied, but marked “disputed”: NX-7E52F8 is still on file as leading [[w=118]]
EX --> REL: 200 received
note: GW1 | Received at 28.559, 58 ms after the hammer [[w=100; gap=1]]
GW1 -> ENG: queued [[t=28.564]]
ENG -> PG: lock the lot and read it [[t=28.566]]
PG --> ENG: sold [[t=28.569]]
ENG --> GW1: rejected: lot_closed [[t=28.571]]
GW1 --> EX: 200 rejected, lot_closed [[t=28.614; id=rej; w=150]]
EX ->> BID: refused: the lot is closed
--- side
# Finding
! **Paddle 117 should have had lot 214, at $1,400, and did.** NX-7E52F8 was rightly displaced (Terms, paragraph 8) but the Exchange was not told: our fault. NX-7E5331 arrived 58 ms **after** the hammer and was rightly refused (paragraphs 7, 9 and 10).
# Why 28.560 was not before 29.903
The two figures come from two clocks. The bid was logged by the office server, the hammer by the podium computer, which is set by hand. The log was merged by the figure each line carries, not by a common clock. The same message, logged at both ends, shows the gap:
widths: 44,18,18,12
| One message, two clocks | Podium | Office | Gap
| Podium to office: fair warning, lot 214 | 27.418 | 26.020 | 1.398 s
| Podium to office: lot 214 sold | 29.908 | 28.510 | 1.398 s
| Office to podium: $1,300, lot 214 | 14.269 | 12.868 | 1.401 s
| Office to podium: $1,400, lot 214 | 24.705 | 23.302 | 1.403 s
The gap is the same in both directions, so it is the clocks and not the line. Over the whole log: 1.396 to 1.401 s in 56 messages one way, 1.399 to 1.403 s in 20 the other. The true offset is 1.402 s, give or take 3 ms.
# The Exchange’s own trace agrees
All 44 events from the console carry an occurred_at 1.27 to 1.36 s **later** than the moment the Exchange received them. The 19 from the engine carry one 43 to 51 ms earlier, as they should. Event 49 reached the Exchange at 28.557, before NX-7E5331 had reached the Gallery.
The office server’s clock can be trusted: the 12 Exchange bids took 38 to 44 ms to reach us by the two clocks, and the answers 37 to 43 ms to return.
# What cannot be known
Had the bidder been told at about 23.5 of being outbid, $1,500 might have come in time. About five seconds remained. That chance was lost through our fault, and we cannot say what would have happened. It does not make the later bid timely.
# Departures from the rules
- CR-9 lot.closing is not sent (relay.js 26–31).
- CR-12 occurred_at is 1.4 s ahead of UTC (console.js 33).
--- foot
NX-7E52F8, $1,400 | Sold, $1,400. Leader paddle 117. NX-7E52F8 accepted. | Sold, $1,400, saleroom; “disputed”. NX-7E52F8 accepted, not displaced. | It was displaced by the room at the same figure, at 14:06:23.30. It did not buy the lot.
NX-7E5331, $1,500 | Sold, $1,400. Leader paddle 117. NX-7E5331 refused (in the log only). | NX-7E5331 rejected: lot_closed. | It was made after the sale was complete and could not be taken. The bidder has been told that it was in time; that needs correcting.
```

## diagram-source/sheets/S-1.txt

[Open the file](output/diagram-source/sheets/S-1.txt) · text, 4 KB

```
sheet: S-1
status: SCHEDULE
release: 4.6.1 and 4.7.0 (planned)
title: Conformance schedule, CR-1 to CR-6
brief: Of the twelve rules, release 4.6.1 meets one (CR-3), meets two only under conditions (CR-1 and CR-10), and does not meet nine. “Log” times are as printed in the log; console lines there are 1.402 s fast. The last two columns depend on release 4.7.0 being built and rehearsed.
tsize: 11
--- page
column: 100
bigtable: 10,9,28,24,9,30
+ Rule | Release 4.6.1 | What we found | Sheet and evidence | On July 18 | How, and what remains
+ **CR-1** // Answer in time | Only under conditions | Met if the bid is under $1,000 or the bidder’s limit is already held; if no other bid ahead is waiting for a limit; and if the engine is running. Otherwise an enquiry of up to 2,500 ms, and a second gateway tried after 2,000 ms, can pass the 2,500. 202 is never used. On June 11 all twelve bids were answered in time, the slowest in 2,308 ms. | A-D1, B-D1, B-D2. // engine.js 54–59, 133–140; compose.production.yml 36, 58; nginx.conf 51–53. // Trace, NX-7E4713: 2,308 ms. | Met, with a stated limit | Limits fetched ahead; usual answer in about 0.1 s; 202 after 250 ms; final answer sent by about 1.9 s. **Remains:** if the Exchange’s first transmission never arrives, or our first answer is lost, the answer follows the second, at about 2.6 s. // A-P1, B-P1, B-P2.
+ **CR-2** // One reference, one disposition | Not met | A bid sent twice while it is undecided is decided twice, and the second time is measured against itself. The same follows from the edge’s retry, the Exchange’s repeat, and a restart of the engine after a commit. | B-D1, B-D2. // gateway.js 127–132, 143–153; nginx.conf 52; engine.js 122–123, 129–131. // Log 14:02:43.356 commit and 43.367 reject, both NX-7E4713. Trace, seq 18: “leader_ref on file as rejected”. | Met | One entry for each bid_ref in the register, which postgres itself enforces; the decision is kept for good. // B-P1, B-P2.
+ **CR-3** // Accepted means recorded | Met | “Accepted” is sent after COMMIT and by no other path. All eight bids that the Exchange was told were accepted have a commit in the log before the answer. (This assumes that postgres runs with its ordinary durable commits; the papers show no other setting.) | A-D1. // engine.js 102, 113–114. // Log, for example 14:01:17.702 commit, 17.708 answered, NX-7E41C2. | Met | Unchanged, and the answer is now written in the same commit. // A-P1.
+ **CR-4** // Displacement | Not met | A room bid never names the Exchange bid it displaces, at any amount. A website or Exchange bid does. On June 11 five accepted bids were displaced by the room without being named: NX-7E41C2, 7E4D06, 7E5011, 7E52F8, 7E5540. | C-D1, R214-1, F-D1, F-D2, E-D1. // console.js 73–75 against engine.js 98. // Trace, seq 5, 31, 33, 40, 48, 54: outbid_ref empty. | Met, with a stated limit | The displaced bid is read under the lock and named in the same commit; told in about 0.1 s. **Remains:** not within 1,000 ms while the line is down or the relay is restarting. // C-P1, E-P1, E-P2.
+ **CR-5** // One leader | Not met | The console reads and writes a lot without holding it, so two equal bids can both be taken and the last to write leads. Paragraph 8 of the Terms is nowhere in the system: in one order the room bid, which the Terms prefer, is refused. Two internet bids are ranked by queue, not by receipt. | C-D1, R214-1, F-D1. // console.js 56–71, 108–130; engine.js 5, 76. // Log 14:06:23.291 (engine reads 1300), 14:06:24.692 (console reads 1300), 14:06:24.703 (console overwrites). | Met | One procedure and one lock for room and internet, with both limbs of paragraph 8 in it. It relies on the clerk pressing NEXT. // C-P1.
+ **CR-6** // Sequence | Not met | Seq is counted in the relay’s memory. After a restart it begins again at 1. An event that is given up leaves its number unused in the Exchange’s eyes. Order of seq is the order in which the relay hears, not the order of commit. | E-D1, E-D2, A-D1. // relay.js 33, 39, 71–73. // Log 14:07:37.930 “start seq=0”, 49.614 “seq=1”. Trace, last six lines: “ignored”. | Met | Seq is taken inside the commit that makes the change, and kept in the ledger. // E-P1, E-P2. // The Exchange must clear the rehearsal’s count for 2607 (G-3).
endtable
```

## diagram-source/sheets/S-2.txt

[Open the file](output/diagram-source/sheets/S-2.txt) · text, 5 KB

```
sheet: S-2
status: SCHEDULE
release: 4.6.1 and 4.7.0 (planned)
title: Conformance schedule, CR-7 to CR-12
brief: Continued from S-1.
tsize: 10.7
size: 10.4
--- page
column: 100
bigtable: 10,9,28,24,9,30
+ Rule | Release 4.6.1 | What we found | Sheet and evidence | On July 18 | How, and what remains
+ **CR-7** // Delivery | Not met | An event is dropped after three attempts in 6 s. An event published while the relay is down is lost; two were on June 11. “Ignored” is taken for success, so six more were never taken in. UNDO on a lot’s only bid sends nothing. | E-D1, E-D2, A-D1, F-D1, F-D2. // relay.js 15, 58–59, 71–73, 94–98; engine.js 113; console.js 123. // Log: lot.price $350 at 14:07:33.429 and $375 at 36.101, neither followed by a relay line. | Met | Ledger; sent until 200, without end; “ignored” is read and acted on; the internet desk is alerted after 6 s. // E-P1, E-P2.
+ **CR-8** // Snapshot | Not met | The snapshot has no as_of_seq, so the Exchange would mark the sale “unsynchronized” and suspend bidding. A lot without a bid is also reported with leader “saleroom” instead of “none”. No snapshot was asked for on June 11. | E-D1. // gateway.js 159–178 (166–168 and 174). | Met | Lots and last seq are taken in one reading of the record. // E-P2.
+ **CR-9** // Closing | Not met | A bid received before the hammer can wait for a limit, or behind another bid, until the lot is sold, and is then refused. lot.closing is never sent, and lot.sold does not wait for bids in flight. On June 11 NX-7E4B90, $2,500 on lot 211, was refused though received 0.70 s before the hammer. | D-D1, R214-2, A-D1, B-D2. // engine.js 54–59, 74; console.js 85–102; relay.js 26–31. // Log 14:04:08.502 received; hammer 14:04:10.603, which is 09.201 corrected; 09.652 rejected lot_closed. | Met, with a stated limit | Receipt and hammer on one clock; 600 ms to settle; lot.closing at the hammer; every bid in in_flight answered before lot.sold. **Remains:** (a) a bid of $1,000 or more is refused as limit_unavailable if the Exchange has given no limit for the bidder in 15 minutes; (b) a bid in time that neither gateway can register within 600 ms is refused, and the auctioneer may reopen. // D-P1, D-P2.
+ **CR-10** // Result | Only under conditions | Met while the Exchange answers and the relay has not restarted during the sale. On June 11 the results of lots 207 to 215 reached the Exchange 46 to 54 ms after the hammer. Those of 216 and 217 were sent as quickly but under old numbers, and were ignored. | D-D1, E-D1, E-D2. // relay.js 62–78. // Trace, seq 6 to 55 (lot.sold, lot.passed); then seq 2 and 6, “ignored”. | Met, with a stated limit | About 1 s after the hammer; about 4 s if the first lot.closing fails. **Remains:** not while the line is down. The room still has its result in one second. // D-P1, D-P2.
+ **CR-11** // Corrections | Not met | lot.correction does not exist in this release. UNDO is reported as an ordinary price at a lower figure, which the Exchange does not apply. UNDO also takes off the last bid, whichever it is, and on a lot’s only bid strikes out the bid but leaves its bidder as leader. | F-D1, F-D2. // console.js 108–140; relay.js 26–31. // Log 14:04:39.520 undo. Trace, seq 32: “not applied: amount not higher”. | Met | WITHDRAWN and ENTRY ERROR act on a bid picked by name and send lot.correction, with the reason and the full state. // F-P1, F-P2.
+ **CR-12** // Time | Not met | Events from the console carry the podium computer’s clock, which is set by hand and was 1.402 s fast on June 11. Events from the engine carry the office server’s clock and meet the rule. | R214-2, D-D1. // console.js 33. // Trace: in all 44 console events occurred_at is later than receipt, by 1.27 to 1.36 s. Log 14:06:29.908 publish against 28.510 receipt, one message. | Met | All times from the office server, kept to UTC by network time, with an alarm at 100 ms. // D-P1, G-3.
endtable
# Points on which a rule and the Gallery’s practice or Terms pull against each other
1. **CR-9 allows intake to close at fair warning; paragraph 7 of the Terms keeps it open to the hammer.** We close at the hammer (D-P1).
2. **CR-9 makes the result wait for the bids in flight; the saleroom wants its board within one second and does not wait for a machine.** The board is lit from the Gallery’s own record at 0.6 s, and the Exchange’s result follows (D-P1, D-P2).
3. **CR-5 has the system apply the Terms; paragraph 8 turns on what the auctioneer has said aloud.** The clerk records it with NEXT (C-P1).
4. **CR-11 asks for the state after a withdrawal; the saleroom’s practice puts the earlier bid back, and the law, as we read it, does not.** We leave the lot without a leader (F-P1), subject to Ms. Guzman’s view.
```

## diagram-source/sheets/set.txt

[Open the file](output/diagram-source/sheets/set.txt) · text, 1 KB

```
% Particulars that appear in every title block, and the order of the sheets.
applicant: Baggs Square Auction Gallery, Utica, NY
application: C-0412
date: June 26, 2026
settitle: Interaction diagrams for certification, application C-0412
order: G-1 G-2 G-3 A-D1 A-P1 B-D1 B-D2 B-P1 B-P2 C-D1 C-P1 R214-1 R214-2 D-D1 D-P1 D-P2 E-D1 E-D2 E-P1 E-P2 F-D1 F-D2 F-P1 F-P2 S-1 S-2
```

## diagram-source/svg/A-D1.svg

[Open the file](output/diagram-source/svg/A-D1.svg) · drawing (SVG), 49 KB

```
Applicant 
 Baggs Square Auction Gallery, Utica, NY 
 
 Application 
 C-0412 
 
 Sheet title 
 An Exchange bid is received, decided and published 
 
 Sheet 
 A-D1 
 
 Status 
 DEPLOYED 
 
 Release 
 Rostrum 4.6.1 
 
 Date 
 June 26, 2026 
 
 Page 
 4 of 26 
 
 A-D1 
 An Exchange bid is received, decided and published 
 The figures are those of lot 208 on June 11: bid NX-7E42A9 at $600, over $550 in the room. The frame for bids of $1,000 and more did not run for that bid and is drawn from the code. 
 
 Outcome 
 
 What the Gallery’s record holds 
 
 What the Exchange holds 
 
 What becomes of the bidder’s offer 
 
 Accepted 
 
 $600. Leader NX-7E42A9. NX-7E42A9 accepted. 
 
 $600. Leader NX-7E42A9. NX-7E42A9 accepted. 
 
 It is made and recorded, and leads the lot until a higher bid, or a room bid of the same amount 
 (C-D1), displaces it. 
 
 Rejected: below_minimum, lot_closed or unknown_bidder 
 
 $550. Leader paddle 128. The refusal is in the log only, not in the record. 
 
 $550. Leader saleroom. NX-7E42A9 rejected, with the reason. 
 
 It is refused for good. The bidder is told at once and may bid again under a new reference. 
 
 Rejected: over_limit or limit_unavailable (bids of $1,000 and more) 
 
 The lot as it was before. No entry for the bid. 
 
 The lot as it was before. The bid_ref rejected, with the reason. 
 
 It is refused for good. With limit_unavailable, only because the limit did not come back in 2,500 
 ms; the bid was never compared with the lot. 
 WHAT HAPPENS 
 
 The Exchange’s request passes through two 
 processes to a queue. The engine takes bids from the 
 queue one by one, checks each against the lot, and 
 writes an accepted bid to the permanent record. Only 
 then is anyone told. 
 GUARANTEED 

 “Accepted” is sent only after the commit. No road 
 leads to it that does not pass the PERMANENT 
 mark. (engine.js 102, 114) 
 
 While the engine holds the lot (message 11), no 
 other process can change that lot until the commit. 
 ONLY HAPPENS TO BE SO 

 The event (16) and the answer (27) are sent by 
 different processes and race. On June 11 the event 
 reached the Exchange from 1 ms after to 4 ms 
 before the answer on every bid answered first time. 
 
 The room, the website and the relay hear of the bid 
 only if each is listening at that instant. 
 
 Two internet bids are decided in the order they join 
 the queue, which is not always the order they 
 arrived. 
 HOW LONG EACH PARTY WAITS 
 
 Exchange 2,500 ms, then sends again (B-D2). Edge 
 2,000 ms, then tries the other gateway (B-D1). 
 Gateway 3,000 ms. Engine 2,500 ms for a limit. Relay 
 1,500 ms, three attempts (E-D1). 
 DEPARTURES FROM THE RULES 

 CR-1 
 Met while limits are held. A limit enquiry, for 
 this bidder or for one ahead in the queue, can 
 use up the 2,500 ms. 
 
 CR-9 
 A bid in time can wait here until after the 
 hammer and be refused. It happened on lot 
 211: sheet D-D1. 
 
 CR-7 
 A message published while the relay is down 
 is lost: E-D2. 
 
 CR-6 
 The count is in memory and starts again 
 from 1 at a restart: E-D2. 
 NOT CHECKED 
 
 Bids under $1,000 are not checked against the limit. 
 This is by configuration (LIMIT_THRESHOLD) and will 
 not change. 

 sd A-D1 

 opt 
 
 [the bid is $1,000 or more, and no limit for this bidder has been fetched in the last 15 minutes] 

 alt 
 
 [lot is open, and the bid is at least the next figure] 

 [otherwise: lot not open (lot_closed), or bid below the next figure (below_minimum)] 

 par 

 1 
 bids $600 on lot 208 

 2 
 POST /connect/v2/bids: 
 NX-7E42A9, $600 

 3 
 the same request 

 4 
 is this bidder approved for the sale? 

 5 
 yes (if not: rejected, unknown_bidder) 

 6 
 add the bid to the queue 

 7 
 wait for the decision 

 8 
 next bid in the queue 

 9 
 
 CR-1 
 
 CR-9 
 GET limit for this bidder. Until it answers, no other bid on any lot is decided 

 10 
 limit (median 310 ms, 99th percentile 2,300 ms). None, or 503: the bid is rejected, limit_unavailable 

 11 
 lock the lot and read it 

 12 
 open, $550; next figure $600 

 13 
 write the bid; NX-7E42A9 leads at $600; commit 

 PERMANENT.  
 NX-7E42A9 
 accepted at $600 

 14 
 
 CR-7 
 publish lot.price $600; stored nowhere 

 15 
 lot.price 

 16 
 
 CR-6 
 POST event, next seq from the relay’s own memory 

 17 
 200 received 

 18 
 lot.price 

 19 
 blue line: $600. He calls it and asks 
 $650 

 20 
 lot.price (both gateways) 

 21 
 $600, next figure $650, over the live socket 

 22 
 decision: accepted 

 23 
 accepted 

 24 
 keep this answer 600 s, for a repeat 

 25 
 200 accepted 

 26 
 200 accepted 

 27 
 accepted 

 28 
 rejected, with the reason. Nothing is written to postgres or published 

 ref 
 answered as in messages 23 to 27, but “rejected”. The bidder is told at once and invited to bid the asking 
 price 
 
 2,500 ms 
 
 1,500 ms 
 
 gateway 3,000 ms 
 
 edge waits 2,000 ms 
 
 Exchange waits 2,500 ms 

 Exchange 
 bidder 
 
 Northway 
 Exchange 
 
 edge 
 nginx, the public 
 address 
 
 gateway-1 
 or gateway-2, in turn 
 
 redis 
 queue and feed 
 
 engine 
 decides bids, one at 
 a time 
 
 postgres 
 the permanent record 
 
 relay 
 sends events to the 
 Exchange 
 
 console 
 on the podium 
 computer 

 Auctioneer 
 reads the clerk’s 
 screen 

 Website 
 bidders 
 browsers
```

## diagram-source/svg/A-P1.svg

[Open the file](output/diagram-source/svg/A-P1.svg) · drawing (SVG), 46 KB

```
Applicant 
 Baggs Square Auction Gallery, Utica, NY 
 
 Application 
 C-0412 
 
 Sheet title 
 An Exchange bid is received, decided and published 
 
 Sheet 
 A-P1 
 
 Status 
 PROPOSED 
 
 Release 
 Rostrum 4.7.0 (planned) 
 
 Date 
 June 26, 2026 
 
 Page 
 5 of 26 
 
 A-P1 
 An Exchange bid is received, decided and published 
 The bid of sheet A-D1, through the design the Gallery will operate on July 18. Changes 1 to 9 are listed on G-3 and are carried through every proposed sheet. 
 
 Outcome 
 
 What the Gallery’s record holds 
 
 What the Exchange holds 
 
 What becomes of the bidder’s offer 
 
 Accepted 
 
 $600. Leader NX-7E42A9. NX-7E42A9 accepted. Event 9 on file. 
 
 $600. Leader NX-7E42A9. NX-7E42A9 accepted. 
 
 It is made and recorded, and leads until displaced. If it is displaced the bidder is told by name 
 within 1,000 ms. 
 
 Rejected 
 
 $550. Leader paddle 128. NX-7E42A9 rejected, with the reason. 
 
 $550. Leader saleroom. NX-7E42A9 rejected, same reason. 
 
 It is refused for good, on its merits. A repeat of the same reference gets the same answer. 
 
 Pending (rare) 
 
 $550 until decided. NX-7E42A9 received, not decided. 
 
 $550. NX-7E42A9 pending. 
 
 The bidder is shown “waiting for the saleroom” and has a final answer within 5,000 ms: B-P2. 
 WHAT HAPPENS 
 
 Every internet bid is first entered in a register in the 
 permanent record. The engine then decides it and 
 writes four things together: the bid, the lot, the 
 answer and the event. Either all four exist or none 
 does. Everyone is told from that record. 
 GUARANTEED 

 One bid_ref has one entry and one answer, however 
 often it is sent. (change 1) 
 
 No call to the Exchange is made while a bid with a 
 limit on file is being decided. (2) 
 
 The lot is held from the reading to the commit. (3) 
 
 An accepted bid always has its event, numbered in 
 the order of the commits. (4) 
 ONLY HAPPENS TO BE SO 

 The event (15) and the answer (22) still race. It 
 does not matter: both are read from one record and 
 agree. 
 
 The room’s blue line and the website hear by redis. 
 A lost message there is put right by the next 
 change. The decision and the hammer never rely on 
 it. 
 HOW LONG EACH PARTY WAITS 
 
 Exchange 2,500 ms. Edge 400 ms, then the other 
 gateway. Gateway 250 ms, then answers 202. Relay 
 1,500 ms, then again without end (E-P1). The usual 
 time to answer is about 0.1 s, as on June 11. 
 CHANGES ON THIS SHEET 
 
 1 register of bids. 2 limits fetched ahead. 3 one 
 locked step, and the clerk’s NEXT key (25). 4 ledger 
 of events. 5 nested time limits. 8 one clock: the edge 
 stamps the time of receipt, and occurred_at is taken 
 from the office server. 

 sd A-P1 

 loop 
 
 [for every approved bidder: on approval, then every 8 minutes; not more than 5 enquiries a second in all] 

 alt 
 
 [the bid is good] 

 [lot not open, below the next figure, or over the limit] 

 [$1,000 or more, and no limit from the last 15 minutes] 

 par 

 1 
 GET limit, before any bid needs it 

 2 
 limit and as_of 

 3 
 store it; relied on for 15 minutes from as_of 

 4 
 bids $600 on lot 208 

 5 
 POST: NX-7E42A9, $600 

 6 
 stamped with time of receipt 

 7 
 enter NX-7E42A9 in the register of bids: received, not decided. A reference can be entered once only 

 8 
 wake the engine 

 9 
 wake 

 10 
 take oldest undecided bid; lock its lot; read lot and limit 

 11 
 open, $550; next figure $600; 
 limit on file 

 12 
 in one commit: the bid, the lot at $600, “accepted” in the register, event seq 9 

 PERMANENT.  
 NX-7E42A9 
 accepted, with its event 

 13 
 wake all: lot 208 has changed 

 14 
 wake. If this is lost, the relay looks for itself within 250 ms 

 15 
 POST seq 9, read from the ledger of events in postgres 

 16 
 200: seq 9 is marked delivered 

 17 
 wake 

 18 
 read the decision in the register 

 19 
 accepted 

 20 
 200 accepted 

 21 
 200 accepted 

 22 
 accepted 

 23 
 lot 208 at $600 

 24 
 blue line, $600, on the clerk’s screen. He calls $650 

 25 
 NEXT: the next figure has been called (see C-P1) 

 26 
 $600, next figure $650 

 27 
 “rejected” and the reason in the register; commit. Also permanent 

 ref 
 answered as in messages 20 to 22, but “rejected” with the reason. No event is sent: the lot has not changed 

 ref 
 sheet B-P2: the Exchange is told “pending”, and the decision follows as bid.disposition 
 
 2,500 ms 
 
 1,500 ms 
 
 250 ms 
 
 400 ms 
 
 Exchange waits 2,500 ms 

 Exchange 
 bidder 
 
 Northway 
 Exchange 
 
 edge 
 nginx, the public 
 address 
 
 gateway-1 
 or gateway-2, in 
 turn 
 
 redis 
 carries wake-up 
 calls only 
 
 engine 
 decides internet 
 bids 
 
 postgres 
 the permanent record 
 
 relay 
 events and limits 
 
 console 
 on the podium 
 computer 

 Clerk 

 Auctioneer 

 Website 
 bidders 
 browsers
```

## diagram-source/svg/B-D1.svg

[Open the file](output/diagram-source/svg/B-D1.svg) · drawing (SVG), 40 KB

```
Applicant 
 Baggs Square Auction Gallery, Utica, NY 
 
 Application 
 C-0412 
 
 Sheet title 
 The edge’s timer runs out, and one bid is decided twice (lot 209) 
 
 Sheet 
 B-D1 
 
 Status 
 DEPLOYED 
 
 Release 
 Rostrum 4.6.1 
 
 Date 
 June 26, 2026 
 
 Page 
 6 of 26 
 
 B-D1 
 The edge’s timer runs out, and one bid is decided twice (lot 209) 
 As it happened on June 11, from the rehearsal log and the Exchange’s trace. The limit enquiry took 2.19 s; the edge waits 2 s. The other timers on the path are on B-D2. 
 
 Outcome 
 
 What the Gallery’s record holds 
 
 What the Exchange holds 
 
 What becomes of the bidder’s offer 
 
 At 14:02:43.5 
 
 $1,200. Leader NX-7E4713. NX-7E4713 accepted. 
 
 $1,200. Leader NX-7E4713. NX-7E4713  
 rejected 
 . 
 
 It was accepted and led, and the bidder was told that it was refused. 
 
 At the hammer, 14:03:02.0 
 
 Sold, $1,300. Leader NX-7E474A. Both bids accepted. 
 
 Sold, $1,300. Leader NX-7E474A, accepted. NX-7E4713 rejected. 
 
 The bidder bought at $1,300. On the bids made, $1,200 was enough. 
 WHAT HAPPENS 
 
 One request became two. The edge gave up on the first 
 gateway after 2 seconds and sent the bid to the second, 
 not knowing that the first copy was still in hand. The 
 engine accepted copy 1, then refused copy 2 because 
 $1,200 was already bid, by the same bid. 
 Only the refusal reached the Exchange. The bidder was 
 told “refused” while the Gallery’s record had the bid 
 leading. 
 WHAT IT COST THE BIDDER 

 The bidder was invited to bid $1,300 and did, against 
 the same bidder’s own $1,200. No one else bid after 
 $1,200. On the bids made, lot 209 should have gone 
 to 88-4471 at $1,200, not $1,300. 
 GUARANTEED 
 
 Nothing that protects the bidder here. The check for a 
 repeated bid_ref (8) finds only bids already  
 answered 
 , not 
 bids in hand. 
 ONLY HAPPENS TO BE SO 
 
 That the copy accepted was the one whose answer was 
 lost. Whenever the edge’s timer runs out on a bid that is 
 then accepted, the same follows. 
 HOW LONG EACH PARTY WAITS 
 
 The edge 2,000 ms per gateway, two gateways: up to 
 4,000 ms, longer than the Exchange’s 2,500. The answer 
 took 2,308 ms, 192 ms inside the limit. 
 DEPARTURES FROM THE RULES 

 CR-2 
 One bid_ref, two dispositions: accepted in the 
 record and in event 18, rejected in the answer. 
 (nginx.conf 51–53; gateway.js 128–145) 
 
 CR-1 
 Met this time. One slower enquiry would break it. 
 EVIDENCE 
 
 Rehearsal log 14:02:41.145 to 43.441. Exchange trace: 
 NX-7E4713 “rejected: below_minimum”, 2,308 ms; seq 18 
 “leader_ref on file as rejected”. 

 sd B-D1 

 Lot 209 is open at $1,100. Leader: paddle 117 

 1 
 bids $1,200 
 14:02:41.104 

 2 
 NX-7E4713, $1,200 
 41.144 

 3 
 copy 1 
 41.149 

 4 
 queue copy 1; wait up to 3,000 ms 
 41.151 

 5 
 copy 1 
 41.152 

 6 
 
 CR-1 
 GET limit for 88-4471. The queue stands still behind it 

 runs out 
 43.145 

 7 
 
 CR-2 
 copy 2. The edge takes the silence for a stuck gateway, drops the first connection and 
 asks the other gateway 
 43.151 

 8 
 has this bid_ref been answered? No: copy 1 is undecided. Queue copy 2 
 43.344 

 9 
 limit $5,000, after 2,192 ms 
 43.347 

 10 
 copy 1: lock and read. $1,100; next figure $1,200. Good 
 43.356 

 11 
 write NX-7E4713; it leads at $1,200; commit 

 PERMANENT.  
 NX-7E4713 
 accepted, $1,200 

 12 
 lot.price $1,200, leader NX-7E4713 
 43.361 

 13 
 copy 2 

 14 
 copy 1: accepted 
 43.362 

 15 
 accepted. Nobody is listening 
 43.365 

 16 
 copy 2: lock and read. $1,200; next figure $1,300 

 CR-2 
 The bid is measured against itself and refused: 
 below_minimum 
 43.367 

 17 
 copy 2: rejected 
 43.371 

 18 
 keep “rejected” as the answer for this bid_ref. It replaces “accepted” 
 43.398 

 19 
 seq 18: $1,200, leader NX-7E4713 

 20 
 200 rejected, below_minimum 
 43.412 

 21 
 200 rejected, below_minimum 

 22 
 refused; bid $1,300 if you wish 
 48.870 

 23 
 bids $1,300, against own bid 

 ref 
 as A-D1: NX-7E474A, $1,300, accepted at 48.927. Sold to it at $1,300 at 14:03:02.0 
 
 edge 2,000 ms 
 
 engine 2,500 ms 
 
 Exchange 2,500 ms 

 Exchange bidder 
 88-4471 
 
 Northway Exchange 
 
 edge 
 nginx, the public 
 address 
 
 gateway-2 
 
 gateway-1 
 
 redis 
 queue, and kept answers 
 
 engine 
 one bid at a time 
 
 postgres 
 the permanent record 
 
 relay 
 sends events to the Exchange
```

## diagram-source/svg/B-D2.svg

[Open the file](output/diagram-source/svg/B-D2.svg) · drawing (SVG), 48 KB

```
Applicant 
 Baggs Square Auction Gallery, Utica, NY 
 
 Application 
 C-0412 
 
 Sheet title 
 The remaining timers: the Exchange sends again, and the engine does not answer 
 
 Sheet 
 B-D2 
 
 Status 
 DEPLOYED 
 
 Release 
 Rostrum 4.6.1 
 
 Date 
 June 26, 2026 
 
 Page 
 7 of 26 
 
 B-D2 
 The remaining timers: the Exchange sends again, and the engine does not answer 
 Worked out from the code and the configured values; neither case arose on June 11. Times are from the Exchange’s first transmission, with 40 ms allowed for the line. Example: a bid of $1,200 over $1,100, from a bidder with no limit on file. 
 
 Outcome 
 
 What the Gallery’s record holds 
 
 What the Exchange holds 
 
 What becomes of the bidder’s offer 
 
 Slow limit 
 
 $1,200. Leader NX-a. NX-a accepted (copies 1 and 3 refused, in the log only). 
 
 $1,200. Leader NX-a by the event; NX-a  
 rejected  
 by the answer. 
 
 It leads, and the bidder has been told that it was refused. 
 
 Engine stopped 
 
 $1,200. Leader NX-a. NX-a accepted, about 8 s late. 
 
 Leader NX-a by the event; NX-a “not placed”, with the enquiry desk. 
 
 It leads, and the bidder has been told that it was never placed. If no one bids higher, the bidder 
 has bought the lot. 
 EVERY TIMER ON THE PATH 

 Who waits, for what 
 
 Value 
 
 When it runs out 
 
 Exchange, for our 
 answer 
 
 2,500 
 ms 
 
 Closes, sends again; 3 times in all 
 
 Edge, to connect to a 
 gateway 
 
 1,000 
 ms 
 
 Tries the other gateway 
 
 Edge, for a gateway’s 
 answer 
 
 2,000 
 ms 
 
 Sends a second copy to the other 
 gateway (B-D1) 
 
 Gateway, for the 
 engine 
 
 3,000 
 ms 
 
 Answers 504. Never heard: the 
 edge leaves first 
 
 Gateway, for a free 
 connection on which 
 to wait 
 
 none 
 
 Waits without limit; 60 bids may 
 wait at once in each gateway 
 
 Engine, for the limit 
 
 2,500 
 ms 
 
 Rejects: limit_unavailable 
 
 Exchange, for its own 
 limit figure 
 
 2,500 
 ms 
 
 503. Arrives after the engine’s 
 own timer has run out 
 
 Decision left for a 
 gateway 
 
 30 s 
 
 Discarded 
 
 Answer kept for 
 repeats 
 
 600 s 
 
 A later repeat would be decided 
 afresh 
 
 Website bidder’s 
 request, at the edge 
 
 10 s 
 
 Error shown 
 THE FAULT 
 
 The limits are the wrong way round: the inner parties wait longer 
 than the outer. Each outer timer therefore makes a new copy while 
 the old one is alive, and each copy is decided on its own. 
 ONLY HAPPENS TO BE SO 
 
 Which copy is accepted, and which answer is heard. If the second 
 enquiry failed too, the Exchange would hear “limit_unavailable” 
 and a later copy could still be accepted. 
 DEPARTURES FROM THE RULES 

 CR-1 
 First answer 2.9 s after the first transmission, or none. 
 (compose 36, 58; nginx.conf 51) 
 
 CR-2 
 Several dispositions for one bid_ref. After a restart the 
 engine also decides again any bid it had not signed off. 
 (engine.js 122–131) 
 
 CR-9 
 A bid refused because a timer ran out has not been 
 decided on its merits. (engine.js 57) 

 sd B-D2 

 alt 
 
 [the limit enquiry is slow] 

 [the engine is stopped for 8 seconds] 

 loop 
 
 [3 transmissions, 2,500 ms apart] 

 0.000 s 

 1 
 NX-a, $1,200, first transmission 

 2 
 copy 1 
 0.045 

 3 
 queue copy 1; wait up to 3,000 ms 
 0.048 

 4 
 GET limit 

 runs out 
 2.041 

 5 
 copy 2 

 6 
 queue copy 2 

 runs out 
 2.500 

 7 
 
 CR-1 
 same bid_ref, second 
 transmission 
 2.540 

 8 
 copy 3. No answer is on file yet, so it too is queued 

 runs out 
 2.548 

 9 
 
 CR-9 
 copy 1: rejected, limit_unavailable. The request it answers has been closed, so no one 
 hears it 

 10 
 copy 2: GET limit, afresh 
 2.860 

 11 
 limit $5,000 

 12 
 copy 2: write NX-a; it leads at 
 $1,200; commit 

 PERMANENT.  
 NX-a accepted 
 2.880 

 13 
 
 CR-2 
 copy 3: rejected, below_minimum, against itself 
 2.925 

 14 
 
 CR-1 
 
 CR-2 
 200 rejected, below_minimum 

 15 
 refused 

 16 
 lot.price $1,200, leader NX-a 
 0, 2.5, 5.0 

 17 
 NX-a 

 18 
 one copy, then after 2,000 ms another to gateway-2. Each is queued 
 7.500 

 19 
 
 CR-1 
 “not placed”, and listed for 
 manual enquiry 

 20 
 504 after 3,000 ms. The edge has long 
 gone 
 8.0 

 21 
 
 CR-2 
 on restart: first copy accepted; the five others are refused against it 

 PERMANENT.  
 NX-a accepted, 
 after the bidder was told “not 
 placed” 

 22 
 lot.price $1,200, leader NX-a 
 
 2,000 ms 
 
 2,500 ms 
 
 2,500 ms 

 Exchange bidder 
 
 Northway Exchange 
 
 edge 
 nginx, the public address 
 
 gateway-1 
 
 gateway-2 
 
 engine 
 queue in redis not drawn 
 
 postgres 
 the permanent record 
 
 relay
```

## diagram-source/svg/B-P1.svg

[Open the file](output/diagram-source/svg/B-P1.svg) · drawing (SVG), 42 KB

```
Applicant 
 Baggs Square Auction Gallery, Utica, NY 
 
 Application 
 C-0412 
 
 Sheet title 
 A gateway does not answer, or the answer is lost: one bid, one decision 
 
 Sheet 
 B-P1 
 
 Status 
 PROPOSED 
 
 Release 
 Rostrum 4.7.0 (planned) 
 
 Date 
 June 26, 2026 
 
 Page 
 8 of 26 
 
 B-P1 
 A gateway does not answer, or the answer is lost: one bid, one decision 
 The bid of B-D1 (lot 209, $1,200 over $1,100). The bidder’s limit has been fetched ahead, so nothing waits for it. Times are from the Exchange’s first transmission. 
 
 Outcome 
 
 What the Gallery’s record holds 
 
 What the Exchange holds 
 
 What becomes of the bidder’s offer 
 
 Answered at 0.5 s, by the other gateway 
 
 $1,200. Leader NX-7E4713. NX-7E4713 accepted. 
 
 $1,200. Leader NX-7E4713. NX-7E4713 accepted. 
 
 It is accepted and leads, and the bidder is told so. 
 
 First answer lost; answered at 2.6 s 
 
 $1,200. Leader NX-7E4713. NX-7E4713 accepted. 
 
 $1,200. Leader NX-7E4713. NX-7E4713 accepted. 
 
 The same. The bidder waits 2 s longer to hear it. 
 WHAT HAPPENS 
 
 The bid is entered in the register under its bid_ref, and postgres 
 allows one entry for each. Copies and repeats all find that one 
 entry and are given its one answer. 
 THE LIMITS NOW NEST 

 Who waits, for what 
 
 Value 
 
 Was 
 
 Exchange, for our answer 
 
 2,500 ms 
 
 same 
 
 Edge, two gateways in turn 
 
 2 × 400 ms 
 
 2 × 2,000 ms 
 
 Edge, to connect 
 
 100 ms 
 
 1,000 ms 
 
 Gateway, for the decision 
 
 250 ms, 
 then 202 
 
 3,000 ms, then 504 
 
 Gateway takes over the 
 decision 
 
 1,800 ms 
 after 
 receipt 
 
 none 
 
 Engine, for a limit not on file 
 
 1,500 ms 
 (B-P2) 
 
 2,500 ms 
 
 Last moment to decide; after 
 it the bid is refused 
 
 2,200 ms 
 after 
 receipt 
 
 none 
 
 Answer kept for repeats 
 
 permanently 
 
 600 s 
 Each limit ends before the one outside it. If one gateway is stuck, 
 the Exchange still has its answer in under 1 s. 
 GUARANTEED 

 One bid_ref has one disposition. (change 1) 
 
 A repeat can never be measured against itself. 
 
 The time of receipt is the first arrival at the edge, even if the 
 second gateway does the work. 
 NOT IN THE GALLERY’S HANDS 
 
 If the Exchange’s first transmission never arrives, or our answer 
 is lost, the answer follows the second transmission at about 2.6 
 s. The bid is still decided once, but CR-1’s 2,500 ms is missed. 
 WHAT THIS WOULD HAVE MEANT FOR LOT 209 
 
 NX-7E4713 is accepted at $1,200 in about 0.1 s. The bidder is 
 told that the bid leads, has no reason to bid $1,300, and buys at 
 $1,200. 
 CHANGES ON THIS SHEET 
 
 1 register. 2 limits ahead. 5 nested time limits. 8 one clock. 

 sd B-P1 

 alt 
 
 [gateway-2 is stuck before it can enter the bid] 

 [gateway-2 enters the bid, then falls silent] 

 alt 
 
 [the answer arrives] 

 [the answer is lost on the line, and the Exchange sends again] 

 0.000 s 

 1 
 NX-7E4713, $1,200 

 2 
 copy 1, stamped received at 0.040 
 
 nothing is done 

 3 
 enter NX-7E4713: received 0.040, not decided 

 runs out 
 0.440 

 4 
 copy 2, with the same stamp: received at 0.040 

 5 
 enter NX-7E4713. If it is there already, this changes nothing 

 6 
 wake 

 7 
 lock the lot, decide, and commit: bid, lot at $1,200, “accepted”, event 

 PERMANENT.  
 NX-7E4713 
 accepted, once 

 8 
 read the decision 

 9 
 accepted 

 10 
 200 accepted 
 0.51 

 11 
 200 accepted 

 12 
 accepted 

 13 
 200 accepted 
 2.500 

 14 
 NX-7E4713 again: second transmission 

 15 
 (or gateway-1: it makes no difference) 

 16 
 enter NX-7E4713: already there, and decided 

 17 
 accepted 

 18 
 200 accepted 
 2.60 

 19 
 200 accepted 

 20 
 accepted 
 
 If the stuck gateway wakes later and enters its old copy, it finds the same entry and the same answer. Nothing is 
 decided twice. 

 21 
 lot.price $1,200, leader NX-7E4713: agrees with the answer 
 
 400 ms 
 
 250 ms 
 
 400 ms 
 
 Exchange 2,500 ms 

 Exchange bidder 
 88-4471 
 
 Northway Exchange 
 
 edge 
 nginx, the public address 
 
 gateway-2 
 
 gateway-1 
 
 engine 
 woken through redis 
 
 postgres 
 the permanent record 
 
 relay
```

## diagram-source/svg/B-P2.svg

[Open the file](output/diagram-source/svg/B-P2.svg) · drawing (SVG), 36 KB

```
Applicant 
 Baggs Square Auction Gallery, Utica, NY 
 
 Application 
 C-0412 
 
 Sheet title 
 A bid that cannot be decided at once: pending, then one final answer 
 
 Sheet 
 B-P2 
 
 Status 
 PROPOSED 
 
 Release 
 Rostrum 4.7.0 (planned) 
 
 Date 
 June 26, 2026 
 
 Page 
 9 of 26 
 
 B-P2 
 A bid that cannot be decided at once: pending, then one final answer 
 This arises only if the Exchange has given no limit for the bidder in the last 15 minutes although asked repeatedly, or if the engine is stopped. Times are from the Exchange’s first transmission. Example: $1,200 over $1,100. 
 
 Outcome 
 
 What the Gallery’s record holds 
 
 What the Exchange holds 
 
 What becomes of the bidder’s offer 
 
 Limit arrives, bid good 
 
 $1,200. Leader NX-a. NX-a accepted. 
 
 $1,200. Leader NX-a. NX-a accepted (by event). 
 
 It is accepted and leads from the commit, not from the time it was sent. 
 
 Limit arrives, bid over the limit or overtaken 
 
 The lot as it then stands. NX-a rejected: over_limit or below_minimum. 
 
 The same, NX-a rejected (by event). 
 
 It is refused on its merits. The bidder may bid again. 
 
 No limit 
 
 $1,100. Leader paddle 117. NX-a rejected: limit_unavailable. 
 
 $1,100. Leader saleroom. NX-a rejected (by event). 
 
 It is refused because the Exchange could not vouch for it. The lot goes on. 
 WHAT HAPPENS 
 
 The bidder is told at once that the bid has arrived and is 
 waiting. The final answer follows as an event. It comes from 
 the register, so it is the only one there will ever be. 
 GUARANTEED 

 The slow enquiry holds up nobody else’s bid. (change 2) 
 
 A bid is decided against the lot as it stands at that 
 moment, not as it stood when the bid arrived. 
 
 Whoever decides (engine, gateway, or console at the 
 hammer), the same procedure runs inside postgres, under 
 the same lock, and finds the bid decided if another was 
 first. (3) 
 
 If the gateway finds the bid already decided when it goes 
 to mark it pending (7), it gives the final answer instead. 
 HOW LONG EACH PARTY WAITS 
 
 Engine 1,500 ms for the limit. The final answer is sent about 
 1.9 s after the first transmission at the latest. 
 If the first transmission was lost and the bid came with the 
 second, everything above happens 2.5 s later: by about 4.4 s, 
 still inside the Exchange’s 5,000 ms. 
 No bid is decided in the bidder’s favor more than 2,200 ms 
 after receipt. After that it is refused, because the Exchange 
 may by then have shown “not placed”. 
 IF THE HAMMER FALLS WHILE A BID IS PENDING 
 
 The console settles it within 600 ms of the hammer: D-P1. 
 With still no limit on file it is refused, limit_unavailable. 
 NOT IN THE GALLERY’S HANDS 
 
 A bid that first reaches us with the third transmission, at 5.0 
 s, is answered, but too late for CR-1. 
 CHANGES ON THIS SHEET 
 
 1 register. 2 limits. 3 one locked step. 4 ledger. 5 nested 
 time limits. 

 sd B-P2 

 opt 
 
 [the engine is running] 

 alt 
 
 [the limit arrives in time] 

 [no limit comes: 503, or 1,500 ms run out] 

 [the engine is stopped] 

 0.000 s 

 1 
 NX-a, $1,200 

 2 
 stamped received at 0.040 

 3 
 enter NX-a: received 0.040, not decided 

 4 
 wake 

 5 
 lock and read: $1,200 is the next figure, but there is no limit on file. Release the lot 
 0.06 

 6 
 GET limit. The engine goes on with other bids while it waits 

 runs out 

 7 
 mark NX-a “told pending” 

 8 
 202 pending 
 0.34 

 9 
 202 pending 

 10 
 waiting for the saleroom 
 0.4 to 1.5 

 11 
 limit $5,000 

 12 
 lock the lot, read it afresh, decide, and commit: bid, lot, “accepted”, events 

 PERMANENT.  
 NX-a accepted 
 1.56 

 13 
 “rejected, limit_unavailable” in the register; event; commit 

 PERMANENT.  
 NX-a rejected 
 1.84 

 14 
 the gateway decides by the same procedure, 1,800 ms after receipt. With no limit on file: 
 limit_unavailable 

 PERMANENT.  
 NX-a accepted or 
 rejected, once 

 15 
 bid.disposition for NX-a, as recorded; then lot.price, if accepted 

 16 
 200 received 
 by 1.9 

 17 
 accepted, or refused 
 
 250 ms 
 
 400 ms 
 
 2,500 ms 
 
 engine 1,500 ms 
 
 pending: 5,000 ms from first transmission 

 Exchange bidder 
 
 Northway Exchange 
 
 edge 
 nginx, the public address 
 
 gateway-1 
 or gateway-2, in turn 
 
 engine 
 woken through redis 
 
 postgres 
 the permanent record 
 
 relay
```

## diagram-source/svg/C-D1.svg

[Open the file](output/diagram-source/svg/C-D1.svg) · drawing (SVG), 39 KB

```
Applicant 
 Baggs Square Auction Gallery, Utica, NY 
 
 Application 
 C-0412 
 
 Sheet title 
 A room bid and an Exchange bid for the same amount at the same moment 
 
 Sheet 
 C-D1 
 
 Status 
 DEPLOYED 
 
 Release 
 Rostrum 4.6.1 
 
 Date 
 June 26, 2026 
 
 Page 
 10 of 26 
 
 C-D1 
 A room bid and an Exchange bid for the same amount at the same moment 
 Three orders are possible, a few thousandths of a second apart. The published Terms (paragraph 8) give one answer for all of them; the system gives three. Figures are those of lot 214, where the first order occurred. Full times are on R214-1. 
 
 Outcome 
 
 What the Gallery’s record holds 
 
 What the Exchange holds 
 
 What becomes of the bidder’s offer 
 
 1. Read together 
 
 $1,400. Leader paddle 117. NX-7E52F8 accepted. 
 
 $1,400. Leader NX-7E52F8. NX-7E52F8 accepted. 
 
 Accepted and displaced, and the bidder is not told. If sold, the lot is marked “disputed”. 
 
 2. Exchange first 
 
 $1,400. Leader NX-7E52F8. NX-7E52F8 accepted. Paddle 117 not recorded. 
 
 $1,400. Leader NX-7E52F8. NX-7E52F8 accepted. 
 
 It leads, though the Terms prefer the room. The room bidder must go to $1,500. 
 
 3. Room first 
 
 $1,400. Leader paddle 117. NX-7E52F8 refused (in the log only). 
 
 $1,400. Leader saleroom. NX-7E52F8 rejected: below_minimum. 
 
 It is refused at once, as the Terms require, and the bidder is asked for $1,500. 
 WHAT THE TERMS SAY 
 
 Paragraph 8: the room bid is preferred, provided the 
 auctioneer has not already called for the next figure. In all 
 three orders drawn here he has not. 
 WHAT HAPPENS 
 
 1. Both bids are accepted and the room ends in front, but 
 the Exchange is not told so. 
 2. The room bid is refused, although the Terms prefer it. 
 3. The room bid leads and the Exchange bid is refused. 
 This is the only order in which record, Exchange and 
 Terms agree. 
 GUARANTEED 
 
 The engine holds the lot while it decides, so two internet 
 bids can never both be taken at one figure. 
 ONLY HAPPENS TO BE SO 
 
 Who leads. It depends on which process reads first. 
 Nothing in the system knows paragraph 8, or whether the 
 next figure has been called. 
 HOW LONG EACH PARTY WAITS 
 
 As on A-D1 for the Exchange bid. The console waits for 
 the lock if the engine has it: 4 ms longer on lot 214. The 
 clerk’s screen has no time limit. 
 DEPARTURES FROM THE RULES 

 CR-5 
 The console reads and writes the lot in separate 
 steps, without holding it, so the last to write leads 
 (console.js 56–71). Equal bids are not ranked by 
 the Terms. 
 
 CR-4 
 No room bid names the Exchange bid it displaces 
 (console.js 73–75). This is so at  
 every  
 amount, 
 not only at equal ones. On June 11 it happened on 
 lots 207, 212, 213, 214 and 215. 
 ALSO POSSIBLE FROM THE SAME CAUSE 
 
 A room bid entered as the hammer is pressed can be 
 written after the lot is sold, because the write does not 
 check that the lot is still open (console.js 65–71). 

 sd C-D1 

 par 
 
 [the two bids arrive together] 

 alt 
 
 [1. the console reads the lot while the engine is deciding (this happened on lot 214)] 

 [2. the engine has committed before the console reads] 

 [3. the console has written before the engine reads] 

 $1,300 is bid. Next figure $1,400 

 1 
 bids $1,400 

 2 
 NX-7E52F8, $1,400 

 3 
 queue, and wait 

 4 
 ENTER, paddle 117, $1,400 

 5 
 lock the lot; read $1,300 

 6 
 
 CR-5 
 read the lot, without a lock: $1,300 too 

 7 
 NX-7E52F8 leads at $1,400; commit 

 PERMANENT.  
 NX-7E52F8 
 accepted, $1,400 

 8 
 
 CR-5 
 without looking again: paddle 117 leads at $1,400 

 PERMANENT.  
 Paddle 117, $1,400, 
 in its place 

 9 
 accepted 

 10 
 200 accepted 

 11 
 lot.price $1,400, NX-7E52F8 leads: applied 

 12 
 
 CR-4 
 lot.price $1,400, saleroom, no outbid_ref: not applied 

 13 
 lock the lot; NX-7E52F8 leads at $1,400; commit 

 PERMANENT.  
 NX-7E52F8 
 accepted, $1,400 

 14 
 read the lot 

 15 
 $1,400; next figure $1,500 

 16 
 
 CR-5 
 refused: below_minimum, $1,500 is asked 

 17 
 lot.price $1,400, NX-7E52F8 leads: applied 

 18 
 paddle 117 leads at $1,400 

 PERMANENT.  
 Paddle 117, $1,400 

 19 
 lot.price $1,400, saleroom: applied 

 20 
 lock the lot; read $1,400; next 
 figure $1,500 

 21 
 rejected: below_minimum 

 22 
 200 rejected, below_minimum. 
 Correct 

 Exchange bidder 
 
 Northway Exchange 
 
 gateway-2 
 through the edge 
 
 engine 
 queue in redis not drawn 
 
 postgres 
 the permanent record 
 
 console 
 on the podium computer 

 Clerk 
 enters bids the auctioneer 
 takes 
 
 relay 
 sends events to the Exchange
```

## diagram-source/svg/C-P1.svg

[Open the file](output/diagram-source/svg/C-P1.svg) · drawing (SVG), 38 KB

```
Applicant 
 Baggs Square Auction Gallery, Utica, NY 
 
 Application 
 C-0412 
 
 Sheet title 
 A room bid and an Exchange bid for the same amount at the same moment 
 
 Sheet 
 C-P1 
 
 Status 
 PROPOSED 
 
 Release 
 Rostrum 4.7.0 (planned) 
 
 Date 
 June 26, 2026 
 
 Page 
 11 of 26 
 
 C-P1 
 A room bid and an Exchange bid for the same amount at the same moment 
 The two bids of lot 214 again. Each takes its turn at the lot, and the one procedure that both use applies paragraph 8 of the Terms. Whichever comes first, the same bidder leads. 
 
 Outcome 
 
 What the Gallery’s record holds 
 
 What the Exchange holds 
 
 What becomes of the bidder’s offer 
 
 Room preferred (next figure not called) 
 
 $1,400. Leader paddle 117. NX-7E52F8 accepted, displaced. 
 
 $1,400. Leader saleroom. NX-7E52F8 accepted, displaced at the same amount. 
 
 It is accepted, then loses its place to the room at the same figure. The bidder is told within 1,000 
 ms and may bid $1,500. 
 
 Next figure already called 
 
 $1,400. Leader NX-7E52F8. NX-7E52F8 accepted. 
 
 $1,400. Leader NX-7E52F8. NX-7E52F8 accepted. 
 
 It leads. A room bidder must bid $1,500 to displace it. 
 
 Room bid there first 
 
 $1,400. Leader paddle 117. NX-7E52F8 rejected: below_minimum. 
 
 $1,400. Leader saleroom. NX-7E52F8 rejected: below_minimum. 
 
 It is refused at once. The bidder may bid $1,500. 
 WHAT HAPPENS 
 
 Engine and console use one procedure, kept inside postgres: 
 lock the lot, read it, apply the Terms, write the bid, the lot and 
 the event, commit. The second to arrive waits a few 
 thousandths of a second and then sees what the first did. 
 GUARANTEED 

 One leader at every moment. (change 3) 
 
 At an equal amount the room bid is preferred until NEXT has 
 been pressed. Between two internet bids the first  
 received at 
 the edge  
 is preferred, even if the other was decided first. 
 These are the two limbs of paragraph 8. 
 
 The bid displaced is named in the same commit, and sent by 
 the relay within 1,000 ms while the line is up. (4) 
 WHAT THE CLERK MUST DO 
 
 The system cannot hear the auctioneer. When Mr. Hunt calls 
 the next figure over a blue bid, the clerk presses NEXT. 
 Paragraph 3 of the saleroom procedures now says that on a tie 
 the clerk need do nothing; that sentence has to change. 
 If NEXT is forgotten, the room keeps its preference. The 
 Exchange bidder is then told at once of being outbid, and may 
 go on. 
 ONLY HAPPENS TO BE SO 
 
 The Exchange may hear “outbid” (12) before “accepted” (8). 
 Both are true and neither undoes the other. 
 HOW LONG EACH PARTY WAITS 
 
 Exchange bid: as on A-P1. The room waits only for the lock, 
 never for the Exchange. 
 WHAT THIS WOULD HAVE MEANT FOR LOT 214 
 
 The same buyer, paddle 117, but the bidder would have known 
 by about 14:06:23.5 of being outbid, with some five seconds 
 left to bid $1,500. 
 CHANGES ON THIS SHEET 
 
 1 register. 3 one locked step, with the Terms in it. 4 ledger. 

 sd C-P1 

 par 
 
 [the two bids arrive together] 

 alt 
 
 [the Exchange bid reaches the lot first] 

 [the room bid reaches the lot first] 

 alt 
 
 [the auctioneer has not called $1,500: the room bid is preferred] 

 [he has called $1,500 over the blue line] 

 $1,300 is bid. Next figure $1,400 

 1 
 bids $1,400 

 2 
 NX-7E52F8, $1,400 

 3 
 enter it in the register 

 4 
 wake 

 5 
 takes $1,400 from paddle 117 

 6 
 ENTER, paddle 117, $1,400 

 7 
 lock the lot; NX-7E52F8 leads at $1,400; event 47; commit 

 PERMANENT.  
 NX-7E52F8 
 accepted, $1,400 

 8 
 200 accepted 

 9 
 blue line: $1,400. The figure beside ENTER stays at $1,400 until NEXT is 
 pressed 

 10 
 lock the lot (waiting its turn); paddle 117 leads at $1,400; event 48 names 
 NX-7E52F8 as displaced; commit 

 PERMANENT.  
 Paddle 117, $1,400. 
 NX-7E52F8 displaced 

 11 
 seq 47: $1,400, leader NX-7E52F8: applied 

 12 
 seq 48: $1,400, saleroom, outbid_ref NX-7E52F8: applied 

 13 
 outbid at $1,400; $1,500 is asked 

 14 
 “fifteen hundred?” 

 15 
 NEXT 

 16 
 next figure called on this lot; 
 commit 
 
 A room bid at $1,400 is now refused. The room must bid $1,500, and 
 NX-7E52F8 leads until it does. 

 17 
 lock the lot; paddle 117 leads at $1,400; event 47; commit 

 PERMANENT.  
 Paddle 117, $1,400 

 18 
 lock the lot; “rejected, below_minimum”; commit 

 19 
 200 rejected, below_minimum 

 20 
 refused; $1,500 is asked 

 Exchange bidder 
 
 Northway Exchange 
 
 gateway-2 
 through the edge 
 
 engine 
 woken through redis 
 
 postgres 
 the permanent record 
 
 console 
 on the podium computer 

 Clerk 
 enters bids, 
 presses NEXT 

 Auctioneer 
 
 relay 
 sends events to the 
 Exchange
```

## diagram-source/svg/D-D1.svg

[Open the file](output/diagram-source/svg/D-D1.svg) · drawing (SVG), 38 KB

```
Applicant 
 Baggs Square Auction Gallery, Utica, NY 
 
 Application 
 C-0412 
 
 Sheet title 
 Fair warning, hammer and result, with an Exchange bid in hand (lot 211) 
 
 Sheet 
 D-D1 
 
 Status 
 DEPLOYED 
 
 Release 
 Rostrum 4.6.1 
 
 Date 
 June 26, 2026 
 
 Page 
 14 of 26 
 
 D-D1 
 Fair warning, hammer and result, with an Exchange bid in hand (lot 211) 
 As it happened on June 11. Times on the left are on the office server’s clock; the console’s own figures (1.402 s fast, see R214-2) are in parentheses. The bid arrived 0.7 s before the hammer and was refused as too late. 
 
 Outcome 
 
 What the Gallery’s record holds 
 
 What the Exchange holds 
 
 What becomes of the bidder’s offer 
 
 As it happened 
 
 Sold, $2,250. Leader paddle 142. NX-7E4B90 refused (in the log only). 
 
 Sold, $2,250. Leader saleroom. NX-7E4B90 rejected: lot_closed. 
 
 A good bid, made in time, was refused.  
 The two records agree with each other, and both are 
 wrong under the Terms. 
 
 What should have been held 
 
 Sold, $2,500. Leader NX-7E4B90, accepted. 
 
 Sold, $2,500. Leader NX-7E4B90, accepted. 
 
 It should have bought the lot, on the bids received before the hammer. 
 
 Bid received after the hammer 
 
 Sold, $2,250. Leader paddle 142. The late bid refused (in the log only). 
 
 Sold, $2,250. Leader saleroom. The late bid rejected: lot_closed. 
 
 It is refused, rightly. It was made after the sale was complete. 
 WHAT HAPPENS 
 
 The bid was in time, within the bidder’s limit, and at the 
 figure asked. It waited 1.14 s for an answer about the limit, 
 and the hammer fell meanwhile. The engine then found the 
 lot sold. 
 WHO SHOULD HAVE HAD LOT 211 

 NX-7E4B90, at $2,500.  
 Internet bids are open until the 
 hammer (Terms, paragraph 7), are made when received 
 (9), and the lot goes to the highest bidder at the 
 hammer (10). W-5c07e1ab, at the same figure, came 
 second and yields to the first received (8). 
 The Exchange did not ask about this lot. We raise it because 
 the bidder was wrongly refused. 
 IF THE BID ARRIVES AFTER THE HAMMER 
 
 It finds the lot sold and is refused, lot_closed. That is right: 
 see NX-7E5331 on R214-2. 
 GUARANTEED 

 The hammer and the engine cannot both act on the lot at 
 the same instant: the first to lock it is done first. 
 ONLY HAPPENS TO BE SO 
 
 Whether a bid in time is decided before the hammer. It 
 depends on how quickly the limit comes back and on how 
 many bids are ahead. 
 HOW LONG EACH PARTY WAITS 
 
 The auctioneer waits for nothing, as he should. About 3 s 
 pass from fair warning to hammer; a limit enquiry may take 
 2.5 s. 
 DEPARTURES FROM THE RULES 

 CR-9 
 A bid in time is not decided on its merits (engine.js 
 54–59, 74). lot.closing is never sent (relay.js 
 26–31). lot.sold goes out with a bid in hand 
 (console.js 85–102). 
 
 CR-12 
 occurred_at is 1.4 s ahead of UTC (console.js 33). 
 EVIDENCE 
 
 Rehearsal log 14:04:08.502 to 09.665; console lines at 
 14:04:10.603 and 10.608. Trace: seq 27, NX-7E4B90. 

 sd D-D1 

 par 

 Lot 211 is open at $2,250. Leader: paddle 142 

 1 
 gives fair warning 

 2 
 FAIR WARNING 
 14:04:06.238 (07.640) 

 3 
 fair warning. The relay skips it: the Exchange is not told, and its bidders may go on 
 bidding 

 4 
 bids $2,500 
 08.462 

 5 
 NX-7E4B90, $2,500 
 08.502 

 6 
 received, 0.70 s before the hammer, and 
 queued 
 08.509 

 7 
 GET limit for 90-1187 
 
 W-5c07e1ab, a website bid of $2,500, arrives at 
 08.847 and waits in the queue behind it 
 09.201 (10.603) 

 8 
 hammer 

 9 
 
 CR-9 
 sell the lot to its leader. The console does not know that a bid is in 
 hand 

 PERMANENT.  
 Lot 211 sold to 
 paddle 142 at $2,250 
 09.206 (10.608) 

 10 
 
 CR-12 
 lot.sold $2,250, dated 10.608 by the podium clock 
 09.253 

 11 
 
 CR-9 
 seq 27: lot.sold, with no lot.closing before it 

 12 
 200, applied 

 13 
 SOLD, $2,250 
 09.647 

 14 
 limit $7,500, after 1,138 ms 
 09.650 

 15 
 lock the lot and read it 

 16 
 sold 
 09.652 

 17 
 
 CR-9 
 rejected: lot_closed 
 09.694 

 18 
 200 rejected: lot_closed 

 19 
 refused: the lot is closed 
 
 W-5c07e1ab is then refused in the 
 same way, at 09.660 
 
 2,500 ms 
 
 Exchange 2,500 ms 

 Exchange bidder 
 90-1187 
 
 Northway Exchange 
 
 gateway-2 
 through the edge 
 
 engine 
 one bid at a time 
 
 postgres 
 the permanent record 
 
 console 
 on the podium 
 computer 

 Clerk 

 Auctioneer 
 
 SOLD board 
 
 relay
```

## diagram-source/svg/D-P1.svg

[Open the file](output/diagram-source/svg/D-P1.svg) · drawing (SVG), 43 KB

```
Applicant 
 Baggs Square Auction Gallery, Utica, NY 
 
 Application 
 C-0412 
 
 Sheet title 
 Fair warning, hammer and result, with Exchange bids on their way 
 
 Sheet 
 D-P1 
 
 Status 
 PROPOSED 
 
 Release 
 Rostrum 4.7.0 (planned) 
 
 Date 
 June 26, 2026 
 
 Page 
 15 of 26 
 
 D-P1 
 Fair warning, hammer and result, with Exchange bids on their way 
 Lot 211 again, with three bids about the hammer: NX-1, received 10 ms before it; NX-2, sent before it but received 30 ms after; NX-3, sent before it and lost on the line. Times are from the hammer (H), all on the office server’s clock. 
 
 Outcome 
 
 What the Gallery’s record holds 
 
 What the Exchange holds 
 
 What becomes of the bidder’s offer 
 
 NX-1, received before the hammer 
 
 Sold, $2,500. Leader NX-1. NX-1 accepted. 
 
 Sold, $2,500. Leader NX-1. NX-1 accepted. 
 
 It was made in time, is decided on its merits, and buys the lot. (NX-7E4B90, also in time, was 
 refused on June 11.) 
 
 NX-2, received after the hammer 
 
 Sold, $2,500. Leader NX-1. NX-2 rejected: lot_closed. 
 
 Sold, $2,500. Leader NX-1. NX-2 rejected: lot_closed. 
 
 It was made after the sale was complete (Terms, 9). The bidder is told at once. 
 
 NX-3, never received 
 
 Sold, $2,500. Leader NX-1. NX-3 rejected: lot_closed. 
 
 Sold, $2,500. Leader NX-1. NX-3 rejected: lot_closed (by event). 
 
 It was never made, since it never arrived (Terms, 9). The bidder has a definite answer in about 1 s. 
 WHAT HAPPENS 
 
 The hammer fixes one moment, H. A bid received before H is 
 decided on its merits, even if the decision comes after it. A bid 
 received after H is refused. Nothing else matters: not when it 
 was sent, and not how long we took. 
 WHY 600 MS 
 
 A bid that reached the edge just before H is in the register within 
 500 ms even if one gateway is stuck (B-P1). So after 600 ms no 
 bid in time is still to come, unless both gateways have failed, 
 and the board can light inside the Gallery’s one second. The 
 room never waits for the Exchange. 
 WHY LOT.CLOSING AT THE HAMMER 
 
 The rule allows it at fair warning. A third of the last bids come 
 after fair warning, and the Terms keep the bidding open to the 
 hammer, so we choose the hammer. It leaves 0.6 s after H, once 
 the late decisions are made, because a lot.price sent after it 
 would open the intake again. 
 GUARANTEED 

 Every bid received before H and registered is decided before 
 the board lights. (changes 5, 6) 
 
 lot.sold is written only when each bid in in_flight has its final 
 disposition with the Exchange. 
 
 Once lit, the board is not changed by the system. 
 TWO LIMITS, STATED OPENLY 

 A bid in time, of $1,000 or more, from a bidder for whom the 
 Exchange has given no limit is refused 600 ms after H: 
 limit_unavailable. 
 
 If both gateways fail at once, a bid in time may not be 
 registered by H + 600 ms. It is refused, the internet desk is 
 alerted, and the auctioneer may reopen the lot (D-P2). 
 HOW LONG EACH PARTY WAITS 
 
 Board: 0.6 s. Exchange’s result: about 1 s; under 2.5 s if it takes 
 its full 1,000 ms over lot.closing. 
 IF THE PODIUM COMPUTER FAILS IN THOSE 600 MS 
 
 The relay completes the settlement by the same procedure. 
 CHANGES ON THIS SHEET 
 
 1 register. 2 limits. 3 one locked step. 4 ledger. 5 nested time 
 limits. 6 closing. 8 one clock. 

 sd D-P1 

 loop 
 
 [for every bid_ref in in_flight] 

 opt 
 
 [NX-3 is sent again, 2,500 ms after the first time] 

 1 
 gives fair warning 
 H − 3 s 

 2 
 FAIR WARNING. Room and website only: the Exchange stays open to the 
 hammer, as paragraph 7 promises 
 H − 0.01 s 

 3 
 NX-1, $2,500 

 4 
 enter NX-1: received H − 0.01 

 5 
 NX-2, $2,750: on its way 

 6 
 NX-3, $2,750: lost on the line 
 H 

 7 
 hammer 

 8 
 record the hammer at H, by the server’s clock; commit 
 H + 0.02 

 9 
 NX-1 was received before H: decided on its merits; leads at $2,500; event n; 
 commit 

 PERMANENT.  
 NX-1 accepted, 
 $2,500 
 H + 0.03 

 10 
 enter NX-2: received H + 0.03 

 11 
 seq n: lot.price, $2,500, NX-1 leads 

 12 
 NX-2 was received after H: “rejected, lot_closed”; commit 

 13 
 NX-1 accepted; NX-2 rejected: lot_closed 
 H + 0.60 

 14 
 decide any bid received before H and still undecided; fix the result; event n+1, 
 lot.closing; commit 

 PERMANENT.  
 Result of lot 211: 
 NX-1, $2,500 
 H + 0.62 

 15 
 SOLD, $2,500, internet 
 H + 0.65 

 16 
 seq n+1: lot.closing 

 17 
 200: intake closed; in_flight: NX-3 (median 120 ms, 1,000 ms at most) 

 18 
 read its decision. If it was never received, enter it as “rejected, lot_closed”. Event: 
 bid.disposition; commit 

 19 
 bid.disposition: NX-3 rejected, lot_closed 

 20 
 200 received 

 21 
 every bid listed is settled: lot sold; event lot.sold; commit 
 about H + 1 s 

 22 
 lot.sold, $2,500, NX-1 

 23 
 NX-1 bought; NX-2 and NX-3 too 
 late 

 24 
 NX-3: already in the register 

 25 
 200 rejected: lot_closed, the 
 same answer 
 
 settling time, 600 ms 
 
 board within 1,000 ms 
 
 result within 5,000 ms of the hammer 

 Exchange bidders 
 
 Northway Exchange 
 
 gateway-1 
 through the edge 
 
 engine 
 woken through redis 
 
 postgres 
 the permanent record 
 
 console 
 on the podium 
 computer 

 Clerk 

 Auctioneer 
 
 SOLD board 
 
 relay
```

## diagram-source/svg/D-P2.svg

[Open the file](output/diagram-source/svg/D-P2.svg) · drawing (SVG), 36 KB

```
Applicant 
 Baggs Square Auction Gallery, Utica, NY 
 
 Application 
 C-0412 
 
 Sheet title 
 The closing interrupted: list of bids in flight lost, line down, lot reopened 
 
 Sheet 
 D-P2 
 
 Status 
 PROPOSED 
 
 Release 
 Rostrum 4.7.0 (planned) 
 
 Date 
 June 26, 2026 
 
 Page 
 16 of 26 
 
 D-P2 
 The closing interrupted: list of bids in flight lost, line down, lot reopened 
 What follows D-P1 when the answer to lot.closing is lost, when there is no line to the Exchange at all, and when the auctioneer reopens a lot he has sold. Times are from the hammer (H). 
 
 Outcome 
 
 What the Gallery’s record holds 
 
 What the Exchange holds 
 
 What becomes of the bidder’s offer 
 
 List lost, then asked for again 
 
 Sold to the leader at H. Every bid_ref in the register has its disposition. 
 
 The same, about 2 s later than usual and within 5,000 ms. 
 
 As on D-P1. Nothing changes but the wait. 
 
 Line down 
 
 Sold to the leader at H, at the amount then bid. 
 
 “Awaiting result” until the line returns; then the same as the Gallery’s record. 
 
 A bid already accepted stands and may buy. A bid that never arrived was never made, and is 
 refused when the line returns. 
 
 Reopened 
 
 Open, at the same amount and leader. The earlier dispositions stand. 
 
 Open, the same amount, leader and leader_ref. 
 
 The leading bid still leads and may be displaced. A bid refused as too late stays refused; the 
 bidder may bid again under a new reference. 
 THE LOST LIST 
 
 The Exchange gives the list of bids in flight only once for 
 each seq. Sending the same event again brings back 
 “ignored” and no list. The relay reads that answer and asks 
 again under the next number. It does the same for a 
 bid.disposition that comes back “ignored” (E-P2). 
 THE LINE DOWN 
 
 The room sells on, as paragraph 7 of the procedures 
 requires. The result is final in the Gallery. It reaches the 
 Exchange when the line does, so CR-4 and CR-10 cannot be 
 met in time for as long as the line is down. Nothing is lost 
 and nothing is sent out of order. 
 Bids that the Exchange sent and we never received are 
 refused, lot_closed, when the line returns. Those that we did 
 receive keep the answer in the register. 
 REOPENING 
 
 Only the auctioneer may do it (procedures, paragraph 2), with 
 a REOPEN key on the console. The Exchange accepts 
 lot.reopened for 60 s after lot.sold. The key works for 50 s, 
 then the sale stands. Release 4.6.1 has no such key and no 
 such event. 
 GUARANTEED 

 Every bid listed in flight gets a final answer before lot.sold, 
 however often the closing is interrupted. (change 6) 
 
 The board is never held up by the line. 
 ONLY HAPPENS TO BE SO 
 
 That the answer to lot.closing arrives first time. Nothing 
 depends on it. 
 HOW LONG EACH PARTY WAITS 
 
 Relay 1,500 ms for each answer, then 500 ms, 1,000 ms, and 
 2,000 ms from then on, without end (E-P1). 
 CHANGES ON THIS SHEET 
 
 4 ledger. 6 closing. 7 reopening. 

 sd D-P2 

 alt 
 
 [the answer to lot.closing is lost, or the relay restarts before it has kept the list] 

 [the line to the Exchange is down when the hammer falls] 

 loop 
 
 [until the Exchange answers 200; the sale goes on meanwhile] 

 opt 
 
 [the auctioneer himself reopens the lot, within 50 s of lot.sold being written] 

 H + 0.65 s 

 1 
 lot.closing, seq n 

 2 
 200, with the list of bids in flight 

 runs out 
 H + 2.65 

 3 
 lot.closing, seq n, again 

 4 
 200 {"ignored": n}. No list: the Exchange 
 already has seq n 

 5 
 write a fresh lot.closing, seq n+1; commit 
 H + 2.75 

 6 
 lot.closing, seq n+1 

 7 
 200, with the list of bids in flight 

 ref 
 D-P1, messages 18 to 22: settle each bid listed, then lot.sold, by about H + 4 s at the latest 
 H 

 8 
 hammer 

 9 
 settle and fix the result from the Gallery’s own record; commit 

 PERMANENT.  
 The lot is sold to its 
 leader 
 H + 0.62 

 10 
 SOLD, within one second as always 

 11 
 lot.closing, seq n 

 12 
 awaiting result (its own timer, 5,000 
 ms) 
 
 The line returns. Events go out in order from the first 
 one not answered: D-P1 from lot.closing on. 

 13 
 lot.closing; bid.disposition for each bid listed; lot.sold 

 14 
 REOPEN 

 15 
 lock the lot; open again in the same state; event lot.reopened; commit 

 PERMANENT.  
 Lot open again; 
 same leader, same amount 

 16 
 OPEN 

 17 
 lot.reopened: amount, next figure, 
 leader, leader_ref 

 18 
 200 received 

 19 
 bidding has resumed 
 
 1,500 ms 

 Exchange bidders 
 
 Northway Exchange 
 
 relay 
 the process that sends events 
 
 postgres 
 the permanent record 
 
 console 
 on the podium computer 

 Auctioneer 
 
 SOLD board
```

## diagram-source/svg/E-D1.svg

[Open the file](output/diagram-source/svg/E-D1.svg) · drawing (SVG), 35 KB

```
Applicant 
 Baggs Square Auction Gallery, Utica, NY 
 
 Application 
 C-0412 
 
 Sheet title 
 The event feed is interrupted: the Exchange does not answer 
 
 Sheet 
 E-D1 
 
 Status 
 DEPLOYED 
 
 Release 
 Rostrum 4.6.1 
 
 Date 
 June 26, 2026 
 
 Page 
 17 of 26 
 
 E-D1 
 The event feed is interrupted: the Exchange does not answer 
 Worked out from the code; the Exchange answered every event on June 11. The example takes lot 208: at $600 NX-7E42A9 leads, then a website bid of $650 displaces it, and the Exchange does not answer for some seconds. Times are from the first attempt. 
 
 Outcome 
 
 What the Gallery’s record holds 
 
 What the Exchange holds 
 
 What becomes of the bidder’s offer 
 
 From 6.0 s until the snapshot 
 
 $700. Leader the room. NX-7E42A9 accepted, displaced. 
 
 $600. Leader NX-7E42A9. NX-7E42A9 accepted. Seq 11 held. 
 
 It no longer leads, and the bidder is shown that it does. 
 
 After the snapshot 
 
 $700. Leader the room. NX-7E42A9 accepted, displaced. 
 
 Lot as last applied, $600, NX-7E42A9; sale “unsynchronized”. NX-7E42A9 accepted. 
 
 The bidder can neither bid nor learn the true position until an operator intervenes. The lot may be 
 sold meanwhile. 
 
 Exchange had in fact received it; only its answer was lost 
 
 $650, then $700. NX-7E42A9 displaced. 
 
 The same. NX-7E42A9 displaced. 
 
 Displaced, and the bidder was told. 
 WHAT HAPPENS 
 
 The relay tries three times over 6 seconds and then drops the 
 event. The next event leaves a gap. The Exchange asks for the 
 whole position, as it should, but our answer does not say 
 which event it is up to date with. The Exchange cannot use it 
 and suspends the sale. 
 GUARANTEED 

 Room bidding and the hammer go on. They do not depend 
 on the line. 
 
 If an attempt did reach the Exchange and only its answer 
 was lost, the repeat is ignored and answered 200. No harm 
 is done. 
 ONLY HAPPENS TO BE SO 
 
 That June 11 went without this. An interruption of more than 
 6 s during a lot loses at least one event; a longer one loses an 
 event every 6 s. 
 HOW LONG EACH PARTY WAITS 
 
 Relay: 1,500 ms for each answer; 500 ms, then 1,000 ms 
 between attempts; 6,000 ms in all. The Exchange sets no limit 
 for the snapshot in the Guide or the reference. 
 DEPARTURES FROM THE RULES 

 CR-7 
 The event is abandoned after three attempts (relay.js 
 15, 62–78). 
 
 CR-4 
 The Exchange is not told that NX-7E42A9 was 
 displaced. 
 
 CR-6 
 Its number is used up and never delivered, which the 
 Exchange sees as a number skipped. 
 
 CR-8 
 The snapshot has no as_of_seq (gateway.js 
 159–178). 
 
 CR-10 
 A lot.sold waiting behind a failing event is late, or is 
 itself abandoned. 

 sd E-D1 

 par 
 
 [while the relay was trying] 

 1 
 website bid leads at $650; commit 

 PERMANENT.  
 $650, website 
 bidder W-2031 

 2 
 lot.price $650, displaces NX-7E42A9 

 3 
 lot.price $650 
 0.0 s 

 4 
 seq 10: $650, outbid_ref NX-7E42A9 

 runs out 
 
 waits 500 ms 
 2.0 

 5 
 seq 10, second attempt 

 runs out 
 
 waits 1,000 ms 
 4.5 

 6 
 seq 10, third attempt 

 runs out 
 6.0 

 CR-7 
 
 CR-4 
 Gives up. Seq 10 is 
 never sent again 

 7 
 room bid: lot.price $700 

 8 
 
 CR-10 
 lot.price $700. It waits behind seq 10, up to 6 s 
 after 6.0 

 9 
 
 CR-6 
 seq 11: $700, saleroom 

 10 
 200 received. Held: seq 10 is missing 

 11 
 GET snapshot of the sale 

 12 
 read all lots 

 13 
 lots 

 14 
 
 CR-8 
 every lot as it now stands, but no as_of_seq. A lot with no bid is shown with 
 leader “saleroom” 
 
 The snapshot cannot be placed in the feed. The sale is 
 marked “unsynchronized” 

 15 
 bidding on this sale is suspended 
 until an operator steps in 
 
 1,500 ms 
 
 1,500 ms 
 
 1,500 ms 

 Exchange bidder 
 
 Northway Exchange 
 
 gateway-1 
 through the edge 
 
 postgres 
 the permanent record 
 
 engine 
 decides internet bids 
 
 console 
 on the podium computer 
 
 redis 
 passes messages on, keeps none 
 
 relay 
 list of waiting events and last seq: 
 in memory
```

## diagram-source/svg/E-D2.svg

[Open the file](output/diagram-source/svg/E-D2.svg) · drawing (SVG), 34 KB

```
Applicant 
 Baggs Square Auction Gallery, Utica, NY 
 
 Application 
 C-0412 
 
 Sheet title 
 The event feed is interrupted: the relay restarts (lots 216 and 217) 
 
 Sheet 
 E-D2 
 
 Status 
 DEPLOYED 
 
 Release 
 Rostrum 4.6.1 
 
 Date 
 June 26, 2026 
 
 Page 
 18 of 26 
 
 E-D2 
 The event feed is interrupted: the relay restarts (lots 216 and 217) 
 As it happened on June 11. The relay stopped some time after 14:07:28.65 and was running again at 14:07:37.93; the log does not show why it stopped. Times are on the office server’s clock, with the console’s own figures in parentheses. 
 
 Outcome 
 
 What the Gallery’s record holds 
 
 What the Exchange holds 
 
 What becomes of the bidder’s offer 
 
 Lot 216 
 
 Sold, $400. Leader website bidder W-2017. NX-7E570C refused (in the log only). 
 
 $325. Leader saleroom. Still open. NX-7E570C rejected: below_minimum. 
 
 It is refused, rightly, since $375 was already bid. But the bidder was asked for $350 by an 
 Exchange that did not know, and would be asked for it again. 
 
 Lot 217 
 
 Sold, $100. Leader website bidder W-2044. No Exchange bids. 
 
 Not opened. 
 
 No Exchange bidder could bid on it. 
 WHAT HAPPENS 
 
 Events published while the relay was down are gone. When it 
 came back it began to count again from 1. The Exchange had 
 already reached 57, so it ignored everything that followed, and 
 said so each time. The relay took “200” for success. Nobody 
 at the Gallery could see that the feed was dead. 
 WHY IT DOES NOT HEAL 
 
 A gap would make the Exchange ask for a snapshot. Here 
 there is no gap, only old numbers. Had the sale gone on, seq 
 58 would have been taken as the event after 57, though 59 
 other changes lay between the two. 
 GUARANTEED 
 
 Nothing in the feed survives a restart. The sale itself goes on, 
 correctly, in the permanent record. 
 ONLY HAPPENS TO BE SO 
 
 That the relay restarted between bids and not at a hammer. 
 HOW LONG EACH PARTY WAITS 
 
 The Exchange waits for no event: it has no timer on silence, 
 except “awaiting result”, 5,000 ms from a hammer of which it 
 has heard. 
 DEPARTURES FROM THE RULES 

 CR-6 
 Seq starts again at 1 after a restart (relay.js 33, 39). 
 Numbers 1 to 6 were each used for two events. 
 
 CR-7 
 Two events lost; six more sent but not taken in. No 
 one was warned (relay.js 58–59, 94–98). 
 
 CR-10 
 The results of lots 216 and 217 were sent in time, but 
 under numbers the Exchange ignores. 
 EVIDENCE 
 
 Log 14:07:28.648 (seq 57 sent), 37.930 (start seq=0), 49.614 
 (seq 1). Trace: the last six lines, “ignored: seq at or below 
 held”. 

 sd E-D2 

 loop 
 
 [every later event: lot 216 sold (seq 2); lot 217 opened, $90, $100, sold (seq 3 to 6)] 

 14:07:28.600 

 1 
 seq 57: lot 216, $325, saleroom 

 2 
 200, applied 
 
 lot 216: $325; $350 is asked 
 33.426 

 3 
 website bid leads at $350; commit 

 PERMANENT.  
 $350 

 4 
 lot.price $350 
 33.429 

 5 
 
 CR-7 
 no one is listening; redis keeps nothing 
 36.097 (37.499) 

 6 
 paddle 119 leads at $375; commit 

 PERMANENT.  
 $375 

 7 
 lot.price $375 

 8 
 
 CR-7 
 lost in the same way 
 37.930 

 CR-6 
 starts with seq = 0 

 9 
 bids $350, as asked 
 43.215 

 10 
 NX-7E570C, $350 
 43.31 

 11 
 200 rejected, below_minimum: $400 is asked in the 
 room 

 12 
 refused; invited to bid $350 again 
 49.524 

 13 
 website bid leads at $400: lot.price 

 14 
 lot.price $400 
 49.566 

 15 
 
 CR-6 
 seq 1: lot 216, $400. The Exchange had a different seq 1 at 14:01:02 

 16 
 
 CR-7 
 200 {"ignored": 1}. The relay does not read it, and logs “sent” 
 to 14:08:33.4 

 17 
 
 CR-7 
 
 CR-10 
 seq 2 to 6 

 18 
 200, ignored 
 
 lot 216: $325, still open. Lot 217: never opened 

 Exchange bidder 
 71-0093 
 
 Northway Exchange 
 
 gateway-1 
 through the edge 
 
 postgres 
 the permanent record 
 
 engine 
 decides internet bids 
 
 console 
 on the podium computer 
 
 redis 
 passes messages on, keeps none 
 
 relay 
 last seq: in memory
```

## diagram-source/svg/E-P1.svg

[Open the file](output/diagram-source/svg/E-P1.svg) · drawing (SVG), 34 KB

```
Applicant 
 Baggs Square Auction Gallery, Utica, NY 
 
 Application 
 C-0412 
 
 Sheet title 
 The event feed is interrupted: the Exchange does not answer 
 
 Sheet 
 E-P1 
 
 Status 
 PROPOSED 
 
 Release 
 Rostrum 4.7.0 (planned) 
 
 Date 
 June 26, 2026 
 
 Page 
 19 of 26 
 
 E-P1 
 The event feed is interrupted: the Exchange does not answer 
 The case of E-D1 again. Each event is kept in the ledger, in the permanent record, until the Exchange has answered 200 for it. Times are from the first attempt. 
 
 Outcome 
 
 What the Gallery’s record holds 
 
 What the Exchange holds 
 
 What becomes of the bidder’s offer 
 
 While the line is down 
 
 $700. Leader the room. NX-7E42A9 accepted, displaced. Events 10 and 11 waiting. 
 
 $600. Leader NX-7E42A9. NX-7E42A9 accepted. 
 
 It no longer leads, and the bidder cannot yet be told. Mr. Hunt asks the Exchange to tell its bidders 
 that bidding is suspended. 
 
 Line restored 
 
 $700. Leader the room. NX-7E42A9 accepted, displaced. 
 
 $700. Leader saleroom. NX-7E42A9 accepted, displaced. 
 
 The bidder learns in order: outbid at $650, then $700 bid. If the lot is still open, the bidder may bid 
 again. 
 WHAT HAPPENS 
 
 An event cannot be lost, because it is written in the same 
 commit as the change it reports. The relay sends the oldest 
 undelivered event and goes to the next only when that one is 
 answered 200. It never gives up. 
 GUARANTEED 

 No event is abandoned, and none is sent out of order. 
 (change 4) 
 
 Seq has no gap: the number is taken in the commit itself, so 
 a change that fails uses up no number. 
 
 The Exchange’s position is a true earlier position of the 
 sale, never a wrong one. 
 
 The room does not wait for the line. 
 ONLY HAPPENS TO BE SO 
 
 How soon the Exchange hears. While the line is up it is about 
 0.1 s. 
 HOW LONG EACH PARTY WAITS 
 
 Relay 1,500 ms for each answer. Between attempts 500 ms, 
 1,000 ms, then 2,000 ms each time. 
 NOT IN THE GALLERY’S HANDS 
 
 While the line is down, CR-4’s 1,000 ms and CR-10’s 5,000 ms 
 cannot be met. After it returns, each minute of outage takes 
 about a second to clear: a lot is some eight events, at 0.1 s 
 each. 
 CHANGES ON THIS SHEET 
 
 4 ledger. The alert to the internet desk is part of it. 

 sd E-P1 

 par 
 
 [the room goes on] 

 loop 
 
 [every 2,000 ms, without end, until the answer is 200] 

 alt 
 
 [the line returns and the Exchange had not had seq 10] 

 [the Exchange had taken it in, and only its answer was lost] 

 1 
 website bid leads at $650; event seq 10 names NX-7E42A9 as displaced; 
 one commit 

 PERMANENT.  
 $650, and event 10 

 2 
 read the first event not yet delivered 

 3 
 seq 10 
 0.0 s 

 4 
 seq 10: $650, outbid_ref 
 NX-7E42A9 

 runs out 
 
 waits 500 ms 
 2.0 

 5 
 seq 10, second attempt 
 
 1,500 ms run out; waits 1,000 ms 
 4.5 

 6 
 seq 10, third attempt 
 6.0 

 7 
 alert: the Exchange has not answered for 6 s 

 8 
 the line is down 
 
 Announces that internet bidding is 
 suspended, and sells on (procedures, 7) 

 9 
 room bid leads at $700; event seq 11; commit 

 PERMANENT.  
 $700, and event 11, 
 waiting its turn 

 10 
 seq 10 

 11 
 seq 10: $650, outbid_ref 
 NX-7E42A9 

 12 
 200 {"received": 10}: applied 

 13 
 seq 10 again 

 14 
 200 {"ignored": 10}: it has it already 

 15 
 outbid at $650 

 16 
 seq 10 delivered 

 17 
 seq 11: $700, saleroom, and so on, 
 in order, about 0.1 s each 

 18 
 200 {"received": 11}: applied 
 
 1,500 ms 

 Exchange bidder 
 
 Northway Exchange 
 
 relay 
 keeps nothing in memory that 
 matters 
 
 postgres 
 the permanent record, with the 
 ledger of events 
 
 engine 
 decides internet bids 
 
 console 
 on the podium computer 

 Internet desk 
 Mr. Wood 

 Auctioneer
```

## diagram-source/svg/E-P2.svg

[Open the file](output/diagram-source/svg/E-P2.svg) · drawing (SVG), 34 KB

```
Applicant 
 Baggs Square Auction Gallery, Utica, NY 
 
 Application 
 C-0412 
 
 Sheet title 
 The event feed is interrupted: the relay restarts; the Exchange asks for a snapshot 
 
 Sheet 
 E-P2 
 
 Status 
 PROPOSED 
 
 Release 
 Rostrum 4.7.0 (planned) 
 
 Date 
 June 26, 2026 
 
 Page 
 20 of 26 
 
 E-P2 
 The event feed is interrupted: the relay restarts; the Exchange asks for a snapshot 
 The events of lot 216 again (E-D2), with the relay stopping after seq 57, followed by a request for a snapshot, which the Exchange may make at any time. 
 
 Outcome 
 
 What the Gallery’s record holds 
 
 What the Exchange holds 
 
 What becomes of the bidder’s offer 
 
 After the restart 
 
 $375. Leader paddle 119. Events 58 and 59 delivered. 
 
 $375. Leader saleroom. Next figure $400. 
 
 An Exchange bidder is asked for $400, the true figure. NX-7E570C would not have been invited at 
 $350. 
 
 After the snapshot 
 
 The lots as at seq 63. 
 
 The same, as at seq 63; later events then apply one by one. 
 
 No offer changes. Each bid_ref keeps the disposition it had. 
 WHAT HAPPENS 
 
 The relay can stop and start at any moment. Its place in the 
 feed is in the permanent record, so it goes on from the first 
 event that has not been answered. An event answered just 
 before the stop, but not yet ticked off, is sent once more and 
 ignored. 
 GUARANTEED 

 Seq runs from 1 to the last event of the sale, whatever is 
 restarted. (change 4) 
 
 Order of seq is the order of the commits: each commit 
 takes its number while it holds the counter. 
 
 The snapshot and its as_of_seq are one reading of the 
 record, so it holds every event up to that number and none 
 after. (9) 
 THE SMALL PRINT OF A SNAPSHOT 
 
 A snapshot carries lots, not answers to bids. If the Exchange 
 passes over a bid.disposition or a lot.closing because it is 
 below as_of_seq, the answer or the list of bids in flight would 
 be lost. The relay reads “ignored” and sends the content again 
 under a new number. Repeating a disposition does no harm: it 
 is the same one. 
 OTHER RESTARTS 
 
 Engine:  
 undecided bids are in the register; it takes them up 
 again, and after 1,800 ms the gateway does so (B-P2).  
 Redis: 
 only wake-up calls are lost; relay and gateways look for 
 themselves every 250 ms.  
 Gateway:  
 the edge goes to the 
 other one. 
 ONLY HAPPENS TO BE SO 
 
 How long a restart takes: 4.5 s or more on June 11. CR-4’s 
 1,000 ms is missed for an event that falls in it. 
 HOW LONG EACH PARTY WAITS 
 
 As on E-P1. The snapshot is one short reading. 
 CHANGES ON THIS SHEET 
 
 4 ledger. 9 snapshot. 

 sd E-P2 

 loop 
 
 [58, then 59] 

 opt 
 
 [the Exchange, or its operator, asks for the whole position] 

 opt 
 
 [the event ignored was a lot.closing or a bid.disposition, which a snapshot does not carry] 

 1 
 seq 57: lot 216, $325, saleroom 

 2 
 200 received 

 3 
 seq 57 delivered 

 4 
 website bid leads at $350; event 58; commit 

 PERMANENT.  
 $350, and event 58 

 5 
 paddle 119 leads at $375; event 59; commit 

 PERMANENT.  
 $375, and event 59 

 6 
 on starting: which is the first event not 
 yet delivered? 

 7 
 seq 58 

 8 
 lot 216: $350; then $375 

 9 
 200 received 

 10 
 delivered 

 11 
 $375 is bid; $400 is asked 

 12 
 GET snapshot 

 13 
 in a single reading: the last seq, and every lot 

 14 
 last seq 63, and the lots as event 63 left them 

 15 
 snapshot, as_of_seq 63; leader “none” where no bid stands 
 
 Sets every lot, and counts 63 as its highest seq 

 16 
 seq 62, which was on its way when the snapshot was read 

 17 
 200 {"ignored": 62}: its effect is in the snapshot already 

 18 
 write it again under the next number; 
 commit 

 19 
 the same content, as a new event 

 20 
 200 received 

 Exchange bidder 
 71-0093 
 
 Northway Exchange 
 
 gateway-1 
 through the edge 
 
 console 
 on the podium computer 
 
 engine 
 decides internet bids 
 
 postgres 
 the permanent record, with the 
 ledger of events 
 
 relay 
 keeps nothing in memory that 
 matters
```

## diagram-source/svg/F-D1.svg

[Open the file](output/diagram-source/svg/F-D1.svg) · drawing (SVG), 36 KB

```
Applicant 
 Baggs Square Auction Gallery, Utica, NY 
 
 Application 
 C-0412 
 
 Sheet title 
 (i) A bidder withdraws the leading bid before the hammer 
 
 Sheet 
 F-D1 
 
 Status 
 DEPLOYED 
 
 Release 
 Rostrum 4.6.1 
 
 Date 
 June 26, 2026 
 
 Page 
 21 of 26 
 
 F-D1 
 (i) A bidder withdraws the leading bid before the hammer 
 Worked out from the code; there was no withdrawal on June 11. The system has one UNDO key for a withdrawal and for a mistake, and it acts on the last bid entered, whichever that is. The three cases below differ only in what else has been bid. Example: opened at $600; NX-a bids $700; paddle 125 bids $750 and then calls out that 
 he withdraws. 
 
 Outcome 
 
 What the Gallery’s record holds 
 
 What the Exchange holds 
 
 What becomes of the bidder’s offer 
 
 1. Earlier bid put back 
 
 $700. Leader NX-a. NX-a accepted. 
 
 $750. Leader saleroom. NX-a accepted, outbid. 
 
 It was outbid and the bidder was free; it is made to lead again, without the bidder knowing. 
 
 2. Internet bid struck out 
 
 $750. Leader paddle 125. NX-b accepted, then void. NX-a accepted. 
 
 $800. Leader NX-b. NX-b accepted. 
 
 NX-b’s bidder is shown as leading and is out. If the lot is sold to paddle 125, the Exchange marks 
 it “disputed”. 
 
 3. The only bid 
 
 $750. Leader paddle 125, though the bid is struck out. 
 
 $750. Leader saleroom. 
 
 No Exchange offer is involved. The withdrawn bid buys the lot. 
 WHAT HAPPENS 
 
 1. The earlier bid is put back in the lead. The Exchange is not 
 effectively told. 
 2. The wrong bid is struck out: a good Exchange bid goes, and 
 the withdrawn one leads again. 
 3. The bid is struck out but the lot is not put back, and the 
 withdrawn bid buys it. 
 THE EARLIER BID SHOULD NOT COME BACK 
 
 We understand the law of New York to be that a bidder may 
 retract until the hammer, and that a retraction  
 does not revive 
 any earlier bid  
 (Uniform Commercial Code, section 2-328(3)). 
 If so, case 1 wrongly binds the bidder behind NX-a. The 
 Gallery’s Terms are silent. We should be glad of Ms. 
 Guzman’s view; F-P1 is drawn on this footing. 
 GUARANTEED 
 
 UNDO is refused once the lot is sold (console.js 111), unless 
 the hammer falls in the instant between that check and the 
 write. 
 ONLY HAPPENS TO BE SO 
 
 That UNDO removes the bid the clerk means. It is right only if 
 nothing has arrived since. 
 HOW LONG EACH PARTY WAITS 
 
 There is no time limit. An Exchange or website bidder has no 
 way of withdrawing through the system. 
 DEPARTURES FROM THE RULES 

 CR-11 
 Never reported by lot.correction (console.js 
 131–138). 
 
 CR-7 
 In case 3 nothing is sent at all (console.js 112–123). 
 
 CR-4 
 In case 2 NX-b was answered “accepted”, is then void 
 in the record, and the Exchange is not told that it no 
 longer leads. 
 
 CR-5 
 UNDO writes the lot without holding it; a bid arriving 
 in between can be overwritten. 

 sd F-D1 

 alt 
 
 [1. nothing has been bid since, and there is an earlier bid] 

 [2. an internet bid has come in over it before the clerk presses UNDO] 

 [3. it is the only bid on the lot] 

 1 
 “I withdraw” 

 2 
 allows it 

 3 
 UNDO 

 4 
 
 CR-5 
 strike out the last bid, $750; put back the one before: NX-a leads at 
 $700 

 PERMANENT.  
 $700, NX-a leads 
 again, though outbid 

 5 
 
 CR-11 
 lot.price $700, NX-a leads 

 6 
 200. Not applied: the amount is 
 not higher 
 
 still $750, saleroom leads 

 7 
 bids $800 

 8 
 NX-b leads at $800; commit 

 PERMANENT.  
 NX-b accepted, 
 $800 

 9 
 lot.price $800, NX-b leads: applied 

 10 
 UNDO, meaning the $750 

 11 
 
 CR-4 
 strike out the last bid: that is NX-b. Put back $750, the withdrawn bid 

 PERMANENT.  
 NX-b struck out; 
 paddle 125 leads at $750 

 12 
 
 CR-11 
 lot.price $750, saleroom: not applied. NX-b is still shown as leading 

 13 
 UNDO 

 14 
 strike out the last bid, $750; 
 commit 

 PERMANENT.  
 The bid is struck 
 out, but the lot still names paddle 
 125 as leader 

 15 
 refused: nothing to undo 

 CR-11 
 
 CR-7 
 No event is sent. At the hammer the lot is sold to 
 paddle 125 at $750, on a bid that he withdrew. 

 Exchange bidders 
 
 Northway Exchange 
 
 relay 
 sends events to the 
 Exchange 
 
 engine 
 
 postgres 
 the permanent record 
 
 console 
 on the podium 
 computer 

 Clerk 

 Auctioneer 

 Paddle 125 
 in the room
```

## diagram-source/svg/F-D2.svg

[Open the file](output/diagram-source/svg/F-D2.svg) · drawing (SVG), 36 KB

```
Applicant 
 Baggs Square Auction Gallery, Utica, NY 
 
 Application 
 C-0412 
 
 Sheet title 
 (ii) The clerk has entered a bid that was never made (lot 212) 
 
 Sheet 
 F-D2 
 
 Status 
 DEPLOYED 
 
 Release 
 Rostrum 4.6.1 
 
 Date 
 June 26, 2026 
 
 Page 
 22 of 26 
 
 F-D2 
 (ii) The clerk has entered a bid that was never made (lot 212) 
 As it happened on June 11: $850 was entered for paddle 125 when $750 was asked, and was undone 3.4 s later. Times are on the office server’s clock, with the console’s own figures in parentheses. Withdrawal, case (i), is on F-D1. 
 
 Outcome 
 
 What the Gallery’s record holds 
 
 What the Exchange holds 
 
 What becomes of the bidder’s offer 
 
 After the false bid 
 
 $850. Leader paddle 125. NX-7E4D06 accepted. 
 
 $850. Leader saleroom. NX-7E4D06 accepted. 
 
 It is displaced by a bid that nobody made. 
 
 After UNDO 
 
 $700. Leader NX-7E4D06. NX-7E4D06 accepted. 
 
 $850. Leader saleroom. NX-7E4D06 accepted. 
 
 It leads again and could buy the lot, and its bidder does not know. 
 
 At the hammer 
 
 Sold, $850. Leader paddle 125. NX-7E4D06 accepted, displaced. 
 
 Sold, $850. Leader saleroom. NX-7E4D06 accepted. 
 
 It was outbid in the end by true bids of $750, $800 and $850, of which its bidder saw none as it 
 was made. 
 WHAT HAPPENS 
 
 UNDO puts the lot back correctly in the Gallery’s record. The 
 Exchange is told with an ordinary lot.price at a lower figure, 
 and by its own rules an ordinary price may only rise. So it 
 keeps the false $850. 
 WHAT IT DID TO EXCHANGE BIDDERS 

 From 14:04:34.8 to 14:04:50.4, 15.6 s, they were shown 
 $850 and asked for $900. For the last 12 s of that the 
 room was really at $700 to $800. No Exchange bidder 
 could have made a good bid at the true figure. 
 NX-7E4D06 was leading again for 3.5 s from 14:04:38.1, and 
 its bidder was not told. 
 GUARANTEED 
 
 UNDO works only while the lot is open. After the hammer the 
 record stands. 
 ONLY HAPPENS TO BE SO 
 
 That the lot ended at $850, the same figure as the mistake. 
 Had it sold at $800, the Exchange bidders would have been 
 kept out to the end. 
 HOW LONG EACH PARTY WAITS 
 
 No time limit on UNDO. Three to four seconds here. 
 DEPARTURES FROM THE RULES 

 CR-11 
 The change is reported as lot.price, not 
 lot.correction, and with no reason (console.js 
 131–138; relay.js 26–31). 
 
 CR-7 
 Changes in the lot that the Exchange never came to 
 hold. 
 
 CR-4 
 NX-7E4D06’s displacement was never named. 
 EVIDENCE 
 
 Log: “undo lot=212 off=850.00 back_to=700.00” at 
 14:04:39.520 on the console’s clock. Trace: seq 31 to 36; 32 
 to 35 “not applied: amount not higher”. 

 sd F-D2 

 $700 is bid. Leader: NX-7E4D06. Next figure $750 
 14:04:34.740 (36.142) 

 1 
 ENTER, paddle 125, $850 (asked: $750) 

 2 
 write the bid; paddle 125 leads at $850 

 PERMANENT.  
 $850, a bid that was 
 never made 

 3 
 lot.price $850, floor 
 34.797 

 4 
 
 CR-4 
 seq 31: $850, saleroom; no 
 outbid_ref 

 5 
 200, applied 

 6 
 $850 bid; $900 asked 
 38.118 (39.520) 

 7 
 UNDO 

 8 
 strike out the last bid; put back the one before it: $700, NX-7E4D06 leads 
 again 

 PERMANENT.  
 $700, NX-7E4D06 
 leads again 

 9 
 
 CR-11 
 lot.price $700, NX-7E4D06. Not a correction 
 38.167 

 10 
 
 CR-11 
 seq 32: lot.price $700, 
 NX-7E4D06 leads 

 11 
 200. Not applied: the amount is not 
 higher 
 
 still $850, saleroom leads 
 41.653 (43.055) 

 12 
 ENTER, paddle 125, $750 

 13 
 paddle 125 leads at $750 

 PERMANENT.  
 $750, paddle 125 
 41.708 

 14 
 
 CR-7 
 seq 33: $750. Not applied 
 46.224 

 15 
 $800, through gateway and engine (A-D1) 
 46.271 

 16 
 
 CR-7 
 seq 34: $800. Not applied 
 50.315 (51.717) 

 17 
 ENTER, paddle 125, $850, a true 
 bid 
 50.371 

 18 
 seq 35: $850. Not applied, but now the 
 figures agree 
 14:05:01.170 

 19 
 seq 36: lot.sold $850, saleroom: applied 

 Exchange bidders 
 
 Northway Exchange 
 
 relay 
 sends events to the Exchange 
 
 postgres 
 the permanent record 
 
 console 
 on the podium computer 

 Clerk 

 Website bidder 
 W-2044
```

## diagram-source/svg/F-P1.svg

[Open the file](output/diagram-source/svg/F-P1.svg) · drawing (SVG), 34 KB

```
Applicant 
 Baggs Square Auction Gallery, Utica, NY 
 
 Application 
 C-0412 
 
 Sheet title 
 (i) A bidder withdraws the leading bid before the hammer 
 
 Sheet 
 F-P1 
 
 Status 
 PROPOSED 
 
 Release 
 Rostrum 4.7.0 (planned) 
 
 Date 
 June 26, 2026 
 
 Page 
 23 of 26 
 
 F-P1 
 (i) A bidder withdraws the leading bid before the hammer 
 The case of F-D1. Opened at $600; NX-a bids $700; paddle 125 bids $750 and then withdraws. The clerk picks the bid itself and presses WITHDRAWN. The earlier bid is not brought back to life. 
 
 Outcome 
 
 What the Gallery’s record holds 
 
 What the Exchange holds 
 
 What becomes of the bidder’s offer 
 
 Withdrawn while leading 
 
 $600, no leader, $700 asked. NX-a accepted, displaced. Paddle 125’s bid withdrawn. 
 
 $600, leader none, $700 asked. NX-a accepted, displaced. 
 
 NX-a ended when it was outbid and does not revive. Its bidder is shown the new position and is 
 free to bid or not. 
 
 Overtaken before the key is pressed 
 
 $800. Leader NX-b. NX-b and NX-a accepted. 
 
 $800. Leader NX-b. NX-b and NX-a accepted. 
 
 NX-b leads, unaffected. NX-a stays outbid. 
 
 No further bid 
 
 Passed. NX-a accepted, displaced. 
 
 Passed. NX-a accepted, displaced. 
 
 No offer stands, and the lot is not sold. 
 WHAT HAPPENS 
 
 The withdrawn bid is taken out by name. If it was leading, the 
 lot has no leader and bidding resumes at the figure of the last 
 earlier bid. The Exchange is told by lot.correction, which sets 
 the lot outright. 
 WHY NX-A IS NOT PUT BACK 
 
 NX-a was displaced at $750 and its bidder was told so. Its 
 offer ended there. As we read section 2-328(3) of the Uniform 
 Commercial Code, a retraction does not revive it. Paragraph 5 
 of the saleroom procedures now says that UNDO “puts the lot 
 back to the one before”; for a withdrawal, that has to change. 
 This is put to Ms. Guzman in the covering letter. 
 If she advises otherwise,  
 only message 5 changes: the 
 correction would name NX-a as leader at $700, as on F-P2. 
 WHY THE AMOUNT IS $600 
 
 The Exchange applies a new price only if it is higher than the 
 amount it holds. Holding the opening figure, $600, lets a bid 
 of $700 be taken. The next figure is sent separately as asking. 
 GUARANTEED 

 The clerk’s key acts on the bid shown on that line and on no 
 other. (change 7) 
 
 The removal, the new state and the event are one commit. 
 (3, 4) 
 ONLY HAPPENS TO BE SO 
 
 Whether a higher bid arrives first. Both cases are drawn and 
 both end cleanly. 
 IF THE LEADING BID IS AN EXCHANGE BID 
 
 Connect has no message by which an Exchange bidder 
 withdraws. If the auctioneer allows it on word from the 
 Exchange, the same key is used on that bid; the correction 
 removes it, and its disposition stays “accepted, then 
 retracted”. 
 HOW LONG EACH PARTY WAITS 
 
 No limit but the hammer. The Exchange hears in about 0.1 s. 
 CHANGES ON THIS SHEET 
 
 3 one locked step. 4 ledger. 7 corrections. 

 sd F-P1 

 alt 
 
 [it leads] 

 [a higher bid has come in over it meanwhile, for example NX-b at $800] 

 [the hammer has fallen] 

 alt 
 
 [someone bids $700 or more] 

 [no one bids] 

 1 
 “I withdraw” 

 2 
 allows it 

 3 
 WITHDRAWN, on the line “paddle 125, $750” 

 4 
 lock the lot; is that bid still leading? 

 5 
 mark it withdrawn. No one leads; $700 is asked; event lot.correction; commit 

 PERMANENT.  
 $750 withdrawn. 
 Lot open with no leader 

 6 
 lot.correction, reason retracted: amount $600, asking $700, leader none 

 7 
 200, applied 

 8 
 no bid stands; $700 is asked 

 9 
 asks $700 again 

 ref 
 A-P1 or C-P1. NX-a’s bidder may bid $700 again, under a new reference, like anyone else 

 10 
 hammer 

 11 
 no leader: lot passed, by the steps of D-P1; commit 

 12 
 lot.closing, then lot.passed 

 13 
 mark $750 withdrawn; the lot and its leader are untouched; commit 

 PERMANENT.  
 $750 withdrawn. 
 NX-b still leads at $800 

 14 
 done; NX-b leads at $800 
 
 No event: the leading bid was neither removed 
 nor lowered 

 15 
 refused: the lot is sold 

 Exchange bidders 
 
 Northway Exchange 
 
 relay 
 sends events to the 
 Exchange 
 
 engine 
 
 postgres 
 the permanent record 
 
 console 
 on the podium 
 computer 

 Clerk 

 Auctioneer 

 Paddle 125 
 in the room
```

## diagram-source/svg/F-P2.svg

[Open the file](output/diagram-source/svg/F-P2.svg) · drawing (SVG), 33 KB

```
Applicant 
 Baggs Square Auction Gallery, Utica, NY 
 
 Application 
 C-0412 
 
 Sheet title 
 (ii) The clerk has entered a bid that was never made 
 
 Sheet 
 F-P2 
 
 Status 
 PROPOSED 
 
 Release 
 Rostrum 4.7.0 (planned) 
 
 Date 
 June 26, 2026 
 
 Page 
 24 of 26 
 
 F-P2 
 (ii) The clerk has entered a bid that was never made 
 The case of F-D2, lot 212: $850 entered for paddle 125 when $750 was bid. The clerk picks the false entry and presses ENTRY ERROR. Since no such bid was ever made, the bid before it was never truly displaced, and it leads again. 
 
 Outcome 
 
 What the Gallery’s record holds 
 
 What the Exchange holds 
 
 What becomes of the bidder’s offer 
 
 Struck out, earlier bid restored 
 
 $700. Leader NX-7E4D06. NX-7E4D06 accepted. 
 
 $700. Leader NX-7E4D06. NX-7E4D06 accepted. 
 
 It leads, as it did before the mistake, and its bidder is told. It may then be outbid by the true $750. 
 
 Struck out, no other bid 
 
 $600, no leader, $650 asked. 
 
 $600, leader none, $650 asked. 
 
 No offer stands. Anyone may bid $650. 
 
 Overtaken by NX-b 
 
 $900. Leader NX-b. NX-b accepted. 
 
 $900. Leader NX-b. NX-b accepted. 
 
 It stands as made, unless the auctioneer refuses it. If he does, the Exchange is told by 
 lot.correction and the bidder may bid again. 
 WHAT HAPPENS 
 
 The false entry is struck out by name, the true position is 
 restored, and the Exchange is set to it outright by 
 lot.correction. From then on ordinary prices apply again. 
 WHY THE EARLIER BID LEADS HERE BUT NOT ON F-P1 
 
 A withdrawn bid was really made, and while it stood it ended 
 the bid below it. An entry made by mistake was never a bid 
 and displaced nobody. NX-7E4D06 was the highest bid all 
 along. 
 GUARANTEED 

 The key strikes out the entry on that line and no other. 
 UNDO as it was, “the last bid”, is gone. (change 7) 
 
 The correction carries the full state of the lot: amount, next 
 figure, leader, leader_ref. 
 
 A struck-out entry can never be the leader at the hammer. 
 ONLY HAPPENS TO BE SO 
 
 That the mistake is seen before anyone bids over it. If not, the 
 auctioneer decides, not the system. 
 HOW LONG EACH PARTY WAITS 
 
 No limit but the hammer. After the hammer only the 
 auctioneer can act, by reopening (D-P2). 
 WHAT THIS WOULD HAVE MEANT FOR LOT 212 
 
 The Exchange bidders would have been asked for the true 
 $750 at 14:04:38.2, within 0.1 s of the correction. 
 CHANGES ON THIS SHEET 
 
 3 one locked step. 4 ledger. 7 corrections. 

 sd F-P2 

 alt 
 
 [it leads, and there is an earlier bid] 

 [it leads, and it is the only bid] 

 [an internet bid has come in over it, for example NX-b at $900] 

 $700 is bid. Leader: NX-7E4D06. Next figure $750 

 1 
 ENTER, paddle 125, $850, by mistake 

 2 
 paddle 125 leads at $850; event names NX-7E4D06 as displaced; commit 

 PERMANENT.  
 $850 (a false entry) 

 3 
 lot.price $850, saleroom, outbid_ref 
 NX-7E4D06 

 4 
 outbid; $900 is asked 

 5 
 ENTRY ERROR, on the line “paddle 125, $850” 

 6 
 lock the lot; is that entry still leading? 

 7 
 strike it out; NX-7E4D06 leads at $700; event lot.correction; commit 

 PERMANENT.  
 $700, NX-7E4D06 
 leads, as it always should have 

 8 
 lot.correction, reason entry_error: $700, asking $750, leader exchange, NX-7E4D06 

 9 
 200, applied 

 10 
 NX-7E4D06 leads; $750 is asked 

 11 
 ENTER, paddle 125, $750, the true 
 bid 

 12 
 paddle 125 leads at $750; event; commit 

 PERMANENT.  
 $750, paddle 125 

 13 
 lot.price $750, saleroom, outbid_ref 
 NX-7E4D06: applied 

 14 
 strike it out; no leader, opening figure; event lot.correction; commit 

 PERMANENT.  
 Lot open with no 
 leader 

 15 
 lot.correction, entry_error: amount $600, 
 asking $650, leader none 

 16 
 strike it out; the leader is untouched; commit 

 17 
 struck out. NX-b, $900, was made over the false 
 figure 

 18 
 tells him 
 
 NX-b stands unless Mr. Hunt refuses it (Terms, 5). If he does, the clerk 
 strikes it out in the same way, and the Exchange has a lot.correction. 

 Exchange bidders 
 
 Northway Exchange 
 
 relay 
 sends events to the Exchange 
 
 postgres 
 the permanent record 
 
 console 
 on the podium computer 

 Clerk 

 Auctioneer
```

## diagram-source/svg/G-1.svg

[Open the file](output/diagram-source/svg/G-1.svg) · drawing (SVG), 33 KB

```
Applicant 
 Baggs Square Auction Gallery, Utica, NY 
 
 Application 
 C-0412 
 
 Sheet title 
 Index, and the rehearsal lot by lot 
 
 Sheet 
 G-1 
 
 Status 
 INDEX 
 
 Release 
 4.6.1 and 4.7.0 (planned) 
 
 Date 
 June 26, 2026 
 
 Page 
 1 of 26 
 
 G-1 
 Index, and the rehearsal lot by lot 
 Read first. Deployed sheets (D) show Rostrum 4.6.1 as it stands on the date of submission. Proposed sheets (P) show one design, release 4.7.0, which the Gallery will operate on July 18, 2026. It is not yet built. 
 SHEETS 

 Sheet 
 
 Shows 
 
 Example used 
 
 G-1, G-2, G-3 
 
 Index; who takes part and how to read the drawings; the proposed design 
 on one page 

 A-D1, A-P1 
 
 A. An Exchange bid received, decided and published 
 
 Lot 208 
 
 B-D1 
 
 B. The edge’s timer runs out; one bid decided twice 
 
 Lot 209, as it happened 
 
 B-D2 
 
 B. All other timers; the Exchange sends again; the engine does not answer 
 
 Worked from the code 
 
 B-P1, B-P2 
 
 B. One bid, one decision; a bid that has to wait 
 
 Lot 209 
 
 C-D1, C-P1 
 
 C. A room bid and an Exchange bid for the same amount 
 
 Lot 214 
 
 R214-1, 
 R214-2 
 
 Lot 214 reconstructed, with the finding on who should have had it 
 
 Lot 214, as it happened 
 
 D-D1 
 
 D. Fair warning, hammer, result, with a bid in hand 
 
 Lot 211, as it happened 
 
 D-P1, D-P2 
 
 D. The same; and the closing interrupted, or the lot reopened 
 
 Lot 211 
 
 E-D1, E-P1 
 
 E. The Exchange does not answer 
 
 Lot 208 
 
 E-D2, E-P2 
 
 E. The relay restarts; the snapshot 
 
 Lots 216 and 217, as they 
 happened 
 
 F-D1, F-P1 
 
 F (i). A bidder withdraws the leading bid 
 
 Worked from the code 
 
 F-D2, F-P2 
 
 F (ii). The clerk has entered a bid that was never made 
 
 Lot 212, as it happened 
 
 S-1, S-2 
 
 Conformance schedule, CR-1 to CR-12 
 
 FOR A READER WHO DOES NOT READ CODE 
 
 Each sheet can be read from its right-hand panel and from the table at its foot. The last column of that table says, for 
 each outcome, what becomes of the bidder’s offer. 
 EVIDENCE 
 
 “Log” is the Gallery’s rehearsal log of June 11; “trace” is the Exchange’s. File names with line numbers refer to the 
 Rostrum 4.6.1 source.  
 In the log the console’s lines carry a clock that was 1.402 s fast.  
 On these sheets they are 
 corrected, with the original in parentheses. The proof is on R214-2. 
 JUNE 11, LOT BY LOT 
 
 On the bids made, two lots went wrong: 211 went to the wrong bidder, and 209 at one step too much. In seven others the Exchange held 
 something untrue or was not told of a displacement. Only lots 208 and 210 show no fault. 
 
 Lot 
 
 Gallery’s record 
 
 Exchange’s record 
 
 Finding 
 
 Sheet 
 
 207 
 
 Sold, $300, paddle 131 
 
 The same 
 
 Right buyer. NX-7E41C2 was displaced and not 
 named 
 
 C-D1 
 
 208 
 
 Sold, $750, website W-2031 
 
 The same 
 
 Right. NX-7E42A9 was named when a website 
 bid displaced it 
 
 A-D1 
 
 209 
 
 Sold, $1,300, NX-7E474A 
 
 The same, but NX-7E4713 
 “rejected” 
 
 Right bidder, wrong price.  
 NX-7E4713 led at 
 $1,200, was reported refused, and the bidder bid 
 again against it 
 
 B-D1 
 
 210 
 
 Passed 
 
 The same 
 
 Right 

 211 
 
 Sold, $2,250, paddle 142 
 
 The same 
 
 Wrong buyer.  
 NX-7E4B90, $2,500, arrived 0.70 s 
 before the hammer and was refused. It should 
 have had the lot 
 
 D-D1 
 
 212 
 
 Sold, $850, paddle 125 
 
 The same 
 
 Right buyer. For 15.6 s the Exchange held a bid 
 of $850 that was never made, or no longer stood 
 
 F-D2 
 
 213 
 
 Sold, $475, NX-7E5038 
 
 The same 
 
 Right. NX-7E5011 was displaced earlier and not 
 named 
 
 C-D1 
 
 214 
 
 Sold, $1,400, paddle 117 
 
 $1,400, saleroom, “disputed” 
 
 Right buyer.  
 NX-7E52F8 was displaced and not 
 named. NX-7E5331 arrived 58 ms after the 
 hammer 
 
 R214-1, R214-2 
 
 215 
 
 Sold, $325, paddle 133 
 
 The same 
 
 Right buyer. NX-7E5540 was displaced and not 
 named 
 
 C-D1 
 
 216 
 
 Sold, $400, website W-2017 
 
 Open at $325 
 
 Right buyer. The feed had died; NX-7E570C was 
 invited to bid a figure already passed 
 
 E-D2 
 
 217 
 
 Sold, $100, website W-2044 
 
 Never opened 
 
 Exchange bidders could not bid 
 
 E-D2 
 NAMES USED IN THE EXAMPLES 
 
 Bid references such as NX-7E52F8 are real, from June 11.  
 NX-a, NX-b, NX-1, NX-2 and NX-3 are invented  
 for cases that did not arise. 
 ABBREVIATIONS 
 
 H: the moment of the hammer. ms: thousandths of a second. Accepted, rejected, pending: the dispositions of the Connect reference. 
 Displaced: accepted, and then outbid, or overtaken by a bid that the Terms prefer.
```

## diagram-source/svg/G-2.svg

[Open the file](output/diagram-source/svg/G-2.svg) · drawing (SVG), 25 KB

```
Applicant 
 Baggs Square Auction Gallery, Utica, NY 
 
 Application 
 C-0412 
 
 Sheet title 
 Who takes part, and how to read the drawings 
 
 Sheet 
 G-2 
 
 Status 
 KEY 
 
 Release 
 4.6.1 and 4.7.0 (planned) 
 
 Date 
 June 26, 2026 
 
 Page 
 2 of 26 
 
 G-2 
 Who takes part, and how to read the drawings 
 The notation is UML 2.5 sequence notation. Time runs down the page. Each vertical line is one process or one person. 
 NOTATION 

 Waiting call.  
 The sender stops until the answer comes. A bare “done” is not drawn. 

 Message sent without waiting.  
 The sender goes on at once. 

 Reply  
 to a waiting call. 

 Lost message.  
 Sent, and reaches nobody. 
 
 Bar on a lifeline:  
 that process is at work on a call. 
 
 PERMANENT.  
 Written to the Gallery’s record in PostgreSQL. From here it survives a 
 restart. 

 met 
 runs out 
 Time limit,  
 with its value, drawn over the stretch in which it runs. 
 
 CR-5 
 Departure from that rule  
 of Part 3, at that point. Deployed sheets only. 
 
 belief or state 
 State.  
 What that party holds or believes from here on. 

 alt 
 Frame.  
 alt: one branch of several. opt: only if. loop: repeated. par: at the same time, 
 in no fixed order. ref: drawn on another sheet. 

 Process stops  
 (on a lifeline), or a time limit runs out (on a limit). 
 PROCESSES AND PEOPLE 

 Lifeline 
 
 Runs on 
 
 What it does now (4.6.1) 
 
 What changes (4.7.0) 
 
 Northway Exchange 
 
 The Exchange 
 
 Sends bids; takes events; holds its bidders’ limits 
 
 Nothing 
 
 edge 
 
 Office server 
 
 The Gallery’s public address (nginx). Passes each request to a 
 gateway. “Received” means received here 
 
 Stamps the time of receipt; shorter waits 
 
 gateway-1, gateway-2 
 
 Office server 
 
 Two copies of one program, used in turn. Take in bids and give 
 the answers; answer the snapshot; feed the website 
 
 Enter each bid in the register; answer from it 
 
 redis 
 
 Office server 
 
 The queue of internet bids, and the announcements from 
 process to process. An announcement is heard only by those 
 listening at that instant 
 
 Wake-up calls only. Nothing depends on it 
 
 engine 
 
 Office server 
 
 Decides internet bids, one at a time. Asks the Exchange for limits 
 
 Decides by the shared procedure; never holds up 
 other bids 
 
 postgres 
 
 Office server 
 
 The permanent record: lots, bids, approved bidders 
 
 Also the register of bids, the ledger of events, the 
 limits, and the shared procedure 
 
 relay 
 
 Office server 
 
 Sends events to the Exchange 
 
 Sends from the ledger; fetches limits ahead; 
 carries out the closing 
 
 console 
 
 Podium computer 
 
 The clerk’s screen and the auctioneer’s hammer button. Writes 
 to postgres directly, so that the room never waits for the internet 
 
 The same, by the shared procedure; keys NEXT, 
 WITHDRAWN, ENTRY ERROR, REOPEN 
 
 SOLD board 
 
 Saleroom 
 
 Shows the result 
 
 Nothing 
 
 Clerk 
 
 Podium 
 
 Enters room bids, fair warning, corrections 
 
 Presses NEXT; picks the bid to be taken out 
 
 Auctioneer 
 
 Podium 
 
 Takes bids, presses the hammer button 
 
 May reopen a lot 
 
 Internet desk 
 
 Back office 
 
 Watches the system 
 
 Is alerted if the Exchange does not answer 
 WHAT IS LEFT OUT OF SOME DRAWINGS 
 
 A-D1, A-P1 and B-D1 show the whole path: edge, gateway, redis, engine, postgres. Elsewhere, where a process only hands a message on and nothing turns on it, its line is 
 left out and the next lifeline says so: “through the edge”, “queue in redis not drawn”. Nothing is left out where its failure or delay would change the outcome. The second 
 gateway is drawn where it matters which one acts. 
 WHAT “PERMANENT” MEANS 
 
 PERMANENT marks the commit in postgres. Before it, a bid can vanish in a restart and no one has been told that it was accepted. After it, the bid is in the Gallery’s 
 record of the sale, which by paragraph 11 of the Terms is prima facie evidence of the bids made. 
 GUARANTEED, AND ONLY HAPPENS TO BE SO 
 
 Each sheet separates the two. “Guaranteed” means that the design allows nothing else. “Only happens to be so” means that it was seen, or is usual, but a delay of a few 
 thousandths of a second could make it otherwise.
```

## diagram-source/svg/G-3.svg

[Open the file](output/diagram-source/svg/G-3.svg) · drawing (SVG), 26 KB

```
Applicant 
 Baggs Square Auction Gallery, Utica, NY 
 
 Application 
 C-0412 
 
 Sheet title 
 The proposed design on one page 
 
 Sheet 
 G-3 
 
 Status 
 PROPOSED 
 
 Release 
 Rostrum 4.7.0 (planned) 
 
 Date 
 June 26, 2026 
 
 Page 
 3 of 26 
 
 G-3 
 The proposed design on one page 
 Nine changes, read together. Each is carried through every proposed sheet. Release 4.7.0 is a working number: at the date of submission the changes are designed, not built. The Gallery will not connect for Sale 2607 until they have been shown to work in a second rehearsal. 
 THE NINE CHANGES 

 No. 
 
 Change 
 
 In plain words 
 
 Answers 
 
 Shown on 
 
 1 
 
 Register of bids 
 
 Every internet bid is entered in postgres under its bid_ref, once, with the time the 
 edge received it, before anything else is done. Its decision, accepted or rejected, is 
 written there in the same commit as the bid. Every answer is read from there. 
 
 CR-1, CR-2 
 
 A-P1, B-P1 
 
 2 
 
 Limits fetched ahead 
 
 The relay asks for each approved bidder’s limit on approval and every 8 minutes, at 
 most 5 enquiries a second. A limit is relied on for 15 minutes from as_of, as the 
 reference allows. No bid waits in line behind an enquiry. 
 
 CR-1, CR-9 
 
 A-P1, B-P2 
 
 3 
 
 One locked step 
 
 Every change to a lot, from room or internet, goes through one procedure in 
 postgres: lock the lot, read it, apply paragraph 8 of the Terms, write everything, 
 commit. 
 
 CR-2, CR-3, CR-5 
 
 C-P1, F-P1 
 
 4 
 
 Ledger of events 
 
 Each event is written in the same commit as the change it reports, with the next seq 
 and the bid it displaces. The relay sends them in order until each is answered 200, 
 for ever if need be, and reads what the answer says. 
 
 CR-4, CR-6, CR-7 
 
 E-P1, E-P2 
 
 5 
 
 Nested time limits 
 
 Edge 400 ms, twice; gateway 250 ms, then “pending”; final decision within 2,200 ms 
 of receipt. Each inner limit ends before the one outside it. 
 
 CR-1, CR-2 
 
 B-P1, B-P2 
 
 6 
 
 The closing 
 
 The hammer is timed by the office server. 600 ms later every bid received before it 
 has been decided and the board lights. Then lot.closing, the bids in flight, and 
 lot.sold. 
 
 CR-9, CR-10 
 
 D-P1, D-P2 
 
 7 
 
 Corrections 
 
 UNDO is replaced by WITHDRAWN and ENTRY ERROR, each acting on a bid picked by 
 the clerk and reported by lot.correction. REOPEN, for the auctioneer only. 
 
 CR-11, CR-7 
 
 F-P1, F-P2, D-P2 
 
 8 
 
 One clock 
 
 All times are taken on the office server, kept to UTC by network time, with an alarm 
 at 100 ms. The podium computer’s clock is no longer used for anything that leaves 
 the room. 
 
 CR-12, CR-9 
 
 D-P1 
 
 9 
 
 Snapshot 
 
 One reading of the record gives every lot and as_of_seq. Leader is “none” where no 
 bid stands. 
 
 CR-8 
 
 E-P2 
 WHAT DOES NOT CHANGE 
 
 Bids under $1,000 are not checked against a limit. The room bids and the hammer falls with no internet line at all. The board, once lit, is changed only if the 
 auctioneer reopens the lot. 
 ORDER OF THE LOCKS 
 
 Every procedure locks the lot first and the event counter second, so that no two can block each other. 
 WHAT THE SALEROOM MUST DO DIFFERENTLY 
 
 These change Ms. Watson’s saleroom procedures of June 2, 2026, and need her agreement and 
 Mr. Hunt’s. 
 
 NEXT.  
 When the auctioneer calls the next figure over a blue bid, the clerk presses NEXT. 
 (Paragraph 3 now says that on a tie the clerk need do nothing.) 
 
 WITHDRAWN and ENTRY ERROR  
 in place of UNDO. After a withdrawal the earlier bid does not 
 come back. (Paragraph 5 now says that it does.) 
 
 The board  
 lights about 0.6 s after the hammer. It lit at once before; paragraph 2 allows one 
 second. 
 
 REOPEN  
 works for 50 s after the result has gone out. 
 
 The line down.  
 The internet desk is alerted after 6 s and tells Mr. Hunt, who does as paragraph 7 
 says. 
 WHAT WE ASK OF THE EXCHANGE 

 The count for Sale 2607.  
 Our system ran the rehearsal under sale number 2607, and the 
 Exchange was left holding seq 57. If that is not cleared, it will ignore the first 57 events on July 
 18. Please confirm that it has been set back to zero. 
 
 A repeated lot.closing.  
 Our design sends a second lot.closing, with a new seq, if the answer to 
 the first is lost (D-P2). The reference does not forbid it. Please confirm that it returns a fresh 
 in_flight list. 
 
 A bid.disposition without a 202.  
 We send one for every bid in in_flight, including bids we never 
 received (D-P1). Please confirm that it is applied. 
 
 A second rehearsal  
 with 4.7.0 before July 18. 
 TO BE SHOWN IN THE SECOND REHEARSAL 

 An equal bid from room and Exchange, in each order. 
 
 A gateway stopped, and the engine stopped, with a bid in hand. 
 
 A bid sent in the last tenth of a second before the hammer. 
 
 The relay restarted during a lot, and during a closing. 
 
 The line pulled out for five minutes. 
 
 A withdrawal and a false entry, each with and without a later internet bid. 
 
 The podium computer’s clock set wrong on purpose.
```

## diagram-source/svg/R214-1.svg

[Open the file](output/diagram-source/svg/R214-1.svg) · drawing (SVG), 41 KB

```
Applicant 
 Baggs Square Auction Gallery, Utica, NY 
 
 Application 
 C-0412 
 
 Sheet title 
 Lot 214 reconstructed, part 1: two bids at $1,400 
 
 Sheet 
 R214-1 
 
 Status 
 DEPLOYED 
 
 Release 
 Rostrum 4.6.1 (as run June 11) 
 
 Date 
 June 26, 2026 
 
 Page 
 12 of 26 
 
 R214-1 
 Lot 214 reconstructed, part 1: two bids at $1,400 
 Rehearsal of June 11, 2026. Every time is on the office server’s clock, which agrees with the Exchange’s. Console times have been corrected by 1.402 s, because the podium computer ran fast (proof on R214-2). Where the console’s own log reads differently, its figure is given in parentheses. 
 
 Outcome 
 
 What the Gallery’s record holds 
 
 What the Exchange holds 
 
 What becomes of the bidder’s offer 
 
 At 14:06:23.5, after both bids 
 
 $1,400. Leader paddle 117. NX-7E52F8 accepted, still on file, not marked as displaced. 
 
 $1,400. Leader NX-7E52F8. NX-7E52F8 accepted. 
 
 It was accepted, led for a few thousandths of a second, and was displaced.  
 The bidder went on 
 believing that the bid led. 
 
 What should have been held 
 
 $1,400. Leader paddle 117. NX-7E52F8 accepted, then displaced. 
 
 $1,400. Leader saleroom. NX-7E52F8 accepted, then displaced at the same amount by an event 
 naming it in outbid_ref. 
 
 By about 14:06:24.3 at the latest the bidder should have been told: outbid at $1,400, $1,500 is 
 asked. Some four seconds of bidding remained. 
 HOW THIS RESULT CAME ABOUT 
 
 The Exchange’s bid reached the Gallery at 23.281. The 
 clerk entered paddle 117 at the same figure at 23.290, 9 
 ms later. The engine was already deciding the first bid, 
 but the console read the lot without waiting (8) and was 
 shown the old price. So both bids were taken as good. 
 The console then wrote last, and its bidder became the 
 leader. The Exchange bid stayed in the record as 
 accepted, but nobody told the Exchange that it had been 
 displaced. 
 The Exchange  
 was  
 sent an event (19). It did not say 
 which bid it displaced, so by the Connect reference the 
 Exchange was right to treat it as a stray. 
 WHO SHOULD HAVE LED AT $1,400 

 Paddle 117. Paragraph 8 of the Terms: where a 
 room bid and an internet bid are for the same 
 amount, the room bid is preferred, provided the 
 auctioneer has not already called for the next 
 figure. 
 Had he called $1,500?  
 The log does not record what is 
 said at the podium. But an internet bid of $1,400 could 
 only have prompted him through the blue line, and that 
 appeared at 23.303, 13 ms after the clerk had entered 
 paddle 117. He had not called past a bid he could not 
 yet see. 
 That the Exchange bid arrived 9 ms earlier does not 
 matter. Order of receipt ranks two internet bids, not a 
 room bid against an internet one. 
 RIGHT RESULT, BY ACCIDENT 
 
 The system did not apply paragraph 8. The room won 
 because its write came second. In other orders it gives 
 other results: sheet C-D1. 
 WHAT WENT WRONG 

 CR-5 
 The console reads and writes the lot without 
 holding it (console.js 56–71). 
 
 CR-4 
 Within 1,000 ms the Exchange should have 
 been told that NX-7E52F8 was displaced. It 
 never was. 
 EVIDENCE 
 
 Rehearsal log 14:06:23.281 to 23.478, and console lines 
 at 24.692 to 24.709. Exchange trace seq 47 and 48. The 
 room’s write took 11 ms; every other room bid that day 
 took 7. 

 sd R214-1 

 par 
 
 [the two results are published by two processes, neither aware of the other] 

 Lot 214 is open at $1,300. Leader: website bidder 
 W-2017 

 1 
 bids $1,400 
 14:06:23.240 

 2 
 NX-7E52F8, $1,400 

 3 
 bids $1,400; the auctioneer takes it 
 23.281 

 4 
 received and queued 
 23.287 

 5 
 lock the lot and read it 
 23.291 

 6 
 $1,300; next figure $1,400 
 23.290 (24.692) 

 7 
 ENTER, paddle 117, $1,400 

 8 
 
 CR-5 
 read the lot, without a lock 

 9 
 still $1,300; next figure $1,400 
 
 Both have now read $1,300. Both will find $1,400 to be good. 
 23.300 

 10 
 write NX-7E52F8; set the lot to 
 $1,400, leader NX-7E52F8; commit 

 PERMANENT.  
 NX-7E52F8 
 accepted, $1,400 
 23.301 (24.703) 

 11 
 
 CR-5 
 write paddle 117 at 
 $1,400, and set the lot to $1,400, 
 leader paddle 117. This had to wait 
 for the engine’s lock; it does not look 
 again 

 PERMANENT.  
 Paddle 117, $1,400. 
 It replaces NX-7E52F8 as leader 
 23.302 

 12 
 lot.price $1,400, leader NX-7E52F8 
 23.341 

 13 
 seq 47: $1,400, leader exchange, NX-7E52F8 

 14 
 200, applied 
 23.306 

 15 
 accepted 
 23.345 

 16 
 200 accepted 

 17 
 accepted: you lead 
 23.306 

 18 
 
 CR-4 
 lot.price $1,400, leader floor. No outbid_ref: the console does not know 
 whom it displaced 
 23.431 

 19 
 
 CR-4 
 seq 48: $1,400, leader saleroom, no outbid_ref 

 20 
 200. Not applied: the amount is not higher, and no displaced bid is named 
 23.303 (24.705) 

 21 
 lot.price $1,400, internet 

 22 
 blue line, 13 ms after ENTER 
 
 Exchange: $1,400, NX-7E52F8 leads 
 
 Gallery: $1,400, paddle 117 leads 

 Exchange bidder 
 88-4471 
 
 Northway Exchange 
 
 gateway-2 
 through the edge 
 
 engine 
 queue in redis not drawn 
 
 postgres 
 the permanent record 
 
 console 
 on the podium 
 computer 

 Clerk 
 Ms. Watson’s post 

 Paddle 117 
 in the room 
 
 relay 
 sends events to the 
 Exchange
```

## diagram-source/svg/R214-2.svg

[Open the file](output/diagram-source/svg/R214-2.svg) · drawing (SVG), 35 KB

```
Applicant 
 Baggs Square Auction Gallery, Utica, NY 
 
 Application 
 C-0412 
 
 Sheet title 
 Lot 214 reconstructed, part 2: the hammer and the bid of $1,500 
 
 Sheet 
 R214-2 
 
 Status 
 DEPLOYED 
 
 Release 
 Rostrum 4.6.1 (as run June 11) 
 
 Date 
 June 26, 2026 
 
 Page 
 13 of 26 
 
 R214-2 
 Lot 214 reconstructed, part 2: the hammer and the bid of $1,500 
 Times on the left are on the office server’s clock, which agrees with the Exchange’s. The console’s own figures, from the podium computer’s clock, are in parentheses: that clock was 1.402 s fast. 
 
 Outcome 
 
 What the Gallery’s record holds 
 
 What the Exchange holds 
 
 What becomes of the bidder’s offer 
 
 NX-7E52F8, $1,400 
 
 Sold, $1,400. Leader paddle 117. NX-7E52F8 accepted. 
 
 Sold, $1,400, saleroom; “disputed”. NX-7E52F8 accepted, not displaced. 
 
 It was displaced by the room at the same figure, at 14:06:23.30. It did not buy the lot. 
 
 NX-7E5331, $1,500 
 
 Sold, $1,400. Leader paddle 117. NX-7E5331 refused (in the log only). 
 
 NX-7E5331 rejected: lot_closed. 
 
 It was made after the sale was complete and could not be taken. The bidder has been told that it 
 was in time; that needs correcting. 
 FINDING 

 Paddle 117 should have had lot 214, at $1,400, and did.  
 NX-7E52F8 
 was rightly displaced (Terms, paragraph 8) but the Exchange was not 
 told: our fault. NX-7E5331 arrived 58 ms  
 after  
 the hammer and was 
 rightly refused (paragraphs 7, 9 and 10). 
 WHY 28.560 WAS NOT BEFORE 29.903 
 
 The two figures come from two clocks. The bid was logged by the office 
 server, the hammer by the podium computer, which is set by hand. The log 
 was merged by the figure each line carries, not by a common clock. The same 
 message, logged at both ends, shows the gap: 
 
 One message, two clocks 
 
 Podium 
 
 Office 
 
 Gap 
 
 Podium to office: fair warning, lot 
 214 
 
 27.418 
 
 26.020 
 
 1.398 s 
 
 Podium to office: lot 214 sold 
 
 29.908 
 
 28.510 
 
 1.398 s 
 
 Office to podium: $1,300, lot 214 
 
 14.269 
 
 12.868 
 
 1.401 s 
 
 Office to podium: $1,400, lot 214 
 
 24.705 
 
 23.302 
 
 1.403 s 
 The gap is the same in both directions, so it is the clocks and not the line. 
 Over the whole log: 1.396 to 1.401 s in 56 messages one way, 1.399 to 1.403 
 s in 20 the other. The true offset is 1.402 s, give or take 3 ms. 
 THE EXCHANGE’S OWN TRACE AGREES 
 
 All 44 events from the console carry an occurred_at 1.27 to 1.36 s  
 later  
 than 
 the moment the Exchange received them. The 19 from the engine carry one 
 43 to 51 ms earlier, as they should. Event 49 reached the Exchange at 28.557, 
 before NX-7E5331 had reached the Gallery. 
 The office server’s clock can be trusted: the 12 Exchange bids took 38 to 44 
 ms to reach us by the two clocks, and the answers 37 to 43 ms to return. 
 WHAT CANNOT BE KNOWN 
 
 Had the bidder been told at about 23.5 of being outbid, $1,500 might have 
 come in time. About five seconds remained. That chance was lost through 
 our fault, and we cannot say what would have happened. It does not make the 
 later bid timely. 
 DEPARTURES FROM THE RULES 

 CR-9 
 lot.closing is not sent (relay.js 26–31). 
 
 CR-12 
 occurred_at is 1.4 s ahead of UTC (console.js 33). 

 sd R214-2 

 $1,400, paddle 117 leads 
 
 $1,400, NX-7E52F8 leads 
 14:06:26.016 (27.418) 

 1 
 fair warning (the clerk’s key). Not passed on to the Exchange 
 28.501 (29.903) 

 2 
 hammer 
 28.50 

 3 
 the lot is sold to its leader; commit 

 PERMANENT.  
 Lot 214 sold to 
 paddle 117 at $1,400 

 4 
 SOLD, $1,400 
 28.506 (29.908) 

 5 
 
 CR-9 
 lot.sold $1,400. lot.closing is never sent 

 6 
 bids $1,500 
 28.520 

 7 
 NX-7E5331, $1,500: sent 19 ms after the 
 hammer 
 28.557 

 8 
 
 CR-12 
 seq 49: lot.sold $1,400, saleroom; occurred_at 14:06:29.908 
 
 Applied, but marked “disputed”: 
 NX-7E52F8 is still on file as leading 

 9 
 200 received 
 
 Received at 28.559, 58 ms after 
 the hammer 
 28.564 

 10 
 queued 
 28.566 

 11 
 lock the lot and read it 
 28.569 

 12 
 sold 
 28.571 

 13 
 rejected: lot_closed 
 28.614 

 14 
 200 rejected, lot_closed 

 15 
 refused: the lot is closed 

 Exchange bidder 
 88-4471 
 
 Northway Exchange 
 
 gateway-1 
 through the edge 
 
 engine 
 queue in redis not drawn 
 
 postgres 
 the permanent record 
 
 console 
 on the podium 
 computer 

 Auctioneer 
 
 SOLD board 
 
 relay
```

## diagram-source/svg/S-1.svg

[Open the file](output/diagram-source/svg/S-1.svg) · drawing (SVG), 23 KB

```
Applicant 
 Baggs Square Auction Gallery, Utica, NY 
 
 Application 
 C-0412 
 
 Sheet title 
 Conformance schedule, CR-1 to CR-6 
 
 Sheet 
 S-1 
 
 Status 
 SCHEDULE 
 
 Release 
 4.6.1 and 4.7.0 (planned) 
 
 Date 
 June 26, 2026 
 
 Page 
 25 of 26 
 
 S-1 
 Conformance schedule, CR-1 to CR-6 
 Of the twelve rules, release 4.6.1 meets one (CR-3), meets two only under conditions (CR-1 and CR-10), and does not meet nine. “Log” times are as printed in the log; console lines there are 1.402 s fast. The last two columns depend on release 4.7.0 being built and rehearsed. 
 
 Rule 
 
 Release 4.6.1 
 
 What we found 
 
 Sheet and evidence 
 
 On July 18 
 
 How, and what remains 
 
 CR-1 
 Answer in time 
 
 Only under 
 conditions 
 
 Met if the bid is under $1,000 or the bidder’s limit is already held; 
 if no other bid ahead is waiting for a limit; and if the engine is 
 running. Otherwise an enquiry of up to 2,500 ms, and a second 
 gateway tried after 2,000 ms, can pass the 2,500. 202 is never 
 used. On June 11 all twelve bids were answered in time, the 
 slowest in 2,308 ms. 
 
 A-D1, B-D1, B-D2. 
 engine.js 54–59, 133–140; compose.production.yml 36, 
 58; nginx.conf 51–53. 
 Trace, NX-7E4713: 2,308 ms. 
 
 Met, with a stated 
 limit 
 
 Limits fetched ahead; usual answer in about 0.1 s; 202 after 250 ms; 
 final answer sent by about 1.9 s.  
 Remains:  
 if the Exchange’s first 
 transmission never arrives, or our first answer is lost, the answer 
 follows the second, at about 2.6 s. 
 A-P1, B-P1, B-P2. 
 
 CR-2 
 One reference, one 
 disposition 
 
 Not met 
 
 A bid sent twice while it is undecided is decided twice, and the 
 second time is measured against itself. The same follows from 
 the edge’s retry, the Exchange’s repeat, and a restart of the engine 
 after a commit. 
 
 B-D1, B-D2. 
 gateway.js 127–132, 143–153; nginx.conf 52; engine.js 
 122–123, 129–131. 
 Log 14:02:43.356 commit and 43.367 reject, both 
 NX-7E4713. Trace, seq 18: “leader_ref on file as 
 rejected”. 
 
 Met 
 
 One entry for each bid_ref in the register, which postgres itself 
 enforces; the decision is kept for good. 
 B-P1, B-P2. 
 
 CR-3 
 Accepted means 
 recorded 
 
 Met 
 
 “Accepted” is sent after COMMIT and by no other path. All eight 
 bids that the Exchange was told were accepted have a commit in 
 the log before the answer. (This assumes that postgres runs with 
 its ordinary durable commits; the papers show no other setting.) 
 
 A-D1. 
 engine.js 102, 113–114. 
 Log, for example 14:01:17.702 commit, 17.708 
 answered, NX-7E41C2. 
 
 Met 
 
 Unchanged, and the answer is now written in the same commit. 
 A-P1. 
 
 CR-4 
 Displacement 
 
 Not met 
 
 A room bid never names the Exchange bid it displaces, at any 
 amount. A website or Exchange bid does. On June 11 five 
 accepted bids were displaced by the room without being named: 
 NX-7E41C2, 7E4D06, 7E5011, 7E52F8, 7E5540. 
 
 C-D1, R214-1, F-D1, F-D2, E-D1. 
 console.js 73–75 against engine.js 98. 
 Trace, seq 5, 31, 33, 40, 48, 54: outbid_ref empty. 
 
 Met, with a stated 
 limit 
 
 The displaced bid is read under the lock and named in the same 
 commit; told in about 0.1 s.  
 Remains:  
 not within 1,000 ms while the 
 line is down or the relay is restarting. 
 C-P1, E-P1, E-P2. 
 
 CR-5 
 One leader 
 
 Not met 
 
 The console reads and writes a lot without holding it, so two equal 
 bids can both be taken and the last to write leads. Paragraph 8 of 
 the Terms is nowhere in the system: in one order the room bid, 
 which the Terms prefer, is refused. Two internet bids are ranked 
 by queue, not by receipt. 
 
 C-D1, R214-1, F-D1. 
 console.js 56–71, 108–130; engine.js 5, 76. 
 Log 14:06:23.291 (engine reads 1300), 14:06:24.692 
 (console reads 1300), 14:06:24.703 (console 
 overwrites). 
 
 Met 
 
 One procedure and one lock for room and internet, with both limbs of 
 paragraph 8 in it. It relies on the clerk pressing NEXT. 
 C-P1. 
 
 CR-6 
 Sequence 
 
 Not met 
 
 Seq is counted in the relay’s memory. After a restart it begins 
 again at 1. An event that is given up leaves its number unused in 
 the Exchange’s eyes. Order of seq is the order in which the relay 
 hears, not the order of commit. 
 
 E-D1, E-D2, A-D1. 
 relay.js 33, 39, 71–73. 
 Log 14:07:37.930 “start seq=0”, 49.614 “seq=1”. Trace, 
 last six lines: “ignored”. 
 
 Met 
 
 Seq is taken inside the commit that makes the change, and kept in the 
 ledger. 
 E-P1, E-P2. 
 The Exchange must clear the rehearsal’s count for 2607 (G-3).
```

## diagram-source/svg/S-2.svg

[Open the file](output/diagram-source/svg/S-2.svg) · drawing (SVG), 24 KB

```
Applicant 
 Baggs Square Auction Gallery, Utica, NY 
 
 Application 
 C-0412 
 
 Sheet title 
 Conformance schedule, CR-7 to CR-12 
 
 Sheet 
 S-2 
 
 Status 
 SCHEDULE 
 
 Release 
 4.6.1 and 4.7.0 (planned) 
 
 Date 
 June 26, 2026 
 
 Page 
 26 of 26 
 
 S-2 
 Conformance schedule, CR-7 to CR-12 
 Continued from S-1. 
 
 Rule 
 
 Release 4.6.1 
 
 What we found 
 
 Sheet and evidence 
 
 On July 18 
 
 How, and what remains 
 
 CR-7 
 Delivery 
 
 Not met 
 
 An event is dropped after three attempts in 6 s. An event published 
 while the relay is down is lost; two were on June 11. “Ignored” is 
 taken for success, so six more were never taken in. UNDO on a lot’s 
 only bid sends nothing. 
 
 E-D1, E-D2, A-D1, F-D1, F-D2. 
 relay.js 15, 58–59, 71–73, 94–98; engine.js 113; 
 console.js 123. 
 Log: lot.price $350 at 14:07:33.429 and $375 at 36.101, 
 neither followed by a relay line. 
 
 Met 
 
 Ledger; sent until 200, without end; “ignored” is read and acted on; the 
 internet desk is alerted after 6 s. 
 E-P1, E-P2. 
 
 CR-8 
 Snapshot 
 
 Not met 
 
 The snapshot has no as_of_seq, so the Exchange would mark the 
 sale “unsynchronized” and suspend bidding. A lot without a bid is 
 also reported with leader “saleroom” instead of “none”. No 
 snapshot was asked for on June 11. 
 
 E-D1. 
 gateway.js 159–178 (166–168 and 174). 
 
 Met 
 
 Lots and last seq are taken in one reading of the record. 
 E-P2. 
 
 CR-9 
 Closing 
 
 Not met 
 
 A bid received before the hammer can wait for a limit, or behind 
 another bid, until the lot is sold, and is then refused. lot.closing is 
 never sent, and lot.sold does not wait for bids in flight. On June 11 
 NX-7E4B90, $2,500 on lot 211, was refused though received 0.70 s 
 before the hammer. 
 
 D-D1, R214-2, A-D1, B-D2. 
 engine.js 54–59, 74; console.js 85–102; relay.js 26–31. 
 Log 14:04:08.502 received; hammer 14:04:10.603, which 
 is 09.201 corrected; 09.652 rejected lot_closed. 
 
 Met, with a stated 
 limit 
 
 Receipt and hammer on one clock; 600 ms to settle; lot.closing at the 
 hammer; every bid in in_flight answered before lot.sold.  
 Remains:  
 (a) a 
 bid of $1,000 or more is refused as limit_unavailable if the Exchange has 
 given no limit for the bidder in 15 minutes; (b) a bid in time that neither 
 gateway can register within 600 ms is refused, and the auctioneer may 
 reopen. 
 D-P1, D-P2. 
 
 CR-10 
 Result 
 
 Only under 
 conditions 
 
 Met while the Exchange answers and the relay has not restarted 
 during the sale. On June 11 the results of lots 207 to 215 reached 
 the Exchange 46 to 54 ms after the hammer. Those of 216 and 217 
 were sent as quickly but under old numbers, and were ignored. 
 
 D-D1, E-D1, E-D2. 
 relay.js 62–78. 
 Trace, seq 6 to 55 (lot.sold, lot.passed); then seq 2 and 6, 
 “ignored”. 
 
 Met, with a stated 
 limit 
 
 About 1 s after the hammer; about 4 s if the first lot.closing fails. 
 Remains:  
 not while the line is down. The room still has its result in one 
 second. 
 D-P1, D-P2. 
 
 CR-11 
 Corrections 
 
 Not met 
 
 lot.correction does not exist in this release. UNDO is reported as an 
 ordinary price at a lower figure, which the Exchange does not apply. 
 UNDO also takes off the last bid, whichever it is, and on a lot’s only 
 bid strikes out the bid but leaves its bidder as leader. 
 
 F-D1, F-D2. 
 console.js 108–140; relay.js 26–31. 
 Log 14:04:39.520 undo. Trace, seq 32: “not applied: 
 amount not higher”. 
 
 Met 
 
 WITHDRAWN and ENTRY ERROR act on a bid picked by name and send 
 lot.correction, with the reason and the full state. 
 F-P1, F-P2. 
 
 CR-12 
 Time 
 
 Not met 
 
 Events from the console carry the podium computer’s clock, which 
 is set by hand and was 1.402 s fast on June 11. Events from the 
 engine carry the office server’s clock and meet the rule. 
 
 R214-2, D-D1. 
 console.js 33. 
 Trace: in all 44 console events occurred_at is later than 
 receipt, by 1.27 to 1.36 s. Log 14:06:29.908 publish 
 against 28.510 receipt, one message. 
 
 Met 
 
 All times from the office server, kept to UTC by network time, with an 
 alarm at 100 ms. 
 D-P1, G-3. 
 POINTS ON WHICH A RULE AND THE GALLERY’S PRACTICE OR TERMS PULL AGAINST EACH OTHER 
 
 1.  
 CR-9 allows intake to close at fair warning; paragraph 7 of the Terms keeps it open to the hammer.  
 We close at the hammer (D-P1). 
 2.  
 CR-9 makes the result wait for the bids in flight; the saleroom wants its board within one second and does not wait for a machine.  
 The board is lit from the Gallery’s own record at 0.6 s, and the Exchange’s result follows (D-P1, D-P2). 
 3.  
 CR-5 has the system apply the Terms; paragraph 8 turns on what the auctioneer has said aloud.  
 The clerk records it with NEXT (C-P1). 
 4.  
 CR-11 asks for the state after a withdrawal; the saleroom’s practice puts the earlier bid back, and the law, as we read it, does not.  
 We leave the lot without a leader (F-P1), subject to Ms. Guzman’s view.
```
