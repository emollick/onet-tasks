# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## test\_4.7.0.py

[Open the file](output/test_4.7.0.py) · Python code, 45 KB

```
#!/usr/bin/env python3
"""
YardTicket 4.7.0 database test (CR-147): upgrade and rollback, any site, any build.

  python test_4.7.0.py SITE.db upgrade_4.7.0.sql rollback_4.7.0.sql --schedule SCHEDULE.csv

SITE.db is a copy of the site's 4.6.0 file. It is only read; all work is done on temporary copies.

Optional:
  --schedule FILE  the site's new discount schedule. Left out, a made-up one is used.
  --csv FILE       also write the results to FILE, in the column order of the Tests tab.
  --keep FOLDER    keep the working copies: base.db is 4.6.0, up.db is just upgraded, and
                   T06.db and so on are what each test left behind.
  --sqlite3 PATH   the sqlite3 program, if it is not on the path. With no sqlite3 program the
                   .sql files are run from Python (executescript) instead.

Needs Python 3.8 or later and nothing else. Exit code: 0 no failures, 1 failures,
2 could not start. Every expected count is read from SITE.db when it runs.
"""
import argparse
import csv
import hashlib
import os
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import time
from datetime import date, datetime, timedelta

SHARE_COLS = ["cust_id_1", "pct_1", "cust_id_2", "pct_2", "cust_id_3", "pct_3"]
AUDITED = ["gross_lb", "tare_lb", "moist", "test_wt", "fm", "void"]
FIRST_EFF = "1900-01-01"
GONE_ON_PURPOSE = {"idx_ticket_cust1"}          # CR item 9
NEW_INDEX = "idx_split_cust"                    # CR item 9

# Every owner on a 4.6.0 ticket. A blank pct_1 means 100 (data dictionary, ticket.pct_1).
OLD_SHARES = """
  SELECT ticket_id, 1 AS line_no, cust_id_1 AS cust_id, COALESCE(pct_1, 100.0) AS pct
    FROM {db}.ticket WHERE cust_id_1 IS NOT NULL
  UNION ALL SELECT ticket_id, 2, cust_id_2, pct_2 FROM {db}.ticket WHERE cust_id_2 IS NOT NULL
  UNION ALL SELECT ticket_id, 3, cust_id_3, pct_3 FROM {db}.ticket WHERE cust_id_3 IS NOT NULL"""

TESTS = []


class NotRun(Exception):
    """The site's data, or an earlier failure, leaves nothing to test."""


def test(no, cr, what, how):
    def add(fn):
        TESTS.append((no, cr, what, how, fn))
        return fn
    return add


# ---- helpers ---------------------------------------------------------------

def n(x):
    return f"{x:,}"


def day(iso, plus):
    return (date.fromisoformat(iso) + timedelta(days=plus)).isoformat()


def file_hash(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def open_db(path, old=None):
    """Open the way YardTicket does, foreign_keys = ON. `old` is attached as old."""
    con = sqlite3.connect(path, isolation_level=None)
    con.execute("PRAGMA foreign_keys = ON")
    if old:
        con.execute("ATTACH ? AS old", (old,))
    return con


def one(con, sql, args=()):
    return con.execute(sql, args).fetchone()[0]


def cols(con, table, db="main"):
    return [r[1] for r in con.execute(f'PRAGMA {db}.table_info("{table}")')]


def diff(con, a, b):
    """Rows of query a that are not in b, and the other way round."""
    return (con.execute(f"SELECT * FROM ({a}) EXCEPT SELECT * FROM ({b})").fetchall(),
            con.execute(f"SELECT * FROM ({b}) EXCEPT SELECT * FROM ({a})").fetchall())


def both_ways(missing, extra):
    if not missing and not extra:
        return "No differences"
    return f"{n(len(missing))} missing, {n(len(extra))} extra"


def objects(con, kind, db="main"):
    return {r[0] for r in con.execute(
        f"SELECT name FROM {db}.sqlite_master WHERE type = ? AND name NOT LIKE 'sqlite_%'", (kind,))}


def contents(path):
    """Everything in the file, as text, to prove a refused script changed nothing."""
    con = sqlite3.connect(path)
    try:
        return hashlib.sha256("\n".join(con.iterdump()).encode()).hexdigest()
    finally:
        con.close()


def refused(con, sql, args=()):
    """The error text if the statement is refused, None if it went in."""
    try:
        con.execute(sql, args)
        return None
    except sqlite3.Error as e:
        return str(e)


class Site:
    def __init__(self, opt, folder):
        self.opt, self.folder = opt, folder
        self.base = os.path.join(folder, "base.db")
        self.up = os.path.join(folder, "up.db")
        self.upgrade_result = None
        self.test_no = None
        self.con = None

    # Each test that writes gets its own copy of the upgraded file.
    def path(self):
        return os.path.join(self.folder, f"{self.test_no}.db")

    def fresh(self):
        shutil.copyfile(self.up, self.path())
        return self.reopen()

    def reopen(self):
        self.close()
        self.con = open_db(self.path(), self.base)
        return self.con

    def close(self):
        if self.con:
            self.con.close()
            self.con = None

    def run(self, script, db):
        """Run a .sql file as the install does. Returns (exit code, messages)."""
        if self.opt.sqlite3:
            with open(script, "rb") as f:
                p = subprocess.run([self.opt.sqlite3, "-bail", db], stdin=f,
                                   stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            return p.returncode, " ".join(p.stdout.decode(errors="replace").split())
        con = sqlite3.connect(db)
        try:
            with open(script, encoding="utf-8") as f:
                con.executescript(f.read())
            return 0, ""
        except sqlite3.Error as e:
            return 1, str(e)
        finally:
            con.close()                         # drops an unfinished transaction, as -bail does


def customers(con, how_many):
    """Real customers; test ones are added to the copy only if the site has too few."""
    ids = [r[0] for r in con.execute("SELECT cust_id FROM customer ORDER BY cust_id LIMIT ?", (how_many,))]
    while len(ids) < how_many:
        ids.append(con.execute("INSERT INTO customer (acct_no, name, kind) VALUES (?, 'Test', 'GROWER')",
                               (f"TEST{len(ids)}",)).lastrowid)
    return ids


def last_day(con):
    return one(con, "SELECT COALESCE(MAX(date_out), '2025-01-01') FROM ticket")


def add_ticket(con, shares, gross=76660, tare=27120, date_in=None, date_out="last", commodity=None,
               moist=None, test_wt=None, fm=None, void=0):
    """Enter one inbound ticket. shares is a list of percents, or of (cust_id, percent)."""
    if date_out == "last":
        date_out = last_day(con)
    if commodity is None:
        commodity = one(con, "SELECT MIN(commodity_id) FROM commodity")
    number = one(con, "SELECT COALESCE(MAX(ticket_no), 0) + 1 FROM ticket")
    tid = con.execute(
        "INSERT INTO ticket (ticket_no, direction, date_in, time_in, date_out, time_out, commodity_id,"
        " gross_lb, tare_lb, moist, test_wt, fm, void) VALUES (?,'I',?,'08:00',?,?,?,?,?,?,?,?,?)",
        (number, date_in or date_out or last_day(con), date_out, "08:20" if date_out else None, commodity,
         gross, tare, moist, test_wt, fm, void)).lastrowid
    if shares and not isinstance(shares[0], tuple):
        shares = list(zip(customers(con, len(shares)), shares))
    for line, (cust, pct) in enumerate(shares, 1):
        con.execute("INSERT INTO ticket_split (ticket_id, line_no, cust_id, pct) VALUES (?,?,?,?)",
                    (tid, line, cust, pct))
    return tid


def audit_rows(con, tid):
    return con.execute("SELECT column_name, old_value, new_value FROM ticket_audit"
                       " WHERE ticket_id = ? ORDER BY audit_id", (tid,)).fetchall()


# ---- discount schedules ----------------------------------------------------

def read_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return [(r["commodity"].strip(), r["factor"].strip(), r["eff_date"].strip(),
                 float(r["from_val"]), float(r["to_val"]), float(r["cents"])) for r in csv.DictReader(f)]


def new_schedule(site, con):
    """The site's CSV, or a made-up one: every factor but the last, 5 cents more, 30 days out."""
    if site.opt.schedule:
        return read_csv(site.opt.schedule)
    old = con.execute("SELECT m.code, d.factor, d.from_val, d.to_val, d.cents FROM old.disc_sched d"
                      " JOIN commodity m USING (commodity_id) ORDER BY d.commodity_id, d.factor, d.from_val").fetchall()
    if not old:
        raise NotRun("This site has no discount schedule and no CSV was given")
    pairs = list(dict.fromkeys(r[:2] for r in old))
    keep_old = set(pairs[-1:]) if len(pairs) > 1 else set()
    eff = day(last_day(con), 30)
    return [(c, f, eff, lo, hi, cents + 5) for c, f, lo, hi, cents in old if (c, f) not in keep_old]


def load_schedule(con, rows):
    unknown = sorted({r[0] for r in rows} - {r[0] for r in con.execute("SELECT code FROM commodity")})
    if unknown:
        raise NotRun(f"The schedule has commodities this site does not: {', '.join(unknown)}. See T17")
    for code, factor, eff, lo, hi, cents in rows:
        con.execute(
            "INSERT INTO disc_sched (commodity_id, factor, eff_date, from_val, to_val, cents)"
            " SELECT commodity_id, ?, ?, ?, ?, ? FROM commodity WHERE code = ?", (factor, eff, lo, hi, cents, code))


def right_cents(old_rows, new_rows, code, factor, grade, out):
    """Work out the discount by CR item 4, without using the view."""
    rows = [(FIRST_EFF, lo, hi, c) for cd, f, lo, hi, c in old_rows if (cd, f) == (code, factor)]
    rows += [(eff, lo, hi, c) for cd, f, eff, lo, hi, c in new_rows if (cd, f) == (code, factor)]
    started = [r[0] for r in rows if r[0] <= out]
    if not started:
        return 0.0
    return sum(c for eff, lo, hi, c in rows if eff == max(started) and lo <= grade < hi)


def check_dates(con, new_rows, pairs, plan):
    """Enter one load per grade step for each (date_in, date_out) and compare cents with the CR rule."""
    old_rows = con.execute("SELECT m.code, d.factor, d.from_val, d.to_val, d.cents FROM old.disc_sched d"
                           " JOIN commodity m USING (commodity_id)").fetchall()
    ids = dict(con.execute("SELECT code, commodity_id FROM commodity"))
    field = {"MOIST": "moist", "TW": "test_wt", "FM": "fm"}
    owner = [(customers(con, 1)[0], 100.0)]
    tried, wrong = 0, []
    con.execute("BEGIN")
    for code, factor in pairs:
        steps = {r[2] for r in old_rows if r[:2] == (code, factor)}
        steps |= {r[3] for r in new_rows if r[:2] == (code, factor)}
        grades = sorted(steps | {round(s - 0.1, 1) for s in steps if s >= 0.1})
        for date_in, date_out in plan(code, factor):
            for g in grades:
                tid = add_ticket(con, owner, date_in=date_in, date_out=date_out, commodity=ids[code],
                                 **{field[factor]: g})
                got = con.execute("SELECT disc_cents FROM v_settlement WHERE ticket_id = ?", (tid,)).fetchone()
                got = got[0] if got else None
                want = right_cents(old_rows, new_rows, code, factor, g, date_out)
                tried += 1
                if got is None or abs(got - want) > 1e-9:
                    wrong.append(f"{code} {factor} {g:g}, out {date_out}, gives {'no line' if got is None else f'{got:g} cents'},"
                                 f" should be {want:g}")
    con.execute("COMMIT")
    if not tried:
        raise NotRun("No grades to try")
    return tried, wrong


def dated_test(site, offsets, pairs=None, extra=None):
    """offsets are (date in, date out) in days from each effective date in the schedule."""
    con = site.fresh()
    rows = new_schedule(site, con)
    if extra:
        rows = rows + extra(rows)
    load_schedule(con, rows)
    effs = sorted({r[2] for r in rows})
    if pairs is None:
        chosen = sorted({r[:2] for r in rows})
        plan = lambda c, f: [(day(e, a), day(e, b)) for e in sorted({r[2] for r in rows if r[:2] == (c, f)})
                             for a, b in offsets]
    else:
        chosen = pairs(con, rows)
        plan = lambda c, f: [(day(e, a), day(e, b)) for e in effs for a, b in offsets]
    tried, wrong = check_dates(con, rows, chosen, plan)
    actual = f"{n(tried)} loads, all correct" if not wrong else \
        f"{n(len(wrong))} of {n(tried)} loads wrong. First one: {wrong[0]}"
    return f"{n(tried)} loads, all correct", actual, not wrong


# ---- the upgrade -----------------------------------------------------------

@test("T01", "-", "Upgrade runs clean", "sqlite3 -bail on a fresh copy")
def t(site):
    code, said = site.upgrade_result
    return "Exit 0, no messages", f"Exit {code}, {said or 'no messages'}", code == 0 and not said


@test("T02", "-", "File is sound after upgrade", "PRAGMA integrity_check; PRAGMA foreign_key_check")
def t(site):
    con = site.fresh()
    ok = one(con, "PRAGMA main.integrity_check")
    fk = con.execute("PRAGMA main.foreign_key_check").fetchall()
    return "ok; no rows", f"{ok}; {n(len(fk)) if fk else 'no'} rows", ok == "ok" and not fk


@test("T03", "-", "Version recorded, other tables untouched",
      "schema_version has one new row. Every table except ticket and disc_sched: EXCEPT both ways")
def t(site):
    con = site.fresh()
    new = con.execute("SELECT version FROM schema_version EXCEPT SELECT version FROM old.schema_version").fetchall()
    others = sorted(objects(con, "table", "old") - {"ticket", "disc_sched", "schema_version"})
    bad = []
    for tb in others:
        if tb not in objects(con, "table"):
            bad.append(tb + " gone")
        elif any(diff(con, f'SELECT * FROM old."{tb}"', f'SELECT * FROM main."{tb}"')) or \
                one(con, f'SELECT COUNT(*) FROM old."{tb}"') != one(con, f'SELECT COUNT(*) FROM main."{tb}"'):
            bad.append(tb + " changed")
    counts = ", ".join(f"{tb} {n(one(con, f'SELECT COUNT(*) FROM old.{chr(34)}{tb}{chr(34)}'))}" for tb in others)
    versions = ", ".join(r[0] for r in new) or "no new row"
    return f"4.7.0; {counts}; no differences", f"{versions}; {'; '.join(bad) if bad else counts + '; no differences'}", \
        versions == "4.7.0" and not bad


@test("T04", "2", "No tickets lost, void and open included", "COUNT(*), void = 1, date_out IS NULL, before and after")
def t(site):
    con = site.fresh()
    q = "SELECT COUNT(*), COALESCE(SUM(void), 0), COALESCE(SUM(date_out IS NULL), 0) FROM {}.ticket"
    say = lambda r: f"{n(r[0])} tickets, {n(r[1])} void, {n(r[2])} open"
    old, new = (con.execute(q.format(d)).fetchone() for d in ("old", "main"))
    return say(old), say(new), old == new


@test("T05", "2", "Six share columns gone, no other ticket data changed",
      "PRAGMA table_info(ticket); EXCEPT both ways on all the other columns")
def t(site):
    con = site.fresh()
    keep = [c for c in cols(con, "ticket", "old") if c not in SHARE_COLS]
    now = cols(con, "ticket")
    if keep != now:
        return f"{len(keep)} columns, no differences", f"Columns now: {', '.join(now)}", False
    c = ", ".join(f'"{x}"' for x in keep)
    d = both_ways(*diff(con, f"SELECT {c} FROM old.ticket", f"SELECT {c} FROM main.ticket"))
    return f"{len(keep)} columns, no differences", f"{len(now)} columns, {d[0].lower() + d[1:]}", d == "No differences"


@test("T06", "2", "Every owner and percent is carried into ticket_split",
      "Owners 1-3 from the 4.6.0 ticket (blank pct_1 = 100) against ticket_split, EXCEPT both ways")
def t(site):
    con = site.fresh()
    want = OLD_SHARES.format(db="old")
    missing, extra = diff(con, want, "SELECT ticket_id, line_no, cust_id, pct FROM main.ticket_split")
    total = one(con, f"SELECT COUNT(*) FROM ({want})")
    expect = f"{n(total)} shares, no differences"
    if not missing and not extra:
        return expect, expect, True
    con.execute("CREATE TEMP TABLE lost (ticket_id INTEGER)")
    con.executemany("INSERT INTO lost VALUES (?)", {(r[0],) for r in missing})
    k = con.execute("SELECT COUNT(*), SUM(pct_1 IS NULL), MIN(ticket_no), MAX(ticket_no), MIN(date_in), MAX(date_in)"
                    " FROM old.ticket JOIN lost USING (ticket_id)").fetchone()
    said = f"{n(len(missing))} shares missing, {n(len(extra))} extra."
    if missing:
        said += (f" {n(k[0])} tickets lost an owner; {n(k[1])} of them had pct_1 blank in 4.6.0."
                 f" No. {k[2]} to {k[3]}, dated {k[4]} to {k[5]}")
    return expect, said, False


# ---- shares ----------------------------------------------------------------

@test("T07", "1", "Six shares go in, a seventh does not; three decimals are kept",
      "INSERT six shares of 16.667 (last 16.665), read back; INSERT line 7")
def t(site):
    con = site.fresh()
    pcts = [16.667] * 5 + [16.665]
    tid = add_ticket(con, pcts)
    got = [r[0] for r in con.execute("SELECT pct FROM ticket_split WHERE ticket_id = ? ORDER BY line_no", (tid,))]
    err = refused(con, "INSERT INTO ticket_split VALUES (?, 7, ?, 1)", (tid, customers(con, 7)[6]))
    return "6 rows, same percents; line 7 refused", \
        f"{len(got)} rows, {'same percents' if got == pcts else got}; line 7 {'refused' if err else 'went in'}", \
        got == pcts and bool(err)


@test("T08", "1", "Percent must be more than 0 and not more than 100", "INSERT 0, -5, 100.001; then 0.001 and 100")
def t(site):
    con = site.fresh()
    tid = add_ticket(con, [50.0])
    cust = customers(con, 1)[0]
    wrong = [str(p) for p, good in ((0, 0), (-5, 0), (100.001, 0), (0.001, 1), (100, 1))
             if (refused(con, "INSERT INTO ticket_split VALUES (?, 2, ?, ?)", (tid, cust, p)) is None) != bool(good)
             or con.execute("DELETE FROM ticket_split WHERE ticket_id = ? AND line_no = 2", (tid,)) is None]
    return "First three refused, last two accepted", \
        "Wrong answer for " + ", ".join(wrong) if wrong else "First three refused, last two accepted", not wrong


@test("T09", "1", "A line number is used once on a ticket", "INSERT line 1 a second time")
def t(site):
    con = site.fresh()
    tid = add_ticket(con, [50.0])
    err = refused(con, "INSERT INTO ticket_split VALUES (?, 1, ?, 50)", (tid, customers(con, 2)[1]))
    return "UNIQUE error", err or "Went in", bool(err) and "UNIQUE" in err


@test("T10", "1", "The customer has to exist", "INSERT a share for a cust_id that is not there, foreign_keys = ON")
def t(site):
    con = site.fresh()
    tid = add_ticket(con, [50.0])
    err = refused(con, "INSERT INTO ticket_split VALUES (?, 2, (SELECT MAX(cust_id) + 1 FROM customer), 50)", (tid,))
    return "FOREIGN KEY error", err or "Went in", bool(err) and "FOREIGN KEY" in err


# ---- settlement ------------------------------------------------------------

@test("T11", "3", "v_settlement keeps its columns", "PRAGMA table_info(v_settlement) before and after")
def t(site):
    con = site.fresh()
    a, b = cols(con, "v_settlement", "old"), cols(con, "v_settlement")
    return f"{len(a)} columns, same names and order", \
        f"{len(b)} columns, same names and order" if a == b else ", ".join(b), a == b


@test("T12", "3", "v_settlement gives the same lines and figures for every existing ticket",
      "EXCEPT both ways, 4.6.0 copy attached")
def t(site):
    con = site.fresh()
    missing, extra = diff(con, "SELECT * FROM old.v_settlement", "SELECT * FROM main.v_settlement")
    total, now = (one(con, f"SELECT COUNT(*) FROM {d}.v_settlement") for d in ("old", "main"))
    expect = f"{n(total)} lines, no differences"
    said = f"{n(now)} lines, {both_ways(missing, extra)[0].lower() + both_ways(missing, extra)[1:]}"
    if missing:
        c = cols(con, "v_settlement", "old")
        lb, amt, dt = (c.index(x) for x in ("net_lb", "disc_amt", "date_out"))
        said += (f". Missing: {n(sum(r[lb] or 0 for r in missing))} lb,"
                 f" ${sum(r[amt] or 0 for r in missing):,.2f} discount,"
                 f" out {min(r[dt] for r in missing)} to {max(r[dt] for r in missing)}")
    return expect, said, not missing and not extra and total == now


@test("T13", "3", "On existing tickets the shares add to the ticket net",
      "SUM(net_lb) by ticket against gross - tare (tickets with no lines at all are T12)")
def t(site):
    con = site.fresh()
    total = one(con, "SELECT COUNT(DISTINCT ticket_id) FROM main.v_settlement")
    bad = con.execute("SELECT k.ticket_no FROM main.ticket k JOIN main.v_settlement v USING (ticket_id)"
                      " GROUP BY k.ticket_id HAVING SUM(v.net_lb) <> k.gross_lb - k.tare_lb").fetchall()
    if not total:
        raise NotRun("No settled tickets at this site")
    return "0 tickets off", f"{n(len(bad))} of {n(total)} tickets off", not bad


@test("T14", "3", "A five-way split settles and adds to the net",
      "Enter one load, 49,540 lb net, five owners at 20%; query v_settlement")
def t(site):
    con = site.fresh()
    tid = add_ticket(con, [20.0] * 5)
    got = [r[0] for r in con.execute("SELECT net_lb FROM v_settlement WHERE ticket_id = ? ORDER BY line_no", (tid,))]
    return "5 lines of 9,908 lb, sum 49,540", f"{len(got)} lines: {', '.join(n(g) for g in got)}; sum {n(sum(got))}", \
        got == [9908] * 5


@test("T15", "3", "Uneven splits: each share to the pound, line 1 takes what is left",
      "16 loads, four nets by four splits of 4, 5 and 6 owners with three decimals; worked out by hand rule")
def t(site):
    con = site.fresh()
    splits = ([40.005, 33.333, 13.331, 13.331], [33.334, 16.667, 16.667, 16.666, 16.666],
              [11.111, 22.222, 22.222, 22.222, 22.223], [16.665] + [16.667] * 5)
    bad = 0
    for pcts in splits:
        for gross, tare in ((76660, 27120), (27000, 13020), (79940, 26020), (45920, 21560)):
            net = gross - tare
            rest = [int((net * round(p * 1000) + 50000) // 100000) for p in pcts[1:]]
            tid = add_ticket(con, pcts, gross, tare)
            got = [r[0] for r in con.execute(
                "SELECT net_lb FROM v_settlement WHERE ticket_id = ? ORDER BY line_no", (tid,))]
            bad += got != [net - sum(rest)] + rest or sum(got) != net
    return "16 loads, all correct", f"16 loads, {bad} wrong" if bad else "16 loads, all correct", not bad


# ---- discount schedules ----------------------------------------------------

@test("T16", "4", "Schedule rows already there get 1900-01-01 and keep their values",
      "disc_sched against the 4.6.0 copy, EXCEPT both ways")
def t(site):
    con = site.fresh()
    c = ", ".join(cols(con, "disc_sched", "old"))
    total = one(con, "SELECT COUNT(*) FROM old.disc_sched")
    m, x = diff(con, f"SELECT {c}, '{FIRST_EFF}' FROM old.disc_sched", f"SELECT {c}, eff_date FROM main.disc_sched")
    return f"{n(total)} rows, no differences", \
        f"{n(one(con, 'SELECT COUNT(*) FROM main.disc_sched'))} rows, {both_ways(m, x).lower()}", not m and not x


@test("T17", "4", "The site's schedule CSV is sound and loads",
      "Codes exist; ranges start at 0 with no gap or overlap; INSERT every row")
def t(site):
    if not site.opt.schedule:
        raise NotRun("No --schedule file given")
    con = site.fresh()
    rows = read_csv(site.opt.schedule)
    bad = []
    for key in sorted({r[:3] for r in rows}):
        steps = sorted(r[3:5] for r in rows if r[:3] == key)
        date.fromisoformat(key[2])
        if steps[0][0] != 0 or any(lo >= hi for lo, hi in steps) or \
                any(a[1] != b[0] for a, b in zip(steps, steps[1:])):
            bad.append(" ".join(key))
    expect = f"{len(rows)} rows in, no gaps or overlaps"
    try:
        load_schedule(con, rows)
    except NotRun as e:
        return expect, str(e).replace(". See T17", ""), False
    total = one(con, "SELECT COUNT(*) FROM disc_sched WHERE eff_date <> ?", (FIRST_EFF,))
    return expect, \
        f"{total} rows in, {'gap or overlap in ' + ', '.join(bad) if bad else 'no gaps or overlaps'}", \
        total == len(rows) and not bad


@test("T18", "4", "Loading the new schedule leaves earlier tickets alone",
      "v_settlement before and after the load, tickets out before the effective date")
def t(site):
    con = site.fresh()
    rows = new_schedule(site, con)
    cut = min(r[2] for r in rows)
    con.execute("CREATE TEMP TABLE before AS SELECT * FROM main.v_settlement WHERE date_out < ?", (cut,))
    load_schedule(con, rows)
    m, x = diff(con, "SELECT * FROM before", f"SELECT * FROM main.v_settlement WHERE date_out < '{cut}'")
    total = n(one(con, "SELECT COUNT(*) FROM before"))
    return f"{total} lines, no differences", f"{total} lines, {both_ways(m, x).lower()}", not m and not x


@test("T19", "4", "Day before the effective date: old schedule", "One load at every grade step, date out = day before")
def t(site):
    return dated_test(site, [(-1, -1)])


@test("T20", "4", "On the effective date: new schedule", "One load at every grade step, date out = effective date")
def t(site):
    return dated_test(site, [(0, 0)])


@test("T21", "4", "Day after the effective date: new schedule", "One load at every grade step, date out = day after")
def t(site):
    return dated_test(site, [(1, 1)])


@test("T22", "4", "The date out counts, not the date in", "Loads in the day before and out the day after")
def t(site):
    return dated_test(site, [(-1, 1)])


@test("T23", "4", "A schedule stays in force until a later one starts",
      "Add a third schedule 60 days on, 7 cents more; loads the day before and the day after each date")
def t(site):
    third = lambda rows: [(c, f, day(e, 60), lo, hi, cents + 7) for c, f, e, lo, hi, cents in rows
                          if e == max(r[2] for r in rows if r[:2] == (c, f))]
    return dated_test(site, [(-1, -1), (1, 1)], extra=third)


@test("T24", "4", "A factor with no new rows stays on its old schedule",
      "Loads at every grade step of the factors the new schedule leaves out, day before, same day, day after")
def t(site):
    def left_out(con, rows):
        old = set(con.execute("SELECT m.code, d.factor FROM old.disc_sched d JOIN commodity m USING (commodity_id)"))
        pairs = sorted(old - {r[:2] for r in rows})
        if not pairs:
            raise NotRun("The new schedule covers every factor")
        return pairs
    return dated_test(site, [(-1, -1), (0, 0), (1, 1)], pairs=left_out)


# ---- audit -----------------------------------------------------------------

GRADES = dict(moist=14.2, test_wt=56.5, fm=1.2)
CHANGES = dict(gross_lb=(76660, 76680), tare_lb=(27120, 27140), moist=(14.2, 14.9),
               test_wt=(56.5, 57.0), fm=(1.2, 2.4), void=(0, 1))


def audit_each(site, start, values):
    """One closed ticket and one change per field. Returns fields with the wrong audit rows."""
    con = site.fresh()
    wrong = []
    for field, (old, new) in values.items():
        tid = add_ticket(con, [100.0], **start)
        con.execute(f"UPDATE ticket SET {field} = ? WHERE ticket_id = ?", (new, tid))
        if audit_rows(con, tid) != [(field, old, new)]:
            wrong.append(field)
    good = len(values) - len(wrong)
    return f"{len(values)} changes, {len(values)} correct rows", \
        f"{len(values)} changes, {good} correct rows" + (f". No correct row for {', '.join(wrong)}" if wrong else ""), \
        not wrong, con


@test("T25", "5", "Changing a value on a closed ticket is audited: old, new and time",
      "UPDATE each of gross, tare, moisture, test weight, FM and void, one at a time")
def t(site):
    expect, said, ok, con = audit_each(site, GRADES, CHANGES)
    late = one(con, "SELECT COUNT(*) FROM ticket_audit WHERE changed_at IS NULL"
                    " OR abs(julianday('now', 'localtime') - julianday(changed_at)) > 2.0 / 1440")
    return expect + ", right time", said + (f"; {late} with the wrong time" if late else ", right time"), ok and not late


@test("T26", "5", "Several fields changed in one save: one row for each",
      "One UPDATE of all six fields; a second UPDATE of two")
def t(site):
    con = site.fresh()
    tid = add_ticket(con, [100.0], **GRADES)
    con.execute("UPDATE ticket SET gross_lb=76680, tare_lb=27140, moist=14.9, test_wt=57.0, fm=2.4, void=1"
                " WHERE ticket_id=?", (tid,))
    first = len(audit_rows(con, tid))
    con.execute("UPDATE ticket SET gross_lb=76700, tare_lb=27140, moist=15.1 WHERE ticket_id=?", (tid,))
    second = len(audit_rows(con, tid)) - first
    return "6 rows, then 2", f"{first} rows, then {second}", (first, second) == (6, 2)


@test("T27", "5", "A grade filled in after closing is audited",
      "Closed ticket with blank grades: UPDATE moisture, test weight and FM from blank")
def t(site):
    return audit_each(site, {}, {f: (None, v) for f, v in GRADES.items()})[:3]


@test("T28", "5", "A grade or weight blanked out is audited",
      "Closed ticket: UPDATE moisture, test weight, FM, gross and tare to NULL")
def t(site):
    return audit_each(site, GRADES, {f: (CHANGES[f][0], None) for f in AUDITED if f != "void"})[:3]


@test("T29", "5", "Open tickets are not audited, and closing one writes nothing",
      "Open ticket: UPDATE gross and void; then UPDATE tare, grades and date_out together")
def t(site):
    con = site.fresh()
    tid = add_ticket(con, [100.0], tare=None, date_out=None)
    con.execute("UPDATE ticket SET gross_lb = gross_lb + 20, void = 1 WHERE ticket_id = ?", (tid,))
    con.execute("UPDATE ticket SET void = 0, tare_lb = 27120, moist = 14.2, fm = 1.2, date_out = ?"
                " WHERE ticket_id = ?", (last_day(con), tid))
    rows = audit_rows(con, tid)
    return "0 rows", f"{len(rows)} rows", not rows


@test("T30", "5", "Saving with no change writes nothing",
      "UPDATE all six fields to the values they already have, on a graded and an ungraded closed ticket")
def t(site):
    con = site.fresh()
    ids = [add_ticket(con, [100.0], **GRADES), add_ticket(con, [100.0])]
    for tid in ids:
        con.execute("UPDATE ticket SET " + ", ".join(f"{c} = {c}" for c in AUDITED) + " WHERE ticket_id = ?", (tid,))
    rows = sum(len(audit_rows(con, tid)) for tid in ids)
    return "0 rows", f"{rows} rows", not rows


# ---- speed -----------------------------------------------------------------

@test("T31", "6", "One month of v_settlement in under one second",
      "Busiest month, all columns, new schedule loaded; slowest of 5 runs")
def t(site):
    con = site.fresh()
    try:
        load_schedule(con, new_schedule(site, con))
    except NotRun:
        pass
    top = con.execute("SELECT substr(date_out, 1, 7), COUNT(*) FROM old.v_settlement GROUP BY 1 ORDER BY 2 DESC").fetchone()
    if not top:
        raise NotRun("No settled tickets at this site")
    times = []
    for _ in range(5):
        con = site.reopen()
        start = time.perf_counter()
        got = con.execute("SELECT * FROM main.v_settlement WHERE date_out BETWEEN ? AND ?",
                          (top[0] + "-01", top[0] + "-31")).fetchall()
        times.append(time.perf_counter() - start)
    return "Under 1 second", f"{max(times):.3f} seconds ({top[0]}, {n(len(got))} lines)", max(times) < 1


# ---- second run and rollback -----------------------------------------------

@test("T32", "7", "Upgrade on a file that already has 4.7.0 stops and changes nothing",
      "Load the schedule, make one audit row, run the upgrade again; compare a full dump before and after")
def t(site):
    con = site.fresh()
    try:
        load_schedule(con, new_schedule(site, con))
    except NotRun:
        pass
    con.execute("UPDATE ticket SET moist = 14.9 WHERE ticket_id = ?", (add_ticket(con, [100.0], **GRADES),))
    site.close()
    before = contents(site.path())
    code, said = site.run(site.opt.upgrade, site.path())
    same = contents(site.path()) == before
    return "Error exit, file unchanged", f"Exit {code}, {said or 'no messages'}; file {'unchanged' if same else 'CHANGED'}", \
        code != 0 and same


@test("T33", "8", "Rollback straight after the upgrade returns v_settlement",
      "Run the rollback; v_settlement against the 4.6.0 copy, EXCEPT both ways")
def t(site):
    site.fresh()
    site.close()
    code, said = site.run(site.opt.rollback, site.path())
    con = site.reopen()
    m, x = diff(con, "SELECT * FROM old.v_settlement", "SELECT * FROM main.v_settlement")
    total = n(one(con, "SELECT COUNT(*) FROM old.v_settlement"))
    return f"Exit 0; {total} lines, no differences", \
        f"Exit {code}{', ' + said if said else ''}; {n(one(con, 'SELECT COUNT(*) FROM main.v_settlement'))} lines, " \
        f"{both_ways(m, x).lower()}", code == 0 and not m and not x


@test("T34", "8", "Rollback returns the rest of 4.6.0",
      "Version, columns, indexes, triggers, views, every table against the 4.6.0 copy (blank pct_1 may come "
      "back as 100); DELETE is refused")
def t(site):
    site.fresh()
    site.close()
    site.run(site.opt.rollback, site.path())
    con = site.reopen()
    bad = []
    for kind in ("table", "index", "trigger", "view"):
        changed = objects(con, kind) ^ objects(con, kind, "old")
        if changed:
            bad.append(f"{kind} {', '.join(sorted(changed))}")
    for tb in sorted(objects(con, "table", "old") & objects(con, "table")):
        info = [con.execute(f'PRAGMA {d}.table_info("{tb}")').fetchall() for d in ("old", "main")]
        if info[0] != info[1]:
            bad.append(f"{tb} columns")
            continue
        c = ", ".join("COALESCE(pct_1, 100.0)" if (tb, x) == ("ticket", "pct_1") else f'"{x}"' for x in cols(con, tb))
        m, x = diff(con, f'SELECT {c} FROM old."{tb}"', f'SELECT {c} FROM main."{tb}"')
        if m or x:
            lost = ""
            if tb == "ticket":
                lost = one(con, "SELECT COUNT(*) FROM old.ticket o JOIN main.ticket k USING (ticket_id)"
                                " WHERE o.cust_id_1 IS NOT NULL AND k.cust_id_1 IS NULL")
                lost = f", cust_id_1 blank on {n(lost)}" if lost else ""
            bad.append(f"{tb}: {n(max(len(m), len(x)))} rows differ{lost}")
    tid = con.execute("SELECT MIN(ticket_id) FROM main.ticket").fetchone()[0]
    if tid and not refused(con, "DELETE FROM main.ticket WHERE ticket_id = ?", (tid,)):
        bad.append("a ticket could be deleted")
    return "No differences; version 4.6.0", "; ".join(bad) or "No differences; version 4.6.0", not bad


@test("T35", "8", "Rollback after 4.7.0 has been in use",
      "Load the schedule, change a moisture, enter a one-way and a three-way ticket, then roll back")
def t(site):
    con = site.fresh()
    try:
        load_schedule(con, new_schedule(site, con))
    except NotRun:
        pass
    a = add_ticket(con, [100.0], **GRADES)
    b = add_ticket(con, [33.334, 33.333, 33.333], **GRADES)
    con.execute("UPDATE ticket SET moist = 14.9 WHERE ticket_id = ?", (a,))
    shares = con.execute("SELECT ticket_id, line_no, cust_id, pct FROM ticket_split WHERE ticket_id IN (?,?)"
                         " ORDER BY 1, 2", (a, b)).fetchall()
    cut = one(con, "SELECT COALESCE(MIN(eff_date), '9999') FROM disc_sched WHERE eff_date <> ?", (FIRST_EFF,))
    before = con.execute("SELECT * FROM main.v_settlement WHERE date_out < ? ORDER BY 1, line_no", (cut,)).fetchall()
    site.close()
    code, said = site.run(site.opt.rollback, site.path())
    con = site.reopen()
    bad = [] if code == 0 else [f"exit {code} {said}"]
    if code == 0:
        if con.execute(f"SELECT * FROM ({OLD_SHARES.format(db='main')}) WHERE ticket_id IN (?,?) ORDER BY 1, 2",
                       (a, b)).fetchall() != shares:
            bad.append("owners of the new tickets changed")
        if one(con, "SELECT moist FROM main.ticket WHERE ticket_id = ?", (a,)) != 14.9:
            bad.append("the new moisture was lost")
        if con.execute("SELECT * FROM main.v_settlement WHERE date_out < ? ORDER BY 1, line_no", (cut,)).fetchall() != before:
            bad.append("v_settlement differs from just before the rollback")
        if any(diff(con, "SELECT * FROM old.disc_sched", "SELECT * FROM main.disc_sched")):
            bad.append("disc_sched is not the 4.6.0 schedule")
        if {"ticket_audit", "ticket_split"} & objects(con, "table"):
            bad.append("4.7.0 tables still there")
    good = "Exit 0; new tickets, owners and moisture kept; later schedule and audit rows gone; v_settlement as just before"
    return good, "; ".join(bad) or good, not bad


@test("T36", "8", "Rollback with more than three shares on a ticket stops and changes nothing",
      "Enter a four-way ticket, run the rollback; compare a full dump before and after")
def t(site):
    con = site.fresh()
    add_ticket(con, [25.0] * 4)
    site.close()
    before = contents(site.path())
    code, said = site.run(site.opt.rollback, site.path())
    same = contents(site.path()) == before
    return "Error exit, file unchanged", f"Exit {code}, {said or 'no messages'}; file {'unchanged' if same else 'CHANGED'}", \
        code != 0 and same


@test("T37", "-", "Upgrade goes on again after a rollback",
      "Upgrade, rollback, upgrade; v_settlement against the first upgrade, EXCEPT both ways")
def t(site):
    site.fresh()
    site.close()
    site.run(site.opt.rollback, site.path())
    code, said = site.run(site.opt.upgrade, site.path())
    con = site.reopen()
    con.execute("ATTACH ? AS first", (site.up,))
    m, x = diff(con, "SELECT * FROM first.v_settlement", "SELECT * FROM main.v_settlement")
    d = "No differences" if not m and not x else f"{n(len(m))} missing, {n(len(x))} extra"
    return "Exit 0; no differences", f"Exit {code}{', ' + said if said else ''}; {d.lower()}", code == 0 and not m and not x


# ---- everything else as in 4.6.0 -------------------------------------------

@test("T38", "9", "Every index, trigger and view from 4.6.0 is still there, except idx_ticket_cust1",
      "sqlite_master before and after; idx_split_cust is on ticket_split(cust_id)")
def t(site):
    con = site.fresh()
    lost = []
    for kind in ("index", "trigger", "view"):
        lost += [f"{kind} {o}" for o in sorted(objects(con, kind, "old") - objects(con, kind) - GONE_ON_PURPOSE)]
    split = [r[2] for r in con.execute(f"PRAGMA main.index_info({NEW_INDEX})")]
    if split != ["cust_id"]:
        lost.append(f"index {NEW_INDEX}")
    return "None missing", "Missing: " + ", ".join(lost) if lost else "None missing", not lost


@test("T39", "9", "Ticket delete still refused",
      "DELETE a closed ticket with shares, foreign_keys ON and then OFF; DELETE one with no shares")
def t(site):
    con = site.fresh()
    owned, bare = add_ticket(con, [100.0]), add_ticket(con, [])
    tries = [("with shares, foreign_keys ON", "ON", owned), ("with shares, foreign_keys OFF", "OFF", owned),
             ("no shares, foreign_keys ON", "ON", bare)]
    gone = []
    for name, fk, tid in tries:
        con.execute(f"PRAGMA foreign_keys = {fk}")
        if refused(con, "DELETE FROM main.ticket WHERE ticket_id = ?", (tid,)) is None:
            gone.append(name)
    return "Refused all three times", "Deleted: " + "; ".join(gone) if gone else "Refused all three times", not gone


@test("T40", "9", "Duplicate ticket number refused", "INSERT an existing ticket_no")
def t(site):
    con = site.fresh()
    add_ticket(con, [100.0])
    err = refused(con, "INSERT INTO ticket (ticket_no, direction, date_in, time_in, commodity_id)"
                       " SELECT ticket_no, direction, date_in, time_in, commodity_id FROM main.ticket LIMIT 1")
    return "UNIQUE error", err or "Went in", bool(err) and "UNIQUE" in err


@test("T41", "9", "Tare above gross refused", "UPDATE tare_lb to gross + 20")
def t(site):
    con = site.fresh()
    err = refused(con, "UPDATE ticket SET tare_lb = gross_lb + 20 WHERE ticket_id = ?", (add_ticket(con, [100.0]),))
    return "CHECK error", err or "Went in", bool(err) and "CHECK" in err


@test("T42", "9", "v_open_tickets unchanged; an open five-way load shows once",
      "EXCEPT both ways; then enter an open ticket with five owners")
def t(site):
    con = site.fresh()
    m, x = diff(con, "SELECT * FROM old.v_open_tickets", "SELECT * FROM main.v_open_tickets")

… (the rest is in the original file)
```

