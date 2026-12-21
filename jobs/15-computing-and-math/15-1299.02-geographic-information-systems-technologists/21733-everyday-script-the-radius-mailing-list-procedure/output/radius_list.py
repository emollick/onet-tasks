"""
radius_list.py - builds the radius package for one job in the order log.

    python radius_list.py 26-141

It reads the job's line in the order log, follows Lorraine's procedure
(radius_procedure.docx, revised September 14, 2026) and writes a folder named
for the job number:

    26-141/26-141_labels.xlsx       Labels, Parcels, Check and Counts sheets
    26-141/26-141_radius.geojson    the radius outline at the final distance
    26-141/26-141_parcels.geojson   the picked parcels

Section numbers in the comments below are the sections of the procedure.
Needs Python 3.12 with pandas, openpyxl and shapely.
"""

# ======================================================================
#  FILE NAMES - change these when there is a new extract or a new log.
#  Keep the quote marks. The files sit in the same folder as this script.
#  If one lives somewhere else, give the whole path with forward slashes,
#  like "S:/Orders/order_log_2026.xlsx".
# ======================================================================

PARCEL_FILE = "parcels_extract_2230.geojson"
ROLL_FILE = "roll_extract_2026-27.csv"
ORDER_LOG = "order_log_2026.xlsx"

# ======================================================================
#  Nothing below this line changes from job to job.
# ======================================================================

import json
import math
import os
import re
import shutil
import sys
import traceback
import warnings
from datetime import date, datetime
from pathlib import Path

try:
    import pandas as pd
    import shapely
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from shapely.geometry import Polygon, mapping, shape
    from shapely.ops import unary_union
except ImportError as err:
    sys.exit(f"STOPPED: Python on this PC is missing a piece the script needs ({err.name}). "
             f"Nothing was saved.")

HERE = Path(__file__).resolve().parent

# Section 2: the linework is good to about a foot, so two lots share a lot
# line when their lines run within LINE_TOLERANCE_FT of each other for at least
# MIN_SHARED_LINE_FT. A corner-to-corner touch only comes out at 3 to 4 ft.
LINE_TOLERANCE_FT = 1.5
MIN_SHARED_LINE_FT = 6.0

# The roll gives a situs city and ZIP but no state.
SITUS_STATE = "CA"

LABEL_COLUMNS = ["LABEL_NO", "TYPE", "NAME", "CARE_OF", "ADDRESS", "CITY", "STATE", "ZIP", "APNS"]
PARCEL_COLUMNS = ["APN", "OWNER_NAME", "SITUS_ADDR", "DIST_FT"]
CHECK_COLUMNS = ["APN", "REASON", "UNITS"]
COUNT_COLUMNS = ["ITEM", "VALUE"]

LOG_COLUMNS = ["JOB_NO", "AGENCY", "CASE_NO", "SUBJECT_APNS", "MEASURE_FROM", "DIST_FT",
               "MIN_OWNERS", "STEP_FT", "MAX_FT", "OCCUPANTS", "APPLICANT", "APP_ATTN",
               "APP_ADDR", "APP_CITY", "APP_ST", "APP_ZIP", "STATUS"]
ROLL_COLUMNS = ["APN", "SEQ", "OWNER_NAME", "CARE_OF", "MAIL_ADDR", "MAIL_CITY", "MAIL_ST",
                "MAIL_ZIP", "SITUS_NO", "SITUS_STREET", "SITUS_UNIT", "SITUS_CITY",
                "SITUS_ZIP", "UNITS"]


class Stop(Exception):
    """A problem the person running the script should read as a plain sentence."""


# ---------------------------------------------------------------- small helpers

def clean(value):
    """Any cell as text, with blanks as '' and 92504.0 as '92504'."""
    if value is None or (not isinstance(value, str) and pd.isna(value)):
        return ""
    if isinstance(value, float) and value.is_integer():
        value = int(value)
    return str(value).strip()


