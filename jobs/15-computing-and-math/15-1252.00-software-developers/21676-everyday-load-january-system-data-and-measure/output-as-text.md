# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## sysdata.db

[Open the file](output/sysdata.db) · SQLite database, 1.8 MB

**Table: interface** (12 rows)

| interface\_id | name | source\_system | target\_system | record\_unit | rated\_rec\_per\_hr | rated\_basis |
|---|---|---|---|---|---|---|
| IF010 | SOE\_ORDER\_IN | STORES | SOE | order lines | 22000 | load test Sep 2025 |
| IF020 | SOE\_MERCH\_ORD | SOE | MERCH | order lines | 30000 | load test Sep 2025 |
| IF030 | MERCH\_WMS\_ORD | MERCH | WMS | order lines | 72000 | load test Sep 2025 |
| IF040 | WMS\_LABEL | WMS | LBL | labels | 165000 | load test Sep 2025 |
| IF050 | WMS\_MERCH\_SHIPCONF | WMS | MERCH | ship lines | 24000 | load test Sep 2025 |
| IF060 | WMS\_TMS\_LOAD | WMS | TMS | pallet records | 1200 | load test Sep 2025 |
| IF070 | TMS\_STORE\_ETA | TMS | STORES | notices | 2500 | vendor spec |
| IF080 | MERCH\_EDI\_850 | MERCH | EDI | PO lines | 30000 | load test Mar 2025 |
| IF090 | EDI\_MERCH\_856 | EDI | MERCH | ASN lines | 7500 | load test Mar 2025 |
| IF100 | EDI\_MERCH\_810 | EDI | MERCH | invoice lines | 9000 | load test Mar 2025 |
| IF110 | MERCH\_POS\_PRICE | MERCH | STORES | price records | 260000 | load test Mar 2025 |
| IF120 | MERCH\_FIN\_GL | MERCH | FIN | journal lines | 40000 | vendor spec |

**Table: interface\_alias** (14 rows)

| route\_name | interface\_id | first\_seen |
|---|---|---|
| SOE\_ORDER\_IN | IF010 | 2025-11-03 |
| SOE\_MERCH\_ORD | IF020 | 2025-11-03 |
| MERCH\_WMS\_ORD | IF030 | 2025-11-03 |
| WMS\_LABEL | IF040 | 2025-11-03 |
| WMS\_MERCH\_SHIPCONF | IF050 | 2025-11-03 |
| WMS\_TMS\_LOAD | IF060 | 2025-11-03 |
| TMS\_STORE\_ETA | IF070 | 2025-11-03 |
| EDI\_MERCH\_856 | IF090 | 2025-11-03 |
| EDI\_MERCH\_810 | IF100 | 2025-11-03 |
| MERCH\_POS\_PRICE | IF110 | 2025-11-03 |
| MERCH\_FIN\_GL | IF120 | 2025-11-03 |
| EDI\_850\_OUT | IF080 | 2025-11-03 |
| MERCH\_EDI\_850 | IF080 | 2025-11-22 |
| MERCH\_WMS\_ORD2 | IF030 | 2026-01-17 |

**Table: job** (25 rows)

| job\_name | description | stage | in\_stream |
|---|---|---|---|
| ORDCUT | Order cutoff | ORDER | 1 |
| ORDVAL | Order validation | ORDER | 1 |
| ORDALLOC | Inventory allocation | ORDER | 1 |
| ORDREL | Order release to WMS | ORDER | 1 |
| WAVEGRO | Wave build - grocery | WAVE | 1 |
| WAVEPER | Wave build - perishable | WAVE | 1 |
| WAVEFRZ | Wave build - frozen | WAVE | 1 |
| LBLGRO | Pick labels - grocery | LABEL | 1 |
| LBLPER | Pick labels - perishable | LABEL | 1 |
| LBLFRZ | Pick labels - frozen | LABEL | 1 |
| ROUTE1 | Route build pass 1 | ROUTE | 1 |
| ROUTE2 | Route build pass 2 (backhaul) | ROUTE | 1 |
| LOADPLN | Trailer load plan | ROUTE | 1 |
| INVGEN | Invoice generation | INVOICE | 1 |
| INVEDI | Invoice EDI send | INVOICE | 1 |

… (10 more rows in the original file)

**Table: host** (8 rows)

| host\_name | role | cores | mem\_gb |
|---|---|---|---|
| soeapp01 | Store order entry app A | 8 | 32 |
| soeapp02 | Store order entry app B | 8 | 32 |
| merchdb01 | Merchandising / ERP database | 24 | 256 |
| wmsapp01 | WMS application | 16 | 64 |
| wmsdb01 | WMS database | 16 | 192 |
| lblsrv01 | Label server | 8 | 32 |
| tmsapp01 | Routing / TMS | 12 | 64 |
| edigw01 | EDI gateway | 4 | 16 |

**Table: job\_run** (1,667 rows)

| run\_no | job\_name | ops\_day | start\_utc | end\_utc | status | rc | cpu\_sec | recs\_out |
|---|---|---|---|---|---|---|---|---|
| 418237 | POGEN | 2025-11-03 | 2025-11-03T18:00:31Z | 2025-11-03T18:38:18Z | OK | 0 | 1462.3 | 14862 |
| 418238 | EDIOUT | 2025-11-03 | 2025-11-03T18:38:46Z | 2025-11-03T19:23:34Z | OK | 0 | 484.7 | 14862 |
| 418239 | ORDCUT | 2025-11-03 | 2025-11-03T23:00:14Z | 2025-11-03T23:04:20Z | OK | 0 | 45 | 64678 |
| 418242 | ORDVAL | 2025-11-03 | 2025-11-03T23:04:32Z | 2025-11-03T23:37:27Z | OK | 0 | 742.8 | 64678 |
| 418244 | ORDALLOC | 2025-11-03 | 2025-11-03T23:37:37Z | 2025-11-04T00:47:09Z | OK | 0 | 2912.5 | 63707 |
| 418248 | PRCXTR | 2025-11-03 | 2025-11-04T00:00:14Z | 2025-11-04T00:06:16Z | OK | 0 | 141.7 | 35400 |
| 418250 | PRCSND | 2025-11-03 | 2025-11-04T00:06:52Z | 2025-11-04T00:21:11Z | OK | 0 | 155.4 | 35400 |
| 418252 | ORDREL | 2025-11-03 | 2025-11-04T00:47:36Z | 2025-11-04T02:07:42Z | OK | 0 | 2591.5 | 63384 |
| 418254 | WAVEFRZ | 2025-11-03 | 2025-11-04T02:08:14Z | 2025-11-04T02:26:30Z | OK | 0 | 478.2 | 7761 |
| 418255 | WAVEPER | 2025-11-03 | 2025-11-04T02:08:17Z | 2025-11-04T02:37:51Z | OK | 0 | 693.6 | 20050 |
| 418257 | ROUTE1 | 2025-11-03 | 2025-11-04T02:08:19Z | 2025-11-04T03:08:50Z | OK | 0 | 3261.1 | 485 |
| 418259 | WAVEGRO | 2025-11-03 | 2025-11-04T02:08:22Z | 2025-11-04T02:47:35Z | OK | 0 | 883.9 | 35572 |
| 418260 | LBLFRZ | 2025-11-03 | 2025-11-04T02:26:52Z | 2025-11-04T02:56:19Z | OK | 0 | 512.5 | 11992 |
| 418262 | LBLPER | 2025-11-03 | 2025-11-04T02:38:22Z | 2025-11-04T03:24:41Z | OK | 0 | 807.5 | 31616 |
| 418265 | LBLGRO | 2025-11-03 | 2025-11-04T02:47:53Z | 2025-11-04T03:52:33Z | OK | 0 | 1076.5 | 65412 |

… (1,652 more rows in the original file)

**Table: interface\_hour** (10,539 rows)

| interface\_id | hour\_utc | msgs | records | errors | avg\_ms | max\_ms | max\_depth |
|---|---|---|---|---|---|---|---|
| IF010 | 2025-11-03T10:00:00Z | 10 | 393 | 0 | 149 | 1229 | 0 |
| IF010 | 2025-11-03T11:00:00Z | 22 | 810 | 2 | 132 | 465 | 0 |
| IF010 | 2025-11-03T12:00:00Z | 49 | 1896 | 1 | 138 | 714 | 1 |
| IF010 | 2025-11-03T13:00:00Z | 80 | 2911 | 2 | 132 | 614 | 2 |
| IF010 | 2025-11-03T14:00:00Z | 88 | 3518 | 0 | 154 | 1029 | 5 |
| IF010 | 2025-11-03T15:00:00Z | 111 | 4326 | 4 | 154 | 704 | 6 |
| IF010 | 2025-11-03T16:00:00Z | 105 | 4130 | 4 | 138 | 884 | 4 |
| IF010 | 2025-11-03T17:00:00Z | 121 | 4709 | 2 | 161 | 637 | 7 |
| IF010 | 2025-11-03T18:00:00Z | 135 | 4815 | 4 | 137 | 811 | 7 |
| IF010 | 2025-11-03T19:00:00Z | 176 | 6474 | 4 | 161 | 733 | 9 |
| IF010 | 2025-11-03T20:00:00Z | 232 | 8260 | 7 | 166 | 1038 | 11 |
| IF010 | 2025-11-03T21:00:00Z | 276 | 10494 | 7 | 169 | 1802 | 16 |
| IF010 | 2025-11-03T22:00:00Z | 232 | 8882 | 2 | 182 | 1978 | 12 |
| IF010 | 2025-11-04T00:00:00Z | 9 | 372 | 0 | 142 | 586 | 0 |
| IF010 | 2025-11-04T01:00:00Z | 10 | 386 | 0 | 141 | 991 | 0 |

… (10,524 more rows in the original file)

**Table: host\_hour** (17,328 rows)

| host\_name | hour\_utc | cpu\_avg\_pct | mem\_used\_gb | disk\_used\_gb | disk\_alloc\_gb |
|---|---|---|---|---|---|
| edigw01 | 2025-11-03T05:00:00Z | 17.7 | 12.2 | 361.9 | 500 |
| edigw01 | 2025-11-03T06:00:00Z | 15.4 | 12.2 | 362 | 500 |
| edigw01 | 2025-11-03T07:00:00Z | 14.3 | 12.1 | 362.3 | 500 |
| edigw01 | 2025-11-03T08:00:00Z | 18.4 | 12.3 | 362.4 | 500 |
| edigw01 | 2025-11-03T09:00:00Z | 16.6 | 12.2 | 362.3 | 500 |
| edigw01 | 2025-11-03T10:00:00Z | 18.1 | 12.2 | 362.4 | 500 |
| edigw01 | 2025-11-03T11:00:00Z | 15.9 | 12.1 | 362.2 | 500 |
| edigw01 | 2025-11-03T12:00:00Z | 17 | 12.4 | 362.2 | 500 |
| edigw01 | 2025-11-03T13:00:00Z | 17.8 | 12.4 | 362.1 | 500 |
| edigw01 | 2025-11-03T14:00:00Z | 22 | 12.4 | 362.3 | 500 |
| edigw01 | 2025-11-03T15:00:00Z | 21.8 | 12.3 | 362.3 | 500 |
| edigw01 | 2025-11-03T16:00:00Z | 19.8 | 12.3 | 362.2 | 500 |
| edigw01 | 2025-11-03T17:00:00Z | 18.2 | 12.3 | 362.3 | 500 |
| edigw01 | 2025-11-03T18:00:00Z | 24.5 | 12.4 | 362.3 | 500 |
| edigw01 | 2025-11-03T19:00:00Z | 26.4 | 12.3 | 362.4 | 500 |

