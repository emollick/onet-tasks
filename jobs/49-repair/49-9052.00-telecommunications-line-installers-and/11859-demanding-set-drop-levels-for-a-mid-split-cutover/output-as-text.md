# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## QN447\_LE07\_drop\_schedule\_PROVISIONAL.xlsx

[Open the file](output/QN447_LE07_drop_schedule_PROVISIONAL.xlsx) · Excel workbook, 137 KB

**Sheet: Read first**

| LE-07 drop schedule and tap plates, work order 4471832 |   |   |
|---|---|---|
| Boroughline Broadband, node QN-447, Rosedale |   |   |
| Status |   |   |
|   | Not finished, and not released to crews | Four of the eight attachments were not in the package worked from: OSP-214 Rev F, BB-AM-09, the Wexcombe cable sheets and the as-built print (rev 4). Boroughline's limits and the part losses are therefore stand-ins, shown yellow on Inputs. |
| Firm now, from the survey readings |   |   |
|   | Bucket day, July 23 | 138-41 243 St (bad cable) and 244-34 139 Ave (about 311 ft of Series 6, needs Series 11). |
|   | New connectors | 138-28 243 St and 245-06 139 Ave. Loop ohms are 164.8 and 91.9, should be about 5 and 2. |
|   | 42 MHz gear comes off | Filters at 138-53, 244-06 and 245-10. Amps at 244-11 and 244-35. The stock list shows them as 42 MHz parts, and the new return runs to 85. |
|   | Safety | 138-21 243 St has no bond. 244-30 139 Ave is lying on the electric service. |
|   | Record errors | A3 plate is 17, not 20. Drop lengths wrong at 138-37, 243-06 and 244-34. |
| Provisional until OSP-214 is checked |   |   |
|   | Four plate changes | A4, A6, B2, B5. See Tap plates for how they hold up under other limits. |
|   | In-line parts and pads | Every "In line after" entry, the counts in Pulls 2 and 3, and the "In limits" column. |
| To finish it |   |   |
|   | 1. Inputs sheet | Type the real figures over the yellow cells. Parts, levels, work lines and the pull all rework themselves. |
|   | 2. Tap plates | Try plates in the yellow column. It carries the effect down the leg and counts against the four allowed. |
|   | 3. Material pull | Any red line is short at Hollis. Use the override column on Drop calc to swap parts, and clear the four overrides there now if they no longer fit. |
|   | 4. Layout | Check the schedule columns against OSP-214 section 6, which was not available. Check the A3 plate and spans against the print. |
|   | 5. Set Status | Change Inputs B5 to CONFIRMED. |
| Live tally |   |   |
|   | Active drops | 48 |
|   | Houses inside the limits now on Inputs | 48 |
|   | Houses outside | 0 |
|   | Houses with a stop July 29 | 27 |
|   | Plate changes (4 allowed) | 4 |
|   | Houses outside forward limits if nothing is done | 24 |
|   | Houses in, but within 1 dB of a limit | 16 |
|   | Stock lines short | 0 |
|   | Smallest margin, dB | 0.0523 |

**Sheet: Drop schedule**

