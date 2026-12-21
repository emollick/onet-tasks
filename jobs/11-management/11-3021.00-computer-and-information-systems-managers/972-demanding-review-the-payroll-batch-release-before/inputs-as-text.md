# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## KCB\_Connect\_notice.pdf

[Open the file](inputs/KCB_Connect_notice.pdf) · PDF, 47 KB

```
--- page 1 of 2 ---
Knickerbocker Commercial Bank, N.A.
Treasury Services  |  280 Park Avenue South, New York, NY 10010
TS-CON-2614  Client notice: KCB Connect migration
Page 1
June 8, 2026
Corlears Facility Services Corp.
Attn: Josiah Chavez, Treasury Manager
55 Rutgers Slip, New York, NY 10002
Re: Move to KCB Connect. Client number 1132904417
Dear Mr. Chavez:
We are replacing our file transfer service with KCB Connect. Your company is in the third migration group.
This notice sets out the dates, the new connection details and how files are handled on the new service.
Please pass it to whoever maintains your file transmissions.
1. Dates
Date
Event
Monday, June 22, 2026
KCB Connect open to you for testing and live files. The old service
(ftps1.kcbfiles.com) stays up alongside it.
Monday, July 27, 2026, 5:00 pm ET
Old service switched off for your group. Connections will be refused after this
time. We are not able to grant extensions.
2. What moves
Every file you exchange with us by file transfer moves to KCB Connect. Our records show these for your
company:
Service
Direction
Directory on KCB
Connect
Change to file layout
ACH origination (PPD credits)
To bank
/inbound/ach
Immediate Origin and Company
Identification become 1132904417.
The old origin number is refused on
KCB Connect.
Check issue file (Positive Pay),
account ending 3308
To bank
/inbound/issue
None
Prior-day balance reporting
(BAI2)
From bank
/outbound/bai2
None
3. Connection
Host connect.kcbankny.com, port 22, SFTP only. User CFSPAY. Sign-on is by key. Return the enclosed
form to register your public key; one key works for all three directories.
4. Acknowledgements
Each ACH file is edited after it is received. When editing is finished we place an acknowledgement in
/outbound/ack under the name of your file plus .ack. Its first word is ACCEPTED or REJECTED. This is a
change from the old service, which gave no acknowledgement.
Acknowledgements are normally posted 5 to 15 minutes after a file arrives. If there is none after 30 minutes,
telephone File Operations at 212-555-0148 (24 hours).

--- page 2 of 2 ---
Knickerbocker Commercial Bank, N.A.
Treasury Services  |  280 Park Avenue South, New York, NY 10010
TS-CON-2614  Client notice: KCB Connect migration
Page 2
5. Processing hours
KCB Connect receives files around the clock. Editing stops for system maintenance from 11:45 pm to 1:45
am ET, Monday night through Friday night. A file that arrives in those hours, or is still being edited when
they begin, is held. It is edited when maintenance ends and is normally acknowledged by 2:15 am.
File
Must be received by
ACH credits, standard
11:00 pm ET, two banking days before the Effective Entry Date
ACH credits, same day
2:15 pm ET on the Effective Entry Date. Not enabled for your company
Check issue
Before the checks are released, and by 6:00 am ET on the day of issue
Balance reporting
Available from 6:00 am ET each banking day
6. Duplicate files and limits
A file is refused as a duplicate only when its Immediate Origin, File Creation Date and File ID Modifier are
all the same as those of a file already accepted. Amounts, entries and effective dates are not compared. Files
with a different modifier are treated as separate instructions.
Your ACH credit limit is $25,000,000 for all files with the same Effective Entry Date. A file that would take
you over the limit is held and your authorized contact is called.
7. Files and rules
Files must meet the Nacha Operating Rules in force on the date of origination. The Originator remains
responsible for the content of its files under the ACH Origination Agreement.
8. If you cannot transmit
A file in the KCB Connect layout can be uploaded at the KCB Business portal. Two authorized users are
needed, one to upload and one to approve. The same editing, hours, limits and duplicate check apply. On file
for your company: J. Chavez and G. Hall.
A request to delete a file or entry must reach File Operations before the file has been released to the ACH
Operator. After that, a reversal is the only means of correction, and recovery of funds is not assured.
Sincerely,
Implementation Desk, Treasury Services
Knickerbocker Commercial Bank, N.A.
```

## PAY310\_v5.py

[Open the file](inputs/PAY310_v5.py) · Python code, 4 KB

```
#!/usr/bin/env python3
# ---------------------------------------------------------------------------
# PROGRAM   PAY310   Time clock punch load
# LIBRARY   /apps/pay/stage/26.07/PAY310.py            ** RELEASE 26.07 **
# OWNER     Application Systems - Payroll
#
# Loads punch files delivered by TimeGate (clock vendor) to PUNCH.
#
# CHANGE HISTORY
#   v3   2020-08-03  R.Okafor   reject file for unknown badge numbers
#   v4   2022-12-05  E.King     load batch number on every row
#   v5   2026-06-08  E.King     CR-2304  many small files a day in place of one
#                               nightly file. Vendor now sends UTC times.
#                               Every file repeats the last 48 hours so a lost
#                               file heals itself; repeats drop out on the
#                               unique key (clock, employee, punch time).
#
# INPUT     /data/inbound/timegate/punch_YYYYMMDDHHMM.csv
#           clock_id,site_id,badge,punch_utc,io,work_date
#           work_date is the New York date the shift started (set by TimeGate)
# EXIT      0 ok (also when no file is waiting)    12 bad file    16 db error
# RESTART   commits file by file; rerun any time
# ---------------------------------------------------------------------------
import csv
import logging
import os
import shutil
import sys
from datetime import date, datetime, timezone
from pathlib import Path

import psycopg2

log = logging.getLogger("PAY310")
INBOUND = Path(os.environ.get("CLOCK_IN", "/data/inbound/timegate"))
DONE = INBOUND / "done"
REJECT = INBOUND / "reject"
COLUMNS = ["clock_id", "site_id", "badge", "punch_utc", "io", "work_date"]


def parse(row):
    ts = datetime.strptime(row["punch_utc"], "%Y-%m-%dT%H:%M:%SZ")
    ts = ts.replace(tzinfo=timezone.utc)
    io = row["io"].strip().upper()
    if io not in ("I", "O"):
        raise ValueError(f"bad in/out code {io!r}")
    return (int(row["clock_id"]), int(row["site_id"]), int(row["badge"]), ts, io,
            date.fromisoformat(row["work_date"]))


def load_file(conn, path, known):
    cur = conn.cursor()
    cur.execute("SELECT nextval('load_batch_seq')")
    batch = cur.fetchone()[0]
    read = added = 0
    rejects = []
    with path.open(newline="") as f:
        rdr = csv.DictReader(f)
        if rdr.fieldnames != COLUMNS:
            log.error("%s: unexpected header %s", path.name, rdr.fieldnames)
            return False
        for row in rdr:
            read += 1
            try:
                clock_id, site_id, emp_id, ts, io, wd = parse(row)
            except ValueError as e:
                rejects.append({**row, "why": str(e)})
                continue
            if emp_id not in known:
                rejects.append({**row, "why": "unknown badge"})
                continue
            cur.execute(
                """INSERT INTO punch (clock_id, site_id, emp_id, punch_ts, io,
                                      work_date, load_batch)
                   VALUES (%s,%s,%s,%s,%s,%s,%s)
                   ON CONFLICT (clock_id, emp_id, punch_ts) DO NOTHING""",
                (clock_id, site_id, emp_id, ts, io, wd, batch))
            added += cur.rowcount
    conn.commit()
    if rejects:
        REJECT.mkdir(exist_ok=True)
        with (REJECT / (path.stem + "_rej.csv")).open("w", newline="") as f:
            w = csv.DictWriter(f, COLUMNS + ["why"])
            w.writeheader()
            w.writerows(rejects)
    DONE.mkdir(exist_ok=True)
    shutil.move(str(path), str(DONE / path.name))
    log.info("%s batch %d: read %d, added %d, already held %d, rejected %d",
             path.name, batch, read, added, read - added - len(rejects), len(rejects))
    return True


def main():
    logging.basicConfig(level=logging.INFO,
                        format="%(asctime)s %(name)s %(levelname)s %(message)s")
    files = sorted(INBOUND.glob("punch_*.csv"))
    if not files:
        log.info("no files waiting")
        return 0
    conn = psycopg2.connect(os.environ["PAY_DSN"])
    cur = conn.cursor()
    cur.execute("SELECT emp_id FROM employee")
    known = {r[0] for r in cur.fetchall()}
    conn.commit()
    ok = True
    for path in files:
        ok = load_file(conn, path, known) and ok
    return 0 if ok else 12


if __name__ == "__main__":
    try:
        sys.exit(main())
    except psycopg2.Error as e:
        log.error("database error: %s", e)
        sys.exit(16)
```

## PAY420\_v8\_production.py

[Open the file](inputs/PAY420_v8_production.py) · Python code, 7 KB

```
#!/usr/bin/env python3
# ---------------------------------------------------------------------------
# PROGRAM   PAY420   Weekly gross pay calculation
# LIBRARY   /apps/pay/prod/PAY420.py                       ** PRODUCTION **
# OWNER     Application Systems - Payroll
#
# Reads uncalculated punches through the week-ending date, pairs them into
# shifts, prices the shifts and writes one GROSS row per employee.
#
# CHANGE HISTORY
#   v5   2019-02-11  R.Okafor   Python rewrite of the old report-writer step
#   v6   2021-03-22  R.Okafor   late punches to LATE_PUNCH instead of abend
#   v7   2023-09-18  E.King     weighted-average overtime premium (two rates)
#   v8   2024-11-04  E.King     night differential 0.75 -> 0.85
#
# EXIT      0 ok    8 nothing to calculate    12 data error    16 db error
# RESTART   single commit at end; rerun from the top
# ---------------------------------------------------------------------------
import argparse
import logging
import os
import sys
from collections import defaultdict
from datetime import date, datetime, time, timedelta
from decimal import Decimal, ROUND_HALF_UP

import psycopg2

log = logging.getLogger("PAY420")

ND_RATE = Decimal("0.85")          # night differential per hour, 22:00-06:00
OT_LIMIT = Decimal("40")
CENT = Decimal("0.01")
QTR = Decimal("0.25")


def cents(x):
    return x.quantize(CENT, rounding=ROUND_HALF_UP)


def quarter_hours(delta):
    """Elapsed time to the nearest quarter hour."""
    q = (Decimal(int(delta.total_seconds())) / 900).quantize(
        Decimal("1"), rounding=ROUND_HALF_UP)
    return q * QTR


def night_hours(t_in, t_out):
    """Hours of the shift that fall between 22:00 and 06:00."""
    total = timedelta()
    d = t_in.date() - timedelta(days=1)
    while d <= t_out.date():
        w_start = datetime.combine(d, time(22, 0))
        w_end = datetime.combine(d + timedelta(days=1), time(6, 0))
        lo, hi = max(t_in, w_start), min(t_out, w_end)
        if hi > lo:
            total += hi - lo
        d += timedelta(days=1)
    return quarter_hours(total)


def pair_punches(rows):
    """rows: (punch_id, site_id, punch_ts, io, work_date) in time order.
    Returns (shifts, unpaired). A shift is an I followed by an O, same site."""
    shifts, unpaired, opened = [], [], None
    for r in rows:
        if r[3] == "I":
            if opened:
                unpaired.append(opened)
            opened = r
        elif opened and opened[1] == r[1]:
            shifts.append((r[1], opened[4], opened[2], r[2]))
            opened = None
        else:
            unpaired.append(r)
    if opened:
        unpaired.append(opened)
    return shifts, unpaired


def rate_for(cur, emp_id, site_id, work_date):
    cur.execute(
        """SELECT rate FROM assign
            WHERE emp_id = %s AND site_id = %s AND eff_dt <= %s
            ORDER BY eff_dt DESC LIMIT 1""", (emp_id, site_id, work_date))
    row = cur.fetchone()
    return row[0] if row else None


def price(cur, emp_id, shifts, meal):
    """Total one employee's shifts for the week."""
    hrs = nd = straight = Decimal("0")
    for site_id, work_date, t_in, t_out in shifts:
        rate = rate_for(cur, emp_id, site_id, work_date)
        if rate is None:
            log.error("no rate emp %s site %s %s", emp_id, site_id, work_date)
            raise SystemExit(12)
        h = quarter_hours(t_out - t_in)
        if h > 6:
            h -= Decimal(meal.get(site_id, 30)) / 60
        hrs += h
        nd += night_hours(t_in, t_out)
        straight += h * rate
    nd_amt = nd * ND_RATE
    ot = max(hrs - OT_LIMIT, Decimal("0"))
    # straight time on ALL hours is in `straight`; premium is the extra half,
    # on the weighted average of everything earned in the week
    prem = (straight + nd_amt) / hrs * Decimal("0.5") * ot if ot else Decimal("0")
    return hrs, ot, nd, cents(straight), cents(nd_amt), cents(prem)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--week-ending", required=True, type=date.fromisoformat)
    ap.add_argument("--run-id", required=True, type=int)
    a = ap.parse_args()
    logging.basicConfig(level=logging.INFO,
                        format="%(asctime)s %(name)s %(levelname)s %(message)s")
    we, wk_start = a.week_ending, a.week_ending - timedelta(days=6)

    conn = psycopg2.connect(os.environ["PAY_DSN"])
    cur = conn.cursor()

    cur.execute("SELECT site_id, meal_min FROM site")
    meal = dict(cur.fetchall())

    cur.execute(
        """SELECT DISTINCT emp_id FROM punch
            WHERE calc_flag = 'N' AND work_date <= %s ORDER BY emp_id""", (we,))
    emps = [r[0] for r in cur.fetchall()]
    if not emps:
        log.warning("nothing to calculate for %s", we)
        sys.exit(8)
    log.info("%d employees to calculate, week ending %s", len(emps), we)

    n_late = n_unp = 0
    for emp_id in emps:
        cur.execute(
            """SELECT punch_id, site_id, punch_ts, io, work_date FROM punch
                WHERE emp_id = %s AND calc_flag = 'N' AND work_date <= %s
                ORDER BY punch_ts, punch_id""", (emp_id, we))
        rows = cur.fetchall()

        # punches for a week already paid go to Payroll for a manual adjustment
        late = [r for r in rows if r[4] < wk_start]
        rows = [r for r in rows if r[4] >= wk_start]
        shifts, unpaired = pair_punches(rows)
        for r in late:
            cur.execute("INSERT INTO late_punch (run_id, punch_id, reason) "
                        "VALUES (%s, %s, 'LATE')", (a.run_id, r[0]))
        for r in unpaired:
            cur.execute("INSERT INTO late_punch (run_id, punch_id, reason) "
                        "VALUES (%s, %s, 'UNPAIRED')", (a.run_id, r[0]))
        n_late += len(late)
        n_unp += len(unpaired)
        if not shifts:
            continue

        hrs, ot, nd, st_amt, nd_amt, prem = price(cur, emp_id, shifts, meal)
        cur.execute(
            """INSERT INTO gross (run_id, emp_id, week_ending, paid_hrs, ot_hrs,
                                  nd_hrs, st_amt, nd_amt, ot_prem_amt, gross_amt)
               VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
            (a.run_id, emp_id, we, hrs, ot, nd, st_amt, nd_amt, prem,
             st_amt + nd_amt + prem))

    # mark the punches we have used
    cur.execute(
        """UPDATE punch SET calc_flag = 'Y'
            WHERE calc_flag = 'N' AND work_date <= %s""", (we,))
    log.info("punches marked calculated: %d", cur.rowcount)
    conn.commit()
    log.info("PAY420 complete. late=%d unpaired=%d", n_late, n_unp)


if __name__ == "__main__":
    try:
        main()
    except psycopg2.Error as e:
        log.error("database error: %s", e)
        sys.exit(16)
```

