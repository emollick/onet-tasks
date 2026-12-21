#!/usr/bin/env python3
"""
test_cr0417.py - release test for dwload 2.6.0 (CR-0417, price plan and route history)

Sets up and runs every case on the Test Cases tab of the QA-07 record. The build is
a parameter, so the same cases run on rc1, rc2 and later. Python 3.9+, nothing to install.

    python test_cr0417.py --build dwload_2_6_0_rc1.py --baseline dwload_2_5_3.py
                          --db dw_qa.db --work qa_run_rc1

  --build     loader under test
  --baseline  loader now in production, for the regression cases
  --db        clean QA database. It is only ever copied, never written to.
  --work      folder for the working copies and results. Must be new or empty.
  --only      run some cases only, for example --only TC-15,TC-28
  --run-date  date to put in the Run date column (default: today)

What you get in the --work folder
  results.csv   one row per case, same columns in the same order as the Test Cases tab
  TC-nn.db      the database each case left behind, for looking into a failure
  week.db       clean copy, upgraded, nights of 8 to 12 June loaded with --build
  base.db       clean copy, the same five nights loaded with --baseline

Exit code 0 = all cases passed, 1 = at least one case failed.

How expected results are worked out
  They do not come from the build. class Expected below applies CR-0417 version 3 to the
  landing rows in plain Python. It is itself checked against the baseline loader before
  any case runs: both must agree on every customer's present values and on every count
  that the CR does not change. If they disagree the script stops.

Defect ID column
  A failed case shows the defect it was logged under for rc1. If a case that passed on
  rc1 fails on a later build it shows "new": log it as a new defect. Likewise, check that
  a case still failing is failing for the same reason before reusing the old number.

Rows made up for a case use real account numbers from dim_customer, except new accounts,
which are 990xx. Made-up tickets are 99xxxx. Nothing here changes the loader.
"""
import argparse
import csv
import datetime as dt
import hashlib
import shutil
import sqlite3
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

LOW, HIGH = "1900-01-01", "9999-12-31"
WEEK = ["2026-06-08", "2026-06-09", "2026-06-10", "2026-06-11", "2026-06-12"]
OVERWRITE = ["customer_name", "address", "city", "zip", "phone", "tank_gal", "status_cd", "credit_hold"]
HISTORY = ["price_plan_cd", "route_cd"]
LAND = ["customer_no", "customer_name", "address", "city", "zip", "phone", "price_plan_cd",
        "route_cd", "tank_gal", "status_cd", "credit_hold", "open_dt"]
A = None          # command line arguments, set in main()


# ------------------------------------------------------------------ helpers

def day_before(d):
    return (dt.date.fromisoformat(d) - dt.timedelta(days=1)).isoformat()


def ro(path):
    con = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    con.row_factory = sqlite3.Row
    return con


def shown(v):
    return "blank" if v is None else str(v)


def some(items, n=6):
    """Short list for the Actual column: the first n items, then how many more."""
    items = [str(i) for i in items]
    return ", ".join(items[:n]) + (f" and {len(items) - n} more" if len(items) > n else "")


class Box:
    """A working copy of the clean QA database, plus the commands a case needs."""

    def __init__(self, name, upgrade=True, build=None):
        self.path = A.work / f"{name}.db"
        shutil.copyfile(A.db, self.path)
        self.build = build or A.build
        if upgrade:
            self.must("upgrade")

    def run(self, *args):
        r = subprocess.run([sys.executable, str(self.build), args[0], "--db", str(self.path), *args[1:]],
                           capture_output=True, text=True)
        text = (r.stdout + r.stderr).strip()
        return r.returncode, text.splitlines()[-1] if text else ""

    def must(self, *args):
        rc, msg = self.run(*args)
        if rc != 0:
            raise RuntimeError(f"{' '.join(args)} gave exit code {rc}: {msg}")
        return msg

    def load(self, *dates):
        for d in dates:
            self.must("load", "--date", d)

    def q(self, sql, args=()):
        con = ro(self.path)
        try:
            return [dict(r) for r in con.execute(sql, args)]
        finally:
            con.close()

    def write(self, sql, args=()):
        con = sqlite3.connect(self.path)
        con.execute(sql, args)
        con.commit()
        con.close()

    def customer(self, extract_dt, customer_no, ts=None, like="20166", **changes):
        """Landing row for an account: its values on the clean database, with changes.
        A new account takes its other values from account `like`."""
        known = clean().present(customer_no)
        row = {f: (known or clean().present(like))[f] for f in LAND}
        row["customer_no"] = customer_no
        if not known:
            row.update(customer_name="QA Test Account", open_dt=extract_dt)
        row.update(changes)
        cols = ["extract_dt"] + LAND + ["last_mod_ts"]
        vals = [extract_dt] + ["" if row[f] is None and f != "tank_gal" else row[f] for f in LAND]
        vals.append(ts or f"{extract_dt} 12:00:00")
        self.write(f"INSERT INTO land_customer ({','.join(cols)}) VALUES ({','.join('?' * len(cols))})", vals)

    def ticket(self, extract_dt, ticket_no, customer_no, delivery_dt, gallons=200.0):
        self.write("INSERT INTO land_delivery VALUES (?,?,?,?,'ENID','117',?,1.9,0.9)",
                   (extract_dt, ticket_no, customer_no, delivery_dt, gallons))

    def versions(self, customer_no):
        return self.q("SELECT * FROM dim_customer WHERE customer_no = ? ORDER BY eff_from", (customer_no,))

    def attached(self, ticket_no):
        """Version a ticket sits on, as (customer_key, text)."""
        r = self.q("""SELECT f.customer_key k, d.customer_no n, d.price_plan_cd p, d.route_cd r, d.eff_from a, d.eff_to b
                      FROM fact_delivery f LEFT JOIN dim_customer d ON d.customer_key = f.customer_key
                      WHERE f.ticket_no = ?""", (ticket_no,))
        if not r:
            return None, f"{ticket_no} not loaded"
        r = r[0]
        if r["k"] == -1:
            return -1, f"{ticket_no} on key -1 (unknown account)"
        return r["k"], f"{ticket_no} on key {r['k']} ({shown(r['p'])}/{shown(r['r'])}, {r['a']} to {r['b']})"

    def dump(self, *tables):
        con = ro(self.path)
        try:
            return {t: sorted(map(tuple, con.execute(f"SELECT * FROM {t}")), key=repr) for t in tables}
        finally:
            con.close()

    def fingerprint(self):
        """Hash of everything in the file: structure and all rows."""
        con = ro(self.path)
        try:
            return hashlib.sha256("\n".join(con.iterdump()).encode()).hexdigest()
        finally:
            con.close()

    def counts(self):
        return " / ".join(f"{self.q(f'SELECT COUNT(*) n FROM {t}')[0]['n']:,}"
                          for t in ("dim_customer", "fact_delivery", "load_audit"))

    def last_audit(self):
        return self.q("SELECT * FROM load_audit ORDER BY run_id DESC LIMIT 1")[0]


def ver_text(rows):
    return "; ".join(f"key {r['customer_key']} {shown(r['price_plan_cd'])}/{shown(r['route_cd'])} "
                     f"{r['eff_from']} to {r['eff_to']} {r['current_flag']}" for r in rows)


def shape(rows):
    return [(r["price_plan_cd"], r["route_cd"], r["eff_from"], r["eff_to"], r["current_flag"]) for r in rows]


# ------------------------------------------------------------------ expected results, from the CR

