# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CC-07\_patch\_test\_record.xlsx

[Open the file](inputs/CC-07_patch_test_record.xlsx) · Excel workbook, 11 KB

**Sheet: Summary**

| Moshassuck Valley Water District |   |   |   |
|---|---|---|---|
| CC-07 Software patch test record |   |   |   |
| Form rev 4, Jan 2025. One record per patch. Attach to the change request. |   |   |   |
| Change request | CR-2026-031 | Change window | Wed 20 May 2026, 18:00 |
| System | MRX Meter Read Exchange (MVWD-APP2) | Vendor | Tidemark Utility Software |
| Version in service | 5.2.3 | Version tested | 5.2.4 |
| Requested by | Malia James | Approver | Crystal Jenkins |
| Tested by |   | Dates tested |   |
| Test environment |   | Files tested (name, size or checksum) |   |
| Recommendation |   |   |   |
| Reason |   |   |   |
| Conditions, or what to do meanwhile |   |   |   |
| Fix | Result | Tests (nos.) | Remarks |
| TUS-4471 rollover |   |   |   |
| TUS-4502 rounding |   |   |   |
| TUS-4518 evening reads |   |   |   |
| TUS-4526 meter exchange |   |   |   |
| TUS-4533 duplicate rows |   |   |   |
| Everything else unchanged |   |   |   |
| Approved by |   | Date |   |

**Sheet: Test log**

| CC-07  Test log |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| One row per test. Expected results come from MVWD-IF-03, not from the program. |   |   |   |   |   |   |   |   |
| Test no. | Fix or rule | What is tested | Test data (file, account) | Expected | Result 5.2.3 | Result 5.2.4 | Pass / Fail | Issue no. |

**Sheet: File comparison**

| CC-07  File comparison |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Production month run on both versions. List every line that differs, and the trailer. |   |   |   |   |   |   |   |   |   |   |
| Account | Meter | Read used 5.2.3 | Read used 5.2.4 | Usage 5.2.3 | Usage 5.2.4 | Exc 5.2.3 | Exc 5.2.4 | Cause | 5.2.4 correct? (Y/N) | Remarks |

**Sheet: Issues**

| CC-07  Issues |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Severity: 1 = wrong bill or file rejected. 2 = wrong result in some conditions, or needs a manual step. 3 = cosmetic. |   |   |   |   |   |   |
| Issue no. | Severity | Description | How to reproduce | Expected / actual | Accounts or cycles affected | Correction needed |

## MRX\_5.2.4\_release\_notes.pdf

[Open the file](inputs/MRX_5.2.4_release_notes.pdf) · PDF, 4 KB

```
Tidemark Utility Software
MRX 5.2.4 hotfix: release notes
Released 6 May 2026. Replaces 5.2.3. For: Moshassuck Valley Water District. Contact: Teresa Munoz,
Customer Support.
Corrections
Ticket
Problem and correction
Reported by
TUS-4471
Register rollover on meters with more than five dials was reported as NEG.
Rollover is now worked out from the DIALS field for any register.
MVWD, 14 Jan
2026
TUS-4502
Gallon registers could be off by 0.01 CCF because each read was rounded
before subtracting. Usage is now rounded once, at output.
Internal
TUS-4518
Reads taken in the evening of the close date were skipped and the previous
day’s read was billed. Read times are now converted to Eastern time before
they are compared with the close date.
MVWD, 3 Feb 2026
TUS-4526
Meter exchange: use on the removed meter was calculated with the new
meter’s multiplier and unit. It now uses OLD_MULT and OLD_UOM.
MVWD, 9 Mar 2026
TUS-4533
When the head-end sent rows twice, the account got two detail lines.
Duplicate reads are now dropped when the file is loaded.
MVWD, 2 Apr 2026
Other changes
None. File layouts, exception codes and mrx.ini settings are as in 5.2.3. The header record shows the new
version number.
Testing at Tidemark
Each ticket was tested with a sample case, and the 5.2.3 sample set (24 accounts, single registers, March
2026 close) was rerun with no unexpected differences.
Installing
1. Copy mrx_5.2.4.py to the MRX folder on the application server. Leave mrx_5.2.3.py in place.
2. Change the script name in the scheduled task “MRX monthly”.
3. To go back, point the task at mrx_5.2.3.py again. No data is converted.
Needs Python 3.9 or later, with no extra packages. Run from the command line:
python mrx_5.2.4.py --ini mrx.ini --master M.csv --reads R.csv
       --close 2026-04-30 --out BILL_202604.txt --exc EXC_202604.csv
```

## MVWD-IF-03\_interface\_spec\_revF.docx

[Open the file](inputs/MVWD-IF-03_interface_spec_revF.docx) · Word document, 40 KB

Interface specification MVWD-IF-03, revision F, 17 November 2025

Moshassuck Valley Water District. Prepared by Wickenden Systems Group, Providence, RI.

| **Rev** | **Date**   | **By**      | **Change**                                                               |
|---------|------------|-------------|--------------------------------------------------------------------------|
| D       | 2024-09-30 | R. Crabtree | Codes INU and E3                                                         |
| E       | 2025-06-16 | R. Crabtree | Compound meter print rule (4.9)                                          |
| F       | 2025-11-17 | R. Crabtree | Check factors moved to mrx.ini; collection schedule updated for route 10 |

#### 1. Purpose

This document describes how meter reads from the fixed network are turned into the monthly billing import file. The work is done by MRX (Meter Read Exchange), a Python program supplied by Tidemark Utility Software and run on MVWD-APP2. MRX reads the meter master exported from Harbor CIS and the reads exported from the network head-end, and writes a billing file that is imported back into Harbor CIS. Where MRX and this document disagree, this document governs.

#### 2. Schedule

Bills are monthly. The close date is the last calendar day of the month. The head-end export is pulled at 06:00 local time on the first of the following month and holds the last three daily reads for each register, plus any handheld reads loaded on those days. MRX runs at 07:00. The network collects each route in a fixed local-time slot, all year round:

| **Route** | **Collected (local)** | **Route** | **Collected (local)** |
|-----------|-----------------------|-----------|-----------------------|
| 01        | 00:15 to 01:20        | 06        | 09:00 to 10:20        |
| 02        | 02:00 to 03:10        | 07        | 20:05 to 21:50        |
| 03        | 03:30 to 04:40        | 08        | 13:00 to 14:15        |
| 04        | 05:00 to 06:15        | 09        | 16:00 to 17:20        |
| 05        | 06:30 to 07:40        | 10        | 23:05 to 23:50        |

#### 3. Input files

##### 3.1 Meter master (CSV, one row per register)

