# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SEQ-02-to-04-trade-portal.pdf

[Open the file](output/SEQ-02-to-04-trade-portal.pdf) · PDF, 83 KB

```
--- page 1 of 8 ---
SEQ-02  Upload and quote, sheet 1 of 2
Customer picks a file and it goes up to S3. BenchTrack plays no part in SEQ-02.
Browser
Portal API
Postgres
Queue
S3
1  POST /api/files  { name, bytes, alloy, qty }
2  422, shown next to the form
3  save file record
4  ok
5  201  { fileId, uploadUrl }, link good for 15 min
6  PUT the file, straight to S3
7  error
8  show "upload failed". "Try again" starts over at step 1
9  200
10  POST /api/files/:id/complete
11  find this customer's file
12  file. If nothing, the browser gets 404
13  is the file there?
14  not found
15  409 not_uploaded
16  yes
17  create quote, status checking
18  ok
19  check-file  { quoteId }
20  202  { quoteId }
21  GET /api/quotes/:id
22  status from Postgres, with price once ready
The API signs the upload link itself. S3 isn't contacted until step 6.
"Get a new price" on an expired quote
joins here (SEQ-03 step 7).
After 2 min it stops asking and shows "we will email you".
The check carries on without the browser.
break
[wrong file type, over 80 MB, or bad alloy or quantity]
break
[S3 turns the upload down]
break
[file never arrived]
loop
[show "checking" and ask every 3 s, until ready or needs_review (sheet 2)]
call, waits for answer
hand-off, does not wait
answer
ours
outside or separate system
break
stops here
Claverick Casting Co.
Trade Portal
Upload and quote
SEQ-02, sheet 1 of 2
Version
1.0
2026-12-11

--- page 2 of 8 ---
SEQ-02  Upload and quote, sheet 2 of 2
The worker checks the mesh and prices it, or passes it to the desk. Runs while the browser keeps asking (steps 21 and 22). A failed email is logged, not resent.
Browser
Postgres
Queue
Worker
S3
Spot feed
Email
23  check-file
24  read quote, file and customer
25  details
26  get the file
27  file
28  measure it. Look for holes, thin walls, too big for a flask
29  needs_review, with the problems
30  ok
31  "quote needs review" to the desk, with the problems
32  accepted
33  next answer is needs_review: show "desk will call"
34  GET gold and silver price, 4 s limit
35  price
36  store it
37  ok
38  get the last price we stored
39  last price
40  ready, with the price, held for 4 hours
41  ok
42  "quote ready" to the customer, with the total
43  accepted
44  next answer is ready: show the price
If the check itself crashes (S3 out of reach, say) it gets 3 tries, 10 s apart, and status stays checking.
After the third it goes to the desk as in steps 29 to 33, with "check crashed" as the problem.
The desk prices it by hand in the admin screens.
alt
[price comes back]
[spot feed down, slow or no price]
alt
[mesh has a problem: the desk has to look]
[mesh is fine: price it]
call, waits for answer
hand-off, does not wait
answer
ours
outside or separate system
Claverick Casting Co.
Trade Portal
Upload and quote
SEQ-02, sheet 2 of 2
Version
1.0
2026-12-11

--- page 3 of 8 ---
SEQ-03  Approve and deposit, sheet 1 of 3
Customer hits Approve and gets a card form. BenchTrack comes in on sheet 3.
Browser
Portal API
Postgres
Stripe
1  POST /api/quotes/:id/approve
2  find this customer's quote
3  quote or nothing
4  404, or 409 not_ready
5  410 quote_expired
6  show "quote expired"
7  "Get a new price": POST /api/quotes/:id/reprice
8  202  { quoteId }
9  create order, awaiting_deposit. Mark quote approved
10  order, with its number CC-nnnnn
11  409 already_paid
12  create customer
13  Stripe customer id
14  save Stripe customer id
15  ok
16  start the deposit payment: half the total, keep the card for the balance
17  client secret
18  201  { orderId, depositCents, clientSecret }
19  show card form
New quote for the same file at the current metal price.
Carries on as SEQ-02 from step 17.
Double-click or back button: the same order
comes back, not a second one.
break
[no such quote, or not priced yet]
break
[priced more than 4 hours ago]
break
[deposit already paid on this order]
opt
[customer has no Stripe record yet]
call, waits for answer
hand-off, does not wait
answer
ours
outside or separate system
break
stops here
Claverick Casting Co.
Trade Portal
Approve and deposit
SEQ-03, sheet 1 of 3
Version
1.0
2026-12-11

--- page 4 of 8 ---
SEQ-03  Approve and deposit, sheet 2 of 3
Customer pays. Only Stripe's own message marks the order paid, not the browser saying it worked.
Browser
Portal API
Postgres
Queue
Stripe
20  Pay button: card details straight to Stripe, with the bank's 3-D Secure window if it wants one
21  error
22  show the error. Form stays up for another card
23  ok
24  show "confirming"
25  POST /api/webhooks/stripe  payment_intent.succeeded, kind deposit
26  400
27  deposit_paid, save the card for the balance
28  ok
29  push-job  { orderId }, goes on at sheet 3
30  200
31  GET /api/orders/:id
32  order status, from Postgres
33  show the order. The BenchTrack job number may not be on it yet, it comes by email (step 46)
34  show "order pending". Payment went through, and the order catches up when step 25 arrives
Stripe can send this twice. The repeat
changes nothing and queues nothing.
Starts right after step 24 and waits for step 27 to land.
break
[card refused]
break
[bad signature]
loop
[every 2 s for up to 1 min, until no longer awaiting_deposit]
alt
[status changed]
[1 min up, no word from Stripe yet]
call, waits for answer
hand-off, does not wait
answer
ours
outside or separate system
break
stops here
Claverick Casting Co.
Trade Portal
Approve and deposit
SEQ-03, sheet 2 of 3
Version
1.0
2026-12-11

--- page 5 of 8 ---
SEQ-03  Approve and deposit, sheet 3 of 3
The job goes into BenchTrack. BenchTrack calls in bold: JSON over the site VPN, API key in X-Api-Key, 10 s limit on each. A failed email is logged, not resent.
Postgres
Queue
Worker
BenchTrack
S3
Email
35  push-job
36  read order, quote, file, customer
37  details. Already has a job number: stop
38  GET /v7/jobs?ext_ref=CC-nnnnn
39  200  { jobs: [{ job_no, stage }] }  empty list if none
40  POST /v7/jobs
{ ext_ref, cust_code, alloy, qty,
est_weight_g, due_date, model_url }
41  GET model_url
42  model file
43  201  { job_no }  only once it has its own copy of the model
44  in_production, save job number
45  ok
46  "order confirmed" to the customer, with the BenchTrack job number
47  accepted
48  try failed
49  push-job again, after a wait
50  needs_attention
51  ok
52  "BenchTrack call failed" to the desk  { orderId, step, error }
53  accepted
Is the job there already? A POST can time out
on our side and still have gone through on theirs.
ext_ref: our order number, CC-nnnnn
cust_code: WEB00 until the desk gives them a code
due_date: YYYY-MM-DD, quote's lead time in working days
model_url: signed S3 link, good for 24 h
6 tries in all. Waits 30 s, 1, 2, 4, then 8 min, so about 16 min before it gives up. Order stays deposit_paid.
Each try starts over at step 36, so a job that did get made is found, not made twice.
The desk finishes it by hand. Nothing tries again and no email goes to the customer.
opt
[no job there with our order number]
alt
[BenchTrack answers]
[BenchTrack down at step 38 or 40: no answer in 10 s, connection refused, or 5xx]
[BenchTrack says 4xx (our data is wrong, no more tries), or the 6th try failed]
call, waits for answer
hand-off, does not wait
answer
ours
outside or separate system
Claverick Casting Co.
Trade Portal
Approve and deposit
SEQ-03, sheet 3 of 3
Version
1.0
2026-12-11

--- page 6 of 8 ---
SEQ-04  Weigh-up, balance and ship, sheet 1 of 3
The portal finds the weigh-up and charges the balance. BenchTrack calls in bold: JSON over the site VPN, API key in X-Api-Key, 10 s limit on each. A failed email is logged, not resent.
Postgres
Queue
Worker
BenchTrack
Stripe
Email
1  sync-jobs, every 10 min
2  where did we get to?
3  cursor
4  GET /v7/jobs/changes?cursor=…
5  run failed, 1 try only
6  200  { changes: [{ job_no, stage, cast_weight_g,
tracking_no, changed_at }], next_cursor }
7  find order by job_no, then save its stage
8  order or nothing
9  charging_balance, weight, total, balance
10  ok
11  charge the balance to the saved card
12  ok
13  card error
14  balance_due, save payment id
15  ok
16  "card declined" to the customer, with the pay link (sheet 2)
17  accepted
18  error
19  save next_cursor, once every change went through
20  ok
BenchTrack can't call the portal, so the portal asks what changed.
stage: WAX, INVEST, CAST, WEIGHED, FINISH, SHIPPED
cast_weight_g: there from WEIGHED on
tracking_no: there on SHIPPED
Cursor hasn't moved, so the next run in 10 min asks
for the same changes. Late, not lost. Nobody is told.
Not a portal order (walk-in or phone, about two thirds): skip it. SHIPPED is on sheet 3. Other stages: just saved.
Total is the cast weight at the quote's metal price, plus labor. Balance is that less the deposit.
Not paid until step 36 arrives.
Run stops, changes further down wait.
Next run gets the same list again.
break
[BenchTrack down (no answer in 10 s, refused, 5xx), or 4xx]
alt
[card goes through]
[card declined, expired, or the bank wants the customer there]
[any other Stripe error]
opt
[stage is WEIGHED, and order is in_production or charging_balance]
loop
[each change]
call, waits for answer
hand-off, does not wait
answer
ours
outside or separate system
break
stops here
Claverick Casting Co.
Trade Portal
Weigh-up, balance and ship
SEQ-04, sheet 1 of 3
Version
1.0
2026-12-11

--- page 7 of 8 ---
SEQ-04  Weigh-up, balance and ship, sheet 2 of 3
A customer whose card was declined pays from the link. Then, however it was paid, Stripe confirms the balance.
Browser
Portal API
Postgres
Queue
Stripe
21  GET /api/orders/:id/balance
22  find this customer's order
23  order or nothing
24  404, or 409 nothing_due
25  get the declined payment
26  client secret
27  200  { balanceCents, clientSecret }
28  show card form, then Pay: card details straight to Stripe, with the bank's 3-D Secure window if it wants one
29  error
30  show the error. Form stays up for another card
31  ok
32  show "confirming"
33  GET /api/orders/:id
34  order status, from Postgres
35  show the order. After 1 min with no change, show "order pending" instead
36  POST /api/webhooks/stripe  payment_intent.succeeded, kind balance
37  balance_paid, save payment id
38  ok
39  release-job  { orderId }, goes on at sheet 3
40  200. A bad signature gets 400 and nothing happens
Stripe can send this twice. The repeat
changes nothing and queues nothing.
break
[no such order, or not balance_due (already paid, say)]
loop
[every 2 s for up to 1 min, until no longer balance_due (step 37)]
alt
[card refused]
[card goes through]
opt
[card was declined: customer opens the pay link in the email, signed in (SEQ-01)]
call, waits for answer
hand-off, does not wait
answer
ours
outside or separate system
break
stops here
Claverick Casting Co.
Trade Portal
Weigh-up, balance and ship
SEQ-04, sheet 2 of 3
Version
1.0
2026-12-11

--- page 8 of 8 ---
SEQ-04  Weigh-up, balance and ship, sheet 3 of 3
Balance is paid, so the hold comes off in BenchTrack. Then it ships and the customer gets the tracking number. BenchTrack calls in bold, 10 s limit on each. A failed email is logged, not resent.
Postgres
Queue
Worker
BenchTrack
Email
41  release-job
42  read order and customer
43  details
44  POST /v7/jobs/{job_no}/release  { paid_ref }
45  204  no body
46  released
47  ok
48  "receipt" to the customer, with the final total
49  accepted
50  try failed
51  release-job again, after a wait
52  needs_attention
53  ok
54  "BenchTrack call failed" to the desk  { orderId, step, error }
55  accepted
56  sync-jobs, every 10 min
57  GET /v7/jobs/changes?cursor=…
58  200  { changes: [{ job_no, stage, cast_weight_g,
tracking_no, changed_at }], next_cursor }
59  shipped, save tracking number
60  ok
61  "shipped" to the customer, with the tracking number
62  accepted
Takes the payment hold off, so shipping can print a label.
paid_ref is the Stripe payment id. Releasing twice is fine.
6 tries in all. Waits 30 s, 1, 2, 4, then 8 min, so about 16 min before it gives up.
Order stays balance_paid, and the job stays on hold in BenchTrack.
The desk finishes it by hand. Nothing tries again, no receipt goes out.
Same run as sheet 1: cursor read first, saved last. BenchTrack down: waits for the next run.
alt
[BenchTrack answers]
[BenchTrack down: no answer in 10 s, connection refused, or 5xx]
[BenchTrack says 4xx (no more tries), or the 6th try failed]
opt
[stage is SHIPPED, and order isn't shipped yet]
call, waits for answer
hand-off, does not wait
answer
ours
outside or separate system
Claverick Casting Co.
Trade Portal
Weigh-up, balance and ship
SEQ-04, sheet 3 of 3
Version
1.0
2026-12-11
```

