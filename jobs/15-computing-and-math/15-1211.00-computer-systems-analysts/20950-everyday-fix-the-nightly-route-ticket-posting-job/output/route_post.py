#!/usr/bin/env python3
"""
route_post.py - nightly post of handheld route tickets into LinenBill

Cron on lbserver (Ubuntu 22.04, Python 3.10, standard library only, box is on
Central time):

    30 20 * * 1-5  lbsvc  /usr/bin/python3 /srv/linenbill/route_post.py

The RouteTap dock server drops one file a night in the inbox, ROUTES_YYYYMMDD.csv,
about 8:20 once the hotel truck is back. The "Post Routes" button on the LinenBill
admin page runs this same script with --date.

File layout (one row per ticket line, sorted by route / ticket / line). Each row is
in the format of the app version on the handheld that wrote it, so one file can have
both. Where they differ it is 5.8 first, then 6.0:
    REC           D = detail, T = trailer (last row)
    ROUTE         1-7
    TICKET        ticket number, unique
    LINE          line number on the ticket
    ACCT          customer number / padded with leading zeros to 8
    ITEM          item code
    DELIV         clean pieces delivered (this is what we bill), 0 / empty if none
    SOIL          soiled pieces picked up, 0 / empty if none
    DELIVERED_AT  MM/DD/YYYY HH:MM local / YYYY-MM-DDTHH:MM:SSZ, which is UTC
    DRIVER        driver number
    STATUS        C = complete, V = voided on the handheld
    NOTE          free text
    APP_VER       app version (column not there before Dock Server 6.0, not used here)
Trailer carries route / ticket / line counts and DELIV / SOIL piece totals in the
matching columns. Voided tickets are not in the trailer counts.

A file posts completely or not at all. If anything goes wrong nothing is kept, the
file stays in the inbox, and it can be run again once the cause is fixed. Running a
file again never posts a line twice, and never touches a ticket that was keyed by
hand or is already on an invoice.

Exit code: 0 = posted, or was already posted    1 = failed, see the log
           2 = no file in the inbox for that date

History
    2021-03-15 sburton  first version, replaces keying from paper
    2021-09-02 sburton  skip voids
    2023-02-20 sburton  customer_stock kept up to date here instead of the weekly job
    2024-07-11 sburton  --date option so billing can run a missed night
    2026-06-11          RouteTap 6.0 row format (UTC times, padded ACCT, empty
                        quantities); one transaction per file; safe to run twice;
                        file checked against its trailer before posting
"""
import argparse
import csv
import logging
import shutil
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

BASE = Path("/srv/linenbill")
LOCAL_TZ = ZoneInfo("America/Chicago")

log = logging.getLogger("route_post")


def get_args():
    p = argparse.ArgumentParser(description="Post a day's route tickets to LinenBill")
    p.add_argument("--date", help="route date YYYY-MM-DD (default today)")
    p.add_argument("--db", default=str(BASE / "linenbill.db"))
    p.add_argument("--inbox", default=str(BASE / "inbox"))
    p.add_argument("--archive", default=str(BASE / "archive"))
    p.add_argument("--log", default=str(BASE / "log" / "route_post.log"))
    return p.parse_args()


def now():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def get_price(db, customer_id, item_code):
    """Customer's agreed price if there is one, otherwise list."""
    row = db.execute(
        "SELECT unit_price FROM customer_prices WHERE customer_id = ? AND item_code = ?",
        (customer_id, item_code)).fetchone()
    if row is None:
        row = db.execute("SELECT list_price FROM items WHERE item_code = ?",
                         (item_code,)).fetchone()
    return row[0] if row else None


