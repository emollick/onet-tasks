# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Memo\_Missing\_Gas\_and\_Running\_Plan.docx

[Open the file](output/Memo_Missing_Gas_and_Running_Plan.docx) · Word document, 110 KB

**MEMO**

**To:** Betty Mendoza, Superintendent, River Hydrogen System  
**From:** Senior Plant Operator, relief, Scotlandville Station  
**Date:** Friday, 11 December 2026  
**Subject:** Full machines, the missing gas, and the running plan for 15 to 19 December

#### The answer

- **The missing gas is going to PHRF.** Their meter, FI-310, cannot read above about 19 MMscfd. They have been taking about 23.4 since the second train came up Monday. From 7 to 10 December, 12.4 MMscf went through unregistered. I see no line leak.

- **The machines are full for two reasons.** PHRF took 7.6 MMscfd more on Thursday than on 1 December. Another 4.8 is going round in a circle: PV-255 has not shut since the swap on 5 December.

- **B is failing and C is good.** B has a second-stage fault and will not last to the outage. C was taken off on a bad temperature reading. Please release C tonight if you can. B was at 487 psig interstage Thursday midnight, and I expect the 500 alarm about tonight.

- **Next week balances only on paper.** During the outage we have 68.5 MMscfd. True demand is 71.3 to 72.3, not the 67 to 68 Chris has. PHRF has to come down to its nominated 19.0 by 0400 Wednesday. Chris’s notice must reach them by **0400 Tuesday**. Nobody else is cut.

#### 1. Why the machines are full, and where the gas goes

| **MMscfd** | **PHRF, true** | **Round PV-255** | **CBR** | **RBA** | **Rack** | **Line pack, other** | **Station, FI-250** |
|------------|----------------|------------------|---------|---------|----------|----------------------|---------------------|
| Tue 1 Dec  | 14.7           | 0.7              | 37.7    | 8.6     | 1.3      | 0.1                  | 62.9                |
| Thu 10 Dec | 22.2           | 5.5              | 37.7    | 8.5     | 1.3      | 0.0                  | 75.2                |
| **Change** | **+7.6**       | **+4.8**         | **0.0** | **0.0** | **+0.1** | **-0.1**             | **+12.3**           |

**Missing gas:** Monday 2.5, Tuesday 2.5, Wednesday 3.8, Thursday 3.5 MMscf. FI-310’s DP sat at 100 inches, the top of its range, for 69 hours from Monday. In those hours the line was short 4.3 MMscfd on average. In all the other hours it averaged 0.05. Three times PHRF dropped back on scale, and each time the shortage stopped until they came up again. A leak would not do that.

(picture)

The pressure drop down the PHRF lateral, which does not use FI-310’s present reading, also gives 23.4. Miguel’s check was right, but it stopped at 100 inches and this flow needs about 150. Jack is right that demand is up, and all of it is PHRF. Tuan is right that B is falling off, but that has cost less than 1 MMscfd.

| **Pipeline demand, MMscfd** | **Average, 1 to 10 Dec** | **Average, 9 and 10 Dec** | **Peak hour**      | **Firm** | **Nominated, Tue 15** |
|-----------------------------|--------------------------|---------------------------|--------------------|----------|-----------------------|
| CBR                         | 37.5                     | 37.7                      | 39.0 (0500, 4 Dec) | 36.0     | 38.0                  |
| PHRF, true                  | 17.6                     | 22.2 (23.4 when steady)   | 24.1 (1100, 9 Dec) | 15.0     | 19.0                  |
| RBA                         | 8.3                      | 8.5                       | 8.9 (0800, 1 Dec)  | 9.0      | 8.5                   |

#### 2. Equipment

| **Item**                        | **What I find**                                                                | **Readings that say so**                                                                                                                                                                                                                         | **How sure**                                     |
|---------------------------------|--------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------|
| FI-310                          | Meter is sound. Range is too small for two trains.                             | DP flat at 100 inches for 69 of the last 87 hours. Miguel proved it accurate from 0 to 100.                                                                                                                                                      | Certain it is off scale. Rate good to about 0.3. |
| PV-255 spillback                | Passing 5.3 MMscfd with output and stem at 0, and growing 0.4 a day.           | Flow round the machines at 0% output was 0.1 before the 5 December swap, 3.4 the same day and 5.3 Thursday. The pipe below it was 78 F on a 39 F morning. Hydrogen warms when it is let down, so “no frost” proves nothing.                      | Very sure. Seat or linkage, I cannot tell.       |
| K-201B                          | Second stage is slipping gas back. Not the first-stage valves we had in March. | Interstage went from level with A on Monday to 49 psi above it Thursday, about 14 a day. Local gauge agrees. Second-stage discharge is 20 F hotter than it should be and the first stage is normal. Bad first-stage valves pull interstage down. | Sure of the stage. Valves or rings, not settled. |
| TI-233C                         | Reads 55 F high.                                                               | Went from 213 to 268 in an hour with the local dial at 214. It reads 103 now with the machine cold.                                                                                                                                              | Certain.                                         |
| K-201C                          | Sound.                                                                         | Full load on 4 December matched A and the acceptance sheet. Amps, interstage and vibration never moved, before or after the alarm.                                                                                                               | Very sure.                                       |
| Line                            | No leak seen.                                                                  | Balance closes whenever FI-310 is on scale. B1 and B2 have still not been patrolled. Under rule 6.5 we should finish that by Sunday.                                                                                                             | Sure, down to about 0.2 MMscfd.                  |
| A, HV-257, PV-116, other meters | Nothing wrong.                                                                 | A is on its acceptance figures. Pipes below HV-257 and PV-116 follow the weather. The other four meters balance.                                                                                                                                 | Very sure.                                       |

#### 3. Running plan

| **MMscfd, day average**           | **Tue 15** | **Wed 16**                | **Thu 17** | **Fri 18**              | **Sat 19**                         |
|-----------------------------------|------------|---------------------------|------------|-------------------------|------------------------------------|
| Machines at 100%                  | A and C    | A and C                   | A and C    | A and C                 | A and C                            |
| PV-255                            | Blocked in | In service from 0430      | In service | In service              | Blocked in from 0900               |
| By-product                        | 13.4       | 8.2                       | 6.5        | 8.1                     | 13.4                               |
| **HP-1 makes** (low to high)      | **58.1**   | **59.4** (55.1 to 62.0)   | **61.4**   | **59.6** (54.5 to 61.4) | **56.5** (54.0 to 58.1)            |
| CBR                               | 38.0       | 38.0                      | 39.0       | 39.0                    | 38.0                               |
| **PHRF**, true rate               | **23.4**   | **19.6** (19.0 from 0400) | **19.0**   | **19.0**                | **21.8** (19.0 to 0800, then 23.4) |
| RBA                               | 8.5        | 8.5                       | 8.5        | 8.5                     | 8.5                                |
| Rack, loads (one Delacroix Point) | 9          | 9                         | 9          | 9                       | 9                                  |
| PI-260 at midnight, psig          | 868        | 873                       | 870        | 846                     | 859                                |

- **Saturday:** clear the tag, check C’s blinds are out and TSH-234 is healthy. Start C, two hours at 50%, then load it as B comes down. PV-255 stays in auto. Watch TG-233C, not the board. B is then an emergency spare with a day or two left in it.

- **Monday 0700:** block PV-255 in so two machines can carry PHRF’s extra gas and lift the line from about 820 to 850. Put it back in service by 0430 Wednesday.

- **Wednesday:** HP-1 at about 55 at 0500, then up 1.5 an hour from 0530 to 62.0 by about 1000. By-product drops at 0600. Trim once the line is back at 860. **Friday:** HP-1 starts down at 1530 and by-product returns at 1800.

- **Hold PI-260 at 860, between 840 and 880.** That gives us 1.3 MMscf to spend and stays clear of the 900 alarm. Below about 802, FI-310 goes off scale again even at 19.0. On Thursday and Friday we have only 0.6 MMscfd to spare with HP-1 at 62.0.

- **PHRF release, Saturday 0800,** if by-product has been steady since 2200 Friday, the line is at 840 or better, and A and C are sound. If not, they stay at 19.0.

**If it does not go to plan**

| **If this happens**                                     | **We do this**                                                                                                                                                                                                                                                                                                     |
|---------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| PHRF is not on scale by 0500 Wednesday                  | Phone PHRF, then you. Left alone we lose 2.8 to 3.8 MMscfd, and PHRF falls below 680 psig about 1700 Wednesday. Give the 12-hour trailer notice at once. That saves only 1.1, so I would need your order to pinch PHRF at its meter station. The data book does not show what valve we have there. Please tell me. |
| By-product is lost altogether, or HP-1 cannot hold 62.0 | Sudden loss: phone first, confirm in writing. Trailers except Delacroix off (1.1), PHRF to 17 (2.0), PHRF to 15 (2.0, loses a train for 36 hours), then CBR toward 36 (2 to 3). Stop at the step that closes the gap. Losing all by-product Thursday is 5.9 short and takes every step.                            |
| Sulphur Bend comes back late                            | Stay as we are. 19.0 to PHRF and 61.4 from HP-1 balances for as long as needed.                                                                                                                                                                                                                                    |
| A or C trips                                            | The line has under an hour. Start B at once at 50% and phone the same steps down to CBR at 36. Call you, because firm gas would be next.                                                                                                                                                                           |
| B’s interstage reaches 520 before C is running          | Take B down before the relief lifts. Start C at 50% if it is released, and handle it as a trip.                                                                                                                                                                                                                    |
| Suction header goes over 230 with both at 100%          | PV-255 has got worse. Block it in with an operator on HV-257, but not across 0600 Wednesday or 1800 Friday.                                                                                                                                                                                                        |

#### 4. Notice to PHRF, for Chris to send

In writing, Saturday after the call. It must be in PHRF’s hands by **0400 Tuesday 15 December** (24 hours). They believe they are at 19 now, so “hold 19.0” would change nothing. CBR, RBA and the trailer customers need no notice. If you turn down approval 2 below, change the start to 0600 Monday 14 December and the end to “until further notice”.

[TABLE]

#### 5. What I need you to approve

1.  **Release K-201C now,** start it and take B off. Without C there is no plan: B reaches its 530 psig relief about Monday, and A alone moves about 37.

2.  **Block in PV-255 at HV-255A, in writing:** 15 minutes Sunday to prove it, 0700 Monday to 0430 Wednesday, and from 0900 Saturday 19. With it passing about 7 by then, two machines come up about 1 MMscfd short of carrying PHRF. An operator stands at HV-257 the whole time, which is an extra post on every shift. It will not be blocked in during a start, a stop, or the two by-product changes. The risk: that operator is then the only low-suction protection, and by-product tripped on us this Tuesday. If you would rather not, PHRF must be at 19.0 from 0600 Monday, and the notice must reach them by **0600 Sunday**.

3.  **The PHRF notice** in section 4.

4.  **Leave to phone the interruption steps** in the table above, in CS-117 order, on a sudden loss. Firm cuts stay with the Vice President.

#### 6. What the sheets cannot settle

**PHRF’s exact rate:** a 0 to 200 inch gauge across the FI-310 taps (I expect about 150), or PHRF’s own feed meters. **PV-255:** the 15-minute test; the header should fall about 20 psi. **B, valves or rings:** contact probe on the second-stage valve covers while it still runs. **PV-255 and B trends:** Friday’s readings, which I have not seen. The 12.4 MMscf was delivered but not metered, so Chris and Miguel will have to settle it with PHRF.

## RHS\_Balance\_and\_Plan\_Dec2026.xlsx

[Open the file](output/RHS_Balance_and_Plan_Dec2026.xlsx) · Excel workbook, 366 KB

**Sheet: Summary**

