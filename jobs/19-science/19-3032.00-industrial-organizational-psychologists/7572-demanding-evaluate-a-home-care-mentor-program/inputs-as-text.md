# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## branch\_reference.xlsx

[Open the file](inputs/branch_reference.xlsx) · Excel workbook, 8 KB

**Sheet: Branches**

| branch | name | state | opened | active clients (May 2026) | Medicaid waiver share of hours | Steady Hands go-live | group |
|---|---|---|---|---|---|---|---|
| GA01 | Savannah Midtown | GA | 1998 | 253 | 77% | 2025-04-01 | First group |
| GA02 | Pooler | GA | 2011 | 180 | 77% | 2025-08-01 | Second group |
| GA03 | Richmond Hill | GA | 2014 | 146 | 70% | 2025-08-01 | Second group |
| GA04 | Hinesville | GA | 2003 | 207 | 64% | 2025-04-01 | First group |
| GA05 | Statesboro | GA | 2005 | 182 | 59% | 2025-04-01 | First group |
| GA06 | Brunswick | GA | 2001 | 187 | 67% | 2025-04-01 | First group |
| GA07 | Jesup | GA | 2012 | 126 | 67% |   | Not in program |
| GA08 | Waycross | GA | 2006 | 137 | 59% | 2025-04-01 | First group |
| GA09 | Vidalia | GA | 2016 | 101 | 59% |   | Not in program |
| GA10 | St. Marys | GA | 2013 | 126 | 81% |   | Not in program |
| SC01 | Bluffton | SC | 2009 | 172 | 73% | 2025-08-01 | Second group |
| SC02 | Beaufort | SC | 2004 | 176 | 63% |   | Not in program |
| SC03 | Walterboro | SC | 2010 | 130 | 68% | 2025-04-01 | First group |
| SC04 | Summerville | SC | 2012 | 197 | 81% |   | Not in program |
| SC05 | North Charleston | SC | 2007 | 263 | 79% | 2025-08-01 | Second group |
| SC06 | Mount Pleasant | SC | 2015 | 200 | 78% |   | Not in program |
| SC07 | Georgetown | SC | 2017 | 126 | 67% |   | Not in program |
| SC08 | Orangeburg | SC | 2008 | 162 | 69% | 2025-08-01 | Second group |

**Sheet: Starting pay**

| state | effective for hires on or after | PCA start | CNA start | note |
|---|---|---|---|---|
| GA | 2021-07-01 | 11 | 12.5 |   |
| GA | 2023-07-01 | 12.25 | 13.75 |   |
| GA | 2025-07-01 | 13.75 | 15.25 | Georgia waiver rate increase. Current aides trued up at their anniversary. |
| SC | 2021-07-01 | 11.25 | 12.75 |   |
| SC | 2023-07-01 | 12.5 | 14 |   |
| SC | 2025-01-01 | 12.75 | 14.25 |   |

**Sheet: Field notes**

| file | field | meaning |
|---|---|---|
| HRIS | (whole file) | Every aide on the roster at any point from 01/01/2024 through 05/31/2026. Anyone who left before 2024 is not in it. |
| HRIS | hire\_branch / current\_branch | Branch that hired them / where they sit today. |
| HRIS | hire\_date | Date paperwork cleared. First visit is usually within the week. |
| HRIS | start\_rate | Hourly rate at hire. |
| HRIS | rehire | Y if they worked for us some time before. |
| HRIS | status | Active, PRN (on the books, no regular schedule), LOA (approved leave), Terminated. As of 05/31/2026. |
| HRIS | term\_date | Date HR closed the file. |
| HRIS | term\_code | V01 other job, V02 schedule/hours, V03 transportation, V04 health or family, V07 no reason given, V09 never started, I10 attendance, I12 conduct, I15 credential lapse. |
| EVV | (whole file) | Electronic visit verification, the clock-in/clock-out system. One line per aide who has ever clocked a visit. System went live 01/04/2021. |
| EVV | LastVisit | Last clocked visit through 05/31/2026. |
| EVV | VisitsLast30d | Visits clocked 05/02/2026 to 05/31/2026. |
| Both | aide\_id / AideID | Same number in both systems. Stays with the aide if they change branch. |

## evv\_visit\_summary\_2026-05-31.csv

[Open the file](inputs/evv_visit_summary_2026-05-31.csv) · CSV table, 347 KB

