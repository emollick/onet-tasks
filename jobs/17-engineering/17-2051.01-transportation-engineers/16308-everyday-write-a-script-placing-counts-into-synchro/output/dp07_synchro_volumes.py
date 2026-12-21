# =============================================================================
#  DP-07  SYNCHRO VOLUME DELIVERY
#  Follows DP-07 Rev. 3 (June 22, 2026).
#
#  Puts our peak-hour turning movement counts into a client's Synchro (UTDF)
#  file and writes the peak summary workbook. Nothing in this script needs to be
#  edited to move to another job.
#
#  WHAT YOU NEED, all in one job folder
#    1. The site index              for example  26-118_site_index.csv
#    2. The raw count files named in the RAW_FILE column of the site index
#    3. The client's UTDF export    for example  MarlinCreek_2026_Existing_base.csv
#
#  HOW TO RUN IT
#    1. Copy this script into the job folder.
#    2. Open a Command Prompt and go to the job folder:
#           cd /d "P:\Jobs\26-118"
#    3. Type this on one line: the script, then the site index, then the
#       client's file.
#           python dp07_synchro_volumes.py 26-118_site_index.csv MarlinCreek_2026_Existing_base.csv
#       Put quotation marks around any file name that has a space in it.
#
#  WHAT YOU GET, in a folder named "output" inside the job folder
#       26-118_AM.csv              for the client to read into Synchro
#       26-118_PM.csv              for the client to read into Synchro
#       26-118_peak_summary.xlsx   for our own review
#    Running it again replaces these three files.
#
#  WHAT THE SCREEN TELLS YOU
#    DONE       All checks passed and the three files were written. Read anything
#               listed under "LOOK AT THESE BEFORE SENDING".
#    STOPPED    Something is wrong with an input. No files were written by this
#               run. The message names the file, and the interval where there is
#               one. Files already in "output" are from an earlier run; do not
#               send them. Correct the input and run it again. If a raw file's
#               numbers disagree with its own printed totals, go back to whoever
#               processed the count. Do not change a number to make it pass.
#
#  OPTIONS, only if you need them (add to the end of the same line)
#       --out "D:\some folder"     write the three files somewhere else
#       --raw "D:\some folder"     raw count files are not beside the site index
#       --job 26-118               set the job number used in the file names.
#                                  Normally it is taken from COUNT_NO.
#
#  SITE INDEX COLUMNS
#    COUNT_NO   count number, for example 26-118-01
#    RAW_FILE   raw file name, with its extension
#    FORMAT     VIDEO (Lanewatch workbook) or BOARD (hand-held board CSV)
#    NODE       INTID of the intersection in the client's file
#    GROUP      same letter = intersections that share a peak hour
#    FILE_NB, FILE_SB, FILE_EB, FILE_WB
#               the approach name used in the raw file for each Synchro approach.
#               Leave blank where there is no such approach.
#    EW_STREET, NS_STREET, COUNT_DATE are used for labels and cross-checks.
#
#  CHOICES MADE WHERE DP-07 IS SILENT
#    - If the client's network has a movement that the count does not have, the
#      script stops, so the client's old volume is never passed off as a count.
#    - If vehicles were counted on a movement the client's network does not have,
#      the movement stays blank (DP-07) and the number left out is reported.
#    - If a video workbook has no pedestrian tab, the client's Peds values stay.
#    - If a raw file puts an approach on the cross street named in the site
#      index, the script stops, because the FILE_ columns are mixed up.
#    - Link Check difference = arriving minus departing. "Directly linked" means
#      the client's Up ID record for one node names the other.
#
#  Needs Python 3.11 and openpyxl. No other packages.
# =============================================================================

import argparse
import csv
import datetime as dt
import io
import os
import re
import sys
from collections import defaultdict
from pathlib import Path

try:
    import openpyxl
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    from openpyxl.utils import get_column_letter
except ImportError:
    sys.exit("STOPPED. The openpyxl package is not installed on this computer. "
             "Ask for it to be installed, then run again.")

APPROACHES = ("NB", "SB", "EB", "WB")
TURNS = ("L", "T", "R")
MOVEMENTS = [a + t for a in APPROACHES for t in TURNS]
PERIODS = ("AM", "PM")
RECORDS = ("Volume", "PHF", "HeavyVehicles", "Peds", "Bicycles")

# The crosswalk a turning vehicle crosses as it LEAVES, named by the approach
# whose crosswalk it is (Southbound = north leg, Westbound = east leg, ...).
EXIT_CROSSWALK = {"NBL": "EB", "NBR": "WB", "SBL": "WB", "SBR": "EB",
                  "EBL": "SB", "EBR": "NB", "WBL": "NB", "WBR": "SB"}

VIDEO_TOTAL_TAB = "Motor Vehicles"
VIDEO_LIGHT = "Lights"
VIDEO_HEAVY = ("Buses", "Single-Unit Trucks", "Articulated Trucks")
VIDEO_BIKES = "Bicycles on Road"
VIDEO_PEDS = "Pedestrians"

COLUMN_CODES = {"right": "R", "thru": "T", "through": "T", "left": "L",
                "u-turn": "U", "uturn": "U", "u turn": "U",
                "peds": "P", "cw": "CW", "ccw": "CCW", "app. total": "APP"}

QUARTER = dt.timedelta(minutes=15)
DAY = dt.date(2000, 1, 1)           # times of day are held on one dummy date


