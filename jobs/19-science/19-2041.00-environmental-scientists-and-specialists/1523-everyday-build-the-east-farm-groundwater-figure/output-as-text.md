# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## EastFarm\_2026Q3\_Figure\_Data.xlsx

[Open the file](output/EastFarm_2026Q3_Figure_Data.xlsx) · Excel workbook, 82 KB

**Sheet: Read me**

| East Farm 2026 Q3 figure packet: numbers behind every figure |   |
|---|---|
| Prepared by: Environmental Department. Date prepared: October 20, 2026. |   |
| Sheets |   |
| Front page | The table on page 1: September 2025 and September 2026 nitrate, change, and status against the limit. |
| Fig 1 Map | Well coordinates, September nitrate, water level, and the groundwater direction calculation. |
| Fig 2 Nitrate, Fig 3 Chloride | One row per quarter, one column per well, as plotted. Values pull from the matching data sheet. |
| Fig 4 Water levels | Elevations by quarter, as plotted. |
| Fig 5 Nitrogen | Pounds per acre by field and calendar year, against the plan limits. Pulls from Monthly N. |
| Nitrate data, Chloride data | Every normal sample behind Figures 2 and 3: the result as the lab reported it, the conversion, and the source. |
| Water level data | Depth to water, top of casing and elevation for every gauging. |
| Monthly N | Irrigation log volumes and total N by month, and the lb/ac calculation. |
| Duplicates and blanks | Field duplicates and the September field blank. Kept off the figures. |
| How it was worked out |   |
| Colors | Blue numbers are typed in from the source files. Black numbers are formulas. Shaded red is over the limit or standard. |
| Nitrate | Shown as N, mg/L. High Plains Testing (2021) reported nitrate as NO3, so those 36 results are multiplied by 0.2259. South Plains Analytical (2022 on) reports nitrate + nitrite as N, used as is. |
| Well names | High Plains Testing IDs (MW-04, DW-01) are matched to MW-4, DW-1. |
| September 2026 | From lab report 26091187 (CSV) and the September 14 gauging sheet. Neither is in the database yet. |
| Elevation | Top of casing minus depth to water. MW-3R uses its own casing elevation, 3118.31 ft. |
| Nitrogen applied | Million gallons x mg/L total N x 8.34 / acres irrigated, worked out by month and then added up by calendar year. The log is in thousand gallons, so volumes are divided by 1,000. |
| About the same | On the front page, a change of 3% or less. The largest nitrate difference between a sample and its duplicate since 2021 is 2.6%. |
| Groundwater direction | Best-fit flat plane through the seven September 14 elevations. Direction is degrees clockwise from north. |
| Gaps and substitutions |   |
| MW-3 | Dry in September and December 2025, then plugged. MW-3R starts in March 2026 as its own series. The two are not joined. |
| DW-1 | No sample in December 2023. Left as a gap. |
| Non-detects | There are none for nitrate or chloride in any normal sample, so no open symbols appear on Figures 2 and 3. |
| February 2022 total N | Composite bottle broke. The log carries January forward (50 mg/L). |
| July 2022 P3 volume | Meter out July 6 to 19. The log volume comes from pump hours. |
| 2026 | Partial year. Samples through September 16, irrigation through September 30. |

**Sheet: Front page**

| Front page table: nitrate as N, mg/L |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Wells pull from Fig 2 Nitrate. |   |   |   |   |   |   |   |   |
| Well | Where it is | September 2025 | September 2026 | Limit | Against the limit | Change, mg/L | Change, % | Since last September |
| MW-1 | Northwest corner, where groundwater comes in | 5.24 | 5.32 | 10 | Under | 0.08 | 0.0153 | About the same |
| MW-2 | Center of the farm, downstream of field P1 | 8.02 | 8.05 | 10 | Under | 0.03 | 0.0037 | About the same |
| MW-3R | South line, downstream of field P3 | MW-3 dry | 6.84 | 10 | Under |   |   | No 2025 result |
| MW-4 | East line, downstream of field P2 | 16 | 13.8 | 10 | OVER | -2.2 | -0.1375 | Down 2.2 |
| MW-5 | East line, beside field P2 | 12.5 | 11.4 | 10 | OVER | -1.1 | -0.088 | Down 1.1 |
| MW-6 | Southeast corner, downstream of field P4 | 7.87 | 9.31 | 10 | Under | 1.44 | 0.183 | Up 1.4 |
| MW-7 | South line, downstream of field P4 | 8.94 | 10.4 | 10 | OVER | 1.46 | 0.1633 | Up 1.5 |
| DW-1 | Household well off the farm, southeast | 7.89 | 8.27 | 10 | Under | 0.38 | 0.0482 | Up 0.4 |
| DW-2 | Household well off the farm, south | 5.77 | 5.76 | 10 | Under | -0.01 | -0.0017 | About the same |

**Sheet: Fig 1 Map**

| Figure 1: September 2026 nitrate and groundwater direction |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| State Plane feet (NAD83 Texas North Central), elevations NAVD88. Nitrate sampled September 15 and 16, water levels September 14, 2026. |   |   |   |   |   |   |   |   |
| Well | Easting, ft | Northing, ft | Type | Nitrate as N, mg/L | Against limit of 10 | Elevation, ft NAVD88 | Elevation on the fitted plane | Difference, ft |
| MW-1 | 966150 | 7264150 | Monitoring | 5.32 | Under | 3079.3 | 3079.07 | 0.2292 |
| MW-2 | 968660 | 7261600 | Monitoring | 8.05 | Under | 3071.02 | 3070.8 | 0.2183 |
| MW-3R | 968475 | 7258855 | Monitoring | 6.84 | Under | 3066.15 | 3066.95 | -0.7989 |
| MW-4 | 971420 | 7261500 | Monitoring | 13.8 | Over | 3065.36 | 3065.82 | -0.463 |
| MW-5 | 971440 | 7262480 | Monitoring | 11.4 | Over | 3067.11 | 3067.28 | -0.169 |
| MW-6 | 971400 | 7258900 | Monitoring | 9.31 | Under | 3062.48 | 3061.9 | 0.5778 |
| MW-7 | 970120 | 7258850 | Monitoring | 10.4 | Over | 3064.47 | 3064.06 | 0.4055 |
| DW-1 | 973050 | 7260150 | Household | 8.27 | Under | not gauged |   |   |
| DW-2 | 971150 | 7256650 | Household | 5.76 | Under | not gauged |   |   |
| Groundwater direction |   |   |   |   |   |   |   |   |
| Slope to the east, ft/ft | -0.0017 | Least-squares plane |   |   |   |   |   |   |
| Slope to the north, ft/ft | 0.0015 |   |   |   |   |   |   |   |
| Plane elevation at E 968,000, N 7,260,000 | 3069.52 |   |   |   |   |   |   |   |
| Direction of flow, degrees from north | 131.023 | 135 is due southeast. Arrows on the map use this angle. |   |   |   |   |   |   |
| Slope, ft per mile | 12.2388 |   |   |   |   |   |   |   |

**Sheet: Fig 2 Nitrate**

| Figure 2: nitrate as N, mg/L |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Pulled from the matching data sheet by quarter and well. |   |   |   |   |   |   |   |   |   |   |   |
| Quarter | MW-1 | MW-2 | MW-3 | MW-3R | MW-4 | MW-5 | MW-6 | MW-7 | DW-1 | DW-2 | Drinking water limit |
| 2021 Q1 | 5.2183 | 7.8161 | 6.4156 | not drilled | 11.8598 | 9.0134 | 6.0315 | 6.7318 | 6.8448 | 5.3312 | 10 |
| 2021 Q2 | 5.3087 | 7.9969 | 6.3478 | not drilled | 11.8598 | 8.9908 | 6.1219 | 6.8674 | 6.8899 | 5.3764 | 10 |
| 2021 Q3 | 5.3538 | 7.8839 | 6.3026 | not drilled | 12.3567 | 9.4878 | 6.1897 | 6.8899 | 6.9577 | 5.6701 | 10 |
| 2021 Q4 | 5.1731 | 8.0872 | 6.4382 | not drilled | 13.057 | 9.4652 | 6.28 | 6.8222 | 7.2514 | 5.4668 | 10 |
| 2022 Q1 | 5.15 | 7.9 | 6.44 | not drilled | 13.5 | 9.47 | 6.02 | 7.05 | 7.08 | 5.43 | 10 |
| 2022 Q2 | 5.27 | 8.06 | 6.55 | not drilled | 13.9 | 10.2 | 6.2 | 7.13 | 7.04 | 5.5 | 10 |
| 2022 Q3 | 5.32 | 7.89 | 6.64 | not drilled | 14.7 | 10.1 | 6.08 | 6.95 | 6.98 | 5.61 | 10 |
| 2022 Q4 | 5.24 | 8 | 6.38 | not drilled | 15.1 | 11 | 6.08 | 7.02 | 7.07 | 5.5 | 10 |
| 2023 Q1 | 5.43 | 8.2 | 6.49 | not drilled | 15.3 | 11.1 | 6.33 | 7 | 7.46 | 5.56 | 10 |
| 2023 Q2 | 5.27 | 8.39 | 6.52 | not drilled | 16.7 | 11.6 | 6.31 | 7.15 | 7.28 | 5.74 | 10 |
| 2023 Q3 | 5.31 | 8.07 | 6.69 | not drilled | 17.5 | 11.9 | 6.37 | 7.27 | 7.19 | 5.53 | 10 |
| 2023 Q4 | 5.32 | 8.02 | 6.39 | not drilled | 18.7 | 12.2 | 6.24 | 7.22 | no sample | 5.5 | 10 |
| 2024 Q1 | 5.36 | 7.95 | 6.55 | not drilled | 17.7 | 12.8 | 6.34 | 7.28 | 7.53 | 5.6 | 10 |
| 2024 Q2 | 5.27 | 8.31 | 6.71 | not drilled | 18 | 13 | 6.41 | 7.62 | 7.64 | 5.6 | 10 |
| 2024 Q3 | 5.39 | 8.12 | 6.45 | not drilled | 17.7 | 13.1 | 6.87 | 8.06 | 7.83 | 5.76 | 10 |
| 2024 Q4 | 5.4 | 8.18 | 6.45 | not drilled | 17.4 | 13.3 | 7.14 | 8.06 | 8.04 | 5.84 | 10 |
| 2025 Q1 | 5.2 | 8.26 | 6.65 | not drilled | 17.3 | 13.2 | 7.31 | 8.34 | 7.92 | 5.87 | 10 |
| 2025 Q2 | 5.24 | 8.07 | 6.54 | not drilled | 16.7 | 12.9 | 7.6 | 8.64 | 7.89 | 5.86 | 10 |
| 2025 Q3 | 5.24 | 8.02 | dry | not drilled | 16 | 12.5 | 7.87 | 8.94 | 7.89 | 5.77 | 10 |
| 2025 Q4 | 5.32 | 8.27 | dry | not drilled | 15.3 | 12.2 | 8.24 | 9.36 | 8.28 | 5.76 | 10 |
| 2026 Q1 | 5.34 | 7.83 | plugged | 6.67 | 14.9 | 12.3 | 8.75 | 9.58 | 8.35 | 5.87 | 10 |
| 2026 Q2 | 5.35 | 7.97 | plugged | 6.68 | 14 | 11.8 | 8.9 | 9.87 | 8.15 | 5.98 | 10 |
| 2026 Q3 | 5.32 | 8.05 | plugged | 6.84 | 13.8 | 11.4 | 9.31 | 10.4 | 8.27 | 5.76 | 10 |

