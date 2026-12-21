# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## build\_pai.py

[Open the file](output/build_pai.py) · Python code, 37 KB

```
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
```

## PAI\_MIA1\_20260213.txt

[Open the file](output/PAI_MIA1_20260213.txt) · text, 24 KB

```
H|PAI|4.2|MIA1|20260213
P|C|MFORBES|100107|Forbes|Mirlande|OFC|VIEW|VIZQUIERDO|A|20040528|mirlande.forbes@palmettoaccessory.com||
P|C|HPEREZ|100119|Pérez|Hugo|PPC|PLAN|JPARK|A|20040913|hugo.perez@palmettoaccessory.com||
P|C|SARDINASA|100123|Sardiñas|Andre|MCH|TECH|MHIDALGO|A|20041105|andre.sardinas@palmettoaccessory.com||
P|C|MHIDALGO|100141|Hidalgo|Maritza|MCH|SUPV|TLEYVA|A|20050301|maritza.hidalgo@palmettoaccessory.com|PP|2433113
P|C|TOUSSAING|100146|Toussaint|Gustavo|ELE|TECH|MIBARRA|A|20050314|gustavo.toussaint@palmettoaccessory.com||
P|C|CSANCHEZ|100153|Sánchez|Camilo|OFC|VIEW||A|20050315|camilo.sanchez@palmettoaccessory.com||
P|C|MHARRIS|100159|Harris|Marco|QAI|INSP|METIENNE2|A|20050322|marco.harris@palmettoaccessory.com||
P|C|ABATISTA|100170|Batista|Anthony|ELE|TECH|MIBARRA|A|20050415|anthony.batista@palmettoaccessory.com|AP|2188739
P|C|CNODARSE|100182|Nodarse|Carlos|WHB|LEAD|NWALKER|A|20050609|carlos.nodarse@palmettoaccessory.com|PP|3650044
P|C|HLUGO|100196|Lugo|Héctor|ELE|TECH|MIBARRA|A|20050701|hector.lugo@palmettoaccessory.com||
P|C|BSANTANA|100218|Santana|Brian|MCH|TECH|MHIDALGO|A|20050819|brian.santana@palmettoaccessory.com||
P|C|VGRANT|100244|Grant|Vanessa|SPR|LEAD|IEDWARDS|A|20051223|vanessa.grant@palmettoaccessory.com||
P|C|RJARAMILLO|100248|Jaramillo|Reginald|QAI|INSP|DCHAVEZ|A|20060203|reginald.jaramillo@palmettoaccessory.com|PP|3982852
P|C|DNODARSE|100251|Nodarse|Diana|ENG|ENGR|WOSPINA|A|20060704|diana.nodarse@palmettoaccessory.com||
P|C|JHARRIS|100260|Harris|Juan|QAI|INSP|METIENNE2|A|20060804|juan.harris@palmettoaccessory.com|RP|3176474
P|C|JPATEL|100264|Patel|Juan|HYD|TECH|OIVANOVA|A|20060922|juan.patel@palmettoaccessory.com||
P|C|PBENNETT|100278|Bennett|Paola|PPC|PLAN|JPARK|A|20061103|paola.bennett@palmettoaccessory.com||
P|C|WJIMENEZ|100284|Jiménez|Wesley|ELE|TECH|MIBARRA|A|20061117|wesley.jimenez@palmettoaccessory.com|AP|2546466
P|C|MKING|100292|King|Marcus|QAI|INSP|METIENNE2|A|20061117|marcus.king@palmettoaccessory.com||
P|C|LDELEON|100305|De León|Leonel|WHB|TECH|NWALKER|A|20061124|leonel.deleon@palmettoaccessory.com||
P|C|YPETROV|100310|Petrov|Yolanda|ENG|ENGR|WOSPINA|A|20061208|yolanda.petrov@palmettoaccessory.com||
P|C|LCARRASCO|100320|Louis|Lisandra|HYD|TECH|OIVANOVA|A|20061226|lisandra.louis@palmettoaccessory.com|AP|2524601
P|C|WPEREZ|100327|Pérez|Wilfredo|ELE|TECH|MIBARRA|A|20070109|wilfredo.perez@palmettoaccessory.com||
P|C|WBARBOSA|100337|Barbosa|Wilfredo|OFC|VIEW|CSANCHEZ|A|20070302|wilfredo.barbosa@palmettoaccessory.com||
P|C|SURIBE|100350|Uribe|Simon|WHB|TECH|NWALKER|A|20070508|simon.uribe@palmettoaccessory.com||
P|C|YRESTREPO|100360|Restrepo|Yesenia|QAI|INSP|METIENNE2|A|20070509|yesenia.restrepo@palmettoaccessory.com|AP|4223199
P|C|RBAPTISTE|100368|Baptiste|Richard|OFC|VIEW|ITHOMPSON|A|20070727|richard.baptiste@palmettoaccessory.com||
P|C|JRODRIGUEZ|100376|Rodríguez|José|HYD|TECH|OIVANOVA|A|20070921|jose.rodriguez@palmettoaccessory.com||
P|C|LFOSTER|100382|Foster|Leonel|PPC|PLAN|JPARK|A|20071018|leonel.foster@palmettoaccessory.com||
P|C|WINFANTE|100394|Infante|Wesley|PNE|TECH|DMUNOZ|A|20071109|wesley.infante@palmettoaccessory.com||
P|C|ITHOMPSON|100400|Thompson|Ileana|OFC|VIEW||A|20080327|ileana.thompson@palmettoaccessory.com||
P|C|PRESTREPO|100411|Restrepo|Patrick|OFC|VIEW|CSANCHEZ|A|20080414|patrick.restrepo@palmettoaccessory.com||
P|C|CBETANCOUR|100423|Betancourt|Carlos|QAI|INSP|METIENNE2|A|20080428|carlos.betancourt@palmettoaccessory.com||
P|C|DMUNOZ|100427|Muñoz|Devon|PNE|SUPV|TLEYVA|A|20080502|devon.munoz@palmettoaccessory.com|RP|3916850
P|C|TPENA|100435|Peña|Tomás|OFC|VIEW|VIZQUIERDO|A|20081006|tomas.pena@palmettoaccessory.com||
P|C|WLAWSON|100445|Lawson|Winston|ELE|TECH|MIBARRA|A|20081022|winston.lawson@palmettoaccessory.com||
P|C|EHODGE|100462|Hodge|Emmanuel|QAI|INSP|METIENNE2|L|20090109|emmanuel.hodge@palmettoaccessory.com||
P|C|MIBARRA|100469|Ospina|Marisol|ELE|SUPV|TLEYVA|A|20090227|marisol.ospina@palmettoaccessory.com|RP|3650577
P|C|DGRANT|100475|Grant|Devon|OFC|VIEW|ITHOMPSON|A|20090327|devon.grant@palmettoaccessory.com||
P|C|ALOPEZ|100487|López|Alexis|HYD|TECH|OIVANOVA|A|20090424|alexis.lopez@palmettoaccessory.com||
P|C|RSANTANA|100497|Santana|Rafael|OFC|VIEW|ITHOMPSON|A|20090501|rafael.santana@palmettoaccessory.com||
P|C|IEDWARDS|100519|Edwards|Iván|SPR|SUPV|TLEYVA|A|20090827|ivan.edwards@palmettoaccessory.com|AP|3307298
P|C|APADRON|100530|Padrón|Andre|STR|STOR|NDUBOIS|A|20091204|andre.padron@palmettoaccessory.com||
P|C|IWHITFIELD|100553|Salazar|Ileana|PNE|TECH|DMUNOZ|A|20100426|ileana.salazar@palmettoaccessory.com|RP|3341650
P|C|AECHEVARRI|100559|Echevarría|Alexis|STR|STOR|NDUBOIS|A|20100729|alexis.echevarria@palmettoaccessory.com||
P|C|ALE|100569|Le|Arthur|OFC|VIEW||A|20100826|arthur.le@palmettoaccessory.com||
P|C|SJARAMILLO|100579|Jaramillo|Sean|HYD|LEAD|OIVANOVA|A|20101015|sean.jaramillo@palmettoaccessory.com|PP|3468481
P|C|JGONZALEZ|100586|González|Jorge|SPR|TECH|IEDWARDS|A|20101021|jorge.gonzalez@palmettoaccessory.com||
P|C|PKING|100598|King|Pierre|PNE|LEAD|DMUNOZ|A|20101130|pierre.king@palmettoaccessory.com|AP|2309688
P|C|MALMEIDA|100602|Almeida|Mirlande|QAI|INSP|RJARAMILLO|A|20101201|mirlande.almeida@palmettoaccessory.com||
P|C|OIVANOVA|100616|Ivanova|Otis|HYD|SUPV|TLEYVA|A|20101216|otis.ivanova@palmettoaccessory.com|AP|3679744
P|C|ECOSTA|100622|Costa Jr|Ernesto|STR|STOR|NDUBOIS|A|20110311|ernesto.costa@palmettoaccessory.com||
P|C|ACAMPBELL|100625|Campbell|Andre|ELE|TECH|MIBARRA|A|20110422|andre.campbell@palmettoaccessory.com||
P|C|FGIBBS|100636|Gibbs III|Felicia|HYD|TECH|OIVANOVA|A|20110620|felicia.gibbs@palmettoaccessory.com||
P|C|SGARCIA|100658|García|Sean|QAI|INSP|METIENNE2|A|20110914|sean.garcia@palmettoaccessory.com|RP|2996793
P|C|MGARCIA|100661|García|Marcus|SPR|TECH|IEDWARDS|A|20111109|marcus.garcia@palmettoaccessory.com||
P|C|VBENNETT|100692|Bennett|Vanessa|ENG|ENGR|WOSPINA|A|20120322|vanessa.bennett@palmettoaccessory.com||
P|C|IHERRERA|100696|Herrera|Iván|STR|STOR|NDUBOIS|A|20120501|ivan.herrera@palmettoaccessory.com||
P|C|FALVAREZ|100702|Álvarez|Felicia|WHB|TECH|NWALKER|A|20120608|felicia.alvarez@palmettoaccessory.com||
P|C|RQUINTANA|100719|Quintana|Rolando|PNE|TECH|DMUNOZ|A|20120814|rolando.quintana@palmettoaccessory.com||
P|C|DCHAVEZ|100738|Chavez|Donna|QAI|INSP||A|20130118|donna.chavez@palmettoaccessory.com|AP|4333466
P|C|SSUAREZ|100750|Suárez|Simon|ELE|TECH|MIBARRA|L|20130125|simon.suarez@palmettoaccessory.com||
P|C|RPANTOJA|100753|Pantoja|Rolando|PNE|TECH|DMUNOZ|A|20130206|rolando.pantoja@palmettoaccessory.com||
P|C|CVALDES|100756|Valdés|Carlos|QAI|INSP|METIENNE2|A|20130322|carlos.valdes@palmettoaccessory.com|AP|2435781
P|C|VVIERA|100765|Viera|Vanessa|MCH|TECH|MHIDALGO|A|20130531|vanessa.viera@palmettoaccessory.com||
P|C|NVELEZ|100770|Vélez|Nelson|QAI|INSP|METIENNE2|A|20130705|nelson.velez@palmettoaccessory.com|RP|3862895
P|C|GRESTREPO|100784|Restrepo|Gustavo|HYD|TECH|OIVANOVA|A|20131203|gustavo.restrepo@palmettoaccessory.com|RP|4151881
P|C|VIZQUIERDO|100794|Izquierdo|Vanessa|OFC|VIEW||A|20140116|vanessa.izquierdo@palmettoaccessory.com||
P|C|RJENKINS|100806|Jenkins|Reinaldo|PNE|TECH|DMUNOZ|A|20140124|reinaldo.jenkins@palmettoaccessory.com||
P|C|RPETROV|100812|Petrov|Reginald|ELE|TECH|MIBARRA|A|20140207|reginald.petrov@palmettoaccessory.com||
P|C|AECHEVARR2|100816|Echevarría|Andrés|STR|STOR|NDUBOIS|A|20140228|andres.echevarria@palmettoaccessory.com||
P|C|NWALKER|100820|Walker|Nelson|WHB|SUPV|TLEYVA|A|20140312|nelson.walker@palmettoaccessory.com|RP|4288965
P|C|YVIERA|100839|Viera|Yunior|STR|STOR|NDUBOIS|A|20140513|yunior.viera@palmettoaccessory.com||
P|C|HHERNANDEZ|100842|Hernández|Héctor|SPR|TECH|IEDWARDS|T|20140516|hector.hernandez@palmettoaccessory.com||
P|C|RCAMPBELL|100858|Campbell|Reginald|ELE|LEAD|MIBARRA|A|20140801|reginald.campbell@palmettoaccessory.com|RP|4286140
P|C|MZAMORA|100863|Zamora|Melissa|ELE|TECH|MIBARRA|T|20140808|melissa.zamora@palmettoaccessory.com||
P|C|EBENNETT|100880|Bennett|Eduardo|STR|STOR|NDUBOIS|A|20141020|eduardo.bennett@palmettoaccessory.com||
P|C|METIENNE|100902|Étienne|Marisol|STR|STOR|NDUBOIS|A|20141113|marisol.etienne@palmettoaccessory.com||
P|C|ROLIVA|100922|Oliva|Reginald|SPR|TECH|IEDWARDS|A|20150410|reginald.oliva@palmettoaccessory.com||
P|C|TCASTILLO|100930|Castillo|Thuy|OFC|VIEW|ALE|A|20150519|thuy.castillo@palmettoaccessory.com||
P|C|SCARDENAS|100940|Cárdenas|Sonia|SPR|TECH|IEDWARDS|A|20150529|sonia.cardenas@palmettoaccessory.com||
P|C|DWALKER|100948|Walker|Dayron|MCH|TECH|MHIDALGO|A|20150717|dayron.walker@palmettoaccessory.com||
P|C|DSALAZAR|100968|Salazar|Dayron|QAI|INSP|DCHAVEZ|A|20150911|dayron.salazar@palmettoaccessory.com|AP|2885443
P|C|SDANIELS|100980|Daniels|Simon|ELE|TECH|MIBARRA|A|20151109|simon.daniels@palmettoaccessory.com||
P|C|DDELGADO|100984|Delgado Jr|Dayron|WHB|TECH|NWALKER|A|20151120|dayron.delgado@palmettoaccessory.com||
P|C|CTOLEDO|100991|Toledo|Carlos|QAI|INSP|RJARAMILLO|T|20160226|carlos.toledo@palmettoaccessory.com||
P|C|VNELSON|101000|Nelson|Viviana|MCH|TECH|MHIDALGO|A|20160309|viviana.nelson@palmettoaccessory.com||
P|C|FNODARSE|101005|Nodarse|Félix|HYD|LEAD|OIVANOVA|A|20160311|felix.nodarse@palmettoaccessory.com||
P|C|MLONDONO|101016|Londoño|Mirlande|PNE|TECH|DMUNOZ|T|20160415|mirlande.londono@palmettoaccessory.com||
P|C|METIENNE2|101029|Étienne|Miguel|QAI|INSP|DCHAVEZ|A|20160512|miguel.etienne@palmettoaccessory.com|RP|3854282
P|C|DRUIZVEGA|101043|Ruiz-Vega|David|WHB|TECH|NWALKER|A|20160727|david.ruizvega@palmettoaccessory.com|RP|3037880
P|C|DBENNETT|101052|Bennett|Denise|STR|STOR|NDUBOIS|A|20160802|denise.bennett@palmettoaccessory.com||
P|C|BGRANT|101059|Grant|Brian|ENG|ENGR|WOSPINA|A|20160805|brian.grant@palmettoaccessory.com||
P|C|EDAWKINS|101062|Dawkins|Edwin|PNE|TECH|DMUNOZ|A|20160906|edwin.dawkins@palmettoaccessory.com||
P|C|KORTEGA|101074|Ortega|Keisha|ENG|ENGR|WOSPINA|A|20161104|keisha.ortega@palmettoaccessory.com||
P|C|WDESIR|101084|Desir|Wilfredo|ELE|LEAD|MIBARRA|A|20170116|wilfredo.desir@palmettoaccessory.com||
P|C|PFUENTES|101088|Fuentes|Paola|STR|STOR|NDUBOIS|A|20170213|paola.fuentes@palmettoaccessory.com||
P|C|TLEYVA|101116|Leyva|Teresa|OFC|VIEW||A|20170516|teresa.leyva@palmettoaccessory.com||
P|C|JPARK|101130|Park|Jeanette|PPC|PLAN|TLEYVA|A|20170602|jeanette.park@palmettoaccessory.com||
P|C|DWRIGHT|101143|Wright|Daniel|SPR|TECH|IEDWARDS|A|20170710|daniel.wright@palmettoaccessory.com||
P|C|MDELACRUZ|101157|De la Cruz|Marco|ELE|TECH|MIBARRA|A|20170821|marco.delacruz@palmettoaccessory.com|PP|2751769
P|C|WCARBALLO|101168|Carballo|Winston|WHB|TECH|NWALKER|A|20170929|winston.carballo@palmettoaccessory.com||
P|C|AGALVEZ|101177|Gálvez|Ariel|TDC|LEAD|NWALKER|A|20171213|ariel.galvez@palmettoaccessory.com|AP|4274113
P|C|AOCONNELL|101183|O'Connell|Ariel|ELE|TECH|MIBARRA|A|20181005|ariel.oconnell@palmettoaccessory.com||
P|C|GDUQUE|101200|Duque|Gloria|HYD|TECH|OIVANOVA|A|20181019|gloria.duque@palmettoaccessory.com||
P|C|ALEYVA|101213|Leyva|Anthony|PNE|TECH|DMUNOZ|A|20181109|anthony.leyva@palmettoaccessory.com||
P|C|OHODGE|101223|Hodge|Osvaldo|SPR|TECH|IEDWARDS|A|20181218|osvaldo.hodge@palmettoaccessory.com||
P|C|AJOHNSON|101233|Johnson|Abigail|QAI|INSP|DCHAVEZ|A|20190204|abigail.johnson@palmettoaccessory.com||
P|C|KINFANTE|101236|Infante|Kevin|ELE|TECH|MIBARRA|T|20190215|kevin.infante@palmettoaccessory.com||
P|C|MCARDENAS|101247|Cárdenas|Marisol|WHB|TECH|NWALKER|A|20190306|marisol.cardenas@palmettoaccessory.com||
P|C|FALMEIDA|101250|Almeida|Félix|QAI|INSP|RJARAMILLO|A|20190328|felix.almeida@palmettoaccessory.com||
P|C|ASARDINAS2|101254|Sardiñas|Angela|ELE|TRNE|MIBARRA|A|20190404|angela.sardinas@palmettoaccessory.com||
P|C|CFIGUEROA|101266|Figueroa|Carlos|MCH|TECH|MHIDALGO|A|20190507|carlos.figueroa@palmettoaccessory.com||
P|C|DHARRIS|101279|Harris|Diana|SPR|TECH|IEDWARDS|A|20190724|diana.harris@palmettoaccessory.com||
P|C|EMACHADO|101296|Machado|Edwin|PPC|PLAN|JPARK|A|20191023|edwin.machado@palmettoaccessory.com||
P|C|YARANGO|101302|Arango|Yesenia|WHB|TRNE|NWALKER|A|20191122|yesenia.arango@palmettoaccessory.com||
P|C|LLEYVA|101311|Leyva|Luis|QAI|INSP|RJARAMILLO|A|20191220|luis.leyva@palmettoaccessory.com||
P|C|DPETROV|101316|Petrov|Darnell|OFC|VIEW|VIZQUIERDO|A|20200122|darnell.petrov@palmettoaccessory.com||
P|C|WOSPINA|101326|Ospina|Wilfredo|ENG|ENGR|TLEYVA|A|20200317|wilfredo.ospina@palmettoaccessory.com||
P|C|SFUENTES|101331|Fuentes|Scott|ELE|TECH|MIBARRA|T|20200501|scott.fuentes@palmettoaccessory.com||
P|C|OBETANCOUR|101341|Betancourt|Oscar|HYD|TECH|OIVANOVA|A|20200619|oscar.betancourt@palmettoaccessory.com||
P|C|LACOSTA|101346|Acosta|Lisandra|TDC|TRNE|NWALKER|A|20200622|lisandra.acosta@palmettoaccessory.com||
P|C|MDANIELS|101354|Daniels|Marco|STR|STOR|NDUBOIS|A|20200717|marco.daniels@palmettoaccessory.com||
P|C|AGARCIA|101372|García|Anthony|OFC|VIEW|VIZQUIERDO|A|20201002|anthony.garcia@palmettoaccessory.com||
P|C|JDUQUE|101382|Duque|Jean|HYD|TECH|OIVANOVA|A|20201009|jean.duque@palmettoaccessory.com|RP|2194891
P|C|LVELEZ|101388|Vélez|Luis|WHB|TECH|NWALKER|A|20201012|luis.velez@palmettoaccessory.com||
P|C|EFERREIRA|101402|Ferreira|Emmanuel|HYD|TECH|OIVANOVA|A|20201127|emmanuel.ferreira@palmettoaccessory.com|PP|2167939
P|C|KVIERA|101408|Viera|Kwame|HYD|TRNE|OIVANOVA|A|20210108|kwame.viera@palmettoaccessory.com||
P|C|NDUBOIS|101412|Dubois|Nicole|STR|STOR|TLEYVA|A|20210122|nicole.dubois@palmettoaccessory.com||
P|C|AJARAMILLO|101425|Jaramillo|Andre|ENG|ENGR|WOSPINA|A|20210514|andre.jaramillo@palmettoaccessory.com||
P|C|DTRAN|101438|Tran|Darnell|WHB|TRNE|NWALKER|A|20210610|darnell.tran@palmettoaccessory.com||
P|C|MMARTINEZ|101446|Martínez|Miguel|STR|STOR|NDUBOIS|A|20210721|miguel.martinez@palmettoaccessory.com||
P|C|AGONZALEZ|101456|González|Adriana|MCH|TRNE|MHIDALGO|A|20210723|adriana.gonzalez@palmettoaccessory.com||
P|C|SDESIR|101467|Desir|Steven|STR|STOR|NDUBOIS|A|20210908|steven.desir@palmettoaccessory.com||
P|C|SNUNEZ|101473|Núñez|Scott|TDC|TRNE|NWALKER|A|20211101|scott.nunez@palmettoaccessory.com||
P|C|WHYPPOLITE|101481|Hyppolite|Wilfredo|TDC|TRNE|NWALKER|A|20220218|wilfredo.hyppolite@palmettoaccessory.com||
P|C|JRODRIGUE2|101489|Rodríguez|José|WHB|TECH|NWALKER|A|20220218|jose.rodriguez2@palmettoaccessory.com||
P|C|ERIVERO|101496|Rivero|Esteban|QAI|INSP|METIENNE2|A|20220302|esteban.rivero@palmettoaccessory.com||
P|C|KDUQUE|101504|Duque|Karen|QAI|INSP|DCHAVEZ|A|20220322|karen.duque@palmettoaccessory.com||
P|C|OGERMAIN|101512|Germain|Orlando|HYD|TECH|OIVANOVA|A|20220525|orlando.germain@palmettoaccessory.com||
P|C|CETIENNE|101515|Étienne|Camilo|HYD|TRNE|OIVANOVA|A|20220711|camilo.etienne@palmettoaccessory.com||
P|C|CDELVALLE|101526|Del Valle|Claudine|ELE|TECH|MIBARRA|A|20220902|claudine.delvalle@palmettoaccessory.com||
P|C|SSILVA|101532|Silva|Steven|HYD|TECH|OIVANOVA|A|20220929|steven.silva@palmettoaccessory.com||
P|C|FARANGO|101550|Arango|Francisco|WHB|TECH|NWALKER|A|20221128|francisco.arango@palmettoaccessory.com||
P|C|YMUNOZ|101553|Muñoz|Yunior|SPR|TECH|IEDWARDS|A|20221128|yunior.munoz@palmettoaccessory.com||
P|C|PIZQUIERDO|101558|Izquierdo|Paola|OFC|VIEW|VIZQUIERDO|A|20221221|paola.izquierdo@palmettoaccessory.com||
P|C|YDESIR|101570|Desir|Yesenia|OFC|VIEW|VIZQUIERDO|A|20230717|yesenia.desir@palmettoaccessory.com||
P|C|OVALDES|101581|Valdés|Osvaldo|TDC|TECH|NWALKER|A|20230804|osvaldo.valdes@palmettoaccessory.com||
P|C|OGUERRA|101596|Guerra|Osvaldo|SPR|TECH|IEDWARDS|A|20230822|osvaldo.guerra@palmettoaccessory.com||
P|C|MGERMAIN|101599|Germain|Mónica|SPR|TECH|IEDWARDS|A|20230825|monica.germain@palmettoaccessory.com||
P|C|DPEREZSOTO|101609|Pérez-Soto|David|ELE|TECH|MIBARRA|A|20231012|david.perezsoto@palmettoaccessory.com||
P|C|FDELGADO|101618|Delgado|Felicia|QAI|INSP|RJARAMILLO|A|20231115|felicia.delgado@palmettoaccessory.com||
P|C|PBETANCOUR|101623|Betancourt|Patrick|SPR|TECH|IEDWARDS|A|20231208|patrick.betancourt@palmettoaccessory.com||
P|C|KURRUTIA|101635|Urrutia|Keisha|HYD|TECH|OIVANOVA|L|20240126|keisha.urrutia@palmettoaccessory.com||
P|C|SCABRERA|101656|Cabrera|Sean|PPC|PLAN|JPARK|A|20240503|sean.cabrera@palmettoaccessory.com||
P|C|JFRANCOIS|101659|François|Juan|TDC|TECH|NWALKER|A|20240510|juan.francois@palmettoaccessory.com||
P|C|DOSBORNE|101662|Osborne|Diana|PNE|TRNE|DMUNOZ|A|20240827|diana.osborne@palmettoaccessory.com||
P|C|MECHEVARRI|101683|Echevarría|Marisol|QAI|INSP|METIENNE2|A|20241111|marisol.echevarria@palmettoaccessory.com||
P|C|DVELEZ|101690|Vélez|Diana|TDC|TECH|NWALKER|A|20241118|diana.velez@palmettoaccessory.com||
P|C|MHARRIS2|101703|Harris|Miguel|TDC|TECH|NWALKER|A|20241129|miguel.harris@palmettoaccessory.com||
P|C|HPANTOJA|101711|Pantoja|Hugo|ELE|TECH|MIBARRA|A|20241227|hugo.pantoja@palmettoaccessory.com||
P|C|TCLARKE|101715|Clarke|Tamika|PNE|TECH|DMUNOZ|A|20250102|tamika.clarke@palmettoaccessory.com||
P|C|MFRANCOIS|101720|François|Manuel|PPC|PLAN|JPARK|A|20250103|manuel.francois@palmettoaccessory.com||
P|C|KNAVARRO|101725|Navarro|Keisha|OFC|VIEW|VIZQUIERDO|A|20250213|keisha.navarro@palmettoaccessory.com||
P|C|FFRANCOIS|101726|François|Félix|HYD|TECH|OIVANOVA|A|20250310|felix.francois@palmettoaccessory.com||
P|C|OTRUJILLO|101732|Trujillo|Orlando|PNE|TECH|DMUNOZ|A|20250422|orlando.trujillo@palmettoaccessory.com||
P|C|INGUYEN|101733|Nguyen|Iván|WHB|TECH|NWALKER|A|20250519|ivan.nguyen@palmettoaccessory.com||
P|C|LVEGA|101759|Vega|Lourdes|HYD|TECH|OIVANOVA|A|20250617|lourdes.vega@palmettoaccessory.com||
P|A|OORDONEZ|101768|Ordóñez|Orlando|QAI|INSP|METIENNE2|A|20251007|orlando.ordonez@palmettoaccessory.com||
P|A|ACARDENAS|101782|Cárdenas|Angela|STR|STOR|NDUBOIS|A|20251010|angela.cardenas@palmettoaccessory.com||
P|A|VDELRIO|101789|Del Río|Vincent|MCH|TECH|MHIDALGO|A|20251128|vincent.delrio@palmettoaccessory.com||
P|A|LVEGA2|101803|Vega|Luis|ELE|TECH|MIBARRA|A|20251224|luis.vega@palmettoaccessory.com|AP|2923122
P|A|SVEGA|101806|Vega|Scott|PNE|TRNE|DMUNOZ|A|20260102|scott.vega@palmettoaccessory.com||
P|A|FGERMAIN|101820|Germain|Félix|PPC|PLAN|JPARK|A|20260105|felix.germain@palmettoaccessory.com||
P|A|DVALDES|101824|Valdés|Devon|HYD|TECH|OIVANOVA|A|20260105|devon.valdes@palmettoaccessory.com||
P|A|TSINGH|101829|Singh|Teresa|TDC|TRNE|NWALKER|A|20260119|teresa.singh@palmettoaccessory.com||
P|A|HGALVEZ|101840|Gálvez|Hugo|WHB|TECH|NWALKER|A|20260120|hugo.galvez@palmettoaccessory.com||
A|ABATISTA|ELE|C|20190912|20260731
A|ABATISTA|TST|C|20190912|20270531
A|ACAMPBELL|ELE|X|20190329|20260131
A|ACAMPBELL|TST|X|20190718|20260131
A|ACARDENAS|DGS|C|20251104|20271130
A|ACARDENAS|FLK|C|20251121|20281130
A|ACARDENAS|KIT|C|20251128|
A|AECHEVARR2|KIT|C|20190910|
A|AECHEVARRI|FLK|C|20200710|20260531
A|AECHEVARRI|KIT|C|20190412|
A|ALEYVA|PNE|C|20190107|20260731
A|ALOPEZ|HYD|X|20190913|20250630
A|ALOPEZ|TST|X|20190913|20250630
A|AOCONNELL|ELE|C|20181115|20260731
A|AOCONNELL|PNE|C|20181128|20260831
A|AOCONNELL|TST|C|20190308|20260831
A|APADRON|DGS|C|20190315|20270228
A|APADRON|FLK|C|20211116|20270930
A|APADRON|KIT|C|20181123|
A|CBETANCOUR|IFN|C|20190531|20260831
A|CDELVALLE|ELE|C|20221028|20260831
A|CDELVALLE|TST|C|20230208|20260831
A|CNODARSE|TST|C|20190712|20260430
A|CNODARSE|WHB|C|20190104|20260430
A|CVALDES|IFN|C|20190917|20260531
A|CVALDES|RTS|C|20190917|20260531
A|DBENNETT|DGS|C|20180831|20260430
A|DBENNETT|FLK|C|20201022|20260831
A|DBENNETT|KIT|C|20181130|
A|DCHAVEZ|IFN|C|20181108|20260228
A|DCHAVEZ|RTS|C|20181108|20260228
A|DDELGADO|FLK|C|20200612|20260430
A|DDELGADO|TST|C|20190429|20261130
A|DDELGADO|WHB|C|20190429|20261130
A|DMUNOZ|PNE|C|20180903|20260731
A|DPEREZSOTO|ELE|C|20231214|20270930
A|DRUIZVEGA|PNE|C|20190617|20260531
A|DRUIZVEGA|TST|C|20190517|20260531
A|DRUIZVEGA|WHB|C|20190517|20260531
A|EBENNETT|FLK|C|20220201|20280131
A|EBENNETT|KIT|C|20190905|
A|ECOSTA|KIT|C|20190514|
A|EDAWKINS|HYD|C|20190611|20260531
A|EDAWKINS|PNE|C|20190611|20260531
A|EDAWKINS|TST|C|20190611|20260531
A|EFERREIRA|HYD|C|20210125|20261031
A|EFERREIRA|TST|C|20210311|20261031
A|EHODGE|IFN|C|20190524|20260731
A|ERIVERO|IFN|C|20220624|20260331
A|FALMEIDA|IRC|C|20190719|20260331
A|FALVAREZ|HYD|C|20190412|20260228
A|FALVAREZ|TST|C|20190412|20260228
A|FALVAREZ|WHB|C|20190412|20260228
A|FARANGO|FLK|C|20230116|20281231
A|FARANGO|WHB|C|20230119|20261130
A|FDELGADO|IRC|C|20240117|20260930
A|FFRANCOIS|HYD|C|20190906|20260430
A|FGIBBS|HYD|C|20180710|20260331
A|FGIBBS|TST|C|20180710|20260331
A|FNODARSE|HYD|C|20190925|20270531
A|FNODARSE|PNE|C|20190925|20270531
A|FNODARSE|TST|C|20190925|20270531
A|GDUQUE|HYD|C|20181206|20260630
A|GRESTREPO|HYD|C|20190213|20270131
A|GRESTREPO|TST|C|20190801|20270131
A|HLUGO|ELE|C|20190419|20260630
A|HPANTOJA|ELE|C|20250130|20270131
A|IEDWARDS|PT2|C|20210723|20260331
A|IHERRERA|DGS|C|20190314|20261130
A|IHERRERA|FLK|C|20210120|20261231
A|IHERRERA|KIT|C|20190919|
A|INGUYEN|FLK|C|20220311|20280131
A|INGUYEN|TST|C|20190626|20260430
A|INGUYEN|WHB|C|20180725|20260430
A|IWHITFIELD|PNE|C|20190118|20261031
A|IWHITFIELD|TST|C|20190118|20261031
A|IWHITFIELD|WHB|C|20190118|20261031
A|JDUQUE|HYD|C|20201127|20260831
A|JHARRIS|IFN|C|20190426|20260430
A|JHARRIS|RTS|C|20190426|20260430
A|JPATEL|HYD|C|20190814|20261231
A|JPATEL|TST|C|20190814|20261231
A|JRODRIGUE2|FLK|C|20220523|20280531
A|JRODRIGUE2|WHB|C|20220421|20260228
A|JRODRIGUEZ|HYD|C|20190110|20260930
A|JRODRIGUEZ|TST|C|20181210|20260930
A|KURRUTIA|HYD|C|20240315|20260228
A|KURRUTIA|TST|C|20240426|20260228
A|LCARRASCO|HYD|C|20190927|20260331
A|LCARRASCO|TST|C|20190927|20260331
A|LDELEON|WHB|C|20190201|20260930
A|LLEYVA|IRC|X|20200217|20250831
A|LVEGA|HYD|C|20250721|20270731
A|LVEGA2|ELE|C|20260206|20271231
A|LVELEZ|WHB|C|20201211|20260930
A|MALMEIDA|IRC|C|20190913|20260930
A|MCARDENAS|WHB|C|20190502|20270131
A|MDANIELS|FLK|C|20220411|20280229
A|MDANIELS|KIT|C|20200811|
A|MDELACRUZ|ELE|C|20190715|20260930
A|MDELACRUZ|TST|C|20190715|20260930
A|MECHEVARRI|IFN|C|20250321|20261231
A|METIENNE|DGS|C|20181204|20260930
A|METIENNE|FLK|C|20200506|20290131
A|METIENNE|KIT|C|20190514|
A|METIENNE2|IFN|C|20190524|20260430
A|METIENNE2|RTS|C|20190524|20260430
A|MGERMAIN|MT2|X|20230920|20250831
A|MGERMAIN|PT2|X|20230920|20250831
A|MHARRIS|IFN|C|20190307|20260731
A|MIBARRA|ELE|X|20190723|20250630
A|MKING|IFN|C|20190905|20261231
A|MMARTINEZ|DGS|C|20210903|20270630
A|MMARTINEZ|KIT|C|20210730|
A|NDUBOIS|DGS|C|20210312|20270131
A|NDUBOIS|KIT|C|20210128|
A|NVELEZ|IFN|X|20190912|20251031
A|NVELEZ|RTS|X|20190912|20251031
A|NWALKER|WHB|C|20190621|20260630
A|OBETANCOUR|HYD|C|20200817|20260531
A|OGERMAIN|HYD|C|20220725|20260630
A|OIVANOVA|HYD|C|20190723|20260630
A|OORDONEZ|IFN|C|20251226|20261031
A|OTRUJILLO|PNE|C|20250610|20270531
A|OVALDES|FLK|C|20230825|20260831
A|PBETANCOUR|PT2|C|20240209|20261130
A|PFUENTES|DGS|C|20190322|20270131
A|PFUENTES|KIT|C|20180706|
A|PKING|PNE|C|20190213|20260930
A|PKING|TST|C|20190621|20260930
A|RCAMPBELL|ELE|C|20190920|20261031
A|RCAMPBELL|TST|C|20190920|20270430
A|RJARAMILLO|IRC|C|20190805|20260331
A|RJENKINS|PNE|X|20190719|20250430
A|RJENKINS|TST|X|20190719|20250430
A|ROLIVA|MT2|C|20210709|20260430
A|ROLIVA|PT2|C|20200409|20260430
A|RPANTOJA|PNE|C|20190924|20270228
A|RPANTOJA|TST|C|20190712|20270228
A|RPETROV|ELE|C|20190416|20260430
A|RPETROV|TST|C|20190416|20260430
A|RQUINTANA|PNE|X|20190930|20250731
A|SCARDENAS|MT2|C|20210527|20260531
A|SCARDENAS|PT2|C|20210701|20260731
A|SDANIELS|ELE|C|20190719|20270331
A|SDESIR|FLK|C|20220401|20280229
A|SDESIR|KIT|C|20211001|
A|SGARCIA|IFN|C|20181207|20260531
A|SJARAMILLO|HYD|C|20190319|20261231
A|SJARAMILLO|TST|C|20190204|20261231
A|SSILVA|HYD|C|20221121|20260930
A|SSUAREZ|ELE|X|20190626|20251231
A|SSUAREZ|TST|C|20190626|20270331
A|SURIBE|WHB|C|20190108|20260430
A|TCLARKE|PNE|C|20250221|20270131
A|TOUSSAING|ELE|C|20190712|20260531
A|TOUSSAING|TST|C|20190712|20260531
A|WCARBALLO|FLK|C|20200507|20260430
A|WCARBALLO|WHB|C|20190301|20270228
A|WDESIR|ELE|C|20190607|20260831
A|WDESIR|TST|C|20181218|20260831
A|WINFANTE|PNE|C|20190506|20260531
A|WINFANTE|TST|C|20190506|20260531
A|WJIMENEZ|ELE|C|20190718|20260430
A|WJIMENEZ|TST|C|20190718|20260430
A|WLAWSON|ELE|X|20190201|20260131
A|WLAWSON|TST|C|20190920|20261031
A|WPEREZ|ELE|C|20190606|20260731
A|WPEREZ|TST|C|20190213|20260731
A|YRESTREPO|IFN|C|20190906|20260430
A|YRESTREPO|RTS|C|20190906|20260430
A|YVIERA|DGS|X|20180327|20260131
A|YVIERA|FLK|C|20220331|20280229
A|YVIERA|KIT|C|20180523|
T|177|174|17877189
```

