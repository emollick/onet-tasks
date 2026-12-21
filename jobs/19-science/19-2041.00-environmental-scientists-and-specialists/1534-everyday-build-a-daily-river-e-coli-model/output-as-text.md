# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Picacho\_Ecoli\_Model\_2026.xlsx

[Open the file](output/Picacho_Ecoli_Model_2026.xlsx) · Excel workbook, 114 KB

**Sheet: Morning**

| Picacho Landing: morning E. coli estimate |   |   |   |
|---|---|---|---|
| Type the readings in the yellow cells. Replace every one, every morning. |   |   |   |
| Reading | Type here | Unit | Check |
| Date |   |   | Enter today's date |
| Turbidity on the sonde display at 8:00 |   | FNU | Needed. If the display is down, leave blank |
| Rain at 7:00 today, last 24 h (T = trace) |   | inches | Needed. If the bucket is down, leave blank |
| Rain on yesterday's log line (T = trace) |   | inches | Needed. Look at yesterday's line in the morning log |
| Flow at 7:00 (range check only) |   | cfs | Blank. The estimate does not need it |
| NO ESTIMATE |   |   |   |
| Turbidity and both rain figures are needed. If one is not reading, use the lab-result rule in RP-12 and call Theresa Pierce. |   |   |   |
| Estimated E. coli | - | MPN/100 mL | Best single estimate of this morning's sample. Half the time the true result is higher. |
| 90% range, low end | - | MPN/100 mL | About 9 samples in 10 should fall between the low and high ends. |
| 90% range, high end | - | MPN/100 mL | It is a wide range. The estimate is a guide, not a lab result. |
| Chance it is over 410 | - |   | Post at 33% or more. |
| Use the lab-result rule in RP-12 instead of this estimate when: |   |   |   |
| •  The sonde display or the rain bucket is down, or Theresa has said the sonde is fouled. |   |   |   |
| •  It is one of the first three mornings of water. None of the samples behind the model were taken that early in a season. |   |   |   |
| •  There is a sewage or chemical spill, or the Operations Manager tells you to. |   |   |   |
| The estimate is for the morning only. It cannot see a storm that arrives after 8:00. |   |   |   |
| Working (do not edit) |   |   |   |
| Readings complete? | FALSE |   |   |
| log10 turbidity | 0 |   |   |
| 48 h rain (in) | 0 |   |   |
| Square root of 48 h rain | 0 |   |   |
| Estimate, log10 | 0.8567 |   |   |
| Standard error of one sample, log10 | 0.3274 |   |   |
| Chance over level | 0 |   |   |

**Sheet: Practice**

| Practice mornings for training the aides |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Real mornings from the record. Type the yellow numbers into the Morning tab; it should show the answers on the right. (Ignore the note that the date is not today.) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Turbidity (FNU) | Rain today (in) | Rain yesterday (in) | Flow (cfs) | Estimate | Low | High | Chance | Sign | Lab result that day | What it shows | Working: log10 | Working: s.e. |
| 2025-06-19 | 28.8 | 0 | 0 | 542 | 71 | 24 | 210 | 0 | Do not post | 98 | Dry, clear morning. The usual case. | 1.8525 | 0.2824 |
| 2025-07-14 | 226.6 | 0.35 | 0 | 690 | 520 | 180 | 1500 | 0.64 | Post | 608 | Morning after a storm. Correct posting. | 2.713 | 0.2826 |
| 2025-08-28 | 252 | 0 | 0.56 | 674 | 650 | 220 | 1900 | 0.76 | Post | 694 | No rain today but 0.56 in on yesterday's line. Leave that line out and the chance reads 34%, not 76%. | 2.8105 | 0.2844 |
| 2025-08-21 | 93.9 | 0 | 0 | 675 | 160 | 54 | 470 | 0.08 | Do not post | 619 | A miss. Moderate turbidity and no rain, but the lab found 619. | 2.2027 | 0.2832 |
| 2025-08-25 | 412 | 0.15 | 0 | 809 | 640 | 210 | 1900 | 0.75 | Post | 355 | An unneeded posting. The lab found 355. | 2.8041 | 0.2859 |
| 2024-08-15 | 49.7 | T | 0 | 857 | 110 | 38 | 320 | 0.02 | Do not post | 263 | T typed for trace rain. | 2.0439 | 0.2813 |
| Then practice an outage: clear the turbidity cell. The banner should read NO ESTIMATE and send you to the lab-result rule. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Model**

| Model: equation, fit and posting cutoff |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Everything here is calculated from the Fit data tab, except the two yellow cells. The Morning tab reads its numbers from this tab. |   |   |   |   |   |   |
| Equation in use: fitted to 121 samples, 2022 to 2025 |   |   |   |   |   |   |
| log10(E. coli) = 0.8567 + 0.6823 x log10(turbidity) + 0.4214 x square root(rain, last 48 h) |   |   |   |   |   |   |
| E. coli in MPN/100 mL, turbidity in FNU at 8:00, rain in inches (today's 7:00 reading plus yesterday's log line). |   |   |   |   |   |   |
| Data check OK: every sample row on the Fit data tab is complete and there are no gaps. |   |   |   |   |   |   |
| Term | Coefficient | Standard error | t | p-value |   |   |
| Intercept | 0.8567 | 0.17 | 5.039 | 0 |   |   |
| log10 turbidity | 0.6823 | 0.0999 | 6.8311 | 0 |   |   |
| Square root of 48 h rain | 0.4214 | 0.1384 | 3.0446 | 0.0029 |   |   |
| Fit | Value |   |   |   |   |   |
| R squared | 0.6789 |   |   |   |   |   |
| Standard error of regression (log10) | 0.2798 |   |   |   |   |   |
| Degrees of freedom | 118 |   |   |   |   |   |
| Samples used | 121 |   |   |   |   |   |
| Adjusted R squared | 0.6734 |   |   |   |   |   |
| t value for the 90% range | 1.6579 |   |   |   |   |   |
| Posting | Value |   |   |   |   |   |
| Advisory level (MPN/100 mL) | 410 | RP-12 level for a single sample. |   |   |   |   |
| Posting cutoff: post when the chance is this or more | 0.33 | Set on 2022 to 2024. Kept the same for the refit. See 2025 test tab. |   |   |   |   |
| Estimate at which posting starts, about | 310 |   |   |   |   |   |
| Range of samples behind the model | Lowest | Highest |   |   |   |   |
| Turbidity (FNU) | 23.5 | 1598 |   |   |   |   |
| 48 h rain (in) | 0 | 1.13 |   |   |   |   |
| Flow (cfs) | 332 | 1480 |   |   |   |   |
| How the posting cutoff works on the fitted samples | Caught | Missed | Unneeded postings | Correctly not posted | Share caught |   |
| 0.33 | 23 | 5 | 8 | 85 | 0.8214 |   |
| 0.2 | 26 | 2 | 15 | 78 | 0.9286 |   |
| 0.25 | 26 | 2 | 12 | 81 | 0.9286 |   |
| 0.3 | 23 | 5 | 9 | 84 | 0.8214 |   |
| 0.35 | 23 | 5 | 7 | 86 | 0.8214 |   |
| 0.4 | 22 | 6 | 6 | 87 | 0.7857 |   |
| 0.5 | 19 | 9 | 5 | 88 | 0.6786 |   |
| These counts use the same samples the equation was fitted to. The fair test is on the 2025 test tab. |   |   |   |   |   |   |
| Working numbers for the 90% range (do not edit) |   |   |   |   |   |   |
| X'X |   |   |   | Inverse |   |   |
| 121 | 233.337 | 27.9403 |   | 0.3692 | -0.2131 | 0.2164 |
| 233.337 | 471.898 | 66.564 |   | -0.2131 | 0.1274 | -0.1415 |
| 27.9403 | 66.564 | 17.875 |   | 0.2164 | -0.1415 | 0.2446 |

