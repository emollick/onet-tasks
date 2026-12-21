# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LDP-26-041\_Access\_Review\_Calculations.xlsx

[Open the file](output/LDP-26-041_Access_Review_Calculations.xlsx) · Excel workbook, 71 KB

**Sheet: Summary**

| Harwell Corner access review, LDP-26-041: summary of results |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| TS-14 Rev. 3, Level 2. Every figure on this sheet is a live link to the calculation sheets. |   |   |   |   |   |   |
| Result | Recommend Option B. Data and arithmetic checks: OK. |   |   |   |   |   |
|   | Option A |   | Option B |   | Option C |   |
| Access | Both driveways full movement |   | Driveway 1 right-in/right-out, Driveway 2 full |   | Driveway 2 only, full movement |   |
|   | AM | PM | AM | PM | AM | PM |
| 5.1 Spacing from signal |   |   |   |   |   |   |
| Driveway 1 (285 ft, minimum 250) | PASS | PASS | PASS | PASS | – | – |
| Driveway 2 (310 ft, minimum 150) | PASS | PASS | PASS | PASS | PASS | PASS |
| 5.2 Turn lanes |   |   |   |   |   |   |
| Driveway 1 right turns in, per hour | 81.0329 | 45.8254 | 81.0329 | 45.8254 | – | – |
| right-turn lane required (60)? | YES | no | YES | no | – | – |
| Driveway 1 left turns in, per hour | 49.4671 | 32.4746 | – | – | – | – |
| left-turn lane required (25)? | YES | YES | – | – | – | – |
| Driveway 2 right turns in, per hour | 11.5 | 7.9 | 60.9671 | 40.3746 | 142 | 86.2 |
| right-turn lane required (100)? | no | no | no | no | YES | no |
| Driveway 2 left turns in, per hour | 23 | 15.8 | 23 | 15.8 | 23 | 15.8 |
| left-turn lane required (40)? | no | no | no | no | no | no |
| Turn lane result | FAIL, lane does not fit |   | BUILD lane, fits |   | FAIL, lane does not fit |   |
| 5.3 Delay leaving the driveways, seconds per vehicle |   |   |   |   |   |   |
| Driveway 1 left turn out | 142.318 | 113.685 | – | – | – | – |
| Driveway 1 right turn out | 19.8167 | 15.2106 | 19.8167 | 15.2106 | – | – |
| Driveway 2 left turn out | 14.599 | 14.8322 | 17.4572 | 16.8568 | 22.1969 | 18.9132 |
| Driveway 2 right turn out | 10.0069 | 10.5829 | 10.1867 | 10.711 | 10.4964 | 10.8971 |
| Delay result (35 s or less) | FAIL, LOS F | FAIL, LOS F | PASS | PASS | PASS | PASS |
| 5.4 Critical volume at the signal, vehicles per hour (limit 1,400) |   |   |   |   |   |   |
| 2028 with site traffic | 1291.21 | 1294.83 | 1340.68 | 1313.78 | 1421.71 | 1313.78 |
| Status | Near, OK | Near, OK | Near, OK | Near, OK | OVER | Near, OK |
| Higher of the two peaks | 1294.83 |   | 1340.68 |   | 1421.71 |   |
| Critical volume result | PASS |   | PASS |   | BUILD EB right-turn lane at signal |   |
| 5.5 Left-turn bays at the signal, feet needed |   |   |   |   |   |   |
| Eastbound left (existing 175) | 150 | 175 | 150 | 175 | 150 | 175 |
| Westbound left (existing 300) | 150 | 200 | 225 | 250 | 225 | 250 |
| Northbound left (existing 125) | 125 | 125 | 225 | 200 | 225 | 200 |
| Southbound left (existing 125) | 125 | 100 | 125 | 100 | 125 | 100 |
| Bay result | PASS |   | BUILD longer NB bay, fits |   | BUILD longer NB bay, fits |   |
| 6. Choice |   |   |   |   |   |   |
| Can it be brought into compliance? | REJECT |   | Can comply |   | REJECT |   |
| Outcome | REJECT |   | RECOMMEND |   | REJECT |   |
| Work the applicant must build under Option B |   |   |   |   |   |   |
| Item | Full width, ft | Taper, ft | Total, ft | Measured from |   |   |
| EB right-turn lane at Driveway 1 | 150 | 100 | 250 | Driveway 1 centerline, going west |   |   |
| NB left-turn bay at signal (restripe) | 225 | 50 | 275 | Pruitt Street stop bar, going south |   |   |
| Raised right-in/right-out island at Driveway 1 | Standard Detail D-7, signs R3-2 and R5-1 |   |   |   |   |   |
| Critical volume in 2028 without the site: 1,255 AM, 1,267 PM. |   |   |   |   |   |   |
| Option C would also need an eastbound right-turn lane at the signal to get under 1,400. That lane alone does not save it, because the Driveway 2 right-turn lane still does not fit on Pruitt Street. See Sensitivity 3. |   |   |   |   |   |   |
| Prepared by: |   | Checked by: |   | Date: |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |
|---|---|---|---|---|---|
| Blue = typed from a source document. Change a blue cell and the workbook recalculates. |   |   |   |   |   |
| Item | Value | Unit | Source |   |   |
| Growth and count |   |   |   |   |   |
| Annual growth | 0.015 | per year | Scoping form item 4.1; TS-14 s.2 |   |   |
| Count year | 2026 |   | TMC-26-118, Thu 5/14/2026 |   |   |
| Opening year | 2028 |   | Scoping form |   |   |
| Growth factor | 1.0302 |   | Compounded |   |   |
| Cycle length, AM peak | 110 | s | TMC-26-118, Site tab (plan 2) |   |   |
| Cycle length, PM peak | 120 | s | TMC-26-118, Site tab (plan 5) |   |   |
| Site |   |   |   |   |   |
| Child care center (ITE 565) | 10.8 | 1,000 sf | Scoping form s.1 |   |   |
| Coffee shop with drive-through (ITE 937) | 2.33 | 1,000 sf | Scoping form s.1 |   |   |
| Trip rates (TS-14 s.3, ITE 11th Ed.) |   |   |   |   |   |
| 565 daily | 47.62 | per 1,000 sf | TS-14 s.3 table |   |   |
| 565 AM peak hour | 11 | per 1,000 sf | TS-14 s.3 table |   |   |
| 565 AM share entering | 0.53 |   | TS-14 s.3 table |   |   |
| 565 PM peak hour | 11.12 | per 1,000 sf | TS-14 s.3 table |   |   |
| 565 PM share entering | 0.47 |   | TS-14 s.3 table |   |   |
| 937 daily | 533.57 | per 1,000 sf | TS-14 s.3 table |   |   |
| 937 AM peak hour | 85.88 | per 1,000 sf | TS-14 s.3 table |   |   |
| 937 AM share entering | 0.51 |   | TS-14 s.3 table |   |   |
| 937 PM peak hour | 38.99 | per 1,000 sf | TS-14 s.3 table |   |   |
| 937 PM share entering | 0.5 |   | TS-14 s.3 table |   |   |
| 937 pass-by share, AM and PM | 0.5 |   | TS-14 s.3. Coffee shop only. Child care has none. |   |   |
| Primary trip distribution |   |   |   |   |   |
| West on Harwell Mill Road | 0.45 |   | Scoping form s.3, same entering and leaving |   |   |
| East on Harwell Mill Road | 0.25 |   | Scoping form s.3, same entering and leaving |   |   |
| South on Pruitt Street | 0.2 |   | Scoping form s.3, same entering and leaving |   |   |
| North on Pruitt Street | 0.1 |   | Scoping form s.3, same entering and leaving |   |   |
| Geometry (feet) |   |   |   |   |   |
| Signal stop bar to centerline of Driveway 1 | 285 | ft | Sheet C-2 |   |   |
| Signal stop bar to centerline of Driveway 2 | 310 | ft | Sheet C-2 |   |   |
| Harwell Mill Road frontage, stop bar to west property line | 560 | ft | Sheet C-2 |   |   |
| Driveway width | 36 | ft | Sheet C-2, note 1 |   |   |
| Existing EB left bay, full width | 175 | ft | Sheet C-2; TMC Site tab |   |   |
| Existing EB left bay taper | 100 | ft | Sheet C-2 |   |   |
| Existing WB left bay, full width | 300 | ft | Sheet C-2; TMC Site tab |   |   |
| Existing NB left bay, full width | 125 | ft | Sheet C-2; TMC Site tab |   |   |
| Existing SB left bay, full width | 125 | ft | TMC Site tab |   |   |
| Pavement width, both roads | 36 | ft | Pruitt St: Sheet C-2 note 3 (stop bar to 325 ft south). Harwell Mill Rd: scaled from C-2. |   |   |
| Right-of-way, Harwell Mill Road | 70 | ft | Sheet C-2 |   |   |
| Right-of-way, Pruitt Street | 60 | ft | Sheet C-2 |   |   |
| Dedication offered, Harwell Mill Road frontage | 15 | ft | Scoping form item 4.5; C-2 note 4 |   |   |
| Dedication offered, Pruitt Street | 0 | ft | None on the scoping form. Item 4.6 allows restriping of the existing pavement only. |   |   |
| Lane width | 12 | ft | Sheet C-2, note 2 |   |   |
| Width needed behind a new lane for curb and gutter | 2 | ft | Assumed; sidewalk would need more |   |   |
| Posted speed, Harwell Mill Road | 40 | mph | Sheet C-2; TMC Site tab |   |   |
| Posted speed, Pruitt Street | 30 | mph | Sheet C-2; TMC Site tab |   |   |
| TS-14 tests |   |   |   |   |   |
| 5.1 Minimum spacing, arterial | 250 | ft | Stop bar to driveway centerline |   |   |
| 5.1 Minimum spacing, collector | 150 | ft | Stop bar to driveway centerline |   |   |
| 5.3 Longest acceptable delay leaving driveway | 35 | s/veh | Level of service D |   |   |
| 5.4 Under capacity, up to | 1200 | veh/h |   |   |   |
| 5.4 Near capacity, acceptable, up to | 1400 | veh/h | Over this: not acceptable unless a lane is added at the signal |   |   |
| 5.5 Length per stored vehicle | 25 | ft |   |   |   |
| 5.5 Storage, multiple of average arrivals per cycle | 2 |   |   |   |   |
| 5.6 Citywide average crash rate, signals | 0.82 | per MEV | 2022 to 2024 |   |   |
| Level 2 from | 500 | trips/day | TS-14 s.1 |   |   |
| Level 3 from | 2500 | trips/day | TS-14 s.1 |   |   |

