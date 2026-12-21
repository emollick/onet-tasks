# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Memo\_to\_M\_Fisher\_RM-160\_QS-12\_RevJ.docx

[Open the file](output/Memo_to_M_Fisher_RM-160_QS-12_RevJ.docx) · Word document, 40 KB

**GLOBEVILLE FAN WORKS \| MEMO**

**To:** Monique Fisher, VP Operations **From:** Terrence Jimenez, Industrial Engineering **Date:** April 22, 2026

**Re:** RM-160: Tri-Basin Exhibit C, ten-year warranty, speed tap, and QS-12 Rev J

- **Exhibit C:** do not sign it as written. We miss C-2, C-3 and C-4 today. With the wording below we can sign for fans shipped from July 1, as long as the Rev J limits are in the stations by then.

- **Ten-year warranty:** no. **Speed tap up 1.5%:** no. Try it 1% down instead.

- **QS-12 Rev J** is ready to sign. Please also approve one change this week: vibration limit to 0.10 in/s (see "Two problems").

**What we had wrong: power in Denver air**

Our air is thin, so a fan here makes less pressure and draws less power than at the sea-level condition on the data sheet. QS-12 allowed for that on pressure (2.45 in. here is 3.00 on the data sheet) but never on power. **The fan that reads 74 W on our station draws 86 W at data sheet conditions, against a limit of 90.** Lakeshore measured 12 of our fans in December: they averaged 86.0 W, and our corrected readings on the same fans averaged 86.2. In the last 12 months 148 of 6,729 fans shipped with a corrected reading over 90 W. Sanjay is right that we ship nothing outside our own limits. The power limit was the wrong one.

**Exhibit C, clause by clause**

[TABLE]

C-5 is fine. C-6 charges \$210 a unit; signed as written it would cost about \$37,000 for each year of Tri-Basin shipments, plus the right to move their orders. Both C-2 and C-4 depend on Rev J being in force, so the commitments start with July shipments. For the call: we checked ourselves against the data sheet at sea-level conditions, found our power limit was not corrected for altitude, and are fixing it by July. Then offer the wording and the five-year data.

**Sanjay: ten-year warranty. No.**

A mean life of 15 years does not leave five years in hand. It means about half the bearings are dead by year 15, and many go sooner. Albert's own numbers put **about 18% of bearings failed by year ten** (8% to 45%, given the 30% he allows on the life figure). Add capacitors and wiring and it is about 1 fan in 5, against fewer than 1 in 25 at five years. At \$168 a claim the extra five years cost about \$190,000 for every year of shipments (range \$100,000 to \$440,000). We have no field data past five years because we turn those claims away unlogged. Rev J starts logging them. Stay at five years, and please stop quoting the 15.

**Miguel: speed tap up 1.5%. No.**

The room on watts is not there. Up 1.5% takes average power from 86 to 89 W and puts **about 3 fans in 10 over the 90 W label**. Pressure is the side with room: it averages 3.27 against 3.00. Going 1% **down** should give 3.20 in. and 84 W, balance the two, and cut power rejects from 6.6% to under 1%. Customers would give up about 2% of suction and still be above the rating. That is calculated, so Rev J asks for a 100-fan trial by July 31. On capacity, Rev J sends back three to four more fans a day: 21 minutes on the balancer (of 120 open) and 47 on test (of 90). It fits on average, but on 1 or 2 days in 10 a few fans will wait until the tap comes down.

**Two problems you should know about before the call**

**Vibration is killing bearings.** Of fans shipped over 0.10 in/s, 25% had a bearing failure within three years. At 0.10 or less it was 0.5%. Our limit is 0.20. The share over 0.10 tripled, from 2% to 6.6%, when the second wheel mold started in August 2022 (timing fits; not yet proven). Rebalancing takes 12 minutes, and it works: none of the 28 fans we have rebalanced has had a bearing failure, where about 11 would be expected. We ship about 1.7 of these a day and about half will fail under warranty, so I would not wait for July 1.

**The Haiming capacitor.** 5,286 fans built March 2023 to January 2024 fail on capacitors about 25 times as often as the rest. About 2,000 went to Tri-Basin, who have already sent back 164. Raise it before Melissa does. I expect about 560 more capacitor claims and 720 more high-vibration bearing claims on fans already sold, about \$214,000 together. A stopped fan also leaves a house without radon control, so this is more than a cost question.

**Also:** the 90 W is on our UL label, so Delia should check what the UL file allows before Thursday. First-pass yield will drop from 99% to about 87% in July; the test is stricter, the fans are the same. Product failures will rise to about 630 in FY27 (436 in FY25) from fans already out there.

**What I need from you**

1.  Sign QS-12 Rev J.

2.  Tell Miguel to load the 0.10 vibration limit now, ahead of the rest.

3.  Ask Delia and Albert for a plan by May 15 on what we tell owners of Haiming fans, and what we do for them.

4.  Have counsel read the Exhibit C wording before it goes out. It is due back May 1.

**What I assumed.** A fan rebalanced below 0.10 lasts like one that started there. The 31 returns still waiting for teardown count as product failures. \$168 a claim is Sanjay's figure; I have not checked it. Figures for claims still to come stretch today's trends to five years, so treat them as good to about 20%. Miguel's 12 and 25 minute rework times hold. Parts used in motor and wheel swaps are not costed. The workbook shows how each number was reached.

## QS-12\_RevJ\_analysis\_RM-160.xlsx

[Open the file](output/QS-12_RevJ_analysis_RM-160.xlsx) · Excel workbook, 203 KB

**Sheet: README**

| QS-12 Rev J: analysis for the RM-160 |   |
|---|---|
| What this is | Workings behind QS-12 Rev J and the memo of 22 April 2026. Data through 31 March 2026. Start at Summary; each line names its sheet. |
| Colors | Blue type = input or a count taken from a source file. Black = formula. Yellow = a number quoted in QS-12 or the memo. |
| Sheets | Inputs: constants and settings. Monthly: one row per month from the log. Density: air correction and lab check. Gage: repeatability. Capability: Ppk and share out. GuardBand: station limits. Tap: speed tap. Vibration: bearing life. LifeTables and Survival: 60-month figures. Causes: returns by build … |
| HOW TO RERUN |   |
| 1. Add to the EOL log | Open the csv in Excel (columns A to N as exported: F barometer, G air temp, H SP, I W, J vibration). Add, from row 2 down: |
| O density | =1.325\*F2/(G2+459.67) |
| P SP std | =H2\*0.075/O2 |
| Q W std | =19.4+(I2-19.4)\*0.075/O2 |
| R month | =LEFT(A2,5)   (serial month; everything ships in the month it is built) |
| 2. Monthly sheet | First attempts only (column E = 1). AVERAGEIFS for means; a pivot table gives count and standard deviation by month; COUNTIFS for the counts over or under a limit. Add one row per new month and extend the ranges in Capability. CS columns = sum of (x − month mean)(y − month mean); needed only to … |
| 3. Returns | One row per serial. Drop "Returned to customer, no credit" rows. Match each serial to the vibration on its PASS row in the log (attempt that passed, not attempt 1). |
| 4. Age | Returned: received date − shipped date. Not returned: cut-off date − ship date, capped at 60 months. The order system holds no ship date for unreturned fans, so test date + 3 days is used (average lag on returns is 2.8 days), not past month end. Months = days ÷ 30.4375. |
| 5. LifeTables | For each month j: At start = fans with age over j−1. Returned = returned with age in (j−1, j\]. Left = not returned with age in that interval. |
| 6. Fits | TenYear block B: Weibull maximum likelihood on age in years, other causes treated as removed. Any statistics package will do it. Same method as the Weibull fit in ALT-24. |
| 7. Then | Check Summary, then the decision notes on GuardBand, Vibration and Survival still hold before copying numbers into the next revision. |
| ASSUMPTIONS |   |
| Air | Dry air. Shop barometer reads absolute pressure (WI-41 1.3). WI-41 does not list the barometer or thermometer for calibration; Rev J needs both to be right. 0.1 inHg is worth 0.3 W. |
| Fan laws | Used for the tap only, not for the air correction, which comes from our own log and is checked by Lakeshore. |
| TBD returns | 31 fans waiting for teardown are counted as product failures. |
| Missing records | Installers may throw a dead fan away without claiming. Real failure rates can be higher than returns show, not lower. |
| Warranty cost | \$168 per claim is from Sanjay's email. Not checked with accounting. |
| PS-160 | Figure 1 shows pressure reaching zero at 120 CFM, but the table says 130 CFM nominal free air. If the figure is right the average fan sits on the 120 CFM limit. No production airflow or sound data were in the folder. Delia to resolve. |
| Data checks done | 37,061 serials in the log match 37,061 shipped. No duplicate tests. Every returned serial is in the log. FY25 figures in Rev H (99.0%, 1.06, 3.08, 436 of 6,471) reproduce. |

**Sheet: Summary**

