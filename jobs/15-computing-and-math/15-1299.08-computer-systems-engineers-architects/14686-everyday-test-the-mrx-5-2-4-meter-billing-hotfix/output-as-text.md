# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CC-07\_MRX\_5.2.4.xlsx

[Open the file](output/CC-07_MRX_5.2.4.xlsx) · Excel workbook, 31 KB

**Sheet: Summary**

| Moshassuck Valley Water District |   |   |   |
|---|---|---|---|
| CC-07 Software patch test record |   |   |   |
| Form rev 4, Jan 2025. One record per patch. Attach to the change request. |   |   |   |
| Change request | CR-2026-031 | Change window | Wed 20 May 2026, 18:00 |
| System | MRX Meter Read Exchange (MVWD-APP2) | Vendor | Tidemark Utility Software |
| Version in service | 5.2.3 | Version tested | 5.2.4 |
| Requested by | Malia James | Approver | Crystal Jenkins |
| Tested by | Wickenden Systems Group<br>(tester to add name) | Dates tested | (tester to add dates) |
| Test environment | Separate Linux computer, Python 3.13, with the District's mrx.ini. Not run on MVWD-APP2. No file was loaded into Harbor CIS. | Files tested (name, size or checksum) | mrx\_5.2.4.py, 8,266 bytes<br>SHA-256 9a7f225985e7dde4159d0cd9030a1c1aed866503953c3565440c82e0878d4ff9<br>mrx\_5.2.3.py, 7,978 bytes<br>SHA-256 71e02ed686b2ed644a0587193b7439511f2d4150543db79bc7a997850501a682 |
| Recommendation | Do not install |   |   |
| Reason | Two of the five fixes work completely. The other three work only in part, and two of those break things that are right today.<br>1. The billing file would be rejected in most months. The total at the bottom no longer matches the lines above it, and Harbor CIS refuses the whole file when that … |   |   |
| Conditions, or what to do meanwhile | Cancel the 20 May change. Run May on 5.2.3 first thing Monday 1 June, and have Billing do this:<br>• Before the run: any re-read on Sunday 31 May must be taken before 8 pm. 5.2.3 skips later ones.<br>• After the run, look for accounts listed twice in the billing file. That means the head-end sent … |   |   |
| Fix | Result | Tests (nos.) | Remarks |
| TUS-4471 rollover | Pass | 1-20 | All 5 April rollovers come out right. The nursing home, 0305500-01, is 477.25 CCF instead of NEG. Real misreads are still marked NEG. |
| TUS-4502 rounding | Partial | 21-29 | Use on every line is now rounded correctly. The total at the bottom is not (issue 1). |
| TUS-4518 evening reads | Partial | 30-48 | Right from March to October. Route 10 is wrong November to February (issue 3). The first bill after any good fix carries one extra day on routes 07 and 10, once. |
| TUS-4526 meter exchange | Pass | 49-62 | All 6 April exchanges come out right. 0304934-01 is 29.84 CCF (5.2.3 gave 26.08). |
| TUS-4533 duplicate rows | Partial | 63-81 | Double lines are gone (10 accounts in April). But it also drops technicians' re-reads (issue 2). |
| Everything else unchanged | Fail | 82-115<br>(also 27, 29, 63-69, 74-79) | The file total and same-day re-reads were right in 5.2.3 and are now wrong (issues 1 and 2). Estimates, compound meters, exception codes and file layout are unchanged. |
| Approved by |   | Date |   |

**Sheet: Test log**