## source/build.py

[Open the file](output/source/build.py) · Python code, 15 KB

```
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
```

## source/fonts/DejaVuSansCondensed-Bold.ttf

[Open the file](output/source/fonts/DejaVuSansCondensed-Bold.ttf) · TTF file, 652 KB

TTF file (652 KB).

## source/fonts/DejaVuSansCondensed-Oblique.ttf

[Open the file](output/source/fonts/DejaVuSansCondensed-Oblique.ttf) · TTF file, 587 KB

TTF file (587 KB).

## source/fonts/DejaVuSansCondensed.ttf

[Open the file](output/source/fonts/DejaVuSansCondensed.ttf) · TTF file, 667 KB

TTF file (667 KB).

## source/fonts/LICENSE.txt

[Open the file](output/source/fonts/LICENSE.txt) · text, 4 KB

```
Format: https://www.debian.org/doc/packaging-manuals/copyright-format/1.0/
Upstream-Name: DejaVu fonts
Upstream-Author: Stepan Roh <src@users.sourceforge.net> (original author),
                  see /usr/share/doc/fonts-dejavu-core/AUTHORS for full list
Source: https://dejavu-fonts.github.io/

Files: *
Copyright: Copyright (c) 2003 by Bitstream, Inc. All Rights Reserved. 
 Bitstream Vera is a trademark of Bitstream, Inc.
 DejaVu changes are in public domain.
License: bitstream-vera
 Permission is hereby granted, free of charge, to any person obtaining a copy
 of the fonts accompanying this license ("Fonts") and associated
 documentation files (the "Font Software"), to reproduce and distribute the
 Font Software, including without limitation the rights to use, copy, merge,
 publish, distribute, and/or sell copies of the Font Software, and to permit
 persons to whom the Font Software is furnished to do so, subject to the
 following conditions:
 .
 The above copyright and trademark notices and this permission notice shall
 be included in all copies of one or more of the Font Software typefaces.
 .
 The Font Software may be modified, altered, or added to, and in particular
 the designs of glyphs or characters in the Fonts may be modified and
 additional glyphs or characters may be added to the Fonts, only if the fonts
 are renamed to names not containing either the words "Bitstream" or the word
 "Vera".
 .
 This License becomes null and void to the extent applicable to Fonts or Font
 Software that has been modified and is distributed under the "Bitstream
 Vera" names.
 .
 The Font Software may be sold as part of a larger software package but no
 copy of one or more of the Font Software typefaces may be sold by itself.
 .
 THE FONT SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS
 OR IMPLIED, INCLUDING BUT NOT LIMITED TO ANY WARRANTIES OF MERCHANTABILITY,
 FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT OF COPYRIGHT, PATENT,
 TRADEMARK, OR OTHER RIGHT. IN NO EVENT SHALL BITSTREAM OR THE GNOME
 FOUNDATION BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, INCLUDING
 ANY GENERAL, SPECIAL, INDIRECT, INCIDENTAL, OR CONSEQUENTIAL DAMAGES,
 WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF
 THE USE OR INABILITY TO USE THE FONT SOFTWARE OR FROM OTHER DEALINGS IN THE
 FONT SOFTWARE.
 .
 Except as contained in this notice, the names of Gnome, the Gnome
 Foundation, and Bitstream Inc., shall not be used in advertising or
 otherwise to promote the sale, use or other dealings in this Font Software
 without prior written authorization from the Gnome Foundation or Bitstream
 Inc., respectively. For further information, contact: fonts at gnome dot
 org.

Files: debian/*
Copyright: (C) 2005-2006 Peter Cernak <pce@users.sourceforge.net> 
           (C) 2006-2011 Davide Viti <zinosat@tiscali.it>
           (C) 2011-2013 Christian Perrier <bubulle@debian.org>
           (C) 2013 Fabian Greffrath <fabian+debian@greffrath.com>
License: GPL-2+
 This program is free software; you can redistribute it
 and/or modify it under the terms of the GNU General Public
 License as published by the Free Software Foundation; either
 version 2 of the License, or (at your option) any later
 version.
 .
 This program is distributed in the hope that it will be
 useful, but WITHOUT ANY WARRANTY; without even the implied
 warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR
 PURPOSE.  See the GNU General Public License for more
 details.
 .
 You should have received a copy of the GNU General Public
 License along with this package; if not, write to the Free
 Software Foundation, Inc., 51 Franklin St, Fifth Floor,
 Boston, MA  02110-1301 USA
 .
 On Debian systems, the full text of the GNU General Public
 License version 2 can be found in the file
 /usr/share/common-licenses/GPL-2'.
```