| Every number in QS-12 Rev J and the memo, and where it comes from |   |   |   |
|---|---|---|---|
| Live links. If an input changes, this sheet changes; the Word files do not. |   |   |   |
| Number | Value | Sheet | Used for |
| Fans tested on first attempt, Jan 2020 to Mar 2026 | 37061 | Density | Base |
| W that does not scale with density | 19.3669 | Density | Station formula |
| Our stations minus Lakeshore, power, W | 0.1589 | Density | Proof of formula |
| Our stations minus Lakeshore, pressure, in. | 0.0079 | Density | Proof of formula |
| Average input power at standard air, W | 86.0158 | Capability | Memo, C-2 |
| Average static pressure at standard air, in. | 3.2658 | Capability | Memo |
| Fans shipped with a reading over 90 W, last 12 months | 148 | Capability | Memo, C-2 |
| Fans shipped, last 12 months | 6729 | Inputs | Memo |
| of which Tri-Basin | 2642 | Inputs | Memo |
| True share over 90 W, per million | 17981.7 | Capability | Memo, C-2; Table 2 |
| Ppk pressure, last 12 months | 1.1855 | Capability | C-3; Table 2 |
| Ppk power, last 12 months | 0.6702 | Capability | C-3; Table 2 |
| Ppk power, lowest quarter since 2020 | 0.6381 | Capability | C-3 floor of 0.60 |
| Ppk pressure, FY26 to date | 1.1848 | Capability | Table 2 |
| Ppk power, FY26 to date | 0.6697 | Capability | Table 2 |
| First-pass yield, FY26 to date, limits in use | 0.9907 | Capability | Table 2 |
| First-pass yield, FY26 to date, on Rev J limits | 0.8662 | Capability | Table 2 |
| First-pass yield, last 12 months, on Rev J limits | 0.8663 | Capability | Memo |
| Shipped outside data sheet with Rev J limits, per million | 176.432 | GuardBand | C-2; Table 2 |
| Same, stations off in the wrong direction | 1040.22 | GuardBand | C-2 risk |
| Share over 90 W if tap goes up 1.5% | 0.3101 | Tap | Speed tap |
| W average if tap goes up 1.5% | 89.0587 | Tap | Speed tap |
| Lower Ppk if tap goes down 1% | 0.8956 | Tap | Speed tap; Table 2 |
| Bearing failures by 36 months, 0.10 or less | 0.005 | Vibration | Vibration limit |
| Bearing failures by 36 months, over 0.10 | 0.2549 | Vibration | Vibration limit |
| Bearing failures by 60 months, 0.10 or less | 0.026 | Vibration | Vibration limit |
| Bearing failures by 60 months, over 0.10 | 0.4745 | Vibration | Vibration limit |
| Share shipped over 0.10, last 12 months | 0.066 | Capacity | Vibration limit |
| Surviving 60 months, every return, straight count | 0.9236 | Survival | C-4 |
| Tri-Basin, same | 0.9158 | Survival | C-4 |
| Surviving 60 months, every return, Rev J build | 0.9363 | Survival | C-4 fallback |
| 90% lower bound | 0.9335 | Survival | C-4 fallback |
| Free of product failure at 60 months, Rev J build | 0.9614 | Survival | C-4; Table 3 |
| 90% lower bound | 0.959 | Survival | C-4; Table 3 |
| Tri-Basin, same | 0.9608 | Survival | C-4 |
| 90% lower bound | 0.9568 | Survival | C-4 |
| Product failures by 12 months, Rev J build | 0.002 | Survival | Table 3 |
| Product failures by 24 months, Rev J build | 0.0062 | Survival | Table 3 |
| Haiming capacitor failures by 24 months | 0.0486 | Causes | Haiming |
| times the Norcap rate | 24.5145 | Causes | Haiming |
| More Haiming capacitor claims expected | 558.846 | Forecast | Haiming |
| More high-vibration bearing claims expected | 717.062 | Forecast | Vibration |
| Cost of both | 214352 | Forecast | Memo |
| Product failures expected in FY27, fans already shipped | 627.855 | Forecast | Table 3 note |
| as a Rev H warranty rate | 0.0933 | Forecast | Table 3 note |
| Rev H warranty rate, FY26 to 31 Mar | 0.081 | Causes | Memo |
| Bearings failed by 10 years, best estimate | 0.1815 | TenYear | Ten-year warranty |
| low and high | 8% to 45% | TenYear | Ten-year warranty |
| All product failures by 10 years | 0.205 | TenYear | Ten-year warranty |
| Extra cost per year of shipments | 191684 | TenYear | Ten-year warranty |
| low | 99993.5 | TenYear | Ten-year warranty |
| high | 440533 | TenYear | Ten-year warranty |
| Balancer minutes per day | 20.7451 | Capacity | Can Miguel take it |
| Test minutes per day, SP and W | 46.6949 | Capacity | Can Miguel take it |
| Chargeback if signed as written, per year, built as today | 37070.9 | Exposure | C-6 |

**Sheet: Inputs**

| Inputs and settings |   |   |   |
|---|---|---|---|
| Blue = typed in or read from a source file. Change these and the rest of the workbook follows. |   |   |   |
| Item | Value | Unit | Source or reason |
| Density constant (dry air) | 1.325 | lb·°R/(ft³·inHg) | Dry-air gas law: density = 1.325 × barometer (inHg) ÷ (air temp °F + 459.67). Humidity ignored; it lowers density by well under 1% in Denver, and corrected averages show no summer-winter drift. |
| Standard air density | 0.075 | lb/ft³ | PS-160 section 2, AMCA 210 |
| Part of input power that does not change with air density | 19.4 | W | Intercept of input power on air density, all 37,061 first-attempt tests. See Density. |
| Data sheet limit, static pressure | 3 | in. w.c. min | PS-160 section 2 |
| Data sheet limit, input power | 90 | W max | PS-160 section 2; also the UL rating label |
| Rev J release limit, static pressure | 3.02 | in. w.c. min, standard air | Set on GuardBand |
| Rev J release limit, input power | 89 | W max, standard air | Set on GuardBand |
| Rev J release limit, vibration | 0.1 | in/s peak | Set on Vibration |
| Cost of one warranty claim | 168 |   | S. Esposito email, 15 Apr 2026: fan and freight. Not checked against accounting. |
| Tri-Basin chargeback per unit | 210 |   | Exhibit C, C-6 |
| Fans tested per day, two stations | 26.2 |   | 6,729 fans over 257 test days, Apr 2025 to Mar 2026. M. Yazzie says about 26. |
| Rework time, vibration | 12 | min | WI-41 section 3 |
| Rework time, SP or W | 25 | min | WI-41 section 3 |
| Open time, balancer | 120 | min/day | M. Yazzie email, 16 Apr 2026 |
| Open time, test stations | 90 | min/day | M. Yazzie email, 16 Apr 2026 |
| z for 90% one-sided confidence | 1.2816 |   | Exhibit C, C-4 |
| RM-160 shipped, Apr 2025 to Mar 2026 | 6729 | units | Shipments sheet |
| of which Tri-Basin | 2642 | units | Shipments sheet |

**Sheet: Density**

| Correcting Denver readings to data sheet conditions |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| The data sheet is at standard air (0.075 lb/ft³). Denver shop air averages 0.0614. A fan in thin air makes less pressure and uses less power, so as-read numbers cannot be compared with 3.00 in. and 90 W. |   |   |   |   |   |   |   |   |   |   |
| A. How pressure and power move with air density in our own log (least squares, per fan) |   |   |   |   |   |   |   |   |   |   |
|   | Static pressure | Input power |   |   |   |   |   |   |   |   |
| Fans | 37061 | 37061 |   |   |   |   |   |   |   |   |
| Mean density | 0.0614 | 0.0614 |   |   |   |   |   |   |   |   |
| Mean reading, as read | 2.6746 | 73.9464 |   |   |   |   |   |   |   |   |
| Sum of squares, density | 0.0241 | 0.0241 |   |   |   |   |   |   |   |   |
| Sum of products | 1.0423 | 21.4495 |   |   |   |   |   |   |   |   |
| Sum of squares, reading | 184.396 | 118683 |   |   |   |   |   |   |   |   |
| Slope per lb/ft³ | 43.1924 | 888.832 |   |   |   |   |   |   |   |   |
| Intercept (reading at zero density) | 0.0223 | 19.3669 |   |   |   |   |   |   |   |   |
| Standard error of intercept | 0.0242 | 0.6481 |   |   |   |   |   |   |   |   |
| Reading predicted at 0.075 lb/ft³ | 3.2617 | 86.0293 |   |   |   |   |   |   |   |   |
| Pressure: intercept is zero within error, so pressure scales straight with density. SP std = SP read × 0.075 ÷ density. |   |   |   |   |   |   |   |   |   |   |
| Power: about 19.4 W does not depend on air (motor losses). Only the rest scales. W std = 19.4 + (W read − 19.4) × 0.075 ÷ density. |   |   |   |   |   |   |   |   |   |   |
| Scaling all of the power by density, the obvious shortcut, gives 90.3 W average and is wrong by about 4 W. Block B shows it. |   |   |   |   |   |   |   |   |   |   |
| B. Independent check: 12 fans tested by Lakeshore (report 25-1187) against our own EOL readings on the same fans |   |   |   |   |   |   |   |   |   |   |
| Serial | Barometer, inHg | Air temp, °F | SP as read | W as read | Density | SP std air (ours) | SP Lakeshore | W std air (ours) | W Lakeshore | W, all scaled (wrong) |
| R2511-0053 | 24.84 | 72 | 2.71 | 74.7 | 0.0619 | 3.2833 | 3.25 | 86.3979 | 85.9 | 90.5017 |
| R2511-0054 | 24.82 | 73 | 2.62 | 71.8 | 0.0617 | 3.1828 | 3.21 | 83.0551 | 83.5 | 87.2221 |
| R2511-0133 | 24.93 | 68 | 2.69 | 76.9 | 0.0626 | 3.2228 | 3.22 | 88.2896 | 88.4 | 92.1323 |
| R2511-0139 | 24.94 | 68 | 2.83 | 78 | 0.0626 | 3.3892 | 3.38 | 89.5793 | 89.5 | 93.4127 |
| R2511-0169 | 24.78 | 67 | 2.71 | 74.5 | 0.0623 | 3.2603 | 3.25 | 85.6879 | 85.7 | 89.627 |
| R2511-0192 | 24.81 | 69 | 2.59 | 72.8 | 0.0622 | 3.1239 | 3.13 | 83.8087 | 83.6 | 87.8081 |
| R2511-0281 | 24.47 | 70 | 2.61 | 74.5 | 0.0612 | 3.1978 | 3.18 | 86.91 | 86.3 | 91.2795 |
| R2511-0285 | 24.74 | 66 | 2.66 | 73.4 | 0.0624 | 3.1992 | 3.17 | 84.346 | 84.5 | 88.2785 |
| R2511-0353 | 24.44 | 68 | 2.74 | 73.9 | 0.0614 | 3.3486 | 3.34 | 86.0044 | 85.6 | 90.3132 |
| R2511-0358 | 24.44 | 68 | 2.67 | 74.7 | 0.0614 | 3.263 | 3.28 | 86.9821 | 86.3 | 91.2908 |
| R2511-0372 | 24.42 | 67 | 2.7 | 75.6 | 0.0614 | 3.2961 | 3.3 | 88.008 | 87.3 | 92.2912 |
| R2511-0403 | 24.26 | 65 | 2.71 | 73.1 | 0.0613 | 3.3175 | 3.28 | 85.1378 | 85.7 | 89.4866 |
| Average |   |   | 2.6867 | 74.4917 |   | 3.257 | 3.2492 | 86.1839 | 86.025 | 90.3036 |
| Ours minus Lakeshore, average |   |   |   |   |   | 0.0079 |   | 0.1589 |   | 4.2786 |
| 95% range on that average, ± |   |   |   |   |   | 0.0126 |   | 0.2741 |   |   |
| Corrected, our stations agree with Lakeshore to within 0.01 in. and 0.2 W on average. The four-minute EOL warm-up therefore needs no extra allowance (Lakeshore ran 30 minutes). |   |   |   |   |   |   |   |   |   |   |
| C. What the Rev J limits look like as read in the shop (check values for loading the stations) |   |   |   |   |   |   |   |   |   |   |
| Shop air | Barometer, inHg | Air temp, °F | Density | SP limit as read | W limit as read |   |   |   |   |   |
| Average day | 24.64 | 72 | 0.0614 | 2.4726 | 76.3852 |   |   |   |   |   |
| Coldest, densest reading in the log | 25.19 | 60 | 0.0642 | 2.5862 | 79.0025 |   |   |   |   |   |
| Hottest, thinnest reading in the log | 24.17 | 85 | 0.0588 | 2.3676 | 73.9641 |   |   |   |   |   |
| The fixed 2.45 in. limit is right on an average day and wrong on others: 10 of the 15 fans it rejected since 2020 were at or above 3.00 in. at standard air. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Gage**