## PAY420\_v9.py

[Open the file](inputs/PAY420_v9.py) · Python code, 8 KB

```
#!/usr/bin/env python3
# ---------------------------------------------------------------------------
# PROGRAM   PAY420   Weekly gross pay calculation
# LIBRARY   /apps/pay/stage/26.07/PAY420.py            ** RELEASE 26.07 **
# OWNER     Application Systems - Payroll
#
# CHANGE HISTORY
#   v5   2019-02-11  R.Okafor   Python rewrite of the old report-writer step
#   v6   2021-03-22  R.Okafor   late punches to LATE_PUNCH instead of abend
#   v7   2023-09-18  E.King     weighted-average overtime premium (two rates)
#   v8   2024-11-04  E.King     night differential 0.75 -> 0.85
#   v9   2026-06-12  E.King     CR-2307  four parallel streams (420A-420D),
#                               set reads in place of per-employee reads,
#                               zone-aware punch times (clock-change nights
#                               now pay elapsed hours). Pay rules unchanged.
#   v9.1 2026-06-15  E.King     D-104  stream number added to GROSS key
#
# STREAMS   Each stream calculates its own share of the punches and writes its
#           own GROSS rows. Streams do not share rows so they can run together
#           and be rerun singly. Split is done in view V_PUNCH_STREAM.
#
# EXIT      0 ok    8 nothing to calculate    12 data error    16 db error
# RESTART   single commit at end of stream; rerun the failed stream
# ---------------------------------------------------------------------------
import argparse
import logging
import os
import sys
from bisect import bisect_right
from collections import defaultdict
from datetime import date, datetime, time, timedelta, timezone
from decimal import Decimal, ROUND_HALF_UP
from itertools import groupby
from zoneinfo import ZoneInfo

import psycopg2

log = logging.getLogger("PAY420")

NY = ZoneInfo("America/New_York")
UTC = timezone.utc
ND_RATE = Decimal("0.85")          # night differential per hour, 22:00-06:00
OT_LIMIT = Decimal("40")
CENT = Decimal("0.01")
QTR = Decimal("0.25")


def cents(x):
    return x.quantize(CENT, rounding=ROUND_HALF_UP)


def quarter_hours(delta):
    """Elapsed time to the nearest quarter hour."""
    q = (Decimal(int(delta.total_seconds())) / 900).quantize(
        Decimal("1"), rounding=ROUND_HALF_UP)
    return q * QTR


def night_hours(t_in, t_out):
    """Hours of the shift that fall between 22:00 and 06:00 New York time.
    t_in and t_out are UTC."""
    total = timedelta()
    d = t_in.astimezone(NY).date() - timedelta(days=1)
    last = t_out.astimezone(NY).date()
    while d <= last:
        w_start = datetime.combine(d, time(22, 0), NY).astimezone(UTC)
        w_end = datetime.combine(d + timedelta(days=1), time(6, 0), NY).astimezone(UTC)
        lo, hi = max(t_in, w_start), min(t_out, w_end)
        if hi > lo:
            total += hi - lo
        d += timedelta(days=1)
    return quarter_hours(total)


def pair_punches(rows):
    """rows: (punch_id, emp_id, site_id, punch_ts, io, work_date), time order.
    Returns (shifts, unpaired). A shift is an I followed by an O, same site."""
    shifts, unpaired, opened = [], [], None
    for r in rows:
        if r[4] == "I":
            if opened:
                unpaired.append(opened)
            opened = r
        elif opened and opened[2] == r[2]:
            shifts.append((r[2], opened[5],
                           opened[3].astimezone(UTC), r[3].astimezone(UTC)))
            opened = None
        else:
            unpaired.append(r)
    if opened:
        unpaired.append(opened)
    return shifts, unpaired


class Rates:
    """All assignment rates held in memory, latest effective date wins."""

    def __init__(self, cur):
        self.t = defaultdict(list)
        cur.execute("SELECT emp_id, site_id, eff_dt, rate FROM assign "
                    "ORDER BY emp_id, site_id, eff_dt")
        for emp_id, site_id, eff_dt, rate in cur.fetchall():
            self.t[(emp_id, site_id)].append((eff_dt, rate))

    def get(self, emp_id, site_id, work_date):
        rows = self.t.get((emp_id, site_id), [])
        i = bisect_right([r[0] for r in rows], work_date)
        return rows[i - 1][1] if i else None


def price(emp_id, shifts, rates, meal):
    """Total one employee's shifts for the week."""
    hrs = nd = straight = Decimal("0")
    for site_id, work_date, t_in, t_out in shifts:
        rate = rates.get(emp_id, site_id, work_date)
        if rate is None:
            log.error("no rate emp %s site %s %s", emp_id, site_id, work_date)
            raise SystemExit(12)
        h = quarter_hours(t_out - t_in)
        if h > 6:
            h -= Decimal(meal.get(site_id, 30)) / 60
        hrs += h
        nd += night_hours(t_in, t_out)
        straight += h * rate
    nd_amt = nd * ND_RATE
    ot = max(hrs - OT_LIMIT, Decimal("0"))
    # straight time on ALL hours is in `straight`; premium is the extra half,
    # on the weighted average of everything earned in the week
    prem = (straight + nd_amt) / hrs * Decimal("0.5") * ot if ot else Decimal("0")
    return hrs, ot, nd, cents(straight), cents(nd_amt), cents(prem)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--week-ending", required=True, type=date.fromisoformat)
    ap.add_argument("--run-id", required=True, type=int)
    ap.add_argument("--stream", required=True, type=int, choices=(1, 2, 3, 4))
    a = ap.parse_args()
    logging.basicConfig(level=logging.INFO,
                        format="%(asctime)s %(name)s %(levelname)s %(message)s")
    we, wk_start = a.week_ending, a.week_ending - timedelta(days=6)

    conn = psycopg2.connect(os.environ["PAY_DSN"])
    cur = conn.cursor()

    cur.execute("SELECT site_id, meal_min FROM site")
    meal = dict(cur.fetchall())
    rates = Rates(cur)

    cur.execute(
        """SELECT punch_id, emp_id, site_id, punch_ts, io, work_date
             FROM v_punch_stream
            WHERE stream_no = %s AND calc_run_id IS NULL AND work_date <= %s
            ORDER BY emp_id, punch_ts, punch_id""", (a.stream, we))
    punches = cur.fetchall()
    if not punches:
        log.warning("stream %d: nothing to calculate for %s", a.stream, we)
        sys.exit(8)
    log.info("stream %d: %d punches, week ending %s", a.stream, len(punches), we)

    gross_rows, late_rows = [], []
    for emp_id, grp in groupby(punches, key=lambda r: r[1]):
        rows = list(grp)
        # punches for a week already paid go to Payroll for a manual adjustment
        late_rows += [(a.run_id, r[0], "LATE") for r in rows if r[5] < wk_start]
        shifts, unpaired = pair_punches([r for r in rows if r[5] >= wk_start])
        late_rows += [(a.run_id, r[0], "UNPAIRED") for r in unpaired]
        if not shifts:
            continue
        hrs, ot, nd, st_amt, nd_amt, prem = price(emp_id, shifts, rates, meal)
        gross_rows.append((a.run_id, a.stream, emp_id, we, hrs, ot, nd, st_amt,
                           nd_amt, prem, st_amt + nd_amt + prem))

    cur.executemany(
        """INSERT INTO gross (run_id, stream_no, emp_id, week_ending, paid_hrs,
                              ot_hrs, nd_hrs, st_amt, nd_amt, ot_prem_amt, gross_amt)
           VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)""", gross_rows)
    if late_rows:
        cur.executemany("INSERT INTO late_punch (run_id, punch_id, reason) "
                        "VALUES (%s,%s,%s)", late_rows)

    # mark the punches we have used
    cur.execute(
        """UPDATE punch p SET calc_run_id = %s
             FROM v_punch_stream v
            WHERE v.punch_id = p.punch_id AND v.stream_no = %s
              AND p.calc_run_id IS NULL AND p.work_date <= %s""",
        (a.run_id, a.stream, we))
    log.info("stream %d: punches marked calculated: %d", a.stream, cur.rowcount)
    conn.commit()
    log.info("stream %d complete. employees=%d exceptions=%d",
             a.stream, len(gross_rows), len(late_rows))


if __name__ == "__main__":
    try:
        main()
    except psycopg2.Error as e:
        log.error("database error: %s", e)
        sys.exit(16)
```

## PAY610\_v4.py

[Open the file](inputs/PAY610_v4.py) · Python code, 8 KB

