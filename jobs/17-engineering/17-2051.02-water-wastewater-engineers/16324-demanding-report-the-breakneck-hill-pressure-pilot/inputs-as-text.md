# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_Luna\_email\_2026-03-05.eml

[Open the file](inputs/01_Luna_email_2026-03-05.eml) · email, 2 KB

```
From: Lars Luna <lluna@quinsnicketwater.org>
To: Abigail McDonald <amcdonald@moshassuckwrc.org>
Cc: Igor Williams <iwilliams@quinsnicketwater.org>, Brandon Patel <bpatel@quinsnicketwater.org>
Date: Thu, 05 Mar 2026 16:22:41 -0500
Subject: Breakneck Hill - data for Dakota and our numbers so far

Abigail,

Everything Dakota asked for is on the way over in this batch: SCADA export through Feb 28, the work order log, Igor's account reads, Brandon's two step test forms, the break list, Christopher's survey report, the Chief's letter and the weather from our yard station.

We are very happy with this one. Brandon's quick numbers, for what it is worth:

  Average night flow Sept 1 - Nov 17          170 gpm
  Average night flow Nov 19 - Feb 28           81 gpm
  Drop                                         89 gpm, or 52%
  x 1,440 =                               128,000 gallons a day
  x 365 =                                  46.7 million gallons a year

Igor puts that at $460,000 a year at $9.85 a thousand. Christopher's leaks are another 43,000 gallons a day on top of that. We had 2 main breaks in the zone since the valve went in and we usually have 4 or 5 by the end of February, so breaks are down by more than half as well.

Brandon also looked at the first step test and the flow falls off faster than the pressure does, so there may be more to get if we go lower at night. The Chief had no problem with the hydrants.

My Board meets April 14 and I plan to ask them to make the settings permanent. I would like to hand them your report with it. I have held off until then, so if Dakota thinks we should run it differently I need to know what numbers to put in the controller.

I have also had calls from Michael Bell at Nipsachuck and from Conanicus and Ponaganset. They all want to know if they will get the same. I told Michael to wait for the report but he is in a hurry.

Thanks for getting us into this. The crew is proud of it.

Lars

Lars Luna
Superintendent, Quinsnicket Water District
Lincoln, RI
```

## 02\_MWRC\_study\_plan\_25-07\_v1.2.docx

[Open the file](inputs/02_MWRC_study_plan_25-07_v1.2.docx) · Word document, 208 KB

#### Pressure Management Pilot, Breakneck Hill Zone

Study plan, version 1.2, August 22, 2025  
Moshassuck Water Research Cooperative (MWRC) with Quinsnicket Water District (QWD)  
MWRC project 25-07

##### 1. Why this pilot

MWRC’s 31 member utilities serve between 400 and 9,000 connections each. Most of them have at least one zone that sits well above 80 psi because of where the tank is. Several have asked whether a pressure reducing valve and a controller would cut their leakage enough to be worth the trouble. QWD offered its Breakneck Hill zone, which has an existing meter vault, one supply, high pressure and more than its share of main breaks.

##### 2. Questions the report has to answer

1.  How much water does reducing pressure save at Breakneck Hill, in gallons per day and million gallons per year, and as a share of the zone’s leakage? What is that water worth to QWD?

2.  Did main breaks go down?

3.  Were customer service and fire protection acceptable at the reduced settings?

4.  What settings should QWD keep?

5.  What should the members who have put forward zones of their own expect?

##### 3. The zone

| **Item**                                              | **Breakneck Hill (pilot)**                                            | **Lantern Ridge (reference)**                                                |
|-------------------------------------------------------|-----------------------------------------------------------------------|------------------------------------------------------------------------------|
| Service connections                                   | 1,164                                                                 | 1,420                                                                        |
| Length of main                                        | 16.8 mi                                                               | 19.3 mi                                                                      |
| Average service length, main to meter                 | 22 ft                                                                 | 24 ft                                                                        |
| Main material, by length                              | Cast iron 46%, ductile iron 21%, asbestos cement 5%, PVC 28%          | Cast iron 41%, ductile iron 29%, PVC 30%                                     |
| Supply                                                | Copper Mine Tank, via Station 7                                       | Copper Mine Tank, via Great Rd vault                                         |
| Night pressure at the average zone point before pilot | about 94 psi                                                          | about 96 psi                                                                 |
| Ground elevation                                      | Station 7: 175 ft. Average zone point: 197 ft. Critical point: 240 ft | Average zone point: 196 ft                                                   |
| Role                                                  | PRV and controller installed                                          | No change to pressure. Logged so that season and weather effects can be seen |

(picture)

*Figure 1. Zone schematic supplied by QWD.*

The two zones meet at three boundary valves, V-117, V-122 and V-131. All three are shown as normally closed in QWD’s GIS.

##### 4. Instruments and data

| **SCADA tag**      | **What it is**                                                                                |
|--------------------|-----------------------------------------------------------------------------------------------|
| BH_FIT701_gpm      | Inlet flow to the pilot zone, 8-in magnetic meter, Station 7. Only metered supply to the zone |
| BH_PIT701 / PIT702 | Pressure upstream and downstream of PRV-7                                                     |
| BH_AZP_psi         | Logger at the average zone point, Breakneck Hill Rd                                           |
| BH_CP_psi          | Logger at the critical (highest) point, Sayles Hill Rd                                        |
| LR_FIT405_gpm      | Inlet flow to Lantern Ridge, Great Rd vault. Only metered supply to the zone                  |
| LR_AZP_psi         | Logger at the Lantern Ridge average zone point                                                |

All values are 15-minute averages from the QWD historian, time-stamped at the start of the interval in Eastern Standard Time. Minimum night flow (MNF) is taken as the mean inlet flow between 02:00 and 04:00. Customer night use comes from QWD’s AMI meters: every large account, plus a random sample of houses.

##### 5. Schedule

| **Date**                         | **Step**                                                                     |
|----------------------------------|------------------------------------------------------------------------------|
| September 1 to November 17, 2025 | Before period, PRV-7 wide open                                               |
| Mid November 2025                | Pressure step test                                                           |
| November 18, 2025                | PRV-7 placed in service. Outlet 84 psi by day and 72 psi from 23:00 to 05:00 |
| December 2025                    | Acoustic leak survey of the zone, paid for by QWD. Leaks repaired as found   |
| December 2025                    | Fire flow tests with the Fire District                                       |
| February 2026                    | Second step test                                                             |
| February 28, 2026                | End of data for this report. PRV stays in service until QWD’s Board decides  |
| March 2026                       | Technical report to the Publications Committee                               |

##### 6. Cost of water at QWD

QWD buys all its water from the North Basin Regional Water Authority. FY26 figures from the QWD business office:

| **Item**                       | **FY26**                                                |
|--------------------------------|---------------------------------------------------------|
| Wholesale commodity charge     | \$2,310 per million gallons taken                       |
| Wholesale capacity charge      | \$18,400 per month, fixed by contract through June 2029 |
| Pumping to High Service, power | \$165 per million gallons                               |
| QWD retail rate, residential   | \$9.85 per 1,000 gallons                                |
| QWD total purchases, FY25      | 512 million gallons                                     |

##### 7. Who does what

| **Name**                                       | **Role**                                             |
|------------------------------------------------|------------------------------------------------------|
| Abigail McDonald, MWRC                         | Research director, project lead                      |
| Dakota Riley, MWRC                             | Water resources engineer, analysis and report author |
| Lars Luna, QWD                                 | Superintendent, host utility                         |
| Brandon Patel, QWD                             | SCADA, PRV and step tests                            |
| Igor Williams, QWD                             | Business manager, billing and AMI data               |
| Christopher Gray, Gray Acoustic Survey LLC     | Leak survey                                          |
| Chief Peter Wallace, Quinsnicket Fire District | Fire flow tests                                      |
| Betty Walsh                                    | Chair, MWRC Publications Committee                   |

## 03\_SCADA\_15min\_BreakneckHill\_LanternRidge.csv

[Open the file](inputs/03_SCADA_15min_BreakneckHill_LanternRidge.csv) · CSV table, 936 KB

