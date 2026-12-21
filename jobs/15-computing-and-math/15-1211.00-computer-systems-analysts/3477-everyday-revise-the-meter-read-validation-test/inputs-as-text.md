# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FS-214\_Meter\_Read\_Validation\_v2.0.pdf

[Open the file](inputs/FS-214_Meter_Read_Validation_v2.0.pdf) · PDF, 145 KB

```
--- page 1 of 5 ---
FS-214  Meter Read Validation  |  Version 2.0  |  Approved
Tiber Creek Gas Light Company
FS-214  Meter Read Validation (MRV)
Functional specification, version 2.0, for CIS Release 27.1
Item
Detail
Author
Carl Diaz, Customer Systems
Business owner
Svetlana Murray, Director, Meter Reading and Billing
Status
Approved December 4, 2026
Replaces
Version 1.0, October 2024
Release
CIS 27.1, production install January 16, 2027
1  Purpose
MRV is the nightly batch job (MRVN010) that checks every meter read before it can be billed. It accepts the read, 
holds it for the exceptions desk, estimates usage when there is no read, or rejects the record. This version states 
all MRV rules as they will stand after Release 27.1. Rules marked CHANGED or NEW differ from version 1.0. All 
others are as they run today.
MRV handles the Residential (RES) and General Service (GS) rate classes. Large Volume meters are read through 
the interval data system and never reach MRV.
2  Changes in Release 27.1
CR
Requirement
Version 1.0
Version 2.0
CR-1187
MRV-11, MRV-15
One pair of limits for both classes: high 
250%, low 40% of expected usage. Report 
shows code and usage only.
Limits set by rate class. RES: high 200%, low 
50%. GS: high 300%, low 40%. Report also 
shows expected usage and the limits applied.
CR-1195
MRV-18
Percentage limits applied at every usage 
level.
When expected usage is under 10 CCF, a 
fixed cap of 20 CCF replaces the percentage 
limits.
CR-1199
MRV-14
Up to 3 estimates in a row.
Up to 2 estimates in a row.
CR-1204
MRV-07
Read below previous is a rollover if the 
previous read is at or above 90% of dial 
capacity.
Read below previous is a rollover if the usage 
it gives is within the high limit. The 90% test 
is removed.
CR-1210
MRV-08
Any usage on an inactive account is held.
Usage of up to 2 CCF on an inactive account 
is accepted.
3  Order of processing
Records are processed in file sequence. For each record MRV works down this list and stops at the first rule that 
gives a disposition. A record gets one disposition code only.
1.
Meter on file (MRV-01), read value (MRV-02), read date (MRV-03), duplicate (MRV-04).
2.
No read and a trouble code: estimate (MRV-13, MRV-14).
3.
Inactive account (MRV-08).
4.
Active account: usage and rollover (MRV-06, MRV-07), zero usage (MRV-09), then the limits (MRV-11 or 
MRV-18).
Tiber Creek Gas Light Company, Customer Systems    Page 1 of 5

--- page 2 of 5 ---
FS-214  Meter Read Validation  |  Version 2.0  |  Approved
5.
Anything left is accepted (MRV-12).
4  Requirements
MRV-01  Meter on file
A record whose meter number is not in the meter master is rejected, code R01.
MRV-02  Read value
A record is rejected, code R04, if the read: (a) holds anything other than digits; (b) has more digits than the 
meter has dials; or (c) is blank and there is no trouble code. A read with fewer digits than the dials is treated as 
having leading zeros.
MRV-03  Read date
A record is rejected, code R03, if the read date is (a) later than the business date, or (b) the same as or earlier 
than the previous read date on the account.
MRV-04  Duplicate
The second and any later record for a meter in the same file is rejected, code R02. The first is processed 
normally.
MRV-05  One code per record
A record that breaks more than one rule gets the code of the first rule it meets in the order in section 3.
MRV-06  Usage
Usage in CCF is the current read less the previous read on the account.
MRV-07  Rollover   [CHANGED, CR-1204]
For an active account, when the current read is below the previous read, MRV works out rollover usage: 10,000 
for a four-dial meter or 100,000 for a five-dial meter, less the previous read, plus the current read. If rollover 
usage is at or under the high limit for the record (MRV-11 or MRV-18), it is taken as the usage and processing 
continues; if accepted, the code is A05. If rollover usage is over the high limit, the record is held, code H10.
MRV-08  Inactive account   [CHANGED, CR-1210]
Usage of 0, 1 or 2 CCF on an inactive account is accepted, code A00. Usage over 2 CCF is held, code H40. A read 
below the previous read is held, code H10; there is no rollover test. Expected usage and limits are not worked 
out for inactive accounts.
The route upload drops no-read records for inactive accounts, so MRV never estimates them.
MRV-09  Zero usage
Usage of 0 on an active account is held, code H30, whatever the expected usage.
MRV-10  Expected usage
Expected usage = base load x days + heat factor x degree days, rounded to a whole CCF, half up.
Tiber Creek Gas Light Company, Customer Systems    Page 2 of 5

--- page 3 of 5 ---
FS-214  Meter Read Validation  |  Version 2.0  |  Approved
Days is the read date less the previous read date. Degree days is the sum of the daily heating degree days from 
the day after the previous read date through the read date. Base load (CCF per day) and heat factor (CCF per 
degree day) are held on the meter.
MRV-11  High and low limits   [CHANGED, CR-1187]
High limit and low limit are percentages of expected usage by rate class (section 6), each rounded to a whole 
CCF, half up. Usage over the high limit is held, code H20. Usage under the low limit is held, code H21. Usage 
equal to a limit passes.
MRV-12  Accepted read
An accepted record is coded A00, or A05 after a rollover. The read and read date become the previous read and 
date on the account, read type is set to A, and the count of estimates in a row goes to 0.
MRV-13  Estimate
When the read is blank and there is a trouble code, MRV takes expected usage as the usage, code E00. The 
previous read plus the usage becomes the new previous read (it wraps if it passes the top of the dials), with the 
record’s read date. Read type is set to E and the count of estimates in a row goes up by 1.
MRV-14  Limit on estimates   [CHANGED, CR-1199]
If the account already has 2 or more estimates in a row, no further estimate is made. The record is held, code 
H50, and the account needs an actual read.
MRV-15  Report MRVR020   [CHANGED, CR-1187]
The report prints one line per record: file sequence, meter, code, usage, expected, low limit, high limit. It is 
sorted by meter, then file sequence. Section 8 sets out which columns are blank for which codes.
MRV-16  Worklist
Each held record (codes starting H) creates one item on the exceptions worklist, screen WKLS, showing the 
meter and the code. The account’s previous read, date, type and estimate count are not changed. Rejected 
records change nothing on the account and do not go to the worklist.
MRV-17  Control totals
The last page of MRVR020 prints records read, accepted, estimated, held and rejected. Records read equals the 
sum of the other four.
MRV-18  Low-usage accounts   [NEW, CR-1195]
When expected usage, after rounding, is under 10 CCF, the percentage limits are not used. The high limit is 20 
CCF and there is no low limit. Usage over 20 CCF is held, code H20. The zero usage rule (MRV-09) still applies.
5  Codes
Code
Meaning
Disposition
A00
Accepted
Accepted
A05
Accepted, dials rolled over
Accepted
E00
Estimated
Estimated
H10
Read below previous read
Held
Tiber Creek Gas Light Company, Customer Systems    Page 3 of 5

--- page 4 of 5 ---
FS-214  Meter Read Validation  |  Version 2.0  |  Approved
Code
Meaning
Disposition
H20
Usage over high limit
Held
H21
Usage under low limit
Held
H30
Zero usage on active account
Held
H40
Usage on inactive account
Held
H50
Estimate limit reached, actual read needed
Held
R01
Meter not on file
Rejected
R02
Duplicate record in file
Rejected
R03
Read date not valid
Rejected
R04
Read value not valid
Rejected
6  Parameters
Held on screen MRVP. Values after Release 27.1:
Parameter
Description
v1.0
v2.0
HI-PCT-RES
High limit, Residential
250
200
LO-PCT-RES
Low limit, Residential
40
50
HI-PCT-GS
High limit, General Service
250
300
LO-PCT-GS
Low limit, General Service
40
40
LOW-EXP
Expected usage below which the fixed cap applies, CCF
none
10
LOW-CAP
Fixed cap for low-usage accounts, CCF
none
20
EST-MAX
Estimates allowed in a row
3
2
INACT-TOL
Usage accepted on an inactive account, CCF
0
2
ROLL-PCT
Rollover test, percent of dial capacity
90
removed
7  Read file layout
Comma-separated text, one record per line, no column headings. The file has one header, the detail records, and 
one trailer. MRVN010 will not start if the environment code or the trailer count is wrong.
Record
Field
Format and content
Header
Record type
H
File ID
MRV-IN
Environment
PRD, QA1 or QA2
Business date
YYYYMMDD
Detail
Record type
D
Sequence
4 digits, from 0001, no gaps
Route
4 digits
Meter number
7 digits
Read date
YYYYMMDD
Read
Up to 5 characters, or blank
Source
A = automated, M = manual
Trouble code
Blank, or NA no access, DG dog, CV meter covered, DD dial damaged. Manual 
records only. A trouble code sent with a read is kept for information and does 
not affect validation.
Trailer
Record type
T
Tiber Creek Gas Light Company, Customer Systems    Page 4 of 5

--- page 5 of 5 ---
FS-214  Meter Read Validation  |  Version 2.0  |  Approved
Record
Field
Format and content
Detail count
4 digits, number of D records
The route on a detail record is for reporting only. MRV does not validate it.
8  Report columns by code
Record
Usage
Expected
Low limit
High limit
Active account: A00, A05, H20, H21, H30
Usage
Printed
Printed, or blank if 
MRV-18 applied
Printed
Active account: H10
Current less previous, 
printed as a negative
Printed
Printed, or blank if 
MRV-18 applied
Printed
Inactive account: A00, H10, H40
Current less previous
Blank
Blank
Blank
E00
Estimated usage
Printed
Blank
Blank
H50
Blank
Printed
Blank
Blank
R01 to R04
Blank
Blank
Blank
Blank
9  Worked example
Residential meter, four dials, active. Previous read 4212 on October 14, 2026. Read date November 13, 2026. 
Base load 0.520, heat factor 0.1550.

Days: 30. Degree days October 15 through November 13: 371.

Expected: 0.520 x 30 + 0.1550 x 371 = 15.600 + 57.505 = 73.105, which rounds to 73 CCF.

High limit: 200% of 73 = 146. Low limit: 50% of 73 = 36.5, which rounds to 37.

Read 4358 gives usage of 146: accepted, A00. Read 4359 gives 147: held, H20. Read 4249 gives 37: accepted. 
Read 4248 gives 36: held, H21.
10  Version history
Version
Date
Author
Change
1.0
10/21/2024
Carl Diaz
First issue, MRV moved from the mainframe to CIS
1.1 draft
11/06/2026
Carl Diaz
CR-1187, CR-1199, CR-1204, CR-1210 for review
2.0
12/04/2026
Carl Diaz
Added CR-1195 as MRV-18. Approved by S. Murray
Tiber Creek Gas Light Company, Customer Systems    Page 5 of 5
```

