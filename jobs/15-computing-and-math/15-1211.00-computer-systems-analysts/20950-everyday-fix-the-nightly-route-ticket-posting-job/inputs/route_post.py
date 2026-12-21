#!/usr/bin/env python3
"""
route_post.py - nightly post of handheld route tickets into LinenBill

Cron on lbserver (Ubuntu 22.04, Python 3.10, standard library only, box is on
Central time):

    30 20 * * 1-5  lbsvc  /usr/bin/python3 /srv/linenbill/route_post.py

The RouteTap dock server drops one file a night in the inbox, ROUTES_YYYYMMDD.csv,
about 8:20 once the hotel truck is back. The "Post Routes" button on the LinenBill
admin page runs this same script with --date.

File layout (one row per ticket line, sorted by route / ticket / line):
    REC           D = detail, T = trailer (last row)
    ROUTE         1-7
    TICKET        ticket number, unique
    LINE          line number on the ticket
    ACCT          customer number
    ITEM          item code
    DELIV         clean pieces delivered (this is what we bill)
    SOIL          soiled pieces picked up
    DELIVERED_AT  MM/DD/YYYY HH:MM
    DRIVER        driver number
    STATUS        C = complete, V = voided on the handheld
    NOTE          free text
Trailer carries route / ticket / line counts and DELIV / SOIL piece totals in the
matching columns. Voided tickets are not in the trailer counts.

History
    2021-03-15 sburton  first version, replaces keying from paper
    2021-09-02 sburton  skip voids
    2023-02-20 sburton  customer_stock kept up to date here instead of the weekly job
    2024-07-11 sburton  --date option so billing can run a missed night
"""
import argparse
import csv
import logging
import shutil
import sqlite3
import sys
from datetime import datetime
from pathlib import Path

BASE = Path("/srv/linenbill")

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


def post_line(db, row):
    """Post one detail row. Returns True if posted, False if skipped."""
    ticket_no = row["TICKET"]
    customer_id = row["ACCT"]
    item_code = row["ITEM"]

    delivered = datetime.strptime(row["DELIVERED_AT"], "%m/%d/%Y %H:%M")

    cust = db.execute("SELECT name FROM customers WHERE customer_id = ?",
                      (customer_id,)).fetchone()
    if cust is None:
        log.warning("ticket %s line %s: customer %s not on file, line skipped",
                    ticket_no, row["LINE"], customer_id)
        return False

    price = get_price(db, customer_id, item_code)
    if price is None:
        log.warning("ticket %s line %s: item %s not on file, line skipped",
                    ticket_no, row["LINE"], item_code)
        return False

    qty_deliv = int(row["DELIV"])
    qty_soil = int(row["SOIL"])

    db.execute(
        "INSERT OR IGNORE INTO tickets (ticket_no, customer_id, route, driver_no, "
        "delivered_at, service_date, source, posted_at) VALUES (?,?,?,?,?,?,?,?)",
        (ticket_no, customer_id, int(row["ROUTE"]), row["DRIVER"],
         delivered.strftime("%Y-%m-%d %H:%M"), delivered.strftime("%Y-%m-%d"),
         "HANDHELD", now()))
    db.execute(
        "INSERT INTO ticket_lines (ticket_no, line_no, item_code, qty_deliv, qty_soil, "
        "unit_price, ext_amount, note, posted_at) VALUES (?,?,?,?,?,?,?,?,?)",
        (ticket_no, int(row["LINE"]), item_code, qty_deliv, qty_soil,
         price, round(qty_deliv * price, 2), row["NOTE"] or None, now()))

    # pieces sitting at the customer = last count + delivered - picked up
    db.execute(
        "INSERT INTO customer_stock (customer_id, item_code, count_qty, qty_out, updated_at) "
        "VALUES (?,?,0,?,?) ON CONFLICT (customer_id, item_code) DO UPDATE SET "
        "qty_out = qty_out + excluded.qty_out, updated_at = excluded.updated_at",
        (customer_id, item_code, qty_deliv - qty_soil, now()))
    db.commit()
    return True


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
    if not infile.exists():
        log.error("%s not found in inbox", infile.name)
        return 2

    db = sqlite3.connect(args.db)
    run_id = db.execute(
        "INSERT INTO post_runs (file_name, started_at, status) VALUES (?,?,'RUNNING')",
        (infile.name, now())).lastrowid
    db.commit()

    posted = skipped = voids = 0
    try:
        with open(infile, newline="", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                if row["REC"] != "D":
                    continue
                if row["STATUS"] == "V":
                    voids += 1
                    continue
                if post_line(db, row):
                    posted += 1
                else:
                    skipped += 1
    except Exception:
        log.exception("post failed on %s", infile.name)
        db.execute("UPDATE post_runs SET finished_at = ?, status = 'FAILED' WHERE run_id = ?",
                   (now(), run_id))
        db.commit()
        db.close()
        return 1

    db.execute("UPDATE post_runs SET finished_at = ?, status = 'OK', lines_posted = ?, "
               "lines_skipped = ? WHERE run_id = ?", (now(), posted, skipped, run_id))
    db.commit()
    db.close()
    shutil.move(str(infile), str(Path(args.archive) / infile.name))
    log.info("done %s: %d lines posted, %d skipped, %d void", infile.name,
             posted, skipped, voids)
    return 0


if __name__ == "__main__":
    sys.exit(main())
