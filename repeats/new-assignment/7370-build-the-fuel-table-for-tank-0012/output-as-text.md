# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CAL-26-0417\_data\_package.xlsx

[Open the file](output/CAL-26-0417_data_package.xlsx) · Excel workbook, 155 KB

**Sheet: Summary**

| Data package: AFT-1 fuel quantity table, S/N 0012 |   |   |   |   |   |
|---|---|---|---|---|---|
| Calibration log CAL-26-0417. Reduced to ANP-0640 Rev C. |   |   |   |   |   |
| Tank |   | AFT-1 auxiliary fuel tank, P/N 41-28-301-3, S/N 0012 |   |   |   |
| Aircraft / work order |   | Shipset 12 / WO 88213 |   |   |   |
| Stand log |   | CAL-26-0417, Fuel Test Stand 2, runs 1 to 6, 2026-07-14 to 2026-07-16 |   |   |   |
| Probe |   | P/N FP-3000-1, S/N 2296, certificate MC-26-1183 (2026-06-24) |   |   |   |
| Flow meter |   | Coriolis S/N M-0447, factor 0.9978, calibration due 2026-11-30 |   |   |   |
| Tank data sheet |   | TDS 41-28-301-3 Rev B |   |   |   |
| Table file |   | FQT\_AFT1\_SN0012.csv |   |   |   |
| CHK value |   | 15161.7 |   |   |   |
| Acceptance (section 6), on the released table |   |   |   |   |   |
| Item | Check | Result | Limit | Pass / fail | Where |
| 6.1 | Table − measured, largest of all calibration points used, gal | 0.4271 | ± 0.60 | PASS | Residuals, Residual plots |
| 6.2 | RMS of 6.1, worst run, gal | 0.1493 | 0.30 | PASS | Residuals |
| 6.3 | Table − measured, largest of all check run points, gal | 0.6885 | ± 2.69 | PASS | Check run |
| 6.4 | Table at level, 30.00 in, against design volume, % | -0.4067 | ± 1.0 % | PASS | Table, Inputs |
| 6.5 | Section 4.2 and section 5 rules | 8 of 8 met | All met | PASS | Table |
|   | Level volume at 30.00 in: 538.8 gal. Design 541.0 gal. Calibration points used: 221. |   |   |   |   |
| Method |   |   |   |   |   |
| Least squares fit of each run, straight between 16 shared heights, rounded to 0.1 gal. Heights chosen by search for this tank: close together at the sloped floor, at the bottom and top of the heater duct and at the tank top. Details on the Method and Fit sheets. |   |   |   |   |   |
| Points left out of the table |   |   |   |   |   |
| Run / pt | Reason |   |   |   | Table − measured, gal |
| 2 / 17 | Marked VOID by the stand: probe connector loose. Repeated as 17R, which is used. |   |   |   | -83.5327 |
| 3 / 25 | Not marked VOID. Left out under 3.6 because the stand noted "Counts hunting +/-40, wrote down middle of swing". ±40 counts is ±0.14 in, or about ±2.0 gal, over three times the 6.1 limit, so the height is not known well enough to use. The points either side (24 and 26) are used and fit normally. … |   |   |   | -1.7219 |
| Corrections made to the log |   |   |   |   |   |
| Run 5, pts 24 to F: the totalizer was zeroed after pt 23 at shift change. The pt 23 reading, 1474.2 lb, is added to each later reading. Residuals average 0.00 gal up to pt 23 and +0.01 gal after it, so there is no step at the reset. |   |   |   |   |   |
| Run 4: 6.2 lb heel included in mass, with no meter factor (3.1). All other runs had zero heel. |   |   |   |   |   |
| For follow-up (does not affect the table) |   |   |   |   |   |
| The loose connector (Run 2) and the hunting counts (Run 3) were on the same probe on the same day. The probe connection should be checked before the ground fueling test. |   |   |   |   |   |
| Certificate MC-26-1183 pairs probe 2296 with conditioner S/N 5541. The stand log does not record the conditioner used. The stand should confirm it was S/N 5541. |   |   |   |   |   |
| Prepared by |   |   |   | Date |   |
| Approved by |   |   |   | Date |   |

**Sheet: Inputs**

| Inputs from the stand log, probe certificate and procedure |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Blue = entered from a source document. Black = calculated. |   |   |   |   |   |   |   |   |
| Meter factor |   | 0.9978 | Stand log, Header. Meter M-0447 |   |   |   |   |   |
| Density slope, per °F |   | 0.0005 | ANP-0640 3.2 |   |   |   |   |   |
| Reference temp, °F |   | 60 | ANP-0640 3.2 |   |   |   |   |   |
| Design volume, US gal |   | 541 | TDS 41-28-301-3 Rev B, level, probe at 30.00 in |   |   |   |   |   |
| Runs (stand log run sheets) |   |   |   |   |   |   |   |   |
| Run | Nominal pitch, deg | Incl. start, deg | Incl. end, deg | Max off nominal, deg | Within 0.05 (3.5) | D60, lb/gal | Heel, lb | Use |
| 1 | 0 | 0.01 | 0.02 | 0.02 | Yes | 6.742 | 0 | Calibration |
| 2 | -2 | -2.01 | -1.99 | 0.01 | Yes | 6.742 | 0 | Calibration |
| 3 | -4 | -4.02 | -4.01 | 0.02 | Yes | 6.742 | 0 | Calibration |
| 4 | 2 | 2 | 2.01 | 0.01 | Yes | 6.758 | 6.2 | Calibration |
| 5 | 5 | 4.98 | 4.99 | 0.02 | Yes | 6.758 | 0 | Calibration |
| 6 | 3.5 | 3.51 | 3.5 | 0.01 | Yes | 6.758 | 0 | Check run |
| Probe certificate MC-26-1183, probe S/N 2296 |   |   |   |   |   |   |   |   |
| Height, in | Counts |   |   |   |   |   |   |   |
| 0 | 1186 |   |   |   |   |   |   |   |
| 3 | 2049 |   |   |   |   |   |   |   |
| 6 | 2913 |   |   |   |   |   |   |   |
| 9 | 3778 |   |   |   |   |   |   |   |
| 12 | 4645 |   |   |   |   |   |   |   |
| 15 | 5511 |   |   |   |   |   |   |   |
| 18 | 6376 |   |   |   |   |   |   |   |
| 21 | 7238 |   |   |   |   |   |   |   |
| 24 | 8098 |   |   |   |   |   |   |   |
| 27 | 8954 |   |   |   |   |   |   |   |
| 30 | 9808 |   |   |   |   |   |   |   |

