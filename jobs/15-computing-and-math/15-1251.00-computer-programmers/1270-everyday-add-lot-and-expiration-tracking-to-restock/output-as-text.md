# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## load\_lots.py

[Open the file](output/load_lots.py) · Python code, 7 KB

```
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
```

## lot\_differences.csv

[Open the file](output/lot_differences.csv) · CSV table, 1 KB

| item\_no | descr | system\_qty | count\_qty | difference |
|---|---|---|---|---|
| 1040 | Nasal cannula adult 7 ft | 145 | 140 | -5 |
| 1058 | BVM resuscitator infant, old style | 6 | 4 | -2 |
| 2013 | IV catheter 20 ga x 1.0 in | 290 | 280 | -10 |
| 3071 | Ondansetron 4 mg/2 mL vial | 45 | 43 | -2 |
| 5015 | Roller gauze 4.5 in sterile | 170 | 180 | 10 |
| 5060 | Cervical collar, adj adult | 44 | 45 | 1 |
| 6011 | Nitrile gloves M, box 100 | 95 | 92 | -3 |
| 7031 | Blanket, disposable | 125 | 120 | -5 |

## picklist\_2026-03-10.csv

[Open the file](output/picklist_2026-03-10.csv) · CSV table, 19 KB

| station\_no | station\_name | bin | item\_no | descr | uom | lot\_no | exp\_date | qty | flag |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Truxtun Ave (HQ) | A02 | 1021 | ET tube 6.5 cuffed | EA | 74C2469429 | 2027-04-30 | 1 |   |
| 1 | Truxtun Ave (HQ) | A02 | 1022 | ET tube 7.0 cuffed | EA | 71B2408860 | 2026-09-21 | 1 |   |
| 1 | Truxtun Ave (HQ) | A03 | 1030 | i-gel supraglottic size 3 | EA | 71L2541942 | 2026-10-31 | 1 |   |
| 1 | Truxtun Ave (HQ) | A04 | 1041 | Nasal cannula w/ EtCO2 adult | EA | 202438 | 2026-07-14 | 5 |   |
| 1 | Truxtun Ave (HQ) | A05 | 1046 | Non-rebreather mask pediatric | EA | 202364 | 2027-05-02 | 2 |   |
| 1 | Truxtun Ave (HQ) | A07 | 1060 | CPAP circuit w/ mask, adult lg | EA | 71F2532762 | 2026-09-23 | 2 |   |
| 1 | Truxtun Ave (HQ) | A08 | 1070 | Suction canister 1200 mL | EA | NOLOT |   | 2 |   |
| 1 | Truxtun Ave (HQ) | B01 | 2014 | IV catheter 22 ga x 1.0 in | EA | 4878769 | 2026-10-31 | 10 |   |
| 1 | Truxtun Ave (HQ) | B02 | 2020 | IV start kit w/ Tegaderm | EA | C726786 | 2026-12-31 | 10 |   |
| 1 | Truxtun Ave (HQ) | B03 | 2025 | IV admin set 10 gtt, 92 in | EA | 5210328 | 2026-12-31 | 5 |   |
| 1 | Truxtun Ave (HQ) | B03 | 2026 | IV admin set 60 gtt | EA | P445152 | 2027-02-28 | 5 |   |
| 1 | Truxtun Ave (HQ) | B04 | 2050 | Saline flush 10 mL syringe | EA | 5281329 | 2026-06-30 | 40 |   |
| 1 | Truxtun Ave (HQ) | B05 | 2040 | Sodium chloride 0.9% 1000 mL bag | BG | Y512846 | 2027-07-31 | 4 |   |
| 1 | Truxtun Ave (HQ) | B05 | 2041 | Sodium chloride 0.9% 250 mL bag | BG | C643489 | 2027-05-31 | 2 |   |
| 1 | Truxtun Ave (HQ) | C01 | 3010 | Adenosine 6 mg/2 mL vial | VL | 863369 | 2026-09-30 | 1 |   |
| 1 | Truxtun Ave (HQ) | C01 | 3015 | Albuterol 2.5 mg/3 mL neb | EA | 96-536-DK | 2026-07-31 | 5 |   |
| 1 | Truxtun Ave (HQ) | C02 | 3030 | Calcium chloride 1 g/10 mL syringe | SY | D12008 | 2027-05-31 | 2 |   |
| 1 | Truxtun Ave (HQ) | C03 | 3040 | Epinephrine 0.1 mg/mL 10 mL syringe | SY | H70988 | 2026-12-31 | 3 |   |
| 1 | Truxtun Ave (HQ) | C03 | 3041 | Epinephrine 1 mg/mL 1 mL vial | VL | 576352 | 2027-03-31 | 1 |   |
| 1 | Truxtun Ave (HQ) | C04 | 3046 | Glucose oral gel 15 g | TB | 345798 | 2026-08-31 | 2 |   |
| 1 | Truxtun Ave (HQ) | C05 | 3060 | Naloxone 2 mg/2 mL syringe | SY | 409563 | 2027-01-31 | 1 |   |
| 1 | Truxtun Ave (HQ) | C06 | 3071 | Ondansetron 4 mg/2 mL vial | VL | L67048 | 2026-11-30 | 4 |   |
| 1 | Truxtun Ave (HQ) | C06 | 3075 | Sodium bicarbonate 50 mEq/50 mL syr | SY | D98785 | 2027-04-30 | 1 |   |
| 1 | Truxtun Ave (HQ) | D02 | 4016 | Defib pads pediatric | PR | 25150-9 | 2026-10-31 | 1 |   |
| 1 | Truxtun Ave (HQ) | D03 | 4020 | ECG paper 100 mm roll | RL | NOLOT |   | 1 |   |
| 1 | Truxtun Ave (HQ) | D04 | 4030 | Glucose test strips, vial 50 | VL | 25288-4 | 2027-01-31 | 4 | CRIT |
| 1 | Truxtun Ave (HQ) | D05 | 4035 | Probe cover, thermometer, box 100 | BX | NOLOT |   | 1 |   |
| 1 | Truxtun Ave (HQ) | E01 | 5010 | Gauze sponge 4x4 sterile, pk 2 | PK | 23126-8 | 2026-09-30 | 25 |   |
| 1 | Truxtun Ave (HQ) | E02 | 5030 | Tourniquet CAT gen 7 | EA | NOLOT |   | 1 |   |
| 1 | Truxtun Ave (HQ) | E03 | 5035 | Hemostatic gauze, Z-fold | EA | C25190A | 2028-07-09 | 3 | CRIT |
| 1 | Truxtun Ave (HQ) | E04 | 5050 | Tape, silk 2 in | RL | NOLOT |   | 1 |   |
| 1 | Truxtun Ave (HQ) | E04 | 5055 | Triangular bandage | EA | NOLOT |   | 1 |   |
| 1 | Truxtun Ave (HQ) | E05 | 5060 | Cervical collar, adj adult | EA | NOLOT |   | 2 |   |
| 1 | Truxtun Ave (HQ) | F01 | 6011 | Nitrile gloves M, box 100 | BX | 23347-2 | 2026-09-18 | 2 |   |
| 1 | Truxtun Ave (HQ) | F01 | 6012 | Nitrile gloves L, box 100 | BX | L25214B | 2030-07-31 | 10 | CRIT |
| 1 | Truxtun Ave (HQ) | F01 | 6013 | Nitrile gloves XL, box 100 | BX | 24189-8 | 2027-02-21 | 1 |   |
| 1 | Truxtun Ave (HQ) | F02 | 6020 | N95 respirator, regular, box 20 | BX | 23272-1 | 2027-04-29 | 2 |   |
| 1 | Truxtun Ave (HQ) | G03 | 7030 | Cot sheet, disposable, fitted | EA | NOLOT |   | 10 |   |
| 2 | Oildale | A02 | 1024 | ET tube 8.0 cuffed | EA | 72K2541512 | 2026-09-15 | 1 |   |
| 2 | Oildale | A04 | 1041 | Nasal cannula w/ EtCO2 adult | EA | 202438 | 2026-07-14 | 5 |   |
| 2 | Oildale | A05 | 1045 | Non-rebreather mask adult | EA | 71B2355622 | 2026-09-30 | 5 |   |
| 2 | Oildale | A05 | 1046 | Non-rebreather mask pediatric | EA | 202364 | 2027-05-02 | 1 |   |
| 2 | Oildale | A05 | 1050 | Nebulizer w/ T-piece | EA | 74J2458180 | 2027-01-08 | 5 |   |
| 2 | Oildale | A06 | 1055 | BVM resuscitator adult | EA | 72C2484900 | 2026-04-09 | 2 |   |
| 2 | Oildale | A07 | 1060 | CPAP circuit w/ mask, adult lg | EA | 71F2532762 | 2026-09-23 | 1 |   |
| 2 | Oildale | B01 | 2013 | IV catheter 20 ga x 1.0 in | EA | P829802 | 2027-04-30 | 10 |   |
| 2 | Oildale | B03 | 2026 | IV admin set 60 gtt | EA | J447102 | 2028-03-31 | 5 |   |
| 2 | Oildale | B03 | 2030 | Saline lock extension set | EA | P310127 | 2027-11-30 | 5 |   |
| 2 | Oildale | B05 | 2040 | Sodium chloride 0.9% 1000 mL bag | BG | Y512846 | 2027-07-31 | 4 |   |
| 2 | Oildale | B05 | 2041 | Sodium chloride 0.9% 250 mL bag | BG | C643489 | 2027-05-31 | 2 |   |
| 2 | Oildale | B06 | 2045 | Dextrose 10% 250 mL bag | BG | P287697 | 2026-06-30 | 1 |   |
| 2 | Oildale | C04 | 3046 | Glucose oral gel 15 g | TB | 345798 | 2026-08-31 | 1 |   |
| 2 | Oildale | C06 | 3070 | Ondansetron 4 mg ODT | EA | 24-318-DK | 2027-02-28 | 10 | CRIT |
| 2 | Oildale | D01 | 4010 | ECG electrode, adult, pk 4 | PK | 25109-8 | 2026-04-15 | 5 |   |
| 2 | Oildale | D04 | 4030 | Glucose test strips, vial 50 | VL | 25288-4 | 2027-01-31 | 1 |   |
| 2 | Oildale | D05 | 4035 | Probe cover, thermometer, box 100 | BX | NOLOT |   | 1 |   |
| 2 | Oildale | E01 | 5015 | Roller gauze 4.5 in sterile | RL | KR24147B | 2026-09-30 | 5 |   |
| 2 | Oildale | E02 | 5020 | Trauma dressing 10x30 | EA | 23113-6 | 2027-02-28 | 1 |   |
| 2 | Oildale | E04 | 5050 | Tape, silk 2 in | RL | NOLOT |   | 1 |   |