… (15 more rows in the original file)

**Sheet: Count**

| Turning count and peak hour |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TMC-26-118, Thu 5/14/2026, 15-minute volumes. Peak hour = highest four consecutive intervals for the whole intersection (TS-14 s.2). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| AM period |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Start | SBL | SBT | SBR | WBL | WBT | WBR | NBL | NBT | NBR | EBL | EBT | EBR | Total | Hour starting | Total as printed on count |
| 07:00 | 12 | 19 | 12 | 15 | 82 | 7 | 11 | 29 | 18 | 13 | 126 | 9 | 353 | 1832 | 353 |
| 07:15 | 14 | 24 | 16 | 17 | 104 | 10 | 14 | 30 | 21 | 16 | 138 | 12 | 416 | 2008 | 416 |
| 07:30 | 15 | 29 | 18 | 21 | 117 | 9 | 16 | 35 | 27 | 21 | 177 | 14 | 499 | 2098 | 499 |
| 07:45 | 17 | 35 | 19 | 23 | 124 | 14 | 17 | 44 | 32 | 23 | 200 | 16 | 564 | 2027 | 564 |
| 08:00 | 17 | 32 | 20 | 24 | 123 | 11 | 18 | 39 | 28 | 21 | 182 | 14 | 529 | 1827 | 529 |
| 08:15 | 17 | 28 | 17 | 18 | 118 | 12 | 17 | 40 | 25 | 21 | 179 | 14 | 506 |   | 506 |
| 08:30 | 12 | 24 | 15 | 16 | 95 | 9 | 14 | 30 | 25 | 18 | 158 | 12 | 428 |   | 428 |
| 08:45 | 12 | 24 | 14 | 16 | 78 | 8 | 13 | 29 | 20 | 16 | 123 | 11 | 364 |   | 364 |
| Peak interval no. | 3 | starts | 07:30 |   |   |   |   |   |   |   |   |   |   |   |   |
| Peak hour volume | 66 | 124 | 74 | 86 | 482 | 46 | 68 | 158 | 112 | 86 | 738 | 58 | 2098 |   |   |
| Peak 15 minutes | 564 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Peak hour factor | 0.93 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| PM period |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Start | SBL | SBT | SBR | WBL | WBT | WBR | NBL | NBT | NBR | EBL | EBT | EBR | Total | Hour starting | Total as printed on count |
| 16:00 | 11 | 34 | 21 | 24 | 159 | 12 | 13 | 27 | 18 | 17 | 121 | 16 | 473 | 1998 | 473 |
| 16:15 | 13 | 38 | 20 | 25 | 143 | 13 | 13 | 33 | 18 | 18 | 109 | 16 | 459 | 2124 | 459 |
| 16:30 | 12 | 41 | 21 | 27 | 155 | 15 | 16 | 35 | 22 | 22 | 136 | 18 | 520 | 2244 | 520 |
| 16:45 | 15 | 39 | 23 | 28 | 172 | 15 | 15 | 36 | 24 | 23 | 139 | 17 | 546 | 2278 | 546 |
| 17:00 | 14 | 45 | 25 | 31 | 204 | 17 | 16 | 37 | 23 | 24 | 143 | 20 | 599 | 2200 | 599 |
| 17:15 | 14 | 45 | 26 | 25 | 191 | 14 | 16 | 36 | 25 | 22 | 146 | 19 | 579 |   | 579 |
| 17:30 | 15 | 43 | 24 | 28 | 175 | 16 | 17 | 37 | 22 | 23 | 138 | 16 | 554 |   | 554 |
| 17:45 | 12 | 39 | 22 | 23 | 145 | 14 | 13 | 31 | 21 | 19 | 113 | 16 | 468 |   | 468 |
| Peak interval no. | 4 | starts | 16:45 |   |   |   |   |   |   |   |   |   |   |   |   |
| Peak hour volume | 58 | 172 | 98 | 112 | 742 | 62 | 64 | 146 | 94 | 92 | 566 | 72 | 2278 |   |   |
| Peak 15 minutes | 599 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Peak hour factor | 0.9508 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Conditions on the count day: clear, dry, schools in session. The one incident (stalled pickup, WB approach, 8:40 AM, about 3 min) and all four U-turns fell outside the peak hours used here. Heavy vehicles 2.1 to 3.8% AM and 1.4 to 2.5% PM by approach; TS-14 makes no adjustment for them. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Tubes**

