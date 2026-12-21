r"""
call_detail_master.py   version 1.0

Builds one call detail master for a matter from the carrier returns on its
intake log (Peninsular PNM, Sunline SLW, Crestwave CRW), in the house layout
"Call Detail Master Layout, Rev. 4".

HOW TO RUN IT
  1. Put the intake log (.csv) and every file it lists in one folder.
  2. Close any earlier master, exceptions file or run log for the matter.
  3. Open a Command Prompt in the folder that holds this script and type:

       py call_detail_master.py "C:\Cases\26-0117\26-0117_intake_log.csv"

  The three results are saved beside the intake log:
       <matter>_call_detail_master.csv
       <matter>_exceptions.csv
       <matter>_run_log.txt
  To save them somewhere else, add:   --out "D:\Some other folder"

WHAT TO LOOK AT AFTERWARDS
  The last line on screen says DONE or STOPPED. If it STOPPED, no master was
  written and the reason is on screen and in the run log. Read the WARNINGS
  part of the run log before using the master.

The carrier files are only read, never changed. Nothing in here is tied to one
matter; file names, targets and phone numbers all come from the intake log.
Needs Python 3.9 or later with openpyxl, and tzdata (installed with pandas).
"""

import argparse
import csv
import hashlib
import io
import math
import os
import platform
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation
from pathlib import Path

SCRIPT_NAME = "call_detail_master.py"
SCRIPT_VERSION = "1.0"
LAYOUT = "Call Detail Master Layout, Rev. 4, January 2026"

MASTER_COLUMNS = [
    "EVENT_ID", "TARGET", "TARGET_NUM", "CARRIER", "REC_TYPE", "DIRECTION",
    "OTHER_NUM", "START_UTC", "START_LOCAL", "DUR_SEC", "BYTES_UP",
    "BYTES_DOWN", "FIRST_CELL", "FIRST_LAT", "FIRST_LON", "FIRST_AZ",
    "LAST_CELL", "LAST_LAT", "LAST_LON", "LAST_AZ", "IMEI", "IMSI", "RAW_NUM",
    "FLAGS", "SRC",
]
EXCEPTION_COLUMNS = ["REASON", "EVENT_ID", "TARGET", "SRC", "DETAIL"]
INTAKE_COLUMNS = ["MATTER", "ITEM", "KIND", "CARRIER", "FILE_NAME", "TARGET",
                  "TARGET_NUM", "SHA256"]
FLAG_ORDER = ["VM", "BLOCKED", "CLIR", "NOCELL", "NOSITE", "MERGED"]
REC_TYPES = ["VOICE", "TEXT", "DATA"]
WITHHELD = {"restricted", "anonymous"}      # PNM and SLW / CRW wording

# Two checks that only produce warnings. They never change a row.
SAME_CALL_MAX_GAP_SEC = 60      # rows of one call should start within this
HANDOFF_MAX_KM = 15             # first and last cell further apart than this...
HANDOFF_MAX_KMH = 160           # ...and faster than this looks wrong


class Stop(Exception):
    """Something is wrong enough that no master should be written."""


# --------------------------------------------------------------------------
# Small helpers
# --------------------------------------------------------------------------

def load_eastern():
    try:
        from zoneinfo import ZoneInfo
        return ZoneInfo("America/New_York")
    except Exception:
        raise Stop("Python's time zone data is missing. Run:  "
                   "py -m pip install tzdata   and then try again.")


def text(value):
    """Cell or field value as text. 118.0 from a workbook becomes 118."""
    if value is None:
        return ""
    if isinstance(value, float) and value.is_integer():
        value = int(value)
    return str(value).strip()


def natural(value):
    """Sort key that puts T2 before T10."""
    return [(0, int(p), "") if p.isdigit() else (1, 0, p)
            for p in re.split(r"(\d+)", value) if p]


def ten_digits(value):
    d = re.sub(r"\D", "", value)
    return d[1:] if len(d) == 11 and d[0] == "1" else d


def whole(value, where, what):
    """Whole number as text, or a stop. Blank stays blank."""
    v = text(value).replace(",", "")
    if v == "":
        return ""
    if not re.fullmatch(r"\d+", v):
        raise Stop(f"{where}: {what} is '{v}', not a whole number.")
    return str(int(v))


def min_sec(value, where):
    """'73:12' is 73 minutes 12 seconds."""
    m = re.fullmatch(r"(\d+):([0-5]\d)", text(value))
    if not m:
        raise Stop(f"{where}: elapsed time '{value}' is not minutes:seconds.")
    return str(int(m.group(1)) * 60 + int(m.group(2)))


def dms(value, where):
    """27-56-48.21N to 27.946725. South and west are negative."""
    m = re.fullmatch(r"(\d{1,3})-(\d{1,2})-(\d{1,2}(?:\.\d+)?)\s*([NSEW])",
                     text(value).upper())
    if not m or int(m.group(2)) > 59 or Decimal(m.group(3)) >= 60:
        raise Stop(f"{where}: '{value}' is not degrees-minutes-seconds.")
    deg = (Decimal(m.group(1)) + Decimal(m.group(2)) / 60
           + Decimal(m.group(3)) / 3600)
    if m.group(4) in "SW":
        deg = -deg
    return str(deg.quantize(Decimal("0.000001"), rounding=ROUND_HALF_UP))


def no_location(lat, lon):
    """True if coordinates are blank or 0,0."""
    try:
        return Decimal(lat) == 0 and Decimal(lon) == 0
    except InvalidOperation:
        return True


def parse_time(value, *formats):
    """Naive datetime, or None if there is no usable time (blank, 1970)."""
    if isinstance(value, datetime):
        t = value.replace(tzinfo=None)
        if t.microsecond >= 500000:
            t += timedelta(seconds=1)
        t = t.replace(microsecond=0)
    else:
        t = None
        for f in formats:
            try:
                t = datetime.strptime(text(value), f)
                break
            except ValueError:
                pass
    return None if t is None or t.year <= 1970 else t