… (199 more rows in the original file)

## pull\_2026-03-10.csv

[Open the file](output/pull_2026-03-10.csv) · CSV table, 1 KB

| bin | item\_no | descr | lot\_no | exp\_date | days\_left | qty | status |
|---|---|---|---|---|---|---|---|
| A06 | 1058 | BVM resuscitator infant, old style | 202459 | 2025-10-14 | -147 | 4 | EXPIRED |
| B03 | 2030 | Saline lock extension set | 4211466 | 2026-05-02 | 53 | 35 | SHORT DATED |
| B05 | 2041 | Sodium chloride 0.9% 250 mL bag | Y663836 | 2026-04-30 | 51 | 14 | SHORT DATED |
| C02 | 3020 | Aspirin 81 mg chewable, btl 36 | A14698 | 2026-03-31 | 21 | 12 | SHORT DATED |
| C02 | 3020 | Aspirin 81 mg chewable, btl 36 | D83412 | 2026-05-31 | 82 | 14 | SHORT DATED |
| C03 | 3041 | Epinephrine 1 mg/mL 1 mL vial | 49-323-LL | 2026-04-30 | 51 | 22 | SHORT DATED |
| C03 | 3041 | Epinephrine 1 mg/mL 1 mL vial | H37689 | 2026-05-31 | 82 | 24 | SHORT DATED |
| C04 | 3047 | Glucagon 1 mg kit (old NDC) | 508489 | 2025-12-31 | -69 | 2 | EXPIRED |
| E02 | 5025 | Occlusive chest seal, vented, pr | MX24155A | 2026-02-28 | -10 | 3 | EXPIRED |

## reorder\_2026-03-10.csv

[Open the file](output/reorder_2026-03-10.csv) · CSV table, 2 KB

