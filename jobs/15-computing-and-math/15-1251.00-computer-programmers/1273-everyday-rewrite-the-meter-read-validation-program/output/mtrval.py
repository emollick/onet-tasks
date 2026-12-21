#!/usr/bin/env python3
"""MTRVAL  -  nightly meter read validation, one run per read cycle.

usage:  mtrval.py YYYYMMDD          (scheduler job CSMV0410)

Replaces mtrval.pl. The rules are flow chart MTC-FC-0410 rev 4 (03/09/26),
and "sheet n" / "triangle n" in the comments below refer to that chart.

Files, all in the current directory:
    in   mtrval.parm            parameters
         hdd_daily.csv          heating degree days by date (new in rev 4)
         reads_YYYYMMDD.dat     meter reads from the collection system
         mstr_YYYYMMDD.txt      meter master extract from CIS
    out  valout_YYYYMMDD.dat    validated reads, to CIS loader CSMV0420
         valctl_YYYYMMDD.txt    control report

Return codes:
    0  ok
    4  ok, but look at the control report (duplicate or unmatched reads)
    8  stopped, no output, reason on stderr

Needs Python 3.9 or later, standard library only.

READS  fixed width, 1-based columns
    H  2-3 cycle   4-11 cycle read date   12-19 source system
    D  2-11 account   12 commodity E/G   13-21 meter   22-29 read date
       30-31 source   32-33 trouble code   34-40 reading   41-44 route
         source:  AM ami   HH handheld   CU customer card   SK skipped
         reading: dial units, zero filled, blank on a skip, ? = dial not read
    T  2-8 count of D records   9-20 hash total of the readings

MASTER  pipe delimited, headings on the first line, one line per meter
    see the Meter class below

VALOUT  fixed width, 62 bytes
    1-10 account   11 commodity   12-20 meter (from master)   21-28 read date
    29-32 disposition BILL/ESTM/HOLD   33-34 reason   35 read type A/C/E/N
    36-42 reading   43-51 usage   52-60 expected usage   61-62 cons est
    last line: TRAILER   8-14 count of lines   15-26 total usage
"""

import csv
import re
import sys
import traceback
from collections import Counter
from dataclasses import dataclass
from datetime import date, timedelta
from decimal import Decimal, InvalidOperation
from typing import Dict, List, Optional

RC_OK = 0
RC_REVIEW = 4
RC_STOPPED = 8

DISPOSITIONS = ("BILL", "ESTM", "HOLD")

# An inactive meter may creep this many dial units before it is held (UI).
INACTIVE_CREEP = 5

# TOL line used for a rate that has no line of its own.
DEFAULT_RATE = "**"

# Master, reads and reports are plain ASCII. Latin-1 passes a stray byte
# through unchanged instead of failing on it.
ENCODING = "latin-1"

HALF = Decimal("0.5")


class StopRun(Exception):
    """The run cannot go on: message to stderr, rc 8, no output."""


# --- records -----------------------------------------------------------------

@dataclass
class Tolerance:
    """Limits for one rate, from a TOL line in mtrval.parm."""
    lo_pct: Decimal
    hi_pct: Decimal
    min_diff: Decimal           # kWh or therms


@dataclass
class Params:
    therm_factor: Decimal       # for the month of the run date
    therm_factor_text: str      # as typed in mtrval.parm, for the report
    max_est: int
    roll_hi: Decimal            # percent of dial capacity
    roll_lo: Decimal
    tolerances: Dict[str, Tolerance]

    def tolerance_for(self, rate: str) -> Tolerance:
        return self.tolerances.get(rate, self.tolerances[DEFAULT_RATE])


@dataclass
class Read:
    """One D record from the reads file."""
    key: str                    # account + commodity
    meter: str
    read_date: str
    source: str
    reading_text: str
    route: str

    @property
    def reading(self) -> Optional[int]:
        """The reading in dial units, None if blank or a dial was not read."""
        if re.fullmatch(r"[0-9]{7}", self.reading_text):
            return int(self.reading_text)
        return None


@dataclass
class ReadsFile:
    cycle: str
    count: int
    duplicates: int
    by_key: Dict[str, Read]


