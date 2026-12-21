# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## WB-04\_Coburn\_Reservoir\_Master.xlsx

[Open the file](output/WB-04_Coburn_Reservoir_Master.xlsx) · Excel workbook, 163 KB

**Sheet: About**

| Waterbody master record | WB-04  Coburn Reservoir |
|---|---|
| Owner | Water Resources, Champlain Northern Power Company |
| Procedure | WR-P-07 Rev 4 |
| Data through | 2025-10-14 (2025 season closed out 2026-01-12) |
| Tab | What it holds |
| Stations | Station list |
| Surface\_WQ | Lab results, one row per result, 2016 on |
| Secchi | Secchi depth, one row per station visit |
| Profiles | CR-1 sonde readings by metre |
| Profile\_Summary | One row per profile |
| Annual\_Summary | Summer means and trophic state index, one row per station and year (formulas on Surface\_WQ and Secchi) |
| Annual\_Profile | One row per year, from Profile\_Summary |
| Trend | Mann-Kendall results for CR-1, by edition |
| Water\_Level | One row per year, from Hydro Operations daily headwater |
| Cyano | One row per year, from Recreation visual reports |
| Plants | Point-intercept survey results, every third year |
| QA\_Log | Duplicates, blanks, meter checks, hold times |
| Change\_Log | Who changed what |

**Sheet: Stations**

| Stations |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Depths at full pond, 1,120.0 ft NGVD 29 |   |   |   |   |   |   |
| Station | Name | Latitude | Longitude | Depth at full pond (m) | Sampled for | Role |
| CR-1 | Deep hole, 250 m above dam | 44.6127 | -72.5483 | 18.3 | TP (surface, bottom), chl-a, chloride, Secchi, profile | Index station: criteria, trophic state and trend |
| CR-2 | North basin | 44.6214 | -72.5431 | 7.5 | TP, chl-a, Secchi | Information |
| CR-3 | Inlet arm | 44.6281 | -72.5345 | 3.1 | TP, chl-a, Secchi | Information |

**Sheet: Surface\_WQ**

| Lab results |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Depth 0.5 = surface, 17 = 1 m off bottom at CR-1. StatValue feeds Annual\_Summary. |   |   |   |   |   |   |   |   |   |   |   |
| Date | Station | Depth (m) | Parameter | Result | Unit | Reporting limit | Lab qualifier | Record flag | StatValue | Sample ID | Lab report |
| 2016-05-17 | CR-1 | 0.5 | Total phosphorus | 10.5 | ug/L | 2 |   |   | 10.5 | WB04-160517-1S | M16-2043 |
| 2016-05-17 | CR-1 | 0.5 | Chlorophyll-a | 2.7 | ug/L | 0.5 |   |   | 2.7 | WB04-160517-1S | M16-2043 |
| 2016-05-17 | CR-1 | 0.5 | Chloride | 11.3 | mg/L | 1 |   |   | 11.3 | WB04-160517-1S | M16-2043 |
| 2016-05-17 | CR-1 | 17 | Total phosphorus | 11.1 | ug/L | 2 |   |   | 11.1 | WB04-160517-1B | M16-2043 |
| 2016-05-17 | CR-2 | 0.5 | Total phosphorus | 9.4 | ug/L | 2 |   |   | 9.4 | WB04-160517-2S | M16-2043 |
| 2016-05-17 | CR-2 | 0.5 | Chlorophyll-a | 2.2 | ug/L | 0.5 |   |   | 2.2 | WB04-160517-2S | M16-2043 |
| 2016-05-17 | CR-3 | 0.5 | Total phosphorus | 12.7 | ug/L | 2 |   |   | 12.7 | WB04-160517-3S | M16-2043 |
| 2016-05-17 | CR-3 | 0.5 | Chlorophyll-a | 3.7 | ug/L | 0.5 |   |   | 3.7 | WB04-160517-3S | M16-2043 |
| 2016-06-07 | CR-1 | 0.5 | Total phosphorus | 10.9 | ug/L | 2 |   |   | 10.9 | WB04-160607-1S | M16-2175 |
| 2016-06-07 | CR-1 | 0.5 | Chlorophyll-a | 3.4 | ug/L | 0.5 |   |   | 3.4 | WB04-160607-1S | M16-2175 |
| 2016-06-07 | CR-1 | 0.5 | Chloride | 11.3 | mg/L | 1 |   |   | 11.3 | WB04-160607-1S | M16-2175 |
| 2016-06-07 | CR-1 | 17 | Total phosphorus | 17.3 | ug/L | 2 |   |   | 17.3 | WB04-160607-1B | M16-2175 |
| 2016-06-07 | CR-2 | 0.5 | Total phosphorus | 10.1 | ug/L | 2 |   |   | 10.1 | WB04-160607-2S | M16-2175 |
| 2016-06-07 | CR-2 | 0.5 | Chlorophyll-a | 2.4 | ug/L | 0.5 |   |   | 2.4 | WB04-160607-2S | M16-2175 |
| 2016-06-07 | CR-3 | 0.5 | Total phosphorus | 14.8 | ug/L | 2 |   |   | 14.8 | WB04-160607-3S | M16-2175 |
| 2016-06-07 | CR-3 | 0.5 | Chlorophyll-a | 3.6 | ug/L | 0.5 |   |   | 3.6 | WB04-160607-3S | M16-2175 |
| 2016-06-28 | CR-1 | 0.5 | Total phosphorus | 12.3 | ug/L | 2 |   |   | 12.3 | WB04-160628-1S | M16-2307 |
| 2016-06-28 | CR-1 | 0.5 | Chlorophyll-a | 4.2 | ug/L | 0.5 |   |   | 4.2 | WB04-160628-1S | M16-2307 |
| 2016-06-28 | CR-1 | 0.5 | Chloride | 11 | mg/L | 1 |   |   | 11 | WB04-160628-1S | M16-2307 |
| 2016-06-28 | CR-1 | 17 | Total phosphorus | 20.8 | ug/L | 2 |   |   | 20.8 | WB04-160628-1B | M16-2307 |
| 2016-06-28 | CR-2 | 0.5 | Total phosphorus | 10.9 | ug/L | 2 |   |   | 10.9 | WB04-160628-2S | M16-2307 |
| 2016-06-28 | CR-2 | 0.5 | Chlorophyll-a | 3.8 | ug/L | 0.5 |   |   | 3.8 | WB04-160628-2S | M16-2307 |
| 2016-06-28 | CR-3 | 0.5 | Total phosphorus | 15.9 | ug/L | 2 |   |   | 15.9 | WB04-160628-3S | M16-2307 |
| 2016-06-28 | CR-3 | 0.5 | Chlorophyll-a | 5.3 | ug/L | 0.5 |   |   | 5.3 | WB04-160628-3S | M16-2307 |
| 2016-07-19 | CR-1 | 0.5 | Total phosphorus | 13.7 | ug/L | 2 |   |   | 13.7 | WB04-160719-1S | M16-2440 |
| 2016-07-19 | CR-1 | 0.5 | Chlorophyll-a | 4.5 | ug/L | 0.5 |   |   | 4.5 | WB04-160719-1S | M16-2440 |
| 2016-07-19 | CR-1 | 0.5 | Chloride | 11.1 | mg/L | 1 |   |   | 11.1 | WB04-160719-1S | M16-2440 |
| 2016-07-19 | CR-1 | 17 | Total phosphorus | 29.6 | ug/L | 2 |   |   | 29.6 | WB04-160719-1B | M16-2440 |
| 2016-07-19 | CR-2 | 0.5 | Total phosphorus | 12.3 | ug/L | 2 |   |   | 12.3 | WB04-160719-2S | M16-2440 |
| 2016-07-19 | CR-2 | 0.5 | Chlorophyll-a | 4.4 | ug/L | 0.5 |   |   | 4.4 | WB04-160719-2S | M16-2440 |
| 2016-07-19 | CR-3 | 0.5 | Total phosphorus | 16.7 | ug/L | 2 |   |   | 16.7 | WB04-160719-3S | M16-2440 |
| 2016-07-19 | CR-3 | 0.5 | Chlorophyll-a | 5.8 | ug/L | 0.5 |   |   | 5.8 | WB04-160719-3S | M16-2440 |
| 2016-08-09 | CR-1 | 0.5 | Total phosphorus | 14.7 | ug/L | 2 |   |   | 14.7 | WB04-160809-1S | M16-2572 |
| 2016-08-09 | CR-1 | 0.5 | Chlorophyll-a | 5.8 | ug/L | 0.5 |   |   | 5.8 | WB04-160809-1S | M16-2572 |
| 2016-08-09 | CR-1 | 0.5 | Chloride | 11.1 | mg/L | 1 |   |   | 11.1 | WB04-160809-1S | M16-2572 |
| 2016-08-09 | CR-1 | 17 | Total phosphorus | 38.7 | ug/L | 2 |   |   | 38.7 | WB04-160809-1B | M16-2572 |
| 2016-08-09 | CR-2 | 0.5 | Total phosphorus | 13.4 | ug/L | 2 |   |   | 13.4 | WB04-160809-2S | M16-2572 |
| 2016-08-09 | CR-2 | 0.5 | Chlorophyll-a | 5 | ug/L | 0.5 |   |   | 5 | WB04-160809-2S | M16-2572 |
| 2016-08-09 | CR-3 | 0.5 | Total phosphorus | 19.8 | ug/L | 2 |   |   | 19.8 | WB04-160809-3S | M16-2572 |
| 2016-08-09 | CR-3 | 0.5 | Chlorophyll-a | 7.4 | ug/L | 0.5 |   |   | 7.4 | WB04-160809-3S | M16-2572 |
| 2016-08-30 | CR-1 | 0.5 | Total phosphorus | 15.5 | ug/L | 2 |   |   | 15.5 | WB04-160830-1S | M16-2704 |
| 2016-08-30 | CR-1 | 0.5 | Chlorophyll-a | 5.1 | ug/L | 0.5 |   |   | 5.1 | WB04-160830-1S | M16-2704 |
| 2016-08-30 | CR-1 | 0.5 | Chloride | 11.4 | mg/L | 1 |   |   | 11.4 | WB04-160830-1S | M16-2704 |
| 2016-08-30 | CR-1 | 17 | Total phosphorus | 48.6 | ug/L | 2 |   |   | 48.6 | WB04-160830-1B | M16-2704 |
| 2016-08-30 | CR-2 | 0.5 | Total phosphorus | 13.4 | ug/L | 2 |   |   | 13.4 | WB04-160830-2S | M16-2704 |
| 2016-08-30 | CR-2 | 0.5 | Chlorophyll-a | 4 | ug/L | 0.5 |   |   | 4 | WB04-160830-2S | M16-2704 |
| 2016-08-30 | CR-3 | 0.5 | Total phosphorus | 19.1 | ug/L | 2 |   |   | 19.1 | WB04-160830-3S | M16-2704 |
| 2016-08-30 | CR-3 | 0.5 | Chlorophyll-a | 7.5 | ug/L | 0.5 |   |   | 7.5 | WB04-160830-3S | M16-2704 |
| 2016-09-20 | CR-1 | 0.5 | Total phosphorus | 13.2 | ug/L | 2 |   |   | 13.2 | WB04-160920-1S | M16-2836 |
| 2016-09-20 | CR-1 | 0.5 | Chlorophyll-a | 4.2 | ug/L | 0.5 |   |   | 4.2 | WB04-160920-1S | M16-2836 |
| 2016-09-20 | CR-1 | 0.5 | Chloride | 11.4 | mg/L | 1 |   |   | 11.4 | WB04-160920-1S | M16-2836 |
| 2016-09-20 | CR-1 | 17 | Total phosphorus | 57.7 | ug/L | 2 |   |   | 57.7 | WB04-160920-1B | M16-2836 |
| 2016-09-20 | CR-2 | 0.5 | Total phosphorus | 12.2 | ug/L | 2 |   |   | 12.2 | WB04-160920-2S | M16-2836 |
| 2016-09-20 | CR-2 | 0.5 | Chlorophyll-a | 3.6 | ug/L | 0.5 |   |   | 3.6 | WB04-160920-2S | M16-2836 |
| 2016-09-20 | CR-3 | 0.5 | Total phosphorus | 16.8 | ug/L | 2 |   |   | 16.8 | WB04-160920-3S | M16-2836 |
| 2016-09-20 | CR-3 | 0.5 | Chlorophyll-a | 6.2 | ug/L | 0.5 |   |   | 6.2 | WB04-160920-3S | M16-2836 |
| 2016-10-11 | CR-1 | 0.5 | Total phosphorus | 15.9 | ug/L | 2 |   |   | 15.9 | WB04-161011-1S | M16-2969 |

