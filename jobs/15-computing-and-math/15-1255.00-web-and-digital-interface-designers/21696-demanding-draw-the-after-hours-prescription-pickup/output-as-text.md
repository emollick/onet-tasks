# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## NightShelf\_diagram\_source/draw\_sheets.py

[Open the file](output/NightShelf_diagram_source/draw_sheets.py) · Python code, 29 KB

```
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

… (the rest is in the original file)
```

## NightShelf\_diagram\_source/README.txt

[Open the file](output/NightShelf_diagram_source/README.txt) · text, 1 KB

```
NightShelf sequence diagrams: editable source

sheets/         One text file for each sheet, in PlantUML syntax (the same kind
                of file as nightshelf_happy_path_v0.4.puml). Edit these.
sheets/style.iuml
                The version line and the waits most likely to change
                (S-19 times, payment wait, latch wait). Change them here once.
draw_sheets.py  Draws the sheets: python3 draw_sheets.py
                It writes the PDF and the svg folder, and prints a warning if a
                sheet no longer fits on 11 x 17. Needs Python 3 and reportlab.
svg/            The same sheets as drawings. Open in Inkscape or Illustrator for
                a one-off change. They are overwritten when the script runs.

The issued PDF was made by draw_sheets.py, not by PlantUML. The files are written
to open in PlantUML too, but this has not been tried, and the layout will differ.
Tables and screen sketches sit outside the @startuml blocks. PlantUML skips them.

In the files:
  "K -> P : text"        is a message; K, P, C and so on are named at the top
  <back:#FFDF94>90 s</back>  is a highlighted wait
  **S-07**               is a screen number; <b>S-16*</b> is one that must change
  ' sheet-layout: 1.2 a | 1 b c   sets the columns, their widths and what is in them
  ' lanes: 1 1.2 1       sets the gaps between the participants
```

## NightShelf\_diagram\_source/sheets/01\_order\_of\_events.puml

[Open the file](output/NightShelf_diagram_source/sheets/01_order_of_events.puml) · PUML file, 3 KB

```
' sheet-title: The pickup in order, on one page
' sheet-purpose: Read this first. It shows the order of events in plain words and says which sheet has the detail. Nothing here is left out of the later sheets.
' sheet-layout: 1.55 overview | 1 rules where key

@startuml overview
!include style.iuml
title The order of events
' lanes: 1 .8 .95 1 .9
actor "Patient" as P
participant "Kiosk App" as K
participant "LBC-24\nlocker bank" as L
participant "NightShelf Cloud" as C
participant "ScriptLedger" as S
participant "Tillbridge\nand card reader" as T
autonumber 1.1
== Find the order. Sheet 2, steps 2.1 to 2.10 ==
P -> K : Enters pickup code and date of birth
K -> C : Asks for the order
C -> S : Looks it up
S --> C : Bags, amounts, counselling mark
== Counselling, then signature. Sheet 2, and Sheet 5 for the call ==
P -> K : Says no to the offer, or talks with the pharmacist by handset
note over C,S : Nothing is locked yet, so the pharmacist's entry by phone is accepted.
P -> K : Signs
C -> S : Locks the order
rnote over C,S #DCE8F5 : **LOCK** on. 240 s, renewed once, then taken again if needed
== Card. Sheet 2. Skipped when there is nothing to pay ==
C -> T : Asks for approval of the full amount
P -> T : Presents a card at the reader
T -> C : Approved
rnote over C,T #DCEFE3 : **MONEY** approved and held in full. Not yet taken. No door has opened.
== Bags, one bay at a time, cold bag last. Sheet 3 ==
C -> K : Releases each bay
K -> L : Opens the bay
P -> L : Takes the bag, closes the door
L -> K : Door closed, bay empty
K -> C : Bag taken. Goes on to the next bay
== Charge, record, receipt. Sheet 3 ==
C -> T : Takes the amount for the bags that left
rnote over C,T #DCEFE3 : **MONEY** taken, once. The rest of the approval is let go
C -> S : Records the sale, each bag sold or held
rnote over C,S #DCE8F5 : **LOCK** off
C -> P : Text message receipt with the amount taken
@enduml

@table rules | Five rules that hold on every sheet | 0.3 6
 | Rule
**1** | No bay opens until counselling is recorded or declined, the patient has signed, and the card is approved for the full amount (or nothing is due).
**2** | The card is charged once, after the last door has closed, and only for bags that left their bays.
**3** | Once a bay is released, no lost connection, expired lock or late answer stops the patient. The records catch up afterwards.
**4** | An unknown bay is never assumed taken. The controller is asked. If it cannot say, the patient is not charged for that bag.
**5** | Drug names and prescription numbers stop at NightShelf Cloud. The kiosk, Tillbridge and the text messages never receive them.
@endtable

@table where | Where to look when a pickup goes differently | 4 1
What happens | Sheet
Code or date of birth wrong, order not available, patient stops or cancels | 4
Pharmacist call, and no answer to it | 5
Card declined, no card, cancel at the reader, payment result late or missing | 6
Bay slow to open, does not open, or controller refuses | 7
Bag left inside, door left open, door forced | 8
Connection lost, power cut | 9
Part charge, lock run out, ScriptLedger closed, bay still unknown | 10
Order C with bay 11 not opening, with amounts and clock times | 11, 12
All waits, and who is told | 13
Screens to change or add | 14
Kiosk and Cloud messages, and the record kept | 15
@endtable
```

## NightShelf\_diagram\_source/sheets/02\_normal\_1\_code\_to\_card.puml

[Open the file](output/NightShelf_diagram_source/sheets/02_normal_1_code_to_card.puml) · PUML file, 3 KB

```
' sheet-title: Normal pickup, part 1: from the code to an approved card
' sheet-purpose: Every order takes this route. An order with nothing to pay leaves it after step 2.24 and goes straight to Sheet 3. Order data reaches the kiosk only through NightShelf Cloud.
' sheet-layout: 1 a | 1 b

@startuml a
!include style.iuml
title 2A  Find the order, counselling, signature
' lanes: 1 1.2 1.3
actor "Patient" as P
participant "Kiosk App" as K
participant "NightShelf Cloud" as C
participant "ScriptLedger" as S
autonumber 2.1
P -> K : Touches Start on **S-01**
K -> P : **S-02** Pickup code
P -> K : Six digits, Next
K -> P : **S-04** Date of birth
P -> K : Date of birth, Next
K -> C : find_order (code, date of birth)
C -> S : GET /pickups?code=&dob=
S --> C : 200 Order: bags, amounts, storage, counselling mark
note over C : Cloud adds the bay of each bag from the loading record and sets the opening order: room bags first, cold bag last (R-14).
C --> K : order (session, first name, amount of each bag, total, counselling). No drug names
K -> P : **S-07** Your order
P -> K : Continue
alt counselling mark is "none", or is already "declined" or "completed"
note over K : Goes straight to **S-10**.
else "offer", and the patient says no
K -> P : **S-08** Counselling offer
P -> K : No, thank you
K -> C : counselling_declined (session)
C -> S : POST /orders/{id}/counselling result=declined
S --> C : 201 Recorded
C --> K : go_on
else "required", or "offer" and the patient says yes
ref over P,S : **Sheet 5.** The pharmacist call. Returns here when the pharmacist's entry is read. No limit on the call.
end
K -> P : **S-10** Signature
P -> K : Signs, Done
@enduml

@startuml b
!include style.iuml
title 2B  Lock the order, approve the card
' lanes: .95 1 1.35 .75 .85
actor "Patient" as P
participant "Kiosk App" as K
participant "NightShelf Cloud" as C
participant "ScriptLedger" as S
participant "Tillbridge\ngateway" as T
participant "T3 card\nreader" as R
autonumber 2.20
K -> C : signature (image)
C -> S : POST .../checkout-lock
S --> C : 201 lock_token, expires_at
rnote over C,S #DCE8F5 : **LOCK** on for <back:#FFDF94>240 s</back>. Cloud renews it once at <back:#FFDF94>210 s</back> (PUT), which makes 450 s in all. Running out: Sheet 10B.
C -> S : GET /orders/{id}
S --> C : 200 Unchanged since **S-07**
alt amount due is $0.00
note over K,S : No card stage. **S-11** and **S-12** are not shown. Go to Sheet 3.
else amount due is $0.50 or more
C -> T : POST /v2/terminal-payments: reader, amount in cents, capture=manual, reference={session}-1, Idempotency-Key. No description
T --> C : 202 id, waiting_for_card
C -> K : card_stage (amount)
K -> P : **S-11** Card payment
T -> R : Wakes the reader
P -> R : Presents a card <back:#FFDF94>max 90 s</back>
R -> T : Card read <back:#FFDF94>max 20 s</back>
note over C,T : Cloud also asks GET /v2/terminal-payments/{id} every <back:#FFDF94>5 s</back>. First answer wins. Sheet 6C. The issuer usually takes 2 to 5 s.
T -> C : Webhook payment.authorized
C --> T : 200 <back:#FFDF94>within 10 s</back>
rnote over C,T #DCEFE3 : **MONEY** approved and held in full. Not yet taken. Cloud notes approved_at. The approval lasts <back:#FFDF94>24 h</back>
C -> K : card_result (approved)
K -> P : <b>S-12*</b> Card approved <back:#FFDF94>5 s</back>
end
@enduml
```

## NightShelf\_diagram\_source/sheets/03\_normal\_2\_bays\_to\_receipt.puml

[Open the file](output/NightShelf_diagram_source/sheets/03_normal_2_bays_to_receipt.puml) · PUML file, 3 KB

```
' sheet-title: Normal pickup, part 2: from the first bay to the receipt
' sheet-purpose: The kiosk opens one bay at a time and moves on when that door is closed and that bay is read as empty. The card is charged after the last door, then the sale is recorded, then the receipt goes out.
' sheet-layout: 1.2 a | 1 b

@startuml a
!include style.iuml
title 3A  Hand over the bags
' lanes: 1.05 1.15 1.25
actor "Patient" as P
participant "Kiosk App" as K
participant "LBC-24\nlocker bank" as L
participant "NightShelf Cloud" as C
autonumber 3.1
C -> K : release (session, bay, release number). One for each bay, all sent together, in opening order
K --> C : release_received. Cloud waits <back:#FFDF94>max 60 s</back>, then Sheet 9A
loop for each bay, in opening order
K -> K : Writes "about to open" to the encrypted drive: release number, bay, txid, time
K -> P : **S-22** Opening bay 07
K -> L : OPEN bay, txid
L --> K : ACK <back:#FFDF94>max 250 ms</back>
note right : ACK means queued. It does not mean open.
L -> K : DOOR_OPEN <back:#FFDF94>max 12 s</back>
K -> P : **S-14** Bay 07 is open. Bag 1 of 3
K -> C : event: door open (bay, time)
P -> L : Takes the bag and closes the door
note right : S-15 if still open at <back:#FFDF94>45 s</back>. Sheet 8B.
L -> K : DOOR_CLOSED
L -> K : BAY_CLEAR <back:#FFDF94>max 2 s</back>
note right : Not heard in <back:#FFDF94>4 s</back>: kiosk sends STATUS?
K -> K : Writes "taken" to the drive
K -> C : event: bag taken (bay, time)
end
note over K,L : Every controller event is answered EVT_ACK with its seq. A repeat of the same seq is answered again and otherwise ignored.
K -> L : STATUS? bay=0
L --> K : All doors CLOSED. Opened bays CLEAR
K -> C : release_done (result for each bay)
K -> P : **S-17** All done. Finish, or back to **S-01** after <back:#FFDF94>45 s</back>
@enduml

@startuml b
!include style.iuml
title 3B  Charge, record, receipt
' lanes: .9 1.1 1.15
actor "Patient" as P
participant "NightShelf Cloud" as C
participant "ScriptLedger" as S
participant "Tillbridge\ngateway" as T
autonumber 3.30
note over P,T : The patient does not wait for any of this. **S-17** is already up. It runs the same way if the patient has left.
alt an amount is due for the bags taken
C -> T : POST /v2/terminal-payments/{id}/capture amount = sum of the bags taken, Idempotency-Key {session}-cap
T --> C : 200 captured
rnote over C,T #DCEFE3 : **MONEY** taken. Done in seconds as a rule, and always before <back:#FFDF94>22 h</back> from approval. Sheet 10D.
else $0.00 is due
note over C,T : No call to Tillbridge.
end
C -> S : POST /orders/{id}/sale
note over C,S
client_ref = session. A repeat does not post twice
lock_token, while the lock is in force
signature_ref
payment_id (left out when nothing was collected)
amount_collected = sum of the bags sold
lines = every bag: sold, or held
end note
S --> C : 201 Posted
rnote over C,S #DCE8F5 : **LOCK** off. Posting the sale releases it.
C -> P : Text message receipt: bags taken, amount collected. No drug names
note over P,T : **Why the sale is last.** ScriptLedger takes one sale per order and it must list every bag as sold or held. That is not known until the last door has closed.
note over P,T : **Receipt.** It follows the capture. If ScriptLedger is slow to take the sale, the receipt does not wait for it.
@enduml
```

## NightShelf\_diagram\_source/sheets/04\_order\_not\_found\_or\_stopped.puml

[Open the file](output/NightShelf_diagram_source/sheets/04_order_not_found_or_stopped.puml) · PUML file, 4 KB

```
' sheet-title: The order is not found, is not available, or the patient stops
' sheet-purpose: Everything on this sheet happens before a card is approved. No bay has opened and nobody has been charged.
' sheet-layout: 1.12 a | 1.25 b | .84 c d

@startuml a
!include style.iuml
title 4A  Code or date of birth is wrong
' lanes: 1 1.05 1.1
actor "Patient" as P
participant "Kiosk App" as K
participant "NightShelf Cloud" as C
participant "ScriptLedger" as S
autonumber 4.1
P -> K : Code (**S-02**) and date of birth (**S-04**)
K -> C : find_order
opt the code is already locked (ScriptLedger is not asked)
C --> K : code_locked
K -> P : **S-06** Code locked
end
C -> S : GET /pickups
alt no order has this code
S --> C : 404 code_unknown
C --> K : code_unknown
K -> P : **S-03** Code not found
P -> K : Try again. Back to **S-02**
note over K,C : Not counted as a failed try. There is no order behind the code to protect.
else wrong date of birth, 1st or 2nd failed try on this code
S --> C : 422 dob_mismatch. Cloud adds one failed try
C --> K : dob_mismatch
K -> P : **S-05** Date of birth wrong
P -> K : Try again. Back to **S-04**
else wrong date of birth, 3rd failed try
S --> C : 422 dob_mismatch
C -> C : Locks the code until the pharmacy next opens (R-03)
C --> K : code_locked
K -> P : **S-06** Code locked
note over C #E9E2F2 : **MORNING LIST** code locked: order number, time
end
note over K,C : Failed tries are kept in Cloud and carry over from one session to the next.
@enduml

@startuml b
!include style.iuml
title 4B  The order cannot be handed over tonight
' lanes: .95 1 1.12 .8
actor "Patient" as P
participant "Kiosk App" as K
participant "NightShelf Cloud" as C
participant "ScriptLedger" as S
actor "On-call\npharmacist" as H
autonumber 4.31
alt the order is not ready in will-call
C -> S : GET order, or POST lock
S --> C : Not in_will_call, or 409 order_changed
C --> K : not_available
K -> P : **S-20** Not available
C -[#A03325]> H : **Page** order number, reason
else the order is locked by someone else
C -> S : POST lock
S --> C : 423 already_locked
note over K,S : Tries every <back:#FFDF94>5 s for 30 s</back>, then 4.33 to 4.35. If the lock is our own from an earlier session, Cloud releases it first with the saved token.
else the amount due is $0.01 to $0.49
note over K,S : As 4.33 to 4.35. Tillbridge takes nothing under 50 cents, and R-10 allows no release without a card approval. Checked at step 2.8.
else bags or amounts changed since **S-07**
C -> S : DELETE lock
C --> K : order_changed
K -> P : **S-07** new total
note over P,S : The patient sees the new amount and signs again.
else ScriptLedger is closed, <back:#FFDF94>02:00 to 02:20</back>, or does not answer
C -> S : Any call before the card
S --> C : 503 maintenance
K -> P : **S-21** Out of service
note over K,S : Cloud asks again every <back:#FFDF94>60 s</back>. The kiosk returns to **S-01** by itself when calls are answered. Nobody is paged.
end
@enduml

@startuml c
!include style.iuml
title 4C  The patient stops touching the screen
' lanes: 1 1.1
actor "Patient" as P
participant "Kiosk App" as K
participant "NightShelf Cloud" as C
autonumber 4.51
note over P,C : Nobody touches the screen for <back:#FFDF94>$idle s</back>
K -> P : **S-19** More time
alt patient touches "Yes, keep going"
K -> P : The same screen
else no answer in <back:#FFDF94>$idle_answer s</back>
K -> C : end_idle
K -> P : **S-01** Start
note over K,C : Cloud releases the lock if one is on (DELETE).
end
note over P,C
**Runs on** S-02, S-03, S-04, S-05, S-07, S-08, S-10 (after a call: 5A), S-13, S-23.
**Does not run on** S-09 (on the phone), S-11 and S-12 (at the reader), S-14, S-15, S-16 and S-22 (at the locker).
**End screens** S-06, S-17, S-18, S-20 and S-24 go to S-01 after <back:#FFDF94>45 s</back> without asking. A handset call is not cut off.
end note
@enduml

@startuml d
!include style.iuml
title 4D  The patient presses Cancel on S-07 or S-13
' lanes: 1 1.1
actor "Patient" as P
participant "Kiosk App" as K
participant "NightShelf Cloud" as C
autonumber 4.71
P -> K : Cancel
K -> C : cancel
C --> K : canceled
K -> P : **S-18** Canceled
note over P,C : Cloud releases the lock if one is on (DELETE). Nobody is paged. The order stays in will-call and the same code works again. Cancel on **S-09**: Sheet 5B. On **S-11**: Sheet 6B.
@enduml
```

## NightShelf\_diagram\_source/sheets/05\_counselling.puml

[Open the file](output/NightShelf_diagram_source/sheets/05_counselling.puml) · PUML file, 3 KB

```
' sheet-title: Counselling with the on-call pharmacist
' sheet-purpose: Used when counselling is required, or when the patient accepts the offer on S-08. The order is not locked during the call, because ScriptLedger refuses the pharmacist's entry while a lock is on.
' sheet-layout: 1.25 a | 1 b

@startuml a
!include style.iuml
title 5A  The call, and how the kiosk moves on by itself
' lanes: 1 1.1 1.15 1
actor "Patient" as P
participant "Kiosk App" as K
participant "NightShelf Cloud" as C
participant "ScriptLedger" as S
actor "On-call\npharmacist" as H
autonumber 5.1
note over P,K : If the mark is "offer": the patient has touched Yes on **S-08**. If "required": S-08 is not shown.
K -> P : **S-09** Counselling call. Pick up the handset
K -> C : counselling_wait (session)
P -> H : Lifts the handset. It rings the on-call mobile over the phone network, outside our systems
rnote over C,S #DCE8F5 : **LOCK** off. It must stay off until the entry is in. See step 2.21.
loop every <back:#FFDF94>5 s</back>, until counselling = completed. No limit on the call (R-08)
C -> S : GET /orders/{id}
S --> C : 200 counselling = required, or offer
end
P <-> H : They talk. Longest of the March sessions: 611 s
H -> S : Enters counselling completed, in the ScriptLedger phone app
S --> H : Accepted, because no lock is on
C -> S : GET /orders/{id} (next turn of the loop)
S --> C : 200 counselling = completed
C -> K : counselling_done
K -> P : **S-10** Signature
note over P,H : The screen changes about <back:#FFDF94>5 s</back> after the pharmacist saves, with no touch from the patient. **The patient may still be on the phone**, so after a call the <back:#FFDF94>$idle s</back> of **S-19** does not start on **S-10** until the first touch, or after <back:#FFDF94>5 min</back>. Nobody is timed out while listening.
note over P,H : **S-09** shows no name, amount or medicine. If a patient walks away from it, the next person can press Cancel and start.
@enduml

@startuml b
!include style.iuml
title 5B  No answer, or the patient does not want to wait
' lanes: 1 1.2 1
actor "Patient" as P
participant "Kiosk App" as K
participant "NightShelf Cloud" as C
actor "On-call\npharmacist" as H
autonumber 5.31
P -> K : Cancel on **S-09**
K -> C : cancel (session, S-09)
alt counselling is still not completed
C -> C : Stops asking ScriptLedger
C --> K : canceled
K -> P : **S-18** Canceled
C -[#A03325]> H : **Page** patient left without counselling, order number, time
note over K,H : Paged because the patient may be standing there after a call nobody heard. The order stays in will-call and the same code works again.
else the pharmacist's entry arrived at the same moment
C --> K : canceled
K -> P : **S-18** Canceled
note over K,H : Cancel wins. Next time the code is entered, the mark is already "completed" and the call is skipped.
end
|||
note over P,H : **ScriptLedger closes for maintenance during the call (02:00 to 02:20).** The call goes on and **S-09** stays up. Cloud keeps asking every <back:#FFDF94>5 s</back> and moves on when the entry can be read.
note over P,H : **The kiosk loses its connection during the call.** **S-09** stays up with no limit. When the connection returns, Cloud sends the present state and the kiosk moves on from there.
@enduml
```

## NightShelf\_diagram\_source/sheets/06\_card\_problems.puml

[Open the file](output/NightShelf_diagram_source/sheets/06_card_problems.puml) · PUML file, 4 KB