## PAI\_MIA1\_Mapping\_Workbook.xlsx

[Open the file](output/PAI_MIA1_Mapping_Workbook.xlsx) · Excel workbook, 41 KB

**Sheet: Summary**

| Sign-Off Control interface: mapping workbook |   |   |
|---|---|---|
| How Harbor HR, CourseLedger and Benchline line up in the first load file. Built from the 02/13/2026 exports, Matrix Rev F, PAI spec 4.2 and the decisions of 02/05/2026. |   |   |
| Section | Item | Detail |
| The file | Name | PAI\_MIA1\_20260213.txt, as of 02/13/2026, Matrix Rev F |
| The file | P records | 177: 168 existing logins (C) and 9 new ones (A) |
| The file | P status | 168 active, 3 on leave, 6 left (their logins close) |
| The file | A records | 174: 158 current and 16 lapsed |
| The file | Hash total | 17877189 |
| Tie-out | Benchline export | 179 logins = 168 in the file + 11 left out |
| Tie-out | Harbor HR export | 216 records: 188 active or on leave and 28 terminated. 153 of the active or on-leave people are in cost centers 4300 to 4799 and all 153 are in the file. The other 24 are 18 office people with a login and 6 former employees with a login |
| Tie-out | CourseLedger export | 2,671 rows, 223 logins. Every person in the file has at least one login. Nine logins are not a current HR email: 3 are former last names (joined) and 6 are agency |
| Checks | Against the spec | Every rule in PAI 4.2 sections 1 to 6 checked on the finished file. No faults |
| Checks | Authorizations | All 174 A records were worked out a second time with separate code. Same codes, statuses and dates |
| Good to know | Read-only logins | All 18 people in OFC load as VIEW, read only, including Arthur Le and Thuy Castillo. The export does not show roles, so if either of them administers Benchline, check their access after the test load |
| Good to know | Former employees | The Benchline export has no open/closed flag, so every login in it is treated as open. A former employee is sent with status T every night for as long as the login stays in the export |
| Good to know | No supervisor sent | Six people report to the President, who has no Benchline login, so SUPERVISOR\_ID is empty for them, as the spec asks |
| Good to know | Rehires | Félix François (101726) and Iván Nguyen (101733) keep training and effective dates from before they were rehired, so some effective dates are earlier than their hire dates |
| Good to know | Shop changes | HR moves four Benchline users to another shop: Daniel Wright HYD to SPR, Winston Carballo HYD to WHB, Gloria Duque TDC to HYD, Anthony Leyva WHB to PNE |

