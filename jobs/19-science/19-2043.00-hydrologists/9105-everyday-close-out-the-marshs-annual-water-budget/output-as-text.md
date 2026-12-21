# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SawmillMarsh\_Water\_Budget\_WY2026.xlsx

[Open the file](output/SawmillMarsh_Water_Budget_WY2026.xlsx) · Excel workbook, 1.5 MB

**Sheet: Read\_me**

| Sawmill Marsh water budget, Water Year 2026 |   |
|---|---|
| Woody Ridge Water &amp; Sanitation District. Work order WO-2026-1187. Computed under Exhibit B, Rev. 2, Cooperative Agreement CA-2019-03. |   |
| Tabs |   |
| Monthly\_budget | Monthly and annual budget, WY2025 totals, uncertainty and arithmetic checks. |
| Commitments | Status of each Section 4 commitment, with dates, shortfall and the June and July comparison. |
| Daily | One row per day: stage, storage, area, weir outflow, inflow, precipitation, ET. Estimated days in yellow. |
| Hourly | Correction, corrected stage, notch, head and discharge for each logger reading. |
| Field\_visits | Clyde Oliver's field log, the correction at each visit, and the tank checks beside the rating. |
| Settings | Every coefficient, notch setting, ice date and threshold, with its source. |
| Stage\_table | 2019 stage-area-storage table. |
| Raw\_logger, Raw\_flows, Raw\_weather | The records as received. Values unchanged. |
| Cause\_check | Side calculation on the cause of the missed bench days. Not used in the budget or the statement. |
| GM\_only | For the General Manager. Delete before sharing the workbook; nothing depends on it. |
| To trace a monthly figure |   |
| 1 | Monthly\_budget sums (or averages) the matching Daily column for the month in column A. |
| 2 | Each Daily row reads its inflow from the same row of Raw\_flows, its weather from Raw\_weather by date, and its stage and discharge from the 24 Hourly rows with that date. |
| 3 | Each Hourly row reads the same row of Raw\_logger. The correction comes from Field\_visits and the notch from Settings. |
| Estimated days: 15 |   |
| Weir outflow, 10 days | January 9 to 18, 2026. Notch iced. Straight line from January 8 to January 19 (Exhibit B 3.3). |
| Inflow, 5 days | February 11 to 15, 2026. FM-2 out. FM-1 less FM-3 less FM-4 (Exhibit B 3.4). |
| One filled hour | March 24, 2026, 10:00. Logger out of the water for cleaning. Midpoint of the 09:00 and 11:00 corrected stages. The day is not counted as estimated. |
| Choices made where the records left room |   |
| First good day after ice | The log gives ice through January 18 and the notch chipped clear "first thing" on the 19th, so January 19 is the first good day. Using January 20 instead lowers January outflow by 0.04 ac-ft and moves the annual rate from 0.0144 to 0.0145 ft/day. Change Settings B19 to test it. |
| Plate changes | The new notch applies from the logged time: November 4 from 11:00 and March 24 from 10:30. |
| Reading at the time of a visit | Uses the as-found correction. The as-left correction applies from the next hour. |
| Before the first visit | October 1, 2025, 00:00 to 09:00 uses the correction found at 09:00, which was zero. |
| Bench days required | 90 percent of 122 is 109.8, taken as 110 days, as in last year's statement. |
| Colors |   |
| Blue text | Typed from a source record. |
| Black text | Formula. |
| Yellow fill | Estimated. |
| Red fill | Below the bench edge in the habitat season, commitment missed, or rate above the action level. |

**Sheet: Monthly\_budget**

| Monthly water budget, Water Year 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Volumes in ac-ft. Net seepage = inflow + precipitation - ET - weir outflow - storage change (Exhibit B 3.8). Positive seepage is water lost. Red = rate above the action level. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Full precision is kept in the cells; the display matches the statement. WY2025 is copied from last year's statement. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Reclaimed inflow | Precip. | ET | Weir outflow | Storage change | Net seepage | Mean wetted area (ac) | Seepage rate (ft/day) | Days | Storage at start | Storage at end | Days with estimated inflow | Days with estimated weir outflow | Estimated inflow (ac-ft) | Estimated weir outflow (ac-ft) |
| 2025-10-01 | 8.4275 | 1.339 | 2.7444 | 3.7748 | 0.0285 | 3.2188 | 9.4567 | 0.011 | 31 | 14.086 | 14.1145 | 0 | 0 | 0 | 0 |
| 2025-11-01 | 10.4333 | 1.0403 | 1.2375 | 9.1376 | -1.9636 | 3.0621 | 9.0889 | 0.0112 | 30 | 14.1145 | 12.1509 | 0 | 0 | 0 | 0 |
| 2025-12-01 | 11.2576 | 1.4317 | 0.7251 | 8.5797 | 0.1045 | 3.28 | 9.0037 | 0.0118 | 31 | 12.1509 | 12.2553 | 0 | 0 | 0 | 0 |
| 2026-01-01 | 11.5089 | 1.133 | 0.7806 | 9.1565 | 0.2229 | 2.482 | 9.0247 | 0.0089 | 31 | 12.2553 | 12.4782 | 0 | 10 | 0 | 2.8777 |
| 2026-02-01 | 10.3219 | 1.648 | 1.0311 | 8.1453 | -0.1429 | 2.9364 | 9.0191 | 0.0116 | 28 | 12.4782 | 12.3353 | 5 | 0 | 1.8269 | 0 |
| 2026-03-01 | 10.6058 | 1.2463 | 2.1279 | 5.2877 | 0.9982 | 3.4383 | 8.9614 | 0.0124 | 31 | 12.3353 | 13.3335 | 0 | 0 | 0 | 0 |
| 2026-04-01 | 8.7325 | 0.8343 | 3.6656 | 2.0063 | 0.5535 | 3.3414 | 9.3432 | 0.0119 | 30 | 13.3335 | 13.887 | 0 | 0 | 0 | 0 |
| 2026-05-01 | 8.3431 | 0.309 | 5.4343 | 0.7751 | -1.3118 | 3.7545 | 9.2173 | 0.0131 | 31 | 13.887 | 12.5751 | 0 | 0 | 0 | 0 |
| 2026-06-01 | 6.0696 | 0.103 | 6.0128 | 0.001 | -5.0621 | 5.2209 | 8.2348 | 0.0211 | 30 | 12.5751 | 7.5131 | 0 | 0 | 0 | 0 |
| 2026-07-01 | 6.5205 | 2.5647 | 4.5366 | 0 | -0.2469 | 4.7955 | 7.0626 | 0.0219 | 31 | 7.5131 | 7.2662 | 0 | 0 | 0 | 0 |
| 2026-08-01 | 7.7468 | 2.8016 | 3.9096 | 0 | 1.5705 | 5.0683 | 7.6863 | 0.0213 | 31 | 7.2662 | 8.8366 | 0 | 0 | 0 | 0 |
| 2026-09-01 | 8.2522 | 1.545 | 3.2456 | 0 | 1.4187 | 5.133 | 8.059 | 0.0212 | 30 | 8.8366 | 10.2553 | 0 | 0 | 0 | 0 |
| WY2026 | 108.22 | 15.9959 | 35.4512 | 46.864 | -3.8307 | 45.7311 | 8.677 | 0.0144 | 365 | 14.086 | 10.2553 | 5 | 10 | 1.8269 | 2.8777 |
| WY2025 | 112.6 | 19.9 | 37.8 | 53.7 | 1.6 | 39.4 | 9.15 | 0.0118 | 365 |   |   |   |   |   |   |
| Yellow = month includes estimated days. The January rate is probably too low: outflow under the ice, filled by straight-line interpolation as Exhibit B 3.3 requires, is likely overstated, and seepage is the remainder. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Uncertainty of annual seepage (Exhibit B 3.9) |   |   |   |   |   | Checks |   |   |   |   |   |   |   |   |   |
| Component | Annual volume (ac-ft) | Uncertainty (ac-ft) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Inflow | 108.22 | 3.2466 |   |   |   | Days in the year |   |   |   |   | 365 | OK |   |   |   |
| Precip. | 15.9959 | 1.5996 |   |   |   | Days with fewer than 24 hourly readings |   |   |   |   | 0 | OK |   |   |   |
| ET | 35.4512 | 5.3177 |   |   |   | Annual storage change less closing minus opening storage (ac-ft) |   |   |   |   | 0 | OK |   |   |   |
| Weir outflow | 46.864 | 3.7491 |   |   |   | Annual inflow less sum of the daily column (ac-ft) |   |   |   |   | 0 | OK |   |   |   |
| Storage change | -3.8307 | 0.2 |   |   |   | FM-2 less (FM-1 - FM-3 - FM-4), mean of metered days (kgal/day) |   |   |   |   | 0.0256 | OK |   |   |   |
| Combined |   | 7.448 | ac-ft |   |   | Same, largest daily difference, either way (kgal) |   |   |   |   | 3.7 | OK |   |   |   |
| As a rate |   | 0.0024 | ft/day |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Commitments**

| Status of the Section 4 commitments |   |   |   |   |   |
|---|---|---|---|---|---|
| Exhibit B, Rev. 2, Section 4. All values are live from Daily and Monthly\_budget. |   |   |   |   |   |
| 4.1 Reclaimed water delivered, each habitat month |   |   |   |   |   |
| Month | Delivered (ac-ft) | Days at Stage 2 or higher | Minimum (ac-ft) | Margin (ac-ft) | Status |
| 2026-04-01 | 8.7325 | 0 | 7.5 | 1.2325 | Met |
| 2026-05-01 | 8.3431 | 0 | 7.5 | 0.8431 | Met |
| 2026-06-01 | 6.0696 | 30 | 5.5 | 0.5696 | Met |
| 2026-07-01 | 6.5205 | 31 | 5.5 | 1.0205 | Met |
| 4.2 Bench inundation, April 1 to July 31 |   |   |   |   |   |
| Days in habitat season | 122 |   |   |   |   |
| Days required at or above 2.00 ft | 110 |   |   |   |   |
| Days at or above 2.00 ft | 87 |   |   |   |   |
| Share of season | 0.7131 |   |   |   |   |
| Shortfall (days) | 23 |   |   |   | Missed |
| Days below 2.00 ft | 35 |   |   |   |   |
| First day below | 2026-06-27 |   |   |   |   |
| Last day below, within the season | 2026-07-31 |   |   |   |   |
| Lowest daily mean stage in the season (ft) | 1.7305 |   |   |   |   |
| Date of lowest | 2026-07-25 |   |   |   |   |
| First day back at or above 2.00 ft after the season | 2026-08-07 |   |   |   |   |
| Last day with any flow over the weir | 2026-06-02 |   |   |   |   |
| 4.3 Nest flooding, May 1 to July 31 |   |   |   |   |   |
| Largest rise in mean stage over 7 days (ft) | 0.1762 |   |   |   | Met |
| Date | 2026-07-28 |   |   |   |   |
| 4.4 Seepage action level, all year |   |   |   |   |   |
| Month | Rate (ft/day) | Above 0.0150? | Second month in a row? |   |   |
| 2025-10-01 | 0.011 | No | No |   | Action level passed |
| 2025-11-01 | 0.0112 | No | No |   |   |
| 2025-12-01 | 0.0118 | No | No |   |   |
| 2026-01-01 | 0.0089 | No | No |   |   |
| 2026-02-01 | 0.0116 | No | No |   |   |
| 2026-03-01 | 0.0124 | No | No |   |   |
| 2026-04-01 | 0.0119 | No | No |   |   |
| 2026-05-01 | 0.0131 | No | No |   |   |
| 2026-06-01 | 0.0211 | Yes | No |   |   |
| 2026-07-01 | 0.0219 | Yes | Yes |   |   |
| 2026-08-01 | 0.0213 | Yes | Yes |   |   |
| 2026-09-01 | 0.0212 | Yes | Yes |   |   |
| Passing the level requires notice in the annual statement and a berm inspection completed within 30 days after it is issued. |   |   |   |   |   |
| 4.5 Cause of the missed days: June and July beside last year |   |   |   |   |   |
| June plus July (ac-ft) | WY2026 | WY2025 | Difference |   |   |
| Reclaimed inflow | 12.5901 | 16.1 | -3.5099 |   |   |
| Precip. | 2.6677 | 2.9 | -0.2323 |   |   |
| ET | 10.5494 | 11.8 | -1.2506 |   |   |
| Weir outflow | 0.001 | 0.4 | -0.399 |   |   |
| Net seepage | 10.0164 | 6.4 | 3.6164 |   |   |
| WY2025 figures are the June and July rows of last year's statement. A daily what-if on the same question is on Cause\_check. |   |   |   |   |   |