| River Hydrogen System: balance for 1 to 10 December and running plan for 15 to 19 December 2026 |   |   |   |   |
|---|---|---|---|---|
| Every figure on this page is a link to the working sheets. Volumes in MMscf at 14.696 psia and 60 deg F. Flows in MMscfd. |   |   |   |   |
| Answer | Value | Unit | Where worked | Assumptions and limits |
| Where the missing gas goes |   |   |   | Pressures are gauge. Historian DP and flow are hourly averages; pressures are spot on the hour. Hour-to-hour balance scatter is about 0.1 MMscfd when FI-310 is on scale. |
| Gas not registered by FI-310, 7 to 10 December | 12.4277 | MMscf | Daily balance, line 20 |   |
| Monday 7 December | 2.4978 | MMscf |   | PHRF corrected = FI-310 plus what is left over, only in hours the DP is at 100. The pressure drop along the lateral gives the same answer to 0.1. |
| Tuesday 8 December | 2.5403 | MMscf |   |   |
| Wednesday 9 December | 3.8429 | MMscf |   | One kg of hydrogen = 415.0 scf at base conditions. Next week uses Chris's 335 kg a load. The ten days averaged 337. |
| Thursday 10 December | 3.5468 | MMscf |   |   |
| Left over in hours FI-310 is at 100 in | 4.3227 | MMscfd | Missing gas, part 1 | Machine capacity is the March 2021 acceptance figure scaled by absolute suction pressure and temperature. It matches FI-250 within half a MMscfd through the ten days. |
| Left over in all other hours | 0.047 | MMscfd |   |   |
| PHRF true steady rate | 23.4 | MMscfd | Missing gas, part 2 | PV-255 leakage is carried forward on a straight line. If it stops growing, the plan has more room, not less. |
| PHRF over its 19.0 nomination | 4.4 | MMscfd |   |   |
| Why the machines are full |   |   |   | Next week starts from PI-260 = 850 at midnight Monday ("Plan hourly" C4), after packing the line on Monday. One MMscf of pack is about 104 psi. |
| Station discharge up, 1 to 10 December | 12.3208 | MMscfd | Compressors, part 1 |   |
| of which PHRF second train | 7.5685 | MMscfd |   | The sheets stop at midnight on 10 December. Nothing here knows what happened on the 11th. |
| of which gas going round through PV-255 | 4.8442 | MMscfd |   |   |
| PV-255 passing at 0% output, 10 December | 5.34 | MMscfd | Compressors, part 2 | Blue = typed from a source or set by the plan. Black = formula. |
| growing by | 0.401 | MMscfd per day | Compressors, part 3 |   |
| K-201B interstage above A, end of 10 December | 49 | psi | Compressors, part 2 |   |
| reaches the 500 psig alarm about | 2026-12-12 00:51 |   | Compressors, part 3 |   |
| reaches the 530 psig relief about | 2026-12-14 02:38 |   |   |   |
| TI-233C reads high by | 55 | deg F | Compressors, part 4 |   |
| The week ahead |   |   |   |   |
| Shortage, 0600 Wed to 1800 Fri, if PHRF is left alone | 8.8282 | MMscf | If it slips, part 1 |   |
| first customer below minimum pressure | 2026-12-16 17:00 |   |   |   |
| Spare Thursday and Friday with PHRF at 19.0, HP-1 at 62.0 | 0.5687 | MMscfd | Plan, line 41 |   |
| What is on each sheet |   |   |   |   |
| Daily balance | What came in, what each customer took, rack, flare, line pack and what is left over |   |   |   |
| Customers | Average and peak-hour demand, CBR, PHRF and RBA |   |   |   |
| Missing gas | Proof that the shortage is FI-310, and what PHRF is really taking |   |   |   |
| Compressors | Spillback, interstage, temperatures, skin temperatures and trends |   |   |   |
| Plan | Daily running plan, 15 to 19 December |   |   |   |
| Plan hourly | The hours behind the plan. Blue cells can be changed |   |   |   |
| If it slips | What each interruption step frees up, and the failure cases |   |   |   |
| Inputs, Hourly, K201 log, Rack tickets, Round sheets | Source readings and constants |   |   |   |

**Sheet: Daily balance**

| Product demand and disposition by day |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Operating day midnight to midnight. A day's average rate in MMscfd is the same number as that day's MMscf. |   |   |   |   |   |   |   |   |   |   |   |   |
| MMscf per day | 2026-12-01 | 2026-12-02 | 2026-12-03 | 2026-12-04 | 2026-12-05 | 2026-12-06 | 2026-12-07 | 2026-12-08 | 2026-12-09 | 2026-12-10 | 10-day total | Since 7 Dec |
| What came in |   |   |   |   |   |   |   |   |   |   |   |   |
| HP-1 product, FI-110 | 48.9379 | 49.0396 | 47.3508 | 49.2133 | 48.6479 | 50.0346 | 55.5162 | 58.9433 | 56.6163 | 56.4412 | 520.741 | 227.517 |
| Sulphur Bend by-product, FI-120 | 13.4854 | 13.4575 | 13.4138 | 13.4108 | 13.4933 | 13.3329 | 13.3371 | 8.7446 | 13.4321 | 13.4608 | 129.568 | 48.9746 |
| Total in | 62.4233 | 62.4971 | 60.7646 | 62.6242 | 62.1412 | 63.3675 | 68.8533 | 67.6879 | 70.0483 | 69.9021 | 650.31 | 276.492 |
| Where it went, as metered |   |   |   |   |   |   |   |   |   |   |   |   |
| CBR, FI-410 | 37.6925 | 37.7567 | 35.9833 | 37.9354 | 37.6475 | 37.7471 | 37.6679 | 37.5646 | 37.7979 | 37.6742 | 375.467 | 150.705 |
| PHRF, FI-310 as metered | 14.6721 | 14.7558 | 14.8121 | 14.7517 | 14.8008 | 16.7638 | 18.4917 | 17.6938 | 18.3975 | 18.6938 | 163.833 | 73.2767 |
| RBA, FI-420 | 8.5567 | 8.39 | 8.3971 | 8.3754 | 8.4417 | 7.6833 | 8.1192 | 8.5433 | 8.4171 | 8.5108 | 83.4346 | 33.5904 |
| Trailer rack, tickets | 1.2683 | 1.4115 | 1.2691 | 1.2799 | 0.8545 | 0.8333 | 1.2455 | 1.1106 | 1.4198 | 1.3442 | 12.0366 | 5.12 |
| Flare, FI-115 (includes purge) | 0.0996 | 0.1013 | 0.0983 | 0.1013 | 0.3608 | 0.3412 | 0.5608 | 0.1 | 0.1142 | 0.1017 | 1.9792 | 0.8767 |
| Packing vents, not metered | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 | 0.8 | 0.32 |
| Into line pack (+) or out of it (-) | 0.0349 | -0.0623 | 0.0493 | 0.0591 | -0.1159 | -0.105 | 0.1699 | 0.0322 | -0.0155 | -0.0503 | -0.0035 | 0.1362 |
| Total accounted for | 62.404 | 62.4329 | 60.6893 | 62.5828 | 62.0695 | 63.3438 | 66.3349 | 65.1244 | 66.2109 | 66.3544 | 637.547 | 264.025 |
| Left over (in less accounted for) | 0.0193 | 0.0642 | 0.0753 | 0.0414 | 0.0718 | 0.0237 | 2.5184 | 2.5635 | 3.8374 | 3.5477 | 12.7627 | 12.4671 |
| Corrected for FI-310 at top of range |   |   |   |   |   |   |   |   |   |   |   |   |
| PHRF gas not registered by FI-310 | 0 | 0 | 0 | 0 | 0 | 0 | 2.4978 | 2.5403 | 3.8429 | 3.5468 | 12.4277 | 12.4277 |
| PHRF, corrected | 14.6721 | 14.7558 | 14.8121 | 14.7517 | 14.8008 | 16.7638 | 20.9894 | 20.234 | 22.2404 | 22.2406 | 176.261 | 85.7044 |
| Left over after correction | 0.0193 | 0.0642 | 0.0753 | 0.0414 | 0.0718 | 0.0237 | 0.0206 | 0.0232 | -0.0054 | 0.0009 | 0.335 | 0.0393 |
| Total customer demand, corrected (three customers + rack) | 62.1895 | 62.314 | 60.4616 | 62.3424 | 61.7445 | 63.0275 | 68.022 | 67.4525 | 69.8751 | 69.7698 | 647.199 | 275.119 |
| Supporting readings |   |   |   |   |   |   |   |   |   |   |   |   |
| Hours FI-310 DP was at 100 inH2O | 0 | 0 | 0 | 0 | 0 | 0 | 15 | 15 | 19 | 20 | 69 | 69 |
| Rack loads | 9 | 10 | 9 | 9 | 6 | 6 | 9 | 8 | 10 | 10 | 86 | 37 |
| Rack, kg | 3056 | 3401 | 3058 | 3084 | 2059 | 2008 | 3001 | 2676 | 3421 | 3239 | 29003 | 12337 |
| Flared above purge, MMscf | -0.0004 | 0.0013 | -0.0017 | 0.0013 | 0.2608 | 0.2412 | 0.4608 | 0 | 0.0142 | 0.0017 | 0.9792 | 0.4767 |
| Line pack at midnight, end of day, MMscf | 8.1085 | 8.0462 | 8.0955 | 8.1547 | 8.0388 | 7.9338 | 8.1037 | 8.1359 | 8.1204 | 8.0701 |   |   |
| PI-260 at midnight, end of day, psig | 823.8 | 817 | 822.6 | 828.6 | 816.2 | 806.2 | 825.1 | 828.3 | 826.8 | 821.6 |   |   |
| Lowest PI-260 in the day, psig | 802.5 | 803.7 | 808.1 | 808.7 | 802.5 | 801 | 783.7 | 718.4 | 758.4 | 804.4 |   |   |
| Highest PI-260 in the day, psig | 833.5 | 833.3 | 833.1 | 833.3 | 833.2 | 834.3 | 829.2 | 850 | 876.6 | 866.3 |   |   |
| Station discharge, FI-250 | 62.9208 | 62.9042 | 62.6458 | 66.7083 | 65.1458 | 66.7083 | 72.4333 | 73.7125 | 75.3917 | 75.2417 |   |   |
| Going round the spillback (not demand) | 0.6771 | 0.5883 | 2.0596 | 4.2654 | 3.4454 | 3.7621 | 4.2208 | 6.2046 | 5.5375 | 5.5213 |   |   |
| Shift log hand balance, short |   |   |   |   |   |   | 2.5 | 2.6 | 3.8 | 3.5 |   |   |
| Line pack uses the segment sizes, 66 F ground temperature and Z = 1 + 0.000042 P from the data book, with the usual mean pressure 2/3 x (P1 + P2 - P1 x P2 / (P1 + P2)). Vents are 0.04 per running unit. The spillback goes from the discharge back to the suction header, so it loads the machines but … |   |   |   |   |   |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Customers**

| Average and peak-hour demand, pipeline customers |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Peak hour is the highest hourly average. PHRF is shown as metered and as corrected for the hours FI-310 was at top of range. |   |   |   |   |   |   |   |   |   |   |
| Averages and peaks, MMscfd |   |   |   |   |   |   |   |   |   |   |
| Customer | Average, 1 to 10 Dec | Average, 1 to 5 Dec | Average, 9 and 10 Dec | Peak hour | Peak hour ending | Firm | Nominated next week | Ceiling | Average 9-10 Dec over nomination |   |
| CBR, FI-410 | 37.5467 | 37.4031 | 37.736 | 38.98 | 2026-12-04 05:00 | 36 | 38 | 42 | -0.264 |   |
| PHRF, as metered (do not use after 7 Dec) | 16.3833 | 14.7585 | 18.5456 | 19.62 | 2026-12-10 17:00 | 15 | 19 | 24 | -0.4544 |   |
| PHRF, corrected | 17.6261 | 14.7585 | 22.2405 | 24.1216 | 2026-12-09 11:00 | 15 | 19 | 24 | 3.2405 |   |
| RBA, FI-420 | 8.3435 | 8.4322 | 8.464 | 8.89 | 2026-12-01 08:00 | 9 | 8.5 | 9 | -0.036 |   |
| PHRF steady rate with two trains (used in the plan) | 23.4 |   |   |   |   |   |   |   |   |   |
| PHRF steady rate over its nomination | 4.4 |   |   |   |   |   |   |   |   |   |
| The 9-10 December PHRF average is below the steady rate because PHRF dropped to about 17 for a guard-bed switch (9 Dec, 0200 to 0700) and a filter change (10 Dec, 1300 to 1700). |   |   |   |   |   |   |   |   |   |   |
| Daily average, MMscfd |   |   |   |   |   |   |   |   |   |   |
| Customer | 2026-12-01 | 2026-12-02 | 2026-12-03 | 2026-12-04 | 2026-12-05 | 2026-12-06 | 2026-12-07 | 2026-12-08 | 2026-12-09 | 2026-12-10 |
| CBR, FI-410 | 37.6925 | 37.7567 | 35.9833 | 37.9354 | 37.6475 | 37.7471 | 37.6679 | 37.5646 | 37.7979 | 37.6742 |
| PHRF, as metered | 14.6721 | 14.7558 | 14.8121 | 14.7517 | 14.8008 | 16.7638 | 18.4917 | 17.6938 | 18.3975 | 18.6938 |
| PHRF, corrected | 14.6721 | 14.7558 | 14.8121 | 14.7517 | 14.8008 | 16.7638 | 20.9894 | 20.234 | 22.2404 | 22.2406 |
| RBA, FI-420 | 8.5567 | 8.39 | 8.3971 | 8.3754 | 8.4417 | 7.6833 | 8.1192 | 8.5433 | 8.4171 | 8.5108 |
| Peak hour each day, MMscfd |   |   |   |   |   |   |   |   |   |   |
| Customer | 2026-12-01 | 2026-12-02 | 2026-12-03 | 2026-12-04 | 2026-12-05 | 2026-12-06 | 2026-12-07 | 2026-12-08 | 2026-12-09 | 2026-12-10 |
| CBR, FI-410 | 38.4 | 38.23 | 38.15 | 38.98 | 38.1 | 38.52 | 38.33 | 38.36 | 38.57 | 38.57 |
| PHRF, as metered | 14.91 | 15.03 | 15.09 | 15.2 | 15.1 | 18.12 | 19.15 | 19.56 | 19.57 | 19.62 |
| PHRF, corrected | 14.91 | 15.03 | 15.09 | 15.2 | 15.1 | 18.12 | 23.8774 | 23.7928 | 24.1216 | 23.8661 |
| RBA, FI-420 | 8.89 | 8.54 | 8.63 | 8.62 | 8.73 | 7.83 | 8.5 | 8.78 | 8.52 | 8.72 |

(1 chart on this sheet)

**Sheet: Missing gas**