def clean_number(raw, country_code_always):
    """
    Returns (OTHER_NUM, flags, recognised).

    country_code_always: the carrier always writes a country code on this
    field, so ten digits that do not start with 1 are NOT a U.S. number.
    """
    flags = set()
    n = raw.strip()
    if n.lower() in WITHHELD:
        return "", {"BLOCKED"}, True
    if n.startswith("*67") and len(n) > 3:
        flags.add("CLIR")
        n = n[3:]
    if re.fullmatch(r"\*\d{2,4}", n):               # *86 and the like
        return n, flags, True
    had_plus = n.startswith("+")
    d = re.sub(r"[\s().+-]", "", n)
    if not d.isdigit():
        return n, flags, False
    had_011 = d.startswith("011") and len(d) > 10
    if had_011:
        d = d[3:]
    if len(d) == 11 and d[0] == "1":                # U.S. and other +1
        return d[1:], flags, True
    if had_011 or had_plus:
        return "+" + d, flags, True
    if len(d) <= 6:                                 # short codes, 911, 411
        return d, flags, True
    if len(d) == 10 and not country_code_always:
        return d, flags, True
    if 10 <= len(d) <= 15:
        return "+" + d, flags, True
    return n, flags, False                          # e.g. seven digits dialed


def read_csv_rows(path):
    """Yields (row number as opened, fields, line as received)."""
    data = path.read_bytes()
    try:
        content = data.decode("utf-8-sig")
    except UnicodeDecodeError:
        content = data.decode("cp1252", errors="replace")
    lines = io.StringIO(content, newline="").readlines()
    reader = csv.reader(lines)
    used = 0
    for number, fields in enumerate(reader, 1):
        raw = "".join(lines[used:reader.line_num]).rstrip("\r\n")
        used = reader.line_num
        yield number, [f.strip() for f in fields], raw


def csv_line(values):
    buf = io.StringIO()
    csv.writer(buf, lineterminator="").writerow(values)
    return buf.getvalue()


def column_finder(header, needed, where):
    """Maps column names to positions; stops if one is missing."""
    pos = {}
    for i, name in enumerate(header):
        pos.setdefault(re.sub(r"\s+", " ", text(name)).lower(), i)
    missing = [n for n in needed if n.lower() not in pos]
    if missing:
        raise Stop(f"{where}: column(s) not found: {', '.join(missing)}. The "
                   "carrier may have changed its format.")
    return lambda row, name: row[pos[name.lower()]]


# --------------------------------------------------------------------------
# Records and returns
# --------------------------------------------------------------------------

class Cell:
    """One end of a call or session. name is blank if no cell was recorded."""

    def __init__(self, name="", lat="", lon="", az=""):
        self.name = name
        self.missing = bool(name) and no_location(lat, lon)
        self.lat, self.lon, self.az = \
            ("", "", "") if self.missing or not name else (lat, lon, az)


class Record:
    """One row of one return."""

    def __init__(self, ret, row, rec_type, sheet="", sheet_order=0):
        self.ret, self.row, self.rec_type = ret, row, rec_type
        self.sheet, self.order = sheet, (ret.order, sheet_order, row)
        self.utc = None
        self.direction = self.other = self.raw = ""
        self.duration = self.up = self.down = ""
        self.first, self.last = Cell(), Cell()
        self.imei = self.imsi = ""
        self.flags = set()
        self.call_id = ""
        self.key = None             # every field except the item number
        self.received = ""          # the row as received
        self.merged = []            # rows folded into this one

    @property
    def src(self):
        middle = f":{self.sheet}" if self.sheet else ""
        return f"{self.ret.item}{middle}:{self.row}"

    @property
    def full_src(self):
        others = sorted(self.merged, key=lambda m: m.order)
        return ";".join([self.src] + [m.src for m in others])

    def set_number(self, other, raw, country_code_always):
        self.other, flags, ok = clean_number(other, country_code_always)
        self.flags |= flags
        self.raw = raw
        if not ok:
            self.ret.odd_numbers.append(f"{self.src} '{raw}'")


class Return:
    """One USAGE item on the intake log."""

    def __init__(self, entry, order):
        self.item, self.order = entry["ITEM"], order
        self.carrier, self.path = entry["CARRIER"], entry["path"]
        self.file_name = entry["FILE_NAME"]
        self.target, self.number = entry["TARGET"], entry["TARGET_NUM"]
        self.records = []
        self.counts = []            # (label, read, carrier's count or None)
        self.odd_numbers = []
        self.unread = []            # workbook sheets not in the record key
        self.wrong_side = []        # rows where the target's number is absent
        self.kept = self.merged = self.notime = 0

    def check_owner(self, number, where):
        if ten_digits(number) != self.number:
            raise Stop(f"Item {self.item}: the intake log says this return is "
                       f"for {self.number}, but {where} says {number}.")


# --------------------------------------------------------------------------
# Peninsular Mobility (PNM)
# --------------------------------------------------------------------------

PNM_SECTIONS = {
    "Voice": ("VOICE", ["Item", "Conn. Date", "Conn. Time (UTC)", "ET",
                        "Originating Number", "Terminating Number", "IMEI",
                        "IMSI", "CT", "Feature", "Cell Location"]),
    "SMS": ("TEXT", ["Item", "Conn. Date", "Conn. Time (UTC)",
                     "Originating Number", "Terminating Number", "IMEI",
                     "IMSI", "Desc"]),
    "Data": ("DATA", ["Item", "Conn. Date", "Conn. Time (UTC)", "ET",
                      "Bytes Up", "Bytes Dn", "IMEI", "IMSI",
                      "Cell Location"]),
}