| 48-hour tube counts and AADT |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| ATR-26-052, Wed 5/13 and Thu 5/14/2026. AADT = average daily volume x factor given with the count (TS-14 s.2). |   |   |   |   |   |   |   |   |   |
| Factor to AADT | 0.97 |   |   |   |   |   |   |   |   |
| Date | Hour start | W leg EB | W leg WB | E leg WB | E leg EB | S leg NB | S leg SB | N leg SB | N leg NB |
| 2026-05-13 | 00:00 | 76 | 57 | 53 | 82 | 29 | 22 | 24 | 25 |
| 2026-05-13 | 01:00 | 48 | 33 | 32 | 48 | 18 | 15 | 14 | 14 |
| 2026-05-13 | 02:00 | 37 | 26 | 28 | 42 | 16 | 12 | 11 | 13 |
| 2026-05-13 | 03:00 | 48 | 35 | 32 | 50 | 18 | 13 | 14 | 15 |
| 2026-05-13 | 04:00 | 98 | 65 | 63 | 103 | 37 | 28 | 27 | 31 |
| 2026-05-13 | 05:00 | 240 | 168 | 169 | 250 | 94 | 79 | 74 | 77 |
| 2026-05-13 | 06:00 | 510 | 368 | 399 | 550 | 215 | 167 | 163 | 177 |
| 2026-05-13 | 07:00 | 763 | 552 | 534 | 781 | 285 | 234 | 229 | 248 |
| 2026-05-13 | 08:00 | 768 | 536 | 524 | 813 | 291 | 226 | 231 | 250 |
| 2026-05-13 | 09:00 | 573 | 456 | 430 | 555 | 210 | 174 | 185 | 197 |
| 2026-05-13 | 10:00 | 511 | 417 | 401 | 479 | 191 | 168 | 155 | 165 |
| 2026-05-13 | 11:00 | 550 | 449 | 456 | 519 | 208 | 191 | 184 | 172 |
| 2026-05-13 | 12:00 | 582 | 498 | 523 | 588 | 229 | 221 | 201 | 205 |
| 2026-05-13 | 13:00 | 515 | 559 | 554 | 525 | 219 | 216 | 198 | 200 |
| 2026-05-13 | 14:00 | 557 | 611 | 566 | 587 | 240 | 240 | 219 | 213 |
| 2026-05-13 | 15:00 | 656 | 697 | 745 | 680 | 258 | 289 | 245 | 241 |
| 2026-05-13 | 16:00 | 673 | 794 | 775 | 655 | 267 | 330 | 280 | 274 |
| 2026-05-13 | 17:00 | 696 | 858 | 880 | 662 | 284 | 349 | 326 | 300 |
| 2026-05-13 | 18:00 | 575 | 667 | 759 | 566 | 250 | 295 | 279 | 231 |
| 2026-05-13 | 19:00 | 467 | 542 | 512 | 432 | 184 | 222 | 207 | 176 |
| 2026-05-13 | 20:00 | 358 | 408 | 425 | 346 | 146 | 162 | 160 | 143 |
| 2026-05-13 | 21:00 | 272 | 311 | 304 | 237 | 111 | 132 | 115 | 111 |
| 2026-05-13 | 22:00 | 179 | 214 | 228 | 183 | 75 | 91 | 80 | 76 |
| 2026-05-13 | 23:00 | 113 | 136 | 131 | 108 | 48 | 55 | 50 | 43 |
| 2026-05-14 | 00:00 | 78 | 55 | 53 | 80 | 28 | 25 | 24 | 25 |
| 2026-05-14 | 01:00 | 45 | 33 | 31 | 47 | 18 | 13 | 13 | 15 |
| 2026-05-14 | 02:00 | 38 | 27 | 28 | 41 | 16 | 11 | 11 | 12 |
| 2026-05-14 | 03:00 | 46 | 32 | 31 | 48 | 18 | 14 | 14 | 15 |
| 2026-05-14 | 04:00 | 89 | 67 | 63 | 97 | 35 | 28 | 27 | 30 |
| 2026-05-14 | 05:00 | 251 | 180 | 165 | 266 | 95 | 72 | 76 | 77 |
| 2026-05-14 | 06:00 | 536 | 394 | 355 | 552 | 204 | 169 | 158 | 170 |
| 2026-05-14 | 07:00 | 763 | 552 | 547 | 802 | 292 | 236 | 228 | 253 |
| 2026-05-14 | 08:00 | 776 | 537 | 526 | 792 | 298 | 235 | 234 | 256 |
| 2026-05-14 | 09:00 | 531 | 447 | 429 | 559 | 218 | 188 | 186 | 186 |
| 2026-05-14 | 10:00 | 509 | 407 | 417 | 509 | 185 | 165 | 168 | 164 |
| 2026-05-14 | 11:00 | 537 | 464 | 432 | 535 | 212 | 183 | 186 | 179 |
| 2026-05-14 | 12:00 | 566 | 534 | 519 | 566 | 234 | 216 | 203 | 206 |
| 2026-05-14 | 13:00 | 548 | 556 | 555 | 559 | 221 | 228 | 213 | 206 |
| 2026-05-14 | 14:00 | 577 | 594 | 575 | 572 | 225 | 244 | 230 | 221 |
| 2026-05-14 | 15:00 | 615 | 705 | 723 | 609 | 257 | 297 | 262 | 251 |
| 2026-05-14 | 16:00 | 645 | 764 | 786 | 631 | 268 | 326 | 288 | 264 |
| 2026-05-14 | 17:00 | 691 | 870 | 879 | 693 | 292 | 354 | 324 | 292 |
| 2026-05-14 | 18:00 | 591 | 742 | 703 | 547 | 245 | 294 | 272 | 244 |
| 2026-05-14 | 19:00 | 427 | 526 | 530 | 438 | 193 | 216 | 200 | 177 |
| 2026-05-14 | 20:00 | 338 | 408 | 418 | 341 | 135 | 175 | 152 | 140 |
| 2026-05-14 | 21:00 | 259 | 328 | 334 | 242 | 104 | 128 | 117 | 103 |
| 2026-05-14 | 22:00 | 169 | 225 | 212 | 169 | 76 | 84 | 78 | 71 |
| 2026-05-14 | 23:00 | 108 | 139 | 135 | 105 | 44 | 55 | 47 | 45 |
| 2-day total |   | 19598 | 19043 | 18969 | 19641 | 7836 | 7887 | 7382 | 7199 |
| AADT by direction |   | 9505.03 | 9235.85 | 9199.97 | 9525.89 | 3800.46 | 3825.2 | 3580.27 | 3491.51 |
| AADT by leg |   |   |   |   |   |   |   |   |   |
| West leg | 18740.9 |   |   |   |   |   |   |   |   |
| East leg | 18725.8 |   |   |   |   |   |   |   |   |
| South leg | 7625.65 |   |   |   |   |   |   |   |   |
| North leg | 7071.78 |   |   |   |   |   |   |   |   |
| Entering | 26085.7 | Four approaches: W leg EB, E leg WB, S leg NB, N leg SB |   |   |   |   |   |   |   |

**Sheet: TripGen**

| Trip generation |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| TS-14 s.3 average rates. Each use rounded to whole trips; entering rounded, leaving is the remainder. |   |   |   |   |   |   |   |
| Use | Daily | AM total | AM in | AM out | PM total | PM in | PM out |
| Child care center, 10,800 sf | 514 | 119 | 63 | 56 | 120 | 56 | 64 |
| Coffee shop with drive-through, 2,330 sf | 1243 | 200 | 102 | 98 | 91 | 46 | 45 |
| Total driveway trips | 1757 | 319 | 165 | 154 | 211 | 102 | 109 |
| Pass-by (coffee shop, nearest even number, half in, half out) |   | 100 | 50 | 50 | 46 | 23 | 23 |
| Primary trips |   | 219 | 115 | 104 | 165 | 79 | 86 |
| Review level (TS-14 s.1) | 2 |   |   |   |   |   |   |
| PM coffee shop: 91 trips split 50/50 is 46 in, 45 out after rounding; pass-by is 45.5, nearest even number 46. The other rounding choices move no result by more than 2 vehicles per hour. |   |   |   |   |   |   |   |
| No trip credit for the former garden center (scoping form). No internal capture (TS-14 s.3). |   |   |   |   |   |   |   |

**Sheet: Assignment**