def compare_key(text):
    """Section 4: ignore capitals, commas, periods and extra spaces."""
    return " ".join(re.sub(r"[.,]", " ", text).upper().split())


def address_key(street, city, state, zip_code):
    """An address ready to compare, on the first five digits of the ZIP."""
    return (compare_key(street), compare_key(city), compare_key(state), zip_code.strip()[:5])


def dashed(apn):
    return f"{apn[:3]}-{apn[3:6]}-{apn[6:]}"


def dashed_list(apns):
    return "; ".join(dashed(a) for a in apns)


def whole_number(value, what, job_no, blank_ok=False):
    text = clean(value)
    if not text and blank_ok:
        return None
    try:
        number = float(text.replace(",", ""))
    except ValueError:
        number = 0
    if not 0 < number < 1_000_000:
        raise Stop(f"The order log does not have a usable {what} for job {job_no} "
                   f"(it says '{text or 'nothing'}').")
    return int(number) if number == int(number) else number


# ---------------------------------------------------------------- reading the files

def find_file(name, setting):
    path = HERE / name
    if not path.is_file():
        raise Stop(f"I cannot find the file {path.name}. It should be in {path.parent}. If it has "
                   f"a new name, change the {setting} line at the top of radius_list.py.")
    return path


def read_order(job_no):
    """Section 1: the job's line in the order log."""
    path = find_file(ORDER_LOG, "ORDER_LOG")
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        log = pd.read_excel(path, dtype=object)
    log.columns = [clean(c).upper() for c in log.columns]
    missing = [c for c in LOG_COLUMNS if c not in log.columns]
    if missing:
        raise Stop(f"The order log {ORDER_LOG} has no column called {', '.join(missing)}.")

    rows = log[log["JOB_NO"].map(clean).str.upper() == job_no.upper()]
    if rows.empty:
        raise Stop(f"Job {job_no} is not in the order log ({ORDER_LOG}). Check the number, and "
                   f"check that the log was saved after the job was added.")
    if len(rows) > 1:
        raise Stop(f"Job {job_no} is in the order log {len(rows)} times. Leave one line for it, "
                   f"save the log, and run it again.")
    row = rows.iloc[0]

    order = {c: clean(row[c]) for c in LOG_COLUMNS}

    subjects = []
    for part in re.split(r"[,;/&\n]+|\bAND\b|\s{1,}(?=\d{3}-?\d{3}-?\d{3})", order["SUBJECT_APNS"].upper()):
        digits = re.sub(r"[\s-]", "", part)
        if not digits:
            continue
        if not re.fullmatch(r"\d{9}", digits):
            raise Stop(f"The order log has '{part.strip()}' as a subject APN for job {job_no}. "
                       f"An APN is nine digits, like 244-190-001.")
        if digits not in subjects:
            subjects.append(digits)
    if not subjects:
        raise Stop(f"The order log has no subject APN for job {job_no}.")
    order["SUBJECTS"] = sorted(subjects)

    order["MEASURE_FROM"] = order["MEASURE_FROM"].upper()
    if order["MEASURE_FROM"] not in ("SUBJECT", "CONTIGUOUS"):
        raise Stop(f"MEASURE_FROM in the order log for job {job_no} has to be SUBJECT or "
                   f"CONTIGUOUS (it says '{order['MEASURE_FROM'] or 'nothing'}').")

    order["OCCUPANTS"] = order["OCCUPANTS"].upper()
    if order["OCCUPANTS"] not in ("Y", "N"):
        raise Stop(f"OCCUPANTS in the order log for job {job_no} has to be Y or N "
                   f"(it says '{order['OCCUPANTS'] or 'nothing'}').")

    for c in ("APPLICANT", "APP_ADDR", "APP_CITY", "APP_ST", "APP_ZIP"):
        if not order[c]:
            raise Stop(f"The order log has no {c} for job {job_no}, so I cannot make the "
                       f"applicant label.")

    order["DIST_FT"] = whole_number(order["DIST_FT"], "distance (DIST_FT)", job_no)
    order["MIN_OWNERS"] = (None if order["MIN_OWNERS"] in ("", "0") else
                           whole_number(order["MIN_OWNERS"], "minimum (MIN_OWNERS)", job_no))
    if order["MIN_OWNERS"]:
        order["STEP_FT"] = whole_number(order["STEP_FT"], "step (STEP_FT)", job_no)
        order["MAX_FT"] = whole_number(order["MAX_FT"], "maximum distance (MAX_FT)", job_no)
        if order["MAX_FT"] < order["DIST_FT"]:
            raise Stop(f"The order log has a maximum distance for job {job_no} that is less than "
                       f"the distance ordered.")
    return order


