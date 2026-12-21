# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## WW17\_20260211\_RS-204F.xlsx

[Open the file](output/WW17_20260211_RS-204F.xlsx) · Excel workbook, 14 KB

**Sheet: Scene**

| Correction sheet: scene |   |
|---|---|
| Cache Slough Foods, Inc. · Imagery Services · RS-204F rev 6 · Fill in the yellow cells |   |
| Field | WW-17, Zamora Ranch, Yolo County |
| Job no. | IS-26-0038 |
| Flight date | 2026-02-11 |
| Frame and time (PST) | Line 02, frame 0142, 11:48:07 PST |
| Camera s/n | 0317 (MX5 five-band) |
| Calibration certificate and date | PO-25-1184, 21 October 2025 |
| Product file name | WW17\_20260211\_SR\_v1.tif |
| Coordinate system | NAD83(2011) / UTM zone 10N, EPSG:6339 |
| Grid upper left E, N (m) | E 597,080.0   N 4,292,770.0 |
| Columns x rows, pixel size | 440 x 330, 1.0 m |
| Corrected by | Willie Patterson |
| Date corrected | 2026-02-12 |
| Meets all RS-204 limits (Y/N) | Y |
| Released by (supervisor) |   |
| Remarks (points or tarps left out and why, limits missed, anything the user of the image should know) |   |
| 1. G06 left out of the fit. The wind moved the vinyl off its nail (field sheet). In the frame it sits 2.9 m NE of the nail (2.0 m E, 2.2 m N). With it in, control RMSE is 0.81 m and fails the 0.50 m limit. The other 8 control points were used.<br>2. T48 left out in Green only. All 32 sampled pixels … |   |

**Sheet: Radiometric**

| Correction sheet: radiometric |   |   |   |   |   |
|---|---|---|---|---|---|
| Cache Slough Foods, Inc. · Imagery Services · RS-204F rev 6 · Fill in the yellow cells |   |   |   |   |   |
| Camera settings and clipped pixels |   |   |   |   |   |
| Band | Dark level (DN) | Gain | Exposure (ms) | Pixels at 4095 in raw frame |   |
| Blue | 66.1 | 1 | 0.62 | 75 |   |
| Green | 64.8 | 1 | 0.58 | 571 |   |
| Red | 65.3 | 1 | 0.5 | 96 |   |
| RedEdge | 71.9 | 2 | 0.42 | 100 |   |
| NIR | 64.4 | 1 | 0.4 | 6 |   |
| Tarps |   |   |   |   |   |
| Band | Tarp | Pixels sampled | Mean radiance (W m⁻² sr⁻¹ µm⁻¹) | Field reflectance, band-weighted | Used in fit (Y/N) |
| Blue | T04 | 32 | 20.988 | 0.0418 | Y |
| Blue | T12 | 31 | 42.14 | 0.1197 | Y |
| Blue | T24 | 32 | 72.9232 | 0.2347 | Y |
| Blue | T48 | 32 | 137.271 | 0.4697 | Y |
| Green | T04 | 32 | 17.2574 | 0.0431 | Y |
| Green | T12 | 31 | 37.0023 | 0.1185 | Y |
| Green | T24 | 32 | 67.1091 | 0.2343 | Y |
| Green | T48 | 32 | 123.44 | 0.4722 | N |
| Red | T04 | 32 | 13.3578 | 0.0445 | Y |
| Red | T12 | 31 | 30.4695 | 0.1212 | Y |
| Red | T24 | 32 | 55.8585 | 0.2325 | Y |
| Red | T48 | 32 | 109.552 | 0.4697 | Y |
| RedEdge | T04 | 32 | 11.1487 | 0.0454 | Y |
| RedEdge | T12 | 31 | 25.9773 | 0.1232 | Y |
| RedEdge | T24 | 32 | 47.6878 | 0.2369 | Y |
| RedEdge | T48 | 32 | 92.9729 | 0.4714 | Y |
| NIR | T04 | 32 | 8.889 | 0.0494 | Y |
| NIR | T12 | 31 | 20.3997 | 0.125 | Y |
| NIR | T24 | 32 | 38.4314 | 0.2418 | Y |
| NIR | T48 | 32 | 74.6063 | 0.4752 | Y |
| Empirical line: reflectance = gain x radiance + offset |   |   |   |   |   |
| Band | Gain | Offset | R² | Tarps used | Path radiance (−offset/gain) |
| Blue | 0.0037 | -0.035 | 1 | T04, T12, T24, T48 | 9.5121 |
| Green | 0.0038 | -0.0232 | 1 | T04, T12, T24 | 6.0529 |
| Red | 0.0044 | -0.014 | 1 | T04, T12, T24, T48 | 3.1774 |
| RedEdge | 0.0052 | -0.0121 | 1 | T04, T12, T24, T48 | 2.3252 |
| NIR | 0.0065 | -0.0075 | 1 | T04, T12, T24, T48 | 1.1606 |

