# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RI-03\_Rainfall\_Index\_Procedure\_Rev4.pdf

[Open the file](inputs/RI-03_Rainfall_Index_Procedure_Rev4.pdf) · PDF, 84 KB

```
--- page 1 of 3 ---
Fowl River Index Underwriters, LLC   |   RI-03 Rev. 4
Page 1
Rainfall Index Analysis
Procedure RI-03, Rev. 4. Effective January 1, 2026. Method owner: Elizabeth Kennedy.
This procedure produces the final Rainfall Index for each two-month interval and each program cell.
The index settles policies, so every interval is run the same way and every change to a gauge reading
is written down.
1. Definitions
1.1
Day. The 24 hours ending 12Z (7 AM CDT) on the date shown. Gauge and QPE dates both
follow this rule. An interval is every date from the first of its first month to the last of its second
month.
1.2
Analysis grid. 0.05 degree boxes, 30.0 to 32.0 N and 89.0 to 87.0 W, 40 by 40. Coordinates in
the files are box centers.
1.3
Program cell. 0.25 degree square holding 25 grid boxes. The cell file gives the center.
1.4
Normal. The 1991-2020 two-month rainfall for the cell, in inches, from the cell file.
1.5
Index. 100 times the cell analysis total divided by the cell normal, to one decimal. A coverage
level (70, 75, 80, 85, 90) is triggered when the index is below it.
2. Inputs
File
Content
gauges_YYYY_II.xlsx
Daily readings, station list, flags and collection remarks. Units are in the station
list.
qpe_daily_YYYY_II.nc
Daily radar-only QPE in mm on the analysis grid. No gauges are used in it.
program_cells_normals.csv
Cells, policies in force, normals for all eleven intervals.
II is the interval code: JJ for June-July, AS for August-September, and so on. Work in inches. Round
only for display.
3. Gauge review
3.1
Trace counts as 0.00. Missing is missing, never zero.
3.2
Split a flagged accumulation over the days it covers in proportion to the raw QPE in the station's
grid box. If that QPE is zero on all of those days, split it evenly.
3.3
Compare every station with its QPE and its neighbors. Look at each station-day that differs from
raw QPE by more than 1.0 in. and each station whose interval total differs from raw QPE by more
than 35 percent. Read the remarks.
3.4
A difference alone is not a reason to reject a reading. Summer storms are small and radar runs
low or high for days at a time. Change or drop a reading only when there is evidence that it is
wrong.
3.5
Faults we see most: blocked funnels, zeros entered for days nobody read the gauge, decimal
slips, and readings entered against the wrong date.
3.6
Where the right value is clear, correct it. Where it is not, withhold the affected station-days and
keep the rest of the station.

--- page 2 of 3 ---
Fowl River Index Underwriters, LLC   |   RI-03 Rev. 4
Page 2
3.7
Log every correction, withheld period and accumulation with dates, the reported value, the value
used and the reason.
4. Daily analysis
Optimal interpolation, one day at a time. The background is bias-adjusted QPE and the observations
are the accepted gauge readings.
4.1
Bias factor. One per calendar month: the sum of accepted gauge readings over the sum of raw
QPE in the station boxes for the same station-days. Multiply the month's QPE by it to get the
background xb.
4.2
Analysis. All gauges accepted that day are used at once, with no search radius.
xa = xb + BHᵀ (HBHᵀ + R)−1 (y − Hxb)
H takes the background at the grid box that contains the station.
4.3
Background error. Standard deviation and covariance between points i and j a distance r apart:
σb = max(0.40 xb, 0.02 in)
Bij = σb,i σb,j (1 + r/L) exp(−r/L), L = 20 km
Use great-circle distance with an earth radius of 6371 km. Grid points are at box centers and
stations are at their listed coordinates.
4.4
Observation error. R is diagonal. Its standard deviation depends on the gauge type and the
background at the station:
Type
Standard deviation
M, manual
max(0.10 xb, 0.01 in)
A, automated tipping bucket
max(0.20 xb, 0.02 in)
4.5
Set daily analysis values below 0.01 in. to zero.
5. Cell totals
5.1
Average the 25 boxes in the cell for each day, with equal weight, and add the days. Divide by the
normal.
5.2
"Gauges in cell" is the number of stations inside the cell with at least 30 accepted days.
6. Verification
6.1
Leave each station out in turn and analyze its location from the others, day by day. Use the
background in its own box and its listed coordinates. Keep the bias factors from the full network.
Apply 4.5.
6.2
Add up the station's accepted days for the gauge, the adjusted QPE and the left-out analysis.
Report every station with at least 30 accepted days, then mean error, mean absolute error,
RMSE and correlation for QPE and for the analysis.
7. Records
7.1
RI_YYYY_II_final.xlsx with four sheets: Index, Gauge QC, Verification, Run. Same layout every
interval, because the carrier loads it.

--- page 3 of 3 ---
Fowl River Index Underwriters, LLC   |   RI-03 Rev. 4
Page 3
7.2
RI_YYYY_II_daily.nc with the daily analysis on the full grid: variable precip (time, lat, lon) in
inches, with the same time, lat and lon as the QPE file. NetCDF-3 or NetCDF-4. Global attributes
give the interval, the procedure revision and the bias factors.
Revision history
Rev.
Date
Change
2
2022-03-01
Radar-only QPE replaces the gauge-only background.
3
2024-01-01
Error standard deviations scale with the background. Separate values for manual and
automated gauges.
4
2026-01-01
Monthly bias factors replace one factor per interval. Daily grids added to the records.
```