| timestamp | BH\_FIT701\_gpm | BH\_PIT701\_upstream\_psi | BH\_PIT702\_downstream\_psi | BH\_AZP\_psi | BH\_CP\_psi | LR\_FIT405\_gpm | LR\_AZP\_psi |
|---|---|---|---|---|---|---|---|
| 2025-09-01 00:00 | 181.7 | 105.4 | 104.5 | 93.6 | 74.6 | 267.7 | 95.6 |
| 2025-09-01 00:15 | 183.5 | 105.4 | 104.5 | 93.9 | 74.8 | 255.9 | 95.4 |
| 2025-09-01 00:30 | 182.4 | 105.3 | 104.4 | 93.5 | 74.7 | 244.6 | 95.5 |
| 2025-09-01 00:45 | 191.1 | 105.1 | 104.2 | 93.7 | 74.9 | 243.9 | 95.7 |
| 2025-09-01 01:00 | 182.3 | 105.2 | 104.3 | 93.7 | 74.7 | 245.8 | 96.1 |
| 2025-09-01 01:15 | 176.3 | 105.3 | 104.4 | 93.8 | 74.8 | 260.5 | 95.8 |
| 2025-09-01 01:30 | 179.4 | 105.6 | 104.7 | 94.1 | 74.7 | 243.4 | 95.9 |
| 2025-09-01 01:45 | 169.6 | 105.5 | 104.6 | 94.2 | 75.3 | 229.9 | 95.7 |
| 2025-09-01 02:00 | 169.8 | 105.3 | 104.4 | 93.9 | 75.0 | 225.0 | 96.0 |
| 2025-09-01 02:15 | 171.8 | 105.3 | 104.4 | 94.1 | 75.0 | 229.8 | 96.3 |
| 2025-09-01 02:30 | 168.7 | 105.7 | 104.8 | 94.1 | 75.2 | 223.1 | 96.0 |
| 2025-09-01 02:45 | 168.7 | 105.4 | 104.5 | 94.1 | 74.8 | 216.2 | 96.1 |
| 2025-09-01 03:00 | 173.6 | 105.3 | 104.4 | 93.8 | 74.8 | 220.3 | 96.2 |
| 2025-09-01 03:15 | 171.4 | 105.3 | 104.4 | 93.7 | 75.0 | 236.7 | 96.3 |
| 2025-09-01 03:30 | 167.0 | 105.6 | 104.7 | 94.4 | 75.4 | 226.7 | 96.3 |
| 2025-09-01 03:45 | 170.6 | 105.3 | 104.4 | 93.9 | 75.2 | 224.4 | 96.2 |
| 2025-09-01 04:00 | 173.7 | 105.5 | 104.6 | 94.0 | 75.2 | 226.3 | 96.0 |
| 2025-09-01 04:15 | 202.5 | 105.4 | 104.5 | 93.7 | 74.6 | 266.8 | 96.0 |
| 2025-09-01 04:30 | 189.9 | 105.3 | 104.4 | 93.6 | 74.7 | 247.3 | 95.7 |
| 2025-09-01 04:45 | 222.3 | 105.5 | 104.6 | 93.8 | 74.2 | 270.7 | 95.8 |
| 2025-09-01 05:00 | 210.2 | 105.4 | 104.5 | 93.3 | 74.7 | 284.9 | 95.5 |
| 2025-09-01 05:15 | 234.2 | 105.2 | 104.3 | 92.9 | 73.8 | 348.0 | 94.6 |
| 2025-09-01 05:30 | 240.6 | 105.3 | 104.4 | 92.9 | 73.6 | 364.3 | 94.5 |
| 2025-09-01 05:45 | 271.9 | 105.1 | 104.2 | 92.0 | 72.5 | 382.7 | 94.0 |
| 2025-09-01 06:00 | 303.5 | 105.2 | 104.3 | 92.0 | 72.6 | 423.5 | 93.3 |
| 2025-09-01 06:15 | 318.3 | 105.3 | 104.4 | 91.6 | 72.4 | 469.6 | 92.9 |
| 2025-09-01 06:30 | 339.4 | 105.3 | 104.4 | 90.9 | 71.2 | 497.3 | 92.5 |
| 2025-09-01 06:45 | 365.8 | 105.0 | 104.1 | 90.2 | 69.8 | 558.4 | 91.5 |
| 2025-09-01 07:00 | 399.2 | 104.8 | 103.9 | 89.8 | 69.8 | 577.0 | 91.4 |
| 2025-09-01 07:15 | 389.5 | 105.0 | 104.1 | 89.6 | 69.5 | 558.2 | 91.2 |
| 2025-09-01 07:30 | 393.6 | 104.9 | 104.0 | 89.5 | 69.1 | 554.0 | 91.3 |
| 2025-09-01 07:45 | 398.3 | 104.8 | 103.9 | 89.6 | 68.9 | 555.2 | 91.6 |
| 2025-09-01 08:00 | 392.6 | 104.6 | 103.7 | 89.5 | 69.1 | 547.7 | 91.2 |
| 2025-09-01 08:15 | 369.0 | 104.6 | 103.7 | 89.8 | 69.0 | 541.0 | 91.3 |
| 2025-09-01 08:30 | 375.5 | 104.6 | 103.7 | 89.9 | 69.7 | 522.0 | 92.0 |
| 2025-09-01 08:45 | 366.0 | 104.6 | 103.7 | 90.1 | 69.5 | 514.1 | 91.8 |
| 2025-09-01 09:00 | 348.8 | 104.5 | 103.6 | 90.3 | 69.9 | 496.0 | 91.6 |
| 2025-09-01 09:15 | 348.4 | 104.3 | 103.4 | 90.0 | 70.0 | 499.3 | 91.7 |
| 2025-09-01 09:30 | 357.6 | 104.2 | 103.3 | 90.3 | 69.7 | 469.1 | 92.0 |
| 2025-09-01 09:45 | 341.0 | 104.2 | 103.3 | 90.3 | 70.2 | 478.8 | 91.9 |
| 2025-09-01 10:00 | 341.0 | 103.9 | 103.0 | 90.1 | 70.1 | 468.1 | 92.1 |
| 2025-09-01 10:15 | 321.3 | 104.0 | 103.1 | 90.2 | 69.9 | 464.9 | 91.9 |
| 2025-09-01 10:30 | 331.0 | 104.1 | 103.2 | 90.3 | 70.3 | 457.8 | 92.0 |
| 2025-09-01 10:45 | 331.4 | 103.9 | 103.0 | 90.5 | 70.0 | 454.5 | 92.0 |
| 2025-09-01 11:00 | 321.6 | 104.0 | 103.1 | 90.1 | 70.7 | 433.5 | 92.4 |
| 2025-09-01 11:15 | 320.5 | 103.7 | 102.8 | 90.1 | 70.5 | 428.1 | 92.0 |
| 2025-09-01 11:30 | 318.7 | 103.8 | 102.9 | 90.3 | 70.4 | 452.6 | 92.0 |
| 2025-09-01 11:45 | 326.4 | 103.8 | 102.9 | 90.3 | 70.7 | 423.9 | 92.1 |
| 2025-09-01 12:00 | 312.2 | 103.7 | 102.8 | 90.1 | 70.3 | 415.9 | 92.2 |
| 2025-09-01 12:15 | 303.0 | 103.7 | 102.8 | 90.3 | 70.3 | 431.1 | 92.0 |
| 2025-09-01 12:30 | 304.4 | 103.5 | 102.6 | 90.2 | 70.3 | 429.2 | 91.6 |
| 2025-09-01 12:45 | 309.9 | 103.7 | 102.8 | 90.3 | 70.6 | 421.7 | 91.9 |
| 2025-09-01 13:00 | 301.7 | 103.5 | 102.6 | 89.8 | 70.7 | 430.5 | 92.1 |
| 2025-09-01 13:15 | 305.9 | 103.5 | 102.6 | 90.0 | 70.4 | 408.9 | 92.1 |
| 2025-09-01 13:30 | 294.6 | 103.3 | 102.4 | 89.8 | 70.7 | 418.9 | 91.6 |
| 2025-09-01 13:45 | 299.6 | 103.4 | 102.5 | 90.0 | 70.2 | 415.5 | 91.9 |
| 2025-09-01 14:00 | 291.3 | 103.2 | 102.3 | 90.2 | 70.2 | 408.9 | 92.4 |
| 2025-09-01 14:15 | 286.8 | 103.4 | 102.5 | 90.3 | 70.3 | 395.8 | 91.5 |
| 2025-09-01 14:30 | 308.4 | 103.3 | 102.4 | 89.7 | 70.2 | 423.0 | 92.0 |

… (17,317 more rows in the original file)

## 04\_QWD\_operations\_log\_Sep25-Feb26.xlsx

[Open the file](inputs/04_QWD_operations_log_Sep25-Feb26.xlsx) · Excel workbook, 16 KB

**Sheet: Work orders**

