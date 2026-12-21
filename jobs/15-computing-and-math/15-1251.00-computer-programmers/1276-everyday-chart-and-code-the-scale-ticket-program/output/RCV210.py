#!/usr/bin/env python3
# ==============================================================================
# PROGRAM     RCV210   Scale Ticket Edit and Pricing
# SYSTEM      Raw Product Receiving
#
# PURPOSE     Takes the scale tickets for the receiving day just finished, edits
#             them, prices the good ones against the grower contracts and makes
#             the settlement file for Accounts Payable.  Replaces AGRCV21.
#             Specification: RCV210 Rev 1.2, 06/08/2026.
#             Charts:        RCV210_flowcharts.pdf, charts 1 to 14.
#
# HOW IT IS RUN
#   python3 RCV210.py --scale <file> --contracts <file> --parms <file>
#                     --outdir <folder>
#
# SYSTEM FLOWCHART (chart 1)
#   0010  RCV210 Scale Ticket Edit and Pricing
#   Files in
#   0020  SCALETKT_yyyymmdd.DAT   Scale tickets for the receiving day
#   0030  GRCONTR_yyyymmdd.csv    Grower contract extract
#   0040  RCV210.ini              Limits, board assessment and cull schedule
#   Files out (yyyymmdd is the receiving date in the scale file header)
#   0050  GRSETTLE_yyyymmdd.DAT   Settlement interface
#   0060  RCV210-1_yyyymmdd.txt   Grower Receiving Register
#   0070  RCV210-2_yyyymmdd.txt   Receiving Exceptions and control totals
#   To Operations
#   0080  Return code, and a message if the run stops
#
# RETURN CODES
#    0  Ran, no exceptions
#    4  Ran, at least one line on RCV210-2
#   16  Stopped with no output written, or counts out of balance
#
# HOW TO READ THIS PROGRAM WITH THE CHARTS
#   Routine 2000 on the charts is the function p2000_...  A comment that starts
#   with a box number carries the words of that box and sits on the code that
#   does its work.  All rounding is half up, away from zero on a minus amount.
#
# AUTHOR      Carlos Green, Applications Development
# DATE        06/10/2026
#
# CHANGE LOG
#   06/10/2026  C. Green   IS-26-11873  First version
# ==============================================================================
import argparse
import configparser
import contextlib
import csv
import io
import itertools
import os
import re
import sys
from datetime import datetime, timedelta
from decimal import Decimal, ROUND_HALF_UP

RC_GOOD = 0
RC_EXCEPTIONS = 4
RC_STOPPED = 16

# Rounding targets
WHOLE = Decimal("1")
CENT = Decimal("0.01")
THREE_DEC = Decimal("0.001")
ZERO = Decimal("0")

# Units of measure
LB_PER_TON = 2000
LB_PER_CWT = 100

# An unsigned number, and one that may carry a sign
NUMBER = re.compile(r"[0-9]+(\.[0-9]+)?")
SIGNED_NUMBER = re.compile(r"[+-]?[0-9]+(\.[0-9]+)?")

# ---- SCALETKT record layouts: field, start, length ---------------------------
SCALETKT_LENGTH = 100
SCALETKT_HEADER = (
    ("REC-TYPE", 1, 1), ("FILE-ID", 2, 8), ("RECEIVING-DATE", 10, 8),
    ("CREATED", 18, 12))
SCALETKT_DETAIL = (
    ("REC-TYPE", 1, 1), ("SCALE-HOUSE", 2, 2), ("TICKET-NO", 4, 7),
    ("REVISION", 11, 2), ("TICKET-TYPE", 13, 1), ("WEIGH-IN-DATE", 14, 8),
    ("WEIGH-IN-TIME", 22, 4), ("WEIGH-OUT-TIME", 26, 4), ("GROWER-NO", 30, 5),
    ("CONTRACT-NO", 35, 7), ("BLOCK", 42, 6), ("COMMODITY", 48, 2),
    ("HAUL-CODE", 50, 1), ("TRUCK-ID", 51, 6), ("GROSS-LB", 57, 6),
    ("TARE-LB", 63, 6), ("SAMPLE-LB", 69, 4), ("TRASH-LB", 73, 4),
    ("CULL-LB", 77, 4), ("WEIGHMASTER", 81, 3), ("REMARKS", 84, 17))
SCALETKT_TRAILER = (
    ("REC-TYPE", 1, 1), ("DETAIL-COUNT", 2, 6), ("GROSS-TOTAL", 8, 11))

# ---- GRCONTR column headings -------------------------------------------------
GRCONTR_COLUMNS = (
    "GROWER_NO", "GROWER_NAME", "CONTRACT_NO", "STATUS", "COMMODITY",
    "START_DATE", "END_DATE", "CONTRACT_TONS", "TONS_TO_DATE", "BASE_PRICE",
    "OVER_PRICE", "HAUL_RATE")

# ---- Edit table: code and message --------------------------------------------
EDIT_TABLE = {
    "E01": "GROWER/CONTRACT NOT ON FILE",
    "E02": "CONTRACT NOT ACTIVE",
    "E03": "OUTSIDE CONTRACT DATES",
    "E04": "WRONG COMMODITY FOR CONTRACT",
    "E05": "BAD GROSS OR TARE WEIGHT",
    "E06": "NET WEIGHT OUTSIDE LIMITS",
    "E07": "BAD SAMPLE WEIGHTS",
    "E08": "CULLS OVER SCHEDULE",
    "E09": "WEIGHED IN OUTSIDE RECEIVING DAY",
    "W01": "OVER LEGAL GROSS WEIGHT"}

# ---- Print layouts -----------------------------------------------------------
LINES_PER_PAGE = 55
REGISTER_TITLE = ("RCV210-1", "GROWER RECEIVING REGISTER")
EXCEPTION_TITLE = ("RCV210-2", "RECEIVING EXCEPTIONS")
PAGE_HEADING = (
    "POSO RIDGE FARMS{:38}{:<70}PAGE {:>3}",
    "{:<54}RECEIVING DATE {:%m/%d/%Y}{:29}PRINTED {:%m/%d/%Y %H:%M}")
