# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## NRS-26-03187\_Findings\_Report.docx

[Open the file](output/NRS-26-03187_Findings_Report.docx) · Word document, 42 KB

**Case:** NRS-26-03187 **Customer:** Mokelumne Equipment Rental Co. **Date:** June 18, 2026  
**To:** Beverly James, Controller **From:** Arjun Morales, Quality Assurance, Natoma Rental Systems, Inc.

#### Summary

**Five of the seven disputed invoices are wrong and two are right.** The five were billed too high by \$2,754.08 in all.

We then recalculated all 740 invoices from April 1 to June 12. **32 were billed too high, by \$13,319.02 in all.** None was billed too low. There are two causes:

- **Driver exchanges are charged as two rentals (15 invoices, all branches, \$7,872.40).** This is a fault in our 8.4 software. When a driver records a machine swap in the Driver App, Counter does not tie the replacement to the original machine.

- **Lodi lost its hour of grace (17 invoices, Lodi only, \$5,446.62).** The grace period in Lodi’s setup was changed from 60 minutes to 0 on May 11.

**Your April invoices can be relied upon.** Every one is correct to the cent.

**Neither cause has gone away.** Each branch needs to take the steps under “What the branches should do now” before closing more contracts. The first step, at Lodi, is a single setting.

#### The seven disputed invoices

[TABLE]

Billed, correct and credit amounts are invoice totals, with waiver, fee, delivery and tax. The workbook shows each charge separately.

#### Cause 1: driver exchanges charged as two rentals

When a machine is swapped, the customer has one rental. The days run from when the first machine went out to when the last one came back. To do this, Counter needs to know which machine the replacement belongs to.

Exchanges keyed at the counter carry that link, and all of them were charged correctly. Version 8.4 also lets drivers record an exchange at the job site, and those arrive **without the link**. All 26 driver exchanges in your data lack it. Counter then starts a new rental for the replacement, and the customer loses the benefit of the week rate and may pay for an extra day.

**Example, invoice 118675 (Manteca Unified Facilities):**

| **Backhoe, day rate 325.00, week rate 1,180.00** | **Days** | **Charge**   |
|--------------------------------------------------|----------|--------------|
| As billed: first backhoe, May 13 to 14           | 2        | 650.00       |
| As billed: replacement, May 14 to 18             | 4        | 1,180.00     |
| **As billed, total**                             |          | **1,830.00** |
| **Correct: one rental, May 13 to 18**            | **5**    | **1,180.00** |

The problem began at each branch when its Driver App was turned on: Stockton and Tracy May 4, Manteca May 11, Lodi May 18. Our release notes did not warn you of it. Support could not reproduce it earlier because the test exchange was keyed at the counter.

#### Cause 2: no hour of grace at Lodi

A rental day is 24 hours. If a machine comes back up to one hour late, your terms do not charge for another day. Until May 3 that hour was one setting for the whole company. Version 8.4 gave each branch its own setting, on the Branch screen just below Saturday hours, and copied 60 minutes to all four.

On May 11 at 2:22 p.m., Lodi’s setting was changed to 0. Since then, even a few minutes past the 24 hours has added a full day at Lodi. The same save updated Lodi’s Saturday hours and telephone extension, so the change may well have been accidental, but the log does not record a reason. The other three branches are still at 60.

#### All 32 invoices, by branch

| **Branch**       | **Driver exchange** | **Lodi grace** | **Invoices to credit** | **Credit due (\$)** |
|------------------|---------------------|----------------|------------------------|---------------------|
| Stockton         | 3                   | 0              | 3                      | 1,159.31            |
| Manteca          | 4                   | 0              | 4                      | 1,877.76            |
| Lodi             | 6                   | 17             | 23                     | 9,930.21            |
| Tracy            | 2                   | 0              | 2                      | 351.74              |
| **All branches** | **15**              | **17**         | **32**                 | **13,319.02**       |

Another 11 invoices have one of these problems but the right total, so they need no credit. They are listed in the workbook so that no one credits them by mistake.

#### Can the April invoices be relied upon?

Yes. We recalculated all 288 April invoices (\$336,669.39) from the times out and in, your rate book, price agreements, grace hour, fees and tax. Every one agrees. The grace hour was applied at Lodi throughout April, and all April exchanges were keyed at the counter and charged as one rental. The 28 invoices of May 1 and 2, before the upgrade, are also correct.

This shows that the calculations are right. It cannot show whether a time, a machine or a delivery charge was keyed correctly in the first place.

#### What the branches should do now

##### Lodi: before closing any more contracts

Open Setup \> Branch \> 03 Lodi and set the grace period (GRACE_MIN) to **60**. Save. The change applies to every contract closed afterwards. It does not correct invoices already posted.

##### All branches: before closing a contract that had an exchange

1.  Open the contract and choose Lines. Look for a replacement line with no original line number.

2.  Select the replacement line and press **F7, Link to Original**.

3.  Select the line of the **first** machine that was sent out, and save. If there was more than one exchange, link every replacement to that first machine.

4.  Press **F9, Estimate Charges**. The replacement should show 0 days and 0.00.

5.  If it does not, do not close the contract. Call Technical Support, weekdays 6:00 to 18:00.

Do not link equipment that was simply **added** to a contract. That is a separate rental and is charged correctly.

##### All branches: new exchanges