def read_parcels():
    """
    The county layer as {apn: shape}, plus the area the extract covers.
    Pieces with no APN are street (section 3). Pieces with the same APN are
    put together, so a parcel cut by the canal counts once.
    """
    path = find_file(PARCEL_FILE, "PARCEL_FILE")
    try:
        layer = json.loads(path.read_text(encoding="utf-8-sig"))
        features = layer["features"]
        fields = features[0]["properties"]
    except (ValueError, KeyError, IndexError, TypeError):
        raise Stop(f"{PARCEL_FILE} does not read as a GeoJSON map file. The download may be cut "
                   f"short, or the wrong file is named at the top of radius_list.py.")
    crs = str((layer.get("crs") or {}).get("properties", {}).get("name", ""))
    if not crs.endswith("2230"):
        raise Stop(f"{PARCEL_FILE} is not marked as State Plane Zone 6 feet (EPSG:2230), so the "
                   f"distances would be wrong. Ask for the extract again in EPSG:2230.")
    if "APN" not in fields:
        raise Stop(f"{PARCEL_FILE} has no APN field.")

    pieces, everything = {}, []
    for feature in features:
        if not feature.get("geometry"):
            continue
        geom = shape(feature["geometry"])
        if not geom.is_valid:
            geom = shapely.make_valid(geom)
        everything.append(geom)
        apn = feature["properties"].get("APN")
        apn = f"{apn:09d}" if isinstance(apn, int) else re.sub(r"[\s-]", "", clean(apn))
        if apn:
            pieces.setdefault(apn, []).append(geom)
    parcels = {a: g[0] if len(g) == 1 else unary_union(g) for a, g in pieces.items()}

    # The footprint of the extract, with the small gaps inside it filled in.
    footprint = unary_union([g.buffer(LINE_TOLERANCE_FT) for g in everything])
    footprint = unary_union([Polygon(p.exterior) for p in getattr(footprint, "geoms", [footprint])])
    return parcels, footprint


def read_roll():
    """The roll as {apn: [owner lines in SEQ order]}."""
    path = find_file(ROLL_FILE, "ROLL_FILE")
    options = dict(dtype=str, keep_default_na=False)
    try:
        try:
            roll = pd.read_csv(path, encoding="utf-8-sig", **options)
        except UnicodeDecodeError:
            roll = pd.read_csv(path, encoding="cp1252", **options)
    except (pd.errors.ParserError, pd.errors.EmptyDataError):
        raise Stop(f"{ROLL_FILE} does not read as a CSV file.")
    missing = [c for c in ROLL_COLUMNS if c not in roll.columns]
    if missing:
        raise Stop(f"{ROLL_FILE} has no column called {', '.join(missing)}. Either it is the "
                   f"wrong file or the county changed its layout.")

    lines = {}
    for record in roll[ROLL_COLUMNS].to_dict("records"):
        line = {k: v.strip() for k, v in record.items()}
        line["NAME_KEY"] = compare_key(line["OWNER_NAME"])
        line["MAIL_KEY"] = address_key(line["MAIL_ADDR"], line["MAIL_CITY"],
                                       line["MAIL_ST"], line["MAIL_ZIP"])
        # A street with neither a city nor a ZIP is not an address we can mail to.
        line["HAS_ADDRESS"] = bool(line["MAIL_ADDR"] and (line["MAIL_CITY"] or line["MAIL_ZIP"]))
        line["MAILABLE"] = bool(line["NAME_KEY"]) and line["HAS_ADDRESS"]
        lines.setdefault(re.sub(r"[\s-]", "", line["APN"]), []).append(line)
    for owners in lines.values():
        owners.sort(key=lambda x: int(x["SEQ"]) if x["SEQ"].isdigit() else 999)
    return lines