## QA2\_meter\_test\_bed\_2026-11-20.xlsx

[Open the file](inputs/QA2_meter_test_bed_2026-11-20.xlsx) · Excel workbook, 14 KB

**Sheet: Environment**

| QA2 meter test bed, restore set of November 20, 2026 |   |
|---|---|
| Item | Detail |
| Environment | CIS QA2. QA1 was retired September 30, 2026. |
| Release level | 27.1 build 3 goes on by January 4, 2027. Currently 26.2. |
| Parameters | The 27.1 install script sets the new MRVP values. The restore job does not touch them. |
| Business date | November 18, 2026. Fixed. The restore job sets it on screen SYSP. |
| Restore job | QA2MRVRS. Scheduler &gt; On Demand &gt; CIS-QA2. Testers can submit it themselves. About 20 minutes, ends with return code 0. |
| What the restore does | Puts all meters on the Meters sheet back to the values shown, clears the WKLS worklist and empties the input folder. |
| Input folder | \\\\cisqa2\\mrv\\in   The job takes whatever .csv is in the folder. Keep one file in it at a time. |
| MRV job | MRVN010. Scheduler &gt; On Demand &gt; CIS-QA2. About 5 minutes. Return code 0 is a good run. Return code 16 means the file was refused and nothing was posted. |
| Report | MRVR020. \\\\cisqa2\\reports\\MRVR020, PDF named with the run date and time. |
| Screens | SYSP system date, MRVP parameters, MTRI meter inquiry (previous read, date, type, estimates in a row), WKLS worklist |
| Access | CIS role QA-MTR in QA2. Justin Burton has it. Linda Rodriguez requested December 9, in place by January 4. |
| Degree days | Loaded for October 1 through November 18, 2026. Expected usage cannot be worked out past November 18. |
| Reserved meters | Meters marked TP-BIL-02 belong to the billing test. Please leave them out of other files. |
| Contact | Jerry Knight, QA Environments, ext. 4417 |

