# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## EastFarm\_Basemap.pgw

[Open the file](inputs/EastFarm_Basemap.pgw) · PGW file, 1 KB

```
5.0
0.0
0.0
-5.0
964502.5
7265497.5
```

## EastFarm\_Basemap.png

[Open the file](inputs/EastFarm_Basemap.png) · picture, 155 KB

Picture, 2000 x 2000 pixels (155 KB).

## EastFarm\_GW\_Database.xlsx

[Open the file](inputs/EastFarm_GW_Database.xlsx) · Excel workbook, 69 KB

**Sheet: Read me**

| East Farm groundwater database |   |
|---|---|
| Owner | Environmental Dept, Lubbock complex. Kept by N. Fields |
| Last loaded | 07/09/2026 (2026 Q2) |
| Next load | 2026 Q3: lab report 26091187 and the September gauging sheet, not loaded yet |
| Results | One row per sample per analyte. Sample type N = normal, FD = field duplicate (parent well in the next column). U = not detected at the RL, J = estimated, below the RL. |
| 2021 data | High Plains Testing (HPT) ran the samples through Dec 2021. They zero-padded the IDs (MW-04 is MW-4) and reported nitrate as NO3, not as N. Left the way they sent it. South Plains Analytical (SPAL) from Mar 2022 on reports as N. |
| Water levels | Depth to water is feet below top of casing (TOC). Elevation = TOC minus depth to water. Gauged the day before sampling starts. Domestic wells have sealed wellheads and are not gauged. |
| MW-3 | Dry in Sept and Dec 2025. Plugged and replaced by MW-3R, 25 ft east and about 30 ft deeper. First MW-3R sample Mar 2026. |
| DW-1 | No sample Dec 2023, owner away and the gate was locked. |
| Coordinates | NAD83 State Plane, Texas North Central, US survey feet. Elevations NAVD88. |

**Sheet: Wells**

| Well | Easting (ft) | Northing (ft) | TOC elev (ft) | Ground elev (ft) | Total depth (ft below TOC) | Screen (ft bgs) | Installed | Position | Status | Owner |
|---|---|---|---|---|---|---|---|---|---|---|
| MW-1 | 966150 | 7264150 | 3126.42 | 3123.9 | 72 | 39-69 | 2004-05-11 | Upgradient (NW corner) | Active | Company |
| MW-2 | 968660 | 7261600 | 3121.87 | 3119.4 | 70 | 37-67 | 2004-05-12 | Center of section, downgradient of P1 | Active | Company |
| MW-3 | 968450 | 7258860 | 3117.95 | 3115.5 | 50.6 | 28-48 | 2004-05-12 | South line, downgradient of P3 | Plugged 12/17/2025 (went dry; replaced by MW-3R) | Company |
| MW-3R | 968475 | 7258855 | 3118.31 | 3115.6 | 80 | 47-77 | 2025-12-18 | South line, replaces MW-3 | Active | Company |
| MW-4 | 971420 | 7261500 | 3117.26 | 3114.7 | 70 | 37-67 | 2004-05-13 | East line, downgradient of P2 | Active | Company |
| MW-5 | 971440 | 7262480 | 3119.08 | 3116.6 | 70 | 37-67 | 2012-08-21 | East line, side/downgradient of P2 | Active | Company |
| MW-6 | 971400 | 7258900 | 3113.74 | 3111.3 | 70 | 37-67 | 2012-08-22 | SE corner, downgradient of P4 | Active | Company |
| MW-7 | 970120 | 7258850 | 3115.66 | 3113.2 | 70 | 37-67 | 2012-08-22 | South line, downgradient of P4 | Active | Company |
| DW-1 | 973050 | 7260150 |   | 3110 | 165 | unknown | pre-1985 | Domestic well off site, SE | Active | S. Wheeler |
| DW-2 | 971150 | 7256650 |   | 3109 | 180 | 120-180 | 1994 | Domestic well off site, S | Active | C. Fontenot |

**Sheet: Results**

