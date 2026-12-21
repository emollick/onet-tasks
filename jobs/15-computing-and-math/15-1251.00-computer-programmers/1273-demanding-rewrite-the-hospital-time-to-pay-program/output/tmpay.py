#!/usr/bin/env python3
"""tmpay.py - time to gross pay for non-exempt staff. Replaces TMPAY40.

Reads the TMPUNX punch extract and the employee master extract, prices one
14-day pay period under policy PR-114 (through Amendment 6), and writes the pay
file and the exception file described in TMPAY_Interface_Spec.xlsx.

    python3 tmpay.py PP2523.PUNCH.dat PP2523.EMPM.dat PP2523 20251026 --outdir out

writes PP2523_PAY.csv and PP2523_EXC.csv, and prints run totals. Exit codes:
0 = files written; 1 = bad input, nothing written; 2 = bad command line.
Warnings go to stderr. Read them before the pay file is released.
Python 3.11, standard library only.

How it works
------------
1. Every worked shift, call-back and standby turn is cut into quarter hours.
   Each quarter hour lies in one workday (7 a.m. to 7 a.m.) and one band (DAY,
   EVENING, NIGHT). Workday, workweek, weekend, evening and night hours are all
   counts of those quarters, so a shift across 7 a.m. divides itself.
2. Pay is added up unrounded, by position and workweek.
3. Overtime is then figured by PERSON, not by employee number.

Numbers like "4.2" in comments are PR-114 sections. Change a rule here only when
the policy is amended (1.2). Letters and e-mail do not change it.
"""

import argparse
import csv
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

# ----------------------------------------------------------------------------
# Policy values
# ----------------------------------------------------------------------------
# PR-114 Appendix A, dollars per hour (Amendment 6, January 8, 2023)
EVENING_RATE = Decimal("2.65")
NIGHT_RATE = Decimal("4.35")
WEEKEND_RATE = Decimal("1.85")
CHARGE_RATE = Decimal("2.25")
STANDBY_RATE = Decimal("4.50")

DAILY_LIMIT = Decimal(8)         # 4.2, 8/80 plan, per workday
PERIOD_LIMIT = Decimal(80)       # 4.2, 8/80 plan, per pay period
WEEKLY_LIMIT = Decimal(40)       # 4.1, 40-hour plan, per workweek
CALLBACK_MINIMUM = Decimal(2)    # 7.2, hours
MEAL_AFTER_QUARTERS = 24         # 3.2, a shift of MORE than 6 hours...
MEAL_QUARTERS = 2                # ...loses half an hour
LONG_SHIFT = Decimal(16)         # not policy: warn above this, likely a bad punch

NO_WEEKEND_STATUS = {"D", "T"}   # 5.3, per diem and temporary

# Flat codes: does the amount count in the regular rate (4.4)?
# The test is the FLSA's (29 USC 207(e), 29 CFR part 778), not what the payment
# is called. Pay for work, and bonuses promised in advance, count. Repayment of
# an employee's expenses does not. A code not listed here is paid, COUNTED in
# the regular rate, and warned about. Add new codes here when they are set up.
FLAT_IN_REGULAR_RATE = {
    "CSI": True,    # Critical Staffing Incentive: promised bonus, 778.211(c)
    "PRE": True,    # Preceptor stipend: pay for work done
    "MIL": False,   # Mileage reimbursement: expense, 778.217
}

# Clock settings sent by the time clocks: hours behind UTC
CLOCK_OFFSET = {"D": 6, "S": 7}

DAYS_IN_PERIOD = 14
QUARTER = timedelta(minutes=15)
CENT = Decimal("0.01")
RATE_PLACES = Decimal("0.0001")
ZERO = Decimal(0)

# ----------------------------------------------------------------------------
# Output layouts (TMPAY_Interface_Spec.xlsx, sheets "Pay out", "Exceptions out")
# ----------------------------------------------------------------------------
PAY_FIELDS = ["BASE_PAY", "EVE_PAY", "NIGHT_PAY", "WKND_PAY", "CHARGE_PAY",
              "STANDBY_PAY", "CB_GUAR_PAY", "PTO_PAY", "FLAT_PAY", "OT_PREM"]