**Sheet: Fig 3 Chloride**

| Figure 3: chloride, mg/L |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Pulled from the matching data sheet by quarter and well. |   |   |   |   |   |   |   |   |   |   |   |
| Quarter | MW-1 | MW-2 | MW-3 | MW-3R | MW-4 | MW-5 | MW-6 | MW-7 | DW-1 | DW-2 | Texas secondary standard |
| 2021 Q1 | 41.1 | 119 | 97 | not drilled | 201 | 139 | 64 | 81.4 | 69.9 | 50.2 | 300 |
| 2021 Q2 | 41.9 | 121 | 98.4 | not drilled | 211 | 145 | 64.2 | 83.2 | 69.6 | 48.8 | 300 |
| 2021 Q3 | 43.2 | 128 | 99.1 | not drilled | 215 | 151 | 64.7 | 82.8 | 72 | 48.8 | 300 |
| 2021 Q4 | 41.8 | 130 | 97.9 | not drilled | 219 | 157 | 66.4 | 81.1 | 75.2 | 48.7 | 300 |
| 2022 Q1 | 41.9 | 130 | 96.7 | not drilled | 242 | 161 | 65.5 | 83 | 75.1 | 49 | 300 |
| 2022 Q2 | 42.9 | 129 | 97.9 | not drilled | 247 | 170 | 67.4 | 82.9 | 75 | 49.9 | 300 |
| 2022 Q3 | 42.3 | 134 | 99 | not drilled | 253 | 177 | 67.1 | 84.9 | 78.5 | 50.1 | 300 |
| 2022 Q4 | 42.5 | 132 | 103 | not drilled | 264 | 193 | 66.6 | 86.1 | 80.3 | 49.8 | 300 |
| 2023 Q1 | 43.5 | 135 | 102 | not drilled | 282 | 192 | 67.3 | 86.3 | 81.4 | 48.6 | 300 |
| 2023 Q2 | 43.1 | 136 | 100 | not drilled | 296 | 203 | 68.3 | 87.4 | 80.1 | 49.6 | 300 |
| 2023 Q3 | 42.7 | 137 | 106 | not drilled | 301 | 217 | 68 | 87.6 | 82.8 | 49.3 | 300 |
| 2023 Q4 | 42.7 | 137 | 104 | not drilled | 314 | 215 | 69.9 | 88.9 | no sample | 49.9 | 300 |
| 2024 Q1 | 42.9 | 136 | 104 | not drilled | 315 | 235 | 73 | 90.9 | 82.1 | 49.1 | 300 |
| 2024 Q2 | 44.4 | 140 | 105 | not drilled | 330 | 235 | 78.7 | 98.3 | 85.8 | 50.1 | 300 |
| 2024 Q3 | 42.5 | 139 | 106 | not drilled | 333 | 243 | 85.4 | 108 | 88 | 49.6 | 300 |
| 2024 Q4 | 43.3 | 146 | 109 | not drilled | 335 | 245 | 91 | 119 | 89 | 50.4 | 300 |
| 2025 Q1 | 42.8 | 145 | 110 | not drilled | 342 | 244 | 101 | 127 | 93.3 | 49.9 | 300 |
| 2025 Q2 | 43.3 | 141 | 108 | not drilled | 326 | 244 | 107 | 142 | 92.7 | 52.2 | 300 |
| 2025 Q3 | 43.7 | 138 | dry | not drilled | 333 | 237 | 114 | 148 | 95.4 | 50.4 | 300 |
| 2025 Q4 | 42.6 | 142 | dry | not drilled | 321 | 248 | 123 | 157 | 97.8 | 49.9 | 300 |
| 2026 Q1 | 44.9 | 141 | plugged | 107 | 316 | 242 | 134 | 170 | 100 | 49.7 | 300 |
| 2026 Q2 | 44.3 | 139 | plugged | 113 | 317 | 235 | 143 | 183 | 103 | 51.4 | 300 |
| 2026 Q3 | 43.8 | 141 | plugged | 113 | 304 | 238 | 152 | 188 | 103 | 51.4 | 300 |

**Sheet: Fig 4 Water levels**

| Figure 4: groundwater elevation, ft NAVD88 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Pulled from Water level data. DW-1 and DW-2 have sealed wellheads and are not gauged. |   |   |   |   |   |   |   |   |   |
| Quarter | MW-1 | MW-2 | MW-3 | MW-3R | MW-4 | MW-5 | MW-6 | MW-7 | Date gauged |
| 2021 Q1 | 3082.77 | 3074.91 | 3071.11 | not drilled | 3070.63 | 3072.03 | 3066.76 | 3068.69 | 2021-03-15 |
| 2021 Q2 | 3082.29 | 3074.56 | 3070.7 | not drilled | 3070.13 | 3071.66 | 3066.27 | 3068.19 | 2021-06-14 |
| 2021 Q3 | 3081.77 | 3074.01 | 3070.1 | not drilled | 3069.56 | 3071.14 | 3065.67 | 3067.61 | 2021-09-13 |
| 2021 Q4 | 3081.97 | 3074.26 | 3070.24 | not drilled | 3069.7 | 3071.18 | 3065.88 | 3067.91 | 2021-12-13 |
| 2022 Q1 | 3082.24 | 3074.4 | 3070.35 | not drilled | 3069.75 | 3071.35 | 3066.13 | 3067.97 | 2022-03-14 |
| 2022 Q2 | 3081.73 | 3074 | 3069.93 | not drilled | 3069.28 | 3070.85 | 3065.6 | 3067.5 | 2022-06-13 |
| 2022 Q3 | 3081.25 | 3073.42 | 3069.36 | not drilled | 3068.65 | 3070.22 | 3065.18 | 3067.03 | 2022-09-12 |
| 2022 Q4 | 3081.58 | 3073.54 | 3069.57 | not drilled | 3068.85 | 3070.42 | 3065.23 | 3067.11 | 2022-12-12 |
| 2023 Q1 | 3081.66 | 3073.79 | 3069.6 | not drilled | 3069.01 | 3070.57 | 3065.42 | 3067.22 | 2023-03-13 |
| 2023 Q2 | 3081.37 | 3073.36 | 3069.08 | not drilled | 3068.46 | 3070.12 | 3064.99 | 3066.99 | 2023-06-12 |
| 2023 Q3 | 3080.81 | 3072.95 | 3068.53 | not drilled | 3067.76 | 3069.46 | 3064.44 | 3066.36 | 2023-09-11 |
| 2023 Q4 | 3081.12 | 3073.09 | 3068.73 | not drilled | 3067.94 | 3069.63 | 3064.53 | 3066.65 | 2023-12-11 |
| 2024 Q1 | 3081.2 | 3073.2 | 3068.76 | not drilled | 3068.03 | 3069.7 | 3064.63 | 3066.65 | 2024-03-11 |
| 2024 Q2 | 3080.88 | 3072.68 | 3068.34 | not drilled | 3067.67 | 3069.32 | 3064.26 | 3066.32 | 2024-06-17 |
| 2024 Q3 | 3080.34 | 3072.21 | 3067.73 | not drilled | 3066.97 | 3068.57 | 3063.81 | 3065.58 | 2024-09-16 |
| 2024 Q4 | 3080.62 | 3072.42 | 3068.05 | not drilled | 3067.21 | 3068.85 | 3063.81 | 3065.88 | 2024-12-16 |
| 2025 Q1 | 3080.74 | 3072.56 | 3068.02 | not drilled | 3067.19 | 3068.84 | 3064.1 | 3065.99 | 2025-03-17 |
| 2025 Q2 | 3080.31 | 3072.26 | 3067.51 | not drilled | 3066.73 | 3068.37 | 3063.79 | 3065.61 | 2025-06-16 |
| 2025 Q3 | 3079.95 | 3071.6 | dry | not drilled | 3066.25 | 3067.91 | 3063.09 | 3065.03 | 2025-09-15 |
| 2025 Q4 | 3080.08 | 3071.83 | dry | not drilled | 3066.25 | 3068.13 | 3063.19 | 3065.3 | 2025-12-15 |
| 2026 Q1 | 3080.25 | 3072 | plugged | 3067.26 | 3066.35 | 3068.07 | 3063.44 | 3065.28 | 2026-03-16 |
| 2026 Q2 | 3079.93 | 3071.59 | plugged | 3066.79 | 3065.82 | 3067.54 | 3062.94 | 3065.01 | 2026-06-15 |
| 2026 Q3 | 3079.3 | 3071.02 | plugged | 3066.15 | 3065.36 | 3067.11 | 3062.48 | 3064.47 | 2026-09-14 |
| Change, Sept 2021 to Sept 2026 | -2.47 | -2.99 | n/a | n/a | -4.2 | -4.03 | -3.19 | -3.14 |   |

**Sheet: Fig 5 Nitrogen**

