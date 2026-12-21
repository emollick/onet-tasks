# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BB\_8.4.0\_test\_run.xlsx

[Open the file](output/BB_8.4.0_test_run.xlsx) · Excel workbook, 24 KB

**Sheet: Sign-off**

| BinBook release test run |   |   |   |   |
|---|---|---|---|---|
| Release | 8.4.0 RC2 (build 8.4.0.1127) |   |   |   |
| Change requests | CR-0418, BB-1962 |   |   |   |
| Environment | Staging, Otter Creek copy |   |   |   |
| Pilot site | Otter Creek Grain &amp; Feed |   |   |   |
| Tested by |   |   |   |   |
| Date finished | 2026-08-20 |   |   |   |
| Totals |   |   |   |   |
|   | Run | Pass | Fail | Comment |
| Ticket cases | 36 | 28 | 8 | Failed: TC-14, 16, 18, 20, 27, 28, 32 and 34. They come from problems 1 to 3 below. |
| Split cases | 7 | 7 | 0 | All seven add up to net\_bu, with the odd hundredth on owner 1. |
|   | Tickets compared | Tickets that differ from 8.3.2 | Not explained by the CR | Comment |
| Replay 1, original dates | 309 | 14 | 0 | All 14 are split tickets where owner 1 moved by 0.01 bushel (R6). No dollar amount changed. |
| Replay 2, 2026 dates | 309 | 223 | 62 | 161 of the 223 match the CR. The other 62 are the four problems below. Compared with the 8.3.2 file from replay 1, since replay 2 has no production file. |
| What has to be fixed before release |   |   |   |   |
| Problem | CR item | Cases | Replay tickets | Effect on settlements |
| 1. Soybean shrink uses the exact tenth. It should still round up to the half point. | REG (soybeans do not change) | TC-32, TC-34 | 37 | Growers overpaid \$1,161.59 on 37 tickets, \$5.28 to \$60.09 each. |
| 2. Corn on LOCK25 contracts is charged the 2026 drying rate. It should keep the 2025 rate. | R5 | TC-27, TC-28 | 19 | Growers underpaid \$226.32 in all: \$230.91 short on 17 tickets, \$4.59 over on 2. |
| 3. Corn at exactly 53.0, 52.0, 51.0 or 50.0 lb gets the dock for the next band down. | R3 | TC-14, TC-16, TC-18, TC-20 | 4 | Growers underpaid \$95.81 on 4 tickets. At exactly 50.0 lb the ticket also goes on HOLD by mistake (TC-20). No replay ticket was at 50.0. |
| 4. A voided corn ticket under 50.0 lb changes from VOID to HOLD. | REG (voids do not change) | None. Only the replay shows it. | 2 | No dollars now, the amounts stay zero. But a cancelled load would be waiting for the manager to clear it for a check. |
| All four |   | 8 failed cases | 62 | Growers come out \$839.46 over in all. Soybean growers are \$1,161.59 over, corn growers are \$322.13 under. |
| Ready to install at pilot site? | Not ready | The CR allows release only when every case passes and every replay difference is explained. 8 of 43 cases fail and 62 replay 2 tickets are not explained. Fix problems 1 to 4, then rerun all the cases and both replays on the new build. What to fix is on the Fix details tab. |   |   |

**Sheet: Ticket cases**

