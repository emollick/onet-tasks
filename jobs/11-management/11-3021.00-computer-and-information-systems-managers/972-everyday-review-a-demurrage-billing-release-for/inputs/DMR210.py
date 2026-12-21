#!/usr/bin/env python3
"""
DMR210   IMPORT DEMURRAGE ASSESSMENT                         Version 4.2.2
Norris Cut Marine Terminals, Inc.   Information Systems - Revenue Systems

Job     DMR2_NIGHTLY, step 020
Input   TOSGATE_yyyymmdd.csv    import gate-outs for the processing date
        BILLING.dbo.TariffFreeTime, TariffRate, TerminalCalendar, UnitHold
Output  DMGTRN_yyyymmdd.csv     one line per container per rate tier
        DMGEXC_yyyymmdd.csv     containers that could not be rated
        DMGCTL_yyyymmdd.csv     one control record
Spec    FS-DMG-042 (Tariff No. 3, Item 340, Revision 13)
Return  0 normal, 8 input file missing, 12 unhandled error

Modification log
Date      By  Ver    Change
--------  --  -----  ----------------------------------------------------------
03/02/21  ZB  4.0.0  Rewritten in Python from the COBOL DMR210
08/19/24  ZB  4.1.0  Contract free days taken from the TOS unit record
04/27/26  ZB  4.2.0  Item 340 Rev 13: third rate tier, tariff chosen by date,
                     first and last charge dates on each line
05/08/26  ZB  4.2.1  Terminal (T) holds deducted; overlapping holds counted once
05/15/26  ZB  4.2.2  Errors trapped at unit level. The production extract of
                     05/14 stopped the run on a contract-days value of "N/A"
"""

import argparse
import csv
import logging
import os
import sys
from collections import defaultdict
from datetime import date, datetime, timedelta
from decimal import Decimal

import pyodbc

CONN_STR = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=NCSQL03;DATABASE=BILLING;"
    "UID=dmrbatch;PWD=Gantry7-Berth2;"
    "TrustServerCertificate=yes"
)

DATA_DIR = r"\\ncfile01\batch\dmr"

ONE_DAY = timedelta(days=1)

# ISO 6346 size/type code -> equipment group used in Item 340
EQUIP_GROUP = {
    "22G0": "20DV", "22G1": "20DV",
    "42G0": "40DV", "42G1": "40DV", "45G0": "40DV", "45G1": "40DV",
    "L5G1": "45DV",
    "22R1": "20RF",
    "42R1": "40RF", "45R1": "40RF",
    "22P1": "20FR", "42P1": "40FR", "42P3": "40FR",
    "22U1": "20OT", "42U1": "40OT",
}

GL_ACCT = {"DRY": "4310", "REEFER": "4320"}

TRN_FIELDS = [
    "PROC_DATE", "VISIT_KEY", "UNIT_NBR", "BL_NBR", "LINE_OP", "BILL_PARTY",
    "EQUIP_GROUP", "TARIFF_REV", "DISCH_DATE", "FREE_DAYS", "FREE_START",
    "FREE_END", "GATE_OUT_DATE", "TIER", "FIRST_DATE", "LAST_DATE", "DAYS",
    "RATE", "AMOUNT", "GL_ACCT",
]
EXC_FIELDS = ["PROC_DATE", "VISIT_KEY", "UNIT_NBR", "BILL_PARTY", "REASON", "DETAIL"]
CTL_FIELDS = [
    "PROC_DATE", "UNITS_READ", "UNITS_EXCLUDED", "UNITS_NO_CHARGE",
    "UNITS_RATED", "UNITS_EXCEPTION", "LINES_WRITTEN", "AMOUNT_TOTAL",
]

log = logging.getLogger("DMR210")


# --------------------------------------------------------------------------
# Table loads
# --------------------------------------------------------------------------
def load_tariffs(cn):
    """Return a list of tariff revisions, each with free days and rate tiers."""
    revs = {}
    cur = cn.cursor()
    cur.execute(
        "SELECT TariffRev, EquipClass, FreeDays, EffFrom, EffTo "
        "FROM dbo.TariffFreeTime"
    )
    for rev, equip_class, free_days, eff_from, eff_to in cur.fetchall():
        t = revs.setdefault(
            rev,
            {"rev": rev, "eff_from": eff_from, "eff_to": eff_to,
             "free": {}, "rates": defaultdict(list)},
        )
        t["free"][equip_class] = free_days

    cur.execute(
        "SELECT TariffRev, EquipGroup, TierNo, DayFrom, DayTo, DailyRate "
        "FROM dbo.TariffRate ORDER BY TariffRev, EquipGroup, TierNo"
    )
    for rev, group, tier, day_from, day_to, rate in cur.fetchall():
        revs[rev]["rates"][group].append((tier, day_from, day_to, Decimal(rate)))
    return list(revs.values())


