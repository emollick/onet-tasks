#!/usr/bin/env python3
"""Monthly billing run.

    python billrun.py                       bills last month
    python billrun.py --period 2026-11      bills the month given

Reads   billrun.json, accounts.csv, members.csv, trips.csv, credits.csv,
        carry_forward_<previous month>.csv
Writes  out/register.csv                    one row per invoice, all months
        out/lines_<month>.csv               one row per trip billed
        out/charges_<month>.csv             upload file for Granite Merchant Services
        out/exceptions_<month>.csv          trips that could not be billed
        out/carry_forward_<month>.csv       credit left on each account
        out/run.log

K. Abebe, Nov 2026
"""
import argparse
import csv
import json
import logging
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path

from rating import Trip, add_up, money, price_trip

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
log = logging.getLogger("billrun")

REGISTER_COLS = [
    "period", "invoice_no", "invoice_date", "account_no", "name", "plan_fee",
    "driver_fee", "time", "discount", "mileage", "tax", "credit_used", "total",
]
CHARGE_COLS = ["reference", "token", "zip", "amount", "charge_date", "descriptor"]


# ---------------------------------------------------------------- files

def read_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def write_csv(path, cols, rows, mode="w"):
    new = mode == "w" or not path.exists()
    with open(path, mode, newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new:
            w.writerow(cols)
        w.writerows(rows)


def load_trips(path):
    """Trips by trip number. The cars re-send a trip when it has been corrected,
    so a later row replaces an earlier one with the same number."""
    trips = {}
    for row in read_csv(path):
        try:
            trips[row["trip_id"]] = Trip.from_row(row)
        except ValueError:
            log.debug("cannot read trip %s", row["trip_id"])
    return trips


def load_credit(period):
    """Opening credit by account: what was left last month plus this month's list."""
    credit = defaultdict(float)
    path = HERE / f"carry_forward_{month_before(period)}.csv"
    if path.exists():
        for row in read_csv(path):
            credit[row["account_no"]] += float(row["credit"])
    else:
        log.info("no %s", path.name)
    for row in read_csv(HERE / "credits.csv"):
        credit[row["account_no"]] += float(row["amount"])
    return credit


def next_invoice_no(cfg):
    path = OUT / "register.csv"
    if path.exists():
        used = [int(r["invoice_no"]) for r in read_csv(path)]
        if used:
            return max(used) + 1
    return cfg["first_invoice_no"]


# ---------------------------------------------------------------- dates, plans, prices

def last_month(today):
    return f"{today.year}-{(today.month - 1) or 12:02d}"


def month_before(period):
    y, m = int(period[:4]), int(period[5:])
    return f"{y - 1}-12" if m == 1 else f"{y}-{m - 1:02d}"


def card_in_force(cfg, day):
    """The newest rate card that has started by the given day."""
    started = [c for c in cfg["rate_cards"] if date.fromisoformat(c["from"]) <= day]
    return max(started, key=lambda c: c["from"])


def plan_on(account, day):
    """Plan the account was on that day, or None if it had not been opened."""
    if day >= date.fromisoformat(account["plan_since"]):
        return account["plan"]
    return account["previous_plan"] or None


# ---------------------------------------------------------------- the run

def run(period, run_date):
    cfg = json.loads((HERE / "billrun.json").read_text(encoding="utf-8"))
    card = card_in_force(cfg, run_date)
    first_day = date.fromisoformat(period + "-01")

    accounts = {a["account_no"]: a for a in read_csv(HERE / "accounts.csv")}
    members = {m["member_no"]: m["account_no"] for m in read_csv(HERE / "members.csv")}
    drivers = defaultdict(int)
    for acct in members.values():
        drivers[acct] += 1

    trips = load_trips(HERE / "trips.csv")
    log.info("trips read          %6d", len(trips))

    # price each trip
    by_member, exceptions, outside = defaultdict(list), [], 0
    for t in trips.values():
        if t.period != period:
            outside += 1
            continue
        if t.member_no not in members:
            exceptions.append([t.trip_id, t.member_no, t.car, "member not on file"])
            continue
        if t.car not in cfg["cars"]:
            exceptions.append([t.trip_id, t.member_no, t.car, "car not on file"])
            continue
        account = accounts[members[t.member_no]]
        plan = plan_on(account, t.start.date())
        car_class = cfg["cars"][t.car]["class"]
        by_member[t.member_no].append(
            price_trip(t, plan, car_class, card, cfg["minimum_quarters"]))
    log.info("outside the month   %6d", outside)
    log.info("on exceptions list  %6d", len(exceptions))

    by_account = defaultdict(list)
    for member_no, lines in by_member.items():
        by_account[members[member_no]].append(add_up(lines, cfg["usage_discount"]))

    # one invoice for each account with something to bill
    credit = load_credit(period)
    number = next_invoice_no(cfg)
    charge_date = run_date + timedelta(days=cfg["notice_days"])
    register, charges, line_rows, carry = [], [], [], []

    for acct_no, account in sorted(accounts.items()):
        plan = plan_on(account, first_day)
        plan_fee = card["plans"][plan]["monthly"] if plan else 0.0
        driver_fee = 0.0
        if plan_fee:
            driver_fee = money((drivers[acct_no] - 1) * card["extra_driver"])
        months = by_account.get(acct_no, [])
        if not months and not plan_fee:
            continue

        time = money(sum(m.time for m in months))
        discount = money(sum(m.discount for m in months))
        mileage = money(sum(m.mileage for m in months))
        tax = 0.0
        if account["tax_exempt"].strip().upper() != "Y":
            tax = money((time - discount + mileage) * cfg["tax_rate"])
        gross = money(plan_fee + driver_fee + time - discount + mileage + tax)

        used = min(credit[acct_no], gross)
        total = money(gross - used)
        left = money(credit[acct_no] - used)
        if left > 0:
            carry.append([acct_no, f"{left:.2f}"])

        register.append([
            period, number, run_date.isoformat(), acct_no, account["name"],
            *(f"{v:.2f}" for v in (plan_fee, driver_fee, time, discount, mileage, tax, used, total)),
        ])
        if total > 0:
            charges.append([
                number, account["card_token"], account["zip"], int(total * 100),
                charge_date.strftime("%Y%m%d"), f"QCCS {period}",
            ])
        for m in months:
            for l in m.lines:
                line_rows.append([
                    number, acct_no, l.trip.member_no, l.trip.trip_id, l.trip.car, l.plan,
                    l.trip.start.strftime("%Y-%m-%d %H:%M"), l.trip.end.strftime("%Y-%m-%d %H:%M"),
                    f"{l.quarters / 4:.2f}", f"{l.time_charge:.2f}",
                    l.trip.miles, f"{l.mileage_charge:.2f}",
                ])
        number += 1

    write_csv(OUT / "register.csv", REGISTER_COLS, register, mode="a")
    write_csv(OUT / f"lines_{period}.csv",
              ["invoice_no", "account_no", "member_no", "trip_id", "car", "plan", "start", "end",
               "hours", "time_charge", "miles", "mileage_charge"], line_rows)
    write_csv(OUT / f"charges_{period}.csv", CHARGE_COLS, charges, mode="a")
    write_csv(OUT / f"exceptions_{period}.csv",
              ["trip_id", "member_no", "car", "reason"], exceptions)
    write_csv(OUT / f"carry_forward_{period}.csv", ["account_no", "credit"], carry)

    log.info("trips billed        %6d", len(line_rows))
    log.info("invoices            %6d", len(register))
    log.info("cards to charge     %6d", len(charges))
    log.info("total to charge  $%9.2f", sum(float(r[-1]) for r in register))
    log.info("Done.")


def main():
    ap = argparse.ArgumentParser(description="Monthly billing run")
    ap.add_argument("--period", help="month to bill, YYYY-MM (default: last month)")
    ap.add_argument("--run-date", type=date.fromisoformat, default=date.today(),
                    help="invoice date, YYYY-MM-DD (default: today)")
    args = ap.parse_args()

    OUT.mkdir(exist_ok=True)
    logging.basicConfig(
        level=logging.INFO, format="%(asctime)s  %(message)s", datefmt="%H:%M:%S",
        handlers=[logging.StreamHandler(), logging.FileHandler(OUT / "run.log", encoding="utf-8")])

    period = args.period or last_month(args.run_date)
    log.info("billing %s, invoices dated %s", period, args.run_date)
    run(period, args.run_date)


if __name__ == "__main__":
    main()
