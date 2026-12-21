#!/usr/bin/env python3
"""
hb208_response.py  -  RECIST 1.1 and iRECIST response derivation for HB208-201

    python hb208_response.py  <export folder>  <output workbook.xlsx>

Example:
    python hb208_response.py  ./2026-09_export  ./HB208-201_results_2026-09.xlsx

Nothing in this file needs editing between data cuts. The program reads the CSV files
in the folder, derives every time point and overall response from LOCKED reads, and
writes the four sheets in data dictionary BC-DD-0147 (TIMEPOINT, SUBJECT, STAGE1, ISSUES).
It never changes the export and never corrects a value; doubtful values are used as they
stand and listed on ISSUES.

Data cutoff: taken from the data dictionary workbook if one is in the folder and it
describes this export. It can be given by hand with  --cutoff YYYY-MM-DD.

Needs Python 3.10 or later, pandas and openpyxl (Charter Section 11).

Sources of the rules (cited in the code as P = protocol v3.0, C = charter v2.1):
    P 3.2, 6.4, 8.2, 10.1-10.5;  C 3, 5, 6, 7, 8, 9
    RECIST 1.1: Eisenhauer 2009.   iRECIST: Seymour 2017 (Table 2 for time points).
"""

import argparse
import hashlib
import re
import sys
from copy import copy
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta
from fractions import Fraction
from pathlib import Path

import pandas as pd
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

VERSION = "1.0"

# ---------------------------------------------------------------- study constants
STAGE1_N = 24               # P 3.2
STAGE1_GO = 5               # P 3.2: 5 or more confirmed responses = continue
CONFIRM_DAYS = 28           # P 10.4(a), 10.5
MIN_SD_DAYS = 42            # P 10.4(b), 10.5
BASELINE_DAYS = 28          # C 5
TSTM_MM = Fraction(5)       # RECIST 1.1: too small to measure counts as 5 mm
NODE_NORMAL_MM = 10         # RECIST 1.1: node short axis below 10 mm is normal
PD_ABS_MM = 5               # RECIST 1.1: PD also needs 5 mm absolute growth
WINDOW_DAYS = 7             # P 8.2
EARLY_VISITS = [("W06", 42), ("W12", 84), ("W18", 126), ("W24", 168)]   # P 8.2
LATE_START_WEEK, LATE_EVERY_WEEKS = 33, 9                                # P 8.2

COORDINATOR = "Ethan Tucker (study coordinator)"
MED_DIR = "Thuy Bergstrom (Medical Director)"
SPONSOR = "Sponsor"

FILES = {
    "subjects": "SUBJID SITE C1D1_DATE TRT_STATUS LAST_DOSE_DATE DISC_REASON DEATH_DATE",
    "scans": "SUBJID VISIT REGION SCAN_DATE QUALITY",
    "target_lesions": "SUBJID VISIT LESION_ID LOC_CODE DIAM_TYPE STATUS DIAM_MM READER "
                      "READ_VERSION READ_STATUS READ_DATE",
    "nontarget_lesions": "SUBJID VISIT LESION_ID LOC_CODE STATUS SHORT_AXIS_MM "
                         "CHANGE_FROM_PRIOR READER READ_VERSION READ_STATUS READ_DATE",
    "new_lesions": "SUBJID VISIT LESION_ID LOC_CODE STATUS NL_TYPE DIAM_MM CHANGE_FROM_PRIOR "
                   "READER READ_VERSION READ_STATUS READ_DATE",
    "other_therapy": "SUBJID THERAPY_TYPE DESCRIPTION LOC_CODE START_DATE",
    "site_response": "SUBJID SITE_BEST_RESPONSE SITE_FIRST_RESPONSE_DATE",
}
CODED = ("VISIT LESION_ID LOC_CODE DIAM_TYPE STATUS READ_STATUS CHANGE_FROM_PRIOR NL_TYPE QUALITY "
         "REGION THERAPY_TYPE TRT_STATUS DISC_REASON SITE_BEST_RESPONSE").split()
TL_STATUS = {"MEASURED", "TSTM", "ABSENT", "MERGED", "NE"}
NTL_STATUS = {"PRESENT", "ABSENT", "UNEQUIVOCAL PROGRESSION", "NE"}
NL_STATUS = {"EQUIVOCAL", "UNEQUIVOCAL", "RESOLVED"}


class InputError(Exception):
    """Something in the folder stops the run. The message is shown to the user as is."""


# ---------------------------------------------------------------- small helpers
def parse_date(text):
    """ISO date, or None."""
    try:
        return datetime.strptime(text, "%Y-%m-%d").date() if len(text) == 10 else None
    except ValueError:
        return None


def parse_start(text):
    """Therapy start (P 10.1). Returns (date or None, 'FULL' / 'DAY MISSING' / 'UNKNOWN')."""
    full = parse_date(text)
    if full:
        return full, "FULL"
    if re.fullmatch(r"\d{4}-\d{2}", text):
        full = parse_date(text + "-01")
        if full:
            return full, "DAY MISSING"
    return None, "UNKNOWN"


def parse_mm(text):
    """Exact decimal value, so that 63 against 90 is exactly -30%."""
    try:
        value = Fraction(text)
        return value if value >= 0 else None
    except (ValueError, ZeroDivisionError):
        return None


def mm(value):
    """Millimetres for display."""
    number = float(value)
    return str(int(number)) if number == int(number) else f"{number:.1f}"


def pct(new, old):
    """Percent change rounded half away from zero to 1 decimal; None if old is zero."""
    if new is None or not old:
        return None
    change = (new - old) / old * 1000
    whole = int(abs(change) + Fraction(1, 2))
    return (whole if change >= 0 else -whole) / 10


def schedule():
    """Scheduled visits after baseline as (label, day), P 8.2."""
    yield from EARLY_VISITS
    week = LATE_START_WEEK
    while week < 600:
        yield f"W{week:02d}", week * 7
        week += LATE_EVERY_WEEKS


SCHEDULE = list(schedule())
SCHEDULE_DAY = dict(SCHEDULE)


# ---------------------------------------------------------------- data structures
@dataclass
class Issue:
    priority: str           # HIGH = could change a result; MEDIUM = needs a person; INFO
    subjid: str
    visit: str
    issue: str
    handling: str
    effect: str = ""
    who: str = ""
    action: str = ""


@dataclass
class TimePoint:
    visit: str
    first: date
    last: date
    regions: set
    quality: set
    tl: dict = field(default_factory=dict)       # lesion id -> row
    ntl: dict = field(default_factory=dict)
    nl: dict = field(default_factory=dict)


@dataclass
class Subject:
    subjid: str
    row: dict
    c1d1: date | None
    visits: list = field(default_factory=list)   # all TimePoints in date order
    therapy: list = field(default_factory=list)
    site_bor: str = ""
    site_date: str = ""


@dataclass
class TPResult:
    tp: TimePoint
    used: bool = True
    total: Fraction | None = None
    pct_bl: float | None = None
    pct_nadir: float | None = None
    tl: str = ""
    ntl: str = ""
    nl: str = "N"
    recist: str = ""
    irecist: str = ""
    notes: list = field(default_factory=list)


@dataclass
class Result:
    subj: Subject
    baseline: TimePoint | None = None
    measurable: bool = False
    tps: list = field(default_factory=list)
    therapy_start: date | None = None
    evaluable: bool = False
    eval_reason: str = ""
    order: int | None = None
    bor: str = "NE"
    resp_date: date | None = None
    pd_date: date | None = None
    pd_visit: str = ""
    ibor: str = "NE"
    iresp_date: date | None = None
    ipd_date: date | None = None
    ipd_status: str = ""
    icpd_date: date | None = None
    notes: list = field(default_factory=list)
    issues: list = field(default_factory=list)
    pending: dict | None = None                  # unconfirmed response still open
    whatif: list = field(default_factory=list)   # doubtful values that would change BOR

    @property
    def responder(self):
        return self.evaluable and self.bor in ("CR", "PR")

    @property
    def iresponder(self):
        return self.evaluable and self.ibor in ("iCR", "iPR")


# ---------------------------------------------------------------- reading the export
def read_export(folder):
    if not folder.is_dir():
        raise InputError(f"The input folder was not found: {folder}")
    by_name = {p.name.lower(): p for p in folder.iterdir()}
    missing = [f"{name}.csv" for name in FILES if f"{name}.csv" not in by_name]
    if missing:
        raise InputError("These files are missing from the folder: " + ", ".join(missing))
    data, hashes = {}, []
    for name, columns in FILES.items():
        path = by_name[f"{name}.csv"]
        try:
            frame = pd.read_csv(path, dtype=str, keep_default_na=False, encoding="utf-8-sig")
        except Exception as err:
            raise InputError(f"{path.name} could not be read: {err}") from err
        frame.columns = [str(c).strip().upper() for c in frame.columns]
        absent = [c for c in columns.split() if c not in frame.columns]
        if absent:
            raise InputError(f"{path.name} has no column: {', '.join(absent)}")
        for column in frame.columns:
            frame[column] = frame[column].str.strip()
            if column in CODED:
                frame[column] = frame[column].str.upper()
        data[name] = frame
        digest = hashlib.sha256(path.read_bytes()).hexdigest()[:16]
        hashes.append((path.name, len(frame), digest))
    if data["subjects"].empty or not data["subjects"]["SUBJID"].is_unique:
        raise InputError("subjects.csv is empty or has a participant listed twice.")
    for name in FILES:          # a date re-saved by Excel would otherwise be lost silently
        for column in data[name].columns:
            if column.endswith("DATE"):
                values = data[name][column]
                bad = values[~values.str.fullmatch(r"(\d{4}(-\d{2}(-\d{2})?)?)?")]
                if len(bad):
                    raise InputError(f"{name}.csv, {column}: '{bad.iloc[0]}' is not an ISO date. Was the "
                                     "file opened and saved in Excel? Use the original export.")
    return data, hashes


