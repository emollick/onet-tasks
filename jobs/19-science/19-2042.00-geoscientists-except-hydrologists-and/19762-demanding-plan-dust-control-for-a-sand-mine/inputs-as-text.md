# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BPS-ENV-2026-007\_Dust\_Calc\_Basis.docx

[Open the file](inputs/BPS-ENV-2026-007_Dust_Calc_Basis.docx) · Word document, 38 KB

#### Dust calculation basis, Bayou Pierre Sand Mine

Memo BPS-ENV-2026-007  
From: Benjamin Long, Corporate Air Quality Modeling  
To: Kai Nelson, Geoscience, Shreveport  
Copy: Diana Choi, Anita Rojas  
Date: 4 February 2026

Kai, this is the basis the company and LDEQ staff settled on at the 22 January call, so that everybody's numbers can be compared. All dust figures are PM10, 24-hour average, midnight to midnight. The dispersion runs are finished and the results are in section 3. You supply the emissions.

##### 1. The two days

Day N, Thursday 20 March 2025. Dry cold front, strong northwest wind. Highest 24-hour PM10 of the year at the school (monitor M2).

Day S, Wednesday 17 September 2025. Hot, dry, light south wind. Highest 24-hour PM10 of the year at the homes on Pine Hollow Road (monitor M1).

A plan is judged on these two days, with that day's traffic, weather and background. Take background from whichever monitor was upwind.

##### 2. Methods

- Roads: AP-42 Section 13.2.2 for unpaved industrial roads and 13.2.1 for paved roads. No credit for rain on either day. Traffic from the plant daily log, weights from the truck sheet, lengths from the site plan.

- Watering: Control, % = 100 - 0.8 p d t / i, where p is mean daytime evaporation in mm/h, d is vehicle passes per hour over the shift, t is hours between water passes (shift hours divided by number of passes), and i is the water put down per pass in L/m2. A negative result is zero. We credit no more than 75 %. Use p = 0.36 mm/h for Day N and 0.55 mm/h for Day S.

- Wind erosion of the cells: AP-42 Section 13.2.5. Take the tower's fastest 2-minute wind of the day as the fastest mile. Flat ground, so the single friction velocity relation is enough. One erosion event per day.

- Quartz: multiply each source's PM10 by the quartz content of the minus 10 micron fraction in the laboratory report.

- Everything else (stockpile, conveyors, transfer points, loading, dike traffic) I have run already. Together they add 4.0 ug/m3 at the school on Day N and 4.0 ug/m3 at the homes on Day S, with a quartz content of 0.30. The product stockpile is 0.6 of that 4.0 on each day.

##### 3. Dispersion results

24-hour average PM10 in ug/m3 at the receptor for each 1 g/s of emission from the source, where 1 g/s is the emission averaged over the full 24 hours. The hours of work and the hours of wind are already in the runs. If only part of a cell is emitting, scale the emission; which part makes less than 5 % difference.

| **Source**       | **School, Day N** | **Homes, Day N** | **School, Day S** | **Homes, Day S** |
|------------------|-------------------|------------------|-------------------|------------------|
| R1 pit haul road | 4.6               | 0.0              | 0.0               | 8.8              |
| R2 load-out road | 1.2               | 0.0              | 0.0               | 15.0             |
| Cell 1           | 13.0              | 0.0              | 0.0               | 5.1              |
| Cell 2           | 18.0              | 0.0              | 0.0               | 4.4              |
| Cell 3           | 14.0              | 0.0              | 0.0               | 3.6              |

##### 4. Credits for other controls

These are the most we will claim, whatever the supplier says. The conditions on the product have to be met for the credit to apply.

| **Control**                                                       | **Credit**                                                                                                                    |
|-------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------|
| Chemical suppressant on an unpaved road, kept up through the year | 80 %                                                                                                                          |
| Tackifier crust on a cell                                         | 90 %                                                                                                                          |
| Wind fence, 50 % porous                                           | 40 % of the area it protects                                                                                                  |
| Soil cover                                                        | 100 %                                                                                                                         |
| Sprinklers, while the surface is wet                              | 85 %                                                                                                                          |
| Lower speed on an unpaved road                                    | In proportion to mean speed. May be multiplied with watering, not with chemical or pavement                                   |
| Paving                                                            | Work it out from 13.2.1. The existing asphalt apron at the scale house, swept weekly, shows what pavement will look like here |

I am out from 9 to 20 February with no signal. Everything you need from the model is above.  
  
Ben

## BPS-SITE-101\_RevD.dxf

[Open the file](inputs/BPS-SITE-101_RevD.dxf) · CAD drawing (DXF), 46 KB

```
Drawing with 55 objects on the layers 0, Defpoints, ROAD-R1-PIT-HAUL, ROAD-R2-LOADOUT, ROAD-ABANDONED, CELLS, CELL2-STRIPS, PLANT, PIT, WATER, DRAINAGE, RECEPTORS, MONITORS, TEXT, PROPERTY, GRID
Text in the drawing:
R1 PIT HAUL ROAD (40 FT TRAVELED WIDTH)
R2 LOAD-OUT ROAD (30 FT TRAVELED WIDTH)
CELL 1 - INACTIVE
CELL 2 - DRYING
CELL 3 - ACTIVE
PIT
RECLAIM POND
WASH PLANT
PRODUCT STOCKPILE
MET TOWER
M1
M2
PINE HOLLOW ROAD
CYPRESS SLOUGH ELEM.
OUTFALL 002
ABANDONED 2022
2A
2B
2C
2D
NOTE: R1 AND THE PLANT PAD DRAIN TO THE RECLAIM POND. R2 DRAINS BY ROADSIDE DITCH TO OUTFALL 002.
TALBRIDGE ENERGY CORPORATION - BAYOU PIERRE SAND MINE - SITE PLAN BPS-SITE-101 REV D - 11/14/2025 - UNITS FEET, PLANT GRID
```

