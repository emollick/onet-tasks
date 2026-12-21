# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CR\_log\_export\_20260403.xlsx

[Open the file](inputs/CR_log_export_20260403.xlsx) · Excel workbook, 9 KB

**Sheet: CR log**

| Change requests, hour bank and related systems |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Exported 04/03/2026 by A. Simmons |   |   |   |   |   |   |   |   |   |   |
| CR | Opened | System | Title | Description | Requested by | Assigned to | Status | Promoted | Version | Notes |
| CR-2014-022 | 2014-10-20 | HBELIG | 2015 rates / move rates to table | Amendment 2 rates for January 2015 coverage. Put rates in a table so they can be changed without touching the program. | Patricia Knight | Homer Begay | Implemented | 2014-11-14 | 3.1 |   |
| CR-2015-004 | 2015-02-11 | HBSTMT | Statement address block | Address prints below the window on the new envelopes. | Patricia Knight | Homer Begay | Implemented | 2015-03-02 |   |   |
| CR-2016-009 | 2016-04-25 | HBELIG | Forfeiture 12 months | Amendment 3. Lapsed members keep the bank 12 months instead of 6. | Patricia Knight | Homer Begay | Implemented | 2016-05-20 | 3.2 | First used in the May 2016 run. |
| CR-2016-017 | 2016-07-18 | HBELIG | Longer master record | Add coverage month, disability months used, flags and local. Carry the bank to hundredths. 80 to 96 characters. Disability limit becomes 3 months on the record instead of 26 weeks on the transaction. | Patricia Knight | Homer Begay | Implemented | 2016-09-21 | 3.3 | Conversion run 9/21. hbstmt and hbcobra changed the same night. |
| CR-2017-031 | 2017-09-05 | HBELIG | Reciprocity in dollars | Amendment 4. Other funds will send dollars. Convert at our contribution rate. Members whose hours go to a home fund to be flagged rather than sent as type X. | Patricia Knight | Homer Begay | Implemented | 2017-10-13 | 3.4 |   |
| CR-2017-034 | 2017-11-01 | HBELIG | 2018 rates | Amendment 4 rates, coverage months from January 1, 2018. | Patricia Knight | Homer Begay | Implemented | 2017-11-15 |   | Table only. |
| CR-2018-005 | 2018-03-19 | HBCOBRA | Notice wording | Counsel changed paragraph 3. | Arthur Dubois | Homer Begay | Implemented | 2018-04-06 |   |   |
| CR-2018-012 | 2018-09-17 | HBELIG | Reciprocity hours round to nearest hundredth | Plan 4.09 says nearest hundredth. Program drops the rest. Members are coming up one hundredth short. | Patricia Knight | Homer Begay | Implemented | 2018-10-26 |   | Closed with the October batch. |
| CR-2018-013 | 2018-09-24 | HBSTMT | Show reciprocity fund name | Print the name of the sending fund on the statement. | Patricia Knight | Homer Begay | Implemented | 2018-10-26 |   | Closed with the October batch. |
| CR-2019-008 | 2019-04-15 | HBELIG | Hold hours, employer 4417 | Meridian Sheet Metal (4417) filed Chapter 11. Counsel says do not credit hours until the contributions are in hand. Hours to be released by adjustment if paid. Remove hold when the claim is settled. | Arthur Dubois | Homer Begay | Implemented | 2019-04-18 | 3.5 |   |
| CR-2019-021 | 2019-10-02 | HBENROL | Beneficiary screen | Add second beneficiary. | Patricia Knight | Homer Begay | Implemented | 2019-11-08 |   |   |
| CR-2020-014 | 2020-06-29 | HBEMPL | Terminate employer 4417 | Meridian Sheet Metal. Claim settled 6/18/2020, balance written off by the trustees. Set to terminated. Number goes back in the pool. | Arthur Dubois | Amanda Simmons | Implemented | 2020-07-01 |   | Employer file only. |
| CR-2020-021 | 2020-09-28 | HBELIG | Messages on the operator screen | Operator has to open the log to see whether hbelig ran. Show the messages on the screen too. | Ronald Gutierrez | Homer Begay | Implemented | 2020-10-09 |   | hbelig\_run.sh only. |
| CR-2020-025 | 2020-11-04 | HBELIG | 2021 rates | Amendment 6 rates, coverage months from January 1, 2021. | Patricia Knight | Homer Begay | Implemented | 2020-11-18 |   | Table only. |
| CR-2020-027 | 2020-12-07 | HBELIG | Pre-apprentice class | Amendment 6. Class P. 160 hours to start, no bank. First coverage month March 2021. | Patricia Knight | Homer Begay | Implemented | 2021-02-12 | 4.0 | Tested new P member at 160 hours, OK. |
| CR-2021-012 | 2021-08-30 | HBELIG | Sort exceptions by employer | Would save time calling employers. | Patricia Knight | Homer Begay | Deferred |   |   | Revisit after the pension conversion. |
| CR-2021-016 | 2021-11-08 | PNCALC | Early retirement factors | New table from the actuary. | Samuel Goldberg | Homer Begay | Implemented | 2021-12-10 |   |   |
| CR-2022-003 | 2022-02-15 | HBELIG | Program integrity check | Audit finding 2021-06. Show that the programs run are the programs approved. Print the version on the log and the register. | Charles Dixon | Homer Begay | Implemented | 2022-04-08 | 4.0 | Operations makes the manifest at promotion. |
| CR-2022-008 | 2022-05-23 | ALL HB | Rewrite hour bank system in .NET | Vendor quote attached. | Elizabeth Hansen | Elizabeth Hansen | Withdrawn |   |   | Not funded. |
| CR-2022-019 | 2022-10-17 | HBELIG | Bank maximum after the charge | Amendment 7, coverage months from January 1, 2023. Maximum applies to what is left after the charge. | Patricia Knight | Homer Begay | Implemented | 2022-12-19 | 4.1 | Patricia tested 12/16, members at the maximum now end at 750. Signed off. |
| CR-2022-022 | 2022-12-05 | HBSTMT | Show maximum on statement | Print "at maximum" when the bank is at the plan maximum. | Patricia Knight | Homer Begay | Implemented | 2023-01-13 |   |   |
| CR-2023-004 | 2023-01-23 | HBELIG | Test switch | Run a month without changing the master. | Elizabeth Hansen | Homer Begay | Implemented | 2023-02-10 |   | hbelig\_run.sh only. |
| CR-2023-011 | 2023-07-24 | HBELIG | Self pay limit and rate to table, report headings | Trustees expect to change the self pay limit for 2024. Move it and the rate to hbrules. Spell out the headings on the register. | Patricia Knight | Homer Begay | Implemented | 2023-08-18 | 4.2 | Patricia tested three self pay members and the headings, 8/17. Signed off. |
| CR-2023-015 | 2023-09-11 | HBEMPL | Employer contact e-mail | Add field. | Amanda Simmons | Amanda Simmons | Implemented | 2023-10-06 |   |   |
| CR-2023-018 | 2023-10-30 | HBELIG | 2024 rates | Amendment 8 rates and self pay limit, coverage months from January 1, 2024. | Patricia Knight | Homer Begay | Implemented | 2023-11-10 |   | Table only. |
| CR-2024-006 | 2024-05-20 | HBELIG | Accept late hours up to 12 months | Payroll audits find hours up to a year old. They are being rejected. | Samuel Goldberg | Homer Begay | Implemented | 2024-06-14 | 4.3 |   |
| CR-2024-015 | 2024-08-26 | HBELIG | E-mail the exceptions | Send the exceptions file to the eligibility mailbox after each run. | Patricia Knight | Homer Begay | Implemented | 2024-09-13 | 4.4 |   |
| CR-2024-019 | 2024-11-12 | HBCOBRA | Premium table 2025 | New COBRA rates. | Patricia Knight | Amanda Simmons | Implemented | 2024-12-06 |   |   |
| CR-2025-009 | 2025-04-21 | HBELIG | Check the hours trailer | The March file came over short and nobody noticed until members called. Stop if the count or the hours do not agree. | Patricia Knight | Homer Begay | Implemented | 2025-05-16 | 4.4 |   |
| CR-2025-017 | 2025-07-14 | HBENROL | Local 0157 address change | Update local office address. | Patricia Knight | Amanda Simmons | Implemented | 2025-07-18 |   |   |
| CR-2025-033 | 2025-12-15 | HBEMPL | New employer, Falls Creek Mechanical | Falls Creek Mechanical LLC signed the agreement 12/8/2025. First work month January 2026. Assign number and load rates. | Arthur Dubois | Amanda Simmons | Implemented | 2025-12-18 |   | Assigned 4417, next free number. Employer file only. |
| CR-2026-004 | 2026-03-02 | HBELIG | May 2026 rates | Amendment 9 rates, coverage months from May 1, 2026. | Patricia Knight | Amanda Simmons | Implemented | 2026-03-10 |   | Table only. Ran 202605 with -n on test, log says rule 202605, register says charge 140 max 840. OK. |
| CR-2026-006 | 2026-03-24 | HBSTMT | Statement footer | New phone number. | Patricia Knight | Brandon Fox | Open |   |   |   |
| CR-2026-007 | 2026-03-30 | HBELIG | Comment source and reissue HB-100 | Homer Begay retires 3/27. Comments only, no change to logic. New program document under IT-STD-07. | Elizabeth Hansen |   | Open |   |   |   |