… (581 more rows in the original file)

**Sheet: Secchi**

| Secchi depth |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| VOB = disk visible on bottom; station depth entered, left out of means |   |   |   |   |   |   |
| Date | Station | Station depth (m) | Secchi (m) | Flag | StatValue | Observer |
| 2016-05-17 | CR-1 | 18.2 | 5.15 |   | 5.15 | FP |
| 2016-05-17 | CR-2 | 7.4 | 4.95 |   | 4.95 | FP |
| 2016-05-17 | CR-3 | 3 | 3 | VOB |   | FP |
| 2016-06-07 | CR-1 | 18.2 | 4.8 |   | 4.8 | FP |
| 2016-06-07 | CR-2 | 7.4 | 4.8 |   | 4.8 | FP |
| 2016-06-07 | CR-3 | 3 | 3 | VOB |   | FP |
| 2016-06-28 | CR-1 | 18.2 | 4.4 |   | 4.4 | FP |
| 2016-06-28 | CR-2 | 7.4 | 4.1 |   | 4.1 | FP |
| 2016-06-28 | CR-3 | 3 | 3 | VOB |   | FP |
| 2016-07-19 | CR-1 | 18.2 | 4 |   | 4 | FP |
| 2016-07-19 | CR-2 | 7.4 | 3.75 |   | 3.75 | FP |
| 2016-07-19 | CR-3 | 3 | 3 | VOB |   | FP |
| 2016-08-09 | CR-1 | 18.2 | 3.6 |   | 3.6 | FP |
| 2016-08-09 | CR-2 | 7.4 | 3.3 |   | 3.3 | FP |
| 2016-08-09 | CR-3 | 3 | 3 | VOB |   | FP |
| 2016-08-30 | CR-1 | 18.2 | 3.7 |   | 3.7 | FP |
| 2016-08-30 | CR-2 | 7.4 | 3.7 |   | 3.7 | FP |
| 2016-08-30 | CR-3 | 3 | 3 | VOB |   | FP |
| 2016-09-20 | CR-1 | 18.2 | 4 |   | 4 | FP |
| 2016-09-20 | CR-2 | 7.4 | 3.85 |   | 3.85 | FP |
| 2016-09-20 | CR-3 | 3 | 3 | VOB |   | FP |
| 2016-10-11 | CR-1 | 18.2 | 4.25 |   | 4.25 | FP |
| 2016-10-11 | CR-2 | 7.4 | 4.25 |   | 4.25 | FP |
| 2016-10-11 | CR-3 | 3 | 3 | VOB |   | FP |
| 2017-05-23 | CR-1 | 18.2 | 5.1 |   | 5.1 | FP |
| 2017-05-23 | CR-2 | 7.4 | 4.6 |   | 4.6 | FP |
| 2017-05-23 | CR-3 | 3 | 3 | VOB |   | FP |
| 2017-06-13 | CR-1 | 18.2 | 4.5 |   | 4.5 | FP |
| 2017-06-13 | CR-2 | 7.4 | 4.25 |   | 4.25 | FP |
| 2017-06-13 | CR-3 | 3 | 3 | VOB |   | FP |
| 2017-07-04 | CR-1 | 18.2 | 4.1 |   | 4.1 | FP |
| 2017-07-04 | CR-2 | 7.4 | 3.8 |   | 3.8 | FP |
| 2017-07-04 | CR-3 | 3 | 3 | VOB |   | FP |
| 2017-07-25 | CR-1 | 18.2 | 3.55 |   | 3.55 | FP |
| 2017-07-25 | CR-2 | 7.4 | 3.5 |   | 3.5 | FP |
| 2017-07-25 | CR-3 | 3 | 3 | VOB |   | FP |
| 2017-08-15 | CR-1 | 18.2 | 2.95 |   | 2.95 | FP |
| 2017-08-15 | CR-2 | 7.4 | 2.85 |   | 2.85 | FP |
| 2017-08-15 | CR-3 | 3 | 2.45 |   | 2.45 | FP |
| 2017-09-05 | CR-1 | 18.2 | 3.4 |   | 3.4 | FP |
| 2017-09-05 | CR-2 | 7.4 | 3.05 |   | 3.05 | FP |
| 2017-09-05 | CR-3 | 3 | 2.8 |   | 2.8 | FP |
| 2017-09-26 | CR-1 | 18.2 | 3.6 |   | 3.6 | FP |
| 2017-09-26 | CR-2 | 7.4 | 3.45 |   | 3.45 | FP |
| 2017-09-26 | CR-3 | 3 | 3 | VOB |   | FP |
| 2017-10-17 | CR-1 | 18.2 | 4.15 |   | 4.15 | FP |
| 2017-10-17 | CR-2 | 7.4 | 3.75 |   | 3.75 | FP |
| 2017-10-17 | CR-3 | 3 | 3 | VOB |   | FP |
| 2018-05-22 | CR-1 | 18.2 | 5.95 |   | 5.95 | FP |
| 2018-05-22 | CR-2 | 7.4 | 5.6 |   | 5.6 | FP |
| 2018-05-22 | CR-3 | 3 | 3 | VOB |   | FP |
| 2018-06-12 | CR-1 | 18.2 | 5.5 |   | 5.5 | FP |
| 2018-06-12 | CR-2 | 7.4 | 5.45 |   | 5.45 | FP |
| 2018-06-12 | CR-3 | 3 | 3 | VOB |   | FP |
| 2018-07-03 | CR-1 | 18.2 | 4.75 |   | 4.75 | FP |
| 2018-07-03 | CR-2 | 7.4 | 4.7 |   | 4.7 | FP |
| 2018-07-03 | CR-3 | 3 | 3 | VOB |   | FP |