**Sheet: Field map**

| Field map |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Every field in PAI spec 4.2, where it comes from, and what is done to it. Rule numbers are from the Rules sheet of QF-145-12 Rev F. Length and Required are as given in the spec; it gives no length for most H and T fields. |   |   |   |   |   |   |   |
| Record | # | Field | Required | Max length | System | Source column | What is done |
| H | 1 | REC\_TYPE | Y |   | Constant |   | H |
| H | 2 | INTERFACE | Y |   | Constant |   | PAI |
| H | 3 | VERSION | Y |   | Constant |   | 4.2 |
| H | 4 | SITE | Y |   | Constant |   | MIA1 |
| H | 5 | AS\_OF\_DATE | Y | 8 | Run | As-of date given when the script is run | Must match the date in the export file names. Also used in the file name and to decide current or lapsed |
| P | 1 | REC\_TYPE | Y | 1 | Constant |   | P |
| P | 2 | ACTION | Y | 1 | Benchline | USER\_ID | C if the person was matched to a Benchline login, A if not |
| P | 3 | USER\_ID | Y | 10 | Benchline | USER\_ID | Existing ID kept as is, even after a name change. If there is none, built by spec section 6 from HR First Name and Last Name, in employee number order, avoiding every ID in the user table including agency and shared logins |
| P | 4 | EXT\_EMP\_NO | Y | 6 | Harbor HR | Employee No | As is. For a rehire, the number of the active record. P records are sorted on this |
| P | 5 | LAST\_NAME | Y | 30 | Harbor HR | Last Name, Suffix | Read as Windows-1252, written as UTF-8, accents kept. Suffix added after one space. MI is not sent |
| P | 6 | FIRST\_NAME | Y | 20 | Harbor HR | First Name | As is, accents kept |
| P | 7 | SHOP | Y | 3 | Harbor HR | Cost Center | See "Cost center to shop". HR wins over the shop in Benchline |
| P | 8 | ROLE | Y | 4 | Harbor HR | Job Code, Cost Center | See "Job code to role". VIEW for everyone in shop OFC |
| P | 9 | SUPERVISOR\_ID | N | 10 | Harbor HR, Benchline | Supervisor No | Looked up to the supervisor's USER\_ID in this file. Empty if the supervisor is not in the file or has left |
| P | 10 | STATUS | Y | 1 | Harbor HR | Status | Active = A, Leave = L, Terminated = T. A rehire takes the active record |
| P | 11 | HIRE\_DATE | Y | 8 | Harbor HR | Hire Date | M/D/YYYY to YYYYMMDD. Latest hire date for a rehire |
| P | 12 | EMAIL | Y | 60 | Harbor HR | Work Email | Put in lower case |
| P | 13 | FAA\_CERT\_TYPE | N | 2 | Harbor HR | FAA Cert Type | A&amp;P = AP, Airframe = AF, Powerplant = PP, Repairman = RP. Empty if none |
| P | 14 | FAA\_CERT\_NO | N | 12 | Harbor HR | FAA Cert No | As is. The script stops if HR has a type without a number, or a number without a type |
| A | 1 | REC\_TYPE | Y | 1 | Constant |   | A |
| A | 2 | USER\_ID | Y | 10 | Benchline | USER\_ID | The USER\_ID on the person's P record. CourseLedger Login is matched to HR Work Email, plus firstname.formerlastname where HR has a former last name. No A records for status T or role TRNE (matrix rule 8) |
| A | 3 | AUTH\_CODE | Y | 6 | CourseLedger, Matrix | Course Code, Status; matrix sheets Authorizations and Courses | One record for each matrix code where every course marked X has been completed (rule 1). Passed, Completed and Credit count (rule 2), as do "Also accepted" codes (rule 3). RTS also needs an FAA certificate in HR (rule 9) |
| A | 4 | STATUS | Y | 1 | Worked out | EXP\_DATE, as-of date | X if EXP\_DATE is before the as-of date, otherwise C (rule 7) |
| A | 5 | EFF\_DATE | Y | 8 | CourseLedger | Completion Date | First completion of each required course; the latest of those dates (rule 6). Renewals do not move it |
| A | 6 | EXP\_DATE | N | 8 | CourseLedger, Matrix | Completion Date; Interval (months) | Latest completion of each required course, plus its interval, to the end of that month (rule 4). The earliest of those dates (rule 5). Empty if none of the courses expire |
| T | 1 | REC\_TYPE | Y |   | Constant |   | T |
| T | 2 | P\_COUNT | Y |   | Worked out | P records | Count |
| T | 3 | A\_COUNT | Y |   | Worked out | A records | Count. 0 if there are none |
| T | 4 | HASH\_TOTAL | Y |   | Worked out | EXT\_EMP\_NO | Sum over all P records |

