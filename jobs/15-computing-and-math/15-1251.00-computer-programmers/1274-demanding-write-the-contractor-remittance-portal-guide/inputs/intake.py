"""
RemitDesk 3.0  -  intake.py
Upload intake and file checking for employer remittance reports.

Penn-Delaware Floor Coverers Benefit Funds
A. Parker

Flow:  New Report page -> check_file() -> Check Results page
       -> filing.start_report() (draft) -> Review & Pay page -> filing.submit()

The wording of every message the employer sees lives in portal_text.json.
This module only produces the code and the values that get dropped into it.

Rev  2.9.0  2026-01-05  pilot build
     2.9.4  2026-02-11  W03 added (class change since last report)
     3.0.0  2026-03-12  "Amend" renamed Adjustment throughout; release build
"""

import csv
import io
from dataclasses import dataclass, field
from datetime import date, datetime
from decimal import Decimal, InvalidOperation

REQUIRED = ["member_id", "ssn4", "class", "week_ending",
            "hrs_st", "hrs_ot", "hrs_dt"]
HOUR_FIELDS = ("hrs_st", "hrs_ot", "hrs_dt")

CLASSES = {"J", "F",
           "1-1", "1-2", "2-1", "2-2", "3-1", "3-2", "4-1", "4-2"}

MAX_BYTES = 2 * 1024 * 1024
MAX_LISTED = 25                     # one page of problems on the results screen
QUARTER = Decimal("0.25")
WEEK_LIMIT = Decimal("84")          # per row, all hours together
STRAIGHT_WEEK = Decimal("40")

DATE_FORMATS = ("%m/%d/%Y", "%Y-%m-%d")


@dataclass(frozen=True)
class Key:
    """What makes a line unique inside a report."""
    member_id: str
    week_ending: date
    cls: str


@dataclass
class Hours:
    st: Decimal = Decimal("0")
    ot: Decimal = Decimal("0")
    dt: Decimal = Decimal("0")

    @property
    def clock(self):
        return self.st + self.ot + self.dt

    def plus(self, other):
        return Hours(self.st + other.st, self.ot + other.ot, self.dt + other.dt)

    def any_negative(self):
        return min(self.st, self.ot, self.dt) < 0


@dataclass
class Message:
    code: str
    row: int = 0                    # 0 = the whole file
    values: dict = field(default_factory=dict)


@dataclass
class CheckResult:
    problems: list = field(default_factory=list)
    warnings: list = field(default_factory=list)
    lines: dict = field(default_factory=dict)      # Key -> Hours

    @property
    def file_rejected(self):
        return any(p.row == 0 for p in self.problems)


def _reject(code, **values):
    return CheckResult(problems=[Message(code, 0, values)])


def _parse_date(text):
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(text, fmt).date()
        except ValueError:
            pass
    return None


def _parse_hours(text):
    if text == "":
        return Decimal("0")
    return Decimal(text)


def month_of(week_ending):
    """Work month a week belongs to: the month its Saturday falls in."""
    return week_ending.replace(day=1)


def check_file(filename, raw, work_month, kind, roster,
               posted=None, last_class=None):
    """
    filename    name as uploaded
    raw         bytes
    work_month  date, first of the month picked on the New Report page
    kind        "ORIGINAL", "REPLACEMENT" or "ADJUSTMENT"
    roster      {member_id: {"ssn4": "....", "name": "...."}}
                (nightly extract from the membership system)
    posted      for an Adjustment: {Key: Hours} now on the report
    last_class  {member_id: class} from the employer's previous report
    """
    posted = posted or {}
    last_class = last_class or {}

    # ---- the file as a whole: first failure ends the check --------------
    if not filename.lower().endswith(".csv"):
        return _reject("E01")
    if len(raw) == 0 or len(raw) > MAX_BYTES:
        return _reject("E02")

    text = raw.decode("utf-8", errors="replace")
    reader = csv.DictReader(io.StringIO(text, newline=""))
    header = [(h or "").strip().lower() for h in (reader.fieldnames or [])]
    for name in REQUIRED:
        if name not in header:
            return _reject("E03", column=name)
    reader.fieldnames = header      # extra columns are carried but never read

    # ---- row by row ------------------------------------------------------
    result = CheckResult()
    first_seen = {}
    data_rows = 0

    for n, rec in enumerate(reader, start=1):
        val = {k: (rec.get(k) or "").strip() for k in REQUIRED}
        if not any(val.values()):
            continue
        data_rows += 1

        problem = _check_row(n, val, work_month, kind, roster, posted)
        if isinstance(problem, Message):
            result.problems.append(problem)
            if len(result.problems) == MAX_LISTED:
                break               # results screen is full
            continue

        key, hours = problem
        name = roster[key.member_id]["name"]

        if key in first_seen:
            result.warnings.append(
                Message("W01", n, {"name": name, "other": first_seen[key]}))
        first_seen[key] = n
        if hours.st > STRAIGHT_WEEK:
            result.warnings.append(Message("W02", n, {"name": name}))
        prev = last_class.get(key.member_id)
        if prev and prev != key.cls:
            result.warnings.append(
                Message("W03", n, {"name": name, "old": prev, "new": key.cls}))

        result.lines[key] = hours

    if data_rows == 0:
        return _reject("E04")
    return result


def _check_row(n, val, work_month, kind, roster, posted):
    """Return (Key, Hours) for a good row, or the first Message that applies."""

    member_id = val["member_id"].zfill(8)
    member = roster.get(member_id)
    if member is None:
        return Message("E10", n, {"member_id": val["member_id"]})

    if val["ssn4"] != member["ssn4"]:
        return Message("E11", n, {"name": member["name"]})

    cls = val["class"].upper()
    if cls not in CLASSES:
        return Message("E12", n, {"value": val["class"]})

    week = _parse_date(val["week_ending"])
    if week is None:
        return Message("E13", n, {"value": val["week_ending"]})
    if week.weekday() != 5:
        return Message("E14", n, {"value": val["week_ending"]})
    if month_of(week) != work_month:
        return Message("E15", n, {"value": val["week_ending"],
                                  "month": work_month.strftime("%B %Y")})

    amounts = []
    for name in HOUR_FIELDS:
        try:
            h = _parse_hours(val[name])
        except InvalidOperation:
            return Message("E16", n, {"column": name, "value": val[name]})
        if h % QUARTER != 0:
            return Message("E17", n, {"column": name, "value": val[name]})
        if h < 0 and kind != "ADJUSTMENT":
            return Message("E18", n, {"column": name, "value": val[name]})
        amounts.append(h)
    hours = Hours(*amounts)

    if hours.clock > WEEK_LIMIT:
        return Message("E19", n, {"total": str(hours.clock)})

    key = Key(member_id, week, cls)
    if kind == "ADJUSTMENT":
        after = posted.get(key, Hours()).plus(hours)
        if after.any_negative():
            return Message("E20", n, {"name": member["name"]})

    return key, hours