REGISTER_COLUMNS = (
    "                                  NET  TRASH   CULL     CLEAN     BASE"
    "     OVER       GROSS      CULL       HAUL   BOARD        NET",
    "TICKET  RV WEIGHED IN  CM W        LB    PCT    PCT        LB     TONS"
    "     TONS      AMOUNT       ADJ     DEDUCT  ASSESS        PAY",
    "")
EXCEPTION_COLUMNS = (
    "TICKET  RV SH WEIGHED IN   GROWER CONTRACT TRUCK   CM  GROSS LB"
    "  TARE LB  CODE MESSAGE",
    "")
# The figures that end every ticket and total line.  The two minus signs print
# behind the figure, so the amounts go in without their sign.
REGISTER_FIGURES = (
    "{0[BASE-TONS]:9.3f}{0[OVER-TONS]:9.3f}{0[GROSS-AMT]:12,.2f}"
    "{1:10,.2f}{2}{0[HAUL-AMT]:10,.2f}{0[ASSESS-AMT]:8.2f}{3:11,.2f}{4}")
TOTAL_FIGURES = "{0[NET-LB]:>%d,}{0[CLEAN-LB]:>24,}" + REGISTER_FIGURES
MINUS = {True: "-", False: " "}
TOTAL_FIELDS = (
    "TICKETS", "NET-LB", "CLEAN-LB", "BASE-TONS", "OVER-TONS", "GROSS-AMT",
    "CULL-ADJ", "HAUL-AMT", "ASSESS-AMT", "NET-PAY")


# ==============================================================================
# 1000  MAIN LINE                                                        chart 2
# ==============================================================================
def p1000_main_line():
    # 1010 Does the job name all three input files and the output folder?
    parser = argparse.ArgumentParser(
        prog="RCV210", allow_abbrev=False, add_help=False)
    for option in ("--scale", "--contracts", "--parms", "--outdir"):
        parser.add_argument(option, required=True)
    complaint = io.StringIO()
    try:
        with contextlib.redirect_stderr(complaint):
            job = parser.parse_args()
    except SystemExit:
        # 1020 Tell Operations what is wrong with the job command
        print("RCV210: STOPPED, no output written. Job command is not right: "
              + complaint.getvalue().split("error: ")[-1].strip(),
              file=sys.stderr)
        return RC_STOPPED

    day = p2000_read_scale_file(job.scale)
    # 1030 Is the scale file good?
    if day is None:
        return RC_STOPPED

    parms = p3000_read_parameters(job.parms)
    # 1040 Are the parameters good?
    if parms is None:
        return RC_STOPPED

    contracts = p4000_read_contracts(job.contracts)
    # 1050 Is the contract extract good?
    if contracts is None:
        return RC_STOPPED

    tickets = p5000_keep_one_revision(day)
    accepted = p6000_edit_tickets(day, tickets, parms, contracts)
    p9000_price_tickets(accepted, parms, contracts)

    settlement = p11000_build_settlement(day, accepted)
    register = p12000_print_register(day, accepted, contracts)
    exceptions = p13000_print_exceptions(day, tickets)
    p14000_print_control_totals(day, tickets, accepted, exceptions)

    saved = p16000_save_output_files(
        job.outdir, day, settlement, register, exceptions)
    # 1060 Were the three output files saved?
    if not saved:
        return RC_STOPPED

    # 1070 Are the counts in balance?
    if not day["in balance"]:
        # 1080 Tell Operations the counts are out of balance
        print("RCV210: COUNTS OUT OF BALANCE for receiving day "
              f"{day['RECEIVING-DATE']:%m/%d/%Y}. Hold settlement. Expected "
              f"{day['read']} records read = {day['superseded']} superseded + "
              f"{day['voided']} voided + {day['rejected']} rejected + "
              f"{day['accepted']} accepted, and {day['accepted']} settlement "
              f"records; found {day['settled']} settlement records. "
              "See the last page of RCV210-2.", file=sys.stderr)
        return RC_STOPPED

    # 1090 Is anything listed on RCV210-2?
    if any(ticket["codes"] for ticket in tickets):
        return RC_EXCEPTIONS
    return RC_GOOD