| Trip assignment |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Routing tables: 1 = the trip makes this movement, -1 = the vehicle leaves a movement it makes today. Volume of a movement = sum of (trips x routing). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pass-by split by direction (arterial west leg, where it passes the site) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | AM | PM |   |   |   |   |   |   |   |   |   |   |   |   |   |
| EB on west leg, count | 882 | 730 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| WB on west leg, count | 624 | 904 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Share eastbound | 0.5857 | 0.4468 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Trips to assign, vehicles per hour |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stream | AM | PM |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Enter from west | 51.75 | 35.55 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Enter from east | 28.75 | 19.75 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Enter from south | 23 | 15.8 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Enter from north | 11.5 | 7.9 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Leave to west | 46.8 | 38.7 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Leave to east | 26 | 21.5 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Leave to south | 20.8 | 17.2 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Leave to north | 10.4 | 8.6 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pass-by, eastbound | 29.2829 | 10.2754 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pass-by, westbound | 20.7171 | 12.7246 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Option A: Driveway 1 full movement, Driveway 2 full movement |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stream | AM | PM | SBL | SBT | SBR | WBL | WBT | WBR | NBL | NBT | NBR | EBL | EBT | EBR | D1 left in |
| Enter from west | 51.75 | 35.55 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Enter from east | 28.75 | 19.75 |   |   |   |   | 1 |   |   |   |   |   |   |   | 1 |
| Enter from south | 23 | 15.8 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Enter from north | 11.5 | 7.9 |   | 1 |   |   |   |   |   |   |   |   |   |   |   |
| Leave to west | 46.8 | 38.7 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Leave to east | 26 | 21.5 |   |   |   |   |   |   |   |   |   |   | 1 |   |   |
| Leave to south | 20.8 | 17.2 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Leave to north | 10.4 | 8.6 |   |   |   |   |   |   |   | 1 |   |   |   |   |   |
| Pass-by, eastbound | 29.2829 | 10.2754 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pass-by, westbound | 20.7171 | 12.7246 |   |   |   |   |   |   |   |   |   |   |   |   | 1 |
| AM site volume |   |   | 0 | 11.5 | 0 | 0 | 28.75 | 0 | 0 | 10.4 | 0 | 0 | 26 | 0 | 49.4671 |
| PM site volume |   |   | 0 | 7.9 | 0 | 0 | 19.75 | 0 | 0 | 8.6 | 0 | 0 | 21.5 | 0 | 32.4746 |
| Option B: Driveway 1 right-in/right-out, Driveway 2 full movement |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stream | AM | PM | SBL | SBT | SBR | WBL | WBT | WBR | NBL | NBT | NBR | EBL | EBT | EBR | D1 left in |
| Enter from west | 51.75 | 35.55 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Enter from east | 28.75 | 19.75 |   |   |   | 1 |   |   |   |   |   |   |   |   |   |
| Enter from south | 23 | 15.8 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Enter from north | 11.5 | 7.9 |   | 1 |   |   |   |   |   |   |   |   |   |   |   |
| Leave to west | 46.8 | 38.7 |   |   |   |   |   |   | 1 |   |   |   |   |   |   |
| Leave to east | 26 | 21.5 |   |   |   |   |   |   |   |   |   |   | 1 |   |   |
| Leave to south | 20.8 | 17.2 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Leave to north | 10.4 | 8.6 |   |   |   |   |   |   |   | 1 |   |   |   |   |   |
| Pass-by, eastbound | 29.2829 | 10.2754 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pass-by, westbound | 20.7171 | 12.7246 |   |   |   | 1 | -1 |   | 1 |   |   |   |   |   |   |
| AM site volume |   |   | 0 | 11.5 | 0 | 49.4671 | -20.7171 | 0 | 67.5171 | 10.4 | 0 | 0 | 26 | 0 | 0 |
| PM site volume |   |   | 0 | 7.9 | 0 | 32.4746 | -12.7246 | 0 | 51.4246 | 8.6 | 0 | 0 | 21.5 | 0 | 0 |
| Option C: no Driveway 1, Driveway 2 full movement |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stream | AM | PM | SBL | SBT | SBR | WBL | WBT | WBR | NBL | NBT | NBR | EBL | EBT | EBR | D1 left in |
| Enter from west | 51.75 | 35.55 |   |   |   |   |   |   |   |   |   |   |   | 1 |   |
| Enter from east | 28.75 | 19.75 |   |   |   | 1 |   |   |   |   |   |   |   |   |   |
| Enter from south | 23 | 15.8 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Enter from north | 11.5 | 7.9 |   | 1 |   |   |   |   |   |   |   |   |   |   |   |
| Leave to west | 46.8 | 38.7 |   |   |   |   |   |   | 1 |   |   |   |   |   |   |
| Leave to east | 26 | 21.5 |   |   |   |   |   |   |   |   | 1 |   |   |   |   |
| Leave to south | 20.8 | 17.2 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Leave to north | 10.4 | 8.6 |   |   |   |   |   |   |   | 1 |   |   |   |   |   |
| Pass-by, eastbound | 29.2829 | 10.2754 |   |   |   |   |   |   |   |   | 1 |   | -1 | 1 |   |
| Pass-by, westbound | 20.7171 | 12.7246 |   |   |   | 1 | -1 |   | 1 |   |   |   |   |   |   |
| AM site volume |   |   | 0 | 11.5 | 0 | 49.4671 | -20.7171 | 0 | 67.5171 | 10.4 | 55.2829 | 0 | -29.2829 | 81.0329 | 0 |

… (1 more rows and more columns in the original file)

**Sheet: Volumes**

| Signal turning volumes, peak hours |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| 2028 = count x growth factor + site traffic. Vehicles per hour. Decimals carried; shown to 0.1. |   |   |   |   |   |   |   |   |
| AM peak hour |   |   |   |   |   |   |   |   |
| Movement | 2026 count | 2028 no build | Site, Option A | Site, Option B | Site, Option C | 2028 with A | 2028 with B | 2028 with C |
| SBL | 66 | 67.9948 | 0 | 0 | 0 | 67.9948 | 67.9948 | 67.9948 |
| SBT | 124 | 127.748 | 11.5 | 11.5 | 11.5 | 139.248 | 139.248 | 139.248 |
| SBR | 74 | 76.2366 | 0 | 0 | 0 | 76.2366 | 76.2366 | 76.2366 |
| WBL | 86 | 88.5994 | 0 | 49.4671 | 49.4671 | 88.5994 | 138.066 | 138.066 |
| WBT | 482 | 496.568 | 28.75 | -20.7171 | -20.7171 | 525.318 | 475.851 | 475.851 |
| WBR | 46 | 47.3903 | 0 | 0 | 0 | 47.3903 | 47.3903 | 47.3903 |
| NBL | 68 | 70.0553 | 0 | 67.5171 | 67.5171 | 70.0553 | 137.572 | 137.572 |
| NBT | 158 | 162.776 | 10.4 | 10.4 | 10.4 | 173.175 | 173.175 | 173.175 |
| NBR | 112 | 115.385 | 0 | 0 | 55.2829 | 115.385 | 115.385 | 170.668 |
| EBL | 86 | 88.5994 | 0 | 0 | 0 | 88.5994 | 88.5994 | 88.5994 |
| EBT | 738 | 760.306 | 26 | 26 | -29.2829 | 786.306 | 786.306 | 731.023 |
| EBR | 58 | 59.7531 | 0 | 0 | 81.0329 | 59.7531 | 59.7531 | 140.786 |
| Total | 2098 | 2161.41 | 76.65 | 144.167 | 225.2 | 2238.06 | 2305.58 | 2386.61 |
| PM peak hour |   |   |   |   |   |   |   |   |
| Movement | 2026 count | 2028 no build | Site, Option A | Site, Option B | Site, Option C | 2028 with A | 2028 with B | 2028 with C |
| SBL | 58 | 59.7531 | 0 | 0 | 0 | 59.7531 | 59.7531 | 59.7531 |
| SBT | 172 | 177.199 | 7.9 | 7.9 | 7.9 | 185.099 | 185.099 | 185.099 |
| SBR | 98 | 100.962 | 0 | 0 | 0 | 100.962 | 100.962 | 100.962 |
| WBL | 112 | 115.385 | 0 | 32.4746 | 32.4746 | 115.385 | 147.86 | 147.86 |
| WBT | 742 | 764.427 | 19.75 | -12.7246 | -12.7246 | 784.177 | 751.702 | 751.702 |
| WBR | 62 | 63.874 | 0 | 0 | 0 | 63.874 | 63.874 | 63.874 |
| NBL | 64 | 65.9344 | 0 | 51.4246 | 51.4246 | 65.9344 | 117.359 | 117.359 |
| NBT | 146 | 150.413 | 8.6 | 8.6 | 8.6 | 159.013 | 159.013 | 159.013 |
| NBR | 94 | 96.8411 | 0 | 0 | 31.7754 | 96.8411 | 96.8411 | 128.617 |
| EBL | 92 | 94.7807 | 0 | 0 | 0 | 94.7807 | 94.7807 | 94.7807 |
| EBT | 566 | 583.107 | 21.5 | 21.5 | -10.2754 | 604.607 | 604.607 | 572.832 |
| EBR | 72 | 74.1762 | 0 | 0 | 45.8254 | 74.1762 | 74.1762 | 120.002 |
| Total | 2278 | 2346.85 | 57.75 | 109.175 | 155 | 2404.6 | 2456.03 | 2501.85 |

