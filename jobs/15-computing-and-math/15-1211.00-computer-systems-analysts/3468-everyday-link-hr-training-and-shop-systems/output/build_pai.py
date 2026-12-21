#!/usr/bin/env python3
r"""
build_pai.py - builds the nightly Benchline PAI 4.2 load file for site MIA1.

USAGE
    python build_pai.py FOLDER ASOF [--out FOLDER] [--accept-drop]

    FOLDER         folder holding the three exports and the authorization matrix
    ASOF           as-of date, YYYYMMDD: the date in the export file names
    --out          where to write the load file (default: FOLDER)
    --accept-drop  go ahead although the file is much smaller than the last one

    Task Scheduler cannot work out a date, so let PowerShell do it. Change the paths
    to suit. This also keeps the messages in a log:

    powershell -NoProfile -Command "python D:\PAI\build_pai.py D:\PAI\in (Get-Date -Format yyyyMMdd) >> D:\PAI\build_pai.log; exit $LASTEXITCODE"

    Get-Date is right if the 01:00 exports carry the date of the morning they land.
    If they carry the day before, use (Get-Date).AddDays(-1).ToString('yyyyMMdd').

READS (from FOLDER)
    harborhr_employees_ASOF.csv        Windows-1252
    courseledger_completions_ASOF.csv  UTF-8
    benchline_users_ASOF.csv           UTF-8
    QF-145-12_Rev*_Authorization_Matrix.xlsx
        If there is more than one, the latest revision in effect on ASOF is used
        (the revision and effective date are read from row 3 of the sheet).

WRITES
    PAI_MIA1_ASOF.txt

EXIT CODE
    0  file written. Lines starting "NOTE" are worth reading but did not stop it.
    1  something is wrong. The reasons are listed and no file is written.

The file is checked against the whole PAI 4.2 spec in memory before it is written,
under a temporary name that is renamed at the end. A half-written file can never
carry the real name. The exports and the matrix are only read, never changed.

WHAT NEEDS A CODE CHANGE AND WHAT DOES NOT
    In the matrix (no code change): authorization codes, which courses each needs,
    intervals, "also accepted" codes, which codes need an FAA certificate.
    In the tables below: cost centers, job codes, shared logins.
    In the code: the rules on the matrix's "Rules" sheet (completed statuses,
    end-of-month expiry, no authorizations for trainees). If Quality revises that
    sheet, this script has to be changed to match.

Needs Python 3.11 and openpyxl.
"""

import argparse
import calendar
import csv
import io
import os
import re
import sys
import unicodedata
from datetime import date, datetime
from pathlib import Path

import openpyxl

# --------------------------------------------------------------------------
# Site tables
# --------------------------------------------------------------------------
SITE = "MIA1"
VERSION = "4.2"
MAIL_DOMAIN = "palmettoaccessory.com"

# Cost centers 4300-4799. Everything outside that range is OFC.
SHOP_RANGE = range(4300, 4800)
SHOP_BY_COST_CENTER = {
    "4310-10": "HYD",  # Hydraulics
    "4310-20": "PNE",  # Pneumatics
    "4320-10": "ELE",  # Electrical Accessories
    "4320-20": "ELE",  # Avionics
    "4325-10": "ELE",  # Instruments (closed 2024)
    "4330-10": "WHB",  # Wheels & Brakes
    "4340-10": "MCH",  # Machine Shop
    "4340-20": "SPR",  # Plating & NDT
    "4340-30": "SPR",  # Paint & Strip
    "4350-10": "TDC",  # Teardown & Cleaning
    "4500-10": "QAI",  # Receiving Inspection
    "4500-20": "QAI",  # In-Process & Final Insp
    "4500-30": "QAI",  # Quality Assurance
    "4600-10": "STR",  # Stores
    "4600-20": "STR",  # Shipping & Receiving
    "4700-10": "ENG",  # Engineering
    "4700-20": "PPC",  # Production Planning
}

# Job code to role, for people in cost centers 4300-4799.
# Everyone in shop OFC is VIEW whatever their job code.
ROLE_BY_JOB = {
    "T100": "TRNE", "T105": "TRNE",
    "T110": "TECH", "T120": "TECH", "T130": "TECH", "T140": "TECH",
    "T150": "TECH", "T160": "TECH", "T170": "TECH",
    "T210": "LEAD",
    "T220": "SUPV", "T230": "SUPV",
    "Q110": "INSP", "Q120": "INSP", "Q130": "INSP", "Q140": "INSP",
    "Q150": "INSP", "Q200": "INSP", "Q210": "INSP",
    "S110": "STOR", "S120": "STOR", "S130": "STOR", "S200": "STOR",
    "E110": "ENGR", "E120": "ENGR", "E200": "ENGR",
    "P110": "PLAN", "P120": "PLAN", "P200": "PLAN",
}