# ==============================================================================
# 2000  READ AND BALANCE THE SCALE FILE                                  chart 3
#       Gives back the day's records, or None when the file is no good.
# ==============================================================================
def p2000_read_scale_file(scale_path):
    # 2010 Open the scale ticket file
    # 2020 Is the file there, and can it be read?
    try:
        with open(scale_path, encoding="ascii", errors="replace") as scale_file:
            records = scale_file.read().split("\n")
    except OSError as why:
        # 2030 Tell Operations the file is missing or cannot be read
        print("RCV210: STOPPED, no output written. Scale file is missing or "
              f"cannot be read: {scale_path} ({why.strerror})", file=sys.stderr)
        return None
    if records[-1] == "":           # what follows the last line end
        records.pop()

    headers = []
    trailers = []
    tickets = []
    gross_total = 0
    # 2040 Read the next record
    # 2050 End of the scale file?
    for record_no, record in enumerate(records, start=1):
        kind = record[:1]
        ticket = {name: record[start - 1:start - 1 + length]
                  for name, start, length in SCALETKT_DETAIL}
        # 2060 Is it a full-length header, ticket or trailer record?
        full_length = len(record) == SCALETKT_LENGTH and kind in ("H", "D", "T")
        # 2070 Which kind of record is it?
        if full_length and kind == "H":
            # 2080 Count and keep the header
            headers.append((record_no, {
                name: record[start - 1:start - 1 + length]
                for name, start, length in SCALETKT_HEADER}))
        elif full_length and kind == "T":
            # 2090 Count and keep the trailer
            trailers.append((record_no, {
                name: record[start - 1:start - 1 + length]
                for name, start, length in SCALETKT_TRAILER}))
        # 2100 Are the ticket number, revision and ticket type good?
        elif (full_length and ticket["TICKET-NO"].isdecimal()
                and ticket["REVISION"].isdecimal()
                and ticket["TICKET-TYPE"] in ("O", "C", "V")):
            # 2110 Count the ticket record, add its gross pounds to the total
            #      (blank counts as zero) and keep it
            if ticket["GROSS-LB"].isdecimal():
                gross_total += int(ticket["GROSS-LB"])
            tickets.append(ticket)
        else:
            # 2120 Tell Operations which record is bad and what it holds
            print("RCV210: STOPPED, no output written. Bad record in scale "
                  f"file {scale_path}, record {record_no}: expected "
                  f"{SCALETKT_LENGTH} characters starting with H, D or T and, "
                  "on a ticket, a number in TICKET-NO and REVISION and O, C or "
                  f"V in TICKET-TYPE; found {len(record)} characters, "
                  f"\"{record[:13]}\" in positions 1 to 13.", file=sys.stderr)
            return None

    expected = found = ""
    # 2130 Is there one header, first in the file, with file ID SCALETKT
    #      and a good date?
    receiving_date = None
    if len(headers) == 1:
        with contextlib.suppress(ValueError):
            if re.fullmatch("[0-9]{8}", headers[0][1]["RECEIVING-DATE"]):
                receiving_date = datetime.strptime(
                    headers[0][1]["RECEIVING-DATE"], "%Y%m%d")
    if (len(headers) != 1 or headers[0][0] != 1
            or headers[0][1]["FILE-ID"] != "SCALETKT" or receiving_date is None):
        expected = ("one header, first in the file, with file ID SCALETKT and "
                    "a good receiving date")
        found = f"{len(headers)} header(s)" + "".join(
            f"; record {record_no} has file ID \"{header['FILE-ID']}\" and "
            f"date \"{header['RECEIVING-DATE']}\""
            for record_no, header in headers)
    # 2140 Is there one trailer, last in the file?
    elif len(trailers) != 1 or trailers[0][0] != len(records):
        expected = f"one trailer, last in the file (record {len(records)})"
        found = f"{len(trailers)} trailer(s)" + "".join(
            f"; trailer is record {record_no}" for record_no, _ in trailers)
    # 2150 Does the trailer count equal the ticket records read?
    elif trailers[0][1]["DETAIL-COUNT"] != f"{len(tickets):06d}":
        expected = ("trailer count of "
                    f"\"{trailers[0][1]['DETAIL-COUNT']}\" detail records")
        found = f"{len(tickets)} detail records"
    # 2160 Does the trailer gross total equal the gross pounds added up?
    elif trailers[0][1]["GROSS-TOTAL"] != f"{gross_total:011d}":
        expected = ("trailer gross total of "
                    f"\"{trailers[0][1]['GROSS-TOTAL']}\" pounds")
        found = f"{gross_total} pounds added up from the details"
    if expected:
        # 2170 Tell Operations what was expected and what was found
        print("RCV210: STOPPED, no output written. Scale file does not "
              f"balance: {scale_path}. Expected {expected}. Found {found}.",
              file=sys.stderr)
        return None

    return {"RECEIVING-DATE": receiving_date, "records": tickets,
            "read": len(tickets), "printed": datetime.now()}


# ==============================================================================
# 3000  READ THE PARAMETERS                                              chart 4
#       Gives back the parameters, or None when they are no good.
# ==============================================================================
def p3000_read_parameters(parms_path):
    problem = ""
    ini = configparser.ConfigParser(
        interpolation=None, inline_comment_prefixes=(";",))
    # 3010 Read RCV210.ini
    # 3020 Is the file there, and can it be read?
    try:
        with open(parms_path, encoding="utf-8-sig", errors="replace") as ini_file:
            ini.read_file(ini_file)
    except (OSError, configparser.Error) as why:
        problem = "file is missing or cannot be read: " + " ".join(
            str(why).split())
    if not problem:
        # 3030 Is every limit, rate and cull tier there, and a good number?
        wrong = [
            f"{name} in [{section}] is \"{ini.get(section, name, fallback='')}\""
            for section, name, picture in (
                ("limits", "net_min_lb", NUMBER),
                ("limits", "net_max_lb", NUMBER),
                ("limits", "gross_legal_lb", NUMBER),
                ("receiving_day", "day_start",
                 re.compile("([01][0-9]|2[0-3])[0-5][0-9]")),
                ("assessment", "board_per_cwt", NUMBER))
            if not picture.fullmatch(ini.get(section, name, fallback=""))]
        tiers = []
        if ini.has_section("cull_schedule"):
            tiers = [(name, [part.strip() for part in value.split(",")])
                     for name, value in ini.items("cull_schedule")]
        wrong += [
            f"{name} in [cull_schedule] is \"{', '.join(parts)}\""
            for name, parts in tiers
            if len(parts) != 2 or not NUMBER.fullmatch(parts[0])
            or not SIGNED_NUMBER.fullmatch(parts[1])]
        if not tiers:
            wrong.append("there are no tiers in [cull_schedule]")
        if wrong:
            problem = "missing or not a good value: " + "; ".join(wrong)
    if not problem:
        # 3040 Do the cull tiers run from low percent to high?
        tops = [Decimal(parts[0]) for name, parts in tiers]
        if any(low >= high for low, high in zip(tops, tops[1:])):
            problem = ("[cull_schedule] tiers do not run from low to high: "
                       + ", ".join(str(top) for top in tops))
    if problem:
        # 3050 Tell Operations what is wrong with RCV210.ini
        print("RCV210: STOPPED, no output written. Parameter file "
              f"{parms_path}: {problem}", file=sys.stderr)
        return None

    # 3060 Keep the limits, the day start, the board rate and the cull tiers
    return {
        "net_min_lb": Decimal(ini.get("limits", "net_min_lb")),
        "net_max_lb": Decimal(ini.get("limits", "net_max_lb")),
        "gross_legal_lb": Decimal(ini.get("limits", "gross_legal_lb")),
        "day_start": ini.get("receiving_day", "day_start"),
        "board_per_cwt": Decimal(ini.get("assessment", "board_per_cwt")),
        "cull_schedule": [(Decimal(parts[0]), Decimal(parts[1]))
                          for name, parts in tiers]}