| Where the missing gas goes: FI-310 at top of range |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| The balance is short only in the hours the FI-310 DP reads 100 inH2O. It closes as soon as PHRF is back on scale. |   |   |   |   |   |   |   |   |   |   |   |
| 1. Hour by hour, the shortage comes and goes with FI-310 at top of range |   |   |   |   |   |   |   |   |   |   |   |
|   | 2026-12-01 | 2026-12-02 | 2026-12-03 | 2026-12-04 | 2026-12-05 | 2026-12-06 | 2026-12-07 | 2026-12-08 | 2026-12-09 | 2026-12-10 | All |
| Hours at 100 inH2O | 0 | 0 | 0 | 0 | 0 | 0 | 15 | 15 | 19 | 20 | 69 |
| Left over in those hours, MMscfd | - | - | - | - | - | - | 3.9964 | 4.0644 | 4.8541 | 4.2562 | 4.3227 |
| Left over in all other hours, MMscfd | 0.0193 | 0.0642 | 0.0753 | 0.0414 | 0.0718 | 0.0237 | 0.055 | 0.0619 | -0.026 | 0.0054 | 0.047 |
| Gas not registered, MMscf | 0 | 0 | 0 | 0 | 0 | 0 | 2.4978 | 2.5403 | 3.8429 | 3.5468 | 12.4277 |
| A hole in the pipe would not stop leaking each time PHRF cut its rate. The other hours on 8, 9 and 10 December close with the same line at the same or higher pressure, so the line is not losing gas that I can see. The balance cannot see a leak smaller than about 0.1 to 0.2 MMscfd. |   |   |   |   |   |   |   |   |   |   |   |
| 2. What PHRF is really taking: two methods |   |   |   |   |   |   |   |   |   |   |   |
| Lateral constant K, from 1 to 6 Dec with FI-310 on scale | 0.0936 |   |   |   |   |   |   |   |   |   |   |
| Lateral method against FI-310, 9 hours on scale 7 Dec, average error | 0.0322 |   |   |   |   |   |   |   |   |   |   |
| Same test at about 15 MMscfd, 1 to 5 Dec | 0.0009 |   |   |   |   |   |   |   |   |   |   |
| Steady hours used (at 100 in, pack moving &lt; 2 MMscfd, from 1200 7 Dec) | 45 |   |   |   |   |   |   |   |   |   |   |
| Method 1: FI-310 plus what is left over, MMscfd | 23.4579 |   |   |   |   |   |   |   |   |   |   |
| Method 2: pressure drop VS-2 to PHRF, MMscfd | 23.3995 |   |   |   |   |   |   |   |   |   |   |
| FI-310 reading in the same hours, MMscfd | 18.9816 |   |   |   |   |   |   |   |   |   |   |
| PHRF steady rate used in the plan, MMscfd | 23.4 |   |   |   |   |   |   |   |   |   |   |
| PI-310 in the same hours, psig | 768.973 |   |   |   |   |   |   |   |   |   |   |
| DP that rate makes across the FI-310 plate, inH2O (range is 100) | 151.984 |   |   |   |   |   |   |   |   |   |   |
| Most FI-310 can show at that pressure, MMscfd | 18.9809 |   |   |   |   |   |   |   |   |   |   |
| Lowest PI-310 / PI-260 at which 19.0 is still on scale, psig | 770.553 | 802.317 |   |   |   |   |   |   |   |   |   |
| To settle the number: put a 0 to 200 inH2O gauge across the FI-310 taps. I expect about the DP in B22. PHRF's own feed meters would do it as well. Miguel's check is sound: the transmitter is right at every point up to 100 inches. It was never asked to read more than 100. |   |   |   |   |   |   |   |   |   |   |   |
| 3. The three times PHRF came back on scale |   |   |   |   |   |   |   |   |   |   |   |
| Episode | From | To | FI-310 DP, avg | FI-310, avg | Left over, avg | Left over, 6 h before |   |   |   |   |   |
| 8 Dec: PHRF cut back after the by-product trip | 2026-12-08 07:00 | 2026-12-08 15:00 | 70.3111 | 15.55 | 0.0619 | 4.406 |   |   |   |   |   |
| 9 Dec: guard-bed switch | 2026-12-09 02:00 | 2026-12-09 06:00 | 72.7 | 16.942 | -0.026 | 4.5141 |   |   |   |   |   |
| 10 Dec: filter change | 2026-12-10 13:00 | 2026-12-10 16:00 | 71.2 | 16.65 | 0.0054 | 4.6084 |   |   |   |   |   |
| 4. Meter arithmetic check |   |   |   |   |   |   |   |   |   |   |   |
| Largest difference, recomputed less historian, all five meters, MMscfd | 0.005 |   |   |   |   |   |   |   |   |   |   |
| The flow computers are doing their sums correctly. The wrong input is the DP, which stops at 100. |   |   |   |   |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Compressors**

| Compressor and station readings relied on |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Worked from the K-201 log, the historian and the outside round sheets. |   |   |   |   |   |   |   |   |   |   |   |
| 1. Why the machines are full: 1 December against 10 December, MMscfd |   |   |   |   |   |   |   |   |   |   |   |
|   | 1 Dec | 10 Dec | Change |   |   |   |   |   |   |   |   |
| CBR | 37.6925 | 37.6742 | -0.0183 |   |   |   |   |   |   |   |   |
| PHRF, corrected | 14.6721 | 22.2406 | 7.5685 |   |   |   |   |   |   |   |   |
| RBA | 8.5567 | 8.5108 | -0.0458 |   |   |   |   |   |   |   |   |
| Rack | 1.2683 | 1.3442 | 0.0759 |   |   |   |   |   |   |   |   |
| Into line pack and left over | 0.0542 | -0.0494 | -0.1036 |   |   |   |   |   |   |   |   |
| Going round the spillback | 0.6771 | 5.5213 | 4.8442 |   |   |   |   |   |   |   |   |
| Sum | 62.9208 | 75.2417 | 12.3208 |   |   |   |   |   |   |   |   |
| Station discharge, FI-250, as logged | 62.9208 | 75.2417 | 12.3208 |   |   |   |   |   |   |   |   |
| 2. Day by day |   |   |   |   |   |   |   |   |   |   |   |
|   | 2026-12-01 | 2026-12-02 | 2026-12-03 | 2026-12-04 | 2026-12-05 | 2026-12-06 | 2026-12-07 | 2026-12-08 | 2026-12-09 | 2026-12-10 |   |
| Spillback flow with PV-255 output at 0%, MMscfd | 0.1963 | 0.1358 | 0.0475 | 0.1267 | 3.3571 | 3.7621 | 4.2208 | 4.5631 | 5.0211 | 5.34 |   |
| Hours PV-255 output at 0% in that average | 8 | 12 | 4 | 6 | 17 | 24 | 24 | 16 | 19 | 21 |   |
| Suction header, PIC-255, psig | 210.542 | 210.75 | 210.167 | 210.542 | 219.083 | 224.667 | 227.125 | 217.667 | 220.125 | 219.5 |   |
| Cooling water supply, deg F | 72.375 | 72.875 | 73.1667 | 74.125 | 73.875 | 73.9583 | 74.1667 | 72.9583 | 64.25 | 61.6667 |   |
| A interstage, PI-251A, psig, last reading of day | 420 | 420 | 419 | 418 | 434 | 451 | 436 | 438 | 434 | 438 |   |
| B interstage, PI-251B, psig, last reading of day | 419 | down | down | down | 432 | 452 | 441 | 458 | 468 | 487 |   |
| B above A, psi | -1 |   |   |   | -2 | 1 | 5 | 20 | 34 | 49 |   |
| A first stage discharge above ideal, deg F | 5.4537 | 5.1991 | 5.4984 | 5.5545 | 4.9984 | 5.2153 | 5.5326 | 5.4601 | 5.4371 | 5.2911 |   |
| B first stage discharge above ideal, deg F | 5.3957 | 5.3047 | - | - | 5.2805 | 5.3198 | 5.6939 | 5.7736 | 5.6786 | 6.1399 |   |
| A second stage discharge above ideal, deg F | 5.372 | 5.3679 | 5.4687 | 5.5682 | 5.2649 | 5.1127 | 4.5663 | 4.8243 | 4.8309 | 5.0845 |   |
| B second stage discharge above ideal, deg F | 4.6609 | 4.3166 | - | - | 4.2971 | 3.9312 | 3.9999 | 8.3737 | 13.9379 | 19.5343 |   |
| Rated capacity at header pressure less FI-250, MMscfd | -0.1891 | -0.2008 | -0.1239 | -0.1788 | -0.2889 | -0.3015 | -0.388 | -0.1439 | 0.1508 | 0.4807 |   |
| Ideal = discharge temperature for the suction temperature and pressure ratio with no losses. Both stages of A and the first stage of B sit a steady 4 to 7 degrees above it. B's second stage has gone from about 4 to about 19 above. High interstage and a hot second stage together mean gas is slipping … |   |   |   |   |   |   |   |   |   |   |   |
| 3. Trends carried forward |   |   |   |   |   |   |   |   |   |   |   |
| Spillback (PV-255 passing) | Per day |   | 2026-12-11 | 2026-12-12 | 2026-12-13 | 2026-12-14 | 2026-12-15 | 2026-12-16 | 2026-12-17 | 2026-12-18 | 2026-12-19 |
| Straight-line fit, daily averages 5 to 10 Dec, MMscfd | 0.401 |   | 5.7807 | 6.1817 | 6.5827 | 6.9837 | 7.3846 | 7.7856 | 8.1866 | 8.5875 | 8.9885 |
| B interstage above A, psi per day (hourly fit from 1300 7 Dec) | 14.4627 |   |   |   |   |   |   |   |   |   |   |
| A interstage with header near 222 and warm cooling water, psig | 436.938 |   |   |   |   |   |   |   |   |   |   |
| B reaches 500 psig alarm about | 2026-12-12 00:51 |   |   |   |   |   |   |   |   |   |   |
| B reaches 530 psig relief (PSV-252) about | 2026-12-14 02:38 |   |   |   |   |   |   |   |   |   |   |
| Same, if the header is held down at 210 | 2026-12-15 10:04 |   |   |   |   |   |   |   |   |   |   |
| Straight lines through four to six days of readings. Good to about a day either way for B. The alarm can come in sooner any time the header rides up, because interstage follows the header by about 1.5 psi per psi. |   |   |   |   |   |   |   |   |   |   |   |
| 4. TI-233C reads about 55 high. K-201C is sound |   |   |   |   |   |   |   |   |   |   |   |
| Reading | 4 Dec 0400 | 5 Dec 0100 | 5 Dec 0200 | 5 Dec 0400 | 5 Dec 1600 | 7 Dec 1600 | 9 Dec 1600 | 10 Dec 1600 |   |   |   |
| C load, % | 75 | 75 | 75 | 75 | 0 | 0 | 0 | 0 |   |   |   |
| Board, TI-233C second stage, deg F | 213 | 213 | 268 | 269 | 132 | 131 | 110 | 106 |   |   |   |
| Local dial, TG-233C, round sheet, deg F | 212 | no round | no round | 214 | 78 | 78 | 56 | 54 |   |   |   |
| Board above local dial, deg F | 1 |   |   | 55 | 54 | 53 | 54 | 52 |   |   |   |
| C interstage, psig | 418 | 418 | 418 | 418 | 0 | 0 | 0 | 0 |   |   |   |
| C motor amps | 287 | 283 | 286 | 284 | 0 | 0 | 0 | 0 |   |   |   |
| A second stage, TI-233A, same hour | 212 | 215 | 214 | 214 | 209 | 202 | 182 | 204 |   |   |   |
| Average TI-233C less TI-231C, C cold, 7 to 10 Dec, deg F | 53.9062 |   |   |   |   |   |   |   |   |   |   |
| Load check 4 Dec, A and C at 100%: FI-250 less rated, MMscfd | 0.2137 |   |   |   |   |   |   |   |   |   |   |
| The board jumped 55 degrees in one hour with amps, interstage, vibration and the local dial all unchanged. It still reads about 55 above the first stage with the machine cold and bled. A machine standing at 50 F cannot have a 105 F discharge. |   |   |   |   |   |   |   |   |   |   |   |
| 5. Which valve is passing: skin temperatures from the round sheets, deg F |   |   |   |   |   |   |   |   |   |   |   |
| Reading | 2 Dec 1600 | 5 Dec 1600 | 7 Dec 1600 | 9 Dec 1600 | 10 Dec 0400 |   |   |   |   |   |   |
| PV-255 stem indicator | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |
| Spillback line, skin, upstream of PV-255 | 88 | 89 | 90 | 78 | 75 |   |   |   |   |   |   |
| Spillback line, skin, downstream of PV-255 | 74 | 92 | 92 | 81 | 78 |   |   |   |   |   |   |
| Bypass, skin, downstream of HV-257 | 72 | 77 | 76 | 53 | 41 |   |   |   |   |   |   |
| Flare line, skin, downstream of PV-116 | 72 | 78 | 76 | 53 | 40 |   |   |   |   |   |   |
| Ambient | 71 | 76 | 75 | 53 | 39 |   |   |   |   |   |   |
| Spillback downstream above ambient, deg F | 3 | 16 | 17 | 28 | 39 |   |   |   |   |   |   |
| 2 December is the valve truly shut: downstream pipe near ambient. Since 5 December it has been about as warm as the gas, with the stem at 0. Hydrogen at these temperatures WARMS a degree or three when it is let down, so "not cold, no frost" does not mean the valve is tight. HV-257 and PV-116 … |   |   |   |   |   |   |   |   |   |   |   |

(2 charts on this sheet)

**Sheet: Plan**