| AideID | FirstVisit | LastVisit | VisitsTotal | VisitsLast30d |
|---|---|---|---|---|
| SG11101 | 2021-01-04 | 2026-05-29 | 1552 | 29 |
| SG26562 | 2025-10-17 | 2026-01-21 | 133 | 0 |
| SG12205 | 2021-12-05 | 2025-10-11 | 1442 | 0 |
| SG12693 | 2022-07-09 | 2026-04-04 | 1733 | 0 |
| SG26648 | 2025-10-23 | 2026-05-31 | 315 | 31 |
| SG14924 | 2024-01-30 | 2024-05-30 | 164 | 0 |
| SG29265 | 2026-03-24 | 2026-05-28 | 76 | 35 |
| SG29529 | 2026-04-06 | 2026-05-26 | 49 | 18 |
| SG11415 | 2021-01-04 | 2026-05-27 | 2268 | 23 |
| SG19486 | 2024-09-29 | 2024-09-29 | 1 | 0 |
| SG20451 | 2024-11-20 | 2025-01-07 | 57 | 0 |
| SG24857 | 2025-07-22 | 2025-10-18 | 100 | 0 |
| SG12613 | 2022-06-05 | 2026-05-30 | 1266 | 26 |
| SG14752 | 2024-01-23 | 2024-03-14 | 45 | 0 |
| SG24944 | 2025-07-30 | 2026-05-31 | 385 | 32 |
| SG25873 | 2025-09-15 | 2026-05-29 | 289 | 34 |
| SG12761 | 2022-08-07 | 2026-05-30 | 1142 | 38 |
| SG27189 | 2025-11-20 | 2026-05-31 | 272 | 30 |
| SG16205 | 2024-04-15 | 2024-07-14 | 73 | 0 |
| SG26836 | 2025-11-05 | 2026-05-30 | 277 | 37 |
| SG25717 | 2025-09-04 | 2026-05-31 | 210 | 30 |
| SG16716 | 2024-05-13 | 2024-05-16 | 4 | 0 |
| SG27232 | 2025-11-23 | 2026-05-28 | 273 | 25 |
| SG23197 | 2025-04-30 | 2026-05-29 | 468 | 21 |
| SG25786 | 2025-09-06 | 2026-03-12 | 202 | 0 |
| SG23310 | 2025-05-05 | 2026-05-27 | 450 | 28 |
| SG23381 | 2025-05-09 | 2025-08-20 | 148 | 0 |
| SG24949 | 2025-07-26 | 2026-05-30 | 416 | 24 |
| SG10899 | 2021-01-04 | 2026-01-30 | 2669 | 0 |
| SG23169 | 2025-04-26 | 2026-05-31 | 510 | 30 |
| SG16648 | 2024-05-04 | 2024-09-05 | 103 | 0 |
| SG12679 | 2022-06-28 | 2026-05-31 | 1865 | 40 |
| SG29788 | 2026-04-22 | 2026-05-29 | 46 | 28 |
| SG14457 | 2024-01-04 | 2026-01-21 | 826 | 0 |
| SG19844 | 2024-10-15 | 2025-09-28 | 343 | 0 |
| SG25014 | 2025-08-01 | 2025-11-15 | 86 | 0 |
| SG12733 | 2022-07-27 | 2025-01-08 | 943 | 0 |
| SG19262 | 2024-09-19 | 2026-05-28 | 592 | 33 |
| SG11509 | 2021-01-04 | 2024-07-12 | 1110 | 0 |
| SG14754 | 2024-01-21 | 2024-07-22 | 142 | 0 |
| SG27592 | 2025-12-18 | 2026-05-29 | 139 | 28 |
| SG21135 | 2025-01-01 | 2025-01-21 | 23 | 0 |
| SG22118 | 2025-03-02 | 2025-04-18 | 49 | 0 |
| SG23719 | 2025-05-25 | 2025-08-04 | 94 | 0 |
| SG25633 | 2025-09-03 | 2026-04-25 | 269 | 0 |
| SG18635 | 2024-08-17 | 2024-08-17 | 1 | 0 |
| SG29358 | 2026-03-26 | 2026-05-31 | 60 | 25 |
| SG24238 | 2025-06-19 | 2025-07-06 | 19 | 0 |
| SG12012 | 2021-08-21 | 2024-01-19 | 1209 | 0 |
| SG18109 | 2024-07-21 | 2025-02-08 | 208 | 0 |
| SG19377 | 2024-09-24 | 2025-01-04 | 110 | 0 |
| SG20244 | 2024-11-11 | 2025-06-01 | 210 | 0 |
| SG25112 | 2025-08-03 | 2025-08-03 | 1 | 0 |
| SG27457 | 2025-12-10 | 2026-05-27 | 176 | 19 |
| SG25907 | 2025-09-14 | 2026-05-31 | 270 | 29 |
| SG28363 | 2026-02-02 | 2026-05-30 | 157 | 31 |
| SG13040 | 2022-12-12 | 2025-07-16 | 739 | 0 |
| SG26444 | 2025-10-13 | 2026-05-31 | 277 | 39 |
| SG28455 | 2026-02-07 | 2026-05-31 | 143 | 38 |

… (9,738 more rows in the original file)

## hris\_aide\_extract\_2026-05-31.csv

[Open the file](inputs/hris_aide_extract_2026-05-31.csv) · CSV table, 587 KB

