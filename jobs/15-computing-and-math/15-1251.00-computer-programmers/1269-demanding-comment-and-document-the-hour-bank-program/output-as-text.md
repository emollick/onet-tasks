# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Cover\_note\_CR-2026-007.docx

[Open the file](output/Cover_note_CR-2026-007.docx) · Word document, 39 KB

**To:** Elizabeth Hansen, Applications Manager **Date:** April 10, 2026

**Subject:** CR-2026-007, hbelig comments and HB-100 revision D

The commented files and HB-100 revision D are ready. The commented files are safe to promote. **But the April 22 run will be wrong unless the May rates row is corrected first,** and six members have lost April coverage they should have. None of this is fixed in what I am sending, because CR-2026-007 is comments only. Numbers in brackets are HB-100 sections.

| **Decide or act**                                                                                                                                                                                                                                                                                                                                                                                                                                   | **Who**                                                | **By**                               |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------|--------------------------------------|
| **1. May rates start two months late (8.1).** The new row says 202605, but the table goes by work month, so it should be 202603. As it is, May and June coverage will be run at the old 130 hours and old dollar rates. Please approve a CR for the one-row change.                                                                                                                                                                                 | Amanda Simmons, Patricia Knight to test, Charles Dixon | Promoted before Apr 22               |
| **2. New manifest (8.13).** Even comment changes fail the integrity check, and the job then stops with code 12. Operations must remake the manifest when the files go in. Promote the comments and the rates row together.                                                                                                                                                                                                                          | Ronald Gutierrez                                       | Same promotion                       |
| **3. A failed run is not stopped (8.2).** Since October 2020 the job carries on after a failure, replaces the master with a bad one or none, and can send the carrier a partial file. On April 22, run with -n first and check it. Approve a CR for the one-line fix.                                                                                                                                                                               | Ronald Gutierrez, Brandon Fox                          | Check by hand Apr 22; fix soon after |
| **4. Falls Creek hours are dropped (8.3).** Its number, 4417, is still on hold from the old Meridian bankruptcy. In February 931.50 hours for seven members were dropped. 1001247, 1001480, 1002241, 1002674 and 1002897 lost April coverage; 1003283 and 1001946 are short hours. January was very likely dropped too. Decide on restoring coverage, and approve a CR to remove the hold. If that misses April 22, enter the hours as adjustments. | Patricia Knight, Arthur Dubois, carrier, Brandon Fox   | Coverage now; hours by Apr 22        |
| **5. Member 1003386 should be covered for April (8.4).** The program cut 130.00 reciprocity hours to 129.99. CR-2018-012 was closed without the fix. Restore coverage, correct the record, and approve a CR.                                                                                                                                                                                                                                        | Patricia Knight, carrier, Brandon Fox                  | Coverage now                         |
| **6. Two plan rules are not being followed (8.5, 8.6).** The August 2023 release undid Amendment 7, so members at the maximum lose hours: about 1,950 for 59 members in February alone. Pre-apprentices have carried hours over since 2021, against Amendment 6; 10 of the 18 covered in February relied on them. The Fund must decide about past months. Fix both together, or every pre-apprentice loses coverage.                                | Arthur Dubois, trustees and counsel, Patricia Knight   | Start now                            |
| **7. Social Security number in the source (8.11).** A comment held one member's number, SSN and a medical note. I removed it. It is still in production until promotion, in Subversion, and in the log in the folder. Please limit who gets that log.                                                                                                                                                                                               | Charles Dixon, your privacy officer                    | Now                                  |
| **8. CR log and production disagree (7.3).** CR-2018-012, CR-2022-019 and CR-2024-015 say implemented but are not in effect. The 2020 charge waiver and the 2024 back-out had no CR.                                                                                                                                                                                                                                                                | Charles Dixon                                          | Audit                                |

**The other two members.** 1002951 was correctly covered by self payment and is due a \$13.20 refund. 1004467 was correctly covered as newly eligible. All three examples are in Appendix A.

**For Charles.** The program compiles to the same code as production, and the February run gives identical files. Three code lines (51, 60 and 250) had a wrong comment at the end. I corrected the comment, so a plain compare will show them. The code on them is unchanged.

**For Brandon.** Five answers in Homer's e-mail (4, 5, 7, 8 and 9) do not match production. HB-100 8.14 has the right ones.

**Not checked.** I had only the February run, so I cannot say how many members were affected in other months. The sign-off lines on HB-100 are blank for you to fill in.

## HB-100\_HBELIG\_revD.docx

[Open the file](output/HB-100_HBELIG_revD.docx) · Word document, 166 KB

Program document, revision D, April 10, 2026. Replaces revision C of January 14, 2013. Written to IT-STD-07 under CR-2026-007.

It covers the program hbelig.pl version 4.4, the job script hbelig_run.sh and the rates table hbrules.tbl as they run in production on this date. It describes what they do, including where that differs from the plan. Section 8 lists every difference found. **Read 8.1 to 8.4 before the next run.**

|                          | **Name** | **Date** |
|--------------------------|----------|----------|
| Prepared by              |          |          |
| Reviewed, Internal Audit |          |          |
| Approved, Applications   |          |          |

**Contents**

| **Section**                          | **What you will find**                                                            |
|--------------------------------------|-----------------------------------------------------------------------------------|
| 1 Overview                           | What it does, when, and what it is connected to                                   |
| 2 Files and records                  | Every file; record layouts by position                                            |
| 3 Processing                         | The rules in the order they are applied, and how they compare with the plan       |
| 4 Tables and fixed values            | The rates table, the class table, numbers held in the code, status and flag codes |
| 5 Exceptions, messages, return codes | What each one means and what to do                                                |
| 6 Running and recovery               | Normal run, test run, failed run, running a month again                           |
| 7 Revision history                   | Every change since the 2014 import and whether it is still in effect              |
| 8 Known problems and open items      | What to know before running or changing it                                        |
| Appendix A Worked examples           | Members 1002951, 1003386 and 1004467, February 2026                               |

#### 1. Overview

HBELIG runs once a month for the Indiana Mechanical Trades Health Fund. Each member has an hour bank. The program adds the hours reported for one work month to the bank, takes out the hours that pay for one month of coverage, and decides who is covered. The rules come from Article IV of the plan and its Amendments 1 to 9.

Coverage is for the second month after the work month. Hours worked in February are posted on or about March 22 and give coverage for April.

| **Item**            | **Detail**                                                                                                                |
|---------------------|---------------------------------------------------------------------------------------------------------------------------|
| When                | 19:00 on the 22nd, or the next business day. The hours file arrives on the 20th.                                          |
| Run by              | Operations, with hbelig_run.sh                                                                                            |
| Used by             | Eligibility (register and exceptions) and the insurance carrier (list of covered members)                                 |
| Fed by              | The remittance system (hours file), hbenrol (adds members to the master and sets the home fund flag), and the rates table |
| Master also read by | hbstmt (member statements) and hbcobra                                                                                    |
| Size                | 242 members and 247 transactions in the February 2026 run                                                                 |
| Language            | Perl and bash. No database.                                                                                               |

(picture: Data flow: hours file, master and rates table go into HBELIG; new master, carrier extract, register and exceptions come out)

Files in and out of one run. Dashed boxes are outside HBELIG.

#### 2. Files and records

Paths are under \$HB_HOME, which is /apps/hb in production. YYYYMM is the work month.

