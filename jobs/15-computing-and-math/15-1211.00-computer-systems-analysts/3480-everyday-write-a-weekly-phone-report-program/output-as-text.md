# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## phone\_report.py

[Open the file](output/phone_report.py) · Python code, 34 KB

```
# =============================================================================
#  HOMEOWNER SERVICES WEEKLY PHONE REPORT
#  Calico Basin Community Management
#
#  Makes one Excel workbook for one week, Monday through Sunday, Las Vegas time,
#  as set out in "Homeowner Services Weekly Phone Report: Requirements", v1.2.
#
#  HOW TO RUN IT (on the reporting PC, each Monday)
#
#  1. Get the phone system export.
#       - Sign in to the Halden Administration Console and open
#         Reports > Call Detail > Export.
#       - First day:  the Monday that began the week you are reporting on.
#       - Last day:   the Monday AFTER that week. This may be today.
#         (The console works in UTC days. Without the second Monday, the end of
#         the week is missing and this program will refuse the file.)
#       - Leave Layout at 6.2. Choose Create file, then get it from Downloads.
#
#  2. Put three files in one folder: this program, the export, and the current
#     Phone_Setup_List.xlsx from IT.
#
#  3. Open that folder in File Explorer. Click the address bar, type  cmd  and
#     press Enter. A black window opens.
#
#  4. Type one command and press Enter. It has the export, then the setup list,
#     then the date of the Monday that began the week:
#
#       py phone_report.py CDR_CBCM01_20260413_20260420.txt Phone_Setup_List.xlsx 2026-04-13
#
#     Change the export name and the date each week. If a file name contains
#     spaces, put quotation marks around it. If Windows does not know "py",
#     type "python" instead.
#
#  5. The window says REPORT SAVED and gives the file name, for example
#     Phone_Report_2026-04-13.xlsx. It is in the same folder. If you run the
#     same week again, the new report replaces the old one.
#
#  IF IT SAYS "NO REPORT WAS PRODUCED"
#     Read the reason under it. The usual ones are an interrupted download or the
#     wrong last day (export again, step 1), a date that is not a Monday, or the
#     report still being open in Excel (close it and run the command again).
#
#  IF IT SAYS "PLEASE NOTE"
#     The report was made, but the export has a number that is not in the phone
#     setup list. The report shows the number in place of a name. Ask IT to add
#     it to the list, then run the command again.
#
#  Nothing in this program needs to be changed from week to week. Names of
#  queues, representatives and communities come from the phone setup list.
#
#  For IT: needs Python 3.12, openpyxl 3.1 and tzdata. It does not use pandas
#  or the internet. Field names follow Halden guide HV62-REF-014, Rev. C.
# =============================================================================

import os
import re
import sys
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

# ---- Definitions agreed by the managers on April 14, 2026 (requirements, 3) ----
SHORT_HANGUP_MS = 10_000        # hung up after waiting less than this
SERVICE_LEVEL_MS = 60_000       # answered within this
SERVICE_LEVEL_TARGET = 0.80     # this or more
ABANDONED_RATE_TARGET = 0.05    # this or less

TIME_ZONE = "America/Los_Angeles"           # Las Vegas
ORGANIZATION = "Calico Basin Community Management, Homeowner Services"
OPEN_HOURS = range(8, 18)       # rows always shown on By Hour: 8 a.m. to 5 p.m.
DAYS_SHOWN = 6                  # Monday through Saturday

EXAMPLE = ("py phone_report.py CDR_CBCM01_20260413_20260420.txt "
           "Phone_Setup_List.xlsx 2026-04-13")


class CannotReport(Exception):
    """A reason to stop. The text is shown to the person running the program."""


# =============================================================================
#  Reading the phone system export
# =============================================================================

# Fewest fields each record may have. Halden may add fields at the end later.
MIN_FIELDS = {"H": 8, "C": 12, "Q": 11, "A": 15, "M": 5, "T": 6}


def parse_utc(text):
    """Halden time, YYYYMMDDhhmmss.fff in UTC."""
    return datetime.strptime(text, "%Y%m%d%H%M%S.%f").replace(tzinfo=timezone.utc)


def read_export(path):
    """Check that the export is whole. Return its header and its records by type."""
    try:
        with open(path, encoding="ascii", errors="replace") as f:
            lines = f.read().splitlines()
    except FileNotFoundError:
        raise CannotReport(f"The phone system export was not found:\n  {path}\n"
                           "Check the name and the folder.")
    except OSError as err:
        raise CannotReport(f"The phone system export could not be opened:\n  {path}\n  {err}")

    while lines and not lines[-1].strip():
        lines.pop()
    again = "Please export the week again and use the new file."

    rows = [line.split("|") for line in lines]
    if not rows or rows[0][:2] != ["H", "CDR"] or len(rows[0]) < MIN_FIELDS["H"]:
        raise CannotReport("The first file named is not a Halden call detail export.\n"
                           "The export comes first in the command, then the setup list, "
                           "then the date.")
    header = rows[0]
    layout = re.match(r"(\d+)\.(\d+)", header[2])
    if not layout or (int(layout[1]), int(layout[2])) < (6, 2) or header[7] != "UTC":
        raise CannotReport(f"The export uses layout {header[2]}, time base {header[7]}. "
                           "This program needs layout 6.2 in UTC.\n"
                           "Please export again with Layout set to 6.2.")

    trailer = rows[-1]
    if trailer[0] != "T" or len(trailer) < MIN_FIELDS["T"]:
        raise CannotReport("The export is incomplete: its last line is missing. "
                           "The download was probably interrupted.\n" + again)

    body = rows[1:-1]
    found = Counter(r[0] for r in body)
    counts = [len(body), found["C"], found["Q"], found["A"], found["M"]]
    if [c.strip() for c in trailer[1:6]] != [str(n) for n in counts]:
        raise CannotReport(
            "The export is incomplete: the number of records in it does not match the "
            "count on its last line.\n"
            f"  Count on last line (all, C, Q, A, M): {', '.join(trailer[1:6])}\n"
            f"  Records in the file:                  {', '.join(map(str, counts))}\n" + again)

    records = defaultdict(list)
    for number, r in enumerate(body, start=2):
        if len(r) < MIN_FIELDS.get(r[0], 1):
            raise CannotReport(f"Line {number} of the export is damaged.\n" + again)
        records[r[0]].append(r)
    return header, records


def check_coverage(header, monday, week_start, week_end):
    """The export must hold everything up to midnight Sunday, Las Vegas time."""
    try:
        first = datetime.strptime(header[4], "%Y%m%d").date()
        last = datetime.strptime(header[5], "%Y%m%d").date()
        created = parse_utc(header[6])
    except ValueError:
        raise CannotReport("The first line of the export is damaged. Please export again.")
    need_first = week_start.astimezone(timezone.utc).date()
    need_last = (week_end.astimezone(timezone.utc) - timedelta(microseconds=1)).date()
    if first > need_first or last < need_last:
        raise CannotReport(
            f"The export does not cover the whole week of {long_date(monday)}.\n"
            f"  It runs from     {long_date(first)} through {long_date(last)}.\n"
            f"  It must run from {long_date(need_first)} through {long_date(need_last)}, "
            "because the console works in UTC days.\n"
            "Check the date you typed, or export again with those days.")
    if created < week_end:
        when = created.astimezone(week_end.tzinfo)
        raise CannotReport(
            "The export was made before the week was over, so it does not cover the whole week.\n"
            f"  Week of {long_date(monday)}. Export made {long_date(when.date())} at "
            f"{when:%H:%M}, Las Vegas time.\n"
            "Please export again and use the new file.")


# =============================================================================
#  Reading the phone setup list
# =============================================================================

def id_text(value):
    """410, 410.0, '410 ' and '702-555-0140' all become plain digits."""
    if value is None:
        return ""
    if isinstance(value, float) and value.is_integer():
        value = int(value)
    return re.sub(r"[\s().+-]", "", str(value))


def read_setup_list(path):
    """Return (weekly queues in list order, other queues, representatives, communities)."""
    try:
        book = load_workbook(path, data_only=True)
    except FileNotFoundError:
        raise CannotReport(f"The phone setup list was not found:\n  {path}\n"
                           "Check the name and the folder.")
    except Exception as err:
        raise CannotReport(f"The phone setup list could not be opened as an Excel workbook:\n"
                           f"  {path}\n  {err}")

    def table(sheet, *columns):
        if sheet not in book.sheetnames:
            raise CannotReport(f'The phone setup list has no sheet named "{sheet}".')
        rows = list(book[sheet].iter_rows(values_only=True))
        for at, row in enumerate(rows):
            heads = [str(v).strip().lower() if v is not None else "" for v in row]
            if all(c.lower() in heads for c in columns):
                where = [heads.index(c.lower()) for c in columns]
                return [[r[i] for i in where] for r in rows[at + 1:] if id_text(r[where[0]])]
        raise CannotReport(f'The "{sheet}" sheet of the phone setup list must have these '
                           f"column headings: {', '.join(columns)}.")

    def named(value, number):
        return str(value).strip() if value is not None and str(value).strip() else number

    weekly, others = {}, {}
    for number, name, flag in table("Queues", "Queue ID", "Queue name", "Weekly report"):
        group = weekly if str(flag or "").strip().upper() in ("Y", "YES") else others
        group[id_text(number)] = named(name, id_text(number))
    if not weekly:
        raise CannotReport('No queue is marked "Y" under Weekly report in the phone setup list.')
    people = {id_text(n): named(name, id_text(n))
              for n, name in table("Agents", "Agent login", "Name")}
    communities = {ten_digits(id_text(n)): named(name, phone(id_text(n)))
                   for n, name in table("Lines", "Number", "Community")}
    return weekly, others, people, communities


# =============================================================================
#  Telephone numbers, rounding and dates
# =============================================================================

def ten_digits(number):
    """Drop a leading 1, which outbound numbers may or may not have."""
    return number[1:] if len(number) == 11 and number.startswith("1") else number


def phone(number):
    n = ten_digits(number)
    return f"{n[:3]}-{n[3:6]}-{n[6:]}" if len(n) == 10 and n.isdigit() else number


def round_half_up(total, count=1):
    """Whole number nearest to total / count, without floating-point error."""
    return (2 * total + count) // (2 * count)


def averages_that_add_up(parts, count):
    """Average each part in whole seconds so that the parts add up to the rounded average
    of their sum. Any odd second goes to the part with the largest fraction."""
    whole = [p // count for p in parts]
    spare = round_half_up(sum(parts), count) - sum(whole)
    for i in sorted(range(len(parts)), key=lambda i: -(parts[i] % count))[:spare]:
        whole[i] += 1
    return whole


def long_date(d):
    return f"{d:%A}, {d:%B} {d.day}, {d.year}"


def short_date(d):
    return f"{d:%a} {d:%b} {d.day}"


def hour_name(h):
    return f"{(h - 1) % 12 + 1}:00 {'a.m.' if h < 12 else 'p.m.'}"


# =============================================================================
#  Turning records into calls
# =============================================================================

class Visit:
    """One wait, from joining a queue until it is answered or ends. This is what the
    report counts as a call. Queue stays linked by roll-over are one visit; a transfer
    starts a new one."""

    def __init__(self, call, queue, joined):
        self.call = call            # the C record
        self.queue = queue          # the queue the homeowner first waited in
        self.joined = joined        # Las Vegas time
        self.left = None
        self.wait_ms = 0
        self.code = None            # XCODE of the last queue stay
        self.attempts = []          # A records: each time it rang at a representative
        self.answer = None          # the A record of the representative who answered

    @property
    def outcome(self):
        if self.code == "ABN":
            return "short" if self.wait_ms < SHORT_HANGUP_MS else "abandoned"
        return {"ANS": "answered", "CLS": "abandoned", "VMX": "voicemail"}[self.code]

    @property
    def offered(self):
        return self.outcome != "short"

    @property
    def in_service_level(self):
        return self.outcome == "answered" and self.wait_ms <= SERVICE_LEVEL_MS


def build_visits(records, tz, week_start, week_end, other_queues):
    """Every visit that began in the week, in a weekly queue or in a queue the setup list
    does not mention. Queues listed but not marked Y are left out."""
    calls = {r[1]: r for r in records["C"] if r[2] == "F"}

    # A call in progress at 00:00 UTC is written twice: an interim set (P) and later a
    # full final set (F). Only final sets are counted. An interim set without a final set
    # is a call that was still going on when the export was made.
    for r in records["Q"]:
        if (r[2] == "P" and r[1] not in calls and r[4] not in other_queues
                and week_start <= parse_utc(r[6]) < week_end):
            raise CannotReport(
                "The export is incomplete: a call from this week was still in progress when "
                f"it was made (call {r[1]}).\nPlease export the week again and use the new file.")

    attempts = defaultdict(list)
    for r in records["A"]:
        if r[2] == "F" and r[4]:            # no QSEQ: did not come from a queue
            attempts[r[1], int(r[4])].append(r)
    stays = defaultdict(dict)
    for r in records["Q"]:
        if r[2] == "F":
            stays[r[1]][int(r[3])] = r

    visits = []
    for call_id, by_seq in stays.items():
        visit = None
        of_call = []
        for seq in sorted(by_seq):
            r = by_seq[seq]
            if r[5] != "OVF" or visit is None:
                visit = Visit(calls[call_id], r[4], parse_utc(r[6]).astimezone(tz))
                of_call.append(visit)
            visit.wait_ms += int(r[8])
            visit.left = parse_utc(r[7])
            visit.code = r[10]
            visit.attempts += attempts[call_id, seq]
        visits += of_call

    kept = [v for v in visits
            if week_start <= v.joined < week_end and v.queue not in other_queues]
    for v in kept:
        if v.code not in ("ANS", "ABN", "CLS", "VMX"):
            raise CannotReport(f'Call {v.call[1]} ended in a way this program does not know '
                               f'(code "{v.code}"). Please ask IT to look at it.')
        picked_up = [a for a in v.attempts if a[14] == "ANS"]
        if len(picked_up) != (1 if v.code == "ANS" else 0):
            raise CannotReport(f"The queue and representative records for call {v.call[1]} do "
                               "not agree. Please export again. If it happens twice, ask IT.")
        v.answer = picked_up[0] if picked_up else None
    return kept


# =============================================================================
#  The figures for each sheet
# =============================================================================

def talk_hold_wrap(visit):
    """Seconds. Halden's TALK_S includes hold, so hold is taken out of it here."""
    talk, hold, wrap = (int(visit.answer[i]) for i in (11, 12, 13))
    return talk - hold, hold, wrap


def summary_row(visits):
    n = Counter(v.outcome for v in visits)
    offered = [v for v in visits if v.offered]
    answered = [v for v in visits if v.outcome == "answered"]
    return {
        "offered": len(offered),
        "answered": n["answered"], "abandoned": n["abandoned"],
        "voicemail": n["voicemail"], "short": n["short"],
        "service": service_level(visits),
        "abandoned_rate": n["abandoned"] / len(offered) if offered else None,
        "avg_wait": (round_half_up(sum(v.wait_ms for v in answered), 1000 * len(answered))
                     if answered else None),
        "longest": (round_half_up(max(v.wait_ms for v in offered), 1000) if offered else None),
        "handling": (round_half_up(sum(sum(talk_hold_wrap(v)) for v in answered), len(answered))
                     if answered else None),
    }


def service_level(visits):
    offered = [v for v in visits if v.offered]
    return sum(v.in_service_level for v in offered) / len(offered) if offered else None


def representative_rows(visits, people):
    answered, missed, seen = defaultdict(list), Counter(), set()
    for v in visits:
        for a in v.attempts:
            seen.add(a[6])
            missed[a[6]] += a[14] == "RNA"
        if v.answer:
            answered[v.answer[6]].append(talk_hold_wrap(v))

    shared = Counter(people.get(login, login) for login in seen)

    def row(name, calls, missed_rings):
        if not calls:
            return [name, 0, missed_rings, None, None, None, None]
        parts = averages_that_add_up([sum(c[i] for c in calls) for i in range(3)], len(calls))
        return [name, len(calls), missed_rings, *parts, sum(parts)]

    rows = []
    for login in seen:
        name = people.get(login, login)
        if shared[name] > 1:                # two logins with one name in the setup list
            name = f"{name} {login}"
        rows.append(row(name, answered[login], missed[login]))
    rows.sort(key=lambda r: r[0].lower())
    team = row("Team", [c for calls in answered.values() for c in calls], sum(missed.values()))
    return rows, team


def callback_rows(visits, records, week_end):
    """Numbers that abandoned a call and have not been dealt with by the end of the week."""
    abandoned, settled = defaultdict(list), defaultdict(list)
    withheld = 0
    for v in visits:
        number = ten_digits(v.call[4])
        if v.outcome == "abandoned":
            if number.isdigit():
                abandoned[number].append(v)
            else:
                withheld += 1               # ANONYMOUS
        elif v.outcome in ("answered", "voicemail"):
            settled[number].append(v.joined)
    for r in records["C"]:                  # calls we placed that were answered
        if r[2] == "F" and r[3] == "O" and r[10] == "ANS":
            placed = parse_utc(r[6])
            if placed < week_end:
                settled[ten_digits(r[5])].append(placed)

    rows = []
    for number, calls in abandoned.items():
        last = max(calls, key=lambda v: v.joined)
        if not any(t > last.left for t in settled[number]):
            rows.append((number, last, len(calls), max(v.wait_ms for v in calls)))
    rows.sort(key=lambda r: r[1].joined, reverse=True)
    return rows, withheld


# =============================================================================
#  Writing the workbook
# =============================================================================

TIME, PERCENT, COUNT = "[m]:ss", "0.0%", "#,##0"
WHEN = 'ddd mmm d, h:mm AM/PM'
HEAD_FILL = PatternFill("solid", fgColor="1F3A4D")
TOTAL_FILL = PatternFill("solid", fgColor="E9EEF1")
MISS_FILL = PatternFill("solid", fgColor="F8CBAD")
MISS_COLOR = "9C0006"
LINE = Side(style="thin", color="BFC7CC")
BOX = Border(left=LINE, right=LINE, top=LINE, bottom=LINE)


def font(size=11, **more):
    return Font(name="Calibri", size=size, **more)


def seconds(value):
    """Excel keeps a time as a fraction of a day."""
    return None if value is None else value / 86400


class Sheet:
    def __init__(self, book, title, week, widths, landscape=False):
        self.ws = ws = book.create_sheet(title)
        self.row = 1
        for i, width in enumerate(widths, start=1):
            ws.column_dimensions[get_column_letter(i)].width = width
        self.columns = len(widths)
        self.text(ORGANIZATION, font(bold=True, size=14))
        self.text(f"Weekly Phone Report: {title}", font(bold=True, size=12))
        self.text(week)
        ws.row_dimensions[1].height, ws.row_dimensions[2].height = 20, 17
        self.row += 1

        ws.sheet_view.showGridLines = False
        ws.page_setup.paperSize = ws.PAPERSIZE_LETTER
        ws.page_setup.orientation = "landscape" if landscape else "portrait"
        ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 0
        ws.sheet_properties.pageSetUpPr.fitToPage = True
        ws.print_options.horizontalCentered = True
        ws.page_margins.left = ws.page_margins.right = 0.5
        ws.page_margins.top, ws.page_margins.bottom = 0.6, 0.7
        ws.oddFooter.left.text = title
        ws.oddFooter.right.text = "Page &P of &N"

    def text(self, words, style=None, lines=1):
        """A line of text across the width of the sheet."""
        self.ws.merge_cells(start_row=self.row, end_row=self.row,
                            start_column=1, end_column=self.columns)
        cell = self.ws.cell(self.row, 1, words)
        cell.font = style or font()
        cell.alignment = Alignment(wrap_text=True, vertical="top" if lines > 1 else "center")
        if lines > 1:
            self.ws.row_dimensions[self.row].height = 15 * lines + 2
        self.row += 1

    def heads(self, names, height=32, repeat=True, left=(1,)):
        for i, name in enumerate(names, start=1):
            cell = self.ws.cell(self.row, i, name)
            cell.font = font(bold=True, color="FFFFFF")
            cell.fill, cell.border = HEAD_FILL, BOX
            cell.alignment = Alignment(horizontal="left" if i in left else "center",
                                       vertical="center", wrap_text=True,
                                       indent=1 if i in left else 0)
        self.ws.row_dimensions[self.row].height = height
        if repeat:
            self.ws.print_title_rows = f"1:{self.row}"
            self.ws.freeze_panes = self.ws.cell(self.row + 1, 2)
        self.row += 1

    def line(self, values, formats, total=False, misses=(), left=(1,), bold_last=False):
        for i, (value, fmt) in enumerate(zip(values, formats), start=1):
            cell = self.ws.cell(self.row, i, value)
            cell.border = BOX
            if fmt:
                cell.number_format = fmt
            cell.alignment = Alignment(horizontal="left" if i in left else "right",
                                       vertical="center", indent=1 if i in left else 0)
            strong = total or (bold_last and i == len(values))
            cell.font = font(bold=strong)
            if strong:
                cell.fill = TOTAL_FILL
            if i in misses:
                cell.fill, cell.font = MISS_FILL, font(bold=True, color=MISS_COLOR)
        self.ws.row_dimensions[self.row].height = 17
        self.row += 1


def write_queue_summary(book, week, visits, queues):
    s = Sheet(book, "Queue Summary", week, [31, 10, 11, 12, 11, 9.5, 10, 12, 12, 10, 11],
              landscape=True)
    s.heads(["Queue", "Offered", "Answered", "Abandoned", "Voicemail", "Short hang-ups",
             "Service level", "Abandoned rate", "Average wait to answer", "Longest wait",
             "Average handling time"], height=48)
    formats = [None] + [COUNT] * 5 + [PERCENT] * 2 + [TIME] * 3

    def write(name, chosen, total=False):
        f = summary_row(chosen)
        misses = []
        if f["service"] is not None and f["service"] < SERVICE_LEVEL_TARGET:
            misses.append(7)
        if f["abandoned_rate"] is not None and f["abandoned_rate"] > ABANDONED_RATE_TARGET:
            misses.append(8)
        s.line([name, f["offered"], f["answered"], f["abandoned"], f["voicemail"], f["short"],
                f["service"], f["abandoned_rate"], seconds(f["avg_wait"]),
                seconds(f["longest"]), seconds(f["handling"])],
               formats, total=total, misses=misses)

    for number, name in queues.items():
        write(name, [v for v in visits if v.queue == number])
    words = {2: "two", 3: "three", 4: "four", 5: "five", 6: "six"}
    write(f"All {words.get(len(queues), len(queues))} queues", visits, total=True)
    s.row += 1
    s.text("Shaded figures miss the target. Service level: calls answered within 60 seconds, "
           "divided by calls offered; target 80% or more. Abandoned rate: abandoned divided by "
           "offered; target 5% or less.", lines=2)
    s.text("Short hang-ups (under 10 seconds) are left out of every other figure. A call that "
           "rolled over is counted once, in the queue the homeowner first waited in. A call a "
           "representative transferred to another queue counts as a new call there.", lines=2)
    return s


def write_by_hour(book, week, visits, monday):
    cells = defaultdict(list)
    for v in visits:
        if v.offered:
            cells[v.joined.hour, v.joined.weekday()].append(v)
    days = range(7 if any(d == 6 for _, d in cells) else DAYS_SHOWN)   # Sunday only if needed
    used = [h for h, _ in cells]
    hours = range(min([OPEN_HOURS[0], *used]), max([OPEN_HOURS[-1], *used]) + 1)

    names = ["Hour beginning"] + [short_date(monday + timedelta(days=d)).replace(" ", "\n", 1)
                                  for d in days]
    s = Sheet(book, "By Hour", week, [17] + [11.5] * (len(days) + 1))
    title = font(bold=True, size=12)
    s.text("Calls offered, all queues together", title)
    s.heads(names + ["Total"], repeat=False)
    formats = [None] + [COUNT] * (len(days) + 1)
    for h in hours:
        n = [len(cells[h, d]) or None for d in days]
        s.line([hour_name(h), *n, sum(filter(None, n)) or None], formats, bold_last=True)
    n = [sum(len(cells[h, d]) for h in hours) for d in days]
    s.line(["Total", *(x or None for x in n), sum(n)], formats, total=True)

    s.row += 1
    s.text("Service level, all queues together", title)
    s.heads(names, repeat=False)
    for h in hours:
        levels = [service_level(cells[h, d]) for d in days]
        s.line([hour_name(h), *levels], [None] + [PERCENT] * len(days),
               misses=[i for i, x in enumerate(levels, start=2)
                       if x is not None and x < SERVICE_LEVEL_TARGET])
    s.row += 1
    s.text("Shaded figures are below the 80% target. A blank means no calls were offered. Each "
           "call is in the hour the homeowner joined the queue.", lines=2)
    s.ws.print_title_rows = "1:3"
    s.ws.freeze_panes = "B4"


def write_representatives(book, week, visits, people):
    rows, team = representative_rows(visits, people)
    s = Sheet(book, "Representatives", week, [25] + [11.5] * 6)
    s.heads(["Representative", "Calls answered", "Missed rings", "Average talk",
             "Average hold", "Average wrap-up", "Average handling time"], height=48)
    formats = [None, COUNT, COUNT] + [TIME] * 4
    for row in [*rows, team]:
        s.line(row[:3] + [seconds(x) for x in row[3:]], formats, total=row is team)
    s.row += 1
    s.text("Averages are per answered call. Talk does not include hold. A missed ring is a call "
           "that rang for the full time without being picked up. Averages are rounded to the "
           "second so that talk, hold and wrap-up add up to handling time.", lines=3)


def write_callback_list(book, week, visits, records, week_end, queues, communities):
    rows, withheld = callback_rows(visits, records, week_end)
    s = Sheet(book, "Callback List", week, [18, 42, 30, 12, 25, 10])
    s.heads(["Telephone number", "Community", "Queue", "Abandoned calls",
             "Last abandoned call", "Longest wait"], left=(1, 2, 3))
    for number, last, count, longest in rows:
        dialed = ten_digits(last.call[5])
        s.line([phone(number), communities.get(dialed, phone(dialed)), queues[last.queue],
                count, last.joined.replace(tzinfo=None, microsecond=0),
                seconds(round_half_up(longest, 1000))],
               [None, None, None, COUNT, WHEN, TIME], left=(1, 2, 3))
    if not rows:
        s.text("No telephone numbers need a call back.")
    s.row += 1
    s.text(f"Abandoned calls from withheld numbers, not on this list: {withheld}",
           font(bold=True))
    return len(rows), withheld


# =============================================================================
#  Running it
# =============================================================================

def read_monday(text):
    for pattern in ("%Y-%m-%d", "%m/%d/%Y", "%m/%d/%y", "%Y%m%d"):
        try:
            day = datetime.strptime(text.strip(), pattern).date()
            break
        except ValueError:
            continue
    else:
        raise CannotReport(f'"{text}" is not a date this program can read. '
                           "Type it like this: 2026-04-13")
    if day.weekday() != 0:
        raise CannotReport(f"{long_date(day)} is not a Monday. "
                           "Give the date of the Monday that begins the week.")
    return day


def not_in_list(visits, queues, known_queues, people, communities):
    """Plain notes about numbers shown in the report in place of names."""
    notes = []
    for q in queues:
        if q not in known_queues:
            n = sum(v.queue == q for v in visits)
            notes.append(f"Queue {q} is not in the phone setup list. Its calls ({n}) are shown "
                         "under its number and are included in the totals.")
    for login in sorted({a[6] for v in visits for a in v.attempts} - set(people)):
        notes.append(f"Representative login {login} is not in the phone setup list.")
    for n in sorted({ten_digits(v.call[5]) for v in visits} - set(communities)):
        notes.append(f"Telephone line {phone(n)} is not in the phone setup list.")
    return notes


def save(book, name):
    """Save under another name first, so that a failure never leaves half a report."""
    part = name + ".part"
    try:
        book.save(part)
        os.replace(part, name)
    except OSError as err:
        if os.path.exists(part):
            os.remove(part)
        raise CannotReport(f"{name} could not be saved. If it is open in Excel, close it and "
                           f"run the command again.\n  ({err})")


def main(arguments):
    if len(arguments) != 3:
        raise CannotReport("The command needs three things after the program name: the phone "
                           "system export, the phone setup list and the Monday's date.\n"
                           f"For example:\n  {EXAMPLE}\n"
                           "If a file name contains spaces, put quotation marks around it.")
    export_path, setup_path, monday_text = arguments
    monday = read_monday(monday_text)
    try:
        tz = ZoneInfo(TIME_ZONE)
    except ZoneInfoNotFoundError:
        raise CannotReport("The tzdata package is not installed on this PC. Please tell IT.")
    week_start = datetime(monday.year, monday.month, monday.day, tzinfo=tz)
    next_monday = monday + timedelta(days=7)
    week_end = datetime(next_monday.year, next_monday.month, next_monday.day, tzinfo=tz)
    # Both ends in UTC, so that comparisons are right when the clocks change.
    week_start_utc, week_end_utc = (t.astimezone(timezone.utc) for t in (week_start, week_end))

    header, records = read_export(export_path)
    check_coverage(header, monday, week_start, week_end)
    weekly, others, people, communities = read_setup_list(setup_path)
    try:
        visits = build_visits(records, tz, week_start_utc, week_end_utc, others)
    except (ValueError, KeyError) as err:
        raise CannotReport("The export has a record this program cannot read. Please export "
                           f"again. If it happens twice, ask IT.\n  ({err!r})")
    if not any(v.queue in weekly for v in visits):
        raise CannotReport(f"The export has no calls for the Homeowner Services queues in the "
                           f"week of {long_date(monday)}.\nCheck that you are using the right "
                           "export and the current phone setup list.")

    queues = dict(weekly)
    for q in sorted({v.queue for v in visits} - set(weekly)):
        queues[q] = f"Queue {q}"
    notes = not_in_list(visits, queues, weekly, people, communities)

    sunday = monday + timedelta(days=6)
    week = f"Week of {long_date(monday)}, through {long_date(sunday)} (Las Vegas time)"
    book = Workbook()
    book.remove(book.active)
    book.properties.creator = ORGANIZATION
    book.properties.title = f"Weekly Phone Report, {monday.isoformat()}"
    summary = write_queue_summary(book, week, visits, queues)
    for note in notes:
        summary.text("Please note: " + note, font(bold=True, color=MISS_COLOR), lines=2)
    write_by_hour(book, week, visits, monday)
    write_representatives(book, week, visits, people)
    callbacks, withheld = write_callback_list(book, week, visits, records, week_end_utc,
                                              queues, communities)
    name = f"Phone_Report_{monday.isoformat()}.xlsx"
    save(book, name)

    body = sum(len(records[t]) for t in records)
    print(f"Export checked: complete, {body:,} records, covers the whole week.")
    print(f"Calls offered: {sum(v.offered for v in visits):,}. "
          f"Short hang-ups: {sum(not v.offered for v in visits):,}.")
    print(f"Callback list: {callbacks} telephone numbers, and {withheld} abandoned calls "
          "from withheld numbers.")
    for note in notes:
        print("PLEASE NOTE: " + note)
    print(f"REPORT SAVED: {os.path.abspath(name)}")


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="replace")    # never fail on an unusual character
    try:
        main(sys.argv[1:])
    except CannotReport as reason:
        print(f"\nNO REPORT WAS PRODUCED.\n{reason}", file=sys.stderr)
        sys.exit(1)
```

