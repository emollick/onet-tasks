#!/usr/bin/env python3
"""
load_lots.py - one-time load of the starting lots for Restock 3.0
Panorama Ambulance Service, Inc.

Usage (run from the folder that holds supply.db and restock.py):

    python load_lots.py Central_Supply_Lot_Count_2026-03-10.xlsx

Sets supply.db up for restock.py 3.0 (CR-2026-014), loads the lot count
workbook as the starting stock and writes
    lot_differences.csv   items where the count and the system did not agree

It loads everything or nothing, and will not run twice on the same database.
Needs openpyxl.

What it does to supply.db
    lot          new table, stock by item and lot number, with the expiration
    stock        was a table, now a view that adds up the lots, same columns
    shelf_life   new table, minimum days left to issue, by item category
    lot_start    new table, what this program loaded, kept for "trace"
    receipt      gets lot_no and exp_date, blank on receipts before 3.0
    pick         gets lot_no, blank on picks before 3.0

Change history
  1.0  2026-03  I. Walsh    first version, for restock.py 3.0
"""

import argparse
import os
import re
import sqlite3
from datetime import datetime

import openpyxl

from restock import (NOLOT, add_to_lot, all_or_nothing, has_lots, month_end, open_db,
                     read_exp, stop, write_csv)

# Starting values from the CR. After the load, change them in supply.db, not here.
SHELF_LIFE = [
    ("AIR", "Airway and oxygen", 30),
    ("IVS", "IV supplies and fluids", 60),
    ("MED", "Medications", 90),
    ("CAR", "Cardiac", 30),
    ("DIA", "Diagnostics", 45),
    ("WND", "Wound care and immobilization", 30),
    ("PPE", "Protective equipment", 30),
    ("CLN", "Cleaning and linen", 0),
]

SCHEMA = [
    "CREATE TABLE lot (item_no TEXT NOT NULL REFERENCES items, lot_no TEXT NOT NULL,"
    " exp_date TEXT, qty INTEGER NOT NULL CHECK (qty >= 0), PRIMARY KEY (item_no, lot_no))",

    "CREATE TABLE lot_start (item_no TEXT NOT NULL, lot_no TEXT NOT NULL,"
    " qty INTEGER NOT NULL, source_file TEXT NOT NULL, PRIMARY KEY (item_no, lot_no),"
    " FOREIGN KEY (item_no, lot_no) REFERENCES lot)",

    "CREATE TABLE shelf_life (category TEXT PRIMARY KEY, covers TEXT NOT NULL,"
    " min_days INTEGER NOT NULL)",

    "ALTER TABLE receipt ADD COLUMN lot_no TEXT",
    "ALTER TABLE receipt ADD COLUMN exp_date TEXT",
    "ALTER TABLE pick ADD COLUMN lot_no TEXT",

    "DROP TABLE stock",
    "CREATE VIEW stock AS SELECT i.item_no AS item_no,"
    " CAST(COALESCE((SELECT SUM(l.qty) FROM lot l WHERE l.item_no = i.item_no), 0)"
    " AS INTEGER) AS qty_on_hand FROM items i",
]

COLUMNS = ["Item #", "Lot #", "Exp", "Qty"]


def text(value):
    """Cell value as text. Excel keeps an all-digit lot number as a number."""
    if value is None:
        return ""
    if isinstance(value, float) and value.is_integer():
        value = int(value)
    return str(value).strip()


def cell_exp(cell):
    """Expiration in a cell, as a date. Raises ValueError if it is not one."""
    if isinstance(cell.value, datetime):
        # Typed as 03/2027, Excel may store March 1 and show only month and year.
        shown = re.sub(r"\[[^\]]*\]", "", cell.number_format).lower()
        return cell.value.date() if "d" in shown else month_end(cell.value)
    return read_exp(text(cell.value))


def find_header(wb):
    """Return (sheet, header row number, {column name: position})."""
    for ws in wb.worksheets:
        for row in ws.iter_rows():
            names = [text(c.value) for c in row]
            if all(c in names for c in COLUMNS):
                return ws, row[0].row, {c: names.index(c) for c in COLUMNS}
    stop("no count sheet found, looked for columns " + ", ".join(COLUMNS))


