# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ACP-2026-0147\_Calculations.xlsx

[Open the file](output/ACP-2026-0147_Calculations.xlsx) · Excel workbook, 234 KB

**Sheet: Summary**

| ACP-2026-0147, West Street dewatering. Calculation summary |   |   |   |   |
|---|---|---|---|---|
| Calculations behind the review memo to the Deputy Chief Engineer. All values below are live links. Levels in ft NAVD88 unless marked BHD (Brooklyn Highway Datum). NAVD88 = BHD + 1.46 ft. |   |   |   |   |
| Result | This review | Applicant | Unit | Where |
| P-12 drawdown measured at 75 gpm | 0.8292 | 0.36 | ft | Drawdown |
| Rise in river level during the test | 0.5709 | not noticed | ft | Drawdown |
| Transmissivity of the sand | 2258.95 | 2200 | ft²/d | River\_fit |
| Source of water | River, shoreline at E 1203 | Leakage, B = 470 ft | - | River\_fit |
| Fit to six wells, root mean square misfit | 0.0144 | 0.2686 | ft | River\_fit |
| Tunnel drawdown, Stage 1 at 250 gpm | 2.7638 | 1.4678 | ft | Tunnel |
| Tunnel drawdown, Stage 1 at recommended cap of 230 gpm | 2.5427 | 1.3504 | ft | Tunnel |
| low to high | 2.3 to 2.7 | - | ft | Uncertainty |
| Rate needed for Stage 2, high tide | 478.938 | 468 | gpm | Required |
| Tunnel drawdown, Stage 2 at the rate needed | 5.2948 | 2.7477 | ft | Tunnel |
| low to high | 4.9 to 5.6 | - | ft | Uncertainty |
| Tunnel drawdown, Stage 2 at 550 gpm | 6.0804 | 3.2291 | ft | Tunnel |
| Greatest rate for 3.0 ft at the tunnel | 271.363 | 510.973 | gpm | Tunnel |
| cis-1,2-DCE now at MW-7: position, end of Stage 1 | 2096.4 | not calculated | ft E | Ames. 50 ft line is E 2060 |
| cis-1,2-DCE now at MW-7: position, end of Stage 2 | 1946.88 | not calculated | ft E | Ames. Tunnel face is E 2010 |
| Time for half / 90% of the effect to reach the tunnel | 0.8 h / 5.5 h | not calculated | - | Response |
| Alternative A, tunnel drawdown, recharge working | 1.5305 | 0.3 | ft | Alternatives |
| Alternative B, open sand under toe at B-5 / B-6 | 11.5 / 18.0 | 0 (assumed) | ft | Alternatives |
| How to follow it |   |   |   |   |
| 1. Means\_25h averages the ten-minute readings (Levels\_10min) over two tides. |   |   |   |   |
| 2. Drawdown removes the rise and fall of the river. This gives the drawdown at each well at 75 gpm. |   |   |   |   |
| 3. River\_fit finds the T and shoreline that match all six wells, and compares the leaky model. |   |   |   |   |
| 4. Unit\_drawdown adds up the twelve proposed wells: feet of drawdown for each gpm. It also reproduces the applicant's Table 7-1. |   |   |   |   |
| 5. Required works out the pumping each stage needs, in one datum, at high tide. |   |   |   |   |
| 6. Tunnel, Ames, Response and Alternatives use those to answer the four questions in the memo. |   |   |   |   |
| 7. Uncertainty shows the spread. Letter\_values shows where each figure in the conditions comes from. |   |   |   |   |
| Blue on cream = input or a value chosen by the reviewer. Black = formula. Green = result carried forward. Change an input and everything follows. |   |   |   |   |
| Drawdowns are steady values. The sand settles within a day, so steady values apply to both stages. |   |   |   |   |
| Checked by: |   | Date: |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Every number taken from the file is entered once, here (blue on cream), with its source. Field readings are on Levels\_10min. Nothing on the other sheets is typed in unless it is blue. |   |   |   |
| Constants |   |   |   |
| Quantity | Value | Unit | Source |
| Unit conversion, 1 gpm | 192.5 | ft³/d | 1,440 min/d ÷ 7.4805 gal/ft³, rounded |
| Brooklyn Highway Datum zero | 1.46 | ft NAVD88 | DW-101 to DW-103, note 1 (site survey Apr 14, 2026). NAVD88 = BHD + 1.46 |
| Pumping test |   |   |   |
| Quantity | Value | Unit | Source |
| Test pumping rate | 75 | gpm | Enclosure B, Pump\_log (meter 74.6 to 75.8 gpm) |
| Pump on | 2026-09-01 09:00 | EDT | Enclosure B, Notes 4 |
| Pump off | 2026-09-04 09:00 | EDT | Enclosure B, Notes 4 |
| Bulkhead line | 1260 | ft E | DW-101 |
| Applicant's aquifer values |   |   |   |
| Quantity | Value | Unit | Source |
| Transmissivity T, applicant | 2200 | ft²/d | Enclosure A, Table 5-1 |
| Storage coefficient S, applicant | 0.0004 | - | Enclosure A, Table 5-1. Also used here, see Response |
| Leakage factor B, applicant | 470 | ft | Enclosure A, Table 5-1 |
| Stage 1 calculated rate, applicant | 200 | gpm | Enclosure A, Table 6-1 |
| Stage 2 calculated rate, applicant | 468 | gpm | Enclosure A, Table 6-1 |
| Stage 1 requested maximum | 250 | gpm | Application form, item 1 |
| Stage 2 requested maximum | 550 | gpm | Application form, item 2 |
| Excavation |   |   |   |
| Quantity | Value | Unit | Source |
| Stage 1 subgrade | -3 | ft BHD | DW-102 |
| Stage 2 subgrade | -10 | ft BHD | DW-102 |
| Depth of head below subgrade | 2 | ft | Enclosure A, section 2 |
| Stage 1 duration | 70 | days | Application form, 10 weeks |
| Stage 2 duration | 182 | days | Application form, 26 weeks |
| Static head, applicant | 0.2 | ft NAVD88 | Enclosure A, Table 6-1. Mean head at OW-1 |
| Bottom of organic clay, typical | -9.3 | ft BHD | Enclosure C, Table 1, B-1 to B-6 range -9.0 to -9.6 |
| Organic clay void ratio e0 | 1.92 | - | Enclosure C, Table 2, UT-1 |
| Organic clay water content | 0.71 | - | Enclosure C, Table 2, UT-2 |
| Tunnel and criteria |   |   |   |
| Quantity | Value | Unit | Source |
| West face of west tube | 1970 | ft E | Diaz memo, Oct 13; DW-101 |
| East face of east tube | 2010 | ft E | Diaz memo, Oct 13; DW-101 |
| Review level, attributable drawdown | 2 | ft | ACS-07 clause 4.1 |
| Limit, attributable drawdown | 3 | ft | ACS-07 clause 4.2 |
| Distance to be kept clear of contaminated groundwater | 50 | ft | ACS-07 clause 4.3 |
| Ames groundwater |   |   |   |
| Quantity | Value | Unit | Source |
| Natural gradient, to the west | 0.0012 | ft/ft | Enclosure F, section 3, and Enclosure A, section 3 |
| Effective porosity of sand | 0.25 | - | Enclosure A, Notation |
| Average saturated thickness | 55 | ft | Enclosure A, Notation. Borings give 49 to 75 |
| Retardation factor, TCE | 1.4 | - | Enclosure F, section 3 |
| Retardation factor, cis-1,2-DCE | 1.2 | - | Enclosure F, section 3 |
| Retardation factor, vinyl chloride | 1 | - | Assumed. Not in the file. 1.0 is the cautious value |
| Inferred west edge of TCE plume (5 ug/L, dashed) | 2105 | ft E | Enclosure F, Figure 1, scaled. Inferred, no well there |
| Laboratory and water quality |   |   |   |
| Quantity | Value | Unit | Source |
| Organic clay vertical K, highest test | 0 | cm/s | Enclosure C, Table 2, UT-3 |
| Organic clay vertical K, lowest test | 0 | cm/s | Enclosure C, Table 2, UT-2 |
| Organic clay thickness | 8.3 | ft | Enclosure C, Table 1, mean of B-1 to B-6 |
| Dissolved iron in pumped water | 13.8 | mg/L | Enclosure B, Pump\_log, sample PW-1-72 (14.1 at 24 h) |
| Wells used in the test |   |   |   |
| Well | Easting (ft) | Northing (ft) | Source |
| PW-1 | 1500 | 2000 | Enclosure B, Wells |
| OW-1 | 1496 | 2044.8 | Enclosure B, Wells |
| OW-2 | 1478 | 2107 | Enclosure B, Wells |
| OW-3 | 1697 | 2031 | Enclosure B, Wells |

… (26 more rows in the original file)

**Sheet: Levels\_10min**