## BPS-SITE-101\_RevD.pdf

[Open the file](inputs/BPS-SITE-101_RevD.pdf) · PDF, 40 KB

```
0
500
1000
1500
2000
2500
3000
3500
4000
4500
5000
5500
6000
6500
7000
7500
8000
8500
0
500
1000
1500
2000
2500
3000
3500
4000
4500
5000
5500
6000
6500
7000
M1
M2
Met tower (20 ft)
R1 pit haul road
(40 ft traveled width)
R2 load-out road
(30 ft traveled width)
CELL 1
inactive since
June 2025
22.0 ac
CELL 2, drying, 14.0 ac
(strips 2A to 2D)
CELL 3
active, 18.0 ac
PIT
(Phase 2)
Reclaim
pond
Wash
plant
Product
stockpile
Homes
Cypress Slough
Elementary School
Outfall 002
abandoned 2022
Bayou Pierre
Pine Hollow Road
property line
2A
2B
2C
2D
N
0
1,000 ft
NOTES  1. Plant grid, feet; grid north = true north (within 0.5 deg).  2. R1 and the plant pad drain to the reclaim pond. R2 drains by roadside ditch to Outfall 002.  3. Homes on Pine Hollow Road are on private water wells.
4. Blue arrows show surface drainage.  5. Cell outlines are inside crest of dike. Cell 3 water level varies, see plant operations data.  6. Electronic file BPS-SITE-101_RevD.dxf governs for measurements.
TALBRIDGE ENERGY CORPORATION  |  Bayou Pierre Sand Mine, DeSoto Parish, Louisiana  |  SITE PLAN  |  Dwg BPS-SITE-101  Rev D  |  14 Nov 2025  |  Drawn: Talbridge Survey, Shreveport
```

## BPS\_Met\_PM10\_Hourly\_Feb25-Jan26.csv

[Open the file](inputs/BPS_Met_PM10_Hourly_Feb25-Jan26.csv) · CSV table, 385 KB