Until the software is corrected, ask drivers to telephone exchanges in, and key them on the Exchange screen at the counter. Drivers can go on using the app for everything else. I do not yet have a date for the correction. Please keep to these steps until Natoma confirms in writing that it is installed.

##### Open contracts and recent invoices

On June 12 at 6:00 p.m., 19 of your 71 open contracts needed one of these steps. Five have a driver exchange to link: R041515, R041669 and R041720 (Stockton), R041599 (Tracy) and R041787 (Lodi). The 15 open at Lodi, including R041787, need the grace setting. The workbook lists them all.

Invoices posted after that time are not in our data. Please check any that had a driver exchange, and any closed at Lodi before the setting is put back where a machine came back up to an hour past a full day.

##### Credits

Branches should not work out credits themselves. Ms. James’s office will issue them from the workbook. A posted invoice cannot be recalculated, so each correction is a credit memo.

##### Price agreements

Counter does not renew agreements. San Joaquin Underground’s 10% agreement ends **June 30**. Unless it is renewed, contracts opened from July 1 will be at rate book prices, as happened with Brannan Slough.

#### How we checked

We rebuilt the charge calculation from the User Guide and your setup tables and ran it on all 740 invoices. With the faults left in, it matched every posted invoice to the cent, which confirms we have the calculation right. We then ran it again with 60 minutes of grace at Lodi and every driver exchange linked. The differences are the 32 invoices. Ten invoices carry a line amount entered by your staff with a reason, such as a manager’s discount. We treated those amounts as intended.

## NRS-26-03187\_Invoice\_Corrections.xlsx

[Open the file](output/NRS-26-03187_Invoice_Corrections.xlsx) · Excel workbook, 34 KB

**Sheet: Invoices to credit**

