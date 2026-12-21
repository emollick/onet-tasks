"""
RUNCALC    crude run ticket settlement
Ninnescah Crude Marketing Co, Wichita

Python replacement for the VB6 program RUNCALC.EXE.
Needs Python 3.12 and nothing else.

    python runcalc.py mmyy datafolder
    python runcalc.py 0126 D:\\RUNCALC\\DATA

Reads from the data folder:
    POSTINGS.DAT  TANKS.DAT  LEASES.DAT  OWNERS.DAT  TKTSmmyy.DAT
Writes to the same folder:
    REGmmyy.OUT   run ticket register, for Revenue Accounting
    OWNmmyy.OUT   owner distribution, imported by AP

If an output file is already there and is different, it is renamed first
(REG0126.OUT.001, .002 and so on). Nothing is ever thrown away.

Ends with code 0 if both files were written, 1 if it could not run.
CHECK lines on the screen are tickets a person should look at. They do not
stop the run and they do not change the money.


READ THIS BEFORE CHANGING ANYTHING
----------------------------------
This program gives the same answers as the old one, to the penny, including
the answers that look wrong. That was the assignment. Every place where the
old program does something the User's Guide does not say is marked
"AS OLD BOX:" in the code. Do not fix one without Revenue Accounting's OK.

The old box was running version 3.2.7. The newest source anybody has is 3.2.5.
Two things in 3.2.7 are not in the source. Both were worked out from the
December 2025 register and reproduce all 539 paid tickets on it:
    1. The conservation fee is 0.144 a barrel, not 0.091.
    2. On KC grade, gravity under 35.0 is 3 cents a tenth below 35, not 2.
"""

import math
import os
import re
import struct
import sys
import textwrap
import traceback
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_EVEN, ROUND_HALF_UP

COMPANY = "NINNESCAH CRUDE MARKETING CO"
VERSION = "4.0"

TAXRATE = 0.0433        # KS severance, 8% less 3.67% ad valorem credit
FEERATE = 0.144         # KCC conservation fee, $/bbl. 3.2.5 source says 0.091
HOT_OIL = 1000          # 10 cents, in money units (see below)
MAXFOOT = 24            # the old strap arrays went from 0 to 24 ft


class RunError(Exception):
    """Something that stops the run, with a message for the operator."""


# ---------------------------------------------------------------------------
# Arithmetic the way VB6 did it
#
# Money is held as a whole number of ten-thousandths of a dollar, which is
# what VB6's Currency type is. $47.14 is 471400. Everything else is an
# ordinary floating point number, same as VB6's Double.
# ---------------------------------------------------------------------------

def vb_round(x, places):
    """VB6 Round() on a Double. An exact half goes to the even digit."""
    scale = 10.0 ** places
    y = abs(x) * scale
    whole = math.floor(y)
    part = y - whole
    if part > 0.5 or (part == 0.5 and whole % 2 == 1):
        whole += 1
    return math.copysign(whole / scale, x) if whole else 0.0


def to_money(x):
    """VB6 CCur(): Double to Currency, four decimals, half to even."""
    return int((Decimal(x) * 10000).quantize(Decimal(1), ROUND_HALF_EVEN))


def round_money(m):
    """VB6 Round(currency, 2). An exact half cent goes to the even cent."""
    return int(Decimal(m).scaleb(-2).quantize(Decimal(1), ROUND_HALF_EVEN)) * 100


def to_single(x):
    """Store a number the way a VB6 Single does, about 7 good digits."""
    return struct.unpack("<f", struct.pack("<f", x))[0]


def fmt(x, places=2):
    """VB6 Format$(number, "0.00"). An exact half goes up, not to even."""
    d = Decimal("%.15g" % x).quantize(Decimal(1).scaleb(-places), ROUND_HALF_UP)
    return str(abs(d)) if d == 0 else str(d)


def fmt_money(m):
    """VB6 Format$(currency, "0.00")."""
    d = (Decimal(m) / 10000).quantize(Decimal("0.01"), ROUND_HALF_UP)
    return str(abs(d)) if d == 0 else str(d)


_NUMBER = re.compile(r"[+-]?(\d+\.?\d*|\.\d+)([eEdD][+-]?\d+)?")


