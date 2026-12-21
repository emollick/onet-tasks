# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## delq.ini

[Open the file](output/delq.ini) · INI file, 5 KB

```
# delq.ini - configuration for DELQ, employer delinquency assessment
# Bay Counties Floor Coverers Trust Funds
#
# Read by delq.py at the start of every run; a change takes effect with the
# next run.  Release history is in the header of delq.py.
#
# Keep each comment on a line of its own.  Text after a value on the same
# line is read as part of the value.
#
# "Changed by" says who may decide on a change.  Application Programming
# makes the edit, under a CR except for the yearly [holidays] line.


# Input and output files.  Paths are relative to the directory the job is
# started in, /opt/jobs/delq at Drumm Street.
# Changed by: Application Programming, together with jobs CTXTR and DELQM.
[files]
# Input.  Employer master, from CONTRIB by job CTXTR.
employers = in/employers.csv
# Input.  Hours reported by work month, from CONTRIB by CTXTR.
hours = in/hours.csv
# Input.  Payments and returned checks, from CONTRIB by CTXTR.
payments = in/payments.csv
# Input.  Contribution rates by first work month.  Not from CTXTR:
# Contributions keeps this file up and adds rows each July, never changing
# old ones (CR-1602).
rates = in/rates.csv
# Output.  Assessments, loaded to CONTRIB by Contributions.
assess = out/assess.csv
# Output.  Letter file for Presidio Print & Mail (CR-1398, CR-1958).
letters = out/letters.txt
# Output.  Counts, totals, warnings and return code (CR-1602).
log = out/delq.log


# Days of the month after the work month (Trust Agreement Art. VI, CR-1187).
# They have no effective date: a change applies to every open work month,
# old ones included.
# Changed by: the trustees, by amending the Trust Agreement.
[dates]
# Day contributions are due.  Interest runs from it.  Never moved for a
# weekend or holiday (CR-1466).
due_day = 15
# Last day to pay without being assessed.  Moved by the program to the next
# business day when it falls on a weekend or a [holidays] date (CR-1466).
grace_day = 25


# Collection terms.  The section name gives the first work month the terms
# apply to, [terms YYYY-MM]; they hold until the next section starts.  The
# work month decides, not the run date, so leave old sections alone: old
# months can still be open (CR-1677).  To change the terms add a section
# with all four keys.
# Changed by: trustees' resolution only.

# Work months January 2019 to June 2023.  An earlier work month stops the
# run with DELQ-E04.
[terms 2019-01]
# LD, percent of the amount short at the grace date.
ld_pct = 10
# Least LD, dollars, per employer and work month (CR-1254, resolution
# 2019-07).
ld_min = 50.00
# Simple interest, percent per year of 365 days.
int_pct = 7
# Funds that carry no LD: fund codes separated by commas, no spaces.  VH is
# vacation money withheld from members' wages.  It belongs in this section
# too: the rule covers every month still open at the June 2022 run, whatever
# its work month (CR-1530, resolution 2022-03).
ld_exempt = VH

# Work months from July 2023 on (CR-1677, resolution 2023-05).
[terms 2023-07]
# LD, percent of the amount short at the grace date.
ld_pct = 15
# Least LD, dollars, per employer and work month (CR-1254).
ld_min = 50.00
# Simple interest, percent per year of 365 days.
int_pct = 10
# Funds that carry no LD: fund codes separated by commas, no spaces
# (CR-1530).
ld_exempt = VH


# Changed by: trustees' resolution only.
[limits]
# Dollars.  A work month short by less than this over all funds together is
# left out; exactly this much is assessed (CR-1906, resolution 2025-09).  No
# effective date: it applies to every open work month.
tolerance = 5.00


# Federal Reserve bank holidays, used to move the grace date (CR-1466).
# One key per year, YYYY = MM/DD, MM/DD, ...  Use the day the Reserve Banks
# close: a Sunday holiday is listed on the Monday.  They do not close on
# another day for a Saturday holiday, so it is listed on the Saturday.
# Add next year's line every December.  If the run year has no line the run
# warns, DELQ-W04 (CR-1906), and grace dates move for weekends only.
# Keep the old lines: old work months still open need them, and the program
# does not warn about those years.
# Changed by: Application Programming, from the Federal Reserve calendar.
[holidays]
2019 = 01/01, 01/21, 02/18, 05/27, 07/04, 09/02, 10/14, 11/11, 11/28, 12/25
2020 = 01/01, 01/20, 02/17, 05/25, 07/04, 09/07, 10/12, 11/11, 11/26, 12/25
2021 = 01/01, 01/18, 02/15, 05/31, 07/05, 09/06, 10/11, 11/11, 11/25, 12/25
2022 = 01/01, 01/17, 02/21, 05/30, 06/20, 07/04, 09/05, 10/10, 11/11, 11/24, 12/26
2023 = 01/02, 01/16, 02/20, 05/29, 06/19, 07/04, 09/04, 10/09, 11/11, 11/23, 12/25
2024 = 01/01, 01/15, 02/19, 05/27, 06/19, 07/04, 09/02, 10/14, 11/11, 11/28, 12/25
2025 = 01/01, 01/20, 02/17, 05/26, 06/19, 07/04, 09/01, 10/13, 11/11, 11/27, 12/25
2026 = 01/01, 01/19, 02/16, 05/25, 06/19, 07/04, 09/07, 10/12, 11/11, 11/26, 12/25
2027 = 01/01, 01/18, 02/15, 05/31, 06/19, 07/05, 09/06, 10/11, 11/11, 11/25, 12/25
```

## delq.py

[Open the file](output/delq.py) · Python code, 24 KB