| item\_no | descr | uom | usable\_qty | on\_hand | reorder\_pt | order\_qty |
|---|---|---|---|---|---|---|
| 1010 | OPA airway kit, 6 sizes | KT | 0 | 0 | 15 | 20 |
| 1015 | NPA airway kit w/ lube | KT | 4 | 4 | 15 | 20 |
| 1021 | ET tube 6.5 cuffed | EA | 5 | 5 | 15 | 20 |
| 1022 | ET tube 7.0 cuffed | EA | 10 | 10 | 19 | 20 |
| 1023 | ET tube 7.5 cuffed | EA | 19 | 19 | 19 | 20 |
| 1024 | ET tube 8.0 cuffed | EA | 4 | 4 | 15 | 20 |
| 1030 | i-gel supraglottic size 3 | EA | 9 | 9 | 13 | 12 |
| 1031 | i-gel supraglottic size 4 | EA | 0 | 0 | 15 | 12 |
| 1032 | i-gel supraglottic size 5 | EA | 7 | 7 | 13 | 12 |
| 1050 | Nebulizer w/ T-piece | EA | 15 | 15 | 40 | 50 |
| 1055 | BVM resuscitator adult | EA | 15 | 15 | 15 | 24 |
| 1060 | CPAP circuit w/ mask, adult lg | EA | 1 | 1 | 15 | 20 |
| 1071 | Suction tubing w/ Yankauer | EA | 8 | 8 | 19 | 50 |
| 2010 | IV catheter 14 ga x 1.75 in | EA | 25 | 25 | 40 | 50 |
| 2011 | IV catheter 16 ga x 1.25 in | EA | 25 | 25 | 40 | 50 |
| 2012 | IV catheter 18 ga x 1.25 in | EA | 60 | 60 | 150 | 300 |
| 2014 | IV catheter 22 ga x 1.0 in | EA | 30 | 30 | 80 | 100 |
| 2015 | IV catheter 24 ga x 0.75 in | EA | 30 | 30 | 35 | 50 |
| 2020 | IV start kit w/ Tegaderm | EA | 30 | 30 | 190 | 400 |
| 2026 | IV admin set 60 gtt | EA | 40 | 40 | 40 | 50 |
| 2030 | Saline lock extension set | EA | 105 | 140 | 115 | 200 |
| 2040 | Sodium chloride 0.9% 1000 mL bag | BG | 0 | 0 | 86 | 196 |
| 2041 | Sodium chloride 0.9% 250 mL bag | BG | 32 | 46 | 46 | 96 |
| 2060 | IO needle set 25 mm | EA | 10 | 10 | 13 | 10 |
| 2061 | IO needle set 45 mm | EA | 6 | 6 | 13 | 10 |
| 3020 | Aspirin 81 mg chewable, btl 36 | BT | 0 | 26 | 15 | 24 |
| 3035 | Diphenhydramine 50 mg/mL vial | VL | 8 | 8 | 19 | 25 |
| 3040 | Epinephrine 0.1 mg/mL 10 mL syringe | SY | 0 | 0 | 43 | 60 |
| 3041 | Epinephrine 1 mg/mL 1 mL vial | VL | 0 | 46 | 29 | 50 |
| 3050 | Ipratropium 0.5 mg/2.5 mL neb | EA | 20 | 20 | 40 | 60 |
| 3055 | Lidocaine 2% 100 mg/5 mL syringe | SY | 0 | 0 | 15 | 20 |
| 3060 | Naloxone 2 mg/2 mL syringe | SY | 30 | 30 | 36 | 60 |
| 3070 | Ondansetron 4 mg ODT | EA | 0 | 0 | 75 | 100 |
| 3071 | Ondansetron 4 mg/2 mL vial | VL | 34 | 34 | 36 | 50 |
| 4015 | Defib pads adult, multifunction | PR | 13 | 13 | 19 | 30 |
| 4016 | Defib pads pediatric | PR | 2 | 2 | 13 | 12 |
| 4020 | ECG paper 100 mm roll | RL | 20 | 20 | 23 | 36 |
| 4030 | Glucose test strips, vial 50 | VL | 0 | 0 | 15 | 36 |
| 4031 | Lancets, safety, box 100 | BX | 0 | 0 | 10 | 12 |
| 4035 | Probe cover, thermometer, box 100 | BX | 13 | 13 | 13 | 20 |
| 5020 | Trauma dressing 10x30 | EA | 16 | 16 | 29 | 50 |
| 5025 | Occlusive chest seal, vented, pr | PR | 2 | 5 | 15 | 20 |
| 5035 | Hemostatic gauze, Z-fold | EA | 0 | 0 | 15 | 24 |
| 5055 | Triangular bandage | EA | 13 | 13 | 29 | 60 |
| 6012 | Nitrile gloves L, box 100 | BX | 0 | 0 | 65 | 150 |
| 6013 | Nitrile gloves XL, box 100 | BX | 21 | 21 | 36 | 80 |
| 6030 | Isolation gown, yellow | EA | 80 | 80 | 80 | 150 |
| 7030 | Cot sheet, disposable, fitted | EA | 60 | 60 | 230 | 600 |

## restock.py

[Open the file](output/restock.py) · Python code, 19 KB