def cdbl(s):
    """VB6 CDbl(): commas are fine, but blank or letters are an error."""
    s = s.strip().replace(",", "")
    if not _NUMBER.fullmatch(s):
        raise ValueError(s)
    return float(s.upper().replace("D", "E"))


def val(s):
    """VB6 Val(): reads digits until it meets something that is not a number.

    AS OLD BOX: a comma or a colon stops it. Val("1,042.18") is 1 and
    Val("13:30") is 13.
    """
    m = _NUMBER.match("".join(s.split()))
    return float(m.group().upper().replace("D", "E")) if m else 0.0


def to_date(s):
    """VB6 CDate() for the ways a date is likely to be keyed."""
    s = s.strip()
    m = re.fullmatch(r"(\d{1,2})[/-](\d{1,2})[/-](\d{4}|\d{2})", s)
    if m:
        mm, dd, yy = (int(g) for g in m.groups())
        if yy < 100:
            yy += 2000 if yy < 30 else 1900
        return date(yy, mm, dd)
    m = re.fullmatch(r"(\d{4})[/-](\d{1,2})[/-](\d{1,2})", s)
    if m:
        return date(*(int(g) for g in m.groups()))
    raise ValueError(s)


# ---------------------------------------------------------------------------
# Reading the files
# ---------------------------------------------------------------------------

def read_lines(folder, name):
    path = os.path.join(folder, name)
    try:
        with open(path, encoding="latin-1") as f:
            return f.read().split("\x1a")[0].splitlines()
    except FileNotFoundError:
        raise RunError("Cannot find " + path) from None


def read_table(folder, name, columns):
    """Rows of a | file as trimmed fields, skipping * headings and blanks."""
    rows = []
    for number, line in enumerate(read_lines(folder, name), 1):
        if line.startswith("*") or len(line) <= 5:
            continue
        fields = [f.strip() for f in line.split("|")]
        if len(fields) < columns:
            raise RunError("%s line %d is short: %s" % (name, number, line))
        rows.append((number, fields))
    return rows


def convert(name, number, func, text):
    try:
        return func(text)
    except ValueError:
        raise RunError('%s line %d: cannot read "%s"' % (name, number, text)) from None


def load_postings(folder):
    """List of (grade, effective date, price) in file order."""
    name = "POSTINGS.DAT"
    return [(f[2], convert(name, n, to_date, f[1]),
             to_money(convert(name, n, cdbl, f[3])))
            for n, f in read_table(folder, name, 4)]


def load_tanks(folder):
    """{(lease, tank): {foot: (barrels at foot, barrels per inch)}}"""
    name = "TANKS.DAT"
    tanks = {}
    strap = None
    for number, f in read_table(folder, name, 3):
        if f[0] == "T":
            strap = {}
            tanks.setdefault((f[1], f[2]), strap)   # first one listed is used
        elif f[0] == "F":
            if strap is None or len(f) < 4:
                raise RunError("%s line %d is out of place" % (name, number))
            foot = int(convert(name, number, cdbl, f[1]))
            if not 0 <= foot <= MAXFOOT:
                raise RunError("%s line %d: foot %d is over the %d ft limit"
                               % (name, number, foot, MAXFOOT))
            strap[foot] = (convert(name, number, cdbl, f[2]),
                           convert(name, number, cdbl, f[3]))
    return tanks


class Lease:
    def __init__(self, number, grade, bonus, trucking, tax_code):
        self.number = number
        self.grade = grade
        self.bonus = bonus
        self.trucking = trucking
        self.tax_code = tax_code
        self.tickets = 0
        self.gross = self.tax = self.fee = 0


def load_leases(folder):
    name = "LEASES.DAT"
    return [Lease(f[0], f[4], to_money(convert(name, n, cdbl, f[5])),
                  to_money(convert(name, n, cdbl, f[6])), f[7])
            for n, f in read_table(folder, name, 8)]


class Owner:
    def __init__(self, f):
        self.lease, self.number, self.name, self.type = f[0:4]
        self.decimal_text = f[4]
        self.status = f[5]
        # AS OLD BOX: the decimal was held as a Single, good to about seven
        # digits, so 0.06250137 is not quite 0.06250137. On a large lease this
        # moves a penny or two between owners. The lease still balances.
        self.decimal = to_single(val(f[4]))