| **Field**                    | **Meaning**                                                                                                |
|------------------------------|------------------------------------------------------------------------------------------------------------|
| ROUTE, SEQ                   | Route and walk order                                                                                       |
| ACCOUNT                      | 10 characters                                                                                              |
| SERVICE_ADDR, CLASS, SIZE    | Information only                                                                                           |
| STATUS                       | A active, I inactive (service on, not billed for use), R removed (ignored by MRX)                          |
| METER_NO, ENDPOINT_ID        | Meter now in service and its radio. MRX matches on METER_NO and REG                                        |
| REG                          | 1 for a single meter. A compound meter has two rows: 1 high flow, 2 low flow                               |
| DIALS                        | Digits on the register. It returns to zero after 10^DIALS units                                            |
| MULT, UOM                    | One register unit is MULT cubic feet (CF) or MULT gallons (GAL)                                            |
| PRIOR_READ, PRIOR_DATE       | Read and local date used on the last bill                                                                  |
| ADU                          | Average daily use, CCF per day, for this register                                                          |
| EST_CNT                      | Estimated bills in a row before this one                                                                   |
| XCHG_DATE, OLD_METER         | Filled only when the meter was exchanged since the last bill. PRIOR_READ then belongs to the removed meter |
| OLD_DIALS, OLD_MULT, OLD_UOM | Register details of the removed meter                                                                      |
| OLD_OUT, NEW_IN              | Final read of the removed meter and starting read of the new one                                           |

##### 3.2 Reads (CSV)

| **Field**               | **Meaning**                                                                        |
|-------------------------|------------------------------------------------------------------------------------|
| ROUTE, SEQ, ENDPOINT_ID | From the head-end                                                                  |
| METER_NO, REG           | Match to the meter master                                                          |
| READ                    | Register value in register units, leading zeros kept. Blank when collection failed |
| READ_TS                 | Time of read, UTC                                                                  |
| TYPE                    | A automatic, M handheld read by a technician, X collection failed                  |
| STAT                    | 00 normal, 04 leak, 10 tamper, 20 low battery, 99 no reply. Information only       |

The head-end sometimes sends a block of rows twice. Handheld reads are loaded at the end of the day and come last in the file.

#### 4. Processing rules

##### 4.1 Dates

All dates in the interface are local dates in the time zone set in mrx.ini. Read times are converted from UTC before any date is taken from them.

##### 4.2 Choosing the read

For each register, MRX uses the latest usable read dated after PRIOR_DATE and on or before the close date. A read is usable if its type is A or M and it has a value. A technician’s re-read later the same day therefore replaces the automatic read. Identical rows (same meter, register, time and value) count once.

##### 4.3 Usage

Usage is current read minus prior read in register units, times MULT, converted to CCF: cubic feet divided by 100, gallons divided by 748. For a compound meter the usage of the two registers is added. Each account gets one detail line.

##### 4.4 Register rollover

If the current read is lower than the prior read, usage is worked out as if the register had passed zero: 10^DIALS minus prior plus current. This is accepted if the result in CCF is no more than rollover_factor x ADU x days. Otherwise the line is written with zero usage, read code N and exception NEG. If either register of a compound meter is NEG, the whole line is NEG.

##### 4.5 Meter exchange

When XCHG_DATE is filled, usage is the removed meter’s use (PRIOR_READ to OLD_OUT, with the removed meter’s dials, multiplier and unit) plus the new meter’s use (NEW_IN to current read, with the new meter’s). The rollover rule applies to each part.

##### 4.6 Estimates

If any register has no usable read, the account is estimated: total ADU x days to the close date. The current read is left blank and the read code is E.

##### 4.7 Days

Days is the date of the register 1 read minus PRIOR_DATE. Estimated lines use the close date.

##### 4.8 Rounding

Usage is rounded once, half up, to 0.01 CCF, after all parts have been added. Exception checks use the rounded figure.

##### 4.9 Compound meters on the bill

The detail line shows the register 1 prior and current reads. The read code is M if either register used a handheld read.

#### 5. Billing file

Fixed width, CR LF line ends, named BILL_yyyymm.txt. One header, one detail line per account in master order, one trailer.

| **Record** | **Columns** | **Content**                                              |
|------------|-------------|----------------------------------------------------------|
| H          | 1           | H                                                        |
|            | 2-11        | MRX and version, left aligned                            |
|            | 12-17       | Cycle, yyyymm                                            |
|            | 18-25       | Close date, yyyymmdd                                     |
| D          | 1           | D                                                        |
|            | 2-11        | Account                                                  |
|            | 12-23       | Meter number, left aligned                               |
|            | 24-31       | Read date, yyyymmdd                                      |
|            | 32-40       | Prior read, zero filled                                  |
|            | 41-49       | Current read, zero filled, or blank                      |
|            | 50-52       | Days                                                     |
|            | 53-62       | Usage in CCF, zero filled, two decimals with point       |
|            | 63          | Read code: A, M, E or N                                  |
|            | 64-66       | Exception code or blank                                  |
| T          | 1           | T                                                        |
|            | 2-7         | Number of detail lines                                   |
|            | 8-19        | Total usage in CCF, zero filled, two decimals with point |

The trailer total is the sum of the usage figures printed on the detail lines. The Harbor CIS import checks both trailer figures and rejects the whole file if either one does not agree.

#### 6. Exceptions

A line carries one code at most. If several apply, the one highest in this list is used. Lines with a code are repeated in EXC_yyyymm.csv and held for review by Billing before the bill goes out.

| **Code** | **Set when**                                                              |
|----------|---------------------------------------------------------------------------|
| NEG      | Read is lower than the prior read and rule 4.4 does not accept a rollover |
| CMP      | One register of a compound meter has no usable read                       |
| E3       | Third or later estimate in a row (max_estimates)                          |
| EST      | Estimated                                                                 |
| INU      | Inactive account with usage                                               |
| ZRO      | Active account with zero usage                                            |
| HI       | Usage above hi_factor x ADU x days                                        |
| LO       | Usage below lo_factor x ADU x days                                        |

An inactive account is checked for INU only. Reads for a meter that is not on the master, as a current or removed meter, are listed in the exception file as UNK with no account.

## meter\_master\_202604.csv

[Open the file](inputs/meter_master_202604.csv) · CSV table, 43 KB