| Sample ID | Type | Parent | Sample date | Quarter | Analyte | Result | Qual | RL | Units | Method | Lab |
|---|---|---|---|---|---|---|---|---|---|---|---|
| MW-01 | N |   | 2021-03-16 | 2021 Q1 | Nitrate as NO3 | 23.1 |   | 0.2 | mg/L | EPA 300.0 | HPT |
| MW-01 | N |   | 2021-03-16 | 2021 Q1 | Chloride | 41.1 |   | 1 | mg/L | EPA 300.0 | HPT |
| MW-01 | N |   | 2021-03-16 | 2021 Q1 | Sulfate | 77.8 |   | 1 | mg/L | EPA 300.0 | HPT |
| MW-01 | N |   | 2021-03-16 | 2021 Q1 | Total Dissolved Solids | 476 |   | 10 | mg/L | SM 2540C | HPT |
| MW-01 | N |   | 2021-03-16 | 2021 Q1 | Ammonia as N | 0.028 | J | 0.05 | mg/L | EPA 350.1 | HPT |
| MW-02 | N |   | 2021-03-16 | 2021 Q1 | Nitrate as NO3 | 34.6 |   | 0.2 | mg/L | EPA 300.0 | HPT |
| MW-02 | N |   | 2021-03-16 | 2021 Q1 | Chloride | 119 |   | 1 | mg/L | EPA 300.0 | HPT |
| MW-02 | N |   | 2021-03-16 | 2021 Q1 | Sulfate | 109 |   | 1 | mg/L | EPA 300.0 | HPT |
| MW-02 | N |   | 2021-03-16 | 2021 Q1 | Total Dissolved Solids | 640 |   | 10 | mg/L | SM 2540C | HPT |
| MW-02 | N |   | 2021-03-16 | 2021 Q1 | Ammonia as N |   | U | 0.05 | mg/L | EPA 350.1 | HPT |
| MW-03 | N |   | 2021-03-16 | 2021 Q1 | Nitrate as NO3 | 28.4 |   | 0.2 | mg/L | EPA 300.0 | HPT |
| MW-03 | N |   | 2021-03-16 | 2021 Q1 | Chloride | 97 |   | 1 | mg/L | EPA 300.0 | HPT |
| MW-03 | N |   | 2021-03-16 | 2021 Q1 | Sulfate | 103 |   | 1 | mg/L | EPA 300.0 | HPT |
| MW-03 | N |   | 2021-03-16 | 2021 Q1 | Total Dissolved Solids | 580 |   | 10 | mg/L | SM 2540C | HPT |
| MW-03 | N |   | 2021-03-16 | 2021 Q1 | Ammonia as N |   | U | 0.05 | mg/L | EPA 350.1 | HPT |
| MW-04 | N |   | 2021-03-16 | 2021 Q1 | Nitrate as NO3 | 52.5 |   | 0.2 | mg/L | EPA 300.0 | HPT |
| MW-04 | N |   | 2021-03-16 | 2021 Q1 | Chloride | 201 |   | 1 | mg/L | EPA 300.0 | HPT |
| MW-04 | N |   | 2021-03-16 | 2021 Q1 | Sulfate | 140 |   | 1 | mg/L | EPA 300.0 | HPT |
| MW-04 | N |   | 2021-03-16 | 2021 Q1 | Total Dissolved Solids | 822 |   | 10 | mg/L | SM 2540C | HPT |
| MW-04 | N |   | 2021-03-16 | 2021 Q1 | Ammonia as N | 0.101 |   | 0.05 | mg/L | EPA 350.1 | HPT |
| MW-05 | N |   | 2021-03-17 | 2021 Q1 | Nitrate as NO3 | 39.9 |   | 0.2 | mg/L | EPA 300.0 | HPT |
| MW-05 | N |   | 2021-03-17 | 2021 Q1 | Chloride | 139 |   | 1 | mg/L | EPA 300.0 | HPT |
| MW-05 | N |   | 2021-03-17 | 2021 Q1 | Sulfate | 122 |   | 1 | mg/L | EPA 300.0 | HPT |
| MW-05 | N |   | 2021-03-17 | 2021 Q1 | Total Dissolved Solids | 682 |   | 10 | mg/L | SM 2540C | HPT |
| MW-05 | N |   | 2021-03-17 | 2021 Q1 | Ammonia as N | 0.045 | J | 0.05 | mg/L | EPA 350.1 | HPT |
| MW-06 | N |   | 2021-03-17 | 2021 Q1 | Nitrate as NO3 | 26.7 |   | 0.2 | mg/L | EPA 300.0 | HPT |
| MW-06 | N |   | 2021-03-17 | 2021 Q1 | Chloride | 64 |   | 1 | mg/L | EPA 300.0 | HPT |
| MW-06 | N |   | 2021-03-17 | 2021 Q1 | Sulfate | 86.6 |   | 1 | mg/L | EPA 300.0 | HPT |
| MW-06 | N |   | 2021-03-17 | 2021 Q1 | Total Dissolved Solids | 508 |   | 10 | mg/L | SM 2540C | HPT |
| MW-06 | N |   | 2021-03-17 | 2021 Q1 | Ammonia as N | 0.05 | J | 0.05 | mg/L | EPA 350.1 | HPT |
| MW-07 | N |   | 2021-03-17 | 2021 Q1 | Nitrate as NO3 | 29.8 |   | 0.2 | mg/L | EPA 300.0 | HPT |
| MW-07 | N |   | 2021-03-17 | 2021 Q1 | Chloride | 81.4 |   | 1 | mg/L | EPA 300.0 | HPT |
| MW-07 | N |   | 2021-03-17 | 2021 Q1 | Sulfate | 94.4 |   | 1 | mg/L | EPA 300.0 | HPT |
| MW-07 | N |   | 2021-03-17 | 2021 Q1 | Total Dissolved Solids | 550 |   | 10 | mg/L | SM 2540C | HPT |
| MW-07 | N |   | 2021-03-17 | 2021 Q1 | Ammonia as N | 0.037 | J | 0.05 | mg/L | EPA 350.1 | HPT |
| DW-01 | N |   | 2021-03-17 | 2021 Q1 | Nitrate as NO3 | 30.3 |   | 0.2 | mg/L | EPA 300.0 | HPT |
| DW-01 | N |   | 2021-03-17 | 2021 Q1 | Chloride | 69.9 |   | 1 | mg/L | EPA 300.0 | HPT |
| DW-01 | N |   | 2021-03-17 | 2021 Q1 | Sulfate | 92.4 |   | 1 | mg/L | EPA 300.0 | HPT |
| DW-01 | N |   | 2021-03-17 | 2021 Q1 | Total Dissolved Solids | 530 |   | 10 | mg/L | SM 2540C | HPT |
| DW-01 | N |   | 2021-03-17 | 2021 Q1 | Ammonia as N | 0.041 | J | 0.05 | mg/L | EPA 350.1 | HPT |
| DW-02 | N |   | 2021-03-17 | 2021 Q1 | Nitrate as NO3 | 23.6 |   | 0.2 | mg/L | EPA 300.0 | HPT |
| DW-02 | N |   | 2021-03-17 | 2021 Q1 | Chloride | 50.2 |   | 1 | mg/L | EPA 300.0 | HPT |
| DW-02 | N |   | 2021-03-17 | 2021 Q1 | Sulfate | 80.3 |   | 1 | mg/L | EPA 300.0 | HPT |
| DW-02 | N |   | 2021-03-17 | 2021 Q1 | Total Dissolved Solids | 480 |   | 10 | mg/L | SM 2540C | HPT |
| DW-02 | N |   | 2021-03-17 | 2021 Q1 | Ammonia as N | 0.04 | J | 0.05 | mg/L | EPA 350.1 | HPT |
| DUP-1 | FD | MW-04 | 2021-03-16 | 2021 Q1 | Nitrate as NO3 | 52.5 |   | 0.2 | mg/L | EPA 300.0 | HPT |
| DUP-1 | FD | MW-04 | 2021-03-16 | 2021 Q1 | Chloride | 197 |   | 1 | mg/L | EPA 300.0 | HPT |
| DUP-1 | FD | MW-04 | 2021-03-16 | 2021 Q1 | Sulfate | 143 |   | 1 | mg/L | EPA 300.0 | HPT |
| DUP-1 | FD | MW-04 | 2021-03-16 | 2021 Q1 | Total Dissolved Solids | 826 |   | 10 | mg/L | SM 2540C | HPT |
| DUP-1 | FD | MW-04 | 2021-03-16 | 2021 Q1 | Ammonia as N | 0.103 |   | 0.05 | mg/L | EPA 350.1 | HPT |
| MW-01 | N |   | 2021-06-15 | 2021 Q2 | Nitrate as NO3 | 23.5 |   | 0.2 | mg/L | EPA 300.0 | HPT |
| MW-01 | N |   | 2021-06-15 | 2021 Q2 | Chloride | 41.9 |   | 1 | mg/L | EPA 300.0 | HPT |
| MW-01 | N |   | 2021-06-15 | 2021 Q2 | Sulfate | 82.2 |   | 1 | mg/L | EPA 300.0 | HPT |
| MW-01 | N |   | 2021-06-15 | 2021 Q2 | Total Dissolved Solids | 468 |   | 10 | mg/L | SM 2540C | HPT |
| MW-01 | N |   | 2021-06-15 | 2021 Q2 | Ammonia as N |   | U | 0.05 | mg/L | EPA 350.1 | HPT |
| MW-02 | N |   | 2021-06-15 | 2021 Q2 | Nitrate as NO3 | 35.4 |   | 0.2 | mg/L | EPA 300.0 | HPT |
| MW-02 | N |   | 2021-06-15 | 2021 Q2 | Chloride | 121 |   | 1 | mg/L | EPA 300.0 | HPT |
| MW-02 | N |   | 2021-06-15 | 2021 Q2 | Sulfate | 111 |   | 1 | mg/L | EPA 300.0 | HPT |
| MW-02 | N |   | 2021-06-15 | 2021 Q2 | Total Dissolved Solids | 646 |   | 10 | mg/L | SM 2540C | HPT |

