#!/usr/bin/env python3
# ---------------------------------------------------------------------------
# PROGRAM   STGBILL      STORAGE AND HANDLING BILLING, CONTRACT ACCOUNTS
# OWNER     BILLING SYSTEMS, PALO VERDE DISTRIBUTION SERVICES
# SCHEDULE  MONTHLY, FIRST BUSINESS DAY, AFTER WMS EXTRACT WMSX210
#
# USAGE     python3 stgbill.py --acct HMH --period 202602 --rev 0
#                  --lots  HMH_LOTS_20260301.csv
#                  --txns  HMH_TXNS_20260301.csv
#                  --rates HMH_RATES.csv
#                  --out   .
#
# OUTPUT    <acct>_<period>_R<rev>_INVDTL.csv   INVOICE DETAIL, TO CUSTOMER
#           <acct>_<period>_R<rev>_PRTOUT.txt   RUN LISTING, TO BILLING OPS
#
# STEPS     010 LOAD WMS EXTRACT          050 INBOUND / OUTBOUND HANDLING
#           020 LOAD RATE TABLE           060 ORDER PROCESSING
#           030 PALLET INVENTORY          070 INVOICE DETAIL AND LISTING
#           040 STORAGE
#
# CHANGE LOG
#  4.0  2025-07-28  JLOPEZ    HMH ACCOUNT ADDED. FIRST PERIOD 202507.
#  4.1  2025-11-12  ASNYDER   UPPER/TRIM ON LOT NUMBER IN STEP 030, RF GUNS
#                             SENDING LOWER CASE AND PADDED LOT NUMBERS.
#  4.2  2026-02-20  JLOPEZ    AMENDMENT 1 RATES. RATE TABLE NOW CARRIES
#                             EFFECTIVE DATES. LOADER AND STEPS 040-070
#                             REWRITTEN.
#  4.3  2026-03-09  JPEREZ    CORRECTIONS TO EXHIBIT B AFTER INVOICE
#                             HMH-202602-00.
#                             010  TRAILING MINUS READ AS NEGATIVE, WAS SET
#                                  TO ZERO. LOT NUMBER UPPER/TRIM MOVED HERE
#                                  FROM STEPS 030 AND 050 SO THAT STEP 030
#                                  USES THE LOT INDEX AGAIN (SLOW SINCE 4.1).
#                             030  OPENING PALLETS AS OF LAST DAY OF PRIOR
#                                  MONTH, WAS FIRST DAY OF BILLING MONTH.
#                             040  RECEIPTS ON THE 15TH PAY A FULL MONTH.
#                             050  FULL PALLET LINE, PART PALLET COUNTS AS
#                                  ONE, WAS DROPPED.
#                             060  ONE CHARGE PER ORDER, WAS PER ORDER AND
#                                  LOT. CHARGED ONLY IN MONTH OF FIRST SHIP
#                                  DATE.
#                             ALL  RATE IN EFFECT ON DATE OF SERVICE, WAS
#                                  MONTH END. DECIMAL ARITHMETIC, HALF CENT
#                                  AWAY FROM ZERO.
#                             070  INVOICE TOTAL IS SUM OF ROUNDED LINES.
# ---------------------------------------------------------------------------
import argparse
import calendar
import csv
import datetime
import os
import sqlite3
import sys
import time
from decimal import ROUND_HALF_UP, Decimal

VERSION = "4.3"
STEP_LIMIT_SEC = 60         # OPERATIONS STANDARD, ANY ONE STEP
LINES_PER_PAGE = 58
VM_TICK = 100000            # SQLITE VM INSTRUCTIONS PER PROGRESS CALLBACK

DESCR = {
    "STOR-REC": "RECURRING STORAGE",
    "STOR-INI": "INITIAL STORAGE",
    "HAND-INP": "INBOUND, PALLETIZED",
    "HAND-INF": "INBOUND, FLOOR LOADED",
    "HAND-OUP": "OUTBOUND, FULL PALLET",
    "HAND-OUC": "OUTBOUND, CASE PICK",
    "ORD-PROC": "ORDER PROCESSING",
}
UOM = {
    "STOR-REC": "PLT", "STOR-INI": "PLT", "HAND-INP": "PLT",
    "HAND-INF": "CS", "HAND-OUP": "PLT", "HAND-OUC": "CS", "ORD-PROC": "ORD",
}
CLASSES = ("AM", "CC", "HZ")
CENT = Decimal("0.01")
FULL, HALF = Decimal("1.0"), Decimal("0.5")