**Sheet: Cost center to shop**

| Cost center to shop |   |   |   |   |   |
|---|---|---|---|---|---|
| Every cost center in the HR export. A new cost center between 4300 and 4799 stops the script until it is added; any other is OFC. |   |   |   |   |   |
| Cost center | HR name | Shop | Benchline shop | People in file | Basis |
| 1100-10 | Executive | OFC | Office, anyone outside the shops | 1 | Outside 4300 to 4799 (decision 7). Only people with a Benchline login go in the file |
| 1200-10 | Accounting | OFC | Office, anyone outside the shops | 4 | Outside 4300 to 4799 (decision 7). Only people with a Benchline login go in the file |
| 1300-10 | Human Resources | OFC | Office, anyone outside the shops | 0 | Outside 4300 to 4799 (decision 7). Only people with a Benchline login go in the file |
| 1400-10 | Information Technology | OFC | Office, anyone outside the shops | 2 | Outside 4300 to 4799 (decision 7). Only people with a Benchline login go in the file |
| 2100-10 | Sales | OFC | Office, anyone outside the shops | 3 | Outside 4300 to 4799 (decision 7). Only people with a Benchline login go in the file |
| 2200-10 | Customer Service | OFC | Office, anyone outside the shops | 8 | Outside 4300 to 4799 (decision 7). Only people with a Benchline login go in the file |
| 3100-10 | Facilities | OFC | Office, anyone outside the shops | 0 | Outside 4300 to 4799 (decision 7). Only people with a Benchline login go in the file |
| 4310-10 | Hydraulics | HYD | Hydraulics | 21 | Spec section 7 |
| 4310-20 | Pneumatics | PNE | Pneumatics | 14 | Spec section 7 |
| 4320-10 | Electrical Accessories | ELE | Electrical and avionics accessories | 14 | Spec section 7 |
| 4320-20 | Avionics | ELE | Electrical and avionics accessories | 8 | Avionics goes under ELE (decision 7) |
| 4325-10 | Instruments (closed) | ELE | Electrical and avionics accessories | 1 | Closed in 2024, goes under ELE (decision 7). Former employees only |
| 4330-10 | Wheels &amp; Brakes | WHB | Wheels and brakes | 16 | Spec section 7 |
| 4340-10 | Machine Shop | MCH | Machine shop | 9 | Spec section 7 |
| 4340-20 | Plating &amp; NDT | SPR | Special processes | 9 | Goes under SPR (decision 7) |
| 4340-30 | Paint &amp; Strip | SPR | Special processes | 5 | Goes under SPR (decision 7) |
| 4350-10 | Teardown &amp; Cleaning | TDC | Teardown and cleaning | 9 | Spec section 7 |
| 4500-10 | Receiving Inspection | QAI | Quality and inspection | 6 | Spec section 7 |
| 4500-20 | In-Process &amp; Final Insp | QAI | Quality and inspection | 13 | Spec section 7 |
| 4500-30 | Quality Assurance | QAI | Quality and inspection | 4 | Goes under QAI (decision 7) |
| 4600-10 | Stores | STR | Stores, shipping and receiving | 8 | Spec section 7 |
| 4600-20 | Shipping &amp; Receiving | STR | Stores, shipping and receiving | 7 | Spec section 7 |
| 4700-10 | Engineering | ENG | Engineering | 7 | Spec section 7 |
| 4700-20 | Production Planning | PPC | Production planning and control | 8 | Spec section 7 |