| ROUTE | SEQ | ACCOUNT | SERVICE\_ADDR | CLASS | STATUS | METER\_NO | ENDPOINT\_ID | SIZE | REG | DIALS | MULT | UOM | PRIOR\_READ | PRIOR\_DATE | ADU |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 01 | 0010 | 0302106-04 | 1027 Lonsdale Ave | RES | A | 50598765 | 1481929436 | 5/8 | 1 | 6 | 1 | CF | 057214 | 2026-03-31 | 0.217 |
| 01 | 0020 | 0302134-01 | 533 Lonsdale Ave | RES | A | N1823188 | 1480538367 | 5/8 | 1 | 7 | 1 | GAL | 0481227 | 2026-03-31 | 0.228 |
| 01 | 0030 | 0302160-04 | 1222 Lonsdale Ave | RES | A | 31345223 | 1482483815 | 1 | 1 | 7 | 1 | GAL | 1160724 | 2026-03-31 | 0.371 |
| 01 | 0040 | 0302182-02 | 53 Lonsdale Ave | COM | A | 58164137 | 1483312033 | 1.5 | 1 | 6 | 10 | CF | 097972 | 2026-03-31 | 1.965 |
| 01 | 0050 | 0302196-02 | 483 Lonsdale Ave | RES | A | N4012160 | 1486592116 | 5/8 | 1 | 7 | 1 | GAL | 0668462 | 2026-03-31 | 0.223 |
| 01 | 0060 | 0302209-02 | 1033 Lonsdale Ave | RES | A | 37753000 | 1483973627 | 1 | 1 | 7 | 1 | GAL | 0302462 | 2026-03-31 | 0.286 |
| 01 | 0070 | 0302213-04 | 209 Lonsdale Ave | RES | A | 66574558 | 1485870530 | 3/4 | 1 | 7 | 1 | GAL | 1054057 | 2026-03-31 | 0.244 |
| 01 | 0080 | 0302237-03 | 341 Lonsdale Ave | RES | A | 80277134 | 1485980705 | 5/8 | 1 | 5 | 10 | CF | 11488 | 2026-03-31 | 0.410 |
| 01 | 0090 | 0302255-01 | 533 Lonsdale Ave | COM | A | 75078396 | 1481668869 | 1 | 1 | 5 | 10 | CF | 11058 | 2026-03-31 | 0.634 |
| 01 | 0100 | 0302268-02 | 816 Lonsdale Ave | RES | A | 63238791 | 1481098654 | 5/8 | 1 | 5 | 10 | CF | 08250 | 2026-03-31 | 0.148 |
| 01 | 0110 | 0302271-01 | 1304 Lonsdale Ave | COM | A | 84649768 | 1487599523 | 1 | 1 | 5 | 10 | CF | 13268 | 2026-03-31 | 0.686 |
| 01 | 0120 | 0302284-01 | 633 Mill St | COM | A | N7779287 | 1488079221 | 1 | 1 | 6 | 1 | CF | 590141 | 2026-03-31 | 0.837 |
| 01 | 0130 | 0302288-01 | 429 Mill St | COM | A | N6754821 | 1487595124 | 1 | 1 | 7 | 1 | GAL | 0885258 | 2026-03-31 | 0.853 |
| 01 | 0140 | 0302291-01 | 332 Mill St | RES | A | 51762849 | 1485070724 | 5/8 | 1 | 6 | 10 | GAL | 084107 | 2026-03-31 | 0.371 |
| 01 | 0150 | 0302303-01 | 740 Mill St | RES | A | N7379732 | 1480900740 | 5/8 | 1 | 6 | 10 | GAL | 018910 | 2026-03-31 | 0.153 |
| 01 | 0160 | 0302308-01 | 76 Mill St | RES | A | 54219827 | 1484589200 | 3/4 | 1 | 5 | 10 | CF | 06477 | 2026-03-31 | 0.254 |
| 01 | 0170 | 0302312-03 | 516 Mill St | RES | A | 25594722 | 1487743057 | 5/8 | 1 | 6 | 10 | GAL | 051572 | 2026-03-31 | 0.406 |
| 01 | 0180 | 0302320-01 | 891 Mill St | RES | I | 78089171 | 1486555195 | 5/8 | 1 | 7 | 1 | GAL | 0634865 | 2026-03-31 | 0.000 |
| 01 | 0190 | 0302332-01 | 133 Mill St | RES | A | N3379145 | 1486135213 | 5/8 | 1 | 6 | 1 | CF | 025146 | 2026-03-31 | 0.401 |
| 01 | 0200 | 0302350-01 | 971 Mill St | RES | A | 58726919 | 1486043036 | 5/8 | 1 | 6 | 1 | CF | 042269 | 2026-03-31 | 0.408 |
| 01 | 0210 | 0302370-01 | 1392 Mill St | COM | A | 77236366 | 1488413058 | 1.5 | 1 | 6 | 10 | CF | 115403 | 2026-03-31 | 3.144 |
| 01 | 0220 | 0302398-01 | 351 Carter Ln | RES | A | 87286303 | 1482849792 | 5/8 | 1 | 6 | 10 | GAL | 093691 | 2026-03-31 | 0.227 |
| 01 | 0230 | 0302423-01 | 322 Carter Ln | RES | A | 21515058 | 1481925989 | 5/8 | 1 | 5 | 10 | CF | 06054 | 2026-03-31 | 0.183 |
| 01 | 0240 | 0302448-03 | 962 Carter Ln | COM | A | 29743556 | 1480280476 | 1.5 | 1 | 6 | 10 | GAL | 269502 | 2026-03-31 | 2.206 |
| 01 | 0250 | 0302453-01 | 861 Carter Ln | COM | A | N2442947 | 1484073699 | 2 | 1 | 5 | 10 | CF | 99519 | 2026-03-31 | 3.054 |
| 01 | 0260 | 0302475-01 | 289 Carter Ln | RES | A | 58347371 | 1480398485 | 5/8 | 1 | 6 | 1 | CF | 037851 | 2026-03-31 | 0.135 |
| 01 | 0270 | 0302496-01 | 717 Carter Ln | RES | A | 26838987 | 1483130892 | 5/8 | 1 | 6 | 1 | CF | 095721 | 2026-03-31 | 0.333 |
| 01 | 0280 | 0302510-01 | 1140 Carter Ln | RES | A | N8167177 | 1482207051 | 3/4 | 1 | 6 | 1 | CF | 091493 | 2026-03-31 | 0.130 |
| 01 | 0290 | 0302530-03 | 605 Carter Ln | COM | A | 53601760 | 1480401340 | 1 | 1 | 5 | 10 | CF | 29449 | 2026-03-31 | 1.006 |
| 01 | 0300 | 0302535-01 | 524 Carter Ln | COM | A | 61238877 | 1489696594 | 1.5 | 1 | 5 | 10 | CF | 22791 | 2026-03-31 | 2.733 |
| 01 | 0310 | 0302539-02 | 190 Carter Ln | RES | A | 72528670 | 1488151219 | 3/4 | 1 | 6 | 1 | CF | 084578 | 2026-03-31 | 0.237 |
| 01 | 0320 | 0302549-02 | 966 Broad St | COM | A | 40691911 | 1480529060 | 1 | 1 | 5 | 10 | CF | 21638 | 2026-03-31 | 0.868 |
| 01 | 0330 | 0302570-02 | 975 Broad St | RES | A | 71179142 | 1489970593 | 5/8 | 1 | 6 | 1 | CF | 058261 | 2026-03-31 | 0.209 |
| 01 | 0340 | 0302583-01 | 837 Broad St | RES | A | 70298627 | 1484632970 | 3/4 | 1 | 7 | 1 | GAL | 0611132 | 2026-03-31 | 0.384 |
| 01 | 0350 | 0302594-01 | 184 Broad St | RES | A | N4322497 | 1482741638 | 5/8 | 1 | 6 | 10 | GAL | 040454 | 2026-03-31 | 0.397 |
| 01 | 0360 | 0302609-03 | 1135 Broad St | RES | A | N4062503 | 1487074665 | 5/8 | 1 | 6 | 1 | CF | 101570 | 2026-03-31 | 0.187 |
| 01 | 0370 | 0302629-01 | 1025 Broad St | RES | A | N4652031 | 1483785276 | 3/4 | 1 | 6 | 1 | CF | 026060 | 2026-03-31 | 0.175 |
| 01 | 0380 | 0302647-01 | 856 Broad St | RES | A | N9382747 | 1480264696 | 5/8 | 1 | 5 | 10 | CF | 11283 | 2026-03-31 | 0.363 |
| 01 | 0390 | 0302662-03 | 759 Broad St | COM | A | N4932529 | 1480326825 | 1 | 1 | 6 | 1 | CF | 222505 | 2026-03-31 | 1.137 |
| 01 | 0400 | 0302678-01 | 1363 Broad St | RES | A | 52570784 | 1484697461 | 1 | 1 | 7 | 1 | GAL | 1170251 | 2026-03-31 | 0.225 |
| 01 | 0410 | 0302704-02 | 796 Broad St | COM | A | 82749682 | 1489803191 | 2 | 1 | 4 | 100 | CF | 5461 | 2026-03-31 | 6.023 |
| 02 | 0010 | 0302710-03 | 1387 Smithfield Ave | RES | A | N6578925 | 1489629922 | 5/8 | 1 | 7 | 1 | GAL | 0425534 | 2026-03-31 | 0.307 |
| 02 | 0020 | 0302714-03 | 698 Smithfield Ave | RES | A | 35045532 | 1485907401 | 3/4 | 1 | 5 | 10 | CF | 04955 | 2026-03-31 | 0.309 |
| 02 | 0030 | 0302733-01 | 692 Smithfield Ave | COM | A | N8458740 | 1488691441 | 1.5 | 1 | 4 | 100 | CF | 5900 | 2026-03-31 | 2.229 |
| 02 | 0040 | 0302760-02 | 1236 Smithfield Ave | RES | A | N2334161 | 1481745209 | 1 | 1 | 7 | 1 | GAL | 0449878 | 2026-03-31 | 0.370 |
| 02 | 0050 | 0302775-01 | 701 Smithfield Ave | RES | A | N3836395 | 1483669337 | 5/8 | 1 | 5 | 10 | CF | 07344 | 2026-03-31 | 0.164 |
| 02 | 0060 | 0302781-03 | 262 Smithfield Ave | RES | A | N1732080 | 1480181903 | 5/8 | 1 | 6 | 10 | GAL | 038466 | 2026-03-31 | 0.168 |
| 02 | 0075 | 0302791-01 | 24 Smithfield Ave | RES | A | 25616002 | 1485172523 | 3/4 | 1 | 6 | 10 | GAL | 055284 | 2026-03-31 | 0.253 |
| 02 | 0080 | 0302814-01 | 1277 Smithfield Ave | RES | A | 24675636 | 1481333331 | 5/8 | 1 | 5 | 10 | CF | 05625 | 2026-03-31 | 0.180 |
| 02 | 0090 | 0302825-01 | 274 Smithfield Ave | COM | A | 63978179 | 1489938362 | 1.5 | 1 | 6 | 1 | CF | 997521 | 2026-03-31 | 3.013 |
| 02 | 0100 | 0302830-01 | 627 Smithfield Ave | RES | A | N3610449 | 1481178336 | 5/8 | 1 | 6 | 10 | GAL | 113412 | 2026-03-31 | 0.350 |
| 02 | 0110 | 0302851-01 | 286 Smithfield Ave | RES | A | 57943659 | 1484608606 | 5/8 | 1 | 6 | 10 | GAL | 071103 | 2026-03-31 | 0.306 |
| 02 | 0120 | 0302864-02 | 1335 Smithfield Ave | RES | A | 43435208 | 1483411081 | 5/8 | 1 | 6 | 1 | CF | 034530 | 2026-03-31 | 0.376 |
| 02 | 0130 | 0302868-01 | 448 Smithfield Ave | RES | A | 58897510 | 1488150050 | 1 | 1 | 5 | 10 | CF | 05721 | 2026-03-31 | 0.172 |
| 02 | 0140 | 0302891-01 | 268 Grandview Ave | RES | I | 49322049 | 1480046459 | 3/4 | 1 | 5 | 10 | CF | 10500 | 2026-03-31 | 0.000 |
| 02 | 0150 | 0302896-01 | 681 Grandview Ave | RES | A | 79457630 | 1485313007 | 3/4 | 1 | 5 | 10 | CF | 12176 | 2026-03-31 | 0.405 |
| 02 | 0160 | 0302909-01 | 1287 Grandview Ave | RES | A | N8434358 | 1482397477 | 3/4 | 1 | 6 | 10 | GAL | 088203 | 2026-03-31 | 0.248 |
| 02 | 0170 | 0302921-02 | 1159 Grandview Ave | RES | A | N3997574 | 1483169797 | 5/8 | 1 | 5 | 10 | CF | 06210 | 2026-03-31 | 0.316 |
| 02 | 0180 | 0302939-01 | 835 Grandview Ave | RES | A | 50719933 | 1489992441 | 3/4 | 1 | 6 | 1 | CF | 041131 | 2026-03-31 | 0.400 |