| CC-07  Test log |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| One row per test. Expected results come from MVWD-IF-03, not from the program. |   |   |   |   |   |   |   |   |
| Pass / Fail is for 5.2.4. File names refer to the test files (.zip). 99xxxxx-01 accounts are made up. "Whole month" rows give the number of accounts whose line differs from the specification. |   |   |   |   |   |   |   |   |
| Test no. | Fix or rule | What is tested | Test data (file, account) | Expected | Result 5.2.3 | Result 5.2.4 | Pass / Fail | Issue no. |
| 1 | TUS-4471 | Nursing home: register 2 of a compound meter rolls over (356.10 + 121.15) | April 2026, 0305500-01 | read 101085 on 30 Apr, 30 days, 477.25 CCF, code A | read 101085 on 30 Apr, 30 days, 0.00 CCF, code N NEG | read 101085 on 30 Apr, 30 days, 477.25 CCF, code A | Pass |   |
| 2 | TUS-4471 | 6-dial meter, cubic feet: 1,000,000 - 997,521 + 4,303 = 6,782 | April 2026, 0302825-01 | read 4303 on 30 Apr, 30 days, 67.82 CCF, code A | read 4303 on 30 Apr, 30 days, 0.00 CCF, code N NEG | read 4303 on 30 Apr, 30 days, 67.82 CCF, code A | Pass |   |
| 3 | TUS-4471 | 6-dial meter, cubic feet: 1,000,000 - 992,182 + 4,629 = 12,447 | April 2026, 0303568-02 | read 4629 on 30 Apr, 30 days, 124.47 CCF, code A | read 4629 on 30 Apr, 30 days, 0.00 CCF, code N NEG | read 4629 on 30 Apr, 30 days, 124.47 CCF, code A | Pass |   |
| 4 | TUS-4471 | 6-dial meter, gallons x10: 115,840 gallons | April 2026, 0304339-01 | read 7300 on 30 Apr, 30 days, 154.87 CCF, code A | read 7300 on 30 Apr, 30 days, 0.00 CCF, code N NEG | read 7300 on 30 Apr, 30 days, 154.87 CCF, code A | Pass |   |
| 5 | TUS-4471 | 7-dial meter, gallons: 129,354 gallons | April 2026, 0306765-02 | read 47933 on 30 Apr, 30 days, 172.93 CCF, code A | read 47933 on 30 Apr, 30 days, 0.00 CCF, code N NEG | read 47933 on 30 Apr, 30 days, 172.93 CCF, code A | Pass |   |
| 6 | TUS-4471 | 5-dial meter rolls over (worked before) | April 2026, 0302453-01 | read 573 on 30 Apr, 30 days, 105.40 CCF, code A | read 573 on 30 Apr, 30 days, 105.40 CCF, code A | read 573 on 30 Apr, 30 days, 105.40 CCF, code A | Pass |   |
| 7 | TUS-4471 | 4-dial meter rolls over (worked before) | April 2026, 0307434-01 | read 252 on 30 Apr, 30 days, 356.00 CCF, code A | read 252 on 30 Apr, 30 days, 356.00 CCF, code A | read 252 on 30 Apr, 30 days, 356.00 CCF, code A | Pass |   |
| 8 | TUS-4471 | Read 8 units lower than last month: still NEG | April 2026, 0305732-01 | read 690502 on 30 Apr, 30 days, 0.00 CCF, code N NEG | read 690502 on 30 Apr, 30 days, 0.00 CCF, code N NEG | read 690502 on 30 Apr, 30 days, 0.00 CCF, code N NEG | Pass |   |
| 9 | TUS-4471 | 4-dial meter rolls over | cases\_\*\_202605, 9900001-01 | read 12 on 31 May, 31 days, 62.00 CCF, code A | read 12 on 31 May, 31 days, 62.00 CCF, code A | read 12 on 31 May, 31 days, 62.00 CCF, code A | Pass |   |
| 10 | TUS-4471 | 5-dial meter rolls over | cases\_\*\_202605, 9900002-01 | read 110 on 31 May, 31 days, 31.00 CCF, code A | read 110 on 31 May, 31 days, 31.00 CCF, code A | read 110 on 31 May, 31 days, 31.00 CCF, code A | Pass |   |
| 11 | TUS-4471 | 6-dial meter rolls over | cases\_\*\_202605, 9900003-01 | read 1060 on 31 May, 31 days, 18.60 CCF, code A | read 1060 on 31 May, 31 days, 0.00 CCF, code N NEG | read 1060 on 31 May, 31 days, 18.60 CCF, code A | Pass |   |
| 12 | TUS-4471 | 7-dial gallon meter rolls over | cases\_\*\_202605, 9900004-01 | read 13188 on 31 May, 31 days, 31.00 CCF, code A | read 13188 on 31 May, 31 days, 0.00 CCF, code N NEG | read 13188 on 31 May, 31 days, 31.00 CCF, code A | Pass |   |
| 13 | TUS-4471 | 8-dial meter rolls over | cases\_\*\_202605, 9900005-01 | read 2100 on 31 May, 31 days, 31.00 CCF, code A | read 2100 on 31 May, 31 days, 0.00 CCF, code N NEG | read 2100 on 31 May, 31 days, 31.00 CCF, code A | Pass |   |
| 14 | TUS-4471 | Meter lands exactly on zero | cases\_\*\_202605, 9900006-01 | read 0 on 31 May, 31 days, 15.50 CCF, code A | read 0 on 31 May, 31 days, 0.00 CCF, code N NEG | read 0 on 31 May, 31 days, 15.50 CCF, code A | Pass |   |
| 15 | TUS-4471 | Rollover exactly at the limit (3 x 1.000 x 31 = 93.00) is accepted | cases\_\*\_202605, 9900007-01 | read 4300 on 31 May, 31 days, 93.00 CCF, code A | read 4300 on 31 May, 31 days, 0.00 CCF, code N NEG | read 4300 on 31 May, 31 days, 93.00 CCF, code A | Pass |   |
| 16 | TUS-4471 | Rollover 0.01 over the limit is NEG | cases\_\*\_202605, 9900008-01 | read 4301 on 31 May, 31 days, 0.00 CCF, code N NEG | read 4301 on 31 May, 31 days, 0.00 CCF, code N NEG | read 4301 on 31 May, 31 days, 0.00 CCF, code N NEG | Pass |   |
| 17 | TUS-4471 | Read slightly lower than last month is NEG, not a rollover | cases\_\*\_202605, 9900009-01 | read 249990 on 31 May, 31 days, 0.00 CCF, code N NEG | read 249990 on 31 May, 31 days, 0.00 CCF, code N NEG | read 249990 on 31 May, 31 days, 0.00 CCF, code N NEG | Pass |   |
| 18 | TUS-4471 | 6-dial read drops from 099990 to 000010: NEG, not a rollover | cases\_\*\_202605, 9900010-01 | read 10 on 31 May, 31 days, 0.00 CCF, code N NEG | read 10 on 31 May, 31 days, 0.20 CCF, code A LO | read 10 on 31 May, 31 days, 0.00 CCF, code N NEG | Pass |   |
| 19 | TUS-4471 | Compound meter, register 1 rolls over | cases\_\*\_202605, 9900011-01 | read 50 on 31 May, 31 days, 31.00 CCF, code A | read 50 on 31 May, 31 days, 0.00 CCF, code N NEG | read 50 on 31 May, 31 days, 31.00 CCF, code A | Pass |   |
| 20 | TUS-4471 | Compound meter, one register NEG makes the whole line NEG | cases\_\*\_202605, 9900012-01 | read 50100 on 31 May, 31 days, 0.00 CCF, code N NEG | read 50100 on 31 May, 31 days, 0.00 CCF, code N NEG | read 50100 on 31 May, 31 days, 0.00 CCF, code N NEG | Pass |   |
| 21 | TUS-4502 | 1,500 gallons = 2.0053, prints 2.01 | cases\_\*\_202605, 9900013-01 | read 749504 on 31 May, 31 days, 2.01 CCF, code A | read 749504 on 31 May, 31 days, 2.00 CCF, code A | read 749504 on 31 May, 31 days, 2.01 CCF, code A | Pass |   |
| 22 | TUS-4502 | Compound gallon meter: 751 + 751 gallons, rounded once after adding | cases\_\*\_202605, 9900014-01 | read 100751 on 31 May, 31 days, 2.01 CCF, code A | read 100751 on 31 May, 31 days, 2.00 CCF, code A | read 100751 on 31 May, 31 days, 2.01 CCF, code A | Pass |   |
| 23 | TUS-4502 | Exchange, 751 gallons on each meter, rounded once after adding | cases\_\*\_202605, 9900015-01 | read 751 on 31 May, 31 days, 2.01 CCF, code A | read 751 on 31 May, 31 days, 2.00 CCF, code A | read 751 on 31 May, 31 days, 2.01 CCF, code A | Pass |   |
| 24 | TUS-4502 | Half rounds up: estimate of 0.155 x 31 = 4.805 | cases\_\*\_202605, 9900016-01 | no read, 31 days, 4.81 CCF, code E EST | no read, 31 days, 4.81 CCF, code E EST | no read, 31 days, 4.81 CCF, code E EST | Pass |   |
| 25 | TUS-4502 | HI check uses the rounded figure: 9.3021 prints 9.30, limit 9.30, no code | cases\_\*\_202605, 9900017-01 | read 1006958 on 31 May, 31 days, 9.30 CCF, code A | read 1006958 on 31 May, 31 days, 9.30 CCF, code A | read 1006958 on 31 May, 31 days, 9.30 CCF, code A | Pass |   |
| 26 | TUS-4502 | LO check uses the rounded figure: 0.6176 prints 0.62, limit 0.62, no code | cases\_\*\_202605, 9900018-01 | read 1000462 on 31 May, 31 days, 0.62 CCF, code A | read 1000462 on 31 May, 31 days, 0.62 CCF, code A | read 1000462 on 31 May, 31 days, 0.62 CCF, code A | Pass |   |
| 27 | TUS-4502 | Trailer total: three gallon accounts printing 1.00 each | trailer\_gal\_\*\_202605, whole file | trailer 3.00, lines add to 3.00 | trailer 3.00, lines add to 3.00 | trailer 3.01, lines add to 3.00 | Fail | 1 |
| 28 | TUS-4502 | Trailer total: three cubic-foot accounts printing 1.01 each | trailer\_cf\_\*\_202605, whole file | trailer 3.03, lines add to 3.03 | trailer 3.03, lines add to 3.03 | trailer 3.03, lines add to 3.03 | Pass |   |
| 29 | TUS-4502 | Trailer total equals the printed lines (Harbor CIS rejects the file if not) | April 2026, whole file | trailer = sum of lines | trailer 28086.85, lines add to 28086.85 | trailer 28211.31, lines add to 28211.35 | Fail | 1 |
| 30 | TUS-4518 | Routes 07 and 10, every account with a read | April 2026, routes 07 and 10 | 70 of 70 use it | 2 of 70 use the evening read of their latest good day | 70 of 70 use the evening read of their latest good day | Pass |   |
| 31 | TUS-4518 | Route 07 (about 21:00), May close | cases\_\*\_202605, 9900025-01 | read 103100 on 31 May, 31 days, 31.00 CCF, code A | read 103000 on 31 May, 31 days, 30.00 CCF, code A | read 103100 on 31 May, 31 days, 31.00 CCF, code A | Pass |   |
| 32 | TUS-4518 | Route 10 (about 23:30), May close | cases\_\*\_202605, 9900026-01 | read 103100 on 31 May, 31 days, 31.00 CCF, code A | read 103000 on 31 May, 31 days, 30.00 CCF, code A | read 103100 on 31 May, 31 days, 31.00 CCF, code A | Pass |   |
| 33 | TUS-4518 | Read at 23:59:59 on the close date counts, read at 00:00:00 on 1 June does not | cases\_\*\_202605, 9900027-01 | read 103100 on 31 May, 31 days, 31.00 CCF, code A | read 103000 on 31 May, 31 days, 30.00 CCF, code A | read 103100 on 31 May, 31 days, 31.00 CCF, code A | Pass |   |
| 34 | TUS-4518 | Route 01 read at 00:20 on 1 June is not used | cases\_\*\_202605, 9900028-01 | read 103100 on 31 May, 31 days, 31.00 CCF, code A | read 103100 on 31 May, 31 days, 31.00 CCF, code A | read 103100 on 31 May, 31 days, 31.00 CCF, code A | Pass |   |
| 35 | TUS-4518 | Evening read taken on the prior date itself is not used again | cases\_\*\_202605, 9900029-01 | no read, 31 days, 31.00 CCF, code E EST | read 100000 on 1 May, 1 days, 0.00 CCF, code A ZRO | no read, 31 days, 31.00 CCF, code E EST | Pass |   |
| 36 | TUS-4518 | Only the close-date evening read came in (May) | cases\_\*\_202605, 9900030-01 | read 103100 on 31 May, 31 days, 31.00 CCF, code A | no read, 31 days, 31.00 CCF, code E EST | read 103100 on 31 May, 31 days, 31.00 CCF, code A | Pass |   |
| 37 | TUS-4518 | First run after 5.2.3: last bill used the 29 April evening read but dated it 30 April. Bill catches up the extra day, once | cases\_\*\_202605, 9900031-01 | read 103100 on 31 May, 31 days, 32.00 CCF, code A | read 103000 on 31 May, 31 days, 31.00 CCF, code A | read 103100 on 31 May, 31 days, 32.00 CCF, code A | Pass |   |
| 38 | TUS-4518 | Route 10, October close | cases\_\*\_202610, 9900032-01 | read 103100 on 31 Oct, 31 days, 31.00 CCF, code A | read 103000 on 31 Oct, 31 days, 30.00 CCF, code A | read 103100 on 31 Oct, 31 days, 31.00 CCF, code A | Pass |   |
| 39 | TUS-4518 | Route 10, November close | cases\_\*\_202611, 9900033-01 | read 103000 on 30 Nov, 30 days, 30.00 CCF, code A | read 102900 on 30 Nov, 30 days, 29.00 CCF, code A | read 102900 on 30 Nov, 30 days, 29.00 CCF, code A | Fail | 3 |
| 40 | TUS-4518 | Route 10, December close | cases\_\*\_202612, 9900034-01 | read 103100 on 31 Dec, 31 days, 31.00 CCF, code A | read 103000 on 31 Dec, 31 days, 30.00 CCF, code A | read 103000 on 31 Dec, 31 days, 30.00 CCF, code A | Fail | 3 |
| 41 | TUS-4518 | Route 10, January close | cases\_\*\_202701, 9900035-01 | read 103100 on 31 Jan, 31 days, 31.00 CCF, code A | read 103000 on 31 Jan, 31 days, 30.00 CCF, code A | read 103000 on 31 Jan, 31 days, 30.00 CCF, code A | Fail | 3 |
| 42 | TUS-4518 | Route 10, February close | cases\_\*\_202702, 9900036-01 | read 102800 on 28 Feb, 28 days, 28.00 CCF, code A | read 102700 on 28 Feb, 28 days, 27.00 CCF, code A | read 102700 on 28 Feb, 28 days, 27.00 CCF, code A | Fail | 3 |
| 43 | TUS-4518 | Route 10, March close | cases\_\*\_202703, 9900037-01 | read 103100 on 31 Mar, 31 days, 31.00 CCF, code A | read 103000 on 31 Mar, 31 days, 30.00 CCF, code A | read 103100 on 31 Mar, 31 days, 31.00 CCF, code A | Pass |   |
| 44 | TUS-4518 | Route 07, November close | cases\_\*\_202611, 9900038-01 | read 103000 on 30 Nov, 30 days, 30.00 CCF, code A | read 102900 on 30 Nov, 30 days, 29.00 CCF, code A | read 103000 on 30 Nov, 30 days, 30.00 CCF, code A | Pass |   |
| 45 | TUS-4518 | Route 07, January close | cases\_\*\_202701, 9900039-01 | read 103100 on 31 Jan, 31 days, 31.00 CCF, code A | read 103000 on 31 Jan, 31 days, 30.00 CCF, code A | read 103100 on 31 Jan, 31 days, 31.00 CCF, code A | Pass |   |
| 46 | TUS-4518 | Route 01 (just after midnight), January close | cases\_\*\_202701, 9900040-01 | read 103100 on 31 Jan, 31 days, 31.00 CCF, code A | read 103100 on 31 Jan, 31 days, 31.00 CCF, code A | read 103100 on 31 Jan, 31 days, 31.00 CCF, code A | Pass |   |
| 47 | TUS-4518 | Route 10, only the close-date read came in (January) | cases\_\*\_202701, 9900041-01 | read 103100 on 31 Jan, 31 days, 31.00 CCF, code A | no read, 31 days, 31.00 CCF, code E EST | no read, 31 days, 31.00 CCF, code E EST | Fail | 3 |
| 48 | TUS-4518 | Route 10, March close when February was billed a day early: the day is caught up | cases\_\*\_202703, 9900042-01 | read 103100 on 31 Mar, 31 days, 32.00 CCF, code A | read 103000 on 31 Mar, 31 days, 31.00 CCF, code A | read 103100 on 31 Mar, 31 days, 32.00 CCF, code A | Pass |   |
| 49 | TUS-4526 | Gallons x10 to cubic feet x1 (14.92 + 14.92). The one Billing worked out by hand | April 2026, 0304934-01 | read 1496 on 30 Apr, 30 days, 29.84 CCF, code A | read 1496 on 30 Apr, 30 days, 26.08 CCF, code A | read 1496 on 30 Apr, 30 days, 29.84 CCF, code A | Pass |   |
| 50 | TUS-4526 | Cubic feet x10 to gallons x10 (7.20 + 14.57) | April 2026, 0304076-03 | read 1092 on 30 Apr, 30 days, 21.77 CCF, code A | read 1092 on 30 Apr, 30 days, 15.53 CCF, code A | read 1092 on 30 Apr, 30 days, 21.77 CCF, code A | Pass |   |
| 51 | TUS-4526 | Cubic feet x10 to gallons x10 (15.80 + 15.86) | April 2026, 0305340-01 | read 1186 on 30 Apr, 30 days, 31.66 CCF, code A | read 1186 on 30 Apr, 30 days, 17.98 CCF, code A | read 1186 on 30 Apr, 30 days, 31.66 CCF, code A | Pass |   |
| 52 | TUS-4526 | Gallons x10 to cubic feet x1 (12.86 + 11.26) | April 2026, 0306889-01 | read 1130 on 30 Apr, 30 days, 24.12 CCF, code A | read 1130 on 30 Apr, 30 days, 20.88 CCF, code A | read 1130 on 30 Apr, 30 days, 24.12 CCF, code A | Pass |   |
| 53 | TUS-4526 | Same unit and multiplier (8.09 + 13.99) | April 2026, 0302284-01 | read 1403 on 30 Apr, 30 days, 22.08 CCF, code A | read 1403 on 30 Apr, 30 days, 22.08 CCF, code A | read 1403 on 30 Apr, 30 days, 22.08 CCF, code A | Pass |   |
| 54 | TUS-4526 | Same unit and multiplier (6.19 + 17.03) | April 2026, 0307774-02 | read 1703 on 30 Apr, 30 days, 23.22 CCF, code A | read 1703 on 30 Apr, 30 days, 23.22 CCF, code A | read 1703 on 30 Apr, 30 days, 23.22 CCF, code A | Pass |   |
| 55 | TUS-4526 | Old meter gallons x10, new meter cubic feet x1 | cases\_\*\_202605, 9900043-01 | read 1504 on 31 May, 31 days, 35.00 CCF, code A | read 1504 on 31 May, 31 days, 29.96 CCF, code A | read 1504 on 31 May, 31 days, 35.00 CCF, code A | Pass |   |
| 56 | TUS-4526 | Old meter cubic feet x10, new meter gallons x10 | cases\_\*\_202605, 9900044-01 | read 1498 on 31 May, 31 days, 35.00 CCF, code A | read 1498 on 31 May, 31 days, 22.00 CCF, code A | read 1498 on 31 May, 31 days, 35.00 CCF, code A | Pass |   |