| Field readings, ten-minute record |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Copied unaltered from Enclosure B, sheet Levels\_10min. Levels in ft NAVD88. Column K is the only calculation. OW-3 is blank for Aug 25 10:20 to 13:40 (logger out of the well). |   |   |   |   |   |   |   |   |   |   |
| Date / time (EDT) | River | PW-1 | OW-1 | OW-2 | OW-3 | OW-4 | P-12 | MW-7 | FW-1 | Hours since pump on |
| EDT | ft NAVD88 | ft NAVD88 | ft NAVD88 | ft NAVD88 | ft NAVD88 | ft NAVD88 | ft NAVD88 | ft NAVD88 | ft NAVD88 | h |
| 2026-08-20 | -0.7 | -0.58 | -0.6 | -0.6 | -0.4 | -0.66 | -0.07 | 0.2 | 4.41 | -297 |
| 2026-08-20 00:10 | -0.47 | -0.47 | -0.48 | -0.48 | -0.33 | -0.51 | -0.03 | 0.23 | 4.42 | -296.833 |
| 2026-08-20 00:20 | -0.32 | -0.37 | -0.37 | -0.35 | -0.26 | -0.37 | 0.03 | 0.25 | 4.41 | -296.667 |
| 2026-08-20 00:30 | -0.12 | -0.24 | -0.24 | -0.25 | -0.16 | -0.23 | 0.1 | 0.3 | 4.42 | -296.5 |
| 2026-08-20 00:40 | 0.06 | -0.11 | -0.13 | -0.12 | -0.07 | -0.08 | 0.15 | 0.35 | 4.41 | -296.333 |
| 2026-08-20 00:50 | 0.25 | 0.01 | 0 | 0 | 0.03 | 0.07 | 0.22 | 0.39 | 4.41 | -296.167 |
| 2026-08-20 01:00 | 0.44 | 0.14 | 0.13 | 0.14 | 0.12 | 0.22 | 0.29 | 0.46 | 4.41 | -296 |
| 2026-08-20 01:10 | 0.58 | 0.25 | 0.26 | 0.25 | 0.23 | 0.36 | 0.34 | 0.48 | 4.4 | -295.833 |
| 2026-08-20 01:20 | 0.75 | 0.38 | 0.37 | 0.38 | 0.31 | 0.49 | 0.44 | 0.56 | 4.4 | -295.667 |
| 2026-08-20 01:30 | 0.87 | 0.5 | 0.5 | 0.51 | 0.43 | 0.61 | 0.49 | 0.59 | 4.4 | -295.5 |
| 2026-08-20 01:40 | 1.06 | 0.61 | 0.61 | 0.63 | 0.53 | 0.76 | 0.58 | 0.68 | 4.4 | -295.333 |
| 2026-08-20 01:50 | 1.25 | 0.72 | 0.74 | 0.75 | 0.62 | 0.88 | 0.62 | 0.72 | 4.41 | -295.167 |
| 2026-08-20 02:00 | 1.38 | 0.86 | 0.84 | 0.87 | 0.72 | 1.01 | 0.72 | 0.79 | 4.41 | -295 |
| 2026-08-20 02:10 | 1.52 | 0.95 | 0.97 | 0.98 | 0.82 | 1.15 | 0.82 | 0.85 | 4.39 | -294.833 |
| 2026-08-20 02:20 | 1.65 | 1.09 | 1.08 | 1.1 | 0.93 | 1.26 | 0.88 | 0.91 | 4.42 | -294.667 |
| 2026-08-20 02:30 | 1.75 | 1.18 | 1.19 | 1.19 | 1.01 | 1.37 | 0.95 | 1 | 4.41 | -294.5 |
| 2026-08-20 02:40 | 1.82 | 1.26 | 1.26 | 1.26 | 1.12 | 1.43 | 1.02 | 1.06 | 4.41 | -294.333 |
| 2026-08-20 02:50 | 1.9 | 1.34 | 1.34 | 1.36 | 1.19 | 1.51 | 1.11 | 1.13 | 4.4 | -294.167 |
| 2026-08-20 03:00 | 1.94 | 1.41 | 1.42 | 1.45 | 1.28 | 1.6 | 1.16 | 1.19 | 4.41 | -294 |
| 2026-08-20 03:10 | 2.01 | 1.47 | 1.49 | 1.51 | 1.33 | 1.64 | 1.23 | 1.26 | 4.41 | -293.833 |
| 2026-08-20 03:20 | 2.02 | 1.56 | 1.56 | 1.56 | 1.4 | 1.71 | 1.3 | 1.31 | 4.42 | -293.667 |
| 2026-08-20 03:30 | 2.03 | 1.6 | 1.6 | 1.62 | 1.45 | 1.72 | 1.36 | 1.36 | 4.4 | -293.5 |
| 2026-08-20 03:40 | 2.05 | 1.62 | 1.64 | 1.64 | 1.51 | 1.74 | 1.43 | 1.42 | 4.42 | -293.333 |
| 2026-08-20 03:50 | 2.03 | 1.67 | 1.66 | 1.67 | 1.55 | 1.76 | 1.47 | 1.47 | 4.41 | -293.167 |
| 2026-08-20 04:00 | 1.98 | 1.67 | 1.68 | 1.69 | 1.59 | 1.75 | 1.53 | 1.51 | 4.4 | -293 |
| 2026-08-20 04:10 | 1.94 | 1.68 | 1.69 | 1.69 | 1.61 | 1.73 | 1.56 | 1.55 | 4.39 | -292.833 |
| 2026-08-20 04:20 | 1.89 | 1.68 | 1.68 | 1.69 | 1.65 | 1.72 | 1.59 | 1.6 | 4.4 | -292.667 |
| 2026-08-20 04:30 | 1.82 | 1.68 | 1.66 | 1.67 | 1.64 | 1.67 | 1.63 | 1.63 | 4.41 | -292.5 |
| 2026-08-20 04:40 | 1.72 | 1.64 | 1.64 | 1.64 | 1.66 | 1.63 | 1.64 | 1.66 | 4.41 | -292.333 |
| 2026-08-20 04:50 | 1.61 | 1.61 | 1.61 | 1.6 | 1.64 | 1.56 | 1.65 | 1.69 | 4.4 | -292.167 |
| 2026-08-20 05:00 | 1.52 | 1.56 | 1.55 | 1.56 | 1.62 | 1.49 | 1.66 | 1.7 | 4.4 | -292 |
| 2026-08-20 05:10 | 1.4 | 1.51 | 1.51 | 1.49 | 1.61 | 1.4 | 1.67 | 1.72 | 4.4 | -291.833 |
| 2026-08-20 05:20 | 1.27 | 1.46 | 1.46 | 1.44 | 1.55 | 1.34 | 1.67 | 1.72 | 4.41 | -291.667 |
| 2026-08-20 05:30 | 1.11 | 1.38 | 1.38 | 1.37 | 1.52 | 1.24 | 1.66 | 1.73 | 4.41 | -291.5 |
| 2026-08-20 05:40 | 0.98 | 1.32 | 1.3 | 1.29 | 1.49 | 1.12 | 1.63 | 1.71 | 4.41 | -291.333 |
| 2026-08-20 05:50 | 0.79 | 1.22 | 1.24 | 1.18 | 1.43 | 1.01 | 1.61 | 1.71 | 4.41 | -291.167 |
| 2026-08-20 06:00 | 0.67 | 1.13 | 1.13 | 1.1 | 1.37 | 0.89 | 1.58 | 1.71 | 4.41 | -291 |
| 2026-08-20 06:10 | 0.5 | 1.05 | 1.03 | 1 | 1.31 | 0.77 | 1.56 | 1.67 | 4.41 | -290.833 |
| 2026-08-20 06:20 | 0.33 | 0.95 | 0.93 | 0.92 | 1.23 | 0.64 | 1.51 | 1.67 | 4.4 | -290.667 |
| 2026-08-20 06:30 | 0.19 | 0.83 | 0.83 | 0.79 | 1.17 | 0.54 | 1.48 | 1.63 | 4.42 | -290.5 |
| 2026-08-20 06:40 | -0.04 | 0.74 | 0.73 | 0.69 | 1.09 | 0.38 | 1.44 | 1.61 | 4.39 | -290.333 |
| 2026-08-20 06:50 | -0.25 | 0.63 | 0.6 | 0.57 | 1 | 0.23 | 1.39 | 1.57 | 4.4 | -290.167 |
| 2026-08-20 07:00 | -0.43 | 0.48 | 0.48 | 0.44 | 0.91 | 0.07 | 1.33 | 1.56 | 4.4 | -290 |
| 2026-08-20 07:10 | -0.61 | 0.35 | 0.36 | 0.29 | 0.81 | -0.09 | 1.27 | 1.48 | 4.41 | -289.833 |
| 2026-08-20 07:20 | -0.76 | 0.24 | 0.24 | 0.17 | 0.71 | -0.21 | 1.2 | 1.43 | 4.4 | -289.667 |
| 2026-08-20 07:30 | -0.95 | 0.12 | 0.1 | 0.06 | 0.62 | -0.35 | 1.12 | 1.39 | 4.4 | -289.5 |
| 2026-08-20 07:40 | -1.09 | 0 | -0.02 | -0.06 | 0.5 | -0.49 | 1.06 | 1.32 | 4.4 | -289.333 |
| 2026-08-20 07:50 | -1.25 | -0.12 | -0.13 | -0.18 | 0.41 | -0.61 | 0.98 | 1.29 | 4.41 | -289.167 |
| 2026-08-20 08:00 | -1.4 | -0.24 | -0.24 | -0.31 | 0.31 | -0.74 | 0.91 | 1.22 | 4.41 | -289 |
| 2026-08-20 08:10 | -1.57 | -0.35 | -0.36 | -0.42 | 0.22 | -0.89 | 0.84 | 1.16 | 4.41 | -288.833 |
| 2026-08-20 08:20 | -1.67 | -0.46 | -0.47 | -0.54 | 0.13 | -0.98 | 0.77 | 1.08 | 4.41 | -288.667 |
| 2026-08-20 08:30 | -1.76 | -0.57 | -0.56 | -0.63 | 0.03 | -1.07 | 0.69 | 1.03 | 4.4 | -288.5 |
| 2026-08-20 08:40 | -1.89 | -0.64 | -0.66 | -0.71 | -0.05 | -1.16 | 0.61 | 0.97 | 4.4 | -288.333 |
| 2026-08-20 08:50 | -1.95 | -0.73 | -0.75 | -0.81 | -0.15 | -1.26 | 0.54 | 0.92 | 4.4 | -288.167 |
| 2026-08-20 09:00 | -2.03 | -0.81 | -0.83 | -0.91 | -0.22 | -1.33 | 0.47 | 0.85 | 4.41 | -288 |
| 2026-08-20 09:10 | -2.07 | -0.89 | -0.91 | -0.95 | -0.29 | -1.39 | 0.41 | 0.79 | 4.41 | -287.833 |

… (2,465 more rows in the original file)

**Sheet: Means\_25h**

| Step 1. Average out the tide |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The tide moves every well up and down by feet, twice a day. Averaging over 25 hours (two full tides) removes it. Each row below is the mean of 150 readings centred on the time shown. Last pumping row = final 25 hours, the applicant's window. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Window centre (h) | Window start (h) | Window end (h) | Period | River | PW-1 | OW-1 | OW-2 | OW-3 | OW-4 | P-12 | MW-7 | FW-1 | River 12 h earlier |
| h | h | h | - | ft NAVD88 | ft NAVD88 | ft NAVD88 | ft NAVD88 | ft NAVD88 | ft NAVD88 | ft NAVD88 | ft NAVD88 | ft NAVD88 | ft NAVD88 |
| -276.5 | -289 | -264 | Background | -0.1631 | 0.1972 | 0.1921 | 0.1709 | 0.432 | 0.0136 | 0.7503 | 0.9524 | 4.3984 |   |
| -264.5 | -277 | -252 | Background | -0.0386 | 0.2871 | 0.2815 | 0.2625 | 0.5088 | 0.1142 | 0.8115 | 1.0052 | 4.3939 | -0.1631 |
| -252.5 | -265 | -240 | Background | 0.1969 | 0.486 | 0.4806 | 0.4621 | 0.6952 | 0.3217 | 0.9797 | 1.1625 | 4.3892 | -0.0386 |
| -240.5 | -253 | -228 | Background | 0.2361 | 0.5355 | 0.5303 | 0.5114 | 0.7531 | 0.3659 | 1.0466 | 1.235 | 4.3869 | 0.1969 |
| -228.5 | -241 | -216 | Background | 0.1849 | 0.5055 | 0.5009 | 0.4807 | 0.7341 | 0.3281 | 1.0395 | 1.2343 | 4.3847 | 0.2361 |
| -216.5 | -229 | -204 | Background | 0.028 | 0.38 | 0.3762 | 0.3534 | 0.6201 | 0.1911 | 0.9438 | 1.1482 | 4.3784 | 0.1849 |
| -204.5 | -217 | -192 | Background | -0.0659 | 0.3001 | 0.2961 | 0.2725 | 0.5423 | 0.1079 | 0.8715 | 1.0794 | 4.3713 | 0.028 |
| -192.5 | -205 | -180 | Background | -0.1281 | 0.2389 | 0.2331 | 0.2107 | 0.4812 | 0.0484 | 0.8094 | 1.0179 | 4.3679 | -0.0659 |
| -180.5 | -193 | -168 | Background | -0.1141 | 0.2466 | 0.2393 | 0.2189 | 0.4856 | 0.0573 | 0.8077 | 1.0127 | 4.3659 | -0.1281 |
| -168.5 | -181 | -156 | Background | -0.1797 | 0.1927 | 0.1872 | 0.1664 | 0.3601 | 0.0019 | 0.7648 | 0.9713 | 4.3633 | -0.1141 |
| -156.5 | -169 | -144 | Background | -0.2681 | 0.1211 | 0.1164 | 0.0947 | 0.2843 | -0.0733 | 0.708 | 0.9186 | 4.3605 | -0.1797 |
| -144.5 | -157 | -132 | Background | -0.3969 | 0.0109 | 0.0063 | -0.0171 | 0.2665 | -0.1887 | 0.611 | 0.8285 | 4.3531 | -0.2681 |
| -132.5 | -145 | -120 | Background | -0.438 | -0.0335 | -0.0385 | -0.0611 | 0.2199 | -0.2285 | 0.5595 | 0.7753 | 4.3461 | -0.3969 |
| -120.5 | -133 | -108 | Background | -0.4107 | -0.026 | -0.0305 | -0.0515 | 0.2199 | -0.2129 | 0.5496 | 0.7595 | 4.3447 | -0.438 |
| -108.5 | -121 | -96 | Background | -0.2835 | 0.0753 | 0.0719 | 0.051 | 0.3101 | -0.1039 | 0.6258 | 0.8256 | 4.3446 | -0.4107 |
| -96.5 | -109 | -84 | Background | -0.1844 | 0.1601 | 0.1554 | 0.1343 | 0.3885 | -0.0148 | 0.6983 | 0.8936 | 4.3398 | -0.2835 |
| -84.5 | -97 | -72 | Background | -0.1427 | 0.2013 | 0.1973 | 0.1751 | 0.4295 | 0.0243 | 0.7411 | 0.9393 | 4.3351 | -0.1844 |
| -72.5 | -85 | -60 | Background | -0.1216 | 0.2235 | 0.2203 | 0.1982 | 0.4533 | 0.0444 | 0.7655 | 0.9657 | 4.332 | -0.1427 |
| -60.5 | -73 | -48 | Background | -0.1623 | 0.2034 | 0.1992 | 0.1766 | 0.4436 | 0.0172 | 0.7642 | 0.9691 | 4.3295 | -0.1216 |
| -48.5 | -61 | -36 | Background | -0.2081 | 0.1601 | 0.1545 | 0.1329 | 0.4005 | -0.0261 | 0.7237 | 0.9306 | 4.3285 | -0.1623 |
| -36.5 | -49 | -24 | Background | -0.1895 | 0.1735 | 0.1671 | 0.1456 | 0.4113 | -0.0104 | 0.7318 | 0.935 | 4.325 | -0.2081 |
| -24.5 | -37 | -12 | Background | -0.1695 | 0.1871 | 0.1813 | 0.1593 | 0.4233 | 0.0047 | 0.7399 | 0.942 | 4.3226 | -0.1895 |
| -12.5 | -25 | 0 | Background | -0.1775 | 0.1851 | 0.1812 | 0.1589 | 0.4248 | -0.0007 | 0.746 | 0.9492 | 4.3255 | -0.1695 |
| -0.5 | -13 | 12 | Mixed | -0.1792 | -4.512 | -1.0589 | -0.6395 | -0.2133 | -0.4923 | 0.3938 | 0.6952 | 4.3315 | -0.1775 |
| 11.5 | -1 | 24 | Mixed | -0.0401 | -9.123 | -2.215 | -1.3525 | -0.7908 | -0.8771 | 0.0755 | 0.4625 | 4.335 | -0.1792 |
| 23.5 | 11 | 36 | Pumping | 0.238 | -9.3262 | -2.1304 | -1.227 | -0.6922 | -0.697 | 0.1598 | 0.5354 | 4.3332 | -0.0401 |
| 35.5 | 23 | 48 | Pumping | 0.4575 | -9.1229 | -1.928 | -1.0224 | -0.4918 | -0.4929 | 0.3521 | 0.7202 | 4.3299 | 0.238 |
| 47.5 | 35 | 60 | Pumping | 0.4413 | -9.1175 | -1.9228 | -1.0189 | -0.4754 | -0.4983 | 0.3813 | 0.7585 | 4.3263 | 0.4575 |
| 59.5 | 47 | 72 | Pumping | 0.4455 | -9.0851 | -1.9067 | -1.0043 | -0.4542 | -0.4877 | 0.4101 | 0.7873 | 4.3227 | 0.4413 |
| 71.5 | 59 | 84 | Mixed | 0.4259 | -4.4097 | -0.6873 | -0.2264 | 0.1638 | -0.0169 | 0.7463 | 1.0292 | 4.3181 | 0.4455 |
| 83.5 | 71 | 96 | Mixed | 0.3495 | 0.2595 | 0.5261 | 0.5432 | 0.7953 | 0.4267 | 1.1117 | 1.3081 | 4.3114 | 0.4259 |
| 95.5 | 83 | 108 | Recovery | 0.1175 | 0.4747 | 0.4691 | 0.4468 | 0.7206 | 0.2817 | 1.0468 | 1.2518 | 4.3045 | 0.3495 |
| 107.5 | 95 | 120 | Recovery | -0.0153 | 0.3613 | 0.3547 | 0.3322 | 0.6125 | 0.1624 | 0.946 | 1.1567 | 4.2992 | 0.1175 |
| OW-3 windows that include the logger gap (centres -180.5 to -156.5 h) are biased by the missing readings. The OW-3 correction on the next sheet uses only windows after the gap. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Drawdown**

