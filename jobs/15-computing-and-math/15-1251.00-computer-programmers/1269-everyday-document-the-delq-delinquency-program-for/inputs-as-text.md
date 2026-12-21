# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DELQ\_Program\_Documentation\_v1.2.docx

[Open the file](inputs/DELQ_Program_Documentation_v1.2.docx) · Word document, 42 KB

Program documentation, version 1.2

Client: Bay Counties Floor Coverers Trust Funds

#### 1. Document control

| **Doc. version** | **Date**   | **Author** | **Change**                                 |
|------------------|------------|------------|--------------------------------------------|
| 1.0              | 04/08/2019 | M. Bryant  | First issue                                |
| 1.1              | 10/21/2019 | M. Bryant  | Minimum liquidated damages                 |
| 1.2              | 02/16/2021 | M. Bryant  | Letter file; December fix from 1.1.1 noted |

#### 2. Purpose and background

DELQ works out what each contributing employer owes the Bay Counties Floor Coverers Trust Funds for late or short contributions: the unpaid contributions themselves, liquidated damages (LD) and interest. It replaced a spreadsheet kept by the Contributions department.

Employers report hours worked by covered floor coverers each month and pay a contribution per hour to four funds. The month in which the hours were worked is the work month. Contributions for a work month are due on the 15th of the following month and are delinquent if not received by the 25th.

| **Fund** | **Name**                    |
|----------|-----------------------------|
| HW       | Health and Welfare          |
| PN       | Pension                     |
| VH       | Vacation and Holiday        |
| AP       | Apprenticeship and Training |

Every run starts from nothing. The extract holds every work month that is still open in the contributions system (CONTRIB), and DELQ recalculates all of them as of the run date. CONTRIB replaces the previous figures with the new ones, so assessments are never added to the prior run.

#### 3. Operation

| **Item**           | **Value**                                                                                                                                |
|--------------------|------------------------------------------------------------------------------------------------------------------------------------------|
| Job                | DELQM on the job scheduler                                                                                                               |
| Schedule           | 26th of each month, 6:00 pm, after extract job CTXTR (4:00 pm)                                                                           |
| Server / directory | dsbapp01, /opt/jobs/delq                                                                                                                 |
| Language           | Python 3.6, standard library only                                                                                                        |
| Command            | python3 delq.py \[--config delq.ini\] \[--asof MM/DD/YYYY\]                                                                              |
| Input from         | CONTRIB, by CTXTR, into in/                                                                                                              |
| Output to          | assess.csv is loaded to CONTRIB by Contributions. letters.txt is sent to Tamalpais Mailing Services by Operations the next business day. |

If --asof is left out, the program uses today’s date. The output files are overwritten by each run, so the job can be rerun from the start after any failure. DELQM copies in/ and out/ to arch/yyyymm when it finishes.

#### 4. Configuration (delq.ini)

| **Section** | **Key**                    | **Value** | **Meaning**                                                      |
|-------------|----------------------------|-----------|------------------------------------------------------------------|
| files       | employers, hours, payments | in/…      | Input files                                                      |
| files       | assess, letters            | out/…     | Output files                                                     |
| dates       | due_day                    | 15        | Day of the following month contributions are due                 |
| dates       | grace_day                  | 25        | Last day to pay without assessment                               |
| terms       | ld_pct                     | 10        | LD, percent of the amount not paid by the grace date             |
| terms       | ld_min                     | 50.00     | Least LD for one employer and work month, dollars                |
| terms       | int_pct                    | 7         | Simple interest, percent per year                                |
| rates       | fund.class                 | see file  | Dollars per hour. J journeyman, A apprentice. Changed each July. |

#### 5. Input files

All are comma separated with a header row.

##### employers.csv

| **Field** | **Format** | **Notes**                           |
|-----------|------------|-------------------------------------|
| ERNO      | 6 digits   | Employer number, leading zeros kept |
| NAME      | text       |                                     |
| ADDR      | text       | Street                              |
| CITY      | text       |                                     |
| ST        | 2          |                                     |
| ZIP       | 5 or 5-4   |                                     |

##### hours.csv

| **Field** | **Format** | **Notes**                                                                                                        |
|-----------|------------|------------------------------------------------------------------------------------------------------------------|
| ERNO      | 6 digits   |                                                                                                                  |
| WM        | YYYY-MM    | Work month                                                                                                       |
| SEQ       | number     | Report sequence. 1 is the original; an amended report has the next number and replaces the whole earlier report. |
| CLASS     | J or A     |                                                                                                                  |
| HOURS     | 0.00       | Hours worked in the class                                                                                        |

##### payments.csv

| **Field** | **Format**  | **Notes**                             |
|-----------|-------------|---------------------------------------|
| RCPT      | 6 digits    | Lockbox receipt number, one per check |
| ERNO      | 6 digits    |                                       |
| WM        | YYYY-MM     | Work month the payment is for         |
| FUND      | HW PN VH AP | One row per fund                      |
| RDATE     | MM/DD/YYYY  | Date received at the lockbox          |
| AMT       | 0.00        |                                       |

#### 6. Processing rules

- Owed for each fund is hours times rate, added over the classes.

- A work month is skipped until the grace date has passed.

- Short is owed less payments received on or before the grace date. An overpayment in one fund does not reduce another fund.

- LD is 10% of the short amount for all funds together, but at least \$50.00 (CR-1254). A payment after the grace date does not take LD away.

- Interest is simple interest at 7% a year on a 365-day year. It runs from the due date, not the grace date, to the day each late payment was received, and to the run date on whatever is still unpaid.

- A work month with nothing short produces no assessment.

Example. Owed 4,212.60, of which 3,000.00 came in by the grace date and the other 1,212.60 came in 40 days after the due date. LD is 10% of 1,212.60, or 121.26. Interest is 1,212.60 × 0.07 × 40 / 365 = 9.30. Nothing is unpaid, so the assessment is 130.56.

#### 7. Output files

##### assess.csv

One row per employer and work month assessed, in employer and work month order.

| **Field**      | **Notes**                                                     |
|----------------|---------------------------------------------------------------|
| ERNO, NAME, WM | From the input                                                |
| DUE            | Due date                                                      |
| OWED           | Contributions owed, all funds                                 |
| PAID           | Received by the grace date                                    |
| LATE           | Received after the grace date and applied to the short amount |
| UNPAID         | Still unpaid                                                  |
| LD, INT        | Liquidated damages, interest                                  |
| TOTAL          | UNPAID + LD + INT                                             |
| DAYS           | Days from due date to run date                                |

##### letters.txt

Fixed-width, 120 bytes, one N record per employer and one T record at the end. Text is upper case, left justified. Amounts are in cents, no decimal point, zero filled on the left.

| **Pos.** | **Len.** | **N record**         |
|----------|----------|----------------------|
| 1        | 1        | N                    |
| 2–7      | 6        | Employer number      |
| 8        | 1        | Letter code          |
| 9–38     | 30       | Name                 |
| 39–63    | 25       | Street               |
| 64–78    | 15       | City                 |
| 79–80    | 2        | State                |
| 81–85    | 5        | ZIP                  |
| 86–94    | 9        | Unpaid contributions |
| 95–102   | 8        | LD                   |
| 103–110  | 8        | Interest             |
| 111–119  | 9        | Total                |
| 120      | 1        | Blank                |

| **Pos.** | **Len.** | **T record**                 |
|----------|----------|------------------------------|
| 1        | 1        | T                            |
| 2–7      | 6        | Count of N records           |
| 8–18     | 11       | Total of all N record totals |
| 19–120   | 102      | Blank                        |

The letter code goes by the oldest work month with contributions still unpaid, in days from its due date to the run date.

| **Code** | **When**                | **Letter**                                   |
|----------|-------------------------|----------------------------------------------|
| A        | 30 days or less         | First notice                                 |
| B        | 31 to 60 days           | Second notice                                |
| C        | Over 60 days            | Final demand before referral to fund counsel |
| D        | No contributions unpaid | Late payment: LD and interest only           |

#### 8. Messages and return codes

| **Message**                    | **Cause**                                        | **Action**                                                              |
|--------------------------------|--------------------------------------------------|-------------------------------------------------------------------------|
| DELQ-E01 config file not found | Wrong path in --config                           | Correct and rerun                                                       |
| DELQ-E02 employer not on file  | Hours for an employer missing from employers.csv | Contributions adds the employer in CONTRIB; rerun the extract and DELQM |

The return code is 0 when the run finishes and 1 when it stops on an error.

#### 9. Revision history

| **Version** | **Date**   | **Programmer** | **CR**  | **Change**                                                                                   |
|-------------|------------|----------------|---------|----------------------------------------------------------------------------------------------|
| 1.0         | 04/08/2019 | M. Bryant      | CR-1187 | Original program                                                                             |
| 1.1         | 10/21/2019 | M. Bryant      | CR-1254 | Minimum LD of \$50.00 per employer and work month                                            |
| 1.1.1       | 01/27/2020 | M. Bryant      | CR-1291 | Due date for a December work month falls in January of the next year; January run had failed |
| 1.2         | 02/16/2021 | M. Bryant      | CR-1398 | Letter file for the mailing vendor                                                           |

## DELQ\_change\_requests.xlsx

[Open the file](inputs/DELQ_change_requests.xlsx) · Excel workbook, 9 KB

**Sheet: DELQ**

