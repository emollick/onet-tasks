# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## KB-R-26-002\_Rev0\_Calculations.xlsx

[Open the file](output/KB-R-26-002_Rev0_Calculations.xlsx) · Excel workbook, 65 KB

**Sheet: Read\_Me**

| KB-R-26-002, Rev. 0  -  Calculation workbook |   |
|---|---|
| Carver Neck Unit 1 spent fuel pool coupons CN-06, CN-09 and archive CN-12. KBNT job KB-25-031. Spec CN-TS-SFP-044, Rev. 2. |   |
| Purpose | Raw readings to reported values for KB-R-26-002, with live formulas. Change an input and everything downstream, including Summary, recalculates. Values printed in the report come from this file. |
| Cell colors | Blue text on yellow: raw input copied from a source document. Black: formula. Blue shading: value carried into the report. |
| Summary | AC-1, AC-2, AC-3 and supporting indicators |
| Inputs\_1999 | Pre-characterization values |
| Beam\_Runs | All 53 runs; background subtraction, monitor normalization, transmission |
| Calibration | Standards, quadratic fit (LINEST), residuals, chart |
| Areal\_Density | Position results, uncertainty budget, AC-1, AC-2, repeatability |
| Thickness\_Density | Position thickness, AC-3, length, width, drying, apparent density |
| Corrosion | Blank correction, area, time, net loss, rate, G1 cross-check |
| Blisters | Coverage, distance to beam positions, CN-09 F2 |
| Trend | CN-01 to CN-09 |
| Sensitivity | Straight-line, cubic and no-background alternatives |
| Choices for the reviewer to check |   |
| 1  Run 21 | Aborted at 84 s, sample holder not latched. Excluded and replaced by run 22, as the log says. Its net ratio is within 0.4% of run 22. |
| 2  Background | Pooled rate from the three beam-stop runs, scaled by live time, subtracted from every open, standard and coupon run. The detector counts are already dead-time corrected; not applied again. |
| 3  Calibration form | Quadratic in ln T. x is regressed on L because the certified values carry most of the uncertainty. R0 only shifts L by a constant, which the fit absorbs, so it has no effect on the results. |
| 4  Uncertainty | Counting by propagation; standards 0.6% (1 sigma) taken as common to all five, so not averaged down; fit term is the residual standard deviation. Combined in quadrature, k = 2. |
| 5  Weight loss | 1999 dry weight less weight after cleaning, less the blank loss scaled by area. The weight just before cleaning is not used, because it includes corrosion product. |
| 6  Rounding | Averages and percentages are calculated from unrounded values. 1999 position values are as printed in the records. |
| 7  Constants | 1 in = 2.54 cm; 1 year = 365.25 days; 2.71 g/cm3 for metal lost. |
| Preparer / reviewer | Preparer: L. Singh.   Independent reviewer: F. Payne.   Signatures are on the report. |

**Sheet: Summary**

| Results against the acceptance criteria |   |   |   |   |   |
|---|---|---|---|---|---|
| All values on this sheet are linked to the calculation sheets. |   |   |   |   |   |
| Criterion (spec section 4) | CN-06 | CN-09 | CN-12 (archive, for information) | Limit | Basis |
| AC-1: change in coupon average areal density | -0.0034 | -0.0063 | 0.0002 | &gt;= -5% | Areal\_Density |
| k = 2 uncertainty of that change | 0.0183 | 0.0183 | 0.0183 |   | Includes the stated 1999 uncertainty |
| AC-1 status | Within | Within | Within |   |   |
| AC-2: lowest position value less its U (g/cm2) | 0.0219 | 0.0216 | 0.0221 | &gt;= 0.0200 | Areal\_Density |
| at position | E | D | A |   |   |
| AC-2 status | Within | Within | Within |   | All five positions |
| AC-3: largest thickness increase at a position | 0.0238 | 0.1215 | 0.0013 | &lt;= +10% | Thickness\_Density |
| at position | C | B | C |   | CN-06 C is on blister F1. CN-09 B is on blister F1 |
| AC-3 status | Within | OUTSIDE | Within |   | All five positions |
| Supporting indicators (no limit) | CN-06 | CN-09 | CN-12 |   | Basis |
| Average areal density 2025 (g/cm2) | 0.0224 | 0.0222 | 0.0225 |   |   |
| U, k = 2 (g/cm2) | 0.0003 | 0.0003 | 0.0003 |   | Counting, standards, calibration fit |
| Change in apparent density | -0.009 | -0.033 | 0 |   |   |
| Average corrosion rate (mil/yr) | 0.0078 | 0.0091 | Not cleaned |   |   |
| Number of blisters | 2 | 5 | 0 |   |   |
| Largest blister height (in) | 0.004 | 0.024 | - |   | CN-09 F2 is not at a template position, so AC-3 does not test it |
| Calculated thickness increase at CN-09 F2 | - | 0.3268 | - |   | Calculated from blister height, not a micrometer reading |

**Sheet: Inputs\_1999**

| 1999 pre-characterization values |   |   |   |   |   |
|---|---|---|---|---|---|
| Source: Great Bend Cermet Products records, lot R9-0417, 12 Apr 1999. Stated uncertainty (2 sigma): areal density 0.0003 g/cm2, thickness 0.0002 in. |   |   |   |   |   |
| Coupon | Plate no. | Length (in) | Width (in) | Dry weight (g) | Apparent density (g/cc) |
| CN-06 | 0417-22 | 8.002 | 5.998 | 146.82 | 2.486 |
| CN-09 | 0417-31 | 7.999 | 6.003 | 147.31 | 2.487 |
| CN-12 | 0417-31 | 8.004 | 6.001 | 147.16 | 2.485 |
| Coupon | Position | x (in) | y (in) | Thickness (in) | B-10 areal density (g/cm2) |
| CN-06 | A | 1.25 | 6.75 | 0.0752 | 0.0226 |
| CN-06 | B | 4.75 | 6.75 | 0.0749 | 0.0223 |
| CN-06 | C | 3 | 4 | 0.0755 | 0.0228 |
| CN-06 | D | 1.25 | 1.25 | 0.0751 | 0.0225 |
| CN-06 | E | 4.75 | 1.25 | 0.0748 | 0.0222 |
| CN-09 | A | 1.25 | 6.75 | 0.0754 | 0.0224 |
| CN-09 | B | 4.75 | 6.75 | 0.0757 | 0.0227 |
| CN-09 | C | 3 | 4 | 0.0751 | 0.0223 |
| CN-09 | D | 1.25 | 1.25 | 0.0749 | 0.022 |
| CN-09 | E | 4.75 | 1.25 | 0.0753 | 0.0225 |
| CN-12 | A | 1.25 | 6.75 | 0.075 | 0.0223 |
| CN-12 | B | 4.75 | 6.75 | 0.0753 | 0.0226 |
| CN-12 | C | 3 | 4 | 0.0756 | 0.0229 |
| CN-12 | D | 1.25 | 1.25 | 0.0752 | 0.0224 |
| CN-12 | E | 4.75 | 1.25 | 0.0751 | 0.0225 |
| Coupon | Avg thickness (in) | Avg areal density (g/cm2) | Apparent density recalculated (g/cc) | Record value (g/cc) | Difference |
| CN-06 | 0.0751 | 0.0225 | 2.4856 | 2.486 | -0.0004 |
| CN-09 | 0.0753 | 0.0224 | 2.4868 | 2.487 | -0.0002 |
| CN-12 | 0.0752 | 0.0225 | 2.4849 | 2.485 | -0.0001 |
| Averages are carried unrounded. The 1999 records print them to four decimals. CN-09 and CN-12 are recorded as cut from the same plate (0417-31). |   |   |   |   |   |
| Stated 1999 uncertainty, areal density, 2 sigma (g/cm2) |   |   |   |   | 0.0003 |
| Stated 1999 uncertainty, thickness (in) |   |   |   |   | 0.0002 |
| Minimum certified areal density (g/cm2) |   |   |   |   | 0.02 |

**Sheet: Beam\_Runs**

