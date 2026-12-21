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