| **File**              | **In/out** | **What it is**                                                                                                                                     |
|-----------------------|------------|----------------------------------------------------------------------------------------------------------------------------------------------------|
| data/bank.mast        | In and out | Hour bank master. One record of 96 characters for each member, in member number order, with a header and a trailer (2.1).                          |
| data/bank.mast.bak    | Out        | The master as it was before the run. One copy only, replaced on every run.                                                                         |
| data/hours.YYYYMM     | In         | Transactions for the month (2.2)                                                                                                                   |
| bin/hbrules.tbl       | In         | Rates table (4.1)                                                                                                                                  |
| bin/hbelig.manifest   | In         | MD5 sums of hbelig.pl, hbelig_run.sh and hbrules.tbl, made by Operations at each promotion                                                         |
| out/bank.new          | Out        | New master, same layout. The script moves it to data/bank.mast.                                                                                    |
| out/elig_YYYYMM.ext   | Out        | Covered members (2.3). Copied to xmit/, where the carrier collects it at 06:00. It is a full file: the carrier terminates anyone who is not on it. |
| out/elig_YYYYMM.rpt   | Out        | Register, one line for each member, 50 to a page, then totals (2.5)                                                                                |
| out/elig_YYYYMM.exc   | Out        | Exceptions (2.4 and section 5)                                                                                                                     |
| log/hbelig_YYYYMM.log | Out        | Log. Each run of the month is added to the end.                                                                                                    |

##### 2.1 Master record, bank.mast

Fixed length, 96 characters and a line feed. No decimal points are stored. hbstmt and hbcobra read this record and hbenrol adds to it, so the layout cannot be changed in this program alone.

| **Pos** | **Len** | **Field**                  | **Name in program** | **Format and units**                                        |
|---------|---------|----------------------------|---------------------|-------------------------------------------------------------|
| 1-7     | 7       | Member number              | id                  |                                                             |
| 8-27    | 20      | Name                       | nm                  |                                                             |
| 28      | 1       | Class                      | cl                  | A active, O owner-operator, P pre-apprentice                |
| 29      | 1       | Status                     | st                  | N not yet eligible, E eligible, L lapsed                    |
| 30-36   | 7       | Bank                       | bk                  | Hundredths of an hour. 0026300 is 263.00.                   |
| 37-66   | 6 x 5   | Monthly hours              | h1 to h6            | Tenths of an hour, newest work month first. 01205 is 120.5. |
| 67-72   | 6       | Last work month with hours | lw                  | YYYYMM, zeros if none                                       |
| 73-78   | 6       | Last month covered         | ct                  | YYYYMM, zeros if never                                      |
| 79-80   | 2       | Disability months used     | dm                  | Count, 0 to 3                                               |
| 81-82   | 2       | Flags                      | fl                  | Hexadecimal, see 4.4                                        |
| 83-84   | 2       | Months lapsed in a row     | lm                  | Count, 0 to 11                                              |
| 85-92   | 8       | Date of last run           | ud                  | YYYYMMDD                                                    |
| 93-96   | 4       | Local                      | lc                  |                                                             |

Header, first record: HDR, last work month posted (positions 4-9), run date (10-17), then spaces. Trailer, last record: TRL, seven-digit count of members (4-10), then spaces.

##### 2.2 Hours file, hours.YYYYMM

Seven fields separated by \|. Lines end in carriage return and line feed because the file is made on Windows; the program removes both.

> type \| employer \| member \| work month \| quantity \| rate \| reference

| **Type** | **Meaning**                              | **Quantity**         | **Employer field**                    |
|----------|------------------------------------------|----------------------|---------------------------------------|
| H        | Hours worked for a contributing employer | Hours                | Employer number, below 9000           |
| R        | Reciprocity received from another fund   | Dollars              | Number of the other fund, 9000 and up |
| D        | Disability credit                        | Weeks                | 0                                     |
| S        | Self payment                             | Dollars              | 0                                     |
| A        | Adjustment entered by Eligibility        | Hours, plus or minus | 0                                     |

The rate field is not used. Trailer: T\|count\|hours, where count is every record before it and hours is the total of the H records only. Both include records the program goes on to reject.

##### 2.3 Carrier extract, elig_YYYYMM.ext

| **Record**                          | **Positions**                                                                                                       |
|-------------------------------------|---------------------------------------------------------------------------------------------------------------------|
| Header                              | 1 H; 2-7 coverage month; 8-15 run date                                                                              |
| Detail, one for each covered member | 1 D; 2-8 member number; 9-28 name; 29 class; 30-33 local; 34-39 coverage month; 40 how covered (B, D or S, see 4.4) |
| Trailer                             | 1 T; 2-8 number of detail records                                                                                   |

##### 2.4 Exceptions file, elig_YYYYMM.exc

Positions 1-3 code, 5-38 message, 40 on the transaction as it was received, fields separated by \|. For E11 the quantity is the amount to refund.

##### 2.5 Register, elig_YYYYMM.rpt

- **ST** is the status before and after the run, for example E\>L.

- **CREDIT** is everything accepted for the member in this run. For a member who came in as N it can include late hours too old to count.

- **CHARGE** is zero when the member is not covered and also when the shortage was self paid.

- **COV THRU** is the last month covered. **BY** is how: B, D or S.

- **NOTE** shows one note only, the first that applies of: FORFEIT, RECIP OUT, SELF PAY, NEW, REINSTATED, SHORT.

- CHARGE and MAX in the page heading are the regular ones. Owner-operators have a charge of 160.

#### 3. Processing

The steps are in the order the program applies them. The order matters: moving one changes who is covered. Subroutine names are in brackets.

##### 3.1 Job script, before the program

1.  Works out the paths, the run date and the version number. The version is read from the line in hbelig.pl that starts \# VERSION.

2.  Checks the three files against the manifest. If any differs, stops with code 12.

3.  Stops with code 8 if there is no hours file.

4.  Deletes bank.new and the month's output from any earlier try, then starts hbelig.pl.

##### 3.2 Set up \[am, ldrul, ldcls, rul\]

The coverage month is the work month plus two. The oldest work month accepted is the work month less 12. The rates row used is the newest one whose EFF month is not after the **work month**. One row is used for everything in the run, including late hours from months when another rate applied.

##### 3.3 Read the hours file \[ldhrs\]

Each record goes through these tests in this order and stops at the first that rejects it.

| **Test**                                                        | **Result**                                                                           |
|-----------------------------------------------------------------|--------------------------------------------------------------------------------------|
| Type is not H, R, D, S or A                                     | Rejected, E01                                                                        |
| Employer is 4417                                                | Dropped without an exception. Only the "skipped" count on the log shows it. See 8.3. |
| Type H with a number of 9000 or more                            | Rejected, E03                                                                        |
| Work month is after the month being run                         | Rejected, E05                                                                        |
| Work month is more than 12 months before it                     | Rejected, E07                                                                        |
| Same type, employer, member and work month as an earlier record | Reported as E04 **and still credited**. See 8.7.                                     |

At the end the count and the hours must agree with the trailer, or the program stops.

##### 3.4 Check the master

The month asked for must be the one after the month in the header. The -f switch turns this off; see 6.4 before using it. While reading, member numbers must be in order, and the trailer must be present with the right count.

##### 3.5 For each member: monthly hours

The six monthly hours move down one place. The new month starts at zero and the oldest drops off.

##### 3.6 For each member: transactions \[tx_H, tx_R, tx_D, tx_S, tx_A\]

| **Type** | **Goes into the bank**                    | **Goes into monthly hours**             | **Rules**                                                                                                                                                    |
|----------|-------------------------------------------|-----------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|
| H        | Hours, as reported                        | Yes, if one of the last six work months | A record over 300 hours is not used at all (E06). If the member has flag 8 the hours belong to a home fund: they are totalled as RECIP OUT and not credited. |
| R        | Dollars divided by our contribution rate  | Yes, same                               | Anything after the second decimal is dropped, not rounded. See 8.4.                                                                                          |
| D        | 30 hours a week, up to one monthly charge | No                                      | Status must be E (E08). No more than three months (E09). Each record counts as one month.                                                                    |
| S        | Nothing                                   | No                                      | Dollars are held until step 3.9.                                                                                                                             |
| A        | Hours, plus or minus                      | No                                      | Refused for status N (E12). With no reference it is reported (E10) and still posted.                                                                         |

H and R also update the last work month with hours.

##### 3.7 For each member: hours in the bank

\[lim\] gives the charge, maximum and initial requirement for the member's class (4.2).