| # Bayou Pierre Sand Mine - met tower and PM10 monitors M1 (Pine Hollow Road) and M2 (school) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| # Hour beginning | Central Standard Time all year. Anemometer on 20 ft tower. WS\_MAX2MIN = fastest 2-minute wind in the hour. WD = direction wind blows from. |   |   |   |   |   |   |
| # PM10 by beta attenuation | ug/m3 | hourly. -999 = down for service or audit. |   |   |   |   |   |
| DATE\_TIME | WS\_MEAN\_MPH | WS\_MAX2MIN\_MPH | WD\_DEG | TEMP\_F | RAIN\_IN | M1\_PM10 | M2\_PM10 |
| 2025-02-01 00:00 | 8.6 | 11.0 | 170 | 41.8 | 0.0 | 17 | 17 |
| 2025-02-01 01:00 | 9.3 | 11.1 | 168 | 38.3 | 0.0 | 19 | 16 |
| 2025-02-01 02:00 | 11.2 | 15.0 | 161 | 40.7 | 0.0 | 20 | 18 |
| 2025-02-01 03:00 | 9.6 | 12.6 | 160 | 34.5 | 0.0 | 18 | 19 |
| 2025-02-01 04:00 | 10.6 | 13.9 | 182 | 39.5 | 0.0 | 21 | 23 |
| 2025-02-01 05:00 | 9.7 | 13.0 | 186 | 40.3 | 0.0 | 24 | 23 |
| 2025-02-01 06:00 | 10.8 | 14.1 | 177 | 40.5 | 0.0 | 117 | 20 |
| 2025-02-01 07:00 | 8.8 | 11.9 | 205 | 42.2 | 0.0 | 135 | 25 |
| 2025-02-01 08:00 | 6.6 | 9.2 | 213 | 47.9 | 0.0 | 127 | 22 |
| 2025-02-01 09:00 | 9.1 | 11.6 | 230 | 45.4 | 0.0 | 120 | 23 |
| 2025-02-01 10:00 | 9.8 | 12.5 | 215 | 51.2 | 0.0 | 127 | 21 |
| 2025-02-01 11:00 | 8.8 | 11.3 | 203 | 51.5 | 0.0 | 132 | 27 |
| 2025-02-01 12:00 | 8.5 | 11.8 | 185 | 53.1 | 0.0 | 161 | 24 |
| 2025-02-01 13:00 | 8.5 | 10.2 | 168 | 52.9 | 0.0 | 132 | 20 |
| 2025-02-01 14:00 | 11.5 | 14.8 | 193 | 55.7 | 0.0 | 118 | 20 |
| 2025-02-01 15:00 | 11.0 | 14.2 | 197 | 58.7 | 0.0 | 105 | 23 |
| 2025-02-01 16:00 | 11.8 | 16.6 | 189 | 56.0 | 0.0 | 103 | 21 |
| 2025-02-01 17:00 | 11.1 | 15.0 | 190 | 57.8 | 0.0 | 101 | 18 |
| 2025-02-01 18:00 | 10.2 | 13.9 | 187 | 53.4 | 0.0 | 21 | 20 |
| 2025-02-01 19:00 | 11.1 | 14.2 | 163 | 52.7 | 0.0 | 19 | 20 |
| 2025-02-01 20:00 | 10.1 | 13.1 | 145 | 50.3 | 0.0 | 18 | 16 |
| 2025-02-01 21:00 | 11.7 | 15.0 | 142 | 47.7 | 0.0 | 17 | 18 |
| 2025-02-01 22:00 | 11.1 | 14.5 | 162 | 46.7 | 0.0 | 18 | 21 |
| 2025-02-01 23:00 | 11.3 | 16.1 | 159 | 43.4 | 0.0 | 19 | 16 |
| 2025-02-02 00:00 | 12.7 | 17.5 | 140 | 44.6 | 0.0 | 22 | 19 |
| 2025-02-02 01:00 | 11.6 | 15.0 | 161 | 40.7 | 0.0 | 25 | 22 |
| 2025-02-02 02:00 | 12.9 | 17.2 | 178 | 39.8 | 0.0 | 22 | 20 |
| 2025-02-02 03:00 | 12.2 | 15.0 | 176 | 38.8 | 0.0 | 21 | 21 |
| 2025-02-02 04:00 | 11.8 | 15.7 | 181 | 39.3 | 0.66 | 14 | 11 |
| 2025-02-02 05:00 | 13.7 | 17.7 | 175 | 42.2 | 0.07 | 10 | 13 |
| 2025-02-02 06:00 | 12.6 | 17.1 | 159 | 41.4 | 0.02 | 13 | 11 |
| 2025-02-02 07:00 | 12.3 | 16.6 | 152 | 42.0 | 0.0 | 15 | 12 |
| 2025-02-02 08:00 | 12.6 | 16.4 | 159 | 47.7 | 0.0 | 14 | 11 |
| 2025-02-02 09:00 | 10.9 | 14.3 | 154 | 50.0 | 0.0 | 11 | 14 |
| 2025-02-02 10:00 | 11.0 | 13.9 | 151 | 46.5 | 0.0 | 15 | 13 |
| 2025-02-02 11:00 | 11.6 | 14.8 | 157 | 50.9 | 0.0 | 13 | 11 |
| 2025-02-02 12:00 | 10.7 | 14.8 | 148 | 52.9 | 0.0 | 12 | 14 |
| 2025-02-02 13:00 | 10.3 | 13.8 | 150 | 58.1 | 0.0 | 13 | 12 |
| 2025-02-02 14:00 | 10.7 | 14.8 | 152 | 54.8 | 0.0 | 14 | 12 |
| 2025-02-02 15:00 | 10.3 | 14.5 | 156 | 56.7 | 0.0 | 16 | 14 |
| 2025-02-02 16:00 | 10.3 | 13.0 | 129 | 56.5 | 0.0 | 14 | 13 |
| 2025-02-02 17:00 | 10.4 | 13.3 | 130 | 56.2 | 0.0 | 20 | 25 |
| 2025-02-02 18:00 | 8.3 | 11.9 | 131 | 52.5 | 0.0 | 21 | 25 |
| 2025-02-02 19:00 | 8.4 | 10.9 | 148 | 52.4 | 0.0 | 18 | 21 |
| 2025-02-02 20:00 | 6.5 | 8.8 | 149 | 46.8 | 0.0 | 23 | 22 |
| 2025-02-02 21:00 | 7.0 | 9.2 | 143 | 47.4 | 0.0 | 23 | 21 |
| 2025-02-02 22:00 | 6.6 | 8.7 | 143 | 47.6 | 0.0 | 22 | 21 |
| 2025-02-02 23:00 | 6.0 | 7.5 | 128 | 44.8 | 0.0 | 20 | 19 |
| 2025-02-03 00:00 | 6.9 | 9.1 | 136 | 40.4 | 0.0 | 20 | 20 |
| 2025-02-03 01:00 | 6.5 | 8.5 | 133 | 41.4 | 0.0 | 19 | 19 |
| 2025-02-03 02:00 | 4.6 | 6.1 | 120 | 39.0 | 0.0 | 21 | 22 |
| 2025-02-03 03:00 | 6.3 | 8.7 | 131 | 40.7 | 0.0 | 20 | 19 |
| 2025-02-03 04:00 | 6.9 | 8.8 | 139 | 38.7 | 0.0 | 21 | 21 |
| 2025-02-03 05:00 | 6.3 | 8.3 | 124 | 39.7 | 0.0 | 22 | 18 |
| 2025-02-03 06:00 | 4.2 | 5.2 | 116 | 38.1 | 0.0 | 20 | 20 |
| 2025-02-03 07:00 | 3.4 | 4.5 | 104 | 43.9 | 0.0 | 18 | 19 |

… (8,704 more rows in the original file)

## BPS\_Ops\_Data\_Feb25-Jan26.xlsx

[Open the file](inputs/BPS_Ops_Data_Feb25-Jan26.xlsx) · Excel workbook, 27 KB

**Sheet: Daily log**