@dataclass
class Meter:
    """One line of the master extract, fields in file order."""
    account: str
    commodity: str              # E electric, G gas
    meter: str
    rate: str
    dials: int
    mult: Decimal
    status: str                 # A active, I inactive
    prev_reading: int           # dial units
    prev_date: str
    prev_type: str              # A actual, E estimated
    cons_est: int               # estimated bills in a row up to now
    ly_use: int                 # same billing month last year, kWh or therms
    ly_days: int
    base_day: Decimal           # kWh or therms a day with no heating
    heat_slope: Decimal         # kWh or therms per degree day

    @property
    def key(self) -> str:
        return self.account + self.commodity

    @property
    def capacity(self) -> int:
        """CAP on the chart: where the dials go round to zero."""
        return 10 ** self.dials

    def conversion(self, params: Params) -> Decimal:
        """CONV on the chart: dial units to kWh or therms."""
        if self.commodity == "G":
            return self.mult * params.therm_factor
        return self.mult


@dataclass
class Result:
    """What was decided for one meter: one valout line."""
    meter: Meter
    read_date: str
    disposition: str
    reason: str
    read_type: str              # A actual, C customer, E estimated, N none
    reading: int
    usage: int
    expected: int
    cons_est: int


# --- small helpers -----------------------------------------------------------

def round_half_up(value: Decimal) -> int:
    """Whole units, half rounds up. Not round(), which takes 478.5 to 478."""
    return int(value + HALF)


def parse_date(text: str, what: str) -> date:
    if re.fullmatch(r"[0-9]{8}", text):
        try:
            return date(int(text[:4]), int(text[4:6]), int(text[6:]))
        except ValueError:
            pass
    raise StopRun(f"bad date '{text}' in {what}")


def parse_decimal(text: str, what: str) -> Decimal:
    try:
        value = Decimal(text.strip())
    except InvalidOperation:
        value = Decimal("NaN")
    if not value.is_finite():
        raise StopRun(f"bad number '{text}' in {what}")
    return value


def parse_int(text: str, what: str) -> int:
    value = parse_decimal(text, what)
    if value != int(value):
        raise StopRun(f"'{text}' is not a whole number in {what}")
    return int(value)


def read_lines(path: str) -> List[str]:
    try:
        with open(path, encoding=ENCODING, newline="\n") as f:
            return [line.rstrip("\r\n") for line in f]
    except OSError:
        raise StopRun(f"cannot open {path}") from None


def write_lines(path: str, lines: List[str]) -> None:
    try:
        with open(path, "w", encoding=ENCODING, newline="\n") as f:
            f.writelines(line + "\n" for line in lines)
    except OSError as err:
        raise StopRun(f"cannot write {path}: {err.strerror}") from None


# --- input files (sheet 1) ---------------------------------------------------

def load_params(path: str, run_date: str) -> Params:
    """Read mtrval.parm. Stops if anything the run needs is missing."""
    month = run_date[:6]
    therm_factors: Dict[str, str] = {}
    settings: Dict[str, str] = {}
    tolerances: Dict[str, Tolerance] = {}

    for number, line in enumerate(read_lines(path), start=1):
        words = line.split("#")[0].split()
        if not words:
            continue
        where = f"{path} line {number}"
        name, values = words[0], words[1:]
        try:
            if name == "THERM_FACTOR":
                therm_factors[values[0]] = values[1]
            elif name == "TOL":
                lo_pct, hi_pct, min_diff = (
                    parse_decimal(value, where) for value in values[1:4])
                tolerances[values[0]] = Tolerance(lo_pct, hi_pct, min_diff)
            elif name in ("MAX_EST", "ROLL_HI", "ROLL_LO"):
                settings[name] = values[0]
        except (IndexError, ValueError):
            raise StopRun(f"{name} is incomplete, {where}") from None

    factor_text = therm_factors.get(month, "0")
    factor = parse_decimal(factor_text, f"{path} THERM_FACTOR {month}")
    if factor <= 0:
        raise StopRun(f"no THERM_FACTOR for {month}")
    for name in ("MAX_EST", "ROLL_HI", "ROLL_LO"):
        if name not in settings:
            raise StopRun(f"no {name} in {path}")
    if DEFAULT_RATE not in tolerances:
        raise StopRun(f"no TOL {DEFAULT_RATE} line in {path}")

    return Params(
        therm_factor=factor,
        therm_factor_text=factor_text,
        max_est=parse_int(settings["MAX_EST"], f"{path} MAX_EST"),
        roll_hi=parse_decimal(settings["ROLL_HI"], f"{path} ROLL_HI"),
        roll_lo=parse_decimal(settings["ROLL_LO"], f"{path} ROLL_LO"),
        tolerances=tolerances,
    )


