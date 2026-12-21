# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## acceptance\_questions.xlsx

[Open the file](inputs/acceptance_questions.xlsx) · Excel workbook, 6 KB

**Sheet: Questions**

| Acceptance questions, load research warehouse |   |   |   |
|---|---|---|---|
| Tallgrass Utility Economics, C. Hayes, 13 May 2026. Period is 1 June to 30 November 2025, prevailing time, unless a question says otherwise. |   |   |   |
| View name | Question | Columns | Size |
| Q1 | Class load at the monthly system peak. For each month, take the hour with the highest system load and give the estimated load of each reporting class in that hour, for all customers in the frame. Use the rate each customer was on in that hour. Records as they stand today. | month, date, hour ending, system MW, reporting class, class MW | 30 rows: 6 months x 5 classes |
| Q2 | The same table for June, July, August and September, using District records as they stood at the end of the day on 15 October 2025. | as Q1 | 20 rows |
| Q3 | Energy by sample point and month. kWh delivered as metered, not expanded, usable readings only, while the point was in the sample. Records as they stand today. | sample number, month, kWh | one row per point and month in the sample |
| Q4 | Coverage by stratum and month. Count of point-hours in the sample, and count of those with a usable reading. Records as they stand today. | stratum, month, point-hours in sample, point-hours usable | 54 rows |
| Q5 | Irrigation load control. For each event that was carried out: groups called, start, end, number of sample points enrolled in those groups at the start, and the estimated kWh those groups used, for all customers, in the clock hours that fall wholly inside the event. Records as they stand today. | event, groups, start, end, sample points, whole hours, estimated kWh | one row per event |
| Q6 | Highest 15-minute demand for each Large Power point metered on MV-90, by month. If two intervals tie, give the first. Records as they stand today. | sample number, month, kW, interval ending (date and prevailing time), power factor in that interval | 48 rows |
| Please give MW to two decimals, kWh to one, power factor to three. |   |   |   |

## ami\_hourly\_archive\_2025.csv

[Open the file](inputs/ami_hourly_archive_2025.csv) · CSV table, 1.7 MB

| BATCH\_ID | METER\_NO | CH | READ\_DATE | H01 | H02 | H03 | H04 | H05 | H06 | H07 | H08 | H09 | H10 | H11 | H12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 21822 | 61204596 | 1 | 06/01/2025 | 0.48 | 0.44 | 0.35 | 0.37 | 0.35 | 0.56 | 0.92 | 0.69 | 0.72 | 0.68 | 1.24 | 1.45 |
| 21822 | 61204596 | 1 | 06/02/2025 | 0.35 | 0.32 | 0.41 | 0.46 | 0.44 | 0.39 | 0.53 | 1.14 | 0.66 | 0.72 | 0.74 | 1.01 |
| 21822 | 61204596 | 1 | 06/03/2025 | 0.46 | 0.49 | 0.31 | 0.34 | 0.21 | 0.28 | 0.45 | 0.79 | 0.76 | 0.77 | 1.24 | 1.46 |
| 21822 | 61204596 | 1 | 06/04/2025 | 0.69 | 0.32 | 0.43 | 0.46 | 0.32 | 0.26 | 0.51 | 0.6 | 0.71 | 0.66 | 1.58 | 1.1 |
| 21822 | 61204596 | 1 | 06/05/2025 | 0.63 | 0.41 | 0.3 | 0.29 | 0.35 | 0.42 | 0.66 | 0.48 | 0.74 | 0.68 | 1.02 | 1.12 |
| 21822 | 61204596 | 1 | 06/06/2025 | 1 | 0.51 | 0.39 | 0.32 | 0.34 | 0.34 | 0.5 | 0.85 | 0.94 | 0.77 | 1.21 | 1.23 |
| 21822 | 61204596 | 1 | 06/07/2025 | 0.4 | 0.43 | 0.36 | 0.52 | 0.41 | 0.24 | 0.51 | 0.39 | 0.81 | 0.77 | 0.62 | 1.08 |
| 21822 | 61204596 | 1 | 06/08/2025 | 0.39 | 0.27 | 0.3 | 0.23 | 0.29 | 0.73 | 0.87 | 1.1 | 0.86 | 0.9 | 0.68 | 0.76 |
| 21822 | 61204596 | 1 | 06/09/2025 | 0.43 | 0.46 | 0.41 | 0.36 | 0.37 | 0.34 | 0.6 | 1.11 | 1.09 | 1.21 | 1.65 | 2.27 |
| 21822 | 61204596 | 1 | 06/10/2025 | 0.38 | 0.5 | 0.46 | 0.39 | 0.31 | 0.39 | 0.76 | 0.92 | 0.62 | 0.56 | 0.9 | 1.02 |
| 21822 | 61204596 | 1 | 06/11/2025 | 0.59 | 0.37 | 0.37 | 0.29 | 0.25 | 0.28 | 0.59 | 0.44 | 0.58 | 0.47 | 0.78 | 1.02 |
| 21822 | 61204596 | 1 | 06/12/2025 | 0.97 | 0.63 | 0.67 | 0.45 | 0.38 | 0.44 | 0.89 | 1.11 | 1.35 | 1.01 | 1.79 | 2.12 |
| 21822 | 61204596 | 1 | 06/13/2025 | 0.71 | 0.28 | 0.3 | 0.32 | 0.29 | 0.39 | 0.68 | 0.79 | 0.89 | 1.32 | 1.05 | 1.73 |
| 21822 | 61204596 | 1 | 06/14/2025 | 0.41 | 0.39 | 0.44 | 0.26 | 0.25 | 0.24 | 0.48 | 1.36 | 1.51 | 1.38 | 1.31 | 1.76 |
| 21822 | 61204596 | 1 | 06/15/2025 | 1.04 | 1.07 | 0.55 | 0.58 | 0.62 | 0.57 | 0.85 | 0.69 | 1 | 0.99 | 1.31 | 1.69 |
| 21822 | 61204596 | 1 | 06/16/2025 | 0.92 | 0.8 | 0.49 | 0.29 | 0.36 | 0.49 | 0.88 | 0.79 | 0.85 | 1.38 | 1.61 | 2.38 |
| 21822 | 61204596 | 1 | 06/17/2025 | 0.4 | 0.51 | 0.42 | 0.26 | 0.38 | 0.37 | 0.67 | 0.9 | 1.11 | 1.37 | 1.29 | 1.24 |
| 21822 | 61204596 | 1 | 06/18/2025 | 0.59 | 0.4 | 0.54 | 0.43 | 0.62 | 0.29 | 0.48 | 0.61 | 0.72 | 1.44 | 1.04 | 1.42 |
| 21822 | 61204596 | 1 | 06/19/2025 | 0.55 | 0.37 | 0.36 | 0.35 | 0.42 | 0.36 | 0.53 | 1.03 | 0.76 | 0.81 | 0.73 | 1.64 |
| 21822 | 61204596 | 1 | 06/20/2025 | 0.47 | 0.49 | 0.35 | 0.29 | 0.55 | 0.37 | 0.43 | 0.58 | 0.64 | 0.95 | 1.04 | 1.86 |
| 21822 | 61204596 | 1 | 06/21/2025 | 0.63 | 0.35 | 0.36 | 0.36 | 0.59 | 0.29 | 0.4 | 0.74 | 0.87 | 1.37 | 2.53 | 1.77 |
| 21822 | 61204596 | 1 | 06/22/2025 | 0.38 | 0.46 | 0.3 | 0.39 | 0.33 | 0.28 | 0.78 | 1.29 | 0.77 | 0.72 | 0.59 | 0.98 |
| 21822 | 61204596 | 1 | 06/23/2025 | 0.58 | 0.44 | 0.36 | 0.33 | 0.34 | 0.32 | 0.44 | 0.74 | 0.61 | 1.05 | 1.07 | 1.3 |
| 21822 | 61204596 | 1 | 06/24/2025 | 0.78 | 0.72 | 0.67 | 0.34 | 0.33 | 0.31 | 0.39 | 0.73 | 0.95 | 0.87 | 1.93 | 1.87 |
| 21822 | 61204596 | 1 | 06/25/2025 | 1.32 | 1.18 | 1.26 | 0.84 | 0.66 | 0.93 | 1.1 | 1.27 | 1.08 | 1.86 | 1.95 | 1.95 |
| 21822 | 61204596 | 1 | 06/26/2025 | 1.73 | 1.25 | 1.58 | 1.18 | 0.89 | 0.78 | 1.1 | 1.17 | 1.54 | 1.66 | 1.6 | 2.09 |
| 21822 | 61204596 | 1 | 06/27/2025 | 1.05 | 0.85 | 0.85 | 1.04 | 0.82 | 0.77 | 1.16 | 2.3 | 1.67 | 1.89 | 2.3 | 1.6 |
| 21822 | 61204596 | 1 | 06/28/2025 | 0.41 | 0.44 | 0.36 | 0.33 | 0.37 | 0.52 | 0.45 | 0.78 | 0.61 | 0.49 | 1 | 0.77 |
| 21822 | 61204596 | 1 | 06/29/2025 | 1.14 | 0.87 | 0.65 | 0.25 | 0.28 | 0.36 | 0.68 | 0.79 | 1.21 | 1.7 | 1.31 | 1.59 |
| 21822 | 61204596 | 1 | 06/30/2025 | 0.53 | 0.58 | 0.49 | 0.25 | 0.45 | 0.33 | 0.58 | 0.74 | 1.46 | 1.17 | 1.95 | 1.8 |
| 21822 | 61205072 | 1 | 06/01/2025 | 0.86 | 0.82 | 0.73 | 0.82 | 0.66 | 0.66 | 0.87 | 1.41 | 1.4 | 1.37 | 1.29 | 1.33 |
| 21822 | 61205072 | 1 | 06/02/2025 | 0.71 | 0.82 | 1.05 | 0.93 | 0.58 | 0.54 | 0.9 | 1.5 | 1.39 | 1.23 | 1.55 | 1.66 |
| 21822 | 61205072 | 1 | 06/03/2025 | 0.71 | 0.57 | 0.65 | 0.71 | 0.57 | 0.73 | 1.1 | 1.65 | 1.21 | 1.01 | 1.34 | 1.38 |
| 21822 | 61205072 | 1 | 06/04/2025 | 0.91 | 0.82 | 0.76 | 0.77 | 0.57 | 0.51 | 1.27 | 1.36 | 1.53 | 1.78 | 1.75 | 1.91 |
| 21822 | 61205072 | 1 | 06/05/2025 | 0.79 | 0.75 | 0.78 | 0.72 | 0.47 | 0.51 | 0.67 | 1.04 | 1.42 | 1.52 | 2.53 | 2.77 |
| 21822 | 61205072 | 1 | 06/06/2025 | 0.53 | 0.48 | 0.81 | 0.64 | 0.57 | 0.53 | 1.06 | 0.85 | 1.32 | 1.29 | 1.8 | 1.48 |
| 21822 | 61205072 | 1 | 06/07/2025 | 0.76 | 0.79 | 0.65 | 0.83 | 0.67 | 0.56 | 0.82 | 0.68 | 0.84 | 1.14 | 1.03 | 1.1 |
| 21822 | 61205072 | 1 | 06/08/2025 | 0.78 | 0.96 | 0.86 | 1.01 | 0.75 | 0.84 | 1.03 | 2.07 | 1.6 | 1.9 | 1.42 | 1.13 |
| 21822 | 61205072 | 1 | 06/09/2025 | 1.15 | 0.83 | 0.59 | 0.84 | 0.94 | 1 | 1.18 | 1.36 | 1.16 | 1.48 | 2.45 | 2.66 |
| 21822 | 61205072 | 1 | 06/10/2025 | 0.5 | 0.48 | 0.46 | 0.65 | 0.8 | 0.65 | 0.79 | 1.19 | 1.25 | 0.92 | 1.08 | 1.29 |
| 21822 | 61205072 | 1 | 06/11/2025 | 0.72 | 0.76 | 0.62 | 0.63 | 0.79 | 0.47 | 1.5 | 1.04 | 0.96 | 0.77 | 1.02 | 1.41 |
| 21822 | 61205072 | 1 | 06/12/2025 | 1.81 | 1.53 | 1.15 | 0.67 | 0.72 | 0.85 | 1.34 | 1.22 | 1.11 | 1.98 | 1.48 | 1.48 |
| 21822 | 61205072 | 1 | 06/13/2025 | 1.09 | 0.93 | 0.53 | 0.73 | 0.63 | 0.44 | 0.83 | 1.57 | 1.48 | 1.28 | 1.83 | 2.01 |
| 21822 | 61205072 | 1 | 06/14/2025 | 1.08 | 0.99 | 0.7 | 0.82 | 0.66 | 0.33 | 0.81 | 2.66 | 2.71 | 1.11 | 0.98 | 2.68 |
| 21822 | 61205072 | 1 | 06/15/2025 | 1.28 | 0.54 | 0.86 | 0.77 | 0.8 | 0.53 | 1.31 | 1.81 | 1.4 | 2.09 | 1.96 | 1.69 |
| 21822 | 61205072 | 1 | 06/16/2025 | 1.4 | 0.94 | 0.77 | 0.69 | 0.58 | 0.73 | 0.74 | 1.33 | 1.11 | 1.58 | 1.95 | 1.73 |
| 21822 | 61205072 | 1 | 06/17/2025 | 0.7 | 0.82 | 0.59 | 0.7 | 0.54 | 0.55 | 1.03 | 1.05 | 1.13 | 1.14 | 1.32 | 2.09 |
| 21822 | 61205072 | 1 | 06/18/2025 | 1.11 | 1.11 | 0.8 | 0.79 | 0.72 | 0.52 | 0.83 | 1.4 | 1.31 | 1.86 | 1.12 | 1.85 |
| 21822 | 61205072 | 1 | 06/19/2025 | 0.74 | 0.79 | 0.66 | 0.5 | 0.49 | 0.54 | 0.7 | 1.04 | 0.74 | 1.19 | 1.12 | 1.48 |
| 21822 | 61205072 | 1 | 06/20/2025 | 1.09 | 0.74 | 0.91 | 0.83 | 0.64 | 0.65 | 0.92 | 1.15 | 0.81 | 0.94 | 1.03 | 1.21 |
| 21822 | 61205072 | 1 | 06/21/2025 | 1.35 | 0.84 | 1 | 0.74 | 0.68 | 0.87 | 1.02 | 1.49 | 1.18 | 1.01 | 1.33 | 1.94 |
| 21822 | 61205072 | 1 | 06/22/2025 | 0.84 | 0.86 | 1.04 | 0.64 | 0.58 | 0.47 | 0.93 | 1.32 | 1.14 | 0.96 | 1.15 | 1.61 |
| 21822 | 61205072 | 1 | 06/23/2025 | 0.99 | 0.81 | 0.59 | 0.49 | 0.76 | 0.74 | 0.92 | 1.06 | 1.19 | 2.13 | 2.01 | 1.91 |
| 21822 | 61205072 | 1 | 06/24/2025 | 1.41 | 1.59 | 0.91 | 0.67 | 0.8 | 0.51 | 0.79 | 1.7 | 1.33 | 1.33 | 2 | 2.85 |
| 21822 | 61205072 | 1 | 06/25/2025 | 1.33 | 0.99 | 1 | 1.44 | 1.93 | 1.27 | 0.99 | 1.34 | 1.51 | 1.91 | 1.6 | 1.83 |
| 21822 | 61205072 | 1 | 06/26/2025 | 1.55 | 1.91 | 0.96 | 1.75 | 2.33 | 1.88 | 1.98 | 2.32 | 2.07 | 2.94 | 2.59 | 2.28 |
| 21822 | 61205072 | 1 | 06/27/2025 | 1.78 | 1.98 | 1.76 | 1.1 | 2.1 | 1.41 | 1.64 | 1.61 | 1.66 | 1.65 | 2.09 | 2.43 |
| 21822 | 61205072 | 1 | 06/28/2025 | 0.77 | 0.84 | 0.64 | 0.71 | 0.69 | 0.85 | 1.04 | 1.34 | 1.38 | 1.14 | 0.98 | 1.24 |
| 21822 | 61205072 | 1 | 06/29/2025 | 0.82 | 0.6 | 0.54 | 0.49 | 0.49 | 0.68 | 1.05 | 1.21 | 1.15 | 0.99 | 1.96 | 2.13 |

