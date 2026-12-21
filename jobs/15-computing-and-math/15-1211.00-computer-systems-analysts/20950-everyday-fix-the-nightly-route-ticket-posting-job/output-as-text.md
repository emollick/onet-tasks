# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## linenbill.db

[Open the file](output/linenbill.db) · SQLite database, 424 KB

**Table: customers** (133 rows)

| customer\_id | name | address | city | zip | route | stop\_seq | delivery\_days | terms | active | opened\_on |
|---|---|---|---|---|---|---|---|---|---|---|
| 1042 | Pike &amp; Barrel Tavern | 191 2nd Ave N | Nashville | 37203 | 1 | 1 | MTWRF | NET 15 | 1 | 2020-09-25 |
| 1010 | Lantern Room Supper Club | 2054 Commerce St | Nashville | 37219 | 1 | 2 | MR | NET 30 | 1 | 2019-02-05 |
| 1035 | Cordell's Chop House | 1289 Commerce St | Nashville | 37219 | 1 | 3 | MR | NET 15 | 1 | 2016-12-28 |
| 1147 | The Tin Fiddle | 554 Broadway | Nashville | 37203 | 1 | 4 | TRF | NET 15 | 1 | 2014-11-26 |
| 1179 | Sable Oyster Bar | 2510 2nd Ave N | Nashville | 37201 | 1 | 5 | MWF | NET 30 | 1 | 2020-08-26 |
| 1135 | Dockside Catfish Co | 1519 4th Ave S | Nashville | 37203 | 1 | 6 | TRF | NET 15 | 1 | 2025-01-15 |
| 1139 | Second Verse Listening Room | 2495 Korean Veterans Blvd | Nashville | 37203 | 1 | 7 | MWF | COD | 1 | 2022-03-14 |
| 1037 | Brass Rail Grille | 2733 Korean Veterans Blvd | Nashville | 37201 | 1 | 8 | MTWRF | NET 15 | 1 | 2025-06-30 |
| 1171 | Honky Tonk Biscuit Co | 3043 3rd Ave S | Nashville | 37201 | 1 | 9 | MTWRF | NET 15 | 1 | 2018-11-23 |
| 1048 | Merchant Row Events | 2655 Korean Veterans Blvd | Nashville | 37219 | 1 | 10 | W | NET 30 | 1 | 2021-07-08 |
| 1005 | Riverfront Banquet Hall | 3793 3rd Ave S | Nashville | 37201 | 1 | 11 | TF | NET 30 | 1 | 2015-05-20 |
| 1199 | Copper Kettle Diner | 928 Demonbreun St | Nashville | 37201 | 1 | 12 | WF | COD | 1 | 2018-06-29 |
| 1015 | Osteria Vanni | 663 Korean Veterans Blvd | Nashville | 37201 | 1 | 13 | MWF | NET 30 | 1 | 2021-06-07 |
| 1059 | Redbird Rooftop | 694 3rd Ave S | Nashville | 37203 | 1 | 14 | MWF | NET 15 | 1 | 2022-03-14 |
| 1134 | Stockyard Annex | 1448 Broadway | Nashville | 37201 | 1 | 15 | TRF | NET 30 | 1 | 2019-06-12 |

… (118 more rows in the original file)

**Table: items** (29 rows)

| item\_code | description | list\_price | bundle\_qty |
|---|---|---|---|
| NAP-WHT | Napkin 20x20 white | 0.12 | 100 |
| NAP-BLK | Napkin 20x20 black | 0.14 | 100 |
| NAP-IVY | Napkin 20x20 ivory | 0.14 | 100 |
| TBL-52W | Tablecloth 52x52 white | 1.1 | 25 |
| TBL-85W | Tablecloth 85x85 white | 2.35 | 10 |
| TBL-85B | Tablecloth 85x85 black | 2.6 | 10 |
| TBL-120 | Tablecloth 120 rd white | 5.75 | 5 |
| APR-BIB | Apron bib black | 0.62 | 25 |
| APR-WST | Apron waist white | 0.38 | 50 |
| TWL-BAR | Bar towel ribbed | 0.16 | 100 |
| TWL-KIT | Kitchen towel herringbone | 0.19 | 100 |
| TWL-MFB | Microfiber towel blue | 0.21 | 50 |
| COT-CHF | Chef coat white | 1.45 | 10 |
| PNT-CHK | Cook pant check | 1.2 | 10 |
| MAT-35B | Floor mat 3x5 black | 3.4 | 1 |