| Bayou Pierre Sand Mine - daily operations log, 1 Feb 2025 to 31 Jan 2026 (shift 06:00-18:00, Mon-Sat) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Date | Day | R1 haul truck round trips (pit to plant) | Raw sand hauled, tons | R2 highway sand trucks, round trips | R2 pickups and service vehicles, round trips | Water truck loads on R1 | Water truck loads on R2 | River intake, total gal | Remarks |
| 2025-02-01 | Sat | 267 | 10947 | 335 | 103 | 4 | 1 | 955000 |   |
| 2025-02-02 | Sun | 0 | 0 | 0 | 11 | 0 | 0 | 76000 | No haulage |
| 2025-02-03 | Mon | 210 | 8610 | 327 | 99 | 0 | 0 | 940000 | Rain, pit soft |
| 2025-02-04 | Tue | 200 | 8200 | 347 | 115 | 0 | 0 | 941000 | Rain, pit soft |
| 2025-02-05 | Wed | 256 | 10496 | 333 | 98 | 4 | 1 | 957000 |   |
| 2025-02-06 | Thu | 266 | 10906 | 310 | 104 | 3 | 1 | 964000 |   |
| 2025-02-07 | Fri | 255 | 10455 | 353 | 109 | 3 | 1 | 958000 |   |
| 2025-02-08 | Sat | 205 | 8405 | 342 | 115 | 0 | 0 | 948000 | Rain, pit soft |
| 2025-02-09 | Sun | 0 | 0 | 0 | 14 | 0 | 0 | 58000 | No haulage |
| 2025-02-10 | Mon | 237 | 9717 | 340 | 118 | 0 | 0 | 940000 |   |
| 2025-02-11 | Tue | 254 | 10414 | 315 | 116 | 4 | 1 | 954000 |   |
| 2025-02-12 | Wed | 259 | 10619 | 362 | 105 | 4 | 1 | 966000 |   |
| 2025-02-13 | Thu | 240 | 9840 | 340 | 107 | 3 | 1 | 952000 |   |
| 2025-02-14 | Fri | 260 | 10660 | 364 | 120 | 4 | 1 | 956000 |   |
| 2025-02-15 | Sat | 264 | 10824 | 334 | 113 | 2 | 1 | 949000 |   |
| 2025-02-16 | Sun | 0 | 0 | 0 | 14 | 0 | 0 | 67000 | No haulage |
| 2025-02-17 | Mon | 251 | 10291 | 336 | 105 | 4 | 1 | 957000 |   |
| 2025-02-18 | Tue | 269 | 11029 | 337 | 102 | 4 | 0 | 960000 |   |
| 2025-02-19 | Wed | 259 | 10619 | 320 | 105 | 4 | 1 | 964000 |   |
| 2025-02-20 | Thu | 248 | 10168 | 364 | 101 | 2 | 2 | 954000 |   |
| 2025-02-21 | Fri | 257 | 10537 | 340 | 108 | 4 | 2 | 962000 |   |
| 2025-02-22 | Sat | 208 | 8528 | 342 | 111 | 0 | 0 | 946000 | Rain, pit soft |
| 2025-02-23 | Sun | 0 | 0 | 0 | 6 | 0 | 0 | 69000 | No haulage |
| 2025-02-24 | Mon | 250 | 10250 | 336 | 110 | 3 | 2 | 964000 |   |
| 2025-02-25 | Tue | 251 | 10291 | 344 | 96 | 4 | 1 | 954000 |   |
| 2025-02-26 | Wed | 249 | 10209 | 344 | 109 | 3 | 1 | 947000 |   |
| 2025-02-27 | Thu | 204 | 8364 | 340 | 105 | 0 | 0 | 929000 | Rain, pit soft |
| 2025-02-28 | Fri | 205 | 8405 | 363 | 110 | 0 | 0 | 948000 | Rain, pit soft |
| 2025-03-01 | Sat | 269 | 11029 | 353 | 94 | 0 | 0 | 943000 |   |
| 2025-03-02 | Sun | 0 | 0 | 0 | 8 | 0 | 0 | 71000 | No haulage |
| 2025-03-03 | Mon | 251 | 10291 | 357 | 117 | 0 | 0 | 948000 |   |
| 2025-03-04 | Tue | 269 | 11029 | 342 | 104 | 2 | 1 | 956000 |   |
| 2025-03-05 | Wed | 215 | 8815 | 347 | 105 | 0 | 0 | 944000 | Rain, pit soft |
| 2025-03-06 | Thu | 242 | 9922 | 331 | 106 | 2 | 2 | 960000 |   |
| 2025-03-07 | Fri | 258 | 10578 | 350 | 108 | 3 | 2 | 966000 |   |
| 2025-03-08 | Sat | 260 | 10660 | 351 | 107 | 2 | 0 | 957000 |   |
| 2025-03-09 | Sun | 0 | 0 | 0 | 7 | 0 | 0 | 83000 | No haulage |
| 2025-03-10 | Mon | 260 | 10660 | 325 | 104 | 2 | 2 | 960000 |   |
| 2025-03-11 | Tue | 249 | 10209 | 349 | 109 | 0 | 0 | 945000 |   |
| 2025-03-12 | Wed | 201 | 8241 | 329 | 124 | 0 | 0 | 945000 | Rain, pit soft |
| 2025-03-13 | Thu | 269 | 11029 | 341 | 116 | 0 | 0 | 943000 |   |
| 2025-03-14 | Fri | 258 | 10578 | 334 | 107 | 4 | 1 | 962000 |   |
| 2025-03-15 | Sat | 269 | 11029 | 334 | 108 | 4 | 1 | 972000 |   |
| 2025-03-16 | Sun | 0 | 0 | 0 | 10 | 0 | 0 | 63000 | No haulage |
| 2025-03-17 | Mon | 269 | 11029 | 337 | 120 | 3 | 0 | 961000 |   |
| 2025-03-18 | Tue | 262 | 10742 | 345 | 105 | 4 | 1 | 965000 |   |
| 2025-03-19 | Wed | 261 | 10701 | 334 | 112 | 4 | 1 | 965000 |   |
| 2025-03-20 | Thu | 266 | 10906 | 352 | 104 | 3 | 1 | 962000 | Cold front 3 am. M2 high all day. School called. |
| 2025-03-21 | Fri | 267 | 10947 | 347 | 113 | 4 | 0 | 964000 |   |
| 2025-03-22 | Sat | 266 | 10906 | 358 | 107 | 4 | 0 | 962000 |   |
| 2025-03-23 | Sun | 0 | 0 | 0 | 7 | 0 | 0 | 72000 | No haulage |
| 2025-03-24 | Mon | 241 | 9881 | 357 | 99 | 3 | 1 | 964000 |   |
| 2025-03-25 | Tue | 269 | 11029 | 350 | 115 | 3 | 2 | 970000 |   |
| 2025-03-26 | Wed | 254 | 10414 | 338 | 108 | 2 | 1 | 956000 |   |
| 2025-03-27 | Thu | 256 | 10496 | 364 | 101 | 4 | 2 | 972000 |   |
| 2025-03-28 | Fri | 200 | 8200 | 348 | 101 | 0 | 0 | 944000 | Rain, pit soft |
| 2025-03-29 | Sat | 244 | 10004 | 338 | 111 | 2 | 1 | 958000 |   |
| 2025-03-30 | Sun | 0 | 0 | 0 | 10 | 0 | 0 | 78000 | No haulage |