| Figure 5: nitrogen applied, lb/ac per calendar year |   |   |   |   |   |
|---|---|---|---|---|---|
| Adds up Monthly N. |   |   |   |   |   |
| Year | P1 | P2 | P3 | P4 | Note |
| 2021 | 261.975 | 317.993 | 245.968 | 147.989 |   |
| 2022 | 270.941 | 369.002 | 227.98 | 156.985 |   |
| 2023 | 268.063 | 356.999 | 259 | 171.103 |   |
| 2024 | 281.016 | 232.004 | 271.938 | 283.983 |   |
| 2025 | 286.998 | 188.007 | 281.03 | 333.952 |   |
| 2026 | 247.983 | 141.001 | 238.998 | 297.017 | Partial year, January to September |
| Plan limit, lb/ac per calendar year | 350 | 300 | 350 | 350 |   |
| Over (+) or under (-) the limit |   |   |   |   |   |
| 2021 | -88.0254 | 17.9929 | -104.032 | -202.011 |   |
| 2022 | -79.0592 | 69.0018 | -122.02 | -193.015 |   |
| 2023 | -81.9369 | 56.9992 | -90.9999 | -178.897 |   |
| 2024 | -68.9844 | -67.9957 | -78.0624 | -66.0168 |   |
| 2025 | -63.0021 | -111.993 | -68.9698 | -16.0478 |   |
| 2026 | -102.017 | -158.999 | -111.002 | -52.9833 |   |
| Year-end check for 2026 (not in the packet) |   |   |   |   |   |
| January to September 2026 | 247.983 | 141.001 | 238.998 | 297.017 |   |
| October to December 2025 | 45.2204 | 25.9548 | 44.4146 | 53.8509 |   |
| 2026 total if this fall matches last fall | 293.203 | 166.956 | 283.413 | 350.868 |   |
| Left before the limit at September 30 | 102.017 | 158.999 | 111.002 | 52.9833 |   |

**Sheet: Nitrate data**

| Nitrate: every normal sample |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Plotted value = reported result x factor. Factor is 0.2259 where the lab reported nitrate as NO3. |   |   |   |   |   |   |   |   |   |   |
| Well | Quarter | Sample date | Sample ID as reported | Analyte as reported | Result as reported | Qualifier | Factor | Plotted value | Lab | Source |
| MW-1 | 2021 Q1 | 2021-03-16 | MW-01 | Nitrate as NO3 | 23.1 |   | 0.2259 | 5.2183 | HPT | Database |
| MW-2 | 2021 Q1 | 2021-03-16 | MW-02 | Nitrate as NO3 | 34.6 |   | 0.2259 | 7.8161 | HPT | Database |
| MW-3 | 2021 Q1 | 2021-03-16 | MW-03 | Nitrate as NO3 | 28.4 |   | 0.2259 | 6.4156 | HPT | Database |
| MW-4 | 2021 Q1 | 2021-03-16 | MW-04 | Nitrate as NO3 | 52.5 |   | 0.2259 | 11.8598 | HPT | Database |
| MW-5 | 2021 Q1 | 2021-03-17 | MW-05 | Nitrate as NO3 | 39.9 |   | 0.2259 | 9.0134 | HPT | Database |
| MW-6 | 2021 Q1 | 2021-03-17 | MW-06 | Nitrate as NO3 | 26.7 |   | 0.2259 | 6.0315 | HPT | Database |
| MW-7 | 2021 Q1 | 2021-03-17 | MW-07 | Nitrate as NO3 | 29.8 |   | 0.2259 | 6.7318 | HPT | Database |
| DW-1 | 2021 Q1 | 2021-03-17 | DW-01 | Nitrate as NO3 | 30.3 |   | 0.2259 | 6.8448 | HPT | Database |
| DW-2 | 2021 Q1 | 2021-03-17 | DW-02 | Nitrate as NO3 | 23.6 |   | 0.2259 | 5.3312 | HPT | Database |
| MW-1 | 2021 Q2 | 2021-06-15 | MW-01 | Nitrate as NO3 | 23.5 |   | 0.2259 | 5.3087 | HPT | Database |
| MW-2 | 2021 Q2 | 2021-06-15 | MW-02 | Nitrate as NO3 | 35.4 |   | 0.2259 | 7.9969 | HPT | Database |
| MW-3 | 2021 Q2 | 2021-06-15 | MW-03 | Nitrate as NO3 | 28.1 |   | 0.2259 | 6.3478 | HPT | Database |
| MW-4 | 2021 Q2 | 2021-06-15 | MW-04 | Nitrate as NO3 | 52.5 |   | 0.2259 | 11.8598 | HPT | Database |
| MW-5 | 2021 Q2 | 2021-06-16 | MW-05 | Nitrate as NO3 | 39.8 |   | 0.2259 | 8.9908 | HPT | Database |
| MW-6 | 2021 Q2 | 2021-06-16 | MW-06 | Nitrate as NO3 | 27.1 |   | 0.2259 | 6.1219 | HPT | Database |
| MW-7 | 2021 Q2 | 2021-06-16 | MW-07 | Nitrate as NO3 | 30.4 |   | 0.2259 | 6.8674 | HPT | Database |
| DW-1 | 2021 Q2 | 2021-06-16 | DW-01 | Nitrate as NO3 | 30.5 |   | 0.2259 | 6.8899 | HPT | Database |
| DW-2 | 2021 Q2 | 2021-06-16 | DW-02 | Nitrate as NO3 | 23.8 |   | 0.2259 | 5.3764 | HPT | Database |
| MW-1 | 2021 Q3 | 2021-09-14 | MW-01 | Nitrate as NO3 | 23.7 |   | 0.2259 | 5.3538 | HPT | Database |
| MW-2 | 2021 Q3 | 2021-09-14 | MW-02 | Nitrate as NO3 | 34.9 |   | 0.2259 | 7.8839 | HPT | Database |
| MW-3 | 2021 Q3 | 2021-09-14 | MW-03 | Nitrate as NO3 | 27.9 |   | 0.2259 | 6.3026 | HPT | Database |
| MW-4 | 2021 Q3 | 2021-09-14 | MW-04 | Nitrate as NO3 | 54.7 |   | 0.2259 | 12.3567 | HPT | Database |
| MW-5 | 2021 Q3 | 2021-09-15 | MW-05 | Nitrate as NO3 | 42 |   | 0.2259 | 9.4878 | HPT | Database |
| MW-6 | 2021 Q3 | 2021-09-15 | MW-06 | Nitrate as NO3 | 27.4 |   | 0.2259 | 6.1897 | HPT | Database |
| MW-7 | 2021 Q3 | 2021-09-15 | MW-07 | Nitrate as NO3 | 30.5 |   | 0.2259 | 6.8899 | HPT | Database |
| DW-1 | 2021 Q3 | 2021-09-15 | DW-01 | Nitrate as NO3 | 30.8 |   | 0.2259 | 6.9577 | HPT | Database |
| DW-2 | 2021 Q3 | 2021-09-15 | DW-02 | Nitrate as NO3 | 25.1 |   | 0.2259 | 5.6701 | HPT | Database |
| MW-1 | 2021 Q4 | 2021-12-14 | MW-01 | Nitrate as NO3 | 22.9 |   | 0.2259 | 5.1731 | HPT | Database |
| MW-2 | 2021 Q4 | 2021-12-14 | MW-02 | Nitrate as NO3 | 35.8 |   | 0.2259 | 8.0872 | HPT | Database |
| MW-3 | 2021 Q4 | 2021-12-14 | MW-03 | Nitrate as NO3 | 28.5 |   | 0.2259 | 6.4382 | HPT | Database |
| MW-4 | 2021 Q4 | 2021-12-14 | MW-04 | Nitrate as NO3 | 57.8 |   | 0.2259 | 13.057 | HPT | Database |
| MW-5 | 2021 Q4 | 2021-12-15 | MW-05 | Nitrate as NO3 | 41.9 |   | 0.2259 | 9.4652 | HPT | Database |
| MW-6 | 2021 Q4 | 2021-12-15 | MW-06 | Nitrate as NO3 | 27.8 |   | 0.2259 | 6.28 | HPT | Database |
| MW-7 | 2021 Q4 | 2021-12-15 | MW-07 | Nitrate as NO3 | 30.2 |   | 0.2259 | 6.8222 | HPT | Database |
| DW-1 | 2021 Q4 | 2021-12-15 | DW-01 | Nitrate as NO3 | 32.1 |   | 0.2259 | 7.2514 | HPT | Database |
| DW-2 | 2021 Q4 | 2021-12-15 | DW-02 | Nitrate as NO3 | 24.2 |   | 0.2259 | 5.4668 | HPT | Database |
| MW-1 | 2022 Q1 | 2022-03-15 | MW-1 | Nitrate+Nitrite as N | 5.15 |   | 1 | 5.15 | SPAL | Database |
| MW-2 | 2022 Q1 | 2022-03-15 | MW-2 | Nitrate+Nitrite as N | 7.9 |   | 1 | 7.9 | SPAL | Database |
| MW-3 | 2022 Q1 | 2022-03-15 | MW-3 | Nitrate+Nitrite as N | 6.44 |   | 1 | 6.44 | SPAL | Database |
| MW-4 | 2022 Q1 | 2022-03-15 | MW-4 | Nitrate+Nitrite as N | 13.5 |   | 1 | 13.5 | SPAL | Database |
| MW-5 | 2022 Q1 | 2022-03-16 | MW-5 | Nitrate+Nitrite as N | 9.47 |   | 1 | 9.47 | SPAL | Database |
| MW-6 | 2022 Q1 | 2022-03-16 | MW-6 | Nitrate+Nitrite as N | 6.02 |   | 1 | 6.02 | SPAL | Database |
| MW-7 | 2022 Q1 | 2022-03-16 | MW-7 | Nitrate+Nitrite as N | 7.05 |   | 1 | 7.05 | SPAL | Database |
| DW-1 | 2022 Q1 | 2022-03-16 | DW-1 | Nitrate+Nitrite as N | 7.08 |   | 1 | 7.08 | SPAL | Database |
| DW-2 | 2022 Q1 | 2022-03-16 | DW-2 | Nitrate+Nitrite as N | 5.43 |   | 1 | 5.43 | SPAL | Database |
| MW-1 | 2022 Q2 | 2022-06-14 | MW-1 | Nitrate+Nitrite as N | 5.27 |   | 1 | 5.27 | SPAL | Database |
| MW-2 | 2022 Q2 | 2022-06-14 | MW-2 | Nitrate+Nitrite as N | 8.06 |   | 1 | 8.06 | SPAL | Database |
| MW-3 | 2022 Q2 | 2022-06-14 | MW-3 | Nitrate+Nitrite as N | 6.55 |   | 1 | 6.55 | SPAL | Database |
| MW-4 | 2022 Q2 | 2022-06-14 | MW-4 | Nitrate+Nitrite as N | 13.9 |   | 1 | 13.9 | SPAL | Database |
| MW-5 | 2022 Q2 | 2022-06-15 | MW-5 | Nitrate+Nitrite as N | 10.2 |   | 1 | 10.2 | SPAL | Database |
| MW-6 | 2022 Q2 | 2022-06-15 | MW-6 | Nitrate+Nitrite as N | 6.2 |   | 1 | 6.2 | SPAL | Database |
| MW-7 | 2022 Q2 | 2022-06-15 | MW-7 | Nitrate+Nitrite as N | 7.13 |   | 1 | 7.13 | SPAL | Database |
| DW-1 | 2022 Q2 | 2022-06-15 | DW-1 | Nitrate+Nitrite as N | 7.04 |   | 1 | 7.04 | SPAL | Database |
| DW-2 | 2022 Q2 | 2022-06-15 | DW-2 | Nitrate+Nitrite as N | 5.5 |   | 1 | 5.5 | SPAL | Database |
| MW-1 | 2022 Q3 | 2022-09-13 | MW-1 | Nitrate+Nitrite as N | 5.32 |   | 1 | 5.32 | SPAL | Database |
| MW-2 | 2022 Q3 | 2022-09-13 | MW-2 | Nitrate+Nitrite as N | 7.89 |   | 1 | 7.89 | SPAL | Database |
| MW-3 | 2022 Q3 | 2022-09-13 | MW-3 | Nitrate+Nitrite as N | 6.64 |   | 1 | 6.64 | SPAL | Database |

