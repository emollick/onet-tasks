# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CRCC\_allocation\_letter\_2026-10-01.pdf

[Open the file](inputs/CRCC_allocation_letter_2026-10-01.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Cimarron Research Computing Center
Commercial Partner Program, Tulsa, Oklahoma
1 October 2026
Michelle Webb
Manager, Atmospheric Perils
Chisholm Plains Farm Mutual Insurance Company
Enid, Oklahoma
Allocation CRCC-2026-0187, project cpm-perils. Statement at 30 September 2026 and terms to end of
period
Dear Ms. Webb,
This letter restates the terms of your current award and gives your balance at the end of the third quarter.
Nothing in the terms has changed since the award was signed in January.
1. Award and use
Item
Core-hours
Awarded for the period 1 February 2026 to 29 January 2027
205,000
Charged through 30 September 2026
14,788
Balance at 30 September 2026
190,212
Jobs charged after 30 September are not in this statement. Your own sacct export is the running record.
Unused hours lapse at 23:59 on 29 January 2027 and do not carry forward. The 2027 price list is not yet set,
so we cannot quote for hours beyond this award.
2. How jobs are charged
Charge = nodes x 128 cores x wall-clock hours, whether or not all cores are used. Nodes are not shared.
Failed jobs are charged to the point of failure, except where the failure was ours. There is no overdraft: the
scheduler will not start a job if its requested time would take the balance below zero.
3. Limits on the std partition
Limit
Value
Wall-clock time for one job
24 hours
Nodes per job
1 to 4 (128 to 512 cores)
Nodes running at once, whole project
4
Jobs queued at once
60
4. Storage
Area
Quota
Rule
/project/cpm-perils
12.0 TB free at 30 September
Backed up weekly. Writes fail when the quota
is reached.

--- page 2 of 2 ---
/scratch/cpm-perils
15 TB
Files older than 14 days are deleted every
Sunday. No backup.
Transfer to your office
No charge
About 1 TB a day over your current line.
The free figure for /project already allows for your ERA5 and CMIP6 holdings and the 2026 pilot output.
Additional /project space cannot be added before the storage replacement in March 2027.
5. Outages
The system will be down for maintenance from 06:00 on 8 December to 18:00 on 10 December 2026.
Running jobs will be stopped. The machine stays up over the holidays but there will be no staff on call from
24 December to 3 January.
Please call or write if you would like to go over any of this.
Yours sincerely,
Christopher Wagner
Partner Accounts
Cimarron Research Computing Center
c.wagner@cimarronrcc.org
```

## book\_2026\_liability\_by\_county.csv

[Open the file](inputs/book_2026_liability_by_county.csv) · CSV table, 5 KB

| county\_code | state | county | rating\_zone | centroid\_lat | centroid\_lon | policies | wheat\_liability\_usd | summer\_crop\_liability\_usd | total\_liability\_usd |
|---|---|---|---|---|---|---|---|---|---|
| OK-101 | OK | Garfield | East | 36.38 | -97.78 | 353 | 16697000 | 2333000 | 19030000 |
| OK-102 | OK | Grant | East | 36.8 | -97.79 | 134 | 8991000 | 528000 | 9519000 |
| OK-103 | OK | Kay | East | 36.82 | -97.14 | 254 | 14356000 | 2235000 | 16591000 |
| OK-104 | OK | Noble | East | 36.39 | -97.23 | 192 | 11581000 | 1759000 | 13340000 |
| OK-105 | OK | Payne | East | 36.08 | -96.98 | 73 | 2867000 | 1439000 | 4306000 |
| OK-106 | OK | Logan | East | 35.92 | -97.44 | 260 | 16462000 | 1740000 | 18202000 |
| OK-107 | OK | Kingfisher | East | 35.95 | -97.94 | 176 | 12028000 | 1453000 | 13481000 |
| OK-108 | OK | Blaine | East | 35.88 | -98.43 | 195 | 12159000 | 1349000 | 13508000 |
| OK-109 | OK | Major | East | 36.31 | -98.54 | 107 | 4868000 | 1202000 | 6070000 |
| OK-110 | OK | Alfalfa | East | 36.73 | -98.32 | 151 | 6853000 | 1439000 | 8292000 |
| OK-111 | OK | Woods | Central | 36.77 | -98.87 | 136 | 6954000 | 3436000 | 10390000 |
| OK-112 | OK | Woodward | Central | 36.42 | -99.26 | 117 | 6514000 | 2681000 | 9195000 |
| OK-113 | OK | Harper | Central | 36.79 | -99.67 | 136 | 6696000 | 1404000 | 8100000 |
| OK-114 | OK | Ellis | Central | 36.22 | -99.75 | 151 | 7192000 | 1515000 | 8707000 |
| OK-115 | OK | Dewey | Central | 35.99 | -99.01 | 220 | 9461000 | 3477000 | 12938000 |
| OK-116 | OK | Custer | Central | 35.64 | -99.0 | 270 | 9271000 | 5129000 | 14400000 |
| OK-117 | OK | Roger Mills | Central | 35.69 | -99.7 | 94 | 3336000 | 2554000 | 5890000 |
| OK-118 | OK | Beckham | Central | 35.27 | -99.68 | 98 | 3976000 | 2214000 | 6190000 |
| OK-119 | OK | Washita | Central | 35.29 | -98.99 | 132 | 4137000 | 3027000 | 7164000 |
| OK-120 | OK | Caddo | East | 35.17 | -98.38 | 100 | 4769000 | 516000 | 5285000 |
| OK-121 | OK | Canadian | East | 35.54 | -97.98 | 146 | 7172000 | 1650000 | 8822000 |
| OK-122 | OK | Kiowa | Central | 34.92 | -98.98 | 244 | 9826000 | 2867000 | 12693000 |
| OK-123 | OK | Grady | East | 35.02 | -97.88 | 66 | 3259000 | 881000 | 4140000 |
| OK-124 | OK | Jackson | Central | 34.59 | -99.41 | 104 | 4182000 | 1536000 | 5718000 |
| OK-125 | OK | Tillman | Central | 34.37 | -98.92 | 131 | 5404000 | 1920000 | 7324000 |
| OK-126 | OK | Beaver | Central | 36.75 | -100.48 | 141 | 7942000 | 2265000 | 10207000 |
| OK-127 | OK | Texas | West | 36.75 | -101.49 | 246 | 8349000 | 5431000 | 13780000 |
| OK-128 | OK | Cimarron | West | 36.75 | -102.52 | 305 | 3614000 | 14344000 | 17958000 |
| KS-129 | KS | Sumner | East | 37.24 | -97.48 | 212 | 9031000 | 2001000 | 11032000 |
| KS-130 | KS | Harper | East | 37.19 | -98.08 | 251 | 11785000 | 1545000 | 13330000 |
| KS-131 | KS | Barber | Central | 37.23 | -98.68 | 101 | 5873000 | 1441000 | 7314000 |
| KS-132 | KS | Comanche | Central | 37.19 | -99.27 | 134 | 7371000 | 2859000 | 10230000 |
| KS-133 | KS | Clark | Central | 37.23 | -99.82 | 278 | 14459000 | 1548000 | 16007000 |
| KS-134 | KS | Meade | Central | 37.24 | -100.37 | 153 | 8949000 | 1251000 | 10200000 |
| KS-135 | KS | Seward | West | 37.19 | -100.85 | 301 | 2458000 | 13112000 | 15570000 |
| KS-136 | KS | Stevens | West | 37.19 | -101.31 | 172 | 3568000 | 5623000 | 9191000 |
| KS-137 | KS | Morton | West | 37.19 | -101.8 | 630 | 5539000 | 32664000 | 38203000 |
| KS-138 | KS | Kingman | East | 37.56 | -98.14 | 173 | 10054000 | 1775000 | 11829000 |
| KS-139 | KS | Pratt | Central | 37.65 | -98.74 | 89 | 3112000 | 3816000 | 6928000 |
| KS-140 | KS | Kiowa | Central | 37.56 | -99.29 | 95 | 5650000 | 1982000 | 7632000 |
| KS-141 | KS | Ford | Central | 37.69 | -99.89 | 224 | 11131000 | 1875000 | 13006000 |
| KS-142 | KS | Gray | Central | 37.74 | -100.44 | 126 | 6816000 | 3250000 | 10066000 |
| KS-143 | KS | Haskell | West | 37.56 | -100.87 | 123 | 4072000 | 3857000 | 7929000 |
| KS-144 | KS | Grant | West | 37.56 | -101.31 | 255 | 6605000 | 12060000 | 18665000 |
| KS-145 | KS | Stanton | West | 37.56 | -101.78 | 258 | 6977000 | 10734000 | 17711000 |
| KS-146 | KS | Sedgwick | East | 37.68 | -97.46 | 123 | 6879000 | 1614000 | 8493000 |
| KS-147 | KS | Reno | East | 37.95 | -98.09 | 105 | 7195000 | 775000 | 7970000 |
| KS-148 | KS | Stafford | Central | 38.03 | -98.72 | 106 | 7356000 | 1008000 | 8364000 |
| KS-149 | KS | Edwards | Central | 37.89 | -99.31 | 140 | 6095000 | 2926000 | 9021000 |
| KS-150 | KS | Hodgeman | Central | 38.09 | -99.9 | 128 | 5064000 | 4755000 | 9819000 |
| KS-151 | KS | Finney | West | 38.04 | -100.74 | 157 | 3607000 | 6596000 | 10203000 |
| KS-152 | KS | Kearny | West | 38.0 | -101.32 | 169 | 4670000 | 7774000 | 12444000 |
| KS-153 | KS | Hamilton | West | 38.0 | -101.79 | 202 | 12679000 | 3667000 | 16346000 |
| KS-154 | KS | Barton | Central | 38.48 | -98.76 | 127 | 7267000 | 2923000 | 10190000 |
| KS-155 | KS | Rice | East | 38.35 | -98.2 | 107 | 4459000 | 2926000 | 7385000 |
| KS-156 | KS | McPherson | East | 38.39 | -97.65 | 57 | 2434000 | 779000 | 3213000 |
| KS-157 | KS | Harvey | East | 38.04 | -97.43 | 114 | 4787000 | 2440000 | 7227000 |
| KS-158 | KS | Butler | East | 37.78 | -96.84 | 171 | 6660000 | 2194000 | 8854000 |
| KS-159 | KS | Cowley | East | 37.24 | -96.84 | 64 | 2666000 | 874000 | 3540000 |

… (20 more rows in the original file)

## cmip6\_change\_southern\_plains.xlsx

[Open the file](inputs/cmip6_change_southern_plains.xlsx) · Excel workbook, 10 KB

**Sheet: AprJul\_mean**

| Model | 2 m temperature, C | 850 hPa specific humidity, % | 500 hPa temperature, C | Freezing level, m | Most-unstable CAPE, % | Most-unstable CIN, J/kg (negative = stronger cap) | 0-6 km shear, % | Centre | Atmosphere grid | Days per year | Member |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ACCESS-ESM1-5 | 2.3 | 6 | 2.2 | 340 | 4 | -14 | -4 | CSIRO, Australia | 1.9 x 1.2 deg | 365/366 | r1i1p1f1 |
| CanESM5 | 3.3 | 19 | 3.3 | 520 | 27 | -16 | -5 | CCCma, Canada | 2.8 x 2.8 deg | 365 | r1i1p1f1 |
| CESM2 | 2.6 | 14 | 2.7 | 420 | 18 | -12 | -4 | NCAR, USA | 1.25 x 0.9 deg | 365 | r4i1p1f1 |
| CNRM-ESM2-1 | 2 | 11 | 2 | 310 | 14 | -8 | -2 | CNRM-CERFACS, France | 1.4 x 1.4 deg | 365/366 | r1i1p1f2 |
| EC-Earth3 | 2.3 | 15 | 2.4 | 370 | 21 | -8 | -3 | EC-Earth consortium | 0.7 x 0.7 deg | 365/366 | r1i1p1f1 |
| GFDL-ESM4 | 1.7 | 7 | 1.6 | 250 | 7 | -9 | -3 | NOAA-GFDL, USA | 1.25 x 1 deg | 365 | r1i1p1f1 |
| HadGEM3-GC31-LL | 3.4 | 16 | 3.4 | 530 | 19 | -20 | -6 | Met Office, UK | 1.9 x 1.25 deg | 360 | r1i1p1f3 |
| MIROC6 | 1.5 | 11 | 1.6 | 240 | 19 | -4 | -2 | MIROC, Japan | 1.4 x 1.4 deg | 365/366 | r1i1p1f1 |
| MPI-ESM1-2-HR | 1.6 | 10 | 1.7 | 260 | 14 | -6 | -1 | MPI-M, Germany | 0.9 x 0.9 deg | 365/366 | r1i1p1f1 |
| MRI-ESM2-0 | 1.6 | 9 | 1.7 | 255 | 12 | -5 | -3 | MRI, Japan | 1.1 x 1.1 deg | 365/366 | r1i1p1f1 |
| NorESM2-MM | 1.4 | 5 | 1.4 | 215 | 6 | -7 | -2 | NCC, Norway | 1.25 x 0.9 deg | 365 | r1i1p1f1 |
| UKESM1-0-LL | 3.6 | 18 | 3.6 | 560 | 22 | -21 | -5 | Met Office / NERC, UK | 1.9 x 1.25 deg | 360 | r1i1p1f2 |
| Change, 2036-2065 minus 1985-2014, SSP2-4.5, April-July, land points 33.5-39.5N 95.5-104.5W. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: By\_month**

| Model | Variable | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ACCESS-ESM1-5 | 2 m temperature, C | 1.6 | 1.69 | 1.89 | 2 | 2.06 | 2.43 | 2.71 | 2.7 | 2.52 | 2.21 | 2.16 | 1.79 |
| ACCESS-ESM1-5 | 850 hPa specific humidity, % | 7.2 | 7.8 | 7.3 | 7 | 6.1 | 5.6 | 5.4 | 5.3 | 5.4 | 6.1 | 6.5 | 6.5 |
| ACCESS-ESM1-5 | 500 hPa temperature, C | 2.03 | 2 | 1.89 | 2.04 | 2.13 | 2.26 | 2.36 | 2.34 | 2.42 | 2.23 | 2.31 | 2.21 |
| CanESM5 | 2 m temperature, C | 2.2 | 2.55 | 2.33 | 2.74 | 3.18 | 3.23 | 4.04 | 3.95 | 3.73 | 3.47 | 3.16 | 2.56 |
| CanESM5 | 850 hPa specific humidity, % | 19.8 | 22.1 | 21 | 21.9 | 19.2 | 18.4 | 16.5 | 16.3 | 15.1 | 15.7 | 17.8 | 20.7 |
| CanESM5 | 500 hPa temperature, C | 2.97 | 2.82 | 3.06 | 2.95 | 3.27 | 3.39 | 3.59 | 3.82 | 3.64 | 3.37 | 3.29 | 3.23 |
| CESM2 | 2 m temperature, C | 2.06 | 1.89 | 2.26 | 2.18 | 2.48 | 2.74 | 2.99 | 3.24 | 3.01 | 2.56 | 2.57 | 2.17 |
| CESM2 | 850 hPa specific humidity, % | 16.9 | 16.8 | 15.7 | 16 | 14.4 | 12.8 | 12.8 | 11.3 | 11 | 12.8 | 15.2 | 15.8 |
| CESM2 | 500 hPa temperature, C | 2.44 | 2.38 | 2.36 | 2.47 | 2.49 | 2.83 | 3.01 | 2.8 | 2.96 | 2.78 | 2.72 | 2.46 |
| CNRM-ESM2-1 | 2 m temperature, C | 1.63 | 1.37 | 1.68 | 1.79 | 1.92 | 2.05 | 2.25 | 2.32 | 2.36 | 2.26 | 2.18 | 1.82 |
| CNRM-ESM2-1 | 850 hPa specific humidity, % | 13 | 12.3 | 12.8 | 13.3 | 10.7 | 10.8 | 9.3 | 9 | 9.6 | 9.9 | 11.1 | 11.6 |
| CNRM-ESM2-1 | 500 hPa temperature, C | 1.74 | 1.8 | 1.8 | 1.87 | 1.91 | 2.11 | 2.11 | 2 | 2.01 | 2.1 | 2.04 | 1.94 |
| EC-Earth3 | 2 m temperature, C | 1.67 | 1.64 | 1.7 | 1.78 | 2.11 | 2.59 | 2.73 | 2.81 | 2.58 | 2.58 | 2.33 | 1.99 |
| EC-Earth3 | 850 hPa specific humidity, % | 18.6 | 19.6 | 18.2 | 16.8 | 15 | 15 | 13.2 | 14.1 | 13.7 | 13.5 | 17.9 | 17.5 |
| EC-Earth3 | 500 hPa temperature, C | 2.18 | 2.09 | 1.98 | 2.41 | 2.44 | 2.32 | 2.43 | 2.61 | 2.61 | 2.66 | 2.54 | 2.2 |
| GFDL-ESM4 | 2 m temperature, C | 1.46 | 1.29 | 1.32 | 1.35 | 1.58 | 1.78 | 2.1 | 1.99 | 2.22 | 1.75 | 1.88 | 1.56 |
| GFDL-ESM4 | 850 hPa specific humidity, % | 8.2 | 7.9 | 8.3 | 8.3 | 7.1 | 6.5 | 6.1 | 5.9 | 5.5 | 6.2 | 6.7 | 7.6 |
| GFDL-ESM4 | 500 hPa temperature, C | 1.44 | 1.46 | 1.48 | 1.46 | 1.51 | 1.68 | 1.76 | 1.72 | 1.59 | 1.63 | 1.47 | 1.55 |
| HadGEM3-GC31-LL | 2 m temperature, C | 2.29 | 2.91 | 2.53 | 2.89 | 3.33 | 3.55 | 3.83 | 3.91 | 3.45 | 3.46 | 3.33 | 2.6 |
| HadGEM3-GC31-LL | 850 hPa specific humidity, % | 18.9 | 19.4 | 18.7 | 18.1 | 17.1 | 14.7 | 14.2 | 12.6 | 14 | 14.7 | 15.8 | 18.1 |
| HadGEM3-GC31-LL | 500 hPa temperature, C | 2.97 | 2.59 | 2.94 | 2.96 | 3.55 | 3.48 | 3.6 | 3.48 | 3.54 | 3.24 | 3.24 | 3.1 |
| MIROC6 | 2 m temperature, C | 1.07 | 1.09 | 0.98 | 1.26 | 1.51 | 1.53 | 1.69 | 1.8 | 1.52 | 1.54 | 1.29 | 1.38 |
| MIROC6 | 850 hPa specific humidity, % | 13.6 | 12.6 | 12.9 | 11.6 | 11.7 | 10.7 | 10 | 8.5 | 10.2 | 9.2 | 12.1 | 11.8 |
| MIROC6 | 500 hPa temperature, C | 1.27 | 1.4 | 1.38 | 1.48 | 1.61 | 1.51 | 1.79 | 1.74 | 1.88 | 1.57 | 1.52 | 1.42 |
| MPI-ESM1-2-HR | 2 m temperature, C | 1.1 | 1.14 | 1.14 | 1.3 | 1.48 | 1.72 | 1.91 | 1.83 | 1.86 | 1.53 | 1.41 | 1.19 |
| MPI-ESM1-2-HR | 850 hPa specific humidity, % | 11.6 | 12.2 | 12 | 11.1 | 10.6 | 9.3 | 9 | 8 | 8.9 | 9.1 | 10.7 | 10.8 |
| MPI-ESM1-2-HR | 500 hPa temperature, C | 1.51 | 1.53 | 1.58 | 1.52 | 1.66 | 1.8 | 1.82 | 1.92 | 1.88 | 1.82 | 1.89 | 1.5 |
| MRI-ESM2-0 | 2 m temperature, C | 1.19 | 1.22 | 1.21 | 1.33 | 1.62 | 1.67 | 1.78 | 1.92 | 1.79 | 1.8 | 1.48 | 1.3 |
| MRI-ESM2-0 | 850 hPa specific humidity, % | 10.8 | 10.6 | 11 | 10.5 | 9.8 | 8 | 7.8 | 8.6 | 8.3 | 8.8 | 9.4 | 10.5 |
| MRI-ESM2-0 | 500 hPa temperature, C | 1.44 | 1.47 | 1.42 | 1.59 | 1.64 | 1.71 | 1.86 | 1.75 | 1.76 | 1.87 | 1.52 | 1.53 |
| NorESM2-MM | 2 m temperature, C | 1 | 0.96 | 1.08 | 1.16 | 1.33 | 1.52 | 1.58 | 1.58 | 1.68 | 1.5 | 1.31 | 1.24 |
| NorESM2-MM | 850 hPa specific humidity, % | 6.3 | 5.9 | 6.1 | 5.6 | 5.1 | 4.3 | 5 | 4.5 | 4.6 | 4.8 | 5.2 | 5.4 |
| NorESM2-MM | 500 hPa temperature, C | 1.26 | 1.2 | 1.33 | 1.36 | 1.41 | 1.36 | 1.46 | 1.54 | 1.53 | 1.37 | 1.43 | 1.35 |
| UKESM1-0-LL | 2 m temperature, C | 2.65 | 2.49 | 2.6 | 2.97 | 3.33 | 4.02 | 4.08 | 4.3 | 4.2 | 3.64 | 3.25 | 2.9 |
| UKESM1-0-LL | 850 hPa specific humidity, % | 20 | 20.7 | 20.2 | 19.9 | 18.5 | 16.9 | 16.7 | 14.3 | 14.2 | 16.4 | 18.2 | 18.8 |
| UKESM1-0-LL | 500 hPa temperature, C | 3.17 | 2.99 | 3.09 | 3.84 | 3.36 | 3.53 | 3.67 | 3.67 | 3.64 | 3.78 | 3.6 | 3.38 |

**Sheet: Holdings**

- On disk at /project/cpm-perils/cmip6 (checked 2 Oct 2026, C. Mitchell):
- Monthly means, all 12 models, historical 1850-2014 and SSP2-4.5 2015-2100: ta ua va zg hus hur (19 pressure levels), tas ts tos psl ps huss, mrsol tsl where published.
- 6-hourly model-level fields for driving WRF directly: CanESM5, HadGEM3-GC31-LL and UKESM1-0-LL only, 1985-2014 and 2036-2065.
- Greenhouse gas tables: CAMtr\_volume\_mixing\_ratio.SSP245 (1765-2500), .SSP370, .SSP585. The file linked in the run directory for HX24 and HX26 is .SSP245.
- ERA5 at /project/cpm-perils/era5: pressure levels, surface, soil, SST, 6-hourly, Sep 1997 to Aug 2025. WPS intermediate files already made for all of it.
- Land use and terrain: WPS\_GEOG standard set.

## hail\_record\_1998\_2025.xlsx

[Open the file](inputs/hail_record_1998_2025.xlsx) · Excel workbook, 7 KB

**Sheet: Season\_totals**

| Severe-hail days per county per season, 1 Apr - 31 Jul, weighted by 2026 liability (79 counties) |   |   |   |   |   |
|---|---|---|---|---|---|
| Season | Region (MESH) | West (MESH) | Central (MESH) | East (MESH) | Region (storm reports) |
| 1998 | 4.08 | 4.17 | 4.75 | 3.13 | 1.65 |
| 1999 | 1.42 | 1.21 | 1.38 | 1.86 | 0.75 |
| 2000 | 3.42 | 3.83 | 3.56 | 2.47 | 1.43 |
| 2001 | 2.67 | 2.2 | 2.64 | 3.62 | 1.26 |
| 2002 | 3.5 | 2.27 | 4.13 | 5.08 | 1.84 |
| 2003 | 3.2 | 2.81 | 3.86 | 3.18 | 1.72 |
| 2004 | 1.97 | 1.64 | 1.77 | 2.82 | 1.06 |
| 2005 | 2.65 | 2.21 | 3.71 | 2.25 | 1.7 |
| 2006 | 3.25 | 3.14 | 3.55 | 3.11 | 2.18 |
| 2007 | 1.46 | 1.62 | 1.37 | 1.27 | 0.97 |
| 2008 | 2.36 | 2.69 | 2.3 | 1.77 | 1.62 |
| 2009 | 1.93 | 1.62 | 1.79 | 2.7 | 1.25 |
| 2010 | 1.88 | 1.8 | 1.95 | 1.93 | 1.14 |
| 2011 | 2.66 | 2.36 | 2.29 | 3.67 | 2.24 |
| 2012 | 4.13 | 3.64 | 4.12 | 5.07 | 2.71 |
| 2013 | 2.85 | 2.32 | 3.38 | 3.25 | 2.56 |
| 2014 | 3.12 | 3.05 | 2.84 | 3.6 | 2.33 |
| 2015 | 2.36 | 2.08 | 1.98 | 3.35 | 1.87 |
| 2016 | 4.58 | 4.39 | 4.47 | 5.09 | 3.6 |
| 2017 | 2.89 | 3.13 | 2.25 | 3.18 | 2.58 |
| 2018 | 5.21 | 4.16 | 6.67 | 5.48 | 4.18 |
| 2019 | 4.15 | 3.72 | 3.67 | 5.52 | 4.21 |
| 2020 | 2.8 | 2.82 | 3.16 | 2.31 | 2.59 |
| 2021 | 5.95 | 5.01 | 5.53 | 8.23 | 5.46 |
| 2022 | 3.42 | 2.94 | 4.24 | 3.36 | 3 |
| 2023 | 1.6 | 1.49 | 1.56 | 1.87 | 1.55 |
| 2024 | 1.73 | 1.34 | 2.01 | 2.16 | 1.67 |
| 2025 | 3.06 | 2.85 | 3.65 | 2.74 | 3.58 |

**Sheet: Notes**

- Compiled for rate filing 2026, updated 14 Oct 2026 (added 2025 season).
- MESH = radar maximum expected hail size from the in-house reprocessed NEXRAD archive, 1 km, daily 12Z-12Z maximum. County-day counted when any 1 km pixel reaches 25.4 mm.
- Storm reports = NWS local storm reports, hail 1.00 in. or larger, at least one report in the county that day.
- Weights are 2026 liability for every year, so the series shows weather and not growth of the book.
- Zones: West = W of 100.6W, Central = 100.6W to 98.6W, East = E of 98.6W.
- County-day file behind this table is perils/hail/mesh\_cty\_1998\_2025.parquet (not attached).

## hussain\_hail\_runs\_request\_2026-10-09.docx

[Open the file](inputs/hussain_hail_runs_request_2026-10-09.docx) · Word document, 38 KB

**Chisholm Plains Farm Mutual Insurance Company**

Actuarial and Reinsurance

To: Michelle Webb, Atmospheric Perils  
From: Sharon Hussain, Vice President, Actuarial and Reinsurance  
Date: 9 October 2026  
Subject: Mid-century hail simulations, what Actuarial needs

**What it is for**

Two things depend on these runs. The first is the long-range loads section of the 2027 crop-hail rate filing, which Maria Lopez is drafting for Oklahoma, Kansas, Texas and Colorado. The second is the renewal of the aggregate reinsurance treaty. Raymond Contreras at Tallgrass Re has told us his markets will ask how hail on this book changes by mid-century, and that a vendor curve alone will not satisfy them.

I need the results by Friday, 12 February 2027.

**The number I need**

The change, in percent, in severe-hail days per county per season (hail of 1.00 inch or larger, 1 April to 31 July) between the present climate and 2036-2065, weighted by the liability on our 2026 book. That is the same measure Doris Lawrence keeps from radar.

A load change smaller than 15 percent would not survive the filing process, so I do not need to resolve less than that. If the true change is 15 percent, I want the runs to have at least a four-in-five chance of showing it as different from zero, at 90 percent confidence, two-sided. I need this for the book as a whole. I would like it for each of the three rating zones as well.

**The runs I have in mind**

| Climate model   | Past seasons | Future seasons | Total |
|-----------------|--------------|----------------|-------|
| CanESM5         | 2005-2014    | 2046-2055      | 20    |
| HadGEM3-GC31-LL | 2005-2014    | 2046-2055      | 20    |
| UKESM1-0-LL     | 2005-2014    | 2046-2055      | 20    |
| All             | 30           | 30             | 60    |

Each climate model would drive your 3 km model directly, for ten seasons from its own past and ten from its own future, under SSP2-4.5. These are the three models that Tallgrass Re uses in its own hail view, so the markets will recognise them, and Caleb Mitchell tells me they are the three for which you already hold the full driving fields.

On cost, Priya Kaplan's log shows a pilot season at about 1,700 core-hours. Sixty seasons is then about 102,000, against roughly 190,000 left in the award. If there is room after that, I would spend it on more seasons.

**Why not the 2024 method again**

The 2024 trial reran past seasons with a warmer atmosphere. Linda Kowalski in Internal Audit found that hard to explain to the treaty markets. She asked why we were altering 2019 rather than simulating 2050. I had no good answer, and I would rather show an actual simulated future. That is a preference. If your group thinks a different set of runs gives a sounder number, I will listen, but I need the reasons in terms I can repeat to Linda and to Raymond.

**Other points**

- The grid should be 3 km, as in the pilots. Contreras's markets have asked for "storm-resolving" and will check.

- The whole book has to be covered. The Panhandle and southwest Kansas have been our fastest growing area since 2021.

- I will need to state plainly in the filing what the number does and does not include. Please write that part so that I can quote it.

- No further computing money is available this fiscal year.

Sharon

## namelist.input.P1

[Open the file](inputs/namelist.input.P1) · P1 file, 4 KB

```
! HX26 pilot P1, nested leg 1 Apr - 31 Jul 2019, WRF v4.5.2
! d01 continues from D01_OCT18 restart file wrfrst_d01_2019-04-01_00:00:00
! P2-P6: physics, nudging and time step as listed in pilot_log_2026.xlsx, sheet Runs. Everything else as here.
 &time_control
 run_days                            = 0,
 run_hours                           = 0,
 run_minutes                         = 0,
 run_seconds                         = 0,
 start_year                          = 2019, 2019,
 start_month                         = 04,   04,
 start_day                           = 01,   01,
 start_hour                          = 00,   00,
 end_year                            = 2019, 2019,
 end_month                           = 08,   08,
 end_day                             = 01,   01,
 end_hour                            = 00,   00,
 interval_seconds                    = 21600,
 input_from_file                     = .true.,.true.,
 fine_input_stream                   = 0,    0,
 history_interval                    = 180,  60,
 frames_per_outfile                  = 1,    1,
 restart                             = .true.,
 restart_interval                    = 7200,
 write_hist_at_0h_rst                = .true.,
 io_form_history                     = 2,
 io_form_restart                     = 2,
 io_form_input                       = 2,
 io_form_boundary                    = 2,
 nwp_diagnostics                     = 1,
 /

 &domains
 time_step                           = 90,
 time_step_fract_num                 = 0,
 time_step_fract_den                 = 1,
 max_dom                             = 2,
 e_we                                = 200,  171,
 e_sn                                = 160,  161,
 e_vert                              = 51,   51,
 p_top_requested                     = 5000,
 num_metgrid_levels                  = 38,
 num_metgrid_soil_levels             = 4,
 dx                                  = 15000,
 dy                                  = 15000,
 grid_id                             = 1,    2,
 parent_id                           = 1,    1,
 i_parent_start                      = 1,    83,
 j_parent_start                      = 1,    65,
 parent_grid_ratio                   = 1,    5,
 parent_time_step_ratio              = 1,    5,
 feedback                            = 0,
 smooth_option                       = 0,
 /

 &physics
 mp_physics                          = 8,    8,
 hail_opt                            = 0,
 hailcast_opt                        = 0,    1,
 haildt                              = 0,    60,
 ra_lw_physics                       = 4,    4,
 ra_sw_physics                       = 4,    4,
 radt                                = 15,   15,
 ghg_input                           = 1,
 sf_sfclay_physics                   = 5,    5,
 sf_surface_physics                  = 4,    4,
 bl_pbl_physics                      = 5,    5,
 bldt                                = 0,    0,
 cu_physics                          = 16,   0,
 cudt                                = 0,    0,
 num_soil_layers                     = 4,
 num_land_cat                        = 21,
 sf_urban_physics                    = 0,    0,
 sst_update                          = 0,
 /

 &fdda
 grid_fdda                           = 0,    0,
 /

 &dynamics
 hybrid_opt                          = 2,
 w_damping                           = 1,
 diff_opt                            = 2,    2,
 km_opt                              = 4,    4,
 diff_6th_opt                        = 0,    0,
 damp_opt                            = 3,
 zdamp                               = 5000., 5000.,
 dampcoef                            = 0.2,  0.2,
 epssm                               = 0.1,  0.1,
 non_hydrostatic                     = .true., .true.,
 moist_adv_opt                       = 1,    1,
 scalar_adv_opt                      = 1,    1,
 /

 &bdy_control
 spec_bdy_width                      = 5,
 specified                           = .true.,
 /

 &grib2
 /

 &namelist_quilt
 nio_tasks_per_group                 = 0,
 nio_groups                          = 1,
 /
```

## namelist.wps.P1

[Open the file](inputs/namelist.wps.P1) · P1 file, 1 KB

```
&share
 wrf_core = 'ARW',
 max_dom = 2,
 start_date = '2019-04-01_00:00:00','2019-04-01_00:00:00',
 end_date   = '2019-08-01_00:00:00','2019-04-01_00:00:00',
 interval_seconds = 21600,
 io_form_geogrid = 2,
/

&geogrid
 parent_id         =   1,   1,
 parent_grid_ratio =   1,   5,
 i_parent_start    =   1,  83,
 j_parent_start    =   1,  65,
 e_we              = 200, 171,
 e_sn              = 160, 161,
 geog_data_res = 'modis_landuse_20class_30s_with_lakes+default','modis_landuse_20class_30s_with_lakes+default',
 dx = 15000,
 dy = 15000,
 map_proj = 'lambert',
 ref_lat   =  36.60,
 ref_lon   = -98.00,
 truelat1  =  33.0,
 truelat2  =  40.0,
 stand_lon = -98.0,
 geog_data_path = '/project/cpm-perils/geog/WPS_GEOG/',
/

&ungrib
 out_format = 'WPS',
 prefix = 'ERA5',
/

&metgrid
 fg_name = 'ERA5',
 io_form_metgrid = 2,
/
```

## phase1\_2024\_paired\_seasons.csv

[Open the file](inputs/phase1_2024_paired_seasons.csv) · CSV table, 1 KB

| # Phase 1 trial | spring 2024 (job series HX24). Compiled P. Kaplan 2024-06-11 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| # control = ERA5-driven 1 Apr-31 Jul season; warmed = same season rerun with CMIP6 multi-model mean monthly change added to the ERA5 boundary and initial fields |   |   |   |   |   |   |   |   |
| # value = liability-weighted severe-hail days (HAILCAST max &gt;= 25.4 mm) per county per season | counties inside the 3 km grid used in 2024 (no West zone) |   |   |   |   |   |   |   |
| season | run\_control | run\_warmed | control\_region | warmed\_region | control\_central | warmed\_central | control\_east | warmed\_east |
| 2015 | HX24-C15 | HX24-W15 | 2.29 | 2.61 | 2.16 | 3.33 | 2.43 | 1.89 |
| 2016 | HX24-C16 | HX24-W16 | 5.16 | 5.64 | 5.29 | 4.16 | 5.03 | 7.12 |
| 2017 | HX24-C17 | HX24-W17 | 2.81 | 3.43 | 2.57 | 3.25 | 3.05 | 3.61 |
| 2018 | HX24-C18 | HX24-W18 | 5.73 | 4.96 | 6.04 | 5.23 | 5.41 | 4.69 |
| 2019 | HX24-C19 | HX24-W19 | 4.48 | 5.76 | 5.01 | 7.22 | 3.96 | 4.29 |
| 2020 | HX24-C20 | HX24-W20 | 3.07 | 2.47 | 3.17 | 2.19 | 2.98 | 2.75 |
| 2021 | HX24-C21 | HX24-W21 | 7.14 | 8.27 | 6.77 | 7.25 | 7.52 | 9.3 |
| 2022 | HX24-C22 | HX24-W22 | 3.66 | 3.01 | 4.12 | 3.48 | 3.2 | 2.54 |

## pilot\_2019\_hail\_by\_county\_day.csv

[Open the file](inputs/pilot_2019_hail_by_county_day.csv) · CSV table, 379 KB

| date\_12Z | county\_code | state | county | MESH\_mm | P1\_mm | P2\_mm | P3\_mm | P4\_mm | P5\_mm | P6\_mm |
|---|---|---|---|---|---|---|---|---|---|---|
| 2019-04-01 | OK-101 | OK | Garfield | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | OK-102 | OK | Grant | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | OK-103 | OK | Kay | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | OK-104 | OK | Noble | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | OK-105 | OK | Payne | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | OK-106 | OK | Logan | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | OK-107 | OK | Kingfisher | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | OK-108 | OK | Blaine | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | OK-109 | OK | Major | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | OK-110 | OK | Alfalfa | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | OK-111 | OK | Woods | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | OK-112 | OK | Woodward | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | OK-113 | OK | Harper | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | OK-114 | OK | Ellis | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | OK-115 | OK | Dewey | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | OK-116 | OK | Custer | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | OK-117 | OK | Roger Mills | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | OK-118 | OK | Beckham | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | OK-119 | OK | Washita | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | OK-120 | OK | Caddo | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | OK-121 | OK | Canadian | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | OK-122 | OK | Kiowa | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | OK-123 | OK | Grady | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | OK-124 | OK | Jackson | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | OK-126 | OK | Beaver | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | KS-129 | KS | Sumner | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | KS-130 | KS | Harper | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | KS-131 | KS | Barber | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | KS-132 | KS | Comanche | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | KS-133 | KS | Clark | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | KS-134 | KS | Meade | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | KS-135 | KS | Seward | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | KS-138 | KS | Kingman | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | KS-139 | KS | Pratt | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | KS-140 | KS | Kiowa | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | KS-141 | KS | Ford | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | KS-142 | KS | Gray | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | KS-143 | KS | Haskell | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | KS-146 | KS | Sedgwick | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | KS-147 | KS | Reno | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | KS-148 | KS | Stafford | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | KS-149 | KS | Edwards | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | KS-150 | KS | Hodgeman | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | KS-151 | KS | Finney | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | KS-154 | KS | Barton | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | KS-155 | KS | Rice | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | KS-156 | KS | McPherson | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | KS-157 | KS | Harvey | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | KS-158 | KS | Butler | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | KS-159 | KS | Cowley | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | TX-163 | TX | Ochiltree | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | TX-164 | TX | Lipscomb | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | TX-168 | TX | Roberts | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | TX-169 | TX | Hemphill | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | TX-171 | TX | Gray | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-01 | TX-172 | TX | Wheeler | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-02 | OK-101 | OK | Garfield | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-02 | OK-102 | OK | Grant | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2019-04-02 | OK-103 | OK | Kay | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |

… (6,773 more rows in the original file)

## pilot\_log\_2026.xlsx

[Open the file](inputs/pilot_log_2026.xlsx) · Excel workbook, 31 KB

**Sheet: Runs**

| Run | Microphysics (mp\_physics) | hail\_opt | PBL / surface layer | Land surface | Cumulus d01 | Cumulus d02 | Nudging | time\_step d01 (s) | How the season was run | sst\_update | Hail model | Comment |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P1 | Thompson (8) | 0 | MYNN 2.5 / MYNN (5/5) | Noah-MP (4) | New Tiedtke (16) | none (0) | none | 90 | One continuous run 1 Apr-31 Jul. d01 from D01\_OCT18 restart. d02 opened 1 Apr from wrfinput\_d02 made by real.exe from ERA5. | 0 | HAILCAST | One SIGSEGV 20 May, window 16-26 May rerun at 75 s |
| P2 | WSM6 (6) | 1 | YSU / revised MM5 (1/1) | Noah-MP (4) | New Tiedtke (16) | Grell-Freitas (3) | none | 90 | As P1 | 0 | HAILCAST | One SIGSEGV 26 May. Season count closest to radar of the first three |
| P3 | Morrison (10) | 1 | YSU / revised MM5 (1/1) | Noah-MP (4) | New Tiedtke (16) | none (0) | none | 90 | As P1 | 0 | HAILCAST | SIGSEGV 20 May and 24 Jun |
| P4 | Thompson (8) | 0 | MYNN 2.5 / MYNN (5/5) | Noah-MP (4) | New Tiedtke (16) | none (0) | none | 75 | 41 segments of 84 h. d01 and d02 both started from ERA5 every 72 h, first 12 h of each segment dropped. | 0 | HAILCAST | Best scores so far. No failures |
| P5 | Morrison (10) | 1 | YSU / revised MM5 (1/1) | Noah-MP (4) | New Tiedtke (16) | none (0) | spectral, d01 only: u, v, T, geopotential above the PBL, waves 3 x 2, coefficients 3.0E-4 | 90 | As P1 | 0 | HAILCAST | SIGSEGV 20 May, 16 Jun, 17 Jul |
| P6 | Morrison (10) | 1 | YSU / revised MM5 (1/1) | Noah-MP (4) | New Tiedtke (16) | none (0) | as P5 | 75 | As P1 | 0 | HAILCAST | Clean, one job. No failures |
| All runs: ERA5 boundaries every 6 h, 51 levels, 15 km / 3 km, grids as in namelist.wps.P1, season 1 Apr-31 Jul 2019. Job costs are in the sacct export. P. Kaplan, last edit 14 Oct 2026. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Station\_bias**

| Run | Variable | Apr | May | Jun | Jul | Season |
|---|---|---|---|---|---|---|
| P1 | Daily max T, C | 0.32 | 0.58 | 1.12 | 1.64 | 0.92 |
| P1 | Daily min T, C | 0.41 | 0.5 | 0.71 | 0.95 | 0.64 |
| P1 | Mean dewpoint, C | -0.46 | -0.63 | -1.32 | -1.81 | -1.06 |
| P2 | Daily max T, C | -0.82 | -1.13 | -1.41 | -1.58 | -1.23 |
| P2 | Daily min T, C | 1.02 | 1.21 | 1.49 | 1.63 | 1.34 |
| P2 | Mean dewpoint, C | 0.46 | 0.82 | 1.21 | 1.43 | 0.98 |
| P3 | Daily max T, C | -0.35 | -0.39 | 0.29 | 0.69 | 0.06 |
| P3 | Daily min T, C | 0.16 | 0.22 | 0.44 | 0.64 | 0.36 |
| P3 | Mean dewpoint, C | 0.12 | 0.01 | -0.52 | -0.8 | -0.3 |
| P4 | Daily max T, C | -0.2 | -0.22 | 0.13 | 0.24 | -0.01 |
| P4 | Daily min T, C | 0.09 | 0.1 | 0.3 | 0.16 | 0.16 |
| P4 | Mean dewpoint, C | -0.03 | 0 | -0.1 | -0.18 | -0.08 |
| P5 | Daily max T, C | -0.39 | -0.25 | 0.19 | 0.47 | 0 |
| P5 | Daily min T, C | 0.15 | 0.22 | 0.27 | 0.53 | 0.29 |
| P5 | Mean dewpoint, C | 0.12 | 0.02 | -0.43 | -0.62 | -0.23 |
| P6 | Daily max T, C | -0.41 | -0.25 | 0.01 | 0.53 | -0.03 |
| P6 | Daily min T, C | 0.13 | 0.27 | 0.29 | 0.37 | 0.27 |
| P6 | Mean dewpoint, C | 0.05 | -0.01 | -0.36 | -0.65 | -0.24 |
| Model minus station mean, 71 Mesonet / KS Mesonet sites inside the 3 km grid, 2019. |   |   |   |   |   |   |

**Sheet: Rain\_by\_hour**

| Hour (CST) | Stage IV | P1 | P2 | P3 | P4 | P5 | P6 |
|---|---|---|---|---|---|---|---|
| 0 | 0.132 | 0.093 | 0.055 | 0.117 | 0.124 | 0.12 | 0.123 |
| 1 | 0.134 | 0.095 | 0.056 | 0.124 | 0.132 | 0.13 | 0.127 |
| 2 | 0.13 | 0.091 | 0.057 | 0.136 | 0.125 | 0.134 | 0.137 |
| 3 | 0.122 | 0.08 | 0.055 | 0.129 | 0.126 | 0.134 | 0.13 |
| 4 | 0.109 | 0.066 | 0.051 | 0.124 | 0.102 | 0.128 | 0.128 |
| 5 | 0.095 | 0.059 | 0.048 | 0.121 | 0.087 | 0.105 | 0.105 |
| 6 | 0.08 | 0.047 | 0.044 | 0.097 | 0.076 | 0.093 | 0.089 |
| 7 | 0.066 | 0.041 | 0.045 | 0.086 | 0.065 | 0.081 | 0.082 |
| 8 | 0.054 | 0.035 | 0.045 | 0.07 | 0.052 | 0.071 | 0.067 |
| 9 | 0.045 | 0.031 | 0.052 | 0.059 | 0.044 | 0.059 | 0.054 |
| 10 | 0.039 | 0.029 | 0.062 | 0.051 | 0.037 | 0.048 | 0.045 |
| 11 | 0.035 | 0.029 | 0.084 | 0.043 | 0.035 | 0.038 | 0.04 |
| 12 | 0.033 | 0.028 | 0.113 | 0.04 | 0.035 | 0.037 | 0.038 |
| 13 | 0.034 | 0.034 | 0.151 | 0.04 | 0.035 | 0.037 | 0.041 |
| 14 | 0.04 | 0.038 | 0.189 | 0.043 | 0.041 | 0.041 | 0.042 |
| 15 | 0.049 | 0.049 | 0.192 | 0.056 | 0.053 | 0.048 | 0.052 |
| 16 | 0.06 | 0.062 | 0.21 | 0.064 | 0.06 | 0.063 | 0.062 |
| 17 | 0.073 | 0.076 | 0.188 | 0.077 | 0.076 | 0.07 | 0.076 |
| 18 | 0.084 | 0.085 | 0.157 | 0.087 | 0.084 | 0.081 | 0.087 |
| 19 | 0.094 | 0.093 | 0.118 | 0.091 | 0.091 | 0.085 | 0.096 |
| 20 | 0.101 | 0.093 | 0.092 | 0.089 | 0.097 | 0.093 | 0.094 |
| 21 | 0.109 | 0.101 | 0.072 | 0.098 | 0.103 | 0.096 | 0.095 |
| 22 | 0.118 | 0.093 | 0.064 | 0.094 | 0.119 | 0.107 | 0.104 |
| 23 | 0.126 | 0.109 | 0.061 | 0.111 | 0.125 | 0.111 | 0.11 |
| Mean rain rate, mm per hour, May-July 2019, all land points of the 3 km grid. |   |   |   |   |   |   |   |

**Sheet: Soil\_d01**

| date | REF\_OCT14 0-10 | REF\_OCT14 10-40 | REF\_OCT14 40-100 | REF\_OCT14 100-200 | OCT18 0-10 | OCT18 10-40 | OCT18 40-100 | OCT18 100-200 | JAN19 0-10 | JAN19 10-40 | JAN19 40-100 | JAN19 100-200 | MAR19 0-10 | MAR19 10-40 | MAR19 40-100 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2018-10-01 | 0.27 | 0.2912 | 0.2568 | 0.2877 | 0.304 | 0.3323 | 0.3027 | 0.3254 |   |   |   |   |   |   |   |
| 2018-10-02 | 0.2713 | 0.2883 | 0.257 | 0.2875 | 0.3024 | 0.3274 | 0.3026 | 0.3257 |   |   |   |   |   |   |   |
| 2018-10-03 | 0.2743 | 0.2833 | 0.2566 | 0.2874 | 0.3026 | 0.3212 | 0.3005 | 0.3253 |   |   |   |   |   |   |   |
| 2018-10-04 | 0.2752 | 0.2803 | 0.2567 | 0.2873 | 0.3019 | 0.3181 | 0.3018 | 0.3262 |   |   |   |   |   |   |   |
| 2018-10-05 | 0.2776 | 0.2793 | 0.2566 | 0.2874 | 0.3013 | 0.3154 | 0.2987 | 0.326 |   |   |   |   |   |   |   |
| 2018-10-06 | 0.2787 | 0.2778 | 0.2566 | 0.2874 | 0.3001 | 0.312 | 0.2988 | 0.325 |   |   |   |   |   |   |   |
| 2018-10-07 | 0.2772 | 0.2778 | 0.2565 | 0.2873 | 0.2977 | 0.3111 | 0.2988 | 0.3251 |   |   |   |   |   |   |   |
| 2018-10-08 | 0.2769 | 0.2781 | 0.2567 | 0.2874 | 0.296 | 0.3099 | 0.2975 | 0.3246 |   |   |   |   |   |   |   |
| 2018-10-09 | 0.2759 | 0.2781 | 0.2569 | 0.2874 | 0.2939 | 0.3094 | 0.2972 | 0.3246 |   |   |   |   |   |   |   |
| 2018-10-10 | 0.2755 | 0.2779 | 0.2568 | 0.2873 | 0.2908 | 0.3089 | 0.2972 | 0.3247 |   |   |   |   |   |   |   |
| 2018-10-11 | 0.2751 | 0.2774 | 0.2566 | 0.2873 | 0.2898 | 0.3073 | 0.2957 | 0.3247 |   |   |   |   |   |   |   |
| 2018-10-12 | 0.2738 | 0.2767 | 0.2562 | 0.2873 | 0.286 | 0.3056 | 0.2943 | 0.323 |   |   |   |   |   |   |   |
| 2018-10-13 | 0.2742 | 0.2768 | 0.2557 | 0.2873 | 0.2872 | 0.3052 | 0.2936 | 0.3233 |   |   |   |   |   |   |   |
| 2018-10-14 | 0.2765 | 0.2768 | 0.2552 | 0.2873 | 0.2879 | 0.3039 | 0.2931 | 0.323 |   |   |   |   |   |   |   |
| 2018-10-15 | 0.2802 | 0.2771 | 0.255 | 0.2872 | 0.2914 | 0.3043 | 0.2909 | 0.3234 |   |   |   |   |   |   |   |
| 2018-10-16 | 0.2837 | 0.2778 | 0.2549 | 0.2871 | 0.293 | 0.303 | 0.2914 | 0.3228 |   |   |   |   |   |   |   |
| 2018-10-17 | 0.2852 | 0.2777 | 0.2547 | 0.2871 | 0.2936 | 0.3014 | 0.2906 | 0.3215 |   |   |   |   |   |   |   |
| 2018-10-18 | 0.2837 | 0.2771 | 0.2548 | 0.2872 | 0.2917 | 0.3008 | 0.2901 | 0.3229 |   |   |   |   |   |   |   |
| 2018-10-19 | 0.2819 | 0.2768 | 0.2549 | 0.2872 | 0.2902 | 0.3009 | 0.2903 | 0.321 |   |   |   |   |   |   |   |
| 2018-10-20 | 0.2804 | 0.2758 | 0.2549 | 0.2871 | 0.2871 | 0.2984 | 0.2883 | 0.3219 |   |   |   |   |   |   |   |
| 2018-10-21 | 0.2791 | 0.2747 | 0.2548 | 0.2871 | 0.2843 | 0.2965 | 0.288 | 0.3204 |   |   |   |   |   |   |   |
| 2018-10-22 | 0.2793 | 0.2737 | 0.2548 | 0.2871 | 0.2858 | 0.2957 | 0.2873 | 0.3216 |   |   |   |   |   |   |   |
| 2018-10-23 | 0.2787 | 0.2719 | 0.2548 | 0.2871 | 0.285 | 0.2916 | 0.2875 | 0.3201 |   |   |   |   |   |   |   |
| 2018-10-24 | 0.2782 | 0.2701 | 0.2549 | 0.2871 | 0.2834 | 0.2898 | 0.287 | 0.3204 |   |   |   |   |   |   |   |
| 2018-10-25 | 0.2774 | 0.2672 | 0.255 | 0.2871 | 0.2822 | 0.2874 | 0.2857 | 0.32 |   |   |   |   |   |   |   |
| 2018-10-26 | 0.2755 | 0.2644 | 0.2551 | 0.2871 | 0.2794 | 0.283 | 0.2848 | 0.3204 |   |   |   |   |   |   |   |
| 2018-10-27 | 0.2734 | 0.2623 | 0.2553 | 0.2871 | 0.278 | 0.2801 | 0.2842 | 0.319 |   |   |   |   |   |   |   |
| 2018-10-28 | 0.2712 | 0.2607 | 0.2554 | 0.2872 | 0.2746 | 0.2792 | 0.2848 | 0.3191 |   |   |   |   |   |   |   |
| 2018-10-29 | 0.2692 | 0.2593 | 0.2555 | 0.2874 | 0.2727 | 0.2767 | 0.2849 | 0.3194 |   |   |   |   |   |   |   |
| 2018-10-30 | 0.2678 | 0.2577 | 0.2556 | 0.2875 | 0.271 | 0.2742 | 0.2839 | 0.32 |   |   |   |   |   |   |   |
| 2018-10-31 | 0.2674 | 0.256 | 0.2558 | 0.2875 | 0.2705 | 0.2717 | 0.2835 | 0.3191 |   |   |   |   |   |   |   |
| 2018-11-01 | 0.2668 | 0.254 | 0.2559 | 0.2876 | 0.2706 | 0.2698 | 0.2848 | 0.3185 |   |   |   |   |   |   |   |
| 2018-11-02 | 0.2675 | 0.2524 | 0.2561 | 0.2877 | 0.2705 | 0.2672 | 0.2835 | 0.3208 |   |   |   |   |   |   |   |
| 2018-11-03 | 0.2681 | 0.2513 | 0.2564 | 0.2878 | 0.2698 | 0.2652 | 0.283 | 0.3184 |   |   |   |   |   |   |   |
| 2018-11-04 | 0.2687 | 0.2505 | 0.2568 | 0.288 | 0.2703 | 0.2633 | 0.2832 | 0.3185 |   |   |   |   |   |   |   |
| 2018-11-05 | 0.2688 | 0.2504 | 0.2572 | 0.2881 | 0.2707 | 0.2643 | 0.2825 | 0.3186 |   |   |   |   |   |   |   |
| 2018-11-06 | 0.269 | 0.2504 | 0.2575 | 0.2883 | 0.2709 | 0.2636 | 0.2832 | 0.319 |   |   |   |   |   |   |   |
| 2018-11-07 | 0.2687 | 0.2508 | 0.2578 | 0.2884 | 0.271 | 0.2645 | 0.2835 | 0.3186 |   |   |   |   |   |   |   |
| 2018-11-08 | 0.2682 | 0.2506 | 0.258 | 0.2886 | 0.269 | 0.2627 | 0.2831 | 0.3194 |   |   |   |   |   |   |   |
| 2018-11-09 | 0.2686 | 0.2503 | 0.2581 | 0.2887 | 0.2705 | 0.262 | 0.2828 | 0.319 |   |   |   |   |   |   |   |
| 2018-11-10 | 0.2672 | 0.2507 | 0.2583 | 0.2888 | 0.2679 | 0.2616 | 0.2829 | 0.3179 |   |   |   |   |   |   |   |
| 2018-11-11 | 0.2669 | 0.2511 | 0.2584 | 0.289 | 0.2675 | 0.2624 | 0.2812 | 0.3186 |   |   |   |   |   |   |   |
| 2018-11-12 | 0.2667 | 0.252 | 0.2587 | 0.2891 | 0.2666 | 0.2629 | 0.2824 | 0.3185 |   |   |   |   |   |   |   |
| 2018-11-13 | 0.2665 | 0.2532 | 0.2588 | 0.2892 | 0.2682 | 0.2642 | 0.2824 | 0.3179 |   |   |   |   |   |   |   |
| 2018-11-14 | 0.2669 | 0.2546 | 0.2589 | 0.2893 | 0.2679 | 0.2659 | 0.2816 | 0.3197 |   |   |   |   |   |   |   |
| 2018-11-15 | 0.2672 | 0.2567 | 0.259 | 0.2894 | 0.2676 | 0.2677 | 0.2818 | 0.3176 |   |   |   |   |   |   |   |
| 2018-11-16 | 0.2675 | 0.259 | 0.2591 | 0.2896 | 0.2686 | 0.2681 | 0.2801 | 0.3198 |   |   |   |   |   |   |   |
| 2018-11-17 | 0.2679 | 0.2612 | 0.2591 | 0.2897 | 0.2699 | 0.2698 | 0.28 | 0.3188 |   |   |   |   |   |   |   |
| 2018-11-18 | 0.2667 | 0.2633 | 0.2591 | 0.2899 | 0.2682 | 0.2724 | 0.2805 | 0.3188 |   |   |   |   |   |   |   |
| 2018-11-19 | 0.2649 | 0.2654 | 0.2592 | 0.29 | 0.265 | 0.2748 | 0.2799 | 0.3184 |   |   |   |   |   |   |   |
| 2018-11-20 | 0.2639 | 0.2672 | 0.2592 | 0.2902 | 0.2651 | 0.2762 | 0.2795 | 0.3169 |   |   |   |   |   |   |   |
| 2018-11-21 | 0.263 | 0.269 | 0.2592 | 0.2903 | 0.2634 | 0.2775 | 0.2798 | 0.3174 |   |   |   |   |   |   |   |
| 2018-11-22 | 0.2639 | 0.2707 | 0.2592 | 0.2904 | 0.2639 | 0.2794 | 0.2802 | 0.3181 |   |   |   |   |   |   |   |
| 2018-11-23 | 0.2644 | 0.2729 | 0.2593 | 0.2905 | 0.2646 | 0.2808 | 0.2788 | 0.3173 |   |   |   |   |   |   |   |
| 2018-11-24 | 0.264 | 0.275 | 0.2594 | 0.2906 | 0.265 | 0.2832 | 0.2791 | 0.3174 |   |   |   |   |   |   |   |
| 2018-11-25 | 0.2634 | 0.2774 | 0.2595 | 0.2908 | 0.2646 | 0.2848 | 0.2783 | 0.318 |   |   |   |   |   |   |   |
| 2018-11-26 | 0.2628 | 0.2792 | 0.2596 | 0.2909 | 0.2633 | 0.2869 | 0.2791 | 0.3179 |   |   |   |   |   |   |   |
| 2018-11-27 | 0.2629 | 0.2804 | 0.2598 | 0.291 | 0.2625 | 0.2877 | 0.2787 | 0.3177 |   |   |   |   |   |   |   |
| 2018-11-28 | 0.2629 | 0.2814 | 0.2599 | 0.2912 | 0.2638 | 0.2872 | 0.2779 | 0.3175 |   |   |   |   |   |   |   |

… (245 more rows and more columns in the original file)

**Sheet: Output\_files**

| Group in wrfout\_d02 | Fields | 2-D slices per file | MB per file |
|---|---|---|---|
| 3-D winds, temperature, pressure, geopotential | U V W T P PB PH PHB | 400 | 44 |
| 3-D water vapour | QVAPOR | 50 | 5.5 |
| 3-D hydrometeor mass and number | QCLOUD QRAIN QICE QSNOW QGRAUP and number fields | 500 | 55.1 |
| 3-D radiation, cloud fraction, turbulence, nudging tendencies | RTHRATEN CLDFRA EL\_PBL TKE\_PBL EXCH\_H and others | 600 | 66.1 |
| Soil, 4 levels | TSLB SMOIS SH2O | 12 | 1.3 |
| 2-D surface, fluxes, rain, static | T2 Q2 U10 V10 PSFC RAINC RAINNC HFX LH PBLH TSK and others | 88 | 9.7 |
| 2-D hail and storm | HAILCAST\_DIAM\_MAX HAILCAST\_DIAM\_MEAN HAILCAST\_DIAM\_STD UP\_HELI\_MAX W\_UP\_MAX W\_DN\_MAX WSPD10MAX REFD\_MAX GRPL\_MAX and others | 14 | 1.5 |
| Total, one hourly wrfout\_d02 file |   | 1664 | 183.2 |
| Uncompressed 32-bit netCDF. Pilot season = 2,928 hourly d02 files. |   |   |   |
| wrfout\_d01 is the same field list on 200 x 160, every 3 h, 213.0 MB per file. |   |   |   |
| wrfrst pair (d01 + d02) 1.9 GB on the pilot grid, written every 5 days. |   |   |   |
| No auxhist streams or iofields file used in the pilots. |   |   |   |

## rsl.error.0000\_P5\_nest\_a.txt

[Open the file](inputs/rsl.error.0000_P5_nest_a.txt) · text, 67 KB

```
taskid: 0 hostname: cn0417
 module_io_quilt_old.F        2931 F
 Quilting with   1 groups of   0 I/O tasks.
 Ntasks in X            8 , ntasks in Y           16
  WRF V4.5.2 MODEL
 *************************************
 Parent domain
 ids,ide,jds,jde            1         200           1         160
 *************************************
 Nesting domain
 ids,ide,jds,jde            1         171           1         161
 INTERMEDIATE domain
 ids,ide,jds,jde           78         122          60         102
 *************************************
DYNAMICS OPTION: Eulerian Mass Coordinate
   ... [lines for 2019-04-01 to 2019-05-20_18:00 cut, P. Kaplan 18 Aug 2026] ...
Timing for main: time 2019-05-20_18:00:18 on domain   2:    0.07044 elapsed seconds
Timing for main: time 2019-05-20_18:00:36 on domain   2:    0.05498 elapsed seconds
Timing for main: time 2019-05-20_18:00:54 on domain   2:    0.06131 elapsed seconds
Timing for main: time 2019-05-20_18:01:12 on domain   2:    0.05294 elapsed seconds
Timing for main: time 2019-05-20_18:01:30 on domain   2:    0.05740 elapsed seconds
Timing for main: time 2019-05-20_18:01:30 on domain   1:    0.39206 elapsed seconds
Timing for main: time 2019-05-20_18:01:48 on domain   2:    0.05541 elapsed seconds
Timing for main: time 2019-05-20_18:02:06 on domain   2:    0.05820 elapsed seconds
Timing for main: time 2019-05-20_18:02:24 on domain   2:    0.05253 elapsed seconds
Timing for main: time 2019-05-20_18:02:42 on domain   2:    0.05417 elapsed seconds
Timing for main: time 2019-05-20_18:03:00 on domain   2:    0.05588 elapsed seconds
Timing for main: time 2019-05-20_18:03:00 on domain   1:    0.34485 elapsed seconds
Timing for main: time 2019-05-20_18:03:18 on domain   2:    0.05628 elapsed seconds
Timing for main: time 2019-05-20_18:03:36 on domain   2:    0.05786 elapsed seconds
Timing for main: time 2019-05-20_18:03:54 on domain   2:    0.05244 elapsed seconds
Timing for main: time 2019-05-20_18:04:12 on domain   2:    0.05367 elapsed seconds
Timing for main: time 2019-05-20_18:04:30 on domain   2:    0.05801 elapsed seconds
Timing for main: time 2019-05-20_18:04:30 on domain   1:    0.34229 elapsed seconds
Timing for main: time 2019-05-20_18:04:48 on domain   2:    0.05598 elapsed seconds
Timing for main: time 2019-05-20_18:05:06 on domain   2:    0.05754 elapsed seconds
Timing for main: time 2019-05-20_18:05:24 on domain   2:    0.05177 elapsed seconds
Timing for main: time 2019-05-20_18:05:42 on domain   2:    0.05374 elapsed seconds
Timing for main: time 2019-05-20_18:06:00 on domain   2:    0.05592 elapsed seconds
Timing for main: time 2019-05-20_18:06:00 on domain   1:    0.33718 elapsed seconds
Timing for main: time 2019-05-20_18:06:18 on domain   2:    0.05471 elapsed seconds
Timing for main: time 2019-05-20_18:06:36 on domain   2:    0.05602 elapsed seconds
Timing for main: time 2019-05-20_18:06:54 on domain   2:    0.05480 elapsed seconds
Timing for main: time 2019-05-20_18:07:12 on domain   2:    0.05557 elapsed seconds
Timing for main: time 2019-05-20_18:07:30 on domain   2:    0.05618 elapsed seconds
Timing for main: time 2019-05-20_18:07:30 on domain   1:    0.34514 elapsed seconds
Timing for main: time 2019-05-20_18:07:48 on domain   2:    0.05920 elapsed seconds
Timing for main: time 2019-05-20_18:08:06 on domain   2:    0.05533 elapsed seconds
Timing for main: time 2019-05-20_18:08:24 on domain   2:    0.05448 elapsed seconds
Timing for main: time 2019-05-20_18:08:42 on domain   2:    0.05785 elapsed seconds
Timing for main: time 2019-05-20_18:09:00 on domain   2:    0.05710 elapsed seconds
Timing for main: time 2019-05-20_18:09:00 on domain   1:    0.34971 elapsed seconds
Timing for main: time 2019-05-20_18:09:18 on domain   2:    0.05432 elapsed seconds
Timing for main: time 2019-05-20_18:09:36 on domain   2:    0.05737 elapsed seconds
Timing for main: time 2019-05-20_18:09:54 on domain   2:    0.05781 elapsed seconds
Timing for main: time 2019-05-20_18:10:12 on domain   2:    0.05260 elapsed seconds
Timing for main: time 2019-05-20_18:10:30 on domain   2:    0.05810 elapsed seconds
Timing for main: time 2019-05-20_18:10:30 on domain   1:    0.34532 elapsed seconds
Timing for main: time 2019-05-20_18:10:48 on domain   2:    0.05464 elapsed seconds
Timing for main: time 2019-05-20_18:11:06 on domain   2:    0.05301 elapsed seconds
Timing for main: time 2019-05-20_18:11:24 on domain   2:    0.05543 elapsed seconds
Timing for main: time 2019-05-20_18:11:42 on domain   2:    0.05598 elapsed seconds
Timing for main: time 2019-05-20_18:12:00 on domain   2:    0.05537 elapsed seconds
Timing for main: time 2019-05-20_18:12:00 on domain   1:    0.33733 elapsed seconds
Timing for main: time 2019-05-20_18:12:18 on domain   2:    0.05375 elapsed seconds
Timing for main: time 2019-05-20_18:12:36 on domain   2:    0.05749 elapsed seconds
Timing for main: time 2019-05-20_18:12:54 on domain   2:    0.05620 elapsed seconds
Timing for main: time 2019-05-20_18:13:12 on domain   2:    0.05666 elapsed seconds
Timing for main: time 2019-05-20_18:13:30 on domain   2:    0.05734 elapsed seconds
Timing for main: time 2019-05-20_18:13:30 on domain   1:    0.34810 elapsed seconds
Timing for main: time 2019-05-20_18:13:48 on domain   2:    0.05951 elapsed seconds
Timing for main: time 2019-05-20_18:14:06 on domain   2:    0.05596 elapsed seconds
Timing for main: time 2019-05-20_18:14:24 on domain   2:    0.05559 elapsed seconds
Timing for main: time 2019-05-20_18:14:42 on domain   2:    0.05422 elapsed seconds
Timing for main: time 2019-05-20_18:15:00 on domain   2:    0.05659 elapsed seconds
Timing for main: time 2019-05-20_18:15:00 on domain   1:    0.34766 elapsed seconds
Timing for main: time 2019-05-20_18:15:18 on domain   2:    0.06811 elapsed seconds
Timing for main: time 2019-05-20_18:15:36 on domain   2:    0.05604 elapsed seconds
Timing for main: time 2019-05-20_18:15:54 on domain   2:    0.05607 elapsed seconds
Timing for main: time 2019-05-20_18:16:12 on domain   2:    0.06330 elapsed seconds
Timing for main: time 2019-05-20_18:16:30 on domain   2:    0.05510 elapsed seconds
Timing for main: time 2019-05-20_18:16:30 on domain   1:    0.39631 elapsed seconds
Timing for main: time 2019-05-20_18:16:48 on domain   2:    0.05690 elapsed seconds
Timing for main: time 2019-05-20_18:17:06 on domain   2:    0.05592 elapsed seconds
Timing for main: time 2019-05-20_18:17:24 on domain   2:    0.05690 elapsed seconds
Timing for main: time 2019-05-20_18:17:42 on domain   2:    0.05681 elapsed seconds
Timing for main: time 2019-05-20_18:18:00 on domain   2:    0.05604 elapsed seconds
Timing for main: time 2019-05-20_18:18:00 on domain   1:    0.34734 elapsed seconds
Timing for main: time 2019-05-20_18:18:18 on domain   2:    0.05537 elapsed seconds
Timing for main: time 2019-05-20_18:18:36 on domain   2:    0.05535 elapsed seconds
Timing for main: time 2019-05-20_18:18:54 on domain   2:    0.05665 elapsed seconds
Timing for main: time 2019-05-20_18:19:12 on domain   2:    0.05587 elapsed seconds
Timing for main: time 2019-05-20_18:19:30 on domain   2:    0.05799 elapsed seconds
Timing for main: time 2019-05-20_18:19:30 on domain   1:    0.34919 elapsed seconds
Timing for main: time 2019-05-20_18:19:48 on domain   2:    0.05599 elapsed seconds
Timing for main: time 2019-05-20_18:20:06 on domain   2:    0.05552 elapsed seconds
Timing for main: time 2019-05-20_18:20:24 on domain   2:    0.05869 elapsed seconds
Timing for main: time 2019-05-20_18:20:42 on domain   2:    0.05596 elapsed seconds
Timing for main: time 2019-05-20_18:21:00 on domain   2:    0.05651 elapsed seconds
Timing for main: time 2019-05-20_18:21:00 on domain   1:    0.34719 elapsed seconds
Timing for main: time 2019-05-20_18:21:18 on domain   2:    0.05636 elapsed seconds
Timing for main: time 2019-05-20_18:21:36 on domain   2:    0.05864 elapsed seconds
Timing for main: time 2019-05-20_18:21:54 on domain   2:    0.05786 elapsed seconds
Timing for main: time 2019-05-20_18:22:12 on domain   2:    0.05396 elapsed seconds
Timing for main: time 2019-05-20_18:22:30 on domain   2:    0.05443 elapsed seconds
Timing for main: time 2019-05-20_18:22:30 on domain   1:    0.34572 elapsed seconds
Timing for main: time 2019-05-20_18:22:48 on domain   2:    0.05551 elapsed seconds
Timing for main: time 2019-05-20_18:23:06 on domain   2:    0.05748 elapsed seconds
Timing for main: time 2019-05-20_18:23:24 on domain   2:    0.05192 elapsed seconds
Timing for main: time 2019-05-20_18:23:42 on domain   2:    0.05863 elapsed seconds
Timing for main: time 2019-05-20_18:24:00 on domain   2:    0.05385 elapsed seconds
Timing for main: time 2019-05-20_18:24:00 on domain   1:    0.34468 elapsed seconds
Timing for main: time 2019-05-20_18:24:18 on domain   2:    0.05363 elapsed seconds
Timing for main: time 2019-05-20_18:24:36 on domain   2:    0.05570 elapsed seconds
Timing for main: time 2019-05-20_18:24:54 on domain   2:    0.05780 elapsed seconds
Timing for main: time 2019-05-20_18:25:12 on domain   2:    0.05617 elapsed seconds
Timing for main: time 2019-05-20_18:25:30 on domain   2:    0.05840 elapsed seconds
Timing for main: time 2019-05-20_18:25:30 on domain   1:    0.35188 elapsed seconds
Timing for main: time 2019-05-20_18:25:48 on domain   2:    0.05508 elapsed seconds
Timing for main: time 2019-05-20_18:26:06 on domain   2:    0.05419 elapsed seconds
Timing for main: time 2019-05-20_18:26:24 on domain   2:    0.05381 elapsed seconds
Timing for main: time 2019-05-20_18:26:42 on domain   2:    0.05315 elapsed seconds
Timing for main: time 2019-05-20_18:27:00 on domain   2:    0.05557 elapsed seconds
Timing for main: time 2019-05-20_18:27:00 on domain   1:    0.33393 elapsed seconds
Timing for main: time 2019-05-20_18:27:18 on domain   2:    0.05090 elapsed seconds
Timing for main: time 2019-05-20_18:27:36 on domain   2:    0.05483 elapsed seconds
Timing for main: time 2019-05-20_18:27:54 on domain   2:    0.05926 elapsed seconds
Timing for main: time 2019-05-20_18:28:12 on domain   2:    0.05662 elapsed seconds
Timing for main: time 2019-05-20_18:28:30 on domain   2:    0.05356 elapsed seconds
Timing for main: time 2019-05-20_18:28:30 on domain   1:    0.33870 elapsed seconds
Timing for main: time 2019-05-20_18:28:48 on domain   2:    0.05768 elapsed seconds
Timing for main: time 2019-05-20_18:29:06 on domain   2:    0.05650 elapsed seconds
Timing for main: time 2019-05-20_18:29:24 on domain   2:    0.05528 elapsed seconds
Timing for main: time 2019-05-20_18:29:42 on domain   2:    0.05829 elapsed seconds
Timing for main: time 2019-05-20_18:30:00 on domain   2:    0.05668 elapsed seconds
Timing for main: time 2019-05-20_18:30:00 on domain   1:    0.34892 elapsed seconds
Timing for main: time 2019-05-20_18:30:18 on domain   2:    0.06958 elapsed seconds
Timing for main: time 2019-05-20_18:30:36 on domain   2:    0.05670 elapsed seconds
Timing for main: time 2019-05-20_18:30:54 on domain   2:    0.05860 elapsed seconds
Timing for main: time 2019-05-20_18:31:12 on domain   2:    0.05397 elapsed seconds
Timing for main: time 2019-05-20_18:31:30 on domain   2:    0.05583 elapsed seconds
Timing for main: time 2019-05-20_18:31:30 on domain   1:    0.38936 elapsed seconds
Timing for main: time 2019-05-20_18:31:48 on domain   2:    0.05215 elapsed seconds
Timing for main: time 2019-05-20_18:32:06 on domain   2:    0.05477 elapsed seconds
Timing for main: time 2019-05-20_18:32:24 on domain   2:    0.05294 elapsed seconds
Timing for main: time 2019-05-20_18:32:42 on domain   2:    0.05630 elapsed seconds
Timing for main: time 2019-05-20_18:33:00 on domain   2:    0.05570 elapsed seconds
Timing for main: time 2019-05-20_18:33:00 on domain   1:    0.33767 elapsed seconds
Timing for main: time 2019-05-20_18:33:18 on domain   2:    0.05659 elapsed seconds
Timing for main: time 2019-05-20_18:33:36 on domain   2:    0.05291 elapsed seconds
Timing for main: time 2019-05-20_18:33:54 on domain   2:    0.05605 elapsed seconds
Timing for main: time 2019-05-20_18:34:12 on domain   2:    0.05695 elapsed seconds
Timing for main: time 2019-05-20_18:34:30 on domain   2:    0.05791 elapsed seconds
Timing for main: time 2019-05-20_18:34:30 on domain   1:    0.34568 elapsed seconds
Timing for main: time 2019-05-20_18:34:48 on domain   2:    0.05490 elapsed seconds
Timing for main: time 2019-05-20_18:35:06 on domain   2:    0.05654 elapsed seconds
Timing for main: time 2019-05-20_18:35:24 on domain   2:    0.05869 elapsed seconds
Timing for main: time 2019-05-20_18:35:42 on domain   2:    0.05653 elapsed seconds
Timing for main: time 2019-05-20_18:36:00 on domain   2:    0.05276 elapsed seconds
Timing for main: time 2019-05-20_18:36:00 on domain   1:    0.34562 elapsed seconds
Timing for main: time 2019-05-20_18:36:18 on domain   2:    0.05616 elapsed seconds
Timing for main: time 2019-05-20_18:36:36 on domain   2:    0.05610 elapsed seconds
Timing for main: time 2019-05-20_18:36:54 on domain   2:    0.05526 elapsed seconds
Timing for main: time 2019-05-20_18:37:12 on domain   2:    0.05615 elapsed seconds
Timing for main: time 2019-05-20_18:37:30 on domain   2:    0.05627 elapsed seconds
Timing for main: time 2019-05-20_18:37:30 on domain   1:    0.34236 elapsed seconds
Timing for main: time 2019-05-20_18:37:48 on domain   2:    0.05764 elapsed seconds
Timing for main: time 2019-05-20_18:38:06 on domain   2:    0.05550 elapsed seconds
Timing for main: time 2019-05-20_18:38:24 on domain   2:    0.05582 elapsed seconds
Timing for main: time 2019-05-20_18:38:42 on domain   2:    0.05531 elapsed seconds
Timing for main: time 2019-05-20_18:39:00 on domain   2:    0.05886 elapsed seconds
Timing for main: time 2019-05-20_18:39:00 on domain   1:    0.35036 elapsed seconds
Timing for main: time 2019-05-20_18:39:18 on domain   2:    0.05896 elapsed seconds
Timing for main: time 2019-05-20_18:39:36 on domain   2:    0.05547 elapsed seconds
Timing for main: time 2019-05-20_18:39:54 on domain   2:    0.05337 elapsed seconds
Timing for main: time 2019-05-20_18:40:12 on domain   2:    0.05550 elapsed seconds
Timing for main: time 2019-05-20_18:40:30 on domain   2:    0.05828 elapsed seconds
Timing for main: time 2019-05-20_18:40:30 on domain   1:    0.34927 elapsed seconds
Timing for main: time 2019-05-20_18:40:48 on domain   2:    0.05439 elapsed seconds
Timing for main: time 2019-05-20_18:41:06 on domain   2:    0.05856 elapsed seconds
Timing for main: time 2019-05-20_18:41:24 on domain   2:    0.05327 elapsed seconds
Timing for main: time 2019-05-20_18:41:42 on domain   2:    0.05587 elapsed seconds
Timing for main: time 2019-05-20_18:42:00 on domain   2:    0.05628 elapsed seconds
Timing for main: time 2019-05-20_18:42:00 on domain   1:    0.34649 elapsed seconds
Timing for main: time 2019-05-20_18:42:18 on domain   2:    0.05238 elapsed seconds
Timing for main: time 2019-05-20_18:42:36 on domain   2:    0.05316 elapsed seconds
Timing for main: time 2019-05-20_18:42:54 on domain   2:    0.05153 elapsed seconds
Timing for main: time 2019-05-20_18:43:12 on domain   2:    0.05407 elapsed seconds
Timing for main: time 2019-05-20_18:43:30 on domain   2:    0.05205 elapsed seconds
Timing for main: time 2019-05-20_18:43:30 on domain   1:    0.32913 elapsed seconds
Timing for main: time 2019-05-20_18:43:48 on domain   2:    0.05372 elapsed seconds
Timing for main: time 2019-05-20_18:44:06 on domain   2:    0.05464 elapsed seconds
Timing for main: time 2019-05-20_18:44:24 on domain   2:    0.06006 elapsed seconds
Timing for main: time 2019-05-20_18:44:42 on domain   2:    0.05694 elapsed seconds
Timing for main: time 2019-05-20_18:45:00 on domain   2:    0.05492 elapsed seconds
Timing for main: time 2019-05-20_18:45:00 on domain   1:    0.34649 elapsed seconds
Timing for main: time 2019-05-20_18:45:18 on domain   2:    0.07074 elapsed seconds
Timing for main: time 2019-05-20_18:45:36 on domain   2:    0.05835 elapsed seconds
Timing for main: time 2019-05-20_18:45:54 on domain   2:    0.05456 elapsed seconds
Timing for main: time 2019-05-20_18:46:12 on domain   2:    0.05653 elapsed seconds
Timing for main: time 2019-05-20_18:46:30 on domain   2:    0.05600 elapsed seconds
Timing for main: time 2019-05-20_18:46:30 on domain   1:    0.39115 elapsed seconds
Timing for main: time 2019-05-20_18:46:48 on domain   2:    0.05517 elapsed seconds
Timing for main: time 2019-05-20_18:47:06 on domain   2:    0.05765 elapsed seconds
Timing for main: time 2019-05-20_18:47:24 on domain   2:    0.05748 elapsed seconds
Timing for main: time 2019-05-20_18:47:42 on domain   2:    0.05292 elapsed seconds
Timing for main: time 2019-05-20_18:48:00 on domain   2:    0.05461 elapsed seconds
Timing for main: time 2019-05-20_18:48:00 on domain   1:    0.34282 elapsed seconds
Timing for main: time 2019-05-20_18:48:18 on domain   2:    0.05760 elapsed seconds
Timing for main: time 2019-05-20_18:48:36 on domain   2:    0.05649 elapsed seconds
Timing for main: time 2019-05-20_18:48:54 on domain   2:    0.05774 elapsed seconds
Timing for main: time 2019-05-20_18:49:12 on domain   2:    0.05565 elapsed seconds
Timing for main: time 2019-05-20_18:49:30 on domain   2:    0.05501 elapsed seconds
Timing for main: time 2019-05-20_18:49:30 on domain   1:    0.34807 elapsed seconds
Timing for main: time 2019-05-20_18:49:48 on domain   2:    0.05868 elapsed seconds
Timing for main: time 2019-05-20_18:50:06 on domain   2:    0.05474 elapsed seconds
Timing for main: time 2019-05-20_18:50:24 on domain   2:    0.05527 elapsed seconds
Timing for main: time 2019-05-20_18:50:42 on domain   2:    0.05463 elapsed seconds
Timing for main: time 2019-05-20_18:51:00 on domain   2:    0.05583 elapsed seconds
Timing for main: time 2019-05-20_18:51:00 on domain   1:    0.34626 elapsed seconds
Timing for main: time 2019-05-20_18:51:18 on domain   2:    0.05604 elapsed seconds
Timing for main: time 2019-05-20_18:51:36 on domain   2:    0.05569 elapsed seconds
Timing for main: time 2019-05-20_18:51:54 on domain   2:    0.05529 elapsed seconds
Timing for main: time 2019-05-20_18:52:12 on domain   2:    0.05368 elapsed seconds
Timing for main: time 2019-05-20_18:52:30 on domain   2:    0.05550 elapsed seconds
Timing for main: time 2019-05-20_18:52:30 on domain   1:    0.33582 elapsed seconds
Timing for main: time 2019-05-20_18:52:48 on domain   2:    0.05651 elapsed seconds
Timing for main: time 2019-05-20_18:53:06 on domain   2:    0.05489 elapsed seconds
Timing for main: time 2019-05-20_18:53:24 on domain   2:    0.05706 elapsed seconds
Timing for main: time 2019-05-20_18:53:42 on domain   2:    0.05610 elapsed seconds
Timing for main: time 2019-05-20_18:54:00 on domain   2:    0.05595 elapsed seconds
Timing for main: time 2019-05-20_18:54:00 on domain   1:    0.34409 elapsed seconds
Timing for main: time 2019-05-20_18:54:18 on domain   2:    0.05788 elapsed seconds
Timing for main: time 2019-05-20_18:54:36 on domain   2:    0.05779 elapsed seconds
Timing for main: time 2019-05-20_18:54:54 on domain   2:    0.05352 elapsed seconds
Timing for main: time 2019-05-20_18:55:12 on domain   2:    0.05628 elapsed seconds
Timing for main: time 2019-05-20_18:55:30 on domain   2:    0.05905 elapsed seconds
Timing for main: time 2019-05-20_18:55:30 on domain   1:    0.35008 elapsed seconds
Timing for main: time 2019-05-20_18:55:48 on domain   2:    0.05420 elapsed seconds
Timing for main: time 2019-05-20_18:56:06 on domain   2:    0.05237 elapsed seconds
Timing for main: time 2019-05-20_18:56:24 on domain   2:    0.05874 elapsed seconds
Timing for main: time 2019-05-20_18:56:42 on domain   2:    0.05344 elapsed seconds
Timing for main: time 2019-05-20_18:57:00 on domain   2:    0.05212 elapsed seconds
Timing for main: time 2019-05-20_18:57:00 on domain   1:    0.33810 elapsed seconds
Timing for main: time 2019-05-20_18:57:18 on domain   2:    0.05716 elapsed seconds
Timing for main: time 2019-05-20_18:57:36 on domain   2:    0.05612 elapsed seconds

… (the rest is in the original file)
```

## sacct\_cpm-perils\_2026.csv

[Open the file](inputs/sacct_cpm-perils_2026.csv) · CSV table, 8 KB

| JobID | JobName | Account | Partition | Submit | Start | End | ElapsedRaw\_s | NNodes | AllocCPUS | State | ExitCode | ChargedCoreHours |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 418669 | D01\_REF\_OCT14\_a | cpm-perils | std | 2026-06-08T18:08:10 | 2026-06-08T18:22:10 | 2026-06-09T13:06:42 | 67472 | 1 | 128 | COMPLETED | 0:0 | 2399.0 |
| 418773 | D01\_REF\_OCT14\_b | cpm-perils | std | 2026-06-09T14:36:42 | 2026-06-09T16:06:42 | 2026-06-10T06:32:09 | 51927 | 1 | 128 | COMPLETED | 0:0 | 1846.3 |
| 419411 | D01\_OCT18 | cpm-perils | std | 2026-06-11T08:56:44 | 2026-06-11T09:05:44 | 2026-06-11T14:49:59 | 20655 | 1 | 128 | COMPLETED | 0:0 | 734.4 |
| 420106 | D01\_JAN19 | cpm-perils | std | 2026-06-11T15:05:02 | 2026-06-11T15:40:02 | 2026-06-11T19:40:07 | 14405 | 1 | 128 | COMPLETED | 0:0 | 512.2 |
| 420665 | D01\_MAR19 | cpm-perils | std | 2026-06-12T07:14:31 | 2026-06-12T08:12:31 | 2026-06-12T11:06:11 | 10420 | 1 | 128 | COMPLETED | 0:0 | 370.5 |
| 421409 | P1\_nest\_a | cpm-perils | std | 2026-06-22T14:04:00 | 2026-06-22T17:10:00 | 2026-06-22T22:23:24 | 18804 | 1 | 128 | FAILED | 174:0 | 668.6 |
| 421677 | P1\_nest\_b\_dt75 | cpm-perils | std | 2026-06-23T03:40:50 | 2026-06-23T05:01:50 | 2026-06-23T06:16:42 | 4492 | 1 | 128 | COMPLETED | 0:0 | 159.7 |
| 421718 | P1\_nest\_c | cpm-perils | std | 2026-06-23T07:08:30 | 2026-06-23T08:06:30 | 2026-06-23T15:04:21 | 25071 | 1 | 128 | COMPLETED | 0:0 | 891.4 |
| 422368 | P2\_nest\_a | cpm-perils | std | 2026-06-29T13:51:00 | 2026-06-29T16:31:00 | 2026-06-29T21:44:09 | 18789 | 1 | 128 | FAILED | 174:0 | 668.1 |
| 422670 | P2\_nest\_b\_dt75 | cpm-perils | std | 2026-06-30T03:53:39 | 2026-06-30T05:54:39 | 2026-06-30T06:28:45 | 2046 | 1 | 128 | COMPLETED | 0:0 | 72.7 |
| 422881 | P2\_nest\_c | cpm-perils | std | 2026-06-30T09:06:31 | 2026-06-30T12:14:31 | 2026-06-30T18:06:12 | 21101 | 1 | 128 | COMPLETED | 0:0 | 750.3 |
| 423246 | P3\_nest\_a | cpm-perils | std | 2026-07-07T11:20:00 | 2026-07-07T11:48:00 | 2026-07-07T16:43:39 | 17739 | 1 | 128 | FAILED | 174:0 | 630.7 |
| 424071 | P3\_nest\_b\_dt75 | cpm-perils | std | 2026-07-07T20:34:12 | 2026-07-07T23:16:12 | 2026-07-08T00:28:08 | 4316 | 1 | 128 | COMPLETED | 0:0 | 153.5 |
| 424421 | P3\_nest\_c | cpm-perils | std | 2026-07-08T06:45:29 | 2026-07-08T06:54:29 | 2026-07-08T09:52:10 | 10661 | 1 | 128 | FAILED | 174:0 | 379.1 |
| 425310 | P3\_nest\_d\_dt75 | cpm-perils | std | 2026-07-08T12:07:12 | 2026-07-08T14:27:12 | 2026-07-08T15:38:52 | 4300 | 1 | 128 | COMPLETED | 0:0 | 152.9 |
| 425769 | P3\_nest\_e | cpm-perils | std | 2026-07-08T20:06:02 | 2026-07-08T22:01:02 | 2026-07-09T01:13:52 | 11570 | 1 | 128 | COMPLETED | 0:0 | 411.4 |
| 426099 | P4\_seg01 | cpm-perils | std | 2026-07-20T12:00:00 | 2026-07-20T13:15:00 | 2026-07-20T13:40:33 | 1533 | 1 | 128 | COMPLETED | 0:0 | 54.5 |
| 426424 | P4\_seg02 | cpm-perils | std | 2026-07-20T13:06:00 | 2026-07-20T13:15:00 | 2026-07-20T13:41:16 | 1576 | 1 | 128 | COMPLETED | 0:0 | 56.0 |
| 427282 | P4\_seg03 | cpm-perils | std | 2026-07-20T11:39:16 | 2026-07-20T14:00:16 | 2026-07-20T14:26:04 | 1548 | 1 | 128 | COMPLETED | 0:0 | 55.0 |
| 428156 | P4\_seg04 | cpm-perils | std | 2026-07-20T11:38:16 | 2026-07-20T14:00:16 | 2026-07-20T14:26:11 | 1555 | 1 | 128 | COMPLETED | 0:0 | 55.3 |
| 428615 | P4\_seg05 | cpm-perils | std | 2026-07-20T13:53:11 | 2026-07-20T14:41:11 | 2026-07-20T15:07:28 | 1577 | 1 | 128 | COMPLETED | 0:0 | 56.1 |
| 428723 | P4\_seg06 | cpm-perils | std | 2026-07-20T14:34:11 | 2026-07-20T14:41:11 | 2026-07-20T15:06:34 | 1523 | 1 | 128 | COMPLETED | 0:0 | 54.2 |
| 429126 | P4\_seg07 | cpm-perils | std | 2026-07-20T15:26:34 | 2026-07-20T15:46:34 | 2026-07-20T16:12:40 | 1566 | 1 | 128 | COMPLETED | 0:0 | 55.7 |
| 429556 | P4\_seg08 | cpm-perils | std | 2026-07-20T13:16:34 | 2026-07-20T15:46:34 | 2026-07-20T16:12:39 | 1565 | 1 | 128 | COMPLETED | 0:0 | 55.6 |
| 430241 | P4\_seg09 | cpm-perils | std | 2026-07-20T13:55:39 | 2026-07-20T16:39:39 | 2026-07-20T17:05:44 | 1565 | 1 | 128 | COMPLETED | 0:0 | 55.6 |
| 430961 | P4\_seg10 | cpm-perils | std | 2026-07-20T13:49:39 | 2026-07-20T16:39:39 | 2026-07-20T17:05:32 | 1553 | 1 | 128 | COMPLETED | 0:0 | 55.2 |
| 431723 | P4\_seg11 | cpm-perils | std | 2026-07-20T15:47:32 | 2026-07-20T17:29:32 | 2026-07-20T17:55:38 | 1566 | 1 | 128 | COMPLETED | 0:0 | 55.7 |
| 432119 | P4\_seg12 | cpm-perils | std | 2026-07-20T17:27:32 | 2026-07-20T17:29:32 | 2026-07-20T17:55:48 | 1576 | 1 | 128 | COMPLETED | 0:0 | 56.0 |
| 432609 | P4\_seg13 | cpm-perils | std | 2026-07-20T16:37:48 | 2026-07-20T18:36:48 | 2026-07-20T19:03:06 | 1578 | 1 | 128 | COMPLETED | 0:0 | 56.1 |
| 433456 | P4\_seg14 | cpm-perils | std | 2026-07-20T15:30:48 | 2026-07-20T18:36:48 | 2026-07-20T19:02:50 | 1562 | 1 | 128 | COMPLETED | 0:0 | 55.5 |
| 433693 | P4\_seg15 | cpm-perils | std | 2026-07-20T18:15:50 | 2026-07-20T19:22:50 | 2026-07-20T19:49:03 | 1573 | 1 | 128 | COMPLETED | 0:0 | 55.9 |
| 434464 | P4\_seg16 | cpm-perils | std | 2026-07-20T18:01:50 | 2026-07-20T19:22:50 | 2026-07-20T19:48:31 | 1541 | 1 | 128 | COMPLETED | 0:0 | 54.8 |
| 434546 | P4\_seg17 | cpm-perils | std | 2026-07-20T17:47:31 | 2026-07-20T20:05:31 | 2026-07-20T20:32:05 | 1594 | 1 | 128 | COMPLETED | 0:0 | 56.7 |
| 435245 | P4\_seg18 | cpm-perils | std | 2026-07-20T19:04:31 | 2026-07-20T20:05:31 | 2026-07-20T20:31:49 | 1578 | 1 | 128 | COMPLETED | 0:0 | 56.1 |
| 435550 | P4\_seg19 | cpm-perils | std | 2026-07-20T19:32:49 | 2026-07-20T21:27:49 | 2026-07-20T21:54:01 | 1572 | 1 | 128 | COMPLETED | 0:0 | 55.9 |
| 436336 | P4\_seg20 | cpm-perils | std | 2026-07-20T19:55:49 | 2026-07-20T21:27:49 | 2026-07-20T21:53:52 | 1563 | 1 | 128 | COMPLETED | 0:0 | 55.6 |
| 436943 | P4\_seg21 | cpm-perils | std | 2026-07-20T19:00:52 | 2026-07-20T21:59:52 | 2026-07-20T22:25:59 | 1567 | 1 | 128 | COMPLETED | 0:0 | 55.7 |
| 437676 | P4\_seg22 | cpm-perils | std | 2026-07-20T19:14:52 | 2026-07-20T21:59:52 | 2026-07-20T22:25:51 | 1559 | 1 | 128 | COMPLETED | 0:0 | 55.4 |
| 438490 | P4\_seg23 | cpm-perils | std | 2026-07-20T22:22:51 | 2026-07-20T22:45:51 | 2026-07-20T23:11:31 | 1540 | 1 | 128 | COMPLETED | 0:0 | 54.8 |
| 438832 | P4\_seg24 | cpm-perils | std | 2026-07-20T21:15:51 | 2026-07-20T22:45:51 | 2026-07-20T23:11:46 | 1555 | 1 | 128 | COMPLETED | 0:0 | 55.3 |
| 439308 | P4\_seg25 | cpm-perils | std | 2026-07-20T21:16:46 | 2026-07-20T23:42:46 | 2026-07-21T00:08:57 | 1571 | 1 | 128 | COMPLETED | 0:0 | 55.9 |
| 439369 | P4\_seg26 | cpm-perils | std | 2026-07-20T20:46:46 | 2026-07-20T23:42:46 | 2026-07-21T00:08:55 | 1569 | 1 | 128 | COMPLETED | 0:0 | 55.8 |
| 439465 | P4\_seg27 | cpm-perils | std | 2026-07-20T22:14:55 | 2026-07-21T00:45:55 | 2026-07-21T01:11:52 | 1557 | 1 | 128 | COMPLETED | 0:0 | 55.4 |
| 439912 | P4\_seg28 | cpm-perils | std | 2026-07-20T23:36:55 | 2026-07-21T00:45:55 | 2026-07-21T01:12:11 | 1576 | 1 | 128 | COMPLETED | 0:0 | 56.0 |
| 440242 | P4\_seg29 | cpm-perils | std | 2026-07-21T01:11:11 | 2026-07-21T01:15:11 | 2026-07-21T01:41:18 | 1567 | 1 | 128 | COMPLETED | 0:0 | 55.7 |
| 440312 | P4\_seg30 | cpm-perils | std | 2026-07-20T23:23:11 | 2026-07-21T01:15:11 | 2026-07-21T01:41:00 | 1549 | 1 | 128 | COMPLETED | 0:0 | 55.1 |
| 440555 | P4\_seg31 | cpm-perils | std | 2026-07-21T02:00:00 | 2026-07-21T02:39:00 | 2026-07-21T03:05:23 | 1583 | 1 | 128 | COMPLETED | 0:0 | 56.3 |
| 441071 | P4\_seg32 | cpm-perils | std | 2026-07-21T01:23:00 | 2026-07-21T02:39:00 | 2026-07-21T03:05:09 | 1569 | 1 | 128 | COMPLETED | 0:0 | 55.8 |
| 441333 | P4\_seg33 | cpm-perils | std | 2026-07-21T00:53:09 | 2026-07-21T03:17:09 | 2026-07-21T03:43:08 | 1559 | 1 | 128 | COMPLETED | 0:0 | 55.4 |
| 441997 | P4\_seg34 | cpm-perils | std | 2026-07-21T00:43:09 | 2026-07-21T03:17:09 | 2026-07-21T03:43:09 | 1560 | 1 | 128 | COMPLETED | 0:0 | 55.5 |
| 442823 | P4\_seg35 | cpm-perils | std | 2026-07-21T02:12:09 | 2026-07-21T03:46:09 | 2026-07-21T04:12:42 | 1593 | 1 | 128 | COMPLETED | 0:0 | 56.6 |
| 442964 | P4\_seg36 | cpm-perils | std | 2026-07-21T03:17:09 | 2026-07-21T03:46:09 | 2026-07-21T04:12:24 | 1575 | 1 | 128 | COMPLETED | 0:0 | 56.0 |
| 443517 | P4\_seg37 | cpm-perils | std | 2026-07-21T04:25:24 | 2026-07-21T04:54:24 | 2026-07-21T05:20:11 | 1547 | 1 | 128 | COMPLETED | 0:0 | 55.0 |
| 443960 | P4\_seg38 | cpm-perils | std | 2026-07-21T03:31:24 | 2026-07-21T04:54:24 | 2026-07-21T05:20:32 | 1568 | 1 | 128 | COMPLETED | 0:0 | 55.8 |
| 444573 | P4\_seg39 | cpm-perils | std | 2026-07-21T04:17:32 | 2026-07-21T05:32:32 | 2026-07-21T05:58:16 | 1544 | 1 | 128 | COMPLETED | 0:0 | 54.9 |
| 445130 | P4\_seg40 | cpm-perils | std | 2026-07-21T04:24:32 | 2026-07-21T05:32:32 | 2026-07-21T05:59:15 | 1603 | 1 | 128 | COMPLETED | 0:0 | 57.0 |
| 445655 | P4\_seg41 | cpm-perils | std | 2026-07-21T06:05:15 | 2026-07-21T06:57:15 | 2026-07-21T07:23:17 | 1562 | 1 | 128 | COMPLETED | 0:0 | 55.5 |
| 446237 | P5\_nest\_a | cpm-perils | std | 2026-08-17T07:30:00 | 2026-08-17T10:02:00 | 2026-08-17T15:00:36 | 17916 | 1 | 128 | FAILED | 174:0 | 637.0 |
| 446835 | P5\_nest\_b\_dt75 | cpm-perils | std | 2026-08-17T16:32:03 | 2026-08-17T18:36:03 | 2026-08-17T19:47:57 | 4314 | 1 | 128 | COMPLETED | 0:0 | 153.4 |

… (10 more rows in the original file)
