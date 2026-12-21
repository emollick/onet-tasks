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