**Sheet: Reduced data**

| Reduced data: every logged point, all six runs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mass = heel + meter factor × running total (3.1). Density = D60 × \[1 − 0.00052 × (T − 60)\] (3.2). Volume = mass ÷ density (3.3). Height = linear between certificate points (3.4). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Running total = totalizer + offset. The offset is the Run 5 pt 23 reading (1474.2 lb), added to pts 24 to F because the totalizer was zeroed after pt 23. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Pitch, deg | Pt | Time | Totalizer, lb | Totalizer offset, lb | Running total, lb | Fluid temp, °F | Probe, counts | Mass, lb | Density, lb/gal | Cert. interval | Height, in | Volume, US gal | Status | Used (1/0) |
| 1 | 0 | E | 07:13 | 44.8 | 0 | 44.8 | 75.5 | 1186 | 44.7014 | 6.6877 | 1 | 0 | 6.6842 | Used | 1 |
| 1 | 0 | 1 | 07:17 | 80.7 | 0 | 80.7 | 75.7 | 1320 | 80.5225 | 6.687 | 1 | 0.4658 | 12.0417 | Used | 1 |
| 1 | 0 | 2 | 07:21 | 111.6 | 0 | 111.6 | 75.7 | 1412 | 111.355 | 6.687 | 1 | 0.7856 | 16.6525 | Used | 1 |
| 1 | 0 | 3 | 07:25 | 146.7 | 0 | 146.7 | 76 | 1509 | 146.377 | 6.6859 | 1 | 1.1228 | 21.8934 | Used | 1 |
| 1 | 0 | 4 | 07:28 | 178.3 | 0 | 178.3 | 76.2 | 1595 | 177.908 | 6.6852 | 1 | 1.4218 | 26.6122 | Used | 1 |
| 1 | 0 | 5 | 07:31 | 212.7 | 0 | 212.7 | 76.4 | 1687 | 212.232 | 6.6845 | 1 | 1.7416 | 31.7499 | Used | 1 |
| 1 | 0 | 6 | 07:35 | 243.9 | 0 | 243.9 | 76.5 | 1777 | 243.363 | 6.6842 | 1 | 2.0545 | 36.409 | Used | 1 |
| 1 | 0 | 7 | 07:39 | 281.6 | 0 | 281.6 | 76.7 | 1873 | 280.981 | 6.6835 | 1 | 2.3882 | 42.0412 | Used | 1 |
| 1 | 0 | 8 | 07:42 | 314.2 | 0 | 314.2 | 76.8 | 1956 | 313.509 | 6.6831 | 1 | 2.6767 | 46.9107 | Used | 1 |
| 1 | 0 | 9 | 07:45 | 344.6 | 0 | 344.6 | 76.8 | 2038 | 343.842 | 6.6831 | 1 | 2.9618 | 51.4494 | Used | 1 |
| 1 | 0 | 10 | 07:48 | 379.3 | 0 | 379.3 | 77.1 | 2128 | 378.466 | 6.6821 | 2 | 3.2743 | 56.6391 | Used | 1 |
| 1 | 0 | 11 | 07:52 | 412.6 | 0 | 412.6 | 77.1 | 2209 | 411.692 | 6.6821 | 2 | 3.5556 | 61.6117 | Used | 1 |
| 1 | 0 | 12 | 07:55 | 494.2 | 0 | 494.2 | 77.2 | 2421 | 493.113 | 6.6817 | 2 | 4.2917 | 73.8005 | Used | 1 |
| 1 | 0 | 13 | 07:58 | 576.1 | 0 | 576.1 | 77.2 | 2623 | 574.833 | 6.6817 | 2 | 4.9931 | 86.0309 | Used | 1 |
| 1 | 0 | 14 | 08:02 | 656.1 | 0 | 656.1 | 77.6 | 2819 | 654.657 | 6.6803 | 2 | 5.6736 | 97.9981 | Used | 1 |
| 1 | 0 | 15 | 08:06 | 733.6 | 0 | 733.6 | 77.6 | 3011 | 731.986 | 6.6803 | 3 | 6.3399 | 109.574 | Used | 1 |
| 1 | 0 | 16 | 08:10 | 813.6 | 0 | 813.6 | 77.7 | 3208 | 811.81 | 6.6799 | 3 | 7.0231 | 121.529 | Used | 1 |
| 1 | 0 | 17 | 08:14 | 895.9 | 0 | 895.9 | 77.8 | 3405 | 893.929 | 6.6796 | 3 | 7.7064 | 133.83 | Used | 1 |
| 1 | 0 | 18 | 08:17 | 976.9 | 0 | 976.9 | 78 | 3593 | 974.751 | 6.6789 | 3 | 8.3584 | 145.945 | Used | 1 |
| 1 | 0 | 19 | 08:20 | 1054.6 | 0 | 1054.6 | 77.9 | 3780 | 1052.28 | 6.6792 | 4 | 9.0069 | 157.545 | Used | 1 |
| 1 | 0 | 20 | 08:24 | 1136.8 | 0 | 1136.8 | 77.9 | 3971 | 1134.3 | 6.6792 | 4 | 9.6678 | 169.824 | Used | 1 |
| 1 | 0 | 21 | 08:28 | 1216.9 | 0 | 1216.9 | 78.2 | 4186 | 1214.22 | 6.6782 | 4 | 10.4118 | 181.819 | Used | 1 |
| 1 | 0 | 22 | 08:31 | 1295.4 | 0 | 1295.4 | 78.4 | 4429 | 1292.55 | 6.6775 | 4 | 11.2526 | 193.568 | Used | 1 |
| 1 | 0 | 23 | 08:35 | 1374.9 | 0 | 1374.9 | 78.5 | 4663 | 1371.88 | 6.6771 | 5 | 12.0624 | 205.458 | Used | 1 |
| 1 | 0 | 24 | 08:39 | 1457.3 | 0 | 1457.3 | 78.5 | 4910 | 1454.09 | 6.6771 | 5 | 12.918 | 217.772 | Used | 1 |
| 1 | 0 | 25 | 08:42 | 1537.1 | 0 | 1537.1 | 78.5 | 5147 | 1533.72 | 6.6771 | 5 | 13.739 | 229.697 | Used | 1 |
| 1 | 0 | 26 | 08:45 | 1615.8 | 0 | 1615.8 | 78.7 | 5381 | 1612.25 | 6.6764 | 5 | 14.5497 | 241.483 | Used | 1 |
| 1 | 0 | 27 | 08:49 | 1695 | 0 | 1695 | 78.9 | 5607 | 1691.27 | 6.6757 | 6 | 15.3329 | 253.346 | Used | 1 |
| 1 | 0 | 28 | 08:52 | 1777.9 | 0 | 1777.9 | 79 | 5828 | 1773.99 | 6.6754 | 6 | 16.0994 | 265.751 | Used | 1 |
| 1 | 0 | 29 | 08:55 | 1856.6 | 0 | 1856.6 | 79.1 | 5999 | 1852.52 | 6.675 | 6 | 16.6925 | 277.529 | Used | 1 |
| 1 | 0 | 30 | 08:58 | 1936.9 | 0 | 1936.9 | 79.3 | 6173 | 1932.64 | 6.6743 | 6 | 17.296 | 289.563 | Used | 1 |
| 1 | 0 | 31 | 09:02 | 2019.1 | 0 | 2019.1 | 79.4 | 6354 | 2014.66 | 6.674 | 6 | 17.9237 | 301.867 | Used | 1 |
| 1 | 0 | 32 | 09:06 | 2098.5 | 0 | 2098.5 | 79.4 | 6527 | 2093.88 | 6.674 | 7 | 18.5255 | 313.738 | Used | 1 |
| 1 | 0 | 33 | 09:10 | 2179 | 0 | 2179 | 79.6 | 6705 | 2174.21 | 6.6733 | 7 | 19.145 | 325.808 | Used | 1 |
| 1 | 0 | 34 | 09:14 | 2310.1 | 0 | 2310.1 | 79.8 | 6992 | 2305.02 | 6.6726 | 7 | 20.1439 | 345.446 | Used | 1 |
| 1 | 0 | 35 | 09:18 | 2445.2 | 0 | 2445.2 | 80 | 7289 | 2439.82 | 6.6719 | 8 | 21.1779 | 365.687 | Used | 1 |
| 1 | 0 | 36 | 09:21 | 2580.3 | 0 | 2580.3 | 79.7 | 7585 | 2574.62 | 6.6729 | 8 | 22.2105 | 385.831 | Used | 1 |
| 1 | 0 | 37 | 09:24 | 2713.4 | 0 | 2713.4 | 80 | 7874 | 2707.43 | 6.6719 | 8 | 23.2186 | 405.797 | Used | 1 |
| 1 | 0 | 38 | 09:27 | 2845 | 0 | 2845 | 80.1 | 8160 | 2838.74 | 6.6715 | 9 | 24.2173 | 425.501 | Used | 1 |
| 1 | 0 | 39 | 09:30 | 2980.7 | 0 | 2980.7 | 79.9 | 8459 | 2974.14 | 6.6722 | 9 | 25.2652 | 445.749 | Used | 1 |
| 1 | 0 | 40 | 09:33 | 3112 | 0 | 3112 | 80.4 | 8741 | 3105.15 | 6.6705 | 9 | 26.2535 | 465.507 | Used | 1 |
| 1 | 0 | 41 | 09:36 | 3249.3 | 0 | 3249.3 | 80.2 | 9046 | 3242.15 | 6.6712 | 10 | 27.3232 | 485.994 | Used | 1 |
| 1 | 0 | 42 | 09:40 | 3381.6 | 0 | 3381.6 | 80.5 | 9330 | 3374.16 | 6.6701 | 10 | 28.3208 | 505.861 | Used | 1 |
| 1 | 0 | 43 | 09:44 | 3515.3 | 0 | 3515.3 | 80.4 | 9617 | 3507.57 | 6.6705 | 10 | 29.329 | 525.834 | Used | 1 |
| 1 | 0 | F | 09:48 | 3601.5 | 0 | 3601.5 | 80.6 | 9808 | 3593.58 | 6.6698 | 10 | 30 | 538.785 | Used | 1 |
| 2 | -2 | E | 11:08 | 44.7 | 0 | 44.7 | 81.1 | 1186 | 44.6017 | 6.668 | 1 | 0 | 6.6889 | Used | 1 |
| 2 | -2 | 1 | 11:11 | 76.9 | 0 | 76.9 | 81.2 | 1278 | 76.7308 | 6.6677 | 1 | 0.3198 | 11.5079 | Used | 1 |
| 2 | -2 | 2 | 11:15 | 110 | 0 | 110 | 81.7 | 1368 | 109.758 | 6.6659 | 1 | 0.6327 | 16.4655 | Used | 1 |
| 2 | -2 | 3 | 11:19 | 146.9 | 0 | 146.9 | 81.5 | 1469 | 146.577 | 6.6666 | 1 | 0.9838 | 21.9867 | Used | 1 |
| 2 | -2 | 4 | 11:22 | 178.5 | 0 | 178.5 | 81.9 | 1555 | 178.107 | 6.6652 | 1 | 1.2827 | 26.7219 | Used | 1 |
| 2 | -2 | 5 | 11:25 | 213.3 | 0 | 213.3 | 81.8 | 1650 | 212.831 | 6.6656 | 1 | 1.613 | 31.9299 | Used | 1 |
| 2 | -2 | 6 | 11:28 | 245.2 | 0 | 245.2 | 82.1 | 1737 | 244.661 | 6.6645 | 1 | 1.9154 | 36.7109 | Used | 1 |
| 2 | -2 | 7 | 11:32 | 277.4 | 0 | 277.4 | 82 | 1822 | 276.79 | 6.6649 | 1 | 2.2109 | 41.5296 | Used | 1 |
| 2 | -2 | 8 | 11:35 | 309.9 | 0 | 309.9 | 82.3 | 1904 | 309.218 | 6.6638 | 1 | 2.4959 | 46.4025 | Used | 1 |
| 2 | -2 | 9 | 11:39 | 346 | 0 | 346 | 82.5 | 1999 | 345.239 | 6.6631 | 1 | 2.8262 | 51.8134 | Used | 1 |
| 2 | -2 | 10 | 11:43 | 377.3 | 0 | 377.3 | 82.4 | 2084 | 376.47 | 6.6635 | 2 | 3.1215 | 56.4976 | Used | 1 |