**Sheet: Fit data**

| Fit data: the samples behind the equation |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per primary sample with good 8:00 readings. Rows 6 to 97 are 2022 to 2024; rows 98 to 126 are 2025. White columns are data. Shaded columns calculate themselves, down to row 276. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Result marked &gt; is above the top of the counting range; the top of the range (2,419.6) is used. T = trace rain, counted as 0.005 in. Temperature to pH were tried and are not in the equation. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Season | Lab sample ID | E. coli result (MPN/100 mL) | Lab mark | Turbidity 8:00 (FNU) | Rain, last 24 h (in) | Rain on previous day's log line (in) | Flow 7:00 (cfs) | Water temp 8:00 (C) | Specific cond. 8:00 (uS/cm) | Dissolved oxygen 8:00 (mg/L) | pH 8:00 | log10 E. coli | log10 turbidity | Square root of 48 h rain |
| 2022-06-07 | 2022 | LC22-2106-01 | 46.6 |   | 37.7 | 0 | 0 | 698 | 21.89 | 892 | 7.29 | 8.21 | 1.6684 | 1.5763 | 0 |
| 2022-06-14 | 2022 | LC22-2160-01 | 134.5 |   | 39.9 | 0 | 0 | 806 | 21.92 | 881 | 7.3 | 8.22 | 2.1287 | 1.601 | 0 |
| 2022-06-21 | 2022 | LC22-2206-01 | 109.1 |   | 79.7 | 0 | 0 | 731 | 21.95 | 915 | 7.37 | 8.21 | 2.0378 | 1.9015 | 0 |
| 2022-06-28 | 2022 | LC22-2255-01 | 85.3 |   | 29.1 | 0 | 0 | 693 | 21.77 | 877 | 7.29 | 8.25 | 1.9309 | 1.4639 | 0 |
| 2022-06-30 | 2022 | LC22-2270-01 | 590.8 |   | 157.5 | 0.16 | 0 | 866 | 22.36 | 829 | 7.08 | 8.19 | 2.7714 | 2.1973 | 0.4 |
| 2022-07-01 | 2022 | LC22-2274-01 | 75 |   | 66.5 | 0 | 0.16 | 714 | 22.03 | 851 | 7.28 | 8.24 | 1.8751 | 1.8228 | 0.4 |
| 2022-07-05 | 2022 | LC22-2305-01 | 128.3 |   | 41.8 | 0 | 0 | 739 | 22.38 | 893 | 7.22 | 8.25 | 2.1082 | 1.6212 | 0 |
| 2022-07-12 | 2022 | LC22-2353-01 | 446.2 |   | 94 | 0 | 0.11 | 640 | 21.61 | 916 | 7.31 | 8.24 | 2.6495 | 1.9731 | 0.3317 |
| 2022-07-19 | 2022 | LC22-2402-01 | 127 |   | 177.5 | 0 | 0 | 757 | 22.21 | 913 | 7.19 | 8.22 | 2.1038 | 2.2492 | 0 |
| 2022-07-26 | 2022 | LC22-2451-01 | 471.9 |   | 250.9 | 0.09 | 0.13 | 908 | 23.17 | 841 | 6.99 | 8.22 | 2.6738 | 2.3995 | 0.469 |
| 2022-07-29 | 2022 | LC22-2473-01 | 702.3 |   | 177.5 | 0.24 | 0 | 975 | 24.03 | 862 | 7.01 | 8.22 | 2.8465 | 2.2492 | 0.4899 |
| 2022-08-02 | 2022 | LC22-2498-01 | 92.2 |   | 47.6 | 0 | 0 | 955 | 23.81 | 865 | 7.06 | 8.22 | 1.9647 | 1.6776 | 0 |
| 2022-08-09 | 2022 | LC22-2552-01 | 127 |   | 124.2 | 0.1 | 0.07 | 843 | 22.82 | 851 | 7.12 | 8.23 | 2.1038 | 2.0941 | 0.4123 |
| 2022-08-10 | 2022 | LC22-2556-01 | 377.6 |   | 172.9 | 0.68 | 0.1 | 1010 | 23.5 | 792 | 7.01 | 8.21 | 2.577 | 2.2378 | 0.8832 |
| 2022-08-11 | 2022 | LC22-2564-01 | 304.2 |   | 65.5 | 0 | 0.68 | 956 | 23.64 | 819 | 7.01 | 8.24 | 2.4832 | 1.8162 | 0.8246 |
| 2022-08-16 | 2022 | LC22-2600-01 | 338.4 |   | 73.3 | 0 | 0 | 753 | 22.1 | 851 | 7.29 | 8.21 | 2.5294 | 1.8651 | 0 |
| 2022-08-23 | 2022 | LC22-2650-01 | 2419.6 | &gt; | 1186 | 1.09 | 0 | 1050 | 21.16 | 761 | 7.02 | 8.08 | 3.3837 | 3.0741 | 1.044 |
| 2022-08-24 | 2022 | LC22-2655-01 | 2081.3 |   | 562 | 0.04 | 1.09 | 889 | 21.9 | 857 | 7.09 | 8.16 | 3.3183 | 2.7497 | 1.063 |
| 2022-08-26 | 2022 | LC22-2670-01 | 2081.3 |   | 770.6 | 0.42 | 0.01 | 1080 | 21.47 | 754 | 6.97 | 8.12 | 3.3183 | 2.8868 | 0.6557 |
| 2022-08-30 | 2022 | LC22-2699-01 | 288.8 |   | 40.1 | 0 | 0 | 839 | 22.57 | 874 | 7.25 | 8.21 | 2.4606 | 1.6031 | 0 |
| 2022-08-31 | 2022 | LC22-2702-01 | 2419.6 | &gt; | 970.5 | 0.44 | 0 | 1240 | 22.12 | 719 | 6.85 | 8.09 | 3.3837 | 2.987 | 0.6633 |
| 2022-09-06 | 2022 | LC22-2748-01 | 2419.6 | &gt; | 1046 | 1.07 | 0 | 689 | 20.17 | 847 | 7.13 | 8.11 | 3.3837 | 3.0195 | 1.0344 |
| 2022-09-08 | 2022 | LC22-2759-01 | 843.3 |   | 399.5 | 0 | 0.24 | 430 | 20.45 | 925 | 7.35 | 8.21 | 2.926 | 2.6015 | 0.4899 |
| 2023-05-15 | 2023 | LC23-1946-01 | 97 |   | 46.7 | 0 | 0 | 623 | 18.45 | 911 | 7.65 | 8.23 | 1.9868 | 1.6693 | 0 |
| 2023-05-18 | 2023 | LC23-1970-01 | 110 |   | 58.3 | 0 | 0 | 1140 | 20.47 | 849 | 7.42 | 8.22 | 2.0414 | 1.7657 | 0 |
| 2023-05-22 | 2023 | LC23-1995-01 | 123 |   | 28.6 | 0 | 0 | 1110 | 20.75 | 804 | 7.48 | 8.22 | 2.0899 | 1.4564 | 0 |
| 2023-05-25 | 2023 | LC23-2018-01 | 399 |   | 199.8 | 0.47 | 0 | 953 | 19.54 | 847 | 7.48 | 8.23 | 2.601 | 2.3006 | 0.6856 |
| 2023-05-29 | 2023 | LC23-2046-01 | 31 |   | 46.5 | 0 | 0 | 821 | 19.53 | 874 | 7.61 | 8.24 | 1.4914 | 1.6675 | 0 |
| 2023-06-01 | 2023 | LC23-2069-01 | 64 |   | 49.9 | 0 | 0 | 958 | 20.37 | 860 | 7.45 | 8.25 | 1.8062 | 1.6981 | 0 |
| 2023-06-05 | 2023 | LC23-2093-01 | 98 |   | 46.6 | 0 | 0 | 1040 | 21.31 | 849 | 7.37 | 8.21 | 1.9912 | 1.6684 | 0 |
| 2023-06-08 | 2023 | LC23-2118-01 | 87 |   | 68.6 | 0 | 0 | 1110 | 21.85 | 856 | 7.31 | 8.23 | 1.9395 | 1.8363 | 0 |
| 2023-06-12 | 2023 | LC23-2145-01 | 31 |   | 52.2 | 0 | 0 | 850 | 20.39 | 885 | 7.55 | 8.22 | 1.4914 | 1.7177 | 0 |
| 2023-06-15 | 2023 | LC23-2164-01 | 108 |   | 54.8 | 0 | 0 | 1040 | 21.58 | 863 | 7.35 | 8.23 | 2.0334 | 1.7388 | 0 |
| 2023-06-19 | 2023 | LC23-2193-01 | 74 |   | 26.9 | 0 | 0 | 1240 | 23.01 | 799 | 7.16 | 8.23 | 1.8692 | 1.4298 | 0 |
| 2023-06-22 | 2023 | LC23-2212-01 | 110 |   | 47.5 | 0 | 0 | 1150 | 22.6 | 842 | 7.16 | 8.21 | 2.0414 | 1.6767 | 0 |
| 2023-06-26 | 2023 | LC23-2239-01 | 132 |   | 40.2 | 0 | 0 | 968 | 21.59 | 853 | 7.23 | 8.23 | 2.1206 | 1.6042 | 0 |
| 2023-06-29 | 2023 | LC23-2262-01 | 409 |   | 55.3 | 0 | 0 | 961 | 21.64 | 880 | 7.36 | 8.22 | 2.6117 | 1.7427 | 0 |
| 2023-07-03 | 2023 | LC23-2293-01 | 42 |   | 27.8 | 0 | 0.03 | 929 | 21.59 | 844 | 7.35 | 8.21 | 1.6232 | 1.444 | 0.1732 |
| 2023-07-06 | 2023 | LC23-2314-01 | 98 |   | 29 | 0 | 0.02 | 1070 | 22.55 | 804 | 7.2 | 8.22 | 1.9912 | 1.4624 | 0.1414 |
| 2023-07-10 | 2023 | LC23-2339-01 | 232 |   | 36.2 | 0.12 | 0 | 877 | 21.5 | 865 | 7.31 | 8.23 | 2.3655 | 1.5587 | 0.3464 |
| 2023-07-13 | 2023 | LC23-2359-01 | 783 |   | 99.4 | 0 | 0.23 | 931 | 21.59 | 853 | 7.2 | 8.22 | 2.8938 | 1.9974 | 0.4796 |
| 2023-07-20 | 2023 | LC23-2408-01 | 222 |   | 63 | 0 | 0.11 | 998 | 22.15 | 833 | 7.26 | 8.22 | 2.3464 | 1.7993 | 0.3317 |
| 2023-07-24 | 2023 | LC23-2437-01 | 42 |   | 45.7 | 0 | 0 | 1260 | 23.82 | 824 | 7.05 | 8.23 | 1.6232 | 1.6599 | 0 |
| 2023-07-27 | 2023 | LC23-2458-01 | 346 |   | 108.1 | 0 | 0 | 1190 | 23.47 | 860 | 7.15 | 8.21 | 2.5391 | 2.0338 | 0 |
| 2023-07-31 | 2023 | LC23-2488-01 | 798 |   | 106.5 | 0 | 0.25 | 1140 | 22.96 | 847 | 7.19 | 8.22 | 2.902 | 2.0273 | 0.5 |
| 2023-08-03 | 2023 | LC23-2505-01 | 62 |   | 63.2 | 0 | 0 | 1480 | 24.66 | 807 | 6.98 | 8.2 | 1.7924 | 1.8007 | 0 |
| 2023-08-07 | 2023 | LC23-2535-01 | 133 |   | 72.3 | 0.05 | 0 | 1100 | 22.99 | 858 | 7.26 | 8.24 | 2.1239 | 1.8591 | 0.2236 |
| 2023-08-10 | 2023 | LC23-2558-01 | 441 |   | 306 | 0 | 0.49 | 1050 | 22.11 | 858 | 7.25 | 8.23 | 2.6444 | 2.4857 | 0.7 |
| 2023-08-14 | 2023 | LC23-2585-01 | 172 |   | 99.5 | 0 | 0 | 980 | 21.81 | 896 | 7.27 | 8.23 | 2.2355 | 1.9978 | 0 |
| 2023-08-17 | 2023 | LC23-2608-01 | 52 |   | 25.6 | 0 | 0 | 1020 | 22.07 | 826 | 7.28 | 8.24 | 1.716 | 1.4082 | 0 |
| 2023-08-21 | 2023 | LC23-2632-01 | 188 |   | 96 | 0.15 | 0 | 1150 | 22.51 | 834 | 7.26 | 8.19 | 2.2742 | 1.9823 | 0.3873 |
| 2023-08-24 | 2023 | LC23-2656-01 | 641 |   | 226.7 | 0 | 0.42 | 1110 | 21.89 | 795 | 7.15 | 8.21 | 2.8069 | 2.3555 | 0.6481 |
| 2023-08-28 | 2023 | LC23-2683-01 | 473 |   | 113 | 0 | 0.16 | 1090 | 21.89 | 849 | 7.17 | 8.22 | 2.6749 | 2.0531 | 0.4 |
| 2023-08-31 | 2023 | LC23-2701-01 | 247 |   | 185.2 | 0 | 0.34 | 909 | 20.48 | 875 | 7.34 | 8.22 | 2.3927 | 2.2676 | 0.5831 |
| 2023-09-07 | 2023 | LC23-2750-01 | 162 |   | 145.6 | 0.75 | 0 | 880 | 20.13 | 849 | 7.45 | 8.23 | 2.2095 | 2.1632 | 0.866 |
| 2023-09-11 | 2023 | LC23-2782-01 | 234 |   | 76.6 | 0.04 | 0 | 1070 | 21.02 | 820 | 7.45 | 8.21 | 2.3692 | 1.8842 | 0.2 |