## source/SEQ-02-1.puml

[Open the file](output/source/SEQ-02-1.puml) · PUML file, 2 KB

```
@startuml
!include style.iuml
title SEQ-02 Upload and quote
'@ subtitle: Customer picks a file and it goes up to S3. BenchTrack plays no part in SEQ-02.
autonumber 1
participant "Browser" as Browser
participant "Portal API" as API
participant "Postgres" as DB
participant "Queue" as Queue
participant "S3" as S3 <<outside>>

activate Browser
Browser -> API : POST /api/files  { name, bytes, alloy, qty }
activate API
break wrong file type, over 80 MB, or bad alloy or quantity
  API -->> Browser : 422, shown next to the form
end
API -> DB : save file record
note right : The API signs the upload link itself. S3 isn't contacted until step 6.
DB -->> API : ok
API -->> Browser : 201  { fileId, uploadUrl }, link good for 15 min
deactivate API
Browser -> S3 : PUT the file, straight to S3
break S3 turns the upload down
  S3 -->> Browser : error
  Browser -> Browser : show "upload failed". "Try again" starts over at step 1
end
S3 -->> Browser : 200
Browser -> API : POST /api/files/:id/complete
activate API
API -> DB : find this customer's file
DB -->> API : file. If nothing, the browser gets 404
API -> S3 : is the file there?
break file never arrived
  S3 -->> API : not found
  API -->> Browser : 409 not_uploaded
end
S3 -->> API : yes
API -> DB : create quote, status checking
note right : "Get a new price" on an expired quote\njoins here (SEQ-03 step 7).
DB -->> API : ok
API ->> Queue : check-file  { quoteId }
API -->> Browser : 202  { quoteId }
loop show "checking" and ask every 3 s, until ready or needs_review (sheet 2)
  Browser -> API : GET /api/quotes/:id
  note right : After 2 min it stops asking and shows "we will email you".\nThe check carries on without the browser.
  API -->> Browser : status from Postgres, with price once ready
end
deactivate API
deactivate Browser
@enduml
```

