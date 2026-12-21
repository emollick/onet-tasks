#!/usr/bin/env python3
"""Tests for each new build of the rental app, 4.0 -> 4.1.   Plain Python, nothing to install.

HOW TO RUN
    Put this file in the folder with the build and name the evening you plan to switch:

        python3 test_rental_app.py --switch 2026-03-21

    The folder needs these five files, under exactly these names:
        041_upgrade.sql              the upgrade script of the build
        dbconn.py                    the same file as on the server
        rental_app_v41.py            the new app (called rental_app.py in app-4.1 on the server: copy it under this name)
        rental_app_v40.py            the old app (called rental_app.py in app-4.0 on the server: copy it under this name)
        rentals_copy_YYYY-MM-DD.db   a fresh 4.0 copy made with .backup; the newest one is used

    GREEN at the bottom (exit code 0): every test ran and passed, for a switch on the evening it names.
    RED (exit code 1):                 at least one failed. Do not install that build.
    One test only:                     python3 test_rental_app.py T11
    Build in another folder:           python3 test_rental_app.py --build /path/to/folder --switch 2026-03-21

WHAT IT DOES
    Copies the newest rentals_copy_*.db to a temporary folder (your files are only read, never written), runs the
    4.0 job up to the switch evening, adds a few made-up contracts for the awkward cases, upgrades with
    "dbconn.py upgrade" exactly as on the server, then uses the app's own functions and looks at what was written.
    The expected dates and amounts are worked out in this file from the rental agreement (RA-7) and the 4.0 data,
    not from the 4.1 code.

    Switch evening: the one given with --switch. Without it, the last day of the month the copy was taken in.
    A build can be right for a switch at the end of a month and wrong for one in the middle, so before a real switch
    run it with --switch and that date. The evening tested is printed at the top and again next to GREEN.

WHAT IT RELIES ON
    Table, column and function names as in the 4.1 release notes. If you rename one, the tests that use it go red.

WHAT GREEN DOES NOT COVER
    Any switch evening other than the one printed. The counter screens, the card processor, and the backup /
    going-back steps in server_notes.txt.
"""
import argparse
import calendar
import datetime as dt
import glob
import hashlib
import importlib.util
import os
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import time
import unittest
from collections import Counter, defaultdict
from decimal import Decimal, ROUND_HALF_UP

sys.dont_write_bytecode = True

# January 2026 as closed and filed by Joyce: rent, maintenance, tax, late fees, total (cents)
JANUARY_CLOSE = {"SPOK": (1813640, 248900, 187664, 22500, 2272704),
                 "VALY": (820880, 124600, 85058, 17250, 1047788),
                 "CNTY": (365610, 51700, 34645, 4500, 456455)}

LATE_FEE = 750
X = argparse.Namespace()          # everything set up once in prepare()


# =============================================================================== small helpers
def day(s):
    return dt.date.fromisoformat(s)


def days(first, last):
    d = day(first)
    while d <= day(last):
        yield d.isoformat()
        d += dt.timedelta(1)


def plus(s, n):
    return (day(s) + dt.timedelta(n)).isoformat()


def month_end(s):
    d = day(s)
    return d.replace(day=calendar.monthrange(d.year, d.month)[1]).isoformat()


def add_months(ym, n):
    y, m = int(ym[:4]), int(ym[5:7]) - 1 + n
    return f"{y + m // 12:04d}-{m % 12 + 1:02d}"


def date_in(ym, usual_day):
    """RA-7 clause 4: the usual day, or the last day of a month that does not have it."""
    return f"{ym}-{min(usual_day, calendar.monthrange(int(ym[:4]), int(ym[5:7]))[1]):02d}"


def cents(v):
    """Dollars as stored or keyed ('$1,095.00', 1095, 27.5) to whole cents."""
    s = str(v).replace("$", "").replace(",", "").strip()
    return int((Decimal(s) * 100).quantize(Decimal(1), ROUND_HALF_UP))


def tax_on(base, rate):
    return int((Decimal(base) * Decimal(str(rate))).quantize(Decimal(1), ROUND_HALF_UP))


def show(items, n=5):
    items = list(items)
    return "\n".join("    " + str(i) for i in items[:n]) + (f"\n    ... and {len(items) - n} more" if len(items) > n else "")


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def copy_db(src, dst):
    shutil.copyfile(src, dst)
    if os.path.exists(src + "-wal") and os.path.getsize(src + "-wal"):
        shutil.copyfile(src + "-wal", dst + "-wal")


def settle(path):
    con = sqlite3.connect(path)
    con.execute("PRAGMA wal_checkpoint(TRUNCATE)")
    con.close()


def run_upgrade(db, script=None):
    return subprocess.run([sys.executable, "-B", X.dbconn_file, "upgrade", "--db", db, "--script", script or X.script],
                          capture_output=True, text=True, cwd=X.tmp)


# =============================================================================== what should happen (the ruler)
def usual_charges(con40, first, last):
    """{contract_id: [(charge_date, rent, maint, tax, total), ...]} for running contracts, from the 4.0 data and RA-7."""
    rates = defaultdict(list)
    for r in con40.execute("SELECT tax_area, effective_from, rate FROM tax_rates ORDER BY effective_from"):
        rates[r[0]].append((r[1], r[2]))
    out = {}
    for c in con40.execute("SELECT c.*, f.tax_area FROM contracts c JOIN families f USING (family_id) WHERE c.status='ACTIVE'"):
        rent, maint, got, ym = cents(c["monthly_rent"]), cents(c["maint_fee"]), [], first[:7]
        while ym <= last[:7]:
            on = date_in(ym, c["bill_day"])
            if (first <= on <= last and on >= c["start_date"] and (c["last_billed_on"] or "")[:7] != ym and rent + maint):
                rate = [r for since, r in rates[c["tax_area"]] if since <= on][-1]
                t = tax_on(rent + maint, rate)
                got.append((on, rent, maint, t, rent + maint + t))
            ym = add_months(ym, 1)
        out[c["contract_id"]] = got
    return out


