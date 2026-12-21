#!/usr/bin/env python3
"""
WaterDesk - water order desk for Las Comas Irrigation District
C. Salazar, first version 2014.  Moved from Access to SQLite 2017.

    python waterdesk.py [--db FILE] [--today YYYY-MM-DD] COMMAND ...

    order FIELD QTY WANTDATE [NOTE]          take a water order
    accept TICKET                            order is good, goes to the rider
    card TICKET ON OFF HEADS [MON MOFF] [--done] [--rider R] [--note N]
                                             key a rider's card (one run)
    fixcard RUN ON OFF HEADS [MON MOFF]      key a card over again
    cancel TICKET
    movefield FIELD NEWACCT [MEMO]           land changed hands
    splitfield FIELD NEWFIELD ACRES NEWACCT [MEMO]
    show TICKET
    acct ACCT                                account, fields, open orders
    runsheet DATE                            rider's sheet, everything due by DATE
    openorders                               acres on order by lateral
    acres YYYYMM                             acres finished by lateral (board packet)
    export-ar YYYYMM [OUTFILE]               month's charges for accounting

ON and OFF are "YYYY-MM-DD HH:MM" in quotes.
--today is for testing, it changes what the program thinks the date is.
"""
import argparse
import datetime as dt
import os
import sqlite3
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_DB = os.path.join(HERE, "waterdesk.db")

# order code by account type.  QTY means acres for IRR, acre-feet for MUN,
# number of tank fills for STK.
CODE = {"IRR": "WTR", "MUN": "MUN", "STK": "STK"}

_today = None


def now():
    if _today:
        return _today + " 12:00"
    return dt.datetime.now().strftime("%Y-%m-%d %H:%M")


def die(msg):
    print("** " + msg)
    sys.exit(1)


def connect(path):
    if not os.path.exists(path):
        die("no database at " + path)
    con = sqlite3.connect(path)
    con.row_factory = sqlite3.Row
    return con


def get(con, sql, *args):
    return con.execute(sql, args).fetchone()


def ts(text):
    try:
        return dt.datetime.strptime(text, "%Y-%m-%d %H:%M")
    except ValueError:
        die("bad date/time: " + text)


def rate(con, code, day):
    r = get(con, "SELECT amount FROM rates WHERE code=? AND eff_date<=? "
                 "ORDER BY eff_date DESC LIMIT 1", code, day)
    if r is None:
        die("no rate for " + code)
    return r["amount"]


def log(con, field, what, old, new, memo=""):
    con.execute("INSERT INTO field_log(changed_at,field_no,what,old_value,"
                "new_value,memo) VALUES(?,?,?,?,?,?)",
                (now(), field, what, str(old), str(new), memo))


# ---------------------------------------------------------------- orders

def cmd_order(con, a):
    f = get(con, "SELECT f.*, ac.acct_type, ac.delinquent, ac.name FROM fields f "
                 "JOIN accounts ac ON ac.acct_no=f.acct_no WHERE f.field_no=?", a.field)
    if f is None:
        die("no such field")
    if f["delinquent"]:
        die("account %s is delinquent, send them to the front office" % f["acct_no"])
    qty = float(a.qty)
    if f["acct_type"] == "IRR" and qty > f["acres"] + 0.05:
        die("field only has %.1f acres" % f["acres"])
    dt.datetime.strptime(a.want, "%Y-%m-%d")
    stamp = now()
    amt = round(qty * rate(con, CODE[f["acct_type"]], stamp[:10]) + 1e-9, 2)
    n = get(con, "SELECT MAX(ticket_no) m FROM tickets")["m"] + 1
    con.execute("INSERT INTO tickets VALUES(?,?,?,?,?,'O',?,?)",
                (n, a.field, stamp, qty, a.want, amt, a.note))
    con.commit()
    print("ticket %d  %s  field %s  qty %.1f  $%.2f" % (n, f["name"], a.field, qty, amt))


def ticket(con, n):
    t = get(con, "SELECT * FROM tickets WHERE ticket_no=?", n)
    if t is None:
        die("no ticket %s" % n)
    return t


def cmd_accept(con, a):
    t = ticket(con, a.ticket)
    if t["status"] != "O":
        die("ticket is %s, not O" % t["status"])
    con.execute("UPDATE tickets SET status='S' WHERE ticket_no=?", (a.ticket,))
    con.commit()
    print("ticket %s accepted" % a.ticket)


def cmd_cancel(con, a):
    t = ticket(con, a.ticket)
    if t["status"] == "D":
        die("already delivered, see accounting for a credit")
    con.execute("UPDATE tickets SET status='C' WHERE ticket_no=?", (a.ticket,))
    con.commit()
    print("ticket %s cancelled" % a.ticket)


# ---------------------------------------------------------------- rider cards