… (181 more rows and more columns in the original file)

**Sheet: Fit**

| Least squares fit of the table volumes |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each run is fitted on its own with straight segments between the shared heights, which is how the FQC reads the table. The basis is the interpolation weight of each height row at each point; left-out points get zero weight. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Fitted volumes = (BᵀB)⁻¹ BᵀV, solved live. The released table is this result rounded to 0.1 gal. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Fitted volume, US gal |   |   |   |   |   | Released minus fitted (rounding only) |   |   |   |   |   |   |   |   |
| Height | -4 | -2 | 0 | 2 | 5 |   | -4 | -2 | 0 | 2 | 5 |   |   |   |   |
| 0 | 10.2978 | 6.6657 | 6.6882 | 9.8141 | 14.9261 |   | 0.0022 | 0.0343 | 0.0118 | -0.0141 | -0.0261 |   |   |   |   |
| 0.5 | 16.838 | 14.3366 | 12.3713 | 14.1893 | 19.0018 |   | -0.038 | -0.0366 | 0.0287 | 0.0107 | -0.0018 |   |   |   |   |
| 1.2 | 27.9354 | 25.362 | 23.0857 | 22.0122 | 25.7737 |   | -0.0354 | 0.038 | 0.0143 | -0.0122 | 0.0263 |   |   |   |   |
| 2.2 | 43.985 | 41.382 | 38.8742 | 36.84 | 36.9494 |   | 0.015 | 0.018 | 0.0258 | -0.04 | -0.0494 |   |   |   |   |
| 3.4 | 63.8557 | 61.1843 | 58.7967 | 56.55 | 53.7684 |   | 0.0443 | 0.0157 | 0.0033 | 0.05 | 0.0316 |   |   |   |   |
| 5.2 | 94.2629 | 91.9828 | 89.4937 | 87.1168 | 83.856 |   | 0.0371 | 0.0172 | 0.0063 | -0.0168 | 0.044 |   |   |   |   |
| 7.7 | 139.383 | 136.187 | 133.67 | 131.354 | 127.797 |   | 0.0172 | 0.013 | 0.0303 | 0.0456 | 0.0028 |   |   |   |   |
| 9.1 | 163.538 | 162.326 | 159.376 | 156.94 | 152.363 |   | -0.0378 | -0.0258 | 0.0235 | -0.0399 | 0.0366 |   |   |   |   |
| 10.1 | 179.889 | 179.147 | 177.667 | 174.569 | 169.3 |   | 0.0111 | -0.0469 | 0.0328 | 0.0307 | 0.0001 |   |   |   |   |
| 10.9 | 192.448 | 190.659 | 188.469 | 186.751 | 182.213 |   | -0.0485 | 0.041 | 0.0309 | 0.0485 | -0.0127 |   |   |   |   |
| 14.5 | 245.547 | 242.785 | 240.792 | 238.526 | 236.405 |   | -0.0469 | 0.0155 | 0.0085 | -0.0256 | -0.0047 |   |   |   |   |
| 15.8 | 267.842 | 264.042 | 260.127 | 258.972 | 257.686 |   | -0.0418 | -0.0419 | -0.0267 | 0.0284 | 0.0139 |   |   |   |   |
| 16.5 | 280.164 | 276.503 | 273.701 | 271.419 | 269.788 |   | 0.0363 | -0.0026 | -0.001 | -0.0194 | 0.0119 |   |   |   |   |
| 18.1 | 310.591 | 307.999 | 305.348 | 302.425 | 298.516 |   | 0.0091 | 0.0009 | -0.0483 | -0.0255 | -0.016 |   |   |   |   |
| 29 | 524.679 | 521.869 | 519.168 | 516.548 | 512.256 |   | 0.0212 | 0.031 | 0.0322 | -0.0479 | 0.0444 |   |   |   |   |
| 30 | 540.199 | 541.495 | 538.848 | 536.098 | 528.927 |   | 0.0012 | 0.005 | -0.0477 | 0.0018 | -0.0269 |   |   |   |   |
|   |   |   |   |   |   |   | 0.05 | largest difference; must not exceed 0.050 |   |   |   |   |   |   |   |
|   |   |   |   |   | Basis: interpolation weight of each height row |   |   |   |   |   |   |   |   |   |   |
| Run | Pt | Used | Height, in | Volume | 0 | 0.5 | 1.2 | 2.2 | 3.4 | 5.2 | 7.7 | 9.1 | 10.1 | 10.9 | 14.5 |
| 1 | E | 1 | 0 | 6.6842 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 1 | 1 | 0.4658 | 12.0417 | 0.0684 | 0.9316 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 2 | 1 | 0.7856 | 16.6525 | 0 | 0.592 | 0.408 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 3 | 1 | 1.1228 | 21.8934 | 0 | 0.1102 | 0.8898 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 4 | 1 | 1.4218 | 26.6122 | 0 | 0 | 0.7782 | 0.2218 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 5 | 1 | 1.7416 | 31.7499 | 0 | 0 | 0.4584 | 0.5416 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 6 | 1 | 2.0545 | 36.409 | 0 | 0 | 0.1455 | 0.8545 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 7 | 1 | 2.3882 | 42.0412 | 0 | 0 | 0 | 0.8432 | 0.1568 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 8 | 1 | 2.6767 | 46.9107 | 0 | 0 | 0 | 0.6027 | 0.3973 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 9 | 1 | 2.9618 | 51.4494 | 0 | 0 | 0 | 0.3652 | 0.6348 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 10 | 1 | 3.2743 | 56.6391 | 0 | 0 | 0 | 0.1047 | 0.8953 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 11 | 1 | 3.5556 | 61.6117 | 0 | 0 | 0 | 0 | 0.9136 | 0.0864 | 0 | 0 | 0 | 0 | 0 |
| 1 | 12 | 1 | 4.2917 | 73.8005 | 0 | 0 | 0 | 0 | 0.5046 | 0.4954 | 0 | 0 | 0 | 0 | 0 |
| 1 | 13 | 1 | 4.9931 | 86.0309 | 0 | 0 | 0 | 0 | 0.115 | 0.885 | 0 | 0 | 0 | 0 | 0 |
| 1 | 14 | 1 | 5.6736 | 97.9981 | 0 | 0 | 0 | 0 | 0 | 0.8106 | 0.1894 | 0 | 0 | 0 | 0 |
| 1 | 15 | 1 | 6.3399 | 109.574 | 0 | 0 | 0 | 0 | 0 | 0.544 | 0.456 | 0 | 0 | 0 | 0 |
| 1 | 16 | 1 | 7.0231 | 121.529 | 0 | 0 | 0 | 0 | 0 | 0.2708 | 0.7292 | 0 | 0 | 0 | 0 |
| 1 | 17 | 1 | 7.7064 | 133.83 | 0 | 0 | 0 | 0 | 0 | 0 | 0.9955 | 0.0045 | 0 | 0 | 0 |
| 1 | 18 | 1 | 8.3584 | 145.945 | 0 | 0 | 0 | 0 | 0 | 0 | 0.5297 | 0.4703 | 0 | 0 | 0 |
| 1 | 19 | 1 | 9.0069 | 157.545 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0665 | 0.9335 | 0 | 0 | 0 |
| 1 | 20 | 1 | 9.6678 | 169.824 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.4322 | 0.5678 | 0 | 0 |
| 1 | 21 | 1 | 10.4118 | 181.819 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.6103 | 0.3897 | 0 |
| 1 | 22 | 1 | 11.2526 | 193.568 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.9021 | 0.0979 |
| 1 | 23 | 1 | 12.0624 | 205.458 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.6771 | 0.3229 |
| 1 | 24 | 1 | 12.918 | 217.772 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.4394 | 0.5606 |
| 1 | 25 | 1 | 13.739 | 229.697 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.2114 | 0.7886 |
| 1 | 26 | 1 | 14.5497 | 241.483 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.9618 |
| 1 | 27 | 1 | 15.3329 | 253.346 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.3593 |
| 1 | 28 | 1 | 16.0994 | 265.751 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 29 | 1 | 16.6925 | 277.529 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 30 | 1 | 17.296 | 289.563 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 31 | 1 | 17.9237 | 301.867 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 32 | 1 | 18.5255 | 313.738 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 33 | 1 | 19.145 | 325.808 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 34 | 1 | 20.1439 | 345.446 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 35 | 1 | 21.1779 | 365.687 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