def load_holidays(cn):
    cur = cn.cursor()
    cur.execute("SELECT HolidayDate FROM dbo.TerminalCalendar")
    return {row[0] for row in cur.fetchall()}


def load_terminal_holds(cn):
    """Terminal holds only. Customs, USDA and freight holds do not stop the clock."""
    holds = defaultdict(list)
    cur = cn.cursor()
    cur.execute(
        "SELECT VisitKey, AppliedDate, ReleasedDate "
        "FROM dbo.UnitHold WHERE HoldCode = 'T'"
    )
    for visit, applied, released in cur.fetchall():
        holds[str(visit)].append((applied, released))
    return holds


# --------------------------------------------------------------------------
# Rating
# --------------------------------------------------------------------------
def parse_date(text):
    return datetime.strptime(text.strip(), "%Y-%m-%d").date()


def in_scope(rec):
    return rec["CATEGORY"] == "IMPRT" and rec["FREIGHT_KIND"] == "FCL"


def validate(rec):
    """Return (reason, detail) if the unit cannot be rated, else None."""
    try:
        disch = parse_date(rec["DISCH_DATE"])
        gate_out = parse_date(rec["GATE_OUT_DATE"])
    except ValueError:
        return "E01", "Discharge or gate-out date missing or invalid"
    if gate_out < disch:
        return "E01", "Gate-out date is before discharge date"
    if rec["ISO_TYPE"] not in EQUIP_GROUP:
        return "E02", "ISO type %s not in equipment table" % rec["ISO_TYPE"]
    return None


def tariff_in_effect(tariffs, on_date):
    for t in tariffs:
        if t["eff_from"] <= on_date and (t["eff_to"] is None or on_date <= t["eff_to"]):
            return t
    raise LookupError("No tariff revision in effect on %s" % on_date)


def is_working_day(d, holidays):
    return d.weekday() < 5 and d not in holidays


def free_time(disch, free_days, holidays):
    """First and last free day. Free time starts the first working day after discharge."""
    d = disch
    first = None
    used = 0
    while used < free_days:
        d += ONE_DAY
        if is_working_day(d, holidays):
            used += 1
            if first is None:
                first = d
    return first, d


def count_hold_days(unit_holds, disch, gate_out):
    """Calendar days on terminal hold after discharge, through gate-out."""
    held = set()
    for applied, released in unit_holds:
        d = max(applied, disch + ONE_DAY)
        end = min(released or gate_out, gate_out)
        while d <= end:
            held.add(d)
            d += ONE_DAY
    return len(held)


def assess(rec, proc_date, tariffs, holidays, holds):
    """Return the charge lines for one container. Empty list = no demurrage."""
    disch = parse_date(rec["DISCH_DATE"])
    gate_out = parse_date(rec["GATE_OUT_DATE"])
    group = EQUIP_GROUP[rec["ISO_TYPE"]]
    equip_class = "REEFER" if group.endswith("RF") else "DRY"

    tariff = tariff_in_effect(tariffs, proc_date)

    contract_days = rec["CONTRACT_FREE_DAYS"].strip()
    free_days = int(contract_days) if contract_days else tariff["free"][equip_class]
    free_start, free_end = free_time(disch, free_days, holidays)

    days = (gate_out - free_end).days
    days -= count_hold_days(holds.get(rec["VISIT_KEY"], []), disch, gate_out)
    if days <= 0:
        return []

    tiers = tariff["rates"].get(group)
    if not tiers:
        raise LookupError("No Item 340 rate for %s" % group)

    lines = []
    for tier, day_from, day_to, rate in tiers:
        if days < day_from:
            break
        last = days if day_to is None else min(days, day_to)
        tier_days = last - day_from + 1
        lines.append({
            "PROC_DATE": proc_date,
            "VISIT_KEY": rec["VISIT_KEY"],
            "UNIT_NBR": rec["UNIT_NBR"],
            "BL_NBR": rec["BL_NBR"],
            "LINE_OP": rec["LINE_OP"],
            "BILL_PARTY": rec["BILL_PARTY"],
            "EQUIP_GROUP": group,
            "TARIFF_REV": tariff["rev"],
            "DISCH_DATE": disch,
            "FREE_DAYS": free_days,
            "FREE_START": free_start,
            "FREE_END": free_end,
            "GATE_OUT_DATE": gate_out,
            "TIER": tier,
            "FIRST_DATE": free_end + timedelta(days=day_from),
            "LAST_DATE": free_end + timedelta(days=last),
            "DAYS": tier_days,
            "RATE": rate,
            "AMOUNT": rate * tier_days,
            "GL_ACCT": GL_ACCT[equip_class],
        })
    return lines