| Step 2. Drawdown with the river taken out |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| The sand wells follow the river's average level as well as its tide. Before pumping: well = c0 + c1 × river now + c2 × river 12 h earlier (least squares, background windows only). That line is then carried through the test. Drawdown = line minus measured level. |   |   |   |   |   |   |   |   |   |
| Quantity | OW-1 | OW-2 | OW-3 | OW-4 | P-12 | MW-7 | How |   |   |
| Background windows used | 22 | 22 | 12 | 22 | 22 | 22 | OW-3 uses windows after the logger gap only |   |   |
| c1, river now (ft/ft) | 0.7354 | 0.7477 | 0.5919 | 0.8283 | 0.4804 | 0.3981 | LINEST on Means\_25h, pairs in K30:L51 |   |   |
| c2, river 12 h earlier (ft/ft) | 0.1351 | 0.1259 | 0.2133 | 0.0668 | 0.299 | 0.3513 |   |   |   |
| c0 (ft NAVD88) | 0.3339 | 0.3129 | 0.5611 | 0.1583 | 0.8818 | 1.0803 |   |   |   |
| Standard error of line (ft) | 0.0042 | 0.0043 | 0.0054 | 0.0021 | 0.0099 | 0.0114 |   |   |   |
| Drawdown by window (ft) |   |   |   |   |   |   |   |   |   |
| Pumping: window centred 23.5 h | 2.6339 | 1.7128 | 1.3856 | 1.0497 | 0.8243 | 0.6255 | Steady: no trend once the river is removed |   |   |
| Pumping: window centred 35.5 h | 2.6305 | 1.7074 | 1.3745 | 1.046 | 0.8207 | 0.6258 |   |   |   |
| Pumping: window centred 47.5 h | 2.6431 | 1.7194 | 1.3954 | 1.0527 | 0.8493 | 0.6582 |   |   |   |
| Pumping: window centred 59.5 h | 2.6279 | 1.7059 | 1.3732 | 1.0445 | 0.8177 | 0.6253 |   |   |   |
| Recovery check: window centred 95.5 h | -0.0016 | -0.002 | -0.0153 | -0.0028 | -0.004 | -0.0019 | Should be about zero after the pump is off. It is. |   |   |
| Recovery check: window centred 107.5 h | -0.0161 | -0.0159 | -0.0354 | -0.0089 | -0.0364 | -0.0412 |   |   |   |
| Adopted drawdown at 75 gpm (ft) | 2.6339 | 1.7109 | 1.381 | 1.0477 | 0.8292 | 0.6364 | Mean of the windows centred 35.5, 47.5 and 59.5 h |   |   |
| Applicant's method: background mean less final 25 h (ft) | 2.134 | 1.21 | 0.9167 | 0.5355 | 0.3743 | 0.198 | Their tide forecast averages to zero over 25 h, so this is their number |   |   |
| Applicant, Table 5-2 (ft) |   |   |   |   | 0.36 | 0.19 |   |   |   |
| Drawdown hidden by the rise in the river (ft) | 0.4999 | 0.5009 | 0.4643 | 0.5122 | 0.4549 | 0.4384 | Adopted less applicant |   |   |
| River mean level, background (ft NAVD88) | -0.1254 |   |   |   |   |   |   |   |   |
| River mean level, final 25 h of pumping (ft NAVD88) | 0.4455 |   |   |   |   |   |   |   |   |
| Rise in the river during the test (ft) | 0.5709 | Pump log, Sept 2 21:00: "Wind strong from NE". A tide table cannot forecast this. |   |   |   |   |   |   |   |
| Fill well FW-1: background mean, last 24 h before pump on (ft) | 4.3255 |   |   |   |   |   |   |   |   |
| Fill well FW-1: mean, final 25 h of pumping (ft) | 4.3227 | No response to three days of pumping 52 ft away |   |   |   |   |   | River pairs for the line |   |
|   |   |   |   |   |   |   |   | River now (ft) | River 12 h earlier (ft) |
|   |   |   |   |   |   |   |   | -0.0386 | -0.1631 |
|   |   |   |   |   |   |   |   | 0.1969 | -0.0386 |
|   |   |   |   |   |   |   |   | 0.2361 | 0.1969 |
|   |   |   |   |   |   |   |   | 0.1849 | 0.2361 |
|   |   |   |   |   |   |   |   | 0.028 | 0.1849 |
|   |   |   |   |   |   |   |   | -0.0659 | 0.028 |
|   |   |   |   |   |   |   |   | -0.1281 | -0.0659 |
|   |   |   |   |   |   |   |   | -0.1141 | -0.1281 |
|   |   |   |   |   |   |   |   | -0.1797 | -0.1141 |
|   |   |   |   |   |   |   |   | -0.2681 | -0.1797 |
|   |   |   |   |   |   |   |   | -0.3969 | -0.2681 |
|   |   |   |   |   |   |   |   | -0.438 | -0.3969 |
|   |   |   |   |   |   |   |   | -0.4107 | -0.438 |
|   |   |   |   |   |   |   |   | -0.2835 | -0.4107 |
|   |   |   |   |   |   |   |   | -0.1844 | -0.2835 |
|   |   |   |   |   |   |   |   | -0.1427 | -0.1844 |
|   |   |   |   |   |   |   |   | -0.1216 | -0.1427 |
|   |   |   |   |   |   |   |   | -0.1623 | -0.1216 |
|   |   |   |   |   |   |   |   | -0.2081 | -0.1623 |
|   |   |   |   |   |   |   |   | -0.1895 | -0.2081 |
|   |   |   |   |   |   |   |   | -0.1695 | -0.1895 |
|   |   |   |   |   |   |   |   | -0.1775 | -0.1695 |

**Sheet: River\_fit**