… (14 more rows in the original file)

**Table: customer\_prices** (216 rows)

| customer\_id | item\_code | unit\_price |
|---|---|---|
| 1042 | APR-BIB | 0.57 |
| 1010 | TWL-MFB | 0.19 |
| 1179 | NAP-IVY | 0.12 |
| 1139 | NAP-IVY | 0.13 |
| 1139 | MAT-46B | 4.27 |
| 1139 | MOP-24 | 1.4 |
| 1037 | NAP-WHT | 0.11 |
| 1037 | TBL-85W | 2.16 |
| 1037 | TWL-MFB | 0.2 |
| 1171 | MAT-46B | 4.46 |
| 1048 | NAP-BLK | 0.12 |
| 1048 | TBL-85W | 2.12 |
| 1048 | APR-BIB | 0.56 |
| 1005 | NAP-WHT | 0.11 |
| 1005 | TBL-85W | 2.12 |

… (201 more rows in the original file)

**Table: tickets** (625 rows)

| ticket\_no | customer\_id | route | driver\_no | delivered\_at | service\_date | source | posted\_at | invoice\_no |
|---|---|---|---|---|---|---|---|---|
| 107616 | 1042 | 1 | 07 | 2026-05-29 05:20 | 2026-05-29 | HANDHELD | 2026-05-29 20:30:01 | 48234 |
| 107617 | 1147 | 1 | 07 | 2026-05-29 05:47 | 2026-05-29 | HANDHELD | 2026-05-29 20:30:01 | 48300 |
| 107618 | 1179 | 1 | 07 | 2026-05-29 06:12 | 2026-05-29 | HANDHELD | 2026-05-29 20:30:01 | 48323 |
| 107619 | 1135 | 1 | 07 | 2026-05-29 06:30 | 2026-05-29 | HANDHELD | 2026-05-29 20:30:01 | 48292 |
| 107620 | 1139 | 1 | 07 | 2026-05-29 06:48 | 2026-05-29 | HANDHELD | 2026-05-29 20:30:01 | 48294 |
| 107621 | 1037 | 1 | 07 | 2026-05-29 07:17 | 2026-05-29 | HANDHELD | 2026-05-29 20:30:01 | 48232 |
| 107622 | 1171 | 1 | 07 | 2026-05-29 07:30 | 2026-05-29 | HANDHELD | 2026-05-29 20:30:01 | 48317 |
| 107623 | 1005 | 1 | 07 | 2026-05-29 07:48 | 2026-05-29 | HANDHELD | 2026-05-29 20:30:01 | 48214 |
| 107624 | 1199 | 1 | 07 | 2026-05-29 08:16 | 2026-05-29 | HANDHELD | 2026-05-29 20:30:01 | 48335 |
| 107625 | 1015 | 1 | 07 | 2026-05-29 08:32 | 2026-05-29 | HANDHELD | 2026-05-29 20:30:02 | 48221 |
| 107626 | 1059 | 1 | 07 | 2026-05-29 08:51 | 2026-05-29 | HANDHELD | 2026-05-29 20:30:02 | 48244 |
| 107627 | 1134 | 1 | 07 | 2026-05-29 09:20 | 2026-05-29 | HANDHELD | 2026-05-29 20:30:02 | 48291 |
| 107628 | 1118 | 1 | 07 | 2026-05-29 09:41 | 2026-05-29 | HANDHELD | 2026-05-29 20:30:02 | 48280 |
| 107629 | 1032 | 1 | 07 | 2026-05-29 10:00 | 2026-05-29 | HANDHELD | 2026-05-29 20:30:02 | 48230 |
| 107630 | 1187 | 1 | 07 | 2026-05-29 10:21 | 2026-05-29 | HANDHELD | 2026-05-29 20:30:02 | 48327 |

… (610 more rows in the original file)

**Table: ticket\_lines** (2,264 rows)