## source/SEQ-02-2.puml

[Open the file](output/source/SEQ-02-2.puml) · PUML file, 2 KB

```
@startuml
!include style.iuml
title SEQ-02 Upload and quote
'@ subtitle: The worker checks the mesh and prices it, or passes it to the desk. Runs while the browser keeps asking (steps 21 and 22). A failed email is logged, not resent.
'@ gap: Browser 1.4
'@ gap: DB 0.9
autonumber 23
participant "Browser" as Browser
participant "Postgres" as DB
participant "Queue" as Queue
participant "Worker" as Worker
participant "S3" as S3 <<outside>>
participant "Spot feed" as Spot <<outside>>
participant "Email" as Email <<outside>>

activate Browser
Queue ->> Worker : check-file
activate Worker
note right : If the check itself crashes (S3 out of reach, say) it gets 3 tries, 10 s apart, and status stays checking.\nAfter the third it goes to the desk as in steps 29 to 33, with "check crashed" as the problem.
Worker -> DB : read quote, file and customer
DB -->> Worker : details
Worker -> S3 : get the file
S3 -->> Worker : file
Worker -> Worker : measure it. Look for holes, thin walls, too big for a flask
alt mesh has a problem: the desk has to look
  Worker -> DB : needs_review, with the problems
  DB -->> Worker : ok
  Worker -> Email : "quote needs review" to the desk, with the problems
  Email -->> Worker : accepted
  Browser -> Browser : next answer is needs_review: show "desk will call"
  note right : The desk prices it by hand in the admin screens.
else mesh is fine: price it
  Worker -> Spot : GET gold and silver price, 4 s limit
  alt price comes back
    Spot -->> Worker : price
    Worker -> DB : store it
    DB -->> Worker : ok
  else spot feed down, slow or no price
    Worker -> DB : get the last price we stored
    DB -->> Worker : last price
  end
  Worker -> DB : ready, with the price, held for 4 hours
  DB -->> Worker : ok
  Worker -> Email : "quote ready" to the customer, with the total
  Email -->> Worker : accepted
  Browser -> Browser : next answer is ready: show the price
end
deactivate Worker
deactivate Browser
@enduml
```