| Daily running plan, Tuesday 15 to Saturday 19 December 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Daily figures are averages of the hour-by-hour sheet "Plan hourly". Change the blue cells there or on Inputs and this page follows. |   |   |   |   |   |
|   | 2026-12-15 | 2026-12-16 | 2026-12-17 | 2026-12-18 | 2026-12-19 |
| Machines |   |   |   |   |   |
| Running at 100% | A and C | A and C | A and C | A and C | A and C |
| K-201B | Down. Emergency spare only | Down. Emergency spare only | Down. Emergency spare only | Down. Emergency spare only | Down. Emergency spare only |
| PV-255 | Blocked in at HV-255A, operator at HV-257 (with your approval) | Back in service and in auto by 0430. Stays in service | In service all day | In service all day | In service to 0900, then blocked in, operator at HV-257 (with your approval) |
| Suction header expected, psig (low) | 210.743 | 210 | 225.242 | 217.026 | 210 |
| Suction header expected, psig (high) | 210.743 | 226.187 | 225.242 | 229.354 | 228.725 |
| Supply, MMscfd, day average |   |   |   |   |   |
| HP-1 makes | 58.1 | 59.4 | 61.4 | 59.6167 | 56.5042 |
| HP-1 low / high in the day | 58.1 to 58.1 | 55.1 to 62.0 | 61.4 to 61.4 | 54.5 to 61.4 | 54.0 to 58.1 |
| By-product | 13.4 | 8.225 | 6.5 | 8.0833 | 13.4 |
| Total in | 71.5 | 67.625 | 67.9 | 67.7 | 69.9042 |
| Deliveries, MMscfd, day average |   |   |   |   |   |
| CBR | 38 | 38 | 39 | 39 | 38 |
| PHRF (true rate, not the pegged meter) | 23.4 | 19.6417 | 19 | 19 | 21.8417 |
| RBA | 8.5 | 8.5 | 8.5 | 8.5 | 8.5 |
| Rack, loads (one is Delacroix Point) | 9 | 9 | 9 | 9 | 9 |
| Rack, MMscf | 1.2513 | 1.2513 | 1.2513 | 1.2513 | 1.2513 |
| Flare purge and packing vents | 0.18 | 0.18 | 0.18 | 0.18 | 0.18 |
| Total out | 71.3313 | 67.5729 | 67.9313 | 67.9313 | 69.7729 |
| To (+) or from (-) line pack, MMscf | 0.1687 | 0.0521 | -0.0313 | -0.2313 | 0.1312 |
| PHRF limit for the day | No cut. Overrun carried | 19.0 from 0400 | 19.0 | 19.0 | 19.0 to 0800, then released if conditions are met |
| Line, PI-260 plant outlet, psig |   |   |   |   |   |
| Expected low | 850.733 | 851.165 | 869.764 | 842.417 | 847.685 |
| Expected high | 867.595 | 881.553 | 872.889 | 869.628 | 861.941 |
| Expected at midnight | 867.595 | 873.025 | 869.764 | 845.648 | 859.333 |
| Hold | 860 (840 to 880) | 860 (840 to 880) | 860 (840 to 880) | 860 (840 to 880) | 860 (840 to 880) |
| FI-310 DP with PHRF at 19.0, highest, inH2O | 94.0235 | 93.9734 | 91.8704 | 94.9973 | 94.378 |
| By the clock |   |   |   |   |   |
| What happens when | HP-1 near 58. Top the line off to about 865 by midnight.<br>PHRF notice must already be in their hands: last time is 0400.<br>1800: confirm by phone that PHRF will start down at 0300. | 0200: HP-1 starts down to about 55.<br>0300: PHRF starts down; at 19.0 by 0400 and FI-310 back on scale.<br>0430: HV-255A open, PV-255 in auto.<br>0530: HP-1 starts up 1.5 an hour.<br>0600: by-product drops to 6.5.<br>About 1000: HP-1 at 62.0. Trim to about 60.4 when the line is back at 860. | CBR up to 39.0.<br>HP-1 about 61.4, 62.0 if the line slips.<br>Every hour: PI-260, header, FI-310 DP, C local dials. | 0000 to 1530: steady as Thursday.<br>1530: HP-1 starts down 1.5 an hour.<br>1800: by-product starts back to 13.4.<br>By 2100: HP-1 about 54.5.<br>PHRF stays at 19.0 overnight. | 0800: release PHRF if by-product has been steady since 2200, PI-260 is 840 or better, and A and C are sound.<br>0800: HP-1 up 1.5 an hour to about 58.<br>0900: PV-255 blocked in again. |
| Getting ready, Saturday 12 to Monday 14 December |   |   |   |   |   |
| Saturday, as soon as you release C | Tag off, confirm blinds were never hung or are out, TSH-234 healthy. Start C, two hours at 50%, local gauges every 15 minutes, PV-255 in auto. Load C to 100 as B comes down. Stop and bleed B. Use TG-233C, not TI-233C. |   |   |   |   |
| Sunday, daylight | Prove PV-255: operator at HV-257, HV-255A shut 15 minutes. Expect the header to fall about 20 psi at the same load and supply. Then open up again. |   |   |   |   |
| Monday 0700 | Block PV-255 in, operator at HV-257 round the clock to 0430 Wednesday. HP-1 to about 60 to bring the line from about 820 to 850 by midnight, then back to about 58. |   |   |   |   |
| Room for error |   |   |   |   |   |
| Spare supply, HP-1 at 62.0, PHRF at 19.0, MMscfd | 8.4687 | 1.5687 | 0.5687 | 0.5687 | 8.4687 |
| Same, if PHRF stays at its present rate | 4.0687 | -2.8313 | -3.8313 | -3.8313 | 4.0687 |
| Two units at 100%, 230 psig header, less spillback, less demand with PHRF at present rate (PV-255 in service) | -1.124 | -1.525 | -2.9259 | -3.3269 | -2.7279 |
| Same, PHRF at 19.0 | 3.276 | 2.875 | 1.4741 | 1.0731 | 1.6721 |
| Line 42 is why PHRF has to come down from Wednesday to Friday. Line 43 is why PV-255 has to be blocked in on Monday, Tuesday and from Saturday if PHRF is to have its extra gas: with it passing, two machines cannot move all the gas. Line 44 is why it can stay in service during the outage. |   |   |   |   |   |

**Sheet: Plan hourly**

| Hour-by-hour plan and line pack, 15 to 19 December |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue = set by the plan. Hour ENDING at the time shown. Left block is the plan; right block is what happens if PHRF stays where it is. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Start PI-260, psig |   | 850 | psi per MMscf of pack |   |   | 104.278 | intercept | -21.3412 |   | PI-260 less PI-301 |   | 5.9479 | PI-260 less PI-410 |   | 12.4146 |
| Hour ending | Day | HP-1 | By-product | Total in | CBR | PHRF | RBA | Rack | Purge + vents | Net to line pack | Line pack, MMscf | PI-260, psig | PI-310, psig | FI-310 DP, inH2O | PV-255 in service? 1/0 |
| 2026-12-15 01:00 | 2026-12-15 | 58.1 | 13.4 | 71.5 | 38 | 23.4 | 8.5 | 1.2513 | 0.18 | 0.1687 | 8.363 | 850.733 | 807.617 | 144.842 | 0 |
| 2026-12-15 02:00 | 2026-12-15 | 58.1 | 13.4 | 71.5 | 38 | 23.4 | 8.5 | 1.2513 | 0.18 | 0.1687 | 8.37 | 851.466 | 808.384 | 144.707 | 0 |
| 2026-12-15 03:00 | 2026-12-15 | 58.1 | 13.4 | 71.5 | 38 | 23.4 | 8.5 | 1.2513 | 0.18 | 0.1687 | 8.377 | 852.199 | 809.15 | 144.573 | 0 |
| 2026-12-15 04:00 | 2026-12-15 | 58.1 | 13.4 | 71.5 | 38 | 23.4 | 8.5 | 1.2513 | 0.18 | 0.1687 | 8.384 | 852.933 | 809.916 | 144.438 | 0 |
| 2026-12-15 05:00 | 2026-12-15 | 58.1 | 13.4 | 71.5 | 38 | 23.4 | 8.5 | 1.2513 | 0.18 | 0.1687 | 8.3911 | 853.666 | 810.682 | 144.304 | 0 |
| 2026-12-15 06:00 | 2026-12-15 | 58.1 | 13.4 | 71.5 | 38 | 23.4 | 8.5 | 1.2513 | 0.18 | 0.1687 | 8.3981 | 854.399 | 811.448 | 144.17 | 0 |
| 2026-12-15 07:00 | 2026-12-15 | 58.1 | 13.4 | 71.5 | 38 | 23.4 | 8.5 | 1.2513 | 0.18 | 0.1687 | 8.4051 | 855.132 | 812.214 | 144.037 | 0 |
| 2026-12-15 08:00 | 2026-12-15 | 58.1 | 13.4 | 71.5 | 38 | 23.4 | 8.5 | 1.2513 | 0.18 | 0.1687 | 8.4122 | 855.865 | 812.98 | 143.904 | 0 |
| 2026-12-15 09:00 | 2026-12-15 | 58.1 | 13.4 | 71.5 | 38 | 23.4 | 8.5 | 1.2513 | 0.18 | 0.1687 | 8.4192 | 856.598 | 813.745 | 143.771 | 0 |
| 2026-12-15 10:00 | 2026-12-15 | 58.1 | 13.4 | 71.5 | 38 | 23.4 | 8.5 | 1.2513 | 0.18 | 0.1687 | 8.4262 | 857.331 | 814.511 | 143.638 | 0 |
| 2026-12-15 11:00 | 2026-12-15 | 58.1 | 13.4 | 71.5 | 38 | 23.4 | 8.5 | 1.2513 | 0.18 | 0.1687 | 8.4333 | 858.064 | 815.277 | 143.505 | 0 |
| 2026-12-15 12:00 | 2026-12-15 | 58.1 | 13.4 | 71.5 | 38 | 23.4 | 8.5 | 1.2513 | 0.18 | 0.1687 | 8.4403 | 858.798 | 816.043 | 143.373 | 0 |
| 2026-12-15 13:00 | 2026-12-15 | 58.1 | 13.4 | 71.5 | 38 | 23.4 | 8.5 | 1.2513 | 0.18 | 0.1687 | 8.4473 | 859.531 | 816.808 | 143.241 | 0 |
| 2026-12-15 14:00 | 2026-12-15 | 58.1 | 13.4 | 71.5 | 38 | 23.4 | 8.5 | 1.2513 | 0.18 | 0.1687 | 8.4543 | 860.264 | 817.574 | 143.109 | 0 |
| 2026-12-15 15:00 | 2026-12-15 | 58.1 | 13.4 | 71.5 | 38 | 23.4 | 8.5 | 1.2513 | 0.18 | 0.1687 | 8.4614 | 860.997 | 818.339 | 142.978 | 0 |
| 2026-12-15 16:00 | 2026-12-15 | 58.1 | 13.4 | 71.5 | 38 | 23.4 | 8.5 | 1.2513 | 0.18 | 0.1687 | 8.4684 | 861.73 | 819.105 | 142.846 | 0 |
| 2026-12-15 17:00 | 2026-12-15 | 58.1 | 13.4 | 71.5 | 38 | 23.4 | 8.5 | 1.2513 | 0.18 | 0.1687 | 8.4754 | 862.463 | 819.87 | 142.715 | 0 |
| 2026-12-15 18:00 | 2026-12-15 | 58.1 | 13.4 | 71.5 | 38 | 23.4 | 8.5 | 1.2513 | 0.18 | 0.1687 | 8.4825 | 863.196 | 820.635 | 142.585 | 0 |
| 2026-12-15 19:00 | 2026-12-15 | 58.1 | 13.4 | 71.5 | 38 | 23.4 | 8.5 | 1.2513 | 0.18 | 0.1687 | 8.4895 | 863.929 | 821.4 | 142.454 | 0 |
| 2026-12-15 20:00 | 2026-12-15 | 58.1 | 13.4 | 71.5 | 38 | 23.4 | 8.5 | 1.2513 | 0.18 | 0.1687 | 8.4965 | 864.663 | 822.166 | 142.324 | 0 |
| 2026-12-15 21:00 | 2026-12-15 | 58.1 | 13.4 | 71.5 | 38 | 23.4 | 8.5 | 1.2513 | 0.18 | 0.1687 | 8.5036 | 865.396 | 822.931 | 142.194 | 0 |
| 2026-12-15 22:00 | 2026-12-15 | 58.1 | 13.4 | 71.5 | 38 | 23.4 | 8.5 | 1.2513 | 0.18 | 0.1687 | 8.5106 | 866.129 | 823.696 | 142.064 | 0 |
| 2026-12-15 23:00 | 2026-12-15 | 58.1 | 13.4 | 71.5 | 38 | 23.4 | 8.5 | 1.2513 | 0.18 | 0.1687 | 8.5176 | 866.862 | 824.461 | 141.935 | 0 |
| 2026-12-16 | 2026-12-15 | 58.1 | 13.4 | 71.5 | 38 | 23.4 | 8.5 | 1.2513 | 0.18 | 0.1687 | 8.5247 | 867.595 | 825.226 | 141.805 | 0 |
| 2026-12-16 01:00 | 2026-12-16 | 58.1 | 13.4 | 71.5 | 38 | 23.4 | 8.5 | 1.2513 | 0.18 | 0.1687 | 8.5317 | 868.328 | 825.991 | 141.677 | 0 |
| 2026-12-16 02:00 | 2026-12-16 | 58.1 | 13.4 | 71.5 | 38 | 23.4 | 8.5 | 1.2513 | 0.18 | 0.1687 | 8.5387 | 869.062 | 826.756 | 141.548 | 0 |
| 2026-12-16 03:00 | 2026-12-16 | 57.4 | 13.4 | 70.8 | 38 | 23.4 | 8.5 | 1.2513 | 0.18 | -0.5313 | 8.5166 | 866.753 | 824.347 | 141.954 | 0 |
| 2026-12-16 04:00 | 2026-12-16 | 55.9 | 13.4 | 69.3 | 38 | 21.2 | 8.5 | 1.2513 | 0.18 | 0.1687 | 8.5236 | 867.486 | 831.755 | 115.497 | 0 |
| 2026-12-16 05:00 | 2026-12-16 | 55.1 | 13.4 | 68.5 | 38 | 19 | 8.5 | 1.2513 | 0.18 | 1.5687 | 8.589 | 874.302 | 844.703 | 91.3719 | 1 |
| 2026-12-16 06:00 | 2026-12-16 | 55.2 | 13.4 | 68.6 | 38 | 19 | 8.5 | 1.2513 | 0.18 | 1.6687 | 8.6585 | 881.553 | 852.151 | 90.5868 | 1 |
| 2026-12-16 07:00 | 2026-12-16 | 56.6 | 6.5 | 63.1 | 38 | 19 | 8.5 | 1.2513 | 0.18 | -3.8313 | 8.4989 | 864.906 | 835.045 | 92.4103 | 1 |
| 2026-12-16 08:00 | 2026-12-16 | 58.1 | 6.5 | 64.6 | 38 | 19 | 8.5 | 1.2513 | 0.18 | -2.3313 | 8.4017 | 854.777 | 824.628 | 93.5573 | 1 |
| 2026-12-16 09:00 | 2026-12-16 | 59.6 | 6.5 | 66.1 | 38 | 19 | 8.5 | 1.2513 | 0.18 | -0.8313 | 8.3671 | 851.165 | 820.911 | 93.9734 | 1 |
| 2026-12-16 10:00 | 2026-12-16 | 61.1 | 6.5 | 67.6 | 38 | 19 | 8.5 | 1.2513 | 0.18 | 0.6687 | 8.395 | 854.071 | 823.901 | 93.6384 | 1 |
| 2026-12-16 11:00 | 2026-12-16 | 62 | 6.5 | 68.5 | 38 | 19 | 8.5 | 1.2513 | 0.18 | 1.5687 | 8.4603 | 860.887 | 830.913 | 92.862 | 1 |
| 2026-12-16 12:00 | 2026-12-16 | 62 | 6.5 | 68.5 | 38 | 19 | 8.5 | 1.2513 | 0.18 | 1.5687 | 8.5257 | 867.703 | 837.921 | 92.0987 | 1 |
| 2026-12-16 13:00 | 2026-12-16 | 62 | 6.5 | 68.5 | 38 | 19 | 8.5 | 1.2513 | 0.18 | 1.5687 | 8.5911 | 874.519 | 844.926 | 91.3482 | 1 |
| 2026-12-16 14:00 | 2026-12-16 | 60.4 | 6.5 | 66.9 | 38 | 19 | 8.5 | 1.2513 | 0.18 | -0.0313 | 8.5897 | 874.383 | 844.786 | 91.363 | 1 |
| 2026-12-16 15:00 | 2026-12-16 | 60.4 | 6.5 | 66.9 | 38 | 19 | 8.5 | 1.2513 | 0.18 | -0.0313 | 8.5884 | 874.247 | 844.646 | 91.3779 | 1 |
| 2026-12-16 16:00 | 2026-12-16 | 60.4 | 6.5 | 66.9 | 38 | 19 | 8.5 | 1.2513 | 0.18 | -0.0313 | 8.5871 | 874.111 | 844.507 | 91.3927 | 1 |
| 2026-12-16 17:00 | 2026-12-16 | 60.4 | 6.5 | 66.9 | 38 | 19 | 8.5 | 1.2513 | 0.18 | -0.0313 | 8.5858 | 873.976 | 844.367 | 91.4076 | 1 |
| 2026-12-16 18:00 | 2026-12-16 | 60.4 | 6.5 | 66.9 | 38 | 19 | 8.5 | 1.2513 | 0.18 | -0.0313 | 8.5845 | 873.84 | 844.228 | 91.4224 | 1 |
| 2026-12-16 19:00 | 2026-12-16 | 60.4 | 6.5 | 66.9 | 38 | 19 | 8.5 | 1.2513 | 0.18 | -0.0313 | 8.5832 | 873.704 | 844.088 | 91.4373 | 1 |
| 2026-12-16 20:00 | 2026-12-16 | 60.4 | 6.5 | 66.9 | 38 | 19 | 8.5 | 1.2513 | 0.18 | -0.0313 | 8.5819 | 873.568 | 843.948 | 91.4522 | 1 |
| 2026-12-16 21:00 | 2026-12-16 | 60.4 | 6.5 | 66.9 | 38 | 19 | 8.5 | 1.2513 | 0.18 | -0.0313 | 8.5806 | 873.432 | 843.809 | 91.467 | 1 |
| 2026-12-16 22:00 | 2026-12-16 | 60.4 | 6.5 | 66.9 | 38 | 19 | 8.5 | 1.2513 | 0.18 | -0.0313 | 8.5793 | 873.296 | 843.669 | 91.4819 | 1 |
| 2026-12-16 23:00 | 2026-12-16 | 60.4 | 6.5 | 66.9 | 38 | 19 | 8.5 | 1.2513 | 0.18 | -0.0313 | 8.578 | 873.16 | 843.53 | 91.4968 | 1 |
| 2026-12-17 | 2026-12-16 | 60.4 | 6.5 | 66.9 | 38 | 19 | 8.5 | 1.2513 | 0.18 | -0.0313 | 8.5767 | 873.025 | 843.39 | 91.5117 | 1 |
| 2026-12-17 01:00 | 2026-12-17 | 61.4 | 6.5 | 67.9 | 39 | 19 | 8.5 | 1.2513 | 0.18 | -0.0313 | 8.5754 | 872.889 | 843.25 | 91.5266 | 1 |
| 2026-12-17 02:00 | 2026-12-17 | 61.4 | 6.5 | 67.9 | 39 | 19 | 8.5 | 1.2513 | 0.18 | -0.0313 | 8.5741 | 872.753 | 843.111 | 91.5415 | 1 |
| 2026-12-17 03:00 | 2026-12-17 | 61.4 | 6.5 | 67.9 | 39 | 19 | 8.5 | 1.2513 | 0.18 | -0.0313 | 8.5728 | 872.617 | 842.971 | 91.5564 | 1 |
| 2026-12-17 04:00 | 2026-12-17 | 61.4 | 6.5 | 67.9 | 39 | 19 | 8.5 | 1.2513 | 0.18 | -0.0313 | 8.5715 | 872.481 | 842.832 | 91.5713 | 1 |
| 2026-12-17 05:00 | 2026-12-17 | 61.4 | 6.5 | 67.9 | 39 | 19 | 8.5 | 1.2513 | 0.18 | -0.0313 | 8.5702 | 872.345 | 842.692 | 91.5862 | 1 |
| 2026-12-17 06:00 | 2026-12-17 | 61.4 | 6.5 | 67.9 | 39 | 19 | 8.5 | 1.2513 | 0.18 | -0.0313 | 8.5689 | 872.21 | 842.552 | 91.6011 | 1 |
| 2026-12-17 07:00 | 2026-12-17 | 61.4 | 6.5 | 67.9 | 39 | 19 | 8.5 | 1.2513 | 0.18 | -0.0313 | 8.5676 | 872.074 | 842.413 | 91.616 | 1 |
| 2026-12-17 08:00 | 2026-12-17 | 61.4 | 6.5 | 67.9 | 39 | 19 | 8.5 | 1.2513 | 0.18 | -0.0313 | 8.5663 | 871.938 | 842.273 | 91.6309 | 1 |

