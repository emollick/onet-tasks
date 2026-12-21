# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Retort2\_calculations.xlsx

[Open the file](output/Retort2_calculations.xlsx) · Excel workbook, 514 KB

**Sheet: Summary**

| Retort 2: VP-26-031, HOLD-26-041 and swollen pouches. Calculations |   |   |
|---|---|---|
| Stroudwater Kettle Company. Data in the folder as of 16 November 2026. Supports the memo of the same date. |   |   |
| Answers |   |   |
| Question | Result | Detail |
| 1. VP-26-031 criteria | 4 met, 3 not | Not met: A1 (D19 too slow to reach temperature), B2 (3.9 min at the scheduled process limits), B3 (HP pouches in the wrong basket). |
| 2. Held batches with F0 under 6.0 | 8 of 45 | The other 37 are at 7.1 or more. F0 alone does not clear them: 28 of the 37 were packed with weak lane 3 seals. |
| 3. Cause of the swells | Leaks: 97 of 98 | Weak lane 3 end seals since the jaw insert change on 29 Sep, plus CT-2 cooling water with no free chlorine. The one other swell, 26292-2A, is an undercook survivor. |
| Also: shipped Retort 1 batches under 6.0 | 3 | 26278-1A, 26294-1B, 26299-1A. Inferred from Retort 2 heating data, not measured in Retort 1. |
| Sheets |   |   |
| Criteria | Each criterion, verdict, number per run |   |
| Batches R2 | The 45 held batches: F0, verdict, swells, seal and water exposure |   |
| Batches R1 | Same calculation for Retort 1 |   |
| Swells | Swells against seals and water; lab samples one by one |   |
| F0 method | Formula, inputs, scheduled process check, sensitivity of the verdicts |   |
| Checks R2 | Batch F0 under the alternative assumptions |   |
| HP results, TD results | Per pouch and per location results from the raw files |   |
| TC corrections | Corrections and the D11 rejection |   |
| Seal QC | Burst strength by day and lane |   |
| ... data | Raw readings as received, with corrected columns alongside |   |
| Blue = input copied from the source files. Black = calculated. The only pasted results are in Checks R2 column I and F0 method row 12 (time-step simulation). |   |   |
| Records missing or not seen: formula revision by batch, shipping status by batch, RT-12 / UT-07 / sealer QC after 30 Oct, any HP study in Retort 1 since 2022. |   |   |

**Sheet: Criteria**

| VP-26-031 Rev 1, section 6: each acceptance criterion |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Numbers are live links to the calculation sheets. Thermocouples corrected per 5.1, F0 per 5.2 (steam on to steam off, no cooling). |   |   |   |   |   |   |   |
| No. | Criterion (short) | Met? | Run 1 | Run 2 | Run 3 | The number behind it | Note |
| A1 | Every usable location at 121.1 °C within 1.0 min of timer start, and stays there | NO | 2.75 | 2.5 | 2.25 | Minutes after timer start when D19, the last location, reached 121.1 °C. Limit 1.0. | D19 is basket 4, bottom, centre. At 1.0 min it was at 120.4, 120.5 and 120.5 °C. All other usable locations made it. |
| A2 | Spread 1.0 °C or less from 3.0 min to steam off | Yes | 0.84 | 0.8 | 0.75 | Largest spread at any scan, °C, corrected, D11 left out. | As logged the spread is about 1.4 °C. That is thermocouple error: D22 reads 0.5 and D19 0.8 high, D08 0.5 low, D11 failed the check. |
| A3 | Come-up 12.0 min or less | Yes | 10.5 | 10.25 | 10.75 | Minutes, steam on to timer start. | Timer starts on the PLC RTD, which reads 0.5 °C high. Going by the TID adds well under a minute; still met. |
| B1 | Three HP runs, 10 or more usable pouches each | Yes | 12 | 11 | 12 | Usable pouches of 12. | Only HP-2 P03 is out (leaked). HP-2 P07 stays in. |
| B2 | SP-HC284 r4 gives the slowest pouch F0 of 6.0 or more | NO | 3.8912 |   |   | F0, min, at the limits of SP-HC284 r4: 35 °C start, 121.1 °C, 21.0 min, 10 min come-up. | Calculated, because the HP runs were started near 60 °C with the setpoint at 123.3, well above the SP limits. Lowest F0 measured in the runs themselves was 8.9. |
| B3 | HP pouches at the slowest TD location | NO | Basket 2 | Basket 2 | Basket 2 | All 36 HP pouches were in basket 2. The slowest location is D19, basket 4. | D08 was picked from uncorrected readings. Pouches at D19 would get about 4 % less F0 than those at a typical location. |
| B4 | HP pouches filled to the SP maximum fill weight (290 g) or more | Yes | 291 | 291 | 291 | Lightest pouch in each run, g. |   |
| 4 of 7 met, 3 not met. Retort 2 does not pass VP-26-031 as it stands. |   |   |   |   |   |   |   |

**Sheet: Batches R2**

| HOLD-26-041: F0 of the slowest pouch in each Retort 2 batch |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F0 = slowest test pouch (HP-2 P07: fh, j on sheet F0 method) put through this batch's own coldest pouch, TID temperature, come-up and cook time. No cooling credited. Requirement 6.0 min. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| F0 of 6.0 or more does not clear a batch. See the last two columns for seal and cooling water exposure. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Batch | Date | Load time | Pouches | Film lot | Max fill g | Coldest pouch °C | Come-up min | PLC avg °C | TID °C | PLC - TID °C | Cook min | Steam header psi | x | F0 slowest pouch, min | F0 6.0 or more? |
| 26264-2A | 2026-09-21 | 07:25 | 1920 | FL-2217 | 286 | 39.8 | 10.7 | 121.72 | 121.2 | 0.52 | 21.2 | 84 | 0.3939 | 4.5484 | NO |
| 26264-2B | 2026-09-21 | 12:59 | 1920 | FL-2217 | 285 | 58.3 | 10.4 | 122.52 | 122 | 0.52 | 22.9 | 105 | 0.2395 | 8.2703 | Yes |
| 26265-2A | 2026-09-22 | 07:15 | 1920 | FL-2217 | 288 | 55 | 10.6 | 122.26 | 121.8 | 0.46 | 22.9 | 99 | 0.2478 | 7.7025 | Yes |
| 26265-2B | 2026-09-22 | 12:34 | 1920 | FL-2217 | 284 | 59.8 | 10.7 | 122.52 | 122 | 0.52 | 22.2 | 98 | 0.2564 | 7.8619 | Yes |
| 26266-2A | 2026-09-23 | 07:18 | 1920 | FL-2217 | 286 | 61 | 9.7 | 122.58 | 122.1 | 0.48 | 22.4 | 103 | 0.2609 | 7.9394 | Yes |
| 26267-2A | 2026-09-24 | 07:24 | 1824 | FL-2217 | 284 | 59.6 | 10 | 122.36 | 121.9 | 0.46 | 22.6 | 103 | 0.2525 | 7.7724 | Yes |
| 26267-2B | 2026-09-24 | 12:51 | 1920 | FL-2217 | 286 | 53 | 10.3 | 122.46 | 122 | 0.46 | 22.9 | 104 | 0.2612 | 7.7526 | Yes |
| 26268-2A | 2026-09-25 | 07:12 | 1920 | FL-2217 | 289 | 59.4 | 10.6 | 122.58 | 122.1 | 0.48 | 23.1 | 99 | 0.2253 | 8.8449 | Yes |
| 26268-2B | 2026-09-25 | 13:20 | 1896 | FL-2217 | 289 | 57.8 | 10.4 | 121.7 | 121.2 | 0.5 | 21.3 | 86 | 0.3081 | 5.6548 | NO |
| 26271-2A | 2026-09-28 | 07:32 | 1896 | FL-2240 | 287 | 38.2 | 10.6 | 122.4 | 121.9 | 0.5 | 24.6 | 102 | 0.2364 | 8.1588 | Yes |
| 26271-2B | 2026-09-28 | 13:20 | 1920 | FL-2240 | 290 | 59.4 | 10.3 | 122.82 | 122.3 | 0.52 | 21.8 | 104 | 0.284 | 7.7823 | Yes |
| 26272-2A | 2026-09-29 | 06:54 | 1920 | FL-2240 | 284 | 58.6 | 9.7 | 122.4 | 121.9 | 0.5 | 22.3 | 102 | 0.2747 | 7.2871 | Yes |
| 26273-2A | 2026-09-30 | 07:46 | 1920 | FL-2240 | 285 | 52.8 | 10 | 122.62 | 122.1 | 0.52 | 22.2 | 98 | 0.2995 | 7.1214 | Yes |
| 26274-2A | 2026-10-01 | 07:17 | 1920 | FL-2240 | 286 | 55.9 | 10.4 | 122.28 | 121.8 | 0.48 | 23.1 | 101 | 0.24 | 7.8872 | Yes |
| 26275-2A | 2026-10-02 | 07:47 | 1920 | FL-2240 | 286 | 44.6 | 9.8 | 122.76 | 122.3 | 0.46 | 23.5 | 100 | 0.2763 | 7.9537 | Yes |
| 26278-2A | 2026-10-05 | 07:49 | 1920 | FL-2240 | 287 | 37.6 | 10.7 | 122.08 | 121.6 | 0.48 | 21 | 86 | 0.4198 | 4.6913 | NO |
| 26279-2A | 2026-10-06 | 06:53 | 1440 | FL-2240 | 289 | 58.1 | 10.3 | 122.4 | 121.9 | 0.5 | 22.6 | 102 | 0.2534 | 7.7515 | Yes |
| 26279-2B | 2026-10-06 | 13:27 | 1920 | FL-2240 | 287 | 58.6 | 10.4 | 122.68 | 122.2 | 0.48 | 22.7 | 100 | 0.2469 | 8.468 | Yes |
| 26280-2A | 2026-10-07 | 07:46 | 1920 | FL-2240 | 289 | 59.9 | 10.5 | 122.68 | 122.2 | 0.48 | 22.7 | 99 | 0.2403 | 8.6404 | Yes |
| 26281-2A | 2026-10-08 | 07:07 | 1920 | FL-2240 | 285 | 50.4 | 10.7 | 121.78 | 121.3 | 0.48 | 21.1 | 90 | 0.3487 | 5.2046 | NO |
| 26281-2B | 2026-10-08 | 13:16 | 1920 | FL-2240 | 290 | 57.2 | 10.6 | 122.6 | 122.1 | 0.5 | 22 | 104 | 0.2781 | 7.5563 | Yes |
| 26282-2A | 2026-10-09 | 07:47 | 1920 | FL-2240 | 288 | 54.6 | 9.7 | 122.4 | 121.9 | 0.5 | 23.1 | 100 | 0.2569 | 7.6722 | Yes |
| 26286-2A | 2026-10-13 | 07:40 | 1920 | FL-2240 | 285 | 56.9 | 10.5 | 122.42 | 121.9 | 0.52 | 22.6 | 101 | 0.2547 | 7.7215 | Yes |
| 26287-2A | 2026-10-14 | 07:22 | 1920 | FL-2240 | 286 | 57.5 | 10.5 | 122.54 | 122 | 0.54 | 22.9 | 101 | 0.2409 | 8.2356 | Yes |
| 26287-2B | 2026-10-14 | 12:32 | 1920 | FL-2240 | 290 | 58.6 | 9.8 | 121.88 | 121.4 | 0.48 | 25.5 | 85 | 0.1621 | 9.3451 | Yes |
| 26288-2A | 2026-10-15 | 07:36 | 1920 | FL-2240 | 287 | 54.2 | 10.6 | 122.74 | 122.2 | 0.54 | 22.6 | 105 | 0.2647 | 8.0358 | Yes |
| 26288-2B | 2026-10-15 | 12:42 | 1920 | FL-2240 | 287 | 60.7 | 10.8 | 122.44 | 121.9 | 0.54 | 22 | 101 | 0.2588 | 7.6301 | Yes |
| 26289-2A | 2026-10-16 | 07:05 | 1920 | FL-2240 | 290 | 54.3 | 10.3 | 122.4 | 121.9 | 0.5 | 22.7 | 104 | 0.2642 | 7.5094 | Yes |
| 26289-2B | 2026-10-16 | 12:31 | 1920 | FL-2240 | 290 | 58.6 | 10 | 122.42 | 121.9 | 0.52 | 22.9 | 99 | 0.2445 | 7.9606 | Yes |
| 26292-2A | 2026-10-19 | 07:15 | 1920 | FL-2240 | 289 | 36.4 | 9.9 | 121.58 | 121.1 | 0.48 | 21 | 84 | 0.4467 | 3.9296 | NO |
| 26292-2B | 2026-10-19 | 13:05 | 1920 | FL-2240 | 290 | 54.9 | 10.1 | 122.84 | 122.3 | 0.54 | 22.8 | 104 | 0.2628 | 8.2688 | Yes |
| 26293-2A | 2026-10-20 | 07:43 | 1920 | FL-2240 | 290 | 57.3 | 10.7 | 122.44 | 121.9 | 0.54 | 22.6 | 101 | 0.2498 | 7.8359 | Yes |
| 26293-2B | 2026-10-20 | 13:08 | 1920 | FL-2240 | 289 | 56.2 | 10.6 | 121.82 | 121.3 | 0.52 | 21.2 | 87 | 0.3172 | 5.6478 | NO |
| 26294-2A | 2026-10-21 | 07:27 | 1920 | FL-2240 | 287 | 60.9 | 10.1 | 122.6 | 122.1 | 0.5 | 22.2 | 104 | 0.2627 | 7.8985 | Yes |
| 26295-2A | 2026-10-22 | 06:59 | 1920 | FL-2240 | 287 | 54.9 | 9.6 | 122.8 | 122.3 | 0.5 | 23.2 | 101 | 0.2549 | 8.4622 | Yes |
| 26295-2B | 2026-10-22 | 13:12 | 1920 | FL-2240 | 288 | 54.5 | 9.9 | 122.42 | 121.9 | 0.52 | 22.8 | 102 | 0.2664 | 7.4637 | Yes |
| 26296-2A | 2026-10-23 | 06:54 | 1920 | FL-2240 | 286 | 58.5 | 10.2 | 122.84 | 122.3 | 0.54 | 21.9 | 98 | 0.2854 | 7.752 | Yes |
| 26299-2A | 2026-10-26 | 07:18 | 1920 | FL-2240 | 290 | 41.5 | 9.9 | 122.92 | 122.4 | 0.52 | 23.4 | 100 | 0.2904 | 7.8242 | Yes |
| 26299-2B | 2026-10-26 | 13:09 | 1896 | FL-2240 | 287 | 61.4 | 10.5 | 122.56 | 122.1 | 0.46 | 22.6 | 105 | 0.2379 | 8.5055 | Yes |
| 26300-2A | 2026-10-27 | 07:22 | 1920 | FL-2240 | 284 | 55.8 | 10.3 | 122.48 | 122 | 0.48 | 23.2 | 103 | 0.2388 | 8.2877 | Yes |
| 26300-2B | 2026-10-27 | 13:09 | 1920 | FL-2240 | 289 | 47.2 | 10.1 | 121.66 | 121.2 | 0.46 | 21.3 | 87 | 0.367 | 4.8579 | NO |
| 26301-2A | 2026-10-28 | 07:28 | 1920 | FL-2240 | 289 | 60.2 | 10.3 | 122.46 | 122 | 0.46 | 22.8 | 98 | 0.2377 | 8.3157 | Yes |
| 26302-2A | 2026-10-29 | 07:12 | 1920 | FL-2240 | 289 | 58.9 | 10.4 | 121.64 | 121.1 | 0.54 | 21.4 | 89 | 0.2975 | 5.688 | NO |
| 26302-2B | 2026-10-29 | 13:11 | 1920 | FL-2240 | 284 | 54.1 | 10.5 | 122.54 | 122 | 0.54 | 22.2 | 101 | 0.2837 | 7.2693 | Yes |
| 26303-2A | 2026-10-30 | 07:26 | 1920 | FL-2240 | 285 | 55.8 | 10 | 122.38 | 121.9 | 0.48 | 22.8 | 98 | 0.2595 | 7.6148 | Yes |
| Totals |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Batches |   |   | 45 |   |   |   |   |   |   |   |   |   |   |   |   |
| F0 under 6.0 |   |   | 8 |   |   |   |   |   |   |   |   |   |   |   |   |
| F0 6.0 or more |   |   | 37 |   |   |   |   |   |   |   |   |   |   |   |   |
| Pouches on hold |   |   | 85752 |   |   |   |   |   |   |   |   |   |   |   |   |
| Neither problem found |   |   | 9 |   |   |   |   |   |   |   |   |   |   |   |   |
| F0 6.0 or more but weak lane 3 seals |   |   | 28 |   |   |   |   |   |   |   |   |   |   |   |   |
| Swells |   |   | 98 |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Batches R1**