STATUS_CODES = {"Active": "A", "Leave": "L", "Terminated": "T"}
CERT_CODES = {"A&P": "AP", "Airframe": "AF", "Powerplant": "PP", "Repairman": "RP"}

# Benchline logins that are not a person. Agency technicians are found by their tag.
SHARED_LOGINS = {
    "AUDIT": "Auditor login",
    "BLSUPPORT": "Benchline support login",
    "RECVDOCK": "Shared terminal login",
    "SHIPDOCK": "Shared terminal login",
    "TESTBAY1": "Shared terminal login",
}
AGENCY_TAG = "(AGY)"

COMPLETED_STATUSES = {"Passed", "Completed", "Credit"}
OTHER_STATUSES = {"Failed", "Enrolled"}
NO_AUTH_ROLES = {"TRNE"}
MAX_DROP = 0.10  # stop if P or A records fall by more than this since the last file

HR_COLUMNS = [
    "Employee No", "Badge", "Last Name", "First Name", "MI", "Suffix",
    "Former Last Name", "Status", "Hire Date", "Term Date", "Cost Center",
    "Cost Center Name", "Job Code", "Job Title", "Supervisor No", "Work Email",
    "FAA Cert Type", "FAA Cert No", "Shift"]
CL_COLUMNS = [
    "Login", "Last Name", "First Name", "Employee ID", "Course Code",
    "Course Title", "Status", "Completion Date", "Score", "Delivery"]
BL_COLUMNS = [
    "USER_ID", "USER_NAME", "BADGE", "EXT_EMP_NO", "SHOP", "STAMP_NO", "LAST_LOGIN"]


class Stop(Exception):
    """Something is wrong and no file may be written. Carries a list of reasons."""

    def __init__(self, reasons):
        self.reasons = [reasons] if isinstance(reasons, str) else list(reasons)
        super().__init__("; ".join(self.reasons))


def stop_if(problems):
    if problems:
        raise Stop(problems)


# --------------------------------------------------------------------------
# Small helpers
# --------------------------------------------------------------------------
def letters(text):
    """Capitals A-Z only: accents, spaces, hyphens and apostrophes dropped."""
    plain = unicodedata.normalize("NFKD", text).upper()
    return re.sub(r"[^A-Z]", "", plain)


def us_date(text):
    """M/D/YYYY, with or without leading zeros. Raises ValueError if it is not a date."""
    return datetime.strptime(text, "%m/%d/%Y").date()


def good_through(completed, months):
    """Last day of the month that is `months` months after the month completed."""
    n = completed.year * 12 + completed.month - 1 + months
    year, month = n // 12, n % 12 + 1
    return date(year, month, calendar.monthrange(year, month)[1])


def ymd(d):
    return d.strftime("%Y%m%d") if d else ""


# --------------------------------------------------------------------------
# Reading the exports
# --------------------------------------------------------------------------
def read_csv(path, encoding, columns):
    if not path.is_file():
        raise Stop(f"{path.name} is not in {path.parent}")
    raw = path.read_bytes()
    if not raw.strip():
        raise Stop(f"{path.name} is empty")
    if not raw.endswith(b"\n"):
        raise Stop(f"{path.name} ends in the middle of a line. The export looks cut short")
    if encoding == "cp1252" and not raw.isascii():
        try:
            raw.decode("utf-8")
        except UnicodeDecodeError:
            pass  # as expected: accents in Windows-1252 are not valid UTF-8
        else:
            raise Stop(f"{path.name} is now UTF-8, not Windows-1252. Accented names would be spoiled")
    try:
        text = raw.decode(encoding)
    except UnicodeDecodeError as e:
        raise Stop(f"{path.name} is not {encoding} text ({e})")
    rows = [r for r in csv.reader(io.StringIO(text, newline="")) if r]
    if rows[0] != columns:
        raise Stop(f"{path.name}: the columns have changed. Expected {columns}, found {rows[0]}")
    stop_if([f"{path.name} row {i}: {len(r)} values, expected {len(columns)}"
             for i, r in enumerate(rows[1:], 2) if len(r) != len(columns)])
    if len(rows) == 1:
        raise Stop(f"{path.name} has a header and no rows")
    return [dict(zip(columns, (v.strip() for v in r))) for r in rows[1:]]