# ==============================================================================
# 4000  READ THE CONTRACTS                                               chart 4
#       Gives back the contracts by CONTRACT_NO, or None when the extract is
#       no good.
# ==============================================================================
def p4000_read_contracts(contracts_path):
    contracts = {}
    problem = ""
    # 4010 Open the contract extract and read its heading row
    # 4020 Is it there, readable, and are all the columns there?
    try:
        with open(contracts_path, encoding="utf-8-sig", errors="replace",
                  newline="") as extract:
            reader = csv.DictReader(extract, strict=True)
            missing = [column for column in GRCONTR_COLUMNS
                       if column not in (reader.fieldnames or [])]
            if missing:
                problem = "heading row has no column " + ", ".join(missing)
            # 4030 Read the next contract
            # 4040 End of the extract?
            for row in () if problem else reader:
                contract = {column: (row[column] or "").strip()
                            for column in GRCONTR_COLUMNS}
                # 4050 Are its dates, tons and prices good, and is the
                #      contract number new?
                acreage = contract["CONTRACT_TONS"] == ""
                wrong = []
                if contract["CONTRACT_NO"] in contracts:
                    wrong.append("CONTRACT_NO is on the extract twice")
                if not contract["CONTRACT_NO"] or None in row:
                    wrong.append("row does not fit the column headings")
                for column in ("START_DATE", "END_DATE"):
                    try:
                        contract[column] = datetime.strptime(
                            contract[column], "%Y-%m-%d")
                    except ValueError:
                        wrong.append(f"{column} is \"{contract[column]}\"")
                # Prices and rates print as ZZ9.99, tons as ZZ,ZZ9.999
                for column, digits in (("CONTRACT_TONS", 5), ("TONS_TO_DATE", 5),
                                       ("BASE_PRICE", 3), ("OVER_PRICE", 3),
                                       ("HAUL_RATE", 3)):
                    if acreage and contract[column] == "" and column in (
                            "CONTRACT_TONS", "OVER_PRICE"):
                        contract[column] = None
                    elif (NUMBER.fullmatch(contract[column])
                            and Decimal(contract[column]) < 10 ** digits):
                        contract[column] = Decimal(contract[column])
                    else:
                        wrong.append(f"{column} is \"{contract[column]}\"")
                if contract["CONTRACT_TONS"] == 0:
                    wrong.append("CONTRACT_TONS is zero (acreage is blank)")
                if wrong:
                    problem = (f"line {reader.line_num}, contract "
                               f"\"{contract['CONTRACT_NO']}\": "
                               + "; ".join(wrong))
                    break
                # 4060 Keep the contract
                contracts[contract["CONTRACT_NO"]] = contract
    except (OSError, csv.Error) as why:
        problem = f"file is missing or cannot be read: {why}"
    # 4070 Was there at least one contract?
    if not problem and not contracts:
        problem = "there are no contracts in the file"
    if problem:
        # 4080 Tell Operations the file, the line and what is wrong
        print("RCV210: STOPPED, no output written. Contract extract "
              f"{contracts_path}: {problem}", file=sys.stderr)
        return None
    return contracts


# ==============================================================================
# 5000  KEEP ONE REVISION PER TICKET                                     chart 5
#       Gives back the tickets to be edited.
# ==============================================================================
def p5000_keep_one_revision(day):
    held = {}
    day["superseded"] = 0
    day["voided"] = 0
    # 5010 Any ticket records left?
    # 5020 Take the next record, in file order
    for record in day["records"]:
        # 5030 Are we already holding this ticket number?
        if record["TICKET-NO"] in held:
            # 5040 Is this revision the same as the one we hold, or higher?
            if record["REVISION"] >= held[record["TICKET-NO"]]["REVISION"]:
                # 5050 Count the one we held as superseded
                day["superseded"] += 1
            else:
                # 5060 Count this record as superseded
                day["superseded"] += 1
                continue
        # 5070 Hold this record for the ticket
        held[record["TICKET-NO"]] = record

    tickets = []
    # 5080 Any held tickets left?
    # 5090 Take the next held ticket
    for ticket in held.values():
        # 5100 Is it a void?
        if ticket["TICKET-TYPE"] == "V":
            # 5110 Count the ticket as voided and do nothing else with it
            day["voided"] += 1
        else:
            # 5120 Send the ticket on to the edits
            tickets.append(ticket)
    return tickets


# ==============================================================================
# 6000  EDIT THE TICKETS                                                 chart 6
#       Gives back the accepted tickets.  Every ticket carries the codes it was
#       listed with; those are the lines of RCV210-2.
# ==============================================================================
def p6000_edit_tickets(day, tickets, parms, contracts):
    accepted = []
    day["rejected"] = 0
    day["accepted"] = 0
    day_start = day["RECEIVING-DATE"] + timedelta(
        hours=int(parms["day_start"][:2]), minutes=int(parms["day_start"][2:]))
    # 6010 Put the tickets in ticket number order
    tickets.sort(key=lambda ticket: ticket["TICKET-NO"])
    # 6020 Any tickets left?
    # 6030 Take the next ticket
    for ticket in tickets:
        ticket["codes"] = []
        p7000_test_contract(day, ticket, contracts)
        p8000_test_weights(ticket, parms)

        # 6040 Was it weighed in inside the receiving day?
        weighed_in = None
        digits = ticket["WEIGH-IN-DATE"] + ticket["WEIGH-IN-TIME"]
        if digits.isdecimal():
            with contextlib.suppress(ValueError):
                weighed_in = datetime.strptime(digits, "%Y%m%d%H%M")
        if weighed_in is None or not (
                day_start <= weighed_in < day_start + timedelta(days=1)):
            # 6050 List it with E09 WEIGHED IN OUTSIDE RECEIVING DAY
            ticket["codes"].append("E09")

        # 6060 Does the ticket have any E code?
        if ticket["codes"]:
            # 6070 Count the ticket as rejected
            day["rejected"] += 1
            continue
        # 6080 Is the gross over the legal gross weight?
        if int(ticket["GROSS-LB"]) > parms["gross_legal_lb"]:
            # 6090 List it with W01 OVER LEGAL GROSS WEIGHT. It is still paid
            ticket["codes"].append("W01")
        # 6100 Count the ticket as accepted and send it on to be priced
        day["accepted"] += 1
        accepted.append(ticket)
    return accepted