| Quinsnicket Water District – Operations log, all zones, 09/01/25 to 02/28/26 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| WO no. | Date | Zone | Location | Category | Description | Crew | Crew hours |
| WO-25-2611 | 2025-09-02 | Lower Service | Lower River Rd #306 | Meter | Meter change-out, 5/8". Old reg 7,270 HCF, AMI endpoint paired. | TM | 1 |
| WO-25-2612 | 2025-09-03 | Breakneck Hill | Station 7 | Instrumentation | FIT-701 verified against strap-on ultrasonic at 3 flows, within 0.8%. Cert in file. | BP | 3 |
| WO-25-2613 | 2025-09-04 | Lantern Ridge | Great Rd vault | Instrumentation | FIT-405 verified, within 1.1%. | BP | 3 |
| WO-25-2614 | 2025-09-04 | Lantern Ridge | Kiln Hill Rd #204 | Meter | Meter change-out, 5/8". Old reg 5,165 HCF, AMI endpoint paired. | TM | 2 |
| WO-25-2615 | 2025-09-05 | Lantern Ridge | Lantern Rd #53 | Meter | Meter change-out, 5/8". Old reg 2,437 HCF, AMI endpoint paired. | TM | 2 |
| WO-25-2616 | 2025-09-05 | Lantern Ridge | Juniper Way #362 | Water quality | Rusty water call. Flushed 17 min at hydrant, cleared. | RS/KO | 2 |
| WO-25-2617 | 2025-09-09 | Lantern Ridge | Kiln Hill Rd #90 | Meter | Meter change-out, 5/8". Old reg 5,218 HCF, AMI endpoint paired. | RS/KO | 1 |
| WO-25-2618 | 2025-09-10 | Old Mill | Weaver St #389 | Hydrant | Hydrant winterized, pumped down, caps greased. | KO | 1 |
| WO-25-2619 | 2025-09-11 | System | SCADA | Instrumentation | Historian offline 09:15-16:45, server patch. No backfill. | BP | 2 |
| WO-25-2620 | 2025-09-11 | Breakneck Hill | Hemlock Dr #235 | Dig Safe | Mark-out, ticket 20251641559. | TM/RS | 3 |
| WO-25-2621 | 2025-09-15 | Old Mill | Weaver St #76 | Curb stop | Shut-off for plumber and back on. | TM | 3 |
| WO-25-2622 | 2025-09-15 | Breakneck Hill | Ledge St #59 | Dig Safe | Mark-out, ticket 20258959954. | RS/KO | 2 |
| WO-25-2623 | 2025-09-15 | Lantern Ridge | Lantern Rd #288 | Water quality | Rusty water call. Flushed 13 min at hydrant, cleared. | KO | 1 |
| WO-25-2624 | 2025-09-15 | Lower Service | Chapel St #171 | Dig Safe | Mark-out, ticket 20253241349. | TM | 1.5 |
| WO-25-2625 | 2025-09-16 | Lantern Ridge | Juniper Way #324 | Meter | Meter change-out, 5/8". Old reg 1,225 HCF, AMI endpoint paired. | TM | 1 |
| WO-25-2626 | 2025-09-17 | Breakneck Hill | Hemlock Dr #43 | Water quality | Rusty water call. Flushed 34 min at hydrant, cleared. | JF | 0.5 |
| WO-25-2627 | 2025-09-17 | Lower Service | Lower River Rd #179 | Water quality | Rusty water call. Flushed 28 min at hydrant, cleared. | TM/RS | 2 |
| WO-25-2628 | 2025-09-17 | Lower Service | Carrington Ave #222 | Dig Safe | Mark-out, ticket 20256750557. | TM/RS | 3 |
| WO-25-2629 | 2025-09-18 | Breakneck Hill | Ledge St | Main break | 6" CI circumferential. Repaired under pressure. 11 svc out 8.0 h. Ref B25-011 | TM/RS/KO | 10 |
| WO-25-2630 | 2025-09-18 | Lantern Ridge | Juniper Way #287 | Meter | Meter change-out, 5/8". Old reg 7,081 HCF, AMI endpoint paired. | JF | 0.5 |
| WO-25-2631 | 2025-09-18 | Breakneck Hill | Quarry Ln #138 | Curb stop | Curb box raised / straightened. | TM | 3 |
| WO-25-2632 | 2025-09-19 | Lower Service | Lower River Rd #202 | Water quality | Rusty water call. Flushed 29 min at hydrant, cleared. | TM/RS | 1.5 |
| WO-25-2633 | 2025-09-22 | Old Mill | Manville Cutoff #222 | Meter | Meter change-out, 5/8". Old reg 6,662 HCF, AMI endpoint paired. | TM/RS | 1 |
| WO-25-2634 | 2025-09-23 | Lower Service | Mill St / Front St | Valve exercising | Route 1. V-014, V-016, V-017, V-022, V-023. V-016 inoperable, on list for replacement. | JF/KO | 6 |
| WO-25-2635 | 2025-09-26 | Lantern Ridge | Juniper Way #369 | Hydrant | Hydrant flag installed. | TM | 3 |
| WO-25-2636 | 2025-09-29 | Lower Service | Mill St #298 | Hydrant | Hydrant winterized, pumped down, caps greased. | RS/KO | 1 |
| WO-25-2637 | 2025-09-30 | Breakneck Hill | Hemlock Dr #322 | Water quality | Rusty water call. Flushed 19 min at hydrant, cleared. | RS/KO | 1 |
| WO-25-2638 | 2025-10-06 | Old Mill | Spinner Ln #167 | Hydrant | Hydrant winterized, pumped down, caps greased. | KO | 1.5 |
| WO-25-2639 | 2025-10-06 | Lower Service | Front St #166 | Dig Safe | Mark-out, ticket 20256436003. | TM/RS | 1.5 |
| WO-25-2640 | 2025-10-06 | Breakneck Hill | Hemlock Dr #161 | Hydrant | Hydrant flag installed. | TM/RS | 1.5 |
| WO-25-2641 | 2025-10-08 | Lower Service | Front St #60 | Pressure call | Low pressure. Curb stop half shut, opened. | TM/RS | 0.5 |
| WO-25-2642 | 2025-10-08 | Breakneck Hill | Breakneck Hill Rd #31 | Curb stop | Shut-off for plumber and back on. | TM | 1 |
| WO-25-2643 | 2025-10-08 | Lantern Ridge | Juniper Way #161 | Dig Safe | Mark-out, ticket 20251888122. | TM/RS | 0.5 |
| WO-25-2644 | 2025-10-08 | Lantern Ridge | Kiln Hill Rd #205 | Hydrant | Hydrant winterized, pumped down, caps greased. | KO | 2 |
| WO-25-2645 | 2025-10-09 | Breakneck Hill | Ledge St | Main break | 6" CI corrosion hole. Repaired under pressure. 32 svc out 6.4 h. Ref B25-012 | TM/RS/KO | 8.4 |
| WO-25-2646 | 2025-10-09 | Old Mill | Spinner Ln #229 | Hydrant | Hydrant winterized, pumped down, caps greased. | TM/RS | 3 |
| WO-25-2647 | 2025-10-10 | Breakneck Hill | Sayles Hill Rd #201 | Water quality | Rusty water call. Flushed 33 min at hydrant, cleared. | TM | 1 |
| WO-25-2648 | 2025-10-13 | Old Mill | Spinner Ln #304 | Meter | Meter change-out, 5/8". Old reg 7,357 HCF, AMI endpoint paired. | TM/RS | 2 |
| WO-25-2649 | 2025-10-14 | Lantern Ridge | Lantern Rd #311 | Hydrant | Hydrant flag installed. | JF | 1.5 |
| WO-25-2650 | 2025-10-15 | Lower Service | Carrington Ave | Valve exercising | Route 2. V-031, V-033, V-038. All operated full travel. | JF/KO | 4 |
| WO-25-2651 | 2025-10-16 | Breakneck Hill | Breakneck Hill Rd #95 | Curb stop | Shut-off for plumber and back on. | TM | 1 |
| WO-25-2652 | 2025-10-16 | Lower Service | Carrington Ave #174 | Meter | Meter change-out, 5/8". Old reg 4,302 HCF, AMI endpoint paired. | JF | 3 |
| WO-25-2653 | 2025-10-16 | Old Mill | Manville Cutoff #341 | Meter | AMI endpoint not reporting, replaced battery pack. | JF | 3 |
| WO-25-2654 | 2025-10-17 | Lower Service | Chapel St | Service leak | 1" galvanized corrosion hole. Repaired under pressure. 1 svc out 4.6 h. Ref B25-013 | TM/RS/KO | 6.6 |
| WO-25-2655 | 2025-10-21 | Breakneck Hill | Zone-wide | Flushing | Fall UDF, loops 1-3, nights 10/21, 10/22, 10/23. 2300 to about 0330. | TM/RS/KO | 15 |
| WO-25-2656 | 2025-10-21 | Breakneck Hill | Breakneck Hill Rd #25 | Dig Safe | Mark-out, ticket 20256331221. | RS/KO | 1.5 |
| WO-25-2657 | 2025-10-23 | Lower Service | Canal Ct #63 | Water quality | Rusty water call. Flushed 17 min at hydrant, cleared. | JF | 1 |
| WO-25-2658 | 2025-10-24 | Old Mill | Weaver St #21 | Meter | AMI endpoint not reporting, replaced battery pack. | JF | 1 |
| WO-25-2659 | 2025-10-24 | Old Mill | Weaver St #172 | Water quality | Rusty water call. Flushed 9 min at hydrant, cleared. | JF | 1 |
| WO-25-2660 | 2025-10-27 | Lantern Ridge | Zone-wide | Flushing | Fall UDF, loops 4-5, nights 10/27, 10/28. | TM/RS/KO | 10 |
| WO-25-2661 | 2025-10-28 | Old Mill | Manville Cutoff #105 | Meter | Meter change-out, 5/8". Old reg 8,901 HCF, AMI endpoint paired. | KO | 3 |
| WO-25-2662 | 2025-10-29 | Lantern Ridge | Beacon Pole Rd #22 | Meter | AMI endpoint not reporting, replaced battery pack. | JF | 3 |
| WO-25-2663 | 2025-10-30 | Lantern Ridge | Kiln Hill Rd #59 | Meter | AMI endpoint not reporting, replaced battery pack. | RS/KO | 0.5 |
| WO-25-2664 | 2025-10-31 | Lantern Ridge | Great Rd #125 | Dig Safe | Mark-out, ticket 20258151714. | JF | 3 |
| WO-25-2665 | 2025-10-31 | Lower Service | Lower River Rd #371 | Water quality | Rusty water call. Flushed 10 min at hydrant, cleared. | TM/RS | 2 |
| WO-25-2666 | 2025-10-31 | Lantern Ridge | Lantern Rd #244 | Curb stop | Shut-off for plumber and back on. | TM | 2 |
| WO-25-2667 | 2025-11-03 | Lower Service | Zone-wide | Flushing | Fall UDF, loops 6-9, days this week. | TM/RS/KO | 30 |
| WO-25-2668 | 2025-11-04 | Breakneck Hill | Old River Rd #383 | Curb stop | Curb box raised / straightened. | TM | 1.5 |

… (110 more rows in the original file)

## 05\_QWD\_customer\_accounts\_night\_use.xlsx

[Open the file](inputs/05_QWD_customer_accounts_night_use.xlsx) · Excel workbook, 21 KB

**Sheet: Accounts**