# --------------------------------------------------------------------------
# Reading the authorization matrix
# --------------------------------------------------------------------------
def pick_matrix(folder, asof):
    """The latest matrix revision in effect on the as-of date."""
    candidates = []
    for path in sorted(folder.glob("QF-145-12_Rev*_Authorization_Matrix.xlsx")):
        wb = openpyxl.load_workbook(path, data_only=True)
        try:
            stamp = str(wb["Authorizations"]["A3"].value or "")
        except KeyError:
            raise Stop(f"{path.name} has no sheet called Authorizations")
        m = re.search(r"Rev\s+(\S+)\s+effective\s+(\d{1,2}/\d{1,2}/\d{4})", stamp)
        if not m:
            raise Stop(f"{path.name}: cannot find the revision and effective date in Authorizations!A3")
        in_name = re.search(r"_Rev(.+?)_", path.name).group(1)
        if in_name != m.group(1):
            raise Stop(f"{path.name}: the file name says Rev {in_name}, the sheet says Rev {m.group(1)}")
        candidates.append((us_date(m.group(2)), m.group(1), path, wb))
    if not candidates:
        raise Stop(f"No QF-145-12_Rev*_Authorization_Matrix.xlsx in {folder}")
    live = [c for c in candidates if c[0] <= asof]
    if not live:
        raise Stop(f"No authorization matrix in {folder} is in effect on {asof:%m/%d/%Y}")
    newest = max(c[0] for c in live)
    live = [c for c in live if c[0] == newest]
    if len(live) > 1:
        raise Stop("Two authorization matrices have the same effective date: "
                   + ", ".join(c[2].name for c in live))
    return live[0]


def read_matrix(folder, asof):
    effective, rev, path, wb = pick_matrix(folder, asof)
    problems = []

    def cell(v):
        return str(v).strip() if v is not None else ""

    # Courses: interval in months (None = does not expire) and the codes that count
    if "Courses" not in wb.sheetnames:
        raise Stop(f"{path.name} has no sheet called Courses")
    interval, counts_as = {}, {}
    rows = list(wb["Courses"].iter_rows(values_only=True))
    start = next((i for i, r in enumerate(rows) if cell(r[0]) == "Course"), None)
    if start is None or [cell(v) for v in rows[start][:4]] != [
            "Course", "Title", "Interval (months)", "Also accepted"]:
        raise Stop(f"{path.name}: the Courses heading row is not as expected")
    for r in rows[start + 1:]:
        code = cell(r[0])
        if not code:
            continue
        if cell(r[2]).lower() == "initial only":
            interval[code] = None
        elif re.fullmatch(r"[1-9]\d*(\.0)?", cell(r[2])):
            interval[code] = int(float(cell(r[2])))
        else:
            problems.append(f"{path.name}: course {code} has interval '{cell(r[2])}'. "
                            "It must be a number of months or 'Initial only'")
        for c in [code] + [x.strip() for x in re.split(r"[;,]", cell(r[3])) if x.strip()]:
            if counts_as.setdefault(c, code) != code:
                problems.append(f"{path.name}: {c} counts as both {counts_as[c]} and {code}")

    # Authorizations: which courses each needs, and whether it needs a certificate
    rows = list(wb["Authorizations"].iter_rows(values_only=True))
    start = next((i for i, r in enumerate(rows) if cell(r[0]) == "Code"), None)
    if start is None:
        raise Stop(f"{path.name}: cannot find the heading row on the Authorizations sheet")
    head = [cell(v) for v in rows[start]]
    if "FAA certificate" not in head:
        raise Stop(f"{path.name}: there is no 'FAA certificate' column")
    cert_col = head.index("FAA certificate")
    auths = {}
    for r in rows[start + 1:]:
        code = cell(r[0])
        if not code:
            continue
        needs = []
        for i, h in enumerate(head):
            if i < 2 or i == cert_col or not h:
                continue
            mark = cell(r[i]).upper()
            if mark == "X":
                needs.append(h)
                if h not in counts_as:
                    problems.append(f"{path.name}: {code} needs {h}, which is not on the Courses sheet")
            elif mark:
                problems.append(f"{path.name}: {code}/{h} is marked '{cell(r[i])}'. Only X is understood")
        if cell(r[cert_col]).lower() not in ("yes", "no", ""):
            problems.append(f"{path.name}: {code} has FAA certificate '{cell(r[cert_col])}'. Use Yes or blank")
        if not needs:
            problems.append(f"{path.name}: {code} has no courses marked X")
        if code in auths:
            problems.append(f"{path.name}: {code} is listed twice")
        auths[code] = {"name": cell(r[1]), "needs": needs,
                       "cert": cell(r[cert_col]).lower() == "yes"}
    if not auths:
        problems.append(f"{path.name}: the Authorizations sheet lists no codes")
    stop_if(problems)
    return {"file": path.name, "rev": rev, "effective": effective,
            "auths": auths, "interval": interval, "counts_as": counts_as}