… (346 more rows and more columns in the original file)

## mrx.ini

[Open the file](inputs/mrx.ini) · INI file, 1 KB

```
; MRX settings - Moshassuck Valley Water District
; last edited 2025-11-10  tmunoz (Tidemark) - 5.2.3 install

[district]
name = Moshassuck Valley Water District
code = MVWD
timezone = America/New_York

[checks]
hi_factor = 3.0
lo_factor = 0.20
rollover_factor = 3.0
max_estimates = 3

[files]
master = \\mvwd-app2\mrx\in\meter_master_%%(yyyymm)s.csv
reads = \\mvwd-app2\mrx\in\reads_%%(yyyymm)s.csv
bill = \\mvwd-app2\mrx\out\BILL_%%(yyyymm)s.txt
exceptions = \\mvwd-app2\mrx\out\EXC_%%(yyyymm)s.csv
```

## mrx\_5.2.3.py

[Open the file](inputs/mrx_5.2.3.py) · Python code, 8 KB

```
#!/usr/bin/env python3
# ---------------------------------------------------------------------------
# MRX - Meter Read Exchange                        Tidemark Utility Software
# Builds the billing import file from the meter master and the network reads.
#
# 5.2.0  2024-09-16  exception codes INU and E3 added
# 5.2.1  2025-01-27  UNK reads listed in exception file
# 5.2.2  2025-06-09  compound meters: register 1 reads printed on detail line
# 5.2.3  2025-11-03  ini file replaces command line factors
# ---------------------------------------------------------------------------
#
# python mrx_5.2.3.py --ini mrx.ini --master M.csv --reads R.csv
#        --close YYYY-MM-DD --out BILL.txt --exc EXC.csv

import argparse
import configparser
import csv
from collections import OrderedDict, defaultdict
from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP

VERSION = "5.2.3"

CENT = Decimal("0.01")
GAL_PER_CCF = Decimal(748)
CF_PER_CCF = Decimal(100)
MODULUS = {4: 10000, 5: 100000}


def rnd(x):
    return x.quantize(CENT, rounding=ROUND_HALF_UP)


def to_ccf(units, mult, uom):
    """register units -> CCF"""
    qty = Decimal(units) * Decimal(mult)
    if uom == "GAL":
        return qty / GAL_PER_CCF
    return qty / CF_PER_CCF


def parse_ts(txt):
    return datetime.strptime(txt, "%Y-%m-%dT%H:%M:%SZ")


def parse_day(txt):
    return datetime.strptime(txt, "%Y-%m-%d").date()


# --- load ------------------------------------------------------------------

def load_master(path):
    """account -> list of register rows, REG 1 first"""
    accts = OrderedDict()
    with open(path, newline="") as fh:
        for row in csv.DictReader(fh):
            if row["STATUS"] == "R":
                continue
            accts.setdefault(row["ACCOUNT"], []).append(row)
    for rows in accts.values():
        rows.sort(key=lambda r: r["REG"])
    return accts


def load_reads(path):
    """(meter, reg) -> list of read rows"""
    reads = defaultdict(list)
    with open(path, newline="") as fh:
        for row in csv.DictReader(fh):
            row["ts"] = parse_ts(row["READ_TS"])
            reads[(row["METER_NO"], row["REG"])].append(row)
    return reads


# --- calculation -----------------------------------------------------------

def pick_reads(rows, prior_day, close_day):
    """latest usable read in the period"""
    ok = [r for r in rows
          if r["TYPE"] in ("A", "M") and r["READ"].strip() != ""
          and prior_day < r["ts"].date() <= close_day]
    if not ok:
        return []
    last = max(r["ts"] for r in ok)
    return [r for r in ok if r["ts"] == last]


def span(prior, cur, dials, mult, uom, limit):
    """usage in CCF between two reads of one register; None = negative"""
    if cur >= prior:
        return rnd(to_ccf(cur, mult, uom)) - rnd(to_ccf(prior, mult, uom))
    units = MODULUS.get(dials, 100000) - prior + cur
    if units < 0:
        return None
    used = to_ccf(units, mult, uom)
    if used > limit:
        return None
    return rnd(used)


def register_usage(m, read, cfg):
    cur = int(read["READ"])
    prior = int(m["PRIOR_READ"])
    days = (read["ts"].date() - parse_day(m["PRIOR_DATE"])).days
    limit = cfg["rollover"] * Decimal(m["ADU"]) * days
    dials, mult, uom = int(m["DIALS"]), m["MULT"], m["UOM"]
    if not m["XCHG_DATE"]:
        return span(prior, cur, dials, mult, uom, limit)
    # meter exchanged during the period
    removed = span(prior, int(m["OLD_OUT"]), int(m["OLD_DIALS"]),
                   mult, uom, limit)
    new = span(int(m["NEW_IN"]), cur, dials, mult, uom, limit)
    if removed is None or new is None:
        return None
    return removed + new


def exception_code(status, usage, expected, cfg):
    if status == "I":
        return "INU" if usage > 0 else ""
    if usage == 0:
        return "ZRO"
    if usage > cfg["hi"] * expected:
        return "HI"
    if usage < cfg["lo"] * expected:
        return "LO"
    return ""


def build_lines(accts, reads, close_day, cfg):
    lines = []
    for acct, regs in accts.items():
        m1 = regs[0]
        prior_day = parse_day(m1["PRIOR_DATE"])
        adu = sum(Decimal(m["ADU"]) for m in regs)
        base = dict(acct=acct, meter=m1["METER_NO"],
                    prior=int(m1["PRIOR_READ"]))
        picked = [pick_reads(reads.get((m["METER_NO"], m["REG"]), []),
                             prior_day, close_day) for m in regs]

        if not all(picked):
            days = (close_day - prior_day).days
            if len(regs) > 1 and any(picked):
                code = "CMP"
            elif int(m1["EST_CNT"]) + 1 >= cfg["max_est"]:
                code = "E3"
            else:
                code = "EST"
            lines.append(dict(base, day=close_day, cur=None, days=days,
                              usage=rnd(adu * days), rc="E", exc=code))
            continue

        for i in range(max(len(p) for p in picked)):
            sel = [p[min(i, len(p) - 1)] for p in picked]
            day = sel[0]["ts"].date()
            days = (day - prior_day).days
            rc = "M" if any(r["TYPE"] == "M" for r in sel) else "A"
            parts = [register_usage(m, r, cfg) for m, r in zip(regs, sel)]
            if any(p is None for p in parts):
                usage, rc, code = Decimal("0.00"), "N", "NEG"
            else:
                usage = sum(parts)
                code = exception_code(m1["STATUS"], usage, adu * days, cfg)
            lines.append(dict(base, day=day, cur=int(sel[0]["READ"]),
                              days=days, usage=usage, rc=rc, exc=code))
    return lines


# --- output ----------------------------------------------------------------

def write_bill(path, lines, close_day):
    total = Decimal("0.00")
    with open(path, "w", newline="") as fh:
        fh.write("H%-10s%s%s\r\n" % ("MRX" + VERSION, close_day.strftime("%Y%m"),
                                     close_day.strftime("%Y%m%d")))
        for ln in lines:
            cur = "%09d" % ln["cur"] if ln["cur"] is not None else " " * 9
            fh.write("D%-10s%-12s%s%09d%s%03d%010.2f%s%-3s\r\n" % (
                ln["acct"], ln["meter"], ln["day"].strftime("%Y%m%d"),
                ln["prior"], cur, ln["days"], ln["usage"], ln["rc"], ln["exc"]))
            total += ln["usage"]
        fh.write("T%06d%012.2f\r\n" % (len(lines), total))


def write_exceptions(path, lines, accts, reads):
    known = set()
    for regs in accts.values():
        for m in regs:
            known.add(m["METER_NO"])
            if m["OLD_METER"]:
                known.add(m["OLD_METER"])
    with open(path, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["ACCOUNT", "METER_NO", "CODE", "DAYS", "USAGE_CCF"])
        for ln in lines:
            if ln["exc"]:
                w.writerow([ln["acct"], ln["meter"], ln["exc"], ln["days"],
                            "%.2f" % ln["usage"]])
        for meter in sorted({k[0] for k in reads} - known):
            w.writerow(["", meter, "UNK", "", ""])


def main():
    ap = argparse.ArgumentParser(description="MRX " + VERSION)
    for opt in ("ini", "master", "reads", "close", "out", "exc"):
        ap.add_argument("--" + opt, required=True)
    a = ap.parse_args()

    ini = configparser.ConfigParser()
    with open(a.ini) as fh:
        ini.read_file(fh)
    cfg = dict(hi=Decimal(ini["checks"]["hi_factor"]),
               lo=Decimal(ini["checks"]["lo_factor"]),
               rollover=Decimal(ini["checks"]["rollover_factor"]),
               max_est=int(ini["checks"]["max_estimates"]))

    close_day = parse_day(a.close)
    accts = load_master(a.master)
    reads = load_reads(a.reads)
    lines = build_lines(accts, reads, close_day, cfg)
    write_bill(a.out, lines, close_day)
    write_exceptions(a.exc, lines, accts, reads)
    print("MRX %s  close %s  accounts %d  detail lines %d"
          % (VERSION, close_day, len(accts), len(lines)))


if __name__ == "__main__":
    main()
```