## RI\_2026\_JJ\_final.xlsx

[Open the file](inputs/RI_2026_JJ_final.xlsx) · Excel workbook, 17 KB

**Sheet: Index**

| Rainfall Index, Jun-Jul 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Status: FINAL     Run 2026-08-11     Procedure RI-03 Rev. 4     Analyst JE |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Index = 100 x analysis / normal. Y = index below that coverage level. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cell | Center lat | Center lon | County | Policies | Normal (in) | Analysis (in) | Index (%) | &lt;70 | &lt;75 | &lt;80 | &lt;85 | &lt;90 | Gauges in cell |
| FR-01 | 30.375 | -88.375 | Mobile | 9 | 13.94 | 10.1367 | 72.7 |   | Y | Y | Y | Y | 1 |
| FR-02 | 30.375 | -88.125 | Mobile | 4 | 13.92 | 12.312 | 88.4 |   |   |   |   | Y | 2 |
| FR-03 | 30.375 | -87.625 | Baldwin | 22 | 13.91 | 14.4171 | 103.6 |   |   |   |   |   | 3 |
| FR-04 | 30.625 | -88.375 | Mobile | 14 | 13.41 | 10.3584 | 77.2 |   |   | Y | Y | Y | 1 |
| FR-05 | 30.625 | -88.125 | Mobile | 11 | 13.38 | 11.4126 | 85.3 |   |   |   |   | Y | 3 |
| FR-06 | 30.625 | -87.875 | Baldwin | 27 | 13.19 | 14.8669 | 112.7 |   |   |   |   |   | 3 |
| FR-07 | 30.625 | -87.625 | Baldwin | 38 | 13.44 | 15.6662 | 116.6 |   |   |   |   |   | 1 |
| FR-08 | 30.875 | -88.375 | Mobile | 17 | 12.32 | 12.711 | 103.2 |   |   |   |   |   | 2 |
| FR-09 | 30.875 | -88.125 | Mobile | 6 | 12.48 | 10.2204 | 81.9 |   |   |   | Y | Y | 0 |
| FR-10 | 30.875 | -87.875 | Baldwin | 13 | 12.47 | 11.5967 | 93 |   |   |   |   |   | 2 |
| FR-11 | 30.875 | -87.625 | Baldwin | 19 | 12.57 | 8.1927 | 65.2 | Y | Y | Y | Y | Y | 1 |
| FR-12 | 31.125 | -88.375 | Mobile | 8 | 11.75 | 9.6998 | 82.6 |   |   |   | Y | Y | 0 |
| FR-13 | 31.125 | -88.125 | Mobile | 5 | 11.94 | 9.2975 | 77.9 |   |   | Y | Y | Y | 2 |
| FR-14 | 31.125 | -87.875 | Baldwin | 3 | 11.57 | 11.0518 | 95.5 |   |   |   |   |   | 0 |
| FR-15 | 31.125 | -87.625 | Baldwin | 7 | 11.73 | 9.5542 | 81.5 |   |   |   | Y | Y | 0 |
| FR-16 | 31.125 | -87.375 | Escambia | 21 | 11.83 | 10.2997 | 87.1 |   |   |   |   | Y | 1 |
| FR-17 | 31.375 | -88.375 | Washington | 6 | 11.07 | 9.2455 | 83.5 |   |   |   | Y | Y | 1 |
| FR-18 | 31.375 | -88.125 | Washington | 2 | 11.01 | 6.2322 | 56.6 | Y | Y | Y | Y | Y | 1 |
| FR-19 | 31.375 | -87.875 | Clarke | 4 | 11.18 | 9.4356 | 84.4 |   |   |   | Y | Y | 0 |
| FR-20 | 31.375 | -87.625 | Monroe | 9 | 11.17 | 13.6935 | 122.6 |   |   |   |   |   | 1 |
| FR-21 | 31.375 | -87.375 | Monroe | 11 | 11.09 | 12.1443 | 109.5 |   |   |   |   |   | 1 |
| FR-22 | 31.625 | -88.375 | Washington | 5 | 10.51 | 9.0848 | 86.4 |   |   |   |   | Y | 1 |
| FR-23 | 31.625 | -88.125 | Washington | 3 | 10.46 | 7.9078 | 75.6 |   |   | Y | Y | Y | 0 |
| FR-24 | 31.625 | -87.875 | Clarke | 7 | 10.33 | 9.2666 | 89.7 |   |   |   |   | Y | 2 |
| FR-25 | 31.625 | -87.625 | Clarke | 6 | 10.33 | 11.7514 | 113.8 |   |   |   |   |   | 0 |
| FR-26 | 31.625 | -87.375 | Monroe | 10 | 10.43 | 11.3052 | 108.4 |   |   |   |   |   | 1 |