```
#!/usr/bin/env python3
"""DELQ - employer delinquency assessment, Bay Counties Floor Coverers
Trust Funds.

Works out what each employer owes for late or short contributions: the
unpaid contributions, liquidated damages (LD) and interest.  Every open
work month in the CONTRIB extract is calculated again from nothing as of
the run date; nothing is carried forward from the last run (CR-1187).

Run:     python3 delq.py [--config delq.ini] [--asof MM/DD/YYYY]
         --asof is the run date, default today.  Job DELQM runs it on the
         last business day of the month at 6:00 pm.
Reads:   delq.ini, employers.csv, hours.csv, payments.csv, rates.csv
Writes:  assess.csv, letters.txt, delq.log
         (paths for all but delq.ini are in delq.ini [files])
Returns: 0 finished
         4 finished with warnings (DELQ-W..), see delq.log
         8 stopped on an error (E01, E03, E04), no files written; or
           finished but out of balance (E08), files written, do not use
         1 or 2 come from Python, not DELQ: 1 for a traceback (such as a
           missing input file), 2 for a bad command line

Terms used in the comments
  work month  month the hours were worked, held as text YYYY-MM
  due date    15th of the next month; interest is counted from it
  grace date  25th of the next month, or the next business day; the last
              day to pay without being assessed
  short       owed for a fund less what came in by the grace date
  LD          liquidated damages, a percentage of short

Revisions
  1.0   04/08/2019  MB  CR-1187  Original program
  1.1   10/21/2019  MB  CR-1254  Minimum LD, $50 per employer and work month
  1.1.1 01/27/2020  MB  CR-1291  Emergency fix, December work month
  1.2   02/16/2021  MB  CR-1398  Letter file for the mailing vendor
  1.3   09/13/2021  SM  CR-1466  Grace date moves to the next business day
  1.4   06/06/2022  SM  CR-1530  No LD on Vacation and Holiday
  2.0   03/20/2023  SM  CR-1602  Rates by work month, log, return codes
  2.1   07/17/2023  SM  CR-1677  LD 15%, interest 10% from July 2023 work month
  2.2   02/12/2024  SM  CR-1719  Decimal arithmetic, rounding to match the GL
  2.3   08/19/2024  SM  CR-1783  Returned checks backed out
  2.4   05/12/2025  BR  CR-1841  Hold codes L and P
  2.5   01/20/2026  BR  CR-1906  $5 tolerance, missing holiday year warning
  2.6   09/14/2026  BR  CR-1958  Letter file in Presidio Print & Mail layout
"""

import argparse
import configparser
import csv
import sys
from datetime import date, datetime, timedelta
from decimal import Decimal, ROUND_HALF_UP

# Program version, printed on the first line of the log.
VER = '2.6'
# Fund codes as they appear in rates.csv and payments.csv: Health and
# Welfare, Pension, Vacation and Holiday, Apprenticeship and Training.
# A payment row with any other fund code is never looked at.
FUNDS = ('HW', 'PN', 'VH', 'AP')
# Letter file record length, not counting the CRLF (CR-1958).
RL = 160
# Our client number at Presidio Print & Mail; starts every account number
# in the letter file (CR-1958).
PFX = '47'
# Warnings, in the order found.  main() copies them to the log, and any
# entry at all makes the return code 4 (CR-1602).
WARN = []
# Zero dollars or hours.  Sums start from it so that they are Decimal even
# when there is nothing to add (CR-1719).
D0 = Decimal('0.00')


def pd(s):
    """Parse date: MM/DD/YYYY text to a date.  Nothing to do with pandas."""
    return datetime.strptime(s.strip(), '%m/%d/%Y').date()


def rnd(x):
    """Round Decimal x to whole cents, halves up, and return it.

    The general ledger rounds this way (CR-1719).  Python's round() takes
    halves to the even cent and would put us pennies off the GL again.
    """
    return x.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)


def die(msg):
    """Print msg on stderr and stop with return code 8.

    DELQM pages Operations on 8 (CR-1602).  Every call comes before the
    output files are opened, so assess.csv, letters.txt and delq.log are
    left as the previous run wrote them.
    """
    print(msg, file=sys.stderr)
    sys.exit(8)


def warn(msg):
    """Add msg to the warnings for the log; the run goes on (CR-1602)."""
    WARN.append(msg)


def load_cfg(p):
    """Read the configuration file at path p and return the ConfigParser.

    Messages: DELQ-E01, stops, if the file cannot be opened.
    """
    c = configparser.ConfigParser()
    # read() does not fail on a missing file; it returns an empty list.
    if not c.read(p):
        die('DELQ-E01 config file not found: ' + p)
    return c


def load_hol(cfg):
    """Return the set of bank holiday dates from [holidays] (CR-1466).

    cfg  the configuration; each key is a year, each value a list of MM/DD
    """
    hol = set()
    for y, v in cfg['holidays'].items():
        for s in v.split(','):
            hol.add(pd(s.strip() + '/' + y))
    return hol


def load_rates(p):
    """Read rates.csv at path p (CR-1602).

    Returns {(fund, class): [(first work month YYYY-MM, rate), ...]}, rates
    in dollars per hour, each list in work month order.
    """
    rt = {}
    with open(p, newline='') as f:
        for r in csv.DictReader(f):
            rt.setdefault((r['FUND'], r['CLASS']), []).append(
                (r['EFF'], Decimal(r['RATE'])))
    # rate() depends on this order.  Contributions adds rows each July and
    # they need not be in order in the file.
    for v in rt.values():
        v.sort()
    return rt


def rate(rt, f, c, wm):
    """Return the hourly rate in force for a work month (CR-1602).

    rt  table from load_rates()
    f   fund code
    c   class, J journeyman or A apprentice
    wm  work month, YYYY-MM

    The work month decides, not the run date, so a June month still open in
    August stays at the June rate.

    Messages: DELQ-E03, stops, if no rate starts on or before wm.  A missing
    row for a new year is not noticed: the last rate is simply used again.
    """
    x = None
    # Oldest first, so the last match is the latest rate that applies.
    # YYYY-MM text compares in date order.
    for eff, v in rt.get((f, c), []):
        if eff <= wm:
            x = v
    if x is None:
        die('DELQ-E03 no rate for %s.%s work month %s' % (f, c, wm))
    return x


def load_er(p):
    """Read employers.csv at path p.

    Returns {employer number: row}, the row a dict keyed by column heading.
    Numbers stay as text to keep leading zeros.
    """
    er = {}
    with open(p, newline='') as f:
        for r in csv.DictReader(f):
            # write_ltr() holds the letter for anything but an empty string,
            # so a stray blank here would stop an employer's letters (CR-1841).
            r['HOLD'] = r['HOLD'].strip()
            er[r['ERNO']] = r
    return er


def load_hrs(p):
    """Read hours.csv at path p, keeping only the latest report per month.

    Returns {(employer number, work month): (SEQ, {class: hours})}.
    """
    h = {}
    with open(p, newline='') as f:
        for r in csv.DictReader(f):
            k = (r['ERNO'], r['WM'])
            s = int(r['SEQ'])
            # An amended report has a higher SEQ and replaces the whole
            # earlier report (CR-1187), so start again with no classes: one
            # left off the amendment must not survive from the original.
            if k not in h or s > h[k][0]:
                h[k] = (s, {})
            # Lower SEQ rows can also come later in the file; pass them over.
            if s == h[k][0]:
                d = h[k][1]
                d[r['CLASS']] = d.get(r['CLASS'], D0) + Decimal(r['HOURS'])
    return h


def load_pay(p):
    """Read payments.csv at path p, leaving out checks the bank returned.

    Returns {(employer number, work month, fund): [(date received, amount),
    ...]}, amounts in dollars, in file order.

    Messages: DELQ-W03 for a returned item whose receipt is not in the file.
    """
    py = {}
    with open(p, newline='') as f:
        rows = list(csv.DictReader(f))
    # Returned items have to be known before any payment is taken, so the
    # file is read whole and gone through more than once (CR-1783).
    # TYPE is P payment or R returned item; REF on an R row is the receipt
    # number of the check that came back.
    ok = set(r['RCPT'] for r in rows if r['TYPE'] == 'P')
    bad = set()
    for r in rows:
        if r['TYPE'] == 'R':
            if r['REF'] in ok:
                bad.add(r['REF'])
            else:
                # Normally the check was for a month that has since closed
                # and left the extract, and there is nothing to do.
                warn('DELQ-W03 returned item %s, receipt %s not in extract'
                     % (r['RCPT'], r['REF']))
    for r in rows:
        # A check comes back whole, so every row of the receipt is dropped.
        # The R row's own fund and amount are not used (CR-1783).
        if r['TYPE'] != 'P' or r['RCPT'] in bad:
            continue
        k = (r['ERNO'], r['WM'], r['FUND'])
        py.setdefault(k, []).append((pd(r['RDATE']), Decimal(r['AMT'])))
    return py


def due(wm, dom):
    """Return day dom of the month after work month wm (YYYY-MM)."""
    y, m = int(wm[:4]), int(wm[5:7])
    # For December m // 12 is 1 and m % 12 is 0, which gives January of the
    # next year.  Plain m + 1 gave month 13 and failed (CR-1291).
    return date(y + m // 12, m % 12 + 1, dom)


def grace(wm, cfg, hol):
    """Return the last date work month wm can be paid without assessment.

    hol  set of holiday dates from load_hol()

    The lockbox is not worked on weekends or bank holidays, so the date
    moves to the next day that is neither (CR-1466).  The due date does not
    move: the Trust Agreement sets it, and interest runs from it.
    """
    d = due(wm, cfg.getint('dates', 'grace_day'))
    # weekday() is 5 for Saturday and 6 for Sunday.
    while d.weekday() > 4 or d in hol:
        d += timedelta(days=1)
    return d


def policy(cfg, wm):
    """Return the [terms YYYY-MM] section that applies to work month wm.

    The section with the latest month not after wm is used.  The work month
    decides, never the run date: months before July 2023 stay at LD 10% and
    interest 7% however late they are assessed (CR-1677).

    Messages: DELQ-E04, stops, if wm is before the first section.
    """
    s = None
    # Sorted, so the last match is the latest.  x[6:] is the part of the
    # section name after 'terms '.
    for x in sorted(cfg.sections()):
        if x.startswith('terms ') and x[6:] <= wm:
            s = x
    if s is None:
        die('DELQ-E04 no terms for work month ' + wm)
    return cfg[s]


def assess(k, hold, hrs, py, rt, cfg, hol, asof):
    """Assess one employer for one work month.

    k     (employer number, work month)
    hold  employer's hold code: 'L', 'P' or ''
    hrs   {class: hours} for the month
    py    payments from load_pay()
    rt    rates from load_rates()
    cfg   configuration
    hol   holidays from load_hol()
    asof  run date

    Returns None if there is nothing to assess, otherwise a dict with the
    assess.csv columns except NAME: dates as date, money as Decimal dollars.

    Messages: DELQ-E03 and DELQ-E04 through rate() and policy().
    """
    er, wm = k
    dd = due(wm, cfg.getint('dates', 'due_day'))
    gd = grace(wm, cfg, hol)
    # A payment on the grace date itself is on time, so wait until it is over.
    if asof <= gd:
        return None
    t = policy(cfg, wm)
    # The terms are percentages.
    lp = Decimal(t['ld_pct']) / 100
    ip = Decimal(t['int_pct']) / 100
    # Funds that carry no LD.  Not stripped, so delq.ini must have no spaces.
    nold = t['ld_exempt'].split(',')
    # Month totals over the four funds, in dollars:
    #   owed  contributions on the hours     paid  received by the grace date
    #   late  received after it and applied  unpd  still unpaid at asof
    #   sh    short, all funds               ldb   short, funds that carry LD
    #   intr  interest
    owed = paid = late = unpd = sh = ldb = intr = D0
    for f in FUNDS:
        # Owed for the fund.  Each class is rounded before adding because
        # CONTRIB posts to the GL by fund and class (CR-1719).
        o = D0
        for c, h in hrs.items():
            o += rnd(h * rate(rt, f, c, wm))
        # Oldest payment first; the interest loop below depends on it.
        p = sorted(py.get((er, wm, f), []))
        ot = sum((a for d, a in p if d <= gd), D0)
        # Not below zero: too much paid to one fund does not cover another.
        short = max(o - ot, D0)
        # Apply the late payments in date order.  bal is what is still open
        # in this fund, i its interest so far.
        bal = short
        i = D0
        for d, a in p:
            if d <= gd or bal <= 0:
                continue
            # Anything over the balance is ignored, not carried to another
            # fund or month.
            x = min(a, bal)
            # Simple interest from the due date, not the grace date, to the
            # day this payment came in (Trust Agreement Art. VI, CR-1187).
            # The year is always 365 days, leap years too.
            i += x * ip * (d - dd).days / 365
            bal -= x
            late += x
        # What is still unpaid carries interest to the run date.
        i += bal * ip * (asof - dd).days / 365
        owed += o
        paid += ot
        unpd += bal
        sh += short
        # No LD on vacation money: it is withheld from the member's wages.
        # It still counts in sh and still bears interest (CR-1530).
        if f not in nold:
            ldb += short
        # Rounded once per fund, as the GL does, not once per month (CR-1719).
        intr += rnd(i)
    # Under the tolerance the month is left out altogether; exactly $5.00 is
    # assessed (CR-1906).  The test is on short at the grace date, so a month
    # paid in full but late is still assessed.  sh == 0 looks redundant but
    # keeps fully paid months out if the tolerance is ever set to 0.
    if sh == 0 or sh < Decimal(cfg['limits']['tolerance']):
        return None
    ld = D0
    # No LD while the employer is on a payment plan, hold P; interest keeps
    # running (CR-1841).  ldb is 0 when only an exempt fund is short, and
    # then the minimum must not apply either (CR-1530).
    if ldb > 0 and hold != 'P':
        # LD is on short, not on what is unpaid today, so paying after the
        # grace date does not take it away.  The minimum is per employer and
        # work month, not per fund (CR-1254).
        ld = max(rnd(ldb * lp), Decimal(t['ld_min']))
    return {'ERNO': er, 'WM': wm, 'DUE': dd, 'GRACE': gd,
            'OWED': owed, 'PAID': paid, 'LATE': late, 'UNPAID': unpd,
            'LDBASE': ldb, 'LD': ld, 'INT': intr, 'TOTAL': unpd + ld + intr,
            'DAYS': (asof - dd).days, 'HOLD': hold}


# assess.csv columns in file order.  Contributions loads the file to CONTRIB,
# so agree any change with them first.
COLS = ['ERNO', 'NAME', 'WM', 'DUE', 'GRACE', 'OWED', 'PAID', 'LATE',
        'UNPAID', 'LDBASE', 'LD', 'INT', 'TOTAL', 'DAYS', 'HOLD']
# The columns written as dollars with two decimals.
MONEY = ('OWED', 'PAID', 'LATE', 'UNPAID', 'LDBASE', 'LD', 'INT',
         'TOTAL')


def write_assess(p, out, er):
    """Write assess.csv, one row per employer and work month assessed.

    p    path
    out  list of dicts from assess(), in the order to be written
    er   employers from load_er(), for the name

    Employers on hold are included (CR-1841).
    """
    with open(p, 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(COLS)
        for r in out:
            # Format a copy.  write_ltr() and the log still need the real
            # dates and Decimals in r.
            d = dict(r, NAME=er[r['ERNO']]['NAME'],
                     DUE=r['DUE'].strftime('%m/%d/%Y'),
                     GRACE=r['GRACE'].strftime('%m/%d/%Y'))
            for c in MONEY:
                d[c] = '%.2f' % d[c]
            w.writerow([d[c] for c in COLS])


def amt(x, n):
    """Return dollars x as cents, no decimal point, zero filled to n digits.

    int() cuts off rather than rounds, which is safe only because every
    amount is already in whole cents (CR-1719).  An amount too big for n
    digits is not cut and would push the rest of the record to the right.
    """
    return str(int(x * 100)).zfill(n)


def txt(s, n):
    """Return s in upper case, cut or blank filled on the right to n."""
    return s.strip().upper()[:n].ljust(n)


def ckd(s):
    """Return the mod 10 (Luhn) check digit for digit string s, as text.

    Presidio checks it when the file arrives (CR-1958).
    """
    t = 0
    # From the right, double every other digit.  The usual description of
    # Luhn starts with the second digit; here the first is doubled because
    # the check digit is not on the end yet.
    for i, ch in enumerate(reversed(s)):
        n = int(ch)
        if i % 2 == 0:
            n *= 2
            # Same as adding the two digits of n together.
            if n > 9:
                n -= 9
        t += n
    # The outer % 10 turns 10 into 0 when t already ends in 0.
    return str((10 - t % 10) % 10)


def write_ltr(p, out, er, asof):
    """Write letters.txt for Presidio Print & Mail (CR-1398, CR-1958).

    p     path
    out   list of dicts from assess(), in work month order within employer
    er    employers from load_er()
    asof  run date

    One letter per employer covering all its open months, none for an
    employer on hold.

    Returns (letters written, dollars on the letters, dollars held).

    Records are fixed length, RL characters and then CRLF: one H, then for
    each employer an N followed by a D per work month, and one T last.
    Positions are shown above each record.  Amounts are in cents, zero
    filled on the left, no decimal point.
    """
    g = {}
    for r in out:
        g.setdefault(r['ERNO'], []).append(r)
    # H record, one, first
    #     1       H
    #     2-5     DELQ
    #     6-9     BCFC, the trust's code at Presidio
    #    10-17    run date YYYYMMDD
    #    18-160   blank
    rec = ['H' + 'DELQ' + 'BCFC' + asof.strftime('%Y%m%d')]
    # nn N records, nd D records, tot dollars on letters, held dollars held.
    nn = nd = 0
    tot = held = D0
    for no in sorted(g):
        ms = g[no]
        # Any hold code stops the letter: L referred to counsel, P payment
        # plan.  The money is added up so that main() can balance (CR-1841).
        if er[no]['HOLD']:
            held += sum(r['TOTAL'] for r in ms)
            continue
        # Letter code, by the age in days from the due date of the oldest
        # month with contributions still unpaid (CR-1398):
        #   A 30 or less, first notice    B 31 to 60, second notice
        #   C over 60, final demand       D nothing unpaid, only LD, interest
        od = [r['DUE'] for r in ms if r['UNPAID'] > 0]
        if not od:
            lc = 'D'
        else:
            n = (asof - min(od)).days
            lc = 'A' if n <= 30 else 'B' if n <= 60 else 'C'
        e = er[no]
        # Account number, 9 digits: 47, employer number, check digit.
        ac = PFX + no
        ac += ckd(ac)
        t = sum(r['TOTAL'] for r in ms)
        tot += t
        # N record, one per letter
        #     1       N
        #     2-10    account number
        #    11       letter code
        #    12-46    name
        #    47-76    street
        #    77-96    city
        #    97-98    state
        #    99-107   ZIP, no hyphen, blank filled if only 5 digits
        #   108-109   number of D records that follow
        #   110-120   unpaid contributions, all months
        #   121-131   LD, all months
        #   132-142   interest, all months
        #   143-153   total, all months
        #   154-160   blank
        rec.append('N' + ac + lc + txt(e['NAME'], 35) + txt(e['ADDR'], 30)
                   + txt(e['CITY'], 20) + txt(e['ST'], 2)
                   + txt(e['ZIP'].replace('-', ''), 9) + str(len(ms)).zfill(2)
                   + amt(sum(r['UNPAID'] for r in ms), 11)
                   + amt(sum(r['LD'] for r in ms), 11)
                   + amt(sum(r['INT'] for r in ms), 11) + amt(t, 11))
        nn += 1
        for r in ms:
            # D record, one per work month on the letter
            #     1       D
            #     2-10    account number, as on the N record
            #    11-16    work month YYYYMM
            #    17-24    due date YYYYMMDD
            #    25-35    unpaid contributions
            #    36-46    LD
            #    47-57    interest
            #    58-68    total
            #    69-160   blank
            rec.append('D' + ac + r['WM'].replace('-', '')
                       + r['DUE'].strftime('%Y%m%d') + amt(r['UNPAID'], 11)
                       + amt(r['LD'], 11) + amt(r['INT'], 11)
                       + amt(r['TOTAL'], 11))
            nd += 1
    # T record, one, last
    #     1       T
    #     2-7     number of N records
    #     8-13    number of D records
    #    14-26    total of all N record totals
    #    27-160   blank
    rec.append('T' + str(nn).zfill(6) + str(nd).zfill(6) + amt(tot, 13))
    # Presidio needs CRLF (CR-1958).  newline='' stops Python changing it.
    with open(p, 'w', newline='') as f:
        for s in rec:
            f.write(s.ljust(RL) + '\r\n')
    return nn, tot, held


def main():
    """Run DELQ from the command line and return 0, 4 or 8.

    Messages: DELQ-W01, W02, W04 and E08 here; W03 and E01, E03, E04 come
    from the functions called.  The log is also printed.
    """
    ap = argparse.ArgumentParser()
    ap.add_argument('--config', default='delq.ini')
    ap.add_argument('--asof')
    a = ap.parse_args()
    cfg = load_cfg(a.config)
    # DELQM runs on the last business day of the month, when even a moved
    # grace date has passed (CR-1466).  Any date is accepted; months not yet
    # past their grace date are skipped.  Interest runs to this date, so a
    # rerun on a later day must be given the original date.
    asof = pd(a.asof) if a.asof else date.today()
    hol = load_hol(cfg)
    # Next year's line is added by hand each December and was missed for
    # 2026 (CR-1906).  Without it grace dates move for weekends only.  Just
    # the run year is checked, not the years of older open months.
    if str(asof.year) not in cfg['holidays']:
        warn('DELQ-W04 no holidays in config for %d' % asof.year)
    fl = cfg['files']
    er = load_er(fl['employers'])
    hrs = load_hrs(fl['hours'])
    py = load_pay(fl['payments'])
    rt = load_rates(fl['rates'])
    # Months with a payment but no hours.  With no hours nothing is owed, so
    # they are not assessed; Contributions has to look into them (CR-1602).
    # k[:2] drops the fund, to give one warning per employer and month.
    for k in sorted(set(k[:2] for k in py) - set(hrs)):
        warn('DELQ-W02 payment with no report: %s %s' % k)
    out = []
    # This order, employer and then work month, is the order of assess.csv
    # and of the D records on each letter.
    for k in sorted(hrs):
        # One employer missing from the master must not stop the run
        # (CR-1602).
        if k[0] not in er:
            warn('DELQ-W01 employer not on file, report skipped: %s %s' % k)
            continue
        r = assess(k, er[k[0]]['HOLD'], hrs[k][1], py, rt, cfg, hol, asof)
        if r:
            out.append(r)
    write_assess(fl['assess'], out, er)
    nn, lt, held = write_ltr(fl['letters'], out, er, asof)
    lg = ['DELQ %s  as of %s' % (VER, asof.strftime('%m/%d/%Y')),
          'employers read    %8d' % len(er),
          'reports read      %8d' % len(hrs),
          'months assessed   %8d' % len(out),
          'letters written   %8d' % nn]
    for c in ('UNPAID', 'LD', 'INT', 'TOTAL'):
        lg.append('%-8s %17.2f' % (c, sum(r[c] for r in out)))
    lg.append('%-8s %17.2f' % ('LETTERS', lt))
    lg.append('%-8s %17.2f' % ('HELD', held))
    lg += WARN
    # DELQM e-mails Contributions on 4 and pages Operations on 8 (CR-1602).
    rc = 4 if WARN else 0
    # Every dollar assessed must be on a letter or held (CR-1841).  The test
    # can be exact because the amounts are Decimal.  8 replaces a 4.
    if lt + held != sum(r['TOTAL'] for r in out):
        lg.append('DELQ-E08 letter file does not balance to assessments')
        rc = 8
    lg.append('return code %d' % rc)
    with open(fl['log'], 'w') as f:
        f.write('\n'.join(lg) + '\n')
    print('\n'.join(lg))
    return rc


if __name__ == '__main__':
    sys.exit(main())
```