| line\_id | ticket\_no | line\_no | item\_code | qty\_deliv | qty\_soil | unit\_price | ext\_amount | note | posted\_at |
|---|---|---|---|---|---|---|---|---|---|
| 418807 | 107616 | 1 | APR-BIB | 25 | 20 | 0.57 | 14.25 |   | 2026-05-29 20:30:01 |
| 418808 | 107616 | 2 | TWL-BAR | 200 | 0 | 0.16 | 32 |   | 2026-05-29 20:30:01 |
| 418809 | 107616 | 3 | COT-CHF | 10 | 7 | 1.45 | 14.5 |   | 2026-05-29 20:30:01 |
| 418810 | 107617 | 1 | NAP-BLK | 400 | 0 | 0.14 | 56 |   | 2026-05-29 20:30:01 |
| 418811 | 107617 | 2 | PNT-CHK | 10 | 0 | 1.2 | 12 | left at back dock | 2026-05-29 20:30:01 |
| 418812 | 107617 | 3 | MAT-46B | 6 | 6 | 4.85 | 29.1 |   | 2026-05-29 20:30:01 |
| 418813 | 107618 | 1 | NAP-IVY | 700 | 557 | 0.12 | 84 |   | 2026-05-29 20:30:01 |
| 418814 | 107618 | 2 | TBL-52W | 25 | 20 | 1.1 | 27.5 |   | 2026-05-29 20:30:01 |
| 418815 | 107618 | 3 | APR-BIB | 50 | 40 | 0.62 | 31 |   | 2026-05-29 20:30:01 |
| 418816 | 107618 | 4 | TWL-KIT | 300 | 273 | 0.19 | 57 |   | 2026-05-29 20:30:01 |
| 418817 | 107618 | 5 | TWL-MFB | 200 | 0 | 0.21 | 42 |   | 2026-05-29 20:30:01 |
| 418818 | 107619 | 1 | NAP-BLK | 300 | 283 | 0.14 | 42 |   | 2026-05-29 20:30:01 |
| 418819 | 107619 | 2 | TWL-MFB | 100 | 100 | 0.21 | 21 |   | 2026-05-29 20:30:01 |
| 418820 | 107620 | 1 | NAP-IVY | 300 | 256 | 0.13 | 39 |   | 2026-05-29 20:30:01 |
| 418821 | 107620 | 2 | TBL-85W | 20 | 17 | 2.35 | 47 |   | 2026-05-29 20:30:01 |

… (2,249 more rows in the original file)

**Table: customer\_stock** (473 rows)

| customer\_id | item\_code | count\_qty | qty\_out | updated\_at |
|---|---|---|---|---|
| 1042 | NAP-WHT | 809 | 1303 | 2026-06-11 12:00:00 |
| 1042 | APR-BIB | 63 | 64 | 2026-06-11 12:00:00 |
| 1042 | TWL-BAR | 759 | 1699 | 2026-06-11 12:00:00 |
| 1042 | COT-CHF | 27 | 31 | 2026-06-11 12:00:00 |
| 1010 | NAP-BLK | 494 | 831 | 2026-06-11 12:00:00 |
| 1010 | APR-BIB | 147 | 157 | 2026-06-04 20:30:01 |
| 1010 | APR-WST | 125 | 153 | 2026-06-11 12:00:00 |
| 1010 | TWL-MFB | 958 | 994 | 2026-06-11 12:00:00 |
| 1010 | MAT-46B | 12 | 12 | 2026-06-11 12:00:00 |
| 1035 | NAP-IVY | 504 | 579 | 2026-06-11 12:00:00 |
| 1035 | COT-CHF | 55 | 60 | 2026-06-11 12:00:00 |
| 1035 | MAT-35B | 12 | 12 | 2026-06-11 12:00:00 |
| 1147 | NAP-BLK | 990 | 1627 | 2026-06-11 12:00:00 |
| 1147 | PNT-CHK | 27 | 38 | 2026-06-04 20:30:01 |
| 1147 | MAT-46B | 16 | 16 | 2026-06-11 12:00:00 |

… (458 more rows in the original file)

**Table: invoices** (130 rows)