def load_degree_days(path: str, run_date: str) -> Dict[date, Decimal]:
    """Read hdd_daily.csv: heating degree days (HDD65) by date."""
    degree_days = {}
    rows = csv.DictReader(read_lines(path))
    if not {"DATE", "HDD65"} <= set(rows.fieldnames or []):
        raise StopRun(f"no DATE and HDD65 headings in {path}")
    for row in rows:
        where = f"{path} line {rows.line_num}"
        day = parse_date(row["DATE"] or "", where)
        degree_days[day] = parse_decimal(row["HDD65"] or "", where)
    if parse_date(run_date, "run date") not in degree_days:
        raise StopRun(f"no degree days for {run_date} in {path}")
    return degree_days


def load_reads(path: str, run_date: str) -> ReadsFile:
    """Read and balance the reads file. The last read for a key wins."""
    cycle = None
    trailer = None
    count = reading_hash = duplicates = 0
    by_key: Dict[str, Read] = {}

    for line in read_lines(path):
        record_type = line[:1]
        if record_type == "H":
            cycle, header_date = line[1:3], line[3:11]
            if header_date != run_date:
                raise StopRun(f"reads file is for {header_date} not {run_date}")
        elif record_type == "T":
            trailer = line
        else:
            count += 1
            read = Read(key=line[1:12], meter=line[12:21],
                        read_date=line[21:29], source=line[29:31],
                        reading_text=line[33:40], route=line[40:44])
            reading_hash += read.reading or 0
            if read.key in by_key:
                duplicates += 1
            by_key[read.key] = read

    if cycle is None:
        raise StopRun("no header on reads file")
    if trailer is None:
        raise StopRun("no trailer on reads file")
    trailer_count = parse_int(trailer[1:8], "reads trailer count")
    trailer_hash = parse_int(trailer[8:20], "reads trailer hash")
    if trailer_count != count:
        raise StopRun(f"trailer count {trailer_count}, read {count}")
    if trailer_hash != reading_hash:
        raise StopRun(f"trailer hash {trailer_hash}, got {reading_hash}")
    return ReadsFile(cycle, count, duplicates, by_key)


def load_meters(path: str) -> List[Meter]:
    """Read the master extract, in file order."""
    return [parse_meter(line, f"{path} line {number}")
            for number, line in enumerate(read_lines(path), start=1)
            if number > 1 and line]


def parse_meter(line: str, where: str) -> Meter:
    """One master line. A blank number counts as zero."""
    fields = line.split("|")
    if len(fields) < 15:
        raise StopRun(f"{len(fields)} fields, need 15, in {where}")

    def whole(index: int) -> int:
        return parse_int(fields[index].strip() or "0", where)

    def amount(index: int) -> Decimal:
        return parse_decimal(fields[index].strip() or "0", where)

    meter = Meter(
        account=fields[0], commodity=fields[1], meter=fields[2],
        rate=fields[3], dials=whole(4), mult=amount(5), status=fields[6],
        prev_reading=whole(7), prev_date=fields[8], prev_type=fields[9],
        cons_est=whole(10), ly_use=whole(11), ly_days=whole(12),
        base_day=amount(13), heat_slope=amount(14))
    if meter.dials <= 0 or meter.mult <= 0:
        raise StopRun(f"DIALS and MULT must be above zero in {where}")
    return meter


# --- validation (sheets 2 and 3) ---------------------------------------------

