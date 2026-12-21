"""
extract_billing.py - nightly extract from policy billing to the warehouse landing area

Writes to <root>/landing/billing :
    BIL_ACCOUNT_yyyymmdd.txt    every account, every night
    BIL_INVOICE_yyyymmdd.txt    invoices added since the last run
    BIL_RECEIPT_yyyymmdd.txt    receipts added since the last run
    BIL_CONTROL_yyyymmdd.txt    counts and totals; written LAST, the load waits for it

Invoices and receipts are never changed once they are in billing (corrections come
through as new rows), so the highest id is all we need to remember between runs.

Usage:
    python extract_billing.py --date 20260609
    python extract_billing.py --date 20260609 --mode FULL
    python extract_billing.py --date 20260609 --root C:\\temp\\dwtest

Exit code: 0 = good, 1 = failed. The scheduler pages on anything but 0.

2025-02-11  S. Williamson  first version
2025-03-04  S. Williamson  write to .tmp and rename, the load picked up half a file
2025-09-22  S. Williamson  keep the id range for each date so a re-run gives the same rows
"""
import argparse
import configparser
import csv
import json
import logging
import re
import sys
from datetime import datetime
from decimal import Decimal
from pathlib import Path

import pyodbc

ACCOUNT_SQL = """
    SELECT account_id, policy_no, bill_plan_cd, status_cd, balance_amt
      FROM dbo.account
     ORDER BY account_id"""

INVOICE_SQL = """
    SELECT invoice_id, account_id, invoice_no, invoice_dt, due_dt, invoice_amt, memo
      FROM dbo.invoice
     WHERE invoice_id > ? AND invoice_id <= ?
     ORDER BY invoice_id"""

RECEIPT_SQL = """
    SELECT receipt_id, account_id, receipt_dt, method_cd, receipt_amt, check_no
      FROM dbo.receipt
     WHERE receipt_id > ? AND receipt_id <= ?
     ORDER BY receipt_id"""

CONTROL_COLS = ["file_name", "business_date", "run_type", "row_count", "amount_total",
                "window_from", "window_to", "created_at"]

log = logging.getLogger("extract_billing")


def clean_text(value):
    """Line breaks and tabs to one space, ends trimmed. None becomes empty."""
    if value is None:
        return ""
    return re.sub(r"[\r\n\t]+", " ", str(value)).strip()


def money(value):
    return "" if value is None else f"{Decimal(value):.2f}"


def iso_date(value):
    return "" if value is None else value.strftime("%Y-%m-%d")


def write_file(path, header, rows, cfg):
    """Write to .tmp beside the target; the caller renames when everything is down."""
    tmp = path.with_suffix(".tmp")
    with open(tmp, "w", encoding=cfg["encoding"], newline="") as fh:
        out = csv.writer(fh, delimiter=cfg["delimiter"], quotechar='"',
                         quoting=csv.QUOTE_MINIMAL, lineterminator="\n")
        out.writerow(header)
        out.writerows(rows)
    return tmp


def load_state(path):
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return {"runs": {}}


def save_state(path, state):
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(state, indent=2, sort_keys=True), encoding="utf-8")
    tmp.replace(path)


def id_window(cur, state, run_date, mode, table, key):
    """(from, to] of ids for this run. A date already run keeps the range it had."""
    done = state["runs"].get(run_date)
    if done and done["mode"] == mode:
        return done[table]
    top = cur.execute(f"SELECT COALESCE(MAX({key}), 0) FROM dbo.{table}").fetchone()[0]
    if mode == "FULL":
        return [0, top]
    earlier = [d for d in state["runs"] if d < run_date]
    if not earlier:
        raise RuntimeError("no earlier run on file - start with --mode FULL")
    return [state["runs"][max(earlier)][table][1], top]


def run(args):
    ini = configparser.ConfigParser(interpolation=None)
    if not ini.read(args.config, encoding="utf-8"):
        raise RuntimeError(f"config not found: {args.config}")
    cfg = {**ini["common"], **ini["billing"]}
    root = Path(args.root or cfg["root"])
    landing = root / cfg["landing_dir"] / cfg["landing_sub"]
    state_path = root / cfg["state_dir"] / cfg["state_file"]
    for folder in (landing, state_path.parent, root / cfg["log_dir"]):
        folder.mkdir(parents=True, exist_ok=True)
    handler = logging.FileHandler(root / cfg["log_dir"] / f"extract_billing_{args.date}.log",
                                  encoding="utf-8")
    handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
    log.addHandler(handler)

    log.info("start date=%s mode=%s", args.date, args.mode)
    state = load_state(state_path)
    prefix = cfg["file_prefix"]
    con = pyodbc.connect(cfg["connection"], readonly=True)
    try:
        cur = con.cursor()
        inv = id_window(cur, state, args.date, args.mode, "invoice", "invoice_id")
        rec = id_window(cur, state, args.date, args.mode, "receipt", "receipt_id")

        accounts = [[r[0], clean_text(r[1]), clean_text(r[2]), clean_text(r[3]), money(r[4])]
                    for r in cur.execute(ACCOUNT_SQL)]
        invoices = [[r[0], r[1], clean_text(r[2]), iso_date(r[3]), iso_date(r[4]),
                     money(r[5]), clean_text(r[6])]
                    for r in cur.execute(INVOICE_SQL, inv)]
        receipts = [[r[0], r[1], iso_date(r[2]), clean_text(r[3]), money(r[4]),
                     clean_text(r[5])]
                    for r in cur.execute(RECEIPT_SQL, rec)]
    finally:
        con.close()

    jobs = [
        ("ACCOUNT", ["account_id", "policy_no", "bill_plan_cd", "status_cd", "balance_amt"],
         accounts, 4, ["", ""]),
        ("INVOICE", ["invoice_id", "account_id", "invoice_no", "invoice_date", "due_date",
                     "invoice_amt", "memo"], invoices, 5, inv),
        ("RECEIPT", ["receipt_id", "account_id", "receipt_date", "method_cd", "receipt_amt",
                     "check_no"], receipts, 4, rec),
    ]
    control, ready = [], []
    for name, header, rows, amt_col, window in jobs:
        target = landing / f"{prefix}_{name}_{args.date}.txt"
        ready.append((write_file(target, header, rows, cfg), target))
        total = sum((Decimal(r[amt_col]) for r in rows if r[amt_col]), Decimal("0"))
        control.append([target.name, args.date, args.mode, len(rows), f"{total:.2f}",
                        window[0], window[1], datetime.now().strftime("%Y-%m-%d %H:%M:%S")])
        log.info("%s rows=%d total=%.2f", target.name, len(rows), total)

    target = landing / f"{prefix}_CONTROL_{args.date}.txt"
    ready.append((write_file(target, CONTROL_COLS, control, cfg), target))
    for tmp, final in ready:            # control is last in the list
        tmp.replace(final)

    state["runs"][args.date] = {"mode": args.mode, "invoice": list(inv), "receipt": list(rec)}
    save_state(state_path, state)
    log.info("done")


def main():
    ap = argparse.ArgumentParser(description="Nightly billing extract")
    ap.add_argument("--date", required=True, help="business date, yyyymmdd")
    ap.add_argument("--mode", choices=["FULL", "INCR"], default="INCR")
    ap.add_argument("--config", default=str(Path(__file__).with_name("etl_config.ini")))
    ap.add_argument("--root", help="use instead of root in the config file")
    args = ap.parse_args()
    datetime.strptime(args.date, "%Y%m%d")
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    try:
        run(args)
    except Exception:
        log.exception("extract failed")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