```
' sheet-title: The card is declined, not presented, canceled, or its result is missing
' sheet-purpose: No bay is released on this sheet. Each ends with the patient not charged. The reader shows its own messages (Present card, Processing, Approved, Declined) and these cannot be changed.
' sheet-layout: 1 a b | 1 c d

@startuml a
!include style.iuml
title 6A  Declined, or no card presented
' lanes: 1 1.1 1.2
actor "Patient" as P
participant "Kiosk App" as K
participant "NightShelf Cloud" as C
participant "Tillbridge\nand reader" as T
autonumber 6.1
alt declined
T -> C : payment.declined
C -> K : card_result (declined)
K -> P : **S-13** Card declined
P -> K : Try again
K -> C : next_payment
C -> T : A new payment, as 2.25, with a new Idempotency-Key and reference {session}-2 or -3
note over P,T : **Third decline (R-11):** <b>S-13*</b> has no "Try again". Cancel leads to **S-18**. Cloud releases the lock and **pages** the pharmacist.
else no card in <back:#FFDF94>90 s</back>
T -> C : payment.expired
C -> K : card_result (expired)
K -> P : **S-19** More time
note over P,T : "Yes" starts a new payment. It does not use up one of the three tries. No answer in <back:#FFDF94>$idle_answer s</back>: **S-01**, and the lock is released.
end
@enduml

@startuml b
!include style.iuml
title 6B  Cancel is pressed on S-11
' lanes: 1 1.1 1.2
actor "Patient" as P
participant "Kiosk App" as K
participant "NightShelf Cloud" as C
participant "Tillbridge\nand reader" as T
autonumber 6.21
P -> K : Cancel
K -> C : cancel (session, S-11)
C -> T : POST /v2/terminal-payments/{id}/cancel
alt no card had been presented
T --> C : 200 canceled
else a card had already been presented
T --> C : 409 card_presented
C -> K : please_wait. **S-11** stays, Cancel removed
T -> C : Result <back:#FFDF94>max 20 s</back>
C -> T : If authorized: POST .../void. The hold goes within minutes
end
C --> K : canceled. Lock released
K -> P : **S-18** Canceled
note over P,T : If Cloud has already sent the releases, it refuses the cancel and the pickup goes on at **S-12**.
@enduml

@startuml c
!include style.iuml
title 6C  The result is late, or never comes
' lanes: .9 1 1.35 .85
actor "Patient" as P
participant "Kiosk App" as K
participant "NightShelf Cloud" as C
participant "Tillbridge\ngateway" as T
actor "On-call\npharmacist" as H
autonumber 6.41
loop every <back:#FFDF94>5 s</back> from 2.26, until the status is authorized or final
C -> T : GET /v2/terminal-payments/{id}
T --> C : 200 status
end
alt the webhook or the GET gives the result
note over P,H : First one wins. The other is answered 200 and dropped, by event_id and status. An event that would move a payment backward is ignored.
else no result <back:#FFDF94>$no_result s</back> after the payment was created
C -> K : card_result (not known)
K -> P : **S-18** Canceled. You have not been charged
C -[#A03325]> H : **Page** patient at kiosk without medicine, payment result missing
rnote over C,T #DCEFE3 : **MONEY** not known. Cloud asks again every <back:#FFDF94>60 s</back>
C -> T : When it shows authorized: POST .../void. When waiting_for_card: POST .../cancel
note over P,H : Cloud releases the lock. No bay opens on a late approval, as the patient may have gone.
end
note over P,H : **"No connection" on the reader:** the issuer may still have approved. **S-11** stays up and this panel decides. $no_result s is 90 s for the card, 20 s for processing and two more questions.
@enduml

@startuml d
!include style.iuml
title 6D  The payment cannot be started
' lanes: .9 1 1.35 .85
actor "Patient" as P
participant "Kiosk App" as K
participant "NightShelf Cloud" as C
participant "Tillbridge\ngateway" as T
actor "On-call\npharmacist" as H
autonumber 6.61
C -> T : POST /v2/terminal-payments
T --> C : 409 reader_busy, 5xx, or no answer
note over K,T : 409: cancel our own leftover payment on this reader, if there is one. 5xx or no answer: same Idempotency-Key, so there is never a second payment. Tried every <back:#FFDF94>5 s for 30 s</back>. On giving up, Cloud finds the payment by its reference and cancels or voids it.
opt still refused after <back:#FFDF94>30 s</back>
C -> K : not_available. Lock released
K -> P : **S-20** Not available
C -[#A03325]> H : **Page** order number, card service not working
end
@enduml
```

## NightShelf\_diagram\_source/sheets/07\_bay\_does\_not\_open.puml

[Open the file](output/NightShelf_diagram_source/sheets/07_bay_does_not_open.puml) · PUML file, 4 KB

```
' sheet-title: A bay is slow to open, or does not open
' sheet-purpose: The kiosk waits for the controller's own answer, which can take 12 seconds. The November build gave up at 5 seconds. It marked 16 of 240 bench openings as failed, and 12 of those bays had opened.
' sheet-layout: 1.35 a | 1 b bench

@startuml a
!include style.iuml
title 7A  Three ways an opening can end
' lanes: 1.15 1.25 1 .85
actor "Patient" as P
participant "Kiosk App" as K
participant "LBC-24\nlocker bank" as L
participant "NightShelf Cloud" as C
actor "On-call\npharmacist" as H
autonumber 7.1
K -> P : **S-22** Opening bay 11
K -> L : OPEN bay=11, txid
L --> K : ACK
note over K,L : The controller pulses the latch at 0 s, <back:#FFDF94>4 s</back> and <back:#FFDF94>8 s</back>, and stops when the door moves. The kiosk does not send a second OPEN.
alt DOOR_OPEN arrives
L -> K : DOOR_OPEN <back:#FFDF94>max 12 s</back>
K -> P : **S-14** Bay 11 is open. Carry on at step 3.9
else LATCH_FAIL arrives
L -> K : LATCH_FAIL <back:#FFDF94>at 12 s</back>
K -> L : EVT_ACK, then STATUS? bay=11
L --> K : door=CLOSED, bay=OCCUPIED
K -> P : <b>S-16*</b> Bay 11 did not open <back:#FFDF94>10 s</back>
K -> C : event: not opened (bay, door, bay state, time)
C -[#A03325]> H : **Page** patient at kiosk, bay 11 did not open. Bag, door state, time
note over P,H : The bag is **held** and will not be charged. The kiosk goes on to the next bay, if there is one (R-16). After the last bay it shows **S-24**: how many bags were taken, the amount, and the handset line.
else neither has arrived by <back:#FFDF94>$latch_host s</back>
K -> L : STATUS? bay=11
L --> K : STATUS
note over P,H
**door=OPEN**  The event was lost. Treat as DOOR_OPEN and show S-14. This happened 3 times in 240.
**door=CLOSED, bay=CLEAR**  The patient has already taken the bag and shut the door. Treat as taken.
**door=CLOSED, bay=OCCUPIED**  Treat as LATCH_FAIL.
**No answer**  As 7.26 and 7.27.
end note
end
note over P,H : **Last check.** STATUS? bay=0 at step 3.15 reads every bay once more before the charge. If a bay marked "not opened" now reads CLEAR, the result is "taken" and it is charged.
@enduml

@startuml b
!include style.iuml
title 7B  The controller refuses, or does not answer
' lanes: .8 1.3 1
actor "Patient" as P
participant "Kiosk App" as K
participant "LBC-24\nlocker bank" as L
participant "NightShelf Cloud" as C
autonumber 7.21
alt no ACK or NAK in <back:#FFDF94>250 ms</back>
K -> L : OPEN again with the **same** txid, up to 3 sends in all
note over K,L : The same txid within <back:#FFDF94>120 s</back> is answered ACK and not carried out twice.
else NAK 07, a door is open or an OPEN is running
K -> L : STATUS? bay=0
K -> P : **S-15** for the bay that is open. Limits as Sheet 8B
K -> L : When it is closed: OPEN with a **new** txid
else NAK 09, supply voltage low
K -> L : After <back:#FFDF94>5 s</back>: OPEN with a new txid, once. Then as LATCH_FAIL
else NAK 04, or no answer to OPEN and STATUS?
K -> C : event: controller not answering
K -> P : <b>S-16*</b> once, then **S-24**
note over K,C : Bays not yet opened are held. Cloud pages the pharmacist. The kiosk then shows **S-21** until HELLO and STATUS? are answered.
end
@enduml

@table bench | What the March bench log shows (240 openings, firmware 2.3) | 4 1.1 1.1 2.6
Outcome | All | Cold bays 21 to 24 | Seen by the 5-second build as
Opened on pulse 1, by 1.1 s | 205 | 32 | Opened
Opened on pulse 2, 4.3 to 4.9 s | 19 | 11 | Opened
Opened on pulse 3, 8.3 to 9.1 s | 9 | 7 | **Failed**
Opened, but the DOOR_OPEN event was lost | 3 | 1 | **Failed**
Did not open (LATCH_FAIL, 12.0 to 12.1 s) | 4 | 0 | Failed
**True failures** | **1.7%** | **0%** | Bay 11: 3 of its 11. Bay 17: 1 of its 6
@endtable
```

## NightShelf\_diagram\_source/sheets/08\_bag\_left\_door\_open.puml

[Open the file](output/NightShelf_diagram_source/sheets/08_bag_left_door_open.puml) · PUML file, 4 KB

```
' sheet-title: The bag is left inside, the door is left open, or a door is forced
' sheet-purpose: The bay sensor is off while a door is open, so a bag can be counted as taken only after its door has closed. The next bay cannot open until then either (NAK 07).
' sheet-layout: 1.12 a | 1 b c

@startuml a
!include style.iuml
title 8A  The door is closed with the bag still inside (R-15)
' lanes: 1 1.15 1.2 .85
actor "Patient" as P
participant "Kiosk App" as K
participant "LBC-24\nlocker bank" as L
participant "NightShelf Cloud" as C
actor "On-call\npharmacist" as H
autonumber 8.1
L -> K : DOOR_CLOSED
L -> K : BAY_OCCUPIED <back:#FFDF94>max 2 s</back>
K -> C : event: bag left inside (bay, time)
K -> P : **S-23** Your bag is still in bay 07
alt patient touches "Open it again"
K -> C : reopen (session, bay)
C --> K : release (same session and bay, new release number) <back:#FFDF94>max 30 s</back>
K -> L : OPEN with a **new** txid
note over K,L : With the old txid the controller would answer ACK and do nothing, for <back:#FFDF94>120 s</back>.
L -> K : DOOR_OPEN, DOOR_CLOSED, then
alt BAY_CLEAR
K -> C : event: bag taken
else BAY_OCCUPIED a second time
K -> C : event: bag left inside, 2nd time
C -[#A03325]> H : **Page** bag may be stuck
note over K,H : The bag is **held** and not charged. No third opening. The page gives bay, bag, door closed, sensor occupied, time.
end
else patient touches "Leave it here"
K -> C : event: bag refused
note over C #E9E2F2 : **MORNING LIST** bag held at patient's choice, not charged
else no touch
note over K,C : **S-19** as Sheet 4C. If unanswered, this bag is held, no further bay opens, and Cloud settles for the bags already taken. **MORNING LIST.**
end
note over P,H : If any bag was not taken, the last screen is **S-24**, not **S-17**. If no new release comes in <back:#FFDF94>30 s</back> (connection lost), the bag is held, **S-24** is shown, and Cloud pages when the kiosk is back.
@enduml

@startuml b
!include style.iuml
title 8B  The door is left open
' lanes: .95 1.15 1.2 .95
actor "Patient" as P
participant "Kiosk App" as K
participant "LBC-24\nlocker bank" as L
participant "NightShelf Cloud" as C
actor "On-call\npharmacist" as H
autonumber 8.31
L -> K : DOOR_AJAR <back:#FFDF94>45 s</back> after opening
K -> P : **S-15** Close the door. Also spoken
L -> K : DOOR_AJAR again <back:#FFDF94>105 s</back>
K -> C : event: door still open
C -[#A03325]> H : **Page** door open
L -> K : DOOR_AJAR again <back:#FFDF94>165 s</back>
K -> C : event: stopped. Bays not yet opened are held
note over P,H : **S-15** stays up until the door closes, however long that takes. The kiosk keeps its own clock from DOOR_OPEN and asks STATUS? every <back:#FFDF94>10 s</back>, so a lost event changes nothing. The page gives bay, bag, time opened, and whether the column is cold (a cold column warms about 1 degree C a minute).
alt door closes before <back:#FFDF94>165 s</back>
note over P,H : BAY_CLEAR or BAY_OCCUPIED follows. Carry on as Sheet 3 or 8A, with the next bay.
else door closes later
note over P,H : The bay is read, then **S-17** or **S-24**. Cloud settles. No further bay opens, as the patient may have gone.
else door does not close
note over P,H : The bay is unknown. Nothing is charged yet. Sheet 10D.
end
@enduml

@startuml c
!include style.iuml
title 8C  A door opens that nobody released
' lanes: .95 1.15 1.2 .95
actor "Patient" as P
participant "Kiosk App" as K
participant "LBC-24\nlocker bank" as L
participant "NightShelf Cloud" as C
actor "On-call\npharmacist" as H
autonumber 8.51
L -> K : DOOR_OPEN with no OPEN outstanding
K -> C : event: door forced (bay, time)
C -[#A03325]> H : **Page** at once. Bay, bag, time
K -> P : **S-15** Please close the door
note over K,C : No payment is touched. After the door closes, the bay reading goes to the pharmacist and the Morning List.
@enduml
```

## NightShelf\_diagram\_source/sheets/09\_connection\_and\_power.puml

[Open the file](output/NightShelf_diagram_source/sheets/09_connection_and_power.puml) · PUML file, 4 KB

```
' sheet-title: The connection is lost, or the power fails
' sheet-purpose: In the February survey the router dropped nine times in fourteen days: six under 30 seconds, the longest 11 minutes. The kiosk writes every step to its encrypted drive before acting on it (R-18).
' sheet-layout: 1.05 a | .95 b | 1 c

@startuml a
!include style.iuml
title 9A  Connection lost before any bay is released
' lanes: .85 1.35 .9
actor "Patient" as P
participant "Kiosk App" as K
participant "NightShelf Cloud" as C
participant "Tillbridge /\nScriptLedger" as T
autonumber 9.1
K ->x C : ping every <back:#FFDF94>5 s</back>
note over P,C : No answer for <back:#FFDF94>10 s</back> means the connection is down. The present screen stays up and the kiosk tries again every <back:#FFDF94>5 s</back>.
alt back within <back:#FFDF94>60 s</back>
K -> C : resume (session, last event number)
C --> K : session_state. The kiosk goes to that step: approved, declined, or release
else still down after <back:#FFDF94>60 s</back>
K -> K : Writes "session closed, nothing opened" to the drive
K -> P : **S-21** Out of service
note over P,C : **S-21** stays until the connection is back. From now on the kiosk refuses any release for that session. A bay never opens for a patient who has left.
== Meanwhile in Cloud ==
note over K,T : Card approved, but no release_received in <back:#FFDF94>60 s</back>: **page** the pharmacist, patient at kiosk without medicine, kiosk offline. Do not void yet. Card not read yet: cancel the payment.
== When the connection returns ==
K -> C : resume (session closed, nothing opened)
C -> T : POST .../void (or cancel)
C -> T : DELETE checkout-lock
C -> P : Text, if a card was approved: you have not been charged
K -> P : **S-01** Start
end
note over P,T : Exception: on **S-09** there is no <back:#FFDF94>60 s</back> limit. Nothing is locked or charged there.
@enduml

@startuml b
!include style.iuml
title 9B  Connection lost after the bays are released
' lanes: .85 1.35 .95
actor "Patient" as P
participant "Kiosk App" as K
participant "NightShelf Cloud" as C
actor "On-call\npharmacist" as H
autonumber 9.31
C -> K : release for each bay
K --> C : release_received
K ->x C : Connection lost
note over P,C : The kiosk already holds every release it needs. It opens the bays as on Sheet 3. The patient sees no difference.
K -> K : Writes each step to the drive with its time and event number
K -> P : **S-17** or **S-24**
alt connection back within <back:#FFDF94>15 min</back> of the last message
K -> C : Every event not yet answered, in order, with the original times
C --> K : event_saved, one by one
note over K,H : Repeats are dropped by session and event number. Charge, sale and receipt as Sheet 3B. The receipt is late. Nobody is paged.
else silent for <back:#FFDF94>15 min</back>
C -[#A03325]> H : **Page** kiosk silent
note over K,H : The page gives bays, bags, and the time of the last event. <back:#FFDF94>15 min</back> is longer than the longest outage in the survey (11 min). From here see Sheet 10D.
end
@enduml

@startuml c
!include style.iuml
title 9C  Power cut while bays are being opened
' lanes: .85 1.3 1.1
actor "Patient" as P
participant "Kiosk App" as K
participant "LBC-24\nlocker bank" as L
participant "NightShelf Cloud" as C
autonumber 9.51
note over P,L : The screen goes dark. Latches stay locked. An open door stays open. The controller forgets its events.
K -> K : Restarts and reads the drive: release, bay, txid, last step written
K -> L : HELLO, then STATUS? bay=0
L --> K : Door and bay state of all 24 bays
alt "about to open" was written, and no result
note over P,C
**CLOSED, CLEAR**  taken
**CLOSED, OCCUPIED**  not taken, held
**OPEN, UNREAD**  S-15, then read the bay once it is closed (8B)
end note
else no OPEN was sent for a bay
note over P,C : Not taken, held.
end
note over P,C : **The kiosk never repeats an OPEN after a restart.** A door that opened before the cut could open twice, or open for nobody.
K -> C : resume, then every event not yet answered, then release_done
K -> P : **S-17** or **S-24**
note over P,C : **S-17** if every bag was taken. Otherwise **S-24** with the handset line, and Cloud **pages** the pharmacist. Cloud then settles as Sheet 10A.
note over P,C : **No open session on the drive:** straight to **S-01**. **Cut before any release:** the kiosk reports "session closed, nothing opened", as 9.6. If Cloud hears nothing for <back:#FFDF94>15 min</back> after a release, it pages as 9B.
@enduml
```

## NightShelf\_diagram\_source/sheets/10\_settling.puml

[Open the file](output/NightShelf_diagram_source/sheets/10_settling.puml) · PUML file, 4 KB

```
' sheet-title: Settling the money and the record when something went differently
' sheet-purpose: Cloud does this work after the patient has finished. It retries by itself and pages nobody for a retry. The pharmacist is asked only when a bag is unaccounted for.
' sheet-layout: 1 a b | 1 c d

@startuml a
!include style.iuml
title 10A  Not every bag was taken
' lanes: 1.1 1.25
participant "NightShelf Cloud" as C
participant "ScriptLedger" as S
participant "Tillbridge\ngateway" as T
autonumber 10.1
note over C,T : Starts when every bay in the order is known: taken, or held.
alt amount due for the bags taken is more than $0.00
C -> T : POST .../capture amount = sum of the bags taken
T --> C : 200 captured
rnote over C,T #DCEFE3 : **MONEY** only that sum is taken. Tillbridge lets go of the remainder at the same time. One capture per approval.
C -> S : POST /sale: lines sold and held, amount_collected = the same sum
else amount due for the bags taken is $0.00, or none was taken
C -> T : POST .../void, if a card was approved
C -> S : POST /sale: lines sold and held, amount_collected 0, no payment_id
note over C,T : Example: order D if bay 18 fails. The bag in bay 09 costs $0.00, so the $62.80 approval is voided.
end
S --> C : 201. Held bags stay in will-call under a new order number
note over C,T : The receipt text gives the amount collected and says how many bags are held at the pharmacy.
@enduml

@startuml b
!include style.iuml
title 10B  The lock runs out
' lanes: 1.1 1.25
participant "NightShelf Cloud" as C
participant "ScriptLedger" as S
participant "Tillbridge\ngateway" as T
autonumber 10.21
C -> S : PUT checkout-lock, once, at <back:#FFDF94>210 s</back>. New expiry 240 s later
C -> S : At <back:#FFDF94>450 s</back>, if still needed: POST checkout-lock again
alt 201 locked again
note over C,T : Carry on. Compare the order with **S-07** as at step 2.24.
else 409, 423 or 503, and no bay released yet
C -> T : POST .../void, or cancel
note over C,T : **S-18** You have not been charged. **Page:** order number, reason.
else 409, 423 or 503, and a bay has been released
note over C,T : The handover is not stopped.
C -> S : POST /sale with release_ref in place of lock_token
S --> C : 202 Late sale, listed for the pharmacist's review
end
@enduml

@startuml c
!include style.iuml
title 10C  The charge or the sale is not accepted
' lanes: 1.1 1.25
participant "NightShelf Cloud" as C
participant "ScriptLedger" as S
participant "Tillbridge\ngateway" as T
autonumber 10.41
alt capture: 5xx or no answer
C -> T : Again with the same Idempotency-Key, after <back:#FFDF94>5 s</back>, then every <back:#FFDF94>5 min</back>
note over C,T #E9E2F2 : **MORNING LIST** if not accepted after <back:#FFDF94>60 min</back>. Retries go on. The sale and the receipt wait for the charge.
else sale: 503 (02:00 to 02:20) or no answer
C -> S : Again with the same client_ref every <back:#FFDF94>5 min</back>. release_ref if the lock has run out
note over C,T #E9E2F2 : **MORNING LIST** if not accepted after <back:#FFDF94>60 min</back>. Retries go on. The receipt has already gone.
else capture 409 not_authorized, sale 409 already_sold or 422 amount_mismatch
note over C,T #E9E2F2 : **MORNING LIST** at once, no retry. Each bay, bag, door event, time, amount approved, amount taken
end
@enduml

@startuml d
!include style.iuml
title 10D  A bay is still unknown
' lanes: 1.1 1.1 1
participant "NightShelf Cloud" as C
participant "ScriptLedger" as S
participant "Tillbridge\ngateway" as T
actor "On-call\npharmacist" as H
autonumber 10.61
note over C,H : The pharmacist has been paged already (8B or 9B), with bay, bag, last door event and time. Nothing is charged while a bay is unknown.
alt the kiosk reports, or the door closes
note over C,H : The controller's reading settles it. Go to 10A.
else the pharmacist settles it in the NightShelf console (R-22)
H -> C : For each bay: bag taken, or not taken
note over C,H : Go to 10A. If the kiosk later reports something different: **MORNING LIST**, with both accounts.
else still unknown <back:#FFDF94>22 h</back> after approval
C -> T : Capture for the bags known to be taken. If none, void
C -> S : POST /sale: unknown bag entered as held
note over C,H #E9E2F2 : **MORNING LIST** "not confirmed, look in bay". Bay, bag, last door event, time, amount not charged
end
note over C,H : **Why not leave it for the morning.** The approval lapses at <back:#FFDF94>24 h</back> and cannot be extended. From Saturday 13:00 to Monday 08:30 is 43.5 h, so a Saturday approval can lapse before staff see the Morning List.
@enduml
```

## NightShelf\_diagram\_source/sheets/11\_example\_order\_C\_part\_1.puml

[Open the file](output/NightShelf_diagram_source/sheets/11_example_order_C_part_1.puml) · PUML file, 3 KB