| Step 3. Fit the river as the source of water |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A straight river that holds its level acts like an equal and opposite well on the far side (image well). Steady drawdown s = Q/(2πT) × ln(ri/r): r = distance to the well, ri = distance to its image. Two unknowns, T and the effective shoreline E0, are fitted to six wells. |   |   |   |   |   |   |   |   |   |   |   |   |
| Well | r (ft) | Field drawdown (ft) | ri at best E0 (ft) | ln(ri/r) | River model (ft) | Misfit (ft) | Leaky model, applicant (ft) | Misfit (ft) |   | Is the water coming down through the clay? |   |   |
| OW-1 | 44.9782 | 2.6339 | 592.696 | 2.5785 | 2.6229 | -0.011 | 2.5802 | -0.0536 |   | Test | Value | Unit |
| OW-2 | 109.238 | 1.7109 | 582.905 | 1.6745 | 1.7033 | -0.0076 | 1.6816 | -0.0293 |   | Clay K needed for B = 470 ft (T·b/B²) | 0 | cm/s |
| OW-3 | 199.424 | 1.381 | 792.606 | 1.3799 | 1.4036 | 0.0226 | 1.1106 | -0.2705 |   | Clay K measured, highest of three | 0 | cm/s |
| OW-4 | 159.891 | 1.0477 | 443.091 | 1.0193 | 1.0368 | -0.0109 | 1.3142 | 0.2664 |   | Needed ÷ highest measured | 85.7684 | times |
| P-12 | 462.108 | 0.8292 | 1057.05 | 0.8274 | 0.8417 | 0.0124 | 0.4504 | -0.3788 |   | Leakage factor with highest measured K | 4352.73 | ft |
| MW-7 | 650 | 0.6364 | 1235.4 | 0.6422 | 0.6532 | 0.0168 | 0.2603 | -0.3762 |   | OW-3, inland, 199 ft: field less leaky model | 0.2705 | ft |
| Root mean square misfit |   |   |   |   |   | 0.0144 |   | 0.2686 |   | OW-4, river side, 160 ft: field less leaky model | -0.2664 | ft |
|   |   |   |   |   |   |   |   |   |   | Conductivity of pumped water, start | 9100 | uS/cm |
| Best fit |   |   |   |   |   |   |   |   |   | Conductivity of pumped water, end | 13060 | uS/cm |
| E0 (ft E) | 1202.5 | Trial value with the smallest sum of squares below. 57 ft offshore of the bulkhead: the soft river bed slows the connection but does not stop it. |   |   |   |   |   |   |   | Chloride at 24 h | 3580 | mg/L |
| T (ft²/d) | 2258.95 | From the slope at that E0. Within 3% of the applicant's 2,200. |   |   |   |   |   |   |   | Chloride at 72 h | 4390 | mg/L |
| Offshore (ft) | 57.5 |   |   |   |   |   |   |   |   | Leakage has no direction. Here the river-side well is drawn down |   |   |
|   |   |   |   |   |   |   |   |   |   | less, and the inland well more, than distance alone explains. |   |   |
| Trial shorelines. For each E0 the best slope m = Σ(x·s)/Σ(x²), with x = ln(ri/r). T = Q/(2πm). |   |   |   |   |   |   |   |   |   | Conductivity and chloride: Enclosure B, Pump\_log. Rising salt = river water. |   |   |
| Field s (ft) | 2.6339 | 1.7109 | 1.381 | 1.0477 | 0.8292 | 0.6364 |   |   |   |   |   |   |
| E0 trial | x OW-1 | x OW-2 | x OW-3 | x OW-4 | x P-12 | x MW-7 | - | Slope m | Sum of squares |   |   |   |
| ft E | - | - | - | - | - | - | - | ft | ft² |   |   |   |
| 1150 | 2.7412 | 1.8379 | 1.5042 | 1.2312 | 0.9221 | 0.7231 |   | 0.9322 | 0.019 |   |   |   |
| 1152.5 | 2.7341 | 1.8307 | 1.4986 | 1.2221 | 0.9178 | 0.7194 |   | 0.9357 | 0.0176 |   |   |   |
| 1155 | 2.7268 | 1.8234 | 1.493 | 1.2129 | 0.9135 | 0.7157 |   | 0.9393 | 0.0162 |   |   |   |
| 1157.5 | 2.7195 | 1.8161 | 1.4874 | 1.2035 | 0.9091 | 0.712 |   | 0.9429 | 0.0149 |   |   |   |
| 1160 | 2.7122 | 1.8087 | 1.4817 | 1.1941 | 0.9048 | 0.7082 |   | 0.9465 | 0.0136 |   |   |   |
| 1162.5 | 2.7048 | 1.8013 | 1.476 | 1.1847 | 0.9004 | 0.7044 |   | 0.9502 | 0.0124 |   |   |   |
| 1165 | 2.6974 | 1.7938 | 1.4702 | 1.1751 | 0.896 | 0.7007 |   | 0.954 | 0.0112 |   |   |   |
| 1167.5 | 2.6899 | 1.7863 | 1.4645 | 1.1654 | 0.8916 | 0.6969 |   | 0.9578 | 0.01 |   |   |   |
| 1170 | 2.6823 | 1.7787 | 1.4587 | 1.1556 | 0.8871 | 0.6931 |   | 0.9616 | 0.0089 |   |   |   |
| 1172.5 | 2.6747 | 1.771 | 1.4528 | 1.1458 | 0.8826 | 0.6892 |   | 0.9655 | 0.0079 |   |   |   |
| 1175 | 2.667 | 1.7633 | 1.4469 | 1.1358 | 0.8782 | 0.6854 |   | 0.9695 | 0.0069 |   |   |   |
| 1177.5 | 2.6593 | 1.7556 | 1.441 | 1.1258 | 0.8737 | 0.6815 |   | 0.9735 | 0.006 |   |   |   |
| 1180 | 2.6515 | 1.7477 | 1.4351 | 1.1156 | 0.8691 | 0.6777 |   | 0.9776 | 0.0052 |   |   |   |
| 1182.5 | 2.6436 | 1.7398 | 1.4291 | 1.1054 | 0.8646 | 0.6738 |   | 0.9817 | 0.0044 |   |   |   |
| 1185 | 2.6357 | 1.7319 | 1.4231 | 1.095 | 0.86 | 0.6699 |   | 0.986 | 0.0037 |   |   |   |
| 1187.5 | 2.6277 | 1.7239 | 1.417 | 1.0845 | 0.8554 | 0.666 |   | 0.9902 | 0.003 |   |   |   |
| 1190 | 2.6197 | 1.7158 | 1.4109 | 1.0739 | 0.8508 | 0.6621 |   | 0.9945 | 0.0025 |   |   |   |
| 1192.5 | 2.6116 | 1.7077 | 1.4048 | 1.0632 | 0.8462 | 0.6581 |   | 0.9989 | 0.0021 |   |   |   |
| 1195 | 2.6034 | 1.6995 | 1.3986 | 1.0524 | 0.8415 | 0.6542 |   | 1.0034 | 0.0017 |   |   |   |
| 1197.5 | 2.5952 | 1.6912 | 1.3924 | 1.0415 | 0.8369 | 0.6502 |   | 1.0079 | 0.0014 |   |   |   |
| 1200 | 2.5869 | 1.6829 | 1.3862 | 1.0305 | 0.8322 | 0.6462 |   | 1.0125 | 0.0013 |   |   |   |
| 1202.5 | 2.5785 | 1.6745 | 1.3799 | 1.0193 | 0.8274 | 0.6422 |   | 1.0172 | 0.0012 |   |   |   |
| 1205 | 2.5701 | 1.666 | 1.3736 | 1.008 | 0.8227 | 0.6382 |   | 1.0219 | 0.0013 |   |   |   |
| 1207.5 | 2.5615 | 1.6575 | 1.3672 | 0.9966 | 0.8179 | 0.6341 |   | 1.0268 | 0.0015 |   |   |   |
| 1210 | 2.5529 | 1.6489 | 1.3608 | 0.985 | 0.8131 | 0.6301 |   | 1.0317 | 0.0019 |   |   |   |
| 1212.5 | 2.5443 | 1.6402 | 1.3544 | 0.9733 | 0.8083 | 0.626 |   | 1.0366 | 0.0024 |   |   |   |
| 1215 | 2.5355 | 1.6315 | 1.3479 | 0.9615 | 0.8035 | 0.6219 |   | 1.0417 | 0.003 |   |   |   |
| 1217.5 | 2.5267 | 1.6226 | 1.3413 | 0.9495 | 0.7986 | 0.6178 |   | 1.0468 | 0.0038 |   |   |   |
| 1220 | 2.5178 | 1.6137 | 1.3348 | 0.9374 | 0.7938 | 0.6137 |   | 1.052 | 0.0048 |   |   |   |
| 1222.5 | 2.5089 | 1.6047 | 1.3282 | 0.9252 | 0.7889 | 0.6096 |   | 1.0573 | 0.006 |   |   |   |
| 1225 | 2.4998 | 1.5957 | 1.3215 | 0.9128 | 0.7839 | 0.6054 |   | 1.0627 | 0.0074 |   |   |   |
| 1227.5 | 2.4907 | 1.5866 | 1.3148 | 0.9002 | 0.779 | 0.6012 |   | 1.0682 | 0.009 |   |   |   |
| 1230 | 2.4814 | 1.5773 | 1.308 | 0.8875 | 0.774 | 0.5971 |   | 1.0738 | 0.0108 |   |   |   |
| 1232.5 | 2.4721 | 1.568 | 1.3012 | 0.8746 | 0.769 | 0.5928 |   | 1.0795 | 0.0128 |   |   |   |
| 1235 | 2.4627 | 1.5587 | 1.2944 | 0.8616 | 0.764 | 0.5886 |   | 1.0852 | 0.0152 |   |   |   |
| 1237.5 | 2.4533 | 1.5492 | 1.2875 | 0.8484 | 0.7589 | 0.5844 |   | 1.0911 | 0.0177 |   |   |   |
| 1240 | 2.4437 | 1.5396 | 1.2806 | 0.835 | 0.7538 | 0.5801 |   | 1.097 | 0.0206 |   |   |   |
| 1242.5 | 2.434 | 1.53 | 1.2736 | 0.8214 | 0.7487 | 0.5759 |   | 1.1031 | 0.0238 |   |   |   |
| 1245 | 2.4243 | 1.5203 | 1.2666 | 0.8077 | 0.7436 | 0.5716 |   | 1.1093 | 0.0273 |   |   |   |
| 1247.5 | 2.4144 | 1.5104 | 1.2595 | 0.7937 | 0.7385 | 0.5673 |   | 1.1156 | 0.0312 |   |   |   |

… (5 more rows in the original file)

**Sheet: Unit\_drawdown**