def pnm_cells(value, where):
    """[TAC/CID:longitude:latitude:azimuth:beam width], one or two of them."""
    if not re.fullmatch(r"\[[^\[\]]*\](\s*,\s*\[[^\[\]]*\])?", value):
        raise Stop(f"{where}: cell location '{value}' is not in the form the "
                   "record key describes.")
    cells = []
    for part in re.findall(r"\[([^\[\]]*)\]", value):
        if not part.strip():
            cells.append(Cell())
            continue
        f = [p.strip() for p in part.split(":")]
        if len(f) != 5:
            raise Stop(f"{where}: cell location '{value}' is not in the form "
                       "the record key describes.")
        name, lon, lat, az, _beam = f
        cells.append(Cell(name, lat, lon, "" if float(az) == -1 else az))
    return (cells + [Cell()])[:2]


def read_pnm(ret, _sites):
    section = header = get = None
    read, stated = Counter(), {}
    for row, f, raw in read_csv_rows(ret.path):
        where = f"Item {ret.item} row {row}"
        if not any(f):
            continue
        m = re.match(r"(Voice|SMS|Data) Usage For:\s*(.+)", f[0], re.I)
        if m:
            section = {"voice": "Voice", "sms": "SMS",
                       "data": "Data"}[m.group(1).lower()]
            ret.check_owner(m.group(2), f"row {row}")
            header = get = None
            stated.setdefault(section, None)
            continue
        if re.match(r"\w+ Usage For:", f[0], re.I):
            raise Stop(f"{where}: section '{f[0]}' is not in the record key.")
        if section is None:                     # the title lines at the top
            if f[0].lower().startswith("all records are stored") \
                    and "UTC" not in f[0].upper():
                raise Stop(f"{where}: the return no longer says UTC: '{f[0]}'")
            continue
        m = re.match(r"Records in section:\s*([\d,]+)", f[0], re.I)
        if m:
            stated[section] = ((stated[section] or 0)
                               + int(m.group(1).replace(",", "")))
            continue
        if f[0] == "Item":
            header = f
            get = column_finder(header, PNM_SECTIONS[section][1], where)
            continue
        if header is None or f[0].upper().startswith("END OF REPORT"):
            continue
        if len(f) != len(header) or not f[0].isdigit():
            raise Stop(f"{where}: not a record and not a heading: '{raw}'")

        rec = Record(ret, row, PNM_SECTIONS[section][0])
        rec.received = raw
        rec.key = ("PNM", section) + tuple(
            (h, v) for h, v in zip(header, f) if h != "Item")
        rec.utc = parse_time(
            f"{get(f, 'Conn. Date')} {get(f, 'Conn. Time (UTC)')}",
            "%m/%d/%y %H:%M:%S", "%m/%d/%Y %H:%M:%S")
        rec.imei, rec.imsi = get(f, "IMEI"), get(f, "IMSI")
        if section in ("Voice", "SMS"):
            col, out, inn = (("CT", "MO", "MT") if section == "Voice"
                             else ("Desc", "OUT", "IN"))
            code = get(f, col).upper()
            if code not in (out, inn):
                raise Stop(f"{where}: {col} is '{code}', which is not in the "
                           "record key.")
            orig = get(f, "Originating Number")
            term = get(f, "Terminating Number")
            rec.direction = "OUT" if code == out else "IN"
            own, other = (orig, term) if code == out else (term, orig)
            # Outgoing calls show what was dialed; everything else carries
            # a country code.
            rec.set_number(other, other, not (code == "MO"))
            if ten_digits(own) != ret.number:
                ret.wrong_side.append(rec.src)
        if section in ("Voice", "Data"):
            rec.duration = min_sec(get(f, "ET"), where)
            rec.first, rec.last = pnm_cells(get(f, "Cell Location"), where)
        if section == "Voice":
            features = get(f, "Feature").strip("[]").split(",")
            if any(x.strip().upper().endswith(":VM") for x in features):
                rec.flags.add("VM")
        if section == "Data":
            rec.up = whole(get(f, "Bytes Up"), where, "Bytes Up")
            rec.down = whole(get(f, "Bytes Dn"), where, "Bytes Dn")
        read[section] += 1
        ret.records.append(rec)
    if not stated:
        raise Stop(f"Item {ret.item}: no Peninsular usage sections found.")
    for section in PNM_SECTIONS:
        if section in stated:
            ret.counts.append((f"{section} section", read[section],
                               stated[section]))


# --------------------------------------------------------------------------
# Sunline Wireless (SLW)
# --------------------------------------------------------------------------

SLW_SHEETS = {
    "Voice": ("VOICE", ["Switch", "Mobile Directory Number", "Dialed Digits",
                        "Calling Party Number", "Call Dir", "Seizure Dt Tm",
                        "GMT Offset", "Duration (sec)", "First Cell",
                        "First Face", "Last Cell", "Last Face", "IMEI",
                        "IMSI"]),
    "Messages": ("TEXT", ["Switch", "Mobile Directory Number", "Other Number",
                          "Msg Dir", "Msg Dt Tm", "GMT Offset", "IMEI",
                          "IMSI"]),
}
SLW_TIMES = ("%m/%d/%Y %H:%M:%S", "%Y-%m-%d %H:%M:%S")