| Drumm Street Benefit Administrators, Inc. – Change request log |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Program: DELQ    Client: Bay Counties Floor Coverers Trust Funds    Printed 12/08/2026 |   |   |   |   |   |   |   |   |   |   |   |
| CR | Opened | Requested by | Type | Title | Request | Authority | Programmer | Release | Installed | Status | Implementation notes |
| CR-1187 | 2019-01-14 | Josiah Herrera, Contributions | New program | Delinquency assessment program | Replace the delinquency spreadsheet. It takes two days a month and the December and January versions did not agree. Calculate unpaid contributions, LD and interest for every open work month from the CONTRIB extract. | Trust Agreement Art. VI: due the 15th, delinquent after the 25th, interest from the due date | M. Bryant | 1.0 | 2019-04-08 | Closed | Recalculates everything each run. CONTRIB overwrites the prior figures, so nothing is carried forward. Amended report replaces the whole earlier report. |
| CR-1254 | 2019-09-09 | Folake Snyder, Trust Funds | Rule change | Minimum liquidated damages | LD on small shortages does not cover the cost of collecting it. Minimum \$50.00 per employer per work month. | Trustees’ resolution 2019-07 | M. Bryant | 1.1 | 2019-10-21 | Closed | New key ld\_min. |
| CR-1291 | 2020-01-27 | Josiah Herrera, Contributions | Emergency fix | January run failed | DELQM stopped with a traceback on the first December work month. No assessments produced. | Verbal OK, M. Kennedy | M. Bryant | 1.1.1 | 2020-01-27 | Closed | Month arithmetic gave month 13 for December. First December the program had seen since go-live. CR written after the fix. |
| CR-1398 | 2020-11-02 | Michelle Kennedy, Client Services | Enhancement | Letter file for mailing vendor | Contributions is mail-merging 20 to 30 letters a month by hand. Write a file for Tamalpais Mailing Services, one letter per employer covering all its open months. |   | M. Bryant | 1.2 | 2021-02-16 | Closed | 120 byte fixed record, letter codes A to D. Program documentation updated. |
| CR-1466 | 2021-07-28 | Folake Snyder, Trust Funds | Rule change | Grace date on weekends and holidays | July 25 was a Sunday. The lockbox is not worked on weekends or bank holidays, and eleven employers were assessed for checks in the box on time. Move the grace date to the next business day. | Trustees’ resolution 2021-04 | S. Moreno | 1.3 | 2021-09-13 | Closed | Grace date only. The due date stays the 15th because the Trust Agreement sets it and interest runs from it. GRACE column added to assess.csv. DELQM moved from the 26th to the last business day of the month, 6:00 pm, so the moved grace date has always passed. Holidays are Federal Reserve bank … |
| CR-1530 | 2022-04-18 | Folake Snyder, Trust Funds | Rule change | No LD on Vacation and Holiday | Vacation money is withheld from the member’s wages. Fund counsel advises LD should not be charged on it. Interest still applies. | Trustees’ resolution 2022-03 | S. Moreno | 1.4 | 2022-06-06 | Closed | New key ld\_exempt, comma-separated fund codes, no spaces. LDBASE column added to assess.csv. Applies to every open month from the June 2022 run. |
| CR-1602 | 2022-12-05 | Josiah Herrera, Contributions | Enhancement | Rates by effective work month | Rates in delq.ini are replaced each July, so a June month still open in August is recalculated at the new rate. Look up the rate by work month instead. Also: one employer missing from the master should not stop the whole run, and the scheduler needs to tell a warning from a failure. |   | S. Moreno | 2.0 | 2023-03-20 | Closed | rates.csv with effective work month; Contributions keeps it up and adds rows each July, never edits old ones. E02 retired, replaced by W01. W02 and E03 new. delq.log new. Return codes 0 / 4 / 8: DELQM e-mails Contributions on 4 and pages Operations on 8. |
| CR-1677 | 2023-06-05 | Folake Snyder, Trust Funds | Rule change | LD 15%, interest 10% | New collection policy. Effective with the July 2023 work month. Earlier work months keep 10% and 7% no matter when they are assessed. | Trustees’ resolution 2023-05 | S. Moreno | 2.1 | 2023-07-17 | Closed | \[terms\] split into \[terms YYYY-MM\], first work month in the name. E04 new. Terms change only by trustees’ resolution: add a section, leave the old ones. |
| CR-1719 | 2023-11-13 | Alejandra Garrett, Trust Accounting | Correction | Pennies off against the GL | DELQ and the general ledger differ by 1 to 3 cents on some employers every month. GL rounds half up by fund. |   | S. Moreno | 2.2 | 2024-02-12 | Closed | Floating point replaced with decimal. Contributions rounded half up by fund and class, interest by fund, which is how CONTRIB posts to the GL. |
| CR-1783 | 2024-06-10 | Josiah Herrera, Contributions | Enhancement | Returned checks | A check returned by the bank still counts as paid. Contributions has been taking them out of the extract by hand. |   | S. Moreno | 2.3 | 2024-08-19 | Closed | Extract adds TYPE (P payment, R returned) and REF (receipt number of the returned check). A check comes back whole, so every fund row of the receipt is dropped; the amount on the R row is not used. W03 new; normally means the original month is already closed, nothing to do. |
| CR-1822 | 2024-10-21 | Josiah Herrera, Contributions | Enhancement | Estimate contributions for employers that do not report | No report means no hours and so no assessment. Estimate from the last six reports. | Tabled by trustees 12/2024 |   |   |   | Deferred | Contributions follows up non-reporting employers by hand from a CONTRIB report. |
| CR-1841 | 2025-03-03 | Folake Snyder, Trust Funds | Enhancement | Hold codes | Employers referred to fund counsel are still getting our letters, and so are employers keeping up a payment plan. Stop both. LD is suspended while an employer is on a plan; interest keeps running. | Trustees’ resolution 2025-02 | B. Rios | 2.4 | 2025-05-12 | Closed | HOLD added to the employer master: L referred to counsel, P payment plan, blank none. Both stay in assess.csv. Log shows letters and held separately; E08 if they do not add up to the assessments. |
| CR-1906 | 2025-10-27 | Alejandra Garrett, Trust Accounting | Rule change | Small shortages | We spend more than the money chasing shortages of a dollar or two. Leave out a work month when the shortage over all funds is under \$5.00. | Trustees’ resolution 2025-09 | B. Rios | 2.5 | 2026-01-20 | Closed | New key tolerance. Exactly \$5.00 is assessed. Also W04: the 2026 holiday line had been missed in December. |
| CR-1922 | 2026-04-06 | Michelle Kennedy, Client Services | Infrastructure | Move DELQM to new job server | dsbapp01 is being retired. |   | B. Rios |   | 2026-06-15 | Closed | Now dsbapp03, Python 3.11, same directory and schedule. No program change. |
| CR-1935 | 2026-05-11 | Josiah Herrera, Contributions | Enhancement | Weekly run | Run DELQ every Friday as well as at month end. |   |   |   |   | Withdrawn | Requester withdrew 06/02/2026. |
| CR-1958 | 2026-07-13 | Michelle Kennedy, Client Services | Enhancement | Change of mailing vendor | Presidio Print &amp; Mail takes over from Tamalpais Mailing Services with the September 30 run. They need their own record layout and want each open month listed on the letter. |   | B. Rios | 2.6 | 2026-09-14 | Closed | 160 bytes ending in CRLF. H record first, N per employer, D per work month, T last. Account number is 47 (our client number at Presidio) + employer number + mod 10 check digit (Luhn), which Presidio checks on receipt. BCFC is the trust’s code at Presidio. Letter codes unchanged. Operations sends by … |
| CR-1987 | 2026-11-16 | Folake Snyder, Trust Funds | Enhancement | Letters by e-mail | E-mail a copy of the letter to employers who ask for it. Needs an e-mail address on the employer master. |   |   |   |   | Open | Not scheduled. |

## DELQ\_testrun\_20261130.zip

[Open the file](inputs/DELQ_testrun_20261130.zip) · ZIP archive, 13 KB

```
DELQ_testrun_20261130/README.txt  (337 bytes)
DELQ_testrun_20261130/in/employers.csv  (3,496 bytes)
DELQ_testrun_20261130/in/hours.csv  (6,870 bytes)
DELQ_testrun_20261130/in/payments.csv  (26,350 bytes)
DELQ_testrun_20261130/in/rates.csv  (998 bytes)
DELQ_testrun_20261130/out/assess.csv  (4,143 bytes)
DELQ_testrun_20261130/out/letters.txt  (6,966 bytes)
DELQ_testrun_20261130/out/delq.log  (482 bytes)
```

## PS-07\_Comments\_and\_Program\_Documentation.pdf