def read_count(filename, items):
    """Return {(item_no, lot_no): [exp_date, qty]} with lines for one lot added up."""
    ws, header, col = find_header(openpyxl.load_workbook(filename, data_only=True))
    lots = {}
    counted = set()
    for row in ws.iter_rows(min_row=header + 1):
        item_no = text(row[col["Item #"]].value)
        lot_no = text(row[col["Lot #"]].value)
        exp_cell = row[col["Exp"]]
        qty = text(row[col["Qty"]].value)
        if not (item_no or lot_no or text(exp_cell.value) or qty):
            continue

        where = "row %d: item %s" % (row[0].row, item_no or "(blank)")
        if item_no not in items:
            stop("%s not on file, nothing loaded" % where)
        it = items[item_no]
        if not qty.isdecimal():
            stop("%s has bad quantity '%s', nothing loaded" % (where, qty))
        qty = int(qty)
        if qty % it["issue_pack"]:
            stop("%s quantity %d is not a whole number of issue packs of %d, nothing loaded"
                 % (where, qty, it["issue_pack"]))
        counted.add(item_no)

        if it["dated"] == "N":
            lot_no, exp = NOLOT, None
        elif qty == 0:
            continue
        elif not lot_no or exp_cell.value is None:
            stop("%s has no lot or expiration, nothing loaded" % where)
        else:
            try:
                exp = cell_exp(exp_cell).isoformat()
            except ValueError as e:
                stop("%s lot %s: %s, nothing loaded" % (where, lot_no, e))

        lot = lots.setdefault((item_no, lot_no), [exp, 0])
        if lot[0] != exp:
            stop("%s lot %s has expiration %s here and %s on an earlier row, nothing loaded"
                 % (where, lot_no, exp, lot[0]))
        lot[1] += qty

    missing = sorted(set(items) - counted)
    if missing:
        stop("not on the count sheet: item %s. Add a line for each, quantity 0 if the bin"
             " is empty. Nothing loaded" % ", ".join(missing))
    return lots


def load(conn, files, filename):
    if has_lots(conn):
        stop("lots have already been loaded into this database, nothing changed")

    items = {r["item_no"]: r for r in conn.execute("SELECT * FROM items")}
    system = {r["item_no"]: r["qty_on_hand"] for r in conn.execute("SELECT * FROM stock")}
    lots = read_count(filename, items)

    for sql in SCHEMA:
        conn.execute(sql)
    conn.executemany("INSERT INTO shelf_life (category, covers, min_days) VALUES (?,?,?)",
                     SHELF_LIFE)
    for (item_no, lot_no), (exp, qty) in lots.items():
        add_to_lot(conn, item_no, lot_no, exp, qty)
        conn.execute("INSERT INTO lot_start (item_no, lot_no, qty, source_file)"
                     " VALUES (?,?,?,?)", (item_no, lot_no, qty, os.path.basename(filename)))

    count = {r["item_no"]: r["qty_on_hand"] for r in conn.execute("SELECT * FROM stock")}
    write_csv(files, "lot_differences.csv",
              ["item_no", "descr", "system_qty", "count_qty", "difference"],
              [(i, items[i]["descr"], system.get(i, 0), count[i], count[i] - system.get(i, 0))
               for i in sorted(items) if count[i] != system.get(i, 0)])
    print("%d lots, %d units loaded from %s" % (len(lots), sum(count.values()), filename))


def main():
    ap = argparse.ArgumentParser(description="One-time load of the starting lots")
    ap.add_argument("file", help="lot count workbook")
    args = ap.parse_args()
    try:
        conn = open_db()
        with all_or_nothing(conn) as files:
            load(conn, files, args.file)
    except (OSError, sqlite3.Error) as e:
        stop("%s. Nothing was changed in supply.db." % e)


if __name__ == "__main__":
    main()