| Breakneck Hill zone – customer accounts and AMI night reads |   |   |   |   |   |
|---|---|---|---|---|---|
| Prepared by I. Williams, business office, 03/04/26. AMI hourly reads. Night = mean of the 2-3 am and 3-4 am reads. |   |   |   |   |   |
| Account | Customer | Class | Service address | Service size | Note |
| 20-1107-1 | Old Quarry Manor | Nursing home, 84 beds | 240 Sayles Hill Rd | 3" + 6" fire |   |
| 20-1093-0 | Fontaine Baking Co. | Commercial bakery | 15 Quarry Ln | 3" + 8" fire | Baker shift moved to the Attleboro plant, last overnight run 12/19-20. Days only here now. |
| 20-1121-4 | Quarry Pond Apartments | 78 units, 4 story, master meter | 60 Ledge St | 3" + 6" fire |   |
| 20-1088-2 | Mill No. 4 Lofts | 54 units, 5 story, booster | 2 Breakneck Hill Rd | 3" + 8" fire | House booster pump for domestic only |
| 20-1130-9 | Saylesbrook Elementary | School | 145 Breakneck Hill Rd | 2" + 6" fire |   |
| 20-1142-5 | Suds &amp; Sons Laundromat | Laundromat, closes 10 pm | 31 Breakneck Hill Rd | 1-1/2" |   |
| 20-1150-3 | Lime Kiln Dental | Dental / medical offices | 12 Old River Rd | 1" |   |
| 20-1155-8 | Hemlock Garden Center | Retail, greenhouse | 9 Hemlock Dr | 1-1/2" | Seasonal irrigation off a private well |
| Connections, Breakneck Hill zone | Count |   |   |   |   |
| Residential, individually metered | 1118 |   |   |   |   |
| Large accounts listed above | 8 |   |   |   |   |
| Small commercial, other | 38 |   |   |   |   |
| Total active service connections | 1164 |   |   |   |   |
| Unbilled: hydrant flushing and Fire Dept use only (see operations log). No unmetered accounts in the zone. |   |   |   |   |   |

**Sheet: Large accts nightly**

| Mean flow 2-4 am, gpm, from AMI |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Date | Old Quarry Manor | Fontaine Baking Co. | Quarry Pond Apartments | Mill No. 4 Lofts | Saylesbrook Elementary | Suds &amp; Sons Laundromat | Lime Kiln Dental | Hemlock Garden Center | Small commercial (38 combined) |
| 2025-09-01 | 3.03 | 15.19 | 1.6 | 0.94 | 0.12 | 0.08 | 0.03 | 0.1 | 1.05 |
| 2025-09-02 | 1.99 | 15.24 | 1.73 | 1.19 | 0.18 | 0.12 | 0.02 | 0.04 | 1.12 |
| 2025-09-03 | 2.01 | 15.04 | 1.9 | 0.86 | 0.12 | 0.07 | 0.11 | 0.07 | 1.02 |
| 2025-09-04 | 2.84 | 15.86 | 1.91 | 1.04 | 0.22 | 0.1 | 0.1 | 0.05 | 1.07 |
| 2025-09-05 | 2.64 | 15.93 | 1.89 | 1.27 | 0.23 | 0.09 | 0.01 | 0.06 | 1.21 |
| 2025-09-06 | 3.44 | 15.9 | 1.72 | 1.12 | 0.26 | 0.09 | 0.06 | 0.06 | 1.04 |
| 2025-09-07 | 3.09 | 16.66 | 2.11 | 1.15 | 0.2 | 0.11 | 0.05 | 0.1 | 1.35 |
| 2025-09-08 | 3.16 | 14.88 | 1.64 | 0.98 | 0.2 | 0.03 | 0.05 | 0.1 | 1.21 |
| 2025-09-09 | 3.27 | 15.71 | 2.05 | 1.17 | 0.17 | 0.09 | 0.01 | 0.09 | 1.21 |
| 2025-09-10 | 2.67 | 15.75 | 1.81 | 0.9 | 0.22 | 0.1 | 0.03 | 0.02 | 1.17 |
| 2025-09-11 | 2.97 | 16.51 | 1.94 | 1.27 | 0.17 | 0.12 | 0.03 | 0.02 | 1.07 |
| 2025-09-12 | 2.65 | 15.26 | 1.39 | 1.14 | 0.19 | 0.06 | 0.02 | 0.07 | 1.21 |
| 2025-09-13 | 3.39 | 16.06 | 1.93 | 0.93 | 0.17 | 0.08 | 0.09 | 0.06 | 1.19 |
| 2025-09-14 | 2.22 | 15.92 | 1.69 | 1.4 | 0.12 | 0.06 | 0.05 | 0.07 | 1.06 |
| 2025-09-15 | 3.17 | 15.11 | 2.21 | 1.1 | 0.2 | 0.09 | 0.07 | 0.05 | 1.24 |
| 2025-09-16 | 3.31 | 16.42 | 1.81 | 1.07 | 0.12 | 0.09 | 0.05 | 0.09 | 1.02 |
| 2025-09-17 | 3.18 | 16.69 | 1.89 | 1.08 | 0.2 | 0.09 | 0.05 | 0.02 | 1.15 |
| 2025-09-18 | 2.76 | 16.51 | 2.31 | 1.16 | 0.22 | 0.12 | 0.06 | 0.08 | 0.96 |
| 2025-09-19 | 2.33 | 14.54 | 2.09 | 1.13 | 0.26 | 0.12 | 0.04 | 0.04 | 0.95 |
| 2025-09-20 | 2.92 | 16.57 | 2.13 | 1.22 | 0.21 | 0 | 0.06 | 0 | 1.24 |
| 2025-09-21 | 3.1 | 15.42 | 1.77 | 1.51 | 0.21 | 0.14 | 0.03 | 0.07 | 0.98 |
| 2025-09-22 | 3.22 | 16.49 | 2.13 | 1.2 | 0.17 | 0.05 | 0.05 | 0.02 | 1.2 |
| 2025-09-23 | 2.45 | 15.99 | 1.63 | 1.04 | 0.24 | 0.09 | 0.06 | 0.03 | 0.83 |
| 2025-09-24 | 3.14 | 15.59 | 1.73 | 0.69 | 0.24 | 0.11 | 0.02 | 0.07 | 1.04 |
| 2025-09-25 | 3.45 | 16.65 | 2.06 | 1.29 | 0.2 | 0.1 | 0 | 0.03 | 1.14 |
| 2025-09-26 | 2.99 | 16.52 | 1.85 | 0.95 | 0.2 | 0.09 | 0.06 | 0.08 | 1.38 |
| 2025-09-27 | 2.4 | 14.88 | 2 | 1.03 | 0.21 | 0.16 | 0.02 | 0.08 | 1.09 |
| 2025-09-28 | 2.42 | 16.79 | 1.17 | 0.92 | 0.28 | 0.08 | 0.06 | 0.09 | 0.97 |
| 2025-09-29 | 2.51 | 15.1 | 2.26 | 1.08 | 0.29 | 0.06 | 0.07 | 0.03 | 1.1 |
| 2025-09-30 | 3.35 | 15.05 | 1.71 | 1.13 | 0.19 | 0.07 | 0.08 | 0.06 | 1 |
| 2025-10-01 | 3.15 | 15.63 | 2.25 | 1.05 | 0.14 | 0.12 | 0.05 | 0.06 | 0.81 |
| 2025-10-02 | 2.54 | 17.01 | 2.09 | 0.87 | 0.21 | 0.08 | 0.06 | 0.03 | 1.15 |
| 2025-10-03 | 2.89 | 14.36 | 2.17 | 1.34 | 0.18 | 0.11 | 0.04 | 0.05 | 0.99 |
| 2025-10-04 | 2.42 | 16.41 | 2.06 | 1.03 | 0.19 | 0.15 | 0.05 | 0.09 | 1.31 |
| 2025-10-05 | 3.13 | 15.45 | 2.02 | 1.14 | 0.23 | 0.08 | 0.07 | 0.07 | 1.29 |
| 2025-10-06 | 3.68 | 15.12 | 2.04 | 1.04 | 0.18 | 0.09 | 0.05 | 0 | 1.18 |
| 2025-10-07 | 3.23 | 14.81 | 2 | 1.13 | 0.22 | 0.12 | 0.04 | 0.02 | 1.14 |
| 2025-10-08 | 2.79 | 16.26 | 2.23 | 1.17 | 0.19 | 0.07 | 0.07 | 0.04 | 0.97 |
| 2025-10-09 | 2.81 | 15.11 | 1.78 | 1.07 | 0.24 | 0.1 | 0.05 | 0.01 | 1.23 |
| 2025-10-10 | 2.55 | 16.97 | 1.54 | 1.1 | 0.18 | 0.09 | 0.03 | 0.03 | 1.34 |
| 2025-10-11 | 3 | 15.89 | 1.54 | 1.14 | 0.19 | 0.1 | 0.07 | 0.02 | 1.03 |
| 2025-10-12 | 2.29 | 15.12 | 1.81 | 1.35 | 0.17 | 0.1 | 0.02 | 0.03 | 1.33 |
| 2025-10-13 | 3.33 | 16.27 | 1.66 | 1.46 | 0.14 | 0.09 | 0.05 | 0.05 | 0.95 |
| 2025-10-14 | 3.18 | 14.47 | 2.09 | 1.33 | 0.18 | 0.12 | 0.03 | 0.06 | 0.88 |
| 2025-10-15 | 2.85 | 17.08 | 1.81 | 1.26 | 0.26 | 0.08 | 0.06 | 0.04 | 1.22 |
| 2025-10-16 | 3.62 | 16.77 | 1.82 | 1.21 | 0.24 | 0.12 | 0 | 0.02 | 1.25 |
| 2025-10-17 | 2.43 | 17.19 | 2.19 | 0.83 | 0.18 | 0.1 | 0.04 | 0.05 | 1.21 |
| 2025-10-18 | 2.76 | 16.11 | 1.65 | 0.79 | 0.2 | 0.13 | 0.06 | 0 | 1.12 |
| 2025-10-19 | 3.19 | 16.1 | 2.27 | 0.79 | 0.19 | 0.11 | 0.03 | 0.09 | 1.02 |
| 2025-10-20 | 3.04 | 15.5 | 2 | 1 | 0.18 | 0.16 | 0.04 | 0.06 | 1.2 |
| 2025-10-21 | 3.42 | 16.45 | 2.16 | 1.33 | 0.19 | 0.12 | 0.04 | 0.07 | 1.18 |
| 2025-10-22 | 3.19 | 15.74 | 1.81 | 1.02 | 0.19 | 0.07 | 0.08 | 0.01 | 0.94 |
| 2025-10-23 | 3.17 | 16.19 | 2.11 | 1.08 | 0.18 | 0.09 | 0.05 | 0.08 | 1.18 |
| 2025-10-24 | 2.65 | 14.97 | 1.61 | 1.24 | 0.19 | 0.08 | 0.06 | 0.02 | 1.23 |
| 2025-10-25 | 3.11 | 16.65 | 2.12 | 1.1 | 0.16 | 0.07 | 0.06 | 0.04 | 1.14 |
| 2025-10-26 | 2.88 | 15.63 | 1.77 | 1.26 | 0.21 | 0.13 | 0.04 | 0.09 | 0.96 |
| 2025-10-27 | 2.59 | 15.12 | 1.78 | 0.92 | 0.22 | 0.13 | 0.06 | 0.03 | 1.2 |
| 2025-10-28 | 3.36 | 16.84 | 2.19 | 0.87 | 0.19 | 0.09 | 0.05 | 0.06 | 1.08 |