def dictionary_dates(folder):
    """(cutoff, export date) from the 'About' sheet of a dictionary workbook, if present."""
    for path in sorted(folder.glob("*.xlsx")):
        if path.name.startswith("~$"):
            continue
        try:
            book = load_workbook(path, read_only=True, data_only=True)
            if "About" not in book.sheetnames:
                continue
            text = " ".join(str(c) for r in book["About"].iter_rows(values_only=True)
                            for c in r if c is not None)
            book.close()
        except Exception:
            continue
        found = []
        for word in ("cutoff", "exported"):
            hit = re.search(word + r"\s+(\d{1,2} [A-Za-z]+ \d{4})", text, re.I)
            found.append(datetime.strptime(hit.group(1), "%d %B %Y").date() if hit else None)
        if found[0]:
            return found[0], found[1], path.name
    return None, None, ""


def find_cutoff(folder, data, given, issues):
    """Returns (cutoff or None, description). A dictionary left over from an older cut is ignored."""
    reads = [parse_date(d) for n in ("target_lesions", "nontarget_lesions", "new_lesions")
             for d in data[n]["READ_DATE"]]
    latest_read = max((d for d in reads if d), default=None)
    latest_scan = max((d for d in map(parse_date, data["scans"]["SCAN_DATE"]) if d), default=None)
    if given:
        return given, "given on the command line"
    cutoff, exported, name = dictionary_dates(folder)
    if cutoff and exported and latest_read and latest_read > exported:
        issues.append(Issue(
            "HIGH", "", "", f"{name} says this cut was exported {exported}, but the export holds reads "
            f"signed up to {latest_read}. The dictionary is from an older cut.",
            "The dictionary cutoff was not used. Every scan in the export was used.",
            "None, if the export stops at the right cutoff.", COORDINATOR,
            "Put the current dictionary in the folder, or run again with --cutoff YYYY-MM-DD."))
    elif cutoff:
        return cutoff, f"from {name}"
    else:
        issues.append(Issue(
            "MEDIUM", "", "", "No data cutoff was found in the folder.",
            "Every scan in the export was used.", "None, if the export stops at the right cutoff.",
            COORDINATOR, "Put the data dictionary in the folder, or run again with --cutoff YYYY-MM-DD."))
    return None, f"not stated; latest scan in the export is {latest_scan}"


def locked_rows(frame, subjid, kind, issues):
    """The read that counts for each visit and lesion: LOCKED, highest version (C 9)."""
    chosen, superseded, seen = {}, {}, set()
    for row in frame[frame["SUBJID"] == subjid].to_dict("records"):
        key = (row["VISIT"], row["LESION_ID"])
        seen.add(key)
        if row["READ_STATUS"] != "LOCKED":
            superseded[key] = row
            continue
        if key in chosen:
            issues.append(Issue("HIGH", subjid, row["VISIT"],
                                f"{kind} {row['LESION_ID']} has more than one LOCKED read.",
                                "The highest read version was used.", "Not known.", COORDINATOR,
                                "Find out which read is current and mark the other SUPERSEDED."))
            version = [int(r["READ_VERSION"]) if r["READ_VERSION"].isdigit() else 0
                       for r in (row, chosen[key])]
            if version[0] <= version[1]:
                continue
        chosen[key] = row
    for visit, lesion in sorted(seen - set(chosen)):
        issues.append(Issue("HIGH", subjid, visit, f"{kind} {lesion} has no LOCKED read.",
                            "Treated as not read.", "The time point may be NE until it is locked.",
                            COORDINATOR, "Get the read locked."))
    return chosen, superseded


def build_subjects(data, issues):
    known = set(data["subjects"]["SUBJID"])
    for name in FILES:
        for stray in sorted(set(data[name]["SUBJID"]) - known):
            issues.append(Issue("HIGH", stray, "", f"In {name}.csv but not in subjects.csv.",
                                "Not derived.", "The participant is not in any count.",
                                COORDINATOR, "Correct the participant number or add the participant."))
    subjects = []
    for row in data["subjects"].sort_values("SUBJID").to_dict("records"):
        sid = row["SUBJID"]
        subj = Subject(sid, row, parse_date(row["C1D1_DATE"]))
        if (subj.c1d1 is None) != (row["TRT_STATUS"] == "NOT TREATED"):
            issues.append(Issue("HIGH", sid, "", f"Treatment status is {row['TRT_STATUS'] or 'blank'} but C1D1 "
                                f"is {row['C1D1_DATE'] or 'blank'}.", "The C1D1 date decides: no full date means "
                                "not treated.", "Changes who is in the counts.", COORDINATOR,
                                "Check the C1D1 date with the site."))
        local = []                                        # issues about this participant
        visits = {}
        scans = data["scans"][data["scans"]["SUBJID"] == sid]
        for visit, group in scans.groupby("VISIT", sort=False):
            dates = [d for d in map(parse_date, group["SCAN_DATE"]) if d]
            if len(dates) < len(group):
                local.append(Issue("HIGH", sid, visit, "A scan has no full date.", "That scan was left out of the "
                                   "time point dates.", "Dates may be wrong.", COORDINATOR, "Supply the scan date."))
            if dates:
                regions = {part.strip() for text in group["REGION"] for part in text.split("/")}
                visits[visit] = TimePoint(visit, min(dates), max(dates), regions, set(group["QUALITY"]))
        for name, kind, slot in (("target_lesions", "Target lesion", "tl"),
                                 ("nontarget_lesions", "Non-target lesion", "ntl"),
                                 ("new_lesions", "New lesion", "nl")):
            chosen, superseded = locked_rows(data[name], sid, kind, local)
            for (visit, lesion), lesion_row in sorted(chosen.items()):
                if visit in visits:
                    getattr(visits[visit], slot)[lesion] = lesion_row
                else:
                    local.append(Issue("HIGH", sid, visit, f"{kind} {lesion} was read but the visit has no dated "
                                       "scan.", "The read was not used.", "A time point may be missing.", COORDINATOR,
                                       "Add or correct the scan record."))
            replaced = {}
            for (visit, lesion), old in sorted(superseded.items()):
                if (visit, lesion) in chosen and slot == "tl":
                    new = chosen[(visit, lesion)]
                    if old["DIAM_MM"] != new["DIAM_MM"]:
                        replaced.setdefault(visit, []).append(
                            f"{lesion} {old['DIAM_MM'] or old['STATUS']} -> {new['DIAM_MM'] or new['STATUS']}")
            for visit, changes in replaced.items():
                local.append(Issue("INFO", sid, visit, "Re-read: " + ", ".join(changes) + " mm.",
                                   "The LOCKED re-read was used; the SUPERSEDED read was not (Charter 9)."))
        subj.visits = sorted(visits.values(), key=lambda t: (t.first, t.last))
        subj.therapy = data["other_therapy"][data["other_therapy"]["SUBJID"] == sid].to_dict("records")
        site = data["site_response"][data["site_response"]["SUBJID"] == sid].to_dict("records")
        if site:
            subj.site_bor, subj.site_date = site[0]["SITE_BEST_RESPONSE"], site[0]["SITE_FIRST_RESPONSE_DATE"]
        readers = {r["READER"] for t in subj.visits for d in (t.tl, t.ntl, t.nl) for r in d.values()}
        if len(readers) > 1:
            local.append(Issue("MEDIUM", sid, "", f"Read by more than one reader: {', '.join(sorted(readers))}.",
                               "All locked reads were used.", "Charter 1 says one reader per participant.",
                               MED_DIR, "Confirm this is acceptable."))
        issues.extend(local)
        subjects.append(subj)
    return subjects


# ---------------------------------------------------------------- baseline (C 5)
def choose_baseline(subj):
    """Last complete set on or before C1D1 and within 28 days of it."""
    candidates = []
    for tp in subj.visits:
        complete = {"CHEST", "ABDOMEN", "PELVIS"} <= tp.regions
        in_time = tp.last <= subj.c1d1 and (subj.c1d1 - tp.first).days <= BASELINE_DAYS
        if complete and in_time and "INADEQUATE" not in tp.quality:
            candidates.append(tp)
    return candidates[-1] if candidates else None


# ---------------------------------------------------------------- target lesions (C 6.1, 7.4)
def is_node(row):
    return row["DIAM_TYPE"] == "SAX"


def target_parts(base_id, tp, fragments_seen):
    """Rows that stand for one baseline lesion at this time point: itself or its fragments."""
    pieces = {i: r for i, r in tp.tl.items() if re.fullmatch(re.escape(base_id) + r"[A-Z]", i)}
    if pieces:
        fragments_seen.setdefault(base_id, set()).update(pieces)
        return pieces, fragments_seen[base_id] - set(pieces)
    own = tp.tl.get(base_id)
    return ({base_id: own}, set()) if own else ({}, {base_id})


