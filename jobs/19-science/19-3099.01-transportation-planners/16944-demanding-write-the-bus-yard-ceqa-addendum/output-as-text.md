# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ECOMF\_Phase2\_Addendum\_Calculations.xlsx

[Open the file](output/ECOMF_Phase2_Addendum_Calculations.xlsx) · Excel workbook, 78 KB

**Sheet: Summary**

| Elder Creek O&amp;M Facility, Phase 2: calculations for the 2026 addendum |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| SCH No. 2020120347. Supports the addendum to the 2021 IS/MND. All results below are live links to the sheets named in the last column. |   |   |   |   |   |   |
| Result | Value | Unit | Limit | Check | Addendum section | Sheet |
| Gates and the rail crossing |   |   |   |   |   |   |
| Busiest quarter-hour at the North Gate, adopted plan | 6 | buses | 10 | OK | 3.17(c) | Gate\_Plan |
| Same, with 2 CNG spares standing in for BEBs | 8 | buses | 10 | OK | 3.17(c) | Gate\_Plan |
| Same, if every bus used the North Gate (Option 1) | 15 | buses | 10 | NOT OK | 3.17(c) | Gate\_Plan |
| Noise increase at homes (dB Ldn) |   |   |   |   |   |   |
| R1 Cordwood Court, grade cabinets and wall | 1.8919 | dB | 5 | OK | 3.13(a) | Noise\_R1\_Wall |
| R1, grade cabinets, wall deleted | 6.4783 | dB | 5 | NOT OK | 3.13(a) | Noise\_R1\_Wall |
| R1, deck cabinets, with wall | 5.4138 | dB | 5 | NOT OK | 3.13(a) | Noise\_R1\_Wall |
| R2 8440 Ferrous Road, upper bound | 0.3346 | dB | 3 | OK | 3.13(a) | Noise\_Gates |
| R3 Wrenfield Avenue homes | 0.9236 | dB | 5 | OK | 3.13(a) | Noise\_Gates |
| R4 Larkspur Commons, adopted plan | 2.4163 | dB | 5 | OK | 3.13(a) | Noise\_Gates |
| R4, if CNG used the East Gate both ways (Option 3) | 6.9749 | dB | 5 | NOT OK | 3.13(a) | Noise\_Gates |
| R4, if every bus used the East Gate (Option 2) | 7.6841 | dB | 5 | NOT OK | 3.13(a) | Noise\_Gates |
| Construction |   |   |   |   |   |   |
| Highest NOx day, adopted schedule | 76.9 | lb/day | 85 | OK | 3.3(b) | Daily\_Emissions |
| Highest NOx day, CM baseline | 92.6 | lb/day | 85 | NOT OK | 3.3(b) | Daily\_Emissions |
| Highest PM10 day, adopted schedule | 16 | lb/day | 80 | OK | 3.3(b) | Daily\_Emissions |
| Highest PM2.5 day, adopted schedule | 6.5 | lb/day | 82 | OK | 3.3(b) | Daily\_Emissions |
| Float used by A1020 (working days) | 22 | days | 35 | OK | 2.5 | Schedule |
| Other |   |   |   |   |   |   |
| Swainson's hawk acres to buy for Phase 2 | 6.4 | acres |   |   | 3.4(a) | Bio\_VMT\_Other |
| Commute VMT per employee | 14.9 | miles/day | 15.385 | OK | 3.17(b) | Bio\_VMT\_Other |
| Bus stalls with cabinets on grade (84 needed) | 85 | stalls | 84 | OK | 2.3 | Bio\_VMT\_Other |
| Bold rows are the project in the addendum. Italic rows are versions that were tested and not chosen; "NOT OK" there is why. |   |   |   |   |   |   |
| For Yasmin: please check Noise\_Gates and Noise\_R1\_Wall. Two judgments to look at: the 42 dBA yard allowance is added at R3 and R4, and R2 uses the whole 2021 project level as an upper bound because no 2026 yard level was given there. |   |   |   |   |   |   |
| For Yasmin: the 8 dB wall reduction is the 2021 value for sources 3 to 8 ft high. A cabinet on grade (7 ft on a pad of 1 ft or less) is inside that range. Noise\_R1\_Wall also tests 3 dB. |   |   |   |   |   |   |
| For Caleb: please check Schedule and Daily\_Emissions. The July memo ran each activity alone because it had no dates. Here the activities that overlap are added. |   |   |   |   |   |   |
| For Caleb: the 4.4 in a million construction risk result assumed Tier 4 equipment. The addendum makes Tier 4 a requirement in MM AQ-2. Please confirm whether the run used Tier 4 Interim or Tier 4 Final. |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |
|---|---|---|---|---|
| Blue = value typed in from a source document. Everything else in this workbook is a formula. Change a blue cell and every sheet updates. |   |   |   |   |
| Name | Value | Unit | What it is | Source |
| Noise: thresholds and ambient |   |   |   |   |
| Crit\_lt60 | 5 | dB | Significant increase where ambient is below 60 dBA Ldn | 2021 IS/MND Table 3.13-1 |
| Crit\_60\_65 | 3 | dB | Significant increase where ambient is 60 to 65 dBA Ldn | 2021 IS/MND Table 3.13-1 |
| Crit\_gt65 | 1.5 | dB | Significant increase where ambient is above 65 dBA Ldn | 2021 IS/MND Table 3.13-1 |
| Amb\_R1 | 55.6 | dBA Ldn | LT-1, Cordwood Court, June 2026 | Halyard 7/31/26 Table 1 |
| Amb\_R2 | 64.3 | dBA Ldn | LT-2, 8440 Ferrous Road, June 2026 | Halyard 7/31/26 Table 1 |
| Amb\_R34 | 54.8 | dBA Ldn | LT-3, Wrenfield frontage, June 2026. Used for R3 and R4 | Halyard 7/31/26 Table 1 |
| Noise: bus movements at a gate |   |   |   |   |
| SEL\_CD | 85 | dBA at 50 ft | CNG departure, one full movement | Halyard Table 2 |
| SEL\_CA | 82 | dBA at 50 ft | CNG arrival | Halyard Table 2 |
| SEL\_BD | 77 | dBA at 50 ft | BEB departure | Halyard Table 2 |
| SEL\_BA | 75 | dBA at 50 ft | BEB arrival | Halyard Table 2 |
| SEL\_slope | 15 | dB/decade | Distance loss: SEL(D) = SEL(50) - 15 log10(D/50) | Halyard section 2 |
| Night\_pen | 10 | dB | Ldn penalty, 10 p.m. to 7 a.m. | Definition of Ldn |
| Dist\_R2 | 310 | ft | R2 to bus path at North Gate | C-101 Rev C; 2021 Table 3.13-2 |
| Dist\_R3 | 140 | ft | R3 houses to bus path at East Gate | C-101 Rev C |
| Dist\_R4 | 58 | ft | Larkspur Commons facade to bus path on Wrenfield | C-101 Rev C |
| Yard\_East | 42 | dBA Ldn | Yard and charger noise on the Wrenfield side (letter says "below 42"; used as 42) | Halyard section 2 |
| Yard\_R2\_bound | 50.6 | dBA Ldn | Whole 2021 project level at R2 (60 CNG). No 2026 yard level was given for R2, so this is added on top of the gate level as an upper bound | 2021 IS/MND Table 3.13-3 |
| Noise: yard, chargers and wall at R1 |   |   |   |   |
| Yard\_R1 | 56.2 | dBA Ldn | Bus yard at R1, no wall | Halyard Table 3 |
| Cab\_Leq | 54.5 | dBA Leq | 24 cabinets and 2 transformers at R1, full output, no wall | Halyard Table 3 |
| Wall\_IL | 8 | dB | Insertion loss of the 8-ft wall for sources it screens (3 to 8 ft high) | 2021 IS/MND section 3.13 |
| Cab\_day\_h | 1 | hours | Charging hours from 7 a.m. to 10 p.m. (9 to 10 p.m.) | Bobby Tran ops notes 7/28/26 |
| Cab\_night\_h | 7 | hours | Charging hours from 10 p.m. to 7 a.m. (10 p.m. to 5 a.m.) | Bobby Tran ops notes 7/28/26 |
| Wall\_H | 8 | ft | Wall height | MM NOI-2 |
| Ear\_H | 5 | ft | Listener height at R1 | C-101 Section A-A |
| D\_ear\_wall | 40 | ft | R1 to wall | C-101 Section A-A |
| D\_wall\_cab | 90 | ft | Wall to cabinet line | C-101 Section A-A |
| Cab\_H | 7 | ft | Cabinet height | C-101 Section A-A |
| Deck\_H | 18 | ft | Gantry deck height | C-101 Section A-A |
| Pad\_H | 1 | ft | Pad height allowed under a cabinet on grade (so the top is 8 ft or less) | Assumption, set as a limit in PC-2 |
| Queue at the rail crossing |   |   |   |   |
| Queue\_limit | 10 | buses | Most buses that can leave the North Gate in a clock quarter-hour and clear the track | City letter PW-26-0388, comment 2 |
| CNG\_spares | 2 | buses | CNG spares that may stand in for BEBs on one day | Bobby Tran ops notes 7/28/26 |
| Air quality |   |   |   |   |
| NOx\_limit | 85 | lb/day | SMAQMD construction threshold | 2021 IS/MND Table 3.3-1 |
| PM10\_limit | 80 | lb/day | SMAQMD construction threshold | 2021 IS/MND Table 3.3-1 |
| PM25\_limit | 82 | lb/day | SMAQMD construction threshold | 2021 IS/MND Table 3.3-1 |
| Biology |   |   |   |   |
| Ac\_main | 4.8 | acres | Ruderal grassland left on the original parcel | Vernal Ridge 6/26/26 |
| Ac\_added | 1.6 | acres | Ruderal grassland on the added parcel (0.2 acre of concrete excluded) | Vernal Ridge 6/26/26 |
| Nest\_mi | 0.7 | miles | Nearest Swainson's hawk nest active in the last five years | Vernal Ridge 6/26/26 |
| Nest\_mi\_2021 | 3.4 | miles | Nearest nest used in 2021 and 2022 | 2021 IS/MND; MMRP log |
| Ac\_ph1 | 3.4 | acres | Disturbed in Phase 1 | MMRP log |
| Credits\_bought | 2.55 | acres | Credits bought for Phase 1, 8/2/2022 | MMRP log, receipt LR-22-0418 |
| Transportation and operations |   |   |   |   |
| VMT\_region | 18.1 | mi/employee/day | Regional average work VMT | City letter, comment 5 |
| VMT\_zone | 14.9 | mi/employee/day | Zone average work VMT | City letter, comment 5 |
| VMT\_below | 0.15 | share | Threshold: this far below the regional average | 2021 IS/MND section 3.17 |
| DH\_2021 | 1180 | bus-mi/weekday | Deadhead, approved project | Bobby Tran ops notes |
| DH\_2026 | 1395 | bus-mi/weekday | Deadhead, modified project | Bobby Tran ops notes |
| Fleet\_2021 | 60 | buses | Approved fleet | Memo 8/6/26 |
| Fleet\_2026 | 84 | buses | Modified fleet (36 CNG + 48 BEB) | Memo 8/6/26 |
| Stalls\_deck | 88 | stalls | Bus stalls, cabinets on the deck (Alt 1) | C-101 note 4 |
| Stalls\_grade | 85 | stalls | Bus stalls, cabinets on grade (Alt 2) | C-101 note 4 |
| PPV25 | 0.21 | in/sec | Vibratory roller at 25 ft | 2021 IS/MND section 3.13 |