## mrx\_5.2.4.py

[Open the file](inputs/mrx_5.2.4.py) · Python code, 8 KB

```
#!/usr/bin/env python3
# ---------------------------------------------------------------------------
# MRX - Meter Read Exchange                        Tidemark Utility Software
# Builds the billing import file from the meter master and the network reads.
#
# 5.2.0  2024-09-16  exception codes INU and E3 added
# 5.2.1  2025-01-27  UNK reads listed in exception file
# 5.2.2  2025-06-09  compound meters: register 1 reads printed on detail line
# 5.2.3  2025-11-03  ini file replaces command line factors
# 5.2.4  2026-05-06  hotfix: TUS-4471 4502 4518 4526 4533
# ---------------------------------------------------------------------------
#
# python mrx_5.2.4.py --ini mrx.ini --master M.csv --reads R.csv
#        --close YYYY-MM-DD --out BILL.txt --exc EXC.csv

import argparse
import configparser
import csv
from collections import OrderedDict, defaultdict
from datetime import datetime, timedelta
from decimal import Decimal, ROUND_HALF_UP

VERSION = "5.2.4"

CENT = Decimal("0.01")
GAL_PER_CCF = Decimal(748)
CF_PER_CCF = Decimal(100)
EASTERN = timedelta(hours=-4)


def rnd(x):
    return x.quantize(CENT, rounding=ROUND_HALF_UP)


def to_ccf(units, mult, uom):
    """register units -> CCF"""
    qty = Decimal(units) * Decimal(mult)
    if uom == "GAL":
        return qty / GAL_PER_CCF
    return qty / CF_PER_CCF


def parse_ts(txt):
    """head-end stamps are UTC, district runs on Eastern (TUS-4518)"""
    return datetime.strptime(txt, "%Y-%m-%dT%H:%M:%SZ") + EASTERN


def parse_day(txt):
    return datetime.strptime(txt, "%Y-%m-%d").date()


# --- load ------------------------------------------------------------------

def load_master(path):
    """account -> list of register rows, REG 1 first"""
    accts = OrderedDict()
    with open(path, newline="") as fh:
        for row in csv.DictReader(fh):
            if row["STATUS"] == "R":
                continue
            accts.setdefault(row["ACCOUNT"], []).append(row)
    for rows in accts.values():
        rows.sort(key=lambda r: r["REG"])
    return accts


def load_reads(path):
    """(meter, reg) -> list of read rows"""
    reads = defaultdict(list)
    seen = set()
    with open(path, newline="") as fh:
        for row in csv.DictReader(fh):
            row["ts"] = parse_ts(row["READ_TS"])
            key = (row["METER_NO"], row["REG"], row["ts"].date())
            if key in seen:         # TUS-4533
                continue
            seen.add(key)
            reads[(row["METER_NO"], row["REG"])].append(row)
    return reads


# --- calculation -----------------------------------------------------------

def pick_reads(rows, prior_day, close_day):
    """latest usable read in the period"""
    ok = [r for r in rows
          if r["TYPE"] in ("A", "M") and r["READ"].strip() != ""
          and prior_day < r["ts"].date() <= close_day]
    if not ok:
        return []
    last = max(r["ts"] for r in ok)
    return [r for r in ok if r["ts"] == last]


def span(prior, cur, dials, mult, uom, limit):
    """usage in CCF between two reads of one register; None = negative"""
    if cur >= prior:
        return to_ccf(cur - prior, mult, uom)
    used = to_ccf(10 ** dials - prior + cur, mult, uom)     # TUS-4471
    if used > limit:
        return None
    return used


def register_usage(m, read, cfg):
    cur = int(read["READ"])
    prior = int(m["PRIOR_READ"])
    days = (read["ts"].date() - parse_day(m["PRIOR_DATE"])).days
    limit = cfg["rollover"] * Decimal(m["ADU"]) * days
    dials, mult, uom = int(m["DIALS"]), m["MULT"], m["UOM"]
    if not m["XCHG_DATE"]:
        return span(prior, cur, dials, mult, uom, limit)
    # meter exchanged during the period
    removed = span(prior, int(m["OLD_OUT"]), int(m["OLD_DIALS"]),
                   m["OLD_MULT"], m["OLD_UOM"], limit)      # TUS-4526
    new = span(int(m["NEW_IN"]), cur, dials, mult, uom, limit)
    if removed is None or new is None:
        return None
    return removed + new


def exception_code(status, usage, expected, cfg):
    if status == "I":
        return "INU" if usage > 0 else ""
    if usage == 0:
        return "ZRO"
    if usage > cfg["hi"] * expected:
        return "HI"
    if usage < cfg["lo"] * expected:
        return "LO"
    return ""


def build_lines(accts, reads, close_day, cfg):
    lines = []
    for acct, regs in accts.items():
        m1 = regs[0]
        prior_day = parse_day(m1["PRIOR_DATE"])
        adu = sum(Decimal(m["ADU"]) for m in regs)
        base = dict(acct=acct, meter=m1["METER_NO"],
                    prior=int(m1["PRIOR_READ"]))
        picked = [pick_reads(reads.get((m["METER_NO"], m["REG"]), []),
                             prior_day, close_day) for m in regs]

        if not all(picked):
            days = (close_day - prior_day).days
            if len(regs) > 1 and any(picked):
                code = "CMP"
            elif int(m1["EST_CNT"]) + 1 >= cfg["max_est"]:
                code = "E3"
            else:
                code = "EST"
            lines.append(dict(base, day=close_day, cur=None, days=days,
                              usage=adu * days, rc="E", exc=code))
            continue

        for i in range(max(len(p) for p in picked)):
            sel = [p[min(i, len(p) - 1)] for p in picked]
            day = sel[0]["ts"].date()
            days = (day - prior_day).days
            rc = "M" if any(r["TYPE"] == "M" for r in sel) else "A"
            parts = [register_usage(m, r, cfg) for m, r in zip(regs, sel)]
            if any(p is None for p in parts):
                usage, rc, code = Decimal("0.00"), "N", "NEG"
            else:
                usage = sum(parts)
                code = exception_code(m1["STATUS"], rnd(usage), adu * days, cfg)
            lines.append(dict(base, day=day, cur=int(sel[0]["READ"]),
                              days=days, usage=usage, rc=rc, exc=code))
    return lines


# --- output ----------------------------------------------------------------

def write_bill(path, lines, close_day):
    total = Decimal("0.00")
    with open(path, "w", newline="") as fh:
        fh.write("H%-10s%s%s\r\n" % ("MRX" + VERSION, close_day.strftime("%Y%m"),
                                     close_day.strftime("%Y%m%d")))
        for ln in lines:
            cur = "%09d" % ln["cur"] if ln["cur"] is not None else " " * 9
            fh.write("D%-10s%-12s%s%09d%s%03d%010.2f%s%-3s\r\n" % (
                ln["acct"], ln["meter"], ln["day"].strftime("%Y%m%d"),
                ln["prior"], cur, ln["days"], rnd(ln["usage"]), ln["rc"], ln["exc"]))
            total += ln["usage"]
        fh.write("T%06d%012.2f\r\n" % (len(lines), rnd(total)))


def write_exceptions(path, lines, accts, reads):
    known = set()
    for regs in accts.values():
        for m in regs:
            known.add(m["METER_NO"])
            if m["OLD_METER"]:
                known.add(m["OLD_METER"])
    with open(path, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["ACCOUNT", "METER_NO", "CODE", "DAYS", "USAGE_CCF"])
        for ln in lines:
            if ln["exc"]:
                w.writerow([ln["acct"], ln["meter"], ln["exc"], ln["days"],
                            "%.2f" % rnd(ln["usage"])])
        for meter in sorted({k[0] for k in reads} - known):
            w.writerow(["", meter, "UNK", "", ""])


def main():
    ap = argparse.ArgumentParser(description="MRX " + VERSION)
    for opt in ("ini", "master", "reads", "close", "out", "exc"):
        ap.add_argument("--" + opt, required=True)
    a = ap.parse_args()

    ini = configparser.ConfigParser()
    with open(a.ini) as fh:
        ini.read_file(fh)
    cfg = dict(hi=Decimal(ini["checks"]["hi_factor"]),
               lo=Decimal(ini["checks"]["lo_factor"]),
               rollover=Decimal(ini["checks"]["rollover_factor"]),
               max_est=int(ini["checks"]["max_estimates"]))

    close_day = parse_day(a.close)
    accts = load_master(a.master)
    reads = load_reads(a.reads)
    lines = build_lines(accts, reads, close_day, cfg)
    write_bill(a.out, lines, close_day)
    write_exceptions(a.exc, lines, accts, reads)
    print("MRX %s  close %s  accounts %d  detail lines %d"
          % (VERSION, close_day, len(accts), len(lines)))


if __name__ == "__main__":
    main()
```