- **Status N, not yet eligible.** The bank is the sum of the six monthly hours, worked out again every month. If it is at least the initial requirement, the member becomes E and that sum is the opening bank. Disability, adjustments and hours older than six months do not count.

- **Status E or L.** The credits from step 3.6 are added to the bank, including late hours up to 12 months old.

##### 3.8 For each member: minimum and maximum

A bank below zero is set to zero. A bank over the maximum is set to the maximum. This happens **before** the charge, so a regular member at 780 ends the month at 650. The plan now has the maximum after the charge. See 8.5.

##### 3.9 For each member: charge and coverage

1.  If the bank holds the charge, the charge is taken out and the member is covered. The code is D if disability was credited this month, otherwise B.

2.  If not, self pay is tried. The status must be E, the shortage must be no more than SPMAX, now 50 hours, and the payment must be at least the shortage times SPRATE. Then the member is covered, code S, and the bank goes to zero.

3.  If covered by either, the status becomes E, the months lapsed go to zero and the member is written to the carrier extract. This is also how a lapsed member is reinstated.

4.  Otherwise the member is lapsed, status L. The hours stay in the bank and the months lapsed go up by one.

5.  In the 12th month lapsed in a row the bank is forfeited. The bank and the six monthly hours go to zero and the status goes back to N.

##### 3.10 For each member: finish \[exc, dtl\]

- Self pay that was not used is reported for refund, E11. A payment too small to cover the shortage is refunded in full.

- Disability months used go back to zero when there was no disability this month and there are hours in the month being posted.

- Flag 1 is set if disability was credited this month and cleared if not.

- The master record and the register line are written.

##### 3.11 After the last member \[exc, tots\]

Transactions left without a master record are reported as E02. Trailers, register totals and three summary lines are written. The return code is 4 if there was any exception, otherwise 0.

##### 3.12 Job script, after the program

The old master is moved to bank.mast.bak, bank.new becomes bank.mast, and the extract is copied to xmit/. With -n none of this is done. The script is meant to stop here if the program failed. **It does not.** See 8.2.

##### 3.13 The plan and the program compared

| **Plan section**                    | **Rule in force**                                                        | **Program**                                             |
|-------------------------------------|--------------------------------------------------------------------------|---------------------------------------------------------|
| 4.01 Coverage month                 | Second month after the work month                                        | Agrees                                                  |
| 4.02 Credit                         | Hours may be withheld when the employer's contributions are not received | **Differs.** Withholds hours of a current employer, 8.3 |
| 4.03 Initial eligibility            | 390 hours in six months; owner-operator 480                              | Agrees, with a small rounding effect, 8.9               |
| 4.04 Charge                         | 130; owner-operator 160                                                  | Agrees now. **May 2026 coverage will not**, 8.1         |
| 4.05 Maximum, Amendment 7           | 780, applied after the charge                                            | **Differs.** Applied before the charge, 8.5             |
| 4.06 Lapse and reinstatement        | Hours stay in the bank; reinstated when it holds the charge              | Agrees                                                  |
| 4.07 Forfeiture, Amendment 3        | 12 months lapsed in a row                                                | Agrees                                                  |
| 4.08 Late reports                   | Credited when received; Administrator may set a limit                    | Agrees. Limit is 12 months (CR-2024-006).               |
| 4.09 Reciprocity, Amendment 4       | Dollars over our rate, to the nearest hundredth                          | **Differs.** Drops instead of rounding, 8.4             |
| 4.11 Disability, Amendments 1 and 3 | 30 hours a week up to the charge, three months                           | Agrees, except owner-operators, 8.8                     |
| 4.12 Self payment, Amendment 8      | Up to 50 hours short at \$9.10; lapsed members may not                   | Agrees                                                  |
| 4.13 Pre-apprentices, Amendment 6   | 160 hours to start; no hours carried over                                | **Differs.** Hours are carried over, 8.6                |

#### 4. Tables and fixed values

##### 4.1 Rates table, hbrules.tbl

One row for each set of rates, seven columns separated by \|. Lines that start with \# and blank lines are ignored. Rows can be in any order.

| **Column** | **Meaning**                                                                                   | **Unit**        |
|------------|-----------------------------------------------------------------------------------------------|-----------------|
| EFF        | First **work month** the row is used for. This is two months before the first coverage month. | YYYYMM          |
| CHARGE     | Taken from the bank for one month of coverage                                                 | Hours           |
| MAX        | Most the bank can hold                                                                        | Hours           |
| INIT       | Needed in six work months to become eligible                                                  | Hours           |
| RATE       | Contribution rate. Used to turn reciprocity dollars into hours.                               | Dollars an hour |
| SPMAX      | Most hours short that a member can pay for                                                    | Hours           |
| SPRATE     | Self payment rate                                                                             | Dollars an hour |

| **EFF** | **CHARGE** | **MAX** | **INIT** | **RATE** | **SPMAX** | **SPRATE** | **First coverage month**                          | **Source**                        |
|---------|------------|---------|----------|----------|-----------|------------|---------------------------------------------------|-----------------------------------|
| 200811  | 120        | 720     | 360      | 5.85     | 40        | 6.25       | January 2009                                      | Restated plan; self pay, Amend. 1 |
| 201411  | 120        | 720     | 360      | 6.40     | 40        | 6.90       | January 2015                                      | Amend. 2                          |
| 201711  | 125        | 750     | 375      | 7.10     | 40        | 7.65       | January 2018                                      | Amend. 4                          |
| 202011  | 125        | 750     | 375      | 7.65     | 40        | 8.25       | January 2021                                      | Amend. 6                          |
| 202311  | 130        | 780     | 390      | 8.57     | 50        | 9.10       | January 2024                                      | Amend. 8. **In use now.**         |
| 202605  | 140        | 840     | 420      | 9.35     | 50        | 10.05      | **July 2026 as entered. Amend. 9 says May 2026.** | Amend. 9. **EFF is wrong, 8.1.**  |

**Who changes it and how.** Eligibility asks for the change on a CR when the trustees adopt an amendment. Applications makes it and Operations promotes it (IT-STD-07 section 4).

1.  Take the first coverage month from the amendment and subtract two months. That is EFF.

2.  Add a new row. Leave the old rows, which are needed if an old month is run again.

3.  On test, run the EFF month with -n. The log must say rule and the EFF month, and the register must show the new charge and maximum. Run the month before it too, to see that it still uses the old row.

4.  Compare the coverage month on the register with the date in the amendment.

5.  Promote on form ITF-12 with a new manifest. The table is one of the three files the manifest covers.

##### 4.2 Class table, at the end of hbelig.pl after \_\_DATA\_\_

A value here replaces the one in the rates table for that class. Blank means use the rates table. A class not listed, such as A, uses the rates table for everything.

| **Class**        | **Charge** | **Maximum** | **Initial** | **Source**                                               |
|------------------|------------|-------------|-------------|----------------------------------------------------------|
| O owner-operator | 160        | blank       | 480         | Plan 4.03 and 4.04                                       |
| P pre-apprentice | blank      | 0           | 160         | Plan 4.13, Amendment 6. **The zero has no effect, 8.6.** |

It is part of the program, so it is changed only by a program change with a CR. No comment or blank line can go after \_\_DATA\_\_; the program stops on it.

##### 4.3 Values held in the code

| **Value**        | **Where**  | **Meaning and source**                                                                                |
|------------------|------------|-------------------------------------------------------------------------------------------------------|
| 2 months         | main       | Work month to coverage month. Plan 4.01.                                                              |
| 12 months        | main, \$lo | Oldest late hours accepted. Plan 4.08, CR-2024-006.                                                   |
| 202005 to 202010 | main       | Coverage months with no charge. Amendment 5. No effect on any other month.                            |
| 12               | main       | Months lapsed before the bank is forfeited. Amendment 3, CR-2016-009.                                 |
| \$.005           | main       | Half a cent, so that decimals do not fail an exact self payment                                       |
| .005 hours       | ldhrs      | Same, for the hours total on the trailer                                                              |
| 4417             | ldhrs      | Employer whose records are dropped. CR-2019-008, see 8.3.                                             |
| 9000             | ldhrs      | Numbers from here up are other funds, not employers                                                   |
| 300 hours        | tx_H       | Most accepted on one record. No source found in the CR log; it was in the program at the 2014 import. |
| 30 hours         | tx_D       | Credit for a week of disability. Plan 4.11.                                                           |
| 3                | tx_D       | Months of disability credit. Amendment 3, CR-2016-017.                                                |
| 50               | dtl        | Lines on a register page                                                                              |

