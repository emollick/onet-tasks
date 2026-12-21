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
        f"<td>{'' if (dt.date.fromisoformat(today()) - dt.date.fromisoformat(t['tare_date'])).days <= int(CFG['tickets']['tare_days']) else 'TOO OLD'}</tr>"
        for t in q("select * from trucks where tare is not null order by truck"))
    body = ("<form method=post action=/tare class=box><p class=hint>The truck must be on the scale and empty.</p>" + field("Truck number", text("truck", form.get("truck", "")))
        + manual_box() + ("<p><input type=checkbox name=sure value=1><b>Yes, the truck is empty</b></p>" if form.get("_key") == "TARE_JUMP" else "")
        + "<button class=go>Store this tare</button></form><table><tr><th>Truck<th>Customer<th class=n>Tare (lb)<th>Stored<th></tr>" + rows + "</table>")
    return page("Store a tare", body, sess, **m)


def scr_close(sess, form, **m):
    day = form.get("day", today())
    d = one("select * from days where day=?", day)
    if d and d["closed_at"]:
        return scr_report(sess, {"day": day}, **m)
    got, expected = drawer(day)
    inyard = q("select truck from yard order by time_in")
    body = (f"<form method=post action=/close class=box><input type=hidden name=day value={day}>"
        + (f"<p><b>Still in the yard:</b> {esc(', '.join(r['truck'] for r in inyard))}</p><p><input type=checkbox name=keep value=1>Keep them open for tomorrow</p>" if inyard else "<p>No trucks in the yard.</p>")
        + f"<table style='width:560px;margin-bottom:16px'><tr><th>At the window<th class=n>Tickets<th class=n>Total"
        + "".join(f"<tr><td>{p.title()}<td class=n>{got[p][0]}<td class=n>{usd(got[p][1])}" for p in got)
        + f"</table><p>Starting cash {usd(expected - got['CASH'][1])} + cash tickets {usd(got['CASH'][1])} = <b>{usd(expected)} should be in the drawer</b></p>"
        + field("Cash counted ($)", text("counted", form.get("counted", "")) + " <i class=hint>bills and coins only, no checks</i>") + field("Note", text("note", form.get("note", "")))
        + "<p class=hint>Once the day is closed it cannot be opened again, and no more trucks can be weighed until the next day.</p><button class=go>Close the day and print</button></form>")
    return page(f"End of day: {day_name(day)}", body, sess, **m)


def scr_report(sess, form, **m):
    day = form["day"]
    d = one("select * from days where day=?", day)
    tk = q("select * from tickets where day=?", day)
    mats = {}
    for t in tk:
        if t["status"] == "OK":
            k = (KIND[t["kind"]], one("select name from materials where code=?", t["material"])["name"])
            n, tons = mats.get(k, (0, Decimal(0)))
            mats[k] = (n + 1, tons + Decimal(t["tons"]))
    got, _ = drawer(day)
    voids = [str(t["no"]) for t in tk if t["status"] == "VOID"]
    body = (f"<div class=box><p>Closed {d['closed_at'][11:]} by {esc(d['closed_by'])}. {len(tk)} tickets, {len(voids)} void{': ' + ', '.join(voids) if voids else ''}.</p>"
        "<table><tr><th>Type<th>Material<th class=n>Tickets<th class=n>Tons" + "".join(f"<tr><td>{k[0]}<td>{esc(k[1])}<td class=n>{v[0]}<td class=n>{v[1]}" for k, v in sorted(mats.items()))
        + "</table><p>" + " &nbsp; ".join(f"{p.title()} {usd(got[p][1])}" for p in got)
        + f"</p><p>Drawer should be {usd(d['expected'])}, counted {usd(d['counted'])}: <b>{over_short(d['counted'], d['expected'])}</b>. {esc(d['note'])}</p></div>")
    if form.get("print"):
        body += "<script>window.print()</script>"
    return page(f"Day report: {day_name(day)}", body, sess, **m)


def scr_sim(sess, form, **m):
    return page("Demo scale", "<form method=post action=/sim class=box>" + field("Weight on deck (lb)", text("w", SCALE.w))
        + field("Cable", f"<span style='font-weight:normal'><input type=checkbox name=off value=1 {'' if SCALE.plugged else 'checked'}>unplugged</span>")
        + "<button class=go>Set</button></form>", sess, bare=True, **m)


# ------------------------------------------------------------------------- web
SCREENS = {"/signon": scr_signon, "/": scr_yard, "/in": scr_in, "/stored": scr_stored, "/out": scr_out, "/cancel": scr_cancel,
           "/ticket": scr_ticket, "/find": scr_find, "/void": scr_void, "/tare": scr_tare, "/close": scr_close, "/sim": scr_sim}