| Retort 1 HC-284 batches, same calculation (not asked for, but product has shipped) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ASSUMES today's product heats in Retort 1 as it did in the Retort 2 study (same maker, basket, rack, product). No heat penetration has been run in Retort 1 since 2022 (HP-22-07, formula rev C). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CC-284 batches are listed but not assessed: no heating data or scheduled process for CC-284 in the folder. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Batch | Date | Load time | Product | Pouches | Max fill g | Coldest pouch °C | Come-up min | PLC avg °C | TID °C | Cook min | Steam header psi | x | F0 slowest pouch, min (if it heats as in the Retort 2 study) | F0 6.0 or more? | F0 with the 2022 heating rate (rev C) |
| 26264-1A | 2026-09-21 | 07:18 | HC-284 | 1920 | 287 | 58.8 | 9.7 | 121.83 | 121.9 | 22.9 | 100 | 0.2487 | 7.8608 | Yes | 10.9026 |
| 26264-1B | 2026-09-21 | 12:56 | HC-284 | 1920 | 290 | 56 | 10.7 | 122.01 | 122.1 | 22.8 | 98 | 0.2475 | 8.261 | Yes | 11.502 |
| 26265-1A | 2026-09-22 | 07:36 | HC-284 | 1920 | 287 | 56.3 | 9.7 | 121.99 | 122 | 23.1 | 98 | 0.2508 | 7.9942 | Yes | 11.1432 |
| 26265-1B | 2026-09-22 | 12:44 | HC-284 | 1920 | 287 | 53.2 | 10.2 | 121.79 | 121.8 | 22.6 | 101 | 0.2743 | 7.1288 | Yes | 10.1015 |
| 26266-1A | 2026-09-23 | 07:47 | HC-284 | 1920 | 285 | 55 | 10.2 | 122.19 | 122.2 | 23 | 102 | 0.252 | 8.3401 | Yes | 11.6584 |
| 26266-1B | 2026-09-23 | 12:42 | HC-284 | 1824 | 285 | 54.4 | 10.1 | 122.01 | 122.1 | 22.9 | 101 | 0.2598 | 7.9668 | Yes | 11.1897 |
| 26267-1A | 2026-09-24 | 07:36 | HC-284 | 1896 | 286 | 60.4 | 10.5 | 121.81 | 121.9 | 22.5 | 105 | 0.2449 | 7.9511 | Yes | 10.979 |
| 26267-1B | 2026-09-24 | 12:27 | HC-284 | 1896 | 287 | 61.5 | 10 | 122.27 | 122.3 | 22.1 | 98 | 0.267 | 8.1684 | Yes | 11.3927 |
| 26268-1A | 2026-09-25 | 07:36 | CC-284 | 1920 | 286 | 60.8 | 10.5 | 121.85 | 121.9 | 22.3 | 102 |   |   | not assessed |   |
| 26268-1B | 2026-09-25 | 13:09 | CC-284 | 1920 | 284 | 52.1 | 10.2 | 122.03 | 122.1 | 22.1 | 105 |   |   | not assessed |   |
| 26271-1A | 2026-09-28 | 06:58 | HC-284 | 1920 | 287 | 37.5 | 10 | 121.63 | 121.7 | 25 | 102 | 0.2323 | 7.8922 | Yes | 11.1465 |
| 26271-1B | 2026-09-28 | 12:29 | HC-284 | 1824 | 286 | 58.5 | 10.5 | 121.97 | 122 | 21.9 | 102 | 0.2784 | 7.3788 | Yes | 10.3952 |
| 26271-1C | 2026-09-28 | 15:23 | HC-284 | 1920 | 284 | 59.7 | 10.5 | 122.23 | 122.3 | 23.1 | 98 | 0.2264 | 9.228 | Yes | 12.6399 |
| 26272-1A | 2026-09-29 | 07:39 | HC-284 | 1920 | 289 | 53.2 | 10.4 | 122.11 | 122.2 | 22.9 | 100 | 0.2595 | 8.1596 | Yes | 11.4803 |
| 26272-1B | 2026-09-29 | 12:32 | HC-284 | 1920 | 289 | 61.7 | 9.8 | 122.03 | 122.1 | 23 | 103 | 0.2327 | 8.6417 | Yes | 11.8368 |
| 26272-1C | 2026-09-29 | 15:29 | HC-284 | 1920 | 284 | 56.7 | 10.4 | 122.01 | 122.1 | 22.6 | 100 | 0.258 | 8.0072 | Yes | 11.1983 |
| 26273-1A | 2026-09-30 | 07:29 | HC-284 | 1920 | 289 | 54.6 | 10.1 | 121.97 | 122 | 22.8 | 105 | 0.2628 | 7.7169 | Yes | 10.8511 |
| 26273-1B | 2026-09-30 | 12:23 | HC-284 | 1920 | 286 | 55.9 | 10.4 | 122.19 | 122.2 | 22.3 | 100 | 0.2745 | 7.8134 | Yes | 11.0342 |
| 26274-1A | 2026-10-01 | 07:22 | HC-284 | 1920 | 287 | 56 | 10.3 | 122.05 | 122.1 | 22.2 | 100 | 0.2799 | 7.518 | Yes | 10.643 |
| 26274-1B | 2026-10-01 | 12:18 | CC-284 | 1440 | 287 | 57.9 | 10.3 | 121.81 | 121.9 | 22.1 | 101 |   |   | not assessed |   |
| 26275-1A | 2026-10-02 | 07:13 | HC-284 | 1920 | 287 | 60.8 | 9.7 | 121.93 | 122 | 22.3 | 101 | 0.2656 | 7.6544 | Yes | 10.6754 |
| 26275-1B | 2026-10-02 | 12:50 | CC-284 | 1920 | 288 | 56.7 | 10.4 | 122.17 | 122.2 | 22 | 105 |   |   | not assessed |   |
| 26278-1A | 2026-10-05 | 07:44 | HC-284 | 1896 | 289 | 36.9 | 10.6 | 121.13 | 121.2 | 21.1 | 89 | 0.4174 | 4.3026 | NO | 6.6842 |
| 26278-1B | 2026-10-05 | 13:04 | HC-284 | 1440 | 288 | 60.5 | 10.6 | 121.93 | 122 | 22.5 | 104 | 0.2433 | 8.1768 | Yes | 11.2811 |
| 26279-1A | 2026-10-06 | 07:02 | CC-284 | 1920 | 289 | 55 | 9.8 | 122.19 | 122.2 | 22.2 | 100 |   |   | not assessed |   |
| 26279-1B | 2026-10-06 | 13:19 | HC-284 | 1920 | 289 | 52.5 | 10.4 | 122.27 | 122.3 | 22.9 | 105 | 0.2625 | 8.2767 | Yes | 11.6766 |
| 26280-1A | 2026-10-07 | 07:32 | HC-284 | 1440 | 287 | 60.1 | 9.8 | 122.19 | 122.2 | 23.2 | 105 | 0.2317 | 8.8704 | Yes | 12.1754 |
| 26280-1B | 2026-10-07 | 12:57 | HC-284 | 1920 | 286 | 59.9 | 9.8 | 122.19 | 122.2 | 21.9 | 105 | 0.2863 | 7.5565 | Yes | 10.6658 |
| 26281-1A | 2026-10-08 | 07:24 | HC-284 | 1920 | 288 | 56.9 | 10.2 | 121.81 | 121.9 | 22.5 | 98 | 0.2641 | 7.5118 | Yes | 10.532 |
| 26281-1B | 2026-10-08 | 13:17 | HC-284 | 1920 | 288 | 53.5 | 10 | 122.09 | 122.1 | 22.3 | 101 | 0.2917 | 7.2744 | Yes | 10.3986 |
| 26282-1A | 2026-10-09 | 07:27 | HC-284 | 1920 | 287 | 53.7 | 9.8 | 122.25 | 122.3 | 22.8 | 101 | 0.2729 | 8.0307 | Yes | 11.3714 |
| 26282-1B | 2026-10-09 | 12:54 | HC-284 | 1920 | 290 | 52.9 | 10.6 | 122.13 | 122.2 | 22.6 | 100 | 0.2698 | 7.9193 | Yes | 11.2068 |
| 26286-1A | 2026-10-13 | 07:44 | HC-284 | 1920 | 284 | 53.3 | 9.8 | 121.77 | 121.8 | 22.9 | 101 | 0.2682 | 7.2552 | Yes | 10.2468 |
| 26286-1B | 2026-10-13 | 12:22 | HC-284 | 1920 | 289 | 59 | 10.6 | 121.99 | 122 | 22.1 | 103 | 0.2657 | 7.6518 | Yes | 10.7034 |
| 26286-1C | 2026-10-13 | 15:32 | HC-284 | 1920 | 284 | 55.4 | 10.3 | 121.75 | 121.8 | 22.7 | 105 | 0.2596 | 7.4395 | Yes | 10.4281 |
| 26287-1A | 2026-10-14 | 06:54 | HC-284 | 1920 | 289 | 59.6 | 10.8 | 122.29 | 122.3 | 22.2 | 99 | 0.2568 | 8.4161 | Yes | 11.7138 |
| 26287-1B | 2026-10-14 | 12:39 | CC-284 | 1920 | 285 | 59 | 10.7 | 122.17 | 122.2 | 22.7 | 100 |   |   | not assessed |   |
| 26287-1C | 2026-10-14 | 15:27 | CC-284 | 1920 | 288 | 56.2 | 10.5 | 121.97 | 122 | 22.6 | 98 |   |   | not assessed |   |
| 26288-1A | 2026-10-15 | 07:12 | HC-284 | 1920 | 290 | 61.2 | 10.7 | 122.15 | 122.2 | 22.8 | 99 | 0.2284 | 8.962 | Yes | 12.2591 |
| 26288-1B | 2026-10-15 | 13:01 | CC-284 | 1920 | 284 | 57.5 | 10.8 | 121.83 | 121.9 | 22.1 | 105 |   |   | not assessed |   |
| 26289-1A | 2026-10-16 | 07:07 | HC-284 | 1920 | 288 | 60.7 | 10.5 | 121.97 | 122 | 21.9 | 98 | 0.2688 | 7.5846 | Yes | 10.5964 |
| 26289-1B | 2026-10-16 | 12:18 | HC-284 | 1920 | 285 | 59.1 | 10 | 121.93 | 122 | 22.7 | 100 | 0.2509 | 7.9919 | Yes | 11.0936 |
| 26292-1A | 2026-10-19 | 07:16 | CC-284 | 1440 | 284 | 53.2 | 10.5 | 122.03 | 122.1 | 22.3 | 99 |   |   | not assessed |   |
| 26292-1B | 2026-10-19 | 13:22 | CC-284 | 1920 | 287 | 57.8 | 10.1 | 121.85 | 121.9 | 22.3 | 104 |   |   | not assessed |   |
| 26292-1C | 2026-10-19 | 15:01 | HC-284 | 1920 | 286 | 59.9 | 9.9 | 122.15 | 122.2 | 22.7 | 98 | 0.2502 | 8.3864 | Yes | 11.626 |
| 26293-1A | 2026-10-20 | 07:05 | HC-284 | 1824 | 289 | 59 | 10.5 | 122.25 | 122.3 | 22.6 | 101 | 0.2481 | 8.6359 | Yes | 11.9774 |
| 26293-1B | 2026-10-20 | 13:23 | CC-284 | 1920 | 286 | 59.8 | 10.6 | 121.77 | 121.8 | 23 | 105 |   |   | not assessed |   |
| 26293-1C | 2026-10-20 | 15:39 | HC-284 | 1920 | 288 | 52.5 | 10.4 | 122.13 | 122.2 | 23.1 | 102 | 0.2538 | 8.2962 | Yes | 11.6493 |
| 26294-1A | 2026-10-21 | 07:38 | CC-284 | 1920 | 287 | 60.5 | 9.7 | 122.27 | 122.3 | 22 | 100 |   |   | not assessed |   |
| 26294-1B | 2026-10-21 | 12:28 | HC-284 | 1920 | 284 | 55.3 | 10.6 | 121.11 | 121.2 | 21.2 | 90 | 0.3211 | 5.4626 | NO | 7.8861 |
| 26294-1C | 2026-10-21 | 15:04 | CC-284 | 1920 | 287 | 60.5 | 10.7 | 122.03 | 122.1 | 22.7 | 104 |   |   | not assessed |   |
| 26295-1A | 2026-10-22 | 06:56 | HC-284 | 1920 | 289 | 57.4 | 10.2 | 121.89 | 121.9 | 22.7 | 99 | 0.2538 | 7.7421 | Yes | 10.7895 |
| 26295-1B | 2026-10-22 | 13:14 | HC-284 | 1920 | 286 | 59.2 | 9.6 | 122.25 | 122.3 | 22.3 | 101 | 0.2757 | 7.9679 | Yes | 11.2028 |
| 26295-1C | 2026-10-22 | 15:16 | HC-284 | 1920 | 284 | 60.4 | 10.6 | 121.75 | 121.8 | 22.2 | 101 | 0.2548 | 7.5433 | Yes | 10.4672 |
| 26296-1A | 2026-10-23 | 07:12 | HC-284 | 1920 | 289 | 59.1 | 10.2 | 122.13 | 122.2 | 22.3 | 103 | 0.2648 | 8.0343 | Yes | 11.2349 |
| 26296-1B | 2026-10-23 | 13:23 | CC-284 | 1440 | 289 | 60.8 | 10.8 | 121.77 | 121.8 | 23.1 | 105 |   |   | not assessed |   |