| aide\_id | hire\_branch | current\_branch | position | hire\_date | start\_rate | rehire | status | term\_date | term\_code |
|---|---|---|---|---|---|---|---|---|---|
| SG10314 | GA05 | GA05 | PCA | 03/07/2016 | 9.50 | N | Terminated | 08/21/2025 | V01 |
| SG10315 | GA05 | GA05 | CNA | 03/11/2016 | 11.00 | N | Active |   |   |
| SG10316 | SC07 | SC07 | CNA | 03/11/2016 | 11.25 | N | Terminated | 04/01/2025 | V01 |
| SG10319 | SC07 | SC07 | CNA | 03/11/2016 | 11.25 | N | Terminated | 05/26/2025 | V01 |
| SG10320 | GA03 | GA03 | PCA | 03/15/2016 | 9.50 | N | Terminated | 12/01/2025 | V02 |
| SG10321 | SC04 | SC04 | CNA | 03/16/2016 | 11.25 | N | Active |   |   |
| SG10322 | SC01 | SC01 | PCA | 03/18/2016 | 9.75 | N | Active |   |   |
| SG10323 | SC04 | SC04 | PCA | 03/23/2016 | 9.75 | N | Active |   |   |
| SG10326 | SC06 | SC06 | PCA | 03/25/2016 | 9.75 | N | Terminated | 07/11/2024 | V03 |
| SG10329 | SC07 | SC07 | PCA | 03/25/2016 | 9.75 | N | Terminated | 03/16/2025 | V02 |
| SG10330 | GA01 | GA01 | PCA | 03/29/2016 | 9.50 | N | Terminated | 02/03/2024 | V02 |
| SG10331 | GA06 | GA06 | CNA | 04/05/2016 | 11.00 | N | Terminated | 11/25/2024 | V02 |
| SG10332 | GA01 | GA01 | PCA | 04/08/2016 | 9.50 | N | Terminated | 01/12/2025 | I12 |
| SG10335 | SC08 | SC08 | PCA | 04/12/2016 | 9.75 | N | Terminated | 01/25/2025 | V07 |
| SG10338 | GA03 | GA03 | CNA | 04/14/2016 | 11.00 | N | Active |   |   |
| SG10340 | SC01 | SC01 | CNA | 04/14/2016 | 11.25 | N | Terminated | 07/11/2025 | V01 |
| SG10341 | SC07 | SC07 | PCA | 04/14/2016 | 9.75 | N | Terminated | 07/12/2025 | V04 |
| SG10342 | GA01 | GA01 | CNA | 04/15/2016 | 11.00 | N | Terminated | 04/29/2025 | I10 |
| SG10345 | GA06 | GA06 | PCA | 04/15/2016 | 9.50 | N | Terminated | 08/26/2025 | V04 |
| SG10346 | GA05 | GA05 | PCA | 04/20/2016 | 9.50 | N | Active |   |   |
| SG10347 | GA06 | GA06 | PCA | 04/20/2016 | 9.50 | N | Active |   |   |
| SG10348 | GA05 | GA05 | PCA | 04/22/2016 | 9.50 | N | Terminated | 07/18/2024 | V07 |
| SG10351 | GA03 | GA03 | PCA | 04/25/2016 | 9.50 | N | Terminated | 11/10/2024 | I10 |
| SG10354 | GA07 | GA07 | PCA | 04/29/2016 | 9.50 | N | Terminated | 03/21/2024 | V02 |
| SG10356 | SC05 | SC05 | CNA | 05/02/2016 | 11.25 | N | Active |   |   |
| SG10359 | GA07 | GA07 | PCA | 05/05/2016 | 9.50 | N | Terminated | 07/11/2025 | V07 |
| SG10362 | SC08 | SC08 | PCA | 05/05/2016 | 9.75 | N | Active |   |   |
| SG10364 | GA05 | GA05 | CNA | 05/06/2016 | 11.00 | N | Terminated | 03/22/2026 | V04 |
| SG10365 | GA04 | GA04 | PCA | 05/13/2016 | 9.50 | Y | Terminated | 02/14/2026 | V01 |
| SG10366 | GA05 | GA05 | PCA | 05/13/2016 | 9.50 | N | Active |   |   |
| SG10369 | GA04 | GA04 | CNA | 05/16/2016 | 11.00 | N | Active |   |   |
| SG10370 | GA04 | GA04 | PCA | 05/18/2016 | 9.50 | Y | Terminated | 11/27/2024 | V02 |
| SG10371 | SC06 | SC06 | PCA | 05/18/2016 | 9.75 | N | Active |   |   |
| SG10374 | SC05 | SC05 | PCA | 05/20/2016 | 9.75 | N | PRN |   |   |
| SG10377 | SC03 | SC03 | CNA | 05/23/2016 | 11.25 | N | Terminated | 05/01/2024 | V01 |
| SG10378 | SC06 | SC06 | CNA | 05/27/2016 | 11.25 | Y | Active |   |   |
| SG10379 | GA08 | GA08 | PCA | 06/02/2016 | 9.50 | N | Active |   |   |
| SG10381 | SC08 | SC08 | PCA | 06/03/2016 | 9.75 | N | Active |   |   |
| SG10384 | SC01 | SC01 | CNA | 06/06/2016 | 11.25 | N | Terminated | 06/11/2024 | V02 |
| SG10386 | GA08 | GA08 | PCA | 06/17/2016 | 9.50 | N | Active |   |   |
| SG10389 | SC08 | SC08 | PCA | 06/17/2016 | 9.75 | N | PRN |   |   |
| SG10391 | SC06 | SC06 | PCA | 06/20/2016 | 9.75 | N | Active |   |   |
| SG10393 | GA01 | GA01 | PCA | 06/22/2016 | 9.50 | Y | Active |   |   |
| SG10395 | SC03 | SC03 | PCA | 06/22/2016 | 9.75 | N | Active |   |   |
| SG10398 | SC05 | SC05 | CNA | 06/24/2016 | 11.25 | N | Terminated | 03/28/2025 | V03 |
| SG10400 | GA08 | GA08 | PCA | 06/29/2016 | 9.50 | N | Terminated | 09/12/2025 | I10 |
| SG10403 | SC01 | SC01 | PCA | 07/04/2016 | 9.75 | N | Active |   |   |
| SG10406 | GA01 | GA01 | PCA | 07/08/2016 | 9.50 | N | Terminated | 01/17/2025 | V01 |
| SG10407 | SC08 | SC08 | PCA | 07/08/2016 | 9.75 | N | Active |   |   |
| SG10409 | GA02 | GA02 | PCA | 07/14/2016 | 9.50 | N | Terminated | 06/20/2025 | V07 |
| SG10412 | GA05 | GA05 | CNA | 07/22/2016 | 11.00 | N | Terminated | 03/10/2026 | V07 |
| SG10413 | GA01 | GA01 | PCA | 07/25/2016 | 9.50 | N | Terminated | 07/01/2025 | V02 |
| SG10415 | SC04 | SC04 | PCA | 07/25/2016 | 9.75 | N | Active |   |   |
| SG10417 | GA08 | GA08 | CNA | 08/02/2016 | 11.00 | N | Active |   |   |
| SG10418 | SC05 | SC05 | PCA | 08/02/2016 | 9.75 | N | Active |   |   |
| SG10420 | SC04 | SC04 | PCA | 08/08/2016 | 9.75 | N | Terminated | 01/21/2026 | V02 |
| SG10423 | GA05 | GA05 | CNA | 08/12/2016 | 11.00 | N | Terminated | 09/15/2024 | V03 |
| SG10425 | GA03 | GA03 | PCA | 08/19/2016 | 9.50 | N | Active |   |   |
| SG10426 | GA03 | GA03 | PCA | 08/19/2016 | 9.50 | N | Active |   |   |

… (10,132 more rows in the original file)

## keystep\_expansion\_order\_form.pdf