PAY_HEADER = (["PERIOD", "EMP_NO", "PERSON_ID", "DEPT", "OT_PLAN", "HRS_WORKED",
               "OT_HRS", "REG_RATE_1", "REG_RATE_2"] + PAY_FIELDS + ["GROSS"])
EXC_HEADER = ["PERIOD", "EMP_NO", "SEQ", "DATE_IN", "TIME_IN", "REASON"]

# Pay that counts in the regular rate. Two fields are left out on purpose:
# CB_GUAR_PAY (hours not worked, 778.221) and PTO_PAY (778.218). FLAT_PAY is
# split by code in price_punch, so it is handled separately.
REGULAR_RATE_FIELDS = ["BASE_PAY", "EVE_PAY", "NIGHT_PAY", "WKND_PAY",
                       "CHARGE_PAY", "STANDBY_PAY"]


class InputError(Exception):
    """Input that cannot be priced. The run stops and writes nothing."""


# ----------------------------------------------------------------------------
# Reading the extracts
# ----------------------------------------------------------------------------
@dataclass
class Position:
    """One employee master record, with what it has earned this period."""
    emp_no: str
    person_id: str
    dept: str
    status: str
    ot_plan: str
    base_rate: Decimal
    # earned[week][field] in unrounded dollars; week is 0 or 1
    earned: list = field(default_factory=lambda: [defaultdict(Decimal),
                                                  defaultdict(Decimal)])
    flat_in_rate: list = field(default_factory=lambda: [ZERO, ZERO])
    day_hours: list = field(default_factory=lambda: [ZERO] * DAYS_IN_PERIOD)
    # Set by price_overtime
    ot_hours: Decimal = ZERO
    ot_premium: Decimal = ZERO
    regular_rates: tuple = (ZERO, None)

    @property
    def hours_worked(self):
        return sum(self.day_hours, ZERO)


@dataclass
class Punch:
    """One TMPUNX record."""
    emp_no: str
    seq: str
    type: str
    date_in: date
    time_in: str
    time_out: str
    pto_hours: Decimal
    alt_rate: Decimal
    is_charge: bool
    no_meal: bool
    flat_code: str
    flat_amount: Decimal
    exc: str
    in_offset: str
    out_offset: str

    @property
    def is_clocked(self):
        return self.type in ("W", "B", "S")

    @property
    def has_no_out_punch(self):
        return self.exc == "O" or not self.out_offset

    def label(self):
        return f"employee {self.emp_no} seq {self.seq} ({self.date_in})"


def two_decimals(text, signed=False):
    """Number with two implied decimals. A signed (zoned) field keeps the host
    sign in its last byte: { and A-I are +0 to +9, } and J-R are -0 to -9."""
    sign = 1
    if signed:
        last = text[-1]
        if last in "{ABCDEFGHI":
            text = text[:-1] + str("{ABCDEFGHI".index(last))
        elif last in "}JKLMNOPQR":
            text = text[:-1] + str("}JKLMNOPQR".index(last))
            sign = -1
    if not (text.isascii() and text.isdigit()):
        raise ValueError(f"not a number: {text!r}")
    return sign * Decimal(text) / 100


def punch_date(text):
    """Punch date. In the year-end period TMPUNX sends January dates as
    December 32, 33 and so on in the OLD year, a workaround for TMPAY40. Real
    January dates work here too, so TMPUNX can be corrected at any time."""
    year, month, day = int(text[:4]), int(text[4:6]), int(text[6:8])
    if month == 12 and 32 <= day <= 31 + DAYS_IN_PERIOD:
        return date(year, 12, 31) + timedelta(days=day - 31)
    return date(year, month, day)


def check_clock(text):
    if not (text.isascii() and text.isdigit()
            and int(text[:2]) < 24 and int(text[2:]) < 60):
        raise ValueError(f"not a time: {text!r}")


def parse_position(line):
    if line[23] not in "FPDT":
        raise ValueError(f"status {line[23]!r} not known")
    if line[24] not in "48":
        raise ValueError(f"overtime plan {line[24]!r} not known")
    return Position(emp_no=line[0:6], person_id=line[6:14], dept=line[14:18],
                    status=line[23], ot_plan=line[24],
                    base_rate=two_decimals(line[25:30], signed=True))