##### 4.4 Codes

| **Where**   | **Code** | **Meaning**                                                      |
|-------------|----------|------------------------------------------------------------------|
| Status      | N        | Not yet eligible, or forfeited and starting again                |
|             | E        | Eligible and covered                                             |
|             | L        | Lapsed: was eligible, not covered this month                     |
| How covered | B        | From the bank                                                    |
|             | D        | From the bank, with disability credited this month               |
|             | S        | Self payment                                                     |
| Flags, hex  | 1        | Disability credited this month. Set and cleared by this program. |
|             | 8        | Hours go to a home fund. Set by enrollment.                      |
|             | 2, 4     | Never used. Carried along unchanged.                             |

#### 5. Exceptions, messages and return codes

##### 5.1 Exceptions

Not every exception is a rejection. **E04 and E10 were posted. Entering them again counts them twice.** E11 is a refund to make. The others were not used. A month cannot be posted twice, so corrections go in the next month's hours file. They do not bring back coverage for a month that has passed.

| **Code and message**                  | **Cause**                                                                                 | **What the program did**          | **What to do**                                                                                                                              |
|---------------------------------------|-------------------------------------------------------------------------------------------|-----------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------|
| E01 BAD TYPE                          | Type is not H, R, D, S or A. X was valid until 2017.                                      | Not used                          | Correct the type and send it next month. For an X, ask enrollment whether the member should have flag 8.                                    |
| E02 NO MASTER FOR MEMBER              | Member is not on the master                                                               | Not used                          | Have the member added in hbenrol, then send the hours again as late hours.                                                                  |
| E03 RECIP FUND NUMBER ON HOURS RECORD | H record with a number of 9000 or more                                                    | Not used                          | Ask the fund for the dollars and send it as type R.                                                                                         |
| E04 DUPLICATE                         | Same type, employer, member and month as an earlier record. The quantity is not compared. | **Posted, both records**          | If it is a true duplicate, enter a minus adjustment with a reference. This does not work for status N (E12). If both are right, do nothing. |
| E05 FUTURE WORK MONTH                 | Work month is after the one being run                                                     | Not used                          | Send it in its own month.                                                                                                                   |
| E06 OVER 300 HOURS                    | More than 300 hours on one H record, usually a decimal in the wrong place                 | Not used, none of it              | Check with the employer and send the right hours next month.                                                                                |
| E07 WORK MONTH TOO OLD                | More than 12 months before the month being run                                            | Not used                          | Eligibility decides whether to allow it as an adjustment.                                                                                   |
| E08 DISABILITY - NOT COVERED          | Member was N or L                                                                         | Not used                          | None, unless the status is wrong. Plan 4.11.                                                                                                |
| E09 DISABILITY - LIMIT                | Three months already used                                                                 | Not used                          | None. The count starts over when the member works again.                                                                                    |
| E10 ADJUSTMENT HAS NO REFERENCE       | Reference field is blank                                                                  | **Posted**                        | Find and file the reason. Do not enter it again.                                                                                            |
| E11 SELF PAY REFUND                   | Payment was not needed, was too small, or was more than the shortage                      | Used what was needed, if anything | Refund the amount shown.                                                                                                                    |
| E12 ADJUSTMENT - NOT YET ELIGIBLE     | Adjustment for a member with status N                                                     | Not used                          | If hours are missing, have them sent as H records for the month worked.                                                                     |

##### 5.2 Messages

All messages from the program start HBELIG ABORT RC=8. The last column says what state the files are in afterward; 6.3 says what to do for each state.

| **Message**                                       | **Cause**                                                                                    | **State**                       |
|---------------------------------------------------|----------------------------------------------------------------------------------------------|---------------------------------|
| missing -x, bad month ...                         | Wrong switch or month                                                                        | B                               |
| (file): No such file or directory or other reason | A file could not be opened. If it is bank.mast, an earlier failed run has probably moved it. | B, or C if it is a file in out/ |
| rules line n: ..., no rule for ...                | A row in hbrules.tbl does not have seven fields, or no row is early enough                   | B                               |
| class table: ...                                  | Something other than a table row after \_\_DATA\_\_                                          | B                               |
| no trailer on hours, hours trailer n/h read n/h   | Hours file is incomplete or was changed. First pair is the trailer, second is what was read. | B                               |
| no header on master                               | Master is damaged or is the wrong file                                                       | B                               |
| YYYYMM already posted                             | The month is on the master already                                                           | B                               |
| master is at YYYYMM, cannot post YYYYMM           | A month would be skipped                                                                     | B                               |
| master sequence at ...                            | Master has a member twice or out of order                                                    | C                               |
| master count n read n, no trailer on master       | Master has lost or gained records                                                            | C                               |

Messages from the job script:

| **Message**                                | **Cause**                                                                                                              | **State** |
|--------------------------------------------|------------------------------------------------------------------------------------------------------------------------|-----------|
| HBELIG manifest check failed               | A program or the rates table is not the one that was promoted, or the manifest was not remade. The log names the file. | A         |
| no hours file ...                          | The hours file has not arrived or the month is wrong                                                                   | A         |
| mv: cannot stat ... or cp: cannot stat ... | The program failed before this and the script carried on                                                               | B         |
| HBELIG FAILED rc=... - master not changed  | Meant for a failed run. Cannot be printed today, see 8.2.                                                              | \-        |

##### 5.3 Return codes

| **Code** | **From hbelig.pl**                  | **From hbelig_run.sh**                                      |
|----------|-------------------------------------|-------------------------------------------------------------|
| 0        | Normal                              | The program was started. **It may have failed.**            |
| 2        | \-                                  | Bad or missing switch; usage printed                        |
| 4        | Normal, with at least one exception | Never returned today                                        |
| 8        | Stopped                             | No hours file. A stop in the program is not returned today. |
| 12       | \-                                  | Manifest check failed, or no bin directory                  |

#### 6. Running and recovery

##### 6.1 Normal run

> hbelig_run.sh -m 202603

Until 8.2 is corrected, a run that fails damages the live files and still ends with code 0. As a precaution, run the month with -n first. That leaves the master and xmit/ alone even if the program fails. If the checks below are good, run it again without -n.

After the run, check:

1.  The screen or the log has the three summary lines and no HBELIG ABORT. done rc=0 is not proof.

2.  cover is the right coverage month and rule is the EFF month you expect from 4.1.

3.  skipped is 0. It was 7 in February. Anything else is hours being dropped, 8.3.

4.  head -c 9 bank.mast shows HDR and the month just run. The last line starts TRL, and its count is the number of members on the log.

5.  The extract in xmit/ ends with a T record whose count is the number covered on the log.

6.  Eligibility has the register and the exceptions. Nothing sends the exceptions to them automatically, 8.10.

##### 6.2 Test run

Copy bin/ and data/ to a test directory and point HB_HOME at it. HB_DATE sets the run date so that output can be compared with production. If a program or the table was changed for the test, make a new manifest in the test bin/.

> export HB_HOME=/path/to/test HB_DATE=20260323
>
> cd \$HB_HOME/bin
>
> md5sum hbelig.pl hbelig_run.sh hbrules.tbl \> hbelig.manifest
>
> ./hbelig_run.sh -m 202602 -n

The February files used for this document, run this way, give the production register, extract, exceptions and master exactly. They are a good regression test for any change.

##### 6.3 When the run fails

**Do not run the job again until the master is back in place.** Revision C said no files need to be restored. That has not been true since October 2020.

| **State** | **What you will find**                                                                                                          | **Why**                                          |