| Invoices billed incorrectly - 32 invoices, April 1 to June 12, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Issue one credit memo per row, using the four columns under CREDIT and their total. All 32 invoices were billed too high. Delivery was billed correctly and is never credited. The environmental fee stops at 35.00 per invoice, so some credits for it are small or 0.00. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Covers invoices posted up to June 12, 2026, 6:00 p.m. Status is as of then. For PAID invoices the credit can be applied to another open invoice or refunded. "Disputed" marks the five of your seven disputed invoices that are wrong; the other two are right (see "Checked - no credit"). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| INVOICE |   |   |   |   |   |   |   |   | AMOUNT BILLED |   |   |   |   |   | CORRECT AMOUNT |
| Invoice | Invoice date | Branch | Acct no. | Account | Contract | Status | Disputed | Cause | Rental | Damage waiver | Env. fee | Delivery | Sales tax | Total | Rental |
| 118758 | 2026-05-26 14:19 | 01 Stockton | 10120 | Brannan Slough Constructors | R041410 | OPEN |   | Driver exchange not linked | 3540 | 0 | 35 | 0 | 321.75 | 3896.75 | 2685 |
| 118910 | 2026-06-08 16:53 | 01 Stockton | 10719 | Tracy Triangle Solar | R041716 | OPEN |   | Driver exchange not linked | 425 | 0 | 7.44 | 0 | 38.92 | 471.36 | 315 |
| 118938 | 2026-06-12 07:23 | 01 Stockton | 10120 | Brannan Slough Constructors | R041741 | OPEN |   | Driver exchange not linked | 1415 | 0 | 24.76 | 210 | 129.58 | 1779.34 | 1320 |
| 118675 | 2026-05-18 08:51 | 02 Manteca | 10886 | Manteca Unified Facilities | R041422 | OPEN | Yes | Driver exchange not linked | 2895 | 347.4 | 35 | 0 | 241.73 | 3519.13 | 2245 |
| 118791 | 2026-05-29 08:48 | 02 Manteca | 10973 | Peltier Road Winery Svcs | R041532 | OPEN |   | Driver exchange not linked | 1055 | 0 | 18.46 | 0 | 88.56 | 1162.02 | 945 |
| 118820 | 2026-06-01 10:40 | 02 Manteca | 10973 | Peltier Road Winery Svcs | R041542 | PAID |   | Driver exchange not linked | 2280 | 0 | 35 | 125 | 190.99 | 2630.99 | 1890 |
| 118855 | 2026-06-04 10:57 | 02 Manteca | 10681 | Roberts Island Reclamation | R041601 | OPEN |   | Driver exchange not linked | 990 | 0 | 17.33 | 210 | 83.1 | 1300.43 | 490 |
| 118617 | 2026-05-12 11:09 | 03 Lodi | 10906 | City of Lodi Public Works | R041381 | OPEN |   | Lodi grace period at zero | 294.4 | 35.33 | 5.15 | 0 | 24.71 | 359.59 | 262.2 |
| 118642 | 2026-05-14 10:00 | 03 Lodi | 10158 | San Joaquin Underground Inc | R041337 | OPEN |   | Lodi grace period at zero | 2052 | 246.24 | 35 | 210 | 172.18 | 2715.42 | 1615.5 |
| 118646 | 2026-05-14 11:15 | 03 Lodi | 10567 | Weberstown Roofing | R041406 | PAID |   | Lodi grace period at zero | 705 | 0 | 12.34 | 0 | 59.18 | 776.52 | 470 |
| 118660 | 2026-05-15 10:16 | 03 Lodi | 10412 | River Islands Landscape | R041430 | OPEN |   | Lodi grace period at zero | 1090 | 130.8 | 19.08 | 0 | 91.5 | 1331.38 | 730 |
| 118663 | 2026-05-15 13:06 | 03 Lodi | 10412 | River Islands Landscape | R041436 | PAID |   | Lodi grace period at zero | 1380 | 165.6 | 24.15 | 0 | 115.84 | 1685.59 | 960 |
| 118668 | 2026-05-16 11:54 | 03 Lodi | 10244 | Woodbridge Cellars Maintenance | R041463 | PAID | Yes | Lodi grace period at zero | 760 | 91.2 | 13.3 | 210 | 63.8 | 1138.3 | 380 |
| 118697 | 2026-05-20 09:07 | 03 Lodi | 10291 | Central Valley Tilt-Up | R041488 | PAID |   | Lodi grace period at zero | 140.8 | 0 | 2.46 | 0 | 11.82 | 155.08 | 70.4 |
| 118698 | 2026-05-20 09:38 | 03 Lodi | 10193 | Port Stockton Marine Repair | R041461 | OPEN | Yes | Driver exchange not linked | 1905 | 0 | 33.34 | 0 | 159.91 | 2098.25 | 1110 |
| 118716 | 2026-05-22 11:06 | 03 Lodi | 10651 | Collegeville Asphalt | R041484 | PAID |   | Driver exchange not linked | 2670 | 0 | 35 | 0 | 223.16 | 2928.16 | 2040 |
| 118722 | 2026-05-23 09:30 | 03 Lodi | 10244 | Woodbridge Cellars Maintenance | R041528 | OPEN |   | Lodi grace period at zero | 1065 | 127.8 | 18.64 | 0 | 89.4 | 1300.84 | 710 |
| 118730 | 2026-05-23 11:54 | 03 Lodi | 10452 | Lockeford Electric | R041470 | OPEN |   | Driver exchange not linked | 985 | 118.2 | 17.24 | 0 | 82.68 | 1203.12 | 835 |
| 118753 | 2026-05-26 11:57 | 03 Lodi | 10265 | Altamont Site Work Inc | R041508 | PAID |   | Driver exchange not linked | 2252.8 | 270.34 | 35 | 125 | 188.74 | 2871.88 | 1768.8 |
| 118767 | 2026-05-27 10:58 | 03 Lodi | 10180 | Tri-Cities Framing Co | R041494 | PAID |   | Lodi grace period at zero | 2575 | 309 | 35 | 95 | 215.33 | 3229.33 | 2100 |
| 118769 | 2026-05-27 11:54 | 03 Lodi | 10412 | River Islands Landscape | R041511 | OPEN |   | Driver exchange not linked | 2280 | 273.6 | 35 | 0 | 190.99 | 2779.59 | 1795 |
| 118779 | 2026-05-28 08:39 | 03 Lodi | 10769 | Byron Highway Demolition | R041579 | PAID |   | Lodi grace period at zero | 160 | 0 | 2.8 | 0 | 13.43 | 176.23 | 80 |
| 118795 | 2026-05-29 11:27 | 03 Lodi | 10265 | Altamont Site Work Inc | R041586 | PAID |   | Lodi grace period at zero | 818.4 | 98.21 | 14.32 | 210 | 68.7 | 1209.63 | 545.6 |
| 118817 | 2026-06-01 09:34 | 03 Lodi | 10805 | Airport Way Auto Auction | R041628 | OPEN |   | Lodi grace period at zero | 255 | 30.6 | 4.46 | 0 | 21.41 | 311.47 | 170 |
| 118822 | 2026-06-01 11:56 | 03 Lodi | 10158 | San Joaquin Underground Inc | R041617 | OPEN |   | Lodi grace period at zero | 229.5 | 27.54 | 4.02 | 125 | 19.27 | 405.33 | 202.5 |
| 118857 | 2026-06-04 12:35 | 03 Lodi | 11073 | Interstate 5 Traffic Control | R041674 | OPEN |   | Lodi grace period at zero | 1240 | 148.8 | 21.7 | 160 | 104.09 | 1674.59 | 620 |
| 118859 | 2026-06-04 14:15 | 03 Lodi | 10906 | City of Lodi Public Works | R041678 | OPEN | Yes | Lodi grace period at zero | 570.4 | 68.45 | 9.98 | 95 | 47.88 | 791.71 | 285.2 |
| 118915 | 2026-06-09 10:12 | 03 Lodi | 10681 | Roberts Island Reclamation | R041730 | OPEN |   | Lodi grace period at zero | 690 | 0 | 12.08 | 125 | 57.92 | 885 | 345 |
| 118933 | 2026-06-11 10:15 | 03 Lodi | 11128 | Cash account - walk-in | R041598 | PAID |   | Lodi grace period at zero | 470 | 56.4 | 8.23 | 0 | 39.45 | 574.08 | 410 |
| 118937 | 2026-06-11 16:24 | 03 Lodi | 10928 | Stockton Event Staging | R041540 | OPEN |   | Driver exchange not linked | 3695 | 443.4 | 35 | 0 | 307.73 | 4481.13 | 2390 |
| 118750 | 2026-05-26 11:11 | 04 Tracy | 10325 | Lathrop Distribution Partners | R041551 | OPEN | Yes | Driver exchange not linked | 1178 | 141.36 | 20.62 | 95 | 98.89 | 1533.87 | 945.25 |
| 118942 | 2026-06-12 13:39 | 04 Tracy | 10906 | City of Lodi Public Works | R041745 | OPEN |   | Driver exchange not linked | 1002.8 | 120.34 | 17.55 | 125 | 84.18 | 1349.87 | 947.6 |
| TOTAL |   |   |   | 32 invoices |   |   |   |   | 43064.1 | 3250.61 | 644.45 | 2120 | 3646.82 | 52726 | 31678 |