class Stop(Exception):
    """A problem the person running the script can read and act on."""


# ----------------------------------------------------------------------------
# Small helpers
# ----------------------------------------------------------------------------

def half_up(numerator, denominator, places=0):
    """Round a ratio with halves going up, in whole-number arithmetic. Returns
    the value times 10**places. A negative is rounded by its size."""
    scaled = abs(numerator) * 10 ** places
    result = (2 * scaled + denominator) // (2 * denominator)
    return -result if numerator < 0 else result


def clock(t):
    return f"{t.hour % 12 or 12}:{t.minute:02d} {'AM' if t.hour < 12 else 'PM'}"


def hour_text(start):
    return f"{clock(start)} - {clock(start + 4 * QUARTER)}"


def period_of(t):
    return "AM" if t.hour < 12 else "PM"


def text(value):
    return "" if value is None else str(value).strip()


def same_name(a, b):
    def plain(s):
        return re.sub(r"[^a-z0-9]+", " ", text(s).lower()).strip()
    return plain(a) == plain(b)


def read_text(path):
    raw = read_bytes(path)
    try:
        return raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        return raw.decode("cp1252", errors="replace")


def read_bytes(path):
    try:
        return path.read_bytes()
    except FileNotFoundError:
        raise Stop(f"File not found: {path}")
    except PermissionError:
        raise Stop(f"{path.name} cannot be opened. If it is open in Excel, "
                   "close it and run again.")


def as_time(value):
    """A start-time cell as a time on the dummy date, or None if it is not one."""
    if isinstance(value, dt.datetime):
        value = (value + dt.timedelta(seconds=30)).time()
    if isinstance(value, dt.time):
        return dt.datetime.combine(DAY, value.replace(second=0, microsecond=0))
    for pattern in ("%I:%M %p", "%I:%M:%S %p", "%H:%M", "%H:%M:%S"):
        try:
            return dt.datetime.combine(DAY, dt.datetime.strptime(text(value), pattern).time())
        except ValueError:
            pass
    return None


def as_date(value):
    if isinstance(value, dt.datetime):
        return value.date()
    for pattern in ("%m/%d/%Y", "%m/%d/%y", "%Y-%m-%d"):
        try:
            return dt.datetime.strptime(text(value), pattern).date()
        except ValueError:
            pass
    return None


# ----------------------------------------------------------------------------
# Raw count files
# ----------------------------------------------------------------------------

class Table:
    """One printed table: one class tab of a video file, or one board bank.
    data[interval][(approach name as printed, column code)] = count"""

    def __init__(self):
        self.data = {}
        self.approaches = []
        self.streets = {}


def read_table(rows, where, problems):
    """Read one printed table and check every printed total in it. Both raw
    formats use this layout: a street row, an approach row, a Start Time row,
    then intervals with subtotals and a grand total. A board's Peds column is
    not part of its App. Total or Int. Total."""
    head = next((i for i, r in enumerate(rows) if r and text(r[0]).lower() == "start time"), None)
    if head is None or head < 2:
        raise Stop(f"{where}: the 'Start Time' heading row was not found.")

    table = Table()
    columns, app_total, int_total = {}, {}, None
    approach = street = ""
    for c in range(1, len(rows[head])):
        label = text(rows[head][c])
        if c < len(rows[head - 1]) and text(rows[head - 1][c]):
            approach = text(rows[head - 1][c])
            street = text(rows[head - 2][c]) if c < len(rows[head - 2]) else ""
            table.approaches.append(approach)
            table.streets[approach] = street
        if not label:
            continue
        if label.lower() == "int. total":
            int_total = c
            continue
        code = COLUMN_CODES.get(label.lower())
        if code is None or not approach:
            raise Stop(f"{where}: column heading '{label}' is not one this script knows.")
        if code == "APP":
            app_total[approach] = c
        elif (approach, code) in columns:
            raise Stop(f"{where}: '{approach} {label}' appears twice.")
        else:
            columns[(approach, code)] = c
    if int_total is None or set(app_total) != set(table.approaches):
        raise Stop(f"{where}: an App. Total or Int. Total column is missing, "
                   "so the counts cannot be checked.")

    def number(row, c, row_name):
        value = row[c] if c < len(row) else None
        try:
            n = float(text(value).replace(",", ""))
            if n < 0 or n != int(n):
                raise ValueError
            return int(n)
        except (ValueError, OverflowError):
            shown = text(value) or "blank"
            raise Stop(f"{where}, {row_name}: a whole number was expected in column "
                       f"{get_column_letter(c + 1)} but the cell is '{shown}'.")

    def check_across(row, row_name):
        values = {k: number(row, c, row_name) for k, c in columns.items()}
        whole = 0
        for a in table.approaches:
            added = sum(v for (ap, code), v in values.items() if ap == a and code != "P")
            whole += added
            printed = number(row, app_total[a], row_name)
            if added != printed:
                problems.append(f"{where}, {row_name}: {a} movements add to {added}, "
                                f"printed App. Total is {printed}.")
        printed = number(row, int_total, row_name)
        if whole != printed:
            problems.append(f"{where}, {row_name}: all movements add to {whole}, "
                            f"printed Int. Total is {printed}.")
        return values

    def check_down(values, intervals, row_name):
        for key in columns:
            added = sum(table.data[t][key] for t in intervals)
            if added != values[key]:
                label = f"{key[0]} {text(rows[head][columns[key]])}"
                problems.append(f"{where}, {row_name}: {label} intervals add to {added}, "
                                f"printed total is {values[key]}.")

    since_total, grand = [], False
    for row in rows[head + 1:]:
        label = text(row[0]) if row else ""
        low = label.lower()
        if not label or "break" in low or low.endswith("%"):
            continue
        t = as_time(row[0])
        if t is not None:
            if t.minute % 15:
                raise Stop(f"{where}, {clock(t)}: this is not the start of a 15-minute interval.")
            if t in table.data:
                raise Stop(f"{where}, {clock(t)}: this interval appears twice.")
            table.data[t] = check_across(row, clock(t))
            since_total.append(t)
        elif low == "grand total":
            check_down(check_across(row, "Grand Total"), list(table.data), "Grand Total")
            grand = True
        elif low in ("total", "hourly total", "subtotal"):
            if not since_total:
                raise Stop(f"{where}: a '{label}' row has no intervals above it.")
            name = f"{label} for {clock(since_total[0])} to {clock(since_total[-1] + QUARTER)}"
            check_down(check_across(row, name), since_total, name)
            since_total = []
        else:
            raise Stop(f"{where}: the row labelled '{label}' is not one this script knows.")
    if not table.data:
        raise Stop(f"{where}: no 15-minute intervals were found.")
    if not grand:
        raise Stop(f"{where}: there is no Grand Total row. The file may be cut short.")
    return table