… (1 more rows in the original file)

**Sheet: Gate\_Plan**

| Gate plan: which bus leaves by which gate |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cell C4 picks the plan shown on this sheet and in Blocks. Plan 4 is the one in the addendum. 1 = East Gate, 0 = North Gate. |   |   |   |   |   |   |   |   |   |   |   |   |
| Plan in use |   | 4 |   |   |   |   |   |   |   |   |   |   |
| Plan | Description | CNG out | CNG in | BEB out | BEB in | Busiest quarter-hour at North Gate | Quarter-hours over the limit | City queue check |   |   |   |   |
| 1 | Option 1: everything North (as approved in 2021) | 0 | 0 | 0 | 0 | 15 | 4 | FAILS |   |   |   |   |
| 2 | Option 2: everything East | 1 | 1 | 1 | 1 | 0 | 0 | OK |   |   |   |   |
| 3 | Option 3: CNG East, BEB North | 1 | 1 | 0 | 0 | 9 | 0 | OK |   |   |   |   |
| 4 | ADOPTED: CNG out North, BEB out East, all buses in North | 0 | 0 | 1 | 0 | 6 | 0 | OK |   |   |   |   |
| 5 | Back-up for plan 4: BEB out and in East, CNG North | 0 | 0 | 1 | 1 | 6 | 0 | OK |   |   |   |   |
| 6 | Variant: CNG out East, BEB out North, all in North | 1 | 0 | 0 | 0 | 9 | 0 | OK |   |   |   |   |
| Plan 4 with CNG spares standing in for BEBs in the busiest quarter-hour (a CNG bus always leaves North): |   |   |   |   |   | 8 |   | OK |   |   |   |   |
| All 96 blocks, whole yard, busiest quarter-hour: |   |   |   |   |   | 15 |   |   |   |   |   |   |
| Departures by clock quarter-hour (the City counts :00, :15, :30, :45) |   |   |   |   |   |   |   |   |   |   |   |   |
| Columns G to L: buses leaving by the North Gate under plans 1 to 6. Red = more than the City limit. |   |   |   |   |   |   |   |   |   |   |   |   |
| Quarter-hour start | Start (min) | End (min) | CNG | BEB | All buses | North, plan 1 | North, plan 2 | North, plan 3 | North, plan 4 (adopted) | North, plan 5 | North, plan 6 | East, plan in use |
| 4:00 AM | 240 | 255 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4:15 AM | 255 | 270 | 2 | 0 | 2 | 2 | 0 | 0 | 2 | 2 | 0 | 0 |
| 4:30 AM | 270 | 285 | 3 | 3 | 6 | 6 | 0 | 3 | 3 | 3 | 3 | 3 |
| 4:45 AM | 285 | 300 | 4 | 4 | 8 | 8 | 0 | 4 | 4 | 4 | 4 | 4 |
| 5:00 AM | 300 | 315 | 5 | 6 | 11 | 11 | 0 | 6 | 5 | 5 | 6 | 6 |
| 5:15 AM | 315 | 330 | 6 | 8 | 14 | 14 | 0 | 8 | 6 | 6 | 8 | 8 |
| 5:30 AM | 330 | 345 | 6 | 9 | 15 | 15 | 0 | 9 | 6 | 6 | 9 | 9 |
| 5:45 AM | 345 | 360 | 4 | 7 | 11 | 11 | 0 | 7 | 4 | 4 | 7 | 7 |
| 6:00 AM | 360 | 375 | 2 | 4 | 6 | 6 | 0 | 4 | 2 | 2 | 4 | 4 |
| 6:15 AM | 375 | 390 | 0 | 2 | 2 | 2 | 0 | 2 | 0 | 0 | 2 | 2 |
| 6:30 AM | 390 | 405 | 0 | 1 | 1 | 1 | 0 | 1 | 0 | 0 | 1 | 1 |
| 6:45 AM | 405 | 420 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 7:00 AM | 420 | 435 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 7:15 AM | 435 | 450 | 2 | 2 | 4 | 4 | 0 | 2 | 2 | 2 | 2 | 2 |
| 7:30 AM | 450 | 465 | 2 | 0 | 2 | 2 | 0 | 0 | 2 | 2 | 0 | 0 |
| 7:45 AM | 465 | 480 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 8:00 AM | 480 | 495 | 0 | 2 | 2 | 2 | 0 | 2 | 0 | 0 | 2 | 2 |
| 8:15 AM | 495 | 510 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 8:30 AM | 510 | 525 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 8:45 AM | 525 | 540 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 9:00 AM | 540 | 555 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 9:15 AM | 555 | 570 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 9:30 AM | 570 | 585 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 9:45 AM | 585 | 600 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 10:00 AM | 600 | 615 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 10:15 AM | 615 | 630 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 10:30 AM | 630 | 645 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 10:45 AM | 645 | 660 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 11:00 AM | 660 | 675 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 11:15 AM | 675 | 690 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 11:30 AM | 690 | 705 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 11:45 AM | 705 | 720 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 12:00 PM | 720 | 735 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 12:15 PM | 735 | 750 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 12:30 PM | 750 | 765 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 12:45 PM | 765 | 780 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1:00 PM | 780 | 795 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1:15 PM | 795 | 810 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1:30 PM | 810 | 825 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1:45 PM | 825 | 840 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2:00 PM | 840 | 855 | 2 | 0 | 2 | 2 | 0 | 0 | 2 | 2 | 0 | 0 |
| 2:15 PM | 855 | 870 | 0 | 3 | 3 | 3 | 0 | 3 | 0 | 0 | 3 | 3 |
| 2:30 PM | 870 | 885 | 0 | 1 | 1 | 1 | 0 | 1 | 0 | 0 | 1 | 1 |
| 2:45 PM | 885 | 900 | 1 | 1 | 2 | 2 | 0 | 1 | 1 | 1 | 1 | 1 |
| 3:00 PM | 900 | 915 | 0 | 1 | 1 | 1 | 0 | 1 | 0 | 0 | 1 | 1 |

… (20 more rows in the original file)

**Sheet: Blocks**