**Sheet: Driveways**

| Driveway tests: spacing, turn lanes, delay (TS-14 5.1 to 5.3, Appendix A) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| A dash means the movement does not exist under that option. |   |   |   |   |   |   |
|   | A, AM | A, PM | B, AM | B, PM | C, AM | C, PM |
| 5.1 Spacing from the signal stop bar |   |   |   |   |   |   |
| Driveway 1 offset, ft | 285 | 285 | 285 | 285 | – | – |
| Minimum, arterial, ft | 250 | 250 | 250 | 250 | – | – |
| Driveway 1 | PASS | PASS | PASS | PASS | – | – |
| Driveway 2 offset, ft | 310 | 310 | 310 | 310 | 310 | 310 |
| Minimum, collector, ft | 150 | 150 | 150 | 150 | 150 | 150 |
| Driveway 2 | PASS | PASS | PASS | PASS | PASS | PASS |
| Driveway 1, Harwell Mill Road: volumes, vehicles per hour |   |   |   |   |   |   |
| Left in | 49.4671 | 32.4746 | – | – | – | – |
| Right in | 81.0329 | 45.8254 | 81.0329 | 45.8254 | – | – |
| Left out | 67.5171 | 51.4246 | – | – | – | – |
| Right out | 55.2829 | 31.7754 | 55.2829 | 31.7754 | – | – |
| Near-side (EB) through passing driveway | 879.376 | 741.789 | 879.376 | 741.789 | – | – |
| Far-side (WB) through passing driveway | 622.143 | 918.599 | 689.66 | 970.023 | – | – |
| Driveway 1: 5.2 turn lanes |   |   |   |   |   |   |
| Roadway AADT | 18740.9 | 18740.9 | 18740.9 | 18740.9 | – | – |
| Right-turn lane at, per hour | 60 | 60 | 60 | 60 | – | – |
| Right-turn lane required? | YES | no | YES | no | – | – |
| Left-turn lane at, per hour | 25 | 25 | – | – | – | – |
| Left-turn lane required? | YES | YES | – | – | – | – |
| Driveway 1: 5.3 delay (volumes divided by peak hour factor) |   |   |   |   |   |   |
| Peak hour factor | 0.93 | 0.9508 | 0.93 | 0.9508 | – | – |
| Left turn in: conflicting flow | 1032.74 | 828.413 | – | – | – | – |
| capacity | 680.669 | 811.782 | – | – | – | – |
| v/c | 0.0781 | 0.0421 | – | – | – | – |
| Right turn out: conflicting flow | 989.169 | 804.313 | 989.169 | 804.313 | – | – |
| capacity | 302.035 | 385.93 | 302.035 | 385.93 | – | – |
| v/c | 0.1968 | 0.0866 | 0.1968 | 0.0866 | – | – |
| delay, s/veh | 19.8167 | 15.2106 | 19.8167 | 15.2106 | – | – |
| level of service | C | C | C | C | – | – |
| Left turn out: conflicting flow | 1764.55 | 1838.81 | – | – | – | – |
| capacity (x 1 - v/c of left turn in) | 86.1071 | 80.4811 | – | – | – | – |
| v/c | 0.8432 | 0.6721 | – | – | – | – |
| delay, s/veh | 142.318 | 113.685 | – | – | – | – |
| level of service | F | F | – | – | – | – |
| Driveway 1 delay test, 35 s or less | FAIL | FAIL | PASS | PASS | – | – |
| Driveway 2, Pruitt Street: volumes, vehicles per hour |   |   |   |   |   |   |
| Left in | 23 | 15.8 | 23 | 15.8 | 23 | 15.8 |
| Right in | 11.5 | 7.9 | 60.9671 | 40.3746 | 142 | 86.2 |
| Left out | 10.4 | 8.6 | 77.9171 | 60.0246 | 133.2 | 91.8 |
| Right out | 20.8 | 17.2 | 20.8 | 17.2 | 20.8 | 17.2 |
| Near-side (SB) through passing driveway | 276.1 | 366.76 | 276.1 | 366.76 | 276.1 | 366.76 |
| Far-side (NB) through passing driveway | 348.216 | 313.188 | 348.216 | 313.188 | 348.216 | 313.188 |
| Driveway 2: 5.2 turn lanes |   |   |   |   |   |   |
| Roadway AADT | 7625.65 | 7625.65 | 7625.65 | 7625.65 | 7625.65 | 7625.65 |
| Right-turn lane at, per hour | 100 | 100 | 100 | 100 | 100 | 100 |
| Right-turn lane required? | no | no | no | no | YES | no |
| Left-turn lane at, per hour | 40 | 40 | 40 | 40 | 40 | 40 |
| Left-turn lane required? | no | no | no | no | no | no |
| Driveway 2: 5.3 delay (volumes divided by peak hour factor) |   |   |   |   |   |   |
| Peak hour factor | 0.93 | 0.9508 | 0.93 | 0.9508 | 0.93 | 0.9508 |
| Left turn in: conflicting flow | 309.259 | 394.067 | 362.452 | 428.224 | 449.587 | 476.423 |
| capacity | 1262.73 | 1175.47 | 1207.3 | 1141.99 | 1121.51 | 1096.29 |
| v/c | 0.0196 | 0.0141 | 0.0205 | 0.0146 | 0.0221 | 0.0152 |
| Right turn out: conflicting flow | 303.076 | 389.913 | 329.673 | 406.991 | 373.24 | 431.091 |
| capacity | 741.369 | 662.913 | 716.44 | 648.448 | 677.331 | 628.551 |
| v/c | 0.0302 | 0.0273 | 0.0312 | 0.0279 | 0.033 | 0.0288 |

… (19 more rows in the original file)

**Sheet: Signal**