## test\_log\_4.7.0.xlsx

[Open the file](output/test_log_4.7.0.xlsx) · Excel workbook, 15 KB

**Sheet: Release**

| YardTicket release test log |   |
|---|---|
| Release | 4.7.0 |
| Change request | CR-147 |
| Builds tested | 4.7.0-rc1 |
| Database copy used | pcg\_tickets\_20260109.db (4.6.0, 7,848 tickets, last no. 47965) |
| SQLite version | 3.45.1 |
| Tested by | Kavita Adams |
| Dates | 2026-01-13 |
| Tests run | 43, all with test\_4.7.0.py |
| Passed / failed / not run | 34 / 9 / 0 on rc1. The 9 failures come from 4 defects. |
| Open defects | Severity 1: 2   Severity 2: 2   Severity 3: 0 |
| Decision | NO-GO on 4.7.0-rc1. Do not install at Pumpkin Creek on Thursday, January 15. |
| Reason | Fix all four before it can go (details on the Defects tab):<br>D1 (severity 1)  1,482 old tickets lose their owner in the upgrade, and 1,107 lines drop off v\_settlement. The rollback does not bring them back.<br>D2 (severity 1)  A new discount schedule starts a day late. Corn and millet going out … |
| Conditions for install | For the build that fixes these:<br>1. Every test in test\_4.7.0.py passes on it, run on a fresh copy of the Pumpkin Creek file.<br>2. Close YardTicket on both PCs. Jacob copies the .db file first and keeps the copy.<br>3. Run both scripts with -bail, exactly as their headers say. Tried without it on … |
| Severity | Meaning |
| 1 | Loses or damages data, or pays somebody the wrong amount. No release. |
| 2 | A requirement is not met, or something that worked before does not. No release unless Debra signs off on a workaround. |
| 3 | Cosmetic or a nuisance. Can go out; fix in the next build. |