… (59 more rows in the original file)

**Sheet: File comparison**

| CC-07  File comparison |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Production month run on both versions. List every line that differs, and the trailer. |   |   |   |   |   |   |   |   |   |   |
| April 2026. 124 of 394 accounts differ: 7 where a technician's read is not used (5.2.4 wrong), 5 rollovers, 4 exchanges, 10 written twice by 5.2.3, 68 evening reads, 30 off by 0.01. The other 270 are identical and correct. |   |   |   |   |   |   |   |   |   |   |
| Account | Meter | Read used 5.2.3 | Read used 5.2.4 | Usage 5.2.3 | Usage 5.2.4 | Exc 5.2.3 | Exc 5.2.4 | Cause | 5.2.4 correct? (Y/N) | Remarks |
| Trailer | Total |   |   | 28086.8 | 28211.3 |   |   | Total added before rounding (issue 1) | N | 5.2.4 lines add to 28,211.35, so the total is 0.04 short. Harbor CIS would reject the file. 5.2.3 agrees with its own lines |
| Trailer | Line count |   |   | 404 | 394 |   |   | TUS-4533 rows sent twice | Y | 394 accounts. 5.2.3 wrote 10 of them twice |
| Header | Version |   |   |   |   |   |   | New version number | Y | MRX5.2.3 becomes MRX5.2.4, as in the release notes |
| 0302570-02 | 71179142 | 058846, 30 Apr | 059895, 29 Apr | 5.85 | 16.34 |   |   | Technician's read not used (issue 2) | N | Should be 5.85 CCF, read 058846 by technician on 30 Apr. 5.2.3 has it right |
| 0303041-01 | 24098131 | 181457, 30 Apr | 191670, 30 Apr | 46.25 | 148.38 |   | HI | Technician's read not used (issue 2) | N | Should be 46.25 CCF, read 181457 by technician on 30 Apr. 5.2.3 has it right |
| 0303769-01 | N1968482 | 085863, 30 Apr | 087922, 30 Apr | 10.22 | 30.81 |   | HI | Technician's read not used (issue 2) | N | Should be 10.22 CCF, read 085863 by technician on 30 Apr. 5.2.3 has it right |
| 0304152-01 | N7281467 | 191767, 30 Apr | 191704, 29 Apr | 18.89 | 18.26 |   |   | Technician's read not used (issue 2) | N | Should be 18.89 CCF, read 191767 by technician on 30 Apr. 5.2.3 has it right |
| 0305233-01 | N9521201 | 024320, 30 Apr | 025623, 30 Apr | 10.03 | 23.06 |   |   | Technician's read not used (issue 2) | N | Should be 10.03 CCF, read 024320 by technician on 30 Apr. 5.2.3 has it right |
| 0307129-01 | N1458688 | 085181, 30 Apr | 085147, 29 Apr | 10.29 | 9.95 |   |   | Technician's read not used (issue 2) | N | Should be 10.29 CCF, read 085181 by technician on 30 Apr. 5.2.3 has it right |
| 0307507-03 | 40156071 | 095496, 30 Apr | 096364, 30 Apr | 6.77 | 15.45 |   |   | Technician's read not used (issue 2) | N | Should be 6.77 CCF, read 095496 by technician on 30 Apr. 5.2.3 has it right |
| 0302825-01 | 63978179 | 004303, 30 Apr | 004303, 30 Apr | 0 | 67.82 | NEG |   | TUS-4471 rollover | Y | Register passed zero |
| 0303568-02 | 44471378 | 004629, 30 Apr | 004629, 30 Apr | 0 | 124.47 | NEG |   | TUS-4471 rollover | Y | Register passed zero |
| 0304339-01 | N1411163 | 007300, 30 Apr | 007300, 30 Apr | 0 | 154.87 | NEG |   | TUS-4471 rollover | Y | Register passed zero |
| 0305500-01 | T6207318 | 101085, 30 Apr | 101085, 30 Apr | 0 | 477.25 | NEG |   | TUS-4471 rollover | Y | Register passed zero |
| 0306765-02 | 32477758 | 0047933, 30 Apr | 0047933, 30 Apr | 0 | 172.93 | NEG |   | TUS-4471 rollover | Y | Register passed zero |
| 0304076-03 | 54662089 | 001092, 30 Apr | 001092, 30 Apr | 15.53 | 21.77 |   |   | TUS-4526 meter exchange | Y | Old meter now uses its own multiplier and unit. No exception code in either version |
| 0304934-01 | N1578904 | 0001496, 30 Apr | 0001496, 30 Apr | 26.08 | 29.84 |   |   | TUS-4526 meter exchange | Y | Old meter now uses its own multiplier and unit. No exception code in either version |
| 0305340-01 | 41904541 | 001186, 30 Apr | 001186, 30 Apr | 17.98 | 31.66 |   |   | TUS-4526 meter exchange | Y | Old meter now uses its own multiplier and unit. No exception code in either version |
| 0306889-01 | N3803542 | 0001130, 30 Apr | 0001130, 30 Apr | 20.88 | 24.12 |   |   | TUS-4526 meter exchange | Y | Old meter now uses its own multiplier and unit. No exception code in either version |
| 0304675-01 | N6040767 | 817016, 30 Apr | 817016, 30 Apr | 227.48 | 227.49 |   |   | TUS-4502 gallon rounding; TUS-4533 rows sent twice | Y | 5.2.3 wrote the line twice |
| 0304680-04 | 48878913 | 80678, 30 Apr | 80678, 30 Apr | 67.8 | 67.8 |   |   | TUS-4533 rows sent twice | Y | 5.2.3 wrote the line twice |
| 0304695-01 | 36807101 | 424357, 30 Apr | 424357, 30 Apr | 129.1 | 129.1 |   |   | TUS-4533 rows sent twice | Y | 5.2.3 wrote the line twice |
| 0304723-01 | N5685459 | 0715344, 30 Apr | 0715344, 30 Apr | 12.16 | 12.16 |   |   | TUS-4533 rows sent twice | Y | 5.2.3 wrote the line twice |
| 0304740-01 | T8183766 | 265836, 30 Apr | 265836, 30 Apr | 818.01 | 818.01 |   |   | TUS-4533 rows sent twice | Y | 5.2.3 wrote the line twice |
| 0304755-01 | 56786110 | 10485, 30 Apr | 10485, 30 Apr | 7.7 | 7.7 |   |   | TUS-4533 rows sent twice | Y | 5.2.3 wrote the line twice |
| 0304777-01 | 86320199 | 058584, 30 Apr | 058584, 30 Apr | 4.05 | 4.05 |   |   | TUS-4533 rows sent twice | Y | 5.2.3 wrote the line twice |
| 0304797-01 | 32552241 | 075320, 30 Apr | 075320, 30 Apr | 8.78 | 8.78 |   |   | TUS-4533 rows sent twice | Y | 5.2.3 wrote the line twice |
| 0304822-04 | N9452314 | 0729497, 30 Apr | 0729497, 30 Apr | 19.95 | 19.95 |   |   | TUS-4533 rows sent twice | Y | 5.2.3 wrote the line twice |
| 0304833-02 | 31719160 | 028038, 30 Apr | 028038, 30 Apr | 6.9 | 6.9 |   |   | TUS-4533 rows sent twice | Y | 5.2.3 wrote the line twice |
| 0305897-01 | 49435023 | 0481239, 30 Apr | 0481302, 30 Apr | 18.13 | 18.76 |   |   | TUS-4518 evening read | Y | 5.2.3 used the read of the evening of 29 Apr |
| 0305902-04 | N2098394 | 178827, 30 Apr | 179003, 30 Apr | 68.03 | 70.37 |   |   | TUS-4518 evening read | Y | 5.2.3 used the read of the evening of 29 Apr |
| 0305919-01 | 59478656 | 430205, 30 Apr | 430401, 30 Apr | 75.76 | 78.38 |   |   | TUS-4518 evening read | Y | 5.2.3 used the read of the evening of 29 Apr |
| 0305936-01 | 80250683 | 368698, 30 Apr | 368948, 30 Apr | 96.74 | 100.08 |   |   | TUS-4518 evening read | Y | 5.2.3 used the read of the evening of 29 Apr |
| 0305951-03 | 20829113 | 138375, 30 Apr | 138611, 30 Apr | 91.57 | 94.73 |   |   | TUS-4518 evening read | Y | 5.2.3 used the read of the evening of 29 Apr |
| 0305957-01 | T7034958 | 075341, 30 Apr | 075447, 30 Apr | 539.49 | 558.14 |   |   | TUS-4518 evening read | Y | 5.2.3 used the read of the evening of 29 Apr |
| 0305977-01 | N4435144 | 8054, 30 Apr | 8055, 30 Apr | 54 | 55 |   |   | TUS-4518 evening read | Y | 5.2.3 used the read of the evening of 29 Apr |
| 0306004-01 | 86727876 | 2364, 30 Apr | 2367, 30 Apr | 71 | 74 |   |   | TUS-4518 evening read | Y | 5.2.3 used the read of the evening of 29 Apr |
| 0306026-01 | 41778016 | 34296, 30 Apr | 34308, 30 Apr | 33.4 | 34.6 |   |   | TUS-4518 evening read | Y | 5.2.3 used the read of the evening of 29 Apr |
| 0306031-04 | N3049251 | 071973, 30 Apr | 072185, 30 Apr | 82.22 | 85.05 |   |   | TUS-4518 evening read | Y | 5.2.3 used the read of the evening of 29 Apr |
| 0306056-01 | N9384686 | 121135, 30 Apr | 121590, 30 Apr | 1321.8 | 1367.3 | HI | HI | TUS-4518 evening read | Y | 5.2.3 used the read of the evening of 29 Apr |
| 0306068-01 | 28727249 | 0885636, 30 Apr | 0886723, 30 Apr | 42.12 | 43.57 |   |   | TUS-4518 evening read | Y | 5.2.3 used the read of the evening of 29 Apr |
| 0306092-01 | 35683428 | 092282, 30 Apr | 092333, 30 Apr | 14.66 | 15.17 |   |   | TUS-4518 evening read | Y | 5.2.3 used the read of the evening of 29 Apr |
| 0306095-02 | N5750149 | 64105, 30 Apr | 64124, 30 Apr | 56.1 | 58 |   |   | TUS-4518 evening read | Y | 5.2.3 used the read of the evening of 29 Apr |
| 0306124-01 | N4458179 | 094816, 30 Apr | 094970, 30 Apr | 45.02 | 46.56 |   |   | TUS-4518 evening read | Y | 5.2.3 used the read of the evening of 29 Apr |
| 0306142-02 | 32317070 | 05731, 30 Apr | 05739, 30 Apr | 24.6 | 25.4 |   |   | TUS-4518 evening read | Y | 5.2.3 used the read of the evening of 29 Apr |
| 0306165-02 | 61645309 | 048736, 30 Apr | 048839, 30 Apr | 29.75 | 30.78 |   |   | TUS-4518 evening read | Y | 5.2.3 used the read of the evening of 29 Apr |
| 0306187-02 | 50254275 | 21137, 30 Apr | 21143, 30 Apr | 18.4 | 19 |   |   | TUS-4518 evening read | Y | 5.2.3 used the read of the evening of 29 Apr |
| 0306206-02 | 41818251 | 062504, 30 Apr | 062532, 30 Apr | 104.68 | 108.42 |   |   | TUS-4518 evening read | Y | 5.2.3 used the read of the evening of 29 Apr |
| 0306247-02 | 34982929 | 102443, 30 Apr | 102491, 30 Apr | 138.8 | 143.6 |   |   | TUS-4518 evening read | Y | 5.2.3 used the read of the evening of 29 Apr |
| 0306270-01 | 31570147 | 063083, 30 Apr | 063116, 30 Apr | 94.2 | 97.5 |   |   | TUS-4518 evening read | Y | 5.2.3 used the read of the evening of 29 Apr |
| 0306274-02 | 61047032 | 061729, 30 Apr | 061749, 30 Apr | 76.34 | 79.01 |   |   | TUS-4518 evening read | Y | 5.2.3 used the read of the evening of 29 Apr |
| 0306295-01 | 63757043 | 055212, 30 Apr | 055259, 30 Apr | 18.2 | 18.82 |   |   | TUS-4518 evening read | Y | 5.2.3 used the read of the evening of 29 Apr |
| 0306323-01 | N8155181 | 20452, 30 Apr | 20465, 30 Apr | 34.2 | 35.5 |   |   | TUS-4518 evening read | Y | 5.2.3 used the read of the evening of 29 Apr |
| 0306349-02 | T6598947 | 095369, 30 Apr | 095470, 30 Apr | 366.04 | 378.54 |   |   | TUS-4518 evening read | Y | 5.2.3 used the read of the evening of 29 Apr |
| 0306372-04 | 76319647 | 459064, 30 Apr | 459390, 30 Apr | 126.34 | 130.7 |   |   | TUS-4518 evening read | Y | 5.2.3 used the read of the evening of 29 Apr |
| 0306396-04 | 38878366 | 78474, 30 Apr | 78506, 30 Apr | 91.5 | 94.7 |   |   | TUS-4518 evening read | Y | 5.2.3 used the read of the evening of 29 Apr |