```
#!/usr/bin/env python3
# ---------------------------------------------------------------------------
# PROGRAM   PAY610   Direct deposit (ACH) file build and transmit
# LIBRARY   /apps/pay/stage/26.07/PAY610.py            ** RELEASE 26.07 **
# OWNER     Application Systems - Payroll
#
# Builds one NACHA PPD credit file for the pay run, sends it to the bank and
# marks the payments sent.
#
# CHANGE HISTORY
#   v1   2018-01-08  R.Okafor   original
#   v2   2021-10-25  R.Okafor   savings accounts (tran code 32)
#   v3   2024-05-06  E.King     retry on dropped connection
#   v4   2026-06-19  E.King     CR-2310  move to KCB Connect. New host, key and
#                               company ID. Files logged in ACH_FILE. Payments
#                               are no longer marked on upload - they are marked
#                               when the bank's acknowledgement arrives, so a
#                               file the bank never took can be sent again.
#                               Entry description now a parameter.
#
# EXIT      0 ok    8 nothing to send    12 data error
#           16 db error    20 transmit error or no acknowledgement
# RESTART   rerun from the top. Payments stay 'R' until acknowledged, and each
#           build takes the next File ID Modifier, so reruns do not collide.
# ---------------------------------------------------------------------------
import argparse
import logging
import os
import sys
import time
from datetime import date, datetime
from decimal import Decimal
from pathlib import Path

import paramiko
import psycopg2

log = logging.getLogger("PAY610")
OUTDIR = Path(os.environ.get("ACH_OUT", "/data/outbound/ach"))
POLL_SECONDS = 15

BANK_RTN = "026099011"
BANK_NAME = "KNICKERBOCKER COML BANK"
COMPANY = "CORLEARS FACILITY SVCS"


class TransmitError(Exception):
    pass


def alnum(s, n):
    return str(s)[:n].ljust(n)


def num(v, n):
    s = str(int(v))
    if len(s) > n:
        raise ValueError(f"value {s} will not fit in {n} digits")
    return s.zfill(n)


def build(rows, pay_date, company_id, entry_desc, modifier, now):
    """rows: (pay_id, emp_id, name, rtn, acct, acct_type, net_amt).
    Returns (text, traces, entry_hash, total_cents)."""
    odfi = BANK_RTN[:8]
    recs, traces = [], []
    recs.append("101" + " " + BANK_RTN + alnum(company_id, 10)
                + now.strftime("%y%m%d%H%M") + modifier + "094" + "10" + "1"
                + alnum(BANK_NAME, 23) + alnum(COMPANY, 23) + " " * 8)
    recs.append("5" + "220" + alnum(COMPANY, 16) + " " * 20 + alnum(company_id, 10)
                + "PPD" + alnum(entry_desc, 10) + pay_date.strftime("%y%m%d")
                + pay_date.strftime("%y%m%d") + "   " + "1" + odfi + num(1, 7))
    hash_sum = total = 0
    for seq, (pay_id, emp_id, name, rtn, acct, acct_type, net) in enumerate(rows, 1):
        c = int(net * 100)
        trace = odfi + num(seq, 7)
        recs.append("6" + ("32" if acct_type == "S" else "22") + rtn[:8] + rtn[8]
                    + alnum(acct, 17) + num(c, 10) + alnum(emp_id, 15)
                    + alnum(name.upper(), 22) + "  " + "0" + trace)
        hash_sum += int(rtn[:8])
        total += c
        traces.append((trace, pay_id))
    entry_hash = num(hash_sum % 10 ** 10, 10)
    n = len(rows)
    recs.append("8" + "220" + num(n, 6) + entry_hash + num(0, 12) + num(total, 12)
                + alnum(company_id, 10) + " " * 19 + " " * 6 + odfi + num(1, 7))
    blocks = -(-(len(recs) + 1) // 10)
    recs.append("9" + num(1, 6) + num(blocks, 6) + num(n, 8) + entry_hash
                + num(0, 12) + num(total, 12) + " " * 39)
    while len(recs) % 10:
        recs.append("9" * 94)
    bad = [i for i, r in enumerate(recs, 1) if len(r) != 94]
    if bad:
        raise ValueError(f"record length error at line {bad[0]}")
    return "\r\n".join(recs) + "\r\n", traces, entry_hash, total


def connect(host, user, keyfile):
    t = paramiko.Transport((host, 22))
    t.connect(username=user, pkey=paramiko.Ed25519Key.from_private_key_file(keyfile))
    return paramiko.SFTPClient.from_transport(t)


def upload(sftp, local):
    """Write under a temporary name, then rename, so the bank never sees a
    part-written file."""
    tmp = f"/inbound/ach/{local.name}.tmp"
    sftp.put(str(local), tmp)
    if sftp.stat(tmp).st_size != local.stat().st_size:
        raise TransmitError("size mismatch after upload")
    sftp.rename(tmp, f"/inbound/ach/{local.name}")


def wait_for_ack(sftp, name, seconds):
    """Poll for the bank's acknowledgement. Returns its first line."""
    ack = f"/outbound/ack/{name}.ack"
    deadline = time.monotonic() + seconds
    while time.monotonic() < deadline:
        try:
            with sftp.open(ack) as f:
                return f.readline().strip()
        except FileNotFoundError:
            time.sleep(POLL_SECONDS)
    raise TransmitError(f"no acknowledgement for {name} after {seconds}s")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run-id", required=True, type=int)
    ap.add_argument("--host", required=True)
    ap.add_argument("--user", required=True)
    ap.add_argument("--keyfile", required=True)
    ap.add_argument("--origin", required=True, help="10-character company ID")
    ap.add_argument("--entry-desc", default="PAYROLL")
    ap.add_argument("--ack-wait", type=int, default=120, help="seconds")
    ap.add_argument("--no-send", action="store_true", help="build only")
    a = ap.parse_args()
    logging.basicConfig(level=logging.INFO,
                        format="%(asctime)s %(name)s %(levelname)s %(message)s")

    conn = psycopg2.connect(os.environ["PAY_DSN"])
    cur = conn.cursor()
    cur.execute(
        """SELECT pay_id, emp_id, emp_name, rtn, acct, acct_type, net_amt, pay_date
             FROM v_ach_ready WHERE run_id = %s ORDER BY emp_id""", (a.run_id,))
    rows = cur.fetchall()
    if not rows:
        log.warning("no direct deposits ready for run %s", a.run_id)
        return 8
    pay_date = rows[0][7]

    now = datetime.now()
    cur.execute("SELECT count(*) FROM ach_file WHERE file_date = %s", (now.date(),))
    modifier = chr(ord("A") + cur.fetchone()[0])
    text, traces, entry_hash, total = build(
        [r[:7] for r in rows], pay_date, a.origin, a.entry_desc, modifier, now)

    OUTDIR.mkdir(parents=True, exist_ok=True)
    local = OUTDIR / f"CFS_PPD_{now:%Y%m%d}_{modifier}.ach"
    local.write_text(text, newline="")
    cur.execute(
        """INSERT INTO ach_file (run_id, file_date, modifier, file_name, entry_count,
                                 entry_hash, credit_total, status)
           VALUES (%s,%s,%s,%s,%s,%s,%s,'BUILT') RETURNING ach_file_id""",
        (a.run_id, now.date(), modifier, local.name, len(rows), entry_hash,
         Decimal(total) / 100))
    file_id = cur.fetchone()[0]
    conn.commit()
    log.info("built %s entries=%d hash=%s credits=%.2f",
             local.name, len(rows), entry_hash, total / 100)
    if a.no_send:
        return 0

    try:
        sftp = connect(a.host, a.user, a.keyfile)
        upload(sftp, local)
        log.info("uploaded %s", local.name)
        ack = wait_for_ack(sftp, local.name, a.ack_wait)
    except (TransmitError, OSError, paramiko.SSHException) as e:
        log.error("%s", e)
        cur.execute("UPDATE ach_file SET status = 'NOACK' WHERE ach_file_id = %s",
                    (file_id,))
        conn.commit()
        return 20

    log.info("acknowledgement: %s", ack)
    if not ack.startswith("ACCEPTED"):
        cur.execute("UPDATE ach_file SET status = 'REJECTED' WHERE ach_file_id = %s",
                    (file_id,))
        conn.commit()
        return 12
    cur.execute("UPDATE ach_file SET status = 'ACKED' WHERE ach_file_id = %s",
                (file_id,))
    cur.executemany(
        """UPDATE payment SET status = 'S', ach_file_id = %s, trace_no = %s
            WHERE pay_id = %s""", [(file_id, t, p) for t, p in traces])
    conn.commit()
    log.info("PAY610 complete, %d payments marked sent", len(traces))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except psycopg2.Error as e:
        log.error("database error: %s", e)
        sys.exit(16)
```

## PAY900\_v1.py

[Open the file](inputs/PAY900_v1.py) · Python code, 2 KB

```
#!/usr/bin/env python3
# ---------------------------------------------------------------------------
# PROGRAM   PAY900   Punch history housekeeping
# LIBRARY   /apps/pay/stage/26.07/PAY900.py            ** RELEASE 26.07 **
# OWNER     Application Systems - Payroll
#
# Removes PUNCH rows older than the retention period. PUNCH has never been
# trimmed and holds everything back to the TimeGate go-live in October 2017.
#
# CHANGE HISTORY
#   v1   2026-06-05  E.King     CR-2291  new program
#
# EXIT      0 ok    16 db error
# RESTART   commits every --chunk rows; rerun any time
# ---------------------------------------------------------------------------
import argparse
import logging
import os
import sys
from datetime import date

import psycopg2

log = logging.getLogger("PAY900")


def months_back(d, n):
    y, m = divmod(d.year * 12 + d.month - 1 - n, 12)
    return date(y, m + 1, 1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--keep-months", type=int, default=36)
    ap.add_argument("--chunk", type=int, default=500_000)
    ap.add_argument("--report-only", action="store_true")
    a = ap.parse_args()
    logging.basicConfig(level=logging.INFO,
                        format="%(asctime)s %(name)s %(levelname)s %(message)s")

    cutoff = months_back(date.today(), a.keep_months)
    conn = psycopg2.connect(os.environ["PAY_DSN"])
    cur = conn.cursor()
    cur.execute("SELECT count(*) FROM punch WHERE work_date < %s", (cutoff,))
    log.info("rows with work date before %s: %d", cutoff, cur.fetchone()[0])
    conn.commit()
    if a.report_only:
        return

    total = 0
    while True:
        cur.execute(
            """DELETE FROM punch WHERE punch_id IN
                 (SELECT punch_id FROM punch WHERE work_date < %s LIMIT %s)""",
            (cutoff, a.chunk))
        n = cur.rowcount
        conn.commit()
        total += n
        if n == 0:
            break
        log.info("deleted %d, running total %d", n, total)
    log.info("PAY900 complete, %d rows removed", total)


if __name__ == "__main__":
    try:
        main()
    except psycopg2.Error as e:
        log.error("database error: %s", e)
        sys.exit(16)
```

## RFC-2026-0718\_release\_request.docx

[Open the file](inputs/RFC-2026-0718_release_request.docx) · Word document, 40 KB

#### Request for implementation: Release 26.07, Payroll night batch

| **Request no.**    | RFC-2026-0718                                                                                    |
|--------------------|--------------------------------------------------------------------------------------------------|
| **Submitted by**   | Ethan King, Lead Programmer, Payroll Systems. 10 July 2026, revised 14 July                      |
| **Window**         | Saturday 18 July 2026, 22:00 to Sunday 19 July, 06:00                                            |
| **First live use** | Pay run 2629, week ending Saturday 18 July. Batch night Tuesday 21 July, pay date Friday 24 July |
| **Systems**        | Payroll (PAYPROD). 14,183 employees paid in the last parallel week, 12,950 by direct deposit     |
| **Change board**   | Friday 17 July, 10:00                                                                            |

#### 1. What is in the release

| **CR**  | **Change**                                 | **Program or file**                           | **Requested by** | **Risk rating** |
|---------|--------------------------------------------|-----------------------------------------------|------------------|-----------------|
| CR-2291 | Trim punch history                         | PAY900 v1 (new)                               | E. McDonald      | Low             |
| CR-2304 | Load punches every two hours               | PAY310 v5                                     | G. Hall          | Low             |
| CR-2307 | Faster gross pay calculation, four streams | PAY420 v9                                     | E. King          | Medium          |
| CR-2310 | Direct deposit file to KCB Connect         | PAY610 v4                                     | J. Chavez        | Medium          |
| CR-2312 | Schema changes for the above               | schema_26.07_migration.sql                    | E. King          | Medium          |
| CR-2315 | Schedule changes for the above             | batch_operations.xlsx, sheet Schedule - 26.07 | E. King          | Low             |

System charts SC-2607, sheets 1 to 7, were redrawn by Bruce Taylor and are submitted for approval with the programs.

#### 2. Why, change by change

##### CR-2291 PAY900, trim punch history

PUNCH has never been trimmed. It holds about 60 million rows back to October 2017 and it slows every job that touches it. PAY900 keeps 36 months and deletes the rest. Three years is the federal retention period for payroll records (29 CFR 516.5), and time cards only need two. Reviewed with Payroll. Runs once by hand in the window and then monthly.

##### CR-2304 PAY310, punches every two hours

Today one file comes from TimeGate at night, so supervisors cannot see missing punches until the next morning. TimeGate will send a file every two hours, around the clock. Times arrive in UTC in place of New York time. Each file repeats the previous 48 hours. Payroll expects this to help with the 400 or so punches a week that reach us late from clocks that were off line. Those dribble in all day Monday, Tuesday and Wednesday.

##### CR-2307 PAY420, four streams

Gross pay takes three hours and three quarters now and gets longer every month. v9 splits the work into four streams that run side by side. It took 44 minutes in QA. Pay rules are not touched. Clock-change nights are paid on elapsed hours, which v8 does not do.

##### CR-2310 PAY610, KCB Connect

The bank is closing the old file service. v4 has the new host, key and company ID. It waits for the bank's acknowledgement before it marks the payments sent, which v3 could not do. Payroll also asked for a plainer description on employees' bank statements, so the description is now WKLY WAGES.

##### CR-2312 and CR-2315 Schema and schedule

One script and one schedule sheet cover all of the above.

#### 3. Why it goes in together

- The script is a single transaction. It cannot be half applied.

- PAY420 v9 and PAY310 v5 both need the new PUNCH columns.

- The KCB cut-off is 23:00. The direct deposit file now leaves at about midnight on Tuesday, so without the faster PAY420 we miss the cut-off on KCB Connect. PAY610 v4 therefore depends on PAY420 v9.

- There is no window on 25 July and the old bank service ends on the 27th.

#### 4. Implementation plan

