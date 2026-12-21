"""
BatchWeigh monthly usage report: what was weighed out of each drum, and what it cost.

    python usage_report.py 2026-06                  to the screen
    python usage_report.py 2026-06 -o usage.csv     to a file

One row per product used in the month, in product code order, then a TOTAL row.
Cost is worked out pour by pour at the price in force on the day of the pour.
"""

import argparse
import csv
import os
import sys

import batchweigh

KG_TO_LB = 1.0 / batchweigh.LB_TO_KG

COLUMNS = ["product_code", "product_name", "class", "lots", "pours", "kg_used", "lb_used",
           "cost"]


def price_on(db, product_code, day):
    row = db.execute(
        "SELECT per_kg FROM prices WHERE product_code = ? AND effective <= ? "
        "ORDER BY effective DESC LIMIT 1", (product_code, day)).fetchone()
    return row["per_kg"]


def usage_rows(db, month):
    rows = []
    total_pours = 0
    total_grams = 0.0
    total_cost = 0.0
    all_lots = set()
    products = db.execute("SELECT * FROM products ORDER BY product_code").fetchall()
    for product in products:
        code = product["product_code"]
        n_pours = 0
        grams = 0.0
        cost = 0.0
        used_by = set()
        lots = db.execute("SELECT DISTINCT lot_no FROM pours "
                          "WHERE substr(weighed_at, 1, 7) = ?", (month,)).fetchall()
        for lot in lots:
            pours = db.execute("SELECT * FROM pours WHERE lot_no = ? AND product_code = ?",
                               (lot["lot_no"], code)).fetchall()
            for pour in pours:
                if pour["weighed_at"][:7] != month:
                    continue
                n_pours += 1
                grams += pour["grams"]
                cost += pour["grams"] / 1000.0 * price_on(db, code, pour["weighed_at"][:10])
                used_by.add(lot["lot_no"])
        if n_pours == 0:
            continue
        rows.append([code, product["name"], product["class"], len(used_by), n_pours,
                     "%.3f" % (grams / 1000.0), "%.2f" % (grams / 1000.0 * KG_TO_LB),
                     "%.2f" % cost])
        total_pours += n_pours
        total_grams += grams
        total_cost += cost
        all_lots |= used_by
    rows.append(["TOTAL", "", "", len(all_lots), total_pours, "%.3f" % (total_grams / 1000.0),
                 "%.2f" % (total_grams / 1000.0 * KG_TO_LB), "%.2f" % total_cost])
    return rows


def main(argv=None):
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser(prog="usage_report")
    ap.add_argument("month", help="YYYY-MM")
    ap.add_argument("-o", "--output")
    ap.add_argument("--db", default=os.path.join(here, "weighlog.db"))
    args = ap.parse_args(argv)

    db = batchweigh.connect(args.db)
    rows = usage_rows(db, args.month)
    out = open(args.output, "w", newline="") if args.output else sys.stdout
    writer = csv.writer(out)
    writer.writerow(COLUMNS)
    writer.writerows(rows)
    if args.output:
        out.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
