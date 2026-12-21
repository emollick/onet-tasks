r"""sync_customers.py - pull customer changes from QuickBooks into the dispatch db
BM  3/2024, last touched 3/2026

Task Scheduler, every night 2:05 am:
    python sync_customers.py  C:\BSL\data\dispatch.db  C:\BSL\qb\customers_delta.csv

QuickBooks only exports customers that changed since the last export, so most
nights the file is just the header row.

A customer we already have is updated where it stands. It keeps its number, so
its jobs, rates, invoices and billing terms stay attached. A customer closed in
QuickBooks is marked inactive, never deleted.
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
    db = sqlite3.connect(dbfile, timeout=30)
    db.execute("PRAGMA foreign_keys = ON")
    cur = db.cursor()
    n = 0
    msgs = []
    try:
        with open(csvfile, newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                n += 1
                cur.execute("SELECT customer_id FROM customers WHERE cust_code = ?", (r["cust_code"],))
                row = cur.fetchone()
                if r["status"] == "Closed":
                    if row:
                        cur.execute("UPDATE customers SET active = 0 WHERE customer_id = ?", row)
                        cur.execute("SELECT COUNT(*) FROM jobs WHERE customer_id = ? AND status = 'SCHED'", row)
                        booked = cur.fetchone()[0]
                        msgs.append("%s  %s  closed in QB, id %s marked inactive%s" % (
                            r["cust_code"], r["name"], row[0],
                            ", STILL HAS %d BOOKED JOB(S)" % booked if booked else ""))
                    continue
                vals = (r["name"], r["bill_addr"], r["city"], r["state"], r["zip"], r["ap_email"],
                        int(r["terms_days"] or 30))
                if row:
                    cur.execute(
                        "UPDATE customers SET name = ?, bill_addr = ?, city = ?, state = ?, zip = ?, "
                        "ap_email = ?, terms_days = ?, active = 1 WHERE customer_id = ?", vals + row)
                    msgs.append("%s  %s  updated, id %s" % (r["cust_code"], r["name"], row[0]))
                else:
                    cur.execute(
                        "INSERT INTO customers "
                        "(name, bill_addr, city, state, zip, ap_email, terms_days, active, cust_code) "
                        "VALUES (?,?,?,?,?,?,?,1,?)", vals + (r["cust_code"],))
                    msgs.append("%s  %s  NEW, id %s, KEY IN TERMS AND RATES FROM THE SIGNED SCHEDULE" % (
                        r["cust_code"], r["name"], cur.lastrowid))
        db.commit()
    except Exception as e:
        db.rollback()
        log("FAILED, nothing written: %s: %s" % (type(e).__name__, e), when)
        raise
    finally:
        db.close()
    for m in msgs:
        log(m, when)
    log("done, %d row(s)" % n, when)


if __name__ == "__main__":
    sync(sys.argv[1], sys.argv[2])
