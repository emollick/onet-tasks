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