… (24 more rows and more columns in the original file)

**Sheet: Swells**

| What is making the pouches swell |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Counts are live from the incubation data sheet. |   |   |   |   |   |   |   |   |   |
| Lane 3, 35 °C incubation | Batches | Batches with lane 3 swells | Lane 3 pouches incubated | Lane 3 swells | Swells per 1,000 | Reading |   |   |   |
| Retort 2, old jaw (to 28 Sep), free chlorine 0.5 ppm or more | 6 | 0 | 1200 | 0 | 0 | Good seals, clean water |   |   |   |
| Retort 2, old jaw (to 28 Sep), free chlorine 0.15 ppm or less | 5 | 0 | 1000 | 0 | 0 | Good seals keep dirty water out |   |   |   |
| Retort 2, new jaw insert, free chlorine 0.5 ppm or more | 16 | 1 | 3200 | 1 | 0.3125 | Weak seals, clean water: almost none |   |   |   |
| Retort 2, new jaw insert, free chlorine 0.15 ppm or less | 18 | 18 | 3600 | 94 | 26.1111 | Weak seals AND dirty water: every batch swells |   |   |   |
| Retort 1 (city water), old jaw | 13 | 0 | 1300 | 0 | 0 | Good seals, clean water |   |   |   |
| Retort 1 (city water), new jaw insert | 57 | 1 | 5700 | 1 | 0.1754 | Weak seals, clean water: one leaker (sample 14) |   |   |   |
| All swells by lane | Lane 1 | Lane 2 | Lane 3 | Lane 4 | Total | Reading |   |   |   |
| Retort 2 swells | 1 | 1 | 95 | 1 | 98 | Lanes share the same cook. Undercooking would not pick lane 3. |   |   |   |
| Retort 1 swells | 0 | 0 | 1 | 0 | 1 | Same lane, same sealer. |   |   |   |
| Retort 2 pouches incubated | 9000 | 9000 | 9000 | 9000 | 36000 |   |   |   |   |
| Retort 1 pouches incubated | 7000 | 7000 | 7000 | 7000 | 28000 |   |   |   |   |
| Lab sample (BCA-26-11873) | Batch | Lane | Form | Dye test | Burst psi | Direct smear and culture | 35 °C aerobic / anaerobic; 55 °C | Batch F0 | What it points to |
| 01 | 26273-2A | 3 | swell | pos | 18.3 | Gram + cocci, Gram - short rods | growth / growth; none | 7.1214 | Leak after the cook |
| 02 | 26274-2A | 3 | swell | pos | 15.2 | Gram - short rods, yeast | growth / growth; none | 7.8872 | Leak after the cook |
| 03 | 26280-2A | 3 | swell | pos | 15.8 | Gram + cocci, yeast | growth / growth; none | 8.6404 | Leak after the cook |
| 04 | 26292-2A | 1 | swell | neg | 28.3 | Gram + rods, subterminal spores, one colony type. Putrid, pH 5.9 | no / growth; none | 3.9296 | UNDERCOOK. Pure anaerobic spore former, sound strong seal, lowest F0 of the 45. C. botulinum not ruled out, toxin not tested. |
| 05 | 26281-2A | 3 | swell | neg | 13.8 | Gram + cocci in chains, Gram - rods | growth / growth; none | 5.2046 | Leak. Dye negative, but weak seal and mixed organisms that cannot survive a cook. |
| 06 | 26281-2B | 3 | swell | pos | 19.5 | Gram - rods, Gram + cocci, Gram + rods with some spores | growth / growth; none | 7.5563 | Leak. Spore-bearing rods seen among the mix; came in with the rest, most likely. |
| 07 | 26282-2A | 2 | swell | pos | 17.8 | Gram + cocci, Gram - short rods | growth / growth; none | 7.6722 | Leak after the cook |
| 08 | 26286-2A | 3 | swell | pos | 14.9 | Gram - short rods, Gram + cocci | growth / growth; none | 7.7215 | Leak after the cook |
| 09 | 26287-2A | 3 | swell | pos | 19.3 | Gram + cocci, Gram - short rods, yeast | growth / growth; none | 8.2356 | Leak after the cook |
| 10 | 26294-2A | 3 | swell | neg | 21.2 | Gram - rods, yeast | growth / growth; none | 7.8985 | Leak. Dye negative, but mixed organisms that cannot survive a cook. |
| 11 | 26295-2B | 4 | swell | pos | 16.9 | Gram - short rods, yeast | growth / growth; none | 7.4637 | Leak after the cook |
| 12 | 26295-2A | 3 | swell | pos | 15.9 | Gram + cocci, Gram - short rods | growth / growth; none | 8.4622 | Leak after the cook |
| 13 | 26295-2B | 3 | swell | pos | 17.6 | Gram + cocci in clusters, Gram - rods | growth / growth; none | 7.4637 | Leak after the cook |
| 14 | 26282-1B | 3 | swell | pos | 18.1 | Gram + cocci, Gram - rods | growth / growth; none | 7.9193 | Leak after the cook |
| 15 | 26268-2A | 2 | flat | neg | 27.6 | Gram + rods, terminal spores, one colony type | no / no; growth | 8.8449 | Not a swell. Heat-loving spore former, grew only at 55 °C. Matters only for hot storage. |
| 16 | 26288-2A | 4 | flat | neg | 28.8 | Gram + rods, terminal spores, one colony type | no / no; growth | 8.0358 | Not a swell. Heat-loving spore former, grew only at 55 °C. Matters only for hot storage. |
| 17 | 26281-2B | 1 | normal | neg | 27.1 | none seen | no / no; none | 7.5563 | Normal control |
| 18 | 26282-1A | 2 | normal | neg | 28 | none seen | no / no; none | 8.0307 | Normal control |
| Cooling water (lab, 5 Nov): CT-2 return 38,000 CFU/mL at 35 °C, Gram - short rods, Gram + cocci, yeast. Retort 1 city water under 10 CFU/mL, none seen. |   |   |   |   |   |   |   |   |   |
| 85 of the 99 swells were not sent to the lab. All 85 are lane 3 and follow the same date and chlorine pattern. |   |   |   |   |   |   |   |   |   |

**Sheet: F0 method**

| How F0 was calculated, and how well the method holds up |   |   |   |   |   |
|---|---|---|---|---|---|
| Slowest pouch used for every batch | fh min | j |   |   | Source |
| HP-2 P07, slowest of 35 usable pouches (USED) | 14.3615 | 1.2932 |   |   | HP results |
| HP-1 P09, next slowest (check only) | 13.9444 | 1.2625 |   |   | What you get if P07 is dropped, as on the field summary tab |
| HP-22-07, Retort 1, March 2022, formula rev C (check only) | 12.1 | 1.3 |   |   | SP-HC284 r4, Basis |
| F0 at the SP-HC284 r4 limits | Initial temp °C | Temp °C | Cook min | Come-up min | Result |
| 2022 pouch. SP-HC284 r4 prints 6.1 | 35 | 121.1 | 21 | 10 | 6.1544 |
| Slowest pouch today, HP-2 P07. This is criterion B2 | 35 | 121.1 | 21 | 10 | 3.8912 |
| If P07 is dropped, HP-1 P09 | 35 | 121.1 | 21 | 10 | 4.3549 |
| Second method: HP-2 P07 sitting at D19, with the lag D19 showed in TD | 35 | 121.1 | 21 | 10 | 4.16 |
| Do the Retort 2 verdicts depend on the assumptions? | Batches under 6.0 | Highest under 6.0 | Lowest at or over 6.0 | Verdicts that change | Comment |
| Base case: HP-2 P07, TID temperature | 8 | 5.688 | 7.1214 | 0 | Used in the memo. |
| PLC average minus 0.50 °C instead of the TID reading | 8 | 5.7376 | 7.1525 | 0 | TID is read to 0.1 °C at mid-cook. The PLC average corrected for its offset gives the same answer. |
| HP-2 P07 sitting at D19 (second method) | 8 | 5.1 | 6.59 | 0 | Adds the D19 lag. The three batches at 5.6-5.7 move to about 5.1. Nothing that passed drops below 6.0. |
| P07 dropped as an outlier | 5 | 5.7266 | 6.1754 | 3 | Three batches move from 5.6-5.7 to 6.2. Not used: no fault was found with P07. |
| PLC average as recorded, not corrected | 5 | 5.7781 | 6.3035 | 3 | Three batches move from 5.6-5.7 to 6.3-6.4. Not used: the control RTD reads 0.5 °C high. |
| Notes on method |   |   |   |   |   |
| Formula method (used). Straight-line heating, same method as SP-HC284: T = RT - j (RT - IT) 10^(-tB/fh), with tB = cook time + 0.42 x come-up. F0 = time integral of 10^((T - 121.1)/10), z = 10 °C, stopped at steam off. |   |   |   |   |   |
| In the sheets the integral is written in closed form: F0 = 10^((RT-121.1)/10) x fh/ln10 x E1(x), x = (ln10/10) j (RT-IT) 10^(-tB/fh). E1 is the exponential integral, as an 8-term series. |   |   |   |   |   |
| It gives the measured F0 of all 35 usable HP pouches to within 0.3 %, and gives 6.15 for the 2022 pouch where SP-HC284 r4 prints 6.1. |   |   |   |   |   |
| Second method (check). Time-step simulation: the pouch follows the water temperature with a lag, fitted to HP-2 P07 (fh 14.45, j 1.25, fit error 0.07 °C). Water at D19 follows the mean D19 offset from the TID in TD-1 to TD-3. Run outside this workbook; results pasted as values in Checks R2, column … |   |   |   |   |   |
| Temperature. TID, not PLC. On Retort 2 the PLC control RTD reads 0.50 °C higher than the TID in all 45 batches (0.46 to 0.54). The TID passed both comparison checks (0.00 and -0.01 °C), and corrected HP water thermocouples agree with it. On Retort 1 the two agree within 0.1 °C. |   |   |   |   |   |
| The Retort 2 timer starts when the PLC RTD reads 121.1, which is 120.6 on the TID. |   |   |   |   |   |
| Limit of the method: P07 is the slowest of 35 pouches tested, not of the 1,920 in a batch. It was never tested at D19. Temperatures are single mid-cook TID readings. |   |   |   |   |   |
| Initial temperature: the coldest pouch recorded on RT-12 is combined with the slowest-heating pouch. That is the cautious combination. |   |   |   |   |   |