# --------------------------------------------------------------------------
# People: HR records, with a rehire's old and new records joined
# --------------------------------------------------------------------------
def load_people(hr):
    """Returns (people, by_number). by_number finds a person by any of their numbers."""
    problems, seen_no, seen_badge, by_mail = [], set(), {}, {}
    for r in hr:
        who = f"HR {r['Employee No']} {r['Last Name']}, {r['First Name']}"
        if not re.fullmatch(r"\d{1,6}", r["Employee No"]):
            problems.append(f"{who}: the employee number is not 1 to 6 digits")
        if r["Employee No"] in seen_no:
            problems.append(f"{who}: the employee number is in the HR export twice")
        seen_no.add(r["Employee No"])
        if r["Status"] not in STATUS_CODES:
            problems.append(f"{who}: unknown status '{r['Status']}'")
        if not re.fullmatch(r"\d{4}-\d{2}", r["Cost Center"]):
            problems.append(f"{who}: cost center '{r['Cost Center']}' is not in the form 4310-10")
        try:
            r["hired"] = us_date(r["Hire Date"])
        except ValueError:
            r["hired"] = date.min
            problems.append(f"{who}: hire date '{r['Hire Date']}' is not a date")
        badge = r["Badge"].lstrip("0")
        if badge:
            if badge in seen_badge:
                problems.append(f"{who}: badge {r['Badge']} also belongs to {seen_badge[badge]}")
            seen_badge[badge] = who
        if not r["Work Email"]:
            problems.append(f"{who}: no work email")
        else:
            by_mail.setdefault(r["Work Email"].lower(), []).append(r)
    stop_if(problems)

    people, by_number = [], {}
    for mail, recs in by_mail.items():
        # The current record first; failing that, the most recent one
        recs.sort(key=lambda r: (r["Status"] != "Terminated", r["hired"]), reverse=True)
        cur = recs[0]
        if sum(r["Status"] != "Terminated" for r in recs) > 1:
            problems.append(f"{mail}: two current HR records share this email "
                            f"({', '.join(r['Employee No'] for r in recs)})")
        first, lasts = letters(cur["First Name"]), {letters(cur["Last Name"])}
        for r in recs:
            lasts |= {letters(r[k]) for k in ("Last Name", "Former Last Name") if r[k]}
        for r in recs[1:]:
            if letters(r["First Name"]) != first or letters(r["Last Name"]) not in (
                    letters(cur["Last Name"]), letters(cur["Former Last Name"])):
                problems.append(f"{mail}: HR {r['Employee No']} and {cur['Employee No']} share this "
                                "email but not a name, so they do not look like a rehire")
        logins = {mail} | {f"{first.lower()}.{letters(r['Former Last Name']).lower()}@{MAIL_DOMAIN}"
                           for r in recs if r["Former Last Name"]}
        p = {"no": cur["Employee No"], "cur": cur, "recs": recs, "mail": mail,
             "status": STATUS_CODES[cur["Status"]],
             "hired": max(r["hired"] for r in recs),
             "name": f"{cur['Last Name']}, {cur['First Name']}",
             "keys": {(last, first) for last in lasts},
             "possible_logins": logins, "login": None, "how": "", "done": {}, "cl_logins": []}
        people.append(p)
        for r in recs:
            by_number[r["Employee No"]] = p
    stop_if(problems)
    people.sort(key=lambda p: int(p["no"]))
    return people, by_number


# --------------------------------------------------------------------------
# Benchline login to HR person
# --------------------------------------------------------------------------
def match_benchline(users, people, by_number, notes):
    """Sets p['login'] and p['how']. Returns the logins that stay out of the file."""
    by_badge = {r["Badge"].lstrip("0"): (p, r) for p in people for r in p["recs"] if r["Badge"].strip("0")}
    by_name = {}
    for p in people:
        for key in p["keys"]:
            by_name.setdefault(key, []).append(p)
    problems, left_out, seen = [], [], set()

    for u in users:
        uid = u["USER_ID"]
        what = f"Benchline login {uid} ({u['USER_NAME']})"
        if uid in seen:
            problems.append(f"{what} is in the user export twice")
        seen.add(uid)
        last, _, first = u["USER_NAME"].replace(AGENCY_TAG, "").partition(",")
        key = (letters(last), letters(first))

        if AGENCY_TAG in u["USER_NAME"]:
            left_out.append((u, "Agency technician"))
            if key in by_name:
                notes.append(f"{what} is tagged agency, but HR has someone with the same name "
                             f"({by_name[key][0]['no']}). If they were hired, they now have two logins")
            continue
        if uid in SHARED_LOGINS:
            left_out.append((u, SHARED_LOGINS[uid]))
            continue

        badge = u["BADGE"].lstrip("0")
        if u["EXT_EMP_NO"]:
            p = by_number.get(u["EXT_EMP_NO"])
            if not p:
                problems.append(f"{what}: EXT_EMP_NO {u['EXT_EMP_NO']} is not in the HR export")
                continue
            how = "Employee number"
            if u["EXT_EMP_NO"] != p["no"]:
                how += f", old HR record {u['EXT_EMP_NO']} (rehire)"
        elif badge in by_badge:
            p, rec = by_badge[badge]
            # A badge that now belongs to somebody else would hand over their authorizations
            if key not in p["keys"]:
                problems.append(f"{what}: badge {u['BADGE']} belongs to {p['name']} ({p['no']}) in HR. "
                                "Correct the badge or the name in Benchline")
                continue
            how = "Badge"
            if rec is not p["cur"]:
                how += f", old HR record {rec['Employee No']} (rehire)"
            elif key[0] != letters(p["cur"]["Last Name"]):
                how += ", former last name in Benchline"
        else:
            found = by_name.get(key, [])
            if len(found) != 1:
                problems.append(
                    f"{what}: " + ("no badge" if not badge else f"badge {u['BADGE']} is not in HR")
                    + (" and nobody in HR has that name. Tag it (AGY), add it to SHARED_LOGINS, or correct it"
                       if not found else
                       f" and the name fits more than one person ({', '.join(x['no'] for x in found)}). "
                       "Enter the right badge in Benchline"))
                continue
            p = found[0]
            how = "Name (badge blank in Benchline)" if not badge else f"Name (badge {u['BADGE']} not in HR)"
            notes.append(f"{what} was matched on name only, to {p['no']} badge {p['cur']['Badge']}")
        if p["login"]:
            problems.append(f"{p['name']} ({p['no']}) has two Benchline logins: {p['login']['USER_ID']} and {uid}")
            continue
        p["login"], p["how"] = u, how
    stop_if(problems)
    return left_out