… (17,313 more rows in the original file)

**Table: load\_log** (9 rows)

| load\_id | source\_file | target\_table | loaded\_at\_utc | rows\_read | loaded\_by |
|---|---|---|---|---|---|
| 1 | job\_history\_202511.csv | job\_run | 2025-12-03T14:12:08Z | 515 | oross |
| 2 | iface\_hourly\_202511.csv | interface\_hour | 2025-12-03T14:12:08Z | 3295 | oross |
| 3 | host\_perf\_202511.csv | host\_hour | 2025-12-03T14:12:08Z | 5424 | oross |
| 4 | job\_history\_202512.csv | job\_run | 2026-01-05T15:40:51Z | 604 | oross |
| 5 | iface\_hourly\_202512.csv | interface\_hour | 2026-01-05T15:40:51Z | 3743 | oross |
| 6 | host\_perf\_202512.csv | host\_hour | 2026-01-05T15:40:51Z | 6048 | oross |
| 7 | job\_history\_202601.csv | job\_run | 2026-12-11T03:59:27Z | 589 | sysdata\_load.py |
| 8 | iface\_hourly\_202601.csv | interface\_hour | 2026-12-11T03:59:27Z | 3620 | sysdata\_load.py |
| 9 | host\_perf\_202601.csv | host\_hour | 2026-12-11T03:59:27Z | 6048 | sysdata\_load.py |

**Table: requirement** (25 rows)

| req\_id | list\_order | area | applies\_to | interface\_id | host\_name | measure | how\_measured | growth\_factor | depth\_limit | finish\_by | must\_be | target | unit | owner | list\_version |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CAP-01 | 1 | Throughput | SOE\_ORDER\_IN | IF010 |   | Capacity ratio in the peak hour | Rated records/hr / (peak hour records x growth factor) | 1.18 |   |   | at least | 1.2 | ratio | N. Cox | 3 |
| CAP-02 | 2 | Throughput | SOE\_MERCH\_ORD | IF020 |   | Capacity ratio in the peak hour | Rated records/hr / (peak hour records x growth factor) | 1.18 |   |   | at least | 1.2 | ratio | N. Cox | 3 |
| CAP-03 | 3 | Throughput | MERCH\_WMS\_ORD | IF030 |   | Capacity ratio in the peak hour | Rated records/hr / (peak hour records x growth factor) | 1.18 |   |   | at least | 1.2 | ratio | N. Cox | 3 |
| CAP-04 | 4 | Throughput | WMS\_LABEL | IF040 |   | Capacity ratio in the peak hour | Rated records/hr / (peak hour records x growth factor) | 1.18 |   |   | at least | 1.2 | ratio | N. Cox | 3 |
| CAP-05 | 5 | Throughput | WMS\_MERCH\_SHIPCONF | IF050 |   | Capacity ratio in the peak hour | Rated records/hr / (peak hour records x growth factor) | 1.18 |   |   | at least | 1.2 | ratio | N. Cox | 3 |
| CAP-06 | 6 | Throughput | EDI\_MERCH\_856 | IF090 |   | Capacity ratio in the peak hour | Rated records/hr / (peak hour records x growth factor) | 1.08 |   |   | at least | 1.2 | ratio | N. Cox | 3 |
| CAP-07 | 7 | Throughput | MERCH\_POS\_PRICE | IF110 |   | Capacity ratio in the peak hour | Rated records/hr / (peak hour records x growth factor) | 1.12 |   |   | at least | 1.2 | ratio | N. Cox | 3 |
| ERR-01 | 8 | Data quality | SOE\_ORDER\_IN | IF010 |   | Error rate for the month | Errors / records, whole month |   |   |   | at most | 0.001 | % | S. Soto | 3 |
| ERR-02 | 9 | Data quality | MERCH\_WMS\_ORD | IF030 |   | Error rate for the month | Errors / records, whole month |   |   |   | at most | 0.0005 | % | S. Soto | 3 |
| ERR-03 | 10 | Data quality | EDI\_MERCH\_856 | IF090 |   | Error rate for the month | Errors / records, whole month |   |   |   | at most | 0.005 | % | S. Soto | 3 |
| QUE-01 | 11 | Throughput | MERCH\_WMS\_ORD | IF030 |   | Hours with a backed-up queue | Share of hours with traffic where max queue depth is over the limit |   | 2500 |   | at most | 0.05 | % | N. Cox | 3 |
| QUE-02 | 12 | Throughput | WMS\_LABEL | IF040 |   | Hours with a backed-up queue | Share of hours with traffic where max queue depth is over the limit |   | 4000 |   | at most | 0.05 | % | N. Cox | 3 |
| BAT-01 | 13 | Nightly stream | Nightly stream |   |   | Waves complete on time | Share of stream nights with every WAVE job finished at or before the time given |   |   | 22:30 | at least | 0.95 | % | J. Reed | 3 |
| BAT-02 | 14 | Nightly stream | Nightly stream |   |   | Labels complete on time | Share of stream nights with every LABEL job finished at or before the time given |   |   | 23:45 | at least | 0.95 | % | J. Reed | 3 |
| BAT-03 | 15 | Nightly stream | Nightly stream |   |   | Load plan complete on time | Share of stream nights with every ROUTE job finished at or before the time given (after midnight, so next morning) |   |   | 00:30 | at least | 0.95 | % | J. Reed | 3 |

… (10 more rows in the original file)

## sysdata\_load.py

[Open the file](output/sysdata_load.py) · Python code, 25 KB