… (1,026 more rows in the original file)

**Sheet: Field parameters**

| Well | Date | Quarter | pH (SU) | Sp. cond. (uS/cm) | Temp (C) |
|---|---|---|---|---|---|
| MW-1 | 2021-03-16 | 2021 Q1 | 7.28 | 770 | 18.3 |
| MW-2 | 2021-03-16 | 2021 Q1 | 7.42 | 1040 | 19 |
| MW-3 | 2021-03-16 | 2021 Q1 | 7.33 | 930 | 20.1 |
| MW-4 | 2021-03-16 | 2021 Q1 | 7.14 | 1350 | 19 |
| MW-5 | 2021-03-17 | 2021 Q1 | 7.26 | 1090 | 19.4 |
| MW-6 | 2021-03-17 | 2021 Q1 | 7.34 | 830 | 18.9 |
| MW-7 | 2021-03-17 | 2021 Q1 | 7.25 | 900 | 19.4 |
| DW-1 | 2021-03-17 | 2021 Q1 | 7.42 | 840 | 19.1 |
| DW-2 | 2021-03-17 | 2021 Q1 | 7.27 | 780 | 18.9 |
| MW-1 | 2021-06-15 | 2021 Q2 | 7.31 | 760 | 20 |
| MW-2 | 2021-06-15 | 2021 Q2 | 7.38 | 1030 | 18.9 |
| MW-3 | 2021-06-15 | 2021 Q2 | 7.25 | 940 | 18.8 |
| MW-4 | 2021-06-15 | 2021 Q2 | 7.41 | 1370 | 19.5 |
| MW-5 | 2021-06-16 | 2021 Q2 | 7.36 | 1130 | 19.1 |
| MW-6 | 2021-06-16 | 2021 Q2 | 7.43 | 850 | 19.3 |
| MW-7 | 2021-06-16 | 2021 Q2 | 7.33 | 880 | 18.3 |
| DW-1 | 2021-06-16 | 2021 Q2 | 7.32 | 860 | 19.1 |
| DW-2 | 2021-06-16 | 2021 Q2 | 7.33 | 770 | 18.9 |
| MW-1 | 2021-09-14 | 2021 Q3 | 7.33 | 780 | 20.2 |
| MW-2 | 2021-09-14 | 2021 Q3 | 7.2 | 1050 | 20.3 |
| MW-3 | 2021-09-14 | 2021 Q3 | 7.24 | 940 | 20 |
| MW-4 | 2021-09-14 | 2021 Q3 | 7.47 | 1390 | 19.8 |
| MW-5 | 2021-09-15 | 2021 Q3 | 7.41 | 1130 | 19.6 |
| MW-6 | 2021-09-15 | 2021 Q3 | 7.47 | 840 | 20.2 |
| MW-7 | 2021-09-15 | 2021 Q3 | 7.45 | 900 | 19.5 |
| DW-1 | 2021-09-15 | 2021 Q3 | 7.33 | 880 | 19.9 |
| DW-2 | 2021-09-15 | 2021 Q3 | 7.4 | 810 | 19.7 |
| MW-1 | 2021-12-14 | 2021 Q4 | 7.26 | 770 | 19.5 |
| MW-2 | 2021-12-14 | 2021 Q4 | 7.35 | 1080 | 18.8 |
| MW-3 | 2021-12-14 | 2021 Q4 | 7.25 | 940 | 20.1 |
| MW-4 | 2021-12-14 | 2021 Q4 | 7.3 | 1400 | 17.9 |
| MW-5 | 2021-12-15 | 2021 Q4 | 7.25 | 1190 | 19.2 |
| MW-6 | 2021-12-15 | 2021 Q4 | 7.46 | 820 | 19.6 |
| MW-7 | 2021-12-15 | 2021 Q4 | 7.42 | 900 | 20.2 |
| DW-1 | 2021-12-15 | 2021 Q4 | 7.43 | 880 | 19.1 |
| DW-2 | 2021-12-15 | 2021 Q4 | 7.24 | 780 | 18.9 |
| MW-1 | 2022-03-15 | 2022 Q1 | 7.48 | 780 | 19.1 |
| MW-2 | 2022-03-15 | 2022 Q1 | 7.35 | 1090 | 19.1 |
| MW-3 | 2022-03-15 | 2022 Q1 | 7.33 | 950 | 20.1 |
| MW-4 | 2022-03-15 | 2022 Q1 | 7.24 | 1440 | 19.2 |
| MW-5 | 2022-03-16 | 2022 Q1 | 7.29 | 1160 | 18.3 |
| MW-6 | 2022-03-16 | 2022 Q1 | 7.32 | 840 | 19.3 |
| MW-7 | 2022-03-16 | 2022 Q1 | 7.4 | 900 | 19.4 |
| DW-1 | 2022-03-16 | 2022 Q1 | 7.37 | 880 | 18.7 |
| DW-2 | 2022-03-16 | 2022 Q1 | 7.34 | 780 | 19.3 |
| MW-1 | 2022-06-14 | 2022 Q2 | 7.42 | 760 | 18.4 |
| MW-2 | 2022-06-14 | 2022 Q2 | 7.34 | 1040 | 19.1 |
| MW-3 | 2022-06-14 | 2022 Q2 | 7.32 | 930 | 18.8 |
| MW-4 | 2022-06-14 | 2022 Q2 | 7.35 | 1510 | 18.6 |
| MW-5 | 2022-06-15 | 2022 Q2 | 7.37 | 1200 | 19.5 |
| MW-6 | 2022-06-15 | 2022 Q2 | 7.3 | 820 | 19.5 |
| MW-7 | 2022-06-15 | 2022 Q2 | 7.27 | 910 | 18.7 |
| DW-1 | 2022-06-15 | 2022 Q2 | 7.35 | 880 | 19.4 |
| DW-2 | 2022-06-15 | 2022 Q2 | 7.34 | 790 | 19.3 |
| MW-1 | 2022-09-13 | 2022 Q3 | 7.35 | 760 | 20.5 |
| MW-2 | 2022-09-13 | 2022 Q3 | 7.12 | 1100 | 20.6 |
| MW-3 | 2022-09-13 | 2022 Q3 | 7.31 | 960 | 20.2 |
| MW-4 | 2022-09-13 | 2022 Q3 | 7.47 | 1490 | 20.1 |
| MW-5 | 2022-09-14 | 2022 Q3 | 7.5 | 1240 | 20.2 |