| Drop schedule, QN-447 LE-07, mid-split cutover Wednesday July 29, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| NOT RELEASED TO CREWS. Site work in the work line is firm. Parts in line, plates and the In limits column are worked to stand-in limits, not OSP-214. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Loss and loop ohms are tap port to ground block. Levels dBmV at the gateway. Transmit is per 6.4 MHz. Order: 1 = do these stops first, 2 = any time that day, - = no stop. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # | Address | Tap | Port | New plate | Cable after work | Ft on record | Ft used | Loop ohms as read | Loop ohms after, 68 °F | Loss 111 as read | Loss 999 as read | Loss 111 after, 68 °F | Loss 999 after, 68 °F | In line now | In line after |
| 1 | 138-04 243 St | A1 | 1 | 20 | Series 6 | 72 | 72 | 2.5 | 2.7001 | 1.5 | 4.6 | 1.5528 | 4.7619 | none | FP-9 |
| 2 | 138-05 243 St | A1 | 2 | 20 | Series 6 | 145 | 145 | 5 | 5.3876 | 3 | 9.1 | 3.1024 | 9.4105 | none | none |
| 3 | 138-08 243 St | A1 | 3 | 20 | Series 6 | 61 | 61 | 2.1 | 2.2681 | 1.4 | 3.8 | 1.4493 | 3.9337 | none | FP-6 + CS-6 |
| 4 | 138-12 243 St | A2 | 1 | 20 | Series 6 | 111 | 111 | 3.8 | 4.085 | 2.4 | 6.9 | 2.4793 | 7.1281 | FP-6 | none |
| 5 | 138-13 243 St | A2 | 2 | 20 | Series 6 | 48 | 48 | 1.6 | 1.716 | 0.9 | 3 | 0.9288 | 3.096 | none | none |
| 6 | 138-16 243 St | A2 | 3 | 20 | Series 6 | 44 | 44 | 1.6 | 1.72 | 1.1 | 2.8 | 1.1364 | 2.8926 | none | none |
| 7 | 138-17 243 St | A2 | 4 | 20 | Series 6 | 135 | 135 | 4.6 | 4.9334 | 2.9 | 8.5 | 2.9928 | 8.7719 | none | none |
| 8 | 138-20 243 St | A3 | 1 | 17 | Series 6 | 49 | 49 | 1.7 | 1.819 | 1.1 | 2.9 | 1.134 | 2.9897 | none | FP-6 |
| 9 | 138-21 243 St | A3 | 2 | 17 | Series 6 | 91 | 91 | 3.1 | 3.3092 | 1.9 | 5.7 | 1.9567 | 5.8702 | none | FP-6 |
| 10 | 138-24 243 St | A3 | 3 | 17 | Series 6 | 48 | 48 | 1.7 | 1.819 | 1 | 3 | 1.0309 | 3.0928 | none | none |
| 11 | 138-25 243 St | A3 | 4 | 17 | Series 6 | 70 | 70 | 2.5 | 2.6687 | 1.4 | 4.5 | 1.4418 | 4.6344 | FP-3 | FP-3 |
| 12 | 138-28 243 St | A4 | 1 | 20 | Series 6 | 141 | 141 | 164.8 | 5.2121 | 8.2 | 9.4 | 3.1174 | 9.1586 | none | none |
| 13 | 138-29 243 St | A4 | 2 | 20 | Series 6 | 108 | 108 | 3.7 | 3.9223 | 2.3 | 6.6 | 2.3614 | 6.7762 | none | none |
| 14 | 138-32 243 St | A4 | 3 | 20 | Series 6 | 80 | 80 | 2.9 | 3.0814 | 1.8 | 5.1 | 1.8499 | 5.2415 | none | none |
| 15 | 138-36 243 St | A5 | 1 | 14 | Series 6 | 125 | 125 | 4.4 | 4.6323 | 2.8 | 8 | 2.8659 | 8.1883 | FP-3 | none |
| 16 | 138-37 243 St | A5 | 2 | 14 | Series 6 | 140 | 48 | 1.7 | 1.7856 | 1 | 3.2 | 1.0225 | 3.272 | none | FP-6 |
| 17 | 138-40 243 St | A5 | 3 | 14 | Series 6 | 92 | 92 | 3.2 | 3.3689 | 1.9 | 5.7 | 1.9447 | 5.8342 | none | FP-3 |
| 18 | 138-41 243 St | A5 | 4 | 14 | Series 6 | 107 | 107 | 3.8 | 3.9553 | 5.9 | 20.1 | 2.3657 | 6.9502 | none | FP-6 |
| 19 | 138-44 243 St | A6 | 1 | 11 | Series 6 | 113 | 113 | 4 | 4.1919 | 2.5 | 7.3 | 2.5536 | 7.4566 | none | FP-3 |
| 20 | 138-45 243 St | A6 | 2 | 11 | Series 6 | 69 | 69 | 2.4 | 2.5094 | 1.6 | 4.3 | 1.6327 | 4.3878 | none | FP-6 |
| 21 | 138-48 243 St | A6 | 3 | 11 | Series 6 | 81 | 81 | 2.8 | 2.9343 | 1.8 | 4.9 | 1.8386 | 5.0051 | none | FP-3 |
| 22 | 138-49 243 St | A6 | 4 | 11 | Series 59 | 133 | 133 | 7.2 | 7.5282 | 3.7 | 10.7 | 3.7755 | 10.9184 | none | EQ-6 |
| 23 | 138-52 243 St | A7 | 1 | 8 | Series 6 | 83 | 83 | 3 | 3.1296 | 2 | 5.2 | 2.0387 | 5.3007 | none | EQ-6 |
| 24 | 138-53 243 St | A7 | 2 | 8 | Series 6 | 43 | 43 | 1.5 | 1.5613 | 1 | 2.8 | 1.0183 | 2.8513 | RA-6/42 | FP-3 |
| 25 | 138-56 243 St | A7 | 3 | 8 | Series 6 | 55 | 55 | 2 | 2.0864 | 1.3 | 3.8 | 1.3252 | 3.8736 | none | EQ-6 |
| 26 | 243-06 139 Ave | B1 | 1 | 23 | Series 6 | 60 | 135 | 4.8 | 4.996 | 3 | 8.5 | 3.055 | 8.6558 | none | none |
| 27 | 243-07 139 Ave | B1 | 2 | 23 | Series 6 | 155 | 155 | 5.5 | 5.7117 | 3.4 | 9.8 | 3.4588 | 9.9695 | none | none |
| 28 | 243-10 139 Ave | B1 | 3 | 23 | Series 6 | 139 | 139 | 4.9 | 5.1001 | 2.9 | 8.8 | 2.9532 | 8.9613 | none | none |
| 29 | 243-11 139 Ave | B1 | 4 | 23 | Series 6 | 146 | 146 | 5.2 | 5.4001 | 3 | 9.3 | 3.0519 | 9.4608 | none | FP-3 |
| 30 | 243-30 139 Ave | B2 | 1 | 23 | Series 6 | 99 | 99 | 3.5 | 3.6347 | 2.1 | 6.4 | 2.1363 | 6.5107 | none | none |
| 31 | 243-31 139 Ave | B2 | 2 | 23 | Series 6 | 122 | 122 | 4.4 | 4.559 | 2.8 | 8 | 2.8455 | 8.1301 | none | none |
| 32 | 243-34 139 Ave | B2 | 3 | 23 | Series 6 | 103 | 103 | 3.7 | 3.8424 | 2.1 | 6.6 | 2.1363 | 6.7141 | none | none |
| 33 | 243-35 139 Ave | B2 | 4 | 23 | Series 6 | 141 | 141 | 5 | 5.1807 | 3 | 9.2 | 3.0488 | 9.3496 | none | none |
| 34 | 244-06 139 Ave | B3 | 1 | 17 | Series 6 | 126 | 126 | 4.5 | 4.6417 | 2.6 | 8.3 | 2.6369 | 8.4178 | RA-6/42 | none |
| 35 | 244-07 139 Ave | B3 | 2 | 17 | Series 6 | 62 | 62 | 2.3 | 2.3671 | 1.4 | 3.9 | 1.4184 | 3.9514 | FP-6 | FP-6 |
| 36 | 244-10 139 Ave | B3 | 3 | 17 | Series 6 | 144 | 144 | 5.1 | 5.2606 | 3.2 | 9.1 | 3.2454 | 9.2292 | none | FP-6 |
| 37 | 244-11 139 Ave | B3 | 4 | 17 | Series 6 | 102 | 102 | 3.6 | 3.705 | 2.2 | 6.3 | 2.229 | 6.383 | HA-15/42 | none |
| 38 | 244-30 139 Ave | B4 | 1 | 17 | Series 6 | 96 | 96 | 3.4 | 3.4913 | 2 | 6.2 | 2.0243 | 6.2753 | none | none |
| 39 | 244-31 139 Ave | B4 | 2 | 17 | Series 6 | 126 | 126 | 4.5 | 4.6106 | 2.5 | 8.1 | 2.5278 | 8.1901 | none | none |
| 40 | 244-34 139 Ave | B4 | 3 | 17 | Series 11 | 190 | 311 | 11.2 | 4.665 | 6.8 | 19.8 | 4.2918 | 13.5285 | none | none |
| 41 | 244-35 139 Ave | B4 | 4 | 17 | Series 6 | 46 | 46 | 1.7 | 1.7418 | 1 | 3 | 1.0111 | 3.0334 | HA-15/42 | none |
| 42 | 245-06 139 Ave | B5 | 1 | 14 | Series 6 | 53 | 53 | 91.9 | 1.9592 | 5.1 | 4.5 | 1.1718 | 3.4426 | none | none |
| 43 | 245-07 139 Ave | B5 | 2 | 14 | Series 6 | 79 | 79 | 2.9 | 2.958 | 2 | 4.9 | 2.0182 | 4.9445 | none | none |
| 44 | 245-10 139 Ave | B5 | 3 | 14 | Series 6 | 41 | 41 | 1.5 | 1.5334 | 1 | 2.7 | 1.0101 | 2.7273 | RA-6/42 | none |
| 45 | 245-11 139 Ave | B5 | 4 | 14 | Series 6 | 85 | 85 | 3.1 | 3.162 | 1.7 | 5.6 | 1.7154 | 5.6509 | none | none |
| 46 | 245-30 139 Ave | B6 | 1 | 8 | Series 6 | 66 | 66 | 2.4 | 2.4426 | 1.5 | 4.3 | 1.5121 | 4.3347 | none | FP-9 |
| 47 | 245-31 139 Ave | B6 | 2 | 8 | Series 6 | 66 | 66 | 2.4 | 2.4372 | 1.5 | 4.5 | 1.5106 | 4.5317 | FP-3 | FP-3 |
| 48 | 245-34 139 Ave | B6 | 3 | 8 | Series 6 | 57 | 57 | 2 | 2.0355 | 1.2 | 3.6 | 1.2097 | 3.629 | none | FP-3 |
| Shaded orange: first stops. Grey: no stop. Not active, no row: 138-33 243 St (A4-4) and 245-35 139 Ave (B6-4), closed 2024, capped at the tap. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| In-line parts go on the house side of the ground block. Meter checks should land within about 2 dB. If not, stop and call before leaving. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Tap plates**

| Tap plates, LE-07 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| NOT RELEASED. New plates are working picks on stand-in limits. Earl's crew should not hang them until OSP-214 is checked. |   |   |   |   |   |   |   |   |   |   |   |
| Tap | Houses on it | Plate on record | Plate really up there | New plate (pick) | Action | Part to draw | Tap port 111 now | Tap port 999 now | Tap port 111 new | Tap port 999 new | Why |
| A1 | 3 | 20 | 20 | 20 | Leave |   | 11.5667 | 18.0667 | 13.5667 | 23.0667 | Hot for two close houses. Trimmed at the block, so the plate stays. |
| A2 | 4 | 20 | 20 | 20 | Leave |   | 9.95 | 13.55 | 11.95 | 18.55 | All four houses come in on this plate. |
| A3 | 4 | 20 | 17 | 17 | Leave |   | 11.275 | 12.425 | 13.275 | 17.425 | RECORD IS WRONG: it says 20, readings say 17. Read the face plate that night. No change picked. |
| A4 | 3 | 14 | 14 | 20 | Change 14 to 20 | TP4-20 | 12.1 | 10.2667 | 8.1 | 9.2667 | Runs hot at 111 and the gateways would transmit too low. A 20 saves two pads on this pole and passes about 1 dB more down the leg. |
| A5 | 4 | 14 | 14 | 14 | Leave |   | 9.4 | 4.85 | 12.2 | 10.85 | No change. |
| A6 | 4 | 14 | 14 | 11 | Change 14 to 11 | TP4-11 | 6.75 | -1 | 12.55 | 8 | Cold at 999 for the long runs. An 11 lifts 138-49 (Series 59 drop, no bucket until August 20) and keeps it in without a new drop. |
| A7 | 3 | 8 | 8 | 8 | Leave |   | 9.9667 | -0.8667 | 11.0667 | 3.3333 | End of line. Loses about 1 dB net from the A4 and A6 changes and still works. |
| B1 | 4 | 23 | 23 | 23 | Leave |   | 8.225 | 13.9 | 10.225 | 18.9 | No change. |
| B2 | 4 | 17 | 17 | 23 | Change 17 to 23 | TP4-23 | 12.775 | 15.95 | 8.775 | 14.95 | Hottest house levels on Leg B. On the 17 all four need a pad. On a 23 none do. |
| B3 | 4 | 17 | 17 | 17 | Leave |   | 10.55 | 10.675 | 12.95 | 16.375 | No change. |
| B4 | 4 | 17 | 17 | 17 | Leave |   | 8.6 | 6 | 11 | 11.7 | No change. 244-34 is fixed with cable, not the plate. |
| B5 | 4 | 11 | 11 | 14 | Change 11 to 14 | TP4-14 | 12.5 | 6.9 | 11.9 | 9.6 | Hot at 111 with low transmit. On the 11 three of four need a pad. On a 14 none do, and B6 gets about 2 dB more. |
| B6 | 3 | 8 | 8 | 8 | Leave |   | 11.3 | 2.6 | 15.4 | 10.1 | End of line. Gains about 2 dB from the B5 change. |
| Changes used |   |   |   |   | 4 of 4 | ok |   |   |   |   |   |
| How the picks hold up if the real limits differ |   |   |   |   |   |   |   |   |   |   |   |
| Each line is this workbook run again with other limits (typed results, not live). It counts houses no stocked part can bring in, with both new drops up. Stock shortages are not counted. |   |   |   |   |   |   |   |   |   |   |   |
| Case | Forward limits |   | Transmit limits |   | Houses out, plates as now |   | Houses out, these picks |   | Which, with these picks |   |   |
| 1 | -7 to +7 |   | 35 to 50 |   | 1 |   | 0 |   | none |   |   |
| 2 | -7 to +7 |   | 38 to 50 |   | 2 |   | 0 |   | none |   |   |
| 3 | -7 to +7 |   | 35 to 48 |   | 1 |   | 1 |   | 138-28 |   |   |
| 4 | -8 to +8 |   | 35 to 51 |   | 1 |   | 0 |   | none |   |   |
| 5 | -10 to +10 |   | 35 to 50 |   | 0 |   | 0 |   | none |   |   |
| 6 | -10 to +7 |   | 36 to 50 |   | 0 |   | 0 |   | none |   |   |
| 7 | -7 to +10 |   | 38 to 49 |   | 3 |   | 0 |   | none |   |   |
| 8 | -6 to +6 |   | 35 to 50 |   | 2 |   | 2 |   | 138-28, 245-11 |   |   |
| 9 | -5 to +7 |   | 36 to 49 |   | 2 |   | 5 |   | 138-28, 138-49, 138-52, 138-56, 245-11 |   |   |
| 10 | -5 to +5 |   | 35 to 50 |   | 5 |   | 5 |   | 138-28, 138-49, 138-52, 138-56, 245-11 |   |   |
| Yellow line = the stand-in limits now on Inputs. Forward is checked at 111 and 999 MHz, transmit at 17 and 85 MHz per 6.4 MHz. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Material pull**