… (187 more rows and more columns in the original file)

**Sheet: Table**

| Table as released: FQT\_AFT1\_SN0012.csv |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Volume in US gal against probe height (in) and pitch (deg). Values below are the released, rounded values, entered as fixed numbers. |   |   |   |   |   |   |   |
| Height ↓ Pitch → | -4 | -2 | 0 | 2 | 5 | Spacing, in | Table file text, built from this sheet |
| 0 | 10.3 | 6.7 | 6.7 | 9.8 | 14.9 |   | FQT,AFT-1,41-28-301-3,0012,CAL-26-0417 |
| 0.5 | 16.8 | 14.3 | 12.4 | 14.2 | 19 | 0.5 | UNITS,IN,USGAL |
| 1.2 | 27.9 | 25.4 | 23.1 | 22 | 25.8 | 0.7 | PITCH,-4.0,-2.0,0.0,2.0,5.0 |
| 2.2 | 44 | 41.4 | 38.9 | 36.8 | 36.9 | 1 | ROWS,16 |
| 3.4 | 63.9 | 61.2 | 58.8 | 56.6 | 53.8 | 1.2 | 0.00,10.3,6.7,6.7,9.8,14.9 |
| 5.2 | 94.3 | 92 | 89.5 | 87.1 | 83.9 | 1.8 | 0.50,16.8,14.3,12.4,14.2,19.0 |
| 7.7 | 139.4 | 136.2 | 133.7 | 131.4 | 127.8 | 2.5 | 1.20,27.9,25.4,23.1,22.0,25.8 |
| 9.1 | 163.5 | 162.3 | 159.4 | 156.9 | 152.4 | 1.4 | 2.20,44.0,41.4,38.9,36.8,36.9 |
| 10.1 | 179.9 | 179.1 | 177.7 | 174.6 | 169.3 | 1 | 3.40,63.9,61.2,58.8,56.6,53.8 |
| 10.9 | 192.4 | 190.7 | 188.5 | 186.8 | 182.2 | 0.8 | 5.20,94.3,92.0,89.5,87.1,83.9 |
| 14.5 | 245.5 | 242.8 | 240.8 | 238.5 | 236.4 | 3.6 | 7.70,139.4,136.2,133.7,131.4,127.8 |
| 15.8 | 267.8 | 264 | 260.1 | 259 | 257.7 | 1.3 | 9.10,163.5,162.3,159.4,156.9,152.4 |
| 16.5 | 280.2 | 276.5 | 273.7 | 271.4 | 269.8 | 0.7 | 10.10,179.9,179.1,177.7,174.6,169.3 |
| 18.1 | 310.6 | 308 | 305.3 | 302.4 | 298.5 | 1.6 | 10.90,192.4,190.7,188.5,186.8,182.2 |
| 29 | 524.7 | 521.9 | 519.2 | 516.5 | 512.3 | 10.9 | 14.50,245.5,242.8,240.8,238.5,236.4 |
| 30 | 540.2 | 541.5 | 538.8 | 536.1 | 528.9 | 1 | 15.80,267.8,264.0,260.1,259.0,257.7 |
| CHK | 15161.7 |   |   |   |   |   | 16.50,280.2,276.5,273.7,271.4,269.8 |
|   |   |   |   |   |   |   | 18.10,310.6,308.0,305.3,302.4,298.5 |
| Section 4.2 and section 5 rules (check 6.5) |   |   |   |   |   |   | 29.00,524.7,521.9,519.2,516.5,512.3 |
| First height is 0.00 in |   |   |   |   | Met |   | 30.00,540.2,541.5,538.8,536.1,528.9 |
| Last height is 30.00 in |   |   |   |   | Met |   | CHK,15161.7 |
| Rows at least 0.50 in apart |   |   |   |   | Met |   |   |
| Not more than 16 rows |   |   |   |   | Met |   |   |
| Volume increases with height in every column |   |   |   |   | Met |   |   |
| Pitch columns are the calibration attitudes, most negative first |   |   |   |   | Met |   |   |
| Pitch columns ascending |   |   |   |   | Met |   |   |
| Heights to 0.01 in, volumes to 0.1 gal |   |   |   |   | Met |   |   |