… (more columns in the original file)

**Sheet: Open contracts**

| Open contracts that will be billed incorrectly unless you act before closing them |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| 71 contracts were open on June 12, 2026, 6:00 p.m. 19 need action: 5 have a driver exchange to link (A), and 15 at Lodi need the grace period put back (B). R041787 is in both lists. The other 52 can be closed as normal. If a contract listed here has been closed since June 12, check its invoice and … |   |   |   |   |   |   |   |   |   |
| A. Link the driver exchange before closing |   |   |   |   |   |   |   |   |   |
| Open the contract, choose Lines, select the replacement line, press F7 (Link to Original), select the original line, save. Press F9: the replacement must show 0 days and 0.00. The last three columns are an example for the exchanged machine only, before waiver, fee and tax, if it came back at noon … |   |   |   |   |   |   |   |   |   |
| Contract | Branch | Account | Equipment | Link this line | To this original line | Original unit went out | Example: rental if NOT linked | Example: rental if linked | Example: overcharge |
| R041515 | 01 Stockton | 10681 Roberts Island Reclamation | Scissor lift 19 ft electric | Line 3 (SC19-103, out 05/22 08:50) | Line 2 (SC19-106) | 2026-05-20 13:36 | 715 | 620 | 95 |
| R041669 | 01 Stockton | 10431 Linden Orchard Supply | Telehandler 5500 lb | Line 2 (TH55-103, out 06/10 16:05) | Line 1 (TH55-105) | 2026-06-03 08:48 | 2610 | 2390 | 220 |
| R041720 | 01 Stockton | 10265 Altamont Site Work Inc | Telescopic boom 60 ft | Line 2 (BL60-101, out 06/11 08:23) | Line 1 (BL60-102) | 2026-06-06 08:23 | 2644.4 | 2270.4 | 374 |
| R041787 | 03 Lodi | 10992 Turner Road Tree Service | Scissor lift 26 ft electric | Line 2 (SC26-301, out 06/12 16:08) | Line 1 (SC26-302) | 2026-06-11 13:48 | 615 | 345 | 270 |
| R041599 | 04 Tracy | 10699 Vernalis Aggregate | Light tower 4-head | Line 3 (LT04-403, out 06/06 11:02) | Line 2 (LT04-402) | 2026-05-28 09:30 | 1260 | 725 | 535 |
| B. Set the Lodi grace period back to 60 minutes before closing any of these |   |   |   |   |   |   |   |   |   |
| One change at Lodi corrects all of these: Setup &gt; Branch &gt; 03 Lodi &gt; GRACE\_MIN = 60. It works only for contracts closed after it is saved. Until then, a machine returned in the window shown (on any day) is counted one day too many. Each machine still out has its own row. |   |   |   |   |   |   |   |   |   |
| Contract | Branch | Account | Equipment still out | Unit | Line type | Day count started | Extra day if returned from | to | Note |
| R041443 | 03 Lodi | 10265 Altamont Site Work Inc | Compact track loader 2100 lb | CT21-302 | Rental | 2026-05-14 09:17 | 09:18 | 10:17 |   |
| R041535 | 03 Lodi | 10180 Tri-Cities Framing Co | Trencher ride-on 48 in | TR48-302 | Rental | 2026-05-21 09:29 | 09:30 | 10:29 |   |
| R041591 | 03 Lodi | 10699 Vernalis Aggregate | Forklift warehouse 5000 lb | FL50-303 | Rental | 2026-05-28 07:38 | 07:39 | 08:38 |   |
| R041641 | 03 Lodi | 10244 Woodbridge Cellars Maintenance | Generator 25 kVA towable | GN25-302 | Rental | 2026-06-01 11:45 | 11:46 | 12:45 |   |
| R041727 | 03 Lodi | 10681 Roberts Island Reclamation | Rammer 150 lb | RM15-301 | Rental | 2026-06-08 07:55 | 07:56 | 08:55 |   |
| R041727 | 03 Lodi | 10681 Roberts Island Reclamation | Mini excavator 5T | EX50-301 | Added | 2026-06-09 09:34 | 09:35 | 10:34 | Extra equipment, not an exchange: do not link |
| R041740 | 03 Lodi | 10193 Port Stockton Marine Repair | Scissor lift 19 ft electric | SC19-304 | Rental | 2026-06-08 15:45 | 15:46 | 16:45 |   |
| R041750 | 03 Lodi | 10291 Central Valley Tilt-Up | Roller double drum 33 in | RO33-301 | Rental | 2026-06-09 12:12 | 12:13 | 13:12 |   |
| R041765 | 03 Lodi | 10826 Yosemite Avenue Glass | Water trailer 500 gal | WT50-301 | Rental | 2026-06-10 10:22 | 10:23 | 11:22 |   |
| R041765 | 03 Lodi | 10826 Yosemite Avenue Glass | Mini excavator 5T | EX50-303 | Added | 2026-06-11 07:43 | 07:44 | 08:43 | Extra equipment, not an exchange: do not link |
| R041772 | 03 Lodi | 10805 Airport Way Auto Auction | Skid steer wheeled 1750 lb | SS17-304 | Rental | 2026-06-11 07:19 | 07:20 | 08:19 |   |
| R041774 | 03 Lodi | 10380 Banta Road Excavation | Mini excavator 3.5T | EX35-301 | Rental | 2026-06-11 08:20 | 08:21 | 09:20 |   |
| R041778 | 03 Lodi | 10120 Brannan Slough Constructors | Articulating boom 34 ft | BL34-301 | Rental | 2026-06-11 09:15 | 09:16 | 10:15 |   |
| R041780 | 03 Lodi | 10158 San Joaquin Underground Inc | Roller double drum 33 in | RO33-302 | Rental | 2026-06-11 11:32 | 11:33 | 12:32 |   |
| R041787 | 03 Lodi | 10992 Turner Road Tree Service | Scissor lift 26 ft electric | SC26-301 | Exchange | 2026-06-11 13:48 | 13:49 | 14:48 | Also link the exchange (list A) |
| R041789 | 03 Lodi | 11093 Old River Dredging | Plate compactor 200 lb | PC20-302 | Rental | 2026-06-12 07:33 | 07:34 | 08:33 |   |
| R041789 | 03 Lodi | 11093 Old River Dredging | Scissor lift 26 ft electric | SC26-303 | Rental | 2026-06-12 07:33 | 07:34 | 08:33 |   |
| R041801 | 03 Lodi | 10244 Woodbridge Cellars Maintenance | Skid steer wheeled 1750 lb | SS17-301 | Rental | 2026-06-12 13:55 | 13:56 | 14:55 |   |