def parse_punch(line):
    punch = Punch(
        emp_no=line[0:6], seq=line[6:10], type=line[10],
        date_in=punch_date(line[11:19]), time_in=line[19:23],
        time_out=line[23:27], pto_hours=two_decimals(line[27:31]),
        alt_rate=two_decimals(line[31:36], signed=True),
        is_charge=line[36] == "Y", no_meal=line[37] == "Y",
        flat_code=line[38:41].strip(),
        flat_amount=two_decimals(line[41:48], signed=True),
        exc=line[48].strip(), in_offset=line[49].strip(),
        out_offset=line[50].strip())
    if punch.is_clocked:
        check_clock(punch.time_in)
        if not punch.has_no_out_punch:
            check_clock(punch.time_out)
            for offset in (punch.in_offset, punch.out_offset):
                if offset not in CLOCK_OFFSET:
                    raise ValueError(f"clock setting {offset!r} not known")
    return punch


def read_extract(path, length, parse):
    """Parse every record of a fixed-length extract; report all bad ones."""
    records, problems = [], []
    with open(path, encoding="ascii", newline="") as handle:
        for line_no, line in enumerate(handle, 1):
            line = line.rstrip("\r\n")
            if not line:
                continue
            try:
                if len(line) != length:
                    raise ValueError(f"{len(line)} bytes, expected {length}")
                records.append(parse(line))
            except ValueError as error:
                problems.append(f"{Path(path).name} line {line_no}: {error}")
    if problems:
        raise InputError("\n".join(problems))
    return records


# ----------------------------------------------------------------------------
# Clock arithmetic
# ----------------------------------------------------------------------------
def round_to_quarter(moment):
    """3.1: seven minutes or less goes back, eight or more goes forward."""
    odd = moment.minute % 15
    return moment - timedelta(minutes=odd) + (QUARTER if odd > 7 else timedelta())


def band_of(wall_time):
    """5.1: evening 3 p.m. to 11 p.m., night 11 p.m. to 7 a.m."""
    if 15 <= wall_time.hour < 23:
        return "EVENING"
    if wall_time.hour >= 23 or wall_time.hour < 7:
        return "NIGHT"
    return "DAY"


def workday_of(wall_time):
    """2.3: the workday runs 7 a.m. to 7 a.m. and takes the date it starts."""
    return (wall_time - timedelta(hours=7)).date()