|   |   |   |   | Expected |   |   |   |   | Actual (RC2) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Case | CR item | What it checks | Ticket | shrink\_pct | dry\_amt | tw\_disc | net\_amt | status | shrink\_pct | dry\_amt | tw\_disc | net\_amt | status | Result | Notes |
| TC-01 | R1 | Corn under base, no shrink (14.2%) | 900101 | 0 | 0 | 0 | 3513.4 | OK | 0 | 0 | 0 | 3513.4 | OK | Pass | Under 15.0, so no shrink or drying. |
| TC-02 | R1 | Corn at base (15.0%) | 900102 | 0 | 0 | 0 | 3731.28 | OK | 0 | 0 | 0 | 3731.28 | OK | Pass | Exactly at base, so no shrink or drying. |
| TC-03 | R1 | First tenth over base (15.1%) | 900103 | 0.14 | 4.39 | 0 | 3426.01 | OK | 0.14 | 4.39 | 0 | 3426.01 | OK | Pass | 0.1 over: 0.14% shrink, \$0.005 drying on 878.57 wet bu. |
| TC-04 | R1 | Between half points (15.4%) | 900104 | 0.56 | 19.31 | 0 | 3734.09 | OK | 0.56 | 19.31 | 0 | 3734.09 | OK | Pass | 0.4 over: 0.56% shrink, \$0.02 drying on 965.36 wet bu. |
| TC-05 | R1 | On the half point (15.5%) | 900105 | 0.7 | 23.79 | 0 | 3670.26 | OK | 0.7 | 23.79 | 0 | 3670.26 | OK | Pass | 0.5 over: 0.70% shrink, \$0.025 drying on 951.43 wet bu. |
| TC-06 | R1 | Mid range, between half points (17.3%) | 900106 | 3.22 | 107.69 | 0 | 3435.87 | OK | 3.22 | 107.69 | 0 | 3435.87 | OK | Pass | 2.3 over: 3.22% shrink, \$0.115 drying on 936.43 wet bu. Same shrink as the CR example. |
| TC-07 | R1/R2 | Just under the 20.0 drying break (19.9%) | 900107 | 6.86 | 228.81 | 0 | 3172.34 | OK | 6.86 | 228.81 | 0 | 3172.34 | OK | Pass | 4.9 over: 6.86% shrink, \$0.245 drying on 933.93 wet bu. |
| TC-08 | R2 | At the drying break (20.0%) | 900108 | 7 | 232.5 | 0 | 3149.26 | OK | 7 | 232.5 | 0 | 3149.26 | OK | Pass | 5.0 over, all at the \$0.05 rate: \$0.25 on 930.00 wet bu. |
| TC-09 | R2 | First tenth over the drying break (20.1%) | 900109 | 7.14 | 220.43 | 0 | 2905.96 | OK | 7.14 | 220.43 | 0 | 2905.96 | OK | Pass | 5.0 x \$0.05 + 0.1 x \$0.06 = \$0.256 on 861.07 wet bu. |
| TC-10 | R2 | Second drying tier (22.6%) | 900110 | 10.64 | 365.98 | 0 | 2783.6 | OK | 10.64 | 365.98 | 0 | 2783.6 | OK | Pass | 5.0 x \$0.05 + 2.6 x \$0.06 = \$0.406 on 901.43 wet bu. |
| TC-11 | R2 | Very wet corn (25.4%) | 900111 | 14.56 | 513.94 | 0 | 2477.21 | OK | 14.56 | 513.94 | 0 | 2477.21 | OK | Pass | 5.0 x \$0.05 + 5.4 x \$0.06 = \$0.574 on 895.36 wet bu. |
| TC-12 | R3 | Corn test weight 54.0 lb | 900112 | 0 | 0 | 0 | 3625.12 | OK | 0 | 0 | 0 | 3625.12 | OK | Pass | 54.0 and up has no dock. |
| TC-13 | R3 | Corn test weight 53.9 lb | 900113 | 0 | 0 | 0.02 | 3485.71 | OK | 0 | 0 | 0.02 | 3485.71 | OK | Pass | 53.0 to 53.9 band. |
| TC-14 | R3 | Corn test weight 53.0 lb | 900114 | 0 | 0 | 0.02 | 3678.81 | OK | 0 | 0 | 0.04 | 3659.89 | OK | Fail | Problem 3. 53.0 is in the \$0.02 band (53.0 to 53.9). RC2 used the next band down. Grower \$18.92 short. |
| TC-15 | R3 | Corn test weight 52.9 lb | 900115 | 0 | 0 | 0.04 | 3594.96 | OK | 0 | 0 | 0.04 | 3594.96 | OK | Pass | 52.0 to 52.9 band. |
| TC-16 | R3 | Corn test weight 52.0 lb | 900116 | 0 | 0 | 0.04 | 3539.65 | OK | 0 | 0 | 0.07 | 3512.22 | OK | Fail | Problem 3. 52.0 is in the \$0.04 band (52.0 to 52.9). RC2 used the next band down. Grower \$27.43 short. |
| TC-17 | R3 | Corn test weight 51.9 lb | 900117 | 0 | 0 | 0.07 | 3720.69 | OK | 0 | 0 | 0.07 | 3720.69 | OK | Pass | 51.0 to 51.9 band. |
| TC-18 | R3 | Corn test weight 51.0 lb | 900118 | 0 | 0 | 0.07 | 3391.53 | OK | 0 | 0 | 0.1 | 3365.03 | OK | Fail | Problem 3. 51.0 is in the \$0.07 band (51.0 to 51.9). RC2 used the next band down. Grower \$26.50 short. |
| TC-19 | R3 | Corn test weight 50.9 lb | 900119 | 0 | 0 | 0.1 | 3403.13 | OK | 0 | 0 | 0.1 | 3403.13 | OK | Pass | 50.0 to 50.9 band. |
| TC-20 | R3 | Corn test weight 50.0 lb | 900120 | 0 | 0 | 0.1 | 3682.11 | OK | 0 | 0 | 0.15 | 3633.79 | HOLD | Fail | Problem 3. 50.0 is in the \$0.10 band and stays OK. RC2 docked \$0.15 and put the ticket on HOLD. Grower \$48.32 short and the check would be stopped. |
| TC-21 | R3 | Corn test weight 49.9 lb, goes to HOLD | 900121 | 0 | 0 | 0.15 | 3346.4 | HOLD | 0 | 0 | 0.15 | 3346.4 | HOLD | Pass | Below 50.0: \$0.15 and HOLD, still calculated. |
| TC-22 | R3 | Corn test weight 47.5 lb, goes to HOLD | 900122 | 0 | 0 | 0.15 | 3326.24 | HOLD | 0 | 0 | 0.15 | 3326.24 | HOLD | Pass | Below 50.0: \$0.15 and HOLD, still calculated. |
| TC-23 | R1-R3 | Everything at once: wet, light, damage and FM over | 900123 | 9.38 | 327.99 | 0.04 | 2880.7 | OK | 9.38 | 327.99 | 0.04 | 2880.7 | OK | Pass | 6.7 over: 9.38% shrink, \$0.352 drying. Damage 2 x \$0.02 and FM 1 x \$0.03 are also right. |
| TC-24 | R4 | Scaled 08/31, day before the new schedule | 900124 | 4.9 | 144.11 | 0.06 | 3206.01 | OK | 4.9 | 144.11 | 0.06 | 3206.01 | OK | Pass | 2025 schedule: 3.3 rounds up to 3.5. Test weight 2.6 under counts as 3 lb. |
| TC-25 | R4 | Scaled 09/01, same load as TC-24 | 900125 | 4.62 | 150.98 | 0.07 | 3200.3 | OK | 4.62 | 150.98 | 0.07 | 3200.3 | OK | Pass | 2026 schedule: 3.3 over, test weight in the 51.0 to 51.9 band. |
| TC-26 | R4 | Scaled 08/29, edited 09/02 | 900126 | 3.5 | 109.57 | 0.02 | 3546.4 | OK | 3.5 | 109.57 | 0.02 | 3546.4 | OK | Pass | Goes by scale date, so 2025 schedule: 2.2 rounds up to 2.5. |
| TC-27 | R5 | LOCK25 contract, wet corn (18.3%) | 900127 | 4.9 | 147.66 | 0 | 3516.65 | OK | 4.9 | 154.69 | 0 | 3509.62 | OK | Fail | Problem 2. Should be the 2025 rate: 3.5 x \$0.045 = \$0.1575. RC2 used the 2026 rate, \$0.165. Shrink is right. Grower \$7.03 short. |
| TC-28 | R5 | LOCK25 contract, wet corn over 20 | 900128 | 11.2 | 345.09 | 0 | 3153.39 | OK | 11.2 | 389.18 | 0 | 3109.3 | OK | Fail | Problem 2. Should be the 2025 rate: 8.0 x \$0.045 = \$0.36. RC2 used the 2026 rate, \$0.406. Shrink is right. Grower \$44.09 short. |
| TC-29 | R5 | LOCK25 contract, dry corn, light test weight | 900129 | 0 | 0 | 0.06 | 3565.53 | OK | 0 | 0 | 0.06 | 3565.53 | OK | Pass | 2025 test weight rule: 2.6 under counts as 3 lb, \$0.06. Dry corn, so this one misses problem 2. |
| TC-30 | R5 | Contract without the lock, wet corn | 900130 | 4.62 | 149.85 | 0 | 3289.17 | OK | 4.62 | 149.85 | 0 | 3289.17 | OK | Pass | Contract 25-1216 has no lock, so 2026 schedule: 3.3 over. |
| TC-31 | REG | Soybeans under base (12.6%) | 900131 | 0 | 0 | 0 | 9008.53 | OK | 0 | 0 | 0 | 9008.53 | OK | Pass | Under 13.0, no shrink. |
| TC-32 | REG | Soybeans between half points (13.2%) | 900132 | 0.75 | 0 | 0 | 8890.87 | OK | 0.3 | 0 | 0 | 8931.17 | OK | Fail | Problem 1. 0.2 over should round up to 0.5: 0.75% shrink. RC2 used 0.2. Grower \$40.30 over. |
| TC-33 | REG | Soybeans on a whole point (14.0%) | 900133 | 1.5 | 0 | 0 | 8439.03 | OK | 1.5 | 0 | 0 | 8439.03 | OK | Pass | 1.0 over, 1.50% shrink. A whole point, so it misses problem 1. |
| TC-34 | REG | Soybeans wet, damage and FM over (15.7%) | 900134 | 4.5 | 0 | 0 | 8299.34 | OK | 4.05 | 0 | 0 | 8338.53 | OK | Fail | Problem 1. 2.7 over should round up to 3.0: 4.50% shrink. RC2 used 2.7. Damage and FM rates are right. Grower \$39.19 over. |
| TC-35 | REG | Oats, wet (15.5%) | 900135 | 2.25 | 0 | 0 | 2226.75 | OK | 2.25 | 0 | 0 | 2226.75 | OK | Pass | 1.5 over, 2.25% shrink. Already on a half point, so it would not show problem 1 in oats. |
| TC-36 | REG | Voided corn ticket | 900136 | 0 | 0 | 0 | 0 | VOID | 0 | 0 | 0 | 0 | VOID | Pass | Stays VOID with zero amounts. Test weight is 55.2 lb, so it misses problem 4. |