def assess_targets(res, out, tp, base, bl_sum, nadir, treated, fragments_seen, had_cr, override):
    """Fills sum, percent changes and target lesion response. Returns {lesion: mm} measured or assigned."""
    sid = res.subj.subjid
    values, missing_why = {}, []
    all_gone = True                          # CR test: non-nodes gone, nodes below 10 mm
    reappeared = []
    for base_id, base_row in base.tl.items():
        rows, absent_rows = target_parts(base_id, tp, fragments_seen)
        if base_id in treated:
            missing_why.append(f"{base_id} not evaluable after local therapy")
            continue
        for lesion in sorted(absent_rows):
            if (tp.visit, lesion) in override:
                values[lesion] = override[(tp.visit, lesion)]
                all_gone = False
            else:
                missing_why.append(f"{lesion} has no row in the export")
                res.issues.append(("MISSING_TL", tp, lesion, base_row))
        for lesion, row in rows.items():
            status, value = row["STATUS"], None
            if status == "MEASURED":
                value = override.get((tp.visit, lesion), parse_mm(row["DIAM_MM"]))
                if value is None:
                    missing_why.append(f"{lesion} MEASURED but no usable diameter")
                    res.issues.append(Issue("HIGH", sid, tp.visit, f"{lesion} is MEASURED but the diameter is "
                                            f"'{row['DIAM_MM']}'.", "Treated as not evaluable.", "Sum not calculable.",
                                            f"{row['READER']} (reader)", f"Re-read {lesion} at {tp.visit}."))
                    continue
            elif status == "TSTM":
                value = TSTM_MM
                out.notes.append(f"{lesion} too small to measure, counted as 5 mm")
            elif status == "ABSENT":
                value = Fraction(0)
            elif status == "MERGED":
                value = Fraction(0)
                out.notes.append(f"{lesion} merged; its size is inside the surviving lesion")
                if not any(r["STATUS"] == "MEASURED" for i, r in tp.tl.items() if i != lesion):
                    missing_why.append(f"{lesion} MERGED but no surviving lesion is measured")
                    res.issues.append(Issue("HIGH", sid, tp.visit, f"{lesion} is MERGED but no other target lesion is "
                                            "measured.", "Treated as not evaluable.", "Sum not calculable.",
                                            f"{row['READER']} (reader)", f"Re-read {tp.visit}."))
                    continue
            else:
                missing_why.append(f"{lesion} not evaluable")
                if status not in TL_STATUS:
                    res.issues.append(Issue("HIGH", sid, tp.visit, f"{lesion} has status '{status}', not in the "
                                            "charter.", "Treated as not evaluable.", "Sum not calculable.",
                                            COORDINATOR, "Correct the status."))
                continue
            values[lesion] = value
            if is_node(row):
                all_gone = all_gone and value < NODE_NORMAL_MM
            else:
                gone = value == 0
                all_gone = all_gone and gone
                if not gone:
                    reappeared.append(lesion)
        if len(rows) > 1:
            out.notes.append(f"{base_id} has split; fragments added together")
    partial = sum(values.values(), Fraction(0))
    grew = partial - nadir >= PD_ABS_MM and partial * 5 >= nadir * 6      # +20% and +5 mm
    if not missing_why:
        out.total = partial
        out.pct_bl, out.pct_nadir = pct(partial, bl_sum), pct(partial, nadir)
        if nadir == 0 and partial > 0:
            out.notes.append("Lowest earlier sum was 0, so % from nadir cannot be given")
        if all_gone:
            out.tl = "CR"
        elif had_cr and reappeared:
            out.tl = "PD"
            out.notes.append(f"{', '.join(reappeared)} back after complete response")
        elif grew:
            out.tl = "PD"
            if nadir == 0 or partial * 5 < bl_sum * 6:
                out.notes.append(f"PD is against the lowest earlier sum ({mm(nadir)} mm), not baseline ({mm(bl_sum)} mm)")
        elif partial * 10 <= bl_sum * 7:                                  # -30%
            out.tl = "PR"
        else:
            out.tl = "SD"
            if nadir > 0 and partial * 5 >= nadir * 6:
                out.notes.append(f"Up {out.pct_nadir:.1f}% from nadir but only {mm(partial - nadir)} mm; "
                                 "PD needs 5 mm")
    else:
        out.notes.append("; ".join(missing_why))
        if grew:
            out.tl = "PD"
            out.notes.append(f"Lesions that could be measured already add up to {mm(partial)} mm against a nadir of "
                             f"{mm(nadir)} mm, so this is PD whatever the missing lesion measures")
        else:
            out.tl = "NE"
    return values


# ---------------------------------------------------------------- non-target lesions (C 6.2)
def assess_nontargets(res, out, tp, base, had_cr):
    if not base.ntl:
        out.ntl = "NA"
        return
    sid, states = res.subj.subjid, []
    for lesion in base.ntl:
        row = tp.ntl.get(lesion)
        if row is None:
            states.append("NE")
            out.notes.append(f"{lesion} has no row in the export")
            res.issues.append(Issue("MEDIUM", sid, tp.visit, f"Non-target lesion {lesion} has no row.",
                                    "Treated as not evaluable.", "Complete response cannot be given at this visit.",
                                    COORDINATOR, f"Ask the reader to report {lesion} at {tp.visit}."))
            continue
        status, axis = row["STATUS"], parse_mm(row["SHORT_AXIS_MM"])
        if status == "PRESENT" and row["LOC_CODE"].startswith("LN-") and axis is not None and axis < NODE_NORMAL_MM:
            states.append("ABSENT")                     # node back to normal size
        elif status == "PRESENT" and had_cr and not row["LOC_CODE"].startswith("LN-"):
            states.append("UNEQUIVOCAL PROGRESSION")
            out.notes.append(f"{lesion} back after complete response")
        else:
            states.append(status)
            if status not in NTL_STATUS:
                res.issues.append(Issue("HIGH", sid, tp.visit, f"{lesion} has status '{status}', not in the charter.",
                                        "Treated as not evaluable.", "", COORDINATOR, "Correct the status."))
    if "UNEQUIVOCAL PROGRESSION" in states:
        out.ntl = "PD"
    elif all(s == "ABSENT" for s in states):
        out.ntl = "CR"
    elif any(s not in ("ABSENT", "PRESENT") for s in states):
        out.ntl = "NE"
        out.notes.append("Non-target disease not fully evaluable")
    else:
        out.ntl = "NON-CR/NON-PD"


# ---------------------------------------------------------------- new lesions (C 6.3)
def new_lesion_history(res, tps):
    """
    State of every new lesion at every usable time point: {visit: {lesion: row-like dict}}.
    An EQUIVOCAL lesion later called UNEQUIVOCAL counts as new from the first scan that showed it
    (RECIST 1.1, new lesions). A lesion with no row at a later visit is carried forward as unchanged.
    """
    history, live = {}, {}
    for tp in tps:
        now = {}
        for lesion, row in tp.nl.items():
            state = {"status": row["STATUS"], "type": row["NL_TYPE"], "mm": parse_mm(row["DIAM_MM"]),
                     "change": row["CHANGE_FROM_PRIOR"], "backdated": False}
            if row["STATUS"] not in NL_STATUS:
                state["status"] = "EQUIVOCAL"
                res.issues.append(Issue("HIGH", res.subj.subjid, tp.visit, f"{lesion} has status '{row['STATUS']}', "
                                        "not in the charter.", "Treated as EQUIVOCAL.", "PD may be missed.",
                                        COORDINATOR, "Correct the status."))
            now[lesion] = state
        for lesion, old in live.items():
            if lesion not in now and old["status"] != "RESOLVED":
                now[lesion] = dict(old, change="NO CHANGE", carried=True)
                if tp.regions >= {"CHEST", "ABDOMEN", "PELVIS"}:
                    res.issues.append(Issue("MEDIUM", res.subj.subjid, tp.visit, f"New lesion {lesion} has no row.",
                                            "Carried forward as still present, unchanged.", "",
                                            COORDINATOR, f"Ask the reader to report {lesion} at {tp.visit}."))
        live.update(now)
        history[tp.visit] = now
    for i, tp in enumerate(tps):                         # backdate equivocal lesions
        for lesion, state in history[tp.visit].items():
            if state["status"] != "EQUIVOCAL":
                continue
            for later in tps[i + 1:]:
                status = history[later.visit].get(lesion, {}).get("status")
                if status == "UNEQUIVOCAL":
                    state["backdated"] = later.visit
                if status != "EQUIVOCAL":
                    break
    return history


# ---------------------------------------------------------------- combining the three parts
def combine(tl, ntl, new_lesion):
    """Overall time-point response, RECIST 1.1 Tables 1 to 3 (and C 7.2 without measurable disease)."""
    if "PD" in (tl, ntl) or new_lesion:
        return "PD"
    if tl == "NA":
        return {"CR": "CR", "NON-CR/NON-PD": "NON-CR/NON-PD"}.get(ntl, "NE")
    if tl == "CR":
        return "CR" if ntl in ("CR", "NA") else "PR"
    return tl


IMAP = {"CR": "iCR", "PR": "iPR", "SD": "iSD", "NON-CR/NON-PD": "NON-iCR/NON-iUPD", "NE": "NE"}