def local_time(text):
    """DELIVERED_AT as local time. 6.0 handhelds send UTC, 5.8 send local."""
    if text.endswith("Z"):
        utc = datetime.strptime(text, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
        return utc.astimezone(LOCAL_TZ)
    return datetime.strptime(text, "%m/%d/%Y %H:%M")


def pieces(text):
    """DELIV / SOIL as a number. 6.0 handhelds leave it empty for none."""
    return int(text) if text.strip() else 0


def find_customer(db, acct):
    """Customer number as it is in the customer list, or None if not on file."""
    for customer_id in (acct, acct.lstrip("0")):
        if db.execute("SELECT 1 FROM customers WHERE customer_id = ?",
                      (customer_id,)).fetchone():
            return customer_id
    return None


def read_file(infile):
    """Detail rows of the file, after checking them against the trailer."""
    with open(infile, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if not rows or rows[-1]["REC"] != "T":
        raise ValueError("no trailer row, file is incomplete")
    trailer = rows[-1]
    detail = [r for r in rows if r["REC"] == "D"]
    live = [r for r in detail if r["STATUS"] != "V"]

    found = (len({r["TICKET"] for r in live}), len(live),
             sum(pieces(r["DELIV"]) for r in live), sum(pieces(r["SOIL"]) for r in live))
    expected = tuple(pieces(trailer[c]) for c in ("TICKET", "LINE", "DELIV", "SOIL"))
    if found != expected:
        raise ValueError("file does not match its trailer (tickets, lines, delivered, "
                         "soiled): file has %s, trailer says %s" % (found, expected))
    return detail


def post_line(db, row):
    """Post one detail row. Returns "posted", "skipped" or "already" (posted before)."""
    ticket_no = row["TICKET"]
    line_no = int(row["LINE"])
    item_code = row["ITEM"]

    delivered = local_time(row["DELIVERED_AT"])

    customer_id = find_customer(db, row["ACCT"])
    if customer_id is None:
        log.warning("ticket %s line %s: customer %s not on file, line skipped",
                    ticket_no, line_no, row["ACCT"])
        return "skipped"

    ticket = db.execute("SELECT customer_id, source, invoice_no FROM tickets "
                        "WHERE ticket_no = ?", (ticket_no,)).fetchone()
    if ticket is not None:
        on_file, source, invoice_no = ticket
        if on_file != customer_id:
            log.warning("ticket %s line %s: ticket is already on file for customer %s, "
                        "not %s, line skipped", ticket_no, line_no, on_file, customer_id)
            return "skipped"
        if source != "HANDHELD":
            return "already"        # keyed by hand, leave it as keyed
        if db.execute("SELECT 1 FROM ticket_lines WHERE ticket_no = ? AND line_no = ?",
                      (ticket_no, line_no)).fetchone():
            return "already"
        if invoice_no is not None:
            log.warning("ticket %s line %s: not on file but ticket is already on "
                        "invoice %s, line skipped", ticket_no, line_no, invoice_no)
            return "skipped"

    price = get_price(db, customer_id, item_code)
    if price is None:
        log.warning("ticket %s line %s: item %s not on file, line skipped",
                    ticket_no, line_no, item_code)
        return "skipped"

    qty_deliv = pieces(row["DELIV"])
    qty_soil = pieces(row["SOIL"])

    db.execute(
        "INSERT OR IGNORE INTO tickets (ticket_no, customer_id, route, driver_no, "
        "delivered_at, service_date, source, posted_at) VALUES (?,?,?,?,?,?,?,?)",
        (ticket_no, customer_id, int(row["ROUTE"]), row["DRIVER"],
         delivered.strftime("%Y-%m-%d %H:%M"), delivered.strftime("%Y-%m-%d"),
         "HANDHELD", now()))
    db.execute(
        "INSERT INTO ticket_lines (ticket_no, line_no, item_code, qty_deliv, qty_soil, "
        "unit_price, ext_amount, note, posted_at) VALUES (?,?,?,?,?,?,?,?,?)",
        (ticket_no, line_no, item_code, qty_deliv, qty_soil,
         price, round(qty_deliv * price, 2), row["NOTE"] or None, now()))

    # pieces sitting at the customer = last count + delivered - picked up
    db.execute(
        "INSERT INTO customer_stock (customer_id, item_code, count_qty, qty_out, updated_at) "
        "VALUES (?,?,0,?,?) ON CONFLICT (customer_id, item_code) DO UPDATE SET "
        "qty_out = qty_out + excluded.qty_out, updated_at = excluded.updated_at",
        (customer_id, item_code, qty_deliv - qty_soil, now()))
    return "posted"


def post_file(db, infile):
    """Post every live row. The caller commits or rolls back."""
    count = {"posted": 0, "skipped": 0, "already": 0, "void": 0}
    for row in read_file(infile):
        if row["STATUS"] == "V":
            count["void"] += 1
            continue
        try:
            count[post_line(db, row)] += 1
        except Exception:
            log.error("ticket %s line %s could not be posted", row["TICKET"], row["LINE"])
            raise
    return count


def run(db, infile, archive):
    # Take the write lock before looking for the file. If the button is hit twice the
    # second run waits here until the first has finished, then finds nothing to do.
    db.execute("BEGIN IMMEDIATE")
    if not infile.exists():
        done = db.execute("SELECT 1 FROM post_runs WHERE file_name = ? AND status = 'OK'",
                          (infile.name,)).fetchone()
        db.execute("ROLLBACK")
        if done:
            log.info("%s was already posted, nothing to do", infile.name)
            return 0
        log.error("%s not found in inbox", infile.name)
        return 2

    run_id = db.execute(
        "INSERT INTO post_runs (file_name, started_at, status) VALUES (?,?,'RUNNING')",
        (infile.name, now())).lastrowid
    db.execute("SAVEPOINT posting")
    try:
        count = post_file(db, infile)
    except Exception:
        log.exception("post failed on %s, nothing from this run was kept", infile.name)
        db.execute("ROLLBACK TO posting")
        db.execute("UPDATE post_runs SET finished_at = ?, status = 'FAILED' WHERE run_id = ?",
                   (now(), run_id))
        db.execute("COMMIT")
        return 1

    db.execute("UPDATE post_runs SET finished_at = ?, status = 'OK', lines_posted = ?, "
               "lines_skipped = ? WHERE run_id = ?",
               (now(), count["posted"], count["skipped"], run_id))
    db.execute("COMMIT")
    log.info("done %s: %d lines posted, %d skipped, %d void, %d already posted",
             infile.name, count["posted"], count["skipped"], count["void"],
             count["already"])

    try:
        shutil.move(str(infile), str(archive / infile.name))
    except FileNotFoundError:
        if not (archive / infile.name).exists():
            raise
        # a second run got in after our commit and archived it for us
    return 0


def main():
    args = get_args()
    logging.basicConfig(filename=args.log, level=logging.INFO,
                        format="%(asctime)s %(levelname)-7s %(message)s")

    if args.date:
        route_date = datetime.strptime(args.date, "%Y-%m-%d")
    else:
        route_date = datetime.now()
    infile = Path(args.inbox) / ("ROUTES_%s.csv" % route_date.strftime("%Y%m%d"))

    log.info("start %s%s", infile.name, " (manual, --date)" if args.date else "")

    # isolation_level=None: run() does its own BEGIN / COMMIT
    db = sqlite3.connect(args.db, timeout=60, isolation_level=None)
    try:
        return run(db, infile, Path(args.archive))
    except Exception:
        log.exception("run of %s did not finish cleanly", infile.name)
        return 1
    finally:
        db.close()      # rolls back anything not committed


if __name__ == "__main__":
    sys.exit(main())