def situs(owner_lines):
    """Section 5: number, street, and UNIT plus the unit number. '' if no number."""
    for line in owner_lines:
        if line["SITUS_NO"] and line["SITUS_NO"] != "0":
            text = f"{line['SITUS_NO']} {line['SITUS_STREET']}"
            if line["SITUS_UNIT"]:
                text += f" UNIT {line['SITUS_UNIT']}"
            return " ".join(text.split()), line["SITUS_CITY"], line["SITUS_ZIP"]
    return "", "", ""


def units(owner_lines):
    counts = [int(float(x["UNITS"])) for x in owner_lines if re.fullmatch(r"\d+(\.0*)?", x["UNITS"])]
    return max(counts) if counts else None


# ---------------------------------------------------------------- sections 2 and 3

def shares_lot_line(a, b):
    if a.distance(b) > LINE_TOLERANCE_FT:
        return False
    return max(a.boundary.intersection(b.buffer(LINE_TOLERANCE_FT)).length,
               b.boundary.intersection(a.buffer(LINE_TOLERANCE_FT)).length) >= MIN_SHARED_LINE_FT


def find_contiguous(subjects, parcels, roll):
    """Section 2: same-owner parcels joined to the subject by lot lines."""
    names = {x["NAME_KEY"] for a in subjects for x in roll.get(a, [])} - {""}
    if not names:
        raise Stop(f"This job is measured from the contiguous property, but {dashed_list(subjects)} "
                   f"has no owner name in {ROLL_FILE}, so I cannot tell what else the owner has "
                   f"next to it.")
    candidates = sorted(a for a in parcels if a not in subjects
                        and any(x["NAME_KEY"] in names for x in roll.get(a, [])))
    found, to_check = [], list(subjects)
    while to_check:
        current = to_check.pop()
        for apn in [c for c in candidates if shares_lot_line(parcels[current], parcels[c])]:
            candidates.remove(apn)
            found.append(apn)
            to_check.append(apn)
    return sorted(found)


def count_owners(picked, roll):
    """Section 3: the different owner names we can mail to."""
    return len({x["NAME_KEY"] for a in picked for x in roll.get(a, []) if x["MAILABLE"]})


def pick_parcels(order, distances, roll):
    """Section 3: go out by the step until the minimum is met or the maximum is reached."""
    def within(limit):
        return sorted(a for a, d in distances.items() if d < limit)

    limit = order["DIST_FT"]
    picked = within(limit)
    tries = [(limit, count_owners(picked, roll))]
    if order["MIN_OWNERS"]:
        while tries[-1][1] < order["MIN_OWNERS"] and limit < order["MAX_FT"]:
            limit = min(limit + order["STEP_FT"], order["MAX_FT"])
            picked = within(limit)
            tries.append((limit, count_owners(picked, roll)))
    return picked, limit, tries


# ---------------------------------------------------------------- sections 4, 5 and 6

def make_owner_labels(picked, roll):
    """One label per owner per mailing address, worded as on the lowest APN."""
    labels, owner_apns = {}, {}
    for apn in picked:                                  # picked is in APN order
        for line in roll.get(apn, []):
            if not line["MAILABLE"]:
                continue
            apns = owner_apns.setdefault(line["NAME_KEY"], [])
            if apn not in apns:
                apns.append(apn)
            labels.setdefault((line["NAME_KEY"], line["MAIL_KEY"]), {
                "TYPE": "OWNER", "NAME": line["OWNER_NAME"], "CARE_OF": line["CARE_OF"],
                "ADDRESS": line["MAIL_ADDR"], "CITY": line["MAIL_CITY"], "STATE": line["MAIL_ST"],
                "ZIP": line["MAIL_ZIP"], "APNS": apns})
    # An owner with two mailing addresses has the same APNs on both labels, so
    # both sort by the owner's lowest APN. Ties stay in roll order.
    return sorted(labels.values(), key=lambda x: x["APNS"][0])


