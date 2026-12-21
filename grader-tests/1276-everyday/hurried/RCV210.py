#!/usr/bin/env python3
# ======================================================================
# PROGRAM   RCV210  Scale Ticket Edit and Pricing
# SYSTEM    Raw Product Receiving
# PURPOSE   Balance the day's scale ticket file, keep one revision of each
#           ticket, edit the tickets, price the good ones against the
#           grower contracts, and write the settlement file for Accounts
#           Payable with the register and the exceptions report.
#           Replaces AGRCV21.  Spec: RCV210 rev 1.2, 06/08/2026.
#
# CALL      python3 RCV210.py --scale <file> --contracts <file>
#                             --parms <file> --outdir <folder>
#
# FILES IN  SCALETKT_yyyymmdd.DAT    scale tickets
#           GRCONTR_yyyymmdd.csv     grower contract extract
#           RCV210.ini               limits, assessment, cull schedule
# FILES OUT GRSETTLE_yyyymmdd.DAT    settlement interface to AP
#           RCV210-1_yyyymmdd.txt    Grower Receiving Register
#           RCV210-2_yyyymmdd.txt    Receiving Exceptions, control totals
#           (yyyymmdd = receiving date in the scale file header)
#
# RETURNS   0   ran, no exceptions
#           4   ran, at least one line on RCV210-2
#           16  stopped, no output written, or counts out of balance
#
# CHARTS    RCV210_flowcharts.pdf.  Routine pNNNN_ is routine NNNN on the
#           charts; "# NNNN" comments are the box numbers.
# AUTHOR    Carlos Green, Applications Development
# DATE      06/10/2026
#
# CHANGE LOG
# 06/10/2026  CG  First issue, work order IS-26-11873
# ======================================================================
import argparse
import configparser
import csv
import os
import sys
from datetime import datetime, timedelta
from decimal import Decimal, ROUND_HALF_UP
from itertools import groupby

PROGRAM = "RCV210"
PAGE_LINES = 55
CENT = Decimal("0.01")
MIL = Decimal("0.001")
ZERO = Decimal(0)

MESSAGES = {
    "E01": "GROWER/CONTRACT NOT ON FILE",
    "E02": "CONTRACT NOT ACTIVE",
    "E03": "OUTSIDE CONTRACT DATES",
    "E04": "WRONG COMMODITY FOR CONTRACT",
    "E05": "BAD GROSS OR TARE WEIGHT",
    "E06": "NET WEIGHT OUTSIDE LIMITS",
    "E07": "BAD SAMPLE WEIGHTS",
    "E08": "CULLS OVER SCHEDULE",
    "E09": "WEIGHED IN OUTSIDE RECEIVING DAY",
    "W01": "OVER LEGAL GROSS WEIGHT",
}

# Scale ticket detail: field, start, length (RCV210_record_layouts.xlsx)
DETAIL_FIELDS = [
    ("SCALE_HOUSE", 2, 2), ("TICKET_NO", 4, 7), ("REVISION", 11, 2),
    ("TICKET_TYPE", 13, 1), ("WEIGH_IN_DATE", 14, 8),
    ("WEIGH_IN_TIME", 22, 4), ("GROWER_NO", 30, 5), ("CONTRACT_NO", 35, 7),
    ("COMMODITY", 48, 2), ("HAUL_CODE", 50, 1), ("TRUCK_ID", 51, 6),
    ("GROSS_LB", 57, 6), ("TARE_LB", 63, 6), ("SAMPLE_LB", 69, 4),
    ("TRASH_LB", 73, 4), ("CULL_LB", 77, 4),
]
CONTRACT_COLUMNS = [
    "GROWER_NO", "GROWER_NAME", "CONTRACT_NO", "STATUS", "COMMODITY",
    "START_DATE", "END_DATE", "CONTRACT_TONS", "TONS_TO_DATE",
    "BASE_PRICE", "OVER_PRICE", "HAUL_RATE",
]


class StopRun(Exception):
    """A condition that stops the run: goes to box 0010 on chart 2."""


class JobArguments(argparse.ArgumentParser):
    def error(self, message):           # argparse would end with code 2
        raise StopRun("command line: " + message)