| Gage study, 24 Feb 2026: how much two readings of the same fan differ |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10 fans × 2 stations × 3 repeats, corrected to standard air (24.58 inHg, 68 °F). Two-way analysis of variance. |   |   |   |   |   |   |   |   |   |   |   |   |
| Density | 0.0617 |   |   |   |   |   |   |   |   |   |   |   |
| Fan | Serial | Station | Repeat | SP as read | W as read | Vibration | SP std air | W std air |   | SP, in. | W | Vibration, in/s |
| 1 | R2602-0015 | 1 | 1 | 2.734 | 77.97 | 0.074 | 3.3222 | 90.5707 | Grand mean | 3.2738 | 85.9815 | 0.0626 |
| 1 | R2602-0015 | 1 | 2 | 2.732 | 77.86 | 0.0694 | 3.3198 | 90.437 | SS fans | 0.4381 | 521.413 | 0.0066 |
| 1 | R2602-0015 | 1 | 3 | 2.779 | 77.9 | 0.0727 | 3.3769 | 90.4856 | SS stations | 0.0001 | 0.5253 | 0 |
| 1 | R2602-0015 | 2 | 1 | 2.733 | 76.88 | 0.0739 | 3.321 | 89.2462 | SS cells | 0.4397 | 525.156 | 0.0066 |
| 1 | R2602-0015 | 2 | 2 | 2.752 | 77.31 | 0.0706 | 3.3441 | 89.7687 | SS total | 0.4481 | 536.763 | 0.0071 |
| 1 | R2602-0015 | 2 | 3 | 2.751 | 77.46 | 0.0666 | 3.3428 | 89.951 | MS fan | 0.0487 | 57.9347 | 0.0007 |
| 2 | R2602-0066 | 1 | 1 | 2.604 | 73.64 | 0.0635 | 3.1642 | 85.3091 | MS station | 0.0001 | 0.5253 | 0 |
| 2 | R2602-0066 | 1 | 2 | 2.604 | 74.72 | 0.0594 | 3.1642 | 86.6215 | MS interaction | 0.0002 | 0.3576 | 0 |
| 2 | R2602-0066 | 1 | 3 | 2.618 | 75.19 | 0.0613 | 3.1812 | 87.1926 | MS repeat | 0.0002 | 0.2902 | 0 |
| 2 | R2602-0066 | 2 | 1 | 2.625 | 75.07 | 0.0608 | 3.1897 | 87.0468 | Repeatability st dev | 0.0145 | 0.5387 | 0.0034 |
| 2 | R2602-0066 | 2 | 2 | 2.616 | 74.08 | 0.0695 | 3.1788 | 85.8438 | Station + interaction st dev | 0 | 0.1675 | 0 |
| 2 | R2602-0066 | 2 | 3 | 2.618 | 75.1 | 0.062 | 3.1812 | 87.0832 | Total gage st dev (one reading) | 0.0145 | 0.5641 | 0.0034 |
| 3 | R2602-0091 | 1 | 1 | 2.578 | 69.14 | 0.0648 | 3.1326 | 79.841 | Fan-to-fan st dev, these 10 fans | 0.0899 | 3.0978 | 0.0109 |
| 3 | R2602-0091 | 1 | 2 | 2.583 | 68.94 | 0.0616 | 3.1387 | 79.598 | Station 2 minus station 1 | 0.0019 | -0.1871 | -0 |
| 3 | R2602-0091 | 1 | 3 | 2.609 | 68.88 | 0.0668 | 3.1703 | 79.5251 |   |   |   |   |
| 3 | R2602-0091 | 2 | 1 | 2.602 | 68.99 | 0.0642 | 3.1618 | 79.6587 | The two stations agree. One power reading is good to about ±1.1 W (2 st dev). |   |   |   |
| 3 | R2602-0091 | 2 | 2 | 2.569 | 68.34 | 0.0576 | 3.1217 | 78.8689 |   |   |   |   |
| 3 | R2602-0091 | 2 | 3 | 2.596 | 68.57 | 0.0599 | 3.1545 | 79.1484 |   |   |   |   |
| 4 | R2602-0143 | 1 | 1 | 2.82 | 76.86 | 0.0819 | 3.4267 | 89.2219 |   |   |   |   |
| 4 | R2602-0143 | 1 | 2 | 2.809 | 76.29 | 0.0873 | 3.4133 | 88.5292 |   |   |   |   |
| 4 | R2602-0143 | 1 | 3 | 2.806 | 76.82 | 0.0872 | 3.4097 | 89.1733 |   |   |   |   |
| 4 | R2602-0143 | 2 | 1 | 2.804 | 77.46 | 0.0771 | 3.4072 | 89.951 |   |   |   |   |
| 4 | R2602-0143 | 2 | 2 | 2.791 | 77.1 | 0.0914 | 3.3915 | 89.5135 |   |   |   |   |
| 4 | R2602-0143 | 2 | 3 | 2.788 | 76.24 | 0.0843 | 3.3878 | 88.4685 |   |   |   |   |
| 5 | R2602-0159 | 1 | 1 | 2.662 | 76.86 | 0.0597 | 3.2347 | 89.2219 |   |   |   |   |
| 5 | R2602-0159 | 1 | 2 | 2.662 | 76.38 | 0.0607 | 3.2347 | 88.6386 |   |   |   |   |
| 5 | R2602-0159 | 1 | 3 | 2.677 | 76.49 | 0.058 | 3.2529 | 88.7723 |   |   |   |   |
| 5 | R2602-0159 | 2 | 1 | 2.678 | 76.28 | 0.0621 | 3.2541 | 88.5171 |   |   |   |   |
| 5 | R2602-0159 | 2 | 2 | 2.674 | 76.7 | 0.0655 | 3.2493 | 89.0275 |   |   |   |   |
| 5 | R2602-0159 | 2 | 3 | 2.687 | 76.94 | 0.0566 | 3.2651 | 89.3191 |   |   |   |   |
| 6 | R2602-0217 | 1 | 1 | 2.657 | 72.8 | 0.0721 | 3.2286 | 84.2884 |   |   |   |   |
| 6 | R2602-0217 | 1 | 2 | 2.663 | 73.3 | 0.0697 | 3.2359 | 84.896 |   |   |   |   |
| 6 | R2602-0217 | 1 | 3 | 2.66 | 72.99 | 0.0725 | 3.2323 | 84.5193 |   |   |   |   |
| 6 | R2602-0217 | 2 | 1 | 2.664 | 72.31 | 0.0716 | 3.2371 | 83.693 |   |   |   |   |
| 6 | R2602-0217 | 2 | 2 | 2.655 | 73.41 | 0.0728 | 3.2262 | 85.0296 |   |   |   |   |
| 6 | R2602-0217 | 2 | 3 | 2.679 | 72.3 | 0.0724 | 3.2554 | 83.6808 |   |   |   |   |
| 7 | R2602-0258 | 1 | 1 | 2.663 | 73.73 | 0.0586 | 3.2359 | 85.4185 |   |   |   |   |
| 7 | R2602-0258 | 1 | 2 | 2.68 | 73.24 | 0.0569 | 3.2566 | 84.8231 |   |   |   |   |
| 7 | R2602-0258 | 1 | 3 | 2.683 | 72.75 | 0.049 | 3.2602 | 84.2277 |   |   |   |   |
| 7 | R2602-0258 | 2 | 1 | 2.681 | 73.64 | 0.0554 | 3.2578 | 85.3091 |   |   |   |   |
| 7 | R2602-0258 | 2 | 2 | 2.684 | 73.52 | 0.0515 | 3.2614 | 85.1633 |   |   |   |   |
| 7 | R2602-0258 | 2 | 3 | 2.684 | 73.77 | 0.0624 | 3.2614 | 85.4671 |   |   |   |   |
| 8 | R2602-0276 | 1 | 1 | 2.633 | 73.76 | 0.0486 | 3.1995 | 85.4549 |   |   |   |   |
| 8 | R2602-0276 | 1 | 2 | 2.665 | 73.55 | 0.0457 | 3.2383 | 85.1998 |   |   |   |   |
| 8 | R2602-0276 | 1 | 3 | 2.639 | 73.53 | 0.0498 | 3.2068 | 85.1755 |   |   |   |   |
| 8 | R2602-0276 | 2 | 1 | 2.646 | 73.64 | 0.0492 | 3.2153 | 85.3091 |   |   |   |   |
| 8 | R2602-0276 | 2 | 2 | 2.635 | 73.14 | 0.0493 | 3.2019 | 84.7016 |   |   |   |   |
| 8 | R2602-0276 | 2 | 3 | 2.643 | 73.14 | 0.0513 | 3.2116 | 84.7016 |   |   |   |   |
| 9 | R2602-0314 | 1 | 1 | 2.711 | 72.6 | 0.0511 | 3.2942 | 84.0454 |   |   |   |   |
| 9 | R2602-0314 | 1 | 2 | 2.738 | 72.55 | 0.0518 | 3.3271 | 83.9846 |   |   |   |   |
| 9 | R2602-0314 | 1 | 3 | 2.716 | 73.15 | 0.0504 | 3.3003 | 84.7137 |   |   |   |   |
| 9 | R2602-0314 | 2 | 1 | 2.736 | 72.27 | 0.0483 | 3.3246 | 83.6444 |   |   |   |   |
| 9 | R2602-0314 | 2 | 2 | 2.724 | 72.71 | 0.0475 | 3.31 | 84.1791 |   |   |   |   |
| 9 | R2602-0314 | 2 | 3 | 2.715 | 73.15 | 0.0444 | 3.2991 | 84.7137 |   |   |   |   |
| 10 | R2602-0322 | 1 | 1 | 2.808 | 74.67 | 0.062 | 3.4121 | 86.5607 |   |   |   |   |
| 10 | R2602-0322 | 1 | 2 | 2.795 | 76.45 | 0.0586 | 3.3963 | 88.7237 |   |   |   |   |

… (4 more rows in the original file)

**Sheet: Capability**