class Expected:
    """CR-0417 R2 to R12 worked out from the landing rows without using the loader's SQL."""

    def __init__(self, path):
        con = ro(path)
        self.cust = {}                      # customer_no -> list of versions, oldest first
        for r in con.execute("SELECT * FROM dim_customer ORDER BY customer_key"):
            self.cust[r["customer_no"]] = [dict({f: r[f] for f in LAND}, key=r["customer_key"],
                                                eff_from=LOW, eff_to=HIGH)]
        self.fact = {}                      # ticket_no -> (customer_no, eff_from)
        self.seen = {r[0] for r in con.execute("SELECT ticket_no FROM fact_delivery")}
        self.audit, self.changed, self.updated = {}, {}, {}
        con.close()

    def present(self, customer_no):
        v = self.cust.get(customer_no)
        return v[-1] if v else None

    @staticmethod
    def tidy(r):
        out = {}
        for f in LAND:
            v = r[f]
            if isinstance(v, str):
                v = v.strip()
                if f in ("price_plan_cd", "route_cd", "status_cd", "credit_hold"):
                    v = v.upper()
                v = v or None
            out[f] = v
        return out

    def load(self, path, d):
        con = ro(path)
        land = con.execute("SELECT * FROM land_customer WHERE extract_dt = ? ORDER BY last_mod_ts", (d,)).fetchall()
        tickets = con.execute("SELECT * FROM land_delivery WHERE extract_dt = ?", (d,)).fetchall()
        con.close()
        latest = {}
        for r in land:                      # R9: later last_mod_ts replaces earlier
            latest[r["customer_no"].strip()] = self.tidy(r)
        new, changed, updated = [], [], []
        for no, row in latest.items():
            vs = self.cust.get(no)
            if vs is None:                  # R2
                self.cust[no] = [dict(row, key=None, eff_from=LOW, eff_to=HIGH)]
                new.append(no)
                continue
            cur = vs[-1]
            if any(cur[f] != row[f] for f in OVERWRITE):        # R5, R12
                updated.append(no)
                for v in vs:
                    v.update({f: row[f] for f in OVERWRITE})
            if any(cur[f] != row[f] for f in HISTORY):          # R3, R4
                changed.append(no)
                cur["eff_to"] = day_before(d)
                vs.append(dict(cur, key=None, eff_from=d, eff_to=HIGH, **{f: row[f] for f in HISTORY}))
        loaded = unknown = 0
        for t in tickets:                   # R7, R8
            if t["ticket_no"] in self.seen:
                continue
            self.seen.add(t["ticket_no"])
            loaded += 1
            no = (t["customer_no"] or "").strip()
            hit = [v for v in self.cust.get(no, []) if v["eff_from"] <= t["delivery_dt"] <= v["eff_to"]]
            self.fact[t["ticket_no"]] = (no, hit[0]["eff_from"]) if hit else None
            unknown += not hit
        self.changed[d], self.updated[d] = changed, updated
        self.audit[d] = dict(cust_read=len(land), cust_new=len(new), cust_new_version=len(changed),
                             cust_updated=len(updated), tkt_read=len(tickets), tkt_loaded=loaded, tkt_unknown=unknown)


_shared = {}      # things worked out or loaded once and then only read


def clean():
    """Customers as they stand on the clean database."""
    if "clean" not in _shared:
        _shared["clean"] = Expected(A.db)
    return _shared["clean"]


def expected_week():
    """Expected position after the five nights."""
    if "expected" not in _shared:
        e = Expected(A.db)
        for d in WEEK:
            e.load(A.db, d)
        _shared["expected"] = e
    return _shared["expected"]


def week():
    if "week" not in _shared:
        b = Box("week")
        b.load(*WEEK)
        _shared["week"] = b
    return _shared["week"]


def base():
    if "base" not in _shared:
        b = Box("base", upgrade=False, build=A.baseline)
        b.load(*WEEK)
        _shared["base"] = b
    return _shared["base"]


def check_expected():
    """Stop if the expected-result code and the production loader disagree where they must not."""
    e, b = expected_week(), base()
    have = {r["customer_no"]: {f: r[f] for f in LAND} for r in b.q("SELECT * FROM dim_customer")}
    want = {no: {f: vs[-1][f] for f in LAND} for no, vs in e.cust.items()}
    bad = [no for no in want if want[no] != have.get(no)] + [no for no in have if no not in want]
    for a in b.q("SELECT * FROM load_audit WHERE business_dt >= ?", (WEEK[0],)):
        x = e.audit[a["business_dt"]]
        bad += [f"{a['business_dt']} {c}" for c in ("cust_read", "cust_new", "tkt_read", "tkt_loaded", "tkt_unknown")
                if a[c] != x[c]]
        # 2.5.3 counts plan and route changes as updates, so compare the two groups together
        both = len(set(e.changed[a["business_dt"]]) | set(e.updated[a["business_dt"]]))
        if a["cust_updated"] != both:
            bad.append(f"{a['business_dt']} cust_updated")
    if bad:
        sys.exit(f"Expected results do not agree with {A.baseline.name}: {some(bad)}. Nothing was tested.")
    print(f"Expected results agree with {A.baseline.name} on {len(want):,} account numbers and five nights of counts.\n")


def week_report(view):
    key = lambda r: tuple(r.values())
    new, old = {key(r) for r in week().q(f"SELECT * FROM {view}")}, {key(r) for r in base().q(f"SELECT * FROM {view}")}
    return new, old


# ------------------------------------------------------------------ the cases

CASES = []


def case(tc, req, what, kind, prio, setup, steps, expect, defect=""):
    """Register a case. The function returns (passed, actual) or (passed, actual, expected, defect)."""
    def wrap(fn):
        CASES.append(dict(id=tc, req=req, what=what, kind=kind, prio=prio, setup=setup,
                          steps=steps, expect=expect, defect=defect, fn=fn))
        return fn
    return wrap


WK_SET = "Clean copy, upgraded, then the real extracts of 8 to 12 June loaded in order (week.db)."
WK_BASE = WK_SET + " Second clean copy with the same five nights loaded by 2.5.3 (base.db)."
WK_STEPS = "1. upgrade\n2. load 2026-06-08, 09, 10, 11, 12\n"


# ---- R1 upgrade

@case("TC-01", "R1", "Upgrade keeps every customer_key and every value", "new", "A", "Clean copy, not yet upgraded.",
      "1. Copy dim_customer\n2. upgrade\n3. Compare all rows and all 14 old columns, and fact_delivery",
      "Exit code 0. All 1,239 rows (1,238 customers and key -1) keep their key and values. fact_delivery unchanged.")
def _(n):
    b = Box(n, upgrade=False)
    old, facts = b.q("SELECT * FROM dim_customer"), b.dump("fact_delivery")
    rc, msg = b.run("upgrade")
    new = {r["customer_key"]: r for r in b.q("SELECT * FROM dim_customer")}
    diff = [r["customer_key"] for r in old if {k: new.get(r["customer_key"], {}).get(k) for k in r} != r]
    same = facts == b.dump("fact_delivery")
    return (rc == 0 and not diff and len(new) == len(old) and same,
            f"Exit code {rc}, \"{msg}\". Rows {len(old):,} before, {len(new):,} after, {len(diff)} with a changed key or value. "
            f"fact_delivery {'unchanged' if same else 'CHANGED'}.")


@case("TC-02", "R1", "Each existing row becomes the current version, open-ended both ways", "new", "A",
      "Clean copy, upgraded.", "1. upgrade\n2. Count dim_customer by eff_from, eff_to, current_flag",
      "One group only: 1900-01-01, 9999-12-31, Y, 1,239 rows.")
def _(n):
    g = Box(n).q("SELECT eff_from, eff_to, current_flag, COUNT(*) n FROM dim_customer GROUP BY 1,2,3")
    return (len(g) == 1 and tuple(g[0].values()) == (LOW, HIGH, "Y", 1239),
            "; ".join(f"{r['eff_from']}, {r['eff_to']}, {r['current_flag']}: {r['n']:,} rows" for r in g))


def second_upgrade(b):
    before, c = b.fingerprint(), b.counts()
    rc, msg = b.run("upgrade")
    same = before == b.fingerprint()
    return (rc == 2 and bool(msg) and same,
            f"Exit code {rc}, \"{msg}\". Counts {c} before, {b.counts()} after. Full content {'identical' if same else 'CHANGED'}.")


@case("TC-03", "R1", "Second upgrade, straight after the first, is refused", "error", "A", "Clean copy, upgraded once.",
      "1. upgrade\n2. upgrade again\n3. Compare the whole database before and after step 2",
      "Exit code 2 and a message. Nothing changed.")
def _(n):
    return second_upgrade(Box(n))


@case("TC-04", "R1", "Second upgrade after a night with version changes is refused and does not reset history", "error", "B",
      "Clean copy, upgraded, 8 June loaded.",
      "1. upgrade\n2. load 2026-06-08\n3. upgrade again\n4. Compare the whole database before and after step 3",
      "Exit code 2 and a message. Nothing changed, closed versions still closed.")
def _(n):
    b = Box(n)
    b.load(WEEK[0])
    return second_upgrade(b)


@case("TC-05", "R1", "Load before the upgrade is refused", "error", "B", "Clean copy, not upgraded.",
      "1. load 2026-06-08\n2. Compare the whole database before and after", "Exit code 2 and a message. Nothing changed.")