## DELQ\_Program\_Documentation\_v2.6.docx

[Open the file](output/DELQ_Program_Documentation_v2.6.docx) · Word document, 56 KB

Program documentation, version 2.6

Client: Bay Counties Floor Coverers Trust Funds

#### 1. Document control

| **Doc. version** | **Date**   | **Author** | **Change**                                                                                                                                                                                                                                                                                                                                           |
|------------------|------------|------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1.0              | 04/08/2019 | M. Bryant  | First issue                                                                                                                                                                                                                                                                                                                                          |
| 1.1              | 10/21/2019 | M. Bryant  | Minimum liquidated damages                                                                                                                                                                                                                                                                                                                           |
| 1.2              | 02/16/2021 | M. Bryant  | Letter file; December fix from 1.1.1 noted                                                                                                                                                                                                                                                                                                           |
| 2.6              | 12/11/2026 | R. Berry   | Brought up to program release 2.6, in the layout of PS-07 Rev. C. Replaces 1.2; no issues were made for releases 1.3 to 2.5. Comment-only edit of delq.py and delq.ini on the same date: PS-07 header, docstrings and comments added, three out-of-date comments in delq.py corrected. No statement or setting changed, so the program stays at 2.6. |

#### 2. Purpose and background

DELQ works out what each contributing employer owes the Bay Counties Floor Coverers Trust Funds for late or short contributions: the unpaid contributions themselves, liquidated damages (LD) and interest. It writes one file of assessments for the contributions system, CONTRIB, and one file from which the mailing vendor prints letters to the employers.