SESSION = {}           # one PC, one browser, one operator at a time


def act(path, form, sess):
    """Do one button press. -> (next screen, message)"""
    who = sess.get("who", "")
    if path == "/signon":
        return "/", sign_on(form, sess)
    if path == "/in":
        return "/", weigh_in(form, who)
    if path == "/stored":
        return f"/out?id={stored_tare_out(form, who)}", None
    if path == "/out":
        weigh_out(form)
        return f"/out?id={form['id']}", None
    if path == "/save":
        return f"/ticket?print=1&no={save_ticket(form, who)}", None
    if path == "/cancel":
        cancel_truck(form)
        return "/", "Taken off the list."
    if path == "/void":
        no, said = void(form, who)
        return f"/ticket?print=1&no={no}", said
    if path == "/tare":
        return "/tare", store_tare(form)
    if path == "/close":
        close_day(form, who)
        return f"/close?print=1&day={form['day']}", None
    if path == "/sim" and DEMO:
        SCALE.plugged = not form.get("off")
        SCALE.feed(int(form.get("w") or 0))
        return "/sim", None
    raise KeyError(path)


class Web(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def send(self, body, kind="text/html; charset=utf-8"):
        b = body.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(b)))
        self.end_headers()
        self.wfile.write(b)

    def go(self, where):
        self.send_response(303)
        self.send_header("Location", where)
        self.end_headers()

    def do_GET(self):
        u = urlparse(self.path)
        form = {k: v[0] for k, v in parse_qs(u.query).items()}
        if u.path == "/weight":
            w, s = shown_weight()
            return self.send('{"w":"%s","s":"%s"}' % (w, s), "application/json")
        if u.path == "/again":
            y = one("select * from yard where id=?", form["id"])
            if y and y["first_src"] == "STORED":        # start over from F4
                run("delete from yard where id=?", form["id"])
                return self.go("/stored?" + urlencode({"truck": y["truck"], "material": y["material"], "po": y["po"]}))
            run("update yard set second=null, second_src=null where id=?", form["id"])
            return self.go(f"/out?id={form['id']}")
        if u.path == "/reprint":
            run("update tickets set reprints=reprints+1 where no=?", form["no"])
            return self.go(f"/ticket?print=1&no={form['no']}")
        if u.path not in SCREENS or (u.path == "/sim" and not DEMO):
            return self.go("/")
        if u.path not in ("/signon", "/sim"):           # new morning, or nobody signed on yet
            started = one("select 1 from days where day=?", today())
            if not SESSION.get("who") or not (started or u.path == "/close"):
                return self.go("/signon")
        said = SESSION.pop("said", None)
        self.send(SCREENS[u.path](SESSION, form, **({"ok": said} if said else {})))

    def do_POST(self):
        n = int(self.headers.get("Content-Length") or 0)
        form = {k: v[0] for k, v in parse_qs(self.rfile.read(n).decode("utf-8"), keep_blank_values=True).items()}
        path = urlparse(self.path).path
        try:
            where, said = act(path, form, SESSION)
        except Stop as e:
            form["_key"] = e.key
            return self.send(SCREENS["/out" if path == "/save" else path](SESSION, form, stop=str(e)))
        if said:
            SESSION["said"] = said
        self.go(where)