**Sheet: Residuals**

| Residuals: released table minus measured volume, calibration runs |   |   |   |   |   |   |   |   |   | 0 | 0.6 | -0.6 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Table volume is interpolated from the rounded values on the Table sheet, as the FQC does it. |   |   |   |   |   |   |   |   |   | 30 | 0.6 | -0.6 |
| Points left out are shown in their own column and are not in the statistics. |   |   |   |   |   |   |   |   |   | limit lines for the plots |   |   |
| Run | Pitch, deg | Points used | Largest +, gal | Largest −, gal | Largest, either sign | Limit 6.1 | RMS, gal | Limit 6.2 | Result |   |   |   |
| 1 | 0 | 45 | 0.3009 | -0.2035 | 0.3009 | 0.6 | 0.1174 | 0.3 | PASS |   |   |   |
| 2 | -2 | 45 | 0.2902 | -0.2189 | 0.2902 | 0.6 | 0.1138 | 0.3 | PASS |   |   |   |
| 3 | -4 | 43 | 0.4271 | -0.3466 | 0.4271 | 0.6 | 0.1493 | 0.3 | PASS |   |   |   |
| 4 | 2 | 45 | 0.2852 | -0.3432 | 0.3432 | 0.6 | 0.122 | 0.3 | PASS |   |   |   |
| 5 | 5 | 43 | 0.2383 | -0.2776 | 0.2776 | 0.6 | 0.1332 | 0.3 | PASS |   |   |   |
| Run | Pitch, deg | Pt | Height, in | Measured, US gal | Table row | Table, US gal | Table − measured, gal | Left out: table − measured | Within ±0.60 |   |   |   |
| 1 | 0 | E | 0 | 6.6842 | 1 | 6.7 | 0.0158 |   | Yes |   |   |   |
| 1 | 0 | 1 | 0.4658 | 12.0417 | 1 | 12.0103 | -0.0314 |   | Yes |   |   |   |
| 1 | 0 | 2 | 0.7856 | 16.6525 | 2 | 16.7661 | 0.1136 |   | Yes |   |   |   |
| 1 | 0 | 3 | 1.1228 | 21.8934 | 2 | 21.9204 | 0.027 |   | Yes |   |   |   |
| 1 | 0 | 4 | 1.4218 | 26.6122 | 3 | 26.6042 | -0.008 |   | Yes |   |   |   |
| 1 | 0 | 5 | 1.7416 | 31.7499 | 3 | 31.6573 | -0.0926 |   | Yes |   |   |   |
| 1 | 0 | 6 | 2.0545 | 36.409 | 3 | 36.6005 | 0.1915 |   | Yes |   |   |   |
| 1 | 0 | 7 | 2.3882 | 42.0412 | 4 | 42.0207 | -0.0206 |   | Yes |   |   |   |
| 1 | 0 | 8 | 2.6767 | 46.9107 | 4 | 46.8054 | -0.1052 |   | Yes |   |   |   |
| 1 | 0 | 9 | 2.9618 | 51.4494 | 4 | 51.5325 | 0.0831 |   | Yes |   |   |   |
| 1 | 0 | 10 | 3.2743 | 56.6391 | 4 | 56.7156 | 0.0764 |   | Yes |   |   |   |
| 1 | 0 | 11 | 3.5556 | 61.6117 | 5 | 61.4531 | -0.1586 |   | Yes |   |   |   |
| 1 | 0 | 12 | 4.2917 | 73.8005 | 5 | 74.0079 | 0.2074 |   | Yes |   |   |   |
| 1 | 0 | 13 | 4.9931 | 86.0309 | 5 | 85.9704 | -0.0604 |   | Yes |   |   |   |
| 1 | 0 | 14 | 5.6736 | 97.9981 | 6 | 97.8734 | -0.1247 |   | Yes |   |   |   |
| 1 | 0 | 15 | 6.3399 | 109.574 | 6 | 109.653 | 0.0793 |   | Yes |   |   |   |
| 1 | 0 | 16 | 7.0231 | 121.529 | 6 | 121.733 | 0.2034 |   | Yes |   |   |   |
| 1 | 0 | 17 | 7.7064 | 133.83 | 7 | 133.817 | -0.0131 |   | Yes |   |   |   |
| 1 | 0 | 18 | 8.3584 | 145.945 | 7 | 145.786 | -0.1589 |   | Yes |   |   |   |
| 1 | 0 | 19 | 9.0069 | 157.545 | 7 | 157.691 | 0.1466 |   | Yes |   |   |   |
| 1 | 0 | 20 | 9.6678 | 169.824 | 8 | 169.791 | -0.0333 |   | Yes |   |   |   |
| 1 | 0 | 21 | 10.4118 | 181.819 | 9 | 181.909 | 0.0898 |   | Yes |   |   |   |
| 1 | 0 | 22 | 11.2526 | 193.568 | 10 | 193.622 | 0.0542 |   | Yes |   |   |   |
| 1 | 0 | 23 | 12.0624 | 205.458 | 10 | 205.386 | -0.072 |   | Yes |   |   |   |
| 1 | 0 | 24 | 12.918 | 217.772 | 10 | 217.817 | 0.0453 |   | Yes |   |   |   |
| 1 | 0 | 25 | 13.739 | 229.697 | 10 | 229.745 | 0.048 |   | Yes |   |   |   |
| 1 | 0 | 26 | 14.5497 | 241.483 | 11 | 241.537 | 0.0544 |   | Yes |   |   |   |
| 1 | 0 | 27 | 15.3329 | 253.346 | 11 | 253.166 | -0.1798 |   | Yes |   |   |   |
| 1 | 0 | 28 | 16.0994 | 265.751 | 12 | 265.917 | 0.1667 |   | Yes |   |   |   |
| 1 | 0 | 29 | 16.6925 | 277.529 | 13 | 277.502 | -0.0272 |   | Yes |   |   |   |
| 1 | 0 | 30 | 17.296 | 289.563 | 13 | 289.42 | -0.1426 |   | Yes |   |   |   |
| 1 | 0 | 31 | 17.9237 | 301.867 | 13 | 301.818 | -0.0492 |   | Yes |   |   |   |
| 1 | 0 | 32 | 18.5255 | 313.738 | 14 | 313.65 | -0.0876 |   | Yes |   |   |   |
| 1 | 0 | 33 | 19.145 | 325.808 | 14 | 325.807 | -0.0003 |   | Yes |   |   |   |
| 1 | 0 | 34 | 20.1439 | 345.446 | 14 | 345.408 | -0.0378 |   | Yes |   |   |   |
| 1 | 0 | 35 | 21.1779 | 365.687 | 14 | 365.7 | 0.0135 |   | Yes |   |   |   |
| 1 | 0 | 36 | 22.2105 | 385.831 | 14 | 385.963 | 0.1324 |   | Yes |   |   |   |
| 1 | 0 | 37 | 23.2186 | 405.797 | 14 | 405.747 | -0.0503 |   | Yes |   |   |   |
| 1 | 0 | 38 | 24.2173 | 425.501 | 14 | 425.345 | -0.1558 |   | Yes |   |   |   |
| 1 | 0 | 39 | 25.2652 | 445.749 | 14 | 445.909 | 0.1594 |   | Yes |   |   |   |
| 1 | 0 | 40 | 26.2535 | 465.507 | 14 | 465.303 | -0.2035 |   | Yes |   |   |   |
| 1 | 0 | 41 | 27.3232 | 485.994 | 14 | 486.294 | 0.3009 |   | Yes |   |   |   |
| 1 | 0 | 42 | 28.3208 | 505.861 | 14 | 505.872 | 0.0111 |   | Yes |   |   |   |
| 1 | 0 | 43 | 29.329 | 525.834 | 15 | 525.649 | -0.1849 |   | Yes |   |   |   |
| 1 | 0 | F | 30 | 538.785 | 15 | 538.8 | 0.0151 |   | Yes |   |   |   |
| 2 | -2 | E | 0 | 6.6889 | 1 | 6.7 | 0.0111 |   | Yes |   |   |   |
| 2 | -2 | 1 | 0.3198 | 11.5079 | 1 | 11.5612 | 0.0533 |   | Yes |   |   |   |
| 2 | -2 | 2 | 0.6327 | 16.4655 | 2 | 16.4039 | -0.0617 |   | Yes |   |   |   |
| 2 | -2 | 3 | 0.9838 | 21.9867 | 2 | 21.9713 | -0.0153 |   | Yes |   |   |   |
| 2 | -2 | 4 | 1.2827 | 26.7219 | 3 | 26.7238 | 0.0019 |   | Yes |   |   |   |