Employers report the hours worked by covered floor coverers each month and pay a contribution for each hour to four funds. The rate depends on the fund and on whether the worker is a journeyman or an apprentice.

| **Fund** | **Name**                    |
|----------|-----------------------------|
| HW       | Health and Welfare          |
| PN       | Pension                     |
| VH       | Vacation and Holiday        |
| AP       | Apprenticeship and Training |

Contributions for a month are due on the 15th of the next month and are delinquent if they have not come in by the 25th. An employer that misses the 25th owes LD and interest on top of the contributions.

Every run starts from nothing. The extract holds every work month that is still open in CONTRIB, and DELQ calculates all of them again as of the run date. CONTRIB replaces the previous figures with the new ones, so assessments are never added to the prior run. A work month leaves DELQ when CONTRIB closes it and it drops out of the extract.

##### Business terms

| **Term**                | **Meaning**                                                                                                                                |
|-------------------------|--------------------------------------------------------------------------------------------------------------------------------------------|
| Work month              | The month the hours were worked, written YYYY-MM. Rates, dates and collection terms all go by it.                                          |
| Open month              | A work month CONTRIB has not closed. Only open months are in the extract.                                                                  |
| Report                  | An employer’s hours for one work month, by class. An amended report replaces the whole earlier one.                                        |
| Class                   | J journeyman, A apprentice.                                                                                                                |
| Due date                | The 15th of the month after the work month. Set by the Trust Agreement. Interest is counted from it.                                       |
| Grace date              | The 25th of the same month, or the next business day if the 25th is a weekend or bank holiday. The last day to pay without being assessed. |
| Short                   | What was owed for a fund less what had come in by the grace date.                                                                          |
| Liquidated damages (LD) | A charge for paying late, a percentage of the short amount. Set by the trustees.                                                           |
| Interest                | Simple interest on the short amount from the due date until it is paid.                                                                    |
| Lockbox                 | The bank address employers send checks to. The date a check is received there is the payment date.                                         |
| Returned check          | A check the bank did not honor. It is treated as never paid.                                                                               |
| Hold                    | A code on the employer master. L: referred to fund counsel. P: on a payment plan. No letter goes to either.                                |
| Trustees’ resolution    | The decision behind each collection rule. A rule with a resolution number in section 10 needs another resolution to change it.             |