**Sheet: Routes**

| Route | Area | Previous read date | Scheduled read date |
|---|---|---|---|
| 0412 | Petworth | 2026-10-15 | 2026-11-16 |
| 0418 | Brookland | 2026-10-16 | 2026-11-17 |
| 0533 | Capitol Hill | 2026-10-19 | 2026-11-18 |

**Sheet: Meters**

| Route | Meter | Rate class | Account status | Meter size | Dials | Previous read | Previous read date | Previous read type | Estimates in a row | Base load<br>(CCF/day) | Heat factor<br>(CCF/degree day) | Reserved for |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0412 | 4116620 | RES | Active | 250 | 4 | 5354 | 2026-10-15 | A | 0 | 0.739 | 0.2038 |   |
| 0412 | 4122704 | RES | Active | 250 | 4 | 7763 | 2026-10-15 | E | 1 | 0.533 | 0.2011 |   |
| 0412 | 4123275 | RES | Active | 250 | 5 | 1586 | 2026-10-15 | A | 0 | 0.847 | 0.1793 |   |
| 0412 | 4129917 | RES | Active | 250 | 4 | 4787 | 2026-10-15 | E | 3 | 0.753 | 0.1121 |   |
| 0412 | 4135223 | RES | Active | 250 | 4 | 7915 | 2026-10-15 | E | 3 | 0.649 | 0.1698 |   |
| 0412 | 4142298 | RES | Active | 250 | 4 | 2507 | 2026-10-15 | E | 1 | 0.579 | 0.1904 |   |
| 0412 | 4143432 | RES | Inactive | 250 | 4 | 2417 | 2026-10-15 | A | 0 | 0.812 | 0.1501 |   |
| 0412 | 4156845 | RES | Active | 250 | 4 | 7955 | 2026-10-15 | A | 0 | 0.416 | 0.1023 | TP-BIL-02 |
| 0412 | 4160595 | RES | Active | 250 | 4 | 6764 | 2026-10-15 | A | 0 | 0.933 | 0.1707 |   |
| 0412 | 4161645 | RES | Active | 425 | 4 | 8266 | 2026-10-15 | A | 0 | 0.782 | 0.1086 |   |
| 0412 | 4162330 | RES | Active | 250 | 4 | 9962 | 2026-10-15 | A | 0 | 0.624 | 0.2033 |   |
| 0412 | 4162857 | RES | Active | 250 | 4 | 3543 | 2026-10-15 | A | 0 | 0.34 | 0 |   |
| 0412 | 4166750 | RES | Active | 250 | 4 | 8140 | 2026-10-15 | A | 0 | 0.693 | 0.1794 |   |
| 0412 | 4170772 | RES | Active | 250 | 4 | 786 | 2026-10-15 | A | 0 | 0.28 | 0 |   |
| 0412 | 4173391 | RES | Inactive | 250 | 4 | 4224 | 2026-10-15 | A | 0 | 0.536 | 0.1282 |   |
| 0412 | 4176044 | RES | Active | 250 | 4 | 3613 | 2026-10-15 | A | 0 | 0.528 | 0.1401 |   |
| 0412 | 4178276 | RES | Active | 250 | 4 | 2885 | 2026-10-15 | A | 0 | 0.692 | 0.2194 | TP-BIL-02 |
| 0412 | 4180540 | RES | Active | 250 | 4 | 1288 | 2026-10-15 | A | 0 | 0.31 | 0 |   |
| 0412 | 4189618 | RES | Active | 250 | 4 | 3965 | 2026-10-15 | A | 0 | 0.25 | 0 |   |
| 0412 | 4193368 | RES | Active | 250 | 4 | 5084 | 2026-10-15 | A | 0 | 0.843 | 0.2139 |   |
| 0412 | 6214877 | GS | Active | 1000 | 4 | 1969 | 2026-10-15 | A | 0 | 8.181 | 1.5417 |   |
| 0412 | 6227026 | GS | Active | 3M | 5 | 67342 | 2026-10-15 | A | 0 | 15.735 | 2.0567 |   |
| 0412 | 6235888 | GS | Inactive | 800 | 4 | 8346 | 2026-10-15 | A | 0 | 4.1 | 0.52 |   |
| 0412 | 6248000 | GS | Active | 3M | 5 | 19612 | 2026-10-15 | A | 0 | 14.598 | 2.1305 |   |
| 0412 | 6264205 | GS | Active | 3M | 5 | 27479 | 2026-10-15 | A | 0 | 18.588 | 1.5733 |   |
| 0412 | 6271872 | GS | Active | 800 | 5 | 23417 | 2026-10-15 | E | 1 | 8.3 | 0.91 |   |
| 0412 | 6276066 | GS | Active | 1000 | 4 | 4915 | 2026-10-15 | A | 0 | 6.443 | 0.4579 |   |
| 0412 | 6293619 | GS | Active | 800 | 4 | 8716 | 2026-10-15 | A | 0 | 9.85 | 1.142 |   |
| 0412 | 6296730 | GS | Active | 1000 | 4 | 2547 | 2026-10-15 | A | 0 | 6.653 | 1.0493 |   |
| 0418 | 4111837 | RES | Inactive | 250 | 4 | 8177 | 2026-10-16 | A | 0 | 0.461 | 0.1854 |   |
| 0418 | 4117833 | RES | Active | 250 | 4 | 8165 | 2026-10-16 | A | 0 | 0.404 | 0.1673 |   |
| 0418 | 4126508 | RES | Active | 250 | 4 | 139 | 2026-10-16 | A | 0 | 0.612 | 0.148 |   |
| 0418 | 4130814 | RES | Active | 250 | 4 | 6525 | 2026-10-16 | A | 0 | 0.792 | 0.215 | TP-BIL-02 |
| 0418 | 4143276 | RES | Active | 250 | 4 | 4297 | 2026-10-16 | A | 0 | 0.651 | 0.1106 |   |
| 0418 | 4147589 | RES | Active | 250 | 4 | 3884 | 2026-10-16 | A | 0 | 0.87 | 0.1568 |   |
| 0418 | 4154277 | RES | Inactive | 250 | 4 | 1581 | 2026-10-16 | A | 0 | 0.611 | 0.1691 |   |
| 0418 | 4156385 | RES | Active | 425 | 4 | 3317 | 2026-10-16 | A | 0 | 0.55 | 0.1758 |   |
| 0418 | 4156568 | RES | Active | 250 | 4 | 3828 | 2026-10-16 | A | 0 | 0.19 | 0 |   |
| 0418 | 4159516 | RES | Active | 250 | 4 | 9931 | 2026-10-16 | A | 0 | 0.532 | 0.1997 |   |
| 0418 | 4163413 | RES | Active | 425 | 4 | 3681 | 2026-10-16 | A | 0 | 0.68 | 0.1202 |   |
| 0418 | 4165091 | RES | Active | 250 | 4 | 1601 | 2026-10-16 | A | 0 | 0.931 | 0.2066 |   |
| 0418 | 4170282 | RES | Active | 250 | 4 | 2232 | 2026-10-16 | A | 0 | 0.31 | 0 |   |
| 0418 | 4189777 | RES | Active | 250 | 4 | 704 | 2026-10-16 | A | 0 | 0.28 | 0 |   |
| 0418 | 6235651 | GS | Active | 1000 | 5 | 3312 | 2026-10-16 | A | 0 | 9.214 | 1.0376 |   |
| 0418 | 6242997 | GS | Active | 425 | 4 | 2799 | 2026-10-16 | A | 0 | 0.215 | 0 |   |
| 0418 | 6244434 | GS | Active | 3M | 5 | 98840 | 2026-10-16 | A | 0 | 14.2 | 1.806 |   |
| 0418 | 6276660 | GS | Inactive | 800 | 4 | 4334 | 2026-10-16 | A | 0 | 4.1 | 0.52 |   |
| 0418 | 6284770 | GS | Active | 800 | 5 | 4308 | 2026-10-16 | A | 0 | 11.742 | 0.5516 |   |
| 0418 | 6286460 | GS | Active | 3M | 5 | 75915 | 2026-10-16 | A | 0 | 16.863 | 1.6232 |   |
| 0533 | 4115031 | RES | Active | 250 | 4 | 1334 | 2026-10-19 | A | 0 | 0.399 | 0.1955 |   |
| 0533 | 4118926 | RES | Active | 425 | 4 | 1195 | 2026-10-19 | A | 0 | 0.928 | 0.1111 |   |
| 0533 | 4133854 | RES | Active | 250 | 4 | 9947 | 2026-10-19 | A | 0 | 0.545 | 0.21 |   |
| 0533 | 4138114 | RES | Active | 250 | 4 | 2884 | 2026-10-19 | A | 0 | 0.817 | 0.1802 |   |
| 0533 | 4153761 | RES | Active | 250 | 4 | 2651 | 2026-10-19 | A | 0 | 0.225 | 0 |   |
| 0533 | 4154143 | RES | Active | 250 | 5 | 1328 | 2026-10-19 | A | 0 | 0.818 | 0.1141 |   |
| 0533 | 4164929 | RES | Active | 250 | 4 | 596 | 2026-10-19 | A | 0 | 0.16 | 0 |   |
| 0533 | 4166895 | RES | Active | 250 | 4 | 9908 | 2026-10-19 | A | 0 | 0.723 | 0.1741 |   |
| 0533 | 4173382 | RES | Active | 425 | 4 | 3479 | 2026-10-19 | A | 0 | 0.766 | 0.1422 |   |
| 0533 | 4176331 | RES | Active | 250 | 4 | 3475 | 2026-10-19 | E | 2 | 0.755 | 0.1402 |   |