… (215 more rows and more columns in the original file)

**Sheet: Left out**

| Left out of the fit |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Every E. coli record in the lab export is either on the Fit data tab or listed here. |   |   |   |   |   |   |   |
| Collected | Client sample ID | Type | Dilution | Result (MPN/100 mL) | Paired primary (MPN/100 mL) | Difference (%) | Why left out |
| 2023-07-17 09:30 | PL1-230717 | Primary | 10 | 1702 |   |   | No usable turbidity. Sonde fouled Jul 14 to 19, 2023 (flag F). E. coli was over 410. |
| 2024-08-12 08:48 | PL1-240812 | Primary | 10 | 172 |   |   | No sonde record. Logger battery dead Aug 10 to 13, 2024. |
| 2023-05-29 09:20 | PL1-230529-D | Field duplicate | 10 | 52 | 31 | 0.506 | Field duplicate. The primary sample decides (RP-12). |
| 2023-06-05 09:31 | PL1-230605-D | Field duplicate | 10 | 41 | 98 | 0.8201 | Field duplicate. The primary sample decides (RP-12). |
| 2023-06-08 08:24 | PL1-230608-D | Field duplicate | 10 | 64 | 87 | 0.3046 | Field duplicate. The primary sample decides (RP-12). |
| 2023-06-12 09:08 | PL1-230612-D | Field duplicate | 10 | 30 | 31 | 0.0328 | Field duplicate. The primary sample decides (RP-12). |
| 2023-08-03 09:27 | PL1-230803-D | Field duplicate | 10 | 75 | 62 | 0.1898 | Field duplicate. The primary sample decides (RP-12). |
| 2023-09-21 08:25 | PL1-230921-D | Field duplicate | 10 | 267 | 310 | 0.149 | Field duplicate. The primary sample decides (RP-12). |
| 2024-06-10 08:49 | PL1-240610-D | Field duplicate | 10 | 52 | 87 | 0.5036 | Field duplicate. The primary sample decides (RP-12). |
| 2024-06-24 08:12 | PL1-240624-D | Field duplicate | 10 | 122 | 133 | 0.0863 | Field duplicate. The primary sample decides (RP-12). |
| 2024-07-01 08:51 | PL1-240701-D | Field duplicate | 10 | 169 | 186 | 0.0958 | Field duplicate. The primary sample decides (RP-12). |
| 2024-07-11 08:57 | PL1-240711-D | Field duplicate | 10 | 52 | 31 | 0.506 | Field duplicate. The primary sample decides (RP-12). |
| 2024-07-25 08:27 | PL1-240725-D | Field duplicate | 10 | 529 | 656 | 0.2143 | Field duplicate. The primary sample decides (RP-12). |
| 2024-08-05 09:01 | PL1-240805-D | Field duplicate | 10 | 320 | 239 | 0.2898 | Field duplicate. The primary sample decides (RP-12). |
| 2024-08-15 09:34 | PL1-240815-D | Field duplicate | 10 | 260 | 263 | 0.0115 | Field duplicate. The primary sample decides (RP-12). |
| 2025-07-03 08:16 | PL1-250703-D | Field duplicate | 10 | 123 | 64 | 0.631 | Field duplicate. The primary sample decides (RP-12). |
| 2025-07-14 09:27 | PL1-250714-D | Field duplicate | 10 | 825 | 608 | 0.3029 | Field duplicate. The primary sample decides (RP-12). |
| 2025-07-21 08:10 | PL1-250721-D | Field duplicate | 10 | 1489 | 1497 | 0.0054 | Field duplicate. The primary sample decides (RP-12). |
| 2022-06-28 08:29 | PL1-220628-B | Field blank | 1 | &lt;1 |   |   | Field blank. Not river water. |
| 2022-08-09 09:14 | PL1-220809-B | Field blank | 1 | &lt;1 |   |   | Field blank. Not river water. |
| 2022-09-06 09:19 | PL1-220906-B | Field blank | 1 | &lt;1 |   |   | Field blank. Not river water. |
| 2023-06-08 08:24 | PL1-230608-B | Field blank | 1 | &lt;1 |   |   | Field blank. Not river water. |
| 2023-07-10 08:16 | PL1-230710-B | Field blank | 1 | &lt;1 |   |   | Field blank. Not river water. |
| 2023-08-10 08:59 | PL1-230810-B | Field blank | 1 | &lt;1 |   |   | Field blank. Not river water. |
| 2023-09-14 09:26 | PL1-230914-B | Field blank | 1 | &lt;1 |   |   | Field blank. Not river water. |
| 2024-06-17 09:33 | PL1-240617-B | Field blank | 1 | &lt;1 |   |   | Field blank. Not river water. |
| 2024-07-22 08:11 | PL1-240722-B | Field blank | 1 | &lt;1 |   |   | Field blank. Not river water. |
| 2024-08-22 08:26 | PL1-240822-B | Field blank | 1 | &lt;1 |   |   | Field blank. Not river water. |
| 2024-09-26 09:32 | PL1-240926-B | Field blank | 1 | &lt;1 |   |   | Field blank. Not river water. |
| 2025-06-30 09:16 | PL1-250630-B | Field blank | 1 | &lt;1 |   |   | Field blank. Not river water. |
| 2025-07-31 08:58 | PL1-250731-B | Field blank | 1 | &lt;1 |   |   | Field blank. Not river water. |
| 2025-09-04 08:43 | PL1-250904-B | Field blank | 1 | &lt;1 |   |   | Field blank. Not river water. |
| Total coliform results (153) were not used; the advisory is based on E. coli. All blanks were below 1 MPN/100 mL. |   |   |   |   |   |   |   |

