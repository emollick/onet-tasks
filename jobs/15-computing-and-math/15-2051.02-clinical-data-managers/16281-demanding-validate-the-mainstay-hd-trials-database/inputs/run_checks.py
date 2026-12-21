#!/usr/bin/env python3
"""MAINSTAY-HD nightly check job.

    python run_checks.py --db mainstay_test_2026-02-06.db --sql edit_checks_v0.9.sql --out findings.csv

Opens the study file read-only, runs the -- @setup blocks, then every check with
status ACTIVE, and writes one line per finding. :asof in a check is the extract
date (from the meta table) unless --asof YYYY-MM-DD is given.

Header tags read for each check:
    -- @check   ID
    -- @form    form the query is opened on
    -- @route   CRC | DM | MM | UBN | UDM
    -- @status  ACTIVE | RETIRED
    -- @key     column(s) that identify the record, comma separated
    -- @msg     query text; {column} is replaced by the value from the row
Every check returns subjid plus whatever the key and message need.
A. Moreno 11/2025
"""
import argparse, csv, math, re, sqlite3, sys
from collections import Counter

def ln(x):
    return math.log(x) if x is not None and x > 0 else None     # same as SQLite's built-in

def load(path):
    setup, checks, cur, buf = [], [], None, []
    def flush():
        body = "\n".join(buf).strip()
        if cur is not None and body:
            cur["sql"] = body
            (setup if "setup" in cur else checks).append(cur)
    for line in open(path, encoding="utf-8"):
        m = re.match(r"--\s*@(\w+)\s*(.*)", line.strip())
        if m and m.group(1) in ("check", "setup"):
            flush(); buf = []; cur = {m.group(1): m.group(2).strip()}
        elif m and cur is not None:
            cur[m.group(1)] = m.group(2).strip()
        else:
            buf.append(line.rstrip("\n"))
    flush()
    return setup, checks

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", required=True); ap.add_argument("--sql", required=True)
    ap.add_argument("--out", default="findings.csv"); ap.add_argument("--asof")
    a = ap.parse_args()
    con = sqlite3.connect(f"file:{a.db}?mode=ro", uri=True)
    con.row_factory = sqlite3.Row
    con.create_function("ln", 1, ln)
    asof = a.asof or con.execute("SELECT value FROM meta WHERE key='asof'").fetchone()[0]
    setup, checks = load(a.sql)
    for s in setup:
        con.executescript(s["sql"])
    rows, n, active, bad = [], Counter(), Counter(), 0
    for c in checks:
        if c.get("status") != "ACTIVE":
            continue
        active[c["route"]] += 1
        try:
            res = con.execute(c["sql"].rstrip().rstrip(";"), {"asof": asof} if ":asof" in c["sql"] else {}).fetchall()
        except sqlite3.Error as e:
            bad += 1; print(f"{c['check']}: ERROR {e}", file=sys.stderr); continue
        for r in res:
            d = dict(r)
            msg = re.sub(r"\{(\w+)\}", lambda m: str(d.get(m.group(1), "?")) if d.get(m.group(1)) is not None else "blank", c["msg"])
            key = " | ".join(str(d.get(k.strip())) for k in c["key"].split(","))
            rows.append([c["check"], c["form"], c["route"], d["subjid"], key, msg])
            n[c["check"]] += 1
    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["check", "form", "route", "subjid", "key", "message"]); w.writerows(rows)
    print(f"as of {asof}   active checks: {sum(active.values())}   " + "  ".join(f"{k} {v}" for k, v in sorted(active.items())))
    for c in checks:
        if c.get("status") == "ACTIVE":
            print(f"  {c['check']:<7}{c['route']:<5}{n[c['check']]:>5}")
    print(f"findings: {len(rows)}   checks in error: {bad}")

if __name__ == "__main__":
    main()