… (14 more rows in the original file)

**Sheet: Degree days**

| Date | Day | Mean temp (F) | Heating degree days |
|---|---|---|---|
| 2026-10-01 | Thu | 63 | 2 |
| 2026-10-02 | Fri | 67 | 0 |
| 2026-10-03 | Sat | 68 | 0 |
| 2026-10-04 | Sun | 62 | 3 |
| 2026-10-05 | Mon | 60 | 5 |
| 2026-10-06 | Tue | 58 | 7 |
| 2026-10-07 | Wed | 61 | 4 |
| 2026-10-08 | Thu | 64 | 1 |
| 2026-10-09 | Fri | 67 | 0 |
| 2026-10-10 | Sat | 63 | 2 |
| 2026-10-11 | Sun | 59 | 6 |
| 2026-10-12 | Mon | 56 | 9 |
| 2026-10-13 | Tue | 54 | 11 |
| 2026-10-14 | Wed | 57 | 8 |
| 2026-10-15 | Thu | 60 | 5 |
| 2026-10-16 | Fri | 58 | 7 |
| 2026-10-17 | Sat | 55 | 10 |
| 2026-10-18 | Sun | 53 | 12 |
| 2026-10-19 | Mon | 56 | 9 |
| 2026-10-20 | Tue | 59 | 6 |
| 2026-10-21 | Wed | 57 | 8 |
| 2026-10-22 | Thu | 54 | 11 |
| 2026-10-23 | Fri | 51 | 14 |
| 2026-10-24 | Sat | 52 | 13 |
| 2026-10-25 | Sun | 55 | 10 |
| 2026-10-26 | Mon | 58 | 7 |
| 2026-10-27 | Tue | 56 | 9 |
| 2026-10-28 | Wed | 53 | 12 |
| 2026-10-29 | Thu | 50 | 15 |
| 2026-10-30 | Fri | 49 | 16 |
| 2026-10-31 | Sat | 53 | 12 |
| 2026-11-01 | Sun | 54 | 11 |
| 2026-11-02 | Mon | 51 | 14 |
| 2026-11-03 | Tue | 48 | 17 |
| 2026-11-04 | Wed | 50 | 15 |
| 2026-11-05 | Thu | 53 | 12 |
| 2026-11-06 | Fri | 56 | 9 |
| 2026-11-07 | Sat | 52 | 13 |
| 2026-11-08 | Sun | 47 | 18 |
| 2026-11-09 | Mon | 45 | 20 |
| 2026-11-10 | Tue | 46 | 19 |
| 2026-11-11 | Wed | 49 | 16 |
| 2026-11-12 | Thu | 51 | 14 |
| 2026-11-13 | Fri | 48 | 17 |
| 2026-11-14 | Sat | 44 | 21 |
| 2026-11-15 | Sun | 43 | 22 |
| 2026-11-16 | Mon | 47 | 18 |
| 2026-11-17 | Tue | 50 | 15 |
| 2026-11-18 | Wed | 46 | 19 |