# ---------------------------------------------------------------- helpers
def rnd(value, places):
    """Round half up; a minus amount rounds away from zero (spec 3.7)."""
    return value.quantize(places, rounding=ROUND_HALF_UP)


def is_number(text):
    return text.isascii() and text.isdigit()


def to_decimal(text):
    """Zero or positive or minus decimal; ValueError if not a number."""
    try:
        value = Decimal(text.strip())
    except ArithmeticError:
        raise ValueError(f"'{text}' is not a number") from None
    if not value.is_finite():
        raise ValueError(f"'{text}' is not a number")
    return value


def to_positive(text):
    value = to_decimal(text)
    if value < 0:
        raise ValueError(f"'{text}' is less than zero")
    return value


def to_date(text, pattern, length):
    if len(text) != length:
        raise ValueError(f"'{text}' is not a date")
    return datetime.strptime(text, pattern)


def weigh_in(t):
    """Weigh-in date and time of a ticket, or None if it is not valid."""
    text = t["WEIGH_IN_DATE"] + t["WEIGH_IN_TIME"]
    if not is_number(text):
        return None
    try:
        return to_date(text, "%Y%m%d%H%M", 12)
    except ValueError:
        return None


def digits(value, length, places=0):
    """Zero filled, implied decimal."""
    return str(int(value.scaleb(places))).zfill(length)


def signed(value, length, places):
    """Sign first, then digits. Zero is +."""
    return ("-" if value < 0 else "+") + digits(abs(value), length, places)


def minus(value):
    """Print picture with a trailing minus."""
    return f"{abs(value):,.2f}" + ("-" if value < 0 else " ")


# ---------------------------------------------------------------- 1000
def p1000_read_limits_and_contracts(argv):
    # 1010 Take the file names and output folder from the job
    ap = JobArguments(prog="RCV210.py", allow_abbrev=False)
    for name in ("--scale", "--contracts", "--parms", "--outdir"):
        ap.add_argument(name, required=True)
    args = ap.parse_args(argv)
    # 1020 All given, and is the output folder there?
    if not os.path.isdir(args.outdir):
        raise StopRun(f"output folder {args.outdir} not found")

    # 1030 Read limits, assessment and cull schedule
    ini = configparser.ConfigParser(interpolation=None)
    parms = {}
    # 1040 File there and every value good?
    try:
        with open(args.parms, encoding="utf-8-sig") as f:
            ini.read_file(f)
        for key in ("net_min_lb", "net_max_lb", "gross_legal_lb"):
            parms[key] = to_positive(ini["limits"][key])
        if parms["net_min_lb"] > parms["net_max_lb"]:
            raise ValueError("net_min_lb is more than net_max_lb")
        start = to_date(ini["receiving_day"]["day_start"], "%H%M", 4)
        parms["day_start"] = timedelta(hours=start.hour, minutes=start.minute)
        parms["board_per_cwt"] = to_positive(ini["assessment"]["board_per_cwt"])
        tiers = []
        for n in range(1, len(ini["cull_schedule"]) + 1):
            top, rate = ini["cull_schedule"][f"tier{n}"].split(",")
            tiers.append((to_positive(top), to_decimal(rate)))
        if not tiers or any(a[0] >= b[0] for a, b in zip(tiers, tiers[1:])):
            raise ValueError("cull_schedule tiers are missing or out of order")
        parms["cull_schedule"] = tiers
    except KeyError as e:
        raise StopRun(f"parameter file {args.parms}: {e} is missing") from None
    except (OSError, ValueError, configparser.Error) as e:
        raise StopRun(f"parameter file {args.parms}: {e}") from None

    contracts = {}
    line = 1
    try:
        with open(args.contracts, encoding="utf-8-sig", newline="") as f:
            reader = csv.reader(f)
            # 1050 File there, with the right headings?
            if next(reader, None) != CONTRACT_COLUMNS:
                raise ValueError("heading row is not the GRCONTR layout")
            # 1060 Read next contract / 1070 Past the last contract?
            for row in reader:
                line = reader.line_num
                # 1080 Is the contract line good?
                if len(row) != len(CONTRACT_COLUMNS):
                    raise ValueError(f"{len(CONTRACT_COLUMNS)} columns "
                                     f"expected, {len(row)} found")
                c = dict(zip(CONTRACT_COLUMNS, row))
                if c["CONTRACT_NO"] in contracts:
                    raise ValueError(f"contract {c['CONTRACT_NO']} is on "
                                     "the extract twice")
                for key in ("START_DATE", "END_DATE"):
                    c[key] = to_date(c[key], "%Y-%m-%d", 10)
                acreage = not c["CONTRACT_TONS"].strip()
                for key in ("CONTRACT_TONS", "OVER_PRICE"):
                    c[key] = (None if acreage and not c[key].strip()
                              else to_positive(c[key]))
                for key in ("TONS_TO_DATE", "BASE_PRICE", "HAUL_RATE"):
                    c[key] = to_positive(c[key])
                # 1090 Keep the contract
                contracts[c["CONTRACT_NO"]] = c
    except (OSError, ValueError, csv.Error) as e:
        raise StopRun(f"contract file {args.contracts}, line {line}: "
                      f"{e}") from None
    return args, parms, contracts