**Sheet: Gauge QC**

| Station | Name | From | To | Reported | Action | Used in analysis | Reason |
|---|---|---|---|---|---|---|---|
| G06 | Foley | 2026-06-12 | 2026-06-24 | 0.00 every day | Withheld | none | Funnel blocked. No tips for 13 days while QPE and G05, G26 and G07 had rain on several of them. Ticket 6/25 confirms. |
| G34 | Waynesboro | 2026-06-21 | 2026-06-21 | 4.70 | Corrected | 0.47 | Decimal slip. QPE 0.42 and no support for 4.7 in. at G20 or G31. Observer card reads 0.47. |
| G12 | Semmes | 2026-07-03 | 2026-07-09 | M | Missing | none | Logger offline, battery. Left missing. |
| G03 | Fairhope | 2026-06-06 | 2026-06-08 | A 1.32 / 3 days | Apportioned | 1.29 / 0.00 / 0.03 | Flagged accumulation, split by QPE in the station box. |
| G03 | Fairhope | 2026-06-20 | 2026-06-22 | A 0.98 / 3 days | Apportioned | 0.00 / 0.98 / 0.00 | Flagged accumulation, split by QPE in the station box. |
| G03 | Fairhope | 2026-07-04 | 2026-07-06 | A 0.76 / 3 days | Apportioned | 0.76 / 0.00 / 0.00 | Flagged accumulation, split by QPE in the station box. |
| G16 | Chatom | 2026-06-13 | 2026-06-15 | A 0.42 / 3 days | Apportioned | 0.42 / 0.00 / 0.00 | Flagged accumulation, split by QPE in the station box. |
| G16 | Chatom | 2026-07-04 | 2026-07-06 | A 1.14 / 3 days | Apportioned | 0.21 / 0.00 / 0.93 | Flagged accumulation, split by QPE in the station box. |
| G16 | Chatom | 2026-07-18 | 2026-07-20 | A 0.66 / 3 days | Apportioned | 0.00 / 0.00 / 0.66 | Flagged accumulation, split by QPE in the station box. |
| G16 | Chatom | 2026-07-25 | 2026-07-27 | A 0.56 / 3 days | Apportioned | 0.56 / 0.00 / 0.00 | Flagged accumulation, split by QPE in the station box. |
| G30 | Lucedale | 2026-06-20 | 2026-06-22 | A 0.69 / 3 days | Apportioned | 0.00 / 0.06 / 0.63 | Flagged accumulation, split by QPE in the station box. |
| G30 | Lucedale | 2026-07-25 | 2026-07-27 | A 0.45 / 3 days | Apportioned | 0.00 / 0.08 / 0.37 | Flagged accumulation, split by QPE in the station box. |
| various |   |   |   | 3 flagged accumulations of 0.00 | Apportioned | 0.00 each day | Dry weekends. |
| various |   |   |   | 21 other station-days flagged M | Missing | none | Scattered single readings not taken. |

**Sheet: Verification**