def _(n):
    b = Box(n, upgrade=False)
    before = b.fingerprint()
    rc, msg = b.run("load", "--date", WEEK[0])
    same = before == b.fingerprint()
    return rc == 2 and same, f"Exit code {rc}, \"{msg}\". Counts {b.counts()}, full content {'identical' if same else 'CHANGED'}."


# ---- R2 new customers

@case("TC-06", "R2", "New accounts in the real week", "new", "A", WK_SET,
      WK_STEPS + "3. List accounts that were not on the clean copy",
      "13 new accounts, one row each, current, 1900-01-01 to 9999-12-31, values as in the extract.")
def _(n):
    e = expected_week()
    new = [no for no in e.cust if not clean().present(no)]
    good, bad = [], []
    for no in new:
        v = week().versions(no)
        ok = len(v) == 1 and shape(v)[0][2:] == (LOW, HIGH, "Y") and all(v[0][f] == e.cust[no][0][f] for f in LAND)
        (good if ok else bad).append(no)
    extra = {r["customer_no"] for r in week().q("SELECT customer_no FROM dim_customer")} - set(e.cust)
    return (len(new) == 13 and not bad and not extra,
            f"{len(good)} of {len(new)} accounts as expected: {some(sorted(good), 13)}. Wrong: {len(bad)}. Not in any extract: {len(extra)}.")


@case("TC-07", "R2", "New account with no plan and no route yet", "new", "A",
      "Clean copy, upgraded. Own row: new account 99002 in extract 2026-06-15, plan and route blank.",
      "1. upgrade\n2. Insert the row\n3. load 2026-06-15\n4. List versions of 99002",
      "One row, blank/blank, 1900-01-01 to 9999-12-31, Y.")
def _(n):
    b = Box(n)
    b.customer("2026-06-15", "99002", price_plan_cd=None, route_cd=None)
    b.load("2026-06-15")
    v = b.versions("99002")
    return shape(v) == [(None, None, LOW, HIGH, "Y")], ver_text(v)


# ---- R3 plan or route change

def example(n):
    b = Box(n)
    for d in WEEK:
        b.customer(d, "99001", price_plan_cd="MKT" if d < "2026-06-10" else "PB", open_dt="2026-06-08")
    b.ticket("2026-06-12", "990001", "99001", "2026-06-09")
    b.ticket("2026-06-12", "990002", "99001", "2026-06-10")
    b.load(*WEEK)
    return b


EX_SET = ("Clean copy, upgraded. Own rows: account 99001 added to the five real extracts, MKT on 8 and 9 June, "
          "PB from 10 June. Tickets 990001 (delivered 9 June) and 990002 (delivered 10 June), both keyed 12 June.")


@case("TC-08", "R3", "The worked example in the CR: 99001 goes from MKT to PB on 10 June", "new", "A", EX_SET,
      WK_STEPS + "3. List versions of 99001",
      "Two versions with different keys: MKT 1900-01-01 to 2026-06-09 N, PB 2026-06-10 to 9999-12-31 Y.")
def _(n):
    v = example(n).versions("99001")
    return (shape(v) == [("MKT", "E01", LOW, "2026-06-09", "N"), ("PB", "E01", "2026-06-10", HIGH, "Y")]
            and len({r["customer_key"] for r in v}) == 2, ver_text(v))


@case("TC-09", "R3", "Every change in the real week from one plan or route to another", "new", "A", WK_SET,
      WK_STEPS + "3. Compare dates, flags, keys, plan and route of all versions of these accounts with the extracts",
      "51 changes on 50 accounts. Old version closed the day before the business date with its old key, plan and route. "
      "New key for the new version.")
def _(n):
    e = expected_week()
    blank = {no for no, vs in e.cust.items() if len(vs) > 1 and any(v[f] is None for v in vs for f in HISTORY)}
    nos = [no for no, vs in e.cust.items() if len(vs) > 1 and no not in blank]
    changes = sum(len(e.cust[no]) - 1 for no in nos)
    bad = []
    for no in nos:
        v = week().versions(no)
        want = [(x["price_plan_cd"], x["route_cd"], x["eff_from"], x["eff_to"], "Y" if x["eff_to"] == HIGH else "N")
                for x in e.cust[no]]
        key = e.cust[no][0]["key"]
        if shape(v) != want or (key and v[0]["customer_key"] != key) or len({r["customer_key"] for r in v}) != len(v):
            bad.append(no)
    return (changes == 51 and not bad,
            f"{changes} changes on {len(nos)} accounts, {len(bad)} wrong{': ' + some(bad) if bad else ''}. "
            f"Three versions on 28297: {ver_text(week().versions('28297'))}")


@case("TC-10", "R3", "Plan and route change on the same night", "new", "A",
      "Clean copy, upgraded. Own row: 20166 (MKT/E01) becomes PB/E02 in extract 2026-06-15.",
      "1. upgrade\n2. Insert the row\n3. load 2026-06-15\n4. List versions of 20166",
      "One new version only: MKT/E01 to 2026-06-14 N, PB/E02 from 2026-06-15 Y.")
def _(n):
    b = Box(n)
    b.customer("2026-06-15", "20166", price_plan_cd="PB", route_cd="E02")
    b.load("2026-06-15")
    v = b.versions("20166")
    return shape(v) == [("MKT", "E01", LOW, "2026-06-14", "N"), ("PB", "E02", "2026-06-15", HIGH, "Y")], ver_text(v)


def three_nights(n):
    b = Box(n)
    for d, plan in (("2026-06-15", "CAP"), ("2026-06-16", "FIX"), ("2026-06-17", "MKT")):
        b.customer(d, "20166", price_plan_cd=plan)
    b.ticket("2026-06-17", "990003", "20166", "2026-06-15")
    b.load("2026-06-15", "2026-06-16", "2026-06-17")
    return b


N3_SET = ("Clean copy, upgraded. Own rows: 20166 (MKT) is CAP on 2026-06-15, FIX on 2026-06-16 and MKT again on 2026-06-17. "
          "Ticket 990003 delivered 2026-06-15, keyed 2026-06-17.")


@case("TC-11", "R3", "A change on three nights running, ending on the first plan", "new", "A", N3_SET,
      "1. upgrade\n2. Insert the rows\n3. load 2026-06-15, 16, 17\n4. List versions of 20166",
      "Four versions: MKT to 06-14, CAP 06-15 to 06-15, FIX 06-16 to 06-16, MKT from 06-17. Only the last is Y.")
def _(n):
    v = three_nights(n).versions("20166")
    return shape(v) == [("MKT", "E01", LOW, "2026-06-14", "N"), ("CAP", "E01", "2026-06-15", "2026-06-15", "N"),
                        ("FIX", "E01", "2026-06-16", "2026-06-16", "N"), ("MKT", "E01", "2026-06-17", HIGH, "Y")], ver_text(v)


@case("TC-12", "R3", "Pre-buy sign-up on 1 July, change across a month end", "new", "A",
      "Clean copy, upgraded. Own row: 20166 (MKT) becomes PB in extract 2026-07-01.",
      "1. upgrade\n2. Insert the row\n3. load 2026-07-01\n4. List versions of 20166",
      "MKT to 2026-06-30 N, PB from 2026-07-01 Y.")
def _(n):
    b = Box(n)
    b.customer("2026-07-01", "20166", price_plan_cd="PB")
    b.load("2026-07-01")
    v = b.versions("20166")
    return shape(v) == [("MKT", "E01", LOW, "2026-06-30", "N"), ("PB", "E01", "2026-07-01", HIGH, "Y")], ver_text(v)


@case("TC-13", "R3", "Many accounts change on one night", "new", "B",
      "Clean copy, upgraded. Own rows: all 605 MKT accounts become PB in extract 2026-07-01.",
      "1. upgrade\n2. Insert the rows\n3. load 2026-07-01\n4. Count versions and keys",
      "605 versions closed and 605 opened, all keys different, one current version per customer.")