**Sheet: Job code to role**

| Job code to role |   |   |   |   |   |
|---|---|---|---|---|---|
| Every job code in the HR export. A new job code in a shop stops the script until it is added. Trainees (TRNE) get no authorizations, whatever courses they have taken. |   |   |   |   |   |
| Job code | HR job title | Role | Who the role is for | People in file | Basis |
| A100 | President | VIEW | Read only. Everyone in shop OFC | 0 | Works in shop OFC, so VIEW (spec section 8) |
| A110 | VP Operations | VIEW | Read only. Everyone in shop OFC | 1 | Works in shop OFC, so VIEW (spec section 8) |
| A120 | Accountant | VIEW | Read only. Everyone in shop OFC | 0 | Works in shop OFC, so VIEW (spec section 8) |
| A125 | AR Specialist | VIEW | Read only. Everyone in shop OFC | 3 | Works in shop OFC, so VIEW (spec section 8) |
| A130 | Controller | VIEW | Read only. Everyone in shop OFC | 1 | Works in shop OFC, so VIEW (spec section 8) |
| A140 | HR Generalist | VIEW | Read only. Everyone in shop OFC | 0 | Works in shop OFC, so VIEW (spec section 8) |
| A145 | HR Manager | VIEW | Read only. Everyone in shop OFC | 0 | Works in shop OFC, so VIEW (spec section 8) |
| A150 | IT Manager | VIEW | Read only. Everyone in shop OFC | 1 | Works in shop OFC, so VIEW (spec section 8) |
| A155 | Systems Analyst | VIEW | Read only. Everyone in shop OFC | 1 | Works in shop OFC, so VIEW (spec section 8) |
| A160 | Help Desk Technician | VIEW | Read only. Everyone in shop OFC | 0 | Works in shop OFC, so VIEW (spec section 8) |
| A170 | Account Executive | VIEW | Read only. Everyone in shop OFC | 2 | Works in shop OFC, so VIEW (spec section 8) |
| A175 | Sales Manager | VIEW | Read only. Everyone in shop OFC | 1 | Works in shop OFC, so VIEW (spec section 8) |
| A180 | Customer Service Rep | VIEW | Read only. Everyone in shop OFC | 7 | Works in shop OFC, so VIEW (spec section 8) |
| A185 | Customer Service Manager | VIEW | Read only. Everyone in shop OFC | 1 | Works in shop OFC, so VIEW (spec section 8) |
| A190 | Facilities Technician | VIEW | Read only. Everyone in shop OFC | 0 | Works in shop OFC, so VIEW (spec section 8) |
| E110 | Repair Engineer | ENGR | Engineering and technical publications, all grades | 4 | Spec section 8 |
| E120 | Technical Writer | ENGR | Engineering and technical publications, all grades | 2 | Spec section 8 |
| E200 | Engineering Manager | ENGR | Engineering and technical publications, all grades | 1 | Spec section 8 |
| P110 | Production Planner | PLAN | Production planners and expediters, all grades | 5 | Spec section 8 |
| P120 | Expediter | PLAN | Production planners and expediters, all grades | 2 | Spec section 8 |
| P200 | Planning Manager | PLAN | Production planners and expediters, all grades | 1 | Spec section 8 |
| Q110 | Receiving Inspector | INSP | Inspection and quality staff, all grades | 5 | Spec section 8 |
| Q120 | Inspector | INSP | Inspection and quality staff, all grades | 7 | Spec section 8 |
| Q130 | Senior Inspector | INSP | Inspection and quality staff, all grades | 5 | Spec section 8 |
| Q140 | Quality Auditor | INSP | Inspection and quality staff, all grades | 2 | Auditors are INSP (spec section 8) |
| Q150 | Training Coordinator | INSP | Inspection and quality staff, all grades | 1 | Training is with INSP (spec section 8) |
| Q200 | Quality Supervisor | INSP | Inspection and quality staff, all grades | 2 | Spec section 8 |
| Q210 | Director of Quality | INSP | Inspection and quality staff, all grades | 1 | Spec section 8 |
| S110 | Stores Clerk | STOR | Stores, shipping and receiving staff, all grades | 6 | Spec section 8 |
| S120 | Shipping Clerk | STOR | Stores, shipping and receiving staff, all grades | 6 | Spec section 8 |
| S130 | Stores Lead | STOR | Stores, shipping and receiving staff, all grades | 2 | Stores leads are STOR, not LEAD (spec section 8) |
| S200 | Stores Manager | STOR | Stores, shipping and receiving staff, all grades | 1 | Spec section 8 |
| T100 | Technician Trainee | TRNE | Trainees, helpers and apprentices | 6 | Spec section 8 |
| T105 | Shop Helper | TRNE | Trainees, helpers and apprentices | 6 | Spec section 8 |
| T110 | Component Technician I | TECH | Bench, machine and process line work, all grades | 18 | Spec section 8 |
| T120 | Component Technician II | TECH | Bench, machine and process line work, all grades | 25 | Spec section 8 |
| T130 | Component Technician III | TECH | Bench, machine and process line work, all grades | 18 | Spec section 8 |
| T140 | Machinist | TECH | Bench, machine and process line work, all grades | 7 | Spec section 8 |
| T150 | Process Technician | TECH | Bench, machine and process line work, all grades | 4 | Spec section 8 |
| T160 | NDT Technician | TECH | Bench, machine and process line work, all grades | 4 | Spec section 8 |
| T170 | Painter | TECH | Bench, machine and process line work, all grades | 4 | Painters are TECH (spec section 8) |
| T210 | Lead Technician | LEAD | Lead technicians | 8 | Spec section 8 |
| T220 | Shop Supervisor | SUPV | Production shop supervisors and shop managers | 5 | Production shop supervisor (spec section 8) |
| T230 | Shop Manager | SUPV | Production shop supervisors and shop managers | 1 | Shop manager (spec section 8) |