#### 3. Operation

This section describes the job at Drumm Street Benefit Administrators.

| **Item**           | **Value**                                                                                                                                            |
|--------------------|------------------------------------------------------------------------------------------------------------------------------------------------------|
| Job                | DELQM on the job scheduler                                                                                                                           |
| Schedule           | Last business day of each month, 6:00 pm, after extract job CTXTR (4:00 pm). By then the grace date has always passed, even when it moved.           |
| Server / directory | dsbapp03, /opt/jobs/delq                                                                                                                             |
| Language           | Python 3.11, standard library only                                                                                                                   |
| Command            | python3 delq.py \[--config delq.ini\] \[--asof MM/DD/YYYY\]                                                                                          |
| Input from         | employers.csv, hours.csv and payments.csv from CONTRIB, by CTXTR, into in/. rates.csv is kept in in/ by Contributions.                               |
| Output to          | assess.csv is loaded to CONTRIB by Contributions. letters.txt is sent by SFTP to Presidio Print & Mail by Operations, by noon the next business day. |
| Return codes       | 0 finished. 4 finished with warnings: DELQM e-mails Contributions. 8 failed: DELQM pages Operations. See section 9.                                  |
| Archive            | DELQM copies in/ and out/ to arch/yyyymm when it finishes.                                                                                           |