```
' sheet-title: Worked example, part 1: order C, from the code to an approved $49.15
' sheet-purpose: Sample order C (NS-20422) from the scope document. Three bags, counselling mark "offer", which this patient declines. Clock times, session, payment and lock numbers are made up for the example.
' sheet-layout: 1.45 a | 1 order events

@startuml a
!include style.iuml
title 11A  19:40:00 to 19:42:00
' lanes: 1.15 1.1 1.15 .9
actor "Patient\nMaria" as P
participant "Kiosk App" as K
participant "NightShelf Cloud" as C
participant "ScriptLedger" as S
participant "Tillbridge\nand reader" as T
autonumber 11.1
P -> K : 19:40:00  Start. Code on **S-02**, date of birth on **S-04**
K -> C : 19:40:39  find_order
C -> S : GET /pickups?code=&dob=
S --> C : 200 NS-20422, offer, amount_due 49.15
C --> K : order (ns-sess-4b7e12, 3 bags: 10.00, 4.15, 35.00)
K -> P : 19:40:41  **S-07** 3 bags ready. Amount due $49.15
P -> K : 19:41:01  Continue
K -> P : **S-08** Counselling offer
P -> K : 19:41:10  No, thank you
K -> C : counselling_declined
C -> S : POST .../counselling result=declined
S --> C : 201
K -> P : **S-10** Signature
P -> K : 19:41:29  Signs, Done
K -> C : signature
C -> S : 19:41:30  POST .../checkout-lock
S --> C : 201 lk_9Rt4, expires 19:45:30
rnote over C,S #DCE8F5 : **LOCK** on. Renewal would be due at 19:45:00. It is not needed.
C -> S : GET /orders/NS-20422
S --> C : 200 Amounts unchanged
C -> T : 19:41:31  POST /v2/terminal-payments amount=4915, capture=manual, reference=ns-sess-4b7e12-1
T --> C : 202 tp_83c1f0, waiting_for_card
K -> P : **S-11** Amount due $49.15
P -> T : 19:41:54  Presents a card at the reader
T -> C : 19:41:59  payment.authorized 4915
rnote over C,T #DCEFE3 : **MONEY** $49.15 approved and held. $0.00 taken. The approval lapses at 19:41:59 tomorrow.
K -> P : 19:42:00  <b>S-12*</b> Card approved
@enduml

@table order | Order C as ScriptLedger returns it, and as the kiosk opens it | 1.5 1.1 1.2 1.7 1.2 | 9.6
Bag | Bay | Amount due | Opened | On screen
NS-20422-1 | 22 (cold) | $35.00 | Third, cold is last | Bag 3 of 3
NS-20422-2 | 07 | $10.00 | First | Bag 1 of 3
NS-20422-3 | 11 | $4.15 | Second | Bag 2 of 3
**Total** | | **$49.15** | |
@endtable

@table events | What to notice | .25 5 | 9.8
 | 
1 | ScriptLedger lists the cold bag first. The kiosk opens it last (R-14), so "Bag 1 of 3" on the screen is not bag 1 in ScriptLedger. Records always use the bag number NS-20422-n and the bay.
2 | Counselling declined is posted at 19:41:10, before the lock at 19:41:30. The other way round ScriptLedger would answer 423.
3 | The payment carries our session number as its reference and no description. Tillbridge prints the description on receipts and puts it in the files sent to the bank.
4 | Amounts are in cents for Tillbridge (4915) and in dollars for ScriptLedger (49.15).
5 | The bag numbers -1, -2 and -3 follow the pattern in ScriptLedger's own example (NS-20411-1).
6 | If this patient had said yes to counselling, Sheet 5 would come between 11.9 and 11.13, and everything from there would be later by the length of the call.
@endtable
```

## NightShelf\_diagram\_source/sheets/12\_example\_order\_C\_part\_2.puml

[Open the file](output/NightShelf_diagram_source/sheets/12_example_order_C_part_2.puml) · PUML file, 3 KB

```
' sheet-title: Worked example, part 2: bay 11 does not open, $45.00 is charged
' sheet-purpose: Bays 07 and 22 open and Maria takes both bags. Bay 11 fails. She is charged $10.00 + $35.00 = $45.00. The $4.15 bag stays in bay 11 and is not charged. EVT_ACK frames and drive writes are as Sheet 3 and are left out here.
' sheet-layout: 1.3 a | 1 b money sale told list

@startuml a
!include style.iuml
title 12A  The three bays
' lanes: 1.2 1.2 1.05 .95
actor "Patient\nMaria" as P
participant "Kiosk App" as K
participant "LBC-24\nlocker bank" as L
participant "NightShelf Cloud" as C
actor "On-call\npharmacist" as H
autonumber 12.1
C -> K : 19:42:00  release 5101 bay 07, 5102 bay 11, 5103 bay 22
== Bay 07, $10.00 ==
K -> P : 19:42:05  **S-22** Opening bay 07
K -> L : OPEN bay=07 txid=3A01
L -> K : 19:42:06  DOOR_OPEN
K -> P : **S-14** Bay 07 is open. Bag 1 of 3
P -> L : Takes the bag, closes the door
L -> K : 19:42:21  DOOR_CLOSED, BAY_CLEAR
K -> C : Bay 07: taken
== Bay 11, $4.15 ==
K -> P : 19:42:21  **S-22** Opening bay 11
K -> L : OPEN bay=11 txid=3A02
L -> K : 19:42:33  LATCH_FAIL <back:#FFDF94>12 s</back>
K -> L : STATUS? bay=11
L --> K : door=CLOSED, bay=OCCUPIED
K -> P : <b>S-16*</b> Bay 11 did not open <back:#FFDF94>10 s</back>
K -> C : Bay 11: not opened
C -[#A03325]> H : 19:42:34  **Page** bay 11 did not open
== Bay 22, cold, $35.00 ==
K -> P : 19:42:43  **S-22** Opening bay 22
K -> L : OPEN bay=22 txid=3A03
L -> K : 19:42:48  DOOR_OPEN (pulse 2)
K -> P : **S-14** Bay 22 is open. Bag 3 of 3
P -> L : Takes the bag, closes the door
L -> K : 19:43:02  DOOR_CLOSED, BAY_CLEAR
K <-> L : STATUS? bay=0, answered
K -> C : release_done: 07 taken, 11 not opened, 22 taken
K -> P : **S-24** You took 2 of 3 bags. $45.00
@enduml

@startuml b
!include style.iuml
title 12B  Charge, record, receipt
' lanes: 1.2 1.2 1
actor "Patient\nMaria" as P
participant "NightShelf Cloud" as C
participant "ScriptLedger" as S
participant "Tillbridge\ngateway" as T
autonumber 12.31
C -> T : 19:43:03  POST .../tp_83c1f0/capture amount=4500
T --> C : 200 captured. 415 let go
C -> S : 19:43:04  POST .../sale
S --> C : 201 Posted. Lock off after 94 s
C -> P : 19:43:05  Text message receipt, $45.00
@enduml

@table money | The money | 1.5 .8 1 1.35 1
Bag | Bay | Due | Outcome | Charged
NS-20422-2 | 07 | $10.00 | Taken | $10.00
NS-20422-3 | 11 | $4.15 | Not opened, held | $0.00
NS-20422-1 | 22 | $35.00 | Taken | $35.00
**Approved, then charged** | | **$49.15** | | **$45.00**
Let go on the card | | | | $4.15
@endtable

@table sale | The sale sent at 12.33 | 1.3 3
Field | Value
client_ref | ns-sess-4b7e12
lock_token | lk_9Rt4
signature_ref | sig_01K3C
payment_id | tp_83c1f0
amount_collected | 45.00 (= 35.00 + 10.00)
lines | NS-20422-1 **sold**, NS-20422-2 **sold**, NS-20422-3 **held**
@endtable

@table told | What Maria sees and receives | 1.1 4
Where | Words
S-24 | You took 2 of 3 bags. Your card will be charged $45.00. The bag in bay 11 stays here. You have not been charged for it. Pick up the handset to talk with a pharmacist.
Receipt | Tazewell Pike Drug: 2 bags collected, $45.00 charged to your card. 1 bag is held at the pharmacy. You have not been charged for it.
@endtable

@table list | What the Morning List shows | 1
Entry
NS-20422. Bay 11, bag NS-20422-3, **held**. OPEN 19:42:21, LATCH_FAIL 19:42:33, door CLOSED, bay OCCUPIED. Paged 19:42:34. Approved $49.15, charged $45.00, not charged $4.15. Bag is now in will-call under a new order number, $4.15 due.
@endtable
```

## NightShelf\_diagram\_source/sheets/13\_waits\_and\_who\_is\_told.puml

[Open the file](output/NightShelf_diagram_source/sheets/13_waits_and_who_is_told.puml) · PUML file, 4 KB

```
' sheet-title: Every wait with a limit, and who is told
' sheet-purpose: "Set by" says whether a limit comes from a supplier, from the scope document, or was chosen for these diagrams. Chosen limits are ours to change.
' sheet-layout: 1.15 waits | 1 told

@table waits | Waits | 3.3 1.9 3.4 1.8 .8 | 8.9
Wait | Limit | At the limit | Set by | Sheet
Nobody touches the screen | $idle s, then $idle_answer s | S-19, then the session ends | R-05 | 4C
S-10 after a pharmacist call | 5 min, or first touch | The 45 s above starts | Chosen | 5A
End screens (S-06, S-17, S-18, S-20, S-24) | 45 s | S-01 | Chosen | 4C
Pharmacist call | No limit | Moves on when the entry is read. Read every 5 s | R-08. ScriptLedger (5 s) | 5A
Order lock | 240 s | Renewed once at 210 s, ends at 450 s, then locked again | ScriptLedger. 210 s chosen | 10B
Order locked by someone else | 30 s, every 5 s | S-20 and a page | Chosen | 4B
ScriptLedger maintenance | 20 min, 02:00 to 02:20 | S-21 before a card. A sale waits and is sent later | ScriptLedger | 4B, 10C
Card presented | 90 s | S-19 | Tillbridge | 6A
Card processing | 2 to 5 s usual, 20 s most | See next line | Tillbridge | 2B
Payment result, from create | $no_result s, read every 5 s | S-18 and a page. Voided if approved later | Chosen | 6C
Answer to a Tillbridge webhook | 10 s | Tillbridge sends it again, for 24 h | Tillbridge | 2B
Card approved screen S-12 | 5 s | S-22 | Chosen | 2B
Kiosk confirms the releases | 60 s | Page | Chosen | 9A
ACK or NAK to a controller frame | 250 ms | Same frame again, 3 sends in all | Ostrander. 3 chosen | 7B
Door opens | 12 s, pulses at 0, 4, 8 s | LATCH_FAIL | Ostrander | 7A
Kiosk waits for DOOR_OPEN or LATCH_FAIL | $latch_host s | STATUS? Covers 12 s and two repeats | Chosen | 7A
Same txid ignored | 120 s | A new opening needs a new txid | Ostrander | 7B, 8A
Bay read after the door closes | 2 s | No event by 4 s: STATUS? | Ostrander. 4 s chosen | 3A
Door left open | 45 s, then every 60 s | S-15 at 45 s, page at 105 s, stop at 165 s | Ostrander. Actions chosen | 8B
"Bay did not open" S-16 | 10 s | Next bay, or S-24 | Chosen | 7A
Second release after a bag is left inside | 30 s | Bag held | Chosen | 8A
Connection down | Known at 10 s, limit 60 s | S-21. Not on S-09, and not once bays are released | Chosen | 9A
Kiosk silent after a release | 15 min | Page | Chosen. Longest outage 11 min | 9B
Charge or sale retried | 5 s, then every 5 min | Morning List if not accepted for 60 min | Chosen | 10C
Approval on the card | 24 h | Lapses. Cloud settles by 22 h | Tillbridge. 22 h chosen | 10D
@endtable

@table told | Who is told (R-21) | 3.9 1.5 2.6 .8 | 8.9
What happened | Told | What the message says | Sheet
A bay did not open | **Page**, at once | Order, bay, bag, door state, time | 7A
Bag read as still inside after the second opening | **Page** | Same, and the sensor reading | 8A
Door open for 105 s | **Page** | Same, and whether it is a cold column | 8B
Door forced | **Page**, at once | Bay, bag, time | 8C
Bays released and the kiosk silent for 15 min | **Page** | Bays, bags, last event, time | 9B
Power cut left a bag not handed over | **Page** | Bays, bags, states found | 9C
Card approved but the kiosk is offline | **Page** | Order, time of approval | 9A
Payment result missing after 120 s, or payment cannot be started | **Page** | Order, reason | 6C, 6D
Card declined three times | **Page** | Order | 6A
Order not available, or lock lost before any release | **Page** | Order, reason | 4B, 10B
Patient left the counselling screen without counselling | **Page** | Order, time | 5B
Code locked after three tries | Morning List | Order, time | 4A
Bag left behind at the patient's choice, or patient walked off | Morning List | Bay, bag, time | 8A
Late sale, or a sale or charge not accepted | Morning List | Bays, bags, door events, times, amounts | 10B, 10C
Bay not confirmed by 22 h | Morning List | Same, and "look in bay" | 10D
Any bag held | Morning List | Bay, bag, reason, amount not charged | 10A
Patient cancels on S-07, S-11 or S-13, or the session times out before release | Nobody | Kept in the event history | 4C, 4D, 6B
Retries, late webhooks, short outages, maintenance | Nobody | Kept in the event history | 6C, 9, 10C
@endtable
```

## NightShelf\_diagram\_source/sheets/14\_screens.puml

[Open the file](output/NightShelf_diagram_source/sheets/14_screens.puml) · PUML file, 2 KB

```
' sheet-title: Screens to change and to add
' sheet-purpose: The inventory (TCK-UX-031) was drawn in November and does not match Rev C of the rules. These six screens are used on the sheets and need drawing before the build. English wording is proposed; the Spanish has still to be written.
' sheet-layout: 1 six

@screens six 3
S-12* | Card approved (was Payment complete) | teal | Card approved | $49.15 is on hold. You will be charged only for the bags you take. |  | no | **Change.** The old words, "$49.15 has been charged to your card", are no longer true at this point. Shown for 5 s. Not shown when nothing is due.
S-13* | Card declined, third time | red | Your card was declined | We can't take another card tonight. You have not been charged. | Cancel | no | **Change.** "Try again" is removed after the third decline (R-11). The first two declines use the screen as drawn. Cancel leads to S-18.
S-16* | Bay did not open | red | Bay 11 did not open | You will not be charged for this bag. Pick up the handset to talk with a pharmacist. We will open your next bag in a moment. |  | 11 | **Change.** "Finish" is removed, because other bags may follow (R-16). Shown for 10 s. The last sentence is left out on the last bay.
S-22 | Opening bay | navy | Opening bay 07 | This can take a few seconds. Please wait by the locker. Bag 1 of 3. |  | 07 | **New.** A bay can take up to 12 s, and S-14 must not say "open" before the door is. Without this screen the patient sees nothing happen.
S-23 | Bag still inside | red | Your bag is still in bay 07 | Do you want to open it again? If you leave the bag here, you will not be charged for it. | Leave it here,Open it again | 07 | **New.** R-15 asks for it and the inventory has no screen for it. Offered once for each bay. S-19 runs here.
S-24 | Finished, with a bag held | navy | You took 2 of 3 bags | Your card will be charged $45.00. The bag in bay 11 stays here. You have not been charged for it. Pick up the handset to talk with a pharmacist. | Finish | no | **New.** S-17 says "You have everything", which is wrong when a bag is held. The amount is left out when nothing is due. The handset line is left out when the patient chose to leave the bag.
@endscreens
```

## NightShelf\_diagram\_source/sheets/15\_kiosk\_cloud\_messages.puml

[Open the file](output/NightShelf_diagram_source/sheets/15_kiosk_cloud_messages.puml) · PUML file, 4 KB

```
' sheet-title: Kiosk and Cloud messages, and the record of every bay
' sheet-purpose: The suppliers' guides define their own calls. Nothing in the folder defines the messages between the Kiosk App and NightShelf Cloud, so the names and fields below were chosen for these sheets.
' sheet-layout: 1.5 msgs | 1 rules rec

@table msgs | Messages between the Kiosk App and NightShelf Cloud | 1.6 .7 3.5 3.3 .9 | 9.4
Message | From | Carries | Answer, and what follows | Step
find_order | Kiosk | code, date of birth | order, code_unknown, dob_mismatch, code_locked, not_available, maintenance | 2.6
order | Cloud | session, first name, counselling mark, total, and for each bag its position in opening order and amount | Kiosk shows S-07 | 2.9
counselling_declined | Kiosk | session | go_on, once ScriptLedger has answered 201 | 2.14
counselling_wait | Kiosk | session | counselling_done, when the entry is read | 5.2
signature | Kiosk | session, image | card_stage, release (nothing due), order_changed, not_available, maintenance | 2.20
card_stage | Cloud | session, amount | Kiosk shows S-11 | 2.27
card_result | Cloud | approved, declined with tries left, expired, or not known | S-12, S-13, S-19 or S-18 | 2.34
next_payment | Kiosk | session | card_stage | 6.5
cancel | Kiosk | session, screen | canceled. please_wait if a card was presented. Refused once bays are released | 4.72, 6.22
end_idle | Kiosk | session, screen | None needed | 4.53
release | Cloud | session, bay, release number, position | release_received. One message for each bay | 3.1
event | Kiosk | session, event number, release number, bay, txid, what happened, door, bay state, kiosk time | event_saved with the event number | 3.9
reopen | Kiosk | session, bay | release with a new release number, once for each bay | 8.5
release_done | Kiosk | session, result for each bay: taken, not opened, left inside, refused, not attempted, unknown | done. Cloud starts settling | 3.17
resume | Kiosk | session or none, its state on the drive, last event number answered | session_state, or closed | 9.2
ping | Kiosk | nothing | pong | 9.1
@endtable

@table rules | Rules for the kiosk side | .25 5 | 9.4
 | Rule
1 | The kiosk opens one connection out to Cloud and keeps it. Cloud sends down that connection. It cannot dial in through the cellular router.
2 | Every kiosk message has a request number. With no answer in 5 s it is sent again under the same number. Cloud gives a repeated number the same answer and does nothing twice.
3 | A release number is used once. If it arrives twice, the kiosk reports the state it has and opens nothing.
4 | A release is acted on only while its session is open on the screen.
5 | Write to the drive first, then send OPEN. Write the event first, then send EVT_ACK.
6 | txid comes from a counter kept on the drive, so a restart cannot reuse a number within 120 s. Same txid only to repeat a frame that got no answer. New txid after a NAK and for a second opening.
7 | Controller events are known by seq. Answer a repeat, then ignore it.
8 | Cloud works out the charge. The kiosk adds up bag amounts only to show them on S-24.
9 | While the kiosk waits for Cloud, the present screen stays up with its buttons off.
10 | A session that is open at 08:30 runs to its end. No new one starts.
@endtable

@table rec | What is kept for each bay (what Christine sees) | 1.4 4 | 9.4
Field | Example, from Sheet 12
Session, order | ns-sess-4b7e12, NS-20422
Bay, bag, amount | 11, NS-20422-3, $4.15
Release, txid | 5102, 3A02
Door events | OPEN sent 19:42:21. LATCH_FAIL 19:42:33
State at the end | door CLOSED, bay OCCUPIED, read 19:42:33
Outcome | Not opened, held
Money | Approved in $49.15. Not charged $4.15
Told | Page 19:42:34. Morning List
@endtable
```

## NightShelf\_diagram\_source/sheets/style.iuml

[Open the file](output/NightShelf_diagram_source/sheets/style.iuml) · IUML file, 1 KB

```
' Text and waits used on every sheet. Change them here once.
!$project = "NightShelf after-hours pickup, Tazewell Pike Drug"
!$issue = "Version 1.0 for review, 24 April 2026. Replaces happy path v0.4."
!$foot = "Third Creek Kiosk Company"
' Seconds without a touch before S-19, and seconds S-19 waits for an answer (R-05)
!$idle = "45"
!$idle_answer = "10"
' Seconds Cloud waits for a payment result, counted from the create call
!$no_result = "120"
' Seconds the kiosk waits for DOOR_OPEN or LATCH_FAIL before it asks STATUS?
!$latch_host = "14"

' Look of the diagrams when they are opened in PlantUML itself.
skinparam defaultFontName Arial
skinparam shadowing false
skinparam maxMessageSize 230
skinparam wrapWidth 320
skinparam sequenceMessageAlign left
skinparam ParticipantBackgroundColor white
skinparam ParticipantBorderColor #1F3A4D
skinparam ArrowColor #1F3A4D
skinparam NoteBackgroundColor #FBF6E3
```

## NightShelf\_diagram\_source/svg/01\_order\_of\_events.svg

[Open the file](output/NightShelf_diagram_source/svg/01_order_of_events.svg) · drawing (SVG), 64 KB