def _(n):
    b = Box(n)
    b.write(f"""INSERT INTO land_customer SELECT '2026-07-01', {','.join(LAND).replace('price_plan_cd', "'PB'")},
                '2026-07-01 12:00:00' FROM dim_customer WHERE price_plan_cd = 'MKT'""")
    b.load("2026-07-01")
    r = b.q("""SELECT SUM(eff_to = '2026-06-30' AND current_flag = 'N' AND price_plan_cd = 'MKT') closed,
                      SUM(eff_from = '2026-07-01' AND current_flag = 'Y' AND price_plan_cd = 'PB') opened,
                      COUNT(*) total, COUNT(DISTINCT customer_key) keys FROM dim_customer""")[0]
    multi = b.q("SELECT customer_no FROM dim_customer GROUP BY 1 HAVING SUM(current_flag = 'Y') <> 1")
    return (r["closed"] == r["opened"] == 605 and r["total"] == r["keys"] == 1844 and not multi,
            f"Closed {r['closed']}, opened {r['opened']}. {r['total']:,} rows, {r['keys']:,} different keys. "
            f"{len(multi)} customers without exactly one current version.")


@case("TC-14", "Field table", "open_dt is set once and stays the same when a new version opens", "new", "A",
      "Clean copy, upgraded. Own row: 20166 (open_dt 1989-07-25) becomes PB in extract 2026-06-15, and that extract carries open_dt 2026-06-15.",
      "1. upgrade\n2. Insert the row\n3. load 2026-06-15\n4. List open_dt on both versions of 20166",
      "open_dt 1989-07-25 on both versions (CR field table: open_dt is set once, when the account is first loaded).", "D-06")
def _(n):
    b = Box(n)
    b.customer("2026-06-15", "20166", price_plan_cd="PB", open_dt="2026-06-15")
    b.load("2026-06-15")
    v = b.versions("20166")
    return ([r["open_dt"] for r in v] == ["1989-07-25"] * 2,
            "; ".join(f"key {r['customer_key']} {r['price_plan_cd']} open_dt {r['open_dt']}" for r in v))


# ---- R4 blanks, capitals, spaces

def blank_week(pick, count):
    """Real-week changes to or from blank. pick(old, new) selects the kind."""
    e, good, bad = expected_week(), [], []
    for no, vs in sorted(e.cust.items()):
        for old, new in zip(vs, vs[1:]):
            if pick(old, new):
                v = week().versions(no)
                ok = shape(v) == [(x["price_plan_cd"], x["route_cd"], x["eff_from"], x["eff_to"],
                                   "Y" if x["eff_to"] == HIGH else "N") for x in vs]
                (good if ok else bad).append((no, new["eff_from"], old, new, v))
    txt = f"{len(good)} of {len(good) + len(bad)} opened a new version."
    if bad:
        txt += " Still one version with the old value: " + ", ".join(
            f"{no} ({a[5:]}, {shown(o['price_plan_cd'])}/{shown(o['route_cd'])} should be "
            f"{shown(w['price_plan_cd'])}/{shown(w['route_cd'])})" for no, a, o, w, _ in bad)
    return not bad and len(good) == count, txt + ("." if bad else "")


@case("TC-15", "R4", "No route to a route", "new", "A", WK_SET,
      WK_STEPS + "3. List versions of the 6 accounts whose route went from blank to a value",
      "A closed version with blank route and a new version with the route, 6 accounts.", "D-01")
def _(n):
    return blank_week(lambda o, w: o["route_cd"] is None and w["route_cd"] is not None, 6)


@case("TC-16", "R4", "A route to no route", "new", "A", WK_SET,
      WK_STEPS + "3. List versions of the 2 accounts whose route went to blank",
      "A closed version with the old route and a new version with blank route, 2 accounts.", "D-01")
def _(n):
    return blank_week(lambda o, w: o["route_cd"] is not None and w["route_cd"] is None, 2)


@case("TC-17", "R4", "No plan to a plan", "new", "A", WK_SET,
      WK_STEPS + "3. List versions of the 5 accounts whose plan went from blank to a value",
      "A closed version with blank plan and a new version with the plan, 5 accounts.", "D-01")
def _(n):
    return blank_week(lambda o, w: o["price_plan_cd"] is None and w["price_plan_cd"] is not None, 5)


@case("TC-18", "R4", "A plan to no plan", "new", "A",
      "Clean copy, upgraded. Own row: 20179 (CAP/E01) has a blank plan in extract 2026-06-15.",
      "1. upgrade\n2. Insert the row\n3. load 2026-06-15\n4. List versions of 20179",
      "CAP/E01 to 2026-06-14 N, blank/E01 from 2026-06-15 Y.", "D-01")
def _(n):
    b = Box(n)
    b.customer("2026-06-15", "20179", price_plan_cd=None)
    b.load("2026-06-15")
    v = b.versions("20179")
    return shape(v) == [("CAP", "E01", LOW, "2026-06-14", "N"), (None, "E01", "2026-06-15", HIGH, "Y")], ver_text(v)


@case("TC-19", "R4", "A difference only in capitals or spaces is not a change", "new", "A",
      "Clean copy, upgraded. Own rows, extract 2026-06-15: 20166 plan 'mkt', route ' e01 '; 20179 plan ' CAP', route 'e01'; "
      "20257 (no route) route of three spaces.",
      "1. upgrade\n2. Insert the rows\n3. load 2026-06-15\n4. List versions of the 3 accounts",
      "One version each, 1900-01-01 to 9999-12-31, values stored clean. cust_new_version 0.")
def _(n):
    b = Box(n)
    b.customer("2026-06-15", "20166", price_plan_cd="mkt", route_cd=" e01 ")
    b.customer("2026-06-15", "20179", price_plan_cd=" CAP", route_cd="e01")
    b.customer("2026-06-15", "20257", route_cd="   ")
    b.load("2026-06-15")
    v = [b.versions(x) for x in ("20166", "20179", "20257")]
    nv = b.last_audit()["cust_new_version"]
    return ([shape(x) for x in v] == [[("MKT", "E01", LOW, HIGH, "Y")], [("CAP", "E01", LOW, HIGH, "Y")], [("MKT", None, LOW, HIGH, "Y")]]
            and nv == 0, "; ".join(ver_text(x) for x in v) + f". cust_new_version {nv}.")


@case("TC-20", "R4", "Plan changes and route goes from blank to a value on the same night", "new", "B",
      "Clean copy, upgraded. Own row: 20257 (MKT/blank) becomes PB/A02 in extract 2026-06-15.",
      "1. upgrade\n2. Insert the row\n3. load 2026-06-15\n4. List versions of 20257",
      "One new version: MKT/blank to 2026-06-14 N, PB/A02 from 2026-06-15 Y.")
def _(n):
    b = Box(n)
    b.customer("2026-06-15", "20257", price_plan_cd="PB", route_cd="A02")
    b.load("2026-06-15")
    v = b.versions("20257")
    return shape(v) == [("MKT", None, LOW, "2026-06-14", "N"), ("PB", "A02", "2026-06-15", HIGH, "Y")], ver_text(v)


# ---- R5 overwrite fields

def stale(nos):
    """Closed versions whose overwrite fields differ from the expected present values."""
    e, out = expected_week(), []
    for no in nos:
        for r in week().versions(no):
            for f in OVERWRITE:
                if r[f] != e.cust[no][0][f]:
                    out.append(f"{no} key {r['customer_key']} {f} still {shown(r[f])}, should be {shown(e.cust[no][0][f])}")
    return out


@case("TC-21", "R5", "Overwrite field changes on a later night than the plan or route", "new", "A", WK_SET,
      WK_STEPS + "3. Compare the 8 overwrite fields on all versions of 24744, 25988, 30861, 33361, 40321",
      "The new phone, name or credit hold is on every version, closed ones included.", "D-03")
def _(n):
    bad = stale(["24744", "25988", "30861", "33361", "40321"])
    return not bad, f"{len(bad)} values out of date on closed versions: " + "; ".join(bad) if bad else "All versions carry the present values."


@case("TC-22", "R5", "Overwrite field changes on the same night as the plan", "new", "A", WK_SET,
      WK_STEPS + "3. Compare the 8 overwrite fields on all versions of 32972 and 33927",
      "The version closed that night also gets the new name or phone.", "D-03")
def _(n):
    bad = stale(["32972", "33927"])
    return not bad, f"{len(bad)} values out of date on closed versions: " + "; ".join(bad) if bad else "All versions carry the present values."


@case("TC-23", "R5", "All 8 overwrite fields change, plan and route do not", "new", "A",
      "Clean copy, upgraded. Own row: 20166 in extract 2026-06-15 with new name, address, city, zip, tank 1000, status C, credit hold Y, phone blank.",
      "1. upgrade\n2. Insert the row\n3. load 2026-06-15\n4. List 20166",
      "Still one version with the same key 1004. All 8 fields have the new value.")
