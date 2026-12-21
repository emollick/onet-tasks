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