```
#!/usr/bin/env python3
"""Load one month of sysdata extracts and write the monthly pull.

    python sysdata_load.py 2026-02

Reads job_history_202602.csv, iface_hourly_202602.csv and host_perf_202602.csv,
loads them into sysdata.db, then writes sysdata_pull_2026-02.xlsx. Everything is
looked for, and written, in the folder this script is in unless told otherwise:

    --extracts DIR       where the CSVs are
    --db FILE            database to use
    --out DIR            where to write the workbook
    --requirements FILE  Carolyn's requirements list. Without this, the highest-numbered
                         laurel_gap_requirements_v*.xlsx next to the CSVs is used if it is
                         at least as new as the one already loaded; otherwise the table
                         stays as it is.
    --by NAME            name for load_log.loaded_by (default: your login)
    --pull-only          write the workbook for a month already loaded; changes no data

Safe to run twice. Rows are matched on their key, so a second run of the same files
changes nothing. Re-running an old month after the next one is loaded is also safe: where
the two overlap, the later extract's rows are kept. All the loading is one transaction, so
if anything is wrong with a file the database is left as it was.

If an extract has a route, job or server the database doesn't know, the load stops and
names it. Add it to the lists just below and run again.

The queries behind each tab are in sysdata_queries.sql. Needs Python 3.9+ and openpyxl
(on Windows also tzdata).
"""
import argparse
import csv
import getpass
import re
import sqlite3
import sys
from collections import defaultdict
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

# --- Reference rows added since the database was set up. Applied on every load if missing. ---
NEW_ROUTES = [  # route name in the extract, interface ID, first seen
    ("MERCH_WMS_ORD2", "IF030", "2026-01-17"),   # integration upgrade, Sat 17 Jan 2026
]
NEW_JOBS = [    # job name, description, stage, in the nightly stream (1/0)
    ("WAVEDEL", "Wave build - deli", "WAVE", 1),  # from 12 Jan 2026
]
NEW_HOSTS = [   # host name, role, cores, memory GB
]

HERE = Path(__file__).resolve().parent
EASTERN = ZoneInfo("America/New_York")
UTC_FORMAT = "%Y-%m-%dT%H:%M:%SZ"

# file prefix -> (table, key columns, value columns, time column, expected header)
EXTRACTS = {
    "job_history": ("job_run", ["run_no"],
                    ["job_name", "ops_day", "start_utc", "end_utc", "status", "rc", "cpu_sec", "recs_out"],
                    "start_utc", "RunNo,JobName,StartTime,EndTime,Status,RC,CPUSec,RecsOut"),
    "iface_hourly": ("interface_hour", ["interface_id", "hour_utc"],
                     ["msgs", "records", "errors", "avg_ms", "max_ms", "max_depth"],
                     "hour_utc", "HourStartUTC,Route,Msgs,Records,Errors,AvgMs,MaxMs,MaxDepth"),
    "host_perf": ("host_hour", ["host_name", "hour_utc"],
                  ["cpu_avg_pct", "mem_used_gb", "disk_used_gb", "disk_alloc_gb"],
                  "hour_utc", "HourStartUTC,Host,CpuAvgPct,MemUsedGB,DiskUsedGB,DiskAllocGB"),
}

REQUIREMENT_TABLE = """
CREATE TABLE IF NOT EXISTS requirement (  -- Laurel Gap requirements, C. Hill
  req_id TEXT PRIMARY KEY, list_order INTEGER NOT NULL, area TEXT,
  applies_to TEXT NOT NULL,               -- as written in the list
  interface_id TEXT REFERENCES interface, -- filled when applies_to is an interface
  host_name TEXT REFERENCES host,         -- filled when applies_to is a server
  measure TEXT NOT NULL, how_measured TEXT,
  growth_factor REAL, depth_limit INTEGER, finish_by TEXT,  -- her "Growth factor / limit / time" column
  must_be TEXT NOT NULL CHECK (must_be IN ('at least', 'at most')),
  target REAL NOT NULL, unit TEXT, owner TEXT, list_version INTEGER NOT NULL)"""


class Stop(Exception):
    """Something the person running this has to look at. Nothing has been loaded."""


# ---------------------------------------------------------------- months and times

def month_start(month):
    return datetime.strptime(month, "%Y-%m").date()


def add_months(month, n):
    d = month_start(month)
    years, m = divmod(d.year * 12 + d.month - 1 + n, 12)
    return f"{years:04d}-{m + 1:02d}"


def month_name(month):
    return month_start(month).strftime("%B %Y")


def to_utc(local, fold=0):
    """Naive Eastern datetime -> UTC text."""
    return local.replace(tzinfo=EASTERN, fold=fold).astimezone(timezone.utc).strftime(UTC_FORMAT)


def extract_begins(month):
    """Each extract reaches back to 6 pm Eastern the evening before its month."""
    return to_utc(datetime.combine(month_start(month) - timedelta(days=1), time(18)))


def ops_day(local):
    """Noon to noon Eastern, named for the day it starts."""
    return (local - timedelta(hours=12)).date().isoformat()


# ---------------------------------------------------------------- reading the extracts

def read_csv(path, header):
    if not path.exists():
        raise Stop(f"{path} is not there. (For a month that is already loaded, use --pull-only.)")
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != header.split(","):
            raise Stop(f"{path.name}: the columns have changed.\n  expected {header}\n"
                       f"  found    {','.join(reader.fieldnames or [])}")
        return list(reader)


def number(text, kind=float):
    text = (text or "").strip()
    return None if text == "" else kind(text)


def check_known(names, known, what, list_name, path):
    unknown = sorted(set(names) - set(known))
    if unknown:
        raise Stop(f"{path.name}: unknown {what} {', '.join(unknown)}. "
                   f"Add it to {list_name} near the top of sysdata_load.py and run again.")


def job_rows(rows, con, path):
    known = {r[0] for r in con.execute("SELECT job_name FROM job")}
    check_known((r["JobName"] for r in rows), known, "job", "NEW_JOBS", path)
    out, running = {}, []
    for r in rows:
        run_no = int(r["RunNo"])
        if run_no in out:
            raise Stop(f"{path.name}: RunNo {run_no} is in the file twice.")
        if r["Status"] not in ("OK", "FAIL", "CANC"):
            raise Stop(f"{path.name}: RunNo {run_no} has status {r['Status']!r}; expected OK, FAIL or CANC.")
        if not r["EndTime"].strip():       # still going when the extract was cut
            running.append(f"{r['JobName']} ({run_no})")
            continue
        start = datetime.strptime(r["StartTime"], "%m/%d/%Y %H:%M:%S")
        end = datetime.strptime(r["EndTime"], "%m/%d/%Y %H:%M:%S")
        start_utc, end_utc = to_utc(start), to_utc(end)
        if end_utc < start_utc:            # ran through the hour that repeats in November
            end_utc = to_utc(end, fold=1)
        if end_utc < start_utc:
            raise Stop(f"{path.name}: RunNo {run_no} ends before it starts.")
        out[run_no] = (run_no, r["JobName"], ops_day(start), start_utc, end_utc, r["Status"],
                       number(r["RC"], int), number(r["CPUSec"]), number(r["RecsOut"], int))
    if running:
        print(f"  NOTE: no end time yet, not loaded: {', '.join(running)}. The next extract should have them.")
    return list(out.values())


def interface_rows(rows, con, path):
    alias = dict(con.execute("SELECT route_name, interface_id FROM interface_alias"))
    check_known((r["Route"] for r in rows), alias, "route", "NEW_ROUTES", path)
    seen, parts = set(), defaultdict(list)
    for r in rows:
        if (r["Route"], r["HourStartUTC"]) in seen:
            raise Stop(f"{path.name}: {r['Route']} at {r['HourStartUTC']} is in the file twice.")
        seen.add((r["Route"], r["HourStartUTC"]))
        parts[alias[r["Route"]], r["HourStartUTC"]].append(
            [int(r[c]) for c in ("Msgs", "Records", "Errors", "AvgMs", "MaxMs", "MaxDepth")])
    out = []
    for key, p in parts.items():           # two routes for one interface are two parts of the hour
        if len(p) == 1:
            out.append((*key, *p[0]))
            continue
        msgs, records, errors = (sum(x[i] for x in p) for i in range(3))
        avg_ms = int(sum(x[0] * x[3] for x in p) / msgs + 0.5) if msgs else max(x[3] for x in p)
        out.append((*key, msgs, records, errors, avg_ms, max(x[4] for x in p), max(x[5] for x in p)))
    return out


def host_rows(rows, con, path):
    known = {r[0].lower(): r[0] for r in con.execute("SELECT host_name FROM host")}
    check_known((r["Host"].lower() for r in rows), known, "server", "NEW_HOSTS", path)
    out = {}
    for r in rows:
        key = (known[r["Host"].lower()], r["HourStartUTC"])
        if key in out:
            raise Stop(f"{path.name}: {r['Host']} at {r['HourStartUTC']} is in the file twice.")
        out[key] = (*key, *(number(r[c]) for c in ("CpuAvgPct", "MemUsedGB", "DiskUsedGB", "DiskAllocGB")))
    return list(out.values())


READERS = {"job_history": job_rows, "iface_hourly": interface_rows, "host_perf": host_rows}


def check_period(prefix, times, month, path):
    """Catch a file that is named for one month and holds another, or was cut short."""
    if not times:
        raise Stop(f"{path.name} has no rows.")
    begins, next_begins = extract_begins(month), extract_begins(add_months(month, 1))
    next_noon = to_utc(datetime.combine(month_start(add_months(month, 1)), time(12)))
    if min(times) < begins or max(times) > next_noon:
        raise Stop(f"{path.name} runs from {min(times)} to {max(times)}, which is outside {month_name(month)}.")
    if max(times) < next_begins:
        raise Stop(f"{path.name} stops at {max(times)}, before the end of {month_name(month)}.")


# ---------------------------------------------------------------- loading

def upsert(con, table, keys, values, rows, keep_existing_from, time_col):
    """Insert or update on the key. Returns (new, changed).

    Rows at or after keep_existing_from belong to a later extract that is already
    loaded, so there an existing row is left alone.
    """
    cols = keys + values
    insert = f"INSERT INTO {table} ({', '.join(cols)}) VALUES ({', '.join('?' * len(cols))}) "
    update = (insert + f"ON CONFLICT ({', '.join(keys)}) DO UPDATE SET "
              + ", ".join(f"{c} = excluded.{c}" for c in values)
              + " WHERE " + " OR ".join(f"{table}.{c} IS NOT excluded.{c}" for c in values))
    keep = insert + f"ON CONFLICT ({', '.join(keys)}) DO NOTHING"
    t = cols.index(time_col)
    later = [r for r in rows if keep_existing_from and r[t] >= keep_existing_from]
    current = [r for r in rows if not (keep_existing_from and r[t] >= keep_existing_from)]

    count = lambda: con.execute(f"SELECT count(*) FROM {table}").fetchone()[0]
    rows_before, changes_before = count(), con.total_changes
    con.executemany(update, current)
    con.executemany(keep, later)
    new = count() - rows_before
    return new, con.total_changes - changes_before - new


def load_extract(con, prefix, month, folder, who):
    table, keys, values, time_col, header = EXTRACTS[prefix]
    path = folder / f"{prefix}_{month.replace('-', '')}.csv"
    raw = read_csv(path, header)
    try:
        rows = READERS[prefix](raw, con, path)
    except (ValueError, TypeError) as e:
        raise Stop(f"{path.name}: can't read a value: {e}")
    t = (keys + values).index(time_col)
    check_period(prefix, [r[t] for r in rows], month, path)

    following = add_months(month, 1)
    next_file = f"{prefix}_{following.replace('-', '')}.csv"
    next_loaded = con.execute("SELECT 1 FROM load_log WHERE source_file = ?", (next_file,)).fetchone()
    new, changed = upsert(con, table, keys, values, rows,
                          extract_begins(following) if next_loaded else None, time_col)

    # One load_log row per file. Loading the same file again only touches it if something changed.
    stamp = datetime.now(timezone.utc).strftime(UTC_FORMAT)
    logged = con.execute("SELECT load_id, rows_read FROM load_log WHERE source_file = ?", (path.name,)).fetchone()
    if logged is None:
        con.execute("INSERT INTO load_log (source_file, target_table, loaded_at_utc, rows_read, loaded_by) "
                    "VALUES (?, ?, ?, ?, ?)", (path.name, table, stamp, len(raw), who))
    elif new or changed or logged[1] != len(raw):
        con.execute("UPDATE load_log SET loaded_at_utc = ?, rows_read = ?, loaded_by = ? WHERE load_id = ?",
                    (stamp, len(raw), who, logged[0]))
    print(f"  {path.name}: {len(raw):,} rows read, {new:,} new, {changed:,} updated in {table}")


def add_reference_rows(con):
    con.executemany("INSERT OR IGNORE INTO interface_alias VALUES (?, ?, ?)", NEW_ROUTES)
    con.executemany("INSERT OR IGNORE INTO job VALUES (?, ?, ?, ?)", NEW_JOBS)
    con.executemany("INSERT OR IGNORE INTO host VALUES (?, ?, ?, ?)", NEW_HOSTS)


# ---------------------------------------------------------------- Carolyn's list

def list_version(path):
    m = re.search(r"_v(\d+)$", path.stem)
    return int(m.group(1)) if m else 0


def load_requirements(con, folder, given):
    if given:
        if not given.exists():
            raise Stop(f"{given} is not there.")
        path = given
    else:
        found = sorted(folder.glob("laurel_gap_requirements_v*.xlsx"), key=list_version)
        path = found[-1] if found else None
    con.execute(REQUIREMENT_TABLE)
    loaded = con.execute("SELECT max(list_version) FROM requirement").fetchone()[0]
    if path is None:
        if loaded is None:
            raise Stop("The requirements list isn't in the database yet. Put laurel_gap_requirements_v3.xlsx "
                       "next to the extracts or point --requirements at it.")
        return
    version = list_version(path)
    if not given and loaded is not None and version < loaded:
        return

    ws = load_workbook(path, data_only=True)["Requirements"]
    rows = list(ws.iter_rows(values_only=True))
    top = next((i for i, r in enumerate(rows) if r[0] == "Req ID"), None)
    if top is None:
        raise Stop(f"{path.name}: no 'Req ID' heading on the Requirements sheet.")
    interfaces = dict(con.execute("SELECT name, interface_id FROM interface"))
    hosts = {r[0] for r in con.execute("SELECT host_name FROM host")}
    out = []
    for r in rows[top + 1:]:
        if not r[0]:
            continue
        q = dict(zip(rows[top], r))
        target_of, measure = q["Applies to"], q["Measure"]
        if target_of not in interfaces and target_of not in hosts and target_of != "Nightly stream":
            raise Stop(f"{path.name}: {q['Req ID']} applies to {target_of!r}, which isn't an interface or server.")
        extra, growth, depth, finish = q["Growth factor / limit / time"], None, None, None
        if isinstance(extra, (time, datetime)):
            finish = extra.strftime("%H:%M")
        elif isinstance(extra, str):
            finish = extra.strip().zfill(5)
        elif measure == "Hours with a backed-up queue":
            depth = extra
        else:
            growth = extra
        out.append((q["Req ID"], len(out) + 1, q["Area"], target_of, interfaces.get(target_of),
                    target_of if target_of in hosts else None, measure, q["How it is measured"],
                    growth, depth, finish, q["Must be"], q["Target"], q["Unit"], q["Owner"], version))
    before = con.execute("SELECT * FROM requirement ORDER BY list_order").fetchall()
    if before != out:
        con.execute("DELETE FROM requirement")
        con.executemany(f"INSERT INTO requirement VALUES ({', '.join('?' * 16)})", out)
    print(f"  {path.name}: {len(out)} requirements{'' if before != out else ', no change'}")


# ---------------------------------------------------------------- the workbook

DATE_TIME, DATE, WHOLE = "yyyy-mm-dd hh:mm", "yyyy-mm-dd", "#,##0"
# tab -> (title after the month, first unfrozen cell, {column: (width, number format)})
TABS = {
    "Interfaces": ("interfaces (local calendar month, hours in Eastern)", "C4", {
        "ID": (8, None), "Interface": (24, None), "Unit": (15, None), "Hours with traffic": (10, WHOLE),
        "Records": (13, WHOLE), "Peak hour records": (12, WHOLE), "Peak hour starts": (17, DATE_TIME),
        "p95 hour records": (12, WHOLE), "Rated records/hr": (12, WHOLE), "Peak % of rated": (10, "0.0%"),
        "Errors": (9, WHOLE), "Error rate": (10, "0.000%"), "Max queue depth": (10, WHOLE)}),
    "Batch": ("batch jobs (by ops day)", "C4", {
        "Job": (11, None), "Description": (30, None), "Stage": (10, None), "In stream": (8, None),
        "Ops days run": (9, WHOLE), "Attempts": (9, WHOLE), "Failed or cancelled attempts": (12, WHOLE),
        "First-attempt success": (11, "0.0%"), "Median elapsed (min)": (11, "0.0"),
        "Max elapsed (min)": (11, "0.0"), "Latest finish": (17, DATE_TIME),
        "Ops day of latest finish": (13, DATE)}),
    "Stream": ("nightly stream by ops day", "B4", {
        "Ops day": (12, DATE), "Day": (6, None), "Order lines at cutoff": (12, WHOLE),
        "Stream start": (17, DATE_TIME), "Waves complete": (17, DATE_TIME), "Labels complete": (17, DATE_TIME),
        "Load plan complete": (17, DATE_TIME), "Stream end": (17, DATE_TIME), "Window (min)": (10, "0.0")}),
    "Hosts": ("hosts (local calendar month)", "C4", {
        "Host": (12, None), "Role": (30, None), "Hours sampled": (9, WHOLE), "p95 CPU % all hours": (10, "0.0"),
        "p95 CPU % peak window": (11, "0.0"), "Max hourly CPU %": (10, "0.0"),
        "Max memory % of installed": (12, "0.0%"), "Disk allocated GB, month end": (13, WHOLE),
        "Disk used GB, month end": (12, "#,##0.0"), "Growth since prior month end GB": (14, "#,##0.0"),
        "Disk % used, month end": (11, "0.0%")}),
}
REQUIREMENT_WIDTHS = {
    "Req ID": 8, "Area": 14, "Applies to": 22, "Measure": 33, "Growth factor / limit / time": 13, "Unit": 9,
    "Two months before": 11, "Month before": 11, "This month": 11, "Must be": 9, "Target": 9, "Margin": 11,
    "Met or not met": 11, "Owner": 10}
HEAD_FONT, HEAD_FILL = Font(name="Calibri", bold=True, color="FFFFFF"), PatternFill("solid", fgColor="1F4E5F")


def read_queries():
    path = HERE / "sysdata_queries.sql"
    if not path.exists():
        raise Stop(f"{path} is missing. It has to sit next to this script.")
    parts = re.split(r"(?m)^-- name: *(\w+) *$", path.read_text(encoding="utf-8"))
    return dict(zip(parts[1::2], parts[2::2]))


def run_query(con, sql, month):
    cur = con.execute(sql, {"month": month})
    return [d[0] for d in cur.description], cur.fetchall()


def as_excel(value, head, fmt):
    if value is None:
        return None
    if fmt in (DATE, DATE_TIME):
        return datetime.fromisoformat(value)
    if head.endswith("(min)"):
        return round(value, 1)
    return value


def new_sheet(wb, name, title, headers, widths, freeze):
    ws = wb.create_sheet(name)
    ws["A1"] = title
    ws["A1"].font = Font(name="Calibri", size=12, bold=True)
    for c, (head, width) in enumerate(zip(headers, widths), 1):
        cell = ws.cell(3, c, head)
        cell.font, cell.fill = HEAD_FONT, HEAD_FILL
        cell.alignment = Alignment(wrap_text=True, vertical="center")
        ws.column_dimensions[get_column_letter(c)].width = width
    ws.row_dimensions[3].height = 48
    ws.freeze_panes = freeze
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_title_rows = "3:3"
    return ws


def requirement_format(unit, target):
    if unit == "%":
        return "0.000%" if target < 0.01 else "0.0%"
    return {"ratio": "0.00", "minutes": "0.0", "CPU %": "0.0"}.get(unit, "General")


def requirements_tab(wb, con, sql, month, title):
    heads, rows = run_query(con, sql, month)
    col = {h: i for i, h in enumerate(heads)}
    months = {"Two months before": add_months(month, -2), "Month before": add_months(month, -1), "This month": month}
    # leave out a month that was never loaded (before November 2025)
    drop = {h for h in months if h != "This month" and all(r[col[h]] is None for r in rows)}
    shown = [h for h in heads if h not in drop]
    short = month_start(month).strftime("%B")
    labels = {**{h: month_name(m) for h, m in months.items()},
              "Margin": f"{short} margin", "Met or not met": f"{short}: met or not met"}
    ws = new_sheet(wb, "Requirements", title, [labels.get(h, h) for h in shown],
                   [REQUIREMENT_WIDTHS[h] for h in shown], "C4")
    version = con.execute("SELECT max(list_version) FROM requirement").fetchone()[0]
    note = (f"Requirements list version {version}. Margin is in the unit of the measure (percentage points for %): "
            "positive = clears the target, negative = short.")
    if "2025-11" in {m for h, m in months.items() if h not in drop}:
        note += " November 2025 data starts on the 3rd."
    ws["A2"] = note
    for n, row in enumerate(rows, 4):
        fmt = requirement_format(row[col["Unit"]], row[col["Target"]])
        signed = f"+{fmt};-{fmt};{fmt}" if fmt != "General" else fmt
        for c, h in enumerate(shown, 1):
            cell = ws.cell(n, c, row[col[h]])
            if h in months or h == "Target":
                cell.number_format = fmt
            elif h == "Margin":
                cell.number_format = signed
            elif h == "Growth factor / limit / time":
                cell.alignment = Alignment(horizontal="right")
                cell.number_format = WHOLE if isinstance(cell.value, int) else "0.00"
            elif h in ("Unit", "Must be", "Met or not met", "Owner"):
                cell.alignment = Alignment(horizontal="left", indent=1)
            if h == "Met or not met" and cell.value != "Met":
                cell.font = Font(name="Calibri", bold=True, color="9C0006")
    missing = [r[0] for r in rows if r[col["This month"]] is None]
    if missing:
        print(f"  NOTE: no {month_name(month)} value for {', '.join(missing)}. Check the wording in the "
              "Measure column against the requirements query.")


def write_pull(con, month, out_dir):
    for prefix in EXTRACTS:
        name = f"{prefix}_{month.replace('-', '')}.csv"
        if not con.execute("SELECT 1 FROM load_log WHERE source_file = ?", (name,)).fetchone():
            raise Stop(f"{name} hasn't been loaded, so there is no {month_name(month)} to pull.")
    queries = read_queries()
    wb = Workbook()
    wb.remove(wb.active)
    wb.properties.title = f"sysdata pull {month}"
    wb.properties.creator = None
    lead = f"Henry Fork Wholesale Grocers - sysdata pull - {month_name(month)} - "
    for tab, (title, freeze, columns) in TABS.items():
        heads, rows = run_query(con, queries[tab.lower()], month)
        ws = new_sheet(wb, tab, lead + title, heads, [columns[h][0] for h in heads], freeze)
        formats = [columns[h][1] for h in heads]
        for n, row in enumerate(rows, 4):
            for c, (value, head, fmt) in enumerate(zip(row, heads, formats), 1):
                cell = ws.cell(n, c, as_excel(value, head, fmt))
                if fmt:
                    cell.number_format = fmt
    if con.execute("SELECT 1 FROM sqlite_master WHERE name = 'requirement'").fetchone():
        requirements_tab(wb, con, queries["requirements"], month, lead + "Laurel Gap requirements")
    path = out_dir / f"sysdata_pull_{month}.xlsx"
    try:
        wb.save(path)
    except PermissionError:
        raise Stop(f"Can't write {path}. Is it open in Excel? Close it and run again with --pull-only.")
    print(f"  wrote {path}")


# ----------------------------------------------------------------

def main():
    p = argparse.ArgumentParser(description="Load a month of sysdata extracts and write the monthly pull.")
    p.add_argument("month", help="month to load, e.g. 2026-02")
    p.add_argument("--extracts", type=Path, default=HERE, help="folder with the CSVs (default: next to this script)")
    p.add_argument("--db", type=Path, default=HERE / "sysdata.db", help="default: sysdata.db next to this script")
    p.add_argument("--out", type=Path, default=HERE, help="folder for the workbook (default: next to this script)")
    p.add_argument("--requirements", type=Path, help="requirements list to load (.xlsx)")
    p.add_argument("--by", default=None, help="name for load_log (default: your login)")
    p.add_argument("--pull-only", action="store_true", help="write the workbook only; change no data")
    a = p.parse_args()
    if not re.fullmatch(r"20\d\d-(0[1-9]|1[0-2])", a.month):
        p.error("month should look like 2026-02")
    if not a.db.exists():
        sys.exit(f"STOPPED: {a.db} is not there.")

    con = sqlite3.connect(a.db)
    try:
        if not a.pull_only:
            print(f"Loading {month_name(a.month)} into {a.db}")
            con.execute("PRAGMA foreign_keys = ON")
            with con:                      # all or nothing
                con.execute("BEGIN IMMEDIATE")
                add_reference_rows(con)
                for prefix in EXTRACTS:
                    load_extract(con, prefix, a.month, a.extracts, a.by or getpass.getuser())
                load_requirements(con, a.extracts, a.requirements)
        print(f"Writing the {month_name(a.month)} pull")
        write_pull(con, a.month, a.out)
    except (Stop, sqlite3.Error) as e:
        sys.exit(f"STOPPED: {e}")
    finally:
        con.close()


if __name__ == "__main__":
    main()
```