| Weekday blocks with gate assignments |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to H are from ECOMF\_Opening\_Year\_Blocks\_draft4.xlsx, unchanged. Pull-out times have not moved. Gates follow the plan chosen in Gate\_Plan!C4. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| For dispatch: block numbers starting with C are CNG, and leave by the North Gate. Block numbers starting with E are battery-electric, and leave by the East Gate. All buses come in by the North Gate. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Block | Route(s) | Vehicle | Piece | Pull-out | Pull-in | Hours | Remarks | Out (min) | In (min) | Gate OUT | Gate IN | Out at night (10p-7a)? | In at night (10p-7a)? |
| C101 | 38 | 40-ft CNG | ALL | 04:20 | 21:23 | 17.05 |   | 260 | 1283 | North | North | Night | Day |
| C102 | 45 | 40-ft CNG | ALL | 04:21 | 19:13 | 14.87 |   | 261 | 1153 | North | North | Night | Day |
| E103 | 14 | 40-ft BEB | ALL | 04:31 | 18:02 | 13.52 |   | 271 | 1082 | East | North | Night | Day |
| C104 | 14 | 40-ft CNG | ALL | 04:32 | 21:49 | 17.28 | interline w/ 27 | 272 | 1309 | North | North | Night | Day |
| E105 | 10 | 40-ft BEB | ALL | 04:33 | 19:13 | 14.67 |   | 273 | 1153 | East | North | Night | Day |
| C106 | 27 / 52 | 40-ft CNG | ALL | 04:33 | 20:56 | 16.38 |   | 273 | 1256 | North | North | Night | Day |
| C107 | 45 / 14 | 40-ft CNG | ALL | 04:36 | 24:35 | 19.98 |   | 276 | 1475 | North | North | Night | Night |
| E108 | 61 | 40-ft BEB | ALL | 04:41 | 25:26 | 20.75 |   | 281 | 1526 | East | North | Night | Night |
| E109 | X7 / 27 | 40-ft BEB | ALL | 04:47 | 19:59 | 15.2 |   | 287 | 1199 | East | North | Night | Day |
| C110 | X9 | 40-ft CNG | ALL | 04:49 | 17:50 | 13.02 |   | 289 | 1070 | North | North | Night | Day |
| E111 | 10 | 40-ft BEB | AM | 04:50 | 09:26 | 4.6 |   | 290 | 566 | East | North | Night | Day |
| E112 | 45 / 27 | 40-ft BEB | AM | 04:52 | 09:24 | 4.53 | operator relief at Florin TC | 292 | 564 | East | North | Night | Day |
| C113 | 10 | 40-ft CNG | ALL | 04:53 | 19:06 | 14.22 |   | 293 | 1146 | North | North | Night | Day |
| C114 | 21 | 40-ft CNG | ALL | 04:54 | 18:53 | 13.98 |   | 294 | 1133 | North | North | Night | Day |
| E115 | 21 | 40-ft BEB | ALL | 04:56 | 18:09 | 13.22 |   | 296 | 1089 | East | North | Night | Day |
| C116 | X7 | 40-ft CNG | AM | 04:56 | 10:11 | 5.25 |   | 296 | 611 | North | North | Night | Day |
| E117 | X9 / X7 | 40-ft BEB | ALL | 05:00 | 19:50 | 14.83 |   | 300 | 1190 | East | North | Night | Day |
| C118 | X7 | 40-ft CNG | ALL | 05:00 | 23:08 | 18.13 |   | 300 | 1388 | North | North | Night | Night |
| E119 | 38 / 14 | 40-ft BEB | ALL | 05:01 | 20:11 | 15.17 |   | 301 | 1211 | East | North | Night | Day |
| E120 | X7 / 27 | 40-ft BEB | ALL | 05:02 | 22:21 | 17.32 | school days only PM piece ok to run daily | 302 | 1341 | East | North | Night | Night |
| C121 | 52 | 40-ft CNG | AM | 05:04 | 09:42 | 4.63 |   | 304 | 582 | North | North | Night | Day |
| C122 | 45 | 40-ft CNG | ALL | 05:06 | 17:56 | 12.83 |   | 306 | 1076 | North | North | Night | Day |
| E123 | 52 | 40-ft BEB | ALL | 05:08 | 20:46 | 15.63 |   | 308 | 1246 | East | North | Night | Day |
| C124 | 52 | 40-ft CNG | AM | 05:09 | 09:55 | 4.77 |   | 309 | 595 | North | North | Night | Day |
| E125 | 27 | 40-ft BEB | AM | 05:10 | 10:12 | 5.03 |   | 310 | 612 | East | North | Night | Day |
| E126 | 27 / 38 | 40-ft BEB | ALL | 05:11 | 21:07 | 15.93 |   | 311 | 1267 | East | North | Night | Day |
| C127 | 61 | 40-ft CNG | ALL | 05:11 | 20:35 | 15.4 |   | 311 | 1235 | North | North | Night | Day |
| E128 | 38 | 40-ft BEB | ALL | 05:15 | 21:25 | 16.17 |   | 315 | 1285 | East | North | Night | Day |
| C129 | 33 | 40-ft CNG | ALL | 05:15 | 25:28 | 20.22 |   | 315 | 1528 | North | North | Night | Night |
| E130 | 14 / 52 | 40-ft BEB | ALL | 05:17 | 21:09 | 15.87 |   | 317 | 1269 | East | North | Night | Day |
| C131 | 21 | 40-ft CNG | ALL | 05:17 | 20:12 | 14.92 |   | 317 | 1212 | North | North | Night | Day |
| E132 | 21 | 40-ft BEB | ALL | 05:18 | 23:25 | 18.12 |   | 318 | 1405 | East | North | Night | Night |
| C133 | 45 / 14 | 40-ft CNG | ALL | 05:18 | 24:20 | 19.03 |   | 318 | 1460 | North | North | Night | Night |
| E134 | 61 | 40-ft BEB | ALL | 05:19 | 19:18 | 13.98 |   | 319 | 1158 | East | North | Night | Day |
| E135 | 38 | 40-ft BEB | ALL | 05:20 | 24:38 | 19.3 |   | 320 | 1478 | East | North | Night | Night |
| C136 | 38 | 40-ft CNG | ALL | 05:22 | 20:49 | 15.45 |   | 322 | 1249 | North | North | Night | Day |
| C137 | X7 | 40-ft CNG | ALL | 05:25 | 19:33 | 14.13 |   | 325 | 1173 | North | North | Night | Day |
| E138 | 14 | 40-ft BEB | ALL | 05:26 | 24:23 | 18.95 |   | 326 | 1463 | East | North | Night | Night |
| E139 | 33 | 40-ft BEB | ALL | 05:27 | 21:10 | 15.72 |   | 327 | 1270 | East | North | Night | Day |
| C140 | X9 / 33 | 40-ft CNG | AM | 05:27 | 09:05 | 3.63 |   | 327 | 545 | North | North | Night | Day |
| E141 | X9 | 40-ft BEB | ALL | 05:28 | 24:12 | 18.73 | extra board | 328 | 1452 | East | North | Night | Night |
| E142 | X9 | 40-ft BEB | ALL | 05:30 | 17:59 | 12.48 |   | 330 | 1079 | East | North | Night | Day |
| E143 | 33 | 40-ft BEB | ALL | 05:31 | 24:16 | 18.75 |   | 331 | 1456 | East | North | Night | Night |
| E144 | X9 | 40-ft BEB | AM | 05:32 | 09:48 | 4.27 |   | 332 | 588 | East | North | Night | Day |
| C145 | 52 | 40-ft CNG | ALL | 05:32 | 25:16 | 19.73 |   | 332 | 1516 | North | North | Night | Night |
| E146 | X7 / 10 | 40-ft BEB | ALL | 05:33 | 23:12 | 17.65 |   | 333 | 1392 | East | North | Night | Night |
| E147 | 27 | 40-ft BEB | ALL | 05:34 | 23:46 | 18.2 |   | 334 | 1426 | East | North | Night | Night |
| C148 | 21 | 40-ft CNG | ALL | 05:34 | 20:10 | 14.6 |   | 334 | 1210 | North | North | Night | Day |
| C149 | 45 | 40-ft CNG | AM | 05:35 | 09:41 | 4.1 |   | 335 | 581 | North | North | Night | Day |
| E150 | 52 / 61 | 40-ft BEB | ALL | 05:36 | 18:19 | 12.72 |   | 336 | 1099 | East | North | Night | Day |
| E151 | 45 | 40-ft BEB | ALL | 05:38 | 19:55 | 14.28 |   | 338 | 1195 | East | North | Night | Day |
| C152 | 21 | 40-ft CNG | ALL | 05:39 | 25:05 | 19.43 |   | 339 | 1505 | North | North | Night | Night |
| C153 | 61 | 40-ft CNG | ALL | 05:41 | 23:18 | 17.62 |   | 341 | 1398 | North | North | Night | Night |
| E154 | 45 | 40-ft BEB | AM | 05:42 | 09:47 | 4.08 |   | 342 | 587 | East | North | Night | Day |
| E155 | X9 | 40-ft BEB | ALL | 05:44 | 19:53 | 14.15 |   | 344 | 1193 | East | North | Night | Day |
| C156 | 27 / 21 | 40-ft CNG | AM | 05:44 | 09:51 | 4.12 |   | 344 | 591 | North | North | Night | Day |

… (40 more rows in the original file)

**Sheet: Noise\_Gates**

| Gate noise at R2, R3 and R4 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ldn = 10 log10( sum of \[ day moves x 10^(SEL/10) + night moves x 10^((SEL+10)/10) \] / 86,400 ). Night is 10 p.m. to 7 a.m. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Movement | Day | Night | SEL at 50 ft | SEL at R2 | SEL at R3 | SEL at R4 |   |   |   |   |   |   |   |   |
| CNG departures | 10 | 32 | 85 | 73.1141 | 78.2926 | 84.0331 |   |   |   |   |   |   |   |   |
| CNG arrivals | 30 | 12 | 82 | 70.1141 | 75.2926 | 81.0331 |   |   |   |   |   |   |   |   |
| BEB departures | 10 | 44 | 77 | 65.1141 | 70.2926 | 76.0331 |   |   |   |   |   |   |   |   |
| BEB arrivals | 38 | 16 | 75 | 63.1141 | 68.2926 | 74.0331 |   |   |   |   |   |   |   |   |
| Total | 88 | 104 |   |   |   |   |   |   |   |   |   |   |   |   |
| Sound energy per weekday, by movement type |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Movement | At R2 | At R3 | At R4 |   |   |   |   |   |   |   |   |   |   |   |
| CNG departures | 6,759,684,179.04 | 22,272,906,445.19 | 83,527,013,982.69 |   |   |   |   |   |   |   |   |   |   |   |
| CNG arrivals | 1,539,939,733.59 | 5,074,043,802.77 | 19,028,487,759.61 |   |   |   |   |   |   |   |   |   |   |   |
| BEB departures | 1,460,915,105.26 | 4,813,660,609.27 | 18,052,008,524.70 |   |   |   |   |   |   |   |   |   |   |   |
| BEB arrivals | 405,581,050.74 | 1,336,374,386.71 | 5,011,620,838.96 |   |   |   |   |   |   |   |   |   |   |   |
| Results by gate plan (dBA Ldn) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| East-side levels add the 42 dBA yard and charger allowance. R2 is shown for gates only, and again with the whole 2021 project level added as an upper bound. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Plan | Description | R4 project | R4 total | R4 increase | R4 finding | R3 project | R3 total | R3 increase | R3 finding | R2 gates only | R2 total | R2 increase | R2 increase, upper bound | R2 finding |
| 1 | Option 1: everything North (as approved in 2021) | 42 | 55.0221 | 0.2221 | Below | 42 | 55.0221 | 0.2221 | Below | 50.7064 | 64.4858 | 0.1858 | 0.3598 | Below |
| 2 | Option 2: everything East | 61.6725 | 62.4841 | 7.6841 | SIGNIFICANT | 56.0589 | 58.4852 | 3.6852 | Below | 0 | 64.3 | 0 | 0.1814 | Below |
| 3 | Option 3: CNG East, BEB North | 60.8021 | 61.7749 | 6.9749 | SIGNIFICANT | 55.2161 | 58.0234 | 3.2234 | Below | 43.3451 | 64.3347 | 0.0347 | 0.2147 | Below |
| 4 | ADOPTED: CNG out North, BEB out East, all buses in North | 53.5177 | 57.2163 | 2.4163 | Below | 48.5469 | 55.7236 | 0.9236 | Below | 50.0327 | 64.4596 | 0.1596 | 0.3346 | Below |
| 5 | Back-up for plan 4: BEB out and in East, CNG North | 54.5146 | 57.67 | 2.87 | Below | 49.3967 | 55.8998 | 1.0998 | Below | 49.8254 | 64.4523 | 0.1523 | 0.3276 | Below |
| 6 | Variant: CNG out East, BEB out North, all in North | 59.9238 | 61.0877 | 6.2877 | SIGNIFICANT | 54.3718 | 57.6015 | 2.8015 | Below | 45.9579 | 64.3632 | 0.0632 | 0.242 | Below |
| Single-hour levels, 5 to 6 a.m. (Leq, for information; the thresholds are in Ldn) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Departures 5-6 a.m. | Level (dBA Leq) | Note |   |   |   |   |   |   |   |   |   |   |   |
| Adopted plan: BEB by the East Gate, at R4 | 30 | 55.2413 | Given in the addendum for readers |   |   |   |   |   |   |   |   |   |   |   |
| Adopted plan: BEB by the East Gate, at R3 | 30 | 49.5008 |   |   |   |   |   |   |   |   |   |   |   |   |
| Option 3: CNG by the East Gate, at R3 | 21 | 55.9518 | Matches the 56.0 in Halyard section 4. That check was one hour, at R3 only |   |   |   |   |   |   |   |   |   |   |   |
| Option 3: CNG by the East Gate, at R4 | 21 | 61.6923 | Larkspur Commons was not in the first look |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Noise\_R1\_Wall**