--config names the configuration file; the default is delq.ini in the current directory. --asof is the run date; the default is today. Interest and letter codes are counted to this date. The November 30 run used python3 delq.py --asof 11/30/2026.

##### Rerun

Each run overwrites the files in out/ and keeps nothing from the run before, so the job can be started again from the beginning after any failure.

1.  Correct the cause. If it was in CONTRIB, run CTXTR again.

2.  Run the command with --asof set to the **original** run date. Left out on a later day, every month gets extra days of interest, and some employers can move to the next letter code.

3.  Use the input of the original run date (in/, or arch/yyyymm once archived). A newer extract can hold payments received after the run date, and DELQ would count them as received.

4.  Check that the date on the first line of delq.log is the run date and that the return code is 0 or 4 before letters.txt or assess.csv is used.

**After a stop, out/ still holds the previous run.** When DELQ stops on E01, E03 or E04, or with a Python error on reading the input, it has not yet written anything. The letters.txt in out/ is then last month’s. The run date is in positions 10–17 of its first record.

#### 4. Program structure

delq.py is one file with no modules of its own. main() calls everything else in this order:

> 1\. Read the command line, delq.ini and the holidays. Warn if the run year has no holiday line (W04).
>
> 2\. Read employers, hours, payments and rates. Amended reports replace earlier ones and returned checks are dropped as the files are read (W03).
>
> 3\. Warn of payments for a month with no report (W02).
>
> 4\. For each employer and work month with a report, in that order: skip it if the employer is not on the master (W01); otherwise calculate owed, short, LD and interest. Months that are not yet past their grace date, not short, or short by less than the tolerance give no assessment.
>
> 5\. Write assess.csv.
>
> 6\. Write letters.txt, one letter per employer not on hold.
>
> 7\. Add up the log, check that letters plus held equals the assessments (E08), write delq.log and print it, and return 0, 4 or 8.

##### Functions, in source order

| **Function**                                 | **Purpose**                                                                   | **Messages**                         |
|----------------------------------------------|-------------------------------------------------------------------------------|--------------------------------------|
| pd(s)                                        | Parse date: MM/DD/YYYY text to a date. Not pandas.                            |                                      |
| rnd(x)                                       | Round to whole cents, halves up                                               |                                      |
| die(msg)                                     | Print a message on stderr and stop with return code 8                         |                                      |
| warn(msg)                                    | Add a warning to the log and go on                                            |                                      |
| load_cfg(p)                                  | Read delq.ini                                                                 | E01                                  |
| load_hol(cfg)                                | Holiday dates from \[holidays\]                                               |                                      |
| load_rates(p)                                | Read rates.csv into a table by fund and class                                 |                                      |
| rate(rt, f, c, wm)                           | Hourly rate in force for a work month                                         | E03                                  |
| load_er(p)                                   | Read employers.csv                                                            |                                      |
| load_hrs(p)                                  | Read hours.csv, latest report for each month only                             |                                      |
| load_pay(p)                                  | Read payments.csv, without returned checks                                    | W03                                  |
| due(wm, dom)                                 | A given day of the month after the work month                                 |                                      |
| grace(wm, cfg, hol)                          | Grace date, moved to a business day                                           |                                      |
| policy(cfg, wm)                              | The \[terms\] section for a work month                                        | E04                                  |
| assess(k, hold, hrs, py, rt, cfg, hol, asof) | Assess one employer for one work month. The collection rules are here.        | E03, E04 through rate() and policy() |
| write_assess(p, out, er)                     | Write assess.csv                                                              |                                      |
| amt(x, n)                                    | Dollars to zero-filled cents for the letter file                              |                                      |
| txt(s, n)                                    | Upper-case, blank-filled text for the letter file                             |                                      |
| ckd(s)                                       | Mod 10 (Luhn) check digit                                                     |                                      |
| write_ltr(p, out, er, asof)                  | Write letters.txt; return the letter count and the totals on letters and held |                                      |
| main()                                       | Run the job, write the log, return the return code                            | W01, W02, W04, E08                   |

#### 5. Configuration

delq.ini is read at the start of every run. Application Programming makes the edits; the last column says who may decide on a change. A comment in the file has to be on its own line, because text after a value is read as part of the value.

| **Section**   | **Key**                        | **Value**        | **Meaning**                                                                                                                               | **Who may change it**                                      |
|---------------|--------------------------------|------------------|-------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------|
| files         | employers                      | in/employers.csv | Employer master                                                                                                                           | Application Programming, with jobs CTXTR and DELQM         |
| files         | hours                          | in/hours.csv     | Hours reported                                                                                                                            | Same                                                       |
| files         | payments                       | in/payments.csv  | Payments and returned checks                                                                                                              | Same                                                       |
| files         | rates                          | in/rates.csv     | Contribution rates. Contributions keeps up the contents.                                                                                  | Same                                                       |
| files         | assess                         | out/assess.csv   | Assessments                                                                                                                               | Same                                                       |
| files         | letters                        | out/letters.txt  | Letter file                                                                                                                               | Same                                                       |
| files         | log                            | out/delq.log     | Run log                                                                                                                                   | Same                                                       |
| dates         | due_day                        | 15               | Day of the next month contributions are due. Interest runs from it. Never moves.                                                          | Trustees, by amending the Trust Agreement (Art. VI)        |
| dates         | grace_day                      | 25               | Last day of the next month to pay without assessment, before any move to a business day                                                   | Same                                                       |
| terms 2019-01 | ld_pct                         | 10               | LD, percent of the short amount. This section covers work months 2019-01 to 2023-06.                                                      | Trustees’ resolution                                       |
| terms 2019-01 | ld_min                         | 50.00            | Least LD for one employer and work month, dollars                                                                                         | Trustees’ resolution                                       |
| terms 2019-01 | int_pct                        | 7                | Simple interest, percent per year                                                                                                         | Trustees’ resolution                                       |
| terms 2019-01 | ld_exempt                      | VH               | Funds with no LD: codes separated by commas, no spaces                                                                                    | Trustees’ resolution                                       |
| terms 2023-07 | ld_pct                         | 15               | As above. This section covers work months from 2023-07 on.                                                                                | Trustees’ resolution                                       |
| terms 2023-07 | ld_min                         | 50.00            | As above                                                                                                                                  | Trustees’ resolution                                       |
| terms 2023-07 | int_pct                        | 10               | As above                                                                                                                                  | Trustees’ resolution                                       |
| terms 2023-07 | ld_exempt                      | VH               | As above                                                                                                                                  | Trustees’ resolution                                       |
| limits        | tolerance                      | 5.00             | Dollars. A work month short by less than this over all funds is left out.                                                                 | Trustees’ resolution                                       |
| holidays      | 2019 to 2027, one key per year | List of MM/DD    | Federal Reserve bank holidays, used to move the grace date. A Sunday holiday is listed on the Monday; a Saturday holiday on the Saturday. | Application Programming, from the Federal Reserve calendar |

The \[terms\] sections go by work month, so old months keep old terms. \[dates\] and \[limits\] have no effective date: a change there applies to every open month at the next run.