def cmd_card(con, a):
    t = ticket(con, a.ticket)
    if t["status"] != "S":
        die("ticket is %s, can't take a card" % t["status"])
    if ts(a.off) <= ts(a.on):
        die("off is before on")
    con.execute("INSERT INTO runs(ticket_no,rider,on_at,off_at,heads,m_on,m_off,"
                "keyed_at,note) VALUES(?,?,?,?,?,?,?,?,?)",
                (a.ticket, a.rider, a.on, a.off, float(a.heads), a.mon, a.moff,
                 now(), a.note))
    if a.done:
        con.execute("UPDATE tickets SET status='D' WHERE ticket_no=?", (a.ticket,))
    con.commit()
    print("card keyed, ticket %s%s" % (a.ticket, " finished" if a.done else ""))


def cmd_fixcard(con, a):
    r = get(con, "SELECT * FROM runs WHERE run_id=?", a.run)
    if r is None:
        die("no run %s" % a.run)
    if ts(a.off) <= ts(a.on):
        die("off is before on")
    con.execute("UPDATE runs SET on_at=?,off_at=?,heads=?,m_on=?,m_off=? WHERE run_id=?",
                (a.on, a.off, float(a.heads), a.mon, a.moff, a.run))
    con.commit()
    print("run %s fixed" % a.run)


# ---------------------------------------------------------------- land

def cmd_movefield(con, a):
    f = get(con, "SELECT * FROM fields WHERE field_no=?", a.field)
    if f is None or get(con, "SELECT 1 FROM accounts WHERE acct_no=?", a.newacct) is None:
        die("no such field or account")
    con.execute("UPDATE fields SET acct_no=? WHERE field_no=?", (a.newacct, a.field))
    log(con, a.field, "acct_no", f["acct_no"], a.newacct, a.memo)
    con.commit()
    print("field %s moved %s -> %s" % (a.field, f["acct_no"], a.newacct))


def cmd_splitfield(con, a):
    f = get(con, "SELECT * FROM fields WHERE field_no=?", a.field)
    if f is None or get(con, "SELECT 1 FROM accounts WHERE acct_no=?", a.newacct) is None:
        die("no such field or account")
    if get(con, "SELECT 1 FROM fields WHERE field_no=?", a.newfield):
        die("field %s already there" % a.newfield)
    ac = float(a.acres)
    if not 0 < ac < f["acres"]:
        die("acres don't work")
    fr = round(f["fr_acres"] * ac / f["acres"], 1)
    con.execute("INSERT INTO fields VALUES(?,?,?,?,?,?,?)",
                (a.newfield, a.newacct, f["lateral"], f["turnout"], ac, fr, f["crop"]))
    con.execute("UPDATE fields SET acres=?, fr_acres=? WHERE field_no=?",
                (round(f["acres"] - ac, 1), round(f["fr_acres"] - fr, 1), a.field))
    log(con, a.field, "acres", f["acres"], round(f["acres"] - ac, 1), a.memo)
    log(con, a.field, "fr_acres", f["fr_acres"], round(f["fr_acres"] - fr, 1), a.memo)
    log(con, a.newfield, "new", "split from " + a.field,
        "%s / %.1f / %.1f" % (a.newacct, ac, fr), a.memo)
    con.commit()
    print("field %s split, %.1f acres to %s" % (a.field, ac, a.newfield))


# ---------------------------------------------------------------- screens

def cmd_show(con, a):
    t = ticket(con, a.ticket)
    f = get(con, "SELECT f.*, ac.name FROM fields f JOIN accounts ac "
                 "ON ac.acct_no=f.acct_no WHERE field_no=?", t["field_no"])
    print("ticket %d  %s  %s %s" % (t["ticket_no"], t["status"], f["acct_no"], f["name"]))
    print("  field %s lateral %s turnout %s" % (f["field_no"], f["lateral"], f["turnout"]))
    print("  ordered %s  wanted %s  qty %.1f  $%.2f  %s"
          % (t["ordered_at"], t["want_date"], t["qty"], t["amount"], t["note"] or ""))
    for r in con.execute("SELECT * FROM runs WHERE ticket_no=? ORDER BY on_at", (a.ticket,)):
        print("  run %d  %s to %s  heads %.1f  meter %s-%s  %s"
              % (r["run_id"], r["on_at"], r["off_at"], r["heads"],
                 r["m_on"], r["m_off"], r["note"] or ""))


def cmd_acct(con, a):
    c = get(con, "SELECT * FROM accounts WHERE acct_no=?", a.acct)
    if c is None:
        die("no such account")
    print("%s  %s  %s%s" % (c["acct_no"], c["name"], c["acct_type"],
                            "  DELINQUENT" if c["delinquent"] else ""))
    for f in con.execute("SELECT * FROM fields WHERE acct_no=? ORDER BY field_no", (a.acct,)):
        print("  field %-8s lat %s  %6.1f ac  flat rate %6.1f  %s"
              % (f["field_no"], f["lateral"], f["acres"], f["fr_acres"], f["crop"]))
    for t in con.execute("SELECT t.* FROM tickets t JOIN fields f ON f.field_no=t.field_no "
                         "WHERE f.acct_no=? AND t.status NOT IN ('D','C') ORDER BY want_date",
                         (a.acct,)):
        print("  open: %d %s field %s qty %.1f wanted %s"
              % (t["ticket_no"], t["status"], t["field_no"], t["qty"], t["want_date"]))