| Yard and charger noise at Cordwood Court (R1): wall and cabinet position |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Does the wall hide the source? Draw a line from the listener (5 ft) to the top of the source and see how high it is where it meets the wall. |   |   |   |   |   |   |   |   |
| Charger Ldn at R1, no wall | 59.2105 | dBA Ldn from the steady Leq over the charging window |   |   |   |   |   |   |
| Charger Ldn at R1, no wall, if charging ran 24 hours | 60.9098 | Sensitivity |   |   |   |   |   |   |
| Cabinet position | Top of cabinet (ft) | Bottom of cabinet (ft) | Sight line to cabinet top, height at wall (ft) | Sight line to cabinet bottom, height at wall (ft) | Wall hides the cabinet? |   |   |   |
| On the gantry deck (Alt 1) | 25 | 18 | 11.1538 | 9 | No, all of it shows |   |   |   |
| On grade pads (Alt 2), ADOPTED | 8 | 1 | 5.9231 | 3.7692 | Yes |   |   |   |
| Case | Wall? (1/0) | Cabinet row above | Yard at R1 | Chargers at R1 | Project | Total with ambient | Increase | Finding |
| Deck cabinets, no wall | 0 | 8 | 56.2 | 59.2105 | 60.9713 | 62.0783 | 6.4783 | SIGNIFICANT |
| Deck cabinets, with wall | 1 | 8 | 48.2 | 59.2105 | 59.5417 | 61.0138 | 5.4138 | SIGNIFICANT |
| Grade cabinets, no wall | 0 | 9 | 56.2 | 59.2105 | 60.9713 | 62.0783 | 6.4783 | SIGNIFICANT |
| ADOPTED: grade cabinets, with wall | 1 | 9 | 48.2 | 51.2105 | 52.9713 | 57.4919 | 1.8919 | Below |
| Sensitivity checks |   |   |   |   |   |   |   |   |
| Check | Yard | Chargers | Project | Total | Increase | Finding |   |   |
| Adopted, but charging 24 hours a day | 48.2 | 52.9098 | 54.1746 | 57.9558 | 2.3558 | Below |   |   |
| Adopted, but the wall takes only 3 dB off the chargers | 48.2 | 56.2105 | 56.848 | 59.279 | 3.679 | Below |   |   |
| No wall and no chargers (yard only) | 56.2 |   | 56.2 | 58.9207 | 3.3207 | Below |   |   |
| No wall, chargers only |   | 59.2105 | 59.2105 | 60.7804 | 5.1804 | SIGNIFICANT |   |   |
| Reading: bus movements in the yard alone would not need the wall (+3.3 dB). The chargers do. Without the wall the increase is over 5 dB with the cabinets in either place, so MM NOI-2 has to stay. |   |   |   |   |   |   |   |   |

**Sheet: Schedule**

| Construction schedule: baseline and adopted |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Baseline from the CM file of 7/17/2026. One activity moves: A1020 starts after A1010 is finished. Blue column H is the shift in working days. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Activity | Description | Baseline start | Baseline finish | Days (CM) | Days (checked) | Float (CM) | Shift (working days) | Adopted start | Adopted finish | Float left | NOx lb/day | PM10 lb/day | PM2.5 lb/day | Float check |
| A1000 | Mobilize, clear &amp; grub - added parcel | 2026-11-30 | 2026-12-04 | 5 | 5 | 50 | 0 | 2026-11-30 | 2026-12-04 | 50 | 18.2 | 3.9 | 1.7 | OK |
| A1010 | Grading, import &amp; subgrade - added parcel | 2026-12-07 | 2027-01-22 | 27 | 27 | 50 | 0 | 2026-12-07 | 2027-01-22 | 50 | 38.6 | 11.8 | 4.6 | OK |
| A1020 | Underground utilities, 12kV duct bank &amp; yard subgrade - main yard | 2026-12-14 | 2027-03-05 | 51 | 51 | 35 | 22 | 2027-01-25 | 2027-04-06 | 13 | 24.3 | 6.4 | 2.4 | OK |
| A1030 | Maintenance / ops building foundations &amp; slab | 2027-01-04 | 2027-03-12 | 48 | 48 | 0 | 0 | 2027-01-04 | 2027-03-12 | 0 | 29.7 | 4.2 | 1.9 | OK |
| A1040 | Drilled shafts &amp; gantry foundations | 2027-02-01 | 2027-03-19 | 34 | 34 | 15 | 0 | 2027-02-01 | 2027-03-19 | 15 | 22.9 | 3.1 | 1.4 | OK |
| A1050 | Steel erection &amp; envelope | 2027-03-15 | 2027-09-24 | 137 | 137 | 0 | 0 | 2027-03-15 | 2027-09-24 | 0 | 19.8 | 1.8 | 1 | OK |
| A1060 | Hardstand paving - main yard | 2027-04-26 | 2027-07-16 | 58 | 58 | 10 | 0 | 2027-04-26 | 2027-07-16 | 10 | 21.5 | 3.6 | 1.5 | OK |
| A1070 | Gantry steel, dispensers &amp; charger install | 2027-05-03 | 2027-10-15 | 117 | 117 | 20 | 0 | 2027-05-03 | 2027-10-15 | 20 | 14.4 | 1.3 | 0.8 | OK |
| A1080 | South property line wall | 2027-03-22 | 2027-04-23 | 25 | 25 | 40 | 0 | 2027-03-22 | 2027-04-23 | 40 | 8.6 | 1.4 | 0.6 | OK |
| A1090 | Building interiors, MEP &amp; shop equipment | 2027-09-27 | 2028-04-14 | 137 | 135 | 0 | 0 | 2027-09-27 | 2028-04-14 | 0 | 11.2 | 0.9 | 0.6 | OK |
| A1100 | Paving &amp; striping - added parcel, East Gate | 2027-08-02 | 2027-09-10 | 29 | 29 | 60 | 0 | 2027-08-02 | 2027-09-10 | 60 | 17.6 | 2.9 | 1.3 | OK |
| A1110 | Coatings | 2028-03-06 | 2028-04-21 | 35 | 35 | 10 | 0 | 2028-03-06 | 2028-04-21 | 10 | 1.9 | 0.2 | 0.1 | OK |
| A1120 | Landscape, test &amp; commission | 2028-04-17 | 2028-06-02 | 35 | 34 | 0 | 0 | 2028-04-17 | 2028-06-02 | 0 | 6.4 | 1.1 | 0.5 | OK |
| Check | What it tests | Result | Value |   |   |   |   |   |   |   |   |   |   |   |
| A1020 waits for A1010 | First day of A1020 is after last day of A1010 | OK | 3 |   |   |   |   |   |   |   |   |   |   |   |
| Owl window | A1010 finishes on or before January 31, 2027 | OK | 2027-01-22 |   |   |   |   |   |   |   |   |   |   |   |
| Days in hand | Working days left between A1010 finish and January 31, 2027 | OK | 5 |   |   |   |   |   |   |   |   |   |   |   |
| A1060 not pushed | A1020 finishes before A1060 (main yard paving) starts | OK | 13 |   |   |   |   |   |   |   |   |   |   |   |
| Critical path | No shift on an activity with zero float | OK | 0 |   |   |   |   |   |   |   |   |   |   |   |
| If A1010 runs past January | NOx if A1010, A1030 and A1040 overlap in February (lb/day) | OVER LIMIT | 91.2 |   |   |   |   |   |   |   |   |   |   |   |
| If A1010 waited for September | Working days from planned finish to September 1, 2027, against 50 days of float | BREAKS FLOAT | 154 |   |   |   |   |   |   |   |   |   |   |   |
| Non-working days used here |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The CM file names the two year-end breaks. The single holidays are inferred: they reproduce the CM day counts for 11 of 13 activities. A1090 and A1120 come out 2 and 1 days different; both keep the CM dates, so nothing here depends on it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Holiday |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-12-24 | Year-end break (CM file) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-12-25 | Year-end break (CM file) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-12-28 | Year-end break (CM file) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-12-29 | Year-end break (CM file) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-12-30 | Year-end break (CM file) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-12-31 | Year-end break (CM file) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-01-01 | Year-end break (CM file) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-01-18 | Martin Luther King Jr. Day |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-02-15 | Presidents' Day |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-05-31 | Memorial Day |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-07-05 | Independence Day observed |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-09-06 | Labor Day |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-11-25 | Thanksgiving |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-11-26 | Day after Thanksgiving |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-12-24 | Year-end break (CM file) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-12-27 | Year-end break (CM file) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-12-28 | Year-end break (CM file) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-12-29 | Year-end break (CM file) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-12-30 | Year-end break (CM file) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-12-31 | Year-end break (CM file) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2028-01-17 | Martin Luther King Jr. Day |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2028-02-21 | Presidents' Day |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2028-05-29 | Memorial Day |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Daily\_Emissions**