[Open the file](inputs/keystep_expansion_order_form.pdf) · PDF, 3 KB

```
Order form: Steady Hands expansion
Order no. KRP-26-0417. Issued June 5, 2026. Prepared for Luz Gonzalez, Saltgrass Home Care.
Prepared by Russell Graham, Keystep Retention Partners.
What is covered
Steady Hands platform, mentor onboarding and monthly reporting at the seven remaining Saltgrass
branches. Term is 12 months, August 1, 2026 to July 31, 2027. Mentor positions are set at the level
used for your second group and are paid by Saltgrass.
Branch
Mentor positions
Platform fee, 12 months
Stipends, 12 months
GA07 Jesup
4
$7,800
$6,000
GA09 Vidalia
3
$7,800
$4,500
GA10 St. Marys
4
$7,800
$6,000
SC02 Beaufort
5
$7,800
$7,500
SC04 Summerville
7
$7,800
$10,500
SC06 Mount Pleasant
6
$7,800
$9,000
SC07 Georgetown
5
$7,800
$7,500
Total
34
$54,600
$51,000
Mentor paid time is billed through Saltgrass payroll and is not shown.
Terms
• Platform fee is $650 per branch per month when all seven branches are ordered together, and $800
per branch per month for any order of fewer than seven.
• Mentor positions can be changed by Saltgrass at any time. Keystep does not charge for additional
mentor log-ins.
• Fees are payable for the full 12 months. There is no early exit.
• Pricing holds for orders signed on or before June 26, 2026.
• The 11 branches already live renew separately on April 1, 2027 at the current fee.
Saltgrass Home Care
Keystep Retention Partners
Name and date
Name and date
```

## keystep\_results\_summary\_june2026.pdf

[Open the file](inputs/keystep_results_summary_june2026.pdf) · PDF, 70 KB

```
--- page 1 of 3 ---
Steady Hands at Saltgrass Home Care
Results summary, April 2025 to May 2026. Prepared by Russell Graham, Keystep Retention Partners.
June 3, 2026.
Six-month retention has nearly doubled
Before Steady Hands, 35% of new aides at the six launch branches were still on the roster at 180 days.
Since launch it is 69%. That is a gain of 34 points.
The 90-day picture is just as strong at the launch branches: 52% before, 84% since.

--- page 2 of 3 ---
Aides who finish the program stay
Across all 11 program branches, 89% of aides who graduated from Steady Hands were still on the
roster at 180 days, against 15% of those who did not finish or were never matched.
Every contact counts
Retention at 180 days climbs with the number of mentor contacts logged.

--- page 3 of 3 ---
What it has been worth
Steady Hands branches have hired 2,254 aides since going live. At 34 points, that is 766 aides who
would otherwise have left. Using your own figure of $2,640 to replace a new aide, the program has
avoided $2,022,240 in turnover cost.
Your managers agree
Managers at all 11 branches answered our spring survey and gave the program 4.6 out of 5. "Best thing
the company has done for new aides in years," said one.
Where next
The seven branches not yet in the program hired 1,174 aides in the last 12 months. The same gain
there would keep about 399 more of them each year. Our order form for those branches is enclosed.
Method. Retention is the share of aides with no termination date in the Saltgrass HRIS on or before day 180 (or day 90) after
hire. Only aides hired long enough ago to reach that day by May 31, 2026 are counted. Graduates are aides marked Graduated
in the mentor log.
```

## mentor\_program\_log.xlsx

[Open the file](inputs/mentor_program_log.xlsx) · Excel workbook, 92 KB

**Sheet: Mentors**

| mentor\_id | branch | start\_date | end\_date | end\_note |
|---|---|---|---|---|
| SG12042 | GA01 | 2025-04-01 |   |   |
| SG11662 | GA01 | 2025-04-01 |   |   |
| SG12395 | GA01 | 2025-04-01 |   |   |
| SG11843 | GA01 | 2025-04-01 |   |   |
| SG13474 | GA01 | 2025-04-01 | 2025-11-02 | Left agency |
| SG10559 | GA01 | 2025-04-01 |   |   |
| SG13012 | GA01 | 2025-04-01 |   |   |
| SG12444 | GA01 | 2025-04-01 | 2026-05-01 | Left agency |
| SG13948 | GA01 | 2025-04-01 |   |   |
| SG10342 | GA01 | 2025-04-01 | 2025-04-22 | Left agency |
| SG13708 | GA01 | 2025-04-01 |   |   |
| SG14717 | GA01 | 2025-04-01 | 2026-05-24 | Left agency |
| SG12682 | GA01 | 2025-04-01 |   |   |
| SG10393 | GA01 | 2025-04-01 |   |   |
| SG12505 | GA01 | 2025-04-01 |   |   |
| SG14553 | GA01 | 2025-04-01 |   |   |
| SG12476 | GA01 | 2025-04-01 |   |   |
| SG13585 | GA01 | 2025-04-01 | 2025-04-29 | Left agency |
| SG13920 | GA04 | 2025-04-01 |   |   |
| SG12537 | GA04 | 2025-04-01 |   |   |
| SG11693 | GA04 | 2025-04-01 | 2025-05-24 | Stepped down |
| SG12579 | GA04 | 2025-04-01 |   |   |
| SG11571 | GA04 | 2025-04-01 | 2025-07-15 | Left agency |
| SG10893 | GA04 | 2025-04-01 |   |   |
| SG12401 | GA04 | 2025-04-01 | 2025-06-06 | Left agency |
| SG11400 | GA04 | 2025-04-01 |   |   |
| SG12208 | GA04 | 2025-04-01 |   |   |
| SG13454 | GA04 | 2025-04-01 |   |   |
| SG11272 | GA04 | 2025-04-01 |   |   |
| SG11005 | GA04 | 2025-04-01 |   |   |
| SG14457 | GA04 | 2025-04-01 | 2025-12-21 | Stepped down |
| SG14658 | GA04 | 2025-04-01 |   |   |
| SG12772 | GA04 | 2025-04-01 | 2026-01-08 | Left agency |
| SG12782 | GA05 | 2025-04-01 | 2025-05-24 | Stepped down |
| SG15830 | GA05 | 2025-04-01 |   |   |
| SG10364 | GA05 | 2025-04-01 | 2026-03-18 | Left agency |
| SG12991 | GA05 | 2025-04-01 |   |   |
| SG11800 | GA05 | 2025-04-01 | 2025-12-01 | Stepped down |
| SG12303 | GA05 | 2025-04-01 |   |   |
| SG11676 | GA05 | 2025-04-01 |   |   |
| SG11942 | GA05 | 2025-04-01 |   |   |
| SG13080 | GA05 | 2025-04-01 |   |   |
| SG11957 | GA05 | 2025-04-01 |   |   |
| SG14048 | GA05 | 2025-04-01 |   |   |
| SG14802 | GA05 | 2025-04-01 |   |   |
| SG12300 | GA05 | 2025-04-01 |   |   |
| SG15309 | GA06 | 2025-04-01 |   |   |
| SG13824 | GA06 | 2025-04-01 |   |   |
| SG11174 | GA06 | 2025-04-01 |   |   |
| SG15199 | GA06 | 2025-04-01 | 2025-06-20 | Left agency |
| SG13577 | GA06 | 2025-04-01 |   |   |
| SG15286 | GA06 | 2025-04-01 |   |   |
| SG10643 | GA08 | 2025-04-01 |   |   |
| SG10590 | GA08 | 2025-04-01 |   |   |
| SG13090 | GA08 | 2025-04-01 |   |   |
| SG12235 | GA08 | 2025-04-01 |   |   |
| SG12238 | GA08 | 2025-04-01 |   |   |
| SG13528 | GA08 | 2025-04-01 |   |   |
| SG11683 | GA08 | 2025-04-01 | 2026-04-30 | Left agency |