## Phone\_Report\_2026-04-13.xlsx

[Open the file](output/Phone_Report_2026-04-13.xlsx) · Excel workbook, 15 KB

**Sheet: Queue Summary**

| Calico Basin Community Management, Homeowner Services |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Weekly Phone Report: Queue Summary |   |   |   |   |   |   |   |   |   |   |
| Week of Monday, April 13, 2026, through Sunday, April 19, 2026 (Las Vegas time) |   |   |   |   |   |   |   |   |   |   |
| Queue | Offered | Answered | Abandoned | Voicemail | Short hang-ups | Service level | Abandoned rate | Average wait to answer | Longest wait | Average handling time |
| Assessments &amp; Payments | 713 | 626 | 74 | 13 | 18 | 0.5975 | 0.1038 | 0:00:59 | 0:06:53 | 0:05:00 |
| Compliance &amp; Violations | 476 | 433 | 38 | 5 | 13 | 0.708 | 0.0798 | 0:00:41 | 0:08:10 | 0:05:53 |
| Architectural Requests | 245 | 194 | 42 | 9 | 6 | 0.5265 | 0.1714 | 0:01:20 | 0:06:37 | 0:06:36 |
| General Homeowner Services | 439 | 430 | 9 | 0 | 12 | 0.8724 | 0.0205 | 0:00:21 | 0:04:20 | 0:04:27 |
| All four queues | 1873 | 1683 | 163 | 27 | 49 | 0.6807 | 0.087 | 0:00:47 | 0:08:10 | 0:05:16 |
| Shaded figures miss the target. Service level: calls answered within 60 seconds, divided by calls offered; target 80% or more. Abandoned rate: abandoned divided by offered; target 5% or less. |   |   |   |   |   |   |   |   |   |   |
| Short hang-ups (under 10 seconds) are left out of every other figure. A call that rolled over is counted once, in the queue the homeowner first waited in. A call a representative transferred to another queue counts as a new call there. |   |   |   |   |   |   |   |   |   |   |