## HB-100\_HBELIG\_spec\_revC\_2013.docx

[Open the file](inputs/HB-100_HBELIG_spec_revC_2013.docx) · Word document, 39 KB

Program specification, revision C, January 14, 2013. Covers version 2.1. Prepared by Homer Begay. Approved: Patricia Knight, Eligibility.

#### 1. Purpose

HBELIG runs once a month for the Indiana Mechanical Trades Health Fund. It adds the hours reported for the work month to each member's hour bank, takes out the hours needed for a month of coverage, and decides who is covered. Coverage is for the second month after the work month. Hours worked in January pay for March.

It replaced the Access database in February 2009.

#### 2. Files

| **File**        | **In/Out** | **Description**                                      |
|-----------------|------------|------------------------------------------------------|
| BANK.MAST       | In         | Hour bank master, 80 characters, member number order |
| HOURS.YYYYMM    | In         | Transactions for the work month, delimited by \|     |
| BANK.NEW        | Out        | Updated master, same layout                          |
| ELIG_YYYYMM.EXT | Out        | Covered members, for the carrier                     |
| ELIG_YYYYMM.RPT | Out        | Hour bank listing                                    |
| ELIG_YYYYMM.EXC | Out        | Exceptions                                           |

##### 2.1 Master record

| **Pos** | **Len** | **Field**                   | **Notes**                                |
|---------|---------|-----------------------------|------------------------------------------|
| 1-7     | 7       | Member number               |                                          |
| 8-27    | 20      | Name                        |                                          |
| 28      | 1       | Class                       | A active, O owner-operator               |
| 29      | 1       | Status                      | N not yet eligible, E eligible, L lapsed |
| 30-34   | 5       | Bank hours                  | one decimal, no point                    |
| 35-64   | 6 x 5   | Hours, last six work months | newest first, one decimal, no point      |
| 65-70   | 6       | Last work month with hours  | YYYYMM                                   |
| 71-72   | 2       | Months lapsed               |                                          |
| 73-80   | 8       | Date of last run            | YYYYMMDD                                 |

The first record is HDR, the last work month posted and the run date. The last record is TRL and a seven digit count of members.

##### 2.2 Transaction record

type \| employer \| member \| work month \| quantity \| rate \| reference

| **Type** | **Meaning**                                  | **Quantity**         |
|----------|----------------------------------------------|----------------------|
| H        | Hours reported by a contributing employer    | Hours                |
| R        | Reciprocity hours received from another fund | Hours                |
| X        | Hours transferred out to the home fund       | Hours                |
| D        | Disability credit                            | Weeks                |
| S        | Self pay                                     | Dollars              |
| A        | Adjustment entered by Eligibility            | Hours, plus or minus |

#### 3. Processing

1.  Read all transactions for the work month. Reject any with a bad type, a work month after the month being run, or a work month more than six months back.

2.  For each member on the master, move the six monthly hour buckets down one and drop the oldest.

3.  Apply the member's transactions. H and R add to the bank and to the bucket for the month worked. R is rounded to the nearest half hour. D adds 30 hours a week, up to the monthly charge, for no more than 26 weeks. D does not go in the buckets.

4.  If the member is not yet eligible, add up the six buckets. At 360 hours or more the member becomes eligible.

5.  If the bank is over the maximum (720), set it to the maximum.

6.  Take the monthly charge (120, or 160 for owner-operators) from the bank. If there is enough, the member is covered for the coverage month.

7.  If the bank is short by 40 hours or less and a self payment has been received for the shortage, the member is covered and the bank goes to zero.

8.  Otherwise the member is lapsed. The hours stay in the bank. A lapsed member is reinstated as soon as the bank covers a month. After six months lapsed the bank is forfeited and the member must qualify again from the beginning.

9.  Write the new master, the extract and the listing.

#### 4. Rates

Charge 120, maximum 720, initial eligibility 360 (480 for owner-operators), contribution rate \$5.85. These are constants in the program.

#### 5. Exceptions

| **Code** | **Message**                         |
|----------|-------------------------------------|
| E01      | Bad type                            |
| E02      | No master for member                |
| E04      | Duplicate                           |
| E05      | Future work month                   |
| E06      | Over 300 hours                      |
| E07      | Work month too old                  |
| E08      | Disability, member not covered      |
| E09      | Disability, over limit              |
| E10      | Adjustment has no reference         |
| E11      | Self pay refund                     |
| E12      | Adjustment, member not yet eligible |

Exceptions are rejected and must be corrected and re-entered the following month.

#### 6. Return codes and restart

| **Code** | **Meaning**                                          |
|----------|------------------------------------------------------|
| 0        | Normal                                               |
| 4        | Normal, there are exceptions                         |
| 8        | Failed. The job stops and the master is not changed. |

To restart after an 8, correct the problem and run the job again. No files need to be restored.

#### 7. Revisions

| **Rev** | **Date**   | **By** | **Change**                                     |
|---------|------------|--------|------------------------------------------------|
| A       | 02/20/2009 | HB     | First issue                                    |
| B       | 06/15/2011 | HB     | Disability credit, reciprocity, self pay (2.0) |
| C       | 01/14/2013 | HB     | Totals page (2.1)                              |

## IMTHF\_Rules\_Article\_IV\_with\_amendments.pdf

[Open the file](inputs/IMTHF_Rules_Article_IV_with_amendments.pdf) · PDF, 9 KB

```
--- page 1 of 5 ---
INDIANA MECHANICAL TRADES HEALTH FUND
Rules and Regulations
Article IV, Eligibility
Restated effective January 1, 2009, with Amendments 1 through 9
Office copy kept by White River Benefit Administrators, Inc., Indianapolis, Indiana, for the Board of
Trustees. This copy has Article IV and the amendments that change it. The other articles are in the full
document.

--- page 2 of 5 ---
Indiana Mechanical Trades Health Fund, Article IV
Page 2
ARTICLE IV. ELIGIBILITY
4.01  Definitions. "Work Month" means the calendar month in which hours are worked. "Coverage
Month" means the second calendar month after the Work Month. "Monthly Charge" means the hours
deducted from a Participant's Hour Bank for one Coverage Month. "Lapsed" means that a Participant
who was once eligible is not covered for a month.
4.02  Credit. A Participant is credited with each hour worked for a Contributing Employer for which
the Employer owes contributions to the Fund, when those contributions are received. The Trustees may
withhold credit for hours reported by an Employer whose contributions have not been received.
4.03  Initial eligibility. An employee becomes eligible for the Coverage Month that follows a Work
Month at the end of which he has been credited with at least 360 hours in the six most recent
consecutive Work Months. An owner-operator needs 480 hours. Hours worked before those six months
do not count toward initial eligibility and are not added to the Hour Bank.
4.04  The Hour Bank. Hours credited to an eligible Participant go into his Hour Bank. For each
Coverage Month the Fund deducts the Monthly Charge of 120 hours. The Monthly Charge for an
owner-operator is 160 hours.
4.05  Maximum. The Hour Bank may not exceed 720 hours. The maximum is applied before the
Monthly Charge is deducted.
4.06  Lapse and reinstatement. If the Hour Bank is less than the Monthly Charge the Participant is
Lapsed for that Coverage Month and the hours stay in the Hour Bank. He is reinstated for the first
Coverage Month for which the Hour Bank holds the Monthly Charge.
4.07  Forfeiture. A Participant who is Lapsed for six consecutive Coverage Months forfeits his Hour
Bank and must again meet Section 4.03.
4.08  Late reports. Hours reported after the Work Month are credited in the month they are received.
They do not give coverage for a month that has passed. The Administrator may set a limit on how late
hours may be reported.
4.09  Reciprocity. Hours received from another fund under a reciprocal agreement are credited as if
worked for a Contributing Employer. Hours of a Participant whose home fund is another fund are sent
to that fund and are not credited here.
4.10  Contribution rate. The contribution rate is $5.85 an hour.

--- page 3 of 5 ---
Indiana Mechanical Trades Health Fund, Article IV
Page 3
AMENDMENT 1
Adopted April 19, 2011. Effective for Coverage Months beginning on and after August 1, 2011.
4.11  Disability credit. A Participant who is eligible and who is unable to work because of disability is
credited with 30 hours for each week of disability, but not more in a month than the Monthly Charge,
for no more than 26 weeks. These hours do not count toward Section 4.03.
4.12  Self-payment. An eligible Participant whose Hour Bank is short of the Monthly Charge by 40
hours or less may pay for the shortage at the self-payment rate of $6.25 an hour. He is then covered for
that month and his Hour Bank is zero. A payment that is not needed, or is more than the shortage, is
refunded. A Lapsed Participant may not self-pay.
AMENDMENT 2
Adopted September 16, 2014. Effective for Coverage Months beginning on and after January 1, 2015.
The contribution rate in Section 4.10 is $6.40. The self-payment rate in Section 4.12 is $6.90.
AMENDMENT 3
Adopted April 12, 2016. Effective for Coverage Months beginning on and after June 1, 2016.
In Section 4.07, "six" is replaced with "twelve". In Section 4.11, "26 weeks" is replaced with "three
months, counted as months in which the credit is given". The count starts over when the Participant
returns to work. The change to Section 4.11 is effective when the Administrator's records can carry the
count.
AMENDMENT 4
Adopted August 15, 2017. Effective for Coverage Months beginning on and after January 1, 2018,
except Section 4.09, which is effective on October 1, 2017.
Item
Section
New value
Monthly Charge
4.04
125 hours
Maximum
4.05
750 hours
Initial eligibility
4.03
375 hours
Contribution rate
4.10
$7.10
Self-payment rate
4.12
$7.65
Section 4.09 is changed by adding: "Reciprocal contributions are received in dollars. The dollars are
divided by this Fund's contribution rate and the result is rounded to the nearest one hundredth of an
hour."

--- page 4 of 5 ---
Indiana Mechanical Trades Health Fund, Article IV
Page 4
AMENDMENT 5
Adopted April 21, 2020, by telephone meeting.
Because of the public health emergency the Monthly Charge is waived for the Coverage Months of
May 2020 through October 2020. Participants who were eligible or Lapsed are covered for those
months. Hours worked are credited as usual.
AMENDMENT 6
Adopted October 20, 2020. Effective for Coverage Months beginning on and after January 1, 2021,
except Section 4.13, which is effective for Coverage Months beginning on and after March 1, 2021.
The contribution rate in Section 4.10 is $7.65. The self-payment rate in Section 4.12 is $8.25.
4.13  Pre-apprentices. A pre-apprentice becomes eligible with 160 hours in place of the hours in
Section 4.03. The Monthly Charge is the same as for other Participants. A pre-apprentice does not
accumulate an Hour Bank. Hours left after the Monthly Charge is deducted are not carried to a later
month.
AMENDMENT 7
Adopted September 20, 2022. Effective for Coverage Months beginning on and after January 1, 2023.
The second sentence of Section 4.05 is replaced with: "The maximum is applied to the hours that
remain after the Monthly Charge is deducted."
The Trustees intend that a Participant at the maximum hold six full months of coverage after the charge
for the current month.
AMENDMENT 8
Adopted September 19, 2023. Effective for Coverage Months beginning on and after January 1, 2024.
Item
Section
New value
Monthly Charge
4.04
130 hours
Maximum
4.05
780 hours
Initial eligibility
4.03
390 hours
Contribution rate
4.10
$8.57
Self-payment, most hours short
4.12
50 hours
Self-payment rate
4.12
$9.10

--- page 5 of 5 ---
Indiana Mechanical Trades Health Fund, Article IV
Page 5
AMENDMENT 9
Adopted February 17, 2026. Effective for Coverage Months beginning on and after May 1, 2026.
Item
Section
New value
Monthly Charge
4.04
140 hours
Maximum
4.05
840 hours
Initial eligibility
4.03
420 hours
Contribution rate
4.10
$9.35
Self-payment rate
4.12
$10.05
Owner-operators and pre-apprentices: no change to the hours stated for them.
Filed by Arthur Dubois, Fund Manager, February 20, 2026.
```