class IRecist:
    """
    iRECIST time points (Seymour 2017, Table 2). An unconfirmed progression (iUPD) stays open until
      - it is confirmed, at least 28 days later, by further growth of what had progressed (5 mm in the
        target sum, 5 mm in the sum of new target lesions, any increase in non-target or new non-target
        lesions, another new lesion) or by progression of a kind not seen at the iUPD; or
      - every sign of progression has gone, which resets the bar.
    A new lesion that is still present but has not grown keeps the response at iUPD.
    Growth is measured from the time point where iUPD was first called.
    """

    def __init__(self):
        self.open = None
        self.done = False

    def step(self, tp, out, values, ntl_rows, nl_now):
        present = {i: s for i, s in nl_now.items() if s["status"] == "UNEQUIVOCAL" or s["backdated"]}
        overall = combine(out.tl, out.ntl, bool(present))
        if self.open is None:
            if overall != "PD":
                return IMAP[overall]
            self.open = {"tp": tp, "tl": dict(values) if out.tl == "PD" else None, "ntl": out.ntl == "PD",
                         "nl": {i: s["mm"] for i, s in present.items()}, "grown": set()}
            return "iUPD"
        op, why = self.open, []
        # growth flags run from the iUPD, so growth seen at an early extra visit is not forgotten
        for lesion, row in list(ntl_rows.items()):
            self.flag("N:" + lesion, row["CHANGE_FROM_PRIOR"])
        for lesion, state in present.items():
            self.flag("L:" + lesion, state["change"])
        if op["tl"] is not None:
            common = set(op["tl"]) & set(values)
            complete = set(op["tl"]) == set(values) or out.total is not None
            rise = (sum(values.values()) - sum(op["tl"].values())) if complete else \
                sum((values[i] - op["tl"][i] for i in common), Fraction(0))
            if rise >= PD_ABS_MM:
                why.append(f"target sum up a further {mm(rise)} mm")
        elif out.tl == "PD":
            why.append("target lesions now progress as well")
        if op["ntl"]:
            if any(g.startswith("N:") for g in op["grown"]):
                why.append("non-target disease increased further")
        elif out.ntl == "PD":
            why.append("non-target disease now progresses as well")
        if op["nl"]:
            extra = sorted(set(present) - set(op["nl"]))
            if extra:
                why.append(f"another new lesion ({', '.join(extra)})")
            both = [i for i in present if op["nl"].get(i) is not None and present[i]["mm"] is not None]
            rise = sum((present[i]["mm"] - op["nl"][i] for i in both), Fraction(0))
            if rise >= PD_ABS_MM:
                why.append(f"new target lesions up {mm(rise)} mm")
            elif any(present[i]["type"] == "TARGET" and "L:" + i in op["grown"] for i in both):
                out.notes.append(f"New lesion up only {mm(rise)} mm; confirming needs 5 mm")
            if any("L:" + i in op["grown"] and present[i]["type"] != "TARGET" for i in present):
                why.append("new non-target lesion increased")
        elif present:
            why.append(f"new lesion ({', '.join(sorted(present))})")
        days = (tp.first - op["tp"].first).days
        if why and days >= CONFIRM_DAYS:
            self.done = True
            out.notes.append(f"Progression of {op['tp'].first} confirmed after {days} days: " + "; ".join(why))
            return "iCPD"
        if why:
            out.notes.append(f"Further growth, but only {days} days after iUPD; confirming needs 28")
            return "iUPD"
        if overall == "PD":
            out.notes.append("Progression still present, no further growth: not confirmed")
            return "iUPD"
        if overall == "NE" or (op["tl"] is not None and out.tl == "NE") or (op["ntl"] and out.ntl == "NE"):
            return "NE"
        out.notes.append(f"Signs of progression of {op['tp'].first} have gone; iRECIST starts afresh")
        self.open = None
        return IMAP[overall]

    def flag(self, key, change):
        if change == "INCREASED":
            self.open["grown"].add(key)
        elif change in ("DECREASED", "ABSENT"):
            self.open["grown"].discard(key)


# ---------------------------------------------------------------- best overall response (P 10.4, 10.5)
def best_overall(c1d1, rows, prefix=""):
    """
    rows: [(response, TimePoint)] in date order inside the evaluation window, up to and including PD.
    Returns (BOR, response date, notes, pr_with_sd_between).
    """
    cr, pr, sd, non = prefix + "CR", prefix + "PR", prefix + "SD", \
        ("NON-iCR/NON-iUPD" if prefix else "NON-CR/NON-PD")
    good, notes, odd = (cr, pr), [], False

    def confirmed(i, accept):
        for j in range(i + 1, len(rows)):
            if rows[j][0] in accept and (rows[j][1].last - rows[i][1].last).days >= CONFIRM_DAYS:
                return j
        return None

    best, when = None, None
    for i, (resp, tp) in enumerate(rows):
        j = confirmed(i, (cr,)) if resp == cr else None
        if j is not None:
            best = cr
            if any(r == pr for r, _ in rows[:i]):
                notes.append(f"{cr} from {tp.visit} ({tp.last}), confirmed {rows[j][1].visit} ({rows[j][1].last})")
            break
    for i, (resp, tp) in enumerate(rows):
        if resp in good:
            j = confirmed(i, good)
            if j is not None:
                best, when = best or pr, tp.last
                odd = any(r not in good and r != "NE" for r, _ in rows[i + 1:j])
                notes.append(f"{resp} first met {tp.visit} ({tp.last}), confirmed {rows[j][1].visit} "
                             f"({rows[j][1].last}), {(rows[j][1].last - tp.last).days} days later")
                break
    if best:
        if best == pr and any(r == cr for r, _ in rows):
            notes.append(f"{cr} seen but not confirmed by a second {cr}")
        return best, when, notes, odd
    for resp, tp in rows:
        if resp in good:
            later = [r for r, t in rows if t.first > tp.first]
            end = "progressed first" if any(r in ("PD", "iUPD", "iCPD") for r in later) else "no second assessment yet" \
                if not later else "not confirmed"
            notes.append(f"{resp} at {tp.visit} ({tp.last}) not confirmed: {end}")
            break
    stable = [(r, t) for r, t in rows if r in good + (sd, non)]
    if any((t.last - c1d1).days >= MIN_SD_DAYS for _, t in stable):
        only_non = all(r == non for r, _ in stable)
        return (non if only_non else sd), None, notes, odd
    if stable:
        days = (stable[-1][1].last - c1d1).days
        notes.append(f"{stable[-1][0]} at {stable[-1][1].visit} was day {days}; SD needs {MIN_SD_DAYS} days")
    seen = {r for r, _ in rows}
    for label in ("iCPD", "iUPD", "PD"):
        if label in seen:
            return label, None, notes, odd
    return "NE", None, notes, odd