… (307 more rows in the original file)

**Sheet: Trucks and cycle**

| Item | Value | Unit | Note |
|---|---|---|---|
| Pit haul trucks on R1 | 7 | trucks | articulated; all seven run |
| Empty weight, R1 haul truck | 36.5 | tons |   |
| Payload, R1 haul truck | 41 | tons | scale average |
| Highway sand truck, empty | 15 | tons |   |
| Highway sand truck, loaded | 40 | tons | 25 tons sand |
| Pickup / service vehicle | 3 | tons | drive R2 the same as the sand trucks |
| Mean speed on R1, both ways | 24 | mph | truck telemetry, Oct-Dec 2025 |
| Mean speed on R2, both ways | 22 | mph | gate radar |
| R1 cycle: load | 3.1 | min |   |
| R1 cycle: dump | 1.6 | min |   |
| R1 cycle: spot, queue, weigh | 7.55 | min |   |
| R1 cycle: travel | 4.75 | min | at 24 mph |
| Working time per truck per shift | 684 | min | 12 h less breaks, fuel, checks |
| Raw sand needed to hold the 2026 completions schedule | 11000 | tons/day | no slack before October |
| Hired eighth haul truck with driver | 21500 | \$/month | if needed |
| Water truck tank | 4000 | gal | one load = one full pass, spread over the whole traveled width of the road |
| Most loads the truck and driver have done in a shift | 18 | loads | Aug 2025, both roads |

**Sheet: Water**

| Item | Value | Unit | Note |
|---|---|---|---|
| Where the plant gets water |   |   | Bayou Pierre intake, plus return from Cell 3 and the reclaim pond |
| Water to dust control |   |   | from the same intake; counted inside "River intake, total gal" on the Daily log |
| Return from Cell 3 |   |   | decant weir to reclaim pond. Anything held back in Cell 3 is made up from the river, gallon for gallon |
| Added loss from extra open water in Cell 3, September | 5900 | gal/day per acre | evaporation |
| Added loss from extra open water in Cell 3, March | 3100 | gal/day per acre | evaporation |
| Final rinse |   |   | reclaim pond water; no fresh rinse after it |

**Sheet: Cell 3 levels**

| Pool elevation, ft | Open water, ac | Beach exposed, ac | Note |
|---|---|---|---|
| 145 | 9.7 | 8.3 |   |
| 145.2 | 10.6 | 7.4 |   |
| 145.4 | 11.5 | 6.5 | normal pool since Aug 2025 |
| 145.6 | 12.6 | 5.4 |   |
| 145.8 | 13.7 | 4.3 |   |
| 146 | 14.8 | 3.2 |   |
| 146.2 | 15.8 | 2.2 |   |
| 146.4 | 16.6 | 1.4 |   |
| 146.8 | 17.5 | 0.5 |   |
| Dike crest, low point: 148.0 ft (survey Nov 2025). Present weir boards stop at 145.4. |   |   |   |

**Sheet: Product spec**

| Completions sand spec TB-CS-14 rev 3 (extract) | Limit | Method |
|---|---|---|
| Turbidity | 150 FTU max | API STD 19C |
| Fines passing 200 mesh | 1.0 % max | API STD 19C |
| Acid solubility | 3.0 % max | API STD 19C |
| Water-soluble chloride | 150 mg/kg max | leach, ion chromatography. Friction reducer loses viscosity above this. Plant runs 40-70 |
| Moisture at load-out | damp sand, 4-7 % | oven |

## Dust\_Complaint\_Log\_2025-26.xlsx

[Open the file](inputs/Dust_Complaint_Log_2025-26.xlsx) · Excel workbook, 7 KB

**Sheet: Log**