… (85 more rows in the original file)

**Sheet: Pairings**

| pairing\_id | aide\_id | branch | mentor\_id | paired\_on | closed\_on | close\_reason | contacts\_logged |
|---|---|---|---|---|---|---|---|
| P4001 | SG22706 | GA08 | SG10590 | 2025-04-03 | 2025-07-01 | Graduated | 9 |
| P4002 | SG22690 | GA01 | SG14717 | 2025-04-04 | 2025-06-30 | Graduated | 16 |
| P4003 | SG22714 | GA01 | SG13585 | 2025-04-04 | 2025-04-29 | Reassigned | 2 |
| P4004 | SG22719 | GA04 | SG11005 | 2025-04-04 | 2025-07-02 | Graduated | 9 |
| P4005 | SG22720 | GA05 | SG15830 | 2025-04-04 | 2025-07-02 | Graduated | 13 |
| P4006 | SG22734 | GA01 | SG14553 | 2025-04-05 | 2025-07-03 | Graduated | 15 |
| P4007 | SG22693 | GA01 | SG12682 | 2025-04-06 | 2025-06-30 | Graduated | 19 |
| P4008 | SG22694 | GA04 | SG13920 | 2025-04-06 | 2025-06-30 | Graduated | 13 |
| P4009 | SG22696 | GA06 | SG15199 | 2025-04-09 | 2025-06-20 | Reassigned | 8 |
| P4010 | SG22751 | GA08 | SG13528 | 2025-04-09 | 2025-07-03 | Graduated | 18 |
| P4011 | SG22753 | GA08 | SG13090 | 2025-04-09 | 2025-07-03 | Graduated | 20 |
| P4012 | SG22735 | GA01 | SG13948 | 2025-04-10 | 2025-05-16 | Went quiet | 4 |
| P4013 | SG22783 | GA01 | SG10342 | 2025-04-11 | 2025-04-22 | Reassigned | 0 |
| P4014 | SG22811 | GA01 | SG13012 | 2025-04-11 | 2025-07-07 | Graduated | 16 |
| P4015 | SG22749 | GA06 | SG15309 | 2025-04-11 | 2025-07-03 | Graduated | 6 |
| P4016 | SG22882 | GA08 | SG10643 | 2025-04-12 | 2025-07-10 | Graduated | 13 |
| P4017 | SG22826 | GA05 | SG14802 | 2025-04-13 | 2025-07-08 | Graduated | 11 |
| P4018 | SG22792 | GA08 | SG11683 | 2025-04-13 | 2025-07-06 | Graduated | 15 |
| P4019 | SG22881 | GA08 | SG13485 | 2025-04-13 | 2025-07-10 | Graduated | 12 |
| P4020 | SG22747 | GA06 | SG15286 | 2025-04-14 | 2025-07-03 | Graduated | 7 |
| P4021 | SG22794 | GA08 | SG11975 | 2025-04-14 | 2025-04-26 | Went quiet | 1 |
| P4022 | SG22923 | GA01 | SG11843 | 2025-04-16 | 2025-05-03 | Went quiet | 0 |
| P4023 | SG22874 | GA04 | SG11400 | 2025-04-16 | 2025-07-10 | Graduated | 12 |
| P4024 | SG22844 | GA04 | SG10893 | 2025-04-17 | 2025-07-09 | Graduated | 9 |
| P4025 | SG22699 | GA06 | SG13577 | 2025-04-17 | 2025-06-30 | Graduated | 5 |
| P4026 | SG22880 | GA08 | SG12235 | 2025-04-17 | 2025-07-10 | Graduated | 13 |
| P4027 | SG22855 | SC03 | SG11179 | 2025-04-17 | 2025-07-09 | Graduated | 10 |
| P4028 | SG22867 | GA01 | SG12444 | 2025-04-18 | 2025-07-10 | Graduated | 10 |
| P4029 | SG22933 | GA01 | SG10559 | 2025-04-18 | 2025-07-15 | Graduated | 13 |
| P4030 | SG22924 | GA04 | SG14658 | 2025-04-18 | 2025-07-14 | Graduated | 9 |
| P4031 | SG22938 | GA04 | SG13454 | 2025-04-18 | 2025-07-15 | Graduated | 15 |
| P4032 | SG22847 | GA06 | SG13824 | 2025-04-18 | 2025-05-02 | Went quiet | 0 |
| P4033 | SG23017 | GA08 | SG12238 | 2025-04-19 | 2025-07-17 | Graduated | 14 |
| P4034 | SG22915 | SC03 | SG13055 | 2025-04-19 | 2025-07-13 | Graduated | 12 |
| P4035 | SG22905 | GA01 | SG12444 | 2025-04-20 | 2025-07-13 | Graduated | 13 |
| P4036 | SG22986 | GA01 | SG10393 | 2025-04-20 | 2025-07-24 | Went quiet | 10 |
| P4037 | SG22994 | GA04 | SG12401 | 2025-04-20 | 2025-06-06 | Reassigned | 4 |
| P4038 | SG23011 | GA05 | SG14048 | 2025-04-20 | 2025-07-17 | Graduated | 9 |
| P4039 | SG22926 | GA08 | SG13528 | 2025-04-20 | 2025-07-14 | Graduated | 17 |
| P4040 | SG22927 | GA08 | SG12235 | 2025-04-20 | 2025-07-14 | Graduated | 12 |
| P4041 | SG22911 | GA04 | SG10893 | 2025-04-21 | 2025-05-09 | Went quiet | 2 |
| P4042 | SG22997 | GA04 | SG11571 | 2025-04-21 | 2025-07-15 | Reassigned | 10 |
| P4043 | SG23006 | GA04 | SG14457 | 2025-04-21 | 2025-07-17 | Graduated | 8 |
| P4044 | SG23019 | GA08 | SG13459 | 2025-04-21 | 2025-07-17 | Graduated | 15 |
| P4045 | SG22978 | GA01 | SG13708 | 2025-04-22 | 2025-07-17 | Graduated | 10 |
| P4046 | SG22984 | GA01 | SG12505 | 2025-04-22 | 2025-07-17 | Graduated | 9 |
| P4047 | SG22981 | GA01 | SG13474 | 2025-04-23 | 2025-05-23 | Went quiet | 4 |
| P4048 | SG23008 | GA05 | SG11957 | 2025-04-23 | 2025-07-17 | Graduated | 9 |
| P4049 | SG22941 | GA06 | SG15199 | 2025-04-23 | 2025-06-20 | Reassigned | 3 |
| P4050 | SG22946 | GA08 | SG12641 | 2025-04-23 | 2025-07-15 | Graduated | 11 |
| P4051 | SG23058 | SC03 | SG14031 | 2025-04-23 | 2025-06-15 | Reassigned | 14 |
| P4052 | SG23004 | GA04 | SG11272 | 2025-04-24 | 2025-07-17 | Graduated | 13 |
| P4053 | SG23044 | GA05 | SG11676 | 2025-04-24 | 2025-07-20 | Graduated | 22 |
| P4054 | SG23071 | GA08 | SG10643 | 2025-04-24 | 2025-07-22 | Graduated | 13 |
| P4055 | SG22783 | GA01 | SG12042 | 2025-04-25 | 2025-05-06 | Went quiet | 2 |
| P4056 | SG23001 | GA04 | SG12772 | 2025-04-25 | 2025-07-17 | Graduated | 7 |
| P4057 | SG22877 | GA06 | SG11174 | 2025-04-25 | 2025-07-10 | Graduated | 4 |
| P4058 | SG23053 | GA04 | SG11005 | 2025-04-26 | 2025-05-11 | Went quiet | 1 |
| P4059 | SG23121 | GA04 | SG12772 | 2025-04-27 | 2025-07-24 | Graduated | 12 |