| Beam runs - background subtraction and monitor normalization |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: Nashoba beam log, 12-13 Nov 2025. Detector counts are already dead-time corrected; no further dead-time correction is made. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Background rate, all BKG runs pooled (counts/s) |   |   |   |   |   |   | 5.8039 |   |   |   |   |   |   |   |   |
| Counting standard uncertainty of background rate (counts/s) |   |   |   |   |   |   | 0.0568 |   |   |   |   |   |   |   |   |
| Open-beam ratio R0, mean of OPEN runs |   |   |   |   |   |   | 15.762 |   |   |   |   |   |   |   |   |
| Background as % of gross counts: S5 (thickest) |   |   |   |   |   |   | 0.0105 |   |   |   |   |   |   |   |   |
| Net = detector counts - background rate x live time.   R = net / monitor counts.   T = R / R0.   L = ln T.   u(R)/R = SQRT\[(G + (F x u\_bkg)^2) / Net^2 + 1/H\], counting only, 1 sigma. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Background is scaled by live time. The monitor rate was the same with the stop in and with samples in the beam. Monitor background is negligible per the log. R0 cancels out of the coupon results (see Read\_Me). The Used column is a record only: runs are picked by run number on the Calibration and … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Date | Start | Item | Position | Live time (s) | Detector counts | Monitor counts | Used (1/0) | Monitor rate (c/s) | Background counts | Net counts | R | T | L = ln T | Comment |
| 1 | 2025-11-12 | 08:42 | BKG | - | 600 | 3450 | 1558265 | 1 | 2597.11 |   |   |   |   |   | B4C beam stop in |
| 2 | 2025-11-12 | 08:54 | OPEN | - | 60 | 2452679 | 155403 | 1 | 2590.05 | 348.233 | 2,452,330.77 | 15.7805 | 1.0012 | 0.0012 | no sample |
| 3 | 2025-11-12 | 08:58 | S1 | - | 300 | 2150085 | 782920 | 1 | 2609.73 | 1741.17 | 2,148,343.83 | 2.744 | 0.1741 | -1.7482 |   |
| 4 | 2025-11-12 | 09:05 | S2 | - | 300 | 1006961 | 776499 | 1 | 2588.33 | 1741.17 | 1,005,219.83 | 1.2946 | 0.0821 | -2.4994 |   |
| 5 | 2025-11-12 | 09:11 | S3 | - | 300 | 542468 | 778226 | 1 | 2594.09 | 1741.17 | 540727 | 0.6948 | 0.0441 | -3.1217 |   |
| 6 | 2025-11-12 | 09:18 | S4 | - | 300 | 291886 | 782447 | 1 | 2608.16 | 1741.17 | 290145 | 0.3708 | 0.0235 | -3.7496 |   |
| 7 | 2025-11-12 | 09:25 | S5 | - | 300 | 165510 | 778096 | 1 | 2593.65 | 1741.17 | 163769 | 0.2105 | 0.0134 | -4.316 |   |
| 8 | 2025-11-12 | 09:32 | CN-12 | A | 300 | 395560 | 777517 | 1 | 2591.72 | 1741.17 | 393819 | 0.5065 | 0.0321 | -3.4378 |   |
| 9 | 2025-11-12 | 09:39 | CN-12 | B | 300 | 386004 | 780021 | 1 | 2600.07 | 1741.17 | 384263 | 0.4926 | 0.0313 | -3.4656 |   |
| 10 | 2025-11-12 | 09:46 | CN-12 | C | 300 | 372726 | 788357 | 1 | 2627.86 | 1741.17 | 370985 | 0.4706 | 0.0299 | -3.5114 |   |
| 11 | 2025-11-12 | 09:54 | CN-12 | D | 300 | 394659 | 778893 | 1 | 2596.31 | 1741.17 | 392918 | 0.5045 | 0.032 | -3.4419 |   |
| 12 | 2025-11-12 | 10:01 | CN-12 | E | 300 | 391114 | 775235 | 1 | 2584.12 | 1741.17 | 389373 | 0.5023 | 0.0319 | -3.4462 |   |
| 13 | 2025-11-12 | 10:08 | CN-06 | A | 300 | 390090 | 787656 | 1 | 2625.52 | 1741.17 | 388349 | 0.493 | 0.0313 | -3.4648 |   |
| 14 | 2025-11-12 | 10:15 | CN-06 | B | 300 | 400343 | 784391 | 1 | 2614.64 | 1741.17 | 398602 | 0.5082 | 0.0322 | -3.4345 |   |
| 15 | 2025-11-12 | 10:23 | CN-06 | C | 300 | 384499 | 780614 | 1 | 2602.05 | 1741.17 | 382758 | 0.4903 | 0.0311 | -3.4703 |   |
| 16 | 2025-11-12 | 10:31 | CN-06 | D | 300 | 404635 | 785247 | 1 | 2617.49 | 1741.17 | 402894 | 0.5131 | 0.0326 | -3.4249 |   |
| 17 | 2025-11-12 | 10:39 | CN-06 | E | 300 | 403123 | 779028 | 1 | 2596.76 | 1741.17 | 401382 | 0.5152 | 0.0327 | -3.4207 |   |
| 18 | 2025-11-12 | 11:24 | CN-09 | A | 300 | 395059 | 774202 | 1 | 2580.67 | 1741.17 | 393318 | 0.508 | 0.0322 | -3.4348 |   |
| 19 | 2025-11-12 | 11:31 | CN-09 | B | 300 | 394779 | 786082 | 1 | 2620.27 | 1741.17 | 393038 | 0.5 | 0.0317 | -3.4508 |   |
| 20 | 2025-11-12 | 11:38 | CN-09 | C | 300 | 407335 | 782971 | 1 | 2609.9 | 1741.17 | 405594 | 0.518 | 0.0329 | -3.4153 |   |
| 21 | 2025-11-12 | 11:45 | CN-09 | D | 84 | 118219 | 218788 | 0 | 2604.62 | 487.527 | 117731 | 0.5381 | 0.0341 | -3.3773 | EXCLUDED. ABORT - shutter closed at 84 s, sample holder not latched. Repeated next run |
| 22 | 2025-11-12 | 11:49 | CN-09 | D | 300 | 426589 | 786540 | 1 | 2621.8 | 1741.17 | 424848 | 0.5401 | 0.0343 | -3.3735 |   |
| 23 | 2025-11-12 | 11:56 | CN-09 | E | 300 | 398466 | 779580 | 1 | 2598.6 | 1741.17 | 396725 | 0.5089 | 0.0323 | -3.4331 |   |
| 24 | 2025-11-12 | 12:03 | OPEN | - | 60 | 2466138 | 156090 | 1 | 2601.5 | 348.233 | 2,465,789.77 | 15.7972 | 1.0022 | 0.0022 | no sample |
| 25 | 2025-11-12 | 12:07 | S1 | - | 300 | 2149008 | 783152 | 1 | 2610.51 | 1741.17 | 2,147,266.83 | 2.7418 | 0.174 | -1.749 |   |
| 26 | 2025-11-12 | 12:14 | S2 | - | 300 | 1018288 | 785200 | 1 | 2617.33 | 1741.17 | 1,016,546.83 | 1.2946 | 0.0821 | -2.4994 |   |
| 27 | 2025-11-12 | 12:21 | S3 | - | 300 | 541081 | 779342 | 1 | 2597.81 | 1741.17 | 539340 | 0.692 | 0.0439 | -3.1257 |   |
| 28 | 2025-11-12 | 12:28 | S4 | - | 300 | 289978 | 776461 | 1 | 2588.2 | 1741.17 | 288237 | 0.3712 | 0.0236 | -3.7486 |   |
| 29 | 2025-11-12 | 12:37 | S5 | - | 300 | 165742 | 779539 | 1 | 2598.46 | 1741.17 | 164001 | 0.2104 | 0.0133 | -4.3164 |   |
| 30 | 2025-11-12 | 12:43 | BKG | - | 600 | 3541 | 1559349 | 1 | 2598.91 |   |   |   |   |   | B4C beam stop in |
| 31 | 2025-11-13 | 09:05 | BKG | - | 600 | 3456 | 1562649 | 1 | 2604.41 |   |   |   |   |   | B4C beam stop in |
| 32 | 2025-11-13 | 09:17 | OPEN | - | 60 | 2454785 | 155522 | 1 | 2592.03 | 348.233 | 2,454,436.77 | 15.7819 | 1.0013 | 0.0013 | no sample |
| 33 | 2025-11-13 | 09:20 | CN-09 | A | 300 | 398806 | 785944 | 1 | 2619.81 | 1741.17 | 397065 | 0.5052 | 0.0321 | -3.4404 |   |
| 34 | 2025-11-13 | 09:27 | CN-09 | B | 300 | 389054 | 774223 | 1 | 2580.74 | 1741.17 | 387313 | 0.5003 | 0.0317 | -3.4502 |   |
| 35 | 2025-11-13 | 09:35 | CN-09 | C | 300 | 404572 | 780476 | 1 | 2601.59 | 1741.17 | 402831 | 0.5161 | 0.0327 | -3.419 |   |
| 36 | 2025-11-13 | 09:43 | CN-09 | D | 300 | 419048 | 776896 | 1 | 2589.65 | 1741.17 | 417307 | 0.5371 | 0.0341 | -3.3791 |   |
| 37 | 2025-11-13 | 09:50 | CN-09 | E | 300 | 400677 | 781962 | 1 | 2606.54 | 1741.17 | 398936 | 0.5102 | 0.0324 | -3.4306 |   |
| 38 | 2025-11-13 | 09:57 | CN-06 | A | 300 | 384164 | 775773 | 1 | 2585.91 | 1741.17 | 382423 | 0.493 | 0.0313 | -3.4649 |   |
| 39 | 2025-11-13 | 10:04 | CN-06 | B | 300 | 398618 | 779553 | 1 | 2598.51 | 1741.17 | 396877 | 0.5091 | 0.0323 | -3.4327 |   |
| 40 | 2025-11-13 | 10:12 | CN-06 | C | 300 | 382914 | 777962 | 1 | 2593.21 | 1741.17 | 381173 | 0.49 | 0.0311 | -3.471 |   |
| 41 | 2025-11-13 | 10:20 | CN-06 | D | 300 | 404271 | 783622 | 1 | 2612.07 | 1741.17 | 402530 | 0.5137 | 0.0326 | -3.4238 |   |
| 42 | 2025-11-13 | 10:26 | CN-06 | E | 300 | 406156 | 782051 | 1 | 2606.84 | 1741.17 | 404415 | 0.5171 | 0.0328 | -3.4171 |   |
| 43 | 2025-11-13 | 10:33 | CN-12 | A | 300 | 402220 | 785869 | 1 | 2619.56 | 1741.17 | 400479 | 0.5096 | 0.0323 | -3.4317 |   |
| 44 | 2025-11-13 | 10:40 | CN-12 | B | 300 | 387663 | 778818 | 1 | 2596.06 | 1741.17 | 385922 | 0.4955 | 0.0314 | -3.4597 |   |
| 45 | 2025-11-13 | 10:48 | CN-12 | C | 300 | 369399 | 781655 | 1 | 2605.52 | 1741.17 | 367658 | 0.4704 | 0.0298 | -3.5119 |   |
| 46 | 2025-11-13 | 10:54 | CN-12 | D | 300 | 396783 | 784434 | 1 | 2614.78 | 1741.17 | 395042 | 0.5036 | 0.032 | -3.4436 |   |
| 47 | 2025-11-13 | 11:01 | CN-12 | E | 300 | 391633 | 776265 | 1 | 2587.55 | 1741.17 | 389892 | 0.5023 | 0.0319 | -3.4462 |   |
| 48 | 2025-11-13 | 11:09 | S1 | - | 300 | 2143325 | 780281 | 1 | 2600.94 | 1741.17 | 2,141,583.83 | 2.7446 | 0.1741 | -1.748 |   |
| 49 | 2025-11-13 | 11:16 | S2 | - | 300 | 1015028 | 779075 | 1 | 2596.92 | 1741.17 | 1,013,286.83 | 1.3006 | 0.0825 | -2.4948 |   |
| 50 | 2025-11-13 | 11:24 | S3 | - | 300 | 540579 | 777195 | 1 | 2590.65 | 1741.17 | 538838 | 0.6933 | 0.044 | -3.1239 |   |
| 51 | 2025-11-13 | 11:31 | S4 | - | 300 | 290992 | 780077 | 1 | 2600.26 | 1741.17 | 289251 | 0.3708 | 0.0235 | -3.7497 |   |

… (2 more rows and more columns in the original file)

**Sheet: Calibration**