def read_slw_sites(entries, log):
    """Cell site list(s): (switch, cell, face) to (lat, lon, azimuth)."""
    sites, conflicts = {}, set()
    for e in entries:
        get, n = None, 0
        for row, f, _raw in read_csv_rows(e["path"]):
            where = f"Item {e['ITEM']} row {row}"
            if not any(f):
                continue
            if get is None:
                if f[0].lower() == "switch":
                    get = column_finder(f, ["Switch", "Cell", "Face",
                                            "Latitude", "Longitude",
                                            "Azimuth"], where)
                continue
            key = (get(f, "Switch").upper(),
                   whole(get(f, "Cell"), where, "Cell"),
                   whole(get(f, "Face"), where, "Face"))
            az = get(f, "Azimuth")
            site = (dms(get(f, "Latitude"), where),
                    dms(get(f, "Longitude"), where),
                    "" if az.upper() == "OMNI" else
                    whole(az, where, "Azimuth"))
            if sites.setdefault(key, site) != site:
                conflicts.add(key)
            n += 1
        if get is None:
            raise Stop(f"Item {e['ITEM']}: no Sunline cell site table found.")
        log.notes.append(f"Item {e['ITEM']}: {n} cell faces read from the "
                         "Sunline cell site list.")
    for key in sorted(conflicts):
        # Two different places for one antenna. Do not guess between them.
        sites[key] = ("", "", "")
        log.warn("The cell site list gives two different locations for "
                 f"{'-'.join(key)}. It was left without coordinates (NOSITE); "
                 "ask Sunline which is right.")
    return sites


def slw_cell(switch, cell, face, sites, where):
    cell, face = whole(cell, where, "cell"), whole(face, where, "face")
    if cell in ("", "0") and face in ("", "0"):
        return Cell()
    return Cell(f"{switch}-{cell}-{face}",
                *sites.get((switch.upper(), cell, face), ("", "", "")))


def read_slw(ret, sites):
    import openpyxl
    book = openpyxl.load_workbook(ret.path, data_only=True)
    names = {ws.title.strip().lower(): ws for ws in book.worksheets}
    cover = {}
    if "cover" in names:
        for r in names["cover"].iter_rows(values_only=True):
            if len(r) > 1:
                cover[text(r[0]).lower()] = text(r[1])
    if cover.get("mobile directory number"):
        ret.check_owner(cover["mobile directory number"], "the cover sheet")
    for title, ws in names.items():
        if title not in ("cover", "voice", "messages") and ws.max_row > 1:
            ret.unread.append(ws.title)

    found = False
    for order, (title, (rec_type, columns)) in enumerate(SLW_SHEETS.items()):
        ws = names.get(title.lower())
        if ws is None:
            continue
        found, get, header, read, footer = True, None, None, 0, None
        for row, f in enumerate(ws.iter_rows(values_only=True), 1):
            where = f"Item {ret.item} sheet {ws.title} row {row}"
            if not any(text(v) for v in f):
                continue
            first = text(f[0])
            if get is None:
                if first.lower() == "switch":
                    header = [text(h) for h in f]
                    get = column_finder(header, columns, where)
                continue
            m = re.match(r"End of report\D*([\d,]+)", first, re.I)
            if m:
                footer = int(m.group(1).replace(",", ""))
                continue
            mdn = text(get(f, "Mobile Directory Number"))
            if not mdn:
                raise Stop(f"{where}: not a record and not a heading.")
            ret.check_owner(mdn, f"sheet {ws.title} row {row}")

            rec = Record(ret, row, rec_type, ws.title, order)
            shown = [v.strftime("%m/%d/%Y %H:%M:%S")
                     if isinstance(v, datetime) else text(v) for v in f]
            rec.received = csv_line(shown)
            rec.key = ("SLW", title) + tuple(zip(header, shown))
            switch = text(get(f, "Switch"))
            rec.imei, rec.imsi = text(get(f, "IMEI")), text(get(f, "IMSI"))
            when = "Seizure Dt Tm" if title == "Voice" else "Msg Dt Tm"
            local = parse_time(get(f, when), *SLW_TIMES)
            offset = text(get(f, "GMT Offset"))
            if local is not None and offset != "":
                # The offset on the row, not the calendar, settles UTC.
                try:
                    rec.utc = local - timedelta(hours=float(offset))
                except ValueError:
                    raise Stop(f"{where}: GMT Offset is '{offset}'.")
            if title == "Voice":
                code = text(get(f, "Call Dir"))
                if code not in ("0", "1", "3"):
                    raise Stop(f"{where}: Call Dir is '{code}', which is not "
                               "in the record key.")
                rec.direction = "OUT" if code == "1" else "IN"
                if code == "3":
                    rec.flags.add("VM")
                dialed = text(get(f, "Dialed Digits"))
                calling = text(get(f, "Calling Party Number"))
                own, other = ((calling, dialed) if code == "1"
                              else (dialed, calling))
                rec.set_number(other, other, False)
                if ten_digits(own) != ret.number:
                    ret.wrong_side.append(rec.src)
                rec.duration = whole(get(f, "Duration (sec)"), where,
                                     "Duration")
                rec.first = slw_cell(switch, get(f, "First Cell"),
                                     get(f, "First Face"), sites, where)
                rec.last = slw_cell(switch, get(f, "Last Cell"),
                                    get(f, "Last Face"), sites, where)
            else:
                code = text(get(f, "Msg Dir")).upper()
                if code not in ("S", "R"):
                    raise Stop(f"{where}: Msg Dir is '{code}', which is not "
                               "in the record key.")
                rec.direction = "OUT" if code == "S" else "IN"
                other = text(get(f, "Other Number"))
                rec.set_number(other, other, False)
            read += 1
            ret.records.append(rec)
        label = "voice records" if title == "Voice" else "message records"
        on_cover = cover.get(label, "").replace(",", "")
        ret.counts.append((f"{title}, cover sheet", read,
                           int(on_cover) if on_cover.isdigit() else None))
        ret.counts.append((f"{title}, end of sheet", read, footer))
    if not found:
        raise Stop(f"Item {ret.item}: no Voice or Messages sheet found.")


# --------------------------------------------------------------------------
# Crestwave Mobile (CRW)
# --------------------------------------------------------------------------