… (the rest is in the original file)

## hbelig.pl

[Open the file](output/hbelig.pl) · PL file, 30 KB

```
#!/usr/bin/perl
# hbelig.pl - hour bank eligibility, monthly
# VERSION 4.4
#
#   The line above is read by hbelig_run.sh, which takes the first line in this file that
#   starts with those characters and prints the number on the log and the register. Keep its
#   form, and change the number only when the code changes.
#
# PROGRAM DOCUMENT   HB-100, revision D or later. "HB-100 8.x" below is an item in section 8.
#
# WHAT IT IS FOR
#   Indiana Mechanical Trades Health Fund. Posts one work month to every member's hour bank,
#   takes out the hours that pay for one month of coverage, and decides who is covered.
#   Coverage is for the second month after the work month (plan 4.01): February hours, posted
#   in March, give April coverage. Rules are in Article IV of the plan, "plan 4.xx" below.
#
# HOW IT IS RUN
#   By hbelig_run.sh, which supplies every switch. Do not run it by hand against production.
#
# SWITCHES    -m  work month to post, YYYYMM             -b  hour bank master, in
#             -h  hours file, in                         -r  rates table hbrules.tbl, in
#             -o  new master, out                        -x  carrier extract, out
#             -p  register, out                          -e  exceptions, out
#             -d  run date YYYYMMDD, default today       -v  version to print, optional
#             -f  skip the check that this month follows the one on the master. It posts the
#                 month again on top of itself if the master already has it (HB-100 6.4).
#
# FILES IN    master     96 characters a record, member number order, HDR first and TRL last
#             hours      fields separated by |, T record last; see ldhrs
#             rates      fields separated by |; see ldrul
#             class table, at the end of this file after __DATA__; see ldcls
# FILES OUT   new master, same layout as the old
#             extract    everyone covered for the coverage month. It is a full file: the carrier
#                        terminates anyone who is not on it.
#             register, exceptions
#
# RETURN CODES   0  normal
#                4  normal, and there is at least one exception
#                8  stopped by bail(); output files are missing or incomplete
#   hbelig_run.sh does not see these codes today, not even the 8. See HB-100 8.2.
#
# REVISIONS   full history is in HB-100 section 7
#  1.0  02/09 hb  original, replaced the Access database
#  2.0  06/11 hb  disability credit, self pay
#  2.1  10/12 hb  totals page
#  3.0  03/14 hb  into Subversion
#  3.1  11/14 hb  CR-2014-022 rates moved out to hbrules.tbl
#  3.2  05/16 hb  CR-2016-009 forfeiture after 12 months, was 6
#  3.3  09/16 hb  CR-2016-017 96 character master record; disability limit 3 months
#  3.4  10/17 hb  CR-2017-031 reciprocity arrives in dollars; type X no longer accepted
#  3.5  04/19 hb  CR-2019-008 hold hours from employer 4417
#  3.5  04/20 hb  charge waived May-Oct 2020, Amendment 5; no CR and no new version number
#  4.0  02/21 hb  CR-2020-027 class P; class table at the end of this file
#  4.1  12/22 hb  CR-2022-019 maximum after the charge, Amendment 7. NOT IN THIS PROGRAM:
#                 4.2 was built from an older copy and put the 4.0 order back (HB-100 8.5).
#  4.2  08/23 hb  CR-2023-011 self pay limit and rate to hbrules.tbl; register headings
#  4.3  06/24 hb  CR-2024-006 late hours accepted up to 12 months back, was 6
#  4.4  05/25 hb  CR-2025-009 check the trailer on the hours file
#  4.4  04/26     CR-2026-007 comments only. No statement changed, so no new version number.
#
# READING THE PERL, for someone who knows Python
#   $x is one value, @x a list, %x a dictionary. One item is $x[0] or $x{key}; qw(a b) is a
#   list of strings. \%x makes a reference to a dictionary and $p->{key} reads through it.
#   @{$p}{qw(a b)} is several values from it at once, in that order.
#   Text is compared with eq ne lt gt le ge, numbers with == != < >. Months are YYYYMM text,
#   so lt and gt put them in date order.
#   "A or B" and "A || B" do or give B when A is false. Undefined, zero, "0" and "" are all
#   false. That matters in lim().
#   A sub finds its arguments in @_ ; shift takes the first. "next" is Python's continue and
#   "last" is break. "X if Y" does X only when Y is true, "X unless Y" only when it is false.
#   $_ is the current item of a loop when none is named. @{...}[0 .. 6] is a slice and
#   includes item 6.

use strict;
use Getopt::Std;

# Shared by the whole program:
#   %o    switches from the command line, by letter
#   %n    counts. rd hours records read, sk skipped for employer 4417, ex exceptions,
#         mr members, cv covered, cvB cvD cvS covered by each method, stE stL stN members by
#         status at the end, ff forfeitures
#   %q    sums. rd hours on H records as read, b0 banks in, b1 banks out, ff hours forfeited,
#         ro hours that go to a home fund
#   %w    the member being worked on, cleared for each one. cr hours credited, sp dollars
#         self paid, su dollars of that used, ro hours to the home fund, ds 1 if disability
#         was credited, ff hours forfeited
#   %tx   transactions by member number. An entry is removed when its member is processed,
#         so whatever is left at the end has no master record (E02).
#   %dup  transaction keys seen so far, to find duplicates
#   %ov   class table: class => [charge, maximum, initial]
#   %lt   totals by local: [members, covered, hours credited, bank out]
#   @rul  all rows of the rates table, newest first
#   $r    the row in use: eff month, chg charge, cap maximum, ini initial eligibility,
#         rat contribution rate, spm most hours short for self pay, spr self pay rate
#   $wm $cm $lo   work month posted, coverage month, oldest work month accepted
#   $rd   run date YYYYMMDD         $ln $pg   register line and page
use vars qw(%o %n %q %w %tx %dup %ov %lt @rul $r $wm $cm $lo $rd $ln $pg);

# Text for each exception code. "Posted" means the transaction counted anyway, so do not send
# it again. The rest were not used. HB-100 section 5 says what to do about each.
#   E01 type is not H R D S A               E07 work month more than 12 months back
#   E02 member is not on the master         E08 disability, member was not status E
#   E03 H record from a fund number         E09 disability, 3 months already given
#   E04 same type, employer, member and     E10 adjustment with no reference. POSTED.
#       month as an earlier one. POSTED.    E11 self pay not needed or too much; amount is
#   E05 work month is after the one run         what to refund
#   E06 over 300 hours on one record        E12 adjustment for a member not yet eligible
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

# Master record, 96 characters. "A7" is seven characters, trailing spaces dropped. The names
# in @fn match the lengths in $tpl one for one. hbstmt and hbcobra read the same record and
# hbenrol adds new members to it, so the layout cannot change here alone.
#   id  7  member number                    lw  6  last work month with hours, YYYYMM
#   nm 20  name                             ct  6  last month covered, YYYYMM
#   cl  1  class: A active, O owner-        dm  2  months of disability credit used
#          operator, P pre-apprentice       fl  2  flags in hex, see below
#   st  1  status: N not yet eligible,      lm  2  months lapsed in a row
#          E eligible, L lapsed             ud  8  date of last run, YYYYMMDD
#   bk  7  bank, hundredths of an hour      lc  4  local
#   h1-h6  5 each, hours worked in each of the last six work months, newest first, in
#          TENTHS of an hour. The bank is in hundredths (CR-2016-017 widened only the bank).
# Flags: 1 disability credited this month, set here. 8 hours belong to a home fund, set by
# enrollment. 2 and 4 were never used; they are carried along unchanged.
my $tpl = 'A7 A20 A1 A1 A7 A5 A5 A5 A5 A5 A5 A6 A6 A2 A2 A2 A8 A4';
my @fn  = qw(id nm cl st bk h1 h2 h3 h4 h5 h6 lw ct dm fl lm ud lc);

getopts('m:b:h:r:o:x:p:e:d:v:f', \%o);
for (qw(m b h r o x p e)) {
    bail(8, "missing -$_") unless defined $o{$_};
}
$wm = $o{m};
bail(8, "bad month $wm") unless $wm =~ /^20\d\d(0[1-9]|1[0-2])$/;
$cm = am($wm, 2);
# $cm above is two months after the work month, plan 4.01. $lo is the late limit the
# Administrator may set under plan 4.08: 12 months, CR-2024-006.
$lo = am($wm, -12);     # late hours go back 12 months
$rd = $o{d} || do {
    my @t = localtime;
    sprintf '%04d%02d%02d', $t[5] + 1900, $t[4] + 1, $t[3];
};

# Order matters. The exceptions file is opened first because ldhrs writes to it, and the rates
# are needed before any hours are read.
open E, ">$o{e}" or bail(8, "$o{e}: $!");
ldrul();
ldcls();
# Rates are looked up by WORK month. The eff month in hbrules.tbl is therefore two months
# before the first coverage month the rates are for: January 2024 coverage is row 202311.
$r = rul($wm);          # row is chosen by work month
ldhrs();

# The header holds the last work month posted. The month asked for has to be the next one, so
# that a month is not posted twice or skipped. -f turns this off.
open B, "<$o{b}" or bail(8, "$o{b}: $!");
my $l = <B>;
bail(8, "no header on master") unless $l =~ /^HDR(\d{6})(\d{8})/;
my $hd = $1;
unless ($o{f}) {
    bail(8, "$wm already posted") if $hd ge $wm;
    bail(8, "master is at $hd, cannot post $wm") if am($hd, 1) ne $wm;
}

# From here on the new master and the extract exist. If the program stops after this point
# they are left incomplete and must not be used.
open O, ">$o{o}" or bail(8, "$o{o}: $!");
open X, ">$o{x}" or bail(8, "$o{x}: $!");
open P, ">$o{p}" or bail(8, "$o{p}: $!");
printf O "%-96s\n", "HDR$wm$rd";
print X "H$cm$rd\n";
hdg();

# ---------------------------------------------------------------- main loop, one member a pass
my $pid = '';
my $eof = 0;
while ($l = <B>) {
    chomp $l;
    # TRL carries the member count. It must match, and it must be there, or the master is bad.
    if ($l =~ /^TRL(\d{7})/) {
        bail(8, "master count $1 read $n{mr}") if $1 != $n{mr};
        $eof = 1;
        last;
    }
    $n{mr}++;
    my %m;
    @m{@fn} = unpack $tpl, $l;
    # A repeated or out of order member number means the master is damaged.
    bail(8, "master sequence at $m{id}") if $m{id} le $pid;
    $pid = $m{id};

    # Bank to hours. The monthly hours move down one place for the new month: a zero goes in
    # front and the oldest, h6, drops off. h[0] is now the month being posted.
    # $b0 and $s0 keep the bank and status as they came in, for the register.
    $m{bk} /= 100;
    $m{h} = [ 0, map { $_ / 10 } @m{qw(h1 h2 h3 h4 h5)} ];
    my ($b0, $s0) = ($m{bk}, $m{st});

    # Run each of the member's transactions through the sub named tx_ plus its type: H goes to
    # tx_H. They change %m and add to %w. "no strict" is what lets a sub be called by name.
    %w = (cr => 0, sp => 0, su => 0, ro => 0, ds => 0, ff => 0);
    for my $t (@{ delete $tx{ $m{id} } || [] }) {
        no strict 'refs';
        &{"tx_$t->[0]"}(\%m, $t);
    }

    my ($chg, $cap, $ini) = lim($m{cl});
    # Amendment 5 waived the charge for coverage months May to October 2020. It has no effect
    # on any later month. It still applies if one of those months is run again.
    $chg = 0 if $cm ge '202005' && $cm le '202010';     # TEMP - take out after Oct

    # Not yet eligible, plan 4.03: the bank is only the hours of the last six work months, added
    # up again every run. Disability and older late hours are not in h[], so they do not count.
    # At the initial requirement the member becomes E and the whole sum is his bank.
    if ($m{st} eq 'N') {
        $m{bk} = 0;
        $m{bk} += $_ for @{ $m{h} };
        $m{st} = 'E' if $m{bk} >= $ini;
    }
    # Eligible or lapsed, plan 4.04: everything credited this run goes into the bank.
    else {
        $m{bk} += $w{cr};
    }
    # An adjustment can take a bank below zero; it stops at zero.
    # The maximum is applied here, BEFORE the charge. A member at 780 ends the month at 650.
    # Amendment 7 has it applied AFTER the charge from January 2023 coverage on. Version 4.1 did
    # that; 4.2 undid it by accident. See HB-100 8.5 before moving this line.
    $m{bk} = 0    if $m{bk} < 0;
    $m{bk} = $cap if $m{bk} > $cap;

    # How the member is covered: B bank, D bank with disability credit this month, S self pay,
    # blank not covered. Goes on the extract and the register.
    my $how = '';
    if ($m{st} ne 'N') {
        # $sh is hours short of the charge. Zero or less means the bank pays for the month.
        my $sh = $chg - $m{bk};
        if ($sh <= 0) {
            $m{bk} -= $chg;
            $how = $w{ds} ? 'D' : 'B';
        }
        # Self pay, plan 4.12. Member must have come in as E, be short by no more than $r->{spm}
        # hours (50 since Amendment 8, 40 before) and have paid the whole shortage at the self pay
        # rate. The .005 is half a cent, so that decimals do not fail an exact payment. The bank
        # goes to zero. Anything not used is reported as a refund, E11.
        elsif ($m{st} eq 'E' && $w{sp} && $sh <= $r->{spm}
               && $w{sp} + .005 >= $sh * $r->{spr}) {
            $w{su} = $sh * $r->{spr};
            $m{bk} = 0;
            $how = 'S';
        }

        # Covered. Also how a lapsed member comes back (plan 4.06): L becomes E by itself as soon
        # as the bank holds the charge. The months-lapsed count starts again.
        if ($how) {
            $m{st} = 'E';
            $m{lm} = 0;
            $m{ct} = $cm;
            printf X "D%-7s%-20s%-1s%-4s%6s%1s\n",
                @m{qw(id nm cl lc)}, $cm, $how;
            $n{cv}++;
            $n{"cv$how"}++;
        }
        # Not covered: lapsed, plan 4.06. The hours stay in the bank.
        else {
            $m{st} = 'L';
            $m{lm}++;
            # Forfeiture, plan 4.07 as changed by Amendment 3 and CR-2016-009: in the 12th lapsed
            # month in a row the bank is lost. The monthly hours are cleared as well, so the
            # member starts from nothing toward initial eligibility.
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

    # Self pay that was not needed, was too little to cover the month, or was more than the
    # shortage goes on the exceptions file for refund. The amount is the part not used.
    if ($w{sp} - $w{su} > .005) {
        exc('E11', [ 'S', '', $m{id}, $wm, sprintf('%.2f', $w{sp} - $w{su}) ]);
    }
    # The disability count starts over when the member returns to work (Amendment 3): no
    # disability this month and hours in the month being posted.
    # Flag 1 is switched on or off for this month. ~1 keeps every other flag as it was.
    $m{dm} = 0 if !$w{ds} && $m{h}[0] > 0;
    $m{fl} = sprintf '%02X', (hex($m{fl}) & ~1) | ($w{ds} ? 1 : 0);
    $m{ud} = $rd;

    # Back to the units of the record: monthly hours to tenths, bank to hundredths. A quarter
    # hour in h[] is rounded here and stays rounded next month (HB-100 8.9).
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

# Members with transactions but no master record. hbenrol adds members; this program never
# does.
for my $id (sort keys %tx) {
    exc('E02', $_) for @{ $tx{$id} };
}

# Trailers, totals page, then the summary that hbelig_run.sh puts on the screen and the log.
# "rule" in the first line is the eff month of the rates row used. Check it every month.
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

# ldrul - load the rates table (-r)
#   Passed nothing. Returns nothing. Fills @rul, newest eff month first.
#   Skips blank lines and lines that start with #. A row has 7 fields: eff, chg, cap, ini,
#   rat, spm, spr, as listed under $r at the top. Stops the run if a row has any other number.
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

# rul - find the rates row for a month
#   Passed a WORK month, YYYYMM. Returns the newest row whose eff month is not after it.
#   Stops the run if there is none. Changes nothing.
sub rul {
    my $k = shift;
    for (@rul) {
        return $_ if $_->{eff} le $k;
    }
    bail(8, "no rule for $k");
}

# ldcls - load the class table from the end of this file
#   Passed nothing. Returns nothing. Fills %ov.
#   Reads everything after __DATA__, and stops the run on any line that does not look like a
#   table row. That includes blank lines and comments, so nothing else can go down there.
sub ldcls {
    while (<DATA>) {
        chomp;
        bail(8, "class table: $_") unless /^[A-Z]\|/;
        my ($c, @v) = split /\|/;
        $ov{$c} = \@v;
    }
}

# lim - charge, maximum and initial eligibility hours for a class
#   Passed the class letter. Returns the three values in that order. Changes nothing.
#   Values come from the class table; where it is blank, or the class is not in it, from the
#   rates row. Columns after the class letter are charge, maximum, initial.
#     O owner-operator   charge 160, initial 480   plan 4.03 and 4.04
#     P pre-apprentice   maximum 0, initial 160    plan 4.13, Amendment 6, CR-2020-027
#   THE ZERO FOR P DOES NOT WORK. || treats 0 as if it were blank, so class P gets the regular
#   maximum and does carry hours from month to month, which plan 4.13 does not allow.
#   Do not correct it alone. While the maximum is applied before the charge, a maximum of 0
#   would leave every P member uncovered. See HB-100 8.6.
sub lim {
    my $v = $ov{ $_[0] } || [];
    return ($v->[0] || $r->{chg}, $v->[1] || $r->{cap}, $v->[2] || $r->{ini});
}

# ldhrs - read and check the hours file (-h), sort transactions by member
#   Passed nothing. Returns nothing. Fills %tx and %dup, adds to counts rd sk ex and sum rd,
#   writes exceptions. Stops the run if the trailer is missing or does not agree.
#   Record: type | employer | member | work month | quantity | rate | reference
#           $f[0]  $f[1]      $f[2]    $f[3]        $f[4]      $f[5]  $f[6]
#     H hours worked          quantity is hours
#     R reciprocity received  quantity is dollars, employer is the other fund
#     D disability            quantity is weeks
#     S self pay              quantity is dollars
#     A adjustment            quantity is hours, plus or minus
#   The rate field is not used. The file comes from Windows, so each line ends in CR LF.
#   Trailer: T | number of records | total of the H hours. It counts every record as sent,
#   including those rejected or skipped below, so the counting is done before the checks.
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
        # Hours from employer 4417 are dropped here with no exception, only a count ("skipped" in
        # the summary). CR-2019-008 held them while 4417 was in bankruptcy. The claim was settled in
        # June 2020 (CR-2020-014) and the number went to a different, current employer in December
        # 2025 (CR-2025-033), so this now drops hours that should be credited. It drops every type,
        # adjustments too. See HB-100 8.3.
        if ($f[1] == 4417) { $n{sk}++; next }           # hold, see above
        # Numbers from 9000 up are other funds, not employers. They may send R, never H.
        if ($f[0] eq 'H' && $f[1] >= 9000) { exc('E03', \@f); next }
        if ($f[3] gt $wm) { exc('E05', \@f); next }
        if ($f[3] lt $lo) { exc('E07', \@f); next }
        # A duplicate is reported but there is no "next", so it is stored and credited too. The
        # key is type, employer, member and month. The quantity is not part of it.
        exc('E04', \@f) if $dup{ join '|', @f[0 .. 3] }++;
        push @{ $tx{ $f[2] } }, [@f];
    }
    close H;
    bail(8, "no trailer on hours") unless defined $tc;
    bail(8, "hours trailer $tc/$tq read $n{rd}/$q{rd}")
        if $tc != $n{rd} || abs($tq - $q{rd}) > .005;
}

# ---------------------------------------------------------------- transactions

# The tx_ subs are called by name from the main loop. Each is passed $m, a reference to the
# member, and $t, a reference to the seven fields of the record. They return nothing.
# "Shared" lists what each changes besides $m.
#
# tx_H - hours worked, plan 4.02
#   Shared: %w cr, ro. Writes E06.
#   Changes the monthly hours and the last work month.
#   A record over 300 hours is taken as a keying error and not used at all.
#   Flag 8 means the hours belong to a home fund (plan 4.09): they are added to the RECIP OUT
#   total on the register and not credited here.
#   Late hours always go into the bank of a member who has been eligible. They go into h[] only
#   if the month is one of the last six, and h[] is all that counts for a member not yet
#   eligible.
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

# tx_R - reciprocity received, plan 4.09, CR-2017-031
#   Shared: %w cr. Changes the monthly hours and the last work month.
#   Hours are the dollars divided by our contribution rate on the rates row in use.
#   The plan says round to the nearest hundredth. int() does not round, it DROPS what is left
#   after the hundredths. Because decimals are not held exactly, an amount that divides evenly
#   can also lose a hundredth: 130 hours at 8.57 can come out 129.99, which leaves a member short
#   of a 130 hour charge. CR-2018-012 asked for this to be corrected and is
#   marked implemented, but the program was not changed. See HB-100 8.4.
sub tx_R {
    my ($m, $t) = @_;
    my $h = int($t->[4] / $r->{rat} * 100) / 100;
    $w{cr} += $h;
    my $i = md($wm, $t->[3]);
    $m->{h}[$i] += $h if $i < 6;
    $m->{lw} = $t->[3] if $t->[3] gt $m->{lw};
}

# tx_D - disability credit, plan 4.11
#   Shared: %w cr, ds. Writes E08, E09.
#   Changes dm, the number of months used. Does not go in the monthly hours, because it
#   does not count toward initial eligibility.
#   30 hours a week, up to one monthly charge, for at most 3 months (Amendment 3 and
#   CR-2016-017; it was 26 weeks before). Each D record counts as one month used.
#   The limit is the regular charge from the rates row, for owner-operators too (HB-100 8.8).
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

# tx_S - self payment, plan 4.12
#   Shared: %w sp. Only adds up the dollars. The main loop decides whether they are
#   needed, after the bank is known.
sub tx_S {
    my ($m, $t) = @_;
    $w{sp} += $t->[4];
}

# tx_A - adjustment entered by Eligibility
#   Shared: %w cr. Writes E10, E12.
#   Changes the bank only, not the monthly hours. Refused for a member not yet eligible, whose
#   bank is added up from the monthly hours, so an adjustment would do nothing.
#   With no reference it is reported (E10) and still posted.
sub tx_A {
    my ($m, $t) = @_;
    if ($m->{st} eq 'N') { exc('E12', $t); return }
    exc('E10', $t) unless $t->[6] =~ /\S/;
    $w{cr} += $t->[4];
}

# tx_X - hours sent out to a home fund. NOT USED.
#   Shared: %w ro. Empties the bank.
#   Type X has been refused as E01 since 3.4; flag 8 took its place (CR-2017-031).
sub tx_X {
    my ($m, $t) = @_;
    $w{ro} += $t->[4];
    $m->{bk} = 0;
}

# ---------------------------------------------------------------- dates

# am - add months
#   Passed a month YYYYMM and a number, which can be negative. Returns the month YYYYMM.
#   Counts in months from year 0 so that the year turns over correctly. Changes nothing.
sub am {
    my ($y, $m) = $_[0] =~ /(....)(..)/;
    my $t = $y * 12 + $m - 1 + $_[1];
    sprintf '%04d%02d', int($t / 12), $t % 12 + 1;
}

# md - months between
#   Passed two months YYYYMM. Returns first minus second, in months. Changes nothing.
sub md {
    my ($a, $b) = @_;
    (substr($a, 0, 4) - substr($b, 0, 4)) * 12 + substr($a, 4) - substr($b, 4);
}

# hlf - round to the nearest half hour. NOT USED.
#   Passed hours. Returns hours. Changes nothing.
#   Was for reciprocity when it arrived in hours, before 3.4.
sub hlf {
    my $x = shift;
    int($x * 2 + .5) / 2;
}

# ---------------------------------------------------------------- register and exceptions

# hdg - start a register page
#   Passed nothing. Returns nothing. Adds to $pg, sets $ln to 0, writes to the register.
#   Charge and maximum in the heading are the regular ones. The CHARGE column is the member's.
#   Everything from the next line to EOT is printed as it stands, so no comments inside it.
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

# dtl - print one member on the register
#   Passed $m the member, $b0 and $s0 bank and status coming in, $chg charge for the class,
#   $how B D S or blank. Returns nothing. Adds to $ln, writes to the register, 50 a page.
#   The NOTE column has room for one note. The first that applies is printed, in the order
#   below. CHARGE is zero when the member is not covered and when he self paid.
#   CREDIT is everything accepted this run. For a member who came in as N that can include
#   late hours too old to count, so bank in plus credit less charge is not his bank out.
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

# tots - totals at the end of the register
#   Passed nothing. Returns nothing. Writes to the register from %lt, %q and %n.
#   RECIP OUT in dollars is the hours at our contribution rate, for settling with other funds.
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

# exc - write one exception
#   Passed the code and a reference to the record. Returns nothing. Adds to count ex, which
#   makes the return code 4, and writes to the exceptions file.
#   It only reports. Whether the record is also used is up to the line that calls it.
sub exc {
    my ($c, $t) = @_;
    $n{ex}++;
    printf E "%s %-34s %s\n", $c, $et{$c},
        join '|', map { defined $_ ? $_ : '' } @{$t}[0 .. 6];
}

# bail - stop the run
#   Passed the return code (8 everywhere) and a message. Does not return.
#   Prints the HBELIG ABORT line. While hbelig_run.sh cannot see the return code, that line,
#   or no summary lines at all, is how an operator knows the run failed.
sub bail {
    my ($rc, $s) = @_;
    print "HBELIG ABORT RC=$rc $s\n";
    exit $rc;
}

# Class table, read by ldcls and explained at lim. class | charge | maximum | initial
# Blank means use the rates table. Only table rows can follow the next line.
__DATA__
O|160||480
P||0|160
```