… (182 more rows in the original file)

**Sheet: Profiles**

| CR-1 profiles |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Sonde readings at 0.5 m and each whole metre |   |   |   |   |   |   |
| Date | Depth (m) | Temp (C) | DO (mg/L) | DO (% sat) | pH | DO flag |
| 2016-05-17 | 0.5 | 14.2 | 9.84 | 100 | 7.59 |   |
| 2016-05-17 | 1 | 14 | 9.97 | 101 | 7.54 |   |
| 2016-05-17 | 2 | 13.2 | 10 | 99 | 7.43 |   |
| 2016-05-17 | 3 | 11.6 | 10.49 | 101 | 7.29 |   |
| 2016-05-17 | 4 | 9.6 | 10.78 | 99 | 7.01 |   |
| 2016-05-17 | 5 | 7.9 | 10.8 | 95 | 6.84 |   |
| 2016-05-17 | 6 | 7 | 10.59 | 91 | 6.68 |   |
| 2016-05-17 | 7 | 6.6 | 10.53 | 90 | 6.69 |   |
| 2016-05-17 | 8 | 6.5 | 10.47 | 89 | 6.68 |   |
| 2016-05-17 | 9 | 6.5 | 10.32 | 87 | 6.68 |   |
| 2016-05-17 | 10 | 6.4 | 10.32 | 87 | 6.65 |   |
| 2016-05-17 | 11 | 6.4 | 10.12 | 86 | 6.69 |   |
| 2016-05-17 | 12 | 6.4 | 10.16 | 86 | 6.66 |   |
| 2016-05-17 | 13 | 6.4 | 9.95 | 84 | 6.67 |   |
| 2016-05-17 | 14 | 6.4 | 9.91 | 84 | 6.65 |   |
| 2016-05-17 | 15 | 6.5 | 9.89 | 84 | 6.64 |   |
| 2016-05-17 | 16 | 6.5 | 9.86 | 84 | 6.63 |   |
| 2016-05-17 | 17 | 6.4 | 9.72 | 82 | 6.63 |   |
| 2016-06-07 | 0.5 | 19.2 | 9.02 | 102 | 7.66 |   |
| 2016-06-07 | 1 | 19.1 | 8.87 | 100 | 7.59 |   |
| 2016-06-07 | 2 | 18.6 | 9.07 | 101 | 7.55 |   |
| 2016-06-07 | 3 | 17.3 | 9.26 | 101 | 7.46 |   |
| 2016-06-07 | 4 | 14.8 | 9.86 | 102 | 7.3 |   |
| 2016-06-07 | 5 | 11.5 | 10.14 | 97 | 7.05 |   |
| 2016-06-07 | 6 | 8.8 | 9.88 | 89 | 6.8 |   |
| 2016-06-07 | 7 | 7.4 | 9.66 | 84 | 6.73 |   |
| 2016-06-07 | 8 | 6.9 | 9.48 | 81 | 6.67 |   |
| 2016-06-07 | 9 | 6.7 | 9.2 | 78 | 6.68 |   |
| 2016-06-07 | 10 | 6.6 | 9 | 76 | 6.66 |   |
| 2016-06-07 | 11 | 6.6 | 9 | 77 | 6.69 |   |
| 2016-06-07 | 12 | 6.6 | 8.85 | 75 | 6.65 |   |
| 2016-06-07 | 13 | 6.6 | 8.73 | 74 | 6.63 |   |
| 2016-06-07 | 14 | 6.5 | 8.51 | 72 | 6.66 |   |
| 2016-06-07 | 15 | 6.6 | 8.38 | 71 | 6.62 |   |
| 2016-06-07 | 16 | 6.6 | 8.39 | 71 | 6.62 |   |
| 2016-06-07 | 17 | 6.5 | 8.21 | 70 | 6.63 |   |
| 2016-06-28 | 0.5 | 22.6 | 8.24 | 99 | 7.58 |   |
| 2016-06-28 | 1 | 22.5 | 8.29 | 100 | 7.58 |   |
| 2016-06-28 | 2 | 22.2 | 8.35 | 100 | 7.57 |   |
| 2016-06-28 | 3 | 21.3 | 8.55 | 101 | 7.55 |   |
| 2016-06-28 | 4 | 18.9 | 8.93 | 100 | 7.38 |   |
| 2016-06-28 | 5 | 14.7 | 9.37 | 96 | 7.14 |   |
| 2016-06-28 | 6 | 10.5 | 9.24 | 86 | 6.86 |   |
| 2016-06-28 | 7 | 8.1 | 8.87 | 78 | 6.73 |   |
| 2016-06-28 | 8 | 7.3 | 8.6 | 74 | 6.68 |   |
| 2016-06-28 | 9 | 7 | 8.23 | 71 | 6.64 |   |
| 2016-06-28 | 10 | 6.8 | 8.07 | 69 | 6.67 |   |
| 2016-06-28 | 11 | 6.8 | 7.84 | 67 | 6.67 |   |
| 2016-06-28 | 12 | 6.7 | 7.65 | 65 | 6.64 |   |
| 2016-06-28 | 13 | 6.8 | 7.39 | 63 | 6.65 |   |
| 2016-06-28 | 14 | 6.8 | 7.23 | 62 | 6.64 |   |
| 2016-06-28 | 15 | 6.8 | 7.1 | 61 | 6.65 |   |
| 2016-06-28 | 16 | 6.8 | 6.86 | 59 | 6.63 |   |
| 2016-06-28 | 17 | 6.7 | 6.65 | 57 | 6.64 |   |
| 2016-07-19 | 0.5 | 24.3 | 8.17 | 102 | 7.63 |   |
| 2016-07-19 | 1 | 24.2 | 8.14 | 101 | 7.6 |   |
| 2016-07-19 | 2 | 24 | 8.28 | 102 | 7.6 |   |

… (1,383 more rows in the original file)

**Sheet: Profile\_Summary**