# ------------------------------------------------------------------------ demo
def seed_demo():
    for r in [("HARBOR", "Harbor Tunnel Paving", "ACCT", 1, 0), ("BROOKLYN", "Brooklyn Park Landscaping", "ACCT", 0, 0),
              ("PASADENA", "Pasadena Pools & Patios", "HOLD", 0, 0), ("AACO", "Anne Arundel County Roads", "ACCT", 1, 1),
              ("FERNDALE", "Ferndale Concrete", "ACCT", 0, 0), ("SUSQ", "Susquehanna Aggregates", "ACCT", 0, 0), ("CASH", "CASH SALE", "COD", 0, 0)]:
        insert("customers", **dict(zip(("code", "name", "terms", "po_required", "tax_exempt"), r)))
    for r in [("57", "#57 stone", 4150), ("CR6", "CR-6 crusher run", 3325), ("2", "#2 stone", 4275), ("SAND", "Concrete sand", 3600),
              ("DUST", "Stone dust", 2950), ("RIP1", "Class 1 riprap", 5200), ("TOP", "Screened topsoil", 3150)]:
        insert("materials", code=r[0], name=r[1], price=r[2])
    D = dt.date.fromisoformat(today())
    ago = lambda n: (D - dt.timedelta(days=n)).isoformat()
    for r in [("HT-12", "HARBOR", 70000, 27480, ago(18)), ("HT-15", "HARBOR", 70000, 27920, ago(71)), ("BP4", "BROOKLYN", 26000, 11240, ago(33)),
              ("BP7", "BROOKLYN", 55000, None, None), ("PP2", "PASADENA", 26000, None, None), ("AA 3317", "AACO", 55000, 23660, ago(6)),
              ("FC-8", "FERNDALE", 55000, None, None), ("SQ 209", "SUSQ", 80000, None, None), ("7DK 4821", "CASH", 11500, None, None)]:
        insert("trucks", **dict(zip(("truck", "customer", "gross_limit", "tare", "tare_date"), r)))
    first = 40212

    def tk(day, tin, tout, truck, code, kind, mat, po, a, b, pay="", chk="", src=""):
        nonlocal first
        c = cust(code)
        price, tons, amount, tax, total = figures(kind, mat, abs(a - b), c)
        insert("tickets", no=first, day=day, time_in=tin, time_out=tout, truck=truck, customer=code, kind=kind, material=mat, po=po, gross=max(a, b),
               tare=min(a, b), net=abs(a - b), tons=str(tons), price=price, amount=amount, tax=tax, total=total, terms=c["terms"], pay=pay,
               check_no=chk, src=src, operator="Hector Sandoval")
        first += 1
    back = ago(2 if D.weekday() == 0 else 1)      # yard is shut Sundays
    insert("days", day=back, opened_by="Hector Sandoval", zero="0", closed_at=back + (" 12:14" if D.weekday() == 0 else " 16:41"), closed_by="Hector Sandoval", expected=15000, counted=15000, note="")
    tk(back, "09:22", "09:41", "BP7", "BROOKLYN", "SALE", "CR6", "", 22180, 49860)
    tk(back, "10:05", "10:05", "HT-12", "HARBOR", "SALE", "57", "HT-2291", 27480, 67900, src="STORED")
    insert("days", day=today(), opened_by="Hector Sandoval", zero="0")
    tk(today(), "07:12", "07:31", "SQ 209", "SUSQ", "DELIVERY", "57", "", 78640, 31220)
    tk(today(), "07:38", "07:38", "HT-12", "HARBOR", "SALE", "57", "HT-2304", 27480, 68740, src="STORED")
    tk(today(), "07:55", "08:14", "7DK 4821", "CASH", "SALE", "DUST", "", 6260, 9980, "CASH")
    tk(today(), "08:20", "08:47", "BP7", "BROOKLYN", "SALE", "TOP", "", 22140, 50320)
    tk(today(), "09:02", "09:18", "T51 208", "CASH", "SALE", "57", "", 7140, 11060, "CHECK", "1187")
    tk(today(), "09:26", "09:26", "AA 3317", "AACO", "SALE", "CR6", "AA-60418", 23660, 53980, src="STORED")
    insert("trucks", truck="T51 208", customer="CASH", gross_limit=13000)
    for r in [("FC-8", "FERNDALE", "SALE", "SAND", "", 24380, "09:41"), ("PP2", "PASADENA", "SALE", "2", "", 11860, "09:48"), ("SQ 211", "SUSQ", "DELIVERY", "CR6", "", 77980, "09:55")]:
        insert("yard", truck=r[0], customer=r[1], kind=r[2], material=r[3], po=r[4], first=r[5], first_src="SCALE", day_in=today(), time_in=r[6], operator="Hector Sandoval")
    insert("trucks", truck="SQ 211", customer="SUSQ", gross_limit=80000)


def start(argv=None):
    global CFG, DB, SCALE, DEMO, DEMO_DATE
    ap = argparse.ArgumentParser()
    ap.add_argument("--demo", action="store_true")
    ap.add_argument("--date", type=dt.date.fromisoformat)
    ap.add_argument("--ini", default=os.path.join(HERE, "weighbill.ini"))
    ap.add_argument("--setpin", metavar="NAME")
    a = ap.parse_args(argv)
    if a.setpin:
        print(f"{a.setpin} = {hashlib.sha256(getpass.getpass('PIN: ').encode()).hexdigest()}")
        sys.exit()
    CFG, DEMO = load_cfg(a.ini), a.demo
    DEMO_DATE = a.date if a.demo else None
    DB = sqlite3.connect(":memory:" if DEMO else CFG["files"]["database"], check_same_thread=False)
    DB.row_factory = sqlite3.Row
    DB.executescript(SCHEMA)
    if DEMO:
        SCALE = DemoScale()
        seed_demo()
    else:
        SCALE = SerialScale(CFG["scale"]["port"], int(CFG["scale"]["baud"]))
    return ThreadingHTTPServer(("127.0.0.1", PORT), Web)


if __name__ == "__main__":
    srv = start()
    print(f"Weighbill 2.0 at http://localhost:{PORT}" + ("  (demo)" if DEMO else ""))
    srv.serve_forever()