| Material pull, LE-07, for Folake Tidwell, Hollis |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Pull 1 (Thu July 23) is good to go now. HOLD Pull 2 and the in-line parts in Pull 3 until the limits are confirmed; counts may change. |   |   |   |   |   |   |   |   |
| Pull 1. Bucket day, Thursday July 23 |   |   |   |   |   |   |   |   |
| Part | Description | Unit | Needed | Spare | Pull | On hand July 14 | Left after | For |
| DC-6M | Drop cable, Series 6, messengered, black | FT | 120 | 0 | 120 | 2150 | 2030 | 138-41 243 St. Run plus 10% for sag, drip loops and waste, rounded up to 5 ft. |
| DC-11M | Drop cable, Series 11, messengered, black | FT | 345 | 0 | 345 | 640 | 295 | 244-34 139 Ave. Readings say about 311 ft, not the 190 on record. Same 10%. One piece, no splice. |
| FC-6 | F connector, compression, Series 6 | EA | 2 | 2 | 4 | 410 | 406 | 138-41, both ends |
| FC-11 | F connector, compression, Series 11 | EA | 2 | 2 | 4 | 36 | 32 | 244-34, both ends |
| GB-1 | Ground block, single, 3 GHz | EA | 2 | 0 | 2 | 58 | 56 | New block at each replaced drop |
| PW-6 | P-hook and drop clamp set | EA | 4 | 0 | 4 | 73 | 69 | Both ends of both drops. Check the clamp takes Series 11. |
| Pull 2. Amp night, Tuesday July 28 |   |   |   |   |   |   |   |   |
| Part | Description | Unit | Needed | Spare | Pull | On hand July 14 | Left after | For |
| TP4-29 | Tap plate, 4-way, 29 dB | EA | 0 | 0 | 0 | 4 | 4 | None |
| TP4-26 | Tap plate, 4-way, 26 dB | EA | 0 | 0 | 0 | 6 | 6 | None |
| TP4-23 | Tap plate, 4-way, 23 dB | EA | 1 | 0 | 1 | 5 | 4 | Tap B2 plate only, housing stays |
| TP4-20 | Tap plate, 4-way, 20 dB | EA | 1 | 0 | 1 | 7 | 6 | Tap A4 plate only, housing stays |
| TP4-17 | Tap plate, 4-way, 17 dB | EA | 0 | 0 | 0 | 8 | 8 | None |
| TP4-14 | Tap plate, 4-way, 14 dB | EA | 1 | 0 | 1 | 9 | 8 | Tap B5 plate only, housing stays |
| TP4-11 | Tap plate, 4-way, 11 dB | EA | 1 | 0 | 1 | 6 | 5 | Tap A6 plate only, housing stays |
| TP4-8T | Tap plate, 4-way, 8 dB | EA | 0 | 0 | 0 | 5 | 5 | None |
| Pull 3. House crews, Wednesday July 29 |   |   |   |   |   |   |   |   |
| Part | Description | Unit | Needed | Spare | Pull | On hand July 14 | Left after | For |
| FP-3 | Flat attenuator, in-line, F, 3 dB | EA | 6 | 0 | 6 | 6 | 0 | In-line parts, per the drop schedule |
| FP-6 | Flat attenuator, in-line, F, 6 dB | EA | 7 | 0 | 7 | 7 | 0 | In-line parts, per the drop schedule |
| FP-9 | Flat attenuator, in-line, F, 9 dB | EA | 2 | 0 | 2 | 2 | 0 | In-line parts, per the drop schedule |
| FP-12 | Flat attenuator, in-line, F, 12 dB | EA | 0 | 0 | 0 | 11 | 11 | In-line parts, per the drop schedule |
| CS-6 | Cable simulator, in-line, F, 6 dB | EA | 1 | 0 | 1 | 3 | 2 | In-line parts, per the drop schedule |
| CS-10 | Cable simulator, in-line, F, 10 dB | EA | 0 | 0 | 0 | 2 | 2 | In-line parts, per the drop schedule |
| EQ-6 | Drop equalizer, in-line, F, 6 dB | EA | 3 | 0 | 3 | 8 | 5 | In-line parts, per the drop schedule |
| EQ-10 | Drop equalizer, in-line, F, 10 dB | EA | 0 | 0 | 0 | 2 | 2 | In-line parts, per the drop schedule |
| RA-6/85 | Return attenuator, in-line, F, 6 dB | EA | 0 | 0 | 0 | 5 | 5 | In-line parts, per the drop schedule |
| RA-9/85 | Return attenuator, in-line, F, 9 dB | EA | 0 | 0 | 0 | 3 | 3 | In-line parts, per the drop schedule |
| GW-10 | Ground wire, 10 AWG solid copper, green | FT | 20 | 0 | 20 | 900 | 880 | 138-21 bond. Run not measured, 20 ft allowed. |
| GC-10 | Ground clamp, bronze | EA | 1 | 0 | 1 | 41 | 40 | 138-21 bond |
| PW-6 | P-hook and drop clamp set | EA | 1 | 0 | 1 | 73 | 68 | 244-30, re-hang clear of the electric service |
| FC-6 | F connector, compression, Series 6 | EA | 4 | 4 | 8 | 410 | 398 | 138-28 and 245-06, both ends. Crews normally carry these. |
| FF-1 | F barrel splice, 3 GHz | EA | 2 | 0 | 2 | 120 | 118 | 244-11 and 244-35, where the amps come out |
| These picks take every FP-3, FP-6 and FP-9 on the shelf, with no spares. FP-12 is the only pad with stock left. |   |   |   |   |   |   |   |   |
| Hold back for the August 20 bucket: 150 ft DC-6M in case 138-49 (Series 59, 133 ft) has to be replaced. There is enough. |   |   |   |   |   |   |   |   |
| Everything taken off a house is scrap: FP pads, RA-6/42 filters, HA-15/42 amps, old drops. None goes back up. Do not issue RA-6/42 or HA-15/42 for LE-07. |   |   |   |   |   |   |   |   |

**Sheet: Record corrections**