**Sheet: Tests**

| Test | CR item | What is checked | How | Expected | Actual | Result | Defect | Build | Run on | Retest |
|---|---|---|---|---|---|---|---|---|---|---|
| T01 | - | Upgrade runs clean | sqlite3 -bail on a fresh copy | Exit 0, no messages | Exit 0, no messages | Pass |   | rc1 | 2026-01-13 |   |
| T02 | - | File is sound after upgrade | PRAGMA integrity\_check; PRAGMA foreign\_key\_check | ok; no rows | ok; no rows | Pass |   | rc1 | 2026-01-13 |   |
| T03 | - | Version recorded, other tables untouched | schema\_version has one new row. Every table except ticket and disc\_sched: EXCEPT both ways | 4.7.0; commodity 8, customer 65, truck 63; no differences | 4.7.0; commodity 8, customer 65, truck 63; no differences | Pass |   | rc1 | 2026-01-13 |   |
| T04 | 2 | No tickets lost, void and open included | COUNT(\*), void = 1, date\_out IS NULL, before and after | 7,848 tickets, 56 void, 3 open | 7,848 tickets, 56 void, 3 open | Pass |   | rc1 | 2026-01-13 |   |
| T05 | 2 | Six share columns gone, no other ticket data changed | PRAGMA table\_info(ticket); EXCEPT both ways on all the other columns | 18 columns, no differences | 18 columns, no differences | Pass |   | rc1 | 2026-01-13 |   |
| T06 | 2 | Every owner and percent is carried into ticket\_split | Owners 1-3 from the 4.6.0 ticket (blank pct\_1 = 100) against ticket\_split, EXCEPT both ways | 10,631 shares, no differences | 1,482 shares missing, 0 extra. 1,482 tickets lost an owner; 1,482 of them had pct\_1 blank in 4.6.0. No. 40118 to 42223, dated 2019-07-29 to 2021-06-11 | Fail | 4.7.0-D1 | rc1 | 2026-01-13 |   |
| T07 | 1 | Six shares go in, a seventh does not; three decimals are kept | INSERT six shares of 16.667 (last 16.665), read back; INSERT line 7 | 6 rows, same percents; line 7 refused | 6 rows, same percents; line 7 refused | Pass |   | rc1 | 2026-01-13 |   |
| T08 | 1 | Percent must be more than 0 and not more than 100 | INSERT 0, -5, 100.001; then 0.001 and 100 | First three refused, last two accepted | First three refused, last two accepted | Pass |   | rc1 | 2026-01-13 |   |
| T09 | 1 | A line number is used once on a ticket | INSERT line 1 a second time | UNIQUE error | UNIQUE constraint failed: ticket\_split.ticket\_id, ticket\_split.line\_no | Pass |   | rc1 | 2026-01-13 |   |
| T10 | 1 | The customer has to exist | INSERT a share for a cust\_id that is not there, foreign\_keys = ON | FOREIGN KEY error | FOREIGN KEY constraint failed | Pass |   | rc1 | 2026-01-13 |   |
| T11 | 3 | v\_settlement keeps its columns | PRAGMA table\_info(v\_settlement) before and after | 12 columns, same names and order | 12 columns, same names and order | Pass |   | rc1 | 2026-01-13 |   |
| T12 | 3 | v\_settlement gives the same lines and figures for every existing ticket | EXCEPT both ways, 4.6.0 copy attached | 9,314 lines, no differences | 8,207 lines, 1,107 missing, 0 extra. Missing: 46,182,860 lb, \$31,225.30 discount, out 2019-07-29 to 2021-04-26 | Fail | 4.7.0-D1 | rc1 | 2026-01-13 |   |
| T13 | 3 | On existing tickets the shares add to the ticket net | SUM(net\_lb) by ticket against gross - tare (tickets with no lines at all are T12) | 0 tickets off | 0 of 5,451 tickets off | Pass |   | rc1 | 2026-01-13 |   |
| T14 | 3 | A five-way split settles and adds to the net | Enter one load, 49,540 lb net, five owners at 20%; query v\_settlement | 5 lines of 9,908 lb, sum 49,540 | 5 lines: 9,908, 9,908, 9,908, 9,908, 9,908; sum 49,540 | Pass |   | rc1 | 2026-01-13 |   |
| T15 | 3 | Uneven splits: each share to the pound, line 1 takes what is left | 16 loads, four nets by four splits of 4, 5 and 6 owners with three decimals; worked out by hand rule | 16 loads, all correct | 16 loads, all correct | Pass |   | rc1 | 2026-01-13 |   |
| T16 | 4 | Schedule rows already there get 1900-01-01 and keep their values | disc\_sched against the 4.6.0 copy, EXCEPT both ways | 60 rows, no differences | 60 rows, no differences | Pass |   | rc1 | 2026-01-13 |   |
| T17 | 4 | The site's schedule CSV is sound and loads | Codes exist; ranges start at 0 with no gap or overlap; INSERT every row | 18 rows in, no gaps or overlaps | 18 rows in, no gaps or overlaps | Pass |   | rc1 | 2026-01-13 |   |
| T18 | 4 | Loading the new schedule leaves earlier tickets alone | v\_settlement before and after the load, tickets out before the effective date | 8,207 lines, no differences | 8,207 lines, no differences | Pass |   | rc1 | 2026-01-13 |   |
| T19 | 4 | Day before the effective date: old schedule | One load at every grade step, date out = day before | 35 loads, all correct | 35 loads, all correct | Pass |   | rc1 | 2026-01-13 |   |
| T20 | 4 | On the effective date: new schedule | One load at every grade step, date out = effective date | 35 loads, all correct | 30 of 35 loads wrong. First one: WPM MOIST 13.1, out 2026-02-02, gives 10 cents, should be 12 | Fail | 4.7.0-D2 | rc1 | 2026-01-13 |   |
| T21 | 4 | Day after the effective date: new schedule | One load at every grade step, date out = day after | 35 loads, all correct | 35 loads, all correct | Pass |   | rc1 | 2026-01-13 |   |
| T22 | 4 | The date out counts, not the date in | Loads in the day before and out the day after | 35 loads, all correct | 35 loads, all correct | Pass |   | rc1 | 2026-01-13 |   |
| T23 | 4 | A schedule stays in force until a later one starts | Add a third schedule 60 days on, 7 cents more; loads the day before and the day after each date | 140 loads, all correct | 140 loads, all correct | Pass |   | rc1 | 2026-01-13 |   |
| T24 | 4 | A factor with no new rows stays on its old schedule | Loads at every grade step of the factors the new schedule leaves out, day before, same day, day after | 216 loads, all correct | 216 loads, all correct | Pass |   | rc1 | 2026-01-13 |   |
| T25 | 5 | Changing a value on a closed ticket is audited: old, new and time | UPDATE each of gross, tare, moisture, test weight, FM and void, one at a time | 6 changes, 6 correct rows, right time | 6 changes, 6 correct rows, right time | Pass |   | rc1 | 2026-01-13 |   |
| T26 | 5 | Several fields changed in one save: one row for each | One UPDATE of all six fields; a second UPDATE of two | 6 rows, then 2 | 6 rows, then 2 | Pass |   | rc1 | 2026-01-13 |   |
| T27 | 5 | A grade filled in after closing is audited | Closed ticket with blank grades: UPDATE moisture, test weight and FM from blank | 3 changes, 3 correct rows | 3 changes, 0 correct rows. No correct row for moist, test\_wt, fm | Fail | 4.7.0-D3 | rc1 | 2026-01-13 |   |
| T28 | 5 | A grade or weight blanked out is audited | Closed ticket: UPDATE moisture, test weight, FM, gross and tare to NULL | 5 changes, 5 correct rows | 5 changes, 0 correct rows. No correct row for gross\_lb, tare\_lb, moist, test\_wt, fm | Fail | 4.7.0-D3 | rc1 | 2026-01-13 |   |
| T29 | 5 | Open tickets are not audited, and closing one writes nothing | Open ticket: UPDATE gross and void; then UPDATE tare, grades and date\_out together | 0 rows | 0 rows | Pass |   | rc1 | 2026-01-13 |   |
| T30 | 5 | Saving with no change writes nothing | UPDATE all six fields to the values they already have, on a graded and an ungraded closed ticket | 0 rows | 0 rows | Pass |   | rc1 | 2026-01-13 |   |
| T31 | 6 | One month of v\_settlement in under one second | Busiest month, all columns, new schedule loaded; slowest of 5 runs | Under 1 second | 0.013 seconds (2025-10, 429 lines) | Pass |   | rc1 | 2026-01-13 |   |
| T32 | 7 | Upgrade on a file that already has 4.7.0 stops and changes nothing | Load the schedule, make one audit row, run the upgrade again; compare a full dump before and after | Error exit, file unchanged | Exit 1, Runtime error near line 13: CHECK constraint failed: ok = 1 (19); file unchanged | Pass |   | rc1 | 2026-01-13 |   |
| T33 | 8 | Rollback straight after the upgrade returns v\_settlement | Run the rollback; v\_settlement against the 4.6.0 copy, EXCEPT both ways | Exit 0; 9,314 lines, no differences | Exit 0; 8,207 lines, 1,107 missing, 0 extra | Fail | 4.7.0-D1 | rc1 | 2026-01-13 |   |
| T34 | 8 | Rollback returns the rest of 4.6.0 | Version, columns, indexes, triggers, views, every table against the 4.6.0 copy (blank pct\_1 may come back as 100); DELETE is refused | No differences; version 4.6.0 | ticket: 1,482 rows differ, cust\_id\_1 blank on 1,482 | Fail | 4.7.0-D1 | rc1 | 2026-01-13 |   |
| T35 | 8 | Rollback after 4.7.0 has been in use | Load the schedule, change a moisture, enter a one-way and a three-way ticket, then roll back | Exit 0; new tickets, owners and moisture kept; later schedule and audit rows gone; v\_settlement as just before | Exit 0; new tickets, owners and moisture kept; later schedule and audit rows gone; v\_settlement as just before | Pass |   | rc1 | 2026-01-13 |   |
| T36 | 8 | Rollback with more than three shares on a ticket stops and changes nothing | Enter a four-way ticket, run the rollback; compare a full dump before and after | Error exit, file unchanged | Exit 1, Runtime error near line 13: CHECK constraint failed: ok = 1 (19); file unchanged | Pass |   | rc1 | 2026-01-13 |   |
| T37 | - | Upgrade goes on again after a rollback | Upgrade, rollback, upgrade; v\_settlement against the first upgrade, EXCEPT both ways | Exit 0; no differences | Exit 0; no differences | Pass |   | rc1 | 2026-01-13 |   |
| T38 | 9 | Every index, trigger and view from 4.6.0 is still there, except idx\_ticket\_cust1 | sqlite\_master before and after; idx\_split\_cust is on ticket\_split(cust\_id) | None missing | Missing: trigger trg\_ticket\_nodelete | Fail | 4.7.0-D4 | rc1 | 2026-01-13 |   |
| T39 | 9 | Ticket delete still refused | DELETE a closed ticket with shares, foreign\_keys ON and then OFF; DELETE one with no shares | Refused all three times | Deleted: with shares, foreign\_keys OFF; no shares, foreign\_keys ON | Fail | 4.7.0-D4 | rc1 | 2026-01-13 |   |
| T40 | 9 | Duplicate ticket number refused | INSERT an existing ticket\_no | UNIQUE error | UNIQUE constraint failed: ticket.ticket\_no | Pass |   | rc1 | 2026-01-13 |   |
| T41 | 9 | Tare above gross refused | UPDATE tare\_lb to gross + 20 | CHECK error | CHECK constraint failed: gross\_lb &gt;= tare\_lb | Pass |   | rc1 | 2026-01-13 |   |
| T42 | 9 | v\_open\_tickets unchanged; an open five-way load shows once | EXCEPT both ways; then enter an open ticket with five owners | No differences; 1 row, first owner | No differences; 1 row, first owner | Pass |   | rc1 | 2026-01-13 |   |
| T43 | 9 | v\_daily\_log unchanged; a five-way load counts once | EXCEPT both ways; then enter a closed ticket with five owners, 49,540 lb net | No differences; +1 load, +49,540 lb | No differences; +1 load, +49,540 lb | Pass |   | rc1 | 2026-01-13 |   |

