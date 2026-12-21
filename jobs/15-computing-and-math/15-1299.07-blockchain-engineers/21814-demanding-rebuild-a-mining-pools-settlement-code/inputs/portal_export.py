#!/usr/bin/env python3
# Member portal feed - Washita Basin Miners Cooperative
# Sandstone Web & Print / K. Patterson      rev 7   2025-11-18
# Runs on the portal server at 02:40 against the copy of settle.py in this folder.
# usage: portal_export.py YYYY-MM
import csv
import os
import sys

import settle

period = sys.argv[1]
try:
    res = settle.settle_month(period)
except settle.SettleError as e:
    print("portal: month not ready (%s)" % e)
    sys.exit(0)

earned = {}
for ln in res["lines"]:
    earned[ln["member"]] = earned.get(ln["member"], 0) + ln["net"]
paid = {}
for p in res["payouts"]:
    if p["status"] == "PAY":
        paid[p["payee"]] = p["amount"]

out = os.path.join(settle.BASE, "portal_%s.csv" % period)
with open(out, "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["member_id", "member_name", "btc_earned", "btc_paid", "btc_balance"])
    for mid in sorted(settle.MEMBERS):
        w.writerow([mid, settle.MEMBERS[mid]["name"],
                    "%.8f" % (earned.get(mid, 0) / 1e8),
                    "%.8f" % (paid.get(mid, 0) / 1e8),
                    "%.8f" % (res["balances"]["BTC"].get(mid, 0) / 1e8)])

print("portal: %s  %d blocks  earned %.8f BTC  paid %.8f BTC" % (
    period,
    len([b for b in res["blocks"] if b["status"] == "credited"]),
    sum(earned.values()) / 1e8,
    sum(v for k, v in paid.items() if k in settle.MEMBERS) / 1e8))