SCHEMA = """
CREATE TABLE lot (
    lot_no TEXT, rcpt_no TEXT, rcpt_date TEXT, sku TEXT, class TEXT,
    pallets INTEGER, cases INTEGER, cases_per_plt INTEGER, load_type TEXT);
CREATE TABLE txn (
    txn_no TEXT, txn_date TEXT, order_no TEXT, lot_no TEXT, txn_type TEXT,
    pick_type TEXT, cases INTEGER, status TEXT);
CREATE TABLE rate (
    charge_code TEXT, class TEXT, eff_date TEXT, rate TEXT);
CREATE INDEX ix_lot_no   ON lot (lot_no);
CREATE INDEX ix_txn_lot  ON txn (lot_no);
CREATE INDEX ix_txn_date ON txn (txn_date);
"""

SQL_ONHAND = """
SELECT l.lot_no, l.class, l.cases_per_plt,
       l.cases
       - COALESCE((SELECT SUM(t.cases) FROM txn t
                    WHERE t.lot_no = l.lot_no
                      AND t.txn_type = 'SHP' AND t.status = 'A'
                      AND t.txn_date <= :asof), 0)
       + COALESCE((SELECT SUM(t.cases) FROM txn t
                    WHERE t.lot_no = l.lot_no
                      AND t.txn_type = 'ADJ' AND t.status = 'A'
                      AND t.txn_date <= :asof), 0) AS cases_oh
  FROM lot l
 WHERE l.rcpt_date <= :asof
 ORDER BY l.lot_no
"""

SQL_RECEIPTS = """
SELECT lot_no, rcpt_no, rcpt_date, class, pallets, cases, load_type
  FROM lot
 WHERE rcpt_date BETWEEN :start AND :end
 ORDER BY rcpt_date, lot_no
"""

SQL_OUTBOUND = """
SELECT t.txn_no, t.txn_date, t.order_no, l.lot_no, t.pick_type, t.cases,
       l.class, l.cases_per_plt
  FROM txn t JOIN lot l ON l.lot_no = t.lot_no
 WHERE t.txn_type = 'SHP' AND t.status = 'A'
   AND t.txn_date BETWEEN :start AND :end
 ORDER BY t.txn_date, t.txn_no
"""

SQL_ORDERS = """
SELECT order_no, MIN(txn_date) AS ship_date
  FROM txn
 WHERE txn_type = 'SHP' AND status = 'A'
   AND txn_date <= :end
 GROUP BY order_no
HAVING MIN(txn_date) >= :start
 ORDER BY ship_date, order_no
"""

SQL_RATE = """
SELECT rate FROM rate
 WHERE charge_code = ? AND class IN (?, '*') AND eff_date <= ?
 ORDER BY eff_date DESC LIMIT 1
"""


class Listing:
    """132-COLUMN PAGED LISTING."""

    def __init__(self, acct, period, rev):
        self.head = "PALO VERDE DISTRIBUTION SERVICES"
        self.sub = "ACCT %s  PERIOD %s  REV %s" % (acct, period, rev)
        self.lines, self.page, self.left, self.title = [], 0, 0, ""

    def new_page(self, title):
        self.page += 1
        self.title = title
        if self.page > 1:
            self.lines.append("\f")
        self.lines.append("%-44s%-64s%s" % (
            self.head, "STGBILL %s   %s" % (VERSION, self.sub),
            "PAGE %4d" % self.page))
        self.lines.append(title)
        self.lines.append("-" * 118)
        self.left = LINES_PER_PAGE - 3

    def put(self, text=""):
        if self.left <= 0:
            self.new_page(self.title)
        self.lines.append(text)
        self.left -= 1

    def save(self, path):
        with open(path, "w", encoding="ascii", newline="\n") as f:
            f.write("\n".join(self.lines) + "\n")


