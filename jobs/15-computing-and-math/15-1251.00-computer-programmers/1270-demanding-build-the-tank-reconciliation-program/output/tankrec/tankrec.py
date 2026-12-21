"""tankrec: tank reconciliation, program specification TR-114.

  python tankrec.py load FOLDER
  python tankrec.py report YYYY-MM --out FOLDER
  python tankrec.py close YYYY-MM
  python tankrec.py show SITE TANK FROM TO

and, for corrections (section 5) and the nightly task:

  python tankrec.py correct FILE.csv
  python tankrec.py corrections
  python tankrec.py withdraw NUMBER --by NAME --reason TEXT
  python tankrec.py nightly FOLDER --out FOLDER

Every command takes --db PATH. Exit code 0 means the run was good.
"""
import argparse
import datetime as dt
import getpass
import json
import logging
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import tr_correct  # noqa: E402
import tr_load     # noqa: E402
import tr_report   # noqa: E402
from tr_calc import Calc  # noqa: E402
from tr_db import connect, now, site_code  # noqa: E402

log = logging.getLogger("tankrec")


def month_arg(s):
    if not re.fullmatch(r"\d{4}-(0[1-9]|1[0-2])", s):
        raise argparse.ArgumentTypeError("month must be written YYYY-MM")
    return s


def date_arg(s):
    for f in ("%Y-%m-%d", "%m/%d/%Y"):
        try:
            return dt.datetime.strptime(s, f).date()
        except ValueError:
            pass
    raise argparse.ArgumentTypeError("date must be written YYYY-MM-DD")


def closed_row(con, month):
    return con.execute("SELECT * FROM closed_months WHERE month=?", (month,)).fetchone()


def get_month(con, calc, month):
    """A closed month comes from what was stored at closing, an open one from the records."""
    r = closed_row(con, month)
    return (json.loads(r["snapshot"]), r["closed_at"]) if r else (calc.month(month), None)


def has_figures(rep):
    return any(x["physical"] is not None for x in rep["summary"])


def do_report(con, month, out, calc=None):
    calc = calc or Calc(con)
    rep, closed_at = get_month(con, calc, month)
    if not has_figures(rep):
        log.error("No readings on file for %s; no workbook written", month)
        return 1
    changes = calc.closed_changes()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "tankrec_%s.xlsx" % month)
    try:
        tr_report.write(rep, changes, closed_at, path)
    except PermissionError:
        log.error("Cannot write %s. Is the workbook open in Excel?", path)
        return 1
    fails = ["S%s T%s" % (x["site"], x["tank"]) for x in rep["summary"] if x["result"] == "Fail"]
    log.info("%s written. %d rows, %d exceptions. Over the limit: %s", path, len(rep["summary"]),
             len(rep["exceptions"]), ", ".join(fails) or "none")
    for e in rep["exceptions"]:
        if e["category"] in ("Loss while idle", "Check the console", "Correction not applied"):
            log.warning("%s: site %s %s: %s", e["category"], e["site"], e["where"], e["detail"])
    for c in changes:
        log.warning("Closed month %s would differ at site %s tank %s: variance %+.1f",
                    c["month"], c["site"], c["tank"], c["diff"]["variance"])
    return 0


def do_close(con, month):
    r = closed_row(con, month)
    if r:
        log.error("%s was already closed on %s by %s. Nothing changed.", month, r["closed_at"], r["closed_by"])
        return 1
    calc = Calc(con)
    rep = calc.month(month)
    if not has_figures(rep) or not rep["complete"]:
        log.error("%s cannot be closed: the records do not reach the end of the month. Nothing changed.", month)
        return 1
    prior = (dt.date(int(month[:4]), int(month[5:]), 1) - dt.timedelta(days=1)).isoformat()[:7]
    if not closed_row(con, prior) and has_figures(calc.month(prior, quiet=True)):
        log.warning("%s is still open. Months are normally closed in order.", prior)
    who = getpass.getuser()
    with con:
        con.execute("INSERT INTO closed_months VALUES (?,?,?,?)", (month, now(), who, json.dumps(rep)))
    log.info("%s closed by %s. Its figures will not change from now on.", month, who)
    return 0


def do_show(con, site, tank, d0, d1):
    calc = Calc(con)
    site = site_code(site)
    unit = None
    for (s, u), tanks in calc.units.items():
        if s == site and tank.upper().lstrip("T").replace("T", "") in [u] + [str(t) for t in tanks]:
            unit = u
    if unit is None:
        log.error("No tank %s at site %s", tank, site)
        return 1
    rows, m = [], d0.replace(day=1)
    while m <= min(d1, calc.maxday):
        rep, _ = get_month(con, calc, m.isoformat()[:7])
        rows += [r for r in rep["daily"] if r["site"] == site and r["tank"] == unit
                 and d0.isoformat() <= r["date"] <= d1.isoformat() and r["date"][:7] == rep["month"]]
        m = (m + dt.timedelta(days=32)).replace(day=1)
    if not rows:
        log.error("No records for site %s tank %s from %s to %s", site, unit, d0, d1)
        return 1
    print("Site %s %s, tank %s, %s. Gallons at 60 F." % (site, calc.sites[site], unit, rows[0]["product"]))
    print("%-10s %10s %9s %9s %8s %10s %10s %9s  %s" % ("Date", "Opening", "Receipts", "Sales", "Other",
                                                       "Book", "Physical", "Variance", "Corrected / note"))
    f = lambda v, w: ("%*s" % (w, "" if v is None else format(v, ",.1f")))
    for r in rows:
        print("%-10s %s %s %s %s %s %s %s  %s" % (
            r["date"], f(r["opening"], 10), f(r["receipts"], 9), f(r["sales"], 9), f(r["other"], 8), f(r["book"], 10),
            f(r["physical"], 10), f(r["variance"], 9), " ".join(x for x in (r["corrected"], r["note"]) if x)))
    print("%-10s %10s %s %s %s %10s %10s %s" % (
        "Total", "", f(sum(r["receipts"] for r in rows), 9), f(sum(r["sales"] for r in rows), 9),
        f(sum(r["other"] for r in rows), 8), "", "", f(sum(r["variance"] or 0 for r in rows), 9)))
    return 0