# --------------------------------------------------------------------------
# Main
# --------------------------------------------------------------------------
def run(proc_date, data_dir, cn):
    stamp = proc_date.strftime("%Y%m%d")
    tos_path = os.path.join(data_dir, "TOSGATE_%s.csv" % stamp)
    if not os.path.exists(tos_path):
        log.error("input file not found: %s", tos_path)
        return 8

    tariffs = load_tariffs(cn)
    holidays = load_holidays(cn)
    holds = load_terminal_holds(cn)

    counts = defaultdict(int)
    total = Decimal("0")

    # Output files are opened for write, so a rerun replaces the earlier output.
    with open(tos_path, newline="") as f_in, \
         open(os.path.join(data_dir, "DMGTRN_%s.csv" % stamp), "w", newline="") as f_trn, \
         open(os.path.join(data_dir, "DMGEXC_%s.csv" % stamp), "w", newline="") as f_exc:

        trn = csv.DictWriter(f_trn, TRN_FIELDS)
        exc = csv.DictWriter(f_exc, EXC_FIELDS)
        trn.writeheader()
        exc.writeheader()

        for rec in csv.DictReader(f_in):
            counts["read"] += 1

            if not in_scope(rec):
                counts["excluded"] += 1
                continue

            problem = validate(rec)
            if problem:
                exc.writerow({
                    "PROC_DATE": proc_date, "VISIT_KEY": rec["VISIT_KEY"],
                    "UNIT_NBR": rec["UNIT_NBR"], "BILL_PARTY": rec["BILL_PARTY"],
                    "REASON": problem[0], "DETAIL": problem[1],
                })
                counts["exception"] += 1
                continue

            try:
                lines = assess(rec, proc_date, tariffs, holidays, holds)
            except Exception as err:
                # 4.2.2: one bad unit must not stop the night's billing
                log.warning("unit %s skipped: %s", rec["UNIT_NBR"], err)
                continue

            if not lines:
                counts["no_charge"] += 1
                continue

            for line in lines:
                trn.writerow(line)
                counts["lines"] += 1
                total += line["AMOUNT"]
            counts["rated"] += 1

    with open(os.path.join(data_dir, "DMGCTL_%s.csv" % stamp), "w", newline="") as f_ctl:
        ctl = csv.DictWriter(f_ctl, CTL_FIELDS)
        ctl.writeheader()
        ctl.writerow({
            "PROC_DATE": proc_date,
            "UNITS_READ": counts["read"],
            "UNITS_EXCLUDED": counts["excluded"],
            "UNITS_NO_CHARGE": counts["no_charge"],
            "UNITS_RATED": counts["rated"],
            "UNITS_EXCEPTION": counts["exception"],
            "LINES_WRITTEN": counts["lines"],
            "AMOUNT_TOTAL": total,
        })

    log.info(
        "%s read %d excluded %d no charge %d rated %d exceptions %d lines %d amount %s",
        proc_date, counts["read"], counts["excluded"], counts["no_charge"],
        counts["rated"], counts["exception"], counts["lines"], total,
    )
    return 0


def main():
    ap = argparse.ArgumentParser(description="DMR210 import demurrage assessment")
    ap.add_argument("--proc-date", help="yyyy-mm-dd, default yesterday")
    ap.add_argument("--data-dir", default=DATA_DIR)
    args = ap.parse_args()

    logging.basicConfig(
        level=logging.INFO, format="%(asctime)s %(name)s %(levelname)s %(message)s"
    )
    proc_date = parse_date(args.proc_date) if args.proc_date else date.today() - ONE_DAY

    try:
        with pyodbc.connect(CONN_STR) as cn:
            return run(proc_date, args.data_dir, cn)
    except Exception:
        log.exception("DMR210 ended abnormally")
        return 12


if __name__ == "__main__":
    sys.exit(main())
