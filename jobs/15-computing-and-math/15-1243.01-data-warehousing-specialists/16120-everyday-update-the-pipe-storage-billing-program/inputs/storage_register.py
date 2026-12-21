#!/usr/bin/env python3
"""
storage_register.py - monthly storage charge register

Carpenters Bayou Tubular Services - Data & Reporting

Reads the nightly mart copy and writes, for one billing month:
    storage_register_YYYY-MM.xlsx   Register + Summary tabs, for Billing to review
    storage_upload_YYYY-MM.csv      invoice lines for the Sage import

Usage:
    python storage_register.py --month 2026-03 --db cbts_mart.db --out .

Storage is month-end tons on the ground x the customer's flat $/ton/month rate.

Change log
    2022-03-14  A. Huang     first version
    2023-01-09  A. Huang     repointed to the mart (was reading the yard system directly)
    2023-08-02  A. Huang     bill_storage flag, so house stock drops out
    2024-11-19  T. Santiago  upload: skip zero lines, Sage rejects them
    2025-06-03  T. Santiago  Summary by customer and yard instead of customer only
"""
import argparse
import calendar
import csv
import datetime as dt
import os
import sqlite3
from collections import OrderedDict
from decimal import Decimal, ROUND_HALF_UP

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

COMPANY = "Carpenters Bayou Tubular Services"

CHARGE_CODE = "STG100"
GL_ACCOUNT = "4100-10"

# Sage reads these by position. Do not reorder.
UPLOAD_COLUMNS = ["BATCH", "LINE", "CUSTNO", "INVDATE", "CHGCODE", "YARD",
                  "QTY", "UOM", "RATE", "AMOUNT", "GLACCT", "DESCR"]

REGISTER_SQL = """
SELECT c.customer_no,
       c.customer_name,
       y.yard_code,
       i.item_no,
       i.item_desc,
       f.joints,
       f.footage,
       f.net_tons,
       c.storage_rate
  FROM fact_month_end_inventory f
  JOIN dim_customer c ON c.customer_sk = f.customer_sk
  JOIN dim_yard     y ON y.yard_sk     = f.yard_sk
  JOIN dim_item     i ON i.item_sk     = f.item_sk
 WHERE f.month_end_date_key = ?
   AND c.bill_storage = 'Y'
 ORDER BY c.customer_no, y.yard_code, i.item_no
"""


def dec(value, places="0.001"):
    """DB floats to Decimal at a fixed number of places."""
    return Decimal(str(value)).quantize(Decimal(places), rounding=ROUND_HALF_UP)


def money(value):
    return value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def month_end(month):
    year, mon = (int(p) for p in month.split("-"))
    return dt.date(year, mon, calendar.monthrange(year, mon)[1])


def date_key(d):
    return d.year * 10000 + d.month * 100 + d.day


def get_register(conn, last_day):
    rows = []
    for r in conn.execute(REGISTER_SQL, (date_key(last_day),)):
        tons = dec(r["net_tons"])
        rate = dec(r["storage_rate"], "0.0001")
        rows.append({
            "customer_no": r["customer_no"],
            "customer_name": r["customer_name"],
            "yard": r["yard_code"],
            "item_no": r["item_no"],
            "item_desc": r["item_desc"],
            "joints": r["joints"],
            "footage": dec(r["footage"], "0.01"),
            "tons": tons,
            "rate": rate,
            "charge": money(tons * rate),
        })
    return rows


def summarize(rows):
    """Roll the register up to customer / yard."""
    out = OrderedDict()
    for r in rows:
        key = (r["customer_no"], r["yard"])
        if key not in out:
            out[key] = {
                "customer_no": r["customer_no"],
                "customer_name": r["customer_name"],
                "yard": r["yard"],
                "rate": r["rate"],
                "items": 0,
                "tons": Decimal("0"),
                "charge": Decimal("0"),
            }
        s = out[key]
        s["items"] += 1
        s["tons"] += r["tons"]
        s["charge"] += r["charge"]
    return list(out.values())


# ---------------------------------------------------------------- workbook

HEAD_FILL = PatternFill("solid", fgColor="1F3A4D")
HEAD_FONT = Font(name="Calibri", size=10, bold=True, color="FFFFFF")
BODY_FONT = Font(name="Calibri", size=10)
BOLD_FONT = Font(name="Calibri", size=10, bold=True)
TOP_LINE = Border(top=Side(style="thin"))