| No. | Date received | Date of dust | Time | From | What they said | Follow-up |
|---|---|---|---|---|---|---|
| DC-001 | 2025-02-17 | 2025-02-16 | all day | School, front office | Sunday. Custodian found grit on sills and lunch tables. | Called back. No haulage that day. |
| DC-002 | 2025-03-20 | 2025-03-20 | 7:40 am | School, principal | White haze across the playground from the northwest. Outdoor recess cancelled. Three children to the nurse. | Visit by plant manager 3/21 |
| DC-003 | 2025-03-20 | 2025-03-20 | 2:15 pm | School, parent | Dust on cars in pickup line. Asked if it is silica. | Referred to F. Dominguez |
| DC-004 | 2025-04-03 | 2025-04-02 | morning | School, principal | Dust again with the north wind, not as bad. | Logged |
| DC-005 | 2025-05-07 | 2025-05-06 | midday | 118 Pine Hollow Rd | Trucks raising dust, porch covered. | Asked plant to water R2 |
| DC-006 | 2025-06-23 | 2025-06-21 | 10 am-4 pm | 142 Pine Hollow Rd | Can taste it. Truck road behind the house. | Water truck sent |
| DC-007 | 2025-07-09 | 2025-07-08 | two days | School, principal | Summer camp here. Haze worse than March to look at, sky is milky. Is this the sand plant again? | OPEN, no reply sent |
| DC-008 | 2025-07-10 | 2025-07-09 | all day | 131 Pine Hollow Rd | Haze everywhere even with trucks stopped at night. | OPEN |
| DC-009 | 2025-07-30 | 2025-07-29 | afternoon | 118 Pine Hollow Rd | Road dust, third time this summer. | Logged |
| DC-010 | 2025-08-18 | 2025-08-15 | afternoon | 156 Pine Hollow Rd | Trucks on the load-out road. | Logged |
| DC-011 | 2025-08-29 | 2025-08-29 | 11 am | 142 Pine Hollow Rd | Dust off road. Husband has COPD. | Plant watered R2 twice |
| DC-012 | 2025-09-01 | 2025-08-30 | midday | 131 Pine Hollow Rd | Saturday loading, dust over the yard. | Logged |
| DC-013 | 2025-09-17 | 2025-09-17 | 9 am | 118 Pine Hollow Rd | Worst yet. No wind and it just hangs. | Plant manager called back |
| DC-014 | 2025-09-17 | 2025-09-17 | 1 pm | 142 Pine Hollow Rd | Same. Wants someone to come and look. | Visit 9/18 |
| DC-015 | 2025-09-17 | 2025-09-17 | 3:30 pm | 163 Pine Hollow Rd | Asked whether road salt would get in her well. | OPEN |
| DC-016 | 2025-09-30 | 2025-09-29 | morning | 156 Pine Hollow Rd | Truck dust before the rain came. | Logged |
| DC-017 | 2025-10-29 | 2025-10-28 | midday | 131 Pine Hollow Rd | Dust from sand trucks. | Logged |
| DC-018 | 2025-11-06 | 2025-11-05 | morning | School, front office | Light dust, recess kept indoors. | Logged |
| DC-019 | 2025-12-01 | 2025-11-26 | overnight | School, front office | Found on return from Thanksgiving: film on the buses and on the HVAC intake screen. | Filters replaced at our cost |
| DC-020 | 2026-01-20 | 2026-01-20 | 8 am | School, principal | Same as last March. Wants to know in writing what we are going to do. | Letter 1/21 |
| DC-021 | 2026-01-20 | 2026-01-20 | 3 pm | School, parent | Child with asthma kept home. | Logged |

## Dust\_Quotes\_RBurton\_06Feb2026.xlsx

[Open the file](inputs/Dust_Quotes_RBurton_06Feb2026.xlsx) · Excel workbook, 7 KB

**Sheet: Quotes**

| Bayou Pierre dust control - budget quotes collected by R. Burton, 6 Feb 2026. Good for 45 days. Tax and freight included. |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Ref | Item | Supplier | Price | Basis | Lead time from PO | What the supplier says |
| Q1 | Magnesium chloride brine, 30 %, sprayed on road | Red River Road Products | \$1.42 per gal applied, plus one-time blade, shape and pre-wet: R2 \$18,500, R1 \$26,000 | 0.5 gal per sq yd of traveled width each application | 3 weeks | "Up to 95 % control." Four applications in the first year in this rainfall. Needs two dry days after spraying. |
| Q2 | Acrylic tackifier on cell surfaces (forms a crust) | Ark-Tex Erosion Control | \$1,480 per acre, plus \$3,500 mobilization per visit | Sprayed once per visit; any areas can be combined in a visit | 1 week | Lasts 5-6 months. Surface must not be driven on, dug or turned; re-spray if it is. 45 F and rising, no rain for 24 h. Not offered for roads above 100 vehicles a day. |
| Q3 | Soil cover on Cell 1, 6 in. overburden, bermuda seed | Caddo Dirt &amp; Grading | \$8,900 per acre, 22 acres | About 17,700 cu yd from the pit overburden pile, hauled on R1. Dozer rips and levels the surface first | 2 weeks, then 4 weeks on site | "Permanent fix." Seed goes down when soil is warm. |
| Q4 | Pave R2, 4 in. asphalt on lime-treated base | Bossier Paving Partners | \$612,000 | R2 full length, 30 ft | 10 weeks | "Takes road dust down 99 %." |
| Q5 | Second water truck, 4,000 gal, with driver | Pelican Equipment Rental | \$12,500 per month, 8-month minimum | One shift | Immediate |   |
| Q6 | Wind fence, 8 ft, 50 % porous, on posts | Gulf Windscreen | \$148,000 | 3,900 ft in four rows across Cell 2 | 5 weeks | Rows can be unbolted for the excavator. |
| Q7 | Solid-set sprinklers on Cell 2 | DeSoto Irrigation | \$186,000 | 14 acres, 0.15 in. per cycle | 6 weeks | One cycle every 3 hours holds the surface in a dry wind. Cake will take longer to dry. |
| Q8 | Dome over product stockpile | Span-Tek Structures | \$1,150,000 | 340 x 250 ft | 9 months |   |
| Q9 | Belt filter press for fines, replaces drying cell | Delta Process Equipment | \$4,100,000 | Budget figure, plus or minus 30 % | 14 months | Cake goes straight to the pit. |
| Q10 | New weir boards and walkway, Cell 3 | Shreve Fabricators | \$41,000 | Pool can be set in 0.2 ft steps to 146.8 | 4 weeks, fitted same day |   |
| Q11 | Alarms and live data on M1, M2 and met tower, with daily site wind forecast | Plains Air Instruments | \$18,400 setup plus \$1,300 per month | 12-month term | 2 weeks | Texts and calls out of hours. Monthly report for posting. |
| Q12 | Gate, boulders and berm to close the Cell 1 gap | Caddo Dirt &amp; Grading | \$16,400 | Northwest corner | 1 week |   |
| Q13 | Crushed limestone surface on R1, 4 in. | Ouachita Aggregates | \$236,000 | R1 full length, 40 ft | 4 weeks | Silt content 5 % or so once trafficked. |