| Station | Name | Type | Days accepted | Gauge (in) | Adjusted QPE (in) | Analysis, station left out (in) | QPE minus gauge | Analysis minus gauge |
|---|---|---|---|---|---|---|---|---|
| G01 | Mobile Regional AP | A | 61 | 9.69 | 10.62 | 11.9 | 0.93 | 2.21 |
| G02 | Mobile Downtown (Brookley) | A | 61 | 9.52 | 8.39 | 8.86 | -1.13 | -0.66 |
| G03 | Fairhope | M | 58 | 18.24 | 17.61 | 18.42 | -0.63 | 0.18 |
| G04 | Bay Minette | M | 61 | 13.67 | 12.84 | 15.26 | -0.83 | 1.59 |
| G05 | Robertsdale | A | 61 | 14.2 | 16.39 | 13.32 | 2.19 | -0.88 |
| G06 | Foley | A | 48 | 10.85 | 10.63 | 11.09 | -0.22 | 0.24 |
| G07 | Gulf Shores | M | 60 | 13.8 | 11.47 | 12.89 | -2.33 | -0.91 |
| G08 | Dauphin Island | A | 61 | 9.61 | 10.02 | 10.02 | 0.41 | 0.41 |
| G09 | Bayou La Batre | M | 61 | 14.23 | 13.25 | 14.74 | -0.98 | 0.51 |
| G10 | Grand Bay | A | 61 | 9.93 | 7.15 | 8.67 | -2.78 | -1.26 |
| G11 | Theodore | M | 61 | 16.99 | 17.14 | 16.77 | 0.15 | -0.22 |
| G12 | Semmes | A | 54 | 13.8 | 14.17 | 15.9 | 0.37 | 2.1 |
| G13 | Wilmer | M | 59 | 11.91 | 12.87 | 12.45 | 0.96 | 0.54 |
| G14 | Citronelle | M | 59 | 11.19 | 9.88 | 10.82 | -1.31 | -0.37 |
| G15 | Mount Vernon | A | 60 | 15.09 | 13.73 | 15.36 | -1.36 | 0.27 |
| G16 | Chatom | M | 61 | 6.7 | 6.77 | 7.31 | 0.07 | 0.61 |
| G17 | McIntosh | M | 60 | 6.98 | 7.82 | 6.86 | 0.84 | -0.12 |
| G18 | Jackson | M | 61 | 10.3 | 12.24 | 11.57 | 1.94 | 1.27 |
| G19 | Grove Hill | A | 59 | 10.79 | 11.57 | 10.73 | 0.78 | -0.06 |
| G20 | Millry | M | 61 | 5.88 | 5.6 | 5.55 | -0.28 | -0.33 |
| G21 | Atmore | A | 61 | 8.12 | 8.24 | 9.02 | 0.12 | 0.9 |
| G22 | Brewton | M | 61 | 12.11 | 12.29 | 12.96 | 0.18 | 0.85 |
| G23 | Frisco City | A | 60 | 10.25 | 11.84 | 11.4 | 1.59 | 1.15 |
| G24 | Monroeville | M | 60 | 16.96 | 16.13 | 16.5 | -0.83 | -0.46 |
| G25 | Uriah | M | 61 | 8.85 | 8.65 | 8.16 | -0.2 | -0.69 |
| G26 | Elberta | M | 61 | 19.6 | 20.74 | 20.33 | 1.14 | 0.73 |
| G27 | Loxley | A | 60 | 16.25 | 17.2 | 16.51 | 0.95 | 0.26 |
| G28 | Stockton | M | 61 | 13.13 | 9.19 | 11.43 | -3.94 | -1.7 |
| G29 | Silverhill | M | 61 | 20.12 | 20.38 | 18.81 | 0.26 | -1.31 |
| G30 | Lucedale | M | 60 | 13.08 | 13.86 | 13.9 | 0.78 | 0.82 |
| G31 | Leakesville | M | 58 | 12.76 | 13.31 | 13.84 | 0.55 | 1.08 |
| G32 | Pascagoula | M | 61 | 10.41 | 11.22 | 12.14 | 0.81 | 1.73 |
| G33 | Hurley | A | 61 | 6.76 | 8.23 | 8.21 | 1.47 | 1.45 |
| G34 | Waynesboro | M | 61 | 8.54 | 8.73 | 9 | 0.19 | 0.46 |
| G35 | Walnut Hill | A | 60 | 3.43 | 3.09 | 3.99 | -0.34 | 0.56 |
| G36 | Molino | M | 61 | 8.38 | 7.16 | 8.64 | -1.22 | 0.26 |
| G37 | Pensacola | A | 61 | 8.12 | 8.78 | 9 | 0.66 | 0.88 |
| G38 | Century | M | 60 | 6.72 | 7.77 | 8.11 | 1.05 | 1.39 |
|   | Mean error (in) |   |   |   |   |   | 0.0003 | 0.3547 |
|   | Mean absolute error (in) |   |   |   |   |   | 0.9676 | 0.8268 |
|   | RMSE (in) |   |   |   |   |   | 1.2583 | 0.9949 |
|   | Correlation with gauge |   |   |   |   |   | 0.9488 | 0.9708 |