| Construction emissions by day |   |   |   |   |   |
|---|---|---|---|---|---|
| Each row is one working day. Emissions of every activity open on that day are added, as SMAQMD asked in its 2021 letter and as the 2021 IS/MND did. |   |   |   |   |   |
|   | NOx baseline | NOx adopted | PM10 adopted | PM2.5 adopted |   |
| Highest day (lb/day) | 92.6 | 76.9 | 16 | 6.5 |   |
| First date of the highest day | 2027-01-04 | 2027-02-01 | 2027-01-04 | 2027-01-04 |   |
| Threshold (lb/day) | 85 | 85 | 80 | 82 |   |
| Working days at or over the threshold | 14 | 0 | 0 | 0 |   |
| Check | OVER | OK | OK | OK |   |
| Greenhouse gas check | 742 | 88 | 830 | OK | 2027 total (742) plus all of December 2026 (88), metric tons CO2e, against 1,100. Covers any work that moves from December into 2027. Delta Breeze Table 2. |
| Date | NOx baseline | NOx adopted | PM10 adopted | PM2.5 adopted |   |
| 2026-11-30 | 18.2 | 18.2 | 3.9 | 1.7 |   |
| 2026-12-01 | 18.2 | 18.2 | 3.9 | 1.7 |   |
| 2026-12-02 | 18.2 | 18.2 | 3.9 | 1.7 |   |
| 2026-12-03 | 18.2 | 18.2 | 3.9 | 1.7 |   |
| 2026-12-04 | 18.2 | 18.2 | 3.9 | 1.7 |   |
| 2026-12-07 | 38.6 | 38.6 | 11.8 | 4.6 |   |
| 2026-12-08 | 38.6 | 38.6 | 11.8 | 4.6 |   |
| 2026-12-09 | 38.6 | 38.6 | 11.8 | 4.6 |   |
| 2026-12-10 | 38.6 | 38.6 | 11.8 | 4.6 |   |
| 2026-12-11 | 38.6 | 38.6 | 11.8 | 4.6 |   |
| 2026-12-14 | 62.9 | 38.6 | 11.8 | 4.6 |   |
| 2026-12-15 | 62.9 | 38.6 | 11.8 | 4.6 |   |
| 2026-12-16 | 62.9 | 38.6 | 11.8 | 4.6 |   |
| 2026-12-17 | 62.9 | 38.6 | 11.8 | 4.6 |   |
| 2026-12-18 | 62.9 | 38.6 | 11.8 | 4.6 |   |
| 2026-12-21 | 62.9 | 38.6 | 11.8 | 4.6 |   |
| 2026-12-22 | 62.9 | 38.6 | 11.8 | 4.6 |   |
| 2026-12-23 | 62.9 | 38.6 | 11.8 | 4.6 |   |
| 2027-01-04 | 92.6 | 68.3 | 16 | 6.5 |   |
| 2027-01-05 | 92.6 | 68.3 | 16 | 6.5 |   |
| 2027-01-06 | 92.6 | 68.3 | 16 | 6.5 |   |
| 2027-01-07 | 92.6 | 68.3 | 16 | 6.5 |   |
| 2027-01-08 | 92.6 | 68.3 | 16 | 6.5 |   |
| 2027-01-11 | 92.6 | 68.3 | 16 | 6.5 |   |
| 2027-01-12 | 92.6 | 68.3 | 16 | 6.5 |   |
| 2027-01-13 | 92.6 | 68.3 | 16 | 6.5 |   |
| 2027-01-14 | 92.6 | 68.3 | 16 | 6.5 |   |
| 2027-01-15 | 92.6 | 68.3 | 16 | 6.5 |   |
| 2027-01-19 | 92.6 | 68.3 | 16 | 6.5 |   |
| 2027-01-20 | 92.6 | 68.3 | 16 | 6.5 |   |
| 2027-01-21 | 92.6 | 68.3 | 16 | 6.5 |   |
| 2027-01-22 | 92.6 | 68.3 | 16 | 6.5 |   |
| 2027-01-25 | 54 | 54 | 10.6 | 4.3 |   |
| 2027-01-26 | 54 | 54 | 10.6 | 4.3 |   |
| 2027-01-27 | 54 | 54 | 10.6 | 4.3 |   |
| 2027-01-28 | 54 | 54 | 10.6 | 4.3 |   |
| 2027-01-29 | 54 | 54 | 10.6 | 4.3 |   |
| 2027-02-01 | 76.9 | 76.9 | 13.7 | 5.7 |   |
| 2027-02-02 | 76.9 | 76.9 | 13.7 | 5.7 |   |
| 2027-02-03 | 76.9 | 76.9 | 13.7 | 5.7 |   |
| 2027-02-04 | 76.9 | 76.9 | 13.7 | 5.7 |   |
| 2027-02-05 | 76.9 | 76.9 | 13.7 | 5.7 |   |
| 2027-02-08 | 76.9 | 76.9 | 13.7 | 5.7 |   |
| 2027-02-09 | 76.9 | 76.9 | 13.7 | 5.7 |   |
| 2027-02-10 | 76.9 | 76.9 | 13.7 | 5.7 |   |
| 2027-02-11 | 76.9 | 76.9 | 13.7 | 5.7 |   |
| 2027-02-12 | 76.9 | 76.9 | 13.7 | 5.7 |   |
| 2027-02-16 | 76.9 | 76.9 | 13.7 | 5.7 |   |
| 2027-02-17 | 76.9 | 76.9 | 13.7 | 5.7 |   |
| 2027-02-18 | 76.9 | 76.9 | 13.7 | 5.7 |   |

… (322 more rows in the original file)

(1 chart on this sheet)

**Sheet: Bio\_VMT\_Other**

| Habitat acres, VMT, vibration, deadhead and operating emissions |   |   |   |   |
|---|---|---|---|---|
| Swainson's hawk foraging habitat (MM BIO-2) | Value | Unit | Note |   |
| Phase 1: acres owed | 2.55 | acres | 3.4 acres at 0.75:1 |   |
| Phase 1: acres still owed | 0 | acres | Zero means Phase 1 is settled |   |
| Phase 2: acres disturbed | 6.4 | acres | 4.8 + 1.6 |   |
| Phase 2: ratio today | 1 | to 1 | Nest at 0.7 mile, so 1:1 |   |
| Phase 2: ACRES TO BUY | 6.4 | acres | Before any ground is broken in Phase 2 |   |
| What Phase 2 would have been in 2021 | 3.6 | acres | 4.8 at 0.75:1 |   |
| More than planned in 2021 | 2.8 | acres |   |   |
| Whole project, both phases | 8.95 | acres | 2021 IS/MND total was 6.15 |   |
| Vehicle miles traveled | Value | Unit | Note |   |
| Threshold | 15.385 | mi/employee/day | 15 percent below 18.1 |   |
| Project | 14.9 | mi/employee/day | Same zone for all 171 employees |   |
| Check | Below threshold |   |   |   |
| Roller vibration at the nearest home | Distance (ft) | PPV (in/sec) | Check |   |
| Cordwood Court | 60 | 0.0565 | OK |   |
| Nearest home to the added parcel | 85 | 0.0335 | OK |   |
| Construction noise at 85 ft, compared with 50 ft (dB) | 85 | -4.609 | Point-source spreading |   |
| Deadhead bus-miles, weekday | Approved | Modified | Change |   |
| Total | 1180 | 1395 | 0.1822 |   |
| Per bus in the fleet | 19.6667 | 16.6071 | -0.1556 |   |
| Operating emissions (Delta Breeze Table 3) | Approved | Modified | Threshold | Check |
| ROG, lb/day | 6.1 | 5.2 | 65 | OK |
| NOx, lb/day | 38.2 | 24.7 | 65 | OK |
| PM10, lb/day | 9.4 | 10.6 | 80 | OK |
| PM2.5, lb/day | 2.9 | 2.8 | 82 | OK |
| Greenhouse gas, metric tons CO2e/yr | 6240 | 4980 |   | -1260 |
| PM10, tons/year (threshold 14.6) |   | 1.9345 |   | OK |
| PM2.5, tons/year (threshold 15) |   | 0.511 |   | OK |
| Bus stalls | Stalls | Fleet | Spare stalls |   |
| Cabinets on the deck (Alt 1) | 88 | 84 | 4 |   |
| Cabinets on grade (Alt 2), ADOPTED | 85 | 84 | 1 |   |

## ECOMF\_Phase2\_CEQA\_Addendum.docx

[Open the file](output/ECOMF_Phase2_CEQA_Addendum.docx) · Word document, 364 KB

**MORRISON CREEK TRANSIT AUTHORITY**

**Elder Creek Operations and Maintenance Facility, Phase 2**

Addendum to the 2021 Initial Study / Mitigated Negative Declaration

With updated Mitigation Monitoring and Reporting Program

State Clearinghouse No. 2020120347

For the Board of Directors meeting of September 17, 2026

**Lead agency**

Morrison Creek Transit Authority  
7300 Lathe Street, Suite 200  
Sacramento, California 95828

**Questions:** Planning and Environment Manager, at the address above

August 2026

**Contents**