| Corrections to the plant record, LE-07 |   |   |   |   |   |
|---|---|---|---|---|---|
| "On record" is what our survey sheet copied from the plant record. Check it against the rev 4 print before this goes out. |   |   |   |   |   |
| Where | Item | On record | Should read | How we know | After our work |
| Tap A3 | Plate | 20 dB | 17 dB | Tap port level plus a 20 dB plate would mean the line gets hotter past A2 at 111 MHz. 17 is the only plate that fits both frequencies. | Stays 17 dB. Earl's crew reads the face plate July 29. |
| 138-37 243 St | Drop length | 140 ft | 48 ft | Loop ohms and loss both give the same short length. | No change |
| 243-06 139 Ave | Drop length | 60 ft | 135 ft | Loop ohms and loss agree. The drop runs down the side of the house to the rear porch. | No change |
| 244-34 139 Ave | Drop length, cable | 190 ft, Series 6 | 311 ft | Loop ohms and loss agree. The cable is sound Series 6, it is just long. House is behind 244-32, drop goes down the alley. | Series 11 from July 23. Wheeled length to follow. |
| 138-41 243 St | Drop | 107 ft, Series 6 | 107 ft, right | Length is right by loop ohms, but loss at 999 is three times what it should be. | New Series 6, July 23 |
| 138-53, 244-06, 245-10 | Return filter | not known | RA-6/42 in line | Found at the block in March. Made for a 42 MHz return. | Removed July 29 |
| 244-11, 244-35 | House amp | not known | HA-15/42 | Found in the outside box in March. Made for a 42 MHz return. | Removed July 29 |
| 138-21 243 St | Bond | not known | Open | Bond wire cut off at the meter pan when siding was done. | Re-bonded July 29 |
| Taps A4, A6, B2, B5 | Plate | 14, 14, 17, 11 | As recorded | Readings agree with the record. | Working pick: 20, 11, 23, 14 |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Yellow = stand-in, needs the Boroughline or Wexcombe figure. Blue text = from a file we have. Black = formula. |   |   |   |   |   |   |   |
| A. Release status and limits |   |   |   |   |   |   |   |
| Status of the yellow figures | STAND-IN |   |   |   |   |   | Change to CONFIRMED when every yellow cell on this sheet has been replaced or checked. The "provisional" wording then drops off the crew sheets. |
| Gateway forward, lowest (dBmV) | -7 |   |   |   |   |   | OSP-214 Rev F figure needed. Stand-in is common operator practice, NOT Boroughline's number. |
| Gateway forward, highest (dBmV) | 7 |   |   |   |   |   | As above. Checked at 111 and 999 MHz. |
| Gateway transmit, lowest (dBmV per 6.4 MHz) | 35 |   |   |   |   |   | As above. Checked at 17 and 85 MHz. |
| Gateway transmit, highest (dBmV per 6.4 MHz) | 50 |   |   |   |   |   | As above. |
| Guard band inside the limits (dB) | 0 |   |   |   |   |   | Set above 0 to hold a working margin. OSP-214 may set one. |
| Reference temperature (°F) | 68 |   |   |   |   |   | Losses and loop ohms are brought to this temperature. OSP-214 may set a different one, or a hot-day check. |
| B. LE-07 line-up at the port (alignment sheet, 06/22/2026) |   |   |   |   |   |   |   |
| MHz | Present | Mid-split |   |   |   |   |   |
| 111 | 36 | 38 |   |   |   |   | Only 111 and 999 MHz were read in the survey, so those are the two forward frequencies worked. |
| 261 | 37.5 | 40 |   |   |   |   |   |
| 405 | 39 | 42 |   |   |   |   |   |
| 555 | 40.5 | 44 |   |   |   |   |   |
| 705 | 42 | 46 |   |   |   |   |   |
| 855 | 43.5 | 48.1 |   |   |   |   |   |
| 999 | 45 | 50 |   |   |   |   |   |
| Return at port, 17 to 85 MHz (per 6.4 MHz) | 16 | 12 |   |   |   |   | Present return runs 5-42 MHz only. Flat at the port, set by the CMTS. |
| C. Cable at 68 °F, per 100 ft |   |   |   |   |   |   |   |
| Cable | Loop ohms | dB at 111 | dB at 999 |   |   |   |   |
| Series 6 | 3.6965 | 2.2109 | 6.4955 |   |   |   | Worked from our own readings on 41 good Series 6 drops. Check against the Wexcombe sheet. |
| Series 11 | 1.5 | 1.38 | 4.35 |   |   |   | Stand-in, typical for this class of cable. Wexcombe figures needed. Drives 244-34. |
| Series 59 | 5.6603 | 2.8387 | 8.2093 |   |   |   | From the one Series 59 drop, 138-49. Information only. |
| Loop ohms, change per °F | 0.0022 |   |   |   |   |   | Copper, 0.00393 per °C. Our readings agree. |
| Loss, change per °F | 0.001 |   |   |   |   |   | Usual rule, 1% per 10 °F. Our readings agree (0.07% to 0.14%). |
| 17 MHz as a share of 111 MHz loss | 0.3913 |   |   |   |   |   | Cable loss goes with the square root of frequency. The measured 999/111 ratio is 2.96, the rule says 3.00. |
| 85 MHz as a share of 111 MHz loss | 0.8751 |   |   |   |   |   |   |
| D. Inside splitters, loss ground block to gateway leg (dB) |   |   |   |   |   |   |   |
| Splitter | 17 MHz | 85 MHz | 111 MHz | 999 MHz |   |   |   |
| direct | 0 | 0 | 0 | 0 |   |   | Stand-ins. BB-AM-09 figures needed. |
| 2-way | 3.5 | 3.5 | 3.5 | 4 |   |   |   |
| 3-way | 5.5 | 5.5 | 5.5 | 6.5 |   |   | Taken as a balanced 3-way. If BB-AM-09 shows uneven legs, the gateway leg has to be known. |
| 4-way | 7 | 7 | 7 | 8 |   |   |   |
| E. Tap plates, 4-way, through loss and stock |   |   |   |   |   |   |   |
| Plate dB | Through 111 | Through 999 | Stock part | On hand |   |   |   |
| 29 | 0.3 | 0.8 | TP4-29 | 4 |   |   | Stand-ins. BB-AM-09 figures needed. Tap drop value taken as the plate number. 8 dB plate taken as end of line. |
| 26 | 0.3 | 0.9 | TP4-26 | 6 |   |   |   |
| 23 | 0.4 | 1 | TP4-23 | 5 |   |   |   |
| 20 | 0.5 | 1.2 | TP4-20 | 7 |   |   |   |
| 17 | 0.8 | 1.7 | TP4-17 | 8 |   |   |   |
| 14 | 1.3 | 2.2 | TP4-14 | 9 |   |   |   |
| 11 | 3 | 4 | TP4-11 | 6 |   |   |   |
| 8 | 0 | 0 | TP4-8T | 5 |   |   |   |
| F. In-line parts, loss (dB). The picker tries them top to bottom and takes the first that passes. |   |   |   |   |   |   |   |
| Choice | Part 1 | Part 2 | 17 MHz | 85 MHz | 111 MHz | 999 MHz | Note |
| none |   |   | 0 | 0 | 0 | 0 |   |
| FP-3 | FP-3 |   | 3 | 3 | 3 | 3 | Pads: nameplate value, flat. All other figures are guesses at part shape from the stock description. |
| FP-6 | FP-6 |   | 6 | 6 | 6 | 6 |   |
| FP-9 | FP-9 |   | 9 | 9 | 9 | 9 |   |
| FP-12 | FP-12 |   | 12 | 12 | 12 | 12 |   |
| CS-6 | CS-6 |   | 0.8 | 1.8 | 2.1 | 6 |   |
| CS-10 | CS-10 |   | 1.3 | 2.9 | 3.4 | 10 |   |
| EQ-6 | EQ-6 |   | 6.5 | 6 | 6 | 1 | Equalizer taken to pad the return as well. BB-AM-09 must confirm: if it passes the return clean, transmit drops 6 dB where an EQ is used. |
| EQ-10 | EQ-10 |   | 10.5 | 10 | 10 | 1 |   |
| RA-6/85 | RA-6/85 |   | 6 | 6 | 0.5 | 1 |   |
| RA-9/85 | RA-9/85 |   | 9 | 9 | 0.5 | 1 |   |
| FP-3 + CS-6 | FP-3 | CS-6 | 3.8 | 4.8 | 5.1 | 9 | Combinations add up the single-part rows. BB-AM-09 or OSP-214 may not allow two parts in line. |
| FP-6 + CS-6 | FP-6 | CS-6 | 6.8 | 7.8 | 8.1 | 12 |   |

… (7 more rows in the original file)

**Sheet: Survey**