#### 6. Input files

All are comma separated with a header row. Columns are found by heading.

##### employers.csv

Employer master, one row per employer.

| **Field** | **Format**    | **Notes**                                                   |
|-----------|---------------|-------------------------------------------------------------|
| ERNO      | 6 digits      | Employer number, leading zeros kept                         |
| NAME      | text          | Cut to 35 characters on the letter                          |
| ADDR      | text          | Street. Cut to 30 on the letter                             |
| CITY      | text          | Cut to 20 on the letter                                     |
| ST        | 2             |                                                             |
| ZIP       | 5 or 5-4      |                                                             |
| HOLD      | L, P or blank | L referred to counsel, P payment plan, blank none (CR-1841) |

##### hours.csv

One row per employer, work month, report and class.

| **Field** | **Format** | **Notes**                                                                                                                                      |
|-----------|------------|------------------------------------------------------------------------------------------------------------------------------------------------|
| ERNO      | 6 digits   |                                                                                                                                                |
| WM        | YYYY-MM    | Work month                                                                                                                                     |
| SEQ       | number     | Report sequence. 1 is the original; an amended report has the next number and replaces the whole earlier report. The rows can be in any order. |
| CLASS     | J or A     |                                                                                                                                                |
| HOURS     | 0.00       | Hours worked in the class                                                                                                                      |

##### payments.csv

One row per receipt, work month and fund, and one row for each returned check.

| **Field** | **Format**  | **Notes**                                                                            |
|-----------|-------------|--------------------------------------------------------------------------------------|
| RCPT      | 6 digits    | Lockbox receipt number, one per check. A returned item has a number of its own.      |
| ERNO      | 6 digits    |                                                                                      |
| WM        | YYYY-MM     | Work month the payment is for                                                        |
| FUND      | HW PN VH AP | Not used on an R row                                                                 |
| RDATE     | MM/DD/YYYY  | Date received at the lockbox. Not used on an R row                                   |
| AMT       | 0.00        | Dollars. Not used on an R row: the whole check is taken out, whatever amount is here |
| TYPE      | P or R      | P payment, R returned check (CR-1783)                                                |
| REF       | 6 digits    | R rows only: RCPT of the check that came back                                        |

##### rates.csv

Contribution rates, kept up by Contributions (CR-1602). Rows are added each July for the rates that change; old rows are never edited, because old months can still be open.

| **Field** | **Format**  | **Notes**                                                                                      |
|-----------|-------------|------------------------------------------------------------------------------------------------|
| FUND      | HW PN VH AP |                                                                                                |
| CLASS     | J or A      |                                                                                                |
| EFF       | YYYY-MM     | First work month the rate applies to. It holds until the next row for the same fund and class. |
| RATE      | 0.00        | Dollars per hour                                                                               |

#### 7. Processing rules

The rules are listed in the order the program meets them. Resolution numbers are in section 10.

[TABLE]

##### Worked example: part paid

From the November 30, 2026 run: employer 100794, Rossmoor Carpet One-Stop, work month 2026-09, 347.75 journeyman hours and 51.75 apprentice hours.

Due 10/15/2026. The grace date, 10/25, is a Sunday, so it moves to Monday 10/26. The employer paid half on 10/13 and nothing since. The run date is 46 days after the due date. The work month is after July 2023, so LD is 15% and interest 10%.

| **Fund** | **Rate J / A** | **J**         | **A**        | **Owed**      | **Paid by 10/26** | **Short**    | **Interest** |
|----------|----------------|---------------|--------------|---------------|-------------------|--------------|--------------|
| HW       | 15.60 / 15.60  | 5,424.90      | 807.30       | 6,232.20      | 3,116.10          | 3,116.10     | 39.27        |
| PN       | 16.05 / 6.85   | 5,581.39      | 354.49       | 5,935.88      | 2,967.94          | 2,967.94     | 37.40        |
| VH       | 3.50 / 1.75    | 1,217.13      | 90.56        | 1,307.69      | 653.84            | 653.85       | 8.24         |
| AP       | 0.90 / 0.90    | 312.98        | 46.58        | 359.56        | 179.78            | 179.78       | 2.27         |
| **All**  |                | **12,536.40** | **1,298.93** | **13,835.33** | **6,917.66**      | **6,917.67** | **87.18**    |

- Each class is rounded before adding: for PN, 347.75 × 16.05 = 5,581.3875, or 5,581.39, and 51.75 × 6.85 = 354.4875, or 354.49.

- Interest is rounded for each fund: for HW, 3,116.10 × 0.10 × 46 / 365 = 39.27.

- The LD base leaves out VH: 6,917.67 − 653.85 = 6,263.82. LD is 15% of that, 939.57, which is over the \$50.00 minimum.

- Total: 6,917.67 unpaid + 939.57 LD + 87.18 interest = **7,944.42**, as on the assess.csv row.

- The unpaid month is 46 days past due, so the employer gets letter B.

##### Worked example: returned check, then paid late

Employer 100207, Blue Oak Interiors, work month 2026-09, owed 20,061.83 and paid it on 10/14 with receipt 418581. The bank returned the check (item 418670), so all four fund rows of the receipt are dropped and the whole 20,061.83 is short at the grace date. It was paid again on 11/02, 18 days after the due date.

- LD is 15% of 18,114.08 (the short amount without VH) = 2,717.11. Paying on 11/02 does not remove it.

- Interest on all four funds at 10% for 18 days = 98.94. It stops on 11/02, not at the run date.

- Nothing is unpaid, so the total is 2,816.05 and the employer gets letter D.

##### Worked example: old and new terms in one run

Employer 100787, Redondo Interiors Inc, has months on both sides of July 2023. Both are assessed on the same day, each on its own terms. The employer is on hold L, so it has no letter, but LD and interest go on.

| **Work month** | **Unpaid** | **LD base** | **LD**         | **Interest**               | **Total** |
|----------------|------------|-------------|----------------|----------------------------|-----------|
| 2023-06        | 20,578.21  | 18,611.33   | 10% = 1,861.13 | 7%, 1,234 days = 4,869.99  | 27,309.33 |
| 2023-07        | 13,883.34  | 12,638.02   | 15% = 1,895.70 | 10%, 1,203 days = 4,575.79 | 20,354.83 |

##### Other cases in the same run

| **Employer, work month**                      | **What happened**                                | **Result**                                            |
|-----------------------------------------------|--------------------------------------------------|-------------------------------------------------------|
| 100519 Ironbark Wood Floors, 2026-09          | Short 186.40, HW only                            | 15% is 27.96, so the minimum applies: LD 50.00        |
| 100423 Garrity Floors Inc, 2026-10            | Short 412.75, VH only                            | LD 0.00, interest 1.70                                |
| 100349 Delmas Contract Interiors Inc, 2026-05 | Hold P, nothing paid                             | LD 0.00, interest 1,478.49, no letter                 |
| 100557 Kestrel Contract Carpet Inc, 2026-09   | Short 0.90                                       | Under \$5.00: not in assess.csv                       |
| 100441 Golden Poppy Floorworks, 2026-09       | Paid in full 10/27, one day after the grace date | LD 1,281.65 and interest 31.02, letter D              |
| 100273 Cerruti Linoleum & Carpet, 2026-10     | Amended report, SEQ 2; payment does not cover it | Owed 26,664.30 from the amended hours; short 2,307.20 |