```
#!/usr/bin/env python3
"""
restock.py - nightly station restock, central supply
Panorama Ambulance Service, Inc.

Usage (run from the folder that holds supply.db):

    python restock.py receive receipts_2026-03-09.csv
    python restock.py run --date 2026-03-09 --counts station_counts_2026-03-09.csv
    python restock.py onhand [item_no]
    python restock.py trace item_no lot_no

"run" reads the evening station counts, works out what each station needs to
get back to par, issues it from central supply by lot and writes
    picklist_<date>.csv   what the night tech pulls, and from which lot
    shorts_<date>.csv     what we could not fill
    pull_<date>.csv       lots too close to expiration to issue, or expired
    reorder_<date>.csv    items at or below reorder point, for Purchasing

Stock is kept by lot in the "lot" table. "stock" is a view that adds the lots
up, so it can be read but not updated. The days a lot must have left before it
may be issued are in the "shelf_life" table, by item category. load_lots.py
sets these up, once, before 3.0 is used.

"receive" and "run" do all of their work or none of it. If either one stops
with an error, supply.db is as it was before, and "run" leaves no files.

Change history
  1.0  2017-08  R. Gibson   first version, replaced the Access database
  2.0  2020-04  R. Gibson   moved to SQLite, added issue packs
  2.1  2021-01  R. Gibson   last count wins when a station sends a recount
  2.2  2022-11  I. Walsh    CRIT flag on the pick list
  2.3  2024-02  I. Walsh    reorder file for Purchasing
  2.4  2025-06  I. Walsh    receipts kept in their own table
  3.0  2026-03  I. Walsh    lot and expiration tracking, pull list, trace,
                            new shortage rule (CR-2026-014)
"""

import argparse
import csv
import os
import sqlite3
import sys
from calendar import monthrange
from contextlib import contextmanager
from datetime import date, datetime
from fractions import Fraction

VERSION = "3.0"
DB_FILE = "supply.db"
NOLOT = "NOLOT"         # lot number carried for items with dated = 'N'


def open_db():
    if not os.path.exists(DB_FILE):
        stop("%s is not in this folder" % DB_FILE)
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def has_lots(conn):
    """True once load_lots.py has set this database up for 3.0."""
    return conn.execute("SELECT 1 FROM sqlite_master WHERE type = 'table'"
                        " AND name = 'lot'").fetchone() is not None


def open_lot_db():
    conn = open_db()
    if not has_lots(conn):
        stop("supply.db has no lots yet, run load_lots.py first")
    return conn


@contextmanager
def all_or_nothing(conn):
    """One step: a single transaction, plus the files the step writes.

    Yields a list for write_csv to note its files in. If anything goes wrong
    the transaction is rolled back and those files are removed. The database is
    locked from the start, so a reader cannot hold up the commit at the end.
    """
    files = []
    try:
        with conn:
            conn.execute("BEGIN EXCLUSIVE")
            yield files
    except BaseException:
        for name in files:
            os.remove(name)
        raise


def stop(msg):
    print("ERROR: " + msg)
    sys.exit(1)


def write_csv(files, name, header, rows):
    with open(name, "w", newline="", encoding="utf-8") as f:
        files.append(name)
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    print("  wrote %s (%d lines)" % (name, len(rows)))


def round_up(qty, pack):
    """Round qty up to a whole number of issue packs."""
    return -(-qty // pack) * pack


def read_exp(text):
    """Return an expiration as a date. Month and year only means the last day
    of that month. Raises ValueError if it is not a date."""
    for fmt in ("%Y-%m-%d", "%m/%d/%Y"):
        try:
            return datetime.strptime(text, fmt).date()
        except ValueError:
            pass
    for fmt in ("%Y-%m", "%m/%Y"):
        try:
            return month_end(datetime.strptime(text, fmt))
        except ValueError:
            pass
    raise ValueError("bad expiration '%s'" % text)


def month_end(d):
    return date(d.year, d.month, monthrange(d.year, d.month)[1])


def lot_order(lot):
    """Sort key for issuing: earliest expiration, then lower lot number.

    Lot numbers that are all digits compare as numbers, the rest as text.
    """
    no = lot["lot_no"]
    number = (0, int(no), no) if no.isdecimal() else (1, 0, no)
    return (lot["exp_date"] or "", number)


# ------------------------------------------------------------------ receive

def cmd_receive(args):
    conn = open_lot_db()
    with all_or_nothing(conn):
        receive(conn, args.file)


def receive(conn, filename):
    items = {r["item_no"]: r for r in conn.execute("SELECT * FROM items")}
    on_file = {(r["item_no"], r["lot_no"]): r["exp_date"]
               for r in conn.execute("SELECT * FROM lot")}
    with open(filename, newline="", encoding="utf-8-sig") as f:
        lines = list(csv.DictReader(f))

    receipts = []
    for n, r in enumerate(lines, start=2):
        if r["item_no"] not in items:
            stop("line %d: item %s not on file, nothing loaded" % (n, r["item_no"]))
        it = items[r["item_no"]]
        if not r["qty"].isdigit() or int(r["qty"]) == 0:
            stop("line %d: bad quantity '%s', nothing loaded" % (n, r["qty"]))
        if int(r["qty"]) % it["issue_pack"]:
            stop("line %d: item %s quantity %s is not a whole number of issue packs"
                 " of %d, nothing loaded" % (n, it["item_no"], r["qty"], it["issue_pack"]))

        if it["dated"] == "N":
            lot_no, exp = NOLOT, None
        else:
            lot_no = (r.get("lot_no") or "").strip()
            exp = (r.get("exp_date") or "").strip()
            if not lot_no or not exp:
                stop("line %d: item %s came without a lot or expiration, nothing loaded"
                     % (n, it["item_no"]))
            try:
                exp = read_exp(exp).isoformat()
            except ValueError as e:
                stop("line %d: item %s lot %s: %s, nothing loaded"
                     % (n, it["item_no"], lot_no, e))
            have = on_file.setdefault((it["item_no"], lot_no), exp)
            if have != exp:
                stop("line %d: item %s lot %s came with expiration %s but is on file"
                     " with %s, nothing loaded" % (n, it["item_no"], lot_no, exp, have))
        receipts.append((r["po_no"], it["item_no"], int(r["qty"]), r["rcv_date"],
                         filename, lot_no, exp))

    if conn.execute("SELECT 1 FROM receipt WHERE source_file = ? LIMIT 1",
                    (filename,)).fetchone():
        stop("%s has already been loaded" % filename)

    for rec in receipts:
        conn.execute(
            "INSERT INTO receipt (po_no, item_no, qty, rcv_date, source_file,"
            " lot_no, exp_date) VALUES (?,?,?,?,?,?,?)", rec)
        add_to_lot(conn, rec[1], rec[5], rec[6], rec[2])
    print("%d receipt lines loaded from %s" % (len(lines), filename))


def add_to_lot(conn, item_no, lot_no, exp, qty):
    conn.execute("INSERT INTO lot (item_no, lot_no, exp_date, qty) VALUES (?,?,?,?)"
                 " ON CONFLICT (item_no, lot_no) DO UPDATE SET qty = qty + excluded.qty",
                 (item_no, lot_no, exp, qty))


# ---------------------------------------------------------------------- run

def load_counts(conn, filename, stations, items, par):
    """Return {(station_no, item_no): on_hand}. A later count replaces an earlier one."""
    counts = {}
    stamp = {}
    with open(filename, newline="", encoding="utf-8-sig") as f:
        for n, r in enumerate(csv.DictReader(f), start=2):
            key = (int(r["station_no"]), r["item_no"])
            if key[0] not in stations:
                print("  line %d: station %d not active, skipped" % (n, key[0]))
                continue
            if key[1] not in items:
                print("  line %d: item %s not active, skipped" % (n, key[1]))
                continue
            if key not in par:
                print("  line %d: item %s has no par at station %d, skipped"
                      % (n, key[1], key[0]))
                continue
            when = datetime.strptime(r["counted_at"], "%Y-%m-%d %H:%M")
            if key in stamp and when < stamp[key]:
                continue
            stamp[key] = when
            counts[key] = int(r["on_hand"])

    for st in sorted(stations):
        missing = [i for (s, i) in par if s == st and (s, i) not in counts]
        expected = [i for (s, i) in par if s == st]
        if len(missing) == len(expected):
            print("  NO COUNT from station %d %s - nothing will be issued to it"
                  % (st, stations[st]["name"]))
        else:
            for i in sorted(missing):
                print("  station %d did not count item %s - not issued" % (st, i))
    return counts


def share_out(usable, wants, pack):
    """Split what there is of one item between the stations that need it.

    usable is how many may be issued, in whole packs. wants is a list of dicts
    in station order with st, have, min, par, drive and need. Returns
    {station_no: qty}, zeros included.
    """
    if usable >= sum(w["need"] for w in wants):
        return {w["st"]: w["need"] for w in wants}

    give = {w["st"]: 0 for w in wants}
    # Up to minimum first, longest drive first.
    for w in sorted(wants, key=lambda w: (-w["drive"], w["st"])):
        if w["have"] < w["min"]:
            qty = min(round_up(w["min"] - w["have"], pack), w["need"], usable)
            give[w["st"]] = qty
            usable -= qty
    # Then a pack at a time to whoever is lowest as a percent of par.
    while usable >= pack:
        w = min((w for w in wants if give[w["st"]] < w["need"]),
                key=lambda w: (Fraction(w["have"] + give[w["st"]], w["par"]), w["st"]))
        give[w["st"]] += pack
        usable -= pack
    return give


def load_lots(conn, items, run_date):
    """Return (usable, held), each {item_no: [lot, ...]} in the order to issue.

    A lot is usable if it has no expiration, or has at least the days left
    that shelf_life asks for. Lots with nothing left are not included.
    """
    min_days = {r["category"]: r["min_days"] for r in conn.execute("SELECT * FROM shelf_life")}
    usable = {i: [] for i in items}
    held = {i: [] for i in items}
    for r in conn.execute("SELECT * FROM lot WHERE qty > 0"):
        lot = dict(r, days_left=None)
        ok = True
        if lot["exp_date"]:
            category = items[lot["item_no"]]["category"]
            if category not in min_days:
                stop("item %s: category %s is not in the shelf_life table"
                     % (lot["item_no"], category))
            lot["days_left"] = (date.fromisoformat(lot["exp_date"]) - run_date).days
            ok = lot["days_left"] >= min_days[category]
        (usable if ok else held)[lot["item_no"]].append(lot)
    for lots in list(usable.values()) + list(held.values()):
        lots.sort(key=lot_order)
    return usable, held


def cmd_run(args):
    run_date = datetime.strptime(args.date, "%Y-%m-%d").date()
    conn = open_lot_db()
    with all_or_nothing(conn) as files:
        run(conn, files, run_date, args.counts)


def run(conn, files, run_date, counts_file):
    d = run_date.isoformat()
    if conn.execute("SELECT 1 FROM run_log WHERE run_date = ?", (d,)).fetchone():
        stop("restock for %s has already been run" % run_date)

    print("Restock %s  run date %s" % (VERSION, run_date))
    stations = {r["station_no"]: r for r in conn.execute(
        "SELECT * FROM stations WHERE active = 'Y'")}
    all_items = {r["item_no"]: r for r in conn.execute("SELECT * FROM items")}
    items = {i: r for i, r in all_items.items() if r["active"] == "Y"}
    par = {(r["station_no"], r["item_no"]): r for r in conn.execute("SELECT * FROM par")
           if r["station_no"] in stations and r["item_no"] in items}
    counts = load_counts(conn, counts_file, stations, items, par)
    usable, held = load_lots(conn, all_items, run_date)

    # picks: (station_no, item_no, lot, qty, flag), each item's lots in issue order
    picks, shorts = [], []
    for item_no in sorted(items):
        it = items[item_no]
        pack = it["issue_pack"]
        wants = []
        for st in sorted(stations):
            if (st, item_no) not in counts:
                continue
            p = par[(st, item_no)]
            have = counts[(st, item_no)]
            if have >= p["par_qty"]:
                continue
            wants.append({"st": st, "have": have, "min": p["min_qty"], "par": p["par_qty"],
                          "drive": stations[st]["drive_min"],
                          "need": round_up(p["par_qty"] - have, pack)})

        lots = usable[item_no]
        give = share_out(sum(lot["qty"] for lot in lots) // pack * pack, wants, pack)
        for w in wants:
            left = give[w["st"]]
            for lot in lots:
                qty = min(left, lot["qty"])
                if qty > 0:
                    lot["qty"] -= qty
                    left -= qty
                    picks.append((w["st"], item_no, lot, qty,
                                  "CRIT" if w["have"] < w["min"] else ""))
            if give[w["st"]] < w["need"]:
                shorts.append((item_no, it["descr"], w["st"], w["have"], w["min"], w["par"],
                               w["need"], give[w["st"]], w["need"] - give[w["st"]]))

    units = sum(p[3] for p in picks)
    for st, item_no, lot, qty, flag in picks:
        conn.execute("INSERT INTO pick (run_date, station_no, item_no, qty, lot_no)"
                     " VALUES (?,?,?,?,?)", (d, st, item_no, qty, lot["lot_no"]))
        conn.execute("UPDATE lot SET qty = qty - ? WHERE item_no = ? AND lot_no = ?",
                     (qty, item_no, lot["lot_no"]))
    conn.execute("INSERT INTO run_log (run_date, run_at, version, pick_lines, units)"
                 " VALUES (?,?,?,?,?)",
                 (d, datetime.now().strftime("%Y-%m-%d %H:%M"), VERSION, len(picks), units))

    picks.sort(key=lambda p: (p[0], items[p[1]]["bin"], p[1], lot_order(p[2])))
    write_csv(files, "picklist_%s.csv" % d,
              ["station_no", "station_name", "bin", "item_no", "descr", "uom",
               "lot_no", "exp_date", "qty", "flag"],
              [(st, stations[st]["name"], items[i]["bin"], i, items[i]["descr"],
                items[i]["uom"], lot["lot_no"], lot["exp_date"], qty, flag)
               for st, i, lot, qty, flag in picks])
    write_csv(files, "shorts_%s.csv" % d,
              ["item_no", "descr", "station_no", "on_hand", "min_qty", "par_qty",
               "need", "issued", "short"], shorts)
    write_csv(files, "pull_%s.csv" % d,
              ["bin", "item_no", "descr", "lot_no", "exp_date", "days_left", "qty", "status"],
              [(all_items[i]["bin"], i, all_items[i]["descr"], lot["lot_no"], lot["exp_date"],
                lot["days_left"], lot["qty"],
                "EXPIRED" if lot["days_left"] < 0 else "SHORT DATED")
               for i in sorted(all_items, key=lambda i: (all_items[i]["bin"], i))
               for lot in held[i]])
    reorder = []
    for i in sorted(items):
        usable_qty = sum(lot["qty"] for lot in usable[i])
        if usable_qty <= items[i]["reorder_pt"]:
            reorder.append((i, items[i]["descr"], items[i]["uom"], usable_qty,
                            usable_qty + sum(lot["qty"] for lot in held[i]),
                            items[i]["reorder_pt"], items[i]["reorder_qty"]))
    write_csv(files, "reorder_%s.csv" % d,
              ["item_no", "descr", "uom", "usable_qty", "on_hand", "reorder_pt", "order_qty"],
              reorder)
    print("Done. %d pick lines, %d units." % (len(picks), units))


# ---------------------------------------------------------- onhand and trace

def cmd_onhand(args):
    conn = open_lot_db()
    sql = ("SELECT i.item_no, i.descr, i.uom, i.bin, s.qty_on_hand"
           " FROM items i JOIN stock s ON s.item_no = i.item_no")
    parms = ()
    if args.item_no:
        sql += " WHERE i.item_no = ?"
        parms = (args.item_no,)
    for r in conn.execute(sql + " ORDER BY i.item_no", parms).fetchall():
        print("%-6s %-44s %-3s %-6s %6d" % tuple(r))
        lots = conn.execute("SELECT * FROM lot WHERE item_no = ? AND qty > 0", (r["item_no"],))
        for lot in sorted(lots, key=lot_order):
            exp = "exp " + lot["exp_date"] if lot["exp_date"] else ""
            print("         lot %-20s %-14s %6d" % (lot["lot_no"], exp, lot["qty"]))


def cmd_trace(args):
    conn = open_lot_db()
    key = (args.item_no, args.lot_no)
    it = conn.execute("SELECT * FROM items WHERE item_no = ?", key[:1]).fetchone()
    if not it:
        stop("item %s not on file" % args.item_no)
    lot = conn.execute("SELECT * FROM lot WHERE item_no = ? AND lot_no = ?", key).fetchone()
    if not lot:
        known = [r["lot_no"] for r in conn.execute(
            "SELECT lot_no FROM lot WHERE item_no = ? ORDER BY lot_no", key[:1])]
        stop("item %s has no lot %s. Lots on file: %s"
             % (args.item_no, args.lot_no, ", ".join(known) or "none"))

    print("Item %s  %s" % (it["item_no"], it["descr"]))
    print("Lot  %s  %s" % (lot["lot_no"],
                           "exp " + lot["exp_date"] if lot["exp_date"] else "no expiration"))
    print("Received")
    start = conn.execute("SELECT * FROM lot_start WHERE item_no = ? AND lot_no = ?",
                         key).fetchone()
    if start:
        print("  already on the shelf at the starting lot count %15d %s" % (start["qty"], it["uom"]))
        print("    (from %s; receipts and issues" % start["source_file"])
        print("    before that count were not kept by lot, so no date or PO)")
    receipts = conn.execute("SELECT * FROM receipt WHERE item_no = ? AND lot_no = ?"
                            " ORDER BY rcv_date, id", key).fetchall()
    for r in receipts:
        print("  %s  %-35s %15d %s" % (r["rcv_date"], r["po_no"], r["qty"], it["uom"]))
    print("Issued")
    picks = conn.execute("SELECT p.*, s.name FROM pick p JOIN stations s"
                         " ON s.station_no = p.station_no WHERE item_no = ? AND lot_no = ?"
                         " ORDER BY run_date, p.station_no, id", key).fetchall()
    for p in picks:
        print("  %s  %2d %-32s %15d %s"
              % (p["run_date"], p["station_no"], p["name"], p["qty"], it["uom"]))
    print("  %-47s %15d %s" % ("total issued" if picks else "none",
                               sum(p["qty"] for p in picks), it["uom"]))
    print("%-49s %15d %s" % ("Left in central supply", lot["qty"], it["uom"]))


def main():
    ap = argparse.ArgumentParser(description="Central supply restock " + VERSION)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("receive", help="load a receipts file")
    p.add_argument("file")
    p.set_defaults(func=cmd_receive)
    p = sub.add_parser("run", help="nightly restock")
    p.add_argument("--date", default=date.today().isoformat())
    p.add_argument("--counts", required=True)
    p.set_defaults(func=cmd_run)
    p = sub.add_parser("onhand", help="list central supply stock by lot")
    p.add_argument("item_no", nargs="?")
    p.set_defaults(func=cmd_onhand)
    p = sub.add_parser("trace", help="show where a lot came from and where it went")
    p.add_argument("item_no")
    p.add_argument("lot_no")
    p.set_defaults(func=cmd_trace)
    args = ap.parse_args()
    try:
        args.func(args)
    except (OSError, sqlite3.Error) as e:
        stop("%s. Nothing was changed in %s." % (e, DB_FILE))


if __name__ == "__main__":
    main()
```