# ---------------------------------------------------------------- one participant, start to finish
def derive(subj, cutoff, override=None):
    """All responses for one treated participant. `override` {(visit, lesion): mm} is for what-if runs only."""
    override = override or {}
    res = Result(subj)
    sid, c1d1 = subj.subjid, subj.c1d1

    # new systemic therapy (P 6.4, 10.1) and local therapy (C 7.4)
    local = []
    for row in subj.therapy:
        start, how = parse_start(row["START_DATE"])
        label = row["DESCRIPTION"] or row["THERAPY_TYPE"]
        if how == "UNKNOWN":
            res.issues.append(Issue("HIGH", sid, "", f"{label}: start date '{row['START_DATE']}' has no month.",
                                    "Not applied. Responses shown are provisional (Protocol 10.1).",
                                    "Scans after the start would not count.", SPONSOR, "Decide the start date."))
            res.notes.append(f"PROVISIONAL: start date of {label} is unknown")
            continue
        if how == "DAY MISSING":
            res.issues.append(Issue("INFO", sid, "", f"{label}: start date given only as {row['START_DATE']}.",
                                    f"Taken as {start} (Protocol 10.1)."))
        if row["THERAPY_TYPE"] == "SYSTEMIC":
            if start <= c1d1:
                res.issues.append(Issue("HIGH", sid, "", f"{label} (systemic) starts {start}, not after C1D1.",
                                        "Not treated as new therapy.", "Scans after it are still used.",
                                        COORDINATOR, "Check the date with the site."))
                continue
            res.therapy_start = min(filter(None, (res.therapy_start, start)))
        else:
            if row["THERAPY_TYPE"] != "RADIATION":
                res.issues.append(Issue("MEDIUM", sid, "", f"{label}: therapy type '{row['THERAPY_TYPE']}' is not in the "
                                        "dictionary.", "Treated as local therapy (Charter 7.4).", "If it is systemic, "
                                        "later scans should not count.", COORDINATOR, "Confirm the type."))
            local.append((start, row["LOC_CODE"], label))

    res.baseline = base = choose_baseline(subj)
    post = [t for t in subj.visits if t.last > c1d1 and not t.visit.startswith("SCR")]
    if cutoff:
        for tp in [t for t in post if t.first > cutoff]:
            res.issues.append(Issue("MEDIUM", sid, tp.visit, f"Scanned {tp.first}, after the cutoff of {cutoff}.",
                                    "Left out of this cut.", "", COORDINATOR, "None if the cutoff is right."))
        post = [t for t in post if t.first <= cutoff]
    used = [t for t in post if not (res.therapy_start and t.last >= res.therapy_start)]
    for tp in post:
        if res.therapy_start and tp.first < res.therapy_start <= tp.last:
            res.issues.append(Issue("HIGH", sid, tp.visit, "New therapy started between the scans of this visit.",
                                    "The whole time point was left out.", "May change the response.", MED_DIR,
                                    "Decide whether the time point can be used."))

    # baseline sum
    bl_sum = Fraction(0)
    if base is None:
        res.issues.append(Issue("HIGH", sid, "", "No complete scan set on or before C1D1 and within 28 days.",
                                "No response derived; not counted as response-evaluable.", "Changes the counts.",
                                COORDINATOR, "Check the screening scans."))
        res.notes.append("No valid baseline")
    else:
        if not base.tl and not base.ntl:
            res.issues.append(Issue("HIGH", sid, base.visit, "The baseline scans have no locked read.",
                                    "No response derived; not counted as response-evaluable.", "Changes the counts.",
                                    COORDINATOR, "Get the baseline read locked."))
        for lesion, row in base.tl.items():
            size = override.get((base.visit, lesion), parse_mm(row["DIAM_MM"]))
            if row["STATUS"] != "MEASURED" or size is None:
                res.issues.append(Issue("HIGH", sid, base.visit, f"Baseline target lesion {lesion} has no measurement.",
                                        "No response derived.", "Changes the counts.", f"{row['READER']} (reader)",
                                        f"Re-read {lesion} at {base.visit}."))
                base = None
                break
            bl_sum += size
            if size < (15 if is_node(row) else 10):
                res.issues.append(Issue("MEDIUM", sid, res.baseline.visit, f"{lesion} is {mm(size)} mm at baseline, below "
                                        "measurable size.", "Kept as a target lesion.", "", MED_DIR, "Confirm."))
        res.measurable = bool(base and base.tl)
        for other in [v for v in subj.visits if v.visit.startswith("SCR") and v is not res.baseline]:
            other_sum = sum((parse_mm(r["DIAM_MM"]) or 0 for r in other.tl.values()), Fraction(0))
            res.notes.append(f"Baseline is {res.baseline.visit} (sum {mm(bl_sum)} mm), not {other.visit} "
                             f"({mm(other_sum)} mm, {(c1d1 - other.first).days} days before C1D1)")
            res.issues.append(Issue("INFO", sid, other.visit, f"Screening imaging was repeated. {other.visit} began "
                                    f"{(c1d1 - other.first).days} days before C1D1.",
                                    f"{res.baseline.visit} used as baseline (Charter 5)."))

    # time points
    history = new_lesion_history(res, used)
    irecist, nadir, had_cr, fragments = IRecist(), bl_sum, False, {}
    pd_seen, pd_note, ever_treated, rows_r, rows_i = False, "", set(), [], []
    for tp in post:
        out = TPResult(tp)
        res.tps.append(out)
        if "INADEQUATE" in tp.quality or "LIMITED" in tp.quality:
            grade = "INADEQUATE" if "INADEQUATE" in tp.quality else "LIMITED"
            out.notes.append(f"Scan quality {grade}")
            res.issues.append(Issue("MEDIUM" if grade == "INADEQUATE" else "INFO", sid, tp.visit,
                                    f"A scan at this visit is graded {grade}.",
                                    "The locked read was used as it stands.", "", COORDINATOR,
                                    "Request a repeat scan if not done (Charter 3)." if grade == "INADEQUATE" else ""))
        out.used = tp in used
        if base is None:
            out.tl = out.ntl = out.recist = out.irecist = "NE"
            out.notes.append("No usable baseline")
            continue
        if not tp.tl and not tp.ntl and not tp.nl:
            out.notes.append("Scanned but no locked read in the export")
            res.issues.append(Issue("HIGH", sid, tp.visit, f"Scanned {tp.first} but there is no locked read.",
                                    "Time point is NE for now.", "Response may change when it is read.",
                                    COORDINATOR, "Get the read locked."))
            out.tl, out.ntl = ("NE" if base.tl else "NA"), ("NE" if base.ntl else "NA")
            if out.used:
                out.recist, out.irecist = ("" if pd_seen else "NE"), ("" if irecist.done else "NE")
                rows_r += [] if pd_seen else [("NE", tp)]
                rows_i += [] if irecist.done else [("NE", tp)]
            continue
        # local therapy to a target lesion, from the first time point after it starts (C 7.4)
        for start, loc, label in local:
            for lesion, row in base.tl.items():
                if loc and row["LOC_CODE"] == loc and tp.last >= start and lesion not in ever_treated:
                    ever_treated.add(lesion)
                    res.notes.append(f"{lesion} had local therapy ({label}) from {start} and cannot be used from {tp.visit}")
                    res.issues.append(Issue("INFO", sid, tp.visit, f"{label} to target lesion {lesion} from {start}.",
                                            f"{lesion} not evaluable from {tp.visit} on (Charter 7.4)."))
                    if tp.first < start:
                        res.issues.append(Issue("MEDIUM", sid, tp.visit, "Local therapy began between the scans of this "
                                                "visit.", f"{lesion} treated as not evaluable at this visit.", "", MED_DIR,
                                                "Confirm."))
        if base.tl:
            values = assess_targets(res, out, tp, base, bl_sum, nadir, ever_treated, fragments, had_cr, override)
        else:
            values, out.tl = {}, "NA"
        assess_nontargets(res, out, tp, base, had_cr)
        stray = [i for i in tp.tl if i not in base.tl and not (i[:-1] in base.tl and i[-1:].isalpha())]
        stray += [i for i in tp.ntl if i not in base.ntl]
        if stray:
            res.issues.append(Issue("MEDIUM", sid, tp.visit, f"{', '.join(stray)} reported but not at baseline.",
                                    "Not used.", "", COORDINATOR, "Check the lesion number."))
        if not out.used:
            raw = {i: r["STATUS"] for i, r in tp.nl.items()}
            out.nl = "Y" if "UNEQUIVOCAL" in raw.values() else "EQUIVOCAL" if "EQUIVOCAL" in raw.values() else "N"
            out.notes.insert(0, f"On or after the start of new systemic therapy ({res.therapy_start}); not used for any "
                             "response (Protocol 6.4)")
            continue
        now = history[tp.visit]
        present = [i for i, s in now.items() if s["status"] == "UNEQUIVOCAL"]
        unsure = [i for i, s in now.items() if s["status"] == "EQUIVOCAL"]
        backdated = [(i, now[i]["backdated"]) for i in unsure if now[i]["backdated"]]
        out.nl = "Y" if present else "EQUIVOCAL" if unsure else "N"
        for lesion, later in backdated:
            out.notes.append(f"{lesion} was equivocal here and confirmed at {later}; progression is dated to this visit")
            if not pd_seen:
                res.issues.append(Issue("INFO", sid, tp.visit, f"New lesion {lesion} was EQUIVOCAL at {tp.visit} and "
                                        f"UNEQUIVOCAL at {later}.", f"Progression dated to {tp.visit} (RECIST 1.1)."))
        if any(now[i].get("carried") for i in present):
            out.notes.append("New lesion not reported at this visit; taken as still present")
        overall = combine(out.tl, out.ntl, bool(present or backdated))
        if not irecist.done:
            out.irecist = irecist.step(tp, out, values, tp.ntl, now)
            rows_i.append((out.irecist, tp))
            if out.irecist == "iCPD":
                res.icpd_date = tp.first
                if irecist.open["tp"].visit in {v.visit for v in used if any(
                        s["backdated"] == tp.visit for s in history[v.visit].values())}:
                    res.issues.append(Issue(
                        "MEDIUM", sid, tp.visit, "The same new lesion sets the progression date (backdated from "
                        "equivocal) and, by growing, confirms it. The charter does not cover this.",
                        "Called iCPD: growth seen on two scans at least 28 days apart.",
                        "Only CONFIRMED / UNCONFIRMED would change. No effect on RECIST 1.1, IBOR or any date of "
                        "progression.", MED_DIR, "Decide whether this counts as confirmation."))
        if not pd_seen:
            out.recist = overall
            rows_r.append((overall, tp))
            if overall == "PD":
                pd_seen, res.pd_date, res.pd_visit = True, tp.first, tp.visit
                cause = [text for text, true in (("target lesions", out.tl == "PD"), ("non-target lesions", out.ntl == "PD"),
                                                 ("new lesion", bool(present or backdated))) if true]
                pd_note = f"RECIST 1.1 progression at {tp.visit} ({tp.first}): {', '.join(cause)}"
        if overall == "CR":
            had_cr = True
        elif had_cr and overall in ("PR", "SD"):
            res.issues.append(Issue("MEDIUM", sid, tp.visit, "A lymph node is back to 10 mm or more after complete response, "
                                    "without 20% and 5 mm growth.", f"Called {overall}, not PD.", "PD date may change.",
                                    MED_DIR, "Decide whether this is progression."))
        if out.total is not None:
            nadir = min(nadir, out.total)

    if irecist.open:
        res.ipd_date = irecist.open["tp"].first
        res.ipd_status = "CONFIRMED" if irecist.done else "UNCONFIRMED"

    res.bor, res.resp_date, notes, odd = best_overall(c1d1, rows_r)
    res.notes += notes + ([pd_note] if pd_note else [])
    res.ibor, res.iresp_date, inotes, iodd = best_overall(c1d1, rows_i, "i")
    if res.ibor in ("iCR", "iPR") and res.bor not in ("CR", "PR"):
        res.notes += ["iRECIST: " + n for n in inotes]
        if res.pd_date:
            res.notes.append("Progression came first, so the later shrinkage does not count under RECIST 1.1")
    if res.icpd_date:
        res.notes.append(f"iRECIST progression confirmed {res.icpd_date}")
    if odd or iodd:
        res.issues.append(Issue("HIGH", sid, "", "Two response visits are separated by a visit that was not a response "
                                "and not NE.", "Counted as confirmed: Protocol 10.4(a) says the confirming assessment need "
                                "not be the next one.", "If SD in between should block it, the response is lost.", SPONSOR,
                                "Confirm the reading of Protocol 10.4(a)."))
    if res.therapy_start and len(used) < len(post):
        left_out = [o.tp.visit for o in res.tps if not o.used]
        res.notes.append(f"New systemic therapy from {res.therapy_start}; {', '.join(left_out)} not used")
        res.issues.append(Issue("INFO", sid, ", ".join(left_out), f"Scanned after new systemic therapy began ({res.therapy_start}).",
                                "Not used for any response (Protocol 6.4)."))

    evaluability(res, post)
    if res.bor not in ("CR", "PR") and not res.pd_date and not res.therapy_start and rows_r:
        last = [(r, t) for r, t in rows_r if r != "NE"]
        if last and last[-1][0] in ("CR", "PR"):
            first = next(t for r, t in rows_r if r in ("CR", "PR"))
            due = next_visit(c1d1, rows_r[-1][1])
            res.pending = {"resp": last[-1][0], "visit": first.visit, "date": first.last,
                           "earliest": first.last + timedelta(days=CONFIRM_DAYS), "due": due}
    return res


