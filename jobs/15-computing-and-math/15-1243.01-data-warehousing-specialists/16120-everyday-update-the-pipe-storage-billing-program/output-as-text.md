# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## storage\_register.py

[Open the file](output/storage_register.py) · Python code, 26 KB

```
#!/usr/bin/env python3
"""
storage_register.py - monthly storage charge register

Carpenters Bayou Tubular Services - Data & Reporting

Reads the nightly mart copy and the aged storage terms file and writes, for one
billing month:
    storage_register_YYYY-MM.xlsx   Register, Summary and Receipts tabs, for Billing to review
    storage_upload_YYYY-MM.csv      invoice lines for the Sage import

Usage:
    python storage_register.py --month 2026-04 --db cbts_mart.db --out . --terms storage_terms.csv

    --terms can be left off if storage_terms.csv is in the current folder. The run stops
    if the file is not found, so nobody gets billed flat by accident.

Flat customers: month-end tons on the ground x the customer's flat $/ton/month rate.

Aged customers (Schedule B, Rev. 2): a customer is aged when storage_terms.csv has a row
in force for the billing month. Everybody else is flat. Numbers like (2.3) in the
comments are Schedule B sections.

Change log
    2022-03-14  A. Huang     first version
    2023-01-09  A. Huang     repointed to the mart (was reading the yard system directly)
    2023-08-02  A. Huang     bill_storage flag, so house stock drops out
    2024-11-19  T. Santiago  upload: skip zero lines, Sage rejects them
    2025-06-03  T. Santiago  Summary by customer and yard instead of customer only
    2026-05-04               aged storage (Schedule B) off storage_terms.csv: tiers on
                             Register, top-up on Summary, Receipts tab, STG2xx upload
                             lines. Charge code details now read from dim_charge_code
"""
import argparse
import calendar
import csv
import datetime as dt
import os
import sqlite3
import sys
from collections import OrderedDict, defaultdict
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

COMPANY = "Carpenters Bayou Tubular Services"

# Description, unit of measure and GL account for these come from dim_charge_code.
FLAT_CODE = "STG100"
TIER_CODES = {1: "STG210", 2: "STG220", 3: "STG230"}
MINIMUM_CODE = "STG290"

TIERS = (0, 1, 2, 3)    # 0 is free

TERMS_COLUMNS = ["customer_no", "customer_name", "effective_from", "effective_to",
                 "free_days", "tier1_rate", "tier2_from_day", "tier2_rate",
                 "tier3_from_day", "tier3_rate", "yard_minimum"]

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

# Joined through to customer_no on purpose: customer_sk changes when a customer is
# renamed or re-rated, and the pipe has to carry across.
MOVEMENT_SQL = """
SELECT m.movement_sk,
       m.movement_date_key,
       m.movement_type,
       m.ticket_no,
       m.reference,
       m.net_tons,
       c.customer_no,
       y.yard_code,
       i.item_no,
       i.item_desc
  FROM fact_pipe_movement m
  JOIN dim_customer c ON c.customer_sk = m.customer_sk
  JOIN dim_yard     y ON y.yard_sk     = m.yard_sk
  JOIN dim_item     i ON i.item_sk     = m.item_sk
 WHERE m.void_flag <> 'Y'
   AND m.movement_date_key <= ?
 ORDER BY m.movement_date_key, m.movement_sk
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


def key_date(key):
    return dt.date(key // 10000, key // 100 % 100, key % 100)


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


# ---------------------------------------------------------------- aged terms

def terms_date(text, where):
    for fmt in ("%m/%d/%Y", "%m/%d/%y", "%Y-%m-%d"):
        try:
            return dt.datetime.strptime(text, fmt).date()
        except ValueError:
            pass
    raise SystemExit("%s: cannot read the date '%s'" % (where, text))


def terms_number(rec, column, where):
    try:
        value = Decimal(rec[column].replace("$", "").replace(",", ""))
        if value.is_finite() and value >= 0:
            return value
    except InvalidOperation:
        pass
    raise SystemExit("%s: %s is '%s', it has to be a number" % (where, column, rec[column]))


def load_terms(path, last_day):
    """Terms in force for the billing month, keyed by customer_no.

    Every row is checked on every run, in force or not, so a typing mistake stops the
    run instead of putting somebody on the wrong terms.
    """
    if not os.path.exists(path):
        raise SystemExit("Terms file not found: %s  (use --terms to say where it is)" % path)

    by_customer = defaultdict(list)
    with open(path, newline="", encoding="utf-8-sig") as fh:
        reader = csv.DictReader(fh)
        missing = [c for c in TERMS_COLUMNS if c not in (reader.fieldnames or [])]
        if missing:
            raise SystemExit("%s: missing column %s" % (path, ", ".join(missing)))
        for raw in reader:
            rec = {c: (raw[c] or "").strip() for c in TERMS_COLUMNS}
            if not any(rec.values()):
                continue
            where = "%s line %d, customer '%s'" % (path, reader.line_num, rec["customer_no"])
            start = terms_date(rec["effective_from"], where)
            end = terms_date(rec["effective_to"], where) if rec["effective_to"] else dt.date.max
            if start.day != 1:                                                  # (1.1)
                raise SystemExit("%s: effective_from has to be the first of a month" % where)
            if end < start or end != month_end(end.strftime("%Y-%m")):
                raise SystemExit("%s: effective_to has to be the last day of a month" % where)
            t = {
                "customer_no": rec["customer_no"],
                "customer_name": rec["customer_name"],
                "start": start,
                "end": end,
                "free_days": terms_number(rec, "free_days", where),
                "tier2_from": terms_number(rec, "tier2_from_day", where),
                "tier3_from": terms_number(rec, "tier3_from_day", where),
                "rates": {1: terms_number(rec, "tier1_rate", where),
                          2: terms_number(rec, "tier2_rate", where),
                          3: terms_number(rec, "tier3_rate", where)},
                "minimum": terms_number(rec, "yard_minimum", where),
            }
            if not t["free_days"] < t["tier2_from"] < t["tier3_from"]:
                raise SystemExit("%s: free days and tier start days are out of order" % where)
            if any(start <= o["end"] and o["start"] <= end for o in by_customer[t["customer_no"]]):
                raise SystemExit("%s: dates overlap another row for the same customer" % where)
            by_customer[t["customer_no"]].append(t)

    return {no: t for no, rows in by_customer.items() for t in rows
            if t["start"] <= last_day <= t["end"]}


def check_terms(conn, terms, last_day):
    """Match the aged customers to the mart and pick up the name in force at month end."""
    for no, t in terms.items():
        r = conn.execute("SELECT customer_name, bill_storage FROM dim_customer"
                         " WHERE customer_no = ? AND valid_from <= ?"
                         " ORDER BY valid_from DESC LIMIT 1",
                         (no, last_day.isoformat())).fetchone()
        if r is None:
            raise SystemExit("Terms file: customer '%s' (%s) is not in dim_customer"
                             % (no, t["customer_name"]))
        if r["bill_storage"] != "Y":
            raise SystemExit("Terms file: customer %s (%s) is set not to bill storage"
                             % (no, r["customer_name"]))
        if r["customer_name"].lower() != t["customer_name"].lower():
            print("CHECK  customer %s is '%s' in the terms file and '%s' in the mart"
                  % (no, t["customer_name"], r["customer_name"]), file=sys.stderr)
        t["customer_name"] = r["customer_name"]


# ---------------------------------------------------------------- aging
#
# A lot is what is left of one receipt at one yard: {"receipt": ..., "tons": ...}.
# lots[(customer_no, yard, item_no)] is the list of them, oldest receipt first.

def add_lot(lots, place, receipt, tons):
    for lot in lots[place]:
        if lot["receipt"] is receipt:
            lot["tons"] += tons
            return
    lots[place].append({"receipt": receipt, "tons": tons})
    lots[place].sort(key=lambda lot: (lot["receipt"]["date"], lot["receipt"]["sk"]))


def take_oldest(lots, place, tons, ticket):
    """Take tons off the oldest receipts first. Returns [(receipt, tons), ...]."""
    taken = []
    while tons > 0:
        if not lots[place]:
            raise SystemExit("Ticket %s takes out more than is on the ground for %s, short %s tons"
                             % (ticket, " / ".join(place), tons))
        lot = lots[place][0]
        part = min(tons, lot["tons"])
        lot["tons"] -= part
        tons -= part
        taken.append((lot["receipt"], part))
        if lot["tons"] == 0:
            lots[place].pop(0)
    return taken


def post_day(lots, moves):
    """Post one day's movements. Within a day: pipe in, then transfers, then pipe out."""
    def place(m):
        return (m["customer_no"], m["yard_code"], m["item_no"])

    transfers_in = {}
    for m in moves:
        tons = dec(m["net_tons"])
        if m["movement_type"] == "TRI":
            transfers_in[(m["ticket_no"], m["customer_no"], m["item_no"])] = m
        elif tons > 0:                                  # OPB, RCV, recount overage (2.5)
            add_lot(lots, place(m), {
                "sk": m["movement_sk"],
                "date": key_date(m["movement_date_key"]),
                "yard": m["yard_code"],
                "ticket_no": m["ticket_no"],
                "reference": m["reference"],
            }, tons)

    for m in moves:                                     # keeps its receipt date (2.4)
        if m["movement_type"] == "TRO":
            tri = transfers_in.pop((m["ticket_no"], m["customer_no"], m["item_no"]), None)
            if tri is None or dec(tri["net_tons"]) != -dec(m["net_tons"]):
                raise SystemExit("Transfer %s: the in and out halves do not match" % m["ticket_no"])
            for receipt, tons in take_oldest(lots, place(m), -dec(m["net_tons"]), m["ticket_no"]):
                add_lot(lots, place(tri), receipt, tons)
    if transfers_in:
        raise SystemExit("Transfer in with no transfer out: %s"
                         % ", ".join(k[0] for k in transfers_in))

    for m in moves:                                     # REL, recount shortage (2.3, 2.5)
        if m["movement_type"] != "TRO" and dec(m["net_tons"]) < 0:
            take_oldest(lots, place(m), -dec(m["net_tons"]), m["ticket_no"])


def tier_for(age, t):
    if age <= t["free_days"]:
        return 0
    if age < t["tier2_from"]:
        return 1
    if age < t["tier3_from"]:
        return 2
    return 3


def age_pipe(conn, terms, last_day):
    """Walk the aged customers' pipe from the first movement through month end.

    Returns
        places    {(customer_no, yard, item_no): item_desc} with pipe there in the month
        receipts  one row per receipt per place, with ton-days by tier
        lots      what is left at month end
    """
    by_day = defaultdict(list)
    desc = {}
    for m in conn.execute(MOVEMENT_SQL, (date_key(last_day),)):
        if m["customer_no"] in terms:
            by_day[key_date(m["movement_date_key"])].append(m)
            desc[m["item_no"]] = m["item_desc"]

    lots = defaultdict(list)
    first_day = last_day.replace(day=1)
    for day in sorted(d for d in by_day if d < first_day):
        post_day(lots, by_day[day])

    places = {p for p in lots if lots[p]}
    receipts = {}
    for n in range(last_day.day):
        day = first_day + dt.timedelta(days=n)
        post_day(lots, by_day.get(day, []))
        places.update((m["customer_no"], m["yard_code"], m["item_no"])
                      for m in by_day.get(day, []))
        for place in lots:                              # tons at close of the day (4.1)
            for lot in lots[place]:
                receipt = lot["receipt"]
                row = receipts.setdefault((place, receipt["sk"]), {
                    "customer_no": place[0],
                    "customer_name": terms[place[0]]["customer_name"],
                    "yard": place[1],
                    "item_no": place[2],
                    "item_desc": desc[place[2]],
                    "receipt_date": receipt["date"],
                    "receipt_yard": receipt["yard"],
                    "ticket_no": receipt["ticket_no"],
                    "reference": receipt["reference"],
                    "age": (last_day - receipt["date"]).days + 1,
                    "tons_left": Decimal("0"),
                    "days_0": Decimal("0"),
                    "days_1": Decimal("0"),
                    "days_2": Decimal("0"),
                    "days_3": Decimal("0"),
                })
                age = (day - receipt["date"]).days + 1  # day received is day 1 (2.1)
                row["days_%d" % tier_for(age, terms[place[0]])] += lot["tons"]
                if day == last_day:
                    row["tons_left"] = lot["tons"]

    rows = sorted(receipts.values(), key=lambda r: (
        r["customer_no"], r["yard"], r["item_no"], r["receipt_date"], r["ticket_no"]))
    return {p: desc[p[2]] for p in places}, rows, lots


def apply_terms(register, terms, places, receipts, lots, last_day):
    """Swap the flat charge for the tier charges on the aged customers' rows, and add
    rows for aged pipe that was here during the month and gone by month end."""
    rows = {(r["customer_no"], r["yard"], r["item_no"]): r for r in register}
    for place, item_desc in places.items():
        if place not in rows:
            rows[place] = {
                "customer_no": place[0],
                "customer_name": terms[place[0]]["customer_name"],
                "yard": place[1],
                "item_no": place[2],
                "item_desc": item_desc,
                "joints": 0,
                "footage": Decimal("0"),
                "tons": Decimal("0"),
            }

    ton_days = defaultdict(Decimal)
    for r in receipts:
        for tier in TIERS:
            ton_days[(r["customer_no"], r["yard"], r["item_no"]), tier] += r["days_%d" % tier]

    for place, r in rows.items():
        t = terms.get(place[0])
        r["basis"] = "Aged" if t else "Flat"
        if t is None:
            for tier in TIERS:
                r["days_%d" % tier] = r["amt_%d" % tier] = None
            continue
        left = sum((lot["tons"] for lot in lots.get(place, [])), Decimal("0"))
        if left != r["tons"]:
            raise SystemExit("%s: movements come to %s tons at month end, the month-end table has %s"
                             % (" / ".join(place), left, r["tons"]))
        r["rate"] = None                                # no single rate on aged pipe
        for tier in TIERS:
            days = ton_days[place, tier]
            r["days_%d" % tier] = days
            r["amt_%d" % tier] = (                      # rounded once, here (4.4)
                money(days * t["rates"][tier] / last_day.day) if tier else Decimal("0.00"))
        r["charge"] = sum(r["amt_%d" % tier] for tier in TIERS)
    return [rows[k] for k in sorted(rows)]


# ---------------------------------------------------------------- summary

def summarize(rows, terms):
    """Roll the register up to customer / yard and work out the yard minimum."""
    out = OrderedDict()
    for r in rows:
        key = (r["customer_no"], r["yard"])
        if key not in out:
            out[key] = {
                "customer_no": r["customer_no"],
                "customer_name": r["customer_name"],
                "yard": r["yard"],
                "basis": r["basis"],
                "rate": r["rate"],
                "items": 0,
                "tons": Decimal("0"),
                "charge": Decimal("0"),
                "topup": None,
            }
            for tier in TIERS:
                out[key]["days_%d" % tier] = out[key]["amt_%d" % tier] = Decimal("0")
        s = out[key]
        s["items"] += 1
        s["tons"] += r["tons"]
        s["charge"] += r["charge"]
        if r["basis"] == "Aged":
            for tier in TIERS:
                s["days_%d" % tier] += r["days_%d" % tier]
                s["amt_%d" % tier] += r["amt_%d" % tier]

    for s in out.values():
        if s["basis"] == "Aged":
            t = terms[s["customer_no"]]
            s["tier_rates"] = t["rates"]
            short = money(t["minimum"]) - s["charge"]   # nothing chargeable, no top-up (5.2)
            s["topup"] = short if s["charge"] > 0 and short > 0 else Decimal("0.00")
        s["total"] = s["charge"] + (s["topup"] or 0)
    return list(out.values())


# ---------------------------------------------------------------- workbook

HEAD_FILL = PatternFill("solid", fgColor="1F3A4D")
HEAD_FONT = Font(name="Calibri", size=10, bold=True, color="FFFFFF")
BODY_FONT = Font(name="Calibri", size=10)
BOLD_FONT = Font(name="Calibri", size=10, bold=True)
TOP_LINE = Border(top=Side(style="thin"))


def write_sheet(ws, title, last_day, columns, rows, total_fields, freeze_cols=0):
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
            if isinstance(row[field], dt.date):
                cell.alignment = Alignment(horizontal="center")

    r += 1
    ws.cell(r, 1, "Total").font = BOLD_FONT
    for c, (_, field, _, fmt) in enumerate(columns, 1):
        cell = ws.cell(r, c)
        cell.border = TOP_LINE
        if field in total_fields:
            cell.value = sum((row[field] or 0 for row in rows), Decimal("0"))
            cell.font = BOLD_FONT
            cell.number_format = fmt

    ws.freeze_panes = ws.cell(head + 1, 1 + freeze_cols)
    ws.auto_filter.ref = "A%d:%s%d" % (head, get_column_letter(len(columns)), max(r - 1, head))
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_title_rows = "%d:%d" % (head, head)


def write_workbook(path, last_day, register, summary, receipts):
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
        ("Free Ton-Days", "days_0", 13, "#,##0.000"),
        ("Free $", "amt_0", 8, "#,##0.00"),
        ("Tier 1 Ton-Days", "days_1", 13, "#,##0.000"),
        ("Tier 1 $", "amt_1", 11, "#,##0.00"),
        ("Tier 2 Ton-Days", "days_2", 13, "#,##0.000"),
        ("Tier 2 $", "amt_2", 11, "#,##0.00"),
        ("Tier 3 Ton-Days", "days_3", 13, "#,##0.000"),
        ("Tier 3 $", "amt_3", 11, "#,##0.00"),
    ], register, {"joints", "footage", "tons", "charge"}
        | {"days_%d" % t for t in TIERS} | {"amt_%d" % t for t in TIERS}, freeze_cols=4)

    ws = wb.create_sheet("Summary")
    write_sheet(ws, "Storage Charge Summary", last_day, [
        ("Customer No", "customer_no", 11, None),
        ("Customer", "customer_name", 32, None),
        ("Yard", "yard", 7, None),
        ("Flat / Aged", "basis", 9, None),
        ("Items", "items", 8, "#,##0"),
        ("Tons", "tons", 12, "#,##0.000"),
        ("Storage Charge", "charge", 13, "#,##0.00"),
        ("Minimum Top-Up", "topup", 16, "#,##0.00"),
        ("Total", "total", 13, "#,##0.00"),
    ], summary, {"items", "tons", "charge", "topup", "total"})

    ws = wb.create_sheet("Receipts")
    write_sheet(ws, "Receipts Behind Aged Storage Charges", last_day, [
        ("Customer No", "customer_no", 11, None),
        ("Customer", "customer_name", 32, None),
        ("Yard", "yard", 7, None),
        ("Item No", "item_no", 22, None),
        ("Description", "item_desc", 38, None),
        ("Receipt Date", "receipt_date", 12, "mm/dd/yyyy"),
        ("Received At Yard", "receipt_yard", 12, None),
        ("Receipt Ticket", "ticket_no", 12, None),
        ("Reference", "reference", 15, None),
        ("Age at Month End (Days)", "age", 12, "#,##0"),
        ("Tons Left at Month End", "tons_left", 13, "#,##0.000"),
        ("Free Ton-Days", "days_0", 13, "#,##0.000"),
        ("Tier 1 Ton-Days", "days_1", 13, "#,##0.000"),
        ("Tier 2 Ton-Days", "days_2", 13, "#,##0.000"),
        ("Tier 3 Ton-Days", "days_3", 13, "#,##0.000"),
    ], receipts, {"tons_left"} | {"days_%d" % t for t in TIERS}, freeze_cols=4)
    if not receipts:
        ws["A2"] = "%s - no customers on aged terms" % ws["A2"].value

    wb.save(path)


# ---------------------------------------------------------------- upload

def load_charge_codes(conn):
    return {r["charge_code"]: r for r in conn.execute(
        "SELECT charge_code, charge_desc, uom, gl_account FROM dim_charge_code")}


def upload_charges(s):
    """(charge code, qty, rate, amount) for one customer / yard, in charge code order."""
    if s["basis"] == "Flat":
        return [(FLAT_CODE, s["tons"], s["rate"], s["charge"])]
    out = [(TIER_CODES[tier], s["days_%d" % tier], s["tier_rates"][tier], s["amt_%d" % tier])
           for tier in sorted(TIER_CODES)]
    out.append((MINIMUM_CODE, Decimal("1"), s["topup"], s["topup"]))
    return out


def write_upload(path, last_day, summary, codes):
    batch = "STG" + last_day.strftime("%Y%m")
    line = 0
    with open(path, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(UPLOAD_COLUMNS)
        for s in summary:
            for code, qty, rate, amount in upload_charges(s):
                if amount == 0:
                    continue
                if code not in codes:
                    raise SystemExit("Charge code %s is not in dim_charge_code" % code)
                line += 1
                w.writerow([
                    batch, line, s["customer_no"], last_day.strftime("%m/%d/%Y"),
                    code, s["yard"],
                    "%.3f" % qty, codes[code]["uom"], "%.4f" % rate, "%.2f" % amount,
                    codes[code]["gl_account"],
                    ("%s %s" % (codes[code]["charge_desc"],
                                last_day.strftime("%b %Y").upper()))[:40],
                ])
    return line


def main():
    ap = argparse.ArgumentParser(description="Monthly storage charge register")
    ap.add_argument("--month", required=True, help="billing month, YYYY-MM")
    ap.add_argument("--db", default="cbts_mart.db", help="path to the mart copy")
    ap.add_argument("--out", default=".", help="output folder")
    ap.add_argument("--terms", default="storage_terms.csv",
                    help="aged storage terms file (default: storage_terms.csv in this folder)")
    args = ap.parse_args()

    last_day = month_end(args.month)
    terms = load_terms(args.terms, last_day)
    conn = sqlite3.connect(args.db)
    conn.row_factory = sqlite3.Row

    register = get_register(conn, last_day)
    if not register:
        raise SystemExit("No month-end inventory for %s - has the snapshot been loaded?" % args.month)
    check_terms(conn, terms, last_day)
    places, receipts, lots = age_pipe(conn, terms, last_day)
    register = apply_terms(register, terms, places, receipts, lots, last_day)
    summary = summarize(register, terms)

    xlsx = os.path.join(args.out, "storage_register_%s.xlsx" % args.month)
    upload = os.path.join(args.out, "storage_upload_%s.csv" % args.month)
    write_workbook(xlsx, last_day, register, summary, receipts)
    lines = write_upload(upload, last_day, summary, load_charge_codes(conn))

    print("%s  %d register rows, %d upload lines, total $%s" % (
        args.month, len(register), lines,
        "{:,.2f}".format(sum(s["total"] for s in summary))))
    print("         aged: %s" % (", ".join(sorted(terms)) or "nobody this month"))


if __name__ == "__main__":
    main()
```