**Sheet: Daily**

| Daily record |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Row n here is row n of Raw\_flows. Yellow = estimated value. Estimated days are named in column X. Red = below the bench edge in the habitat season. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Volumes in ac-ft. ET = ETo x K x wetted area. Precipitation = depth x 12.36 ac. Both per Exhibit B section 3. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Month | Hourly readings (count) | Daily mean stage (ft) | Stage at 00:00 (ft) | Storage at 00:00 (ac-ft) | Wetted area at mean stage (ac) | Weir notch, end of day (ft) | Discharge from rating (cfs) | Discharge used (cfs) | Weir outflow (ac-ft) | FM-2 metered (kgal) | FM-1 less FM-3 less FM-4 (kgal) | FM-2 minus column M (kgal) | Inflow used (kgal) | Reclaimed inflow (ac-ft) |
| 2025-10-01 | 2025-10-01 | 24 | 2.6978 | 2.7 | 14.086 | 9.3857 | 2.5 | 0.0448 | 0.0448 | 0.0888 | 89.8 | 89.3 | 0.5 | 89.8 | 0.2756 |
| 2025-10-02 | 2025-10-01 | 24 | 2.6943 | 2.6942 | 14.032 | 9.3792 | 2.5 | 0.0429 | 0.0429 | 0.085 | 82.2 | 82.9 | -0.7 | 82.2 | 0.2523 |
| 2025-10-03 | 2025-10-01 | 24 | 2.6917 | 2.6895 | 13.9882 | 9.3743 | 2.5 | 0.0414 | 0.0414 | 0.0822 | 83.4 | 83.6 | -0.2 | 83.4 | 0.2559 |
| 2025-10-04 | 2025-10-01 | 24 | 2.6907 | 2.6888 | 13.9817 | 9.3724 | 2.5 | 0.0409 | 0.0409 | 0.0812 | 95.5 | 97.6 | -2.1 | 95.5 | 0.2931 |
| 2025-10-05 | 2025-10-01 | 24 | 2.7117 | 2.6891 | 13.9844 | 9.4227 | 2.5 | 0.0532 | 0.0532 | 0.1056 | 96.4 | 96.3 | 0.1 | 96.4 | 0.2958 |
| 2025-10-06 | 2025-10-01 | 24 | 2.7297 | 2.7334 | 14.4039 | 9.4732 | 2.5 | 0.0649 | 0.0649 | 0.1287 | 90 | 89.4 | 0.6 | 90 | 0.2762 |
| 2025-10-07 | 2025-10-01 | 24 | 2.7398 | 2.7257 | 14.3305 | 9.5014 | 2.5 | 0.0723 | 0.0723 | 0.1434 | 87.1 | 87.4 | -0.3 | 87.1 | 0.2673 |
| 2025-10-08 | 2025-10-01 | 24 | 2.7477 | 2.7489 | 14.5524 | 9.5235 | 2.5 | 0.0782 | 0.0782 | 0.1551 | 85.2 | 87.3 | -2.1 | 85.2 | 0.2615 |
| 2025-10-09 | 2025-10-01 | 24 | 2.7393 | 2.7442 | 14.5076 | 9.5 | 2.5 | 0.0718 | 0.0718 | 0.1424 | 87.4 | 89.1 | -1.7 | 87.4 | 0.2682 |
| 2025-10-10 | 2025-10-01 | 24 | 2.7318 | 2.7375 | 14.4437 | 9.4792 | 2.5 | 0.0664 | 0.0664 | 0.1317 | 89.3 | 89.5 | -0.2 | 89.3 | 0.2741 |
| 2025-10-11 | 2025-10-01 | 24 | 2.7257 | 2.7258 | 14.3321 | 9.4619 | 2.5 | 0.0621 | 0.0621 | 0.1232 | 98.1 | 97.4 | 0.7 | 98.1 | 0.3011 |
| 2025-10-12 | 2025-10-01 | 24 | 2.7211 | 2.7221 | 14.2968 | 9.4491 | 2.5 | 0.059 | 0.059 | 0.117 | 92.1 | 93.5 | -1.4 | 92.1 | 0.2826 |
| 2025-10-13 | 2025-10-01 | 24 | 2.7159 | 2.7174 | 14.2519 | 9.4345 | 2.5 | 0.0556 | 0.0556 | 0.1103 | 82.9 | 83.1 | -0.2 | 82.9 | 0.2544 |
| 2025-10-14 | 2025-10-01 | 24 | 2.7096 | 2.7117 | 14.1976 | 9.4169 | 2.5 | 0.0517 | 0.0517 | 0.1026 | 82.6 | 81.6 | 1 | 82.6 | 0.2535 |
| 2025-10-15 | 2025-10-01 | 24 | 2.7324 | 2.703 | 14.1146 | 9.4807 | 2.5 | 0.0672 | 0.0672 | 0.1334 | 83.2 | 82.8 | 0.4 | 83.2 | 0.2553 |
| 2025-10-16 | 2025-10-01 | 24 | 2.7534 | 2.7583 | 14.6415 | 9.5396 | 2.5 | 0.0828 | 0.0828 | 0.1642 | 87.8 | 87.3 | 0.5 | 87.8 | 0.2694 |
| 2025-10-17 | 2025-10-01 | 24 | 2.7521 | 2.7496 | 14.5586 | 9.536 | 2.5 | 0.0817 | 0.0817 | 0.1621 | 87.7 | 87 | 0.7 | 87.7 | 0.2691 |
| 2025-10-18 | 2025-10-01 | 24 | 2.7528 | 2.7559 | 14.6185 | 9.5378 | 2.5 | 0.0822 | 0.0822 | 0.1631 | 101.8 | 100.7 | 1.1 | 101.8 | 0.3124 |
| 2025-10-19 | 2025-10-01 | 24 | 2.7474 | 2.7522 | 14.5832 | 9.5226 | 2.5 | 0.078 | 0.078 | 0.1546 | 91.6 | 91.6 | 0 | 91.6 | 0.2811 |
| 2025-10-20 | 2025-10-01 | 24 | 2.7392 | 2.7445 | 14.5098 | 9.4997 | 2.5 | 0.0717 | 0.0717 | 0.1423 | 84.1 | 83.7 | 0.4 | 84.1 | 0.2581 |
| 2025-10-21 | 2025-10-01 | 24 | 2.7334 | 2.7358 | 14.4268 | 9.4836 | 2.5 | 0.0675 | 0.0675 | 0.1339 | 94.3 | 94.7 | -0.4 | 94.3 | 0.2894 |
| 2025-10-22 | 2025-10-01 | 24 | 2.7303 | 2.7331 | 14.401 | 9.4748 | 2.5 | 0.0653 | 0.0653 | 0.1295 | 91.9 | 92.5 | -0.6 | 91.9 | 0.282 |
| 2025-10-23 | 2025-10-01 | 24 | 2.7276 | 2.7283 | 14.3562 | 9.4672 | 2.5 | 0.0634 | 0.0634 | 0.1257 | 87.3 | 87 | 0.3 | 87.3 | 0.2679 |
| 2025-10-24 | 2025-10-01 | 24 | 2.7223 | 2.7206 | 14.2827 | 9.4524 | 2.5 | 0.0598 | 0.0598 | 0.1186 | 83.2 | 82.7 | 0.5 | 83.2 | 0.2553 |
| 2025-10-25 | 2025-10-01 | 24 | 2.7201 | 2.7159 | 14.2379 | 9.4463 | 2.5 | 0.0584 | 0.0584 | 0.1158 | 93.5 | 92.7 | 0.8 | 93.5 | 0.2869 |
| 2025-10-26 | 2025-10-01 | 24 | 2.7188 | 2.7192 | 14.2693 | 9.4427 | 2.5 | 0.0575 | 0.0575 | 0.1141 | 89 | 89.2 | -0.2 | 89 | 0.2731 |
| 2025-10-27 | 2025-10-01 | 24 | 2.716 | 2.7205 | 14.2816 | 9.4347 | 2.5 | 0.0557 | 0.0557 | 0.1104 | 87 | 87.1 | -0.1 | 87 | 0.267 |
| 2025-10-28 | 2025-10-01 | 24 | 2.7138 | 2.7138 | 14.2177 | 9.4287 | 2.5 | 0.0543 | 0.0543 | 0.1077 | 84.4 | 84.2 | 0.2 | 84.4 | 0.259 |
| 2025-10-29 | 2025-10-01 | 24 | 2.7105 | 2.7141 | 14.2205 | 9.4195 | 2.5 | 0.0523 | 0.0523 | 0.1037 | 87.5 | 86.4 | 1.1 | 87.5 | 0.2685 |
| 2025-10-30 | 2025-10-01 | 24 | 2.7079 | 2.7104 | 14.1851 | 9.4121 | 2.5 | 0.0506 | 0.0506 | 0.1004 | 88.7 | 88.9 | -0.2 | 88.7 | 0.2722 |
| 2025-10-31 | 2025-10-01 | 24 | 2.7059 | 2.7087 | 14.1689 | 9.4065 | 2.5 | 0.0494 | 0.0494 | 0.0981 | 81.1 | 82.4 | -1.3 | 81.1 | 0.2489 |
| 2025-11-01 | 2025-11-01 | 24 | 2.7096 | 2.703 | 14.1145 | 9.417 | 2.5 | 0.0517 | 0.0517 | 0.1026 | 116.1 | 115.8 | 0.3 | 116.1 | 0.3563 |
| 2025-11-02 | 2025-11-01 | 24 | 2.7243 | 2.7143 | 14.2221 | 9.458 | 2.5 | 0.0612 | 0.0612 | 0.1214 | 119.2 | 119.4 | -0.2 | 119.2 | 0.3658 |
| 2025-11-03 | 2025-11-01 | 24 | 2.7369 | 2.7346 | 14.4155 | 9.4933 | 2.5 | 0.07 | 0.07 | 0.1389 | 115.9 | 115.4 | 0.5 | 115.9 | 0.3557 |
| 2025-11-04 | 2025-11-01 | 24 | 2.7284 | 2.7409 | 14.4755 | 9.4696 | 2.2 | 0.2973 | 0.2973 | 0.5897 | 105.3 | 105.4 | -0.1 | 105.3 | 0.3232 |
| 2025-11-05 | 2025-11-01 | 24 | 2.6658 | 2.695 | 14.0396 | 9.3251 | 2.2 | 0.3753 | 0.3753 | 0.7445 | 114.5 | 113.8 | 0.7 | 114.5 | 0.3514 |
| 2025-11-06 | 2025-11-01 | 24 | 2.6183 | 2.637 | 13.5007 | 9.2347 | 2.2 | 0.2871 | 0.2871 | 0.5694 | 110.9 | 110.3 | 0.6 | 110.9 | 0.3403 |
| 2025-11-07 | 2025-11-01 | 24 | 2.5832 | 2.595 | 13.1115 | 9.1631 | 2.2 | 0.231 | 0.231 | 0.4582 | 110.7 | 110.8 | -0.1 | 110.7 | 0.3397 |
| 2025-11-08 | 2025-11-01 | 24 | 2.5584 | 2.569 | 12.8752 | 9.1085 | 2.2 | 0.1956 | 0.1956 | 0.388 | 111.2 | 110.4 | 0.8 | 111.2 | 0.3413 |
| 2025-11-09 | 2025-11-01 | 24 | 2.5389 | 2.548 | 12.6843 | 9.0656 | 2.2 | 0.1702 | 0.1702 | 0.3377 | 110.3 | 109.6 | 0.7 | 110.3 | 0.3385 |
| 2025-11-10 | 2025-11-01 | 24 | 2.5493 | 2.534 | 12.5571 | 9.0884 | 2.2 | 0.1836 | 0.1836 | 0.3642 | 119 | 119.5 | -0.5 | 119 | 0.3652 |
| 2025-11-11 | 2025-11-01 | 24 | 2.5571 | 2.564 | 12.8298 | 9.1057 | 2.2 | 0.1938 | 0.1938 | 0.3845 | 113.9 | 114.4 | -0.5 | 113.9 | 0.3495 |
| 2025-11-12 | 2025-11-01 | 24 | 2.5403 | 2.548 | 12.6843 | 9.0687 | 2.2 | 0.172 | 0.172 | 0.3412 | 108.3 | 109 | -0.7 | 108.3 | 0.3324 |
| 2025-11-13 | 2025-11-01 | 24 | 2.5243 | 2.529 | 12.5116 | 9.0334 | 2.2 | 0.1526 | 0.1526 | 0.3026 | 105.8 | 104.9 | 0.9 | 105.8 | 0.3247 |
| 2025-11-14 | 2025-11-01 | 24 | 2.5168 | 2.515 | 12.3843 | 9.017 | 2.2 | 0.144 | 0.144 | 0.2856 | 121.1 | 121 | 0.1 | 121.1 | 0.3716 |
| 2025-11-15 | 2025-11-01 | 24 | 2.5132 | 2.52 | 12.4298 | 9.0091 | 2.2 | 0.14 | 0.14 | 0.2776 | 116.9 | 115.9 | 1 | 116.9 | 0.3588 |
| 2025-11-16 | 2025-11-01 | 24 | 2.5088 | 2.512 | 12.3571 | 8.9992 | 2.2 | 0.135 | 0.135 | 0.2679 | 121.5 | 121.6 | -0.1 | 121.5 | 0.3729 |
| 2025-11-17 | 2025-11-01 | 24 | 2.5036 | 2.505 | 12.2934 | 8.988 | 2.2 | 0.1296 | 0.1296 | 0.257 | 114.8 | 115.5 | -0.7 | 114.8 | 0.3523 |
| 2025-11-18 | 2025-11-01 | 24 | 2.4973 | 2.502 | 12.2662 | 8.9717 | 2.2 | 0.123 | 0.123 | 0.244 | 107.2 | 107.2 | 0 | 107.2 | 0.329 |
| 2025-11-19 | 2025-11-01 | 24 | 2.4921 | 2.492 | 12.1774 | 8.9556 | 2.2 | 0.1177 | 0.1177 | 0.2335 | 108.8 | 108.1 | 0.7 | 108.8 | 0.3339 |
| 2025-11-20 | 2025-11-01 | 24 | 2.4875 | 2.49 | 12.1597 | 8.9413 | 2.2 | 0.1132 | 0.1132 | 0.2244 | 110.3 | 111.8 | -1.5 | 110.3 | 0.3385 |
| 2025-11-21 | 2025-11-01 | 24 | 2.4827 | 2.484 | 12.1067 | 8.9265 | 2.2 | 0.1086 | 0.1086 | 0.2154 | 104.8 | 105.8 | -1 | 104.8 | 0.3216 |
| 2025-11-22 | 2025-11-01 | 24 | 2.4823 | 2.482 | 12.0891 | 8.9251 | 2.2 | 0.1081 | 0.1081 | 0.2145 | 121.9 | 122.9 | -1 | 121.9 | 0.3741 |
| 2025-11-23 | 2025-11-01 | 24 | 2.5063 | 2.481 | 12.0802 | 8.9938 | 2.2 | 0.1328 | 0.1328 | 0.2635 | 114.3 | 116.2 | -1.9 | 114.3 | 0.3508 |
| 2025-11-24 | 2025-11-01 | 24 | 2.5257 | 2.527 | 12.4934 | 9.0366 | 2.2 | 0.1542 | 0.1542 | 0.3059 | 113.3 | 114.5 | -1.2 | 113.3 | 0.3477 |
| 2025-11-25 | 2025-11-01 | 24 | 2.515 | 2.516 | 12.3934 | 9.0131 | 2.2 | 0.142 | 0.142 | 0.2817 | 103 | 103.1 | -0.1 | 103 | 0.3161 |