**Sheet: Run**

| Item | Value |
|---|---|
| Interval | JUN\_JUL 2026, dates 2026-06-01 through 2026-07-31 (61 days) |
| Gauge file | gauges\_2026\_JJ.xlsx, 38 stations |
| QPE file | qpe\_daily\_2026\_JJ.nc |
| Normals | program\_cells\_normals.csv, JUN\_JUL |
| QPE bias factor, June | 1.047 |
| QPE bias factor, July | 1.093 |
| Station-days accepted | 2277 of 2318 |
| Daily grids | RI\_2026\_JJ\_daily.nc |
| Analyst | Jorge Espinoza |
| Reviewed | Elizabeth Kennedy, 2026-08-12 |

## gauges\_2026\_AS.xlsx

[Open the file](inputs/gauges_2026_AS.xlsx) · Excel workbook, 47 KB

**Sheet: Stations**

| station\_id | name | state | lat | lon | type | source | units | obs\_time |
|---|---|---|---|---|---|---|---|---|
| G01 | Mobile Regional AP | AL | 30.688 | -88.246 | A | ASOS | in | hourly, summed to 12Z |
| G02 | Mobile Downtown (Brookley) | AL | 30.626 | -88.068 | A | ASOS | in | hourly, summed to 12Z |
| G03 | Fairhope | AL | 30.546 | -87.881 | M | COOP | in | 0700 CDT |
| G04 | Bay Minette | AL | 30.884 | -87.785 | M | COOP | in | 0700 CDT |
| G05 | Robertsdale | AL | 30.557 | -87.707 | A | Farm logger | in | hourly, summed to 12Z |
| G06 | Foley | AL | 30.407 | -87.684 | A | Farm logger | in | hourly, summed to 12Z |
| G07 | Gulf Shores | AL | 30.262 | -87.703 | M | Volunteer | in | 0700 CDT |
| G08 | Dauphin Island | AL | 30.253 | -88.107 | A | Coastal station | mm | hourly, summed to 12Z |
| G09 | Bayou La Batre | AL | 30.404 | -88.246 | M | Volunteer | in | 0700 CDT |
| G10 | Grand Bay | AL | 30.476 | -88.342 | A | Farm logger | mm | hourly, summed to 12Z |
| G11 | Theodore | AL | 30.548 | -88.175 | M | Volunteer | in | 0700 CDT |
| G12 | Semmes | AL | 30.778 | -88.259 | A | Farm logger | in | hourly, summed to 12Z |
| G13 | Wilmer | AL | 30.824 | -88.361 | M | Volunteer | in | 0700 CDT |
| G14 | Citronelle | AL | 31.091 | -88.228 | M | COOP | in | 0700 CDT |
| G15 | Mount Vernon | AL | 31.085 | -88.013 | A | Farm logger | in | hourly, summed to 12Z |
| G16 | Chatom | AL | 31.465 | -88.254 | M | COOP | in | 0700 CDT |
| G17 | McIntosh | AL | 31.266 | -88.031 | M | Volunteer | in | 0700 CDT |
| G18 | Jackson | AL | 31.509 | -87.894 | M | COOP | in | 0700 CDT |
| G19 | Grove Hill | AL | 31.709 | -87.777 | A | Farm logger | in | hourly, summed to 12Z |
| G20 | Millry | AL | 31.634 | -88.313 | M | Volunteer | in | 0700 CDT |
| G21 | Atmore | AL | 31.024 | -87.494 | A | Farm logger | in | hourly, summed to 12Z |
| G22 | Brewton | AL | 31.105 | -87.072 | M | COOP | in | 0700 CDT |
| G23 | Frisco City | AL | 31.433 | -87.401 | A | Farm logger | in | hourly, summed to 12Z |
| G24 | Monroeville | AL | 31.528 | -87.325 | M | COOP | in | 0700 CDT |
| G25 | Uriah | AL | 31.304 | -87.503 | M | Volunteer | in | 0700 CDT |
| G26 | Elberta | AL | 30.414 | -87.598 | M | Volunteer | in | 0700 CDT |
| G27 | Loxley | AL | 30.618 | -87.753 | A | Farm logger | in | hourly, summed to 12Z |
| G28 | Stockton | AL | 30.993 | -87.857 | M | Volunteer | in | 0700 CDT |
| G29 | Silverhill | AL | 30.545 | -87.752 | M | Volunteer | in | 0700 CDT |
| G30 | Lucedale | MS | 30.925 | -88.59 | M | COOP | in | 0700 CDT |
| G31 | Leakesville | MS | 31.156 | -88.558 | M | Volunteer | in | 0700 CDT |
| G32 | Pascagoula | MS | 30.366 | -88.556 | M | COOP | in | 0700 CDT |
| G33 | Hurley | MS | 30.661 | -88.494 | A | Farm logger | mm | hourly, summed to 12Z |
| G34 | Waynesboro | MS | 31.675 | -88.646 | M | COOP | in | 0700 CDT |
| G35 | Walnut Hill | FL | 30.889 | -87.505 | A | Farm logger | in | hourly, summed to 12Z |
| G36 | Molino | FL | 30.722 | -87.314 | M | Volunteer | in | 0700 CDT |
| G37 | Pensacola | FL | 30.473 | -87.187 | A | ASOS | in | hourly, summed to 12Z |
| G38 | Century | FL | 30.973 | -87.264 | M | Volunteer | in | 0700 CDT |