def quarters_of(punch):
    """List the (workday, band) of every quarter hour from in to out.

    The out punch comes without a date. Both punches are put on one scale (UTC)
    using the clock setting sent with each, so a shift across a clock change has
    its true length. The out date is settled BEFORE rounding: two punches that
    round to the same quarter hour are a shift of no length, not of 24 hours.
    """
    midnight = datetime.combine(punch.date_in, datetime.min.time())

    def wall(hhmm):
        return midnight + timedelta(hours=int(hhmm[:2]), minutes=int(hhmm[2:]))

    in_offset = timedelta(hours=CLOCK_OFFSET[punch.in_offset])
    out_offset = timedelta(hours=CLOCK_OFFSET[punch.out_offset])
    wall_in, wall_out = wall(punch.time_in), wall(punch.time_out)
    if wall_out + out_offset < wall_in + in_offset:
        wall_out += timedelta(days=1)
    start = round_to_quarter(wall_in)
    elapsed = (round_to_quarter(wall_out) + out_offset) - (start + in_offset)

    # Clocks change at 2 a.m. by the old setting. Only needed if one did.
    change = None
    if punch.in_offset != punch.out_offset:
        change = start.replace(hour=2, minute=0)
        if change < start:
            change += timedelta(days=1)

    quarters = []
    for number in range(elapsed // QUARTER):
        moment = start + number * QUARTER
        if change and moment >= change:
            moment += in_offset - out_offset
        quarters.append((workday_of(moment), band_of(moment)))
    return quarters


def paid_hours(punch):
    """Paid hours of a worked shift or call-back as {(workday, band): hours}."""
    quarters = quarters_of(punch)
    count = Counter(quarters)
    if len(quarters) > MEAL_AFTER_QUARTERS and not punch.no_meal:
        # 3.3: the meal comes out where the middle of the shift is. A middle
        # exactly on a boundary belongs to what follows it.
        count[quarters[len(quarters) // 2]] -= MEAL_QUARTERS
    return {key: Decimal(n) / 4 for key, n in count.items()}


# ----------------------------------------------------------------------------
# Pricing one punch
# ----------------------------------------------------------------------------
def day_number(day, start, punch):
    """Workday as 0 to 13. Clock time outside the period stops the run."""
    number = (day - start).days
    if not 0 <= number < DAYS_IN_PERIOD:
        raise InputError(f"{punch.label()}: time on workday {day} is outside the "
                         f"period starting {start}. Check the start date and file.")
    return number


def price_worked(punch, position, start, warn):
    """Worked shift (W) or call-back (B)."""
    hours = paid_hours(punch)
    total = sum(hours.values(), ZERO)
    if not total or total > LONG_SHIFT:
        warn(f"{punch.label()}: {punch.time_in} to {punch.time_out} comes to {total} "
             "paid hours. Priced as sent. Confirm with Timekeeping.")
    rate = punch.alt_rate if punch.alt_rate > 0 else position.base_rate   # 9.1

    # 5.2: the test is on the whole shift, before it is divided at 7 a.m.
    off_hours = sum((h for (_, band), h in hours.items() if band != "DAY"), ZERO)
    pays_differential = off_hours * 2 >= total

    for (workday, band), worked in hours.items():
        day = day_number(workday, start, punch)
        earned = position.earned[day // 7]
        position.day_hours[day] += worked
        earned["BASE_PAY"] += worked * rate
        if pays_differential and band == "EVENING":
            earned["EVE_PAY"] += worked * EVENING_RATE
        if pays_differential and band == "NIGHT":
            earned["NIGHT_PAY"] += worked * NIGHT_RATE
        # 5.3: 7 a.m. Saturday to 7 a.m. Monday is the Saturday and Sunday
        # workdays. The period starts on a Sunday, so those are days 6 and 0.
        if day % 7 in (0, 6) and position.status not in NO_WEEKEND_STATUS:
            earned["WKND_PAY"] += worked * WEEKEND_RATE
        if punch.is_charge:
            earned["CHARGE_PAY"] += worked * CHARGE_RATE                  # 6.1

    # 7.2: the guarantee is pay, not hours worked, so it goes in no hour total.
    # It is left out of the regular rate, so the week it lands in is immaterial.
    if punch.type == "B" and total < CALLBACK_MINIMUM:
        position.earned[0]["CB_GUAR_PAY"] += (CALLBACK_MINIMUM - total) * rate


def price_standby(punch, position, start):
    """7.1: standby is paid through a call-back and is not hours worked."""
    for (workday, _), count in Counter(quarters_of(punch)).items():
        week = day_number(workday, start, punch) // 7
        position.earned[week]["STANDBY_PAY"] += Decimal(count) / 4 * STANDBY_RATE


def flat_week(punch, starts, start):
    """Workweek (0 or 1) a flat amount belongs to, or None if outside the period.

    A flat amount carries the calendar date its shift started and no time. If
    the employee's shifts that date all started before 7 a.m., the amount
    belongs with them to the workday before. This matters on Sundays.
    """
    day = punch.date_in
    shift_starts = starts.get((punch.emp_no, day))
    if shift_starts and all(workday < day for workday in shift_starts):
        day -= timedelta(days=1)
    number = (day - start).days
    return number // 7 if 0 <= number < DAYS_IN_PERIOD else None


def price_flat(punch, position, starts, start, warn):
    """10.1: paid as entered, sign included."""
    week = flat_week(punch, starts, start)
    position.earned[week or 0]["FLAT_PAY"] += punch.flat_amount
    if punch.flat_code not in FLAT_IN_REGULAR_RATE:
        warn(f"{punch.label()}: flat code {punch.flat_code!r} is not in "
             "FLAT_IN_REGULAR_RATE. Paid, and counted in the regular rate.")
    if FLAT_IN_REGULAR_RATE.get(punch.flat_code, True):
        if week is None:
            warn(f"{punch.label()}: {punch.flat_code} {punch.flat_amount} is dated "
                 "outside the period. Paid, but left out of this period's regular "
                 "rate. Refigure overtime for the period it belongs to by hand.")
        else:
            position.flat_in_rate[week] += punch.flat_amount


def price_pto(punch, position, start, warn):
    """8.1: at the base rate. 4.5: PTO is not hours worked."""
    position.earned[0]["PTO_PAY"] += punch.pto_hours * position.base_rate
    if position.status in NO_WEEKEND_STATUS:
        warn(f"{punch.label()}: PTO for a per diem or temporary employee (8.1). "
             "Paid as entered. Confirm with Timekeeping.")
    if not 0 <= (punch.date_in - start).days < DAYS_IN_PERIOD:
        warn(f"{punch.label()}: PTO is dated outside the period. Paid.")


def price_punches(punches, positions, start, warn):
    """Price every punch into its position. Return the exceptions as
    (punch, reason) in file order."""
    by_number = {position.emp_no: position for position in positions}
    exceptions = []

    # Start of each worked shift, for dating flat amounts
    starts = defaultdict(list)
    for punch in punches:
        if punch.type in ("W", "B"):
            clock = datetime.combine(
                punch.date_in, datetime.strptime(punch.time_in, "%H%M").time())
            starts[punch.emp_no, punch.date_in].append(
                workday_of(round_to_quarter(clock)))

    for punch in punches:
        position = by_number.get(punch.emp_no)
        if position is None:
            exceptions.append((punch, "NM"))
        elif punch.is_clocked and punch.has_no_out_punch:
            exceptions.append((punch, "MO"))                              # 3.4
        elif punch.type in ("W", "B"):
            price_worked(punch, position, start, warn)
        elif punch.type == "S":
            price_standby(punch, position, start)
        elif punch.type == "P":
            price_pto(punch, position, start, warn)
        elif punch.type == "F":
            price_flat(punch, position, starts, start, warn)
        else:
            exceptions.append((punch, "RT"))
    return exceptions


# ----------------------------------------------------------------------------
# Overtime
# ----------------------------------------------------------------------------
def regular_rate(held, weeks, hours):
    """4.4: all pay that counts, divided by all hours worked, to four places."""
    if not hours:
        return ZERO
    pay = ZERO
    for position in held:
        for week in weeks:
            pay += position.flat_in_rate[week]
            pay += sum(position.earned[week][name] for name in REGULAR_RATE_FIELDS)
    return (pay / hours).quantize(RATE_PLACES, ROUND_HALF_UP)


def price_overtime(held, warn):
    """Overtime for one person, given every position that person holds (9.2).

    BASE_PAY already has straight time for every hour, so this adds the half.
    """
    # The position with more hours takes the premium; lower number on a tie.
    main = max(held, key=lambda position: position.hours_worked)
    if len({position.ot_plan for position in held}) > 1:
        warn(f"person {main.person_id}: positions are on different overtime plans. "
             f"PR-114 has no rule. Figured on plan {main.ot_plan}, from employee "
             f"{main.emp_no}, which has the most hours. Refer to Payroll.")

    days = [sum(hours) for hours in zip(*(position.day_hours for position in held))]
    if main.ot_plan == "8":
        total = sum(days)
        over_day = sum(max(day - DAILY_LIMIT, ZERO) for day in days)
        # 4.3: hours over 80 count only where they are more than the daily ones
        overtime = max(over_day, total - PERIOD_LIMIT)
        rates = (regular_rate(held, (0, 1), total), None)
        premium = overtime * rates[0] / 2
    else:
        weeks = [sum(days[:7]), sum(days[7:])]
        over = [max(hours - WEEKLY_LIMIT, ZERO) for hours in weeks]
        overtime = sum(over)
        rates = tuple(regular_rate(held, (w,), weeks[w]) for w in (0, 1))
        premium = sum(over[w] * rates[w] / 2 for w in (0, 1))

    main.ot_hours, main.ot_premium = overtime, premium
    for position in held:
        position.regular_rates = rates      # the person's rate, on every row


# ----------------------------------------------------------------------------
# Output
# ----------------------------------------------------------------------------
def to_cents(amount):
    """11.1: nearest cent, half a cent going up."""
    return amount.quantize(CENT, ROUND_HALF_UP)


def pay_row(period, position):
    """One pay file row. Each field is rounded once, here."""
    amounts = {name: to_cents(position.earned[0][name] + position.earned[1][name])
               for name in PAY_FIELDS}
    amounts["OT_PREM"] = to_cents(position.ot_premium)
    rate_1, rate_2 = position.regular_rates
    return {
        "PERIOD": period, "EMP_NO": position.emp_no,
        "PERSON_ID": position.person_id, "DEPT": position.dept,
        "OT_PLAN": position.ot_plan,
        "HRS_WORKED": to_cents(position.hours_worked),
        "OT_HRS": to_cents(position.ot_hours),
        "REG_RATE_1": f"{rate_1:.4f}",
        "REG_RATE_2": "" if rate_2 is None else f"{rate_2:.4f}",
        **amounts, "GROSS": sum(amounts.values()),
    }


def exception_row(period, punch, reason):
    return {"PERIOD": period, "EMP_NO": punch.emp_no, "SEQ": punch.seq,
            "DATE_IN": punch.date_in.strftime("%Y%m%d"),
            "TIME_IN": punch.time_in, "REASON": reason}


def write_csv(path, header, rows):
    with open(path, "w", encoding="ascii", newline="") as handle:
        writer = csv.DictWriter(handle, header, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def print_totals(period, start, punches, pay_rows, exception_rows):
    print(f"TMPAY {period}, {start} to {start + timedelta(days=13)}")
    print(f"{'Positions':<22}{len(pay_rows):>14,}")
    print(f"{'Punch records read':<22}{len(punches):>14,}")
    for name in ["HRS_WORKED", "OT_HRS"] + PAY_FIELDS + ["GROSS"]:
        print(f"{name:<22}{sum(row[name] for row in pay_rows):>14,.2f}")
    reasons = Counter(row["REASON"] for row in exception_rows)
    for reason in ("MO", "NM", "RT"):
        print(f"{'Exceptions ' + reason:<22}{reasons[reason]:>14,}")
    if exception_rows:
        print("NOT FINAL: the time on the exception file has not been paid.")


# ----------------------------------------------------------------------------
# Main line
# ----------------------------------------------------------------------------
def run(punch_path, employee_path, start, warn):
    """Price the period. Return (punches, positions, exceptions)."""
    positions = read_extract(employee_path, 50, parse_position)
    punches = read_extract(punch_path, 80, parse_punch)
    repeated = [number for number, count
                in Counter(p.emp_no for p in positions).items() if count > 1]
    if repeated:
        raise InputError("employee number on more than one master record: "
                         + ", ".join(repeated))
    positions.sort(key=lambda position: position.emp_no)

    exceptions = price_punches(punches, positions, start, warn)

    people = defaultdict(list)
    for position in positions:
        people[position.person_id].append(position)
    for held in people.values():
        price_overtime(held, warn)
    return punches, positions, exceptions


def parse_arguments(argv):
    parser = argparse.ArgumentParser(
        description="Time to gross pay for one pay period (PR-114).")
    parser.add_argument("punch_file", help="TMPUNX punch extract")
    parser.add_argument("employee_file", help="employee master extract")
    parser.add_argument("period", help="period ID, PPnnnn")
    parser.add_argument("start_date", help="first day of the period, YYYYMMDD")
    parser.add_argument("--outdir", default=".", help="folder for the output files")
    args = parser.parse_args(argv)
    if not (len(args.period) == 6 and args.period[:2] == "PP"
            and args.period[2:].isdigit()):
        parser.error("period must be PP and four digits")
    try:
        args.start = datetime.strptime(args.start_date, "%Y%m%d").date()
    except ValueError:
        parser.error("start_date must be a date, YYYYMMDD")
    if args.start.weekday() != 6:
        parser.error("start_date must be a Sunday (2.3)")
    return args


def main(argv=None):
    args = parse_arguments(argv)

    def warn(message):
        print(f"WARNING: {message}", file=sys.stderr)

    try:
        punches, positions, exceptions = run(
            args.punch_file, args.employee_file, args.start, warn)
    except (InputError, OSError, UnicodeDecodeError) as error:
        print(f"STOPPED, nothing written.\n{error}", file=sys.stderr)
        return 1

    pay_rows = [pay_row(args.period, position) for position in positions]
    exception_rows = [exception_row(args.period, punch, reason)
                      for punch, reason in exceptions]
    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    write_csv(outdir / f"{args.period}_PAY.csv", PAY_HEADER, pay_rows)
    write_csv(outdir / f"{args.period}_EXC.csv", EXC_HEADER, exception_rows)
    print_totals(args.period, args.start, punches, pay_rows, exception_rows)
    return 0


if __name__ == "__main__":
    sys.exit(main())