… (11,427 more rows and more columns in the original file)

## cis\_extract\_2026-05-11.xlsx

[Open the file](inputs/cis_extract_2026-05-11.xlsx) · Excel workbook, 24 KB

**Sheet: Service Points**

| Wood River Valley PPD - CIS extract for load research, run 05/11/2026 by N. Berry - service points |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Service Point | Account No | Customer Name | Service Address / Legal | Town | Business Type | Connected HP | Rate Code (present) |
| 3100255 | 4018032315 | Kroger, Marlene | SW/4 14-9N-11W | Shelton | Irrigation well / pivot | 132 | 310 |
| 3103079 | 4014465644 | Capital Trailer Works | 4521 S Gunbarrel Rd | Grand Island | Truck trailers |   | 400 |
| 3103714 | 4019822037 | Kunze, Jolene | SW/4 31-11N-10W | Alda | Irrigation well / pivot | 34 | 310 |
| 3104777 | 4010072712 | Riverside Event Barn | 411 N Webb Rd | Grand Island | Event venue |   | 215 |
| 3105381 | 4014419498 | Goering, Doug | 2183 S Capital Ave | Alda | Residence |   | 100 |
| 3106826 | 4018141536 | Paustian, Bret | NW/4 3-12N-12W | Shelton | Irrigation well / pivot | 145 | 320 |
| 3107816 | 4019937267 | Platte Valley Alfalfa Mills | 4015 N Sky Park Rd | Shelton | Alfalfa dehydration |   | 400 |
| 3108172 | 4018646213 | Ewoldt, Kathy | 4132 W Chapman Rd | Alda | Residence |   | 100 |
| 3110437 | 4019326646 | Ewoldt, Doug | NW/4 17-12N-9W | Shelton | Irrigation well / pivot | 83 | 310 |
| 3111767 | 4011586470 | Midway Auto Glass | 842 E Hwy 34 | Chapman | Auto glass |   | 210 |
| 3112805 | 4011250843 | Boltz, Alan | SE/4 24-12N-9W | Cairo | Irrigation well / pivot | 31 | 310 |
| 3114478 | 4016232211 | Poland, Kathy | NE/4 19-12N-10W | Shelton | Irrigation well / pivot | 34 | 320 |
| 3114570 | 4014790354 | Lukasiewicz, Kathy | NW/4 12-12N-11W | Doniphan | Irrigation well / pivot | 34 | 310 |
| 3116512 | 4012279109 | Stueven, Gerald | SW/4 3-10N-12W | Cairo | Irrigation well / pivot | 32 | 310 |
| 3116695 | 4017584006 | Schroeder, Neil | NE/4 32-9N-9W | Shelton | Irrigation well / pivot | 89 | 320 |
| 3116868 | 4015381154 | Wegner, Jolene | 4181 E Airport Rd | Doniphan | Residence |   | 100 |
| 3118408 | 4010450904 | Wood River Schools - HS | 3404 N Webb Rd | Grand Island | School |   | 215 |
| 3118565 | 4016902149 | Bockmann, Jolene | NE/4 35-9N-12W | Alda | Irrigation well / pivot | 34 | 310 |
| 3118942 | 4019548191 | Cairo Parts &amp; Repair | 3836 S Locust St | Grand Island | Auto repair |   | 210 |
| 3121949 | 4010053801 | Wissing, Tami | 4512 W Capital Ave | St. Libory | Residence |   | 100 |
| 3123304 | 4015620019 | Kunze, Curt | SW/4 15-12N-11W | Cairo | Irrigation well / pivot | 65 | 310 |
| 3128681 | 4010469386 | Bockmann, Gerald | 4656 N Chapman Rd | Chapman | Residence |   | 100 |
| 3129385 | 4013165894 | Hostetler, Kathy | 1077 W Burmood Rd | Grand Island | Residence |   | 100 |
| 3129884 | 4013906310 | Poland Farms Inc | NE/4 12-9N-12W | Phillips | Irrigation well / pivot | 61 | 310 |
| 3130100 | 4015113319 | Dibbern, Curt | 4231 S Airport Rd | Phillips | Residence |   | 210 |
| 3130214 | 4016734017 | Schroeder, Alan | 400 S Chapman Rd | Chapman | Residence |   | 100 |
| 3130544 | 4014080057 | Janzen Land &amp; Cattle | SE/4 34-11N-10W | Chapman | Irrigation well / pivot | 34 | 310 |
| 3130624 | 4014161801 | Stelk Family Trust | NE/4 9-11N-9W | Cairo | Irrigation well / pivot | 159 | 310 |
| 3131789 | 4016887525 | Reher, Arlen | SW/4 22-9N-10W | St. Libory | Irrigation well / pivot | 76 | 320 |
| 3132183 | 4017578035 | Reher, Ron | 1131 N Stolley Park Rd | St. Libory | Residence |   | 100 |
| 3132385 | 4017892740 | Faith Regional Assisted Living | 3163 S Locust St | Cairo | Assisted living |   | 215 |
| 3133467 | 4018224777 | Overland Seed Conditioning | 1344 W Wood River Rd | Phillips | Seed processing |   | 400 |
| 3133625 | 4011376889 | Goering, Keith | 4737 S Wildwood Dr | Cairo | Residence |   | 100 |
| 3134933 | 4018560053 | Obermiller Bros | SW/4 34-9N-10W | Dannebrog | Irrigation well / pivot | 70 | 310 |
| 3135113 | 4017983067 | Dibbern, Bret | 4686 E Burmood Rd | Chapman | Residence |   | 100 |
| 3135345 | 4014139890 | Bockmann, Ron | NW/4 24-10N-10W | St. Libory | Irrigation well / pivot | 180 | 310 |
| 3140693 | 4019863430 | Hall County Cold Storage | 865 N Webb Rd | Chapman | Refrigerated warehouse |   | 215 |
| 3141241 | 4011969070 | Rauert Family Trust | NW/4 32-12N-12W | Shelton | Irrigation well / pivot | 144 | 320 |
| 3141252 | 4017334422 | Poland, Alan | SW/4 6-10N-10W | Shelton | Irrigation well / pivot | 34 | 320 |
| 3141545 | 4010113247 | Merrick Renewable Fuels LLC | 4469 W Wood River Rd | Wood River | Fuel ethanol |   | 400 |
| 3149399 | 4015794729 | Harders Land &amp; Cattle | SW/4 32-10N-11W | St. Libory | Irrigation well / pivot | 89 | 310 |
| 3149515 | 4012733013 | Sahling, Kathy | NE/4 4-10N-12W | Phillips | Irrigation well / pivot | 133 | 320 |
| 3149604 | 4012692638 | Poland, Sheila | 614 E Capital Ave | Grand Island | Residence |   | 100 |
| 3154357 | 4016790235 | Shelton Co-op C-Store | 4088 W Hwy 30 | Doniphan | Convenience store |   | 210 |
| 3157123 | 4011613289 | Boltz, Keith | 3657 E Chapman Rd | Grand Island | Residence |   | 100 |
| 3157398 | 4011563130 | Ummel Farms Inc | SW/4 29-12N-10W | Cairo | Irrigation well / pivot | 72 | 320 |
| 3160707 | 4017989436 | Stolley Park Lanes | 709 N Webb Rd | Wood River | Bowling center |   | 400 |
| 3162095 | 4010140892 | Central Ice &amp; Cold | 2076 S Gunbarrel Rd | Grand Island | Refrigerated warehouse |   | 400 |
| 3163645 | 4016032400 | Husker Highway RV &amp; Marine | 3275 N Webb Rd | Dannebrog | RV dealer |   | 215 |
| 3165499 | 4012644985 | Lockridge Irrigation Systems Mfg | 1580 N Sky Park Rd | Doniphan | Irrigation machinery |   | 400 |
| 3165657 | 4012532824 | Third City Upholstery | 1357 N Webb Rd | Doniphan | Furniture repair |   | 210 |
| 3166472 | 4017305701 | Prairie Sky Dental | 3166 N Webb Rd | Chapman | Dental office |   | 210 |
| 3167940 | 4013092747 | Kroger, Connie | NW/4 23-12N-9W | Cairo | Irrigation well / pivot | 143 | 310 |
| 3168279 | 4010180532 | Doniphan Cafe | 1312 S Locust St | Doniphan | Restaurant |   | 210 |
| 3169478 | 4019618531 | Northgate Grocery | 201 N Webb Rd | Wood River | Grocery |   | 215 |
| 3170733 | 4016411260 | Hostetler, Deb | 4766 S Airport Rd | St. Libory | Residence |   | 100 |
| 3171218 | 4018477847 | Platte Bend Veterinary Clinic | 3716 W Hwy 30 | Cairo | Veterinary |   | 210 |
| 3171587 | 4017696042 | Placke, Lori | 1291 S Chapman Rd | Doniphan | Residence |   | 100 |