| Step 4. Effect of the twelve wells, per gallon a minute |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each well takes an equal share. Term for each well = ln(ri/r) for the river model and K0(r/B) for the applicant's leaky model. Sum the twelve, divide by 12, multiply by 192.5/(2πT). The result is feet of drawdown for each gpm of total pumping. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   | Scan for the weakest point: unit drawdown on a 10 ft grid inside the excavation (ft/gpm, river model) |   |   |   |   |   |   |   |
| Target | Centre of excavation | Weakest point in excavation | Tunnel, nearest point | P-12 | MW-7 | 50 ft line at N 2160 | Tunnel east face at N 2160 | N \\ E | 1440 | 1450 | 1460 | 1470 | 1480 | 1490 | 1500 |
| Easting (ft) | 1500 | 1440 | 1970 | 1962 | 2130 | 2060 | 2010 | 1925 | 0.0247 | 0.0246 | 0.0252 | 0.0262 | 0.0275 | 0.0268 | 0.0267 |
| Northing (ft) | 2000 | 1935 | 2000 | 1990 | 2160 | 2160 | 2160 | 1935 | 0.0242 | 0.0248 | 0.0254 | 0.026 | 0.0266 | 0.0268 | 0.0269 |
|   |   |   |   |   |   |   |   | 1945 | 0.0243 | 0.0249 | 0.0255 | 0.026 | 0.0264 | 0.0266 | 0.0269 |
| River model, ln(ri/r) |   |   |   |   |   |   |   | 1955 | 0.0246 | 0.0252 | 0.0256 | 0.026 | 0.0263 | 0.0266 | 0.0268 |
| DW-1 | 1.664 | 1.2293 | 0.6206 | 0.6253 | 0.5102 | 0.5531 | 0.5885 | 1965 | 0.0254 | 0.0255 | 0.0257 | 0.026 | 0.0263 | 0.0265 | 0.0268 |
| DW-2 | 1.9584 | 1.2748 | 0.7444 | 0.7501 | 0.6095 | 0.6617 | 0.7049 | 1975 | 0.0264 | 0.0258 | 0.0258 | 0.026 | 0.0263 | 0.0265 | 0.0267 |
| DW-3 | 2.0278 | 1.246 | 0.8706 | 0.8773 | 0.7092 | 0.7714 | 0.8231 | 1985 | 0.0254 | 0.0256 | 0.0258 | 0.026 | 0.0263 | 0.0265 | 0.0267 |
| DW-4 | 1.8761 | 1.1762 | 1.0066 | 1.0143 | 0.8149 | 0.8883 | 0.9498 | 1995 | 0.025 | 0.0255 | 0.0258 | 0.026 | 0.0263 | 0.0265 | 0.0267 |
| DW-5 | 2.2562 | 1.371 | 1.021 | 1.032 | 0.8011 | 0.87 | 0.9269 | 2005 | 0.025 | 0.0255 | 0.0258 | 0.026 | 0.0263 | 0.0265 | 0.0267 |
| DW-6 | 2.2562 | 1.5299 | 1.021 | 1.0348 | 0.7821 | 0.8449 | 0.8959 | 2015 | 0.0254 | 0.0256 | 0.0258 | 0.026 | 0.0263 | 0.0265 | 0.0267 |
| DW-7 | 1.8761 | 1.5689 | 1.0066 | 1.0226 | 0.7579 | 0.8137 | 0.8578 | 2025 | 0.0264 | 0.0258 | 0.0258 | 0.026 | 0.0263 | 0.0265 | 0.0267 |
| DW-8 | 2.0278 | 1.9119 | 0.8706 | 0.8838 | 0.6623 | 0.7106 | 0.749 | 2035 | 0.0254 | 0.0255 | 0.0257 | 0.026 | 0.0263 | 0.0265 | 0.0268 |
| DW-9 | 1.9584 | 2.5184 | 0.7444 | 0.7552 | 0.571 | 0.6123 | 0.6451 | 2045 | 0.0246 | 0.0252 | 0.0256 | 0.026 | 0.0263 | 0.0266 | 0.0268 |
| DW-10 | 1.664 | 3.477 | 0.6206 | 0.6293 | 0.4793 | 0.5137 | 0.5411 | 2055 | 0.0243 | 0.0249 | 0.0255 | 0.026 | 0.0264 | 0.0266 | 0.0269 |
| DW-11 | 2.0407 | 2.4895 | 0.6275 | 0.6351 | 0.4926 | 0.5305 | 0.5611 | 2065 | 0.0242 | 0.0248 | 0.0254 | 0.026 | 0.0266 | 0.0268 | 0.0269 |
| DW-12 | 2.0407 | 1.6614 | 0.6275 | 0.6337 | 0.5029 | 0.5436 | 0.577 | 2075 | 0.0247 | 0.0246 | 0.0252 | 0.0262 | 0.0275 | 0.0268 | 0.0267 |
| Mean of twelve | 1.9705 | 1.7879 | 0.8151 | 0.8245 | 0.6411 | 0.6928 | 0.735 |   |   |   |   |   |   |   |   |
| Unit drawdown, river model (ft/gpm) | 0.0267 | 0.0242 | 0.0111 | 0.0112 | 0.0087 | 0.0094 | 0.01 |   |   |   |   |   |   |   |   |
| Applicant's leaky model, K0(r/B) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| DW-1 | 1.678 | 1.3528 | 0.3418 | 0.3482 | 0.2176 | 0.2642 | 0.3044 |   |   |   |   |   |   |   |   |
| DW-2 | 1.8868 | 1.3209 | 0.3877 | 0.395 | 0.245 | 0.2984 | 0.3445 |   |   |   |   |   |   |   |   |
| DW-3 | 1.8868 | 1.2288 | 0.4396 | 0.4477 | 0.2756 | 0.3366 | 0.3896 |   |   |   |   |   |   |   |   |
| DW-4 | 1.678 | 1.1051 | 0.5013 | 0.5105 | 0.3114 | 0.3817 | 0.4431 |   |   |   |   |   |   |   |   |
| DW-5 | 2.0498 | 1.2932 | 0.5122 | 0.524 | 0.3027 | 0.3691 | 0.4266 |   |   |   |   |   |   |   |   |
| DW-6 | 2.0498 | 1.4474 | 0.5122 | 0.5262 | 0.2906 | 0.3521 | 0.4045 |   |   |   |   |   |   |   |   |
| DW-7 | 1.678 | 1.4853 | 0.5013 | 0.5169 | 0.2756 | 0.3312 | 0.3778 |   |   |   |   |   |   |   |   |
| DW-8 | 1.8868 | 1.8814 | 0.4396 | 0.4526 | 0.2463 | 0.2958 | 0.3374 |   |   |   |   |   |   |   |   |
| DW-9 | 1.8868 | 2.5514 | 0.3877 | 0.3988 | 0.2207 | 0.265 | 0.3021 |   |   |   |   |   |   |   |   |
| DW-10 | 1.678 | 3.5915 | 0.3418 | 0.3513 | 0.1974 | 0.2368 | 0.2699 |   |   |   |   |   |   |   |   |
| DW-11 | 2.0498 | 2.6061 | 0.347 | 0.3557 | 0.206 | 0.2484 | 0.2844 |   |   |   |   |   |   |   |   |
| DW-12 | 2.0498 | 1.7828 | 0.347 | 0.3547 | 0.2127 | 0.2576 | 0.296 |   |   |   |   |   |   |   |   |
| Mean of twelve | 1.8715 | 1.8039 | 0.4216 | 0.4318 | 0.2501 | 0.3031 | 0.3483 |   |   |   |   |   |   |   |   |
| Unit drawdown, applicant (ft/gpm) | 0.0261 | 0.0251 | 0.0059 | 0.006 | 0.0035 | 0.0042 | 0.0049 |   |   |   |   |   |   |   |   |
| Check: the applicant's Table 7-1 is reproduced |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Tunnel (ft) | P-12 (ft) | MW-7 (ft) | Centre (ft) |   |   |   |   |   |   |   |   |   |   |   |
| Stage 1, recomputed | 1.1742 | 1.2027 | 0.6967 | 5.2126 |   |   |   |   |   |   |   |   |   |   |   |
| Stage 1, Table 7-1 | 1.17 | 1.2 | 0.69 | 5.2 |   |   |   |   |   |   |   |   |   |   |   |
| Stage 2, recomputed | 2.7477 | 2.8143 | 1.6302 | 12.1975 |   |   |   | Minimum | 0.0242 |   |   |   |   |   |   |
| Stage 2, Table 7-1 | 2.75 | 2.81 | 1.63 | 12.2 |   |   |   | Easting | 1440 | The minimum lies on the west edge, nearest the river (first column of the scan) |   |   |   |   |   |
|   |   |   |   |   |   |   |   | Northing | 1935 |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Required**

| Step 5. How much pumping the excavation needs |   |   |   |   |
|---|---|---|---|---|
| Their calculation mixes two datums (subgrade in BHD, head in NAVD88) and uses the mean head, not high tide. The first makes the need look larger, the second smaller. Corrected here. ACS-07 clause 3.2 asks for the conditions that govern. |   |   |   |   |
| Quantity | Stage 1 | Stage 2 | Unit | Basis |
| Subgrade | -3 | -10 | ft BHD | DW-102 |
| Subgrade in the datum of the water levels | -1.54 | -8.54 | ft NAVD88 | +1.46 ft |
| Target head | -3.54 | -10.54 | ft NAVD88 | 2 ft below subgrade |
| Mean head in sand before pumping | 0.2272 | 0.2272 | ft NAVD88 | OW-1, background |
| Highest head in sand before pumping | 2.26 | 2.26 | ft NAVD88 | OW-1, background, high tide Aug 30-31 |
| Seasonal rise at the excavation | 0.1038 | 0.2144 | ft | P-12 record, scaled to the distance from the river |
| Drawdown needed at mean head | 3.7672 | 10.7672 | ft |   |
| Drawdown needed at high tide | 5.8 | 12.8 | ft | Governs |
| Drawdown needed at high tide plus season | 5.9038 | 13.0144 | ft |   |
| Applicant's figure | 5.2 | 12.2 | ft | Enclosure A, Table 6-1 |
| Rate needed at mean head, centre | 140.958 | 402.877 | gpm | Step 4 |
| Rate needed at high tide, centre | 217.019 | 478.938 | gpm | Step 4. Comparable with applicant |
| Rate needed at high tide plus season, centre | 220.903 | 486.959 | gpm |   |
| Rate needed at high tide plus season, weakest point | 243.475 | 536.718 | gpm | West edge, nearest the river |
| Applicant's calculated rate | 200 | 468 | gpm | Their two errors nearly cancel |
| Can Stage 1 be dug at the recommended cap? |   |   |   |   |
| Quantity | At the cap | At reduced rate | Unit | Basis |
| Pumping rate | 230 | 170 | gpm | Recommended in this review |
| Head at centre, high tide plus season | -3.7831 | -2.1796 | ft NAVD88 |   |
| Head at weakest point, high tide plus season | -3.2133 | -1.7584 | ft NAVD88 |   |
| Head below Stage 1 subgrade, centre | 2.2431 | 0.6396 | ft | 2 ft wanted, 0 ft = holes start to flow |
| Head below Stage 1 subgrade, weakest point | 1.6733 | 0.2184 | ft |   |
| What happens at Stage 1 subgrade if the pumps simply stop |   |   |   |   |
| Quantity | Mean head | High tide | Unit | Basis |
| Clay left below subgrade | 6.3 | 6.3 | ft | DW-102 and borings |
| Saturated unit weight of clay | 98.8191 | 98.8191 | lb/ft³ | From void ratio and water content, saturated |
| Weight of clay plug | 622.56 | 622.56 | lb/ft² |   |
| Uplift from sand | 503.394 | 630.24 | lb/ft² |   |
| Weight ÷ uplift | 1.2367 | 0.9878 | - | At or below 1.0 the floor lifts. Side friction and piles ignored |
| Sewer authorization SD-26-3381: 0 gpm within two hours of a wet weather notice |   |   |   |   |
| Water to be held for each hour at the cap | 13800 |   | gal | Enclosure E |
| Water to be held for each hour at the reduced rate | 10200 |   | gal | Enclosure E |

**Sheet: Tunnel**

| Step 6. Drawdown at the tunnel |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Rate × unit drawdown at the nearest point (E 1970). Low and high come from the spread of ways of reading P-12 (Uncertainty sheet). P-12 stands 8 ft from the tube, so this is a measurement scaled up, not a forecast from a distant test. |   |   |   |   |   |   |
| Case | Rate (gpm) | Best (ft) | Low (ft) | High (ft) | Applicant's model (ft) | Against 3.0 ft limit (best) |
| Pumping test rate | 75 | 0.8291 | 0.7649 | 0.8703 | 0.4403 | Under review level |
| Stage 1, reduced rate in letter | 170 | 1.8794 | 1.7339 | 1.9727 | 0.9981 | Under review level |
| Stage 1, applicant's calculated rate | 200 | 2.2111 | 2.0399 | 2.3208 | 1.1742 | Under limit, over review level |
| Stage 1, recommended cap | 230 | 2.5427 | 2.3458 | 2.669 | 1.3504 | Under limit, over review level |
| Stage 1, requested maximum | 250 | 2.7638 | 2.5498 | 2.901 | 1.4678 | Under limit, over review level |
| Stage 2, needed at mean head | 402.877 | 4.4539 | 4.1091 | 4.6751 | 2.3654 | Over |
| Stage 2, needed at high tide | 478.938 | 5.2948 | 4.8848 | 5.5577 | 2.8119 | Over |
| Stage 2, requested maximum | 550 | 6.0804 | 5.6096 | 6.3823 | 3.2291 | Over |
| Greatest rate that keeps the tunnel at 3.0 ft (best) | 271.363 | gpm |   |   |   |   |
| Same, using the high unit drawdown | 258.527 | gpm |   |   |   |   |
| Drawdown that rate gives at the centre of the excavation | 7.2524 | ft |   |   |   |   |
| Drawdown Stage 2 needs there at high tide | 12.8 | ft | So a lower cap does not rescue Stage 2 |   |   |   |
| Check without any aquifer model |   |   |   |   |   |   |
| P-12 drawdown measured at 75 gpm | 0.8292 | ft |   |   |   |   |
| Scaled to the requested Stage 2 rate (× 550/75) | 6.081 | ft at P-12 |   |   |   |   |
| Applicant's own measured 0.36 ft, scaled the same way | 2.64 | ft at P-12 (their river error left in) |   |   |   |   |
| Settlement in proportion to 1958 (for Tunnel Structures, not a forecast) |   |   |   |   |   |   |
| 1958 settlement of the fan house | 1.4 | in, for 4 to 5 ft over eleven weeks. Diaz memo |   |   |   |   |
| 1958 drawdown, middle of range | 4.5 | ft |   |   |   |   |
| Straight-line settlement at the Stage 1 cap | 0.7911 | in. Likely an upper figure: the clay has carried the 1958 load already |   |   |   |   |

**Sheet: Ames**