## IT-STD-07\_program\_documentation.docx

[Open the file](inputs/IT-STD-07_program_documentation.docx) · Word document, 38 KB

Effective March 1, 2022. Owner: Elizabeth Hansen, Applications. Reviewed by Charles Dixon, Internal Audit, January 2025.

#### 1. Scope

Every production program and job script maintained by Applications. The reader to write for is a programmer who is new to the program and may be new to the language, working alone, possibly at night.

#### 2. Comments in the source

2.1 A header block is the first thing in each source file, after the interpreter line. It gives the program name, what it is for, files in and out, switches, return codes, the number of the program document, and notes on revisions.

2.2 Each subroutine has a short block above it: what it does, what it is passed, what it returns, and any shared variables or files it changes.

2.3 Comment the reason, the rule or the unit. Do not restate the statement. A business rule cites its source, such as the plan section or the CR.

2.4 Every fixed value, status, code and flag is explained where it is used or in one place the reader is sent to.

2.5 A comment that does not match the code is worse than none. Correct it or take it out.

2.6 No passwords, and no information about an identifiable person, in source or in documents.

2.7 Lines are no longer than 100 characters.

2.8 A revision that changes comments only leaves every executable statement as it was and does not change the version number. Note it in the header with its CR.

#### 3. The program document

One document for each program, with its job script. It describes the program as it runs in production on the date of the document. Sections:

| **Section**                          | **Contents**                                                                                                          |
|--------------------------------------|-----------------------------------------------------------------------------------------------------------------------|
| 1 Overview                           | What it does, when, for whom, what feeds it and what uses its output                                                  |
| 2 Files and records                  | Every file. Record layouts with position, length, format and units                                                    |
| 3 Processing                         | The rules in the order the program applies them, with the subroutine names                                            |
| 4 Tables and fixed values            | Each table, column by column, and who changes it and how. Values held in the code                                     |
| 5 Exceptions, messages, return codes | Each one, what causes it, what the program does with the record, what to do about it                                  |
| 6 Running and recovery               | Normal run, test run, failure, rerun                                                                                  |
| 7 Revision history                   | Each change to program, script or table: date, revision, version, CR, what changed, and whether it is still in effect |
| 8 Known problems and open items      | Anything a maintainer should know before changing or running the program                                              |

Worked examples may be included where they help. Member numbers may be used in examples in the program document. Names and other details may not.

#### 4. Release

Any change to a file in a production bin directory is promoted by Operations on form ITF-12, approved by the Applications manager and Internal Audit. Programmers do not copy to production themselves.

#### 5. Filing

The document number stays with the program for life. Reissue with the next revision letter. HB series numbers are assigned by Applications.

## RE\_hbelig\_questions\_before\_you\_go.eml

[Open the file](inputs/RE_hbelig_questions_before_you_go.eml) · email, 3 KB

```
From: Homer Begay <hbegay@whiteriverba.com>
To: Brandon Fox <bfox@whiteriverba.com>
Cc: Elizabeth Hansen <ehansen@whiteriverba.com>
Date: Thu, 26 Mar 2026 16:48:22 -0400
Subject: RE: RE: hbelig questions before you go

Brandon,

Answers below yours. Tomorrow is my last day, I'll be at my desk until
about 2 but I have no access after that.

> 1. Where does the hours file come from and what does it look like?

The remittance system drops it in data as hours.YYYYMM on the 20th. Pipes
between fields, last line is a T line with the count and the hours. It
comes off a Windows box so there is a CR on the end of every line. Types
are H hours, R reciprocity, D disability, S self pay, A adjustment. Employer
numbers 9000 and up are not employers, they are the other funds that send
us reciprocity.

> 2. Who else uses bank.mast?

hbstmt (member statements) and hbcobra both read it. They want 96
characters a line, so don't change the record without changing them too.
New members get added to it by hbenrol, hbelig never adds anybody.

> 3. What do the flags mean?

It's hex. 1 is disability this month, the program sets that one. 8 is hours
go home to another fund, enrollment sets that one. 2 and 4 were for
something I never built.

> 4. How is the bank maximum supposed to work? I read the plan twice.

Max is taken after the charge, not before. That was Amendment 7. I put it
in myself in December of 2022 and Patricia tested it.

> 5. What do I do if it blows up?

If it comes back 8 or more the job stops and the old master stays where it
is. Fix whatever it was and run it again. If it says the month is already
posted and you really do need to run it, use -f.

> 6. What happens with the carrier file?

They pick it up from xmit at 6 in the morning. It is a full file, not
changes. Anybody who is not on it gets termed for that month, so make sure
it's there.

> 7. Reciprocity dollars - is it just divided by our rate?

Yes, dollars over the contribution rate from the table, rounded to a
hundredth.

> 8. Do I need to do anything for the May rates?

No. Amanda put the new row in hbrules already and it was promoted on the
10th. The program finds the right row by itself.

> 9. There is a line in there about employer 4417?

Old bankruptcy, Meridian Sheet Metal. They have been gone for years. It
doesn't do anything now, leave it be.

The old spec HB-100 is on the share. It's from before we had svn but the
general idea has not changed.

Good luck with it. It has been a good program.

Homer


-----Original Message-----
From: Brandon Fox
Sent: Thursday, March 26, 2026 2:21 PM
To: Homer Begay
Cc: Elizabeth Hansen
Subject: RE: hbelig questions before you go

Thanks Homer. I wrote them down so you can just answer under each one. I
have done Python and SQL but no Perl, so assume I know nothing.

Brandon
```

## hb\_202602.zip

[Open the file](inputs/hb_202602.zip) · ZIP archive, 18 KB

```
hb_202602/README.txt  (483 bytes)
hb_202602/before/bank.mast  (23,668 bytes)
hb_202602/before/hours.202602  (7,989 bytes)
hb_202602/after/elig_202602.exc  (993 bytes)
hb_202602/after/elig_202602.ext  (7,323 bytes)
hb_202602/after/elig_202602.rpt  (20,570 bytes)
hb_202602/after/hbelig_202602.log  (211 bytes)
hb_202602/after/bank.mast  (23,668 bytes)
```

## hbelig.manifest

[Open the file](inputs/hbelig.manifest) · MANIFEST file, 1 KB

```
994a0e0742a7aefcc43ab2ece1def5d6  hbelig.pl
861bfad71ac65b3082302571fea3c345  hbelig_run.sh
47cf6fe5a0699dee0093d2b787ae8710  hbrules.tbl
```

## hbelig.pl

[Open the file](inputs/hbelig.pl) · PL file, 11 KB