class Count:
    """One intersection. vehicles/heavy/bikes[interval][movement], where the
    movement is a Synchro name such as NBL, or NBU for a U-turn;
    peds[interval][approach whose crosswalk was used]."""

    def __init__(self, row):
        self.row = row
        self.number = row["COUNT_NO"]
        self.file = row["RAW_FILE"]
        self.node = row["NODE"]
        self.group = row["GROUP"]
        self.ew, self.ns = row.get("EW_STREET", ""), row.get("NS_STREET", "")
        self.names = {a: row[f"FILE_{a}"] for a in APPROACHES if row[f"FILE_{a}"]}
        self.vehicles, self.heavy = {}, {}
        self.bikes = self.peds = None       # None = not recorded
        self.movements = set()
        self.uturns_separate = True
        self.date = None

    @property
    def title(self):
        return f"{self.ew} at {self.ns}"

    def total(self, t):
        return sum(self.vehicles[t].values())

    def hour(self, start, source, key):
        return sum(source[start + i * QUARTER].get(key, 0) for i in range(4))


def read_video(count, path, problems, notes):
    try:
        book = openpyxl.load_workbook(io.BytesIO(read_bytes(path)), data_only=True)
    except Stop:
        raise
    except Exception:
        raise Stop(f"{path.name} could not be read as an Excel workbook. "
                   "Check that FORMAT in the site index is right.")
    tabs = {s.title.strip().lower(): s for s in book.worksheets}

    def table(name, needed=True):
        sheet = tabs.get(name.lower())
        if sheet is None:
            if needed:
                raise Stop(f"{path.name}: the '{name}' tab is missing.")
            return None
        rows = [list(r) for r in sheet.iter_rows(values_only=True)]
        for r in rows[:6]:
            if len(r) > 1 and text(r[0]).lower() == "count date":
                count.date = count.date or as_date(r[1])
        return read_table(rows, f"{path.name}, {name} tab", problems)

    total = table(VIDEO_TOTAL_TAB)
    parts = {n: table(n) for n in (VIDEO_LIGHT,) + VIDEO_HEAVY}
    same_intervals(path.name, {VIDEO_TOTAL_TAB: total, **parts})
    for t in total.data:
        keys = set(total.data[t]).union(*(p.data[t] for p in parts.values()))
        for key in sorted(keys):
            added = sum(p.data[t].get(key, 0) for p in parts.values())
            printed = total.data[t].get(key, 0)
            if added != printed:
                problems.append(f"{path.name}, {clock(t)}: {key[0]} {long_code(key[1])} adds to "
                                f"{added} over the class tabs, the Motor Vehicles tab "
                                f"shows {printed}.")
    bikes, peds = table(VIDEO_BIKES, False), table(VIDEO_PEDS, False)
    for name, extra in ((VIDEO_BIKES, bikes), (VIDEO_PEDS, peds)):
        if extra is None:
            notes.append(f"{path.name} has no '{name}' tab. The client's values were left in "
                         f"place at node {count.node}; they are not counts.")
        else:
            same_intervals(path.name, {VIDEO_TOTAL_TAB: total, name: extra})
    return (list(parts.values()), [parts[n] for n in VIDEO_HEAVY], bikes,
            [peds] if peds else None)