… (123 more rows in the original file)

**Sheet: Residential sample**

| Random sample, 96 of 1,118 residential accounts. Mean use 2-4 am by month, gallons per hour |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Account (masked) | Sep 25 | Oct 25 | Nov 25 | Dec 25 | Jan 26 | Feb 26 |
| R-0009 | 0.24 | 0.17 | 0.16 | 0.11 | 0.24 | 0.17 |
| R-0030 | 0.02 | 0.01 | 0.06 | 0.02 | 0.05 | 0.02 |
| R-0034 | 0.98 | 1.7 | 1.19 | 1.45 | 1.42 | 1.36 |
| R-0048 | 11.08 | 5.96 | 3.86 | 3.77 | 3.52 | 3.76 |
| R-0085 | 1.7 | 1.47 | 1.7 | 1.61 | 1.56 | 1.68 |
| R-0100 | 0.01 | 0.02 | 0.02 | 0 | 0 | 0.05 |
| R-0101 | 0.1 | 0.11 | 0.13 | 0.08 | 0.1 | 0.13 |
| R-0102 | 6.06 | 7.79 | 9.47 | 6.64 | 6.89 | 8.72 |
| R-0105 | 0 | 0 | 0.03 | 0 | 0.05 | 0 |
| R-0118 | 5.73 | 6.5 | 4.09 | 5.05 | 6.11 | 6.43 |
| R-0125 | 10.53 | 7.26 | 9.18 | 10.23 | 9.95 | 10.09 |
| R-0127 | 0 | 0.01 | 0.03 | 0.03 | 0 | 0 |
| R-0145 | 2.83 | 3.29 | 3.17 | 2.14 | 2.9 | 2.61 |
| R-0146 | 2.67 | 2.22 | 2.54 | 2.06 | 13.75 | 8.14 |
| R-0197 | 0.73 | 0.52 | 0.63 | 0.86 | 0.66 | 0.65 |
| R-0203 | 0.09 | 0.06 | 0 | 0.06 | 0.08 | 0.05 |
| R-0211 | 2.66 | 2.54 | 2.55 | 2.86 | 2.84 | 3.4 |
| R-0217 | 0.25 | 0.24 | 0.25 | 0.2 | 0.34 | 0.24 |
| R-0241 | 1.13 | 1.36 | 1.19 | 1.02 | 1.22 | 1.21 |
| R-0252 | 0.03 | 0.03 | 0.01 | 0.05 | 0 | 0.02 |
| R-0278 | 0.28 | 0.28 | 0.23 | 0.2 | 0.18 | 0.29 |
| R-0283 | 0.54 | 0.71 | 0.54 | 0.56 | 0.69 | 0.67 |
| R-0294 | 0.17 | 0.17 | 0.21 | 0.1 | 0.17 | 0.13 |
| R-0300 | 1.47 | 1.32 | 1.42 | 1.28 | 1.33 | 1.13 |
| R-0308 | 0.02 | 0.02 | 0.04 | 0.03 | 0.01 | 0.07 |
| R-0310 | 0 | 0.06 | 0.08 | 0 | 0 | 0 |
| R-0317 | 0.06 | 0.05 | 0.12 | 0.11 | 0.06 | 0.07 |
| R-0321 | 0 | 0.03 | 0.05 | 0.04 | 0.09 | 0.03 |
| R-0353 | 8.25 | 1.75 | 0.12 | 0.23 | 0.15 | 0.12 |
| R-0409 | 0.08 | 0.11 | 0.05 | 0.09 | 0.12 | 0.08 |
| R-0423 | 0.42 | 0.49 | 0.38 | 0.38 | 0.32 | 0.4 |
| R-0436 | 1.42 | 1.41 | 1.25 | 1.35 | 1.37 | 1.29 |
| R-0465 | 1.63 | 1.71 | 1.45 | 1.77 | 1.89 | 1.82 |
| R-0469 | 0.12 | 0.16 | 0.17 | 0.13 | 0.15 | 0.19 |
| R-0474 | 0.07 | 0.09 | 0.11 | 0.03 | 0.09 | 0.1 |
| R-0482 | 7.32 | 1.38 | 0 | 0.01 | 0.01 | 0.01 |
| R-0489 | 0.44 | 0.52 | 0.5 | 0.41 | 0.4 | 0.5 |
| R-0500 | 0.34 | 0.25 | 0.33 | 0.35 | 0.27 | 0.32 |
| R-0519 | 0 | 0 | 0.04 | 0.02 | 0.01 | 0 |
| R-0524 | 0.15 | 0.17 | 0.22 | 0.13 | 13.13 | 6.78 |
| R-0528 | 5.16 | 0.99 | 0 | 0.07 | 0.06 | 0.05 |
| R-0572 | 5.78 | 1.41 | 0.48 | 0.43 | 0.45 | 0.27 |
| R-0594 | 8.87 | 1.98 | 0.51 | 0.43 | 0.35 | 0.42 |
| R-0596 | 4.53 | 6.26 | 4.19 | 4.97 | 5.63 | 5.49 |
| R-0597 | 1.29 | 1.28 | 1.22 | 1.07 | 1.29 | 1.28 |
| R-0632 | 1.34 | 0.92 | 1.08 | 0.83 | 1.06 | 1.11 |
| R-0635 | 0.03 | 0 | 0.04 | 0.03 | 0 | 0.01 |
| R-0636 | 0.24 | 0.18 | 0.18 | 0.16 | 0.2 | 0.18 |
| R-0666 | 0.13 | 0.19 | 0.24 | 0.21 | 0.07 | 0.13 |
| R-0681 | 6.88 | 1.32 | 0.02 | 0.01 | 0 | 0 |
| R-0683 | 2.62 | 2.07 | 2.84 | 1.73 | 1.89 | 1.92 |
| R-0688 | 0.18 | 0.19 | 0.19 | 0.16 | 0.15 | 0.12 |
| R-0699 | 2.07 | 2.06 | 1.73 | 2.55 | 2.62 | 2.08 |
| R-0705 | 0.48 | 0.5 | 0.4 | 0.44 | 0.45 | 0.33 |
| R-0726 | 0.1 | 0.08 | 0.14 | 0.08 | 0.15 | 0.1 |
| R-0727 | 0.34 | 0.29 | 0.3 | 0.23 | 0.28 | 0.33 |
| R-0749 | 0.03 | 0 | 0.01 | 0.03 | 0 | 0.03 |
| R-0764 | 11.16 | 12.62 | 13.3 | 11.88 | 11.23 | 11.09 |

… (38 more rows in the original file)

**Sheet: Fire services**

| Private fire services, Breakneck Hill zone, from cross-connection and fire service card file |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Account | Premises | System | Plan year | Sprinkler demand, gpm | Hose allowance, gpm | Total demand, gpm | Pressure required at street connection at total demand, psi | Supply at design: static / residual psi / flow gpm (year) | Nearest hydrant | Backflow assembly |
| 20-1088-2 | Mill No. 4 Lofts | Wet pipe, ord. hazard group 1 retail / residential | 2006 | 270 | 250 | 520 | 55 | 97 / 84 / 1,290 (2005) | H-208 | DCDA, tested 06/25 |
| 20-1093-0 | Fontaine Baking Co. | Wet pipe, ord. hazard group 1 | 1999 | 230 | 250 | 480 | 48 | 93 / 81 / 1,240 (1998) | H-214 | DCDA, tested 06/25 |
| 20-1121-4 | Quarry Pond Apartments | Wet pipe, light hazard (13R) | 2011 | 200 | 100 | 300 | 50 | 90 / 77 / 1,150 (2010) | H-219 | DCDA, tested 07/25 |
| 20-1130-9 | Saylesbrook Elementary | Wet pipe, light hazard | 2003 | 160 | 250 | 410 | 47 | 86 / 75 / 1,060 (2002) | H-226 | DCDA, tested 05/25 |
| 20-1107-1 | Old Quarry Manor | Wet pipe, light hazard, 3 story, no fire pump | 2001 | 220 | 100 | 320 | 46 | 77 / 66 / 980 (2000) | H-233 | DCDA, tested 05/25 |