```
#!/usr/bin/perl
# hbelig.pl - hour bank eligibility, monthly
# VERSION 4.4
#
#  1.0  02/09 hb  orig, replaces the Access thing
#  2.0  06/11 hb  disab credit, self pay
#  2.1  10/12 hb  totals page
#  3.0  03/14 hb  into svn
#  3.1  11/14 hb  CR-2014-022 rates out to hbrules.tbl
#  3.2  05/16 hb  CR-2016-009 forfeiture
#  3.3  09/16 hb  CR-2016-017 bigger record
#  3.4  10/17 hb  CR-2017-031 recip in dollars
#  3.5  04/19 hb  CR-2019-008 hold 4417
#  3.5  04/20 hb  waiver per Arthur
#  4.0  02/21 hb  CR-2020-027 class P, class table at the bottom
#  4.2  08/23 hb  CR-2023-011 self pay limits to table, rpt headings
#  4.3  06/24 hb  CR-2024-006 late hours
#  4.4  05/25 hb  CR-2025-009 trailer check

use strict;
use Getopt::Std;

use vars qw(%o %n %q %w %tx %dup %ov %lt @rul $r $wm $cm $lo $rd $ln $pg);

my %et = (
    E01 => 'BAD TYPE',
    E02 => 'NO MASTER FOR MEMBER',
    E03 => 'RECIP FUND NUMBER ON HOURS RECORD',
    E04 => 'DUPLICATE',
    E05 => 'FUTURE WORK MONTH',
    E06 => 'OVER 300 HOURS',
    E07 => 'WORK MONTH TOO OLD',
    E08 => 'DISABILITY - NOT COVERED',
    E09 => 'DISABILITY - LIMIT',
    E10 => 'ADJUSTMENT HAS NO REFERENCE',
    E11 => 'SELF PAY REFUND',
    E12 => 'ADJUSTMENT - NOT YET ELIGIBLE',
);

# 80 byte record
my $tpl = 'A7 A20 A1 A1 A7 A5 A5 A5 A5 A5 A5 A6 A6 A2 A2 A2 A8 A4';
my @fn  = qw(id nm cl st bk h1 h2 h3 h4 h5 h6 lw ct dm fl lm ud lc);

getopts('m:b:h:r:o:x:p:e:d:v:f', \%o);
for (qw(m b h r o x p e)) {
    bail(8, "missing -$_") unless defined $o{$_};
}
$wm = $o{m};
bail(8, "bad month $wm") unless $wm =~ /^20\d\d(0[1-9]|1[0-2])$/;
$cm = am($wm, 2);
$lo = am($wm, -12);     # take late hours up to 6 months back
$rd = $o{d} || do {
    my @t = localtime;
    sprintf '%04d%02d%02d', $t[5] + 1900, $t[4] + 1, $t[3];
};

open E, ">$o{e}" or bail(8, "$o{e}: $!");
ldrul();
ldcls();
$r = rul($wm);          # rates for the coverage month
ldhrs();

open B, "<$o{b}" or bail(8, "$o{b}: $!");
my $l = <B>;
bail(8, "no header on master") unless $l =~ /^HDR(\d{6})(\d{8})/;
my $hd = $1;
unless ($o{f}) {
    bail(8, "$wm already posted") if $hd ge $wm;
    bail(8, "master is at $hd, cannot post $wm") if am($hd, 1) ne $wm;
}

open O, ">$o{o}" or bail(8, "$o{o}: $!");
open X, ">$o{x}" or bail(8, "$o{x}: $!");
open P, ">$o{p}" or bail(8, "$o{p}: $!");
printf O "%-96s\n", "HDR$wm$rd";
print X "H$cm$rd\n";
hdg();

my $pid = '';
my $eof = 0;
while ($l = <B>) {
    chomp $l;
    if ($l =~ /^TRL(\d{7})/) {
        bail(8, "master count $1 read $n{mr}") if $1 != $n{mr};
        $eof = 1;
        last;
    }
    $n{mr}++;
    my %m;
    @m{@fn} = unpack $tpl, $l;
    bail(8, "master sequence at $m{id}") if $m{id} le $pid;
    $pid = $m{id};

    $m{bk} /= 100;
    $m{h} = [ 0, map { $_ / 10 } @m{qw(h1 h2 h3 h4 h5)} ];
    my ($b0, $s0) = ($m{bk}, $m{st});

    %w = (cr => 0, sp => 0, su => 0, ro => 0, ds => 0, ff => 0);
    for my $t (@{ delete $tx{ $m{id} } || [] }) {
        no strict 'refs';
        &{"tx_$t->[0]"}(\%m, $t);
    }

    my ($chg, $cap, $ini) = lim($m{cl});
    $chg = 0 if $cm ge '202005' && $cm le '202010';     # TEMP - take out after Oct

    if ($m{st} eq 'N') {
        $m{bk} = 0;
        $m{bk} += $_ for @{ $m{h} };
        $m{st} = 'E' if $m{bk} >= $ini;
    }
    else {
        $m{bk} += $w{cr};
    }
    $m{bk} = 0    if $m{bk} < 0;
    $m{bk} = $cap if $m{bk} > $cap;

    my $how = '';
    if ($m{st} ne 'N') {
        my $sh = $chg - $m{bk};
        if ($sh <= 0) {
            $m{bk} -= $chg;
            $how = $w{ds} ? 'D' : 'B';
        }
        # self pay ok if 40 hrs or less short
        elsif ($m{st} eq 'E' && $w{sp} && $sh <= $r->{spm}
               && $w{sp} + .005 >= $sh * $r->{spr}) {
            $w{su} = $sh * $r->{spr};
            $m{bk} = 0;
            $how = 'S';
        }

        if ($how) {
            $m{st} = 'E';
            $m{lm} = 0;
            $m{ct} = $cm;
            printf X "D%-7s%-20s%-1s%-4s%6s%1s\n",
                @m{qw(id nm cl lc)}, $cm, $how;
            $n{cv}++;
            $n{"cv$how"}++;
        }
        else {
            $m{st} = 'L';
            $m{lm}++;
            # lose the bank after 6 months not covered
            if ($m{lm} >= 12) {
                $w{ff} = $m{bk};
                $m{bk} = 0;
                $m{h}  = [ (0) x 6 ];
                $m{st} = 'N';
                $m{lm} = 0;
                $n{ff}++;
                $q{ff} += $w{ff};
            }
        }
    }

    if ($w{sp} - $w{su} > .005) {
        exc('E11', [ 'S', '', $m{id}, $wm, sprintf('%.2f', $w{sp} - $w{su}) ]);
    }
    $m{dm} = 0 if !$w{ds} && $m{h}[0] > 0;
    $m{fl} = sprintf '%02X', (hex($m{fl}) & ~1) | ($w{ds} ? 1 : 0);
    $m{ud} = $rd;

    @m{qw(h1 h2 h3 h4 h5 h6)} = map { sprintf '%05.0f', $_ * 10 } @{ $m{h} };
    printf O "%-7s%-20s%-1s%-1s%07.0f%s%s%s%s%s%s%6s%6s%02d%2s%02d%8s%-4s\n",
        @m{qw(id nm cl st)}, $m{bk} * 100,
        @m{qw(h1 h2 h3 h4 h5 h6 lw ct dm fl lm ud lc)};

    dtl(\%m, $b0, $s0, $chg, $how);
    $n{"st$m{st}"}++;
    $q{b0} += $b0;
    $q{b1} += $m{bk};
    $lt{ $m{lc} }[0]++;
    $lt{ $m{lc} }[1]++ if $how;
    $lt{ $m{lc} }[2] += $w{cr};
    $lt{ $m{lc} }[3] += $m{bk};
    $q{ro} += $w{ro};
}
bail(8, "no trailer on master") unless $eof;

for my $id (sort keys %tx) {
    exc('E02', $_) for @{ $tx{$id} };
}

printf O "%-96s\n", sprintf('TRL%07d', $n{mr});
printf X "T%07d\n", $n{cv};
tots();
close $_ for (*O, *X, *P, *E);
printf "HBELIG %s work %s cover %s rule %s\n", $o{v} || '', $wm, $cm, $r->{eff};
printf "  trans read %d  skipped %d  exceptions %d\n",
    map { $_ || 0 } @n{qw(rd sk ex)};
printf "  members %d  covered %d  lapsed %d  not yet %d\n",
    map { $_ || 0 } @n{qw(mr cv stL stN)};
exit($n{ex} ? 4 : 0);

# ---------------------------------------------------------------- load

sub ldrul {
    open R, "<$o{r}" or bail(8, "$o{r}: $!");
    while (<R>) {
        chomp;
        next if /^#/ || !/\S/;
        my @f = split /\|/;
        bail(8, "rules line $.: $_") unless @f == 7;
        my %h;
        @h{qw(eff chg cap ini rat spm spr)} = @f;
        push @rul, \%h;
    }
    close R;
    @rul = sort { $b->{eff} cmp $a->{eff} } @rul;
}

sub rul {
    my $k = shift;
    for (@rul) {
        return $_ if $_->{eff} le $k;
    }
    bail(8, "no rule for $k");
}

sub ldcls {
    while (<DATA>) {
        chomp;
        bail(8, "class table: $_") unless /^[A-Z]\|/;
        my ($c, @v) = split /\|/;
        $ov{$c} = \@v;
    }
}

# class limits. pre-appr (P) have no bank, see table
sub lim {
    my $v = $ov{ $_[0] } || [];
    return ($v->[0] || $r->{chg}, $v->[1] || $r->{cap}, $v->[2] || $r->{ini});
}

sub ldhrs {
    my ($tc, $tq);
    open H, "<$o{h}" or bail(8, "$o{h}: $!");
    while (<H>) {
        s/[\r\n]+$//;
        my @f = split /\|/, $_, -1;
        if ($f[0] eq 'T') {
            ($tc, $tq) = @f[1, 2];
            last;
        }
        $n{rd}++;
        $q{rd} += $f[4] if $f[0] eq 'H';
        if ($f[0] !~ /^[HRDSA]$/) { exc('E01', \@f); next }
        if ($f[1] == 4417) { $n{sk}++; next }           # delinquent, hold
        if ($f[0] eq 'H' && $f[1] >= 9000) { exc('E03', \@f); next }
        if ($f[3] gt $wm) { exc('E05', \@f); next }
        if ($f[3] lt $lo) { exc('E07', \@f); next }
        exc('E04', \@f) if $dup{ join '|', @f[0 .. 3] }++;
        push @{ $tx{ $f[2] } }, [@f];
    }
    close H;
    bail(8, "no trailer on hours") unless defined $tc;
    bail(8, "hours trailer $tc/$tq read $n{rd}/$q{rd}")
        if $tc != $n{rd} || abs($tq - $q{rd}) > .005;
}

# ---------------------------------------------------------------- trans

sub tx_H {
    my ($m, $t) = @_;
    my $h = $t->[4];
    if ($h > 300) { exc('E06', $t); return }
    if (hex($m->{fl}) & 8) { $w{ro} += $h; return }
    $w{cr} += $h;
    my $i = md($wm, $t->[3]);
    $m->{h}[$i] += $h if $i < 6;
    $m->{lw} = $t->[3] if $t->[3] gt $m->{lw};
}

# recip money in, convert to our hours, nearest 1/100
sub tx_R {
    my ($m, $t) = @_;
    my $h = int($t->[4] / $r->{rat} * 100) / 100;
    $w{cr} += $h;
    my $i = md($wm, $t->[3]);
    $m->{h}[$i] += $h if $i < 6;
    $m->{lw} = $t->[3] if $t->[3] gt $m->{lw};
}

# 30 hrs/wk, 26 wks max
# 8/18 mbr 1002218 ssn 987-65-4324 out w/ back surgery, dm was wrong, fixed by hand
sub tx_D {
    my ($m, $t) = @_;
    if ($m->{st} ne 'E') { exc('E08', $t); return }
    if ($m->{dm} >= 3)   { exc('E09', $t); return }
    my $h = 30 * $t->[4];
    $h = $r->{chg} if $h > $r->{chg};
    $w{cr} += $h;
    $w{ds} = 1;
    $m->{dm}++;
}

sub tx_S {
    my ($m, $t) = @_;
    $w{sp} += $t->[4];
}

sub tx_A {
    my ($m, $t) = @_;
    if ($m->{st} eq 'N') { exc('E12', $t); return }
    exc('E10', $t) unless $t->[6] =~ /\S/;
    $w{cr} += $t->[4];
}

sub tx_X {
    my ($m, $t) = @_;
    $w{ro} += $t->[4];
    $m->{bk} = 0;
}

# ---------------------------------------------------------------- dates

sub am {
    my ($y, $m) = $_[0] =~ /(....)(..)/;
    my $t = $y * 12 + $m - 1 + $_[1];
    sprintf '%04d%02d', int($t / 12), $t % 12 + 1;
}

sub md {
    my ($a, $b) = @_;
    (substr($a, 0, 4) - substr($b, 0, 4)) * 12 + substr($a, 4) - substr($b, 4);
}

sub hlf {
    my $x = shift;
    int($x * 2 + .5) / 2;
}

# ---------------------------------------------------------------- print

sub hdg {
    $pg++;
    $ln = 0;
    print P "\f" if $pg > 1;
    my $c = sprintf '%3d', $r->{chg};
    my $x = sprintf '%3d', $r->{cap};
    my $v = sprintf '%-5s', $o{v} || '';
    my $p = sprintf '%3d', $pg;
    print P <<"EOT";
HBELIG $v       INDIANA MECHANICAL TRADES HEALTH FUND          RUN $rd  PAGE $p
                HOUR BANK ELIGIBILITY REGISTER
WORK MONTH $wm   COVERAGE MONTH $cm   CHARGE $c   MAX $x

MEMBER  LOCL CL  ST   BANK IN   CREDIT   CHARGE  BANK OUT  COV THRU  BY  NOTE
------- ---- --  ---  -------  -------  -------  --------  --------  --  ----
EOT
}

sub dtl {
    my ($m, $b0, $s0, $chg, $how) = @_;
    hdg() if $ln >= 50;
    my $nt = $w{ff}               ? sprintf('FORFEIT %.2f', $w{ff})
           : $w{ro}               ? sprintf('RECIP OUT %.2f', $w{ro})
           : $how eq 'S'          ? sprintf('SELF PAY %.2f', $w{su})
           : $s0 eq 'N' && $how   ? 'NEW'
           : $s0 eq 'L' && $how   ? 'REINSTATED'
           : $s0 eq 'E' && !$how  ? sprintf('SHORT %.2f', $chg - $m->{bk})
           :                        '';
    printf P "%-7s %-4s %-2s  %1s>%1s  %7.2f  %7.2f  %7.2f  %8.2f  %-8s  %-2s  %s\n",
        @{$m}{qw(id lc cl)}, $s0, $m->{st}, $b0, $w{cr},
        $how && $how ne 'S' ? $chg : 0, $m->{bk}, $m->{ct}, $how, $nt;
    $ln++;
}

sub tots {
    print P "\nLOCAL   MEMBERS  COVERED      CREDIT    BANK OUT\n";
    for my $k (sort keys %lt) {
        printf P "%-6s  %7d  %7d  %10.2f  %10.2f\n", $k,
            map { $_ || 0 } @{ $lt{$k} }[0 .. 3];
    }
    printf P "\nBANK IN %.2f   BANK OUT %.2f   FORFEITED %.2f   RECIP OUT %.2f = \$%.2f\n",
        $q{b0}, $q{b1}, $q{ff} || 0, $q{ro} || 0, ($q{ro} || 0) * $r->{rat};
    printf P "COVERED %d   BANK %d   DISAB %d   SELF PAY %d\n",
        map { $_ || 0 } @n{qw(cv cvB cvD cvS)};
}

sub exc {
    my ($c, $t) = @_;
    $n{ex}++;
    printf E "%s %-34s %s\n", $c, $et{$c},
        join '|', map { defined $_ ? $_ : '' } @{$t}[0 .. 6];
}

sub bail {
    my ($rc, $s) = @_;
    print "HBELIG ABORT RC=$rc $s\n";
    exit $rc;
}

__DATA__
O|160||480
P||0|160
```