… (147 more rows in the original file)

**Sheet: Chloride data**

| Chloride: every normal sample |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Plotted value = reported result. |   |   |   |   |   |   |   |   |   |   |
| Well | Quarter | Sample date | Sample ID as reported | Analyte as reported | Result as reported | Qualifier | Factor | Plotted value | Lab | Source |
| MW-1 | 2021 Q1 | 2021-03-16 | MW-01 | Chloride | 41.1 |   | 1 | 41.1 | HPT | Database |
| MW-2 | 2021 Q1 | 2021-03-16 | MW-02 | Chloride | 119 |   | 1 | 119 | HPT | Database |
| MW-3 | 2021 Q1 | 2021-03-16 | MW-03 | Chloride | 97 |   | 1 | 97 | HPT | Database |
| MW-4 | 2021 Q1 | 2021-03-16 | MW-04 | Chloride | 201 |   | 1 | 201 | HPT | Database |
| MW-5 | 2021 Q1 | 2021-03-17 | MW-05 | Chloride | 139 |   | 1 | 139 | HPT | Database |
| MW-6 | 2021 Q1 | 2021-03-17 | MW-06 | Chloride | 64 |   | 1 | 64 | HPT | Database |
| MW-7 | 2021 Q1 | 2021-03-17 | MW-07 | Chloride | 81.4 |   | 1 | 81.4 | HPT | Database |
| DW-1 | 2021 Q1 | 2021-03-17 | DW-01 | Chloride | 69.9 |   | 1 | 69.9 | HPT | Database |
| DW-2 | 2021 Q1 | 2021-03-17 | DW-02 | Chloride | 50.2 |   | 1 | 50.2 | HPT | Database |
| MW-1 | 2021 Q2 | 2021-06-15 | MW-01 | Chloride | 41.9 |   | 1 | 41.9 | HPT | Database |
| MW-2 | 2021 Q2 | 2021-06-15 | MW-02 | Chloride | 121 |   | 1 | 121 | HPT | Database |
| MW-3 | 2021 Q2 | 2021-06-15 | MW-03 | Chloride | 98.4 |   | 1 | 98.4 | HPT | Database |
| MW-4 | 2021 Q2 | 2021-06-15 | MW-04 | Chloride | 211 |   | 1 | 211 | HPT | Database |
| MW-5 | 2021 Q2 | 2021-06-16 | MW-05 | Chloride | 145 |   | 1 | 145 | HPT | Database |
| MW-6 | 2021 Q2 | 2021-06-16 | MW-06 | Chloride | 64.2 |   | 1 | 64.2 | HPT | Database |
| MW-7 | 2021 Q2 | 2021-06-16 | MW-07 | Chloride | 83.2 |   | 1 | 83.2 | HPT | Database |
| DW-1 | 2021 Q2 | 2021-06-16 | DW-01 | Chloride | 69.6 |   | 1 | 69.6 | HPT | Database |
| DW-2 | 2021 Q2 | 2021-06-16 | DW-02 | Chloride | 48.8 |   | 1 | 48.8 | HPT | Database |
| MW-1 | 2021 Q3 | 2021-09-14 | MW-01 | Chloride | 43.2 |   | 1 | 43.2 | HPT | Database |
| MW-2 | 2021 Q3 | 2021-09-14 | MW-02 | Chloride | 128 |   | 1 | 128 | HPT | Database |
| MW-3 | 2021 Q3 | 2021-09-14 | MW-03 | Chloride | 99.1 |   | 1 | 99.1 | HPT | Database |
| MW-4 | 2021 Q3 | 2021-09-14 | MW-04 | Chloride | 215 |   | 1 | 215 | HPT | Database |
| MW-5 | 2021 Q3 | 2021-09-15 | MW-05 | Chloride | 151 |   | 1 | 151 | HPT | Database |
| MW-6 | 2021 Q3 | 2021-09-15 | MW-06 | Chloride | 64.7 |   | 1 | 64.7 | HPT | Database |
| MW-7 | 2021 Q3 | 2021-09-15 | MW-07 | Chloride | 82.8 |   | 1 | 82.8 | HPT | Database |
| DW-1 | 2021 Q3 | 2021-09-15 | DW-01 | Chloride | 72 |   | 1 | 72 | HPT | Database |
| DW-2 | 2021 Q3 | 2021-09-15 | DW-02 | Chloride | 48.8 |   | 1 | 48.8 | HPT | Database |
| MW-1 | 2021 Q4 | 2021-12-14 | MW-01 | Chloride | 41.8 |   | 1 | 41.8 | HPT | Database |
| MW-2 | 2021 Q4 | 2021-12-14 | MW-02 | Chloride | 130 |   | 1 | 130 | HPT | Database |
| MW-3 | 2021 Q4 | 2021-12-14 | MW-03 | Chloride | 97.9 |   | 1 | 97.9 | HPT | Database |
| MW-4 | 2021 Q4 | 2021-12-14 | MW-04 | Chloride | 219 |   | 1 | 219 | HPT | Database |
| MW-5 | 2021 Q4 | 2021-12-15 | MW-05 | Chloride | 157 |   | 1 | 157 | HPT | Database |
| MW-6 | 2021 Q4 | 2021-12-15 | MW-06 | Chloride | 66.4 |   | 1 | 66.4 | HPT | Database |
| MW-7 | 2021 Q4 | 2021-12-15 | MW-07 | Chloride | 81.1 |   | 1 | 81.1 | HPT | Database |
| DW-1 | 2021 Q4 | 2021-12-15 | DW-01 | Chloride | 75.2 |   | 1 | 75.2 | HPT | Database |
| DW-2 | 2021 Q4 | 2021-12-15 | DW-02 | Chloride | 48.7 |   | 1 | 48.7 | HPT | Database |
| MW-1 | 2022 Q1 | 2022-03-15 | MW-1 | Chloride | 41.9 |   | 1 | 41.9 | SPAL | Database |
| MW-2 | 2022 Q1 | 2022-03-15 | MW-2 | Chloride | 130 |   | 1 | 130 | SPAL | Database |
| MW-3 | 2022 Q1 | 2022-03-15 | MW-3 | Chloride | 96.7 |   | 1 | 96.7 | SPAL | Database |
| MW-4 | 2022 Q1 | 2022-03-15 | MW-4 | Chloride | 242 |   | 1 | 242 | SPAL | Database |
| MW-5 | 2022 Q1 | 2022-03-16 | MW-5 | Chloride | 161 |   | 1 | 161 | SPAL | Database |
| MW-6 | 2022 Q1 | 2022-03-16 | MW-6 | Chloride | 65.5 |   | 1 | 65.5 | SPAL | Database |
| MW-7 | 2022 Q1 | 2022-03-16 | MW-7 | Chloride | 83 |   | 1 | 83 | SPAL | Database |
| DW-1 | 2022 Q1 | 2022-03-16 | DW-1 | Chloride | 75.1 |   | 1 | 75.1 | SPAL | Database |
| DW-2 | 2022 Q1 | 2022-03-16 | DW-2 | Chloride | 49 |   | 1 | 49 | SPAL | Database |
| MW-1 | 2022 Q2 | 2022-06-14 | MW-1 | Chloride | 42.9 |   | 1 | 42.9 | SPAL | Database |
| MW-2 | 2022 Q2 | 2022-06-14 | MW-2 | Chloride | 129 |   | 1 | 129 | SPAL | Database |
| MW-3 | 2022 Q2 | 2022-06-14 | MW-3 | Chloride | 97.9 |   | 1 | 97.9 | SPAL | Database |
| MW-4 | 2022 Q2 | 2022-06-14 | MW-4 | Chloride | 247 |   | 1 | 247 | SPAL | Database |
| MW-5 | 2022 Q2 | 2022-06-15 | MW-5 | Chloride | 170 |   | 1 | 170 | SPAL | Database |
| MW-6 | 2022 Q2 | 2022-06-15 | MW-6 | Chloride | 67.4 |   | 1 | 67.4 | SPAL | Database |
| MW-7 | 2022 Q2 | 2022-06-15 | MW-7 | Chloride | 82.9 |   | 1 | 82.9 | SPAL | Database |
| DW-1 | 2022 Q2 | 2022-06-15 | DW-1 | Chloride | 75 |   | 1 | 75 | SPAL | Database |
| DW-2 | 2022 Q2 | 2022-06-15 | DW-2 | Chloride | 49.9 |   | 1 | 49.9 | SPAL | Database |
| MW-1 | 2022 Q3 | 2022-09-13 | MW-1 | Chloride | 42.3 |   | 1 | 42.3 | SPAL | Database |
| MW-2 | 2022 Q3 | 2022-09-13 | MW-2 | Chloride | 134 |   | 1 | 134 | SPAL | Database |
| MW-3 | 2022 Q3 | 2022-09-13 | MW-3 | Chloride | 99 |   | 1 | 99 | SPAL | Database |

… (147 more rows in the original file)