## storage\_register\_2026-04.xlsx

[Open the file](output/storage_register_2026-04.xlsx) · Excel workbook, 29 KB

**Sheet: Register**

| Carpenters Bayou Tubular Services - Storage Charge Register |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Billing month: April 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Customer No | Customer | Yard | Item No | Description | Joints | Footage | Tons | Rate \$/Ton/Mo | Storage Charge | Free Ton-Days | Free \$ | Tier 1 Ton-Days | Tier 1 \$ | Tier 2 Ton-Days | Tier 2 \$ |
| 10112 | Palo Verde Draw Operating | 01 | C0512-2000-P110-BTC | 5-1/2" 20.00# P110 BTC R3 CASING | 146 | 6387.63 | 63.876 | 1.65 | 105.4 |   |   |   |   |   |   |
| 10112 | Palo Verde Draw Operating | 01 | C0700-2600-L80-LTC | 7" 26.00# L80 LTC R3 CASING | 407 | 17431.4 | 226.608 | 1.65 | 373.9 |   |   |   |   |   |   |
| 10112 | Palo Verde Draw Operating | 01 | C0958-3600-J55-LTC | 9-5/8" 36.00# J55 LTC R3 CASING | 59 | 2542.45 | 45.764 | 1.65 | 75.51 |   |   |   |   |   |   |
| 10112 | Palo Verde Draw Operating | 01 | C0958-4700-P110-BTC | 9-5/8" 47.00# P110 BTC R3 CASING | 107 | 4539.34 | 106.675 | 1.65 | 176.01 |   |   |   |   |   |   |
| 10112 | Palo Verde Draw Operating | 01 | T0278-0650-J55-EUE | 2-7/8" 6.50# J55 EUE R2 TUBING | 300 | 9417.33 | 30.606 | 1.65 | 50.5 |   |   |   |   |   |   |
| 10112 | Palo Verde Draw Operating | 02 | C0512-2000-P110-BTC | 5-1/2" 20.00# P110 BTC R3 CASING | 356 | 15829.1 | 158.292 | 1.65 | 261.18 |   |   |   |   |   |   |
| 10112 | Palo Verde Draw Operating | 02 | T0278-0650-J55-EUE | 2-7/8" 6.50# J55 EUE R2 TUBING | 327 | 10333.8 | 33.585 | 1.65 | 55.42 |   |   |   |   |   |   |
| 10118 | Tres Cruces Operating Co | 01 | C0412-1160-P110-LTC | 4-1/2" 11.60# P110 LTC R3 CASING | 650 | 28094.7 | 162.949 |   | 174.83 | 932.338 | 0 | 3617.1 | 174.83 | 0 | 0 |
| 10118 | Tres Cruces Operating Co | 01 | C0512-2000-P110-BTC | 5-1/2" 20.00# P110 BTC R3 CASING | 0 | 0 | 0 |   | 121.31 | 0 | 0 | 1287.2 | 62.21 | 864.848 | 59.1 |
| 10118 | Tres Cruces Operating Co | 01 | C0700-2900-P110-BTC | 7" 29.00# P110 BTC R3 CASING | 224 | 9647.14 | 139.884 |   | 433.64 | 0 | 0 | 0 | 0 | 0 | 0 |
| 10118 | Tres Cruces Operating Co | 01 | C0958-4000-J55-LTC | 9-5/8" 40.00# J55 LTC R3 CASING | 147 | 6358.62 | 127.172 |   | 0 | 1165.43 | 0 | 0 | 0 | 0 | 0 |
| 10118 | Tres Cruces Operating Co | 01 | T0312-0930-L80-EUE | 3-1/2" 9.30# L80 EUE R2 TUBING | 226 | 7050.25 | 32.784 |   | 88.36 | 0 | 0 | 1828.04 | 88.36 | 0 | 0 |
| 10118 | Tres Cruces Operating Co | 02 | T0278-0650-L80-EUE | 2-7/8" 6.50# L80 EUE R2 TUBING | 144 | 4537.95 | 14.749 |   | 30.96 | 0 | 0 | 640.49 | 30.96 | 0 | 0 |
| 10125 | Caprock Rim Resources | 01 | C0512-1700-P110-BTC | 5-1/2" 17.00# P110 BTC R3 CASING | 477 | 20909.7 | 177.732 | 1.6 | 284.37 |   |   |   |   |   |   |
| 10125 | Caprock Rim Resources | 01 | C0512-2300-P110-BTC | 5-1/2" 23.00# P110 BTC R3 CASING | 164 | 7157.33 | 82.309 | 1.6 | 131.69 |   |   |   |   |   |   |
| 10125 | Caprock Rim Resources | 01 | C0858-3200-J55-LTC | 8-5/8" 32.00# J55 LTC R3 CASING | 81 | 3472.72 | 55.564 | 1.6 | 88.9 |   |   |   |   |   |   |
| 10125 | Caprock Rim Resources | 01 | C0958-3600-J55-LTC | 9-5/8" 36.00# J55 LTC R3 CASING | 436 | 18696.1 | 336.53 | 1.6 | 538.45 |   |   |   |   |   |   |
| 10125 | Caprock Rim Resources | 01 | C1600-7500-J55-BTC | 16" 75.00# J55 BTC R3 CASING | 165 | 6793.35 | 254.751 | 1.6 | 407.6 |   |   |   |   |   |   |
| 10125 | Caprock Rim Resources | 02 | C0858-3200-J55-LTC | 8-5/8" 32.00# J55 LTC R3 CASING | 309 | 13147.6 | 210.361 | 1.6 | 336.58 |   |   |   |   |   |   |
| 10125 | Caprock Rim Resources | 02 | C0958-4000-J55-LTC | 9-5/8" 40.00# J55 LTC R3 CASING | 77 | 3317.45 | 66.349 | 1.6 | 106.16 |   |   |   |   |   |   |
| 10131 | Gulf Meridian Tubulars | 01 | C0412-1160-P110-LTC | 4-1/2" 11.60# P110 LTC R3 CASING | 212 | 9156.43 | 53.107 |   | 146.04 | 0 | 0 | 0 | 0 | 0 | 0 |
| 10131 | Gulf Meridian Tubulars | 01 | C0700-2900-P110-BTC | 7" 29.00# P110 BTC R3 CASING | 312 | 13443.6 | 194.932 |   | 463.21 | 0 | 0 | 1960.83 | 84.97 | 6133.63 | 378.24 |
| 10131 | Gulf Meridian Tubulars | 01 | C0958-4000-L80-BTC | 9-5/8" 40.00# L80 BTC R3 CASING | 0 | 0 | 0 |   | 5.56 | 513.312 | 0 | 128.328 | 5.56 | 0 | 0 |
| 10131 | Gulf Meridian Tubulars | 01 | T0278-0650-J55-EUE | 2-7/8" 6.50# J55 EUE R2 TUBING | 258 | 8126.1 | 26.408 |   | 48.85 | 0 | 0 | 0 | 0 | 792.24 | 48.85 |
| 10131 | Gulf Meridian Tubulars | 01 | T0312-0930-L80-EUE | 3-1/2" 9.30# L80 EUE R2 TUBING | 188 | 5845.75 | 27.182 |   | 0 | 815.46 | 0 | 0 | 0 | 0 | 0 |
| 10131 | Gulf Meridian Tubulars | 02 | C0412-1350-P110-BTC | 4-1/2" 13.50# P110 BTC R3 CASING | 740 | 32085.3 | 216.576 |   | 171.68 | 674.16 | 0 | 1151.94 | 49.92 | 1974.54 | 121.76 |
| 10131 | Gulf Meridian Tubulars | 02 | T0278-0650-J55-EUE | 2-7/8" 6.50# J55 EUE R2 TUBING | 424 | 13385.3 | 43.502 |   | 27.76 | 376.499 | 0 | 640.65 | 27.76 | 0 | 0 |
| 10131 | Gulf Meridian Tubulars | 03 | C0500-1800-P110-BTC | 5" 18.00# P110 BTC R3 CASING | 455 | 19779.9 | 178.019 |   | 0 | 3413.14 | 0 | 0 | 0 | 0 | 0 |
| 10140 | Lone Mesa Exploration | 02 | C0512-2000-L80-LTC | 5-1/2" 20.00# L80 LTC R3 CASING | 172 | 7484.79 | 74.848 | 1.75 | 130.98 |   |   |   |   |   |   |
| 10140 | Lone Mesa Exploration | 02 | C0512-2300-P110-BTC | 5-1/2" 23.00# P110 BTC R3 CASING | 415 | 18227 | 209.61 | 1.75 | 366.82 |   |   |   |   |   |   |
| 10140 | Lone Mesa Exploration | 02 | C0700-3200-P110-BTC | 7" 32.00# P110 BTC R3 CASING | 213 | 9073.33 | 145.173 | 1.75 | 254.05 |   |   |   |   |   |   |
| 10140 | Lone Mesa Exploration | 02 | C0758-2970-P110-BTC | 7-5/8" 29.70# P110 BTC R3 CASING | 384 | 16675 | 247.625 | 1.75 | 433.34 |   |   |   |   |   |   |
| 10140 | Lone Mesa Exploration | 02 | C0858-3200-J55-LTC | 8-5/8" 32.00# J55 LTC R3 CASING | 258 | 10964.1 | 175.425 | 1.75 | 306.99 |   |   |   |   |   |   |
| 10140 | Lone Mesa Exploration | 02 | C0958-4000-L80-BTC | 9-5/8" 40.00# L80 BTC R3 CASING | 59 | 2534.99 | 50.7 | 1.75 | 88.73 |   |   |   |   |   |   |
| 10147 | Westbank Pipe &amp; Supply | 01 | C0412-1160-P110-LTC | 4-1/2" 11.60# P110 LTC R3 CASING | 408 | 17593.6 | 102.043 | 1.5 | 153.06 |   |   |   |   |   |   |
| 10147 | Westbank Pipe &amp; Supply | 01 | C0500-1800-P110-BTC | 5" 18.00# P110 BTC R3 CASING | 299 | 13029.5 | 117.265 | 1.5 | 175.9 |   |   |   |   |   |   |
| 10147 | Westbank Pipe &amp; Supply | 01 | C0700-2900-P110-BTC | 7" 29.00# P110 BTC R3 CASING | 346 | 14853.1 | 215.371 | 1.5 | 323.06 |   |   |   |   |   |   |
| 10147 | Westbank Pipe &amp; Supply | 01 | C0758-2970-P110-BTC | 7-5/8" 29.70# P110 BTC R3 CASING | 60 | 2566.88 | 38.118 | 1.5 | 57.18 |   |   |   |   |   |   |
| 10147 | Westbank Pipe &amp; Supply | 01 | C0958-4000-J55-LTC | 9-5/8" 40.00# J55 LTC R3 CASING | 147 | 6379.27 | 127.585 | 1.5 | 191.38 |   |   |   |   |   |   |
| 10147 | Westbank Pipe &amp; Supply | 01 | C0958-4000-L80-BTC | 9-5/8" 40.00# L80 BTC R3 CASING | 263 | 11332.6 | 226.652 | 1.5 | 339.98 |   |   |   |   |   |   |
| 10147 | Westbank Pipe &amp; Supply | 01 | T0278-0650-J55-EUE | 2-7/8" 6.50# J55 EUE R2 TUBING | 239 | 7533.81 | 24.485 | 1.5 | 36.73 |   |   |   |   |   |   |
| 10147 | Westbank Pipe &amp; Supply | 03 | C0412-1160-P110-LTC | 4-1/2" 11.60# P110 LTC R3 CASING | 772 | 33350.1 | 193.431 | 1.5 | 290.15 |   |   |   |   |   |   |
| 10147 | Westbank Pipe &amp; Supply | 03 | C0958-4000-L80-BTC | 9-5/8" 40.00# L80 BTC R3 CASING | 231 | 9956.18 | 199.124 | 1.5 | 298.69 |   |   |   |   |   |   |
| 10153 | Sabine Crest Energy LLC | 01 | C0412-1510-P110-BTC | 4-1/2" 15.10# P110 BTC R3 CASING | 184 | 7894.29 | 59.602 |   | 0 | 1370.85 | 0 | 0 | 0 | 0 | 0 |
| 10153 | Sabine Crest Energy LLC | 01 | C0512-1700-P110-BTC | 5-1/2" 17.00# P110 BTC R3 CASING | 161 | 7064.15 | 60.045 |   | 91.87 | 0 | 0 | 1561.17 | 75.46 | 240.18 | 16.41 |
| 10153 | Sabine Crest Energy LLC | 01 | C0958-4000-J55-LTC | 9-5/8" 40.00# J55 LTC R3 CASING | 51 | 2211.58 | 44.232 |   | 137.12 | 0 | 0 | 0 | 0 | 0 | 0 |
| 10153 | Sabine Crest Energy LLC | 01 | C0958-4000-L80-BTC | 9-5/8" 40.00# L80 BTC R3 CASING | 247 | 10625.2 | 212.503 |   | 398.08 | 1240.71 | 0 | 2895 | 139.92 | 2920.69 | 199.58 |
| 10153 | Sabine Crest Energy LLC | 01 | C1338-6100-J55-BTC | 13-3/8" 61.00# J55 BTC R3 CASING | 54 | 2301.68 | 70.202 |   | 143.91 | 0 | 0 | 0 | 0 | 2106.06 | 143.91 |
| 10153 | Sabine Crest Energy LLC | 01 | C2000-9400-K55-BTC | 20" 94.00# K55 BTC R3 CASING | 205 | 8417.16 | 395.606 |   | 209.55 | 7532.65 | 0 | 4335.52 | 209.55 | 0 | 0 |
| 10153 | Sabine Crest Energy LLC | 01 | T0278-0650-L80-EUE | 2-7/8" 6.50# L80 EUE R2 TUBING | 557 | 17559.7 | 57.07 |   | 113.78 | 0 | 0 | 1147.92 | 55.48 | 0 | 0 |
| 10153 | Sabine Crest Energy LLC | 02 | C0512-1700-P110-BTC | 5-1/2" 17.00# P110 BTC R3 CASING | 528 | 23168.5 | 196.932 |   | 285.55 | 0 | 0 | 5907.96 | 285.55 | 0 | 0 |
| 10153 | Sabine Crest Energy LLC | 02 | C0958-4000-L80-BTC | 9-5/8" 40.00# L80 BTC R3 CASING | 192 | 8284.91 | 165.698 |   | 375.87 | 0 | 0 | 3363.99 | 162.59 | 1620.82 | 110.76 |
| 10153 | Sabine Crest Energy LLC | 02 | T0278-0650-L80-EUE | 2-7/8" 6.50# L80 EUE R2 TUBING | 285 | 8996.46 | 29.239 |   | 90.64 | 0 | 0 | 0 | 0 | 0 | 0 |
| 10160 | Nueces Ridge Oil &amp; Gas | 02 | C0412-1350-P110-BTC | 4-1/2" 13.50# P110 BTC R3 CASING | 572 | 24767.2 | 167.177 |   | 518.25 | 0 | 0 | 0 | 0 | 0 | 0 |
| 10160 | Nueces Ridge Oil &amp; Gas | 02 | C0512-2000-P110-BTC | 5-1/2" 20.00# P110 BTC R3 CASING | 339 | 14969.1 | 149.692 |   | 331.58 | 0 | 0 | 3991.65 | 199.58 | 1931.76 | 132 |
| 10160 | Nueces Ridge Oil &amp; Gas | 02 | C0700-2900-P110-BTC | 7" 29.00# P110 BTC R3 CASING | 139 | 5976.37 | 86.654 |   | 67.69 | 1621.62 | 0 | 1126.5 | 56.33 | 166.257 | 11.36 |
| 10160 | Nueces Ridge Oil &amp; Gas | 02 | C0758-2970-P110-BTC | 7-5/8" 29.70# P110 BTC R3 CASING | 0 | 0 | 0 |   | 1.27 | 770.916 | 0 | 25.459 | 1.27 | 0 | 0 |