## QS-07\_Test\_Procedure\_Standard\_Rev4.pdf

[Open the file](inputs/QS-07_Test_Procedure_Standard_Rev4.pdf) · PDF, 50 KB

```
--- page 1 of 3 ---
QS-07  Test Procedure Standard  |  Revision 4  |  In force
Tiber Creek Gas Light Company
QS-07  Test Procedure Standard
Revision 4, in force March 2, 2026. Owner: Delia Hall, Manager, Application Quality
1  Scope
This standard applies to every written test procedure for a Customer Systems application. It sets what a 
procedure must contain, how test cases are chosen and numbered, and how a procedure is revised.
2  Contents of a procedure
Each procedure has these sections, in this order:
1.
Purpose
2.
Scope, including what is not tested and where it is covered
3.
References, with version numbers
4.
Environment and test data
5.
Entry criteria
6.
Procedure steps
7.
Test cases
8.
Exit criteria and defects
9.
Traceability
10. Revision record
11. Approval
The header of every page carries the procedure number, title and revision. The procedure is written for a 
qualified tester who has not run it before. Name each screen, job, folder and report in the step where it is used.
3  Test cases
3.1
Every requirement in the specification, changed or not, is covered by at least one case. Where a 
requirement has lettered conditions, each condition has a case.
3.2
For each numeric limit the release adds or changes, write three cases: at the limit, one unit below it and 
one unit above it. Where a limit has a separate value for each class or type, each value counts as a limit. 
For limits that do not change, one passing case and one failing case are enough.
3.3
A case tests one condition. The exception is a case written to test the order in which rules apply.
3.4
State expected results as exact values: the code and every figure the system should print or display for 
that case. “Processes correctly” and the like are not expected results.
3.5
Give the test data in the case: record identifier, account or meter, and the values entered.
3.6
Each case has space for the actual result, pass or fail, and the tester’s initials. Leave these blank in the 
issued procedure.
Tiber Creek Gas Light Company, Application Quality    Page 1 of 3

--- page 2 of 3 ---
QS-07  Test Procedure Standard  |  Revision 4  |  In force
4  Numbering and revision
4.1
Cases are numbered TC-01, TC-02 and so on. A case keeps its number for life. New cases take the next 
free numbers. Cases may be listed in any order that helps the tester.
4.2
When the condition a case tests still exists but the data or expected result changes, revise the case under 
its number. When the condition no longer exists, retire the case. A retired number is not used again.
4.3
A revision takes the next letter. The revision record says what changed and why, and lists by number the 
cases added, the cases whose condition or expected disposition changed, and the cases retired. A refresh 
of test data across all cases can be recorded in one line.
4.4
Earlier entries in the revision record stay as they are.
5  Test data files
A data file used by a procedure is named with the procedure number and revision letter, then its content, for 
example TP-PAY-02B_payments.csv. The procedure names the file and gives its record count and the expected 
control totals. Use only records the test environment owner has made available. Production customer data is not 
used.
6  Traceability
The traceability table lists every requirement in the specification with its CR, if any, and the cases that cover it. 
No case may be without a requirement.
7  Entry, exit and defects
Entry criteria state what must be true before step 1, in terms the tester can check. A procedure passes when 
every case has been run, every control total agrees, no Severity 1 or 2 defect is open, and any open Severity 3 or 
4 defect has been accepted in writing by the business owner.
Severity
Meaning
1
Job fails, or data is lost or corrupted
2
Wrong disposition, code or calculated value
3
Wrong display or report content that does not affect billing
4
Cosmetic
Defects are logged in the defect tracker under the procedure and case number, on the day found. After a fix, the 
failed case and all cases for the same requirement are run again from a restored environment.
8  Approval
A procedure is approved before first use by the business owner, the release manager and the Manager, 
Application Quality. The approval table shows name, title, signature and date.
9  Revision record
Rev
Date
Change
1
05/2019
First issue
Tiber Creek Gas Light Company, Application Quality    Page 2 of 3

--- page 3 of 3 ---
QS-07  Test Procedure Standard  |  Revision 4  |  In force
Rev
Date
Change
2
09/2021
Added traceability
3
01/2024
Severity table aligned with the defect tracker
4
03/02/2026
Added 3.2, three cases for each new or changed limit. Added 3.4 on exact results
Tiber Creek Gas Light Company, Application Quality    Page 3 of 3
```