def cmd_runsheet(con, a):
    rows = con.execute(
        "SELECT t.*, f.lateral, f.turnout, ac.acct_no, ac.name, l.rider FROM tickets t "
        "JOIN fields f ON f.field_no=t.field_no JOIN accounts ac ON ac.acct_no=f.acct_no "
        "JOIN laterals l ON l.lateral=f.lateral "
        "WHERE t.status NOT IN ('D','C') AND t.want_date<=? "
        "ORDER BY l.rider, f.lateral, t.want_date, t.ticket_no", (a.date,)).fetchall()
    print("RUN SHEET  due by %s   (%d orders)" % (a.date, len(rows)))
    rider = None
    for r in rows:
        if r["rider"] != rider:
            rider = r["rider"]
            print("\n-- %s --" % rider)
        print("%s  %s  %-9s %-7s %-30s %6.1f  want %s  %s"
              % (r["ticket_no"], r["lateral"], r["turnout"], r["field_no"],
                 r["name"][:30], r["qty"], r["want_date"], r["note"] or ""))


def cmd_openorders(con, a):
    for r in con.execute(
            "SELECT f.lateral, COUNT(*) n, SUM(t.qty) q FROM tickets t "
            "JOIN fields f ON f.field_no=t.field_no JOIN accounts ac ON ac.acct_no=f.acct_no "
            "WHERE t.status NOT IN ('D','C') AND ac.acct_type='IRR' "
            "GROUP BY f.lateral ORDER BY f.lateral"):
        print("lateral %s  %3d orders  %7.1f acres" % (r["lateral"], r["n"], r["q"]))


def cmd_acres(con, a):
    per = a.period[:4] + "-" + a.period[4:]
    for r in con.execute(
            "SELECT f.lateral, SUM(t.qty) q FROM tickets t JOIN fields f ON f.field_no=t.field_no "
            "JOIN accounts ac ON ac.acct_no=f.acct_no WHERE t.status='D' AND ac.acct_type='IRR' "
            "AND substr(t.want_date,1,7)=? GROUP BY f.lateral ORDER BY f.lateral", (per,)):
        print("lateral %s  %8.1f acres" % (r["lateral"], r["q"]))


# ---------------------------------------------------------------- accounting

def cmd_export_ar(con, a):
    """Fixed width, see accounting's layout sheet.  Billed in the month ordered."""
    per = a.period[:4] + "-" + a.period[4:]
    rows = con.execute(
        "SELECT t.ticket_no, t.qty, t.amount, ac.acct_no, ac.acct_type FROM tickets t "
        "JOIN fields f ON f.field_no=t.field_no JOIN accounts ac ON ac.acct_no=f.acct_no "
        "WHERE t.status<>'C' AND substr(t.ordered_at,1,7)=? "
        "ORDER BY ac.acct_no, t.ticket_no", (per,)).fetchall()
    out = ["HWATERDESK%s" % a.period]
    cents = hashtot = 0
    for r in rows:
        c = int(round(r["amount"] * 100))
        cents += c
        hashtot += int(r["acct_no"])
        out.append("D%06d%s%08d%-3s%07d%09d" % (int(r["acct_no"]), a.period, r["ticket_no"],
                                               CODE[r["acct_type"]], int(round(r["qty"] * 100)), c))
    out.append("T%06d%011d%010d" % (len(rows), cents, hashtot))
    name = a.outfile or "AR%s.txt" % a.period
    with open(name, "w", newline="") as fh:
        fh.write("\r\n".join(out) + "\r\n")
    print("%s: %d lines, $%.2f" % (name, len(rows), cents / 100.0))


def main():
    global _today
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--db", default=DEFAULT_DB)
    p.add_argument("--today")
    s = p.add_subparsers(dest="cmd", required=True)

    def add(name, fn, *args):
        q = s.add_parser(name)
        for x in args:
            if x.endswith("?"):
                q.add_argument(x[:-1], nargs="?")
            else:
                q.add_argument(x)
        q.set_defaults(fn=fn)
        return q

    add("order", cmd_order, "field", "qty", "want", "note?")
    add("accept", cmd_accept, "ticket")
    q = add("card", cmd_card, "ticket", "on", "off", "heads", "mon?", "moff?")
    q.add_argument("--done", action="store_true")
    q.add_argument("--rider", default="")
    q.add_argument("--note", default="")
    add("fixcard", cmd_fixcard, "run", "on", "off", "heads", "mon?", "moff?")
    add("cancel", cmd_cancel, "ticket")
    add("movefield", cmd_movefield, "field", "newacct", "memo?")
    add("splitfield", cmd_splitfield, "field", "newfield", "acres", "newacct", "memo?")
    add("show", cmd_show, "ticket")
    add("acct", cmd_acct, "acct")
    add("runsheet", cmd_runsheet, "date")
    add("openorders", cmd_openorders)
    add("acres", cmd_acres, "period")
    add("export-ar", cmd_export_ar, "period", "outfile?")

    a = p.parse_args()
    _today = a.today
    con = connect(a.db)
    a.fn(con, a)
    con.close()


if __name__ == "__main__":
    main()