… (173 more rows in the original file)

**Sheet: Residual plots**

- Residuals against probe height, calibration runs
- Table minus measured, US gal. Dashed lines are the ± 0.60 gal limit (6.1). Run 2 pt 17 (VOID, −83.5 gal) is left out and is off the scale.

(5 charts on this sheet)

**Sheet: Check run**

| Check run: released table minus measured volume, Run 6 |   |   |   |   |   |   |   |   | 0 | 2.694 | -2.694 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Not used to build the table. Interpolated in height in the two columns either side, then in pitch (section 2). |   |   |   |   |   |   |   |   | 30 | 2.694 | -2.694 |
|   |   |   |   |   |   |   |   |   | limit lines for the plot |   |   |
| Sensed pitch, deg |   |   |   | 3.5 |   |   |   |   |   |   |   |
| Lower pitch column, deg |   |   |   | 2 |   |   |   |   |   |   |   |
| Upper pitch column, deg |   |   |   | 5 |   |   |   |   |   |   |   |
| Weight on upper column |   |   |   | 0.5 |   |   |   |   |   |   |   |
| Limit 6.3 (0.5 % of level full), gal |   |   |   | 2.694 |   |   |   |   |   |   |   |
| Largest, either sign, gal |   |   |   | 0.6885 |   |   |   |   |   |   |   |
| Pt | Height, in | Measured, US gal | Table row | Lower column, US gal | Upper column, US gal | Table, US gal | Table − measured, gal | Within limit |   |   |   |
| E | 0 | 12.3206 | 1 | 9.8 | 14.9 | 12.35 | 0.0294 | Yes |   |   |   |
| 1 | 0.5805 | 17.344 | 2 | 15.0974 | 19.7823 | 17.4398 | 0.0959 | Yes |   |   |   |
| 2 | 2.4229 | 39.8327 | 4 | 40.4786 | 40.0398 | 40.2592 | 0.4264 | Yes |   |   |   |
| 3 | 4 | 64.8632 | 5 | 66.7667 | 63.8333 | 65.3 | 0.4368 | Yes |   |   |   |
| 4 | 5.9028 | 97.7326 | 6 | 99.5532 | 96.2408 | 97.897 | 0.1644 | Yes |   |   |   |
| 5 | 8.3931 | 142.112 | 7 | 144.024 | 139.978 | 142.001 | -0.111 | Yes |   |   |   |
| 6 | 10.2318 | 173.648 | 9 | 176.611 | 171.426 | 174.018 | 0.3706 | Yes |   |   |   |
| 7 | 12.0381 | 201.551 | 10 | 203.144 | 199.335 | 201.24 | -0.3117 | Yes |   |   |   |
| 8 | 14.5185 | 237.604 | 11 | 238.791 | 236.703 | 237.747 | 0.1432 | Yes |   |   |   |
| 9 | 17.4 | 287.087 | 13 | 288.837 | 285.944 | 287.391 | 0.3033 | Yes |   |   |   |
| 10 | 20.203 | 341.54 | 14 | 343.708 | 339.75 | 341.729 | 0.1891 | Yes |   |   |   |
| 11 | 23.4767 | 406.077 | 14 | 408.011 | 403.963 | 405.987 | -0.0896 | Yes |   |   |   |
| 12 | 27.123 | 477.422 | 14 | 479.631 | 475.482 | 477.557 | 0.1349 | Yes |   |   |   |
| F | 30 | 533.188 | 15 | 536.1 | 528.9 | 532.5 | -0.6885 | Yes |   |   |   |