[**1. Summary 3**](#summary)

> [1.1 What is changing 3](#what-is-changing)
>
> [1.2 What we found 3](#what-we-found)
>
> [1.3 Why an addendum is the right document 4](#why-an-addendum-is-the-right-document)
>
> [1.4 What the Board is asked to do 4](#what-the-board-is-asked-to-do)

[**2. The Modified Project 5**](#the-modified-project)

> [2.1 Background 5](#background)
>
> [2.2 What is different around the site 5](#what-is-different-around-the-site)
>
> [2.3 Approved and modified project compared 5](#approved-and-modified-project-compared)
>
> [2.4 How the yard will run 6](#how-the-yard-will-run)
>
> [2.5 Construction schedule (commitment PC-3) 7](#construction-schedule-commitment-pc-3)
>
> [2.6 Other approvals 8](#other-approvals)

[**3. Environmental Checklist 9**](#environmental-checklist)

> [3.1 Aesthetics 9](#aesthetics)
>
> [3.2 Agriculture and Forestry Resources 9](#agriculture-and-forestry-resources)
>
> [3.3 Air Quality 10](#air-quality)
>
> [3.4 Biological Resources 11](#biological-resources)
>
> [3.5 Cultural Resources 12](#cultural-resources)
>
> [3.6 Energy 13](#energy)
>
> [3.7 Geology and Soils 13](#geology-and-soils)
>
> [3.8 Greenhouse Gas Emissions 13](#greenhouse-gas-emissions)
>
> [3.9 Hazards and Hazardous Materials 14](#hazards-and-hazardous-materials)
>
> [3.10 Hydrology and Water Quality 14](#hydrology-and-water-quality)
>
> [3.11 Land Use and Planning 15](#land-use-and-planning)
>
> [3.12 Mineral Resources 15](#mineral-resources)
>
> [3.13 Noise 15](#noise)
>
> [3.14 Population and Housing 16](#population-and-housing)
>
> [3.15 Public Services 17](#public-services)
>
> [3.16 Recreation 17](#recreation)
>
> [3.17 Transportation 17](#transportation)
>
> [3.18 Tribal Cultural Resources 18](#tribal-cultural-resources)
>
> [3.19 Utilities and Service Systems 18](#utilities-and-service-systems)
>
> [3.20 Wildfire 19](#wildfire)
>
> [3.21 Mandatory Findings of Significance 19](#mandatory-findings-of-significance)

[**4. Updated Mitigation Monitoring and Reporting Program 20**](#updated-mitigation-monitoring-and-reporting-program)

> [4.1 Project commitments 20](#project-commitments)
>
> [4.2 Mitigation measures 21](#mitigation-measures)
>
> [4.3 What changed from the 2021 program, and why 24](#what-changed-from-the-2021-program-and-why)
>
> [4.4 Calendar 24](#calendar)

[**5. Determination 26**](#determination)

[**6. Sources 26**](#sources)

#### 1. Summary

The Morrison Creek Transit Authority plans to finish building its bus yard at 8401 Ferrous Road in Sacramento. The Board approved the yard in 2021 after an environmental study called an Initial Study / Mitigated Negative Declaration (the 2021 study). The first part was graded in 2022. The plan for the rest has changed, so the California Environmental Quality Act (CEQA) requires the Authority to check whether the 2021 study still covers it. This addendum is that check.

##### 1.1 What is changing

- The yard would hold 84 buses: 36 that run on compressed natural gas (CNG) and 48 battery-electric buses. The 2021 plan was 60 CNG buses.

- The site grows from 9.6 to 11.4 acres. The Authority bought the 1.8-acre lot next door (the added parcel) in March 2026.

- A second gate, the East Gate, opens onto Wrenfield Avenue. Only electric buses would leave by it. CNG buses would leave by the North Gate on Ferrous Road. All buses would come in by the North Gate.

- Twenty-four charger cabinets would stand on ground-level pads behind the 8-foot wall that the Board required in 2021. The wall will be built.

- Heavy work on the added parcel would be done between November 30, 2026 and January 22, 2027, outside the burrowing owl breeding season.

##### 1.2 What we found

**The modified project would have no new significant effect, and no significant effect from 2021 would become more severe.** The points people are most likely to ask about are these.

| **Question**                               | **Answer**                                                                                                                                                                                   | **Section** |
|--------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------|
| **Will buses be louder at home?**          | Less than the level the Authority treats as significant at every group of homes studied. The increase is 1.9 decibels at Cordwood Court and 2.4 at Larkspur Commons. The limit at both is 5. | 3.13        |
| **Will the wall be built?**                | Yes. It must be finished before the first bus runs and before the chargers are tested at full power.                                                                                         | 3.13        |
| **Will buses stop on the railroad track?** | No. The City found the line of buses clears the track if 10 or fewer leave the North Gate in a quarter-hour. The plan has 6 at most, and 10 is now a fixed limit.                            | 3.17        |
| **Will construction harm air quality?**    | The worst day is 76.9 pounds of nitrogen oxides. The air district’s threshold is 85.                                                                                                         | 3.3         |
| **What about the owls?**                   | A pair of burrowing owls lives near the added parcel. The plan leaves them in place. The 2021 rule allowing owls to be moved out of their burrows is withdrawn.                              | 3.4         |
| **Was the added parcel polluted?**         | Yes. It was a truck fueling station, and some diesel remains 6 to 10 feet down. The case was closed in 2004. The project will not dig there, and new soil rules apply.                       | 3.9         |

##### 1.3 Why an addendum is the right document

CEQA Guidelines section 15164 calls for an addendum when an adopted study needs some changes but none of the events in section 15162 has occurred. Those events would require a new or subsequent study. The Authority looked at each one.

| **Section 15162 asks**                                                                                          | **Finding** | **Why**                                                                                                                                                                                                                                                                  |
|-----------------------------------------------------------------------------------------------------------------|-------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Do changes in the project cause new significant effects, or make earlier ones substantially more severe?        | No          | The larger fleet, second gate and chargers were tested against the 2021 thresholds. The gate plan, charger location and work sequence in Section 2 keep every result below them.                                                                                         |
| Have conditions around the site changed in a way that does the same?                                            | No          | Larkspur Commons, a 72-home building, opened across Wrenfield Avenue in November 2024. A hawk nest is closer and an owl pair is nearby. More freight trains use the track. Each is studied here, and each effect is less than significant with the program in Section 4. |
| Is there important new information showing new or worse effects, or better measures the Authority has declined? | No          | The burrowing owl became a candidate for state listing in October 2024, and the added parcel has a closed fuel-tank case. The measures are updated to fit both. The Authority has declined no measure that would reduce a significant effect.                            |

An addendum does not have to be circulated for public comment. The Board must consider it together with the 2021 study before it acts. Anyone may comment to the Board in writing or at the meeting.

##### 1.4 What the Board is asked to do

1.  Consider this addendum together with the 2021 study, and find that no subsequent study is required.

2.  Adopt the updated Mitigation Monitoring and Reporting Program in Section 4. It replaces the 2021 program for all remaining work and for operation.

3.  Approve the modified project described in Section 2.

4.  Direct staff to file a Notice of Determination within five working days, by September 24, 2026.

#### 2. The Modified Project

##### 2.1 Background

The Board adopted the 2021 study and approved the project on March 18, 2021 (Resolution No. 2021-07). Phase 1, which was grading and storm drains on the western 3.4 acres, was built from August to October 2022. The measures that applied to Phase 1 were carried out then. Everything else is Phase 2, which is the subject of this addendum.

The project’s goals have not changed: one Authority-owned yard for storing, fueling, maintaining and dispatching buses, with room to change to zero-emission buses. A federal grant would help pay for Phase 2. The Federal Transit Administration is handling its own review under federal law separately.

##### 2.2 What is different around the site

- **New homes.** Larkspur Commons has 72 homes on three floors, on the east side of Wrenfield Avenue. The land was vacant in 2021. The building face is 58 feet from the path buses would take.

- **A new crosswalk.** The City added a marked crosswalk with a flashing beacon on Wrenfield Avenue at Ferrous Road.

- **More trains.** The freight track that crosses Ferrous Road west of the yard now carries two to four trains a day, some before 6 a.m.

- **Wildlife.** An active Swainson’s hawk nest is 0.7 mile from the site. In 2021 the nearest was 3.4 miles away. A pair of burrowing owls is nesting on land near the project.

- **Sound levels.** They were measured again in June 2026 and are within 0.5 decibel of the 2020 levels.

##### 2.3 Approved and modified project compared

Table 1. Project features

| **Feature**              | **Approved in 2021**                                    | **Modified project**                                                                                                                                              |
|--------------------------|---------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Site**                 | 9.6 acres (APN 061-0150-012)                            | 11.4 acres (adds APN 061-0150-027, 1.8 acres)                                                                                                                     |
| **Buses**                | 60 CNG                                                  | 84: 36 CNG and 48 battery-electric                                                                                                                                |
| **Bus stalls**           | 60                                                      | 85                                                                                                                                                                |
| **Maintenance building** | 42,500 square feet, 34 feet high                        | 51,000 square feet, 34 feet high, same location                                                                                                                   |
| **Operations building**  | 14,200 square feet                                      | No change                                                                                                                                                         |
| **CNG fueling**          | 60 slow-fill posts                                      | 36 slow-fill posts                                                                                                                                                |
| **Charging**             | None                                                    | 24 cabinets and two transformers on ground-level pads, along a 560-foot overhead frame (gantry) 18 feet high. New 12-kilovolt electric service from Ferrous Road. |
| **Bus gates**            | North Gate                                              | North Gate and East Gate                                                                                                                                          |
| **South wall**           | 8 feet high, about 680 feet long                        | No change                                                                                                                                                         |
| **Employees**            | 118                                                     | 171                                                                                                                                                               |
| **Employee parking**     | 96 stalls                                               | 128 stalls (32 on the added parcel)                                                                                                                               |
| **Hours**                | First bus out about 4:30 a.m., last in about 12:30 a.m. | First bus out 4:20 a.m., last in 1:29 a.m. Yard staffed 24 hours.                                                                                                 |
| **Paved and built area** | 8.1 acres                                               | 9.6 acres, with a larger bioretention basin                                                                                                                       |
| **Yard lights**          | 30-foot poles                                           | 30-foot poles, with six more on the added parcel                                                                                                                  |
| **Water use**            | 9.4 acre-feet a year                                    | 11.8 acre-feet a year                                                                                                                                             |
| **Emergency generator**  | 350-kilowatt diesel                                     | No change                                                                                                                                                         |

Figure 1. Modified project and gate plan

(picture: Site map of the modified project. CNG buses leave by the North Gate and go west on Ferrous Road. Battery-electric buses leave by the East Gate, go north on Wrenfield Avenue and east on Ferrous Road. All buses arrive by the North Gate. An 8-foot wall runs along the south side next to Cordwood Court. Larkspur Commons is across Wrenfield Avenue from the East Gate.)

##### 2.4 How the yard will run

Three sets of rules are part of the project. They are called project commitments, and they are tracked and enforced in Section 4 in the same way as mitigation measures. They are set out in full there.

###### Gates (commitment PC-1)

CNG buses leave by the North Gate and turn left onto Ferrous Road. Electric buses leave by the East Gate, turn left onto Wrenfield Avenue, then right onto Ferrous Road. No bus goes south of the East Gate on Wrenfield Avenue. All buses come in by the North Gate. Employee cars may use either gate. Deliveries use the North Gate.

On a weekday, 42 trips leave by the North Gate and 54 by the East Gate. The plan sends the quieter buses past the homes on Wrenfield Avenue and keeps the number of buses crossing the railroad track low. The Authority tested other plans. If every bus left by the North Gate, as approved in 2021, up to 15 would leave in a quarter-hour and the line could reach the track. If CNG buses used the East Gate, noise at Larkspur Commons would rise by more than the 5-decibel limit.

Figure 2. Buses leaving in the morning, by gate, in each quarter-hour

(picture: Bar chart of weekday morning departures by quarter-hour. The North Gate has at most 6 CNG buses, in the periods starting 5:15 and 5:30. The East Gate has at most 9 electric buses, in the period starting 5:30. The North Gate limit is 10.)

###### Chargers (commitment PC-2)

All 24 cabinets and both transformers sit on the ground, at least 90 feet north of the south property line, and no cabinet is taller than the wall. Charging is planned for 9 p.m. to 5 a.m. every day.

##### 2.5 Construction schedule (commitment PC-3)

Phase 2 would start on November 30, 2026 and finish on June 2, 2028. No piles would be driven. The order of work matters for two reasons: heavy work near the owls must stay out of their breeding season, and too many machines at once would exceed the air quality threshold. For the second reason, underground utility work in the main yard (A1020) begins after grading of the added parcel (A1010) is done.

Table 2. Phase 2 schedule

| **No.** | **Activity**                                      | **Start**  | **Finish** |
|---------|---------------------------------------------------|------------|------------|
| A1000   | Clear the added parcel                            | 11/30/2026 | 12/4/2026  |
| A1010   | Grade the added parcel, including the basin       | 12/7/2026  | 1/22/2027  |
| A1020   | Utilities, electric duct bank and base, main yard | 1/25/2027  | 4/6/2027   |
| A1030   | Building foundations and slab                     | 1/4/2027   | 3/12/2027  |
| A1040   | Drilled shafts and gantry foundations             | 2/1/2027   | 3/19/2027  |
| A1050   | Steel and building shell                          | 3/15/2027  | 9/24/2027  |
| A1060   | Paving, main yard                                 | 4/26/2027  | 7/16/2027  |
| A1070   | Gantry steel and chargers                         | 5/3/2027   | 10/15/2027 |
| A1080   | South wall                                        | 3/22/2027  | 4/23/2027  |
| A1090   | Building interiors and shop equipment             | 9/27/2027  | 4/14/2028  |
| A1100   | Paving and striping, added parcel and East Gate   | 8/2/2027   | 9/10/2027  |
| A1110   | Coatings                                          | 3/6/2028   | 4/21/2028  |
| A1120   | Landscaping, testing and opening preparation      | 4/17/2028  | 6/2/2028   |

##### 2.6 Other approvals

The project also needs City of Sacramento encroachment, grading and building permits; a Sacramento Metropolitan Air Quality Management District (SMAQMD) permit for the generator; coverage under the state Construction General Permit; and electric service from SMUD. The closed fuel-tank case on the added parcel requires notice to the Central Valley Regional Water Quality Control Board (Regional Board). The City wrote on August 4, 2026 (PW-26-0388). It asked for the final gate plan with the encroachment permit application and said it can add gate conditions to that permit. The Authority will submit PC-1 as the gate plan and has no objection to the same terms becoming permit conditions. The City’s other points are answered in Sections 3.13 and 3.17.

#### 3. Environmental Checklist

This section covers every topic and question in the 2021 checklist. It uses the 2021 thresholds. The “New or worse?” column answers the question in CEQA Guidelines section 15162: would the modified project have a new significant effect, or make one from 2021 substantially more severe?

**NI** is no impact. **LTS** is less than significant. **LTS/M** is less than significant with mitigation. Where a 2026 finding differs from 2021, it is shaded and the text explains it.

##### 3.1 Aesthetics

| **Would the project:**                                                  | **2021** | **2026** | **New or worse?** |
|-------------------------------------------------------------------------|----------|----------|-------------------|
| a\) Have a substantial adverse effect on a scenic vista?                | NI       | NI       | No                |
| b\) Damage scenic resources within a state scenic highway?              | NI       | NI       | No                |
| c\) In an urbanized area, conflict with rules governing scenic quality? | LTS      | LTS      | No                |
| d\) Create substantial new light or glare?                              | LTS/M    | LTS/M    | No                |

**a, b)** There is still no designated vista or scenic highway nearby. **c)** The tallest building stays at 34 feet. The gantry is 18 feet, with nothing mounted on top. Both are below the 70-foot limit in the M-1 zone. The added parcel would hold parking, a drive, lights and a basin, with no building.

**d)** Six new light poles would stand on the added parcel, across the street from Larkspur Commons, where people on upper floors look down on the yard. MM AES-1 already limits spill light to 0.2 foot-candle at any residential property line. It now names the Larkspur Commons and Wrenfield Avenue property lines as places where the lighting plan must show compliance. The East Gate also faces Larkspur Commons, and most electric buses leave before sunrise. Each bus would turn its headlights across the front of the building for a moment. Drivers must use low beams at this gate. The impact is less than significant with mitigation.

##### 3.2 Agriculture and Forestry Resources

| **Would the project:**                                              | **2021** | **2026** | **New or worse?** |
|---------------------------------------------------------------------|----------|----------|-------------------|
| a\) Convert Important Farmland?                                     | NI       | NI       | No                |
| b\) Conflict with agricultural zoning or a Williamson Act contract? | NI       | NI       | No                |
| c, d) Conflict with forest zoning or lose forest land?              | NI       | NI       | No                |
| e\) Cause other changes that could convert farmland or forest?      | NI       | NI       | No                |

The 2021 study found the site and the land around it mapped as Urban and Built-Up Land. The added parcel is part of that land and was a fueling station. It has no farm or forest use.

##### 3.3 Air Quality

| **Would the project:**                                                            | **2021** | **2026** | **New or worse?** |
|-----------------------------------------------------------------------------------|----------|----------|-------------------|
| a\) Conflict with the air quality plan?                                           | LTS      | LTS      | No                |
| b\) Add considerably to a pollutant for which the region does not meet standards? | LTS/M    | LTS/M    | No                |
| c\) Expose sensitive people to substantial pollution?                             | LTS      | LTS/M    | No                |
| d\) Cause odors or other emissions affecting many people?                         | LTS      | LTS      | No                |

**a)** The modified project replaces CNG buses with electric ones and stays below every SMAQMD threshold. It does not conflict with the plan.

**b) Construction.** SMAQMD compares its threshold with the highest emissions on any one day, counting everything that can run together. The Authority added up the emissions of every activity in Table 2, day by day. The numbers include MM AQ-1 and the 20 percent cut in nitrogen oxides (NOx) from MM AQ-2.

Figure 3. NOx from construction on each working day

(picture: Chart of daily construction NOx from November 2026 to June 2028. The highest level is 76.9 pounds per day, from February 1 to March 12, 2027. The threshold is 85.)

Table 3. Highest construction day, with mitigation (pounds per day)

|                      | **NOx** | **PM10** | **PM2.5** |
|----------------------|---------|----------|-----------|
| **2021 study**       | 73.4    | 17.0     | 7.1       |
| **Modified project** | 76.9    | 16.0     | 6.5       |
| **Threshold**        | 85      | 80       | 82        |

The highest NOx day falls between February 1 and March 12, 2027, when utility work, building foundations and gantry foundations overlap. The order of work keeps it below the threshold. If added-parcel grading, utility work and building foundations ran together, NOx would reach 92.6 pounds, which is over it. PC-3 therefore keeps added-parcel grading and utility work from running on the same day. Yearly particulate emissions are at most 0.9 ton of PM10 and 0.4 ton of PM2.5, against limits of 14.6 and 15 tons.

Table 4. Operating emissions (pounds per day)

|                                  | **Approved (60 CNG)** | **Modified project** | **Threshold** |
|----------------------------------|-----------------------|----------------------|---------------|
| **Reactive organic gases (ROG)** | 6.1                   | 5.2                  | 65            |
| **NOx**                          | 38.2                  | 24.7                 | 65            |
| **PM10**                         | 9.4                   | 10.6                 | 80            |
| **PM2.5**                        | 2.9                   | 2.8                  | 82            |

NOx falls by about a third. PM10 rises slightly, because more miles and heavier buses make more tire, brake and road dust. It stays far below the threshold.

**c)** Electric buses have no tailpipe, and the number of CNG buses drops from 60 to 36. The generator and its 50-hour yearly testing limit do not change. The 2026 screening covered homes and buildings within 1,000 feet in every direction as they stand today, which includes Larkspur Commons. The highest added cancer risk is 1.9 in one million from operation and 4.4 in one million from construction. The threshold is 10. The construction result assumes low-emission Tier 4 engines. The 2021 program did not require them, so MM AQ-2 now does. That is why the finding now reads “with mitigation.” **d)** CNG fueling stays enclosed, and charging has no odor.

##### 3.4 Biological Resources

| **Would the project:**                                            | **2021** | **2026** | **New or worse?** |
|-------------------------------------------------------------------|----------|----------|-------------------|
| a\) Harm candidate, sensitive or special-status species?          | LTS/M    | LTS/M    | No                |
| b\) Harm riparian habitat or another sensitive community?         | NI       | NI       | No                |
| c\) Harm protected wetlands?                                      | NI       | NI       | No                |
| d\) Interfere with wildlife movement or nursery sites?            | LTS      | LTS      | No                |
| e\) Conflict with local policies protecting biological resources? | NI       | NI       | No                |
| f\) Conflict with a habitat conservation plan?                    | NI       | NI       | No                |

A biologist surveyed both parcels between March and June 2026.

**a) Swainson’s hawk** (state threatened). Hawks hunt over open grassland. Phase 2 would remove 6.4 acres of it: 4.8 on the original parcel and 1.6 on the added parcel. MM BIO-2 requires replacement acres for each phase, at a ratio set by the distance to the nearest active nest. The credits bought for Phase 1 in 2022, 2.55 acres at 0.75 to 1, cover Phase 1 only. The nearest nest is now 0.7 mile away, so the ratio for Phase 2 is 1 to 1. **The Authority must secure 6.4 acres before any Phase 2 ground is broken.** The nest is more than half a mile away, and no nest disturbance is expected.

**Western burrowing owl.** The owl was a species of special concern in 2021. Since October 2024 it has been a candidate under the California Endangered Species Act, which gives it the legal protection of a listed species while the state decides. A pair occupies a burrow near the added parcel, 190 feet beyond the edge of grading. No burrow showing owl use is on either project parcel. The exact location is not published, to protect the birds.

The 2021 measure told crews to move owls out with one-way doors and fill in their burrows, and it set a 250-foot buffer in the breeding season. Moving a candidate species that way now requires state authorization, and the biologist recommends a much wider buffer. MM BIO-3 is therefore replaced:

- Owls are left where they are. No one-way doors, burrow closure or relocation unless the California Department of Fish and Wildlife (CDFW) authorizes it in writing.

- Heavy work on the added parcel happens only from September 1 to January 31, at least 165 feet from the burrow and with a biologist on site. In the breeding season, February 1 to August 31, the distance is 660 feet. That takes in the whole added parcel, so heavy work there stops.

- Main yard work is 330 feet or more from the burrow and screened by buildings and fences. The biologist advises that it can go on all year with weekly checks of the burrow.

- Later paving, striping and planting on the added parcel is light work. It can go on in any season with a biologist watching.

With these changes the pair should be able to stay. The new measure protects owls better than the old one did. **Nesting birds.** MM BIO-1 stays, and applies to each activity that starts between February 1 and August 31. **Other species.** A white-tailed kite, which is fully protected, was seen flying over once. No nest is within half a mile. The site has no roosting habitat for western red bats.

**b, c)** Neither parcel has wetlands or riparian plants, and the Elder Creek channel would not be touched. **d)** Roads and buildings still surround the site. **e)** There are no trees on either parcel. **f)** The site remains outside any adopted plan in which the Authority takes part.

##### 3.5 Cultural Resources

| **Would the project:**               | **2021** | **2026** | **New or worse?** |
|--------------------------------------|----------|----------|-------------------|
| a\) Harm a historical resource?      | NI       | NI       | No                |
| b\) Harm an archaeological resource? | LTS/M    | LTS/M    | No                |
| c\) Disturb human remains?           | LTS/M    | LTS/M    | No                |

**a)** The fuel island on the added parcel dates from 1984 and is not eligible for the California Register. No other structure is there. **b, c)** The records search was updated on June 22, 2026, and an archaeologist walked the added parcel on June 30. No resource is recorded on either parcel, and none was seen. State law protects the confidentiality of archaeological records, so the details are kept in a confidential file and are not given here.

The archaeologist rates the chance of buried material on the added parcel as moderate to high. The 2021 rating for the original parcel was moderate. The archaeologist recommends the same monitoring and stop-work steps the Board adopted in 2021, applied to the added parcel, and sees no reason to test ahead of time. MM CUL-1 and CUL-2 now cover both parcels. With them, the 2021 finding still holds.

##### 3.6 Energy

| **Would the project:**                                       | **2021** | **2026** | **New or worse?** |
|--------------------------------------------------------------|----------|----------|-------------------|
| a\) Use energy wastefully or unnecessarily?                  | LTS      | LTS      | No                |
| b\) Conflict with a plan for renewable energy or efficiency? | LTS      | LTS      | No                |

The buildings must meet the state energy code in force when permits are issued. Electricity for 48 buses takes the place of natural gas, and most charging is at night. Miles driven without passengers (deadhead) rise from 1,180 to 1,395 on a weekday, or 18 percent, because the fleet is 40 percent larger. Per bus they fall from 19.7 to 16.6, or 16 percent. This energy supports public transit and is not wasteful. Moving to electric buses supports state energy plans.

##### 3.7 Geology and Soils

| **Would the project:**                                           | **2021** | **2026** | **New or worse?** |
|------------------------------------------------------------------|----------|----------|-------------------|
| a\) Cause harm from faults, shaking, liquefaction or landslides? | LTS      | LTS      | No                |
| b\) Cause substantial erosion or loss of topsoil?                | LTS      | LTS      | No                |
| c\) Be on unstable soil?                                         | LTS      | LTS      | No                |
| d\) Be on expansive soil?                                        | LTS      | LTS      | No                |
| e\) Have soils unable to support septic tanks?                   | NI       | NI       | No                |
| f\) Destroy a unique fossil resource or geologic feature?        | LTS/M    | LTS/M    | No                |