# ---------------------------------------------------------------- 2000
def p2000_read_scale_file(path):
    # 2010 Is the file there and can it be read?
    try:
        with open(path, encoding="latin-1", newline="") as f:
            lines = f.read().split("\n")
    except OSError as e:
        raise StopRun(f"scale file {path}: {e}") from None
    if lines[-1] == "":
        lines.pop()

    where = f"scale file {path}"
    tickets, headers, trailers, gross_total = [], [], [], 0
    # 2020 Read next record / 2030 Past the last record?
    for n, line in enumerate(lines, 1):
        rec = line.rstrip("\r").ljust(100)
        # 2040 Is it a ticket (D) record?
        if rec[0] == "D":
            t = {name: rec[s - 1:s - 1 + length]
                 for name, s, length in DETAIL_FIELDS}
            # 2050 Can ticket number, revision and type be read?
            if not (is_number(t["TICKET_NO"]) and is_number(t["REVISION"])
                    and t["TICKET_TYPE"] in ("O", "C", "V")):
                raise StopRun(f"{where}, record {n}: bad ticket number, "
                              f"revision or type '{rec[3:13]}'")
            # 2060 Count it, add its gross pounds, hold the ticket
            if is_number(t["GROSS_LB"]):
                gross_total += int(t["GROSS_LB"])
            tickets.append(t)
        # 2070 Is it a header or a trailer?
        elif rec[0] == "H":
            headers.append((n, rec))        # 2080 Set it aside
        elif rec[0] == "T":
            trailers.append((n, rec))       # 2080 Set it aside
        else:
            raise StopRun(f"{where}, record {n}: record type H, D or T "
                          f"expected, '{rec[0]}' found")

    # 2090 One header, first, with ID SCALETKT and a good date?
    if len(headers) != 1 or headers[0][0] != 1:
        raise StopRun(f"{where}: one header expected as first record, "
                      f"{len(headers)} found"
                      + (f", at record {headers[0][0]}" if headers else ""))
    header = headers[0][1]
    if header[1:9] != "SCALETKT":
        raise StopRun(f"{where}: file ID SCALETKT expected in header, "
                      f"'{header[1:9]}' found")
    try:
        if not is_number(header[9:17]):
            raise ValueError
        receiving_date = to_date(header[9:17], "%Y%m%d", 8)
    except ValueError:
        raise StopRun(f"{where}: receiving date YYYYMMDD expected in header, "
                      f"'{header[9:17]}' found") from None
    # 2100 One trailer, last?
    if len(trailers) != 1 or trailers[0][0] != len(lines):
        raise StopRun(f"{where}: one trailer expected as last record, "
                      f"{len(trailers)} found"
                      + (f", at record {trailers[0][0]} of {len(lines)}"
                         if trailers else ""))
    trailer = trailers[0][1]
    # 2110 Does the trailer count equal the tickets read?
    if not is_number(trailer[1:7]) or int(trailer[1:7]) != len(tickets):
        raise StopRun(f"{where}: trailer expects '{trailer[1:7]}' detail "
                      f"records, {len(tickets)} found")
    # 2120 Does the trailer gross equal the gross added up?
    if not is_number(trailer[7:18]) or int(trailer[7:18]) != gross_total:
        raise StopRun(f"{where}: trailer expects gross total "
                      f"'{trailer[7:18]}', {gross_total} found")
    return receiving_date, tickets