def load_owners(folder):
    return [Owner(f) for _, f in read_table(folder, "OWNERS.DAT", 6)]


# ---------------------------------------------------------------------------
# Gauging, gravity and price
# ---------------------------------------------------------------------------

def gauge_inches(s):
    """"12-07.25" is 12 ft 7 1/4 in. Returns inches."""
    feet, dash, inches = s.partition("-")
    if not dash:
        raise ValueError(s)
    return val(feet) * 12 + val(inches)


def strap_volume(tanks, lease, tank, gauge):
    """Barrels in the tank at a gauge. KeyError if the tank has no strap."""
    strap = tanks[lease, tank]
    inches = gauge_inches(gauge)
    # AS OLD BOX: the gauge is rounded to a whole inch before the foot is
    # picked, so the last half inch under an even foot uses the next foot's
    # line and works backward from it. Usually a few hundredths of a barrel.
    foot = int(round(inches) / 12)
    if not 0 <= foot <= MAXFOOT:
        raise KeyError(gauge)
    base, rate = strap.get(foot, (0.0, 0.0))
    return vb_round(base + (inches - foot * 12) * rate, 2)


def api_at_60(observed, temp):
    """Table 5A, hydrometer reading to gravity at 60 degrees."""
    dt = temp - 60
    glass = 1 - 0.00001278 * dt - 0.0000000062 * dt * dt
    rho_t = 141.5 * 999.012 / (131.5 + observed) * glass
    rho = rho_t
    for _ in range(12):
        a = 341.0957 / (rho * rho)
        rho = rho_t / math.exp(-a * dt * (1 + 0.8 * a * dt))
    return vb_round(141.5 * 999.012 / rho - 131.5, 1)


def ctl(api, temp):
    """Table 6A, volume correction to 60 degrees, four places."""
    dt = temp - 60
    rho = 141.5 * 999.012 / (131.5 + api)
    a = 341.0957 / (rho * rho)
    return vb_round(math.exp(-a * dt * (1 + 0.8 * a * dt)), 4)


def gravity_deduction(api, grade):
    """Cents off for gravity. EKS is posted flat."""
    if grade == "EKS":
        return 0
    if grade == "KC" and api < 35:
        # Not in the 3.2.5 source or the User's Guide. From the December 2025
        # register: $1.00 at 35.0, then 3 cents for each tenth below it. SCK
        # loads under 35 on the same register are still 2 cents all the way.
        return 10000 + round((35 - api) * 10) * 300
    if api < 40:
        return round((40 - api) * 10) * 200
    if api > 45:
        return round((api - 45) * 10) * 200
    return 0


def posted_price(postings, grade, day):
    # AS OLD BOX: takes the LAST LINE IN THE FILE dated on or before the crude
    # day, not the latest date. A corrected bulletin keyed at the bottom of the
    # file therefore overrides every later bulletin for that grade as well.
    price = 0
    for g, effective, posted in postings:
        if g == grade and effective <= day:
            price = posted
    return price


# ---------------------------------------------------------------------------
# The register
# ---------------------------------------------------------------------------

REG_HEADING = (
    "TICKET".ljust(8) + "RUN DATE".ljust(11) + "LEASE".ljust(6) + "TANK".ljust(5)
    + "T".ljust(2) + "GOV".rjust(9) + "API60".rjust(7) + "CTL-O".rjust(8)
    + "CTL-C".rjust(8) + "BS&W".rjust(6) + "NET BBL".rjust(10) + "POST".rjust(7)
    + "GRAV".rjust(7) + "BONUS".rjust(7) + "TRUCK".rjust(7) + "HOT".rjust(6)
    + "PRICE".rjust(8) + "GROSS".rjust(12) + "SEV TAX".rjust(10) + "FEE".rjust(8)
    + "NET VALUE".rjust(12))


def found_in(ticket, numbers):
    """Which earlier ticket numbers hold these digits. For the screen only."""
    end = 0
    start_at = "".join(numbers).find(ticket)
    hits = []
    for n in numbers:
        begin, end = end, end + len(n)
        if begin < start_at + len(ticket) and end > start_at:
            hits.append(n)
    return " followed by ".join(hits)