… (66 more rows and more columns in the original file)

**Sheet: If it slips**

| What we have to give up if it does not go to plan |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| CS-117 order of interruption. All in MMscfd. |   |   |   |   |   |   |   |
| 1. If nothing is done and PHRF stays at its present rate |   |   |   |   |   |   |   |
| Shortage Wednesday, MMscfd | 2.8313 |   |   |   |   |   |   |
| Shortage Thursday and Friday, MMscfd | 3.8313 |   |   |   |   |   |   |
| Total shortage, 0600 Wed to 1800 Fri, MMscf | 8.8282 |   |   |   |   |   |   |
| PI-260 at 0600 Wednesday, psig | 872.428 |   |   |   |   |   |   |
| First hour a customer is below minimum pressure | 2026-12-16 17:00 |   |   |   |   |   |   |
| Line pack we can use, 860 psig down to that point, MMscf | 1.316 |   |   |   |   |   |   |
| 2. What each step in the CS-117 order frees up, on top of PHRF at 19.0 |   |   |   |   |   |   |   |
| Step | Wed 16 | Thu 17 | Fri 18 | Notice |   |   |   |
| 1. Overrun: PHRF from present rate to 19.0 | 4.4 | 4.4 | 4.4 | 24 hours |   |   |   |
| 2. Trailer loads except Delacroix Point | 1.1122 | 1.1122 | 1.1122 | 12 hours |   |   |   |
| 3a. PHRF 19.0 to 17.0, both trains stay up | 2 | 2 | 2 | 24 hours |   |   |   |
| 3b. PHRF 17.0 to 15.0 firm, one train down, 36 h to get back | 2 | 2 | 2 | 24 hours |   |   |   |
| 4. CBR down to 36.0 firm | 2 | 3 | 3 | 48 hours |   |   |   |
| 5. Firm, pro rata | - | - | - | VP approval |   |   |   |
| 3. Cases |   |   |   |   |   |   |   |
| Case (Thursday demand, the worst day) | Supply | Demand at plan | Short | After trailers | After PHRF to 17.0 | After PHRF to 15.0 | After CBR to 36.0 |
| By-product lost altogether, HP-1 at 62.0 | 62 | 67.9313 | 5.9313 | 4.819 | 2.819 | 0.819 | 0 |
| HP-1 can only make 60.0 | 66.5 | 67.9313 | 1.4313 | 0.319 | 0 | 0 | 0 |
| HP-1 can only make 58.0 | 64.5 | 67.9313 | 3.4313 | 2.319 | 0.319 | 0 | 0 |
| 0.0 means that step closes the gap; stop there. CS-117: finish one step before the next and do not interrupt more than needed. Notice periods do not apply to a sudden loss of supply: phone first, confirm in writing. |   |   |   |   |   |   |   |
| 4. A or C trips while running at plan rates |   |   |   |   |   |   |   |
| One unit at 100%, 230 psig header, MMscfd | 38.706 |   |   |   |   |   |   |
| B at 50% for its two-hour warm-up, same header | 19.8146 |   |   |   |   |   |   |
| Spillback at PV-255 (Thursday) | 8.1866 |   |   |   |   |   |   |
| Line demand Thursday (without purge and vents) | 67.7513 |   |   |   |   |   |   |
| Line losing with one unit, MMscf per hour | 1.5513 |   |   |   |   |   |   |
| psi per hour | 161.77 |   |   |   |   |   |   |
| Hours from 860 to minimum pressure, nothing done | 0.8483 |   |   |   |   |   |   |
| Line losing with B at 50%, trailers off, PHRF at 15.0, MMscf per hour | 0.5127 |   |   |   |   |   |   |
| same with CBR at 36.0 as well | 0.3877 |   |   |   |   |   |   |
| Pack used: 15 minutes alone, then two hours of warm-up, MMscf | 1.1632 |   |   |   |   |   |   |
| Pack available from 860, MMscf | 1.316 |   |   |   |   |   |   |
| One unit leaves the line about an hour. With B on at 50% inside 15 minutes, trailers off, PHRF at 15.0 and CBR at 36.0, the pack just about lasts the two-hour warm-up. Start B at once, not after trying to restart the tripped unit. |   |   |   |   |   |   |   |

**Sheet: Inputs**