# ---------------------------------------------------------------- 3000
def p3000_keep_one_revision(records, counts):
    held = {}
    # 3010 Take next ticket record / 3020 Past the last one?
    for t in records:
        earlier = held.get(t["TICKET_NO"])
        # 3030 Already holding this ticket number?
        if earlier is None:
            held[t["TICKET_NO"]] = t            # 3040 Hold it
        # 3050 Is this revision the same or higher?
        elif int(t["REVISION"]) >= int(earlier["REVISION"]):
            held[t["TICKET_NO"]] = t            # 3060 Hold this one instead
            counts["superseded"] += 1           # 3060 count the other
        else:
            counts["superseded"] += 1           # 3070 Count as superseded

    live = []
    # 3080 Take next held ticket / 3090 Past the last one?
    for number in sorted(held):
        # 3100 Is it a void?
        if held[number]["TICKET_TYPE"] == "V":
            counts["voided"] += 1               # 3110 Count as voided
        else:
            live.append(held[number])           # 3120 Send on to the edits
    return live


# ---------------------------------------------------------------- 4000
def p4000_edit_tickets(tickets, contracts, parms, receiving_date, counts):
    accepted, exceptions = [], []
    day_start = receiving_date + parms["day_start"]
    day_end = day_start + timedelta(days=1)

    # 4010 Take next ticket / 4020 Past the last one?
    for t in tickets:                           # already in ticket order
        codes = []
        # 4030 Is the contract on file for this grower?
        c = contracts.get(t["CONTRACT_NO"])
        if c is None or c["GROWER_NO"] != t["GROWER_NO"]:
            codes.append("E01")                 # 4040
        else:
            # 4050 Is the contract active?
            if c["STATUS"] != "A":
                codes.append("E02")             # 4060
            # 4070 Is the receiving date inside the contract dates?
            if not c["START_DATE"] <= receiving_date <= c["END_DATE"]:
                codes.append("E03")             # 4080
            # 4090 Is it the contract commodity?
            if t["COMMODITY"] != c["COMMODITY"]:
                codes.append("E04")             # 4100

        # 4110 Are gross and tare good, gross more than tare?
        gross, tare = t["GROSS_LB"], t["TARE_LB"]
        if not (is_number(gross) and is_number(tare)
                and int(gross) > int(tare) > 0):
            codes.append("E05")                 # 4120
        else:
            # 4130 Net pounds = gross less tare
            t["NET_LB"] = Decimal(gross) - Decimal(tare)
            # 4140 Is net inside the limits?
            if not parms["net_min_lb"] <= t["NET_LB"] <= parms["net_max_lb"]:
                codes.append("E06")             # 4150

        # 4160 Are the sample weights good?
        sample, trash, cull = t["SAMPLE_LB"], t["TRASH_LB"], t["CULL_LB"]
        if not (is_number(sample) and is_number(trash) and is_number(cull)
                and int(sample) > 0
                and int(trash) + int(cull) <= int(sample)):
            codes.append("E07")                 # 4170
        else:
            # 4180 Figure trash percent and cull percent
            t["TRASH_PCT"] = rnd(Decimal(trash) * 100 / Decimal(sample), CENT)
            t["CULL_PCT"] = rnd(Decimal(cull) * 100 / Decimal(sample), CENT)
            # 4190 Is cull percent above the last tier?
            if t["CULL_PCT"] > parms["cull_schedule"][-1][0]:
                codes.append("E08")             # 4200

        # 4210 Weighed in inside the receiving day?
        t["WEIGH_IN"] = weigh_in(t)
        if t["WEIGH_IN"] is None or not day_start <= t["WEIGH_IN"] < day_end:
            codes.append("E09")                 # 4220

        # 4230 Any E code on this ticket?
        t["WARN_FLAG"] = " "
        if codes:
            counts["rejected"] += 1             # 4240 Count as rejected
        else:
            # 4250 Is gross over the legal limit?
            if Decimal(gross) > parms["gross_legal_lb"]:
                codes.append("W01")             # 4260 Note W01, mark W
                t["WARN_FLAG"] = "W"
                counts["warned"] += 1
            counts["accepted"] += 1             # 4270 Count as accepted
            accepted.append(t)
        exceptions.extend((t, code) for code in codes)
    return accepted, exceptions