**Sheet: 2025 test**

| 2025 test: fitted on 2022 to 2024, tested on 2025 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The test equation below uses only the 2022 to 2024 rows. The posting cutoff was set on those rows, then both were held fixed for 2025. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Test equation | Coefficient | Standard error |   | Count of sample days | Model, 2022 to 2024 (used to set cutoff) |   | Model, 2025 test |   | Current rule, 2025 |   |   |   | Working: X'X and inverse (2022 to 2024) |   |   |
| Intercept | 0.8766 | 0.2006 |   | Over 410 and posted (caught) | 16 |   | 7 |   | 3 |   |   |   | 92 | 178.375 | 22.3486 |
| log10 turbidity | 0.6574 | 0.117 |   | Over 410, not posted (missed) | 4 |   | 1 |   | 5 |   |   |   | 178.375 | 361.356 | 52.784 |
| Square root of 48 h rain | 0.4537 | 0.1527 |   | Not over 410 but posted | 6 |   | 1 |   | 5 |   |   |   | 22.3486 | 52.784 | 14.525 |
| R squared | 0.6724 |   |   | Not over 410, not posted | 66 |   | 20 |   | 16 |   |   |   | 0.5174 | -0.2965 | 0.2815 |
| Standard error (log10) | 0.2789 |   |   | Share caught | 0.8 |   | 0.875 |   | 0.375 |   |   |   | -0.2965 | 0.1758 | -0.1827 |
| Degrees of freedom | 89 |   |   | 2025 results inside the 90% range |   |   | 25 of 29 |   |   |   |   |   | 0.2815 | -0.1827 | 0.2998 |
| Posting cutoff | 0.33 |   |   | 2025 typical error, log10 (RMSE) |   |   | 0.286 |   |   |   |   |   |   |   |   |
| Current rule sign = the result of the sample before. Results arrive the day after sampling and 2025 samples were at least three days apart, so that result was always in hand. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Set | Lab result | Estimate | 90% low | 90% high | Chance over 410 | Over 410? | Model sign | Model outcome | Current rule (2025 only): last result in hand | Current rule sign | Current rule outcome | Working: log10 | Working: s.e. |   |
| 2022-06-07 | Fit 2022-24 | 46.6 | 81.8172 | 27.8446 | 240.407 | 0.01 | No | No post | Correctly off |   |   |   | 1.9128 | 0.2816 |   |
| 2022-06-14 | Fit 2022-24 | 134.5 | 84.9251 | 28.9153 | 249.428 | 0.01 | No | No post | Correctly off |   |   |   | 1.929 | 0.2815 |   |
| 2022-06-21 | Fit 2022-24 | 109.1 | 133.833 | 45.4032 | 394.497 | 0.04 | No | No post | Correctly off |   |   |   | 2.1266 | 0.2825 |   |
| 2022-06-28 | Fit 2022-24 | 85.3 | 69.012 | 23.4053 | 203.486 | 0 | No | No post | Correctly off |   |   |   | 1.8389 | 0.2825 |   |
| 2022-06-30 | Fit 2022-24 | 590.8 | 318.054 | 108.49 | 932.422 | 0.35 | Yes | Post | Caught |   |   |   | 2.5025 | 0.281 |   |
| 2022-07-01 | Fit 2022-24 | 75 | 180.445 | 61.1579 | 532.399 | 0.11 | No | No post | Correctly off |   |   |   | 2.2563 | 0.2827 |   |
| 2022-07-05 | Fit 2022-24 | 128.3 | 87.5623 | 29.8217 | 257.1 | 0.01 | No | No post | Correctly off |   |   |   | 1.9423 | 0.2814 |   |
| 2022-07-12 | Fit 2022-24 | 446.2 | 210.934 | 72.0595 | 617.452 | 0.15 | Yes | No post | Missed |   |   |   | 2.3241 | 0.2806 |   |
| 2022-07-19 | Fit 2022-24 | 127 | 226.546 | 74.9747 | 684.54 | 0.19 | No | No post | Correctly off |   |   |   | 2.3552 | 0.2889 |   |
| 2022-07-26 | Fit 2022-24 | 471.9 | 464.255 | 157.503 | 1368.44 | 0.58 | Yes | Post | Caught |   |   |   | 2.6668 | 0.2824 |   |
| 2022-07-29 | Fit 2022-24 | 702.3 | 377.933 | 128.717 | 1109.67 | 0.45 | Yes | Post | Caught |   |   |   | 2.5774 | 0.2814 |   |
| 2022-08-02 | Fit 2022-24 | 92.2 | 95.3702 | 32.4935 | 279.917 | 0.01 | No | No post | Correctly off |   |   |   | 1.9794 | 0.2813 |   |
| 2022-08-09 | Fit 2022-24 | 127 | 275.596 | 94.0608 | 807.49 | 0.27 | No | No post | Correctly off |   |   |   | 2.4403 | 0.2809 |   |
| 2022-08-10 | Fit 2022-24 | 377.6 | 560.199 | 184.777 | 1698.39 | 0.68 | No | Post | Unneeded |   |   |   | 2.7483 | 0.2898 |   |
| 2022-08-11 | Fit 2022-24 | 304.2 | 278.395 | 89.01 | 870.734 | 0.29 | No | No post | Correctly off |   |   |   | 2.4447 | 0.2979 |   |
| 2022-08-16 | Fit 2022-24 | 338.4 | 126.668 | 43.0293 | 372.88 | 0.04 | No | No post | Correctly off |   |   |   | 2.1027 | 0.2821 |   |
| 2022-08-23 | Fit 2022-24 | 2419.6 | 2349.99 | 768.027 | 7190.46 | 0.99 | Yes | Post | Caught |   |   |   | 3.3711 | 0.2922 |   |
| 2022-08-24 | Fit 2022-24 | 2081.3 | 1467.11 | 482.537 | 4460.64 | 0.97 | Yes | Post | Caught |   |   |   | 3.1665 | 0.2905 |   |
| 2022-08-26 | Fit 2022-24 | 2081.3 | 1179.81 | 389.67 | 3572.14 | 0.94 | Yes | Post | Caught |   |   |   | 3.0718 | 0.2895 |   |
| 2022-08-30 | Fit 2022-24 | 288.8 | 85.2047 | 29.0115 | 250.24 | 0.01 | No | No post | Correctly off |   |   |   | 1.9305 | 0.2815 |   |
| 2022-08-31 | Fit 2022-24 | 2419.6 | 1383.88 | 452.636 | 4231.03 | 0.96 | Yes | Post | Caught |   |   |   | 3.1411 | 0.292 |   |
| 2022-09-06 | Fit 2022-24 | 2419.6 | 2142.1 | 702.257 | 6534.06 | 0.99 | Yes | Post | Caught |   |   |   | 3.3308 | 0.2914 |   |
| 2022-09-08 | Fit 2022-24 | 843.3 | 644.194 | 216.142 | 1919.97 | 0.75 | Yes | Post | Caught |   |   |   | 2.809 | 0.2853 |   |
| 2023-05-15 | Fit 2022-24 | 97 | 94.181 | 32.0876 | 276.432 | 0.01 | No | No post | Correctly off |   |   |   | 1.974 | 0.2813 |   |
| 2023-05-18 | Fit 2022-24 | 110 | 108.969 | 37.1051 | 320.014 | 0.02 | No | No post | Correctly off |   |   |   | 2.0373 | 0.2815 |   |
| 2023-05-22 | Fit 2022-24 | 123 | 68.2302 | 23.1329 | 201.244 | 0 | No | No post | Correctly off |   |   |   | 1.834 | 0.2826 |   |
| 2023-05-25 | Fit 2022-24 | 399 | 501.155 | 169.249 | 1483.95 | 0.62 | No | Post | Unneeded |   |   |   | 2.7 | 0.2836 |   |
| 2023-05-29 | Fit 2022-24 | 31 | 93.9156 | 31.997 | 275.655 | 0.01 | No | No post | Correctly off |   |   |   | 1.9727 | 0.2813 |   |
| 2023-06-01 | Fit 2022-24 | 64 | 98.375 | 33.517 | 288.738 | 0.02 | No | No post | Correctly off |   |   |   | 1.9929 | 0.2813 |   |
| 2023-06-05 | Fit 2022-24 | 98 | 94.0484 | 32.0424 | 276.044 | 0.01 | No | No post | Correctly off |   |   |   | 1.9734 | 0.2813 |   |
| 2023-06-08 | Fit 2022-24 | 87 | 121.269 | 41.2313 | 356.672 | 0.03 | No | No post | Correctly off |   |   |   | 2.0837 | 0.2819 |   |
| 2023-06-12 | Fit 2022-24 | 31 | 101.333 | 34.522 | 297.442 | 0.02 | No | No post | Correctly off |   |   |   | 2.0057 | 0.2814 |   |
| 2023-06-15 | Fit 2022-24 | 108 | 104.623 | 35.6371 | 307.15 | 0.02 | No | No post | Correctly off |   |   |   | 2.0196 | 0.2814 |   |
| 2023-06-19 | Fit 2022-24 | 74 | 65.5363 | 22.1929 | 193.531 | 0 | No | No post | Correctly off |   |   |   | 1.8165 | 0.2829 |   |
| 2023-06-22 | Fit 2022-24 | 110 | 95.2385 | 32.4485 | 279.531 | 0.01 | No | No post | Correctly off |   |   |   | 1.9788 | 0.2813 |   |
| 2023-06-26 | Fit 2022-24 | 132 | 85.3444 | 29.0595 | 250.646 | 0.01 | No | No post | Correctly off |   |   |   | 1.9312 | 0.2815 |   |
| 2023-06-29 | Fit 2022-24 | 409 | 105.249 | 35.849 | 309.002 | 0.02 | No | No post | Correctly off |   |   |   | 2.0222 | 0.2814 |   |
| 2023-07-03 | Fit 2022-24 | 42 | 80.2523 | 26.9798 | 238.713 | 0.01 | No | No post | Correctly off |   |   |   | 1.9045 | 0.2848 |   |
| 2023-07-06 | Fit 2022-24 | 98 | 79.8183 | 26.9264 | 236.607 | 0.01 | No | No post | Correctly off |   |   |   | 1.9021 | 0.2839 |   |
| 2023-07-10 | Fit 2022-24 | 232 | 114.397 | 38.2369 | 342.25 | 0.03 | No | No post | Correctly off |   |   |   | 2.0584 | 0.2863 |   |
| 2023-07-13 | Fit 2022-24 | 783 | 255.389 | 86.7456 | 751.897 | 0.23 | Yes | No post | Missed |   |   |   | 2.4072 | 0.2821 |   |
| 2023-07-20 | Fit 2022-24 | 222 | 162.146 | 55.1334 | 476.866 | 0.08 | No | No post | Correctly off |   |   |   | 2.2099 | 0.2819 |   |
| 2023-07-24 | Fit 2022-24 | 42 | 92.8504 | 31.6331 | 272.537 | 0.01 | No | No post | Correctly off |   |   |   | 1.9678 | 0.2813 |   |
| 2023-07-27 | Fit 2022-24 | 346 | 163.523 | 55.0951 | 485.338 | 0.08 | No | No post | Correctly off |   |   |   | 2.2136 | 0.2842 |   |
| 2023-07-31 | Fit 2022-24 | 798 | 273 | 92.7005 | 803.975 | 0.27 | Yes | No post | Missed |   |   |   | 2.4362 | 0.2822 |   |
| 2023-08-03 | Fit 2022-24 | 62 | 114.906 | 39.1021 | 337.662 | 0.03 | No | No post | Correctly off |   |   |   | 2.0603 | 0.2816 |   |
| 2023-08-07 | Fit 2022-24 | 133 | 158.559 | 54.1898 | 463.944 | 0.07 | No | No post | Correctly off |   |   |   | 2.2002 | 0.2805 |   |
| 2023-08-10 | Fit 2022-24 | 441 | 673.312 | 227.313 | 1994.39 | 0.78 | Yes | Post | Caught |   |   |   | 2.8282 | 0.2837 |   |