| **Start** | **Step**                           | **Who**            | **Minutes** |
|-----------|------------------------------------|--------------------|-------------|
| Sat 22:00 | Full backup                        | E. McDonald        | 70          |
| 23:10     | PAY900 --keep-months 36            | E. McDonald        | 158         |
| Sun 01:48 | schema_26.07_migration.sql         | E. McDonald        | 153         |
| 04:21     | Deploy programs, load new schedule | E. King            | 15          |
| 04:36     | Smoke test                         | E. King, A. Rahman | 35          |
| 05:11     | Done. 49 minutes in hand           |                    |             |

#### 5. Back-out

If there is a problem, put the previous programs and schedule back from the library (15 minutes). The database changes only add to what is there, so they can stay and no restore is needed. Back-out is possible at any time, including after the first pay run.

#### 6. Testing

41 of 42 cases passed. See test_results_26.07.xlsx. D-118 (entry hash) is open and will be looked at after go-live.

#### 7. Sign-off

| **Role**                     | **Name**         | **Signed**             |
|------------------------------|------------------|------------------------|
| Lead programmer              | Ethan King       | 10 July                |
| Systems analyst (charts)     | Bruce Taylor     | 10 July                |
| QA                           | Anita Rahman     | 10 July, except PAY610 |
| Database and operations      | Eric McDonald    | 13 July                |
| Payroll                      | Guadalupe Hall   | 13 July                |
| Treasury                     | Josiah Chavez    | 14 July                |
| Manager, Application Systems | Andrew Whitfield |                        |

#### Comments on the request

**E. McDonald, 8 July, 15:22** PAY900 has to run first, I do not want to rewrite 60 million rows. Happy with the script otherwise.

**A. Rahman, 10 July, 11:05** I am holding my line on D-118. A control total that drops a digit should not go to a bank.

**E. King, 10 July, 11:40** The bank took the certification file yesterday so it cannot be that bad. After go-live.

**G. Hall, 13 July, 09:14** Three years is what our outside payroll consultant quoted too. Fine by me. Can we please not lose the two-hourly punches, my supervisors have been promised them for July.

**J. Chavez, 14 July, 10:30** KCB say again there is no extension past the 27th. Is everything of ours covered?

**E. King, 14 July, 10:52** Yes, that is CR-2310.

**B. Taylor, 14 July, 16:10** Charts match the design notes of 6 July. No changes since.

## SC-2607\_system\_charts.pdf

[Open the file](inputs/SC-2607_system_charts.pdf) · PDF, 59 KB

```
--- page 1 of 7 ---
Corlears Facility Services Corp.
Information Systems, Application Systems
Weekly night batch: as it runs today
Drawn: B. Taylor
Version 1, 22 June 2026
Release 26.07
RFC-2026-0718
SC-2607
Sheet 1 of 7
Weekly night batch: as it runs today
TimeGate file
nightly
PAY310 v4
Load punches, 23:30
PUNCH
Payroll closes edits
Tue 19:00
PAY420 v8
Gross pay, 19:30
GROSS
LATE_PUNCH
Payroll adjusts by hand
following day
PAY450 v6
Deductions
PAY500 v11
Net pay
PAYMENT
PAY610 v3
Direct deposit file
Bank, old service
ftps1.kcbfiles.com
PAY640 v7
Checks, issue file
GL710 v4
Ledger journal
Checks
1,233
TRS120 v2
Balances, 06:30
Treasury
cash position
Start times and durations are in the run history (batch_operations.xlsx).
PAY420 starts when Payroll closes edits. All jobs after it start on completion of the one before.

--- page 2 of 7 ---
Corlears Facility Services Corp.
Information Systems, Application Systems
Weekly night batch: proposed
Drawn: B. Taylor
Version 2, 6 July 2026
Release 26.07
RFC-2026-0718
SC-2607
Sheet 2 of 7
Weekly night batch: proposed
TimeGate files
every 2 hours, UTC
PAY310 v5
Load punches
PUNCH
PAY900 v1
Monthly trim
Archive
7 years
Payroll closes edits
Tue 19:00
All punches
loaded?
Yes
No, wait
PAY420A v9
Stream 1
PAY420B v9
Stream 2
PAY420C v9
Stream 3
PAY420D v9
Stream 4
all four complete
19:30
GROSS
LATE_PUNCH
PAY450 v6
Deductions
PAY500 v11
Net pay
PAYMENT
PAY610 v4
Direct deposit file
ACH_FILE
KCB Connect
connect.kcbankny.com
file
ack
PAY640 v7
Checks, issue file
GL710 v4
Ledger journal
Checks
issue file
TRS120 v2
Balances, 06:30
Treasury
cash position
BAI2
Changed or new in 26.07
Expected finish 21:30 Tuesday. All bank traffic by KCB Connect.

--- page 3 of 7 ---
Corlears Facility Services Corp.
Information Systems, Application Systems
PAY310 v5: punch load
Drawn: B. Taylor
Version 2, 6 July 2026
Release 26.07
RFC-2026-0718
SC-2607
Sheet 3 of 7
PAY310 v5: punch load
Every 2 hours
Files
waiting?
End, exit 0
Open next file
check header
Header
correct?
Exit 12 at end
No
Yes
No
Read row
UTC time, badge, in/out
Yes
Badge known,
values good?
Reject file
No
Insert into PUNCH
repeat on key: skip
Yes
PUNCH
End of file?
No
Commit
move file to done
Yes
Key: clock, employee, punch time.
Each file repeats the last 48 hours.
Loads run at even hours, day and night.

--- page 4 of 7 ---
Corlears Facility Services Corp.
Information Systems, Application Systems
PAY420 v9: gross pay in four streams
Drawn: B. Taylor
Version 2, 6 July 2026
Release 26.07
RFC-2026-0718
SC-2607
Sheet 4 of 7
PAY420 v9: gross pay in four streams
Start, 19:30
Split open punches
by employee number
(view V_PUNCH_STREAM)
PUNCH
Stream 1
read punches
Pair in and out
by employee
Price the week
overtime over 40
Write GROSS
one row each
Mark punches
used, commit
Stream 2
read punches
Pair in and out
by employee
Price the week
overtime over 40
Write GROSS
one row each
Mark punches
used, commit
Stream 3
read punches
Pair in and out
by employee
Price the week
overtime over 40
Write GROSS
one row each
Mark punches
used, commit
Stream 4
read punches
Pair in and out
by employee
Price the week
overtime over 40
Write GROSS
one row each
Mark punches
used, commit
All done
to PAY450
LATE_PUNCH
Punches for a week already paid, and punches with no partner, go to LATE_PUNCH for Payroll.
An employee's punches are all in one stream. A stream can be rerun alone.

--- page 5 of 7 ---
Corlears Facility Services Corp.
Information Systems, Application Systems
PAY610 v4: direct deposit file
Drawn: B. Taylor
Version 2, 6 July 2026
Release 26.07
RFC-2026-0718
SC-2607
Sheet 5 of 7
PAY610 v4: direct deposit file
After PAY500
Read payments ready
status R, direct deposit
Any found?
Exit 8
No
Build Nacha file
next File ID Modifier
Yes
ACH_FILE
Upload
to KCB Connect
Acknowledged
in time?
Accepted?
Yes
Stop. Operator calls bank
no resend until bank answers
No
Mark payments S
with trace number
Yes
Exit 12
No
End, exit 0
PAYMENT
Header and company ID: 1132904417
Service class 220, PPD credits

--- page 6 of 7 ---
Corlears Facility Services Corp.
Information Systems, Application Systems
PAY900 v1: trim punch history
Drawn: B. Taylor
Version 2, 6 July 2026
Release 26.07
RFC-2026-0718
SC-2607
Sheet 6 of 7
PAY900 v1: trim punch history
First Sunday, 02:00
Work out cutoff date
36 months back
Copy old rows
to archive tape
PUNCH archive
keep 7 years
Counts
agree?
Stop, page DBA
Delete old rows
500,000 at a time
PUNCH
End
No
Yes

--- page 7 of 7 ---
Corlears Facility Services Corp.
Information Systems, Application Systems
Programs and tables
Drawn: B. Taylor
Version 2, 6 July 2026
Release 26.07
RFC-2026-0718
SC-2607
Sheet 7 of 7
Programs and tables
Program
Changed in 26.07
PUNCH
GROSS
PAYMENT
Other tables and files
What it relies on
PAY310 v4 (today)
replaced
Insert
TimeGate nightly file
Writes New York time to PUNCH_TS; CALC_FLAG left to default N
PAY310 v5
Yes
Insert
EMPLOYEE read; TimeGate two-hourly files
Writes UTC; unique key on clock, employee, punch time
PAY420 v8 (today)
replaced
Read, update
Insert
ASSIGN, SITE read; LATE_PUNCH insert
CALC_FLAG; PUNCH_TS without zone
PAY420 v9
Yes
Read, update
Insert
ASSIGN, SITE read; LATE_PUNCH insert
CALC_RUN_ID; PUNCH_TS with zone; V_PUNCH_STREAM; GROSS.STREAM_NO
PAY450 v6
No
Read
Deduction tables; PAYWORK insert
Adds up all GROSS rows for the employee in the run
PAY500 v11
No
Insert
PAYWORK read
One PAYMENT row per employee, status R; names its columns
PAY610 v3 (today)
replaced
Read, update
EMPLOYEE, EMP_BANK read; bank file
Status R and method DD; sets S after upload; names its columns
PAY610 v4
Yes
Read, update
V_ACH_READY read; ACH_FILE insert, update; bank file,
acknowledgement
Status R and method DD through the view; sets S, ACH_FILE_ID and TRACE_NO
PAY640 v7
No
Read, update
EMPLOYEE read; check issue file to bank
Status R and method CK; sets S; names its columns
GL710 v4
No
Read
Read
Ledger interface file
Status S; names its columns
PAY900 v1
Yes
Delete
WORK_DATE
TRS120 v2
No
BAI2 file from bank; Treasury share
None in PAYPROD
```

## batch\_operations.xlsx

[Open the file](inputs/batch_operations.xlsx) · Excel workbook, 21 KB

**Sheet: Schedule - current**

| Payroll weekly night batch - schedule in production |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Exported from the scheduler 2026-07-13 by E. McDonald. All times New York. |   |   |   |   |   |   |   |   |
| Job | Program | Days | Not before | Predecessors | Parameters | Auto rerun (max / delay) | On final failure | Est. minutes |
| PAY310N | PAY310 v4 | Daily | 23:30 | (file watch) nightly TimeGate file | — | 2 / 5 min | Page on-call programmer | 20 |
| PAY420 | PAY420 v8 | Tue | 19:30 | PAYEDIT-CLOSE (Payroll closes edits 19:00) | --week-ending &amp;WE --run-id &amp;RUN | 0 | Page on-call programmer | 205 |
| PAY450 | PAY450 v6 | Tue |   | PAY420 | --run-id &amp;RUN | 1 / 5 min | Page on-call programmer | 33 |
| PAY500 | PAY500 v11 | Tue |   | PAY450 | --run-id &amp;RUN --pay-date &amp;PD | 1 / 5 min | Page on-call programmer | 19 |
| PAY610 | PAY610 v3 | Tue |   | PAY500 | --run-id &amp;RUN --host ftps1.kcbfiles.com --user CORLEARS01 --keyfile /secure/kcb\_old.key | 2 / 5 min | Page on-call programmer | 5 |
| PAY640 | PAY640 v7 | Tue |   | PAY610 | --run-id &amp;RUN --printer CHK02 --issue-host ftps1.kcbfiles.com --issue-dir /in/chkissue --user CORLEARS01 --keyfile /secure/kcb\_old.key | 1 / 5 min | Page operator | 25 |
| GL710 | GL710 v4 | Tue |   | PAY610 | --run-id &amp;RUN | 1 / 5 min | Page on-call programmer | 40 |
| DBBKUP | (dbadmin) | Daily | 04:30 | — | full; batch must be clear | 0 | Page DBA | 70 |
| TRS120 | TRS120 v2 | Mon-Fri | 06:30 | — | --host ftps1.kcbfiles.com --dir /out/bai2 --user CORLEARS01 --keyfile /secure/kcb\_old.key | 3 / 10 min | E-mail Treasury | 5 |

**Sheet: Schedule - 26.07**