## source/SEQ-03-1.puml

[Open the file](output/source/SEQ-03-1.puml) · PUML file, 2 KB

```
@startuml
!include style.iuml
title SEQ-03 Approve and deposit
'@ subtitle: Customer hits Approve and gets a card form. BenchTrack comes in on sheet 3.
autonumber 1
participant "Browser" as Browser
participant "Portal API" as API
participant "Postgres" as DB
participant "Stripe" as Stripe <<outside>>

activate Browser
Browser -> API : POST /api/quotes/:id/approve
activate API
API -> DB : find this customer's quote
DB -->> API : quote or nothing
break no such quote, or not priced yet
  API -->> Browser : 404, or 409 not_ready
end
break priced more than 4 hours ago
  API -->> Browser : 410 quote_expired
  Browser -> Browser : show "quote expired"
  Browser -> API : "Get a new price": POST /api/quotes/:id/reprice
  note right : New quote for the same file at the current metal price.\nCarries on as SEQ-02 from step 17.
  API -->> Browser : 202  { quoteId }
end
API -> DB : create order, awaiting_deposit. Mark quote approved
DB -->> API : order, with its number CC-nnnnn
note right : Double-click or back button: the same order\ncomes back, not a second one.
break deposit already paid on this order
  API -->> Browser : 409 already_paid
end
opt customer has no Stripe record yet
  API -> Stripe : create customer
  Stripe -->> API : Stripe customer id
  API -> DB : save Stripe customer id
  DB -->> API : ok
end
API -> Stripe : start the deposit payment: half the total, keep the card for the balance
Stripe -->> API : client secret
API -->> Browser : 201  { orderId, depositCents, clientSecret }
deactivate API
Browser -> Browser : show card form
deactivate Browser
@enduml
```