**Sheet: Checks R2**

| Retort 2 batches: does the 6.0 verdict change if the assumptions change? |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Same 45 batches, recalculated under alternatives. Summary of the counts is on sheet F0 method. |   |   |   |   |   |   |   |   |
| Batch | Base: P07, TID | x: PLC - 0.50 | F0: PLC - 0.50 | x: P07 dropped | F0: P07 dropped (P09) | x: PLC as recorded | F0: PLC as recorded | F0: P07 at D19, second method (pasted values) |
| 26264-2A | 4.5484 | 0.394 | 4.5683 | 0.34 | 5.0491 | 0.3965 | 5.0961 | 4.66 |
| 26264-2B | 8.2703 | 0.2396 | 8.3066 | 0.2052 | 8.9542 | 0.2415 | 9.267 | 7.47 |
| 26265-2A | 7.7025 | 0.2477 | 7.6353 | 0.2122 | 8.3569 | 0.2495 | 8.5196 | 7.11 |
| 26265-2B | 7.8619 | 0.2565 | 7.8963 | 0.2203 | 8.5268 | 0.2586 | 8.8062 | 6.95 |
| 26266-2A | 7.9394 | 0.2609 | 7.9049 | 0.2244 | 8.6126 | 0.263 | 8.8144 | 7.06 |
| 26267-2A | 7.7724 | 0.2524 | 7.7049 | 0.2168 | 8.4257 | 0.2544 | 8.5932 | 6.97 |
| 26267-2B | 7.7526 | 0.2611 | 7.6849 | 0.2238 | 8.4319 | 0.2629 | 8.5752 | 7.28 |
| 26268-2A | 8.8449 | 0.2252 | 8.8062 | 0.1927 | 9.5547 | 0.227 | 9.8252 | 7.92 |
| 26268-2B | 5.6548 | 0.3081 | 5.6548 | 0.2659 | 6.1754 | 0.3105 | 6.3035 | 5.06 |
| 26271-2A | 8.1588 | 0.2364 | 8.1588 | 0.2008 | 8.8783 | 0.2378 | 9.1148 | 8.38 |
| 26271-2B | 7.7823 | 0.2841 | 7.8163 | 0.2446 | 8.4722 | 0.2864 | 8.7148 | 6.92 |
| 26272-2A | 7.2871 | 0.2747 | 7.2871 | 0.2363 | 7.9249 | 0.2769 | 8.126 | 6.59 |
| 26273-2A | 7.1214 | 0.2996 | 7.1525 | 0.2576 | 7.7845 | 0.3017 | 7.9782 | 6.7 |
| 26274-2A | 7.8872 | 0.2399 | 7.8527 | 0.2054 | 8.5458 | 0.2417 | 8.7623 | 7.26 |
| 26275-2A | 7.9537 | 0.2762 | 7.884 | 0.2363 | 8.6902 | 0.2779 | 8.8015 | 7.94 |
| 26278-2A | 4.6913 | 0.4197 | 4.6708 | 0.3626 | 5.2279 | 0.4222 | 5.2103 | 4.89 |
| 26279-2A | 7.7515 | 0.2534 | 7.7515 | 0.2174 | 8.4082 | 0.2554 | 8.6464 | 7 |
| 26279-2B | 8.468 | 0.2469 | 8.431 | 0.2117 | 9.177 | 0.2488 | 9.4049 | 7.62 |
| 26280-2A | 8.6404 | 0.2402 | 8.6028 | 0.206 | 9.3516 | 0.2421 | 9.5961 | 7.69 |
| 26281-2A | 5.2046 | 0.3486 | 5.182 | 0.3011 | 5.7266 | 0.351 | 5.7781 | 4.92 |
| 26281-2B | 7.5563 | 0.2781 | 7.5563 | 0.2392 | 8.2257 | 0.2803 | 8.4272 | 6.82 |
| 26282-2A | 7.6722 | 0.2569 | 7.6722 | 0.2202 | 8.3354 | 0.2588 | 8.5603 | 7.18 |
| 26286-2A | 7.7215 | 0.2548 | 7.7553 | 0.2185 | 8.3803 | 0.2568 | 8.6515 | 7.02 |
| 26287-2A | 8.2356 | 0.2411 | 8.3081 | 0.2063 | 8.9205 | 0.2429 | 9.2692 | 7.47 |
| 26287-2B | 9.3451 | 0.162 | 9.304 | 0.1373 | 10.002 | 0.1633 | 10.3889 | 8.62 |
| 26288-2A | 8.0358 | 0.2649 | 8.1065 | 0.227 | 8.7413 | 0.2668 | 9.0446 | 7.45 |
| 26288-2B | 7.6301 | 0.2589 | 7.6968 | 0.2224 | 8.275 | 0.2611 | 8.5828 | 6.67 |
| 26289-2A | 7.5094 | 0.2642 | 7.5094 | 0.2266 | 8.1671 | 0.2662 | 8.3781 | 6.98 |
| 26289-2B | 7.9606 | 0.2446 | 7.9955 | 0.2096 | 8.6235 | 0.2465 | 8.9191 | 7.21 |
| 26292-2A | 3.9296 | 0.4466 | 3.9125 | 0.3865 | 4.3938 | 0.4492 | 4.3637 | 4.16 |
| 26292-2B | 8.2688 | 0.2629 | 8.3415 | 0.2253 | 8.9908 | 0.2649 | 9.3065 | 7.68 |
| 26293-2A | 7.8359 | 0.2499 | 7.9048 | 0.2141 | 8.4979 | 0.2519 | 8.8184 | 7.09 |
| 26293-2B | 5.6478 | 0.3173 | 5.6724 | 0.2738 | 6.1783 | 0.3197 | 6.3236 | 5.1 |
| 26294-2A | 7.8985 | 0.2627 | 7.8985 | 0.2259 | 8.5705 | 0.2649 | 8.8072 | 6.98 |
| 26295-2A | 8.4622 | 0.2549 | 8.4622 | 0.2184 | 9.1914 | 0.2568 | 9.4419 | 7.92 |
| 26295-2B | 7.4637 | 0.2664 | 7.4965 | 0.2285 | 8.1192 | 0.2684 | 8.3634 | 6.96 |
| 26296-2A | 7.752 | 0.2856 | 7.8198 | 0.2458 | 8.4433 | 0.2879 | 8.7194 | 6.95 |
| 26299-2A | 7.8242 | 0.2904 | 7.8588 | 0.2484 | 8.5724 | 0.2922 | 8.774 | 7.95 |
| 26299-2B | 8.5055 | 0.2377 | 8.4316 | 0.204 | 9.1978 | 0.2397 | 9.4039 | 7.47 |
| 26300-2A | 8.2877 | 0.2388 | 8.2514 | 0.2043 | 8.9791 | 0.2406 | 9.2075 | 7.64 |
| 26300-2B | 4.8579 | 0.3668 | 4.8158 | 0.3169 | 5.3625 | 0.3692 | 5.3703 | 4.74 |
| 26301-2A | 8.3157 | 0.2376 | 8.2434 | 0.2038 | 8.9957 | 0.2395 | 9.195 | 7.41 |
| 26302-2A | 5.688 | 0.2977 | 5.7376 | 0.2566 | 6.2009 | 0.3001 | 6.3958 | 5.04 |
| 26302-2B | 7.2693 | 0.2839 | 7.3331 | 0.2438 | 7.9267 | 0.286 | 8.18 | 6.73 |
| 26303-2A | 7.6148 | 0.2594 | 7.5816 | 0.2225 | 8.2727 | 0.2613 | 8.458 | 7.03 |

**Sheet: HP results**