# --------------------------------------------------------------------------
# CourseLedger to HR person
# --------------------------------------------------------------------------
def match_courseledger(completions, people, users, matrix, asof, notes):
    """Fills p['done']: {course: [completion dates, earliest first]}. Returns unmatched logins."""
    problems, owner = [], {}
    for p in people:
        for login in p["possible_logins"]:
            if login in owner:
                problems.append(f"CourseLedger login {login} could be {owner[login]['name']} "
                                f"({owner[login]['no']}) or {p['name']} ({p['no']})")
            owner[login] = p
    stop_if(problems)

    agency = {letters(u["USER_NAME"].replace(AGENCY_TAG, "")) for u in users if AGENCY_TAG in u["USER_NAME"]}
    unmatched = {}
    for i, c in enumerate(completions, 2):
        login = c["Login"].lower()
        row = f"CourseLedger row {i} ({login}, {c['Course Code']})"
        if c["Status"] not in COMPLETED_STATUSES | OTHER_STATUSES:
            problems.append(f"{row}: unknown status '{c['Status']}'")
            continue
        when = None
        if c["Status"] in COMPLETED_STATUSES:
            try:
                when = us_date(c["Completion Date"])
            except ValueError:
                problems.append(f"{row}: completion date '{c['Completion Date']}' is not a date")
                continue
            if when > asof:
                problems.append(f"{row}: completed {c['Completion Date']}, which is after the as-of date")
                continue
        p = owner.get(login)
        if p is None:
            entry = unmatched.setdefault(login, {
                "agency": letters(c["Last Name"] + c["First Name"]) in agency,
                "key": letters(c["Last Name"] + c["First Name"]), "done": {}})
            done = entry["done"]
        else:
            done = p["done"]
            if login not in p["cl_logins"]:
                p["cl_logins"].append(login)
        course = matrix["counts_as"].get(c["Course Code"])
        if when and course:
            done.setdefault(course, []).append(when)
    stop_if(problems)
    for holder in people + list(unmatched.values()):
        for dates in holder["done"].values():
            dates.sort()
    for p in people:
        p["cl_logins"].sort(key=lambda x: (x != p["mail"], x))
    for login, e in sorted(unmatched.items()):
        if not e["agency"]:
            notes.append(f"CourseLedger login {login} fits nobody in HR. Its training was not used")
    return unmatched


# --------------------------------------------------------------------------
# Authorizations
# --------------------------------------------------------------------------
def authorizations(done, matrix, asof, has_cert):
    """Returns (issued, held_back). held_back = training complete, certificate missing."""
    issued, held_back = [], []
    for code, a in sorted(matrix["auths"].items()):
        if any(c not in done for c in a["needs"]):
            continue
        effective = max(done[c][0] for c in a["needs"])
        limits = [good_through(done[c][-1], matrix["interval"][c])
                  for c in a["needs"] if matrix["interval"][c] is not None]
        expires = min(limits) if limits else None
        rec = {"code": code, "effective": effective, "expires": expires,
               "status": "X" if expires and expires < asof else "C"}
        (held_back if a["cert"] and not has_cert else issued).append(rec)
    return issued, held_back


# --------------------------------------------------------------------------
# Benchline user IDs, shops, roles
# --------------------------------------------------------------------------
def new_user_id(first, last, taken):
    base = letters(first)[:1] + letters(last)
    uid, n = base[:10], 2
    while uid in taken:
        uid = base[:10 - len(str(n))] + str(n)
        n += 1
    return uid


def in_shop_range(p):
    return int(p["cur"]["Cost Center"][:4]) in SHOP_RANGE