| Step 7. Movement of the Ames groundwater |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Speed of contaminant = T/b × (natural gradient + added gradient) ÷ (porosity × retardation factor). Added gradient = difference in drawdown between MW-7 and the 50 ft line, divided by the 70 ft between them. Straight line west at N 2160. Spreading ahead of the front and decay are both ignored. |   |   |   |   |   |   |
| Added gradient for each gpm | 0 | ft/ft per gpm |   |   |   |   |
| Distance, MW-7 to the 50 ft line (E 2060) | 70 | ft |   |   |   |   |
| Distance, MW-7 to the tunnel (E 2010) | 120 | ft |   |   |   |   |
| Distance, inferred TCE edge to the 50 ft line | 45 | ft |   |   |   |   |
| Quantity | No pumping | Stage 1 at cap | Stage 1 at 250 | Stage 2, high tide | Stage 2 at 550 | Unit |
| Pumping rate | 0 | 230 | 250 | 478.938 | 550 | gpm |
| Gradient to the west | 0.0012 | 0.0035 | 0.0037 | 0.006 | 0.0067 | ft/ft |
| Times natural | 1 | 2.9213 | 3.0884 | 5.0009 | 5.5945 | times |
| Water velocity | 0.1971 | 0.5759 | 0.6089 | 0.9859 | 1.1029 | ft/d |
| cis-1,2-DCE velocity | 0.1643 | 0.4799 | 0.5074 | 0.8216 | 0.9191 | ft/d |
| TCE velocity | 0.1408 | 0.4114 | 0.4349 | 0.7042 | 0.7878 | ft/d |
| Days, cis-1,2-DCE from MW-7 to the 50 ft line | 426.083 | 145.852 | 137.962 | 85.2016 | 76.1609 | days |
| Days, TCE from inferred edge to the 50 ft line | 319.563 | 109.389 | 103.471 | 63.9012 | 57.1207 | days |
| Days, vinyl chloride from MW-7 to the 50 ft line | 355.07 | 121.543 | 114.968 | 71.0013 | 63.4674 | days |
| Where the front ends up |   |   |   |   |   |   |
| Position (ft E). 50 ft line = 2060. Tunnel face = 2010 | cis-1,2-DCE from MW-7 | TCE from MW-7 | TCE from inferred edge |   |   |   |
| Start | 2130 | 2130 | 2105 |   |   |   |
| End of Stage 1 (10 weeks at cap) | 2096.4 | 2101.2 | 2076.2 |   |   |   |
| End of Stage 2 (26 more weeks at the high-tide rate) | 1946.88 | 1973.04 | 1948.04 |   |   |   |
| Same 36 weeks with no pumping | 2088.6 | 2094.51 | 2069.51 |   |   |   |
| Days into Stage 2 when the 50 ft line is reached | 44.31 | 58.5103 | 23.0096 |   |   |   |
| Days into Stage 2 when the tunnel face is reached | 105.168 | 129.512 | 94.0109 |   |   |   |
| Same test with the applicant's own drawdowns, Stage 2 at 468 gpm |   |   |   |   |   |   |
| Added gradient, their leaky model | 0.0049 | ft/ft |   |   |   |   |
| cis-1,2-DCE velocity, their T, thickness and porosity | 0.8171 | ft/d |   |   |   |   |
| Days from MW-7 to the 50 ft line | 85.6676 | days of a 182-day stage. Clause 4.3 fails on their own figures |   |   |   |   |
| If the estimate is low: thick sand (75 ft) and high porosity (0.30) |   |   |   |   |   |   |
| Reduction in speed | 0.6111 | × |   |   |   |   |
| cis-1,2-DCE position, end of Stage 2 | 2018.09 | ft E. Still past 2060 |   |   |   |   |
| If the estimate is high: porosity 0.20, 50 ft of sand. TCE from inferred edge, end of Stage 1 | 2065.41 | ft E. Just short of 2060 |   |   |   |   |
| Direct field check of the gradient: MW-7 level minus P-12 level (25 h means) |   |   |   |   |   |   |
| Background | 0.2009 | ft |   |   |   |   |
| Final 25 h at 75 gpm | 0.3772 | ft. Nearly double, at one seventh of the Stage 2 rate |   |   |   |   |
| Increase measured | 0.1763 | ft |   |   |   |   |
| Increase from river model | 0.1884 | ft |   |   |   |   |
| How long Stage 1 could be held at the cap (from row 16 and 17) |   |   |   |   |   |   |
| Weeks before cis-1,2-DCE now at MW-7 reaches the 50 ft line | 20.836 |   |   |   |   |   |
| Weeks before TCE at the inferred edge reaches it | 15.627 |   |   |   |   |   |
| Stage 1 plus the eleven weeks the wall would add | 21 | weeks. So a hold is not free. It needs the sentry wells |   |   |   |   |

**Sheet: Response**