| CR-1 profile summary |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Worked from Profiles under WR-P-07 section 5. n/r = DO rejected. |   |   |   |   |   |   |   |   |   |
| Date | Thermocline (m) | Top of anoxic water (m) | Anoxic thickness (m) | Coldwater habitat (m) | Lowest DO, 0.5-5 m (mg/L) | Lowest DO, 0.5-5 m (% sat) | Lowest pH, 0.5-5 m | Highest pH, 0.5-5 m | DO flag |
| 2016-05-17 | 3.5 | none | 0 | 17 | 9.84 | 95 | 6.84 | 7.59 |   |
| 2016-06-07 | 4.5 | none | 0 | 17 | 8.87 | 97 | 7.05 | 7.66 |   |
| 2016-06-28 | 4.5 | none | 0 | 14 | 8.24 | 96 | 7.14 | 7.58 |   |
| 2016-07-19 | 5.5 | none | 0 | 9 | 8.14 | 98 | 7.28 | 7.63 |   |
| 2016-08-09 | 5.5 | none | 0 | 4 | 8.32 | 102 | 7.47 | 7.73 |   |
| 2016-08-30 | 6.5 | none | 0 | 3 | 8.4 | 98 | 7.54 | 7.67 |   |
| 2016-09-20 | 8.5 | 16 | 2 | 9 | 8.46 | 94 | 7.55 | 7.61 |   |
| 2016-10-11 | 12.5 | 15 | 3 | 11 | 9.27 | 91 | 7.58 | 7.64 |   |
| 2017-05-23 | 3.5 | none | 0 | 17 | 9.83 | 92 | 6.81 | 7.57 |   |
| 2017-06-13 | 4.5 | none | 0 | 17 | 8.94 | 92 | 6.97 | 7.62 |   |
| 2017-07-04 | 4.5 | none | 0 | 13 | 8.23 | 93 | 7.13 | 7.61 |   |
| 2017-07-25 | 5.5 | none | 0 | 7 | 8.02 | 97 | 7.24 | 7.67 |   |
| 2017-08-15 | 5.5 | none | 0 | 3 | 8.17 | 100 | 7.44 | 7.73 |   |
| 2017-09-05 | 7.5 | none | 0 | 3 | 8.28 | 99 | 7.54 | 7.66 |   |
| 2017-09-26 | 8.5 | 14 | 4 | 8 | 8.38 | 94 | 7.57 | 7.66 |   |
| 2017-10-17 | 12.5 | 14 | 4 | 11 | 8.95 | 92 | 7.58 | 7.62 |   |
| 2018-05-22 | 2.5 | none | 0 | 17 | 10.24 | 91 | 6.75 | 7.55 |   |
| 2018-06-12 | 3.5 | none | 0 | 17 | 9.17 | 91 | 6.85 | 7.59 | J |
| 2018-07-03 | 4.5 | none | 0 | 14 | 8.22 | 92 | 6.97 | 7.63 |   |
| 2018-07-24 | 4.5 | none | 0 | 9 | 8.27 | 91 | 7.05 | 7.65 |   |
| 2018-08-14 | 5.5 | none | 0 | 5 | 8.31 | 96 | 7.27 | 7.75 |   |
| 2018-09-04 | 6.5 | none | 0 | 3 | 8.52 | 96 | 7.44 | 7.64 |   |
| 2018-09-25 | 8.5 | 16 | 2 | 8 | 8.57 | 95 | 7.58 | 7.64 |   |
| 2018-10-16 | 11.5 | 14 | 4 | 11 | 9.09 | 91 | 7.58 | 7.6 |   |
| 2019-05-21 | 3.5 | none | 0 | 17 | 10.01 | 91 | 6.79 | 7.58 |   |
| 2019-06-11 | 4.5 | none | 0 | 17 | 8.97 | 93 | 6.97 | 7.62 |   |
| 2019-07-02 | 4.5 | none | 0 | 13 | 8.21 | 93 | 7 | 7.6 |   |
| 2019-07-23 | 5.5 | none | 0 | 7 | 8.04 | 97 | 7.26 | 7.65 |   |
| 2019-08-13 | 5.5 | none | 0 | 4 | 8.36 | 98 | 7.44 | 7.75 |   |
| 2019-09-03 | 6.5 | 17 | 1 | 2 | 8.2 | 97 | 7.58 | 7.67 |   |
| 2019-09-24 | 8.5 | 14 | 4 | 8 | 8.36 | 94 | 7.59 | 7.62 |   |
| 2019-10-15 | 11.5 | 14 | 4 | 11 | 9.06 | 91 | 7.58 | 7.61 |   |
| 2020-05-19 | 3.5 | none | 0 | 17 | 9.78 | 95 | 6.84 | 7.59 |   |
| 2020-06-09 | 4.5 | none | 0 | 17 | 8.85 | 98 | 7.12 | 7.62 |   |
| 2020-06-30 | 5.5 | none | 0 | 13 | 8.06 | 98 | 7.21 | 7.58 |   |
| 2020-07-21 | 5.5 | none | 0 | 7 | 7.88 | 100 | 7.38 | 7.65 |   |
| 2020-08-11 | 6.5 | none | 0 | 4 | 8.2 | 102 | 7.56 | 7.74 |   |
| 2020-09-01 | 7.5 | none | 0 | 2 | 8.29 | 99 | 7.6 | 7.66 |   |
| 2020-09-22 | 9.5 | 15 | 3 | 9 | 8.36 | 95 | 7.58 | 7.62 |   |
| 2020-10-13 | 12.5 | 15 | 3 | 11 | 8.9 | 91 | 7.57 | 7.6 |   |
| 2021-05-18 | 3.5 | none | 0 | 17 | 9.72 | 95 | 6.87 | 7.56 |   |
| 2021-06-08 | 4.5 | none | 0 | 17 | 8.98 | 96 | 7 | 7.62 |   |
| 2021-06-29 | 5.5 | none | 0 | 14 | 8.21 | 97 | 7.16 | 7.6 |   |
| 2021-07-20 | 5.5 | none | 0 | 8 | 8.05 | 98 | 7.27 | 7.68 |   |
| 2021-08-10 | 6.5 | none | 0 | 4 | 8.27 | 101 | 7.47 | 7.73 |   |
| 2021-08-31 | 7.5 | none | 0 | 3 | 8.3 | 98 | 7.56 | 7.66 |   |
| 2021-09-21 | 8.5 | 16 | 2 | 9 | 8.42 | 95 | 7.56 | 7.61 |   |
| 2021-10-12 | 11.5 | n/r | n/r | n/r | n/r | n/r | 7.58 | 7.62 | R |
| 2022-05-17 | 3.5 | none | 0 | 17 | 9.87 | 93 | 6.8 | 7.55 |   |
| 2022-06-07 | 4.5 | none | 0 | 17 | 9.01 | 95 | 7.04 | 7.64 |   |
| 2022-06-28 | 4.5 | none | 0 | 13 | 8.28 | 93 | 7.12 | 7.61 |   |
| 2022-07-19 | 5.5 | none | 0 | 6 | 8.04 | 97 | 7.37 | 7.65 |   |
| 2022-08-09 | 6.5 | none | 0 | 3 | 8.51 | 100 | 7.53 | 7.72 |   |
| 2022-08-30 | 6.5 | 16 | 2 | 2 | 8.23 | 97 | 7.59 | 7.65 |   |
| 2022-09-20 | 8.5 | 13 | 5 | 8 | 8.4 | 95 | 7.58 | 7.63 |   |
| 2022-10-11 | 12.5 | 14 | 4 | 11 | 9.15 | 91 | 7.57 | 7.63 |   |
| 2023-05-23 | 3.5 | none | 0 | 17 | 9.91 | 93 | 6.86 | 7.57 |   |

… (23 more rows in the original file)

**Sheet: Annual\_Summary**