def _(n):
    b = Box(n)
    new = dict(customer_name="Tipton, Kayla", address="12 QA St", city="Garber", zip="73738", phone=None,
               tank_gal=1000, status_cd="C", credit_hold="Y")
    b.customer("2026-06-15", "20166", **new)
    b.load("2026-06-15")
    v = b.versions("20166")
    ok = [f for f in OVERWRITE if v[0][f] == new[f]]
    return (len(v) == 1 and v[0]["customer_key"] == 1004 and len(ok) == 8 and shape(v) == [("MKT", "E01", LOW, HIGH, "Y")],
            f"{len(v)} version, key {v[0]['customer_key']}, {len(ok)} of 8 fields updated: " +
            ", ".join(f"{f} {shown(v[0][f])}" for f in OVERWRITE))


# ---- R6 one current version, no overlaps, no gaps

@case("TC-24", "R6", "Exactly one current version per customer after the real week", "new", "A", WK_SET,
      WK_STEPS + "3. Count current versions per customer_no", "1,251 customers and the unknown row, one current version each.")
def _(n):
    r = week().q("SELECT customer_no, SUM(current_flag = 'Y') c, SUM(current_flag = 'Y' AND eff_to <> ?) w "
                 "FROM dim_customer GROUP BY 1", (HIGH,))
    bad = [x["customer_no"] for x in r if x["c"] != 1 or x["w"]]
    return len(r) == 1252 and not bad, f"{len(r):,} account numbers including UNKNOWN. {len(bad)} without exactly one current version."


@case("TC-25", "R6", "No overlap and no uncovered day between versions", "new", "A",
      WK_SET + " Also 20166 from TC-11, with three changes on three nights.",
      WK_STEPS + "3. For each customer check first eff_from, last eff_to, and that each version starts the day after the one before",
      "Every customer covered from 1900-01-01 to 9999-12-31 without overlap or gap.")
def _(n):
    bad, multi = [], 0
    for b in (week(), three_nights(n)):
        per = defaultdict(list)
        for r in b.q("SELECT customer_no, eff_from, eff_to FROM dim_customer ORDER BY customer_no, eff_from"):
            per[r["customer_no"]].append((r["eff_from"], r["eff_to"]))
        for no, vs in per.items():
            multi += len(vs) > 1
            if vs[0][0] != LOW or vs[-1][1] != HIGH or any(x[1] != day_before(y[0]) for x, y in zip(vs, vs[1:])):
                bad.append(no)
    return not bad, f"{multi} customers with more than one version checked, {len(bad)} with an overlap or a gap{': ' + some(bad) if bad else ''}."


@case("TC-26", "R6", "A load that breaks off part way leaves no half-closed versions", "error", "B",
      "Clean copy, upgraded. Own rows, extract 2026-06-15: 20166 becomes PB, and ticket 990004 is in the extract twice, which stops the load after the versions are written.",
      "1. upgrade\n2. Insert the rows\n3. load 2026-06-15\n4. Compare the whole database before and after",
      "Load stops with an error, as 2.5.3 does. Nothing changed, 20166 still has one current version.")
def _(n):
    out = []
    for nm, b in ((n, Box(n)), (n + "_base", Box(n + "_base", upgrade=False, build=A.baseline))):
        b.customer("2026-06-15", "20166", price_plan_cd="PB")
        b.ticket("2026-06-15", "990004", "20166", "2026-06-15")
        b.ticket("2026-06-15", "990004", "20166", "2026-06-15")
        before = b.fingerprint()
        rc, msg = b.run("load", "--date", "2026-06-15")
        out.append((rc, msg, before == b.fingerprint(), b))
    (rc, msg, same, b), (rc0, _m, _s, _b) = out
    return (rc != 0 and rc == rc0 and same and len(b.versions("20166")) == 1,
            f"Exit code {rc} (2.5.3: {rc0}), \"{msg}\". Full content {'identical' if same else 'CHANGED'}. 20166: {ver_text(b.versions('20166'))}")


# ---- R7 tickets

@case("TC-27", "R7", "Delivered on the first day of a version (worked example)", "new", "A", EX_SET,
      WK_STEPS + "3. Show the version ticket 990002 is on", "990002 is on the PB version, from 2026-06-10.")
def _(n):
    b = example(n)
    k, t = b.attached("990002")
    return k == b.versions("99001")[1]["customer_key"], t


@case("TC-28", "R7", "Delivered on the last day of a version, keyed later (worked example)", "new", "A", EX_SET,
      WK_STEPS + "3. Show the version ticket 990001 is on", "990001 is on the MKT version, to 2026-06-09.", "D-02")
def _(n):
    b = example(n)
    k, t = b.attached("990001")
    return k == b.versions("99001")[0]["customer_key"], t


@case("TC-29", "R7", "Keyed ten days late, two versions back", "new", "A",
      "Clean copy, upgraded. Own rows: 20166 (MKT) becomes CAP on 2026-06-17 and PB on 2026-06-22. Ticket 990005 delivered 2026-06-15, keyed 2026-06-25.",
      "1. upgrade\n2. Insert the rows\n3. load 2026-06-17, 22, 25\n4. Show the version ticket 990005 is on",
      "990005 is on the first version, MKT, to 2026-06-16.")
def _(n):
    b = Box(n)
    b.customer("2026-06-17", "20166", price_plan_cd="CAP")
    b.customer("2026-06-22", "20166", price_plan_cd="PB")
    b.customer("2026-06-25", "20166", price_plan_cd="PB")
    b.ticket("2026-06-25", "990005", "20166", "2026-06-15")
    b.load("2026-06-17", "2026-06-22", "2026-06-25")
    k, t = b.attached("990005")
    return k == 1004, t


@case("TC-30", "R7", "Delivered on the only day a version was in effect", "new", "A", N3_SET,
      "1. upgrade\n2. Insert the rows\n3. load 2026-06-15, 16, 17\n4. Show the version ticket 990003 is on",
      "990003 is on the CAP version, 2026-06-15 to 2026-06-15.", "D-02")
def _(n):
    b = three_nights(n)
    k, t = b.attached("990003")
    return k == b.versions("20166")[1]["customer_key"], t


@case("TC-31", "R7", "Delivered before the new account was first loaded", "new", "A",
      "Clean copy, upgraded. Own rows, extract 2026-06-15: new account 99003, ticket 990006 delivered 2026-06-12.",
      "1. upgrade\n2. Insert the rows\n3. load 2026-06-15\n4. Show the version ticket 990006 is on",
      "990006 is on the only version of 99003.")
def _(n):
    b = Box(n)
    b.customer("2026-06-15", "99003")
    b.ticket("2026-06-15", "990006", "99003", "2026-06-12")
    b.load("2026-06-15")
    k, t = b.attached("990006")
    return k == b.versions("99003")[0]["customer_key"], t


def week_misplaced():
    """Real-week tickets not on the expected version: [(ticket, account, delivery date, gallons, revenue, margin, expected plan)]"""
    e, out = expected_week(), []
    have = {r["ticket_no"]: r for r in week().q(
        """SELECT f.*, d.customer_no, d.eff_from FROM fact_delivery f
           LEFT JOIN dim_customer d ON d.customer_key = f.customer_key WHERE f.load_dt >= ?""", (WEEK[0],))}
    for t, want in e.fact.items():
        r = have.get(t)
        got = None if r is None or r["customer_key"] == -1 else (r["customer_no"], r["eff_from"])
        if r is None or got != want:
            plan = next(v["price_plan_cd"] for v in e.cust[want[0]] if v["eff_from"] == want[1]) if want else None
            out.append((t, want[0] if want else None, r and r["delivery_dt"], r and r["gallons"], r and r["revenue_amt"],
                        r and r["margin_amt"], plan, r and r["customer_key"]))
    return len(e.fact), out


@case("TC-32", "R7", "Every ticket in the real week is on the right version", "new", "A", WK_SET,
      WK_STEPS + "3. Compare the version of all 184 tickets with account and delivery date in the landing rows",
      "All 184 as expected: 182 on the version in effect on the delivery date, 2 unknown accounts on key -1.", "D-02")
def _(n):
    total, bad = week_misplaced()
    txt = f"{total - len(bad)} of {total} as expected, {len(bad)} wrong."
    if bad:
        txt += " " + "; ".join(f"{t} (account {c}, delivered {d[5:]}) on key {k}" for t, c, d, _g, _r, _m, _p, k in bad) + "."
    return total == 184 and not bad, txt


# ---- R8 unknown accounts