(1 chart on this sheet)

**Sheet: Method**

| Fitting method and choice of heights (ANP-0640 4.3) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Fitting method |   |   |   |   |   |   |
| Each pitch column is fitted separately to the used points of its own run by unweighted least squares. The fitted curve is straight between the shared heights, so it is the same curve the FQC will compute. The fitted volumes are rounded to 0.1 gal. The Fit sheet solves this live. Run 6 was not used … |   |   |   |   |   |   |
| Choice of heights |   |   |   |   |   |   |
| All 16 rows the FQC allows are used. The 14 inner heights came from a computer search on a 0.1 in grid with at least 0.50 in between rows (60 random starts). The search minimized the sum of: mean squared residual to the measured points; mean squared difference, on a 0.1 in grid, from the volume … |   |   |   |   |   |   |
| Where the rows are and why |   |   |   |   |   |   |
| Heights, in | Reason |   |   |   |   |   |
| 0.00 to 5.20 | Sloped floor. The wetted length grows with height and differs with pitch, so the curve bends most near the bottom. |   |   |   |   |   |
| 7.70, 9.10, 10.10, 10.90 | Fuel reaches the bottom of the heater duct at 10.0 in on the probe when level (11.4 − 1.4). At +5° this spreads from 6.8 in to 12.5 in. |   |   |   |   |   |
| 14.50, 15.80, 16.50, 18.10 | Fuel clears the top of the duct at 15.8 in when level (17.2 − 1.4). At +5° this spreads from 12.6 in to 18.3 in. |   |   |   |   |   |
| 29.00 | Fuel meets the tank top at the high end from 28.0 in at +5° and 29.2 in at −4°. Between 18.10 and 29.00 the curve is nearly straight. |   |   |   |   |   |
| S/N 0011 heights tried on this tank, refitted to the S/N 0012 data |   |   |   |   |   |   |
|   | -4.0° | -2.0° | 0.0° | +2.0° | +5.0° | Limit |
| Largest residual, gal | 0.9046 | 1.4261 | 1.877 | 1.4469 | 0.8876 | 0.6 |
| RMS residual, gal | 0.3136 | 0.465 | 0.5507 | 0.4407 | 0.277 | 0.3 |
| They fail check 6.1 at every attitude. There is no row between 13.50 and 17.00 in, where the duct top is. |   |   |   |   |   |   |
| Independent check against the tank data sheet dimensions (not an ANP-0640 check) |   |   |   |   |   |   |
|   | -4.0° | -2.0° | 0.0° | +2.0° | +5.0° |   |
| Measured − calculated, mean, gal | 0.0305 | 0.0129 | 0.0003 | 0.0337 | 0.0402 |   |
| Measured − calculated, RMS, gal | 0.1536 | 0.1223 | 0.1408 | 0.1433 | 0.1403 |   |
| Table − calculated, largest, gal | 0.4404 | 0.4115 | 0.3171 | 0.3832 | 0.3698 |   |
| The volume was integrated from the data sheet dimensions (cross section, floor slope, duct, 1.9 % structure) at each pitch. It agrees with the stand data to the scatter of the readings in all five runs, so the heel, totalizer reset, pitch sign and probe conversion are consistent with the tank … |   |   |   |   |   |   |
| Between the pitch columns |   |   |   |   |   |   |
| At pitches between the columns the table was also compared with the calculated volume, every 0.25° and 0.25 in. The largest difference is +1.0 gal, at probe height 0.00 in and -1.00° pitch: the table reads about 1.0 gal high there, with about 6 gal in the tank. This comes from the 2° spacing of the … |   |   |   |   |   |   |
| The comparison figures on this sheet were calculated outside the workbook and are entered as values. |   |   |   |   |   |   |