**Sheet: By Hour**

| Calico Basin Community Management, Homeowner Services |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Weekly Phone Report: By Hour |   |   |   |   |   |   |   |
| Week of Monday, April 13, 2026, through Sunday, April 19, 2026 (Las Vegas time) |   |   |   |   |   |   |   |
| Calls offered, all queues together |   |   |   |   |   |   |   |
| Hour beginning | Mon<br>Apr 13 | Tue<br>Apr 14 | Wed<br>Apr 15 | Thu<br>Apr 16 | Fri<br>Apr 17 | Sat<br>Apr 18 | Total |
| 8:00 a.m. | 39 | 52 | 44 | 42 | 32 |   | 209 |
| 9:00 a.m. | 62 | 44 | 55 | 46 | 32 | 11 | 250 |
| 10:00 a.m. | 61 | 41 | 42 | 42 | 28 | 11 | 225 |
| 11:00 a.m. | 50 | 57 | 25 | 47 | 42 | 4 | 225 |
| 12:00 p.m. | 42 | 26 | 19 | 39 | 30 | 12 | 168 |
| 1:00 p.m. | 35 | 32 | 39 | 48 | 27 |   | 181 |
| 2:00 p.m. | 50 | 36 | 38 | 32 | 29 |   | 185 |
| 3:00 p.m. | 45 | 30 | 33 | 54 | 32 |   | 194 |
| 4:00 p.m. | 31 | 38 | 32 | 33 | 33 |   | 167 |
| 5:00 p.m. | 16 | 10 | 9 | 23 | 11 |   | 69 |
| Total | 431 | 366 | 336 | 406 | 296 | 38 | 1873 |
| Service level, all queues together |   |   |   |   |   |   |   |
| Hour beginning | Mon<br>Apr 13 | Tue<br>Apr 14 | Wed<br>Apr 15 | Thu<br>Apr 16 | Fri<br>Apr 17 | Sat<br>Apr 18 |   |
| 8:00 a.m. | 0.9231 | 0.7692 | 0.8409 | 0.7619 | 0.9688 |   |   |
| 9:00 a.m. | 0.6613 | 0.7955 | 0.7091 | 0.413 | 1 | 0.5455 |   |
| 10:00 a.m. | 0.5082 | 0.6585 | 0.8333 | 0.5476 | 0.8929 | 0.6364 |   |
| 11:00 a.m. | 0.74 | 0.5614 | 0.88 | 0.5532 | 0.7143 | 1 |   |
| 12:00 p.m. | 0.6429 | 0.6154 | 0.7895 | 0.359 | 0.7667 | 0.6667 |   |
| 1:00 p.m. | 0.6 | 0.7188 | 0.6154 | 0.1458 | 0.6296 |   |   |
| 2:00 p.m. | 0.58 | 0.7778 | 0.6842 | 0.625 | 0.5862 |   |   |
| 3:00 p.m. | 0.7556 | 0.7667 | 0.697 | 0.2222 | 0.75 |   |   |
| 4:00 p.m. | 0.9032 | 0.8158 | 0.8125 | 0.6667 | 0.9091 |   |   |
| 5:00 p.m. | 0.875 | 1 | 1 | 0.6957 | 1 |   |   |
| Shaded figures are below the 80% target. A blank means no calls were offered. Each call is in the hour the homeowner joined the queue. |   |   |   |   |   |   |   |