| Areal density calibration |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Quadratic least-squares fit of certified areal density x (g/cm2) on L = ln(T), standards S1-S5, three runs each. |   |   |   |   |   |   |   |   |   |
| Standards (certificate KB-STD-11 Rev. 4, certified 18 Mar 2025, due 18 Mar 2028) |   |   |   |   |   |   |   |   |   |
| Standard | Certified x (g/cm2) | u, 1 sigma (%) |   |   |   |   |   |   |   |
| S1 | 0.0101 | 0.6 |   |   |   |   |   |   |   |
| S2 | 0.0152 | 0.6 |   |   |   |   |   |   |   |
| S3 | 0.0198 | 0.6 |   |   |   |   |   |   |   |
| S4 | 0.0249 | 0.6 |   |   |   |   |   |   |   |
| S5 | 0.0301 | 0.6 |   |   |   |   |   |   |   |
| Calibration points and fit |   |   |   |   |   |   |   |   |   |
| Run | Standard | Certified x (g/cm2) | L = ln T | L^2 | Fitted x (g/cm2) | Residual (g/cm2) | Residual (%) | Fit result | Value |
| 3 | S1 | 0.0101 | -1.7482 | 3.0561 | 0.0101 | 0 | 0.0017 | c0 | 0.0009 |
| 25 | S1 | 0.0101 | -1.749 | 3.0589 | 0.0101 | 0 | 0.0022 | c1 | -0.0042 |
| 48 | S1 | 0.0101 | -1.748 | 3.0553 | 0.0101 | 0 | 0.0016 | c2 | 0.0006 |
| 4 | S2 | 0.0152 | -2.4994 | 6.2472 | 0.0151 | -0 | -0.0019 | R^2 | 1 |
| 26 | S2 | 0.0152 | -2.4994 | 6.2469 | 0.0151 | -0 | -0.0019 | s\_fit (g/cm2) | 0 |
| 49 | S2 | 0.0152 | -2.4948 | 6.2238 | 0.0151 | -0.0001 | -0.0041 | Deg. freedom | 12 |
| 5 | S3 | 0.0198 | -3.1217 | 9.745 | 0.0198 | -0 | -0.0012 | s\_fit check | 0 |
| 27 | S3 | 0.0198 | -3.1257 | 9.77 | 0.0198 | 0 | 0.0004 | Largest \|residual\| | 0.0041 |
| 50 | S3 | 0.0198 | -3.1239 | 9.7586 | 0.0198 | -0 | -0.0003 |   |   |
| 6 | S4 | 0.0249 | -3.7496 | 14.0599 | 0.025 | 0.0001 | 0.0024 |   |   |
| 28 | S4 | 0.0249 | -3.7486 | 14.0517 | 0.025 | 0.0001 | 0.0021 |   |   |
| 51 | S4 | 0.0249 | -3.7497 | 14.0603 | 0.025 | 0.0001 | 0.0024 |   |   |
| 7 | S5 | 0.0301 | -4.316 | 18.6278 | 0.03 | -0 | -0.0003 |   |   |
| 29 | S5 | 0.0301 | -4.3164 | 18.6316 | 0.0301 | -0 | -0.0002 |   |   |
| 52 | S5 | 0.0301 | -4.3093 | 18.5697 | 0.03 | -0.0001 | -0.0024 |   |   |
| Curve points for the chart |   |   |   |   |   |   |   |   |   |
| L | Fitted x |   |   |   |   |   |   |   |   |
| -1.7 | 0.0098 |   |   |   |   |   |   |   |   |
| -1.925 | 0.0112 |   |   |   |   |   |   |   |   |
| -2.15 | 0.0127 |   |   |   |   |   |   |   |   |
| -2.375 | 0.0143 |   |   |   |   |   |   |   |   |
| -2.6 | 0.0159 |   |   |   |   |   |   |   |   |
| -2.825 | 0.0175 |   |   |   |   |   |   |   |   |
| -3.05 | 0.0193 |   |   |   |   |   |   |   |   |
| -3.275 | 0.021 |   |   |   |   |   |   |   |   |
| -3.5 | 0.0229 |   |   |   |   |   |   |   |   |
| -3.725 | 0.0248 |   |   |   |   |   |   |   |   |
| -3.95 | 0.0267 |   |   |   |   |   |   |   |   |
| -4.175 | 0.0288 |   |   |   |   |   |   |   |   |
| -4.4 | 0.0308 |   |   |   |   |   |   |   |   |
| The fit is quadratic because a straight line leaves systematic residuals of -4.6% to +2.4% (Sensitivity sheet). Open beam is not used as a zero point: the standards and |   |   |   |   |   |   |   |   |   |
| coupons contain aluminum and carbon that also remove neutrons from the beam, so the curve does not pass through T = 1 at x = 0. |   |   |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Areal\_Density**

| B-10 areal density by position, uncertainty, AC-1 and AC-2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| x = c0 + c1 L + c2 L^2, two runs per position averaged. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Standards uncertainty, 1 sigma |   |   |   |   |   | 0.006 | Taken as common to all five standards (one certificate), so not reduced by averaging |   |   |   |   |   |   |   |   |
| Calibration fit uncertainty, 1 sigma (g/cm2) |   |   |   |   |   | 0 | Residual standard deviation of the fit, not reduced by averaging |   |   |   |   |   |   |   |   |
| Coupon | Position | Run, 12 Nov | Run, 13 Nov | L, 12 Nov | L, 13 Nov | x, 12 Nov (g/cm2) | x, 13 Nov (g/cm2) | Mean x 2025 (g/cm2) | 13 Nov less 12 Nov (%) | dx/dL | u count | u standards | u fit | u combined | U, k = 2 (g/cm2) |
| CN-06 | A | 13 | 38 | -3.4648 | -3.4649 | 0.0226 | 0.0226 | 0.0226 | 0.0001 | -0.0083 | 0 | 0.0001 | 0 | 0.0001 | 0.0003 |
| CN-06 | B | 14 | 39 | -3.4345 | -3.4327 | 0.0223 | 0.0223 | 0.0223 | -0.0007 | -0.0082 | 0 | 0.0001 | 0 | 0.0001 | 0.0003 |
| CN-06 | C | 15 | 40 | -3.4703 | -3.471 | 0.0226 | 0.0226 | 0.0226 | 0.0003 | -0.0083 | 0 | 0.0001 | 0 | 0.0001 | 0.0003 |
| CN-06 | D | 16 | 41 | -3.4249 | -3.4238 | 0.0223 | 0.0222 | 0.0223 | -0.0004 | -0.0082 | 0 | 0.0001 | 0 | 0.0001 | 0.0003 |
| CN-06 | E | 17 | 42 | -3.4207 | -3.4171 | 0.0222 | 0.0222 | 0.0222 | -0.0014 | -0.0082 | 0 | 0.0001 | 0 | 0.0001 | 0.0003 |
| CN-09 | A | 18 | 33 | -3.4348 | -3.4404 | 0.0223 | 0.0224 | 0.0224 | 0.0021 | -0.0082 | 0 | 0.0001 | 0 | 0.0001 | 0.0003 |
| CN-09 | B | 19 | 34 | -3.4508 | -3.4502 | 0.0225 | 0.0225 | 0.0225 | -0.0002 | -0.0083 | 0 | 0.0001 | 0 | 0.0001 | 0.0003 |
| CN-09 | C | 20 | 35 | -3.4153 | -3.419 | 0.0222 | 0.0222 | 0.0222 | 0.0013 | -0.0082 | 0 | 0.0001 | 0 | 0.0001 | 0.0003 |
| CN-09 | D | 22 | 36 | -3.3735 | -3.3791 | 0.0218 | 0.0219 | 0.0219 | 0.0021 | -0.0082 | 0 | 0.0001 | 0 | 0.0001 | 0.0003 |
| CN-09 | E | 23 | 37 | -3.4331 | -3.4306 | 0.0223 | 0.0223 | 0.0223 | -0.0009 | -0.0082 | 0 | 0.0001 | 0 | 0.0001 | 0.0003 |
| CN-12 | A | 8 | 43 | -3.4378 | -3.4317 | 0.0224 | 0.0223 | 0.0223 | -0.0022 | -0.0082 | 0 | 0.0001 | 0 | 0.0001 | 0.0003 |
| CN-12 | B | 9 | 44 | -3.4656 | -3.4597 | 0.0226 | 0.0225 | 0.0226 | -0.0021 | -0.0083 | 0 | 0.0001 | 0 | 0.0001 | 0.0003 |
| CN-12 | C | 10 | 45 | -3.5114 | -3.5119 | 0.023 | 0.023 | 0.023 | 0.0002 | -0.0083 | 0 | 0.0001 | 0 | 0.0001 | 0.0003 |
| CN-12 | D | 11 | 46 | -3.4419 | -3.4436 | 0.0224 | 0.0224 | 0.0224 | 0.0006 | -0.0082 | 0 | 0.0001 | 0 | 0.0001 | 0.0003 |
| CN-12 | E | 12 | 47 | -3.4462 | -3.4462 | 0.0224 | 0.0224 | 0.0224 | -0 | -0.0083 | 0 | 0.0001 | 0 | 0.0001 | 0.0003 |
| Coupon averages and AC-1 (decrease from 1999 average not more than 5%) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Coupon |   |   |   |   |   |   |   | Mean x 2025 (g/cm2) |   |   | u count | u standards | u fit | u combined | U, k = 2 (g/cm2) |
| CN-06 |   |   |   |   |   |   |   | 0.0224 |   |   | 0 | 0.0001 | 0 | 0.0001 | 0.0003 |
| CN-09 |   |   |   |   |   |   |   | 0.0222 |   |   | 0 | 0.0001 | 0 | 0.0001 | 0.0003 |
| CN-12 |   |   |   |   |   |   |   | 0.0225 |   |   | 0 | 0.0001 | 0 | 0.0001 | 0.0003 |
| Repeatability check |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Observed run-to-run standard deviation from the 15 pairs (g/cm2) |   |   |   |   |   |   |   | 0 |   |   |   |   |   |   |   |
| Expected from counting alone, one run (g/cm2) |   |   |   |   |   |   |   | 0 |   |   |   |   |   |   |   |
| Ratio |   |   |   |   |   |   |   | 1.2315 | Near 1: the two days agree to within counting statistics, so no separate day-to-day term is needed. |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Thickness\_Density**