# ---------------------------------------------------------------- 5000
def p5000_price_tickets(accepted, contracts, parms):
    # 5010 Put in grower, contract, weigh-in, ticket order.  A contract has
    #      one grower, so this is also the order the contract is filled in.
    accepted.sort(key=lambda t: (t["GROWER_NO"], t["CONTRACT_NO"],
                                 t["WEIGH_IN"], t["TICKET_NO"]))
    to_date_tons = {no: c["TONS_TO_DATE"] for no, c in contracts.items()}

    # 5020 Take next ticket / 5030 Past the last one?
    for t in accepted:
        no = t["CONTRACT_NO"]
        c = contracts[no]
        # 5040 Figure clean pounds, clean tons and net tons
        t["CLEAN_LB"] = rnd(t["NET_LB"] * (100 - t["TRASH_PCT"]) / 100,
                            Decimal(1))
        clean_tons = rnd(t["CLEAN_LB"] / 2000, MIL)
        net_tons = rnd(t["NET_LB"] / 2000, MIL)

        # 5050 Is it an acreage contract?
        if c["CONTRACT_TONS"] is None:
            base_tons = clean_tons              # 5060 All base tons
        # 5070 Is the contract already full?
        elif to_date_tons[no] >= c["CONTRACT_TONS"]:
            base_tons = ZERO                    # 5080 All overage tons
        # 5090 Does the whole load fit?
        elif to_date_tons[no] + clean_tons <= c["CONTRACT_TONS"]:
            base_tons = clean_tons              # 5060 All base tons
        else:
            # 5100 Split the load at the contract tons
            base_tons = c["CONTRACT_TONS"] - to_date_tons[no]
        t["BASE_TONS"] = base_tons
        t["OVER_TONS"] = clean_tons - base_tons
        # 5110 Add clean tons to the contract's tons to date
        to_date_tons[no] += clean_tons

        # 5120 Figure base amount and overage amount
        t["BASE_AMT"] = rnd(t["BASE_TONS"] * c["BASE_PRICE"], CENT)
        t["OVER_AMT"] = rnd(t["OVER_TONS"] * (c["OVER_PRICE"] or ZERO), CENT)
        # 5130 Find the cull tier, figure cull adjustment
        rate = next(r for top, r in parms["cull_schedule"]
                    if t["CULL_PCT"] <= top)
        t["CULL_ADJ"] = rnd(clean_tons * rate, CENT)
        # 5140 Did our truck haul it?
        if t["HAUL_CODE"] == "C":
            t["HAUL_AMT"] = rnd(net_tons * c["HAUL_RATE"], CENT)    # 5150
        else:
            t["HAUL_AMT"] = ZERO                                    # 5160
        # 5170 Figure board assessment
        t["ASSESS_AMT"] = rnd(t["CLEAN_LB"] / 100 * parms["board_per_cwt"],
                              CENT)
        # 5180 Figure net pay
        t["NET_PAY"] = (t["BASE_AMT"] + t["OVER_AMT"] + t["CULL_ADJ"]
                        - t["HAUL_AMT"] - t["ASSESS_AMT"])
    return to_date_tons


# ---------------------------------------------------------------- 6000
def p6000_build_settlement(accepted, receiving_date, counts):
    day = f"{receiving_date:%Y%m%d}"
    # 6010 Put in the header
    out = [("H" + "GRSETTLE" + day).ljust(120)]
    clean_total = net_total = ZERO
    # 6020 Take next accepted ticket / 6030 Past the last one?
    for t in accepted:
        # 6040 Put in a settlement record
        out.append(
            "D" + t["GROWER_NO"] + t["CONTRACT_NO"] + t["TICKET_NO"]
            + t["REVISION"] + day + t["COMMODITY"]
            + digits(t["NET_LB"], 6) + digits(t["TRASH_PCT"], 5, 2)
            + digits(t["CULL_PCT"], 5, 2) + digits(t["CLEAN_LB"], 6)
            + digits(t["BASE_TONS"], 6, 3) + digits(t["OVER_TONS"], 6, 3)
            + digits(t["BASE_AMT"], 9, 2) + digits(t["OVER_AMT"], 9, 2)
            + signed(t["CULL_ADJ"], 8, 2) + digits(t["HAUL_AMT"], 8, 2)
            + digits(t["ASSESS_AMT"], 8, 2) + signed(t["NET_PAY"], 9, 2)
            + t["WARN_FLAG"])
        # 6050 Count it, add to clean pounds and net pay
        counts["written"] += 1
        clean_total += t["CLEAN_LB"]
        net_total += t["NET_PAY"]
    # 6060 Put in the trailer
    out.append(("T" + str(counts["written"]).zfill(6) + digits(clean_total, 9)
                + signed(net_total, 11, 2)).ljust(120))
    return out