… (11 more rows in the original file)

**Sheet: Rate History**

| Wood River Valley PPD - CIS extract for load research, run 05/11/2026 by N. Berry - rate changes |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Seq | Service Point | Effective | Old Code | New Code | Entered | User | Reason |
| 40125 | 3135113 | 2006-02-03 |   | R1 | 2006-02-04 13:31 | CONV | CIS conversion |
| 40130 | 3187154 | 2006-05-17 |   | R1 | 2006-05-22 08:31 | CONV | CIS conversion |
| 40131 | 3168279 | 2006-06-24 |   | GS1 | 2006-06-29 12:53 | CONV | CIS conversion |
| 40133 | 3110437 | 2006-11-05 |   | IR1 | 2006-11-05 15:16 | CONV | CIS conversion |
| 40134 | 3179066 | 2006-11-06 |   | IR1 | 2006-11-08 10:09 | CONV | CIS conversion |
| 40138 | 3100255 | 2008-05-05 |   | IR1 | 2008-05-10 08:13 | CONV | CIS conversion |
| 40145 | 3187394 | 2008-07-17 |   | GS1 | 2008-07-17 13:49 | CONV | CIS conversion |
| 40148 | 3111767 | 2008-08-09 |   | GS1 | 2008-08-10 16:06 | CONV | CIS conversion |
| 40151 | 3118565 | 2009-06-27 |   | IR1 | 2009-06-27 10:17 | CONV | CIS conversion |
| 40158 | 3130544 | 2009-09-04 |   | IR1 | 2009-09-04 13:50 | CONV | CIS conversion |
| 40163 | 3107816 | 2009-09-18 |   | LP1 | 2009-09-18 10:37 | CONV | CIS conversion |
| 40168 | 3171218 | 2009-10-03 |   | GS1 | 2009-10-08 16:42 | CONV | CIS conversion |
| 40174 | 3141252 | 2009-10-16 |   | IRC1 | 2009-10-18 12:51 | CONV | CIS conversion |
| 40178 | 3103079 | 2009-10-20 |   | LP1 | 2009-10-23 11:20 | CONV | CIS conversion |
| 40181 | 3170733 | 2009-10-23 |   | R1 | 2009-10-27 16:57 | CONV | CIS conversion |
| 40185 | 3128681 | 2010-03-24 |   | R1 | 2010-03-26 16:56 | CONV | CIS conversion |
| 40189 | 3157123 | 2010-05-22 |   | R1 | 2010-05-24 10:41 | CONV | CIS conversion |
| 40193 | 3118942 | 2010-09-08 |   | GS1 | 2010-09-11 15:44 | CONV | CIS conversion |
| 40195 | 3118408 | 2010-11-02 |   | GSD1 | 2010-11-03 13:04 | CONV | CIS conversion |
| 40201 | 3132183 | 2010-11-23 |   | R1 | 2010-11-27 12:16 | CONV | CIS conversion |
| 40205 | 3177852 | 2011-02-13 |   | R1 | 2011-02-15 08:45 | CONV | CIS conversion |
| 40209 | 3149604 | 2011-03-04 |   | R1 | 2011-03-05 14:25 | CONV | CIS conversion |
| 40215 | 3188031 | 2011-05-18 |   | GSD1 | 2011-05-18 11:43 | CONV | CIS conversion |
| 40222 | 3129884 | 2012-07-12 |   | IR1 | 2012-07-13 13:27 | CONV | CIS conversion |
| 40229 | 3130214 | 2012-07-16 |   | R1 | 2012-07-18 10:22 | CONV | CIS conversion |
| 40237 | 3182010 | 2013-03-23 |   | R1 | 2013-03-28 08:18 | CONV | CIS conversion |
| 40242 | 3172116 | 2013-07-02 |   | R1 | 2013-07-04 08:12 | CONV | CIS conversion |
| 40247 | 3163645 | 2013-07-22 |   | GSD1 | 2013-07-25 11:01 | CONV | CIS conversion |
| 40254 | 3141241 | 2014-08-20 |   | IRC1 | 2014-08-22 09:12 | cdahl | Rate review |
| 40259 | 3106826 | 2014-09-04 |   | IRC1 | 2014-09-05 12:50 | nberry | Rate review |
| 40264 | 3116868 | 2014-09-12 |   | R1 | 2014-09-12 09:38 | nberry | New service |
| 40268 | 3178371 | 2014-10-02 |   | GSD1 | 2014-10-07 09:21 | tmoss | Rate review |
| 40270 | 3186764 | 2014-11-08 |   | IR1 | 2014-11-09 08:30 | nberry | Rate review |
| 40275 | 3189758 | 2014-11-14 |   | LP1 | 2014-11-18 10:26 | cdahl | Rate review |
| 40281 | 3149515 | 2015-02-06 |   | IRC1 | 2015-02-11 09:00 | tmoss | New service |
| 40287 | 3169478 | 2015-02-26 |   | GSD1 | 2015-02-28 16:02 | nberry | New service |
| 40289 | 3157398 | 2016-01-23 |   | IR1 | 2016-01-23 12:49 | tmoss | Rate review |
| 40296 | 3103714 | 2016-10-20 |   | IR1 | 2016-10-21 10:49 | nberry | New service |
| 40301 | 3140693 | 2017-01-23 |   | GSD1 | 2017-01-26 13:10 | cdahl | Rate review |
| 40302 | 3134933 | 2017-08-16 |   | IR1 | 2017-08-16 14:31 | cdahl | Rate review |
| 40307 | 3108172 | 2017-09-12 |   | R1 | 2017-09-14 11:46 | tmoss | Rate review |
| 40313 | 3129385 | 2018-01-06 |   | R1 | 2018-01-09 14:37 | cdahl | Rate review |
| 40321 | 3173085 | 2018-04-17 |   | LP1 | 2018-04-22 15:57 | tmoss | New service |
| 40323 | 3160707 | 2018-08-03 |   | GSD1 | 2018-08-05 13:11 | tmoss | New service |
| 40324 | 3149399 | 2018-10-06 |   | IRC1 | 2018-10-06 13:22 | tmoss | New service |
| 40327 | 3104777 | 2019-01-08 |   | GSD1 | 2019-01-13 16:25 | tmoss | New service |
| 40334 | 3123304 | 2019-01-19 |   | IR1 | 2019-01-19 09:31 | cdahl | Rate review |
| 40338 | 3167940 | 2019-04-05 |   | IR1 | 2019-04-08 12:09 | nberry | Rate review |
| 40343 | 3116512 | 2019-06-24 |   | IR1 | 2019-06-29 12:11 | cdahl | New service |
| 40345 | 3121949 | 2019-08-18 |   | R1 | 2019-08-18 10:11 | cdahl | New service |
| 40350 | 3131789 | 2020-02-18 |   | IRC1 | 2020-02-23 14:03 | nberry | New service |
| 40355 | 3141545 | 2020-04-22 |   | LP1 | 2020-04-23 13:24 | cdahl | Rate review |
| 40358 | 3130624 | 2020-12-05 |   | IR1 | 2020-12-06 08:44 | cdahl | Rate review |
| 40365 | 3165657 | 2021-01-08 |   | GS1 | 2021-01-09 11:00 | cdahl | New service |
| 40373 | 3135345 | 2021-01-15 |   | IR1 | 2021-01-19 16:33 | tmoss | New service |
| 40381 | 3133467 | 2021-02-20 |   | LP1 | 2021-02-21 09:47 | cdahl | Rate review |
| 40385 | 3154357 | 2021-07-24 |   | GS1 | 2021-07-29 11:05 | cdahl | Rate review |
| 40389 | 3112805 | 2021-08-25 |   | IR1 | 2021-08-28 08:35 | nberry | New service |