def read_board(count, path, problems, notes):
    rows = [r for r in csv.reader(io.StringIO(read_text(path), newline=""))]
    starts = []
    for i, r in enumerate(rows):
        first = text(r[0]) if r else ""
        if first.lower().startswith("start date"):
            count.date = as_date(first.split(":", 1)[-1])
        if first.lower().startswith("groups printed"):
            bank = re.search(r"bank\s*(\d+)", first, re.I)
            if not bank or bank.group(1) not in ("1", "2"):
                raise Stop(f"{path.name}: '{first}' is not Bank 1 or Bank 2. DP-07 does "
                           "not say how to use it.")
            starts.append((int(bank.group(1)), i))
    if sorted(b for b, _ in starts) != [1, 2]:
        raise Stop(f"{path.name}: one Bank 1 table and one Bank 2 table were expected. "
                   "Check that FORMAT in the site index is right.")
    banks = {}
    for n, (bank, i) in enumerate(starts):
        end = starts[n + 1][1] if n + 1 < len(starts) else len(rows)
        banks[bank] = read_table(rows[i + 1:end], f"{path.name}, Bank {bank}", problems)
    same_intervals(path.name, {"Bank 1": banks[1], "Bank 2": banks[2]})
    notes.append(f"Bicycles were not recorded in {path.name}. The client's Bicycles values were "
                 f"left in place at node {count.node}; they are not counts.")
    has_peds = any(code == "P" for t in banks[1].data.values() for _, code in t)
    return [banks[1], banks[2]], [banks[2]], None, [banks[1], banks[2]] if has_peds else None


def long_code(code):
    return {"L": "Left", "T": "Thru", "R": "Right", "U": "U-Turn"}.get(code, code)


def same_intervals(file_name, tables):
    (first_name, first), *others = tables.items()
    for name, other in others:
        odd = sorted(set(first.data) ^ set(other.data))
        if odd:
            raise Stop(f"{file_name}, {clock(odd[0])}: this interval is in only one of "
                       f"'{first_name}' and '{name}'.")


def load_count(count, folder, problems, notes):
    path = folder / count.file
    reader = {"VIDEO": read_video, "BOARD": read_board}[count.row["FORMAT"].upper()]
    vehicles, heavy, bikes, peds = reader(count, path, problems, notes)

    # Match the approach names in the raw file to the Synchro approaches.
    for table in vehicles + ([bikes] if bikes else []) + (peds or []):
        printed = {a.lower(): a for a in table.approaches}
        for synchro, name in count.names.items():
            if name.lower() not in printed:
                raise Stop(f"{count.file}: approach '{name}' (FILE_{synchro} in the site "
                           f"index) is not in this file. It has: {', '.join(table.approaches)}.")
        known = {n.lower() for n in count.names.values()}
        for low, name in printed.items():
            if low not in known:
                raise Stop(f"{count.file}: the file has an approach '{name}' that the site "
                           f"index does not list for {count.number}.")
    to_synchro = {n.lower(): a for a, n in count.names.items()}

    def add_up(tables, codes, by_movement=True):
        out = {t: defaultdict(int) for t in tables[0].data}
        for table in tables:
            for t, cells in table.data.items():
                for (name, code), n in cells.items():
                    if code in codes:
                        approach = to_synchro[name.lower()]
                        out[t][approach + code if by_movement else approach] += n
        return out

    count.vehicles = add_up(vehicles, "LTRU")
    count.heavy = add_up(heavy, "LTRU")
    count.bikes = add_up([bikes], "LTRU") if bikes else None
    count.peds = add_up(peds, ("P", "CW", "CCW"), by_movement=False) if peds else None
    count.movements = {m for cells in count.vehicles.values() for m in cells}
    count.uturns_separate = any(m.endswith("U") for m in count.movements)

    # Cross-checks that deserve a look but do not stop the run.
    listed = as_date(count.row.get("COUNT_DATE", ""))
    if listed and count.date and listed != count.date:
        notes.append(f"{count.file} is dated {count.date:%m/%d/%Y} but the site index says "
                     f"{listed:%m/%d/%Y}.")
    for name, street in vehicles[0].streets.items():
        approach = to_synchro[name.lower()]
        expected, crossing = (count.ns, count.ew) if approach in ("NB", "SB") else (count.ew, count.ns)
        if street and crossing and same_name(street, crossing) and not same_name(street, expected):
            raise Stop(f"{count.file}: {name} is on '{street}' in the raw file, but the site index "
                       f"uses it as {approach} on '{expected}'. Check FILE_{approach}, EW_STREET "
                       f"and NS_STREET for {count.number}.")
        if street and expected and not same_name(street, expected):
            notes.append(f"{count.file}: {name} is on '{street}' in the raw file but on "
                         f"'{expected}' in the site index. Check the FILE_ columns.")


# ----------------------------------------------------------------------------
# Site index
# ----------------------------------------------------------------------------

def read_index(path):
    reader = csv.DictReader(io.StringIO(read_text(path), newline=""))
    needed = ["COUNT_NO", "RAW_FILE", "FORMAT", "NODE", "GROUP"] + [f"FILE_{a}" for a in APPROACHES]
    fields = [text(f).upper() for f in reader.fieldnames or []]
    missing = [n for n in needed if n not in fields]
    if missing:
        raise Stop(f"{path.name} is not a site index, or is missing column(s): {', '.join(missing)}. "
                   "The site index comes first on the command line, the client's file second.")
    counts = []
    for raw in reader:
        row = {text(k).upper(): text(v) for k, v in raw.items() if k is not None}
        if not any(row.values()):
            continue
        for name in needed[:5]:
            if not row[name]:
                raise Stop(f"{path.name}: {name} is blank for count "
                           f"'{row['COUNT_NO'] or row['RAW_FILE']}'.")
        if row["FORMAT"].upper() not in ("VIDEO", "BOARD"):
            raise Stop(f"{path.name}: FORMAT for {row['COUNT_NO']} is '{row['FORMAT']}'. "
                       "It must be VIDEO or BOARD.")
        names = [row[f"FILE_{a}"].lower() for a in APPROACHES if row[f"FILE_{a}"]]
        if not names or len(names) != len(set(names)):
            raise Stop(f"{path.name}: the FILE_ columns for {row['COUNT_NO']} are all blank, "
                       "or use the same approach name twice.")
        counts.append(Count(row))
    if not counts:
        raise Stop(f"{path.name} lists no counts.")
    for label, values in (("NODE", [c.node for c in counts]),
                          ("COUNT_NO", [c.number for c in counts]),
                          ("RAW_FILE", [c.file.lower() for c in counts])):
        twice = sorted({v for v in values if values.count(v) > 1})
        if twice:
            raise Stop(f"{path.name}: {label} {', '.join(twice)} is listed more than once.")
    return counts