| invoice\_no | customer\_id | invoice\_date | period\_start | period\_end | rental\_total | created\_by |
|---|---|---|---|---|---|---|
| 48212 | 1001 | 2026-06-05 | 2026-05-29 | 2026-06-04 | 324.5 | charrison |
| 48213 | 1004 | 2026-06-05 | 2026-05-29 | 2026-06-04 | 136 | charrison |
| 48214 | 1005 | 2026-06-05 | 2026-05-29 | 2026-06-04 | 1091.8 | charrison |
| 48215 | 1006 | 2026-06-05 | 2026-05-29 | 2026-06-04 | 692.5 | charrison |
| 48216 | 1009 | 2026-06-05 | 2026-05-29 | 2026-06-04 | 382.5 | charrison |
| 48217 | 1010 | 2026-06-05 | 2026-05-29 | 2026-06-04 | 318.65 | charrison |
| 48218 | 1011 | 2026-06-05 | 2026-05-29 | 2026-06-04 | 150 | charrison |
| 48219 | 1012 | 2026-06-05 | 2026-05-29 | 2026-06-04 | 320.5 | charrison |
| 48220 | 1013 | 2026-06-05 | 2026-05-29 | 2026-06-04 | 149 | charrison |
| 48221 | 1015 | 2026-06-05 | 2026-05-29 | 2026-06-04 | 569.7 | charrison |
| 48222 | 1017 | 2026-06-05 | 2026-05-29 | 2026-06-04 | 250 | charrison |
| 48223 | 1018 | 2026-06-05 | 2026-05-29 | 2026-06-04 | 604 | charrison |
| 48224 | 1020 | 2026-06-05 | 2026-05-29 | 2026-06-04 | 115.4 | charrison |
| 48225 | 1022 | 2026-06-05 | 2026-05-29 | 2026-06-04 | 199.8 | charrison |
| 48226 | 1023 | 2026-06-05 | 2026-05-29 | 2026-06-04 | 173.4 | charrison |

… (115 more rows in the original file)

**Table: post\_runs** (15 rows)

| run\_id | file\_name | started\_at | finished\_at | status | lines\_posted | lines\_skipped |
|---|---|---|---|---|---|---|
| 1319 | ROUTES\_20260529.csv | 2026-05-29 20:30:01 | 2026-05-29 20:30:04 | OK | 325 | 0 |
| 1320 | ROUTES\_20260601.csv | 2026-06-01 20:30:01 | 2026-06-01 20:30:03 | OK | 246 | 0 |
| 1321 | ROUTES\_20260602.csv | 2026-06-02 20:30:01 | 2026-06-02 20:30:02 | OK | 233 | 0 |
| 1322 | ROUTES\_20260603.csv | 2026-06-03 20:30:01 | 2026-06-03 20:30:02 | OK | 211 | 0 |
| 1323 | ROUTES\_20260604.csv | 2026-06-04 20:30:01 | 2026-06-04 20:30:03 | OK | 218 | 0 |
| 1324 | ROUTES\_20260605.csv | 2026-06-05 20:30:01 | 2026-06-05 20:30:04 | OK | 328 | 0 |
| 1325 | ROUTES\_20260608.csv | 2026-06-08 20:30:01 | 2026-06-08 20:30:02 | FAILED |   |   |
| 1326 | ROUTES\_20260608.csv | 2026-06-09 07:48:12 | 2026-06-09 07:48:13 | FAILED |   |   |
| 1327 | ROUTES\_20260608.csv | 2026-06-09 07:55:40 | 2026-06-09 07:55:40 | FAILED |   |   |
| 1328 | ROUTES\_20260609.csv | 2026-06-09 20:30:01 | 2026-06-09 20:30:01 | FAILED |   |   |
| 1329 | ROUTES\_20260609.csv | 2026-06-10 07:41:33 | 2026-06-10 07:41:34 | FAILED |   |   |
| 1330 | ROUTES\_20260610.csv | 2026-06-10 20:30:01 | 2026-06-10 20:30:01 | FAILED |   |   |
| 1331 | ROUTES\_20260608.csv | 2026-06-11 12:00:00 | 2026-06-11 12:00:00 | OK | 153 | 0 |
| 1332 | ROUTES\_20260609.csv | 2026-06-11 12:00:00 | 2026-06-11 12:00:00 | OK | 170 | 0 |
| 1333 | ROUTES\_20260610.csv | 2026-06-11 12:00:00 | 2026-06-11 12:00:00 | OK | 213 | 0 |