def make_occupant_labels(picked, roll):
    """One CURRENT OCCUPANT label per situs address where no owner gets mail."""
    labels = {}
    for apn in picked:
        owners = roll.get(apn, [])
        street, city, zip_code = situs(owners)
        if not street:
            continue
        key = address_key(street, city, SITUS_STATE, zip_code)
        if any(x["HAS_ADDRESS"] and x["MAIL_KEY"] == key for x in owners):
            continue
        label = labels.setdefault(key, {
            "TYPE": "OCCUPANT", "NAME": "CURRENT OCCUPANT", "CARE_OF": "", "ADDRESS": street,
            "CITY": city, "STATE": SITUS_STATE, "ZIP": zip_code, "APNS": []})
        label["APNS"].append(apn)
    return list(labels.values())


def make_check_rows(picked, roll, occupants):
    rows = []
    for apn in picked:
        owners = roll.get(apn)
        if not owners:
            rows.append((apn, "NOT ON ROLL", None))
            continue
        count = units(owners)
        if any(not x["NAME_KEY"] for x in owners):
            rows.append((apn, "NO OWNER NAME", count))
        if any(not x["HAS_ADDRESS"] for x in owners):
            rows.append((apn, "NO MAILING ADDRESS", count))
        if occupants and count and count > 1:
            rows.append((apn, "MULTI-UNIT", count))
    return rows


# ---------------------------------------------------------------- section 7: the job folder

def add_sheet(book, title, columns, rows, widths, left_align=None):
    sheet = book.create_sheet(title)
    sheet.append(columns)
    for row in rows:
        sheet.append([None if v == "" else v for v in row])
    for cell in sheet[1]:
        cell.font = Font(name="Arial", size=10, bold=True)
        cell.fill = PatternFill("solid", fgColor="D9E2D0")
        cell.alignment = Alignment(horizontal="center")
    for row in sheet.iter_rows(min_row=2):
        for cell in row:
            cell.font = Font(name="Arial", size=10)
            if isinstance(cell.value, str):
                cell.data_type = "s"                    # never let a name turn into a formula
            if cell.column == left_align:
                cell.alignment = Alignment(horizontal="left")
    for letter, width in zip("ABCDEFGHI", widths):
        sheet.column_dimensions[letter].width = width
    sheet.freeze_panes = "A2"
    sheet.page_setup.orientation = "landscape"
    sheet.page_setup.fitToWidth, sheet.page_setup.fitToHeight = 1, 0
    sheet.sheet_properties.pageSetUpPr.fitToPage = True
    sheet.print_title_rows = "1:1"


def write_workbook(path, labels, parcel_rows, check_rows, count_rows):
    book = Workbook()
    book.remove(book.active)
    book.properties.creator = ""
    add_sheet(book, "Labels", LABEL_COLUMNS,
              [[n, x["TYPE"], x["NAME"], x["CARE_OF"], x["ADDRESS"], x["CITY"], x["STATE"],
                x["ZIP"], dashed_list(x["APNS"])] for n, x in enumerate(labels, 1)],
              [10, 12, 40, 34, 36, 17, 7, 12, 30])
    add_sheet(book, "Parcels", PARCEL_COLUMNS, parcel_rows, [14, 52, 34, 9])
    add_sheet(book, "Check", CHECK_COLUMNS,
              [[dashed(a), reason, n] for a, reason, n in check_rows], [14, 24, 8])
    add_sheet(book, "Counts", COUNT_COLUMNS, count_rows, [22, 34], left_align=2)
    book.save(path)