@case("TC-33", "R8", "Tickets in the real week for accounts not on dim_customer", "regression", "A", WK_BASE,
      WK_STEPS + "3. Show tickets 427798 (account 32093) and 427888 (account 23141) in both databases",
      "Both loaded under key -1 with gallons and amounts, the same as 2.5.3.")
def _(n):
    sql = "SELECT * FROM fact_delivery WHERE ticket_no IN ('427798','427888') ORDER BY 1"
    r, o = week().q(sql), base().q(sql)
    return (len(r) == 2 and r == o and all(x["customer_key"] == -1 for x in r),
            "; ".join(f"{x['ticket_no']} key {x['customer_key']}, {x['gallons']} gal, {x['revenue_amt']}" for x in r) +
            f". {'Same as' if r == o else 'DIFFERENT from'} 2.5.3.")


@case("TC-34", "R8", "Ticket with no account number", "regression", "B",
      "Clean copy, upgraded. Own rows, extract 2026-06-15: 20166 unchanged, ticket 990007 with a blank account number.",
      "1. upgrade\n2. Insert the rows\n3. load 2026-06-15 with both versions\n4. Show ticket 990007", "Loaded under key -1, as 2.5.3 does.")
def _(n):
    got = []
    for b in (Box(n), Box(n + "_base", upgrade=False, build=A.baseline)):
        b.customer("2026-06-15", "20166")
        b.ticket("2026-06-15", "990007", None, "2026-06-15")
        b.load("2026-06-15")
        got.append(b.q("SELECT customer_key k FROM fact_delivery WHERE ticket_no = '990007'"))
    return got[0] == got[1] == [{"k": -1}], f"990007 on key {got[0][0]['k'] if got[0] else 'none'}, 2.5.3: {got[1][0]['k']}."


# ---- R9 account twice in one extract

@case("TC-35", "R9", "Accounts that appear twice in a real extract", "regression", "A", WK_BASE,
      WK_STEPS + "3. Compare 33361 (8 June), 32067 (10 June), 31555 (12 June) with the later row and with 2.5.3",
      "Plan from the later row: MKT, PB, PB. One new version each. Present values same as 2.5.3.")
def _(n):
    ok, out = True, []
    for no, d, plan in (("33361", "2026-06-08", "MKT"), ("32067", "2026-06-10", "PB"), ("31555", "2026-06-12", "PB")):
        v, o = week().versions(no), base().q("SELECT * FROM dim_customer WHERE customer_no = ?", (no,))[0]
        good = len(v) == 2 and v[1]["price_plan_cd"] == plan and v[1]["eff_from"] == d and all(v[1][f] == o[f] for f in LAND)
        ok &= good
        out.append(f"{no} {len(v)} versions, {v[-1]['price_plan_cd']} from {v[-1]['eff_from']}, 2.5.3: {o['price_plan_cd']}")
    return ok, "; ".join(out)


@case("TC-36", "R9", "The older of two rows comes last in the extract and has a different plan", "new", "A",
      "Clean copy, upgraded. Own rows, extract 2026-06-15: 20166 as PB stamped 15:00, then 20166 as CAP stamped 08:00.",
      "1. upgrade\n2. Insert the rows in that order\n3. load 2026-06-15\n4. List versions of 20166",
      "One new version, PB. CAP is never stored.")
def _(n):
    b = Box(n)
    b.customer("2026-06-15", "20166", ts="2026-06-15 15:00:00", price_plan_cd="PB")
    b.customer("2026-06-15", "20166", ts="2026-06-15 08:00:00", price_plan_cd="CAP")
    b.load("2026-06-15")
    v = b.versions("20166")
    return shape(v) == [("MKT", "E01", LOW, "2026-06-14", "N"), ("PB", "E01", "2026-06-15", HIGH, "Y")], ver_text(v)


# ---- R10 account missing from an extract

@case("TC-37", "R10", "Accounts missing from an extract are left alone", "new", "A",
      "Clean copy, upgraded, 8 June loaded. Own row: extract 2026-06-15 holds only 20166, as PB.",
      "1. upgrade\n2. load 2026-06-08\n3. Insert the row\n4. load 2026-06-15\n5. Compare every other customer before and after step 4",
      "No row of any other customer is changed, and no version is closed.")
def _(n):
    b = Box(n)
    b.load(WEEK[0])
    sql = "SELECT * FROM dim_customer WHERE customer_no <> '20166' ORDER BY customer_key"
    before = b.q(sql)
    b.customer("2026-06-15", "20166", price_plan_cd="PB")
    b.load("2026-06-15")
    after = b.q(sql)
    diff = sum(x != y for x, y in zip(before, after)) + abs(len(before) - len(after))
    return diff == 0, f"{len(before):,} rows of other customers compared, {diff} changed. 20166: {ver_text(b.versions('20166'))}"


# ---- R11 reruns and refusals

@case("TC-38", "R11", "Same extract loaded twice for the same date", "regression", "A",
      "Clean copy, upgraded, 8, 9 and 10 June loaded. 10 June is the night with most changes.",
      "1. upgrade\n2. load 2026-06-08, 09, 10\n3. load 2026-06-10 again\n4. Compare dim_customer and fact_delivery before and after step 3",
      "Exit code 0. No row added or changed in either table.")
def _(n):
    b = Box(n)
    b.load(*WEEK[:3])
    before, c = b.dump("dim_customer", "fact_delivery"), b.counts()
    rc, msg = b.run("load", "--date", WEEK[2])
    same = before == b.dump("dim_customer", "fact_delivery")
    a = b.last_audit()
    return (rc == 0 and same and a["tkt_loaded"] == a["cust_new"] == a["cust_new_version"] == 0,
            f"Exit code {rc}. Counts dim / fact / audit {c} before, {b.counts()} after. All rows {'identical' if same else 'CHANGED'}. "
            f"Rerun shows new {a['cust_new']}, new versions {a['cust_new_version']}, tickets loaded {a['tkt_loaded']}.")


def refused(b, d):
    before, c = b.fingerprint(), b.counts()
    rc, msg = b.run("load", "--date", d)
    same = before == b.fingerprint()
    return (rc == 2 and bool(msg) and same,
            f"Exit code {rc}, \"{msg}\". Counts {c} before, {b.counts()} after. Full content {'identical' if same else 'CHANGED'}.")


@case("TC-39", "R11", "Date earlier than the last load is refused", "error", "A", "Clean copy, upgraded, 8 and 9 June loaded.",
      "1. upgrade\n2. load 2026-06-08, 09\n3. load 2026-06-08\n4. Compare the whole database before and after step 3",
      "Exit code 2 and a message. Nothing changed.")
def _(n):
    b = Box(n)
    b.load(*WEEK[:2])
    return refused(b, WEEK[0])


@case("TC-40", "R11", "Date with no customer extract is refused, even when tickets have landed", "error", "A",
      "Clean copy, upgraded. Own row: ticket 990008 in extract 2026-06-15, no customer rows for that date.",
      "1. upgrade\n2. Insert the ticket\n3. load 2026-06-15\n4. Compare the whole database before and after step 3",
      "Exit code 2 and a message. Nothing changed, ticket not loaded.")
def _(n):
    b = Box(n)
    b.ticket("2026-06-15", "990008", "20166", "2026-06-15")
    return refused(b, "2026-06-15")


@case("TC-41", "R11", "Date that does not exist is refused", "error", "B", "Clean copy, upgraded.",
      "1. upgrade\n2. load 2026-06-31\n3. Compare the whole database before and after step 2",
      "Exit code 2 and a message. Nothing changed.")
def _(n):
    return refused(Box(n), "2026-06-31")


# ---- R12 load_audit

def audit_week(cols):
    e = expected_week()
    rows = week().q("SELECT * FROM load_audit WHERE business_dt >= ? ORDER BY run_id", (WEEK[0],))
    ok = [r["business_dt"] for r in rows] == WEEK and all(r[c] == e.audit[r["business_dt"]][c] for r in rows for c in cols)
    line = lambda get: "; ".join(f"{c} " + ", ".join(f"{get(d, c):,}" for d in WEEK) for c in cols)
    by = {r["business_dt"]: r for r in rows}
    return (ok, f"{len(rows)} rows. " + line(lambda d, c: by[d][c]) + ".", "Five rows. " + line(lambda d, c: e.audit[d][c]) + ".")


AU = WK_STEPS + "3. Compare load_audit with counts taken from the landing rows"