```
Sheet 1. The pickup in order, on one page 

 The pickup in order, on one page 
 Read  
 this  
 first.  
 It  
 shows  
 the  
 order  
 of  
 events  
 in  
 plain  
 words  
 and  
 says  
 which  
 sheet  
 has  
 the  
 detail.  
 Nothing  
 here  
 is  
 left  
 out  
 of  
 the  
 later  
 sheets. 
 Sheet 1 of 15 
 
 NightShelf after-hours pickup, Tazewell Pike Drug 
 Third Creek Kiosk Company 
 Version 1.0 for review, 24 April 2026. Replaces happy path v0.4. 
 The order of events 

 Patient 
 
 Kiosk App 
 
 LBC-24 
 locker bank 
 
 NightShelf Cloud 
 
 ScriptLedger 
 
 Tillbridge 
 and card reader 
 
 Find the order. Sheet 2, steps 2.1 to 2.10 
 
 1.1 
 
 Enters  
 pickup  
 code  
 and 
 
 date  
 of  
 birth 

 1.2 
 
 Asks  
 for  
 the  
 order 

 1.3 
 
 Looks  
 it  
 up 

 1.4 
 
 Bags,  
 amounts, 
 
 counselling  
 mark 

 Counselling, then signature. Sheet 2, and Sheet 5 for the call 
 
 1.5 
 
 Says  
 no  
 to  
 the  
 offer,  
 or 
 
 talks  
 with  
 the 
 
 pharmacist  
 by  
 handset 

 Nothing  
 is  
 locked  
 yet,  
 so  
 the  
 pharmacist's  
 entry  
 by 
 phone  
 is  
 accepted. 
 
 1.6 
 
 Signs 

 1.7 
 
 Locks  
 the  
 order 

 LOCK 
   
 on.  
 240 s,  
 renewed  
 once,  
 then  
 taken  
 again 
 if  
 needed 
 
 Card. Sheet 2. Skipped when there is nothing to pay 
 
 1.8 
 
 Asks  
 for  
 approval  
 of  
 the  
 full  
 amount 

 1.9 
 
 Presents  
 a  
 card  
 at  
 the  
 reader 

 1.10 
 
 Approved 

 MONEY 
   
 approved  
 and  
 held  
 in  
 full.  
 Not  
 yet  
 taken.  
 No  
 door  
 has  
 opened. 
 
 Bags, one bay at a time, cold bag last. Sheet 3 
 
 1.11 
 
 Releases  
 each  
 bay 

 1.12 
 
 Opens  
 the  
 bay 

 1.13 
 
 Takes  
 the  
 bag,  
 closes  
 the  
 door 

 1.14 
 
 Door  
 closed,  
 bay 
 
 empty 

 1.15 
 
 Bag  
 taken.  
 Goes  
 on  
 to  
 the  
 next  
 bay 

 Charge, record, receipt. Sheet 3 
 
 1.16 
 
 Takes  
 the  
 amount  
 for  
 the  
 bags  
 that  
 left 

 MONEY 
   
 taken,  
 once.  
 The  
 rest  
 of  
 the  
 approval  
 is  
 let  
 go 
 
 1.17 
 
 Records  
 the  
 sale,  
 each 
 
 bag  
 sold  
 or  
 held 

 LOCK 
   
 off 
 
 1.18 
 
 Text  
 message  
 receipt  
 with  
 the  
 amount  
 taken 

 Five rules that hold on every sheet 
 
 Rule 
 
 1 
 No  
 bay  
 opens  
 until  
 counselling  
 is  
 recorded  
 or  
 declined,  
 the  
 patient  
 has  
 signed,  
 and  
 the  
 card  
 is  
 approved  
 for 
 the  
 full  
 amount  
 (or  
 nothing  
 is  
 due). 
 
 2 
 The  
 card  
 is  
 charged  
 once,  
 after  
 the  
 last  
 door  
 has  
 closed,  
 and  
 only  
 for  
 bags  
 that  
 left  
 their  
 bays. 
 
 3 
 Once  
 a  
 bay  
 is  
 released,  
 no  
 lost  
 connection,  
 expired  
 lock  
 or  
 late  
 answer  
 stops  
 the  
 patient.  
 The  
 records  
 catch 
 up  
 afterwards. 
 
 4 
 An  
 unknown  
 bay  
 is  
 never  
 assumed  
 taken.  
 The  
 controller  
 is  
 asked.  
 If  
 it  
 cannot  
 say,  
 the  
 patient  
 is  
 not  
 charged 
 for  
 that  
 bag. 
 
 5 
 Drug  
 names  
 and  
 prescription  
 numbers  
 stop  
 at  
 NightShelf  
 Cloud.  
 The  
 kiosk,  
 Tillbridge  
 and  
 the  
 text  
 messages 
 never  
 receive  
 them. 
 
 Where to look when a pickup goes differently 
 
 What  
 happens 
 Sheet 
 
 Code  
 or  
 date  
 of  
 birth  
 wrong,  
 order  
 not  
 available,  
 patient  
 stops  
 or  
 cancels 
 4 
 
 Pharmacist  
 call,  
 and  
 no  
 answer  
 to  
 it 
 5 
 
 Card  
 declined,  
 no  
 card,  
 cancel  
 at  
 the  
 reader,  
 payment  
 result  
 late  
 or  
 missing 
 6 
 
 Bay  
 slow  
 to  
 open,  
 does  
 not  
 open,  
 or  
 controller  
 refuses 
 7 
 
 Bag  
 left  
 inside,  
 door  
 left  
 open,  
 door  
 forced 
 8 
 
 Connection  
 lost,  
 power  
 cut 
 9 
 
 Part  
 charge,  
 lock  
 run  
 out,  
 ScriptLedger  
 closed,  
 bay  
 still  
 unknown 
 10 
 
 Order  
 C  
 with  
 bay  
 11  
 not  
 opening,  
 with  
 amounts  
 and  
 clock  
 times 
 11,  
 12 
 
 All  
 waits,  
 and  
 who  
 is  
 told 
 13 
 
 Screens  
 to  
 change  
 or  
 add 
 14 
 
 Kiosk  
 and  
 Cloud  
 messages,  
 and  
 the  
 record  
 kept 
 15 
 
 Key 

 A  
 call,  
 or  
 something  
 a  
 person  
 does 

 The  
 answer  
 to  
 a  
 call 

 A  
 message  
 that  
 does  
 not  
 arrive 
 
 S-07 
 A  
 screen  
 in  
 the  
 inventory,  
 as  
 drawn 
 
 S-16* 
 A  
 screen  
 in  
 the  
 inventory  
 whose  
 wording  
 or  
 buttons  
 must  
 change  
 (Sheet  
 14) 
 
 S-22 
 A  
 screen  
 that  
 is  
 not  
 in  
 the  
 inventory  
 yet  
 (Sheet  
 14) 
 
 max 12 s 
 A  
 wait,  
 and  
 its  
 limit 

 A  
 text  
 message  
 to  
 the  
 on-call  
 pharmacist 
 
 MORNING 
 An  
 entry  
 on  
 the  
 Morning  
 List;  
 nobody  
 is  
 paged 
 
 MONEY 
 Where  
 the  
 money  
 stands 
 
 LOCK 
 Where  
 the  
 ScriptLedger  
 lock  
 stands 

 alt 
 One  
 of  
 these  
 happens 

 ref 
 Drawn  
 on  
 another  
 sheet
```

## NightShelf\_diagram\_source/svg/02\_normal\_1\_code\_to\_card.svg

[Open the file](output/NightShelf_diagram_source/svg/02_normal_1_code_to_card.svg) · drawing (SVG), 60 KB

```
Sheet 2. Normal pickup, part 1: from the code to an approved card 

 Normal pickup, part 1: from the code to an approved card 
 Every  
 order  
 takes  
 this  
 route.  
 An  
 order  
 with  
 nothing  
 to  
 pay  
 leaves  
 it  
 after  
 step  
 2.24  
 and  
 goes  
 straight  
 to  
 Sheet  
 3.  
 Order  
 data  
 reaches  
 the  
 kiosk  
 only  
 through  
 NightShelf  
 Cloud. 
 Sheet 2 of 15 
 
 NightShelf after-hours pickup, Tazewell Pike Drug 
 Third Creek Kiosk Company 
 Version 1.0 for review, 24 April 2026. Replaces happy path v0.4. 
 
 2A 
 Find the order, counselling, signature 

 Patient 
 
 Kiosk App 
 
 NightShelf Cloud 
 
 ScriptLedger 
 
 2.1 
 
 Touches  
 Start  
 on  
 
 S-01 

 2.2 

 S-02 
   
 Pickup  
 code 

 2.3 
 
 Six  
 digits,  
 Next 

 2.4 

 S-04 
   
 Date  
 of  
 birth 

 2.5 
 
 Date  
 of  
 birth,  
 Next 

 2.6 
 
 find_order  
 (code,  
 date  
 of  
 birth) 

 2.7 
 
 GET  
 /pickups?code=&dob= 

 2.8 
 
 200  
 Order:  
 bags,  
 amounts, 
 
 storage,  
 counselling  
 mark 

 Cloud  
 adds  
 the  
 bay  
 of  
 each  
 bag  
 from  
 the  
 loading  
 record 
 and  
 sets  
 the  
 opening  
 order:  
 room  
 bags  
 first,  
 cold  
 bag  
 last 
 (R-14). 
 
 2.9 
 
 order  
 (session,  
 first  
 name, 
 
 amount  
 of  
 each  
 bag,  
 total, 
 
 counselling).  
 No  
 drug  
 names 

 2.10 

 S-07 
   
 Your  
 order 

 2.11 
 
 Continue 

 alt 
 counselling  
 mark  
 is  
 "none",  
 or  
 is  
 already  
 "declined"  
 or  
 "completed" 
 
 Goes  
 straight  
 to  
 
 S-10 
 . 

 "offer",  
 and  
 the  
 patient  
 says  
 no 
 
 2.12 

 S-08 
   
 Counselling  
 offer 

 2.13 
 
 No,  
 thank  
 you 

 2.14 
 
 counselling_declined  
 (session) 

 2.15 
 
 POST  
 /orders/{id}/counselling 
 
 result=declined 

 2.16 
 
 201  
 Recorded 

 2.17 
 
 go_on 

 "required",  
 or  
 "offer"  
 and  
 the  
 patient  
 says  
 yes 

 ref 
 Sheet  
 5. 
   
 The  
 pharmacist  
 call.  
 Returns  
 here  
 when  
 the  
 pharmacist's  
 entry  
 is  
 read.  
 No  
 limit  
 on  
 the  
 call. 

 2.18 

 S-10 
   
 Signature 

 2.19 
 
 Signs,  
 Done 

 2B 
 Lock the order, approve the card 

 Patient 
 
 Kiosk App 
 
 NightShelf Cloud 
 
 ScriptLedger 
 
 Tillbridge 
 gateway 
 
 T3 card 
 reader 
 
 2.20 
 
 signature 
 
 (image) 

 2.21 
 
 POST  
 .../checkout-lock 

 2.22 
 
 201  
 lock_token, 
 
 expires_at 

 LOCK 
   
 on  
 for  
 
 240 s 
 .  
 Cloud  
 renews  
 it  
 once  
 at  
 
 210 s 
  
 (PUT),  
 which  
 makes  
 450 s  
 in  
 all.  
 Running  
 out:  
 Sheet 
 10B. 
 
 2.23 
 
 GET  
 /orders/{id} 

 2.24 
 
 200  
 Unchanged  
 since 

 S-07 

 alt 
 amount  
 due  
 is  
 $0.00 
 
 No  
 card  
 stage.  
 
 S-11 
   
 and  
 
 S-12 
   
 are  
 not  
 shown.  
 Go  
 to  
 Sheet  
 3. 

 amount  
 due  
 is  
 $0.50  
 or  
 more 
 
 2.25 
 
 POST  
 /v2/terminal-payments:  
 reader, 
 
 amount  
 in  
 cents,  
 capture=manual, 
 
 reference={session}-1,  
 Idempotency-Key. 
 
 No  
 description 

 2.26 
 
 202  
 id,  
 waiting_for_card 

 2.27 
 
 card_stage 
 
 (amount) 

 2.28 

 S-11 
   
 Card 
 
 payment 

 2.29 
 
 Wakes  
 the 
 
 reader 

 2.30 
 
 Presents  
 a  
 card  
 
 max 90 s 

 2.31 
 
 Card  
 read 

 max 20 s 

 Cloud  
 also  
 asks  
 GET  
 /v2/terminal-payments/{id}  
 every  
 
 5 s 
 .  
 First 
 answer  
 wins.  
 Sheet  
 6C.  
 The  
 issuer  
 usually  
 takes  
 2  
 to  
 5 s. 
 
 2.32 
 
 Webhook  
 payment.authorized 

 2.33 
 
 200  
 
 within 10 s 

 MONEY 
   
 approved  
 and  
 held  
 in  
 full.  
 Not  
 yet  
 taken.  
 Cloud  
 notes 
 approved_at.  
 The  
 approval  
 lasts  
 
 24 h 
 
 2.34 
 
 card_result 
 
 (approved) 

 2.35 

 S-12* 
   
 Card 
 
 approved  
 
 5 s
```

## NightShelf\_diagram\_source/svg/03\_normal\_2\_bays\_to\_receipt.svg

[Open the file](output/NightShelf_diagram_source/svg/03_normal_2_bays_to_receipt.svg) · drawing (SVG), 57 KB

```
Sheet 3. Normal pickup, part 2: from the first bay to the receipt 

 Normal pickup, part 2: from the first bay to the receipt 
 The  
 kiosk  
 opens  
 one  
 bay  
 at  
 a  
 time  
 and  
 moves  
 on  
 when  
 that  
 door  
 is  
 closed  
 and  
 that  
 bay  
 is  
 read  
 as  
 empty.  
 The  
 card  
 is  
 charged  
 after  
 the  
 last  
 door,  
 then  
 the  
 sale  
 is  
 recorded,  
 then  
 the  
 receipt  
 goes  
 out. 
 Sheet 3 of 15 
 
 NightShelf after-hours pickup, Tazewell Pike Drug 
 Third Creek Kiosk Company 
 Version 1.0 for review, 24 April 2026. Replaces happy path v0.4. 
 
 3A 
 Hand over the bags 

 Patient 
 
 Kiosk App 
 
 LBC-24 
 locker bank 
 
 NightShelf Cloud 
 
 3.1 
 
 release  
 (session,  
 bay,  
 release  
 number).  
 One  
 for  
 each  
 bay,  
 all  
 sent  
 together,  
 in 
 
 opening  
 order 

 3.2 
 
 release_received.  
 Cloud  
 waits  
 
 max 60 s 
 ,  
 then  
 Sheet  
 9A 

 loop 
 for  
 each  
 bay,  
 in  
 opening  
 order 

 3.3 
 
 Writes  
 "about  
 to  
 open"  
 to  
 the  
 encrypted 
 
 drive:  
 release  
 number,  
 bay,  
 txid,  
 time 
 
 3.4 

 S-22 
   
 Opening  
 bay  
 07 

 3.5 
 
 OPEN  
 bay,  
 txid 

 3.6 
 
 ACK  
 
 max 250 ms 

 ACK  
 means  
 queued.  
 It  
 does  
 not  
 mean  
 open. 
 
 3.7 
 
 DOOR_OPEN  
 
 max 12 s 

 3.8 

 S-14 
   
 Bay  
 07  
 is  
 open.  
 Bag  
 1 
 
 of  
 3 

 3.9 
 
 event:  
 door  
 open  
 (bay,  
 time) 

 3.10 
 
 Takes  
 the  
 bag  
 and  
 closes  
 the  
 door 

 S-15  
 if  
 still  
 open  
 at  
 
 45 s 
 .  
 Sheet  
 8B. 
 
 3.11 
 
 DOOR_CLOSED 

 3.12 
 
 BAY_CLEAR  
 
 max 2 s 

 Not  
 heard  
 in  
 
 4 s 
 :  
 kiosk  
 sends  
 STATUS? 

 3.13 
 
 Writes  
 "taken"  
 to  
 the  
 drive 
 
 3.14 
 
 event:  
 bag  
 taken  
 (bay,  
 time) 

 Every  
 controller  
 event  
 is  
 answered  
 EVT_ACK  
 with  
 its  
 seq.  
 A 
 repeat  
 of  
 the  
 same  
 seq  
 is  
 answered  
 again  
 and  
 otherwise 
 ignored. 
 
 3.15 
 
 STATUS?  
 bay=0 

 3.16 
 
 All  
 doors  
 CLOSED.  
 Opened 
 
 bays  
 CLEAR 

 3.17 
 
 release_done  
 (result  
 for  
 each  
 bay) 

 3.18 

 S-17 
   
 All  
 done.  
 Finish,  
 or 
 
 back  
 to  
 
 S-01 
   
 after  
 
 45 s 

 3B 
 Charge, record, receipt 

 Patient 
 
 NightShelf Cloud 
 
 ScriptLedger 
 
 Tillbridge 
 gateway 
 
 The  
 patient  
 does  
 not  
 wait  
 for  
 any  
 of  
 this.  
 
 S-17 
   
 is  
 already  
 up.  
 It  
 runs  
 the  
 same  
 way  
 if  
 the  
 patient  
 has  
 left. 

 alt 
 an  
 amount  
 is  
 due  
 for  
 the  
 bags  
 taken 
 
 3.30 
 
 POST  
 /v2/terminal-payments/{id}/capture  
 amount  
 =  
 sum  
 of  
 the 
 
 bags  
 taken,  
 Idempotency-Key  
 {session}-cap 

 3.31 
 
 200  
 captured 

 MONEY 
   
 taken.  
 Done  
 in  
 seconds  
 as  
 a  
 rule,  
 and  
 always  
 before  
 
 22 h 
   
 from  
 approval.  
 Sheet 
 10D. 

 $0.00  
 is  
 due 
 
 No  
 call  
 to  
 Tillbridge. 

 3.32 
 
 POST  
 /orders/{id}/sale 

 client_ref  
 =  
 session.  
 A  
 repeat  
 does  
 not  
 post  
 twice 
 lock_token,  
 while  
 the  
 lock  
 is  
 in  
 force 
 signature_ref 
 payment_id  
 (left  
 out  
 when  
 nothing  
 was  
 collected) 
 amount_collected  
 =  
 sum  
 of  
 the  
 bags  
 sold 
 lines  
 =  
 every  
 bag:  
 sold,  
 or  
 held 
 
 3.33 
 
 201  
 Posted 

 LOCK 
   
 off.  
 Posting  
 the  
 sale  
 releases  
 it. 
 
 3.34 
 
 Text  
 message 
 
 receipt:  
 bags  
 taken, 
 
 amount  
 collected. 
 
 No  
 drug  
 names 

 Why  
 the  
 sale  
 is  
 last. 
   
 ScriptLedger  
 takes  
 one  
 sale  
 per  
 order  
 and  
 it  
 must  
 list  
 every  
 bag  
 as  
 sold  
 or  
 held.  
 That  
 is  
 not  
 known 
 until  
 the  
 last  
 door  
 has  
 closed. 
 
 Receipt. 
   
 It  
 follows  
 the  
 capture.  
 If  
 ScriptLedger  
 is  
 slow  
 to  
 take  
 the  
 sale,  
 the  
 receipt  
 does  
 not  
 wait  
 for  
 it.
```

## NightShelf\_diagram\_source/svg/04\_order\_not\_found\_or\_stopped.svg

[Open the file](output/NightShelf_diagram_source/svg/04_order_not_found_or_stopped.svg) · drawing (SVG), 81 KB

```
Sheet 4. The order is not found, is not available, or the patient stops 

 The order is not found, is not available, or the patient stops 
 Everything  
 on  
 this  
 sheet  
 happens  
 before  
 a  
 card  
 is  
 approved.  
 No  
 bay  
 has  
 opened  
 and  
 nobody  
 has  
 been  
 charged. 
 Sheet 4 of 15 
 
 NightShelf after-hours pickup, Tazewell Pike Drug 
 Third Creek Kiosk Company 
 Version 1.0 for review, 24 April 2026. Replaces happy path v0.4. 
 
 4A 
 Code or date of birth is wrong 

 Patient 
 
 Kiosk App 
 
 NightShelf Cloud 
 
 ScriptLedger 
 
 4.1 
 
 Code  
 ( 
 
 S-02 
 ) 
 
 and  
 date  
 of  
 birth 
 
 ( 
 
 S-04 
 ) 

 4.2 
 
 find_order 

 opt 
 the  
 code  
 is  
 already  
 locked  
 (ScriptLedger  
 is  
 not  
 asked) 
 
 4.3 
 
 code_locked 

 4.4 

 S-06 
   
 Code 
 
 locked 

 4.5 
 
 GET  
 /pickups 

 alt 
 no  
 order  
 has  
 this  
 code 
 
 4.6 
 
 404 
 
 code_unknown 

 4.7 
 
 code_unknown 

 4.8 

 S-03 
   
 Code  
 not 
 
 found 

 4.9 
 
 Try  
 again.  
 Back 
 
 to  
 
 S-02 

 Not  
 counted  
 as  
 a  
 failed  
 try.  
 There  
 is  
 no  
 order 
 behind  
 the  
 code  
 to  
 protect. 

 wrong  
 date  
 of  
 birth,  
 1st  
 or  
 2nd  
 failed  
 try  
 on  
 this  
 code 
 
 4.10 
 
 422 
 
 dob_mismatch. 
 
 Cloud  
 adds  
 one 
 
 failed  
 try 

 4.11 
 
 dob_mismatch 

 4.12 

 S-05 
   
 Date  
 of 
 
 birth  
 wrong 

 4.13 
 
 Try  
 again.  
 Back 
 
 to  
 
 S-04 

 wrong  
 date  
 of  
 birth,  
 3rd  
 failed  
 try 
 
 4.14 
 
 422 
 
 dob_mismatch 

 4.15 
 
 Locks  
 the  
 code  
 until  
 the 
 
 pharmacy  
 next  
 opens 
 
 (R-03) 
 
 4.16 
 
 code_locked 

 4.17 

 S-06 
   
 Code 
 
 locked 

 MORNING  
 LIST 
   
 code  
 locked:  
 order  
 number,  
 time 

 Failed  
 tries  
 are  
 kept  
 in  
 Cloud  
 and  
 carry  
 over 
 from  
 one  
 session  
 to  
 the  
 next. 
 
 4B 
 The order cannot be handed over tonight 

 Patient 
 
 Kiosk App 
 
 NightShelf Cloud 
 
 ScriptLedger 
 
 On-call 
 pharmacist 

 alt 
 the  
 order  
 is  
 not  
 ready  
 in  
 will-call 
 
 4.31 
 
 GET  
 order,  
 or 
 
 POST  
 lock 

 4.32 
 
 Not  
 in_will_call, 
 
 or  
 409 
 
 order_changed 

 4.33 
 
 not_available 

 4.34 

 S-20 
   
 Not 
 
 available 

 4.35 
 
 Page 
   
 order  
 number,  
 reason 

 the  
 order  
 is  
 locked  
 by  
 someone  
 else 
 
 4.36 
 
 POST  
 lock 

 4.37 
 
 423 
 
 already_locked 

 Tries  
 every  
 
 5 s for 30 s 
 ,  
 then  
 4.33  
 to  
 4.35.  
 If  
 the  
 lock  
 is  
 our  
 own 
 from  
 an  
 earlier  
 session,  
 Cloud  
 releases  
 it  
 first  
 with  
 the  
 saved  
 token. 

 the  
 amount  
 due  
 is  
 $0.01  
 to  
 $0.49 
 
 As  
 4.33  
 to  
 4.35.  
 Tillbridge  
 takes  
 nothing  
 under  
 50 cents,  
 and  
 R-10 
 allows  
 no  
 release  
 without  
 a  
 card  
 approval.  
 Checked  
 at  
 step  
 2.8. 

 bags  
 or  
 amounts  
 changed  
 since  
 
 S-07 
 
 4.38 
 
 DELETE  
 lock 

 4.39 
 
 order_changed 

 4.40 

 S-07 
   
 new 
 
 total 

 The  
 patient  
 sees  
 the  
 new  
 amount  
 and  
 signs  
 again. 

 ScriptLedger  
 is  
 closed,  
 
 02:00 to 02:20 
 ,  
 or  
 does  
 not  
 answer 
 
 4.41 
 
 Any  
 call  
 before 
 
 the  
 card 

 4.42 
 
 503  
 maintenance 

 4.43 

 S-21 
   
 Out  
 of 
 
 service 

 Cloud  
 asks  
 again  
 every  
 
 60 s 
 .  
 The  
 kiosk  
 returns  
 to  
 
 S-01 
   
 by  
 itself 
 when  
 calls  
 are  
 answered.  
 Nobody  
 is  
 paged. 

 4C 
 The patient stops touching the screen 

 Patient 
 
 Kiosk App 
 
 NightShelf Cloud 
 
 Nobody  
 touches  
 the  
 screen  
 for  
 
 45 s 
 
 4.51 

 S-19 
   
 More 
 
 time 

 alt 
 patient  
 touches  
 "Yes,  
 keep  
 going" 
 
 4.52 
 
 The  
 same 
 
 screen 

 no  
 answer  
 in  
 
 10 s 
 
 4.53 
 
 end_idle 

 4.54 

 S-01 
   
 Start 

 Cloud  
 releases  
 the  
 lock  
 if  
 one  
 is  
 on 
 (DELETE). 

 Runs  
 on 
   
 S-02,  
 S-03,  
 S-04,  
 S-05,  
 S-07,  
 S-08,  
 S-10  
 (after  
 a  
 call:  
 5A), 
 S-13,  
 S-23. 
 Does  
 not  
 run  
 on 
   
 S-09  
 (on  
 the  
 phone),  
 S-11  
 and  
 S-12  
 (at  
 the  
 reader), 
 S-14,  
 S-15,  
 S-16  
 and  
 S-22  
 (at  
 the  
 locker). 
 End  
 screens 
   
 S-06,  
 S-17,  
 S-18,  
 S-20  
 and  
 S-24  
 go  
 to  
 S-01  
 after  
 
 45 s 
  
 without  
 asking.  
 A  
 handset  
 call  
 is  
 not  
 cut  
 off. 
 
 4D 
 The patient presses Cancel on S-07 or S-13 

 Patient 
 
 Kiosk App 
 
 NightShelf Cloud 
 
 4.71 
 
 Cancel 

 4.72 
 
 cancel 

 4.73 
 
 canceled 

 4.74 

 S-18 

 Canceled 

 Cloud  
 releases  
 the  
 lock  
 if  
 one  
 is  
 on  
 (DELETE).  
 Nobody  
 is  
 paged.  
 The 
 order  
 stays  
 in  
 will-call  
 and  
 the  
 same  
 code  
 works  
 again.  
 Cancel  
 on 
 
 S-09 
 :  
 Sheet  
 5B.  
 On  
 
 S-11 
 :  
 Sheet  
 6B.
```