| Constants, contract terms and nominations |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Data book DB-RHS-04 rev 11, CS-117, and the emails of 10 December. Blue = typed in from the source. |   |   |   |   |   |   |
| Base conditions and gas |   |   |   |   |   |   |
| Base pressure, psia | 14.696 | DB-RHS-04 sec 3 |   |   |   |   |
| Base temperature, deg R (60 F) | 519.67 | DB-RHS-04 sec 3 |   |   |   |   |
| Ground temperature, deg R (66 F) | 525.67 | DB-RHS-04 sec 2 |   |   |   |   |
| Compressibility slope for line pack, per psi | 0 | DB-RHS-04 sec 2 |   |   |   |   |
| Molecular weight of hydrogen | 2.0159 | Physical constant |   |   |   |   |
| scf per lb-mol at base conditions | 379.484 | Gas constant 10.7316 |   |   |   |   |
| scf per kg of hydrogen | 415.014 | For rack tickets |   |   |   |   |
| Packing vent per running unit, MMscfd | 0.04 | DB-RHS-04 sec 3 |   |   |   |   |
| Flare purge, MMscfd | 0.1 | DB-RHS-04 sec 3, FI-115 note |   |   |   |   |
| Cp/Cv for hydrogen | 1.404 | For ideal discharge temperature |   |   |   |   |
| Orifice meter factors: Q = F x sqrt(DP x Pf / Tf) |   |   |   |   |   |   |
| Meter | Factor F | DP range, inH2O |   |   |   |   |
| FI-110 HP-1 | 7.0801 | 200 |   |   |   |   |
| FI-120 by-product | 2.5479 | 100 |   |   |   |   |
| FI-310 PHRF | 1.555 | 100 |   |   |   |   |
| FI-410 CBR | 2.5147 | 200 |   |   |   |   |
| FI-420 RBA | 0.8891 | 100 |   |   |   |   |
| Pipeline segments |   |   |   |   |   |   |
| Segment | ID, in | Length, mi | Volume, cu ft |   |   |   |
| A  PI-260 to PI-301 | 13.25 | 11.4 | 57636.5 |   |   |   |
| B1  PI-301 to PI-420 | 12 | 8.2 | 34004.6 |   |   |   |
| B2  PI-420 to PI-410 | 12 | 11.6 | 48104.1 |   |   |   |
| C  PI-301 to PI-310 (PHRF lateral) | 6.065 | 9.6 | 10169.4 |   |   |   |
| Delivery terms, CS-117 (MMscfd) |   |   |   |   |   |   |
| Customer | Firm | Ceiling | Min psig at meter | Notice, hours |   |   |
| CBR | 36 | 42 | 700 | 48 |   |   |
| PHRF | 15 | 24 | 680 | 24 |   |   |
| RBA | 9 | 9 | 650 | not interruptible |   |   |
| PHRF lowest rate with two trains | 17 |   |   |   |   |   |
| Confirmed nominations, week of 14 December (C. Watson, 10 Dec), MMscfd |   |   |   |   |   |   |
| Customer | 2026-12-14 | 2026-12-15 | 2026-12-16 | 2026-12-17 | 2026-12-18 | 2026-12-19 |
| CBR | 38 | 38 | 38 | 39 | 39 | 38 |
| PHRF | 19 | 19 | 19 | 19 | 19 | 19 |
| RBA | 8.5 | 8.5 | 8.5 | 8.5 | 8.5 | 8.5 |
| Rack, loads | 9 | 9 | 9 | 9 | 9 | 9 |
| Average load, kg (C. Watson) | 335 |   |   |   |   |   |
| Rack, MMscf per day | 1.2513 | 1.2513 | 1.2513 | 1.2513 | 1.2513 | 1.2513 |
| One load, MMscf | 0.139 |   |   |   |   |   |
| Supply and machine limits |   |   |   |   |   |   |
| HP-1 maximum, MMscfd | 62 | R. Scott, 10 Dec |   |   |   |   |
| By-product, normal | 13.4 | R. Scott, 10 Dec |   |   |   |   |
| By-product, 0600 Wed 16 to 1800 Fri 18 | 6.5 | R. Scott, 10 Dec |   |   |   |   |
| One unit at 100%, 870 psig discharge, MMscfd | 36.4 | Acceptance test, 215 psig and 85 F suction |   |   |   |   |
| Suction temperature for the plan, deg F | 86 | As logged 5 to 7 Dec with cooling water 74 to 75 |   |   |   |   |
| Suction header to flare, psig (PV-116) | 232 | DB-RHS-04 sec 5 |   |   |   |   |
| Suction header control, psig (PIC-255) | 210 | DB-RHS-04 sec 5 |   |   |   |   |
| Interstage alarm, psig (PI-251) | 500 | DB-RHS-04 sec 5 |   |   |   |   |
| Interstage relief, psig (PSV-252) | 530 | DB-RHS-04 sec 5 |   |   |   |   |

**Sheet: Hourly**

| Historian and station log by hour, with the balance worked each hour |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Flows and DP are averages for the hour ending at the time shown. Columns AD to AU are calculated. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Shaded = FI-310 at 100 inH2O, top of its range. Left over = HP-1 + by-product - metered customers - rack - flare - vents - pack change. Spillback = FI-250 + flare + vents - HP-1 - by-product. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hour ending | Operating day | PI-260 plant outlet | PI-301 VS-2 | PI-310 PHRF | PI-420 RBA | PI-410 CBR | FI-110 DP | FI-110 Pf | FI-110 Tf | FI-110 HP-1 | FI-120 DP | FI-120 Pf | FI-120 Tf | FI-120 by-prod | FI-310 DP |
| 2026-12-01 |   | 820.1 | 815.2 | 800.3 | 812.1 | 808.7 |   |   |   |   |   |   |   |   |   |
| 2026-12-01 01:00 | 2026-12-01 | 825.9 | 821.2 | 806.2 | 818.1 | 815 | 112.1 | 219.4 | 87.8 | 49.02 | 64.4 | 215 | 70.2 | 13.46 | 58 |
| 2026-12-01 02:00 | 2026-12-01 | 829.1 | 824.2 | 809.6 | 821 | 818.1 | 110.8 | 218.7 | 89.1 | 48.6 | 64.7 | 214.9 | 70.1 | 13.49 | 57.6 |
| 2026-12-01 03:00 | 2026-12-01 | 830.9 | 826.5 | 811.2 | 823.1 | 819.9 | 109.9 | 219 | 88.8 | 48.45 | 64.7 | 214.9 | 70.7 | 13.48 | 58 |
| 2026-12-01 04:00 | 2026-12-01 | 832.3 | 827.6 | 812.4 | 824.4 | 821.3 | 108.5 | 219.1 | 89.3 | 48.13 | 65.3 | 215 | 70.9 | 13.55 | 58.5 |
| 2026-12-01 05:00 | 2026-12-01 | 832.9 | 828.2 | 813.4 | 824.7 | 821.7 | 111.2 | 219 | 89.8 | 48.69 | 64.7 | 215 | 71.2 | 13.48 | 56.9 |
| 2026-12-01 06:00 | 2026-12-01 | 833.5 | 828.9 | 814.3 | 825.4 | 822.7 | 109.6 | 218.1 | 89.8 | 48.25 | 64.1 | 215.4 | 71.3 | 13.43 | 56.7 |
| 2026-12-01 07:00 | 2026-12-01 | 833.4 | 828.5 | 814.5 | 825.5 | 822.3 | 109.9 | 218.7 | 89.7 | 48.38 | 64.7 | 214.5 | 71.6 | 13.46 | 55.3 |
| 2026-12-01 08:00 | 2026-12-01 | 827.6 | 822.9 | 808.8 | 819.4 | 816.3 | 109.2 | 218.2 | 88.5 | 48.23 | 64.4 | 215 | 72.1 | 13.44 | 54.1 |
| 2026-12-01 09:00 | 2026-12-01 | 815.1 | 810 | 795.8 | 806.9 | 803.5 | 110.6 | 219.2 | 89.2 | 48.61 | 65 | 214.8 | 72.5 | 13.49 | 54.9 |
| 2026-12-01 10:00 | 2026-12-01 | 815.1 | 810.5 | 796.2 | 806.9 | 803.7 | 114.4 | 219.8 | 89.7 | 49.48 | 63.9 | 215.9 | 72.2 | 13.41 | 54.8 |
| 2026-12-01 11:00 | 2026-12-01 | 822.5 | 818.2 | 803.3 | 814.4 | 811.3 | 114.3 | 219.6 | 89.3 | 49.45 | 65 | 215.6 | 73.6 | 13.5 | 56.1 |
| 2026-12-01 12:00 | 2026-12-01 | 817.2 | 812.4 | 797.2 | 809 | 806 | 111.5 | 219.3 | 89.4 | 48.81 | 65.4 | 215.1 | 73.9 | 13.52 | 58.2 |
| 2026-12-01 13:00 | 2026-12-01 | 818.7 | 814.4 | 799.6 | 810.9 | 808.2 | 112.1 | 218.8 | 89.6 | 48.88 | 66.4 | 215 | 73.3 | 13.63 | 57.4 |
| 2026-12-01 14:00 | 2026-12-01 | 825.1 | 820.9 | 806.2 | 817.5 | 814.4 | 110 | 219.2 | 89.7 | 48.45 | 66.3 | 214.9 | 74.1 | 13.61 | 56.2 |
| 2026-12-01 15:00 | 2026-12-01 | 818.6 | 814.1 | 799.6 | 810.8 | 807.9 | 106.4 | 219.3 | 89.2 | 47.68 | 65.7 | 215 | 74.4 | 13.54 | 56.7 |
| 2026-12-01 16:00 | 2026-12-01 | 815.2 | 810.5 | 795.5 | 807.1 | 804.2 | 111.1 | 218.1 | 89.3 | 48.6 | 64.4 | 215.1 | 74 | 13.42 | 57.8 |
| 2026-12-01 17:00 | 2026-12-01 | 809.7 | 805.1 | 789.5 | 801.8 | 798.6 | 111.1 | 219.5 | 89 | 48.76 | 64.2 | 215.5 | 73.4 | 13.42 | 58.8 |
| 2026-12-01 18:00 | 2026-12-01 | 802.5 | 797.9 | 782.7 | 794.8 | 791.8 | 112.9 | 218.8 | 89.4 | 49.06 | 63.8 | 215.3 | 72.9 | 13.37 | 58 |
| 2026-12-01 19:00 | 2026-12-01 | 804.7 | 800.1 | 784.5 | 796.7 | 793.9 | 115.5 | 221.9 | 89.6 | 49.94 | 64.7 | 217.1 | 72.2 | 13.53 | 60.3 |
| 2026-12-01 20:00 | 2026-12-01 | 807.7 | 803 | 787.2 | 799.6 | 796.4 | 116 | 220.4 | 89.4 | 49.9 | 63.5 | 216.2 | 72.7 | 13.37 | 59.9 |
| 2026-12-01 21:00 | 2026-12-01 | 809.4 | 804.6 | 789.1 | 801.1 | 798.2 | 115.6 | 221 | 89.3 | 49.88 | 63.6 | 217.7 | 72.4 | 13.43 | 59.8 |
| 2026-12-01 22:00 | 2026-12-01 | 808.5 | 803.7 | 788.3 | 800.4 | 797.2 | 115.1 | 221.4 | 89 | 49.83 | 63.9 | 217.1 | 71.3 | 13.46 | 59.3 |
| 2026-12-01 23:00 | 2026-12-01 | 816.6 | 811.9 | 796.8 | 808.6 | 805.1 | 115 | 221.1 | 89.7 | 49.74 | 64.9 | 217 | 70.6 | 13.57 | 57.6 |
| 2026-12-02 | 2026-12-01 | 823.8 | 818.9 | 804.1 | 815.8 | 812.4 | 114.5 | 221.5 | 89.4 | 49.69 | 65.1 | 216.7 | 69.8 | 13.59 | 58.3 |
| 2026-12-02 01:00 | 2026-12-02 | 827.9 | 823.3 | 808 | 820.1 | 816.7 | 112.1 | 219.7 | 89.8 | 48.96 | 64.6 | 215.2 | 70.2 | 13.49 | 58.5 |
| 2026-12-02 02:00 | 2026-12-02 | 830.4 | 825.9 | 810.9 | 822.1 | 819.4 | 110.4 | 219.5 | 89.9 | 48.56 | 63.9 | 215 | 71.5 | 13.39 | 56 |
| 2026-12-02 03:00 | 2026-12-02 | 832.2 | 827.6 | 812.7 | 824.1 | 821 | 110.7 | 218.8 | 89.6 | 48.57 | 63.5 | 214.7 | 69.7 | 13.37 | 57 |
| 2026-12-02 04:00 | 2026-12-02 | 832.8 | 828.1 | 813.3 | 825.2 | 821.9 | 107.7 | 220.1 | 89.4 | 48.05 | 64.5 | 214.7 | 69.3 | 13.48 | 57.8 |
| 2026-12-02 05:00 | 2026-12-02 | 833.3 | 828.8 | 814.2 | 825.5 | 822.5 | 104.5 | 219.1 | 89.4 | 47.23 | 64.3 | 215 | 68.3 | 13.48 | 56.1 |
| 2026-12-02 06:00 | 2026-12-02 | 831.6 | 826.6 | 812.5 | 823.4 | 820.3 | 106.3 | 219.5 | 88.2 | 47.73 | 64.9 | 214.4 | 69.5 | 13.51 | 54.5 |
| 2026-12-02 07:00 | 2026-12-02 | 822.2 | 817.6 | 802.8 | 814.3 | 810.8 | 109.1 | 219.4 | 89.2 | 48.3 | 64.8 | 214.5 | 69.2 | 13.5 | 57.1 |
| 2026-12-02 08:00 | 2026-12-02 | 814.8 | 809.8 | 795.1 | 806.6 | 803.4 | 111.9 | 219.3 | 89.8 | 48.87 | 63.6 | 215.1 | 70.3 | 13.38 | 57.6 |
| 2026-12-02 09:00 | 2026-12-02 | 813.3 | 808.8 | 793.3 | 805 | 802.1 | 114.5 | 219.2 | 89.1 | 49.46 | 64.2 | 215.8 | 71.3 | 13.45 | 58 |
| 2026-12-02 10:00 | 2026-12-02 | 810.7 | 806 | 791.1 | 802.7 | 799.3 | 116.2 | 220.9 | 89.9 | 49.97 | 63.7 | 216.6 | 71.1 | 13.42 | 57.1 |
| 2026-12-02 11:00 | 2026-12-02 | 807.4 | 802.8 | 787.6 | 799.3 | 796.3 | 115.4 | 220.8 | 89.2 | 49.82 | 64.4 | 217.1 | 72 | 13.5 | 57.3 |
| 2026-12-02 12:00 | 2026-12-02 | 803.7 | 799 | 783.8 | 795.6 | 792.2 | 116.8 | 221.6 | 89.8 | 50.18 | 63.2 | 217.3 | 72.2 | 13.38 | 58.3 |
| 2026-12-02 13:00 | 2026-12-02 | 807.7 | 802.9 | 787.5 | 799.8 | 796.4 | 117.4 | 223.2 | 90.6 | 50.44 | 63.7 | 218.7 | 74 | 13.45 | 59.5 |
| 2026-12-02 14:00 | 2026-12-02 | 809.4 | 805.1 | 789.1 | 801.6 | 798.5 | 115 | 220.7 | 89.3 | 49.72 | 65.2 | 216.7 | 74.5 | 13.54 | 61.1 |
| 2026-12-02 15:00 | 2026-12-02 | 819.4 | 814.6 | 799 | 811.3 | 808.4 | 116.2 | 221.7 | 91 | 50.01 | 64 | 217.8 | 75.3 | 13.44 | 59.8 |
| 2026-12-02 16:00 | 2026-12-02 | 825.2 | 820.5 | 805.2 | 817 | 813.9 | 114.2 | 218.3 | 91.5 | 49.19 | 64.5 | 215 | 74.5 | 13.42 | 58.2 |
| 2026-12-02 17:00 | 2026-12-02 | 821.4 | 816.6 | 801.3 | 813.4 | 810.3 | 110.9 | 218.4 | 91.3 | 48.5 | 64.7 | 215.6 | 74.7 | 13.45 | 59.6 |
| 2026-12-02 18:00 | 2026-12-02 | 820.8 | 816 | 800.7 | 812.7 | 809.7 | 111.3 | 219 | 89.9 | 48.71 | 64 | 215.2 | 72.8 | 13.39 | 58.8 |
| 2026-12-02 19:00 | 2026-12-02 | 815.7 | 811.2 | 796 | 807.6 | 804.4 | 110.7 | 218.5 | 90.5 | 48.5 | 64 | 215.6 | 73.6 | 13.39 | 58.2 |
| 2026-12-02 20:00 | 2026-12-02 | 818 | 813.3 | 797.9 | 810.1 | 807 | 113 | 218.4 | 91.3 | 48.95 | 65.2 | 215.5 | 73.3 | 13.52 | 59.2 |
| 2026-12-02 21:00 | 2026-12-02 | 822.3 | 817.6 | 802.4 | 814.4 | 811.1 | 113.7 | 218.4 | 89.7 | 49.18 | 65.2 | 215.4 | 73 | 13.52 | 58.4 |
| 2026-12-02 22:00 | 2026-12-02 | 814.3 | 809.6 | 794.5 | 806.2 | 803.1 | 110.6 | 220.1 | 89.9 | 48.67 | 64.7 | 214.8 | 72.4 | 13.46 | 58.1 |
| 2026-12-02 23:00 | 2026-12-02 | 809.1 | 804.4 | 788.7 | 800.9 | 797.8 | 115.2 | 219.1 | 90.5 | 49.54 | 64.5 | 216.1 | 72.5 | 13.48 | 61 |
| 2026-12-03 | 2026-12-02 | 817 | 812.4 | 797.1 | 809.1 | 806 | 115.9 | 220.9 | 91.4 | 49.84 | 65 | 217.2 | 71.5 | 13.57 | 59.1 |
| 2026-12-03 01:00 | 2026-12-03 | 824 | 819.4 | 804.3 | 816.3 | 813.1 | 113.5 | 219.2 | 90.3 | 49.19 | 64.3 | 215.2 | 70.9 | 13.45 | 58 |
| 2026-12-03 02:00 | 2026-12-03 | 827.9 | 823.2 | 807.7 | 819.7 | 816.5 | 112.3 | 218.9 | 91 | 48.87 | 63.7 | 215.3 | 70.3 | 13.4 | 58.5 |
| 2026-12-03 03:00 | 2026-12-03 | 830.4 | 825.8 | 810.6 | 822.6 | 819.2 | 109.6 | 219.2 | 89.3 | 48.38 | 64.8 | 214.6 | 70.7 | 13.49 | 58.3 |
| 2026-12-03 04:00 | 2026-12-03 | 831.5 | 827 | 811.7 | 823.7 | 820.5 | 109.2 | 219 | 89.6 | 48.26 | 64.1 | 215.2 | 71 | 13.43 | 58.5 |
| 2026-12-03 05:00 | 2026-12-03 | 833.1 | 828.4 | 813.6 | 824.8 | 821.9 | 110 | 218.9 | 89.9 | 48.41 | 63.9 | 215.2 | 70 | 13.42 | 56.6 |
| 2026-12-03 06:00 | 2026-12-03 | 826.8 | 822.1 | 807 | 819.1 | 815.8 | 107.7 | 219 | 89.7 | 47.92 | 65.6 | 215.1 | 70.6 | 13.58 | 58 |
| 2026-12-03 07:00 | 2026-12-03 | 821.3 | 816.3 | 801.1 | 813 | 809.8 | 110.7 | 218.9 | 90.7 | 48.53 | 65.8 | 214.5 | 71.9 | 13.57 | 59.1 |