def evaluability(res, post):
    """Response-evaluable set, P 10.2."""
    row, notes = res.subj.row, res.notes
    if not res.measurable:
        res.eval_reason = "No measurable disease at baseline by central review" if res.baseline and res.baseline.ntl \
            else "No usable baseline read"
        if res.baseline and res.baseline.ntl:
            res.issues.append(Issue("INFO", res.subj.subjid, res.baseline.visit,
                                    "No measurable disease at baseline by central review.",
                                    "Response derived and listed, but not in the response-evaluable set (Protocol 10.2)."))
    elif post:
        res.evaluable, res.eval_reason = True, "Measurable disease and a scan after baseline"
    elif parse_date(row["DEATH_DATE"]) or row["DISC_REASON"] in ("DEATH", "PROGRESSIVE DISEASE", "CLINICAL PROGRESSION"):
        res.evaluable = True
        what = f"Died {row['DEATH_DATE']}" if row["DEATH_DATE"] else f"Stopped for {row['DISC_REASON'].lower()}"
        res.eval_reason = f"{what} before the first scan after baseline; counts as a non-responder"
    elif row["TRT_STATUS"] == "ONGOING":
        res.eval_reason = "No scan after baseline yet; may become evaluable"
    else:
        res.eval_reason = f"No scan after baseline; stopped for {row['DISC_REASON'].lower() or 'reason not given'}"
    if not res.evaluable or not post:
        notes.insert(0, res.eval_reason)
    if row["DISC_REASON"] == "CLINICAL PROGRESSION":
        notes.append("Stopped for clinical progression, which is not progression under RECIST 1.1 or iRECIST")


def next_visit(c1d1, last_tp):
    """The scheduled visit after the last one attended: (label, target date)."""
    for label, day in SCHEDULE:
        if c1d1 + timedelta(days=day - WINDOW_DAYS) > last_tp.last:
            return label, c1d1 + timedelta(days=day)
    return "", None


# ---------------------------------------------------------------- checks that look for doubtful data
def lesion_series(res, lesion):
    """[(visit, mm, row)] for one target lesion, baseline onward. Absent = 0, too small = 5."""
    series = []
    for tp in ([res.baseline] if res.baseline else []) + [o.tp for o in res.tps]:
        row = tp.tl.get(lesion)
        if row:
            value = {"ABSENT": Fraction(0), "TSTM": TSTM_MM}.get(row["STATUS"], parse_mm(row["DIAM_MM"]))
            if value is not None and row["STATUS"] != "MERGED":
                series.append((tp.visit, value, row))
    return series


def ten_times_off(series):
    """
    [(index, corrected mm)] for readings that are at least 4 times too small or too large for their
    neighbours and fit them once multiplied or divided by 10. Readings with a neighbour on both sides
    are tested first; the first and last reading are tested only if none of those is in doubt.
    """
    def test(k, near, factors):
        value = series[k][1]
        if series[k][2]["STATUS"] != "MEASURED" or not value or not all(near):
            return None
        for factor in factors:
            fixed = value * factor
            off = all(value * 4 <= n if factor > 1 else value >= 4 * n for n in near)
            if off and all(Fraction(1, 2) <= fixed / n <= Fraction(8, 5) for n in near):
                return fixed
        return None

    tenth, found = Fraction(1, 10), []
    for k in range(1, len(series) - 1):
        fixed = test(k, [series[k - 1][1], series[k + 1][1]], (10, tenth))
        if fixed:
            found.append((k, fixed))
    if not found and len(series) > 1:
        for k, other in ((0, 1), (len(series) - 1, len(series) - 2)):
            factors = (10, tenth) if series[k][1] >= 100 else (10,)
            fixed = test(k, [series[other][1]], factors)
            if fixed:
                found.append((k, fixed))
    return found


def check_values(res, cutoff):
    """Missing target rows and probable decimal errors, each with a what-if run of the same program."""
    subj, sid, found = res.subj, res.subj.subjid, []
    todo = [i for i in res.issues if isinstance(i, tuple)]
    res.issues = [i for i in res.issues if not isinstance(i, tuple)]
    for _, tp, lesion, base_row in todo:
        series = [(v.visit, parse_mm(v.tl[lesion]["DIAM_MM"])) for v in subj.visits
                  if lesion in v.tl and v.tl[lesion]["STATUS"] == "MEASURED" and v.first >= res.baseline.first]
        order = [v.visit for v in subj.visits]
        before = [m for v, m in series if m is not None and order.index(v) < order.index(tp.visit)]
        after = [m for v, m in series if m is not None and order.index(v) > order.index(tp.visit)]
        near = before[-1:] + after[:1]
        guess = sum(near, Fraction(0)) / len(near) if near else None
        found.append((tp.visit, lesion, guess, base_row["READER"],
                      f"Target lesion {lesion} has no row at {tp.visit}. Charter 6.1 requires one at every visit."
                      + (f" Nearest readings: {', '.join(mm(n) for n in near)} mm." if near else ""),
                      "Treated as not evaluable. The sum was not calculated without it.",
                      f"Report {lesion} at {tp.visit}; the lesion has no entry for that visit.",
                      f"{lesion} at {tp.visit} measured about {mm(guess)} mm (average of the nearest readings)"
                      if near else ""))
    for lesion in (res.baseline.tl if res.baseline else {}):
        series = lesion_series(res, lesion)
        for k, fixed in ten_times_off(series):
            visit, _, row = series[k]
            near = [f"{mm(s[1])} mm at {s[0]}" for s in series[max(0, k - 1):k] + series[k + 1:k + 2]]
            found.append((visit, lesion, fixed, row["READER"],
                          f"{lesion} is {row['DIAM_MM']} mm at {visit}; it was {' and '.join(near)}. "
                          "It may have been entered in cm or with a misplaced decimal.",
                          "Used as it stands in the export.",
                          f"Re-read {lesion} at {visit} and confirm the diameter in mm.",
                          f"{lesion} at {visit} is really {mm(fixed)} mm"))
    for visit, lesion, guess, reader, issue, handling, action, words in found:
        effect, priority = "None on best overall response.", "MEDIUM"
        if guess is not None:
            alt = derive(subj, cutoff, {(visit, lesion): guess})
            if (alt.bor, alt.ibor, alt.pd_date) != (res.bor, res.ibor, res.pd_date):
                pairs = (("BOR", res.bor, alt.bor), ("IBOR", res.ibor, alt.ibor),
                         ("PD_DATE", res.pd_date or "blank", alt.pd_date or "blank"))
                effect = (f"If {words}: " + ", ".join(f"{n} {a} -> {b}" for n, a, b in pairs if a != b)
                          + ". Illustration only; not used.")
                priority = "HIGH"
                if (alt.bor in ("CR", "PR")) != (res.bor in ("CR", "PR")):
                    res.whatif.append((visit, lesion, words, alt.bor, issue, action))
        else:
            priority, effect = "HIGH", "Not known."
        res.issues.append(Issue(priority, sid, visit, issue, handling, effect, f"{reader} (reader)",
                                action + " Send the reader this sentence only."))
        res.notes.append(f"Data query on {lesion} at {visit}; see ISSUES")


def check_followup(res, as_of):
    """Open confirmations, overdue scans, and scans outside the visit window."""
    subj, sid, row = res.subj, res.subj.subjid, res.subj.row
    if res.pending:
        p = res.pending
        label, due = p["due"]
        window = f"{label} is due {due} (window {due - timedelta(7)} to {due + timedelta(7)})" if due else "no visit is due"
        res.issues.append(Issue("HIGH" if res.evaluable else "MEDIUM", sid, p["visit"],
                                f"{p['resp']} criteria met {p['date']} but not yet confirmed.",
                                f"BOR is {res.bor} until a scan on or after {p['earliest']} confirms it.",
                                f"BOR would become {p['resp']} if confirmed. {window}.", COORDINATOR,
                                f"Ask the site for the {label} scan on time, upload it at once, and put it first in "
                                "the read queue."))
    ended = res.pd_date and (row["TRT_STATUS"] != "ONGOING" or res.ipd_status == "CONFIRMED")
    stopped = ended or res.therapy_start or row["DEATH_DATE"] or \
        row["DISC_REASON"] in ("DEATH", "WITHDRAWAL OF CONSENT")
    last = res.tps[-1].tp if res.tps else res.baseline
    if not stopped and last:
        label, due = next_visit(subj.c1d1, last)
        if due and due + timedelta(days=WINDOW_DAYS) < as_of:
            res.issues.append(Issue("MEDIUM", sid, label, f"No {label} scan in the export; it was due {due}. Last scan "
                                    f"{last.last}. Treatment is {row['TRT_STATUS'].lower()}"
                                    + (f" ({row['DISC_REASON'].lower()})." if row["DISC_REASON"] else "."),
                                    "Derived from the scans there are.",
                                    "Protocol 8.2: imaging goes on until progression, new therapy, withdrawal or death.",
                                    COORDINATOR, "Ask the site whether the scan was done and, if so, get it uploaded."))
    late = []
    for out in res.tps:
        day = SCHEDULE_DAY.get(out.tp.visit)
        if day is not None:
            for when in sorted({out.tp.first, out.tp.last}):
                off = (when - subj.c1d1).days - day
                if abs(off) > WINDOW_DAYS:
                    late.append(f"{sid} {out.tp.visit} {when} ({off:+d} days)")
    return late