# ---------------------------------------------------------------- 7000
REGISTER_HEADS = [
    "                                  NET  TRASH   CULL     CLEAN     BASE"
    "     OVER       GROSS      CULL       HAUL   BOARD        NET",
    "TICKET  RV WEIGHED IN  CM W        LB    PCT    PCT        LB     TONS"
    "     TONS      AMOUNT       ADJ     DEDUCT  ASSESS        PAY",
    "",
]


def total_line(label, width, tickets):
    """A register total line, added up from the ticket amounts."""
    def add(key):
        return sum((t[key] for t in tickets), ZERO)
    return (f"{label:<15}{len(tickets):>{width}} TKTS".ljust(28)
            + f"{add('NET_LB'):>9,}" + " " * 15 + f"{add('CLEAN_LB'):>9,} "
            f"{add('BASE_TONS'):>8.3f} {add('OVER_TONS'):>8.3f}  "
            f"{add('BASE_AMT') + add('OVER_AMT'):>10,.2f} "
            f"{minus(add('CULL_ADJ')):>10} {add('HAUL_AMT'):>9,.2f}  "
            f"{add('ASSESS_AMT'):>6.2f} {minus(add('NET_PAY')):>11}")


def p7000_print_register(accepted, contracts, to_date_tons, report):
    # 7010 Take next grower / 7020 Past the last grower?
    for grower, group in groupby(accepted, key=lambda t: t["GROWER_NO"]):
        of_grower = list(group)
        name = contracts[of_grower[0]["CONTRACT_NO"]]["GROWER_NAME"]
        # 7030 Print grower heading (kept with the lines that follow it)
        p9000_print_lines(report, [f"GROWER {grower}  {name[:30]}"], 3)
        # 7040 Take grower's next contract / 7050 Past the last contract?
        for no, group2 in groupby(of_grower, key=lambda t: t["CONTRACT_NO"]):
            of_contract = list(group2)
            c = contracts[no]
            over = ("  NONE" if c["OVER_PRICE"] is None
                    else f"{c['OVER_PRICE']:>6.2f}")
            # 7060 Print contract heading
            p9000_print_lines(report, [
                f"  CONTRACT {no}   BASE {c['BASE_PRICE']:>6.2f}"
                f"   OVER {over}"], 2)
            # 7070 Take contract's next ticket / 7080 Past the last ticket?
            for t in of_contract:
                # 7090 Print the ticket line
                p9000_print_lines(report, [
                    f"{t['TICKET_NO']} {t['REVISION']} "
                    f"{t['WEIGH_IN']:%m/%d %H:%M} {t['COMMODITY']} "
                    f"{t['WARN_FLAG']}    {t['NET_LB']:>6,} "
                    f"{t['TRASH_PCT']:>6.2f} {t['CULL_PCT']:>6.2f}    "
                    f"{t['CLEAN_LB']:>6,}  {t['BASE_TONS']:>7.3f}  "
                    f"{t['OVER_TONS']:>7.3f}  "
                    f"{t['BASE_AMT'] + t['OVER_AMT']:>10,.2f} "
                    f"{minus(t['CULL_ADJ']):>10} {t['HAUL_AMT']:>9,.2f}  "
                    f"{t['ASSESS_AMT']:>6.2f} {minus(t['NET_PAY']):>11}"])
            limit = ("NO LIMIT" if c["CONTRACT_TONS"] is None
                     else f"{c['CONTRACT_TONS']:>10,.3f}")
            # 7100 Print contract total and tons to date
            p9000_print_lines(report, [
                total_line("  CONTRACT TOTAL", 5, of_contract),
                f"  CLEAN TONS TO DATE AFTER TODAY "
                f"{to_date_tons[no]:>10,.3f} OF {limit}"])
        # 7110 Print grower total
        p9000_print_lines(report, [total_line("GROWER TOTAL", 4, of_grower),
                                   ""])
    # 7120 Print final total
    p9000_print_lines(report, [total_line("FINAL TOTAL", 4, accepted)])