**Sheet: Representatives**

| Calico Basin Community Management, Homeowner Services |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Weekly Phone Report: Representatives |   |   |   |   |   |   |
| Week of Monday, April 13, 2026, through Sunday, April 19, 2026 (Las Vegas time) |   |   |   |   |   |   |
| Representative | Calls answered | Missed rings | Average talk | Average hold | Average wrap-up | Average handling time |
| Crystal Ross | 283 | 16 | 0:04:01 | 0:00:12 | 0:00:41 | 0:04:54 |
| Dmitri Torres | 269 | 8 | 0:04:20 | 0:00:09 | 0:00:42 | 0:05:11 |
| Igor Diaz | 273 | 18 | 0:04:05 | 0:00:14 | 0:00:39 | 0:04:58 |
| Joe Luna | 225 | 9 | 0:04:34 | 0:00:12 | 0:00:39 | 0:05:25 |
| Jose Coleman | 225 | 24 | 0:04:41 | 0:00:12 | 0:00:43 | 0:05:36 |
| Olga Maldonado | 157 | 2 | 0:04:38 | 0:00:08 | 0:00:38 | 0:05:24 |
| Rachel Nelson | 251 | 9 | 0:04:43 | 0:00:13 | 0:00:41 | 0:05:37 |
| Team | 1683 | 86 | 0:04:24 | 0:00:11 | 0:00:41 | 0:05:16 |
| Averages are per answered call. Talk does not include hold. A missed ring is a call that rang for the full time without being picked up. Averages are rounded to the second so that talk, hold and wrap-up add up to handling time. |   |   |   |   |   |   |