… (310 more rows and more columns in the original file)

**Sheet: Hourly**

| Hourly stage correction and weir discharge |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Row n here is row n of Raw\_logger and line n of the logger CSV. All times MST. Last row used in the water year is 2026-09-30 23:00; 2026-10-01 00:00 closes storage. |   |   |   |   |   |   |   |   |   |
| Correction runs in a straight line from the as-left value at visit n to the as-found value at visit n+1. Q = 2.49 x H^2.48 cfs, H = stage minus notch. |   |   |   |   |   |   |   |   |   |
| Discharge here is the rating applied to every hour, including the iced days. The Daily tab replaces those days (column J). |   |   |   |   |   |   |   |   |   |
| Date and time (MST) | Day | Logger stage, raw (ft) | Last visit before this hour (no.) | Correction (ft) | Reading filled? | Corrected stage (ft) | Weir notch (ft) | Head H (ft) | Computed discharge Q (cfs) |
| 2025-10-01 | 2025-10-01 | 2.7 | 0 | 0 |   | 2.7 | 2.5 | 0.2 | 0.046 |
| 2025-10-01 01:00 | 2025-10-01 | 2.699 | 0 | 0 |   | 2.699 | 2.5 | 0.199 | 0.0454 |
| 2025-10-01 02:00 | 2025-10-01 | 2.705 | 0 | 0 |   | 2.705 | 2.5 | 0.205 | 0.0489 |
| 2025-10-01 03:00 | 2025-10-01 | 2.697 | 0 | 0 |   | 2.697 | 2.5 | 0.197 | 0.0443 |
| 2025-10-01 04:00 | 2025-10-01 | 2.702 | 0 | 0 |   | 2.702 | 2.5 | 0.202 | 0.0471 |
| 2025-10-01 05:00 | 2025-10-01 | 2.701 | 0 | 0 |   | 2.701 | 2.5 | 0.201 | 0.0466 |
| 2025-10-01 06:00 | 2025-10-01 | 2.701 | 0 | 0 |   | 2.701 | 2.5 | 0.201 | 0.0466 |
| 2025-10-01 07:00 | 2025-10-01 | 2.704 | 0 | 0 |   | 2.704 | 2.5 | 0.204 | 0.0483 |
| 2025-10-01 08:00 | 2025-10-01 | 2.698 | 0 | 0 |   | 2.698 | 2.5 | 0.198 | 0.0449 |
| 2025-10-01 09:00 | 2025-10-01 | 2.7 | 0 | 0 |   | 2.7 | 2.5 | 0.2 | 0.046 |
| 2025-10-01 10:00 | 2025-10-01 | 2.701 | 1 | 0 |   | 2.701 | 2.5 | 0.201 | 0.0466 |
| 2025-10-01 11:00 | 2025-10-01 | 2.703 | 1 | 0 |   | 2.703 | 2.5 | 0.203 | 0.0477 |
| 2025-10-01 12:00 | 2025-10-01 | 2.699 | 1 | 0 |   | 2.699 | 2.5 | 0.199 | 0.0455 |
| 2025-10-01 13:00 | 2025-10-01 | 2.7 | 1 | 0 |   | 2.7 | 2.5 | 0.2 | 0.046 |
| 2025-10-01 14:00 | 2025-10-01 | 2.693 | 1 | 0.0001 |   | 2.6931 | 2.5 | 0.1931 | 0.0421 |
| 2025-10-01 15:00 | 2025-10-01 | 2.693 | 1 | 0.0001 |   | 2.6931 | 2.5 | 0.1931 | 0.0421 |
| 2025-10-01 16:00 | 2025-10-01 | 2.697 | 1 | 0.0001 |   | 2.6971 | 2.5 | 0.1971 | 0.0444 |
| 2025-10-01 17:00 | 2025-10-01 | 2.693 | 1 | 0.0001 |   | 2.6931 | 2.5 | 0.1931 | 0.0422 |
| 2025-10-01 18:00 | 2025-10-01 | 2.694 | 1 | 0.0001 |   | 2.6941 | 2.5 | 0.1941 | 0.0427 |
| 2025-10-01 19:00 | 2025-10-01 | 2.696 | 1 | 0.0001 |   | 2.6961 | 2.5 | 0.1961 | 0.0438 |
| 2025-10-01 20:00 | 2025-10-01 | 2.69 | 1 | 0.0001 |   | 2.6901 | 2.5 | 0.1901 | 0.0406 |
| 2025-10-01 21:00 | 2025-10-01 | 2.692 | 1 | 0.0001 |   | 2.6921 | 2.5 | 0.1921 | 0.0416 |
| 2025-10-01 22:00 | 2025-10-01 | 2.695 | 1 | 0.0002 |   | 2.6952 | 2.5 | 0.1952 | 0.0433 |
| 2025-10-01 23:00 | 2025-10-01 | 2.692 | 1 | 0.0002 |   | 2.6922 | 2.5 | 0.1922 | 0.0417 |
| 2025-10-02 | 2025-10-02 | 2.694 | 1 | 0.0002 |   | 2.6942 | 2.5 | 0.1942 | 0.0428 |
| 2025-10-02 01:00 | 2025-10-02 | 2.696 | 1 | 0.0002 |   | 2.6962 | 2.5 | 0.1962 | 0.0439 |
| 2025-10-02 02:00 | 2025-10-02 | 2.695 | 1 | 0.0002 |   | 2.6952 | 2.5 | 0.1952 | 0.0433 |
| 2025-10-02 03:00 | 2025-10-02 | 2.696 | 1 | 0.0002 |   | 2.6962 | 2.5 | 0.1962 | 0.0439 |
| 2025-10-02 04:00 | 2025-10-02 | 2.697 | 1 | 0.0002 |   | 2.6972 | 2.5 | 0.1972 | 0.0444 |
| 2025-10-02 05:00 | 2025-10-02 | 2.7 | 1 | 0.0002 |   | 2.7002 | 2.5 | 0.2002 | 0.0461 |
| 2025-10-02 06:00 | 2025-10-02 | 2.701 | 1 | 0.0003 |   | 2.7013 | 2.5 | 0.2013 | 0.0467 |
| 2025-10-02 07:00 | 2025-10-02 | 2.697 | 1 | 0.0003 |   | 2.6973 | 2.5 | 0.1973 | 0.0445 |
| 2025-10-02 08:00 | 2025-10-02 | 2.696 | 1 | 0.0003 |   | 2.6963 | 2.5 | 0.1963 | 0.0439 |
| 2025-10-02 09:00 | 2025-10-02 | 2.699 | 1 | 0.0003 |   | 2.6993 | 2.5 | 0.1993 | 0.0456 |
| 2025-10-02 10:00 | 2025-10-02 | 2.698 | 1 | 0.0003 |   | 2.6983 | 2.5 | 0.1983 | 0.045 |
| 2025-10-02 11:00 | 2025-10-02 | 2.696 | 1 | 0.0003 |   | 2.6963 | 2.5 | 0.1963 | 0.0439 |
| 2025-10-02 12:00 | 2025-10-02 | 2.693 | 1 | 0.0003 |   | 2.6933 | 2.5 | 0.1933 | 0.0423 |
| 2025-10-02 13:00 | 2025-10-02 | 2.695 | 1 | 0.0003 |   | 2.6953 | 2.5 | 0.1953 | 0.0434 |
| 2025-10-02 14:00 | 2025-10-02 | 2.695 | 1 | 0.0004 |   | 2.6954 | 2.5 | 0.1954 | 0.0434 |
| 2025-10-02 15:00 | 2025-10-02 | 2.688 | 1 | 0.0004 |   | 2.6884 | 2.5 | 0.1884 | 0.0396 |
| 2025-10-02 16:00 | 2025-10-02 | 2.693 | 1 | 0.0004 |   | 2.6934 | 2.5 | 0.1934 | 0.0423 |
| 2025-10-02 17:00 | 2025-10-02 | 2.691 | 1 | 0.0004 |   | 2.6914 | 2.5 | 0.1914 | 0.0412 |
| 2025-10-02 18:00 | 2025-10-02 | 2.689 | 1 | 0.0004 |   | 2.6894 | 2.5 | 0.1894 | 0.0402 |
| 2025-10-02 19:00 | 2025-10-02 | 2.687 | 1 | 0.0004 |   | 2.6874 | 2.5 | 0.1874 | 0.0392 |
| 2025-10-02 20:00 | 2025-10-02 | 2.69 | 1 | 0.0004 |   | 2.6904 | 2.5 | 0.1904 | 0.0407 |
| 2025-10-02 21:00 | 2025-10-02 | 2.691 | 1 | 0.0004 |   | 2.6914 | 2.5 | 0.1914 | 0.0413 |
| 2025-10-02 22:00 | 2025-10-02 | 2.69 | 1 | 0.0005 |   | 2.6905 | 2.5 | 0.1905 | 0.0407 |
| 2025-10-02 23:00 | 2025-10-02 | 2.689 | 1 | 0.0005 |   | 2.6895 | 2.5 | 0.1895 | 0.0402 |
| 2025-10-03 | 2025-10-03 | 2.689 | 1 | 0.0005 |   | 2.6895 | 2.5 | 0.1895 | 0.0402 |
| 2025-10-03 01:00 | 2025-10-03 | 2.693 | 1 | 0.0005 |   | 2.6935 | 2.5 | 0.1935 | 0.0424 |
| 2025-10-03 02:00 | 2025-10-03 | 2.692 | 1 | 0.0005 |   | 2.6925 | 2.5 | 0.1925 | 0.0418 |
| 2025-10-03 03:00 | 2025-10-03 | 2.693 | 1 | 0.0005 |   | 2.6935 | 2.5 | 0.1935 | 0.0424 |
| 2025-10-03 04:00 | 2025-10-03 | 2.694 | 1 | 0.0005 |   | 2.6945 | 2.5 | 0.1945 | 0.0429 |
| 2025-10-03 05:00 | 2025-10-03 | 2.695 | 1 | 0.0005 |   | 2.6955 | 2.5 | 0.1955 | 0.0435 |
| 2025-10-03 06:00 | 2025-10-03 | 2.697 | 1 | 0.0006 |   | 2.6976 | 2.5 | 0.1976 | 0.0446 |