# ==============================================================================
# 7000  TEST THE TICKET AGAINST ITS CONTRACT                             chart 7
# ==============================================================================
def p7000_test_contract(day, ticket, contracts):
    # 7010 Is the contract on the extract, under this grower?
    contract = contracts.get(ticket["CONTRACT-NO"])
    if contract is None or contract["GROWER_NO"] != ticket["GROWER-NO"]:
        # 7020 List it with E01 GROWER/CONTRACT NOT ON FILE
        ticket["codes"].append("E01")
        return
    # 7030 Is the contract active (status A)?
    if contract["STATUS"] != "A":
        # 7040 List it with E02 CONTRACT NOT ACTIVE
        ticket["codes"].append("E02")
    # 7050 Is the receiving date within the contract start and end dates?
    if not (contract["START_DATE"] <= day["RECEIVING-DATE"]
            <= contract["END_DATE"]):
        # 7060 List it with E03 OUTSIDE CONTRACT DATES
        ticket["codes"].append("E03")
    # 7070 Is the ticket commodity the same as the contract commodity?
    if ticket["COMMODITY"] != contract["COMMODITY"]:
        # 7080 List it with E04 WRONG COMMODITY FOR CONTRACT
        ticket["codes"].append("E04")


# ==============================================================================
# 8000  TEST THE WEIGHTS AND THE SAMPLE                                  chart 8
#       Adds NET-LB, TRASH-PCT and CULL-PCT to the ticket.
# ==============================================================================
def p8000_test_weights(ticket, parms):
    gross, tare = ticket["GROSS-LB"], ticket["TARE-LB"]
    # 8010 Are gross and tare both numbers above zero, and is gross more than
    #      tare?
    if (gross.isdecimal() and tare.isdecimal()
            and int(gross) > int(tare) > 0):
        # 8020 Net pounds = gross less tare
        ticket["NET-LB"] = int(gross) - int(tare)
        # 8030 Is the net under the lowest or over the highest net allowed?
        if not (parms["net_min_lb"] <= ticket["NET-LB"] <= parms["net_max_lb"]):
            # 8040 List it with E06 NET WEIGHT OUTSIDE LIMITS
            ticket["codes"].append("E06")
    else:
        # 8050 List it with E05 BAD GROSS OR TARE WEIGHT
        ticket["codes"].append("E05")

    sample, trash, cull = (
        ticket["SAMPLE-LB"], ticket["TRASH-LB"], ticket["CULL-LB"])
    # 8060 Is the sample a number above zero, are trash and culls numbers, and
    #      do trash plus culls fit in the sample?
    if (sample.isdecimal() and trash.isdecimal() and cull.isdecimal()
            and int(sample) > 0 and int(trash) + int(cull) <= int(sample)):
        # 8070 Trash percent = trash / sample x 100
        #      Cull percent = culls / sample x 100
        #      Both to 2 decimals, half rounds up
        # All three weights are in tenths of a pound, so the tenths cancel.
        ticket["TRASH-PCT"] = (Decimal(trash) * 100 / Decimal(sample)).quantize(
            CENT, ROUND_HALF_UP)
        ticket["CULL-PCT"] = (Decimal(cull) * 100 / Decimal(sample)).quantize(
            CENT, ROUND_HALF_UP)
        # 8080 Is the cull percent above the last tier of the cull schedule?
        last_top, last_rate = parms["cull_schedule"][-1]
        if ticket["CULL-PCT"] > last_top:
            # 8090 List it with E08 CULLS OVER SCHEDULE
            ticket["codes"].append("E08")
    else:
        # 8100 List it with E07 BAD SAMPLE WEIGHTS
        ticket["codes"].append("E07")