**Sheet: Defects**

| Defect | Found in | Test | Severity | What happens | How to see it | How many | Status | Fixed in | Retested |
|---|---|---|---|---|---|---|---|---|---|
| 4.7.0-D1 | rc1 | T06, T12, T33, T34 | 1 | Tickets with one owner from before 3.2 have pct\_1 blank, which means 100 (data dictionary, ticket.pct\_1). The upgrade only copies an owner WHERE pct\_1 &gt; 0 (line 32), so these get no row in ticket\_split. Then the share columns are dropped and the owner is gone from the file.<br>The inbound ones … | On a fresh copy: copy the .db to old.db and to new.db, then  sqlite3 -bail new.db &lt; upgrade\_4.7.0.sql. In new.db:<br>ATTACH 'old.db' AS old;<br>SELECT COUNT(\*) FROM ticket WHERE ticket\_id NOT IN (SELECT ticket\_id FROM ticket\_split);<br>SELECT \* FROM old.v\_settlement WHERE ticket\_no = … | 1,482 tickets, no. 40118 to 42223, dated 2019-07-29 to 2021-06-11: 1,107 inbound, 368 outbound, 7 void.<br>1,107 settlement lines: 46,182,860 lb and \$31,225.30 of discount. | Open |   |   |
| 4.7.0-D2 | rc1 | T20 | 1 | A new schedule starts the day after its effective date. CR item 4 says the effective date is included. The view looks for eff\_date &lt; date\_out (line 150).<br>On February 2 the discount taken would be too small, so the owners would be overpaid. The day before and the day after are right. | Fresh new.db, upgraded as in D1:<br>INSERT INTO disc\_sched (commodity\_id, factor, eff\_date, from\_val, to\_val, cents) VALUES (1, 'MOIST', '2026-02-02', 17.1, 17.6, 16);<br>SELECT moist, test\_wt, fm FROM ticket WHERE ticket\_no = 47868;<br>UPDATE ticket SET date\_out = '2026-02-02' WHERE ticket\_no = … | Every load that goes out on the first day of any schedule, at any site.<br>At Pumpkin Creek: corn moisture, corn test weight and millet moisture on 2026-02-02, short by 1 to 10 cents a unit on each. 30 of the 35 grades tried were wrong; the other 5 cost the same on both schedules. | Open |   |   |
| 4.7.0-D3 | rc1 | T27, T28 | 2 | Filling in a blank grade on a closed ticket, or blanking one out, writes nothing to ticket\_audit. CR item 5 asks for both. The triggers test OLD.x &lt;&gt; NEW.x, which is never true when one side is blank (lines 102, 108, 114, 120, 126).<br>A change from one value to another is audited correctly, … | Fresh new.db, upgraded as in D1:<br>UPDATE ticket SET fm = 1.4 WHERE ticket\_no = 47391;<br>SELECT COUNT(\*) FROM ticket\_audit;<br>UPDATE ticket SET fm = 1.5 WHERE ticket\_no = 47391;<br>SELECT COUNT(\*) FROM ticket\_audit;<br>UPDATE ticket SET fm = NULL WHERE ticket\_no = 47391;<br>SELECT COUNT(\*) FROM … | Every bean load graded after it closes. 64 closed bean loads at Pumpkin Creek have FM blank today (44 pinto, 20 Great Northern).<br>Moisture, test weight, FM, gross and tare are affected. Void is not; it is never blank. | Open |   |   |
| 4.7.0-D4 | rc1 | T38, T39 | 2 | trg\_ticket\_nodelete is gone after the upgrade. It was attached to the old ticket table, went with it at DROP TABLE ticket (line 67), and is not created again. Tickets can be deleted, which breaks the number run the warehouse examiners want unbroken. CR item 9.<br>foreign\_keys = ON hides part of … | Fresh new.db, upgraded as in D1:<br>PRAGMA foreign\_keys = ON;<br>SELECT name FROM sqlite\_master WHERE type = 'trigger';<br>DELETE FROM ticket WHERE ticket\_no = 40118;<br>DELETE FROM ticket\_split WHERE ticket\_id = (SELECT ticket\_id FROM ticket WHERE ticket\_no = 47868);<br>DELETE FROM ticket WHERE … | All 7,848 tickets.<br>The 1,482 from D1 go with one DELETE. The others go once their shares are deleted, or with foreign\_keys off. | Open |   |   |