… (8,715 more rows in the original file)

**Sheet: Field\_visits**

| Sawmill Marsh - field visit log, Water Year 2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Staff = SG-1 read by eye to 0.01 ft. Logger = live reading at the same moment. CO = Clyde Oliver. |   |   |   |   |   |   |   |   |   |   |   |
| Columns A to I are the field log, same rows. Columns J to L are computed: correction = staff minus logger (Exhibit B 3.1). |   |   |   |   |   |   |   |   |   |   |   |
| Date | Time (MST) | By | Staff SG-1 (ft) | Logger as found (ft) | Logger as left (ft) | Weir notch at arrival (ft, SG-1) | Tank check at weir (gpm) | Remarks | Visit time (MST) | Correction as found (ft) | Correction as left (ft) |
| 2025-10-01 | 09:00 | CO | 2.7 | 2.7 | 2.7 | 2.5 |   | Year-end download. Desiccant changed. All normal. | 2025-10-01 09:00 | 0 | 0 |
| 2025-11-04 | 10:30 | CO | 2.74 | 2.73 | 2.73 | 2.5 |   | Weir plate lowered to 2.20 for winter at 11:00, after readings. | 2025-11-04 10:30 | 0.01 | 0.01 |
| 2025-12-03 | 10:00 | CO | 2.57 | 2.56 | 2.56 | 2.2 | 101 | Skim ice at edges, notch clear. 120-gal tank check at weir. | 2025-12-03 10:00 | 0.01 | 0.01 |
| 2026-01-08 | 14:00 | CO | 2.5 | 2.47 | 2.47 | 2.2 |   | Ice 3 in. on pool, notch still running clear. Very cold forecast. | 2026-01-08 14:00 | 0.03 | 0.03 |
| 2026-01-19 | 11:00 | CO | 2.53 | 2.49 | 2.49 | 2.2 |   | Notch was iced 1/9 through 1/18 (looked at it from the road most days). Chipped clear this morning first thing, running free at time of reading. Marsh inflow never stopped. | 2026-01-19 11:00 | 0.04 | 0.04 |
| 2026-02-17 | 11:00 | CO | 2.51 | 2.46 | 2.46 | 2.2 | 57.3 | Open water over half the pool. 120-gal tank check at weir. | 2026-02-17 11:00 | 0.05 | 0.05 |
| 2026-03-24 | 09:30 | CO | 2.47 | 2.4 | 2.47 | 2.2 |   | Logger reading low against staff. Pulled and cleaned transducer 09:45 to 10:15, reset to staff. Disregard the 10:00 logger value. Weir plate raised to 2.50 at 10:30. | 2026-03-24 09:30 | 0.07 | 0 |
| 2026-04-21 | 10:00 | CO | 2.67 | 2.67 | 2.67 | 2.5 | 13.5 | Bulrush coming up. Cinnamon teal and coots on the bench. 120-gal tank check at weir. | 2026-04-21 10:00 | 0 | 0 |
| 2026-05-19 | 10:00 | CO | 2.6 | 2.61 | 2.61 | 2.5 |   | Trickle over the notch, too little to time. Nests on bench, stayed off the north side. | 2026-05-19 10:00 | -0.01 | -0.01 |
| 2026-06-09 | 08:30 | CO | 2.39 | 2.41 | 2.41 | 2.5 |   | No flow at weir. Ground damp at outside toe of east berm, about sta 4+50, 15 to 20 ft long. Green cattail starting there. | 2026-06-09 08:30 | -0.02 | -0.02 |
| 2026-06-30 | 09:00 | CO | 1.94 | 1.97 | 1.97 | 2.5 |   | No flow at weir. Bench edge drying. Damp area on east berm toe now about 40 ft, soft underfoot. | 2026-06-30 09:00 | -0.03 | -0.03 |
| 2026-07-21 | 09:00 | CO | 1.74 | 1.78 | 1.78 | 2.5 |   | No flow at weir. Bench mostly dry mud. East toe 60 ft long with water standing in the low spot, nothing to measure with a bucket. | 2026-07-21 09:00 | -0.04 | -0.04 |
| 2026-08-18 | 09:30 | CO | 2.03 | 2.08 | 2.08 | 2.5 |   | No flow at weir. Two muskrat burrow openings inside face of east berm, sta 4+40 and 4+55, just under the waterline. Flagged with lath. Toe still wet. | 2026-08-18 09:30 | -0.05 | -0.05 |
| 2026-09-15 | 10:00 | CO | 2.2 | 2.26 | 2.2 | 2.5 |   | Logger reading high against staff. Wiped transducer and reset to staff 10:20. No flow at weir. East toe unchanged. | 2026-09-15 10:00 | -0.06 | 0 |
| 2026-10-01 | 09:00 | CO | 2.28 | 2.28 | 2.28 | 2.5 |   | Year-end download. No flow at weir. Plate at 2.50. East toe wet, about 60 ft. | 2026-10-01 09:00 | 0 | 0 |
| Tank checks at the weir beside computed discharge (Exhibit B 3.2) |   |   |   |   |   |   |   |   |   |   |   |
| Date | Time |   | Staff SG-1 (ft) | Notch (ft) | Head (ft) | Rating at staff stage (gpm) | Tank check (gpm) | Tank check compared with rating | Hourly record, same hour (gpm) | Tank vs hourly record | Over 10%? |
| 2025-12-03 | 10:00 |   | 2.57 | 2.2 | 0.37 | 94.9341 | 101 | 0.0639 | 96.8545 | 0.0428 | No |
| 2026-02-17 | 11:00 |   | 2.51 | 2.2 | 0.31 | 61.2151 | 57.3 | -0.064 | 61.2151 | -0.064 | No |
| 2026-04-21 | 10:00 |   | 2.67 | 2.5 | 0.17 | 13.7973 | 13.5 | -0.0215 | 14.6165 | -0.0764 | No |
| Result |   |   | Rating kept: no two checks in a row depart by more than 10% |   |   |   |   |   |   |   |   |
| The staff reading is used for the rating check because the staff gauge is the reference. The hourly record is shown for comparison; logger noise of a few thousandths of a foot moves it. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Settings**