| Step 8. How fast the tunnel responds (Tunnel Structures' question) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Time-dependent form of the same model: s = Q/(4πT) × \[W(u) − W(ui)\], u = r²S/(4Tt). W is the Theis well function, computed with the Abramowitz and Stegun approximations (5.1.53 and 5.1.56). One well at the centre of the ring stands in for the twelve. The field columns are P-12 itself with the tide … |   |   |   |   |   |   |   |   |   |   |
| r (ft) | 462.108 | PW-1 to P-12 |   | Tide efficiency | 0.4215 | P-12 on river 90 min earlier, background. Applicant 0.42 at 95 min |   |   |   |   |
| ri (ft) | 1057.05 | image to P-12 |   | Intercept (ft) | 0.8355 |   |   |   |   |   |
| Time after pump on or off | u | ui | W(u) | W(ui) | Drawdown, model (ft) | Share of final, model | Share of final, field, pump on | Share of change, field, pump off | Field, tide removed, at pump on (ft) | Field, tide removed, at pump off (ft) |
| h | - | - | - | - | ft | % | % | % | ft | 0.5885 |
| 0.1667 | 1.3272 | 6.9446 | 0.1299 | 0.0001 | 0.066 | 0.0784 | 0.0421 | 0.1188 | 0.0349 | 0.49 |
| 0.3333 | 0.6636 | 3.4723 | 0.4008 | 0.0072 | 0.2002 | 0.2378 | 0.1994 | 0.2674 | 0.1654 | 0.3668 |
| 0.5 | 0.4424 | 2.3149 | 0.6362 | 0.0319 | 0.3074 | 0.3652 | 0.3136 | 0.3989 | 0.2601 | 0.2578 |
| 0.6667 | 0.3318 | 1.7362 | 0.8322 | 0.0709 | 0.3872 | 0.46 | 0.412 | 0.4701 | 0.3416 | 0.1987 |
| 0.8333 | 0.2654 | 1.3889 | 0.9979 | 0.1182 | 0.4474 | 0.5316 | 0.4742 | 0.5672 | 0.3932 | 0.1182 |
| 1 | 0.2212 | 1.1574 | 1.141 | 0.1695 | 0.4941 | 0.587 | 0.5516 | 0.6041 | 0.4574 | 0.0876 |
| 1.5 | 0.1475 | 0.7716 | 1.4791 | 0.3271 | 0.5859 | 0.6962 | 0.678 | 0.7281 | 0.5622 | -0.0153 |
| 2 | 0.1106 | 0.5787 | 1.7322 | 0.4744 | 0.6397 | 0.7601 | 0.7601 | 0.8045 | 0.6303 | -0.0786 |
| 3 | 0.0737 | 0.3858 | 2.1025 | 0.7268 | 0.6997 | 0.8313 | 0.8609 | 0.8492 | 0.7139 | -0.1156 |
| 4 | 0.0553 | 0.2894 | 2.3723 | 0.9326 | 0.7322 | 0.87 | 0.9473 | 0.8663 | 0.7855 | -0.1299 |
| 6 | 0.0369 | 0.1929 | 2.7597 | 1.2523 | 0.7667 | 0.9109 | 0.9668 | 0.8758 | 0.8017 | -0.1377 |
| 8 | 0.0277 | 0.1447 | 3.0383 | 1.4956 | 0.7846 | 0.9322 | 0.9973 | 0.8832 | 0.827 | -0.1438 |
| 12 | 0.0184 | 0.0965 | 3.4347 | 1.8557 | 0.8031 | 0.9542 |   |   |   |   |
| 24 | 0.0092 | 0.0482 | 4.1187 | 2.5023 | 0.8221 | 0.9768 |   |   |   |   |
| 48 | 0.0046 | 0.0241 | 4.8072 | 3.1717 | 0.8318 | 0.9883 |   |   |   |   |
| Time to reach, model (interpolated) |   |   |   |   |   |   |   |   |   |   |
| 0.5 | 0.7597 | h |   |   |   |   |   |   |   |   |
| 0.75 | 1.9213 | h |   |   |   |   |   |   |   |   |
| 0.9 | 5.4674 | h |   |   |   |   |   |   |   |   |
| The field shares carry the remaining tide error, about ±0.08 ft or ±10%. They follow the model. Start and stop are mirror images: the tunnel recovers as fast as it is drawn down. |   |   |   |   |   |   |   |   |   |   |
| Check of S: early drawdown at OW-1 and OW-2 (applicant's corrected values) against the river model |   |   |   |   |   |   |   |   |   |   |
| Time (min) | OW-1 field (ft) | OW-1 model (ft) | OW-2 field (ft) | OW-2 model (ft) | OW-1 u | OW-1 ui | OW-2 u | OW-2 ui |   |   |
| 2 | 1.13 | 1.1451 | 0.38 | 0.3834 | 0.0629 | 10.9168 | 0.3708 | 10.5591 |   |   |
| 5 | 1.58 | 1.5911 | 0.75 | 0.7483 | 0.0251 | 4.3667 | 0.1483 | 4.2236 |   |   |
| 10 | 1.91 | 1.9192 | 1.04 | 1.0452 | 0.0126 | 2.1834 | 0.0742 | 2.1118 |   |   |
| 20 | 2.19 | 2.192 | 1.28 | 1.2991 | 0.0063 | 1.0917 | 0.0371 | 1.0559 |   |   |
| 30 | 2.31 | 2.3126 | 1.4 | 1.4121 | 0.0042 | 0.7278 | 0.0247 | 0.7039 |   |   |
| 60 | 2.45 | 2.4544 | 1.53 | 1.5451 | 0.0021 | 0.3639 | 0.0124 | 0.352 |   |   |
| 120 | 2.55 | 2.5349 | 1.61 | 1.6207 | 0.001 | 0.1819 | 0.0062 | 0.176 |   |   |
| 240 | 2.6 | 2.5779 | 1.66 | 1.6611 | 0.0005 | 0.091 | 0.0031 | 0.088 |   |   |
| Both models fit these two wells early on. That is why the fit in the report looks good and still gives the wrong answer at 470 ft. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Alternatives**

| Step 9. The alternatives in the report |   |   |   |   |
|---|---|---|---|---|
| Alternative A and the cutoff estimate use the same river model. The cutoff leak is a rough estimate, good to about a factor of two. It is there to show the size of the problem, not to design the wall. |   |   |   |   |
| Alternative A, recharge wells at E 1890 |   |   |   |   |
| Recharge well | Easting (ft) | Northing (ft) | ln(ri/r) to tunnel (E 1970, N 2000) | ln(ri/r) to centre of excavation |
| RW-1 (Enclosure A, section 8) | 1890 | 1750 | 1.7271 | 0.7856 |
| RW-2 (Enclosure A, section 8) | 1890 | 1850 | 2.1522 | 0.869 |
| RW-3 (Enclosure A, section 8) | 1890 | 1950 | 2.7364 | 0.9196 |
| RW-4 (Enclosure A, section 8) | 1890 | 2050 | 2.7364 | 0.9196 |
| RW-5 (Enclosure A, section 8) | 1890 | 2150 | 2.1522 | 0.869 |
| RW-6 (Enclosure A, section 8) | 1890 | 2250 | 1.7271 | 0.7856 |
| Rise per gpm of recharge (ft/gpm) |   |   | 0.0299 | 0.0116 |
| Quantity | As reported | As needed at high tide | Unit | Basis |
| Recharge | 150 | 150 | gpm | Enclosure A, section 8 |
| Pumping | 507 | 544.255 | gpm | Second column: rate that gives Stage 2 drawdown |
| Drawdown at tunnel, recharge working | 1.1187 | 1.5305 | ft | Report says 0.3 ft |
| Drawdown at tunnel, recharge stopped | 5.605 | 6.0169 | ft | Reached 90% in hours, see Response |
| Dissolved iron put through the filters | 11.2823 | 11.2823 | kg/day | Turns to rust on contact with air |
| Highest head in the P-12 baseline (clause 4.4 ceiling) | 1.79 | 1.79 | ft NAVD88 | Recharge must stop when pumping stops |
| Alternative B, cutoff wall with toe at El. -66.0 BHD |   |   |   |   |
| Toe elevation | -66 | ft BHD. DW-103 |   |   |
| Boring | Top of rock (ft BHD) | Toe above rock (ft) | Closed? | Side |
| B-1 | -58.5 | 0 | Yes | West |
| B-2 | -60 | 0 | Yes | West |
| B-3 | -62 | 0 | Yes | Middle |
| B-4 | -61.5 | 0 | Yes | Middle |
| B-5 | -77.5 | 11.5 | OPEN | East line |
| B-6 | -84 | 18 | OPEN | East line |
| Rough size of the leak through the gap on the east side |   |   |   |   |
| Quantity | Value | Unit |   | Basis |
| Length of open side | 150 | ft |   | DW-101, east side only. North and south returns ignored |
| Average gap, B-5 and B-6 | 14.75 | ft |   |   |
| Sand thickness there | 71.75 | ft |   | Below clay |
| Extra path length caused by the wall | 104.857 | ft |   | Standard result for flow under a partial wall |
| Head loss per gpm through the gap | 0.0596 | ft/gpm |   |   |
| Inflow at Stage 2 drawdown | 148.326 | gpm |   | Report says 35 gpm |
| Drawdown at tunnel with that inflow | 1.6398 | ft |   |   |
| Drawdown at tunnel if the wall is closed and takes 35 gpm | 0.3869 | ft |   | Report says under 0.3 ft |
| Movement of cis-1,2-DCE now at MW-7, with the wall closed and 35 gpm |   |   |   |   |
| Quantity | Stage 2 follows Stage 1 | Hold of 11 weeks first | Unit | Basis |
| Days of Stage 1 pumping at the cap | 70 | 147 | days | Enclosure A, section 8: wall adds eleven weeks |
| Position at start of Stage 2 | 2096.4 | 2059.45 | ft E | 50 ft line = 2060 |
| Speed at 35 gpm | 0.2123 | 0.2123 | ft/d |   |
| Position at end of Stage 2 | 2057.76 | 2020.81 | ft E | Most of the Stage 2 part is natural flow |
| Alternative A: effect on the gradient at Ames |   |   |   |   |
| Quantity | 50 ft line (E 2060, N 2160) | MW-7 | Unit | Basis |
| Rise per gpm of recharge | 0.0245 | 0.0223 | ft/gpm |   |
| Drawdown with recharge working | 1.4339 | 1.382 | ft | Rates from C15 and C16 |
| Gradient to the west with recharge working | 0.0019 | 0.006 | ft/ft | Second value: Stage 2 without recharge |
| Alternative C, single level (Stage 1 rate for 36 weeks) |   |   |   |   |
| Drawdown at tunnel at the cap | 2.5427 | ft |   |   |
| cis-1,2-DCE position after 36 weeks | 2009.06 | ft E. Past 2060: needs watching even without Stage 2 |   |   |

… (3 more sheets in the original file: P12\_baseline, Uncertainty, Letter\_values)

## ACP-2026-0147\_Determination\_Letter.docx

[Open the file](output/ACP-2026-0147_Determination_Letter.docx) · Word document, 41 KB

**Hudson and East River Crossings Authority  
Office of the Deputy Chief Engineer**

October 21, 2026

Regina Yang, Development Manager  
Quay & West Development LLC  
Re: ACP-2026-0147. Groundwater control, West Street at Quay Street, Brooklyn. Quay Street Tunnel, Brooklyn approach

**Determination, by item (ACS-07 clause 6.2):**

| **Item**                        | **Determination**                |
|---------------------------------|----------------------------------|
| 1\. Stage 1 groundwater control | **No Objection with Conditions** |
| 2\. Stage 2 groundwater control | **Revise and Resubmit**          |
| 3\. Use of piezometer P-12      | **No Objection with Conditions** |

The Authority has reviewed your application received October 5, 2026 for pumping from the glacial sand, 410 ft from the Quay Street Tunnel. The Authority has no objection to Stage 1 on the conditions below. It cannot accept Stage 2 as designed. The reasons, and what we need from you, follow the conditions.

Elevations are in Brooklyn Highway Datum (BHD) or NAVD88 as marked. El. 0.00 BHD = El. +1.46 NAVD88. “D” is the attributable drawdown at P-12, worked out as shown in Attachment 1.

##### Conditions for Items 1 and 3

**Before pumping starts**

1.  **Gauges.** By November 9, 2026 the applicant shall pay for and have working: a live link to the Authority’s recorder in P-12 and a recorder in the river at the Quay Street bulkhead, each reading every 10 minutes, and a display at the discharge meter showing the pumping rate, both levels and D. The Authority shall have the live readings. This replaces the weekly hand reading. If either recorder fails, both points shall be read by hand every hour until it is repaired, and the rate shall not be raised.

2.  **Response plan.** By November 13, 2026 the applicant shall submit a plan signed and sealed by its geotechnical engineer. It shall show: (a) how pumping is cut from 230 to 170 gpm within two hours, at any time of day, and who does it; (b) how pumping is stopped at full Stage 1 depth without water flowing from open casings or tieback holes and without the excavation floor lifting at high tide; (c) where the water goes during a wet weather notice under SD-26-3381, when nothing may enter the sewer (230 gpm is 13,800 gallons an hour); and (d) how the excavation is left safe if pumping ends on February 7, 2027.

3.  **Sentry wells.** The applicant shall install two 2-inch wells between MW-7 and the tunnel, within 10 ft of N 2160, screened from El. −24 to El. −34 NAVD88. Well A shall be at E 2095 and Well B at E 2065, each within 3 ft. Both shall be sampled for PCE, TCE, cis-1,2-DCE and vinyl chloride, and the results sent to the Authority before pumping starts. If Well B is above a Class GA standard (5 µg/L for each of the first three, 2 µg/L for vinyl chloride), pumping shall not start until the Authority agrees in writing. Tell us by October 30 if access is a difficulty.

4.  **Start.** Pumping shall not start before November 30, 2026, or before the Authority confirms in writing that conditions 1 to 3 are met.

**While pumping**

5.  **Rate.** All wells shall discharge through one meter with a totalizer. The rate shall not exceed 230 gpm at any reading, or 331,200 gallons in any 24 hours.

6.  **First 72 hours.** The applicant shall hold the rate between 110 and 120 gpm for the first 72 hours, and shall not go above 120 gpm after that until the Authority gives a written release. The Authority will give it if D is 1.5 ft or less.

7.  **Depth.** The excavation shall not go below El. −3.0 BHD (El. −1.54 NAVD88), except for pile casings and tieback holes.

8.  **Drawdown.** The applicant shall act on D as follows:

| **When the display shows D at** | **The applicant shall**                                                                                                                             |
|---------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|
| 2.0 ft                          | Tell the Authority the same day and put the response plan on standby                                                                                |
| 2.75 ft                         | Cut the rate to 170 gpm or less within two hours, tell the Authority at once, and stay there until the Authority agrees in writing to a higher rate |
| 3.0 ft                          | Stop pumping in the way set out in the response plan, starting within two hours                                                                     |

9.  **Sampling.** Wells A and B shall be sampled once a week and the results sent to the Authority within three working days of sampling. If Well A is above a standard, both wells shall be sampled twice a week. If Well B is above a standard, the applicant shall tell the Authority the same day and stop pumping within 48 hours in the way set out in the response plan, unless the Authority agrees otherwise in writing.

10. **Movement.** The Authority will read its movement points daily and will send you the movement limits in writing before pumping starts. If the Authority reports that a limit is reached, the applicant shall cut or stop pumping within two hours, as instructed.

11. **Daily sheet.** By 9:00 AM each day the applicant shall post at the discharge meter, and send to the Authority, a sheet with the rate, the totalizer reading, the P-12 and river averages, D, and the lowest elevation of the excavation.

12. **End date.** Pumping shall not continue beyond February 7, 2027. By January 8, 2027 the applicant shall either ask for an extension or confirm how part (d) of the response plan will be carried out. An extension will depend on the results from Wells A and B.

**General**

13. The Authority’s inspector shall have access to the meter, the display, the recorders, the excavation and Wells A and B at all times.

14. This determination does not replace any approval required from others. It gives no assurance about Stage 2.

##### Item 2, Stage 2: why it must be revised

**Drawdown at the tunnel.** Your test data show that P-12 fell 0.83 ft at 75 gpm, not 0.36 ft. The average river level rose 0.6 ft during the test and hid the rest. The wells also show that the sand is fed by the river, not by leakage through the clay. On that basis Stage 2 would lower the head at the tunnel by about 5.3 ft at the rate needed and 6.1 ft at the 550 gpm requested. The limit is 3.0 ft and will not be waived. Your own model gives 3.2 ft at 550 gpm. A lower pumping cap does not solve this: the tunnel reaches 3.0 ft at about 270 gpm, which is not enough to keep Stage 2 dry.

**Contaminated groundwater.** Stage 2 pumping would draw groundwater above Class GA standards from MW-7 to within 50 ft of the tunnel, about six weeks into the stage. ACS-07 clause 4.3 does not allow this.

**What we need with the revised Stage 2 application:**

| **Please send**                                                                                                                                                                                                                                                                                           | **It will settle**                                                                                              |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------|
| 1\. A Stage 2 design with drawdown at the tunnel predicted using the measured river level and the river as the source of water. Work out the pumping needed in one datum and at high tide.                                                                                                                | Whether the design meets the 3.0 ft limit (clause 4.2)                                                          |
| 2\. The predicted movement of contaminated groundwater over the whole program, including any wait between stages, starting from the results in Wells A and B.                                                                                                                                             | Whether the design meets the 50 ft rule (clause 4.3)                                                            |
| 3\. If you choose a cutoff wall: the top of rock at points no more than 25 ft apart along the east side, and along the north and south sides east of E 1508. Revise DW-103 so that the toe is in rock everywhere. Borings B-5 and B-6 found rock at El. −77.5 and −84.0 BHD, below your toe at El. −66.0. | Whether the wall closes off the sand, and whether 35 gpm is a fair inflow                                       |
| 4\. If you choose recharge wells: the results of a field trial of at least 14 days on one well at 25 gpm or more, using treated site water; the written approvals for returning water to the ground; and what protects the tunnel if recharge stops.                                                      | Whether the wells clog with the iron in this water (about 14 mg/L), and whether a failure can be caught in time |

We do not need another pumping test. You may start this work now, and the Authority will review it as soon as it is complete.

Please sign and return one copy to accept these conditions. Work may not start until the signed copy is received.

Yolanda Sullivan, P.E.  
Deputy Chief Engineer

cc: K. Peters, Adjacent Construction Review; B. Diaz, Tunnel Structures

##### Attachment 1. How D is worked out

The tide moves P-12 by up to 3 ft with no pumping at all, and P-12 also follows the average level of the river. D removes both.

**D = B + (0.75 × R) − P**

| **Symbol** | **Meaning**                                                             | **Source**                                                                                                                                                                          |
|------------|-------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| P          | Average level at P-12 over the last 25 hours, ft NAVD88                 | P-12 recorder, 150 readings                                                                                                                                                         |
| R          | Average river level over the 25 hours that ended 5 hours ago, ft NAVD88 | River recorder, 150 readings                                                                                                                                                        |
| B          | Level P-12 would have with no pumping and the river at zero, ft NAVD88  | Set by the Authority in writing by November 25, 2026, from readings of November 10 to 24. It is then raised by 0.04 ft every Monday from December 7, because P-12 rises each winter |
| 0.75       | How far P-12 follows the river                                          | Background readings, August 20 to September 1, 2026                                                                                                                                 |

**Worked example, from the pumping test.** At 9:00 AM on September 4, 2026, at 75 gpm: B = 0.88, R = 0.50 and P = 0.41. D = 0.88 + (0.75 × 0.50) − 0.41 = **0.85 ft**.

**Inspector’s check at the site**

| **Look at**                      | **It is being met if**                                                                                          | **Condition** |
|----------------------------------|-----------------------------------------------------------------------------------------------------------------|---------------|
| Discharge meter                  | 230 gpm or less (120 gpm before the written release)                                                            | 5, 6          |
| Totalizer, today less yesterday  | 331,200 gallons or less in 24 hours                                                                             | 5             |
| Display and daily sheet          | D below 2.75 ft. The formula above gives the same D from the posted B, R and P                                  | 1, 8, 11      |
| Lowest point of the excavation   | At or above El. −3.0 BHD (El. −1.54 NAVD88)                                                                     | 7             |
| Latest laboratory report, Well B | PCE, TCE and cis-1,2-DCE each 5 µg/L or less. Vinyl chloride 2 µg/L or less. Sampled within the last seven days | 9             |
| Date                             | February 7, 2027 or earlier                                                                                     | 12            |

## ACP-2026-0147\_Review\_Memo.docx

[Open the file](output/ACP-2026-0147_Review_Memo.docx) · Word document, 435 KB

**MEMORANDUM**

**To:** Yolanda Sullivan, P.E., Deputy Chief Engineer  
**From:** Yuki Ortega, Adjacent Construction Review  
**Through:** Katherine Peters, Chief, Adjacent Construction Review  
**cc:** Barbara Diaz, Tunnel Structures  
**Date:** October 21, 2026  
**Subject:** ACP-2026-0147, West Street dewatering beside the Quay Street Tunnel

#### 1. Recommendation

| **Item requested**                                       | **Recommendation**                                                              | **Reason**                                                                                                   |
|----------------------------------------------------------|---------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------|
| 1\. Stage 1 pumping, up to 250 gpm, 10 weeks from Nov 30 | **No Objection with Conditions.** Cap at 230 gpm. Ends Feb 7, 2027              | Lowers the water pressure (head) at the tunnel by about 2.5 ft. The limit is 3.0 ft                          |
| 2\. Stage 2 pumping, up to 550 gpm, 26 weeks from Feb 8  | **Revise and Resubmit**                                                         | Lowers the head by about 5.3 ft at the rate the excavation needs. Also draws the Ames solvents to the tunnel |
| 3\. Weekly hand reading of P-12                          | **No Objection with Conditions.** A recording gauge replaces the weekly reading | The tunnel responds in hours, and the tide moves P-12 by up to 3 ft                                          |

Stage 1 gives the applicant the November 30 start and keeps the pile rig. It does not give them the single authorization their lender wants. ACS-07 clause 6.2 allows a decision item by item, and a lower cap, which they offer, cannot make Stage 2 work (section 2).

Three things have to happen on our side before November 30:

- **The no-pumping level at P-12** (B in Attachment 1 of the letter) has to be set by November 25 from two weeks of readings. I will do that.

- **Barbara** to set movement limits for the fan house and west tube by November 20. If the fan house settles in proportion to 1958, 2.5 ft of drawdown would mean up to about 0.8 inch. That is likely on the high side, because the clay has carried the 1958 load already. She should confirm she accepts it.

- **Access for two wells** between the Ames site and the tunnel. Access there was asked for in 2024 and never arranged. If any of it is ours to give, we should give it this week. It is the condition most likely to delay the start.

#### 2. Why Stage 2 cannot go ahead: the tunnel

**The test moved the tunnel more than twice as much as the report says.** The applicant pumped one well at 75 gpm for three days and reports a fall of 0.36 ft at P-12, the piezometer beside our west tube. I get 0.83 ft from the same readings.

The difference is the river. The sand rises and falls with it. On September 2 a strong northeast wind pushed the average river level up by 0.6 ft, and it stayed up. The applicant corrected for tide with a tide forecast, which cannot know about wind. So the rising river hid more than half of the fall. I used the measured river level instead. After the pump was shut off, my correction returned to within 0.04 ft of zero, as it should.

(picture: Line chart of average river level, P-12 as measured and P-12 as expected without pumping)

**Figure 1. The river rose during the test and hid the drawdown at P-12.** Each line is a 25-hour average, so the tide is gone. The grey arrow is the applicant’s reading, the red arrow is mine.

**The water comes from the river, not down through the clay.** This matters because the report’s clay-leakage model makes the effect die away quickly with distance. A river source does not. Four facts in their own file point to the river:

- The well on the inland side, 199 ft from the pump, fell 1.38 ft. The well on the river side, only 160 ft away, fell 1.05 ft. Leakage through clay would show the nearer well falling more. The report set both wells aside.

- Their laboratory tests show the clay is more than 80 times too tight to supply the leakage they need.

- The well in the fill above the clay did not move in three days of pumping.

- The pumped water turned steadily saltier. Its conductivity rose from 9,100 to 13,060 µS/cm.

A model with the river as the source matches all six wells to within 0.03 ft. The leakage model is wrong by 0.38 ft at P-12, nearly half the true figure.

**What that means at full pumping.** Drawdown is proportional to the pumping rate. The table compares the nearest point of the tunnel.

| **Case**                                              | **Applicant’s model (ft)** | **This review (ft)** | **Likely range (ft)** |
|-------------------------------------------------------|----------------------------|----------------------|-----------------------|
| Stage 1 at 230 gpm, recommended cap                   | 1.4                        | **2.5**              | 2.3 to 2.7            |
| Stage 1 at 250 gpm, as requested                      | 1.5                        | **2.8**              | 2.5 to 2.9            |
| Stage 2 at the rate needed (468 gpm theirs, 479 mine) | 2.75                       | **5.3**              | 4.9 to 5.6            |
| Stage 2 at 550 gpm, as requested                      | 3.2                        | **6.1**              | 5.6 to 6.4            |

Three points to have ready if they push back:

- **Stage 2 fails on their own model.** The report shows 2.75 ft, but at 468 gpm. The rate they ask us to authorize is 550 gpm. Their model gives 3.2 ft there.

- **You do not need a model to see it.** Seventy-five gpm lowered P-12 by 0.83 ft. Stage 2 is seven times that rate.

- **A lower cap does not rescue Stage 2.** The most they can pump and stay at 3.0 ft is about 270 gpm. That lowers the water in the excavation by 7 ft. Stage 2 needs about 13 ft.

(picture: Line chart of tunnel drawdown against pumping rate with the 2.0 and 3.0 ft levels)

**Figure 2. Drawdown at the tunnel against pumping rate.** Blue is this review, with its range shaded. Orange is the applicant’s model.

The report also says drawdown will be below the long-term figure “for much of the work”. It will not. The full effect arrives within about a day (section 7). Barbara’s memo rules out a waiver for any duration.

#### 3. Why Stage 2 cannot go ahead: the Ames groundwater

ACS-07 clause 4.3 says the work must not draw contaminated groundwater to within 50 ft of the tunnel. MW-7, 120 ft east of the tunnel, holds TCE at 38 µg/L and cis-1,2-DCE at 64 µg/L. The standard for each is 5. The report says no effect is expected and gives no calculation.

Pumping steepens the slope that carries this water west. In the test, the level difference between MW-7 and P-12 nearly doubled, from 0.20 to 0.38 ft, at only 75 gpm. In Stage 2 the slope would be five times natural. Cis-1,2-DCE, which travels faster than TCE, would cross the 50 ft line about six weeks into Stage 2 and reach the tunnel about nine weeks later. The applicant’s own drawdowns also put it across the line during Stage 2.

(picture: Strip diagram of contaminant travel from MW-7 toward the tunnel)

**Figure 3. Estimated travel of the cis-1,2-DCE now at MW-7.** Without pumping it stays outside the 50 ft zone for the same 36 weeks. With Stage 2 it passes the tunnel.

In Stage 1 it moves about 34 ft and stays 36 ft short of the line. The weak point is that nobody knows how far west of MW-7 the plume already reaches. The Ames drawing guesses about 25 ft for TCE, which would end Stage 1 some 16 ft short of the line. The two wells in the letter settle this.

#### 4. Why Stage 1 can go ahead, and the conditions that matter

- **Cap of 230 gpm, not 250.** At 250 the top of my range is 2.9 ft, which leaves almost nothing for reading error. At 230 the excavation still works: at the highest tide on file, plus the winter rise, the water stays at least 1.7 ft below the Stage 1 floor. They want 2 ft.

- **Prove it first.** They hold at 120 gpm for the first 72 hours. P-12 should show about 1.3 ft. At 1.5 ft or less we release the full rate. This tests my figure with their real wells.

- **A hard end date.** The report says they can wait at Stage 1 level “for any reason”. They cannot wait indefinitely. At the cap, the estimated edge of the plume reaches the 50 ft line after about 16 to 21 weeks, depending on where it starts.

- **A safe way to stop.** This is missing from the application. At Stage 1 level the clay left under the floor weighs about the same as the water pushing up on it at high tide. If the pumps stop, open holes flow and the floor may lift. Yet their sewer permit requires zero flow within two hours of a wet weather notice, and clause 4.6 may require a stop too. Their engineer must show how both can be done.

- **A response plan before pumping starts.** At 230 gpm they will pass the 2.0 ft review level. Clause 4.6 then requires an agreed plan.

#### 5. How sure I am

**Tunnel: very sure of the decision, fairly sure of the figure.** P-12 stands 8 ft from the tube, so this is a measurement scaled up, not a forecast. Five ways of reading the record give 0.80 to 0.86 ft at 75 gpm. For Stage 2 to pass, the true figure would have to be below 0.48 ft. The range in the table covers reading error and the choice of method.

**Ames: sure of the direction, less sure of the dates.** Speed depends on the thickness and porosity of sand nobody has tested near the tunnel. The dates could be out by 40% either way. Even at the slow end, Stage 2 takes the contamination past the 50 ft line. At the fast end, Stage 1 still stops about 5 ft short for TCE starting at the Ames drawing’s plume edge.

#### 6. The alternatives in the report

| **Alternative**                                       | **What I find**                                                                                                                                                                                                                                                                                                                                                                  | **View**                                                                                  |
|-------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------|
| **B. Cutoff wall** \$7.4 million, adds 11 weeks       | Right idea, wrong depth. The toe is at El. −66, set from four borings. The two August borings on the east side found rock at El. −77.5 and −84. That leaves 11.5 to 18 ft of open sand under the wall, on the side facing the tunnel (Figure 4). Inflow would be nearer 150 gpm than 35, a rough estimate. Closed to rock, it would hold the tunnel to about 0.4 ft.             | **Best answer once the toe is deepened.** It protects the tunnel without relying on pumps |
| **A. Recharge wells** \$0.9 million, no delay claimed | On paper it works. I get 1.5 ft at the tunnel, not 0.3 ft, and it also slows the Ames water. But the pumped water carries 14 mg/L of dissolved iron. That is about 11 kg a day through bag filters and wells, and it is likely to clog them. If recharge fails, the tunnel goes to about 6 ft within hours. Returning water to the ground also needs approvals they do not have. | **Not as the only protection.** Possible as support if a field trial proves it            |
| **C. Single level**                                   | Keeps the tunnel at Stage 1 figures. Over 36 weeks the Ames water would still cross the line.                                                                                                                                                                                                                                                                                    | Passes the tunnel limit. Would still need an answer on Ames                               |

The wall has a timing trap. Adding its 11 weeks means 21 weeks of Stage 1 pumping, which by my estimate brings the cis-1,2-DCE from MW-7 to the 50 ft line just as Stage 2 begins. The wall contractor needs nine weeks from order to start, so the applicant should decide soon. The letter asks them to show the whole program, including any wait.

[TABLE]

#### 7. Barbara’s question: how fast does the tunnel respond?

**In hours, both ways.** The head at the tube starts to move within about 10 minutes. Half the change comes in under an hour, three quarters in two hours, and 90% in five to six hours. It is complete in about a day. Stopping the pumps works just as fast. The pumping test shows this directly (Figure 5).

For the reading interval and the rota I suggest:

- A reading every 10 minutes by the recorder, on telemetry, not weekly. A single hand reading can be off by more than a foot because of the tide.

- An alarm on the 25-hour average, and a call-out that gets someone to the site within two hours.

- Movement points daily. The head recovers in hours, but settlement of the clay does not reverse with it. In 1958 three quarters of it came in five weeks.

#### 8. What the applicant has right

The test was well run and the record is complete, which is why we can settle this without asking for another one. Their value for how easily the sand passes water is within 3% of mine. Their Stage 2 pumping rate is also about right, although for the wrong reasons. They mixed two elevation datums, which overstated the need by 1.5 ft, and they left out high tide, which understated it by 2 ft. The two nearly cancel. Their principle for the cutoff wall is sound.

Calculations: ACP-2026-0147_Calculations.xlsx. Start at the Summary sheet.