**Sheet: Water level data**

| Water levels: every gauging |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Elevation = top of casing minus depth to water. The last two columns check the result against the elevation already in the database. |   |   |   |   |   |   |   |   |   |
| Well | Quarter | Date gauged | Top of casing, ft NAVD88 | Depth to water, ft below top of casing | Elevation, ft NAVD88 | Elevation in database | Difference | Source | Note |
| MW-1 | 2021 Q1 | 2021-03-15 | 3126.42 | 43.65 | 3082.77 | 3082.77 | 0 | Database |   |
| MW-2 | 2021 Q1 | 2021-03-15 | 3121.87 | 46.96 | 3074.91 | 3074.91 | 0 | Database |   |
| MW-3 | 2021 Q1 | 2021-03-15 | 3117.95 | 46.84 | 3071.11 | 3071.11 | 0 | Database |   |
| MW-4 | 2021 Q1 | 2021-03-15 | 3117.26 | 46.63 | 3070.63 | 3070.63 | 0 | Database |   |
| MW-5 | 2021 Q1 | 2021-03-15 | 3119.08 | 47.05 | 3072.03 | 3072.03 | 0 | Database |   |
| MW-6 | 2021 Q1 | 2021-03-15 | 3113.74 | 46.98 | 3066.76 | 3066.76 | 0 | Database |   |
| MW-7 | 2021 Q1 | 2021-03-15 | 3115.66 | 46.97 | 3068.69 | 3068.69 | 0 | Database |   |
| MW-1 | 2021 Q2 | 2021-06-14 | 3126.42 | 44.13 | 3082.29 | 3082.29 | 0 | Database |   |
| MW-2 | 2021 Q2 | 2021-06-14 | 3121.87 | 47.31 | 3074.56 | 3074.56 | 0 | Database |   |
| MW-3 | 2021 Q2 | 2021-06-14 | 3117.95 | 47.25 | 3070.7 | 3070.7 | 0 | Database |   |
| MW-4 | 2021 Q2 | 2021-06-14 | 3117.26 | 47.13 | 3070.13 | 3070.13 | 0 | Database |   |
| MW-5 | 2021 Q2 | 2021-06-14 | 3119.08 | 47.42 | 3071.66 | 3071.66 | 0 | Database |   |
| MW-6 | 2021 Q2 | 2021-06-14 | 3113.74 | 47.47 | 3066.27 | 3066.27 | 0 | Database |   |
| MW-7 | 2021 Q2 | 2021-06-14 | 3115.66 | 47.47 | 3068.19 | 3068.19 | 0 | Database |   |
| MW-1 | 2021 Q3 | 2021-09-13 | 3126.42 | 44.65 | 3081.77 | 3081.77 | 0 | Database |   |
| MW-2 | 2021 Q3 | 2021-09-13 | 3121.87 | 47.86 | 3074.01 | 3074.01 | 0 | Database |   |
| MW-3 | 2021 Q3 | 2021-09-13 | 3117.95 | 47.85 | 3070.1 | 3070.1 | 0 | Database |   |
| MW-4 | 2021 Q3 | 2021-09-13 | 3117.26 | 47.7 | 3069.56 | 3069.56 | 0 | Database |   |
| MW-5 | 2021 Q3 | 2021-09-13 | 3119.08 | 47.94 | 3071.14 | 3071.14 | 0 | Database |   |
| MW-6 | 2021 Q3 | 2021-09-13 | 3113.74 | 48.07 | 3065.67 | 3065.67 | 0 | Database |   |
| MW-7 | 2021 Q3 | 2021-09-13 | 3115.66 | 48.05 | 3067.61 | 3067.61 | 0 | Database |   |
| MW-1 | 2021 Q4 | 2021-12-13 | 3126.42 | 44.45 | 3081.97 | 3081.97 | 0 | Database |   |
| MW-2 | 2021 Q4 | 2021-12-13 | 3121.87 | 47.61 | 3074.26 | 3074.26 | 0 | Database |   |
| MW-3 | 2021 Q4 | 2021-12-13 | 3117.95 | 47.71 | 3070.24 | 3070.24 | 0 | Database |   |
| MW-4 | 2021 Q4 | 2021-12-13 | 3117.26 | 47.56 | 3069.7 | 3069.7 | 0 | Database |   |
| MW-5 | 2021 Q4 | 2021-12-13 | 3119.08 | 47.9 | 3071.18 | 3071.18 | 0 | Database |   |
| MW-6 | 2021 Q4 | 2021-12-13 | 3113.74 | 47.86 | 3065.88 | 3065.88 | 0 | Database |   |
| MW-7 | 2021 Q4 | 2021-12-13 | 3115.66 | 47.75 | 3067.91 | 3067.91 | 0 | Database |   |
| MW-1 | 2022 Q1 | 2022-03-14 | 3126.42 | 44.18 | 3082.24 | 3082.24 | 0 | Database |   |
| MW-2 | 2022 Q1 | 2022-03-14 | 3121.87 | 47.47 | 3074.4 | 3074.4 | 0 | Database |   |
| MW-3 | 2022 Q1 | 2022-03-14 | 3117.95 | 47.6 | 3070.35 | 3070.35 | 0 | Database |   |
| MW-4 | 2022 Q1 | 2022-03-14 | 3117.26 | 47.51 | 3069.75 | 3069.75 | 0 | Database |   |
| MW-5 | 2022 Q1 | 2022-03-14 | 3119.08 | 47.73 | 3071.35 | 3071.35 | 0 | Database |   |
| MW-6 | 2022 Q1 | 2022-03-14 | 3113.74 | 47.61 | 3066.13 | 3066.13 | 0 | Database |   |
| MW-7 | 2022 Q1 | 2022-03-14 | 3115.66 | 47.69 | 3067.97 | 3067.97 | 0 | Database |   |
| MW-1 | 2022 Q2 | 2022-06-13 | 3126.42 | 44.69 | 3081.73 | 3081.73 | 0 | Database |   |
| MW-2 | 2022 Q2 | 2022-06-13 | 3121.87 | 47.87 | 3074 | 3074 | 0 | Database |   |
| MW-3 | 2022 Q2 | 2022-06-13 | 3117.95 | 48.02 | 3069.93 | 3069.93 | 0 | Database |   |
| MW-4 | 2022 Q2 | 2022-06-13 | 3117.26 | 47.98 | 3069.28 | 3069.28 | 0 | Database |   |
| MW-5 | 2022 Q2 | 2022-06-13 | 3119.08 | 48.23 | 3070.85 | 3070.85 | 0 | Database |   |
| MW-6 | 2022 Q2 | 2022-06-13 | 3113.74 | 48.14 | 3065.6 | 3065.6 | 0 | Database |   |
| MW-7 | 2022 Q2 | 2022-06-13 | 3115.66 | 48.16 | 3067.5 | 3067.5 | 0 | Database |   |
| MW-1 | 2022 Q3 | 2022-09-12 | 3126.42 | 45.17 | 3081.25 | 3081.25 | 0 | Database |   |
| MW-2 | 2022 Q3 | 2022-09-12 | 3121.87 | 48.45 | 3073.42 | 3073.42 | 0 | Database |   |
| MW-3 | 2022 Q3 | 2022-09-12 | 3117.95 | 48.59 | 3069.36 | 3069.36 | 0 | Database |   |
| MW-4 | 2022 Q3 | 2022-09-12 | 3117.26 | 48.61 | 3068.65 | 3068.65 | 0 | Database |   |
| MW-5 | 2022 Q3 | 2022-09-12 | 3119.08 | 48.86 | 3070.22 | 3070.22 | 0 | Database |   |
| MW-6 | 2022 Q3 | 2022-09-12 | 3113.74 | 48.56 | 3065.18 | 3065.18 | 0 | Database |   |
| MW-7 | 2022 Q3 | 2022-09-12 | 3115.66 | 48.63 | 3067.03 | 3067.03 | 0 | Database |   |
| MW-1 | 2022 Q4 | 2022-12-12 | 3126.42 | 44.84 | 3081.58 | 3081.58 | 0 | Database |   |
| MW-2 | 2022 Q4 | 2022-12-12 | 3121.87 | 48.33 | 3073.54 | 3073.54 | 0 | Database |   |
| MW-3 | 2022 Q4 | 2022-12-12 | 3117.95 | 48.38 | 3069.57 | 3069.57 | 0 | Database |   |
| MW-4 | 2022 Q4 | 2022-12-12 | 3117.26 | 48.41 | 3068.85 | 3068.85 | 0 | Database |   |
| MW-5 | 2022 Q4 | 2022-12-12 | 3119.08 | 48.66 | 3070.42 | 3070.42 | 0 | Database |   |
| MW-6 | 2022 Q4 | 2022-12-12 | 3113.74 | 48.51 | 3065.23 | 3065.23 | 0 | Database |   |
| MW-7 | 2022 Q4 | 2022-12-12 | 3115.66 | 48.55 | 3067.11 | 3067.11 | 0 | Database |   |
| MW-1 | 2023 Q1 | 2023-03-13 | 3126.42 | 44.76 | 3081.66 | 3081.66 | 0 | Database |   |

… (104 more rows in the original file)

**Sheet: Monthly N**