… (2,010 more rows in the original file)

**Sheet: Read me**

- Steady Hands mentor log, kept by Aisha Ortega. Pulled 05/31/2026.
- Mentors: one line per stint. A blank end date means still mentoring.
- Pairings: one line per pairing. If a mentor stops, the new aide is moved to someone else and gets a second line.
- Graduated = still seeing clients at day 90. Went quiet = stopped taking visits before day 90. Blank = still open.
- Contacts = calls, texts and ride-alongs the mentor logged. Some log better than others.

## program\_checkin\_notes.docx

[Open the file](inputs/program_checkin_notes.docx) · Word document, 37 KB

#### Steady Hands check-in notes

Aisha Ortega. Running notes from the monthly branch calls, newest at the bottom.

###### April 9, 2025

All six first-group branches are live. Savannah Midtown has 18 mentors signed up, Hinesville 15, Statesboro 13, Waycross 11, Walterboro 10. Miguel Butler at Brunswick could only get six people to say yes and is going with six for now.

###### May 14, 2025

Platform log-ins sorted. Waycross mentors prefer texting, so their ride-along numbers look low. Walterboro lost power for two days in the storms and caught up the next week.

###### June 11, 2025

First graduates due at the end of the month. Hinesville is doing a little certificate and a gas card. Brunswick still at six. Miguel says the mentors there are good sports about it.

###### July 9, 2025

New Georgia pay scale is in. Pooler and Jesup both say applicants are asking about it by name. Vincent confirmed the second group: Pooler, Richmond Hill, Bluffton, North Charleston, Orangeburg. Second-group budget is about half the mentor positions per branch that the first group had.

###### August 13, 2025

Second group live. Pooler 6 mentors, Bluffton 6, North Charleston 8, Orangeburg 5. Samantha Pierce at Richmond Hill moved some of her own overtime money over and started with 11.

###### September 17, 2025

North Charleston says this is the best thing the company has done for new aides in years. They are asking for shirts. Orangeburg is slow to match people, some are two weeks in before they meet anyone.

###### October 15, 2025