# ---------------------------------------------------------------- whole study
def run(data, cutoff, issues):
    subjects = build_subjects(data, issues)
    treated = [s for s in subjects if s.c1d1]
    latest_scan = max((t.last for s in treated for t in s.visits), default=date.today())
    as_of = cutoff or latest_scan
    results, late = [], []
    for subj in treated:
        res = derive(subj, cutoff)
        check_values(res, cutoff)
        late += check_followup(res, as_of)
        results.append(res)
        issues.extend(res.issues)
    if late:
        issues.append(Issue("INFO", "", "", "Scans outside the +/- 7 day visit window: " + "; ".join(late) + ".",
                            "Used. Actual dates decide every interval."))
    ranked = sorted((r for r in results if r.evaluable), key=lambda r: (r.subj.c1d1, r.subj.subjid))
    for number, res in enumerate(ranked, 1):
        res.order = number
    if len(ranked) > STAGE1_N and ranked[STAGE1_N - 1].subj.c1d1 == ranked[STAGE1_N].subj.c1d1:
        issues.append(Issue("HIGH", ranked[STAGE1_N].subj.subjid, "", "The 24th and 25th evaluable participants have the "
                            "same C1D1 date.", "Participant number was used to break the tie.", "Changes who is in Stage 1.",
                            SPONSOR, "Decide the order."))
    rank = {"HIGH": 0, "MEDIUM": 1, "INFO": 2}
    stage1 = {r.subj.subjid for r in ranked[:STAGE1_N]}
    issues.sort(key=lambda i: (rank[i.priority], i.subjid not in stage1, i.subjid, i.visit))
    return subjects, results, ranked


# ---------------------------------------------------------------- writing the workbook
NAVY, GREY, PALE, AMBER, GREEN = "1F3864", "D9D9D9", "EEF2F8", "FFF2CC", "E2EFDA"
THIN = Border(*[Side(style="thin", color="BFBFBF")] * 4)


def table(ws, top, headers, rows, shade=None):
    for c, name in enumerate(headers, 1):
        cell = ws.cell(top, c, name)
        cell.font, cell.fill = Font(name="Calibri", bold=True, color="FFFFFF"), PatternFill("solid", fgColor=NAVY)
        cell.alignment, cell.border = Alignment(wrap_text=True, vertical="center"), THIN
    for r, row in enumerate(rows, top + 1):
        colour = shade(row) if shade else None
        for c, value in enumerate(row, 1):
            cell = ws.cell(r, c, value if value != "" else None)
            cell.alignment, cell.border = Alignment(wrap_text=True, vertical="top"), THIN
            if isinstance(value, date):
                cell.number_format = "yyyy-mm-dd"
            if isinstance(value, (date, int)):
                cell.alignment = Alignment(horizontal="left", vertical="top")
            if colour:
                cell.fill = PatternFill("solid", fgColor=colour)
    return top + len(rows) + 1