def process_tickets(tickets, postings, tanks, leases, check):
    """Figure every ticket. Returns (register lines, total net value).

    AS OLD BOX: the old program ran under "On Error Resume Next". When it could
    not read a field or find a tank it did not stop and did not say so. It kept
    whatever number was left over from the ticket before and paid on that. The
    variables set to zero just below are the ones that carry over, and each
    try/except leaves the leftover in place and reports it on the screen.
    """
    by_number = {}
    for lease in leases:
        by_number.setdefault(lease.number, lease)

    open_temp = close_temp = obs_grav = obs_temp = bsw = 0.0
    open_vol = close_vol = 0.0
    run_day = date(1899, 12, 30)        # VB6's day zero
    post = grav = price = 0
    # where a leftover tank volume came from, for the screen message
    volume_from = {"opening": "nothing", "closing": "nothing"}

    seen = ""
    seen_numbers = []
    day_early = []
    read = paid = dups = voids = 0
    t_net = 0.0
    t_gross = t_tax = t_fee = t_value = 0
    lines = []

    for line in tickets:
        if line.startswith("*") or len(line) < 20:
            continue
        read += 1
        f = [x.strip() for x in line.split("|")]
        ticket = f[0]
        complete = len(f) >= 18
        f += [""] * (18 - len(f))

        # AS OLD BOX: the numbers already paid are run together in one long
        # string and the new number is searched for anywhere in it. A five
        # digit number can turn up inside a six digit one, or across two
        # neighbors, and then a good ticket is skipped as a duplicate.
        if ticket in seen:
            dups += 1
            if ticket in seen_numbers:
                check(ticket, "keyed twice, second one skipped")
            else:
                check(ticket, "NOT PAID. Not a real duplicate, but its digits turn "
                              "up in " + found_in(ticket, seen_numbers))
            continue
        seen += ticket
        seen_numbers.append(ticket)

        # crude day is 7 to 7
        try:
            run_day = to_date(f[1])
        except ValueError:
            check(ticket, 'date "%s" not readable, used the last ticket\'s' % f[1])
        # AS OLD BOX: a time with a colon in it reads as just the hour, which is
        # always under 700, so the ticket goes back to the day before.
        if val(f[2]) < 700:
            run_day -= timedelta(days=1)
            if ":" in f[2] and val(f[2].replace(":", "")) >= 700:
                day_early.append(ticket)

        lease_no, tank, kind = f[3], f[4], f[5]

        def number(text, what, leftover):
            try:
                return cdbl(text)
            except ValueError:
                check(ticket, '%s "%s" not readable, used %g left over from the '
                              'ticket before' % (what, text, leftover))
                return leftover

        open_temp = number(f[7], "open temp", open_temp)
        if kind == "T":
            close_temp = number(f[9], "close temp", close_temp)
        obs_grav = number(f[10], "observed gravity", obs_grav)
        obs_temp = number(f[11], "observed temp", obs_temp)
        bsw = number(f[12], "BS&W", bsw)

        # AS OLD BOX: a line with fields missing off the end counts as void.
        if f[17] == "V" or not complete:
            voids += 1
            if not complete:
                check(ticket, "line has fields missing, counted as void")
            continue

        lease = by_number.get(lease_no)
        api = api_at_60(obs_grav, obs_temp)
        # AS OLD BOX: the gravity routine took 60 off the observed temperature
        # and handed it back that way, so from here on 100 degrees is 40. That
        # is why the hot oil deduction below never comes off.
        obs_temp -= 60

        # volume
        if kind == "L":
            # AS OLD BOX: Val() stops at a comma, see val()
            if "," in f[13] or "," in f[14]:
                check(ticket, 'meter reading "%s" has a comma, read as %g bbl'
                              % (f[13], val(f[13])))
            gov = vb_round(val(f[13]) * val(f[14]), 2)
            ctl_open = ctl(api, open_temp)
            ctl_close = 0.0
            net = vb_round(gov * ctl_open * (1 - bsw / 100), 2)
        else:
            volumes = {"opening": open_vol, "closing": close_vol}
            for which, gauge in (("opening", f[6]), ("closing", f[8])):
                try:
                    volumes[which] = strap_volume(tanks, lease_no, tank, gauge)
                    volume_from[which] = ticket
                except (KeyError, ValueError):
                    why = ("gauge %s not usable" % gauge
                           if (lease_no, tank) in tanks else
                           "lease %s tank %s is not in TANKS.DAT" % (lease_no, tank))
                    check(ticket, "%s, used %s volume left over from ticket %s"
                                  % (why, which, volume_from[which]))
            open_vol, close_vol = volumes["opening"], volumes["closing"]
            gov = open_vol - close_vol
            ctl_open = ctl(api, open_temp)
            ctl_close = ctl(api, close_temp)
            net = vb_round((open_vol * ctl_open - close_vol * ctl_close)
                           * (1 - bsw / 100), 2)

        # price
        hot = HOT_OIL if obs_temp > 90 else 0
        if lease:
            post = posted_price(postings, lease.grade, run_day)
            grav = gravity_deduction(api, lease.grade)
            price = post - grav + lease.bonus - lease.trucking - hot
            if post == 0:
                check(ticket, "no posted price for grade " + lease.grade)

        # money
        gross = round_money(to_money(net * (price / 10000)))
        tax = 0
        if lease is None or lease.tax_code == "T":
            tax = to_money(cdbl(fmt(gross / 10000 * TAXRATE)))
        fee = to_money(cdbl(fmt(net * FEERATE)))
        value = gross - tax - fee

        paid += 1
        t_net += net
        t_gross += gross
        t_tax += tax
        t_fee += fee
        t_value += value

        if lease is None:
            # AS OLD BOX: counted in the totals, but no line is printed and no
            # owner is paid, so the two files will not balance.
            check(ticket, "lease %s is not in LEASES.DAT. FIX THIS AND RUN AGAIN"
                          % lease_no)
            continue

        lease.gross += gross
        lease.tax += tax
        lease.fee += fee
        lease.tickets += 1

        lines.append(
            ticket.ljust(8) + run_day.strftime("%m/%d/%Y").ljust(11)
            + lease_no.ljust(6) + tank.ljust(5) + kind.ljust(2)
            + fmt(gov).rjust(9) + fmt(api, 1).rjust(7)
            + fmt(ctl_open, 4).rjust(8) + fmt(ctl_close, 4).rjust(8)
            + fmt(bsw).rjust(6) + fmt(net).rjust(10)
            + fmt_money(post).rjust(7) + fmt_money(-grav).rjust(7)
            + fmt_money(lease.bonus).rjust(7) + fmt_money(-lease.trucking).rjust(7)
            + fmt_money(-hot).rjust(6) + fmt_money(price).rjust(8)
            + fmt_money(gross).rjust(12) + fmt_money(tax).rjust(10)
            + fmt_money(fee).rjust(8) + fmt_money(value).rjust(12))

    if day_early:
        check("TIMES", "%d tickets have a colon in the time (13:30, not 1330) and "
                       "were dated a day early:\n%s"
                       % (len(day_early), textwrap.fill(
                           " ".join(day_early), 78, initial_indent=" " * 16,
                           subsequent_indent=" " * 16)))
    lines.append(
        "TOTALS  READ %d  PAID %d  DUP %d  VOID %d  NET BBL %s  GROSS %s"
        "  SEV TAX %s  FEE %s  NET VALUE %s"
        % (read, paid, dups, voids, fmt(t_net), fmt_money(t_gross),
           fmt_money(t_tax), fmt_money(t_fee), fmt_money(t_value)))
    return lines, t_value