**Sheet: Daily**

| station\_id | date | precip | flag | ndays |
|---|---|---|---|---|
| G01 | 2026-08-01 | 0 |   |   |
| G01 | 2026-08-02 | 0 |   |   |
| G01 | 2026-08-03 | 0 |   |   |
| G01 | 2026-08-04 | 0 |   |   |
| G01 | 2026-08-05 | 0 |   |   |
| G01 | 2026-08-06 | 1.44 |   |   |
| G01 | 2026-08-07 | 0 |   |   |
| G01 | 2026-08-08 | 0.25 |   |   |
| G01 | 2026-08-09 | 0 |   |   |
| G01 | 2026-08-10 | 0.33 |   |   |
| G01 | 2026-08-11 | 0 |   |   |
| G01 | 2026-08-12 | 0 |   |   |
| G01 | 2026-08-13 | 0.49 |   |   |
| G01 | 2026-08-14 | 0.54 |   |   |
| G01 | 2026-08-15 | 0 |   |   |
| G01 | 2026-08-16 | 0.62 |   |   |
| G01 | 2026-08-17 | 0.45 |   |   |
| G01 | 2026-08-18 | 0 |   |   |
| G01 | 2026-08-19 | 0 |   |   |
| G01 | 2026-08-20 | 0 |   |   |
| G01 | 2026-08-21 | 0 |   |   |
| G01 | 2026-08-22 | 0.19 |   |   |
| G01 | 2026-08-23 | 0 |   |   |
| G01 | 2026-08-24 | 0 |   |   |
| G01 | 2026-08-25 | 1.44 |   |   |
| G01 | 2026-08-26 | 0 |   |   |
| G01 | 2026-08-27 | 0 |   |   |
| G01 | 2026-08-28 | 0 |   |   |
| G01 | 2026-08-29 | 0 |   |   |
| G01 | 2026-08-30 | 0 |   |   |
| G01 | 2026-08-31 | 2 |   |   |
| G01 | 2026-09-01 | 0 |   |   |
| G01 | 2026-09-02 | 0 |   |   |
| G01 | 2026-09-03 | 0 |   |   |
| G01 | 2026-09-04 | 0 |   |   |
| G01 | 2026-09-05 | 0 |   |   |
| G01 | 2026-09-06 | 0 |   |   |
| G01 | 2026-09-07 | 0 |   |   |
| G01 | 2026-09-08 | 0 |   |   |
| G01 | 2026-09-09 | 0 |   |   |
| G01 | 2026-09-10 | 0.52 |   |   |
| G01 | 2026-09-11 | 0.85 |   |   |
| G01 | 2026-09-12 | 0 |   |   |
| G01 | 2026-09-13 | 0 |   |   |
| G01 | 2026-09-14 | 0 |   |   |
| G01 | 2026-09-15 | 0 |   |   |
| G01 | 2026-09-16 | 0 |   |   |
| G01 | 2026-09-17 | 0 |   |   |
| G01 | 2026-09-18 | 0 |   |   |
| G01 | 2026-09-19 | 0 |   |   |
| G01 | 2026-09-20 | 1.66 |   |   |
| G01 | 2026-09-21 | 0.43 |   |   |
| G01 | 2026-09-22 | 0 |   |   |
| G01 | 2026-09-23 | 0 |   |   |
| G01 | 2026-09-24 | 0 |   |   |
| G01 | 2026-09-25 | 0 |   |   |
| G01 | 2026-09-26 | 0 |   |   |
| G01 | 2026-09-27 | 0 |   |   |
| G01 | 2026-09-28 | 0 |   |   |