## sysdata\_pull\_2026-01.xlsx

[Open the file](output/sysdata_pull_2026-01.xlsx) · Excel workbook, 18 KB

**Sheet: Interfaces**

| Henry Fork Wholesale Grocers - sysdata pull - January 2026 - interfaces (local calendar month, hours in Eastern) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ID | Interface | Unit | Hours with traffic | Records | Peak hour records | Peak hour starts | p95 hour records | Rated records/hr | Peak % of rated | Errors | Error rate | Max queue depth |
| IF010 | SOE\_ORDER\_IN | order lines | 478 | 1482664 | 17001 | 2026-01-22 16:00 | 9386 | 22000 | 0.7728 | 973 | 0.0007 | 46 |
| IF020 | SOE\_MERCH\_ORD | order lines | 540 | 1481142 | 16518 | 2026-01-22 16:00 | 9132 | 30000 | 0.5506 | 363 | 0.0002 | 31 |
| IF030 | MERCH\_WMS\_ORD | order lines | 176 | 1444469 | 51691 | 2026-01-26 20:00 | 45598 | 72000 | 0.7179 | 558 | 0.0004 | 2714 |
| IF040 | WMS\_LABEL | labels | 175 | 2501880 | 103740 | 2026-01-26 22:00 | 84050 | 165000 | 0.6287 | 856 | 0.0003 | 2726 |
| IF050 | WMS\_MERCH\_SHIPCONF | ship lines | 272 | 1477302 | 16039 | 2026-01-23 02:00 | 9801 | 24000 | 0.6683 | 736 | 0.0005 | 52 |
| IF060 | WMS\_TMS\_LOAD | pallet records | 223 | 50260 | 598 | 2026-01-23 02:00 | 397 | 1200 | 0.4983 | 29 | 0.0006 | 2 |
| IF070 | TMS\_STORE\_ETA | notices | 323 | 35058 | 763 | 2026-01-23 02:00 | 406 | 2500 | 0.3052 | 164 | 0.0047 | 51 |
| IF080 | MERCH\_EDI\_850 | PO lines | 43 | 356468 | 21916 | 2026-01-22 14:00 | 15641 | 30000 | 0.7305 | 373 | 0.001 | 149 |
| IF090 | EDI\_MERCH\_856 | ASN lines | 744 | 485592 | 4882 | 2026-01-14 14:00 | 1595 | 7500 | 0.6509 | 2308 | 0.0048 | 22 |
| IF100 | EDI\_MERCH\_810 | invoice lines | 403 | 332200 | 5050 | 2026-01-21 02:00 | 3614 | 9000 | 0.5611 | 743 | 0.0022 | 16 |
| IF110 | MERCH\_POS\_PRICE | price records | 32 | 2231071 | 201970 | 2026-01-21 20:00 | 179135 | 260000 | 0.7768 | 1234 | 0.0006 | 55 |
| IF120 | MERCH\_FIN\_GL | journal lines | 168 | 224627 | 11200 | 2026-01-23 03:00 | 6852 | 40000 | 0.28 | 22 | 0.0001 | 15 |