## shorts\_2026-03-10.csv

[Open the file](output/shorts_2026-03-10.csv) · CSV table, 4 KB

| item\_no | descr | station\_no | on\_hand | min\_qty | par\_qty | need | issued | short |
|---|---|---|---|---|---|---|---|---|
| 1010 | OPA airway kit, 6 sizes | 2 | 4 | 2 | 5 | 1 | 0 | 1 |
| 1010 | OPA airway kit, 6 sizes | 4 | 5 | 2 | 6 | 1 | 0 | 1 |
| 1010 | OPA airway kit, 6 sizes | 5 | 1 | 1 | 2 | 1 | 0 | 1 |
| 1010 | OPA airway kit, 6 sizes | 9 | 3 | 2 | 4 | 1 | 0 | 1 |
| 1010 | OPA airway kit, 6 sizes | 11 | 2 | 1 | 3 | 1 | 0 | 1 |
| 1010 | OPA airway kit, 6 sizes | 12 | 2 | 1 | 3 | 1 | 0 | 1 |
| 1031 | i-gel supraglottic size 4 | 2 | 4 | 2 | 5 | 1 | 0 | 1 |
| 2040 | Sodium chloride 0.9% 1000 mL bag | 1 | 32 | 18 | 46 | 14 | 4 | 10 |
| 2040 | Sodium chloride 0.9% 1000 mL bag | 2 | 20 | 12 | 30 | 10 | 4 | 6 |
| 2040 | Sodium chloride 0.9% 1000 mL bag | 3 | 15 | 10 | 24 | 10 | 4 | 6 |
| 2040 | Sodium chloride 0.9% 1000 mL bag | 4 | 25 | 14 | 34 | 10 | 2 | 8 |
| 2040 | Sodium chloride 0.9% 1000 mL bag | 5 | 10 | 5 | 12 | 2 | 0 | 2 |
| 2040 | Sodium chloride 0.9% 1000 mL bag | 6 | 7 | 5 | 12 | 6 | 4 | 2 |
| 2040 | Sodium chloride 0.9% 1000 mL bag | 8 | 7 | 5 | 12 | 6 | 4 | 2 |
| 2040 | Sodium chloride 0.9% 1000 mL bag | 9 | 14 | 10 | 24 | 10 | 6 | 4 |
| 2040 | Sodium chloride 0.9% 1000 mL bag | 11 | 8 | 7 | 18 | 10 | 8 | 2 |
| 2040 | Sodium chloride 0.9% 1000 mL bag | 12 | 11 | 7 | 18 | 8 | 4 | 4 |
| 3020 | Aspirin 81 mg chewable, btl 36 | 2 | 4 | 2 | 5 | 1 | 0 | 1 |
| 3020 | Aspirin 81 mg chewable, btl 36 | 4 | 4 | 2 | 6 | 2 | 1 | 1 |
| 3040 | Epinephrine 0.1 mg/mL 10 mL syringe | 1 | 9 | 9 | 23 | 14 | 3 | 11 |
| 3040 | Epinephrine 0.1 mg/mL 10 mL syringe | 2 | 8 | 6 | 15 | 7 | 0 | 7 |
| 3040 | Epinephrine 0.1 mg/mL 10 mL syringe | 3 | 2 | 5 | 12 | 10 | 5 | 5 |
| 3040 | Epinephrine 0.1 mg/mL 10 mL syringe | 4 | 4 | 7 | 17 | 13 | 5 | 8 |
| 3040 | Epinephrine 0.1 mg/mL 10 mL syringe | 5 | 2 | 2 | 6 | 4 | 2 | 2 |
| 3040 | Epinephrine 0.1 mg/mL 10 mL syringe | 6 | 0 | 2 | 6 | 6 | 4 | 2 |
| 3040 | Epinephrine 0.1 mg/mL 10 mL syringe | 8 | 1 | 2 | 6 | 5 | 3 | 2 |
| 3040 | Epinephrine 0.1 mg/mL 10 mL syringe | 9 | 6 | 5 | 12 | 6 | 1 | 5 |
| 3040 | Epinephrine 0.1 mg/mL 10 mL syringe | 11 | 1 | 4 | 9 | 8 | 4 | 4 |
| 3040 | Epinephrine 0.1 mg/mL 10 mL syringe | 12 | 2 | 4 | 9 | 7 | 3 | 4 |
| 3041 | Epinephrine 1 mg/mL 1 mL vial | 1 | 13 | 6 | 16 | 3 | 1 | 2 |
| 3041 | Epinephrine 1 mg/mL 1 mL vial | 2 | 9 | 4 | 10 | 1 | 0 | 1 |
| 3041 | Epinephrine 1 mg/mL 1 mL vial | 9 | 6 | 3 | 8 | 2 | 1 | 1 |
| 3041 | Epinephrine 1 mg/mL 1 mL vial | 12 | 5 | 2 | 6 | 1 | 0 | 1 |
| 3055 | Lidocaine 2% 100 mg/5 mL syringe | 1 | 7 | 3 | 8 | 1 | 0 | 1 |
| 3055 | Lidocaine 2% 100 mg/5 mL syringe | 12 | 2 | 1 | 3 | 1 | 0 | 1 |
| 3070 | Ondansetron 4 mg ODT | 1 | 0 | 16 | 40 | 40 | 0 | 40 |
| 3070 | Ondansetron 4 mg ODT | 2 | 0 | 10 | 25 | 25 | 10 | 15 |
| 3070 | Ondansetron 4 mg ODT | 3 | 4 | 8 | 20 | 20 | 5 | 15 |
| 3070 | Ondansetron 4 mg ODT | 4 | 0 | 12 | 30 | 30 | 10 | 20 |
| 3070 | Ondansetron 4 mg ODT | 5 | 4 | 4 | 10 | 10 | 0 | 10 |
| 3070 | Ondansetron 4 mg ODT | 6 | 3 | 4 | 10 | 10 | 5 | 5 |
| 3070 | Ondansetron 4 mg ODT | 8 | 0 | 4 | 10 | 10 | 5 | 5 |
| 3070 | Ondansetron 4 mg ODT | 9 | 0 | 8 | 20 | 20 | 10 | 10 |
| 3070 | Ondansetron 4 mg ODT | 11 | 0 | 6 | 15 | 15 | 10 | 5 |
| 3070 | Ondansetron 4 mg ODT | 12 | 2 | 6 | 15 | 15 | 5 | 10 |
| 4030 | Glucose test strips, vial 50 | 1 | 1 | 3 | 8 | 7 | 4 | 3 |
| 4030 | Glucose test strips, vial 50 | 2 | 2 | 2 | 5 | 3 | 1 | 2 |
| 4030 | Glucose test strips, vial 50 | 3 | 1 | 2 | 4 | 3 | 2 | 1 |
| 4030 | Glucose test strips, vial 50 | 4 | 5 | 2 | 6 | 1 | 0 | 1 |
| 4030 | Glucose test strips, vial 50 | 9 | 2 | 2 | 4 | 2 | 0 | 2 |
| 4030 | Glucose test strips, vial 50 | 11 | 0 | 1 | 3 | 3 | 2 | 1 |
| 4030 | Glucose test strips, vial 50 | 12 | 1 | 1 | 3 | 2 | 1 | 1 |
| 5035 | Hemostatic gauze, Z-fold | 1 | 0 | 3 | 8 | 8 | 3 | 5 |
| 5035 | Hemostatic gauze, Z-fold | 2 | 2 | 2 | 5 | 3 | 0 | 3 |
| 5035 | Hemostatic gauze, Z-fold | 3 | 2 | 2 | 4 | 2 | 0 | 2 |
| 5035 | Hemostatic gauze, Z-fold | 4 | 0 | 2 | 6 | 6 | 2 | 4 |
| 5035 | Hemostatic gauze, Z-fold | 5 | 0 | 1 | 2 | 2 | 1 | 1 |
| 5035 | Hemostatic gauze, Z-fold | 6 | 0 | 1 | 2 | 2 | 1 | 1 |
| 5035 | Hemostatic gauze, Z-fold | 8 | 0 | 1 | 2 | 2 | 1 | 1 |