… (2,259 more rows in the original file)

**Sheet: Remarks**

| station\_id | entered | by | remark |
|---|---|---|---|
| G01 | 2026-08-03 | D. Ryan | ASOS daily built from the hourly file, 12Z to 12Z. No gaps. |
| G16 | 2026-08-03 | D. Ryan | Office observer. Closed weekends, Monday reading covers Saturday to Monday when flagged A. |
| G12 | 2026-08-06 | D. Ryan | Logger battery swapped during dry weather, clock checked. |
| G17 | 2026-08-18 | D. Ryan | Observer emailed: away 8/8 through 8/16, nobody read the gauge. Dumped it the evening of 8/16 without measuring. Daily readings again from 8/17. |
| G08 | 2026-08-24 | D. Ryan | Reports in mm, tip size 0.254 mm. |
| G03 | 2026-08-31 | D. Ryan | Weekend staffing varies. Some Mondays are three-day totals, flagged. |
| G29 | 2026-09-02 | D. Ryan | New volunteer reading from September on (previous observer moved). Same gauge, same spot. Sent the one-page instructions. |
| G21 | 2026-09-08 | D. Ryan | Field visit 9/8: funnel screen matted with pine needles and a wasp nest, standing water above it. Cleared, test pour good. Logger shows no tips since 8/18. |
| G24 | 2026-09-14 | D. Ryan | Observer confirms the 7 AM reading time, no change. |
| G37 | 2026-10-01 | D. Ryan | ASOS hourly file complete through 12Z 9/30. |

**Sheet: Flags**

| flag | meaning |
|---|---|
| (blank) | reading as reported |
| T | trace |
| M | missing, no reading |
| S | no reading this day; rain is included in the next A reading |
| A | multi-day accumulation; ndays = number of days covered, ending on this date |
| type A / M | automated tipping bucket / manual gauge (Stations tab) |

## program\_cells\_normals.csv

[Open the file](inputs/program_cells_normals.csv) · CSV table, 2 KB