def job_number(counts, given):
    if given:
        job = given.strip()
    else:
        jobs = {c.number.rsplit("-", 1)[0] for c in counts}
        if len(jobs) != 1:
            raise Stop("The job number cannot be told from COUNT_NO in the site index. "
                       "Add it to the command line, for example:  --job 26-118")
        job = jobs.pop()
    if not job or re.search(r'[\\/:*?"<>|]', job):
        raise Stop(f"'{job}' cannot be used as a job number in a file name.")
    return job


# ----------------------------------------------------------------------------
# Client's UTDF file
# ----------------------------------------------------------------------------

class Network:
    """The client's file held line by line, so that everything we do not
    overwrite goes back exactly as received, down to the line endings."""

    def __init__(self, path):
        self.name = path.name
        self.lines = read_bytes(path).decode("latin-1").split("\n")
        self.at, self.columns, self.nodes = {}, {}, set()
        section = ""
        for i, line in enumerate(self.lines):
            fields = [f.strip().strip('"') for f in line.split(",")]
            first = fields[0]
            if i == 0 and first.startswith("\u00ef\u00bb\u00bf"):
                first = first[3:]
            if first.startswith("["):
                section = first.strip("[]").lower()
            elif first.upper() in ("RECORDNAME", "INTID"):
                self.columns[section] = {f.upper(): c for c, f in enumerate(fields) if f}
            elif section == "nodes" and first and "nodes" in self.columns:
                self.nodes.add(first)
            elif section in ("links", "lanes") and section in self.columns and len(fields) > 1:
                key = (section, first.lower(), fields[self.columns[section].get("INTID", 1)])
                if key in self.at:
                    raise Stop(f"{self.name}: the {first} record for node {key[2]} appears "
                               f"twice in [{section.title()}].")
                self.at[key] = i
        for name in ("nodes", "links", "lanes"):
            if name not in self.columns:
                raise Stop(f"{self.name}: section [{name.title()}] was not found. This does not "
                           "look like a full UTDF export. The site index comes first on the "
                           "command line, the client's file second.")

    def get(self, section, record, node, column):
        i = self.at.get((section, record.lower(), node))
        c = self.columns[section].get(column)
        if i is None or c is None:
            return ""
        fields = self.lines[i].split(",")
        return fields[c].strip().strip('"') if c < len(fields) else ""

    def movements(self, node):
        return [m for m in MOVEMENTS if self.get("lanes", "Volume", node, m)]

    def check_node(self, count):
        if count.node not in self.nodes:
            raise Stop(f"Node {count.node} (count {count.number}) is not in the client's "
                       f"network, {self.name}.")
        for record in RECORDS:
            if ("lanes", record.lower(), count.node) not in self.at:
                raise Stop(f"{self.name}: node {count.node} has no {record} record in [Lanes].")
        for column in self.columns["lanes"]:
            if column not in MOVEMENTS + ["RECORDNAME", "INTID", "PED", "HOLD"] \
                    and self.get("lanes", "Volume", count.node, column):
                raise Stop(f"{self.name}: node {count.node} has a volume under '{column}'. The "
                           "script handles NB, SB, EB and WB left, through and right only.")
        uncounted = [m for m in self.movements(count.node) if m not in count.movements]
        if uncounted:
            raise Stop(f"The client's network has {', '.join(uncounted)} at node {count.node} "
                       f"but {count.file} has no count for it. Check the node number and the "
                       "FILE_ columns in the site index.")

    def with_values(self, values):
        """The whole file as bytes with {(record, node, movement): text} put in."""
        lines = list(self.lines)
        by_line = defaultdict(dict)
        for (record, node, movement), value in values.items():
            by_line[self.at[("lanes", record.lower(), node)]][self.columns["lanes"][movement]] = value
        for i, changes in by_line.items():
            ending = "\r" if lines[i].endswith("\r") else ""
            fields = lines[i].rstrip("\r").split(",")
            fields += [""] * (max(changes) + 1 - len(fields))
            for c, value in changes.items():
                fields[c] = value
            lines[i] = ",".join(fields) + ending
        return "\n".join(lines).encode("latin-1")


# ----------------------------------------------------------------------------
# DP-07 calculations
# ----------------------------------------------------------------------------

def find_peak(counts, period, what):
    """Start of the four consecutive intervals with the highest entering volume
    summed over counts, using intervals present in all of them. Ties: earlier."""
    shared = set.intersection(*(set(c.vehicles) for c in counts))
    best = None
    for start in sorted(t for t in shared if period_of(t) == period):
        hour = [start + i * QUARTER for i in range(4)]
        if not all(t in shared and period_of(t) == period for t in hour):
            continue
        volume = sum(c.total(t) for c in counts for t in hour)
        if best is None or volume > best[0]:
            best = (volume, start)
    if best is None:
        raise Stop(f"{what}: there is no {period} hour of four consecutive 15-minute "
                   "intervals counted at every intersection.")
    return best[1]