… (60 more rows and more columns in the original file)

**Sheet: Summary**

| Carpenters Bayou Tubular Services - Storage Charge Summary |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Billing month: April 2026 |   |   |   |   |   |   |   |   |
| Customer No | Customer | Yard | Flat / Aged | Items | Tons | Storage Charge | Minimum Top-Up | Total |
| 10112 | Palo Verde Draw Operating | 01 | Flat | 5 | 473.529 | 781.32 |   | 781.32 |
| 10112 | Palo Verde Draw Operating | 02 | Flat | 2 | 191.877 | 316.6 |   | 316.6 |
| 10118 | Tres Cruces Operating Co | 01 | Aged | 5 | 462.789 | 818.14 | 0 | 818.14 |
| 10118 | Tres Cruces Operating Co | 02 | Aged | 1 | 14.749 | 30.96 | 219.04 | 250 |
| 10125 | Caprock Rim Resources | 01 | Flat | 5 | 906.886 | 1451.01 |   | 1451.01 |
| 10125 | Caprock Rim Resources | 02 | Flat | 2 | 276.71 | 442.74 |   | 442.74 |
| 10131 | Gulf Meridian Tubulars | 01 | Aged | 5 | 301.629 | 663.66 | 0 | 663.66 |
| 10131 | Gulf Meridian Tubulars | 02 | Aged | 2 | 260.078 | 199.44 | 50.56 | 250 |
| 10131 | Gulf Meridian Tubulars | 03 | Aged | 1 | 178.019 | 0 | 0 | 0 |
| 10140 | Lone Mesa Exploration | 02 | Flat | 6 | 903.381 | 1580.91 |   | 1580.91 |
| 10147 | Westbank Pipe &amp; Supply | 01 | Flat | 7 | 851.519 | 1277.29 |   | 1277.29 |
| 10147 | Westbank Pipe &amp; Supply | 03 | Flat | 2 | 392.555 | 588.84 |   | 588.84 |
| 10153 | Sabine Crest Energy LLC | 01 | Aged | 7 | 899.26 | 1094.31 | 0 | 1094.31 |
| 10153 | Sabine Crest Energy LLC | 02 | Aged | 3 | 391.869 | 752.06 | 0 | 752.06 |
| 10160 | Nueces Ridge Oil &amp; Gas | 02 | Aged | 5 | 705.381 | 1498.43 | 0 | 1498.43 |
| 10160 | Nueces Ridge Oil &amp; Gas | 03 | Aged | 2 | 289.346 | 361 | 0 | 361 |
| 10166 | Armistead OCTG Distributors | 01 | Aged | 6 | 661.91 | 1365.11 | 0 | 1365.11 |
| 10166 | Armistead OCTG Distributors | 02 | Aged | 3 | 187.488 | 457.43 | 0 | 457.43 |
| 10171 | Frio Bend Operating | 01 | Flat | 5 | 1273.65 | 2228.9 |   | 2228.9 |
| 10184 | Blackland Supply &amp; Rental | 02 | Flat | 9 | 1468.35 | 2275.93 |   | 2275.93 |
| 10184 | Blackland Supply &amp; Rental | 03 | Flat | 5 | 1454.57 | 2254.58 |   | 2254.58 |
| 10190 | Kestrel Tubular Trading | 01 | Flat | 6 | 1106.06 | 1659.1 |   | 1659.1 |
| 10190 | Kestrel Tubular Trading | 02 | Flat | 4 | 686.814 | 1030.22 |   | 1030.22 |
| 10197 | Pinto Creek Energy | 01 | Aged | 3 | 378.441 | 989.55 | 0 | 989.55 |
| 10197 | Pinto Creek Energy | 03 | Aged | 1 | 27.862 | 57.12 | 192.88 | 250 |
| 10203 | San Bernard Midstream | 03 | Aged | 3 | 526.592 | 481.41 | 0 | 481.41 |
| 10209 | Switchgrass Completions | 02 | Flat | 2 | 353.606 | 636.49 |   | 636.49 |
| 10215 | Cypress Fork Resources | 01 | Flat | 5 | 838.22 | 1383.06 |   | 1383.06 |
| 10215 | Cypress Fork Resources | 02 | Flat | 4 | 684.817 | 1129.95 |   | 1129.95 |
| Total |   |   |   | 116 | 17148 | 27805.6 | 462.48 | 28268 |