def select_people(people, users):
    """Who goes in the file, with user ID, shop, role and supervisor."""
    problems, in_file = [], []
    taken = {u["USER_ID"].upper() for u in users}
    for p in people:  # already in employee number order, which sets the order of new IDs
        if not p["login"] and (p["status"] == "T" or not in_shop_range(p)):
            continue
        in_file.append(p)
        cur = p["cur"]
        if p["login"]:
            p["uid"], p["action"] = p["login"]["USER_ID"], "C"
        else:
            p["uid"], p["action"] = new_user_id(cur["First Name"], cur["Last Name"], taken), "A"
            p["how"] = "No Benchline login. New user ID"
            taken.add(p["uid"])
        if in_shop_range(p):
            p["shop"] = SHOP_BY_COST_CENTER.get(cur["Cost Center"])
            p["role"] = ROLE_BY_JOB.get(cur["Job Code"])
            if not p["shop"]:
                problems.append(f"{p['name']} ({p['no']}): cost center {cur['Cost Center']} "
                                f"({cur['Cost Center Name']}) is not in SHOP_BY_COST_CENTER")
            if not p["role"]:
                problems.append(f"{p['name']} ({p['no']}): job code {cur['Job Code']} "
                                f"({cur['Job Title']}) is not in ROLE_BY_JOB")
        else:
            p["shop"], p["role"] = "OFC", "VIEW"
        if cur["FAA Cert Type"] and cur["FAA Cert Type"] not in CERT_CODES:
            problems.append(f"{p['name']} ({p['no']}): unknown FAA certificate type '{cur['FAA Cert Type']}'")
        if bool(cur["FAA Cert Type"]) != bool(cur["FAA Cert No"]):
            problems.append(f"{p['name']} ({p['no']}): HR has an FAA certificate type without a number, "
                            "or a number without a type")
    stop_if(problems)
    return in_file


# --------------------------------------------------------------------------
# Building and checking the file
# --------------------------------------------------------------------------
def build_records(in_file, by_number, asof):
    lines = [["H", "PAI", VERSION, SITE, ymd(asof)]]
    can_supervise = {p["no"] for p in in_file if p["status"] in "AL"}
    auth_rows = []
    for p in in_file:
        cur = p["cur"]
        boss = by_number.get(cur["Supervisor No"])
        p["supervisor"] = boss["uid"] if boss and boss["no"] in can_supervise else ""
        last = " ".join(x for x in (cur["Last Name"], cur["Suffix"]) if x)
        lines.append(["P", p["action"], p["uid"], p["no"],
                      unicodedata.normalize("NFC", last),
                      unicodedata.normalize("NFC", cur["First Name"]),
                      p["shop"], p["role"], p["supervisor"], p["status"], ymd(p["hired"]),
                      p["mail"], CERT_CODES.get(cur["FAA Cert Type"], ""), cur["FAA Cert No"]])
        auth_rows += [["A", p["uid"], a["code"], a["status"], ymd(a["effective"]), ymd(a["expires"])]
                      for a in p["auths"]]
    auth_rows.sort(key=lambda a: (a[1], a[2]))
    lines += auth_rows
    lines.append(["T", str(len(in_file)), str(len(auth_rows)), str(sum(int(p["no"]) for p in in_file))])
    return ("".join("|".join(r) + "\r\n" for r in lines)).encode("utf-8")


SHOPS = set("HYD PNE ELE WHB MCH SPR TDC QAI STR ENG PPC OFC".split())
ROLES = set("TRNE TECH LEAD SUPV INSP STOR ENGR PLAN VIEW".split())
P_FIELDS = [  # name, required, max length, pattern
    ("REC_TYPE", 1, 1, "P"), ("ACTION", 1, 1, "[AC]"), ("USER_ID", 1, 10, r"\S+"),
    ("EXT_EMP_NO", 1, 6, r"[0-9]+"), ("LAST_NAME", 1, 30, ".+"), ("FIRST_NAME", 1, 20, ".+"),
    ("SHOP", 1, 3, "|".join(SHOPS)), ("ROLE", 1, 4, "|".join(ROLES)),
    ("SUPERVISOR_ID", 0, 10, r"\S+"), ("STATUS", 1, 1, "[ALT]"), ("HIRE_DATE", 1, 8, "DATE"),
    ("EMAIL", 1, 60, r"[^@\s]+@[^@\s]+\.[^@\s]+"), ("FAA_CERT_TYPE", 0, 2, "AP|AF|PP|RP"),
    ("FAA_CERT_NO", 0, 12, r"\S+")]
A_FIELDS = [
    ("REC_TYPE", 1, 1, "A"), ("USER_ID", 1, 10, r"\S+"), ("AUTH_CODE", 1, 6, r"\S+"),
    ("STATUS", 1, 1, "[CX]"), ("EFF_DATE", 1, 8, "DATE"), ("EXP_DATE", 0, 8, "DATE")]