def write_geojson(path, name, features):
    layer = {"type": "FeatureCollection", "name": name,
             "crs": {"type": "name", "properties": {"name": "urn:ogc:def:crs:EPSG::2230"}},
             "features": [{"type": "Feature", "properties": props,
                           "geometry": mapping(shapely.set_precision(geom, 0.01, mode="pointwise"))}
                          for props, geom in features]}
    path.write_text(json.dumps(layer), encoding="utf-8")


def save_job_folder(job_no, write_files):
    """
    Write to a temporary folder first, so a half-finished job folder is never
    left behind. A job folder that is already there is renamed, not replaced.
    """
    final = HERE / job_no
    working = HERE / f"{job_no}_working"
    kept = None
    try:
        if working.exists():
            shutil.rmtree(working)
        working.mkdir()
        write_files(working)
        if final.exists():
            kept = HERE / f"{job_no}_before_{datetime.now():%Y%m%d_%H%M%S}"
            os.rename(final, kept)
        os.rename(working, final)
    except PermissionError:
        if kept and kept.exists() and not final.exists():
            os.rename(kept, final)
        shutil.rmtree(working, ignore_errors=True)
        raise Stop(f"Windows would not let me write the {job_no} folder. Close any file from that "
                   f"folder that is open in Excel or QGIS, close the folder window, and run it again.")
    return final, kept


# ---------------------------------------------------------------- putting it together

