# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## GW\_Monitoring\_Plan\_Rev3\_Section6.pdf

[Open the file](inputs/GW_Monitoring_Plan_Rev3_Section6.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Losantiville Stone & Gravel Co.   |   Stillhouse Plant, Permit IM-2874
Groundwater Monitoring Plan, Rev 3
July 2022
Page 14
6. Evaluation of Water Level Data
This section sets out how each water level round is reduced and evaluated. The same steps are used every
time so that one round can be compared with another and with the pre-dewatering baseline. The baseline is
the round of October 2019. Dewatering of the pit began in May 2021.
6.1 Coordinate system and datum
All work is in NAD83 Ohio State Plane South, US survey feet (EPSG:3735). Elevations are NAVD88, feet.
Domestic well positions come from ODNR well logs in NAD83 latitude and longitude and are projected
before use.
6.2 Water level elevations
Well and piezometer readings are depth to water below the measuring point. Staff gauge readings are height
above gauge zero. Elevations are calculated to 0.01 ft with the measuring point or gauge zero elevation in
effect on the date of the reading.
6.3 Control points for the surfaces
•
Wells. Every outwash well and piezometer measured in the round. Bedrock wells (suffix D) respond to a
different unit. They are tabulated but not used in the surfaces.
•
River. The Great Miami River is in direct contact with the outwash. Stage is interpolated linearly along
the river centerline between SG-1 and SG-2, and carried at the same slope to the ends of the centerline.
Control points are placed along the centerline every 250 ft.
•
Pit pond. For rounds after dewatering began, the SG-3 elevation is applied at points every 100 ft around
the edge of the pond.
6.4 Water level surfaces
Each surface is made by ordinary kriging with a linear variogram, no nugget and no anisotropy, using all
control points, on a 50-ft grid. The grid is limited to the outwash aquifer within the study area, and the pit
pond is left blank.
6.5 Drawdown
Drawdown is the October 2019 surface minus the surface for the current round, less the regional change.
Regional change is the average decline at the two background wells, MW-1 and MW-2, between the same
two rounds. It accounts for wet and dry years and is applied as a single value across the study area. A
positive number is a lowering of the water table caused by dewatering.
The cone of depression is the area where drawdown is 1.0 ft or more. Its reach beyond the permit is
measured as the shortest distance from the 1.0-ft line to the permit boundary, taken at the point where that
distance is greatest.
6.6 Domestic wells
Baseline elevation, current elevation and drawdown are read from the surfaces at each domestic well. Values
estimated from the surfaces are reported to 0.1 ft. Two checks are made:
•
Inside cone: drawdown at the well is 1.0 ft or more.
•
Low water column: the current water level is less than 10 ft above the pump intake, whether or not the
well is inside the cone.

--- page 2 of 2 ---
Losantiville Stone & Gravel Co.   |   Stillhouse Plant, Permit IM-2874
Groundwater Monitoring Plan, Rev 3
July 2022
Page 15
Domestic wells completed in shale or limestone (SH/LS on the log) are listed and shown on the figure but
are not evaluated against the outwash surfaces.
6.7 Figures
Two figures are prepared for the annual evaluation, each on an 11 x 17 in. landscape sheet at a standard
engineering scale, with north arrow, scale bar, legend, title block, coordinate system and dates of the rounds.
Figure
Content
1. Water table elevation
Contours of the current round at 1-ft interval, labeled. Elevation posted at each outwash
well, staff gauge and piezometer used. Flow direction arrows. Permit boundary, pit pond,
river, roads.
2. Drawdown since October
2019
Drawdown contours at 1-ft interval from 1 ft, labeled, with the 1-ft line heavier. All
domestic wells, with wells inside the cone and wells with a low water column
distinguished. Greatest reach of the 1-ft line beyond the permit boundary, dimensioned.
Same base and scale as Figure 1.
6.8 Tables
Table
Columns
1. Monitoring network water
levels
Location, unit screened, and for both the baseline and current rounds: date, measuring
point elevation, reading, water elevation. Change between rounds, and change less
regional change. Whether the location was used in each surface and, if not, why. The
regional change calculation is shown with the table.
2. Domestic wells
ODNR log number, address, aquifer, easting, northing, pump intake elevation, baseline
elevation, current elevation, drawdown, water column above intake, distance from permit
boundary, inside cone (Y/N), low water column (Y/N).
6.9 Spatial data
Contours from both figures are kept as line layers with the contour value as an attribute, in the project
coordinate system, so that later rounds can be overlaid. The 1-ft drawdown line is also kept as a polygon.
```

## domestic\_wells\_ODNR\_logs.csv

[Open the file](inputs/domestic_wells_ODNR_logs.csv) · CSV table, 2 KB

| odnr\_log\_no | address | township | date\_completed | lat\_nad83 | lon\_nad83 | ground\_elev\_ft\_navd88 | total\_depth\_ft | aquifer | static\_level\_ft\_bgs | pump\_intake\_ft\_bgs | test\_rate\_gpm |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 617805 | 11420 Stillhouse Rd | Whitewater | 1987-06-11 | 39.201868 | -84.782289 | 515.7 | 72 | S&amp;G | 36 | 58 | 8 |
| 709862 | 11388 Stillhouse Rd | Whitewater | 1994-09-02 | 39.199832 | -84.783888 | 514.2 | 68 | S&amp;G | 34 | 54 | 15 |
| 492448 | 11361 Stillhouse Rd | Whitewater | 1978-05-24 | 39.198300 | -84.786622 | 515.6 | 118 | SH/LS | 35 | 106 | 1 |
| 922843 | 11350 Stillhouse Rd | Whitewater | 2003-07-15 | 39.197695 | -84.786327 | 514.3 | 75 | S&amp;G | 35 | 60 | 15 |
| 361670 | 11274 Stillhouse Rd | Whitewater | 1969-08-19 | 39.194662 | -84.788573 | 513.6 | 48 | S&amp;G | 35 | 44 | 15 |
| 666620 | 11210 Stillhouse Rd | Whitewater | 1991-04-30 | 39.192295 | -84.790287 | 511.7 | 66 | S&amp;G | 33 | 54 | 12 |
| 777644 | 11135 Stillhouse Rd | Whitewater | 1999-10-06 | 39.189522 | -84.792621 | 512.0 | 63 | S&amp;G | 34 | 53 | 12 |
| 543412 | 11129 Stillhouse Rd | Whitewater | 1982-03-18 | 39.191294 | -84.794494 | 550.2 | 145 | SH/LS | 67 | 133 | 1 |
| 583672 | 11062 Stillhouse Rd | Whitewater | 1985-11-07 | 39.186363 | -84.792782 | 508.8 | 60 | S&amp;G | 33 | 50 | 15 |
| 970534 | 7612 Ferry Landing Rd | Whitewater | 2008-05-21 | 39.196513 | -84.785435 | 512.3 | 78 | S&amp;G | 32 | 61 | 12 |
| 740603 | 7540 Ferry Landing Rd | Whitewater | 1996-08-13 | 39.194235 | -84.781879 | 510.3 | 70 | S&amp;G | 31 | 54 | 15 |
| 407293 | 7498 Ferry Landing Rd | Whitewater | 1972-06-27 | 39.192458 | -84.782091 | 509.7 | 48 | S&amp;G | 32 | 42 | 10 |
| 899985 | 7455 Ferry Landing Rd | Whitewater | 2001-09-25 | 39.190990 | -84.781491 | 509.1 | 74 | S&amp;G | 31 | 56 | 15 |
| 629739 | 7430 Ferry Landing Rd | Whitewater | 1988-07-12 | 39.189291 | -84.782133 | 508.5 | 65 | S&amp;G | 30 | 50 | 12 |
| 499623 | 7391 Ferry Landing Rd | Whitewater | 1979-10-16 | 39.188287 | -84.780826 | 507.2 | 132 | SH/LS | 43 | 120 | 2 |
| 998881 | 7384 Ferry Landing Rd | Whitewater | 2011-04-05 | 39.187847 | -84.780772 | 506.9 | 76 | S&amp;G | 30 | 57 | 12 |
| 695783 | 7260 Ferry Landing Rd | Whitewater | 1993-06-08 | 39.184584 | -84.785374 | 504.2 | 58 | S&amp;G | 28 | 44 | 12 |
| 462372 | 7185 Ferry Landing Rd | Whitewater | 1976-09-14 | 39.183521 | -84.788861 | 504.4 | 47 | S&amp;G | 28 | 42 | 8 |
| 2061733 | 11475 Plant Rd (scale house) | Whitewater | 2017-02-09 | 39.199966 | -84.777391 | 511.7 | 80 | S&amp;G | 31 | 59 | 8 |

## gauging\_export\_2019Q4-2026Q4.csv

[Open the file](inputs/gauging_export_2019Q4-2026Q4.csv) · CSV table, 27 KB

| loc\_id | gauge\_date | gauge\_time | reading\_type | reading\_ft | gauged\_by | remarks |
|---|---|---|---|---|---|---|
| SG-1 | 2019-10-15 | 08:23 | STAFF | 2.75 | AB |   |
| MW-2 | 2019-10-15 | 08:43 | DTW | 29.80 | AB | re-read, same |
| MW-1 | 2019-10-15 | 09:02 | DTW | 33.76 | AB |   |
| MW-3 | 2019-10-15 | 09:14 | DTW | 35.29 | AB | lock replaced |
| MW-12 | 2019-10-15 | 09:23 | DTW | 33.83 | AB |   |
| MW-12D | 2019-10-15 | 09:42 | DTW | 27.51 | AB |   |
| MW-5 | 2019-10-15 | 09:58 | DTW | 33.62 | AB |   |
| MW-5D | 2019-10-15 | 10:10 | DTW | 29.84 | AB |   |
| MW-6 | 2019-10-15 | 10:30 | DTW | 30.98 | AB |   |
| MW-7 | 2019-10-15 | 10:39 | DTW | 31.39 | AB |   |
| MW-4 | 2019-10-15 | 10:55 | DTW | 32.66 | AB |   |
| MW-8 | 2019-10-15 | 11:12 | DTW | 29.69 | AB |   |
| MW-9 | 2019-10-15 | 11:30 | DTW | 31.99 | AB |   |
| MW-9D | 2019-10-15 | 11:43 | DTW | 29.40 | AB |   |
| MW-10 | 2019-10-15 | 11:52 | DTW | 31.75 | AB |   |
| MW-11 | 2019-10-15 | 12:36 | DTW | 33.10 | AB |   |
| MW-14 | 2019-10-16 | 08:38 | DTW | 34.17 | ED |   |
| MW-13 | 2019-10-16 | 08:51 | DTW | 35.87 | ED |   |
| MW-16 | 2019-10-16 | 09:00 | DTW | 34.18 | ED |   |
| MW-15 | 2019-10-16 | 09:20 | DTW | 31.62 | ED |   |
| SG-2 | 2019-10-16 | 09:36 | STAFF | 2.75 | ED |   |
| SG-1 | 2020-01-14 | 08:09 | STAFF | 3.92 | AB |   |
| MW-2 | 2020-01-14 | 08:26 | DTW | 28.92 | AB |   |
| MW-1 | 2020-01-14 | 08:35 | DTW | 32.87 | AB |   |
| MW-3 | 2020-01-14 | 08:46 | DTW | 34.41 | AB |   |
| MW-12 | 2020-01-14 | 09:03 | DTW | 32.84 | AB |   |
| MW-12D | 2020-01-14 | 09:20 | DTW | 27.15 | AB |   |
| MW-5 | 2020-01-14 | 09:33 | DTW | 32.66 | AB |   |
| MW-5D | 2020-01-14 | 09:53 | DTW | 29.45 | AB |   |
| MW-6 | 2020-01-14 | 10:11 | DTW | 30.03 | AB |   |
| MW-7 | 2020-01-14 | 10:23 | DTW | 30.42 | AB |   |
| MW-4 | 2020-01-14 | 10:40 | DTW | 31.75 | AB |   |
| MW-8 | 2020-01-14 | 10:57 | DTW | 28.76 | AB |   |
| MW-9 | 2020-01-14 | 11:13 | DTW | 31.06 | AB |   |
| MW-9D | 2020-01-14 | 11:31 | DTW | 29.02 | AB |   |
| MW-10 | 2020-01-14 | 11:43 | DTW | 30.83 | AB |   |
| MW-11 | 2020-01-14 | 11:56 | DTW | 32.18 | AB |   |
| MW-14 | 2020-01-15 | 08:37 | DTW | 33.28 | ED |   |
| MW-13 | 2020-01-15 | 08:51 | DTW | 34.91 | ED |   |
| MW-16 | 2020-01-15 | 09:00 | DTW | 33.23 | ED |   |
| MW-15 | 2020-01-15 | 09:20 | DTW | 30.63 | ED |   |
| SG-2 | 2020-01-15 | 09:40 | STAFF | 3.82 | ED |   |
| SG-1 | 2020-04-14 | 08:29 | STAFF | 5.45 | AB |   |
| MW-2 | 2020-04-14 | 08:40 | DTW | 27.59 | AB |   |
| MW-1 | 2020-04-14 | 08:56 | DTW | 31.53 | AB |   |
| MW-3 | 2020-04-14 | 09:13 | DTW | 33.07 | AB |   |
| MW-12 | 2020-04-14 | 09:28 | DTW | 31.56 | AB |   |
| MW-12D | 2020-04-14 | 09:47 | DTW | 26.60 | AB |   |
| MW-5 | 2020-04-14 | 09:59 | DTW | 31.39 | AB |   |
| MW-5D | 2020-04-14 | 10:18 | DTW | 28.96 | AB |   |
| MW-6 | 2020-04-14 | 10:35 | DTW | 28.76 | AB |   |
| MW-7 | 2020-04-14 | 10:54 | DTW | 29.13 | AB |   |
| MW-4 | 2020-04-14 | 11:13 | DTW | 30.42 | AB |   |
| MW-8 | 2020-04-14 | 11:30 | DTW | 27.44 | AB |   |
| MW-9 | 2020-04-14 | 11:43 | DTW | 29.72 | AB |   |
| MW-9D | 2020-04-14 | 12:36 | DTW | 28.51 | AB |   |
| MW-10 | 2020-04-14 | 12:47 | DTW | 29.53 | AB |   |
| MW-11 | 2020-04-14 | 13:06 | DTW | 30.86 | AB | re-read, same |
| MW-14 | 2020-04-15 | 08:07 | DTW | 31.97 | ED |   |

… (649 more rows in the original file)

## monitoring\_network\_register.xlsx

[Open the file](inputs/monitoring_network_register.xlsx) · Excel workbook, 10 KB

**Sheet: Locations**

| Location ID | Type | Easting (ft) | Northing (ft) | Ground elev (ft) | Installed | Total depth (ft bgs) | Screen top (ft bgs) | Screen bottom (ft bgs) | Unit screened | Status | Remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|
| MW-1 | Monitoring well | 1,324,641.01 | 446454 | 512.09 | 2018-09-12 | 70 | 50 | 70 | Outwash sand &amp; gravel | Active | Background |
| MW-2 | Monitoring well | 1,326,249.08 | 446246 | 508.05 | 2018-09-12 | 72 | 52 | 72 | Outwash sand &amp; gravel | Active | Background |
| MW-3 | Monitoring well | 1,322,345.94 | 445608 | 513.1 | 2018-09-12 | 58 | 38 | 58 | Outwash sand &amp; gravel | Active |   |
| MW-4 | Monitoring well | 1,324,161.34 | 442641 | 509.32 | 2018-09-12 | 72 | 52 | 72 | Outwash sand &amp; gravel | Destroyed | Inside pit area. Mined out March 2021 |
| MW-5 | Monitoring well | 1,323,904.28 | 444244 | 511.01 | 2018-09-12 | 66 | 46 | 66 | Outwash sand &amp; gravel | Active |   |
| MW-6 | Monitoring well | 1,325,663.07 | 443862 | 508.17 | 2018-09-12 | 67 | 47 | 67 | Outwash sand &amp; gravel | Active |   |
| MW-7 | Monitoring well | 1,325,643.80 | 442487 | 507.92 | 2018-09-12 | 69 | 49 | 69 | Outwash sand &amp; gravel | Active | See Survey history |
| MW-8 | Monitoring well | 1,324,950.42 | 441129 | 505.36 | 2018-09-12 | 63 | 43 | 63 | Outwash sand &amp; gravel | Active |   |
| MW-9 | Monitoring well | 1,323,648.55 | 441065 | 507.53 | 2018-09-12 | 75 | 55 | 75 | Outwash sand &amp; gravel | Active |   |
| MW-10 | Monitoring well | 1,322,463.78 | 441072 | 507.13 | 2018-09-12 | 58 | 38 | 58 | Outwash sand &amp; gravel | Active |   |
| MW-11 | Monitoring well | 1,322,430.72 | 442348 | 509.71 | 2018-09-12 | 63 | 43 | 63 | Outwash sand &amp; gravel | Active |   |
| MW-12 | Monitoring well | 1,322,764.57 | 443946 | 510.72 | 2018-09-12 | 64 | 44 | 64 | Outwash sand &amp; gravel | Active |   |
| MW-13 | Monitoring well | 1,321,048.54 | 444346 | 512.83 | 2018-09-12 | 68 | 48 | 68 | Outwash sand &amp; gravel | Active |   |
| MW-14 | Monitoring well | 1,320,641.47 | 442503 | 510.1 | 2018-09-12 | 65 | 45 | 65 | Outwash sand &amp; gravel | Active |   |
| MW-15 | Monitoring well | 1,321,148.19 | 440144 | 505.6 | 2018-09-12 | 60 | 40 | 60 | Outwash sand &amp; gravel | Active |   |
| MW-16 | Monitoring well | 1,319,341.86 | 440660 | 508.55 | 2018-09-12 | 58 | 38 | 58 | Outwash sand &amp; gravel | Active | On private pasture; call owner first |
| MW-17 | Monitoring well | 1,321,528.33 | 443253 | 510.21 | 2022-05-17 | 58 | 38 | 58 | Outwash sand &amp; gravel | Active | Added with permit renewal |
| MW-18 | Monitoring well | 1,321,445.66 | 441563 | 509.16 | 2022-05-18 | 58 | 38 | 58 | Outwash sand &amp; gravel | Active | Added with permit renewal |
| MW-19 | Monitoring well | 1,323,951.77 | 445198 | 511.53 | 2022-05-19 | 60 | 40 | 60 | Outwash sand &amp; gravel | Active | Added with permit renewal |
| MW-5D | Monitoring well | 1,323,915.32 | 444247 | 511 | 2018-09-12 | 117 | 97 | 117 | Shale/limestone bedrock | Active |   |
| MW-9D | Monitoring well | 1,323,624.38 | 441081 | 507.58 | 2018-09-12 | 100 | 80 | 100 | Shale/limestone bedrock | Active |   |
| MW-12D | Monitoring well | 1,322,776.24 | 443967 | 510.72 | 2018-09-12 | 110 | 90 | 110 | Shale/limestone bedrock | Active |   |
| PZ-1 | Piezometer | 1,323,031.21 | 443075 | 510.3 | 2021-03-23 | 71 | 61 | 71 | Outwash sand &amp; gravel | Active |   |
| PZ-2 | Piezometer | 1,323,085.49 | 441675 | 508.52 | 2021-03-24 | 62 | 52 | 62 | Outwash sand &amp; gravel | Active | See Survey history |
| SG-1 | Staff gauge | 1,327,211.81 | 446806 |   | 2018-09-20 |   |   |   | Surface water | Active | Great Miami River, upstream, right bank |
| SG-2 | Staff gauge | 1,318,794.61 | 438309 |   | 2018-09-20 |   |   |   | Surface water | Active | Great Miami River, downstream, right bank |
| SG-3 | Staff gauge | 1,323,566.40 | 443033 |   | 2021-06-02 |   |   |   | Surface water | Active | Pit pond at sump |

**Sheet: Survey history**

| Location ID | Effective date | Measuring point elev (ft) | Reference point | Reason |
|---|---|---|---|---|
| MW-1 | 2018-09-21 | 514.77 | PVC | As-built survey after installation |
| MW-2 | 2018-09-21 | 510.59 | PVC | As-built survey after installation |
| MW-3 | 2018-09-21 | 515.7 | PVC | As-built survey after installation |
| MW-4 | 2018-09-21 | 511.72 | PVC | As-built survey after installation |
| MW-5 | 2018-09-21 | 513.45 | PVC | As-built survey after installation |
| MW-6 | 2018-09-21 | 510.67 | PVC | As-built survey after installation |
| MW-7 | 2018-09-21 | 510.4 | PVC | As-built survey after installation |
| MW-7 | 2022-08-24 | 509.03 | PVC | Riser struck by loader; PVC cut down and re-surveyed |
| MW-8 | 2018-09-21 | 508 | PVC | As-built survey after installation |
| MW-9 | 2018-09-21 | 510.09 | PVC | As-built survey after installation |
| MW-10 | 2018-09-21 | 509.56 | PVC | As-built survey after installation |
| MW-11 | 2018-09-21 | 511.81 | PVC | As-built survey after installation |
| MW-12 | 2018-09-21 | 513.46 | PVC | As-built survey after installation |
| MW-13 | 2018-09-21 | 515.35 | PVC | As-built survey after installation |
| MW-14 | 2018-09-21 | 512.46 | PVC | As-built survey after installation |
| MW-15 | 2018-09-21 | 508.1 | PVC | As-built survey after installation |
| MW-16 | 2018-09-21 | 510.72 | PVC | As-built survey after installation |
| MW-17 | 2022-05-26 | 513.03 | PVC | As-built survey after installation |
| MW-18 | 2022-05-27 | 512.05 | PVC | As-built survey after installation |
| MW-19 | 2022-05-28 | 513.68 | PVC | As-built survey after installation |
| MW-5D | 2018-09-21 | 513.35 | PVC | As-built survey after installation |
| MW-9D | 2018-09-21 | 510.13 | PVC | As-built survey after installation |
| MW-12D | 2018-09-21 | 513.15 | PVC | As-built survey after installation |
| PZ-1 | 2021-04-01 | 512.69 | PVC | As-built survey after installation |
| PZ-2 | 2021-04-02 | 511.2 | PVC | As-built survey after installation |
| PZ-2 | 2024-03-19 | 513.24 | PVC | Riser extended for haul-road berm; re-surveyed |
| SG-1 | 2018-09-20 | 478.12 | Gauge zero | Staff gauge set |
| SG-2 | 2018-09-20 | 471.86 | Gauge zero | Staff gauge set |
| SG-2 | 2023-06-13 | 471.38 | Gauge zero | Gauge replaced after spring high water; new zero |
| SG-3 | 2021-06-02 | 462.15 | Gauge zero | Staff gauge set |

**Sheet: Notes**

| Losantiville Stone &amp; Gravel Co. - Stillhouse Plant |   |
|---|---|
| Monitoring network register |   |
| Horizontal | NAD83 Ohio State Plane South, US survey feet (EPSG:3735) |
| Vertical | NAVD88, feet |
| Wells and piezometers | Measuring point is the notch on the north side of the PVC riser. Readings in the gauging database are depth to water below this point (DTW). |
| Staff gauges | Survey history gives the elevation of gauge zero. Readings (STAFF) are feet on the gauge. |
| Survey history | An elevation applies from its effective date until the next entry for the same location. |
| Suffix D | Deep well, screened in bedrock, paired with the outwash well of the same number |
| Gauged by | AB = Ashley Begay, ED = Ethan Dunn. NM = not measured |
| Register last updated | 2026-10-20 (E. Dunn) |

## stillhouse\_base\_layers.gpkg

[Open the file](inputs/stillhouse_base_layers.gpkg) · map data, 80 KB

**Table: permit\_boundary** (1 rows)

| fid | geom | permit\_no | name | acres |
|---|---|---|---|---|
| 1 | (binary) | IM-2874 | Stillhouse Plant | 263 |

**Table: pit\_pond** (1 rows)

| fid | geom | name | survey\_date | acres |
|---|---|---|---|---|
| 1 | (binary) | Pit pond | 2026-10-13 | 47.6 |

**Table: outwash\_aquifer** (1 rows)

| fid | geom | unit | source | acres |
|---|---|---|---|---|
| 1 | (binary) | Outwash sand &amp; gravel | Monitoring Plan Rev 3 study area | 1211.5 |

**Table: river\_centerline** (1 rows)

| fid | geom | name | length\_ft |
|---|---|---|---|
| 1 | (binary) | Great Miami River | 14917 |

**Table: river\_banks** (1 rows)

| fid | geom | name |
|---|---|---|
| 1 | (binary) | Great Miami River |

**Table: roads** (3 rows)

| fid | geom | name | class |
|---|---|---|---|
| 1 | (binary) | Stillhouse Rd | County |
| 2 | (binary) | Ferry Landing Rd | Township |
| 3 | (binary) | Plant Rd | Private |