## 06\_QWD\_step\_tests\_field\_forms.xlsx

[Open the file](inputs/06_QWD_step_tests_field_forms.xlsx) · Excel workbook, 7 KB

**Sheet: Step test 1**

| QWD field form F-22  Pressure step test |   |   |   |   |   |
|---|---|---|---|---|---|
| Step test 1 – night of Nov 12-13, 2025 |   |   |   |   |   |
| Zone: Breakneck Hill    Station: 7    By: B. Patel, JF |   |   |   |   |   |
| Step | Time | PRV outlet, psi | AZP, psi | CP, psi | Inlet flow FIT-701, gpm |
| 1 | 01:00 | 104.4 | 94 | 75.1 | 154.5 |
| 1 | 01:15 | 104.5 | 94.2 | 75.3 | 156.7 |
| 1 | 01:30 | 104.3 | 94 | 75.2 | 156.4 |
| 2 | 01:45 | 93.9 | 84 | 64.8 | 132.8 |
| 2 | 02:00 | 93.8 | 83.6 | 64.8 | 133.1 |
| 2 | 02:15 | 94 | 83.9 | 65.1 | 131.9 |
| 3 | 02:30 | 84.1 | 74.1 | 55.7 | 114.3 |
| 3 | 02:45 | 84.2 | 73.8 | 55.6 | 113.9 |
| 3 | 03:00 | 84 | 74.2 | 55.5 | 114 |
| 4 | 03:15 | 74.1 | 64.4 | 45.7 | 99 |
| 4 | 03:30 | 74.1 | 64.1 | 45.5 | 97.9 |
| 4 | 03:45 | 74.2 | 64.2 | 45.5 | 98.2 |
| - Start with PRV-7 wide open, then pilot down. 45 min per step. |   |   |   |   |   |
| - 34 F, clear, calm. No hydrants or flushing. Bakery running normal overnight shift. |   |   |   |   |   |
| - CP logger low of 45 at last step. No calls. |   |   |   |   |   |
| - Boundary valves: per GIS all N.C. |   |   |   |   |   |

**Sheet: Step test 2**

| QWD field form F-22  Pressure step test |   |   |   |   |   |
|---|---|---|---|---|---|
| Step test 2 – night of Feb 19-20, 2026 |   |   |   |   |   |
| Zone: Breakneck Hill    Station: 7    By: B. Patel, JF |   |   |   |   |   |
| Step | Time | PRV outlet, psi | AZP, psi | CP, psi | Inlet flow FIT-701, gpm |
| 1 | 01:00 | 71.9 | 62.2 | 43.9 | 75.3 |
| 1 | 01:15 | 71.9 | 62.1 | 43.4 | 75.9 |
| 1 | 01:30 | 72.1 | 62.3 | 43.5 | 76.5 |
| 2 | 01:45 | 80.2 | 70.5 | 51.8 | 83.9 |
| 2 | 02:00 | 79.5 | 69.8 | 51.2 | 82 |
| 2 | 02:15 | 80 | 70.3 | 51.6 | 82.5 |
| 3 | 02:30 | 88 | 78.3 | 59.4 | 89.3 |
| 3 | 02:45 | 88 | 78.3 | 59.2 | 87.5 |
| 3 | 03:00 | 88 | 78.1 | 59.5 | 88.4 |
| 4 | 03:15 | 96 | 86.1 | 67.5 | 95.5 |
| 4 | 03:30 | 96.2 | 86.3 | 67.9 | 97.5 |
| 4 | 03:45 | 96 | 86 | 67.2 | 97.1 |
| - Start at night setting, then up. 45 min per step. |   |   |   |   |   |
| - 29 F, overcast. Nothing else going on in zone. |   |   |   |   |   |
| - Returned to program 0400. |   |   |   |   |   |

## 07\_QWD\_break\_history\_2020-2026.csv

[Open the file](inputs/07_QWD_break_history_2020-2026.csv) · CSV table, 12 KB

| break\_id | date | zone | street | asset | diameter\_in | material | installed | failure | water\_off\_hr | services\_out | reported\_by |
|---|---|---|---|---|---|---|---|---|---|---|---|
| B20-001 | 2020-11-25 | Breakneck Hill | Smithy Ct | main | 6.0 | AC | 1957 | circumferential | 5.5 | 24 | customer |
| B20-002 | 2020-11-28 | Breakneck Hill | Wharfdale Ave | main | 6.0 | CI | 1938 | circumferential | 2.9 | 40 | police |
| B20-003 | 2020-12-14 | Breakneck Hill | Smithy Ct | main | 6.0 | AC | 1957 | circumferential | 3.3 | 9 | customer |
| B20-004 | 2020-12-15 | Old Mill | Weaver St | main | 6.0 | CI | 1921 | circumferential | 6.1 | 34 | crew |
| B20-005 | 2020-12-20 | Lower Service | Front St | main | 8.0 | CI | 1908 | circumferential | 7.4 | 16 | customer |
| B20-006 | 2020-12-24 | Lower Service | Mill St | main | 6.0 | CI | 1911 | circumferential | 2.8 | 8 | customer |
| B20-007 | 2020-12-25 | Breakneck Hill | Ledge St | main | 6.0 | CI | 1926 | circumferential | 6.7 | 36 | police |
| B20-008 | 2020-12-31 | Old Mill | Spinner Ln | main | 6.0 | CI | 1924 | circumferential | 3.7 | 45 | customer |
| B21-001 | 2021-01-18 | Lantern Ridge | Kiln Hill Rd | main | 8.0 | DI | 1969 | corrosion hole | 4.6 | 11 | customer |
| B21-002 | 2021-01-30 | Lower Service | Chapel St | service | 1.0 | lead gooseneck | 1917 | corrosion hole | 7.3 | 1 | customer |
| B21-003 | 2021-03-03 | Lantern Ridge | Juniper Way | main | 8.0 | PVC | 1992 | joint | 6.7 | 38 | customer |
| B21-004 | 2021-03-15 | Breakneck Hill | Wharfdale Ave | main | 6.0 | CI | 1938 | circumferential | 5.3 | 38 | customer |
| B21-005 | 2021-03-19 | Old Mill | Spinner Ln | main | 6.0 | CI | 1924 | corrosion hole | 4.0 | 35 | customer |
| B21-006 | 2021-03-28 | Old Mill | Manville Cutoff | main | 8.0 | DI | 1966 | corrosion hole | 3.0 | 31 | customer |
| B21-007 | 2021-04-02 | Breakneck Hill | Wharfdale Ave | service | 1.0 | copper | 1938 | corrosion hole | 6.5 | 1 | police |
| B21-008 | 2021-04-22 | Lower Service | Mill St | main | 6.0 | CI | 1911 | joint | 5.2 | 18 | police |
| B21-009 | 2021-04-27 | Old Mill | Spinner Ln | main | 6.0 | CI | 1924 | corrosion hole | 7.7 | 42 | police |
| B21-010 | 2021-04-30 | Lower Service | Mill St | main | 6.0 | CI | 1911 | joint | 5.4 | 19 | customer |
| B21-011 | 2021-05-18 | Lower Service | Canal Ct | main | 6.0 | CI | 1915 | corrosion hole | 8.2 | 29 | police |
| B21-012 | 2021-06-11 | Lower Service | Canal Ct | main | 6.0 | CI | 1915 | longitudinal | 8.5 | 23 | police |
| B21-013 | 2021-06-19 | Lower Service | Mill St | main | 6.0 | CI | 1911 | circumferential | 2.9 | 16 | crew |
| B21-014 | 2021-06-26 | Lower Service | Chapel St | main | 6.0 | CI | 1917 | circumferential | 4.5 | 11 | police |
| B21-015 | 2021-07-01 | Old Mill | Weaver St | main | 6.0 | CI | 1921 | longitudinal | 2.7 | 35 | crew |
| B21-016 | 2021-07-16 | Old Mill | Manville Cutoff | main | 8.0 | DI | 1966 | joint | 3.8 | 6 | DPW |
| B21-017 | 2021-07-24 | Lower Service | Chapel St | main | 6.0 | CI | 1917 | circumferential | 4.6 | 11 | police |
| B21-018 | 2021-08-01 | Lower Service | Chapel St | main | 6.0 | CI | 1917 | joint | 2.6 | 33 | customer |
| B21-019 | 2021-08-29 | Lantern Ridge | Great Rd | main | 12.0 | CI | 1922 | corrosion hole | 6.3 | 15 | police |
| B21-020 | 2021-09-14 | Breakneck Hill | Hemlock Dr | main | 8.0 | PVC | 1988 | joint | 5.4 | 30 | police |
| B21-021 | 2021-09-17 | Breakneck Hill | Sayles Hill Rd | main | 8.0 | CI | 1931 | joint | 7.2 | 45 | customer |
| B21-022 | 2021-10-21 | Lower Service | Mill St | main | 6.0 | CI | 1911 | joint | 4.5 | 39 | customer |
| B21-023 | 2021-11-03 | Lower Service | Carrington Ave | main | 8.0 | AC | 1955 | circumferential | 4.6 | 43 | police |
| B21-024 | 2021-11-06 | Lantern Ridge | Lantern Rd | main | 8.0 | CI | 1941 | circumferential | 2.8 | 19 | police |
| B21-025 | 2021-11-09 | Breakneck Hill | Quarry Ln | main | 6.0 | CI | 1934 | joint | 8.2 | 19 | customer |
| B21-026 | 2021-11-14 | Lantern Ridge | Juniper Way | main | 8.0 | PVC | 1992 | joint | 5.5 | 11 | customer |
| B21-027 | 2021-11-27 | Breakneck Hill | Smithy Ct | main | 6.0 | AC | 1957 | circumferential | 3.5 | 15 | police |
| B21-028 | 2021-12-15 | Breakneck Hill | Sayles Hill Rd | main | 8.0 | CI | 1931 | joint | 5.5 | 27 | DPW |
| B21-029 | 2021-12-19 | Breakneck Hill | Smithy Ct | main | 6.0 | AC | 1957 | circumferential | 8.6 | 27 | crew |
| B21-030 | 2021-12-28 | Breakneck Hill | Ledge St | main | 6.0 | CI | 1926 | joint | 3.7 | 24 | police |
| B22-001 | 2022-01-01 | Lower Service | Lower River Rd | main | 10.0 | CI | 1919 | corrosion hole | 8.1 | 17 | police |
| B22-002 | 2022-01-19 | Breakneck Hill | Smithy Ct | service | 1.0 | galvanized | 1957 | corrosion hole | 3.2 | 1 | customer |
| B22-003 | 2022-01-19 | Old Mill | Weaver St | main | 6.0 | CI | 1921 | longitudinal | 7.8 | 11 | customer |
| B22-004 | 2022-01-29 | Lower Service | Chapel St | main | 6.0 | CI | 1917 | joint | 8.0 | 22 | customer |
| B22-005 | 2022-02-04 | Breakneck Hill | Smithy Ct | main | 6.0 | AC | 1957 | circumferential | 4.3 | 45 | crew |
| B22-006 | 2022-02-15 | Lantern Ridge | Lantern Rd | service | 1.0 | galvanized | 1941 | compression joint | 5.5 | 1 | DPW |
| B22-007 | 2022-02-26 | Breakneck Hill | Quarry Ln | main | 6.0 | CI | 1934 | corrosion hole | 7.6 | 14 | customer |
| B22-008 | 2022-03-09 | Breakneck Hill | Breakneck Hill Rd | main | 8.0 | CI | 1928 | circumferential | 4.8 | 16 | customer |
| B22-009 | 2022-03-10 | Lantern Ridge | Lantern Rd | main | 8.0 | CI | 1941 | joint | 8.1 | 36 | customer |
| B22-010 | 2022-03-24 | Breakneck Hill | Hemlock Dr | main | 8.0 | PVC | 1988 | tapping saddle | 7.1 | 4 | customer |
| B22-011 | 2022-04-22 | Lower Service | Carrington Ave | main | 8.0 | AC | 1955 | circumferential | 3.3 | 16 | crew |
| B22-012 | 2022-04-29 | Lower Service | Chapel St | main | 6.0 | CI | 1917 | corrosion hole | 8.0 | 40 | crew |
| B22-013 | 2022-04-30 | Lower Service | Mill St | main | 6.0 | CI | 1911 | joint | 2.6 | 41 | crew |
| B22-014 | 2022-05-29 | Lower Service | Mill St | main | 6.0 | CI | 1911 | longitudinal | 3.4 | 21 | customer |
| B22-015 | 2022-06-07 | Lower Service | Carrington Ave | service | 1.0 | copper | 1955 | compression joint | 5.9 | 1 | customer |
| B22-016 | 2022-06-08 | Old Mill | Manville Cutoff | main | 8.0 | DI | 1966 | corrosion hole | 7.8 | 16 | DPW |
| B22-017 | 2022-06-20 | Lower Service | Lower River Rd | main | 10.0 | CI | 1919 | joint | 5.8 | 7 | crew |
| B22-018 | 2022-08-27 | Old Mill | Weaver St | main | 6.0 | CI | 1921 | joint | 6.8 | 44 | customer |
| B22-019 | 2022-10-26 | Lower Service | Canal Ct | main | 6.0 | CI | 1915 | longitudinal | 7.5 | 27 | customer |
| B22-020 | 2022-12-06 | Lower Service | Front St | main | 8.0 | CI | 1908 | circumferential | 3.9 | 7 | DPW |
| B22-021 | 2022-12-12 | Lantern Ridge | Great Rd | main | 12.0 | CI | 1922 | circumferential | 4.2 | 10 | DPW |

