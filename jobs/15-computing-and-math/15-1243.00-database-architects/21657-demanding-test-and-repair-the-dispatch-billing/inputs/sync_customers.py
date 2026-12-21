r"""sync_customers.py - pull customer changes from QuickBooks into the dispatch db
BM  3/2024, last touched 9/2025

Task Scheduler, every night 2:05 am:
    python sync_customers.py  C:\BSL\data\dispatch.db  C:\BSL\qb\customers_delta.csv

QuickBooks only exports customers that changed since the last export, so most
nights the file is just the header row.
"""
import csv
import sqlite3
import sys
from datetime import datetime

LOG = "sync_customers.log"


def log(msg, when=None):
    when = when or datetime.now()
    with open(LOG, "a") as f:
        f.write(when.strftime("%Y-%m-%d %H:%M:%S") + "  " + msg + "\n")


def sync(dbfile, csvfile, when=None):
    db = sqlite3.connect(dbfile)
    cur = db.cursor()
    n = 0
    with open(csvfile, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            n += 1
            if r["status"] == "Closed":
                cur.execute("SELECT customer_id FROM customers WHERE cust_code = ?", (r["cust_code"],))
                row = cur.fetchone()
                if row:
                    cur.execute("DELETE FROM customers WHERE customer_id = ?", (row[0],))
                    log("%s  %s  closed in QB, removed id %s" % (r["cust_code"], r["name"], row[0]), when)
                continue
            # replace = insert if new, update if we already have it
            cur.execute(
                "INSERT OR REPLACE INTO customers "
                "(cust_code, name, bill_addr, city, state, zip, ap_email, terms_days, active) "
                "VALUES (?,?,?,?,?,?,?,?,1)",
                (r["cust_code"], r["name"], r["bill_addr"], r["city"], r["state"],
                 r["zip"], r["ap_email"], int(r["terms_days"] or 30)))
            log("%s  %s  written, id %s" % (r["cust_code"], r["name"], cur.lastrowid), when)
    db.commit()
    db.close()
    log("done, %d row(s)" % n, when)


if __name__ == "__main__":
    sync(sys.argv[1], sys.argv[2])