**Sheet: Batch**

| Henry Fork Wholesale Grocers - sysdata pull - January 2026 - batch jobs (by ops day) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Job | Description | Stage | In stream | Ops days run | Attempts | Failed or cancelled attempts | First-attempt success | Median elapsed (min) | Max elapsed (min) | Latest finish | Ops day of latest finish |
| ORDCUT | Order cutoff | ORDER | Y | 24 | 24 | 0 | 1 | 4 | 4.2 | 2026-01-26 18:04 | 2026-01-26 |
| ORDVAL | Order validation | ORDER | Y | 24 | 24 | 0 | 1 | 29.2 | 46.1 | 2026-01-22 18:51 | 2026-01-22 |
| ORDALLOC | Inventory allocation | ORDER | Y | 24 | 25 | 1 | 0.9583 | 64.5 | 100.2 | 2026-01-23 20:48 | 2026-01-23 |
| ORDREL | Order release to WMS | ORDER | Y | 24 | 25 | 1 | 0.9583 | 70.3 | 116.5 | 2026-01-22 22:28 | 2026-01-22 |
| WAVEGRO | Wave build - grocery | WAVE | Y | 24 | 24 | 0 | 1 | 34.3 | 52.3 | 2026-01-22 23:21 | 2026-01-22 |
| WAVEPER | Wave build - perishable | WAVE | Y | 24 | 24 | 0 | 1 | 26.7 | 42 | 2026-01-22 23:11 | 2026-01-22 |
| WAVEFRZ | Wave build - frozen | WAVE | Y | 24 | 24 | 0 | 1 | 15.9 | 25 | 2026-01-22 22:53 | 2026-01-22 |
| WAVEDEL | Wave build - deli | WAVE | Y | 16 | 18 | 2 | 0.875 | 8.9 | 12.7 | 2026-01-22 23:23 | 2026-01-22 |
| LBLGRO | Pick labels - grocery | LABEL | Y | 24 | 26 | 2 | 0.9583 | 57.2 | 96 | 2026-01-23 02:47 | 2026-01-22 |
| LBLPER | Pick labels - perishable | LABEL | Y | 24 | 25 | 1 | 0.9583 | 43.8 | 67.7 | 2026-01-23 00:18 | 2026-01-22 |
| LBLFRZ | Pick labels - frozen | LABEL | Y | 24 | 24 | 0 | 1 | 25.9 | 43.2 | 2026-01-22 23:37 | 2026-01-22 |
| ROUTE1 | Route build pass 1 | ROUTE | Y | 24 | 28 | 3 | 0.9167 | 59.8 | 98.5 | 2026-01-24 02:38 | 2026-01-23 |
| ROUTE2 | Route build pass 2 (backhaul) | ROUTE | Y | 24 | 24 | 0 | 1 | 24.7 | 38.3 | 2026-01-24 03:09 | 2026-01-23 |
| LOADPLN | Trailer load plan | ROUTE | Y | 24 | 24 | 0 | 1 | 19.1 | 31.2 | 2026-01-24 03:34 | 2026-01-23 |
| INVGEN | Invoice generation | INVOICE | Y | 24 | 24 | 0 | 1 | 49.8 | 79.2 | 2026-01-24 04:35 | 2026-01-23 |
| INVEDI | Invoice EDI send | INVOICE | Y | 24 | 26 | 2 | 0.9167 | 21.4 | 34.8 | 2026-01-24 05:00 | 2026-01-23 |
| INVPRT | Invoice print | INVOICE | Y | 24 | 25 | 1 | 0.9583 | 31 | 46.9 | 2026-01-24 05:12 | 2026-01-23 |
| GLPOST | GL posting | FIN | Y | 24 | 24 | 0 | 1 | 11.3 | 18.7 | 2026-01-24 04:50 | 2026-01-23 |
| PRCXTR | POS price extract | PRICE | N | 24 | 24 | 0 | 1 | 6.1 | 35.9 | 2026-01-14 19:35 | 2026-01-14 |
| PRCSND | POS price send | PRICE | N | 24 | 24 | 0 | 1 | 13.9 | 137.5 | 2026-01-07 21:52 | 2026-01-07 |
| POGEN | Purchase order build | BUY | N | 21 | 21 | 0 | 1 | 36.1 | 55.2 | 2026-01-23 13:55 | 2026-01-23 |
| EDIOUT | EDI 850 send | BUY | N | 21 | 22 | 1 | 0.9524 | 44.9 | 67.6 | 2026-01-23 15:02 | 2026-01-23 |
| DWLOAD | Data warehouse load (Sun) | DW | N | 3 | 3 | 0 | 1 | 155.4 | 156.1 | 2026-01-05 05:06 | 2026-01-04 |
| BKUPDB | Nightly database backup | BACKUP | N | 31 | 32 | 1 | 0.9677 | 103.7 | 107.8 | 2026-01-16 06:04 | 2026-01-15 |
| BKUPSYS | Weekly system save (Sat) | BACKUP | N | 5 | 5 | 0 | 1 | 165.6 | 173 | 2026-01-17 22:53 | 2026-01-17 |

**Sheet: Stream**

| Henry Fork Wholesale Grocers - sysdata pull - January 2026 - nightly stream by ops day |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Ops day | Day | Order lines at cutoff | Stream start | Waves complete | Labels complete | Load plan complete | Stream end | Window (min) |
| 2026-01-02 | Fri | 48633 | 2026-01-02 18:00 | 2026-01-02 20:49 | 2026-01-02 21:38 | 2026-01-02 21:49 | 2026-01-02 23:01 | 301.1 |
| 2026-01-04 | Sun | 54209 | 2026-01-04 18:00 | 2026-01-04 21:14 | 2026-01-04 22:05 | 2026-01-04 22:22 | 2026-01-04 23:39 | 339.6 |
| 2026-01-05 | Mon | 62291 | 2026-01-05 18:00 | 2026-01-05 21:34 | 2026-01-05 22:37 | 2026-01-05 22:46 | 2026-01-06 00:15 | 375.1 |
| 2026-01-06 | Tue | 53994 | 2026-01-06 18:00 | 2026-01-06 21:10 | 2026-01-06 22:02 | 2026-01-06 22:11 | 2026-01-06 23:30 | 330.6 |
| 2026-01-07 | Wed | 57217 | 2026-01-07 18:00 | 2026-01-07 21:14 | 2026-01-07 22:12 | 2026-01-07 22:21 | 2026-01-07 23:42 | 342 |
| 2026-01-08 | Thu | 66457 | 2026-01-08 18:00 | 2026-01-08 21:44 | 2026-01-08 22:50 | 2026-01-08 22:59 | 2026-01-09 00:31 | 390.8 |
| 2026-01-09 | Fri | 51450 | 2026-01-09 18:00 | 2026-01-09 21:04 | 2026-01-09 21:55 | 2026-01-09 22:04 | 2026-01-09 23:22 | 321.6 |
| 2026-01-11 | Sun | 56121 | 2026-01-11 18:00 | 2026-01-11 21:19 | 2026-01-11 22:15 | 2026-01-11 22:29 | 2026-01-11 23:48 | 348.2 |
| 2026-01-12 | Mon | 62994 | 2026-01-12 18:00 | 2026-01-12 21:53 | 2026-01-12 22:38 | 2026-01-12 22:59 | 2026-01-13 00:23 | 383.4 |
| 2026-01-13 | Tue | 54193 | 2026-01-13 18:00 | 2026-01-13 21:27 | 2026-01-13 22:02 | 2026-01-13 22:13 | 2026-01-13 23:58 | 358.3 |
| 2026-01-14 | Wed | 59424 | 2026-01-14 18:00 | 2026-01-14 21:19 | 2026-01-14 22:20 | 2026-01-14 22:26 | 2026-01-14 23:46 | 345.6 |
| 2026-01-15 | Thu | 64938 | 2026-01-15 18:00 | 2026-01-15 21:38 | 2026-01-15 22:40 | 2026-01-15 22:54 | 2026-01-16 00:19 | 378.8 |
| 2026-01-16 | Fri | 48741 | 2026-01-16 18:00 | 2026-01-16 20:56 | 2026-01-16 21:42 | 2026-01-16 21:53 | 2026-01-16 23:03 | 303.7 |
| 2026-01-18 | Sun | 55475 | 2026-01-18 18:00 | 2026-01-18 21:11 | 2026-01-18 22:04 | 2026-01-18 22:19 | 2026-01-18 23:40 | 340.2 |
| 2026-01-19 | Mon | 60999 | 2026-01-19 18:00 | 2026-01-19 22:04 | 2026-01-19 23:03 | 2026-01-19 23:19 | 2026-01-20 00:46 | 405.6 |
| 2026-01-20 | Tue | 53238 | 2026-01-20 18:00 | 2026-01-20 21:05 | 2026-01-20 21:56 | 2026-01-20 22:06 | 2026-01-20 23:20 | 320.8 |
| 2026-01-21 | Wed | 76683 | 2026-01-21 18:00 | 2026-01-21 22:19 | 2026-01-21 23:30 | 2026-01-21 23:43 | 2026-01-22 01:28 | 447.7 |
| 2026-01-22 | Thu | 101823 | 2026-01-22 18:00 | 2026-01-22 23:23 | 2026-01-23 02:47 | 2026-01-23 02:28 | 2026-01-23 04:35 | 634.6 |
| 2026-01-23 | Fri | 76924 | 2026-01-23 18:00 | 2026-01-23 23:07 | 2026-01-24 00:19 | 2026-01-24 03:34 | 2026-01-24 05:12 | 672.1 |
| 2026-01-26 | Mon | 73370 | 2026-01-26 18:00 | 2026-01-26 22:02 | 2026-01-26 23:04 | 2026-01-26 23:25 | 2026-01-27 00:58 | 418.1 |
| 2026-01-27 | Tue | 61696 | 2026-01-27 18:00 | 2026-01-27 21:34 | 2026-01-27 22:33 | 2026-01-27 22:48 | 2026-01-28 00:15 | 375 |
| 2026-01-28 | Wed | 58079 | 2026-01-28 18:00 | 2026-01-28 21:29 | 2026-01-28 22:22 | 2026-01-28 22:38 | 2026-01-29 00:15 | 375.4 |
| 2026-01-29 | Thu | 62904 | 2026-01-29 18:00 | 2026-01-29 21:44 | 2026-01-29 22:40 | 2026-01-29 22:57 | 2026-01-30 00:24 | 384 |
| 2026-01-30 | Fri | 51653 | 2026-01-30 18:00 | 2026-01-30 20:58 | 2026-01-30 21:49 | 2026-01-30 22:01 | 2026-01-30 23:14 | 314 |