# ---------------------------------------------------------------- 8000
EXCEPTION_HEADS = [
    "TICKET  RV SH WEIGHED IN   GROWER CONTRACT TRUCK   CM  GROSS LB  "
    "TARE LB  CODE MESSAGE",
    "",
]


def p8000_print_exceptions(exceptions, accepted, counts, report):
    def pounds(text):
        return f"{int(text):,}" if is_number(text) else text.strip()

    by_code = dict.fromkeys(MESSAGES, 0)
    # 8010 Anything to list?
    if not exceptions:
        p9000_print_lines(report, ["NO EXCEPTIONS"])            # 8020
    # 8030 Take next line / 8040 Past the last one?
    for t, code in exceptions:                  # in ticket, then code order
        d, h = t["WEIGH_IN_DATE"], t["WEIGH_IN_TIME"]
        # 8050 Print the exception line, count its code
        p9000_print_lines(report, [
            f"{t['TICKET_NO']} {t['REVISION']} {t['SCALE_HOUSE']} "
            f"{d[4:6]}/{d[6:8]} {h[:2]}:{h[2:]}  {t['GROWER_NO']}  "
            f"{t['CONTRACT_NO']}  {t['TRUCK_ID']}  {t['COMMODITY']}   "
            f"{pounds(t['GROSS_LB']):>7}  {pounds(t['TARE_LB']):>7}  "
            f"{code}  {MESSAGES[code]}"])
        by_code[code] += 1

    def count_line(label, value):
        return f"{label:<53}{value:>7,}"

    def big_line(label, text):
        return f"{label:<47}{text}"

    net_lb = sum((t["NET_LB"] for t in accepted), ZERO)
    clean_lb = sum((t["CLEAN_LB"] for t in accepted), ZERO)
    net_pay = sum((t["NET_PAY"] for t in accepted), ZERO)
    # 8060 Start a new page, print the control totals
    report["left"] = 0
    p9000_print_lines(report, [
        "CONTROL TOTALS",
        "",
        count_line("  DETAIL RECORDS READ", counts["read"]),
        count_line("    LESS SUPERSEDED RECORDS", counts["superseded"]),
        count_line("    LESS VOIDED TICKETS", counts["voided"]),
        count_line("    LESS REJECTED TICKETS", counts["rejected"]),
        count_line("  ACCEPTED TICKETS", counts["accepted"]),
        count_line("  ACCEPTED TICKETS WITH A WARNING", counts["warned"]),
        "",
        count_line("  SETTLEMENT RECORDS WRITTEN", counts["written"]),
        big_line("  NET LB ACCEPTED", f"{net_lb:>13,}"),
        big_line("  CLEAN LB ACCEPTED", f"{clean_lb:>13,}"),
        big_line("  NET PAY", f"{minus(net_pay):>13}"),
        "",
        "  TICKETS BY CODE",
    ] + [f"    {code}  {text:<40}    {by_code[code]:>7,}"
         for code, text in MESSAGES.items()] + [""])
    # 8070 Are the counts in balance?
    balanced = (counts["read"] == counts["superseded"] + counts["voided"]
                + counts["rejected"] + counts["accepted"]
                and counts["written"] == counts["accepted"])
    if balanced:
        p9000_print_lines(report, ["  COUNTS IN BALANCE"])              # 8080
    else:
        p9000_print_lines(report, ["  *** COUNTS OUT OF BALANCE ***"])  # 8090
    return balanced


# ---------------------------------------------------------------- 9000
def new_report(number, title, heads, receiving_date, run_time):
    return {"number": number, "title": title, "heads": heads, "page": 0,
            "left": 0, "lines": [], "date": receiving_date, "run": run_time}