def check_file(data, asof, existing_ids, auth_codes):
    """Checks the finished bytes against PAI 4.2. Returns a list of faults, empty if clean."""
    if data.startswith(b"\xef\xbb\xbf"):
        return ["the file has a byte-order mark"]
    if not data.endswith(b"\r\n") or not data.count(b"\n") == data.count(b"\r\n") == data.count(b"\r"):
        return ["a record does not end in CRLF"]
    recs = [line.split("|") for line in data.decode("utf-8")[:-2].split("\r\n")]
    bad = []

    def check_fields(n, rec, fields):
        if len(rec) != len(fields):
            bad.append(f"line {n}: {len(rec)} fields, expected {len(fields)}")
            return False
        ok = True
        for value, (name, required, longest, pattern) in zip(rec, fields):
            fault = ""
            if not value:
                fault = "is required" if required else ""
            elif value != value.strip() or any(unicodedata.category(ch) == "Cc" for ch in value):
                fault = "has a stray space or control character"
            elif len(value) > longest:
                fault = f"is longer than {longest}"
            elif pattern == "DATE":
                try:
                    if len(value) != 8 or not value.isdigit():
                        raise ValueError
                    datetime.strptime(value, "%Y%m%d")
                except ValueError:
                    fault = "is not a YYYYMMDD date"
            elif not re.fullmatch(pattern, value):
                fault = "is not an allowed value"
            if fault:
                ok = False
                bad.append(f"line {n}: {name} '{value}' {fault}")
        return ok

    if recs[0] != ["H", "PAI", VERSION, SITE, ymd(asof)]:
        bad.append("the header is wrong")
    order = "".join(r[0] for r in recs)
    if not re.fullmatch("HP+A*T", order):
        return bad + ["the records are not in the order H, P, A, T"]
    P = [(n, r) for n, r in enumerate(recs, 1) if r[0] == "P"]
    A = [(n, r) for n, r in enumerate(recs, 1) if r[0] == "A"]
    P = [r for n, r in P if check_fields(n, r, P_FIELDS)]
    A = [r for n, r in A if check_fields(n, r, A_FIELDS)]
    if bad:
        return bad

    ids, numbers = [r[2] for r in P], [int(r[3]) for r in P]
    status = dict(zip(ids, (r[9] for r in P)))
    if len(set(ids)) != len(ids):
        bad.append("a USER_ID is in the file twice")
    if len(set(numbers)) != len(numbers):
        bad.append("an EXT_EMP_NO is in the file twice")
    if numbers != sorted(numbers):
        bad.append("the P records are not in EXT_EMP_NO order")
    for r in P:
        if (r[1] == "C") != (r[2] in existing_ids):
            bad.append(f"{r[2]}: ACTION {r[1]} does not agree with the user table")
        if r[8] and status.get(r[8]) not in ("A", "L"):
            bad.append(f"{r[2]}: supervisor {r[8]} is not on an A or L record in the file")
        if r[11] != r[11].lower():
            bad.append(f"{r[2]}: the email is not lower case")
        if bool(r[12]) != bool(r[13]):
            bad.append(f"{r[2]}: FAA certificate type and number must come together")
        if (r[6] == "OFC") != (r[7] == "VIEW"):
            bad.append(f"{r[2]}: shop {r[6]} does not go with role {r[7]}")
    keys = [(r[1], r[2]) for r in A]
    if keys != sorted(keys):
        bad.append("the A records are not in USER_ID, AUTH_CODE order")
    if len(set(keys)) != len(keys):
        bad.append("an authorization is in the file twice")
    for r in A:
        if status.get(r[1]) not in ("A", "L"):
            bad.append(f"{r[1]} {r[2]}: the user is not on an A or L record in the file")
        if r[2] not in auth_codes:
            bad.append(f"{r[1]} {r[2]}: the code is not in the matrix")
        if (r[3] == "X") != (r[5] != "" and r[5] < ymd(asof)):
            bad.append(f"{r[1]} {r[2]}: status {r[3]} does not agree with expiry {r[5]}")
        if r[4] > ymd(asof) or (r[5] and r[5] < r[4]):
            bad.append(f"{r[1]} {r[2]}: the effective date is after the as-of date or the expiry")
    if recs[-1] != ["T", str(len(P)), str(len(A)), str(sum(numbers))]:
        bad.append("the trailer does not agree with the records")
    return bad