**Sheet: Hosts**

| Henry Fork Wholesale Grocers - sysdata pull - January 2026 - hosts (local calendar month) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Host | Role | Hours sampled | p95 CPU % all hours | p95 CPU % peak window | Max hourly CPU % | Max memory % of installed | Disk allocated GB, month end | Disk used GB, month end | Growth since prior month end GB | Disk % used, month end |
| soeapp01 | Store order entry app A | 744 | 38.7 | 11.4 | 64.4 | 0.6781 | 200 | 106.8 | 3.7 | 0.534 |
| soeapp02 | Store order entry app B | 744 | 36.3 | 10.1 | 61.7 | 0.6594 | 200 | 104.8 | 3.7 | 0.524 |
| merchdb01 | Merchandising / ERP database | 744 | 60.5 | 69.5 | 81.5 | 0.9078 | 4000 | 3146.4 | 95.7 | 0.7866 |
| wmsapp01 | WMS application | 742 | 31.4 | 42.9 | 55 | 0.7219 | 300 | 159 | 6.2 | 0.53 |
| wmsdb01 | WMS database | 742 | 60.8 | 76.6 | 83.2 | 0.9437 | 2600 | 1853.3 | 66.3 | 0.7128 |
| lblsrv01 | Label server | 741 | 16 | 45.5 | 59.4 | 0.5094 | 250 | 149.5 | 10.9 | 0.598 |
| tmsapp01 | Routing / TMS | 744 | 42.7 | 67.1 | 76.3 | 0.5563 | 400 | 256.9 | 15.4 | 0.6422 |
| edigw01 | EDI gateway | 744 | 23.9 | 19.9 | 41.3 | 0.8438 | 500 | 411.5 | 17.1 | 0.823 |

**Sheet: Requirements**

| Henry Fork Wholesale Grocers - sysdata pull - January 2026 - Laurel Gap requirements |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Requirements list version 3. Margin is in the unit of the measure (percentage points for %): positive = clears the target, negative = short. November 2025 data starts on the 3rd. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Req ID | Area | Applies to | Measure | Growth factor / limit / time | Unit | November 2025 | December 2025 | January 2026 | Must be | Target | January margin | January: met or not met | Owner |
| CAP-01 | Throughput | SOE\_ORDER\_IN | Capacity ratio in the peak hour | 1.18 | ratio | 1.412 | 1.4857 | 1.0966 | at least | 1.2 | -0.1034 | Not met | N. Cox |
| CAP-02 | Throughput | SOE\_MERCH\_ORD | Capacity ratio in the peak hour | 1.18 | ratio | 1.9951 | 2.0937 | 1.5392 | at least | 1.2 | 0.3392 | Met | N. Cox |
| CAP-03 | Throughput | MERCH\_WMS\_ORD | Capacity ratio in the peak hour | 1.18 | ratio | 1.2176 | 1.1779 | 1.1804 | at least | 1.2 | -0.0196 | Not met | N. Cox |
| CAP-04 | Throughput | WMS\_LABEL | Capacity ratio in the peak hour | 1.18 | ratio | 1.4306 | 1.3724 | 1.3479 | at least | 1.2 | 0.1479 | Met | N. Cox |
| CAP-05 | Throughput | WMS\_MERCH\_SHIPCONF | Capacity ratio in the peak hour | 1.18 | ratio | 1.642 | 1.8272 | 1.2681 | at least | 1.2 | 0.0681 | Met | N. Cox |
| CAP-06 | Throughput | EDI\_MERCH\_856 | Capacity ratio in the peak hour | 1.08 | ratio | 3.2959 | 3.1225 | 1.4225 | at least | 1.2 | 0.2225 | Met | N. Cox |
| CAP-07 | Throughput | MERCH\_POS\_PRICE | Capacity ratio in the peak hour | 1.12 | ratio | 1.1938 | 1.2052 | 1.1494 | at least | 1.2 | -0.0506 | Not met | N. Cox |
| ERR-01 | Data quality | SOE\_ORDER\_IN | Error rate for the month |   | % | 0.0006 | 0.0006 | 0.0007 | at most | 0.001 | 0.0003 | Met | S. Soto |
| ERR-02 | Data quality | MERCH\_WMS\_ORD | Error rate for the month |   | % | 0.0002 | 0.0002 | 0.0004 | at most | 0.0005 | 0.0001 | Met | S. Soto |
| ERR-03 | Data quality | EDI\_MERCH\_856 | Error rate for the month |   | % | 0.0037 | 0.0035 | 0.0048 | at most | 0.005 | 0.0002 | Met | S. Soto |
| QUE-01 | Throughput | MERCH\_WMS\_ORD | Hours with a backed-up queue | 2500 | % | 0.0059 | 0.0052 | 0.017 | at most | 0.05 | 0.033 | Met | N. Cox |
| QUE-02 | Throughput | WMS\_LABEL | Hours with a backed-up queue | 4000 | % | 0 | 0 | 0 | at most | 0.05 | 0.05 | Met | N. Cox |
| BAT-01 | Nightly stream | Nightly stream | Waves complete on time | 22:30 | % | 0.9565 | 1 | 0.9167 | at least | 0.95 | -0.0333 | Not met | J. Reed |
| BAT-02 | Nightly stream | Nightly stream | Labels complete on time | 23:45 | % | 0.9565 | 1 | 0.9167 | at least | 0.95 | -0.0333 | Not met | J. Reed |
| BAT-03 | Nightly stream | Nightly stream | Load plan complete on time | 00:30 | % | 1 | 1 | 0.9167 | at least | 0.95 | -0.0333 | Not met | J. Reed |
| BAT-04 | Nightly stream | Nightly stream | Longest stream window |   | minutes | 477.1 | 453.783 | 672.067 | at most | 480 | -192.067 | Not met | J. Reed |
| BAT-05 | Nightly stream | Nightly stream | First-attempt success, stream jobs |   | % | 0.9898 | 0.9887 | 0.9741 | at least | 0.98 | -0.0059 | Not met | J. Reed |
| HST-01 | Servers | soeapp01 | p95 hourly CPU, all hours |   | CPU % | 40.9 | 39.6 | 38.7 | at most | 60 | 21.3 | Met | A. Vega |
| HST-02 | Servers | merchdb01 | p95 hourly CPU, peak window |   | CPU % | 74.2 | 71.5 | 69.5 | at most | 75 | 5.5 | Met | A. Vega |
| HST-03 | Servers | wmsdb01 | p95 hourly CPU, peak window |   | CPU % | 74.6 | 76.6 | 76.6 | at most | 75 | -1.6 | Not met | A. Vega |
| HST-04 | Servers | tmsapp01 | p95 hourly CPU, peak window |   | CPU % | 68.1 | 67.5 | 67.1 | at most | 70 | 2.9 | Met | A. Vega |
| HST-05 | Servers | wmsdb01 | Maximum memory used |   | % | 0.8943 | 0.9208 | 0.9437 | at most | 0.9 | -0.0437 | Not met | A. Vega |
| HST-06 | Servers | merchdb01 | Disk used at month end |   | % | 0.7386 | 0.7627 | 0.7866 | at most | 0.8 | 0.0134 | Met | A. Vega |
| HST-07 | Servers | wmsdb01 | Disk used at month end |   | % | 0.8599 | 0.8935 | 0.7128 | at most | 0.8 | 0.0872 | Met | A. Vega |
| HST-08 | Servers | edigw01 | Disk used at month end |   | % | 0.7546 | 0.7888 | 0.823 | at most | 0.8 | -0.023 | Not met | A. Vega |

## sysdata\_queries.sql

[Open the file](output/sysdata_queries.sql) · SQL code, 19 KB