… (75 more rows in the original file)

## 08\_weather\_daily\_operations\_yard.csv

[Open the file](inputs/08_weather_daily_operations_yard.csv) · CSV table, 4 KB

| date | tmax\_F | tmin\_F | precip\_in | snow\_depth\_in |
|---|---|---|---|---|
| 2025-09-01 | 79 | 62 | 0.0 | 0 |
| 2025-09-02 | 77 | 62 | 0.0 | 0 |
| 2025-09-03 | 68 | 49 | 0.0 | 0 |
| 2025-09-04 | 73 | 60 | 0.0 | 0 |
| 2025-09-05 | 81 | 67 | 0.0 | 0 |
| 2025-09-06 | 81 | 64 | 0.06 | 0 |
| 2025-09-07 | 77 | 64 | 0.0 | 0 |
| 2025-09-08 | 75 | 64 | 1.08 | 0 |
| 2025-09-09 | 68 | 51 | 0.0 | 0 |
| 2025-09-10 | 68 | 55 | 0.0 | 0 |
| 2025-09-11 | 71 | 54 | 0.0 | 0 |
| 2025-09-12 | 76 | 65 | 0.0 | 0 |
| 2025-09-13 | 75 | 58 | 0.0 | 0 |
| 2025-09-14 | 79 | 63 | 0.0 | 0 |
| 2025-09-15 | 81 | 68 | 0.0 | 0 |
| 2025-09-16 | 74 | 55 | 1.71 | 0 |
| 2025-09-17 | 77 | 64 | 0.0 | 0 |
| 2025-09-18 | 77 | 65 | 0.0 | 0 |
| 2025-09-19 | 74 | 61 | 0.0 | 0 |
| 2025-09-20 | 69 | 56 | 0.0 | 0 |
| 2025-09-21 | 78 | 61 | 0.0 | 0 |
| 2025-09-22 | 80 | 69 | 0.0 | 0 |
| 2025-09-23 | 76 | 61 | 0.0 | 0 |
| 2025-09-24 | 68 | 56 | 0.0 | 0 |
| 2025-09-25 | 62 | 43 | 0.0 | 0 |
| 2025-09-26 | 68 | 51 | 0.0 | 0 |
| 2025-09-27 | 66 | 53 | 0.0 | 0 |
| 2025-09-28 | 70 | 55 | 0.05 | 0 |
| 2025-09-29 | 80 | 65 | 0.11 | 0 |
| 2025-09-30 | 70 | 54 | 0.0 | 0 |
| 2025-10-01 | 73 | 56 | 0.0 | 0 |
| 2025-10-02 | 72 | 56 | 0.47 | 0 |
| 2025-10-03 | 64 | 48 | 0.0 | 0 |
| 2025-10-04 | 65 | 50 | 0.0 | 0 |
| 2025-10-05 | 68 | 52 | 0.59 | 0 |
| 2025-10-06 | 70 | 55 | 0.0 | 0 |
| 2025-10-07 | 75 | 55 | 0.0 | 0 |
| 2025-10-08 | 70 | 56 | 0.24 | 0 |
| 2025-10-09 | 66 | 53 | 0.0 | 0 |
| 2025-10-10 | 68 | 48 | 0.0 | 0 |
| 2025-10-11 | 65 | 51 | 0.0 | 0 |
| 2025-10-12 | 71 | 54 | 0.0 | 0 |
| 2025-10-13 | 67 | 54 | 0.0 | 0 |
| 2025-10-14 | 68 | 48 | 0.0 | 0 |
| 2025-10-15 | 70 | 51 | 0.0 | 0 |
| 2025-10-16 | 74 | 61 | 0.0 | 0 |
| 2025-10-17 | 76 | 62 | 0.0 | 0 |
| 2025-10-18 | 70 | 54 | 0.33 | 0 |
| 2025-10-19 | 61 | 41 | 0.0 | 0 |
| 2025-10-20 | 60 | 43 | 0.0 | 0 |
| 2025-10-21 | 67 | 52 | 0.0 | 0 |
| 2025-10-22 | 59 | 47 | 1.02 | 0 |
| 2025-10-23 | 62 | 45 | 0.0 | 0 |
| 2025-10-24 | 72 | 60 | 0.0 | 0 |
| 2025-10-25 | 70 | 52 | 0.12 | 0 |
| 2025-10-26 | 66 | 51 | 0.09 | 0 |
| 2025-10-27 | 55 | 39 | 0.0 | 0 |
| 2025-10-28 | 56 | 37 | 0.0 | 0 |
| 2025-10-29 | 55 | 38 | 0.0 | 0 |

… (122 more rows in the original file)

## 09\_Fire\_District\_flow\_tests\_Dec2025.pdf

[Open the file](inputs/09_Fire_District_flow_tests_Dec2025.pdf) · PDF, 4 KB

```
QUINSNICKET FIRE DISTRICT
Office of the Chief
Lincoln, Rhode Island
December 9, 2025
Lars Luna, Superintendent
Quinsnicket Water District
Re: Hydrant flow tests, Breakneck Hill zone, December 2-3, 2025
Lars,
These are the results from the tests we ran with your crew on the night of December 2. We went late on
purpose so that your valve was on its night setting, which is the lower of the two. The gauge hydrant is the one
listed. Flow was taken with a pitot at the next hydrant downstream.
Hydrant
Location
Time
Static,
psi
Residual,
psi
Flow,
gpm
Calculated
flow at 20 psi,
gpm
2019 test, same
hydrant: static /
residual / flow
H-208
Breakneck Hill Rd at
Station 7
23:20
68
57
1,010
2,240
98 / 86 / 1,290
H-214
Quarry Ln, west end
23:35
63
55
920
2,280
94 / 83 / 1,220
H-219
Ledge St
00:05
58
49
880
1,910
89 / 77 / 1,160
H-226
Breakneck Hill Rd,
school
00:20
55
47
810
1,800
86 / 75 / 1,050
H-233
Sayles Hill Rd, top
of hill
00:50
44
36
690
1,250
76 / 65 / 960
Our target for this part of town is 1,000 gpm at 20 psi residual. All five hydrants meet it. The top of the hill is
the weakest, as it always was. From the standpoint of hydrant flow for the engine companies I have no
objection to the valve staying in service.
Pressures were steady during flow and the valve opened up the way Brandon said it would. Please send me a
copy of the study when it is out.
Sincerely,
Peter Wallace
Chief of Department
QFD file 25-HFT-031
```