CRW_COLUMNS = [
    "Call ID", "Service Type", "Direction", "Start (UTC)", "Duration (sec)",
    "Calling Number", "Called Number", "Dialed Digits", "IMEI", "IMSI",
    "Bytes Up", "Bytes Down", "1st Site ID", "1st Sector", "1st Latitude",
    "1st Longitude", "1st Azimuth", "Last Site ID", "Last Sector",
    "Last Latitude", "Last Longitude", "Last Azimuth"]
CRW_TYPES = {"VOLTE": "VOICE", "VOWIFI": "VOICE", "VMDEP": "VOICE",
             "SMS": "TEXT", "MMS": "TEXT", "DATA": "DATA"}


def crw_cell(get, f, end):
    site = get(f, f"{end} Site ID")
    if not site:
        return Cell()
    az = get(f, f"{end} Azimuth")
    return Cell(f"{site}-{get(f, f'{end} Sector')}",
                get(f, f"{end} Latitude"), get(f, f"{end} Longitude"),
                "" if az and float(az) == 360 else az)


def read_crw(ret, _sites):
    get = header = total = None
    for row, f, raw in read_csv_rows(ret.path):
        where = f"Item {ret.item} row {row}"
        if not any(f):
            continue
        if get is None:
            m = re.match(r"Target MSISDN:\s*(.+)", f[0], re.I)
            if m:
                ret.check_owner(m.group(1), f"row {row}")
            if f[0] == "Call ID":
                header = f
                get = column_finder(header, CRW_COLUMNS, where)
            continue
        m = re.match(r"Total records:\s*([\d,]+)", ",".join(f), re.I)
        if m:
            total = int(re.sub(r"\D", "", m.group(1)))
            continue
        if len(f) != len(header):
            raise Stop(f"{where}: not a record and not a heading: '{raw}'")
        service = get(f, "Service Type").upper()
        if service not in CRW_TYPES:
            raise Stop(f"{where}: Service Type is '{service}', which is not "
                       "in the record key.")

        rec = Record(ret, row, CRW_TYPES[service])
        rec.received = raw
        rec.key = ("CRW",) + tuple(zip(header, f))
        rec.call_id = get(f, "Call ID")
        rec.utc = parse_time(get(f, "Start (UTC)"), "%m/%d/%Y %H:%M:%S")
        rec.imei, rec.imsi = get(f, "IMEI"), get(f, "IMSI")
        if service != "DATA":
            way = get(f, "Direction").lower()
            if way not in ("outgoing", "incoming"):
                raise Stop(f"{where}: Direction is '{way}', which is not in "
                           "the record key.")
            calling, called = get(f, "Calling Number"), get(f, "Called Number")
            dialed = get(f, "Dialed Digits")
            if way == "outgoing":
                rec.direction, own = "OUT", calling
                if called:
                    rec.set_number(called, dialed or called, True)
                else:
                    rec.set_number(dialed, dialed, False)
                if dialed.startswith("*67") and len(dialed) > 3:
                    rec.flags.add("CLIR")
            else:
                rec.direction, own = "IN", called
                rec.set_number(calling, calling, True)
            if ten_digits(own) != ret.number:
                ret.wrong_side.append(rec.src)
        if service == "VMDEP":
            rec.flags.add("VM")
        if rec.rec_type != "TEXT":
            rec.duration = whole(get(f, "Duration (sec)"), where, "Duration")
            rec.first = crw_cell(get, f, "1st")
            rec.last = crw_cell(get, f, "Last")
        if service == "DATA":
            rec.up = whole(get(f, "Bytes Up"), where, "Bytes Up")
            rec.down = whole(get(f, "Bytes Down"), where, "Bytes Down")
        ret.records.append(rec)
    if get is None:
        raise Stop(f"Item {ret.item}: no Crestwave record table found.")
    ret.counts.append(("All records", len(ret.records), total))


READERS = {"PNM": read_pnm, "SLW": read_slw, "CRW": read_crw}
CARRIER_NAMES = {"PNM": "Peninsular", "SLW": "Sunline", "CRW": "Crestwave"}


# --------------------------------------------------------------------------
# One event, one row
# --------------------------------------------------------------------------

def fold(keep, others):
    """Folds rows into the one that is kept, along with anything they held."""
    for o in others:
        keep.merged += [o] + o.merged
        keep.flags |= o.flags & {"VM", "BLOCKED", "CLIR"}
        o.merged = []
        o.ret.merged += 1


def drop_repeats(records):
    """
    The same record in two returns for one phone: keep the lower intake item.
    Two identical rows inside ONE return are two records and both stay.
    """
    kept, seen = [], {}
    nth = Counter()
    for rec in records:                     # already in intake order
        nth[(rec.ret.item, rec.key)] += 1
        slot = (rec.ret.target, rec.key, nth[(rec.ret.item, rec.key)])
        if slot in seen:
            fold(seen[slot], [rec])
        else:
            seen[slot] = rec
            kept.append(rec)
    return kept


def join_calls(records, log):
    """Rows of one call under one call identifier: keep the row with a site."""
    groups, result = defaultdict(list), []
    for rec in records:
        if rec.call_id:
            groups[(rec.ret.target, rec.ret.carrier, rec.call_id)].append(rec)
        else:
            result.append(rec)
    for (_, _, call_id), rows in groups.items():
        rows.sort(key=lambda r: r.order)
        with_site = [r for r in rows if r.first.name or r.last.name]
        keep = (with_site or rows)[0]
        others = [r for r in rows if r is not keep]
        if others:
            where = ";".join(r.src for r in rows)
            if len(with_site) > 1:
                log.warn(f"Call {call_id} has more than one row with a cell "
                         f"site ({where}). {keep.src} was kept.")
            if len({(r.direction, r.other) for r in rows}) > 1:
                log.warn(f"Call {call_id}: the rows joined do not name the "
                         f"same party ({where}). Check them.")
            gap = (max(r.utc for r in rows)
                   - min(r.utc for r in rows)).total_seconds()
            if gap > SAME_CALL_MAX_GAP_SEC:
                log.warn(f"Call {call_id}: the rows joined start "
                         f"{gap:.0f} seconds apart ({where}). Check them.")
            fold(keep, others)
        result.append(keep)
    return result