def do_corrections(con):
    rows = con.execute("SELECT * FROM corrections ORDER BY corr_id").fetchall()
    for r in rows:
        place = "S%s" % r["site"] if r["site"] else ""
        place += " T%s" % r["tank"] if r["tank"] else ""
        place += " disp %s %s" % (r["disp"], r["grade"]) if r["disp"] else ""
        print("%s  %-16s %s %s %s %s  %s -> %s%s" % (
            r["corr_id"], r["kind"], place, r["record"], r["product"], r["date"], r["original"] or "(none)",
            r["corrected"], "  WITHDRAWN %s by %s: %s" % (r["withdrawn_at"], r["withdrawn_by"], r["withdrawn_reason"])
            if r["withdrawn_at"] else ""))
        print("      %s  EVIDENCE: %s  (%s, %s)" % (r["reason"], r["evidence"], r["entered_by"], r["entered_at"]))
    print("%d corrections on file" % len(rows))
    return 0


def do_nightly(con, folder, out):
    """Load, then rewrite the workbook for every open month that has figures."""
    bad = tr_load.load_folder(con, folder, log)
    calc = Calc(con)
    age = (dt.date.today() - calc.maxday).days
    if age > 3:
        log.warning("The latest console poll on file is for %s, %d days ago", calc.maxday, age)
    m = calc.minday.replace(day=1)
    while m <= calc.maxday:
        month = m.isoformat()[:7]
        if not closed_row(con, month) and has_figures(calc.month(month, quiet=True)):
            bad += do_report(con, month, out, calc)
        m = (m + dt.timedelta(days=32)).replace(day=1)
    return bad


def start_log(db):
    for h in log.handlers:
        h.close()
    path = os.path.join(os.path.dirname(os.path.abspath(db)), "tankrec.log")
    log.setLevel(logging.INFO)
    f = logging.FileHandler(path, encoding="utf-8")
    f.setFormatter(logging.Formatter("%(asctime)s %(levelname)-7s %(message)s"))
    s = logging.StreamHandler(sys.stderr)
    s.setFormatter(logging.Formatter("%(levelname)s: %(message)s"))
    log.handlers[:] = [f, s]


def main(argv=None):
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--db", default=argparse.SUPPRESS, help="database file (default: tankrec.db beside the program)")
    ap = argparse.ArgumentParser(prog="tankrec.py", description="Tank reconciliation, TR-114", parents=[common])
    sub = ap.add_subparsers(dest="cmd", required=True)

    def command(name, text):
        return sub.add_parser(name, help=text, parents=[common])

    command("load", "load every interface file in a folder").add_argument("folder")
    p = command("report", "write the workbook for a month")
    p.add_argument("month", type=month_arg)
    p.add_argument("--out", required=True)
    command("close", "close a month").add_argument("month", type=month_arg)
    p = command("show", "list one tank day by day")
    p.add_argument("site")
    p.add_argument("tank")
    p.add_argument("first", type=date_arg)
    p.add_argument("last", type=date_arg)
    command("correct", "enter corrections from a CSV file").add_argument("file")
    command("corrections", "list the corrections on file")
    p = command("withdraw", "withdraw a correction")
    p.add_argument("number")
    p.add_argument("--by", required=True)
    p.add_argument("--reason", required=True)
    p = command("nightly", "load a folder, then report every open month")
    p.add_argument("folder")
    p.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    db = getattr(a, "db", os.path.join(HERE, "tankrec.db"))

    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    start_log(db)
    what = " ".join(argv if argv is not None else sys.argv[1:])
    log.info("START %s", what)
    try:
        con = connect(db)
        try:
            bad = {"load": lambda: tr_load.load_folder(con, a.folder, log),
                   "report": lambda: do_report(con, a.month, a.out),
                   "close": lambda: do_close(con, a.month),
                   "show": lambda: do_show(con, a.site, a.tank, a.first, a.last),
                   "correct": lambda: tr_correct.load_file(con, a.file, log),
                   "corrections": lambda: do_corrections(con),
                   "withdraw": lambda: tr_correct.withdraw(con, a.number, a.by, a.reason, log),
                   "nightly": lambda: do_nightly(con, a.folder, a.out)}[a.cmd]()
        finally:
            con.close()
    except PermissionError as e:
        log.error("No permission for %s", e.filename)
        bad = 1
    except Exception as e:
        log.exception("Run failed: %s", e)
        bad = 1
    code = 1 if bad else 0
    log.info("END exit code %d", code)
    return code


if __name__ == "__main__":
    sys.exit(main())