## 10\_Member\_zone\_questionnaires.xlsx

[Open the file](inputs/10_Member_zone_questionnaires.xlsx) · Excel workbook, 9 KB

**Sheet: Nipsachuck – Mill Village**

| MWRC member zone questionnaire – pressure management interest |   |   |
|---|---|---|
| Item | Response | Unit / basis |
| Utility | Nipsachuck Water District |   |
| Zone | Mill Village |   |
| Completed by | Michael Bell, Superintendent | 02/12/26 |
| Length of main | 9.4 | miles |
| Service connections | 870 | active |
| Average service length, main to meter | 25 | ft per connection, meters are in basements |
| Main material | Unlined cast iron 91%, AC 5%, PVC 4% | by length |
| Main installed | 1908-1936 (iron) |   |
| Average zone pressure, night | 97 | psi, 2-week logger |
| Critical point pressure, night | 71 | psi |
| Critical point pressure, summer peak hour | 64 | psi, July 2025 |
| Minimum night flow | 132 | gpm, Oct 2025, single inlet meter |
| Night use estimate | 24 | gpm, AMI sample plus mills |
| Main breaks, last 5 years | 7, 9, 6, 8, 10 | per year |
| Last leak survey | 2017 |   |
| Private fire services | 4, demands not looked up |   |
| Boundary valves | 3 closed valves to the low zone | exercised 2022 |
| Variable cost of water | 1180 | \$ per MG, own wells, power and chemicals |
| Reduction wanted | Same as the pilot, about 32 psi at night and 20 by day |   |
| Comments |   |   |
| We lose more than a third of what we pump into this zone and the Board wants to see action this year. If we got what Lars got we would be done. Vault is about \$85,000 installed, quote in hand. We would go to bid in May. |   |   |

**Sheet: Conanicus – Harbor**

| MWRC member zone questionnaire – pressure management interest |   |   |
|---|---|---|
| Item | Response | Unit / basis |
| Utility | Conanicus Water Company |   |
| Zone | Harbor |   |
| Completed by | General Manager | 02/09/26 |
| Length of main | 8.1 | miles |
| Service connections | 640 | active, about 200 seasonal |
| Average service length, main to meter | 20 | ft per connection |
| Main material | PVC 88%, DI 12% | by length |
| Main installed | 1984-2011 |   |
| Average zone pressure, night | 82 | psi |
| Critical point pressure, night | 66 | psi |
| Critical point pressure, summer peak hour | 53 | psi, August 2025 |
| Minimum night flow | 24 | gpm, Nov 2025 |
| Night use estimate | 13 | gpm, AMI, all accounts |
| Main breaks, last 5 years | 0, 1, 0, 1, 1 | per year |
| Last leak survey | 2024, nothing found |   |
| Private fire services | 2, hydraulic data on file |   |
| Boundary valves | None, stand-alone zone |   |
| Variable cost of water | 3900 | \$ per MG, purchased and trucked in peak summer weeks |
| Reduction wanted | 20 psi, all hours |   |
| Comments |   |   |
| Plastic pipe so we hear leakage should respond even better to pressure than iron. Summer supply is our problem and the customers are used to conserving. Would like to know the gallons per day we can put in our supply plan. |   |   |

**Sheet: Ponaganset – Ridge**

| MWRC member zone questionnaire – pressure management interest |   |   |
|---|---|---|
| Item | Response | Unit / basis |
| Utility | Ponaganset Fire District, Water Dept. |   |
| Zone | Ridge |   |
| Completed by | Water Operator in Charge | 02/20/26 |
| Length of main | 11.2 | miles |
| Service connections | 790 | active |
| Average service length, main to meter | 30 | ft per connection |
| Main material | CI 40%, DI 25%, PVC 35% | by length |
| Main installed | 1940-2005 |   |
| Average zone pressure, night | 78 | psi |
| Critical point pressure, night | 46 | psi, top of Ridge Rd |
| Critical point pressure, summer peak hour | 37 | psi, July 2025 |
| Minimum night flow | 78 | gpm, Nov 2025 |
| Night use estimate | 26 | gpm, 1.2 gph per account plus two farms |
| Main breaks, last 5 years | 4, 3, 5, 4, 3 | per year |
| Last leak survey | 2021 |   |
| Private fire services | 1, school at the bottom of the hill |   |
| Boundary valves | 2, one shut and one check valve |   |
| Variable cost of water | 960 | \$ per MG, own wells |
| Reduction wanted | 20 psi, all hours |   |
| Comments |   |   |
| About 60 homes on the upper part of Ridge Rd sit well above the rest of the zone. Most of the zone is in the valley at 85 to 110 psi. |   |   |

## 11\_MWRC\_guide\_for\_authors\_2024.docx

[Open the file](inputs/11_MWRC_guide_for_authors_2024.docx) · Word document, 38 KB

#### MWRC Technical Reports: Guide for Authors

Publications Committee, revised October 2024. Questions to Betty Walsh, Chair.

##### Who reads these

Superintendents, operators, board members and a few engineers at small water systems. Many read only the first two pages. Reports are posted on our website, quoted in rate filings and sent to state staff, so what goes in the abstract travels a long way without the rest of the report attached.

##### Shape and length

- Title page: title, report number, authors, date. New reports carry the next number in the series. The last one issued was TR-26-02.

- Abstract, no more than 250 words.

- Practice Points: three to six plain statements a superintendent could act on. They follow the abstract.

- Body: no more than 5,000 words, excluding tables, captions, references and appendices. Use the section order that suits the work, but methods have to be full enough for another engineer to repeat the calculation.

- References, author and date style. Cite only what you have used and are sure of.

- Appendices for supporting tables. Large data sets stay in the companion workbook, which is kept on file and released on request.

##### Numbers and units

- US customary units: gpm, gpd, psi, miles, million gallons. Say which in every table heading.

- Round to what the measurement supports.

- Any saving given in the abstract or Practice Points carries its basis and a range.

- Define technical terms the first time they appear.

##### Figures and tables

- Number figures and tables separately, caption every one and refer to each in the text.

- Label axes with units. Figures must still read when printed in black and white at 6.5 inches wide.

- One message per figure. No 3-D charts.

- Tables set as tables, not pictures.

##### People and places

- The host utility is named. Its customers are not: describe them by type and give no address or account number. This covers tables, maps and figure labels too.

- Other members are named only with their agreement. Members who fill in a questionnaire for a study have agreed.

- Anything touching on the security or safety of a particular building goes to the utility directly and not into a public report.

##### Review

The Committee reads every report before it is issued. Reviewers look first at whether the conclusions follow from the data, then at whether a small system could use them.

## 12\_Gray\_Acoustic\_leak\_survey\_Breakneck\_Hill.pdf

[Open the file](inputs/12_Gray_Acoustic_leak_survey_Breakneck_Hill.pdf) · PDF, 4 KB

```
GRAY ACOUSTIC SURVEY LLC
Leak detection and line location, Cranston, Rhode Island
Report GAS 25-118 (final, revised after repairs)
Client: Quinsnicket Water District, L. Luna
Area: Breakneck Hill zone, 16.8 miles of main
Field dates: December 8, 9 and 10, 2025. Report date: January 9, 2026
1. Method
All accessible hydrants, main valves and curb stops in the zone were sounded by electronic ground
microphone. Suspect sections were correlated. 214 contact points were sounded over three days. Plastic main
on Hemlock Drive was sounded at every service because noise carries poorly in PVC. Zone pressure was 72 to
75 psi while we were working, which is lower than when we surveyed the zone in 2021 at over 90 psi. Leak
noise is weaker at lower pressure and we slowed down to allow for it.
2. Leaks found and repaired
Leak
Location
Type
Pressure at
excavation,
psi
Estimated
flow at that
pressure,
gpm
Repaired
Remarks
L-1
Sayles Hill Rd at
#212
8-in cast iron,
bell joint
71
18
12/16/25,
13:30
Large void under pipe,
stones washed clean and
rounded. Running to a storm
drain. This one has been
going a long time, well over
a year in my opinion.
L-2
Ledge St #41
1-in service at
corporation
74
7
12/18/25,
11:00
Copper pinholed from
outside. Heavy mineral
staining on ledge. At least a
year.
L-3
Wharfdale Ave
at Quarry Ln
Hydrant lateral
valve, packing
and bonnet
69
5
01/06/26,
14:15
Owner next door says the
swale has been wet since
spring 2025.
Flows are my estimate from the size of the opening and the gauge pressure, or bucket and stopwatch for L-3.
Treat them as good to about 25 percent either way.
3. Result
Total estimated recovery is 30 gpm, or about 43,000 gallons per day. No other points of interest were left
open. I sounded the three leak sites again on January 7 and all were quiet.
4. Recommendation
Two-year survey cycle for the iron parts of the zone. The PVC section could be done every four years.
Christopher Gray
Owner
```