| Summer means, 1 June to 15 September |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| n/r = fewer than 4 usable visits. Trophic class from the chlorophyll-a index. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Year | Station | TP n | TP mean (ug/L) | Chl-a n | Chl-a mean (ug/L) | Secchi n | Secchi mean (m) | Bottom TP mean (ug/L) | Chloride mean (mg/L) | TSI (TP) | TSI (Chl-a) | TSI (Secchi) | Trophic class |
| 2016 | CR-1 | 5 | 13.42 | 5 | 4.6 | 5 | 4.1 | 31 | 11.18 | 41.5951 | 45.5706 | 39.6677 | Mesotrophic |
| 2016 | CR-2 | 5 | 12.02 | 5 | 3.92 | 5 | 3.93 |   |   | 40.0064 | 44.0014 | 40.2779 | Mesotrophic |
| 2016 | CR-3 | 5 | 17.26 | 5 | 5.92 | 0 | n/r |   |   | 45.2238 | 48.0455 | n/r | Mesotrophic |
| 2017 | CR-1 | 5 | 14.6 | 5 | 6.1 | 5 | 3.7 | 35.98 | 11.9 | 42.8103 | 48.3393 | 41.1469 | Mesotrophic |
| 2017 | CR-2 | 5 | 13.84 | 5 | 5.32 | 5 | 3.49 |   |   | 42.0395 | 46.9972 | 41.9889 | Mesotrophic |
| 2017 | CR-3 | 5 | 20.1 | 5 | 8.44 | 2 | n/r |   |   | 47.4204 | 51.5246 | n/r | Eutrophic |
| 2018 | CR-1 | 5 | 12.8 | 5 | 4.08 | 5 | 4.5 | 30 | 12.3 | 40.913 | 44.3938 | 38.3262 | Mesotrophic |
| 2018 | CR-2 | 5 | 11.2 | 5 | 3.6 | 5 | 4.58 |   |   | 38.9875 | 43.166 | 38.0723 | Mesotrophic |
| 2018 | CR-3 | 5 | 16.18 | 5 | 5.36 | 0 | n/r |   |   | 44.292 | 47.0706 | n/r | Mesotrophic |
| 2019 | CR-1 | 5 | 15.8 | 5 | 5.88 | 5 | 3.61 | 41 | 13.6 | 43.9493 | 47.979 | 41.5018 | Mesotrophic |
| 2019 | CR-2 | 5 | 14.28 | 5 | 5.48 | 5 | 3.52 |   |   | 42.4908 | 47.2878 | 41.8656 | Mesotrophic |
| 2019 | CR-3 | 5 | 21.38 | 5 | 7.76 | 2 | n/r |   |   | 48.3106 | 50.7005 | n/r | Eutrophic |
| 2020 | CR-1 | 5 | 14.08 | 5 | 4.8 | 5 | 4.2 | 38.02 | 13.8 | 42.2874 | 45.9881 | 39.3204 | Mesotrophic |
| 2020 | CR-2 | 5 | 13.36 | 5 | 4.3 | 5 | 4.19 |   |   | 41.5305 | 44.909 | 39.3548 | Mesotrophic |
| 2020 | CR-3 | 5 | 18.52 | 5 | 5.88 | 1 | n/r |   |   | 46.2398 | 47.979 | n/r | Mesotrophic |
| 2021 | CR-1 | 5 | 13.92 | 5 | 5.5 | 5 | 3.9 | 37.02 | 14.9 | 42.1226 | 47.3236 | 40.3883 | Mesotrophic |
| 2021 | CR-2 | 5 | 12.28 | 5 | 4.56 | 5 | 3.78 |   |   | 40.315 | 45.4849 | 40.8387 | Mesotrophic |
| 2021 | CR-3 | 5 | 17.98 | 5 | 6.46 | 2 | n/r |   |   | 45.8131 | 48.9018 | n/r | Mesotrophic |
| 2022 | CR-1 | 5 | 16.4 | 5 | 6.68 | 5 | 3.3 | 47.02 | 15.2 | 44.4868 | 49.2303 | 42.7956 | Mesotrophic |
| 2022 | CR-2 | 5 | 15.52 | 5 | 6.48 | 5 | 3.28 |   |   | 43.6915 | 48.9321 | 42.8832 | Mesotrophic |
| 2022 | CR-3 | 5 | 20.78 | 5 | 8 | 4 | 2.6 |   |   | 47.9002 | 50.9993 | 46.2311 | Eutrophic |
| 2023 | CR-1 | 5 | 15.68 | 5 | 4.92 | 5 | 3.99 | 43.02 | 16.32 | 43.8394 | 46.2304 | 40.0596 | Mesotrophic |
| 2023 | CR-2 | 5 | 15.32 | 5 | 4.78 | 5 | 3.83 |   |   | 43.5045 | 45.9472 | 40.6493 | Mesotrophic |
| 2023 | CR-3 | 5 | 20.54 | 5 | 6.08 | 1 | n/r |   |   | 47.7326 | 48.3071 | n/r | Mesotrophic |
| 2024 | CR-1 | 5 | 16.88 | 5 | 6 | 5 | 3.5 | 49 | 16.78 | 44.9028 | 48.1772 | 41.9477 | Mesotrophic |
| 2024 | CR-2 | 5 | 15.46 | 5 | 5.22 | 5 | 3.43 |   |   | 43.6357 | 46.811 | 42.2388 | Mesotrophic |
| 2024 | CR-3 | 5 | 22.56 | 5 | 8.32 | 3 | n/r |   |   | 49.0853 | 51.3841 | n/r | Eutrophic |
| 2025 | CR-1 | 5 | 19.3 | 4 | 6.525 | 5 | 3.38 | 56.14 | 17.84 | 46.8347 | 49 | 42.4504 | Mesotrophic |
| 2025 | CR-2 | 4 | 17.625 | 4 | 5.825 | 5 | 3.28 |   |   | 45.5256 | 47.8868 | 42.8832 | Mesotrophic |
| 2025 | CR-3 | 5 | 25.96 | 4 | 8.5 | 3 | n/r |   |   | 51.1096 | 51.594 | n/r | Eutrophic |

**Sheet: Annual\_Profile**

| CR-1 profile results by year |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| From Profile\_Summary. Where dates tie, the first is given. |   |   |   |   |   |   |   |   |   |   |
| Year | Least coldwater habitat (m) | Date | Shallowest anoxic water (m) | Date | Greatest anoxic thickness (m) | First profile with anoxia | Lowest DO, 0.5-5 m (mg/L) | Lowest DO, 0.5-5 m (% sat) | Lowest pH, 0.5-5 m | Highest pH, 0.5-5 m |
| 2016 | 3 | 2016-08-30 | 15 | 2016-10-11 | 3 | 2016-09-20 | 8.14 | 91 | 6.84 | 7.73 |
| 2017 | 3 | 2017-08-15 | 14 | 2017-09-26 | 4 | 2017-09-26 | 8.02 | 92 | 6.81 | 7.73 |
| 2018 | 3 | 2018-09-04 | 14 | 2018-10-16 | 4 | 2018-09-25 | 8.22 | 91 | 6.75 | 7.75 |
| 2019 | 2 | 2019-09-03 | 14 | 2019-09-24 | 4 | 2019-09-03 | 8.04 | 91 | 6.79 | 7.75 |
| 2020 | 2 | 2020-09-01 | 15 | 2020-09-22 | 3 | 2020-09-22 | 7.88 | 91 | 6.84 | 7.74 |
| 2021 | 3 | 2021-08-31 | 16 | 2021-09-21 | 2 | 2021-09-21 | 8.05 | 95 | 6.87 | 7.73 |
| 2022 | 2 | 2022-08-30 | 13 | 2022-09-20 | 5 | 2022-08-30 | 8.04 | 91 | 6.8 | 7.72 |
| 2023 | 3 | 2023-08-15 | 14 | 2023-09-26 | 4 | 2023-09-05 | 8.04 | 91 | 6.86 | 7.72 |
| 2024 | 2 | 2024-09-03 | 13 | 2024-09-24 | 5 | 2024-09-03 | 7.93 | 90 | 6.86 | 7.74 |
| 2025 | 2 | 2025-08-12 | 11 | 2025-09-23 | 7 | 2025-08-12 | 8.03 | 91 | 6.78 | 8.71 |

**Sheet: Trend**

| Mann-Kendall trend, CR-1 summer means |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Two-sided, normal approximation with continuity correction, on unrounded means |   |   |   |   |   |   |   |   |
| Edition | Parameter | Years | n | S | Var(S) | Z | p | Result |
| 2023 | Total phosphorus | 2016-2023 | 8 | 10 | 65.3 | 1.11 | 0.266 | No significant trend |
| 2023 | Chlorophyll-a | 2016-2023 | 8 | 6 | 65.3 | 0.62 | 0.536 | No significant trend |
| 2023 | Secchi depth | 2016-2023 | 8 | -6 | 65.3 | -0.62 | 0.536 | No significant trend |
| 2024 | Total phosphorus | 2016-2024 | 9 | 18 | 92 | 1.77 | 0.076 | No significant trend |
| 2024 | Chlorophyll-a | 2016-2024 | 9 | 10 | 92 | 0.94 | 0.348 | No significant trend |
| 2024 | Secchi depth | 2016-2024 | 9 | -12 | 92 | -1.15 | 0.251 | No significant trend |
| 2025 | Total phosphorus | 2016-2025 | 10 | 27 | 125 | 2.33 | 0.02 | Increasing |
| 2025 | Chlorophyll-a | 2016-2025 | 10 | 17 | 125 | 1.43 | 0.152 | No significant trend |
| 2025 | Secchi depth | 2016-2025 | 10 | -19 | 125 | -1.61 | 0.107 | No significant trend |