… (13 more rows in the original file)

## supply.db

[Open the file](output/supply.db) · SQLite database, 548 KB

**Table: items** (85 rows)

| item\_no | descr | uom | category | bin | issue\_pack | dated | reorder\_pt | reorder\_qty | active |
|---|---|---|---|---|---|---|---|---|---|
| 1010 | OPA airway kit, 6 sizes | KT | AIR | A01 | 1 | Y | 15 | 20 | Y |
| 1015 | NPA airway kit w/ lube | KT | AIR | A01 | 1 | Y | 15 | 20 | Y |
| 1021 | ET tube 6.5 cuffed | EA | AIR | A02 | 1 | Y | 15 | 20 | Y |
| 1022 | ET tube 7.0 cuffed | EA | AIR | A02 | 1 | Y | 19 | 20 | Y |
| 1023 | ET tube 7.5 cuffed | EA | AIR | A02 | 1 | Y | 19 | 20 | Y |
| 1024 | ET tube 8.0 cuffed | EA | AIR | A02 | 1 | Y | 15 | 20 | Y |
| 1030 | i-gel supraglottic size 3 | EA | AIR | A03 | 1 | Y | 13 | 12 | Y |
| 1031 | i-gel supraglottic size 4 | EA | AIR | A03 | 1 | Y | 15 | 12 | Y |
| 1032 | i-gel supraglottic size 5 | EA | AIR | A03 | 1 | Y | 13 | 12 | Y |
| 1040 | Nasal cannula adult 7 ft | EA | AIR | A04 | 5 | Y | 95 | 250 | Y |
| 1041 | Nasal cannula w/ EtCO2 adult | EA | AIR | A04 | 5 | Y | 65 | 100 | Y |
| 1045 | Non-rebreather mask adult | EA | AIR | A05 | 5 | Y | 75 | 150 | Y |
| 1046 | Non-rebreather mask pediatric | EA | AIR | A05 | 1 | Y | 15 | 30 | Y |
| 1050 | Nebulizer w/ T-piece | EA | AIR | A05 | 5 | Y | 40 | 50 | Y |
| 1055 | BVM resuscitator adult | EA | AIR | A06 | 1 | Y | 15 | 24 | Y |