**Sheet: Split cases**

| Case | CR item | What it checks | Ticket | Owner | Account | Split % | Expected bu | Actual bu (RC2) | Result | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| TC-37 | R6 | 50/50 split, odd hundredth | 900137 | 1 | 9101 | 50 | 452.14 | 452.14 | Pass | net\_bu 904.29. Rounded shares add to 904.30. Owner 1 gives up 0.01. |
|   |   |   |   | 2 | 9102 | 50 | 452.15 | 452.15 |   |   |
|   |   |   |   | Total |   |   | 904.29 | 904.29 |   |   |
| TC-38 | R6 | 60/40 split | 900138 | 1 | 9101 | 60 | 507.96 | 507.96 | Pass | net\_bu 846.60. Rounded shares add to 846.60. No adjustment needed. |
|   |   |   |   | 2 | 9102 | 40 | 338.64 | 338.64 |   |   |
|   |   |   |   | Total |   |   | 846.6 | 846.6 |   |   |
| TC-39 | R6 | Three-way split, comes up short | 900139 | 1 | 9101 | 33.33 | 283.64 | 283.64 | Pass | net\_bu 850.99. Rounded shares add to 850.98. Owner 1 takes 0.01. |
|   |   |   |   | 2 | 9102 | 33.33 | 283.63 | 283.63 |   |   |
|   |   |   |   | 3 | 9103 | 33.34 | 283.72 | 283.72 |   |   |
|   |   |   |   | Total |   |   | 850.99 | 850.99 |   |   |
| TC-40 | R6 | Three-way split, comes up over | 900140 | 1 | 9101 | 33.33 | 292.13 | 292.13 | Pass | net\_bu 876.50. Rounded shares add to 876.51. Owner 1 gives up 0.01. |
|   |   |   |   | 2 | 9102 | 33.33 | 292.14 | 292.14 |   |   |
|   |   |   |   | 3 | 9103 | 33.34 | 292.23 | 292.23 |   |   |
|   |   |   |   | Total |   |   | 876.5 | 876.5 |   |   |
| TC-41 | R6 | 50/25/25 split | 900141 | 1 | 9101 | 50 | 433.92 | 433.92 | Pass | net\_bu 867.86. Rounded shares add to 867.87. Owner 1 gives up 0.01. |
|   |   |   |   | 2 | 9102 | 25 | 216.97 | 216.97 |   |   |
|   |   |   |   | 3 | 9103 | 25 | 216.97 | 216.97 |   |   |
|   |   |   |   | Total |   |   | 867.86 | 867.86 |   |   |
| TC-42 | R6 | 50/50 split scaled before 09/01 | 900142 | 1 | 9101 | 50 | 435.66 | 435.66 | Pass | net\_bu 871.33. Rounded shares add to 871.34. Owner 1 gives up 0.01. |
|   |   |   |   | 2 | 9102 | 50 | 435.67 | 435.67 |   | Scaled 08/31 and still adjusted, as R6 says. |
|   |   |   |   | Total |   |   | 871.33 | 871.33 |   |   |
| TC-43 | R6 | Soybean 50/50 split | 900143 | 1 | 9101 | 50 | 421.66 | 421.66 | Pass | net\_bu 843.33. Rounded shares add to 843.34. Owner 1 gives up 0.01. |
|   |   |   |   | 2 | 9102 | 50 | 421.67 | 421.67 |   | R6 applies to soybeans too. |
|   |   |   |   | Total |   |   | 843.33 | 843.33 |   |   |