# ==============================================================================
# 9000  PRICE THE TICKETS                                                chart 9
#       Adds the tons and amounts of the settlement record to each ticket.
# ==============================================================================
def p9000_price_tickets(accepted, parms, contracts):
    # 9010 Put the accepted tickets in the order the trucks weighed in, all
    #      scale houses together. Same minute: lower ticket number first
    accepted.sort(key=lambda ticket: (
        ticket["WEIGH-IN-DATE"], ticket["WEIGH-IN-TIME"], ticket["TICKET-NO"]))
    # 9020 Any tickets left?
    # 9030 Take the next ticket
    for ticket in accepted:
        contract = contracts[ticket["CONTRACT-NO"]]
        # 9040 Clean pounds = net pounds x (100 less trash percent) / 100, to
        #      the whole pound, half rounds up
        ticket["CLEAN-LB"] = (
            ticket["NET-LB"] * (100 - ticket["TRASH-PCT"]) / 100).quantize(
                WHOLE, ROUND_HALF_UP)
        # 9050 Clean tons = clean pounds / 2,000
        #      Net tons = net pounds / 2,000
        #      Both to 3 decimals, half rounds up
        clean_tons = (ticket["CLEAN-LB"] / LB_PER_TON).quantize(
            THREE_DEC, ROUND_HALF_UP)
        net_tons = (Decimal(ticket["NET-LB"]) / LB_PER_TON).quantize(
            THREE_DEC, ROUND_HALF_UP)

        p10000_fill_contract(ticket, contract, clean_tons)

        # 9060 Base amount = base tons x base price
        #      Overage amount = overage tons x overage price
        #      Each to the cent, half rounds up
        ticket["BASE-AMT"] = (
            ticket["BASE-TONS"] * contract["BASE_PRICE"]).quantize(
                CENT, ROUND_HALF_UP)
        ticket["OVER-AMT"] = (
            ticket["OVER-TONS"] * (contract["OVER_PRICE"] or ZERO)).quantize(
                CENT, ROUND_HALF_UP)
        # 9070 Find the tier the cull percent falls in
        #      Cull adjustment = clean tons x the rate for that tier, to the
        #      cent. It can be minus
        tier_rate = next(rate for top, rate in parms["cull_schedule"]
                         if ticket["CULL-PCT"] <= top)
        ticket["CULL-ADJ"] = (clean_tons * tier_rate).quantize(
            CENT, ROUND_HALF_UP)
        # 9080 Did our truck haul it (haul code C)?
        if ticket["HAUL-CODE"] == "C":
            # 9090 Haul deduction = net tons x contract haul rate, to the
            #      cent
            ticket["HAUL-AMT"] = (net_tons * contract["HAUL_RATE"]).quantize(
                CENT, ROUND_HALF_UP)
        else:
            # 9100 Haul deduction = zero
            ticket["HAUL-AMT"] = ZERO
        # 9110 Board assessment = clean pounds / 100 x the board rate, to the
        #      cent
        ticket["ASSESS-AMT"] = (
            ticket["CLEAN-LB"] / LB_PER_CWT * parms["board_per_cwt"]).quantize(
                CENT, ROUND_HALF_UP)
        # 9120 Net pay = base + overage + cull adjustment - haul - board
        #      assessment
        ticket["NET-PAY"] = (
            ticket["BASE-AMT"] + ticket["OVER-AMT"] + ticket["CULL-ADJ"]
            - ticket["HAUL-AMT"] - ticket["ASSESS-AMT"])


# ==============================================================================
# 10000  FILL THE CONTRACT                                              chart 10
#        Splits the load into BASE-TONS and OVER-TONS.
# ==============================================================================
def p10000_fill_contract(ticket, contract, clean_tons):
    # 10010 Is it an acreage contract (no contract tons)?
    if contract["CONTRACT_TONS"] is None:
        all_base = True
    # 10020 Is the contract already full?
    elif contract["TONS_TO_DATE"] >= contract["CONTRACT_TONS"]:
        # 10030 All the tons are overage tons
        ticket["BASE-TONS"], ticket["OVER-TONS"] = ZERO, clean_tons
        all_base = False
    # 10040 Does the whole load fit in the tons still open?
    elif clean_tons <= contract["CONTRACT_TONS"] - contract["TONS_TO_DATE"]:
        all_base = True
    else:
        # 10050 Split the load: the tons still open are base tons, the rest
        #       are overage tons
        ticket["BASE-TONS"] = (
            contract["CONTRACT_TONS"] - contract["TONS_TO_DATE"])
        ticket["OVER-TONS"] = clean_tons - ticket["BASE-TONS"]
        all_base = False
    if all_base:
        # 10060 All the tons are base tons
        ticket["BASE-TONS"], ticket["OVER-TONS"] = clean_tons, ZERO
    # 10070 Add the load's clean tons to the contract's tons to date
    contract["TONS_TO_DATE"] += clean_tons


# ==============================================================================
# 11000  BUILD THE SETTLEMENT FILE                                      chart 11
#        Gives back the GRSETTLE records.  Leaves the accepted tickets in
#        register order for 12000.
# ==============================================================================
def p11000_build_settlement(day, accepted):
    receiving_date = f"{day['RECEIVING-DATE']:%Y%m%d}"
    day["settled"] = 0
    clean_lb_total = net_pay_total = ZERO
    # 11010 Put the priced tickets in order by grower, contract, weigh-in and
    #       ticket number
    accepted.sort(key=lambda ticket: (
        ticket["GROWER-NO"], ticket["CONTRACT-NO"], ticket["WEIGH-IN-DATE"],
        ticket["WEIGH-IN-TIME"], ticket["TICKET-NO"]))
    # 11020 Write the header with the receiving date
    settlement = [f"HGRSETTLE{receiving_date}{'':103}"]
    # 11030 Any tickets left?
    # 11040 Take the next ticket
    for ticket in accepted:
        # 11050 Write the settlement record. Count it, and add up clean pounds
        #       and net pay
        # Decimals are implied: scaleb moves the point before the zero fill.
        settlement.append(
            "D"
            + ticket["GROWER-NO"] + ticket["CONTRACT-NO"]
            + ticket["TICKET-NO"] + ticket["REVISION"]
            + receiving_date + ticket["COMMODITY"]
            + f"{ticket['NET-LB']:06d}"
            + f"{ticket['TRASH-PCT'].scaleb(2):05.0f}"
            + f"{ticket['CULL-PCT'].scaleb(2):05.0f}"
            + f"{ticket['CLEAN-LB']:06.0f}"
            + f"{ticket['BASE-TONS'].scaleb(3):06.0f}"
            + f"{ticket['OVER-TONS'].scaleb(3):06.0f}"
            + f"{ticket['BASE-AMT'].scaleb(2):09.0f}"
            + f"{ticket['OVER-AMT'].scaleb(2):09.0f}"
            + f"{'-' if ticket['CULL-ADJ'] < 0 else '+'}"
            + f"{abs(ticket['CULL-ADJ']).scaleb(2):08.0f}"
            + f"{ticket['HAUL-AMT'].scaleb(2):08.0f}"
            + f"{ticket['ASSESS-AMT'].scaleb(2):08.0f}"
            + f"{'-' if ticket['NET-PAY'] < 0 else '+'}"
            + f"{abs(ticket['NET-PAY']).scaleb(2):09.0f}"
            + f"{'W' if 'W01' in ticket['codes'] else ' '}")
        day["settled"] += 1
        clean_lb_total += ticket["CLEAN-LB"]
        net_pay_total += ticket["NET-PAY"]
    # 11060 Write the trailer with the record count, clean pounds and net pay
    settlement.append(
        f"T{day['settled']:06d}{clean_lb_total:09.0f}"
        f"{'-' if net_pay_total < 0 else '+'}"
        f"{abs(net_pay_total).scaleb(2):011.0f}{'':92}")
    return settlement