# --------------------------------------------------------------------------
# Run log
# --------------------------------------------------------------------------

class Log:
    def __init__(self):
        self.started = datetime.now().astimezone()
        self.matter = ""
        self.sections = []
        self.notes, self.warnings = [], []
        self.outcome = ""

    def warn(self, message):
        self.warnings.append(message)

    def section(self, title, lines):
        self.sections.append((title, lines))

    def render(self):
        out = ["CALL DETAIL MASTER RUN LOG", "=" * 78,
               f"Matter:      {self.matter}",
               "Run:         "
               f"{self.started.strftime('%Y-%m-%d %H:%M:%S')} (UTC"
               f"{self.started.strftime('%z')[:3]}:"
               f"{self.started.strftime('%z')[3:5]}, this computer's clock)",
               f"Script:      {SCRIPT_NAME} version {SCRIPT_VERSION}",
               f"Layout:      {LAYOUT}",
               f"Python:      {platform.python_version()}",
               f"Result:      {self.outcome}"]
        for title, lines in self.sections:
            out += ["", title, "-" * 78] + (lines or ["None."])
        out += ["", f"WARNINGS ({len(self.warnings)})", "-" * 78]
        out += [f"* {w}" for w in self.warnings] or ["None."]
        if self.notes:
            out += ["", "NOTES", "-" * 78] + [f"* {n}" for n in self.notes]
        return "\n".join(out) + "\n"


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def save(path, content):
    """Writes the whole file or nothing. Windows line endings throughout."""
    temp = path.with_name(path.name + ".part")
    try:
        with open(temp, "w", encoding="utf-8", newline="") as fh:
            fh.write(content)
        os.replace(temp, path)
    except PermissionError:
        if temp.exists():
            temp.unlink()
        raise Stop(f"Could not write {path.name}. If it is open in Excel or "
                   "another program, close it and run again.")


def check_not_open(paths):
    """Excel locks an open file. Find that out before doing any work."""
    for path in paths:
        if path.exists():
            try:
                with open(path, "r+b"):
                    pass
            except PermissionError:
                raise Stop(f"{path.name} cannot be replaced. If it is open in "
                           "Excel or another program, close it and run again.")


def make_csv(columns, rows):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\r\n")
    w.writerow(columns)
    w.writerows(rows)
    return buf.getvalue()


# --------------------------------------------------------------------------
# Steps
# --------------------------------------------------------------------------

def read_intake(path, log):
    if not path.is_file():
        raise Stop(f"Intake log not found: {path}")
    rows = [(n, f) for n, f, _ in read_csv_rows(path) if any(f)]
    if not rows:
        raise Stop("The intake log is empty.")
    header = [h.upper() for h in rows[0][1]]
    missing = [c for c in INTAKE_COLUMNS if c not in header]
    if missing:
        raise Stop(f"The intake log has no column {', '.join(missing)}.")
    entries = []
    for n, f in rows[1:]:
        e = dict(zip(header, f + [""] * (len(header) - len(f))))
        if e["ITEM"].isdigit():             # Excel turns 01 into 1
            e["ITEM"] = e["ITEM"].zfill(2)
        for c in ("KIND", "CARRIER", "TARGET"):
            e[c] = e[c].upper()
        e["TARGET_NUM"] = ten_digits(e["TARGET_NUM"])
        e["path"] = path.parent / e["FILE_NAME"]
        entries.append(e)
        if not e["ITEM"] or not e["FILE_NAME"]:
            raise Stop(f"Intake log row {n} has no item number or file name.")
    if not entries:
        raise Stop("The intake log lists no items.")
    log.matter = entries[0]["MATTER"]
    if not log.matter or len({e["MATTER"] for e in entries}) > 1:
        raise Stop("The intake log must be for one matter, with the matter "
                   "number on every row.")
    if re.search(r'[\\/:*?"<>|]', log.matter):
        raise Stop(f"Matter number '{log.matter}' cannot be used in a file "
                   "name.")
    entries.sort(key=lambda e: natural(e["ITEM"]))
    return entries


def verify_hashes(entries, log):
    lines, bad = [], []
    for e in entries:
        logged = re.sub(r"\s", "", e["SHA256"]).lower()
        actual = sha256(e["path"]) if e["path"].is_file() else ""
        if not actual:
            verdict = "FILE NOT FOUND"
        elif actual == logged:
            verdict = "MATCHES LOG"
        elif not logged:
            verdict = "NO HASH ON THE INTAKE LOG"
        else:
            verdict = "DOES NOT MATCH LOG"
        if verdict != "MATCHES LOG":
            bad.append(f"item {e['ITEM']} ({verdict.lower()})")
        lines += [f"Item {e['ITEM']}  {e['KIND']:<6} {e['CARRIER']:<4} "
                  f"{e['FILE_NAME']}",
                  f"         SHA-256 now: {actual or '(none)'}   {verdict}"]
        if actual and actual != logged:
            lines.append(f"         SHA-256 log: {logged or '(blank)'}")
    log.section("INTAKE ITEMS", lines)
    if bad:
        raise Stop("Hash check failed for " + ", ".join(bad) + ".")