… (70 more rows in the original file)

**Table: stations** (12 rows)

| station\_no | name | drive\_min | active |
|---|---|---|---|
| 1 | Truxtun Ave (HQ) | 4 | Y |
| 2 | Oildale | 14 | Y |
| 3 | Rosedale | 17 | Y |
| 4 | East Niles | 12 | Y |
| 5 | Lamont | 22 | Y |
| 6 | Arvin | 29 | Y |
| 7 | Shafter | 27 | Y |
| 8 | Wasco | 37 | Y |
| 9 | Delano | 41 | Y |
| 10 | McFarland | 35 | N |
| 11 | Tehachapi | 52 | Y |
| 12 | Taft | 48 | Y |

**Table: par** (981 rows)

| station\_no | item\_no | min\_qty | par\_qty |
|---|---|---|---|
| 1 | 1010 | 3 | 8 |
| 1 | 1015 | 3 | 8 |
| 1 | 1021 | 3 | 8 |
| 1 | 1022 | 4 | 10 |
| 1 | 1023 | 4 | 10 |
| 1 | 1024 | 3 | 8 |
| 1 | 1030 | 2 | 6 |
| 1 | 1031 | 3 | 8 |
| 1 | 1032 | 2 | 6 |
| 1 | 1040 | 20 | 50 |
| 1 | 1041 | 12 | 30 |
| 1 | 1045 | 16 | 40 |
| 1 | 1046 | 4 | 10 |
| 1 | 1050 | 8 | 20 |
| 1 | 1055 | 3 | 8 |

… (966 more rows in the original file)

**Table: receipt** (243 rows)

| id | po\_no | item\_no | qty | rcv\_date | source\_file | lot\_no | exp\_date |
|---|---|---|---|---|---|---|---|
| 1 | PO-41181 | 6030 | 150 | 2026-02-12 | receipts\_2026-02-12.csv |   |   |
| 2 | PO-41182 | 1046 | 30 | 2026-02-16 | receipts\_2026-02-16.csv |   |   |
| 3 | PO-41184 | 2045 | 48 | 2026-02-16 | receipts\_2026-02-16.csv |   |   |
| 4 | PO-41186 | 7030 | 600 | 2026-02-16 | receipts\_2026-02-16.csv |   |   |
| 5 | PO-41188 | 7031 | 150 | 2026-02-16 | receipts\_2026-02-16.csv |   |   |
| 6 | PO-41190 | 2014 | 100 | 2026-02-16 | receipts\_2026-02-16.csv |   |   |
| 7 | PO-41193 | 2025 | 200 | 2026-02-16 | receipts\_2026-02-16.csv |   |   |
| 8 | PO-41195 | 2026 | 50 | 2026-02-16 | receipts\_2026-02-16.csv |   |   |
| 9 | PO-41198 | 2030 | 200 | 2026-02-16 | receipts\_2026-02-16.csv |   |   |
| 10 | PO-41199 | 3030 | 20 | 2026-02-16 | receipts\_2026-02-16.csv |   |   |
| 11 | PO-41201 | 5020 | 50 | 2026-02-16 | receipts\_2026-02-16.csv |   |   |
| 12 | PO-41204 | 1071 | 50 | 2026-02-16 | receipts\_2026-02-16.csv |   |   |
| 13 | PO-41205 | 2013 | 300 | 2026-02-16 | receipts\_2026-02-16.csv |   |   |
| 14 | PO-41209 | 3025 | 30 | 2026-02-16 | receipts\_2026-02-16.csv |   |   |
| 15 | PO-41210 | 3050 | 60 | 2026-02-16 | receipts\_2026-02-16.csv |   |   |