| Signal no. 37: critical volume and left-turn bays (TS-14 5.4, 5.5) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Each left turn + opposing through-and-right per lane; larger sum for each street; two streets added. One shared through/right lane per approach. |   |   |   |   |   |   |   |   |
|   | No build, AM | No build, PM | A, AM | A, PM | B, AM | B, PM | C, AM | C, PM |
| 5.4 Critical volume, vehicles per hour |   |   |   |   |   |   |   |   |
| EB left + WB through and right | 632.558 | 923.082 | 661.308 | 942.832 | 611.841 | 910.357 | 611.841 | 910.357 |
| WB left + EB through and right | 908.659 | 772.669 | 934.659 | 794.169 | 984.126 | 826.643 | 1009.88 | 840.693 |
| Harwell Mill Road, larger | 908.659 | 923.082 | 934.659 | 942.832 | 984.126 | 910.357 | 1009.88 | 910.357 |
| NB left + SB through and right | 274.04 | 344.095 | 285.54 | 351.995 | 353.057 | 403.42 | 353.057 | 403.42 |
| SB left + NB through and right | 346.156 | 307.007 | 356.556 | 315.607 | 356.556 | 315.607 | 411.839 | 347.382 |
| Pruitt Street, larger | 346.156 | 344.095 | 356.556 | 351.995 | 356.556 | 403.42 | 411.839 | 403.42 |
| Critical volume | 1254.81 | 1267.18 | 1291.21 | 1294.83 | 1340.68 | 1313.78 | 1421.71 | 1313.78 |
| Status | Near, OK | Near, OK | Near, OK | Near, OK | Near, OK | Near, OK | OVER | Near, OK |
| Higher peak for the option | 1267.18 |   | 1294.83 |   | 1340.68 |   | 1421.71 |   |
| Same test with an eastbound right-turn lane added at the signal (Option B or C) |   |   |   |   |   |   |   |   |
| WB left + larger of EB through, EB right | – | – | – | – | 924.372 | 752.467 | 869.09 | 720.692 |
| Critical volume with the lane | – | – | – | – | 1280.93 | 1313.78 | 1280.93 | 1313.78 |
| Higher peak for the option |   |   |   |   | 1313.78 |   | 1313.78 |   |
| 5.5 Left-turn bays: 2 x average lefts per cycle x 25 ft, rounded up to 25 ft |   |   |   |   |   |   |   |   |
| Cycle length, s | 110 | 120 | 110 | 120 | 110 | 120 | 110 | 120 |
| EB left volume, per hour | 88.5994 | 94.7807 | 88.5994 | 94.7807 | 88.5994 | 94.7807 | 88.5994 | 94.7807 |
| storage needed, ft | 135.36 | 157.968 | 135.36 | 157.968 | 135.36 | 157.968 | 135.36 | 157.968 |
| rounded up, ft | 150 | 175 | 150 | 175 | 150 | 175 | 150 | 175 |
| existing bay | OK, EB 175 | OK, EB 175 | OK, EB 175 | OK, EB 175 | OK, EB 175 | OK, EB 175 | OK, EB 175 | OK, EB 175 |
| WB left volume, per hour | 88.5994 | 115.385 | 88.5994 | 115.385 | 138.066 | 147.86 | 138.066 | 147.86 |
| storage needed, ft | 135.36 | 192.309 | 135.36 | 192.309 | 210.935 | 246.433 | 210.935 | 246.433 |
| rounded up, ft | 150 | 200 | 150 | 200 | 225 | 250 | 225 | 250 |
| existing bay | OK, WB 300 | OK, WB 300 | OK, WB 300 | OK, WB 300 | OK, WB 300 | OK, WB 300 | OK, WB 300 | OK, WB 300 |
| NB left volume, per hour | 70.0553 | 65.9344 | 70.0553 | 65.9344 | 137.572 | 117.359 | 137.572 | 117.359 |
| storage needed, ft | 107.029 | 109.891 | 107.029 | 109.891 | 210.18 | 195.598 | 210.18 | 195.598 |
| rounded up, ft | 125 | 125 | 125 | 125 | 225 | 200 | 225 | 200 |
| existing bay | OK, NB 125 | OK, NB 125 | OK, NB 125 | OK, NB 125 | SHORT, 125 | SHORT, 125 | SHORT, 125 | SHORT, 125 |
| SB left volume, per hour | 67.9948 | 59.7531 | 67.9948 | 59.7531 | 67.9948 | 59.7531 | 67.9948 | 59.7531 |
| storage needed, ft | 103.881 | 99.5884 | 103.881 | 99.5884 | 103.881 | 99.5884 | 103.881 | 99.5884 |
| rounded up, ft | 125 | 100 | 125 | 100 | 125 | 100 | 125 | 100 |
| existing bay | OK, SB 125 | OK, SB 125 | OK, SB 125 | OK, SB 125 | OK, SB 125 | OK, SB 125 | OK, SB 125 | OK, SB 125 |
| Northbound left bay after lengthening |   |   |   |   |   |   |   |   |
| New full width, ft (longer of the two peaks) |   |   | 125 | 125 | 225 | 225 | 225 | 225 |
| New full width + taper, ft from stop bar |   |   | 175 | 175 | 275 | 275 | 275 | 275 |
| Near edge of Driveway 2, ft from stop bar |   |   | 292 | 292 | 292 | 292 | 292 | 292 |
| Bay and taper end short of Driveway 2? |   |   | OK | OK | OK | OK | OK | OK |

**Sheet: Queues**

| Observed queues and what they mean for the driveways |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Information for the engineer. TS-14 has no queue test; 2028 figures are a simple volume scaling, not a simulation. |   |   |   |   |   |   |   |   |
| Observed maximum queue, vehicles per lane (TMC-26-118, Queues tab) |   |   |   |   |   |   |   |   |
| Interval start | EB L | EB T/R | WB L | WB T/R | NB L | NB T/R | SB L | SB T/R |
| 7:30 AM | 4 | 10 | 4 | 6 | 4 | 6 | 3 | 5 |
| 7:45 AM | 5 | 13 | 5 | 8 | 4 | 8 | 4 | 6 |
| 8:00 AM | 4 | 12 | 4 | 7 | 4 | 7 | 3 | 5 |
| 8:15 AM | 4 | 11 | 4 | 7 | 3 | 6 | 3 | 5 |
| 4:45 PM | 4 | 8 | 5 | 11 | 4 | 6 | 3 | 7 |
| 5:00 PM | 6 | 9 | 7 | 13 | 4 | 7 | 4 | 8 |
| 5:15 PM | 5 | 9 | 6 | 14 | 4 | 7 | 3 | 8 |
| 5:30 PM | 5 | 8 | 6 | 12 | 3 | 6 | 3 | 7 |
| AM maximum | 5 | 13 | 5 | 8 | 4 | 8 | 4 | 6 |
| PM maximum | 6 | 9 | 7 | 14 | 4 | 7 | 4 | 8 |
| AM, ft | 125 | 325 | 125 | 200 | 100 | 200 | 100 | 150 |
| PM, ft | 150 | 225 | 175 | 350 | 100 | 175 | 100 | 200 |
| Estimated maximum queue in 2028 = observed x (2028 volume / 2026 count), rounded up to whole vehicles, ft |   |   |   |   |   |   |   |   |
| Lane and peak | Observed 2026 | No build | Option A | Option B | Option C | Compare with, ft |   |   |
| EB through/right, AM | 325 | 350 | 350 | 350 | 375 | 285 | Driveway 1 centerline |   |
| EB through/right, PM | 225 | 250 | 250 | 250 | 250 | 285 | Driveway 1 centerline |   |
| WB through/right, AM | 200 | 225 | 225 | 200 | 200 | 300 | Length of WB left bay |   |
| WB through/right, PM | 350 | 375 | 375 | 375 | 375 | 300 | Length of WB left bay |   |
| NB left, AM | 100 | 125 | 125 | 225 | 225 | 125 | Existing NB left bay |   |
| NB left, PM | 100 | 125 | 125 | 200 | 200 | 125 | Existing NB left bay |   |
| NB through/right, AM | 200 | 225 | 225 | 225 | 275 | 292 | Near edge of Driveway 2 |   |
| NB through/right, PM | 175 | 200 | 200 | 200 | 225 | 292 | Near edge of Driveway 2 |   |
| Reading |   |   |   |   |   |   |   |   |
| 1. Yellow = queue longer than the comparison length. The AM eastbound queue already reaches past Driveway 1 (285 ft). Any left turn in or out of Driveway 1 would have to cross that standing queue. The Appendix A delay method does not see this, so real delay under Option A would be worse than … |   |   |   |   |   |   |   |   |
| 2. Under Option B, drivers turning right out of Driveway 1 will wait for a gap when the AM queue is standing. Full width of the Option B right-turn lane starts 435 ft from the stop bar and its taper 535 ft, both behind the estimated queue, so entering drivers can get around it. |   |   |   |   |   |   |   |   |
| 3. The PM westbound through queue already extends past the 300 ft westbound left bay. Westbound lefts can be held out of the bay although the bay itself meets TS-14 5.5 in every option. This is existing and is a signal timing matter, not an applicant item. |   |   |   |   |   |   |   |   |

**Sheet: Crashes**