Win-back list is long this month. Got four people back on the schedule at Savannah Midtown and two in Pooler. Pooler also replaced a mentor who left for a hospital job.

###### November 12, 2025

Short call, half the managers out. Hinesville wants to know if mentors can have a fourth aide over the holidays. Told them no, stick to the charter.

###### December 10, 2025

Holiday call-outs everywhere, program and non-program. Brunswick mentors asked whether the \$125 goes up if they have more people. Passed it to Vincent.

###### January 14, 2026

Georgetown is not in the program but the office manager there has started her own buddy list for new hires, on paper, as of this month. Nice idea. Nobody is paid for it.

###### February 11, 2026

Keystep visited North Charleston and Savannah Midtown for photos and quotes. Bluffton found someone for an open mentor spot.

###### March 11, 2026

Talked about what the next seven branches would need. Vincent is working from the second-group numbers for mentor positions because that is what the budget will take.

###### April 15, 2026

Managers rated the program 4.6 out of 5 on the Keystep survey, 11 of 11 replied. Orangeburg asked for two more mentors and was told to wait for the new budget year.

###### May 20, 2026

Pulling the logs for Luz at month end. Summerville, Beaufort and St. Marys have all asked when it is their turn.

## program\_costs.xlsx

[Open the file](inputs/program_costs.xlsx) · Excel workbook, 11 KB

**Sheet: Spend by month**

| Steady Hands: what we have spent, by branch and month |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| From the ledger, April 2025 to May 2026. Aisha's salary is not charged to the program. |   |   |   |   |   |   |
| month | branch | mentors paid | platform fee | mentor stipends | mentor paid time | total |
| 2025-04-01 | GA01 | 18 | 650 | 2250 | 1848.44 | 4748.44 |
| 2025-04-01 | GA04 | 15 | 650 | 1875 | 1186.25 | 3711.25 |
| 2025-04-01 | GA05 | 13 | 650 | 1625 | 767.81 | 3042.81 |
| 2025-04-01 | GA06 | 6 | 650 | 750 | 475.31 | 1875.31 |
| 2025-04-01 | GA08 | 11 | 650 | 1375 | 1425.94 | 3450.94 |
| 2025-04-01 | SC03 | 10 | 650 | 1250 | 446.88 | 2346.88 |
| 2025-05-01 | GA01 | 16 | 650 | 2000 | 2376.56 | 5026.56 |
| 2025-05-01 | GA04 | 15 | 650 | 1875 | 1226.88 | 3751.88 |
| 2025-05-01 | GA05 | 13 | 650 | 1625 | 1665.62 | 3940.62 |
| 2025-05-01 | GA06 | 6 | 650 | 750 | 1100.94 | 2500.94 |
| 2025-05-01 | GA08 | 11 | 650 | 1375 | 1405.62 | 3430.62 |
| 2025-05-01 | SC03 | 10 | 650 | 1250 | 914.06 | 2814.06 |
| 2025-06-01 | GA01 | 18 | 650 | 2250 | 2120.62 | 5020.62 |
| 2025-06-01 | GA04 | 14 | 650 | 1750 | 2031.25 | 4431.25 |
| 2025-06-01 | GA05 | 13 | 650 | 1625 | 1462.5 | 3737.5 |
| 2025-06-01 | GA06 | 6 | 650 | 750 | 1369.06 | 2769.06 |
| 2025-06-01 | GA08 | 11 | 650 | 1375 | 1734.69 | 3759.69 |
| 2025-06-01 | SC03 | 7 | 650 | 875 | 1377.19 | 2902.19 |
| 2025-07-01 | GA01 | 18 | 650 | 2250 | 1933.75 | 4833.75 |
| 2025-07-01 | GA04 | 14 | 650 | 1750 | 1543.75 | 3943.75 |
| 2025-07-01 | GA05 | 13 | 650 | 1625 | 1206.56 | 3481.56 |
| 2025-07-01 | GA06 | 6 | 650 | 750 | 869.38 | 2269.38 |
| 2025-07-01 | GA08 | 11 | 650 | 1375 | 1186.25 | 3211.25 |
| 2025-07-01 | SC03 | 10 | 650 | 1250 | 1137.5 | 3037.5 |
| 2025-08-01 | GA01 | 18 | 650 | 2250 | 2392.81 | 5292.81 |
| 2025-08-01 | GA02 | 6 | 650 | 750 | 845 | 2245 |
| 2025-08-01 | GA03 | 11 | 650 | 1375 | 946.56 | 2971.56 |
| 2025-08-01 | GA04 | 15 | 650 | 1875 | 2051.56 | 4576.56 |
| 2025-08-01 | GA05 | 13 | 650 | 1625 | 1121.25 | 3396.25 |
| 2025-08-01 | GA06 | 6 | 650 | 750 | 946.56 | 2346.56 |
| 2025-08-01 | GA08 | 11 | 650 | 1375 | 1275.62 | 3300.62 |
| 2025-08-01 | SC01 | 6 | 650 | 750 | 706.88 | 2106.88 |
| 2025-08-01 | SC03 | 10 | 650 | 1250 | 1044.06 | 2944.06 |
| 2025-08-01 | SC05 | 8 | 650 | 1000 | 1076.56 | 2726.56 |
| 2025-08-01 | SC08 | 5 | 650 | 625 | 633.75 | 1908.75 |
| 2025-09-01 | GA01 | 18 | 650 | 2250 | 1945.94 | 4845.94 |
| 2025-09-01 | GA02 | 6 | 650 | 750 | 1369.06 | 2769.06 |
| 2025-09-01 | GA03 | 10 | 650 | 1250 | 1685.94 | 3585.94 |
| 2025-09-01 | GA04 | 15 | 650 | 1875 | 1649.38 | 4174.38 |
| 2025-09-01 | GA05 | 13 | 650 | 1625 | 1490.94 | 3765.94 |
| 2025-09-01 | GA06 | 6 | 650 | 750 | 926.25 | 2326.25 |
| 2025-09-01 | GA08 | 11 | 650 | 1375 | 1462.5 | 3487.5 |
| 2025-09-01 | SC01 | 5 | 650 | 625 | 1015.62 | 2290.62 |
| 2025-09-01 | SC03 | 10 | 650 | 1250 | 1060.31 | 2960.31 |
| 2025-09-01 | SC05 | 8 | 650 | 1000 | 1937.81 | 3587.81 |
| 2025-09-01 | SC08 | 5 | 650 | 625 | 731.25 | 2006.25 |
| 2025-10-01 | GA01 | 18 | 650 | 2250 | 1681.88 | 4581.88 |
| 2025-10-01 | GA02 | 6 | 650 | 750 | 946.56 | 2346.56 |
| 2025-10-01 | GA03 | 11 | 650 | 1375 | 1340.62 | 3365.62 |
| 2025-10-01 | GA04 | 15 | 650 | 1875 | 1889.06 | 4414.06 |
| 2025-10-01 | GA05 | 13 | 650 | 1625 | 1178.12 | 3453.12 |
| 2025-10-01 | GA06 | 6 | 650 | 750 | 1048.12 | 2448.12 |
| 2025-10-01 | GA08 | 11 | 650 | 1375 | 1474.69 | 3499.69 |
| 2025-10-01 | SC01 | 6 | 650 | 750 | 1381.25 | 2781.25 |
| 2025-10-01 | SC03 | 10 | 650 | 1250 | 901.88 | 2801.88 |
| 2025-10-01 | SC05 | 8 | 650 | 1000 | 1360.94 | 3010.94 |
| 2025-10-01 | SC08 | 5 | 650 | 625 | 674.38 | 1949.38 |