## TP-MRV-03C\_execution\_log\_June\_2026.xlsx

[Open the file](inputs/TP-MRV-03C_execution_log_June_2026.xlsx) · Excel workbook, 8 KB

**Sheet: Results**

| TP-MRV-03 Rev C, execution log |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Release 26.2, QA1. Tester: Joshua Robinson. Run June 9 and 10, 2026. Result: passed, no open defects. |   |   |   |   |   |   |   |   |
| Case | Meter | Expected code | Actual code | Actual usage | P/F | Date | Init. | Note |
| TC-01 | 4116620 | A00 | A00 | 40 | P | 2026-06-10 | JR |   |
| TC-02 | 6276066 | A00 | A00 | 205 | P | 2026-06-10 | JR |   |
| TC-03 | 4161645 | H20 | H20 | 76 | P | 2026-06-10 | JR |   |
| TC-04 | 4147589 | A00 | A00 | 90 | P | 2026-06-10 | JR |   |
| TC-05 | 4143276 | H21 | H21 | 10 | P | 2026-06-10 | JR |   |
| TC-06 | 4163413 | A00 | A00 | 11 | P | 2026-06-10 | JR |   |
| TC-07 | 6296730 | H20 | H20 | 671 | P | 2026-06-10 | JR |   |
| TC-08 | 4115031 | A00 | A00 | 27 | P | 2026-06-10 | JR |   |
| TC-09 | 4115031 | R02 | R02 |   | P | 2026-06-10 | JR | See comment 3 |
| TC-10 | 4199999 | R01 | R01 |   | P | 2026-06-10 | JR |   |
| TC-11 | 4118926 | R03 | R03 |   | P | 2026-06-10 | JR |   |
| TC-12 | 4187419 | H21 | H30 | 0 | P | 2026-06-10 | JR | See comment 2 |
| TC-13 | 4138114 | R04 | R04 |   | P | 2026-06-10 | JR |   |
| TC-14 | 4173382 | R04 | R04 |   | P | 2026-06-10 | JR | Failed 06/09, accepted as usage. DEF-2291, Sev 2. Fixed in build 26.2.4, all MRV-02 cases rerun 06/10. |
| TC-15 | 4126508 | A05 | A05 | 29 | P | 2026-06-10 | JR |   |
| TC-16 | 4117833 | H10 | H10 | -23 | P | 2026-06-10 | JR |   |
| TC-17 | 4143432 | H40 | H40 | 1 | P | 2026-06-10 | JR |   |
| TC-18 | 4176331 | E00 | E00 | 31 | P | 2026-06-10 | JR |   |
| TC-19 | 4129917 | H50 | H50 |   | P | 2026-06-10 | JR |   |
| TC-20 | 4173391 | A00 | A00 | 0 | P | 2026-06-10 | JR |   |

**Sheet: Comments**

| Tester comments for the next revision |   |   |
|---|---|---|
| J. Robinson, June 11, 2026 |   |   |
| No. | Where | Comment |
| 1 | Steps 1, 3, 4, 5 | The steps do not give the restore job, the input folder or where the report lands. I had to call Jerry for each one. Put them in the steps. |
| 2 | TC-12 | Expected result is printed as H21. The system gave H30, which is what FS-214 says. Typo in the procedure. Passed on H30. |
| 3 | TC-08, TC-09 | The report sorts by meter, so the two lines for the duplicate come out together and look alike. Show the file sequence number in the test case table so the tester can tell which is which. |
| 4 | Step 6 | Nothing tells you to check the control totals on the last page, or what they should be. |
| 5 | Section 6 | Nothing on what to do if you have to run again. I reran on the 9th without a restore and most of the good reads came back R03, because the first run had already posted them. Say restore before every run. |
| 6 | Step 8 | “Check that the account has been updated” is too loose. Say which fields on MTRI and what they should show. Same for the estimate. |
| 7 | Section 7 | No case for a blank read without a trouble code, or for a read date the same as the previous read date. Both are in FS-214. I keyed them by hand and got R04 and R03, as they should be. Add them. |
| 8 | Section 7 | The Actual column is too narrow to write a code and usage in. Turn the page sideways if you have to. |

## TP-MRV-03C\_reads.csv

[Open the file](inputs/TP-MRV-03C_reads.csv) · CSV table, 1 KB