@case("TC-42", "R12", "One row per run; cust_read, cust_new, tkt_read, tkt_loaded", "new", "A", WK_SET, AU, "Five rows, as counted from the landing rows.")
def _(n):
    return audit_week(["cust_read", "cust_new", "tkt_read", "tkt_loaded"])


@case("TC-43", "R12", "cust_new_version", "new", "A", WK_SET, AU, "Five rows, as counted from the landing rows.", "D-01")
def _(n):
    return audit_week(["cust_new_version"])


@case("TC-44", "R12", "cust_updated, real week", "new", "A", WK_SET, AU, "Five rows, as counted from the landing rows.", "D-04")
def _(n):
    return audit_week(["cust_updated"])


@case("TC-45", "R12", "cust_updated counts customers, not versions, and leaves out plan-only changes", "new", "A",
      "Clean copy, upgraded. Own rows. 2026-06-15: 20166 becomes PB. 2026-06-16: 20166 (two versions) new phone; 21455 phone from blank to a number; "
      "20179 becomes PB and new name; 20208 becomes MKT, nothing else; 20235 no change.",
      "1. upgrade\n2. Insert the rows\n3. load 2026-06-15, 16\n4. Read load_audit for both dates",
      "2026-06-15: cust_updated 0, cust_new_version 1. 2026-06-16: cust_updated 3 (20166, 21455, 20179), cust_new_version 2 (20179, 20208).", "D-04")
def _(n):
    b = Box(n)
    b.customer("2026-06-15", "20166", price_plan_cd="PB")
    b.customer("2026-06-16", "20166", price_plan_cd="PB", phone="580-555-0001")
    b.customer("2026-06-16", "21455", phone="580-555-0002")
    b.customer("2026-06-16", "20179", price_plan_cd="PB", customer_name="Meier, Norma")
    b.customer("2026-06-16", "20208", price_plan_cd="MKT")
    b.customer("2026-06-16", "20235")
    b.load("2026-06-15")
    x = b.last_audit()
    b.load("2026-06-16")
    y = b.last_audit()
    return ((x["cust_updated"], x["cust_new_version"], y["cust_updated"], y["cust_new_version"]) == (0, 1, 3, 2),
            "; ".join(f"{a['business_dt']}: cust_updated {a['cust_updated']}, cust_new_version {a['cust_new_version']}" for a in (x, y)))


@case("TC-46", "R12", "tkt_unknown", "new", "A", WK_SET, AU, "Five rows, as counted from the landing rows.", "D-02")
def _(n):
    return audit_week(["tkt_unknown"])


@case("TC-47", "R12", "Accounts with no change are not stamped as updated", "regression", "B", WK_BASE,
      WK_STEPS + "3. Same five nights with 2.5.3\n4. List accounts with updated_dt = 2026-06-12",
      "Only the accounts 2.5.3 stamps.", "D-04")
def _(n):
    sql = "SELECT DISTINCT customer_no FROM dim_customer WHERE updated_dt = ?"
    got, old = ({r["customer_no"] for r in b.q(sql, (WEEK[-1],))} for b in (week(), base()))
    extra = got - old           # an account that should be stamped and is not is D-01, checked elsewhere
    return (not extra, f"{len(got):,} accounts stamped {WEEK[-1]}, 2.5.3 stamps {len(old)}. {len(extra):,} of them had no change that night.",
            f"Only the {len(old)} accounts 2.5.3 stamps, out of 1,251.")


# ---- R13 reports, and comparison with 2.5.3

@case("TC-48", "R13", "v_customer_lookup against 2.5.3", "regression", "A", WK_BASE,
      WK_STEPS + "3. Same five nights with 2.5.3\n4. Compare v_customer_lookup row by row", "Same 1,251 rows.", "D-01")
def _(n):
    new, old = week_report("v_customer_lookup")
    bad = sorted({r[0] for r in new ^ old})
    return not bad, f"{len(new):,} rows, 2.5.3: {len(old):,}. {len(bad)} accounts show a different plan or route{': ' + some(bad, 13) if bad else ''}."


@case("TC-49", "R13", "v_credit_hold against 2.5.3", "regression", "A", WK_BASE,
      WK_STEPS + "3. Same five nights with 2.5.3\n4. Compare v_credit_hold row by row", "Same 49 rows.")
def _(n):
    new, old = week_report("v_credit_hold")
    rows = week().q("SELECT COUNT(*) n FROM v_credit_hold")[0]["n"]
    return new == old and rows == len(old), f"{rows} rows, 2.5.3: {len(old)}. {len(new ^ old)} different."


@case("TC-50", "R13", "v_credit_hold when an account on hold gets its first route", "regression", "A",
      "Clean copy, upgraded. Own row: 25035 (on credit hold, no route) gets route E03 in extract 2026-06-15. Same row in a 2.5.3 copy.",
      "1. upgrade\n2. Insert the row\n3. load 2026-06-15 with both versions\n4. Read 25035 in v_credit_hold", "Route E03, the same as 2.5.3.", "D-01")
def _(n):
    got = []
    for b in (Box(n), Box(n + "_base", upgrade=False, build=A.baseline)):
        b.customer("2026-06-15", "25035", route_cd="E03")
        b.load("2026-06-15")
        got.append([r["route_cd"] for r in b.q("SELECT route_cd FROM v_credit_hold WHERE customer_no = '25035'")])
    return got[0] == got[1] == ["E03"], f"25035 shows route {', '.join(map(shown, got[0]))}; 2.5.3: {', '.join(map(shown, got[1]))}."


@case("TC-51", "R13", "v_route_accounts when one account changes route", "regression", "A",
      "Clean copy, upgraded. Own row: 20166 (E01, 500 gal tank) moves to E02 in extract 2026-06-15. Same row in a 2.5.3 copy.",
      "1. upgrade\n2. Insert the row\n3. load 2026-06-15 with both versions\n4. Read E01 and E02 in v_route_accounts",
      "E01 loses one account and 500 gal, E02 gains them, the same as 2.5.3.", "D-05")
def _(n):
    got = []
    for b in (Box(n), Box(n + "_base", upgrade=False, build=A.baseline)):
        b.customer("2026-06-15", "20166", route_cd="E02")
        b.load("2026-06-15")
        got.append({r["route_cd"]: (r["accounts"], r["tank_gal"]) for r in b.q("SELECT * FROM v_route_accounts")})
    t = lambda g: ", ".join(f"{r} {g[r][0]} accounts {g[r][1]:,} gal" for r in ("E01", "E02"))
    return got[0] == got[1], f"{t(got[0])}. 2.5.3: {t(got[1])}."


@case("TC-52", "R13", "v_route_accounts against 2.5.3, real week", "regression", "A", WK_BASE,
      WK_STEPS + "3. Same five nights with 2.5.3\n4. Compare v_route_accounts route by route", "Same rows as 2.5.3.", "D-05")
def _(n):
    new = {r["route_cd"]: r for r in week().q("SELECT * FROM v_route_accounts")}
    old = {r["route_cd"]: r for r in base().q("SELECT * FROM v_route_accounts")}
    bad = sorted(r for r in set(new) | set(old) if new.get(r) != old.get(r))
    tot = lambda g: (sum(r["accounts"] for r in g.values()), sum(r["tank_gal"] for r in g.values()))
    (a, g), (a0, g0) = tot(new), tot(old)
    # which causes are still in play: closed versions counted, and blanks not picked up
    causes = [d for d, on in (("D-01", any(len(week().versions(no)) < len(vs) for no, vs in expected_week().cust.items())), ("D-05", a != a0)) if on]
    txt = f"{len(bad)} of {len(old)} routes differ. Total {a:,} accounts, {g:,} gal; 2.5.3: {a0:,} and {g0:,}."
    if bad:
        txt += " Accounts, 2.5.3 in brackets: " + ", ".join(f"{r} {new[r]['accounts']} ({old[r]['accounts']})" for r in bad) + "."
    return not bad, txt, f"Same 13 rows, {a0:,} active accounts and {g0:,} gal in total.", ", ".join(causes)


@case("TC-53", "R13", "v_sales_month_plan totals per month against 2.5.3", "regression", "A", WK_BASE,
      WK_STEPS + "3. Same five nights with 2.5.3\n4. Add up tickets, gallons, revenue and margin per month",
      "All 13 months the same.")