**Sheet: ID crosswalk**

| ID crosswalk |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per person in the file, 177 in all. 160 matched on badge (including 2 rehires and 3 changed names, blue), 8 on name only (yellow), 9 have no login and get a new ID (green). EXT\_EMP\_NO is blank on every Benchline user today, so nobody was matched on it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Employee no. | Last name | First name | Benchline user ID | Action | Status | Shop | Role | HR badge | Benchline badge | Name in Benchline | How Benchline was matched | CourseLedger login(s) | How CourseLedger was matched | Old employee no. |
| 100107 | Forbes | Mirlande | MFORBES | C | A | OFC | VIEW | 3859 | 3859 | FORBES, MIRLANDE | Badge | mirlande.forbes@palmettoaccessory.com | Login is the HR work email |   |
| 100119 | Pérez | Hugo | HPEREZ | C | A | PPC | PLAN | 2848 | 2848 | PEREZ, HUGO | Badge | hugo.perez@palmettoaccessory.com | Login is the HR work email |   |
| 100123 | Sardiñas | Andre | SARDINASA | C | A | MCH | TECH | 1584 | 1584 | SARDINAS, ANDRE | Badge | andre.sardinas@palmettoaccessory.com | Login is the HR work email |   |
| 100141 | Hidalgo | Maritza | MHIDALGO | C | A | MCH | SUPV | 1230 | 1230 | HIDALGO, MARITZA | Badge | maritza.hidalgo@palmettoaccessory.com | Login is the HR work email |   |
| 100146 | Toussaint | Gustavo | TOUSSAING | C | A | ELE | TECH | 2635 | 2635 | TOUSSAINT, GUSTAVO | Badge | gustavo.toussaint@palmettoaccessory.com | Login is the HR work email |   |
| 100153 | Sánchez | Camilo | CSANCHEZ | C | A | OFC | VIEW | 939 | 939 | SANCHEZ, CAMILO | Badge | camilo.sanchez@palmettoaccessory.com | Login is the HR work email |   |
| 100159 | Harris | Marco | MHARRIS | C | A | QAI | INSP | 3340 | 3340 | HARRIS, MARCO | Badge | marco.harris@palmettoaccessory.com | Login is the HR work email |   |
| 100170 | Batista | Anthony | ABATISTA | C | A | ELE | TECH | 444 | 444 | BATISTA, ANTHONY | Badge | anthony.batista@palmettoaccessory.com | Login is the HR work email |   |
| 100182 | Nodarse | Carlos | CNODARSE | C | A | WHB | LEAD | 4103 | 4103 | NODARSE, CARLOS | Badge | carlos.nodarse@palmettoaccessory.com | Login is the HR work email |   |
| 100196 | Lugo | Héctor | HLUGO | C | A | ELE | TECH | 2740 | 2740 | LUGO, HECTOR | Badge | hector.lugo@palmettoaccessory.com | Login is the HR work email |   |
| 100218 | Santana | Brian | BSANTANA | C | A | MCH | TECH | 4529 | 4529 | SANTANA, BRIAN | Badge | brian.santana@palmettoaccessory.com | Login is the HR work email |   |
| 100244 | Grant | Vanessa | VGRANT | C | A | SPR | LEAD | 2739 | 2739 | GRANT, VANESSA | Badge | vanessa.grant@palmettoaccessory.com | Login is the HR work email |   |
| 100248 | Jaramillo | Reginald | RJARAMILLO | C | A | QAI | INSP | 728 | 728 | JARAMILLO, REGINALD | Badge | reginald.jaramillo@palmettoaccessory.com | Login is the HR work email |   |
| 100251 | Nodarse | Diana | DNODARSE | C | A | ENG | ENGR | 2518 | 2518 | NODARSE, DIANA | Badge | diana.nodarse@palmettoaccessory.com | Login is the HR work email |   |
| 100260 | Harris | Juan | JHARRIS | C | A | QAI | INSP | 1032 | 1032 | HARRIS, JUAN | Badge | juan.harris@palmettoaccessory.com | Login is the HR work email |   |
| 100264 | Patel | Juan | JPATEL | C | A | HYD | TECH | 1655 | 1655 | PATEL, JUAN | Badge | juan.patel@palmettoaccessory.com | Login is the HR work email |   |
| 100278 | Bennett | Paola | PBENNETT | C | A | PPC | PLAN | 1893 | 1893 | BENNETT, PAOLA | Badge | paola.bennett@palmettoaccessory.com | Login is the HR work email |   |
| 100284 | Jiménez | Wesley | WJIMENEZ | C | A | ELE | TECH | 3617 | 3617 | JIMENEZ, WESLEY | Badge | wesley.jimenez@palmettoaccessory.com | Login is the HR work email |   |
| 100292 | King | Marcus | MKING | C | A | QAI | INSP | 3556 | 3556 | KING, MARCUS | Badge | marcus.king@palmettoaccessory.com | Login is the HR work email |   |
| 100305 | De León | Leonel | LDELEON | C | A | WHB | TECH | 4696 | 4696 | DE LEON, LEONEL | Badge | leonel.deleon@palmettoaccessory.com | Login is the HR work email |   |
| 100310 | Petrov | Yolanda | YPETROV | C | A | ENG | ENGR | 3633 | 3633 | PETROV, YOLANDA | Badge | yolanda.petrov@palmettoaccessory.com | Login is the HR work email |   |
| 100320 | Louis | Lisandra | LCARRASCO | C | A | HYD | TECH | 943 | 943 | CARRASCO, LISANDRA | Badge, former last name in Benchline | lisandra.louis@palmettoaccessory.com<br>lisandra.carrasco@palmettoaccessory.com | Login is the HR work email, plus the old login under former last name Carrasco |   |
| 100327 | Pérez | Wilfredo | WPEREZ | C | A | ELE | TECH | 3131 | 3131 | PEREZ, WILFREDO | Badge | wilfredo.perez@palmettoaccessory.com | Login is the HR work email |   |
| 100337 | Barbosa | Wilfredo | WBARBOSA | C | A | OFC | VIEW | 4131 | 4131 | BARBOSA, WILFREDO | Badge | wilfredo.barbosa@palmettoaccessory.com | Login is the HR work email |   |
| 100350 | Uribe | Simon | SURIBE | C | A | WHB | TECH | 4494 | 4494 | URIBE, SIMON | Badge | simon.uribe@palmettoaccessory.com | Login is the HR work email |   |
| 100360 | Restrepo | Yesenia | YRESTREPO | C | A | QAI | INSP | 2620 | 2620 | RESTREPO, YESENIA | Badge | yesenia.restrepo@palmettoaccessory.com | Login is the HR work email |   |
| 100368 | Baptiste | Richard | RBAPTISTE | C | A | OFC | VIEW | 1494 | 1494 | BAPTISTE, RICHARD | Badge | richard.baptiste@palmettoaccessory.com | Login is the HR work email |   |
| 100376 | Rodríguez | José | JRODRIGUEZ | C | A | HYD | TECH | 3040 | 3040 | RODRIGUEZ, JOSE | Badge | jose.rodriguez@palmettoaccessory.com | Login is the HR work email |   |
| 100382 | Foster | Leonel | LFOSTER | C | A | PPC | PLAN | 3293 | 3293 | FOSTER, LEONEL | Badge | leonel.foster@palmettoaccessory.com | Login is the HR work email |   |
| 100394 | Infante | Wesley | WINFANTE | C | A | PNE | TECH | 4678 |   | INFANTE, WESLEY | Name (badge blank in Benchline) | wesley.infante@palmettoaccessory.com | Login is the HR work email |   |
| 100400 | Thompson | Ileana | ITHOMPSON | C | A | OFC | VIEW | 4619 | 4619 | THOMPSON, ILEANA | Badge | ileana.thompson@palmettoaccessory.com | Login is the HR work email |   |
| 100411 | Restrepo | Patrick | PRESTREPO | C | A | OFC | VIEW | 4164 | 4164 | RESTREPO, PATRICK | Badge | patrick.restrepo@palmettoaccessory.com | Login is the HR work email |   |
| 100423 | Betancourt | Carlos | CBETANCOUR | C | A | QAI | INSP | 4778 |   | BETANCOURT, CARLOS | Name (badge blank in Benchline) | carlos.betancourt@palmettoaccessory.com | Login is the HR work email |   |
| 100427 | Muñoz | Devon | DMUNOZ | C | A | PNE | SUPV | 2020 | 2020 | MUNOZ, DEVON | Badge | devon.munoz@palmettoaccessory.com | Login is the HR work email |   |
| 100435 | Peña | Tomás | TPENA | C | A | OFC | VIEW | 3032 | 3032 | PENA, TOMAS | Badge | tomas.pena@palmettoaccessory.com | Login is the HR work email |   |
| 100445 | Lawson | Winston | WLAWSON | C | A | ELE | TECH | 1794 |   | LAWSON, WINSTON | Name (badge blank in Benchline) | winston.lawson@palmettoaccessory.com | Login is the HR work email |   |
| 100462 | Hodge | Emmanuel | EHODGE | C | L | QAI | INSP | 1988 | 1988 | HODGE, EMMANUEL | Badge | emmanuel.hodge@palmettoaccessory.com | Login is the HR work email |   |
| 100469 | Ospina | Marisol | MIBARRA | C | A | ELE | SUPV | 286 | 286 | IBARRA, MARISOL | Badge, former last name in Benchline | marisol.ospina@palmettoaccessory.com<br>marisol.ibarra@palmettoaccessory.com | Login is the HR work email, plus the old login under former last name Ibarra |   |
| 100475 | Grant | Devon | DGRANT | C | A | OFC | VIEW | 2026 | 2026 | GRANT, DEVON | Badge | devon.grant@palmettoaccessory.com | Login is the HR work email |   |
| 100487 | López | Alexis | ALOPEZ | C | A | HYD | TECH | 4693 |   | LOPEZ, ALEXIS | Name (badge blank in Benchline) | alexis.lopez@palmettoaccessory.com | Login is the HR work email |   |
| 100497 | Santana | Rafael | RSANTANA | C | A | OFC | VIEW | 3517 | 3517 | SANTANA, RAFAEL | Badge | rafael.santana@palmettoaccessory.com | Login is the HR work email |   |
| 100519 | Edwards | Iván | IEDWARDS | C | A | SPR | SUPV | 3795 | 3795 | EDWARDS, IVAN | Badge | ivan.edwards@palmettoaccessory.com | Login is the HR work email |   |
| 100530 | Padrón | Andre | APADRON | C | A | STR | STOR | 436 | 436 | PADRON, ANDRE | Badge | andre.padron@palmettoaccessory.com | Login is the HR work email |   |
| 100553 | Salazar | Ileana | IWHITFIELD | C | A | PNE | TECH | 1491 | 1491 | WHITFIELD, ILEANA | Badge, former last name in Benchline | ileana.salazar@palmettoaccessory.com<br>ileana.whitfield@palmettoaccessory.com | Login is the HR work email, plus the old login under former last name Whitfield |   |
| 100559 | Echevarría | Alexis | AECHEVARRI | C | A | STR | STOR | 1043 |   | ECHEVARRIA, ALEXIS | Name (badge blank in Benchline) | alexis.echevarria@palmettoaccessory.com | Login is the HR work email |   |
| 100569 | Le | Arthur | ALE | C | A | OFC | VIEW | 3615 | 3615 | LE, ARTHUR | Badge | arthur.le@palmettoaccessory.com | Login is the HR work email |   |
| 100579 | Jaramillo | Sean | SJARAMILLO | C | A | HYD | LEAD | 3362 | 3362 | JARAMILLO, SEAN | Badge | sean.jaramillo@palmettoaccessory.com | Login is the HR work email |   |
| 100586 | González | Jorge | JGONZALEZ | C | A | SPR | TECH | 1178 | 1178 | GONZALEZ, JORGE | Badge | jorge.gonzalez@palmettoaccessory.com | Login is the HR work email |   |
| 100598 | King | Pierre | PKING | C | A | PNE | LEAD | 4752 | 4752 | KING, PIERRE | Badge | pierre.king@palmettoaccessory.com | Login is the HR work email |   |
| 100602 | Almeida | Mirlande | MALMEIDA | C | A | QAI | INSP | 3657 | 3657 | ALMEIDA, MIRLANDE | Badge | mirlande.almeida@palmettoaccessory.com | Login is the HR work email |   |
| 100616 | Ivanova | Otis | OIVANOVA | C | A | HYD | SUPV | 2105 | 2105 | IVANOVA, OTIS | Badge | otis.ivanova@palmettoaccessory.com | Login is the HR work email |   |
| 100622 | Costa Jr | Ernesto | ECOSTA | C | A | STR | STOR | 3079 | 3079 | COSTA, ERNESTO | Badge | ernesto.costa@palmettoaccessory.com | Login is the HR work email |   |
| 100625 | Campbell | Andre | ACAMPBELL | C | A | ELE | TECH | 3663 | 3663 | CAMPBELL, ANDRE | Badge | andre.campbell@palmettoaccessory.com | Login is the HR work email |   |
| 100636 | Gibbs III | Felicia | FGIBBS | C | A | HYD | TECH | 2600 | 2600 | GIBBS, FELICIA | Badge | felicia.gibbs@palmettoaccessory.com | Login is the HR work email |   |
| 100658 | García | Sean | SGARCIA | C | A | QAI | INSP | 4177 | 4177 | GARCIA, SEAN | Badge | sean.garcia@palmettoaccessory.com | Login is the HR work email |   |
| 100661 | García | Marcus | MGARCIA | C | A | SPR | TECH | 2504 | 2504 | GARCIA, MARCUS | Badge | marcus.garcia@palmettoaccessory.com | Login is the HR work email |   |
| 100692 | Bennett | Vanessa | VBENNETT | C | A | ENG | ENGR | 1983 | 1983 | BENNETT, VANESSA | Badge | vanessa.bennett@palmettoaccessory.com | Login is the HR work email |   |