## NightShelf\_diagram\_source/svg/05\_counselling.svg

[Open the file](output/NightShelf_diagram_source/svg/05_counselling.svg) · drawing (SVG), 56 KB

```
Sheet 5. Counselling with the on-call pharmacist 

 Counselling with the on-call pharmacist 
 Used  
 when  
 counselling  
 is  
 required,  
 or  
 when  
 the  
 patient  
 accepts  
 the  
 offer  
 on  
 S-08.  
 The  
 order  
 is  
 not  
 locked  
 during  
 the  
 call,  
 because  
 ScriptLedger  
 refuses  
 the  
 pharmacist's  
 entry  
 while  
 a  
 lock  
 is  
 on. 
 Sheet 5 of 15 
 
 NightShelf after-hours pickup, Tazewell Pike Drug 
 Third Creek Kiosk Company 
 Version 1.0 for review, 24 April 2026. Replaces happy path v0.4. 
 
 5A 
 The call, and how the kiosk moves on by itself 

 Patient 
 
 Kiosk App 
 
 NightShelf Cloud 
 
 ScriptLedger 
 
 On-call 
 pharmacist 
 
 If  
 the  
 mark  
 is  
 "offer":  
 the  
 patient  
 has  
 touched  
 Yes 
 on  
 
 S-08 
 .  
 If  
 "required":  
 S-08  
 is  
 not  
 shown. 
 
 5.1 

 S-09 
   
 Counselling  
 call. 
 
 Pick  
 up  
 the  
 handset 

 5.2 
 
 counselling_wait  
 (session) 

 5.3 
 
 Lifts  
 the  
 handset.  
 It  
 rings  
 the  
 on-call  
 mobile  
 over  
 the  
 phone  
 network,  
 outside  
 our  
 systems 

 LOCK 
   
 off.  
 It  
 must  
 stay  
 off  
 until  
 the  
 entry  
 is  
 in.  
 See  
 step 
 2.21. 

 loop 
 every  
 
 5 s 
 ,  
 until  
 counselling  
 =  
 completed.  
 No  
 limit  
 on  
 the  
 call  
 (R-08) 
 
 5.4 
 
 GET  
 /orders/{id} 

 5.5 
 
 200  
 counselling  
 =  
 required, 
 
 or  
 offer 

 5.6 
 
 They  
 talk.  
 Longest  
 of  
 the  
 March  
 sessions:  
 611 s 

 5.7 
 
 Enters  
 counselling 
 
 completed,  
 in  
 the 
 
 ScriptLedger  
 phone 
 
 app 

 5.8 
 
 Accepted,  
 because  
 no 
 
 lock  
 is  
 on 

 5.9 
 
 GET  
 /orders/{id}  
 (next  
 turn 
 
 of  
 the  
 loop) 

 5.10 
 
 200  
 counselling  
 = 
 
 completed 

 5.11 
 
 counselling_done 

 5.12 

 S-10 
   
 Signature 

 The  
 screen  
 changes  
 about  
 
 5 s 
   
 after  
 the  
 pharmacist  
 saves,  
 with  
 no  
 touch  
 from  
 the  
 patient.  
 The  
 patient  
 may  
 still  
 be  
 on  
 the  
 phone 
 ,  
 so  
 after  
 a  
 call  
 the 
 
 45 s 
   
 of  
 
 S-19 
   
 does  
 not  
 start  
 on  
 
 S-10 
   
 until  
 the  
 first  
 touch,  
 or  
 after  
 
 5 min 
 .  
 Nobody  
 is  
 timed  
 out  
 while  
 listening. 

 S-09 
   
 shows  
 no  
 name,  
 amount  
 or  
 medicine.  
 If  
 a  
 patient  
 walks  
 away  
 from  
 it,  
 the  
 next  
 person  
 can  
 press  
 Cancel  
 and  
 start. 
 
 5B 
 No answer, or the patient does not want to wait 

 Patient 
 
 Kiosk App 
 
 NightShelf Cloud 
 
 On-call 
 pharmacist 
 
 5.31 
 
 Cancel  
 on  
 
 S-09 

 5.32 
 
 cancel  
 (session,  
 S-09) 

 alt 
 counselling  
 is  
 still  
 not  
 completed 

 5.33 
 
 Stops  
 asking  
 ScriptLedger 
 
 5.34 
 
 canceled 

 5.35 

 S-18 
   
 Canceled 

 5.36 
 
 Page 
   
 patient  
 left 
 
 without  
 counselling, 
 
 order  
 number,  
 time 

 Paged  
 because  
 the  
 patient  
 may  
 be  
 standing  
 there  
 after  
 a  
 call  
 nobody  
 heard.  
 The  
 order 
 stays  
 in  
 will-call  
 and  
 the  
 same  
 code  
 works  
 again. 

 the  
 pharmacist's  
 entry  
 arrived  
 at  
 the  
 same  
 moment 
 
 5.37 
 
 canceled 

 5.38 

 S-18 
   
 Canceled 

 Cancel  
 wins.  
 Next  
 time  
 the  
 code  
 is  
 entered,  
 the  
 mark  
 is  
 already  
 "completed"  
 and  
 the  
 call 
 is  
 skipped. 

 ScriptLedger  
 closes  
 for  
 maintenance  
 during  
 the  
 call  
 (02:00  
 to  
 02:20). 
   
 The  
 call  
 goes  
 on  
 and  
 
 S-09 
   
 stays  
 up.  
 Cloud 
 keeps  
 asking  
 every  
 
 5 s 
   
 and  
 moves  
 on  
 when  
 the  
 entry  
 can  
 be  
 read. 
 
 The  
 kiosk  
 loses  
 its  
 connection  
 during  
 the  
 call. 

 S-09 
   
 stays  
 up  
 with  
 no  
 limit.  
 When  
 the  
 connection  
 returns,  
 Cloud 
 sends  
 the  
 present  
 state  
 and  
 the  
 kiosk  
 moves  
 on  
 from  
 there.
```

## NightShelf\_diagram\_source/svg/06\_card\_problems.svg

[Open the file](output/NightShelf_diagram_source/svg/06_card_problems.svg) · drawing (SVG), 69 KB

```
Sheet 6. The card is declined, not presented, canceled, or its result is missing 

 The card is declined, not presented, canceled, or its result is missing 
 No  
 bay  
 is  
 released  
 on  
 this  
 sheet.  
 Each  
 ends  
 with  
 the  
 patient  
 not  
 charged.  
 The  
 reader  
 shows  
 its  
 own  
 messages  
 (Present  
 card,  
 Processing,  
 Approved,  
 Declined)  
 and  
 these  
 cannot  
 be  
 changed. 
 Sheet 6 of 15 
 
 NightShelf after-hours pickup, Tazewell Pike Drug 
 Third Creek Kiosk Company 
 Version 1.0 for review, 24 April 2026. Replaces happy path v0.4. 
 
 6A 
 Declined, or no card presented 

 Patient 
 
 Kiosk App 
 
 NightShelf Cloud 
 
 Tillbridge 
 and reader 

 alt 
 declined 
 
 6.1 
 
 payment.declined 

 6.2 
 
 card_result  
 (declined) 

 6.3 

 S-13 
   
 Card  
 declined 

 6.4 
 
 Try  
 again 

 6.5 
 
 next_payment 

 6.6 
 
 A  
 new  
 payment,  
 as  
 2.25,  
 with  
 a 
 
 new  
 Idempotency-Key  
 and 
 
 reference  
 {session}-2  
 or  
 -3 

 Third  
 decline  
 (R-11): 

 S-13* 
   
 has  
 no  
 "Try  
 again".  
 Cancel  
 leads  
 to  
 
 S-18 
 .  
 Cloud  
 releases  
 the  
 lock  
 and  
 pages 
   
 the  
 pharmacist. 

 no  
 card  
 in  
 
 90 s 
 
 6.7 
 
 payment.expired 

 6.8 
 
 card_result  
 (expired) 

 6.9 

 S-19 
   
 More  
 time 

 "Yes"  
 starts  
 a  
 new  
 payment.  
 It  
 does  
 not  
 use  
 up  
 one  
 of  
 the  
 three  
 tries.  
 No  
 answer  
 in  
 
 10 s 
 :  
 
 S-01 
 ,  
 and  
 the  
 lock  
 is  
 released. 

 6B 
 Cancel is pressed on S-11 

 Patient 
 
 Kiosk App 
 
 NightShelf Cloud 
 
 Tillbridge 
 and reader 
 
 6.21 
 
 Cancel 

 6.22 
 
 cancel  
 (session,  
 S-11) 

 6.23 
 
 POST 
 
 /v2/terminal-payments/{id}/cancel 

 alt 
 no  
 card  
 had  
 been  
 presented 
 
 6.24 
 
 200  
 canceled 

 a  
 card  
 had  
 already  
 been  
 presented 
 
 6.25 
 
 409  
 card_presented 

 6.26 
 
 please_wait.  
 
 S-11 
   
 stays, 
 
 Cancel  
 removed 

 6.27 
 
 Result  
 
 max 20 s 

 6.28 
 
 If  
 authorized:  
 POST  
 .../void.  
 The 
 
 hold  
 goes  
 within  
 minutes 

 6.29 
 
 canceled.  
 Lock  
 released 

 6.30 

 S-18 
   
 Canceled 

 If  
 Cloud  
 has  
 already  
 sent  
 the  
 releases,  
 it  
 refuses  
 the  
 cancel  
 and  
 the  
 pickup  
 goes  
 on  
 at  
 
 S-12 
 . 
 
 6C 
 The result is late, or never comes 

 Patient 
 
 Kiosk App 
 
 NightShelf Cloud 
 
 Tillbridge 
 gateway 
 
 On-call 
 pharmacist 

 loop 
 every  
 
 5 s 
   
 from  
 2.26,  
 until  
 the  
 status  
 is  
 authorized  
 or  
 final 
 
 6.41 
 
 GET 
 
 /v2/terminal-payments/{id} 

 6.42 
 
 200  
 status 

 alt 
 the  
 webhook  
 or  
 the  
 GET  
 gives  
 the  
 result 
 
 First  
 one  
 wins.  
 The  
 other  
 is  
 answered  
 200  
 and  
 dropped,  
 by  
 event_id  
 and  
 status.  
 An  
 event  
 that  
 would  
 move  
 a  
 payment  
 backward  
 is  
 ignored. 

 no  
 result  
 
 120 s 
   
 after  
 the  
 payment  
 was  
 created 
 
 6.43 
 
 card_result  
 (not 
 
 known) 

 6.44 

 S-18 
   
 Canceled. 
 
 You  
 have  
 not 
 
 been  
 charged 

 6.45 
 
 Page 
   
 patient  
 at  
 kiosk  
 without  
 medicine,  
 payment  
 result 
 
 missing 

 MONEY 
   
 not  
 known.  
 Cloud  
 asks  
 again  
 every  
 
 60 s 
 
 6.46 
 
 When  
 it  
 shows  
 authorized: 
 
 POST  
 .../void.  
 When 
 
 waiting_for_card:  
 POST 
 
 .../cancel 

 Cloud  
 releases  
 the  
 lock.  
 No  
 bay  
 opens  
 on  
 a  
 late  
 approval,  
 as  
 the  
 patient  
 may  
 have  
 gone. 

 "No  
 connection"  
 on  
 the  
 reader: 
   
 the  
 issuer  
 may  
 still  
 have  
 approved.  
 
 S-11 
   
 stays  
 up  
 and  
 this  
 panel  
 decides.  
 120 s  
 is  
 90 s  
 for  
 the  
 card,  
 20 s 
 for  
 processing  
 and  
 two  
 more  
 questions. 
 
 6D 
 The payment cannot be started 

 Patient 
 
 Kiosk App 
 
 NightShelf Cloud 
 
 Tillbridge 
 gateway 
 
 On-call 
 pharmacist 
 
 6.61 
 
 POST  
 /v2/terminal-payments 

 6.62 
 
 409  
 reader_busy,  
 5xx,  
 or  
 no 
 
 answer 

 409:  
 cancel  
 our  
 own  
 leftover  
 payment  
 on  
 this  
 reader,  
 if  
 there  
 is  
 one.  
 5xx  
 or  
 no  
 answer: 
 same  
 Idempotency-Key,  
 so  
 there  
 is  
 never  
 a  
 second  
 payment.  
 Tried  
 every  
 
 5 s for 30 s 
 . 
 On  
 giving  
 up,  
 Cloud  
 finds  
 the  
 payment  
 by  
 its  
 reference  
 and  
 cancels  
 or  
 voids  
 it. 

 opt 
 still  
 refused  
 after  
 
 30 s 
 
 6.63 
 
 not_available.  
 Lock 
 
 released 

 6.64 

 S-20 
   
 Not 
 
 available 

 6.65 
 
 Page 
   
 order  
 number,  
 card  
 service  
 not  
 working
```

## NightShelf\_diagram\_source/svg/07\_bay\_does\_not\_open.svg

[Open the file](output/NightShelf_diagram_source/svg/07_bay_does_not_open.svg) · drawing (SVG), 65 KB

```
Sheet 7. A bay is slow to open, or does not open 

 A bay is slow to open, or does not open 
 The  
 kiosk  
 waits  
 for  
 the  
 controller's  
 own  
 answer,  
 which  
 can  
 take  
 12  
 seconds.  
 The  
 November  
 build  
 gave  
 up  
 at  
 5  
 seconds.  
 It  
 marked  
 16  
 of  
 240  
 bench  
 openings  
 as  
 failed,  
 and  
 12  
 of  
 those  
 bays  
 had  
 opened. 
 Sheet 7 of 15 
 
 NightShelf after-hours pickup, Tazewell Pike Drug 
 Third Creek Kiosk Company 
 Version 1.0 for review, 24 April 2026. Replaces happy path v0.4. 
 
 7A 
 Three ways an opening can end 

 Patient 
 
 Kiosk App 
 
 LBC-24 
 locker bank 
 
 NightShelf Cloud 
 
 On-call 
 pharmacist 
 
 7.1 

 S-22 
   
 Opening  
 bay  
 11 

 7.2 
 
 OPEN  
 bay=11,  
 txid 

 7.3 
 
 ACK 

 The  
 controller  
 pulses  
 the  
 latch  
 at  
 0 s,  
 
 4 s 
   
 and  
 
 8 s 
 ,  
 and 
 stops  
 when  
 the  
 door  
 moves.  
 The  
 kiosk  
 does  
 not  
 send  
 a 
 second  
 OPEN. 

 alt 
 DOOR_OPEN  
 arrives 
 
 7.4 
 
 DOOR_OPEN  
 
 max 12 s 

 7.5 

 S-14 
   
 Bay  
 11  
 is  
 open.  
 Carry 
 
 on  
 at  
 step  
 3.9 

 LATCH_FAIL  
 arrives 
 
 7.6 
 
 LATCH_FAIL  
 
 at 12 s 

 7.7 
 
 EVT_ACK,  
 then  
 STATUS? 
 
 bay=11 

 7.8 
 
 door=CLOSED, 
 
 bay=OCCUPIED 

 7.9 

 S-16* 
   
 Bay  
 11  
 did  
 not  
 open 

 10 s 

 7.10 
 
 event:  
 not  
 opened  
 (bay,  
 door,  
 bay  
 state,  
 time) 

 7.11 
 
 Page 
   
 patient  
 at 
 
 kiosk,  
 bay  
 11  
 did 
 
 not  
 open.  
 Bag, 
 
 door  
 state,  
 time 

 The  
 bag  
 is  
 held 
   
 and  
 will  
 not  
 be  
 charged.  
 The  
 kiosk  
 goes  
 on  
 to  
 the  
 next  
 bay,  
 if  
 there  
 is  
 one  
 (R-16).  
 After  
 the  
 last  
 bay  
 it  
 shows  
 
 S-24 
 :  
 how  
 many  
 bags  
 were 
 taken,  
 the  
 amount,  
 and  
 the  
 handset  
 line. 

 neither  
 has  
 arrived  
 by  
 
 14 s 
 
 7.12 
 
 STATUS?  
 bay=11 

 7.13 
 
 STATUS 

 door=OPEN 
    
 The  
 event  
 was  
 lost.  
 Treat  
 as  
 DOOR_OPEN  
 and  
 show  
 S-14.  
 This  
 happened  
 3  
 times  
 in  
 240. 
 door=CLOSED,  
 bay=CLEAR 
    
 The  
 patient  
 has  
 already  
 taken  
 the  
 bag  
 and  
 shut  
 the  
 door.  
 Treat  
 as  
 taken. 
 door=CLOSED,  
 bay=OCCUPIED 
    
 Treat  
 as  
 LATCH_FAIL. 
 No  
 answer 
    
 As  
 7.26  
 and  
 7.27. 

 Last  
 check. 
   
 STATUS?  
 bay=0  
 at  
 step  
 3.15  
 reads  
 every  
 bay  
 once  
 more  
 before  
 the  
 charge.  
 If  
 a  
 bay  
 marked  
 "not  
 opened"  
 now  
 reads  
 CLEAR,  
 the  
 result  
 is 
 "taken"  
 and  
 it  
 is  
 charged. 
 
 7B 
 The controller refuses, or does not answer 

 Patient 
 
 Kiosk App 
 
 LBC-24 
 locker bank 
 
 NightShelf Cloud 

 alt 
 no  
 ACK  
 or  
 NAK  
 in  
 
 250 ms 
 
 7.21 
 
 OPEN  
 again  
 with  
 the  
 same 

 txid,  
 up  
 to  
 3  
 sends  
 in  
 all 

 The  
 same  
 txid  
 within  
 
 120 s 
   
 is  
 answered  
 ACK  
 and  
 not 
 carried  
 out  
 twice. 

 NAK  
 07,  
 a  
 door  
 is  
 open  
 or  
 an  
 OPEN  
 is  
 running 
 
 7.22 
 
 STATUS?  
 bay=0 

 7.23 

 S-15 
   
 for  
 the 
 
 bay  
 that  
 is 
 
 open.  
 Limits  
 as 
 
 Sheet  
 8B 

 7.24 
 
 When  
 it  
 is  
 closed:  
 OPEN  
 with  
 a 
 
 new 
   
 txid 

 NAK  
 09,  
 supply  
 voltage  
 low 
 
 7.25 
 
 After  
 
 5 s 
 :  
 OPEN  
 with  
 a  
 new 
 
 txid,  
 once.  
 Then  
 as 
 
 LATCH_FAIL 

 NAK  
 04,  
 or  
 no  
 answer  
 to  
 OPEN  
 and  
 STATUS? 
 
 7.26 
 
 event:  
 controller  
 not  
 answering 

 7.27 

 S-16* 
   
 once, 
 
 then  
 
 S-24 

 Bays  
 not  
 yet  
 opened  
 are  
 held.  
 Cloud  
 pages  
 the  
 pharmacist.  
 The  
 kiosk  
 then  
 shows  
 
 S-21 
  
 until  
 HELLO  
 and  
 STATUS?  
 are  
 answered. 
 
 What the March bench log shows (240 openings, firmware 2.3) 
 
 Outcome 
 All 
 Cold  
 bays 
 21  
 to  
 24 
 Seen  
 by  
 the  
 5-second  
 build  
 as 
 
 Opened  
 on  
 pulse  
 1,  
 by  
 1.1 s 
 205 
 32 
 Opened 
 
 Opened  
 on  
 pulse  
 2,  
 4.3  
 to  
 4.9 s 
 19 
 11 
 Opened 
 
 Opened  
 on  
 pulse  
 3,  
 8.3  
 to  
 9.1 s 
 9 
 7 
 Failed 
 
 Opened,  
 but  
 the  
 DOOR_OPEN  
 event  
 was  
 lost 
 3 
 1 
 Failed 
 
 Did  
 not  
 open  
 (LATCH_FAIL,  
 12.0  
 to  
 12.1 s) 
 4 
 0 
 Failed 
 
 True  
 failures 
 1.7% 
 0% 
 Bay  
 11:  
 3  
 of  
 its  
 11.  
 Bay  
 17:  
 1  
 of  
 its 
 6
```

## NightShelf\_diagram\_source/svg/08\_bag\_left\_door\_open.svg

[Open the file](output/NightShelf_diagram_source/svg/08_bag_left_door_open.svg) · drawing (SVG), 64 KB