**a–e)** The added parcel adjoins the original one and is similar flat ground. The building code and geotechnical report still govern design, and they now also cover the gantry foundations and about 9,400 cubic yards of imported soil. Erosion is controlled by the storm water plan. The project uses the sewer, not septic tanks. **f)** Gantry shafts and deeper trenches may reach the Riverbank Formation, below about 5 feet, which has held fossils elsewhere in Sacramento. MM CUL-1 covers fossils and applies to all of this work.

##### 3.8 Greenhouse Gas Emissions

| **Would the project:**                            | **2021** | **2026** | **New or worse?** |
|---------------------------------------------------|----------|----------|-------------------|
| a\) Generate emissions with a significant effect? | LTS      | LTS      | No                |
| b\) Conflict with a plan to reduce emissions?     | LTS      | LTS      | No                |

**a)** The highest construction year, 2027, would produce 742 metric tons of carbon dioxide equivalent. The threshold is 1,100. Starting the utility work later moves some December 2026 work into 2027. Even if all 88 tons from December moved, 2027 would total 830. Operation would produce 4,980 metric tons a year, down from 6,240 for the approved project. That figure includes electricity for charging and the added deadhead miles. **b)** The project moves the fleet toward the state’s zero-emission bus goals and supports transit use, in line with the state Scoping Plan and the regional transportation plan.