… (87 more rows in the original file)

**Sheet: Rate Codes**

| Wood River Valley PPD - CIS extract for load research, run 05/11/2026 by N. Berry - rate codes |   |   |   |
|---|---|---|---|
| Code to 06/30/2025 | Code from 07/01/2025 | Schedule | Reporting Class |
| R1 | 100 | Residential Service | Residential |
| GS1 | 210 | General Service - Non-Demand | General Service |
| GSD1 | 215 | General Service - Demand | General Service |
| IR1 | 310 | Irrigation - Firm | Irrigation Firm |
| IRC1 | 320 | Irrigation - Load Control Rider | Irrigation Interruptible |
| LP1 | 400 | Large Power Service | Large Power |

**Sheet: Meter History**

| Wood River Valley PPD - CIS extract for load research, run 05/11/2026 by N. Berry - meter sets |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Service Point | Meter No | MV-90 Recorder | Set | Removed | Multiplier | Set Entered | Remarks |
| 3100255 | 74432371 |   | 2018-09-10 08:20 |   | 80 | 2018-09-11 09:20 |   |
| 3103079 | 88101044 | R634A | 2021-09-06 09:50 |   | 1200 | 2021-09-07 10:50 | VT 60:1 incl. in mult |
| 3103714 | 74474695 |   | 2012-04-05 14:10 |   | 1 | 2012-04-06 15:10 |   |
| 3104777 | 74441549 |   | 2020-03-05 14:00 |   | 80 | 2020-03-06 15:00 |   |
| 3105381 | 61243176 |   | 2015-05-24 11:30 |   | 1 | 2015-05-25 12:30 |   |
| 3106826 | 74483220 |   | 2014-09-05 12:10 |   | 80 | 2014-09-06 13:10 |   |
| 3107816 | 88107873 | R832C | 2024-03-09 08:10 |   | 1200 | 2024-03-10 09:10 | VT 60:1 incl. in mult |
| 3108172 | 61358255 |   | 2015-04-06 09:50 | 2025-08-15 13:20 | 1 | 2015-04-07 10:50 | house razed, service retired |
| 3110437 | 74430754 |   | 2013-09-11 11:20 | 2025-08-04 09:00 | 60 | 2013-09-12 12:20 | no comm since 8/1, removed |
| 3110437 | 74476902 |   | 2025-08-04 09:00 |   | 60 | 2025-08-04 16:48 | from stock, tested 8/1 |
| 3111767 | 74455071 |   | 2015-03-01 13:50 |   | 1 | 2015-03-02 14:50 |   |
| 3112805 | 74420528 |   | 2022-03-18 15:30 |   | 1 | 2022-03-19 16:30 |   |
| 3114478 | 74437164 |   | 2016-11-22 10:30 |   | 1 | 2016-11-23 11:30 |   |
| 3114570 | 74442260 |   | 2019-08-17 14:10 |   | 1 | 2019-08-18 15:10 |   |
| 3116512 | 74487185 |   | 2017-08-18 14:50 |   | 1 | 2017-08-19 15:50 |   |
| 3116695 | 74446284 |   | 2013-09-17 14:10 |   | 40 | 2013-09-18 15:10 |   |
| 3116868 | 61204596 |   | 2015-08-01 15:50 |   | 1 | 2015-08-02 16:50 |   |
| 3118408 | 74439148 |   | 2014-10-10 11:10 |   | 40 | 2014-10-11 12:10 |   |
| 3118565 | 74443161 |   | 2020-07-04 08:00 |   | 1 | 2020-07-05 09:00 |   |
| 3118942 | 74459002 |   | 2019-06-27 15:30 |   | 1 | 2019-06-28 16:30 |   |
| 3121949 | 61257806 |   | 2020-05-11 14:40 | 2025-08-12 13:00 | 1 | 2020-05-12 15:40 | dead display |
| 3121949 | 61205072 |   | 2025-08-12 13:00 |   | 1 | 2025-08-13 08:10 | from stock |
| 3123304 | 74459332 |   | 2018-04-08 13:10 |   | 60 | 2018-04-09 14:10 |   |
| 3128681 | 61266784 |   | 2014-04-25 12:00 |   | 1 | 2014-04-26 13:00 |   |
| 3129385 | 61205072 |   | 2013-07-17 15:40 | 2025-07-15 10:40 | 1 | 2013-07-18 16:40 | periodic exchange |
| 3129385 | 61257651 |   | 2025-07-15 10:40 |   | 1 | 2025-07-15 16:22 | periodic exchange |
| 3129884 | 74476902 |   | 2014-07-17 14:50 | 2025-07-30 10:40 | 40 | 2014-07-18 15:50 | CTs to 400:5 with exchange |
| 3129884 | 74439175 |   | 2025-07-30 10:40 |   | 80 | 2025-07-30 17:05 | CTs to 400:5 with exchange |
| 3130100 | 61253546 |   | 2013-03-11 11:50 |   | 1 | 2013-03-12 12:50 |   |
| 3130214 | 61303308 |   | 2022-07-25 14:40 |   | 1 | 2022-07-26 15:40 |   |
| 3130544 | 74417904 |   | 2017-07-09 12:00 |   | 1 | 2017-07-10 13:00 |   |
| 3130624 | 74469713 |   | 2025-05-20 11:30 |   | 80 | 2025-05-21 12:30 | new panel 5/20 |
| 3131789 | 74458909 |   | 2012-11-03 15:40 |   | 40 | 2012-11-04 16:40 |   |
| 3132183 | 61245938 |   | 2023-10-03 08:00 |   | 1 | 2023-10-04 09:00 |   |
| 3132385 | 74421060 |   | 2013-04-06 08:20 |   | 60 | 2013-04-07 09:20 |   |
| 3133467 | 88107832 | R833C | 2014-06-05 08:00 |   | 600 | 2014-06-06 09:00 | VT 60:1 incl. in mult |
| 3133625 | 61256626 |   | 2024-06-08 12:10 |   | 1 | 2024-06-09 13:10 |   |
| 3134933 | 74450611 |   | 2014-03-16 08:30 |   | 40 | 2014-03-17 09:30 |   |
| 3135113 | 61285813 |   | 2014-06-21 11:40 |   | 1 | 2014-06-22 12:40 |   |
| 3135345 | 74464130 |   | 2013-05-01 08:50 |   | 120 | 2013-05-02 09:50 |   |
| 3140693 | 74424884 |   | 2013-09-27 12:10 |   | 60 | 2013-09-28 13:10 |   |
| 3141241 | 74482255 |   | 2016-08-11 10:50 |   | 120 | 2016-08-12 11:50 |   |
| 3141252 | 74465891 |   | 2012-03-06 11:40 |   | 1 | 2012-03-07 12:40 |   |
| 3141545 | 88108843 | R430C | 2015-11-25 12:00 |   | 4800 | 2015-11-26 13:00 | VT 60:1 incl. in mult |
| 3149399 | 74415138 |   | 2021-09-17 13:10 |   | 60 | 2021-09-18 14:10 |   |
| 3149515 | 74463126 |   | 2017-05-21 14:00 |   | 120 | 2017-05-22 15:00 |   |
| 3149604 | 61290145 |   | 2020-08-10 14:30 |   | 1 | 2020-08-11 15:30 |   |
| 3154357 | 74418879 |   | 2022-10-08 10:20 |   | 1 | 2022-10-09 11:20 |   |
| 3157123 | 61329400 |   | 2014-06-07 11:20 |   | 1 | 2014-06-08 12:20 |   |
| 3157398 | 74428268 |   | 2012-05-03 10:50 |   | 60 | 2012-05-04 11:50 |   |
| 3160707 | 74471022 |   | 2020-09-13 08:50 |   | 80 | 2020-09-14 09:50 |   |
| 3162095 | 88100845 | R835A | 2016-04-20 11:30 |   | 600 | 2016-04-21 12:30 | VT 60:1 incl. in mult |
| 3163645 | 74478817 |   | 2019-09-21 11:50 |   | 60 | 2019-09-22 12:50 |   |
| 3165499 | 88104893 | R831A | 2024-09-22 15:10 |   | 2400 | 2024-09-23 16:10 | VT 60:1 incl. in mult |
| 3165657 | 74469242 |   | 2012-05-27 10:40 |   | 1 | 2012-05-28 11:40 |   |
| 3166472 | 74487777 |   | 2020-04-05 13:10 |   | 1 | 2020-04-06 14:10 |   |
| 3167940 | 74481806 |   | 2018-03-20 10:10 |   | 80 | 2018-03-21 11:10 |   |
| 3168279 | 74452458 |   | 2017-05-05 12:20 |   | 1 | 2017-05-06 13:20 |   |