## source/SEQ-03-2.puml

[Open the file](output/source/SEQ-03-2.puml) · PUML file, 2 KB

```
@startuml
!include style.iuml
title SEQ-03 Approve and deposit
'@ subtitle: Customer pays. Only Stripe's own message marks the order paid, not the browser saying it worked.
autonumber 20
participant "Browser" as Browser
participant "Portal API" as API
participant "Postgres" as DB
participant "Queue" as Queue
participant "Stripe" as Stripe <<outside>>

activate Browser
Browser -> Stripe : Pay button: card details straight to Stripe, with the bank's 3-D Secure window if it wants one
break card refused
  Stripe -->> Browser : error
  Browser -> Browser : show the error. Form stays up for another card
end
Stripe -->> Browser : ok
Browser -> Browser : show "confirming"
||8||
Stripe -> API : POST /api/webhooks/stripe  payment_intent.succeeded, kind deposit
activate API
break bad signature
  API -->> Stripe : 400
end
API -> DB : deposit_paid, save the card for the balance
DB -->> API : ok
API ->> Queue : push-job  { orderId }, goes on at sheet 3
note right : Stripe can send this twice. The repeat\nchanges nothing and queues nothing.
API -->> Stripe : 200
deactivate API
||8||
loop every 2 s for up to 1 min, until no longer awaiting_deposit
  Browser -> API : GET /api/orders/:id
  activate API
  note right : Starts right after step 24 and waits for step 27 to land.
  API -->> Browser : order status, from Postgres
  deactivate API
end
alt status changed
  Browser -> Browser : show the order. The BenchTrack job number may not be on it yet, it comes by email (step 46)
else 1 min up, no word from Stripe yet
  Browser -> Browser : show "order pending". Payment went through, and the order catches up when step 25 arrives
end
deactivate Browser
@enduml
```

## source/SEQ-03-3.puml

[Open the file](output/source/SEQ-03-3.puml) · PUML file, 2 KB

```
@startuml
!include style.iuml
title SEQ-03 Approve and deposit
'@ subtitle: The job goes into BenchTrack. BenchTrack calls in bold: JSON over the site VPN, API key in X-Api-Key, 10 s limit on each. A failed email is logged, not resent.
'@ gap: DB 0.8
'@ gap: Queue 0.8
'@ gap: Worker 1.7
'@ gap: Bench 1.1
'@ gap: S3 0.7
autonumber 35
participant "Postgres" as DB
participant "Queue" as Queue
participant "Worker" as Worker
participant "BenchTrack" as Bench <<outside>>
participant "S3" as S3 <<outside>>
participant "Email" as Email <<outside>>

Queue ->> Worker : push-job
activate Worker
Worker -> DB : read order, quote, file, customer
DB -->> Worker : details. Already has a job number: stop
alt BenchTrack answers
  Worker -> Bench : **GET /v7/jobs?ext_ref=CC-nnnnn**
  note right : Is the job there already? A POST can time out\non our side and still have gone through on theirs.
  Bench -->> Worker : **200  { jobs: [{ job_no, stage }] }**  empty list if none
  opt no job there with our order number
    Worker -> Bench : **POST /v7/jobs**\n**{ ext_ref, cust_code, alloy, qty,**\n**est_weight_g, due_date, model_url }**
    activate Bench
    note right : ext_ref: our order number, CC-nnnnn\ncust_code: WEB00 until the desk gives them a code\ndue_date: YYYY-MM-DD, quote's lead time in working days\nmodel_url: signed S3 link, good for 24 h
    Bench -> S3 : GET model_url
    S3 -->> Bench : model file
    Bench -->> Worker : **201  { job_no }**  only once it has its own copy of the model
    deactivate Bench
  end
  Worker -> DB : in_production, save job number
  DB -->> Worker : ok
  Worker -> Email : "order confirmed" to the customer, with the BenchTrack job number
  Email -->> Worker : accepted
else BenchTrack down at step 38 or 40: no answer in 10 s, connection refused, or 5xx
  Worker -->> Queue : try failed
  Queue ->> Worker : push-job again, after a wait
  note right : 6 tries in all. Waits 30 s, 1, 2, 4, then 8 min, so about 16 min before it gives up. Order stays deposit_paid.\nEach try starts over at step 36, so a job that did get made is found, not made twice.
else BenchTrack says 4xx (our data is wrong, no more tries), or the 6th try failed
  Worker -> DB : needs_attention
  note right : The desk finishes it by hand. Nothing tries again and no email goes to the customer.
  DB -->> Worker : ok
  Worker -> Email : "BenchTrack call failed" to the desk  { orderId, step, error }
  Email -->> Worker : accepted
end
deactivate Worker
@enduml
```