| Thickness (AC-3), length, width and apparent density |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: lab data, Dimensions and Drying &amp; Weight tabs. Measured 27 Oct 2025 after drying, before cleaning. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Coupon | Position | Reading 1 (in) | Reading 2 (in) | Reading 3 (in) | Mean 2025 (in) | 1999 (in) | Change (in) | Change (%) | AC-3 (&lt;= +10%) | Note |   |   |   |
| CN-06 | A | 0.0757 | 0.0757 | 0.0757 | 0.0757 | 0.0752 | 0.0005 | 0.0066 | Within |   |   |   |   |
| CN-06 | B | 0.0756 | 0.0754 | 0.0755 | 0.0755 | 0.0749 | 0.0006 | 0.008 | Within |   |   |   |   |
| CN-06 | C | 0.0773 | 0.0773 | 0.0773 | 0.0773 | 0.0755 | 0.0018 | 0.0238 | Within | On blister F1 |   |   |   |
| CN-06 | D | 0.0757 | 0.0755 | 0.0756 | 0.0756 | 0.0751 | 0.0005 | 0.0067 | Within |   |   |   |   |
| CN-06 | E | 0.0754 | 0.0754 | 0.0754 | 0.0754 | 0.0748 | 0.0006 | 0.008 | Within |   |   |   |   |
| CN-09 | A | 0.076 | 0.076 | 0.076 | 0.076 | 0.0754 | 0.0006 | 0.008 | Within |   |   |   |   |
| CN-09 | B | 0.0849 | 0.085 | 0.0848 | 0.0849 | 0.0757 | 0.0092 | 0.1215 | OUTSIDE | On blister F1 |   |   |   |
| CN-09 | C | 0.0757 | 0.0757 | 0.0757 | 0.0757 | 0.0751 | 0.0006 | 0.008 | Within |   |   |   |   |
| CN-09 | D | 0.0777 | 0.0778 | 0.0776 | 0.0777 | 0.0749 | 0.0028 | 0.0374 | Within | On blister B1 (back) |   |   |   |
| CN-09 | E | 0.076 | 0.0759 | 0.0758 | 0.0759 | 0.0753 | 0.0006 | 0.008 | Within |   |   |   |   |
| CN-12 | A | 0.075 | 0.075 | 0.075 | 0.075 | 0.075 | 0 | 0 | Within |   |   |   |   |
| CN-12 | B | 0.0753 | 0.0752 | 0.0754 | 0.0753 | 0.0753 | 0 | 0 | Within |   |   |   |   |
| CN-12 | C | 0.0758 | 0.0756 | 0.0757 | 0.0757 | 0.0756 | 0.0001 | 0.0013 | Within |   |   |   |   |
| CN-12 | D | 0.0751 | 0.0752 | 0.0753 | 0.0752 | 0.0752 | 0 | 0 | Within |   |   |   |   |
| CN-12 | E | 0.0751 | 0.0751 | 0.0751 | 0.0751 | 0.0751 | 0 | 0 | Within |   |   |   |   |
| Length and width |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Coupon | Dimension | Reading 1 (in) | Reading 2 (in) | Reading 3 (in) | Mean 2025 (in) | 1999 (in) | Change (in) |   |   |   |   |   |   |
| CN-06 | Length | 8.003 | 8.002 | 8.004 | 8.003 | 8.002 | 0.001 |   |   |   |   |   |   |
| CN-06 | Width | 5.999 | 5.999 | 6 | 5.9993 | 5.998 | 0.0013 |   |   |   |   |   |   |
| CN-09 | Length | 8.001 | 8 | 8.001 | 8.0007 | 7.999 | 0.0017 |   |   |   |   |   |   |
| CN-09 | Width | 6.004 | 6.005 | 6.004 | 6.0043 | 6.003 | 0.0013 |   |   |   |   |   |   |
| CN-12 | Length | 8.004 | 8.004 | 8.003 | 8.0037 | 8.004 | -0.0003 |   |   |   |   |   |   |
| CN-12 | Width | 6.001 | 6.001 | 6.002 | 6.0013 | 6.001 | 0.0003 |   |   |   |   |   |   |
| Dry weight and apparent density (dry weight / length x width x average thickness) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Coupon | As received, towel dried (g) | 24 h (g) | 48 h (g) | 72 h (g) | 96 h, dry weight (g) | 72-96 h change (g) | Lost on drying (g) | 1999 dry weight (g) | Change from 1999 (g) | Avg thickness 2025 (in) | Apparent density 2025 (g/cc) | 1999, recalculated (g/cc) | Change (%) |
| CN-06 | 150.94 | 147.62 | 147.19 | 147.15 | 147.15 | 0 | 3.79 | 146.82 | 0.33 | 0.0759 | 2.4641 | 2.4856 | -0.0087 |
| CN-09 | 153.67 | 148.71 | 147.88 | 147.74 | 147.73 | -0.01 | 5.94 | 147.31 | 0.42 | 0.078 | 2.4047 | 2.4868 | -0.033 |
| CN-12 | 147.16 | 147.15 | 147.15 | 147.15 | 147.15 | 0 | 0.01 | 147.16 | -0.01 | 0.0753 | 2.484 | 2.4849 | -0.0003 |
| Constant weight criterion: change under 0.02 g in 24 h. Met by all three coupons between 72 h and 96 h. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Corrosion**

| Corrosion product removal and average corrosion rate |   |   |   |
|---|---|---|---|
| Spec 3.5 / ASTM G1. Total surface area (faces + edges) from 1999 dimensions, calendar time in pool, 2.71 g/cm3. |   |   |   |
| Cleaning blank BL-31 (1100 aluminum strip, same three cycles) |   |   |   |
| Quantity | Value |   | Basis |
| Length (in) | 3 |   | Lab data, Cleaning tab |
| Width (in) | 2 |   |   |
| Thickness (in) | 0.0625 |   |   |
| Weight before (g) | 14.221 |   | Analytical balance KB-B-04 |
| Weight after (g) | 14.2157 |   |   |
| Blank loss (g) | 0.0053 |   |   |
| Blank total area, faces + edges (in2) | 12.625 |   |   |
| Blank loss per unit area (g/in2) | 0.0004 |   | The blank is about one eighth of the coupon area, so its loss is scaled by area |
| Coupons |   |   |   |
| Quantity | CN-06 | CN-09 | Basis |
| 1999 length (in) | 8.002 | 7.999 |   |
| 1999 width (in) | 5.998 | 6.003 |   |
| 1999 average thickness (in) | 0.0751 | 0.0753 |   |
| Total surface area, faces + edges (in2) | 98.0948 | 98.1441 | Spec 3.5 |
| Placed in pool | 1999-06-15 | 1999-06-15 | Spec Table 1 |
| Withdrawn | 2025-09-09 | 2025-09-09 | Spec Table 1 |
| Time in pool (years) | 26.2368 | 26.2368 | Calendar time |
| 1999 dry weight (g) | 146.82 | 147.31 |   |
| Dry weight before cleaning (g) | 147.15 | 147.73 | Lab data, Cleaning tab. Not used in the rate: includes corrosion product |
| Dry weight after cleaning (g) | 145.893 | 146.231 | Lab data, Cleaning tab |
| Corrosion product removed, blank corrected (g) | 1.2158 | 1.4578 | For information |
| Gross loss from 1999 weight (g) | 0.927 | 1.079 |   |
| Blank correction (g) | 0.0412 | 0.0412 | Blank loss per unit area x coupon area |
| Net weight loss (g) | 0.8858 | 1.0378 |   |
| Density of metal lost (g/cm3) | 2.71 | 2.71 | Spec 3.5 |
| Average metal loss per surface (mil) | 0.2033 | 0.2381 | Over both faces and the edges |
| Average corrosion rate (mil/yr) | 0.0078 | 0.0091 |   |
| Checks |   |   |   |
| ASTM G1 form: 3.45E6 x W / (A T D), mil/yr | 0.0077 | 0.0091 | A in cm2, T in hours. Agrees with the line above (G1 constant is rounded) |
| Rate with no blank correction (mil/yr) | 0.0081 | 0.0094 |   |
| Rate if 0.1 g of water were still in the coupon at the after-cleaning weighing (mil/yr) | 0.0086 | 0.0099 | After cleaning the coupons were oven dried overnight only, against 96 h before. Any water left makes the stated rate low |
| Average metal loss as % of 0.010 in cladding | 0.0203 | 0.0238 | Cladding thickness from spec section 2 |

**Sheet: Blisters**

| Blister dimensions, face coverage and distance to beam positions |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: lab data, Blisters tab. x, y from lower left corner as seen from the front, both faces. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Beam radius (in) |   |   | 0.5 |   | Nominal plate (in) |   | 0.075 |   | Region 1 water gap (in) |   | 1.15 |   |   |   |
| Coupon | Face | Blister | x (in) | y (in) | Dia. (in) | Height (in) | Face area (in2) | Volume, cap shape (in3) | Nearest position | Distance (in) | Part of beam spot covered (%) | Height / nominal plate (%) | Calculated thickness increase at blister (%) | Note |
| CN-06 | Front | F1 | 3.05 | 4.08 | 0.45 | 0.0021 | 0.159 | 0.0002 | C | 0.0943 | 0.2025 | 0.028 | 0.0353 | Covers position C |
| CN-06 | Back | B1 | 5.1 | 2.6 | 0.3 | 0.004 | 0.0707 | 0.0001 | E | 1.3946 | 0 | 0.0533 | 0.0606 |   |
| CN-09 | Front | F1 | 4.65 | 6.7 | 0.95 | 0.0088 | 0.7088 | 0.0031 | B | 0.1118 | 0.8093 | 0.1173 | 0.1249 | Covers position B |
| CN-09 | Front | F2 | 2.45 | 3.05 | 1.6 | 0.024 | 2.0106 | 0.0241 | C | 1.0977 | 0.1175 | 0.32 | 0.3268 | Between C and D, clear of both anvil positions |
| CN-09 | Front | F3 | 5.2 | 3.6 | 0.5 | 0.0065 | 0.1963 | 0.0006 | C | 2.2361 | 0 | 0.0867 | 0.0943 |   |
| CN-09 | Back | B1 | 1.2 | 1.35 | 0.7 | 0.0026 | 0.3848 | 0.0005 | D | 0.1118 | 0.49 | 0.0347 | 0.0425 | Covers position D |
| CN-09 | Back | B2 | 3.6 | 5.1 | 0.85 | 0.011 | 0.5675 | 0.0031 | C | 1.253 | 0 | 0.1467 | 0.1541 |   |
| By coupon |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Coupon |   | Blisters |   | Front face covered (%) | Back face covered (%) | Largest height (in) | Total volume (in3) | Volume / one face area (in) |   |   |   |   |   |   |
| CN-06 |   | 2 |   | 0.0033 | 0.0015 | 0.004 | 0.0003 | 0 |   |   |   |   |   |   |
| CN-09 |   | 5 |   | 0.0607 | 0.0198 | 0.024 | 0.0315 | 0.0007 |   |   |   |   |   |   |
| CN-09 blister F2 - largest blister, not at a template position |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Calculated thickness over F2 (in) |   |   |   |   |   |   | 0.0999 |   |   |   |   |   |   |   |
| 1999 average thickness of CN-09 (in) |   |   |   |   |   |   | 0.0753 |   |   |   |   |   |   |   |
| Calculated local increase at F2 (%) |   |   |   |   |   |   | 0.3268 |   |   |   |   |   |   |   |
| F2 height as % of Region 1 nominal water gap |   |   |   |   |   |   | 0.0209 |   |   |   |   |   |   |   |
| Thickness over F2 is calculated, not measured: F2 is clear of every micrometer position. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Volume assumes a spherical-cap shape. Only center, diameter and peak height were measured, so the volumes are for scale only. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Thickness gain of sound plate (oxide film), mean of positions with no blister |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CN-06: A, B, D, E (in) |   |   |   |   |   |   | 0.0005 |   |   |   |   |   |   |   |
| CN-09: A, C, E (in) |   |   |   |   |   |   | 0.0006 |   |   |   |   |   |   |   |
| Calculated increase at a blister = (blister height + film) / 1999 average thickness. Check: CN-09 F1 calculated +12%, measured +12.2% at B. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Trend**