| Payroll weekly night batch - schedule for release 26.07 (CR-2315) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Prepared by E. King 2026-07-07. Loads to the scheduler from this sheet on implementation night. |   |   |   |   |   |   |   |   |   |   |
| Job | Program | Days | Not before | Predecessors | Parameters | Auto rerun (max / delay) | On final failure | Est. minutes | Changed? | Comment |
| PAY310I | PAY310 v5 | Daily, every 2 hours from 00:00 | 00:00 | — | — | 2 / 5 min | Page on-call programmer | 6 | Y | Replaces PAY310N. CR-2304 |
| PAY420A | PAY420 v9 | Tue | 19:30 | PAYEDIT-CLOSE | --week-ending &amp;WE --run-id &amp;RUN --stream 1 | 1 / 5 min | Page on-call programmer | 40 | Y | CR-2307 |
| PAY420B | PAY420 v9 | Tue | 19:30 | PAYEDIT-CLOSE | --week-ending &amp;WE --run-id &amp;RUN --stream 2 | 1 / 5 min | Page on-call programmer | 40 | Y | CR-2307 |
| PAY420C | PAY420 v9 | Tue | 19:30 | PAYEDIT-CLOSE | --week-ending &amp;WE --run-id &amp;RUN --stream 3 | 1 / 5 min | Page on-call programmer | 40 | Y | CR-2307 |
| PAY420D | PAY420 v9 | Tue | 19:30 | PAYEDIT-CLOSE | --week-ending &amp;WE --run-id &amp;RUN --stream 4 | 1 / 5 min | Page on-call programmer | 40 | Y | CR-2307 |
| PAY450 | PAY450 v6 | Tue |   | PAY420D | --run-id &amp;RUN | 1 / 5 min | Page on-call programmer | 33 | Y | Predecessor was PAY420 |
| PAY500 | PAY500 v11 | Tue |   | PAY450 | --run-id &amp;RUN --pay-date &amp;PD | 1 / 5 min | Page on-call programmer | 19 | N |   |
| PAY610 | PAY610 v4 | Tue |   | PAY500 | --run-id &amp;RUN --host connect.kcbankny.com --user CFSPAY --keyfile /secure/kcb\_connect.key --origin 1132904417 --entry-desc "WKLY WAGES" --ack-wait 120 | 2 / 5 min | Page on-call programmer | 5 | Y | Host, user, key, origin, description. CR-2310 |
| PAY640 | PAY640 v7 | Tue |   | PAY610 | --run-id &amp;RUN --printer CHK02 --issue-host ftps1.kcbfiles.com --issue-dir /in/chkissue --user CORLEARS01 --keyfile /secure/kcb\_old.key | 1 / 5 min | Page operator | 25 | N |   |
| GL710 | GL710 v4 | Tue |   | PAY610 | --run-id &amp;RUN | 1 / 5 min | Page on-call programmer | 40 | N |   |
| PAY900 | PAY900 v1 | First Sunday of month; first run by hand in the 18 July window | 02:00 | — | --keep-months 36 | 1 / 30 min | Page DBA | 160 | Y | New. CR-2291. About 10 min a month after the first run |
| DBBKUP | (dbadmin) | Daily | 04:30 | — | full; batch must be clear | 0 | Page DBA | 70 | N |   |
| TRS120 | TRS120 v2 | Mon-Fri | 06:30 | — | --host ftps1.kcbfiles.com --dir /out/bai2 --user CORLEARS01 --keyfile /secure/kcb\_old.key | 3 / 10 min | E-mail Treasury | 5 | N |   |

**Sheet: Scheduler terms**

| How the scheduler reads these sheets |   |
|---|---|
| Term | Meaning |
| &amp;RUN, &amp;WE, &amp;PD | Pay run number, week-ending date (Saturday), pay date (Friday). Set by PAYEDIT-CLOSE. |
| Not before | Job is held until this time even when its predecessors are done. Blank = runs as soon as predecessors are done. A time earlier than the start of the night stream means the following morning. |
| Predecessors | Job starts when every listed job has ended with exit code 0 or 8. |
| Auto rerun | Any exit code other than 0 or 8 is a failure. The scheduler resubmits the job with the same parameters after the delay, up to the maximum. Nobody is paged until the last rerun has failed. |
| Job lock | Not in use on any payroll job. (Two jobs naming the same lock will not run together.) |
| Batch night | Tuesday stream: Tue 19:30 until DBBKUP at 04:30 Wed. GL710 and PAY640 must be off before 04:30. Check courier collects at 06:00 Wed. |

**Sheet: Run history 2026**

| Tuesday night stream - start and end times, 6 January to 14 July 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Scheduler log extract. Daily jobs not shown. PAY310N ends about 23:50 each night. |   |   |   |   |   |   |   |
| Job | Run | Start | End | Minutes | Attempt | Exit | Operator note |
| PAY420 | 2601 | 2026-01-06 19:30 | 2026-01-06 22:47 | 197 | 1 | 0 |   |
| PAY450 | 2601 | 2026-01-06 22:47 | 2026-01-06 23:19 | 32 | 1 | 0 |   |
| PAY500 | 2601 | 2026-01-06 23:19 | 2026-01-06 23:38 | 19 | 1 | 0 |   |
| PAY610 | 2601 | 2026-01-06 23:39 | 2026-01-06 23:43 | 4 | 1 | 0 |   |
| PAY640 | 2601 | 2026-01-06 23:43 | 2026-01-07 00:09 | 26 | 1 | 0 |   |
| GL710 | 2601 | 2026-01-06 23:44 | 2026-01-07 00:28 | 44 | 1 | 0 |   |
| PAY420 | 2602 | 2026-01-13 19:30 | 2026-01-13 22:42 | 192 | 1 | 0 |   |
| PAY450 | 2602 | 2026-01-13 22:42 | 2026-01-13 23:15 | 33 | 1 | 0 |   |
| PAY500 | 2602 | 2026-01-13 23:15 | 2026-01-13 23:35 | 20 | 1 | 0 |   |
| PAY610 | 2602 | 2026-01-13 23:35 | 2026-01-13 23:39 | 4 | 1 | 0 |   |
| PAY640 | 2602 | 2026-01-13 23:40 | 2026-01-14 00:08 | 28 | 1 | 0 |   |
| GL710 | 2602 | 2026-01-13 23:40 | 2026-01-14 00:18 | 38 | 1 | 0 |   |
| PAY420 | 2603 | 2026-01-20 19:30 | 2026-01-20 22:46 | 196 | 1 | 0 |   |
| PAY450 | 2603 | 2026-01-20 22:47 | 2026-01-20 23:20 | 33 | 1 | 0 |   |
| PAY500 | 2603 | 2026-01-20 23:21 | 2026-01-20 23:41 | 20 | 1 | 0 |   |
| PAY610 | 2603 | 2026-01-20 23:41 | 2026-01-20 23:45 | 4 | 1 | 0 |   |
| PAY640 | 2603 | 2026-01-20 23:45 | 2026-01-21 00:07 | 22 | 1 | 0 |   |
| GL710 | 2603 | 2026-01-20 23:45 | 2026-01-21 00:24 | 39 | 1 | 0 |   |
| PAY420 | 2604 | 2026-01-27 19:30 | 2026-01-27 22:50 | 200 | 1 | 0 |   |
| PAY450 | 2604 | 2026-01-27 22:51 | 2026-01-27 23:28 | 37 | 1 | 0 |   |
| PAY500 | 2604 | 2026-01-27 23:29 | 2026-01-27 23:50 | 21 | 1 | 0 |   |
| PAY610 | 2604 | 2026-01-27 23:51 | 2026-01-27 23:53 | 2 | 1 | 20 | connection reset by bank host before upload |
| PAY610 | 2604 | 2026-01-27 23:58 | 2026-01-28 00:01 | 3 | 2 | 0 | auto rerun |
| PAY640 | 2604 | 2026-01-28 00:01 | 2026-01-28 00:29 | 28 | 1 | 0 |   |
| GL710 | 2604 | 2026-01-28 00:02 | 2026-01-28 00:41 | 39 | 1 | 0 |   |
| PAY420 | 2605 | 2026-02-03 19:30 | 2026-02-03 22:48 | 198 | 1 | 0 |   |
| PAY450 | 2605 | 2026-02-03 22:48 | 2026-02-03 23:24 | 36 | 1 | 0 |   |
| PAY500 | 2605 | 2026-02-03 23:24 | 2026-02-03 23:45 | 21 | 1 | 0 |   |
| PAY610 | 2605 | 2026-02-03 23:45 | 2026-02-03 23:50 | 5 | 1 | 0 |   |
| PAY640 | 2605 | 2026-02-03 23:51 | 2026-02-04 00:18 | 27 | 1 | 0 |   |
| GL710 | 2605 | 2026-02-03 23:51 | 2026-02-04 00:28 | 37 | 1 | 0 |   |
| PAY420 | 2606 | 2026-02-10 19:30 | 2026-02-10 22:39 | 189 | 1 | 0 |   |
| PAY450 | 2606 | 2026-02-10 22:40 | 2026-02-10 23:17 | 37 | 1 | 0 |   |
| PAY500 | 2606 | 2026-02-10 23:17 | 2026-02-10 23:37 | 20 | 1 | 0 |   |
| PAY610 | 2606 | 2026-02-10 23:38 | 2026-02-10 23:42 | 4 | 1 | 0 |   |
| PAY640 | 2606 | 2026-02-10 23:42 | 2026-02-11 00:08 | 26 | 1 | 0 |   |
| GL710 | 2606 | 2026-02-10 23:43 | 2026-02-11 00:25 | 42 | 1 | 0 |   |
| PAY420 | 2607 | 2026-02-17 19:30 | 2026-02-17 22:49 | 199 | 1 | 0 |   |
| PAY450 | 2607 | 2026-02-17 22:50 | 2026-02-17 23:19 | 29 | 1 | 0 |   |
| PAY500 | 2607 | 2026-02-17 23:19 | 2026-02-17 23:36 | 17 | 1 | 0 |   |
| PAY610 | 2607 | 2026-02-17 23:37 | 2026-02-17 23:40 | 3 | 1 | 0 |   |
| PAY640 | 2607 | 2026-02-17 23:41 | 2026-02-18 00:05 | 24 | 1 | 0 |   |
| GL710 | 2607 | 2026-02-17 23:41 | 2026-02-18 00:18 | 37 | 1 | 0 |   |
| PAY420 | 2608 | 2026-02-24 19:30 | 2026-02-24 22:41 | 191 | 1 | 0 |   |
| PAY450 | 2608 | 2026-02-24 22:42 | 2026-02-24 23:19 | 37 | 1 | 0 |   |
| PAY500 | 2608 | 2026-02-24 23:20 | 2026-02-24 23:40 | 20 | 1 | 0 |   |
| PAY610 | 2608 | 2026-02-24 23:40 | 2026-02-24 23:46 | 6 | 1 | 0 |   |
| PAY640 | 2608 | 2026-02-24 23:47 | 2026-02-25 00:14 | 27 | 1 | 0 |   |
| GL710 | 2608 | 2026-02-24 23:46 | 2026-02-25 00:24 | 38 | 1 | 0 |   |
| PAY420 | 2609 | 2026-03-03 19:30 | 2026-03-03 22:51 | 201 | 1 | 0 |   |
| PAY450 | 2609 | 2026-03-03 22:52 | 2026-03-03 23:26 | 34 | 1 | 0 |   |
| PAY500 | 2609 | 2026-03-03 23:27 | 2026-03-03 23:48 | 21 | 1 | 0 |   |
| PAY610 | 2609 | 2026-03-03 23:48 | 2026-03-03 23:51 | 3 | 1 | 0 |   |
| PAY640 | 2609 | 2026-03-03 23:52 | 2026-03-04 00:15 | 23 | 1 | 0 |   |
| GL710 | 2609 | 2026-03-03 23:51 | 2026-03-04 00:27 | 36 | 1 | 0 |   |
| PAY420 | 2610 | 2026-03-10 19:30 | 2026-03-10 22:55 | 205 | 1 | 0 |   |
| PAY450 | 2610 | 2026-03-10 22:55 | 2026-03-10 23:25 | 30 | 1 | 0 |   |

… (117 more rows in the original file)

**Sheet: PUNCH statistics**

| PUNCH table - rows by work date |   |   |   |
|---|---|---|---|
| E. McDonald, production, 2026-07-13. Other tables: PAYMENT 5.9 million rows, GROSS 6.1 million, LATE\_PUNCH 61 thousand. |   |   |   |
| Both repeats were found after the pay run and corrected in pay at the time. The rows themselves were left alone. |   |   |   |
| Work date | Rows | Repeated keys (same clock, employee, punch time) | DBA note |
| 2017 Q4 | 1813640 | 0 |   |
| 2018 H1 | 3523700 | 0 |   |
| 2018 H2 | 3582020 | 0 |   |
| 2019 H1 | 3601654 | 0 |   |
| 2019 H2 | 3626774 | 0 |   |
| 2020 H1 | 2942314 | 0 |   |
| 2020 H2 | 2713977 | 0 |   |
| 2021 H1 | 3070928 | 11284 | March 2021 outage, nightly files loaded twice (14-19 March) |
| 2021 H2 | 3292845 | 0 |   |
| 2022 H1 | 3413130 | 0 |   |
| 2022 H2 | 3461370 | 2906 | 2 December 2022 file sent twice by TimeGate |
| 2023 H1 | 3497877 | 0 |   |
| 2023 H2 | 3551423 | 0 |   |
| 2024 H1 | 3571461 | 0 |   |
| 2024 H2 | 3604180 | 0 |   |
| 2025 H1 | 3582138 | 0 |   |
| 2025 H2 | 3629378 | 0 |   |
| 2026 H1 | 3605496 | 0 |   |
| 2026 July to 12th | 244843 | 0 |   |
| Total | 60329148 | 14190 |   |

**Sheet: Change windows**