class StgBill:

    def __init__(self, args):
        self.a = args
        y, m = int(args.period[:4]), int(args.period[4:])
        self.start = "%04d%02d01" % (y, m)
        self.prior_end = (datetime.date(y, m, 1)
                          - datetime.timedelta(days=1)).strftime("%Y%m%d")
        self.end = "%04d%02d%02d" % (y, m, calendar.monthrange(y, m)[1])
        self.invoice = "%s-%s-%02d" % (args.acct, args.period, args.rev)
        self.db = sqlite3.connect(":memory:")
        self.db.executescript(SCHEMA)
        self.ticks = 0
        self.db.set_progress_handler(self.on_tick, VM_TICK)
        self.exceptions = []
        self.detail = []
        self.summary = {}
        self.inventory = {}
        self.counts = {}
        self.stats = []

    # -- STEP CONTROL -------------------------------------------------------
    def on_tick(self):
        self.ticks += 1
        return 0

    def step(self, step_no, title, func):
        t0, k0 = time.perf_counter(), self.ticks
        rows = func()
        self.stats.append((step_no, title, rows, self.ticks - k0,
                           time.perf_counter() - t0))

    # -- 010 ----------------------------------------------------------------
    def to_int(self, value, fname, rec, key, date):
        """WMS NEGATIVES CARRY A TRAILING MINUS, 12- IS MINUS TWELVE."""
        text = value.strip()
        try:
            if text.endswith("-") and text[:-1].isdigit():
                return -int(text[:-1])
            return int(text)
        except ValueError:
            self.exceptions.append((fname, rec, key, date, "CASES", text))
            return 0

    @staticmethod
    def to_lot(value):
        """LOT NUMBER IN ONE FORM, SO THE STEPS CAN USE THE LOT INDEXES."""
        return value.strip().upper()

    def load_extract(self):
        n = 0
        with open(self.a.lots, newline="") as f:
            for rec, r in enumerate(csv.DictReader(f), 1):
                self.db.execute("INSERT INTO lot VALUES (?,?,?,?,?,?,?,?,?)", (
                    self.to_lot(r["LOT_NO"]), r["RCPT_NO"], r["RCPT_DATE"],
                    r["SKU"], r["CLASS"], int(r["PALLETS"]), int(r["CASES"]),
                    int(r["CASES_PER_PLT"]), r["LOAD_TYPE"]))
                n += 1
        self.counts["LOTS"] = n
        with open(self.a.txns, newline="") as f:
            for rec, r in enumerate(csv.DictReader(f), 1):
                cases = self.to_int(r["CASES"], "TXNS", rec, r["TXN_NO"],
                                    r["TXN_DATE"])
                self.db.execute("INSERT INTO txn VALUES (?,?,?,?,?,?,?,?)", (
                    r["TXN_NO"], r["TXN_DATE"], r["ORDER_NO"],
                    self.to_lot(r["LOT_NO"]), r["TXN_TYPE"], r["PICK_TYPE"],
                    cases, r["STATUS"]))
                n += 1
        self.counts["TXNS"] = n - self.counts["LOTS"]
        self.db.commit()
        return n

    # -- 020 ----------------------------------------------------------------
    def load_rates(self):
        n = 0
        with open(self.a.rates, newline="") as f:
            for r in csv.DictReader(f):
                self.db.execute("INSERT INTO rate VALUES (?,?,?,?)", (
                    r["CHARGE_CODE"], r["CLASS"], r["EFF_DATE"],
                    r["RATE"].strip()))
                n += 1
        self.db.commit()
        return n

    def get_rate(self, code, cls, as_of):
        row = self.db.execute(SQL_RATE, (code, cls, as_of)).fetchone()
        if row is None:
            sys.exit("STGBILL: NO RATE FOR %s %s AT %s" % (code, cls, as_of))
        return Decimal(row[0])

    # -- 030 ----------------------------------------------------------------
    def onhand(self, as_of):
        """PALLETS ON HAND BY LOT. A PART PALLET COUNTS AS A PALLET."""
        out = []
        for lot_no, cls, cpp, cases in self.db.execute(
                SQL_ONHAND, {"asof": as_of}):
            if cases > 0:
                out.append((lot_no, cls, -(-cases // cpp)))
        return out

    def pallet_inventory(self):
        self.opening = self.onhand(self.prior_end)
        self.closing = self.onhand(self.end)
        for name, rows in (("OPEN", self.opening), ("CLOSE", self.closing)):
            for cls in CLASSES:
                self.inventory[name, cls] = sum(
                    p for _, c, p in rows if c == cls)
        return len(self.opening) + len(self.closing)

    # -- INVOICE LINE -------------------------------------------------------
    def add_line(self, code, svc_date, ref, lot_no, cls, qty, factor=FULL):
        rate = self.get_rate(code, cls, svc_date)
        amount = (qty * rate * factor).quantize(CENT, ROUND_HALF_UP)
        self.detail.append((code, svc_date, ref, lot_no, cls, qty, rate,
                            factor, amount))
        key = (code, cls, rate, factor)
        s = self.summary.setdefault(key, [0, 0, Decimal(0)])
        s[0] += 1
        s[1] += qty
        s[2] += amount

    # -- 040 ----------------------------------------------------------------
    def storage(self):
        n0 = len(self.detail)
        for lot_no, cls, pallets in self.opening:
            self.add_line("STOR-REC", self.start, lot_no, lot_no, cls, pallets)
        for lot_no, rcpt, date, cls, pallets, cases, load in self.db.execute(
                SQL_RECEIPTS, {"start": self.start, "end": self.end}).fetchall():
            factor = FULL if int(date[6:]) <= 15 else HALF
            self.add_line("STOR-INI", date, rcpt, lot_no, cls, pallets, factor)
        return len(self.detail) - n0

    # -- 050 ----------------------------------------------------------------
    def handling(self):
        n0 = len(self.detail)
        span = {"start": self.start, "end": self.end}
        for lot_no, rcpt, date, cls, pallets, cases, load in self.db.execute(
                SQL_RECEIPTS, span).fetchall():
            if load == "F":
                self.add_line("HAND-INF", date, rcpt, lot_no, cls, cases)
            else:
                self.add_line("HAND-INP", date, rcpt, lot_no, cls, pallets)
        for txn, date, order, lot_no, pick, cases, cls, cpp in self.db.execute(
                SQL_OUTBOUND, span).fetchall():
            if pick == "FP":
                self.add_line("HAND-OUP", date, order, lot_no, cls,
                              -(-cases // cpp))
            else:
                self.add_line("HAND-OUC", date, order, lot_no, cls, cases)
        return len(self.detail) - n0

    # -- 060 ----------------------------------------------------------------
    def order_processing(self):
        n0 = len(self.detail)
        for order, date in self.db.execute(
                SQL_ORDERS, {"start": self.start, "end": self.end}).fetchall():
            self.add_line("ORD-PROC", date, order, "", "*", 1)
        return len(self.detail) - n0

    # -- 070 ----------------------------------------------------------------
    def write_detail(self):
        path = os.path.join(self.a.out, "%s_%s_R%d_INVDTL.csv" % (
            self.a.acct, self.a.period, self.a.rev))
        with open(path, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["INVOICE_NO", "LINE_NO", "CHARGE_CODE", "DESCRIPTION",
                        "SVC_DATE", "REFERENCE", "LOT_NO", "CLASS", "QTY",
                        "UOM", "RATE", "FACTOR", "AMOUNT"])
            for i, d in enumerate(self.detail, 1):
                code, date, ref, lot_no, cls, qty, rate, factor, amount = d
                w.writerow([self.invoice, i, code, DESCR[code], date, ref,
                            lot_no, cls, qty, UOM[code], "%.3f" % rate,
                            "%.1f" % factor, "%.2f" % amount])
        return len(self.detail)

    def print_listing(self):
        p = Listing(self.a.acct, self.a.period, self.a.rev)

        p.new_page("SECTION A   STEP STATISTICS")
        p.put("%-6s%-34s%12s%16s%14s" % (
            "STEP", "", "ROWS OUT", "VM INSTR (M)", "ELAPSED SEC"))
        for no, title, rows, ticks, sec in self.stats:
            flag = ("   *** WARNING  OVER %d SEC STEP LIMIT" % STEP_LIMIT_SEC
                    if sec > STEP_LIMIT_SEC else "")
            p.put("%-6s%-34s%12s%16s%14.1f%s" % (
                no, title, "{:,}".format(rows),
                "{:,.1f}".format(ticks * VM_TICK / 1e6), sec, flag))
        p.put()
        p.put("ACCESS PATHS")
        for no, sql in (("030", SQL_ONHAND), ("050", SQL_OUTBOUND),
                        ("060", SQL_ORDERS)):
            names = {"asof": self.end, "start": self.start, "end": self.end}
            for row in self.db.execute("EXPLAIN QUERY PLAN " + sql, names):
                p.put("  STEP %s  %s" % (no, row[3]))

        p.new_page("SECTION B   INPUT EXCEPTIONS")
        p.put("%-6s%8s  %-10s%-10s%-8s%-10s%s" % (
            "FILE", "REC", "TXN NO", "DATE", "FIELD", "VALUE", "ACTION"))
        prior = 0
        for fname, rec, key, date, field, text in self.exceptions:
            if date < self.start:
                prior += 1
                continue
            p.put("%-6s%8d  %-10s%-10s%-8s%-10s%s" % (
                fname, rec, key, date, field, text,
                "NOT NUMERIC, SET TO ZERO"))
        p.put()
        p.put("EXCEPTIONS THIS PERIOD %6d" % (len(self.exceptions) - prior))
        p.put("EXCEPTIONS PRIOR PERIODS %4d   (NOT LISTED)" % prior)

        p.new_page("SECTION C   INPUT COUNTS AND PALLET INVENTORY")
        p.put("LOT RECORDS READ          %8s" % "{:,}".format(
            self.counts["LOTS"]))
        p.put("TRANSACTION RECORDS READ  %8s" % "{:,}".format(
            self.counts["TXNS"]))
        p.put()
        p.put("%-30s%10s%10s%10s%12s" % (("PALLETS ON HAND",) + CLASSES
                                         + ("TOTAL",)))
        for name, label in (("OPEN", "OPENING"), ("CLOSE", "CLOSING")):
            v = [self.inventory[name, c] for c in CLASSES]
            p.put("%-30s%10s%10s%10s%12s" % tuple(
                [label] + ["{:,}".format(x) for x in v + [sum(v)]]))

        p.new_page("SECTION D   INVOICE CONTROL   %s" % self.invoice)
        p.put("%-10s%-24s%-6s%9s%8s%8s%12s%16s" % (
            "CHARGE", "", "CLASS", "RATE", "FACTOR", "LINES", "QTY",
            "AMOUNT"))
        order = list(DESCR)
        total, last, sub = Decimal(0), None, Decimal(0)
        for key in sorted(self.summary,
                          key=lambda k: (order.index(k[0]), k[1:])):
            code, cls, rate, factor = key
            if last is not None and code != last:
                p.put("%77s%16s" % ("", "{:,.2f}".format(sub) + " *"))
                sub = Decimal(0)
            n, qty, amt = self.summary[key]
            p.put("%-10s%-24s%-6s%9.3f%8.1f%8s%12s%16s" % (
                code, DESCR[code], cls, rate, factor, "{:,}".format(n),
                "{:,}".format(qty), "{:,.2f}".format(amt)))
            total, sub, last = total + amt, sub + amt, code
        p.put("%77s%16s" % ("", "{:,.2f}".format(sub) + " *"))
        foot = sum(d[8] for d in self.detail)
        p.put()
        p.put("%-40s%53s" % ("INVOICE TOTAL", "{:,.2f}".format(total)))
        p.put("%-40s%53s" % ("DETAIL FILE FOOTING", "{:,.2f}".format(foot)))
        diff = round(total, 2) - round(foot, 2)
        p.put("%-40s%53s" % ("DIFFERENCE", "{:,.2f}".format(diff)))
        p.put("*** OUT OF BALANCE ***" if abs(diff) >= 0.005 else "IN BALANCE")
        p.put()
        p.put("DETAIL LINES WRITTEN  %s" % "{:,}".format(len(self.detail)))
        p.put("END OF LISTING")
        p.save(os.path.join(self.a.out, "%s_%s_R%d_PRTOUT.txt" % (
            self.a.acct, self.a.period, self.a.rev)))

    def run(self):
        self.step("010", "LOAD WMS EXTRACT", self.load_extract)
        self.step("020", "LOAD RATE TABLE", self.load_rates)
        self.step("030", "PALLET INVENTORY", self.pallet_inventory)
        self.step("040", "STORAGE", self.storage)
        self.step("050", "INBOUND / OUTBOUND HANDLING", self.handling)
        self.step("060", "ORDER PROCESSING", self.order_processing)
        self.step("070", "INVOICE DETAIL", self.write_detail)
        self.print_listing()


def main():
    ap = argparse.ArgumentParser(description="Storage and handling billing")
    ap.add_argument("--acct", required=True)
    ap.add_argument("--period", required=True, help="YYYYMM")
    ap.add_argument("--rev", type=int, default=0)
    ap.add_argument("--lots", required=True)
    ap.add_argument("--txns", required=True)
    ap.add_argument("--rates", required=True)
    ap.add_argument("--out", default=".")
    StgBill(ap.parse_args()).run()


if __name__ == "__main__":
    main()