| How the RM-160 sits against the data sheet limits, at standard air |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| First attempts only. Ppk = distance from the average to the limit ÷ 3 overall standard deviations. Pooled from the Monthly sheet. |   |   |   |   |   |   |   |   |   |   |   |   |
| Period | Fans | SP mean | SP st dev | W mean | W st dev | Ppk SP | Ppk W | Lower of the two | Share of fans reading over 90 W | SP under 3.00, count | First-pass yield, limits in use | First-pass yield, Rev J limits |
| FY25 (Jul 2024 to Jun 2025) | 6471 | 3.2662 | 0.0752 | 86.0449 | 1.9875 | 1.1797 | 0.6633 | 0.6633 | 0.0224 | 2 | 0.9904 | 0.8612 |
| FY26 to date (Jul 2025 to Mar 2026) | 5059 | 3.2657 | 0.0748 | 86.0131 | 1.9845 | 1.1848 | 0.6697 | 0.6697 | 0.0225 | 2 | 0.9907 | 0.8662 |
| Last 12 months (Apr 2025 to Mar 2026) | 6729 | 3.2658 | 0.0747 | 86.0158 | 1.9816 | 1.1855 | 0.6702 | 0.6702 | 0.0218 | 2 | 0.9903 | 0.8663 |
| All, Jan 2020 to Mar 2026 | 37061 | 3.2667 | 0.0749 | 86.022 | 2.0027 | 1.1867 | 0.6621 | 0.6621 | 0.0235 | 6 | 0.9912 | 0.8781 |
| 2020 Q1 | 1245 | 3.2678 | 0.0774 | 86.0786 | 2.0486 | 1.1535 | 0.6381 | 0.6381 | 0.0265 | 0 | 0.9896 | 0.8892 |
| 2020 Q2 | 987 | 3.2647 | 0.0749 | 85.9865 | 1.9901 | 1.1783 | 0.6723 | 0.6723 | 0.0284 | 0 | 0.9929 | 0.9098 |
| 2020 Q3 | 1402 | 3.2644 | 0.073 | 85.9905 | 1.9772 | 1.2067 | 0.676 | 0.676 | 0.02 | 0 | 0.9922 | 0.9044 |
| 2020 Q4 | 1360 | 3.2654 | 0.0755 | 86.0288 | 2.0125 | 1.1712 | 0.6578 | 0.6578 | 0.0272 | 0 | 0.9941 | 0.9132 |
| 2021 Q1 | 1260 | 3.2685 | 0.0741 | 86.0535 | 2.0359 | 1.2072 | 0.6461 | 0.6461 | 0.027 | 0 | 0.9889 | 0.8984 |
| 2021 Q2 | 1393 | 3.266 | 0.0763 | 86.0612 | 2.0056 | 1.1625 | 0.6546 | 0.6546 | 0.0223 | 0 | 0.9899 | 0.9002 |
| 2021 Q3 | 1473 | 3.2659 | 0.0741 | 85.9318 | 2.068 | 1.1967 | 0.6557 | 0.6557 | 0.0272 | 1 | 0.9925 | 0.907 |
| 2021 Q4 | 1400 | 3.267 | 0.0746 | 85.9881 | 1.9881 | 1.1923 | 0.6726 | 0.6726 | 0.0236 | 0 | 0.9943 | 0.9 |
| 2022 Q1 | 1336 | 3.269 | 0.0767 | 86.0188 | 2.0562 | 1.1692 | 0.6454 | 0.6454 | 0.0277 | 0 | 0.9925 | 0.8937 |
| 2022 Q2 | 1462 | 3.2652 | 0.0752 | 86.0298 | 1.993 | 1.1756 | 0.664 | 0.664 | 0.026 | 0 | 0.9911 | 0.9152 |
| 2022 Q3 | 1584 | 3.2673 | 0.0755 | 85.9544 | 1.963 | 1.1801 | 0.687 | 0.687 | 0.017 | 0 | 0.9918 | 0.8857 |
| 2022 Q4 | 1467 | 3.2663 | 0.0746 | 86.0382 | 1.9783 | 1.1904 | 0.6675 | 0.6675 | 0.0218 | 1 | 0.9898 | 0.8609 |
| 2023 Q1 | 1416 | 3.2677 | 0.0747 | 86.0177 | 2.0291 | 1.1947 | 0.6542 | 0.6542 | 0.0219 | 0 | 0.9908 | 0.8637 |
| 2023 Q2 | 1497 | 3.2649 | 0.0723 | 85.9387 | 2.0139 | 1.2221 | 0.6722 | 0.6722 | 0.022 | 0 | 0.99 | 0.8617 |
| 2023 Q3 | 1650 | 3.2663 | 0.0769 | 85.9904 | 2.0873 | 1.155 | 0.6403 | 0.6403 | 0.0273 | 0 | 0.9921 | 0.8624 |
| 2023 Q4 | 1562 | 3.2673 | 0.0724 | 86.0403 | 1.9617 | 1.2306 | 0.6728 | 0.6728 | 0.0198 | 0 | 0.9923 | 0.856 |
| 2024 Q1 | 1448 | 3.2697 | 0.0745 | 86.1106 | 1.9516 | 1.2069 | 0.6643 | 0.6643 | 0.0221 | 0 | 0.9917 | 0.8653 |
| 2024 Q2 | 1589 | 3.2708 | 0.0749 | 86.0747 | 2.0185 | 1.2058 | 0.6482 | 0.6482 | 0.0258 | 0 | 0.9906 | 0.8615 |
| 2024 Q3 | 1710 | 3.2686 | 0.0769 | 86.0466 | 2.0126 | 1.1639 | 0.6548 | 0.6548 | 0.0234 | 2 | 0.9901 | 0.8485 |
| 2024 Q4 | 1588 | 3.2647 | 0.074 | 86.0465 | 1.9646 | 1.1923 | 0.6708 | 0.6708 | 0.0227 | 0 | 0.9937 | 0.8696 |
| 2025 Q1 | 1503 | 3.2653 | 0.0751 | 86.0648 | 1.9999 | 1.1772 | 0.6559 | 0.6559 | 0.024 | 0 | 0.9887 | 0.8609 |
| 2025 Q2 | 1670 | 3.2662 | 0.0747 | 86.0238 | 1.9736 | 1.187 | 0.6716 | 0.6716 | 0.0198 | 0 | 0.9892 | 0.8665 |
| 2025 Q3 | 1761 | 3.2653 | 0.0756 | 86.0341 | 1.9734 | 1.1699 | 0.6699 | 0.6699 | 0.0239 | 1 | 0.9909 | 0.8756 |
| 2025 Q4 | 1705 | 3.2676 | 0.0735 | 86.0289 | 1.9716 | 1.2128 | 0.6714 | 0.6714 | 0.0182 | 0 | 0.9906 | 0.8575 |
| 2026 Q1 | 1593 | 3.2643 | 0.0751 | 85.9731 | 2.0109 | 1.1723 | 0.6675 | 0.6675 | 0.0257 | 1 | 0.9906 | 0.865 |
| Lowest quarter |   |   |   |   |   | 1.1535 | 0.6381 |   |   |   |   |   |
| Estimated true share of shipped fans outside the data sheet, last 12 months (test noise removed) |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Static pressure | Input power |   |   |   |   |   |   |   |   |   |   |
| St dev as measured | 0.0747 | 1.9816 |   |   |   |   |   |   |   |   |   |   |
| Gage st dev | 0.0145 | 0.5641 |   |   |   |   |   |   |   |   |   |   |
| True fan-to-fan st dev | 0.0733 | 1.8996 |   |   |   |   |   |   |   |   |   |   |
| Share outside the limit | 0.0001 | 0.018 |   |   |   |   |   |   |   |   |   |   |
| Per million | 144.576 | 17981.7 |   |   |   |   |   |   |   |   |   |   |
| Shipped with a reading over 90 W, last 12 months |   | 148 |   |   |   |   |   |   |   |   |   |   |
| Shipped with a reading over 90 W, since Jan 2020 |   | 871 |   |   |   |   |   |   |   |   |   |   |
| No run of 100 consecutive fans in the log reaches Ppk 1.33 on power (best 0.95). About 9% of 100-fan runs reach it on pressure by luck; do not submit a picked run. |   |   |   |   |   |   |   |   |   |   |   |   |
| Ppk of 1.33 on both needs spread cut by about 30% as well as a re-centered tap (see Tap). For power alone, a 94 W rating would do it at today's spread. |   |   |   |   |   |   |   |   |   |   |   |   |
| W rating at which today's fans reach Ppk 1.33 |   | 93.9424 |   |   |   |   |   |   |   |   |   |   |
| Input power at standard air, last 12 months (fans per half watt) |   |   |   |   |   |   |   |   |   |   |   |   |
| From, W | Fans |   |   |   |   |   |   |   |   |   |   |   |
| 78 | 2 |   |   |   |   |   |   |   |   |   |   |   |
| 78.5 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| 79 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| 79.5 | 2 |   |   |   |   |   |   |   |   |   |   |   |
| 80 | 14 |   |   |   |   |   |   |   |   |   |   |   |
| 80.5 | 21 |   |   |   |   |   |   |   |   |   |   |   |
| 81 | 33 |   |   |   |   |   |   |   |   |   |   |   |
| 81.5 | 82 |   |   |   |   |   |   |   |   |   |   |   |
| 82 | 108 |   |   |   |   |   |   |   |   |   |   |   |
| 82.5 | 180 |   |   |   |   |   |   |   |   |   |   |   |
| 83 | 240 |   |   |   |   |   |   |   |   |   |   |   |
| 83.5 | 345 |   |   |   |   |   |   |   |   |   |   |   |
| 84 | 477 |   |   |   |   |   |   |   |   |   |   |   |

… (21 more rows in the original file)

(1 chart on this sheet)

**Sheet: GuardBand**