| Nitrogen applied by month |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| lb/ac = thousand gallons / 1,000 x total N (mg/L) x 8.34 / acres irrigated. |   |   |   |   |   |   |   |   |   |   |   |
| Acres irrigated |   |   |   |   |   |   | 121.4 | 120.6 | 118.2 | 122 |   |
| Month | Year | P1, kgal | P2, kgal | P3, kgal | P4, kgal | Total N, mg/L | P1, lb/ac | P2, lb/ac | P3, lb/ac | P4, lb/ac | Remark in the log |
| 2021-01-01 | 2021 | 2490 | 2710 | 2110 | 1440 | 53.7 | 9.1859 | 10.0638 | 7.9948 | 5.2862 |   |
| 2021-02-01 | 2021 | 1780 | 1990 | 1440 | 920 | 56.2 | 6.8723 | 7.7341 | 5.7101 | 3.5345 | Pivots froze, down 2/11-2/21 |
| 2021-03-01 | 2021 | 6220 | 7560 | 5920 | 3450 | 46.5 | 19.8697 | 24.3105 | 19.4233 | 10.9668 |   |
| 2021-04-01 | 2021 | 7660 | 8600 | 7160 | 4190 | 51.8 | 27.2587 | 30.8068 | 26.1693 | 14.8371 |   |
| 2021-05-01 | 2021 | 9860 | 11990 | 7070 | 5930 | 46 | 31.1589 | 38.1413 | 22.947 | 18.6474 |   |
| 2021-06-01 | 2021 | 10430 | 11760 | 9210 | 5840 | 49.2 | 35.2531 | 40.0121 | 31.9723 | 19.6419 |   |
| 2021-07-01 | 2021 | 10950 | 12750 | 11580 | 6530 | 44.3 | 33.3246 | 39.06 | 36.196 | 19.7753 |   |
| 2021-08-01 | 2021 | 10810 | 14490 | 8640 | 5530 | 45.1 | 33.4927 | 45.1922 | 27.4941 | 17.0494 |   |
| 2021-09-01 | 2021 | 6590 | 10290 | 8170 | 4620 | 44.1 | 19.9651 | 31.3814 | 25.422 | 13.9279 |   |
| 2021-10-01 | 2021 | 5610 | 6800 | 5210 | 3430 | 48.2 | 18.5762 | 22.666 | 17.7188 | 11.3018 |   |
| 2021-11-01 | 2021 | 4030 | 3990 | 3750 | 1950 | 53 | 14.6733 | 14.624 | 14.0235 | 7.0651 |   |
| 2021-12-01 | 2021 | 3630 | 4090 | 3120 | 1760 | 49.5 | 12.3441 | 14.0006 | 10.897 | 5.9556 |   |
| 2022-01-01 | 2022 | 3180 | 3690 | 2450 | 1390 | 50 | 10.9231 | 12.759 | 8.6434 | 4.7511 |   |
| 2022-02-01 | 2022 | 3590 | 4550 | 3110 | 1830 | 50 | 12.3314 | 15.7326 | 10.9718 | 6.255 | Composite bottle broke. Jan TN carried forward |
| 2022-03-01 | 2022 | 6030 | 8080 | 4620 | 3800 | 47.2 | 19.5527 | 26.3738 | 15.3862 | 12.2612 |   |
| 2022-04-01 | 2022 | 8630 | 12280 | 7430 | 4740 | 45.3 | 26.8569 | 38.4694 | 23.7485 | 14.6785 |   |
| 2022-05-01 | 2022 | 11240 | 11730 | 8160 | 6180 | 44.7 | 34.5161 | 36.2597 | 25.7363 | 18.8844 |   |
| 2022-06-01 | 2022 | 10050 | 14100 | 9040 | 5850 | 45.5 | 31.4141 | 44.3659 | 29.0221 | 18.1959 |   |
| 2022-07-01 | 2022 | 10250 | 12700 | 7920 | 6050 | 50.3 | 35.4192 | 44.1764 | 28.1088 | 20.8032 | P3 meter out 7/6-7/19, volume from pump hours |
| 2022-08-01 | 2022 | 8720 | 15440 | 8290 | 5960 | 48.1 | 28.8144 | 51.3584 | 28.1351 | 19.5974 |   |
| 2022-09-01 | 2022 | 8840 | 10630 | 5720 | 4480 | 43.3 | 26.2959 | 31.8302 | 17.4756 | 13.2609 |   |
| 2022-10-01 | 2022 | 5820 | 8240 | 5800 | 3810 | 47.4 | 18.9517 | 27.01 | 19.3979 | 12.3455 |   |
| 2022-11-01 | 2022 | 3750 | 5800 | 3090 | 2440 | 52 | 13.3962 | 20.8569 | 11.3373 | 8.6736 |   |
| 2022-12-01 | 2022 | 3580 | 5650 | 2800 | 2100 | 50.7 | 12.4692 | 19.8096 | 10.0165 | 7.2784 |   |
| 2023-01-01 | 2023 | 2890 | 4020 | 2710 | 1840 | 50 | 9.9269 | 13.9 | 9.5607 | 6.2892 |   |
| 2023-02-01 | 2023 | 4170 | 3870 | 3760 | 2250 | 50.1 | 14.3523 | 13.4081 | 13.2915 | 7.706 |   |
| 2023-03-01 | 2023 | 6360 | 8700 | 5660 | 3690 | 47.9 | 20.9286 | 28.8186 | 19.1294 | 12.0828 |   |
| 2023-04-01 | 2023 | 6730 | 8150 | 8510 | 4900 | 49.7 | 22.9783 | 28.0113 | 29.8425 | 16.6479 |   |
| 2023-05-01 | 2023 | 9610 | 13100 | 7500 | 5710 | 47.7 | 31.4912 | 43.2124 | 25.2423 | 18.6192 |   |
| 2023-06-01 | 2023 | 10130 | 15820 | 10760 | 6440 | 45.7 | 31.8034 | 49.9967 | 34.6958 | 20.1191 |   |
| 2023-07-01 | 2023 | 10950 | 12310 | 9440 | 7640 | 49.4 | 37.1611 | 42.0537 | 32.9039 | 25.8004 |   |
| 2023-08-01 | 2023 | 10170 | 12110 | 7820 | 6620 | 51.1 | 35.7017 | 42.7941 | 28.1953 | 23.1252 |   |
| 2023-09-01 | 2023 | 6260 | 9370 | 6410 | 4010 | 50.2 | 21.5886 | 32.5284 | 22.7044 | 13.7611 |   |
| 2023-10-01 | 2023 | 5530 | 8980 | 5530 | 3680 | 45.7 | 17.3616 | 28.3799 | 17.8316 | 11.4966 |   |
| 2023-11-01 | 2023 | 2980 | 4430 | 3390 | 2260 | 54.9 | 11.2392 | 16.8188 | 13.1317 | 8.4818 |   |
| 2023-12-01 | 2023 | 3900 | 4890 | 3500 | 2020 | 50.5 | 13.5302 | 17.0773 | 12.4712 | 6.9735 |   |
| 2024-01-01 | 2024 | 2860 | 1840 | 2530 | 2950 | 55.2 | 10.8456 | 7.0239 | 9.8539 | 11.1318 | Started moving water from P2 to P4 (new main to P4) |
| 2024-02-01 | 2024 | 3570 | 3080 | 3030 | 3660 | 51.4 | 12.606 | 10.9479 | 10.9889 | 12.8603 |   |
| 2024-03-01 | 2024 | 6460 | 4650 | 5220 | 5970 | 53.3 | 23.6541 | 17.1395 | 19.6312 | 21.7524 |   |
| 2024-04-01 | 2024 | 7540 | 5400 | 6590 | 8970 | 50.5 | 26.1583 | 18.8584 | 23.4815 | 30.9664 |   |
| 2024-05-01 | 2024 | 10480 | 7970 | 11050 | 9780 | 49.6 | 35.71 | 27.3375 | 38.6716 | 33.1609 |   |
| 2024-06-01 | 2024 | 10420 | 10640 | 9730 | 11510 | 41.5 | 29.7073 | 30.5357 | 28.4911 | 32.6535 |   |
| 2024-07-01 | 2024 | 13650 | 10730 | 12670 | 12870 | 41.7 | 39.1035 | 30.9424 | 37.2787 | 36.6877 |   |
| 2024-08-01 | 2024 | 11060 | 8630 | 8970 | 10800 | 47.7 | 36.2427 | 28.4674 | 30.1897 | 35.2167 |   |
| 2024-09-01 | 2024 | 6920 | 6790 | 7470 | 7610 | 48.2 | 22.914 | 22.6327 | 25.4048 | 25.0748 |   |
| 2024-10-01 | 2024 | 5330 | 4380 | 6290 | 5260 | 49.2 | 18.0152 | 14.9025 | 21.8356 | 17.6912 |   |
| 2024-11-01 | 2024 | 3570 | 3330 | 3400 | 3910 | 54.5 | 13.3663 | 12.5505 | 13.0745 | 14.5673 |   |
| 2024-12-01 | 2024 | 3390 | 2830 | 3390 | 3280 | 54.5 | 12.6924 | 10.666 | 13.036 | 12.2202 |   |
| 2025-01-01 | 2025 | 2940 | 1590 | 2740 | 2520 | 55.7 | 11.2499 | 6.1245 | 10.7685 | 9.5954 |   |
| 2025-02-01 | 2025 | 3290 | 2550 | 3490 | 4460 | 52.8 | 11.9338 | 9.3109 | 13.0019 | 16.0981 |   |
| 2025-03-01 | 2025 | 5560 | 3850 | 6220 | 7510 | 52.1 | 19.9003 | 13.8713 | 22.8653 | 26.7475 |   |
| 2025-04-01 | 2025 | 6510 | 4870 | 6760 | 8300 | 54.3 | 24.2844 | 18.2872 | 25.8997 | 30.8095 |   |
| 2025-05-01 | 2025 | 9120 | 5500 | 7440 | 11760 | 52.2 | 32.7049 | 19.8542 | 27.4026 | 41.9647 |   |
| 2025-06-01 | 2025 | 12670 | 7500 | 12090 | 15990 | 41 | 35.6868 | 21.2649 | 34.9751 | 44.8166 |   |
| 2025-07-01 | 2025 | 13940 | 9420 | 11850 | 14100 | 42.3 | 40.5089 | 27.5556 | 35.3677 | 40.7723 |   |
| 2025-08-01 | 2025 | 11470 | 7390 | 11780 | 11650 | 46.5 | 36.6407 | 23.7638 | 38.6498 | 37.0327 |   |

… (13 more rows in the original file)

**Sheet: Duplicates and blanks**