| Survey |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| March 2026 readings as taken (blue), then brought to the reference temperature and tested against the cable. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Row | Address | Tap | Port | Date | Plate on record | Cable on record | Air °F | Drop ft on record | Tap port 111 | Tap port 999 | GB in 111 | GB in 999 | Loop ohms | Inside wire ft | Inside splitter |
| 1 | 138-04 243 St | A1 | 1 | 2026-03-10 | 20 | Series 6 | 34 | 72 | 11.5 | 18.1 | 10 | 13.5 | 2.5 | 40 | direct |
| 2 | 138-05 243 St | A1 | 2 | 2026-03-10 | 20 | Series 6 | 35 | 145 | 11.5 | 18 | 8.5 | 8.9 | 5 | 50 | 2-way |
| 3 | 138-08 243 St | A1 | 3 | 2026-03-10 | 20 | Series 6 | 34 | 61 | 11.7 | 18.1 | 10.3 | 14.3 | 2.1 | 45 | direct |
| 4 | 138-12 243 St | A2 | 1 | 2026-03-10 | 20 | Series 6 | 36 | 111 | 10 | 13.6 | 7.6 | 6.7 | 3.8 | 25 | 3-way |
| 5 | 138-13 243 St | A2 | 2 | 2026-03-10 | 20 | Series 6 | 37 | 48 | 9.8 | 13.5 | 8.9 | 10.5 | 1.6 | 34 | 3-way |
| 6 | 138-16 243 St | A2 | 3 | 2026-03-10 | 20 | Series 6 | 36 | 44 | 10 | 13.5 | 8.9 | 10.7 | 1.6 | 35 | 3-way |
| 7 | 138-17 243 St | A2 | 4 | 2026-03-10 | 20 | Series 6 | 37 | 135 | 10 | 13.6 | 7.1 | 5.1 | 4.6 | 50 | 3-way |
| 8 | 138-20 243 St | A3 | 1 | 2026-03-10 | 20 | Series 6 | 38 | 49 | 11.3 | 12.4 | 10.2 | 9.5 | 1.7 | 60 | direct |
| 9 | 138-21 243 St | A3 | 2 | 2026-03-10 | 20 | Series 6 | 39 | 91 | 11.4 | 12.4 | 9.5 | 6.7 | 3.1 | 30 | 2-way |
| 10 | 138-24 243 St | A3 | 3 | 2026-03-10 | 20 | Series 6 | 38 | 48 | 11.2 | 12.4 | 10.2 | 9.4 | 1.7 | 15 | 3-way |
| 11 | 138-25 243 St | A3 | 4 | 2026-03-10 | 20 | Series 6 | 39 | 70 | 11.2 | 12.5 | 9.8 | 8 | 2.5 | 50 | 2-way |
| 12 | 138-28 243 St | A4 | 1 | 2026-03-10 | 14 | Series 6 | 41 | 141 | 12 | 10.4 | 3.8 | 1 | 164.8 | 40 | 2-way |
| 13 | 138-29 243 St | A4 | 2 | 2026-03-10 | 14 | Series 6 | 42 | 108 | 12.1 | 10.2 | 9.8 | 3.6 | 3.7 | 35 | direct |
| 14 | 138-32 243 St | A4 | 3 | 2026-03-10 | 14 | Series 6 | 41 | 80 | 12.2 | 10.2 | 10.4 | 5.1 | 2.9 | 20 | direct |
| 15 | 138-36 243 St | A5 | 1 | 2026-03-11 | 14 | Series 6 | 45 | 125 | 9.5 | 4.8 | 6.7 | -3.2 | 4.4 | 40 | 2-way |
| 16 | 138-37 243 St | A5 | 2 | 2026-03-11 | 14 | Series 6 | 46 | 140 | 9.4 | 4.9 | 8.4 | 1.7 | 1.7 | 35 | direct |
| 17 | 138-40 243 St | A5 | 3 | 2026-03-11 | 14 | Series 6 | 45 | 92 | 9.4 | 4.8 | 7.5 | -0.9 | 3.2 | 35 | direct |
| 18 | 138-41 243 St | A5 | 4 | 2026-03-11 | 14 | Series 6 | 46 | 107 | 9.3 | 4.9 | 3.4 | -15.2 | 3.8 | 40 | direct |
| 19 | 138-44 243 St | A6 | 1 | 2026-03-11 | 14 | Series 6 | 47 | 113 | 6.8 | -1 | 4.3 | -8.3 | 4 | 45 | direct |
| 20 | 138-45 243 St | A6 | 2 | 2026-03-11 | 14 | Series 6 | 48 | 69 | 6.7 | -1 | 5.1 | -5.3 | 2.4 | 25 | direct |
| 21 | 138-48 243 St | A6 | 3 | 2026-03-11 | 14 | Series 6 | 47 | 81 | 6.8 | -1.1 | 5 | -6 | 2.8 | 35 | direct |
| 22 | 138-49 243 St | A6 | 4 | 2026-03-11 | 14 | Series 59 | 48 | 133 | 6.7 | -0.9 | 3 | -11.6 | 7.2 | 20 | direct |
| 23 | 138-52 243 St | A7 | 1 | 2026-03-11 | 8 | Series 6 | 49 | 83 | 10 | -0.9 | 8 | -6.1 | 3 | 40 | direct |
| 24 | 138-53 243 St | A7 | 2 | 2026-03-11 | 8 | Series 6 | 50 | 43 | 10 | -0.9 | 9 | -3.7 | 1.5 | 25 | direct |
| 25 | 138-56 243 St | A7 | 3 | 2026-03-11 | 8 | Series 6 | 49 | 55 | 9.9 | -0.8 | 8.6 | -4.6 | 2 | 60 | direct |
| 26 | 243-06 139 Ave | B1 | 1 | 2026-03-11 | 23 | Series 6 | 50 | 60 | 8.3 | 13.9 | 5.3 | 5.4 | 4.8 | 45 | 2-way |
| 27 | 243-07 139 Ave | B1 | 2 | 2026-03-11 | 23 | Series 6 | 51 | 155 | 8.2 | 13.9 | 4.8 | 4.1 | 5.5 | 32 | direct |
| 28 | 243-10 139 Ave | B1 | 3 | 2026-03-11 | 23 | Series 6 | 50 | 139 | 8.2 | 13.9 | 5.3 | 5.1 | 4.9 | 15 | 2-way |
| 29 | 243-11 139 Ave | B1 | 4 | 2026-03-11 | 23 | Series 6 | 51 | 146 | 8.2 | 13.9 | 5.2 | 4.6 | 5.2 | 20 | direct |
| 30 | 243-30 139 Ave | B2 | 1 | 2026-03-11 | 17 | Series 6 | 51 | 99 | 12.8 | 15.9 | 10.7 | 9.5 | 3.5 | 40 | direct |
| 31 | 243-31 139 Ave | B2 | 2 | 2026-03-11 | 17 | Series 6 | 52 | 122 | 12.9 | 16 | 10.1 | 8 | 4.4 | 20 | 2-way |
| 32 | 243-34 139 Ave | B2 | 3 | 2026-03-11 | 17 | Series 6 | 51 | 103 | 12.7 | 15.9 | 10.6 | 9.3 | 3.7 | 30 | 2-way |
| 33 | 243-35 139 Ave | B2 | 4 | 2026-03-11 | 17 | Series 6 | 52 | 141 | 12.7 | 16 | 9.7 | 6.8 | 5 | 25 | 2-way |
| 34 | 244-06 139 Ave | B3 | 1 | 2026-03-12 | 17 | Series 6 | 54 | 126 | 10.5 | 10.8 | 7.9 | 2.5 | 4.5 | 30 | 3-way |
| 35 | 244-07 139 Ave | B3 | 2 | 2026-03-12 | 17 | Series 6 | 55 | 62 | 10.5 | 10.6 | 9.1 | 6.7 | 2.3 | 30 | direct |
| 36 | 244-10 139 Ave | B3 | 3 | 2026-03-12 | 17 | Series 6 | 54 | 144 | 10.7 | 10.6 | 7.5 | 1.5 | 5.1 | 15 | direct |
| 37 | 244-11 139 Ave | B3 | 4 | 2026-03-12 | 17 | Series 6 | 55 | 102 | 10.5 | 10.7 | 8.3 | 4.4 | 3.6 | 60 | 3-way |
| 38 | 244-30 139 Ave | B4 | 1 | 2026-03-12 | 17 | Series 6 | 56 | 96 | 8.6 | 6.1 | 6.6 | -0.1 | 3.4 | 20 | 2-way |
| 39 | 244-31 139 Ave | B4 | 2 | 2026-03-12 | 17 | Series 6 | 57 | 126 | 8.5 | 6 | 6 | -2.1 | 4.5 | 25 | 2-way |
| 40 | 244-34 139 Ave | B4 | 3 | 2026-03-12 | 17 | Series 6 | 56 | 190 | 8.7 | 6 | 1.9 | -13.8 | 11.2 | 30 | direct |
| 41 | 244-35 139 Ave | B4 | 4 | 2026-03-12 | 17 | Series 6 | 57 | 46 | 8.6 | 5.9 | 7.6 | 2.9 | 1.7 | 27 | 4-way |
| 42 | 245-06 139 Ave | B5 | 1 | 2026-03-12 | 11 | Series 6 | 58 | 53 | 12.5 | 7 | 7.4 | 2.5 | 91.9 | 40 | 2-way |
| 43 | 245-07 139 Ave | B5 | 2 | 2026-03-12 | 11 | Series 6 | 59 | 79 | 12.6 | 6.8 | 10.6 | 1.9 | 2.9 | 35 | 2-way |
| 44 | 245-10 139 Ave | B5 | 3 | 2026-03-12 | 11 | Series 6 | 58 | 41 | 12.5 | 6.9 | 11.5 | 4.2 | 1.5 | 20 | 2-way |
| 45 | 245-11 139 Ave | B5 | 4 | 2026-03-12 | 11 | Series 6 | 59 | 85 | 12.4 | 6.9 | 10.7 | 1.3 | 3.1 | 60 | 3-way |
| 46 | 245-30 139 Ave | B6 | 1 | 2026-03-12 | 8 | Series 6 | 60 | 66 | 11.2 | 2.6 | 9.7 | -1.7 | 2.4 | 30 | direct |
| 47 | 245-31 139 Ave | B6 | 2 | 2026-03-12 | 8 | Series 6 | 61 | 66 | 11.4 | 2.6 | 9.9 | -1.9 | 2.4 | 20 | 2-way |
| 48 | 245-34 139 Ave | B6 | 3 | 2026-03-12 | 8 | Series 6 | 60 | 57 | 11.3 | 2.6 | 10.1 | -1 | 2 | 35 | 3-way |
|   | Not active (no row): 138-33 243 St (A4 port 4) and 245-35 139 Ave (B6 port 4), both closed 2024 and capped. A1 port 4 and A7 port 4 are not in the survey. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Readings: tap port with drop off; GB in ahead of anything in line; loop from tap end with the ground block shorted. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Tap calc**