```
-- sysdata monthly pull: one query per workbook tab.
--
-- sysdata_load.py reads this file, so the workbook and anything run by hand
-- come from the same SQL. Everything here is SELECT only; nothing changes the
-- database, and each query stands on its own.
--
-- Running it by hand
--   All five, latest loaded month:   sqlite3 -header -column sysdata.db ".read sysdata_queries.sql"
--   Another month, inside sqlite3:   .parameter set :month "'2025-12'"     (keep both sets of quotes)
--                                    .read sysdata_queries.sql
--   A tool without parameters:       replace :month with '2025-12'
--   Left unset, :month is the latest month in load_log.
--
-- Conventions
--   Times are stored in UTC and shown in Eastern. The CASE ... '-4 hours' ELSE '-5 hours'
--   is the US clock-change rule (second Sunday in March, first Sunday in November).
--   p95 is nearest rank: the value at position ceil(0.95 x n), written (95*n + 99)/100
--   in whole numbers so rounding can't move it.
--   Minutes come out unrounded; the script rounds them to one decimal for the workbook.
--   The "-- name:" lines are how the script finds each query. Leave them in.


-- name: interfaces
-- Local calendar month. Hours with no traffic are not in interface_hour.
WITH pick AS (
  SELECT coalesce(:month, (SELECT max(substr(source_file, -10, 4) || '-' || substr(source_file, -6, 2))
                           FROM load_log)) AS month),
hours AS (
  SELECT h.*, datetime(hour_utc,
           CASE WHEN hour_utc >= date(substr(hour_utc,1,4) || '-03-01', 'weekday 0', '+7 days') || 'T07'
                 AND hour_utc <  date(substr(hour_utc,1,4) || '-11-01', 'weekday 0') || 'T06'
                THEN '-4 hours' ELSE '-5 hours' END) AS hour_et
  FROM interface_hour h),
ranked AS (
  SELECT h.*,
         row_number() OVER (PARTITION BY interface_id ORDER BY records)               AS pos,
         row_number() OVER (PARTITION BY interface_id ORDER BY records DESC, hour_et) AS from_top,
         count(*)     OVER (PARTITION BY interface_id)                                AS n
  FROM hours h JOIN pick p ON substr(h.hour_et, 1, 7) = p.month),
summed AS (
  SELECT interface_id, count(*) AS n, sum(records) AS records, sum(errors) AS errors,
         max(records) AS peak, max(max_depth) AS depth,
         max(CASE WHEN from_top = 1 THEN hour_et END)              AS peak_hour,
         max(CASE WHEN pos = (95 * n + 99) / 100 THEN records END) AS p95
  FROM ranked GROUP BY interface_id)
SELECT i.interface_id                    AS "ID",
       i.name                            AS "Interface",
       i.record_unit                     AS "Unit",
       coalesce(s.n, 0)                  AS "Hours with traffic",
       coalesce(s.records, 0)            AS "Records",
       s.peak                            AS "Peak hour records",
       s.peak_hour                       AS "Peak hour starts",
       s.p95                             AS "p95 hour records",
       i.rated_rec_per_hr                AS "Rated records/hr",
       1.0 * s.peak / i.rated_rec_per_hr AS "Peak % of rated",
       coalesce(s.errors, 0)             AS "Errors",
       1.0 * s.errors / s.records        AS "Error rate",
       s.depth                           AS "Max queue depth"
FROM interface i LEFT JOIN summed s USING (interface_id)
ORDER BY i.interface_id;


-- name: batch
-- Ops days in the month. Elapsed and finish use the last OK run of the job on each ops day.
-- A job with no runs in the month is left out.
WITH pick AS (
  SELECT coalesce(:month, (SELECT max(substr(source_file, -10, 4) || '-' || substr(source_file, -6, 2))
                           FROM load_log)) AS month),
runs AS (
  SELECT r.*,
         (strftime('%s', end_utc) - strftime('%s', start_utc)) / 60.0 AS elapsed,
         datetime(end_utc,
           CASE WHEN end_utc >= date(substr(end_utc,1,4) || '-03-01', 'weekday 0', '+7 days') || 'T07'
                 AND end_utc <  date(substr(end_utc,1,4) || '-11-01', 'weekday 0') || 'T06'
                THEN '-4 hours' ELSE '-5 hours' END) AS end_et,
         row_number() OVER (PARTITION BY job_name, ops_day ORDER BY start_utc, run_no) AS attempt,
         row_number() OVER (PARTITION BY job_name, ops_day, status = 'OK'
                            ORDER BY start_utc DESC, run_no DESC)                      AS from_last
  FROM job_run r JOIN pick p ON substr(r.ops_day, 1, 7) = p.month),
attempts AS (
  SELECT job_name, count(DISTINCT ops_day) AS days, count(*) AS attempts,
         sum(status <> 'OK')               AS not_ok,
         sum(attempt = 1 AND status = 'OK') AS first_ok
  FROM runs GROUP BY job_name),
good AS (          -- the run that counts: last OK per job and ops day
  SELECT job_name, ops_day, elapsed, end_et,
         row_number() OVER (PARTITION BY job_name ORDER BY elapsed)      AS pos,
         count(*)     OVER (PARTITION BY job_name)                       AS n,
         row_number() OVER (PARTITION BY job_name
                            ORDER BY julianday(end_et) - julianday(ops_day) DESC, ops_day) AS latest
  FROM runs WHERE status = 'OK' AND from_last = 1),
finished AS (
  SELECT job_name,
         avg(CASE WHEN pos IN ((n + 1) / 2, (n + 2) / 2) THEN elapsed END) AS median_elapsed,
         max(elapsed)                              AS max_elapsed,
         max(CASE WHEN latest = 1 THEN end_et END)  AS latest_finish,
         max(CASE WHEN latest = 1 THEN ops_day END) AS latest_day
  FROM good GROUP BY job_name)
SELECT j.job_name                                   AS "Job",
       j.description                                AS "Description",
       j.stage                                      AS "Stage",
       CASE j.in_stream WHEN 1 THEN 'Y' ELSE 'N' END AS "In stream",
       a.days                                       AS "Ops days run",
       a.attempts                                   AS "Attempts",
       a.not_ok                                     AS "Failed or cancelled attempts",
       1.0 * a.first_ok / a.days                    AS "First-attempt success",
       f.median_elapsed                             AS "Median elapsed (min)",
       f.max_elapsed                                AS "Max elapsed (min)",
       f.latest_finish                              AS "Latest finish",
       f.latest_day                                 AS "Ops day of latest finish"
FROM job j JOIN attempts a USING (job_name) LEFT JOIN finished f USING (job_name)
ORDER BY (SELECT min(k.rowid) FROM job k WHERE k.stage = j.stage), j.rowid;


-- name: stream
-- One row per ops day the stream ran. Finish times count OK runs only.
WITH pick AS (
  SELECT coalesce(:month, (SELECT max(substr(source_file, -10, 4) || '-' || substr(source_file, -6, 2))
                           FROM load_log)) AS month),
runs AS (
  SELECT r.*, j.stage,
         datetime(start_utc,
           CASE WHEN start_utc >= date(substr(start_utc,1,4) || '-03-01', 'weekday 0', '+7 days') || 'T07'
                 AND start_utc <  date(substr(start_utc,1,4) || '-11-01', 'weekday 0') || 'T06'
                THEN '-4 hours' ELSE '-5 hours' END) AS start_et,
         datetime(end_utc,
           CASE WHEN end_utc >= date(substr(end_utc,1,4) || '-03-01', 'weekday 0', '+7 days') || 'T07'
                 AND end_utc <  date(substr(end_utc,1,4) || '-11-01', 'weekday 0') || 'T06'
                THEN '-4 hours' ELSE '-5 hours' END) AS end_et
  FROM job_run r JOIN job j USING (job_name) JOIN pick p ON substr(r.ops_day, 1, 7) = p.month
  WHERE j.in_stream = 1)
SELECT ops_day AS "Ops day",
       CASE strftime('%w', ops_day) WHEN '0' THEN 'Sun' WHEN '1' THEN 'Mon' WHEN '2' THEN 'Tue'
            WHEN '3' THEN 'Wed' WHEN '4' THEN 'Thu' WHEN '5' THEN 'Fri' ELSE 'Sat' END AS "Day",
       max(CASE WHEN job_name = 'ORDCUT' AND status = 'OK' THEN recs_out END) AS "Order lines at cutoff",
       min(CASE WHEN job_name = 'ORDCUT' THEN start_et END)                   AS "Stream start",
       max(CASE WHEN stage = 'WAVE'  AND status = 'OK' THEN end_et END)       AS "Waves complete",
       max(CASE WHEN stage = 'LABEL' AND status = 'OK' THEN end_et END)       AS "Labels complete",
       max(CASE WHEN stage = 'ROUTE' AND status = 'OK' THEN end_et END)       AS "Load plan complete",
       max(CASE WHEN status = 'OK' THEN end_et END)                           AS "Stream end",
       (strftime('%s', max(CASE WHEN status = 'OK' THEN end_utc END))
        - strftime('%s', min(CASE WHEN job_name = 'ORDCUT' THEN start_utc END))) / 60.0 AS "Window (min)"
FROM runs GROUP BY ops_day ORDER BY ops_day;


-- name: hosts
-- Local calendar month. Peak window is hours starting 18:00 through 01:00.
-- Blank samples (agent down) are not counted. Month-end disk is the last sample that isn't blank.
WITH pick AS (
  SELECT coalesce(:month, (SELECT max(substr(source_file, -10, 4) || '-' || substr(source_file, -6, 2))
                           FROM load_log)) AS month),
hours AS (
  SELECT h.*, datetime(hour_utc,
           CASE WHEN hour_utc >= date(substr(hour_utc,1,4) || '-03-01', 'weekday 0', '+7 days') || 'T07'
                 AND hour_utc <  date(substr(hour_utc,1,4) || '-11-01', 'weekday 0') || 'T06'
                THEN '-4 hours' ELSE '-5 hours' END) AS hour_et
  FROM host_hour h),
tagged AS (
  SELECT h.*, substr(hour_et, 1, 7) AS month,
         substr(hour_et, 12, 2) IN ('18','19','20','21','22','23','00','01') AS peak
  FROM hours h),
cpu AS (
  SELECT host_name, cpu_avg_pct, peak,
         row_number() OVER (PARTITION BY host_name ORDER BY cpu_avg_pct)       AS pos,
         count(*)     OVER (PARTITION BY host_name)                            AS n,
         row_number() OVER (PARTITION BY host_name, peak ORDER BY cpu_avg_pct) AS pos_part,
         count(*)     OVER (PARTITION BY host_name, peak)                      AS n_part
  FROM tagged JOIN pick USING (month) WHERE cpu_avg_pct IS NOT NULL),
cpu_sum AS (
  SELECT host_name, count(*) AS n, max(cpu_avg_pct) AS cpu_max,
         max(CASE WHEN pos = (95 * n + 99) / 100 THEN cpu_avg_pct END)                    AS p95_all,
         max(CASE WHEN peak AND pos_part = (95 * n_part + 99) / 100 THEN cpu_avg_pct END) AS p95_peak
  FROM cpu GROUP BY host_name),
mem AS (
  SELECT host_name, max(mem_used_gb) AS mem_max FROM tagged JOIN pick USING (month) GROUP BY host_name),
disk AS (
  SELECT host_name, month, disk_used_gb, disk_alloc_gb,
         row_number() OVER (PARTITION BY host_name, month ORDER BY hour_utc DESC) AS from_last
  FROM tagged WHERE disk_used_gb IS NOT NULL)
SELECT h.host_name                      AS "Host",
       h.role                           AS "Role",
       coalesce(c.n, 0)                 AS "Hours sampled",
       c.p95_all                        AS "p95 CPU % all hours",
       c.p95_peak                       AS "p95 CPU % peak window",
       c.cpu_max                        AS "Max hourly CPU %",
       m.mem_max / h.mem_gb             AS "Max memory % of installed",
       d.disk_alloc_gb                  AS "Disk allocated GB, month end",
       d.disk_used_gb                   AS "Disk used GB, month end",
       d.disk_used_gb - b.disk_used_gb  AS "Growth since prior month end GB",
       d.disk_used_gb / d.disk_alloc_gb AS "Disk % used, month end"
FROM host h CROSS JOIN pick p
LEFT JOIN cpu_sum c USING (host_name)
LEFT JOIN mem m     USING (host_name)
LEFT JOIN disk d ON d.host_name = h.host_name AND d.from_last = 1 AND d.month = p.month
LEFT JOIN disk b ON b.host_name = h.host_name AND b.from_last = 1
                AND b.month = strftime('%Y-%m', p.month || '-01', '-1 month')
ORDER BY h.rowid;


-- name: requirements
-- Carolyn Hill's list (table requirement) measured for :month and the two months before it.
-- Which calculation a line gets is decided by the wording in requirement.measure.
-- Comparisons use the unrounded value. Margin is in the unit of the measure: positive clears
-- the target, negative is short. For % lines values and margins are fractions (0.05 = 5%).
-- November 2025 data starts on the 3rd.
WITH pick AS (
  SELECT coalesce(:month, (SELECT max(substr(source_file, -10, 4) || '-' || substr(source_file, -6, 2))
                           FROM load_log)) AS month),
months AS (
  SELECT month, 0 AS ago FROM pick
  UNION ALL SELECT strftime('%Y-%m', month || '-01', '-1 month'),  1 FROM pick
  UNION ALL SELECT strftime('%Y-%m', month || '-01', '-2 months'), 2 FROM pick),
-- interfaces, local calendar month
ihours AS (
  SELECT h.*, substr(datetime(hour_utc,
           CASE WHEN hour_utc >= date(substr(hour_utc,1,4) || '-03-01', 'weekday 0', '+7 days') || 'T07'
                 AND hour_utc <  date(substr(hour_utc,1,4) || '-11-01', 'weekday 0') || 'T06'
                THEN '-4 hours' ELSE '-5 hours' END), 1, 7) AS month
  FROM interface_hour h),
iface AS (
  SELECT r.req_id, m.month, max(h.records) AS peak,
         1.0 * sum(h.errors) / sum(h.records) AS error_rate,
         avg(h.max_depth > r.depth_limit)     AS backed_up
  FROM requirement r JOIN ihours h USING (interface_id) JOIN months m USING (month)
  GROUP BY r.req_id, m.month),
-- servers, local calendar month
hhours AS (
  SELECT h.*, datetime(hour_utc,
           CASE WHEN hour_utc >= date(substr(hour_utc,1,4) || '-03-01', 'weekday 0', '+7 days') || 'T07'
                 AND hour_utc <  date(substr(hour_utc,1,4) || '-11-01', 'weekday 0') || 'T06'
                THEN '-4 hours' ELSE '-5 hours' END) AS hour_et
  FROM host_hour h WHERE cpu_avg_pct IS NOT NULL OR mem_used_gb IS NOT NULL OR disk_used_gb IS NOT NULL),
hmonth AS (
  SELECT h.*, m.month,
         substr(hour_et, 12, 2) IN ('18','19','20','21','22','23','00','01') AS peak
  FROM hhours h JOIN months m ON m.month = substr(h.hour_et, 1, 7)),
cpu AS (
  SELECT host_name, month, cpu_avg_pct, peak,
         row_number() OVER (PARTITION BY host_name, month ORDER BY cpu_avg_pct)       AS pos,
         count(*)     OVER (PARTITION BY host_name, month)                            AS n,
         row_number() OVER (PARTITION BY host_name, month, peak ORDER BY cpu_avg_pct) AS pos_part,
         count(*)     OVER (PARTITION BY host_name, month, peak)                      AS n_part
  FROM hmonth WHERE cpu_avg_pct IS NOT NULL),
cpu_sum AS (
  SELECT host_name, month,
         max(CASE WHEN pos = (95 * n + 99) / 100 THEN cpu_avg_pct END)                    AS p95_all,
         max(CASE WHEN peak AND pos_part = (95 * n_part + 99) / 100 THEN cpu_avg_pct END) AS p95_peak
  FROM cpu GROUP BY host_name, month),
mem AS (
  SELECT host_name, month, max(mem_used_gb) AS mem_max FROM hmonth GROUP BY host_name, month),
disk AS (
  SELECT host_name, month, disk_used_gb / disk_alloc_gb AS used,
         row_number() OVER (PARTITION BY host_name, month ORDER BY hour_utc DESC) AS from_last
  FROM hmonth WHERE disk_used_gb IS NOT NULL),
-- nightly stream, by ops day
jobnight AS (      -- one row per in-stream job per ops day
  SELECT m.month, r.ops_day, r.job_name, j.stage,
         max(CASE WHEN r.status = 'OK' THEN r.end_utc END) AS finish_utc,
         min(CASE WHEN r.job_name = 'ORDCUT' THEN r.start_utc END) AS cut_utc,
         (SELECT f.status = 'OK' FROM job_run f
          WHERE f.job_name = r.job_name AND f.ops_day = r.ops_day
          ORDER BY f.start_utc, f.run_no LIMIT 1) AS first_ok
  FROM job_run r JOIN job j USING (job_name) JOIN months m ON m.month = substr(r.ops_day, 1, 7)
  WHERE j.in_stream = 1
  GROUP BY m.month, r.ops_day, r.job_name, j.stage),
jobnight_et AS (
  SELECT n.*, datetime(finish_utc,
           CASE WHEN finish_utc >= date(substr(finish_utc,1,4) || '-03-01', 'weekday 0', '+7 days') || 'T07'
                 AND finish_utc <  date(substr(finish_utc,1,4) || '-11-01', 'weekday 0') || 'T06'
                THEN '-4 hours' ELSE '-5 hours' END) AS finish_et
  FROM jobnight n),
ontime AS (        -- 1 when every job of the stage finished by the time; before noon means next morning
  SELECT r.req_id, n.month, n.ops_day,
         sum(n.stage = s.stage) > 0
         AND sum(n.stage = s.stage AND coalesce(n.finish_et, '9999') >
                 datetime(date(n.ops_day, CASE WHEN r.finish_by < '12:00' THEN '+1 day' ELSE '+0 days' END)
                          || ' ' || r.finish_by)) = 0 AS ok
  FROM requirement r
  JOIN (SELECT 'Waves complete on time' AS measure, 'WAVE' AS stage
        UNION ALL SELECT 'Labels complete on time', 'LABEL'
        UNION ALL SELECT 'Load plan complete on time', 'ROUTE') s USING (measure)
  CROSS JOIN jobnight_et n
  GROUP BY r.req_id, n.month, n.ops_day),
nights AS (
  SELECT month, ops_day, (strftime('%s', max(finish_utc)) - strftime('%s', min(cut_utc))) / 60.0 AS minutes
  FROM jobnight GROUP BY month, ops_day),
measured AS (
  SELECT r.req_id, f.month, i.rated_rec_per_hr / (f.peak * r.growth_factor) AS value
  FROM requirement r JOIN iface f USING (req_id) JOIN interface i USING (interface_id)
  WHERE r.measure = 'Capacity ratio in the peak hour'
  UNION ALL
  SELECT r.req_id, f.month, f.error_rate FROM requirement r JOIN iface f USING (req_id)
  WHERE r.measure = 'Error rate for the month'
  UNION ALL
  SELECT r.req_id, f.month, f.backed_up FROM requirement r JOIN iface f USING (req_id)
  WHERE r.measure = 'Hours with a backed-up queue'
  UNION ALL
  SELECT req_id, month, avg(ok) FROM ontime GROUP BY req_id, month
  UNION ALL
  SELECT r.req_id, w.month, max(w.minutes) FROM requirement r CROSS JOIN nights w
  WHERE r.measure = 'Longest stream window' GROUP BY r.req_id, w.month
  UNION ALL
  SELECT r.req_id, n.month, avg(n.first_ok) FROM requirement r CROSS JOIN jobnight n
  WHERE r.measure = 'First-attempt success, stream jobs' GROUP BY r.req_id, n.month
  UNION ALL
  SELECT r.req_id, c.month, CASE r.measure WHEN 'p95 hourly CPU, all hours' THEN c.p95_all ELSE c.p95_peak END
  FROM requirement r JOIN cpu_sum c USING (host_name)
  WHERE r.measure IN ('p95 hourly CPU, all hours', 'p95 hourly CPU, peak window')
  UNION ALL
  SELECT r.req_id, m.month, m.mem_max / h.mem_gb
  FROM requirement r JOIN mem m USING (host_name) JOIN host h USING (host_name)
  WHERE r.measure = 'Maximum memory used'
  UNION ALL
  SELECT r.req_id, d.month, d.used FROM requirement r JOIN disk d USING (host_name)
  WHERE r.measure = 'Disk used at month end' AND d.from_last = 1),
wide AS (
  SELECT r.*, max(CASE WHEN m.ago = 2 THEN v.value END) AS v2,
              max(CASE WHEN m.ago = 1 THEN v.value END) AS v1,
              max(CASE WHEN m.ago = 0 THEN v.value END) AS v0
  FROM requirement r LEFT JOIN measured v USING (req_id) LEFT JOIN months m USING (month)
  GROUP BY r.req_id)
SELECT req_id                                          AS "Req ID",
       area                                            AS "Area",
       applies_to                                      AS "Applies to",
       measure                                         AS "Measure",
       coalesce(growth_factor, depth_limit, finish_by) AS "Growth factor / limit / time",
       unit                                            AS "Unit",
       v2                                              AS "Two months before",
       v1                                              AS "Month before",
       v0                                              AS "This month",
       must_be                                         AS "Must be",
       target                                          AS "Target",
       CASE must_be WHEN 'at least' THEN v0 - target ELSE target - v0 END AS "Margin",
       CASE WHEN v0 IS NULL THEN 'No value'
            WHEN (must_be = 'at least' AND v0 >= target) OR (must_be = 'at most' AND v0 <= target)
            THEN 'Met' ELSE 'Not met' END              AS "Met or not met",
       owner                                           AS "Owner"
FROM wide ORDER BY list_order;
```