| Heat penetration: 36 pouches, corrected, from the raw logger files |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fh and j from a straight-line fit of log10(water temperature - pouch temperature), timer start + 2 min to steam off - 2 min. j taken at 58 % of come-up. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Pouch | Sealer lane | Fill wt g | Thickness mm | Post-run exam | Usable? | Initial temp °C | Water in hold °C | Come-up min | Cook min | F0 measured, heating only | fh min | j | F0 by formula (check) | F0 at SP-HC284 r4 limits |
| HP-1 | P01 | 1 | 291 | 22 | OK, tip at centre, seals intact | Yes | 58.71 | 122.747 | 10 | 21.5 | 10.3147 | 12.9007 | 1.2742 | 10.3086 | 5.3448 |
| HP-1 | P02 | 2 | 293 | 21.6 | OK, tip at centre, seals intact | Yes | 59.67 | 122.747 | 10 | 21.5 | 11.1271 | 12.4307 | 1.2873 | 11.1139 | 5.8156 |
| HP-1 | P03 | 3 | 294 | 21.6 | OK, tip at centre, seals intact | Yes | 59.78 | 122.747 | 10 | 21.5 | 9.8818 | 13.2266 | 1.2796 | 9.8798 | 4.9892 |
| HP-1 | P04 | 4 | 291 | 21.7 | OK, tip at centre, seals intact | Yes | 58.82 | 122.747 | 10 | 21.5 | 10.6402 | 12.6805 | 1.2821 | 10.6362 | 5.5557 |
| HP-1 | P05 | 1 | 295 | 21.9 | OK, tip at centre, seals intact | Yes | 59.55 | 122.747 | 10 | 21.5 | 9.4382 | 13.5212 | 1.274 | 9.4354 | 4.7156 |
| HP-1 | P06 | 2 | 293 | 21.8 | OK, tip at centre, seals intact | Yes | 59.05 | 122.747 | 10 | 21.5 | 11.2756 | 12.2588 | 1.2967 | 11.2909 | 5.9806 |
| HP-1 | P07 | 3 | 291 | 22 | OK, tip at centre, seals intact | Yes | 59.51 | 122.747 | 10 | 21.5 | 10.1775 | 13.0287 | 1.2776 | 10.1715 | 5.199 |
| HP-1 | P08 | 4 | 294 | 22 | OK, tip at centre, seals intact | Yes | 59.23 | 122.747 | 10 | 21.5 | 10.4665 | 12.8252 | 1.2779 | 10.4659 | 5.413 |
| HP-1 | P09 | 1 | 295 | 21.6 | OK, tip at centre, seals intact | Yes | 59.37 | 122.747 | 10 | 21.5 | 8.8647 | 13.9444 | 1.2625 | 8.8566 | 4.3549 |
| HP-1 | P10 | 2 | 292 | 21.6 | OK, tip at centre, seals intact | Yes | 59.58 | 122.747 | 10 | 21.5 | 10.7991 | 12.6202 | 1.2852 | 10.7997 | 5.6115 |
| HP-1 | P11 | 3 | 292 | 22 | OK, tip at centre, seals intact | Yes | 59.5 | 122.747 | 10 | 21.5 | 10.0529 | 13.0699 | 1.288 | 10.0504 | 5.1221 |
| HP-1 | P12 | 4 | 294 | 21.9 | OK, tip at centre, seals intact | Yes | 58.91 | 122.747 | 10 | 21.5 | 10.9464 | 12.4875 | 1.2848 | 10.9513 | 5.7601 |
| HP-2 | P01 | 1 | 291 | 21.8 | OK, tip at centre, seals intact | Yes | 60.94 | 122.899 | 10.5 | 22.5 | 12.401 | 12.7689 | 1.3261 | 12.3999 | 5.3174 |
| HP-2 | P02 | 2 | 295 | 22 | OK, tip at centre, seals intact | Yes | 61.22 | 122.899 | 10.5 | 22.5 | 11.556 | 13.3124 | 1.3132 | 11.5605 | 4.7952 |
| HP-2 | P03 | 3 | 291 | 21.9 | Corner of end seal open, water in pouch, product thin | NO | 61.02 | 122.899 | 10.5 | 22.5 | 28.8914 | leaker | leaker | leaker | leaker |
| HP-2 | P04 | 4 | 292 | 21.7 | OK, tip at centre, seals intact | Yes | 61.06 | 122.899 | 10.5 | 22.5 | 12.0311 | 13.0561 | 1.3061 | 12.0199 | 5.0779 |
| HP-2 | P05 | 1 | 295 | 21.8 | OK, tip at centre, seals intact | Yes | 60.79 | 122.899 | 10.5 | 22.5 | 12.8825 | 12.5153 | 1.3196 | 12.8745 | 5.6159 |
| HP-2 | P06 | 2 | 294 | 21.9 | OK, tip at centre, seals intact | Yes | 60.94 | 122.899 | 10.5 | 22.5 | 11.0734 | 13.6366 | 1.2983 | 11.0705 | 4.5266 |
| HP-2 | P07 | 3 | 292 | 21.9 | OK, tip at centre, seals intact, no fold. Weight and thickness rechecked, OK | Yes | 61.39 | 122.899 | 10.5 | 22.5 | 10.0116 | 14.3615 | 1.2932 | 10.0066 | 3.8912 |
| HP-2 | P08 | 4 | 293 | 21.7 | OK, tip at centre, seals intact | Yes | 61.23 | 122.899 | 10.5 | 22.5 | 12.2323 | 12.8732 | 1.327 | 12.2442 | 5.2032 |
| HP-2 | P09 | 1 | 293 | 21.6 | OK, tip at centre, seals intact | Yes | 60.9 | 122.899 | 10.5 | 22.5 | 13.0434 | 12.4474 | 1.3154 | 13.0336 | 5.7052 |
| HP-2 | P10 | 2 | 291 | 21.9 | OK, tip at centre, seals intact | Yes | 61.29 | 122.899 | 10.5 | 22.5 | 11.7471 | 13.1828 | 1.3209 | 11.7468 | 4.9013 |
| HP-2 | P11 | 3 | 291 | 21.7 | OK, tip at centre, seals intact | Yes | 60.85 | 122.899 | 10.5 | 22.5 | 12.5497 | 12.6915 | 1.3223 | 12.5488 | 5.4134 |
| HP-2 | P12 | 4 | 293 | 21.9 | OK, tip at centre, seals intact | Yes | 60.97 | 122.899 | 10.5 | 22.5 | 11.9024 | 13.0593 | 1.3239 | 11.9052 | 5.0181 |
| HP-3 | P01 | 1 | 293 | 21.6 | OK, tip at centre, seals intact | Yes | 60.38 | 122.8 | 10 | 21.5 | 10.9118 | 12.6419 | 1.2952 | 10.9235 | 5.5549 |
| HP-3 | P02 | 2 | 295 | 21.6 | OK, tip at centre, seals intact | Yes | 60.73 | 122.8 | 10 | 21.5 | 10.1768 | 13.128 | 1.2946 | 10.1743 | 5.0409 |
| HP-3 | P03 | 3 | 294 | 21.7 | OK, tip at centre, seals intact | Yes | 59.94 | 122.8 | 10 | 21.5 | 10.4533 | 12.9407 | 1.2835 | 10.4467 | 5.2718 |
| HP-3 | P04 | 4 | 293 | 21.8 | OK, tip at centre, seals intact | Yes | 60.21 | 122.8 | 10 | 21.5 | 9.729 | 13.3918 | 1.2895 | 9.7318 | 4.7921 |
| HP-3 | P05 | 1 | 292 | 21.8 | OK, tip at centre, seals intact | Yes | 60.09 | 122.8 | 10 | 21.5 | 11.2456 | 12.4223 | 1.2972 | 11.2509 | 5.7925 |
| HP-3 | P06 | 2 | 291 | 22 | OK, tip at centre, seals intact | Yes | 60.5 | 122.8 | 10 | 21.5 | 10.6289 | 12.8085 | 1.2998 | 10.637 | 5.3593 |
| HP-3 | P07 | 3 | 291 | 21.9 | OK, tip at centre, seals intact | Yes | 60.23 | 122.8 | 10 | 21.5 | 10.3057 | 13.0724 | 1.2785 | 10.2937 | 5.1507 |
| HP-3 | P08 | 4 | 291 | 21.7 | OK, tip at centre, seals intact | Yes | 60.16 | 122.8 | 10 | 21.5 | 9.1875 | 13.8099 | 1.2738 | 9.1802 | 4.4421 |
| HP-3 | P09 | 1 | 294 | 22 | OK, tip at centre, seals intact | Yes | 60.37 | 122.8 | 10 | 21.5 | 11.1031 | 12.5203 | 1.3001 | 11.1002 | 5.6732 |
| HP-3 | P10 | 2 | 291 | 21.7 | OK, tip at centre, seals intact | Yes | 60.47 | 122.8 | 10 | 21.5 | 10.8157 | 12.6692 | 1.3083 | 10.8188 | 5.4823 |
| HP-3 | P11 | 3 | 292 | 21.9 | OK, tip at centre, seals intact | Yes | 60.17 | 122.8 | 10 | 21.5 | 9.8696 | 13.3107 | 1.2876 | 9.863 | 4.8787 |
| HP-3 | P12 | 4 | 293 | 22 | OK, tip at centre, seals intact | Yes | 60.62 | 122.8 | 10 | 21.5 | 10.4726 | 12.8864 | 1.3049 | 10.4959 | 5.2596 |
| Summary |   |   |   |   |   | Value |   |   |   |   |   |   |   |   |   |
| Usable pouches, HP-1 / HP-2 / HP-3 |   |   |   |   |   | 12 / 11 / 12 |   |   |   |   |   |   |   |   |   |
| Slowest-heating pouch, fh min (HP-2 P07) |   |   |   |   |   | 14.3615 |   |   |   |   |   |   |   |   |   |
| Fastest-heating pouch, fh min |   |   |   |   |   | 12.2588 |   |   |   |   |   |   |   |   |   |
| 2022 slowest pouch in Retort 1, formula rev C (HP-22-07), fh min |   |   |   |   |   | 12.1 |   |   |   |   |   |   |   |   |   |
| Lowest fill weight g |   |   |   |   |   | 291 |   |   |   |   |   |   |   |   |   |
| Lowest measured F0, usable pouches (HP conditions: 60 °C start, setpoint 123.3) |   |   |   |   |   | 8.8647 |   |   |   |   |   |   |   |   |   |
| Usable pouches that would reach 6.0 at the SP-HC284 r4 limits, of 35 (best is 5.98) |   |   |   |   |   | 0 |   |   |   |   |   |   |   |   |   |
| Largest gap, formula against measured F0, % |   |   |   |   |   | 0.2225 |   |   |   |   |   |   |   |   |   |
| HP-2 P07 (highlighted) stays in. Tip centred, seals intact, weight and thickness rechecked and in range: no fault was found, so slow heating is not a reason to drop it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| HP-2 P03 is out. End seal corner opened and water got in, so it did not heat as chowder. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| All HP pouches were in basket 2. None was at D19, the slowest location in the TD runs. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: TD results**

| Temperature distribution: 24 locations x 3 runs, corrected, from the raw logger files |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D11 is not usable: its difference from the reference moved 0.86 °C between the two checks (limit 0.5). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Channel | Basket | Level | Position | Correction °C | Usable? | TD-1: 1.0 min after timer start °C | TD-1: first at 121.1, min after timer start | TD-1: lowest from 1.0 min to steam off °C | TD-1: mean from 3.0 min °C | TD-1: raw mean from 3.0 min °C | TD-2: 1.0 min after timer start °C | TD-2: first at 121.1, min after timer start | TD-2: lowest from 1.0 min to steam off °C | TD-2: mean from 3.0 min °C | TD-2: raw mean from 3.0 min °C |
| D01 | 1 | bottom | centre | -0.04 | Yes | 121.85 | 0.5 | 121.85 | 122.05 | 122.09 | 121.86 | 0.5 | 121.86 | 122.097 | 122.136 |
| D02 | 1 | bottom | edge, left | 0.07 | Yes | 121.86 | 0.25 | 121.86 | 122.005 | 121.935 | 121.82 | 0.25 | 121.82 | 122.02 | 121.95 |
| D03 | 1 | middle | centre | 0.04 | Yes | 121.63 | 0.5 | 121.63 | 121.83 | 121.79 | 121.77 | 0.5 | 121.77 | 121.966 | 121.926 |
| D04 | 1 | middle | edge, right | 0.03 | Yes | 121.68 | 0.5 | 121.68 | 121.925 | 121.895 | 121.9 | 0.25 | 121.9 | 122.115 | 122.085 |
| D05 | 1 | top | centre | 0.12 | Yes | 121.71 | 0.5 | 121.71 | 121.879 | 121.759 | 121.81 | 0.5 | 121.81 | 122.012 | 121.892 |
| D06 | 1 | top | edge, left | 0.11 | Yes | 121.85 | 0.5 | 121.85 | 122.007 | 121.897 | 121.94 | 0.25 | 121.94 | 122.13 | 122.02 |
| D07 | 2 | bottom | centre | -0.01 | Yes | 121.73 | 0.5 | 121.73 | 121.88 | 121.89 | 121.92 | 0.25 | 121.92 | 122.095 | 122.105 |
| D08 | 2 | bottom | edge, left | 0.46 | Yes | 121.79 | 0.25 | 121.79 | 121.843 | 121.383 | 121.83 | 0.25 | 121.83 | 121.908 | 121.448 |
| D09 | 2 | middle | centre | 0.08 | Yes | 121.76 | 0.5 | 121.76 | 122.013 | 121.933 | 121.7 | 0.5 | 121.7 | 121.988 | 121.908 |
| D10 | 2 | middle | edge, right | 0.19 | Yes | 121.82 | 0.25 | 121.82 | 122.032 | 121.843 | 121.82 | 0.25 | 121.82 | 122.006 | 121.816 |
| D11 | 2 | top | centre | -0.51 | NO |   |   |   |   | 122.129 |   |   |   |   | 122.497 |
| D12 | 2 | top | edge, left | -0.3 | Yes | 121.75 | 0.5 | 121.75 | 121.965 | 122.265 | 121.9 | 0.25 | 121.88 | 122.046 | 122.346 |
| D13 | 3 | bottom | centre | 0.04 | Yes | 121.67 | 0.5 | 121.67 | 121.923 | 121.883 | 121.85 | 0.5 | 121.85 | 122.092 | 122.052 |
| D14 | 3 | bottom | edge, left | -0.21 | Yes | 121.75 | 0.5 | 121.75 | 121.918 | 122.128 | 121.81 | 0.25 | 121.81 | 121.961 | 122.171 |
| D15 | 3 | middle | centre | 0.04 | Yes | 121.82 | 0.5 | 121.82 | 121.984 | 121.945 | 121.9 | 0.25 | 121.9 | 122.056 | 122.016 |
| D16 | 3 | middle | edge, right | 0.09 | Yes | 121.78 | 0.5 | 121.78 | 121.96 | 121.87 | 121.86 | 0.25 | 121.86 | 122.023 | 121.933 |
| D17 | 3 | top | centre | -0.1 | Yes | 121.79 | 0.5 | 121.79 | 121.95 | 122.05 | 121.84 | 0.25 | 121.84 | 122.043 | 122.143 |
| D18 | 3 | top | edge, left | 0.04 | Yes | 121.9 | 0.25 | 121.9 | 122.104 | 122.064 | 121.93 | 0.25 | 121.93 | 122.14 | 122.1 |
| D19 | 4 | bottom | centre | -0.76 | Yes | 120.37 | 2.75 | 120.37 | 121.866 | 122.626 | 120.48 | 2.5 | 120.48 | 121.921 | 122.68 |
| D20 | 4 | bottom | edge, left | -0.13 | Yes | 121.43 | 0.75 | 121.43 | 121.915 | 122.045 | 121.47 | 0.75 | 121.47 | 121.968 | 122.098 |
| D21 | 4 | middle | centre | -0.12 | Yes | 121.8 | 0.5 | 121.8 | 121.956 | 122.076 | 121.79 | 0.5 | 121.79 | 122.029 | 122.149 |
| D22 | 4 | middle | edge, right | -0.52 | Yes | 121.89 | 0.25 | 121.89 | 122.029 | 122.549 | 121.95 | 0.25 | 121.95 | 122.079 | 122.599 |
| D23 | 4 | top | centre | -0.1 | Yes | 121.77 | 0.5 | 121.77 | 121.994 | 122.094 | 121.83 | 0.5 | 121.83 | 122.015 | 122.115 |
| D24 | 4 | top | edge, left | -0.12 | Yes | 121.83 | 0.5 | 121.83 | 122.009 | 122.129 | 121.72 | 0.5 | 121.72 | 121.938 | 122.058 |
| Run summary |   |   |   |   |   | TD-1 | TD-2 | TD-3 |   |   |   |   |   |   |   |
| A1. Usable locations still below 121.1 °C at 1.0 min |   |   |   |   |   | 1 | 1 | 1 |   |   |   |   |   |   |   |
| A1. Last location to reach 121.1 °C, min after timer start |   |   |   |   |   | 2.75 | 2.5 | 2.25 |   |   |   |   |   |   |   |
| A1. Which location |   |   |   |   |   | D19 | D19 | D19 |   |   |   |   |   |   |   |
| A1. Coldest usable location at 1.0 min, °C |   |   |   |   |   | 120.37 | 120.48 | 120.49 |   |   |   |   |   |   |   |
| A2. Largest spread from 3.0 min to steam off, usable and corrected, °C |   |   |   |   |   | 0.84 | 0.8 | 0.75 |   |   |   |   |   |   |   |
| A2. Same, all 24 channels as logged (for comparison, not valid), °C |   |   |   |   |   | 1.41 | 1.37 | 1.37 |   |   |   |   |   |   |   |
| A3. Come-up, steam on to timer start, min |   |   |   |   |   | 10.5 | 10.25 | 10.75 |   |   |   |   |   |   |   |
| PLC control RTD, mean from 3.0 min, °C |   |   |   |   |   | 122.467 | 122.522 | 122.434 |   |   |   |   |   |   |   |
| TID from field notes, 2 to 20 min, °C |   |   |   |   |   | 122 | 122 | 121.9 |   |   |   |   |   |   |   |
| D19 (basket 4, bottom, centre) is the slowest location. It reads 0.76 °C high, so on the raw logger it looks fine. Corrected, it is the last to reach 121.1 °C in all three runs. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| D08, taken as the cold spot in the field notes, reads 0.46 °C low. Corrected, it is ordinary: it is at 121.1 °C before 1.0 min and its hold average is within about 0.1 °C of most others. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: TC corrections**