**Sheet: Receipts**

| Carpenters Bayou Tubular Services - Receipts Behind Aged Storage Charges |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Billing month: April 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Customer No | Customer | Yard | Item No | Description | Receipt Date | Received At Yard | Receipt Ticket | Reference | Age at Month End (Days) | Tons Left at Month End | Free Ton-Days | Tier 1 Ton-Days | Tier 2 Ton-Days | Tier 3 Ton-Days |
| 10118 | Tres Cruces Operating Co | 01 | C0412-1160-P110-LTC | 4-1/2" 11.60# P110 LTC R3 CASING | 2025-11-20 | 01 | RT-044061 | AFE 25-394 | 162 | 15.524 | 0 | 465.72 | 0 | 0 |
| 10118 | Tres Cruces Operating Co | 01 | C0412-1160-P110-LTC | 4-1/2" 11.60# P110 LTC R3 CASING | 2026-02-03 | 01 | RT-044217 | PO 4500509 | 87 | 105.046 | 0 | 3151.38 | 0 | 0 |
| 10118 | Tres Cruces Operating Co | 01 | C0412-1160-P110-LTC | 4-1/2" 11.60# P110 LTC R3 CASING | 2026-04-09 | 01 | RT-044392 | PO 4500426 | 22 | 42.379 | 932.338 | 0 | 0 | 0 |
| 10118 | Tres Cruces Operating Co | 01 | C0512-2000-P110-BTC | 5-1/2" 20.00# P110 BTC R3 CASING | 2025-04-22 | 01 | RT-043457 | PO 4500722 | 374 | 0 | 0 | 0 | 630.812 | 0 |
| 10118 | Tres Cruces Operating Co | 01 | C0512-2000-P110-BTC | 5-1/2" 20.00# P110 BTC R3 CASING | 2025-10-14 | 01 | RT-043961 | PO 4500897 | 199 | 0 | 0 | 1287.2 | 234.036 | 0 |
| 10118 | Tres Cruces Operating Co | 01 | C0700-2900-P110-BTC | 7" 29.00# P110 BTC R3 CASING | 2023-04-29 | 01 | RT-041495 | PO 4500370 | 1098 | 139.884 | 0 | 0 | 0 | 4196.52 |
| 10118 | Tres Cruces Operating Co | 01 | C0958-4000-J55-LTC | 9-5/8" 40.00# J55 LTC R3 CASING | 2026-03-24 | 01 | RT-044348 | AFE 25-321 | 38 | 0 | 783.918 | 0 | 0 | 0 |
| 10118 | Tres Cruces Operating Co | 01 | C0958-4000-J55-LTC | 9-5/8" 40.00# J55 LTC R3 CASING | 2026-04-28 | 01 | RT-044442 | AFE 26-466 | 3 | 127.172 | 381.516 | 0 | 0 | 0 |
| 10118 | Tres Cruces Operating Co | 01 | T0312-0930-L80-EUE | 3-1/2" 9.30# L80 EUE R2 TUBING | 2026-01-06 | 01 | RT-044157 | PO 4500347 | 115 | 0 | 0 | 455.56 | 0 | 0 |
| 10118 | Tres Cruces Operating Co | 01 | T0312-0930-L80-EUE | 3-1/2" 9.30# L80 EUE R2 TUBING | 2026-01-07 | 01 | RT-044162 | PO 4500873 | 114 | 32.784 | 0 | 1372.48 | 0 | 0 |
| 10118 | Tres Cruces Operating Co | 02 | T0278-0650-L80-EUE | 2-7/8" 6.50# L80 EUE R2 TUBING | 2025-11-18 | 02 | RT-044051 | AFE 24-366 | 164 | 14.749 | 0 | 640.49 | 0 | 0 |
| 10131 | Gulf Meridian Tubulars | 01 | C0412-1160-P110-LTC | 4-1/2" 11.60# P110 LTC R3 CASING | 2022-12-31 | 01 | OPENING | CUTOVER BAL | 1217 | 53.107 | 0 | 0 | 0 | 1593.21 |
| 10131 | Gulf Meridian Tubulars | 01 | C0700-2900-P110-BTC | 7" 29.00# P110 BTC R3 CASING | 2025-08-26 | 01 | RT-043815 | PO 58777 | 248 | 0 | 0 | 0 | 2161.93 | 0 |
| 10131 | Gulf Meridian Tubulars | 01 | C0700-2900-P110-BTC | 7" 29.00# P110 BTC R3 CASING | 2025-09-04 | 01 | RT-043860 | PO 49807 | 239 | 129.571 | 0 | 0 | 3971.71 | 0 |
| 10131 | Gulf Meridian Tubulars | 01 | C0700-2900-P110-BTC | 7" 29.00# P110 BTC R3 CASING | 2026-01-08 | 01 | RT-044167 | PO 44564 | 113 | 65.361 | 0 | 1960.83 | 0 | 0 |
| 10131 | Gulf Meridian Tubulars | 01 | C0958-4000-L80-BTC | 9-5/8" 40.00# L80 BTC R3 CASING | 2026-02-04 | 01 | RT-044234 | PO 42470 | 86 | 0 | 513.312 | 128.328 | 0 | 0 |
| 10131 | Gulf Meridian Tubulars | 01 | T0278-0650-J55-EUE | 2-7/8" 6.50# J55 EUE R2 TUBING | 2025-05-29 | 01 | RT-043572 | PO 51925 | 337 | 16.263 | 0 | 0 | 487.89 | 0 |
| 10131 | Gulf Meridian Tubulars | 01 | T0278-0650-J55-EUE | 2-7/8" 6.50# J55 EUE R2 TUBING | 2025-06-05 | 02 | RT-043602 | PO 72792 | 330 | 10.145 | 0 | 0 | 304.35 | 0 |
| 10131 | Gulf Meridian Tubulars | 01 | T0312-0930-L80-EUE | 3-1/2" 9.30# L80 EUE R2 TUBING | 2026-03-11 | 01 | RT-044322 | PO 58225 | 51 | 27.182 | 815.46 | 0 | 0 | 0 |
| 10131 | Gulf Meridian Tubulars | 02 | C0412-1350-P110-BTC | 4-1/2" 13.50# P110 BTC R3 CASING | 2025-10-14 | 02 | RT-043966 | PO 50823 | 199 | 103.923 | 0 | 1143.15 | 1974.54 | 0 |
| 10131 | Gulf Meridian Tubulars | 02 | C0412-1350-P110-BTC | 4-1/2" 13.50# P110 BTC R3 CASING | 2026-01-27 | 02 | TA-000984 | RECOUNT | 94 | 0.293 | 0 | 8.79 | 0 | 0 |
| 10131 | Gulf Meridian Tubulars | 02 | C0412-1350-P110-BTC | 4-1/2" 13.50# P110 BTC R3 CASING | 2026-04-25 | 02 | RT-044434 | PO 70002 | 6 | 112.36 | 674.16 | 0 | 0 | 0 |
| 10131 | Gulf Meridian Tubulars | 02 | T0278-0650-J55-EUE | 2-7/8" 6.50# J55 EUE R2 TUBING | 2025-11-11 | 02 | RT-044030 | PO 66068 | 171 | 21.355 | 0 | 640.65 | 0 | 0 |
| 10131 | Gulf Meridian Tubulars | 02 | T0278-0650-J55-EUE | 2-7/8" 6.50# J55 EUE R2 TUBING | 2026-04-14 | 02 | RT-044398 | PO 73117 | 17 | 22.147 | 376.499 | 0 | 0 | 0 |
| 10131 | Gulf Meridian Tubulars | 03 | C0500-1800-P110-BTC | 5" 18.00# P110 BTC R3 CASING | 2026-04-08 | 03 | RT-044386 | PO 45992 | 23 | 121.244 | 2788.61 | 0 | 0 | 0 |
| 10131 | Gulf Meridian Tubulars | 03 | C0500-1800-P110-BTC | 5" 18.00# P110 BTC R3 CASING | 2026-04-20 | 03 | RT-044414 | PO 53836 | 11 | 56.775 | 624.525 | 0 | 0 | 0 |
| 10153 | Sabine Crest Energy LLC | 01 | C0412-1510-P110-BTC | 4-1/2" 15.10# P110 BTC R3 CASING | 2026-04-08 | 01 | RT-044387 | PO 4500112 | 23 | 59.602 | 1370.85 | 0 | 0 | 0 |
| 10153 | Sabine Crest Energy LLC | 01 | C0512-1700-P110-BTC | 5-1/2" 17.00# P110 BTC R3 CASING | 2025-10-29 | 01 | RT-043995 | AFE 25-517 | 184 | 60.045 | 0 | 1561.17 | 240.18 | 0 |
| 10153 | Sabine Crest Energy LLC | 01 | C0958-4000-J55-LTC | 9-5/8" 40.00# J55 LTC R3 CASING | 2025-03-27 | 01 | RT-043383 | AFE 24-234 | 400 | 44.232 | 0 | 0 | 0 | 1326.96 |
| 10153 | Sabine Crest Energy LLC | 01 | C0958-4000-L80-BTC | 9-5/8" 40.00# L80 BTC R3 CASING | 2024-09-17 | 01 | RT-042870 | AFE 23-606 | 591 | 0 | 0 | 0 | 0 | 566.904 |
| 10153 | Sabine Crest Energy LLC | 01 | C0958-4000-L80-BTC | 9-5/8" 40.00# L80 BTC R3 CASING | 2025-08-12 | 01 | RT-043779 | AFE 24-261 | 262 | 74.646 | 0 | 0 | 2920.69 | 0 |
| 10153 | Sabine Crest Energy LLC | 01 | C0958-4000-L80-BTC | 9-5/8" 40.00# L80 BTC R3 CASING | 2026-03-11 | 01 | RT-044321 | AFE 26-236 | 51 | 137.857 | 1240.71 | 2895 | 0 | 0 |
| 10153 | Sabine Crest Energy LLC | 01 | C1338-6100-J55-BTC | 13-3/8" 61.00# J55 BTC R3 CASING | 2025-05-21 | 01 | RT-043546 | AFE 25-187 | 345 | 70.202 | 0 | 0 | 2106.06 | 0 |
| 10153 | Sabine Crest Energy LLC | 01 | C2000-9400-K55-BTC | 20" 94.00# K55 BTC R3 CASING | 2026-03-06 | 01 | RT-044307 | AFE 25-492 | 56 | 133.087 | 532.348 | 3460.26 | 0 | 0 |
| 10153 | Sabine Crest Energy LLC | 01 | C2000-9400-K55-BTC | 20" 94.00# K55 BTC R3 CASING | 2026-03-25 | 01 | RT-044354 | PO 4500532 | 37 | 102.124 | 2348.85 | 714.868 | 0 | 0 |
| 10153 | Sabine Crest Energy LLC | 01 | C2000-9400-K55-BTC | 20" 94.00# K55 BTC R3 CASING | 2026-03-31 | 01 | RT-044366 | AFE 25-723 | 31 | 160.395 | 4651.45 | 160.395 | 0 | 0 |
| 10153 | Sabine Crest Energy LLC | 01 | T0278-0650-L80-EUE | 2-7/8" 6.50# L80 EUE R2 TUBING | 2024-02-26 | 01 | RT-042283 | PO 4500624 | 795 | 18.806 | 0 | 0 | 0 | 564.18 |
| 10153 | Sabine Crest Energy LLC | 01 | T0278-0650-L80-EUE | 2-7/8" 6.50# L80 EUE R2 TUBING | 2025-11-21 | 01 | RT-044067 | AFE 25-802 | 161 | 38.264 | 0 | 1147.92 | 0 | 0 |
| 10153 | Sabine Crest Energy LLC | 02 | C0512-1700-P110-BTC | 5-1/2" 17.00# P110 BTC R3 CASING | 2026-01-23 | 02 | RT-044212 | PO 4500901 | 98 | 35.047 | 0 | 1051.41 | 0 | 0 |
| 10153 | Sabine Crest Energy LLC | 02 | C0512-1700-P110-BTC | 5-1/2" 17.00# P110 BTC R3 CASING | 2026-02-23 | 02 | RT-044272 | AFE 26-548 | 67 | 161.885 | 0 | 4856.55 | 0 | 0 |
| 10153 | Sabine Crest Energy LLC | 02 | C0958-4000-L80-BTC | 9-5/8" 40.00# L80 BTC R3 CASING | 2024-09-17 | 01 | RT-042870 | AFE 23-606 | 591 | 0 | 0 | 0 | 0 | 992.082 |
| 10153 | Sabine Crest Energy LLC | 02 | C0958-4000-L80-BTC | 9-5/8" 40.00# L80 BTC R3 CASING | 2025-08-12 | 01 | RT-043779 | AFE 24-261 | 262 | 53.565 | 0 | 0 | 1620.82 | 0 |
| 10153 | Sabine Crest Energy LLC | 02 | C0958-4000-L80-BTC | 9-5/8" 40.00# L80 BTC R3 CASING | 2025-11-05 | 02 | RT-044014 | AFE 25-788 | 177 | 112.133 | 0 | 3363.99 | 0 | 0 |
| 10153 | Sabine Crest Energy LLC | 02 | T0278-0650-L80-EUE | 2-7/8" 6.50# L80 EUE R2 TUBING | 2024-07-08 | 02 | RT-042663 | PO 4500820 | 662 | 29.239 | 0 | 0 | 0 | 877.17 |
| 10160 | Nueces Ridge Oil &amp; Gas | 02 | C0412-1350-P110-BTC | 4-1/2" 13.50# P110 BTC R3 CASING | 2024-07-18 | 02 | RT-042690 | AFE 23-645 | 652 | 72.436 | 0 | 0 | 0 | 2173.08 |
| 10160 | Nueces Ridge Oil &amp; Gas | 02 | C0412-1350-P110-BTC | 4-1/2" 13.50# P110 BTC R3 CASING | 2025-01-02 | 02 | RT-043140 | PO 4500737 | 484 | 94.741 | 0 | 0 | 0 | 2842.23 |
| 10160 | Nueces Ridge Oil &amp; Gas | 02 | C0512-2000-P110-BTC | 5-1/2" 20.00# P110 BTC R3 CASING | 2025-08-13 | 02 | RT-043783 | AFE 24-282 | 261 | 16.637 | 0 | 0 | 1931.76 | 0 |
| 10160 | Nueces Ridge Oil &amp; Gas | 02 | C0512-2000-P110-BTC | 5-1/2" 20.00# P110 BTC R3 CASING | 2025-11-28 | 02 | RT-044080 | PO 4500760 | 154 | 133.055 | 0 | 3991.65 | 0 | 0 |
| 10160 | Nueces Ridge Oil &amp; Gas | 02 | C0700-2900-P110-BTC | 7" 29.00# P110 BTC R3 CASING | 2025-09-02 | 02 | RT-043842 | AFE 24-747 | 241 | 0 | 0 | 0 | 166.257 | 0 |
| 10160 | Nueces Ridge Oil &amp; Gas | 02 | C0700-2900-P110-BTC | 7" 29.00# P110 BTC R3 CASING | 2026-03-04 | 02 | RT-044296 | AFE 25-669 | 58 | 86.654 | 1621.62 | 1126.5 | 0 | 0 |
| 10160 | Nueces Ridge Oil &amp; Gas | 02 | C0758-2970-P110-BTC | 7-5/8" 29.70# P110 BTC R3 CASING | 2025-12-03 | 02 | RT-044098 | AFE 24-825 | 149 | 0 | 0 | 25.459 | 0 | 0 |
| 10160 | Nueces Ridge Oil &amp; Gas | 02 | C0758-2970-P110-BTC | 7-5/8" 29.70# P110 BTC R3 CASING | 2026-03-12 | 02 | RT-044328 | AFE 25-111 | 50 | 0 | 770.916 | 0 | 0 | 0 |
| 10160 | Nueces Ridge Oil &amp; Gas | 02 | C0958-3600-J55-LTC | 9-5/8" 36.00# J55 LTC R3 CASING | 2024-07-25 | 02 | RT-042707 | AFE 24-661 | 645 | 79.283 | 0 | 0 | 0 | 2378.49 |
| 10160 | Nueces Ridge Oil &amp; Gas | 02 | C0958-3600-J55-LTC | 9-5/8" 36.00# J55 LTC R3 CASING | 2025-11-12 | 02 | RT-044035 | AFE 24-198 | 170 | 67.981 | 0 | 2039.43 | 0 | 0 |
| 10160 | Nueces Ridge Oil &amp; Gas | 02 | C0958-3600-J55-LTC | 9-5/8" 36.00# J55 LTC R3 CASING | 2026-01-14 | 02 | RT-044183 | PO 4500700 | 107 | 154.594 | 0 | 4637.82 | 0 | 0 |
| 10160 | Nueces Ridge Oil &amp; Gas | 03 | C0700-2600-L80-LTC | 7" 26.00# L80 LTC R3 CASING | 2026-01-07 | 03 | RT-044163 | AFE 26-440 | 114 | 80.169 | 0 | 2405.07 | 0 | 0 |
| 10160 | Nueces Ridge Oil &amp; Gas | 03 | C0700-2600-L80-LTC | 7" 26.00# L80 LTC R3 CASING | 2026-03-06 | 03 | RT-044304 | AFE 26-616 | 56 | 92.271 | 1753.15 | 1014.98 | 0 | 0 |