```
Sheet 8. The bag is left inside, the door is left open, or a door is forced 

 The bag is left inside, the door is left open, or a door is forced 
 The  
 bay  
 sensor  
 is  
 off  
 while  
 a  
 door  
 is  
 open,  
 so  
 a  
 bag  
 can  
 be  
 counted  
 as  
 taken  
 only  
 after  
 its  
 door  
 has  
 closed.  
 The  
 next  
 bay  
 cannot  
 open  
 until  
 then  
 either  
 (NAK  
 07). 
 Sheet 8 of 15 
 
 NightShelf after-hours pickup, Tazewell Pike Drug 
 Third Creek Kiosk Company 
 Version 1.0 for review, 24 April 2026. Replaces happy path v0.4. 
 
 8A 
 The door is closed with the bag still inside (R-15) 

 Patient 
 
 Kiosk App 
 
 LBC-24 
 locker bank 
 
 NightShelf Cloud 
 
 On-call 
 pharmacist 
 
 8.1 
 
 DOOR_CLOSED 

 8.2 
 
 BAY_OCCUPIED 

 max 2 s 

 8.3 
 
 event:  
 bag  
 left  
 inside  
 (bay,  
 time) 

 8.4 

 S-23 
   
 Your  
 bag  
 is  
 still 
 
 in  
 bay  
 07 

 alt 
 patient  
 touches  
 "Open  
 it  
 again" 
 
 8.5 
 
 reopen  
 (session,  
 bay) 

 8.6 
 
 release  
 (same  
 session  
 and  
 bay,  
 new  
 release  
 number) 

 max 30 s 

 8.7 
 
 OPEN  
 with  
 a  
 new 
   
 txid 

 With  
 the  
 old  
 txid  
 the  
 controller  
 would  
 answer  
 ACK  
 and 
 do  
 nothing,  
 for  
 
 120 s 
 . 
 
 8.8 
 
 DOOR_OPEN, 
 
 DOOR_CLOSED,  
 then 

 alt 
 BAY_CLEAR 
 
 8.9 
 
 event:  
 bag  
 taken 

 BAY_OCCUPIED  
 a  
 second  
 time 
 
 8.10 
 
 event:  
 bag  
 left  
 inside,  
 2nd  
 time 

 8.11 
 
 Page 
   
 bag  
 may 
 
 be  
 stuck 

 The  
 bag  
 is  
 held 
   
 and  
 not  
 charged.  
 No  
 third  
 opening.  
 The  
 page  
 gives  
 bay,  
 bag,  
 door  
 closed,  
 sensor  
 occupied,  
 time. 

 patient  
 touches  
 "Leave  
 it  
 here" 
 
 8.12 
 
 event:  
 bag  
 refused 

 MORNING  
 LIST 
   
 bag  
 held  
 at  
 patient's  
 choice,  
 not  
 charged 

 no  
 touch 

 S-19 
   
 as  
 Sheet  
 4C.  
 If  
 unanswered,  
 this  
 bag  
 is  
 held,  
 no  
 further  
 bay  
 opens,  
 and  
 Cloud 
 settles  
 for  
 the  
 bags  
 already  
 taken.  
 MORNING  
 LIST. 

 If  
 any  
 bag  
 was  
 not  
 taken,  
 the  
 last  
 screen  
 is  
 
 S-24 
 ,  
 not  
 
 S-17 
 .  
 If  
 no  
 new  
 release  
 comes  
 in  
 
 30 s 
   
 (connection  
 lost),  
 the  
 bag  
 is  
 held,  
 
 S-24 
   
 is  
 shown, 
 and  
 Cloud  
 pages  
 when  
 the  
 kiosk  
 is  
 back. 
 
 8B 
 The door is left open 

 Patient 
 
 Kiosk App 
 
 LBC-24 
 locker bank 
 
 NightShelf Cloud 
 
 On-call 
 pharmacist 
 
 8.31 
 
 DOOR_AJAR  
 
 45 s 

 after  
 opening 

 8.32 

 S-15 
   
 Close  
 the 
 
 door.  
 Also 
 
 spoken 

 8.33 
 
 DOOR_AJAR  
 again 

 105 s 

 8.34 
 
 event:  
 door  
 still  
 open 

 8.35 
 
 Page 
   
 door  
 open 

 8.36 
 
 DOOR_AJAR  
 again 

 165 s 

 8.37 
 
 event:  
 stopped.  
 Bays  
 not  
 yet  
 opened  
 are  
 held 

 S-15 
   
 stays  
 up  
 until  
 the  
 door  
 closes,  
 however  
 long  
 that  
 takes.  
 The  
 kiosk  
 keeps  
 its  
 own  
 clock  
 from  
 DOOR_OPEN  
 and  
 asks  
 STATUS? 
 every  
 
 10 s 
 ,  
 so  
 a  
 lost  
 event  
 changes  
 nothing.  
 The  
 page  
 gives  
 bay,  
 bag,  
 time  
 opened,  
 and  
 whether  
 the  
 column  
 is  
 cold  
 (a  
 cold  
 column 
 warms  
 about  
 1  
 degree  
 C  
 a  
 minute). 

 alt 
 door  
 closes  
 before  
 
 165 s 
 
 BAY_CLEAR  
 or  
 BAY_OCCUPIED  
 follows.  
 Carry  
 on  
 as  
 Sheet  
 3  
 or  
 8A,  
 with  
 the  
 next  
 bay. 

 door  
 closes  
 later 
 
 The  
 bay  
 is  
 read,  
 then  
 
 S-17 
   
 or  
 
 S-24 
 .  
 Cloud  
 settles.  
 No  
 further  
 bay  
 opens,  
 as  
 the  
 patient  
 may  
 have  
 gone. 

 door  
 does  
 not  
 close 
 
 The  
 bay  
 is  
 unknown.  
 Nothing  
 is  
 charged  
 yet.  
 Sheet  
 10D. 

 8C 
 A door opens that nobody released 

 Patient 
 
 Kiosk App 
 
 LBC-24 
 locker bank 
 
 NightShelf Cloud 
 
 On-call 
 pharmacist 
 
 8.51 
 
 DOOR_OPEN  
 with 
 
 no  
 OPEN  
 outstanding 

 8.52 
 
 event:  
 door  
 forced  
 (bay,  
 time) 

 8.53 
 
 Page 
   
 at  
 once. 
 
 Bay,  
 bag,  
 time 

 8.54 

 S-15 
   
 Please 
 
 close  
 the  
 door 

 No  
 payment  
 is  
 touched.  
 After  
 the  
 door  
 closes,  
 the  
 bay  
 reading  
 goes  
 to  
 the 
 pharmacist  
 and  
 the  
 Morning  
 List.
```

## NightShelf\_diagram\_source/svg/09\_connection\_and\_power.svg

[Open the file](output/NightShelf_diagram_source/svg/09_connection_and_power.svg) · drawing (SVG), 74 KB

```
Sheet 9. The connection is lost, or the power fails 

 The connection is lost, or the power fails 
 In  
 the  
 February  
 survey  
 the  
 router  
 dropped  
 nine  
 times  
 in  
 fourteen  
 days:  
 six  
 under  
 30  
 seconds,  
 the  
 longest  
 11  
 minutes.  
 The  
 kiosk  
 writes  
 every  
 step  
 to  
 its  
 encrypted  
 drive  
 before  
 acting  
 on  
 it  
 (R-18). 
 Sheet 9 of 15 
 
 NightShelf after-hours pickup, Tazewell Pike Drug 
 Third Creek Kiosk Company 
 Version 1.0 for review, 24 April 2026. Replaces happy path v0.4. 
 
 9A 
 Connection lost before any bay is released 

 Patient 
 
 Kiosk App 
 
 NightShelf Cloud 
 
 Tillbridge / 
 ScriptLedger 
 
 9.1 
 
 ping  
 every  
 
 5 s 

 No  
 answer  
 for  
 
 10 s 
   
 means  
 the  
 connection  
 is  
 down.  
 The  
 present  
 screen 
 stays  
 up  
 and  
 the  
 kiosk  
 tries  
 again  
 every  
 
 5 s 
 . 

 alt 
 back  
 within  
 
 60 s 
 
 9.2 
 
 resume  
 (session,  
 last 
 
 event  
 number) 

 9.3 
 
 session_state.  
 The  
 kiosk 
 
 goes  
 to  
 that  
 step: 
 
 approved,  
 declined,  
 or 
 
 release 

 still  
 down  
 after  
 
 60 s 

 9.4 
 
 Writes  
 "session  
 closed,  
 nothing  
 opened"  
 to 
 
 the  
 drive 
 
 9.5 

 S-21 
   
 Out  
 of 
 
 service 

 S-21 
   
 stays  
 until  
 the  
 connection  
 is  
 back.  
 From  
 now  
 on  
 the  
 kiosk  
 refuses 
 any  
 release  
 for  
 that  
 session.  
 A  
 bay  
 never  
 opens  
 for  
 a  
 patient  
 who  
 has  
 left. 
 
 Meanwhile in Cloud 
 
 Card  
 approved,  
 but  
 no  
 release_received  
 in  
 
 60 s 
 :  
 page 
   
 the  
 pharmacist, 
 patient  
 at  
 kiosk  
 without  
 medicine,  
 kiosk  
 offline.  
 Do  
 not  
 void  
 yet.  
 Card  
 not 
 read  
 yet:  
 cancel  
 the  
 payment. 
 
 When the connection returns 
 
 9.6 
 
 resume  
 (session  
 closed, 
 
 nothing  
 opened) 

 9.7 
 
 POST  
 .../void 
 
 (or  
 cancel) 

 9.8 
 
 DELETE 
 
 checkout-lock 

 9.9 
 
 Text,  
 if  
 a  
 card  
 was  
 approved:  
 you  
 have  
 not 
 
 been  
 charged 

 9.10 

 S-01 
   
 Start 

 Exception:  
 on  
 
 S-09 
   
 there  
 is  
 no  
 
 60 s 
   
 limit.  
 Nothing  
 is  
 locked  
 or  
 charged  
 there. 
 
 9B 
 Connection lost after the bays are released 

 Patient 
 
 Kiosk App 
 
 NightShelf Cloud 
 
 On-call 
 pharmacist 
 
 9.31 
 
 release  
 for  
 each  
 bay 

 9.32 
 
 release_received 

 9.33 
 
 Connection  
 lost 

 The  
 kiosk  
 already  
 holds  
 every  
 release  
 it  
 needs.  
 It  
 opens  
 the  
 bays 
 as  
 on  
 Sheet  
 3.  
 The  
 patient  
 sees  
 no  
 difference. 

 9.34 
 
 Writes  
 each  
 step  
 to  
 the  
 drive  
 with  
 its  
 time 
 
 and  
 event  
 number 
 
 9.35 

 S-17 
   
 or 

 S-24 

 alt 
 connection  
 back  
 within  
 
 15 min 
   
 of  
 the  
 last  
 message 
 
 9.36 
 
 Every  
 event  
 not  
 yet 
 
 answered,  
 in  
 order, 
 
 with  
 the  
 original 
 
 times 

 9.37 
 
 event_saved,  
 one  
 by 
 
 one 

 Repeats  
 are  
 dropped  
 by  
 session  
 and  
 event  
 number.  
 Charge,  
 sale 
 and  
 receipt  
 as  
 Sheet  
 3B.  
 The  
 receipt  
 is  
 late.  
 Nobody  
 is  
 paged. 

 silent  
 for  
 
 15 min 
 
 9.38 
 
 Page 
   
 kiosk 
 
 silent 

 The  
 page  
 gives  
 bays,  
 bags,  
 and  
 the  
 time  
 of  
 the  
 last  
 event.  
 
 15 min 
  
 is  
 longer  
 than  
 the  
 longest  
 outage  
 in  
 the  
 survey  
 (11 min).  
 From  
 here 
 see  
 Sheet  
 10D. 

 9C 
 Power cut while bays are being opened 

 Patient 
 
 Kiosk App 
 
 LBC-24 
 locker bank 
 
 NightShelf Cloud 
 
 The  
 screen  
 goes  
 dark.  
 Latches  
 stay  
 locked.  
 An  
 open  
 door  
 stays 
 open.  
 The  
 controller  
 forgets  
 its  
 events. 

 9.51 
 
 Restarts  
 and  
 reads  
 the  
 drive:  
 release,  
 bay, 
 
 txid,  
 last  
 step  
 written 
 
 9.52 
 
 HELLO,  
 then 
 
 STATUS?  
 bay=0 

 9.53 
 
 Door  
 and  
 bay  
 state 
 
 of  
 all  
 24  
 bays 

 alt 
 "about  
 to  
 open"  
 was  
 written,  
 and  
 no  
 result 
 
 CLOSED,  
 CLEAR 
    
 taken 
 CLOSED,  
 OCCUPIED 
    
 not  
 taken,  
 held 
 OPEN,  
 UNREAD 
    
 S-15,  
 then  
 read  
 the  
 bay  
 once  
 it  
 is  
 closed  
 (8B) 

 no  
 OPEN  
 was  
 sent  
 for  
 a  
 bay 
 
 Not  
 taken,  
 held. 

 The  
 kiosk  
 never  
 repeats  
 an  
 OPEN  
 after  
 a  
 restart. 
   
 A  
 door  
 that  
 opened  
 before  
 the  
 cut  
 could 
 open  
 twice,  
 or  
 open  
 for  
 nobody. 
 
 9.54 
 
 resume,  
 then  
 every  
 event  
 not  
 yet  
 answered, 
 
 then  
 release_done 

 9.55 

 S-17 
   
 or 

 S-24 

 S-17 
   
 if  
 every  
 bag  
 was  
 taken.  
 Otherwise  
 
 S-24 
   
 with  
 the  
 handset  
 line,  
 and  
 Cloud  
 pages 
   
 the 
 pharmacist.  
 Cloud  
 then  
 settles  
 as  
 Sheet  
 10A. 
 
 No  
 open  
 session  
 on  
 the  
 drive: 
   
 straight  
 to  
 
 S-01 
 .  
 Cut  
 before  
 any  
 release: 
   
 the  
 kiosk  
 reports 
 "session  
 closed,  
 nothing  
 opened",  
 as  
 9.6.  
 If  
 Cloud  
 hears  
 nothing  
 for  
 
 15 min 
   
 after  
 a  
 release, 
 it  
 pages  
 as  
 9B.
```

## NightShelf\_diagram\_source/svg/10\_settling.svg

[Open the file](output/NightShelf_diagram_source/svg/10_settling.svg) · drawing (SVG), 71 KB

```
Sheet 10. Settling the money and the record when something went differently 

 Settling the money and the record when something went differently 
 Cloud  
 does  
 this  
 work  
 after  
 the  
 patient  
 has  
 finished.  
 It  
 retries  
 by  
 itself  
 and  
 pages  
 nobody  
 for  
 a  
 retry.  
 The  
 pharmacist  
 is  
 asked  
 only  
 when  
 a  
 bag  
 is  
 unaccounted  
 for. 
 Sheet 10 of 15 
 
 NightShelf after-hours pickup, Tazewell Pike Drug 
 Third Creek Kiosk Company 
 Version 1.0 for review, 24 April 2026. Replaces happy path v0.4. 
 
 10A 
 Not every bag was taken 

 NightShelf Cloud 
 
 ScriptLedger 
 
 Tillbridge 
 gateway 
 
 Starts  
 when  
 every  
 bay  
 in  
 the  
 order  
 is  
 known:  
 taken,  
 or  
 held. 

 alt 
 amount  
 due  
 for  
 the  
 bags  
 taken  
 is  
 more  
 than  
 $0.00 
 
 10.1 
 
 POST  
 .../capture  
 amount  
 =  
 sum  
 of  
 the  
 bags  
 taken 

 10.2 
 
 200  
 captured 

 MONEY 
   
 only  
 that  
 sum  
 is  
 taken.  
 Tillbridge  
 lets  
 go  
 of  
 the  
 remainder  
 at  
 the  
 same  
 time.  
 One  
 capture  
 per  
 approval. 
 
 10.3 
 
 POST  
 /sale:  
 lines  
 sold  
 and  
 held, 
 
 amount_collected  
 =  
 the  
 same  
 sum 

 amount  
 due  
 for  
 the  
 bags  
 taken  
 is  
 $0.00,  
 or  
 none  
 was  
 taken 
 
 10.4 
 
 POST  
 .../void,  
 if  
 a  
 card  
 was  
 approved 

 10.5 
 
 POST  
 /sale:  
 lines  
 sold  
 and  
 held, 
 
 amount_collected  
 0,  
 no  
 payment_id 

 Example:  
 order  
 D  
 if  
 bay  
 18  
 fails.  
 The  
 bag  
 in  
 bay  
 09  
 costs  
 $0.00,  
 so  
 the  
 $62.80  
 approval  
 is  
 voided. 

 10.6 
 
 201.  
 Held  
 bags  
 stay  
 in  
 will-call  
 under  
 a 
 
 new  
 order  
 number 

 The  
 receipt  
 text  
 gives  
 the  
 amount  
 collected  
 and  
 says  
 how  
 many  
 bags  
 are  
 held  
 at  
 the  
 pharmacy. 
 
 10B 
 The lock runs out 

 NightShelf Cloud 
 
 ScriptLedger 
 
 Tillbridge 
 gateway 
 
 10.21 
 
 PUT  
 checkout-lock,  
 once,  
 at  
 
 210 s 
 . 
 
 New  
 expiry  
 240 s  
 later 

 10.22 
 
 At  
 
 450 s 
 ,  
 if  
 still  
 needed:  
 POST 
 
 checkout-lock  
 again 

 alt 
 201  
 locked  
 again 
 
 Carry  
 on.  
 Compare  
 the  
 order  
 with  
 
 S-07 
   
 as  
 at  
 step  
 2.24. 

 409,  
 423  
 or  
 503,  
 and  
 no  
 bay  
 released  
 yet 
 
 10.23 
 
 POST  
 .../void,  
 or  
 cancel 

 S-18 
   
 You  
 have  
 not  
 been  
 charged.  
 Page: 
   
 order  
 number,  
 reason. 

 409,  
 423  
 or  
 503,  
 and  
 a  
 bay  
 has  
 been  
 released 
 
 The  
 handover  
 is  
 not  
 stopped. 
 
 10.24 
 
 POST  
 /sale  
 with  
 release_ref  
 in  
 place 
 
 of  
 lock_token 

 10.25 
 
 202  
 Late  
 sale,  
 listed  
 for  
 the 
 
 pharmacist's  
 review 

 10C 
 The charge or the sale is not accepted 

 NightShelf Cloud 
 
 ScriptLedger 
 
 Tillbridge 
 gateway 

 alt 
 capture:  
 5xx  
 or  
 no  
 answer 
 
 10.41 
 
 Again  
 with  
 the  
 same  
 Idempotency-Key,  
 after  
 
 5 s 
 ,  
 then  
 every  
 
 5 min 

 MORNING  
 LIST 
   
 if  
 not  
 accepted  
 after  
 
 60 min 
 .  
 Retries  
 go  
 on.  
 The  
 sale  
 and  
 the  
 receipt  
 wait  
 for  
 the  
 charge. 

 sale:  
 503  
 (02:00  
 to  
 02:20)  
 or  
 no  
 answer 
 
 10.42 
 
 Again  
 with  
 the  
 same  
 client_ref  
 every 

 5 min 
 .  
 release_ref  
 if  
 the  
 lock  
 has  
 run 
 
 out 

 MORNING  
 LIST 
   
 if  
 not  
 accepted  
 after  
 
 60 min 
 .  
 Retries  
 go  
 on.  
 The  
 receipt  
 has  
 already  
 gone. 

 capture  
 409  
 not_authorized,  
 sale  
 409  
 already_sold  
 or  
 422  
 amount_mismatch 
 
 MORNING  
 LIST 
   
 at  
 once,  
 no  
 retry.  
 Each  
 bay,  
 bag,  
 door  
 event,  
 time,  
 amount  
 approved,  
 amount  
 taken 

 10D 
 A bay is still unknown 

 NightShelf Cloud 
 
 ScriptLedger 
 
 Tillbridge 
 gateway 
 
 On-call 
 pharmacist 
 
 The  
 pharmacist  
 has  
 been  
 paged  
 already  
 (8B  
 or  
 9B),  
 with  
 bay,  
 bag,  
 last  
 door  
 event  
 and  
 time.  
 Nothing  
 is  
 charged  
 while  
 a  
 bay  
 is 
 unknown. 

 alt 
 the  
 kiosk  
 reports,  
 or  
 the  
 door  
 closes 
 
 The  
 controller's  
 reading  
 settles  
 it.  
 Go  
 to  
 10A. 

 the  
 pharmacist  
 settles  
 it  
 in  
 the  
 NightShelf  
 console  
 (R-22) 
 
 10.61 
 
 For  
 each  
 bay:  
 bag  
 taken,  
 or  
 not  
 taken 

 Go  
 to  
 10A.  
 If  
 the  
 kiosk  
 later  
 reports  
 something  
 different:  
 MORNING  
 LIST 
 ,  
 with  
 both  
 accounts. 

 still  
 unknown  
 
 22 h 
   
 after  
 approval 
 
 10.62 
 
 Capture  
 for  
 the  
 bags  
 known  
 to  
 be  
 taken.  
 If  
 none,  
 void 

 10.63 
 
 POST  
 /sale:  
 unknown  
 bag 
 
 entered  
 as  
 held 

 MORNING  
 LIST 
   
 "not  
 confirmed,  
 look  
 in  
 bay".  
 Bay,  
 bag,  
 last  
 door  
 event,  
 time,  
 amount  
 not  
 charged 

 Why  
 not  
 leave  
 it  
 for  
 the  
 morning. 
   
 The  
 approval  
 lapses  
 at  
 
 24 h 
   
 and  
 cannot  
 be  
 extended.  
 From  
 Saturday  
 13:00  
 to  
 Monday  
 08:30  
 is 
 43.5 h,  
 so  
 a  
 Saturday  
 approval  
 can  
 lapse  
 before  
 staff  
 see  
 the  
 Morning  
 List.
```

## NightShelf\_diagram\_source/svg/11\_example\_order\_C\_part\_1.svg

[Open the file](output/NightShelf_diagram_source/svg/11_example_order_C_part_1.svg) · drawing (SVG), 51 KB

```
Sheet 11. Worked example, part 1: order C, from the code to an approved $49.15 

 Worked example, part 1: order C, from the code to an approved $49.15 
 Sample  
 order  
 C  
 (NS-20422)  
 from  
 the  
 scope  
 document.  
 Three  
 bags,  
 counselling  
 mark  
 "offer",  
 which  
 this  
 patient  
 declines.  
 Clock  
 times,  
 session,  
 payment  
 and  
 lock  
 numbers  
 are  
 made  
 up  
 for  
 the  
 example. 
 Sheet 11 of 15 
 
 NightShelf after-hours pickup, Tazewell Pike Drug 
 Third Creek Kiosk Company 
 Version 1.0 for review, 24 April 2026. Replaces happy path v0.4. 
 
 11A 
 19:40:00 to 19:42:00 

 Patient 
 Maria 
 
 Kiosk App 
 
 NightShelf Cloud 
 
 ScriptLedger 
 
 Tillbridge 
 and reader 
 19:40:00 
 
 11.1 
 
 Start.  
 Code  
 on  
 
 S-02 
 ,  
 date 
 
 of  
 birth  
 on  
 
 S-04 

 19:40:39 
 
 11.2 
 
 find_order 

 11.3 
 
 GET 
 
 /pickups?code=&dob= 

 11.4 
 
 200  
 NS-20422,  
 offer, 
 
 amount_due  
 49.15 

 11.5 
 
 order  
 (ns-sess-4b7e12,  
 3 
 
 bags:  
 10.00,  
 4.15,  
 35.00) 

 19:40:41 
 
 11.6 

 S-07 
   
 3  
 bags  
 ready. 
 
 Amount  
 due  
 $49.15 

 19:41:01 
 
 11.7 
 
 Continue 

 11.8 

 S-08 
   
 Counselling  
 offer 

 19:41:10 
 
 11.9 
 
 No,  
 thank  
 you 

 11.10 
 
 counselling_declined 

 11.11 
 
 POST  
 .../counselling 
 
 result=declined 

 11.12 
 
 201 

 11.13 

 S-10 
   
 Signature 

 19:41:29 
 
 11.14 
 
 Signs,  
 Done 

 11.15 
 
 signature 

 19:41:30 
 
 11.16 
 
 POST  
 .../checkout-lock 

 11.17 
 
 201  
 lk_9Rt4,  
 expires 
 
 19:45:30 

 LOCK 
   
 on.  
 Renewal  
 would  
 be  
 due  
 at  
 19:45:00.  
 It  
 is  
 not 
 needed. 
 
 11.18 
 
 GET  
 /orders/NS-20422 

 11.19 
 
 200  
 Amounts  
 unchanged 

 19:41:31 
 
 11.20 
 
 POST  
 /v2/terminal-payments  
 amount=4915, 
 
 capture=manual,  
 reference=ns-sess-4b7e12-1 

 11.21 
 
 202  
 tp_83c1f0,  
 waiting_for_card 

 11.22 

 S-11 
   
 Amount  
 due 
 
 $49.15 

 19:41:54 
 
 11.23 
 
 Presents  
 a  
 card  
 at  
 the  
 reader 

 19:41:59 
 
 11.24 
 
 payment.authorized  
 4915 

 MONEY 
   
 $49.15  
 approved  
 and  
 held.  
 $0.00  
 taken.  
 The  
 approval  
 lapses  
 at  
 19:41:59 
 tomorrow. 
 19:42:00 
 
 11.25 

 S-12* 
   
 Card  
 approved 

 Order C as ScriptLedger returns it, and as the kiosk opens it 
 
 Bag 
 Bay 
 Amount  
 due 
 Opened 
 On  
 screen 
 
 NS-20422-1 
 22  
 (cold) 
 $35.00 
 Third,  
 cold  
 is  
 last 
 Bag  
 3  
 of  
 3 
 
 NS-20422-2 
 07 
 $10.00 
 First 
 Bag  
 1  
 of  
 3 
 
 NS-20422-3 
 11 
 $4.15 
 Second 
 Bag  
 2  
 of  
 3 
 
 Total 
 $49.15 
 
 What to notice 
 
 1 
 ScriptLedger  
 lists  
 the  
 cold  
 bag  
 first.  
 The  
 kiosk  
 opens  
 it  
 last  
 (R-14),  
 so  
 "Bag  
 1  
 of  
 3"  
 on  
 the  
 screen  
 is 
 not  
 bag  
 1  
 in  
 ScriptLedger.  
 Records  
 always  
 use  
 the  
 bag  
 number  
 NS-20422-n  
 and  
 the  
 bay. 
 
 2 
 Counselling  
 declined  
 is  
 posted  
 at  
 19:41:10,  
 before  
 the  
 lock  
 at  
 19:41:30.  
 The  
 other  
 way  
 round 
 ScriptLedger  
 would  
 answer  
 423. 
 
 3 
 The  
 payment  
 carries  
 our  
 session  
 number  
 as  
 its  
 reference  
 and  
 no  
 description.  
 Tillbridge  
 prints  
 the 
 description  
 on  
 receipts  
 and  
 puts  
 it  
 in  
 the  
 files  
 sent  
 to  
 the  
 bank. 
 
 4 
 Amounts  
 are  
 in  
 cents  
 for  
 Tillbridge  
 (4915)  
 and  
 in  
 dollars  
 for  
 ScriptLedger  
 (49.15). 
 
 5 
 The  
 bag  
 numbers  
 -1,  
 -2  
 and  
 -3  
 follow  
 the  
 pattern  
 in  
 ScriptLedger's  
 own  
 example  
 (NS-20411-1). 
 
 6 
 If  
 this  
 patient  
 had  
 said  
 yes  
 to  
 counselling,  
 Sheet  
 5  
 would  
 come  
 between  
 11.9  
 and  
 11.13,  
 and 
 everything  
 from  
 there  
 would  
 be  
 later  
 by  
 the  
 length  
 of  
 the  
 call.
```