class Validator:
    """Decides what happens to each meter."""

    def __init__(self, run_date: str, params: Params,
                 degree_days: Dict[date, Decimal]):
        self.run_date = run_date
        self.params = params
        self.degree_days = degree_days

    def validate(self, meter: Meter, read: Optional[Read]) -> Optional[Result]:
        """Sheet 2. None means an inactive meter that needs no action."""
        if meter.status == "I":
            return self.check_inactive(meter, read)

        read_date = read.read_date if read else self.run_date
        expected = self.expected_usage(meter, read_date)

        if read is None:
            return self.estimate(meter, read_date, expected, "MR")
        if read.source == "SK":
            return self.estimate(meter, read_date, expected, "SK")
        if read.meter != meter.meter:
            return self.actual(meter, read, expected, "HOLD", "MX")
        if read.reading is None:
            return self.estimate(meter, read_date, expected, "BR")
        return self.check_usage(meter, read, expected)

    def check_inactive(self, meter: Meter,
                       read: Optional[Read]) -> Optional[Result]:
        """Hold an inactive meter that is running, pass over the rest."""
        if read is None or read.source == "SK" or read.reading is None:
            return None
        moved = read.reading - meter.prev_reading
        if moved <= INACTIVE_CREEP:
            return None
        return Result(
            meter, read.read_date, "HOLD", "UI", read_type="A",
            reading=read.reading,
            usage=round_half_up(moved * meter.conversion(self.params)),
            expected=0, cons_est=meter.cons_est)

    def expected_usage(self, meter: Meter, read_date: str) -> int:
        """EXP on the chart. 0 means there is nothing to go on."""
        start = parse_date(meter.prev_date, f"PREV_DT of meter {meter.meter}")
        end = parse_date(read_date, f"read date of meter {meter.meter}")
        days = (end - start).days
        if meter.base_day > 0:                                  # triangle 1
            heating = meter.heat_slope * self.heating_between(start, end, meter)
            return round_half_up(meter.base_day * days + heating)
        if meter.ly_days > 0:
            # multiply first, so an exact half is still exact when rounded
            return round_half_up(Decimal(meter.ly_use * days) / meter.ly_days)
        return 0

    def heating_between(self, start: date, end: date, meter: Meter) -> Decimal:
        """HDD on the chart: the day after start, through end."""
        total = Decimal(0)
        day = start + timedelta(days=1)
        while day <= end:
            if day not in self.degree_days:
                raise StopRun(f"no degree days for {day:%Y%m%d}, "
                              f"needed for meter {meter.meter}")
            total += self.degree_days[day]
            day += timedelta(days=1)
        return total

    def check_usage(self, meter: Meter, read: Read, expected: int) -> Result:
        """Sheet 3, connector 4: a full reading from the right meter."""
        params = self.params
        units = read.reading - meter.prev_reading
        if units < 0:                                           # triangle 5
            if not self.is_rollover(meter, read.reading):
                reason = "OE" if meter.prev_type == "E" else "NR"
                return self.actual(meter, read, expected, "HOLD", reason)
            units += meter.capacity
        usage = round_half_up(units * meter.conversion(params))

        if expected == 0:
            return self.actual(meter, read, expected, "BILL", "NH", usage)

        # Over or under by percent AND by more than the minimum difference.
        limit = params.tolerance_for(meter.rate)                # triangle 2
        if (usage * 100 > expected * limit.hi_pct
                and usage - expected > limit.min_diff):
            return self.actual(meter, read, expected, "HOLD", "HI", usage)
        if (usage * 100 < expected * limit.lo_pct
                and expected - usage > limit.min_diff):
            reason = "ZU" if usage == 0 else "LO"
            return self.actual(meter, read, expected, "HOLD", reason, usage)
        return self.actual(meter, read, expected, "BILL", "OK", usage)

    def is_rollover(self, meter: Meter, reading: int) -> bool:
        """True if the dials went round: from near the top to near zero."""
        cap = meter.capacity
        return (meter.prev_reading * 100 >= self.params.roll_hi * cap
                and reading * 100 < self.params.roll_lo * cap)

    def actual(self, meter: Meter, read: Read, expected: int,
               disposition: str, reason: str, usage: int = 0) -> Result:
        """A line that carries the reading we were given."""
        read_type = "C" if read.source == "CU" else "A"         # triangle 4
        cons_est = meter.cons_est
        if disposition == "BILL" and read_type == "A":
            cons_est = 0        # only our own read ends a run of estimates
        return Result(meter, read.read_date, disposition, reason, read_type,
                      read.reading or 0, usage, expected, cons_est)

    def estimate(self, meter: Meter, read_date: str, expected: int,
                 reason: str) -> Result:
        """Sheet 3, connector 3: no usable reading."""
        hold_reason = None
        if expected == 0:
            hold_reason = "NH"
        elif meter.cons_est + 1 > self.params.max_est:          # triangle 3
            hold_reason = "ME"
        if hold_reason:
            return Result(meter, read_date, "HOLD", hold_reason, read_type="N",
                          reading=0, usage=0, expected=expected,
                          cons_est=meter.cons_est)

        units = round_half_up(expected / meter.conversion(self.params))
        return Result(meter, read_date, "ESTM", reason, read_type="E",
                      reading=(meter.prev_reading + units) % meter.capacity,
                      usage=expected, expected=expected,
                      cons_est=meter.cons_est + 1)