… (120 more rows in the original file)

**Sheet: Leftover logins**

| Benchline logins not in the file |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| 11 of the 179 logins in the 02/13/2026 export. The load does not touch them. Every other login was matched to a person in HR. |   |   |   |   |   |   |   |
| Type | User ID | Name in Benchline | Badge | Shop | Stamp | Last login | Why it is left out |
| Agency technician | ABOFILL | BOFILL, ALAIN (AGY) | 90020 | ELE | 704 | 2026-01-26 | Agency technician, tagged (AGY). Not in HR. Maintained by hand (decision 6) |
| Agency technician | CFONTAINE | FONTAINE, CEDRIC (AGY) | 90023 | SPR | 705 | 2026-02-13 | Agency technician, tagged (AGY). Not in HR. Maintained by hand (decision 6) |
| Agency technician | DPRYCE | PRYCE, DEXTER (AGY) | 90017 | WHB | 703 | 2026-01-23 | Agency technician, tagged (AGY). Not in HR. Maintained by hand (decision 6) |
| Agency technician | MARCE | ARCE, MILTON (AGY) | 90026 | WHB | 706 | 2026-01-29 | Agency technician, tagged (AGY). Not in HR. Maintained by hand (decision 6) |
| Agency technician | RCOLEMAN | COLEMAN, RANDY (AGY) | 90011 | HYD | 701 | 2026-02-02 | Agency technician, tagged (AGY). Not in HR. Maintained by hand (decision 6) |
| Agency technician | YCORRALES | CORRALES, YASMANI (AGY) | 90014 | HYD | 702 | 2026-02-13 | Agency technician, tagged (AGY). Not in HR. Maintained by hand (decision 6) |
| Auditor | AUDIT | AUDITOR, READ ONLY |   | QAI |   | 2026-02-06 | Auditor login, not a person (decision 6) |
| Benchline support | BLSUPPORT | BENCHLINE SUPPORT |   | OFC |   | 2026-02-03 | Benchline support login, not a person (decision 6) |
| Shared terminal | RECVDOCK | RECEIVING DOCK TERMINAL |   | STR |   | 2025-12-23 | Shared terminal login, not a person (decision 6) |
| Shared terminal | SHIPDOCK | SHIPPING DOCK TERMINAL |   | STR |   | 2026-01-01 | Shared terminal login, not a person (decision 6) |
| Shared terminal | TESTBAY1 | TEST BAY TERMINAL 1 |   | HYD |   | 2026-02-12 | Shared terminal login, not a person (decision 6) |

**Sheet: For Donna**