| Where to set the station limits so fewer than 1,000 fans per million ship outside the data sheet |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A station limit equal to the data sheet limit lets through borderline fans that happen to read well. Each row below is a slice of true fan values; pass share is the chance that slice reads inside the station limit. |   |   |   |   |   |   |   |   |   |   |   |   |
| "If our stations are off" rows repeat the sum with the stations reading favorably by Lakeshore's own stated uncertainty (0.8% power, 1.0% pressure, k = 2, so half of that). |   |   |   |   |   |   |   |   |   |   |   |   |
| Input power |   |   |   |   |   |   |   |   |   |   |   |   |
| Station limit tried, W | 90 | 89.5 | 89.25 | 89 | 88.75 |   |   |   |   |   |   |   |
| Share of fans rejected | 0.0222 | 0.0394 | 0.0513 | 0.066 | 0.0838 |   |   |   |   |   |   |   |
| Shipped over 90 W, per million | 3729.4 | 1069.12 | 464.267 | 173.22 | 55.1543 |   |   |   |   |   |   |   |
| Same, if our stations read 0.36 W low | 10068.1 | 4069.39 | 2154.84 | 993.858 | 395.525 |   |   |   |   |   |   |   |
| Extra test time, min/day | 14.8615 | 26.8321 | 35.4407 | 46.3169 | 59.9318 |   |   |   |   |   |   |   |
| Static pressure |   |   |   |   |   |   |   |   |   |   |   |   |
| Station limit tried, in. | 3 | 3.01 | 3.02 | 3.03 |   |   |   |   |   |   |   |   |
| Share of fans rejected | 0.0002 | 0.0003 | 0.0005 | 0.0008 |   |   |   |   |   |   |   |   |
| Shipped under 3.00 in., per million | 29.5795 | 11.5777 | 3.2122 | 0.6095 |   |   |   |   |   |   |   |   |
| Same, if our stations read 0.016 in. high | 162.903 | 98.9231 | 46.3599 | 15.8458 |   |   |   |   |   |   |   |   |
| Mean, st dev true, gage: power | 86.0158 | 1.8996 | 0.5641 |   |   |   |   |   |   |   |   |   |
| Mean, st dev true, gage: pressure | 3.2658 | 0.0733 | 0.0145 |   |   |   |   |   |   |   |   |   |
| Station offset tried, W and in. | 0.36 | 0.016 |   |   |   |   |   |   |   |   |   |   |
| Decision: 89.0 W and 3.02 in. Power at 89.0 gives well under 1,000 per million at best estimate and about 1,000 at the adverse end. 88.75 costs another half fan a day for protection the tap change would give for free. |   |   |   |   |   |   |   |   |   |   |   |   |
| Combined, per million, at 89.0 W and 3.02 in. | 176.432 |   |   |   |   |   |   |   |   |   |   |   |
| Combined, both stations offset the wrong way | 1040.22 |   |   |   |   |   |   |   |   |   |   |   |
| True power, W (slice midpoint) | Share in slice | Pass share at 90.00 | Pass share at 89.50 | Pass share at 89.25 | Pass share at 89.00 | Pass share at 88.75 | True SP, in. | Share in slice | Pass share at 3.00 | Pass share at 3.01 | Pass share at 3.02 | Pass share at 3.03 |
| 74.025 | 0 | 1 | 1 | 1 | 1 | 1 | 2.801 | 0 | 0 | 0 | 0 | 0 |
| 74.075 | 0 | 1 | 1 | 1 | 1 | 1 | 2.803 | 0 | 0 | 0 | 0 | 0 |
| 74.125 | 0 | 1 | 1 | 1 | 1 | 1 | 2.805 | 0 | 0 | 0 | 0 | 0 |
| 74.175 | 0 | 1 | 1 | 1 | 1 | 1 | 2.807 | 0 | 0 | 0 | 0 | 0 |
| 74.225 | 0 | 1 | 1 | 1 | 1 | 1 | 2.809 | 0 | 0 | 0 | 0 | 0 |
| 74.275 | 0 | 1 | 1 | 1 | 1 | 1 | 2.811 | 0 | 0 | 0 | 0 | 0 |
| 74.325 | 0 | 1 | 1 | 1 | 1 | 1 | 2.813 | 0 | 0 | 0 | 0 | 0 |
| 74.375 | 0 | 1 | 1 | 1 | 1 | 1 | 2.815 | 0 | 0 | 0 | 0 | 0 |
| 74.425 | 0 | 1 | 1 | 1 | 1 | 1 | 2.817 | 0 | 0 | 0 | 0 | 0 |
| 74.475 | 0 | 1 | 1 | 1 | 1 | 1 | 2.819 | 0 | 0 | 0 | 0 | 0 |
| 74.525 | 0 | 1 | 1 | 1 | 1 | 1 | 2.821 | 0 | 0 | 0 | 0 | 0 |
| 74.575 | 0 | 1 | 1 | 1 | 1 | 1 | 2.823 | 0 | 0 | 0 | 0 | 0 |
| 74.625 | 0 | 1 | 1 | 1 | 1 | 1 | 2.825 | 0 | 0 | 0 | 0 | 0 |
| 74.675 | 0 | 1 | 1 | 1 | 1 | 1 | 2.827 | 0 | 0 | 0 | 0 | 0 |
| 74.725 | 0 | 1 | 1 | 1 | 1 | 1 | 2.829 | 0 | 0 | 0 | 0 | 0 |
| 74.775 | 0 | 1 | 1 | 1 | 1 | 1 | 2.831 | 0 | 0 | 0 | 0 | 0 |
| 74.825 | 0 | 1 | 1 | 1 | 1 | 1 | 2.833 | 0 | 0 | 0 | 0 | 0 |
| 74.875 | 0 | 1 | 1 | 1 | 1 | 1 | 2.835 | 0 | 0 | 0 | 0 | 0 |
| 74.925 | 0 | 1 | 1 | 1 | 1 | 1 | 2.837 | 0 | 0 | 0 | 0 | 0 |
| 74.975 | 0 | 1 | 1 | 1 | 1 | 1 | 2.839 | 0 | 0 | 0 | 0 | 0 |
| 75.025 | 0 | 1 | 1 | 1 | 1 | 1 | 2.841 | 0 | 0 | 0 | 0 | 0 |
| 75.075 | 0 | 1 | 1 | 1 | 1 | 1 | 2.843 | 0 | 0 | 0 | 0 | 0 |
| 75.125 | 0 | 1 | 1 | 1 | 1 | 1 | 2.845 | 0 | 0 | 0 | 0 | 0 |
| 75.175 | 0 | 1 | 1 | 1 | 1 | 1 | 2.847 | 0 | 0 | 0 | 0 | 0 |
| 75.225 | 0 | 1 | 1 | 1 | 1 | 1 | 2.849 | 0 | 0 | 0 | 0 | 0 |
| 75.275 | 0 | 1 | 1 | 1 | 1 | 1 | 2.851 | 0 | 0 | 0 | 0 | 0 |
| 75.325 | 0 | 1 | 1 | 1 | 1 | 1 | 2.853 | 0 | 0 | 0 | 0 | 0 |
| 75.375 | 0 | 1 | 1 | 1 | 1 | 1 | 2.855 | 0 | 0 | 0 | 0 | 0 |
| 75.425 | 0 | 1 | 1 | 1 | 1 | 1 | 2.857 | 0 | 0 | 0 | 0 | 0 |
| 75.475 | 0 | 1 | 1 | 1 | 1 | 1 | 2.859 | 0 | 0 | 0 | 0 | 0 |
| 75.525 | 0 | 1 | 1 | 1 | 1 | 1 | 2.861 | 0 | 0 | 0 | 0 | 0 |
| 75.575 | 0 | 1 | 1 | 1 | 1 | 1 | 2.863 | 0 | 0 | 0 | 0 | 0 |
| 75.625 | 0 | 1 | 1 | 1 | 1 | 1 | 2.865 | 0 | 0 | 0 | 0 | 0 |
| 75.675 | 0 | 1 | 1 | 1 | 1 | 1 | 2.867 | 0 | 0 | 0 | 0 | 0 |
| 75.725 | 0 | 1 | 1 | 1 | 1 | 1 | 2.869 | 0 | 0 | 0 | 0 | 0 |
| 75.775 | 0 | 1 | 1 | 1 | 1 | 1 | 2.871 | 0 | 0 | 0 | 0 | 0 |
| 75.825 | 0 | 1 | 1 | 1 | 1 | 1 | 2.873 | 0 | 0 | 0 | 0 | 0 |
| 75.875 | 0 | 1 | 1 | 1 | 1 | 1 | 2.875 | 0 | 0 | 0 | 0 | 0 |
| 75.925 | 0 | 1 | 1 | 1 | 1 | 1 | 2.877 | 0 | 0 | 0 | 0 | 0 |

… (442 more rows in the original file)

**Sheet: Tap**

| Speed tap: what moves and by how much |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Fan laws on a fixed system: airflow moves with speed, pressure with speed squared, the air part of the power with speed cubed. The 19.4 W fixed part is held. This is calculated, not tested; the trial in QS-12 section 6 tests it. |   |   |   |   |   |   |   |   |   |
| Speed change | SP mean, std air | W mean, std air | W mean as read, average day | Ppk SP | Ppk W | Lower of the two | True share over 90 W | Rejected at 89.0 W | Rejected at 3.02 in. |
| 0.015 | 3.3645 | 89.0587 | 76.4333 | 1.6256 | 0.1583 | 0.1583 | 0.3101 | 0.5118 | 0 |
| 0.01 | 3.3315 | 88.0343 | 75.5946 | 1.4782 | 0.3306 | 0.3306 | 0.1504 | 0.313 | 0 |
| 0 | 3.2658 | 86.0158 | 73.9419 | 1.1855 | 0.6702 | 0.6702 | 0.018 | 0.066 | 0.0005 |
| -0.005 | 3.2333 | 85.0215 | 73.1279 | 1.0402 | 0.8374 | 0.8374 | 0.0044 | 0.0223 | 0.0022 |
| -0.0075 | 3.217 | 84.5281 | 72.7239 | 0.9678 | 0.9204 | 0.9204 | 0.002 | 0.012 | 0.0042 |
| -0.01 | 3.2008 | 84.0372 | 72.322 | 0.8956 | 1.003 | 0.8956 | 0.0008 | 0.0061 | 0.0078 |
| -0.015 | 3.1686 | 83.0628 | 71.5242 | 0.7518 | 1.1669 | 0.7518 | 0.0001 | 0.0014 | 0.0234 |
| Up 1.5% puts about 3 fans in 10 over the 90 W label. It looks harmless at the station because power reads about 12 W low in Denver air. |   |   |   |   |   |   |   |   |   |
| Down 1% evens the two margins. Rejects for power fall from about 6.6% to under 1%. Below about 1.5% down, pressure becomes the problem. |   |   |   |   |   |   |   |   |   |
| Of the fans reading over 89.0 W in the last 12 months, 93% would pass both limits if that one fan were tapped down 1% instead of being given a new motor and wheel (per-fan calculation from the log). |   |   |   |   |   |   |   |   |   |

**Sheet: Vibration**