## source/SEQ-04-1.puml

[Open the file](output/source/SEQ-04-1.puml) · PUML file, 3 KB

```
@startuml
!include style.iuml
title SEQ-04 Weigh-up, balance and ship
'@ subtitle: The portal finds the weigh-up and charges the balance. BenchTrack calls in bold: JSON over the site VPN, API key in X-Api-Key, 10 s limit on each. A failed email is logged, not resent.
'@ gap: DB 0.8
'@ gap: Queue 0.8
'@ gap: Worker 1.7
autonumber 1
participant "Postgres" as DB
participant "Queue" as Queue
participant "Worker" as Worker
participant "BenchTrack" as Bench <<outside>>
participant "Stripe" as Stripe <<outside>>
participant "Email" as Email <<outside>>

Queue ->> Worker : sync-jobs, every 10 min
activate Worker
note right : BenchTrack can't call the portal, so the portal asks what changed.
Worker -> DB : where did we get to?
DB -->> Worker : cursor
Worker -> Bench : **GET /v7/jobs/changes?cursor=…**
note right : stage: WAX, INVEST, CAST, WEIGHED, FINISH, SHIPPED\ncast_weight_g: there from WEIGHED on\ntracking_no: there on SHIPPED
break BenchTrack down (no answer in 10 s, refused, 5xx), or 4xx
  Worker -->> Queue : run failed, 1 try only
  note right : Cursor hasn't moved, so the next run in 10 min asks\nfor the same changes. Late, not lost. Nobody is told.
end
Bench -->> Worker : **200  { changes: [{ job_no, stage, cast_weight_g,**\n**tracking_no, changed_at }], next_cursor }**
loop each change
  Worker -> DB : find order by job_no, then save its stage
  note right : Not a portal order (walk-in or phone, about two thirds): skip it. SHIPPED is on sheet 3. Other stages: just saved.
  DB -->> Worker : order or nothing
  opt stage is WEIGHED, and order is in_production or charging_balance
    Worker -> DB : charging_balance, weight, total, balance
    note right : Total is the cast weight at the quote's metal price, plus labor. Balance is that less the deposit.
    DB -->> Worker : ok
    Worker -> Stripe : charge the balance to the saved card
    alt card goes through
      Stripe -->> Worker : ok
      note right : Not paid until step 36 arrives.
    else card declined, expired, or the bank wants the customer there
      Stripe -->> Worker : card error
      Worker -> DB : balance_due, save payment id
      DB -->> Worker : ok
      Worker -> Email : "card declined" to the customer, with the pay link (sheet 2)
      Email -->> Worker : accepted
    else any other Stripe error
      Stripe -->> Worker : error
      note right : Run stops, changes further down wait.\nNext run gets the same list again.
    end
  end
end
Worker -> DB : save next_cursor, once every change went through
DB -->> Worker : ok
deactivate Worker
@enduml
```

## source/SEQ-04-2.puml

[Open the file](output/source/SEQ-04-2.puml) · PUML file, 2 KB