… (136 more rows in the original file)

**Sheet: Water levels**

| Well | Date gauged | Depth to water (ft below TOC) | Groundwater elev (ft) | Remark |
|---|---|---|---|---|
| MW-1 | 2021-03-15 | 43.65 | 3082.77 |   |
| MW-2 | 2021-03-15 | 46.96 | 3074.91 |   |
| MW-3 | 2021-03-15 | 46.84 | 3071.11 |   |
| MW-4 | 2021-03-15 | 46.63 | 3070.63 |   |
| MW-5 | 2021-03-15 | 47.05 | 3072.03 |   |
| MW-6 | 2021-03-15 | 46.98 | 3066.76 |   |
| MW-7 | 2021-03-15 | 46.97 | 3068.69 |   |
| MW-1 | 2021-06-14 | 44.13 | 3082.29 |   |
| MW-2 | 2021-06-14 | 47.31 | 3074.56 |   |
| MW-3 | 2021-06-14 | 47.25 | 3070.7 |   |
| MW-4 | 2021-06-14 | 47.13 | 3070.13 |   |
| MW-5 | 2021-06-14 | 47.42 | 3071.66 |   |
| MW-6 | 2021-06-14 | 47.47 | 3066.27 |   |
| MW-7 | 2021-06-14 | 47.47 | 3068.19 |   |
| MW-1 | 2021-09-13 | 44.65 | 3081.77 |   |
| MW-2 | 2021-09-13 | 47.86 | 3074.01 |   |
| MW-3 | 2021-09-13 | 47.85 | 3070.1 |   |
| MW-4 | 2021-09-13 | 47.7 | 3069.56 |   |
| MW-5 | 2021-09-13 | 47.94 | 3071.14 |   |
| MW-6 | 2021-09-13 | 48.07 | 3065.67 |   |
| MW-7 | 2021-09-13 | 48.05 | 3067.61 |   |
| MW-1 | 2021-12-13 | 44.45 | 3081.97 |   |
| MW-2 | 2021-12-13 | 47.61 | 3074.26 |   |
| MW-3 | 2021-12-13 | 47.71 | 3070.24 |   |
| MW-4 | 2021-12-13 | 47.56 | 3069.7 |   |
| MW-5 | 2021-12-13 | 47.9 | 3071.18 |   |
| MW-6 | 2021-12-13 | 47.86 | 3065.88 |   |
| MW-7 | 2021-12-13 | 47.75 | 3067.91 |   |
| MW-1 | 2022-03-14 | 44.18 | 3082.24 |   |
| MW-2 | 2022-03-14 | 47.47 | 3074.4 |   |
| MW-3 | 2022-03-14 | 47.6 | 3070.35 |   |
| MW-4 | 2022-03-14 | 47.51 | 3069.75 |   |
| MW-5 | 2022-03-14 | 47.73 | 3071.35 |   |
| MW-6 | 2022-03-14 | 47.61 | 3066.13 |   |
| MW-7 | 2022-03-14 | 47.69 | 3067.97 |   |
| MW-1 | 2022-06-13 | 44.69 | 3081.73 |   |
| MW-2 | 2022-06-13 | 47.87 | 3074 |   |
| MW-3 | 2022-06-13 | 48.02 | 3069.93 |   |
| MW-4 | 2022-06-13 | 47.98 | 3069.28 |   |
| MW-5 | 2022-06-13 | 48.23 | 3070.85 |   |
| MW-6 | 2022-06-13 | 48.14 | 3065.6 |   |
| MW-7 | 2022-06-13 | 48.16 | 3067.5 |   |
| MW-1 | 2022-09-12 | 45.17 | 3081.25 |   |
| MW-2 | 2022-09-12 | 48.45 | 3073.42 |   |
| MW-3 | 2022-09-12 | 48.59 | 3069.36 |   |
| MW-4 | 2022-09-12 | 48.61 | 3068.65 |   |
| MW-5 | 2022-09-12 | 48.86 | 3070.22 |   |
| MW-6 | 2022-09-12 | 48.56 | 3065.18 |   |
| MW-7 | 2022-09-12 | 48.63 | 3067.03 |   |
| MW-1 | 2022-12-12 | 44.84 | 3081.58 |   |
| MW-2 | 2022-12-12 | 48.33 | 3073.54 |   |
| MW-3 | 2022-12-12 | 48.38 | 3069.57 |   |
| MW-4 | 2022-12-12 | 48.41 | 3068.85 |   |
| MW-5 | 2022-12-12 | 48.66 | 3070.42 |   |
| MW-6 | 2022-12-12 | 48.51 | 3065.23 |   |
| MW-7 | 2022-12-12 | 48.55 | 3067.11 |   |
| MW-1 | 2023-03-13 | 44.76 | 3081.66 |   |
| MW-2 | 2023-03-13 | 48.08 | 3073.79 |   |
| MW-3 | 2023-03-13 | 48.35 | 3069.6 |   |

… (95 more rows in the original file)

## EastFarm\_Irrigation\_Log\_2021-2026.xlsx

[Open the file](inputs/EastFarm_Irrigation_Log_2021-2026.xlsx) · Excel workbook, 10 KB

**Sheet: Monthly log**

