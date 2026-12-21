"""
RemitDesk 3.0  -  filing.py
Drafts, submission, corrections, payments, late charges, history.

Penn-Delaware Floor Coverers Benefit Funds
A. Parker

Rev  2.9.0  2026-01-05  pilot build
     2.9.2  2026-01-22  interest periods counted from the due date, not the 1st
     2.9.5  2026-02-24  bank holiday table extended through 2027
     3.0.0  2026-03-12  release build

Policy references (CPP) are to the Collection Policy and Procedures,
January 2026 edition.
"""

import csv
from dataclasses import dataclass, field
from datetime import date, datetime, time, timedelta
from decimal import Decimal, ROUND_HALF_UP

from intake import Hours

CENT = Decimal("0.01")
DAMAGES_RATE = Decimal("0.10")       # CPP 6.2
INTEREST_RATE = Decimal("0.01")      # CPP 6.3, each 30 days or part
SELF_CORRECT_DAYS = 30               # CPP 7.4
DRAFT_DAYS = 10
ACH_CUTOFF = time(16, 0)             # CPP 5.2

BANK_HOLIDAYS = {
    date(2026, 1, 1), date(2026, 1, 19), date(2026, 2, 16), date(2026, 5, 25),
    date(2026, 6, 19), date(2026, 9, 7), date(2026, 10, 12), date(2026, 11, 11),
    date(2026, 11, 26), date(2026, 12, 25),
    date(2027, 1, 1), date(2027, 1, 18), date(2027, 2, 15), date(2027, 5, 31),
    date(2027, 7, 5), date(2027, 9, 6), date(2027, 10, 11), date(2027, 11, 11),
    date(2027, 11, 25),
}

FUNDS = ["health", "pension", "annuity", "training", "industry"]
BASIS = {                            # CPP 4.2
    "health": "worked", "pension": "paid", "annuity": "paid",
    "training": "worked", "industry": "worked",
}


class Refused(Exception):
    """Raised with a key into portal_text.json -> refusals."""


# ---------------------------------------------------------------- records

@dataclass
class Payment:
    amount: Decimal
    dated: date
    method: str                      # "ACH", "CHECK" or "CREDIT"


@dataclass
class Adjustment:
    lines: dict
    received_at: datetime
    confirmation: str
    amount: Decimal                  # contributions, can be negative
    paid_on: date = None


@dataclass
class Report:
    work_month: date
    kind: str                        # ORIGINAL, REPLACEMENT, NOWORK
    lines: dict = field(default_factory=dict)
    status: str = "DRAFT"            # DRAFT, SUBMITTED, VOID
    uploaded_at: datetime = None
    received_at: datetime = None
    confirmation: str = ""
    filed_amount: Decimal = Decimal("0")     # contributions as first submitted
    payments: list = field(default_factory=list)
    adjustments: list = field(default_factory=list)


@dataclass
class Account:
    employer_no: str
    ach_ready: bool = False          # bank authorization form on file
    reports: list = field(default_factory=list)
    credit: Decimal = Decimal("0")   # from downward adjustments
    unapplied: Decimal = Decimal("0")
    outbox: list = field(default_factory=list)

    def current(self, work_month):
        for r in reversed(self.reports):
            if r.work_month == work_month and r.status == "SUBMITTED":
                return r
        return None


# ---------------------------------------------------------------- calendar

def is_business_day(d):
    return d.weekday() < 5 and d not in BANK_HOLIDAYS


def next_business_day(d):
    d += timedelta(days=1)
    while not is_business_day(d):
        d += timedelta(days=1)
    return d


def due_date(work_month):
    """15th of the following month, rolled forward to a business day. CPP 3.2"""
    y, m = work_month.year, work_month.month
    d = date(y + (m == 12), m % 12 + 1, 15)
    return d if is_business_day(d) else next_business_day(d)


def ach_date(stamp):
    """The date an electronic payment carries. CPP 5.2"""
    d = stamp.date()
    if not is_business_day(d) or stamp.time() >= ACH_CUTOFF:
        return next_business_day(d)
    return d