| Vibration at final test against bearing failures in the field |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Straight counts. Left block: every fan shipped Jan 2020 to Mar 2023, so each has had a full 36 months. Right block: shipped Jan 2020 to Mar 2021, a full 60 months. Vibration is the reading the fan shipped with. |   |   |   |   |   |   |   |
| Vibration, in/s peak | Shipped, all dates | Shipped 36+ months ago | Bearing failures by 36 months | Share | Shipped 60+ months ago | Bearing failures by 60 months | Share |
| to 0.050 | 7349 | 3599 | 17 | 0.0047 | 1317 | 30 | 0.0228 |
| 0.051-0.060 | 10692 | 5277 | 25 | 0.0047 | 1888 | 44 | 0.0233 |
| 0.061-0.070 | 9464 | 4588 | 23 | 0.005 | 1579 | 42 | 0.0266 |
| 0.071-0.080 | 5142 | 2542 | 13 | 0.0051 | 914 | 24 | 0.0263 |
| 0.081-0.090 | 1977 | 930 | 6 | 0.0065 | 317 | 12 | 0.0379 |
| 0.091-0.100 | 620 | 292 | 3 | 0.0103 | 102 | 7 | 0.0686 |
| 0.101-0.120 | 346 | 129 | 3 | 0.0233 | 43 | 4 | 0.093 |
| 0.121-0.140 | 545 | 166 | 24 | 0.1446 | 40 | 15 | 0.375 |
| 0.141-0.160 | 565 | 158 | 44 | 0.2785 | 32 | 24 | 0.75 |
| 0.161-0.200 | 361 | 104 | 71 | 0.6827 | 22 | 22 | 1 |
| 0.10 or less | 35244 | 17228 | 87 | 0.005 | 6117 | 159 | 0.026 |
| Over 0.10 | 1817 | 557 | 142 | 0.2549 | 137 | 65 | 0.4745 |
| Share over 0.10 | 0.049 |   |   |   |   |   |   |
| Ratio, 36 months |   |   |   | 50.4834 |   |   |   |
| Does rebalancing cure it? |   |   |   |   |   |   |   |
| Fans that failed at over 0.20, were rebalanced and shipped, since 2020 | 28 |   |   |   |   |   |   |
| Bearing failures among them so far | 0 |   |   |   |   |   |   |
| Bearing failures expected by now if they had lived like fans shipped at 0.16 to 0.20 | 10.8803 |   |   |   |   |   |   |
| Median months in service | 23.1951 |   |   |   |   |   |   |
| Small sample, but it says the life is in the balance, not in a bad motor that also happens to shake. |   |   |   |   |   |   |   |
| When the high-vibration share changed |   |   |   |   |   |   |   |
| Serial range | Shipped | Over 0.10 | Share |   |   |   |   |
| R2001-0001 to R2208-0094 (one wheel mold, Norcap) | 13923 | 291 | 0.0209 |   |   |   |   |
| R2208-0095 to R2303-0186 (second wheel mold added, Norcap) | 3547 | 240 | 0.0677 |   |   |   |   |
| R2303-0187 to R2401-0262 (Haiming capacitor) | 5286 | 341 | 0.0645 |   |   |   |   |
| R2401-0263 to R2603-0539 (Norcap back) | 14305 | 945 | 0.0661 |   |   |   |   |
| The share tripled at R2208-0095, the first serial built with the second wheel mold (ECN-0398). The mold is not recorded by serial, so this is a match in timing, not proof. Balance or measure wheels by mold to confirm. |   |   |   |   |   |   |   |
| Why 0.10: failures are flat up to 0.09, start to rise at 0.09 to 0.10 and climb steeply past 0.12. WI-41 says rebalancing reliably gets below 0.10. All 28 rebalanced fans came back at 0.098 or less. |   |   |   |   |   |   |   |
| Shipped over 0.10 in the last 12 months: 437. Shipped over 0.10 since 2020 and not returned: 1,430. |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Survival**

| How many RM-160s are still out there at five years |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Product failure = teardown BRG, CAP, ELX, plus returns waiting for teardown (TBD), counted as failures until shown otherwise. Every return = all codes. The four fans sent back to the customer with no credit count at their later, credited return. |   |   |   |   |   |   |   |
| A. Straight count: shipped Jan 2020 to Mar 2021, so every fan has had its full 60 months |   |   |   |   |   |   |   |
| Group | Shipped | Came back, any reason | Product failures | Surviving, every return | 90% lower bound | Surviving, product failures only | 90% lower bound |
| All customers, all fans | 6254 | 478 | 311 | 0.9236 | 0.9191 | 0.9503 | 0.9466 |
| Tri-Basin only | 2316 | 195 | 125 | 0.9158 | 0.9079 | 0.946 | 0.9395 |
| All customers, vibration 0.10 or less | 6117 | 406 | 245 | 0.9336 | 0.9294 | 0.9599 | 0.9565 |
| All customers, vibration over 0.10 | 137 | 72 | 66 | 0.4745 | 0.4167 | 0.5182 | 0.46 |
| B. Life table: every fan shipped since Jan 2020, for as long as it has been out |   |   |   |   |   |   |   |
| Group | Fans | Surviving at 60 months | 90% one-sided lower bound | Per-fan cross-check | Cross-check bound |   |   |
| All customers, all fans, every return | 37061 | 0.907 | 0.9039 | 0.9069 | 0.9039 |   |   |
| All customers, all fans, product failures | 37061 | 0.9312 | 0.9285 | 0.9312 | 0.9284 |   |   |
| Norcap and vibration 0.10 or less, every return | 30299 | 0.9363 | 0.9335 | 0.9363 | 0.9335 |   |   |
| Norcap and vibration 0.10 or less, product failures | 30299 | 0.9614 | 0.959 | 0.9614 | 0.959 |   |   |
| Tri-Basin, all fans, every return | 14228 | 0.9026 | 0.8976 | 0.9026 | 0.8975 |   |   |
| Tri-Basin, all fans, product failures | 14228 | 0.9265 | 0.9219 | 0.9265 | 0.9219 |   |   |
| Tri-Basin, Norcap and vib 0.10 or less, every return | 11627 | 0.9354 | 0.9307 | 0.9354 | 0.9307 |   |   |
| Tri-Basin, Norcap and vib 0.10 or less, product failures | 11627 | 0.9608 | 0.9568 | 0.9608 | 0.9567 |   |   |
| Cross-check = Kaplan-Meier on exact days, run outside this workbook. It should agree within about 0.1 point. |   |   |   |   |   |   |   |
| Tri-Basin: the order system gives units per month, not which serials. Returned Tri-Basin serials are exact; unreturned fans are spread evenly within each month. The two filtered Tri-Basin rows also assume Tri-Basin got the plant-average share of high-vibration fans. |   |   |   |   |   |   |   |
| Norcap and 0.10 or less is the best picture of what we will ship under Rev J: those fans were already built that way, but picked out afterwards. The assumption is that a fan rebalanced to below 0.10 lives like one that started there (see Vibration). |   |   |   |   |   |   |   |
| Lower bound is on ln(-ln S) with Greenwood's variance. |   |   |   |   |   |   |   |
| Product failures by 12 / 24 / 36 months, Norcap and vib 0.10 or less | 0.002 | 0.0062 | 0.0126 |   |   |   |   |
| Product failures by 12 / 24 / 36 months, all fans | 0.0057 | 0.0195 | 0.0376 |   |   |   |   |

(1 chart on this sheet)

**Sheet: LifeTables**