## hbelig\_run.sh

[Open the file](output/hbelig_run.sh) · shell script, 6 KB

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
#
# Lines 4 to 11 above are printed by usage() below, which picks them by LINE NUMBER. Do not
# add, remove or move a line before this point without changing usage() to match.
#
# PROGRAM DOCUMENT   HB-100, revision D or later, covers this script and hbelig.pl. "HB-100
# 8.x" below is an item in section 8.
#
# WHAT IT IS FOR
#   Monthly job for the Indiana Mechanical Trades Health Fund hour bank. Checks that the
#   programs are the approved ones, runs hbelig.pl, puts the new master in place of the old
#   one, and sends the list of covered members to the carrier pickup directory.
#
# FILES, under $HB_HOME (production is /apps/hb)
#   in    bin/hbelig.pl  bin/hbrules.tbl  bin/hbelig.manifest
#         data/bank.mast         hour bank master
#         data/hours.YYYYMM      hours file, left by the remittance system on the 20th
#   out   out/bank.new           new master, moved to data/bank.mast at the end
#         data/bank.mast.bak     the master as it was. One copy only, replaced on every run.
#         out/elig_YYYYMM.ext    covered members. A copy goes to xmit/ for the carrier.
#         out/elig_YYYYMM.rpt    register
#         out/elig_YYYYMM.exc    exceptions
#         log/hbelig_YYYYMM.log  log, added to on every run of the month
#
# SETTINGS from outside the script
#   HB_HOME  base directory, for a test copy
#   HB_DATE  run date YYYYMMDD, to get the same dates when a month is run for test
#
# RETURN CODES
#    0  hbelig.pl was started. IT DOES NOT MEAN THE RUN WORKED. See "return code" below.
#    2  bad or missing switch, usage printed
#    8  no hours file; nothing was changed
#   12  no bin directory, or a program or the rates table is not the one promoted; nothing
#       was changed
#   Codes 4 and 8 from hbelig.pl do not get through. A good run shows the three summary lines
#   on the screen and in the log. HBELIG ABORT, or no summary, means it failed (HB-100 6.1
#   and 6.3).
#
# REVISIONS   this script has no version number of its own. Full history in HB-100 section 7.
#   11/14  CR-2014-022  rates table passed to the program
#   10/20  CR-2020-021  messages on the screen as well as the log
#   04/22  CR-2022-003  manifest check; version on the log
#   02/23  CR-2023-004  -n and HB_DATE
#   09/24  CR-2024-015  exceptions by e-mail; backed out the same month
#   04/26  CR-2026-007  comments only, no statement changed