**Sheet: Replay differences**

| Replay | Ticket | Commodity | Field | Expected | RC2 | Difference | Explained by CR? (Y/N) | Reason |
|---|---|---|---|---|---|---|---|---|
| 1 | 48286 | CORN | sp1\_bu | 263.12 | 263.12 | 0 | Y | R6. Rounded shares add to 789.41, net\_bu is 789.42, so owner 1 takes 0.01. 8.3.2 gave 263.11. |
| 1 | 48307 | CORN | sp1\_bu | 106.45 | 106.45 | 0 | Y | R6. Rounded shares add to 319.35, net\_bu is 319.36, so owner 1 takes 0.01. 8.3.2 gave 106.44. |
| 1 | 48313 | CORN | sp1\_bu | 392.36 | 392.36 | 0 | Y | R6. Rounded shares add to 784.75, net\_bu is 784.74, so owner 1 gives up 0.01. 8.3.2 gave 392.37. |
| 1 | 48330 | CORN | sp1\_bu | 271.99 | 271.99 | 0 | Y | R6. Rounded shares add to 816.08, net\_bu is 816.07, so owner 1 gives up 0.01. 8.3.2 gave 272.00. |
| 1 | 48351 | CORN | sp1\_bu | 372.06 | 372.06 | 0 | Y | R6. Rounded shares add to 744.14, net\_bu is 744.13, so owner 1 gives up 0.01. 8.3.2 gave 372.07. |
| 1 | 48375 | CORN | sp1\_bu | 413.44 | 413.44 | 0 | Y | R6. Rounded shares add to 826.90, net\_bu is 826.89, so owner 1 gives up 0.01. 8.3.2 gave 413.45. |
| 1 | 48382 | CORN | sp1\_bu | 104.68 | 104.68 | 0 | Y | R6. Rounded shares add to 314.10, net\_bu is 314.09, so owner 1 gives up 0.01. 8.3.2 gave 104.69. |
| 1 | 48405 | CORN | sp1\_bu | 174.2 | 174.2 | 0 | Y | R6. Rounded shares add to 348.42, net\_bu is 348.41, so owner 1 gives up 0.01. 8.3.2 gave 174.21. |
| 1 | 48459 | CORN | sp1\_bu | 272.49 | 272.49 | 0 | Y | R6. Rounded shares add to 817.52, net\_bu is 817.53, so owner 1 takes 0.01. 8.3.2 gave 272.48. |
| 1 | 48489 | SOYB | sp1\_bu | 300.52 | 300.52 | 0 | Y | R6. Rounded shares add to 901.68, net\_bu is 901.67, so owner 1 gives up 0.01. 8.3.2 gave 300.53. |
| 1 | 48522 | CORN | sp1\_bu | 130.4 | 130.4 | 0 | Y | R6. Rounded shares add to 391.27, net\_bu is 391.26, so owner 1 gives up 0.01. 8.3.2 gave 130.41. |
| 1 | 48612 | CORN | sp1\_bu | 297.24 | 297.24 | 0 | Y | R6. Rounded shares add to 891.84, net\_bu is 891.83, so owner 1 gives up 0.01. 8.3.2 gave 297.25. |
| 1 | 48760 | SOYB | sp1\_bu | 129.77 | 129.77 | 0 | Y | R6. Rounded shares add to 389.32, net\_bu is 389.33, so owner 1 takes 0.01. 8.3.2 gave 129.76. |
| 1 | 48765 | CORN | sp1\_bu | 458.84 | 458.84 | 0 | Y | R6. Rounded shares add to 917.71, net\_bu is 917.70, so owner 1 gives up 0.01. 8.3.2 gave 458.85. |
| 2 | 48270 | SOYB | net\_amt | 8809.94 | 8863.61 | 53.67 | N | Problem 1. shrink\_pct 0.90, should be 1.50. 13.6% is 0.6 over, rounds up to 1.0. |
| 2 | 48324 | SOYB | net\_amt | 8966.09 | 9020.67 | 54.58 | N | Problem 1. shrink\_pct 0.90, should be 1.50. 13.6% is 0.6 over, rounds up to 1.0. |
| 2 | 48390 | SOYB | net\_amt | 8767.76 | 8807.57 | 39.81 | N | Problem 1. shrink\_pct 0.30, should be 0.75. 13.2% is 0.2 over, rounds up to 0.5. |
| 2 | 48427 | SOYB | net\_amt | 3107.58 | 3116.95 | 9.37 | N | Problem 1. shrink\_pct 0.45, should be 0.75. 13.3% is 0.3 over, rounds up to 0.5. |
| 2 | 48432 | SOYB | net\_amt | 4480.87 | 4487.74 | 6.87 | N | Problem 1. shrink\_pct 0.60, should be 0.75. 13.4% is 0.4 over, rounds up to 0.5. |
| 2 | 48434 | SOYB | net\_amt | 8660.08 | 8686.31 | 26.23 | N | Problem 1. shrink\_pct 0.45, should be 0.75. 13.3% is 0.3 over, rounds up to 0.5. |
| 2 | 48435 | SOYB | net\_amt | 9450.56 | 9507.67 | 57.11 | N | Problem 1. shrink\_pct 0.15, should be 0.75. 13.1% is 0.1 over, rounds up to 0.5. |
| 2 | 48468 | SOYB | net\_amt | 8464.51 | 8477.37 | 12.86 | N | Problem 1. shrink\_pct 1.35, should be 1.50. 13.9% is 0.9 over, rounds up to 1.0. |
| 2 | 48470 | SOYB | net\_amt | 8510.84 | 8563.45 | 52.61 | N | Problem 1. shrink\_pct 2.40, should be 3.00. 14.6% is 1.6 over, rounds up to 2.0. |
| 2 | 48476 | SOYB | net\_amt | 8161.92 | 8199.14 | 37.22 | N | Problem 1. shrink\_pct 1.05, should be 1.50. 13.7% is 0.7 over, rounds up to 1.0. Owner bushels are off too. |
| 2 | 48485 | SOYB | net\_amt | 8075.6 | 8112.84 | 37.24 | N | Problem 1. shrink\_pct 1.80, should be 2.25. 14.2% is 1.2 over, rounds up to 1.5. |
| 2 | 48490 | SOYB | net\_amt | 8453.33 | 8492.23 | 38.9 | N | Problem 1. shrink\_pct 1.80, should be 2.25. 14.2% is 1.2 over, rounds up to 1.5. |
| 2 | 48496 | SOYB | net\_amt | 8385.93 | 8437.03 | 51.1 | N | Problem 1. shrink\_pct 0.90, should be 1.50. 13.6% is 0.6 over, rounds up to 1.0. |
| 2 | 48498 | SOYB | net\_amt | 8495.36 | 8521.11 | 25.75 | N | Problem 1. shrink\_pct 0.45, should be 0.75. 13.3% is 0.3 over, rounds up to 0.5. |
| 2 | 48502 | SOYB | net\_amt | 9121.35 | 9162.69 | 41.34 | N | Problem 1. shrink\_pct 0.30, should be 0.75. 13.2% is 0.2 over, rounds up to 0.5. |
| 2 | 48506 | SOYB | net\_amt | 9591.8 | 9620.97 | 29.17 | N | Problem 1. shrink\_pct 1.20, should be 1.50. 13.8% is 0.8 over, rounds up to 1.0. |
| 2 | 48517 | SOYB | net\_amt | 9932.34 | 9992.43 | 60.09 | N | Problem 1. shrink\_pct 0.15, should be 0.75. 13.1% is 0.1 over, rounds up to 0.5. |
| 2 | 48532 | SOYB | net\_amt | 8758.53 | 8812.74 | 54.21 | N | Problem 1. shrink\_pct 2.40, should be 3.00. 14.6% is 1.6 over, rounds up to 2.0. |
| 2 | 48535 | SOYB | net\_amt | 9170.57 | 9198.55 | 27.98 | N | Problem 1. shrink\_pct 1.20, should be 1.50. 13.8% is 0.8 over, rounds up to 1.0. Owner bushels are off too. |
| 2 | 48555 | SOYB | net\_amt | 3647.4 | 3658.6 | 11.2 | N | Problem 1. shrink\_pct 1.95, should be 2.25. 14.3% is 1.3 over, rounds up to 1.5. |
| 2 | 48577 | SOYB | net\_amt | 4053.22 | 4059.39 | 6.17 | N | Problem 1. shrink\_pct 0.60, should be 0.75. 13.4% is 0.4 over, rounds up to 0.5. Owner bushels are off too. |
| 2 | 48581 | SOYB | net\_amt | 4852.25 | 4874.62 | 22.37 | N | Problem 1. shrink\_pct 1.80, should be 2.25. 14.2% is 1.2 over, rounds up to 1.5. |
| 2 | 48590 | SOYB | net\_amt | 9608.28 | 9622.87 | 14.59 | N | Problem 1. shrink\_pct 0.60, should be 0.75. 13.4% is 0.4 over, rounds up to 0.5. |
| 2 | 48602 | SOYB | net\_amt | 4658.23 | 4679.53 | 21.3 | N | Problem 1. shrink\_pct 1.05, should be 1.50. 13.7% is 0.7 over, rounds up to 1.0. |
| 2 | 48634 | SOYB | net\_amt | 8971.28 | 9025.95 | 54.67 | N | Problem 1. shrink\_pct 0.90, should be 1.50. 13.6% is 0.6 over, rounds up to 1.0. |
| 2 | 48647 | SOYB | net\_amt | 5008.44 | 5031.14 | 22.7 | N | Problem 1. shrink\_pct 0.30, should be 0.75. 13.2% is 0.2 over, rounds up to 0.5. |
| 2 | 48649 | SOYB | net\_amt | 9098.15 | 9111.83 | 13.68 | N | Problem 1. shrink\_pct 0.60, should be 0.75. 13.4% is 0.4 over, rounds up to 0.5. |
| 2 | 48651 | SOYB | net\_amt | 3430.17 | 3435.45 | 5.28 | N | Problem 1. shrink\_pct 3.60, should be 3.75. 15.4% is 2.4 over, rounds up to 2.5. |
| 2 | 48674 | SOYB | net\_amt | 9499.02 | 9556.49 | 57.47 | N | Problem 1. shrink\_pct 0.15, should be 0.75. 13.1% is 0.1 over, rounds up to 0.5. |
| 2 | 48692 | SOYB | net\_amt | 8505.5 | 8544.43 | 38.93 | N | Problem 1. shrink\_pct 1.05, should be 1.50. 13.7% is 0.7 over, rounds up to 1.0. |
| 2 | 48704 | SOYB | net\_amt | 9193.81 | 9207.7 | 13.89 | N | Problem 1. shrink\_pct 0.60, should be 0.75. 13.4% is 0.4 over, rounds up to 0.5. |
| 2 | 48705 | SOYB | net\_amt | 8541.55 | 8594.02 | 52.47 | N | Problem 1. shrink\_pct 1.65, should be 2.25. 14.1% is 1.1 over, rounds up to 1.5. |
| 2 | 48717 | SOYB | net\_amt | 5420.23 | 5453.3 | 33.07 | N | Problem 1. shrink\_pct 0.90, should be 1.50. 13.6% is 0.6 over, rounds up to 1.0. |
| 2 | 48730 | SOYB | net\_amt | 4997.49 | 5012.61 | 15.12 | N | Problem 1. shrink\_pct 0.45, should be 0.75. 13.3% is 0.3 over, rounds up to 0.5. |
| 2 | 48734 | SOYB | net\_amt | 4047.36 | 4065.92 | 18.56 | N | Problem 1. shrink\_pct 1.05, should be 1.50. 13.7% is 0.7 over, rounds up to 1.0. |
| 2 | 48748 | SOYB | net\_amt | 4885.24 | 4915.18 | 29.94 | N | Problem 1. shrink\_pct 1.65, should be 2.25. 14.1% is 1.1 over, rounds up to 1.5. |
| 2 | 48764 | SOYB | net\_amt | 3096.54 | 3110.61 | 14.07 | N | Problem 1. shrink\_pct 0.30, should be 0.75. 13.2% is 0.2 over, rounds up to 0.5. |
| 2 | 48249 | CORN | net\_amt | 2711.91 | 2663.37 | -48.54 | N | Problem 2. dry\_amt 349.78, should be 301.24. LOCK25 contract 25-1203, 22.8%: rate 0.418, should be 0.36. |
| 2 | 48321 | CORN | net\_amt | 1974.92 | 1971.02 | -3.9 | N | Problem 2. dry\_amt 62.36, should be 58.46. LOCK25 contract 25-1203, 17.4%: rate 0.12, should be 0.1125. |
| 2 | 48350 | CORN | net\_amt | 3199.44 | 3191.02 | -8.42 | N | Problem 2. dry\_amt 122.01, should be 113.59. LOCK25 contract 25-1187, 17.9%: rate 0.145, should be 0.135. |
| 2 | 48355 | CORN | net\_amt | 3323.51 | 3318.95 | -4.56 | N | Problem 2. dry\_amt 168.55, should be 163.99. LOCK25 contract 25-1203, 18.7%: rate 0.185, should be 0.18. |
| 2 | 48363 | CORN | net\_amt | 1156.35 | 1134.78 | -21.57 | N | Problem 2. dry\_amt 160.23, should be 138.66. LOCK25 contract 25-1203, 23.2%: rate 0.442, should be 0.3825. |
| 2 | 48381 | CORN | net\_amt | 3068.67 | 3047.04 | -21.63 | N | Problem 2. dry\_amt 216.34, should be 194.71. LOCK25 contract 25-1203, 20.0%: rate 0.25, should be 0.225. |
| 2 | 48414 | CORN | net\_amt | 3112.66 | 3075.15 | -37.51 | N | Problem 2. dry\_amt 301.91, should be 264.40. LOCK25 contract 25-1187, 21.4%: rate 0.334, should be 0.2925. |
| 2 | 48452 | CORN | net\_amt | 3307.68 | 3309.88 | 2.2 | N | Problem 2. dry\_amt 136.68, should be 138.88. LOCK25 contract 25-1187, 18.1%: rate 0.155, should be 0.1575. |