def finish(ws, widths, header_row=None):
    """Column widths, row heights that show wrapped text, frozen header, filter and print setup."""
    for c, width in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(c)].width = width
    merged = {cell for area in ws.merged_cells.ranges for line in area.rows for cell in line}
    for r, row in enumerate(ws.iter_rows(), 1):
        if ws.row_dimensions[r].height is None:
            lines = max((-(-len(str(c.value)) * 21 // (20 * widths[c.column - 1])) for c in row if c.value is not None
                         and c.alignment.wrap_text and (r, c.column) not in merged and c.column <= len(widths)
                         and not isinstance(c.value, date)), default=1)
            ws.row_dimensions[r].height = 15 * max(1, lines) + 1
    if header_row:
        ws.freeze_panes = ws.cell(header_row + 1, 2)
        ws.auto_filter.ref = f"A{header_row}:{get_column_letter(len(widths))}{max(ws.max_row, header_row + 1)}"
        ws.print_title_rows = f"{header_row}:{header_row}"
    ws.page_setup.orientation, ws.page_setup.fitToHeight, ws.page_setup.fitToWidth = "landscape", 0, 1
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.oddFooter.center.text = "HB208-201  &A  page &P of &N"


def sentence(parts):
    return ". ".join(p[0].upper() + p[1:] if p[0].islower() and not p.startswith("i") else p for p in parts)


def write_workbook(path, subjects, results, ranked, issues, info):
    book = Workbook()
    ws = book.active
    ws.title = "TIMEPOINT"
    rows = []
    for res in results:
        for out in res.tps:
            rows.append([res.subj.subjid, out.tp.visit, out.tp.first, out.tp.last,
                         None if out.total is None else float(out.total), out.pct_bl, out.pct_nadir,
                         out.tl, out.ntl, out.nl, out.recist, out.irecist, sentence(out.notes)])
    table(ws, 1, ["SUBJID", "VISIT", "FIRST_SCAN_DATE", "LAST_SCAN_DATE", "SUM_MM", "PCT_FROM_BASELINE", "PCT_FROM_NADIR",
                  "TL_RESP", "NTL_RESP", "NEW_LESION", "RECIST_RESP", "IRECIST_RESP", "NOTE"], rows)
    for r in range(2, ws.max_row + 1):
        ws.cell(r, 5).number_format = "0.0"
        ws.cell(r, 6).number_format = ws.cell(r, 7).number_format = "0.0"
    finish(ws, [10, 8, 18, 18, 10, 21, 18, 10, 17, 14, 17, 19, 85], 1)

    ws = book.create_sheet("SUBJECT")
    rows = [[r.subj.subjid, r.subj.c1d1, "Y" if r.evaluable else "N", r.order, r.bor, r.resp_date, r.pd_date, r.ibor,
             r.iresp_date, r.ipd_date, r.ipd_status, sentence(r.notes)] for r in results]
    table(ws, 1, ["SUBJID", "C1D1_DATE", "EVALUABLE", "EVAL_ORDER", "BOR", "RESPONSE_DATE", "PD_DATE", "IBOR",
                  "IRESPONSE_DATE", "IPD_DATE", "IPD_STATUS", "NOTE"], rows)
    finish(ws, [10, 13, 13, 14, 17, 17, 12, 19, 18, 12, 15, 95], 1)

    write_stage1(book.create_sheet("STAGE1"), subjects, results, ranked, info)

    ws = book.create_sheet("ISSUES")
    ws["A1"] = "Items in the export that need a person to look at them"
    ws["A1"].font = Font(name="Calibri", bold=True, size=14, color=NAVY)
    ws["A2"] = ("HIGH = could change a result.  MEDIUM = needs an answer, not expected to change a best response.  "
                "INFO = handled by a written rule; listed so it can be checked.  Readers are blinded (Charter 4): send them "
                "only the request in ACTION, never this sheet.")
    ws.merge_cells("A2:I2")
    ws["A2"].alignment = Alignment(wrap_text=True, vertical="top")
    ws.row_dimensions[2].height = 32
    rows = [[n, i.priority, i.subjid or "All", i.visit, i.issue, i.handling, i.effect, i.who, i.action]
            for n, i in enumerate(issues, 1)]
    table(ws, 4, ["NO", "PRIORITY", "SUBJID", "VISIT", "WHAT WAS FOUND", "WHAT THE PROGRAM DID", "EFFECT ON RESULTS", "WHO",
                  "ACTION"], rows, lambda r: AMBER if r[1] == "HIGH" else None)
    finish(ws, [6, 11, 10, 12, 52, 44, 50, 22, 46], 4)
    try:
        book.save(path)
    except PermissionError as err:
        raise InputError(f"{path} could not be written. Is it open in Excel?") from err


def outcome_after_pd(res):
    """One line on what iRECIST shows after RECIST 1.1 progression, or '' if no later usable scan."""
    later = [o for o in res.tps if o.used and res.pd_date and o.tp.first > res.pd_date]
    if not later:
        return ""
    if res.ibor in ("iCR", "iPR"):
        return f"Later shrank: {res.ibor} from {res.iresp_date}"
    if res.ipd_status == "CONFIRMED":
        return f"Progression confirmed {res.icpd_date}"
    if res.ipd_status == "UNCONFIRMED":
        return "Still iUPD: not confirmed, not reversed"
    return "Progression not borne out; now " + later[-1].irecist


def write_stage1(ws, subjects, results, ranked, info):
    first = ranked[:STAGE1_N]
    responders = [r for r in first if r.responder]
    count, size = len(responders), len(first)
    open_items = []
    for res in first:
        for visit, lesion, words, alt, issue, action in res.whatif:
            move = "+1" if alt in ("CR", "PR") else "-1"
            open_items.append([res.order, res.subj.subjid, f"{issue}", f"If {words}, BOR becomes {alt} ({move})", action])
        if res.pending:
            p = res.pending
            label, due = p["due"]
            open_items.append([res.order, res.subj.subjid, f"{p['resp']} at {p['visit']} ({p['date']}) has no confirming scan yet",
                               f"If confirmed on or after {p['earliest']}, BOR becomes {p['resp']} (+1)",
                               f"{label} scan due {due}, window {due - timedelta(7)} to {due + timedelta(7)}" if due else ""])
    waiting = [r for r in results if not r.evaluable and "may become evaluable" in r.eval_reason
               and (size < STAGE1_N or r.subj.c1d1 < first[-1].subj.c1d1)]

    def heading(row, text, size=12):
        ws.cell(row, 1, text).font = Font(name="Calibri", bold=True, size=size, color=NAVY)
        return row + 1

    def line(row, label, value, bold=False, fill=None):
        ws.cell(row, 1, label).font = Font(name="Calibri", bold=True)
        ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=3)
        ws.merge_cells(start_row=row, start_column=4, end_row=row, end_column=9)
        cell = ws.cell(row, 4, value)
        cell.font, cell.alignment = Font(name="Calibri", bold=bold), Alignment(wrap_text=True, vertical="top", horizontal="left")
        ws.cell(row, 1).alignment = Alignment(wrap_text=True, vertical="top")
        if fill:
            cell.fill = PatternFill("solid", fgColor=fill)
        ws.row_dimensions[row].height = 15 * (1 + len(str(value)) // 115)
        return row + 1

    row = heading(1, "Stage 1 result, HB208-201 (Protocol Section 3.2)", 14)
    row = line(row, "Data cutoff", info["cutoff"])
    row = line(row, "Confirmed CR or PR, RECIST 1.1, central", f"{count} of {size}", True, GREEN)
    row = line(row, "Responders", ", ".join(f"{r.subj.subjid} ({r.bor})" for r in responders) or "None")
    if size < STAGE1_N:
        position = f"Stage 1 is not complete: {size} of {STAGE1_N} evaluable participants so far."
    elif count >= STAGE1_GO:
        position = f"{STAGE1_GO} or more: the protocol says the study continues to full enrollment."
    else:
        position = (f"{STAGE1_GO - 1} or fewer: the protocol says the Safety and Efficacy Review Committee is asked to "
                    "recommend stopping for futility.")
    row = line(row, "Protocol rule", position, True)
    if size == STAGE1_N:
        last = first[-1]
        seen = len(last.tps)
        ready = seen >= 2 or last.subj.row["TRT_STATUS"] == "DISCONTINUED"
        row = line(row, "Is the committee meeting due?", f"{'Yes' if ready else 'Not yet'}. The 24th participant "
                   f"({last.subj.subjid}) has {seen} visits with imaging after baseline; two are needed, or discontinuation.")
    ups = len({i[1] for i in open_items if "(+1)" in i[3]})
    downs = len({i[1] for i in open_items if "(-1)" in i[3]})
    row = line(row, "Is the number settled?", "Yes, no open item could change it." if not open_items and not waiting else
               f"No. {ups} participant(s) could still be added and {downs} removed; see 'Open items' below. "
               f"Possible range {count - downs} to {count + ups}.", bool(open_items), AMBER if open_items else None)
    if waiting:
        row = line(row, "Not yet evaluable", ", ".join(r.subj.subjid for r in waiting) + " started early enough to enter the 24 "
                   "once scanned. The list below may change.")

    row = heading(row + 1, "Open items that could change the Stage 1 number")
    if open_items:
        row = table(ws, row, ["EVAL_ORDER", "SUBJID", "WHAT IS OPEN", "WHAT IT COULD DO", "NEXT STEP"], open_items, lambda r: AMBER)
        for r in range(row - len(open_items) - 1, row):
            for start, end, source in ((8, 9, 5), (6, 7, 4), (3, 5, 3)):
                cell = ws.cell(r, source)
                value, font, fill = cell.value, copy(cell.font), copy(cell.fill)
                target = ws.cell(r, start)
                target.value, target.font, target.fill = value, font, fill
                target.alignment = Alignment(wrap_text=True, vertical="top")
                ws.merge_cells(start_row=r, start_column=start, end_row=r, end_column=end)
            ws.row_dimensions[r].height = 18 if r == row - len(open_items) - 1 else 50
    else:
        ws.cell(row, 1, "None")
        row += 1

    row = heading(row + 1, f"The first {size} response-evaluable participants, in C1D1 order")
    body = [[r.order, r.subj.subjid, r.subj.c1d1, "YES" if r.responder else "no", r.bor, r.resp_date, r.subj.site_bor,
             r.ibor, sentence(r.notes)] for r in first]
    row = table(ws, row, ["EVAL_ORDER", "SUBJID", "C1D1_DATE", "COUNTED AS RESPONDER", "BOR", "RESPONSE_DATE", "SITE BEST RESPONSE",
                          "IBOR", "NOTE"], body, lambda r: GREEN if r[3] == "YES" else None)

    site = [s for s in subjects if s.site_bor in ("CR", "PR")]
    by_id = {r.subj.subjid: r for r in results}
    body, tally = [], {}
    for subj in site:
        res = by_id.get(subj.subjid)
        if not res:
            outcome, group = "Not treated", "not treated"
        elif res.responder:
            group = "counted" if res.order <= STAGE1_N else "after"
            outcome = "Agree; counted in Stage 1" if group == "counted" else f"Agree, but number {res.order} in order: not in Stage 1"
        elif res.bor in ("CR", "PR"):
            outcome, group = f"Central {res.bor} too, but not response-evaluable", "not evaluable"
        else:
            inside = res.order and res.order <= STAGE1_N
            outcome = "Differ" if inside else "Differ; also not in Stage 1"
            group = "differ" if inside else "differ, outside"
        tally[group] = tally.get(group, 0) + 1
        body.append([res.order if res else None, subj.subjid, res.subj.c1d1 if res else None, outcome, res.bor if res else "",
                     res.resp_date if res else None, f"{subj.site_bor} {subj.site_date}".strip(), res.ibor if res else "",
                     sentence(res.notes) if res else ""])
    row = heading(row + 1, f"The {len(site)} participants the sites report as CR or PR, against central review")
    words = {"counted": "in Stage 1 and confirmed centrally", "differ": "in Stage 1 but not a confirmed response centrally",
             "after": "confirmed centrally but after the 24th", "differ, outside": "not confirmed centrally and after the 24th",
             "not evaluable": "not response-evaluable", "not treated": "not treated"}
    ws.cell(row, 1, "; ".join(f"{tally[k]} {words[k]}" for k in words if k in tally) + ".")
    row = table(ws, row + 1, ["EVAL_ORDER", "SUBJID", "C1D1_DATE", "CENTRAL REVIEW", "BOR", "RESPONSE_DATE", "SITE BEST RESPONSE",
                              "IBOR", "NOTE"], body, lambda r: GREEN if "counted" in r[3] else None)

    row = heading(row + 1, "Treated participants outside the Stage 1 set")
    rest = [r for r in results if not r.evaluable] + ranked[STAGE1_N:]
    body = [[r.order, r.subj.subjid, r.subj.c1d1, "YES" if r.responder else "no", r.bor, r.resp_date, r.subj.site_bor, r.ibor,
             r.eval_reason if not r.evaluable else "Evaluable, after the 24th"] for r in rest]
    row = table(ws, row, ["EVAL_ORDER", "SUBJID", "C1D1_DATE", "CONFIRMED AND EVALUABLE", "BOR", "RESPONSE_DATE", "SITE BEST RESPONSE",
                          "IBOR", "WHY OUTSIDE"], body)

    row = heading(row + 1, "iRECIST (exploratory, Protocol 10.5; not used for the Stage 1 decision)")
    icount = [r for r in first if r.iresponder]
    added = [r.subj.subjid for r in icount if not r.responder]
    row = line(row, "Confirmed iCR or iPR, same participants", f"{len(icount)} of {size}" + (f"; differs from RECIST 1.1 in "
               f"{', '.join(added)}" if added else ""))
    after = [(r, outcome_after_pd(r)) for r in results if outcome_after_pd(r)]
    row = line(row, "Scanned again after RECIST 1.1 progression", f"{len(after)} participants")
    row = table(ws, row, ["EVAL_ORDER", "SUBJID", "C1D1_DATE", "RECIST PD_DATE", "BOR", "IPD_DATE", "IPD_STATUS", "IBOR",
                          "WHAT HAPPENED NEXT"],
                [[r.order, r.subj.subjid, r.subj.c1d1, r.pd_date, r.bor, r.ipd_date, r.ipd_status, r.ibor, text]
                 for r, text in after])

    row = heading(row + 1, "Run record")
    row = line(row, "Program", f"{Path(__file__).name} version {VERSION}, SHA-256 {info['program']}")
    row = line(row, "Input folder", info["folder"])
    for name, rows_in, digest in info["hashes"]:
        row = line(row, name, f"{rows_in} rows, SHA-256 starts {digest}")
    finish(ws, [14, 12, 15, 24, 17, 17, 18, 19, 92])


# ---------------------------------------------------------------- command line
def main(argv=None):
    parser = argparse.ArgumentParser(description="RECIST 1.1 and iRECIST responses for HB208-201.")
    parser.add_argument("input_folder", type=Path, help="folder holding the CSV export")
    parser.add_argument("output_file", type=Path, help="results workbook to write (.xlsx)")
    parser.add_argument("--cutoff", help="data cutoff YYYY-MM-DD; only if the folder does not state it")
    args = parser.parse_args(argv)
    try:
        if args.output_file.suffix.lower() != ".xlsx":
            raise InputError("The output file name must end in .xlsx")
        given = parse_date(args.cutoff) if args.cutoff else None
        if args.cutoff and not given:
            raise InputError("--cutoff must look like 2026-08-31")
        data, hashes = read_export(args.input_folder)
        issues = []
        cutoff, source = find_cutoff(args.input_folder, data, given, issues)
        subjects, results, ranked = run(data, cutoff, issues)
        info = {"cutoff": f"{cutoff} ({source})" if cutoff else source, "hashes": hashes,
                "folder": args.input_folder.resolve().name,
                "program": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()[:16]}
        args.output_file.parent.mkdir(parents=True, exist_ok=True)
        write_workbook(args.output_file, subjects, results, ranked, issues, info)
    except InputError as err:
        print(f"STOPPED: {err}", file=sys.stderr)
        return 2
    first = ranked[:STAGE1_N]
    print(f"Cutoff            {info['cutoff']}")
    print(f"Treated           {len(results)}   Response-evaluable {len(ranked)}")
    print(f"Stage 1           {sum(r.responder for r in first)} confirmed responses in {len(first)} participants")
    print(f"Issues            {sum(i.priority == 'HIGH' for i in issues)} HIGH, "
          f"{sum(i.priority == 'MEDIUM' for i in issues)} MEDIUM, {sum(i.priority == 'INFO' for i in issues)} INFO")
    print(f"Written           {args.output_file}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