| East Farm irrigation log: treated process water from the storage pond |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Volumes in thousand gallons (kgal) from the pivot flow meters. Total N is the monthly pond composite. |   |   |   |   |   |   |   |
| Month | P1 (kgal) | P2 (kgal) | P3 (kgal) | P4 (kgal) | Total N (mg/L) | Rain (in) | Remarks |
| 2021-01-01 | 2490 | 2710 | 2110 | 1440 | 53.7 | 0.9 |   |
| 2021-02-01 | 1780 | 1990 | 1440 | 920 | 56.2 | 0.27 | Pivots froze, down 2/11-2/21 |
| 2021-03-01 | 6220 | 7560 | 5920 | 3450 | 46.5 | 2.88 |   |
| 2021-04-01 | 7660 | 8600 | 7160 | 4190 | 51.8 | 0.43 |   |
| 2021-05-01 | 9860 | 11990 | 7070 | 5930 | 46 | 1.76 |   |
| 2021-06-01 | 10430 | 11760 | 9210 | 5840 | 49.2 | 3.98 |   |
| 2021-07-01 | 10950 | 12750 | 11580 | 6530 | 44.3 | 0.61 |   |
| 2021-08-01 | 10810 | 14490 | 8640 | 5530 | 45.1 | 0.65 |   |
| 2021-09-01 | 6590 | 10290 | 8170 | 4620 | 44.1 | 1.14 |   |
| 2021-10-01 | 5610 | 6800 | 5210 | 3430 | 48.2 | 2.12 |   |
| 2021-11-01 | 4030 | 3990 | 3750 | 1950 | 53 | 1.14 |   |
| 2021-12-01 | 3630 | 4090 | 3120 | 1760 | 49.5 | 0.23 |   |
| 2022-01-01 | 3180 | 3690 | 2450 | 1390 | 50 | 1.63 |   |
| 2022-02-01 | 3590 | 4550 | 3110 | 1830 | 50 | 1.32 | Composite bottle broke. Jan TN carried forward |
| 2022-03-01 | 6030 | 8080 | 4620 | 3800 | 47.2 | 2.48 |   |
| 2022-04-01 | 8630 | 12280 | 7430 | 4740 | 45.3 | 0.7 |   |
| 2022-05-01 | 11240 | 11730 | 8160 | 6180 | 44.7 | 3.09 |   |
| 2022-06-01 | 10050 | 14100 | 9040 | 5850 | 45.5 | 5.83 |   |
| 2022-07-01 | 10250 | 12700 | 7920 | 6050 | 50.3 | 3.56 | P3 meter out 7/6-7/19, volume from pump hours |
| 2022-08-01 | 8720 | 15440 | 8290 | 5960 | 48.1 | 3.34 |   |
| 2022-09-01 | 8840 | 10630 | 5720 | 4480 | 43.3 | 1.83 |   |
| 2022-10-01 | 5820 | 8240 | 5800 | 3810 | 47.4 | 1.77 |   |
| 2022-11-01 | 3750 | 5800 | 3090 | 2440 | 52 | 0.76 |   |
| 2022-12-01 | 3580 | 5650 | 2800 | 2100 | 50.7 | 0.18 |   |
| 2023-01-01 | 2890 | 4020 | 2710 | 1840 | 50 | 0.13 |   |
| 2023-02-01 | 4170 | 3870 | 3760 | 2250 | 50.1 | 0.72 |   |
| 2023-03-01 | 6360 | 8700 | 5660 | 3690 | 47.9 | 0.32 |   |
| 2023-04-01 | 6730 | 8150 | 8510 | 4900 | 49.7 | 0.62 |   |
| 2023-05-01 | 9610 | 13100 | 7500 | 5710 | 47.7 | 6.33 |   |
| 2023-06-01 | 10130 | 15820 | 10760 | 6440 | 45.7 | 3.75 |   |
| 2023-07-01 | 10950 | 12310 | 9440 | 7640 | 49.4 | 3.71 |   |
| 2023-08-01 | 10170 | 12110 | 7820 | 6620 | 51.1 | 1.62 |   |
| 2023-09-01 | 6260 | 9370 | 6410 | 4010 | 50.2 | 2.47 |   |
| 2023-10-01 | 5530 | 8980 | 5530 | 3680 | 45.7 | 2.31 |   |
| 2023-11-01 | 2980 | 4430 | 3390 | 2260 | 54.9 | 0.46 |   |
| 2023-12-01 | 3900 | 4890 | 3500 | 2020 | 50.5 | 0.44 |   |
| 2024-01-01 | 2860 | 1840 | 2530 | 2950 | 55.2 | 1.13 | Started moving water from P2 to P4 (new main to P4) |
| 2024-02-01 | 3570 | 3080 | 3030 | 3660 | 51.4 | 0.71 |   |
| 2024-03-01 | 6460 | 4650 | 5220 | 5970 | 53.3 | 1.18 |   |
| 2024-04-01 | 7540 | 5400 | 6590 | 8970 | 50.5 | 0.63 |   |
| 2024-05-01 | 10480 | 7970 | 11050 | 9780 | 49.6 | 0.21 |   |
| 2024-06-01 | 10420 | 10640 | 9730 | 11510 | 41.5 | 4.29 |   |
| 2024-07-01 | 13650 | 10730 | 12670 | 12870 | 41.7 | 1.64 |   |
| 2024-08-01 | 11060 | 8630 | 8970 | 10800 | 47.7 | 2.59 |   |
| 2024-09-01 | 6920 | 6790 | 7470 | 7610 | 48.2 | 1.44 |   |
| 2024-10-01 | 5330 | 4380 | 6290 | 5260 | 49.2 | 2.19 |   |
| 2024-11-01 | 3570 | 3330 | 3400 | 3910 | 54.5 | 2.74 |   |
| 2024-12-01 | 3390 | 2830 | 3390 | 3280 | 54.5 | 0.32 |   |
| 2025-01-01 | 2940 | 1590 | 2740 | 2520 | 55.7 | 0.94 |   |
| 2025-02-01 | 3290 | 2550 | 3490 | 4460 | 52.8 | 1.69 |   |
| 2025-03-01 | 5560 | 3850 | 6220 | 7510 | 52.1 | 1.17 |   |
| 2025-04-01 | 6510 | 4870 | 6760 | 8300 | 54.3 | 0.42 |   |
| 2025-05-01 | 9120 | 5500 | 7440 | 11760 | 52.2 | 0.9 |   |
| 2025-06-01 | 12670 | 7500 | 12090 | 15990 | 41 | 1.89 |   |
| 2025-07-01 | 13940 | 9420 | 11850 | 14100 | 42.3 | 2.76 |   |
| 2025-08-01 | 11470 | 7390 | 11780 | 11650 | 46.5 | 0.35 |   |
| 2025-09-01 | 9660 | 7320 | 9020 | 10850 | 43.5 | 1.03 |   |

… (12 more rows in the original file)

**Sheet: Fields**