# ---------------------------------------------------------------------------
# The owner file
# ---------------------------------------------------------------------------

OWN_HEADING = (
    "LEASE".ljust(6) + "OWNER".ljust(7) + "NAME".ljust(36) + "TY".ljust(3)
    + "S".ljust(2) + "DECIMAL".rjust(11) + "GROSS".rjust(13) + "SEV TAX".rjust(11)
    + "FEE".rjust(10) + "NET".rjust(13))


def distribute(leases, owners, check):
    """Split each lease among its owners. Returns (lines, total net)."""
    def share(owner, amount):
        return to_money(vb_round(owner.decimal * (amount / 10000), 2))

    lines = []
    total = 0
    for lease in leases:
        if not lease.tickets:
            continue
        interest = [o for o in owners if o.lease == lease.number]
        if not interest:
            check("LEASE " + lease.number, "has oil but no owners in OWNERS.DAT")
            continue
        added = sum(Decimal(str(val(o.decimal_text))) for o in interest)
        if added != 1:
            check("LEASE " + lease.number,
                  "owner decimals add to %s, not 1.00000000" % added)
        left_gross, left_tax, left_fee = lease.gross, lease.tax, lease.fee
        for o in interest:
            if o is interest[-1]:       # last one takes the odd pennies
                gross, tax, fee = left_gross, left_tax, left_fee
            else:
                gross = share(o, lease.gross)
                tax = share(o, lease.tax)
                fee = share(o, lease.fee)
                left_gross -= gross
                left_tax -= tax
                left_fee -= fee
            net = gross - tax - fee
            total += net
            lines.append(
                lease.number.ljust(6) + o.number.ljust(7) + o.name.ljust(36)
                + o.type.ljust(3) + o.status.ljust(2) + o.decimal_text.rjust(11)
                + fmt_money(gross).rjust(13) + fmt_money(tax).rjust(11)
                + fmt_money(fee).rjust(10) + fmt_money(net).rjust(13))
    lines.append("TOTALS  LINES %d  NET %s" % (len(lines), fmt_money(total)))
    return lines, total