| Comparison with earlier coupons |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| CN-01, CN-03, CN-04, CN-05 from KB-R-19-014 Table 6-1. CN-06, CN-09 linked from this workbook. |   |   |   |   |   |   |
|   | CN-01 | CN-03 | CN-04 | CN-05 | CN-06 | CN-09 |
| Placed in pool | 1999-06-15 | 1999-06-15 | 1999-06-15 | 1999-06-15 | 1999-06-15 | 1999-06-15 |
| Withdrawn | 2004-09-14 | 2009-09-22 | 2014-10-07 | 2019-09-17 | 2025-09-09 | 2025-09-09 |
| Time in pool (years) | 5.2512 | 10.2724 | 15.3128 | 20.2574 | 26.2368 | 26.2368 |
| Gamma dose (rad) | 9000000000 | 16000000000 | 22000000000 | 26000000000 | 29000000000 | 31000000000 |
| Average B-10 areal density, 1999 (g/cm2) | 0.0224 | 0.0226 | 0.0223 | 0.0225 | 0.0225 | 0.0224 |
| Average B-10 areal density, as tested (g/cm2) | 0.0223 | 0.0227 | 0.0222 | 0.0224 | 0.0224 | 0.0222 |
| Change in areal density (%) | -0.0045 | 0.0044 | -0.0045 | -0.0044 | -0.0034 | -0.0063 |
| Uncertainty of as-tested value, k = 2 (g/cm2) | 0.0005 | 0.0004 | 0.0003 | 0.0003 | 0.0003 | 0.0003 |
| Largest thickness change at a template position (%) | 0.005 | 0.009 | 0.021 | 0.046 | 0.0238 | 0.1215 |
| Change in apparent density (%) | -0.003 | -0.005 | -0.008 | -0.017 | -0.0087 | -0.033 |
| Net weight loss after cleaning (g) | 0.58 | 0.69 | 0.76 | 0.83 | 0.8858 | 1.0378 |
| Average corrosion rate (mil/yr) | 0.0253 | 0.0154 | 0.0114 | 0.0094 | 0.0078 | 0.0091 |
| Number of blisters | 0 | 0 | 1 | 3 | 2 | 5 |
| Largest blister height (in) | 0 | 0 | 0.0016 | 0.0062 | 0.004 | 0.024 |
| Check that the earlier rates are on the same basis |   |   |   |   |   |   |
| Area of nominal coupon 8 x 6 x 0.075 in (in2) | 98.1 |   |   |   |   |   |
| Average metal loss (mil) | 0.1331 | 0.1584 | 0.1745 | 0.1905 | 0.2033 | 0.2381 |
| Rate recalculated from net weight loss (mil/yr) | 0.0254 | 0.0154 | 0.0114 | 0.0094 | 0.0078 | 0.0091 |
| Difference from stated rate (mil/yr) | 0.0001 | 0 | -0 | 0 | 0 | 0 |
| Earlier rates reproduce to 0.0001 mil/yr, so they use total area, calendar time and loss from the 1999 weight, as here. Dimensions of CN-01 to CN-05 are not in the section supplied, so nominal area is used for this check. |   |   |   |   |   |   |

**Sheet: Sensitivity**

| Sensitivity of the areal density results to the method |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Not used for the reported results. Shows what each method choice is worth. |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   | Open-beam ratio, no background subtraction |   |   | 15.7642 |
| Calibration points |   |   |   |   |   |   |   |   |   |   |
| Run | Certified x (g/cm2) | L | L^2 | L^3 | L, no background subtraction | (same)^2 | Straight line residual (%) | Quadratic residual (%) | Cubic residual (%) |   |
| 3 | 0.0101 | -1.7482 | 3.0561 | -5.3427 | -1.7475 | 3.0538 | -0.0457 | 0.0017 | -0.0003 |   |
| 25 | 0.0101 | -1.749 | 3.0589 | -5.35 | -1.7483 | 3.0566 | -0.0451 | 0.0022 | 0.0002 |   |
| 48 | 0.0101 | -1.748 | 3.0553 | -5.3406 | -1.7473 | 3.053 | -0.0459 | 0.0016 | -0.0004 |   |
| 4 | 0.0152 | -2.4994 | 6.2472 | -15.6144 | -2.4978 | 6.2392 | 0.0188 | -0.0019 | 0.0013 |   |
| 26 | 0.0152 | -2.4994 | 6.2469 | -15.6133 | -2.4978 | 6.239 | 0.0187 | -0.0019 | 0.0013 |   |
| 49 | 0.0152 | -2.4948 | 6.2238 | -15.5269 | -2.4932 | 6.2159 | 0.0164 | -0.0041 | -0.0009 |   |
| 5 | 0.0198 | -3.1217 | 9.745 | -30.4211 | -3.1186 | 9.7259 | 0.0226 | -0.0012 | -0.0015 |   |
| 27 | 0.0198 | -3.1257 | 9.77 | -30.5383 | -3.1226 | 9.7508 | 0.0242 | 0.0004 | 0 |   |
| 50 | 0.0198 | -3.1239 | 9.7586 | -30.4847 | -3.1208 | 9.7394 | 0.0235 | -0.0003 | -0.0007 |   |
| 6 | 0.0249 | -3.7496 | 14.0599 | -52.7195 | -3.7438 | 14.0161 | 0.0095 | 0.0024 | 0.0006 |   |
| 28 | 0.0249 | -3.7486 | 14.0517 | -52.6739 | -3.7427 | 14.0077 | 0.0091 | 0.0021 | 0.0002 |   |
| 51 | 0.0249 | -3.7497 | 14.0603 | -52.7217 | -3.7438 | 14.0163 | 0.0095 | 0.0024 | 0.0006 |   |
| 7 | 0.0301 | -4.316 | 18.6278 | -80.3976 | -4.3056 | 18.5379 | -0.0164 | -0.0003 | 0.0006 |   |
| 29 | 0.0301 | -4.3164 | 18.6316 | -80.4221 | -4.306 | 18.5418 | -0.0163 | -0.0002 | 0.0007 |   |
| 52 | 0.0301 | -4.3093 | 18.5697 | -80.0216 | -4.2989 | 18.4807 | -0.0182 | -0.0024 | -0.0016 |   |
| Coefficient | Straight line | Quadratic (used) | Cubic | Quadratic, no bkg sub. |   |   |   |   |   |   |
| c0 | -0.004 | 0.0009 | -0.0009 | 0.001 |   |   |   |   |   |   |
| c1 | -0.0078 | -0.0042 | -0.0062 | -0.0042 |   |   |   |   |   |   |
| c2 |   | 0.0006 | -0.0001 | 0.0006 |   |   |   |   |   |   |
| c3 |   |   | -0.0001 |   |   |   |   |   |   |   |
| Coupon | Position | L, 12 Nov | L, 13 Nov | L no bkg, 12 Nov | L no bkg, 13 Nov | x, straight line | x, quadratic (used) | x, cubic | x, no bkg sub. |   |
| CN-06 | A | -3.4648 | -3.4649 | -3.4604 | -3.4605 | 0.023 | 0.0226 | 0.0225 | 0.0226 |   |
| CN-06 | B | -3.4345 | -3.4327 | -3.4303 | -3.4285 | 0.0227 | 0.0223 | 0.0223 | 0.0223 |   |
| CN-06 | C | -3.4703 | -3.471 | -3.4659 | -3.4666 | 0.023 | 0.0226 | 0.0226 | 0.0226 |   |
| CN-06 | D | -3.4249 | -3.4238 | -3.4208 | -3.4196 | 0.0226 | 0.0223 | 0.0222 | 0.0223 |   |
| CN-06 | E | -3.4207 | -3.4171 | -3.4165 | -3.4129 | 0.0226 | 0.0222 | 0.0222 | 0.0222 |   |
| CN-09 | A | -3.4348 | -3.4404 | -3.4305 | -3.4362 | 0.0227 | 0.0224 | 0.0223 | 0.0224 |   |
| CN-09 | B | -3.4508 | -3.4502 | -3.4465 | -3.4459 | 0.0228 | 0.0225 | 0.0224 | 0.0225 |   |
| CN-09 | C | -3.4153 | -3.419 | -3.4112 | -3.4148 | 0.0226 | 0.0222 | 0.0222 | 0.0222 |   |
| CN-09 | D | -3.3735 | -3.3791 | -3.3696 | -3.3751 | 0.0223 | 0.0219 | 0.0218 | 0.0219 |   |
| CN-09 | E | -3.4331 | -3.4306 | -3.4289 | -3.4264 | 0.0227 | 0.0223 | 0.0223 | 0.0223 |   |
| CN-12 | A | -3.4378 | -3.4317 | -3.4335 | -3.4275 | 0.0227 | 0.0223 | 0.0223 | 0.0223 |   |
| CN-12 | B | -3.4656 | -3.4597 | -3.4612 | -3.4554 | 0.0229 | 0.0226 | 0.0225 | 0.0226 |   |
| CN-12 | C | -3.5114 | -3.5119 | -3.5069 | -3.5073 | 0.0233 | 0.023 | 0.0229 | 0.023 |   |
| CN-12 | D | -3.4419 | -3.4436 | -3.4376 | -3.4393 | 0.0228 | 0.0224 | 0.0224 | 0.0224 |   |
| CN-12 | E | -3.4462 | -3.4462 | -3.4419 | -3.4419 | 0.0228 | 0.0224 | 0.0224 | 0.0224 |   |
| Change of coupon average from 1999 |   |   |   |   |   |   |   |   |   |   |
| Coupon |   |   |   |   |   | Straight line | Quadratic (used) | Cubic | No bkg subtraction |   |
| CN-06 |   |   |   |   |   | 0.0134 | -0.0034 | -0.0051 | -0.0033 |   |
| CN-09 |   |   |   |   |   | 0.011 | -0.0063 | -0.0078 | -0.0061 |   |
| CN-12 |   |   |   |   |   | 0.0166 | 0.0002 | -0.0015 | 0.0003 |   |
| Archive coupon CN-12 has never been in the pool, so it should show no change. The quadratic fit returns it to its 1999 value. A straight line reads it about 1.7% high and would |   |   |   |   |   |   |   |   |   |   |
| show an apparent gain of B-10 in all three coupons, which is not physical. Background subtraction moves the coupon averages by less than 0.05% because standards and coupons are affected alike. |   |   |   |   |   |   |   |   |   |   |

## KB-R-26-002\_Rev0\_Report.docx

[Open the file](output/KB-R-26-002_Rev0_Report.docx) · Word document, 589 KB

Kettle Brook Nuclear Testing LLC, Worcester, MA

**Testing of Spent Fuel Pool Neutron Absorber Coupons CN-06, CN-09 and CN-12**

Carver Neck Nuclear Power Station, Unit 1

| **Report number**  | **KB-R-26-002**                                          |
|--------------------|----------------------------------------------------------|
| **Revision**       | 0                                                        |
| **KBNT job**       | KB-25-031                                                |
| **Prepared for**   | Carver Neck Nuclear, LLC, Reactor Engineering            |
| **Specification**  | CN-TS-SFP-044, Rev. 2                                    |
| **Purchase order** | CN-PO-0081457, Line 1                                    |
| **Quality class**  | Safety-related. 10 CFR 50 Appendix B and 10 CFR 21 apply |

Table 1. Results against the acceptance criteria of CN-TS-SFP-044, section 4

| **Role**             | **Name**          | **Signature** | **Date** |
|----------------------|-------------------|---------------|----------|
| Preparer             | Lauren Singh      |               |          |
| Independent reviewer | Frank Payne       |               |          |
| Approver             | Agnieszka Russell |               |          |

Table 2. Coupon identification and exposure

| **Revision** | **Description** |
|--------------|-----------------|
| 0            | First issue     |

Table 3. Location of the required report content