… (73 more rows in the original file)

**Sheet: How to update**

| How to update the model next winter |   |
|---|---|
| 1 | Save a copy of this workbook under the new season's name. Work in the copy. |
| 2 | On the Fit data tab, go to the first empty row (row 127) and add one row per primary sample from the season, in date order, leaving no blank rows. Fill the white columns A and C to M. Shaded columns fill themselves. |
| 3 | E. coli: the primary result only, not duplicates or blanks. If the lab marks a result &lt; or &gt;, type the number shown and put the mark in the Lab mark column. |
| 4 | Turbidity, temperature, specific conductance, dissolved oxygen and pH: the 8:00 row of the sonde file for the sample day. Skip the sample if turbidity is flagged F or M, or the hour is missing, and note it on the Left out tab. |
| 5 | Rain and flow: the morning log line for the sample day, plus the rain from the line before. T is accepted for trace. |
| 6 | On the Model tab, read the data check in row 7. It must say OK. The equation, fit, 90% range and Morning tab have already updated. |
| 7 | Before the refit goes into use, check how the old equation did on the new season: type each new sample morning into the old workbook and count caught, missed and unneeded postings against the current rule, as on the 2025 test tab. |
| 8 | Look at the cutoff table on the Model tab. If the cutoff in use no longer catches 80% of the samples over 410, set a new one in the yellow cell and get it approved by the Operations Manager. |
| 9 | The table has room to row 276. The 2025 test tab always uses rows 6 to 126, so add new samples below them and do not sort, insert or delete rows on the Fit data tab. |
| 10 | The Morning and Model tabs are protected without a password (Review, Unprotect Sheet). |