… (17 more rows in the original file)

**Sheet: Fix details**

| Fix details for 8.4.0 RC2 |   |   |   |   |   |
|---|---|---|---|---|---|
| No. | What RC2 does | What it should do | Tickets that show it | Where to look | Retest |
| 1 | Soybeans scaled 09/01/2026 or later: shrink is worked on the exact tenth over 13.0%. | Points over base still round up to the next half point for soybeans and oats (calc reference, section 2). Only corn changes. | 900132 (TC-32), 13.2%: RC2 shrink 0.30%, should be 0.75%. net\_amt 8,931.17, should be 8,890.87.<br>900134 (TC-34), 15.7%: RC2 shrink 4.05%, should be 4.50%. net\_amt 8,338.53, should be 8,299.34. | The new shared moisture routine. It looks as if the 2026 proration runs for every commodity, not just corn. The same soybeans on 2025 dates are right in replay 1. Check oats too, they use the same routine. | TC-31 to TC-35, the 37 replay 2 tickets marked Problem 1, and the new oats case A below. |
| 2 | Corn on a LOCK25 contract, scaled 09/01/2026 or later: drying uses \$0.05 and \$0.06 per exact tenth. | LOCK25 keeps the whole 2025 corn schedule: points rounded up to the half, at \$0.045 (R5). | 900127 (TC-27), 25-1187, 18.3%: RC2 rate 0.1650, should be 0.1575. dry\_amt 154.69, should be 147.66.<br>900128 (TC-28), 25-1187, 22.6%: RC2 rate 0.4060, should be 0.3600. dry\_amt 389.18, should be 345.09. | The drying rate lookup. It looks as if it checks the scale date but not disc\_sched. Shrink and test weight on the same tickets do follow the lock. disc\_sched is filled in on all 20 locked replay tickets, so the flag itself is fine. | TC-27 to TC-30, the 19 replay 2 tickets marked Problem 2, and 48638. That one is at 15.9%, where both rates give \$0.045, so it looks right today. |
| 3 | 2026 corn at exactly 53.0, 52.0, 51.0 or 50.0 lb gets the next lower band. 50.0 also goes on HOLD. | The whole number belongs to the band it starts: 53.0 to 53.9 is \$0.02, and so on. Only below 50.0 is HOLD (R3). | 900114 (TC-14), 53.0: RC2 0.04, should be 0.02.<br>900116 (TC-16), 52.0: RC2 0.07, should be 0.04.<br>900118 (TC-18), 51.0: RC2 0.10, should be 0.07.<br>900120 (TC-20), 50.0: RC2 0.15 and HOLD, should be 0.10 and OK. | The comparison at the bottom of each band, probably "greater than" where it should be "greater than or equal to". 54.0 is right (TC-12). The x.9 weights are right too. | TC-12 to TC-22, and replay 2 tickets 48487, 48570, 48596 and 48765. |
| 4 | A voided 2026 corn ticket under 50.0 lb comes out as HOLD. Its amounts stay zero. | VOID is final and nothing in the calculation changes it (calc reference, section 7). The CR leaves voids alone. | Replay 2 ticket 48285, 47.9 lb, and 48699, 48.6 lb. Both are VOID in 8.3.2 and HOLD in RC2.<br>The other three voids (48305, 48567, 48782) are over 54 lb and stay VOID. | Where HOLD is set from test weight. It probably does not check for VOID first. | TC-36, replay 2 tickets 48285 and 48699, and the new void case B below. |
| Not covered by the cases or the replays |   |   |   |   |   |
|   | What was not tested | Why it matters | Case to add | Expected result |   |
| A | Oats off the half point. TC-35 is at 15.5%, and no oats in the replays are over 14.0%. | Oats may have problem 1 and nothing here would show it. | Oats at 14.3%, scaled after 09/01/2026. | Shrink 0.75%. 0.45% means oats have problem 1. |   |
| B | A script case for a void with light corn. | TC-36 passes today with problem 4 in the build. | Voided corn at 48.0 lb, scaled after 09/01/2026. | VOID, all amounts zero. |   |
| C | LOCK25 corn under 50.0 lb. The lightest locked load was 51.0 lb. | R5 says no HOLD on locked contracts. | LOCK25 corn at 49.5 lb, 15.0% or drier. | OK, test weight dock \$0.10 (4.5 under counts as 5 lb). |   |
| D | Whether HOLD really stops a check. The exports only show the status. | R3 says no check until the manager clears the ticket. | Try to pay 900121, then clear it and try again. | Refused first, paid after it is cleared. |   |
| E | Re-rating and reprinting an August ticket. TC-26 only covers an edit. | R4 names all three. | Re-rate and reprint 900126 after 09/01/2026. | Stays on the 2025 schedule: shrink 3.50%, net\_amt 3,546.40. |   |