| cell\_id | center\_lat | center\_lon | county | policies | JAN\_FEB | FEB\_MAR | MAR\_APR | APR\_MAY | MAY\_JUN | JUN\_JUL | JUL\_AUG | AUG\_SEP | SEP\_OCT | OCT\_NOV | NOV\_DEC |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FR-01 | 30.375 | -88.375 | Mobile | 9 | 10.32 | 10.44 | 11.08 | 10.52 | 11.70 | 13.94 | 14.61 | 12.73 | 9.33 | 8.16 | 10.03 |
| FR-02 | 30.375 | -88.125 | Mobile | 4 | 10.42 | 10.17 | 10.71 | 10.58 | 11.68 | 13.92 | 14.61 | 12.66 | 9.28 | 8.14 | 9.74 |
| FR-03 | 30.375 | -87.625 | Baldwin | 22 | 10.31 | 10.39 | 10.90 | 10.53 | 11.74 | 13.91 | 14.34 | 12.62 | 9.55 | 8.22 | 9.74 |
| FR-04 | 30.625 | -88.375 | Mobile | 14 | 10.36 | 10.42 | 11.26 | 10.56 | 11.22 | 13.41 | 13.74 | 12.15 | 9.27 | 8.13 | 9.81 |
| FR-05 | 30.625 | -88.125 | Mobile | 11 | 10.36 | 10.42 | 10.95 | 10.35 | 11.36 | 13.38 | 13.68 | 12.21 | 9.31 | 8.12 | 9.82 |
| FR-06 | 30.625 | -87.875 | Baldwin | 27 | 10.56 | 10.62 | 10.92 | 10.10 | 11.04 | 13.19 | 13.75 | 11.99 | 9.12 | 8.12 | 9.82 |
| FR-07 | 30.625 | -87.625 | Baldwin | 38 | 10.30 | 10.49 | 11.02 | 10.39 | 11.48 | 13.44 | 13.58 | 11.93 | 8.96 | 7.95 | 9.67 |
| FR-08 | 30.875 | -88.375 | Mobile | 17 | 10.56 | 10.74 | 10.90 | 9.84 | 10.61 | 12.32 | 12.63 | 11.24 | 8.67 | 7.95 | 9.79 |
| FR-09 | 30.875 | -88.125 | Mobile | 6 | 10.41 | 10.45 | 10.92 | 10.07 | 10.73 | 12.48 | 12.84 | 11.59 | 8.95 | 7.82 | 9.67 |
| FR-10 | 30.875 | -87.875 | Baldwin | 13 | 10.53 | 10.56 | 10.85 | 9.96 | 10.53 | 12.47 | 12.92 | 11.41 | 8.76 | 8.04 | 10.00 |
| FR-11 | 30.875 | -87.625 | Baldwin | 19 | 10.63 | 10.45 | 10.73 | 10.02 | 10.86 | 12.57 | 12.91 | 11.43 | 8.67 | 7.95 | 9.93 |
| FR-12 | 31.125 | -88.375 | Mobile | 8 | 10.79 | 10.81 | 10.78 | 9.64 | 10.13 | 11.75 | 12.06 | 11.02 | 8.34 | 7.59 | 9.65 |
| FR-13 | 31.125 | -88.125 | Mobile | 5 | 10.72 | 10.87 | 10.89 | 9.56 | 10.11 | 11.94 | 12.09 | 10.67 | 8.32 | 7.73 | 9.81 |
| FR-14 | 31.125 | -87.875 | Baldwin | 3 | 10.61 | 10.72 | 10.69 | 9.49 | 9.86 | 11.57 | 12.00 | 10.76 | 8.46 | 7.80 | 9.65 |
| FR-15 | 31.125 | -87.625 | Baldwin | 7 | 10.79 | 10.74 | 10.72 | 9.77 | 10.30 | 11.73 | 11.78 | 10.72 | 8.42 | 7.50 | 9.64 |
| FR-16 | 31.125 | -87.375 | Escambia | 21 | 10.68 | 10.81 | 10.85 | 9.66 | 10.19 | 11.83 | 12.05 | 10.82 | 8.40 | 7.75 | 9.59 |
| FR-17 | 31.375 | -88.375 | Washington | 6 | 10.79 | 11.04 | 10.72 | 9.21 | 9.67 | 11.07 | 11.28 | 10.25 | 8.07 | 7.88 | 10.06 |
| FR-18 | 31.375 | -88.125 | Washington | 2 | 10.62 | 10.86 | 10.77 | 9.42 | 9.68 | 11.01 | 11.08 | 10.04 | 8.27 | 7.56 | 9.49 |
| FR-19 | 31.375 | -87.875 | Clarke | 4 | 10.72 | 10.99 | 10.80 | 9.34 | 9.67 | 11.18 | 11.41 | 9.97 | 7.91 | 7.75 | 9.58 |
| FR-20 | 31.375 | -87.625 | Monroe | 9 | 10.73 | 11.09 | 11.00 | 9.38 | 9.59 | 11.17 | 11.31 | 10.07 | 7.81 | 7.52 | 9.77 |
| FR-21 | 31.375 | -87.375 | Monroe | 11 | 10.69 | 10.80 | 10.68 | 9.47 | 9.87 | 11.09 | 11.05 | 9.98 | 7.94 | 7.65 | 9.80 |
| FR-22 | 31.625 | -88.375 | Washington | 5 | 10.71 | 10.97 | 10.84 | 9.09 | 9.17 | 10.51 | 10.42 | 9.50 | 7.62 | 7.52 | 9.58 |
| FR-23 | 31.625 | -88.125 | Washington | 3 | 10.91 | 11.26 | 10.64 | 8.80 | 9.03 | 10.46 | 10.52 | 9.42 | 7.71 | 7.67 | 9.73 |
| FR-24 | 31.625 | -87.875 | Clarke | 7 | 10.76 | 11.04 | 10.57 | 8.85 | 9.25 | 10.33 | 10.22 | 9.23 | 7.44 | 7.45 | 9.64 |
| FR-25 | 31.625 | -87.625 | Clarke | 6 | 10.65 | 11.14 | 10.73 | 8.95 | 9.17 | 10.33 | 10.36 | 9.54 | 7.87 | 7.69 | 9.73 |
| FR-26 | 31.625 | -87.375 | Monroe | 10 | 10.71 | 11.22 | 11.00 | 9.06 | 9.18 | 10.43 | 10.54 | 9.70 | 7.58 | 7.40 | 9.71 |

## qpe\_daily\_2026\_AS.nc

[Open the file](inputs/qpe_daily_2026_AS.nc) · machine code (G-code), 192 KB

NC file (192 KB).