#### 8. Output files

##### assess.csv

Comma separated with a header row. One row per employer and work month assessed, in employer and work month order, employers on hold included. Dates are MM/DD/YYYY, amounts are dollars with two decimals.

| **Field**      | **Notes**                                                                                                                        |
|----------------|----------------------------------------------------------------------------------------------------------------------------------|
| ERNO, NAME, WM | From the input                                                                                                                   |
| DUE            | Due date                                                                                                                         |
| GRACE          | Grace date, after any move to a business day                                                                                     |
| OWED           | Contributions owed, all funds                                                                                                    |
| PAID           | Received by the grace date, all funds. Includes anything overpaid to one fund, so OWED less PAID is not always the short amount. |
| LATE           | Received after the grace date and applied to the short amount                                                                    |
| UNPAID         | Still unpaid at the run date                                                                                                     |
| LDBASE         | Short amount LD is charged on: all funds but VH                                                                                  |
| LD             | Liquidated damages                                                                                                               |
| INT            | Interest                                                                                                                         |
| TOTAL          | UNPAID + LD + INT                                                                                                                |
| DAYS           | Days from due date to run date                                                                                                   |
| HOLD           | L, P or blank                                                                                                                    |

##### letters.txt

Fixed-width file for Presidio Print & Mail (CR-1958). Each record is 160 characters followed by carriage return and line feed, 162 bytes in all. Text is upper case, left justified, blank filled. Amounts are in cents, no decimal point, zero filled on the left. Dates are YYYYMMDD.

The order is one H record; then for each employer, in number order, one N record and a D record for each of its work months; then one T record.

| **Pos.** | **Len.** | **H record: file header**          |
|----------|----------|------------------------------------|
| 1        | 1        | H                                  |
| 2–5      | 4        | DELQ                               |
| 6–9      | 4        | BCFC, the trust’s code at Presidio |
| 10–17    | 8        | Run date                           |
| 18–160   | 143      | Blank                              |

| **Pos.** | **Len.** | **N record: one per letter**                     |
|----------|----------|--------------------------------------------------|
| 1        | 1        | N                                                |
| 2–10     | 9        | Account number: 47, employer number, check digit |
| 11       | 1        | Letter code                                      |
| 12–46    | 35       | Name                                             |
| 47–76    | 30       | Street                                           |
| 77–96    | 20       | City                                             |
| 97–98    | 2        | State                                            |
| 99–107   | 9        | ZIP, no hyphen; blank filled if 5 digits         |
| 108–109  | 2        | Number of D records that follow                  |
| 110–120  | 11       | Unpaid contributions, all months                 |
| 121–131  | 11       | LD, all months                                   |
| 132–142  | 11       | Interest, all months                             |
| 143–153  | 11       | Total, all months                                |
| 154–160  | 7        | Blank                                            |

| **Pos.** | **Len.** | **D record: one per work month**   |
|----------|----------|------------------------------------|
| 1        | 1        | D                                  |
| 2–10     | 9        | Account number, as on the N record |
| 11–16    | 6        | Work month, YYYYMM                 |
| 17–24    | 8        | Due date                           |
| 25–35    | 11       | Unpaid contributions               |
| 36–46    | 11       | LD                                 |
| 47–57    | 11       | Interest                           |
| 58–68    | 11       | Total                              |
| 69–160   | 92       | Blank                              |

| **Pos.** | **Len.** | **T record: file trailer**   |
|----------|----------|------------------------------|
| 1        | 1        | T                            |
| 2–7      | 6        | Number of N records          |
| 8–13     | 6        | Number of D records          |
| 14–26    | 13       | Total of all N record totals |
| 27–160   | 134      | Blank                        |

**Account number.** 47 is our client number at Presidio. The check digit is mod 10 (Luhn), and Presidio checks it on receipt. For employer 100794 the digits are 47100794. From the right, double every other digit starting with the last, take 9 off any result over 9, and add: 8 + 9 + 5 + 0 + 0 + 1 + 5 + 4 = 32. The check digit brings the sum to the next multiple of 10: 8. The account number is 471007948.

**Letter code.** It goes by the employer’s oldest work month with contributions still unpaid, in days from its due date to the run date.

| **Code** | **When**                | **Letter**                                   |
|----------|-------------------------|----------------------------------------------|
| A        | 30 days or less         | First notice                                 |
| B        | 31 to 60 days           | Second notice                                |
| C        | Over 60 days            | Final demand before referral to fund counsel |
| D        | No contributions unpaid | Late payment: LD and interest only           |

##### delq.log

Written at the end of the run and also printed. From the November 30 run:

> DELQ 2.6 as of 11/30/2026
>
> employers read 48
>
> reports read 150
>
> months assessed 32
>
> letters written 18
>
> UNPAID 778717.11
>
> LD 117712.44
>
> INT 25341.39
>
> TOTAL 921770.94
>
> LETTERS 699642.43
>
> HELD 222128.51
>
> DELQ-W03 returned item 418476, receipt 417733 not in extract
>
> DELQ-W02 payment with no report: 100724 2026-07
>
> DELQ-W01 employer not on file, report skipped: 100992 2026-10
>
> return code 4

Employers read counts the master. Reports read counts employers and work months with hours, after amendments. Months assessed is the number of rows in assess.csv and includes employers on hold. UNPAID, LD and INT add up to TOTAL; so do LETTERS, the total on the T record, and HELD, the total for employers on hold. Warnings follow, then the return code.

#### 9. Messages and return codes

E messages are errors and W messages are warnings. Warnings are in delq.log. E01, E03 and E04 go to stderr, so look for them in the job output: the run stops before delq.log is written.

| **Message**                                                       | **Cause**                                                                                                                                                               | **What to do**                                                                                                               |
|-------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------|
| DELQ-E01 config file not found: *file*                            | Wrong path in --config, or the job was started in another directory.                                                                                                    | Correct and rerun.                                                                                                           |
| DELQ-E03 no rate for *fund*.*class* work month *month*            | rates.csv has no row for the fund and class that starts on or before the work month. Usually a wrong class or work month in hours.csv, or a row missing from rates.csv. | Contributions corrects CONTRIB or adds the rate. Rerun, after CTXTR if CONTRIB changed.                                      |
| DELQ-E04 no terms for work month *month*                          | The work month is before the first \[terms\] section, 2019-01. Either a wrong work month or a section was removed.                                                      | Contributions corrects the work month, or Programming puts the section back. Rerun.                                          |
| DELQ-E08 letter file does not balance to assessments              | Letters plus held is not the total assessed. Not expected from any input; points to a program fault. The files have been written.                                       | Do not send letters.txt or load assess.csv. Call Application Programming.                                                    |

… (the rest is in the original file)