## Picacho\_Ecoli\_Model\_Report.docx

[Open the file](output/Picacho_Ecoli_Model_Report.docx) · Word document, 151 KB

For: Edward Andrews, Operations Manager, and the board water committee, Mesilla Valley River Parks District  
From: Rincon Mesa Environmental Laboratories, Las Cruces  
Date: May 2026

**The model beat the current posting rule in 2025, and we recommend using it this season.** On the 29 days sampled in 2025, it would have posted on 7 of the 8 days over 410 MPN/100 mL. The current rule posted on 3 of the 8. The model would have put the sign up on 1 day that did not need it, against 5 for the current rule.

The model estimates E. coli each morning from the 8:00 turbidity and the last two days of rain. It has been refitted on all four seasons and is in the Excel workbook the river aides will use. Two actions are needed before water arrives on May 29:

- **Revise procedure RP-12.** It now says the sign follows the latest lab result. Revision 4 should say the morning estimate decides, and keep the lab-result rule for days with no estimate.

- **Accept the 33% posting cutoff.** The sign goes up when the chance of being over 410 is 33% or more. The trade-off is set out under "Posting cutoff".

#### Data used and left out

The laboratory reported 123 primary E. coli samples from the landing for 2022 through 2025. Each was matched to the sonde reading at 8:00 and the 7:00 morning log line for the same day. Samples were collected between 8:10 and 9:34, so every input was in hand before the sample was taken. We used 121 samples.