## FQT\_AFT1\_SN0012.csv

[Open the file](output/FQT_AFT1_SN0012.csv) · CSV table, 1 KB

| FQT | AFT-1 | 41-28-301-3 | 0012 | CAL-26-0417 |   |
|---|---|---|---|---|---|
| UNITS | IN | USGAL |   |   |   |
| PITCH | -4.0 | -2.0 | 0.0 | 2.0 | 5.0 |
| ROWS | 16 |   |   |   |   |
| 0.00 | 10.3 | 6.7 | 6.7 | 9.8 | 14.9 |
| 0.50 | 16.8 | 14.3 | 12.4 | 14.2 | 19.0 |
| 1.20 | 27.9 | 25.4 | 23.1 | 22.0 | 25.8 |
| 2.20 | 44.0 | 41.4 | 38.9 | 36.8 | 36.9 |
| 3.40 | 63.9 | 61.2 | 58.8 | 56.6 | 53.8 |
| 5.20 | 94.3 | 92.0 | 89.5 | 87.1 | 83.9 |
| 7.70 | 139.4 | 136.2 | 133.7 | 131.4 | 127.8 |
| 9.10 | 163.5 | 162.3 | 159.4 | 156.9 | 152.4 |
| 10.10 | 179.9 | 179.1 | 177.7 | 174.6 | 169.3 |
| 10.90 | 192.4 | 190.7 | 188.5 | 186.8 | 182.2 |
| 14.50 | 245.5 | 242.8 | 240.8 | 238.5 | 236.4 |
| 15.80 | 267.8 | 264.0 | 260.1 | 259.0 | 257.7 |
| 16.50 | 280.2 | 276.5 | 273.7 | 271.4 | 269.8 |
| 18.10 | 310.6 | 308.0 | 305.3 | 302.4 | 298.5 |
| 29.00 | 524.7 | 521.9 | 519.2 | 516.5 | 512.3 |
| 30.00 | 540.2 | 541.5 | 538.8 | 536.1 | 528.9 |
| CHK | 15161.7 |   |   |   |   |
