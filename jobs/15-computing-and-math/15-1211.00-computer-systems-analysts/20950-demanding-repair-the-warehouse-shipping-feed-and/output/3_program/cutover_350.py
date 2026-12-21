#!/usr/bin/env python3
"""
cutover_350.py - one-off set-up for edi_notify 3.5.0 (INC-2330)

Run once, with the edi_notify service stopped. It creates two tables and tells the new
program which lines each customer's books already have, so that the first poll sends only
what is left.

  edi_told     one row per line per send: the cases and pounds the customer was told
  edi_outbox   every interchange as built, and whether it has been answered

The starting rows come from cutover_lines_<customer>.csv, one file per customer. For
Chirikof the file is every line finished by 2:00 pm on Friday 22 May, at the weight it had
at that moment. Those lines are on Chirikof's books once the correction file is loaded.
A line reweighed since then differs from the file and goes out as a 947 WC. A line
finished since then is not in the file and goes out as new.

  cutover_350.py --config edi_notify.ini LINES.csv [LINES.csv ...]            check only
  cutover_350.py --config edi_notify.ini LINES.csv [LINES.csv ...] --commit   do it
  add --db wms_extract.sqlite to run against a copy of the tables

It stops without changing anything if a check fails.
"""
import argparse
import configparser
import csv
import sys

import edi_notify as en

STOPPED_AT = "2026-05-22 14:00:01"          # last poll before the feed was shut

DDL = [
    """CREATE TABLE edi_told (
         txn_id   INTEGER       NOT NULL,
         partner  VARCHAR(10)   NOT NULL,
         doc_type VARCHAR(3)    NOT NULL,
         isa_ctrl INTEGER       NULL,
         gs_ctrl  INTEGER       NULL,
         st_ctrl  VARCHAR(9)    NULL,
         cases    INTEGER       NOT NULL,
         lbs      DECIMAL(12,2) NOT NULL,
         status   VARCHAR(4)    NOT NULL,
         told_ts  VARCHAR(19)   NOT NULL)""",
    "CREATE INDEX ix_edi_told_txn ON edi_told (txn_id)",
    "CREATE INDEX ix_edi_told_gs ON edi_told (partner, gs_ctrl, st_ctrl)",
    """CREATE TABLE edi_outbox (
         partner   VARCHAR(10)   NOT NULL,
         isa_ctrl  INTEGER       NOT NULL,
         payload   {text}        NOT NULL,
         docs      INTEGER       NOT NULL,
         line_cnt  INTEGER       NOT NULL,
         status    VARCHAR(7)    NOT NULL,
         queued_ts VARCHAR(19)   NOT NULL,
         sent_ts   VARCHAR(19)   NULL,
         PRIMARY KEY (partner, isa_ctrl))""",
]


def stop(msg):
    print("STOPPED, nothing changed: " + msg)
    sys.exit(1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    ap.add_argument("--db")
    ap.add_argument("--commit", action="store_true")
    ap.add_argument("lines", nargs="+")
    a = ap.parse_args()
    cfg = configparser.ConfigParser()
    cfg.optionxform = str
    cfg.read(a.config)
    db = en.Db(cfg, a.db)
    partners = list(cfg["partners"])

    last = db.state("last_poll_ts")
    if last != STOPPED_AT:
        stop("last poll was %s, expected %s. Has the old program run again?" % (last, STOPPED_AT))

    rows = []
    for path in a.lines:
        with open(path, newline="") as f:
            rows += list(csv.DictReader(f))
    ids = [int(r["txn_id"]) for r in rows]
    if len(ids) != len(set(ids)):
        stop("the same txn_id is in the files twice")
    for p in partners:
        if not any(r["partner"] == p for r in rows):
            stop("no lines for %s. It would be sent everything since %s again"
                 % (p, cfg["edi"]["start_from"]))
    have = dict((t, (o, c)) for t, o, c in db.q(
        "SELECT txn_id, owner, cases FROM inv_txn WHERE created_ts >= ?", (cfg["edi"]["start_from"],)))
    for r in rows:
        if have.get(int(r["txn_id"])) != (r["partner"], int(r["cases"])):
            stop("txn_id %s in the file does not match inv_txn" % r["txn_id"])

    db.lock()                                         # opens the transaction
    for sql in DDL:
        try:
            db.x(sql.format(text="TEXT" if db.kind == "sqlite" else "VARCHAR(MAX)"))
        except Exception as e:
            db.cn.rollback()
            stop("could not create the tables. Has this been run already? (%s)" % e)
    for r in rows:
        db.x("INSERT INTO edi_told (txn_id, partner, doc_type, cases, lbs, status, told_ts)"
             " VALUES (?,?,'CUT',?,?,?,?)",
             (int(r["txn_id"]), r["partner"], int(r["cases"]), r["lbs"], r["status"], STOPPED_AT))

    for p in partners:
        mine = [r for r in rows if r["partner"] == p]
        print("%s  settled %d lines, on hold %d" % (
            p, sum(r["status"] == "BASE" for r in mine), sum(r["status"] == "HELD" for r in mine)))
    left = [dict(zip(en.COLS, r)) for r in db.q(en.SELECT_SQL, (cfg["edi"]["start_from"],))]
    print("\nStill to go out when the service starts:")
    for p in partners:
        for k in ("RCV", "SHP", "ADJ"):
            for doc in en.group_docs([r for r in left if r["owner"] == p and r["txn_type"] == k]):
                h = doc[0]
                what = "weight change" if h["told_n"] else "new"
                print("  %s  %s  %-8s %-7s %d lines, txn %d to %d  %s" % (
                    p, k, h["doc_no"], h["bol_no"] or "", len(doc),
                    min(r["txn_id"] for r in doc), max(r["txn_id"] for r in doc), what))
    if a.commit:
        db.cn.commit()
        print("\nDONE. Committed.")
    else:
        db.cn.rollback()
        print("\nCheck only. Nothing was changed.")


if __name__ == "__main__":
    main()