# ==============================================================================
# 12000  PRINT THE REGISTER                                             chart 12
#        Gives back the pages of RCV210-1.
# ==============================================================================
def p12000_print_register(day, accepted, contracts):
    pages = []
    groups = []                     # (lines kept together, headings to repeat)
    final = dict.fromkeys(TOTAL_FIELDS, ZERO)
    # 12010 Any growers left?
    for grower_no, grower_tickets in itertools.groupby(
            accepted, key=lambda ticket: ticket["GROWER-NO"]):
        grower = dict.fromkeys(TOTAL_FIELDS, ZERO)
        grower_tickets = list(grower_tickets)
        grower_name = contracts[grower_tickets[0]["CONTRACT-NO"]]["GROWER_NAME"]
        # 12020 Print the grower number and name
        grower_line = f"GROWER {grower_no}  {grower_name[:30]}"
        heading = [grower_line]
        # 12030 Any contracts left for this grower?
        for contract_no, contract_tickets in itertools.groupby(
                grower_tickets, key=lambda ticket: ticket["CONTRACT-NO"]):
            contract = contracts[contract_no]
            total = dict.fromkeys(TOTAL_FIELDS, ZERO)
            # 12040 Print the contract number, base price and overage price
            over_price = ("" if contract["OVER_PRICE"] is None
                          else f"{contract['OVER_PRICE']:6.2f}")
            contract_line = (f"  CONTRACT {contract_no}   BASE "
                             f"{contract['BASE_PRICE']:6.2f}   OVER {over_price}")
            heading.append(contract_line)
            # 12050 Any tickets left on this contract?
            # 12060 Take the next ticket and print its line, with a W if it has
            #       a warning
            for ticket in contract_tickets:
                ticket["GROSS-AMT"] = ticket["BASE-AMT"] + ticket["OVER-AMT"]
                date, time = ticket["WEIGH-IN-DATE"], ticket["WEIGH-IN-TIME"]
                line = (
                    f"{ticket['TICKET-NO']} {ticket['REVISION']} "
                    f"{date[4:6]}/{date[6:]} {time[:2]}:{time[2:]} "
                    f"{ticket['COMMODITY']} "
                    f"{'W' if 'W01' in ticket['codes'] else ' '}"
                    f"{ticket['NET-LB']:10,}{ticket['TRASH-PCT']:7.2f}"
                    f"{ticket['CULL-PCT']:7.2f}{ticket['CLEAN-LB']:10,.0f}"
                    + REGISTER_FIGURES.format(
                        ticket,
                        abs(ticket["CULL-ADJ"]), MINUS[ticket["CULL-ADJ"] < 0],
                        abs(ticket["NET-PAY"]), MINUS[ticket["NET-PAY"] < 0]))
                # A heading stays with the first ticket under it
                groups.append((heading + [line], [grower_line, contract_line]
                               if not heading else []))
                heading = []
                # 12070 Add the ticket to the contract, grower and final totals
                for level in (total, grower, final):
                    level["TICKETS"] += 1
                    for field in TOTAL_FIELDS[1:]:
                        level[field] += ticket[field]
            # 12080 Print CONTRACT TOTAL and the clean tons to date with today
            #       added
            limit = ("NO LIMIT" if contract["CONTRACT_TONS"] is None
                     else f"{contract['CONTRACT_TONS']:10,.3f}")
            groups.append((
                [f"  CONTRACT TOTAL {total['TICKETS']:4} TKTS"
                 + (TOTAL_FIGURES % 11).format(
                     total, abs(total["CULL-ADJ"]), MINUS[total["CULL-ADJ"] < 0],
                     abs(total["NET-PAY"]), MINUS[total["NET-PAY"] < 0]),
                 "  CLEAN TONS TO DATE AFTER TODAY "
                 f"{contract['TONS_TO_DATE']:10,.3f} OF {limit}"],
                [grower_line, contract_line]))
        # 12090 Print GROWER TOTAL
        groups.append((
            [f"GROWER TOTAL   {grower['TICKETS']:4} TKTS"
             + (TOTAL_FIGURES % 13).format(
                 grower, abs(grower["CULL-ADJ"]), MINUS[grower["CULL-ADJ"] < 0],
                 abs(grower["NET-PAY"]), MINUS[grower["NET-PAY"] < 0]),
             ""],
            [grower_line]))
    # 12100 Print FINAL TOTAL
    groups.append((
        [f"FINAL TOTAL    {final['TICKETS']:4} TKTS"
         + (TOTAL_FIGURES % 13).format(
             final, abs(final["CULL-ADJ"]), MINUS[final["CULL-ADJ"] < 0],
             abs(final["NET-PAY"]), MINUS[final["NET-PAY"] < 0])],
        []))
    p15000_put_on_pages(day, pages, REGISTER_TITLE, REGISTER_COLUMNS, groups)
    return pages


# ==============================================================================
# 13000  PRINT THE EXCEPTIONS                                           chart 13
#        Gives back the pages of RCV210-2 up to the control totals.
# ==============================================================================
def p13000_print_exceptions(day, tickets):
    pages = []
    groups = []
    # The tickets are in ticket number order and each one's codes in code order
    exceptions = [(ticket, code) for ticket in tickets
                  for code in ticket["codes"]]
    # 13010 Is there anything to list?
    if not exceptions:
        # 13020 Print NO EXCEPTIONS
        groups.append((["NO EXCEPTIONS"], []))
    # 13030 Any codes left to list?
    # 13040 Print the next line, by ticket number and then code: the ticket,
    #       the code and its message
    for ticket, code in exceptions:
        date, time = ticket["WEIGH-IN-DATE"], ticket["WEIGH-IN-TIME"]
        gross, tare = (
            f"{int(weight):,}" if weight.isdecimal() else weight.strip()
            for weight in (ticket["GROSS-LB"], ticket["TARE-LB"]))
        groups.append(([
            f"{ticket['TICKET-NO']} {ticket['REVISION']} "
            f"{ticket['SCALE-HOUSE']} {date[4:6]}/{date[6:]} "
            f"{time[:2]}:{time[2:]}  {ticket['GROWER-NO']}  "
            f"{ticket['CONTRACT-NO']}  {ticket['TRUCK-ID']}  "
            f"{ticket['COMMODITY']}   {gross:>7}  {tare:>7}  "
            f"{code}  {EDIT_TABLE[code]}"], []))
    p15000_put_on_pages(day, pages, EXCEPTION_TITLE, EXCEPTION_COLUMNS, groups)
    return pages