| Settings from Exhibit B, Rev. 2, and the field log |   |   |
|---|---|---|
| Blue = typed from the source named beside it. Every calculation reads these cells. |   |   |
| Gallons per ac-ft | 325851 | Exhibit B 2.2 |
| Cubic feet per ac-ft | 43560 | Exhibit B 2.2 |
| Seconds per day | 86400 |   |
| Weir coefficient | 2.49 | Exhibit B 3.2 |
| Weir exponent | 2.48 | Exhibit B 3.2 |
| Area inside berm crest (ac) | 12.36 | Exhibit B 3.5 |
| Bench edge (ft, SG-1) | 2 | Exhibit B 4.2 |
| Minimum delivery, habitat month (ac-ft) | 7.5 | Exhibit B 4.1 |
| Minimum delivery, Stage 2 or higher all month (ac-ft) | 5.5 | Exhibit B 4.1 |
| Bench inundation, share of habitat-season days | 0.9 | Exhibit B 4.2 |
| Largest allowed 7-day rise (ft) | 0.5 | Exhibit B 4.3 |
| Seepage action level (ft/day) | 0.015 | Exhibit B 4.4 |
| Habitat season starts | 2026-04-01 | Exhibit B 4 |
| Habitat season ends | 2026-07-31 | Exhibit B 4 |
| First iced day at the notch | 2026-01-09 | Field log, 2026-01-19 visit: "iced 1/9 through 1/18" |
| Last iced day at the notch | 2026-01-18 | Same. January 19 is used as the first good day; notch chipped clear "first thing", record good from then |
| Logger reading to disregard | 2026-03-24 10:00 | Field log, 2026-03-24 visit (transducer out of the water) |
| Weir notch settings |   |   |
| In effect from (MST) | Notch (ft, SG-1) | Source |
| 2025-10-01 | 2.5 | Field log, 2025-10-01 visit |
| 2025-11-04 11:00 | 2.2 | Field log, 2025-11-04 visit: lowered at 11:00 |
| 2026-03-24 10:30 | 2.5 | Field log, 2026-03-24 visit: raised at 10:30 |
| Marsh coefficient K (Exhibit B 3.6) |   |   |
| Calendar month | K |   |
| 1 | 0.6 |   |
| 2 | 0.65 |   |
| 3 | 0.75 |   |
| 4 | 0.9 |   |
| 5 | 1 |   |
| 6 | 1.1 |   |
| 7 | 1.15 |   |
| 8 | 1.15 |   |
| 9 | 1.05 |   |
| 10 | 0.9 |   |
| 11 | 0.7 |   |
| 12 | 0.6 |   |
| Component uncertainties (Exhibit B 3.9) |   |   |
| Component | Value |   |
| Inflow, share of annual volume | 0.03 |   |
| Precipitation, share of annual volume | 0.1 |   |
| ET, share of annual volume | 0.15 |   |
| Weir outflow, share of annual volume | 0.08 |   |
| Storage change (ac-ft) | 0.2 |   |

**Sheet: Stage\_table**

| Sawmill Marsh - stage, wetted area and storage |   |   |   |
|---|---|---|---|
| As-built topographic and bathymetric survey, 17-19 September 2019, Astrid Adams, RLS. Job 19-0644. |   |   |   |
| Stage is gauge height on staff gauge SG-1. 0.00 ft SG-1 = 6,868.42 ft NAVD 88 (benchmark BM-2, brass cap in outlet headwall). |   |   |   |
| Storage by average end area between 0.1 ft contours. Interpolate linearly between rows. |   |   |   |
| Stage (ft, SG-1) | Wetted area (ac) | Storage (ac-ft) | Note |
| 0 | 0.31 | 0 | Floor of deep pool |
| 0.1 | 0.57 | 0.044 |   |
| 0.2 | 0.87 | 0.116 |   |
| 0.3 | 1.14 | 0.216 |   |
| 0.4 | 1.51 | 0.349 |   |
| 0.5 | 1.92 | 0.52 |   |
| 0.6 | 2.32 | 0.732 |   |
| 0.7 | 2.85 | 0.991 |   |
| 0.8 | 3.31 | 1.299 |   |
| 0.9 | 3.78 | 1.654 |   |
| 1 | 4.33 | 2.059 |   |
| 1.1 | 4.66 | 2.508 |   |
| 1.2 | 5.01 | 2.992 |   |
| 1.3 | 5.37 | 3.511 |   |
| 1.4 | 5.75 | 4.067 |   |
| 1.5 | 6.14 | 4.662 |   |
| 1.6 | 6.45 | 5.291 |   |
| 1.7 | 6.75 | 5.951 |   |
| 1.8 | 7.02 | 6.64 |   |
| 1.9 | 7.34 | 7.358 |   |
| 2 | 7.64 | 8.107 | Edge of emergent bench (bulrush/sedge) wetted |
| 2.1 | 7.87 | 8.882 |   |
| 2.2 | 8.16 | 9.684 | V-notch, lower plate setting |
| 2.3 | 8.4 | 10.512 |   |
| 2.4 | 8.67 | 11.365 |   |
| 2.5 | 8.98 | 12.248 | V-notch, upper plate setting |
| 2.6 | 9.2 | 13.157 |   |
| 2.7 | 9.39 | 14.086 |   |
| 2.8 | 9.67 | 15.039 |   |
| 2.9 | 9.8 | 16.013 |   |
| 3 | 10.02 | 17.004 |   |
| 3.1 | 10.2 | 18.014 |   |
| 3.2 | 10.41 | 19.045 |   |
| 3.3 | 10.61 | 20.096 |   |
| 3.4 | 10.75 | 21.164 |   |
| 3.5 | 10.92 | 22.248 |   |
| 3.6 | 11.06 | 23.347 | Emergency spillway sill |
| 3.7 | 11.22 | 24.461 |   |
| 3.8 | 11.37 | 25.59 |   |
| 3.9 | 11.6 | 26.739 |   |
| 4 | 11.68 | 27.903 |   |
| 4.1 | 11.83 | 29.078 |   |
| 4.2 | 11.91 | 30.265 |   |
| 4.3 | 12.06 | 31.464 |   |
| 4.4 | 12.25 | 32.679 |   |
| 4.5 | 12.36 | 33.91 | Berm crest, inside edge. 12.36 ac = full area inside the crest |

**Sheet: Raw\_logger**

| # Site: Sawmill Marsh outlet structure - stilling well |   |   |   |
|---|---|---|---|
| # Instrument: vented pressure transducer, S/N 418807, 0-5 psi |   |   |   |
| # Datum: staff gauge SG-1 (feet). Offset set in logger to read gauge height directly |   |   |   |
| # Time: MST (UTC-7), instantaneous on the hour |   |   |   |
| # Export: 2026-10-01 09:12, raw values as recorded - no corrections applied |   |   |   |
| DateTime\_MST | GaugeHeight\_ft | WaterTemp\_F | Battery\_V |
| 2025-10-01 | 2.7 | 45.8 | 3.62 |
| 2025-10-01 01:00 | 2.699 | 45.4 | 3.62 |
| 2025-10-01 02:00 | 2.705 | 45.1 | 3.62 |
| 2025-10-01 03:00 | 2.697 | 44.9 | 3.62 |
| 2025-10-01 04:00 | 2.702 | 44.8 | 3.62 |
| 2025-10-01 05:00 | 2.701 | 44.8 | 3.62 |
| 2025-10-01 06:00 | 2.701 | 45.2 | 3.62 |
| 2025-10-01 07:00 | 2.704 | 45.2 | 3.62 |
| 2025-10-01 08:00 | 2.698 | 46.1 | 3.62 |
| 2025-10-01 09:00 | 2.7 | 46.3 | 3.62 |
| 2025-10-01 10:00 | 2.701 | 46.9 | 3.62 |
| 2025-10-01 11:00 | 2.703 | 47.6 | 3.62 |
| 2025-10-01 12:00 | 2.699 | 48.2 | 3.62 |
| 2025-10-01 13:00 | 2.7 | 48.7 | 3.62 |
| 2025-10-01 14:00 | 2.693 | 48.9 | 3.62 |
| 2025-10-01 15:00 | 2.693 | 49.2 | 3.62 |
| 2025-10-01 16:00 | 2.697 | 49.3 | 3.62 |
| 2025-10-01 17:00 | 2.693 | 49.2 | 3.62 |
| 2025-10-01 18:00 | 2.694 | 49 | 3.62 |
| 2025-10-01 19:00 | 2.696 | 48.5 | 3.62 |
| 2025-10-01 20:00 | 2.69 | 48 | 3.62 |
| 2025-10-01 21:00 | 2.692 | 47.6 | 3.62 |
| 2025-10-01 22:00 | 2.695 | 46.9 | 3.62 |
| 2025-10-01 23:00 | 2.692 | 46.5 | 3.62 |
| 2025-10-02 | 2.694 | 46.3 | 3.62 |
| 2025-10-02 01:00 | 2.696 | 46 | 3.62 |
| 2025-10-02 02:00 | 2.695 | 45.7 | 3.62 |
| 2025-10-02 03:00 | 2.696 | 45.3 | 3.62 |
| 2025-10-02 04:00 | 2.697 | 45.2 | 3.62 |
| 2025-10-02 05:00 | 2.7 | 45.6 | 3.62 |
| 2025-10-02 06:00 | 2.701 | 45.7 | 3.62 |
| 2025-10-02 07:00 | 2.697 | 46 | 3.62 |
| 2025-10-02 08:00 | 2.696 | 46.4 | 3.62 |
| 2025-10-02 09:00 | 2.699 | 47 | 3.62 |
| 2025-10-02 10:00 | 2.698 | 47.4 | 3.62 |
| 2025-10-02 11:00 | 2.696 | 48 | 3.62 |
| 2025-10-02 12:00 | 2.693 | 48.7 | 3.62 |
| 2025-10-02 13:00 | 2.695 | 49 | 3.62 |
| 2025-10-02 14:00 | 2.695 | 49.4 | 3.62 |
| 2025-10-02 15:00 | 2.688 | 49.6 | 3.62 |
| 2025-10-02 16:00 | 2.693 | 49.7 | 3.62 |
| 2025-10-02 17:00 | 2.691 | 49.7 | 3.62 |
| 2025-10-02 18:00 | 2.689 | 49.4 | 3.62 |
| 2025-10-02 19:00 | 2.687 | 49.2 | 3.62 |
| 2025-10-02 20:00 | 2.69 | 48.7 | 3.62 |
| 2025-10-02 21:00 | 2.691 | 48.1 | 3.62 |
| 2025-10-02 22:00 | 2.69 | 47.5 | 3.62 |
| 2025-10-02 23:00 | 2.689 | 46.9 | 3.62 |
| 2025-10-03 | 2.689 | 46.8 | 3.62 |
| 2025-10-03 01:00 | 2.693 | 46.3 | 3.62 |
| 2025-10-03 02:00 | 2.692 | 45.9 | 3.62 |
| 2025-10-03 03:00 | 2.693 | 45.8 | 3.62 |
| 2025-10-03 04:00 | 2.694 | 45.7 | 3.62 |
| 2025-10-03 05:00 | 2.695 | 45.7 | 3.62 |

… (8,716 more rows in the original file)

**Sheet: Raw\_flows**