**Sheet: Geometric**

| Correction sheet: geometric |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Cache Slough Foods, Inc. · Imagery Services · RS-204F rev 6 · Fill in the yellow cells |   |   |   |   |   |   |   |
| Point | Role | Image col | Image row | Residual E (m) | Residual N (m) | Residual, radial (m) | Used in fit (Y/N) |
| G01 | Control | 27.71 | 27.26 | -0.0412 | -0.0315 | 0.0518 | Y |
| G02 | Control | 260.37 | 15.21 | 0.0388 | -0.0879 | 0.0961 | Y |
| G03 | Control | 513.61 | 33.25 | -0.0044 | 0.0632 | 0.0633 | Y |
| G04 | Control | 18.61 | 229.85 | -0.0416 | 0.2285 | 0.2323 | Y |
| G05 | Control | 280.96 | 212.18 | 0.0416 | -0.0868 | 0.0962 | Y |
| G06 | Control | 520.53 | 199.04 | 1.9619 | 2.1553 | 2.9145 | N |
| G07 | Control | 28.56 | 410.71 | 0.0981 | -0.1526 | 0.1814 | Y |
| G08 | Control | 273.68 | 421.71 | -0.1086 | 0.0781 | 0.1337 | Y |
| G09 | Control | 523.05 | 412.47 | 0.0172 | -0.011 | 0.0205 | Y |
| C01 | Check | 137.18 | 133.98 | -0.1416 | -0.0454 | 0.1487 | N |
| C02 | Check | 397.21 | 90.5 | 0.2364 | 0.0602 | 0.244 | N |
| C03 | Check | 145.15 | 299.79 | 0.0212 | -0.0314 | 0.0379 | N |
| C04 | Check | 421.76 | 265.77 | 0.0249 | 0.2186 | 0.22 | N |
| Model used |   |   | Projective (8-parameter) |   |   |   |   |
| Control points in fit |   |   | 8 |   |   |   |   |
| Control RMSE, radial (m) |   |   | 0.1276 |   |   |   |   |
| Check RMSE, radial (m) |   |   | 0.1813 |   |   |   |   |
| Largest check residual (m) |   |   | 0.244 |   |   |   |   |
| Resampling |   |   | Once, bilinear, from the reflectance image |   |   |   |   |
| Residual = position from the model minus surveyed position. Radial RMSE = square root of the mean of (E² + N²). |   |   |   |   |   |   |   |

**Sheet: Reflectance check**

| Correction sheet: reflectance check |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Cache Slough Foods, Inc. · Imagery Services · RS-204F rev 6 · Fill in the yellow cells |   |   |   |   |   |   |
| Site | Band | Field reflectance, band-weighted | Image reflectance, 5 x 5 mean | Difference (image − field) | Limit (±) | Within limit (Y/N) |
| V1 | Blue | 0.18 | 0.1725 | -0.0075 | 0.018 | Y |
| V1 | Green | 0.2065 | 0.1985 | -0.008 | 0.0206 | Y |
| V1 | Red | 0.2442 | 0.2343 | -0.0098 | 0.0244 | Y |
| V1 | RedEdge | 0.2558 | 0.2464 | -0.0093 | 0.0256 | Y |
| V1 | NIR | 0.2733 | 0.2617 | -0.0116 | 0.0273 | Y |
| V2 | Blue | 0.0798 | 0.0812 | 0.0015 | 0.015 | Y |
| V2 | Green | 0.1076 | 0.1094 | 0.0018 | 0.015 | Y |
| V2 | Red | 0.1597 | 0.1624 | 0.0027 | 0.016 | Y |
| V2 | RedEdge | 0.1797 | 0.1824 | 0.0027 | 0.018 | Y |
| V2 | NIR | 0.2116 | 0.2138 | 0.0022 | 0.0212 | Y |
| V3 | Blue | 0.0406 | 0.0419 | 0.0013 | 0.015 | Y |
| V3 | Green | 0.0759 | 0.0793 | 0.0034 | 0.015 | Y |
| V3 | Red | 0.0667 | 0.0693 | 0.0026 | 0.015 | Y |
| V3 | RedEdge | 0.1768 | 0.1835 | 0.0066 | 0.0177 | Y |
| V3 | NIR | 0.3483 | 0.3608 | 0.0125 | 0.0348 | Y |

## WW17\_20260211\_SR\_v1.tif

[Open the file](output/WW17_20260211_SR_v1.tif) · picture, 1.4 MB

This file could not be turned into text (1,423 KB).