… (15 more rows in the original file)

**Sheet: Equipment Changes**

| Wood River Valley PPD - CIS extract for load research, run 05/11/2026 by N. Berry - equipment change log |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Seq | Service Point | Meter No | Field | Old | New | Effective | Entered | User | Remarks |
| 9021 | 3141545 | 88108843 | COMM\_MODULE | MODEM-14 | CELL-07 | 2025-06-11 09:00 | 2025-06-12 08:45 | jrichards | phone line retired |
| 9025 | 3135345 | 74464130 | CT\_RATIO | 200:5 | 400:5 | 2025-06-24 10:00 | 2025-06-25 08:20 | dkoch | CTs replaced, motor upsize |
| 9029 | 3135345 | 74464130 | MULT | 40 | 80 | 2025-06-24 10:00 | 2025-06-25 08:20 | dkoch | CTs replaced, motor upsize |
| 9033 | 3141252 | 74465891 | LC\_SWITCH | SW-20418 | SW-31177 | 2025-07-02 13:00 | 2025-07-03 09:30 | dkoch | switch chattering |
| 9037 | 3178371 | 74448192 | CT\_RATIO | 200:5 | 300:5 | 2025-08-12 14:00 | 2025-08-13 08:05 | dkoch | CTs replaced, service upgrade |
| 9041 | 3178371 | 74448192 | MULT | 40 | 60 | 2025-08-12 14:00 | 2025-08-13 08:05 | dkoch | CTs replaced, service upgrade |
| 9045 | 3168279 | 74452458 | COMM\_MODULE | CM-88120 | CM-90355 | 2025-09-16 11:00 | 2025-09-16 15:10 | dkoch | weak signal |
| 9049 | 3100255 | 74432371 | LC\_SWITCH |   | SW-31190 | 2025-10-14 10:00 | 2025-10-14 16:00 | dkoch | prewire for 2026 rider |
| 9053 | 3130624 | 74469713 | CT\_RATIO | 200:5 | 400:5 | 2025-05-20 11:30 | 2025-10-28 09:15 | jrichards | Field check found 400:5 CTs on new panel, card said 200:5. Wrong since set. |
| 9057 | 3130624 | 74469713 | MULT | 40 | 80 | 2025-05-20 11:30 | 2025-10-28 09:15 | jrichards | see above |
| 9061 | 3135345 | 74464130 | CT\_RATIO | 400:5 | 600:5 | 2025-06-24 10:00 | 2025-11-12 10:50 | jrichards | CTs hung 6/24 are 600:5 per nameplate photo |
| 9065 | 3135345 | 74464130 | MULT | 80 | 120 | 2025-06-24 10:00 | 2025-11-12 10:50 | jrichards | CTs hung 6/24 are 600:5 per nameplate photo |

## data\_sharing\_terms\_2026-014.pdf

[Open the file](inputs/data_sharing_terms_2026-014.pdf) · PDF, 3 KB

```
Wood River Valley Public Power District
2116 West Old Potash Highway, Grand Island, Nebraska
Data Sharing Terms No. 2026-014
Load research data, cost-of-service study
1. Parties and purpose
Wood River Valley Public Power District (the District) will give load research data to Tallgrass Utility
Economics (the Consultant) for the 2026 cost-of-service study and the rate design that follows from it.
No other use is allowed.
2. Term
1 March 2026 to 31 December 2028. The Consultant will delete all copies within 60 days after the term
ends.
3. What may not leave the District
3.1 No file given to the Consultant will contain a customer name, service address or legal description,
account number, service point number, meter or recorder number, or load control switch number. This
covers notes, remarks and working tables as well as finished ones.
3.2 The load research sample number (LR-xxx) is the agreed way to refer to a metered service.
3.3 Where a sample stratum has fewer than five customers in the frame, the business type and the
town of its points will not be given.
3.4 The list that ties sample numbers to services stays with the District. The District will look up a
service for the Consultant on request.
4. Exceptions
An exception to Section 3 must be in writing from the District Records Officer before the file is sent.
5. Care of the data
The Consultant will keep the data on encrypted storage, limit it to named staff, and tell the District within
two business days of any loss or improper access. Published tables will not show a class or group in
which one customer can be picked out.
6. Corrections
The District may reissue data when readings or records are corrected. The Consultant will state in any
report the date of the data it used.
7. Contacts
District: Sara Wheeler, Records Officer, swheeler@wrvppd.org. Consultant: Charlotte Hayes, Senior
Consultant.
For the District
For the Consultant
Sara Wheeler, Records Officer
James Wang, Managing Principal
Signed 26 February 2026
Signed 27 February 2026
```

## extract\_batch\_log.csv

[Open the file](inputs/extract_batch_log.csv) · CSV table, 2 KB

| BATCH\_ID | SYSTEM | TYPE | RUN\_DATETIME | FIRST\_DAY | LAST\_DAY | ROWS | CH1\_SUM\_AS\_STORED | DISPOSITION | COMMENT |
|---|---|---|---|---|---|---|---|---|---|
| 21812 | MV90 | MONTHLY | 2025-07-02 06:40 | 2025-05-31 | 2025-06-30 | 496 | 13899350.1 | POSTED |   |
| 21822 | AMI | MONTHLY | 2025-07-03 05:12 | 2025-06-01 | 2025-06-30 | 1890 | 73859.971 | POSTED |   |
| 21847 | MV90 | MONTHLY | 2025-08-04 06:41 | 2025-07-01 | 2025-07-31 | 496 | 14326720.3 | POSTED |   |
| 21860 | AMI | MONTHLY | 2025-08-05 05:10 | 2025-07-01 | 2025-07-31 | 1955 | 170224.113 | POSTED |   |
| 21899 | MV90 | MONTHLY | 2025-09-02 06:40 | 2025-08-01 | 2025-08-31 | 496 | 13996963.1 | POSTED |   |
| 21903 | AMI | MONTHLY | 2025-09-03 05:11 | 2025-08-01 | 2025-08-31 | 1939 | 164274.674 | POSTED |   |
| 21933 | AMI | CORRECTION | 2025-09-30 13:44 | 2025-08-05 | 2025-08-07 | 18 | 2963.908 | POSTED | Cairo collector outage 8/5-8/7, registers re-interrogated |
| 21969 | MV90 | MONTHLY | 2025-10-02 06:40 | 2025-09-01 | 2025-09-30 | 480 | 13479497.3 | POSTED |   |
| 21994 | AMI | MONTHLY | 2025-10-03 05:12 | 2025-09-01 | 2025-09-30 | 1860 | 81906.633 | POSTED |   |
| 22018 | AMI | CORRECTION | 2025-10-22 10:26 | 2025-07-22 | 2025-07-24 | 12 | 408.767 | POSTED | register reads replace estimates 7/22-7/24 |
| 22051 | AMI | CORRECTION | 2025-10-22 10:31 | 2025-09-01 | 2025-09-30 | 30 | 149.926 | POSTED | register failing, readings withdrawn |
| 22071 | MV90 | MONTHLY | 2025-11-03 06:40 | 2025-10-01 | 2025-10-31 | 496 | 13972946.6 | POSTED |   |
| 22095 | AMI | MONTHLY | 2025-11-04 05:14 | 2025-10-01 | 2025-10-31 | 1922 | 35091.168 | POSTED |   |
| 22099 | MV90 | CORRECTION | 2025-11-17 15:02 | 2025-09-02 | 2025-09-05 | 8 | 77764.8 | POSTED | probe read, modem down 9/2-9/5 |
| 22136 | MV90 | MONTHLY | 2025-12-02 06:42 | 2025-11-01 | 2025-11-30 | 480 | 13089620.3 | POSTED |   |
| 22168 | AMI | MONTHLY | 2025-12-03 05:10 | 2025-11-01 | 2025-11-30 | 1860 | 34366.071 | POSTED |   |

## interim\_letter\_2025-10-15.pdf

[Open the file](inputs/interim_letter_2025-10-15.pdf) · PDF, 3 KB

```
Wood River Valley Public Power District
2116 West Old Potash Highway, Grand Island, Nebraska
15 October 2025
James Wang
Tallgrass Utility Economics
Lincoln, Nebraska
Interim class loads, 2025 summer peak
Dear James,
You asked for an early look at class loads from the new load research sample ahead of the
cost-of-service work. The table gives the load of each class in the hour of the 2025 system peak, 23
July 2025, hour ending 17 prevailing time. System load in that hour was 941.9 MW.
Reporting class
Load in peak hour, MW
Residential
161.8
General Service
194.8
Irrigation Firm
195.9
Irrigation Interruptible
158.8
Large Power
40.4
Sum of classes
751.7
Loads are expanded from the sample to all customers in the frame, at the customer meter, before
losses. Classes follow the rate each customer was on in that hour. The figures were run this morning
on our records as they stand today. They are interim, and some summer readings are still being worked
by Metering.
We expect to give you the full data set in the spring.
Sincerely,
Gary Davis
Rates Manager
gdavis@wrvppd.org
cc: Winona Kim, Load Research; Juan Richards, Metering Engineering
```