##### 3.9 Hazards and Hazardous Materials

| **Would the project:**                                                             | **2021** | **2026** | **New or worse?** |
|------------------------------------------------------------------------------------|----------|----------|-------------------|
| a\) Create a hazard through routine use of hazardous materials?                    | LTS      | LTS      | No                |
| b\) Create a hazard through upset or accident?                                     | LTS/M    | LTS/M    | No                |
| c\) Handle hazardous materials within one-quarter mile of a school?                | NI       | NI       | No                |
| d\) Be on a hazardous materials site listed under Government Code section 65962.5? | NI       | LTS/M    | No                |
| e\) Create a safety hazard near an airport?                                        | NI       | NI       | No                |
| f\) Impair an emergency response plan?                                             | LTS      | LTS      | No                |
| g\) Expose people or structures to wildland fire?                                  | NI       | NI       | No                |

**a)** Fuels, oils and coolant are still handled under a hazardous materials business plan, which will be updated to cover the bus batteries and chargers. The City reviews fire safety for charging in its building permit.

**b, d)** The 2021 study found that the original parcel was not on a list. **The added parcel is.** It was the Wrenfield Cardlock, a truck fueling station, from 1984 to 1998. Three diesel tanks were removed in 1998. The state’s GeoTracker database lists it as a leaking underground storage tank cleanup site, Regional Board case S-1187. The Regional Board closed the case in 2004 and allowed some diesel to stay in the soil 6 to 10 feet under the old fuel island. Vapor was tested and is not a concern for paving and parking.

The closure letter requires notice to the Regional Board and a soil plan before anyone digs there. The electric duct bank does not cross the area. The bioretention basin would be dug to 5 feet, about 40 feet away. The 2021 soil plan covered only the old lumber storage area, where work was completed in 2022. MM HAZ-1 now requires a new plan and notice for the added parcel, keeps trenches, basins and pole foundations out of the old fuel island, and requires the basin to be lined unless the Regional Board agrees in writing that a liner is not needed. A liner keeps storm water from soaking through soil near the remaining diesel. Contaminated soil was a 2021 topic with the same kind of measure, so this is not a new kind of effect, and it is less than significant with mitigation.

**c)** The nearest school identified in 2021 is 0.6 mile away. The site grows about 190 feet to the east, which does not bring it within a quarter mile. **e)** The site is outside any airport plan area. **f)** The East Gate gives emergency crews a second way in, including when a train blocks Ferrous Road. **g)** The site is not near wildland.

##### 3.10 Hydrology and Water Quality

| **Would the project:**                                                | **2021** | **2026** | **New or worse?** |
|-----------------------------------------------------------------------|----------|----------|-------------------|
| a\) Violate water quality standards?                                  | LTS      | LTS      | No                |
| b\) Substantially reduce groundwater?                                 | LTS      | LTS      | No                |
| c\) Alter drainage so as to cause erosion, flooding or excess runoff? | LTS      | LTS      | No                |
| d\) Risk release of pollutants from flooding?                         | NI       | NI       | No                |
| e\) Conflict with a water quality or groundwater plan?                | LTS      | LTS      | No                |

**a, b, c, e)** Paved and built area rises from 8.1 to 9.6 acres. The bioretention basin is enlarged to treat the added runoff and hold the 10-year peak flow to what it was before the project. Construction needs coverage under the Construction General Permit and a storm water plan covering both parcels. If the basin is lined, treated water drains to the storm drain and the sizing must still meet the 10-year standard. **d)** The 2021 site is in Flood Zone X, outside the 100-year flood area. The added parcel is next to it. Its flood zone is checked in the City’s grading permit.


… (the rest is in the original file)

## Note\_to\_Ingrid\_INTERNAL.docx

[Open the file](output/Note_to_Ingrid_INTERNAL.docx) · Word document, 39 KB

**Elder Creek Phase 2 addendum: what I picked, what it costs, what to raise**

To: Ingrid Vega \| August 21, 2026 \| Internal. Not for the website or the packet.

An addendum works, but only with these four picks. Two go against Joe’s favorites, so please tell him before he reads it.

**What I picked**

| **Item**       | **Pick**                                                                       | **Why**                                                                                                                                                                                                                                                             |
|----------------|--------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Gates**      | CNG out North, electric out East, everyone in North. Pull-out times unchanged. | Joe’s split, reversed. His puts CNG past Larkspur Commons (72 homes, opened 2024, not in Yasmin’s first look): +7.0 dB against a limit of 5. Mine is +2.4. All-North puts up to 15 buses in a quarter-hour at the rail crossing; the City’s limit is 10. Mine is 6. |
| **Chargers**   | On the ground (Alt 2)                                                          | On the deck they stand above the wall: +5.4 dB at Cordwood Court even with the wall. On the ground: +1.9.                                                                                                                                                           |
| **South wall** | Keep it                                                                        | Without it, +6.5 dB, because the chargers run all night. We also promised it to a Cordwood Court neighbor in 2021.                                                                                                                                                  |
| **Schedule**   | Main yard utilities (A1020) start 1/25/27, not 12/14/26                        | The baseline overlaps three activities in January: 92.6 lb of NOx a day, limit 85. Now 76.9. Added-parcel grading cannot be the one to move, because of the owls.                                                                                                   |

**What it costs us**

- **Wall: \$412,000.** Already budgeted, but the savings Joe wanted are gone. Ground chargers cost about the same and leave 85 stalls for 84 buses.

- **Hawk credits: 6.4 acres before November 30.** The log says BIO-2 is complete, but that was Phase 1 only. At the 2021 ratio we would have owed 3.6. No price in the folder.

- **Float:** A1020 uses 22 of its 35 days. The critical path does not move.

- **Not priced:** Tier 4 equipment, owl and archaeology monitors, a soil plan for the old cardlock, and a basin liner. The liner is my addition; it drops out if the Regional Board says it is not needed.

**Raise with Sandra**

- **The owl deadline is the biggest risk to the grant.** Grading of the added parcel is planned to finish January 22 and must stop January 31. That is five spare working days, in the rainy season. If we miss it, the rest waits until September 1: 154 working days against 50 of float. Credits, the soil plan and the Regional Board notice should start now.

- **The City’s \$340,000.** The addendum reports their delay numbers and says no to the payment, because delay is not a CEQA impact. Someone should call Russell before it is posted. Whether to pay anything outside CEQA is a policy call.

- **Larkspur Commons.** 54 buses a weekday will leave past their windows, 44 before 7 a.m. They should hear it from us first.

**Raise with counsel**

- **Is an addendum enough?** I think so. The points to test: new homes, a listed cleanup site, and new commitments that the findings lean on. The fallback is a subsequent MND, which needs public review and would miss September 17.

- **Owl measure (BIO-3).** The 2021 version had us evict owls. They are now a state candidate species, so I replaced it. Christian has not reviewed the wording. Ask whether we should call CDFW before the vote.

- **Tribes.** I assumed an addendum does not reopen AB 52 consultation. One tribe asked Gerald for a heads-up; please send it early.

- **Confidential records.** Gerald’s email gives the location of a protected site. Keep it, and Christian’s memo with the owl location, out of the packet and website. The addendum and workbook give neither location.

**Before it is posted**

- Yasmin and Caleb should confirm the workbook. Their letters read as if Joe’s gate plan and the overlaps were fine. Caleb should also confirm which Tier 4 level his health screening used.

- Joe: reissue C-101 (Rev C shows the options and the wall note), confirm zoning and flood zone for the new parcel (not in the folder; I assumed both match), and confirm that the basin and light bases fit in the grading window.

- Bobby: the gate for each of the 96 blocks is in the workbook, Blocks sheet. Please confirm 1,395 deadhead miles still holds with electric buses leaving eastbound.

- Still needed: your signature block, a Board resolution, Gerald’s full report, and BIO-2 and HAZ-1 reopened in the log.