| Woody Ridge Water &amp; Sanitation District - Water Reclamation Facility |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Reclaimed water daily flows, Water Year 2026 (1 Oct 2025 - 30 Sep 2026). Thousand gallons (kgal), midnight to midnight MST, from SCADA totalizers. |   |   |   |   |   |   |   |
| FM-1 plant effluent \| FM-2 to Sawmill Marsh \| FM-3 bulk standpipe \| FM-4 ballfield irrigation. Contact: Jerry Harper, WRF lead operator. |   |   |   |   |   |   |   |
| Date | FM-1 Plant effluent (kgal) | FM-2 To marsh (kgal) | FM-3 Standpipe (kgal) | FM-4 Ballfield irrigation (kgal) | District drought stage | Operator | Remarks |
| 2025-10-01 | 141.9 | 89.8 | 21.4 | 31.2 | 0 | JH |   |
| 2025-10-02 | 135.6 | 82.2 | 46.9 | 5.8 | 0 | DB |   |
| 2025-10-03 | 129.6 | 83.4 | 13.8 | 32.2 | 0 | DB |   |
| 2025-10-04 | 135.9 | 95.5 | 32 | 6.3 | 0 | JH |   |
| 2025-10-05 | 147.2 | 96.4 | 45.2 | 5.7 | 0 | DB |   |
| 2025-10-06 | 132.7 | 90 | 13 | 30.3 | 0 | JH |   |
| 2025-10-07 | 137.3 | 87.1 | 44 | 5.9 | 0 | JH |   |
| 2025-10-08 | 131.8 | 85.2 | 12 | 32.5 | 0 | JH |   |
| 2025-10-09 | 132.9 | 87.4 | 38 | 5.8 | 0 | DB |   |
| 2025-10-10 | 132.9 | 89.3 | 15.4 | 28 | 0 | DB |   |
| 2025-10-11 | 136.2 | 98.1 | 33.4 | 5.4 | 0 | JH |   |
| 2025-10-12 | 138.8 | 92.1 | 18.4 | 26.9 | 0 | DB |   |
| 2025-10-13 | 128.6 | 82.9 | 16.3 | 29.2 | 0 | JH |   |
| 2025-10-14 | 135.3 | 82.6 | 48 | 5.7 | 0 | JH | FM-1 and FM-3 annual verification, both within 1.5% |
| 2025-10-15 | 142 | 83.2 | 53.1 | 6.1 | 0 | JH |   |
| 2025-10-16 | 135.6 | 87.8 | 42 | 6.3 | 0 | DB |   |
| 2025-10-17 | 126.6 | 87.7 | 33.2 | 6.4 | 0 | DB |   |
| 2025-10-18 | 137.6 | 101.8 | 31.2 | 5.7 | 0 | JH |   |
| 2025-10-19 | 136.3 | 91.6 | 14.8 | 29.9 | 0 | DB |   |
| 2025-10-20 | 128.7 | 84.1 | 16 | 29 | 0 | JH |   |
| 2025-10-21 | 131.6 | 94.3 | 30.7 | 6.2 | 0 | JH |   |
| 2025-10-22 | 131.4 | 91.9 | 7.9 | 31 | 0 | JH |   |
| 2025-10-23 | 127.6 | 87.3 | 34.7 | 5.9 | 0 | DB |   |
| 2025-10-24 | 142.7 | 83.2 | 29.4 | 30.6 | 0 | DB |   |
| 2025-10-25 | 139.3 | 93.5 | 40.4 | 6.2 | 0 | JH |   |
| 2025-10-26 | 136.9 | 89 | 15.2 | 32.5 | 0 | DB |   |
| 2025-10-27 | 125.8 | 87 | 11.6 | 27.1 | 0 | JH |   |
| 2025-10-28 | 130.1 | 84.4 | 40.3 | 5.6 | 0 | JH | Ballfield irrigation shut down and blown out for winter |
| 2025-10-29 | 125 | 87.5 | 38.6 | 0 | 0 | JH |   |
| 2025-10-30 | 130.8 | 88.7 | 41.9 | 0 | 0 | DB |   |
| 2025-10-31 | 127.9 | 81.1 | 45.5 | 0 | 0 | DB |   |
| 2025-11-01 | 129.6 | 116.1 | 13.8 | 0 | 0 | JH |   |
| 2025-11-02 | 131.4 | 119.2 | 12 | 0 | 0 | DB |   |
| 2025-11-03 | 128.8 | 115.9 | 13.4 | 0 | 0 | JH |   |
| 2025-11-04 | 128.5 | 105.3 | 23.1 | 0 | 0 | JH |   |
| 2025-11-05 | 126.7 | 114.5 | 12.9 | 0 | 0 | JH |   |
| 2025-11-06 | 126.7 | 110.9 | 16.4 | 0 | 0 | DB |   |
| 2025-11-07 | 124.5 | 110.7 | 13.7 | 0 | 0 | DB |   |
| 2025-11-08 | 125.4 | 111.2 | 15 | 0 | 0 | JH |   |
| 2025-11-09 | 129.3 | 110.3 | 19.7 | 0 | 0 | DB |   |
| 2025-11-10 | 124.1 | 119 | 4.6 | 0 | 0 | JH |   |
| 2025-11-11 | 125.1 | 113.9 | 10.7 | 0 | 0 | JH |   |
| 2025-11-12 | 123.1 | 108.3 | 14.1 | 0 | 0 | JH | FM-2 annual verification, +0.8% |
| 2025-11-13 | 124.2 | 105.8 | 19.3 | 0 | 0 | DB |   |
| 2025-11-14 | 123.8 | 121.1 | 2.8 | 0 | 0 | DB |   |
| 2025-11-15 | 134 | 116.9 | 18.1 | 0 | 0 | JH |   |
| 2025-11-16 | 128.9 | 121.5 | 7.3 | 0 | 0 | DB |   |
| 2025-11-17 | 117.8 | 114.8 | 2.3 | 0 | 0 | JH |   |
| 2025-11-18 | 126 | 107.2 | 18.8 | 0 | 0 | JH |   |
| 2025-11-19 | 124.4 | 108.8 | 16.3 | 0 | 0 | JH |   |
| 2025-11-20 | 124.4 | 110.3 | 12.6 | 0 | 0 | DB |   |
| 2025-11-21 | 121.1 | 104.8 | 15.3 | 0 | 0 | DB |   |
| 2025-11-22 | 132.5 | 121.9 | 9.6 | 0 | 0 | JH |   |
| 2025-11-23 | 127.7 | 114.3 | 11.5 | 0 | 0 | DB |   |
| 2025-11-24 | 125.7 | 113.3 | 11.2 | 0 | 0 | JH |   |
| 2025-11-25 | 125.5 | 103 | 22.4 | 0 | 0 | JH |   |

… (309 more rows in the original file)

**Sheet: Raw\_weather**

| # Woody Ridge WSD - WRF weather station, elev 6,890 ft |   |   |   |   |
|---|---|---|---|---|
| # Daily totals, midnight to midnight MST. Precip = heated tipping bucket (snow as water equivalent). ETo = ASCE standardized short reference |   |   |   |   |
| Date | Tmax\_F | Tmin\_F | Precip\_in | ETo\_in |
| 2025-10-01 | 62 | 25 | 0 | 0.16 |
| 2025-10-02 | 59 | 30 | 0 | 0.14 |
| 2025-10-03 | 62 | 28 | 0 | 0.14 |
| 2025-10-04 | 65 | 38 | 0 | 0.13 |
| 2025-10-05 | 58 | 40 | 0.36 | 0.08 |
| 2025-10-06 | 65 | 34 | 0 | 0.16 |
| 2025-10-07 | 56 | 38 | 0.31 | 0.11 |
| 2025-10-08 | 64 | 30 | 0 | 0.14 |
| 2025-10-09 | 66 | 31 | 0 | 0.12 |
| 2025-10-10 | 64 | 31 | 0 | 0.17 |
| 2025-10-11 | 64 | 37 | 0 | 0.17 |
| 2025-10-12 | 64 | 34 | 0 | 0.14 |
| 2025-10-13 | 67 | 37 | 0 | 0.14 |
| 2025-10-14 | 71 | 40 | 0 | 0.15 |
| 2025-10-15 | 67 | 47 | 0.52 | 0.09 |
| 2025-10-16 | 69 | 35 | 0 | 0.12 |
| 2025-10-17 | 57 | 37 | 0.11 | 0.09 |
| 2025-10-18 | 55 | 23 | 0 | 0.13 |
| 2025-10-19 | 50 | 19 | 0 | 0.12 |
| 2025-10-20 | 55 | 25 | 0 | 0.14 |
| 2025-10-21 | 62 | 37 | 0 | 0.1 |
| 2025-10-22 | 64 | 32 | 0 | 0.11 |
| 2025-10-23 | 62 | 29 | 0 | 0.12 |
| 2025-10-24 | 57 | 26 | 0 | 0.11 |
| 2025-10-25 | 57 | 25 | 0 | 0.11 |
| 2025-10-26 | 55 | 29 | 0 | 0.11 |
| 2025-10-27 | 58 | 23 | 0 | 0.11 |
| 2025-10-28 | 59 | 24 | 0 | 0.11 |
| 2025-10-29 | 62 | 24 | 0 | 0.13 |
| 2025-10-30 | 55 | 20 | 0 | 0.12 |
| 2025-10-31 | 62 | 31 | 0 | 0.1 |
| 2025-11-01 | 64 | 29 | 0 | 0.1 |
| 2025-11-02 | 51 | 28 | 0.06 | 0.07 |
| 2025-11-03 | 56 | 28 | 0 | 0.09 |
| 2025-11-04 | 58 | 27 | 0 | 0.11 |
| 2025-11-05 | 65 | 34 | 0 | 0.07 |
| 2025-11-06 | 58 | 27 | 0 | 0.1 |
| 2025-11-07 | 57 | 25 | 0 | 0.09 |
| 2025-11-08 | 47 | 19 | 0 | 0.11 |
| 2025-11-09 | 47 | 19 | 0 | 0.1 |
| 2025-11-10 | 40 | 20 | 0.45 | 0.06 |
| 2025-11-11 | 48 | 17 | 0 | 0.08 |
| 2025-11-12 | 53 | 26 | 0 | 0.08 |
| 2025-11-13 | 52 | 29 | 0 | 0.09 |
| 2025-11-14 | 53 | 25 | 0.04 | 0.08 |
| 2025-11-15 | 52 | 17 | 0 | 0.07 |
| 2025-11-16 | 54 | 27 | 0 | 0.07 |
| 2025-11-17 | 53 | 16 | 0 | 0.08 |
| 2025-11-18 | 48 | 14 | 0 | 0.08 |
| 2025-11-19 | 49 | 17 | 0 | 0.09 |
| 2025-11-20 | 52 | 19 | 0 | 0.08 |
| 2025-11-21 | 42 | 12 | 0 | 0.07 |
| 2025-11-22 | 45 | 13 | 0 | 0.08 |
| 2025-11-23 | 38 | 16 | 0.46 | 0.05 |
| 2025-11-24 | 48 | 16 | 0 | 0.05 |
| 2025-11-25 | 47 | 14 | 0 | 0.07 |
| 2025-11-26 | 43 | 19 | 0 | 0.07 |

… (308 more rows in the original file)

**Sheet: Cause\_check**