| Life tables behind the 60-month figures |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Standard actuarial life table, one row per month in service. "Left" = fans that reached 31 Mar 2026 without coming back. Needed because most fans shipped have not had 60 months yet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | All customers, all fans, every return |   |   |   |   | All customers, all fans, product failures |   |   |   |   | Norcap and vibration 0.10 or less, every return |   |   |   |   |
| Month | At start | Returned | Left | Surviving | Greenwood | At start | Returned | Left | Surviving | Greenwood | At start | Returned | Left | Surviving | Greenwood |
| 1 | 37061 | 62 | 539 | 0.9983 | 0 | 37061 | 10 | 591 | 0.9997 | 0 | 30299 | 43 | 509 | 0.9986 | 0 |
| 2 | 36460 | 92 | 616 | 0.9958 | 0 | 36460 | 18 | 690 | 0.9992 | 0 | 29747 | 70 | 576 | 0.9962 | 0 |
| 3 | 35752 | 58 | 512 | 0.9941 | 0 | 35752 | 13 | 557 | 0.9989 | 0 | 29101 | 41 | 475 | 0.9948 | 0 |
| 4 | 35182 | 27 | 497 | 0.9934 | 0 | 35182 | 9 | 515 | 0.9986 | 0 | 28585 | 23 | 463 | 0.994 | 0 |
| 5 | 34658 | 13 | 642 | 0.993 | 0 | 34658 | 6 | 649 | 0.9984 | 0 | 28099 | 6 | 596 | 0.9938 | 0 |
| 6 | 34003 | 19 | 543 | 0.9924 | 0 | 34003 | 9 | 553 | 0.9982 | 0 | 27497 | 11 | 510 | 0.9934 | 0 |
| 7 | 33441 | 34 | 604 | 0.9914 | 0 | 33441 | 21 | 617 | 0.9975 | 0 | 26976 | 18 | 573 | 0.9927 | 0 |
| 8 | 32803 | 28 | 591 | 0.9906 | 0 | 32803 | 17 | 602 | 0.997 | 0 | 26385 | 16 | 556 | 0.9921 | 0 |
| 9 | 32184 | 22 | 482 | 0.9899 | 0 | 32184 | 14 | 490 | 0.9966 | 0 | 25813 | 9 | 445 | 0.9917 | 0 |
| 10 | 31680 | 36 | 637 | 0.9888 | 0 | 31680 | 22 | 651 | 0.9959 | 0 | 25359 | 17 | 592 | 0.9911 | 0 |
| 11 | 31007 | 36 | 487 | 0.9876 | 0 | 31007 | 28 | 495 | 0.995 | 0 | 24750 | 10 | 453 | 0.9907 | 0 |
| 12 | 30484 | 35 | 574 | 0.9865 | 0 | 30484 | 21 | 588 | 0.9943 | 0 | 24287 | 15 | 544 | 0.99 | 0 |
| 13 | 29875 | 40 | 451 | 0.9851 | 0 | 29875 | 31 | 460 | 0.9932 | 0 | 23728 | 22 | 425 | 0.9891 | 0 |
| 14 | 29384 | 26 | 609 | 0.9842 | 0 | 29384 | 21 | 614 | 0.9925 | 0 | 23281 | 9 | 571 | 0.9887 | 0 |
| 15 | 28749 | 41 | 456 | 0.9828 | 0 | 28749 | 28 | 469 | 0.9915 | 0 | 22701 | 17 | 428 | 0.988 | 0 |
| 16 | 28252 | 47 | 529 | 0.9812 | 0 | 28252 | 33 | 543 | 0.9904 | 0 | 22256 | 18 | 495 | 0.9872 | 0 |
| 17 | 27676 | 28 | 532 | 0.9802 | 0 | 27676 | 13 | 547 | 0.9899 | 0 | 21743 | 11 | 502 | 0.9867 | 0 |
| 18 | 27116 | 32 | 497 | 0.979 | 0 | 27116 | 23 | 506 | 0.9891 | 0 | 21230 | 9 | 469 | 0.9862 | 0 |
| 19 | 26587 | 40 | 595 | 0.9775 | 0 | 26587 | 29 | 606 | 0.988 | 0 | 20752 | 14 | 547 | 0.9856 | 0 |
| 20 | 25952 | 41 | 549 | 0.976 | 0 | 25952 | 33 | 557 | 0.9867 | 0 | 20191 | 15 | 511 | 0.9848 | 0 |
| 21 | 25362 | 47 | 538 | 0.9741 | 0 | 25362 | 38 | 547 | 0.9852 | 0 | 19665 | 13 | 503 | 0.9842 | 0 |
| 22 | 24777 | 42 | 560 | 0.9725 | 0 | 24777 | 37 | 565 | 0.9837 | 0 | 19149 | 9 | 524 | 0.9837 | 0 |
| 23 | 24175 | 50 | 453 | 0.9704 | 0 | 24175 | 37 | 466 | 0.9822 | 0 | 18616 | 22 | 430 | 0.9825 | 0 |
| 24 | 23672 | 43 | 520 | 0.9686 | 0 | 23672 | 41 | 522 | 0.9805 | 0 | 18164 | 13 | 493 | 0.9818 | 0 |
| 25 | 23109 | 41 | 441 | 0.9669 | 0 | 23109 | 36 | 446 | 0.9789 | 0 | 17658 | 15 | 414 | 0.981 | 0 |
| 26 | 22627 | 39 | 527 | 0.9652 | 0 | 22627 | 32 | 534 | 0.9775 | 0 | 17229 | 11 | 497 | 0.9803 | 0 |
| 27 | 22061 | 59 | 420 | 0.9626 | 0 | 22061 | 49 | 430 | 0.9753 | 0 | 16721 | 21 | 131 | 0.9791 | 0 |
| 28 | 21582 | 39 | 513 | 0.9609 | 0 | 21582 | 27 | 525 | 0.9741 | 0 | 16569 | 13 | 0 | 0.9783 | 0 |
| 29 | 21030 | 45 | 424 | 0.9588 | 0 | 21030 | 41 | 428 | 0.9722 | 0 | 16556 | 11 | 0 | 0.9777 | 0 |
| 30 | 20561 | 43 | 524 | 0.9567 | 0 | 20561 | 34 | 533 | 0.9706 | 0 | 16545 | 18 | 0 | 0.9766 | 0 |
| 31 | 19994 | 42 | 515 | 0.9547 | 0 | 19994 | 34 | 523 | 0.9689 | 0 | 16527 | 16 | 0 | 0.9757 | 0 |
| 32 | 19437 | 24 | 447 | 0.9535 | 0 | 19437 | 16 | 455 | 0.9681 | 0 | 16511 | 17 | 0 | 0.9747 | 0 |
| 33 | 18966 | 31 | 441 | 0.9519 | 0 | 18966 | 22 | 450 | 0.9669 | 0 | 16494 | 14 | 0 | 0.9738 | 0 |
| 34 | 18494 | 44 | 467 | 0.9496 | 0 | 18494 | 36 | 475 | 0.965 | 0 | 16480 | 18 | 0 | 0.9728 | 0 |
| 35 | 17983 | 36 | 429 | 0.9477 | 0 | 17983 | 25 | 440 | 0.9637 | 0 | 16462 | 20 | 0 | 0.9716 | 0 |
| 36 | 17518 | 23 | 415 | 0.9465 | 0 | 17518 | 22 | 416 | 0.9624 | 0 | 16442 | 11 | 0 | 0.9709 | 0 |
| 37 | 17080 | 24 | 441 | 0.9451 | 0 | 17080 | 19 | 446 | 0.9614 | 0 | 16431 | 15 | 166 | 0.97 | 0 |
| 38 | 16615 | 24 | 504 | 0.9437 | 0 | 16615 | 15 | 513 | 0.9605 | 0 | 16250 | 22 | 476 | 0.9687 | 0 |
| 39 | 16087 | 25 | 463 | 0.9422 | 0 | 16087 | 19 | 469 | 0.9593 | 0 | 15752 | 17 | 446 | 0.9677 | 0 |
| 40 | 15599 | 24 | 441 | 0.9408 | 0 | 15599 | 17 | 448 | 0.9583 | 0 | 15289 | 16 | 415 | 0.9666 | 0 |
| 41 | 15134 | 19 | 436 | 0.9396 | 0 | 15134 | 12 | 443 | 0.9575 | 0 | 14858 | 15 | 415 | 0.9656 | 0 |
| 42 | 14679 | 25 | 504 | 0.9379 | 0 | 14679 | 16 | 513 | 0.9564 | 0 | 14428 | 19 | 485 | 0.9643 | 0 |
| 43 | 14150 | 11 | 477 | 0.9372 | 0 | 14150 | 8 | 480 | 0.9559 | 0 | 13924 | 9 | 452 | 0.9637 | 0 |
| 44 | 13662 | 18 | 494 | 0.9359 | 0 | 13662 | 14 | 498 | 0.9549 | 0 | 13463 | 14 | 479 | 0.9627 | 0 |
| 45 | 13150 | 15 | 440 | 0.9349 | 0 | 13150 | 13 | 442 | 0.9539 | 0 | 12970 | 10 | 435 | 0.9619 | 0 |
| 46 | 12695 | 21 | 531 | 0.9333 | 0 | 12695 | 16 | 536 | 0.9527 | 0 | 12525 | 19 | 527 | 0.9604 | 0 |
| 47 | 12143 | 15 | 416 | 0.9321 | 0 | 12143 | 9 | 422 | 0.952 | 0 | 11979 | 12 | 409 | 0.9595 | 0 |
| 48 | 11712 | 26 | 528 | 0.93 | 0 | 11712 | 17 | 537 | 0.9506 | 0 | 11558 | 25 | 522 | 0.9573 | 0 |
| 49 | 11158 | 17 | 331 | 0.9286 | 0 | 11158 | 14 | 334 | 0.9494 | 0 | 11011 | 11 | 324 | 0.9564 | 0 |
| 50 | 10810 | 25 | 487 | 0.9264 | 0 | 10810 | 22 | 490 | 0.9474 | 0 | 10676 | 22 | 480 | 0.9544 | 0 |
| 51 | 10298 | 19 | 464 | 0.9246 | 0 | 10298 | 15 | 468 | 0.946 | 0 | 10174 | 16 | 458 | 0.9528 | 0 |
| 52 | 9815 | 18 | 349 | 0.9229 | 0 | 9815 | 14 | 353 | 0.9446 | 0 | 9700 | 15 | 346 | 0.9513 | 0 |
| 53 | 9448 | 21 | 471 | 0.9208 | 0 | 9448 | 19 | 473 | 0.9426 | 0 | 9339 | 17 | 467 | 0.9495 | 0 |
| 54 | 8956 | 17 | 484 | 0.919 | 0 | 8956 | 13 | 488 | 0.9412 | 0 | 8855 | 15 | 475 | 0.9479 | 0 |
| 55 | 8455 | 15 | 440 | 0.9173 | 0 | 8455 | 15 | 440 | 0.9395 | 0 | 8365 | 14 | 436 | 0.9463 | 0 |
| 56 | 8000 | 14 | 458 | 0.9157 | 0 | 8000 | 12 | 460 | 0.9381 | 0 | 7915 | 14 | 457 | 0.9445 | 0 |

… (4 more rows and more columns in the original file)

**Sheet: Causes**

| What came back, by build period |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Counts of credited returns, one per fan. The capacitor source changed twice: ECN-0417 (R2303-0187, to Haiming) and ECN-0466 (R2401-0263, back to Norcap). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Build period | Shipped | Vibration over 0.10 | Bearing | Capacitor | Electrical / seam | Waiting teardown | Water | No fault | Freight | Shipped 24+ months ago | Capacitor by 24 months | Share | Bearing by 24 months | Share |
| R2001-0001 to R2208-0094 (one wheel mold, Norcap) | 13923 | 291 | 402 | 94 | 76 | 3 | 159 | 131 | 52 | 13923 | 28 | 0.002 | 49 | 0.0035 |
| R2208-0095 to R2303-0186 (second wheel mold added, Norcap) | 3547 | 240 | 95 | 14 | 11 | 8 | 31 | 25 | 11 | 3547 | 7 | 0.002 | 30 | 0.0085 |
| R2303-0187 to R2401-0262 (Haiming capacitor) | 5286 | 341 | 87 | 383 | 12 | 12 | 25 | 30 | 18 | 5286 | 257 | 0.0486 | 43 | 0.0081 |
| R2401-0263 to R2603-0539 (Norcap back) | 14305 | 945 | 43 | 16 | 10 | 8 | 35 | 27 | 43 | 1186 | 2 | 0.0017 | 10 | 0.0084 |
| Total | 37061 | 1817 | 627 | 507 | 109 | 31 | 250 | 213 | 124 | 23942 | 294 |   | 132 |   |
| Haiming fans shipped to Tri-Basin (monthly share) | 2031 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| capacitor failures returned by Tri-Basin so far | 164 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Haiming fans not yet returned | 4719 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Haiming against Norcap, capacitor failures by 24 months, ratio | 24.5145 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The Rev H warranty rate: failures received in the year ÷ units shipped in the year |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Fiscal year | Product failures received | Waiting teardown | Units shipped | Rate, Rev H way |   |   |   |   |   |   |   |   |   |   |
| FY22 | 43 | 0 | 5671 | 0.0076 |   |   |   |   |   |   |   |   |   |   |
| FY23 | 93 | 0 | 5964 | 0.0156 |   |   |   |   |   |   |   |   |   |   |
| FY24 | 242 | 0 | 6249 | 0.0387 |   |   |   |   |   |   |   |   |   |   |
| FY25 | 436 | 0 | 6471 | 0.0674 |   |   |   |   |   |   |   |   |   |   |
| FY26 to 31 Mar | 410 | 31 | 5059 | 0.081 |   |   |   |   |   |   |   |   |   |   |
| This rate divides failures of fans built over five years by units shipped this year. It rises as old fans age and falls if we ship more, whatever we build. Rev J drops it and follows each build period instead. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (5 more sheets in the original file: TenYear, Forecast, Capacity, Exposure, Monthly)

## QS-12\_RevJ\_FY27\_quality\_and\_reliability\_standard.docx

[Open the file](output/QS-12_RevJ_FY27_quality_and_reliability_standard.docx) · Word document, 43 KB

#### QS-12 Finished Product Quality and Reliability Standard: RM-160

Fiscal year 2027 (1 July 2026 to 30 June 2027). Owner: Terry Edwards, Quality Manager. Prepared by Terrence Jimenez, Industrial Engineering.

##### 1. Purpose