def run(job_no):
    notes = []
    order = read_order(job_no)
    job_no = order["JOB_NO"]
    if order["STATUS"].upper() in ("CANCELLED", "CANCELED", "ON HOLD"):
        notes.append(f"The order log shows this job as {order['STATUS']}.")

    parcels, footprint = read_parcels()
    roll = read_roll()

    subjects = order["SUBJECTS"]
    absent = [a for a in subjects if a not in parcels]
    if absent:
        what, verb = ("APN", "is") if len(absent) == 1 else ("APNs", "are")
        raise Stop(f"{what} {dashed_list(absent)} on job {job_no} {verb} not in the parcel extract "
                   f"({PARCEL_FILE}). Check the order. If it is right, we need an extract that "
                   f"covers that area.")

    # Section 2: what we measure from
    contiguous = []
    if order["MEASURE_FROM"] == "CONTIGUOUS":
        contiguous = find_contiguous(subjects, parcels, roll)
    start = unary_union([parcels[a] for a in subjects + contiguous])

    # Section 3: distance from the outside lot lines, then the pick
    distances = {a: start.distance(g) for a, g in parcels.items()}
    picked, final_ft, tries = pick_parcels(order, distances, roll)
    feet = {a: math.floor(distances[a] + 0.5) for a in picked}
    radius = start.buffer(final_ft, quad_segs=64)

    off_edge = radius.difference(footprint).area > 100
    if off_edge:
        notes.append(f"The {final_ft} ft radius runs past the edge of {PARCEL_FILE}. Parcels out "
                     f"there are missing from this job. Get a bigger extract and run it again.")

    # Sections 4, 5 and 6
    occupants = order["OCCUPANTS"] == "Y"
    owner_labels = make_owner_labels(picked, roll)
    occupant_labels = make_occupant_labels(picked, roll) if occupants else []
    applicant = {"TYPE": "APPLICANT", "NAME": order["APPLICANT"], "CARE_OF": order["APP_ATTN"],
                 "ADDRESS": order["APP_ADDR"], "CITY": order["APP_CITY"], "STATE": order["APP_ST"],
                 "ZIP": order["APP_ZIP"], "APNS": subjects}
    labels = owner_labels + occupant_labels + [applicant]
    check_rows = make_check_rows(picked, roll, occupants)

    parcel_rows = []
    for a in picked:
        names = list(dict.fromkeys(x["OWNER_NAME"] for x in roll.get(a, []) if x["OWNER_NAME"]))
        parcel_rows.append([dashed(a), " / ".join(names), situs(roll.get(a, []))[0], feet[a]])

    count_rows = [
        ["JOB_NO", job_no],
        ["AGENCY", order["AGENCY"]],
        ["CASE_NO", order["CASE_NO"]],
        ["SUBJECT_APNS", dashed_list(subjects)],
        ["MEASURE_FROM", order["MEASURE_FROM"]],
        ["CONTIGUOUS_APNS", dashed_list(contiguous) or "none"],
        ["DIST_ORDERED_FT", order["DIST_FT"]],
        ["DIST_FINAL_FT", final_ft],
        ["PARCELS", len(picked)],
        ["DIFFERENT_OWNERS", tries[-1][1]],
        ["OWNER_LABELS", len(owner_labels)],
        ["OCCUPANT_LABELS", len(occupant_labels)],
        ["APPLICANT_LABELS", 1],
        ["TOTAL_LABELS", len(labels)],
        ["CHECK_ITEMS", len(check_rows)],
        ["RUN_DATE", f"{date.today():%m/%d/%Y}"],
    ]
    if order["MIN_OWNERS"]:                             # extra rows only when there is a minimum
        short = tries[-1][1] < order["MIN_OWNERS"]
        count_rows.append(["MIN_OWNERS", order["MIN_OWNERS"]])
        count_rows.append(["MAX_FT", order["MAX_FT"]])
        count_rows.append(["MIN_OWNERS_MET",
                           f"NO - SHORT at {final_ft} ft maximum" if short else f"YES at {final_ft} ft"])
        for limit, owners in tries:
            count_rows.append([f"OWNERS_AT_{limit}_FT", owners])
        if short:
            notes.append(f"Still short of the minimum: {tries[-1][1]} owners at the {final_ft} ft "
                         f"maximum, and the order asks for {order['MIN_OWNERS']}. The Counts sheet "
                         f"says so too.")
    if off_edge:
        count_rows.append(["EXTRACT_EDGE", "RADIUS RUNS PAST THE EXTRACT"])

    def role(a):
        return "SUBJECT" if a in subjects else "CONTIGUOUS" if a in contiguous else "NOTICE"

    def write_files(folder):
        write_workbook(folder / f"{job_no}_labels.xlsx", labels, parcel_rows, check_rows, count_rows)
        write_geojson(folder / f"{job_no}_radius.geojson", f"{job_no}_radius",
                      [({"JOB_NO": job_no, "DIST_FT": final_ft}, radius)])
        write_geojson(folder / f"{job_no}_parcels.geojson", f"{job_no}_parcels",
                      [({"APN": dashed(a), "DIST_FT": feet[a], "ROLE": role(a)}, parcels[a])
                       for a in picked])

    folder, kept = save_job_folder(job_no, write_files)

    print(f"DONE. Job {job_no} is in {folder}")
    print(f"  Parcels: {len(picked)} at {final_ft} ft from the {order['MEASURE_FROM'].lower()} property")
    print(f"  Labels:  {len(owner_labels)} owner, {len(occupant_labels)} occupant, 1 applicant, "
          f"{len(labels)} in all")
    print(f"  Check sheet: {len(check_rows)} for Kayla")
    if kept:
        notes.append(f"There was already a {job_no} folder. I kept it as {kept.name}.")
    for note in notes:
        print(f"NOTE: {note}")


def main():
    if len(sys.argv) != 2 or not sys.argv[1].strip():
        print("Type the job number after the script name, like this:  python radius_list.py 26-141")
        return 1
    try:
        run(sys.argv[1].strip())
        return 0
    except Stop as problem:
        print(f"STOPPED: {problem} Nothing was saved.")
    except PermissionError as problem:
        name = Path(problem.filename).name if problem.filename else "one of the files"
        print(f"STOPPED: Windows would not let me open {name}. Close it in Excel and run this "
              f"again. Nothing was saved.")
    except Exception:
        (HERE / "radius_error.txt").write_text(traceback.format_exc(), encoding="utf-8")
        print("STOPPED: Something went wrong that I have no message for. The details are in "
              "radius_error.txt, next to the script. Send that file to Marisol. Nothing was saved.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