| Tap calc |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| What each tap port sees now, what plate is really up there, and what it will see on the mid-split line-up. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tap | Leg | Plate on record | Plate by readings | New plate | Tap port 111 now | Tap port 999 now | Level into tap 111, record plate | Level into tap 111, plate by readings | Level into tap 999, plate by readings | Falls down the leg? record plate | Falls down the leg? plate by readings | Through change 111 | Through change 999 | Upstream shift 111 | Upstream shift 999 |
| A1 | A | 20 | 20 | 20 | 11.5667 | 18.0667 | 31.5667 | 31.5667 | 38.0667 | first tap | first tap | 0 | 0 | 0 | 0 |
| A2 | A | 20 | 20 | 20 | 9.95 | 13.55 | 29.95 | 29.95 | 33.55 | yes | yes | 0 | 0 | 0 | 0 |
| A3 | A | 20 | 17 | 17 | 11.275 | 12.425 | 31.275 | 28.275 | 29.425 | NO | yes | 0 | 0 | 0 | 0 |
| A4 | A | 14 | 14 | 20 | 12.1 | 10.2667 | 26.1 | 26.1 | 24.2667 | yes | yes | -0.8 | -1 | 0 | 0 |
| A5 | A | 14 | 14 | 14 | 9.4 | 4.85 | 23.4 | 23.4 | 18.85 | yes | yes | 0 | 0 | -0.8 | -1 |
| A6 | A | 14 | 14 | 11 | 6.75 | -1 | 20.75 | 20.75 | 13 | yes | yes | 1.7 | 1.8 | -0.8 | -1 |
| A7 | A | 8 | 8 | 8 | 9.9667 | -0.8667 | 17.9667 | 17.9667 | 7.1333 | yes | yes | 0 | 0 | 0.9 | 0.8 |
| B1 | B | 23 | 23 | 23 | 8.225 | 13.9 | 31.225 | 31.225 | 36.9 | first tap | first tap | 0 | 0 | 0 | 0 |
| B2 | B | 17 | 17 | 23 | 12.775 | 15.95 | 29.775 | 29.775 | 32.95 | yes | yes | -0.4 | -0.7 | 0 | 0 |
| B3 | B | 17 | 17 | 17 | 10.55 | 10.675 | 27.55 | 27.55 | 27.675 | yes | yes | 0 | 0 | -0.4 | -0.7 |
| B4 | B | 17 | 17 | 17 | 8.6 | 6 | 25.6 | 25.6 | 23 | yes | yes | 0 | 0 | -0.4 | -0.7 |
| B5 | B | 11 | 11 | 14 | 12.5 | 6.9 | 23.5 | 23.5 | 17.9 | yes | yes | -1.7 | -1.8 | -0.4 | -0.7 |
| B6 | B | 8 | 8 | 8 | 11.3 | 2.6 | 19.3 | 19.3 | 10.6 | yes | yes | 0 | 0 | -2.1 | -2.5 |
| How the plate is read: tap port level plus plate value is the level coming into the tap. That has to drop at every tap going away from LE-07. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| With the recorded 20 dB plate at A3, 111 MHz would go UP from A2 (30.0) to A3 (31.3). It cannot. With 14 dB it would come in below A4. Only 17 dB fits, at both frequencies. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Return loss: the path from LE-07 to each tap port is split into a flat part and a cable part from the 111 and 999 MHz losses, then worked at 17 and 85 MHz. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Changing a plate also changes what it passes to the taps below it. Columns M to P carry that down the leg. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Drop calc**