**Table: settings** (6 rows)

| key | value |
|---|---|
| company\_name | Mill Creek Linen Service |
| last\_count\_date | 2026-05-28 |
| history\_db | linenbill\_hist.db |
| history\_through | 2026-05-28 |
| billing\_week\_start | FRI |
| next\_invoice\_run | 2026-06-12 |

## route\_post.py

[Open the file](output/route_post.py) · Python code, 11 KB

```
#!/usr/bin/env python3
"""
route_post.py - nightly post of handheld route tickets into LinenBill

Cron on lbserver (Ubuntu 22.04, Python 3.10, standard library only, box is on
Central time):

    30 20 * * 1-5  lbsvc  /usr/bin/python3 /srv/linenbill/route_post.py

The RouteTap dock server drops one file a night in the inbox, ROUTES_YYYYMMDD.csv,
about 8:20 once the hotel truck is back. The "Post Routes" button on the LinenBill
admin page runs this same script with --date.

File layout (one row per ticket line, sorted by route / ticket / line). Each row is
in the format of the app version on the handheld that wrote it, so one file can have
both. Where they differ it is 5.8 first, then 6.0:
    REC           D = detail, T = trailer (last row)
    ROUTE         1-7
    TICKET        ticket number, unique
    LINE          line number on the ticket
    ACCT          customer number / padded with leading zeros to 8
    ITEM          item code
    DELIV         clean pieces delivered (this is what we bill), 0 / empty if none
    SOIL          soiled pieces picked up, 0 / empty if none
    DELIVERED_AT  MM/DD/YYYY HH:MM local / YYYY-MM-DDTHH:MM:SSZ, which is UTC
    DRIVER        driver number
    STATUS        C = complete, V = voided on the handheld
    NOTE          free text
    APP_VER       app version (column not there before Dock Server 6.0, not used here)
Trailer carries route / ticket / line counts and DELIV / SOIL piece totals in the
matching columns. Voided tickets are not in the trailer counts.

A file posts completely or not at all. If anything goes wrong nothing is kept, the
file stays in the inbox, and it can be run again once the cause is fixed. Running a
file again never posts a line twice, and never touches a ticket that was keyed by
hand or is already on an invoice.

Exit code: 0 = posted, or was already posted    1 = failed, see the log
           2 = no file in the inbox for that date

History
    2021-03-15 sburton  first version, replaces keying from paper
    2021-09-02 sburton  skip voids
    2023-02-20 sburton  customer_stock kept up to date here instead of the weekly job
    2024-07-11 sburton  --date option so billing can run a missed night
    2026-06-11          RouteTap 6.0 row format (UTC times, padded ACCT, empty
                        quantities); one transaction per file; safe to run twice;
                        file checked against its trailer before posting
"""
import argparse
import csv
import logging
import shutil
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

BASE = Path("/srv/linenbill")
LOCAL_TZ = ZoneInfo("America/Chicago")

log = logging.getLogger("route_post")


def get_args():
    p = argparse.ArgumentParser(description="Post a day's route tickets to LinenBill")
    p.add_argument("--date", help="route date YYYY-MM-DD (default today)")
    p.add_argument("--db", default=str(BASE / "linenbill.db"))
    p.add_argument("--inbox", default=str(BASE / "inbox"))
    p.add_argument("--archive", default=str(BASE / "archive"))
    p.add_argument("--log", default=str(BASE / "log" / "route_post.log"))
    return p.parse_args()


def now():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def get_price(db, customer_id, item_code):
    """Customer's agreed price if there is one, otherwise list."""
    row = db.execute(
        "SELECT unit_price FROM customer_prices WHERE customer_id = ? AND item_code = ?",
        (customer_id, item_code)).fetchone()
    if row is None:
        row = db.execute("SELECT list_price FROM items WHERE item_code = ?",
                         (item_code,)).fetchone()
    return row[0] if row else None


def local_time(text):
    """DELIVERED_AT as local time. 6.0 handhelds send UTC, 5.8 send local."""
    if text.endswith("Z"):
        utc = datetime.strptime(text, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
        return utc.astimezone(LOCAL_TZ)
    return datetime.strptime(text, "%m/%d/%Y %H:%M")


def pieces(text):
    """DELIV / SOIL as a number. 6.0 handhelds leave it empty for none."""
    return int(text) if text.strip() else 0


def find_customer(db, acct):
    """Customer number as it is in the customer list, or None if not on file."""
    for customer_id in (acct, acct.lstrip("0")):
        if db.execute("SELECT 1 FROM customers WHERE customer_id = ?",
                      (customer_id,)).fetchone():
            return customer_id
    return None


def read_file(infile):
    """Detail rows of the file, after checking them against the trailer."""
    with open(infile, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if not rows or rows[-1]["REC"] != "T":
        raise ValueError("no trailer row, file is incomplete")
    trailer = rows[-1]
    detail = [r for r in rows if r["REC"] == "D"]
    live = [r for r in detail if r["STATUS"] != "V"]

    found = (len({r["TICKET"] for r in live}), len(live),
             sum(pieces(r["DELIV"]) for r in live), sum(pieces(r["SOIL"]) for r in live))
    expected = tuple(pieces(trailer[c]) for c in ("TICKET", "LINE", "DELIV", "SOIL"))
    if found != expected:
        raise ValueError("file does not match its trailer (tickets, lines, delivered, "
                         "soiled): file has %s, trailer says %s" % (found, expected))
    return detail


def post_line(db, row):
    """Post one detail row. Returns "posted", "skipped" or "already" (posted before)."""
    ticket_no = row["TICKET"]
    line_no = int(row["LINE"])
    item_code = row["ITEM"]

    delivered = local_time(row["DELIVERED_AT"])

    customer_id = find_customer(db, row["ACCT"])
    if customer_id is None:
        log.warning("ticket %s line %s: customer %s not on file, line skipped",
                    ticket_no, line_no, row["ACCT"])
        return "skipped"

    ticket = db.execute("SELECT customer_id, source, invoice_no FROM tickets "
                        "WHERE ticket_no = ?", (ticket_no,)).fetchone()
    if ticket is not None:
        on_file, source, invoice_no = ticket
        if on_file != customer_id:
            log.warning("ticket %s line %s: ticket is already on file for customer %s, "
                        "not %s, line skipped", ticket_no, line_no, on_file, customer_id)
            return "skipped"
        if source != "HANDHELD":
            return "already"        # keyed by hand, leave it as keyed
        if db.execute("SELECT 1 FROM ticket_lines WHERE ticket_no = ? AND line_no = ?",
                      (ticket_no, line_no)).fetchone():
            return "already"
        if invoice_no is not None:
            log.warning("ticket %s line %s: not on file but ticket is already on "
                        "invoice %s, line skipped", ticket_no, line_no, invoice_no)
            return "skipped"

    price = get_price(db, customer_id, item_code)
    if price is None:
        log.warning("ticket %s line %s: item %s not on file, line skipped",
                    ticket_no, line_no, item_code)
        return "skipped"

    qty_deliv = pieces(row["DELIV"])
    qty_soil = pieces(row["SOIL"])

    db.execute(
        "INSERT OR IGNORE INTO tickets (ticket_no, customer_id, route, driver_no, "
        "delivered_at, service_date, source, posted_at) VALUES (?,?,?,?,?,?,?,?)",
        (ticket_no, customer_id, int(row["ROUTE"]), row["DRIVER"],
         delivered.strftime("%Y-%m-%d %H:%M"), delivered.strftime("%Y-%m-%d"),
         "HANDHELD", now()))
    db.execute(
        "INSERT INTO ticket_lines (ticket_no, line_no, item_code, qty_deliv, qty_soil, "
        "unit_price, ext_amount, note, posted_at) VALUES (?,?,?,?,?,?,?,?,?)",
        (ticket_no, line_no, item_code, qty_deliv, qty_soil,
         price, round(qty_deliv * price, 2), row["NOTE"] or None, now()))

    # pieces sitting at the customer = last count + delivered - picked up
    db.execute(
        "INSERT INTO customer_stock (customer_id, item_code, count_qty, qty_out, updated_at) "
        "VALUES (?,?,0,?,?) ON CONFLICT (customer_id, item_code) DO UPDATE SET "
        "qty_out = qty_out + excluded.qty_out, updated_at = excluded.updated_at",
        (customer_id, item_code, qty_deliv - qty_soil, now()))
    return "posted"


def post_file(db, infile):
    """Post every live row. The caller commits or rolls back."""
    count = {"posted": 0, "skipped": 0, "already": 0, "void": 0}
    for row in read_file(infile):
        if row["STATUS"] == "V":
            count["void"] += 1
            continue
        try:
            count[post_line(db, row)] += 1
        except Exception:
            log.error("ticket %s line %s could not be posted", row["TICKET"], row["LINE"])
            raise
    return count


def run(db, infile, archive):
    # Take the write lock before looking for the file. If the button is hit twice the
    # second run waits here until the first has finished, then finds nothing to do.
    db.execute("BEGIN IMMEDIATE")
    if not infile.exists():
        done = db.execute("SELECT 1 FROM post_runs WHERE file_name = ? AND status = 'OK'",
                          (infile.name,)).fetchone()
        db.execute("ROLLBACK")
        if done:
            log.info("%s was already posted, nothing to do", infile.name)
            return 0
        log.error("%s not found in inbox", infile.name)
        return 2

    run_id = db.execute(
        "INSERT INTO post_runs (file_name, started_at, status) VALUES (?,?,'RUNNING')",
        (infile.name, now())).lastrowid
    db.execute("SAVEPOINT posting")
    try:
        count = post_file(db, infile)
    except Exception:
        log.exception("post failed on %s, nothing from this run was kept", infile.name)
        db.execute("ROLLBACK TO posting")
        db.execute("UPDATE post_runs SET finished_at = ?, status = 'FAILED' WHERE run_id = ?",
                   (now(), run_id))
        db.execute("COMMIT")
        return 1

    db.execute("UPDATE post_runs SET finished_at = ?, status = 'OK', lines_posted = ?, "
               "lines_skipped = ? WHERE run_id = ?",
               (now(), count["posted"], count["skipped"], run_id))
    db.execute("COMMIT")
    log.info("done %s: %d lines posted, %d skipped, %d void, %d already posted",
             infile.name, count["posted"], count["skipped"], count["void"],
             count["already"])

    try:
        shutil.move(str(infile), str(archive / infile.name))
    except FileNotFoundError:
        if not (archive / infile.name).exists():
            raise
        # a second run got in after our commit and archived it for us
    return 0


def main():
    args = get_args()
    logging.basicConfig(filename=args.log, level=logging.INFO,
                        format="%(asctime)s %(levelname)-7s %(message)s")

    if args.date:
        route_date = datetime.strptime(args.date, "%Y-%m-%d")
    else:
        route_date = datetime.now()
    infile = Path(args.inbox) / ("ROUTES_%s.csv" % route_date.strftime("%Y%m%d"))

    log.info("start %s%s", infile.name, " (manual, --date)" if args.date else "")

    # isolation_level=None: run() does its own BEGIN / COMMIT
    db = sqlite3.connect(args.db, timeout=60, isolation_level=None)
    try:
        return run(db, infile, Path(args.archive))
    except Exception:
        log.exception("run of %s did not finish cleanly", infile.name)
        return 1
    finally:
        db.close()      # rolls back anything not committed


if __name__ == "__main__":
    sys.exit(main())
```