**Contents**

1 Summary of Results 2

2 Coupons and Pool Exposure 3

3 Methods, Equipment and Standards 4

4 Results for Each Coupon 4

5 Areal Density Calibration and Uncertainty 8

6 Comparison with Earlier Coupons 10

7 Discussion 11

8 Conclusions and Recommendations 12

9 References 13

Appendix A Reduced Data 14

#### 1 Summary of Results

**No loss of boron-10 was found in either coupon. Coupon CN-09 is outside acceptance criterion AC-3: its thickness at position B has increased by 12.2% against a limit of 10%, because of a blister.** Coupon CN-06 is within all three criteria.

[TABLE]

Table 4. Test methods

± is the k = 2 uncertainty of the change, including the 1999 measurement. The other four positions on CN-09 are within AC-3 (+0.8% to +3.7%). Archive coupon CN-12, never in the pool, reads 0.0% on areal density and at most +0.1% on thickness.

**The largest blister is not covered by AC-3.** Blister F2 on CN-09 is 1.60 in across and 0.0240 in high. It lies between the template positions, so no thickness reading was taken on it. Adding its height to the plate gives a local thickness of about 0.100 in, an increase of about 33%. Blister B2, also between positions, works out at about +15%. We recommend that the Owner disposition F2 and B2 together with the AC-3 result.

**What the data shows**

- The boron is still there. Both coupons keep their 1999 areal density within the uncertainty of the measurement. With the full uncertainty counted against them, the loss is not more than 2.2% for CN-06 and 2.5% for CN-09.

- Blistering has increased. CN-09 has five blisters, and its largest is about four times as high as any seen on an earlier coupon.

- General corrosion is slow: 0.0078 mil/yr for CN-06 and 0.0091 mil/yr for CN-09, below the rates of all earlier coupons. No pits were found.

**What the data does not show**

- It does not show that the analysis of record bounds the blistering. That analysis uses nominal panel thickness and no blisters. The question matters most in Region 1, which depends on a water gap.

- It does not show how many rack panels are blistered, or how large those blisters are.

- It does not give a growth rate. Each coupon was measured once after exposure, and two coupons with the same time in the pool differ by a factor of six in largest blister height.

**What we recommend**

Evaluate the effect of blisters on Region 1 reactivity, check Region 2 for sheathing bulges and loss of cell clearance, and withdraw coupons CN-10 and CN-11 by 30 September 2028. Section 8 gives the full list.

#### 2 Coupons and Pool Exposure

The coupons are 8 in x 6 in (nominal) pieces of clad boron carbide-aluminum cermet plate, a B₄C/Al core between 1100 aluminum cladding about 0.010 in thick per side, with the core exposed at the edges. All came from production lot R9-0417. CN-06 and CN-09 hung in vented stainless jackets on the Unit 1 coupon tree. CN-12 has been kept dry in the Owner’s storage since 1999.

|                                           | **CN-06**                                        | **CN-09**                                                   | **CN-12 (archive)** |
|-------------------------------------------|--------------------------------------------------|-------------------------------------------------------------|---------------------|
| **Plate number (1999 record)**            | 0417-22                                          | 0417-31                                                     | 0417-31             |
| **Placed in pool**                        | 15 Jun 1999                                      | 15 Jun 1999                                                 | Never placed        |
| **Withdrawn**                             | 9 Sep 2025                                       | 9 Sep 2025                                                  | \-                  |
| **Time in pool (years)**                  | 26.2                                             | 26.2                                                        | 0                   |
| **Gamma dose (rad)**                      | 2.9E10                                           | 3.1E10                                                      | \-                  |
| **Received at KBNT**                      | 14 Oct 2025                                      | 14 Oct 2025                                                 | 14 Oct 2025         |
| **Contact dose rate at receipt (mrem/h)** | 0.4                                              | 0.5                                                         | Background          |
| **Jacket at receipt**                     | Intact, vent holes open, light brown film inside | Intact, vent holes open, slightly bowed opposite blister F2 | None (bagged)       |

Table 5. Measuring and test equipment. All items were in calibration on the dates used

Exposure data from CN-TS-SFP-044, Table 1. CN-09 and CN-12 are recorded as cut from the same plate, which makes CN-12 a direct control for CN-09.

Pool chemistry stayed within station limits throughout the exposure (CN-TS-SFP-044, Table 2). Boron was 2,310 to 2,550 ppm, pH 4.5 to 4.8 and bulk temperature 79 to 121 °F. The highest impurity readings were in June 2012, when a demineralizer resin breakthrough took chloride to 41 ppb and sulfate to 66 ppb, against limits of 150 ppb.

Where each item required by section 5 of the specification is found:

| **Spec 5** | **Content**                                       | **Section** |
|------------|---------------------------------------------------|-------------|
| a          | Results against acceptance criteria               | 1           |
| b          | Coupon identification and pool exposure           | 2           |
| c          | Methods, equipment, standards, calibration status | 3           |
| d          | Results for each coupon, 1999 and 2025            | 4           |
| e          | Attenuation calibration, background, uncertainty  | 5           |
| f          | Comparison with earlier coupons                   | 6           |
| g          | Discussion, Region 1 and Region 2                 | 7           |
| h          | Conclusions and recommendations                   | 8           |
| i          | Reduced data by position                          | Appendix A  |

Table 6. Areal density standards, certificate KB-STD-11 Rev. 4 (certified 18 March 2025, due 18 March 2028)

#### 3 Methods, Equipment and Standards

| **Test**                     | **Method**                                                                                                                                                       | **Date**       | **Equipment**             |
|------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------|---------------------------|
| Visual and blister map (3.1) | Both faces and all edges, 10x loupe and stereo microscope. Blister height by depth gauge above the surrounding surface, ± 0.0003 in                              | 15-16 Oct 2025 | KB-M-15                   |
| Drying, dry weight (3.3)     | Vacuum oven at 105 °C, 96 h. Constant weight is a change under 0.02 g in 24 h, met by all three coupons                                                          | 20-24 Oct 2025 | KB-B-02, KB-T-09          |
| Dimensions (3.2)             | Length and width at three places. Thickness at positions A to E, three readings each, before cleaning. Positions on a blister measured as found                  | 27 Oct 2025    | KB-M-07, KB-M-12, T-3     |
| Areal density (3.4)          | Thermal neutron attenuation following ASTM E2971, 1.00 in beam, two runs per position on separate days. Beam port 3, Nashoba University Research Reactor, 1.0 MW | 12-13 Nov 2025 | NURR-BP3, standards S1-S5 |
| Corrosion rate (3.5)         | Nitric acid cleaning following ASTM G1, three 5-minute cycles, CN-06, CN-09 and blank strip BL-31. Weighed after overnight oven drying                           | 2-3 Dec 2025   | KB-B-02, KB-B-04          |

Table 7. CN-06, results by position

Numbers in parentheses are specification clauses. CN-12 was not cleaned, as the specification requires.

Apparent density is dry weight divided by length x width x average thickness of the five positions. The 1999 densities were recalculated the same way and agree with the records to 0.001 g/cm³.

| **ID**   | **Item**                                    | **Last cal.** | **Cal. due** | **Check at use**                             |
|----------|---------------------------------------------|---------------|--------------|----------------------------------------------|
| KB-M-07  | Micrometer 0-1 in, flat anvils, ± 0.0001 in | 10 Jun 2025   | 10 Jun 2026  | 0.0750 in block read 0.0750 before and after |
| KB-M-12  | Caliper 0-12 in, ± 0.001 in                 | 10 Jun 2025   | 10 Jun 2026  | 6.000 in block read 6.000                    |
| KB-M-15  | Depth gauge on bridge base                  | 22 Apr 2025   | 22 Apr 2026  | Zero on granite plate                        |
| KB-B-02  | Balance 320 g x 0.001 g                     | 3 Sep 2025    | 3 Sep 2026   | 100 g and 200 g weights within 0.001 g       |
| KB-B-04  | Analytical balance 120 g x 0.0001 g         | 3 Sep 2025    | 3 Sep 2026   | 20 g weight within 0.0001 g                  |
| KB-T-09  | Thermocouple and readout                    | 19 Feb 2025   | 19 Feb 2026  | \-                                           |
| T-3      | Position template                           | 15 Jan 2025   | 15 Jan 2028  | \-                                           |
| NURR-BP3 | He-3 detector and fission chamber monitor   | 28 Jul 2025   | 28 Jul 2026  | Plateau and source check, both days          |

Table 8. CN-06, whole-coupon results

| **Standard**               | **S1**  | **S2**  | **S3**  | **S4**  | **S5**  |
|----------------------------|---------|---------|---------|---------|---------|
| B-10 areal density (g/cm²) | 0.01008 | 0.01517 | 0.01984 | 0.02493 | 0.03006 |
| Uncertainty, 1 sigma       | 0.6%    | 0.6%    | 0.6%    | 0.6%    | 0.6%    |

Table 9. CN-09, results by position

B₄C in aluminum, certified by chemistry and weight per area, with aluminum content matched to the clad cermet plate. S3 and S4 bracket every coupon position.

#### 4 Results for Each Coupon

Changes are calculated from unrounded values, so they can differ in the last digit from a change worked out from the printed figures. Positions A to E are those of the 1999 records (Figures 1 and 2). Uncertainty U of the 2025 areal density is k = 2.

##### 4.1 CN-06

Both faces carry a uniform dull grey oxide with light staining. There is one small blister on each face. There are no pits. The core is dark grey at the edges, with no delamination and no loss of B₄C on wiping. The roll mark at the top edge of the back face was there in 1999.

| **Position** | **Areal density 1999 (g/cm²)** | **Areal density 2025 (g/cm²)** | **Change** | **2025 less U (g/cm²)** | **Thickness 1999 (in)** | **Thickness 2025 (in)** | **Change** | **Blister at position** |
|--------------|--------------------------------|--------------------------------|------------|-------------------------|-------------------------|-------------------------|------------|-------------------------|
| A            | 0.0226                         | 0.02259                        | −0.1%      | 0.0223                  | 0.0752                  | 0.0757                  | +0.7%      | None                    |
| B            | 0.0223                         | 0.02233                        | +0.1%      | 0.0220                  | 0.0749                  | 0.0755                  | +0.8%      | None                    |
| C            | 0.0228                         | 0.02264                        | −0.7%      | 0.0223                  | 0.0755                  | 0.0773                  | +2.4%      | F1                      |
| D            | 0.0225                         | 0.02225                        | −1.1%      | 0.0220                  | 0.0751                  | 0.0756                  | +0.7%      | None                    |
| E            | 0.0222                         | 0.02221                        | 0.0%       | 0.0219                  | 0.0748                  | 0.0754                  | +0.8%      | None                    |
| **Avg.**     | 0.02248                        | 0.02240                        | −0.3%      | \-                      | 0.0751                  | 0.0759                  | +1.1%      | \-                      |

Table 10. CN-09, blisters

U is 0.0003 g/cm² at every position and for the average. Thickness readings are good to ± 0.0001 in (2025) and ± 0.0002 in (1999).