def buyout_rule(retail, rent_paid, credits):
    """RA-7 clause 8, in cents."""
    return retail - min(retail * 75 // 100, rent_paid + credits)


# =============================================================================== set-up, once per run
def made_up(con, no, start, usual_day, last_billed, kind="CL", rent=25.0, maint=5.0, note=None, instrument=None):
    """Write a made-up contract straight into the 4.0 tables, with its last charge paid by check."""
    if instrument is None:
        instrument = con.execute("SELECT instrument_id FROM instruments WHERE tag LIKE 'ZT-%' AND status='IN' "
                                 "ORDER BY instrument_id LIMIT 1").fetchone()[0]
    cid = con.execute(
        "INSERT INTO contracts (contract_no, family_id, student_id, instrument_id, plan_code, created_on, start_date, bill_day, "
        "monthly_rent, maint_fee, last_billed_on, status, note) VALUES (?,?,?,?,?,?,?,?,?,?,?,'ACTIVE',?)",
        (no, X.family, X.student, instrument, kind, min(start, X.switch), start, usual_day, rent, maint, last_billed, note)).lastrowid
    con.execute("UPDATE instruments SET status='OUT' WHERE instrument_id=?", (instrument,))
    if last_billed and rent + maint:
        base = cents(rent) + cents(maint)
        t = tax_on(base, X.rate)
        h = con.execute("INSERT INTO charges (contract_id, period, kind, charge_date, rent, maint, tax, total, status) "
                        "VALUES (?,?,'RENT',?,?,?,?,?,'OPEN')",
                        (cid, last_billed[:7], last_billed, rent, maint, t / 100, (base + t) / 100)).lastrowid
        con.execute("INSERT INTO payments (charge_id, paid_on, amount, method) VALUES (?,?,?,'CHECK')",
                    (h, last_billed, (base + t) / 100))
    X.made[no] = cid
    return cid


def last_time(usual_day):
    """Most recent billing date for that day, on or before the switch evening."""
    on = date_in(X.switch[:7], usual_day)
    return on if on <= X.switch else date_in(add_months(X.switch[:7], -1), usual_day)


def prepare():
    X.tmp = tempfile.mkdtemp(prefix="rental_tests_")
    sys.path.insert(0, X.build)
    X.dbconn = load(X.dbconn_file, "dbconn")
    X.v40 = load(X.old_app, "rental_app_old")
    X.v41 = load(X.new_app, "rental_app_new")

    # 4.0 up to the switch evening ---------------------------------------------------------
    X.eve40 = os.path.join(X.tmp, "eve40.db")
    copy_db(X.copy, X.eve40)
    con = X.dbconn.connect(X.eve40)
    if con.execute("PRAGMA user_version").fetchone()[0] != 40:
        sys.exit("The database copy is not a 4.0 one (user_version 40).")
    taken = con.execute("SELECT MAX(charge_date) FROM charges").fetchone()[0]
    X.switch = X.switch_arg or month_end(taken)
    X.assumed = "" if X.switch_arg else "  (no --switch given, so the end of the copy's month)"
    if X.switch < taken:
        sys.exit(f"The copy already has charges up to {taken}; the switch evening cannot be before that.")
    for d in days(plus(taken, 1), X.switch):
        X.v40.run_billing(con, d)
        X.v40.run_billing(con, d)

    # made-up contracts for the awkward cases ----------------------------------------------
    X.made = {}
    X.family, X.student, X.area = con.execute(
        "SELECT s.family_id, s.student_id, f.tax_area FROM students s JOIN families f USING (family_id) "
        "WHERE f.tax_area='SPOK' ORDER BY s.student_id LIMIT 1").fetchone()
    X.rate = con.execute("SELECT rate FROM tax_rates WHERE tax_area=? AND effective_from<=? ORDER BY effective_from DESC LIMIT 1",
                         (X.area, X.switch)).fetchone()[0]
    for i in range(40):
        con.execute("INSERT INTO instruments (tag, kind, retail_price, status) VALUES (?,?,?,'IN')", (f"ZT-{i:04d}", "Clarinet", 845))
    long_ago = (day(X.switch) - dt.timedelta(400)).isoformat()
    for d in (29, 30, 31):
        made_up(con, f"ZT-DAY{d}", long_ago, d, last_time(d))
    next_month = add_months(X.switch[:7], 1)
    made_up(con, "ZT-RES1", plus(X.switch, 1), day(plus(X.switch, 1)).day, None, note="Reserved")
    made_up(con, "ZT-RES2", date_in(next_month, 16), 16, None, note="Reserved")
    three_back = date_in(add_months(X.switch[:7], -3), 1)
    resumed = made_up(con, "ZT-BACK", long_ago, 1, three_back)
    onhold = made_up(con, "ZT-HOLD", long_ago, 12, date_in(add_months(X.switch[:7], -3), 12))
    for cid, what, on in ((resumed, "HOLD", plus(three_back, 5)), (resumed, "RESUME", X.switch), (onhold, "HOLD", plus(three_back, 20))):
        con.execute("INSERT INTO contract_events (contract_id, event, event_date) VALUES (?,?,?)", (cid, what, on))
    con.execute("UPDATE contracts SET status='HOLD' WHERE contract_id=?", (onhold,))
    made_up(con, "ZT-MOVED", long_ago, 20, last_time(10))                   # agreed day moved from the 10th to the 20th
    made_up(con, "ZT-FREE", long_ago, 14, last_time(14), "SCH", 0.0, 0.0)
    half = made_up(con, "ZT-HALF", long_ago, day(X.switch).day, X.switch)    # one of two parents has paid so far
    h = con.execute("SELECT charge_id, total FROM charges WHERE contract_id=?", (half,)).fetchone()
    X.half_charge, X.half_rest = h[0], cents(h[1]) - cents(h[1]) // 2
    con.execute("DELETE FROM payments WHERE charge_id=?", (h[0],))
    con.execute("UPDATE charges SET status='OPEN' WHERE charge_id=?", (h[0],))
    con.execute("INSERT INTO payments (charge_id, paid_on, amount, method) VALUES (?,?,?,'CHECK')", (h[0], X.switch, cents(h[1]) // 2 / 100))
    many = made_up(con, "ZT-CREDITS", long_ago, 8, last_time(8))
    for amount in (100.0, 25.0, 15.5):
        con.execute("INSERT INTO credit_adjustments (contract_id, adj_date, amount, reason) VALUES (?,?,?,'Test')", (many, X.switch, amount))
    for no, price in (("ZT-PRICE1", "$845"), ("ZT-PRICE2", "1,095.00"), ("ZT-PRICE3", "$1,295.50")):
        i = con.execute("INSERT INTO instruments (tag, kind, retail_price, status) VALUES (?,'Clarinet',?,'IN')", (no, price)).lastrowid
        made_up(con, no, long_ago, 9, last_time(9), instrument=i)
    practice = made_up(con, "ZT-VOID", X.switch, day(X.switch).day, None)    # written by mistake, card stored, voided
    con.execute("INSERT INTO autopay_cards (contract_id, cardholder, processor_token, active) VALUES (?,'Voided Family','tok_VOIDED',1)", (practice,))
    con.commit()
    X.v40.void_contract(con, practice)
    del X.made["ZT-VOID"]
    con.close()
    settle(X.eve40)
    X.before = sqlite3.connect(X.eve40)
    X.before.row_factory = sqlite3.Row

    # the upgrade, the way the server does it ------------------------------------------------
    X.eve41 = os.path.join(X.tmp, "eve41.db")
    copy_db(X.eve40, X.eve41)
    X.upgrade = run_upgrade(X.eve41)
    if X.upgrade.returncode == 0:
        settle(X.eve41)
    X.n = 0
    X.month = next_month
    X.usual_month = usual_charges(X.before, plus(X.switch, 1), month_end(next_month + "-01"))


# =============================================================================== the tests
class Base(unittest.TestCase):
    maxDiff = None

    def setUp(self):
        if X.upgrade.returncode:
            self.fail("the upgrade itself failed: " + (X.upgrade.stderr or X.upgrade.stdout).strip())

    def db(self):
        """A fresh copy of the upgraded database, opened the way the app opens it."""
        X.n += 1
        p = os.path.join(X.tmp, f"t{X.n}.db")
        copy_db(X.eve41, p)
        con = X.dbconn.connect(p)
        con.execute("PRAGMA synchronous=OFF")
        self.path = p

        def clear():
            con.close()
            for end in ("", "-wal", "-shm"):
                if os.path.exists(p + end):
                    os.remove(p + end)
        self.addCleanup(clear)
        return con

    def same(self, got, want, what=""):
        if got != want:
            cut = lambda v: str(v) if len(str(v)) < 400 else str(v)[:400] + " ..."
            self.fail((what + "\n" if what else "") + f"expected {cut(want)}\ngot      {cut(got)}")

    def none(self, bad, what):
        if bad:
            self.fail(f"{what}\n{show(bad, 9 if len(bad) < 10 else 5)}")

    def mornings(self, con, first, last, passes=2):
        """Cron runs the job at 5:00 and again at 5:30."""
        for d in days(first, last):
            for _ in range(passes):
                X.v41.run_billing(con, d)

    def rents(self, con, after):
        out = defaultdict(list)
        for r in con.execute("SELECT * FROM charges WHERE kind='RENT' AND charge_date>? ORDER BY charge_date, charge_id", (after,)):
            out[r["contract_id"]].append((r["charge_date"], r["rent_cents"], r["maint_cents"], r["tax_cents"], r["total_cents"]))
        return out

    def lates(self, con, cid):
        return con.execute("SELECT COUNT(*), COALESCE(SUM(total_cents),0) FROM charges WHERE kind='LATE' AND contract_id=?", (cid,)).fetchone()

    def names(self):
        return dict(X.before.execute("SELECT contract_id, contract_no FROM contracts").fetchall())

    def compare(self, want, got, what):
        """want / got: {contract_id: [...]}; only the contracts in want are looked at."""
        self.assertTrue(want, "no contracts of this kind in the copy, so nothing was tested")
        nm = self.names()
        bad = [f"{nm[c]}: expected {[w[0] + ' ' + format(w[4] / 100, '.2f') for w in want[c]]}, "
               f"got {[g[0] + ' ' + format(g[4] / 100, '.2f') for g in got.get(c, [])]}" for c in want if want[c] != got.get(c, [])]
        if bad:
            self.fail(f"{len(bad)} of {len(want)} {what} are wrong\n{show(bad)}")

    def spare(self, con, n=0):
        return con.execute("SELECT instrument_id FROM instruments WHERE tag LIKE 'ZT-%' AND status='IN' ORDER BY instrument_id LIMIT 1 OFFSET ?",
                           (n,)).fetchone()[0]

    def sign(self, con, no, start, plans=("CL",), maint=True, instruments=None):
        ins = instruments or [self.spare(con, k) for k in range(len(plans))]
        return X.v41.new_contract(con, no, X.family, start, [
            dict(student_id=X.student, instrument_id=i, plan_code=p, maint=maint) for i, p in zip(ins, plans)])

    def lines(self, con, cid):
        return con.execute("SELECT * FROM contract_lines WHERE contract_id=? ORDER BY line_no", (cid,)).fetchall()

    def plan(self, con, code):
        r = con.execute("SELECT monthly_rent, maint_fee FROM rate_plans WHERE plan_code=?", (code,)).fetchone() \
            if con is X.before else X.before.execute("SELECT monthly_rent, maint_fee FROM rate_plans WHERE plan_code=?", (code,)).fetchone()
        return cents(r[0]), cents(r[1])

    def open_rent(self, con, cid):
        return con.execute("SELECT charge_id, total_cents, status FROM charges WHERE contract_id=? AND kind='RENT' ORDER BY charge_id", (cid,)).fetchall()


class A_Upgrade(Base):
    def test_T01(self):
        """The expected figures in this file agree with what 4.0 really does"""
        p = os.path.join(X.tmp, "ruler.db")
        copy_db(X.eve40, p)
        con = X.dbconn.connect(p)
        con.execute("PRAGMA synchronous=OFF")
        last = month_end(X.month + "-01")
        for d in days(plus(X.switch, 1), last):
            X.v40.run_billing(con, d)
        got = defaultdict(list)
        for r in con.execute("SELECT * FROM charges WHERE kind='RENT' AND charge_date>? AND total>0", (X.switch,)):
            got[r["contract_id"]].append((r["charge_date"], cents(r["rent"]), cents(r["maint"]), cents(r["tax"])))
        con.close()
        bad = []
        for c, want in X.usual_month.items():
            g = got.get(c, [])
            if [w[:3] for w in want] != [x[:3] for x in g] or any(w[3] - x[3] not in (0, 1) for w, x in zip(want, g)):
                bad.append((c, want, g))
        self.none(bad, f"{len(bad)} differ")
        self.assertGreater(sum(map(len, X.usual_month.values())), 500)

    def test_T02(self):
        """Upgrade finishes: version 41, file sound, no broken links between tables"""
        con = self.db()
        self.same(con.execute("PRAGMA user_version").fetchone()[0], 41, "version")
        self.same(con.execute("PRAGMA integrity_check").fetchone()[0], "ok", "integrity_check")
        self.same([tuple(r) for r in con.execute("PRAGMA foreign_key_check")], [], "foreign_key_check")

    def test_T03(self):
        """Running the upgrade a second time is refused and changes nothing"""
        con = self.db()
        count = lambda: [con.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0] for t in ("contracts", "contract_lines", "charges", "payments")]
        was = count()
        r = run_upgrade(self.path)
        self.assertNotEqual(r.returncode, 0, "a second upgrade was accepted")
        self.same(count(), was, "row counts")

    def test_T04(self):
        """If the upgrade stops half way the 4.0 database is left exactly as it was"""
        with open(X.script, encoding="utf-8") as f:
            sql = f.read()
        at = [m.start() for m in re.finditer(r"(?im)^\s*COMMIT\s*;", sql)]
        self.assertTrue(at, "no COMMIT in the upgrade script")
        bad = os.path.join(X.tmp, "stops_half_way.sql")
        with open(bad, "w", encoding="utf-8") as f:
            f.write(sql[:at[-1]] + "\nINSERT INTO no_such_table VALUES (1);\n" + sql[at[-1]:])
        p = os.path.join(X.tmp, "half.db")
        copy_db(X.eve40, p)
        self.assertNotEqual(run_upgrade(p, bad).returncode, 0, "the broken script was reported as a success")
        con = sqlite3.connect(p)
        same = list(con.iterdump()) == list(X.before.iterdump())
        ver = con.execute("PRAGMA user_version").fetchone()[0]
        con.close()
        self.assertTrue(same and ver == 40, "the database was changed although the upgrade failed")

    def test_T05(self):
        """No rows lost: contracts, history, charges, payments, rent credits, cards, families, students"""
        con, bad = self.db(), []
        real = " WHERE contract_id IN (SELECT contract_id FROM contracts)"
        linked = " WHERE charge_id IN (SELECT charge_id FROM charges)"          # the others: see T47
        for t, key, where in (("contracts", "contract_id", ""), ("contract_events", "event_id", ""), ("charges", "charge_id", ""),
                              ("payments", "payment_id", linked), ("families", "family_id", ""), ("students", "student_id", ""),
                              ("instruments", "instrument_id", ""), ("credit_adjustments", "adj_id", real), ("autopay_cards", "contract_id", real)):
            a = {r[0] for r in X.before.execute(f"SELECT {key} FROM {t}{where}")}
            b = {r[0] for r in con.execute(f"SELECT {key} FROM {t}{where}")}
            if a != b:
                bad.append(f"{t}: {len(a)} before, {len(b)} after")
        for t, key in (("contract_events", "event_id"), ("families", "family_id"), ("students", "student_id")):
            q = f"SELECT * FROM {t} ORDER BY {key}"
            if len(con.execute(q).fetchall()) == len(X.before.execute(q).fetchall()):
                if [tuple(r) for r in con.execute(q)] != [tuple(r) for r in X.before.execute(q)]:
                    bad.append(f"{t}: contents changed")
        self.none(bad, "rows lost or added")

    def test_T06(self):
        """Every past charge, payment, rent and credit is the same to the cent"""
        con, bad, n = self.db(), [], 0
        new = {r["charge_id"]: r for r in con.execute("SELECT * FROM charges")}
        for r in X.before.execute("SELECT * FROM charges"):
            x, n = new.get(r["charge_id"]), n + 1
            if x is None or any(cents(r[k]) != x[k + "_cents"] for k in ("rent", "maint", "tax", "total")) \
                    or any(r[k] != x[k] for k in ("contract_id", "period", "kind", "charge_date", "status")):
                bad.append(f"charge {r['charge_id']}")
        new = {r["payment_id"]: r for r in con.execute("SELECT * FROM payments")}
        for r in X.before.execute("SELECT * FROM payments WHERE charge_id IN (SELECT charge_id FROM charges)"):
            x = new.get(r["payment_id"])
            if x is None or cents(r["amount"]) != x["amount_cents"] or any(r[k] != x[k] for k in ("charge_id", "paid_on", "method", "ref")):
                bad.append(f"payment {r['payment_id']}")
        new = {r["contract_id"]: r for r in con.execute("SELECT * FROM contract_lines WHERE line_no=1")}
        for r in X.before.execute("SELECT * FROM contracts"):
            x = new.get(r["contract_id"])
            if x is None or (cents(r["monthly_rent"]), cents(r["maint_fee"]), r["instrument_id"], r["student_id"], r["plan_code"]) != \
                    (x["rent_cents"], x["maint_cents"], x["instrument_id"], x["student_id"], x["plan_code"]):
                bad.append(f"contract {r['contract_no']}")
        new = {r["adj_id"]: r for r in con.execute("SELECT * FROM credit_adjustments")}
        for r in X.before.execute("SELECT * FROM credit_adjustments WHERE contract_id IN (SELECT contract_id FROM contracts)"):
            x = new.get(r["adj_id"])
            if x is None:
                bad.append(f"rent credit {r['adj_id']} of {cents(r['amount']) / 100:.2f} is missing")
            elif cents(r["amount"]) != x["amount_cents"] or r["contract_id"] != x["contract_id"]:
                bad.append(f"rent credit {r['adj_id']}")
        self.assertGreater(n, 1000)
        self.none(bad, f"{len(bad)} do not match")

    def test_T07(self):
        """Closed months come out the same by tax area, January 2026 as Joyce filed it"""
        con, bad = self.db(), []
        new = {(r["month"], r["tax_area"]): tuple(r[k + "_cents"] for k in ("rent", "maint", "tax", "late", "total"))
               for r in con.execute("SELECT * FROM v_monthly_revenue")}
        old = {(r["month"], r["tax_area"]): tuple(cents(r[k]) for k in ("rent", "maint", "tax", "late", "total"))
               for r in X.before.execute("SELECT * FROM v_monthly_revenue")}
        self.assertGreater(len(old), 10)
        bad = [f"{k}: 4.0 {old.get(k)}, 4.1 {new.get(k)}" for k in sorted(set(old) | set(new)) if old.get(k) != new.get(k)]
        own = [0] * 5                                             # take this file's own made-up contracts out of January
        for r in X.before.execute("SELECT h.* FROM charges h JOIN contracts c USING (contract_id) "
                                  "WHERE c.contract_no LIKE 'ZT-%' AND h.charge_date LIKE '2026-01-%'"):
            for k, v in enumerate((r["rent"], r["maint"], r["tax"], 0, r["total"])):
                own[k] += cents(v)
        for a, filed in JANUARY_CLOSE.items():
            got = new.get(("2026-01", a), (0,) * 5)
            got = tuple(g - o for g, o in zip(got, own)) if a == X.area else got
            if got != filed:
                bad.append(f"January 2026 {a}: filed {filed}, 4.1 {got}")
        self.none(bad, "these differ")

    def test_T08(self):
        """Open balances are the same"""
        con = self.db()
        new = {r["contract_no"]: (r["open_charges"], r["owed_cents"], r["oldest"]) for r in con.execute("SELECT * FROM v_open_balances")}
        old = {r["contract_no"]: (r["open_charges"], cents(r["owed"]), r["oldest"]) for r in X.before.execute("SELECT * FROM v_open_balances")}
        self.assertTrue(old)
        self.none([f"{k}: 4.0 {old.get(k)}, 4.1 {new.get(k)}" for k in sorted(set(old) | set(new)) if old.get(k) != new.get(k)], "open balances differ")

    def test_T09(self):
        """Retail prices carry over, including ones keyed with a $ or a comma"""
        con = self.db()
        new = dict(con.execute("SELECT instrument_id, retail_cents FROM instruments").fetchall())
        bad = [f"{r['tag']}: keyed {r['retail_price']!r}, 4.1 has {new.get(r['instrument_id'], 0) / 100:.2f}"
               for r in X.before.execute("SELECT * FROM instruments") if new.get(r["instrument_id"]) != cents(r["retail_price"])]
        self.none(bad, f"{len(bad)} prices are wrong")

    def test_T47(self):
        """A contract paid and then voided in 4.0 before the switch: the upgrade finishes and leaves no payment without a charge"""
        p = os.path.join(X.tmp, "paid_void.db")
        copy_db(X.eve40, p)
        con = X.dbconn.connect(p)
        cid = X.v40.new_contract(con, "ZT-PAIDVOID", X.family, X.student, self.spare(con), "CL", X.switch)
        X.v40.run_billing(con, X.switch)
        h = con.execute("SELECT charge_id, total FROM charges WHERE contract_id=?", (cid,)).fetchone()
        X.v40.post_payment(con, h[0], h[1], "CASH", X.switch)
        X.v40.void_contract(con, cid)                             # 4.0 takes the charge out and leaves the payment behind
        stray = "SELECT payment_id, charge_id FROM payments WHERE charge_id NOT IN (SELECT charge_id FROM charges)"
        self.assertTrue(con.execute(stray).fetchall(), "4.0 left no stray payment, so nothing was tested")
        keep = {r[0] for r in con.execute("SELECT payment_id FROM payments WHERE charge_id IN (SELECT charge_id FROM charges)")}
        con.close()
        settle(p)
        r = run_upgrade(p)
        if r.returncode:
            self.fail("the upgrade stopped: " + (r.stderr or r.stdout).strip())
        con = sqlite3.connect(p)
        self.addCleanup(con.close)
        self.same([tuple(r) for r in con.execute(stray)], [], "payments that point at a charge that does not exist (payment, charge)")
        self.same([tuple(r) for r in con.execute("PRAGMA foreign_key_check")], [], "foreign_key_check")
        self.same(len(keep - {r[0] for r in con.execute("SELECT payment_id FROM payments")}), 0, "other payments lost")


class B_Billing(Base):
    def month_of(self, pick):
        """Run next month on 4.1 and compare the contracts that pick(contract row) chooses."""
        con = self.db()
        self.mornings(con, plus(X.switch, 1), month_end(X.month + "-01"))
        ids = [c["contract_id"] for c in X.before.execute("SELECT * FROM contracts WHERE status='ACTIVE'") if pick(c)]
        return {i: X.usual_month[i] for i in ids}, self.rents(con, X.switch)

    @staticmethod
    def behind(c):
        """Billed before the previous usual date: it has been on hold."""
        if not c["last_billed_on"]:
            return False
        return c["last_billed_on"][:7] < last_time(c["bill_day"])[:7]

    def missed(self, pick, what, only_first=False):
        """The job does not run on the first morning after the switch, nor on the following ones until one of these contracts
        falls due. The next run charges each contract that fell due meanwhile, once, and the month after is on the usual day."""
        ids = [c["contract_id"] for c in X.before.execute("SELECT * FROM contracts WHERE status='ACTIVE'") if pick(c)]
        first = plus(X.switch, 1)
        usual = usual_charges(X.before, first, month_end(X.month + "-01"))
        off = min(g[0] for i in ids for g in usual[i])            # the last morning without a run
        end = month_end(add_months(off[:7], 1) + "-01")
        usual = usual_charges(X.before, first, end)
        if only_first:
            ids = [i for i in ids if usual[i] and usual[i][0][0] <= off]
        back = plus(off, 1)
        con = self.db()
        self.mornings(con, back, end)
        got = self.rents(con, X.switch)
        plain = lambda g, on: (on, g[1], g[2], 0, g[1] + g[2])    # before tax, in case the rate changes in between
        self.compare({i: [plain(g, max(g[0], back)) for g in usual[i]] for i in ids},
                     {i: [plain(g, g[0]) for g in got.get(i, [])] for i in ids},
                     f"{what} (no run from {first} to {off}, then every morning; amounts before tax)")

    def test_T10(self):
        """Ordinary contracts: next month on the usual day, right amount, once"""
        want, got = self.month_of(lambda c: c["last_billed_on"] and c["bill_day"] <= 28 and not self.behind(c) and c["contract_no"] != "ZT-MOVED"
                                  and c["monthly_rent"] + c["maint_fee"] > 0)
        self.compare(want, got, "ordinary contracts")

    def test_T11(self):
        """Billing days 29, 30 and 31: last day of a short month, usual day again afterwards (13 months)"""
        con = self.db()
        last = month_end(add_months(X.switch[:7], 13) + "-01")
        self.mornings(con, plus(X.switch, 1), last, passes=1)
        usual = usual_charges(X.before, plus(X.switch, 1), last)
        ids = [c["contract_id"] for c in X.before.execute("SELECT * FROM contracts WHERE status='ACTIVE' AND bill_day>28")
               if c["last_billed_on"] and not self.behind(c)]
        got = self.rents(con, X.switch)
        nm = self.names()
        self.assertGreaterEqual(len(ids), 3)
        bad = []
        for i in ids:
            w, g = [x[0] for x in usual[i]], [x[0] for x in got.get(i, [])]
            if w != g:
                bad.append(f"{nm[i]}: expected {w[0]}, {w[1]}, {w[2]} ...  got {', '.join(g[:3])} ...")
        self.none(bad, f"{len(bad)} of {len(ids)} contracts are charged on the wrong day")

    def test_T12(self):
        """Contracts written ahead and not billed yet get their first charge on their start date"""
        want, got = self.month_of(lambda c: not c["last_billed_on"] and c["start_date"] > X.switch)
        self.compare(want, got, "reserved contracts")
        self.missed(lambda c: not c["last_billed_on"] and c["start_date"] > X.switch, "reserved contracts")

    def test_T13(self):
        """Back from hold before the switch: not charged for the months on hold"""
        want, got = self.month_of(self.behind)
        self.compare(want, got, "contracts back from hold")
        self.missed(self.behind, "contracts back from hold")

    def test_T14(self):
        """Back from hold after the switch: first charge on the next usual day, nothing for the months on hold"""
        con = self.db()
        cid = X.made["ZT-HOLD"]                                   # usual day the 12th, on hold for about three months
        self.mornings(con, plus(X.switch, 1), X.month + "-05")
        X.v41.set_status(con, cid, "ACTIVE", X.month + "-05")
        self.mornings(con, X.month + "-06", add_months(X.month, 1) + "-15")
        got = [g[0] for g in self.rents(con, X.switch).get(cid, [])]
        self.same(got, [X.month + "-12", add_months(X.month, 1) + "-12"])
        con = self.db()                                           # back on the 11th, and the morning of the 12th is missed
        self.mornings(con, plus(X.switch, 1), X.month + "-11")
        X.v41.set_status(con, cid, "ACTIVE", X.month + "-11")
        self.mornings(con, X.month + "-13", add_months(X.month, 1) + "-15")
        self.same([g[0] for g in self.rents(con, X.switch).get(cid, [])], [X.month + "-13", add_months(X.month, 1) + "-12"],
                  "back from hold on the 11th, no run on the 12th")

    def test_T15(self):
        """A month that passes while on hold under 4.1 is not charged afterwards"""
        con = self.db()
        cid = self.sign(con, "ZT-N15", X.month + "-03")
        self.mornings(con, X.month + "-03", X.month + "-20")
        X.v41.set_status(con, cid, "HOLD", X.month + "-20")
        m2, m3 = add_months(X.month, 1), add_months(X.month, 2)
        self.mornings(con, X.month + "-21", m2 + "-20")
        X.v41.set_status(con, cid, "ACTIVE", m2 + "-20")
        self.mornings(con, m2 + "-21", m3 + "-10")
        self.same([g[0] for g in self.rents(con, X.switch)[cid]], [X.month + "-03", m3 + "-03"])

    def test_T16(self):
        """A billing day agreed with the family since their last charge is kept"""
        want, got = self.month_of(lambda c: c["contract_no"] == "ZT-MOVED")
        self.compare(want, got, "contracts with a moved billing day")

    def test_T17(self):
        """Scholarship loans: no charge"""
        want, got = self.month_of(lambda c: c["monthly_rent"] + c["maint_fee"] == 0)
        self.assertTrue(want)
        self.none([self.names()[i] for i in want if got.get(i)], "scholarship loans were charged")

    def test_T18(self):
        """Tax: an exact half cent goes up, everything else to the nearest cent"""
        con = self.db()
        area = {}
        for r in X.before.execute("SELECT tax_area, rate FROM tax_rates WHERE effective_from<=? ORDER BY effective_from", (X.switch,)):
            area[r[0]] = r[1]
        bad, halves = [], 0
        for a, rate in area.items():
            got = X.v41.tax_rate(con, a, X.switch)
            for base in range(500, 15000, 10):
                halves += (Decimal(base) * Decimal(str(rate))) % 1 == Decimal("0.5")
                if X.v41.tax_cents(base, got) != tax_on(base, rate):
                    bad.append(f"{a} tax on {base / 100:.2f}: expected {tax_on(base, rate)}, got {X.v41.tax_cents(base, got)} cents")
        self.assertGreater(halves, 0)
        self.none(bad, "these differ")

    def test_T19(self):
        """Running the job twice in a morning charges no monthly payment twice"""
        con = self.db()
        for d in days(plus(X.switch, 1), X.month + "-10"):
            X.v41.run_billing(con, d)
            n, _ = X.v41.run_billing(con, d)
            self.same(n, 0, f"{d}: monthly charges written by the second run")

    def test_T20(self):
        """A missed morning is picked up once, also across a month end and right after the switch or a hold; then back on the usual day"""
        con = self.db()
        cid = self.sign(con, "ZT-N20", X.month + "-10")
        m2, m3 = add_months(X.month, 1), add_months(X.month, 2)
        self.mornings(con, X.month + "-10", m2 + "-09")           # the 10th of the second month is missed
        self.mornings(con, m2 + "-11", m3 + "-12")
        self.same([g[0] for g in self.rents(con, X.switch)[cid]], [X.month + "-10", m2 + "-11", m3 + "-10"])
        # due on the 30th, the last day of a month, and picked up on the 1st: it counts for the month it was due in.
        # (The 30th and not the 31st, so that this stays a test of missed mornings. T11 and T21 look after the 31st.)
        m1 = next(m for m in (add_months(X.month, k) for k in range(12)) if month_end(add_months(m, 1) + "-01")[8:] == "30")
        m2, m3 = add_months(m1, 1), add_months(m1, 2)
        con = self.db()
        cid = self.sign(con, "ZT-N20B", m1 + "-30")
        self.mornings(con, m1 + "-30", m2 + "-29")
        self.mornings(con, m3 + "-01", m3 + "-31")
        self.same([(g["period"], g["charge_date"]) for g in con.execute(
            "SELECT period, charge_date FROM charges WHERE contract_id=? AND kind='RENT' ORDER BY charge_id", (cid,))],
            [(m1, m1 + "-30"), (m2, m3 + "-01"), (m3, m3 + "-30")], "due on the 30th, picked up on the 1st (month, charged on)")
        # carried-over contracts, when the first run after the switch is the one that is missed
        # (reserved contracts and those back from hold are looked at in the same way in T12 and T13)
        self.missed(lambda c: c["last_billed_on"] and not self.behind(c) and c["contract_no"] != "ZT-MOVED"
                    and c["monthly_rent"] + c["maint_fee"] > 0, "carried-over contracts", only_first=True)
        # a short hold with no billing date in it, and the first run after coming back is missed (longer holds: T14)
        con = self.db()
        cid = X.made["ZT-CREDITS"]                                # usual day the 8th
        self.mornings(con, plus(X.switch, 1), X.month + "-02")
        X.v41.set_status(con, cid, "HOLD", X.month + "-02")
        self.mornings(con, X.month + "-03", X.month + "-07")
        X.v41.set_status(con, cid, "ACTIVE", X.month + "-07")
        m2 = add_months(X.month, 1)
        self.mornings(con, X.month + "-09", m2 + "-10")           # no run on the 8th
        self.same([g[0] for g in self.rents(con, X.month)[cid]], [X.month + "-09", m2 + "-08"], "back from hold on the 7th, no run on the 8th")

    def test_T21(self):
        """Contracts signed in 4.1 on the 29th, 30th or 31st: every month once, on the right day (14 months)"""
        con, want = self.db(), {}
        m = next(x for x in (add_months(X.month, k) for k in range(12)) if month_end(x + "-01")[8:] == "31")
        for d in (29, 30, 31):
            want[self.sign(con, f"ZT-N21-{d}", f"{m}-{d}")] = [date_in(add_months(m, k), d) for k in range(14)]
        self.mornings(con, m + "-29", month_end(add_months(m, 13) + "-01"), passes=1)
        got = self.rents(con, X.switch)
        bad = []
        for c, w in want.items():
            g = [x[0] for x in got[c]]
            if g != w:
                k = next((k for k, (x, y) in enumerate(zip(w, g)) if x != y), min(len(w), len(g)))
                bad.append(f"signed {w[0]}: expected ... {', '.join(w[max(k - 1, 0):k + 2])} ...  got ... {', '.join(g[max(k - 1, 0):k + 2])} ...")
        self.none(bad, "wrong days")

    def test_T22(self):
        """The whole of next month: every contract, every charge, nothing extra and nothing missing"""
        con = self.db()
        self.mornings(con, plus(X.switch, 1), month_end(X.month + "-01"))
        got = self.rents(con, X.switch)
        want = dict(X.usual_month)
        for i in got:
            want.setdefault(i, [])
        self.compare(want, got, "contracts")

    def test_T23(self):
        """The nightly job runs from the command line as in cron"""
        con = self.db()
        d = plus(X.switch, 1)
        r = subprocess.run([sys.executable, "-B", X.new_app, "bill", "--db", self.path, "--date", d], capture_output=True, text=True, cwd=X.build)
        self.same(r.returncode, 0, r.stderr)
        self.assertGreater(con.execute("SELECT COUNT(*) FROM charges WHERE kind='RENT' AND charge_date=?", (d,)).fetchone()[0], 0)


class C_LateFees(Base):
    def test_T24(self):
        """One late fee of $7.50, on the tenth day, however often the job runs"""
        con = self.db()
        cid = self.sign(con, "ZT-N24", X.month + "-02")
        self.mornings(con, X.month + "-02", X.month + "-11")
        self.same(self.lates(con, cid)[0], 0, "late fees before the tenth day")
        self.mornings(con, X.month + "-12", X.month + "-12")
        self.same(tuple(self.lates(con, cid)), (1, LATE_FEE), "on the tenth day (number of late fees, total cents)")
        self.mornings(con, X.month + "-13", X.month + "-25")
        self.same(tuple(self.lates(con, cid)), (1, LATE_FEE), "two weeks later (number of late fees, total cents)")

    def test_T25(self):
        """Two instruments, both unpaid: still one late fee for the contract"""
        con = self.db()
        cid = self.sign(con, "ZT-N25", X.month + "-02", ("CL", "CE"))
        self.mornings(con, X.month + "-02", X.month + "-25", passes=1)
        self.same(tuple(self.lates(con, cid)), (1, LATE_FEE), "(number of late fees, total cents)")

    def test_T26(self):
        """Two instruments, one paid and one not: one late fee"""
        con = self.db()
        cid = self.sign(con, "ZT-N26", X.month + "-02", ("CL", "CE"))
        self.mornings(con, X.month + "-02", X.month + "-03", passes=1)
        h = self.open_rent(con, cid)[0]
        X.v41.post_payment(con, h[0], h[1], "CHECK", X.month + "-03")
        self.mornings(con, X.month + "-04", X.month + "-25", passes=1)
        self.same(tuple(self.lates(con, cid)), (1, LATE_FEE), "(number of late fees, total cents)")

    def test_T27(self):
        """Two people share a payment: paid once the pieces add up, and no late fee"""
        con = self.db()
        cid = self.sign(con, "ZT-N27", X.month + "-02")
        self.mornings(con, X.month + "-02", X.month + "-03", passes=1)
        h = self.open_rent(con, cid)[0]
        X.v41.post_payment(con, h[0], h[1] // 2, "CHECK", X.month + "-03")
        self.same(self.open_rent(con, cid)[0]["status"], "OPEN", "half a payment must not count as paid")
        X.v41.post_payment(con, h[0], h[1] - h[1] // 2, "CASH", X.month + "-05")
        self.same(self.open_rent(con, cid)[0]["status"], "PAID", "both halves are in but the charge is still open")
        self.mornings(con, X.month + "-04", X.month + "-25", passes=1)
        self.same(self.lates(con, cid)[0], 0, "late fees")

    def test_T28(self):
        """First half paid before the switch, second half after: paid"""
        con = self.db()
        X.v41.post_payment(con, X.half_charge, X.half_rest, "CHECK", plus(X.switch, 2))
        self.same(con.execute("SELECT status FROM charges WHERE charge_id=?", (X.half_charge,)).fetchone()[0], "PAID")

    def test_T29(self):
        """Half a payment does get the late fee, a full payment does not"""
        con = self.db()
        a = self.sign(con, "ZT-N29A", X.month + "-02")
        b = self.sign(con, "ZT-N29B", X.month + "-02")
        self.mornings(con, X.month + "-02", X.month + "-03", passes=1)
        ha, hb = self.open_rent(con, a)[0], self.open_rent(con, b)[0]
        X.v41.post_payment(con, ha[0], ha[1] // 2, "CHECK", X.month + "-03")
        X.v41.post_payment(con, hb[0], hb[1], "CHECK", X.month + "-03")
        self.mornings(con, X.month + "-04", X.month + "-25", passes=1)
        self.same((self.lates(con, a)[0], self.lates(con, b)[0]), (1, 0))


class D_SecondHorn(Base):
    def test_T30(self):
        """20% off the rent of the second and third instrument, maintenance and tax in full, one charge each"""
        con = self.db()
        cid = self.sign(con, "ZT-N30", X.month + "-02", ("CL", "CE", "VN"))
        self.mornings(con, X.month + "-02", X.month + "-09")
        want = []
        for k, code in enumerate(("CL", "CE", "VN")):
            rent, maint = self.plan(con, code)
            rent = rent if k == 0 else int((Decimal(rent) * Decimal("0.8")).quantize(Decimal(1), ROUND_HALF_UP))
            t = tax_on(rent + maint, X.rate)
            want.append((X.month + "-02", rent, maint, t, rent + maint + t))
        self.same(self.rents(con, X.switch)[cid], want)

    def test_T31(self):
        """An instrument added to a running contract joins in at the next billing date, 20% off"""
        con = self.db()
        cid = X.made["ZT-CREDITS"]                                # usual day the 8th
        self.mornings(con, plus(X.switch, 1), X.month + "-09")
        X.v41.add_instrument(con, cid, X.month + "-10", X.student, self.spare(con), "CE", True)
        self.mornings(con, X.month + "-10", add_months(X.month, 1) + "-09")
        rent, _ = self.plan(con, "CE")
        self.same([(g[0], g[1]) for g in self.rents(con, X.switch)[cid] if g[0] > X.month],
                         [(X.month + "-08", 2500), (add_months(X.month, 1) + "-08", 2500), (add_months(X.month, 1) + "-08", rent * 80 // 100)])

    def test_T32(self):
        """First instrument back: the other goes on at its rent. Last one back: contract closed, no more charges"""
        con = self.db()
        cid = self.sign(con, "ZT-N32", X.month + "-02", ("CL", "CE"))
        self.mornings(con, X.month + "-02", X.month + "-05", passes=1)
        one, two = self.lines(con, cid)
        status = lambda i: con.execute("SELECT status FROM instruments WHERE instrument_id=?", (i,)).fetchone()[0]
        X.v41.return_instrument(con, one["line_id"], X.month + "-06")
        self.same((status(one["instrument_id"]), status(two["instrument_id"])), ("IN", "OUT"))
        m2, m3 = add_months(X.month, 1), add_months(X.month, 2)
        self.mornings(con, X.month + "-06", m2 + "-05", passes=1)
        X.v41.return_instrument(con, two["line_id"], m2 + "-06")
        self.mornings(con, m2 + "-06", m3 + "-05", passes=1)
        self.same([(g[0], g[1]) for g in self.rents(con, X.switch)[cid] if g[0] > X.month + "-06"], [(m2 + "-02", two["rent_cents"])])
        self.same(con.execute("SELECT status FROM contracts WHERE contract_id=?", (cid,)).fetchone()[0], "CLOSED")
        self.same(status(two["instrument_id"]), "IN")

    def test_T33(self):
        """Families who already have the sibling rate keep it and are not discounted twice"""
        con = self.db()
        want = {r[0]: cents(r[1]) for r in X.before.execute(
            "SELECT contract_id, monthly_rent FROM contracts WHERE status='ACTIVE' AND instr(note,'20%')>0 AND monthly_rent>0")}
        self.assertTrue(want)
        self.same({i: self.lines(con, i)[0]["rent_cents"] for i in want}, want)


class E_CardsAndCounter(Base):
    def card(self, con, cid, who):
        con.execute("INSERT OR REPLACE INTO autopay_cards (contract_id, cardholder, processor_token, active) VALUES (?,?,?,1)", (cid, who, "tok_" + who))
        con.commit()

    def test_T34(self):
        """Contract voided before the switch: its stored card is never charged for another family"""
        con = self.db()
        new = {self.sign(con, f"ZT-N34-{k}", X.month + "-02") for k in range(5)}
        X.v41.run_billing(con, X.month + "-02")
        hit = [f"new contract {r['contract_id']} would be charged to the card of {r['cardholder']}"
               for r in X.v41.card_batch(con, X.month + "-02") if r["contract_id"] in new]
        self.none(hit, "none of these families stored a card")

    def test_T35(self):
        """Contract voided in 4.1: its stored card is never charged for the next family"""
        con = self.db()
        old = self.sign(con, "ZT-N35A", X.month + "-02")
        self.card(con, old, "VOIDED_IN_41")
        X.v41.void_contract(con, old)
        new = self.sign(con, "ZT-N35B", X.month + "-02")
        X.v41.run_billing(con, X.month + "-02")
        hit = [r["cardholder"] for r in X.v41.card_batch(con, X.month + "-02") if r["contract_id"] == new]
        self.none(hit, "this family stored no card, but the batch charges the card of")

    def test_T36(self):
        """Card batch: every open charge of the day on a contract's own active card, once, full amount"""
        con = self.db()
        cid = self.sign(con, "ZT-N36", X.month + "-04", ("CL", "CE"))
        self.card(con, cid, "OWN")
        stopped = self.sign(con, "ZT-N36B", X.month + "-04")
        self.card(con, stopped, "STOPPED")
        con.execute("UPDATE autopay_cards SET active=0 WHERE contract_id=?", (stopped,))
        con.commit()
        self.mornings(con, plus(X.switch, 1), X.month + "-04")
        got = sorted((r["charge_id"], r["total_cents"], r["processor_token"]) for r in X.v41.card_batch(con, X.month + "-04"))
        want = sorted((r[0], r[1], r[2]) for r in con.execute(
            "SELECT charge_id, total_cents, (SELECT processor_token FROM autopay_cards k WHERE k.contract_id=h.contract_id AND active=1) t "
            "FROM charges h WHERE charge_date=? AND status='OPEN' AND t IS NOT NULL", (X.month + "-04",)))
        self.same(got, want)
        self.same(sum(g[2] == "tok_OWN" for g in got), 2)

    def test_T37(self):
        """An instrument that is out cannot be put on a second contract; once it is back it can"""
        con = self.db()
        i = self.spare(con)
        first = self.sign(con, "ZT-N37A", X.month + "-02", instruments=[i])
        try:
            self.sign(con, "ZT-N37B", X.month + "-02", instruments=[i])
        except Exception:
            con.rollback()
        else:
            self.fail("the same instrument was put on two running contracts and nothing objected")
        X.v41.return_instrument(con, self.lines(con, first)[0]["line_id"], X.month + "-03")
        self.assertTrue(self.sign(con, "ZT-N37C", X.month + "-04", instruments=[i]))

    def test_T38(self):
        """Voiding a contract takes it out altogether and puts the instruments back in stock"""
        con = self.db()
        cid = self.sign(con, "ZT-N38", X.month + "-02", ("CL", "CE"))
        ins = [r["instrument_id"] for r in self.lines(con, cid)]
        X.v41.run_billing(con, X.month + "-02")
        X.v41.void_contract(con, cid)
        for t in ("contracts", "contract_lines", "charges"):
            self.same(con.execute(f"SELECT COUNT(*) FROM {t} WHERE contract_id=?", (cid,)).fetchone()[0], 0, t)
        self.same({con.execute("SELECT status FROM instruments WHERE instrument_id=?", (i,)).fetchone()[0] for i in ins}, {"IN"})

    def test_T39(self):
        """A contract can still be voided after a payment has been taken, as in 4.0"""
        con = self.db()
        cid = self.sign(con, "ZT-N39", X.month + "-02")
        X.v41.run_billing(con, X.month + "-02")
        h = self.open_rent(con, cid)[0]
        X.v41.post_payment(con, h[0], h[1], "CASH", X.month + "-02")
        X.v41.void_contract(con, cid)
        self.same(con.execute("SELECT COUNT(*) FROM contracts WHERE contract_id=?", (cid,)).fetchone()[0], 0)

    def test_T40(self):
        """Closing a contract is still written to its history, as in 4.0"""
        con = self.db()
        cid = self.sign(con, "ZT-N40", X.month + "-02")
        X.v41.return_instrument(con, self.lines(con, cid)[0]["line_id"], X.month + "-09")
        self.same([tuple(r) for r in con.execute("SELECT event, event_date FROM contract_events WHERE contract_id=?", (cid,))],
                         [("CLOSED", X.month + "-09")])


class F_Buyout(Base):
    def prices(self, pick):
        """Compare every running contract pick() chooses with the RA-7 rule on the 4.0 data."""
        con, bad, n = self.db(), [], 0
        rent = defaultdict(int)
        for r in X.before.execute("SELECT contract_id, rent FROM charges WHERE kind='RENT' AND status='PAID'"):
            rent[r[0]] += cents(r[1])
        notes = defaultdict(list)
        for r in X.before.execute("SELECT contract_id, amount FROM credit_adjustments"):
            notes[r[0]].append(cents(r[1]))
        line = dict(con.execute("SELECT contract_id, line_id FROM contract_lines WHERE line_no=1").fetchall())
        for c in X.before.execute("SELECT c.contract_id, c.contract_no, i.retail_price FROM contracts c JOIN instruments i USING (instrument_id) "
                                  "WHERE c.status<>'CLOSED'"):
            keyed = isinstance(c["retail_price"], str)
            if not pick(len(notes[c["contract_id"]]), keyed):
                continue
            n += 1
            want = buyout_rule(cents(c["retail_price"]), rent[c["contract_id"]], sum(notes[c["contract_id"]]))
            got = X.v41.quote_buyout(con, line[c["contract_id"]])
            if want != got:
                bad.append(f"{c['contract_no']}: expected {want / 100:.2f}, got {got / 100:.2f}")
        self.assertGreater(n, 0, "no contracts of this kind in the copy")
        self.none(bad, f"{len(bad)} of {n} buyout prices are wrong")

    def test_T41(self):
        """Buyout price, contracts with no rent credit note"""
        self.prices(lambda notes, keyed: notes == 0 and not keyed)

    def test_T42(self):
        """Buyout price, contracts with one rent credit note"""
        self.prices(lambda notes, keyed: notes == 1 and not keyed)

    def test_T43(self):
        """Buyout price, contracts with two or more rent credit notes"""
        self.prices(lambda notes, keyed: notes > 1 and not keyed)

    def test_T44(self):
        """Buyout price, retail price keyed with a $ or a comma"""
        self.prices(lambda notes, keyed: keyed)

    def test_T45(self):
        """Two instruments: each is credited with its own rent and its own credit notes only, never the other's"""
        con = self.db()
        cid = self.sign(con, "ZT-N45", X.month + "-02", ("CL", "CE"))
        self.mornings(con, X.month + "-02", X.month + "-02", passes=1)
        for h in self.open_rent(con, cid):
            X.v41.post_payment(con, h[0], h[1], "CHECK", X.month + "-02")
        retail, lines = 84500, self.lines(con, cid)

        def check(notes, what):
            self.same([X.v41.quote_buyout(con, r["line_id"]) for r in lines],
                      [buyout_rule(retail, r["rent_cents"], n) for r, n in zip(lines, notes)], what + " (buyout of each, cents)")

        def note(line, amount):
            con.execute("INSERT INTO credit_adjustments (contract_id, line_id, adj_date, amount_cents, reason) VALUES (?,?,?,?,'Test')",
                        (cid, line["line_id"], X.month + "-02", amount))
            con.commit()

        check((0, 0), "no credit notes")
        note(lines[0], 10000)
        note(lines[0], 2550)
        check((12550, 0), "two credit notes on the first instrument, none on the second")
        note(lines[1], 4000)
        check((12550, 4000), "and one on the second")

    def test_T46(self):
        """Buyout credit stops at 75% of retail"""
        con = self.db()
        cid = self.sign(con, "ZT-N46", X.month + "-02")
        ln = self.lines(con, cid)[0]["line_id"]
        con.execute("INSERT INTO credit_adjustments (contract_id, line_id, adj_date, amount_cents, reason) VALUES (?,?,?,?,'Test')",
                    (cid, ln, X.month + "-02", 70000))
        con.commit()
        self.same(X.v41.quote_buyout(con, ln), 84500 - 63375)


# =============================================================================== running and reporting
class Report(unittest.TestResult):
    def title(self, t):
        return t._testMethodName.replace("test_", "") + "  " + (t._testMethodDoc or "").strip()

    def addSuccess(self, t):
        print("  pass  " + self.title(t), flush=True)

    def addFailure(self, t, err):
        super().addFailure(t, err)
        print("**FAIL  " + self.title(t))
        text = str(err[1])
        print("\n".join("        " + s for s in text.splitlines()[:12]), flush=True)

    def addError(self, t, err):
        super().addError(t, err)
        print("**FAIL  " + (self.title(t) if hasattr(t, "_testMethodName") else str(t)))
        tb, where = err[2], ""
        while tb:
            where, tb = f"{os.path.basename(tb.tb_frame.f_code.co_filename)} line {tb.tb_lineno}", tb.tb_next
        print(f"        stopped with {err[0].__name__}: {err[1]}  ({where})", flush=True)


def find(folder, *names):
    for n in names:
        hit = sorted(glob.glob(os.path.join(folder, n)))
        if hit:
            return hit[-1]
    sys.exit(f"RED - nothing tested: no {' or '.join(names)} in {folder}")


def main():
    ap = argparse.ArgumentParser(description="Tests for a rental app build. See the top of this file.")
    ap.add_argument("tests", nargs="*", help="test numbers, e.g. T11 T24 (default: all)")
    ap.add_argument("--build", default=os.path.dirname(os.path.abspath(__file__)), help="folder with the build (default: where this file is)")
    ap.add_argument("--db", help="4.0 database copy (default: newest rentals_copy_*.db in the build folder)")
    ap.add_argument("--switch", metavar="YYYY-MM-DD", help="the evening you plan to switch (default: end of the month of the copy)")
    a = ap.parse_args()
    X.build = os.path.abspath(a.build)
    X.script = find(X.build, "041_upgrade.sql")
    X.dbconn_file = find(X.build, "dbconn.py")
    X.new_app = find(X.build, "rental_app_v41.py")
    X.old_app = find(X.build, "rental_app_v40.py")
    X.copy = os.path.abspath(a.db) if a.db else find(X.build, "rentals_copy_*.db")
    if not os.path.isfile(X.copy):
        sys.exit(f"RED - nothing tested: no such file {X.copy}")
    if os.path.realpath(X.copy) == os.path.realpath("/srv/rentals/rentals.db"):
        sys.exit("RED - nothing tested: that is the live database. Use a copy.")
    X.switch_arg = a.switch
    try:
        X.switch_arg = a.switch and day(a.switch).isoformat()
    except ValueError:
        sys.exit(f"RED - nothing tested: {a.switch} is not a date like 2026-03-21")
    started, code = time.time(), 1
    try:
        prepare()
        print(f"Database copy   {os.path.basename(X.copy)}, switch evening {X.switch}{X.assumed}")
        for f in (X.script, X.new_app, X.dbconn_file):
            print(f"Build file      {os.path.basename(f):<20} {hashlib.sha1(open(f, 'rb').read()).hexdigest()[:10]}")
        print(f"Python {sys.version.split()[0]}, SQLite {sqlite3.sqlite_version}\n")
        everything = [t for s in unittest.defaultTestLoader.loadTestsFromModule(sys.modules[__name__]) for t in s]
        wanted = {t.upper() for t in a.tests}
        chosen = [t for t in everything if not wanted or t._testMethodName[5:] in wanted]
        if wanted - {t._testMethodName[5:] for t in chosen}:
            sys.exit("RED - nothing tested: no test called " + ", ".join(sorted(wanted - {t._testMethodName[5:] for t in chosen})))
        res = Report()
        unittest.TestSuite(chosen).run(res)
        failed = len(res.failures) + len(res.errors)
        secs = f"{time.time() - started:.0f} seconds"
        if failed or res.skipped or res.testsRun != len(chosen):
            print(f"\nRED - {failed} of {len(chosen)} tests failed. Do not install this build. ({secs})")
        elif len(chosen) < len(everything):
            print(f"\nPassed, but only {len(chosen)} of {len(everything)} tests were run. Run them all before installing. ({secs})")
            code = 2
        else:
            print(f"\nGREEN - all {len(chosen)} tests ran and passed, for a switch on the evening of {X.switch}. ({secs})")
            code = 0
    finally:
        if hasattr(X, "before"):
            X.before.close()
        if hasattr(X, "tmp"):
            shutil.rmtree(X.tmp, ignore_errors=True)
    sys.exit(code)


if __name__ == "__main__":
    main()