# ==============================================================================
# 14000  PRINT THE CONTROL TOTALS                                       chart 13
#        Adds the last page to RCV210-2.
# ==============================================================================
def p14000_print_control_totals(day, tickets, accepted, pages):
    # 14010 Do superseded + voided + rejected + accepted add up to the records
    #       read?
    # 14020 Are there as many settlement records as accepted tickets?
    if (day["read"] == day["superseded"] + day["voided"] + day["rejected"]
            + day["accepted"]
            and day["settled"] == day["accepted"]):
        # 14030 The counts are in balance
        day["in balance"] = True
        balance_line = "  COUNTS IN BALANCE"
    else:
        # 14040 The counts are out of balance
        day["in balance"] = False
        balance_line = "  *** COUNTS OUT OF BALANCE ***"

    # 14050 Print the counts, the net and clean pounds and the net pay
    warned = sum("W01" in ticket["codes"] for ticket in accepted)
    net_lb = sum(ticket["NET-LB"] for ticket in accepted)
    clean_lb = sum(ticket["CLEAN-LB"] for ticket in accepted)
    net_pay = sum((ticket["NET-PAY"] for ticket in accepted), ZERO)
    lines = [
        "CONTROL TOTALS",
        "",
        f"  DETAIL RECORDS READ{day['read']:39,}",
        f"    LESS SUPERSEDED RECORDS{day['superseded']:33,}",
        f"    LESS VOIDED TICKETS{day['voided']:37,}",
        f"    LESS REJECTED TICKETS{day['rejected']:35,}",
        f"  ACCEPTED TICKETS{day['accepted']:42,}",
        f"  ACCEPTED TICKETS WITH A WARNING{warned:27,}",
        "",
        f"  SETTLEMENT RECORDS WRITTEN{day['settled']:32,}",
        f"  NET LB ACCEPTED{net_lb:43,}",
        f"  CLEAN LB ACCEPTED{clean_lb:41,}",
        f"  NET PAY{abs(net_pay):50,.2f}{MINUS[net_pay < 0]}",
        "",
        "  TICKETS BY CODE"]
    # 14060 Any codes left in the edit table?
    for code, message in EDIT_TABLE.items():
        # 14070 Print the next code, its message and how many tickets had it
        count = sum(code in ticket["codes"] for ticket in tickets)
        lines.append(f"    {code}  {message:<40}{count:11,}")
    # 14080 Print whether the counts are in balance
    lines += ["", balance_line]
    p15000_put_on_pages(day, pages, EXCEPTION_TITLE, (), [(lines, [])])


# ==============================================================================
# 15000  PUT A REPORT ON PAGES                                          chart 14
#        Always starts on a new page.  Adds to the pages it is given, so the
#        page numbers carry on.
# ==============================================================================
def p15000_put_on_pages(day, pages, title, columns, groups):
    # 15010 Begin with no page open
    page = None
    # 15020 Any lines left to print?
    # 15030 Take the next lines that belong together
    for lines, repeated_headings in groups:
        # 15040 Is a page open with room for them (55 lines to a page)?
        if page is None or len(page) + len(
                "\n".join(lines).rstrip().split("\n")) > LINES_PER_PAGE:
            # 15050 Start the next page with the headings. If a grower or
            #       contract carries over, print its heading again
            page = [
                PAGE_HEADING[0].format("", title[1], len(pages) + 1),
                PAGE_HEADING[1].format(
                    title[0], day["RECEIVING-DATE"], "", day["printed"]),
                "", *columns, *repeated_headings]
            pages.append(page)
        # 15060 Print the lines on the page
        page.extend(lines)


# ==============================================================================
# 16000  SAVE THE OUTPUT FILES                                          chart 14
#        Gives back True when all three files are in place.
# ==============================================================================
def p16000_save_output_files(outdir, day, settlement, register, exceptions):
    stamp = f"{day['RECEIVING-DATE']:%Y%m%d}"
    contents = {
        f"GRSETTLE_{stamp}.DAT": "\n".join(settlement) + "\n"}
    for report, pages in (("RCV210-1", register), ("RCV210-2", exceptions)):
        contents[f"{report}_{stamp}.txt"] = "\f".join(
            "\n".join(line.rstrip() for line in page).rstrip("\n") + "\n"
            for page in pages)
    written = []
    try:
        # 16010 Write the three files under temporary names
        # 16020 Were all three written?
        for name, text in contents.items():
            temporary = os.path.join(outdir, name + ".tmp")
            written.append(temporary)
            with open(temporary, "w", encoding="ascii", errors="replace",
                      newline="\n") as output:
                output.write(text)
        # 16030 Give them their real names, replacing any from an earlier run of
        #       the same day
        # 16040 Are all three in place?
        for name in contents:
            os.replace(os.path.join(outdir, name + ".tmp"),
                       os.path.join(outdir, name))
            written.append(os.path.join(outdir, name))
    except OSError as why:
        # 16050 Take away anything this run wrote and tell Operations the files
        #       could not be saved
        for leftover in written:
            with contextlib.suppress(OSError):
                os.remove(leftover)
        print("RCV210: STOPPED, no output written. Output files could not be "
              f"saved in {outdir}: {why}", file=sys.stderr)
        return False
    return True


if __name__ == "__main__":
    sys.exit(p1000_main_line())