## FW\_free\_water\_and\_my\_dust\_list.eml

[Open the file](inputs/FW_free_water_and_my_dust_list.eml) · email, 2 KB

```
From: Dwight Hollis <dwight.hollis@talbridge-energy.com>
To: Diana Choi <diana.choi@talbridge-energy.com>
Cc: Kai Nelson <kai.nelson@talbridge-energy.com>, Jennifer Fowler <jennifer.fowler@talbridge-energy.com>
Date: Fri, 06 Feb 2026 16:42:10 -0600
Subject: FW: free water for the roads / my dust list

Diana, Kai,

I know you are working on the dust plan and I appreciate it. I have been
out here nine years so here is what I would do with Jennifer's money.

1. Cover Cell 1 with red clay and grass it. It is 22 acres, the biggest
   bare patch we have, and nothing is going into it any more. Do it once
   and it is done. $195,800.
2. Second water truck for eight months, $100,000, running the free
   produced water Abigail is offering below. That gets both roads wet all
   day and we stop fighting over the river. This is the part I like best.
3. On windy days I will shut down the excavator in Cell 2 and slow the
   pit trucks to 15. Costs nothing.
4. Next year's budget, put a dome on the product pile. It is 97 percent
   silica and it is what everybody sees from the road.

That is $295,800 and it fits. If you two are good with it I can have dirt
moving on Cell 1 by the first of March.

Please do not cut my tons. Completions is already calling me every day.

Dwight

-----Original Message-----
From: Abigail Hernandez <abigail.hernandez@talbridge-energy.com>
Sent: Thursday, February 5, 2026 10:08 AM
To: Dwight Hollis <dwight.hollis@talbridge-energy.com>
Subject: free water for the roads

Hi Dwight,

Following up on what we talked about. Water Management can send you up to
60,000 gal a day of produced water from the Bethel battery, trucked at our
cost, since we are paying to inject it anyway. I know some places put it
on roads for dust. Last analysis is below. I have not asked anyone in
regulatory yet, so that would be yours to run down.

Bethel battery, composite, sampled 12 Dec 2025
  Total dissolved solids     168,000 mg/L
  Chloride                   101,000 mg/L
  Sodium                      47,500 mg/L
  Calcium                     12,800 mg/L
  Barium                         610 mg/L
  Iron                            74 mg/L
  Oil and grease                  38 mg/L
  Radium-226                     410 pCi/L
  Radium-228                     365 pCi/L
  pH                             5.9

Abigail Hernandez
Water Management, Haynesville Business Unit
```

## Letter\_CypressSlough\_21Jan2026.pdf

[Open the file](inputs/Letter_CypressSlough_21Jan2026.pdf) · PDF, 2 KB

```
Talbridge Energy Corporation
Page 1
Talbridge Energy Corporation
Haynesville Business Unit, Shreveport, Louisiana
21 January 2026
The Principal, Cypress Slough Elementary School
Residents of Pine Hollow Road
DeSoto Parish, Louisiana
Dear Principal and neighbors,
Dust from our Bayou Pierre plant reached the school again yesterday. I am sorry. You asked for something
in writing about what we will do, and this is it. Our Vice President of Operations, Jennifer Fowler, has
approved these commitments.
1. On a day as bad as the worst day last year, the air at the school and at the homes on Pine Hollow Road
will stay within 80 percent of the federal 24-hour health standard for PM10. That counts all the dust in the
air, not only ours.
2. On a day like 20 March 2025, the fine crystalline silica reaching the school from our plant will be no
more than half what it was.
3. The measures that do this will be working by Monday 6 April 2026, when students come back from
spring break.
4. We will post the readings from both monitors every month.
We will send you our plan in February, in plain words, with what you can expect to notice and when.
Sincerely,
Fatima Dominguez
Community Relations
fatima.dominguez@talbridge-energy.com
```

## RR-26-0118\_Lab\_Report.pdf

[Open the file](inputs/RR-26-0118_Lab_Report.pdf) · PDF, 4 KB

```
RR-26-0118   Red River Materials Laboratory, Inc.
Page 1
Red River Materials Laboratory, Inc.
Shreveport, Louisiana
LABORATORY REPORT RR-26-0118
Client: Talbridge Energy Corporation, Bayou Pierre Sand Mine. Attention: Anita Rojas
Sampled 27 and 28 January 2026. Received 28 January 2026. Reported 5 February 2026.
Table 1. Surface material
Sample
Location
Silt, % passing 200
mesh (dry sieve)
Moisture,
%
Threshold friction
velocity, m/s
Remarks
BP-01
Cell 1, crust in place
see remark
1.9
above 1.25
Portable wind tunnel on
the surface. No movement
at tunnel limit
BP-02
Cell 1, NW corner, loose
71
0.8
0.45
Field sieving
BP-03
Cell 2, four-strip
composite
78
1.1
0.43
Field sieving
BP-04
Cell 3, dry beach
66
1.6
0.47
Field sieving
BP-05
R1 pit haul road
8.6
1.4
not run
Composite of 3 strips
across road
BP-06
R2 load-out road
6.4
0.9
not run
Composite of 3 strips
across road
BP-07
Scale house apron
(asphalt)
silt loading 11.8 g/m2
not run
Vacuumed, 3 m x 3 m
BP-08
Product stockpile
0.3
5.2
no movement
Damp, as found
Threshold values are corrected for non-erodible material. Silt by ASTM C136 on dried material.
Table 2. Quartz by X-ray diffraction
Sample
Quartz in whole
sample, weight %
Minus 10 micron material,
weight % of sample
Quartz in minus 10 micron
fraction, weight fraction
Other minerals in minus 10
micron fraction
BP-01
58
not separated
not run
BP-02
57
24
0.46
kaolinite, illite, feldspar
BP-03
55
29
0.43
kaolinite, illite, smectite
BP-04
59
21
0.41
kaolinite, illite, smectite
BP-05
74
2.6
0.16
kaolinite, goethite, hematite
BP-06
91
1.7
0.31
kaolinite, feldspar
BP-07
88
not separated
not run
BP-08
97
0.02
too little to run
Quartz by XRD with internal standard after settling separation in water. Reporting uncertainty on the fine fraction is plus or minus
0.04 (95 %). No cristobalite or tridymite found in any sample.
Results apply to the samples as received.
```