def _(n):
    sql = """SELECT sales_month, SUM(tickets) t, ROUND(SUM(gallons),1) g, ROUND(SUM(revenue_amt),2) r, ROUND(SUM(margin_amt),2) m
             FROM v_sales_month_plan GROUP BY 1 ORDER BY 1"""
    new, old = week().q(sql), base().q(sql)
    bad = [a["sales_month"] for a, b in zip(new, old) if a != b]
    s = new[-1]
    return (new == old and len(new) == 13,
            f"{len(new)} months, {len(bad)} different. {s['sales_month']}: {s['t']} tickets, {s['g']:,} gal, revenue {s['r']:,.2f}, margin {s['m']:,.2f} in both.")


def month_plan_expected():
    """Plan split the CR asks for: each ticket under the plan on its expected version."""
    e = expected_week()
    key2no = {v[0]["key"]: v for v in e.cust.values() if v[0]["key"] is not None}
    out = defaultdict(lambda: [0, 0.0, 0.0, 0.0])
    for r in week().q("SELECT * FROM fact_delivery"):
        if r["ticket_no"] in e.fact:
            w = e.fact[r["ticket_no"]]
            plan = next(v["price_plan_cd"] for v in e.cust[w[0]] if v["eff_from"] == w[1]) if w else None
        else:
            plan = key2no[r["customer_key"]][0]["price_plan_cd"]        # loaded before the upgrade: first version
        x = out[(r["delivery_dt"][:7], plan or "(none)")]
        for i, v in enumerate((1, r["gallons"], r["revenue_amt"], r["margin_amt"])):
            x[i] += v
    return {k: (v[0], round(v[1], 1), round(v[2], 2), round(v[3], 2)) for k, v in out.items()}


def month_plan(b):
    return {(r["sales_month"], r["price_plan_cd"]): (r["tickets"], r["gallons"], r["revenue_amt"], r["margin_amt"])
            for r in b.q("SELECT * FROM v_sales_month_plan")}


def off(a, b):
    z = (0, 0.0, 0.0, 0.0)
    return {k for k in set(a) | set(b) if any(abs(x - y) > 0.011 for x, y in zip(a.get(k, z), b.get(k, z)))}


@case("TC-54", "R13", "v_sales_month_plan split by plan follows the version on each delivery", "regression", "A", WK_BASE,
      WK_STEPS + "3. Work out the plan for all 8,147 tickets: first version for those loaded before the upgrade, version on the delivery date for the rest\n4. Compare with v_sales_month_plan",
      "Every month and plan line equals that figure. Lines that differ from 2.5.3 for this reason are intended (R13).", "D-02")
def _(n):
    want, got, old = month_plan_expected(), month_plan(week()), month_plan(base())
    bad, meant = off(got, want), off(want, old)
    z = (0, 0.0, 0.0, 0.0)
    txt = f"{len(want)} month and plan lines, {len(bad)} wrong."
    if bad:
        txt += " Tickets and revenue, correct figure in brackets: " + "; ".join(
            f"{m} {p} {got.get((m, p), z)[0]}, {got.get((m, p), z)[2]:,.2f} ({want.get((m, p), z)[0]}, {want.get((m, p), z)[2]:,.2f})"
            for m, p in sorted(bad)) + "."
    return not bad, txt + f" Intended differences from 2.5.3: {len(meant)} lines."


@case("TC-55", "R13", "Plan on deliveries made after an account gets its first plan", "regression", "A",
      WK_BASE + " Own row in both copies: ticket 990009 for 43806 (no plan until 10 June, then PB), delivered and keyed 12 June.",
      "1. upgrade\n2. Insert the ticket\n3. load 2026-06-08 to 12 with both versions\n4. Show the plan ticket 990009 reports under",
      "PB in both.", "D-01")
def _(n):
    got = []
    for b in (Box(n), Box(n + "_base", upgrade=False, build=A.baseline)):
        b.ticket("2026-06-12", "990009", "43806", "2026-06-12")
        b.load(*WEEK)
        got.append(b.q("SELECT COALESCE(d.price_plan_cd, '(none)') p FROM fact_delivery f JOIN dim_customer d USING (customer_key) WHERE ticket_no = '990009'")[0]["p"])
    return got == ["PB", "PB"], f"990009 reports under {got[0]}; 2.5.3: {got[1]}."


@case("TC-56", "R13", "All four views straight after the upgrade, before any load", "regression", "A",
      "Clean copy, upgraded. Clean copy, untouched.", "1. Read the four views on the clean copy\n2. upgrade\n3. Read them again",
      "Same rows in all four.")
def _(n):
    views = ("v_customer_lookup", "v_credit_hold", "v_route_accounts", "v_sales_month_plan")
    b = Box(n, upgrade=False)
    old = b.dump(*views)
    b.must("upgrade")
    new = b.dump(*views)
    return old == new, "; ".join(f"{v} {len(new[v]):,} rows, {'same' if old[v] == new[v] else 'DIFFERENT'}" for v in views)


@case("TC-57", "R13", "fact_delivery against 2.5.3, all columns except customer_key", "regression", "A", WK_BASE,
      WK_STEPS + "3. Same five nights with 2.5.3\n4. Compare fact_delivery row by row",
      "Same 8,147 tickets, dates, gallons, prices, revenue and margin. customer_key may differ, that is intended.")
def _(n):
    sql = "SELECT ticket_no, delivery_dt, plant_cd, truck_no, gallons, price_per_gal, cost_per_gal, revenue_amt, margin_amt, load_dt FROM fact_delivery ORDER BY 1"
    new, old = week().q(sql), base().q(sql)
    diff = sum(a != b for a, b in zip(new, old)) + abs(len(new) - len(old))
    return new == old and len(new) == 8147, f"{len(new):,} tickets, 2.5.3: {len(old):,}. {diff} different."


# ------------------------------------------------------------------ run

def main():
    global A
    ap = argparse.ArgumentParser(description="Release test for CR-0417")
    ap.add_argument("--build", required=True, type=Path)
    ap.add_argument("--baseline", required=True, type=Path)
    ap.add_argument("--db", required=True, type=Path)
    ap.add_argument("--work", required=True, type=Path)
    ap.add_argument("--only", default="")
    ap.add_argument("--run-date", default=dt.date.today().isoformat())
    A = ap.parse_args()
    for p in (A.build, A.baseline, A.db):
        if not p.is_file():
            sys.exit(f"not found: {p}")
    A.work.mkdir(parents=True, exist_ok=True)
    if any(A.work.iterdir()):
        sys.exit(f"{A.work} is not empty. Give a new folder so each run starts clean.")
    only = {x.strip().upper() for x in A.only.split(",") if x.strip()}
    if only - {c["id"] for c in CASES}:
        sys.exit(f"no such case: {', '.join(sorted(only - {c['id'] for c in CASES}))}")
    clean = hashlib.sha256(A.db.read_bytes()).hexdigest()

    print(f"Build under test {A.build.name}, baseline {A.baseline.name}")
    check_expected()
    rows = []
    for c in CASES:
        if only and c["id"] not in only:
            continue
        expect, defect = c["expect"], c["defect"]
        try:
            res = c["fn"](c["id"])
            ok, actual = bool(res[0]), res[1]
            if len(res) > 2:
                expect = res[2]
            if len(res) > 3:
                defect = res[3]
        except Exception as ex:             # the build broke, or left something the case cannot read
            ok, defect, actual = False, "new", f"Case could not finish: {type(ex).__name__}: {ex}"
        rows.append([c["id"], c["req"], c["what"], c["kind"], c["prio"], c["setup"], c["steps"], expect, actual,
                     "Pass" if ok else "Fail", "" if ok else (defect or "new"), A.run_date])
        print(f"{c['id']}  {c['req']:<12}{'Pass' if ok else 'FAIL'}  {'' if ok else (defect or 'new'):<11}{c['what']}")
        if not ok:
            print(f"          {actual}")
    with open(A.work / "results.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["Case ID", "Requirement", "What is tested", "Type", "Priority", "Set-up and test data", "Steps",
                    "Expected result", "Actual result", "Status", "Defect ID", "Run date"])
        w.writerows(rows)
    if hashlib.sha256(A.db.read_bytes()).hexdigest() != clean:
        sys.exit("The clean database was changed during the run. Results are not valid.")
    n = Counter(r[9] for r in rows)
    print(f"\n{len(rows)} cases run, {n['Pass']} passed, {n['Fail']} failed. Results in {A.work / 'results.csv'}")
    return 1 if n["Fail"] else 0


if __name__ == "__main__":
    sys.exit(main())