## Route\_Posting\_Writeup.docx

[Open the file](output/Route_Posting_Writeup.docx) · Word document, 39 KB

June 11, 2026. The job is fixed and Monday, Tuesday and Wednesday are each posted once in the repaired database. **Carmen: please wait until tonight’s routes have posted before you run invoices.** Thursday is the last day of this billing week (Fri 6/5 to Thu 6/11).

#### What broke

The RouteTap 6.0 update over the weekend changed how handhelds write the delivery time, customer number and blank quantities. The posting job stopped at the first ticket from an updated handheld: route 4 on Monday, route 3 on Tuesday, route 1 on Wednesday. Nothing after that point was posted.

The job also saved each line as it went and never checked what was already there. Every press of Post Routes added the early routes again: Monday’s routes 1–3 went in three times and Tuesday’s routes 1–2 twice. That was **\$10,309.77** in duplicate charges, and it threw the stock counts off.

#### What changed

**The job (route_post.py)**

- It reads both the old and new handheld formats, row by row, so a mixed file is fine.

- It converts the new handhelds’ UTC times to Central. Otherwise hotel stops after 7 PM would be dated the next day, and Thursday’s would land in the next billing week.

- A file now posts completely or not at all. It is first checked against the totals in its own last row, so a cut-off file is refused.