Table 1. Samples by season

| **Season** | **Primary samples** | **Used** | **Over 410 (used)** | **Role**         |
|------------|---------------------|----------|---------------------|------------------|
| 2022       | 23                  | 23       | 10                  | Build            |
| 2023       | 41                  | 40       | 5                   | Build            |
| 2024       | 30                  | 29       | 5                   | Build            |
| 2025       | 29                  | 29       | 8                   | Test, then refit |
| **All**    | **123**             | **121**  | **28**              |                  |

- **July 17, 2023 is left out.** The sonde was fouled from July 14 to 19, so there is no usable turbidity. The lab result was 1,702.

- **August 12, 2024 is left out.** The logger battery was dead and there is no sonde record. The lab result was 172.

- **Field duplicates (16) and field blanks (14) are left out.** RP-12 says the primary sample decides. All blanks were clean. Duplicates differed from their primaries by a median of 25%, which is part of the scatter no model can remove.

- **Three 2022 results are reported only as above 2,419.6,** the top of the counting range. We used 2,419.6 for them. A fit that treats them as "at least 2,419.6" changed no posting decision.

- **Storm follow-ups (9 in 2022) are kept.** They supply 6 of that season's 10 high results. Trace rain is counted as 0.005 inch.

#### Variables tried

E. coli and turbidity were put on a log scale because both span a wide range. The choice was made on the 92 samples from 2022 through 2024. Table 2 shows how each reading relates to E. coli alone, and whether it helps once turbidity is in the equation. A p-value under 0.05 suggests a real contribution.

Table 2. Readings tried, 2022 through 2024 (92 samples)

| **Reading**                        | **Correlation, log E. coli** | **p-value when added to turbidity** | **Adjusted R² with turbidity** | **Decision**                |
|------------------------------------|------------------------------|-------------------------------------|--------------------------------|-----------------------------|
| Turbidity, 8:00 (log)              | 0.80                         |                                     | 0.636 (alone)                  | Used                        |
| Rain, last 48 h (square root)      | 0.75                         | 0.004                               | 0.665                          | Used                        |
| Dissolved oxygen                   | −0.48                        | 0.012                               | 0.657                          | Not used; see below         |
| Rain, last 24 h only (square root) | 0.62                         | 0.50                                | 0.634                          | Replaced by 48 h rain       |
| Water temperature                  | 0.01                         | 0.14                                | 0.641                          | Not used                    |
| pH                                 | −0.64                        | 0.34                                | 0.636                          | Not used; repeats turbidity |
| Specific conductance               | −0.35                        | 0.44                                | 0.634                          | Not used                    |
| Flow, 7:00 (log)                   | 0.06                         | 0.80                                | 0.632                          | Not used                    |
| Day of year                        | 0.23                         | 0.53                                | 0.633                          | Not used                    |

**Rain.** The 24-hour reading adds nothing beyond turbidity. Adding the previous day's rain does, because bacteria can stay high for a day after a storm. Aides take that figure from yesterday's line in the log.

**Flow.** Flow showed almost no link to E. coli, so it is not in the equation. The workbook asks for it only to warn when flow is outside the range we have sampled.