def write_sheet(ws, title, last_day, columns, rows, total_fields):
    """columns = [(heading, field, width, number format or None), ...]"""
    ws["A1"] = "%s - %s" % (COMPANY, title)
    ws["A1"].font = Font(name="Calibri", size=13, bold=True)
    ws["A2"] = "Billing month: %s" % last_day.strftime("%B %Y")
    ws["A2"].font = BODY_FONT

    head = 4
    for c, (label, _, width, _) in enumerate(columns, 1):
        cell = ws.cell(head, c, label)
        cell.fill = HEAD_FILL
        cell.font = HEAD_FONT
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        ws.column_dimensions[get_column_letter(c)].width = width

    r = head
    for row in rows:
        r += 1
        for c, (_, field, _, fmt) in enumerate(columns, 1):
            cell = ws.cell(r, c, row[field])
            cell.font = BODY_FONT
            if fmt:
                cell.number_format = fmt

    r += 1
    ws.cell(r, 1, "Total").font = BOLD_FONT
    for c, (_, field, _, fmt) in enumerate(columns, 1):
        cell = ws.cell(r, c)
        cell.border = TOP_LINE
        if field in total_fields:
            cell.value = sum((row[field] for row in rows), Decimal("0"))
            cell.font = BOLD_FONT
            cell.number_format = fmt

    ws.freeze_panes = ws.cell(head + 1, 1)
    ws.auto_filter.ref = "A%d:%s%d" % (head, get_column_letter(len(columns)), r - 1)
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_title_rows = "%d:%d" % (head, head)


def write_workbook(path, last_day, register, summary):
    wb = Workbook()
    wb.properties.creator = "CBTS Data & Reporting"

    ws = wb.active
    ws.title = "Register"
    write_sheet(ws, "Storage Charge Register", last_day, [
        ("Customer No", "customer_no", 11, None),
        ("Customer", "customer_name", 32, None),
        ("Yard", "yard", 7, None),
        ("Item No", "item_no", 22, None),
        ("Description", "item_desc", 38, None),
        ("Joints", "joints", 9, "#,##0"),
        ("Footage", "footage", 13, "#,##0.00"),
        ("Tons", "tons", 12, "#,##0.000"),
        ("Rate $/Ton/Mo", "rate", 10, "0.00"),
        ("Storage Charge", "charge", 13, "#,##0.00"),
    ], register, {"joints", "footage", "tons", "charge"})

    ws = wb.create_sheet("Summary")
    write_sheet(ws, "Storage Charge Summary", last_day, [
        ("Customer No", "customer_no", 11, None),
        ("Customer", "customer_name", 32, None),
        ("Yard", "yard", 7, None),
        ("Items", "items", 8, "#,##0"),
        ("Tons", "tons", 12, "#,##0.000"),
        ("Storage Charge", "charge", 13, "#,##0.00"),
    ], summary, {"items", "tons", "charge"})

    wb.save(path)


# ---------------------------------------------------------------- upload

def write_upload(path, last_day, summary):
    batch = "STG" + last_day.strftime("%Y%m")
    line = 0
    with open(path, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(UPLOAD_COLUMNS)
        for s in summary:
            if s["charge"] == 0:
                continue
            line += 1
            w.writerow([
                batch, line, s["customer_no"], last_day.strftime("%m/%d/%Y"),
                CHARGE_CODE, s["yard"],
                "%.3f" % s["tons"], "TON", "%.4f" % s["rate"], "%.2f" % s["charge"],
                GL_ACCOUNT,
                "STORAGE %s" % last_day.strftime("%b %Y").upper(),
            ])
    return line


def main():
    ap = argparse.ArgumentParser(description="Monthly storage charge register")
    ap.add_argument("--month", required=True, help="billing month, YYYY-MM")
    ap.add_argument("--db", default="cbts_mart.db", help="path to the mart copy")
    ap.add_argument("--out", default=".", help="output folder")
    args = ap.parse_args()

    last_day = month_end(args.month)
    conn = sqlite3.connect(args.db)
    conn.row_factory = sqlite3.Row

    register = get_register(conn, last_day)
    if not register:
        raise SystemExit("No month-end inventory for %s - has the snapshot been loaded?" % args.month)
    summary = summarize(register)

    xlsx = os.path.join(args.out, "storage_register_%s.xlsx" % args.month)
    upload = os.path.join(args.out, "storage_upload_%s.csv" % args.month)
    write_workbook(xlsx, last_day, register, summary)
    lines = write_upload(upload, last_day, summary)

    print("%s  %d register rows, %d upload lines, total $%s" % (
        args.month, len(register), lines,
        "{:,.2f}".format(sum(s["charge"] for s in summary))))


if __name__ == "__main__":
    main()