| Thermocouple comparison check and corrections (protocol 5.1) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Correction = mean of (reference - reading) before and after. Not usable if the difference moved by more than 0.5 °C. |   |   |   |   |   |   |   |   |   |   |   |
| Channel | Wire / type | Ref pre °C | Reading pre °C | Ref post °C | Reading post °C | Ref - reading, pre | Ref - reading, post | Correction to add °C | Moved by °C | Usable? | Remark in check file |
| D01 | T, 24 ga PTFE | 121.11 | 121.16 | 121.08 | 121.11 | -0.05 | -0.03 | -0.04 | 0.02 | Yes |   |
| D02 | T, 24 ga PTFE | 121.07 | 121.03 | 121.11 | 121.01 | 0.04 | 0.1 | 0.07 | 0.06 | Yes |   |
| D03 | T, 24 ga PTFE | 121.08 | 121.02 | 121.13 | 121.11 | 0.06 | 0.02 | 0.04 | 0.04 | Yes |   |
| D04 | T, 24 ga PTFE | 121.1 | 121.11 | 121.13 | 121.06 | -0.01 | 0.07 | 0.03 | 0.08 | Yes |   |
| D05 | T, 24 ga PTFE | 121.09 | 120.95 | 121.11 | 121.01 | 0.14 | 0.1 | 0.12 | 0.04 | Yes |   |
| D06 | T, 24 ga PTFE | 121.07 | 121 | 121.11 | 120.96 | 0.07 | 0.15 | 0.11 | 0.08 | Yes |   |
| D07 | T, 24 ga PTFE | 121.1 | 121.13 | 121.1 | 121.09 | -0.03 | 0.01 | -0.01 | 0.04 | Yes |   |
| D08 | T, 24 ga PTFE | 121.14 | 120.71 | 121.07 | 120.58 | 0.43 | 0.49 | 0.46 | 0.06 | Yes |   |
| D09 | T, 24 ga PTFE | 121.11 | 121.02 | 121.11 | 121.04 | 0.09 | 0.07 | 0.08 | 0.02 | Yes |   |
| D10 | T, 24 ga PTFE | 121.11 | 120.88 | 121.14 | 120.99 | 0.23 | 0.15 | 0.19 | 0.08 | Yes |   |
| D11 | T, 24 ga PTFE | 121.08 | 121.16 | 121.08 | 122.02 | -0.08 | -0.94 | -0.51 | 0.86 | NO | insulation nicked near the junction, found 11/11 |
| D12 | T, 24 ga PTFE | 121.07 | 121.41 | 121.1 | 121.36 | -0.34 | -0.26 | -0.3 | 0.08 | Yes |   |
| D13 | T, 24 ga PTFE | 121.11 | 121.08 | 121.1 | 121.05 | 0.03 | 0.05 | 0.04 | 0.02 | Yes |   |
| D14 | T, 24 ga PTFE | 121.06 | 121.27 | 121.09 | 121.3 | -0.21 | -0.21 | -0.21 | 0 | Yes |   |
| D15 | T, 24 ga PTFE | 121.12 | 121.09 | 121.06 | 121.01 | 0.03 | 0.05 | 0.04 | 0.02 | Yes |   |
| D16 | T, 24 ga PTFE | 121.05 | 120.93 | 121.12 | 121.06 | 0.12 | 0.06 | 0.09 | 0.06 | Yes |   |
| D17 | T, 24 ga PTFE | 121.1 | 121.24 | 121.1 | 121.16 | -0.14 | -0.06 | -0.1 | 0.08 | Yes |   |
| D18 | T, 24 ga PTFE | 121.13 | 121.06 | 121.1 | 121.09 | 0.07 | 0.01 | 0.04 | 0.06 | Yes |   |
| D19 | T, 24 ga PTFE | 121.11 | 121.85 | 121.06 | 121.84 | -0.74 | -0.78 | -0.76 | 0.04 | Yes |   |
| D20 | T, 24 ga PTFE | 121.09 | 121.26 | 121.12 | 121.21 | -0.17 | -0.09 | -0.13 | 0.08 | Yes |   |
| D21 | T, 24 ga PTFE | 121.12 | 121.28 | 121.1 | 121.18 | -0.16 | -0.08 | -0.12 | 0.08 | Yes |   |
| D22 | T, 24 ga PTFE | 121.1 | 121.66 | 121.09 | 121.57 | -0.56 | -0.48 | -0.52 | 0.08 | Yes |   |
| D23 | T, 24 ga PTFE | 121.11 | 121.19 | 121.09 | 121.21 | -0.08 | -0.12 | -0.1 | 0.04 | Yes |   |
| D24 | T, 24 ga PTFE | 121.12 | 121.24 | 121.08 | 121.2 | -0.12 | -0.12 | -0.12 | 0 | Yes |   |
| P01 | T, needle CNS | 121.08 | 121 | 121.08 | 121 | 0.08 | 0.08 | 0.08 | 0 | Yes |   |
| P02 | T, needle CNS | 121.1 | 121.04 | 121.1 | 121.1 | 0.06 | 0 | 0.03 | 0.06 | Yes |   |
| P03 | T, needle CNS | 121.11 | 121.18 | 121.12 | 121.15 | -0.07 | -0.03 | -0.05 | 0.04 | Yes |   |
| P04 | T, needle CNS | 121.05 | 120.97 | 121.07 | 121.03 | 0.08 | 0.04 | 0.06 | 0.04 | Yes |   |
| P05 | T, needle CNS | 121.1 | 121.24 | 121.13 | 121.29 | -0.14 | -0.16 | -0.15 | 0.02 | Yes |   |
| P06 | T, needle CNS | 121.09 | 121.09 | 121.1 | 121.12 | 0 | -0.02 | -0.01 | 0.02 | Yes |   |
| P07 | T, needle CNS | 121.09 | 121.42 | 121.1 | 121.39 | -0.33 | -0.29 | -0.31 | 0.04 | Yes |   |
| P08 | T, needle CNS | 121.12 | 121.19 | 121.1 | 121.15 | -0.07 | -0.05 | -0.06 | 0.02 | Yes |   |
| P09 | T, needle CNS | 121.06 | 121.05 | 121.11 | 121.18 | 0.01 | -0.07 | -0.03 | 0.08 | Yes |   |
| P10 | T, needle CNS | 121.09 | 120.94 | 121.12 | 120.91 | 0.15 | 0.21 | 0.18 | 0.06 | Yes |   |
| P11 | T, needle CNS | 121.09 | 121.06 | 121.12 | 121.07 | 0.03 | 0.05 | 0.04 | 0.02 | Yes |   |
| P12 | T, needle CNS | 121.11 | 121.12 | 121.11 | 121.06 | -0.01 | 0.05 | 0.02 | 0.06 | Yes |   |
| A1 | T, 24 ga PTFE | 121.12 | 121.08 | 121.12 | 121.04 | 0.04 | 0.08 | 0.06 | 0.04 | Yes |   |
| A2 | T, 24 ga PTFE | 121.06 | 121.09 | 121.08 | 121.07 | -0.03 | 0.01 | -0.01 | 0.04 | Yes |   |
| A3 | T, 24 ga PTFE | 121.12 | 120.93 | 121.04 | 120.85 | 0.19 | 0.19 | 0.19 | 0 | Yes |   |
| A4 | T, 24 ga PTFE | 121.09 | 121.04 | 121.1 | 121.13 | 0.05 | -0.03 | 0.01 | 0.08 | Yes |   |
| TID-R2 | Digital TID s/n 70418 | 121.1 | 121.1 | 121.1 | 121.11 | 0 | -0.01 | -0.005 | 0.01 | Yes | R2 door-side well. Annual cert also current (2026-08-19) |
| TID-R1 | Digital TID s/n 70177 | 121.1 | 121.11 |   |   | -0.01 | n/a | -0.01 | n/a | n/a | Checked with the pre-study set |

**Sheet: Seal QC**

| Sealer burst QC by day and lane |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Live from the seal QC data sheet. The QC form judges the average of all four lanes (20 pouches) against 20 psi, so it passed every day. |   |   |   |   |   |   |   |   |   |   |
| Date | Film lot | Lane 1 mean psi | Lane 2 mean psi | Lane 3 mean psi | Lane 4 mean psi | Four-lane average (form) | Form result | Lane 3 pouches under 20 psi (of 5) | Lanes 1, 2, 4 under 20 psi (of 15) | Note on form |
| 2026-09-21 | FL-2217 | 26.74 | 27.74 | 28.02 | 26.58 | 27.27 | PASS | 0 | 0 |   |
| 2026-09-22 | FL-2217 | 28.48 | 25.76 | 27.08 | 27.04 | 27.09 | PASS | 0 | 0 |   |
| 2026-09-23 | FL-2217 | 27.06 | 28.1 | 27.44 | 27.7 | 27.575 | PASS | 0 | 0 |   |
| 2026-09-24 | FL-2217 | 27.04 | 27.72 | 27.04 | 27.14 | 27.235 | PASS | 0 | 0 |   |
| 2026-09-25 | FL-2217 | 27.52 | 27.48 | 27.56 | 27.12 | 27.42 | PASS | 0 | 0 |   |
| 2026-09-28 | FL-2240 | 28.42 | 27.46 | 27.12 | 27 | 27.5 | PASS | 0 | 0 | new film lot on |
| 2026-09-29 | FL-2240 | 28.34 | 27.94 | 17.78 | 27.42 | 25.37 | PASS | 4 | 0 | L3 upper jaw insert replaced before start-up |
| 2026-09-30 | FL-2240 | 28.08 | 27.64 | 19.96 | 26.9 | 25.645 | PASS | 2 | 0 |   |
| 2026-10-01 | FL-2240 | 25.76 | 27.48 | 17.84 | 27.6 | 24.67 | PASS | 4 | 0 |   |
| 2026-10-02 | FL-2240 | 27.7 | 27.98 | 19.36 | 26.7 | 25.435 | PASS | 3 | 0 |   |
| 2026-10-05 | FL-2240 | 27.62 | 27.46 | 18.02 | 27.4 | 25.125 | PASS | 4 | 0 |   |
| 2026-10-06 | FL-2240 | 27.6 | 27.86 | 19 | 28.12 | 25.645 | PASS | 4 | 0 |   |
| 2026-10-07 | FL-2240 | 27.04 | 27.3 | 18.68 | 27.52 | 25.135 | PASS | 3 | 0 |   |
| 2026-10-08 | FL-2240 | 27.7 | 26.4 | 19.04 | 27.86 | 25.25 | PASS | 3 | 0 |   |
| 2026-10-09 | FL-2240 | 27.62 | 27.64 | 18.86 | 27.88 | 25.5 | PASS | 2 | 0 |   |
| 2026-10-13 | FL-2240 | 28.42 | 27.7 | 19.4 | 25.52 | 25.26 | PASS | 4 | 0 |   |
| 2026-10-14 | FL-2240 | 27.56 | 27.68 | 18.18 | 28.02 | 25.36 | PASS | 4 | 0 |   |
| 2026-10-15 | FL-2240 | 27.44 | 26.92 | 19.92 | 27.52 | 25.45 | PASS | 2 | 0 |   |
| 2026-10-16 | FL-2240 | 26.58 | 26.4 | 16.62 | 27.36 | 24.24 | PASS | 3 | 0 |   |
| 2026-10-19 | FL-2240 | 27.36 | 27.24 | 19.06 | 26.88 | 25.135 | PASS | 3 | 0 |   |
| 2026-10-20 | FL-2240 | 27.96 | 27.4 | 17.88 | 25.84 | 24.77 | PASS | 3 | 0 |   |
| 2026-10-21 | FL-2240 | 27.68 | 27.6 | 18.38 | 27.8 | 25.365 | PASS | 5 | 0 |   |
| 2026-10-22 | FL-2240 | 27.14 | 27.28 | 18.5 | 27.36 | 25.07 | PASS | 3 | 0 |   |
| 2026-10-23 | FL-2240 | 28.22 | 26.84 | 20.48 | 26.92 | 25.615 | PASS | 1 | 0 |   |
| 2026-10-26 | FL-2240 | 27.52 | 27.7 | 18.44 | 26.28 | 24.985 | PASS | 4 | 0 |   |
| 2026-10-27 | FL-2240 | 26.86 | 26.98 | 20.92 | 26.06 | 25.205 | PASS | 2 | 0 |   |
| 2026-10-28 | FL-2240 | 28.06 | 26.16 | 18.84 | 26.44 | 24.875 | PASS | 4 | 0 |   |
| 2026-10-29 | FL-2240 | 26.88 | 27.78 | 17.96 | 26.72 | 24.835 | PASS | 4 | 0 |   |
| 2026-10-30 | FL-2240 | 26.52 | 26.28 | 19.6 | 28.36 | 25.19 | PASS | 2 | 0 |   |
| Period |   | Lane 1 mean | Lane 2 mean | Lane 3 mean | Lane 4 mean |   |   | Lane 3 under 20 psi | Lane 3 tested |   |
| Old film, old jaw: 21-25 Sep |   | 27.368 | 27.36 | 27.428 | 27.116 |   |   | 0 | 25 |   |
| New film, old jaw: 28 Sep |   | 28.42 | 27.46 | 27.12 | 27 |   |   | 0 | 5 |   |
| New film, new jaw insert in lane 3: 29 Sep-30 Oct |   | 27.4635 | 27.2896 | 18.8139 | 27.1513 |   |   | 73 | 115 |   |
| The film changed on 28 Sep in all lanes and lane 3 stayed normal that day. Lane 3 dropped on 29 Sep, the morning its upper jaw insert was replaced. Lanes 1, 2 and 4 ran the same new film all month at normal strength. |   |   |   |   |   |   |   |   |   |   |

