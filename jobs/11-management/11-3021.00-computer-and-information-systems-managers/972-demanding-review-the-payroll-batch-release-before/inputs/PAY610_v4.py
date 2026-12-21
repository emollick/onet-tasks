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