def volume_and_phf(count, start):
    """Entering volume in the hour, and PHF in hundredths."""
    quarters = [count.total(start + i * QUARTER) for i in range(4)]
    if not sum(quarters):
        raise Stop(f"{count.file}: no vehicles were counted from {hour_text(start)}, so there "
                   "is no peak hour factor.")
    return sum(quarters), half_up(sum(quarters), 4 * max(quarters), 2)


def movement_values(count, start, network, period, notes):
    """The DP-07 section 3 values for every movement in the client's network."""
    present = network.movements(count.node)
    volume = {m: count.hour(start, count.vehicles, m) for m in present}
    heavy = {m: count.hour(start, count.heavy, m) for m in present}
    for m in sorted(count.movements - set(present)):
        v, h = (count.hour(start, s, m) for s in (count.vehicles, count.heavy))
        target = None
        if m.endswith("U"):
            target = next((m[:2] + t for t in "LT" if m[:2] + t in present), None)
        if target:
            volume[target] += v
            heavy[target] += h
        elif v:
            notes.append(f"{period}: {v} vehicle(s) counted on {m} at node {count.node} were left "
                         "out. The client's network has no such movement.")
    rows = []
    for m in present:
        peds = bikes = None
        if m[2] != "T":
            crosswalk = EXIT_CROSSWALK[m]
            if count.peds is not None and crosswalk in count.names:
                peds = count.hour(start, count.peds, crosswalk)
            else:
                peds = "not counted"
                if count.peds is not None:
                    notes.append(f"{period}: no pedestrian count for the crosswalk that {m} crosses "
                                 f"at node {count.node}. The client's value was left in place.")
        if m[2] == "R":
            bikes = "not counted" if count.bikes is None else \
                count.hour(start, count.bikes, m[:2] + "T")
        percent = half_up(100 * heavy[m], volume[m]) if volume[m] else 2
        rows.append({"movement": m, "volume": volume[m], "heavy": heavy[m],
                     "percent": percent, "peds": peds, "bikes": bikes})
    return rows


def link_rows(counts, network, peaks, period):
    rows = []
    
    def approach_from(node, upstream):
        return [a for a in APPROACHES if network.get("links", "Up ID", node, a) == upstream]

    for i, first in enumerate(counts):
        for second in counts[i + 1:]:
            if first.group != second.group:
                continue
            for up, down in ((first, second), (second, first)):
                arrive = approach_from(down.node, up.node)
                if not arrive:
                    continue
                start = peaks[(up.group, period)]
                onto = [m for m in MOVEMENTS
                        if network.get("lanes", "Dest Node", up.node, m) == down.node]
                onto += [a + "U" for a in approach_from(up.node, down.node)]
                departing = sum(up.hour(start, up.vehicles, m) for m in onto)
                arriving = sum(down.hour(start, down.vehicles, a + t)
                               for a in arrive for t in "LTRU")
                rows.append({"up": up, "down": down, "start": start,
                             "approach": arrive[0], "departing": departing,
                             "arriving": arriving, "difference": arriving - departing})
    return rows


# ----------------------------------------------------------------------------
# Summary workbook
# ----------------------------------------------------------------------------

BLUE = PatternFill("solid", fgColor="1F3864")
AMBER = PatternFill("solid", fgColor="FFE699")
EDGE = Border(bottom=Side(style="thin", color="D9D9D9"))
WHOLE, TWO, ONE, SIGNED = "#,##0", "0.00", "+0.0;-0.0;0.0", "+#,##0;-#,##0;0"