## hbelig\_run.sh

[Open the file](inputs/hbelig_run.sh) · shell script, 2 KB

```
#!/bin/bash
# hbelig_run.sh - run hbelig for one work month
#
#   hbelig_run.sh -m YYYYMM [-f] [-n]
#
#     -m  work month to post (coverage is two months later)
#     -f  force, skip the already-posted and next-month checks
#     -n  no promote, leave everything in $HB_HOME/out
#
#   Scheduled 19:00 on the 22nd, or the next business day.
#   Log is $HB_HOME/log/hbelig_YYYYMM.log

usage() { sed -n '4,11p' "$0" | cut -c3-; exit 2; }

H=${HB_HOME:-/apps/hb}
MON= FORCE= NOPROM=
while getopts "m:fnh" c; do
    case $c in
        m) MON=$OPTARG ;;
        f) FORCE=-f ;;
        n) NOPROM=1 ;;
        *) usage ;;
    esac
done
[ -z "$MON" ] && usage

PGM=$H/bin/hbelig.pl
BANK=$H/data/bank.mast
HRS=$H/data/hours.$MON
RUL=$H/bin/hbrules.tbl
OUT=$H/out
LOG=$H/log/hbelig_$MON.log
DT=${HB_DATE:-$(date +%Y%m%d)}
VER=$(grep -m1 '^# VERSION' $PGM | awk '{print $3}')

mkdir -p $OUT $H/log $H/xmit
echo "== hbelig_run $MON $FORCE ver $VER $DT" >> $LOG

# audit - programs must match what was promoted
cd $H/bin || exit 12
if ! md5sum -c --quiet hbelig.manifest >> $LOG 2>&1; then
    echo "HBELIG manifest check failed, see $LOG"
    exit 12
fi

if [ ! -f $HRS ]; then
    echo "no hours file $HRS" | tee -a $LOG
    exit 8
fi

rm -f $OUT/bank.new $OUT/elig_$MON.*

perl $PGM -m $MON $FORCE -v $VER -d $DT \
     -b $BANK -h $HRS -r $RUL \
     -o $OUT/bank.new -x $OUT/elig_$MON.ext \
     -p $OUT/elig_$MON.rpt -e $OUT/elig_$MON.exc 2>&1 | tee -a $LOG
rc=$?

# 0 ok, 4 exceptions, 8 and up stop here, nothing promoted
if [ $rc -ge 8 ]; then
    echo "HBELIG FAILED rc=$rc - master not changed" | tee -a $LOG
    exit $rc
fi
[ -n "$NOPROM" ] && exit $rc

# new master in, keep the old one
mv -f $BANK $BANK.bak
mv -f $OUT/bank.new $BANK

# carrier pickup is 06:00
cp $OUT/elig_$MON.ext $H/xmit/
echo "== hbelig_run $MON done rc=$rc" >> $LOG
exit $rc
```