def check_against_last(data, out_folder, asof):
    """A short export can still be a valid file. Compare the counts with the last one."""
    older = sorted(p for p in out_folder.glob(f"PAI_{SITE}_*.txt")
                   if re.fullmatch(rf"PAI_{SITE}_\d{{8}}\.txt", p.name) and p.stem[-8:] < ymd(asof))
    if not older:
        return
    try:
        before = older[-1].read_bytes().decode("utf-8").split("\r\n")[-2].split("|")
        counts = [int(before[1]), int(before[2])]
    except (IndexError, ValueError):
        raise Stop(f"Cannot read the trailer of the last file, {older[-1].name}. Move it out of {out_folder}")
    now = data.decode("utf-8").split("\r\n")[-2].split("|")
    stop_if([f"{int(new)} {kind} records, down from {old} in {older[-1].name}. An export may be "
             "incomplete. If the drop is real, run again with --accept-drop"
             for kind, old, new in (("P", counts[0], now[1]), ("A", counts[1], now[2]))
             if int(new) < old * (1 - MAX_DROP)])


# --------------------------------------------------------------------------
# One run
# --------------------------------------------------------------------------
def build(folder, asof):
    """Does everything except write. Returns the file's bytes and the working data."""
    stamp, notes = ymd(asof), []
    problems, loaded = [], {}
    for name, encoding, columns in (("harborhr_employees", "cp1252", HR_COLUMNS),
                                    ("courseledger_completions", "utf-8-sig", CL_COLUMNS),
                                    ("benchline_users", "utf-8-sig", BL_COLUMNS)):
        try:
            loaded[name] = read_csv(folder / f"{name}_{stamp}.csv", encoding, columns)
        except Stop as e:  # report every bad file at once, not one per night
            problems += e.reasons
    try:
        matrix = read_matrix(folder, asof)
    except Stop as e:
        problems += e.reasons
    stop_if(problems)

    users = loaded["benchline_users"]
    people, by_number = load_people(loaded["harborhr_employees"])
    left_out = match_benchline(users, people, by_number, notes)
    unmatched = match_courseledger(loaded["courseledger_completions"], people, users, matrix, asof, notes)
    in_file = select_people(people, users)
    for p in in_file:
        p["auths"], p["held_back"] = [], []
        if p["status"] != "T" and p["role"] not in NO_AUTH_ROLES:
            p["auths"], p["held_back"] = authorizations(
                p["done"], matrix, asof, bool(p["cur"]["FAA Cert Type"] and p["cur"]["FAA Cert No"]))
        for a in p["held_back"]:
            notes.append(f"{p['name']} ({p['no']}) has the training for {a['code']} but no FAA certificate "
                         "in HR. Not issued. Tell Quality")
    data = build_records(in_file, by_number, asof)
    faults = check_file(data, asof, {u["USER_ID"] for u in users}, set(matrix["auths"]))
    stop_if([f"The file fails the PAI {VERSION} check: {f}" for f in faults])
    return {"data": data, "in_file": in_file, "left_out": left_out, "unmatched": unmatched,
            "matrix": matrix, "people": people, "users": users, "notes": notes}


def write_file(data, target):
    temp = target.with_name(target.name + ".tmp")
    try:
        temp.write_bytes(data)
        os.replace(temp, target)
    finally:
        temp.unlink(missing_ok=True)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Build the Benchline PAI 4.2 load file for MIA1.")
    ap.add_argument("folder", type=Path, help="folder with the three exports and the matrix")
    ap.add_argument("asof", help="as-of date, YYYYMMDD, as in the export file names")
    ap.add_argument("--out", type=Path, help="where to write the file (default: the same folder)")
    ap.add_argument("--accept-drop", action="store_true",
                    help="write the file even if it is much smaller than the last one")
    args = ap.parse_args(argv)
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(errors="replace")  # a log that cannot show accents must not stop the run
    try:
        if not re.fullmatch(r"\d{8}", args.asof):
            raise Stop(f"As-of date '{args.asof}' is not YYYYMMDD")
        try:
            asof = datetime.strptime(args.asof, "%Y%m%d").date()
        except ValueError:
            raise Stop(f"As-of date '{args.asof}' is not a real date")
        out = args.out or args.folder
        for f in {args.folder, out}:
            if not f.is_dir():
                raise Stop(f"Folder {f} does not exist")
        run = build(args.folder, asof)
        if not args.accept_drop:
            check_against_last(run["data"], out, asof)
        target = out / f"PAI_{SITE}_{args.asof}.txt"
        write_file(run["data"], target)
    except Stop as e:  # printed to the same place as everything else, so one log has it all
        print(f"STOPPED. No file was written for {args.asof}.")
        for r in e.reasons:
            print(f"  - {r}")
        return 1
    except Exception as e:  # anything not foreseen must also end without a file
        print(f"STOPPED. No file was written for {args.asof}. Unexpected error: "
              f"{type(e).__name__}: {e}")
        return 1
    for n in run["notes"]:
        print("NOTE ", n)
    trailer = run["data"].decode("utf-8").split("\r\n")[-2].split("|")
    print(f"WROTE {target}: {trailer[1]} people, {trailer[2]} authorizations, hash {trailer[3]}. "
          f"Matrix Rev {run['matrix']['rev']}. {len(run['left_out'])} logins left out.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