[Open the file](inputs/PS-07_Comments_and_Program_Documentation.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
PS-07 Rev. C   05/01/2024
Page 1
Drumm Street Benefit Administrators, Inc.
PS-07 Source Comments and Program Documentation
Standard
PS-07
Revision
C, effective 05/01/2024 (replaces Rev. B, 01/15/2018)
Owner
Application Programming
Applies to
All production programs, scripts and their configuration files
1. Purpose
A programmer who has never seen the program should be able to change it safely from the source and the
program documentation alone.
2. Source comments
2.1
Header. Every source file starts with a header giving the program name and purpose, how it is run,
files read and written, return codes, and the full revision history, oldest first. Each revision line has
version, date installed (MM/DD/YYYY), programmer’s initials, CR number and one line on the change.
2.2
Functions. Every function has a docstring: what it does, its arguments, what it returns, and any
message it can issue. Give units and formats where they are not obvious. One line is enough for a
one-line function.
2.3
In-line comments. Say why, not what. Explain business rules, order that matters, special values and
anything a reader might take for a mistake. Do not repeat the statement in words.
2.4
CR numbers. Where a rule or a piece of code came from a change request, put the CR number in the
comment.
2.5
Names and constants. Where a short name or a constant does not explain itself, explain it where it is
first set.
2.6
Fixed-width records. Show the positions next to the code that builds the record.
2.7
Configuration files. Comment each section and key: meaning, unit, and who may change it.
2.8
Old comments. Correct or remove a comment that is no longer true. Do not leave old code
commented out.
2.9
Comment-only edits. These do not change statements, do not need a CR and do not get a new
program version or a line in the header history. Record them in the document control table of the
program documentation.
Example of a header, from program PSTUB:
"""PSTUB - print pension benefit stubs.
Reads the monthly benefit file and writes one stub per payee for the check printer.
Run:     python3 pstub.py --month YYYY-MM
Reads:   benefits.csv, payees.csv
Writes:  stubs.txt, pstub.log
Returns: 0 finished, 8 stopped, nothing printed
Revisions
  1.0  03/12/2018  MB  CR-1102  Original program
  1.1  08/05/2019  MB  CR-1239  Print year-to-date withholding
"""

--- page 2 of 2 ---
PS-07 Rev. C   05/01/2024
Page 2
3. Program documentation
One Word document per program, named PROGRAM_Program_Documentation_vX.Y.docx. Its version is
the program version it describes. It describes the program as it now runs; how it used to run belongs in the
revision history only. Sections, in this order:
No.
Section
Content
1
Document control
Version, date, author and change for each issue of the document
2
Purpose and background
What the program is for, and the business terms needed to follow it
3
Operation
Job, schedule, server, command line, where input comes from and
output goes, how to rerun
4
Program structure
Order of processing, and a table of every function with its purpose
5
Configuration
Every section and key, current value, meaning, who may change it
6
Input files
Layout of each file
7
Processing rules
Each rule with its CR number, and at least one worked example with
figures from an actual run
8
Output files
Layout of each file; positions and lengths for fixed-width records
9
Messages and return codes
Every message, its cause and what to do
10
Revision history
Every release: version, date, programmer, CR, what changed and why
11
Maintenance
Routine upkeep, known limits, and change requests not done
```

## delq.ini

[Open the file](inputs/delq.ini) · INI file, 1 KB

```
[files]
employers = in/employers.csv
hours = in/hours.csv
payments = in/payments.csv
rates = in/rates.csv
assess = out/assess.csv
letters = out/letters.txt
log = out/delq.log

[dates]
due_day = 15
grace_day = 25

[terms 2019-01]
ld_pct = 10
ld_min = 50.00
int_pct = 7
ld_exempt = VH

[terms 2023-07]
ld_pct = 15
ld_min = 50.00
int_pct = 10
ld_exempt = VH

[limits]
tolerance = 5.00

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

[Open the file](inputs/delq.py) · Python code, 9 KB

```
#!/usr/bin/env python3
# delq.py - delinquency assessment
# Bay Counties Floor Coverers Trust Funds
#
# 1.0  04/08/2019  MB  original program
# 1.1  10/21/2019  MB  CR-1254 minimum LD
# 1.1.1 01/27/2020 MB  CR-1291 December work month
# 1.2  02/16/2021  MB  CR-1398 letter file for mailing vendor

import argparse
import configparser
import csv
import sys
from datetime import date, datetime, timedelta
from decimal import Decimal, ROUND_HALF_UP

VER = '2.6'
FUNDS = ('HW', 'PN', 'VH', 'AP')
RL = 160
PFX = '47'
WARN = []
D0 = Decimal('0.00')


def pd(s):
    return datetime.strptime(s.strip(), '%m/%d/%Y').date()


def rnd(x):
    return x.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)


def die(msg):
    print(msg, file=sys.stderr)
    sys.exit(8)


def warn(msg):
    WARN.append(msg)


def load_cfg(p):
    c = configparser.ConfigParser()
    if not c.read(p):
        die('DELQ-E01 config file not found: ' + p)
    return c


def load_hol(cfg):
    hol = set()
    for y, v in cfg['holidays'].items():
        for s in v.split(','):
            hol.add(pd(s.strip() + '/' + y))
    return hol


def load_rates(p):
    rt = {}
    with open(p, newline='') as f:
        for r in csv.DictReader(f):
            rt.setdefault((r['FUND'], r['CLASS']), []).append(
                (r['EFF'], Decimal(r['RATE'])))
    for v in rt.values():
        v.sort()
    return rt


def rate(rt, f, c, wm):
    x = None
    for eff, v in rt.get((f, c), []):
        if eff <= wm:
            x = v
    if x is None:
        die('DELQ-E03 no rate for %s.%s work month %s' % (f, c, wm))
    return x


def load_er(p):
    er = {}
    with open(p, newline='') as f:
        for r in csv.DictReader(f):
            r['HOLD'] = r['HOLD'].strip()
            er[r['ERNO']] = r
    return er


def load_hrs(p):
    h = {}
    with open(p, newline='') as f:
        for r in csv.DictReader(f):
            k = (r['ERNO'], r['WM'])
            s = int(r['SEQ'])
            if k not in h or s > h[k][0]:
                h[k] = (s, {})
            if s == h[k][0]:
                d = h[k][1]
                d[r['CLASS']] = d.get(r['CLASS'], D0) + Decimal(r['HOURS'])
    return h


def load_pay(p):
    py = {}
    with open(p, newline='') as f:
        rows = list(csv.DictReader(f))
    ok = set(r['RCPT'] for r in rows if r['TYPE'] == 'P')
    bad = set()
    for r in rows:
        if r['TYPE'] == 'R':
            if r['REF'] in ok:
                bad.add(r['REF'])
            else:
                warn('DELQ-W03 returned item %s, receipt %s not in extract'
                     % (r['RCPT'], r['REF']))
    for r in rows:
        if r['TYPE'] != 'P' or r['RCPT'] in bad:
            continue
        k = (r['ERNO'], r['WM'], r['FUND'])
        py.setdefault(k, []).append((pd(r['RDATE']), Decimal(r['AMT'])))
    return py


def due(wm, dom):
    y, m = int(wm[:4]), int(wm[5:7])
    return date(y + m // 12, m % 12 + 1, dom)


def grace(wm, cfg, hol):
    d = due(wm, cfg.getint('dates', 'grace_day'))
    while d.weekday() > 4 or d in hol:
        d += timedelta(days=1)
    return d


def policy(cfg, wm):
    s = None
    for x in sorted(cfg.sections()):
        if x.startswith('terms ') and x[6:] <= wm:
            s = x
    if s is None:
        die('DELQ-E04 no terms for work month ' + wm)
    return cfg[s]


def assess(k, hold, hrs, py, rt, cfg, hol, asof):
    er, wm = k
    dd = due(wm, cfg.getint('dates', 'due_day'))
    gd = grace(wm, cfg, hol)
    if asof <= gd:
        return None
    # LD is 10% with a $50 floor, interest is 7% a year
    t = policy(cfg, wm)
    lp = Decimal(t['ld_pct']) / 100
    ip = Decimal(t['int_pct']) / 100
    nold = t['ld_exempt'].split(',')
    owed = paid = late = unpd = sh = ldb = intr = D0
    for f in FUNDS:
        o = D0
        for c, h in hrs.items():
            o += rnd(h * rate(rt, f, c, wm))
        p = sorted(py.get((er, wm, f), []))
        ot = sum((a for d, a in p if d <= gd), D0)
        short = max(o - ot, D0)
        bal = short
        i = D0
        for d, a in p:
            if d <= gd or bal <= 0:
                continue
            x = min(a, bal)
            # interest runs from the due date, not the grace date
            i += x * ip * (d - dd).days / 365
            bal -= x
            late += x
        i += bal * ip * (asof - dd).days / 365
        owed += o
        paid += ot
        unpd += bal
        sh += short
        if f not in nold:
            ldb += short
        intr += rnd(i)
    if sh == 0 or sh < Decimal(cfg['limits']['tolerance']):
        return None
    ld = D0
    if ldb > 0 and hold != 'P':
        ld = max(rnd(ldb * lp), Decimal(t['ld_min']))
    return {'ERNO': er, 'WM': wm, 'DUE': dd, 'GRACE': gd,
            'OWED': owed, 'PAID': paid, 'LATE': late, 'UNPAID': unpd,
            'LDBASE': ldb, 'LD': ld, 'INT': intr, 'TOTAL': unpd + ld + intr,
            'DAYS': (asof - dd).days, 'HOLD': hold}


COLS = ['ERNO', 'NAME', 'WM', 'DUE', 'GRACE', 'OWED', 'PAID', 'LATE',
        'UNPAID', 'LDBASE', 'LD', 'INT', 'TOTAL', 'DAYS', 'HOLD']
MONEY = ('OWED', 'PAID', 'LATE', 'UNPAID', 'LDBASE', 'LD', 'INT',
         'TOTAL')


def write_assess(p, out, er):
    with open(p, 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(COLS)
        for r in out:
            d = dict(r, NAME=er[r['ERNO']]['NAME'],
                     DUE=r['DUE'].strftime('%m/%d/%Y'),
                     GRACE=r['GRACE'].strftime('%m/%d/%Y'))
            for c in MONEY:
                d[c] = '%.2f' % d[c]
            w.writerow([d[c] for c in COLS])


def amt(x, n):
    return str(int(x * 100)).zfill(n)


def txt(s, n):
    return s.strip().upper()[:n].ljust(n)


def ckd(s):
    t = 0
    for i, ch in enumerate(reversed(s)):
        n = int(ch)
        if i % 2 == 0:
            n *= 2
            if n > 9:
                n -= 9
        t += n
    return str((10 - t % 10) % 10)


def write_ltr(p, out, er, asof):
    g = {}
    for r in out:
        g.setdefault(r['ERNO'], []).append(r)
    rec = ['H' + 'DELQ' + 'BCFC' + asof.strftime('%Y%m%d')]
    nn = nd = 0
    tot = held = D0
    for no in sorted(g):
        ms = g[no]
        if er[no]['HOLD']:
            held += sum(r['TOTAL'] for r in ms)
            continue
        od = [r['DUE'] for r in ms if r['UNPAID'] > 0]
        if not od:
            lc = 'D'
        else:
            n = (asof - min(od)).days
            lc = 'A' if n <= 30 else 'B' if n <= 60 else 'C'
        e = er[no]
        ac = PFX + no
        ac += ckd(ac)
        t = sum(r['TOTAL'] for r in ms)
        tot += t
        rec.append('N' + ac + lc + txt(e['NAME'], 35) + txt(e['ADDR'], 30)
                   + txt(e['CITY'], 20) + txt(e['ST'], 2)
                   + txt(e['ZIP'].replace('-', ''), 9) + str(len(ms)).zfill(2)
                   + amt(sum(r['UNPAID'] for r in ms), 11)
                   + amt(sum(r['LD'] for r in ms), 11)
                   + amt(sum(r['INT'] for r in ms), 11) + amt(t, 11))
        nn += 1
        for r in ms:
            rec.append('D' + ac + r['WM'].replace('-', '')
                       + r['DUE'].strftime('%Y%m%d') + amt(r['UNPAID'], 11)
                       + amt(r['LD'], 11) + amt(r['INT'], 11)
                       + amt(r['TOTAL'], 11))
            nd += 1
    rec.append('T' + str(nn).zfill(6) + str(nd).zfill(6) + amt(tot, 13))
    # 120 byte records
    with open(p, 'w', newline='') as f:
        for s in rec:
            f.write(s.ljust(RL) + '\r\n')
    return nn, tot, held


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--config', default='delq.ini')
    ap.add_argument('--asof')
    a = ap.parse_args()
    cfg = load_cfg(a.config)
    # run on the 26th or later
    asof = pd(a.asof) if a.asof else date.today()
    hol = load_hol(cfg)
    if str(asof.year) not in cfg['holidays']:
        warn('DELQ-W04 no holidays in config for %d' % asof.year)
    fl = cfg['files']
    er = load_er(fl['employers'])
    hrs = load_hrs(fl['hours'])
    py = load_pay(fl['payments'])
    rt = load_rates(fl['rates'])
    for k in sorted(set(k[:2] for k in py) - set(hrs)):
        warn('DELQ-W02 payment with no report: %s %s' % k)
    out = []
    for k in sorted(hrs):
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
    rc = 4 if WARN else 0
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

## delq\_git\_log.txt

[Open the file](inputs/delq_git_log.txt) · text, 41 KB

```
commit 23e5facb93a568fc20d62170356112020d201585 (tag: v1.0)
Author: Martha Bryant <mbryant@drummstreetbenefits.com>
Date:   2019-04-08 16:12:40 -0700

    v1.0 CR-1187 DELQ original program
    
    Replaces the delinquency spreadsheet.

diff --git a/delq.ini b/delq.ini
new file mode 100644
index 0000000..a65ab84
--- /dev/null
+++ b/delq.ini
@@ -0,0 +1,23 @@
+[files]
+employers = in/employers.csv
+hours = in/hours.csv
+payments = in/payments.csv
+assess = out/assess.csv
+
+[dates]
+due_day = 15
+grace_day = 25
+
+[terms]
+ld_pct = 10
+int_pct = 7
+
+[rates]
+HW.J = 10.40
+HW.A = 10.40
+PN.J = 11.75
+PN.A = 4.70
+VH.J = 2.50
+VH.A = 1.25
+AP.J = 0.75
+AP.A = 0.75
diff --git a/delq.py b/delq.py
new file mode 100644
index 0000000..e0fe643
--- /dev/null
+++ b/delq.py
@@ -0,0 +1,154 @@
+#!/usr/bin/env python3
+# delq.py - delinquency assessment
+# Bay Counties Floor Coverers Trust Funds
+#
+# 1.0  04/08/2019  MB  original program
+
+import argparse
+import configparser
+import csv
+import sys
+from datetime import date, datetime
+
+VER = '1.0'
+FUNDS = ('HW', 'PN', 'VH', 'AP')
+
+
+def pd(s):
+    return datetime.strptime(s.strip(), '%m/%d/%Y').date()
+
+
+def rnd(x):
+    return round(x, 2)
+
+
+def load_cfg(p):
+    c = configparser.ConfigParser()
+    if not c.read(p):
+        raise SystemExit('DELQ-E01 config file not found: ' + p)
+    return c
+
+
+def load_er(p):
+    er = {}
+    with open(p, newline='') as f:
+        for r in csv.DictReader(f):
+            er[r['ERNO']] = r
+    return er
+
+
+def load_hrs(p):
+    h = {}
+    with open(p, newline='') as f:
+        for r in csv.DictReader(f):
+            k = (r['ERNO'], r['WM'])
+            s = int(r['SEQ'])
+            if k not in h or s > h[k][0]:
+                h[k] = (s, {})
+            if s == h[k][0]:
+                d = h[k][1]
+                d[r['CLASS']] = d.get(r['CLASS'], 0.0) + float(r['HOURS'])
+    return h
+
+
+def load_pay(p):
+    py = {}
+    with open(p, newline='') as f:
+        for r in csv.DictReader(f):
+            k = (r['ERNO'], r['WM'], r['FUND'])
+            py.setdefault(k, []).append((pd(r['RDATE']), float(r['AMT'])))
+    return py
+
+
+def due(wm, dom):
+    y, m = int(wm[:4]), int(wm[5:7])
+    return date(y, m + 1, dom)
+
+
+def assess(k, hrs, py, cfg, asof):
+    er, wm = k
+    dd = due(wm, cfg.getint('dates', 'due_day'))
+    gd = due(wm, cfg.getint('dates', 'grace_day'))
+    if asof <= gd:
+        return None
+    # LD is 10%, interest is 7% a year
+    lp = cfg.getfloat('terms', 'ld_pct') / 100
+    ip = cfg.getfloat('terms', 'int_pct') / 100
+    owed = paid = late = unpd = ldb = intr = 0.0
+    for f in FUNDS:
+        o = 0.0
+        for c, h in hrs.items():
+            o += rnd(h * cfg.getfloat('rates', f + '.' + c))
+        p = sorted(py.get((er, wm, f), []))
+        ot = sum(a for d, a in p if d <= gd)
+        short = max(o - ot, 0.0)
+        bal = short
+        i = 0.0
+        for d, a in p:
+            if d <= gd or bal <= 0:
+                continue
+            x = min(a, bal)
+            # interest runs from the due date, not the grace date
+            i += x * ip * (d - dd).days / 365
+            bal -= x
+            late += x
+        i += bal * ip * (asof - dd).days / 365
+        owed += o
+        paid += ot
+        unpd += bal
+        ldb += short
+        intr += i
+    if rnd(ldb) == 0:
+        return None
+    ld = rnd(ldb * lp)
+    intr = rnd(intr)
+    return {'ERNO': er, 'WM': wm, 'DUE': dd,
+            'OWED': owed, 'PAID': paid, 'LATE': late, 'UNPAID': unpd,
+            'LD': ld, 'INT': intr, 'TOTAL': unpd + ld + intr,
+            'DAYS': (asof - dd).days}
+
+
+COLS = ['ERNO', 'NAME', 'WM', 'DUE', 'OWED', 'PAID', 'LATE', 'UNPAID',
+        'LD', 'INT', 'TOTAL', 'DAYS']
+MONEY = ('OWED', 'PAID', 'LATE', 'UNPAID', 'LD', 'INT', 'TOTAL')
+
+
+def write_assess(p, out, er):
+    with open(p, 'w', newline='') as f:
+        w = csv.writer(f)
+        w.writerow(COLS)
+        for r in out:
+            d = dict(r, NAME=er[r['ERNO']]['NAME'],
+                     DUE=r['DUE'].strftime('%m/%d/%Y'))
+            for c in MONEY:
+                d[c] = '%.2f' % d[c]
+            w.writerow([d[c] for c in COLS])
+
+
+def main():
+    ap = argparse.ArgumentParser()
+    ap.add_argument('--config', default='delq.ini')
+    ap.add_argument('--asof')
+    a = ap.parse_args()
+    cfg = load_cfg(a.config)
+    # run on the 26th or later
+    asof = pd(a.asof) if a.asof else date.today()
+    fl = cfg['files']
+    er = load_er(fl['employers'])
+    hrs = load_hrs(fl['hours'])
+    py = load_pay(fl['payments'])
+    out = []
+    for k in sorted(hrs):
+        if k[0] not in er:
+            raise SystemExit('DELQ-E02 employer not on file: ' + k[0])
+        r = assess(k, hrs[k][1], py, cfg, asof)
+        if r:
+            out.append(r)
+    write_assess(fl['assess'], out, er)
+    print('DELQ %s  as of %s' % (VER, asof.strftime('%m/%d/%Y')))
+    print('employers %d  reports %d  assessed %d' % (len(er), len(hrs), len(out)))
+    print('total assessed %.2f' % sum(r['TOTAL'] for r in out))
+
+
+if __name__ == '__main__':
+    main()

commit b7bb78cd478c29e469bdb9cc9d837aa380503011
Author: Martha Bryant <mbryant@drummstreetbenefits.com>
Date:   2019-07-29 10:20:11 -0700

    delq.ini: 2019 rates

diff --git a/delq.ini b/delq.ini
index a65ab84..7f4cd15 100644
--- a/delq.ini
+++ b/delq.ini
@@ -13,10 +13,10 @@ ld_pct = 10
 int_pct = 7
 
 [rates]
-HW.J = 10.40
-HW.A = 10.40
-PN.J = 11.75
-PN.A = 4.70
+HW.J = 10.95
+HW.A = 10.95
+PN.J = 12.15
+PN.A = 4.90
 VH.J = 2.50
 VH.A = 1.25
 AP.J = 0.75

commit fcac095aaca3c2950cd586b70803f715be1fd100 (tag: v1.1)
Author: Martha Bryant <mbryant@drummstreetbenefits.com>
Date:   2019-10-21 11:03:17 -0700

    v1.1 CR-1254 minimum liquidated damages $50 per employer per work month

diff --git a/delq.ini b/delq.ini
index 7f4cd15..6bdb9b7 100644
--- a/delq.ini
+++ b/delq.ini
@@ -10,6 +10,7 @@ grace_day = 25
 
 [terms]
 ld_pct = 10
+ld_min = 50.00
 int_pct = 7
 
 [rates]
diff --git a/delq.py b/delq.py
index e0fe643..f222c80 100644
--- a/delq.py
+++ b/delq.py
@@ -3,6 +3,7 @@
 # Bay Counties Floor Coverers Trust Funds
 #
 # 1.0  04/08/2019  MB  original program
+# 1.1  10/21/2019  MB  CR-1254 minimum LD
 
 import argparse
 import configparser
@@ -10,7 +11,7 @@ import csv
 import sys
 from datetime import date, datetime
 
-VER = '1.0'
+VER = '1.1'
 FUNDS = ('HW', 'PN', 'VH', 'AP')
 
 
@@ -71,7 +72,7 @@ def assess(k, hrs, py, cfg, asof):
     gd = due(wm, cfg.getint('dates', 'grace_day'))
     if asof <= gd:
         return None
-    # LD is 10%, interest is 7% a year
+    # LD is 10% with a $50 floor, interest is 7% a year
     lp = cfg.getfloat('terms', 'ld_pct') / 100
     ip = cfg.getfloat('terms', 'int_pct') / 100
     owed = paid = late = unpd = ldb = intr = 0.0
@@ -100,7 +101,7 @@ def assess(k, hrs, py, cfg, asof):
         intr += i
     if rnd(ldb) == 0:
         return None
-    ld = rnd(ldb * lp)
+    ld = max(rnd(ldb * lp), cfg.getfloat('terms', 'ld_min'))
     intr = rnd(intr)
     return {'ERNO': er, 'WM': wm, 'DUE': dd,
             'OWED': owed, 'PAID': paid, 'LATE': late, 'UNPAID': unpd,

commit d67c05ba93bddee8d33a136399d8f86812143ef4 (tag: v1.1.1)
Author: Martha Bryant <mbryant@drummstreetbenefits.com>
Date:   2020-01-27 09:48:02 -0800

    v1.1.1 CR-1291 EMERGENCY - January run died on December work month
    
    date() got month 13. CR written up after the fact.

diff --git a/delq.py b/delq.py
index f222c80..55eac5a 100644
--- a/delq.py
+++ b/delq.py
@@ -4,6 +4,7 @@
 #
 # 1.0  04/08/2019  MB  original program
 # 1.1  10/21/2019  MB  CR-1254 minimum LD
+# 1.1.1 01/27/2020 MB  CR-1291 December work month
 
 import argparse
 import configparser
@@ -11,7 +12,7 @@ import csv
 import sys
 from datetime import date, datetime
 
-VER = '1.1'
+VER = '1.1.1'
 FUNDS = ('HW', 'PN', 'VH', 'AP')
 
 
@@ -63,7 +64,7 @@ def load_pay(p):
 
 def due(wm, dom):
     y, m = int(wm[:4]), int(wm[5:7])
-    return date(y, m + 1, dom)
+    return date(y + m // 12, m % 12 + 1, dom)
 
 
 def assess(k, hrs, py, cfg, asof):

commit 999421122316e59b7cff50418b3a215d08125146
Author: Martha Bryant <mbryant@drummstreetbenefits.com>
Date:   2020-07-27 09:35:49 -0700

    delq.ini: 2020 rates

diff --git a/delq.ini b/delq.ini
index 6bdb9b7..6d791d6 100644
--- a/delq.ini
+++ b/delq.ini
@@ -14,11 +14,11 @@ ld_min = 50.00
 int_pct = 7
 
 [rates]
-HW.J = 10.95
-HW.A = 10.95
-PN.J = 12.15
-PN.A = 4.90
+HW.J = 11.45
+HW.A = 11.45
+PN.J = 12.60
+PN.A = 5.12
 VH.J = 2.50
 VH.A = 1.25
-AP.J = 0.75
-AP.A = 0.75
+AP.J = 0.80
+AP.A = 0.80

commit ca0c75e4e3a53d05d2db1ab9bd62c7761f3ab128 (tag: v1.2)
Author: Martha Bryant <mbryant@drummstreetbenefits.com>
Date:   2021-02-16 14:30:55 -0800

    v1.2 CR-1398 fixed-width letter file for Tamalpais Mailing
    
    Program documentation updated to 1.2.

diff --git a/delq.ini b/delq.ini
index 6d791d6..8dfb8a1 100644
--- a/delq.ini
+++ b/delq.ini
@@ -3,6 +3,7 @@ employers = in/employers.csv
 hours = in/hours.csv
 payments = in/payments.csv
 assess = out/assess.csv
+letters = out/letters.txt
 
 [dates]
 due_day = 15
diff --git a/delq.py b/delq.py
index 55eac5a..e8781e6 100644
--- a/delq.py
+++ b/delq.py
@@ -5,6 +5,7 @@
 # 1.0  04/08/2019  MB  original program
 # 1.1  10/21/2019  MB  CR-1254 minimum LD
 # 1.1.1 01/27/2020 MB  CR-1291 December work month
+# 1.2  02/16/2021  MB  CR-1398 letter file for mailing vendor
 
 import argparse
 import configparser
@@ -12,8 +13,9 @@ import csv
 import sys
 from datetime import date, datetime
 
-VER = '1.1.1'
+VER = '1.2'
 FUNDS = ('HW', 'PN', 'VH', 'AP')
+RL = 120
 
 
 def pd(s):
@@ -127,6 +129,45 @@ def write_assess(p, out, er):
             w.writerow([d[c] for c in COLS])
 
 
+def amt(x, n):
+    return str(int(round(x * 100))).zfill(n)
+
+
+def txt(s, n):
+    return s.strip().upper()[:n].ljust(n)
+
+
+def write_ltr(p, out, er, asof):
+    g = {}
+    for r in out:
+        g.setdefault(r['ERNO'], []).append(r)
+    rec = []
+    tot = 0.0
+    for no in sorted(g):
+        ms = g[no]
+        od = [r['DUE'] for r in ms if rnd(r['UNPAID']) > 0]
+        if not od:
+            lc = 'D'
+        else:
+            n = (asof - min(od)).days
+            lc = 'A' if n <= 30 else 'B' if n <= 60 else 'C'
+        e = er[no]
+        t = sum(r['TOTAL'] for r in ms)
+        tot += t
+        rec.append('N' + no + lc + txt(e['NAME'], 30) + txt(e['ADDR'], 25)
+                   + txt(e['CITY'], 15) + txt(e['ST'], 2) + txt(e['ZIP'], 5)
+                   + amt(sum(r['UNPAID'] for r in ms), 9)
+                   + amt(sum(r['LD'] for r in ms), 8)
+                   + amt(sum(r['INT'] for r in ms), 8) + amt(t, 9))
+    nn = len(rec)
+    rec.append('T' + str(nn).zfill(6) + amt(tot, 11))
+    # 120 byte records
+    with open(p, 'w', newline='') as f:
+        for s in rec:
+            f.write(s.ljust(RL) + '\n')
+    return nn
+
+
 def main():
     ap = argparse.ArgumentParser()
     ap.add_argument('--config', default='delq.ini')
@@ -147,8 +188,10 @@ def main():
         if r:
             out.append(r)
     write_assess(fl['assess'], out, er)
+    nn = write_ltr(fl['letters'], out, er, asof)
     print('DELQ %s  as of %s' % (VER, asof.strftime('%m/%d/%Y')))
     print('employers %d  reports %d  assessed %d' % (len(er), len(hrs), len(out)))
+    print('letters %d' % nn)
     print('total assessed %.2f' % sum(r['TOTAL'] for r in out))
 
 

commit 5efc2b48eb5f8e50c0dabfd1b3cde0df0f50d12f
Author: Samuel Moreno <smoreno@drummstreetbenefits.com>
Date:   2021-07-26 14:07:20 -0700

    delq.ini: 2021 rates

diff --git a/delq.ini b/delq.ini
index 8dfb8a1..7568992 100644
--- a/delq.ini
+++ b/delq.ini
@@ -15,11 +15,11 @@ ld_min = 50.00
 int_pct = 7
 
 [rates]
-HW.J = 11.45
-HW.A = 11.45
-PN.J = 12.60
-PN.A = 5.12
-VH.J = 2.50
-VH.A = 1.25
+HW.J = 12.05
+HW.A = 12.05
+PN.J = 12.95
+PN.A = 5.30
+VH.J = 3.00
+VH.A = 1.50
 AP.J = 0.80
 AP.A = 0.80

commit c9be10bdfa7f29d9db6aa26205d6abfe9218d91e (tag: v1.3)
Author: Samuel Moreno <smoreno@drummstreetbenefits.com>
Date:   2021-09-13 10:21:33 -0700

    v1.3 CR-1466 roll grace date to next business day
    
    Holiday list is in delq.ini, needs a line added every year.

diff --git a/delq.ini b/delq.ini
index 7568992..6d39c92 100644
--- a/delq.ini
+++ b/delq.ini
@@ -23,3 +23,8 @@ VH.J = 3.00
 VH.A = 1.50
 AP.J = 0.80
 AP.A = 0.80
+
+[holidays]
+2019 = 01/01, 01/21, 02/18, 05/27, 07/04, 09/02, 10/14, 11/11, 11/28, 12/25
+2020 = 01/01, 01/20, 02/17, 05/25, 07/04, 09/07, 10/12, 11/11, 11/26, 12/25
+2021 = 01/01, 01/18, 02/15, 05/31, 07/05, 09/06, 10/11, 11/11, 11/25, 12/25
diff --git a/delq.py b/delq.py
index e8781e6..eb6df4d 100644
--- a/delq.py
+++ b/delq.py
@@ -11,9 +11,9 @@ import argparse
 import configparser
 import csv
 import sys
-from datetime import date, datetime
+from datetime import date, datetime, timedelta
 
-VER = '1.2'
+VER = '1.3'
 FUNDS = ('HW', 'PN', 'VH', 'AP')
 RL = 120
 
@@ -33,6 +33,14 @@ def load_cfg(p):
     return c
 
 
+def load_hol(cfg):
+    hol = set()
+    for y, v in cfg['holidays'].items():
+        for s in v.split(','):
+            hol.add(pd(s.strip() + '/' + y))
+    return hol
+
+
 def load_er(p):
     er = {}
     with open(p, newline='') as f:
@@ -69,10 +77,17 @@ def due(wm, dom):
     return date(y + m // 12, m % 12 + 1, dom)
 
 
-def assess(k, hrs, py, cfg, asof):
+def grace(wm, cfg, hol):
+    d = due(wm, cfg.getint('dates', 'grace_day'))
+    while d.weekday() > 4 or d in hol:
+        d += timedelta(days=1)
+    return d
+
+
+def assess(k, hrs, py, cfg, hol, asof):
     er, wm = k
     dd = due(wm, cfg.getint('dates', 'due_day'))
-    gd = due(wm, cfg.getint('dates', 'grace_day'))
+    gd = grace(wm, cfg, hol)
     if asof <= gd:
         return None
     # LD is 10% with a $50 floor, interest is 7% a year
@@ -106,14 +121,14 @@ def assess(k, hrs, py, cfg, asof):
         return None
     ld = max(rnd(ldb * lp), cfg.getfloat('terms', 'ld_min'))
     intr = rnd(intr)
-    return {'ERNO': er, 'WM': wm, 'DUE': dd,
+    return {'ERNO': er, 'WM': wm, 'DUE': dd, 'GRACE': gd,
             'OWED': owed, 'PAID': paid, 'LATE': late, 'UNPAID': unpd,
             'LD': ld, 'INT': intr, 'TOTAL': unpd + ld + intr,
             'DAYS': (asof - dd).days}
 
 
-COLS = ['ERNO', 'NAME', 'WM', 'DUE', 'OWED', 'PAID', 'LATE', 'UNPAID',
-        'LD', 'INT', 'TOTAL', 'DAYS']
+COLS = ['ERNO', 'NAME', 'WM', 'DUE', 'GRACE', 'OWED', 'PAID', 'LATE',
+        'UNPAID', 'LD', 'INT', 'TOTAL', 'DAYS']
 MONEY = ('OWED', 'PAID', 'LATE', 'UNPAID', 'LD', 'INT', 'TOTAL')
 
 
@@ -123,7 +138,8 @@ def write_assess(p, out, er):
         w.writerow(COLS)
         for r in out:
             d = dict(r, NAME=er[r['ERNO']]['NAME'],
-                     DUE=r['DUE'].strftime('%m/%d/%Y'))
+                     DUE=r['DUE'].strftime('%m/%d/%Y'),
+                     GRACE=r['GRACE'].strftime('%m/%d/%Y'))
             for c in MONEY:
                 d[c] = '%.2f' % d[c]
             w.writerow([d[c] for c in COLS])
@@ -176,6 +192,7 @@ def main():
     cfg = load_cfg(a.config)
     # run on the 26th or later
     asof = pd(a.asof) if a.asof else date.today()
+    hol = load_hol(cfg)
     fl = cfg['files']
     er = load_er(fl['employers'])
     hrs = load_hrs(fl['hours'])
@@ -184,7 +201,7 @@ def main():
     for k in sorted(hrs):
         if k[0] not in er:
             raise SystemExit('DELQ-E02 employer not on file: ' + k[0])
-        r = assess(k, hrs[k][1], py, cfg, asof)
+        r = assess(k, hrs[k][1], py, cfg, hol, asof)
         if r:
             out.append(r)
     write_assess(fl['assess'], out, er)

commit dc77e0e90e470d4dfa00ca1d405ae7052a4e1ef0
Author: Samuel Moreno <smoreno@drummstreetbenefits.com>
Date:   2021-12-06 08:55:10 -0800

    delq.ini: 2022 holidays

diff --git a/delq.ini b/delq.ini
index 6d39c92..731434c 100644
--- a/delq.ini
+++ b/delq.ini
@@ -28,3 +28,4 @@ AP.A = 0.80
 2019 = 01/01, 01/21, 02/18, 05/27, 07/04, 09/02, 10/14, 11/11, 11/28, 12/25
 2020 = 01/01, 01/20, 02/17, 05/25, 07/04, 09/07, 10/12, 11/11, 11/26, 12/25
 2021 = 01/01, 01/18, 02/15, 05/31, 07/05, 09/06, 10/11, 11/11, 11/25, 12/25
+2022 = 01/01, 01/17, 02/21, 05/30, 06/20, 07/04, 09/05, 10/10, 11/11, 11/24, 12/26

commit 5a345ee75e6ccb9d3cf5ec662ece2b8216cf037e (tag: v1.4)
Author: Samuel Moreno <smoreno@drummstreetbenefits.com>
Date:   2022-06-06 15:40:26 -0700

    v1.4 CR-1530 no LD on vacation/holiday fund, interest still charged

diff --git a/delq.ini b/delq.ini
index 731434c..059add7 100644
--- a/delq.ini
+++ b/delq.ini
@@ -13,6 +13,7 @@ grace_day = 25
 ld_pct = 10
 ld_min = 50.00
 int_pct = 7
+ld_exempt = VH
 
 [rates]
 HW.J = 12.05
diff --git a/delq.py b/delq.py
index eb6df4d..77d518f 100644
--- a/delq.py
+++ b/delq.py
@@ -13,7 +13,7 @@ import csv
 import sys
 from datetime import date, datetime, timedelta
 
-VER = '1.3'
+VER = '1.4'
 FUNDS = ('HW', 'PN', 'VH', 'AP')
 RL = 120
 
@@ -93,7 +93,8 @@ def assess(k, hrs, py, cfg, hol, asof):
     # LD is 10% with a $50 floor, interest is 7% a year
     lp = cfg.getfloat('terms', 'ld_pct') / 100
     ip = cfg.getfloat('terms', 'int_pct') / 100
-    owed = paid = late = unpd = ldb = intr = 0.0
+    nold = cfg.get('terms', 'ld_exempt').split(',')
+    owed = paid = late = unpd = sh = ldb = intr = 0.0
     for f in FUNDS:
         o = 0.0
         for c, h in hrs.items():
@@ -115,21 +116,26 @@ def assess(k, hrs, py, cfg, hol, asof):
         owed += o
         paid += ot
         unpd += bal
-        ldb += short
+        sh += short
+        if f not in nold:
+            ldb += short
         intr += i
-    if rnd(ldb) == 0:
+    if rnd(sh) == 0:
         return None
-    ld = max(rnd(ldb * lp), cfg.getfloat('terms', 'ld_min'))
+    ld = 0.0
+    if rnd(ldb) > 0:
+        ld = max(rnd(ldb * lp), cfg.getfloat('terms', 'ld_min'))
     intr = rnd(intr)
     return {'ERNO': er, 'WM': wm, 'DUE': dd, 'GRACE': gd,
             'OWED': owed, 'PAID': paid, 'LATE': late, 'UNPAID': unpd,
-            'LD': ld, 'INT': intr, 'TOTAL': unpd + ld + intr,
+            'LDBASE': ldb, 'LD': ld, 'INT': intr, 'TOTAL': unpd + ld + intr,
             'DAYS': (asof - dd).days}
 
 
 COLS = ['ERNO', 'NAME', 'WM', 'DUE', 'GRACE', 'OWED', 'PAID', 'LATE',
-        'UNPAID', 'LD', 'INT', 'TOTAL', 'DAYS']
-MONEY = ('OWED', 'PAID', 'LATE', 'UNPAID', 'LD', 'INT', 'TOTAL')
+        'UNPAID', 'LDBASE', 'LD', 'INT', 'TOTAL', 'DAYS']
+MONEY = ('OWED', 'PAID', 'LATE', 'UNPAID', 'LDBASE', 'LD', 'INT',
+         'TOTAL')
 
 
 def write_assess(p, out, er):

commit 2fb9bf35ae42e880e9fd6197234b395a0d9bb7c2
Author: Samuel Moreno <smoreno@drummstreetbenefits.com>
Date:   2022-07-25 11:12:58 -0700

    delq.ini: 2022 rates

diff --git a/delq.ini b/delq.ini
index 059add7..4a7456f 100644
--- a/delq.ini
+++ b/delq.ini
@@ -16,10 +16,10 @@ int_pct = 7
 ld_exempt = VH
 
 [rates]
-HW.J = 12.05
-HW.A = 12.05
-PN.J = 12.95
-PN.A = 5.30
+HW.J = 12.70
+HW.A = 12.70
+PN.J = 13.55
+PN.A = 5.60
 VH.J = 3.00
 VH.A = 1.50
 AP.J = 0.80

commit 3c97116da28b840fc8909573392246e4a409ed13
Author: Samuel Moreno <smoreno@drummstreetbenefits.com>
Date:   2022-12-12 09:14:48 -0800

    delq.ini: 2023 holidays

diff --git a/delq.ini b/delq.ini
index 4a7456f..c4daa7a 100644
--- a/delq.ini
+++ b/delq.ini
@@ -30,3 +30,4 @@ AP.A = 0.80
 2020 = 01/01, 01/20, 02/17, 05/25, 07/04, 09/07, 10/12, 11/11, 11/26, 12/25
 2021 = 01/01, 01/18, 02/15, 05/31, 07/05, 09/06, 10/11, 11/11, 11/25, 12/25
 2022 = 01/01, 01/17, 02/21, 05/30, 06/20, 07/04, 09/05, 10/10, 11/11, 11/24, 12/26
+2023 = 01/02, 01/16, 02/20, 05/29, 06/19, 07/04, 09/04, 10/09, 11/11, 11/23, 12/25

commit aa8105505644d8024b8ffe9f25a30b340c7da23a (tag: v2.0)
Author: Samuel Moreno <smoreno@drummstreetbenefits.com>
Date:   2023-03-20 13:22:09 -0700

    v2.0 CR-1602 rates by effective work month from rates.csv
    
    Rates come out of delq.ini. Also the log file, warnings instead of stopping on an
    unknown employer, and return codes 0/4/8 for the scheduler.

diff --git a/delq.ini b/delq.ini
index c4daa7a..db090e2 100644
--- a/delq.ini
+++ b/delq.ini
@@ -2,8 +2,10 @@
 employers = in/employers.csv
 hours = in/hours.csv
 payments = in/payments.csv
+rates = in/rates.csv
 assess = out/assess.csv
 letters = out/letters.txt
+log = out/delq.log
 
 [dates]
 due_day = 15
@@ -15,16 +17,6 @@ ld_min = 50.00
 int_pct = 7
 ld_exempt = VH
 
-[rates]
-HW.J = 12.70
-HW.A = 12.70
-PN.J = 13.55
-PN.A = 5.60
-VH.J = 3.00
-VH.A = 1.50
-AP.J = 0.80
-AP.A = 0.80
-
 [holidays]
 2019 = 01/01, 01/21, 02/18, 05/27, 07/04, 09/02, 10/14, 11/11, 11/28, 12/25
 2020 = 01/01, 01/20, 02/17, 05/25, 07/04, 09/07, 10/12, 11/11, 11/26, 12/25
diff --git a/delq.py b/delq.py
index 77d518f..0cfca84 100644
--- a/delq.py
+++ b/delq.py
@@ -13,9 +13,10 @@ import csv
 import sys
 from datetime import date, datetime, timedelta
 
-VER = '1.4'
+VER = '2.0'
 FUNDS = ('HW', 'PN', 'VH', 'AP')
 RL = 120
+WARN = []
 
 
 def pd(s):
@@ -26,10 +27,19 @@ def rnd(x):
     return round(x, 2)
 
 
+def die(msg):
+    print(msg, file=sys.stderr)
+    sys.exit(8)
+
+
+def warn(msg):
+    WARN.append(msg)
+
+
 def load_cfg(p):
     c = configparser.ConfigParser()
     if not c.read(p):
-        raise SystemExit('DELQ-E01 config file not found: ' + p)
+        die('DELQ-E01 config file not found: ' + p)
     return c
 
 
@@ -41,6 +51,27 @@ def load_hol(cfg):
     return hol
 
 
+def load_rates(p):
+    rt = {}
+    with open(p, newline='') as f:
+        for r in csv.DictReader(f):
+            rt.setdefault((r['FUND'], r['CLASS']), []).append(
+                (r['EFF'], float(r['RATE'])))
+    for v in rt.values():
+        v.sort()
+    return rt
+
+
+def rate(rt, f, c, wm):
+    x = None
+    for eff, v in rt.get((f, c), []):
+        if eff <= wm:
+            x = v
+    if x is None:
+        die('DELQ-E03 no rate for %s.%s work month %s' % (f, c, wm))
+    return x
+
+
 def load_er(p):
     er = {}
     with open(p, newline='') as f:
@@ -84,7 +115,7 @@ def grace(wm, cfg, hol):
     return d
 
 
-def assess(k, hrs, py, cfg, hol, asof):
+def assess(k, hrs, py, rt, cfg, hol, asof):
     er, wm = k
     dd = due(wm, cfg.getint('dates', 'due_day'))
     gd = grace(wm, cfg, hol)
@@ -98,7 +129,7 @@ def assess(k, hrs, py, cfg, hol, asof):
     for f in FUNDS:
         o = 0.0
         for c, h in hrs.items():
-            o += rnd(h * cfg.getfloat('rates', f + '.' + c))
+            o += rnd(h * rate(rt, f, c, wm))
         p = sorted(py.get((er, wm, f), []))
         ot = sum(a for d, a in p if d <= gd)
         short = max(o - ot, 0.0)
@@ -203,20 +234,34 @@ def main():
     er = load_er(fl['employers'])
     hrs = load_hrs(fl['hours'])
     py = load_pay(fl['payments'])
+    rt = load_rates(fl['rates'])
+    for k in sorted(set(k[:2] for k in py) - set(hrs)):
+        warn('DELQ-W02 payment with no report: %s %s' % k)
     out = []
     for k in sorted(hrs):
         if k[0] not in er:
-            raise SystemExit('DELQ-E02 employer not on file: ' + k[0])
-        r = assess(k, hrs[k][1], py, cfg, hol, asof)
+            warn('DELQ-W01 employer not on file, report skipped: %s %s' % k)
+            continue
+        r = assess(k, hrs[k][1], py, rt, cfg, hol, asof)
         if r:
             out.append(r)
     write_assess(fl['assess'], out, er)
     nn = write_ltr(fl['letters'], out, er, asof)
-    print('DELQ %s  as of %s' % (VER, asof.strftime('%m/%d/%Y')))
-    print('employers %d  reports %d  assessed %d' % (len(er), len(hrs), len(out)))
-    print('letters %d' % nn)
-    print('total assessed %.2f' % sum(r['TOTAL'] for r in out))
+    lg = ['DELQ %s  as of %s' % (VER, asof.strftime('%m/%d/%Y')),
+          'employers read    %8d' % len(er),
+          'reports read      %8d' % len(hrs),
+          'months assessed   %8d' % len(out),
+          'letters written   %8d' % nn]
+    for c in ('UNPAID', 'LD', 'INT', 'TOTAL'):
+        lg.append('%-8s %17.2f' % (c, sum(r[c] for r in out)))
+    lg += WARN
+    rc = 4 if WARN else 0
+    lg.append('return code %d' % rc)
+    with open(fl['log'], 'w') as f:
+        f.write('\n'.join(lg) + '\n')
+    print('\n'.join(lg))
+    return rc
 
 
 if __name__ == '__main__':
-    main()
+    sys.exit(main())

commit a5c72ccff2615664ae66ada87e859af7efaf7ea2 (tag: v2.1)
Author: Samuel Moreno <smoreno@drummstreetbenefits.com>
Date:   2023-07-17 16:05:51 -0700

    v2.1 CR-1677 LD 15 / interest 10 from July 2023 work month, old months stay on old terms

diff --git a/delq.ini b/delq.ini
index db090e2..20dc009 100644
--- a/delq.ini
+++ b/delq.ini
@@ -11,12 +11,18 @@ log = out/delq.log
 due_day = 15
 grace_day = 25
 
-[terms]
+[terms 2019-01]
 ld_pct = 10
 ld_min = 50.00
 int_pct = 7
 ld_exempt = VH
 
+[terms 2023-07]
+ld_pct = 15
+ld_min = 50.00
+int_pct = 10
+ld_exempt = VH
+
 [holidays]
 2019 = 01/01, 01/21, 02/18, 05/27, 07/04, 09/02, 10/14, 11/11, 11/28, 12/25
 2020 = 01/01, 01/20, 02/17, 05/25, 07/04, 09/07, 10/12, 11/11, 11/26, 12/25
diff --git a/delq.py b/delq.py
index 0cfca84..aa15a51 100644
--- a/delq.py
+++ b/delq.py
@@ -13,7 +13,7 @@ import csv
 import sys
 from datetime import date, datetime, timedelta
 
-VER = '2.0'
+VER = '2.1'
 FUNDS = ('HW', 'PN', 'VH', 'AP')
 RL = 120
 WARN = []
@@ -115,6 +115,16 @@ def grace(wm, cfg, hol):
     return d
 
 
+def policy(cfg, wm):
+    s = None
+    for x in sorted(cfg.sections()):
+        if x.startswith('terms ') and x[6:] <= wm:
+            s = x
+    if s is None:
+        die('DELQ-E04 no terms for work month ' + wm)
+    return cfg[s]
+
+
 def assess(k, hrs, py, rt, cfg, hol, asof):
     er, wm = k
     dd = due(wm, cfg.getint('dates', 'due_day'))
@@ -122,9 +132,10 @@ def assess(k, hrs, py, rt, cfg, hol, asof):
     if asof <= gd:
         return None
     # LD is 10% with a $50 floor, interest is 7% a year
-    lp = cfg.getfloat('terms', 'ld_pct') / 100
-    ip = cfg.getfloat('terms', 'int_pct') / 100
-    nold = cfg.get('terms', 'ld_exempt').split(',')
+    t = policy(cfg, wm)
+    lp = t.getfloat('ld_pct') / 100
+    ip = t.getfloat('int_pct') / 100
+    nold = t['ld_exempt'].split(',')
     owed = paid = late = unpd = sh = ldb = intr = 0.0
     for f in FUNDS:
         o = 0.0
@@ -155,7 +166,7 @@ def assess(k, hrs, py, rt, cfg, hol, asof):
         return None
     ld = 0.0
     if rnd(ldb) > 0:
-        ld = max(rnd(ldb * lp), cfg.getfloat('terms', 'ld_min'))
+        ld = max(rnd(ldb * lp), t.getfloat('ld_min'))
     intr = rnd(intr)
     return {'ERNO': er, 'WM': wm, 'DUE': dd, 'GRACE': gd,
             'OWED': owed, 'PAID': paid, 'LATE': late, 'UNPAID': unpd,

commit 971961fc21b15d3e3ebb9dddd5df776fd0405ccf
Author: Samuel Moreno <smoreno@drummstreetbenefits.com>
Date:   2023-12-11 10:02:37 -0800

    delq.ini: 2024 holidays

diff --git a/delq.ini b/delq.ini
index 20dc009..bb0bf2f 100644
--- a/delq.ini
+++ b/delq.ini
@@ -29,3 +29,4 @@ ld_exempt = VH
 2021 = 01/01, 01/18, 02/15, 05/31, 07/05, 09/06, 10/11, 11/11, 11/25, 12/25
 2022 = 01/01, 01/17, 02/21, 05/30, 06/20, 07/04, 09/05, 10/10, 11/11, 11/24, 12/26
 2023 = 01/02, 01/16, 02/20, 05/29, 06/19, 07/04, 09/04, 10/09, 11/11, 11/23, 12/25
+2024 = 01/01, 01/15, 02/19, 05/27, 06/19, 07/04, 09/02, 10/14, 11/11, 11/28, 12/25

commit a7d32723b4328b9b880e6001b4f6de1e082af519 (tag: v2.2)
Author: Samuel Moreno <smoreno@drummstreetbenefits.com>
Date:   2024-02-12 11:37:20 -0800

    v2.2 CR-1719 decimal arithmetic, half-up rounding, interest rounded per fund
    
    Ties to the GL to the penny on the January test files.

diff --git a/delq.py b/delq.py
index aa15a51..4be65c5 100644
--- a/delq.py
+++ b/delq.py
@@ -12,11 +12,13 @@ import configparser
 import csv
 import sys
 from datetime import date, datetime, timedelta
+from decimal import Decimal, ROUND_HALF_UP
 
-VER = '2.1'
+VER = '2.2'
 FUNDS = ('HW', 'PN', 'VH', 'AP')
 RL = 120
 WARN = []
+D0 = Decimal('0.00')
 
 
 def pd(s):
@@ -24,7 +26,7 @@ def pd(s):
 
 
 def rnd(x):
-    return round(x, 2)
+    return x.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
 
 
 def die(msg):
@@ -56,7 +58,7 @@ def load_rates(p):
     with open(p, newline='') as f:
         for r in csv.DictReader(f):
             rt.setdefault((r['FUND'], r['CLASS']), []).append(
-                (r['EFF'], float(r['RATE'])))
+                (r['EFF'], Decimal(r['RATE'])))
     for v in rt.values():
         v.sort()
     return rt
@@ -90,7 +92,7 @@ def load_hrs(p):
                 h[k] = (s, {})
             if s == h[k][0]:
                 d = h[k][1]
-                d[r['CLASS']] = d.get(r['CLASS'], 0.0) + float(r['HOURS'])
+                d[r['CLASS']] = d.get(r['CLASS'], D0) + Decimal(r['HOURS'])
     return h
 
 
@@ -99,7 +101,7 @@ def load_pay(p):
     with open(p, newline='') as f:
         for r in csv.DictReader(f):
             k = (r['ERNO'], r['WM'], r['FUND'])
-            py.setdefault(k, []).append((pd(r['RDATE']), float(r['AMT'])))
+            py.setdefault(k, []).append((pd(r['RDATE']), Decimal(r['AMT'])))
     return py
 
 
@@ -133,19 +135,19 @@ def assess(k, hrs, py, rt, cfg, hol, asof):
         return None
     # LD is 10% with a $50 floor, interest is 7% a year
     t = policy(cfg, wm)
-    lp = t.getfloat('ld_pct') / 100
-    ip = t.getfloat('int_pct') / 100
+    lp = Decimal(t['ld_pct']) / 100
+    ip = Decimal(t['int_pct']) / 100
     nold = t['ld_exempt'].split(',')
-    owed = paid = late = unpd = sh = ldb = intr = 0.0
+    owed = paid = late = unpd = sh = ldb = intr = D0
     for f in FUNDS:
-        o = 0.0
+        o = D0
         for c, h in hrs.items():
             o += rnd(h * rate(rt, f, c, wm))
         p = sorted(py.get((er, wm, f), []))
-        ot = sum(a for d, a in p if d <= gd)
-        short = max(o - ot, 0.0)
+        ot = sum((a for d, a in p if d <= gd), D0)
+        short = max(o - ot, D0)
         bal = short
-        i = 0.0
+        i = D0
         for d, a in p:
             if d <= gd or bal <= 0:
                 continue
@@ -161,13 +163,12 @@ def assess(k, hrs, py, rt, cfg, hol, asof):
         sh += short
         if f not in nold:
             ldb += short
-        intr += i
-    if rnd(sh) == 0:
+        intr += rnd(i)
+    if sh == 0:
         return None
-    ld = 0.0
-    if rnd(ldb) > 0:
-        ld = max(rnd(ldb * lp), t.getfloat('ld_min'))
-    intr = rnd(intr)
+    ld = D0
+    if ldb > 0:
+        ld = max(rnd(ldb * lp), Decimal(t['ld_min']))
     return {'ERNO': er, 'WM': wm, 'DUE': dd, 'GRACE': gd,
             'OWED': owed, 'PAID': paid, 'LATE': late, 'UNPAID': unpd,
             'LDBASE': ldb, 'LD': ld, 'INT': intr, 'TOTAL': unpd + ld + intr,
@@ -194,7 +195,7 @@ def write_assess(p, out, er):
 
 
 def amt(x, n):
-    return str(int(round(x * 100))).zfill(n)
+    return str(int(x * 100)).zfill(n)
 
 
 def txt(s, n):
@@ -206,10 +207,10 @@ def write_ltr(p, out, er, asof):
     for r in out:
         g.setdefault(r['ERNO'], []).append(r)
     rec = []
-    tot = 0.0
+    tot = D0
     for no in sorted(g):
         ms = g[no]
-        od = [r['DUE'] for r in ms if rnd(r['UNPAID']) > 0]
+        od = [r['DUE'] for r in ms if r['UNPAID'] > 0]
         if not od:
             lc = 'D'
         else:

commit 27dc4443c8d3b44c06e4a4049fa08592f5dd6b4e (tag: v2.3)
Author: Samuel Moreno <smoreno@drummstreetbenefits.com>
Date:   2024-08-19 14:18:44 -0700

    v2.3 CR-1783 back out returned checks (TYPE R in payments.csv)

diff --git a/delq.py b/delq.py
index 4be65c5..8edf05a 100644
--- a/delq.py
+++ b/delq.py
@@ -14,7 +14,7 @@ import sys
 from datetime import date, datetime, timedelta
 from decimal import Decimal, ROUND_HALF_UP
 
-VER = '2.2'
+VER = '2.3'
 FUNDS = ('HW', 'PN', 'VH', 'AP')
 RL = 120
 WARN = []
@@ -99,9 +99,21 @@ def load_hrs(p):
 def load_pay(p):
     py = {}
     with open(p, newline='') as f:
-        for r in csv.DictReader(f):
-            k = (r['ERNO'], r['WM'], r['FUND'])
-            py.setdefault(k, []).append((pd(r['RDATE']), Decimal(r['AMT'])))
+        rows = list(csv.DictReader(f))
+    ok = set(r['RCPT'] for r in rows if r['TYPE'] == 'P')
+    bad = set()
+    for r in rows:
+        if r['TYPE'] == 'R':
+            if r['REF'] in ok:
+                bad.add(r['REF'])
+            else:
+                warn('DELQ-W03 returned item %s, receipt %s not in extract'
+                     % (r['RCPT'], r['REF']))
+    for r in rows:
+        if r['TYPE'] != 'P' or r['RCPT'] in bad:
+            continue
+        k = (r['ERNO'], r['WM'], r['FUND'])
+        py.setdefault(k, []).append((pd(r['RDATE']), Decimal(r['AMT'])))
     return py
 
 

commit 54f41fd419bcc89c84cc6fc41d666f846c5eac1b
Author: Benjamin Rios <brios@drummstreetbenefits.com>
Date:   2024-12-09 09:31:05 -0800

    delq.ini: 2025 holidays

diff --git a/delq.ini b/delq.ini
index bb0bf2f..a090858 100644
--- a/delq.ini
+++ b/delq.ini
@@ -30,3 +30,4 @@ ld_exempt = VH
 2022 = 01/01, 01/17, 02/21, 05/30, 06/20, 07/04, 09/05, 10/10, 11/11, 11/24, 12/26
 2023 = 01/02, 01/16, 02/20, 05/29, 06/19, 07/04, 09/04, 10/09, 11/11, 11/23, 12/25
 2024 = 01/01, 01/15, 02/19, 05/27, 06/19, 07/04, 09/02, 10/14, 11/11, 11/28, 12/25
+2025 = 01/01, 01/20, 02/17, 05/26, 06/19, 07/04, 09/01, 10/13, 11/11, 11/27, 12/25

commit 184ae44fe28eaca0f0ce406c0b19e48eb38b7c79 (tag: v2.4)
Author: Benjamin Rios <brios@drummstreetbenefits.com>
Date:   2025-05-12 10:44:12 -0700

    v2.4 CR-1841 hold codes L and P from employer master
    
    No letter for anybody on hold. P also suspends LD. Log now shows letters + held and
    checks them against the assessment total.

diff --git a/delq.py b/delq.py
index 8edf05a..6060c16 100644
--- a/delq.py
+++ b/delq.py
@@ -14,7 +14,7 @@ import sys
 from datetime import date, datetime, timedelta
 from decimal import Decimal, ROUND_HALF_UP
 
-VER = '2.3'
+VER = '2.4'
 FUNDS = ('HW', 'PN', 'VH', 'AP')
 RL = 120
 WARN = []
@@ -78,6 +78,7 @@ def load_er(p):
     er = {}
     with open(p, newline='') as f:
         for r in csv.DictReader(f):
+            r['HOLD'] = r['HOLD'].strip()
             er[r['ERNO']] = r
     return er
 
@@ -139,7 +140,7 @@ def policy(cfg, wm):
     return cfg[s]
 
 
-def assess(k, hrs, py, rt, cfg, hol, asof):
+def assess(k, hold, hrs, py, rt, cfg, hol, asof):
     er, wm = k
     dd = due(wm, cfg.getint('dates', 'due_day'))
     gd = grace(wm, cfg, hol)
@@ -179,16 +180,16 @@ def assess(k, hrs, py, rt, cfg, hol, asof):
     if sh == 0:
         return None
     ld = D0
-    if ldb > 0:
+    if ldb > 0 and hold != 'P':
         ld = max(rnd(ldb * lp), Decimal(t['ld_min']))
     return {'ERNO': er, 'WM': wm, 'DUE': dd, 'GRACE': gd,
             'OWED': owed, 'PAID': paid, 'LATE': late, 'UNPAID': unpd,
             'LDBASE': ldb, 'LD': ld, 'INT': intr, 'TOTAL': unpd + ld + intr,
-            'DAYS': (asof - dd).days}
+            'DAYS': (asof - dd).days, 'HOLD': hold}
 
 
 COLS = ['ERNO', 'NAME', 'WM', 'DUE', 'GRACE', 'OWED', 'PAID', 'LATE',
-        'UNPAID', 'LDBASE', 'LD', 'INT', 'TOTAL', 'DAYS']
+        'UNPAID', 'LDBASE', 'LD', 'INT', 'TOTAL', 'DAYS', 'HOLD']
 MONEY = ('OWED', 'PAID', 'LATE', 'UNPAID', 'LDBASE', 'LD', 'INT',
          'TOTAL')
 
@@ -219,9 +220,12 @@ def write_ltr(p, out, er, asof):
     for r in out:
         g.setdefault(r['ERNO'], []).append(r)
     rec = []
-    tot = D0
+    tot = held = D0
     for no in sorted(g):
         ms = g[no]
+        if er[no]['HOLD']:
+            held += sum(r['TOTAL'] for r in ms)
+            continue
         od = [r['DUE'] for r in ms if r['UNPAID'] > 0]
         if not od:
             lc = 'D'
@@ -242,7 +246,7 @@ def write_ltr(p, out, er, asof):
     with open(p, 'w', newline='') as f:
         for s in rec:
             f.write(s.ljust(RL) + '\n')
-    return nn
+    return nn, tot, held
 
 
 def main():
@@ -266,11 +270,11 @@ def main():
         if k[0] not in er:
             warn('DELQ-W01 employer not on file, report skipped: %s %s' % k)
             continue
-        r = assess(k, hrs[k][1], py, rt, cfg, hol, asof)
+        r = assess(k, er[k[0]]['HOLD'], hrs[k][1], py, rt, cfg, hol, asof)
         if r:
             out.append(r)
     write_assess(fl['assess'], out, er)
-    nn = write_ltr(fl['letters'], out, er, asof)
+    nn, lt, held = write_ltr(fl['letters'], out, er, asof)
     lg = ['DELQ %s  as of %s' % (VER, asof.strftime('%m/%d/%Y')),
           'employers read    %8d' % len(er),
           'reports read      %8d' % len(hrs),
@@ -278,8 +282,13 @@ def main():
           'letters written   %8d' % nn]
     for c in ('UNPAID', 'LD', 'INT', 'TOTAL'):
         lg.append('%-8s %17.2f' % (c, sum(r[c] for r in out)))
+    lg.append('%-8s %17.2f' % ('LETTERS', lt))
+    lg.append('%-8s %17.2f' % ('HELD', held))
     lg += WARN
     rc = 4 if WARN else 0
+    if lt + held != sum(r['TOTAL'] for r in out):
+        lg.append('DELQ-E08 letter file does not balance to assessments')
+        rc = 8
     lg.append('return code %d' % rc)
     with open(fl['log'], 'w') as f:
         f.write('\n'.join(lg) + '\n')

commit e19094097bece1fd383948cc81efca0bf10ab85a (tag: v2.5)
Author: Benjamin Rios <brios@drummstreetbenefits.com>
Date:   2026-01-20 13:09:58 -0800

    v2.5 CR-1906 $5 tolerance, warn when holiday year is missing
    
    2026 holidays were missed in December, added here.

diff --git a/delq.ini b/delq.ini
index a090858..b9d609a 100644
--- a/delq.ini
+++ b/delq.ini
@@ -23,6 +23,9 @@ ld_min = 50.00
 int_pct = 10
 ld_exempt = VH
 
+[limits]
+tolerance = 5.00
+
 [holidays]
 2019 = 01/01, 01/21, 02/18, 05/27, 07/04, 09/02, 10/14, 11/11, 11/28, 12/25
 2020 = 01/01, 01/20, 02/17, 05/25, 07/04, 09/07, 10/12, 11/11, 11/26, 12/25
@@ -31,3 +34,4 @@ ld_exempt = VH
 2023 = 01/02, 01/16, 02/20, 05/29, 06/19, 07/04, 09/04, 10/09, 11/11, 11/23, 12/25
 2024 = 01/01, 01/15, 02/19, 05/27, 06/19, 07/04, 09/02, 10/14, 11/11, 11/28, 12/25
 2025 = 01/01, 01/20, 02/17, 05/26, 06/19, 07/04, 09/01, 10/13, 11/11, 11/27, 12/25
+2026 = 01/01, 01/19, 02/16, 05/25, 06/19, 07/04, 09/07, 10/12, 11/11, 11/26, 12/25
diff --git a/delq.py b/delq.py
index 6060c16..8728273 100644
--- a/delq.py
+++ b/delq.py
@@ -14,7 +14,7 @@ import sys
 from datetime import date, datetime, timedelta
 from decimal import Decimal, ROUND_HALF_UP
 
-VER = '2.4'
+VER = '2.5'
 FUNDS = ('HW', 'PN', 'VH', 'AP')
 RL = 120
 WARN = []
@@ -177,7 +177,7 @@ def assess(k, hold, hrs, py, rt, cfg, hol, asof):
         if f not in nold:
             ldb += short
         intr += rnd(i)
-    if sh == 0:
+    if sh == 0 or sh < Decimal(cfg['limits']['tolerance']):
         return None
     ld = D0
     if ldb > 0 and hold != 'P':
@@ -258,6 +258,8 @@ def main():
     # run on the 26th or later
     asof = pd(a.asof) if a.asof else date.today()
     hol = load_hol(cfg)
+    if str(asof.year) not in cfg['holidays']:
+        warn('DELQ-W04 no holidays in config for %d' % asof.year)
     fl = cfg['files']
     er = load_er(fl['employers'])
     hrs = load_hrs(fl['hours'])

commit 31994983f9572f04609e0b4341c5d750f079e249 (tag: v2.6)
Author: Benjamin Rios <brios@drummstreetbenefits.com>
Date:   2026-09-14 15:56:31 -0700

    v2.6 CR-1958 letter file to Presidio Print & Mail layout
    
    160 bytes, H and D records, account number with mod 10 check digit, CRLF.
    First live file is the 9/30 run.

diff --git a/delq.py b/delq.py
index 8728273..e19afec 100644
--- a/delq.py
+++ b/delq.py
@@ -14,9 +14,10 @@ import sys
 from datetime import date, datetime, timedelta
 from decimal import Decimal, ROUND_HALF_UP
 
-VER = '2.5'
+VER = '2.6'
 FUNDS = ('HW', 'PN', 'VH', 'AP')
-RL = 120
+RL = 160
+PFX = '47'
 WARN = []
 D0 = Decimal('0.00')
 
@@ -215,11 +216,24 @@ def txt(s, n):
     return s.strip().upper()[:n].ljust(n)
 
 
+def ckd(s):
+    t = 0
+    for i, ch in enumerate(reversed(s)):
+        n = int(ch)
+        if i % 2 == 0:
+            n *= 2
+            if n > 9:
+                n -= 9
+        t += n
+    return str((10 - t % 10) % 10)
+
+
 def write_ltr(p, out, er, asof):
     g = {}
     for r in out:
         g.setdefault(r['ERNO'], []).append(r)
-    rec = []

… (the rest is in the original file)
```