| Production change windows, July to September 2026 |   |   |
|---|---|---|
| Payroll systems change only in a window. Outside one: break-fix only, approved by the VP, Information Systems. |   |   |
| Window | Status | Booked / reason |
| Sat 11 Jul 22:00 - Sun 12 Jul 06:00 | CLOSED | Second-quarter close |
| Sat 18 Jul 22:00 - Sun 19 Jul 06:00 | OPEN, 8 hours | Release 26.07 (payroll). Nothing else booked |
| Sat 25 Jul 22:00 - Sun 26 Jul 06:00 | CLOSED | Hudson Street machine room, UPS replacement. All servers down Sat 16:00 to Sun 14:00. Contractor and permit fixed |
| Sat 1 Aug 22:00 - Sun 2 Aug 06:00 | OPEN, 8 hours | Programs and schedule only. No database changes (storage firmware) |
| Sat 8 Aug 22:00 - Sun 9 Aug 06:00 | OPEN, 8 hours | Free |
| Sat 22 Aug 20:00 - Sun 23 Aug 08:00 | OPEN, 12 hours | Extended window. Free |
| Sat 5 Sep - Mon 7 Sep | CLOSED | Labor Day |

**Sheet: DBA timings**

| Measured times, production hardware |   |   |
|---|---|---|
| Activity | Minutes | Source |
| Full backup, PAYPROD | 70 | Average of last 6 |
| Full restore, PAYPROD, to point of backup | 185 | May 2026 recovery drill |
| Deploy programs and schedule | 15 |   |
| Smoke test, payroll menu and one dummy run | 35 |   |

## schema\_26.07\_migration.sql

[Open the file](inputs/schema_26.07_migration.sql) · SQL code, 4 KB

```
-- =====================================================================
-- RELEASE 26.07  -  payroll schema changes            CR-2312
-- Author  E.King        Reviewed  E.McDonald 2026-07-02
-- Run as  PAY_DDL       psql -v ON_ERROR_STOP=1 -f schema_26.07_migration.sql
-- Run AFTER PAY900 has completed.
-- One transaction: it all goes in or none of it does.
-- =====================================================================
BEGIN;

-- ---------------------------------------------------------------------
-- SECTION A   Bank transmission                             CR-2310
-- ---------------------------------------------------------------------
-- A1
CREATE TABLE ach_file (
    ach_file_id  bigserial PRIMARY KEY,
    run_id       integer NOT NULL,
    file_date    date NOT NULL,
    modifier     char(1) NOT NULL,
    file_name    varchar(60) NOT NULL,
    entry_count  integer NOT NULL,
    entry_hash   char(10) NOT NULL,
    credit_total numeric(14,2) NOT NULL,
    status       varchar(8) NOT NULL
                 CHECK (status IN ('BUILT','ACKED','NOACK','REJECTED')),
    created_at   timestamptz NOT NULL DEFAULT now(),
    UNIQUE (file_date, modifier)
);

-- A2
ALTER TABLE payment
    ADD COLUMN ach_file_id bigint REFERENCES ach_file,
    ADD COLUMN trace_no    char(15);

-- A3
CREATE INDEX ix_payment_ready ON payment (run_id, method) WHERE status = 'R';

-- ---------------------------------------------------------------------
-- SECTION B   Punch table                          CR-2304, CR-2307
-- ---------------------------------------------------------------------
-- B1  which run used the punch, in place of the Y/N flag
ALTER TABLE punch ADD COLUMN calc_run_id integer;

-- B2  history counts as used by run 0
UPDATE punch SET calc_run_id = 0 WHERE calc_flag = 'Y';

-- B3  TimeGate sends UTC from July. Make the column zone-aware.
ALTER TABLE punch
    ALTER COLUMN punch_ts TYPE timestamptz USING punch_ts AT TIME ZONE 'UTC';

-- B4
ALTER TABLE punch DROP COLUMN calc_flag;

-- B5  lets PAY310 v5 drop repeated punches
CREATE UNIQUE INDEX ux_punch_key ON punch (clock_id, emp_id, punch_ts);

-- B6
CREATE INDEX ix_punch_open ON punch (work_date) WHERE calc_run_id IS NULL;

-- ---------------------------------------------------------------------
-- SECTION C   Calculation streams and views                 CR-2307
-- ---------------------------------------------------------------------
-- C1  D-104: streams were colliding on (run_id, emp_id)
ALTER TABLE gross DROP CONSTRAINT gross_pkey;
ALTER TABLE gross ADD COLUMN stream_no smallint;
UPDATE gross SET stream_no = 0;
ALTER TABLE gross ALTER COLUMN stream_no SET NOT NULL;
ALTER TABLE gross ADD PRIMARY KEY (run_id, stream_no, emp_id);

-- C2  share of the work for each stream
CREATE VIEW v_punch_stream AS
SELECT p.punch_id, p.emp_id, p.site_id, p.punch_ts, p.io, p.work_date,
       p.calc_run_id,
       MOD(p.site_id, 4) + 1 AS stream_no
  FROM punch p;

-- C3
CREATE VIEW v_ach_ready AS
SELECT p.pay_id, p.run_id, p.emp_id,
       e.last_name || ' ' || e.first_name AS emp_name,
       b.rtn, b.acct, b.acct_type, p.net_amt, p.pay_date
  FROM payment  p
  JOIN employee e ON e.emp_id = p.emp_id
  JOIN emp_bank b ON b.emp_id = p.emp_id
 WHERE p.method = 'DD'
   AND p.status = 'R';

-- ---------------------------------------------------------------------
-- SECTION D   Grants
-- ---------------------------------------------------------------------
-- D1
GRANT SELECT, INSERT, UPDATE ON ach_file TO paybatch;
GRANT USAGE ON SEQUENCE ach_file_ach_file_id_seq TO paybatch;
-- D2
GRANT SELECT ON v_punch_stream, v_ach_ready TO paybatch;

COMMIT;
```

## schema\_current.sql

[Open the file](inputs/schema_current.sql) · SQL code, 3 KB

```
-- =====================================================================
-- PAYPROD - payroll schema as it stands in production
-- Extracted 2026-07-13 06:12 by E.McDonald  (PostgreSQL 15.12)
-- Tables and indexes used by the weekly night batch only.
-- Batch programs sign on as PAYBATCH. DDL is run as PAY_DDL.
-- Database time zone setting: America/New_York. Isolation: default.
-- =====================================================================

CREATE TABLE employee (
    emp_id      integer PRIMARY KEY,          -- badge number
    last_name   varchar(30) NOT NULL,
    first_name  varchar(20) NOT NULL,
    home_dist   smallint NOT NULL,
    job_code    char(3) NOT NULL,             -- CLN cleaner, GRD guard, ENG engineer, POR porter
    hire_dt     date NOT NULL,
    term_dt     date
);

CREATE TABLE site (
    site_id     integer PRIMARY KEY,          -- building
    site_name   varchar(60) NOT NULL,
    district_no smallint NOT NULL,
    meal_min    smallint NOT NULL DEFAULT 30  -- unpaid meal, minutes
);

CREATE TABLE assign (                         -- an employee may hold several
    emp_id      integer NOT NULL REFERENCES employee,
    site_id     integer NOT NULL REFERENCES site,
    eff_dt      date NOT NULL,
    rate        numeric(8,4) NOT NULL,
    PRIMARY KEY (emp_id, site_id, eff_dt)
);

CREATE SEQUENCE load_batch_seq START 41200;

CREATE TABLE punch (
    punch_id    bigserial PRIMARY KEY,
    clock_id    integer NOT NULL,
    site_id     integer NOT NULL REFERENCES site,
    emp_id      integer NOT NULL REFERENCES employee,
    punch_ts    timestamp NOT NULL,           -- wall clock at the building
    io          char(1) NOT NULL CHECK (io IN ('I','O')),
    work_date   date NOT NULL,                -- date the shift started
    load_batch  integer NOT NULL,
    calc_flag   char(1) NOT NULL DEFAULT 'N'  -- 'Y' once PAY420 has used it
);
CREATE INDEX ix_punch_workdate ON punch (work_date);
CREATE INDEX ix_punch_emp      ON punch (emp_id, work_date);

CREATE TABLE late_punch (                     -- worked by hand in Payroll
    run_id      integer NOT NULL,
    punch_id    bigint NOT NULL,
    reason      varchar(10) NOT NULL,
    cleared_by  varchar(30),
    cleared_at  timestamp
);

CREATE TABLE gross (
    run_id      integer NOT NULL,
    emp_id      integer NOT NULL REFERENCES employee,
    week_ending date NOT NULL,
    paid_hrs    numeric(6,2) NOT NULL,
    ot_hrs      numeric(6,2) NOT NULL,
    nd_hrs      numeric(6,2) NOT NULL,
    st_amt      numeric(10,2) NOT NULL,
    nd_amt      numeric(10,2) NOT NULL,
    ot_prem_amt numeric(10,2) NOT NULL,
    gross_amt   numeric(10,2) NOT NULL,
    PRIMARY KEY (run_id, emp_id)
);

CREATE TABLE emp_bank (                       -- one account per employee
    emp_id      integer PRIMARY KEY REFERENCES employee,
    rtn         char(9) NOT NULL,
    acct        varchar(17) NOT NULL,
    acct_type   char(1) NOT NULL CHECK (acct_type IN ('C','S')),
    changed_at  timestamp NOT NULL
);

CREATE TABLE payment (                        -- written by PAY500
    pay_id      bigserial PRIMARY KEY,
    run_id      integer NOT NULL,
    emp_id      integer NOT NULL REFERENCES employee,
    method      char(2) NOT NULL CHECK (method IN ('DD','CK')),
    net_amt     numeric(10,2) NOT NULL,
    pay_date    date NOT NULL,
    status      char(1) NOT NULL DEFAULT 'R'  -- R ready, S sent/printed, V void
                CHECK (status IN ('R','S','V')),
    UNIQUE (run_id, emp_id)
);
```

## test\_results\_26.07.xlsx

[Open the file](inputs/test_results_26.07.xlsx) · Excel workbook, 151 KB

**Sheet: Summary**

| Release 26.07 - QA test report |   |
|---|---|
| Item | Result |
| Prepared by | Anita Rahman, QA. 10 July 2026 |
| Test cases run | 42 |
| Passed | 41 |
| Failed | 1 |
| Defects open | D-113 (severity 4), D-118 (severity 1) |
| Parallel calculation | Hours agree to the quarter hour. Gross pay within tolerance. |
| QA position | Recommended for production, except PAY610 (D-118). |

**Sheet: Cases**