Away from the blisters the plate is 0.0005 to 0.0006 in thicker than in 1999, which is oxide film. At position C, blister F1 adds the rest of the +2.4%. The coupon’s larger blister, B1 on the back face, is not at a template position. Its height works out at a local increase of about 6%.

| **Property**                         | **1999** | **2025** | **Change** |
|--------------------------------------|----------|----------|------------|
| Length (in)                          | 8.002    | 8.003    | +0.001     |
| Width (in)                           | 5.998    | 5.999    | +0.001     |
| Dry weight, before cleaning (g)      | 146.82   | 147.15   | +0.33      |
| Apparent density (g/cm³)             | 2.486    | 2.464    | −0.9%      |
| Dry weight, after cleaning (g)       | 146.82   | 145.893  | −0.927     |
| Net weight loss, blank corrected (g) | \-       | 0.886    | \-         |
| Average metal loss per surface (mil) | \-       | 0.203    | \-         |
| Average corrosion rate (mil/yr)      | \-       | 0.0078   | \-         |

Table 11. CN-09, whole-coupon results

(picture: Blister map of coupon CN-06, front and back faces: F1 0.45 in diameter at position C on the front, B1 0.30 in diameter near the right edge on the back.)

Figure 1. Blister map, CN-06

##### 4.2 CN-09

Both faces carry a uniform dull grey oxide, stained more heavily than CN-06. There are three blisters on the front face and two on the back. No cladding is cracked over any blister. There are no pits. One shallow white spot, about 0.05 in across, was seen on the back face near the left edge. Cleaning removed it and left no pit. The edges show no delamination and no loss of B₄C on wiping.

| **Position** | **Areal density 1999 (g/cm²)** | **Areal density 2025 (g/cm²)** | **Change** | **2025 less U (g/cm²)** | **Thickness 1999 (in)** | **Thickness 2025 (in)** | **Change** | **Blister at position** |
|--------------|--------------------------------|--------------------------------|------------|-------------------------|-------------------------|-------------------------|------------|-------------------------|
| A            | 0.0224                         | 0.02236                        | −0.2%      | 0.0221                  | 0.0754                  | 0.0760                  | +0.8%      | None                    |
| B            | 0.0227                         | 0.02247                        | −1.0%      | 0.0222                  | 0.0757                  | 0.0849                  | **+12.2%** | F1                      |
| C            | 0.0223                         | 0.02219                        | −0.5%      | 0.0219                  | 0.0751                  | 0.0757                  | +0.8%      | None                    |
| D            | 0.0220                         | 0.02186                        | −0.6%      | 0.0216                  | 0.0749                  | 0.0777                  | +3.7%      | B1 (back)               |
| E            | 0.0225                         | 0.02232                        | −0.8%      | 0.0220                  | 0.0753                  | 0.0759                  | +0.8%      | None                    |
| **Avg.**     | 0.02238                        | 0.02224                        | −0.6%      | \-                      | 0.0753                  | 0.0780                  | +3.7%      | \-                      |

Table 12. CN-12, results by position

U is 0.0003 g/cm² at every position and for the average. Thickness readings are good to ± 0.0001 in (2025) and ± 0.0002 in (1999).

Position B is outside AC-3. The increase of 0.0092 in is blister F1 (0.0088 in high) plus the oxide film seen across the coupon (0.0006 in). Position D lies on blister B1 and is within the criterion. At A, C and E, where there is no blister, the increase is 0.0006 in (+0.8%).

| **Blister** | **Face** | **Diameter (in)** | **Height (in)** | **Nearest position** | **Thickness increase** | **Basis**  |
|-------------|----------|-------------------|-----------------|----------------------|------------------------|------------|
| F1          | Front    | 0.95              | 0.0088          | B, covers it         | **+12.2%**             | Measured   |
| F2          | Front    | 1.60              | 0.0240          | Between C and D      | +33%                   | Calculated |
| F3          | Front    | 0.50              | 0.0065          | C, 2.2 in away       | +9%                    | Calculated |
| B1          | Back     | 0.70              | 0.0026          | D, covers it         | +3.7%                  | Measured   |
| B2          | Back     | 0.85              | 0.0110          | C, 1.3 in away       | +15%                   | Calculated |

Table 13. CN-12, whole-coupon results

Calculated values are blister height plus oxide film (0.0006 in), divided by the 1999 average thickness. The same calculation for F1 gives +12%, in agreement with the micrometer. AC-3 applies to template positions only, so F2, F3 and B2 are not tested by it.

The blisters cover 6% of the front face and 2% of the back face. The jacket was slightly bowed opposite F2. Blister heights were mapped before drying and the micrometer reading on F1 was taken after it. They agree, so drying did not change the blister.

| **Property**                         | **1999** | **2025** | **Change** |
|--------------------------------------|----------|----------|------------|
| Length (in)                          | 7.999    | 8.001    | +0.002     |
| Width (in)                           | 6.003    | 6.004    | +0.001     |
| Dry weight, before cleaning (g)      | 147.31   | 147.73   | +0.42      |
| Apparent density (g/cm³)             | 2.487    | 2.405    | −3.3%      |
| Dry weight, after cleaning (g)       | 147.31   | 146.231  | −1.079     |
| Net weight loss, blank corrected (g) | \-       | 1.038    | \-         |
| Average metal loss per surface (mil) | \-       | 0.238    | \-         |
| Average corrosion rate (mil/yr)      | \-       | 0.0091   | \-         |

Table 14. Uncertainty of a coupon position, areal density about 0.0224 g/cm²

(picture: Blister map of coupon CN-09, front and back faces: F1 at position B, F2 the largest between C and D, F3 near the right edge, B1 at position D and B2 above C on the back.)

Figure 2. Blister map, CN-09

##### 4.3 CN-12 (archive)

CN-12 has its mill finish, as new, and no blisters. It is the check on the 2025 measurements: material that has not been in the pool should give its 1999 values, and it does.

| **Position** | **Areal density 1999 (g/cm²)** | **Areal density 2025 (g/cm²)** | **Change** | **2025 less U (g/cm²)** | **Thickness 1999 (in)** | **Thickness 2025 (in)** | **Change** | **Blister at position** |
|--------------|--------------------------------|--------------------------------|------------|-------------------------|-------------------------|-------------------------|------------|-------------------------|
| A            | 0.0223                         | 0.02234                        | +0.2%      | 0.0221                  | 0.0750                  | 0.0750                  | 0.0%       | None                    |
| B            | 0.0226                         | 0.02257                        | −0.1%      | 0.0223                  | 0.0753                  | 0.0753                  | 0.0%       | None                    |
| C            | 0.0229                         | 0.02298                        | +0.3%      | 0.0227                  | 0.0756                  | 0.0757                  | +0.1%      | None                    |
| D            | 0.0224                         | 0.02240                        | 0.0%       | 0.0221                  | 0.0752                  | 0.0752                  | 0.0%       | None                    |
| E            | 0.0225                         | 0.02243                        | −0.3%      | 0.0221                  | 0.0751                  | 0.0751                  | 0.0%       | None                    |
| **Avg.**     | 0.02254                        | 0.02254                        | 0.0%       | \-                      | 0.0752                  | 0.0753                  | 0.0%       | \-                      |

Table 15. Surveillance results to date, all coupons in the pool from 15 June 1999

U is 0.0003 g/cm² at every position and for the average. Thickness readings are good to ± 0.0001 in (2025) and ± 0.0002 in (1999).

| **Property**                    | **1999** | **2025** | **Change** |
|---------------------------------|----------|----------|------------|
| Length (in)                     | 8.004    | 8.004    | 0.000      |
| Width (in)                      | 6.001    | 6.001    | 0.000      |
| Dry weight, before cleaning (g) | 147.16   | 147.15   | −0.01      |
| Apparent density (g/cm³)        | 2.485    | 2.484    | 0.0%       |

Table 16. Recommendations

#### 5 Areal Density Calibration and Uncertainty

##### 5.1 Background and normalization

Background was counted three times with the B₄C beam stop in. The pooled rate is 5.80 counts/s. It was multiplied by live time and subtracted from every open-beam, standard and coupon run. Background is 1.0% of the gross count for the thickest standard and 0.4% for the coupons. Leaving it out would move the coupon averages by less than 0.05%, because standards and coupons are affected alike. The counts in the beam log are already corrected for dead time, and no second correction was made.

Each net count was divided by the beam monitor count to give R, and R by the mean open-beam value to give the transmission T. The fit uses L = ln T. The open-beam value is common to standards and coupons, so it cancels from the results.

Run 21 (CN-09, position D) was aborted at 84 s because the sample holder was not latched. It was repeated as run 22 and is excluded.

##### 5.2 Calibration curve

Five standards were run three times each over the two days. A least-squares quadratic was fitted to the 15 points:

x = c₀ + c₁L + c₂L²

where x is B-10 areal density in g/cm², c₀ = 8.96434 x 10⁻⁴, c₁ = −4.24759 x 10⁻³ and c₂ = 5.80884 x 10⁻⁴. The residual standard deviation is 0.000043 g/cm² (0.2% at the coupon values) and the largest residual is 0.4%.

A straight line does not describe the data. It leaves residuals from −4.6% to +2.4% in a clear pattern (Figure 3) and would read archive coupon CN-12 1.7% above its 1999 value. The quadratic returns CN-12 to its 1999 average within 0.02%. Open beam is not used as a zero point, because the aluminum and carbon in the plate also take neutrons out of the beam.

(picture: Calibration curve of areal density against ln T with standards and coupon positions, and residuals for the quadratic and straight-line fits.)

Figure 3. Calibration curve and residuals. The shaded band is the range of the coupon readings

##### 5.3 Uncertainty

| **Source**      | **1 sigma (g/cm²)** | **1 sigma (%)** | **Treatment**                                                                         |
|-----------------|---------------------|-----------------|---------------------------------------------------------------------------------------|
| Counting        | 0.000011            | 0.05            | Sample, background and monitor counts, two runs averaged                              |
| Standards       | 0.000134            | 0.60            | Certificate value. Taken as common to all five standards, so not reduced by averaging |
| Calibration fit | 0.000043            | 0.19            | Residual standard deviation, not reduced by averaging                                 |
| **Combined**    | 0.000141            | 0.63            | Root sum of squares                                                                   |
| **U, k = 2**    | 0.00028             | 1.3             | 0.0003 g/cm² at all positions                                                         |

Values are for CN-09, position A.

The standards term controls the result. Because it is common to all positions, averaging five positions does not reduce it, and U is 0.0003 g/cm² for the coupon average as well. The two days agree to within 0.3% at every position, close to what counting alone predicts, so no separate day-to-day term is needed.

The uncertainty of a change from 1999 combines this with the 0.0003 g/cm² (2 sigma) stated in the 1999 records. It is 1.8% for the coupon averages.

#### 6 Comparison with Earlier Coupons

