# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Kathleen Dominguez - scale house guide.eml

[Open the file](inputs/Kathleen%20Dominguez%20-%20scale%20house%20guide.eml) · email, 3 KB

```
From: Kathleen Dominguez <kathleen@curtiscreekstone.com>
To: Carolyn Delgado <carolyn@locustpointscale.com>
Cc: Peter Khoury <peter@curtiscreekstone.com>, Anthony Garrett <anthony@curtiscreekstone.com>
Date: Fri, 15 May 2026 14:37:00 -0400
Subject: Re: What should go in the scale house guide?

Hi Carolyn,

Thank you for asking before you wrote anything. Here is how things go at the window.

Who will use it
Hector Sandoval has run the scale for 14 years and knows the old green screen by heart. Henry Luna started in March and covers lunch, vacations and every Saturday. Neither of them likes computers much. They'll have the guide open with a truck on the scale and the driver leaning in the window, so short is good and the steps need to be easy to find.

Supervisors are me, Monday to Friday, and Peter Khoury on Saturday. We're the only two with PINs and it needs to stay that way. Hector and Henry get one of us to come over and type it.

Hours are 7:00 to 4:30 Monday to Friday and 7:00 to noon Saturday.

What they asked me
 1. Driver weighed in for 57s and got loaded with crusher run. Do we start over?
 2. I put it on the wrong customer and the truck is already gone. Now what?
 3. A truck weighs in and leaves without loading.
 4. The weight on the screen goes to dashes. (The indicator in the window usually still works when this happens.)
 5. Driver lost his ticket and wants another one.
 6. Henry takes over at lunch. Does he have to close anything?
 7. It's 4:30 and somebody's truck is still out in the yard with a flat.
 8. A truck pulls up after we've closed the day.
 9. We forgot to close last night.
10. Truck says it's overweight and the driver wants to go anyway. (The answer is no. He goes back to the loader and takes some off. I'd like that in print.)

How we do things here
- No PO, no ticket for the customers that need one. If the driver doesn't have it, he parks off the scale and calls his office.
- New customers are set up by Anthony Garrett in the office, ext. 3. Until he has done it, sell to them as CASH SALE. Prices come from Anthony too.
- Driver signs the yard copy before he pulls off. Yard copies go in the green tray.
- At closing, the day report goes on top of that day's yard copies, with the checks and card slips clipped to it, and Anthony picks up the pile in the morning. Count the drawer back down to the starting cash and put the rest in the drop safe. Voided tickets stay in the pile.
- If the PC is dead or the power is out, use the paper ticket pad in the top drawer and Anthony will enter them later. Call you folks, then call me.

We only have the black and white laser in the scale house, and the binder takes regular letter paper, three holes on the left.

Thanks so much,
Kathleen

Kathleen Dominguez
Yard Manager, Curtis Creek Stone Supply
410-555-0162


On Thu, May 14, 2026 at 10:12 AM, Carolyn Delgado <carolyn@locustpointscale.com> wrote:
> Hi Kathleen,
>
> We're starting on the operator guide for the new Weighbill. Before we do,
> could you tell me who will be using it, what they're asking already, and
> anything about how you run the window that ought to be in there?
>
> Carolyn
> Customer Support, Locust Point Scale & Systems
```

## Weighbill 2.0 screens.docx

[Open the file](inputs/Weighbill%202.0%20screens.docx) · Word document, 1.0 MB

#### Weighbill 2.0 screens

Taken Monday 5/18/2026 on the practice PC with Curtis Creek's settings file and the demo data. The customers and trucks are made up. Every picture is full size, so copy any of them out of here. CD

**1. Sign on, first thing in the morning**

(picture: Sign on, first thing in the morning)

**2. Yard list, the home screen. TR 88 has just been weighed in**

(picture: Yard list, the home screen. TR 88 has just been weighed in)

**3. F2 Weigh in. A truck that has not been here before**

(picture: F2 Weigh in. A truck that has not been here before)

**4. Weigh out, first screen**

(picture: Weigh out, first screen)

**5. Weigh out, second screen, customer paying at the window**

(picture: Weigh out, second screen, customer paying at the window)

**6. Ticket after Save and print. Both copies print**

(picture: Ticket after Save and print. Both copies print)

**7. After F4 Use stored tare, charge customer that needs a PO**

(picture: After F4 Use stored tare, charge customer that needs a PO)

**8. Weigh out, truck over its limit**

(picture: Weigh out, truck over its limit)

**9. Weigh out with the scale cable unplugged**

(picture: Weigh out with the scale cable unplugged)

**10. F6 Find ticket**

(picture: F6 Find ticket)

**11. Void or correct, opened from a ticket**

(picture: Void or correct, opened from a ticket)

**12. The corrected ticket**

(picture: The corrected ticket)

**13. F8 Store a tare**

(picture: F8 Store a tare)

**14. F10 End of day, drawer count typed in**

(picture: F10 End of day, drawer count typed in)

**15. Day report, right after closing**

(picture: Day report, right after closing)

## weighbill.ini

[Open the file](inputs/weighbill.ini) · INI file, 1 KB

```
; weighbill.ini  -  site settings
; Curtis Creek Stone Supply, 4100 Curtis Creek Rd, Baltimore MD
; Locust Point Scale & Systems job 26-0312    last edit 05/14/2026 JS

[site]
name      = Curtis Creek Stone Supply
address   = 4100 Curtis Creek Rd, Baltimore, MD 21226
phone     = 410-555-0162
operators = Hector Sandoval, Henry Luna

[scale]
; 70 x 10 deck, 60 ton, indicator on COM3
port           = COM3
baud           = 9600
division       = 20
capacity       = 120000
min_weight     = 2000
steady_seconds = 3
zero_tolerance = 40

[tickets]
first_ticket = 40001
copies       = 2
; days a stored tare stays good (K. Dominguez asked for 60)
tare_days    = 60
; lb difference from last stored tare before we ask "is it really empty"
tare_change  = 500

[money]
tax_rate   = 6.0
cash_float = 150.00
; drawer can be off by this much without a note
over_short = 5.00

[files]
database = C:\Weighbill\weighbill.db
export   = C:\Weighbill\Export

[supervisors]
; name = sha256 of PIN. Set with: python weighbill.py --setpin "Name"
Kathleen Dominguez = 6682d6613fa0fe76484d866566867cabc2687b0cd5d425b57741f3831cf1c703
Peter Khoury       = 34b31bbe02d0a2a9fe459ec36ee887cc73f0ea69f7147f7c86a929cb69d57846
```