## NightShelf\_diagram\_source/svg/12\_example\_order\_C\_part\_2.svg

[Open the file](output/NightShelf_diagram_source/svg/12_example_order_C_part_2.svg) · drawing (SVG), 59 KB

```
Sheet 12. Worked example, part 2: bay 11 does not open, $45.00 is charged 

 Worked example, part 2: bay 11 does not open, $45.00 is charged 
 Bays  
 07  
 and  
 22  
 open  
 and  
 Maria  
 takes  
 both  
 bags.  
 Bay  
 11  
 fails.  
 She  
 is  
 charged  
 $10.00  
 +  
 $35.00  
 =  
 $45.00.  
 The  
 $4.15  
 bag  
 stays  
 in  
 bay  
 11  
 and  
 is  
 not  
 charged.  
 EVT_ACK  
 frames  
 and  
 drive  
 writes  
 are  
 as  
 Sheet  
 3  
 and  
 are  
 left  
 out  
 here. 
 Sheet 12 of 15 
 
 NightShelf after-hours pickup, Tazewell Pike Drug 
 Third Creek Kiosk Company 
 Version 1.0 for review, 24 April 2026. Replaces happy path v0.4. 
 
 12A 
 The three bays 

 Patient 
 Maria 
 
 Kiosk App 
 
 LBC-24 
 locker bank 
 
 NightShelf Cloud 
 
 On-call 
 pharmacist 
 19:42:00 
 
 12.1 
 
 release  
 5101  
 bay  
 07,  
 5102  
 bay  
 11,  
 5103  
 bay  
 22 

 Bay 07, $10.00 
 19:42:05 
 
 12.2 

 S-22 
   
 Opening  
 bay  
 07 

 12.3 
 
 OPEN  
 bay=07  
 txid=3A01 

 19:42:06 
 
 12.4 
 
 DOOR_OPEN 

 12.5 

 S-14 
   
 Bay  
 07  
 is  
 open. 
 
 Bag  
 1  
 of  
 3 

 12.6 
 
 Takes  
 the  
 bag,  
 closes  
 the  
 door 

 19:42:21 
 
 12.7 
 
 DOOR_CLOSED, 
 
 BAY_CLEAR 

 12.8 
 
 Bay  
 07:  
 taken 

 Bay 11, $4.15 
 19:42:21 
 
 12.9 

 S-22 
   
 Opening  
 bay  
 11 

 12.10 
 
 OPEN  
 bay=11  
 txid=3A02 

 19:42:33 
 
 12.11 
 
 LATCH_FAIL  
 
 12 s 

 12.12 
 
 STATUS?  
 bay=11 

 12.13 
 
 door=CLOSED, 
 
 bay=OCCUPIED 

 12.14 

 S-16* 
   
 Bay  
 11  
 did  
 not 
 
 open  
 
 10 s 

 12.15 
 
 Bay  
 11:  
 not  
 opened 

 19:42:34 
 
 12.16 
 
 Page 
   
 bay  
 11  
 did 
 
 not  
 open 

 Bay 22, cold, $35.00 
 19:42:43 
 
 12.17 

 S-22 
   
 Opening  
 bay  
 22 

 12.18 
 
 OPEN  
 bay=22  
 txid=3A03 

 19:42:48 
 
 12.19 
 
 DOOR_OPEN  
 (pulse  
 2) 

 12.20 

 S-14 
   
 Bay  
 22  
 is  
 open. 
 
 Bag  
 3  
 of  
 3 

 12.21 
 
 Takes  
 the  
 bag,  
 closes  
 the  
 door 

 19:43:02 
 
 12.22 
 
 DOOR_CLOSED, 
 
 BAY_CLEAR 

 12.23 
 
 STATUS?  
 bay=0, 
 
 answered 

 12.24 
 
 release_done:  
 07  
 taken,  
 11  
 not  
 opened,  
 22  
 taken 

 12.25 

 S-24 
   
 You  
 took  
 2  
 of  
 3 
 
 bags.  
 $45.00 

 12B 
 Charge, record, receipt 

 Patient 
 Maria 
 
 NightShelf Cloud 
 
 ScriptLedger 
 
 Tillbridge 
 gateway 
 19:43:03 
 
 12.31 
 
 POST  
 .../tp_83c1f0/capture  
 amount=4500 

 12.32 
 
 200  
 captured.  
 415  
 let  
 go 

 19:43:04 
 
 12.33 
 
 POST  
 .../sale 

 12.34 
 
 201  
 Posted.  
 Lock  
 off 
 
 after  
 94 s 

 19:43:05 
 
 12.35 
 
 Text  
 message  
 receipt, 
 
 $45.00 

 The money 
 
 Bag 
 Bay 
 Due 
 Outcome 
 Charged 
 
 NS-20422-2 
 07 
 $10.00 
 Taken 
 $10.00 
 
 NS-20422-3 
 11 
 $4.15 
 Not  
 opened,  
 held 
 $0.00 
 
 NS-20422-1 
 22 
 $35.00 
 Taken 
 $35.00 
 
 Approved,  
 then  
 charged 
 $49.15 
 $45.00 
 
 Let  
 go  
 on  
 the  
 card 
 $4.15 
 
 The sale sent at 12.33 
 
 Field 
 Value 
 
 client_ref 
 ns-sess-4b7e12 
 
 lock_token 
 lk_9Rt4 
 
 signature_ref 
 sig_01K3C 
 
 payment_id 
 tp_83c1f0 
 
 amount_collected 
 45.00  
 (=  
 35.00  
 +  
 10.00) 
 
 lines 
 NS-20422-1  
 sold 
 ,  
 NS-20422-2  
 sold 
 ,  
 NS-20422-3  
 held 
 
 What Maria sees and receives 
 
 Where 
 Words 
 
 S-24 
 You  
 took  
 2  
 of  
 3  
 bags.  
 Your  
 card  
 will  
 be  
 charged  
 $45.00.  
 The  
 bag  
 in  
 bay  
 11  
 stays  
 here.  
 You  
 have  
 not 
 been  
 charged  
 for  
 it.  
 Pick  
 up  
 the  
 handset  
 to  
 talk  
 with  
 a  
 pharmacist. 
 
 Receipt 
 Tazewell  
 Pike  
 Drug:  
 2  
 bags  
 collected,  
 $45.00  
 charged  
 to  
 your  
 card.  
 1  
 bag  
 is  
 held  
 at  
 the  
 pharmacy. 
 You  
 have  
 not  
 been  
 charged  
 for  
 it. 
 
 What the Morning List shows 
 
 Entry 
 
 NS-20422.  
 Bay  
 11,  
 bag  
 NS-20422-3,  
 held 
 .  
 OPEN  
 19:42:21,  
 LATCH_FAIL  
 19:42:33,  
 door  
 CLOSED,  
 bay  
 OCCUPIED.  
 Paged 
 19:42:34.  
 Approved  
 $49.15,  
 charged  
 $45.00,  
 not  
 charged  
 $4.15.  
 Bag  
 is  
 now  
 in  
 will-call  
 under  
 a  
 new  
 order  
 number,  
 $4.15  
 due.
```

## NightShelf\_diagram\_source/svg/13\_waits\_and\_who\_is\_told.svg

[Open the file](output/NightShelf_diagram_source/svg/13_waits_and_who_is_told.svg) · drawing (SVG), 64 KB

```
Sheet 13. Every wait with a limit, and who is told 

 Every wait with a limit, and who is told 
 "Set  
 by"  
 says  
 whether  
 a  
 limit  
 comes  
 from  
 a  
 supplier,  
 from  
 the  
 scope  
 document,  
 or  
 was  
 chosen  
 for  
 these  
 diagrams.  
 Chosen  
 limits  
 are  
 ours  
 to  
 change. 
 Sheet 13 of 15 
 
 NightShelf after-hours pickup, Tazewell Pike Drug 
 Third Creek Kiosk Company 
 Version 1.0 for review, 24 April 2026. Replaces happy path v0.4. 
 Waits 
 
 Wait 
 Limit 
 At  
 the  
 limit 
 Set  
 by 
 Sheet 
 
 Nobody  
 touches  
 the  
 screen 
 45 s,  
 then  
 10 s 
 S-19,  
 then  
 the  
 session  
 ends 
 R-05 
 4C 
 
 S-10  
 after  
 a  
 pharmacist  
 call 
 5 min,  
 or  
 first  
 touch 
 The  
 45 s  
 above  
 starts 
 Chosen 
 5A 
 
 End  
 screens  
 (S-06,  
 S-17,  
 S-18,  
 S-20, 
 S-24) 
 45 s 
 S-01 
 Chosen 
 4C 
 
 Pharmacist  
 call 
 No  
 limit 
 Moves  
 on  
 when  
 the  
 entry  
 is  
 read.  
 Read 
 every  
 5 s 
 R-08.  
 ScriptLedger 
 (5 s) 
 5A 
 
 Order  
 lock 
 240 s 
 Renewed  
 once  
 at  
 210 s,  
 ends  
 at  
 450 s,  
 then 
 locked  
 again 
 ScriptLedger.  
 210 s 
 chosen 
 10B 
 
 Order  
 locked  
 by  
 someone  
 else 
 30 s,  
 every  
 5 s 
 S-20  
 and  
 a  
 page 
 Chosen 
 4B 
 
 ScriptLedger  
 maintenance 
 20 min,  
 02:00  
 to  
 02:20 
 S-21  
 before  
 a  
 card.  
 A  
 sale  
 waits  
 and  
 is  
 sent 
 later 
 ScriptLedger 
 4B,  
 10C 
 
 Card  
 presented 
 90 s 
 S-19 
 Tillbridge 
 6A 
 
 Card  
 processing 
 2  
 to  
 5 s  
 usual,  
 20 s 
 most 
 See  
 next  
 line 
 Tillbridge 
 2B 
 
 Payment  
 result,  
 from  
 create 
 120 s,  
 read  
 every  
 5 s 
 S-18  
 and  
 a  
 page.  
 Voided  
 if  
 approved  
 later 
 Chosen 
 6C 
 
 Answer  
 to  
 a  
 Tillbridge  
 webhook 
 10 s 
 Tillbridge  
 sends  
 it  
 again,  
 for  
 24 h 
 Tillbridge 
 2B 
 
 Card  
 approved  
 screen  
 S-12 
 5 s 
 S-22 
 Chosen 
 2B 
 
 Kiosk  
 confirms  
 the  
 releases 
 60 s 
 Page 
 Chosen 
 9A 
 
 ACK  
 or  
 NAK  
 to  
 a  
 controller  
 frame 
 250 ms 
 Same  
 frame  
 again,  
 3  
 sends  
 in  
 all 
 Ostrander.  
 3  
 chosen 
 7B 
 
 Door  
 opens 
 12 s,  
 pulses  
 at  
 0,  
 4,  
 8 s 
 LATCH_FAIL 
 Ostrander 
 7A 
 
 Kiosk  
 waits  
 for  
 DOOR_OPEN  
 or 
 LATCH_FAIL 
 14 s 
 STATUS?  
 Covers  
 12 s  
 and  
 two  
 repeats 
 Chosen 
 7A 
 
 Same  
 txid  
 ignored 
 120 s 
 A  
 new  
 opening  
 needs  
 a  
 new  
 txid 
 Ostrander 
 7B,  
 8A 
 
 Bay  
 read  
 after  
 the  
 door  
 closes 
 2 s 
 No  
 event  
 by  
 4 s:  
 STATUS? 
 Ostrander.  
 4 s  
 chosen 
 3A 
 
 Door  
 left  
 open 
 45 s,  
 then  
 every  
 60 s 
 S-15  
 at  
 45 s,  
 page  
 at  
 105 s,  
 stop  
 at  
 165 s 
 Ostrander.  
 Actions 
 chosen 
 8B 
 
 "Bay  
 did  
 not  
 open"  
 S-16 
 10 s 
 Next  
 bay,  
 or  
 S-24 
 Chosen 
 7A 
 
 Second  
 release  
 after  
 a  
 bag  
 is  
 left  
 inside 
 30 s 
 Bag  
 held 
 Chosen 
 8A 
 
 Connection  
 down 
 Known  
 at  
 10 s,  
 limit 
 60 s 
 S-21.  
 Not  
 on  
 S-09,  
 and  
 not  
 once  
 bays  
 are 
 released 
 Chosen 
 9A 
 
 Kiosk  
 silent  
 after  
 a  
 release 
 15 min 
 Page 
 Chosen.  
 Longest 
 outage  
 11 min 
 9B 
 
 Charge  
 or  
 sale  
 retried 
 5 s,  
 then  
 every  
 5 min 
 Morning  
 List  
 if  
 not  
 accepted  
 for  
 60 min 
 Chosen 
 10C 
 
 Approval  
 on  
 the  
 card 
 24 h 
 Lapses.  
 Cloud  
 settles  
 by  
 22 h 
 Tillbridge.  
 22 h 
 chosen 
 10D 
 
 Who is told (R-21) 
 
 What  
 happened 
 Told 
 What  
 the  
 message  
 says 
 Sheet 
 
 A  
 bay  
 did  
 not  
 open 
 Page 
 ,  
 at  
 once 
 Order,  
 bay,  
 bag,  
 door  
 state,  
 time 
 7A 
 
 Bag  
 read  
 as  
 still  
 inside  
 after  
 the  
 second  
 opening 
 Page 
 Same,  
 and  
 the  
 sensor  
 reading 
 8A 
 
 Door  
 open  
 for  
 105 s 
 Page 
 Same,  
 and  
 whether  
 it  
 is  
 a  
 cold 
 column 
 8B 
 
 Door  
 forced 
 Page 
 ,  
 at  
 once 
 Bay,  
 bag,  
 time 
 8C 
 
 Bays  
 released  
 and  
 the  
 kiosk  
 silent  
 for  
 15 min 
 Page 
 Bays,  
 bags,  
 last  
 event,  
 time 
 9B 
 
 Power  
 cut  
 left  
 a  
 bag  
 not  
 handed  
 over 
 Page 
 Bays,  
 bags,  
 states  
 found 
 9C 
 
 Card  
 approved  
 but  
 the  
 kiosk  
 is  
 offline 
 Page 
 Order,  
 time  
 of  
 approval 
 9A 
 
 Payment  
 result  
 missing  
 after  
 120 s,  
 or  
 payment  
 cannot 
 be  
 started 
 Page 
 Order,  
 reason 
 6C,  
 6D 
 
 Card  
 declined  
 three  
 times 
 Page 
 Order 
 6A 
 
 Order  
 not  
 available,  
 or  
 lock  
 lost  
 before  
 any  
 release 
 Page 
 Order,  
 reason 
 4B,  
 10B 
 
 Patient  
 left  
 the  
 counselling  
 screen  
 without  
 counselling 
 Page 
 Order,  
 time 
 5B 
 
 Code  
 locked  
 after  
 three  
 tries 
 Morning  
 List 
 Order,  
 time 
 4A 
 
 Bag  
 left  
 behind  
 at  
 the  
 patient's  
 choice,  
 or  
 patient  
 walked 
 off 
 Morning  
 List 
 Bay,  
 bag,  
 time 
 8A 
 
 Late  
 sale,  
 or  
 a  
 sale  
 or  
 charge  
 not  
 accepted 
 Morning  
 List 
 Bays,  
 bags,  
 door  
 events,  
 times, 
 amounts 
 10B,  
 10C 
 
 Bay  
 not  
 confirmed  
 by  
 22 h 
 Morning  
 List 
 Same,  
 and  
 "look  
 in  
 bay" 
 10D 
 
 Any  
 bag  
 held 
 Morning  
 List 
 Bay,  
 bag,  
 reason,  
 amount  
 not 
 charged 
 10A 
 
 Patient  
 cancels  
 on  
 S-07,  
 S-11  
 or  
 S-13,  
 or  
 the  
 session 
 times  
 out  
 before  
 release 
 Nobody 
 Kept  
 in  
 the  
 event  
 history 
 4C,  
 4D, 
 6B 
 
 Retries,  
 late  
 webhooks,  
 short  
 outages,  
 maintenance 
 Nobody 
 Kept  
 in  
 the  
 event  
 history 
 6C,  
 9, 
 10C
```

## NightShelf\_diagram\_source/svg/14\_screens.svg

[Open the file](output/NightShelf_diagram_source/svg/14_screens.svg) · drawing (SVG), 48 KB

```
Sheet 14. Screens to change and to add 

 Screens to change and to add 
 The  
 inventory  
 (TCK-UX-031)  
 was  
 drawn  
 in  
 November  
 and  
 does  
 not  
 match  
 Rev  
 C  
 of  
 the  
 rules.  
 These  
 six  
 screens  
 are  
 used  
 on  
 the  
 sheets  
 and  
 need  
 drawing  
 before  
 the  
 build.  
 English  
 wording  
 is  
 proposed;  
 the  
 Spanish  
 has  
 still  
 to  
 be  
 written. 
 Sheet 14 of 15 
 
 NightShelf after-hours pickup, Tazewell Pike Drug 
 Third Creek Kiosk Company 
 Version 1.0 for review, 24 April 2026. Replaces happy path v0.4. 
 
 S-12* 
    
 Card  
 approved  
 (was  
 Payment  
 complete) 

 NightShelf   Tazewell Pike Drug 
 English | Español 
 Card  
 approved 
 $49.15  
 is  
 on  
 hold.  
 You  
 will  
 be  
 charged  
 only  
 for  
 the  
 bags  
 you  
 take. 
 Change. 
   
 The  
 old  
 words,  
 "$49.15  
 has  
 been  
 charged  
 to  
 your  
 card",  
 are  
 no  
 longer 
 true  
 at  
 this  
 point.  
 Shown  
 for  
 5 s.  
 Not  
 shown  
 when  
 nothing  
 is  
 due. 
 
 S-13* 
    
 Card  
 declined,  
 third  
 time 

 NightShelf   Tazewell Pike Drug 
 English | Español 
 Your  
 card  
 was  
 declined 
 We  
 can't  
 take  
 another  
 card  
 tonight.  
 You  
 have  
 not  
 been  
 charged. 
 
 Cancel 
 Change. 
   
 "Try  
 again"  
 is  
 removed  
 after  
 the  
 third  
 decline  
 (R-11).  
 The  
 first  
 two  
 declines 
 use  
 the  
 screen  
 as  
 drawn.  
 Cancel  
 leads  
 to  
 S-18. 
 
 S-16* 
    
 Bay  
 did  
 not  
 open 

 NightShelf   Tazewell Pike Drug 
 English | Español 
 Bay  
 11  
 did  
 not  
 open 
 You  
 will  
 not  
 be  
 charged  
 for  
 this  
 bag.  
 Pick  
 up 
 the  
 handset  
 to  
 talk  
 with  
 a  
 pharmacist.  
 We 
 will  
 open  
 your  
 next  
 bag  
 in  
 a  
 moment. 

 Change. 
   
 "Finish"  
 is  
 removed,  
 because  
 other  
 bags  
 may  
 follow  
 (R-16).  
 Shown  
 for 
 10 s.  
 The  
 last  
 sentence  
 is  
 left  
 out  
 on  
 the  
 last  
 bay. 
 
 S-22 
    
 Opening  
 bay 

 NightShelf   Tazewell Pike Drug 
 English | Español 
 Opening  
 bay  
 07 
 This  
 can  
 take  
 a  
 few  
 seconds.  
 Please  
 wait  
 by 
 the  
 locker.  
 Bag  
 1  
 of  
 3. 

 New. 
   
 A  
 bay  
 can  
 take  
 up  
 to  
 12 s,  
 and  
 S-14  
 must  
 not  
 say  
 "open"  
 before  
 the  
 door  
 is. 
 Without  
 this  
 screen  
 the  
 patient  
 sees  
 nothing  
 happen. 
 
 S-23 
    
 Bag  
 still  
 inside 

 NightShelf   Tazewell Pike Drug 
 English | Español 
 Your  
 bag  
 is  
 still  
 in  
 bay  
 07 
 Do  
 you  
 want  
 to  
 open  
 it  
 again?  
 If  
 you  
 leave 
 the  
 bag  
 here,  
 you  
 will  
 not  
 be  
 charged  
 for  
 it. 

 Open it again 
 
 Leave it here 
 New. 
   
 R-15  
 asks  
 for  
 it  
 and  
 the  
 inventory  
 has  
 no  
 screen  
 for  
 it.  
 Offered  
 once  
 for  
 each 
 bay.  
 S-19  
 runs  
 here. 
 
 S-24 
    
 Finished,  
 with  
 a  
 bag  
 held 

 NightShelf   Tazewell Pike Drug 
 English | Español 
 You  
 took  
 2  
 of  
 3  
 bags 
 Your  
 card  
 will  
 be  
 charged  
 $45.00.  
 The  
 bag  
 in  
 bay  
 11  
 stays  
 here. 
 You  
 have  
 not  
 been  
 charged  
 for  
 it.  
 Pick  
 up  
 the  
 handset  
 to  
 talk  
 with 
 a  
 pharmacist. 
 
 Finish 
 New. 
   
 S-17  
 says  
 "You  
 have  
 everything",  
 which  
 is  
 wrong  
 when  
 a  
 bag  
 is  
 held.  
 The 
 amount  
 is  
 left  
 out  
 when  
 nothing  
 is  
 due.  
 The  
 handset  
 line  
 is  
 left  
 out  
 when  
 the  
 patient 
 chose  
 to  
 leave  
 the  
 bag.
```