| Test cases |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Case | Program | Test | Expected | Actual | Result | Tester | Date |
| T01 | PAY310 | Load one file, 2,114 punches | 2,114 added | 2,114 added | Pass | A. Rahman | 2026-07-01 |
| T02 | PAY310 | Load the same file again | 0 added | 0 added, 2,114 already held | Pass | A. Rahman | 2026-07-01 |
| T03 | PAY310 | Two files overlapping by 48 hours | Each punch held once | Each punch held once | Pass | A. Rahman | 2026-07-01 |
| T04 | PAY310 | File with wrong header | Exit 12, file left in place | As expected | Pass | A. Rahman | 2026-07-01 |
| T05 | PAY310 | Unknown badge | Row to reject file, rest loaded | As expected | Pass | A. Rahman | 2026-07-01 |
| T06 | PAY310 | No file waiting | Exit 0 | Exit 0 | Pass | A. Rahman | 2026-07-01 |
| T07 | PAY310 | Overnight shift, in 22:00 out 06:00 New York | Work date is the start date | As expected | Pass | A. Rahman | 2026-07-01 |
| T08 | PAY310 | 13 files in a row (one day's worth) | All loaded, no repeats | 28,116 added, 0 repeats | Pass | A. Rahman | 2026-07-01 |
| T09 | PAY310 | Kill job half way through a file, rerun | No loss, no repeats | As expected | Pass | A. Rahman | 2026-07-01 |
| T10 | PAY420 | One employee, 5 shifts of 7.5 hours, one rate | 37.50 hours, no overtime | As expected | Pass | A. Rahman | 2026-07-01 |
| T11 | PAY420 | One employee, 6 guard shifts, one building | 45.00 hours, 5.00 overtime | As expected | Pass | A. Rahman | 2026-07-01 |
| T12 | PAY420 | One employee, two rates in the week, one building, 43 hours | Premium on weighted average | As expected | Pass | A. Rahman | 2026-07-01 |
| T13 | PAY420 | Night hours, shift 17:00 to 01:00 | 3.00 night hours | 3.00 | Pass | A. Rahman | 2026-07-01 |
| T14 | PAY420 | Night hours, shift 00:00 to 08:00 | 6.00 night hours | 6.00 | Pass | A. Rahman | 2026-07-01 |
| T15 | PAY420 | Fall clock change, shift 22:00 to 06:00 on 1 Nov 2025 | 9 elapsed hours less meal | 8.50 | Pass | A. Rahman | 2026-07-01 |
| T16 | PAY420 | Missing out punch | To LATE\_PUNCH as UNPAIRED | As expected | Pass | A. Rahman | 2026-07-01 |
| T17 | PAY420 | Punch for a week already paid | To LATE\_PUNCH as LATE | As expected | Pass | A. Rahman | 2026-07-01 |
| T18 | PAY420 | No rate on file | Exit 12 | Exit 12 | Pass | A. Rahman | 2026-07-01 |
| T19 | PAY420 | Four streams started together | All end 0, no key errors | All end 0 (after D-104) | Pass | A. Rahman | 2026-06-30 |
| T20 | PAY420 | Kill stream 3, rerun stream 3 only | Same totals as clean run | Same totals | Pass | A. Rahman | 2026-07-01 |
| T21 | PAY420 | Every punch used once across the four streams | 139,461 marked | 139,461 marked | Pass | A. Rahman | 2026-07-01 |
| T22 | PAY420 | Full parallel against production, week ending 27 June | Within tolerance | See Parallel tab | Pass | A. Rahman | 2026-07-01 |
| T23 | PAY420 | Elapsed time, four streams | Under 60 min | 44 min, longest stream (A 36, B 44, C 42, D 41) | Pass | A. Rahman | 2026-07-01 |
| T24 | PAY610 | File layout, every record 94 characters, blocked in tens | Valid | Valid | Pass | A. Rahman | 2026-07-02 |
| T25 | PAY610 | Entry count and credit total agree to PAYMENT | 12,950 and 10,077,475.15 | Agree | Pass | A. Rahman | 2026-07-02 |
| T26 | PAY610 | Entry hash equals the sum of the 8-digit bank numbers | 32183107898 | 2183107898 | FAIL | A. Rahman | 2026-07-02 |
| T27 | PAY610 | Savings account | Transaction code 32 | 32 | Pass | A. Rahman | 2026-07-02 |
| T28 | PAY610 | Send to simulator, wait for acknowledgement | Payments marked S | 12,950 marked S. Acknowledgement found on the first poll | Pass | A. Rahman | 2026-07-02 |
| T29 | PAY610 | Simulator rejects file | Exit 12, payments stay R | As expected | Pass | A. Rahman | 2026-07-02 |
| T30 | PAY610 | Connection refused before upload, then rerun | Second file goes, payments marked once | Modifier B accepted, 12,950 marked | Pass | A. Rahman | 2026-07-02 |
| T31 | PAY610 | Second run when nothing is ready | Exit 8 | Exit 8 | Pass | A. Rahman | 2026-07-02 |
| T32 | PAY610 | Entry description set by parameter | WKLY WAGES in batch header | As expected | Pass | A. Rahman | 2026-07-02 |
| T33 | PAY610 | Bank certification, 25 test entries | Accepted by KCB Connect | Built with --no-send, uploaded by hand 14:02, acknowledgement found 14:13, ACCEPTED | Pass | J. Chavez | 2026-07-09 |
| T34 | PAY900 | --report-only | Counts, deletes nothing | As expected | Pass | A. Rahman | 2026-06-29 |
| T35 | PAY900 | --keep-months 36 | Nothing left before 1 June 2023 | Oldest work date 2023-06-01 | Pass | A. Rahman | 2026-06-29 |
| T36 | PAY900 | Kill and rerun | Carries on from last commit | As expected | Pass | A. Rahman | 2026-06-29 |
| T37 | Schema | Migration script on QA | No errors | No errors | Pass | E. McDonald | 2026-06-30 |
| T38 | PAY450 | Reads GROSS with more than one row per employee | Rows summed | As expected | Pass | A. Rahman | 2026-07-02 |
| T39 | PAY500 | Runs on new schema | Same count as employees paid | 14,183 | Pass | A. Rahman | 2026-07-02 |
| T40 | PAY640 | Runs on new schema | 1,233 checks | 1,233 | Pass | A. Rahman | 2026-07-02 |
| T41 | GL710 | Runs on new schema | Balanced journal | Balanced | Pass | A. Rahman | 2026-07-02 |
| T42 | Schedule | Load proposed schedule to QA scheduler | No syntax errors | No syntax errors. Jobs not run from it | Pass | E. King | 2026-07-07 |

**Sheet: Parallel**

| Parallel calculation, week ending 27 June 2026: production (v8, run 2626) against QA (v9) |   |   |   |   |   |
|---|---|---|---|---|---|
| Difference in gross put down to rounding: each stream rounds its own rows to the cent. Agreed with E. King 2 July. AR |   |   |   |   |   |
| Control | v8 production | v9 QA | Difference | Tolerance | Result |
| Employees paid | 14183 | 14183 | 0 | 0 | Pass |
| GROSS rows written | 14183 | 14865 | 682 | — | Information only |
| Paid hours | 519160 | 519160 | 0 | 0.00 | Pass |
| Night hours | 171896 | 171896 | 0 | 0.00 | Pass |
| Exceptions to LATE\_PUNCH | 159 | 159 | 0 | 0 | Pass |
| Gross pay, \$ | 15,402,053.81 | 15,335,520.22 | -66533.6 | 0.50% | Pass, 0.43% |

**Sheet: District 14 pay**

| District 14 - pay by employee, v8 and v9 (home district 14, week ending 27 June) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Sample pulled for Payroll to look over. G. Hall has a copy. |   |   |   |   |   |   |   |   |
| Employee | Name | Job | v8 paid hours | v8 overtime hours | v8 gross | v9 paid hours | v9 overtime hours | v9 gross |
| 20445 | Mendez, O | CLN | 37.5 | 0 | 1182.25 | 37.5 | 0 | 1182.25 |
| 20455 | Duran, E | CLN | 37.25 | 0 | 1057.9 | 37.25 | 0 | 1057.9 |
| 20555 | Rosario, K | CLN | 37.25 | 0 | 1070.65 | 37.25 | 0 | 1070.65 |
| 20602 | Kowalski, J | POR | 37.5 | 0 | 1092.75 | 37.5 | 0 | 1092.75 |
| 20645 | Henry, L | CLN | 37 | 0 | 1132.94 | 37 | 0 | 1132.94 |
| 20699 | Baptiste, M | CLN | 37.75 | 0 | 1155.91 | 37.75 | 0 | 1155.91 |
| 20718 | Kim, S | POR | 37.75 | 0 | 1100.04 | 37.75 | 0 | 1100.04 |
| 20884 | Grant, J | CLN | 37.5 | 0 | 1161 | 37.5 | 0 | 1161 |
| 20895 | Vasquez, A | CLN | 37.25 | 0 | 1070.65 | 37.25 | 0 | 1070.65 |
| 20935 | Medina, C | GRD | 44.75 | 4.75 | 976.81 | 44.75 | 4.75 | 976.81 |
| 21073 | Campbell, L | CLN | 43.5 | 3.5 | 1385.56 | 43.5 | 0 | 1331.97 |
| 21107 | Hernandez, Y | POR | 37.5 | 0 | 1092.75 | 37.5 | 0 | 1092.75 |
| 21207 | Ivanov, D | CLN | 37.5 | 0 | 1137.13 | 37.5 | 0 | 1137.13 |
| 21230 | Morales, P | GRD | 37.5 | 0 | 822.38 | 37.5 | 0 | 822.38 |
| 21482 | Gjoni, M | POR | 22.5 | 0 | 655.65 | 22.5 | 0 | 655.65 |
| 21485 | Kowalski, N | CLN | 37.5 | 0 | 1161 | 37.5 | 0 | 1161 |
| 21558 | Rivera, E | GRD | 45.25 | 5.25 | 1217.28 | 45.25 | 5.25 | 1217.28 |
| 21670 | Williams, Y | CLN | 37.5 | 0 | 1148.25 | 37.5 | 0 | 1148.25 |
| 21671 | Henry, P | CLN | 37.25 | 0 | 1153.35 | 37.25 | 0 | 1153.35 |
| 21699 | Popescu, M | CLN | 37.25 | 0 | 1140.6 | 37.25 | 0 | 1140.6 |
| 21746 | Jimenez, E | CLN | 30.25 | 0 | 926.26 | 30.25 | 0 | 926.26 |
| 21793 | Castillo, A | GRD | 37.75 | 0 | 773.88 | 37.75 | 0 | 773.88 |
| 21797 | Vasquez, N | CLN | 22.5 | 0 | 688.95 | 22.5 | 0 | 688.95 |
| 21906 | Kaminski, R | CLN | 37.5 | 0 | 1165.25 | 37.5 | 0 | 1165.25 |
| 22015 | Castillo, A | CLN | 37.25 | 0 | 1174.39 | 37.25 | 0 | 1174.39 |
| 22090 | Zhang, E | POR | 29.75 | 0 | 866.92 | 29.75 | 0 | 866.92 |
| 22155 | Polanco, W | POR | 37.75 | 0 | 1100.04 | 37.75 | 0 | 1100.04 |
| 22329 | Owusu, A | CLN | 37.5 | 0 | 1077.75 | 37.5 | 0 | 1077.75 |
| 22403 | Baptiste, Y | CLN | 37.5 | 0 | 1132.88 | 37.5 | 0 | 1132.88 |
| 22438 | Rojas, S | CLN | 37.5 | 0 | 1161 | 37.5 | 0 | 1161 |
| 22541 | Medina, H | CLN | 37.5 | 0 | 1077.75 | 37.5 | 0 | 1077.75 |
| 22636 | Grant, R | GRD | 37.5 | 0 | 777.25 | 37.5 | 0 | 777.25 |
| 22650 | Campbell, K | CLN | 37.75 | 0 | 1168.66 | 37.75 | 0 | 1168.66 |
| 22693 | Medina, D | POR | 37.25 | 0 | 1085.47 | 37.25 | 0 | 1085.47 |
| 22775 | Polanco, B | CLN | 37.5 | 0 | 1148.25 | 37.5 | 0 | 1148.25 |
| 22785 | Torres, J | CLN | 53.75 | 13.75 | 1845.02 | 53.75 | 0 | 1635.79 |
| 22947 | Hoxha, J | CLN | 38 | 0 | 1176.31 | 38 | 0 | 1176.31 |
| 22974 | Mendez, N | GRD | 45 | 5 | 1074.77 | 45 | 5 | 1074.77 |
| 23114 | Alvarez, H | GRD | 45 | 5 | 984.52 | 45 | 5 | 984.52 |
| 23201 | Martinez, V | CLN | 37.5 | 0 | 1148.25 | 37.5 | 0 | 1148.25 |
| 23250 | Rivera, S | CLN | 37.5 | 0 | 1165.25 | 37.5 | 0 | 1165.25 |
| 23264 | Espinal, M | CLN | 45.5 | 5.5 | 1493.64 | 45.5 | 5.5 | 1493.64 |
| 23385 | Jimenez, T | CLN | 30 | 0 | 909.7 | 30 | 0 | 909.7 |
| 23604 | Pena, J | CLN | 37.75 | 0 | 1168.66 | 37.75 | 0 | 1168.66 |
| 23664 | Hoxha, V | CLN | 37.5 | 0 | 1082 | 37.5 | 0 | 1082 |
| 23704 | Perez, K | CLN | 44.75 | 4.75 | 1459.08 | 44.75 | 4.75 | 1459.08 |
| 23811 | Rivera, R | CLN | 37.75 | 0 | 1168.66 | 37.75 | 0 | 1168.66 |
| 23985 | Pena, G | CLN | 37.75 | 0 | 1168.66 | 37.75 | 0 | 1168.66 |
| 24056 | Torres, N | CLN | 45.25 | 5.25 | 1451.61 | 45.25 | 5.25 | 1451.61 |
| 24595 | Rivera, V | CLN | 37.5 | 0 | 1161 | 37.5 | 0 | 1161 |
| 24615 | Rivera, O | CLN | 37.25 | 0 | 1057.9 | 37.25 | 0 | 1057.9 |
| 24661 | Owusu, A | ENG | 37.5 | 0 | 1548.5 | 37.5 | 0 | 1548.5 |
| 24754 | Grant, E | CLN | 37.5 | 0 | 1132.88 | 37.5 | 0 | 1132.88 |
| 24760 | Reyes, M | CLN | 22.5 | 0 | 688.95 | 22.5 | 0 | 688.95 |
| 24798 | Fernandez, C | CLN | 37.75 | 0 | 1084.85 | 37.75 | 0 | 1084.85 |
| 24846 | Polanco, M | CLN | 22.5 | 0 | 709.35 | 22.5 | 0 | 709.35 |
| 24854 | Pierre, D | CLN | 56.25 | 16.25 | 1988.68 | 56.25 | 5 | 1815.08 |

… (464 more rows in the original file)

**Sheet: District 14 shifts**

| District 14 - shifts behind the pay (New York time, after quarter-hour rounding and meal) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Employee | Site | Building | Work date | In | Out | Paid hours | Night hours | Rate |
| 20445 | 12203 | 980 West 57th Street | 2026-06-22 | 2026-06-22 22:04 | 2026-06-23 06:00 | 7.5 | 8 | 30.62 |
| 20445 | 12203 | 980 West 57th Street | 2026-06-23 | 2026-06-23 22:04 | 2026-06-24 06:03 | 7.5 | 8 | 30.62 |
| 20445 | 12203 | 980 West 57th Street | 2026-06-24 | 2026-06-24 22:06 | 2026-06-25 06:06 | 7.5 | 8 | 30.62 |
| 20445 | 12203 | 980 West 57th Street | 2026-06-25 | 2026-06-25 21:59 | 2026-06-26 05:56 | 7.5 | 8 | 30.62 |
| 20445 | 12203 | 980 West 57th Street | 2026-06-26 | 2026-06-26 22:01 | 2026-06-27 05:58 | 7.5 | 8 | 30.62 |
| 20455 | 12329 | 1535 Grand Concourse | 2026-06-22 | 2026-06-22 06:58 | 2026-06-22 15:05 | 7.5 | 0 | 28.4 |
| 20455 | 12329 | 1535 Grand Concourse | 2026-06-23 | 2026-06-23 06:56 | 2026-06-23 15:05 | 7.75 | 0 | 28.4 |
| 20455 | 12329 | 1535 Grand Concourse | 2026-06-24 | 2026-06-24 07:06 | 2026-06-24 14:58 | 7.25 | 0 | 28.4 |
| 20455 | 12329 | 1535 Grand Concourse | 2026-06-25 | 2026-06-25 07:05 | 2026-06-25 14:57 | 7.25 | 0 | 28.4 |
| 20455 | 12329 | 1535 Grand Concourse | 2026-06-26 | 2026-06-26 06:56 | 2026-06-26 14:55 | 7.5 | 0 | 28.4 |
| 20555 | 12338 | 1153 Church Street | 2026-06-22 | 2026-06-22 17:04 | 2026-06-23 00:56 | 7.25 | 3 | 28.4 |
| 20555 | 12338 | 1153 Church Street | 2026-06-23 | 2026-06-23 16:59 | 2026-06-24 00:57 | 7.5 | 3 | 28.4 |
| 20555 | 12338 | 1153 Church Street | 2026-06-24 | 2026-06-24 17:05 | 2026-06-25 01:03 | 7.5 | 3 | 28.4 |
| 20555 | 12338 | 1153 Church Street | 2026-06-25 | 2026-06-25 16:54 | 2026-06-26 00:56 | 7.5 | 3 | 28.4 |
| 20555 | 12338 | 1153 Church Street | 2026-06-26 | 2026-06-26 17:01 | 2026-06-27 00:59 | 7.5 | 3 | 28.4 |
| 20602 | 12175 | 318 Wall Street | 2026-06-22 | 2026-06-22 07:54 | 2026-06-22 15:56 | 7.5 | 0 | 29.14 |
| 20602 | 12175 | 318 Wall Street | 2026-06-23 | 2026-06-23 08:04 | 2026-06-23 15:59 | 7.5 | 0 | 29.14 |
| 20602 | 12175 | 318 Wall Street | 2026-06-24 | 2026-06-24 08:04 | 2026-06-24 16:02 | 7.5 | 0 | 29.14 |
| 20602 | 12175 | 318 Wall Street | 2026-06-25 | 2026-06-25 07:59 | 2026-06-25 16:00 | 7.5 | 0 | 29.14 |
| 20602 | 12175 | 318 Wall Street | 2026-06-26 | 2026-06-26 07:56 | 2026-06-26 15:54 | 7.5 | 0 | 29.14 |
| 20645 | 12296 | 549 Flatbush Avenue | 2026-06-22 | 2026-06-22 07:06 | 2026-06-22 14:57 | 7.25 | 0 | 30.62 |
| 20645 | 12296 | 549 Flatbush Avenue | 2026-06-23 | 2026-06-23 07:04 | 2026-06-23 14:57 | 7.5 | 0 | 30.62 |
| 20645 | 12296 | 549 Flatbush Avenue | 2026-06-24 | 2026-06-24 07:00 | 2026-06-24 15:04 | 7.5 | 0 | 30.62 |
| 20645 | 12296 | 549 Flatbush Avenue | 2026-06-25 | 2026-06-25 07:06 | 2026-06-25 14:58 | 7.25 | 0 | 30.62 |
| 20645 | 12296 | 549 Flatbush Avenue | 2026-06-26 | 2026-06-26 07:06 | 2026-06-26 15:01 | 7.5 | 0 | 30.62 |
| 20699 | 12311 | 1791 West 34th Street | 2026-06-22 | 2026-06-22 06:59 | 2026-06-22 14:57 | 7.5 | 0 | 30.62 |
| 20699 | 12311 | 1791 West 34th Street | 2026-06-23 | 2026-06-23 06:59 | 2026-06-23 14:56 | 7.5 | 0 | 30.62 |
| 20699 | 12311 | 1791 West 34th Street | 2026-06-24 | 2026-06-24 06:55 | 2026-06-24 15:06 | 7.75 | 0 | 30.62 |
| 20699 | 12311 | 1791 West 34th Street | 2026-06-25 | 2026-06-25 07:06 | 2026-06-25 15:00 | 7.5 | 0 | 30.62 |
| 20699 | 12311 | 1791 West 34th Street | 2026-06-26 | 2026-06-26 06:58 | 2026-06-26 14:56 | 7.5 | 0 | 30.62 |
| 20718 | 12237 | 24 Seventh Avenue | 2026-06-22 | 2026-06-22 06:54 | 2026-06-22 15:01 | 7.5 | 0 | 29.14 |
| 20718 | 12237 | 24 Seventh Avenue | 2026-06-23 | 2026-06-23 07:00 | 2026-06-23 15:05 | 7.5 | 0 | 29.14 |
| 20718 | 12237 | 24 Seventh Avenue | 2026-06-24 | 2026-06-24 06:54 | 2026-06-24 15:02 | 7.75 | 0 | 29.14 |
| 20718 | 12237 | 24 Seventh Avenue | 2026-06-25 | 2026-06-25 07:04 | 2026-06-25 15:02 | 7.5 | 0 | 29.14 |
| 20718 | 12237 | 24 Seventh Avenue | 2026-06-26 | 2026-06-26 07:05 | 2026-06-26 15:00 | 7.5 | 0 | 29.14 |
| 20884 | 12296 | 549 Flatbush Avenue | 2026-06-22 | 2026-06-22 16:56 | 2026-06-23 00:57 | 7.5 | 3 | 30.62 |
| 20884 | 12296 | 549 Flatbush Avenue | 2026-06-23 | 2026-06-23 17:01 | 2026-06-24 01:04 | 7.5 | 3 | 30.62 |
| 20884 | 12296 | 549 Flatbush Avenue | 2026-06-24 | 2026-06-24 17:04 | 2026-06-25 01:01 | 7.5 | 3 | 30.62 |
| 20884 | 12296 | 549 Flatbush Avenue | 2026-06-25 | 2026-06-25 17:06 | 2026-06-26 01:05 | 7.5 | 3 | 30.62 |
| 20884 | 12296 | 549 Flatbush Avenue | 2026-06-26 | 2026-06-26 17:03 | 2026-06-27 01:06 | 7.5 | 3 | 30.62 |
| 20895 | 12329 | 1535 Grand Concourse | 2026-06-22 | 2026-06-22 16:55 | 2026-06-23 00:59 | 7.5 | 3 | 28.4 |
| 20895 | 12329 | 1535 Grand Concourse | 2026-06-23 | 2026-06-23 17:01 | 2026-06-24 01:01 | 7.5 | 3 | 28.4 |
| 20895 | 12329 | 1535 Grand Concourse | 2026-06-24 | 2026-06-24 16:59 | 2026-06-25 01:05 | 7.5 | 3 | 28.4 |
| 20895 | 12329 | 1535 Grand Concourse | 2026-06-25 | 2026-06-25 16:59 | 2026-06-26 00:58 | 7.5 | 3 | 28.4 |
| 20895 | 12329 | 1535 Grand Concourse | 2026-06-26 | 2026-06-26 17:06 | 2026-06-27 00:57 | 7.25 | 3 | 28.4 |
| 20935 | 12271 | 1510 Seventh Avenue | 2026-06-21 | 2026-06-21 16:05 | 2026-06-22 00:05 | 7.5 | 2 | 20.5 |
| 20935 | 12271 | 1510 Seventh Avenue | 2026-06-22 | 2026-06-22 15:55 | 2026-06-22 23:55 | 7.5 | 2 | 20.5 |
| 20935 | 12271 | 1510 Seventh Avenue | 2026-06-23 | 2026-06-23 16:01 | 2026-06-23 23:54 | 7.5 | 2 | 20.5 |
| 20935 | 12271 | 1510 Seventh Avenue | 2026-06-24 | 2026-06-24 15:59 | 2026-06-25 | 7.5 | 2 | 20.5 |
| 20935 | 12271 | 1510 Seventh Avenue | 2026-06-25 | 2026-06-25 16:04 | 2026-06-25 23:56 | 7.25 | 2 | 20.5 |
| 20935 | 12271 | 1510 Seventh Avenue | 2026-06-26 | 2026-06-26 16:01 | 2026-06-27 00:01 | 7.5 | 2 | 20.5 |
| 21073 | 12264 | 374 Broad Street | 2026-06-21 | 2026-06-21 11:32 | 2026-06-21 17:29 | 6 | 0 | 30.62 |
| 21073 | 12329 | 1535 Grand Concourse | 2026-06-22 | 2026-06-22 07:06 | 2026-06-22 15:06 | 7.5 | 0 | 30.62 |
| 21073 | 12329 | 1535 Grand Concourse | 2026-06-23 | 2026-06-23 06:55 | 2026-06-23 15:02 | 7.5 | 0 | 30.62 |
| 21073 | 12329 | 1535 Grand Concourse | 2026-06-24 | 2026-06-24 06:58 | 2026-06-24 14:59 | 7.5 | 0 | 30.62 |
| 21073 | 12329 | 1535 Grand Concourse | 2026-06-25 | 2026-06-25 07:01 | 2026-06-25 14:58 | 7.5 | 0 | 30.62 |
| 21073 | 12329 | 1535 Grand Concourse | 2026-06-26 | 2026-06-26 06:56 | 2026-06-26 14:56 | 7.5 | 0 | 30.62 |
| 21107 | 12283 | 397 Wall Street | 2026-06-22 | 2026-06-22 06:00 | 2026-06-22 14:05 | 7.5 | 0 | 29.14 |

… (2,530 more rows in the original file)

**Sheet: Rehearsal**

| Migration rehearsal on PAYQA, 29-30 June |   |   |
|---|---|---|
| Step | Minutes | Note |
| PAY900 --keep-months 36 | 158 | 37,961,880 rows removed |
| A1, A2, A3 | 1 |   |
| B1 | 0 |   |
| B2 | 54 | 21.8 million rows updated |
| B3 | 58 | table and its indexes rewritten |
| B4 | 0 |   |
| B5 | 31 | built clean, no repeated keys |
| B6 | 7 |   |
| C1 | 2 |   |
| C2, C3, D1, D2 | 0 |   |

**Sheet: Defects**

| Defect log |   |   |   |   |   |
|---|---|---|---|---|---|
| No. | Program | Description | Severity | Status | Resolution / comment |
| D-101 | PAY310 | Header check rejected files with a byte-order mark | 3 | Closed | Vendor removed the mark |
| D-102 | PAY420 | Night hours one quarter short on spring clock change | 3 | Closed | Windows built in New York time. Retested 10 June |
| D-103 | PAY900 | Cutoff fell mid-month | 4 | Closed | Now first of month |
| D-104 | PAY420 | Streams fail with duplicate key on GROSS (run\_id, emp\_id) when run together. 682 employees | 2 | Closed | Stream number added to the key, script C1, program v9.1. EK 15 June |
| D-106 | PAY610 | Account numbers longer than 17 truncated without warning | 3 | Closed | None on file longer than 13. Accepted |
| D-109 | PAY610 | Log shows full account number | 2 | Closed | Removed from log line |
| D-112 | Schema | D2 grant missing for PAYBATCH | 3 | Closed | Added |
| D-113 | PAY310 | Reject file overwritten when a file is loaded twice | 4 | Open | Cosmetic. Next release |
| D-118 | PAY610 | T26. Entry hash in the batch and file control records is wrong. First digit is dropped: 32183107898 should print, 2183107898 does. A bad control total on a payroll file is a stop for us. QA recommends PAY610 does not go in until it is fixed. | 1 | Open | EK 6 July: will look at it after go-live |

**Sheet: QA log**

| Environment log |   |   |
|---|---|---|
| Date | Who | Entry |
| 2026-06-29 | E. McDonald | PAYQA rebuilt from the production backup of Sunday 14 June. 59,788,292 PUNCH rows. |
| 2026-06-29 | E. McDonald | PAY900 run, --keep-months 36. 37,961,880 rows removed in 2 h 38 min. 21,826,412 left. |
| 2026-06-30 | E. McDonald | schema\_26.07\_migration.sql run, no errors. Step times on the Rehearsal tab. QA and production storage are the same model. |
| 2026-06-30 | E. King | Programs PAY310 v5, PAY420 v9, PAY610 v4 copied to QA library. |
| 2026-07-01 | A. Rahman | Punches for 15-27 June loaded with PAY310 v5 from TimeGate's new UTC test feed. |
| 2026-07-01 | A. Rahman | Parallel calculation, week ending 27 June. Streams started by hand, then PAY450 once all were finished. |
| 2026-07-02 | A. Rahman | PAY450, PAY500, PAY610 from the QA results. PAY610 sends to the bank simulator (acksim) on the QA server. |
| 2026-07-09 | J. Chavez / E. King | KCB Connect certification file exchanged with the bank. |