| Drop calc |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Yellow cells can be overridden. Everything else follows from Inputs, Survey and Tap calc. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Row | Address | Tap | Drop action | Cable after | Length used, ft | Loop ohms after, at ref | Loss 111 after | Loss 999 after | Inside 111 | Inside 999 | Splitter 17 | Splitter 85 | Splitter 111 | Splitter 999 | Total loss 17, no part |
| 1 | 138-04 243 St | A1 | Keep | Series 6 | 72 | 2.7001 | 1.5528 | 4.7619 | 0.8844 | 2.5982 | 0 | 0 | 0 | 0 | 24.6263 |
| 2 | 138-05 243 St | A1 | Keep | Series 6 | 145 | 5.3876 | 3.1024 | 9.4105 | 1.1055 | 3.2477 | 3.5 | 3.5 | 3.5 | 4 | 28.8192 |
| 3 | 138-08 243 St | A1 | Keep | Series 6 | 61 | 2.2681 | 1.4493 | 3.9337 | 0.9949 | 2.923 | 0 | 0 | 0 | 0 | 24.629 |
| 4 | 138-12 243 St | A2 | Keep | Series 6 | 111 | 4.085 | 2.4793 | 7.1281 | 0.5527 | 1.6239 | 5.5 | 5.5 | 5.5 | 6.5 | 31.0932 |
| 5 | 138-13 243 St | A2 | Keep | Series 6 | 48 | 1.716 | 0.9288 | 3.096 | 0.7517 | 2.2085 | 5.5 | 5.5 | 5.5 | 6.5 | 30.5643 |
| 6 | 138-16 243 St | A2 | Keep | Series 6 | 44 | 1.72 | 1.1364 | 2.8926 | 0.7738 | 2.2734 | 5.5 | 5.5 | 5.5 | 6.5 | 30.6542 |
| 7 | 138-17 243 St | A2 | Keep | Series 6 | 135 | 4.9334 | 2.9928 | 8.7719 | 1.1055 | 3.2477 | 5.5 | 5.5 | 5.5 | 6.5 | 31.5105 |
| 8 | 138-20 243 St | A3 | Keep | Series 6 | 49 | 1.819 | 1.134 | 2.9897 | 1.3265 | 3.8973 | 0 | 0 | 0 | 0 | 23.299 |
| 9 | 138-21 243 St | A3 | Keep | Series 6 | 91 | 3.3092 | 1.9567 | 5.8702 | 0.6633 | 1.9486 | 3.5 | 3.5 | 3.5 | 4 | 26.8614 |
| 10 | 138-24 243 St | A3 | Keep | Series 6 | 48 | 1.819 | 1.0309 | 3.0928 | 0.3316 | 0.9743 | 5.5 | 5.5 | 5.5 | 6.5 | 28.3693 |
| 11 | 138-25 243 St | A3 | Keep | Series 6 | 70 | 2.6687 | 1.4418 | 4.6344 | 1.1055 | 3.2477 | 3.5 | 3.5 | 3.5 | 4 | 26.8329 |
| 12 | 138-28 243 St | A4 | Remake | Series 6 | 141 | 5.2121 | 3.1174 | 9.1586 | 0.8844 | 2.5982 | 3.5 | 3.5 | 3.5 | 4 | 31.6692 |
| 13 | 138-29 243 St | A4 | Keep | Series 6 | 108 | 3.9223 | 2.3614 | 6.7762 | 0.7738 | 2.2734 | 0 | 0 | 0 | 0 | 27.8301 |
| 14 | 138-32 243 St | A4 | Keep | Series 6 | 80 | 3.0814 | 1.8499 | 5.2415 | 0.4422 | 1.2991 | 0 | 0 | 0 | 0 | 27.5002 |
| 15 | 138-36 243 St | A5 | Keep | Series 6 | 125 | 4.6323 | 2.8659 | 8.1883 | 0.8844 | 2.5982 | 3.5 | 3.5 | 3.5 | 4 | 26.7049 |
| 16 | 138-37 243 St | A5 | Keep | Series 6 | 48 | 1.7856 | 1.0225 | 3.272 | 0.7738 | 2.2734 | 0 | 0 | 0 | 0 | 22.4402 |
| 17 | 138-40 243 St | A5 | Keep | Series 6 | 92 | 3.3689 | 1.9447 | 5.8342 | 0.7738 | 2.2734 | 0 | 0 | 0 | 0 | 22.8011 |
| 18 | 138-41 243 St | A5 | Replace | Series 6 | 107 | 3.9553 | 2.3657 | 6.9502 | 0.8844 | 2.5982 | 0 | 0 | 0 | 0 | 23.0091 |
| 19 | 138-44 243 St | A6 | Keep | Series 6 | 113 | 4.1919 | 2.5536 | 7.4566 | 0.9949 | 2.923 | 0 | 0 | 0 | 0 | 21.8021 |
| 20 | 138-45 243 St | A6 | Keep | Series 6 | 69 | 2.5094 | 1.6327 | 4.3878 | 0.5527 | 1.6239 | 0 | 0 | 0 | 0 | 21.2686 |
| 21 | 138-48 243 St | A6 | Keep | Series 6 | 81 | 2.9343 | 1.8386 | 5.0051 | 0.7738 | 2.2734 | 0 | 0 | 0 | 0 | 21.4358 |
| 22 | 138-49 243 St | A6 | Keep | Series 59 | 133 | 7.5282 | 3.7755 | 10.9184 | 0.4422 | 1.2991 | 0 | 0 | 0 | 0 | 22.064 |
| 23 | 138-52 243 St | A7 | Keep | Series 6 | 83 | 3.1296 | 2.0387 | 5.3007 | 0.8844 | 2.5982 | 0 | 0 | 0 | 0 | 22.0719 |
| 24 | 138-53 243 St | A7 | Keep | Series 6 | 43 | 1.5613 | 1.0183 | 2.8513 | 0.5527 | 1.6239 | 0 | 0 | 0 | 0 | 21.5428 |
| 25 | 138-56 243 St | A7 | Keep | Series 6 | 55 | 2.0864 | 1.3252 | 3.8736 | 1.3265 | 3.8973 | 0 | 0 | 0 | 0 | 21.9657 |
| 26 | 243-06 139 Ave | B1 | Keep | Series 6 | 135 | 4.996 | 3.055 | 8.6558 | 0.9949 | 2.923 | 3.5 | 3.5 | 3.5 | 4 | 31.848 |
| 27 | 243-07 139 Ave | B1 | Keep | Series 6 | 155 | 5.7117 | 3.4588 | 9.9695 | 0.7075 | 2.0786 | 0 | 0 | 0 | 0 | 28.3936 |
| 28 | 243-10 139 Ave | B1 | Keep | Series 6 | 139 | 5.1001 | 2.9532 | 8.9613 | 0.3316 | 0.9743 | 3.5 | 3.5 | 3.5 | 4 | 31.5486 |
| 29 | 243-11 139 Ave | B1 | Keep | Series 6 | 146 | 5.4001 | 3.0519 | 9.4608 | 0.4422 | 1.2991 | 0 | 0 | 0 | 0 | 28.1305 |
| 30 | 243-30 139 Ave | B2 | Keep | Series 6 | 99 | 3.6347 | 2.1363 | 6.5107 | 0.8844 | 2.5982 | 0 | 0 | 0 | 0 | 28.6344 |
| 31 | 243-31 139 Ave | B2 | Keep | Series 6 | 122 | 4.559 | 2.8455 | 8.1301 | 0.4422 | 1.2991 | 3.5 | 3.5 | 3.5 | 4 | 32.2389 |
| 32 | 243-34 139 Ave | B2 | Keep | Series 6 | 103 | 3.8424 | 2.1363 | 6.7141 | 0.6633 | 1.9486 | 3.5 | 3.5 | 3.5 | 4 | 32.0479 |
| 33 | 243-35 139 Ave | B2 | Keep | Series 6 | 141 | 5.1807 | 3.0488 | 9.3496 | 0.5527 | 1.6239 | 3.5 | 3.5 | 3.5 | 4 | 32.3617 |
| 34 | 244-06 139 Ave | B3 | Keep | Series 6 | 126 | 4.6417 | 2.6369 | 8.4178 | 0.6633 | 1.9486 | 5.5 | 5.5 | 5.5 | 6.5 | 29.2319 |
| 35 | 244-07 139 Ave | B3 | Keep | Series 6 | 62 | 2.3671 | 1.4184 | 3.9514 | 0.6633 | 1.9486 | 0 | 0 | 0 | 0 | 23.2551 |
| 36 | 244-10 139 Ave | B3 | Keep | Series 6 | 144 | 5.2606 | 3.2454 | 9.2292 | 0.3316 | 0.9743 | 0 | 0 | 0 | 0 | 23.8403 |
| 37 | 244-11 139 Ave | B3 | Keep | Series 6 | 102 | 3.705 | 2.229 | 6.383 | 1.3265 | 3.8973 | 5.5 | 5.5 | 5.5 | 6.5 | 29.3318 |
| 38 | 244-30 139 Ave | B4 | Keep | Series 6 | 96 | 3.4913 | 2.0243 | 6.2753 | 0.4422 | 1.2991 | 3.5 | 3.5 | 3.5 | 4 | 28.0264 |
| 39 | 244-31 139 Ave | B4 | Keep | Series 6 | 126 | 4.6106 | 2.5278 | 8.1901 | 0.5527 | 1.6239 | 3.5 | 3.5 | 3.5 | 4 | 28.2667 |
| 40 | 244-34 139 Ave | B4 | Replace | Series 11 | 311 | 4.665 | 4.2918 | 13.5285 | 0.6633 | 1.9486 | 0 | 0 | 0 | 0 | 25.5003 |
| 41 | 244-35 139 Ave | B4 | Keep | Series 6 | 46 | 1.7418 | 1.0111 | 3.0334 | 0.5969 | 1.7538 | 7 | 7 | 7 | 8 | 31.1904 |
| 42 | 245-06 139 Ave | B5 | Remake | Series 6 | 53 | 1.9592 | 1.1718 | 3.4426 | 0.8844 | 2.5982 | 3.5 | 3.5 | 3.5 | 4 | 26.0528 |
| 43 | 245-07 139 Ave | B5 | Keep | Series 6 | 79 | 2.958 | 2.0182 | 4.9445 | 0.7738 | 2.2734 | 3.5 | 3.5 | 3.5 | 4 | 26.3408 |
| 44 | 245-10 139 Ave | B5 | Keep | Series 6 | 41 | 1.5334 | 1.0101 | 2.7273 | 0.4422 | 1.2991 | 3.5 | 3.5 | 3.5 | 4 | 25.8165 |
| 45 | 245-11 139 Ave | B5 | Keep | Series 6 | 85 | 3.162 | 1.7154 | 5.6509 | 1.3265 | 3.8973 | 5.5 | 5.5 | 5.5 | 6.5 | 28.4386 |
| 46 | 245-30 139 Ave | B6 | Keep | Series 6 | 66 | 2.4426 | 1.5121 | 4.3347 | 0.6633 | 1.9486 | 0 | 0 | 0 | 0 | 18.1865 |
| 47 | 245-31 139 Ave | B6 | Keep | Series 6 | 66 | 2.4372 | 1.5106 | 4.5317 | 0.4422 | 1.2991 | 3.5 | 3.5 | 3.5 | 4 | 21.5994 |
| 48 | 245-34 139 Ave | B6 | Keep | Series 6 | 57 | 2.0355 | 1.2097 | 3.629 | 0.7738 | 2.2734 | 5.5 | 5.5 | 5.5 | 6.5 | 23.6114 |
|   | "If nothing is done" = mid-split line-up with today's plates, drops and pads. House amp gain is left out, since the 42 MHz amps must come off anyway. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Overrides now in use: FP-6 in place of FP-3 at 138-21, 138-41 and 244-10, because Hollis has only six FP-3. At 138-36 the old FP-3 comes off: left on, the house would sit right on the lower limit. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Part picker**