## interval\_data\_layouts\_rev6.docx

[Open the file](inputs/interval_data_layouts_rev6.docx) · Word document, 38 KB

**WOOD RIVER VALLEY PUBLIC POWER DISTRICT**

#### Interval data and extract layouts

Metering Engineering, J. Richards (jrichards@wrvppd.org)

Rev. 6, 4 May 2026

Covers the files kept in the load research archive for 1 June to 30 November 2025.

##### 1. AMI hourly archive (ami_hourly_archive_2025.csv)

One line per batch, meter, channel and day. Lines are added as each batch is exported from the meter data system and are never changed afterward. If a meter, channel and day appears in a later batch, the later line replaces the earlier one for the whole day.

| **Column**     | **Content**                                                                                                                                                                                                                                     |
|----------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **BATCH_ID**   | Export batch, see extract_batch_log.csv                                                                                                                                                                                                         |
| **METER_NO**   | Number on the nameplate. Meters go back to stock, are tested and are set again elsewhere.                                                                                                                                                       |
| **CH**         | 1 = kWh delivered to the customer. 2 = kWh received from the customer (net metered services only).                                                                                                                                              |
| **READ_DATE**  | Local calendar day                                                                                                                                                                                                                              |
| **H01 to H25** | Register advance in each hour of the day, counted from local midnight in the order the hours happened. Most days use 24. The March change day uses 23 and the November change day uses 25. Values are in register units, before the multiplier. |
| **STATUS**     | One character per hour used, same order                                                                                                                                                                                                         |

| **Status** | **Meaning**                                                                                           |
|------------|-------------------------------------------------------------------------------------------------------|
| **A**      | Actual                                                                                                |
| **E**      | Estimated by the meter data system                                                                    |
| **M**      | Missing                                                                                               |
| **X**      | Withdrawn. Value is kept for the file but the reading is not to be relied on.                         |
| **P**      | Meter was set or removed during the hour. Value covers the part of the hour the meter was in service. |
| **.**      | Meter not in service that hour                                                                        |

##### 2. MV-90 archive (mv90_15min_archive_2025.csv)

Large Power services. One line per batch, recorder, channel and day, with the same rule for later batches. Recorder numbers are in Meter History.

| **Column**         | **Content**                                                                                                    |
|--------------------|----------------------------------------------------------------------------------------------------------------|
| **CH**             | 1 = kWh delivered. 2 = kVARh, lagging.                                                                         |
| **READ_DATE**      | Recorder day                                                                                                   |
| **K0015 to K2400** | Quantity in each 15 minutes, named for the end of the interval. Transformer ratios are already in the numbers. |
| **STATUS**         | A when all 96 are actual. Otherwise 96 characters, same letters as above.                                      |

Recorders run on Central Standard Time all year. They are not moved for daylight time.

##### 3. Batch log (extract_batch_log.csv)

RUN_DATETIME is when the batch was exported and posted. CH1_SUM_AS_STORED is the plain sum of the channel 1 numbers in the batch as they sit in the file, all status codes included.

##### 4. System load (system_hourly_load_2025.csv)

Dispatch hourly average MW at the bulk delivery points, hour ending, prevailing time. The second pass through a repeated hour in November has an asterisk. Includes losses and the wholesale towns, so it runs well above the sum of the retail classes.

##### 5. Customer system extract (cis_extract_2026-05-11.xlsx)

Service Points and Meter History show each record as it stood on the day the extract was run. The customer system writes over old values. What was there before is in two logs: Rate History and Equipment Changes. Each log line has an effective date, which is when the change was true in the field or on the tariff, and an entered date, which is when it was keyed. When two rate lines for one service point have the same effective date, the one entered later governs.

The multiplier in Meter History applies to the AMI register units. For MV-90 services it is shown for the record only.

All tariff codes were renumbered on 1 July 2025. Rate Codes gives old and new. The renumbering did not move anyone to another schedule.

##### 6. Load control log (load_control_log_2025.csv)

Dispatch entries for the irrigation load control program, prevailing time. The program has four groups, A to D. ALL means all four. A line with status EXTENDED takes the place of the first line for that event.

## load\_control\_log\_2025.csv

[Open the file](inputs/load_control_log_2025.csv) · CSV table, 1 KB

| EVENT | CALLED | START | END | GROUPS | STATUS | LOGGED\_BY | REMARKS |
|---|---|---|---|---|---|---|---|
| LC25-01 | 06/26/2025 11:20 | 06/26/2025 17:00 | 06/26/2025 20:30 | A,B | COMPLETE | sdominguez |   |
| LC25-02 | 07/09/2025 10:55 | 07/09/2025 14:30 | 07/09/2025 18:30 | C,D | COMPLETE | mtrue |   |
| LC25-03 | 07/14/2025 11:05 | 07/14/2025 16:00 | 07/14/2025 20:00 | A,B | CANCELLED | sdominguez | storm cell over Cairo/Dannebrog, load fell off. No signal sent. |
| LC25-04 | 07/22/2025 10:40 | 07/22/2025 14:15 | 07/22/2025 18:15 | B | COMPLETE | rpohl |   |
| LC25-05 | 07/23/2025 10:15 | 07/23/2025 17:00 | 07/23/2025 19:30 | A,C | COMPLETE | sdominguez |   |
| LC25-05 | 07/23/2025 18:50 | 07/23/2025 17:00 | 07/23/2025 21:15 | A,C | EXTENDED | mtrue | same event, release moved 1930 to 2115 |
| LC25-06 | 07/24/2025 10:30 | 07/24/2025 15:00 | 07/24/2025 19:00 | D | COMPLETE | sdominguez |   |
| LC25-07 | 08/05/2025 11:00 | 08/05/2025 14:15 | 08/05/2025 18:15 | A,C | COMPLETE | rpohl |   |
| LC25-08 | 08/06/2025 10:20 | 08/06/2025 16:00 | 08/06/2025 20:00 | B,D | COMPLETE | sdominguez | CT at Alda sub hot, watch |
| LC25-09 | 08/19/2025 10:50 | 08/19/2025 15:30 | 08/19/2025 19:30 | ALL | COMPLETE | mtrue |   |
| LC25-10 | 09/03/2025 11:10 | 09/03/2025 16:00 | 09/03/2025 19:30 | A | COMPLETE | sdominguez |   |

## load\_research\_sample\_2025.xlsx

[Open the file](inputs/load_research_sample_2025.xlsx) · Excel workbook, 10 KB

**Sheet: Strata**

| 2025 Load Research Sample - strata and allocation (frame of January 2025) |   |   |   |   |   |
|---|---|---|---|---|---|
| Stratum | Class at selection | Size range | Customers in frame | Points selected | Taken with certainty |
| R-1 | Residential | under 11,000 kWh/yr | 41200 | 10 | N |
| R-2 | Residential | 11,000 kWh/yr and over | 22900 | 8 | N |
| G-1 | General Service | under 60,000 kWh/yr | 6350 | 8 | N |
| G-2 | General Service | 60,000 kWh/yr and over | 1480 | 8 | N |
| I-1 | Irrigation | under 35 connected hp | 3900 | 8 | N |
| I-2 | Irrigation | 35 to under 90 connected hp | 3450 | 8 | N |
| I-3 | Irrigation | 90 connected hp and over | 1310 | 8 | N |
| L-1 | Large Power | 3,000 kW billing demand and over | 3 | 3 | Y |
| L-2 | Large Power | all other Large Power | 37 | 5 | N |

**Sheet: Sample Points**