**Sheet: TD-1 data**

| TD-1: raw scans, corrected temperatures and spread |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns D-AA raw as logged. AC-AZ = raw + correction (blank if the channel is not usable). BA-BC from usable channels only. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Elapsed min | Event | PLC RTD | D01 raw | D02 raw | D03 raw | D04 raw | D05 raw | D06 raw | D07 raw | D08 raw | D09 raw | D10 raw | D11 raw | D12 raw | D13 raw |
| 0 | STEAM ON | 47.49 | 46.52 | 48.78 | 47.24 | 46.39 | 46.24 | 47.01 | 46.78 | 46.69 | 47.78 | 47.73 | 48 | 48.54 | 47.88 |
| 0.25 |   | 49.59 | 48.67 | 50.78 | 49.34 | 48.5 | 48.34 | 49.1 | 48.92 | 48.76 | 49.83 | 49.81 | 50.12 | 50.54 | 49.99 |
| 0.5 |   | 51.67 | 50.72 | 52.79 | 51.44 | 50.58 | 50.5 | 51.17 | 50.93 | 50.8 | 51.88 | 51.82 | 52.12 | 52.6 | 52.02 |
| 0.75 |   | 53.75 | 52.83 | 54.89 | 53.49 | 52.64 | 52.55 | 53.25 | 53.05 | 52.85 | 53.86 | 53.86 | 54.14 | 54.66 | 54.06 |
| 1 |   | 55.75 | 54.88 | 56.83 | 55.54 | 54.66 | 54.6 | 55.25 | 55.02 | 54.95 | 55.91 | 55.92 | 56.13 | 56.62 | 56.08 |
| 1.25 |   | 57.85 | 56.84 | 58.8 | 57.54 | 56.7 | 56.65 | 57.27 | 57.11 | 56.97 | 57.93 | 57.83 | 58.18 | 58.64 | 58.09 |
| 1.5 |   | 59.82 | 58.9 | 60.81 | 59.49 | 58.82 | 58.67 | 59.29 | 59.14 | 58.98 | 59.9 | 59.85 | 60.03 | 60.59 | 60.04 |
| 1.75 |   | 61.82 | 60.91 | 62.69 | 61.48 | 60.76 | 60.68 | 61.3 | 61.09 | 60.98 | 61.86 | 61.83 | 62.07 | 62.54 | 62.04 |
| 2 |   | 63.78 | 62.88 | 64.64 | 63.52 | 62.69 | 62.68 | 63.23 | 63.08 | 62.96 | 63.82 | 63.74 | 63.96 | 64.47 | 63.95 |
| 2.25 |   | 65.75 | 64.83 | 66.56 | 65.43 | 64.72 | 64.63 | 65.15 | 65.08 | 64.91 | 65.75 | 65.73 | 65.91 | 66.36 | 65.9 |
| 2.5 |   | 67.7 | 66.82 | 68.5 | 67.38 | 66.65 | 66.6 | 67.08 | 66.96 | 66.82 | 67.6 | 67.62 | 67.84 | 68.28 | 67.78 |
| 2.75 |   | 69.59 | 68.67 | 70.36 | 69.27 | 68.56 | 68.53 | 69.04 | 68.91 | 68.79 | 69.53 | 69.52 | 69.75 | 70.17 | 69.71 |
| 3 |   | 71.54 | 70.67 | 72.21 | 71.17 | 70.43 | 70.46 | 70.92 | 70.83 | 70.65 | 71.47 | 71.42 | 71.56 | 72.03 | 71.59 |
| 3.25 |   | 73.4 | 72.52 | 74.05 | 73.05 | 72.32 | 72.35 | 72.84 | 72.7 | 72.53 | 73.29 | 73.26 | 73.42 | 73.86 | 73.51 |
| 3.5 |   | 75.29 | 74.42 | 75.81 | 74.87 | 74.27 | 74.25 | 74.68 | 74.6 | 74.42 | 75.13 | 75.14 | 75.26 | 75.72 | 75.33 |
| 3.75 |   | 77.15 | 76.25 | 77.66 | 76.77 | 76.09 | 76.15 | 76.52 | 76.47 | 76.27 | 77 | 76.99 | 77.06 | 77.59 | 77.15 |
| 4 |   | 79.03 | 78.08 | 79.47 | 78.58 | 77.93 | 78 | 78.37 | 78.32 | 78.16 | 78.77 | 78.77 | 78.93 | 79.36 | 78.94 |
| 4.25 |   | 80.82 | 79.97 | 81.3 | 80.41 | 79.75 | 79.8 | 80.13 | 80.16 | 79.97 | 80.58 | 80.63 | 80.71 | 81.14 | 80.72 |
| 4.5 |   | 82.62 | 81.78 | 83.02 | 82.21 | 81.59 | 81.6 | 81.98 | 81.95 | 81.73 | 82.36 | 82.41 | 82.46 | 82.89 | 82.52 |
| 4.75 |   | 84.43 | 83.51 | 84.72 | 83.96 | 83.41 | 83.45 | 83.81 | 83.75 | 83.56 | 84.13 | 84.17 | 84.21 | 84.68 | 84.4 |
| 5 |   | 86.2 | 85.36 | 86.51 | 85.7 | 85.14 | 85.21 | 85.56 | 85.58 | 85.35 | 85.92 | 85.93 | 85.98 | 86.36 | 86.04 |
| 5.25 |   | 87.96 | 87.07 | 88.18 | 87.53 | 86.97 | 87.04 | 87.3 | 87.3 | 87.07 | 87.59 | 87.64 | 87.73 | 88.08 | 87.75 |
| 5.5 |   | 89.7 | 88.82 | 89.93 | 89.23 | 88.69 | 88.76 | 89 | 89.03 | 88.87 | 89.38 | 89.37 | 89.37 | 89.84 | 89.51 |
| 5.75 |   | 91.45 | 90.54 | 91.56 | 90.97 | 90.41 | 90.51 | 90.75 | 90.72 | 90.54 | 91.04 | 91.08 | 91.09 | 91.49 | 91.23 |
| 6 |   | 93.16 | 92.25 | 93.3 | 92.65 | 92.12 | 92.26 | 92.45 | 92.49 | 92.24 | 92.74 | 92.74 | 92.76 | 93.18 | 92.84 |
| 6.25 |   | 94.85 | 93.95 | 94.89 | 94.32 | 93.8 | 93.92 | 94.14 | 94.15 | 93.98 | 94.39 | 94.46 | 94.39 | 94.81 | 94.52 |
| 6.5 |   | 96.52 | 95.61 | 96.54 | 96.01 | 95.49 | 95.65 | 95.78 | 95.84 | 95.63 | 96.08 | 96.14 | 96.07 | 96.52 | 96.19 |
| 6.75 |   | 98.18 | 97.27 | 98.17 | 97.7 | 97.15 | 97.32 | 97.48 | 97.48 | 97.27 | 97.69 | 97.71 | 97.7 | 98.15 | 97.82 |
| 7 |   | 99.81 | 99 | 99.79 | 99.27 | 98.82 | 98.9 | 99.07 | 99.16 | 98.95 | 99.33 | 99.33 | 99.34 | 99.71 | 99.46 |
| 7.25 |   | 101.47 | 100.58 | 101.42 | 100.91 | 100.45 | 100.57 | 100.69 | 100.77 | 100.55 | 100.89 | 100.95 | 100.9 | 101.29 | 101.08 |
| 7.5 |   | 103.11 | 102.19 | 102.94 | 102.5 | 101.99 | 102.18 | 102.32 | 102.4 | 102.14 | 102.51 | 102.57 | 102.51 | 102.85 | 102.68 |
| 7.75 |   | 104.67 | 103.84 | 104.47 | 104.07 | 103.63 | 103.8 | 103.87 | 103.95 | 103.72 | 104.12 | 104.16 | 104.04 | 104.44 | 104.2 |
| 8 |   | 106.22 | 105.37 | 106.04 | 105.66 | 105.2 | 105.38 | 105.47 | 105.58 | 105.32 | 105.65 | 105.66 | 105.6 | 106 | 105.75 |
| 8.25 |   | 107.81 | 106.92 | 107.52 | 107.24 | 106.81 | 106.92 | 107 | 107.13 | 106.91 | 107.18 | 107.27 | 107.12 | 107.5 | 107.32 |
| 8.5 |   | 109.34 | 108.5 | 109.02 | 108.74 | 108.31 | 108.54 | 108.57 | 108.66 | 108.44 | 108.67 | 108.76 | 108.65 | 109.02 | 108.84 |
| 8.75 |   | 110.89 | 110 | 110.57 | 110.24 | 109.84 | 110.04 | 110.06 | 110.22 | 109.93 | 110.19 | 110.23 | 110.11 | 110.53 | 110.34 |
| 9 |   | 112.39 | 111.5 | 112.04 | 111.8 | 111.35 | 111.57 | 111.56 | 111.73 | 111.47 | 111.71 | 111.75 | 111.61 | 111.97 | 111.85 |
| 9.25 |   | 113.86 | 113.02 | 113.44 | 113.28 | 112.87 | 113.11 | 113.08 | 113.23 | 112.94 | 113.17 | 113.22 | 113.08 | 113.53 | 113.29 |
| 9.5 |   | 115.34 | 114.49 | 114.88 | 114.74 | 114.37 | 114.52 | 114.54 | 114.66 | 114.43 | 114.57 | 114.65 | 114.48 | 114.9 | 114.78 |
| 9.75 |   | 116.85 | 115.94 | 116.31 | 116.16 | 115.78 | 116.05 | 115.97 | 116.17 | 115.9 | 116.07 | 116.11 | 115.89 | 116.33 | 116.22 |
| 10 |   | 118.26 | 117.39 | 117.72 | 117.66 | 117.23 | 117.5 | 117.47 | 117.61 | 117.29 | 117.51 | 117.57 | 117.34 | 117.72 | 117.66 |
| 10.25 |   | 119.69 | 118.82 | 119.1 | 119.05 | 118.67 | 118.91 | 118.86 | 119.01 | 118.74 | 118.93 | 118.98 | 118.78 | 119.12 | 119.03 |
| 10.5 | TIMER START | 121.09 | 120.23 | 120.54 | 120.42 | 120.07 | 120.35 | 120.27 | 120.43 | 120.16 | 120.22 | 120.37 | 120.16 | 120.48 | 120.43 |
| 10.75 |   | 121.71 | 121.05 | 121.07 | 120.91 | 120.82 | 120.94 | 120.95 | 121.06 | 120.79 | 120.91 | 120.93 | 120.94 | 121.21 | 120.89 |
| 11 |   | 122.02 | 121.49 | 121.46 | 121.32 | 121.21 | 121.28 | 121.38 | 121.41 | 121.08 | 121.36 | 121.27 | 121.45 | 121.59 | 121.28 |
| 11.25 |   | 122.17 | 121.78 | 121.62 | 121.49 | 121.49 | 121.45 | 121.56 | 121.63 | 121.23 | 121.59 | 121.43 | 121.74 | 121.91 | 121.48 |
| 11.5 |   | 122.35 | 121.89 | 121.79 | 121.59 | 121.65 | 121.59 | 121.74 | 121.74 | 121.33 | 121.68 | 121.63 | 121.86 | 122.05 | 121.63 |
| 11.75 |   | 122.39 | 121.99 | 121.83 | 121.66 | 121.73 | 121.67 | 121.78 | 121.82 | 121.36 | 121.76 | 121.7 | 121.96 | 122.18 | 121.74 |
| 12 |   | 122.42 | 122.01 | 121.87 | 121.77 | 121.81 | 121.67 | 121.83 | 121.82 | 121.38 | 121.85 | 121.73 | 122 | 122.2 | 121.79 |
| 12.25 |   | 122.44 | 122.06 | 121.91 | 121.79 | 121.83 | 121.68 | 121.86 | 121.89 | 121.42 | 121.88 | 121.77 | 122.05 | 122.23 | 121.81 |
| 12.5 |   | 122.46 | 122.04 | 121.91 | 121.79 | 121.89 | 121.75 | 121.85 | 121.83 | 121.37 | 121.95 | 121.8 | 122.08 | 122.27 | 121.84 |
| 12.75 |   | 122.44 | 122.09 | 121.94 | 121.78 | 121.84 | 121.73 | 121.87 | 121.91 | 121.39 | 121.89 | 121.84 | 122.09 | 122.27 | 121.87 |
| 13 |   | 122.48 | 122.1 | 121.94 | 121.75 | 121.87 | 121.74 | 121.9 | 121.88 | 121.38 | 121.89 | 121.84 | 122.14 | 122.3 | 121.86 |
| 13.25 |   | 122.48 | 122.13 | 121.95 | 121.79 | 121.88 | 121.72 | 121.87 | 121.88 | 121.36 | 121.96 | 121.84 | 122.07 | 122.25 | 121.9 |
| 13.5 |   | 122.43 | 122.07 | 121.97 | 121.78 | 121.89 | 121.78 | 121.9 | 121.94 | 121.37 | 121.92 | 121.89 | 122.1 | 122.28 | 121.92 |
| 13.75 |   | 122.49 | 122.13 | 121.95 | 121.83 | 121.91 | 121.78 | 121.9 | 121.86 | 121.38 | 121.91 | 121.8 | 122.12 | 122.24 | 121.9 |
| 14 |   | 122.44 | 122.12 | 121.91 | 121.81 | 121.81 | 121.76 | 121.88 | 121.88 | 121.36 | 121.94 | 121.86 | 122.12 | 122.24 | 121.89 |