| Cause check: would either change alone have uncovered the bench? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Not an Exhibit B computation and not used in the budget or the statement. It re-runs the daily budget forward from June 1, 00:00, using actual weather. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Each day: end storage = start storage + inflow + precipitation - (ET depth + seepage rate) x wetted area at start stage - weir flow. Daily stage = mean of start and end stage. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Inflow | Seepage rate | Days below 2.00 ft, Jun 1 to Jul 31 | Lowest daily stage (ft) | Season days at or above 2.00 ft |   |   |   |   |   |   |   |   |   |   |
| A. As it happened (test of the method) | Actual | Computed monthly rate | 35 | 1.7283 | 87 |   |   |   |   |   |   |   |   |   |   |
| B. Seepage had stayed at April's rate | Actual | April rate | 0 | 2.0886 | 122 |   |   |   |   |   |   |   |   |   |   |
| C. Delivery had stayed at May's average | May average | Computed monthly rate | 0 | 2.0217 | 122 |   |   |   |   |   |   |   |   |   |   |
| Run A reproduces the recorded count, which supports the other two. Run C stays above 2.00 ft only narrowly, so read it as "about at the edge". |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| May average inflow (ac-ft/day) |   |   | 0.2691 |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   | A. As it happened |   |   |   | B. April seepage rate |   |   |   | C. May delivery |   |   |
| Date | Inflow, actual (ac-ft) | Precip. (ac-ft) | ETo x K (ft) | Seepage rate, month (ft/day) | Start storage (ac-ft) | Start stage (ft) | End storage (ac-ft) | Daily stage (ft) | Start storage (ac-ft) | Start stage (ft) | End storage (ac-ft) | Daily stage (ft) | Start storage (ac-ft) | Start stage (ft) | End storage (ac-ft) |
| 2026-06-01 | 0.182 | 0 | 0.0257 | 0.0211 | 12.5751 | 2.536 | 12.3319 | 2.5226 | 12.5751 | 2.536 | 12.4153 | 2.5272 | 12.5751 | 2.536 | 12.419 |
| 2026-06-02 | 0.2139 | 0 | 0.0257 | 0.0211 | 12.3319 | 2.5092 | 12.1245 | 2.4976 | 12.4153 | 2.5184 | 12.2899 | 2.5115 | 12.419 | 2.5188 | 12.2657 |
| 2026-06-03 | 0.1936 | 0 | 0.0229 | 0.0211 | 12.1245 | 2.486 | 11.9245 | 2.4747 | 12.2899 | 2.5046 | 12.1704 | 2.4979 | 12.2657 | 2.5019 | 12.1391 |
| 2026-06-04 | 0.2078 | 0 | 0.0211 | 0.0211 | 11.9245 | 2.4634 | 11.7579 | 2.4539 | 12.1704 | 2.4912 | 12.0826 | 2.4862 | 12.1391 | 2.4877 | 12.0307 |
| 2026-06-05 | 0.2075 | 0 | 0.0248 | 0.0211 | 11.7579 | 2.4445 | 11.5613 | 2.4334 | 12.0826 | 2.4813 | 11.9629 | 2.4745 | 12.0307 | 2.4754 | 11.8913 |
| 2026-06-06 | 0.2118 | 0 | 0.0266 | 0.0211 | 11.5613 | 2.4222 | 11.356 | 2.4106 | 11.9629 | 2.4677 | 11.8328 | 2.4603 | 11.8913 | 2.4596 | 11.7379 |
| 2026-06-07 | 0.2108 | 0.0721 | 0.0147 | 0.0211 | 11.356 | 2.3989 | 11.3287 | 2.3973 | 11.8328 | 2.453 | 11.8808 | 2.4557 | 11.7379 | 2.4422 | 11.7641 |
| 2026-06-08 | 0.1933 | 0 | 0.0229 | 0.0211 | 11.3287 | 2.3957 | 11.1406 | 2.3847 | 11.8808 | 2.4584 | 11.7658 | 2.4519 | 11.7641 | 2.4452 | 11.6451 |
| 2026-06-09 | 0.2213 | 0 | 0.0275 | 0.0211 | 11.1406 | 2.3737 | 10.9437 | 2.3621 | 11.7658 | 2.4454 | 11.6397 | 2.4383 | 11.6451 | 2.4317 | 11.4878 |
| 2026-06-10 | 0.1986 | 0 | 0.0257 | 0.0211 | 10.9437 | 2.3506 | 10.7427 | 2.3388 | 11.6397 | 2.4311 | 11.5088 | 2.4237 | 11.4878 | 2.4139 | 11.3491 |
| 2026-06-11 | 0.2025 | 0 | 0.0248 | 0.0211 | 10.7427 | 2.327 | 10.5565 | 2.3161 | 11.5088 | 2.4163 | 11.3915 | 2.4096 | 11.3491 | 2.3981 | 11.2207 |
| 2026-06-12 | 0.1949 | 0 | 0.0284 | 0.0211 | 10.5565 | 2.3052 | 10.3344 | 2.2919 | 11.3915 | 2.403 | 11.2363 | 2.394 | 11.2207 | 2.3831 | 11.0625 |
| 2026-06-13 | 0.2071 | 0.0309 | 0.0192 | 0.0211 | 10.3344 | 2.2786 | 10.2353 | 2.2726 | 11.2363 | 2.3849 | 11.2054 | 2.3831 | 11.0625 | 2.3645 | 11.0163 |
| 2026-06-14 | 0.2062 | 0 | 0.022 | 0.0211 | 10.2353 | 2.2666 | 10.0827 | 2.2574 | 11.2054 | 2.3813 | 11.1192 | 2.3762 | 11.0163 | 2.3591 | 10.9162 |
| 2026-06-15 | 0.186 | 0 | 0.0266 | 0.0211 | 10.0827 | 2.2482 | 9.8738 | 2.2355 | 11.1192 | 2.3712 | 10.9744 | 2.3627 | 10.9162 | 2.3474 | 10.7784 |
| 2026-06-16 | 0.2035 | 0 | 0.0284 | 0.0211 | 9.8738 | 2.2229 | 9.6702 | 2.2106 | 10.9744 | 2.3542 | 10.8331 | 2.3459 | 10.7784 | 2.3312 | 10.6271 |
| 2026-06-17 | 0.2019 | 0 | 0.0266 | 0.0211 | 9.6702 | 2.1983 | 9.483 | 2.1866 | 10.8331 | 2.3376 | 10.7077 | 2.3303 | 10.6271 | 2.3135 | 10.4937 |
| 2026-06-18 | 0.1949 | 0 | 0.0257 | 0.0211 | 9.483 | 2.1749 | 9.2994 | 2.1635 | 10.7077 | 2.3229 | 10.5845 | 2.3157 | 10.4937 | 2.2978 | 10.37 |
| 2026-06-19 | 0.1979 | 0 | 0.0275 | 0.0211 | 9.2994 | 2.152 | 9.1072 | 2.1401 | 10.5845 | 2.3085 | 10.4504 | 2.3005 | 10.37 | 2.2828 | 10.2326 |
| 2026-06-20 | 0.2059 | 0 | 0.022 | 0.0211 | 9.1072 | 2.1281 | 8.9702 | 2.1195 | 10.4504 | 2.2926 | 10.372 | 2.2878 | 10.2326 | 2.2663 | 10.1429 |
| 2026-06-21 | 0.2108 | 0 | 0.022 | 0.0211 | 8.9702 | 2.111 | 8.8402 | 2.1028 | 10.372 | 2.2831 | 10.2992 | 2.2787 | 10.1429 | 2.2554 | 10.0543 |
| 2026-06-22 | 0.1961 | 0 | 0.0238 | 0.0211 | 8.8402 | 2.0946 | 8.683 | 2.0845 | 10.2992 | 2.2743 | 10.1972 | 2.2681 | 10.0543 | 2.2447 | 9.9517 |
| 2026-06-23 | 0.2068 | 0 | 0.0248 | 0.0211 | 8.683 | 2.0743 | 8.5314 | 2.0645 | 10.1972 | 2.262 | 10.0994 | 2.2561 | 9.9517 | 2.2323 | 9.8428 |
| 2026-06-24 | 0.2013 | 0 | 0.0229 | 0.0211 | 8.5314 | 2.0548 | 8.3906 | 2.0457 | 10.0994 | 2.2502 | 10.0122 | 2.2449 | 9.8428 | 2.2192 | 9.7505 |
| 2026-06-25 | 0.1918 | 0 | 0.0248 | 0.0211 | 8.3906 | 2.0366 | 8.228 | 2.0261 | 10.0122 | 2.2396 | 9.9013 | 2.2329 | 9.7505 | 2.208 | 9.6443 |
| 2026-06-26 | 0.1847 | 0 | 0.0302 | 0.0211 | 8.228 | 2.0156 | 8.0184 | 2.0019 | 9.9013 | 2.2262 | 9.7393 | 2.2165 | 9.6443 | 2.1951 | 9.4949 |
| 2026-06-27 | 0.2228 | 0 | 0.022 | 0.0211 | 8.0184 | 1.9882 | 7.9132 | 1.9811 | 9.7393 | 2.2067 | 9.6847 | 2.2034 | 9.4949 | 2.1764 | 9.415 |
| 2026-06-28 | 0.2118 | 0 | 0.022 | 0.0211 | 7.9132 | 1.9741 | 7.7987 | 1.9665 | 9.6847 | 2.2001 | 9.6197 | 2.196 | 9.415 | 2.1665 | 9.3364 |
| 2026-06-29 | 0.1872 | 0 | 0.0238 | 0.0211 | 7.7987 | 1.9588 | 7.6479 | 1.9488 | 9.6197 | 2.192 | 9.516 | 2.1855 | 9.3364 | 2.1567 | 9.2442 |
| 2026-06-30 | 0.2148 | 0 | 0.0257 | 0.0211 | 7.6479 | 1.9387 | 7.5138 | 1.9298 | 9.516 | 2.179 | 9.4263 | 2.1735 | 9.2442 | 2.1452 | 9.1389 |
| 2026-07-01 | 0.201 | 0 | 0.0192 | 0.0219 | 7.5138 | 1.9208 | 7.4108 | 1.9139 | 9.4263 | 2.1679 | 9.3766 | 2.1648 | 9.1389 | 2.132 | 9.081 |
| 2026-07-02 | 0.2056 | 0 | 0.022 | 0.0219 | 7.4108 | 1.907 | 7.2929 | 1.899 | 9.3766 | 2.1617 | 9.3088 | 2.1574 | 9.081 | 2.1248 | 9.0011 |
| 2026-07-03 | 0.2035 | 0 | 0.024 | 0.0219 | 7.2929 | 1.8909 | 7.1611 | 1.8818 | 9.3088 | 2.1532 | 9.2244 | 2.148 | 9.0011 | 2.1149 | 8.9074 |
| 2026-07-04 | 0.2133 | 0 | 0.023 | 0.0219 | 7.1611 | 1.8726 | 7.0487 | 1.8648 | 9.2244 | 2.1427 | 9.1585 | 2.1386 | 8.9074 | 2.1032 | 8.8227 |
| 2026-07-05 | 0.2133 | 0 | 0.024 | 0.0219 | 7.0487 | 1.8569 | 6.9317 | 1.8488 | 9.1585 | 2.1345 | 9.0858 | 2.1299 | 8.8227 | 2.0923 | 8.7317 |
| 2026-07-06 | 0.2071 | 0 | 0.0259 | 0.0219 | 6.9317 | 1.8406 | 6.7973 | 1.8313 | 9.0858 | 2.1254 | 8.9928 | 2.1196 | 8.7317 | 2.0806 | 8.6269 |
| 2026-07-07 | 0.2075 | 0 | 0.024 | 0.0219 | 6.7973 | 1.8219 | 6.6796 | 1.8137 | 8.9928 | 2.1138 | 8.9164 | 2.1091 | 8.6269 | 2.0671 | 8.5386 |
| 2026-07-08 | 0.2075 | 0 | 0.0268 | 0.0219 | 6.6796 | 1.8055 | 6.544 | 1.7958 | 8.9164 | 2.1043 | 8.8184 | 2.098 | 8.5386 | 2.0557 | 8.4292 |
| 2026-07-09 | 0.2167 | 0.2575 | 0.0173 | 0.0219 | 6.544 | 1.7861 | 6.7448 | 1.8003 | 8.8184 | 2.0918 | 9.0635 | 2.1072 | 8.4292 | 2.0416 | 8.6529 |
| 2026-07-10 | 0.2151 | 0 | 0.022 | 0.0219 | 6.7448 | 1.8146 | 6.6494 | 1.808 | 9.0635 | 2.1226 | 9.0091 | 2.1192 | 8.6529 | 2.0704 | 8.5792 |
| 2026-07-11 | 0.2213 | 0 | 0.024 | 0.0219 | 6.6494 | 1.8013 | 6.5485 | 1.794 | 9.0091 | 2.1159 | 8.9464 | 2.1119 | 8.5792 | 2.0609 | 8.4915 |
| 2026-07-12 | 0.2145 | 0 | 0.022 | 0.0219 | 6.5485 | 1.7867 | 6.4561 | 1.78 | 8.9464 | 2.108 | 8.8928 | 2.1047 | 8.4915 | 2.0496 | 8.4199 |
| 2026-07-13 | 0.2176 | 0 | 0.0192 | 0.0219 | 6.4561 | 1.7733 | 6.3884 | 1.7684 | 8.8928 | 2.1013 | 8.8656 | 2.0996 | 8.4199 | 2.0404 | 8.3714 |
| 2026-07-14 | 0.2188 | 0.0309 | 0.0249 | 0.0219 | 6.3884 | 1.7635 | 6.314 | 1.7581 | 8.8656 | 2.0979 | 8.8256 | 2.0953 | 8.3714 | 2.0341 | 8.3101 |
| 2026-07-15 | 0.2032 | 0 | 0.022 | 0.0219 | 6.314 | 1.7527 | 6.2143 | 1.7454 | 8.8256 | 2.0927 | 8.762 | 2.0886 | 8.3101 | 2.0262 | 8.2408 |
| 2026-07-16 | 0.2265 | 0.1854 | 0.0153 | 0.0219 | 6.2143 | 1.7382 | 6.371 | 1.7496 | 8.762 | 2.0845 | 8.9604 | 2.0971 | 8.2408 | 2.0173 | 8.4094 |
| 2026-07-17 | 0.2047 | 0.0618 | 0.0134 | 0.0219 | 6.371 | 1.761 | 6.3933 | 1.7626 | 8.9604 | 2.1098 | 9.0268 | 2.1139 | 8.4094 | 2.039 | 8.4673 |
| 2026-07-18 | 0.2114 | 0 | 0.023 | 0.0219 | 6.3933 | 1.7642 | 6.2938 | 1.757 | 9.0268 | 2.1181 | 8.9616 | 2.114 | 8.4673 | 2.0465 | 8.3886 |
| 2026-07-19 | 0.2111 | 0.0618 | 0.0192 | 0.0219 | 6.2938 | 1.7498 | 6.284 | 1.749 | 8.9616 | 2.1099 | 8.9889 | 2.1116 | 8.3886 | 2.0363 | 8.4023 |