**Sheet: Water\_Level**

| Headwater elevation by year |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| From Hydro Operations daily headwater, ft NGVD 29. Full pond 1,120.0 |   |   |   |   |   |   |   |   |
| Year | Winter minimum (ft) | Date | Drawdown from full pond (ft) | Back in summer band | Summer mean, Jun-Sep (ft) | Days below 1,118.0, Jun-Sep | Days above 1,120.0, Jun-Sep | Days with no reading |
| 2016 | 1111.32 | 2016-03-11 | 8.68 | 2016-04-22 | 1119.31 | 0 | 0 | 0 |
| 2017 | 1110.95 | 2017-03-24 | 9.05 | 2017-05-02 | 1119.36 | 0 | 1 | 0 |
| 2018 | 1111.1 | 2018-03-20 | 8.9 | 2018-05-04 | 1119.02 | 6 | 0 | 3 |
| 2019 | 1110.58 | 2019-03-27 | 9.42 | 2019-05-06 | 1119.4 | 0 | 0 | 0 |
| 2020 | 1111.64 | 2020-03-09 | 8.36 | 2020-04-27 | 1118.88 | 9 | 0 | 0 |
| 2021 | 1111.87 | 2021-03-15 | 8.13 | 2021-04-29 | 1118.97 | 4 | 0 | 1 |
| 2022 | 1111.21 | 2022-03-16 | 8.79 | 2022-05-01 | 1119.05 | 3 | 0 | 0 |
| 2023 | 1111.45 | 2023-03-14 | 8.55 | 2023-04-24 | 1119.52 | 0 | 3 | 2 |
| 2024 | 1111.73 | 2024-03-12 | 8.27 | 2024-04-25 | 1119.28 | 0 | 1 | 0 |
| 2025 | 1110.84 | 2025-03-17 | 9.16 | 2025-05-04 | 1118.81 | 24 | 2 | 2 |

**Sheet: Cyano**

| Cyanobacteria visual reports |   |   |   |   |
|---|---|---|---|---|
| Recreation reports, Coburn Beach and boat launch. Program began 2018. |   |   |   |   |
| Year | Reports | Category 2 | Category 3 | Beach days closed |
| 2018 | 26 | 0 | 0 | 0 |
| 2019 | 27 | 2 | 0 | 0 |
| 2020 | 26 | 1 | 0 | 0 |
| 2021 | 26 | 0 | 0 | 0 |
| 2022 | 29 | 3 | 1 | 3 |
| 2023 | 26 | 1 | 0 | 0 |
| 2024 | 27 | 2 | 0 | 0 |
| 2025 | 31 | 6 | 2 | 4 |

**Sheet: Plants**

| Aquatic plant survey: frequency of occurrence |   |   |   |   |   |
|---|---|---|---|---|---|
| Share of the 40 fixed points where the species was found. Survey every third August. |   |   |   |   |   |
| Species | Common name | 2016 | 2019 | 2022 | 2025 |
| Potamogeton robbinsii | Robbins pondweed | 0.475 | 0.45 | 0.45 | 0.425 |
| Potamogeton amplifolius | Large-leaf pondweed | 0.35 | 0.375 | 0.325 | 0.325 |
| Elodea canadensis | Common waterweed | 0.3 | 0.325 | 0.35 | 0.375 |
| Vallisneria americana | Wild celery | 0.3 | 0.275 | 0.3 | 0.275 |
| Najas flexilis | Slender naiad | 0.25 | 0.2 | 0.25 | 0.225 |
| Ceratophyllum demersum | Coontail | 0.1 | 0.15 | 0.175 | 0.225 |
| Nuphar variegata | Yellow pond-lily | 0.15 | 0.15 | 0.15 | 0.15 |
| Brasenia schreberi | Watershield | 0.125 | 0.125 | 0.15 | 0.125 |
| Nitella sp. | Stonewort | 0.175 | 0.175 | 0.15 | 0.15 |
| Potamogeton perfoliatus | Clasping-leaf pondweed | 0.125 | 0.1 | 0.1 | 0.1 |
| Myriophyllum spicatum | Eurasian watermilfoil (invasive) | 0 | 0 | 0 | 0.075 |
| Points with plants |   | 0.825 | 0.85 | 0.825 | 0.85 |
| Species found |   | 10 | 10 | 10 | 11 |
| Deepest point with plants (m) |   | 5.2 | 5 | 4.7 | 4.4 |

… (2 more sheets in the original file: QA\_Log, Change\_Log)

## WB-04\_Coburn\_Reservoir\_Record\_2025.docx

[Open the file](output/WB-04_Coburn_Reservoir_Record_2025.docx) · Word document, 181 KB

Waterbody Record, 2025 season

| **Status**           | **Issued**             | **Prepared by** | **Approved by**             | **Copies to**                                                                                       |
|----------------------|------------------------|-----------------|-----------------------------|-----------------------------------------------------------------------------------------------------|
| **Draft for review** | To be set by Licensing | Water Resources | Pending: J. King, Licensing | State DEC; C. Nakamura, Dam Operations; J. Friedman, Recreation Sites; R. Gardner, Land and Habitat |

#### 1. Condition at a glance

Coburn Reservoir did not meet its phosphorus and pH criteria in 2025. Summer phosphorus averaged 19.3 ug/L, above 18 ug/L for the first time in ten years of record, and its rise since 2016 is now statistically significant. pH reached 8.7 on 12 August, above the 8.5 limit. The lake was outside its summer level band on 26 days. Other criteria were met, and the lake is still moderately productive (mesotrophic). The beach closed on 4 days for cyanobacteria, and an invasive plant was found for the first time.

| **Measure**                       | **2024**                   | **2025**                    | **Criterion or limit** | **Status**           | **Trend, 2016-2025** |
|-----------------------------------|----------------------------|-----------------------------|------------------------|----------------------|----------------------|
| **Total phosphorus, summer mean** | 16.9 ug/L                  | 19.3 ug/L                   | 18 or less             | **Not met**          | **Increasing**       |
| **Chlorophyll-a, summer mean**    | 6.0 ug/L                   | 6.5 ug/L                    | 7.0 or less            | Meets                | No significant trend |
| **Secchi depth, summer mean**     | 3.5 m                      | 3.4 m                       | 2.6 or more            | Meets                | No significant trend |
| **Lowest oxygen, top 5 m**        | 7.9 mg/L, 90%              | 8.0 mg/L, 91%               | 6.0 and 70% or more    | Meets                | Not tested           |
| **pH range, top 5 m**             | 6.9 to 7.7                 | 6.8 to 8.7                  | 6.5 to 8.5             | **Not met**          | Not tested           |
| **Trophic class**                 | Mesotrophic, index 48      | Mesotrophic, index 49       | None                   |                      |                      |
| **Least coldwater habitat**       | 2 m                        | 2 m                         | None                   |                      | Not tested           |
| **Summer water level**            | 1 day above band           | 24 days below band, 2 above | 1,118.0 to 1,120.0 ft  | **Not met, 26 days** |                      |
| **Winter low**                    | 1,111.73 ft                | 1,110.84 ft                 | 1,110.0 ft or higher   | Meets                |                      |
| **Cyanobacteria reports**         | 2 category 2, 0 category 3 | 6 category 2, 2 category 3  | None                   |                      |                      |
| **Aquatic invasive plants**       | None known                 | Watermilfoil found          | None                   |                      |                      |

#### 2. The waterbody

Coburn Reservoir was formed in 1927 by Coburn Dam on the Little Coburn River, in the Town of Harlow. The company draws on it for a 4.2 MW station. It supports rainbow trout, smallmouth bass and yellow perch, and has a public beach and boat launch on the south shore. Invasive Eurasian watermilfoil was found in 2025.

| **Feature**                   | **Value**          | **Feature**            | **Value**                                                |
|-------------------------------|--------------------|------------------------|----------------------------------------------------------|
| **Surface area at full pond** | 386 acres          | Watershed              | 41.2 square miles                                        |
| **Mean depth**                | 22 ft (6.7 m)      | Land cover             | 71% forest, 17% farm, 8% developed, 4% water and wetland |
| **Greatest depth**            | 60 ft (18.3 m)     | Average residence time | About 55 days                                            |
| **Volume at full pond**       | 8,490 acre-feet    | State class            | B(2), coldwater fish habitat                             |
| **Full pond**                 | 1,120.0 ft NGVD 29 | Last depth survey      | 2009                                                     |