… (122 more rows and more columns in the original file)

… (8 more sheets in the original file: TD-2 data, TD-3 data, HP-1 data, HP-2 data, HP-3 data, Incubation data, Seal QC data, Water data)

## Retort2\_memo.docx

[Open the file](output/Retort2_memo.docx) · Word document, 42 KB

**To:** Laura Clark **Cc:** Richard Perry, Monique Hawkins **From:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ **Date:** November 16, 2026

#### In short

- **Retort 2 does not pass VP-26-031.** It meets four of the seven criteria and misses three.

- **8 of the 45 held batches got less than F0 6.0** in the slowest pouch. The other 37 got 7.1 or more, but that alone does not clear them.

- **The swells are leaking pouches, not undercooked ones: 97 of 98.** Lane 3 has made weak end seals since September 29, and Retort 2’s cooling water gets in through them. The one exception is in batch 26292‑2A, which was undercooked and something survived.

#### What needs a decision now

1.  **Three Retort 1 batches also come out under 6.0, and Retort 1 has been shipping.** 26278‑1A (Oct 5) at 4.3, 26294‑1B (Oct 21) at 5.5, 26299‑1A (Oct 26) at 4.2: 5,736 pouches. All three met the scheduled process on paper. I am fairly sure, not certain: this assumes chowder heats in Retort 1 as it did in our Retort 2 tests, and I found no heating test in Retort 1 since 2022. At the 2022 heating rate they would be 6.6 to 7.9. I would stop and trace them today and get Janet Spencer’s ruling, including whether this must be reported to FDA (21 CFR 108.35(d) and the Reportable Food Registry, which allows 24 hours).

2.  **Batch 26292‑2A: ask Back Cove for a botulinum toxin test and an identification on sample 04.** It grew a single gas-forming, spore-forming anaerobe from a sound pouch. A harmless relative is more likely, since F0 3.9 is above the 3 minutes or so normally taken as the botulinum minimum, but the report does not rule botulinum out and toxin was never tested. Nobody should open or taste these pouches.

3.  **Do not release held batches on F0 alone.** Section 7 of the protocol would allow it, and 28 of the 37 batches at 6.0 or more were packed with the weak lane 3 seals. Only nine batches show neither problem: 26264‑2B, 26265‑2A, 26265‑2B, 26266‑2A, 26267‑2A, 26267‑2B, 26268‑2A, 26271‑2A and 26271‑2B.

4.  **Lane 3 pouches have shipped from Retort 1 too.** Its 57 batches since September 29 (HC-284 and CC-284) used the same sealer. One swell in 5,700 lane 3 pouches incubated suggests about 5 leakers that would swell among those packed, and possibly as many as 26.

5.  **Decide whether to keep running HC-284 in either retort.** The scheduled process still allows a cook that delivers 3.9. I have no record after October 30 that lane 3 or the cooling tank was fixed: a lane 3 pouch opened at the end seal in the November 9 test, and the tank water was still dirty on November 5.

#### 1. VP-26-031, criterion by criterion

|     | **Criterion**                                           | **Met?** | **The number behind it**                                                                                                     |
|-----|---------------------------------------------------------|----------|------------------------------------------------------------------------------------------------------------------------------|
| A1  | All locations at 121.1 °C within 1.0 min of timer start | **NO**   | Basket 4, bottom centre (D19) took 2.75, 2.5 and 2.25 min. All other usable locations made it.                               |
| A2  | Spread 1.0 °C or less after 3.0 min                     | Yes      | 0.84, 0.80 and 0.75 °C at worst                                                                                              |
| A3  | Come-up 12.0 min or less                                | Yes      | 10.5, 10.25 and 10.75 min                                                                                                    |
| B1  | Three runs, 10 or more usable pouches each              | Yes      | 12, 11 and 12. One pouch leaked and is out.                                                                                  |
| B2  | Scheduled process gives slowest pouch F0 6.0 or more    | **NO**   | **3.9** at the process limits (35 °C start, 121.1 °C, 21.0 min). Even the fastest of the 35 pouches falls just short of 6.0. |
| B3  | Test pouches at the slowest location                    | **NO**   | All were in basket 2. The slowest location is D19, in basket 4.                                                              |
| B4  | Pouches filled to 290 g or more                         | Yes      | Lightest was 291 g                                                                                                           |

**Why this differs from the PASS on the summary tab (lowest 11.8).** That figure counts cooling, which the protocol does not allow, uses uncorrected thermocouples, and leaves out the slowest pouch (HP-2 P07) although nothing was wrong with it. The test cooks also ran hotter and started warmer than the scheduled process requires. On the protocol’s basis the lowest F0 measured was 8.9, and B2 has to be calculated at the limits. D19’s slow start was hidden because that thermocouple reads 0.8 °C high.

**Why the scheduled process falls short.** It rests on a 2022 test of recipe rev C. We now test rev F, and every pouch heated more slowly than the slowest one in 2022. The recipe is the likely reason, but I cannot prove it from these records. If it is, the gap applies to both retorts and is not a Retort 2 fault.

#### 2. F0 of the slowest pouch in each held batch

| **Batch**    | **F0**  | **6.0?** | **Batch**    | **F0**  | **6.0?** | **Batch**      | **F0**  | **6.0?** | **Batch**      | **F0**  | **6.0?** | **Batch**      | **F0**  | **6.0?** |
|--------------|---------|----------|--------------|---------|----------|----------------|---------|----------|----------------|---------|----------|----------------|---------|----------|
| **26264‑2A** | **4.5** | **NO**   | 26271‑2A     | 8.2     | Yes      | 26280‑2A\*     | 8.6     | Yes      | 26289‑2A       | 7.5     | Yes      | 26296‑2A\*     | 7.8     | Yes      |
| 26264‑2B     | 8.3     | Yes      | 26271‑2B     | 7.8     | Yes      | **26281‑2A**\* | **5.2** | **NO**   | 26289‑2B       | 8.0     | Yes      | 26299‑2A       | 7.8     | Yes      |
| 26265‑2A     | 7.7     | Yes      | 26272‑2A     | 7.3     | Yes      | 26281‑2B\*     | 7.6     | Yes      | **26292‑2A**\* | **3.9** | **NO**   | 26299‑2B       | 8.5     | Yes      |
| 26265‑2B     | 7.9     | Yes      | 26273‑2A\*   | 7.1     | Yes      | 26282‑2A\*     | 7.7     | Yes      | 26292‑2B       | 8.3     | Yes      | 26300‑2A       | 8.3     | Yes      |
| 26266‑2A     | 7.9     | Yes      | 26274‑2A\*   | 7.9     | Yes      | 26286‑2A\*     | 7.7     | Yes      | 26293‑2A       | 7.8     | Yes      | **26300‑2B**   | **4.9** | **NO**   |
| 26267‑2A     | 7.8     | Yes      | 26275‑2A\*   | 8.0     | Yes      | 26287‑2A\*     | 8.2     | Yes      | **26293‑2B**   | **5.6** | **NO**   | 26301‑2A\*     | 8.3     | Yes      |
| 26267‑2B     | 7.8     | Yes      | **26278‑2A** | **4.7** | **NO**   | 26287‑2B\*     | 9.3     | Yes      | 26294‑2A\*     | 7.9     | Yes      | **26302‑2A**\* | **5.7** | **NO**   |
| 26268‑2A     | 8.8     | Yes      | 26279‑2A     | 7.8     | Yes      | 26288‑2A       | 8.0     | Yes      | 26295‑2A\*     | 8.5     | Yes      | 26302‑2B\*     | 7.3     | Yes      |
| **26268‑2B** | **5.7** | **NO**   | 26279‑2B\*   | 8.5     | Yes      | 26288‑2B       | 7.6     | Yes      | 26295‑2B\*     | 7.5     | Yes      | 26303‑2A\*     | 7.6     | Yes      |

\* Swells found in the 35 °C incubation, from any cause. Minutes; batch numbers run in date order, September 21 to October 30.

Each figure takes the slowest of our 35 test pouches and puts it through that batch’s own coldest pouch temperature, retort temperature and cook time. All eight failures ran on low steam pressure (84 to 90 psi; normal is 98 to 105) with cooks of about 21 minutes. All 45 are recorded as within the scheduled process.

**How sure.** The method matches the measured F0 of all 35 test pouches within 0.3% and gives 6.15 for the 2022 pouch, against 6.1 printed on the scheduled process. The 37 are safe against the assumptions I tried: even at the slow D19 location the lowest is 6.6. The closest failures are 26268‑2B, 26293‑2B and 26302‑2A, at 5.6 to 5.7. They reach 6.2 to 6.4 only if the slowest pouch is thrown out or the PLC temperature is used, and neither is justified: the PLC probe on Retort 2 reads 0.5 °C higher than the calibrated thermometer.

#### 3. Why the pouches swell

It takes two faults together: weak lane 3 seals, and cooling water with no free chlorine.

| **Retort 2 batches**                                            | **Batches** | **Lane 3 swells / pouches incubated**                  |
|-----------------------------------------------------------------|-------------|--------------------------------------------------------|
| Good lane 3 seals (to Sept 28), free chlorine 0.5 ppm or more   | 6           | 0 / 1,200                                              |
| Good lane 3 seals (to Sept 28), free chlorine 0.15 ppm or less  | 5           | 0 / 1,000                                              |
| Weak lane 3 seals (from Sept 29), free chlorine 0.5 ppm or more | 16          | 1 / 3,200                                              |
| **Weak lane 3 seals, free chlorine 0.15 ppm or less**           | **18**      | **94 / 3,600. Every one of the 18 batches had swells** |

- **Seals.** The upper jaw insert on lane 3 was replaced on September 29. Lane 3 burst strength fell that morning from 27 psi to 18 and has averaged 19 since, with 73 of 115 pouches under the 20 psi limit. QC passed every shift because the form averages all four lanes.

- **Water.** Free chlorine in the tank is typically gone by Wednesday and stays gone until the tank is next dumped. The log shows “within limit” because the limit is on total chlorine. The lab found 38,000 CFU/mL in the tank and the same kinds of organism in the pouches. City water on Retort 1 was clean.

- **Not the cook.** 13 of the 14 swells tested held mixed bacteria or yeast that die long before F0 6.0, so they got in afterwards. All four lanes get the same cook, yet 95 of the 98 swells are lane 3.

- **Not the film.** The new lot went on all four lanes on September 28. Lane 3 was normal that day, and lanes 1, 2 and 4 have stayed at 27 psi on the same film.

- **The exception, 26292‑2A.** Lane 1, strong seal, no leak, chlorinated water, one organism, and the lowest F0 of all 45 (3.9). That is what an undercook looks like.

**How sure.** Very sure on leaks and cooling water. Sure on timing that the jaw insert started it, though nobody has reported inspecting it. The lab tested 14 swells; the 85 it did not test are all lane 3 and fit the same pattern. The two flat, sour pouches in its report (samples 15 and 16) are a separate matter: their organism grew only at 55 °C, so it counts only if product is stored hot.