**Sheet: Callback List**

| Calico Basin Community Management, Homeowner Services |   |   |   |   |   |
|---|---|---|---|---|---|
| Weekly Phone Report: Callback List |   |   |   |   |   |
| Week of Monday, April 13, 2026, through Sunday, April 19, 2026 (Las Vegas time) |   |   |   |   |   |
| Telephone number | Community | Queue | Abandoned calls | Last abandoned call | Longest wait |
| 725-555-7885 | Canyon Willow Master Association | Architectural Requests | 1 | 2026-04-18 09:55 | 0:04:01 |
| 702-555-5425 | Solano Heights HOA | Architectural Requests | 1 | 2026-04-18 09:20 | 0:02:25 |
| 725-555-3299 | Mesquite Bend Homeowners Association | Compliance &amp; Violations | 1 | 2026-04-17 16:22 | 0:02:11 |
| 702-555-9248 | Burro Flats Homeowners Association | Compliance &amp; Violations | 1 | 2026-04-17 15:22 | 0:01:51 |
| 702-555-2888 | Painted Wash Community Association | Assessments &amp; Payments | 1 | 2026-04-17 15:07 | 0:02:00 |
| 702-555-1125 | Desert Lantern Community Association | Compliance &amp; Violations | 2 | 2026-04-17 14:46 | 0:01:34 |
| 702-555-3920 | Solano Heights HOA | Architectural Requests | 1 | 2026-04-17 13:44 | 0:02:28 |
| 725-555-1641 | Tortoise Creek HOA | Compliance &amp; Violations | 1 | 2026-04-17 11:25 | 0:01:36 |
| 725-555-3279 | Juniper Wash Master Association | Assessments &amp; Payments | 1 | 2026-04-17 11:19 | 0:01:49 |
| 702-555-7706 | Main line (no community) | Architectural Requests | 1 | 2026-04-17 10:38 | 0:01:26 |
| 702-555-7788 | Windmill &amp; Haven HOA | Compliance &amp; Violations | 1 | 2026-04-16 17:29 | 0:03:10 |
| 702-555-2760 | Stonegate Mesa HOA | Assessments &amp; Payments | 1 | 2026-04-16 17:29 | 0:03:51 |
| 725-555-7770 | Mesquite Bend Homeowners Association | Assessments &amp; Payments | 1 | 2026-04-16 17:28 | 0:03:27 |
| 725-555-8282 | Vista Dorada Condominiums | Assessments &amp; Payments | 1 | 2026-04-16 17:28 | 0:04:18 |
| 725-555-8230 | Via Serena Condominiums | Architectural Requests | 1 | 2026-04-16 16:07 | 0:04:50 |
| 725-555-6237 | Juniper Wash Master Association | Compliance &amp; Violations | 1 | 2026-04-16 15:49 | 0:02:26 |
| 702-555-8994 | Main line (no community) | Architectural Requests | 1 | 2026-04-16 15:44 | 0:01:12 |
| 702-555-9536 | Juniper Wash Master Association | Architectural Requests | 1 | 2026-04-16 15:31 | 0:01:32 |
| 702-555-5540 | Sierra Blanca Condominiums | Assessments &amp; Payments | 1 | 2026-04-16 15:17 | 0:01:24 |
| 725-555-2028 | La Cresta Norte | General Homeowner Services | 1 | 2026-04-16 13:40 | 0:01:22 |
| 702-555-7226 | Mesquite Bend Homeowners Association | Assessments &amp; Payments | 1 | 2026-04-16 13:38 | 0:02:14 |
| 702-555-8683 | Mesquite Bend Homeowners Association | Assessments &amp; Payments | 1 | 2026-04-16 13:17 | 0:02:40 |
| 702-555-4831 | Yucca Terrace Homeowners Association | Assessments &amp; Payments | 2 | 2026-04-16 13:15 | 0:02:36 |
| 725-555-1744 | Quail Hollow at Lone Mountain | Assessments &amp; Payments | 1 | 2026-04-16 13:14 | 0:00:48 |
| 702-555-8228 | Via Serena Condominiums | General Homeowner Services | 1 | 2026-04-16 13:13 | 0:03:19 |
| 702-555-9270 | Juniper Wash Master Association | Architectural Requests | 1 | 2026-04-16 13:04 | 0:03:14 |
| 702-555-5287 | Stonegate Mesa HOA | Assessments &amp; Payments | 1 | 2026-04-16 12:54 | 0:02:23 |
| 725-555-7721 | Tortoise Creek HOA | General Homeowner Services | 1 | 2026-04-16 12:52 | 0:01:23 |
| 702-555-4758 | Canyon Willow Master Association | Assessments &amp; Payments | 2 | 2026-04-16 12:52 | 0:04:28 |
| 702-555-9045 | Tortoise Creek HOA | Compliance &amp; Violations | 1 | 2026-04-16 12:33 | 0:03:12 |
| 725-555-2301 | Main line (no community) | Architectural Requests | 2 | 2026-04-16 12:25 | 0:04:09 |
| 702-555-4721 | Palo Verde Crossing HOA | Assessments &amp; Payments | 1 | 2026-04-16 12:11 | 0:02:20 |
| 702-555-8935 | Agave Park Townhomes | Architectural Requests | 1 | 2026-04-16 11:06 | 0:02:40 |
| 725-555-3002 | Desert Lantern Community Association | Compliance &amp; Violations | 1 | 2026-04-16 10:43 | 0:02:04 |
| 702-555-8283 | Canyon Willow Master Association | Compliance &amp; Violations | 1 | 2026-04-16 10:42 | 0:01:58 |
| 702-555-6071 | Yucca Terrace Homeowners Association | Compliance &amp; Violations | 1 | 2026-04-16 10:38 | 0:02:28 |
| 702-555-2955 | Burro Flats Homeowners Association | General Homeowner Services | 1 | 2026-04-16 09:56 | 0:01:33 |
| 702-555-2336 | Desert Lantern Community Association | Assessments &amp; Payments | 1 | 2026-04-16 09:43 | 0:01:35 |
| 725-555-9634 | Solano Heights HOA | Assessments &amp; Payments | 1 | 2026-04-16 09:22 | 0:03:37 |
| 725-555-8802 | Juniper Wash Master Association | Architectural Requests | 1 | 2026-04-15 14:27 | 0:03:00 |
| 702-555-4146 | Sierra Blanca Condominiums | Architectural Requests | 1 | 2026-04-15 10:56 | 0:02:17 |
| 702-555-7218 | Juniper Wash Master Association | Architectural Requests | 1 | 2026-04-14 13:35 | 0:02:35 |
| 702-555-7063 | Juniper Wash Master Association | Assessments &amp; Payments | 2 | 2026-04-14 12:00 | 0:03:29 |
| 702-555-6816 | Tortoise Creek HOA | Compliance &amp; Violations | 1 | 2026-04-14 11:38 | 0:02:50 |
| 702-555-5081 | Copper Saddle Community Association | Assessments &amp; Payments | 1 | 2026-04-14 11:38 | 0:04:09 |
| 702-555-6920 | Mesquite Bend Homeowners Association | Assessments &amp; Payments | 1 | 2026-04-14 10:22 | 0:03:39 |
| 702-555-2190 | Copper Saddle Community Association | Compliance &amp; Violations | 1 | 2026-04-14 09:21 | 0:03:03 |
| 725-555-1901 | Tortoise Creek HOA | Compliance &amp; Violations | 1 | 2026-04-13 17:03 | 0:01:14 |
| 725-555-8810 | Mesquite Bend Homeowners Association | Assessments &amp; Payments | 1 | 2026-04-13 16:15 | 0:02:23 |
| 702-555-6237 | Windmill &amp; Haven HOA | Architectural Requests | 1 | 2026-04-13 15:38 | 0:03:52 |
| 725-555-5328 | Canyon Willow Master Association | Assessments &amp; Payments | 1 | 2026-04-13 15:23 | 0:03:09 |
| 702-555-3995 | Mesquite Bend Homeowners Association | Assessments &amp; Payments | 1 | 2026-04-13 14:58 | 0:01:24 |
| 702-555-9041 | Quail Hollow at Lone Mountain | Architectural Requests | 1 | 2026-04-13 14:45 | 0:01:54 |
| 702-555-8209 | Canyon Willow - Parcel 7 (The Terraces) | Compliance &amp; Violations | 1 | 2026-04-13 14:33 | 0:01:42 |
| 702-555-2936 | Desert Lantern Community Association | Assessments &amp; Payments | 1 | 2026-04-13 14:15 | 0:00:49 |
| 702-555-7124 | Main line (no community) | Assessments &amp; Payments | 1 | 2026-04-13 12:54 | 0:02:33 |

… (9 more rows in the original file)