#### 3. Monitoring in 2025

The crew made eight trips between 20 May and 14 October. All three stations were sampled on every trip but one: CR-1 at the deep hole, CR-2 in the north basin and CR-3 in the inlet arm. On 23 September the lake was too low for the boat to reach CR-3. CR-1 is the index station, and the criteria are judged there.

Most data checks were within limits: 15 of 16 duplicate pairs, 7 of 8 field blanks and 7 of 8 oxygen meter checks. These results were affected:

- 1 July: the field blank held 3.1 ug/L of phosphorus, so the CR-2 phosphorus result was left out. The oxygen meter read 0.7 mg/L low after the trip, so that day's oxygen is used but marked as estimated.

- 22 July: the courier missed the pickup and chlorophyll-a was filtered 72 hours after collection (limit 24). All of that day's chlorophyll-a was left out.

- 12 August: the CR-2 phosphorus duplicate differed by 27% (limit 20%). It is used but marked as estimated.

The CR-1 phosphorus and pH results that missed their criteria are not affected.

#### 4. Nutrients, algae and clarity

Summer phosphorus at CR-1 averaged 19.3 ug/L, up from 16.9 in 2024, so the 18 ug/L criterion was not met. This is the highest mean since monitoring began in 2016 and the first above the criterion. The samples on 22 July, 12 August and 2 September were all above 18 ug/L. The test for trend now shows phosphorus increasing (p = 0.02, against 0.08 a year ago). Chlorophyll-a averaged 6.5 ug/L and clarity 3.4 m, both inside their criteria. Neither shows a significant trend (p = 0.15 and 0.11).

Phosphorus near the bottom averaged 56.1 ug/L in summer, the highest on record and about 3 times the surface value. This is consistent with release from the sediment once the deep water loses oxygen. Chloride averaged 17.8 mg/L, up from 11.2 in 2016, which is still low.

Table 1. Summer means at CR-1 (1 June to 15 September) and trophic state index

| **Year** | **Phosphorus (ug/L)** | **Chl-a (ug/L)** | **Secchi (m)** | **Bottom phosphorus (ug/L)** | **Chloride (mg/L)** | **Index, TP** | **Index, Chl-a** | **Index, Secchi** | **Class**   |
|----------|-----------------------|------------------|----------------|------------------------------|---------------------|---------------|------------------|-------------------|-------------|
| **2016** | 13.4                  | 4.6              | 4.1            | 31.0                         | 11.2                | 42            | 46               | 40                | Mesotrophic |
| **2017** | 14.6                  | 6.1              | 3.7            | 36.0                         | 11.9                | 43            | 48               | 41                | Mesotrophic |
| **2018** | 12.8                  | 4.1              | 4.5            | 30.0                         | 12.3                | 41            | 44               | 38                | Mesotrophic |
| **2019** | 15.8                  | 5.9              | 3.6            | 41.0                         | 13.6                | 44            | 48               | 42                | Mesotrophic |
| **2020** | 14.1                  | 4.8              | 4.2            | 38.0                         | 13.8                | 42            | 46               | 39                | Mesotrophic |
| **2021** | 13.9                  | 5.5              | 3.9            | 37.0                         | 14.9                | 42            | 47               | 40                | Mesotrophic |
| **2022** | 16.4                  | 6.7              | 3.3            | 47.0                         | 15.2                | 44            | 49               | 43                | Mesotrophic |
| **2023** | 15.7                  | 4.9              | 4.0            | 43.0                         | 16.3                | 44            | 46               | 40                | Mesotrophic |
| **2024** | 16.9                  | 6.0              | 3.5            | 49.0                         | 16.8                | 45            | 48               | 42                | Mesotrophic |
| **2025** | 19.3                  | 6.5              | 3.4            | 56.1                         | 17.8                | 47            | 49               | 42                | Mesotrophic |

Table 2. Other stations, 2025 summer means (for information)

| **Station** | **Place**   | **Phosphorus (ug/L)** | **Chl-a (ug/L)** | **Secchi (m)** |
|-------------|-------------|-----------------------|------------------|----------------|
| **CR-2**    | North basin | 17.6                  | 5.8              | 3.3            |
| **CR-3**    | Inlet arm   | 26.0                  | 8.5              | n/r            |

Secchi depth is not reported (n/r) for CR-3 because the disk was visible on the bottom on 2 of the 5 summer trips. Means rest on 4 trips, not 5, for chlorophyll-a at all stations and for phosphorus at CR-2 (section 3).

Figure 1. Summer means at CR-1, 2016 to 2025. The Secchi axis is reversed, so that lower on the chart is clearer.

(picture)

#### 5. Temperature and oxygen

The lake was layered from the first trip to the last. Deep water lost oxygen earlier and over a greater depth than in any year on record. Anoxic water (below 1 mg/L) first appeared on 12 August, at 17 m. By 23 September it had risen to 11 m and was 7 m thick; the previous extremes were 13 m and 5 m. The bottom samples on 2 and 23 September smelled of sulfide, as expected in water without oxygen.

Trout need water that is both cool and well oxygenated. The layer that met both tests shrank to 2 m on 12 August and was still 2 m on 2 September. The 2024 low was also 2 m, but came three weeks later in the season.

The top 5 m always met the oxygen criteria but not the pH criterion. On 12 August pH was 8.7 at 0.5 and 1 m and 8.6 at 2 m, against an upper limit of 8.5. No earlier year went above 7.8. The crew checked the sonde in buffers on the boat and it was reading correctly. Heavy algae growth raises pH, and a cyanobacteria scum was seen at the beach the same day.

Table 3. CR-1 profiles by trip, 2025

| **Date**     | **Surface temp (C)** | **Thermocline (m)** | **Top of anoxic water (m)** | **Anoxic thickness (m)** | **Coldwater habitat (m)** |
|--------------|----------------------|---------------------|-----------------------------|--------------------------|---------------------------|
| **20 May**   | 14.4                 | 3.5                 | none                        | 0                        | 17                        |
| **10 Jun**   | 19.3                 | 4.5                 | none                        | 0                        | 17                        |
| **1 Jul \*** | 23.1                 | 5.5                 | none                        | 0                        | 9                         |
| **22 Jul**   | 25.2                 | 5.5                 | none                        | 0                        | 4                         |
| **12 Aug**   | 25.9                 | 6.5                 | 17                          | 1                        | 2                         |
| **2 Sep**    | 22.9                 | 7.5                 | 13                          | 5                        | 2                         |
| **23 Sep**   | 19.5                 | 8.5                 | 11                          | 7                        | 8                         |
| **14 Oct**   | 14.2                 | 12.5                | 14                          | 4                        | 11                        |

\* Oxygen on 1 July is estimated. The meter was reading low, so coldwater habitat that day may be understated.

Figure 2. CR-1 profile on 12 August 2025, when coldwater habitat was first at its least. Dotted lines mark 20 C and 6 mg/L.

(picture)

Table 4. CR-1 profile results by year

| **Year** | **Least coldwater habitat (m)** | **Date** | **Shallowest anoxic water (m)** | **Greatest anoxic thickness (m)** | **First seen anoxic** |
|----------|---------------------------------|----------|---------------------------------|-----------------------------------|-----------------------|
| **2016** | 3                               | 30 Aug   | 15                              | 3                                 | 20 Sep                |
| **2017** | 3                               | 15 Aug   | 14                              | 4                                 | 26 Sep                |
| **2018** | 3                               | 4 Sep    | 14                              | 4                                 | 25 Sep                |
| **2019** | 2                               | 3 Sep    | 14                              | 4                                 | 3 Sep                 |
| **2020** | 2                               | 1 Sep    | 15                              | 3                                 | 22 Sep                |
| **2021** | 3                               | 31 Aug   | 16                              | 2                                 | 21 Sep                |
| **2022** | 2                               | 30 Aug   | 13                              | 5                                 | 30 Aug                |
| **2023** | 3                               | 15 Aug   | 14                              | 4                                 | 5 Sep                 |
| **2024** | 2                               | 3 Sep    | 13                              | 5                                 | 3 Sep                 |
| **2025** | 2                               | 12 Aug   | 11                              | 7                                 | 12 Aug                |