… (71 more rows in the original file)

**Sheet: Issues**

| CC-07  Issues |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Severity: 1 = wrong bill or file rejected. 2 = wrong result in some conditions, or needs a manual step. 3 = cosmetic. |   |   |   |   |   |   |
| Issue no. | Severity | Description | How to reproduce | Expected / actual | Accounts or cycles affected | Correction needed |
| 1 | 1 | The total on the trailer does not match the lines above it. Since TUS-4502 the program adds up the use figures before they are rounded, but prints each line rounded. Harbor CIS checks the total and rejects the whole file when it is different. New in 5.2.4; 5.2.3 is right. | python mrx\_5.2.4.py on the April files, then add up columns 53-62 of the detail lines.<br>Smallest case: cases/trailer\_gal\_\*\_202605, three accounts of 751 gallons each.<br>Tests 27, 29, 103-104, 106-108, 110-115. | MVWD-IF-03 section 5: the total is the sum of the printed figures.<br>April: lines add to 28,211.35, trailer says 28,211.31.<br>Three-account case: lines add to 3.00, trailer says 3.01. | Any month, depending on how the hundredths fall. April 2026 fails, and so do 10 of the 12 made-up months. Gallon registers and estimates cause it, so a small or all cubic-foot sample can miss it. | In write\_bill, add up the rounded figure that is printed on each line, not the unrounded one. |
| 2 | 1 | A second, different read on the same day is thrown away. The duplicate check (TUS-4533) compares meter, register and date only, and keeps whichever row comes first. Technicians' reads come last in the file, so it is always the technician's read that is lost, even when the automatic read failed and … | python mrx\_5.2.4.py on the April files, account 0303041-01: automatic read 191670 at 02:39, technician read 181457 at 13:11 the same day.<br>Tests 63-69, 74-79, 103-115. | Rule 4.2: the latest usable read counts, and only rows with the same meter, register, time and value are duplicates.<br>0303041-01: expected 46.25 CCF, code M. Actual 148.38 CCF, code A, HI.<br>When every automatic read failed, the account is estimated although there is a good read (test 76). | Every month that has a technician's read on the close date. Seven accounts in April: 0302570-02, 0303041-01, 0303769-01, 0304152-01, 0305233-01, 0307129-01, 0307507-03. Only two of the seven get an exception code, so the others would go out unnoticed. | In load\_reads, drop a row only if meter, register, read time and read value are all the same as a row already loaded. |
| 3 | 2 | Route 10 is still a day early in winter. The program takes four hours off UTC all year, which is right only in daylight time. In standard time it is five hours, so a read at 23:05 to 23:50 on the close date is treated as the next day and skipped. This is the fault TUS-4518 was meant to cure. 5.2.3 … | Cases for the closes of November to February: cases/cases\_\*\_202611 to \_202702.<br>Tests 39-42, 47, 110-113.<br>The MVWD ticket for this was raised on 3 February. Tidemark's check was on the March close, which is in daylight time. | Rule 4.1: dates are local, in the time zone set in mrx.ini.<br>Route 10, January close: expected the read of 31 Jan. Actual: the read of 30 Jan, printed as 31 Jan.<br>If only the close-date read came in, the account is estimated (test 47). | All of route 10 (34 accounts), closes of November, December, January and February. November bills are one day's use short, and the March bill makes it up, so no water is lost. Routes 07 and 01 are correct all year. | In parse\_ts, convert to the time zone named in mrx.ini (America/New\_York) with the daylight-time rule, not a fixed four hours. Note for Tidemark: on Windows, Python's zoneinfo needs the tzdata package, and the release notes say no extra packages. |
| 4 | 3 | For information, not a fault in 5.2.4. Reads from the meter of a removed account (status R) are listed as UNK in the exception file. MVWD-IF-03 does not say clearly whether they should be. Both versions do the same. | cases/other\_\*\_202605, meter TEST0077. Test 99. | Section 6 lists meters "not on the master"; section 3.1 says MRX ignores R rows. Either reading is possible. | None in April: the two removed accounts sent no reads. | None from Tidemark. Make the wording clear at the next revision of MVWD-IF-03. |