# --- output files ------------------------------------------------------------

def valout_lines(results: List[Result]) -> List[str]:
    lines = [
        f"{r.meter.account:<10}{r.meter.commodity:>1}{r.meter.meter:<9}"
        f"{r.read_date:>8}{r.disposition:>4}{r.reason:>2}{r.read_type:>1}"
        f"{r.reading:07d}{r.usage:09d}{r.expected:09d}{r.cons_est:02d}"
        for r in results]
    total = sum(r.usage for r in results)
    lines.append(f"TRAILER{len(results):07d}{total:012d}")
    return lines


def report_lines(run_date: str, params: Params, reads: ReadsFile,
                 meter_count: int, results: List[Result],
                 unmatched: List[Read], rc: int) -> List[str]:
    """The control report, same layout as mtrval.pl."""
    dispositions = Counter(r.disposition for r in results)
    reasons = Counter((r.disposition, r.reason) for r in results)
    usage = Counter()
    for r in results:
        usage[r.disposition, r.meter.commodity] += r.usage

    def count_line(label: str, count: int) -> str:
        return f"{label:<36}{count:>9}"

    lines = [
        "PATAPSCO GAS & ELECTRIC          METER READ VALIDATION          MTRVAL",
        f"CYCLE {reads.cycle}   "
        f"READ DATE {run_date[4:6]}/{run_date[6:]}/{run_date[:4]}   "
        f"THERM FACTOR {params.therm_factor_text}",
        "",
        count_line("READS ON FILE", reads.count),
        count_line("  DUPLICATES DROPPED", reads.duplicates),
        count_line("  NOT ON MASTER", len(unmatched)),
        count_line("METERS ON MASTER", meter_count),
        count_line("  INACTIVE, NO ACTION", meter_count - len(results)),
        count_line("  WRITTEN TO VALOUT", len(results)),
        "",
    ]
    for disposition in DISPOSITIONS:
        lines.append(count_line(disposition, dispositions[disposition]))
        lines.extend(count_line(f"  {reason}", count)
                     for (disp, reason), count in sorted(reasons.items())
                     if disp == disposition)

    lines += ["", "USAGE                          ELECTRIC KWH      GAS THERMS"]
    lines.extend(
        f"  {disp:<25}{usage[disp, 'E']:>16}{usage[disp, 'G']:>16}"
        for disp in DISPOSITIONS)

    if unmatched:
        lines += ["", "READS NOT ON MASTER"]
        lines.extend(
            f"  {read.key[:10]} {read.key[10:]}  METER {read.meter}"
            f"  READING {read.reading_text}  ROUTE {read.route}"
            for read in unmatched)

    lines += ["", f"RETURN CODE {rc}"]
    return lines


# --- job flow (sheet 1) ------------------------------------------------------

def run(run_date: str) -> int:
    """Validate one cycle and return 0 or 4. Raises StopRun for rc 8."""
    params = load_params("mtrval.parm", run_date)
    degree_days = load_degree_days("hdd_daily.csv", run_date)
    reads = load_reads(f"reads_{run_date}.dat", run_date)
    meters = load_meters(f"mstr_{run_date}.txt")

    validator = Validator(run_date, params, degree_days)
    decisions = [validator.validate(meter, reads.by_key.get(meter.key))
                 for meter in meters]
    results = [result for result in decisions if result is not None]

    on_master = {meter.key for meter in meters}
    unmatched = [reads.by_key[key] for key in sorted(reads.by_key)
                 if key not in on_master]
    rc = RC_REVIEW if unmatched or reads.duplicates else RC_OK

    # Nothing is written until every meter has been decided, so a run that
    # stops leaves no half-finished valout for the loader.
    write_lines(f"valout_{run_date}.dat", valout_lines(results))
    write_lines(f"valctl_{run_date}.txt",
                report_lines(run_date, params, reads, len(meters), results,
                             unmatched, rc))
    return rc


def main(args: List[str]) -> int:
    try:
        if not args or not re.fullmatch(r"[0-9]{8}", args[0]):
            raise StopRun("bad or missing date")
        return run(args[0])
    except StopRun as stop:
        print(f"MTRVAL: {stop}", file=sys.stderr)
    except Exception:
        # Left alone, Python would exit 1, which the scheduler does not know.
        traceback.print_exc()
        print("MTRVAL: unexpected error, see above", file=sys.stderr)
    return RC_STOPPED


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