## hbrules.tbl

[Open the file](inputs/hbrules.tbl) · TBL file, 1 KB

```
# hbrules.tbl - hour bank rates, read by hbelig
# EFF    = first month (YYYYMM) the row applies
# CHARGE = hours per month of coverage     MAX   = bank maximum
# INIT   = hours for initial eligibility   RATE  = contribution rate $/hr
# SPMAX  = most hours short for self pay   SPRATE= self pay $/hr
# newest row can go anywhere, program sorts
#EFF|CHARGE|MAX|INIT|RATE|SPMAX|SPRATE
200811|120|720|360|5.85|40|6.25
201411|120|720|360|6.40|40|6.90
201711|125|750|375|7.10|40|7.65
202011|125|750|375|7.65|40|8.25
202311|130|780|390|8.57|50|9.10
202605|140|840|420|9.35|50|10.05
```

## svn\_log\_hbelig.txt

[Open the file](inputs/svn_log_hbelig.txt) · text, 34 KB

```
------------------------------------------------------------------------
r297 | asimmons | 2026-03-09 14:22:51 -0400 (Mon, 09 Mar 2026) | 1 line

CR-2026-004 May 2026 rates per Amendment 9

Index: trunk/hbelig/hbrules.tbl
===================================================================
--- trunk/hbelig/hbrules.tbl	(revision 296)
+++ trunk/hbelig/hbrules.tbl	(revision 297)
@@ -10,3 +10,4 @@
 201711|125|750|375|7.10|40|7.65
 202011|125|750|375|7.65|40|8.25
 202311|130|780|390|8.57|50|9.10
+202605|140|840|420|9.35|50|10.05

------------------------------------------------------------------------
r284 | hbegay | 2025-05-14 10:05:37 -0400 (Wed, 14 May 2025) | 1 line

CR-2025-009 v4.4 check hours trailer count and hours before posting

Index: trunk/hbelig/hbelig.pl
===================================================================
--- trunk/hbelig/hbelig.pl	(revision 283)
+++ trunk/hbelig/hbelig.pl	(revision 284)
@@ -1,6 +1,6 @@
 #!/usr/bin/perl
 # hbelig.pl - hour bank eligibility, monthly
-# VERSION 4.3
+# VERSION 4.4
 #
 #  1.0  02/09 hb  orig, replaces the Access thing
 #  2.0  06/11 hb  disab credit, self pay
@@ -15,6 +15,7 @@
 #  4.0  02/21 hb  CR-2020-027 class P, class table at the bottom
 #  4.2  08/23 hb  CR-2023-011 self pay limits to table, rpt headings
 #  4.3  06/24 hb  CR-2024-006 late hours
+#  4.4  05/25 hb  CR-2025-009 trailer check
 
 use strict;
 use Getopt::Std;
@@ -234,12 +235,17 @@
 }
 
 sub ldhrs {
+    my ($tc, $tq);
     open H, "<$o{h}" or bail(8, "$o{h}: $!");
     while (<H>) {
         s/[\r\n]+$//;
         my @f = split /\|/, $_, -1;
-        last if $f[0] eq 'T';
+        if ($f[0] eq 'T') {
+            ($tc, $tq) = @f[1, 2];
+            last;
+        }
         $n{rd}++;
+        $q{rd} += $f[4] if $f[0] eq 'H';
         if ($f[0] !~ /^[HRDSA]$/) { exc('E01', \@f); next }
         if ($f[1] == 4417) { $n{sk}++; next }           # delinquent, hold
         if ($f[0] eq 'H' && $f[1] >= 9000) { exc('E03', \@f); next }
@@ -249,6 +255,9 @@
         push @{ $tx{ $f[2] } }, [@f];
     }
     close H;
+    bail(8, "no trailer on hours") unless defined $tc;
+    bail(8, "hours trailer $tc/$tq read $n{rd}/$q{rd}")
+        if $tc != $n{rd} || abs($tq - $q{rd}) > .005;
 }
 
 # ---------------------------------------------------------------- trans

------------------------------------------------------------------------
r271 | hbegay | 2024-09-23 08:41:09 -0400 (Mon, 23 Sep 2024) | 1 line

back out r270, mail relay will not take it from this box

Index: trunk/hbelig/hbelig.pl
===================================================================
--- trunk/hbelig/hbelig.pl	(revision 270)
+++ trunk/hbelig/hbelig.pl	(revision 271)
@@ -1,6 +1,6 @@
 #!/usr/bin/perl
 # hbelig.pl - hour bank eligibility, monthly
-# VERSION 4.4
+# VERSION 4.3
 #
 #  1.0  02/09 hb  orig, replaces the Access thing
 #  2.0  06/11 hb  disab credit, self pay
@@ -15,7 +15,6 @@
 #  4.0  02/21 hb  CR-2020-027 class P, class table at the bottom
 #  4.2  08/23 hb  CR-2023-011 self pay limits to table, rpt headings
 #  4.3  06/24 hb  CR-2024-006 late hours
-#  4.4  09/24 hb  CR-2024-015 exceptions by e-mail
 
 use strict;
 use Getopt::Std;

Index: trunk/hbelig/hbelig_run.sh
===================================================================
--- trunk/hbelig/hbelig_run.sh	(revision 270)
+++ trunk/hbelig/hbelig_run.sh	(revision 271)
@@ -63,9 +63,6 @@
 fi
 [ -n "$NOPROM" ] && exit $rc
 
-# send exceptions to eligibility
-mail -s "hbelig exceptions $MON" eligibility@whiteriverba.com < $OUT/elig_$MON.exc
-
 # new master in, keep the old one
 mv -f $BANK $BANK.bak
 mv -f $OUT/bank.new $BANK

------------------------------------------------------------------------
r270 | hbegay | 2024-09-11 16:17:44 -0400 (Wed, 11 Sep 2024) | 1 line

CR-2024-015 v4.4 e-mail the exceptions

Index: trunk/hbelig/hbelig.pl
===================================================================
--- trunk/hbelig/hbelig.pl	(revision 269)
+++ trunk/hbelig/hbelig.pl	(revision 270)
@@ -1,6 +1,6 @@
 #!/usr/bin/perl
 # hbelig.pl - hour bank eligibility, monthly
-# VERSION 4.3
+# VERSION 4.4
 #
 #  1.0  02/09 hb  orig, replaces the Access thing
 #  2.0  06/11 hb  disab credit, self pay
@@ -15,6 +15,7 @@
 #  4.0  02/21 hb  CR-2020-027 class P, class table at the bottom
 #  4.2  08/23 hb  CR-2023-011 self pay limits to table, rpt headings
 #  4.3  06/24 hb  CR-2024-006 late hours
+#  4.4  09/24 hb  CR-2024-015 exceptions by e-mail
 
 use strict;
 use Getopt::Std;

Index: trunk/hbelig/hbelig_run.sh
===================================================================
--- trunk/hbelig/hbelig_run.sh	(revision 269)
+++ trunk/hbelig/hbelig_run.sh	(revision 270)
@@ -63,6 +63,9 @@
 fi
 [ -n "$NOPROM" ] && exit $rc
 
+# send exceptions to eligibility
+mail -s "hbelig exceptions $MON" eligibility@whiteriverba.com < $OUT/elig_$MON.exc
+
 # new master in, keep the old one
 mv -f $BANK $BANK.bak
 mv -f $OUT/bank.new $BANK

------------------------------------------------------------------------
r263 | hbegay | 2024-06-12 11:30:02 -0400 (Wed, 12 Jun 2024) | 1 line

CR-2024-006 v4.3 late hours, audits go back a year

Index: trunk/hbelig/hbelig.pl
===================================================================
--- trunk/hbelig/hbelig.pl	(revision 262)
+++ trunk/hbelig/hbelig.pl	(revision 263)
@@ -1,6 +1,6 @@
 #!/usr/bin/perl
 # hbelig.pl - hour bank eligibility, monthly
-# VERSION 4.2
+# VERSION 4.3
 #
 #  1.0  02/09 hb  orig, replaces the Access thing
 #  2.0  06/11 hb  disab credit, self pay
@@ -14,6 +14,7 @@
 #  3.5  04/20 hb  waiver per Arthur
 #  4.0  02/21 hb  CR-2020-027 class P, class table at the bottom
 #  4.2  08/23 hb  CR-2023-011 self pay limits to table, rpt headings
+#  4.3  06/24 hb  CR-2024-006 late hours
 
 use strict;
 use Getopt::Std;
@@ -46,7 +47,7 @@
 $wm = $o{m};
 bail(8, "bad month $wm") unless $wm =~ /^20\d\d(0[1-9]|1[0-2])$/;
 $cm = am($wm, 2);
-$lo = am($wm, -6);      # take late hours up to 6 months back
+$lo = am($wm, -12);     # take late hours up to 6 months back
 $rd = $o{d} || do {
     my @t = localtime;
     sprintf '%04d%02d%02d', $t[5] + 1900, $t[4] + 1, $t[3];

------------------------------------------------------------------------
r255 | hbegay | 2023-11-08 09:12:26 -0500 (Wed, 08 Nov 2023) | 1 line

CR-2023-018 2024 rates

Index: trunk/hbelig/hbrules.tbl
===================================================================
--- trunk/hbelig/hbrules.tbl	(revision 254)
+++ trunk/hbelig/hbrules.tbl	(revision 255)
@@ -9,3 +9,4 @@
 201411|120|720|360|6.40|40|6.90
 201711|125|750|375|7.10|40|7.65
 202011|125|750|375|7.65|40|8.25
+202311|130|780|390|8.57|50|9.10

------------------------------------------------------------------------
r251 | hbegay | 2023-08-16 17:48:13 -0400 (Wed, 16 Aug 2023) | 1 line

CR-2023-011 v4.2 self pay limit and rate moved to hbrules, new rpt headings. copied up from my dev dir

Index: trunk/hbelig/hbelig.pl
===================================================================
--- trunk/hbelig/hbelig.pl	(revision 250)
+++ trunk/hbelig/hbelig.pl	(revision 251)
@@ -1,6 +1,6 @@
 #!/usr/bin/perl
 # hbelig.pl - hour bank eligibility, monthly
-# VERSION 4.1
+# VERSION 4.2
 #
 #  1.0  02/09 hb  orig, replaces the Access thing
 #  2.0  06/11 hb  disab credit, self pay
@@ -13,7 +13,7 @@
 #  3.5  04/19 hb  CR-2019-008 hold 4417
 #  3.5  04/20 hb  waiver per Arthur
 #  4.0  02/21 hb  CR-2020-027 class P, class table at the bottom
-#  4.1  12/22 hb  CR-2022-019 max after charge, Amend 7
+#  4.2  08/23 hb  CR-2023-011 self pay limits to table, rpt headings
 
 use strict;
 use Getopt::Std;
@@ -111,6 +111,7 @@
         $m{bk} += $w{cr};
     }
     $m{bk} = 0    if $m{bk} < 0;
+    $m{bk} = $cap if $m{bk} > $cap;
 
     my $how = '';
     if ($m{st} ne 'N') {
@@ -120,9 +121,9 @@
             $how = $w{ds} ? 'D' : 'B';
         }
         # self pay ok if 40 hrs or less short
-        elsif ($m{st} eq 'E' && $w{sp} && $sh <= 40
-               && $w{sp} + .005 >= $sh * 8.25) {
-            $w{su} = $sh * 8.25;
+        elsif ($m{st} eq 'E' && $w{sp} && $sh <= $r->{spm}
+               && $w{sp} + .005 >= $sh * $r->{spr}) {
+            $w{su} = $sh * $r->{spr};
             $m{bk} = 0;
             $how = 'S';
         }
@@ -152,9 +153,6 @@
         }
     }
 
-    # max on what is left after the charge, Amend 7
-    $m{bk} = $cap if $m{bk} > $cap;
-
     if ($w{sp} - $w{su} > .005) {
         exc('E11', [ 'S', '', $m{id}, $wm, sprintf('%.2f', $w{sp} - $w{su}) ]);
     }
@@ -202,9 +200,9 @@
         chomp;
         next if /^#/ || !/\S/;
         my @f = split /\|/;
-        bail(8, "rules line $.: $_") unless @f == 5;
+        bail(8, "rules line $.: $_") unless @f == 7;
         my %h;
-        @h{qw(eff chg cap ini rat)} = @f;
+        @h{qw(eff chg cap ini rat spm spr)} = @f;
         push @rul, \%h;
     }
     close R;
@@ -336,8 +334,8 @@
     my $p = sprintf '%3d', $pg;
     print P <<"EOT";
 HBELIG $v       INDIANA MECHANICAL TRADES HEALTH FUND          RUN $rd  PAGE $p
-                HOUR BANK LISTING
-WORK $wm   COVER $cm   CHG $c   MAX $x
+                HOUR BANK ELIGIBILITY REGISTER
+WORK MONTH $wm   COVERAGE MONTH $cm   CHARGE $c   MAX $x
 
 MEMBER  LOCL CL  ST   BANK IN   CREDIT   CHARGE  BANK OUT  COV THRU  BY  NOTE
 ------- ---- --  ---  -------  -------  -------  --------  --------  --  ----

Index: trunk/hbelig/hbrules.tbl
===================================================================
--- trunk/hbelig/hbrules.tbl	(revision 250)
+++ trunk/hbelig/hbrules.tbl	(revision 251)
@@ -2,9 +2,10 @@
 # EFF    = first month (YYYYMM) the row applies
 # CHARGE = hours per month of coverage     MAX   = bank maximum
 # INIT   = hours for initial eligibility   RATE  = contribution rate $/hr
+# SPMAX  = most hours short for self pay   SPRATE= self pay $/hr
 # newest row can go anywhere, program sorts
-#EFF|CHARGE|MAX|INIT|RATE
-200811|120|720|360|5.85
-201411|120|720|360|6.40
-201711|125|750|375|7.10
-202011|125|750|375|7.65
+#EFF|CHARGE|MAX|INIT|RATE|SPMAX|SPRATE
+200811|120|720|360|5.85|40|6.25
+201411|120|720|360|6.40|40|6.90
+201711|125|750|375|7.10|40|7.65
+202011|125|750|375|7.65|40|8.25

------------------------------------------------------------------------
r243 | hbegay | 2023-02-08 13:55:20 -0500 (Wed, 08 Feb 2023) | 1 line

CR-2023-004 -n switch and HB_DATE so a month can be run for test

Index: trunk/hbelig/hbelig_run.sh
===================================================================
--- trunk/hbelig/hbelig_run.sh	(revision 242)
+++ trunk/hbelig/hbelig_run.sh	(revision 243)
@@ -1,22 +1,24 @@
 #!/bin/bash
 # hbelig_run.sh - run hbelig for one work month
 #
-#   hbelig_run.sh -m YYYYMM [-f]
+#   hbelig_run.sh -m YYYYMM [-f] [-n]
 #
 #     -m  work month to post (coverage is two months later)
 #     -f  force, skip the already-posted and next-month checks
+#     -n  no promote, leave everything in $HB_HOME/out
 #
 #   Scheduled 19:00 on the 22nd, or the next business day.
 #   Log is $HB_HOME/log/hbelig_YYYYMM.log
 
-usage() { sed -n '4,10p' "$0" | cut -c3-; exit 2; }
+usage() { sed -n '4,11p' "$0" | cut -c3-; exit 2; }
 
 H=${HB_HOME:-/apps/hb}
-MON= FORCE=
-while getopts "m:fh" c; do
+MON= FORCE= NOPROM=
+while getopts "m:fnh" c; do
     case $c in
         m) MON=$OPTARG ;;
         f) FORCE=-f ;;
+        n) NOPROM=1 ;;
         *) usage ;;
     esac
 done
@@ -28,7 +30,7 @@
 RUL=$H/bin/hbrules.tbl
 OUT=$H/out
 LOG=$H/log/hbelig_$MON.log
-DT=$(date +%Y%m%d)
+DT=${HB_DATE:-$(date +%Y%m%d)}
 VER=$(grep -m1 '^# VERSION' $PGM | awk '{print $3}')
 
 mkdir -p $OUT $H/log $H/xmit
@@ -59,6 +61,7 @@
     echo "HBELIG FAILED rc=$rc - master not changed" | tee -a $LOG
     exit $rc
 fi
+[ -n "$NOPROM" ] && exit $rc
 
 # new master in, keep the old one
 mv -f $BANK $BANK.bak

------------------------------------------------------------------------
r236 | hbegay | 2022-12-14 15:26:40 -0500 (Wed, 14 Dec 2022) | 1 line

CR-2022-019 v4.1 bank max taken after the charge, Amendment 7

Index: trunk/hbelig/hbelig.pl
===================================================================
--- trunk/hbelig/hbelig.pl	(revision 235)
+++ trunk/hbelig/hbelig.pl	(revision 236)
@@ -1,6 +1,6 @@
 #!/usr/bin/perl
 # hbelig.pl - hour bank eligibility, monthly
-# VERSION 4.0
+# VERSION 4.1
 #
 #  1.0  02/09 hb  orig, replaces the Access thing
 #  2.0  06/11 hb  disab credit, self pay
@@ -13,6 +13,7 @@
 #  3.5  04/19 hb  CR-2019-008 hold 4417
 #  3.5  04/20 hb  waiver per Arthur
 #  4.0  02/21 hb  CR-2020-027 class P, class table at the bottom
+#  4.1  12/22 hb  CR-2022-019 max after charge, Amend 7
 
 use strict;
 use Getopt::Std;
@@ -110,7 +111,6 @@
         $m{bk} += $w{cr};
     }
     $m{bk} = 0    if $m{bk} < 0;
-    $m{bk} = $cap if $m{bk} > $cap;
 
     my $how = '';
     if ($m{st} ne 'N') {
@@ -152,6 +152,9 @@
         }
     }
 
+    # max on what is left after the charge, Amend 7
+    $m{bk} = $cap if $m{bk} > $cap;
+
     if ($w{sp} - $w{su} > .005) {
         exc('E11', [ 'S', '', $m{id}, $wm, sprintf('%.2f', $w{sp} - $w{su}) ]);
     }

------------------------------------------------------------------------
r229 | hbegay | 2022-04-06 10:44:18 -0400 (Wed, 06 Apr 2022) | 1 line

CR-2022-003 audit, check md5 of programs before run, stamp version on log and rpt

Index: trunk/hbelig/hbelig.pl
===================================================================
--- trunk/hbelig/hbelig.pl	(revision 228)
+++ trunk/hbelig/hbelig.pl	(revision 229)
@@ -38,7 +38,7 @@
 my $tpl = 'A7 A20 A1 A1 A7 A5 A5 A5 A5 A5 A5 A6 A6 A2 A2 A2 A8 A4';
 my @fn  = qw(id nm cl st bk h1 h2 h3 h4 h5 h6 lw ct dm fl lm ud lc);
 
-getopts('m:b:h:r:o:x:p:e:d:f', \%o);
+getopts('m:b:h:r:o:x:p:e:d:v:f', \%o);
 for (qw(m b h r o x p e)) {
     bail(8, "missing -$_") unless defined $o{$_};
 }
@@ -184,7 +184,7 @@
 printf X "T%07d\n", $n{cv};
 tots();
 close $_ for (*O, *X, *P, *E);
-printf "HBELIG work %s cover %s rule %s\n", $wm, $cm, $r->{eff};
+printf "HBELIG %s work %s cover %s rule %s\n", $o{v} || '', $wm, $cm, $r->{eff};
 printf "  trans read %d  skipped %d  exceptions %d\n",
     map { $_ || 0 } @n{qw(rd sk ex)};
 printf "  members %d  covered %d  lapsed %d  not yet %d\n",
@@ -329,9 +329,10 @@
     print P "\f" if $pg > 1;
     my $c = sprintf '%3d', $r->{chg};
     my $x = sprintf '%3d', $r->{cap};
+    my $v = sprintf '%-5s', $o{v} || '';
     my $p = sprintf '%3d', $pg;
     print P <<"EOT";
-HBELIG             INDIANA MECHANICAL TRADES HEALTH FUND          RUN $rd  PAGE $p
+HBELIG $v       INDIANA MECHANICAL TRADES HEALTH FUND          RUN $rd  PAGE $p
                 HOUR BANK LISTING
 WORK $wm   COVER $cm   CHG $c   MAX $x
 

Index: trunk/hbelig/hbelig_run.sh
===================================================================
--- trunk/hbelig/hbelig_run.sh	(revision 228)
+++ trunk/hbelig/hbelig_run.sh	(revision 229)
@@ -29,9 +29,17 @@
 OUT=$H/out
 LOG=$H/log/hbelig_$MON.log
 DT=$(date +%Y%m%d)
+VER=$(grep -m1 '^# VERSION' $PGM | awk '{print $3}')
 
 mkdir -p $OUT $H/log $H/xmit
-echo "== hbelig_run $MON $FORCE $DT" >> $LOG
+echo "== hbelig_run $MON $FORCE ver $VER $DT" >> $LOG
+
+# audit - programs must match what was promoted
+cd $H/bin || exit 12
+if ! md5sum -c --quiet hbelig.manifest >> $LOG 2>&1; then
+    echo "HBELIG manifest check failed, see $LOG"
+    exit 12
+fi
 
 if [ ! -f $HRS ]; then
     echo "no hours file $HRS" | tee -a $LOG
@@ -40,7 +48,7 @@
 
 rm -f $OUT/bank.new $OUT/elig_$MON.*
 
-perl $PGM -m $MON $FORCE -d $DT \
+perl $PGM -m $MON $FORCE -v $VER -d $DT \
      -b $BANK -h $HRS -r $RUL \
      -o $OUT/bank.new -x $OUT/elig_$MON.ext \
      -p $OUT/elig_$MON.rpt -e $OUT/elig_$MON.exc 2>&1 | tee -a $LOG

------------------------------------------------------------------------
r215 | hbegay | 2021-02-10 16:02:55 -0500 (Wed, 10 Feb 2021) | 1 line

CR-2020-027 v4.0 pre-apprentice class P, class limits table in __DATA__

Index: trunk/hbelig/hbelig.pl
===================================================================
--- trunk/hbelig/hbelig.pl	(revision 214)
+++ trunk/hbelig/hbelig.pl	(revision 215)
@@ -1,6 +1,6 @@
 #!/usr/bin/perl
 # hbelig.pl - hour bank eligibility, monthly
-# VERSION 3.5
+# VERSION 4.0
 #
 #  1.0  02/09 hb  orig, replaces the Access thing
 #  2.0  06/11 hb  disab credit, self pay
@@ -12,11 +12,12 @@
 #  3.4  10/17 hb  CR-2017-031 recip in dollars
 #  3.5  04/19 hb  CR-2019-008 hold 4417
 #  3.5  04/20 hb  waiver per Arthur
+#  4.0  02/21 hb  CR-2020-027 class P, class table at the bottom
 
 use strict;
 use Getopt::Std;
 
-use vars qw(%o %n %q %w %tx %dup %lt @rul $r $wm $cm $lo $rd $ln $pg);
+use vars qw(%o %n %q %w %tx %dup %ov %lt @rul $r $wm $cm $lo $rd $ln $pg);
 
 my %et = (
     E01 => 'BAD TYPE',
@@ -52,6 +53,7 @@
 
 open E, ">$o{e}" or bail(8, "$o{e}: $!");
 ldrul();
+ldcls();
 $r = rul($wm);          # rates for the coverage month
 ldhrs();
 
@@ -96,8 +98,7 @@
         &{"tx_$t->[0]"}(\%m, $t);
     }
 
-    my ($chg, $cap, $ini) = @{$r}{qw(chg cap ini)};
-    if ($m{cl} eq 'O') { $chg = 160; $ini = 480 }
+    my ($chg, $cap, $ini) = lim($m{cl});
     $chg = 0 if $cm ge '202005' && $cm le '202010';     # TEMP - take out after Oct
 
     if ($m{st} eq 'N') {
@@ -215,6 +216,21 @@
     bail(8, "no rule for $k");
 }
 
+sub ldcls {
+    while (<DATA>) {
+        chomp;
+        bail(8, "class table: $_") unless /^[A-Z]\|/;
+        my ($c, @v) = split /\|/;
+        $ov{$c} = \@v;
+    }
+}
+
+# class limits. pre-appr (P) have no bank, see table
+sub lim {
+    my $v = $ov{ $_[0] } || [];
+    return ($v->[0] || $r->{chg}, $v->[1] || $r->{cap}, $v->[2] || $r->{ini});
+}
+
 sub ldhrs {
     open H, "<$o{h}" or bail(8, "$o{h}: $!");
     while (<H>) {
@@ -364,3 +380,7 @@
     print "HBELIG ABORT RC=$rc $s\n";
     exit $rc;
 }
+
+__DATA__
+O|160||480
+P||0|160

------------------------------------------------------------------------
r207 | hbegay | 2020-11-16 11:20:31 -0500 (Mon, 16 Nov 2020) | 1 line

CR-2020-025 2021 rates

Index: trunk/hbelig/hbrules.tbl
===================================================================
--- trunk/hbelig/hbrules.tbl	(revision 206)
+++ trunk/hbelig/hbrules.tbl	(revision 207)
@@ -7,3 +7,4 @@
 200811|120|720|360|5.85
 201411|120|720|360|6.40
 201711|125|750|375|7.10
+202011|125|750|375|7.65

------------------------------------------------------------------------
r205 | hbegay | 2020-10-07 14:09:12 -0400 (Wed, 07 Oct 2020) | 1 line

CR-2020-021 show messages on the ops screen as well as the log

Index: trunk/hbelig/hbelig_run.sh
===================================================================
--- trunk/hbelig/hbelig_run.sh	(revision 204)
+++ trunk/hbelig/hbelig_run.sh	(revision 205)
@@ -34,7 +34,7 @@
 echo "== hbelig_run $MON $FORCE $DT" >> $LOG
 
 if [ ! -f $HRS ]; then
-    echo "no hours file $HRS" >> $LOG
+    echo "no hours file $HRS" | tee -a $LOG
     exit 8
 fi
 
@@ -43,12 +43,12 @@
 perl $PGM -m $MON $FORCE -d $DT \
      -b $BANK -h $HRS -r $RUL \
      -o $OUT/bank.new -x $OUT/elig_$MON.ext \
-     -p $OUT/elig_$MON.rpt -e $OUT/elig_$MON.exc >> $LOG 2>&1
+     -p $OUT/elig_$MON.rpt -e $OUT/elig_$MON.exc 2>&1 | tee -a $LOG
 rc=$?
 
 # 0 ok, 4 exceptions, 8 and up stop here, nothing promoted
 if [ $rc -ge 8 ]; then
-    echo "HBELIG FAILED rc=$rc - master not changed" >> $LOG
+    echo "HBELIG FAILED rc=$rc - master not changed" | tee -a $LOG
     exit $rc
 fi
 

------------------------------------------------------------------------
r197 | hbegay | 2020-04-22 15:37:48 -0400 (Wed, 22 Apr 2020) | 1 line

waiver, per Arthur, for tonight

Index: trunk/hbelig/hbelig.pl
===================================================================
--- trunk/hbelig/hbelig.pl	(revision 196)
+++ trunk/hbelig/hbelig.pl	(revision 197)
@@ -11,6 +11,7 @@
 #  3.3  09/16 hb  CR-2016-017 bigger record
 #  3.4  10/17 hb  CR-2017-031 recip in dollars
 #  3.5  04/19 hb  CR-2019-008 hold 4417
+#  3.5  04/20 hb  waiver per Arthur
 
 use strict;
 use Getopt::Std;
@@ -97,6 +98,7 @@
 

… (the rest is in the original file)
```