| Field | Acres irrigated | Center easting (ft) | Center northing (ft) | Pivot radius (ft) | Crop | Plan N limit (lb/ac per calendar year) |
|---|---|---|---|---|---|---|
| P1 | 121.4 | 967340 | 7262960 | 1297 | Bermudagrass hay | 350 |
| P2 | 120.6 | 969960 | 7262960 | 1293 | Triticale / forage sorghum | 300 |
| P3 | 118.2 | 967340 | 7260340 | 1280 | Bermudagrass hay | 350 |
| P4 | 122 | 969960 | 7260340 | 1301 | Bermudagrass hay | 350 |
| Plan N limits are from the nutrient management plan, 2020 revision, no change since. No manure or commercial fertilizer goes on these fields, so the pond water is the only N applied. |   |   |   |   |   |   |

## Figure\_Conventions\_Rev4.docx

[Open the file](inputs/Figure_Conventions_Rev4.docx) · Word document, 37 KB

#### Figures and Handouts: House Conventions

Yellowhouse Dairy Foods, Lubbock Complex, Environmental Department  
Revision 4, March 2025. Contact: Crystal Hawkins, chawkins@yellowhousedairy.com

##### Page

- Letter, landscape, one figure per page, margins at least 0.5 in. Color is fine. Neighbors photocopy these, so a line or bar has to be identifiable without its color.

- Each figure carries a number, a title, the site name, the data period, the data source and the date prepared. Put "Prepared by: Environmental Department", not a person.

- Caption under the figure, two to four sentences, in words a reader outside the department will follow.

##### Data

- Nitrate is always shown as N, in mg/L. Multiply results reported as NO3 by 0.2259.

- Plot the normal sample. Field duplicates and blanks stay in the workbook and off the figures.

- Non-detects plot as an open symbol at the reporting limit.

- Leave a gap where a well was not sampled or was dry. Do not join across it. A replacement well gets its own label.

- Nitrogen applied is in lb/ac: million gallons x mg/L x 8.34, divided by acres irrigated.

- Mark any partial year as partial, on the figure itself.

##### Reference lines

| Constituent      | Line       | Label                    | What it is                                        |
|------------------|------------|--------------------------|---------------------------------------------------|
| Nitrate as N     | 10 mg/L    | Drinking water limit     | EPA and Texas primary standard (health)           |
| Chloride         | 300 mg/L   | Texas secondary standard | Taste and corrosion, not health                   |
| TDS              | 1,000 mg/L | Texas secondary standard | Taste and scale, not health                       |
| Nitrogen applied | By field   | Plan limit               | Nutrient management plan, lb/ac per calendar year |

##### Names and places

- Domestic wells go by ID only (DW-1, DW-2) in anything that leaves the plant. No owner names or addresses.

- List wells in this order: MW-1 (upgradient), MW-2, MW-3/3R, MW-4, MW-5, MW-6, MW-7, DW-1, DW-2.

- The base map covers easting 964,500 to 974,500 and northing 7,255,500 to 7,265,500 (State Plane, ft). The world file goes with it.

## Gauging\_Sheet\_2026Q3.pdf

[Open the file](inputs/Gauging_Sheet_2026Q3.pdf) · PDF, 4 KB

```
Yellowhouse Dairy Foods, Lubbock Complex, Environmental Department
Groundwater Gauging and Sampling Sheet
Site: East Farm
Event: 2026 Q3
Field crew: N. Fields, L. King
Gauged: 9/14/2026, all wells before any pumping
Sampled: 9/15 and 9/16/2026
Meter: Solinst 101, 100 ft, SN 41877
Weather: Clear, 84 F, wind S 10-15
Lab: South Plains Analytical, 2 coolers, on ice
pH/SC cal: 9/15 07:30, 9/16 07:25, passed
Well
Time
9/14
Depth to
water (ft
below TOC)
Last qtr
(ft)
Total depth
(ft TOC)
Sample
date
Sample
time
pH
(SU)
Sp. cond.
(uS/cm)
Temp
(C)
Turb.
(NTU)
Remarks
MW-1
08:10
47.12
46.49
72
9/15
09:05
7.38
750
19.5
1.5
MW-2
08:35
50.85
50.28
70
9/15
10:20
7.38
1090
20.0
3.7
MW-3R
09:05
52.16
51.52
80
9/15
11:45
7.49
1030
20.4
5.0
New lock, key is on the ring
MW-4
09:40
51.90
51.44
70
9/15
13:50
7.40
1660
19.7
1.3
Wasp nest in vault
MW-5
09:55
51.97
51.54
70
9/16
08:40
7.42
1460
20.3
0.4
MW-6
10:20
51.26
50.80
70
9/16
09:55
7.37
1160
19.6
1.7
MW-7
10:40
51.19
50.65
70
9/16
11:10
7.42
1270
19.9
1.6
DUP-1 and FB-1 taken here
DW-1
--
--
--
165
9/16
13:20
7.45
960
21.0
1.2
Sampled at yard hydrant, ahead of softener. Not
gauged
DW-2
--
--
--
180
9/16
14:15
7.27
810
20.7
3.8
Sampled at wellhead tap. Not gauged
Notes: P1, P3 and P4 were running on 9/14. P2 was off for sorghum harvest. All vaults locked on leaving. Depths are measured to the notch on the north side of the casing.
Entered by: N. Fields, 9/17/2026
```

## SPAL\_26091187\_EDD.csv

[Open the file](inputs/SPAL_26091187_EDD.csv) · CSV table, 8 KB