## MRX\_5.2.4\_test\_files.zip

[Open the file](output/MRX_5.2.4_test_files.zip) · ZIP archive, 377 KB

```
MRX_5.2.4_test_files/results.csv  (29,771 bytes)
MRX_5.2.4_test_files/spec_calc.py  (7,547 bytes)
MRX_5.2.4_test_files/make_year.py  (8,385 bytes)
MRX_5.2.4_test_files/make_cases.py  (19,286 bytes)
MRX_5.2.4_test_files/README.txt  (2,771 bytes)
MRX_5.2.4_test_files/check_month.py  (2,812 bytes)
MRX_5.2.4_test_files/run_tests.py  (13,026 bytes)
MRX_5.2.4_test_files/cases/cases_master_202610.csv  (294 bytes)
MRX_5.2.4_test_files/cases/trailer_cf_master_202605.csv  (510 bytes)
MRX_5.2.4_test_files/cases/cases_master_202611.csv  (402 bytes)
MRX_5.2.4_test_files/cases/cases_reads_202611.csv  (443 bytes)
MRX_5.2.4_test_files/cases/cases_reads_202701.csv  (815 bytes)
MRX_5.2.4_test_files/cases/cases_reads_202605.csv  (14,566 bytes)
MRX_5.2.4_test_files/cases/other_master_202605.csv  (431 bytes)
MRX_5.2.4_test_files/cases/expected_april.csv  (2,237 bytes)
MRX_5.2.4_test_files/cases/cases_reads_202702.csv  (251 bytes)
MRX_5.2.4_test_files/cases/other_reads_202605.csv  (699 bytes)
MRX_5.2.4_test_files/cases/cases_master_202612.csv  (294 bytes)
MRX_5.2.4_test_files/cases/trailer_cf_reads_202605.csv  (635 bytes)
MRX_5.2.4_test_files/cases/cases_master_202701.csv  (618 bytes)
MRX_5.2.4_test_files/cases/cases_master_202702.csv  (294 bytes)
MRX_5.2.4_test_files/cases/cases_master_202605.csv  (8,063 bytes)
MRX_5.2.4_test_files/cases/cases_reads_202612.csv  (251 bytes)
MRX_5.2.4_test_files/cases/trailer_gal_reads_202605.csv  (644 bytes)
MRX_5.2.4_test_files/cases/cases_master_202703.csv  (402 bytes)
MRX_5.2.4_test_files/cases/cases_reads_202703.csv  (443 bytes)
MRX_5.2.4_test_files/cases/trailer_gal_master_202605.csv  (516 bytes)
MRX_5.2.4_test_files/cases/cases_reads_202610.csv  (251 bytes)
MRX_5.2.4_test_files/cases/expected.csv  (7,790 bytes)
MRX_5.2.4_test_files/year/SIM_reads_202703.csv  (79,324 bytes)
MRX_5.2.4_test_files/year/SIM_reads_202611.csv  (79,032 bytes)
MRX_5.2.4_test_files/year/SIM_reads_202702.csv  (79,726 bytes)
MRX_5.2.4_test_files/year/SIM_master_202704.csv  (38,136 bytes)
MRX_5.2.4_test_files/year/SIM_master_202608.csv  (38,117 bytes)
MRX_5.2.4_test_files/year/SIM_reads_202608.csv  (79,109 bytes)
MRX_5.2.4_test_files/year/SIM_master_202703.csv  (38,137 bytes)
MRX_5.2.4_test_files/year/SIM_master_202702.csv  (38,136 bytes)
MRX_5.2.4_test_files/year/SIM_reads_202704.csv  (79,595 bytes)
MRX_5.2.4_test_files/year/SIM_master_202605.csv  (38,107 bytes)
MRX_5.2.4_test_files/year/SIM_master_202611.csv  (38,134 bytes)
MRX_5.2.4_test_files/year/SIM_reads_202606.csv  (79,585 bytes)
MRX_5.2.4_test_files/year/SIM_master_202610.csv  (38,132 bytes)
MRX_5.2.4_test_files/year/SIM_master_202612.csv  (38,131 bytes)
MRX_5.2.4_test_files/year/SIM_reads_202605.csv  (79,583 bytes)
MRX_5.2.4_test_files/year/SIM_master_202606.csv  (38,117 bytes)
MRX_5.2.4_test_files/year/SIM_master_202701.csv  (38,137 bytes)
MRX_5.2.4_test_files/year/SIM_master_202607.csv  (38,117 bytes)
MRX_5.2.4_test_files/year/SIM_reads_202609.csv  (79,615 bytes)
MRX_5.2.4_test_files/year/SIM_reads_202701.csv  (79,339 bytes)
MRX_5.2.4_test_files/year/SIM_reads_202612.csv  (80,012 bytes)
MRX_5.2.4_test_files/year/SIM_master_202609.csv  (38,128 bytes)
MRX_5.2.4_test_files/year/SIM_reads_202607.csv  (79,228 bytes)
MRX_5.2.4_test_files/year/SIM_reads_202610.csv  (79,057 bytes)
MRX_5.2.4_test_files/program/mrx_5.2.3.py  (7,978 bytes)
MRX_5.2.4_test_files/program/mrx_5.2.4.py  (8,266 bytes)
MRX_5.2.4_test_files/program/mrx.ini  (501 bytes)
MRX_5.2.4_test_files/april/BILL_202604_5.2.3.txt  (27,520 bytes)
MRX_5.2.4_test_files/april/EXC_202604_5.2.4.csv  (941 bytes)
MRX_5.2.4_test_files/april/BILL_202604_5.2.4.txt  (26,840 bytes)
MRX_5.2.4_test_files/april/reads_202604.csv  (79,974 bytes)
MRX_5.2.4_test_files/april/master_202604.csv  (38,103 bytes)
MRX_5.2.4_test_files/april/EXC_202604_5.2.3.csv  (1,039 bytes)
```