def p9000_print_lines(report, lines, room=0):
    """Print lines that stay together; room = lines needed if more."""
    # 9010 Is there room left on the page?
    if report["left"] < max(len([x for x in lines if x]), room):
        # 9020 Start a new page, print the headings
        report["page"] += 1
        feed = "\f" if report["page"] > 1 else ""
        heads = [
            f"{feed}{'POSO RIDGE FARMS':<54}{report['title']:<70}"
            f"PAGE {report['page']:>3}",
            f"{report['number']:<54}RECEIVING DATE "
            f"{report['date']:%m/%d/%Y}".ljust(108)
            + f"PRINTED {report['run']:%m/%d/%Y %H:%M}",
            "",
        ] + report["heads"]
        report["lines"].extend(heads)
        report["left"] = PAGE_LINES - len(heads)
    # 9030 Print the lines
    lines = lines[:report["left"]]      # a spacing line may fall off the page
    report["lines"].extend(lines)
    report["left"] -= len(lines)


# ---------------------------------------------------------------- 10000
def p10000_save_output(outdir, files):
    final = [os.path.join(outdir, name) for name in files]
    temporary = [name + ".tmp" for name in final]
    try:
        # 10010 Write the three files under temporary names
        for path, lines in zip(temporary, files.values()):
            with open(path, "w", encoding="latin-1", newline="\n") as f:
                f.write("\n".join(lines) + "\n")
        # 10020 All written, settlement records all the right length?
        if any(len(rec) != 120 for rec in next(iter(files.values()))):
            raise StopRun("a settlement record is not 120 characters, "
                          "an amount is too big for its field")
        # 10040 Give the files their own names, replacing any earlier run
        for old, new in zip(temporary, final):
            os.replace(old, new)
    except (OSError, ValueError, StopRun) as e:
        # 10030 Erase the temporary files
        for path in temporary:
            if os.path.exists(path):
                os.remove(path)
        raise StopRun(f"output folder {outdir}: {e}") from None


# ---------------------------------------------------------------- 0000
def p0000_main_line(argv):
    counts = dict.fromkeys(("read", "superseded", "voided", "rejected",
                            "accepted", "warned", "written"), 0)
    run_time = datetime.now()
    try:
        args, parms, contracts = p1000_read_limits_and_contracts(argv)  # 1000
        receiving_date, records = p2000_read_scale_file(args.scale)     # 2000
        counts["read"] = len(records)
        live = p3000_keep_one_revision(records, counts)                 # 3000
        accepted, exceptions = p4000_edit_tickets(                      # 4000
            live, contracts, parms, receiving_date, counts)
        to_date_tons = p5000_price_tickets(accepted, contracts, parms)  # 5000
        settlement = p6000_build_settlement(                            # 6000
            accepted, receiving_date, counts)
        register = new_report("RCV210-1", "GROWER RECEIVING REGISTER",
                              REGISTER_HEADS, receiving_date, run_time)
        p7000_print_register(accepted, contracts, to_date_tons,         # 7000
                             register)
        listing = new_report("RCV210-2", "RECEIVING EXCEPTIONS",
                             EXCEPTION_HEADS, receiving_date, run_time)
        balanced = p8000_print_exceptions(exceptions, accepted,         # 8000
                                          counts, listing)
        day = f"{receiving_date:%Y%m%d}"
        p10000_save_output(args.outdir, {                               # 10000
            f"GRSETTLE_{day}.DAT": settlement,
            f"RCV210-1_{day}.txt": register["lines"],
            f"RCV210-2_{day}.txt": listing["lines"]})
    except StopRun as e:
        # 0010 Tell Operations what is wrong
        print(f"{PROGRAM}: STOPPED, no output written. {e}", file=sys.stderr)
        return 16
    # 0020 Are the counts in balance?
    if not balanced:
        # 0030 Tell Operations to hold the settlement
        print(f"{PROGRAM}: COUNTS OUT OF BALANCE, hold settlement. See last "
              f"page of RCV210-2_{day}.txt", file=sys.stderr)
        return 16
    # 0040 Any line on RCV210-2?
    return 4 if exceptions else 0


if __name__ == "__main__":
    sys.exit(p0000_main_line(sys.argv[1:]))