**Sheet: Line detail**

| How each correct rental was worked out - every equipment line on the 32 invoices |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Rows in bold changed. A linked replacement line shows 0 days and 0.00 because its days are counted on the original line. The line differences add up to the rental credit on "Invoices to credit". |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Invoice | Branch | Line | Type | Entered by | Belongs to line | Unit | Description | Out | In | Day rate | Week rate | 4-week rate | Days billed | Days correct | Rental billed |
| 118758 | 01 Stockton | 1 | Rental | Counter |   | BH14-101 | Backhoe loader 14 ft | 2026-05-12 11:15 | 2026-05-22 13:17 | 325 | 1180 | 2890 | 11 | 15 | 2360 |
| 118758 | 01 Stockton | 2 | Exchange | Driver App | 1 | BH14-102 | Backhoe loader 14 ft | 2026-05-22 13:17 | 2026-05-26 13:56 | 325 | 1180 | 2890 | 4 | 0 | 1180 |
| 118910 | 01 Stockton | 1 | Rental | Counter |   | LT04-102 | Light tower 4-head | 2026-06-05 13:56 | 2026-06-06 09:16 | 110 | 315 | 725 | 1 | 4 | 110 |
| 118910 | 01 Stockton | 2 | Exchange | Driver App | 1 | LT04-103 | Light tower 4-head | 2026-06-06 09:16 | 2026-06-08 16:44 | 110 | 315 | 725 | 3 | 0 | 315 |
| 118938 | 01 Stockton | 1 | Rental | Counter |   | CT21-106 | Compact track loader 2100 lb | 2026-06-09 07:30 | 2026-06-12 07:13 | 345 | 1240 | 3060 | 3 | 3 | 1035 |
| 118938 | 01 Stockton | 2 | Rental | Counter |   | WT50-102 | Water trailer 500 gal | 2026-06-09 07:30 | 2026-06-10 09:06 | 95 | 320 | 780 | 2 | 3 | 190 |
| 118938 | 01 Stockton | 3 | Exchange | Driver App | 2 | WT50-103 | Water trailer 500 gal | 2026-06-10 09:06 | 2026-06-12 07:13 | 95 | 320 | 780 | 2 | 0 | 190 |
| 118675 | 02 Manteca | 1 | Rental | Counter |   | BH14-202 | Backhoe loader 14 ft | 2026-05-13 07:34 | 2026-05-14 13:42 | 325 | 1180 | 2890 | 2 | 5 | 650 |
| 118675 | 02 Manteca | 2 | Exchange | Driver App | 1 | BH14-201 | Backhoe loader 14 ft | 2026-05-14 13:42 | 2026-05-18 08:17 | 325 | 1180 | 2890 | 4 | 0 | 1180 |
| 118675 | 02 Manteca | 3 | Rental | Counter |   | EX35-201 | Mini excavator 3.5T | 2026-05-13 07:34 | 2026-05-18 08:17 | 295 | 1065 | 2590 | 5 | 5 | 1065 |
| 118791 | 02 Manteca | 1 | Rental | Counter |   | LT04-201 | Light tower 4-head | 2026-05-21 09:06 | 2026-05-27 13:15 | 110 | 315 | 725 | 7 | 8 | 315 |
| 118791 | 02 Manteca | 2 | Exchange | Driver App | 1 | LT04-203 | Light tower 4-head | 2026-05-27 13:15 | 2026-05-29 08:16 | 110 | 315 | 725 | 2 | 0 | 220 |
| 118791 | 02 Manteca | 3 | Rental | Counter |   | AC18-203 | Air compressor 185 cfm | 2026-05-21 09:06 | 2026-05-29 08:16 | 130 | 390 | 935 | 8 | 8 | 520 |
| 118820 | 02 Manteca | 1 | Rental | Counter |   | SC32-201 | Scissor lift 32 ft RT | 2026-05-22 07:24 | 2026-06-01 10:15 | 215 | 620 | 1480 | 11 | 11 | 1240 |
| 118820 | 02 Manteca | 2 | Added | Counter |   | AC18-201 | Air compressor 185 cfm | 2026-05-23 10:55 | 2026-05-26 14:56 | 130 | 390 | 935 | 4 | 9 | 390 |
| 118820 | 02 Manteca | 3 | Exchange | Driver App | 2 | AC18-202 | Air compressor 185 cfm | 2026-05-26 14:56 | 2026-05-28 09:47 | 130 | 390 | 935 | 2 | 0 | 260 |
| 118820 | 02 Manteca | 4 | Exchange | Driver App | 2 | AC18-204 | Air compressor 185 cfm | 2026-05-28 09:47 | 2026-06-01 10:15 | 130 | 390 | 935 | 4 | 0 | 390 |
| 118855 | 02 Manteca | 1 | Rental | Counter |   | GN25-202 | Generator 25 kVA towable | 2026-05-28 12:52 | 2026-05-29 09:19 | 165 | 490 | 1190 | 1 | 7 | 165 |
| 118855 | 02 Manteca | 2 | Exchange | Driver App | 1 | GN70-202 | Generator 70 kVA towable | 2026-05-29 09:19 | 2026-06-04 10:39 | 275 | 825 | 1980 | 7 | 0 | 825 |
| 118617 | 03 Lodi | 1 | Rental | Counter |   | WT50-301 | Water trailer 500 gal | 2026-05-09 10:17 | 2026-05-12 10:49 | 87.4 | 294.4 | 717.6 | 4 | 3 | 294.4 |
| 118642 | 03 Lodi | 1 | Rental | Counter |   | EX80-301 | Excavator 8T | 2026-05-07 08:18 | 2026-05-14 09:15 | 436.5 | 1615.5 | 4032 | 8 | 7 | 2052 |
| 118646 | 03 Lodi | 1 | Rental | Counter |   | RO33-302 | Roller double drum 33 in | 2026-05-12 10:28 | 2026-05-14 10:54 | 235 | 815 | 1980 | 3 | 2 | 705 |
| 118660 | 03 Lodi | 1 | Rental | Counter |   | AC18-302 | Air compressor 185 cfm | 2026-05-13 09:18 | 2026-05-15 09:40 | 130 | 390 | 935 | 3 | 2 | 390 |
| 118660 | 03 Lodi | 2 | Rental | Counter |   | CS14-301 | Cut-off saw 14 in | 2026-05-13 09:18 | 2026-05-15 09:40 | 70 | 240 | 590 | 3 | 2 | 210 |
| 118660 | 03 Lodi | 3 | Rental | Counter |   | GN25-301 | Generator 25 kVA towable | 2026-05-13 09:18 | 2026-05-15 09:40 | 165 | 490 | 1190 | 3 | 2 | 490 |
| 118663 | 03 Lodi | 1 | Rental | Counter |   | CT21-303 | Compact track loader 2100 lb | 2026-05-13 12:16 | 2026-05-15 12:31 | 345 | 1240 | 3060 | 3 | 2 | 1035 |
| 118663 | 03 Lodi | 2 | Rental | Counter |   | SC26-302 | Scissor lift 26 ft electric | 2026-05-13 12:16 | 2026-05-15 12:31 | 135 | 345 | 745 | 3 | 2 | 345 |
| 118668 | 03 Lodi | 1 | Rental | Counter |   | PC20-303 | Plate compactor 200 lb | 2026-05-15 10:56 | 2026-05-16 11:10 | 85 | 290 | 710 | 2 | 1 | 170 |
| 118668 | 03 Lodi | 2 | Rental | Counter |   | EX35-301 | Mini excavator 3.5T | 2026-05-15 10:56 | 2026-05-16 11:10 | 295 | 1065 | 2590 | 2 | 1 | 590 |
| 118697 | 03 Lodi | 1 | Rental | Counter |   | RM15-301 | Rammer 150 lb | 2026-05-19 07:40 | 2026-05-20 08:19 | 70.4 | 242 | 594 | 2 | 1 | 140.8 |
| 118698 | 03 Lodi | 1 | Rental | Counter |   | LT04-301 | Light tower 4-head | 2026-05-15 10:14 | 2026-05-20 08:58 | 110 | 315 | 725 | 5 | 5 | 315 |
| 118698 | 03 Lodi | 2 | Rental | Counter |   | BL34-301 | Articulating boom 34 ft | 2026-05-15 10:14 | 2026-05-18 07:48 | 265 | 795 | 1890 | 3 | 5 | 795 |
| 118698 | 03 Lodi | 3 | Exchange | Driver App | 2 | BL34-302 | Articulating boom 34 ft | 2026-05-18 07:48 | 2026-05-20 08:58 | 265 | 795 | 1890 | 3 | 0 | 795 |
| 118716 | 03 Lodi | 1 | Rental | Counter |   | EX80-301 | Excavator 8T | 2026-05-18 10:33 | 2026-05-19 12:03 | 485 | 1795 | 4480 | 2 | 4 | 970 |
| 118716 | 03 Lodi | 2 | Exchange | Driver App | 1 | EX80-302 | Excavator 8T | 2026-05-19 12:03 | 2026-05-22 10:49 | 485 | 1795 | 4480 | 3 | 0 | 1455 |
| 118716 | 03 Lodi | 3 | Added | Counter |   | SC19-304 | Scissor lift 19 ft electric | 2026-05-19 10:41 | 2026-05-22 10:49 | 95 | 245 | 525 | 4 | 3 | 245 |
| 118722 | 03 Lodi | 1 | Rental | Counter |   | EX50-302 | Mini excavator 5T | 2026-05-21 08:43 | 2026-05-23 09:05 | 355 | 1290 | 3150 | 3 | 2 | 1065 |
| 118730 | 03 Lodi | 1 | Rental | Counter |   | SC19-301 | Scissor lift 19 ft electric | 2026-05-16 08:26 | 2026-05-18 12:57 | 95 | 245 | 525 | 3 | 8 | 245 |
| 118730 | 03 Lodi | 2 | Exchange | Driver App | 1 | SC19-303 | Scissor lift 19 ft electric | 2026-05-18 12:57 | 2026-05-23 11:18 | 95 | 245 | 525 | 5 | 0 | 245 |
| 118730 | 03 Lodi | 3 | Added | Driver App |   | FL50-303 | Forklift warehouse 5000 lb | 2026-05-18 09:22 | 2026-05-23 11:18 | 165 | 495 | 1180 | 6 | 6 | 495 |
| 118753 | 03 Lodi | 1 | Rental | Counter |   | SC19-305 | Scissor lift 19 ft electric | 2026-05-20 11:24 | 2026-05-26 11:29 | 83.6 | 215.6 | 462 | 7 | 6 | 215.6 |
| 118753 | 03 Lodi | 2 | Rental | Counter |   | GN70-301 | Generator 70 kVA towable | 2026-05-20 11:24 | 2026-05-21 15:04 | 242 | 726 | 1742.4 | 2 | 6 | 484 |
| 118753 | 03 Lodi | 3 | Exchange | Driver App | 2 | GN70-302 | Generator 70 kVA towable | 2026-05-21 15:04 | 2026-05-26 11:29 | 242 | 726 | 1742.4 | 5 | 0 | 726 |
| 118753 | 03 Lodi | 4 | Rental | Counter |   | SS17-304 | Skid steer wheeled 1750 lb | 2026-05-20 11:24 | 2026-05-26 11:29 | 233.2 | 827.2 | 2015.2 | 7 | 6 | 827.2 |
| 118767 | 03 Lodi | 1 | Rental | Counter |   | BH14-301 | Backhoe loader 14 ft | 2026-05-19 09:53 | 2026-05-27 10:26 | 325 | 1180 | 2890 | 9 | 8 | 1830 |
| 118767 | 03 Lodi | 2 | Rental | Counter |   | RM15-302 | Rammer 150 lb | 2026-05-19 09:53 | 2026-05-27 10:26 | 80 | 275 | 675 | 9 | 8 | 435 |
| 118767 | 03 Lodi | 3 | Rental | Counter |   | CS14-301 | Cut-off saw 14 in | 2026-05-19 09:53 | 2026-05-26 10:11 | 70 | 240 | 590 | 8 | 7 | 310 |
| 118769 | 03 Lodi | 1 | Rental | Counter |   | EX80-303 | Excavator 8T | 2026-05-20 11:51 | 2026-05-26 13:27 | 485 | 1795 | 4480 | 7 | 7 | 1795 |
| 118769 | 03 Lodi | 2 | Exchange | Driver App | 1 | EX80-302 | Excavator 8T | 2026-05-26 13:27 | 2026-05-27 11:29 | 485 | 1795 | 4480 | 1 | 0 | 485 |
| 118779 | 03 Lodi | 1 | Rental | Counter |   | RM15-301 | Rammer 150 lb | 2026-05-27 08:14 | 2026-05-28 08:18 | 80 | 275 | 675 | 2 | 1 | 160 |
| 118795 | 03 Lodi | 1 | Rental | Counter |   | TH55-304 | Telehandler 5500 lb | 2026-05-27 10:09 | 2026-05-29 10:50 | 272.8 | 875.6 | 2103.2 | 3 | 2 | 818.4 |
| 118817 | 03 Lodi | 1 | Rental | Counter |   | PC20-303 | Plate compactor 200 lb | 2026-05-30 09:03 | 2026-06-01 09:13 | 85 | 290 | 710 | 3 | 2 | 255 |
| 118822 | 03 Lodi | 1 | Rental | Counter |   | WP03-301 | Trash pump 3 in | 2026-05-29 10:46 | 2026-06-01 11:37 | 67.5 | 229.5 | 558 | 4 | 3 | 229.5 |
| 118857 | 03 Lodi | 1 | Rental | Counter |   | EX50-302 | Mini excavator 5T | 2026-06-03 10:51 | 2026-06-04 11:47 | 355 | 1290 | 3150 | 2 | 1 | 710 |
| 118857 | 03 Lodi | 2 | Rental | Counter |   | BL34-303 | Articulating boom 34 ft | 2026-06-03 10:51 | 2026-06-04 11:47 | 265 | 795 | 1890 | 2 | 1 | 530 |
| 118859 | 03 Lodi | 1 | Rental | Counter |   | TH55-302 | Telehandler 5500 lb | 2026-06-03 12:53 | 2026-06-04 13:51 | 285.2 | 915.4 | 2198.8 | 2 | 1 | 570.4 |
| 118915 | 03 Lodi | 1 | Rental | Counter |   | LT04-301 | Light tower 4-head | 2026-06-08 09:41 | 2026-06-09 10:05 | 110 | 315 | 725 | 2 | 1 | 220 |