def write_tab(book, name, title, columns, rows, notes, flag=None):
    """columns = [(heading, width, number format or None for text)]"""
    sheet = book.create_sheet(name)
    sheet["A1"] = title
    sheet["A1"].font = Font(name="Calibri", bold=True, size=13)
    head = 3
    for c, (heading, width, _) in enumerate(columns, 1):
        cell = sheet.cell(head, c, heading)
        cell.font = Font(name="Calibri", bold=True, color="FFFFFF")
        cell.fill = BLUE
        cell.alignment = Alignment(wrap_text=True, horizontal="center", vertical="center")
        sheet.column_dimensions[get_column_letter(c)].width = width
    sheet.row_dimensions[head].height = 48
    for r, row in enumerate(rows, head + 1):
        for c, value in enumerate(row, 1):
            cell = sheet.cell(r, c, value)
            cell.border = EDGE
            fmt = columns[c - 1][2]
            if fmt:
                cell.number_format = fmt
            # names and hours left, labels, node numbers and PHF centered, counts right
            side = "left" if columns[c - 1][1] >= 20 else "center" if fmt in (None, "0", TWO) else "right"
            cell.alignment = Alignment(horizontal=side)
            if flag and flag in row:
                cell.fill = AMBER
    last = head + len(rows)
    for n, note in enumerate(notes, last + 2):
        cell = sheet.cell(n, 1, note)
        cell.font = Font(name="Calibri", italic=True, color="595959")
        cell.alignment = Alignment(wrap_text=True, vertical="top")
        sheet.merge_cells(start_row=n, start_column=1, end_row=n, end_column=len(columns))
        width = sum(w for _, w, _ in columns)
        sheet.row_dimensions[n].height = 15 * (1 + int(len(note) * 1.05 // width))
    sheet.freeze_panes = sheet.cell(head + 1, 1)
    sheet.auto_filter.ref = f"A{head}:{get_column_letter(len(columns))}{last}"
    sheet.sheet_view.showGridLines = False
    sheet.page_setup.orientation = "landscape"
    sheet.page_setup.fitToWidth, sheet.page_setup.fitToHeight = 1, 0
    sheet.sheet_properties.pageSetUpPr.fitToPage = True
    sheet.print_title_rows = f"{head}:{head}"


def build_workbook(job, network, counts, peak_rows, movement_rows, links, notes):
    book = openpyxl.Workbook()
    book.remove(book.active)
    write_tab(
        book, "Peak Hours", f"Job {job} - Peak hours",
        [("Period", 8, None), ("Count no.", 12, None), ("Node", 7, "0"),
         ("E-W street", 20, None), ("N-S street", 20, None), ("Group", 8, None),
         ("Group peak hour", 20, None), ("Entering volume, group peak hour", 14, WHOLE),
         ("PHF, group peak hour", 13, TWO), ("Own peak hour", 20, None),
         ("Entering volume, own peak hour", 14, WHOLE), ("PHF, own peak hour", 13, TWO)],
        peak_rows,
        ["Motor vehicles only. The values in the client's AM and PM files are for the group peak "
         "hour. The own peak hour uses every interval counted at that intersection and appears "
         "only in this workbook.",
         f"Client's network file: {network.name}"] + [f"Look at: {n}" for n in notes])
    write_tab(
        book, "Movements", f"Job {job} - Movements in the group peak hour",
        [("Period", 8, None), ("Count no.", 12, None), ("Node", 7, "0"),
         ("Intersection", 38, None), ("Group peak hour", 20, None), ("Movement", 12, None),
         ("Volume", 10, WHOLE), ("Heavy vehicles", 10, WHOLE), ("Heavy vehicle percent", 10, WHOLE),
         ("Conflicting pedestrians", 13, WHOLE), ("Bicycles", 13, WHOLE)],
        movement_rows,
        ["U-turns are included in the left turn, or in the through movement where the approach has "
         "no left turn. Heavy vehicle percent is 2 where the volume is zero.",
         "Conflicting pedestrians apply to left and right turns. Bicycles are the through bicycles "
         "on the approach and apply to right turns. Cells are blank where the value does not "
         "apply."])
    link_notes = ["Difference = arriving minus departing. A positive difference means vehicles joined "
                  "the link between the two counts. CHECK = more than 10 percent either way. Volumes "
                  "are not adjusted."]
    linked = {r["up"].number for _, r in links}
    for c in counts:
        if not c.uturns_separate and c.number in linked:
            link_notes.append(
                f"Node {c.node} ({c.ns}): U-turns were not recorded separately from left turns, so "
                f"U-turns back onto the link are missing from the vehicles departing node {c.node}.")
    table = []
    for period, r in links:
        up, down = r["up"], r["down"]
        percent = half_up(100 * r["difference"], r["departing"], 1) / 10 if r["departing"] else None
        off = 10 * abs(r["difference"]) > r["departing"]
        table.append([period, hour_text(r["start"]), up.group, number_or_text(up.node), up.ns,
                      number_or_text(down.node), down.ns, r["approach"], short_date(up),
                      short_date(down), r["departing"], r["arriving"], r["difference"], percent,
                      "CHECK" if off else ""])
    write_tab(
        book, "Link Check", f"Job {job} - Link check, group peak hour",
        [("Period", 8, None), ("Group peak hour", 20, None), ("Group", 8, None),
         ("Upstream node", 13, "0"), ("Upstream cross street", 22, None),
         ("Downstream node", 14, "0"), ("Downstream cross street", 22, None),
         ("Direction", 11, None), ("Upstream count date", 14, None),
         ("Downstream count date", 14, None), ("Vehicles departing upstream", 14, WHOLE),
         ("Vehicles arriving downstream", 14, WHOLE), ("Difference", 12, SIGNED),
         ("Difference, percent of departing", 13, ONE), ("Mark", 10, None)],
        table, link_notes, flag="CHECK")
    stream = io.BytesIO()
    book.save(stream)
    return stream.getvalue(), table


def number_or_text(node):
    return int(node) if node.isdigit() else node


def short_date(count):
    return f"{count.date.month}/{count.date.day}/{count.date.year}" if count.date else ""


# ----------------------------------------------------------------------------
# Run
# ----------------------------------------------------------------------------

def save_all(files, folder):
    """Write every file under a temporary name first, so that a locked file
    cannot leave a half-finished set behind."""
    waiting = []
    try:
        folder.mkdir(parents=True, exist_ok=True)
        for name in files:                      # open in Excel = cannot be replaced
            if (folder / name).exists():
                with open(folder / name, "r+b"):
                    pass
        for name, data in files.items():
            temporary = folder / (name + ".tmp")
            waiting.append(temporary)
            temporary.write_bytes(data)
        for name in files:
            os.replace(folder / (name + ".tmp"), folder / name)
    except OSError as error:
        raise Stop(f"The files could not be saved in {folder}. If one of them is open in Excel, "
                   f"close it and run again. ({error.strerror})")
    finally:
        for temporary in waiting:
            temporary.unlink(missing_ok=True)


def run(args):
    index, network_path = Path(args.site_index), Path(args.client_file)
    counts = read_index(index)
    job = job_number(counts, args.job)
    raw_folder = Path(args.raw) if args.raw else index.parent
    out = Path(args.out) if args.out else index.parent / "output"
    names = [f"{job}_AM.csv", f"{job}_PM.csv", f"{job}_peak_summary.xlsx"]
    inputs = [p.resolve() for p in (index, network_path, *(raw_folder / c.file for c in counts))]
    if any((out / n).resolve() in inputs for n in names):
        raise Stop("The output would overwrite one of the input files. Use --out to choose "
                   "another folder.")

    network = Network(network_path)
    missing = [c.file for c in counts if not (raw_folder / c.file).is_file()]
    if missing:
        raise Stop(f"Raw count file(s) not found in {raw_folder.resolve()}:\n    "
                   + "\n    ".join(missing))

    problems, notes = [], []
    for count in counts:
        load_count(count, raw_folder, problems, notes)
    if problems:
        shown = problems[:12]
        if len(problems) > 12:
            shown.append(f"... and {len(problems) - 12} more.")
        raise Stop("Counts do not agree with the printed totals:\n    " + "\n    ".join(shown))
    for count in counts:
        network.check_node(count)
        for a in count.names:
            theirs = network.get("links", "Name", count.node, a)
            ours = count.ns if a in ("NB", "SB") else count.ew
            if theirs and ours and not same_name(theirs, ours):
                notes.append(f"Node {count.node} {a} is '{theirs}' in the client's network but "
                             f"'{ours}' in the site index. Check the node number.")

    groups = defaultdict(list)
    for count in counts:
        groups[count.group].append(count)
    peaks = {(g, p): find_peak(members, p, f"Group {g}")
             for g, members in groups.items() for p in PERIODS}

    files, peak_rows, movement_rows, links = {}, [], [], []
    for period in PERIODS:
        values = {}
        for count in counts:
            start = peaks[(count.group, period)]
            volume, phf = volume_and_phf(count, start)
            own = find_peak([count], period, count.file)
            own_volume, own_phf = volume_and_phf(count, own)
            node = number_or_text(count.node)
            peak_rows.append([period, count.number, node, count.ew, count.ns, count.group,
                              hour_text(start), volume, phf / 100, hour_text(own), own_volume,
                              own_phf / 100])
            for m in movement_values(count, start, network, period, notes):
                key = (count.node, m["movement"])
                values[("Volume", *key)] = str(m["volume"])
                values[("PHF", *key)] = f"{phf // 100}.{phf % 100:02d}"
                values[("HeavyVehicles", *key)] = str(m["percent"])
                for record, value in (("Peds", m["peds"]), ("Bicycles", m["bikes"])):
                    if isinstance(value, int):
                        values[(record, *key)] = str(value)
                movement_rows.append([period, count.number, node, count.title, hour_text(start),
                                      m["movement"], m["volume"], m["heavy"], m["percent"],
                                      m["peds"], m["bikes"]])
        files[f"{job}_{period}.csv"] = network.with_values(values)
        links += [(period, r) for r in link_rows(counts, network, peaks, period)]
    files[names[2]], link_table = build_workbook(job, network, counts, peak_rows, movement_rows,
                                                 links, notes)
    save_all(files, out)

    print(f"DONE. Job {job}: {len(counts)} counts read, all printed totals agree.\n")
    for (group, period), start in sorted(peaks.items()):
        print(f"  Group {group} {period} peak hour: {hour_text(start)}")
    print(f"\nWritten to {out.resolve()}:")
    for name in names:
        print(f"  {name}")
    marked = [r for r in link_table if r[-1]]
    for r in marked:
        notes.append(f"Link Check, {r[0]}: node {r[3]} to node {r[5]}, {r[10]:,} departing, "
                     f"{r[11]:,} arriving" + (f" ({r[13]:+.1f} percent)." if r[13] is not None else "."))
    if notes:
        print("\nLOOK AT THESE BEFORE SENDING:")
        for note in notes:
            print(f"  - {note}")


def main():
    parser = argparse.ArgumentParser(
        description="Put peak-hour counts into a client's Synchro UTDF file (DP-07).",
        epilog="Full instructions are in the comment block at the top of this script.")
    parser.add_argument("site_index", help="our site index, for example 26-118_site_index.csv")
    parser.add_argument("client_file", help="the client's UTDF export (.csv)")
    parser.add_argument("--out", help="folder for the finished files (default: output, beside the index)")
    parser.add_argument("--raw", help="folder with the raw count files (default: beside the index)")
    parser.add_argument("--job", help="job number for the file names (default: from COUNT_NO)")
    args = parser.parse_args()
    for stream in (sys.stdout, sys.stderr):         # odd characters must not stop the run
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="replace")
    try:
        run(args)
    except Stop as problem:
        sys.exit(f"STOPPED. No files were written by this run.\n\n  {problem}\n")
    except Exception as error:                      # nothing below should reach the user raw
        line = error.__traceback__
        while line.tb_next:
            line = line.tb_next
        sys.exit("STOPPED. No files were written by this run.\n\n  The script met something it was not "
                 f"built for.\n  Pass this on to whoever looks after the script: "
                 f"{type(error).__name__}: {error} (line {line.tb_lineno})\n")


if __name__ == "__main__":
    main()
