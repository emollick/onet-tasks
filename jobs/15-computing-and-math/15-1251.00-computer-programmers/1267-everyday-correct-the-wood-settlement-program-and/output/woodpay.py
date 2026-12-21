#!/usr/bin/env python3
"""
woodpay.py  -  weekly wood settlement for Pine Tree Hill Wood Company

Reads the scale tickets for one settlement week, prices each load, and writes
the payee statements and the settlement register.

    python woodpay.py --week-ending 2026-11-07
    python woodpay.py --week-ending 2026-11-07 --post

Files read, from the same folder as the program:
    setup.json      payees, mills, contracts, fuel and haul settings
    rates.csv       stumpage and cut-and-haul rates by contract and product
    tickets.csv     scale tickets as keyed
    advances.csv    advance ledger (advances and recoveries)

Files written:
    register_YYYY-MM-DD.csv      imported by the accounting package
    statements_YYYY-MM-DD.txt    one page per payee
    advances.csv                 only with --post

--post writes the week's recoveries to the advance ledger.  If the week was
posted before, its old recovery lines are replaced.

Needs Python 3.9 or later.  No other packages.

Revision history
    3.0   2026-10-30   Rewritten in Python to replace the Access program
                       (WOODPAY 2.x).  In use from the week ending 11/7/2026.
    3.1   2026-11-17   Corrected to follow Settlement Rules, Revision 7.  Item
                       numbers are from D. Abernathy's list of 11/17/2026.
                       Item 1  Each load is priced at the rates in effect on
                               the day it was scaled, not on the Saturday.
                       Item 2  Money and tons are exact decimals, not floating
                               point.  Every load amount, share and recovery
                               is rounded to the cent, half up, before it is
                               added to anything.
                       Item 3  The week runs through the end of Saturday.  It
                               was stopping at 12:00 a.m. Saturday.
                       Item 4  A ticket is known by its mill and number
                               together, not by its number alone.  A ticket
                               keyed again under another week's date is also
                               caught as a duplicate.
                       Item 5  Fuel steps are counted exactly.  $0.40 over the
                               base was coming out as three steps, not four.
                       Item 6  Ledger weeks are compared as dates, not as text.
                               September recoveries were being left out of the
                               amount paid back.
                       Command, files and register layout are unchanged.

Granby Lane Software, LLC, Columbia, SC
"""

import argparse
import csv
import json
import sys
from datetime import datetime, timedelta
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

VERSION = "3.1"
HERE = Path(__file__).resolve().parent

PRODUCTS = {
    "PST": "Pine sawtimber",
    "CNS": "Pine chip-n-saw",
    "PPW": "Pine pulpwood",
    "HPW": "Hardwood pulpwood",
}

REGISTER_COLUMNS = [
    "week_ending", "payee_id", "payee_name", "payee_type",
    "loads", "tons", "gross", "advance_recovered", "net",
]

LEDGER_COLUMNS = [
    "payee_id", "entry_date", "type", "amount",
    "recover_pct", "week_ending", "memo",
]


# ---------------------------------------------------------------------------
# dates
# ---------------------------------------------------------------------------

def parse_iso(text):
    return datetime.strptime(text.strip(), "%Y-%m-%d")


def mdy(d):
    """Date as the advance ledger and the statements carry it: 11/7/2026."""
    return f"{d.month}/{d.day}/{d.year}"


def parse_mdy(text):
    """Date as the advance ledger carries it.  Compare these, never the text."""
    return datetime.strptime(text.strip(), "%m/%d/%Y")


# ---------------------------------------------------------------------------
# rounding
# ---------------------------------------------------------------------------

def round2(x):
    """Round to two decimals, half up.  Used for cents and for tons."""
    return x.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


# ---------------------------------------------------------------------------
# input files
# ---------------------------------------------------------------------------

def load_setup(folder):
    with open(folder / "setup.json", encoding="utf-8") as f:
        setup = json.load(f, parse_float=Decimal)
    setup["payee_by_id"] = {p["id"]: p for p in setup["payees"]}
    setup["contract_by_no"] = {c["contract"]: c for c in setup["contracts"]}
    return setup