… (12 more rows and more columns in the original file)

… (1 more sheets in the original file: GM\_only)

## WY2026\_Annual\_Water\_Budget\_Statement.docx

[Open the file](output/WY2026_Annual_Water_Budget_Statement.docx) · Word document, 149 KB

Water Year 2026 (October 1, 2025 to September 30, 2026)  
Prepared for Plateau Waterbird Conservancy, attention Nicole Armstrong, under Cooperative Agreement CA-2019-03, Exhibit B  
Prepared by \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_, District Hydrologist. Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### 1. Result

The District missed one habitat commitment in WY2026, bench inundation (4.2). Seepage also passed the action level (4.4). The delivery and nest flooding commitments (4.1 and 4.3) were met.

**Bench inundation.** Daily mean stage was at or above 2.00 ft on 87 of 122 days in the habitat season. The commitment is 90 percent, or 110 days, so the season fell 23 days short. Stage was below 2.00 ft every day from June 27 through July 31. There were two causes. The District throttled the marsh valve on June 1, when drought Stage 2 took effect, and seepage rose sharply at about the same time. Compared with June and July 2025, deliveries were 3.5 ac-ft lower and seepage was 3.6 ac-ft higher.

**Seepage.** The rate was above 0.0150 ft/day in June, July, August and September, at 0.0211 to 0.0219 ft/day. This statement is the notice Exhibit B requires. Field visits found a wet area at the outside toe of the east berm and two muskrat burrows in the berm’s inside face at the same location. The burrows are the likely cause, but this has not been confirmed. The District will complete a berm inspection within 30 days after this statement is issued.

**Water budget.** The District delivered 108.2 ac-ft of reclaimed water to the marsh. That delivery, 16.0 ac-ft of direct precipitation and a 3.8 ac-ft drop in storage supplied 35.5 ac-ft of evapotranspiration, 46.9 ac-ft of outflow over the weir and 45.7 ac-ft of net seepage.

#### 2. Monthly water budget

| **Month**  | **Reclaimed inflow** | **Precip.** | **ET**   | **Weir outflow** | **Storage change** | **Net seepage** | **Mean wetted area (ac)** | **Seepage rate (ft/day)** |
|------------|----------------------|-------------|----------|------------------|--------------------|-----------------|---------------------------|---------------------------|
| Oct 2025   | 8.4                  | 1.3         | 2.7      | 3.8              | 0.0                | 3.2             | 9.46                      | 0.0110                    |
| Nov 2025   | 10.4                 | 1.0         | 1.2      | 9.1              | -2.0               | 3.1             | 9.09                      | 0.0112                    |
| Dec 2025   | 11.3                 | 1.4         | 0.7      | 8.6              | 0.1                | 3.3             | 9.00                      | 0.0118                    |
| Jan 2026   | 11.5                 | 1.1         | 0.8      | 9.2              | 0.2                | 2.5             | 9.02                      | 0.0089                    |
| Feb 2026   | 10.3                 | 1.6         | 1.0      | 8.1              | -0.1               | 2.9             | 9.02                      | 0.0116                    |
| Mar 2026   | 10.6                 | 1.2         | 2.1      | 5.3              | 1.0                | 3.4             | 8.96                      | 0.0124                    |
| Apr 2026   | 8.7                  | 0.8         | 3.7      | 2.0              | 0.6                | 3.3             | 9.34                      | 0.0119                    |
| May 2026   | 8.3                  | 0.3         | 5.4      | 0.8              | -1.3               | 3.8             | 9.22                      | 0.0131                    |
| Jun 2026   | 6.1                  | 0.1         | 6.0      | 0.0              | -5.1               | 5.2             | 8.23                      | 0.0211                    |
| Jul 2026   | 6.5                  | 2.6         | 4.5      | 0.0              | -0.2               | 4.8             | 7.06                      | 0.0219                    |
| Aug 2026   | 7.7                  | 2.8         | 3.9      | 0.0              | 1.6                | 5.1             | 7.69                      | 0.0213                    |
| Sep 2026   | 8.3                  | 1.5         | 3.2      | 0.0              | 1.4                | 5.1             | 8.06                      | 0.0212                    |
| **WY2026** | **108.2**            | **16.0**    | **35.5** | **46.9**         | **-3.8**           | **45.7**        | **8.68**                  | **0.0144**                |
| **WY2025** | **112.6**            | **19.9**    | **37.8** | **53.7**         | **1.6**            | **39.4**        | **9.15**                  | **0.0118**                |

Volumes in ac-ft. Net seepage = inflow + precipitation - ET - weir outflow - storage change. Columns may not add exactly because of rounding. January weir outflow and February inflow include estimated days (see Section 6).

#### 3. Stage record

(picture: Line chart of daily mean stage at SG-1 for Water Year 2026 with the weir notch setting and the 2.00 ft bench edge, above a bar chart of daily precipitation. Stage drops below 2.00 ft on June 27 and stays below through July 31.)

Figure 1. Daily mean stage at SG-1, weir notch setting and daily precipitation. Habitat season shaded.

#### 4. Habitat commitments, April 1 to July 31

| **Commitment (Exhibit B)**                         | **Required**                                                       | **WY2026**                                     | **Status**             |
|----------------------------------------------------|--------------------------------------------------------------------|------------------------------------------------|------------------------|
| 4.1 Reclaimed water delivered, each month          | Apr, May: 7.5 ac-ft or more. Jun, Jul: 5.5 ac-ft or more (Stage 2) | Apr 8.7; May 8.3; Jun 6.1; Jul 6.5             | Met                    |
| 4.2 Days with daily mean stage at or above 2.00 ft | 90% of 122 days (110 days)                                         | 87 days (71%)                                  | **Missed**             |
| 4.3 Largest 7-day rise, May 1 to July 31           | 0.50 ft or less                                                    | 0.18 ft, July 28                               | Met                    |
| 4.4 Seepage rate, all year                         | Not above 0.0150 ft/day in two months in a row                     | Jun 0.0211; Jul 0.0219; Aug 0.0213; Sep 0.0212 | **Above action level** |

Drought Stage 1 took effect on May 18. Stage 2 was in effect from June 1 through August 14, so the 5.5 ac-ft minimum applied in June and July. Drought stages do not change the bench commitment.

**Missed commitment 4.2.** Dates: June 27 through July 31, 35 days in a row. Shortfall: 23 days. The lowest daily mean was 1.73 ft on July 25, 0.27 ft below the bench edge. Cause: in June the marsh received 6.2 ac-ft from deliveries and rain and lost 11.2 ac-ft to ET and seepage. No water has gone over the weir since June 2. Reduced deliveries and high seepage both continued through July, and the one large storm (1.12 in. on July 26) was not enough to refill the marsh. The bench was covered again on August 7.

#### 5. Seepage

Net seepage was 45.7 ac-ft, with an uncertainty of plus or minus 7.4 ac-ft. The annual rate was 0.0144 ft/day (plus or minus 0.0024) over the mean wetted area. Monthly rates ranged from 0.0089 to 0.0131 ft/day from October through May and from 0.0211 to 0.0219 ft/day from June through September. The January rate, 0.0089, is probably low because the estimated outflow under the ice is probably high.

**Action level: passed.** The rate was above 0.0150 ft/day in four months in a row. Damp ground at the outside toe of the east berm, near station 4+50, was first seen on June 9. It was about 15 to 20 ft long then, 40 ft on June 30 and 60 ft on July 21, and it was still wet on October 1. On August 18 two muskrat burrow openings were found in the inside face at stations 4+40 and 4+55, just under the waterline. The berm inspection will cover this reach.

#### 6. Record notes

- The logger was checked against the staff gauge at 15 visits. Corrections from -0.06 to +0.07 ft were prorated between visits. The logger was cleaned and reset to the staff gauge on March 24 and September 15. One bad reading, March 24 at 10:00, was filled by interpolation.

- The weir plate was lowered to 2.20 ft on November 4, 2025 and raised to 2.50 ft on March 24, 2026.

- Three tank checks at the weir were within 7 percent of the rating, so the rating was kept. December 3: 101.0 gpm measured, 94.9 computed (+6%). February 17: 57.3 gpm measured, 61.2 computed (-6%). April 21: 13.5 gpm measured, 13.8 computed (-2%).

- Fifteen days are estimated. Weir outflow was interpolated for January 9 to 18, when the notch was iced (2.9 ac-ft). Inflow was computed from the other plant meters for February 11 to 15, when the marsh meter was out (1.8 ac-ft).

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Lori Watkins, General Manager

Woody Ridge Water & Sanitation District