#### 6. Water level

The winter drawdown reached 1,110.84 ft on 17 March, 9.16 ft below full pond and 0.84 ft above the 1,110.0 ft limit. The lake was back in its summer band on 4 May. From June through September it averaged 1,118.81 ft, the lowest on record.

The summer band was not met on 26 days. The lake was below 1,118.0 ft from 7 September to the end of the band season on 30 September: 24 days, against a previous most of 9, in 2020. The lowest reading was 1,117.02 ft on 28 September. Inflow was less than the minimum flow release, and the units had been off since 21 August. Dam Operations filed a low water notice with the state DEC on 9 September. The lake was back at 1,118.0 ft on 12 October. It was also above 1,120.0 ft on 11 and 12 July, by up to 0.10 ft, during spill after the storm of 10 July.

Table 5. Headwater elevation by year (ft NGVD 29)

| **Year** | **Winter low** | **Date** | **Drawdown (ft)** | **Back in band** | **Summer mean** | **Days below band** | **Days above band** |
|----------|----------------|----------|-------------------|------------------|-----------------|---------------------|---------------------|
| **2016** | 1,111.32       | 11 Mar   | 8.68              | 22 Apr           | 1,119.31        | 0                   | 0                   |
| **2017** | 1,110.95       | 24 Mar   | 9.05              | 2 May            | 1,119.36        | 0                   | 1                   |
| **2018** | 1,111.10       | 20 Mar   | 8.90              | 4 May            | 1,119.02        | 6                   | 0                   |
| **2019** | 1,110.58       | 27 Mar   | 9.42              | 6 May            | 1,119.40        | 0                   | 0                   |
| **2020** | 1,111.64       | 9 Mar    | 8.36              | 27 Apr           | 1,118.88        | 9                   | 0                   |
| **2021** | 1,111.87       | 15 Mar   | 8.13              | 29 Apr           | 1,118.97        | 4                   | 0                   |
| **2022** | 1,111.21       | 16 Mar   | 8.79              | 1 May            | 1,119.05        | 3                   | 0                   |
| **2023** | 1,111.45       | 14 Mar   | 8.55              | 24 Apr           | 1,119.52        | 0                   | 3                   |
| **2024** | 1,111.73       | 12 Mar   | 8.27              | 25 Apr           | 1,119.28        | 0                   | 1                   |
| **2025** | 1,110.84       | 17 Mar   | 9.16              | 4 May            | 1,118.81        | 24                  | 2                   |

#### 7. Cyanobacteria and aquatic plants

Recreation staff filed 31 visual reports in 2025. Six were category 2 (low alert) and two were category 3 (high alert), the most of either on record. A paint-like scum about 30 m long closed the beach on 4 days, 12 to 15 August. Two test strips for the toxin microcystin read below 1 ug/L. The only earlier category 3 report was in 2022, when the beach closed for 3 days. The crew saw light green streaks on 23 September.

Plants were surveyed on 19 and 20 August 2025: 34 of 40 points had plants, 11 species were found, and the deepest plants were at 4.4 m. The new species, Eurasian watermilfoil, is invasive and was at 3 points in the launch cove. The state DEC confirmed it on 4 September. About 60 stems were pulled by hand on 10 September. A recheck is set for June 2026. Other species were close to 2022 levels. The next survey is due in August 2028.

Table 6. Cyanobacteria reports by year

| **Year**              | **2018** | **2019** | **2020** | **2021** | **2022** | **2023** | **2024** | **2025** |
|-----------------------|----------|----------|----------|----------|----------|----------|----------|----------|
| **Reports**           | 26       | 27       | 26       | 26       | 29       | 26       | 27       | 31       |
| **Category 2**        | 0        | 2        | 1        | 0        | 3        | 1        | 2        | 6        |
| **Category 3**        | 0        | 0        | 0        | 0        | 1        | 0        | 0        | 2        |
| **Beach days closed** | 0        | 0        | 0        | 0        | 3        | 0        | 0        | 4        |

Table 7. Aquatic plant surveys: share of the 40 points where each species was found

| **Species**                                          | **2016** | **2019** | **2022** | **2025** |
|------------------------------------------------------|----------|----------|----------|----------|
| **Robbins pondweed (Potamogeton robbinsii)**         | 47.5%    | 45.0%    | 45.0%    | 42.5%    |
| **Large-leaf pondweed (Potamogeton amplifolius)**    | 35.0%    | 37.5%    | 32.5%    | 32.5%    |
| **Common waterweed (Elodea canadensis)**             | 30.0%    | 32.5%    | 35.0%    | 37.5%    |
| **Wild celery (Vallisneria americana)**              | 30.0%    | 27.5%    | 30.0%    | 27.5%    |
| **Slender naiad (Najas flexilis)**                   | 25.0%    | 20.0%    | 25.0%    | 22.5%    |
| **Coontail (Ceratophyllum demersum)**                | 10.0%    | 15.0%    | 17.5%    | 22.5%    |
| **Yellow pond-lily (Nuphar variegata)**              | 15.0%    | 15.0%    | 15.0%    | 15.0%    |
| **Watershield (Brasenia schreberi)**                 | 12.5%    | 12.5%    | 15.0%    | 12.5%    |
| **Stonewort (Nitella sp.)**                          | 17.5%    | 17.5%    | 15.0%    | 15.0%    |
| **Clasping-leaf pondweed (Potamogeton perfoliatus)** | 12.5%    | 10.0%    | 10.0%    | 10.0%    |
| **Eurasian watermilfoil (Myriophyllum spicatum)**    | 0.0%     | 0.0%     | 0.0%     | 7.5%     |
| **Points with any plant**                            | 82.5%    | 85.0%    | 82.5%    | 85.0%    |
| **Deepest plants (m)**                               | 5.2      | 5.0      | 4.7      | 4.4      |

#### 8. Follow-up

| **Item** | **What**                                                                                                                     | **Who**                                         | **Status at issue**                 |
|----------|------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------|-------------------------------------|
| **23-2** | New depth survey of the reservoir, due by the end of 2026. The last was in 2009.                                             | C. Nakamura, Dam Operations                     | Open. Planned for 2026, not started |
| **24-1** | Replace the CR-3 marker buoy, found missing in October 2024.                                                                 | F. Pruitt, Water Resources                      | Closed. New buoy set 20 May 2025    |
| **24-2** | Replace the oxygen sensor cap on sonde 2 (two-year life).                                                                    | A. Yazzie, Water Resources                      | Closed. Replaced 28 April 2025      |
| **24-3** | Carry out the three-yearly plant survey.                                                                                     | R. Gardner, Land and Habitat                    | Closed. Done August 2025            |
| **24-4** | Phosphorus is close to the criterion. Re-test the trend with 2025 data.                                                      | Water Resources                                 | Closed. Now increasing. See 25-1    |
| **25-1** | Phosphorus criterion not met: 19.3 ug/L against 18, and increasing. Settle the response with the state DEC.                  | J. King, Licensing                              | Open                                |
| **25-2** | pH criterion not met: up to 8.7 on 12 August, against 8.5. Settle the response with the state DEC.                           | J. King, Licensing                              | Open                                |
| **25-3** | Summer level outside the band on 26 days: 24 below, 2 above. Confirm what the state DEC needs beyond the 9 September notice. | J. King, Licensing; C. Nakamura, Dam Operations | Open                                |
| **25-4** | Recheck the launch cove for Eurasian watermilfoil and pull any regrowth.                                                     | R. Gardner, Land and Habitat                    | Open, June 2026                     |
| **25-5** | Set up a back-up for missed courier pickups, so that chlorophyll-a is filtered within 24 hours.                              | F. Pruitt, Water Resources                      | Open, before first 2026 trip        |

#### 9. Editions

| **Season** | **Issued**             | **Main change**                                                                   |
|------------|------------------------|-----------------------------------------------------------------------------------|
| **2022**   | 27 January 2023        | Third plant survey added. First category 3 cyanobacteria report.                  |
| **2023**   | 31 January 2024        | Trend tests added, with eight years on file.                                      |
| **2024**   | 29 January 2025        | 2024 season added.                                                                |
| **2025**   | To be set by Licensing | Phosphorus and pH criteria not met. Fourth plant survey and first invasive plant. |