usage() { sed -n '4,11p' "$0" | cut -c3-; exit 2; }

# :- gives the value after it when HB_HOME is not set. HB_DATE below works the same way.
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
# The version is the third word of the first line in hbelig.pl that starts "# VERSION".
VER=$(grep -m1 '^# VERSION' $PGM | awk '{print $3}')

mkdir -p $OUT $H/log $H/xmit
echo "== hbelig_run $MON $FORCE ver $VER $DT" >> $LOG

# Integrity check, audit finding 2021-06, CR-2022-003. The manifest holds an MD5 sum for
# hbelig.pl, hbelig_run.sh and hbrules.tbl. Operations makes a new one at each promotion. If
# any of the three is changed, even a comment, without a new manifest, the job stops here.
cd $H/bin || exit 12
if ! md5sum -c --quiet hbelig.manifest >> $LOG 2>&1; then
    echo "HBELIG manifest check failed, see $LOG"
    exit 12
fi

if [ ! -f $HRS ]; then
    echo "no hours file $HRS" | tee -a $LOG
    exit 8
fi

# Clear out this month's files from an earlier try, so that old output is not taken for new.
rm -f $OUT/bank.new $OUT/elig_$MON.*

# Run the program. Its messages go to the screen and the log (CR-2020-021).
#
# Return code: $? after a pipe belongs to the LAST command in it, here tee, which always
# works. rc is therefore 0 whatever hbelig.pl returned, and has been since October 2020.
perl $PGM -m $MON $FORCE -v $VER -d $DT \
     -b $BANK -h $HRS -r $RUL \
     -o $OUT/bank.new -x $OUT/elig_$MON.ext \
     -p $OUT/elig_$MON.rpt -e $OUT/elig_$MON.exc 2>&1 | tee -a $LOG
rc=$?

# hbelig.pl returns 0 for normal, 4 for normal with exceptions, 8 for stopped. This test is
# meant to stop the job on 8 and leave the master alone. Because rc is always 0 it NEVER
# STOPS THE JOB. After a failed run the lines below still move the good master to
# bank.mast.bak, put an incomplete bank.new or nothing at all in its place, and log "done
# rc=0". Do not run the job again before putting the good copy back: a second run can
# replace it. HB-100 6.3 has the steps, 8.2 the detail.
if [ $rc -ge 8 ]; then
    echo "HBELIG FAILED rc=$rc - master not changed" | tee -a $LOG
    exit $rc
fi
# -n stops here: the new files stay in out/ and the master and xmit/ are not touched.
[ -n "$NOPROM" ] && exit $rc

# New master in. The old one is kept as bank.mast.bak, over the one from last month.
mv -f $BANK $BANK.bak
mv -f $OUT/bank.new $BANK

# The carrier picks up from xmit/ at 06:00 the next morning. It is a full file: anyone not on
# it is terminated for the month.
cp $OUT/elig_$MON.ext $H/xmit/
echo "== hbelig_run $MON done rc=$rc" >> $LOG
exit $rc
```