# ---------------------------------------------------------------- money

def load_rates(path):
    table = []
    with open(path, newline="") as fh:
        for rec in csv.DictReader(fh):
            table.append((date.fromisoformat(rec["effective"]), rec["class"],
                          {f: Decimal(rec[f]) for f in FUNDS}))
    table.sort(key=lambda t: t[0])
    return table


def rate_for(table, cls, week_ending):
    found = None
    for effective, c, rates in table:
        if c == cls and effective <= week_ending:
            found = rates
    return found


def line_contributions(table, key, hours):
    """Each fund on each line is rounded to the cent, then added up."""
    worked = hours.st + hours.ot + hours.dt
    paid = hours.st + hours.ot * Decimal("1.5") + hours.dt * 2
    rates = rate_for(table, key.cls, key.week_ending)
    out = {}
    for f in FUNDS:
        base = worked if BASIS[f] == "worked" else paid
        out[f] = (base * rates[f]).quantize(CENT, ROUND_HALF_UP)
    return out


def contributions(table, lines):
    total = {f: Decimal("0") for f in FUNDS}
    for key, hours in lines.items():
        for f, amt in line_contributions(table, key, hours).items():
            total[f] += amt
    return total


def interest(base, due, until):
    if until <= due:
        return Decimal("0")
    periods = -(-(until - due).days // 30)
    return (base * INTEREST_RATE * periods).quantize(CENT, ROUND_HALF_UP)


def late_charges(report, as_of):
    """(liquidated damages, interest) on a report as filed. CPP 6.1-6.3"""
    due = due_date(report.work_month)
    paid_on = report.payments[0].dated if report.payments else as_of
    settled = max(report.received_at.date(), paid_on)
    if settled <= due:
        return Decimal("0"), Decimal("0")
    base = report.filed_amount
    damages = (base * DAMAGES_RATE).quantize(CENT, ROUND_HALF_UP)
    return damages, interest(base, due, settled)


def adjustment_charges(report, adj, as_of):
    """(liquidated damages, interest) on the extra amount only. CPP 7.4"""
    due = due_date(report.work_month)
    settled = adj.paid_on or as_of
    if adj.amount <= 0 or settled <= due:
        return Decimal("0"), Decimal("0")
    damages = Decimal("0")
    if adj.received_at.date() > due + timedelta(days=SELF_CORRECT_DAYS):
        damages = (adj.amount * DAMAGES_RATE).quantize(CENT, ROUND_HALF_UP)
    return damages, interest(adj.amount, due, settled)


def balance(table, report, as_of):
    """What the Review & Pay page shows as the amount due, before credits."""
    owed = sum(contributions(table, report.lines).values())
    owed += sum(late_charges(report, as_of))
    for adj in report.adjustments:
        owed += sum(adjustment_charges(report, adj, as_of))
    owed -= sum(p.amount for p in report.payments)
    return max(owed, Decimal("0"))


# ---------------------------------------------------------------- drafts

def start_report(account, work_month, kind, lines, now=None):
    """Called when the file has been checked and the employer continues."""
    now = now or datetime.utcnow()
    current = account.current(work_month)
    if kind == "ORIGINAL" and current:
        raise Refused("already_filed")
    if kind in ("REPLACEMENT", "ADJUSTMENT") and not current:
        raise Refused("nothing_filed")
    account.reports = [r for r in account.reports
                       if not (r.work_month == work_month
                               and r.status == "DRAFT")]
    draft = Report(work_month, kind, dict(lines), uploaded_at=now)
    account.reports.append(draft)
    account.outbox.append("file_received")
    return draft


def purge_drafts(account, now=None):
    """Nightly job."""
    now = now or datetime.utcnow()
    account.reports = [r for r in account.reports
                       if r.status != "DRAFT"
                       or now - r.uploaded_at <= timedelta(days=DRAFT_DAYS)]


# ---------------------------------------------------------------- submit

def _confirmation(account, work_month, n):
    return f"R-{work_month:%Y-%m}-{account.employer_no}-{n:02d}"


def submit(table, account, draft, certified, now=None):
    """Certify & Submit button."""
    now = now or datetime.utcnow()
    if not certified:
        raise Refused("not_certified")
    month = draft.work_month
    current = account.current(month)
    used = sum(1 + len(r.adjustments) for r in account.reports
               if r.work_month == month and r.status != "DRAFT")
    number = _confirmation(account, month, used + 1)

    if draft.kind == "ADJUSTMENT":
        for key, hours in draft.lines.items():
            current.lines[key] = current.lines.get(key, Hours()).plus(hours)
        amount = sum(contributions(table, draft.lines).values())
        adj = Adjustment(draft.lines, now, number, amount)
        current.adjustments.append(adj)
        if amount < 0 and current.payments:
            # already paid for: move the difference to the account credit
            account.credit += -amount
            current.payments.append(Payment(amount, now.date(), "CREDIT"))
        account.reports.remove(draft)
        account.outbox.append("submitted")
        return adj

    if draft.kind == "REPLACEMENT":
        current.status = "VOID"
        for p in current.payments:
            account.unapplied += p.amount

    draft.status = "SUBMITTED"
    draft.received_at = now
    draft.filed_amount = sum(contributions(table, draft.lines).values())
    draft.confirmation = number
    account.outbox.append("submitted")
    return draft


def file_no_work(table, account, work_month, now=None):
    """'No hours this month' link on the New Report page. CPP 3.4"""
    draft = start_report(account, work_month, "ORIGINAL", {}, now)
    draft.kind = "NOWORK"
    return submit(table, account, draft, True, now)


# ---------------------------------------------------------------- payment

def pay_electronically(table, account, report, now=None):
    """Pay from the bank account on file. Always the full amount due."""
    now = now or datetime.utcnow()
    if not account.ach_ready:
        raise Refused("no_bank_form")
    dated = ach_date(now)
    owed = balance(table, report, dated)
    from_credit = min(account.credit, owed)
    if from_credit:
        account.credit -= from_credit
        report.payments.append(Payment(from_credit, dated, "CREDIT"))
    report.payments.append(Payment(owed - from_credit, dated, "ACH"))
    _mark_paid(report, dated)
    return report.payments[-1]


def log_check(report, amount, received_on):
    """Contributions Dept. screen. received_on = day it reached the office."""
    report.payments.append(Payment(amount, received_on, "CHECK"))
    _mark_paid(report, received_on)


def _mark_paid(report, dated):
    for adj in report.adjustments:
        if adj.paid_on is None:
            adj.paid_on = dated


# ---------------------------------------------------------------- history

def history_lines(account):
    """My Reports page."""
    for r in account.reports:
        stamp = r.received_at or r.uploaded_at
        yield {
            "month": r.work_month.strftime("%B %Y"),
            "type": r.kind,
            "status": {"DRAFT": "Checked", "SUBMITTED": "Submitted",
                       "VOID": "Replaced"}[r.status],
            "received": stamp.strftime("%m/%d/%Y"),
            "confirmation": r.confirmation or "-",
        }


# ---------------------------------------------------------------- review

def review_flags(account, hours_by_month, adjustments_12mo, apprentice_share):
    """
    Fund office only. Feeds the payroll audit selection list (CPP 11.2);
    nothing here is ever shown on the employer side.
    """
    flags = []
    months = sorted(hours_by_month)
    for a, b in zip(months, months[1:]):
        if hours_by_month[a] and hours_by_month[b] < hours_by_month[a] * Decimal("0.75"):
            flags.append("HOURS_DROP")
    if adjustments_12mo >= 3:
        flags.append("ADJUSTMENTS")
    if apprentice_share > Decimal("0.34"):
        flags.append("APPRENTICE_RATIO")
    return flags