|                                                     | **CN-01**   | **CN-03**   | **CN-04**  | **CN-05**   | **CN-06**  | **CN-09**  |
|-----------------------------------------------------|-------------|-------------|------------|-------------|------------|------------|
| **Withdrawn**                                       | 14 Sep 2004 | 22 Sep 2009 | 7 Oct 2014 | 17 Sep 2019 | 9 Sep 2025 | 9 Sep 2025 |
| **Time in pool (years)**                            | 5.3         | 10.3        | 15.3       | 20.3        | 26.2       | 26.2       |
| **Gamma dose (rad)**                                | 0.9E10      | 1.6E10      | 2.2E10     | 2.6E10      | 2.9E10     | 3.1E10     |
| **Average areal density, 1999 (g/cm²)**             | 0.0224      | 0.0226      | 0.0223     | 0.0225      | 0.0225     | 0.0224     |
| **Average areal density, as tested (g/cm²)**        | 0.0223      | 0.0227      | 0.0222     | 0.0224      | 0.0224     | 0.0222     |
| **Change in areal density**                         | −0.4%       | +0.4%       | −0.4%      | −0.4%       | −0.3%      | −0.6%      |
| **U of as-tested value, k = 2 (g/cm²)**             | 0.0005      | 0.0004      | 0.0003     | 0.0003      | 0.0003     | 0.0003     |
| **Largest thickness change at a template position** | +0.5%       | +0.9%       | +2.1%      | +4.6%       | +2.4%      | **+12.2%** |
| **Change in apparent density**                      | −0.3%       | −0.5%       | −0.8%      | −1.7%       | −0.9%      | −3.3%      |
| **Net weight loss after cleaning (g)**              | 0.58        | 0.69        | 0.76       | 0.83        | 0.89       | 1.04       |
| **Average corrosion rate (mil/yr)**                 | 0.0253      | 0.0154      | 0.0114     | 0.0094      | 0.0078     | 0.0091     |
| **Number of blisters**                              | 0           | 0           | 1          | 3           | 2          | 5          |
| **Largest blister height (in)**                     | \-          | \-          | 0.0016     | 0.0062      | 0.0040     | 0.0240     |

CN-01 to CN-05 from KB-R-19-014, Table 6-1 (gamma dose from CN-TS-SFP-044). CN-01 and CN-03 were tested by a previous supplier. The earlier corrosion rates reproduce to 0.0001 mil/yr from their weight losses with the formula used here, so the rates are on one basis. Changes for CN-06 and CN-09 are from unrounded values.

**Areal density.** No coupon in 26 years has changed by more than its measurement uncertainty. The six changes run from −0.6% to +0.4%. CN-09 is the lowest of them, but its difference from zero is about a third of its uncertainty.

**Thickness and blisters.** There were no blisters in 2004 or 2009, one in 2014, three in 2019, and two and five in 2025. The largest height found went from 0.0016 in to 0.0062 in to 0.0240 in over the last three withdrawals, about four times higher each time. These are different coupons, so this is not the growth of one blister. CN-06 shows how far coupons differ: after the same 26.2 years its largest blister is lower than that on CN-05.

**The template misses the largest blisters.** On CN-05, CN-06 and CN-09 the highest blister was away from positions A to E. The template readings alone understate the blistering on all three.

**Corrosion rate.** The average rate keeps falling as time in the pool increases. Total metal loss still rises slowly: about 0.19 mil on CN-05, 0.20 mil on CN-06 and 0.24 mil on CN-09.

(picture: Areal density against time in pool, all coupons near 0.0224 with no trend; and largest template thickness increase against time, with CN-09 above the 10 percent limit.)

Figure 4. Areal density and thickness against time in the pool. In the left plot CN-06 and CN-09 are drawn apart for clarity. Both were in the pool for 26.2 years

(picture: Average corrosion rate falling with time in pool; and largest blister height rising to 0.024 inch on CN-09.)

Figure 5. Average corrosion rate and largest blister height against time in the pool

#### 7 Discussion

##### 7.1 Condition of the material

**Boron.** The neutron absorber is intact in both coupons. Four of the ten beam positions on the pool coupons were partly over a blister, which covered 12% to 81% of the beam spot (C on CN-06; B, C and D on CN-09). Their changes, −0.5% to −1.0%, are in the same range as the six clear positions, −1.1% to +0.1%. A blister lifts the cladding. It does not remove boron from the beam path. The beam did not cover the center of F2 or B2, so there is no areal density reading there.

**Corrosion.** Average metal loss is about 2% of the 0.010 in cladding thickness on both coupons. There are no pits, and the cladding is not cracked over any blister on CN-09. The June 2012 chemistry excursion left no visible effect. After cleaning, the coupons were oven dried overnight only, against 96 h before it. Any water left inside would make the rates read low, by about 0.0009 mil/yr for each 0.1 g. The rate has no numerical limit, and an error of this kind would not affect AC-1, AC-2 or AC-3.

**Blisters.** Blistering is the active form of degradation. The coupons gave up 3.8 g (CN-06) and 5.9 g (CN-09) of water on drying, and the archive coupon 0.01 g, so pool water gets into the plate. This fits the usual explanation: water enters at the exposed core edges and reacts with the aluminum inside, and the hydrogen formed lifts the cladding. We did not open a blister or sample its contents, so this is our interpretation and not a test result.

CN-09 had slightly more gamma dose than CN-06 (3.1E10 against 2.9E10 rad) and came from a different plate. Two coupons are not enough to say whether dose, plate or chance explains the difference between them.

##### 7.2 What this means for the racks

The coupons come from the same production lot as the panels and have been in the same water since the racks were installed. They are evidence of what can happen to the panels. They are not a count of what has happened. Blister size varies so much between coupons that CN-09 should not be taken as the worst case in the racks.

**Both regions, boron content.** The criticality analysis of record models every panel at 0.0200 g/cm². The coupons support that value: the lowest reading, with its uncertainty taken off, is 0.0216 g/cm². These results give no reason to question the areal density assumed for either region.

**Both regions, panel thickness.** The analysis also assumes nominal panel thickness (0.075 in) and no blisters. CN-09 does not support that assumption.

**Region 1 (256 cells, flux trap).** This is where blisters matter most. The two panels between adjacent cells rely on the 1.15 in water gap to slow neutrons so that the boron can absorb them. A blister that displaces water from the gap makes the panels less effective, which acts to raise k_(eff). F2 is 0.0240 in high, 2.1% of the gap, or 4.2% if an equal blister stood opposite it. That is the peak. Spread over the whole coupon face, the blisters on CN-09 amount to about 0.0007 in. The analysis of record leaves 0.0082 between its maximum k_(eff) (0.9418) and the 0.95 limit. We have not calculated a change in k_(eff), and the figures here should not be read as showing that the margin is enough or that it is not. The Owner’s evaluation has to answer that.

**Region 2 (1,104 cells, egg-crate).** There is a single panel between cells and no water gap, so the flux-trap effect does not arise. The absorber content, which has not changed, is what matters most. We expect the effect of blisters on reactivity to be much smaller than in Region 1, but this too is for the Owner’s evaluation, and the analysis margin there is 0.0104. The more direct concern is mechanical. With no gap to grow into, a blister pushes on the sheathing, as F2 appears to have pushed on the coupon jacket. That could reduce cell clearance and cause fuel assemblies to drag.

#### 8 Conclusions and Recommendations

##### 8.1 Conclusions

1\. CN-06 meets AC-1, AC-2 and AC-3.

2\. CN-09 meets AC-1 and AC-2. It does not meet AC-3: the thickness increase at position B is 12.2% against a limit of 10%.

3\. No loss of B-10 was found in either coupon, within the uncertainty of the measurement. The 0.0200 g/cm² used in the criticality analysis is supported for both regions.

4\. CN-09 has a larger blister, F2, that AC-3 does not test. Its local thickness increase is about 33% by calculation.

5\. The largest blister found has been about four times higher at each of the last two withdrawals, and blistering varies widely between coupons. The data does not support a growth rate or an upper limit for the rack panels.

6\. General corrosion is slow and is not a concern on this evidence.

7\. The coupon data does not show that the analysis of record bounds the blistering. The question is open for Region 1 and needs an evaluation by the Owner.

##### 8.2 Recommendations

| **No.** | **Recommendation**                                                                                                                     | **Reason**                                                                                                                                                                                    |
|---------|----------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1       | **Enter the CN-09 AC-3 result in the Corrective Action Program**, with blisters F2 and B2 in the same entry.                           | F2 and B2 are higher than the blister that failed the criterion, and the criterion does not see them.                                                                                         |
| 2       | **Region 1: evaluate the effect of blisters on reactivity**, including blisters larger than F2. Table A-6 gives the dimensions.        | The analysis of record does not model blisters. CN-09 cannot be taken as the worst case.                                                                                                      |
| 3       | **Region 2: check for sheathing bulges and loss of cell clearance**, starting with fuel handling load records and cells known to drag. | No gap for blisters to grow into. The CN-09 jacket was bowed opposite F2.                                                                                                                     |
| 4       | **Withdraw CN-10 and CN-11 next, by 30 September 2028.** Do not wait for the LR-41 limit of 10 years, which falls on 9 September 2035. | Largest blister height rose about four times in each of the last two intervals (5 and 6 years). Three years is half the last interval. Two coupons are needed because coupons differ so much. |
| 5       | **Apply AC-3 to the highest point on each coupon**, as well as to the five positions, from the next withdrawal.                        | The template missed the highest blister on CN-05, CN-06 and CN-09.                                                                                                                            |
| 6       | **Before CN-09 is returned, decide on two further tests:** areal density at the centers of F2 and B2, and a section through F2.        | These would confirm the boron under the largest blisters and show how the cladding has separated. Sectioning destroys the coupon.                                                             |
| 7       | **Check which rack panels and remaining coupons came from plate 0417-31.**                                                             | If plate matters, this tells the Owner where to look first.                                                                                                                                   |
| 8       | **Keep CN-12 in dry storage, uncleaned, and send it with the next coupons.**                                                           | It showed that the 1999 and 2025 measurements agree.                                                                                                                                          |

**On the choice of coupon.** CN-02, CN-07, CN-08, CN-10 and CN-11 remain in the pool and all went in on the same day. We have no dose or plate record for them, so nothing we hold favors one over another. If the Owner’s records show that one has more than 3.1E10 rad, or came from plate 0417-31, take that one in place of CN-10 or CN-11. Three coupons would remain after this withdrawal. The 2028 date is our judgment from the trend. It is not a calculated limit, and the Region 1 evaluation may call for an earlier one.

#### 9 References

1\. CN-TS-SFP-044, Rev. 2, Testing and Reporting of Spent Fuel Pool Neutron Absorber Surveillance Coupons, Carver Neck Nuclear, LLC, August 2025.

2\. Coupon Pre-Characterization Records CN-06, CN-09 and CN-12, lot R9-0417, Great Bend Cermet Products, Inc., 12 April 1999.

3\. KB-R-19-014, Rev. 0, sections 6 and 7, Kettle Brook Nuclear Testing LLC, 12 December 2019.


… (the rest is in the original file)