| Field duplicates and blanks (not on the figures) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Relative difference = difference between the duplicate and its parent, divided by their average. |   |   |   |   |   |   |   |   |   |   |   |
| Sample | Quarter | Sample date | Parent well | Analyte as reported | Duplicate or blank, as reported | Parent, as reported | Factor | Duplicate or blank, as plotted units | Parent, as plotted units | Relative difference | Source |
| DUP-1 | 2021 Q1 | 2021-03-16 | MW-4 | Nitrate as NO3 | 52.5 | 52.5 | 0.2259 | 11.8598 | 11.8598 | 0 | Database |
| DUP-1 | 2021 Q2 | 2021-06-15 | MW-2 | Nitrate as NO3 | 35.3 | 35.4 | 0.2259 | 7.9743 | 7.9969 | 0.0028 | Database |
| DUP-1 | 2021 Q3 | 2021-09-15 | MW-5 | Nitrate as NO3 | 42.2 | 42 | 0.2259 | 9.533 | 9.4878 | 0.0048 | Database |
| DUP-1 | 2021 Q4 | 2021-12-15 | MW-6 | Nitrate as NO3 | 27.5 | 27.8 | 0.2259 | 6.2123 | 6.28 | 0.0108 | Database |
| DUP-1 | 2022 Q1 | 2022-03-15 | MW-1 | Nitrate+Nitrite as N | 5.12 | 5.15 | 1 | 5.12 | 5.15 | 0.0058 | Database |
| DUP-1 | 2022 Q2 | 2022-06-15 | DW-2 | Nitrate+Nitrite as N | 5.59 | 5.5 | 1 | 5.59 | 5.5 | 0.0162 | Database |
| DUP-1 | 2022 Q3 | 2022-09-13 | MW-4 | Nitrate+Nitrite as N | 14.8 | 14.7 | 1 | 14.8 | 14.7 | 0.0068 | Database |
| DUP-1 | 2022 Q4 | 2022-12-13 | MW-4 | Nitrate+Nitrite as N | 14.9 | 15.1 | 1 | 14.9 | 15.1 | 0.0133 | Database |
| DUP-1 | 2023 Q1 | 2023-03-14 | MW-2 | Nitrate+Nitrite as N | 8.3 | 8.2 | 1 | 8.3 | 8.2 | 0.0121 | Database |
| DUP-1 | 2023 Q2 | 2023-06-14 | MW-5 | Nitrate+Nitrite as N | 11.9 | 11.6 | 1 | 11.9 | 11.6 | 0.0255 | Database |
| DUP-1 | 2023 Q3 | 2023-09-13 | MW-6 | Nitrate+Nitrite as N | 6.37 | 6.37 | 1 | 6.37 | 6.37 | 0 | Database |
| DUP-1 | 2023 Q4 | 2023-12-12 | MW-1 | Nitrate+Nitrite as N | 5.28 | 5.32 | 1 | 5.28 | 5.32 | 0.0075 | Database |
| DUP-1 | 2024 Q1 | 2024-03-13 | DW-2 | Nitrate+Nitrite as N | 5.66 | 5.6 | 1 | 5.66 | 5.6 | 0.0107 | Database |
| DUP-1 | 2024 Q2 | 2024-06-18 | MW-4 | Nitrate+Nitrite as N | 17.7 | 18 | 1 | 17.7 | 18 | 0.0168 | Database |
| DUP-1 | 2024 Q3 | 2024-09-17 | MW-4 | Nitrate+Nitrite as N | 17.6 | 17.7 | 1 | 17.6 | 17.7 | 0.0057 | Database |
| DUP-1 | 2024 Q4 | 2024-12-17 | MW-2 | Nitrate+Nitrite as N | 8.17 | 8.18 | 1 | 8.17 | 8.18 | 0.0012 | Database |
| DUP-1 | 2025 Q1 | 2025-03-19 | MW-5 | Nitrate+Nitrite as N | 13.1 | 13.2 | 1 | 13.1 | 13.2 | 0.0076 | Database |
| DUP-1 | 2025 Q2 | 2025-06-18 | MW-6 | Nitrate+Nitrite as N | 7.74 | 7.6 | 1 | 7.74 | 7.6 | 0.0183 | Database |
| DUP-1 | 2025 Q3 | 2025-09-16 | MW-1 | Nitrate+Nitrite as N | 5.25 | 5.24 | 1 | 5.25 | 5.24 | 0.0019 | Database |
| DUP-1 | 2025 Q4 | 2025-12-17 | DW-2 | Nitrate+Nitrite as N | 5.65 | 5.76 | 1 | 5.65 | 5.76 | 0.0193 | Database |
| DUP-1 | 2026 Q1 | 2026-03-17 | MW-4 | Nitrate+Nitrite as N | 14.8 | 14.9 | 1 | 14.8 | 14.9 | 0.0067 | Database |
| DUP-1 | 2026 Q2 | 2026-06-16 | MW-4 | Nitrate+Nitrite as N | 13.7 | 14 | 1 | 13.7 | 14 | 0.0217 | Database |
| DUP-1 | 2026 Q3 | 2026-09-16 | MW-7 | Nitrate+Nitrite as N | 10.6 | 10.4 | 1 | 10.6 | 10.4 | 0.019 | Lab report 26091187 |
| FB-1 | 2026 Q3 | 2026-09-16 | field blank | Nitrate+Nitrite as N | ND (RL 0.05) |   | 1 |   |   |   | Lab report 26091187 |
| DUP-1 | 2021 Q1 | 2021-03-16 | MW-4 | Chloride | 197 | 201 | 1 | 197 | 201 | 0.0201 | Database |
| DUP-1 | 2021 Q2 | 2021-06-15 | MW-2 | Chloride | 122 | 121 | 1 | 122 | 121 | 0.0082 | Database |
| DUP-1 | 2021 Q3 | 2021-09-15 | MW-5 | Chloride | 152 | 151 | 1 | 152 | 151 | 0.0066 | Database |
| DUP-1 | 2021 Q4 | 2021-12-15 | MW-6 | Chloride | 65.8 | 66.4 | 1 | 65.8 | 66.4 | 0.0091 | Database |
| DUP-1 | 2022 Q1 | 2022-03-15 | MW-1 | Chloride | 41.4 | 41.9 | 1 | 41.4 | 41.9 | 0.012 | Database |
| DUP-1 | 2022 Q2 | 2022-06-15 | DW-2 | Chloride | 49.6 | 49.9 | 1 | 49.6 | 49.9 | 0.006 | Database |
| DUP-1 | 2022 Q3 | 2022-09-13 | MW-4 | Chloride | 252 | 253 | 1 | 252 | 253 | 0.004 | Database |
| DUP-1 | 2022 Q4 | 2022-12-13 | MW-4 | Chloride | 269 | 264 | 1 | 269 | 264 | 0.0188 | Database |
| DUP-1 | 2023 Q1 | 2023-03-14 | MW-2 | Chloride | 135 | 135 | 1 | 135 | 135 | 0 | Database |
| DUP-1 | 2023 Q2 | 2023-06-14 | MW-5 | Chloride | 206 | 203 | 1 | 206 | 203 | 0.0147 | Database |
| DUP-1 | 2023 Q3 | 2023-09-13 | MW-6 | Chloride | 69.6 | 68 | 1 | 69.6 | 68 | 0.0233 | Database |
| DUP-1 | 2023 Q4 | 2023-12-12 | MW-1 | Chloride | 42.6 | 42.7 | 1 | 42.6 | 42.7 | 0.0023 | Database |
| DUP-1 | 2024 Q1 | 2024-03-13 | DW-2 | Chloride | 48.7 | 49.1 | 1 | 48.7 | 49.1 | 0.0082 | Database |
| DUP-1 | 2024 Q2 | 2024-06-18 | MW-4 | Chloride | 332 | 330 | 1 | 332 | 330 | 0.006 | Database |
| DUP-1 | 2024 Q3 | 2024-09-17 | MW-4 | Chloride | 330 | 333 | 1 | 330 | 333 | 0.009 | Database |
| DUP-1 | 2024 Q4 | 2024-12-17 | MW-2 | Chloride | 142 | 146 | 1 | 142 | 146 | 0.0278 | Database |
| DUP-1 | 2025 Q1 | 2025-03-19 | MW-5 | Chloride | 245 | 244 | 1 | 245 | 244 | 0.0041 | Database |
| DUP-1 | 2025 Q2 | 2025-06-18 | MW-6 | Chloride | 107 | 107 | 1 | 107 | 107 | 0 | Database |
| DUP-1 | 2025 Q3 | 2025-09-16 | MW-1 | Chloride | 44.4 | 43.7 | 1 | 44.4 | 43.7 | 0.0159 | Database |
| DUP-1 | 2025 Q4 | 2025-12-17 | DW-2 | Chloride | 50.6 | 49.9 | 1 | 50.6 | 49.9 | 0.0139 | Database |
| DUP-1 | 2026 Q1 | 2026-03-17 | MW-4 | Chloride | 321 | 316 | 1 | 321 | 316 | 0.0157 | Database |
| DUP-1 | 2026 Q2 | 2026-06-16 | MW-4 | Chloride | 317 | 317 | 1 | 317 | 317 | 0 | Database |
| DUP-1 | 2026 Q3 | 2026-09-16 | MW-7 | Chloride | 186 | 188 | 1 | 186 | 188 | 0.0107 | Lab report 26091187 |
| FB-1 | 2026 Q3 | 2026-09-16 | field blank | Chloride | ND (RL 1) |   | 1 |   |   |   | Lab report 26091187 |

## EastFarm\_2026Q3\_Neighbor\_Packet.pdf

[Open the file](output/EastFarm_2026Q3_Neighbor_Packet.pdf) · PDF, 505 KB