| Crash listing, 6/1/2023 to 5/31/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Larkmoor PD reports, pulled 7/8/2026. Location = feet and direction from center of intersection. Column N is the pattern group assigned in this review from columns E to M. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Report no. | Date | Day | Time | Location | Veh directions | Manner of collision | Injured | Severity | Surface | Light | Int. rel. | Remarks | Pattern group |
| 23-02092 | 2023-06-09 | Fri | 17:22 | At | EB/EB | Rear end | 0 | PDO | Dry | Daylight | Y | Stopped for red | Other |
| 23-02626 | 2023-07-21 | Fri | 08:04 | 180 W | EB/EB | Rear end | 1 | Injury | Dry | Daylight | Y | Back of signal queue | Back of queue, EB |
| 23-03150 | 2023-08-30 | Wed | 14:40 | At | WB/EB | Left turn | 1 | Injury | Dry | Daylight | Y | WB left failed to yield to EB through | Left turn at signal |
| 23-03353 | 2023-09-14 | Thu | 17:51 | 240 E | WB/WB | Rear end | 0 | PDO | Dry | Daylight | Y | Back of signal queue | Back of queue, WB |
| 23-03633 | 2023-10-06 | Fri | 07:48 | 355 W | EB/EB | Rear end | 0 | PDO | Dry | Daylight | N | Lead veh stopped in lane to turn left into Larkmoor Tire | Larkmoor Tire driveway |
| 23-03981 | 2023-11-02 | Thu | 18:15 | At | NB/WB | Angle | 2 | Injury | Wet | Dark-lit | Y | NB ran red | Other |
| 23-04323 | 2023-11-28 | Tue | 12:10 | 60 S | NB/NB | Rear end | 0 | PDO | Dry | Daylight | Y |   | Other |
| 23-04540 | 2023-12-15 | Fri | 17:35 | At | WB/WB | Rear end | 0 | PDO | Wet | Dark-lit | Y |   | Other |
| 24-00254 | 2024-01-19 | Fri | 08:12 | 290 W | EB/EB | Rear end | 0 | PDO | Wet | Daylight | Y | Back of signal queue | Back of queue, EB |
| 24-00497 | 2024-02-07 | Wed | 16:58 | At | EB/WB | Left turn | 0 | PDO | Dry | Daylight | Y | EB left on permissive | Left turn at signal |
| 24-00849 | 2024-03-05 | Tue | 13:25 | 370 W | EB/SB | Angle | 1 | Injury | Dry | Daylight | N | Left out of Larkmoor Tire drive, struck by EB | Larkmoor Tire driveway |
| 24-01068 | 2024-03-22 | Fri | 07:55 | 210 W | EB/EB | Rear end | 0 | PDO | Dry | Daylight | Y | Back of signal queue | Back of queue, EB |
| 24-01426 | 2024-04-18 | Thu | 17:08 | At | SB/SB | Rear end | 0 | PDO | Dry | Daylight | Y |   | Other |
| 24-01988 | 2024-05-31 | Fri | 15:30 | 130 E | WB/WB | Sideswipe same dir | 0 | PDO | Dry | Daylight | Y | Lane change into left bay | Other |
| 24-02306 | 2024-06-25 | Tue | 11:05 | At | EB/EB | Rear end | 0 | PDO | Dry | Daylight | Y |   | Other |
| 24-02938 | 2024-08-13 | Tue | 07:41 | 260 W | EB/EB | Rear end | 1 | Injury | Dry | Daylight | Y | Back of signal queue, 3 veh | Back of queue, EB |
| 24-03229 | 2024-09-04 | Wed | 17:44 | At | WB/EB | Left turn | 1 | Injury | Dry | Daylight | Y | WB left on permissive | Left turn at signal |
| 24-03525 | 2024-09-27 | Fri | 21:20 | 430 W | EB | Fixed object | 0 | PDO | Wet | Dark-not lit | N | Left roadway, struck sign | Other |
| 24-03858 | 2024-10-22 | Tue | 08:09 | 350 W | EB/EB | Rear end | 1 | Injury | Dry | Daylight | N | Lead veh waiting to turn left into Larkmoor Tire | Larkmoor Tire driveway |
| 24-04157 | 2024-11-14 | Thu | 17:30 | At | WB/WB | Rear end | 0 | PDO | Dry | Dark-lit | Y |   | Other |
| 24-04441 | 2024-12-06 | Fri | 16:49 | 75 N | SB/SB | Rear end | 0 | PDO | Dry | Daylight | Y |   | Other |
| 25-00299 | 2025-01-23 | Thu | 07:58 | At | EB/NB | Angle | 1 | Injury | Dry | Daylight | Y | EB ran red | Other |
| 25-00550 | 2025-02-11 | Tue | 08:21 | 195 W | EB/EB | Rear end | 0 | PDO | Wet | Daylight | Y | Back of signal queue | Back of queue, EB |
| 25-01033 | 2025-03-20 | Thu | 17:15 | 280 E | WB/WB | Rear end | 1 | Injury | Dry | Daylight | Y | Back of signal queue | Back of queue, WB |
| 25-01592 | 2025-05-02 | Fri | 12:35 | 365 W | EB/SB | Angle | 0 | PDO | Dry | Daylight | N | Left out of Larkmoor Tire drive | Larkmoor Tire driveway |
| 25-01939 | 2025-05-29 | Thu | 10:50 | 210 S | NB/NB | Rear end | 0 | PDO | Dry | Daylight | N | Lead veh slowed for dog in road | Other |
| 25-02581 | 2025-07-17 | Thu | 17:39 | At | EB/WB | Left turn | 0 | PDO | Dry | Daylight | Y | EB left on permissive | Left turn at signal |
| 25-03098 | 2025-08-26 | Tue | 07:52 | 275 W | EB/EB | Rear end | 0 | PDO | Dry | Daylight | Y | Back of signal queue | Back of queue, EB |
| 25-03670 | 2025-10-09 | Thu | 18:40 | At | WB/ped | Pedestrian | 1 | Injury | Dry | Dark-lit | Y | Ped in N leg crosswalk, WB right on red | Other |
| 25-04196 | 2025-11-18 | Tue | 17:20 | At | WB/WB | Rear end | 0 | PDO | Dry | Dark-lit | Y |   | Other |
| 26-00204 | 2026-01-15 | Thu | 08:02 | 360 W | EB/EB | Rear end | 1 | Injury | Dry | Daylight | N | Lead veh stopped to turn left into Larkmoor Tire | Larkmoor Tire driveway |
| 26-00725 | 2026-02-24 | Tue | 13:15 | At | NB/SB | Left turn | 0 | PDO | Wet | Daylight | Y | NB left on permissive | Left turn at signal |
| 26-01117 | 2026-03-26 | Thu | 07:46 | 230 W | EB/EB | Rear end | 0 | PDO | Dry | Daylight | Y | Back of signal queue | Back of queue, EB |
| 26-01665 | 2026-05-08 | Fri | 17:26 | At | WB/WB | Rear end | 0 | PDO | Dry | Daylight | Y |   | Other |

**Sheet: CrashSummary**

| Crash summary and rate (TS-14 5.6) |   |   |   |   |
|---|---|---|---|---|
| By type and severity |   |   |   |   |
| Type | Injury | PDO | Total | Where |
| Rear end | 5 | 17 | 22 |   |
| Left turn | 2 | 3 | 5 |   |
| Angle | 3 | 1 | 4 |   |
| Sideswipe same dir | 0 | 1 | 1 |   |
| Pedestrian | 1 | 0 | 1 |   |
| Fixed object | 0 | 1 | 1 |   |
| All crashes | 11 | 23 | 34 | Persons injured: 12. No fatal crashes listed. |
| Intersection-related (coded Y) | 8 | 19 | 27 | Includes signal queue, as coded by officer |
| Intersection crash rate |   |   |   |   |
| Intersection-related crashes | 27 |   |   |   |
| Entering AADT | 26085.7 |   |   |   |
| Days (36 months) | 1095 |   |   |   |
| Million entering vehicles | 28.5639 |   |   |   |
| Rate per million entering vehicles | 0.9453 |   |   |   |
| Citywide average, signals | 0.82 |   |   |   |
| Ratio to citywide average | 1.1527 |   |   |   |
| Patterns that bear on access |   |   |   |   |
| Pattern group | Injury | PDO | Total | Effect of the access options |
| Back of queue, EB | 2 | 5 | 7 | AM, 180 to 290 ft west, just short of Driveway 1 (about 325 ft). Left turns at Driveway 1 (A) make it worse. The right-turn lane (A, B) takes turning vehicles out of the queue lane. |
| Back of queue, WB | 1 | 1 | 2 | 240 and 280 ft east. Little difference between options. |
| Larkmoor Tire driveway | 3 | 2 | 5 | 350 to 370 ft west. Vehicles stopped in the lane to turn left, or turning left out. Option A would add the same two movements about 35 ft away. B and C add none. |
| Left turn at signal | 2 | 3 | 5 | B and C add westbound and northbound lefts at the signal; A does not. Small adverse effect. |
| Other | 3 | 12 | 15 | No pattern tied to access. |
| Total | 11 | 23 | 34 |   |
| Crash locations are from the center of the intersection; C-2 dimensions are from the stop bar, about 40 ft west of center (scaled). Driveway 1 at 285 ft from the stop bar is therefore about 325 ft west in crash-listing terms. |   |   |   |   |