| 2025 Load Research Sample - points |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Sample No | Service Point | Stratum | Role | First day in sample | Entered | Last day in sample | Entered | Expansion weight | Note |
| LR-001 | 3105381 | R-1 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 4120 |   |
| LR-002 | 3170733 | R-1 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 4120 |   |
| LR-003 | 3157123 | R-1 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 4120 |   |
| LR-004 | 3149604 | R-1 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 4120 |   |
| LR-005 | 3171587 | R-1 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 4120 |   |
| LR-006 | 3121949 | R-1 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 4120 |   |
| LR-007 | 3177852 | R-1 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 4120 |   |
| LR-008 | 3130100 | R-1 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 4120 |   |
| LR-009 | 3187154 | R-1 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 4120 |   |
| LR-010 | 3128681 | R-1 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 4120 |   |
| LR-011 | 3132183 | R-2 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 2862.5 |   |
| LR-012 | 3135113 | R-2 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 2862.5 |   |
| LR-013 | 3129385 | R-2 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 2862.5 |   |
| LR-014 | 3172116 | R-2 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 2862.5 |   |
| LR-015 | 3116868 | R-2 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 2862.5 |   |
| LR-016 | 3108172 | R-2 | Primary | 2025-06-01 | 2025-05-21 15:30 | 2025-08-14 | 2025-08-18 09:05 | 2862.5 | Service retired |
| LR-017 | 3182010 | R-2 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 2862.5 |   |
| LR-018 | 3133625 | R-2 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 2862.5 |   |
| LR-019 | 3118942 | G-1 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 793.75 |   |
| LR-020 | 3171218 | G-1 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 793.75 |   |
| LR-021 | 3165657 | G-1 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 793.75 |   |
| LR-022 | 3168279 | G-1 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 793.75 |   |
| LR-023 | 3166472 | G-1 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 793.75 |   |
| LR-024 | 3154357 | G-1 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 793.75 |   |
| LR-025 | 3187394 | G-1 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 793.75 |   |
| LR-026 | 3111767 | G-1 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 793.75 |   |
| LR-027 | 3169478 | G-2 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 185 |   |
| LR-028 | 3132385 | G-2 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 185 |   |
| LR-029 | 3160707 | G-2 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 185 |   |
| LR-030 | 3178371 | G-2 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 185 |   |
| LR-031 | 3140693 | G-2 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 185 |   |
| LR-032 | 3188031 | G-2 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 185 |   |
| LR-033 | 3118408 | G-2 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 185 |   |
| LR-034 | 3163645 | G-2 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 185 |   |
| LR-035 | 3112805 | I-1 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 487.5 |   |
| LR-036 | 3114478 | I-1 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 487.5 |   |
| LR-037 | 3103714 | I-1 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 487.5 |   |
| LR-038 | 3179066 | I-1 | Primary | 2025-06-01 | 2025-05-21 15:30 | 2025-08-31 | 2025-10-20 10:15 | 487.5 | Owner withdrew, letter received 8/29 |
| LR-039 | 3116512 | I-1 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 487.5 |   |
| LR-040 | 3114570 | I-1 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 487.5 |   |
| LR-041 | 3141252 | I-1 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 487.5 |   |
| LR-042 | 3130544 | I-1 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 487.5 |   |
| LR-043 | 3123304 | I-2 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 431.25 |   |
| LR-044 | 3131789 | I-2 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 431.25 |   |
| LR-045 | 3129884 | I-2 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 431.25 |   |
| LR-046 | 3134933 | I-2 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 431.25 |   |
| LR-047 | 3157398 | I-2 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 431.25 |   |
| LR-048 | 3110437 | I-2 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 431.25 |   |
| LR-049 | 3149399 | I-2 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 431.25 |   |
| LR-050 | 3116695 | I-2 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 431.25 |   |
| LR-051 | 3149515 | I-3 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 163.75 |   |
| LR-052 | 3167940 | I-3 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 163.75 |   |
| LR-053 | 3130624 | I-3 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 163.75 |   |
| LR-054 | 3106826 | I-3 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 163.75 |   |
| LR-055 | 3186764 | I-3 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 163.75 |   |
| LR-056 | 3135345 | I-3 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 163.75 |   |
| LR-057 | 3141241 | I-3 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 163.75 |   |
| LR-058 | 3100255 | I-3 | Primary | 2025-06-01 | 2025-05-21 15:30 |   |   | 163.75 |   |

… (11 more rows in the original file)

**Sheet: Control Groups**

| 2025 Load Research Sample - points behind a load control switch |   |   |   |
|---|---|---|---|
| Sample No | Group | From | Through |
| LR-036 | A | 2025-06-01 |   |
| LR-041 | B | 2025-06-01 |   |
| LR-044 | C | 2025-06-01 |   |
| LR-047 | B | 2025-07-01 |   |
| LR-049 | B | 2025-06-01 | 2025-08-15 |
| LR-050 | A | 2025-06-01 |   |
| LR-051 | B | 2025-06-01 |   |
| LR-054 | A | 2025-06-01 |   |
| LR-055 | C | 2025-08-01 |   |
| LR-057 | C | 2025-06-01 |   |

## mv90\_15min\_archive\_2025.csv

[Open the file](inputs/mv90_15min_archive_2025.csv) · CSV table, 1.4 MB

| BATCH\_ID | RECORDER\_ID | CH | READ\_DATE | K0015 | K0030 | K0045 | K0100 | K0115 | K0130 | K0145 | K0200 | K0215 | K0230 | K0245 | K0300 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 21812 | R430C | 1 | 2025-05-31 | 1705 | 1694 | 1687 | 1638 | 1690 | 1718 | 1709 | 1725 | 1727 | 1711 | 1731 | 1719 |
| 21812 | R430C | 1 | 2025-06-01 | 1687 | 1675 | 1667 | 1657 | 1633 | 1642 | 1663 | 1691 | 1708 | 1760 | 1756 | 1736 |
| 21812 | R430C | 1 | 2025-06-02 | 1708 | 1692 | 1707 | 1749 | 1745 | 1713 | 1742 | 1694 | 1707 | 1694 | 1717 | 1696 |
| 21812 | R430C | 1 | 2025-06-03 | 1617 | 1645 | 1664 | 1729 | 1716 | 1738 | 1733 | 1734 | 1703 | 1662 | 1654 | 1681 |
| 21812 | R430C | 1 | 2025-06-04 | 1669 | 1688 | 1730 | 1734 | 1734 | 1721 | 1741 | 1746 | 1775 | 1768 | 1735 | 1717 |
| 21812 | R430C | 1 | 2025-06-05 | 1718 | 1718 | 1729 | 1746 | 1756 | 1751 | 1735 | 1704 | 1689 | 1681 | 1700 | 1693 |
| 21812 | R430C | 1 | 2025-06-06 | 1750 | 1705 | 1697 | 1680 | 1680 | 1675 | 1677 | 1681 | 1696 | 1703 | 1691 | 1666 |
| 21812 | R430C | 1 | 2025-06-07 | 1732 | 1687 | 1674 | 1697 | 1723 | 1707 | 1713 | 1746 | 1729 | 1696 | 1696 | 1690 |
| 21812 | R430C | 1 | 2025-06-08 | 1732 | 1726 | 1719 | 1736 | 1753 | 1738 | 1742 | 1710 | 1689 | 1719 | 1686 | 1709 |
| 21812 | R430C | 1 | 2025-06-09 | 1733 | 1742 | 1696 | 1718 | 1725 | 1698 | 1681 | 1686 | 1702 | 1693 | 1660 | 1675 |
| 21812 | R430C | 1 | 2025-06-10 | 1719 | 1718 | 1737 | 1700 | 1736 | 1718 | 1733 | 1706 | 1672 | 1673 | 1683 | 1722 |
| 21812 | R430C | 1 | 2025-06-11 | 1741 | 1710 | 1682 | 1646 | 1662 | 1671 | 1655 | 1632 | 1639 | 1641 | 1624 | 1646 |
| 21812 | R430C | 1 | 2025-06-12 | 1756 | 1733 | 1713 | 1701 | 1670 | 1670 | 1681 | 1689 | 1693 | 1685 | 1703 | 1657 |
| 21812 | R430C | 1 | 2025-06-13 | 1641 | 1649 | 1656 | 1672 | 1658 | 1655 | 1707 | 1674 | 1668 | 1675 | 1665 | 1697 |
| 21812 | R430C | 1 | 2025-06-14 | 1656 | 1684 | 1693 | 1716 | 1720 | 1708 | 1680 | 1676 | 1649 | 1702 | 1708 | 1698 |
| 21812 | R430C | 1 | 2025-06-15 | 1675 | 1662 | 1665 | 1678 | 1676 | 1724 | 1730 | 1738 | 1760 | 1761 | 1738 | 1696 |
| 21812 | R430C | 1 | 2025-06-16 | 1716 | 1741 | 1731 | 1757 | 1775 | 1745 | 1788 | 1745 | 1733 | 1744 | 1686 | 1713 |
| 21812 | R430C | 1 | 2025-06-17 | 1781 | 1764 | 1743 | 1726 | 1737 | 1752 | 1726 | 1678 | 1693 | 1694 | 1700 | 1712 |
| 21812 | R430C | 1 | 2025-06-18 | 1697 | 1696 | 1709 | 1687 | 1695 | 1708 | 1724 | 1744 | 1747 | 1747 | 1708 | 1649 |
| 21812 | R430C | 1 | 2025-06-19 | 1754 | 1738 | 1712 | 1740 | 1707 | 1693 | 1711 | 1733 | 1699 | 1694 | 1697 | 1696 |
| 21812 | R430C | 1 | 2025-06-20 | 1724 | 1719 | 1713 | 1726 | 1730 | 1716 | 1737 | 1715 | 1709 | 1711 | 1670 | 1669 |
| 21812 | R430C | 1 | 2025-06-21 | 1700 | 1710 | 1738 | 1740 | 1792 | 1745 | 1727 | 1739 | 1710 | 1719 | 1735 | 1735 |
| 21812 | R430C | 1 | 2025-06-22 | 1706 | 1734 | 1731 | 1716 | 1725 | 1743 | 1739 | 1738 | 1755 | 1733 | 1708 | 1724 |
| 21812 | R430C | 1 | 2025-06-23 | 1697 | 1665 | 1671 | 1672 | 1673 | 1722 | 1711 | 1717 | 1707 | 1732 | 1720 | 1757 |
| 21812 | R430C | 1 | 2025-06-24 | 1771 | 1728 | 1714 | 1735 | 1761 | 1761 | 1741 | 1732 | 1745 | 1782 | 1785 | 1759 |
| 21812 | R430C | 1 | 2025-06-25 | 1698 | 1688 | 1707 | 1723 | 1752 | 1760 | 1754 | 1757 | 1718 | 1729 | 1730 | 1772 |
| 21812 | R430C | 1 | 2025-06-26 | 1698 | 1709 | 1701 | 1674 | 1653 | 1700 | 1702 | 1692 | 1737 | 1722 | 1702 | 1718 |
| 21812 | R430C | 1 | 2025-06-27 | 1739 | 1723 | 1664 | 1692 | 1647 | 1616 | 1633 | 1681 | 1677 | 1691 | 1684 | 1697 |
| 21812 | R430C | 1 | 2025-06-28 | 1728 | 1711 | 1694 | 1692 | 1693 | 1685 | 1689 | 1658 | 1702 | 1708 | 1741 | 1740 |
| 21812 | R430C | 1 | 2025-06-29 | 1716 | 1698 | 1713 | 1711 | 1725 | 1703 | 1677 | 1693 | 1679 | 1684 | 1682 | 1708 |
| 21812 | R430C | 1 | 2025-06-30 | 1701 | 1709 | 1701 | 1695 | 1658 | 1668 | 1670 | 1646 | 1648 | 1671 | 1681 | 1691 |
| 21812 | R430C | 2 | 2025-05-31 | 682 | 749 | 625 | 672 | 636 | 677 | 699 | 707 | 590 | 669 | 682 | 707 |
| 21812 | R430C | 2 | 2025-06-01 | 719 | 684 | 635 | 723 | 678 | 692 | 667 | 725 | 674 | 707 | 704 | 729 |
| 21812 | R430C | 2 | 2025-06-02 | 726 | 689 | 675 | 739 | 686 | 708 | 713 | 636 | 705 | 679 | 703 | 690 |
| 21812 | R430C | 2 | 2025-06-03 | 642 | 649 | 678 | 717 | 709 | 701 | 723 | 632 | 704 | 639 | 662 | 668 |
| 21812 | R430C | 2 | 2025-06-04 | 649 | 684 | 701 | 716 | 669 | 716 | 693 | 708 | 772 | 710 | 697 | 694 |
| 21812 | R430C | 2 | 2025-06-05 | 671 | 686 | 686 | 731 | 697 | 731 | 672 | 684 | 662 | 679 | 693 | 708 |
| 21812 | R430C | 2 | 2025-06-06 | 762 | 710 | 702 | 727 | 731 | 706 | 695 | 690 | 707 | 679 | 711 | 688 |
| 21812 | R430C | 2 | 2025-06-07 | 692 | 679 | 626 | 715 | 696 | 639 | 641 | 728 | 722 | 740 | 731 | 690 |
| 21812 | R430C | 2 | 2025-06-08 | 684 | 732 | 708 | 712 | 691 | 736 | 704 | 724 | 715 | 685 | 690 | 738 |
| 21812 | R430C | 2 | 2025-06-09 | 704 | 702 | 707 | 731 | 677 | 711 | 626 | 670 | 722 | 754 | 687 | 670 |
| 21812 | R430C | 2 | 2025-06-10 | 679 | 755 | 709 | 686 | 704 | 661 | 703 | 659 | 683 | 726 | 664 | 720 |
| 21812 | R430C | 2 | 2025-06-11 | 694 | 712 | 693 | 599 | 687 | 686 | 702 | 711 | 639 | 662 | 647 | 728 |
| 21812 | R430C | 2 | 2025-06-12 | 718 | 706 | 710 | 682 | 601 | 709 | 677 | 702 | 637 | 675 | 724 | 620 |
| 21812 | R430C | 2 | 2025-06-13 | 681 | 666 | 691 | 649 | 676 | 659 | 655 | 681 | 671 | 713 | 659 | 682 |
| 21812 | R430C | 2 | 2025-06-14 | 657 | 655 | 662 | 722 | 699 | 659 | 679 | 646 | 734 | 662 | 705 | 673 |
| 21812 | R430C | 2 | 2025-06-15 | 697 | 638 | 615 | 657 | 697 | 739 | 704 | 659 | 707 | 697 | 662 | 640 |
| 21812 | R430C | 2 | 2025-06-16 | 681 | 744 | 682 | 740 | 727 | 661 | 774 | 697 | 659 | 667 | 721 | 667 |
| 21812 | R430C | 2 | 2025-06-17 | 707 | 647 | 762 | 710 | 692 | 734 | 676 | 645 | 729 | 712 | 639 | 672 |
| 21812 | R430C | 2 | 2025-06-18 | 667 | 689 | 687 | 669 | 748 | 769 | 696 | 648 | 732 | 731 | 692 | 655 |
| 21812 | R430C | 2 | 2025-06-19 | 781 | 652 | 677 | 621 | 705 | 720 | 653 | 672 | 656 | 689 | 727 | 684 |
| 21812 | R430C | 2 | 2025-06-20 | 660 | 679 | 659 | 728 | 726 | 688 | 690 | 653 | 646 | 743 | 715 | 656 |
| 21812 | R430C | 2 | 2025-06-21 | 651 | 655 | 737 | 756 | 714 | 761 | 674 | 716 | 681 | 671 | 668 | 657 |
| 21812 | R430C | 2 | 2025-06-22 | 709 | 693 | 664 | 670 | 715 | 754 | 716 | 634 | 692 | 709 | 704 | 690 |
| 21812 | R430C | 2 | 2025-06-23 | 697 | 721 | 701 | 720 | 734 | 710 | 723 | 717 | 724 | 672 | 691 | 745 |
| 21812 | R430C | 2 | 2025-06-24 | 666 | 693 | 723 | 742 | 714 | 715 | 652 | 725 | 700 | 744 | 711 | 699 |
| 21812 | R430C | 2 | 2025-06-25 | 698 | 665 | 709 | 661 | 703 | 755 | 706 | 677 | 704 | 686 | 645 | 677 |
| 21812 | R430C | 2 | 2025-06-26 | 659 | 727 | 669 | 713 | 719 | 684 | 667 | 674 | 705 | 715 | 700 | 740 |
| 21812 | R430C | 2 | 2025-06-27 | 661 | 610 | 643 | 695 | 671 | 653 | 612 | 658 | 657 | 732 | 689 | 673 |