This standard sets the limits every finished RM-160 must meet before it ships, and the quality and reliability objectives the plant is measured on for the year. The end-of-line (EOL) stations take their limits from table 1 and their settings from table 2.

The main change from Rev H: pressure and power are now judged at standard air, the condition printed on the data sheet, instead of as read in Denver. Rev H did this for pressure with one fixed number and did not do it for power. The vibration limit is also halved.

##### 2. Definitions

- **Standard air:** 0.075 lb/ft³, the data sheet condition (PS-160 section 2). Denver shop air averages 0.0614.

- **Corrected reading:** a static pressure or input power reading converted to standard air with the formulas in table 2.

- **Confirmed product failure:** a warranty return with teardown code BRG, CAP or ELX. Returns coded H2O, NTF or DMG are not product failures. A return still waiting for teardown (TBD) counts as a product failure until the teardown says otherwise.

- **Failed by 60 months:** the share of fans shipped that are confirmed product failures within 60 months of shipment, worked out by life table so that fans not yet 60 months old count for the time they have been out. The same method gives the 12 and 24 month figures. Replaces the Rev H warranty rate.

- **First-pass yield (FPY):** fans that pass every EOL check on attempt 1, divided by fans tested.

- **Ppk:** distance from the average to the data sheet limit, divided by three standard deviations. Calculated on corrected first-attempt readings for every fan tested in the quarter, against the data sheet limits (3.00 in. w.c. and 90 W), not the tighter station limits.

- **Warranty period:** 60 months from shipment. Claims after 60 months are still turned away, but from this revision the service desk logs the serial, date and complaint.

##### 3. Finished product release limits

Table 1. Limits at the EOL station

| **Characteristic**                | **Limit**                                       | **Compare with**  | **Basis**                                                                                                                                                                       |
|-----------------------------------|-------------------------------------------------|-------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Static pressure at 40 CFM orifice | **3.02 in. w.c. minimum**                       | Corrected reading | Data sheet 3.00, plus 0.02 so that test error does not pass a low fan.                                                                                                          |
| Input power at 40 CFM orifice     | **89.0 W maximum**                              | Corrected reading | Data sheet and rating label 90, less 1.0. One power reading is good to about ±1.1 W. At 89.0, about 170 fans per million would ship over 90 W. At 90.0 it would be about 3,700. |
| Vibration                         | **0.10 in/s peak maximum**                      | As read           | Field returns. Of fans shipped over 0.10, 25% had a bearing failure within 3 years. At 0.10 or less, 0.5% did. PS-160 stays at 0.20 as the design limit.                        |
| Hipot                             | **No breakdown, 1,240 VAC, 1 s**                | As read           | UL file. No change.                                                                                                                                                             |
| Visual                            | **No cracks, gaps, loose leads or wrong label** | By eye            | WI-41. No change.                                                                                                                                                               |

A fan on the limit passes. The same limits apply to retests. Every fan must pass all five before it ships.

Table 2. Station settings

[TABLE]

Table 3. Check cases. Key these into each station after loading. Do not release the station until all six agree.

| **Barometer** | **Air, °F** | **SP read** | **W read** | **Vibration** | **SP corrected** | **W corrected** | **Result** | **Note**                       |
|---------------|-------------|-------------|------------|---------------|------------------|-----------------|------------|--------------------------------|
| 24.64         | 72          | 2.67        | 73.9       | 0.060         | 3.26             | 86.0            | PASS       |                                |
| 24.64         | 72          | 2.67        | 76.5       | 0.060         | 3.26             | 89.1            | FAIL W     | Rev H would pass it            |
| 24.17         | 85          | 2.40        | 71.0       | 0.060         | 3.06             | 85.2            | PASS       | Rev H would reject it          |
| 25.19         | 60          | 2.55        | 74.0       | 0.060         | 2.98             | 83.2            | FAIL SP    | Rev H would pass it            |
| 25.19         | 60          | 2.75        | 78.5       | 0.060         | 3.21             | 88.4            | PASS       | Power limit moves with the air |
| 24.64         | 72          | 2.67        | 73.9       | 0.105         | 3.26             | 86.0            | FAIL VIB   | Rev H would pass it            |

**Before first use.** (a) Check the shop barometer to ±0.05 inHg and the thermometer to ±1 °F against a calibrated reference, and add both to the January calibration list. They now decide whether a fan ships. (b) Restate each master fan card at standard air and compare corrected readings with it (WI-41 step 1.1; 0.03 in. w.c. and 1.0 W still apply). As-read values drift with the weather by more than those tolerances. (c) Reissue WI-41 to match.

**Timing.** Table 1 may be loaded as soon as this revision is signed. It must be in both stations before the first fan is tested on 1 July 2026.

##### 4. Quality objectives

Table 4. Quality objectives. FY26 is July 2025 to March 2026, restated on the Rev J definitions.

| **Measure**                                                            | **FY26 to date**                              | **FY27 objective**                                     | **Basis**                                                                                                                                                                                                                 |
|------------------------------------------------------------------------|-----------------------------------------------|--------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Shipped fans outside table 1 limits                                    | 0 (Rev H limits)                              | **0**                                                  | Station blocks shipment.                                                                                                                                                                                                  |
| Shipped fans outside the data sheet pressure or power limit, estimated | About 18,000 per million, nearly all on power | **1,000 per million or less**                          | About 180 expected at table 1 limits. About 1,000 if both stations are off in the wrong direction by the lab's own uncertainty.                                                                                           |
| Ppk, lower of pressure and power                                       | 0.67 (power). Pressure is 1.18                | **0.60 or better every quarter. 0.85 or better in Q4** | Power has run 0.64 to 0.69 by quarter since 2020. A speed tap 1% lower should give 0.90 or better on both (section 6). 1.33 is dropped: no tap setting reaches it, and fan-to-fan spread would have to fall by about 30%. |
| Fans over 0.10 in/s on attempt 1                                       | 6.6%                                          | **3.0% or less in Q4**                                 | It was 2.1% before the second wheel mold was released (ECN-0398, August 2022).                                                                                                                                            |
| First-pass yield                                                       | 99.1% on Rev H limits. 86.6% on Rev J limits  | **85% or better. 90% or better in Q4**                 | The fans have not changed; the test is stricter. Q4 needs either the lower tap or the wheel fix.                                                                                                                          |

##### 5. Reliability objectives

Table 5. Reliability objectives. They apply to fans built to Rev J. "Like fans" are fans already in the field with the Norcap capacitor and shipped at 0.10 in/s or less (30,299 fans).

| **Measure**                          | **Like fans, to March 2026**               | **FY27 objective** | **Basis**                                                                                                                                                                                                                             |
|--------------------------------------|--------------------------------------------|--------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Failed by 60 months                  | 3.9%. No worse than 4.1% at 90% confidence | **5.0% or less**   | Leaves room above what like fans have shown. It is also the level offered to Tri-Basin for clause C-4. All fans shipped since 2020, good and bad together, run at 6.9%.                                                               |
| Failed by 12 months                  | 0.2%                                       | **0.5% or less**   | Early warning. A 60-month result for FY27 fans will not exist until FY32.                                                                                                                                                             |
| Failed by 24 months                  | 0.6%                                       | **1.0% or less**   | Early warning. High-vibration fans show up here; their bearings start failing in year 1.                                                                                                                                              |
| Returned for any reason by 60 months | 6.4%. No worse than 6.6% at 90% confidence | **7.0% or less**   | Adds water damage, no fault found and freight damage.                                                                                                                                                                                 |
| Service life                         | No field data past 60 months               | **None set**       | The 15-year mean life in Rev H is withdrawn. A mean is the age when about half have failed. ALT-24 puts 10% of bearings failed at about 8 years (6 to 11), and 18% at 10 years (8% to 45%). Do not quote a service life to customers. |

**Report separately: Haiming capacitor fans** (R2303-0187 to R2401-0262, 5,286 shipped). 4.9% had a capacitor failure within 24 months, about 25 times the Norcap rate. About 560 more are expected before their warranties end. They are outside the objectives above so that they do not hide how current fans are doing.

**Why the warranty rate is dropped.** It divided failures of fans built over five years by units shipped this year, so it moved with fleet age and sales volume. It would read about 9% in FY27 from fans already in the field, whatever we build.

##### 6. Actions the objectives depend on

| **Action**                                                                                                                                                                                                               | **Who**               | **By**            |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------|-------------------|
| Trial the speed tap at 1% **below** today's setting on 100 consecutive fans. Accept if the corrected averages are 3.18 in. or more and 84.5 W or less. If accepted, move the line and confirm 12 fans at an outside lab. | M. Yazzie, D. Begay   | 31 July 2026      |
| In the same trial, for fans over 89.0 W with pressure to spare, try resetting the tap 1% down before swapping the motor and wheel.                                                                                       | M. Yazzie             | 31 July 2026      |
| Measure imbalance by wheel mold cavity. Mark cavity on the wheel and log it by serial. Quarantine cavity 2 if it is the source.                                                                                          | D. Begay              | 31 July 2026      |
| No new source of motor, bearing, capacitor or wheel ships on "form, fit and function" alone. Reliability Lab reviews life evidence first, and returns on the first 500 serials are reported monthly.                     | D. Begay, A. Drummond | From 1 July 2026  |
| Confirm airflow and sound ratings by type test. PS-160 lists 130 CFM nominal free air, but its own curve reaches zero pressure at 120 CFM, which is the limit.                                                           | D. Begay              | 30 September 2026 |

##### 7. Review

Quality reports tables 4 and 5 to the Vice President Operations each month; Ppk, the data sheet estimate and the 60-month figures each quarter. The standard is reissued every year before 1 July, or sooner if the data sheet, the motor, bearings, capacitor, wheel, speed tap or the EOL test changes. Once a year, 12 finished fans go to an outside AMCA 210 lab; if the average differs from our corrected readings by more than 0.03 in. w.c. or 0.7 W, stop and find out why. Workings: QS-12_RevJ_analysis_RM-160.xlsx.

##### 8. Revision history and approval

| **Rev** | **Date**     | **Change**                                                                                                                                                                                                                                              |
|---------|--------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| F       | 2023-06-22   | FY24 objectives                                                                                                                                                                                                                                         |
| G       | 2024-06-19   | FY25 objectives                                                                                                                                                                                                                                         |
| H       | 2025-06-24   | FY26 objectives. Service life added from ALT-24.                                                                                                                                                                                                        |
| J       | On signature | FY27 objectives. Pressure and power judged at standard air. Power limit 89.0 W and pressure limit 3.02 in., both corrected. Vibration limit 0.20 to 0.10 in/s. Warranty rate replaced by failed by 60 months. Ppk 1.33 and 15-year mean life withdrawn. |

Approved: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_

Monique Fisher, Vice President Operations