**Dissolved oxygen was a close call.** With it, the cutoff could have caught the same 16 of 20 high samples in 2022 through 2024 with 1 unneeded posting instead of 6. We left it out because the effect came almost entirely from 2023: the coefficient was −0.67 that year and between −0.11 and −0.14 in 2022 and 2024. The service log also records no dissolved oxygen calibration checks, so drift would go unseen. In the 2025 test that version caught 6 of 8, with 1 unneeded posting. If Theresa Pierce adds an oxygen check to each cleaning, it is worth trying again next winter.

#### Final equation and fit

**log₁₀(E. coli) = 0.8567 + 0.6823 × log₁₀(turbidity) + 0.4214 × √(48-hour rain)**

E. coli is in MPN/100 mL, turbidity in FNU, and rain in inches (today's 7:00 reading plus yesterday's). For example, turbidity of 226.6 with 0.35 inch today and none yesterday gives an estimate of 520, a 90% range of 180 to 1,500, and a 64% chance of being over 410. The sign goes up. The lab result that day, July 14, 2025, was 608.

Table 3. The two versions of the equation

|                                     | **Test version (2022–2024)** | **Workbook version (2022–2025)** |
|-------------------------------------|------------------------------|----------------------------------|
| Samples                             | 92                           | 121                              |
| Intercept (standard error)          | 0.8766 (0.2006)              | 0.8567 (0.1700)                  |
| log₁₀ turbidity (standard error)    | 0.6574 (0.1170)              | 0.6823 (0.0999)                  |
| √ 48-hour rain (standard error)     | 0.4537 (0.1527)              | 0.4214 (0.1384)                  |
| p-values, turbidity / rain          | \<0.0001 / 0.004             | \<0.0001 / 0.003                 |
| R² / adjusted R²                    | 0.672 / 0.665                | 0.679 / 0.673                    |
| Standard error of regression, log₁₀ | 0.279                        | 0.280                            |

The equation explains about two-thirds of the variation in E. coli. The 90% range is wide: it runs from about one-third of the estimate to three times the estimate. The estimate is good enough to decide on a sign. It does not replace a lab result. The residuals are evenly spread and close to normal, which supports the range and the chance figure.

#### Posting cutoff

The requirement was to catch at least 8 of every 10 samples over 410 in 2022 through 2024, with as few unneeded postings as possible. A 33% cutoff does that: it caught 16 of 20 (80%) with 6 unneeded postings. In practice the sign goes up when the estimate reaches about 310. The cutoff was set from 2022 through 2024 only and is unchanged in the refit.

Table 4. What other cutoffs would do (test version)

| **Cutoff**       | **2022–2024: caught of 20** | **2022–2024: unneeded of 72** | **2025 test: caught of 8** | **2025 test: unneeded of 21** |
|------------------|-----------------------------|-------------------------------|----------------------------|-------------------------------|
| 25%              | 17                          | 9                             | 7                          | 2                             |
| **33% (chosen)** | **16**                      | **6**                         | **7**                      | **1**                         |
| 40%              | 15                          | 5                             | 6                          | 1                             |
| 50%              | 14                          | 4                             | 5                          | 1                             |

The 80% is exact, with no margin. Two checks show how it could slip. Counting July 17, 2023, when there was no estimate, makes it 16 of 21 (76%), or 17 of 21 if the sign followed the lab-result rule that day. When we predicted each of the three seasons from the other two, the cutoff caught 15 of 20, with 8 unneeded postings. If the committee prefers more protection, 25% is the next sensible step.

#### How it performed in 2025

Table 5. Model and current rule on the same days

| **29 sample days in 2025**         | **Model** | **Current rule** |
|------------------------------------|-----------|------------------|
| Over 410 and posted (caught)       | 7 of 8    | 3 of 8           |
| Over 410 and not posted (missed)   | 1         | 5                |
| Not over 410 but posted (unneeded) | 1 of 21   | 5 of 21          |
| Right sign overall                 | 27 of 29  | 19 of 29         |

For the current rule, the sign each day follows the result of the sample before it, as RP-12 directs. The model was right on all eight days when the two disagreed. Across all 106 mornings of the season, each method would have had the sign up on 31, so the model gains from better timing and not from posting more often.

Figure 1. 2025 lab results, model estimates and sign decisions

(picture: Chart of 29 sample days in 2025 with lab results, model estimates and 90 percent ranges, above two strips showing whether the model and the current rule posted correctly each day.)

Lab results fell inside the 90% range on 25 of 29 days (86%). Results ran about 20% higher than the estimates on average; the refit takes in those days. The typical error was 0.286 log₁₀ units, close to the 0.279 seen in fitting.

One season is a small test. With only 8 high days, a catch rate of 7 in 8 is consistent with a true rate anywhere from about 47% to nearly 100%. The refitted version has not been tested on new data; 2026 will be its test. On the samples it was fitted to, it catches 23 of 28 with 8 unneeded postings.

#### When not to rely on it

**Use the lab-result rule in RP-12 instead when:**

- **Turbidity or either rain figure is missing, or the sonde is fouled.** Fouling pushes turbidity up and can leave the sign up for days. The workbook warns when turbidity is over 200 with no rain in 48 hours, which did not happen on any morning with good data in four seasons.

- **It is one of the first three mornings of water.** The earliest sample in any season was on the fourth day. Under RP-12 there is no advisory until a first result, so we suggest samples on May 29, 30 and 31.

- **There is a spill or sewage release.** The model only knows the pattern from storm runoff.

**Use the estimate with care when:**

- **Turbidity is about 90 to 115 FNU.** This is the model's blind spot. All five high samples that the workbook version misses fall here, and 5 of the 13 samples in this band were over 410.

- **Readings are outside the sampled range:** turbidity 23.5 to 1,598 FNU, 48-hour rain up to 1.13 inches, flow 332 to 1,480 cfs. The workbook shows a warning.

- **A storm arrives after 8:00.** The estimate covers the morning only and the sign will not react until the next day.

- **Rain falls on Alameda Wash but not on the landing.** The bucket will miss it, so turbidity is the only signal.

The model applies only to Picacho Landing. The monthly geometric mean should still come from lab results.

#### Points to settle in RP-12

- **The estimate should replace the lab-result rule, not be added to it.** Posting when either one says so would have caught the same 7 days in 2025, with 5 unneeded postings instead of 1.

- **A flow gauge outage need not stop the estimate.** RP-12 now sends staff to the lab-result rule when any instrument is down. The equation does not use flow.

- **Monday and Thursday sampling should continue.** It is the only way to check the model and to refit it next winter. The workbook has the steps.