## weighbill.py

[Open the file](inputs/weighbill.py) · Python code, 51 KB

```
#!/usr/bin/env python3
"""
Weighbill 2.0  -  scale house ticketing
Locust Point Scale & Systems, Baltimore MD

Runs on the scale house PC and serves its own screens to the browser on that
PC (http://localhost:8750, opened full screen by the desktop icon "Weighbill").

    python weighbill.py                      live, reads the indicator on [scale] port
    python weighbill.py --demo               practice data, pretend scale, every PIN is 0000
    python weighbill.py --demo --date 2026-05-18
    python weighbill.py --setpin "Name"      prints the line to paste under [supervisors]

In demo mode open http://localhost:8750/sim in a second tab to "drive" a truck
on and off the scale or unplug the cable. Demo forgets everything when
it stops, except the day files it leaves in demo_export.

2.0   05/2026  browser screens, void-and-correct, stored tares, drawer count (JS, RT)
1.6   09/2023  last of the old green-screen version
"""
import argparse, configparser, csv, datetime as dt, getpass, hashlib, html
import os, re, sqlite3, sys, threading, time
from decimal import Decimal, ROUND_HALF_UP
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlencode, urlparse

PORT = 8750
HERE = os.path.dirname(os.path.abspath(__file__))

# Used only when the line is missing from weighbill.ini
DEFAULTS = {
    "site": {"name": "YOUR YARD", "address": "", "phone": "", "operators": "Operator"},
    "scale": {"port": "COM1", "baud": "9600", "division": "20", "capacity": "200000",
              "min_weight": "1000", "steady_seconds": "3", "zero_tolerance": "20"},
    "tickets": {"first_ticket": "1", "copies": "2", "tare_days": "90", "tare_change": "1000"},
    "money": {"tax_rate": "6.0", "cash_float": "100.00", "over_short": "1.00"},
    "files": {"database": "weighbill.db", "export": "export"},
    "supervisors": {},
}

# Everything the operator can be told, in one place.
MSG = {
    # signing on
    "NOT_ZERO":     "The scale reads {w} lb with nothing on it. Clear the deck, press ZERO on the indicator, then sign on again.",
    "ZERO_SKIPPED": "No signal from the scale, so the zero check was skipped.",
    "PRIOR_OPEN":   "{day} was never closed. Close it before you start today.",
    "DAY_CLOSED":   "{day} is closed. Weighing starts again on the next day.",
    # taking a weight
    "MOTION":       "The weight is still moving. Wait for STEADY, then press the button again.",
    "TOO_LIGHT":    "The scale reads {w} lb. That is too light for a truck. Is it all the way on?",
    "OVER_CAP":     "The scale reads {w} lb. The most it can weigh is {cap} lb. Get the truck off the scale.",
    "NO_SIGNAL":    "No signal from the scale. Type the weight from the indicator and have a supervisor enter a PIN.",
    "BAD_MANUAL":   "That is not a weight the indicator can show. It must be a whole number that divides by {div}.",
    "PIN_BAD":      "That PIN was not recognized.",
    # weighing in and out
    "NO_TRUCK":     "Type the truck number.",
    "NO_CUSTOMER":  "Pick a customer.",
    "NO_MATERIAL":  "Pick a material.",
    "IN_YARD":      "Truck {truck} is already in the yard. Weigh it out, or cancel it, first.",
    "LIMIT_NEEDED": "No gross limit on file for truck {truck}. Type it from the registration card.",
    "PO_NEEDED":    "{cust} needs a PO number on every ticket.",
    "ON_HOLD":      "{cust} is on hold. This load has to be paid for before it leaves.",
    "LIGHTER":      "Truck {truck} is not heavier than when it came in, but this is a SALE. Check the truck, or change the ticket to Delivery.",
    "HEAVIER":      "Truck {truck} is not lighter than when it came in, but this is a DELIVERY. Check the truck, or change the ticket to Sale.",
    "OVER_LIMIT":   "Truck {truck} weighs {w} lb. Its limit is {lim} lb. It is {over} lb over. Send it back to unload some, then weigh it out again.",
    "PAY_NEEDED":   "Take the payment, then mark Cash, Check or Card.",
    "CHECK_NO":     "Type the check number.",
    # stored tares
    "NOT_KNOWN":    "Truck {truck} has never been weighed here. Weigh it in and out the first time.",
    "NO_TARE":      "Truck {truck} has no stored tare. Weigh it in and out.",
    "TARE_OLD":     "The stored tare for truck {truck} is {age} days old. The limit is {max} days. Weigh it in and out, or store a new tare when it is empty.",
    "TARE_COD":     "Stored tares are for charge accounts only. Weigh truck {truck} in and out.",
    "TARE_JUMP":    "Truck {truck} was {old} lb last time and is {w} lb now. If it really is empty, tick the box and store it again.",
    # tickets
    "NOT_FOUND":    "No ticket matches that.",
    "ALREADY_VOID": "Ticket {no} is already void.",
    "VOID_CLOSED":  "Ticket {no} is from a day that is closed. The office has to fix it with a credit.",
    "STORED_FIX":   "Ticket {no} used a stored tare. Void it only, then start over with F4.",
    "REASON":       "Pick a reason. If it is Other, say why.",
    # end of day
    "OPEN_TRUCKS":  "{n} still in the yard. Go back and finish, or tick the box to keep them open for tomorrow.",
    "COUNT":        "Count the drawer and type the total.",
    "NOTE":         "The drawer is {diff}. Anything past {max} needs a note.",
}
VOID_REASONS = ["Wrong customer", "Wrong material", "Wrong PO", "Wrong truck",
                "Driver refused load", "Other"]


class Stop(Exception):
    """Nothing was saved. Show the operator this message."""
    def __init__(self, key, **kw):
        super().__init__(MSG[key].format(**kw))
        self.key = key


# --------------------------------------------------------------------- helpers
CFG, DB, SCALE, DEMO, DEMO_DATE = None, None, None, False, None
LOCK = threading.RLock()


def load_cfg(path):
    cp = configparser.ConfigParser(interpolation=None)
    cp.optionxform = str
    cp.read_dict(DEFAULTS)
    cp.read(path, encoding="utf-8")
    return cp


def now():
    t = dt.datetime.now()
    return dt.datetime.combine(DEMO_DATE, t.time()) if DEMO_DATE else t


def today():
    return now().date().isoformat()


def day_name(iso):
    d = dt.date.fromisoformat(iso)
    return f"{d:%A, %B} {d.day}"


def lb(n):
    return f"{n:,}"


def usd(cents):
    return f"${Decimal(cents) / 100:,.2f}"


def cents(text):
    text = re.sub(r"[$,\s]", "", text or "")
    if not re.fullmatch(r"\d+(\.\d{1,2})?", text):
        return None
    return int(Decimal(text) * 100)


def half_up(x, places="1"):
    return Decimal(x).quantize(Decimal(places), ROUND_HALF_UP)


def work_out(net, price_cents, taxable):
    """tons to 2 places, then material, then tax. 2,000 lb ton."""
    tons = half_up(Decimal(net) / 2000, "0.01")
    material = int(half_up(tons * price_cents))
    rate = Decimal(CFG["money"]["tax_rate"]) / 100
    tax = int(half_up(material * rate)) if taxable else 0
    return tons, material, tax, material + tax


def check_pin(pin):
    """Returns the supervisor's name."""
    sup = CFG["supervisors"]
    if DEMO and pin == "0000":
        return next(iter(sup), "Demo supervisor")
    h = hashlib.sha256((pin or "").encode()).hexdigest()
    for name, want in sup.items():
        if pin and h == want.strip():
            return name
    raise Stop("PIN_BAD")


# ----------------------------------------------------------------------- scale
class Scale:
    """Last reading from the indicator, and how long it has held still."""
    def __init__(self):
        self.w, self.since, self.heard = 0, time.time(), time.time()

    def feed(self, w):
        t = time.time()
        if w != self.w:
            self.w, self.since = w, t
        self.heard = t

    def read(self):
        """-> (weight, state)  state is STEADY, MOVING or NO SIGNAL"""
        t = time.time()
        if t - self.heard > 5:
            return None, "NO SIGNAL"
        steady = t - self.since >= float(CFG["scale"]["steady_seconds"])
        return self.w, "STEADY" if steady else "MOVING"


class SerialScale(Scale):
    def __init__(self, port, baud):
        super().__init__()
        self.port, self.baud = port, baud
        threading.Thread(target=self.run, daemon=True).start()

    def run(self):
        import serial
        while True:
            try:
                with serial.Serial(self.port, self.baud, timeout=2) as s:
                    while True:
                        m = re.search(rb"([-+]?)\s*(\d+)\s*lb", s.readline())
                        if m:
                            self.feed(int(m[2]) * (-1 if m[1] == b"-" else 1))
            except Exception:
                time.sleep(2)


class DemoScale(Scale):
    plugged = True

    def read(self):
        if self.plugged:
            self.heard = time.time()
            return super().read()
        return None, "NO SIGNAL"


def take_weight(form):
    """The one way a truck weight gets into the program. -> (lb, 'SCALE'|'MANUAL')"""
    s = CFG["scale"]
    w, state = SCALE.read()
    if state == "NO SIGNAL":
        typed = (form.get("manual") or "").replace(",", "").strip()
        if not typed:
            raise Stop("NO_SIGNAL")
        if not typed.isdigit() or int(typed) % int(s["division"]):
            raise Stop("BAD_MANUAL", div=s["division"])
        check_pin(form.get("pin"))
        w, src = int(typed), "MANUAL"
    else:
        if state == "MOVING":
            raise Stop("MOTION")
        src = "SCALE"
    if w > int(s["capacity"]):
        raise Stop("OVER_CAP", w=lb(w), cap=lb(int(s["capacity"])))
    if w < int(s["min_weight"]):
        raise Stop("TOO_LIGHT", w=lb(w))
    return w, src


# -------------------------------------------------------------------- database
SCHEMA = """
create table if not exists customers(code text primary key, name text, terms text,
    po_required int default 0, tax_exempt int default 0);          -- terms ACCT, COD or HOLD
create table if not exists materials(code text primary key, name text, price int);  -- cents a ton
create table if not exists trucks(truck text primary key, customer text, gross_limit int,
    tare int, tare_date text);
create table if not exists yard(id integer primary key, truck text, customer text, kind text,
    material text, po text, first int, first_src text, second int, second_src text,
    day_in text, time_in text, operator text);
create table if not exists tickets(no integer primary key, day text, time_in text, time_out text,
    truck text, customer text, kind text, material text, po text, gross int, tare int, net int,
    tons text, price int, amount int, tax int, total int, terms text, pay text, check_no text,
    src text, operator text, status text default 'OK', void_reason text, void_by text,
    replaces int, reprints int default 0);
create table if not exists days(day text primary key, opened_by text, zero text, closed_at text,
    closed_by text, expected int, counted int, note text);
"""


def q(sql, *a):
    with LOCK:
        return DB.execute(sql, a).fetchall()


def one(sql, *a):
    r = q(sql, *a)
    return r[0] if r else None


def run(sql, *a):
    with LOCK:
        cur = DB.execute(sql, a)
        DB.commit()
        return cur.lastrowid


def insert(table, **kw):
    return run(f"insert into {table}({','.join(kw)}) values({','.join('?' * len(kw))})", *kw.values())


def cust(code):
    return one("select * from customers where code=?", code)


def open_day():
    d = one("select * from days where day=?", today())
    if d and d["closed_at"]:
        raise Stop("DAY_CLOSED", day=day_name(today()))
    return d


def must_pay(kind, c):
    return kind == "SALE" and c["terms"] in ("COD", "HOLD")


# --------------------------------------------------------------- what F-keys do
def sign_on(form, sess):
    who = form.get("operator", "")
    late = one("select day from days where closed_at is null and day<? order by day", today())
    if late:
        sess["who"] = who
        raise Stop("PRIOR_OPEN", day=day_name(late["day"]))
    note = None
    if not open_day():                              # first sign-on of the day only
        w, state = SCALE.read()
        if state == "MOVING":
            raise Stop("MOTION")
        if state == "NO SIGNAL":
            zero, note = "skipped", MSG["ZERO_SKIPPED"]
        elif abs(w) > int(CFG["scale"]["zero_tolerance"]):
            raise Stop("NOT_ZERO", w=lb(w))
        else:
            zero = str(w)
        insert("days", day=today(), opened_by=who, zero=zero)
    sess["who"] = who
    return note


def clean_truck(form):
    t = re.sub(r"\s+", " ", form.get("truck", "").strip().upper())
    if not t:
        raise Stop("NO_TRUCK")
    return t


def weigh_in(form, who):
    open_day()
    truck = clean_truck(form)
    if one("select 1 from yard where truck=?", truck):
        raise Stop("IN_YARD", truck=truck)
    c = cust(form.get("customer"))
    if not c:
        raise Stop("NO_CUSTOMER")
    if not form.get("material"):
        raise Stop("NO_MATERIAL")
    kind = form.get("kind", "SALE")
    known = one("select * from trucks where truck=?", truck)
    limit = form.get("limit", "").replace(",", "").strip()
    if not (known and known["gross_limit"]) and kind == "SALE" and not limit.isdigit():
        raise Stop("LIMIT_NEEDED", truck=truck)
    # a missing PO does not stop the weigh-in; it is asked for again at weigh-out
    w, src = take_weight(form)
    if known:
        run("update trucks set customer=? where truck=?", c["code"], truck)
        if limit.isdigit():
            run("update trucks set gross_limit=? where truck=?", int(limit), truck)
    else:
        insert("trucks", truck=truck, customer=c["code"],
               gross_limit=int(limit) if limit.isdigit() else None)
    insert("yard", truck=truck, customer=c["code"], kind=kind, material=form["material"],
           po=form.get("po", "").strip(), first=w, first_src=src, day_in=today(),
           time_in=f"{now():%H:%M}", operator=who)
    return f"Truck {truck} weighed in at {lb(w)} lb." + (
        " " + MSG["ON_HOLD"].format(cust=c["name"]) if kind == "SALE" and c["terms"] == "HOLD" else "")


def stored_tare_out(form, who):
    """F4: loaded truck, no weigh-in, uses the tare on file."""
    open_day()
    truck = clean_truck(form)
    if one("select 1 from yard where truck=?", truck):
        raise Stop("IN_YARD", truck=truck)
    t = one("select * from trucks where truck=?", truck)
    if not t:
        raise Stop("NOT_KNOWN", truck=truck)
    if cust(t["customer"])["terms"] != "ACCT":
        raise Stop("TARE_COD", truck=truck)
    if not t["tare"]:
        raise Stop("NO_TARE", truck=truck)
    age = (dt.date.fromisoformat(today()) - dt.date.fromisoformat(t["tare_date"])).days
    if age > int(CFG["tickets"]["tare_days"]):
        raise Stop("TARE_OLD", truck=truck, age=age, max=CFG["tickets"]["tare_days"])
    if not form.get("material"):
        raise Stop("NO_MATERIAL")
    w, src = take_weight(form)
    over_limit(truck, w)
    return insert("yard", truck=truck, customer=t["customer"], kind="SALE", material=form["material"],
                  po=form.get("po", "").strip(), first=t["tare"], first_src="STORED", second=w,
                  second_src=src, day_in=today(), time_in=f"{now():%H:%M}", operator=who)


def over_limit(truck, w):
    t = one("select gross_limit from trucks where truck=?", truck)
    if t and t["gross_limit"] and w > t["gross_limit"]:
        raise Stop("OVER_LIMIT", truck=truck, w=lb(w), lim=lb(t["gross_limit"]),
                   over=lb(w - t["gross_limit"]))


def weigh_out(form):
    """Step 1: second weight. Nothing is printed or charged yet."""
    open_day()
    y = one("select * from yard where id=?", form["id"])
    kind = form.get("kind") or y["kind"]
    w, src = take_weight(form)
    if kind == "SALE":
        if w <= y["first"]:
            raise Stop("LIGHTER", truck=y["truck"])
        over_limit(y["truck"], w)
    elif w >= y["first"]:
        raise Stop("HEAVIER", truck=y["truck"])
    run("update yard set second=?, second_src=?, kind=? where id=?", w, src, kind, y["id"])


def next_no():
    return max(one("select coalesce(max(no),0) n from tickets")["n"] + 1,
               int(CFG["tickets"]["first_ticket"]))


def payment(form, kind, c):
    if not must_pay(kind, c):
        return "", ""
    pay = form.get("pay", "")
    if pay not in ("CASH", "CHECK", "CARD"):
        raise Stop("PAY_NEEDED")
    if pay == "CHECK" and not form.get("check_no", "").strip():
        raise Stop("CHECK_NO")
    return pay, form.get("check_no", "").strip() if pay == "CHECK" else ""


def figures(kind, material, net, c):
    price = one("select price from materials where code=?", material)["price"] if kind == "SALE" else 0
    tons, amount, tax, total = work_out(net, price, not c["tax_exempt"])
    return price, tons, amount, tax, total


def save_ticket(form, who):
    """Step 2: gives it a number, prints it, takes the truck off the yard list."""
    open_day()
    y = one("select * from yard where id=?", form["id"])
    c = cust(y["customer"])
    material = form.get("material") or y["material"]
    po = form.get("po", "").strip()
    if c["po_required"] and y["kind"] == "SALE" and not po:
        raise Stop("PO_NEEDED", cust=c["name"])
    pay, check_no = payment(form, y["kind"], c)
    gross, tare = max(y["first"], y["second"]), min(y["first"], y["second"])
    price, tons, amount, tax, total = figures(y["kind"], material, gross - tare, c)
    src = " ".join(s for s in ("MANUAL" if "MANUAL" in (y["first_src"], y["second_src"]) else "",
                               "STORED" if y["first_src"] == "STORED" else "") if s)
    no = insert("tickets", no=next_no(), day=today(), time_in=y["time_in"], time_out=f"{now():%H:%M}",
                truck=y["truck"], customer=c["code"], kind=y["kind"], material=material, po=po,
                gross=gross, tare=tare, net=gross - tare, tons=str(tons), price=price, amount=amount,
                tax=tax, total=total, terms=c["terms"], pay=pay, check_no=check_no, src=src, operator=who)
    run("delete from yard where id=?", y["id"])
    return no


def cancel_truck(form):
    """Truck left without loading or dumping. No ticket number is used."""
    run("delete from yard where id=?", form["id"])


def store_tare(form):
    open_day()
    truck = clean_truck(form)
    t = one("select * from trucks where truck=?", truck)
    if not t:
        raise Stop("NOT_KNOWN", truck=truck)
    if cust(t["customer"])["terms"] != "ACCT":
        raise Stop("TARE_COD", truck=truck)
    w, _ = take_weight(form)
    if t["tare"] and abs(w - t["tare"]) > int(CFG["tickets"]["tare_change"]) and not form.get("sure"):
        raise Stop("TARE_JUMP", truck=truck, old=lb(t["tare"]), w=lb(w))
    run("update trucks set tare=?, tare_date=? where truck=?", w, today(), truck)
    last = now().date() + dt.timedelta(days=int(CFG["tickets"]["tare_days"]))
    return f"Stored {lb(w)} lb for truck {truck}. Good through {last:%m/%d/%Y}."


def void(form, who):
    """Same day only. Three ways:
    correct  keep both weights, write a new ticket (customer, material, PO, truck number)
    again    put the truck back on the yard list with its first weight
    void     nothing else happens
    """
    t = one("select * from tickets where no=?", form["no"])
    if t["status"] == "VOID":
        raise Stop("ALREADY_VOID", no=t["no"])
    d = one("select closed_at from days where day=?", t["day"])
    if t["day"] != today() or (d and d["closed_at"]):
        raise Stop("VOID_CLOSED", no=t["no"])
    reason, why = form.get("reason", ""), form.get("why", "").strip()
    if reason not in VOID_REASONS or (reason == "Other" and not why):
        raise Stop("REASON")
    new, mode = None, form.get("mode")
    truck = clean_truck(form) if form.get("truck") else t["truck"]
    if "STORED" in t["src"] and (mode == "again" or (mode == "correct" and truck != t["truck"])):
        raise Stop("STORED_FIX", no=t["no"])
    if mode == "again" and one("select 1 from yard where truck=?", t["truck"]):
        raise Stop("IN_YARD", truck=t["truck"])
    if mode == "correct":
        c = cust(form.get("customer"))
        if not c:
            raise Stop("NO_CUSTOMER")
        if c["po_required"] and t["kind"] == "SALE" and not form.get("po", "").strip():
            raise Stop("PO_NEEDED", cust=c["name"])
        pay, check_no = payment(form, t["kind"], c)
        price, tons, amount, tax, total = figures(t["kind"], form["material"], t["net"], c)
        new = dict(day=t["day"], time_in=t["time_in"], time_out=t["time_out"], truck=truck,
                   customer=c["code"], kind=t["kind"], material=form["material"],
                   po=form.get("po", "").strip(), gross=t["gross"], tare=t["tare"], net=t["net"],
                   tons=str(tons), price=price, amount=amount, tax=tax, total=total, terms=c["terms"],
                   pay=pay, check_no=check_no, src=t["src"], operator=who, replaces=t["no"])
    boss = check_pin(form.get("pin"))
    run("update tickets set status='VOID', void_reason=?, void_by=? where no=?",
        reason + (f": {why}" if why else ""), boss, t["no"])
    give = {"CASH": f" Give back {usd(t['total'])} in cash.", "CHECK": f" Give back check {t['check_no']}.",
            "CARD": f" Refund {usd(t['total'])} on the card machine."}.get(t["pay"], "")
    if new:
        no = insert("tickets", no=next_no(), **new)
        return no, f"Ticket {t['no']} is void. Ticket {no} replaces it.{give}"
    back = ""
    if mode == "again":
        insert("yard", truck=t["truck"], customer=t["customer"], kind=t["kind"], material=t["material"], po=t["po"],
               first=t["tare"] if t["kind"] == "SALE" else t["gross"], first_src="MANUAL" if "MANUAL" in t["src"] else "SCALE",
               day_in=t["day"], time_in=t["time_in"], operator=who)
        back = f" Truck {t['truck']} is back on the yard list."
    return t["no"], f"Ticket {t['no']} is void.{give}{back}"


def drawer(day):
    """What the day should have taken in. Void tickets do not count."""
    got = {p: (0, 0) for p in ("CASH", "CHECK", "CARD")}
    for r in q("select pay, count(*) n, sum(total) t from tickets where day=? and status='OK' and pay<>'' group by pay", day):
        got[r["pay"]] = (r["n"], r["t"])
    return got, cents(CFG["money"]["cash_float"]) + got["CASH"][1]


def over_short(counted, expected):
    d = counted - expected
    return "even" if d == 0 else f"{usd(abs(d))} {'over' if d > 0 else 'short'}"


def close_day(form, who):
    day = form["day"]
    d = one("select * from days where day=?", day)
    if not d or d["closed_at"]:
        raise Stop("DAY_CLOSED", day=day_name(day))
    n = one("select count(*) n from yard")["n"]
    if n and not form.get("keep"):
        raise Stop("OPEN_TRUCKS", n="1 truck" if n == 1 else f"{n} trucks")
    counted = cents(form.get("counted"))
    if counted is None:
        raise Stop("COUNT")
    _, expected = drawer(day)
    most = cents(CFG["money"]["over_short"])
    if abs(counted - expected) > most and not form.get("note", "").strip():
        raise Stop("NOTE", diff=over_short(counted, expected), max=usd(most))
    run("update days set closed_at=?, closed_by=?, expected=?, counted=?, note=? where day=?",
        f"{now():%Y-%m-%d %H:%M}", who, expected, counted, form.get("note", "").strip(), day)
    export(day)


def export(day):
    """One file a day for the office: <export>\\2026-05-18.csv. Void tickets are in it, marked VOID."""
    folder = os.path.join(HERE, "demo_export") if DEMO else CFG["files"]["export"]
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, f"{day}.csv"), "w", newline="", encoding="utf-8") as f:
        out = csv.writer(f)
        rows = q("select * from tickets where day=? order by no", day)
        out.writerow(rows[0].keys() if rows else ["no tickets"])
        out.writerows([tuple(r) for r in rows])


# --------------------------------------------------------------------- screens
CSS = """
*{box-sizing:border-box} body{margin:0;font:17px Arial,Helvetica,sans-serif;color:#1b1f23;background:#eef0ee}
header{background:#23332c;color:#fff;display:flex;align-items:center;padding:10px 22px;gap:26px}
header b{font-size:20px} #w{font:bold 44px Consolas,'DejaVu Sans Mono',monospace;background:#0d1511;color:#e9f5ea;
padding:2px 18px;min-width:300px;text-align:right} #s{font-weight:bold;width:110px} header .r{margin-left:auto;text-align:right;font-size:15px}
header a{color:#fff} nav{background:#dfe4df;padding:10px 22px;display:flex;gap:10px;border-bottom:1px solid #b9c1ba}
.b,button{font:bold 16px Arial;background:#fff;border:1px solid #6e7a71;border-radius:4px;padding:10px 16px;color:#1b1f23;
text-decoration:none;display:inline-block;cursor:pointer} .go{background:#1f5c3d;color:#fff;border-color:#1f5c3d}
main{padding:20px 22px;max-width:1120px} h1{font-size:24px;margin:0 0 14px} table{border-collapse:collapse;width:100%;background:#fff}
th,td{border:1px solid #c5ccc6;padding:9px 10px;text-align:left} th{background:#e6eae6;font-size:15px} .n{text-align:right}
label{display:block;margin:0 0 12px} label span{display:inline-block;width:220px;font-weight:bold;vertical-align:top}
input,select{font:17px Arial;padding:7px;border:1px solid #6e7a71;border-radius:3px;width:340px;background:#fff}
input[type=radio],input[type=checkbox]{width:auto;margin:0 6px 0 0} .pick{margin-right:22px}
.stop{background:#fff;border:3px solid #a32a1d;padding:12px 16px;margin:0 0 16px;font-weight:bold}
.ok{background:#fff;border:3px solid #1f5c3d;padding:12px 16px;margin:0 0 16px;font-weight:bold}
.box{background:#fff;border:1px solid #c5ccc6;padding:18px;margin-bottom:16px} .hint{color:#4a544d;font-size:15px}
.tk{background:#fff;border:1px solid #888;width:400px;padding:16px;font:14px Consolas,'DejaVu Sans Mono',monospace;display:inline-block;
vertical-align:top;margin-right:18px;white-space:pre} @media print{header,nav,.noprint{display:none} .tk{page-break-after:always;border:0} body{background:#fff}}
"""
JS = """
setInterval(()=>fetch('/weight').then(r=>r.json()).then(d=>{w.textContent=d.w;s.textContent=d.s}).catch(()=>{}),500);
const K={F2:'/in',F4:'/stored',F6:'/find',F8:'/tare',F10:'/close',Escape:'/'};
addEventListener('keydown',e=>{if(K[e.key]){e.preventDefault();location=K[e.key]}});
"""
esc = lambda s: html.escape(str(s if s is not None else ""))
KIND = {"SALE": "Sale", "DELIVERY": "Delivery"}


def shown_weight():
    w, state = SCALE.read()
    return ("------" if w is None else f"{w:,} lb"), state


def page(title, body, sess, stop=None, ok=None, bare=False):
    w, s = shown_weight()
    who = sess.get("who")
    nav = "" if bare else ('<nav><a class=b href="/in">F2 Weigh in</a><a class=b href="/stored">F4 Use stored tare</a>'
        '<a class=b href="/find">F6 Find ticket</a><a class=b href="/tare">F8 Store a tare</a>'
        '<a class=b href="/close">F10 End of day</a><a class=b href="/">Esc Yard list</a></nav>')
    t = now()
    return (f"<!doctype html><meta charset=utf-8><title>Weighbill - {title}</title><style>{CSS}</style>"
            f"<header><b>Weighbill</b><div id=w>{w}</div><div id=s>{s}</div><div class=r>{t:%A, %B} {t.day}, {t.year}"
            f"<br>{'Operator: ' + esc(who) + ' &nbsp;<a href=/signon>Change</a>' if who else 'Not signed on'}</div></header>{nav}<main>"
            f"{f'<div class=stop>{esc(stop)}</div>' if stop else ''}{f'<div class=ok>{esc(ok)}</div>' if ok else ''}"
            f"<h1>{title}</h1>{body}</main><script>{JS}</script>")


def options(table, chosen, blank):
    label = {"customers": lambda r: r["name"], "materials": lambda r: r["name"]}[table]
    return f"<option value=''>{blank}</option>" + "".join(
        f"<option value='{esc(r['code'])}' {'selected' if r['code'] == chosen else ''}>{esc(label(r))}</option>"
        for r in q(f"select * from {table} order by name"))


def field(label, inner):
    return f"<label><span>{label}</span>{inner}</label>"


def text(name, v="", **kw):
    return f"<input name={name} value='{esc(v)}' autocomplete=off {' '.join(f'{k}={x}' for k, x in kw.items())}>"


def manual_box():
    if SCALE.read()[1] != "NO SIGNAL":
        return ""
    return ("<div class=box><b>No signal from the scale</b><p class=hint>Read the weight off the indicator and type it here. "
            "The ticket will say MANUAL WEIGHT.</p>" + field("Weight on indicator (lb)", text("manual"))
            + field("Supervisor PIN", text("pin", type="password")) + "</div>")


def kind_pick(v):
    return "".join(f"<span class=pick style='width:auto;font-weight:normal'><input type=radio name=kind value={k} {'checked' if k == v else ''}>{n}</span>"
                   for k, n in (("SALE", "Sale (comes in empty)"), ("DELIVERY", "Delivery (comes in loaded)")))


def pay_pick(form):
    return field("Paid by", "".join(
        f"<span class=pick style='width:auto;font-weight:normal'><input type=radio name=pay value={p} {'checked' if form.get('pay') == p else ''}>{p.title()}</span>"
        for p in ("CASH", "CHECK", "CARD"))) + field("Check number", text("check_no", form.get("check_no", "")))


def scr_signon(sess, form, **m):
    ops = [o.strip() for o in CFG["site"]["operators"].split(",")] + list(CFG["supervisors"])
    late = one("select day from days where closed_at is null and day<? order by day", today())
    body = ("<form method=post action=/signon class=box>" + field("Your name", "<select name=operator>" + "".join(
        f"<option>{esc(o)}</option>" for o in ops) + "</select>")
        + "<p class=hint>First sign-on of the day: the scale must be empty and read zero.</p><button class=go>Sign on</button></form>"
        + (f"<a class=b href='/close?day={late['day']}'>Close {day_name(late['day'])}</a>" if late and sess.get("who") else ""))
    return page("Sign on", body, sess, bare=True, **m)


def scr_yard(sess, form, **m):
    rows = ""
    for y in q("select * from yard order by day_in, time_in, id"):
        c = cust(y["customer"])
        flag = " <b>(collect payment)</b>" if must_pay(y["kind"], c) else ""
        day = "" if y["day_in"] == today() else f"{int(y['day_in'][5:7])}/{int(y['day_in'][8:])} "
        rows += (f"<tr><td><b>{esc(y['truck'])}</b><td>{esc(c['name'])}{flag}<td>{KIND[y['kind']]}<td>"
                 f"{esc(one('select name from materials where code=?', y['material'])['name'])}<td class=n>{lb(y['first'])}<td>{day}{y['time_in']}"
                 f"<td style='white-space:nowrap'><a class='b go' href='/out?id={y['id']}'>Weigh out</a> <a class=b href='/cancel?id={y['id']}'>Cancel</a></tr>")
    body = ("<table><tr><th>Truck<th>Customer<th>Type<th>Material<th class=n>Weight in (lb)<th>Time in<th></tr>"
            + (rows or "<tr><td colspan=7>No trucks in the yard.</tr>") + "</table>")
    return page("Trucks in the yard", body, sess, **m)


def scr_in(sess, form, **m):
    body = ("<form method=post action=/in class=box>" + field("Truck number", text("truck", form.get("truck", "")))
        + field("Customer", f"<select name=customer>{options('customers', form.get('customer'), 'Pick one')}</select>")
        + field("Type", kind_pick(form.get("kind", "SALE")))
        + field("Material", f"<select name=material>{options('materials', form.get('material'), 'Pick one')}</select>")
        + field("PO number", text("po", form.get("po", "")))
        + field("Gross limit (lb)", text("limit", form.get("limit", "")) + " <i class=hint>new trucks only, from the registration card</i>")
        + manual_box() + "<button class=go>Take weight and save</button></form>")
    return page("Weigh in", body, sess, **m)


def scr_stored(sess, form, **m):
    body = ("<form method=post action=/stored class=box><p class=hint>For a loaded truck that has a tare on file. It does not need to be weighed in.</p>"
        + field("Truck number", text("truck", form.get("truck", "")))
        + field("Material", f"<select name=material>{options('materials', form.get('material'), 'Pick one')}</select>")
        + field("PO number", text("po", form.get("po", ""))) + manual_box() + "<button class=go>Take weight</button></form>")
    return page("Use stored tare", body, sess, **m)


def scr_out(sess, form, **m):
    y = one("select * from yard where id=?", form.get("id"))
    if not y:
        return scr_yard(sess, {}, **m)
    c = cust(y["customer"])
    top = f"<p><b>Truck {esc(y['truck'])}</b> &nbsp; {esc(c['name'])} &nbsp; "
    if not y["second"]:
        return page("Weigh out: take the weight", "<form method=post action=/out class=box>" + top + f"in at {lb(y['first'])} lb, {y['time_in']}</p>"
            f"<input type=hidden name=id value={y['id']}>" + field("Type", kind_pick(form.get("kind", y["kind"]))) + manual_box()
            + "<button class=go>Take weight</button></form>", sess, **m)
    mat = form.get("material") or y["material"]
    g, t = max(y["first"], y["second"]), min(y["first"], y["second"])
    price, tons, amount, tax, total = figures(y["kind"], mat, g - t, c)
    pay = must_pay(y["kind"], c)
    fig = (f"<table style='width:460px;margin-bottom:16px'><tr><td>Gross<td class=n>{lb(g)} lb<tr><td>Tare{' (stored)' if y['first_src'] == 'STORED' else ''}<td class=n>{lb(t)} lb"
           f"<tr><td><b>Net</b><td class=n><b>{lb(g - t)} lb &nbsp; {tons} tons</b>"
           + (f"<tr><td>Material at {usd(price)} a ton<td class=n>{usd(amount)}<tr><td>Sales tax<td class=n>{usd(tax)}<tr><td><b>Collect</b><td class=n><b>{usd(total)}</b>" if pay else "") + "</table>")
    note = m.pop("ok", None) or (MSG["ON_HOLD"].format(cust=c["name"]) if pay and c["terms"] == "HOLD" else None)
    return page("Weigh out: check and print", "<form method=post action=/save class=box>" + top + f"{KIND[y['kind']]}</p>" + fig
        + f"<input type=hidden name=id value={y['id']}>"
        + field("Material", f"<select name=material onchange=\"location='/out?id={y['id']}&material='+this.value\">{options('materials', mat, 'Pick one')}</select>")
        + field("PO number", text("po", form.get("po", y["po"])) + (" <b>required</b>" if c["po_required"] and y["kind"] == "SALE" else "")) + (pay_pick(form) if pay else "")
        + f"<button class=go>Save and print</button> <a class=b href='/again?id={y['id']}'>Weigh again</a></form>", sess, ok=note, **m)


def scr_cancel(sess, form, **m):
    y = one("select * from yard where id=?", form.get("id"))
    if not y:
        return scr_yard(sess, {}, **m)
    return page("Cancel this truck?", f"<form method=post action=/cancel class=box><p>Truck <b>{esc(y['truck'])}</b> came in at {y['time_in']}. "
        "Cancel it only if it left without loading or dumping. No ticket is printed and no ticket number is used.</p>"
        f"<input type=hidden name=id value={y['id']}><button class=go>Yes, take it off the list</button> <a class=b href='/'>No, go back</a></form>", sess, **m)


def ticket_text(t, copy):
    c, mat = cust(t["customer"]), one("select name from materials where code=?", t["material"])["name"]
    d = dt.date.fromisoformat(t["day"])
    L = [CFG["site"]["name"].upper(), CFG["site"]["address"], CFG["site"]["phone"], "-" * 44]
    if t["status"] == "VOID":
        L += ["*** VOID ***   " + t["void_reason"]]
    if t["replaces"]:
        L += [f"REPLACES TICKET {t['replaces']}"]
    if t["reprints"]:
        L += [f"REPRINT {t['reprints']}"]
    L += [f"TICKET  {t['no']:<14}{KIND[t['kind']].upper():>22}", f"DATE    {d:%m/%d/%Y}    IN {t['time_in']}   OUT {t['time_out']}",
          f"TRUCK   {t['truck']}", f"CUST    {c['name']}", f"MATL    {mat}", f"PO      {t['po'] or '-'}", "",
          f"GROSS  {lb(t['gross']):>12} lb", f"TARE   {lb(t['tare']):>12} lb{'  STORED' if 'STORED' in t['src'] else ''}",
          f"NET    {lb(t['net']):>12} lb", f"TONS   {t['tons']:>12}"]
    if "MANUAL" in t["src"]:
        L += ["MANUAL WEIGHT"]
    if t["pay"]:
        L += ["", f"{usd(t['price'])} a ton {usd(t['amount']):>14}", f"Sales tax {usd(t['tax']):>18}", f"TOTAL     {usd(t['total']):>18}",
              f"PAID {t['pay']} {t['check_no']}"]
    elif t["kind"] == "SALE":
        L += ["", "CHARGE TO ACCOUNT"]
    L += ["", f"Weighed by {t['operator']}", ""]
    L += ["Driver ______________________________", ""] if copy == "YARD COPY" else ["", ""]
    return "\n".join(esc(x) for x in L + [copy])


COPY = ["CUSTOMER COPY", "YARD COPY", "OFFICE COPY"]


def scr_ticket(sess, form, **m):
    t = one("select * from tickets where no=?", form.get("no"))
    if not t:
        return scr_find(sess, form, stop=MSG["NOT_FOUND"])
    n = int(CFG["tickets"]["copies"])
    go = "<script>window.print()</script>" if form.get("print") else ""
    return page(f"Ticket {t['no']}" + (" - VOID" if t["status"] == "VOID" else ""),
        "<div class=noprint style='margin-bottom:14px'>" f"<a class=b href='/reprint?no={t['no']}'>Reprint</a> "
        + (f"<a class=b href='/void?no={t['no']}'>Void or correct</a>" if t["status"] != "VOID" else "") + "</div>"
        + "".join(f"<div class=tk>{ticket_text(t, k)}</div>" for k in COPY[:n]) + go, sess, **m)


def scr_find(sess, form, **m):
    s = form.get("s", "").strip()
    rows = q("select * from tickets where cast(no as text)=? or truck=? or day=? order by no desc limit 50", s, s.upper(), s) if s \
        else q("select * from tickets where day=? order by no desc", today())
    if s and not rows:
        m["stop"] = MSG["NOT_FOUND"]
    body = ("<form action=/find class=box>" + field("Ticket or truck number", text("s", s) + " <button class=go>Find</button>")
        + "<p class=hint>Leave it blank to see all of today's tickets.</p></form><table><tr><th>Ticket<th>Date<th>Truck<th>Customer<th>Material<th class=n>Tons<th>Status<th></tr>"
        + "".join(f"<tr><td><b>{t['no']}</b><td>{t['day'][5:7]}/{t['day'][8:]}<td>{esc(t['truck'])}<td>{esc(cust(t['customer'])['name'])}"
                  f"<td>{esc(one('select name from materials where code=?', t['material'])['name'])}<td class=n>{t['tons']}<td>{t['status']}<td><a class=b href='/ticket?no={t['no']}'>Open</a></tr>" for t in rows) + "</table>")
    return page("Find a ticket", body, sess, **m)


def scr_void(sess, form, **m):
    t = one("select * from tickets where no=?", form.get("no"))
    v = lambda k: form.get(k, t[k])
    mode = form.get("mode", "correct")
    radio = lambda k, words: f"<p><input type=radio name=mode value={k} {'checked' if mode == k else ''}><b>{words}</b></p>"
    body = (f"<form method=post action=/void><input type=hidden name=no value={t['no']}><div class=box><p>Ticket <b>{t['no']}</b>, truck <b>{esc(t['truck'])}</b>, "
        f"{esc(cust(t['customer'])['name'])}, {t['tons']} tons</p>"
        + field("Reason", "<select name=reason><option value=''>Pick one</option>" + "".join(f"<option {'selected' if form.get('reason') == r else ''}>{r}</option>" for r in VOID_REASONS) + "</select>")
        + field("If Other, why", text("why", form.get("why", ""))) + "</div><div class=box>"
        + radio("correct", "Void it and print a corrected ticket (same weights)")
        + field("Truck number", text("truck", v("truck")))
        + field("Customer", f"<select name=customer>{options('customers', v('customer'), 'Pick one')}</select>")
        + field("Material", f"<select name=material>{options('materials', v('material'), 'Pick one')}</select>")
        + field("PO number", text("po", v("po"))) + pay_pick(form)
        + "<p class=hint>Paid by is needed only when the corrected customer pays at the window.</p>"
        + radio("again", "Void it and put the truck back on the yard list, to weigh out again")
        + radio("void", "Void it only") + "</div><div class=box>"
        + field("Supervisor PIN", text("pin", type="password")) + "<button class=go>Void the ticket</button></div></form>")
    return page(f"Void or correct ticket {t['no']}", body, sess, **m)


def scr_tare(sess, form, **m):
    rows = "".join(f"<tr><td><b>{esc(t['truck'])}</b><td>{esc(cust(t['customer'])['name'])}<td class=n>{lb(t['tare'])}<td>{t['tare_date'][5:7]}/{t['tare_date'][8:]}/{t['tare_date'][:4]}"

… (the rest is in the original file)
```