… (228 more rows in the original file)

**Table: pick** (7,921 rows)

| id | run\_date | station\_no | item\_no | qty | lot\_no |
|---|---|---|---|---|---|
| 1 | 2026-02-09 | 1 | 1010 | 1 |   |
| 2 | 2026-02-09 | 3 | 1010 | 1 |   |
| 3 | 2026-02-09 | 4 | 1010 | 1 |   |
| 4 | 2026-02-09 | 1 | 1015 | 1 |   |
| 5 | 2026-02-09 | 4 | 1015 | 1 |   |
| 6 | 2026-02-09 | 9 | 1015 | 1 |   |
| 7 | 2026-02-09 | 1 | 1021 | 2 |   |
| 8 | 2026-02-09 | 2 | 1021 | 2 |   |
| 9 | 2026-02-09 | 9 | 1021 | 1 |   |
| 10 | 2026-02-09 | 1 | 1022 | 2 |   |
| 11 | 2026-02-09 | 2 | 1022 | 1 |   |
| 12 | 2026-02-09 | 3 | 1022 | 1 |   |
| 13 | 2026-02-09 | 11 | 1022 | 1 |   |
| 14 | 2026-02-09 | 2 | 1023 | 2 |   |
| 15 | 2026-02-09 | 2 | 1024 | 1 |   |

… (7,906 more rows in the original file)

**Table: run\_log** (30 rows)

| run\_date | run\_at | version | pick\_lines | units |
|---|---|---|---|---|
| 2026-02-09 | 2026-02-09 20:29 | 2.4 | 390 | 1829 |
| 2026-02-10 | 2026-02-10 20:19 | 2.4 | 275 | 760 |
| 2026-02-11 | 2026-02-11 20:23 | 2.4 | 250 | 703 |
| 2026-02-12 | 2026-02-12 20:20 | 2.4 | 266 | 754 |
| 2026-02-13 | 2026-02-13 20:23 | 2.4 | 275 | 920 |
| 2026-02-14 | 2026-02-14 20:25 | 2.4 | 280 | 828 |
| 2026-02-15 | 2026-02-15 20:07 | 2.4 | 258 | 784 |
| 2026-02-16 | 2026-02-16 20:26 | 2.4 | 298 | 908 |
| 2026-02-17 | 2026-02-17 20:15 | 2.4 | 278 | 853 |
| 2026-02-18 | 2026-02-18 20:24 | 2.4 | 274 | 866 |
| 2026-02-19 | 2026-02-19 20:29 | 2.4 | 256 | 691 |
| 2026-02-20 | 2026-02-20 20:15 | 2.4 | 272 | 854 |
| 2026-02-21 | 2026-02-21 20:23 | 2.4 | 234 | 751 |
| 2026-02-22 | 2026-02-22 20:14 | 2.4 | 219 | 737 |
| 2026-02-23 | 2026-02-23 20:29 | 2.4 | 338 | 1064 |

… (15 more rows in the original file)

**Table: lot** (135 rows)

| item\_no | lot\_no | exp\_date | qty |
|---|---|---|---|
| 1015 | 72D2358399 | 2027-03-31 | 4 |
| 1021 | 74C2469429 | 2027-04-30 | 0 |
| 1021 | 73J2540309 | 2028-02-29 | 5 |
| 1022 | 71B2408860 | 2026-09-21 | 10 |
| 1023 | 71E2527742 | 2027-01-31 | 19 |
| 1024 | 72K2541512 | 2026-09-15 | 1 |
| 1024 | 74A2317153 | 2027-06-18 | 3 |
| 1030 | 71L2541942 | 2026-10-31 | 3 |
| 1030 | 202304 | 2027-08-25 | 6 |
| 1031 | 71A2546249 | 2027-04-30 | 0 |
| 1032 | 71G2543205 | 2026-11-30 | 7 |
| 1040 | 202428 | 2026-10-24 | 20 |
| 1040 | 74H2559374 | 2027-02-28 | 115 |
| 1041 | 202438 | 2026-07-14 | 0 |
| 1041 | 202451 | 2028-05-03 | 80 |

… (120 more rows in the original file)

**Table: lot\_start** (123 rows)

| item\_no | lot\_no | qty | source\_file |
|---|---|---|---|
| 1015 | 72D2358399 | 4 | Central\_Supply\_Lot\_Count\_2026-03-10.xlsx |
| 1021 | 74C2469429 | 1 | Central\_Supply\_Lot\_Count\_2026-03-10.xlsx |
| 1021 | 73J2540309 | 7 | Central\_Supply\_Lot\_Count\_2026-03-10.xlsx |
| 1022 | 71B2408860 | 12 | Central\_Supply\_Lot\_Count\_2026-03-10.xlsx |
| 1023 | 71E2527742 | 23 | Central\_Supply\_Lot\_Count\_2026-03-10.xlsx |
| 1024 | 72K2541512 | 3 | Central\_Supply\_Lot\_Count\_2026-03-10.xlsx |
| 1024 | 74A2317153 | 3 | Central\_Supply\_Lot\_Count\_2026-03-10.xlsx |
| 1030 | 71L2541942 | 4 | Central\_Supply\_Lot\_Count\_2026-03-10.xlsx |
| 1030 | 202304 | 6 | Central\_Supply\_Lot\_Count\_2026-03-10.xlsx |
| 1031 | 71A2546249 | 2 | Central\_Supply\_Lot\_Count\_2026-03-10.xlsx |
| 1032 | 71G2543205 | 8 | Central\_Supply\_Lot\_Count\_2026-03-10.xlsx |
| 1040 | 202428 | 25 | Central\_Supply\_Lot\_Count\_2026-03-10.xlsx |
| 1040 | 74H2559374 | 115 | Central\_Supply\_Lot\_Count\_2026-03-10.xlsx |
| 1041 | 202438 | 10 | Central\_Supply\_Lot\_Count\_2026-03-10.xlsx |
| 1041 | 202451 | 90 | Central\_Supply\_Lot\_Count\_2026-03-10.xlsx |

… (108 more rows in the original file)

**Table: shelf\_life** (8 rows)

| category | covers | min\_days |
|---|---|---|
| AIR | Airway and oxygen | 30 |
| IVS | IV supplies and fluids | 60 |
| MED | Medications | 90 |
| CAR | Cardiac | 30 |
| DIA | Diagnostics | 45 |
| WND | Wound care and immobilization | 30 |
| PPE | Protective equipment | 30 |
| CLN | Cleaning and linen | 0 |