… (11 more rows and more columns in the original file)

**Sheet: Checked - no credit**

| Checked and right in total - do not credit |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Two of the seven disputed invoices are right. On the other 11, one of the two problems is present and the printed days may look wrong, but the charge was already at the week or 4-week rate, or comes to the same amount either way, or was corrected by hand. |   |   |   |   |   |   |   |
| Invoice | Branch | Acct no. | Account | Disputed | Total billed | Problem present | What we found |
| 118729 | 01 Stockton | 10120 | Brannan Slough Constructors | Yes | 981.53 | None | Right. The 15% price agreement PA-0118 ended April 30, 2026. This contract opened May 21, so the rate book applies: 295.00 a day (250.75 under the old agreement). |
| 118741 | 04 Tracy | 10754 | Grant Line Masonry | Yes | 1273.16 | None | Right. Five rental days. At the day rate that is 5 x 265.00 = 1,325.00, so Counter charged the lower week rate, 940.00. |
| 118640 | 01 Stockton | 10599 | Bear Creek Irrigation |   | 4878.15 | Driver exchange not linked | Telehandler 5500 lb: driver exchange (TH55-102 to TH55-105 on 05/13) billed as a separate rental. Billed 7 days + 1 day, 1,305.00. Correct: one rental of 8 days, 1,305.00. Same amount. |
| 118848 | 02 Manteca | 10651 | Collegeville Asphalt |   | 2436.14 | Driver exchange not linked | Telehandler 5500 lb: driver exchange (TH55-202 to TH55-203 on 06/02) billed as a separate rental. Billed 2 days + 1 day, 930.00. Correct: one rental of 3 days, 930.00. Same amount. |
| 118737 | 03 Lodi | 10754 | Grant Line Masonry |   | 3812.54 | Lodi grace period at zero | Returned 10 min past 25 days, inside the hour of grace. Billed 26 days instead of 25: Compact track loader 2100 lb 3,060.00. The charge is the same for either count of days. |
| 118761 | 03 Lodi | 10345 | Ripon Almond Hullers Co-op |   | 1425.84 | Lodi grace period at zero | Returned 59 min past 6 days, inside the hour of grace. Billed 7 days instead of 6: Mini excavator 3.5T 1,065.00. The charge is the same for either count of days. |
| 118794 | 03 Lodi | 10532 | Hammer Lane Mechanical |   | 545.21 | Lodi grace period at zero | Returned 21 min past 17 days, inside the hour of grace. Billed 18 days instead of 17: Breaker 60 lb with hose 495.00. The charge is the same for either count of days. |
| 118823 | 03 Lodi | 11128 | Cash account - walk-in |   | 3036.86 | Lodi grace period at zero | Returned 22 min past 20 days, inside the hour of grace. Billed 21 days instead of 20: Telehandler 5500 lb 2,390.00. The charge is the same for either count of days. |
| 118833 | 03 Lodi | 10452 | Lockeford Electric |   | 4643.46 | Lodi grace period at zero | Returned 40 min past 4 days, inside the hour of grace. Billed 5 days instead of 4: Roller double drum 47 in 1,040.00; Telehandler 5500 lb 995.00; Excavator 8T 1,795.00. The charge is the same for either count of days. |
| 118896 | 03 Lodi | 10291 | Central Valley Tilt-Up |   | 668.8 | Lodi grace period at zero | Returned 53 min past 10 days, inside the hour of grace. Billed 11 days instead of 10: Scissor lift 26 ft electric 607.20. The charge is the same for either count of days. |
| 118931 | 03 Lodi | 10265 | Altamont Site Work Inc |   | 2746.88 | Lodi grace period at zero | Returned 14 min past 13 days, inside the hour of grace. Billed 14 days instead of 13: Cut-off saw 14 in 422.40. The charge is the same for either count of days. |
| 118655 | 04 Tracy | 10852 | Louise Avenue Painting |   | 4227.34 | Driver exchange not linked | Mini excavator 3.5T: driver exchange (EX35-403 to EX35-401 on 05/06) billed as a separate rental. Billed 1 day + 7 days, 1,360.00. Correct: one rental of 8 days, 1,360.00. Same amount. |
| 118880 | 04 Tracy | 10651 | Collegeville Asphalt |   | 3510.34 | Driver exchange not linked | Compact track loader: driver exchange on 05/26 was not linked, but the branch overrode the two lines by hand before closing. 3,060.00 is the right charge for one rental of 28 days. |
| Brannan Slough Constructors: 12 invoices are on contracts opened since the agreement ended, all at rate book prices: 118526, 118568, 118594, 118707, 118729, 118752, 118758, 118763, 118807, 118813, 118891, 118938. That is right as the agreement stands. If you choose to renew the 15% back to May 1, … |   |   |   |   |   |   |   |