… (32 more rows in the original file)

## storage\_upload\_2026-04.csv

[Open the file](output/storage_upload_2026-04.csv) · CSV table, 5 KB

| BATCH | LINE | CUSTNO | INVDATE | CHGCODE | YARD | QTY | UOM | RATE | AMOUNT | GLACCT | DESCR |
|---|---|---|---|---|---|---|---|---|---|---|---|
| STG202604 | 1 | 10112 | 04/30/2026 | STG100 | 01 | 473.529 | TON | 1.6500 | 781.32 | 4100-10 | STORAGE APR 2026 |
| STG202604 | 2 | 10112 | 04/30/2026 | STG100 | 02 | 191.877 | TON | 1.6500 | 316.60 | 4100-10 | STORAGE APR 2026 |
| STG202604 | 3 | 10118 | 04/30/2026 | STG210 | 01 | 6732.340 | TDY | 1.4500 | 325.40 | 4100-20 | STORAGE AGED TIER 1 APR 2026 |
| STG202604 | 4 | 10118 | 04/30/2026 | STG220 | 01 | 864.848 | TDY | 2.0500 | 59.10 | 4100-20 | STORAGE AGED TIER 2 APR 2026 |
| STG202604 | 5 | 10118 | 04/30/2026 | STG230 | 01 | 4196.520 | TDY | 3.1000 | 433.64 | 4100-20 | STORAGE AGED TIER 3 APR 2026 |
| STG202604 | 6 | 10118 | 04/30/2026 | STG210 | 02 | 640.490 | TDY | 1.4500 | 30.96 | 4100-20 | STORAGE AGED TIER 1 APR 2026 |
| STG202604 | 7 | 10118 | 04/30/2026 | STG290 | 02 | 1.000 | EA | 219.0400 | 219.04 | 4100-30 | STORAGE YARD MINIMUM APR 2026 |
| STG202604 | 8 | 10125 | 04/30/2026 | STG100 | 01 | 906.886 | TON | 1.6000 | 1451.01 | 4100-10 | STORAGE APR 2026 |
| STG202604 | 9 | 10125 | 04/30/2026 | STG100 | 02 | 276.710 | TON | 1.6000 | 442.74 | 4100-10 | STORAGE APR 2026 |
| STG202604 | 10 | 10131 | 04/30/2026 | STG210 | 01 | 2089.158 | TDY | 1.3000 | 90.53 | 4100-20 | STORAGE AGED TIER 1 APR 2026 |
| STG202604 | 11 | 10131 | 04/30/2026 | STG220 | 01 | 6925.874 | TDY | 1.8500 | 427.09 | 4100-20 | STORAGE AGED TIER 2 APR 2026 |
| STG202604 | 12 | 10131 | 04/30/2026 | STG230 | 01 | 1593.210 | TDY | 2.7500 | 146.04 | 4100-20 | STORAGE AGED TIER 3 APR 2026 |
| STG202604 | 13 | 10131 | 04/30/2026 | STG210 | 02 | 1792.593 | TDY | 1.3000 | 77.68 | 4100-20 | STORAGE AGED TIER 1 APR 2026 |
| STG202604 | 14 | 10131 | 04/30/2026 | STG220 | 02 | 1974.537 | TDY | 1.8500 | 121.76 | 4100-20 | STORAGE AGED TIER 2 APR 2026 |
| STG202604 | 15 | 10131 | 04/30/2026 | STG290 | 02 | 1.000 | EA | 50.5600 | 50.56 | 4100-30 | STORAGE YARD MINIMUM APR 2026 |
| STG202604 | 16 | 10140 | 04/30/2026 | STG100 | 02 | 903.381 | TON | 1.7500 | 1580.91 | 4100-10 | STORAGE APR 2026 |
| STG202604 | 17 | 10147 | 04/30/2026 | STG100 | 01 | 851.519 | TON | 1.5000 | 1277.29 | 4100-10 | STORAGE APR 2026 |
| STG202604 | 18 | 10147 | 04/30/2026 | STG100 | 03 | 392.555 | TON | 1.5000 | 588.84 | 4100-10 | STORAGE APR 2026 |
| STG202604 | 19 | 10153 | 04/30/2026 | STG210 | 01 | 9939.612 | TDY | 1.4500 | 480.41 | 4100-20 | STORAGE AGED TIER 1 APR 2026 |
| STG202604 | 20 | 10153 | 04/30/2026 | STG220 | 01 | 5266.932 | TDY | 2.0500 | 359.90 | 4100-20 | STORAGE AGED TIER 2 APR 2026 |
| STG202604 | 21 | 10153 | 04/30/2026 | STG230 | 01 | 2458.044 | TDY | 3.1000 | 254.00 | 4100-20 | STORAGE AGED TIER 3 APR 2026 |
| STG202604 | 22 | 10153 | 04/30/2026 | STG210 | 02 | 9271.950 | TDY | 1.4500 | 448.14 | 4100-20 | STORAGE AGED TIER 1 APR 2026 |
| STG202604 | 23 | 10153 | 04/30/2026 | STG220 | 02 | 1620.816 | TDY | 2.0500 | 110.76 | 4100-20 | STORAGE AGED TIER 2 APR 2026 |
| STG202604 | 24 | 10153 | 04/30/2026 | STG230 | 02 | 1869.252 | TDY | 3.1000 | 193.16 | 4100-20 | STORAGE AGED TIER 3 APR 2026 |
| STG202604 | 25 | 10160 | 04/30/2026 | STG210 | 02 | 11820.861 | TDY | 1.5000 | 591.04 | 4100-20 | STORAGE AGED TIER 1 APR 2026 |
| STG202604 | 26 | 10160 | 04/30/2026 | STG220 | 02 | 2098.018 | TDY | 2.0500 | 143.36 | 4100-20 | STORAGE AGED TIER 2 APR 2026 |
| STG202604 | 27 | 10160 | 04/30/2026 | STG230 | 02 | 7393.800 | TDY | 3.1000 | 764.03 | 4100-20 | STORAGE AGED TIER 3 APR 2026 |
| STG202604 | 28 | 10160 | 04/30/2026 | STG210 | 03 | 6200.397 | TDY | 1.5000 | 310.02 | 4100-20 | STORAGE AGED TIER 1 APR 2026 |
| STG202604 | 29 | 10160 | 04/30/2026 | STG220 | 03 | 746.112 | TDY | 2.0500 | 50.98 | 4100-20 | STORAGE AGED TIER 2 APR 2026 |
| STG202604 | 30 | 10166 | 04/30/2026 | STG210 | 01 | 8008.321 | TDY | 1.3000 | 347.03 | 4100-20 | STORAGE AGED TIER 1 APR 2026 |
| STG202604 | 31 | 10166 | 04/30/2026 | STG220 | 01 | 3586.718 | TDY | 1.8500 | 221.18 | 4100-20 | STORAGE AGED TIER 2 APR 2026 |
| STG202604 | 32 | 10166 | 04/30/2026 | STG230 | 01 | 8693.424 | TDY | 2.7500 | 796.90 | 4100-20 | STORAGE AGED TIER 3 APR 2026 |
| STG202604 | 33 | 10166 | 04/30/2026 | STG210 | 02 | 1804.240 | TDY | 1.3000 | 78.18 | 4100-20 | STORAGE AGED TIER 1 APR 2026 |
| STG202604 | 34 | 10166 | 04/30/2026 | STG230 | 02 | 4137.300 | TDY | 2.7500 | 379.25 | 4100-20 | STORAGE AGED TIER 3 APR 2026 |
| STG202604 | 35 | 10171 | 04/30/2026 | STG100 | 01 | 1273.653 | TON | 1.7500 | 2228.90 | 4100-10 | STORAGE APR 2026 |
| STG202604 | 36 | 10184 | 04/30/2026 | STG100 | 02 | 1468.354 | TON | 1.5500 | 2275.93 | 4100-10 | STORAGE APR 2026 |
| STG202604 | 37 | 10184 | 04/30/2026 | STG100 | 03 | 1454.571 | TON | 1.5500 | 2254.58 | 4100-10 | STORAGE APR 2026 |
| STG202604 | 38 | 10190 | 04/30/2026 | STG100 | 01 | 1106.061 | TON | 1.5000 | 1659.10 | 4100-10 | STORAGE APR 2026 |
| STG202604 | 39 | 10190 | 04/30/2026 | STG100 | 02 | 686.814 | TON | 1.5000 | 1030.22 | 4100-10 | STORAGE APR 2026 |
| STG202604 | 40 | 10197 | 04/30/2026 | STG210 | 01 | 4422.376 | TDY | 1.4500 | 213.75 | 4100-20 | STORAGE AGED TIER 1 APR 2026 |
| STG202604 | 41 | 10197 | 04/30/2026 | STG220 | 01 | 11353.230 | TDY | 2.0500 | 775.80 | 4100-20 | STORAGE AGED TIER 2 APR 2026 |
| STG202604 | 42 | 10197 | 04/30/2026 | STG220 | 03 | 835.860 | TDY | 2.0500 | 57.12 | 4100-20 | STORAGE AGED TIER 2 APR 2026 |
| STG202604 | 43 | 10197 | 04/30/2026 | STG290 | 03 | 1.000 | EA | 192.8800 | 192.88 | 4100-30 | STORAGE YARD MINIMUM APR 2026 |
| STG202604 | 44 | 10203 | 04/30/2026 | STG210 | 03 | 8575.112 | TDY | 1.6000 | 457.34 | 4100-20 | STORAGE AGED TIER 1 APR 2026 |
| STG202604 | 45 | 10203 | 04/30/2026 | STG230 | 03 | 222.180 | TDY | 3.2500 | 24.07 | 4100-20 | STORAGE AGED TIER 3 APR 2026 |
| STG202604 | 46 | 10209 | 04/30/2026 | STG100 | 02 | 353.606 | TON | 1.8000 | 636.49 | 4100-10 | STORAGE APR 2026 |
| STG202604 | 47 | 10215 | 04/30/2026 | STG100 | 01 | 838.220 | TON | 1.6500 | 1383.06 | 4100-10 | STORAGE APR 2026 |
| STG202604 | 48 | 10215 | 04/30/2026 | STG100 | 02 | 684.817 | TON | 1.6500 | 1129.95 | 4100-10 | STORAGE APR 2026 |
