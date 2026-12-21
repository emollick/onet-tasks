# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## EG4\_gyro\_swap\_workbook.xlsx

[Open the file](output/EG4_gyro_swap_workbook.xlsx) · Excel workbook, 9.2 MB

**Sheet: Read me**

- EG4 steering module gyros: swap list and the numbers behind it
- Goes with the report "Why NV-310 gyros are quitting". Data to November 8-9, 2026.
- Names growers' dealers and counties. The report is written to be forwarded to Norvane; this workbook is not.
- WHERE TO LOOK
- Summary: how many and when, by recipe and by action.
- Swap list: 93 modules in order, with the spare to send to each.
- No spare: the next 64, and what to do about them.
- Modules: every one of the 5,931 modules still out there, with its own failure date and chances.
- Spares: the 97 on the shelf, checked for leaks.
- Alarm rule: what to push to the server, with a calculator.
- Failures, Bench evidence, Back-test: where the getter limits come from and how the method did on last year.
- Parameters: every constant. Telemetry: every read, corrected.
- HOW ONE MODULE'S NUMBER IS MADE (follow EG4-26837 along its row on Modules)
- 1. Telemetry turns each count into AGC millivolts at 25 C. It uses the DAC full scale for the firmware on that read (2,400 or 2,550 mV) and takes out temperature.
- 2. The first row for each module is Norvane's final test Q, turned into the same millivolts. That anchors the line, and it is what makes modules with only one read usable.
- 3. Modules columns AM to AQ add up the weighted sums and column U is the slope of the straight line through the reads. Reads after a gyro has left its line, and E41 reads, are marked 0 in "In fit" and left out.
- 4. Leak rate (W) = slope less the 5.9 mV a year that every tight gyro shows from methane.
- 5. Chance it leaks (Y) compares that leak rate with what leaking and tight gyros look like. Nearly every module comes out close to 0 % or 100 %.
- 6. Estimated failure date (AD) = bond date + getter limit / leak rate. The limit is 984 mV for BR-12 and 379 mV for BR-14. The clock starts at bond, not install, because the leak does.
- 7. If the last read was still on its line, the module has already survived that far, so the limit used is nudged up (AB, AC). If it has left its line, the limit is read off the climb itself (Z).
- 8. The chances (AF to AJ) spread that date by the part-to-part variation in the limit and the error in the slope.
- 9. Fleet totals are the sums of those chances.
- WHAT IS TYPED AND WHAT IS LIVE
- Blue cells are inputs. Module facts, reads, swap order, spare pairing and the "What to do" labels are typed. The rest is formulas. Columns AM to AQ on Modules are workings.
- WHAT TO WATCH FOR
- "Connected = N" modules rest on two points (final test and the dealer's read), so their dates can be out by months. Their date error is in column X.
- Counts were scaled over 4,095. Modules marked Removed in the register are left out, including 22 that were repaired or found good and sent back to dealers; none of those looks like a leaker.
- EG4-26123 and EG4-26444 were restocked as "could not repeat". Both gyros are nearly dead. They are counted as failures here.

**Sheet: Summary**

| The numbers |   |   |   |   |
|---|---|---|---|---|
| Live counts from the Modules sheet. Expected number = sum of the chances over all modules still out there, if nobody does anything. |   |   |   |   |
| Modules that will quit | BR-12 | BR-14 | Total | Likely range |
| Probably down already, not yet returned (11/09/26) | 1.9379 | 6.7989 | 8.7369 | 5 to 12 |
| Now to April 1, 2027 (includes the row above) | 15.1536 | 25.8283 | 40.9818 | 34 to 48 |
| Now to Thanksgiving 2027 (includes the rows above) | 40.685 | 64.6085 | 105.293 | 95 to 115 |
| Now to Thanksgiving 2028 | 90.7511 | 139.299 | 230.05 | 215 to 245 |
| Within 8 years of install | 200.853 | 312.47 | 513.323 | 490 to 530 |
| Already quit (E41) and taken off | 43 | 27 | 70 |   |
| Modules ever fielded | 2954 | 3097 | 6051 |   |
| 8-year failures as a share of all fielded | 0.0826 | 0.1096 | 0.0964 |   |
| Range: 2-sigma counting spread plus 2 % error in the getter limits. The 8-year figure also assumes slow leakers fill the getter at the same limit as the fast ones seen so far. |   |   |   |   |
| What to do | Modules | Quit by Thanksgiving 2027 if left | Quit by Thanksgiving 2028 if left | Quit within 8 years if left |
| 1 Swap now, sound spare | 84 | 82.7956 | 83.9973 | 84 |
| 2 Swap now, stopgap spare | 9 | 6.9267 | 8.8945 | 8.9988 |
| 3 No shelf spare: rebuilt module by 04/01/27, else alarm | 64 | 15.3999 | 63.7212 | 64 |
| 4 Leaking: swap winter 2027-28 | 113 | 0.1689 | 71.7808 | 112.981 |
| 5 Leaking: swap before its failure date | 242 | 0 | 1.6185 | 234.834 |
| 6 Leaking slowly: likely to reach 8 years, keep reading | 131 | 0.0024 | 0.0354 | 7.9009 |
| 7 Not leaking: leave alone | 5288 | 0 | 0.002 | 0.6085 |
| Total | 5931 | 105.293 | 230.05 | 513.323 |
| Where the leakers sit on the wafer (modules still out) | Modules | Leaking | Share |   |
| 0 to 20 mm from centre | 425 | 11 | 0.0259 |   |
| 20 to 40 mm from centre | 1488 | 45 | 0.0302 |   |
| 40 to 50 mm from centre | 1147 | 35 | 0.0305 |   |
| 50 to 58 mm from centre | 1118 | 36 | 0.0322 |   |
| 58 to 63 mm from centre | 649 | 189 | 0.2912 |   |
| 63 to 75 mm from centre | 1104 | 327 | 0.2962 |   |
| Leakers by recipe (modules still out) | Modules | Leaking | Share | Median leak rate on Parameters (mV/yr) |
| BR-12 | 2890 | 304 | 0.1052 | 161 |
| BR-14 | 3041 | 339 | 0.1115 | 103 |
| Norvane's three suspect lots (modules still out) | Modules | Quit by Thanksgiving 2027 | On the swap list |   |
| G2305 | 114 | 0.7703 | 0 |   |
| G2310 | 131 | 0.2953 | 0 |   |
| G2329 | 133 | 2.9758 | 3 |   |
| Together | 378 | 4.0414 | 3 |   |
| Swaps by dealer (ranks 1 to 93) | Modules |   |   |   |
| Big Indian Equipment | 19 |   |   |   |
| Chattahoochee Valley Eqpt | 5 |   |   |   |
| Flint Ag &amp; Turf | 11 |   |   |   |
| Hardaway Implement | 10 |   |   |   |
| Pennyroyal Tractor - Cordele | 6 |   |   |   |
| Pennyroyal Tractor - Vienna | 4 |   |   |   |
| Sowega Implement Co | 23 |   |   |   |
| Tift Farm Center | 15 |   |   |   |

**Sheet: Swap list**

| Swap list, in order |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Order = estimated failure date, earliest first. Ranks 1-84 get a sound spare for good. Ranks 85-93 (yellow) get a stopgap spare: a slow leaker that should carry 2027 but must come out again next winter. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Order | Module to pull | Dealer | County | Machine | Con-nected | Gyro SN | Recipe | Estimated failure date | Getter used up at 11/09/26 | Chance it quits by 11/25/27 if left | Spare to send | Spare type | Note |
| 1 | EG4-26288 | Hardaway Implement | Peach | Picker | N | N3024493 | BR-14 | 2026-05-08 20:13 | 1.2947 | 1 | EG4-27151 | Sound | Not connected. Probably already down: phone the grower |
| 2 | EG4-27598 | Chattahoochee Valley Eqpt | Early | Picker | N | N3027883 | BR-14 | 2026-08-13 23:42 | 1.1559 | 1 | EG4-27226 | Sound | Not connected. Probably already down: phone the grower |
| 3 | EG4-28627 | Sowega Implement Co | Mitchell | Tractor | Y | N3029414 | BR-14 | 2026-10-22 | 1.1069 | 1 | EG4-27292 | Sound | E41 in telemetry. Already down |
| 4 | EG4-30165 | Tift Farm Center | Turner | Tractor | Y | N3032704 | BR-14 | 2026-10-27 06:55 | 1.0963 | 1 | EG4-27299 | Sound | Past its estimated limit at last sync: may be down |
| 5 | EG4-25970 | Hardaway Implement | Peach | Combine | Y | N3023897 | BR-14 | 2026-10-27 18:45 | 0.9359 | 1 | EG4-27312 | Sound | AGC has left its line: days to weeks |
| 6 | EG4-24074 | Sowega Implement Co | Mitchell | Sprayer | Y | N3019551 | BR-12 | 2026-10-29 | 1.0555 | 1 | EG4-27342 | Sound | E41 in telemetry. Already down |
| 7 | EG4-25964 | Big Indian Equipment | Bleckley | Tractor | Y | N3023820 | BR-14 | 2026-11-03 | 1.0262 | 1 | EG4-27371 | Sound | E41 in telemetry. Already down |
| 8 | EG4-28042 | Big Indian Equipment | Bleckley | Combine | Y | N3027238 | BR-14 | 2026-11-06 04:07 | 0.9993 | 1 | EG4-27372 | Sound | AGC has left its line: days to weeks |
| 9 | EG4-26142 | Sowega Implement Co | Decatur | Tractor | Y | N3023762 | BR-14 | 2026-11-15 12:26 | 0.9968 | 1 | EG4-27440 | Sound | AGC has left its line: days to weeks |
| 10 | EG4-25874 | Hardaway Implement | Houston | Tractor | N | N3023174 | BR-12 | 2026-11-17 23:14 | 0.9897 | 1 | EG4-27468 | Sound | Not connected. Estimate rests on one read: check AGC before pulling |
| 11 | EG4-27808 | Big Indian Equipment | Bleckley | Picker | Y | N3027211 | BR-14 | 2026-11-21 23:44 | 0.9755 | 1 | EG4-27471 | Sound | AGC has left its line: days to weeks |
| 12 | EG4-25070 | Hardaway Implement | Peach | Picker | N | N3021033 | BR-12 | 2026-12-05 18:20 | 0.9732 | 1 | EG4-27554 | Sound | Not connected. Estimate rests on one read: check AGC before pulling |
| 13 | EG4-30640 | Tift Farm Center | Tift | Tractor | Y | N3033943 | BR-14 | 2026-12-10 20:18 | 0.9456 | 1 | EG4-27706 | Sound |   |
| 14 | EG4-28393 | Big Indian Equipment | Pulaski | Tractor | Y | N3029431 | BR-14 | 2026-12-17 23:47 | 0.8949 | 1 | EG4-27708 | Sound | AGC has left its line: days to weeks |
| 15 | EG4-29474 | Hardaway Implement | Peach | Tractor | Y | N3031910 | BR-14 | 2026-12-25 07:17 | 0.907 | 1 | EG4-27778 | Sound |   |
| 16 | EG4-27150 | Flint Ag &amp; Turf | Macon | Picker | Y | N3026636 | BR-14 | 2026-12-29 21:08 | 0.9499 | 1 | EG4-27864 | Sound |   |
| 17 | EG4-29395 | Big Indian Equipment | Pulaski | Sprayer | Y | N3031421 | BR-14 | 2026-12-30 19:03 | 0.9096 | 1 | EG4-28116 | Sound |   |
| 18 | EG4-28527 | Big Indian Equipment | Bleckley | Combine | Y | N3029304 | BR-14 | 2026-12-31 19:22 | 0.9204 | 1 | EG4-28121 | Sound |   |
| 19 | EG4-24835 | Tift Farm Center | Tift | Combine | Y | N3021074 | BR-12 | 2027-01-05 18:10 | 0.9865 | 1 | EG4-28126 | Sound |   |
| 20 | EG4-24073 | Big Indian Equipment | Laurens | Picker | Y | N3019842 | BR-12 | 2027-01-12 09:23 | 0.9515 | 1 | EG4-28145 | Sound |   |
| 21 | EG4-21871 | Hardaway Implement | Houston | Sprayer | N | N3014622 | BR-12 | 2027-01-16 22:46 | 0.9482 | 0.9995 | EG4-28194 | Sound | Not connected. Estimate rests on one read: check AGC before pulling |
| 22 | EG4-25050 | Sowega Implement Co | Worth | Tractor | Y | N3021992 | BR-12 | 2027-01-19 03:30 | 0.9536 | 1 | EG4-28319 | Sound |   |
| 23 | EG4-31627 | Flint Ag &amp; Turf | Sumter | Sprayer | Y | N3035764 | BR-14 | 2027-01-21 20:58 | 0.7801 | 1 | EG4-28342 | Sound |   |
| 24 | EG4-28715 | Tift Farm Center | Turner | Picker | Y | N3029312 | BR-14 | 2027-01-25 07:29 | 0.9064 | 1 | EG4-28414 | Sound |   |
| 25 | EG4-24767 | Big Indian Equipment | Laurens | Sprayer | Y | N3021795 | BR-12 | 2027-01-26 20:34 | 0.9614 | 1 | EG4-28436 | Sound |   |
| 26 | EG4-23994 | Sowega Implement Co | Colquitt | Picker | Y | N3018936 | BR-12 | 2027-01-31 23:56 | 0.9717 | 1 | EG4-28480 | Sound |   |
| 27 | EG4-24484 | Hardaway Implement | Houston | Combine | Y | N3021080 | BR-12 | 2027-02-04 21:13 | 0.9224 | 1 | EG4-28493 | Sound |   |
| 28 | EG4-20216 | Chattahoochee Valley Eqpt | Seminole | Picker | Y | N3010528 | BR-12 | 2027-02-18 03:08 | 0.9741 | 1 | EG4-28609 | Sound |   |
| 29 | EG4-23032 | Sowega Implement Co | Colquitt | Picker | Y | N3017201 | BR-12 | 2027-02-26 20:57 | 0.928 | 1 | EG4-28787 | Sound |   |
| 30 | EG4-29050 | Tift Farm Center | Tift | Tractor | Y | N3029486 | BR-14 | 2027-03-04 12:41 | 0.8303 | 1 | EG4-28799 | Sound |   |
| 31 | EG4-30143 | Sowega Implement Co | Decatur | Sprayer | Y | N3033391 | BR-14 | 2027-03-05 01:58 | 0.7742 | 1 | EG4-28947 | Sound |   |
| 32 | EG4-31658 | Pennyroyal Tractor - Cordele | Crisp | Picker | Y | N3035760 | BR-14 | 2027-03-12 10:28 | 0.6797 | 1 | EG4-28956 | Sound |   |
| 33 | EG4-21949 | Tift Farm Center | Turner | Sprayer | Y | N3014287 | BR-12 | 2027-03-12 18:13 | 0.9168 | 1 | EG4-28957 | Sound |   |
| 34 | EG4-29700 | Sowega Implement Co | Mitchell | Combine | Y | N3031265 | BR-14 | 2027-03-12 23:50 | 0.7947 | 1 | EG4-28963 | Sound |   |
| 35 | EG4-30190 | Flint Ag &amp; Turf | Macon | Tractor | N | N3033063 | BR-14 | 2027-03-15 22:42 | 0.7582 | 1 | EG4-29114 | Sound | Not connected. Estimate rests on one read: check AGC before pulling |
| 36 | EG4-27456 | Big Indian Equipment | Pulaski | Tractor | Y | N3027546 | BR-14 | 2027-03-20 04:12 | 0.8411 | 1 | EG4-29128 | Sound |   |
| 37 | EG4-29868 | Tift Farm Center | Turner | Tractor | Y | N3031883 | BR-14 | 2027-03-23 14:20 | 0.7702 | 1 | EG4-29204 | Sound |   |
| 38 | EG4-26385 | Big Indian Equipment | Pulaski | Tractor | Y | N3024061 | BR-14 | 2027-03-31 22:05 | 0.8587 | 1 | EG4-29429 | Sound |   |
| 39 | EG4-21801 | Tift Farm Center | Turner | Tractor | Y | N3014883 | BR-12 | 2027-04-08 00:05 | 0.8956 | 0.9998 | EG4-29460 | Sound |   |
| 40 | EG4-20226 | Pennyroyal Tractor - Cordele | Crisp | Picker | Y | N3010443 | BR-12 | 2027-04-11 21:10 | 0.9122 | 0.9994 | EG4-29458 | Sound |   |
| 41 | EG4-26837 | Flint Ag &amp; Turf | Sumter | Tractor | Y | N3025227 | BR-14 | 2027-04-12 11:41 | 0.8357 | 1 | EG4-29477 | Sound |   |
| 42 | EG4-29887 | Hardaway Implement | Peach | Combine | Y | N3032432 | BR-14 | 2027-04-13 20:42 | 0.7308 | 1 | EG4-29492 | Sound |   |
| 43 | EG4-27482 | Sowega Implement Co | Decatur | Tractor | Y | N3026607 | BR-14 | 2027-04-20 12:08 | 0.8112 | 1 | EG4-29558 | Sound |   |
| 44 | EG4-23117 | Pennyroyal Tractor - Cordele | Crisp | Tractor | Y | N3016525 | BR-12 | 2027-04-20 17:31 | 0.8843 | 0.9999 | EG4-29560 | Sound |   |
| 45 | EG4-25647 | Pennyroyal Tractor - Cordele | Crisp | Combine | Y | N3022753 | BR-12 | 2027-04-21 17:45 | 0.8445 | 1 | EG4-29680 | Sound |   |
| 46 | EG4-26938 | Sowega Implement Co | Mitchell | Tractor | Y | N3025490 | BR-14 | 2027-04-24 09:17 | 0.8196 | 1 | EG4-29740 | Sound |   |
| 47 | EG4-22366 | Sowega Implement Co | Decatur | Tractor | Y | N3016044 | BR-12 | 2027-04-24 19:19 | 0.8809 | 0.9997 | EG4-29829 | Sound |   |
| 48 | EG4-28626 | Tift Farm Center | Tift | Tractor | Y | N3029828 | BR-14 | 2027-05-01 19:18 | 0.7648 | 1 | EG4-29847 | Sound |   |
| 49 | EG4-25030 | Big Indian Equipment | Bleckley | Combine | Y | N3021339 | BR-12 | 2027-05-05 07:00 | 0.847 | 1 | EG4-29889 | Sound |   |
| 50 | EG4-30663 | Pennyroyal Tractor - Cordele | Crisp | Sprayer | Y | N3035021 | BR-14 | 2027-05-08 00:07 | 0.6371 | 1 | EG4-30069 | Sound |   |
| 51 | EG4-28599 | Big Indian Equipment | Pulaski | Combine | Y | N3028988 | BR-14 | 2027-05-10 06:01 | 0.7652 | 1 | EG4-30082 | Sound |   |
| 52 | EG4-27266 | Flint Ag &amp; Turf | Macon | Tractor | N | N3025602 | BR-14 | 2027-05-11 05:05 | 0.8043 | 0.9957 | EG4-30188 | Sound | Not connected. Estimate rests on one read: check AGC before pulling |
| 53 | EG4-29365 | Sowega Implement Co | Decatur | Tractor | Y | N3030427 | BR-14 | 2027-05-12 02:39 | 0.7447 | 1 | EG4-30250 | Sound |   |
| 54 | EG4-30269 | Tift Farm Center | Turner | Tractor | Y | N3033933 | BR-14 | 2027-05-17 05:09 | 0.6616 | 1 | EG4-30270 | Sound |   |
| 55 | EG4-21534 | Flint Ag &amp; Turf | Macon | Tractor | Y | N3013582 | BR-12 | 2027-05-24 23:38 | 0.8742 | 0.9969 | EG4-30369 | Sound |   |
| 56 | EG4-24550 | Pennyroyal Tractor - Cordele | Crisp | Picker | Y | N3019798 | BR-12 | 2027-05-25 00:01 | 0.8395 | 0.9995 | EG4-30480 | Sound |   |
| 57 | EG4-22516 | Sowega Implement Co | Mitchell | Combine | Y | N3015150 | BR-12 | 2027-05-29 15:41 | 0.8603 | 0.9968 | EG4-30573 | Sound |   |

… (36 more rows in the original file)

**Sheet: No spare**

| No shelf spare for these 64 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every other module with at least a 2 % chance of quitting by Thanksgiving 2027. First claim on rebuilt modules with soak-tested gyros, in this order. If none arrive by April 1: alarm on, grower warned, first in line at Thanksgiving 2027. |   |   |   |   |   |   |   |   |   |   |   |   |
| Order | Module | Dealer | County | Machine | Con-nected | Gyro SN | Recipe | Estimated failure date | Getter used up at 11/09/26 | Chance it quits by 11/25/27 | Chance it quits by 11/23/28 | Note |
| 94 | EG4-32062 | Big Indian Equipment | Laurens | Tractor | Y | N3038419 | BR-14 | 2027-10-31 13:22 | 0.3003 | 0.74 | 1 |   |
| 95 | EG4-25144 | Hardaway Implement | Peach | Tractor | Y | N3022272 | BR-12 | 2027-10-31 06:07 | 0.7195 | 0.6641 | 1 |   |
| 96 | EG4-24517 | Flint Ag &amp; Turf | Sumter | Tractor | Y | N3020178 | BR-12 | 2027-10-31 02:06 | 0.7424 | 0.6525 | 1 |   |
| 97 | EG4-28447 | Hardaway Implement | Houston | Picker | Y | N3029901 | BR-14 | 2027-11-06 21:08 | 0.6089 | 0.6281 | 1 |   |
| 98 | EG4-20660 | Pennyroyal Tractor - Cordele | Crisp | Combine | Y | N3011286 | BR-12 | 2027-11-07 14:04 | 0.7973 | 0.584 | 1 |   |
| 99 | EG4-26430 | Big Indian Equipment | Pulaski | Tractor | N | N3024607 | BR-14 | 2027-11-01 16:32 | 0.6934 | 0.5666 | 0.9877 | Not connected: the alarm cannot see it. Dealer takes one AGC read this winter |
| 100 | EG4-30740 | Big Indian Equipment | Pulaski | Picker | Y | N3033439 | BR-14 | 2027-11-18 05:43 | 0.4972 | 0.5575 | 1 |   |
| 101 | EG4-29940 | Chattahoochee Valley Eqpt | Early | Picker | Y | N3032477 | BR-14 | 2027-11-18 06:28 | 0.5306 | 0.5544 | 1 |   |
| 102 | EG4-25638 | Sowega Implement Co | Worth | Tractor | Y | N3023027 | BR-12 | 2027-11-17 04:36 | 0.7043 | 0.5535 | 1 |   |
| 103 | EG4-23227 | Big Indian Equipment | Laurens | Tractor | Y | N3016856 | BR-12 | 2027-11-16 09:39 | 0.756 | 0.5488 | 1 |   |
| 104 | EG4-30001 | Flint Ag &amp; Turf | Macon | Tractor | Y | N3032136 | BR-14 | 2027-11-26 16:10 | 0.541 | 0.487 | 1 |   |
| 105 | EG4-23538 | Flint Ag &amp; Turf | Sumter | Tractor | Y | N3017656 | BR-12 | 2027-11-30 10:54 | 0.7452 | 0.4688 | 1 |   |
| 106 | EG4-26171 | Sowega Implement Co | Decatur | Sprayer | Y | N3024901 | BR-14 | 2027-12-09 21:49 | 0.6714 | 0.417 | 1 |   |
| 107 | EG4-28277 | Chattahoochee Valley Eqpt | Seminole | Sprayer | Y | N3028195 | BR-14 | 2027-12-08 20:51 | 0.6203 | 0.412 | 1 |   |
| 108 | EG4-21218 | Sowega Implement Co | Mitchell | Picker | Y | N3012163 | BR-12 | 2027-12-15 17:44 | 0.7739 | 0.3999 | 1 |   |
| 109 | EG4-27128 | Flint Ag &amp; Turf | Macon | Sprayer | Y | N3025999 | BR-14 | 2027-12-12 14:59 | 0.6539 | 0.3984 | 1 |   |
| 110 | EG4-21103 | Hardaway Implement | Peach | Sprayer | Y | N3012317 | BR-12 | 2027-12-23 23:46 | 0.7703 | 0.362 | 1 |   |
| 111 | EG4-28992 | Big Indian Equipment | Bleckley | Tractor | Y | N3030666 | BR-14 | 2027-12-15 22:49 | 0.5597 | 0.3517 | 1 |   |
| 112 | EG4-25243 | Big Indian Equipment | Laurens | Combine | N | N3021927 | BR-12 | 2027-12-24 12:00 | 0.6967 | 0.3458 | 1 | Not connected: the alarm cannot see it. Dealer takes one AGC read this winter |
| 113 | EG4-26597 | Sowega Implement Co | Worth | Tractor | Y | N3025103 | BR-14 | 2027-12-24 05:26 | 0.6568 | 0.3402 | 1 |   |
| 114 | EG4-22771 | Flint Ag &amp; Turf | Macon | Tractor | Y | N3016682 | BR-12 | 2027-12-25 19:19 | 0.737 | 0.3343 | 1 |   |
| 115 | EG4-24345 | Big Indian Equipment | Bleckley | Combine | Y | N3019400 | BR-12 | 2027-12-28 23:05 | 0.7171 | 0.3073 | 1 |   |
| 116 | EG4-22499 | Sowega Implement Co | Worth | Tractor | Y | N3015445 | BR-12 | 2028-01-02 22:55 | 0.7464 | 0.3045 | 1 |   |
| 117 | EG4-21206 | Pennyroyal Tractor - Vienna | Dooly | Picker | Y | N3013671 | BR-12 | 2028-01-18 18:31 | 0.7518 | 0.2487 | 0.9999 |   |
| 118 | EG4-31223 | Tift Farm Center | Turner | Sprayer | Y | N3035516 | BR-14 | 2027-12-27 00:34 | 0.4125 | 0.2476 | 1 |   |
| 119 | EG4-29034 | Big Indian Equipment | Laurens | Combine | Y | N3030899 | BR-14 | 2028-01-04 19:49 | 0.5478 | 0.2324 | 1 |   |
| 120 | EG4-24706 | Hardaway Implement | Houston | Tractor | Y | N3020352 | BR-12 | 2028-01-12 17:43 | 0.6998 | 0.2295 | 1 |   |
| 121 | EG4-21240 | Tift Farm Center | Turner | Tractor | Y | N3012803 | BR-12 | 2028-01-26 05:43 | 0.752 | 0.2244 | 0.9999 |   |
| 122 | EG4-21580 | Tift Farm Center | Turner | Tractor | Y | N3013917 | BR-12 | 2028-01-24 23:36 | 0.745 | 0.222 | 0.9999 |   |
| 123 | EG4-24141 | Chattahoochee Valley Eqpt | Seminole | Combine | Y | N3019788 | BR-12 | 2028-01-15 15:06 | 0.7034 | 0.2205 | 1 |   |
| 124 | EG4-23859 | Big Indian Equipment | Bleckley | Combine | Y | N3018709 | BR-12 | 2028-01-20 04:02 | 0.7111 | 0.2096 | 1 |   |
| 125 | EG4-26029 | Hardaway Implement | Houston | Tractor | Y | N3023442 | BR-12 | 2028-01-21 15:53 | 0.6635 | 0.1682 | 1 |   |
| 126 | EG4-24044 | Pennyroyal Tractor - Cordele | Crisp | Tractor | Y | N3019879 | BR-12 | 2028-01-29 02:06 | 0.697 | 0.1679 | 1 |   |
| 127 | EG4-21508 | Sowega Implement Co | Mitchell | Tractor | Y | N3014126 | BR-12 | 2028-02-14 00:26 | 0.7364 | 0.1573 | 0.9998 |   |
| 128 | EG4-27758 | Hardaway Implement | Peach | Picker | Y | N3027618 | BR-14 | 2028-02-01 11:04 | 0.5992 | 0.1544 | 1 |   |
| 129 | EG4-21768 | Chattahoochee Valley Eqpt | Seminole | Tractor | Y | N3013743 | BR-12 | 2028-02-19 18:39 | 0.7383 | 0.1456 | 0.9996 |   |
| 130 | EG4-28569 | Big Indian Equipment | Bleckley | Tractor | Y | N3030118 | BR-14 | 2028-01-27 02:51 | 0.5473 | 0.1397 | 1 |   |
| 131 | EG4-32143 | Tift Farm Center | Tift | Tractor | Y | N3038344 | BR-14 | 2028-02-13 05:20 | 0.2491 | 0.1198 | 0.9968 |   |
| 132 | EG4-26697 | Tift Farm Center | Turner | Tractor | Y | N3025589 | BR-14 | 2028-02-18 04:11 | 0.6176 | 0.1189 | 0.9999 |   |
| 133 | EG4-28168 | Chattahoochee Valley Eqpt | Early | Sprayer | Y | N3028928 | BR-14 | 2028-02-09 19:09 | 0.5647 | 0.1104 | 1 |   |
| 134 | EG4-24151 | Chattahoochee Valley Eqpt | Early | Tractor | Y | N3019620 | BR-12 | 2028-02-17 20:55 | 0.6877 | 0.1077 | 1 |   |
| 135 | EG4-25092 | Sowega Implement Co | Decatur | Sprayer | Y | N3021426 | BR-12 | 2028-02-15 16:01 | 0.677 | 0.1052 | 1 |   |
| 136 | EG4-23494 | Big Indian Equipment | Laurens | Tractor | Y | N3018164 | BR-12 | 2028-03-03 11:49 | 0.6966 | 0.0858 | 0.9999 |   |
| 137 | EG4-25925 | Pennyroyal Tractor - Cordele | Crisp | Combine | Y | N3024074 | BR-14 | 2028-03-11 21:50 | 0.6318 | 0.085 | 0.9993 |   |
| 138 | EG4-28125 | Sowega Implement Co | Worth | Tractor | Y | N3029361 | BR-14 | 2028-02-22 09:28 | 0.5581 | 0.0788 | 1 |   |
| 139 | EG4-28044 | Flint Ag &amp; Turf | Sumter | Sprayer | N | N3028610 | BR-14 | 2028-06-28 20:41 | 0.5087 | 0.0763 | 0.7734 | Not connected: the alarm cannot see it. Dealer takes one AGC read this winter |
| 140 | EG4-29952 | Pennyroyal Tractor - Cordele | Crisp | Combine | Y | N3032929 | BR-14 | 2028-02-06 21:41 | 0.4666 | 0.0754 | 1 |   |
| 141 | EG4-21380 | Hardaway Implement | Houston | Tractor | Y | N3013031 | BR-12 | 2028-03-28 22:37 | 0.7265 | 0.0709 | 0.9975 |   |
| 142 | EG4-30358 | Big Indian Equipment | Laurens | Combine | Y | N3033924 | BR-14 | 2028-02-14 23:08 | 0.4442 | 0.0579 | 1 |   |
| 143 | EG4-28337 | Hardaway Implement | Houston | Combine | Y | N3029368 | BR-14 | 2028-03-06 19:12 | 0.5511 | 0.055 | 1 |   |
| 144 | EG4-25498 | Big Indian Equipment | Bleckley | Picker | Y | N3022184 | BR-12 | 2028-03-07 06:56 | 0.6537 | 0.054 | 1 |   |
| 145 | EG4-27447 | Big Indian Equipment | Bleckley | Combine | Y | N3027433 | BR-14 | 2028-03-16 12:29 | 0.5766 | 0.0519 | 0.9998 |   |
| 146 | EG4-26136 | Chattahoochee Valley Eqpt | Seminole | Tractor | Y | N3023719 | BR-12 | 2028-03-05 16:06 | 0.6418 | 0.0504 | 1 |   |
| 147 | EG4-29111 | Big Indian Equipment | Pulaski | Tractor | Y | N3031709 | BR-14 | 2028-03-02 17:07 | 0.5001 | 0.0439 | 1 |   |
| 148 | EG4-26574 | Flint Ag &amp; Turf | Sumter | Combine | Y | N3025089 | BR-14 | 2028-04-07 11:31 | 0.6036 | 0.0404 | 0.9984 |   |
| 149 | EG4-27729 | Big Indian Equipment | Pulaski | Sprayer | Y | N3027479 | BR-14 | 2028-03-28 14:10 | 0.5707 | 0.0382 | 0.9996 |   |
| 150 | EG4-25287 | Tift Farm Center | Turner | Tractor | Y | N3021483 | BR-12 | 2028-03-24 20:31 | 0.6527 | 0.0344 | 0.9999 |   |

… (8 more rows in the original file)

**Sheet: Modules**

| Every module still out there (5,931) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per Active module in the 11/09/2026 register. Everything from column M rightwards is a live formula on the Telemetry and Parameters sheets. Filter on "What to do". |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Module SN | Gyro SN | Dealer | County | Machine | Con-nected | Install date | Lot | Recipe | Bond date | die x | die y | Radius on wafer (mm) | Final test AGC (mV) | Telemetry first row | Telemetry rows |
| EG4-20111 | N3010822 | Pennyroyal Tractor - Cordele | Crisp | Picker | N | 2023-01-21 | G2245 | BR-12 | 2022-11-08 | 11 | -8 | 40.8044 | 473.604 | 2 | 2 |
| EG4-20114 | N3010909 | Tift Farm Center | Tift | Tractor | Y | 2023-01-22 | G2245 | BR-12 | 2022-11-08 | -13 | -18 | 66.6108 | 499.068 | 4 | 20 |
| EG4-20117 | N3010563 | Sowega Implement Co | Worth | Picker | Y | 2023-01-22 | G2245 | BR-12 | 2022-11-08 | -11 | 1 | 33.1361 | 498.14 | 47 | 21 |
| EG4-20120 | N3010474 | Tift Farm Center | Tift | Tractor | Y | 2023-02-01 | G2245 | BR-12 | 2022-11-08 | -1 | 3 | 9.4868 | 470.161 | 68 | 23 |
| EG4-20123 | N3010510 | Hardaway Implement | Peach | Sprayer | Y | 2023-01-24 | G2245 | BR-12 | 2022-11-08 | -8 | 17 | 56.3649 | 488.79 | 91 | 20 |
| EG4-20124 | N3010708 | Tift Farm Center | Turner | Sprayer | N | 2023-02-02 | G2245 | BR-12 | 2022-11-08 | -12 | -6 | 40.2492 | 520.978 | 111 | 2 |
| EG4-20126 | N3010817 | Hardaway Implement | Houston | Tractor | Y | 2023-01-28 | G2245 | BR-12 | 2022-11-08 | 2 | 11 | 33.541 | 451.046 | 113 | 23 |
| EG4-20129 | N3010770 | Chattahoochee Valley Eqpt | Seminole | Sprayer | Y | 2023-02-01 | G2245 | BR-12 | 2022-11-08 | -17 | -14 | 66.0681 | 435.439 | 136 | 20 |
| EG4-20132 | N3010482 | Hardaway Implement | Houston | Sprayer | Y | 2023-02-08 | G2245 | BR-12 | 2022-11-08 | -1 | 8 | 24.1868 | 510.343 | 156 | 19 |
| EG4-20133 | N3010557 | Big Indian Equipment | Pulaski | Combine | Y | 2023-02-07 | G2245 | BR-12 | 2022-11-08 | 8 | -11 | 40.8044 | 503.761 | 175 | 22 |
| EG4-20135 | N3010534 | Big Indian Equipment | Pulaski | Combine | Y | 2023-02-10 | G2245 | BR-12 | 2022-11-08 | 4 | -9 | 29.5466 | 523.597 | 197 | 22 |
| EG4-20137 | N3010458 | Hardaway Implement | Houston | Combine | Y | 2023-02-09 | G2245 | BR-12 | 2022-11-08 | -11 | 3 | 34.2053 | 500.668 | 219 | 19 |
| EG4-20138 | N3010523 | Tift Farm Center | Tift | Combine | Y | 2023-02-09 | G2245 | BR-12 | 2022-11-08 | -13 | -19 | 69.0652 | 510.621 | 238 | 20 |
| EG4-20141 | N3010571 | Flint Ag &amp; Turf | Macon | Combine | Y | 2023-02-17 | G2245 | BR-12 | 2022-11-08 | -9 | 9 | 38.1838 | 468.985 | 258 | 21 |
| EG4-20144 | N3010944 | Pennyroyal Tractor - Cordele | Crisp | Tractor | Y | 2023-02-05 | G2245 | BR-12 | 2022-11-08 | 1 | 4 | 12.3693 | 511.736 | 279 | 20 |
| EG4-20146 | N3010483 | Chattahoochee Valley Eqpt | Early | Tractor | Y | 2023-02-13 | G2245 | BR-12 | 2022-11-08 | -7 | -19 | 60.7454 | 449.533 | 299 | 21 |
| EG4-20148 | N3010885 | Big Indian Equipment | Pulaski | Combine | Y | 2023-02-17 | G2245 | BR-12 | 2022-11-08 | -14 | 3 | 42.9535 | 514.686 | 320 | 20 |
| EG4-20150 | N3010626 | Flint Ag &amp; Turf | Macon | Picker | Y | 2023-02-23 | G2245 | BR-12 | 2022-11-08 | -1 | 23 | 69.0652 | 511.038 | 340 | 20 |
| EG4-20151 | N3010827 | Tift Farm Center | Tift | Tractor | Y | 2023-02-17 | G2245 | BR-12 | 2022-11-08 | -10 | -9 | 40.3609 | 510.343 | 360 | 21 |
| EG4-20154 | N3010545 | Sowega Implement Co | Decatur | Picker | Y | 2023-02-25 | G2245 | BR-12 | 2022-11-08 | -5 | 9 | 30.8869 | 452.134 | 381 | 20 |
| EG4-20155 | N3010777 | Sowega Implement Co | Decatur | Combine | Y | 2023-02-28 | G2245 | BR-12 | 2022-11-08 | -15 | -13 | 59.5483 | 491.868 | 401 | 20 |
| EG4-20156 | N3010704 | Sowega Implement Co | Decatur | Sprayer | N | 2023-02-21 | G2245 | BR-12 | 2022-11-08 | 14 | 0 | 42 | 483.497 | 421 | 2 |
| EG4-20157 | N3010794 | Sowega Implement Co | Colquitt | Combine | Y | 2023-02-22 | G2245 | BR-12 | 2022-11-08 | 10 | 3 | 31.3209 | 482.998 | 423 | 21 |
| EG4-20160 | N3010606 | Chattahoochee Valley Eqpt | Seminole | Tractor | Y | 2023-02-19 | G2245 | BR-12 | 2022-11-08 | 12 | 18 | 64.8999 | 506.346 | 444 | 24 |
| EG4-20163 | N3010941 | Flint Ag &amp; Turf | Sumter | Sprayer | Y | 2023-03-07 | G2245 | BR-12 | 2022-11-08 | -13 | -1 | 39.1152 | 502.816 | 468 | 21 |
| EG4-20165 | N3010646 | Tift Farm Center | Tift | Picker | Y | 2023-02-23 | G2245 | BR-12 | 2022-11-08 | -1 | 9 | 27.1662 | 472.411 | 489 | 21 |
| EG4-20167 | N3010765 | Big Indian Equipment | Pulaski | Tractor | N | 2023-03-03 | G2245 | BR-12 | 2022-11-08 | -7 | 7 | 29.6985 | 479.05 | 510 | 2 |
| EG4-20169 | N3010587 | Sowega Implement Co | Mitchell | Picker | Y | 2023-03-06 | G2245 | BR-12 | 2022-11-08 | -1 | -9 | 27.1662 | 479.662 | 512 | 24 |
| EG4-20170 | N3010753 | Tift Farm Center | Turner | Sprayer | Y | 2023-03-12 | G2245 | BR-12 | 2022-11-08 | 19 | -7 | 60.7454 | 467.931 | 536 | 20 |
| EG4-20172 | N3010773 | Big Indian Equipment | Bleckley | Combine | Y | 2023-02-28 | G2245 | BR-12 | 2022-11-08 | -12 | -12 | 50.9117 | 505.255 | 556 | 20 |
| EG4-20173 | N3010451 | Chattahoochee Valley Eqpt | Seminole | Picker | Y | 2023-03-14 | G2245 | BR-12 | 2022-11-08 | -13 | -11 | 51.0882 | 463.306 | 576 | 21 |
| EG4-20174 | N3010666 | Flint Ag &amp; Turf | Macon | Tractor | Y | 2023-03-07 | G2245 | BR-12 | 2022-11-08 | 2 | -6 | 18.9737 | 488.663 | 597 | 22 |
| EG4-20177 | N3010800 | Sowega Implement Co | Decatur | Combine | Y | 2023-03-08 | G2245 | BR-12 | 2022-11-08 | 23 | 1 | 69.0652 | 428.474 | 619 | 21 |
| EG4-20178 | N3010652 | Flint Ag &amp; Turf | Sumter | Tractor | Y | 2023-03-20 | G2245 | BR-12 | 2022-11-08 | -8 | -1 | 24.1868 | 474.203 | 640 | 21 |
| EG4-20181 | N3010787 | Flint Ag &amp; Turf | Sumter | Tractor | Y | 2023-03-17 | G2245 | BR-12 | 2022-11-08 | 4 | 4 | 16.9706 | 428.964 | 661 | 18 |
| EG4-20184 | N3010701 | Tift Farm Center | Turner | Combine | Y | 2023-03-30 | G2245 | BR-12 | 2022-11-08 | 10 | -11 | 44.5982 | 502.008 | 698 | 20 |
| EG4-20188 | N3010574 | Flint Ag &amp; Turf | Sumter | Tractor | Y | 2023-03-29 | G2245 | BR-12 | 2022-11-08 | -23 | 2 | 69.2604 | 497.611 | 731 | 19 |
| EG4-20191 | N3011062 | Big Indian Equipment | Bleckley | Picker | Y | 2023-02-19 | G2249 | BR-12 | 2022-12-10 | -12 | 5 | 39 | 496.689 | 750 | 20 |
| EG4-20192 | N3010721 | Hardaway Implement | Houston | Tractor | Y | 2023-04-03 | G2245 | BR-12 | 2022-11-08 | 2 | -19 | 57.3149 | 491.224 | 770 | 20 |
| EG4-20195 | N3010654 | Hardaway Implement | Peach | Combine | Y | 2023-04-05 | G2245 | BR-12 | 2022-11-08 | 16 | 4 | 49.4773 | 493.941 | 790 | 19 |
| EG4-20197 | N3010430 | Big Indian Equipment | Pulaski | Tractor | Y | 2023-03-31 | G2245 | BR-12 | 2022-11-08 | 21 | -3 | 63.6396 | 511.596 | 809 | 21 |
| EG4-20198 | N3010493 | Hardaway Implement | Houston | Sprayer | Y | 2023-03-30 | G2245 | BR-12 | 2022-11-08 | -17 | 4 | 52.3927 | 497.348 | 830 | 19 |
| EG4-20199 | N3010548 | Big Indian Equipment | Pulaski | Sprayer | Y | 2023-04-11 | G2245 | BR-12 | 2022-11-08 | 17 | -12 | 62.426 | 493.551 | 849 | 22 |
| EG4-20200 | N3010818 | Sowega Implement Co | Colquitt | Picker | Y | 2023-04-11 | G2245 | BR-12 | 2022-11-08 | -12 | 12 | 50.9117 | 496.82 | 871 | 18 |
| EG4-20202 | N3011189 | Pennyroyal Tractor - Cordele | Crisp | Tractor | Y | 2023-02-27 | G2249 | BR-12 | 2022-12-10 | 3 | -4 | 15 | 499.467 | 889 | 21 |
| EG4-20204 | N3010837 | Sowega Implement Co | Worth | Picker | Y | 2023-04-08 | G2245 | BR-12 | 2022-11-08 | 14 | -8 | 48.3735 | 501.874 | 910 | 21 |
| EG4-20207 | N3010982 | Flint Ag &amp; Turf | Macon | Sprayer | Y | 2023-03-02 | G2249 | BR-12 | 2022-12-10 | 12 | 13 | 53.0754 | 536.788 | 931 | 20 |
| EG4-20211 | N3010735 | Sowega Implement Co | Decatur | Picker | Y | 2023-04-11 | G2245 | BR-12 | 2022-11-08 | 14 | 6 | 45.6946 | 479.295 | 970 | 20 |
| EG4-20213 | N3010789 | Hardaway Implement | Houston | Tractor | Y | 2023-04-08 | G2245 | BR-12 | 2022-11-08 | -7 | 17 | 55.1543 | 539.879 | 990 | 21 |
| EG4-20215 | N3010860 | Pennyroyal Tractor - Cordele | Crisp | Combine | Y | 2023-04-13 | G2245 | BR-12 | 2022-11-08 | -8 | 2 | 24.7386 | 447.708 | 1011 | 21 |
| EG4-20216 | N3010528 | Chattahoochee Valley Eqpt | Seminole | Picker | Y | 2023-04-20 | G2245 | BR-12 | 2022-11-08 | -1 | 17 | 51.0882 | 447.387 | 1032 | 21 |
| EG4-20217 | N3010975 | Big Indian Equipment | Pulaski | Picker | Y | 2023-03-01 | G2249 | BR-12 | 2022-12-10 | -5 | -17 | 53.1601 | 485.751 | 1053 | 20 |
| EG4-20218 | N3010598 | Big Indian Equipment | Bleckley | Combine | Y | 2023-04-07 | G2245 | BR-12 | 2022-11-08 | -11 | 10 | 44.5982 | 487.9 | 1073 | 22 |
| EG4-20220 | N3010780 | Pennyroyal Tractor - Vienna | Dooly | Tractor | Y | 2023-04-12 | G2245 | BR-12 | 2022-11-08 | 2 | 19 | 57.3149 | 490.838 | 1095 | 19 |
| EG4-20223 | N3011081 | Chattahoochee Valley Eqpt | Seminole | Combine | Y | 2023-03-07 | G2249 | BR-12 | 2022-12-10 | -14 | -12 | 55.3173 | 523.451 | 1114 | 20 |
| EG4-20224 | N3010808 | Big Indian Equipment | Bleckley | Combine | N | 2023-04-15 | G2245 | BR-12 | 2022-11-08 | -8 | -7 | 31.8904 | 522.139 | 1134 | 2 |
| EG4-20225 | N3011173 | Sowega Implement Co | Decatur | Sprayer | Y | 2023-03-02 | G2249 | BR-12 | 2022-12-10 | -6 | 2 | 18.9737 | 506.62 | 1136 | 22 |

… (5,874 more rows and more columns in the original file)

**Sheet: Spares**

| The 97 modules on the shelf |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The 10/28 bench check passed anything under 2,344 mV, which is the point where a gyro dies. The test that matters is how far AGC has moved since final test. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # | Module SN | Gyro SN | Source | Build date | Lot | Bond date | Radius on wafer (mm) | Final test date | Final test AGC (mV) | Meter at build (mV) | Temp (C) | Meter 10/28/26 (mV) | Temp (C) | Build AGC at 25 C (mV) | 10/28 AGC at 25 C (mV) |
| 1 | EG4-26123 | N3024082 | Refurb - NTF | 2024-10-09 | G2430 | 2024-07-23 | 59.5 | 2024-08-05 | 505.391 | 530 | 21.1 | 2185 | 22.9 | 533.957 | 2193.75 |
| 2 | EG4-26444 | N3024601 | Refurb - NTF | 2024-11-12 | G2434 | 2024-08-22 | 64.6 | 2024-09-08 | 455.65 | 489 | 21.4 | 2096 | 22.9 | 492.368 | 2104.4 |
| 3 | EG4-27151 | N3039343 | New build | 2025-01-31 | G2450 | 2024-12-13 | 61.6 | 2024-12-25 | 504.711 | 506 | 22.8 | 515 | 24.4 | 508.124 | 515.588 |
| 4 | EG4-27226 | N3040024 | New build | 2025-02-07 | G2450 | 2024-12-13 | 47.4 | 2025-01-02 | 469.102 | 472 | 24.2 | 481 | 21.1 | 472.719 | 484.591 |
| 5 | EG4-27292 | N3039915 | New build | 2025-02-13 | G2450 | 2024-12-13 | 42.1 | 2024-12-25 | 504.168 | 509 | 24 | 522 | 22.4 | 509.969 | 524.591 |
| 6 | EG4-27299 | N3039239 | New build | 2025-02-15 | G2450 | 2024-12-13 | 39.1 | 2025-01-03 | 521.993 | 514 | 21.5 | 523 | 21.7 | 517.441 | 526.3 |
| 7 | EG4-27312 | N3040931 | New build | 2025-02-16 | G2502 | 2025-01-06 | 37.1 | 2025-01-20 | 501.337 | 497 | 21.8 | 507 | 23.9 | 500.04 | 508.062 |
| 8 | EG4-27342 | N3040748 | New build | 2025-02-20 | G2502 | 2025-01-06 | 37.9 | 2025-01-19 | 482.005 | 480 | 24.1 | 490 | 22.6 | 480.822 | 492.245 |
| 9 | EG4-27371 | N3039469 | New build | 2025-02-23 | G2450 | 2024-12-13 | 54.1 | 2025-01-05 | 495.638 | 495 | 23.1 | 508 | 23.6 | 496.793 | 509.355 |
| 10 | EG4-27372 | N3040905 | New build | 2025-02-23 | G2502 | 2025-01-06 | 40.2 | 2025-01-23 | 465.607 | 470 | 21.9 | 477 | 21.8 | 472.785 | 479.918 |
| 11 | EG4-27440 | N3039847 | New build | 2025-03-01 | G2450 | 2024-12-13 | 57.1 | 2024-12-25 | 494.071 | 502 | 21.6 | 511 | 23.1 | 505.264 | 512.851 |
| 12 | EG4-27468 | N3039709 | New build | 2025-03-04 | G2450 | 2024-12-13 | 67.4 | 2024-12-31 | 502.951 | 495 | 22.1 | 503 | 22.7 | 497.743 | 505.208 |
| 13 | EG4-27471 | N3040683 | New build | 2025-03-05 | G2502 | 2025-01-06 | 67.1 | 2025-01-23 | 509.373 | 510 | 23.9 | 517 | 22 | 511.068 | 519.964 |
| 14 | EG4-27554 | N3040410 | New build | 2025-03-16 | G2502 | 2025-01-06 | 9 | 2025-01-31 | 567.666 | 561 | 21.5 | 572 | 23 | 564.756 | 574.182 |
| 15 | EG4-27575 | N3040814 | New build | 2025-03-19 | G2502 | 2025-01-06 | 64.6 | 2025-01-30 | 495.246 | 508 | 24 | 624 | 22.3 | 508.967 | 627.218 |
| 16 | EG4-27630 | N3041426 | New build | 2025-03-26 | G2505 | 2025-02-02 | 58.2 | 2025-02-25 | 493.032 | 504 | 22.6 | 670 | 24.4 | 506.309 | 670.765 |
| 17 | EG4-27706 | N3041394 | New build | 2025-04-01 | G2505 | 2025-02-02 | 57.3 | 2025-02-24 | 502.951 | 501 | 21.2 | 509 | 21.7 | 504.644 | 512.212 |
| 18 | EG4-27708 | N3041414 | New build | 2025-04-02 | G2505 | 2025-02-02 | 66.6 | 2025-02-17 | 550.176 | 545 | 24.3 | 555 | 22.1 | 545.726 | 558.075 |
| 19 | EG4-27778 | N3041271 | New build | 2025-04-10 | G2505 | 2025-02-02 | 48.1 | 2025-02-25 | 492.902 | 488 | 22.1 | 496 | 22.4 | 490.704 | 498.462 |
| 20 | EG4-27864 | N3041634 | New build | 2025-04-19 | G2505 | 2025-02-02 | 68 | 2025-02-15 | 516.102 | 517 | 21.3 | 528 | 21.8 | 520.66 | 531.23 |
| 21 | EG4-28116 | N3043351 | New build | 2025-05-14 | G2513 | 2025-03-25 | 37.1 | 2025-04-16 | 503.897 | 500 | 21.8 | 511 | 23.1 | 503.059 | 512.851 |
| 22 | EG4-28121 | N3042066 | New build | 2025-05-15 | G2509 | 2025-02-28 | 56.4 | 2025-03-16 | 512.015 | 509 | 23.4 | 512 | 21.6 | 510.552 | 515.329 |
| 23 | EG4-28126 | N3042138 | New build | 2025-05-16 | G2509 | 2025-02-28 | 63.3 | 2025-03-21 | 536.634 | 536 | 22.6 | 543 | 21.5 | 538.455 | 546.635 |
| 24 | EG4-28145 | N3043603 | New build | 2025-05-17 | G2513 | 2025-03-25 | 42.6 | 2025-04-14 | 530.41 | 528 | 22.9 | 535 | 21.1 | 530.115 | 538.994 |
| 25 | EG4-28194 | N3042604 | New build | 2025-05-22 | G2509 | 2025-02-28 | 65.9 | 2025-03-20 | 481.757 | 478 | 22 | 489 | 23.2 | 480.74 | 490.678 |
| 26 | EG4-28319 | N3041942 | New build | 2025-06-02 | G2509 | 2025-02-28 | 35.1 | 2025-03-22 | 518.529 | 511 | 21.1 | 521 | 21.4 | 514.815 | 524.588 |
| 27 | EG4-28342 | N3043587 | New build | 2025-06-06 | G2513 | 2025-03-25 | 48.8 | 2025-04-18 | 484.371 | 483 | 21.1 | 494 | 24.2 | 486.606 | 494.752 |
| 28 | EG4-28400 | N3043558 | New build | 2025-06-13 | G2513 | 2025-03-25 | 67.1 | 2025-04-10 | 512.435 | 542 | 23.7 | 717 | 24 | 543.342 | 718.365 |
| 29 | EG4-28414 | N3043866 | New build | 2025-06-14 | G2517 | 2025-04-23 | 15.3 | 2025-05-16 | 532.822 | 535 | 23.4 | 545 | 23.9 | 536.631 | 546.141 |
| 30 | EG4-28436 | N3044436 | New build | 2025-06-16 | G2517 | 2025-04-23 | 54.7 | 2025-05-05 | 474.443 | 479 | 24 | 481 | 21.2 | 479.912 | 484.498 |
| 31 | EG4-28454 | N3044482 | New build | 2025-06-17 | G2517 | 2025-04-23 | 62.6 | 2025-05-14 | 501.605 | 509 | 24.3 | 598 | 23.5 | 509.678 | 599.709 |
| 32 | EG4-28480 | N3043463 | New build | 2025-06-19 | G2513 | 2025-03-25 | 27.7 | 2025-04-15 | 452.899 | 454 | 24.4 | 463 | 23.6 | 454.518 | 464.235 |
| 33 | EG4-28493 | N3042984 | New build | 2025-06-21 | G2513 | 2025-03-25 | 61.6 | 2025-04-12 | 543.321 | 537 | 23.6 | 547 | 22.2 | 538.432 | 549.926 |
| 34 | EG4-28524 | N3044162 | New build | 2025-06-25 | G2517 | 2025-04-23 | 69.1 | 2025-05-09 | 508.682 | 519 | 23.2 | 614 | 23.2 | 520.781 | 616.107 |
| 35 | EG4-28609 | N3044218 | New build | 2025-07-05 | G2517 | 2025-04-23 | 45 | 2025-05-10 | 485.248 | 485 | 21.5 | 494 | 21.1 | 488.247 | 497.688 |
| 36 | EG4-28661 | N3044146 | New build | 2025-07-11 | G2517 | 2025-04-23 | 39.5 | 2025-05-09 | 523.597 | 535 | 22.6 | 614 | 23.7 | 537.451 | 615.52 |
| 37 | EG4-28704 | N3044961 | New build | 2025-07-17 | G2521 | 2025-05-21 | 41.7 | 2025-06-14 | 482.501 | 494 | 22.4 | 610 | 23.9 | 496.452 | 611.278 |
| 38 | EG4-28787 | N3044857 | New build | 2025-07-27 | G2521 | 2025-05-21 | 24.2 | 2025-06-15 | 500.801 | 500 | 22.4 | 503 | 21 | 502.482 | 506.852 |
| 39 | EG4-28799 | N3044747 | New build | 2025-07-28 | G2521 | 2025-05-21 | 66.3 | 2025-06-06 | 465.839 | 464 | 23 | 471 | 21.9 | 465.77 | 473.791 |
| 40 | EG4-28947 | N3044744 | New build | 2025-08-11 | G2521 | 2025-05-21 | 51.8 | 2025-06-14 | 487.646 | 483 | 22.8 | 494 | 22.4 | 485.027 | 496.452 |
| 41 | EG4-28956 | N3045033 | New build | 2025-08-12 | G2521 | 2025-05-21 | 21.2 | 2025-06-13 | 472.53 | 475 | 23.3 | 483 | 24.1 | 476.539 | 483.827 |
| 42 | EG4-28957 | N3044939 | New build | 2025-08-12 | G2521 | 2025-05-21 | 51.1 | 2025-06-07 | 489.94 | 494 | 23.1 | 501 | 23.5 | 495.79 | 502.432 |
| 43 | EG4-28963 | N3045332 | New build | 2025-08-13 | G2521 | 2025-05-21 | 33.5 | 2025-06-04 | 521.703 | 519 | 23.7 | 524 | 22.5 | 520.285 | 526.501 |
| 44 | EG4-29114 | N3046094 | New build | 2025-08-29 | G2525 | 2025-06-16 | 66 | 2025-07-05 | 466.882 | 470 | 21.4 | 475 | 24.2 | 473.237 | 475.723 |
| 45 | EG4-29128 | N3046827 | New build | 2025-08-30 | G2529 | 2025-07-17 | 27.7 | 2025-07-31 | 497.216 | 492 | 21.3 | 500 | 21.9 | 495.483 | 502.962 |
| 46 | EG4-29204 | N3046725 | New build | 2025-09-08 | G2529 | 2025-07-17 | 59.1 | 2025-08-11 | 464.914 | 465 | 21.6 | 478 | 24.4 | 468.023 | 478.546 |
| 47 | EG4-29429 | N3046403 | New build | 2025-10-01 | G2529 | 2025-07-17 | 32.4 | 2025-08-07 | 507.442 | 514 | 21.7 | 519 | 21.4 | 517.243 | 522.574 |
| 48 | EG4-29458 | N3046407 | New build | 2025-10-06 | G2529 | 2025-07-17 | 48.4 | 2025-08-09 | 469.925 | 471 | 22.2 | 478 | 23.1 | 473.519 | 479.732 |
| 49 | EG4-29460 | N3047190 | New build | 2025-10-05 | G2533 | 2025-08-15 | 41.7 | 2025-09-01 | 506.346 | 505 | 22.5 | 508 | 21.4 | 507.41 | 511.499 |
| 50 | EG4-29477 | N3046354 | New build | 2025-10-07 | G2529 | 2025-07-17 | 70.2 | 2025-08-03 | 505.8 | 502 | 21.5 | 509 | 22.1 | 505.361 | 511.82 |
| 51 | EG4-29492 | N3047120 | New build | 2025-10-09 | G2533 | 2025-08-15 | 62.4 | 2025-08-31 | 511.178 | 513 | 21.9 | 514 | 21.2 | 516.039 | 517.738 |
| 52 | EG4-29558 | N3047860 | New build | 2025-10-14 | G2533 | 2025-08-15 | 51 | 2025-09-06 | 523.451 | 520 | 22.7 | 528 | 24.1 | 522.282 | 528.904 |
| 53 | EG4-29560 | N3047316 | New build | 2025-10-14 | G2533 | 2025-08-15 | 17.5 | 2025-09-08 | 548.246 | 541 | 21.6 | 549 | 24.2 | 544.518 | 549.836 |
| 54 | EG4-29680 | N3048427 | New build | 2025-11-01 | G2537 | 2025-09-12 | 30.1 | 2025-10-01 | 538.948 | 538 | 22.9 | 541 | 21.9 | 540.155 | 544.205 |
| 55 | EG4-29740 | N3047303 | New build | 2025-11-07 | G2533 | 2025-08-15 | 57.3 | 2025-09-03 | 479.785 | 479 | 22.3 | 487 | 22.2 | 481.47 | 489.605 |
| 56 | EG4-29829 | N3048470 | New build | 2025-11-16 | G2537 | 2025-09-12 | 48.4 | 2025-10-01 | 521.703 | 525 | 21.9 | 535 | 22.6 | 528.111 | 537.451 |
| 57 | EG4-29847 | N3048890 | New build | 2025-11-18 | G2541 | 2025-10-07 | 64.8 | 2025-10-19 | 487.773 | 490 | 23 | 496 | 21.5 | 491.869 | 499.32 |

… (45 more rows and more columns in the original file)

**Sheet: Alarm rule**

| Server-side AGC rule |   |   |
|---|---|---|
|   | Rule | Detail |
| Step 1 | Correct every read | mV25 = count x (2400 on fw 2.8 / 3.0, 2550 on fw 3.1) / 4095 / (1 + 0.0019 x (die temp - 25)). A raw count drops about 6 % at the 3.1 update with no change in the gyro, so never alarm on counts. |
| Step 2 | Measure the rise | Rise = mV25 less the final test AGC for that gyro (18,750,000 / final test Q). Modules column N. |
| AMBER | Rise at or above 265 mV (BR-14) or 690 mV (BR-12) | 70 % of the getter is used. Switch the module to daily reads, tell the dealer, put it on the next swap list. |
| RED | Two daily reads in a row 30 mV or more above the module's own straight line | The getter is full and nitrogen is building up. Tell the grower now. Typically 6 to 9 weeks to loss of lock, 3 to 4 for the fastest leakers. |
| Check | Against history | All 68 connected modules that have quit crossed AMBER first, a median of 205 days ahead (shortest 36). None of the 5,335 gyros that are not leaking has ever risen more than 39 mV. RED: 45 of the 68 were caught in the climb even at today's random sync spacing, a median of 45 days before the module … |
| Not covered | 426 modules without telemetry | 50 of them look like leakers from the dealer's commissioning read. Have dealers take one AGC read on each this winter (Modules: Connected = N, Chance it leaks over 50 %). |
| Calculator: type over the blue cells |   |   |
| Module SN | EG4-26837 |   |
| AGC count | 1330 |   |
| Firmware (2.8, 3.0 or 3.1) | 3.1 |   |
| Die temp (C) | 24 |   |
| AGC at 25 C (mV) | 829.782 |   |
| Final test AGC (mV) | 515.96 |   |
| Rise (mV) | 313.821 |   |
| Amber threshold (mV) | 265.3 |   |
| Own line today (mV) | 843.676 | At 11/09/2026. For a later read, replace D\_now on Parameters. |
| Above own line (mV) | -13.8942 |   |
| Status | AMBER |   |

**Sheet: Failures**

| Gyros that have quit (73) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 68 bench-confirmed E41 returns, 2 E41 returns that were restocked as "could not repeat", and 3 modules now showing E41 in telemetry but still on machines. Columns to the right show where in the getter budget each one quit. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Module SN | Gyro SN | Dealer | County | Machine | Con-nected | Install date | Lot | Recipe | Bond date | die x | die y | Radius on wafer (mm) | Final test AGC (mV) | Telemetry first row | Telemetry rows |
| EG4-20182 | N3010436 | Pennyroyal Tractor - Vienna | Dooly | Tractor | Y | 2023-03-15 | G2245 | BR-12 | 2022-11-08 | -1 | 23 | 69.0652 | 502.546 | 679 | 19 |
| EG4-20281 | N3010489 | Sowega Implement Co | Mitchell | Tractor | Y | 2023-05-01 | G2245 | BR-12 | 2022-11-08 | -9 | 18 | 60.3738 | 449.209 | 1716 | 14 |
| EG4-20353 | N3012053 | Sowega Implement Co | Mitchell | Picker | Y | 2023-03-24 | G2301 | BR-12 | 2023-01-03 | -12 | -17 | 62.426 | 481.263 | 2422 | 12 |
| EG4-20619 | N3012513 | Flint Ag &amp; Turf | Sumter | Sprayer | Y | 2023-04-27 | G2305 | BR-12 | 2023-02-03 | 14 | 15 | 61.5549 | 461.368 | 4844 | 16 |
| EG4-20637 | N3012424 | Flint Ag &amp; Turf | Sumter | Combine | Y | 2023-04-28 | G2305 | BR-12 | 2023-02-03 | 16 | -12 | 60 | 498.405 | 5031 | 17 |
| EG4-20667 | N3012358 | Pennyroyal Tractor - Cordele | Crisp | Combine | Y | 2023-05-14 | G2305 | BR-12 | 2023-02-03 | 10 | -19 | 64.4127 | 500.801 | 5332 | 19 |
| EG4-20726 | N3011027 | Big Indian Equipment | Laurens | Tractor | Y | 2023-08-02 | G2249 | BR-12 | 2022-12-10 | -2 | 21 | 63.2851 | 469.689 | 5909 | 15 |
| EG4-20775 | N3011210 | Hardaway Implement | Houston | Tractor | Y | 2023-08-15 | G2249 | BR-12 | 2022-12-10 | 22 | 2 | 66.2722 | 462.278 | 6313 | 10 |
| EG4-20810 | N3012184 | Sowega Implement Co | Worth | Tractor | Y | 2023-06-13 | G2305 | BR-12 | 2023-02-03 | 0 | -9 | 27 | 476.13 | 6589 | 19 |
| EG4-20954 | N3012311 | Flint Ag &amp; Turf | Sumter | Tractor | Y | 2023-07-27 | G2305 | BR-12 | 2023-02-03 | -11 | 17 | 60.7454 | 532.066 | 7837 | 16 |
| EG4-21077 | N3012743 | Sowega Implement Co | Worth | Combine | Y | 2023-07-23 | G2310 | BR-12 | 2023-03-06 | 13 | 18 | 66.6108 | 462.62 | 8905 | 17 |
| EG4-21340 | N3013125 | Big Indian Equipment | Laurens | Picker | Y | 2023-09-29 | G2310 | BR-12 | 2023-03-06 | -15 | 2 | 45.3982 | 458.772 | 11177 | 15 |
| EG4-21372 | N3013596 | Sowega Implement Co | Mitchell | Tractor | Y | 2023-09-06 | G2313 | BR-12 | 2023-03-30 | 10 | -17 | 59.1692 | 539.879 | 11469 | 16 |
| EG4-21493 | N3013924 | Pennyroyal Tractor - Vienna | Dooly | Sprayer | Y | 2023-08-23 | G2317 | BR-12 | 2023-04-28 | -17 | -16 | 70.0357 | 488.281 | 12459 | 18 |
| EG4-21528 | N3013131 | Pennyroyal Tractor - Vienna | Dooly | Tractor | Y | 2023-10-31 | G2310 | BR-12 | 2023-03-06 | 17 | 7 | 55.1543 | 495.507 | 12757 | 9 |
| EG4-21548 | N3013173 | Flint Ag &amp; Turf | Sumter | Combine | N | 2023-11-09 | G2310 | BR-12 | 2023-03-06 | 11 | 17 | 60.7454 | 486.003 | 12893 | 2 |
| EG4-21614 | N3013590 | Tift Farm Center | Tift | Sprayer | Y | 2023-10-30 | G2313 | BR-12 | 2023-03-30 | 22 | 5 | 67.6831 | 473.485 | 13456 | 13 |
| EG4-21636 | N3013618 | Flint Ag &amp; Turf | Macon | Tractor | Y | 2023-11-09 | G2313 | BR-12 | 2023-03-30 | 21 | 9 | 68.542 | 522.867 | 13649 | 11 |
| EG4-21706 | N3014580 | Big Indian Equipment | Laurens | Sprayer | N | 2023-09-05 | G2321 | BR-12 | 2023-05-28 | 2 | 22 | 66.2722 | 447.387 | 14163 | 2 |
| EG4-21730 | N3013838 | Big Indian Equipment | Laurens | Sprayer | Y | 2023-10-28 | G2317 | BR-12 | 2023-04-28 | -22 | -6 | 68.4105 | 523.889 | 14331 | 10 |
| EG4-21755 | N3014169 | Big Indian Equipment | Laurens | Tractor | Y | 2023-10-28 | G2317 | BR-12 | 2023-04-28 | 20 | 2 | 60.2993 | 499.201 | 14507 | 15 |
| EG4-21793 | N3014188 | Tift Farm Center | Turner | Combine | N | 2023-10-23 | G2317 | BR-12 | 2023-04-28 | 16 | 17 | 70.0357 | 510.482 | 14833 | 2 |
| EG4-21840 | N3015154 | Pennyroyal Tractor - Cordele | Crisp | Combine | Y | 2023-09-04 | G2325 | BR-12 | 2023-06-22 | -22 | -2 | 66.2722 | 509.788 | 15208 | 11 |
| EG4-21972 | N3014238 | Sowega Implement Co | Worth | Tractor | Y | 2023-12-05 | G2317 | BR-12 | 2023-04-28 | 2 | -4 | 13.4164 | 519.103 | 16177 | 8 |
| EG4-22136 | N3015381 | Hardaway Implement | Houston | Picker | Y | 2023-11-04 | G2325 | BR-12 | 2023-06-22 | 16 | -13 | 61.8466 | 529.96 | 17542 | 15 |
| EG4-22329 | N3015604 | Tift Farm Center | Turner | Picker | Y | 2023-11-21 | G2329 | BR-12 | 2023-07-22 | 13 | 13 | 55.1543 | 491.095 | 18997 | 16 |
| EG4-22333 | N3014544 | Hardaway Implement | Houston | Sprayer | Y | 2024-02-01 | G2321 | BR-12 | 2023-05-28 | 14 | -18 | 68.4105 | 521.413 | 19033 | 7 |
| EG4-22412 | N3016009 | Hardaway Implement | Peach | Tractor | Y | 2023-12-10 | G2329 | BR-12 | 2023-07-22 | -1 | 21 | 63.0714 | 554.242 | 19656 | 7 |
| EG4-22602 | N3015913 | Sowega Implement Co | Mitchell | Tractor | Y | 2024-01-22 | G2329 | BR-12 | 2023-07-22 | 13 | -3 | 40.025 | 555.062 | 21149 | 16 |
| EG4-22727 | N3015763 | Pennyroyal Tractor - Cordele | Crisp | Sprayer | Y | 2024-02-22 | G2329 | BR-12 | 2023-07-22 | 19 | -9 | 63.0714 | 504.303 | 22024 | 9 |
| EG4-22769 | N3017124 | Pennyroyal Tractor - Vienna | Dooly | Picker | N | 2024-01-04 | G2337 | BR-12 | 2023-09-12 | 22 | -3 | 66.6108 | 541.125 | 22400 | 2 |
| EG4-22849 | N3016391 | Big Indian Equipment | Pulaski | Sprayer | Y | 2024-02-22 | G2333 | BR-12 | 2023-08-16 | 16 | -13 | 61.8466 | 500.935 | 22903 | 16 |
| EG4-23301 | N3017681 | Pennyroyal Tractor - Cordele | Crisp | Combine | Y | 2024-03-29 | G2340 | BR-12 | 2023-10-06 | -1 | -19 | 57.0789 | 508.82 | 26168 | 9 |
| EG4-23522 | N3018491 | Chattahoochee Valley Eqpt | Seminole | Tractor | Y | 2024-03-07 | G2348 | BR-12 | 2023-11-29 | 11 | 11 | 46.669 | 484.246 | 27777 | 13 |
| EG4-23954 | N3019617 | Big Indian Equipment | Bleckley | Tractor | Y | 2024-04-08 | G2403 | BR-12 | 2024-01-18 | -4 | -16 | 49.4773 | 487.773 | 30794 | 13 |
| EG4-24074 | N3019551 | Sowega Implement Co | Mitchell | Sprayer | Y | 2024-06-13 | G2351 | BR-12 | 2023-12-23 | 8 | 20 | 64.622 | 461.028 | 31583 | 16 |
| EG4-24198 | N3020034 | Big Indian Equipment | Pulaski | Tractor | Y | 2024-06-05 | G2403 | BR-12 | 2024-01-18 | -21 | -2 | 63.2851 | 491.095 | 32509 | 11 |
| EG4-24227 | N3020329 | Chattahoochee Valley Eqpt | Early | Tractor | Y | 2024-05-09 | G2406 | BR-12 | 2024-02-11 | -22 | -2 | 66.2722 | 500.267 | 32707 | 9 |
| EG4-24309 | N3019924 | Sowega Implement Co | Mitchell | Picker | Y | 2024-07-01 | G2403 | BR-12 | 2024-01-18 | 10 | 19 | 64.4127 | 494.071 | 33239 | 11 |
| EG4-24312 | N3019248 | Hardaway Implement | Peach | Tractor | Y | 2024-08-02 | G2351 | BR-12 | 2023-12-23 | -8 | -20 | 64.622 | 517.527 | 33250 | 11 |
| EG4-24829 | N3020595 | Pennyroyal Tractor - Cordele | Crisp | Picker | Y | 2024-09-24 | G2406 | BR-12 | 2024-02-11 | 20 | 8 | 64.622 | 499.733 | 36470 | 8 |
| EG4-25299 | N3021747 | Flint Ag &amp; Turf | Macon | Tractor | Y | 2024-11-10 | G2415 | BR-12 | 2024-04-10 | 10 | 19 | 64.4127 | 497.611 | 39262 | 9 |
| EG4-25465 | N3023219 | Hardaway Implement | Houston | Picker | Y | 2024-09-09 | G2426 | BR-12 | 2024-06-27 | -2 | 4 | 13.4164 | 516.529 | 40219 | 12 |
| EG4-25783 | N3022070 | Hardaway Implement | Houston | Tractor | Y | 2025-01-04 | G2419 | BR-12 | 2024-05-09 | 6 | 21 | 65.521 | 486.887 | 42032 | 9 |
| EG4-25964 | N3023820 | Big Indian Equipment | Bleckley | Tractor | Y | 2024-11-06 | G2430 | BR-14 | 2024-07-23 | -22 | -4 | 67.082 | 518.242 | 42973 | 12 |
| EG4-26123 | N3024082 | Flint Ag &amp; Turf | Sumter | Tractor | Y | 2024-12-28 | G2430 | BR-14 | 2024-07-23 | -13 | -15 | 59.5483 | 505.391 | 43811 | 12 |
| EG4-26444 | N3024601 | Chattahoochee Valley Eqpt | Early | Picker | Y | 2025-01-31 | G2434 | BR-14 | 2024-08-22 | -8 | 20 | 64.622 | 455.65 | 45522 | 10 |
| EG4-26509 | N3025338 | Sowega Implement Co | Worth | Sprayer | N | 2025-01-12 | G2437 | BR-14 | 2024-09-15 | -2 | 9 | 27.6586 | 554.242 | 45801 | 2 |
| EG4-26519 | N3023997 | Sowega Implement Co | Worth | Sprayer | Y | 2025-03-20 | G2430 | BR-14 | 2024-07-23 | 9 | 21 | 68.542 | 485.877 | 45836 | 11 |
| EG4-26627 | N3024925 | Sowega Implement Co | Mitchell | Tractor | Y | 2025-02-26 | G2437 | BR-14 | 2024-09-15 | 3 | 22 | 66.6108 | 510.621 | 46418 | 3 |
| EG4-26628 | N3024927 | Hardaway Implement | Peach | Sprayer | Y | 2025-02-14 | G2437 | BR-14 | 2024-09-15 | 10 | 9 | 40.3609 | 523.743 | 46421 | 7 |
| EG4-26645 | N3025743 | Hardaway Implement | Peach | Tractor | Y | 2025-01-09 | G2442 | BR-14 | 2024-10-17 | 15 | 16 | 65.7951 | 458.996 | 46497 | 7 |
| EG4-26764 | N3024996 | Big Indian Equipment | Laurens | Combine | Y | 2025-03-21 | G2437 | BR-14 | 2024-09-15 | -16 | -13 | 61.8466 | 507.58 | 47060 | 9 |
| EG4-26974 | N3026421 | Sowega Implement Co | Decatur | Tractor | Y | 2025-03-01 | G2446 | BR-14 | 2024-11-15 | 5 | 16 | 50.2892 | 462.392 | 48093 | 10 |
| EG4-27075 | N3026330 | Sowega Implement Co | Decatur | Tractor | Y | 2025-03-11 | G2446 | BR-14 | 2024-11-15 | 9 | 21 | 68.542 | 515.96 | 48509 | 10 |
| EG4-27166 | N3025682 | Hardaway Implement | Houston | Picker | Y | 2025-05-20 | G2442 | BR-14 | 2024-10-17 | -22 | -4 | 67.082 | 484.621 | 48977 | 9 |
| EG4-27238 | N3025505 | Flint Ag &amp; Turf | Macon | Picker | Y | 2025-05-26 | G2442 | BR-14 | 2024-10-17 | 0 | 21 | 63 | 502.681 | 49274 | 8 |

… (19 more rows and more columns in the original file)

**Sheet: Bench evidence**

| Bench evidence |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A. Leg D: same leakers at 1 bar (shelf) and 8 bar. All 20 parts that had drifted before the test, then the 28 that had not |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gyro SN | Recipe | Radius (mm) | Leak rate on the shelf, 1 bar (mV/yr) | Leak rate at 8 bar (mV/yr) | Ratio | Lost lock | Leak rise at last lock (mV) | Leak rise at next read, no lock (mV) |   |   |   |   |   |   |
| N3070639 | BR-12 | 66 | 206.91 | 1611.88 | 7.7902 | yes | 1000.16 | 1031.05 |   |   |   |   |   |   |
| N3070670 | BR-12 | 70 | 239.426 | 1762.36 | 7.3607 | yes | 1016.21 | 1049.98 |   |   |   |   |   |   |
| N3070920 | BR-12 | 60 | 134.259 | 1069.65 | 7.967 | no | 881.995 |   |   |   |   |   |   |   |
| N3071239 | BR-12 | 69 | 351.785 | 2625.12 | 7.4623 | yes | 939.287 | 989.598 |   |   |   |   |   |   |
| N3071629 | BR-12 | 65 | 148.192 | 1127.69 | 7.6096 | no | 918.83 |   |   |   |   |   |   |   |
| N3072474 | BR-12 | 67 | 288.073 | 2239.85 | 7.7753 | yes | 1007.39 | 1050.32 |   |   |   |   |   |   |
| N3073676 | BR-12 | 60 | 120.721 | 903.616 | 7.4851 | no | 728.013 |   |   |   |   |   |   |   |
| N3073917 | BR-12 | 70 | 82.9623 | 649.077 | 7.8238 | no | 517.806 |   |   |   |   |   |   |   |
| N3074276 | BR-12 | 62 | 182.508 | 1400.98 | 7.6763 | yes | 952.054 | 978.905 |   |   |   |   |   |   |
| N3075225 | BR-12 | 68 | 105.757 | 779.944 | 7.3749 | no | 610.407 |   |   |   |   |   |   |   |
| N3075562 | BR-14 | 70 | 232.016 | n/a, quit by the 3rd read |   | yes |   |   |   |   |   |   |   |   |
| N3075597 | BR-14 | 61 | 156.175 | 1185.31 | 7.5896 | yes | 373.728 | 396.445 |   |   |   |   |   |   |
| N3075867 | BR-14 | 66 | 50.6438 | 379.385 | 7.4912 | no | 282.564 |   |   |   |   |   |   |   |
| N3075986 | BR-14 | 67 | 40.5036 | 310.098 | 7.6561 | no | 225.718 |   |   |   |   |   |   |   |
| N3076647 | BR-14 | 69 | 96.7715 | 728.584 | 7.5289 | yes | 372.127 | 386.091 |   |   |   |   |   |   |
| N3077818 | BR-14 | 68 | 173.694 | 1456.34 | 8.3845 | yes | 348.042 | 375.954 |   |   |   |   |   |   |
| N3078253 | BR-14 | 68 | 124.457 | 930.264 | 7.4746 | yes | 369.247 | 387.076 |   |   |   |   |   |   |
| N3078402 | BR-14 | 63 | 82.9706 | 604.203 | 7.2821 | yes | 373.481 | 385.062 |   |   |   |   |   |   |
| N3078445 | BR-14 | 63 | 112.586 | 840.692 | 7.4671 | yes | 357.888 | 374.001 |   |   |   |   |   |   |
| N3079636 | BR-14 | 69 | 60.7898 | 446.315 | 7.3419 | no | 309.481 |   |   |   |   |   |   |   |
| Median ratio |   |   |   |   | 7.5289 | Expected for a leak: 8 bar / 1.013 bar = 7.9 |   |   |   |   |   |   |   |   |
| 28 other parts | both |   | 0.0127 | 0 |   | 0 of 28 |   |   |   |   |   |   |   |   |
| B. Legs A to C: the ten "handling outliers" against the other 125 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gyro SN | Leg | Recipe | Radius (mm) | Leak rate on the shelf before the test (mV/yr) | Extra drift in the oven (mV/yr) | 1-sigma on that (mV/yr) |   |   |   |   |   |   |   |   |
| N3060004 | 125 C | BR-12 | 64 | 96.4888 | 107.627 | 84.1309 |   |   |   |   |   |   |   |   |
| N3063921 | 125 C | BR-14 | 58 | 78.0227 | 74.6995 | 84.1309 |   |   |   |   |   |   |   |   |
| N3065094 | 125 C | BR-14 | 61 | 109.717 | 256.162 | 84.1309 |   |   |   |   |   |   |   |   |
| N3068590 | 125 C | BR-14 | 61 | 98.2935 | 84.6914 | 84.1309 |   |   |   |   |   |   |   |   |
| N3069977 | 125 C | BR-14 | 63 | 69.7893 | 104.728 | 84.1309 |   |   |   |   |   |   |   |   |
| N3067999 | 105 C | BR-14 | 48 | 48.9615 | 83.8273 | 90.4071 |   |   |   |   |   |   |   |   |
| N3065005 | 85 C | BR-12 | 68 | 117.898 | 140.637 | 41.6876 |   |   |   |   |   |   |   |   |
| N3065261 | 85 C | BR-14 | 66 | 96.7614 | 91.4254 | 41.6876 |   |   |   |   |   |   |   |   |
| N3066988 | 85 C | BR-14 | 61 | 70.2782 | 44.2024 | 41.6876 |   |   |   |   |   |   |   |   |
| N3069378 | 85 C | BR-14 | 60 | 41.676 | 157.268 | 41.6876 |   |   |   |   |   |   |   |   |
| Mean of ten |   |   |   | 82.7887 | 114.527 |   |   |   |   |   |   |   |   |   |
| The other 125 moved by an average of 0 +/- 2 mV/yr on the shelf. A chemical source would run hundreds of times faster at 125 C; these parts ran at the same rate as in the stockroom. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| C. Gas analysis RH-MAC-26-2207: what came in and what the getter swallowed (mbar) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Gyro SN | Recipe | State | N2 | O2 | Ar | CH4 | H2 | Q measured | Q from gas (spec table) | Argon above as-bonded | N2 that came in with it | O2 that came in with it | N2 + O2 swallowed by getter |
| 1 | N3052636 | BR-12 | Never mounted | 0 | 0 | 0.0078 | 0.0192 | 0.0005 | 34040 | 34861.3 | 0.0009 | 0.0899 | 0.0226 | 0.1125 |
| 2 | N3052744 | BR-14 | Never mounted | 0 | 0 | 0.0067 | 0.0138 | 0.0005 | 38180 | 38481.2 | 0 | 0 | 0 | 0 |
| 3 | N3060619 | BR-12 | 2000 h 125 C | 0 | 0 | 0.0064 | 0.0407 | 0.0009 | 29170 | 27756.1 | 0 | 0 | 0 | 0 |
| 4 | N3064883 | BR-14 | 2000 h 125 C | 0 | 0 | 0.0067 | 0.0435 | 0.0009 | 26490 | 26834.3 | 0 | 0 | 0 | 0 |
| 5 | N3010662 | BR-12 | Pulled, working | 0 | 0 | 0.0653 | 0.015 | 0.0005 | 16750 | 16270.6 | 0.0584 | 5.8352 | 1.4646 | 7.2998 |
| 6 | N3010938 | BR-12 | Pulled, working | 0 | 0 | 0.0661 | 0.0175 | 0.0005 | 15690 | 15902.4 | 0.0592 | 5.9151 | 1.4846 | 7.3998 |
| 7 | N3023984 | BR-14 | Pulled, working | 0 | 0 | 0.0319 | 0.0126 | 0.0005 | 24930 | 24634.8 | 0.025 | 2.498 | 0.6269 | 3.1249 |
| 8 | N3023778 | BR-14 | Pulled, working | 0 | 0 | 0.0301 | 0.0199 | 0.0005 | 23790 | 23653.8 | 0.0232 | 2.3181 | 0.5818 | 2.8999 |
| 9 | N3013924 | BR-12 | E41 | 0.475 | 0.0325 | 0.102 | 0.0168 | 0.0005 | no lock | 2950.33 | 0.0951 | 9.5022 | 2.3849 | 11.3796 |
| 10 | N3014188 | BR-12 | E41 | 0.382 | 0.0224 | 0.0894 | 0.017 | 0.0005 | no lock | 3576.64 | 0.0825 | 8.2432 | 2.0689 | 9.9078 |
| 11 | N3029803 | BR-14 | E41 | 0.598 | 0.0245 | 0.0437 | 0.0166 | 0.0005 | no lock | 2768.15 | 0.0368 | 3.677 | 0.9229 | 3.9774 |
| 12 | N3030918 | BR-14 | E41 | 0.455 | 0.0082 | 0.0433 | 0.0166 | 0.0005 | no lock | 3561.24 | 0.0364 | 3.637 | 0.9128 | 4.0867 |
| BR-12 getter, mean of 9 and 10 |   |   |   |   |   |   |   |   |   |   |   |   |   | 10.6437 |
| BR-14 getter, mean of 11 and 12 |   |   |   |   |   |   |   |   |   |   |   |   |   | 4.032 |
| Spec: 0.20 mbar.cm3/cm2 x 0.012 cm2 / 0.0002 cm3 |   |   |   |   |   |   |   |   |   |   |   |   |   | 12 |
| BR-14 as a share of BR-12: gas analysis |   |   |   |   |   |   |   |   |   |   |   |   |   | 0.3788 |
| BR-14 as a share of BR-12: field and Leg D (LIM\_BR14 / LIM\_BR12) |   |   |   |   |   |   |   |   |   |   |   |   |   | 0.3852 |
| Assumes molecular flow through the leak (each gas in proportion to its share of air over the square root of its mass) and free-molecular damping. 0.0069 mbar is the mean argon in samples 1 to 4. 1/Q = 16.7e-6 + 500e-6 x P (mbar N2 equivalent) fits all 12 rows of the spec table within 1.5 %. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| D. What the helium fine leak test can see |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (11 more rows in the original file)

**Sheet: Back-test**

| Back-test: would this have called the last 12 months? |   |   |   |   |
|---|---|---|---|---|
| Telemetry cut off at 11/08/2025, same method, then compared with what really quit by 11/08/2026 among the 4,415 modules on machines at the cut-off. |   |   |   |   |
|   | BR-12 | BR-14 | Total |   |
| Really quit | 30 | 25 | 55 |   |
| Called by this method | 30.8793 | 28.4438 | 59.3231 |   |
| Called using getter limits from Leg D alone, no field failures | 28.8003 | 29.0679 | 57.8682 |   |
| Called by Norvane's method: straight line to the 8,000 lock limit | 0 | 0 | 0 |   |
| Of the 55 ranked highest by this method, how many quit | 28 | 23 | 51 |   |
| Same time in service: share that had quit (Kaplan-Meier, all 6,051 modules) |   |   |   |   |
| Time in service | BR-12 | BR-14 | BR-14 modules still being followed |   |
| 6 months | 0 | 0.0015 | 2296 |   |
| 12 months | 0.0007 | 0.0058 | 1466 |   |
| 18 months | 0.0031 | 0.0181 | 639 |   |
| Modules the back-test ranked highest |   |   |   |   |
| Module SN | Recipe | Estimated failure date | Chance by 11/08/26 | Really quit on |
| EG4-22769 | BR-12 | 2025-08-19 08:20 | 1 | 2026-02-07 |
| EG4-26645 | BR-14 | 2025-11-06 23:19 | 1 | 2025-12-08 |
| EG4-20726 | BR-12 | 2025-12-01 08:26 | 1 | 2025-12-12 |
| EG4-21614 | BR-12 | 2025-12-10 08:03 | 1 | 2026-02-27 |
| EG4-20281 | BR-12 | 2025-12-17 20:03 | 1 | 2026-01-06 |
| EG4-28120 | BR-14 | 2025-12-25 03:03 | 1 | 2026-02-06 |
| EG4-24309 | BR-12 | 2026-01-07 04:21 | 1 | 2026-02-08 |
| EG4-27678 | BR-14 | 2026-01-29 21:55 | 1 | 2026-02-16 |
| EG4-24227 | BR-12 | 2026-02-08 16:31 | 1 | 2026-01-08 |
| EG4-29174 | BR-14 | 2026-02-08 17:34 | 1 | 2026-04-27 |
| EG4-24829 | BR-12 | 2026-02-10 09:23 | 1 | 2026-02-14 |
| EG4-24198 | BR-12 | 2026-02-19 11:33 | 1 | 2026-03-09 |
| EG4-26628 | BR-14 | 2026-02-26 05:26 | 1 | 2026-04-20 |
| EG4-21372 | BR-12 | 2026-02-27 16:10 | 1 | 2026-04-01 |
| EG4-25783 | BR-12 | 2026-03-19 01:41 | 1 | 2026-04-13 |
| EG4-27399 | BR-14 | 2026-04-05 17:18 | 1 | 2026-04-29 |
| EG4-21793 | BR-12 | 2026-04-17 19:21 | 0.9993 | 2026-09-29 |
| EG4-28846 | BR-14 | 2026-04-23 05:09 | 1 | 2026-06-10 |
| EG4-21755 | BR-12 | 2026-04-26 22:35 | 0.9999 | 2026-04-24 |
| EG4-25299 | BR-12 | 2026-05-07 04:49 | 1 | 2026-06-04 |
| EG4-26288 | BR-14 | 2026-05-13 03:23 | 0.9935 | no failure reported |
| EG4-28383 | BR-14 | 2026-05-13 17:51 | 1 | 2026-08-05 |
| EG4-28165 | BR-14 | 2026-05-19 09:23 | 1 | 2026-07-27 |
| EG4-22602 | BR-12 | 2026-05-22 12:15 | 0.9998 | 2026-08-02 |
| EG4-27467 | BR-14 | 2026-05-30 13:31 | 1 | 2026-09-01 |
| EG4-26519 | BR-14 | 2026-06-01 09:06 | 1 | 2026-09-10 |
| EG4-20954 | BR-12 | 2026-06-05 23:36 | 0.9972 | 2026-06-01 |
| EG4-23954 | BR-12 | 2026-06-16 11:30 | 0.9998 | 2026-06-11 |
| EG4-28856 | BR-14 | 2026-06-17 08:14 | 1 | 2026-07-24 |
| EG4-28836 | BR-14 | 2026-06-20 10:30 | 1 | 2026-08-03 |
| EG4-21077 | BR-12 | 2026-06-20 12:05 | 0.9945 | 2026-06-18 |
| EG4-25465 | BR-12 | 2026-06-23 22:58 | 1 | 2026-08-15 |
| EG4-23522 | BR-12 | 2026-06-28 07:26 | 0.9989 | 2026-05-13 |
| EG4-22849 | BR-12 | 2026-07-13 12:41 | 0.9919 | 2026-09-03 |
| EG4-28987 | BR-14 | 2026-07-18 02:50 | 0.9999 | 2026-10-09 |
| EG4-26764 | BR-14 | 2026-07-18 14:07 | 0.9973 | 2026-07-10 |
| EG4-21340 | BR-12 | 2026-07-24 14:21 | 0.9695 | 2026-04-13 |
| EG4-27075 | BR-14 | 2026-07-30 11:08 | 0.9954 | 2026-10-20 |
| EG4-22329 | BR-12 | 2026-08-03 09:33 | 0.9711 | 2026-08-15 |
| EG4-28761 | BR-14 | 2026-08-06 16:51 | 0.9973 | 2026-09-17 |
| EG4-22136 | BR-12 | 2026-08-07 05:56 | 0.9614 | 2026-07-21 |
| EG4-28136 | BR-14 | 2026-08-11 18:11 | 0.9876 | 2026-10-13 |
| EG4-27598 | BR-14 | 2026-08-18 16:21 | 0.8807 | no failure reported |
| EG4-27238 | BR-14 | 2026-08-19 11:55 | 0.9673 | 2026-08-18 |
| EG4-27166 | BR-14 | 2026-08-27 01:38 | 0.9603 | 2026-09-08 |

… (35 more rows in the original file)

**Sheet: Parameters**

| Parameters |   |   |   |   |
|---|---|---|---|---|
| Every number the forecast depends on. Blue = typed in. Change one and the whole workbook follows (the order on the two list sheets is typed, so re-sort if you change these a lot). |   |   |   |   |
| Name used in formulas | Value | Unit | What it is | Where it comes from |
| FS\_old | 2400 | mV | AGC DAC full scale, firmware 2.8 and 3.0 | telemetry\_notes.txt |
| FS\_new | 2550 | mV | AGC DAC full scale, firmware 3.1 | telemetry\_notes.txt |
| TEMPCO | 0.0019 | per C | AGC temperature coefficient, reference 25 C | NV310-PS-006 section 2 |
| K\_agc | 18750000 | mV x Q | AGC (mV) = K\_agc / Q | NV310-PS-006 section 2 |
| V\_lock | 2344 | mV | AGC at the rail, Q = 8,000. The gyro stops here | NV310-PS-006 section 2 |
| METHANE | 5.9 | mV/yr | AGC drift of a tight gyro (the methane). Median of 3,759 modules that are not leaking; same for both recipes | Telemetry |
| METHANE\_SD | 0.85 | mV/yr | Module-to-module spread of that drift | Telemetry |
| s\_read | 2.1 | mV | Noise of one telemetry read after correction (1 sigma) | Telemetry, scatter about each straight line |
| s\_ft | 3.75 | mV | Noise of the final test Q when expressed as AGC (1 sigma) | Final test against extrapolated telemetry |
| LIM\_BR12 | 984 | mV | BR-12: AGC rise from the leak when the getter is full and lock is lost (mean) | Maximum likelihood on field failures, survivors and Leg D; see Failures and Bench evidence |
| LIMSD\_BR12 | 45 | mV | BR-12: part-to-part spread of LIM\_BR12 | same |
| LIM\_BR14 | 379 | mV | BR-14: AGC rise from the leak when the getter is full and lock is lost (mean) | same |
| LIMSD\_BR14 | 22 | mV | BR-14: part-to-part spread of LIM\_BR14 | same |
| CLIMB\_BR12 | 14 | mV | BR-12: steepness of the final climb (e-fold, in mV of leak rise) | Leg D weekly reads, modules with two reads in the climb |
| CLIMB\_BR14 | 6.75 | mV | BR-14: steepness of the final climb | Leg D weekly reads |
| HEIGHT\_BR12 | 920 | mV | BR-12: height of the climb from trend line to V\_lock | V\_lock less about 1,430-1,490 mV |
| HEIGHT\_BR14 | 1400 | mV | BR-14: height of the climb from trend line to V\_lock | V\_lock less about 890-945 mV |
| LEFT\_BR12 | 52 | mV | BR-12: smallest remaining leak rise if the last read was still on its line | CLIMB\_BR12 x ln(HEIGHT\_BR12 / 22 mV) |
| LEFT\_BR14 | 28 | mV | BR-14: same | CLIMB\_BR14 x ln(HEIGHT\_BR14 / 22 mV) |
| CLIMB\_ERR | 9.4 | mV | Spread used when the limit is read off a climb already under way | Judgement, about 1 to 2 weeks |
| R\_edge | 58 | mm | Die centres at or beyond this radius are edge die | Leaker share steps up here, Summary sheet |
| p\_edge | 0.314 | share | Share of edge die that leak | Fleet telemetry |
| p\_inner | 0.034 | share | Share of inner die that leak | Fleet telemetry |
| LEAK\_BR12 | 161 | mV/yr | BR-12: median leak rate of a leaking gyro (lognormal) | Fleet telemetry |
| LEAKSD\_BR12 | 0.58 | ln | BR-12: log spread | Fleet telemetry |
| LEAK\_BR14 | 103 | mV/yr | BR-14: median leak rate of a leaking gyro (lognormal) | Fleet telemetry |
| LEAKSD\_BR14 | 0.61 | ln | BR-14: log spread | Fleet telemetry |
| D\_now | 2026-11-09 | date | Data cut-off (register date) | fleet register |
| D\_spring | 2027-04-01 | date | Last day dealers can swap | D. Delgado request |
| D\_harvest | 2027-11-25 | date | Thanksgiving 2027, end of harvest | D. Delgado request |
| D\_harvest28 | 2028-11-23 | date | Thanksgiving 2028 | assumed |
| Life | 8 | years | Promise to growers, from install | D. Delgado request |

**Sheet: Telemetry**

| Module SN | Date | Source | AGC count | Die temp (C) | Fault | In fit (1/0) | Final test Q | Bond date | Age since bond (yr) | AGC at 25 C (mV) | Weight |
|---|---|---|---|---|---|---|---|---|---|---|---|
| EG4-20111 | 2022-11-25 | Final test |   |   |   | 1 | 39590 | 2022-11-08 | 0.0465 | 473.604 | 0.0711 |
| EG4-20111 | 2023-01-21 | fw 2.8 | 806 | 16.8 |   | 1 |   | 2022-11-08 | 0.2026 | 479.857 | 0.2268 |
| EG4-20114 | 2022-11-23 | Final test |   |   |   | 1 | 37570 | 2022-11-08 | 0.0411 | 499.068 | 0.0711 |
| EG4-20114 | 2023-01-22 | fw 2.8 | 842 | 10.7 |   | 1 |   | 2022-11-08 | 0.2053 | 507.262 | 0.2268 |
| EG4-20114 | 2023-03-19 | fw 2.8 | 848 | 13.8 |   | 1 |   | 2022-11-08 | 0.3587 | 507.802 | 0.2268 |
| EG4-20114 | 2023-06-16 | fw 2.8 | 899 | 41 |   | 1 |   | 2022-11-08 | 0.6023 | 511.342 | 0.2268 |
| EG4-20114 | 2023-09-20 | fw 2.8 | 887 | 31.4 |   | 1 |   | 2022-11-08 | 0.8652 | 513.608 | 0.2268 |
| EG4-20114 | 2023-12-05 | fw 2.8 | 889 | 34 |   | 1 |   | 2022-11-08 | 1.0732 | 512.266 | 0.2268 |
| EG4-20114 | 2024-02-24 | fw 2.8 | 869 | 18.9 |   | 1 |   | 2022-11-08 | 1.295 | 515.276 | 0.2268 |
| EG4-20114 | 2024-04-18 | fw 2.8 | 877 | 24.4 |   | 1 |   | 2022-11-08 | 1.4428 | 514.579 | 0.2268 |
| EG4-20114 | 2024-06-02 | fw 2.8 | 904 | 40.6 |   | 1 |   | 2022-11-08 | 1.5661 | 514.565 | 0.2268 |
| EG4-20114 | 2024-08-10 | fw 2.8 | 895 | 30.7 |   | 1 |   | 2022-11-08 | 1.755 | 518.922 | 0.2268 |
| EG4-20114 | 2024-10-03 | fw 2.8 | 886 | 25.5 |   | 1 |   | 2022-11-08 | 1.9028 | 518.775 | 0.2268 |
| EG4-20114 | 2024-12-18 | fw 3.0 | 900 | 29.9 |   | 1 |   | 2022-11-08 | 2.1109 | 522.607 | 0.2268 |
| EG4-20114 | 2025-02-19 | fw 3.0 | 872 | 12.9 |   | 1 |   | 2022-11-08 | 2.2834 | 523.088 | 0.2268 |
| EG4-20114 | 2025-05-20 | fw 3.0 | 916 | 39.4 |   | 1 |   | 2022-11-08 | 2.5298 | 522.553 | 0.2268 |
| EG4-20114 | 2025-08-15 | fw 3.0 | 907 | 34.3 |   | 1 |   | 2022-11-08 | 2.768 | 522.345 | 0.2268 |
| EG4-20114 | 2025-11-12 | fw 3.0 | 900 | 25.4 |   | 1 |   | 2022-11-08 | 3.0116 | 527.072 | 0.2268 |
| EG4-20114 | 2026-02-20 | fw 3.0 | 883 | 14.3 |   | 1 |   | 2022-11-08 | 3.2854 | 528.248 | 0.2268 |
| EG4-20114 | 2026-04-29 | fw 3.1 | 858 | 35.4 |   | 1 |   | 2022-11-08 | 3.4716 | 523.933 | 0.2268 |
| EG4-20114 | 2026-07-12 | fw 3.1 | 859 | 24.6 |   | 1 |   | 2022-11-08 | 3.6742 | 535.315 | 0.2268 |
| EG4-20114 | 2026-09-22 | fw 3.1 | 870 | 31.1 |   | 1 |   | 2022-11-08 | 3.8713 | 535.551 | 0.2268 |
| EG4-20115 | 2022-11-25 | Final test |   |   |   | 1 | 41700 | 2022-11-08 | 0.0465 | 449.64 | 0.0711 |
| EG4-20115 | 2023-01-25 | fw 2.8 | 834 | 27.3 |   | 1 |   | 2022-11-08 | 0.2136 | 486.664 | 0.2268 |
| EG4-20115 | 2023-02-17 | fw 2.8 | 826 | 12 |   | 1 |   | 2022-11-08 | 0.2765 | 496.363 | 0.2268 |
| EG4-20115 | 2023-04-17 | fw 2.8 | 894 | 26.1 |   | 1 |   | 2022-11-08 | 0.4381 | 522.863 | 0.2268 |
| EG4-20115 | 2023-06-04 | fw 2.8 | 962 | 44.5 |   | 1 |   | 2022-11-08 | 0.5695 | 543.667 | 0.2268 |
| EG4-20115 | 2023-07-29 | fw 2.8 | 999 | 39.5 |   | 1 |   | 2022-11-08 | 0.7201 | 569.797 | 0.2268 |
| EG4-20115 | 2023-09-21 | fw 2.8 | 1023 | 29.4 |   | 1 |   | 2022-11-08 | 0.8679 | 594.59 | 0.2268 |
| EG4-20115 | 2023-12-19 | fw 2.8 | 1086 | 24.9 |   | 1 |   | 2022-11-08 | 1.1116 | 636.605 | 0.2268 |
| EG4-20115 | 2024-03-23 | fw 2.8 | 1154 | 21.6 |   | 1 |   | 2022-11-08 | 1.3717 | 680.735 | 0.2268 |
| EG4-20115 | 2024-06-29 | fw 2.8 | 1226 | 17.6 |   | 1 |   | 2022-11-08 | 1.64 | 728.782 | 0.2268 |
| EG4-20115 | 2024-08-07 | fw 2.8 | 1285 | 33.1 |   | 1 |   | 2022-11-08 | 1.7467 | 741.699 | 0.2268 |
| EG4-20115 | 2024-10-24 | fw 2.8 | 1335 | 27.2 |   | 1 |   | 2022-11-08 | 1.9603 | 779.161 | 0.2268 |
| EG4-20115 | 2025-01-01 | fw 3.0 | 1391 | 28.8 |   | 1 |   | 2022-11-08 | 2.1492 | 809.394 | 0.2268 |
| EG4-20115 | 2025-04-02 | fw 3.0 | 1467 | 29.9 |   | 1 |   | 2022-11-08 | 2.3984 | 851.85 | 0.2268 |
| EG4-20115 | 2025-05-18 | fw 3.0 | 1466 | 14.8 |   | 1 |   | 2022-11-08 | 2.5243 | 876.174 | 0.2268 |
| EG4-20115 | 2025-07-08 | fw 3.0 | 1577 | 37.3 |   | 1 |   | 2022-11-08 | 2.6639 | 903.143 | 0.2268 |
| EG4-20115 | 2025-09-28 | fw 3.0 | 1612 | 30.1 |   | 1 |   | 2022-11-08 | 2.8884 | 935.695 | 0.2268 |
| EG4-20115 | 2025-11-06 | fw 3.0 | 1602 | 16.9 |   | 1 |   | 2022-11-08 | 2.9952 | 953.577 | 0.2268 |
| EG4-20115 | 2026-01-27 | fw 3.0 | 1661 | 16.2 |   | 1 |   | 2022-11-08 | 3.2197 | 990.033 | 0.2268 |
| EG4-20115 | 2026-03-16 | fw 3.1 | 1605 | 16 |   | 1 |   | 2022-11-08 | 3.3511 | 1016.84 | 0.2268 |
| EG4-20115 | 2026-04-23 | fw 3.1 | 1632 | 16.6 |   | 1 |   | 2022-11-08 | 3.4552 | 1032.75 | 0.2268 |
| EG4-20115 | 2026-05-31 | fw 3.1 | 1686 | 25.5 |   | 1 |   | 2022-11-08 | 3.5592 | 1048.89 | 0.2268 |
| EG4-20115 | 2026-09-05 | fw 3.1 | 1772 | 30.7 |   | 1 |   | 2022-11-08 | 3.8248 | 1091.62 | 0.2268 |
| EG4-20117 | 2022-11-27 | Final test |   |   |   | 1 | 37640 | 2022-11-08 | 0.052 | 498.14 | 0.0711 |
| EG4-20117 | 2023-01-22 | fw 2.8 | 832 | 14.7 |   | 1 |   | 2022-11-08 | 0.2053 | 497.352 | 0.2268 |
| EG4-20117 | 2023-04-09 | fw 2.8 | 856 | 26 |   | 1 |   | 2022-11-08 | 0.4162 | 500.734 | 0.2268 |
| EG4-20117 | 2023-06-13 | fw 2.8 | 868 | 35.1 |   | 1 |   | 2022-11-08 | 0.5941 | 499.139 | 0.2268 |
| EG4-20117 | 2023-08-15 | fw 2.8 | 888 | 44.7 |   | 1 |   | 2022-11-08 | 0.7666 | 501.662 | 0.2268 |
| EG4-20117 | 2023-10-30 | fw 2.8 | 858 | 22.5 |   | 1 |   | 2022-11-08 | 0.9747 | 505.257 | 0.2268 |
| EG4-20117 | 2024-02-07 | fw 2.8 | 847 | 17 |   | 1 |   | 2022-11-08 | 1.2485 | 504.072 | 0.2268 |
| EG4-20117 | 2024-05-17 | fw 2.8 | 868 | 24.5 |   | 1 |   | 2022-11-08 | 1.5222 | 509.202 | 0.2268 |
| EG4-20117 | 2024-07-19 | fw 2.8 | 872 | 32.4 |   | 1 |   | 2022-11-08 | 1.6947 | 503.976 | 0.2268 |
| EG4-20117 | 2024-10-09 | fw 2.8 | 861 | 20 |   | 1 |   | 2022-11-08 | 1.9192 | 509.455 | 0.2268 |
| EG4-20117 | 2024-12-19 | fw 3.0 | 855 | 18.4 |   | 1 |   | 2022-11-08 | 2.1136 | 507.462 | 0.2268 |
| EG4-20117 | 2025-02-15 | fw 3.0 | 873 | 29.4 |   | 1 |   | 2022-11-08 | 2.2724 | 507.406 | 0.2268 |
| EG4-20117 | 2025-04-17 | fw 3.0 | 886 | 28.4 |   | 1 |   | 2022-11-08 | 2.4394 | 515.934 | 0.2268 |
| EG4-20117 | 2025-06-19 | fw 3.0 | 902 | 41.8 |   | 1 |   | 2022-11-08 | 2.6119 | 512.292 | 0.2268 |

… (63,078 more rows in the original file)

## NV-310\_gyro\_failure\_report.docx

[Open the file](output/NV-310_gyro_failure_report.docx) · Word document, 465 KB

For Diane Delgado, Echeconnee Guidance Systems. From Ridgeway Harmon Testing & Inspection, Microelectronics Laboratory, Macon. Data through November 9, 2026. Reviews Norvane 8D 26-0417. Prepared by: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Short answers

**What is killing them.** Air is leaking in through the cap seal of about one gyro in eight. A film inside the cap, the getter, soaks up the nitrogen and oxygen, so the gyro works for months or years. When the film is full, nitrogen builds up and the gyro stops within weeks. Norvane blames methane. The methane is real, but every gyro has it, it stays small, and it did not stop any gyro we have seen.

**Should you sign?** No. Norvane's fix, recipe BR‑14, leaks as often as the old recipe and has about 40 % of the getter capacity, so a leaking gyro dies sooner. Return the form marked "received, not accepted" and ask for the items in section 5. Your 2027 build can still go ahead on BR‑14 gyros, provided each one passes an argon soak test first (section 4).

**How many, and when, if nothing is done.**

| **Modules still out there that will quit (running totals from November 9)** | **BR‑12** | **BR‑14** | **Total** | **Likely range** |
|-----------------------------------------------------------------------------|-----------|-----------|-----------|------------------|
| By April 1, 2027 (about 9 of these are probably down already)               | 15        | 26        | **41**    | 34 to 48         |
| By Thanksgiving 2027, end of harvest                                        | 41        | 65        | **105**   | 95 to 115        |
| Within eight years of each module's install                                 | 201       | 312       | **513**   | 490 to 530       |

With the 70 gyros that have already quit and come off, that makes about 580 of the 6,051 fielded, or one in ten inside the eight years you promise.

**Who gets the spares.** Of the 97 on the shelf, 84 are sound, 11 are leaking and 2 are nearly dead. Swap 93 modules before April 1, in the order on the last page: the 84 sound spares go in for good, and 9 slow leakers serve as stopgaps that come out again next winter. That takes the 105 down to about 16. Take Norvane's 250 free gyros too, but only soak-tested and not in exchange for your signature. They would cover the 64 modules next in line and most likely all of next winter's swaps.

#### 1. What is killing them

We use the drive AGC voltage throughout, corrected to 25 °C. It is proportional to 1/Q (1 x 10⁻⁶ in 1/Q is 18.75 mV) and the gyro stops at 2,344 mV, Q = 8,000. The telemetry was rescaled for the DAC change in firmware 3.1.

(picture)

**Figure 1.** A: telemetry from three modules against Norvane's straight-line projections (95th percentile). B: wafer positions of all 6,001 gyros still fielded or failed; red marks any position that produced a leaker.

**The gas.** Methane cannot turn into argon. Argon was 0.006 to 0.008 mbar in the four parts with no leak, including two after 2,000 h at 125 °C. It was 0.030 to 0.066 mbar in working gyros pulled from machines and 0.043 to 0.102 mbar in failed ones. The failed parts held 0.017 mbar of methane, less than half of what the 125 °C parts held while still running at Q above 26,000 (Figure 2A).

**The getter.** It pumps nitrogen and oxygen but not argon, so argon records how much air came in. The argon in failed BR‑12 parts means the getter had swallowed about 11 mbar of nitrogen and oxygen. The specification works out to 12. In failed BR‑14 parts it had swallowed only 4. Activation at 390 °C for 25 min, instead of 430 °C for 45 min, is the likely reason.

**The pressure.** In Leg D, all 20 parts that had drifted on the shelf drifted about 7.5 times faster at 8 bar (Figure 2B). Twelve lost lock. None of the other 28 did, at the same pressure. Only a leak scales like that.

**The field.** Leaking gyros drift in a straight line from the day of bonding, then let go at nearly the same point: after a leak-driven rise of 984 mV (± 45) for BR‑12 and 379 mV (± 22) for BR‑14. The ratio, 39 %, matches the 38 % from gas analysis. All 73 gyros that have quit were leakers.

**The wafer.** 32 % of die centred 58 mm or more from the wafer centre leak, against 3.4 % of the rest. The share is the same for both recipes, both bonders and all lots within chance. We have not seen the leak path itself. That needs cross-sections of edge die, and Norvane is best placed to do them.

(picture)

**Figure 2.** A: gas in the 12 opened parts (samples 5, 6, 9, 10 are BR‑12; 7, 8, 11, 12 are BR‑14). Nitrogen was below 0.001 mbar in samples 1 to 8. B: leak rate of the same Leg D parts before and during the test; one part that quit by the third read is left out.

#### 2. Where the 8D goes wrong

| **What the 8D says**                                             | **What the data show**                                                                                                                                                                                                                                                |
|------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Every lot passed helium fine leak, so there is no leak.          | The test cannot see this leak. A typical leaker takes in 1 x 10⁻¹⁴ atm·cm³/s of air. After the bomb it would read about 10⁻¹⁹, against a reject limit of 5 x 10⁻⁸. The smallest leak the test can catch in a 0.20 mm³ cavity would fill it in about 6 hours.          |
| Nitrogen and oxygen were below detection, so air did not get in. | The getter had removed them. Norvane's own three parts contained argon, which the 8D does not explain.                                                                                                                                                                |
| 0.68 eV, factor 226, so 2,000 h at 125 °C is 51 years.           | True for the methane, which levels off near 200 mV of rise. It says nothing about a leak. The ten parts dropped as "handling outliers" are leakers: they gained 83 mV a year in the stockroom and 115 ± 22 in the ovens. A 226-fold process would not look like that. |
| Leg D parts failed without warning because the cap flexed.       | The 12 that failed were all drifting before the test. The 28 tight parts saw the same pressure and did not move.                                                                                                                                                      |
| Lock limit reached in 9.6 years (BR‑12) and 14.6 years (BR‑14).  | The straight line does not reach 2,344 mV, because the getter fills first. Norvane's own drift rates with the getter limits above give 5.3 and 3.1 years. Run on last November's data, the straight line predicts no failures in the next 12 months. There were 55.   |
| BR‑14 works: returns fell from 1.4 % to 0.6 %.                   | BR‑14 modules are younger: median 0.9 years in service against 2.7. At the same 18 months, 1.8 % of BR‑14 had quit against 0.3 % of BR‑12 (Figure 3B).                                                                                                                |
| BR‑14 drifts 34 % slower.                                        | We agree: leaking BR‑14 parts run at 103 mV a year (median) against 161. But the getter limit fell 61 %. A typical leaker lasts 3.7 years with BR‑14 and 6.1 with BR‑12.                                                                                              |
| Replace lots G2305, G2310 and G2329.                             | That is 378 modules to catch about 4 that will quit by Thanksgiving 2027. Leakers are spread evenly over the lots.                                                                                                                                                    |

#### 3. How many, and when

For each of the 5,931 modules still out there we fitted a line through its final test Q and its telemetry, took off the 5.9 mV a year that every tight gyro gains from methane, and worked out when the leak fills the getter. 643 are leaking. The chances for each module add up to the totals on page 1. The range covers counting spread and a 2 % error in the getter limits.

(picture)

**Figure 3.** A: running total of gyros that have quit, with and without the 93 swaps. B: share that has quit by time in service.

**Does it work?** We cut the telemetry off at November 8, 2025 and ran the same method on the 4,415 modules then in service. It called 59 failures in the next 12 months. 55 happened, and 51 of them were among the 55 modules it ranked highest. With the getter limits taken from Leg D alone and no field failures, it called 58.

**How firm is it?** The two 2027 numbers are solid, because the back-test covers the same span. The eight-year number extends lines of four years or less, and assumes slow leakers stop at the same limit as the fast ones. Dates for the 426 modules without telemetry rest on two readings and can be months out. By Thanksgiving 2028 the total reaches about 230, so plan for some 125 more failures in the year after next harvest.

#### 4. Spares, and the modules that do not get one

**The shelf.** The bench check passed anything under 2,344 mV, which only shows that a gyro has not died yet. What matters is movement since final test. Sound spares have moved 20 mV or less; the leakers have moved 78 mV or more. Do not ship **EG4-26123** and **EG4-26444** (the "could not repeat" returns, at Q of about 8,600 and 8,900), or **EG4-30785** and **EG4-30916**, which would quit during the 2027 season. The nine stopgaps should all last past Thanksgiving 2027.

**The order.** Earliest expected failure first. Modules 1 to 38 should quit by April 1 if left. For the few on the list without telemetry, phone first and read the AGC before pulling.

**The next 64** (listed on the last page) are expected to lose about 15 by Thanksgiving 2027, most of them in October and November. Rebuilt modules go to them first. If none are ready by April 1: turn on the alarm below, tell those growers now, and put them first in line at Thanksgiving. Another 355 leakers will need a swap later, 113 of them next winter; the other 131 leak slowly enough that most should reach eight years. The 5,288 tight modules need nothing.

**The alarm.** Miguel can push this now. Correct each read for firmware and temperature, then subtract the gyro's final test AGC. **Amber** at a rise of 265 mV (BR‑14) or 690 mV (BR‑12): go to daily reads. **Red** at two reads in a row 30 mV above the module's own line: expect six to nine weeks, less for fast leakers. Every connected module that has quit crossed amber first, by 205 days (median; shortest 36), and no tight gyro has come near it. Have dealers take one AGC read this winter on the 39 likely leakers without telemetry that are not being swapped.

**The free gyros.** As they come, about 30 of the 250 will leak, and nobody can tell which from the shipping data. The soak finds them in a day: read Q, hold the bare gyro in argon at 8 bar absolute for 24 h (the part is rated to 10), read Q again, and reject any rise over 10 mV (about 2 % of Q). Argon is under 1 % of air, so this speeds the leak signal up about 845 times. A leak just slow enough to last eight years would show about 100 mV. Norvane has the pressure vessel and the tester. The method follows from Leg D but has not been run, so prove it first on parts whose behavior is known. Norvane has 18 leakers on hand: the ten "outliers" from Legs A to C and eight from Leg D that still run. Gyros are due the week of January 11; to make April 1, 64 rebuilt modules need to reach dealers in March.

#### 5. What to ask Norvane for instead

1\. **A corrected root cause** (D4): seal leak, then getter exhaustion. With cross-sections of known leakers (the 12 dead Leg D parts will do), and seal overlap measured on die 58 mm and further out. The current check is five sites per wafer.

2\. **The 250 gyros now**, not tied to acceptance, each soak-tested, with lot, wafer, die position and Q before and after.

3\. **A 100 % argon soak** on every gyro shipped to you, including all 2027 parts. Without it, about 11 % of BR‑14 parts will quit within eight years.

4\. **No die from 58 mm outwards** until the seal is fixed. That gives up about 30 % of the die and removes about 80 % of the leakers. It does not replace the soak.

5\. **A full getter.** BR‑14's bond with getter activation restored, shown on known leakers at 8 bar to reach at least the BR‑12 limit of 984 mV. Going back to BR‑12 is not the answer: about 8 % of those quit within eight years.

6\. **Proof.** 300 soaked parts from three lots through a second soak with none moving more than 10 mV. That shows, at 95 % confidence, that fewer than 1 % leak.

7\. **Replacements for the rest.** About 430 soaked gyros beyond your 84 sound spares over the eight years, the 250 being the first of them.

Sign when 1, 3, 5 and 6 are done and 2 and 7 are agreed in writing.

#### 6. What to do, by date

| **When**           | **What**                                                                                                                                                | **Who**                |
|--------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------|
| Now                | Ship spares for modules 1 to 38 first, then 39 to 93. Phone the growers of the 8 modules marked down or likely down. Turn on the alarm and daily reads. | Bobby, dealers, Miguel |
| By December 4      | Return the 8D "received, not accepted" with this report. Ask for the 250 soak-tested gyros now.                                                         | Diane                  |
| December           | Prove the soak on the 18 known leakers from RL-25-188 and as many tight parts from the same legs.                                                       | Norvane                |
| Week of January 11 | Soaked gyros arrive. Rebuild 64 modules, using the ones already pulled.                                                                                 | Norvane, Perry         |
| By April 1         | All 93 swaps done, then the next 64 if rebuilt. Growers without one have been told.                                                                     | Dealers                |
| Thanksgiving 2027  | Second round: the 9 stopgaps, the 113 leakers due next winter, and any of the 64 still waiting.                                                         | Dealers                |

#### 7. The arithmetic, for Norvane's engineers

Failure date = bond date + getter limit / leak rate. Leak rate is the slope of corrected AGC less the methane drift. The limits are maximum-likelihood fits to failures, to modules caught in the final climb, and to survivors that had not yet reached them.

|                                                   | **BR‑12** | **BR‑14** | **Source**                                   |
|---------------------------------------------------|-----------|-----------|----------------------------------------------|
| Getter limit, mean ± part-to-part spread (mV)     | 984 ± 45  | 379 ± 22  | 40 and 32 field modules, 5 and 6 Leg D parts |
| Same limit from Leg D alone (mV)                  | 1,003     | 376       | 11 parts                                     |
| N₂ + O₂ swallowed at failure (mbar in the cavity) | 11.4, 9.9 | 4.0, 4.1  | RH-MAC-26-2207, samples 9 to 12              |
| Leak rate of a leaking gyro, median (mV/yr)       | 161       | 103       | Fleet telemetry                              |
| Methane drift of a tight gyro, median (mV/yr)     | 5.9       | 5.9       | 3,759 modules                                |
| Share of gyros that leak                          | 12 %      | 12 %      | Fleet telemetry                              |

Gas entry is taken as molecular flow, so each gas arrives in proportion to its share of air over the square root of its mass: about 100 parts nitrogen and 25 oxygen to one argon. Damping follows Norvane's own Q table, 1/Q = 16.7 x 10⁻⁶ + 500 x 10⁻⁶ P, with P in mbar of nitrogen equivalent. That reproduces the measured Q of our eight working samples within 5 %.

#### 8. Swap list

Ranks 1 to 84 get a sound spare. Ranks 85 to 93 (shaded) get a stopgap. Dates are when each gyro is expected to quit if left. \* = no telemetry: phone and read AGC first. Dealers and counties are in the workbook.

| **\#** | **Pull**    | **Quits**   | **Send spare** | **\#** | **Pull**    | **Quits** | **Send spare** | **\#** | **Pull**    | **Quits** | **Send spare** |
|--------|-------------|-------------|----------------|--------|-------------|-----------|----------------|--------|-------------|-----------|----------------|
| 1      | EG4-26288\* | likely down | EG4-27151      | 32     | EG4-31658   | 03/12/27  | EG4-28956      | 63     | EG4-22696   | 06/18/27  | EG4-30886      |
| 2      | EG4-27598\* | likely down | EG4-27226      | 33     | EG4-21949   | 03/12/27  | EG4-28957      | 64     | EG4-22695   | 07/06/27  | EG4-30955      |
| 3      | EG4-28627   | down now    | EG4-27292      | 34     | EG4-29700   | 03/12/27  | EG4-28963      | 65     | EG4-25355   | 07/06/27  | EG4-31019      |
| 4      | EG4-30165   | likely down | EG4-27299      | 35     | EG4-30190\* | 03/15/27  | EG4-29114      | 66     | EG4-28412   | 07/08/27  | EG4-31065      |
| 5      | EG4-25970   | likely down | EG4-27312      | 36     | EG4-27456   | 03/20/27  | EG4-29128      | 67     | EG4-23730   | 07/11/27  | EG4-31248      |
| 6      | EG4-24074   | down now    | EG4-27342      | 37     | EG4-29868   | 03/23/27  | EG4-29204      | 68     | EG4-30896   | 07/11/27  | EG4-31275      |
| 7      | EG4-25964   | down now    | EG4-27371      | 38     | EG4-26385   | 03/31/27  | EG4-29429      | 69     | EG4-20744   | 07/14/27  | EG4-31306      |
| 8      | EG4-28042   | likely down | EG4-27372      | 39     | EG4-21801   | 04/08/27  | EG4-29460      | 70     | EG4-29302   | 07/23/27  | EG4-31500      |
| 9      | EG4-26142   | 11/15/26    | EG4-27440      | 40     | EG4-20226   | 04/11/27  | EG4-29458      | 71     | EG4-26325\* | 07/24/27  | EG4-31649      |
| 10     | EG4-25874\* | 11/17/26    | EG4-27468      | 41     | EG4-26837   | 04/12/27  | EG4-29477      | 72     | EG4-24919\* | 07/31/27  | EG4-31733      |
| 11     | EG4-27808   | 11/21/26    | EG4-27471      | 42     | EG4-29887   | 04/13/27  | EG4-29492      | 73     | EG4-31119   | 08/18/27  | EG4-31742      |
| 12     | EG4-25070\* | 12/05/26    | EG4-27554      | 43     | EG4-27482   | 04/20/27  | EG4-29558      | 74     | EG4-29590   | 08/18/27  | EG4-31835      |
| 13     | EG4-30640   | 12/10/26    | EG4-27706      | 44     | EG4-23117   | 04/20/27  | EG4-29560      | 75     | EG4-29861   | 08/19/27  | EG4-31940      |
| 14     | EG4-28393   | 12/17/26    | EG4-27708      | 45     | EG4-25647   | 04/21/27  | EG4-29680      | 76     | EG4-23493   | 08/23/27  | EG4-32013      |
| 15     | EG4-29474   | 12/25/26    | EG4-27778      | 46     | EG4-26938   | 04/24/27  | EG4-29740      | 77     | EG4-22672   | 08/24/27  | EG4-32015      |
| 16     | EG4-27150   | 12/29/26    | EG4-27864      | 47     | EG4-22366   | 04/24/27  | EG4-29829      | 78     | EG4-25999   | 08/27/27  | EG4-32085      |
| 17     | EG4-29395   | 12/30/26    | EG4-28116      | 48     | EG4-28626   | 05/01/27  | EG4-29847      | 79     | EG4-26887   | 08/30/27  | EG4-32113      |
| 18     | EG4-28527   | 12/31/26    | EG4-28121      | 49     | EG4-25030   | 05/05/27  | EG4-29889      | 80     | EG4-23269   | 08/31/27  | EG4-32138      |
| 19     | EG4-24835   | 01/05/27    | EG4-28126      | 50     | EG4-30663   | 05/08/27  | EG4-30069      | 81     | EG4-28601   | 09/06/27  | EG4-32165      |
| 20     | EG4-24073   | 01/12/27    | EG4-28145      | 51     | EG4-28599   | 05/10/27  | EG4-30082      | 82     | EG4-27832   | 09/12/27  | EG4-32193      |
| 21     | EG4-21871\* | 01/16/27    | EG4-28194      | 52     | EG4-27266\* | 05/11/27  | EG4-30188      | 83     | EG4-29870   | 09/14/27  | EG4-32211      |
| 22     | EG4-25050   | 01/19/27    | EG4-28319      | 53     | EG4-29365   | 05/12/27  | EG4-30250      | 84     | EG4-23499   | 09/20/27  | EG4-32237      |
| 23     | EG4-31627   | 01/21/27    | EG4-28342      | 54     | EG4-30269   | 05/17/27  | EG4-30270      | 85     | EG4-27574   | 09/26/27  | EG4-28661      |
| 24     | EG4-28715   | 01/25/27    | EG4-28414      | 55     | EG4-21534   | 05/24/27  | EG4-30369      | 86     | EG4-29200   | 09/29/27  | EG4-28454      |
| 25     | EG4-24767   | 01/26/27    | EG4-28436      | 56     | EG4-24550   | 05/25/27  | EG4-30480      | 87     | EG4-29351   | 10/02/27  | EG4-28524      |
| 26     | EG4-23994   | 01/31/27    | EG4-28480      | 57     | EG4-22516   | 05/29/27  | EG4-30573      | 88     | EG4-28432   | 10/02/27  | EG4-27575      |
| 27     | EG4-24484   | 02/04/27    | EG4-28493      | 58     | EG4-26212   | 05/31/27  | EG4-30637      | 89     | EG4-29821   | 10/09/27  | EG4-30068      |
| 28     | EG4-20216   | 02/18/27    | EG4-28609      | 59     | EG4-25985   | 06/02/27  | EG4-30647      | 90     | EG4-28996   | 10/16/27  | EG4-28704      |
| 29     | EG4-23032   | 02/26/27    | EG4-28787      | 60     | EG4-29479   | 06/07/27  | EG4-30764      | 91     | EG4-27854   | 10/20/27  | EG4-27630      |
| 30     | EG4-29050   | 03/04/27    | EG4-28799      | 61     | EG4-26678   | 06/10/27  | EG4-30820      | 92     | EG4-26843\* | 10/20/27  | EG4-28400      |
| 31     | EG4-30143   | 03/05/27    | EG4-28947      | 62     | EG4-25464   | 06/17/27  | EG4-30846      | 93     | EG4-30106\* | 10/21/27  | EG4-30035      |

**The next 64, in order (ranks 94 to 157), for rebuilt modules:** EG4-32062, EG4-25144, EG4-24517, EG4-28447, EG4-20660, EG4-26430\*, EG4-30740, EG4-29940, EG4-25638, EG4-23227, EG4-30001, EG4-23538, EG4-26171, EG4-28277, EG4-21218, EG4-27128, EG4-21103, EG4-28992, EG4-25243\*, EG4-26597, EG4-22771, EG4-24345, EG4-22499, EG4-21206, EG4-31223, EG4-29034, EG4-24706, EG4-21240, EG4-21580, EG4-24141, EG4-23859, EG4-26029, EG4-24044, EG4-21508, EG4-27758, EG4-21768, EG4-28569, EG4-32143, EG4-26697, EG4-28168, EG4-24151, EG4-25092, EG4-23494, EG4-25925, EG4-28125, EG4-28044\*, EG4-29952, EG4-21380, EG4-30358, EG4-28337, EG4-25498, EG4-27447, EG4-26136, EG4-29111, EG4-26574, EG4-27729, EG4-25287, EG4-27296, EG4-26437, EG4-22100, EG4-23064, EG4-30695, EG4-22751, EG4-21581.

**Basis.** Norvane 8D 26-0417, RL-25-188 readouts, lot history and die genealogy; NV310-PS-006 Rev F; RH-MAC-26-2207; Echeconnee fleet register, telemetry, returns log and shelf count. Getter figures assume molecular flow through the leak. Modules marked Removed in the register are not counted. The workings for every module are in the workbook.