- Pressing Post Routes twice is harmless. Lines already posted are skipped, and tickets keyed by hand or already invoiced are left alone.

**The database (linenbill.db)**

- Removed 247 duplicate lines, then posted the 536 missing ones with the fixed job. Every line for the three days matches the handheld files.

- Corrected the stock numbers. Every one now equals the 5/28 count plus deliveries minus pickups.

- The Alder House tickets 707919 and 707928 and invoice 48341 (\$592.00) are exactly as Carmen left them.

#### Numbers for each day

|                | **Tickets** | **Lines** | **Clean pieces** | **Soiled pieces** | **Total charges** | **On inv. 48341** | **Left to invoice** |
|----------------|-------------|-----------|------------------|-------------------|-------------------|-------------------|---------------------|
| Monday 6/8     | 68          | 248       | 43,119           | 37,951            | \$14,345.14       | \$275.00          | **\$14,070.14**     |
| Tuesday 6/9    | 64          | 242       | 35,788           | 31,595            | \$12,662.26       | \$317.00          | **\$12,345.26**     |
| Wednesday 6/10 | 59          | 213       | 36,568           | 31,796            | \$12,500.58       | \$0.00            | **\$12,500.58**     |
| **Three days** | **191**     | **703**   | **115,475**      | **101,342**       | **\$39,507.98**   | **\$592.00**      | **\$38,915.98**     |