| Part picker |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 = this choice puts the gateway inside all four limits. The first 1 reading left to right is taken, unless a pad already up there passes. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Row | Address | Choices that pass | none | FP-3 | FP-6 | FP-9 | FP-12 | CS-6 | CS-10 | EQ-6 | EQ-10 | RA-6/85 | RA-9/85 | FP-3 + CS-6 | FP-6 + CS-6 |
| 1 | 138-04 243 St | 5 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| 2 | 138-05 243 St | 9 | 1 | 1 | 1 | 0 | 0 | 1 | 1 | 1 | 0 | 1 | 0 | 1 | 0 |
| 3 | 138-08 243 St | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 4 | 138-12 243 St | 4 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5 | 138-13 243 St | 5 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 0 |
| 6 | 138-16 243 St | 5 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 0 |
| 7 | 138-17 243 St | 3 | 1 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 8 | 138-20 243 St | 7 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| 9 | 138-21 243 St | 8 | 0 | 1 | 1 | 0 | 0 | 1 | 1 | 1 | 0 | 1 | 0 | 1 | 1 |
| 10 | 138-24 243 St | 9 | 1 | 1 | 1 | 0 | 0 | 1 | 1 | 1 | 0 | 1 | 0 | 1 | 0 |
| 11 | 138-25 243 St | 8 | 0 | 1 | 1 | 0 | 0 | 1 | 1 | 1 | 0 | 1 | 0 | 1 | 1 |
| 12 | 138-28 243 St | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 13 | 138-29 243 St | 6 | 1 | 1 | 1 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 0 | 0 | 0 |
| 14 | 138-32 243 St | 7 | 1 | 1 | 1 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 0 | 1 | 0 |
| 15 | 138-36 243 St | 4 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 |
| 16 | 138-37 243 St | 8 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 1 | 1 |
| 17 | 138-40 243 St | 8 | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 1 | 0 |
| 18 | 138-41 243 St | 7 | 0 | 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 |
| 19 | 138-44 243 St | 5 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 |
| 20 | 138-45 243 St | 5 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 |
| 21 | 138-48 243 St | 6 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 |
| 22 | 138-49 243 St | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| 23 | 138-52 243 St | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| 24 | 138-53 243 St | 5 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 |
| 25 | 138-56 243 St | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| 26 | 243-06 139 Ave | 4 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 27 | 243-07 139 Ave | 9 | 1 | 1 | 1 | 0 | 0 | 1 | 1 | 1 | 0 | 1 | 0 | 1 | 0 |
| 28 | 243-10 139 Ave | 4 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 29 | 243-11 139 Ave | 6 | 0 | 1 | 1 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 0 |
| 30 | 243-30 139 Ave | 8 | 1 | 1 | 1 | 0 | 0 | 1 | 1 | 1 | 0 | 1 | 0 | 1 | 0 |
| 31 | 243-31 139 Ave | 2 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 32 | 243-34 139 Ave | 3 | 1 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 33 | 243-35 139 Ave | 2 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 34 | 244-06 139 Ave | 3 | 1 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 35 | 244-07 139 Ave | 7 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| 36 | 244-10 139 Ave | 11 | 0 | 1 | 1 | 1 | 0 | 0 | 1 | 1 | 1 | 0 | 0 | 1 | 1 |
| 37 | 244-11 139 Ave | 3 | 1 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 38 | 244-30 139 Ave | 6 | 1 | 1 | 1 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 0 | 0 | 0 |
| 39 | 244-31 139 Ave | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 40 | 244-34 139 Ave | 4 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 |
| 41 | 244-35 139 Ave | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 42 | 245-06 139 Ave | 6 | 1 | 1 | 1 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 0 | 0 | 0 |
| 43 | 245-07 139 Ave | 4 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 |
| 44 | 245-10 139 Ave | 6 | 1 | 1 | 1 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 0 | 0 | 0 |
| 45 | 245-11 139 Ave | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 46 | 245-30 139 Ave | 4 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 47 | 245-31 139 Ave | 6 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 |
| 48 | 245-34 139 Ave | 4 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |

… (more columns in the original file)

## QN447\_LE07\_memo\_to\_Boroughline\_DRAFT.docx

[Open the file](output/QN447_LE07_memo_to_Boroughline_DRAFT.docx) · Word document, 39 KB

**DRAFT, HOLD. Plates, parts and levels below have not been checked against OSP-214 Rev F or BB-AM-09. Check them, correct the figures, then delete this line and send.**

Memo

**To:** Tammy Wang, Plant Engineering, Boroughline Broadband  
**From:** Christine Tesfaye, Lead Line Technician, Corlears Line & Cable Services, Inc.  
**Date:** July 20, 2026  
**Subject:** QN-447, LE-07: drops and tap plates for the July 29 mid-split cutover

LE-07 feeds 48 active drops. The repairs, the two new drops and the record corrections below are settled. They come straight from our March readings. **The four plate changes and the pads are working picks.** They are worked to stand-in limits: +/-7 dBmV at the gateway forward and 35 to 50 dBmV transmit per 6.4 MHz. On those limits, 24 houses would be out on forward level if we did nothing. With this work, none are.

#### What we are doing

[TABLE]

The five houses with 42 MHz parts will have no return above 42 MHz from cutover until a crew reaches them that morning.

#### Plates, and why these four

| **Tap** | **Now** | **New** | **Why**                                                                                                 |
|---------|---------|---------|---------------------------------------------------------------------------------------------------------|
| **A4**  | 14      | 20      | Runs hot at 111 MHz, and its gateways would transmit too low. Also passes about 1 dB more down the leg. |
| **A6**  | 14      | 11      | Lifts 138-49 243 St, a 133 ft Series 59 drop we cannot replace before August 20.                        |
| **B2**  | 17      | 23      | All four houses run hot on the 17. On the 23 none needs a pad.                                          |
| **B5**  | 11      | 14      | Three of four houses run hot on the 11. On the 14 none needs a pad, and B6 gains about 2 dB.            |

We have four changes and one night, so the other hot spots, A1 above all, are trimmed with pads at the house. I ran these picks against ten sets of limits. They brought in every house on six. They are weaker on tighter limits: with a 48 dBmV transmit ceiling 138-28 243 St drops out, and with a forward floor of -5 five houses do. A4 is the pick I would look at again first.

#### What may not comply

On the stand-in limits every house comes in, but that is not yet a statement against OSP-214. Sixteen houses sit within 1 dB of a limit. The two to watch:

| **House**         | **Where it lands**                                                                                                                                  | **If it misses**                                                                                                |
|-------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------|
| **138-49 243 St** | -5.2 dBmV at 999 MHz with the A6 change and a 6 dB equalizer. Without the A6 change it is at -8.2 before any part, 1.2 dB under the stand-in floor. | New Series 6 drop on the next bucket day, August 20. The same applies if your spec does not let Series 59 stay. |
| **138-28 243 St** | -6.5 dBmV at 999 MHz, 0.5 dB inside the stand-in floor, once the connectors are re-made.                                                            | Leave A4 on its 14 plate. If the loop is still high after new connectors, new drop August 20.                   |

#### Corrections to your records

| **Where**          | **Record says**  | **Should say**                       | **How we know**                                                                                             |
|--------------------|------------------|--------------------------------------|-------------------------------------------------------------------------------------------------------------|
| **Tap A3**         | 20 dB plate      | 17 dB plate                          | With a 20, the 111 MHz level would rise from A2 to A3. Only a 17 fits. We will read the face plate July 29. |
| **138-37 243 St**  | 140 ft           | about 48 ft                          | Loop ohms and loss agree.                                                                                   |
| **243-06 139 Ave** | 60 ft            | about 135 ft                         | Loop ohms and loss agree. The drop runs along the house to the rear porch.                                  |
| **244-34 139 Ave** | 190 ft, Series 6 | about 311 ft; Series 11 from July 23 | Loop ohms and loss agree. It goes down the alley to the rear. We will send the wheeled length.              |
| **138-41 243 St**  | 107 ft, Series 6 | Same, replaced July 23               | Length is right. The cable was bad.                                                                         |

"Record says" is what our survey sheet copied from your plant record. Please also show the filters and amps listed above as removed after July 29. The workbook with the drop schedule and live calculations goes with this memo.