```
@startuml
!include style.iuml
title SEQ-04 Weigh-up, balance and ship
'@ subtitle: A customer whose card was declined pays from the link. Then, however it was paid, Stripe confirms the balance.
autonumber 21
participant "Browser" as Browser
participant "Portal API" as API
participant "Postgres" as DB
participant "Queue" as Queue
participant "Stripe" as Stripe <<outside>>

opt card was declined: customer opens the pay link in the email, signed in (SEQ-01)
  activate Browser
  Browser -> API : GET /api/orders/:id/balance
  activate API
  API -> DB : find this customer's order
  DB -->> API : order or nothing
  break no such order, or not balance_due (already paid, say)
    API -->> Browser : 404, or 409 nothing_due
  end
  API -> Stripe : get the declined payment
  Stripe -->> API : client secret
  API -->> Browser : 200  { balanceCents, clientSecret }
  deactivate API
  Browser -> Stripe : show card form, then Pay: card details straight to Stripe, with the bank's 3-D Secure window if it wants one
  alt card refused
    Stripe -->> Browser : error
    Browser -> Browser : show the error. Form stays up for another card
  else card goes through
    Stripe -->> Browser : ok
    Browser -> Browser : show "confirming"
    loop every 2 s for up to 1 min, until no longer balance_due (step 37)
      Browser -> API : GET /api/orders/:id
      activate API
      API -->> Browser : order status, from Postgres
      deactivate API
    end
    Browser -> Browser : show the order. After 1 min with no change, show "order pending" instead
  end
  deactivate Browser
end
||8||
Stripe -> API : POST /api/webhooks/stripe  payment_intent.succeeded, kind balance
activate API
API -> DB : balance_paid, save payment id
DB -->> API : ok
API ->> Queue : release-job  { orderId }, goes on at sheet 3
note right : Stripe can send this twice. The repeat\nchanges nothing and queues nothing.
API -->> Stripe : 200. A bad signature gets 400 and nothing happens
deactivate API
@enduml
```

## source/SEQ-04-3.puml

[Open the file](output/source/SEQ-04-3.puml) · PUML file, 2 KB

```
@startuml
!include style.iuml
title SEQ-04 Weigh-up, balance and ship
'@ subtitle: Balance is paid, so the hold comes off in BenchTrack. Then it ships and the customer gets the tracking number. BenchTrack calls in bold, 10 s limit on each. A failed email is logged, not resent.
'@ gap: DB 0.8
'@ gap: Queue 0.8
'@ gap: Worker 1.7
autonumber 41
participant "Postgres" as DB
participant "Queue" as Queue
participant "Worker" as Worker
participant "BenchTrack" as Bench <<outside>>
participant "Email" as Email <<outside>>

Queue ->> Worker : release-job
activate Worker
Worker -> DB : read order and customer
DB -->> Worker : details
alt BenchTrack answers
  Worker -> Bench : **POST /v7/jobs/{job_no}/release  { paid_ref }**
  note right : Takes the payment hold off, so shipping can print a label.\npaid_ref is the Stripe payment id. Releasing twice is fine.
  Bench -->> Worker : **204**  no body
  Worker -> DB : released
  DB -->> Worker : ok
  Worker -> Email : "receipt" to the customer, with the final total
  Email -->> Worker : accepted
else BenchTrack down: no answer in 10 s, connection refused, or 5xx
  Worker -->> Queue : try failed
  Queue ->> Worker : release-job again, after a wait
  note right : 6 tries in all. Waits 30 s, 1, 2, 4, then 8 min, so about 16 min before it gives up.\nOrder stays balance_paid, and the job stays on hold in BenchTrack.
else BenchTrack says 4xx (no more tries), or the 6th try failed
  Worker -> DB : needs_attention
  DB -->> Worker : ok
  Worker -> Email : "BenchTrack call failed" to the desk  { orderId, step, error }
  Email -->> Worker : accepted
  note left : The desk finishes it by hand. Nothing tries again, no receipt goes out.
end
deactivate Worker
||12||
Queue ->> Worker : sync-jobs, every 10 min
activate Worker
note right : Same run as sheet 1: cursor read first, saved last. BenchTrack down: waits for the next run.
Worker -> Bench : **GET /v7/jobs/changes?cursor=…**
Bench -->> Worker : **200  { changes: [{ job_no, stage, cast_weight_g,**\n**tracking_no, changed_at }], next_cursor }**
opt stage is SHIPPED, and order isn't shipped yet
  Worker -> DB : shipped, save tracking number
  DB -->> Worker : ok
  Worker -> Email : "shipped" to the customer, with the tracking number
  Email -->> Worker : accepted
end
deactivate Worker
@enduml
```

## source/style.iuml

[Open the file](output/source/style.iuml) · IUML file, 1 KB

```
' Only used if you open the .puml files in PlantUML itself. build.py ignores it.
skinparam monochrome false
skinparam shadowing false
skinparam defaultFontName "DejaVu Sans Condensed"
skinparam sequenceParticipantBackgroundColor #E8EFF7
skinparam sequenceParticipantBackgroundColor<<outside>> #FFFFFF
skinparam sequenceParticipantBorderColor #20558A
skinparam sequenceArrowColor #1F2933
skinparam sequenceLifeLineBorderColor #20558A
skinparam noteBackgroundColor #FDF6D8
hide stereotype
hide footbox
```