… (3 more sheets in the original file: Sensitivity, Checks, Assumptions)

## LDP-26-041\_Access\_Review\_Memo.docx

[Open the file](output/LDP-26-041_Access_Review_Memo.docx) · Word document, 146 KB

City of Larkmoor Traffic Services

**MEMORANDUM**

**To:** Nicholas Silva, Planning Division

**From:** Denise Lucas, PE, City Traffic Engineer

**Date:** July 15, 2026

**Subject:** Harwell Corner, case LDP-26-041: driveway access review and recommended conditions

##### Recommendation

Traffic Services recommends **Option B**: right turns only at the Harwell Mill Road driveway and all turns at the Pruitt Street driveway, subject to the five conditions below. Of the three options on the signed scoping form, it is the only one that can meet the City’s access review procedure (TS-14) within the land available. The developer, Donald Crabtree, prefers Option A, which allows left turns at both driveways. The scoping form records that the applicant will accept B.

##### Recommended conditions of approval

1.  **Driveways.** Vehicle access to the Harwell Corner site shall be limited to two driveways: one on Harwell Mill Road, centered 285 feet west of the stop line at the Pruitt Street signal, for right turns in and right turns out only; and one on Pruitt Street, centered 310 feet south of the stop line at the same signal, for all turns. The internal drive connecting the two driveways shall be built before either building opens and shall stay open to customers of both businesses.

2.  **Harwell Mill Road driveway.** The applicant shall build a raised channelizing island in the Harwell Mill Road driveway, to City Standard Detail D-7, that prevents left turns in and out. No Left Turn signs (R3-2) and Do Not Enter signs (R5-1) shall be installed as shown on that detail. The driveway shall have one lane in and one lane out.

3.  **Right-turn lane on Harwell Mill Road.** The applicant shall widen the south side of Harwell Mill Road to add an eastbound right-turn lane at the Harwell Mill Road driveway. The lane shall be 150 feet long at full width plus a 100-foot taper, 250 feet in total, measured west from the centerline of the driveway. The applicant shall dedicate the right-of-way needed for the lane, up to 15 feet along the site’s Harwell Mill Road frontage.

4.  **Left-turn lane on Pruitt Street.** The applicant shall restripe Pruitt Street, within the existing 36-foot pavement, to lengthen the northbound left-turn lane at Harwell Mill Road from 125 feet to 225 feet at full width, plus a 50-foot taper, 275 feet in total, measured south from the stop line. The lane and taper shall end north of the Pruitt Street driveway, and the striping opposite that driveway shall leave left turns in and out open.

5.  **Plans and timing.** Before any land disturbance permit is issued, the applicant shall submit a revised Sheet C-2 and construction plans showing the driveways, island, right-turn lane, dedication and Pruitt Street striping required by these conditions, for approval by Traffic Services. The applicant shall complete all of this work at its own expense, and the City shall accept it, before a certificate of occupancy is issued for either building.

##### Why not Option A

Option A puts the least traffic through the signal, but it fails at the Harwell Mill Road driveway, for two separate reasons:

- **No room for the left-turn lane.** Westbound drivers turning left into the site would need their own lane, 200 feet long with its taper. The existing eastbound left-turn lane and taper leave only 10 feet. Moving the driveway west does not help, because the 560-foot frontage cannot hold both that lane and the right-turn lane.

- **Very long waits to turn left out.** Drivers would wait about two minutes on average (level of service F; D is the minimum). Morning eastbound traffic already backs up about 325 feet from the signal, past the driveway location at 285 feet, which would make the turn harder still.

##### Why not Option C

Option C puts every trip on one driveway and sends all of the site’s Harwell Mill Road traffic through the signal. It would need two more lanes: an eastbound right-turn lane at the signal, to bring critical volume (the conflicting traffic the signal must serve each hour) under the limit of 1,400, and a right-turn lane at the Pruitt Street driveway. The first would fit on the frontage. The second, 125 feet with its taper, does not. The existing pavement there is taken up by the longer northbound left-turn lane, the right-of-way leaves only about 12 feet behind the curb, and the applicant has offered no land on Pruitt Street. Even with both lanes built, the higher peak would be 1,314 against 1,341 for Option B, a small gain, and adding the same signal lane to Option B would give the same 1,314.

(picture)

*Figure 1. Work required by the conditions. Sketch based on Sheet C-2, for location only.*

##### How the options compare

Figures are for the opening year, 2028, with the site open. Where two numbers appear, they are the morning peak hour (7:30 to 8:30) and the evening peak hour (4:45 to 5:45). Orange cells fail a test.

[TABLE]

“Critical volume” is the busiest set of conflicting movements that must take turns at the signal. Over 1,400, TS-14 treats the signal as over capacity unless a lane is added. Without the site it would be 1,255 / 1,267 in 2028.

##### Traffic findings

The site would generate 1,757 vehicle trips on a weekday: 319 in the morning peak hour and 211 in the evening. Of those, 100 and 46 are coffee shop customers already driving past on Harwell Mill Road. Today Harwell Mill Road carries about 18,700 vehicles a day west of the signal, and Pruitt Street about 7,600 south of it.

Option B keeps the signal in the acceptable range, adding about 86 vehicles per hour to critical volume in the morning and 47 in the evening. Because drivers leaving for the west must use Pruitt Street and turn left at the signal, northbound left turns nearly double in the morning, from 70 to 138 per hour. That is why Condition 4 is needed. The right-turn lane in Condition 3 takes 81 turning vehicles per hour out of the eastbound through lane in the morning. Drivers leaving by the Harwell Mill Road driveway will at times wait for a gap in the morning queue.

##### Crash findings

Police reports list 34 crashes at the intersection and along its approaches in the 36 months from June 2023 through May 2026: 22 rear-end, 5 left-turn, 4 angle, and 1 each of sideswipe, pedestrian and fixed-object. Eleven involved injury (12 people), 23 were property damage only, and none was fatal. The 27 related to the intersection give a rate of 0.95 per million entering vehicles, above the citywide signal average of 0.82. Three patterns bear on access:

- **Morning rear-end crashes in the eastbound queue (7).** They happened 180 to 290 feet west of the intersection, just short of where the Harwell Mill Road driveway would open. Moving entering vehicles into a right-turn lane helps. Adding left turns would make it worse.

- **Left turns at the Larkmoor Tire driveway across the road (5, 3 with injury).** Drivers stopped in the lane to turn left were hit from behind, or were struck turning left out. Option A would add the same movements about 35 feet away. Options B and C add none.

- **Left-turn crashes at the signal (5, 2 with injury).** Options B and C both add left turns here. This is a drawback of B. The signal already has left-turn arrows on all approaches, and Traffic Services can adjust their timing.

##### Basis

This review used the May 14, 2026 turning count, the May 13 and 14 tube counts, Sheet C-2 (Rev. 1, June 24, 2026) and the scoping form signed July 9, 2026, with growth of 1.5 percent per year. For Option A, we assumed drivers from the east would turn left into the Harwell Mill Road driveway; if they used Pruitt Street instead, Option A would still fail on waiting time. The applicant’s engineer certified sight distance at both driveways. The calculation workbook is in the case file.

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Denise Lucas, PE

City Traffic Engineer, City of Larkmoor

Tolliver Reed Municipal Services, LLC