## reads\_202604.csv

[Open the file](inputs/reads_202604.csv) · CSV table, 78 KB

| ROUTE | SEQ | ENDPOINT\_ID | METER\_NO | REG | READ | READ\_TS | TYPE | STAT |
|---|---|---|---|---|---|---|---|---|
| 01 | 0010 | 1481929436 | 50598765 | 1 | 057892 | 2026-04-28T04:16:51Z | A | 00 |
| 01 | 0010 | 1481929436 | 50598765 | 1 | 057916 | 2026-04-29T04:16:51Z | A | 00 |
| 01 | 0010 | 1481929436 | 50598765 | 1 | 057941 | 2026-04-30T04:16:51Z | A | 00 |
| 01 | 0020 | 1480538367 | N1823188 | 1 | 0486207 | 2026-04-28T04:18:00Z | A | 00 |
| 01 | 0020 | 1480538367 | N1823188 | 1 | 0486384 | 2026-04-29T04:18:00Z | A | 00 |
| 01 | 0020 | 1480538367 | N1823188 | 1 | 0486562 | 2026-04-30T04:18:00Z | A | 00 |
| 01 | 0030 | 1482483815 | 31345223 | 1 | 1168895 | 2026-04-28T04:19:34Z | A | 00 |
| 01 | 0030 | 1482483815 | 31345223 | 1 | 1169187 | 2026-04-29T04:19:34Z | A | 00 |
| 01 | 0030 | 1482483815 | 31345223 | 1 | 1169479 | 2026-04-30T04:19:34Z | A | 00 |
| 01 | 0040 | 1483312033 | 58164137 | 1 | 098461 | 2026-04-28T04:21:20Z | A | 00 |
| 01 | 0040 | 1483312033 | 58164137 | 1 | 098479 | 2026-04-29T04:21:20Z | A | 00 |
| 01 | 0040 | 1483312033 | 58164137 | 1 | 098496 | 2026-04-30T04:21:20Z | A | 00 |
| 01 | 0050 | 1486592116 | N4012160 | 1 |   | 2026-04-28T04:22:43Z | X | 99 |
| 01 | 0050 | 1486592116 | N4012160 | 1 |   | 2026-04-29T04:22:43Z | X | 99 |
| 01 | 0050 | 1486592116 | N4012160 | 1 |   | 2026-04-30T04:22:43Z | X | 99 |
| 01 | 0060 | 1483973627 | 37753000 | 1 | 0308006 | 2026-04-28T04:24:27Z | A | 04 |
| 01 | 0060 | 1483973627 | 37753000 | 1 | 0308205 | 2026-04-29T04:24:27Z | A | 04 |
| 01 | 0060 | 1483973627 | 37753000 | 1 | 0308402 | 2026-04-30T04:24:27Z | A | 04 |
| 01 | 0070 | 1485870530 | 66574558 | 1 | 1059801 | 2026-04-28T04:25:44Z | A | 00 |
| 01 | 0070 | 1485870530 | 66574558 | 1 | 1060006 | 2026-04-29T04:25:44Z | A | 00 |
| 01 | 0070 | 1485870530 | 66574558 | 1 | 1060211 | 2026-04-30T04:25:44Z | A | 00 |
| 01 | 0080 | 1485980705 | 80277134 | 1 | 11620 | 2026-04-28T04:27:37Z | A | 00 |
| 01 | 0080 | 1485980705 | 80277134 | 1 | 11625 | 2026-04-29T04:27:37Z | A | 00 |
| 01 | 0080 | 1485980705 | 80277134 | 1 | 11630 | 2026-04-30T04:27:37Z | A | 00 |
| 01 | 0090 | 1481668869 | 75078396 | 1 | 11232 | 2026-04-28T04:28:35Z | A | 04 |
| 01 | 0090 | 1481668869 | 75078396 | 1 | 11237 | 2026-04-29T04:28:35Z | A | 04 |
| 01 | 0090 | 1481668869 | 75078396 | 1 | 11244 | 2026-04-30T04:28:35Z | A | 04 |
| 01 | 0100 | 1481098654 | 63238791 | 1 | 08279 | 2026-04-28T04:30:05Z | A | 00 |
| 01 | 0100 | 1481098654 | 63238791 | 1 | 08280 | 2026-04-29T04:30:05Z | A | 00 |
| 01 | 0100 | 1481098654 | 63238791 | 1 | 08281 | 2026-04-30T04:30:05Z | A | 00 |
| 01 | 0110 | 1487599523 | 84649768 | 1 | 13528 | 2026-04-28T04:32:09Z | A | 00 |
| 01 | 0110 | 1487599523 | 84649768 | 1 | 13537 | 2026-04-29T04:32:09Z | A | 00 |
| 01 | 0110 | 1487599523 | 84649768 | 1 | 13547 | 2026-04-30T04:32:09Z | A | 00 |
| 01 | 0120 | 1488079221 | N7779287 | 1 | 001255 | 2026-04-28T04:33:24Z | A | 00 |
| 01 | 0120 | 1488079221 | N7779287 | 1 | 001330 | 2026-04-29T04:33:24Z | A | 00 |
| 01 | 0120 | 1488079221 | N7779287 | 1 | 001403 | 2026-04-30T04:33:24Z | A | 00 |
| 01 | 0130 | 1487595124 | N6754821 | 1 | 0901139 | 2026-04-28T04:35:10Z | A | 20 |
| 01 | 0130 | 1487595124 | N6754821 | 1 | 0901706 | 2026-04-29T04:35:10Z | A | 20 |
| 01 | 0130 | 1487595124 | N6754821 | 1 | 0902272 | 2026-04-30T04:35:10Z | A | 20 |
| 01 | 0140 | 1485070724 | 51762849 | 1 | 084935 | 2026-04-28T04:36:52Z | A | 00 |
| 01 | 0140 | 1485070724 | 51762849 | 1 | 084964 | 2026-04-29T04:36:52Z | A | 00 |
| 01 | 0140 | 1485070724 | 51762849 | 1 | 084993 | 2026-04-30T04:36:52Z | A | 00 |
| 01 | 0150 | 1480900740 | N7379732 | 1 | 019244 | 2026-04-28T04:38:27Z | A | 00 |
| 01 | 0150 | 1480900740 | N7379732 | 1 | 019256 | 2026-04-29T04:38:27Z | A | 00 |
| 01 | 0150 | 1480900740 | N7379732 | 1 | 019268 | 2026-04-30T04:38:27Z | A | 00 |
| 01 | 0160 | 1484589200 | 54219827 | 1 | 06552 | 2026-04-28T04:39:04Z | A | 00 |
| 01 | 0160 | 1484589200 | 54219827 | 1 | 06554 | 2026-04-29T04:39:04Z | A | 00 |
| 01 | 0160 | 1484589200 | 54219827 | 1 | 06557 | 2026-04-30T04:39:04Z | A | 00 |
| 01 | 0170 | 1487743057 | 25594722 | 1 | 052555 | 2026-04-28T04:41:24Z | A | 00 |
| 01 | 0170 | 1487743057 | 25594722 | 1 | 052589 | 2026-04-29T04:41:24Z | A | 00 |
| 01 | 0170 | 1487743057 | 25594722 | 1 | 052625 | 2026-04-30T04:41:24Z | A | 00 |
| 01 | 0180 | 1486555195 | 78089171 | 1 | 0636822 | 2026-04-28T04:42:14Z | A | 00 |
| 01 | 0180 | 1486555195 | 78089171 | 1 | 0636892 | 2026-04-29T04:42:14Z | A | 00 |
| 01 | 0180 | 1486555195 | 78089171 | 1 | 0636962 | 2026-04-30T04:42:14Z | A | 00 |
| 01 | 0190 | 1486135213 | N3379145 | 1 | 026535 | 2026-04-28T04:44:29Z | A | 04 |
| 01 | 0190 | 1486135213 | N3379145 | 1 | 026585 | 2026-04-29T04:44:29Z | A | 04 |
| 01 | 0190 | 1486135213 | N3379145 | 1 | 026635 | 2026-04-30T04:44:29Z | A | 04 |
| 01 | 0200 | 1486043036 | 58726919 | 1 | 043338 | 2026-04-28T04:45:28Z | A | 00 |
| 01 | 0200 | 1486043036 | 58726919 | 1 | 043376 | 2026-04-29T04:45:28Z | A | 00 |

… (1,196 more rows in the original file)