… (185 more rows and more columns in the original file)

**Sheet: K201 log**

| K-201 compressor log, all ten days on one sheet |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| As logged. Columns AK to AS are calculated. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hour ending | A Load % | A Interstg PI-251 | A 1st disch TI-231 | A 2nd suct TI-232 | A Disch PI-253 | A 2nd disch TI-233 | A Motor amps | A Lube oil | A Vib in/s | B Load % | B Interstg PI-251 | B 1st disch TI-231 | B 2nd suct TI-232 | B Disch PI-253 | B 2nd disch TI-233 |
| 2026-12-01 01:00 | 100 | 418 | 202 | 86 | 827 | 208 | 369 | 54 | 0.14 | 75 | 418 | 202 | 89 | 829 | 208 |
| 2026-12-01 02:00 | 100 | 417 | 202 | 87 | 834 | 210 | 370 | 55 | 0.14 | 75 | 418 | 202 | 88 | 835 | 210 |
| 2026-12-01 03:00 | 100 | 418 | 202 | 87 | 837 | 210 | 373 | 54 | 0.14 | 75 | 418 | 202 | 87 | 837 | 210 |
| 2026-12-01 04:00 | 100 | 418 | 204 | 87 | 840 | 210 | 374 | 54 | 0.14 | 75 | 417 | 202 | 88 | 839 | 210 |
| 2026-12-01 05:00 | 100 | 419 | 203 | 88 | 841 | 211 | 373 | 53 | 0.13 | 75 | 419 | 203 | 88 | 839 | 211 |
| 2026-12-01 06:00 | 100 | 418 | 204 | 87 | 841 | 211 | 372 | 55 | 0.14 | 75 | 418 | 203 | 88 | 842 | 211 |
| 2026-12-01 07:00 | 100 | 418 | 203 | 87 | 841 | 210 | 373 | 54 | 0.14 | 75 | 419 | 202 | 89 | 841 | 211 |
| 2026-12-01 08:00 | 100 | 419 | 203 | 88 | 843 | 211 | 372 | 54 | 0.11 | 75 | 418 | 202 | 88 | 842 | 212 |
| 2026-12-01 09:00 | 100 | 417 | 202 | 87 | 836 | 209 | 373 | 54 | 0.15 | 75 | 417 | 202 | 88 | 837 | 210 |
| 2026-12-01 10:00 | 100 | 418 | 202 | 87 | 823 | 207 | 368 | 54 | 0.14 | 75 | 417 | 202 | 88 | 823 | 207 |
| 2026-12-01 11:00 | 100 | 417 | 203 | 87 | 824 | 207 | 370 | 54 | 0.14 | 75 | 418 | 202 | 88 | 822 | 209 |
| 2026-12-01 12:00 | 100 | 418 | 203 | 87 | 831 | 209 | 367 | 54 | 0.15 | 75 | 418 | 203 | 87 | 830 | 210 |
| 2026-12-01 13:00 | 100 | 417 | 202 | 87 | 825 | 208 | 367 | 54 | 0.14 | 75 | 416 | 202 | 88 | 825 | 208 |
| 2026-12-01 14:00 | 100 | 418 | 203 | 88 | 827 | 209 | 368 | 52 | 0.13 | 75 | 416 | 203 | 89 | 827 | 209 |
| 2026-12-01 15:00 | 100 | 418 | 204 | 87 | 834 | 210 | 369 | 55 | 0.15 | 75 | 419 | 202 | 88 | 833 | 210 |
| 2026-12-01 16:00 | 100 | 417 | 201 | 87 | 827 | 208 | 367 | 54 | 0.15 | 75 | 417 | 202 | 89 | 827 | 209 |
| 2026-12-01 17:00 | 100 | 416 | 201 | 87 | 822 | 207 | 365 | 53 | 0.14 | 75 | 417 | 202 | 88 | 823 | 208 |
| 2026-12-01 18:00 | 100 | 416 | 202 | 87 | 817 | 208 | 365 | 54 | 0.14 | 75 | 417 | 202 | 89 | 817 | 208 |
| 2026-12-01 19:00 | 100 | 420 | 202 | 88 | 810 | 205 | 365 | 55 | 0.13 | 75 | 419 | 202 | 88 | 810 | 204 |
| 2026-12-01 20:00 | 100 | 419 | 202 | 88 | 812 | 205 | 366 | 54 | 0.15 | 75 | 418 | 202 | 89 | 813 | 205 |
| 2026-12-01 21:00 | 100 | 421 | 202 | 88 | 816 | 204 | 364 | 54 | 0.15 | 75 | 420 | 201 | 88 | 815 | 206 |
| 2026-12-01 22:00 | 100 | 421 | 201 | 88 | 817 | 205 | 364 | 54 | 0.14 | 75 | 420 | 202 | 88 | 817 | 207 |
| 2026-12-01 23:00 | 100 | 420 | 201 | 87 | 817 | 205 | 367 | 55 | 0.13 | 75 | 419 | 203 | 88 | 817 | 206 |
| 2026-12-02 | 100 | 420 | 203 | 88 | 823 | 208 | 367 | 54 | 0.14 | 75 | 419 | 203 | 89 | 824 | 208 |
| 2026-12-02 01:00 | 100 | 417 | 202 | 87 | 832 | 209 | 370 | 54 | 0.14 | 75 | 417 | 202 | 88 | 832 | 211 |
| 2026-12-02 02:00 | 100 | 417 | 202 | 87 | 836 | 209 | 374 | 53 | 0.14 | 75 | 417 | 201 | 88 | 836 | 210 |
| 2026-12-02 03:00 | 100 | 419 | 201 | 88 | 839 | 211 | 371 | 54 | 0.14 | 75 | 418 | 203 | 88 | 839 | 211 |
| 2026-12-02 04:00 | 100 | 418 | 202 | 87 | 840 | 211 | 373 | 54 | 0.13 | 75 | 417 | 203 | 89 | 840 | 212 |
| 2026-12-02 05:00 | 100 | 417 | 202 | 87 | 841 | 211 | 373 | 53 | 0.15 | 75 | 418 | 202 | 88 | 842 | 211 |
| 2026-12-02 06:00 | 100 | 419 | 203 | 87 | 840 | 212 | 373 | 53 | 0.13 | 75 | 418 | 203 | 89 | 841 | 212 |
| 2026-12-02 07:00 | 100 | 418 | 203 | 87 | 839 | 211 | 373 | 54 | 0.14 | 75 | 418 | 203 | 89 | 839 | 211 |
| 2026-12-02 08:00 | 100 | 417 | 202 | 88 | 831 | 210 | 371 | 55 | 0.15 | 75 | 418 | 203 | 89 | 830 | 210 |
| 2026-12-02 09:00 | 100 | 417 | 204 | 88 | 823 | 208 | 366 | 53 | 0.14 | 0 | 0 | 154 | 80 | 0 | 158 |
| 2026-12-02 10:00 | 100 | 418 | 202 | 87 | 822 | 207 | 369 | 53 | 0.13 | 0 | 0 | 123 | 75 | 0 | 127 |
| 2026-12-02 11:00 | 100 | 419 | 203 | 88 | 820 | 206 | 367 | 54 | 0.15 | 0 | 0 | 104 | 74 | 0 | 107 |
| 2026-12-02 12:00 | 100 | 420 | 204 | 88 | 815 | 205 | 364 | 54 | 0.15 | 0 | 0 | 92 | 72 | 0 | 93 |
| 2026-12-02 13:00 | 100 | 422 | 202 | 88 | 812 | 204 | 364 | 54 | 0.15 | 0 | 0 | 85 | 72 | 0 | 86 |
| 2026-12-02 14:00 | 100 | 420 | 202 | 88 | 815 | 206 | 365 | 54 | 0.13 | 0 | 0 | 82 | 72 | 0 | 82 |
| 2026-12-02 15:00 | 100 | 421 | 203 | 89 | 818 | 206 | 367 | 54 | 0.14 | 0 | 0 | 80 | 74 | 0 | 80 |
| 2026-12-02 16:00 | 100 | 417 | 203 | 88 | 828 | 210 | 367 | 53 | 0.13 | 0 | 0 | 77 | 74 | 0 | 78 |
| 2026-12-02 17:00 | 100 | 416 | 204 | 89 | 833 | 211 | 372 | 53 | 0.14 | 0 | 0 | 76 | 73 | 0 | 76 |
| 2026-12-02 18:00 | 100 | 417 | 204 | 89 | 829 | 210 | 370 | 54 | 0.16 | 0 | 0 | 75 | 73 | 0 | 74 |
| 2026-12-02 19:00 | 100 | 417 | 204 | 89 | 828 | 210 | 371 | 54 | 0.14 | 0 | 0 | 74 | 73 | 0 | 74 |
| 2026-12-02 20:00 | 100 | 418 | 204 | 88 | 823 | 209 | 367 | 55 | 0.14 | 0 | 0 | 73 | 72 | 0 | 73 |
| 2026-12-02 21:00 | 100 | 418 | 203 | 88 | 826 | 209 | 370 | 55 | 0.14 | 0 | 0 | 71 | 72 | 0 | 71 |
| 2026-12-02 22:00 | 100 | 418 | 204 | 88 | 830 | 211 | 374 | 53 | 0.14 | 0 | 0 | 71 | 71 | 0 | 71 |
| 2026-12-02 23:00 | 100 | 417 | 202 | 88 | 821 | 208 | 368 | 54 | 0.15 | 0 | 0 | 70 | 70 | 0 | 69 |
| 2026-12-03 | 100 | 420 | 203 | 88 | 818 | 207 | 367 | 53 | 0.14 | 0 | 0 | 69 | 68 | 0 | 68 |
| 2026-12-03 01:00 | 100 | 418 | 204 | 88 | 825 | 210 | 368 | 54 | 0.14 | 0 | 0 | 68 | 69 | 0 | 68 |
| 2026-12-03 02:00 | 100 | 418 | 203 | 89 | 833 | 211 | 373 | 54 | 0.14 | 0 | 0 | 67 | 68 | 0 | 67 |
| 2026-12-03 03:00 | 100 | 418 | 204 | 88 | 836 | 212 | 372 | 54 | 0.12 | 0 | 0 | 66 | 66 | 0 | 66 |
| 2026-12-03 04:00 | 100 | 418 | 203 | 88 | 838 | 211 | 375 | 53 | 0.15 | 0 | 0 | 64 | 65 | 0 | 65 |
| 2026-12-03 05:00 | 100 | 418 | 204 | 88 | 839 | 212 | 374 | 55 | 0.14 | 0 | 0 | 65 | 65 | 0 | 65 |
| 2026-12-03 06:00 | 100 | 417 | 204 | 88 | 841 | 213 | 374 | 54 | 0.14 | 0 | 0 | 65 | 64 | 0 | 64 |
| 2026-12-03 07:00 | 100 | 418 | 204 | 89 | 835 | 211 | 372 | 55 | 0.14 | 0 | 0 | 66 | 65 | 0 | 66 |
| 2026-12-03 08:00 | 100 | 418 | 203 | 88 | 829 | 209 | 368 | 54 | 0.14 | 0 | 0 | 65 | 66 | 0 | 66 |
| 2026-12-03 09:00 | 100 | 417 | 204 | 88 | 833 | 210 | 367 | 54 | 0.13 | 0 | 0 | 67 | 67 | 0 | 67 |