Tickets, lines and pieces match the handheld totals for all three days. Voided tickets are not included: 107694 and 507978 (Mon), 208063 and 402266 (Tue), 208069 (Wed). Friday 6/5 was not affected and adds \$16,707.33 still to invoice.

By route, to check against the paper tickets (tickets / total charges, including the two Alder House tickets already invoiced):

| **Route** | **Monday 6/8**  | **Tuesday 6/9** | **Wednesday 6/10** |
|-----------|-----------------|-----------------|--------------------|
| 1         | 13 / \$2,183.84 | 9 / \$1,553.80  | 11 / \$1,862.91    |
| 2         | 8 / \$714.25    | 11 / \$1,042.07 | 6 / \$508.90       |
| 3         | 7 / \$958.86    | 9 / \$837.45    | 8 / \$1,073.67     |
| 4         | 10 / \$1,542.50 | 8 / \$981.34    | 12 / \$1,831.91    |
| 5         | 12 / \$1,725.04 | 9 / \$1,447.75  | 6 / \$639.60       |
| 6         | 9 / \$1,204.85  | 9 / \$1,097.85  | 7 / \$811.09       |
| 7         | 9 / \$6,015.80  | 9 / \$5,702.00  | 9 / \$5,772.50     |

#### For Carmen to check

- **Cantina Rosalita:** ticket 208053 is there once, with 400 ivory napkins. Stock is now 1,755, not 2,527. That is the 5/28 count of 1,121 plus what has gone out since, less pickups, through Wednesday. It is still high partly because Monday’s ticket shows no ivory napkins picked up.

- **Pike & Barrel:** tickets 107692 (Mon, \$110.50) and 107706 (Tue, \$124.75) are each there once.

- **Not duplicates:** 11 tickets list the same item on two lines because the driver added an extra bundle. Both lines are right: 107692, 107697, 402258, 602463 (Mon); 107710, 402270, 507984, 602475 (Tue); 304970, 507989, 602480 (Wed).

- **Two driver notes that may affect the bill.** Both are charged as the handheld recorded them. Juniper Table, 208059 (Tue), 20 cook pants, \$24.00: “2 bags short, will bring Wed.” There is no Wednesday ticket for them. Tall Pine Pub, 304957 (Mon), 50 bib aprons, \$31.00: “stains on 4, credit?”