| H | MRV-IN | QA1 | 20260514 |   |   |   |   |
|---|---|---|---|---|---|---|---|
| D | 0001 | 0412 | 4116620 | 20260512 | 5202 | A |   |
| D | 0002 | 0412 | 6276066 | 20260512 | 3816 | A |   |
| D | 0003 | 0412 | 4161645 | 20260512 | 8165 | A |   |
| D | 0004 | 0418 | 4147589 | 20260513 | 3773 | A |   |
| D | 0005 | 0418 | 4143276 | 20260513 | 4159 | A |   |
| D | 0006 | 0418 | 4163413 | 20260513 | 3530 | A |   |
| D | 0007 | 0412 | 6296730 | 20260512 | 1710 | A |   |
| D | 0008 | 0533 | 4115031 | 20260514 | 1229 | A |   |
| D | 0009 | 0533 | 4115031 | 20260514 | 1232 | A |   |
| D | 0010 | 0412 | 4199999 | 20260512 | 2210 | A |   |
| D | 0011 | 0533 | 4118926 | 20260515 | 1028 | A |   |
| D | 0012 | 0533 | 4187419 | 20260514 | 5920 | A |   |
| D | 0013 | 0533 | 4138114 | 20260514 | 27O1 | M |   |
| D | 0014 | 0533 | 4173382 | 20260514 | 33420 | A |   |
| D | 0015 | 0418 | 4126508 | 20260513 | 0014 | A |   |
| D | 0016 | 0418 | 4117833 | 20260513 | 8026 | A |   |
| D | 0017 | 0412 | 4143432 | 20260512 | 2418 | A |   |
| D | 0018 | 0533 | 4176331 | 20260514 |   | M | NA |
| D | 0019 | 0412 | 4129917 | 20260512 |   | M | DG |
| D | 0020 | 0412 | 4173391 | 20260512 | 4224 | A |   |
| T | 0020 |   |   |   |   |   |   |

## TP-MRV-03\_Rev\_C.docx

[Open the file](inputs/TP-MRV-03_Rev_C.docx) · Word document, 42 KB

Tiber Creek Gas Light Company

**TP-MRV-03 Meter Read Validation Test Procedure**

Revision C, June 1, 2026. CIS Release 26.2

#### 1 Purpose

To confirm that the nightly Meter Read Validation job (MRVN010) accepts, holds, estimates and rejects meter reads as set out in FS-214.

#### 2 Scope

Covers all validation rules in FS-214, the MRVR020 report and the exceptions worklist. Not covered here:

- Header, trailer and file checks: TP-MRV-01, Route Upload

- Working an exception after it reaches the worklist: TP-MRV-04, Exceptions Desk

- Billing of accepted and estimated reads: TP-BIL-02

#### 3 References

- FS-214 Meter Read Validation, version 1.0

- QS-07 Test Procedure Standard, revision 4

#### 4 Environment and test data

Environment QA1. Business date May 14, 2026. Test meters are in the QA1 meter test bed kept by QA Environments. Read file: TP-MRV-03C_reads.csv, 20 detail records. Working values for the test meters are in Appendix A.

#### 5 Entry criteria

- Release 26.2 is installed in QA1.

- The test bed has been restored.

- The tester has CIS access in QA1.

#### 6 Procedure steps

> 1\. Ask QA Environments to restore the QA1 meter test bed.
>
> 2\. Check that the business date on screen SYSP is 05/14/2026.
>
> 3\. Copy TP-MRV-03C_reads.csv to the MRV input folder.
>
> 4\. Run job MRVN010 from the scheduler.
>
> 5\. When the job ends, open report MRVR020.
>
> 6\. Compare the code and usage on the report with section 7 for each case. Enter the actual result.
>
> 7\. Open screen WKLS. Check that there is an item for each held record.
>
> 8\. Open screen MTRI for the accepted reads and check that the account has been updated.
>
> 9\. Initial each case. Log a defect for any case that fails.

#### 7 Test cases

| **Case** | **Req.**       | **Condition**                                              | **Meter** | **Read date** | **Read**  | **Expected**   | **Actual** | **P/F** | **Init.** |
|----------|----------------|------------------------------------------------------------|-----------|---------------|-----------|----------------|------------|---------|-----------|
| TC-01    | MRV-06, 10, 12 | Normal residential usage                                   | 4116620   | 05/12         | 5202      | A00, usage 40  |            |         |           |
| TC-02    | MRV-06, 10, 12 | Normal general service usage                               | 6276066   | 05/12         | 3816      | A00, usage 205 |            |         |           |
| TC-03    | MRV-11         | Residential, above high limit                              | 4161645   | 05/12         | 8165      | H20, usage 76  |            |         |           |
| TC-04    | MRV-11         | Residential, at high limit                                 | 4147589   | 05/13         | 3773      | A00, usage 90  |            |         |           |
| TC-05    | MRV-11         | Residential, below low limit                               | 4143276   | 05/13         | 4159      | H21, usage 10  |            |         |           |
| TC-06    | MRV-11         | Residential, at low limit                                  | 4163413   | 05/13         | 3530      | A00, usage 11  |            |         |           |
| TC-07    | MRV-11         | General service, above high limit                          | 6296730   | 05/12         | 1710      | H20, usage 671 |            |         |           |
| TC-08    | MRV-04         | Duplicate in file, first record                            | 4115031   | 05/14         | 1229      | A00, usage 27  |            |         |           |
| TC-09    | MRV-04         | Duplicate in file, second record                           | 4115031   | 05/14         | 1232      | R02            |            |         |           |
| TC-10    | MRV-01         | Meter not on file                                          | 4199999   | 05/12         | 2210      | R01            |            |         |           |
| TC-11    | MRV-03         | Read date after business date                              | 4118926   | 05/15         | 1028      | R03            |            |         |           |
| TC-12    | MRV-09         | No usage on an active account                              | 4187419   | 05/14         | 5920      | H21, usage 0   |            |         |           |
| TC-13    | MRV-02         | Letter in the read                                         | 4138114   | 05/14         | 27O1      | R04            |            |         |           |
| TC-14    | MRV-02         | Five digits on a four-dial meter                           | 4173382   | 05/14         | 33420     | R04            |            |         |           |
| TC-15    | MRV-07         | Dials roll over, previous read at or above 90% of capacity | 4126508   | 05/13         | 0014      | A05, usage 29  |            |         |           |
| TC-16    | MRV-07         | Read below previous, no rollover                           | 4117833   | 05/13         | 8026      | H10, usage -23 |            |         |           |
| TC-17    | MRV-08         | 1 CCF on an inactive account                               | 4143432   | 05/12         | 2418      | H40, usage 1   |            |         |           |
| TC-18    | MRV-13, 14     | Trouble code, 2 estimates already on file                  | 4176331   | 05/14         | blank, NA | E00, usage 31  |            |         |           |
| TC-19    | MRV-14         | Trouble code, 3 estimates already on file                  | 4129917   | 05/12         | blank, DG | H50            |            |         |           |
| TC-20    | MRV-08         | No usage on an inactive account                            | 4173391   | 05/12         | 4224      | A00, usage 0   |            |         |           |