… (183 more rows and more columns in the original file)

**Sheet: Rack tickets**

| Trailer rack load tickets |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| As ticketed. Columns I to K are calculated. |   |   |   |   |   |   |   |   |   |
| Ticket | Date | Start | Finish | Trailer | Consignee | Net kg | Start time | Finish time | MMscf |
| R48214 | 2026-12-01 | 07:15 | 09:00 | GCT-104 | Pelican Welding Supply | 314 | 2026-12-01 07:15 | 2026-12-01 09:00 | 0.1303 |
| R48216 | 2026-12-01 | 08:15 | 09:45 | GCT-118 | Red Stick Cylinder Gas | 326 | 2026-12-01 08:15 | 2026-12-01 09:45 | 0.1353 |
| R48218 | 2026-12-01 | 11:00 | 12:30 | GCT-111 | Acadia Heat Treating | 348 | 2026-12-01 11:00 | 2026-12-01 12:30 | 0.1444 |
| R48219 | 2026-12-01 | 14:00 | 15:30 | GCT-133 | Amite Float Glass | 339 | 2026-12-01 14:00 | 2026-12-01 15:30 | 0.1407 |
| R48221 | 2026-12-01 | 15:30 | 17:00 | GCT-126 | Tensas Glass | 354 | 2026-12-01 15:30 | 2026-12-01 17:00 | 0.1469 |
| R48223 | 2026-12-01 | 16:45 | 18:15 | GCT-107 | Delacroix Point Generating | 359 | 2026-12-01 16:45 | 2026-12-01 18:15 | 0.149 |
| R48225 | 2026-12-01 | 17:15 | 19:00 | GCT-121 | Red Stick Cylinder Gas | 315 | 2026-12-01 17:15 | 2026-12-01 19:00 | 0.1307 |
| R48226 | 2026-12-01 | 19:00 | 20:45 | GCT-112 | Red Stick Cylinder Gas | 343 | 2026-12-01 19:00 | 2026-12-01 20:45 | 0.1423 |
| R48227 | 2026-12-01 | 20:45 | 22:15 | GCT-130 | Tensas Glass | 358 | 2026-12-01 20:45 | 2026-12-01 22:15 | 0.1486 |
| R48228 | 2026-12-02 | 05:45 | 07:15 | GCT-109 | Amite Float Glass | 352 | 2026-12-02 05:45 | 2026-12-02 07:15 | 0.1461 |
| R48229 | 2026-12-02 | 07:00 | 08:30 | GCT-115 | Pelican Welding Supply | 334 | 2026-12-02 07:00 | 2026-12-02 08:30 | 0.1386 |
| R48231 | 2026-12-02 | 08:30 | 10:15 | GCT-128 | Tensas Glass | 361 | 2026-12-02 08:30 | 2026-12-02 10:15 | 0.1498 |
| R48233 | 2026-12-02 | 09:45 | 11:30 | GCT-104 | Red Stick Cylinder Gas | 331 | 2026-12-02 09:45 | 2026-12-02 11:30 | 0.1374 |
| R48235 | 2026-12-02 | 10:45 | 12:15 | GCT-118 | Acadia Heat Treating | 351 | 2026-12-02 10:45 | 2026-12-02 12:15 | 0.1457 |
| R48237 | 2026-12-02 | 12:15 | 14:00 | GCT-111 | Acadia Heat Treating | 316 | 2026-12-02 12:15 | 2026-12-02 14:00 | 0.1311 |
| R48238 | 2026-12-02 | 16:00 | 17:45 | GCT-133 | Red Stick Cylinder Gas | 315 | 2026-12-02 16:00 | 2026-12-02 17:45 | 0.1307 |
| R48239 | 2026-12-02 | 18:00 | 19:30 | GCT-126 | Pelican Welding Supply | 353 | 2026-12-02 18:00 | 2026-12-02 19:30 | 0.1465 |
| R48240 | 2026-12-02 | 20:45 | 22:30 | GCT-107 | Pelican Welding Supply | 349 | 2026-12-02 20:45 | 2026-12-02 22:30 | 0.1448 |
| R48242 | 2026-12-02 | 21:30 | 23:15 | GCT-121 | Delacroix Point Generating | 339 | 2026-12-02 21:30 | 2026-12-02 23:15 | 0.1407 |
| R48244 | 2026-12-03 | 05:15 | 07:00 | GCT-112 | Tensas Glass | 347 | 2026-12-03 05:15 | 2026-12-03 07:00 | 0.144 |
| R48245 | 2026-12-03 | 07:45 | 09:45 | GCT-130 | Red Stick Cylinder Gas | 316 | 2026-12-03 07:45 | 2026-12-03 09:45 | 0.1311 |
| R48246 | 2026-12-03 | 10:00 | 11:45 | GCT-109 | Pelican Welding Supply | 361 | 2026-12-03 10:00 | 2026-12-03 11:45 | 0.1498 |
| R48247 | 2026-12-03 | 12:15 | 14:15 | GCT-115 | Amite Float Glass | 359 | 2026-12-03 12:15 | 2026-12-03 14:15 | 0.149 |
| R48249 | 2026-12-03 | 13:15 | 15:00 | GCT-128 | Acadia Heat Treating | 363 | 2026-12-03 13:15 | 2026-12-03 15:00 | 0.1507 |
| R48250 | 2026-12-03 | 15:15 | 16:45 | GCT-104 | Amite Float Glass | 314 | 2026-12-03 15:15 | 2026-12-03 16:45 | 0.1303 |
| R48251 | 2026-12-03 | 17:30 | 19:30 | GCT-118 | Red Stick Cylinder Gas | 327 | 2026-12-03 17:30 | 2026-12-03 19:30 | 0.1357 |
| R48252 | 2026-12-03 | 19:45 | 21:45 | GCT-111 | Delacroix Point Generating | 318 | 2026-12-03 19:45 | 2026-12-03 21:45 | 0.132 |
| R48254 | 2026-12-03 | 20:45 | 22:45 | GCT-133 | Pelican Welding Supply | 353 | 2026-12-03 20:45 | 2026-12-03 22:45 | 0.1465 |
| R48255 | 2026-12-04 | 05:30 | 07:15 | GCT-126 | Amite Float Glass | 360 | 2026-12-04 05:30 | 2026-12-04 07:15 | 0.1494 |
| R48256 | 2026-12-04 | 06:30 | 08:00 | GCT-107 | Pelican Welding Supply | 316 | 2026-12-04 06:30 | 2026-12-04 08:00 | 0.1311 |
| R48258 | 2026-12-04 | 09:00 | 10:30 | GCT-121 | Tensas Glass | 355 | 2026-12-04 09:00 | 2026-12-04 10:30 | 0.1473 |
| R48260 | 2026-12-04 | 10:15 | 12:00 | GCT-112 | Tensas Glass | 349 | 2026-12-04 10:15 | 2026-12-04 12:00 | 0.1448 |
| R48261 | 2026-12-04 | 12:00 | 13:45 | GCT-130 | Red Stick Cylinder Gas | 347 | 2026-12-04 12:00 | 2026-12-04 13:45 | 0.144 |
| R48263 | 2026-12-04 | 15:15 | 17:00 | GCT-109 | Delacroix Point Generating | 338 | 2026-12-04 15:15 | 2026-12-04 17:00 | 0.1403 |
| R48264 | 2026-12-04 | 16:00 | 17:45 | GCT-115 | Amite Float Glass | 357 | 2026-12-04 16:00 | 2026-12-04 17:45 | 0.1482 |
| R48266 | 2026-12-04 | 18:30 | 20:30 | GCT-128 | Acadia Heat Treating | 312 | 2026-12-04 18:30 | 2026-12-04 20:30 | 0.1295 |
| R48267 | 2026-12-04 | 19:15 | 21:15 | GCT-104 | Red Stick Cylinder Gas | 350 | 2026-12-04 19:15 | 2026-12-04 21:15 | 0.1453 |
| R48268 | 2026-12-05 | 05:30 | 07:30 | GCT-118 | Acadia Heat Treating | 352 | 2026-12-05 05:30 | 2026-12-05 07:30 | 0.1461 |
| R48269 | 2026-12-05 | 08:45 | 10:45 | GCT-111 | Pelican Welding Supply | 335 | 2026-12-05 08:45 | 2026-12-05 10:45 | 0.139 |
| R48271 | 2026-12-05 | 16:15 | 17:45 | GCT-133 | Red Stick Cylinder Gas | 364 | 2026-12-05 16:15 | 2026-12-05 17:45 | 0.1511 |
| R48272 | 2026-12-05 | 19:30 | 21:30 | GCT-126 | Delacroix Point Generating | 348 | 2026-12-05 19:30 | 2026-12-05 21:30 | 0.1444 |
| R48273 | 2026-12-05 | 20:15 | 22:15 | GCT-107 | Tensas Glass | 346 | 2026-12-05 20:15 | 2026-12-05 22:15 | 0.1436 |
| R48274 | 2026-12-05 | 21:30 | 23:15 | GCT-121 | Tensas Glass | 314 | 2026-12-05 21:30 | 2026-12-05 23:15 | 0.1303 |
| R48276 | 2026-12-06 | 10:45 | 12:15 | GCT-112 | Delacroix Point Generating | 335 | 2026-12-06 10:45 | 2026-12-06 12:15 | 0.139 |
| R48278 | 2026-12-06 | 14:30 | 16:30 | GCT-130 | Pelican Welding Supply | 328 | 2026-12-06 14:30 | 2026-12-06 16:30 | 0.1361 |
| R48280 | 2026-12-06 | 17:45 | 19:45 | GCT-109 | Amite Float Glass | 353 | 2026-12-06 17:45 | 2026-12-06 19:45 | 0.1465 |
| R48281 | 2026-12-06 | 18:30 | 20:15 | GCT-115 | Acadia Heat Treating | 320 | 2026-12-06 18:30 | 2026-12-06 20:15 | 0.1328 |
| R48283 | 2026-12-06 | 19:00 | 20:30 | GCT-128 | Amite Float Glass | 339 | 2026-12-06 19:00 | 2026-12-06 20:30 | 0.1407 |
| R48284 | 2026-12-06 | 20:45 | 22:30 | GCT-104 | Amite Float Glass | 333 | 2026-12-06 20:45 | 2026-12-06 22:30 | 0.1382 |
| R48286 | 2026-12-07 | 05:45 | 07:45 | GCT-118 | Amite Float Glass | 318 | 2026-12-07 05:45 | 2026-12-07 07:45 | 0.132 |
| R48287 | 2026-12-07 | 07:30 | 09:00 | GCT-111 | Amite Float Glass | 327 | 2026-12-07 07:30 | 2026-12-07 09:00 | 0.1357 |
| R48289 | 2026-12-07 | 08:15 | 10:15 | GCT-133 | Amite Float Glass | 318 | 2026-12-07 08:15 | 2026-12-07 10:15 | 0.132 |
| R48290 | 2026-12-07 | 11:15 | 13:00 | GCT-126 | Delacroix Point Generating | 342 | 2026-12-07 11:15 | 2026-12-07 13:00 | 0.1419 |
| R48292 | 2026-12-07 | 14:45 | 16:30 | GCT-107 | Tensas Glass | 336 | 2026-12-07 14:45 | 2026-12-07 16:30 | 0.1394 |
| R48293 | 2026-12-07 | 16:30 | 18:30 | GCT-121 | Tensas Glass | 317 | 2026-12-07 16:30 | 2026-12-07 18:30 | 0.1316 |
| R48295 | 2026-12-07 | 17:45 | 19:45 | GCT-112 | Pelican Welding Supply | 364 | 2026-12-07 17:45 | 2026-12-07 19:45 | 0.1511 |
| R48297 | 2026-12-07 | 18:15 | 20:15 | GCT-130 | Tensas Glass | 346 | 2026-12-07 18:15 | 2026-12-07 20:15 | 0.1436 |

… (29 more rows in the original file)

… (1 more sheets in the original file: Round sheets)
