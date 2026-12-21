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