## NightShelf\_diagram\_source/svg/15\_kiosk\_cloud\_messages.svg

[Open the file](output/NightShelf_diagram_source/svg/15_kiosk_cloud_messages.svg) · drawing (SVG), 52 KB

```
Sheet 15. Kiosk and Cloud messages, and the record of every bay 

 Kiosk and Cloud messages, and the record of every bay 
 The  
 suppliers'  
 guides  
 define  
 their  
 own  
 calls.  
 Nothing  
 in  
 the  
 folder  
 defines  
 the  
 messages  
 between  
 the  
 Kiosk  
 App  
 and  
 NightShelf  
 Cloud,  
 so  
 the  
 names  
 and  
 fields  
 below  
 were  
 chosen  
 for  
 these  
 sheets. 
 Sheet 15 of 15 
 
 NightShelf after-hours pickup, Tazewell Pike Drug 
 Third Creek Kiosk Company 
 Version 1.0 for review, 24 April 2026. Replaces happy path v0.4. 
 Messages between the Kiosk App and NightShelf Cloud 
 
 Message 
 From 
 Carries 
 Answer,  
 and  
 what  
 follows 
 Step 
 
 find_order 
 Kiosk 
 code,  
 date  
 of  
 birth 
 order,  
 code_unknown,  
 dob_mismatch, 
 code_locked,  
 not_available,  
 maintenance 
 2.6 
 
 order 
 Cloud 
 session,  
 first  
 name,  
 counselling  
 mark,  
 total,  
 and  
 for 
 each  
 bag  
 its  
 position  
 in  
 opening  
 order  
 and  
 amount 
 Kiosk  
 shows  
 S-07 
 2.9 
 
 counselling_declined 
 Kiosk 
 session 
 go_on,  
 once  
 ScriptLedger  
 has  
 answered  
 201 
 2.14 
 
 counselling_wait 
 Kiosk 
 session 
 counselling_done,  
 when  
 the  
 entry  
 is  
 read 
 5.2 
 
 signature 
 Kiosk 
 session,  
 image 
 card_stage,  
 release  
 (nothing  
 due),  
 order_changed, 
 not_available,  
 maintenance 
 2.20 
 
 card_stage 
 Cloud 
 session,  
 amount 
 Kiosk  
 shows  
 S-11 
 2.27 
 
 card_result 
 Cloud 
 approved,  
 declined  
 with  
 tries  
 left,  
 expired,  
 or  
 not 
 known 
 S-12,  
 S-13,  
 S-19  
 or  
 S-18 
 2.34 
 
 next_payment 
 Kiosk 
 session 
 card_stage 
 6.5 
 
 cancel 
 Kiosk 
 session,  
 screen 
 canceled.  
 please_wait  
 if  
 a  
 card  
 was  
 presented. 
 Refused  
 once  
 bays  
 are  
 released 
 4.72,  
 6.22 
 
 end_idle 
 Kiosk 
 session,  
 screen 
 None  
 needed 
 4.53 
 
 release 
 Cloud 
 session,  
 bay,  
 release  
 number,  
 position 
 release_received.  
 One  
 message  
 for  
 each  
 bay 
 3.1 
 
 event 
 Kiosk 
 session,  
 event  
 number,  
 release  
 number,  
 bay,  
 txid, 
 what  
 happened,  
 door,  
 bay  
 state,  
 kiosk  
 time 
 event_saved  
 with  
 the  
 event  
 number 
 3.9 
 
 reopen 
 Kiosk 
 session,  
 bay 
 release  
 with  
 a  
 new  
 release  
 number,  
 once  
 for  
 each 
 bay 
 8.5 
 
 release_done 
 Kiosk 
 session,  
 result  
 for  
 each  
 bay:  
 taken,  
 not  
 opened,  
 left 
 inside,  
 refused,  
 not  
 attempted,  
 unknown 
 done.  
 Cloud  
 starts  
 settling 
 3.17 
 
 resume 
 Kiosk 
 session  
 or  
 none,  
 its  
 state  
 on  
 the  
 drive,  
 last  
 event 
 number  
 answered 
 session_state,  
 or  
 closed 
 9.2 
 
 ping 
 Kiosk 
 nothing 
 pong 
 9.1 
 
 Rules for the kiosk side 
 
 Rule 
 
 1 
 The  
 kiosk  
 opens  
 one  
 connection  
 out  
 to  
 Cloud  
 and  
 keeps  
 it.  
 Cloud  
 sends  
 down  
 that  
 connection.  
 It 
 cannot  
 dial  
 in  
 through  
 the  
 cellular  
 router. 
 
 2 
 Every  
 kiosk  
 message  
 has  
 a  
 request  
 number.  
 With  
 no  
 answer  
 in  
 5 s  
 it  
 is  
 sent  
 again  
 under  
 the  
 same 
 number.  
 Cloud  
 gives  
 a  
 repeated  
 number  
 the  
 same  
 answer  
 and  
 does  
 nothing  
 twice. 
 
 3 
 A  
 release  
 number  
 is  
 used  
 once.  
 If  
 it  
 arrives  
 twice,  
 the  
 kiosk  
 reports  
 the  
 state  
 it  
 has  
 and  
 opens 
 nothing. 
 
 4 
 A  
 release  
 is  
 acted  
 on  
 only  
 while  
 its  
 session  
 is  
 open  
 on  
 the  
 screen. 
 
 5 
 Write  
 to  
 the  
 drive  
 first,  
 then  
 send  
 OPEN.  
 Write  
 the  
 event  
 first,  
 then  
 send  
 EVT_ACK. 
 
 6 
 txid  
 comes  
 from  
 a  
 counter  
 kept  
 on  
 the  
 drive,  
 so  
 a  
 restart  
 cannot  
 reuse  
 a  
 number  
 within  
 120 s.  
 Same 
 txid  
 only  
 to  
 repeat  
 a  
 frame  
 that  
 got  
 no  
 answer.  
 New  
 txid  
 after  
 a  
 NAK  
 and  
 for  
 a  
 second  
 opening. 
 
 7 
 Controller  
 events  
 are  
 known  
 by  
 seq.  
 Answer  
 a  
 repeat,  
 then  
 ignore  
 it. 
 
 8 
 Cloud  
 works  
 out  
 the  
 charge.  
 The  
 kiosk  
 adds  
 up  
 bag  
 amounts  
 only  
 to  
 show  
 them  
 on  
 S-24. 
 
 9 
 While  
 the  
 kiosk  
 waits  
 for  
 Cloud,  
 the  
 present  
 screen  
 stays  
 up  
 with  
 its  
 buttons  
 off. 
 
 10 
 A  
 session  
 that  
 is  
 open  
 at  
 08:30  
 runs  
 to  
 its  
 end.  
 No  
 new  
 one  
 starts. 
 
 What is kept for each bay (what Christine sees) 
 
 Field 
 Example,  
 from  
 Sheet  
 12 
 
 Session,  
 order 
 ns-sess-4b7e12,  
 NS-20422 
 
 Bay,  
 bag,  
 amount 
 11,  
 NS-20422-3,  
 $4.15 
 
 Release,  
 txid 
 5102,  
 3A02 
 
 Door  
 events 
 OPEN  
 sent  
 19:42:21.  
 LATCH_FAIL  
 19:42:33 
 
 State  
 at  
 the  
 end 
 door  
 CLOSED,  
 bay  
 OCCUPIED,  
 read  
 19:42:33 
 
 Outcome 
 Not  
 opened,  
 held 
 
 Money 
 Approved  
 in  
 $49.15.  
 Not  
 charged  
 $4.15 
 
 Told 
 Page  
 19:42:34.  
 Morning  
 List
```

## NightShelf\_note\_to\_reviewers.docx

[Open the file](output/NightShelf_note_to_reviewers.docx) · Word document, 40 KB

**To:** Raul Reed, Darnell Diaz (ScriptLedger), Fatima Fields (Tillbridge), Christine Campbell (Tazewell Pike Drug)  
**From:** Nadia Cook, Third Creek Kiosk Company  
**Date:** Friday, April 24, 2026, for the meeting on Tuesday, April 28

The attached 15 sheets replace the November diagram (v0.4), which should no longer be used. Sheet 1 gives the order of events on one page. Please bring your answers to the questions on page 2 to the meeting, because building starts from them.

#### What was decided, and why

1\. **The card is approved before any door opens and charged after the last one closes (Sheets 2, 3, 10).** The full amount is held on the card first, so nobody takes medicine unpaid. Only the bags that left are then charged. Charging first would mean a refund for every bay that fails. A refund takes 3 to 5 business days, and the pilot has none at the kiosk.

2\. **The order is locked after counselling and signature, not when it is found (Sheets 2, 5).** ScriptLedger refuses the pharmacist's counselling entry while a lock is on. The lock also lasts only 240 seconds, renewable once. Measured from the order screen, 12 of the 36 March sessions ran longer than 240 seconds. Measured from the card stage, 2 did, and none passed the 450 seconds we get with the renewal. When the pharmacist saves the entry, the screen moves on by itself within about 5 seconds.

3\. **The sale is recorded last (Sheet 3).** ScriptLedger accepts one sale for each order, and it must list every bag as sold or held.

4\. **The kiosk waits for the locker controller's own answer, up to 12 seconds (Sheet 7).** The bench build gave up at 5 seconds. Of its 16 "failures" in 240 openings, 12 bays had in fact opened. The true rate is 4 in 240 (1.7%), and none was a cold bay. Three of the four were bay 11, which failed 3 of its 11 openings. The log does not support stronger latches for the cold column. It does support a look at bay 11.

5\. **All bays are released together once the card is approved (Sheets 3, 9).** The router dropped nine times in two weeks. With the releases already in hand, the kiosk can finish the handover and report afterwards. After a power cut it asks the controller what it finds, and never repeats an opening.

6\. **NightShelf Cloud asks Tillbridge for the result as well as waiting for the webhook (Sheet 6).** One webhook in 100 takes longer than 11 seconds. With no result after 120 seconds the pickup ends, and a late approval is voided.

7\. **Open payments are settled within 22 hours, not left for the morning (Sheet 10).** An approval lapses after 24 hours. From Saturday 13:00 to Monday 08:30 is 43.5 hours.

8\. **The pharmacist is paged only for a patient without medicine or a bag that cannot be accounted for (Sheet 13).** Retries, late receipts and short outages page nobody. Every page or Morning List line about a bay gives the bay, the bag, what the door did and the time.

9\. **Drug names go no further than NightShelf Cloud (Sheets 2, 15).** The November diagram put them in the payment description, which Tillbridge prints on receipts and sends to the bank. We send no description.

10\. **The "more time" screen S-19 does not run during the call, at the reader or at the bays (Sheets 4, 5).** Those waits have their own limits. After a call, the signature screen allows 5 minutes for a first touch, so nobody still on the phone is timed out. This is an exception to rule R-05.

11\. **Three screens change and three are new (Sheet 14).** For example, S-12 says the card "has been charged", which is no longer true at that point, and no screen covers a bag left inside (R-15).

Where the documents set no limit, we chose one. Sheet 13 marks each of these "Chosen". The worked example (Sheets 11 and 12) approves \$49.15 and charges \$45.00. The \$4.15 bag in bay 11 is held.

#### Please confirm or change

| **Who**                | **Question**                                                                                                                                                                                      | **As drawn**                         | **Sheet** |
|------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------|-----------|
| **Christine Campbell** | Is "approved before any door opens, charged after the last" acceptable in place of your "charged before any door opens"? The pilot needs your approval of this order of events.                   | Approved first, charged last         | 1 to 3    |
|                        | Does the list of what pages the pharmacist and what waits for the Morning List suit you? Two to look at: a third declined card, and a patient who leaves the counselling screen without the call. | Both page                            | 13        |
|                        | If a bag is still unaccounted for 22 hours after approval, and nobody has settled it in the console, may we record it as held and not charge for it?                                              | Held, not charged, Morning List      | 10D       |
|                        | Tillbridge takes nothing under 50 cents. What should happen to an order with 1 to 49 cents due? Andre may wish to decide.                                                                         | Not available, page                  | 4B        |
|                        | Are the words on the six screens right for your patients?                                                                                                                                         | As sketched                          | 14        |
| **Darnell Diaz**       | If a lock has been renewed and has run out, may we lock the same order again at once?                                                                                                             | Yes                                  | 10B       |
|                        | Will a sale be accepted with every bag held, amount 0 and no payment_id?                                                                                                                          | Yes                                  | 10A       |
|                        | After a part sale, how do we learn the new order number of the held bag, and will the patient's pickup code find it?                                                                              | Not relied on                        | 10A       |
|                        | If a lock runs out and the 01:30 job returns the order to stock during a handover, is the late sale still accepted?                                                                               | If refused, Morning List             | 10B, 10C  |
|                        | Does GET /orders show "completed" as soon as the pharmacist saves it on the phone? We read every 5 seconds.                                                                                       | Yes                                  | 5A        |
| **Fatima Fields**      | Does the 50-cent minimum also apply to a capture, when the approval was larger?                                                                                                                   | No                                   | 10A       |
|                        | May we read a payment's status every 5 seconds while it is open?                                                                                                                                  | Yes                                  | 6C        |
|                        | Does the T3 print or send its own receipt on approval? It would show the full amount, and ours may show less.                                                                                     | No receipt from the T3               | 3B        |

… (the rest is in the original file)

## NightShelf\_sequence\_diagrams.pdf

[Open the file](output/NightShelf_sequence_diagrams.pdf) · PDF, 234 KB

```
--- page 1 of 15 ---
The pickup in order, on one page
Read this first. It shows the order of events in plain words and says which sheet has the detail. Nothing here is left out of the later sheets.
Sheet 1 of 15
NightShelf after-hours pickup, Tazewell Pike Drug
Third Creek Kiosk Company
Version 1.0 for review, 24 April 2026. Replaces happy path v0.4.
The order of events
Patient
Kiosk App
LBC-24
locker bank
NightShelf Cloud
ScriptLedger
Tillbridge
and card reader
Find the order. Sheet 2, steps 2.1 to 2.10
1.1 Enters pickup code and
date of birth
1.2 Asks for the order
1.3 Looks it up
1.4 Bags, amounts,
counselling mark
Counselling, then signature. Sheet 2, and Sheet 5 for the call
1.5 Says no to the offer, or
talks with the
pharmacist by handset
Nothing is locked yet, so the pharmacist's entry by
phone is accepted.
1.6 Signs
1.7 Locks the order
LOCK on. 240 s, renewed once, then taken again
if needed
Card. Sheet 2. Skipped when there is nothing to pay
1.8 Asks for approval of the full amount
1.9 Presents a card at the reader
1.10 Approved
MONEY approved and held in full. Not yet taken. No door has opened.
Bags, one bay at a time, cold bag last. Sheet 3
1.11 Releases each bay
1.12 Opens the bay
1.13 Takes the bag, closes the door
1.14 Door closed, bay
empty
1.15 Bag taken. Goes on to the next bay
Charge, record, receipt. Sheet 3
1.16 Takes the amount for the bags that left
MONEY taken, once. The rest of the approval is let go
1.17 Records the sale, each
bag sold or held
LOCK off
1.18 Text message receipt with the amount taken
Five rules that hold on every sheet
Rule
1
No bay opens until counselling is recorded or declined, the patient has signed, and the card is approved for
the full amount (or nothing is due).
2
The card is charged once, after the last door has closed, and only for bags that left their bays.
3
Once a bay is released, no lost connection, expired lock or late answer stops the patient. The records catch
up afterwards.
4
An unknown bay is never assumed taken. The controller is asked. If it cannot say, the patient is not charged
for that bag.
5
Drug names and prescription numbers stop at NightShelf Cloud. The kiosk, Tillbridge and the text messages
never receive them.
Where to look when a pickup goes differently
What happens
Sheet
Code or date of birth wrong, order not available, patient stops or cancels
4
Pharmacist call, and no answer to it
5
Card declined, no card, cancel at the reader, payment result late or missing
6
Bay slow to open, does not open, or controller refuses
7
Bag left inside, door left open, door forced
8
Connection lost, power cut
9
Part charge, lock run out, ScriptLedger closed, bay still unknown
10
Order C with bay 11 not opening, with amounts and clock times
11, 12
All waits, and who is told
13
Screens to change or add
14
Kiosk and Cloud messages, and the record kept
15
Key
A call, or something a person does
The answer to a call
A message that does not arrive
S-07
A screen in the inventory, as drawn
S-16*
A screen in the inventory whose wording or buttons must change (Sheet 14)
S-22
A screen that is not in the inventory yet (Sheet 14)
max 12 s
A wait, and its limit
A text message to the on-call pharmacist
MORNING
An entry on the Morning List; nobody is paged
MONEY
Where the money stands
LOCK
Where the ScriptLedger lock stands
alt
One of these happens
ref
Drawn on another sheet

--- page 2 of 15 ---
Normal pickup, part 1: from the code to an approved card
Every order takes this route. An order with nothing to pay leaves it after step 2.24 and goes straight to Sheet 3. Order data reaches the kiosk only through NightShelf Cloud.
Sheet 2 of 15
NightShelf after-hours pickup, Tazewell Pike Drug
Third Creek Kiosk Company
Version 1.0 for review, 24 April 2026. Replaces happy path v0.4.
2A
Find the order, counselling, signature
Patient
Kiosk App
NightShelf Cloud
ScriptLedger
2.1 Touches Start on S-01
2.2 S-02 Pickup code
2.3 Six digits, Next
2.4 S-04 Date of birth
2.5 Date of birth, Next
2.6 find_order (code, date of birth)
2.7 GET /pickups?code=&dob=
2.8 200 Order: bags, amounts,
storage, counselling mark
Cloud adds the bay of each bag from the loading record
and sets the opening order: room bags first, cold bag last
(R-14).
2.9 order (session, first name,
amount of each bag, total,
counselling). No drug names
2.10 S-07 Your order
2.11 Continue
alt
counselling mark is "none", or is already "declined" or "completed"
Goes straight to S-10 .
"offer", and the patient says no
2.12 S-08 Counselling offer
2.13 No, thank you
2.14 counselling_declined (session)
2.15 POST /orders/{id}/counselling
result=declined
2.16 201 Recorded
2.17 go_on
"required", or "offer" and the patient says yes
ref
Sheet 5. The pharmacist call. Returns here when the pharmacist's entry is read. No limit on the call.
2.18 S-10 Signature
2.19 Signs, Done
2B
Lock the order, approve the card
Patient
Kiosk App
NightShelf Cloud
ScriptLedger
Tillbridge
gateway
T3 card
reader
2.20 signature
(image)
2.21 POST .../checkout-lock
2.22 201 lock_token,
expires_at
LOCK on for 240 s . Cloud renews it once at 210 s
(PUT), which makes 450 s in all. Running out: Sheet
10B.
2.23 GET /orders/{id}
2.24 200 Unchanged since
S-07
alt
amount due is $0.00
No card stage. S-11 and S-12 are not shown. Go to Sheet 3.
amount due is $0.50 or more
2.25 POST /v2/terminal-payments: reader,
amount in cents, capture=manual,
reference={session}-1, Idempotency-Key.
No description
2.26 202 id, waiting_for_card
2.27 card_stage
(amount)
2.28 S-11 Card
payment
2.29 Wakes the
reader
2.30 Presents a card max 90 s
2.31 Card read
max 20 s
Cloud also asks GET /v2/terminal-payments/{id} every 5 s . First
answer wins. Sheet 6C. The issuer usually takes 2 to 5 s.
2.32 Webhook payment.authorized
2.33 200 within 10 s
MONEY approved and held in full. Not yet taken. Cloud notes
approved_at. The approval lasts 24 h
2.34 card_result
(approved)
2.35 S-12* Card
approved 5 s

--- page 3 of 15 ---
Normal pickup, part 2: from the first bay to the receipt
The kiosk opens one bay at a time and moves on when that door is closed and that bay is read as empty. The card is charged after the last door, then the sale is recorded, then the receipt goes out.
Sheet 3 of 15
NightShelf after-hours pickup, Tazewell Pike Drug
Third Creek Kiosk Company
Version 1.0 for review, 24 April 2026. Replaces happy path v0.4.
3A
Hand over the bags
Patient
Kiosk App
LBC-24
locker bank
NightShelf Cloud
3.1 release (session, bay, release number). One for each bay, all sent together, in
opening order
3.2 release_received. Cloud waits max 60 s , then Sheet 9A
loop
for each bay, in opening order
3.3 Writes "about to open" to the encrypted
drive: release number, bay, txid, time
3.4 S-22 Opening bay 07
3.5 OPEN bay, txid
3.6 ACK max 250 ms
ACK means queued. It does not mean open.
3.7 DOOR_OPEN max 12 s
3.8 S-14 Bay 07 is open. Bag 1
of 3
3.9 event: door open (bay, time)
3.10 Takes the bag and closes the door
S-15 if still open at 45 s . Sheet 8B.
3.11 DOOR_CLOSED
3.12 BAY_CLEAR max 2 s
Not heard in 4 s : kiosk sends STATUS?
3.13 Writes "taken" to the drive
3.14 event: bag taken (bay, time)
Every controller event is answered EVT_ACK with its seq. A
repeat of the same seq is answered again and otherwise
ignored.
3.15 STATUS? bay=0
3.16 All doors CLOSED. Opened
bays CLEAR
3.17 release_done (result for each bay)
3.18 S-17 All done. Finish, or
back to S-01 after 45 s
3B
Charge, record, receipt
Patient
NightShelf Cloud
ScriptLedger
Tillbridge
gateway
The patient does not wait for any of this. S-17 is already up. It runs the same way if the patient has left.
alt
an amount is due for the bags taken
3.30 POST /v2/terminal-payments/{id}/capture amount = sum of the
bags taken, Idempotency-Key {session}-cap
3.31 200 captured
MONEY taken. Done in seconds as a rule, and always before 22 h from approval. Sheet
10D.
$0.00 is due
No call to Tillbridge.
3.32 POST /orders/{id}/sale
client_ref = session. A repeat does not post twice
lock_token, while the lock is in force

… (the rest is in the original file)
```