def check_entries(entries, log):
    """Intake log entries that cannot be worked with."""
    items = Counter(e["ITEM"] for e in entries)
    if max(items.values()) > 1:
        raise Stop("An item number is used twice on the intake log.")
    usage = [e for e in entries if e["KIND"] == "USAGE"]
    if not usage:
        raise Stop("The intake log has no USAGE items.")
    numbers, targets = defaultdict(set), defaultdict(set)
    for e in usage:
        if e["CARRIER"] not in READERS:
            raise Stop(f"Item {e['ITEM']}: carrier '{e['CARRIER']}' is not "
                       "one this script can read (PNM, SLW, CRW).")
        if not e["TARGET"] or len(e["TARGET_NUM"]) != 10:
            raise Stop(f"Item {e['ITEM']}: the intake log needs a target and "
                       "a ten digit target number.")
        numbers[e["TARGET"]].add(e["TARGET_NUM"])
        targets[e["TARGET_NUM"]].add(e["TARGET"])
    for group in (numbers, targets):
        for k, v in group.items():
            if len(v) > 1:
                raise Stop(f"The intake log ties {k} to more than one of: "
                           f"{', '.join(sorted(v))}.")
    for e in entries:
        if e["KIND"] not in ("USAGE", "SITES", "KEY"):
            log.warn(f"Item {e['ITEM']} is of kind '{e['KIND']}'. It was "
                     "hashed but not read.")
        if e["KIND"] == "SITES" and e["CARRIER"] != "SLW":
            log.warn(f"Item {e['ITEM']} is a {e['CARRIER']} site list. Only "
                     "Sunline site lists are used; it was not read.")
    return usage


def looks_too_far(rec):
    """First and last cell too far apart for the length of the call?"""
    if not (rec.first.lat and rec.last.lat):
        return 0
    la1, lo1, la2, lo2 = (math.radians(float(v)) for v in
                          (rec.first.lat, rec.first.lon,
                           rec.last.lat, rec.last.lon))
    h = (math.sin((la2 - la1) / 2) ** 2
         + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2)
    km = 12742 * math.asin(math.sqrt(h))
    hours = max(int(rec.duration or 0), 1) / 3600
    return km if km > HANDOFF_MAX_KM and km / hours > HANDOFF_MAX_KMH else 0


def data_warnings(returns, events, log):
    for ret in returns:
        for label, read, stated in ret.counts:
            if stated is None:
                log.warn(f"Item {ret.item}, {label}: the carrier's own count "
                         "was not found, so it could not be compared.")
            elif read != stated:
                log.warn(f"Item {ret.item}, {label}: {read} records read but "
                         f"the carrier states {stated}.")
        for sheet in ret.unread:
            log.warn(f"Item {ret.item}: sheet '{sheet}' is not in the record "
                     "key and was NOT read.")
        if ret.odd_numbers:
            log.warn(f"Item {ret.item}: {len(ret.odd_numbers)} number(s) not "
                     "in a form the layout covers, left as written: "
                     + ", ".join(ret.odd_numbers[:20])
                     + (" ..." if len(ret.odd_numbers) > 20 else ""))
        if ret.wrong_side:
            log.warn(f"Item {ret.item}: the target's number is not where it "
                     "should be on these rows; check direction and other "
                     "party: " + ", ".join(ret.wrong_side[:20])
                     + (" ..." if len(ret.wrong_side) > 20 else ""))
    near = defaultdict(list)
    for ev in events:
        near[(ev.ret.target, ev.rec_type, ev.direction, ev.utc, ev.other)
             ].append(ev)
        km = looks_too_far(ev)
        if km:
            log.warn(f"{ev.src}: first and last cell are {km:.0f} km apart on "
                     f"a {ev.duration} second record. "
                     + ("Sunline lists only the switch for the last cell, so "
                        "the first cell may belong to another switch. "
                        if ev.ret.carrier == "SLW" else "")
                     + "Check before mapping the first cell.")
    for rows in near.values():
        if len({r.ret.item for r in rows}) > 1:
            log.warn("Similar but not identical records in two returns; all "
                     "were kept: " + ", ".join(r.src for r in rows))