def load_rates(folder):
    rates = []
    with open(folder / "rates.csv", newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            rates.append({
                "contract": row["contract"],
                "product": row["product"],
                "effective": parse_iso(row["effective"]),
                "stumpage": Decimal(row["stumpage_per_ton"]),
                "cut_haul": Decimal(row["cut_haul_per_ton"]),
            })
    return rates


def load_tickets(folder):
    tickets = []
    with open(folder / "tickets.csv", newline="", encoding="utf-8") as f:
        for line_no, row in enumerate(csv.DictReader(f), start=2):
            try:
                tickets.append({
                    "ticket": row["ticket_no"].strip(),
                    "mill": row["mill"].strip(),
                    "scaled": datetime.strptime(row["scaled_out"].strip(),
                                                "%Y-%m-%d %H:%M"),
                    "contract": row["contract"].strip(),
                    "product": row["product"].strip().upper(),
                    "truck": row["truck"].strip(),
                    "gross": int(row["gross_lb"]),
                    "tare": int(row["tare_lb"]),
                    "status": row["status"].strip().upper(),
                })
            except ValueError as e:
                sys.exit(f"tickets.csv line {line_no}: {e}")
    return tickets


def load_ledger(folder):
    with open(folder / "advances.csv", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


# ---------------------------------------------------------------------------
# picking the week's loads
# ---------------------------------------------------------------------------

def select_loads(tickets, week_ending):
    """Return (loads to pay, tickets skipped with the reason).

    The week is Sunday 12:00 a.m. up to, not including, the next Sunday
    12:00 a.m.  Duplicates are looked for through the whole ticket file, so a
    ticket keyed under two different weeks is still paid once.
    """
    week_start = week_ending - timedelta(days=6)
    next_week = week_ending + timedelta(days=1)
    loads, skipped = [], []
    seen = set()
    for t in tickets:
        in_week = week_start <= t["scaled"] < next_week
        if t["status"] == "V":
            if in_week:
                skipped.append((t, "void"))
            continue
        key = (t["mill"], t["ticket"])
        if key in seen:
            if in_week:
                skipped.append((t, "duplicate"))
            continue
        seen.add(key)
        if in_week:
            loads.append(t)
    loads.sort(key=lambda t: (t["contract"], t["scaled"], t["ticket"]))
    return loads, skipped


# ---------------------------------------------------------------------------
# pricing
# ---------------------------------------------------------------------------

def find_rate(rates, contract, product, on_date):
    best = None
    for r in rates:
        if r["contract"] != contract or r["product"] != product:
            continue
        if r["effective"] > on_date:
            continue
        if best is None or r["effective"] > best["effective"]:
            best = r
    return best


def fuel_per_ton(setup, week_ending):
    """Fuel adjustment in dollars per ton for the settlement week."""
    fuel = setup["fuel"]
    key = week_ending.strftime("%Y-%m-%d")
    if key not in fuel["posted_price"]:
        sys.exit(f"No posted diesel price in setup.json for week ending {key}")
    over = fuel["posted_price"][key] - fuel["base_price"]
    if over <= 0:
        return Decimal(0)
    steps = over // fuel["step"]                        # full steps only
    return steps * fuel["per_ton_per_step"]


def haul_per_ton(setup, contract, mill):
    """Extra haul in dollars per ton for miles beyond the included miles."""
    haul = setup["haul"]
    if mill not in contract["miles"]:
        sys.exit(f"No mileage for contract {contract['contract']} to {mill}")
    extra = contract["miles"][mill] - haul["included_miles"]
    return max(extra, 0) * haul["per_ton_mile"]


def price_loads(setup, rates, loads, week_ending):
    fuel = fuel_per_ton(setup, week_ending)
    priced = []
    for t in loads:
        contract = setup["contract_by_no"].get(t["contract"])
        if contract is None:
            sys.exit(f"Ticket {t['mill']} {t['ticket']}: "
                     f"contract {t['contract']} is not set up")
        rate = find_rate(rates, t["contract"], t["product"], t["scaled"])
        if rate is None:
            sys.exit(f"Ticket {t['mill']} {t['ticket']}: no {t['product']} "
                     f"rate for contract {t['contract']}")
        tons = round2(Decimal(t["gross"] - t["tare"]) / 2000)
        logger_rate = (rate["cut_haul"]
                       + haul_per_ton(setup, contract, t["mill"])
                       + fuel)
        priced.append({
            **t,
            "tons": tons,
            "logger_rate": logger_rate,
            "logger_amount": round2(tons * logger_rate),
            "stumpage_rate": rate["stumpage"],
            "stumpage_amount": round2(tons * rate["stumpage"]),
        })
    return priced


# ---------------------------------------------------------------------------
# settlement by payee
# ---------------------------------------------------------------------------

def share_of(total, text):
    """Share of a total, to the cent.  '1/3' is one third, '1' the whole."""
    num, _, den = text.partition("/")
    return round2(total * Decimal(num) / Decimal(den or 1))


def split_stumpage(contract, total):
    """Divide a contract's stumpage among its owners.

    The last owner listed takes what is left so the parts add to the total.
    """
    parts = []
    left = total
    owners = contract["owners"]
    for owner in owners[:-1]:
        part = share_of(total, owner["share"])
        parts.append((owner, part))
        left -= part
    parts.append((owners[-1], left))
    return parts


def open_advance(ledger, payee_id, week_ending):
    """Return (balance still owed going into the week, recovery percent)."""
    balance = Decimal(0)
    pct = Decimal(0)
    for row in ledger:
        if row["payee_id"] != payee_id:
            continue
        if row["type"] == "ADV":
            if parse_mdy(row["entry_date"]) <= week_ending:
                balance += Decimal(row["amount"])
                pct = Decimal(row["recover_pct"])
        elif row["type"] == "REC":
            if parse_mdy(row["week_ending"]) < week_ending:
                balance -= Decimal(row["amount"])
    return balance, pct


def settle(setup, rates, tickets, ledger, week_ending):
    loads, skipped = select_loads(tickets, week_ending)
    priced = price_loads(setup, rates, loads, week_ending)

    accounts = {}

    def account(payee_id):
        if payee_id not in accounts:
            payee = setup["payee_by_id"][payee_id]
            accounts[payee_id] = {
                "payee": payee, "sections": [],
                "loads": 0, "tons": 0, "gross": 0,
            }
        return accounts[payee_id]

    for contract in setup["contracts"]:
        mine = [p for p in priced if p["contract"] == contract["contract"]]
        if not mine:
            continue
        tons = sum(p["tons"] for p in mine)

        amount = sum(p["logger_amount"] for p in mine)
        acct = account(contract["logger"])
        acct["sections"].append({
            "contract": contract, "lines": mine, "kind": "logger",
            "total": amount, "share": "1", "amount": amount,
        })
        acct["loads"] += len(mine)
        acct["tons"] += tons
        acct["gross"] += amount

        total = sum(p["stumpage_amount"] for p in mine)
        for owner, part in split_stumpage(contract, total):
            acct = account(owner["payee"])
            acct["sections"].append({
                "contract": contract, "lines": mine, "kind": "stumpage",
                "total": total, "share": owner["share"], "amount": part,
            })
            acct["loads"] += len(mine)
            acct["tons"] += tons
            acct["gross"] += part

    for payee_id, acct in accounts.items():
        balance, pct = open_advance(ledger, payee_id, week_ending)
        recovered = 0
        if balance > 0:
            recovered = min(round2(acct["gross"] * pct / 100), balance)
        acct["balance_before"] = balance
        acct["recovered"] = recovered
        acct["net"] = acct["gross"] - recovered

    ordered = [accounts[k] for k in sorted(accounts)]
    return ordered, priced, skipped


# ---------------------------------------------------------------------------
# output files
# ---------------------------------------------------------------------------

def write_register(path, accounts, week_ending):
    week = week_ending.strftime("%Y-%m-%d")
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(REGISTER_COLUMNS)
        for a in accounts:
            w.writerow([
                week, a["payee"]["id"], a["payee"]["name"], a["payee"]["type"],
                a["loads"], f"{a['tons']:.2f}", f"{a['gross']:.2f}",
                f"{a['recovered']:.2f}", f"{a['net']:.2f}",
            ])
        w.writerow([
            week, "TOTAL", "", "", "", "",
            f"{sum(a['gross'] for a in accounts):.2f}",
            f"{sum(a['recovered'] for a in accounts):.2f}",
            f"{sum(a['net'] for a in accounts):.2f}",
        ])


def statement_page(setup, acct, week_ending):
    payee = acct["payee"]
    out = []
    out.append(f"{setup['company']['name']:<50}{'SETTLEMENT STATEMENT':>28}")
    out.append(f"{setup['company']['address']:<50}"
               f"{'Week ending ' + mdy(week_ending):>28}")
    out.append("")
    out.append(f"{payee['id']}  {payee['name']}")
    out.append("")
    for s in acct["sections"]:
        c = s["contract"]
        what = "Cut and haul" if s["kind"] == "logger" else "Stumpage"
        out.append(f"Contract {c['contract']}  {c['tract']}, "
                   f"{c['county']} County  -  {what}")
        out.append(f"  {'Scaled':<12}{'Mill':<6}{'Ticket':<9}{'Prod':<6}"
                   f"{'Net lb':>8}{'Tons':>9}{'Rate':>9}{'Amount':>12}")
        for p in s["lines"]:
            if s["kind"] == "logger":
                rate, amount = p["logger_rate"], p["logger_amount"]
            else:
                rate, amount = p["stumpage_rate"], p["stumpage_amount"]
            out.append(f"  {mdy(p['scaled']):<12}{p['mill']:<6}"
                       f"{p['ticket']:<9}{p['product']:<6}"
                       f"{p['gross'] - p['tare']:>8,}{p['tons']:>9.2f}"
                       f"{rate:>9.2f}{amount:>12,.2f}")
        tons = sum(p["tons"] for p in s["lines"])
        out.append(f"  {len(s['lines'])} loads{'':<25}"
                   f"{'':>8}{tons:>9.2f}{'':>9}{s['total']:>12,.2f}")
        if s["share"] != "1":
            label = f"Your share, {s['share']}"
            out.append(f"  {label:<59}{s['amount']:>12,.2f}")
        out.append("")
    out.append(f"  {'Gross':<59}{acct['gross']:>12,.2f}")
    if acct["recovered"]:
        out.append(f"  {'Less advance recovered':<59}"
                   f"{-acct['recovered']:>12,.2f}")
    out.append(f"  {'NET DUE':<59}{acct['net']:>12,.2f}")
    if acct["balance_before"] > 0:
        left = acct["balance_before"] - acct["recovered"]
        out.append("")
        out.append(f"  {'Advance balance after this statement':<59}"
                   f"{left:>12,.2f}")
    return "\n".join(out)


def write_statements(path, setup, accounts, week_ending):
    pages = [statement_page(setup, a, week_ending) for a in accounts]
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n\f\n".join(pages))
        f.write("\n")


def post_recoveries(folder, ledger, accounts, week_ending):
    week_text = mdy(week_ending)
    check_date = week_ending + timedelta(days=6)        # checks go out Friday
    keep = [r for r in ledger
            if not (r["type"] == "REC"
                    and parse_mdy(r["week_ending"]) == week_ending)]
    for a in accounts:
        if a["recovered"]:
            keep.append({
                "payee_id": a["payee"]["id"],
                "entry_date": mdy(check_date),
                "type": "REC",
                "amount": f"{a['recovered']:.2f}",
                "recover_pct": "",
                "week_ending": week_text,
                "memo": "Weekly recovery",
            })
    with open(folder / "advances.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=LEDGER_COLUMNS)
        w.writeheader()
        w.writerows(keep)


def print_summary(accounts, priced, skipped, week_ending):
    print(f"woodpay {VERSION}   week ending {mdy(week_ending)}")
    print(f"  loads paid     {len(priced):>12}")
    print(f"  tons           {sum(p['tons'] for p in priced):>12,.2f}")
    print(f"  gross          {sum(a['gross'] for a in accounts):>12,.2f}")
    print(f"  recovered      {sum(a['recovered'] for a in accounts):>12,.2f}")
    print(f"  net            {sum(a['net'] for a in accounts):>12,.2f}")
    if skipped:
        print("  tickets not paid:")
        for t, why in skipped:
            print(f"    {t['mill']} {t['ticket']}  {mdy(t['scaled'])}"
                  f"  {t['contract']}  {why}")


# ---------------------------------------------------------------------------

def main(argv=None):
    ap = argparse.ArgumentParser(description="Weekly wood settlement")
    ap.add_argument("--week-ending", required=True, metavar="YYYY-MM-DD",
                    help="Saturday that ends the settlement week")
    ap.add_argument("--post", action="store_true",
                    help="write the week's recoveries to advances.csv")
    args = ap.parse_args(argv)

    try:
        week_ending = parse_iso(args.week_ending)
    except ValueError:
        ap.error("--week-ending must be a date such as 2026-11-07")
    if week_ending.weekday() != 5:
        ap.error("--week-ending must be a Saturday")

    setup = load_setup(HERE)
    rates = load_rates(HERE)
    tickets = load_tickets(HERE)
    ledger = load_ledger(HERE)

    accounts, priced, skipped = settle(setup, rates, tickets, ledger,
                                       week_ending)
    if not accounts:
        sys.exit("No loads found for that week.")

    stamp = week_ending.strftime("%Y-%m-%d")
    write_register(HERE / f"register_{stamp}.csv", accounts, week_ending)
    write_statements(HERE / f"statements_{stamp}.txt", setup, accounts,
                     week_ending)
    if args.post:
        post_recoveries(HERE, ledger, accounts, week_ending)
    print_summary(accounts, priced, skipped, week_ending)


if __name__ == "__main__":
    main()