… (78 more rows in the original file)

**Sheet: Cost to replace an aide**

| Cost of losing one aide, Finance estimate, January 2026 |   |   |
|---|---|---|
| item | new aide (leaves in first 180 days) | experienced aide (12 months or more) |
| Advertising and recruiter time | 610 | 610 |
| Background check, TB test, fingerprinting | 185 | 185 |
| Orientation and paid training hours | 790 | 790 |
| Overtime and agency cover while the hours are open | 725 | 2340 |
| Supervisor re-introduction visits | 330 | 640 |
| Client hours lost for good | 0 | 1835 |
| Total | 2640 | 6400 |
| Prepared by Edward Cunningham. Per separation, all branches averaged. |   |   |

## steady\_hands\_charter\_v1.2.docx

[Open the file](inputs/steady_hands_charter_v1.2.docx) · Word document, 37 KB

#### Steady Hands mentor program

Charter, version 1.2. February 18, 2025. Owner: Vincent Kelly, Chief Operating Officer. Program coordinator: Aisha Ortega. Outside partner: Keystep Retention Partners.

##### Why we are doing this

About half the aides we hire are gone inside six months. Most of them leave in the first 90 days, and exit calls keep coming back to the same thing: they felt alone out there. Steady Hands pairs every new aide with an experienced one for the first 90 days.

##### Who goes first

HR pulled 90-day retention for everyone hired August through October 2024, the latest three months with a full 90 days behind them. The six lowest branches start April 1, 2025. A second group starts August 1, 2025, made up of branches whose managers ask for it. The rest wait until we see how it goes.

| Branch                | Hired Aug to Oct 2024 | Still on roster at 90 days | Start      |
|-----------------------|-----------------------|----------------------------|------------|
| GA04 Hinesville       | 59                    | 47%                        | April 2025 |
| GA08 Waycross         | 43                    | 49%                        | April 2025 |
| GA05 Statesboro       | 54                    | 52%                        | April 2025 |
| SC03 Walterboro       | 37                    | 54%                        | April 2025 |
| GA01 Savannah Midtown | 69                    | 55%                        | April 2025 |
| GA06 Brunswick        | 56                    | 55%                        | April 2025 |
| SC07 Georgetown       | 36                    | 58%                        |            |
| GA10 St. Marys        | 44                    | 61%                        |            |
| SC01 Bluffton         | 51                    | 67%                        |            |
| GA03 Richmond Hill    | 41                    | 68%                        |            |
| GA09 Vidalia          | 29                    | 69%                        |            |
| SC05 North Charleston | 81                    | 69%                        |            |
| SC04 Summerville      | 59                    | 69%                        |            |
| SC08 Orangeburg       | 47                    | 70%                        |            |
| SC06 Mount Pleasant   | 54                    | 70%                        |            |
| GA02 Pooler           | 49                    | 73%                        |            |
| GA07 Jesup            | 34                    | 74%                        |            |
| SC02 Beaufort         | 47                    | 74%                        |            |

##### How it works

- Every new aide at a program branch gets a mentor in the first week: a ride-along on an early visit, then at least weekly contact through day 90.

- Mentors have at least 12 months with us and no open corrective action. They get \$125 a month plus paid time for ride-alongs and calls.

- No mentor carries more than three new aides at once.

- When a new aide goes quiet, the branch does not term them right away. Aisha moves them to PRN and works the win-back for 45 days before HR closes the file.

- Mentors log contacts in the Keystep platform.

##### How we will know it worked

We keep going, and take it to the remaining branches, if all three of these hold:

1.  Retention. The share of new aides still working for us, meaning out seeing clients, 180 days after their hire date is at least 5 points higher than it would have been without the program. Everyone hired at a program branch counts, whether or not they were ever matched with a mentor.

2.  Cost. Program spend per extra aide kept to day 180 is no more than it costs us to replace one.

3.  Mentors. We are not losing mentors faster than we lose other experienced aides.

##### Sign-off

Albert Montgomery, Chief Executive Officer. Edward Cunningham, Chief Financial Officer. Luz Gonzalez, Vice President, People. Vincent Kelly, Chief Operating Officer.