def build(intake_path, out_dir, log):
    eastern = load_eastern()
    entries = read_intake(intake_path, log)
    verify_hashes(entries, log)
    check_not_open([out_dir / f"{log.matter}_{name}" for name in
                    ("call_detail_master.csv", "exceptions.csv",
                     "run_log.txt")])
    usage = check_entries(entries, log)

    site_items = [e for e in entries
                  if e["KIND"] == "SITES" and e["CARRIER"] == "SLW"]
    sites = read_slw_sites(site_items, log)
    if not site_items and any(e["CARRIER"] == "SLW" for e in usage):
        log.warn("No Sunline cell site list on the intake log. Every Sunline "
                 "cell is NOSITE.")

    returns = [Return(e, i) for i, e in enumerate(usage)]
    for ret in returns:
        print(f"Reading item {ret.item}: {ret.file_name}")
        READERS[ret.carrier](ret, sites)
        ret.records.sort(key=lambda r: r.order)

    # 1. the same record in two returns, 2. no start time, 3. one call
    # written as several rows
    records = drop_repeats([r for ret in returns for r in ret.records])
    notime = [r for r in records if r.utc is None]
    events = join_calls([r for r in records if r.utc is not None], log)
    for r in notime:
        r.ret.notime += 1
        twins = [e.src for e in events if r.call_id and e.call_id == r.call_id
                 and e.ret.target == r.ret.target]
        if twins:
            log.warn(f"Call {r.call_id}: row {r.src} has no start time and is "
                     f"in the exceptions file. The same call is in the master "
                     f"from row {', '.join(twins)} only.")
    for r in events:
        r.ret.kept += 1

    events.sort(key=lambda r: (r.utc, natural(r.ret.target), r.order))
    data_warnings(returns, events, log)

    master, exceptions = [], []
    for r in notime:
        exceptions.append(["NOTIME", "", r.ret.target, r.full_src, r.received])
    flag_counts = defaultdict(Counter)
    for n, r in enumerate(events, 1):
        utc = r.utc.replace(tzinfo=timezone.utc)
        if r.rec_type != "TEXT" and not (r.first.name or r.last.name):
            r.flags.add("NOCELL")
        lost = [c.name for c in (r.first, r.last) if c.missing]
        if lost:
            r.flags.add("NOSITE")
            exceptions.append(["NOSITE", f"{n:06d}", r.ret.target, r.full_src,
                               ";".join(dict.fromkeys(lost))])
        if r.merged:
            r.flags.add("MERGED")
        flag_counts[r.ret.target].update(r.flags)
        master.append([
            f"{n:06d}", r.ret.target, r.ret.number, r.ret.carrier, r.rec_type,
            r.direction, r.other, utc.strftime("%Y-%m-%dT%H:%M:%SZ"),
            utc.astimezone(eastern).isoformat(), r.duration, r.up, r.down,
            r.first.name, r.first.lat, r.first.lon, r.first.az,
            r.last.name, r.last.lat, r.last.lon, r.last.az, r.imei, r.imsi,
            r.raw, ";".join(f for f in FLAG_ORDER if f in r.flags),
            r.full_src])

    # ---- run log: each return
    lines = []
    for ret in returns:
        types = Counter(r.rec_type for r in ret.records)
        lines.append(f"Item {ret.item}  {ret.target}  {ret.number}  "
                     f"{CARRIER_NAMES[ret.carrier]}  {ret.file_name}")
        lines.append("  Records read:  " + "   ".join(
            f"{t} {types[t]}" for t in REC_TYPES)
            + f"   total {len(ret.records)}")
        for label, read, stated in ret.counts:
            lines.append(f"  Carrier count, {label}: read {read}, carrier "
                         f"states {'nothing' if stated is None else stated}   "
                         + ("CANNOT COMPARE" if stated is None else
                            "AGREES" if read == stated else "DOES NOT AGREE"))
        total = ret.kept + ret.merged + ret.notime
        ok = total == len(ret.records)
        lines.append(f"  {len(ret.records)} read = {ret.kept} kept in master + "
                     f"{ret.merged} merged into another row + {ret.notime} "
                     f"NOTIME   {'BALANCES' if ok else 'DOES NOT BALANCE'}")
        lines.append("")
        if not ok:
            raise Stop(f"Item {ret.item}: records do not balance. This is a "
                       "fault in the script.")
    read = sum(len(r.records) for r in returns)
    lines.append(f"All returns: {read} read = {len(master)} kept + "
                 f"{sum(r.merged for r in returns)} merged + "
                 f"{len(notime)} NOTIME")
    log.section("EACH RETURN", lines)

    # ---- run log: each target
    lines = []
    for t in sorted({r.target for r in returns}, key=natural):
        rows = [r for r in master if r[1] == t]
        types = Counter(r[4] for r in rows)
        number = next(r.number for r in returns if r.target == t)
        lines += [f"{t}  {number}",
                  "  Rows:   " + "   ".join(f"{x} {types[x]}"
                                            for x in REC_TYPES)
                  + f"   total {len(rows)}",
                  f"  First START_UTC:  {rows[0][7] if rows else '(none)'}",
                  f"  Last START_UTC:   {rows[-1][7] if rows else '(none)'}",
                  "  Flags:  " + "   ".join(f"{f} {flag_counts[t][f]}"
                                            for f in FLAG_ORDER), ""]
    log.section("EACH TARGET (rows in the master)", lines[:-1])

    kinds = Counter(e[0] for e in exceptions)
    log.section("EXCEPTIONS FILE",
                [f"NOTIME {kinds['NOTIME']}   NOSITE {kinds['NOSITE']}   "
                 f"total {len(exceptions)}"])

    contents = {
        f"{log.matter}_call_detail_master.csv":
            make_csv(MASTER_COLUMNS, master),
        f"{log.matter}_exceptions.csv":
            make_csv(EXCEPTION_COLUMNS, exceptions)}
    log.section("FILES WRITTEN", [
        f"{name}\n    SHA-256: "
        f"{hashlib.sha256(c.encode('utf-8')).hexdigest()}"
        for name, c in contents.items()])
    for name, c in contents.items():
        save(out_dir / name, c)
    log.outcome = f"DONE. {len(master)} rows in the master."


def main():
    p = argparse.ArgumentParser(
        description="Builds a matter's call detail master from its intake "
                    "log.")
    p.add_argument("intake_log", help="the matter's intake log (.csv)")
    p.add_argument("--out", help="folder for the results (default: the "
                                 "intake log's own folder)")
    args = p.parse_args()
    intake = Path(args.intake_log).resolve()
    out_dir = Path(args.out).resolve() if args.out else intake.parent

    if hasattr(sys.stdout, "reconfigure"):      # odd letters in file names
        sys.stdout.reconfigure(errors="replace")

    log, code = Log(), 0
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        build(intake, out_dir, log)
    except Exception as problem:
        code = 1
        reason = (str(problem) if isinstance(problem, Stop) else
                  "A file could not be read as expected "
                  f"({type(problem).__name__}: {problem}).")
        log.outcome = f"STOPPED. No master was written. {reason}"
        old = out_dir / f"{log.matter}_call_detail_master.csv"
        if log.matter and old.exists():
            log.warn(f"{old.name} in this folder is from an earlier run, not "
                     "this one.")
    if log.matter:
        log_path = out_dir / f"{log.matter}_run_log.txt"
        try:
            save(log_path, log.render().replace("\n", "\r\n"))
            print(f"Run log: {log_path}")
        except Stop as problem:
            code = 1
            print(problem)
    for w in log.warnings:
        print(f"WARNING: {w}")
    print(log.outcome)
    return code


if __name__ == "__main__":
    sys.exit(main())