# ---------------------------------------------------------------------------
# Running it
# ---------------------------------------------------------------------------

def write_output(folder, name, lines):
    """Write with Windows line ends. Keep any different file already there."""
    path = os.path.join(folder, name)
    data = "".join(x + "\r\n" for x in lines).encode("latin-1")
    if os.path.exists(path):
        with open(path, "rb") as f:
            if f.read() == data:
                return path
        n = 1
        while os.path.exists("%s.%03d" % (path, n)):
            n += 1
        os.rename(path, "%s.%03d" % (path, n))
        print("The %s already there was kept as %s.%03d" % (name, name, n))
    with open(path, "wb") as f:
        f.write(data)
    return path


def run(period, folder):
    if not re.fullmatch(r"(0[1-9]|1[0-2])\d\d", period):
        raise RunError('Month has to be mmyy, for example 0126. Got "%s"' % period)
    if not os.path.isdir(folder):
        raise RunError("Cannot find the data folder " + folder)

    checks = []

    def check(what, message):
        checks.append("  CHECK %-7s %s" % (what, message))

    postings = load_postings(folder)
    tanks = load_tanks(folder)
    leases = load_leases(folder)
    owners = load_owners(folder)
    tickets = read_lines(folder, "TKTS" + period + ".DAT")

    register, reg_net = process_tickets(tickets, postings, tanks, leases, check)
    owner_file, own_net = distribute(leases, owners, check)

    # No date in the heading, so a rerun on the same files is the same file.
    title = "RUNCALC %s   %s   %%s   PERIOD %s" % (VERSION, COMPANY, period)
    paths = [
        write_output(folder, "REG" + period + ".OUT",
                     [title % "RUN TICKET REGISTER", REG_HEADING] + register),
        write_output(folder, "OWN" + period + ".OUT",
                     [title % "OWNER DISTRIBUTION", OWN_HEADING] + owner_file)]

    for line in checks:
        print(line)
    if checks:
        print("Look at the CHECK lines above. The files were still written.")
    print(register[-1])
    print(owner_file[-1])
    if reg_net == own_net:
        print("Register and owner file balance.")
    else:
        print("*** REGISTER AND OWNER FILE DO NOT BALANCE. Do not send to AP. ***")
    for path in paths:
        print("Wrote " + path)


def main(args):
    if len(args) != 2:
        print("usage:   python runcalc.py mmyy datafolder")
        print("example: python runcalc.py 0126 D:\\RUNCALC\\DATA")
        return 1
    try:
        # a folder in quotes ending in \ arrives with a stray quote on it
        run(args[0], args[1].rstrip('"'))
    except (RunError, OSError) as e:
        print("RUNCALC did not run. %s" % e)
        return 1
    except Exception:
        traceback.print_exc()
        print("RUNCALC did not run. Save the lines above for whoever looks after it.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