| LabReportNo | LabSampleID | ClientSampleID | SampleType | Matrix | CollectDate | CollectTime | ReceiveDate | Method | Analyte | Result | LabQual | MDL | RL | Units | DilutionFactor |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 26091187 | 26091187-001 | MW-1 | Sample | Groundwater | 09/15/2026 | 09:05 | 09/17/2026 | EPA 353.2 | Nitrate+Nitrite as N | 5.32 |   | 0.12 | 0.5 | mg/L | 10 |
| 26091187 | 26091187-001 | MW-1 | Sample | Groundwater | 09/15/2026 | 09:05 | 09/17/2026 | EPA 300.0 | Chloride | 43.8 |   | 0.21 | 1.0 | mg/L | 1 |
| 26091187 | 26091187-001 | MW-1 | Sample | Groundwater | 09/15/2026 | 09:05 | 09/17/2026 | EPA 300.0 | Sulfate | 86.1 |   | 0.3 | 1.0 | mg/L | 1 |
| 26091187 | 26091187-001 | MW-1 | Sample | Groundwater | 09/15/2026 | 09:05 | 09/17/2026 | SM 2540C | Total Dissolved Solids | 480 |   | 5 | 10 | mg/L | 1 |
| 26091187 | 26091187-001 | MW-1 | Sample | Groundwater | 09/15/2026 | 09:05 | 09/17/2026 | EPA 350.1 | Ammonia as N | 0.042 | J | 0.02 | 0.05 | mg/L | 1 |
| 26091187 | 26091187-002 | MW-2 | Sample | Groundwater | 09/15/2026 | 10:20 | 09/17/2026 | EPA 353.2 | Nitrate+Nitrite as N | 8.05 |   | 0.12 | 0.5 | mg/L | 10 |
| 26091187 | 26091187-002 | MW-2 | Sample | Groundwater | 09/15/2026 | 10:20 | 09/17/2026 | EPA 300.0 | Chloride | 141.0 |   | 2.1 | 10.0 | mg/L | 10 |
| 26091187 | 26091187-002 | MW-2 | Sample | Groundwater | 09/15/2026 | 10:20 | 09/17/2026 | EPA 300.0 | Sulfate | 122.0 |   | 0.3 | 1.0 | mg/L | 1 |
| 26091187 | 26091187-002 | MW-2 | Sample | Groundwater | 09/15/2026 | 10:20 | 09/17/2026 | SM 2540C | Total Dissolved Solids | 684 |   | 5 | 10 | mg/L | 1 |
| 26091187 | 26091187-002 | MW-2 | Sample | Groundwater | 09/15/2026 | 10:20 | 09/17/2026 | EPA 350.1 | Ammonia as N | 0.045 | J | 0.02 | 0.05 | mg/L | 1 |
| 26091187 | 26091187-003 | MW-3R | Sample | Groundwater | 09/15/2026 | 11:45 | 09/17/2026 | EPA 353.2 | Nitrate+Nitrite as N | 6.84 |   | 0.12 | 0.5 | mg/L | 10 |
| 26091187 | 26091187-003 | MW-3R | Sample | Groundwater | 09/15/2026 | 11:45 | 09/17/2026 | EPA 300.0 | Chloride | 113.0 |   | 2.1 | 10.0 | mg/L | 10 |
| 26091187 | 26091187-003 | MW-3R | Sample | Groundwater | 09/15/2026 | 11:45 | 09/17/2026 | EPA 300.0 | Sulfate | 106.0 |   | 0.3 | 1.0 | mg/L | 1 |
| 26091187 | 26091187-003 | MW-3R | Sample | Groundwater | 09/15/2026 | 11:45 | 09/17/2026 | SM 2540C | Total Dissolved Solids | 618 |   | 5 | 10 | mg/L | 1 |
| 26091187 | 26091187-003 | MW-3R | Sample | Groundwater | 09/15/2026 | 11:45 | 09/17/2026 | EPA 350.1 | Ammonia as N | 0.023 | J | 0.02 | 0.05 | mg/L | 1 |
| 26091187 | 26091187-004 | MW-4 | Sample | Groundwater | 09/15/2026 | 13:50 | 09/17/2026 | EPA 353.2 | Nitrate+Nitrite as N | 13.8 |   | 0.12 | 0.5 | mg/L | 10 |
| 26091187 | 26091187-004 | MW-4 | Sample | Groundwater | 09/15/2026 | 13:50 | 09/17/2026 | EPA 300.0 | Chloride | 304.0 |   | 2.1 | 10.0 | mg/L | 10 |
| 26091187 | 26091187-004 | MW-4 | Sample | Groundwater | 09/15/2026 | 13:50 | 09/17/2026 | EPA 300.0 | Sulfate | 173.0 |   | 0.3 | 1.0 | mg/L | 1 |
| 26091187 | 26091187-004 | MW-4 | Sample | Groundwater | 09/15/2026 | 13:50 | 09/17/2026 | SM 2540C | Total Dissolved Solids | 1040 |   | 5 | 10 | mg/L | 1 |
| 26091187 | 26091187-004 | MW-4 | Sample | Groundwater | 09/15/2026 | 13:50 | 09/17/2026 | EPA 350.1 | Ammonia as N | 0.033 | J | 0.02 | 0.05 | mg/L | 1 |
| 26091187 | 26091187-005 | MW-5 | Sample | Groundwater | 09/16/2026 | 08:40 | 09/17/2026 | EPA 353.2 | Nitrate+Nitrite as N | 11.4 |   | 0.12 | 0.5 | mg/L | 10 |
| 26091187 | 26091187-005 | MW-5 | Sample | Groundwater | 09/16/2026 | 08:40 | 09/17/2026 | EPA 300.0 | Chloride | 238.0 |   | 2.1 | 10.0 | mg/L | 10 |
| 26091187 | 26091187-005 | MW-5 | Sample | Groundwater | 09/16/2026 | 08:40 | 09/17/2026 | EPA 300.0 | Sulfate | 152.0 |   | 0.3 | 1.0 | mg/L | 1 |
| 26091187 | 26091187-005 | MW-5 | Sample | Groundwater | 09/16/2026 | 08:40 | 09/17/2026 | SM 2540C | Total Dissolved Solids | 892 |   | 5 | 10 | mg/L | 1 |
| 26091187 | 26091187-005 | MW-5 | Sample | Groundwater | 09/16/2026 | 08:40 | 09/17/2026 | EPA 350.1 | Ammonia as N | ND | U | 0.02 | 0.05 | mg/L | 1 |
| 26091187 | 26091187-006 | MW-6 | Sample | Groundwater | 09/16/2026 | 09:55 | 09/17/2026 | EPA 353.2 | Nitrate+Nitrite as N | 9.31 |   | 0.12 | 0.5 | mg/L | 10 |
| 26091187 | 26091187-006 | MW-6 | Sample | Groundwater | 09/16/2026 | 09:55 | 09/17/2026 | EPA 300.0 | Chloride | 152.0 |   | 2.1 | 10.0 | mg/L | 10 |
| 26091187 | 26091187-006 | MW-6 | Sample | Groundwater | 09/16/2026 | 09:55 | 09/17/2026 | EPA 300.0 | Sulfate | 122.0 |   | 0.3 | 1.0 | mg/L | 1 |
| 26091187 | 26091187-006 | MW-6 | Sample | Groundwater | 09/16/2026 | 09:55 | 09/17/2026 | SM 2540C | Total Dissolved Solids | 704 |   | 5 | 10 | mg/L | 1 |
| 26091187 | 26091187-006 | MW-6 | Sample | Groundwater | 09/16/2026 | 09:55 | 09/17/2026 | EPA 350.1 | Ammonia as N | 0.022 | J | 0.02 | 0.05 | mg/L | 1 |
| 26091187 | 26091187-007 | MW-7 | Sample | Groundwater | 09/16/2026 | 11:10 | 09/17/2026 | EPA 353.2 | Nitrate+Nitrite as N | 10.4 |   | 0.12 | 0.5 | mg/L | 10 |
| 26091187 | 26091187-007 | MW-7 | Sample | Groundwater | 09/16/2026 | 11:10 | 09/17/2026 | EPA 300.0 | Chloride | 188.0 |   | 2.1 | 10.0 | mg/L | 10 |
| 26091187 | 26091187-007 | MW-7 | Sample | Groundwater | 09/16/2026 | 11:10 | 09/17/2026 | EPA 300.0 | Sulfate | 142.0 |   | 0.3 | 1.0 | mg/L | 1 |
| 26091187 | 26091187-007 | MW-7 | Sample | Groundwater | 09/16/2026 | 11:10 | 09/17/2026 | SM 2540C | Total Dissolved Solids | 780 |   | 5 | 10 | mg/L | 1 |
| 26091187 | 26091187-007 | MW-7 | Sample | Groundwater | 09/16/2026 | 11:10 | 09/17/2026 | EPA 350.1 | Ammonia as N | ND | U | 0.02 | 0.05 | mg/L | 1 |
| 26091187 | 26091187-008 | DW-1 | Sample | Groundwater | 09/16/2026 | 13:20 | 09/17/2026 | EPA 353.2 | Nitrate+Nitrite as N | 8.27 |   | 0.12 | 0.5 | mg/L | 10 |
| 26091187 | 26091187-008 | DW-1 | Sample | Groundwater | 09/16/2026 | 13:20 | 09/17/2026 | EPA 300.0 | Chloride | 103.0 |   | 2.1 | 10.0 | mg/L | 10 |
| 26091187 | 26091187-008 | DW-1 | Sample | Groundwater | 09/16/2026 | 13:20 | 09/17/2026 | EPA 300.0 | Sulfate | 107.0 |   | 0.3 | 1.0 | mg/L | 1 |
| 26091187 | 26091187-008 | DW-1 | Sample | Groundwater | 09/16/2026 | 13:20 | 09/17/2026 | SM 2540C | Total Dissolved Solids | 596 |   | 5 | 10 | mg/L | 1 |
| 26091187 | 26091187-008 | DW-1 | Sample | Groundwater | 09/16/2026 | 13:20 | 09/17/2026 | EPA 350.1 | Ammonia as N | 0.049 | J | 0.02 | 0.05 | mg/L | 1 |
| 26091187 | 26091187-009 | DW-2 | Sample | Groundwater | 09/16/2026 | 14:15 | 09/17/2026 | EPA 353.2 | Nitrate+Nitrite as N | 5.76 |   | 0.12 | 0.5 | mg/L | 10 |
| 26091187 | 26091187-009 | DW-2 | Sample | Groundwater | 09/16/2026 | 14:15 | 09/17/2026 | EPA 300.0 | Chloride | 51.4 |   | 0.21 | 1.0 | mg/L | 1 |
| 26091187 | 26091187-009 | DW-2 | Sample | Groundwater | 09/16/2026 | 14:15 | 09/17/2026 | EPA 300.0 | Sulfate | 95.5 |   | 0.3 | 1.0 | mg/L | 1 |
| 26091187 | 26091187-009 | DW-2 | Sample | Groundwater | 09/16/2026 | 14:15 | 09/17/2026 | SM 2540C | Total Dissolved Solids | 498 |   | 5 | 10 | mg/L | 1 |
| 26091187 | 26091187-009 | DW-2 | Sample | Groundwater | 09/16/2026 | 14:15 | 09/17/2026 | EPA 350.1 | Ammonia as N | 0.04 | J | 0.02 | 0.05 | mg/L | 1 |
| 26091187 | 26091187-010 | DUP-1 | Field Duplicate | Groundwater | 09/16/2026 | 00:00 | 09/17/2026 | EPA 353.2 | Nitrate+Nitrite as N | 10.6 |   | 0.12 | 0.5 | mg/L | 10 |
| 26091187 | 26091187-010 | DUP-1 | Field Duplicate | Groundwater | 09/16/2026 | 00:00 | 09/17/2026 | EPA 300.0 | Chloride | 186.0 |   | 2.1 | 10.0 | mg/L | 10 |
| 26091187 | 26091187-010 | DUP-1 | Field Duplicate | Groundwater | 09/16/2026 | 00:00 | 09/17/2026 | EPA 300.0 | Sulfate | 143.0 |   | 0.3 | 1.0 | mg/L | 1 |
| 26091187 | 26091187-010 | DUP-1 | Field Duplicate | Groundwater | 09/16/2026 | 00:00 | 09/17/2026 | SM 2540C | Total Dissolved Solids | 756 |   | 5 | 10 | mg/L | 1 |
| 26091187 | 26091187-010 | DUP-1 | Field Duplicate | Groundwater | 09/16/2026 | 00:00 | 09/17/2026 | EPA 350.1 | Ammonia as N | ND | U | 0.02 | 0.05 | mg/L | 1 |
| 26091187 | 26091187-011 | FB-1 | Field Blank | DI Water | 09/16/2026 | 11:30 | 09/17/2026 | EPA 353.2 | Nitrate+Nitrite as N | ND | U | 0.012 | 0.05 | mg/L | 1 |
| 26091187 | 26091187-011 | FB-1 | Field Blank | DI Water | 09/16/2026 | 11:30 | 09/17/2026 | EPA 300.0 | Chloride | ND | U | 0.21 | 1.0 | mg/L | 1 |
| 26091187 | 26091187-011 | FB-1 | Field Blank | DI Water | 09/16/2026 | 11:30 | 09/17/2026 | EPA 300.0 | Sulfate | ND | U | 0.3 | 1.0 | mg/L | 1 |
| 26091187 | 26091187-011 | FB-1 | Field Blank | DI Water | 09/16/2026 | 11:30 | 09/17/2026 | SM 2540C | Total Dissolved Solids | ND | U | 5 | 10 | mg/L | 1 |
| 26091187 | 26091187-011 | FB-1 | Field Blank | DI Water | 09/16/2026 | 11:30 | 09/17/2026 | EPA 350.1 | Ammonia as N | ND | U | 0.02 | 0.05 | mg/L | 1 |

… (more columns in the original file)