… (2,893 more rows and more columns in the original file)

## sample\_design\_memo\_2025-05-23.docx

[Open the file](inputs/sample_design_memo_2025-05-23.docx) · Word document, 37 KB

**WOOD RIVER VALLEY PUBLIC POWER DISTRICT**

#### 2025 load research sample: design and expansion

To: Load research file

From: Winona Kim, Load Research (wkim@wrvppd.org)

Date: 23 May 2025

Re: Sample in service 1 June 2025, planned life three years

##### Design

Stratified random sample of metered services. The frame is the January 2025 billing file. Classes were split by annual kWh, by connected horsepower for irrigation, and by billing demand for Large Power, with cut points by the cumulative root-frequency rule and allocation by Neyman, floor of five points. The three largest Large Power services are taken with certainty. Frame counts and points per stratum are in load_research_sample_2025.xlsx.

Strata stay as drawn for the life of the sample. The frame is not recounted until the next sample is pulled in 2028.

##### Expansion

We expand hour by hour, using the mean per customer within the stratum the point was drawn from. Stratum load is the frame count times the mean of the points that are in the sample and have a usable reading for that hour. We do not fill gaps. The expansion weight listed with each point is frame count over points drawn.

A usable hour is one with status A, or status P where all the parts of the hour are present. Estimated, missing and withdrawn readings are not usable. A Large Power hour needs all four quarter hours.

Load is kWh delivered at the customer meter. Energy received from net metered customers is kept, but it is not taken off. No losses are added at this stage.

##### Changes to the sample

Alternates were drawn with the primaries and metered from the first day so that one can step in without delay. An alternate counts only from the first day in sample shown in the workbook, and a point that leaves counts through its last day in sample. Days between are left open. A point that is out may go on being read; the meter is ours and stays where it is.

##### Precision

Design target is 10 percent at 90 percent confidence on class load at the system peak hour, for Residential, General Service and Irrigation. Large Power is expected to do better because the biggest three are all in. Anyone computing precision needs the stratum, frame count and number of usable points, not only the weight.

## system\_hourly\_load\_2025.csv

[Open the file](inputs/system_hourly_load_2025.csv) · CSV table, 90 KB

| DATE | HE | SYSTEM\_MW |
|---|---|---|
| 06/01/2025 | 01 | 178.9 |
| 06/01/2025 | 02 | 177.2 |
| 06/01/2025 | 03 | 176.8 |
| 06/01/2025 | 04 | 177.7 |
| 06/01/2025 | 05 | 177.5 |
| 06/01/2025 | 06 | 176.1 |
| 06/01/2025 | 07 | 201.6 |
| 06/01/2025 | 08 | 227.1 |
| 06/01/2025 | 09 | 253.2 |
| 06/01/2025 | 10 | 281.0 |
| 06/01/2025 | 11 | 311.5 |
| 06/01/2025 | 12 | 338.7 |
| 06/01/2025 | 13 | 345.0 |
| 06/01/2025 | 14 | 358.4 |
| 06/01/2025 | 15 | 378.9 |
| 06/01/2025 | 16 | 381.7 |
| 06/01/2025 | 17 | 391.1 |
| 06/01/2025 | 18 | 382.7 |
| 06/01/2025 | 19 | 372.8 |
| 06/01/2025 | 20 | 348.0 |
| 06/01/2025 | 21 | 330.0 |
| 06/01/2025 | 22 | 288.0 |
| 06/01/2025 | 23 | 260.8 |
| 06/01/2025 | 24 | 224.0 |
| 06/02/2025 | 01 | 210.4 |
| 06/02/2025 | 02 | 202.7 |
| 06/02/2025 | 03 | 200.9 |
| 06/02/2025 | 04 | 201.8 |
| 06/02/2025 | 05 | 199.6 |
| 06/02/2025 | 06 | 209.4 |
| 06/02/2025 | 07 | 255.3 |
| 06/02/2025 | 08 | 290.8 |
| 06/02/2025 | 09 | 332.0 |
| 06/02/2025 | 10 | 372.4 |
| 06/02/2025 | 11 | 394.6 |
| 06/02/2025 | 12 | 418.0 |
| 06/02/2025 | 13 | 432.2 |
| 06/02/2025 | 14 | 456.7 |
| 06/02/2025 | 15 | 468.5 |
| 06/02/2025 | 16 | 483.2 |
| 06/02/2025 | 17 | 488.0 |
| 06/02/2025 | 18 | 463.4 |
| 06/02/2025 | 19 | 431.0 |
| 06/02/2025 | 20 | 405.7 |
| 06/02/2025 | 21 | 379.6 |
| 06/02/2025 | 22 | 341.7 |
| 06/02/2025 | 23 | 301.0 |
| 06/02/2025 | 24 | 256.1 |
| 06/03/2025 | 01 | 213.4 |
| 06/03/2025 | 02 | 204.1 |
| 06/03/2025 | 03 | 205.0 |
| 06/03/2025 | 04 | 203.3 |
| 06/03/2025 | 05 | 201.9 |
| 06/03/2025 | 06 | 210.9 |
| 06/03/2025 | 07 | 256.6 |
| 06/03/2025 | 08 | 296.2 |
| 06/03/2025 | 09 | 328.6 |
| 06/03/2025 | 10 | 380.8 |
| 06/03/2025 | 11 | 394.8 |

… (4,334 more rows in the original file)