## Walkover\_Notes\_27-28Jan2026.docx

[Open the file](inputs/Walkover_Notes_27-28Jan2026.docx) · Word document, 38 KB

#### Bayou Pierre walkover, 27 and 28 January 2026

Anita Rojas, site environmental coordinator. With the cells foreman both days. Last rain 24 January, 0.2 in. Sample numbers match the lab chain of custody.

##### Tuesday 27 January, cells

Cell 1. No slurry since 14 June. Walked three lines across. Hard crust over nearly all of it, 10 to 14 mm, gray, rings when you tap it, cracked in plates but the edges are tight. Could not lift it with a boot heel. Wiped a glove on it and the glove stayed nearly clean. Some green coming in along the south dike. Took BP-01 from the crust.

Cell 1, northwest corner is different. The boundary fence is down for about 60 ft and people have been coming in on four-wheelers from the power line. The cells crew also turn their trucks there. Crust is gone, powder to the ankle, ripples in it. Took BP-02. Walked the edge with the GPS, plant grid, feet:

| **Point** | **Easting** | **Northing** |
|-----------|-------------|--------------|
| 1         | 3722        | 3358         |
| 2         | 4166        | 3358         |
| 3         | 4149        | 3082         |
| 4         | 4000        | 2933         |
| 5         | 3714        | 2966         |
| back to 1 |             |              |

Cell 2. All four strips open. The long-reach goes through every strip on Mondays and Thursdays to get the cake dry, so it was loose on top from end to end, light gray, fine as flour. Dust lifting off 2C with hardly any wind at 11 am. BP-03 is a composite of the four strips.

Asked the foreman why all four at once. "Because the machine is here and it has the time. From November through April cake takes about four weeks to get dry enough to dig, so any two strips would carry us. May to October one would. We would dig a pair out, trim it, leave it alone, and swap over every four weeks." I asked if the pair left alone could be kept clear of traffic. He said yes, the access is off the outside dike. Dug-out strips look the same as the rest, loose on top.

Cell 3. Slurry comes in at the south end. Beach on the north and east sides, damp near the water and dry and powdery higher up. New material goes over it every day and dries. BP-04 from the dry part. There is plenty of dike above the water. The boards in the weir are at the top of their slots.

##### Wednesday 28 January, roads and plant

R1. Clayey sand and ironstone gravel, red-brown. Crown gone in the middle third. Fines pushed to the edges. BP-05. Runoff from the last rain had gone down the inside ditch to the reclaim pond.

R2. Sand spilled from trucks along the whole length, ground to flour in the wheel paths. BP-06. Ditch on the house side runs to Outfall 002. Trucks were nose to tail at 7 am.

Scale house apron. Asphalt, about 200 ft. Sweeper comes Fridays. You can see the wheel tracks in sand on it. BP-07 vacuumed from a taped square.

Product stockpile. Damp, coarse, clean. Wind was about 15 mph by then and nothing was moving on it. BP-08. Dwight came by and said this is the pile people point at from the road.

Pit overburden pile. Red clay, good material, about 60,000 cu yd.

Water truck. Driver does R1 mostly. He says R2 gets one pass in the morning "if they haven't started loading yet".

## Water\_Permit\_Extracts.pdf

[Open the file](inputs/Water_Permit_Extracts.pdf) · PDF, 3 KB

```
Permit extracts, 12 January 2026
Page 1
Bayou Pierre Sand Mine: water and discharge conditions that apply on site
Extracts compiled by Anita Rojas, 12 January 2026. Full documents in the site file.
A. Surface water agreement, State of Louisiana, CEA-BP-0417 (Bayou Pierre)
A.3 Withdrawal at the plant intake shall not exceed 1,100,000 gallons in any calendar day from 1
November through 31 May, nor 950,000 gallons in any calendar day from 1 June through 31 October.
A.4 Limits apply to the sum of all uses on site, including dust control. The limits are not averaged.
A.7 A request to amend limits will be considered on a full application. Allow 180 days.
B. Water discharge permit, LPDES LA0129947 (extract)
Outfall
Source
Parameter
Daily maximum
001
Reclaim pond overflow (storm only)
Total suspended solids
45 mg/L
001
Chloride
250 mg/L
002
Stormwater, R2 ditch and north pad
Total suspended solids
100 mg/L
002
Oil and grease
15 mg/L
002
Chloride
Report
both
pH
6.0 to 9.0
Part II.14 The permittee shall give the Department written notice, with the safety data sheet and application
rate, at least 14 days before first use of a chemical dust suppressant in an area draining to Outfall 002.
Chloride at Outfall 002 shall then be sampled at the first discharge after each application.
Part II.15 No process water and no exploration and production waste shall be discharged through Outfall
001 or 002.
C. Fines cells, dike conditions
C.2 Cell 3: the operating pool shall be kept at least 2.0 feet below the lowest point of the dike crest at all
times. This allowance includes the design storm and wave run-up.
C.5 Changes of pool level within C.2 do not need approval. The engineer of record is to be told in writing
before a change of more than 0.3 foot.
C.6 Pool level is to be read and logged daily.
```