| For Donna to look at before March 2 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| 59 rows, most urgent first; a person can appear more than once. Groups 1 to 4 decide who can stamp on March 2. Group 5 needs a yes or no. Groups 6 to 8 are Benchline and matrix set-up the file cannot do. |   |   |   |   |   |   |   |   |   |
| Group | Employee no. | User ID | Name | Shop | Job | Authorization | In the file as | Detail | What is needed |
| 1 RTS training, no certificate | 100292 | MKING | King, Marcus | QAI | Senior Inspector | RTS | Not in file | RTS courses all complete and good through 11/30/2026. HR has no FAA certificate. | Have HR enter the certificate, or confirm no RTS |
| 1 RTS training, no certificate | 100423 | CBETANCOUR | Betancourt, Carlos | QAI | Inspector | RTS | Not in file | RTS courses all complete and good through 08/31/2026. HR has no FAA certificate. | Have HR enter the certificate, or confirm no RTS |
| 2 Lapsed on Feb 13 | 100445 | WLAWSON | Lawson, Winston | ELE | Component Technician III | ELE | X, lapsed | ESD-130, good through 01/31/2026<br>Enrolled in ESD-130, not completed<br>Still current: TST | Renew the course |
| 2 Lapsed on Feb 13 | 100469 | MIBARRA | Ospina, Marisol | ELE | Shop Supervisor | ELE | X, lapsed | ESD-130, good through 06/30/2025 | Renew the course |
| 2 Lapsed on Feb 13 | 100487 | ALOPEZ | López, Alexis | HYD | Component Technician III | HYD, TST | X, lapsed | RSM-110, good through 06/30/2025<br>Enrolled in RSM-110R, not completed | Renew the course |
| 2 Lapsed on Feb 13 | 100625 | ACAMPBELL | Campbell, Andre | ELE | Component Technician III | ELE, TST | X, lapsed | RSM-110, good through 01/31/2026 | Renew the course |
| 2 Lapsed on Feb 13 | 100719 | RQUINTANA | Quintana, Rolando | PNE | Component Technician II | PNE | X, lapsed | HF-100, good through 07/31/2025<br>Enrolled in HF-100R, not completed | Renew the course |
| 2 Lapsed on Feb 13 | 100750 | SSUAREZ | Suárez, Simon (on leave) | ELE | Component Technician III | ELE | X, lapsed | ESD-130, good through 12/31/2025<br>Still current: TST | Renew the course before the person is back |
| 2 Lapsed on Feb 13 | 100770 | NVELEZ | Vélez, Nelson | QAI | Senior Inspector | IFN, RTS | X, lapsed | RSM-110, good through 10/31/2025 | Renew the course |
| 2 Lapsed on Feb 13 | 100806 | RJENKINS | Jenkins, Reinaldo | PNE | Component Technician II | PNE, TST | X, lapsed | RSM-110, good through 04/30/2025<br>Enrolled in RSM-110R, not completed | Renew the course |
| 2 Lapsed on Feb 13 | 100839 | YVIERA | Viera, Yunior | STR | Shipping Clerk | DGS | X, lapsed | HMT-150, good through 01/31/2026<br>Still current: FLK, KIT | Renew the course |
| 2 Lapsed on Feb 13 | 101311 | LLEYVA | Leyva, Luis | QAI | Receiving Inspector | IRC | X, lapsed | VIS-050, good through 08/31/2025 | Renew the course |
| 2 Lapsed on Feb 13 | 101599 | MGERMAIN | Germain, Mónica | SPR | NDT Technician | MT2, PT2 | X, lapsed | RSM-110, good through 08/31/2025<br>Enrolled in RSM-110R, not completed | Renew the course |
| 3 Lapses before March 2 | 100702 | FALVAREZ | Álvarez, Felicia | WHB | Component Technician III | HYD, TST, WHB | C, current | HF-100, good through 02/28/2026<br>Enrolled in HF-100R, not completed | Renew the course by 02/28 |
| 3 Lapses before March 2 | 100738 | DCHAVEZ | Chavez, Donna | QAI | Director of Quality | IFN, RTS | C, current | VIS-050, good through 02/28/2026 | Renew the course by 02/28 |
| 3 Lapses before March 2 | 101489 | JRODRIGUE2 | Rodríguez, José | WHB | Component Technician II | WHB | C, current | RSM-110, good through 02/28/2026<br>Still current: FLK | Renew the course by 02/28 |
| 3 Lapses before March 2 | 101635 | KURRUTIA | Urrutia, Keisha (on leave) | HYD | Component Technician II | HYD, TST | C, current | RSM-110, good through 02/28/2026 | Renew the course before the person is back |
| 4 One course short | 101824 | DVALDES | Valdés, Devon | HYD | Component Technician I | HYD | Not in file | New hire. Everything for HYD is done except HF-100. | Complete HF-100 before stamping alone |
| 4 One course short | 101840 | HGALVEZ | Gálvez, Hugo | WHB | Component Technician I | WHB | Not in file | New hire. Everything for WHB is done except WHB-213. | Complete WHB-213 before stamping alone |
| 5 Matched on name only | 100394 | WINFANTE | Infante, Wesley | PNE | Component Technician III |   | In file, matched | Benchline badge is blank. HR badge is 04678. The name fits one person only. Stamp 259. | Confirm it is the same person |
| 5 Matched on name only | 100423 | CBETANCOUR | Betancourt, Carlos | QAI | Inspector |   | In file, matched | Benchline badge is blank. HR badge is 04778. The name fits one person only. Stamp 285. | Confirm it is the same person |
| 5 Matched on name only | 100445 | WLAWSON | Lawson, Winston | ELE | Component Technician III |   | In file, matched | Benchline badge is blank. HR badge is 01794. The name fits one person only. Stamp 254. | Confirm it is the same person |
| 5 Matched on name only | 100487 | ALOPEZ | López, Alexis | HYD | Component Technician III |   | In file, matched | Benchline badge is blank. HR badge is 04693. The name fits one person only. Stamp 326. | Confirm it is the same person |
| 5 Matched on name only | 100559 | AECHEVARRI | Echevarría, Alexis | STR | Stores Clerk |   | In file, matched | Benchline badge is blank. HR badge is 01043. The name fits one person only. | Confirm it is the same person |
| 5 Matched on name only | 100765 | VVIERA | Viera, Vanessa | MCH | Machinist |   | In file, matched | Benchline badge 03800 is not in HR. HR badge is 04237. The name fits one person only. Stamp 330. | Confirm it is the same person |
| 5 Matched on name only | 100784 | GRESTREPO | Restrepo, Gustavo | HYD | Component Technician III |   | In file, matched | Benchline badge 02684 is not in HR. HR badge is 01880. The name fits one person only. Stamp 240. | Confirm it is the same person |
| 5 Matched on name only | 100806 | RJENKINS | Jenkins, Reinaldo | PNE | Component Technician II |   | In file, matched | Benchline badge 04699 is not in HR. HR badge is 04643. The name fits one person only. Stamp 160. | Confirm it is the same person |
| 6 New login, no stamp | 101768 | OORDONEZ | Ordóñez, Orlando | QAI | Inspector | IFN | In file, new ID | Holds a current authorization. The PAI file has no field for a stamp number. | Issue a stamp number in Benchline |
| 6 New login, no stamp | 101789 | VDELRIO | Del Río, Vincent | MCH | Machinist |   | In file, new ID | Rev F has no code for machine shop work (see group 8). The PAI file has no field for a stamp number. | Issue a stamp number in Benchline, if this person will stamp |
| 6 New login, no stamp | 101803 | LVEGA2 | Vega, Luis | ELE | Component Technician II | ELE | In file, new ID | Holds a current authorization. The PAI file has no field for a stamp number. | Issue a stamp number in Benchline |
| 6 New login, no stamp | 101824 | DVALDES | Valdés, Devon | HYD | Component Technician I |   | In file, new ID | No authorization yet (see group 4). The PAI file has no field for a stamp number. | Issue a stamp number in Benchline once authorized |
| 6 New login, no stamp | 101840 | HGALVEZ | Gálvez, Hugo | WHB | Component Technician I |   | In file, new ID | No authorization yet (see group 4). The PAI file has no field for a stamp number. | Issue a stamp number in Benchline once authorized |
| 7 Agency technician |   | ABOFILL | Bofill, Alain | ELE | Agency | ELE | Not in file | CourseLedger supports: ELE through 08/31/2027. Stamp 704. | Key authorizations in Benchline by hand |
| 7 Agency technician |   | CFONTAINE | Fontaine, Cedric | SPR | Agency |   | Not in file | CourseLedger has HF-100 and RSM-110 only, so the matrix gives no authorization. Stamp 705. | Decide what this person may stamp, if anything |
| 7 Agency technician |   | DPRYCE | Pryce, Dexter | WHB | Agency | WHB | Not in file | CourseLedger supports: WHB through 08/31/2027. Stamp 703. | Key authorizations in Benchline by hand |
| 7 Agency technician |   | MARCE | Arce, Milton | WHB | Agency | FLK, TST, WHB | Not in file | CourseLedger supports: FLK through 01/31/2028, TST through 02/28/2027, WHB through 02/28/2027. Stamp 706. | Key authorizations in Benchline by hand |
| 7 Agency technician |   | RCOLEMAN | Coleman, Randy | HYD | Agency | HYD | Not in file | CourseLedger supports: HYD through 07/31/2027. Stamp 701. | Key authorizations in Benchline by hand |
| 7 Agency technician |   | YCORRALES | Corrales, Yasmani | HYD | Agency | HYD | Not in file | CourseLedger supports: HYD through 12/31/2026. Stamp 702. | Key authorizations in Benchline by hand |
| 8 Stamp, no matrix code | 100123 | SARDINASA | Sardiñas, Andre | MCH | Machinist |   | No A record | Holds stamp 123. Rev F has no code for machine shop work. | Confirm no step this person stamps needs an authorization |
| 8 Stamp, no matrix code | 100141 | MHIDALGO | Hidalgo, Maritza | MCH | Shop Supervisor |   | No A record | Holds stamp 196. Rev F has no code for machine shop work. | Confirm no step this person stamps needs an authorization |
| 8 Stamp, no matrix code | 100218 | BSANTANA | Santana, Brian | MCH | Machinist |   | No A record | Holds stamp 348. Rev F has no code for machine shop work. | Confirm no step this person stamps needs an authorization |
| 8 Stamp, no matrix code | 100244 | VGRANT | Grant, Vanessa | SPR | Lead Technician |   | No A record | Holds stamp 384. Rev F has no code for paint and strip work. | Confirm no step this person stamps needs an authorization |
| 8 Stamp, no matrix code | 100586 | JGONZALEZ | González, Jorge | SPR | Painter |   | No A record | Holds stamp 365. Rev F has no code for paint and strip work. | Confirm no step this person stamps needs an authorization |
| 8 Stamp, no matrix code | 100661 | MGARCIA | García, Marcus | SPR | Painter |   | No A record | Holds stamp 146. Rev F has no code for paint and strip work. | Confirm no step this person stamps needs an authorization |
| 8 Stamp, no matrix code | 100765 | VVIERA | Viera, Vanessa | MCH | Machinist |   | No A record | Holds stamp 330. Rev F has no code for machine shop work. | Confirm no step this person stamps needs an authorization |
| 8 Stamp, no matrix code | 100948 | DWALKER | Walker, Dayron | MCH | Machinist |   | No A record | Holds stamp 216. Rev F has no code for machine shop work. | Confirm no step this person stamps needs an authorization |
| 8 Stamp, no matrix code | 100968 | DSALAZAR | Salazar, Dayron | QAI | Quality Auditor |   | No A record | Holds stamp 325. Rev F has no code for auditing. | Confirm no step this person stamps needs an authorization |
| 8 Stamp, no matrix code | 101000 | VNELSON | Nelson, Viviana | MCH | Machinist |   | No A record | Holds stamp 187. Rev F has no code for machine shop work. | Confirm no step this person stamps needs an authorization |
| 8 Stamp, no matrix code | 101143 | DWRIGHT | Wright, Daniel | SPR | Process Technician |   | No A record | Holds stamp 130. Rev F has no code for plating process work (PT2 and MT2 cover inspection only). | Confirm no step this person stamps needs an authorization |
| 8 Stamp, no matrix code | 101177 | AGALVEZ | Gálvez, Ariel | TDC | Lead Technician |   | No A record | Holds stamp 271. Rev F has no code for teardown and cleaning. | Confirm no step this person stamps needs an authorization |
| 8 Stamp, no matrix code | 101223 | OHODGE | Hodge, Osvaldo | SPR | Painter |   | No A record | Holds stamp 150. Rev F has no code for paint and strip work. | Confirm no step this person stamps needs an authorization |
| 8 Stamp, no matrix code | 101266 | CFIGUEROA | Figueroa, Carlos | MCH | Machinist |   | No A record | Holds stamp 170. Rev F has no code for machine shop work. | Confirm no step this person stamps needs an authorization |
| 8 Stamp, no matrix code | 101279 | DHARRIS | Harris, Diana | SPR | Process Technician |   | No A record | Holds stamp 373. Rev F has no code for plating process work (PT2 and MT2 cover inspection only). | Confirm no step this person stamps needs an authorization |
| 8 Stamp, no matrix code | 101504 | KDUQUE | Duque, Karen | QAI | Quality Auditor |   | No A record | Holds stamp 105. Rev F has no code for auditing. | Confirm no step this person stamps needs an authorization |
| 8 Stamp, no matrix code | 101553 | YMUNOZ | Muñoz, Yunior | SPR | Process Technician |   | No A record | Holds stamp 129. Rev F has no code for plating process work (PT2 and MT2 cover inspection only). | Confirm no step this person stamps needs an authorization |
| 8 Stamp, no matrix code | 101596 | OGUERRA | Guerra, Osvaldo | SPR | Process Technician |   | No A record | Holds stamp 173. Rev F has no code for plating process work (PT2 and MT2 cover inspection only). | Confirm no step this person stamps needs an authorization |
| 8 Stamp, no matrix code | 101659 | JFRANCOIS | François, Juan | TDC | Component Technician I |   | No A record | Holds stamp 231. Rev F has no code for teardown and cleaning. | Confirm no step this person stamps needs an authorization |

… (2 more rows in the original file)