#### 8 Exit criteria and defects

The procedure passes when all cases have been run and no Severity 1 or 2 defect is open. Open Severity 3 and 4 defects need written acceptance from the Director, Meter Reading and Billing. Log defects in the defect tracker under TP-MRV-03 and the case number on the day found.

#### 9 Traceability

| **Requirement** | **Title**           | **Cases**                   |
|-----------------|---------------------|-----------------------------|
| MRV-01          | Meter on file       | TC-10                       |
| MRV-02          | Read value          | TC-13, TC-14                |
| MRV-03          | Read date           | TC-11                       |
| MRV-04          | Duplicate           | TC-08, TC-09                |
| MRV-05          | One code per record | All                         |
| MRV-06          | Usage               | TC-01, TC-02                |
| MRV-07          | Rollover            | TC-15, TC-16                |
| MRV-08          | Inactive account    | TC-17, TC-20                |
| MRV-09          | Zero usage          | TC-12                       |
| MRV-10          | Expected usage      | TC-01, TC-02                |
| MRV-11          | High and low limits | TC-03 to TC-07              |
| MRV-12          | Accepted read       | TC-01, TC-02, TC-15, step 8 |
| MRV-13          | Estimate            | TC-18                       |
| MRV-14          | Limit on estimates  | TC-18, TC-19                |
| MRV-15          | Report MRVR020      | Step 6                      |
| MRV-16          | Worklist            | Step 7                      |
| MRV-17          | Control totals      | Step 6                      |

#### 10 Revision record

| **Rev** | **Date**   | **By**   | **Change**                                                                                              |
|---------|------------|----------|---------------------------------------------------------------------------------------------------------|
| A       | 11/08/2024 | E. White | First issue, for MRV on CIS. TC-01 to TC-16.                                                            |
| B       | 08/15/2025 | E. White | Added TC-17 to TC-19 after billing complaints on inactive accounts and repeat estimates.                |
| C       | 06/01/2026 | E. White | Added TC-20. Test data moved to the May 2026 test bed. Section order changed to match QS-07 revision 4. |

#### 11 Approval

| **Name**        | **Title**                           | **Signature**       | **Date**   |
|-----------------|-------------------------------------|---------------------|------------|
| Svetlana Murray | Director, Meter Reading and Billing | Signed, S. Murray   | 06/04/2026 |
| Hector Crabtree | Release Manager                     | Signed, H. Crabtree | 06/03/2026 |
| Delia Hall      | Manager, Application Quality        | Signed, D. Hall     | 06/03/2026 |

#### Appendix A Working values

Expected usage and limits in CCF at 250% and 40%, for cases that use them.

| **Case** | **Meter** | **Class** | **Previous read** | **Previous date** | **Days** | **Degree days** | **Expected** | **Low** | **High** |
|----------|-----------|-----------|-------------------|-------------------|----------|-----------------|--------------|---------|----------|
| TC-01    | 4116620   | RES       | 5162              | 04/14             | 28       | 78              | 37           | 15      | 93       |
| TC-02    | 6276066   | GS        | 3611              | 04/14             | 28       | 78              | 216          | 86      | 540      |
| TC-03    | 4161645   | RES       | 8089              | 04/14             | 28       | 78              | 30           | 12      | 75       |
| TC-04    | 4147589   | RES       | 3683              | 04/15             | 28       | 75              | 36           | 14      | 90       |
| TC-05    | 4143276   | RES       | 4149              | 04/15             | 28       | 75              | 27           | 11      | 68       |
| TC-06    | 4163413   | RES       | 3519              | 04/15             | 28       | 75              | 28           | 11      | 70       |
| TC-07    | 6296730   | GS        | 1039              | 04/14             | 28       | 78              | 268          | 107     | 670      |
| TC-08    | 4115031   | RES       | 1202              | 04/16             | 28       | 73              | 25           | 10      | 63       |
| TC-12    | 4187419   | RES       | 5920              | 04/16             | 28       | 73              | 23           | 9       | 58       |
| TC-15    | 4126508   | RES       | 9985              | 04/15             | 28       | 75              | 28           | 11      | 70       |
| TC-16    | 4117833   | RES       | 8049              | 04/15             | 28       | 75              | 24           | 10      | 60       |
| TC-18    | 4176331   | RES       | 3295              | 04/16             | 28       | 73              | 31           |         |          |
| TC-19    | 4129917   | RES       | 4616              | 04/14             | 28       | 78              | 30           |         |          |