```
--- page 1 of 6 ---
East Farm groundwater, September 2026
Neighbor meeting, October 29, 2026
Both household wells we test are under the nitrate limit. Three of our monitoring wells are over
it, and one of those went over this September.
Well
Where it is
September 2025
September 2026
Limit
Against the limit
Since last September
MW-1
Northwest corner, where groundwater comes in
5.24
5.32
10
Under
About the same
MW-2
Center of the farm, downstream of field P1
8.02
8.05
10
Under
About the same
MW-3R
South line, downstream of field P3
Dry*
6.84
10
Under
No 2025 result*
MW-4
East line, downstream of field P2
16.0
13.8
10
OVER
Down 2.2
MW-5
East line, beside field P2
12.5
11.4
10
OVER
Down 1.1
MW-6
Southeast corner, downstream of field P4
7.87
9.31
10
Under
Up 1.4
MW-7
South line, downstream of field P4
8.94
10.4
10
OVER
Up 1.5
DW-1
Household well off the farm, southeast
7.89
8.27
10
Under
Up 0.4
DW-2
Household well off the farm, south
5.77
5.76
10
Under
About the same
Nitrate as nitrogen (N), in mg/L. If your own lab report says "nitrate as NO3", the same limit is about 44.  *MW-3 was dry in September 2025. MW-3R replaced it and was first sampled in
March 2026.
What changed since last September
• Worse: MW-7 went over the limit. It was 8.94 and is now 10.4.
• Worse: MW-6 went from 7.87 to 9.31. It is close to the limit.
• Worse: DW-1, a household well, went from 7.89 to 8.27. It is under
the limit, but it has been climbing slowly since 2021. It is on the side
the groundwater moves toward.
• Better, but still over: MW-4 came down from 16.0 to 13.8, and
MW-5 from 12.5 to 11.4.
• About the same: MW-1, MW-2 and DW-2.
• What we did on the fields: From 2021 through 2023, field P2 got
more nitrogen than our plan allows. In January 2024 we started
moving water from P2 to P4. Since then nitrate has come down in the
wells by P2 and gone up in the wells downstream of P4. See Figures
2 and 5.
If you drink from a well out there
• The limit is 10. It is a health limit, set mainly to protect babies
under 6 months. Too much nitrate can keep a baby's blood from
carrying enough oxygen.
• DW-1 and DW-2 are under it. The wells over the limit are
monitoring wells. Nobody drinks from them.
• Our results do not cover your well unless it is one we test.
Groundwater here moves southeast. If you are south or east of the
farm, have a certified lab test your well every year.
• You cannot see, taste or smell nitrate. Boiling makes it stronger.
A softener or a plain carbon filter will not take it out. A reverse
osmosis unit will, if it is kept up.
• If a well tests over 10, use bottled water for drinking. Above all, do
not give the well water to a baby or mix formula with it. If you are
pregnant, talk to your doctor.
Site: East Farm, Yellowhouse Dairy Foods, Lubbock Complex    Data period: September 2025 and September 2026    Prepared by: Environmental Department    Date prepared: October 20, 2026
Data source: South Plains Analytical lab results, September 2025 (groundwater database) and September 2026 (lab report 26091187); East Farm irrigation log, 2021 to September 2026
Page 1 of 6

--- page 2 of 6 ---
Figure 1. Nitrate at each well, September 2026, and groundwater direction
East Farm, September 14 to 16, 2026
MW-4, MW-5 and MW-7 are over the drinking water limit of 10 mg/L. All three are monitoring wells on our property. Both household wells are under the
limit: DW-1 is at 8.27 and DW-2 is at 5.76. The arrows come from water levels in our seven monitoring wells and show groundwater under the farm moving
southeast, toward the side where DW-1 is.
Site: East Farm, Yellowhouse Dairy Foods, Lubbock Complex    Data period: September 14 to 16, 2026    Prepared by: Environmental Department    Date prepared: October 20, 2026
Data source: South Plains Analytical lab report 26091187 (sampled September 15 and 16); Environmental Department gauging sheet, September 14, 2026
Page 2 of 6
MW-1
5.32
MW-2
8.05
MW-3R
6.84
MW-4
13.8
MW-5
11.4
MW-6
9.31
MW-7
10.4
DW-1
8.27
DW-2
5.76
How to read the map
Monitoring well (MW), for testing only.
Nobody drinks from it.
Household well (DW)
8.27
Nitrate as N, mg/L.
White box: under the limit of 10
10.4
Nitrate as N, mg/L.
Black box: over the limit of 10
Direction the groundwater moves
Field watered from the storage pond
(P1 to P4)
How we know the direction
Water moves from high to low. On September 14 the
water level was highest at MW-1, in the northwest
(3,079 ft above sea level), and lowest at MW-6, in the
southeast (3,062 ft).

--- page 3 of 6 ---
Figure 2. Nitrate over time, every well
East Farm, March 2021 to September 2026
Nitrate has gone up since 2024 in MW-6 and MW-7, downstream of field P4, and MW-7 is now over the limit. MW-4 and MW-5, by field P2, have come
down from their high points but are still over. DW-1 has climbed slowly from 6.84 to 8.27, and DW-2 has gone from 5.33 to 5.76; both are under the limit.
MW-1, where groundwater comes onto the farm, has stayed a little above 5.
Site: East Farm, Yellowhouse Dairy Foods, Lubbock Complex    Data period: March 2021 to September 2026    Prepared by: Environmental Department    Date prepared: October 20, 2026
Data source: East Farm groundwater database through June 2026; lab report 26091187 for September 2026. 2021 results were reported as NO3 and are converted to N (x 0.2259). Labs:
High Plains Testing (2021), South Plains Analytical (2022 on)
Page 3 of 6
0
5
10
15
20
Drinking water limit, 10
MW-1
northwest corner, upstream (upgradient)
5.22
5.32
Drinking water limit, 10
MW-2
center, downstream of P1
7.82
8.05
Drinking water limit, 10
MW-3 and MW-3R
downstream of P3
6.42
6.84
dry
MW-3R
0
5
10
15
20
Drinking water limit, 10
MW-4
east line, downstream of P2
11.9
13.8
high point 18.7, Dec 2023
Drinking water limit, 10
MW-5
east line, beside P2
9.01
11.4
Drinking water limit, 10
MW-6
southeast corner, downstream of P4
6.03
9.31
2021
2022
2023
2024
2025
2026*
0
5
10
15
20
Drinking water limit, 10
MW-7
south line, downstream of P4
6.73
10.4
2021
2022
2023
2024
2025
2026*
Drinking water limit, 10
DW-1
household well, southeast
6.84
8.27
no sample
Dec 2023
2021
2022
2023
2024
2025
2026*
Drinking water limit, 10
DW-2
household well, south
5.33
5.76
Nitrate as N, mg/L
*2026 is a partial year: March, June and September samples only.  Numbers on the lines are the first result (March 2021) and the latest (September 2026).

--- page 4 of 6 ---
Figure 3. Chloride over time, every well
East Farm, March 2021 to September 2026
Chloride is part of ordinary salt. The 300 mg/L line is a Texas standard for taste and corrosion, not for health. MW-4 is the only well over the line, at 304,
and it is down from a high of 342 in March 2025. Chloride has more than doubled since 2021 in MW-6 and MW-7, and it is up from 70 to 103 in DW-1; DW-2
has barely changed.
Site: East Farm, Yellowhouse Dairy Foods, Lubbock Complex    Data period: March 2021 to September 2026    Prepared by: Environmental Department    Date prepared: October 20, 2026
Data source: East Farm groundwater database through June 2026; lab report 26091187 for September 2026. Labs: High Plains Testing (2021), South Plains Analytical (2022 on)
Page 4 of 6
0
100
200
300
400
Texas secondary standard, 300
MW-1
northwest corner, upstream (upgradient)
41
44
Texas secondary standard, 300
MW-2
center, downstream of P1
119
141
Texas secondary standard, 300
MW-3 and MW-3R
downstream of P3
97
113
dry
MW-3R
0
100
200
300
400
Texas secondary standard, 300
MW-4
east line, downstream of P2
201
304
high point 342, Mar 2025
Texas secondary standard, 300
MW-5
east line, beside P2
139
238
Texas secondary standard, 300
MW-6
southeast corner, downstream of P4
64
152
2021
2022
2023
2024
2025
2026*
0
100
200
300
400
Texas secondary standard, 300
MW-7
south line, downstream of P4
81
188
2021
2022
2023
2024
2025
2026*
Texas secondary standard, 300
DW-1
household well, southeast
70
103
no sample
Dec 2023
2021
2022
2023
2024
2025
2026*
Texas secondary standard, 300
DW-2
household well, south
50
51
Chloride, mg/L
*2026 is a partial year: March, June and September samples only.  Numbers on the lines are the first result (March 2021) and the latest (September 2026).

--- page 5 of 6 ---
Figure 4. Groundwater elevation over time
East Farm, March 2021 to September 2026
The water table is dropping. Since September 2021 it has gone down between 2.5 and 4.2 feet, depending on the well. It moves up and down a little each
year and is usually lowest in September. MW-3 went dry in 2025 and was replaced by MW-3R, a deeper well beside it. The household wells, DW-1 and
DW-2, are sealed at the top, so we cannot measure the water level in them.
Site: East Farm, Yellowhouse Dairy Foods, Lubbock Complex    Data period: March 2021 to September 2026    Prepared by: Environmental Department    Date prepared: October 20, 2026
Data source: East Farm groundwater database through June 2026; Environmental Department gauging sheet, September 14, 2026. Elevation is the surveyed top of casing minus the
measured depth to water
Page 5 of 6
2021
2022
2023
2024
2025
2026 partial,
Jan–Sept
3,060
3,064
3,068
3,072
3,076
3,080
3,084
Groundwater elevation, feet above sea level
MW-1
MW-1
3,079.3
down 2.5
MW-2
MW-2
3,071.0
down 3.0
MW-3
MW-3R
3,066.2
new well
MW-4
MW-4
3,065.4
down 4.2
MW-5
MW-5
3,067.1
down 4.0
MW-6
MW-6
3,062.5
down 3.2
MW-7
MW-7
3,064.5
down 3.1
Well
Sept
2026, ft
Since Sept
2021, ft
MW-3
dry

--- page 6 of 6 ---
Figure 5. Nitrogen applied to each field, against the plan limit
East Farm, January 2021 to September 2026
Field P2 got more nitrogen than its plan limit in 2021, 2022 and 2023. In January 2024 we started moving water from P2 to P4, and no field has gone over
its limit since. P4 now gets about twice what it did before: 334 pounds an acre in 2025, and 297 of the 350 allowed by September 30 this year. All of the
nitrogen comes from the treated process water in our storage pond.
Site: East Farm, Yellowhouse Dairy Foods, Lubbock Complex    Data period: January 2021 to September 2026    Prepared by: Environmental Department    Date prepared: October 20, 2026
Data source: East Farm irrigation log through September 30, 2026; plan limits from the nutrient management plan (2020 revision). Pounds per acre = million gallons x mg/L nitrogen x
8.34 / acres irrigated
Page 6 of 6
2021
2022
2023
2024
2025
2026 partial,
Jan–Sept
0
100
200
300
400
Plan limit, 350
Field P1
Bermudagrass hay
262
271
268
281
287
248
2021
2022
2023
2024
2025
2026 partial,
Jan–Sept
0
100
200
300
400
OVER
OVER
OVER
Plan limit, 300
Jan 2024: started moving
water from P2 to P4
Field P2
Triticale and forage sorghum
318
369
357
232
188
141
2021
2022
2023
2024
2025
2026 partial,
Jan–Sept
0
100
200
300
400
Plan limit, 350
Field P3
Bermudagrass hay
246
228
259
272
281
239
2021
2022
2023
2024
2025
2026 partial,
Jan–Sept
0
100
200
300
400
Plan limit, 350
Jan 2024: started moving
water from P2 to P4
Field P4
Bermudagrass hay
148
157
171
284
334
297
Nitrogen applied, pounds per acre per year
```
