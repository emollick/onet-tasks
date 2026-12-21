# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Corn\_Population\_Trial\_2025-2026.xlsx

[Open the file](inputs/Corn_Population_Trial_2025-2026.xlsx) · Excel workbook, 40 KB

**Sheet: Protocol**

| Three Crossings Cattle Company, Farm Division |   |
|---|---|
| Corn population trial 2025-2026: protocol and column key |   |
| Trial | Corn hybrid x seeding rate, irrigated, strip-block layout |
| Site-years | 2025: KE-07 (Kersey).  2026: NU-05 (Nunn). |
| Hybrids | KR 9207, KR 9453, KR 9618, KR 9924, KR 10130 (Kestrel Ridge Seed) |
| Target rates | 22,000 / 26,000 / 30,000 / 34,000 / 38,000 seeds per acre |
| Plot size | 60 ft (24 rows) x 240 ft. Strips run E-W at KE-07, N-S at NU-05. Hybrids randomized by strip, rates randomized in blocks along the strip. |
| Planted | KE-07 April 29, 2025.  NU-05 May 5, 2026.  Planter 1 at both sites. |
| Harvested | KE-07 October 9-10, 2025.  NU-05 October 13-14, 2026. 12-row head, center 12 rows of each plot. |
| Previous crop | Pinto beans at KE-07, winter wheat at NU-05. |
| Irrigation | Full irrigation at both sites. No hail, no frost before black layer. |
| Plot screening | Headland plots, and plots with less than 85% of their area in one management zone, were removed before export. Plots carry their center coordinates (WGS 84). Zone class is not in the table; get it from the zone layer. |
| Exported | November 12, 2026, N. Stone / A. Wong |
| Column | Meaning |
| PLOT\_ID | Field - strip - plot along strip |
| TARGET\_RATE | Prescribed seeds/ac |
| APPLIED\_RATE | As-planted seeds/ac from the planter monitor, plot average |
| FINAL\_STAND | Harvest stand, plants/ac |
| MOIST\_PCT | Grain moisture at harvest, % |
| YLD\_DRY | Grain yield, bu/ac corrected to 15.5% moisture |
| LAT, LON | Plot center, decimal degrees, WGS 84 |
| FLAG | Blank = good plot. SKIP = row units plugged or skipped. WT = pivot wheel track through the harvest rows. STK = pivot stuck, ponding. Flagged plots are not used in analysis. |

**Sheet: Plots**

| PLOT\_ID | YEAR | FIELD | STRIP | HYBRID | TARGET\_RATE | APPLIED\_RATE | FINAL\_STAND | MOIST\_PCT | YLD\_DRY | LAT | LON | FLAG |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| KE07-01-01 | 2025 | KE-07 | 1 | KR 9924 | 22000 | 21710 | 19300 | 22 | 193.8 | 40.4124 | -104.525 |   |
| KE07-01-02 | 2025 | KE-07 | 1 | KR 9924 | 34000 | 34180 | 31700 | 22.9 | 213.7 | 40.4124 | -104.524 |   |
| KE07-02-01 | 2025 | KE-07 | 2 | KR 9453 | 30000 | 30090 | 28100 | 19.3 | 203.9 | 40.4122 | -104.525 |   |
| KE07-02-02 | 2025 | KE-07 | 2 | KR 9453 | 34000 | 34020 | 22100 | 18.4 | 166.4 | 40.4122 | -104.524 | SKIP |
| KE07-02-03 | 2025 | KE-07 | 2 | KR 9453 | 22000 | 22230 | 21000 | 19.2 | 199.6 | 40.4122 | -104.523 |   |
| KE07-03-01 | 2025 | KE-07 | 3 | KR 9618 | 22000 | 22000 | 20700 | 21 | 183.6 | 40.412 | -104.525 |   |
| KE07-03-02 | 2025 | KE-07 | 3 | KR 9618 | 38000 | 38120 | 36100 | 20.7 | 195.7 | 40.412 | -104.524 |   |
| KE07-03-03 | 2025 | KE-07 | 3 | KR 9618 | 30000 | 29920 | 27900 | 21 | 208.3 | 40.412 | -104.523 |   |
| KE07-04-01 | 2025 | KE-07 | 4 | KR 10130 | 22000 | 22180 | 20600 | 24.2 | 211.7 | 40.4119 | -104.527 |   |
| KE07-04-02 | 2025 | KE-07 | 4 | KR 10130 | 26000 | 25870 | 24400 | 24.5 | 227.3 | 40.4119 | -104.526 |   |
| KE07-04-03 | 2025 | KE-07 | 4 | KR 10130 | 30000 | 30420 | 28400 | 24.7 | 204.1 | 40.4119 | -104.525 |   |
| KE07-04-04 | 2025 | KE-07 | 4 | KR 10130 | 22000 | 21930 | 19800 | 24.2 | 185.4 | 40.4119 | -104.524 |   |
| KE07-04-05 | 2025 | KE-07 | 4 | KR 10130 | 34000 | 34290 | 32100 | 24.7 | 212.2 | 40.4119 | -104.523 |   |
| KE07-05-01 | 2025 | KE-07 | 5 | KR 10130 | 26000 | 25990 | 24400 | 24 | 226.1 | 40.4117 | -104.527 |   |
| KE07-05-02 | 2025 | KE-07 | 5 | KR 10130 | 34000 | 34240 | 32200 | 24.5 | 237.5 | 40.4117 | -104.526 |   |
| KE07-05-03 | 2025 | KE-07 | 5 | KR 10130 | 22000 | 22110 | 20300 | 24 | 192.4 | 40.4117 | -104.524 |   |
| KE07-05-04 | 2025 | KE-07 | 5 | KR 10130 | 34000 | 33950 | 31600 | 23.1 | 203.4 | 40.4117 | -104.523 |   |
| KE07-05-05 | 2025 | KE-07 | 5 | KR 10130 | 26000 | 26230 | 24000 | 24.5 | 160.9 | 40.4117 | -104.523 |   |
| KE07-06-01 | 2025 | KE-07 | 6 | KR 9207 | 34000 | 33830 | 32700 | 18.4 | 223.3 | 40.4116 | -104.527 |   |
| KE07-06-02 | 2025 | KE-07 | 6 | KR 9207 | 26000 | 26270 | 24600 | 17.7 | 224.5 | 40.4115 | -104.526 |   |
| KE07-06-03 | 2025 | KE-07 | 6 | KR 9207 | 26000 | 26140 | 24200 | 17.6 | 186.3 | 40.4115 | -104.524 | STK |
| KE07-06-04 | 2025 | KE-07 | 6 | KR 9207 | 34000 | 33870 | 30900 | 17.4 | 212 | 40.4115 | -104.523 |   |
| KE07-06-05 | 2025 | KE-07 | 6 | KR 9207 | 38000 | 38110 | 35100 | 18 | 156.6 | 40.4115 | -104.523 |   |
| KE07-07-01 | 2025 | KE-07 | 7 | KR 9453 | 38000 | 38270 | 26000 | 17.8 | 195 | 40.4114 | -104.527 | SKIP |
| KE07-07-02 | 2025 | KE-07 | 7 | KR 9453 | 22000 | 22170 | 20800 | 19.9 | 209.3 | 40.4114 | -104.526 |   |
| KE07-07-03 | 2025 | KE-07 | 7 | KR 9453 | 30000 | 29940 | 27300 | 18.3 | 203.6 | 40.4114 | -104.524 |   |
| KE07-07-04 | 2025 | KE-07 | 7 | KR 9453 | 26000 | 25980 | 24300 | 18.3 | 208.6 | 40.4114 | -104.523 |   |
| KE07-07-05 | 2025 | KE-07 | 7 | KR 9453 | 22000 | 21890 | 20000 | 19.2 | 156.6 | 40.4114 | -104.523 |   |
| KE07-08-01 | 2025 | KE-07 | 8 | KR 9924 | 34000 | 34390 | 32500 | 23.6 | 242 | 40.4112 | -104.528 |   |
| KE07-08-02 | 2025 | KE-07 | 8 | KR 9924 | 38000 | 37450 | 36400 | 22.2 | 245.3 | 40.4112 | -104.527 |   |
| KE07-08-03 | 2025 | KE-07 | 8 | KR 9924 | 30000 | 30630 | 29200 | 21.7 | 240.6 | 40.4112 | -104.526 |   |
| KE07-08-04 | 2025 | KE-07 | 8 | KR 9924 | 30000 | 29710 | 27200 | 22.7 | 209.3 | 40.4112 | -104.524 |   |
| KE07-08-05 | 2025 | KE-07 | 8 | KR 9924 | 34000 | 34030 | 31200 | 23.4 | 157.7 | 40.4112 | -104.523 |   |
| KE07-08-06 | 2025 | KE-07 | 8 | KR 9924 | 38000 | 38300 | 34400 | 22.8 | 139.8 | 40.4112 | -104.522 |   |
| KE07-09-01 | 2025 | KE-07 | 9 | KR 9618 | 34000 | 33800 | 31200 | 20.3 | 245 | 40.4111 | -104.528 |   |
| KE07-09-02 | 2025 | KE-07 | 9 | KR 9618 | 38000 | 38090 | 35500 | 19.9 | 243 | 40.4111 | -104.527 |   |
| KE07-09-03 | 2025 | KE-07 | 9 | KR 9618 | 30000 | 29570 | 28000 | 20 | 241 | 40.4111 | -104.526 |   |
| KE07-09-04 | 2025 | KE-07 | 9 | KR 9618 | 34000 | 34080 | 32500 | 20.5 | 202.4 | 40.411 | -104.524 |   |
| KE07-09-05 | 2025 | KE-07 | 9 | KR 9618 | 30000 | 29790 | 26400 | 20.4 | 152 | 40.411 | -104.523 |   |
| KE07-09-06 | 2025 | KE-07 | 9 | KR 9618 | 26000 | 26030 | 23400 | 20.9 | 144.3 | 40.411 | -104.522 |   |
| KE07-10-01 | 2025 | KE-07 | 10 | KR 9924 | 22000 | 22190 | 20500 | 22.6 | 215.1 | 40.4109 | -104.528 |   |
| KE07-10-02 | 2025 | KE-07 | 10 | KR 9924 | 34000 | 34260 | 31900 | 22.3 | 248.8 | 40.4109 | -104.527 |   |
| KE07-10-03 | 2025 | KE-07 | 10 | KR 9924 | 30000 | 29840 | 28200 | 23.6 | 238.7 | 40.4109 | -104.526 |   |
| KE07-10-04 | 2025 | KE-07 | 10 | KR 9924 | 38000 | 37690 | 35200 | 23 | 247 | 40.4109 | -104.525 |   |
| KE07-10-05 | 2025 | KE-07 | 10 | KR 9924 | 38000 | 37770 | 35400 | 22.7 | 222.8 | 40.4109 | -104.524 |   |
| KE07-10-06 | 2025 | KE-07 | 10 | KR 9924 | 26000 | 26150 | 23500 | 23.1 | 156 | 40.4109 | -104.523 |   |
| KE07-10-07 | 2025 | KE-07 | 10 | KR 9924 | 22000 | 22100 | 20200 | 22.9 | 147.9 | 40.4109 | -104.522 |   |
| KE07-11-01 | 2025 | KE-07 | 11 | KR 10130 | 22000 | 21750 | 20400 | 24.7 | 217 | 40.4107 | -104.528 |   |
| KE07-11-02 | 2025 | KE-07 | 11 | KR 10130 | 30000 | 30160 | 28300 | 24 | 233.4 | 40.4107 | -104.527 |   |
| KE07-11-03 | 2025 | KE-07 | 11 | KR 10130 | 26000 | 26220 | 24800 | 24.6 | 224.5 | 40.4107 | -104.526 |   |
| KE07-11-04 | 2025 | KE-07 | 11 | KR 10130 | 34000 | 34120 | 32600 | 23.6 | 238.2 | 40.4107 | -104.525 |   |
| KE07-11-05 | 2025 | KE-07 | 11 | KR 10130 | 26000 | 25920 | 24400 | 23.9 | 196.6 | 40.4107 | -104.524 |   |
| KE07-11-06 | 2025 | KE-07 | 11 | KR 10130 | 22000 | 21670 | 19700 | 23.6 | 154.2 | 40.4107 | -104.523 |   |
| KE07-11-07 | 2025 | KE-07 | 11 | KR 10130 | 38000 | 37800 | 34000 | 23.7 | 148.3 | 40.4107 | -104.522 |   |
| KE07-12-01 | 2025 | KE-07 | 12 | KR 9453 | 38000 | 37730 | 35400 | 18.8 | 229.1 | 40.4106 | -104.528 |   |
| KE07-12-02 | 2025 | KE-07 | 12 | KR 9453 | 30000 | 30160 | 28900 | 18.8 | 227.2 | 40.4106 | -104.527 |   |
| KE07-12-03 | 2025 | KE-07 | 12 | KR 9453 | 26000 | 25950 | 24500 | 19.3 | 215.6 | 40.4106 | -104.526 |   |
| KE07-12-04 | 2025 | KE-07 | 12 | KR 9453 | 34000 | 34240 | 31700 | 18.1 | 231.1 | 40.4106 | -104.525 |   |
| KE07-12-05 | 2025 | KE-07 | 12 | KR 9453 | 22000 | 21930 | 20600 | 19.1 | 197.3 | 40.4106 | -104.524 |   |

… (457 more rows in the original file)

## Crop\_Plan\_2027\_v3.xlsx

[Open the file](inputs/Crop_Plan_2027_v3.xlsx) · Excel workbook, 8 KB

**Sheet: 2027 Crop Plan**

| Three Crossings Cattle Company, Farm Division: 2027 crop plan, irrigated pivots |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Version 3, November 9, 2026. Acres are irrigated acres inside the pivot boundary. |   |   |   |   |   |   |   |   |   |   |   |   |
| Field | Farm | Legal | Irrigated acres | Well capacity (gpm) | gpm/ac | 2024 crop | 2025 crop | 2026 crop | 2027 crop | Planter | Target planting | Farm manager |
| KE-02 | Kersey | SW 14-5N-64W | 121.5 | 790 | 6.5021 | Alfalfa | Alfalfa | Alfalfa | Alfalfa |   |   | Harold Peters |
| KE-04 | Kersey | NE 14-5N-64W | 121.8 | 810 | 6.6502 | Alfalfa | Corn | Sugar beets | Corn | Planter 1 | Apr 26-30 | Harold Peters |
| KE-07 | Kersey | SW 11-5N-64W | 121.9 | 805 | 6.6038 | Pinto beans | Corn (trial) | Winter wheat | Sugar beets |   |   | Harold Peters |
| KE-09 | Kersey | NW 23-5N-64W | 118.6 | 760 | 6.4081 | Corn | Sugar beets | Corn | Pinto beans |   |   | Harold Peters |
| KE-11 | Kersey | NW 22-5N-64W | 122 | 780 | 6.3934 | Sugar beets | Corn | Corn | Corn | Planter 1 | Apr 26-30 | Harold Peters |
| KE-12 | Kersey | SE 22-5N-64W | 122.1 | 785 | 6.4292 | Winter wheat | Alfalfa | Alfalfa | Alfalfa |   |   | Harold Peters |
| KE-15 | Kersey | SE 27-5N-64W | 120 | 740 | 6.1667 | Corn | Corn | Pinto beans | Corn | Planter 1 | May 1-4 | Harold Peters |
| NU-01 | Nunn | NE 8-9N-66W | 121.8 | 640 | 5.2545 | Winter wheat | Corn | Pinto beans | Winter wheat |   |   | Layla Ramirez |
| NU-02 | Nunn | NW 8-9N-66W | 121.9 | 655 | 5.3733 | Corn | Pinto beans | Winter wheat | Corn | Planter 2 | May 3-7 | Layla Ramirez |
| NU-05 | Nunn | SE 17-9N-66W | 121.9 | 660 | 5.4143 | Corn | Winter wheat | Corn (trial) | Pinto beans |   |   | Layla Ramirez |
| NU-06 | Nunn | NE 20-9N-66W | 91.4 | 520 | 5.6893 | Winter wheat | Pinto beans | Corn | Corn | Planter 2 | May 3-7 | Layla Ramirez |
| NU-09 | Nunn | SW 29-9N-66W | 100.4 | 340 | 3.3865 | Winter wheat | Fallow | Proso millet | Corn | Planter 2 | May 8-11 | Layla Ramirez |
| NU-10 | Nunn | NW 29-9N-66W | 119.4 | 355 | 2.9732 | Proso millet | Winter wheat | Sorghum-sudan | Winter wheat |   |   | Layla Ramirez |
| Total |   |   | 1524.7 |   |   |   |   |   |   |   |   |   |
| 2027 corn |   |   | 677.5 |   |   |   |   |   |   |   |   |   |
| 2027 corn fields shaded. |   |   |   |   |   |   |   |   |   |   |   |   |
| Planter 1: 24-row, 30 in., two-hybrid meters, variable rate. Stays at Kersey. |   |   |   |   |   |   |   |   |   |   |   |   |
| Planter 2: 16-row, 30 in., single hybrid, variable rate. Stays at Nunn. |   |   |   |   |   |   |   |   |   |   |   |   |
| NU-06 pivot is a 270-degree wiper (county road and building site on the south side). |   |   |   |   |   |   |   |   |   |   |   |   |

## FD-AG-014\_Corn\_Planting\_Standards\_r6.docx

[Open the file](inputs/FD-AG-014_Corn_Planting_Standards_r6.docx) · Word document, 37 KB

#### Corn Planting Standards: Hybrid Placement and Seeding Rate

Three Crossings Cattle Company, Farm Division  
Document FD-AG-014, revision 6, October 5, 2026. Owner: Abebe Wong, Agronomist

##### 1. Management zone classes

The same three classes are used on every pivot at both farms, so trial results by class carry from one field to another.

| Class | Available water, top 4 ft | Typical ground                         |
|-------|---------------------------|----------------------------------------|
| A     | 8.0 in. or more           | Clay loam and silt loam, flat          |
| B     | 6.0 to 7.9 in.            | Fine sandy loam and loam               |
| C     | Under 6.0 in.             | Loamy sand and sand, knolls and ridges |

##### 2. Hybrid placement

- Use only hybrids with two site-years in our own population trial.

- Maturity: no later than 102-day RM at Kersey and 96-day RM at Nunn.

- Corn after corn: below-ground rootworm trait, and a Goss's wilt rating of 6 or better.

- High-lime zones (pH 8.0 or higher with Medium or High lime in the zone layer): IDC rating of 6 or better.

- Planter 1 fields: up to two hybrids per field, changed on zone lines. Every zone gets a hybrid that meets the rules for that zone.

- Planter 2 fields: one hybrid for the whole field, and it has to meet the rules for every zone in the field.

- Among the hybrids that qualify, place the one, or the pair, with the highest return over seed cost for the field, weighted by zone acres.

##### 3. Seeding rate

- Set rates from our population trial by hybrid and zone class: quadratic yield response, both site-years together, with site-year accounted for.

- Plant the economic optimum, where the last 1,000 seeds just pay for themselves, not the rate with the highest yield. Use the corn price issued by Precision Ag each fall and the net seed price.

- Corn goes to our own bunkers as high-moisture corn. Do not charge drying or moisture dockage.

- Round to the nearest 500 seeds per acre.

- Fields with less than 4.0 gpm per acre of well capacity: no zone above 26,000 seeds per acre.

##### 4. Seed orders

- Seeds needed = zone acres x seeding rate, totaled by hybrid for each farm, plus 3% for fill, overlap and calibration.

- One unit is 80,000 kernels. Round up to whole units by hybrid and farm. Seed is not moved between farms.

##### 5. Prescription file

The data portal takes one GeoJSON for all fields, splits it by field and sends it to the planter monitors. WGS 84 longitude/latitude. One feature per zone in the zone layer, with zone boundaries unchanged. Attributes:

| Attribute | Type    | Content                                                                                          |
|-----------|---------|--------------------------------------------------------------------------------------------------|
| FIELD     | Text    | Field number, e.g. KE-04                                                                         |
| ZONE_ID   | Text    | As in the zone layer                                                                             |
| HYBRID    | Text    | As on the seed tag, e.g. KR 9207                                                                 |
| METER     | Integer | 1 or 2. Planter 1: the hybrid with more acres in the field goes in meter 1. Planter 2: always 1. |
| SEEDRATE  | Integer | Seeds per acre, no commas                                                                        |
| ACRES     | Decimal | As in the zone layer                                                                             |

## Kestrel\_Ridge\_2027\_Corn\_Guide\_and\_Quote.pdf

[Open the file](inputs/Kestrel_Ridge_2027_Corn_Guide_and_Quote.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Kestrel Ridge Seed
2027 corn guide and quote, northern Colorado. Prepared for Three Crossings Cattle Company, Farm Division. Quote KR-27-0418, November 10, 2026. Earl Zhou,
District Sales Manager, Greeley.
Hybrid ratings
Hybrid
RM
(days)
Insect trait
package
Below-ground
rootworm
trait
Herbicide
tolerance
Drought
IDC / high
pH
Goss's
wilt
Green-s
nap
Stalks
Ear type
Test
weight
KR 8955
89
DoubleGuard
No
GLY/GLU
7
6
6
7
6
Semi-flex
6
KR 9207
92
DoubleGuard
No
GLY/GLU
8
7
6
7
7
Flex
7
KR 9453
94
RootGuard
Complete
Yes
GLY/GLU
7
6
7
6
7
Semi-flex
7
KR 9618
96
RootGuard
Complete
Yes
GLY/GLU
5
4
7
6
7
Fixed
6
KR 9740 (new)
97
RootGuard
Complete
Yes
GLY/GLU
7
7
7
6
6
Semi-flex
7
KR 9924
99
DoubleGuard
No
GLY/GLU
5
5
5
5
6
Fixed
6
KR 10130
101
RootGuard
Complete
Yes
GLY/GLU
6
6
6
6
7
Semi-fixed
7
KR 10688
106
RootGuard
Complete
Yes
GLY/GLU
6
5
6
5
7
Semi-flex
7
Ratings run 1 to 9, with 9 the best. IDC is iron deficiency chlorosis. All packages are refuge-in-the-bag (5% blended refuge), so no separate structured refuge is needed
in Colorado. GLY/GLU is tolerance to glyphosate and glufosinate.

--- page 2 of 2 ---
Placement notes
KR 8955. Early option for short-season and replant use.
KR 9207. Dependable on sand and limited water. Ear flexes well, so it does not need high populations. No rootworm protection.
KR 9453. Rootworm-protected, steady across soil types. Good disease package for corn after corn.
KR 9618. Top-end yield on heavy, well-watered ground. Wants population. Keep off high-lime soils.
KR 9740. New for 2027. Broad placement with strong IDC and drought scores in our 2026 research plots.
KR 9924. Highest yield potential in the lineup under full irrigation in its zone. Rotated ground preferred.
KR 10130. Full-season, rootworm-protected, for the South Platte valley.
KR 10688. Full-season silage and grain for south of Interstate 76 and the lower valley.
Price per unit (80,000 kernels, treated)
Hybrid
List $/unit
Early-order discount
Early-order net $/unit
Supply at quote date
KR 8955
268.00
6%
251.92
Good
KR 9207
279.00
6%
262.26
Good
KR 9453
338.00
6%
317.72
Good
KR 9618
347.00
6%
326.18
Good
KR 9740 (new)
359.00
6%
337.46
Limited, 40 units
KR 9924
302.00
6%
283.88
Good
KR 10130
353.00
6%
331.82
Good
KR 10688
349.00
6%
328.06
Good
Terms. Early-order net price applies to orders confirmed by Friday, December 4, 2026. Sold in whole units; bulk boxes hold up to 50 units and can be part-filled. Price
includes fungicide/insecticide seed treatment and delivery to each farm. Delivery week of April 12, 2027. Unopened units may be returned for full credit until June 15,
2027.
```

## Mgmt\_Zones\_2027\_Corn.geojson

[Open the file](inputs/Mgmt_Zones_2027_Corn.geojson) · map data, 73 KB

```
{"type": "FeatureCollection", "name": "TCC_Mgmt_Zones_v2026-10", "features": [{"type": "Feature", "id": 1, "properties": {"FARM": "Kersey", "FIELD": "KE-04", "ZONE_ID": "KE-04-A1", "CLASS": "A", "ACRES": 63.8, "SOIL": "Nunn clay loam", "AWC_IN_4FT": 8.9, "OM_PCT": 2.1, "PH": 7.6, "LIME": "Low", "ECE": 0.8, "SLOPE_PCT": 0.5, "YLD_INDEX": 112, "LAYER_USE": "2027 corn"}, "geometry": {"type": "Polygon", "coordinates": [[[-104.512573, 40.4036405], [-104.5125837, 40.4034365], [-104.5126538, 40.4032286], [-104.5127691, 40.4030238], [-104.5129127, 40.4028263], [-104.5130679, 40.4026374], [-104.5132216, 40.4024554], [-104.5133666, 40.4022766], [-104.5135022, 40.4020967], [-104.5136338, 40.4019118], [-104.5137709, 40.40172], [-104.5139246, 40.4015217], [-104.5141053, 40.40132], [-104.5143206, 40.4011196], [-104.5145741, 40.4009264], [-104.5148656, 40.4007462], [-104.5151912, 40.4005842], [-104.5155448, 40.4004441], [-104.5159193, 40.4003288], [-104.5163071, 40.4002401], [-104.5167007, 40.4001792], [-104.5170928, 40.4001474], [-104.5174758, 40.4001461], [-104.5178416, 40.4001762], [-104.5181819, 40.4002381], [-104.5184888, 40.4003308], [-104.5187558, 40.4004515], [-104.5189793, 40.400595], [-104.5191599, 40.4007547], [-104.5193028, 40.4009226], [-104.5194174, 40.401091], [-104.5195163, 40.4012539], [-104.519613, 40.4014074], [-104.5197188, 40.401551], [-104.5198408, 40.4016877], [-104.5199798, 40.4018225], [-104.5200361, 40.4018749], [-104.5200381, 40.401932], [-104.5200265, 40.4021654], [-104.5199949, 40.4023977], [-104.5199435, 40.402628], [-104.5198725, 40.4028552], [-104.5197822, 40.4030784], [-104.519673, 40.4032966], [-104.5195454, 40.4035088], [-104.5193999, 40.4037142], [-104.5192371, 40.4039119], [-104.5190578, 40.404101], [-104.5188626, 40.4042808], [-104.5186525, 40.4044504], [-104.5184284, 40.4046092], [-104.5181911, 40.4047564], [-104.5179418, 40.4048914], [-104.5176819, 40.4050134], [-104.5173121, 40.4051242], [-104.5169275, 40.4051993], [-104.5165416, 40.405233], [-104.5161675, 40.4052244], [-104.5158168, 40.4051775], [-104.5154967, 40.4051004], [-104.5152084, 40.405004], [-104.5149469, 40.4048997], [-104.5147026, 40.4047973], [-104.5144636, 40.4047033], [-104.5142195, 40.4046192], [-104.513964, 40.4045422], [-104.5136976, 40.4044657], [-104.5134281, 40.4043809], [-104.5131693, 40.4042796], [-104.5129388, 40.4041556], [-104.5127543, 40.4040062], [-104.5126298, 40.4038329], [-104.512573, 40.4036405]]]}}, {"type": "Feature", "id": 2, "properties": {"FARM": "Kersey", "FIELD": "KE-04", "ZONE_ID": "KE-04-B1", "CLASS": "B", "ACRES": 52.8, "SOIL": "Olney fine sandy loam", "AWC_IN_4FT": 6.8, "OM_PCT": 1.4, "PH": 7.7, "LIME": "Low", "ECE": 0.6, "SLOPE_PCT": 1.4, "YLD_INDEX": 98, "LAYER_USE": "2027 corn"}, "geometry": {"type": "Polygon", "coordinates": [[[-104.5107942, 40.4011968], [-104.5108653, 40.4009696], [-104.5109556, 40.4007465], [-104.5110648, 40.4005283], [-104.5111924, 40.400316], [-104.5113179, 40.4001389], [-104.5113941, 40.4002025], [-104.511496, 40.4002739], [-104.5116066, 40.4003397], [-104.5117243, 40.4003992], [-104.5118476, 40.4004516], [-104.5119751, 40.4004959], [-104.512105, 40.4005309], [-104.5122353, 40.4005553], [-104.5123635, 40.400568], [-104.5124871, 40.4005686], [-104.5126037, 40.4005573], [-104.5127115, 40.4005354], [-104.5128101, 40.4005052], [-104.5129001, 40.4004693], [-104.5129836, 40.4004305], [-104.5130633, 40.400391], [-104.513142, 40.400352], [-104.5132217, 40.4003134], [-104.5133025, 40.4002738], [-104.5133827, 40.4002309], [-104.5134584, 40.4001822], [-104.513524, 40.4001254], [-104.5135734, 40.4000593], [-104.5136011, 40.3999842], [-104.5136032, 40.3999016], [-104.5135786, 40.3998146], [-104.5135296, 40.3997268], [-104.513461, 40.3996415], [-104.5133799, 40.3995613], [-104.513294, 40.3994872], [-104.5132104, 40.3994186], [-104.5131342, 40.3993535], [-104.5130675, 40.3992888], [-104.5130093, 40.3992215], [-104.5129558, 40.399149], [-104.5129017, 40.3990706], [-104.5128409, 40.3989869], [-104.512796, 40.3989336], [-104.5125467, 40.3990685], [-104.512796, 40.3989335], [-104.5130564, 40.3988113], [-104.5133267, 40.3987023], [-104.5136057, 40.3986071], [-104.5138922, 40.398526], [-104.5141851, 40.3984594], [-104.514483, 40.3984076], [-104.5147847, 40.3983708], [-104.515089, 40.3983492], [-104.5153944, 40.3983428], [-104.5156997, 40.3983518], [-104.5160036, 40.3983759], [-104.5163048, 40.3984152], [-104.516602, 40.3984695], [-104.5168939, 40.3985386], [-104.5171792, 40.398622], [-104.5174568, 40.3987196], [-104.5177255, 40.3988308], [-104.5179841, 40.3989553], [-104.5182315, 40.3990924], [-104.5184666, 40.3992415], [-104.5186885, 40.3994022], [-104.5188961, 40.3995735], [-104.5190887, 40.3997549], [-104.5192653, 40.3999455], [-104.5194252, 40.4001445], [-104.5195678, 40.4003512], [-104.5196924, 40.4005644], [-104.5197985, 40.4007835], [-104.5198856, 40.4010074], [-104.5199533, 40.4012352], [-104.5200015, 40.4014659], [-104.5200298, 40.4016985], [-104.52003606930572, 40.401874871431964], [-104.5199798, 40.4018225], [-104.5198408, 40.4016877], [-104.5197188, 40.401551], [-104.519613, 40.4014074], [-104.5195163, 40.4012539], [-104.5194174, 40.401091], [-104.5193028, 40.4009226], [-104.5191599, 40.4007547], [-104.5189793, 40.400595], [-104.5187558, 40.4004515], [-104.5184888, 40.4003308], [-104.5181819, 40.4002381], [-104.5178416, 40.4001762], [-104.5174758, 40.4001461], [-104.5170928, 40.4001474], [-104.5167007, 40.4001792], [-104.5163071, 40.4002401], [-104.5159193, 40.4003288], [-104.5155448, 40.4004441], [-104.5151912, 40.4005842], [-104.5148656, 40.4007462], [-104.5145741, 40.4009264], [-104.5143206, 40.4011196], [-104.5141053, 40.40132], [-104.5139246, 40.4015217], [-104.5137709, 40.40172], [-104.5136338, 40.4019118], [-104.5135022, 40.4020967], [-104.5133666, 40.4022766], [-104.5132216, 40.4024554], [-104.5130679, 40.4026374], [-104.5129127, 40.4028263], [-104.5127691, 40.4030238], [-104.5126538, 40.4032286], [-104.5125837, 40.4034365], [-104.512573, 40.4036405], [-104.5126298, 40.4038329], [-104.5127543, 40.4040062], [-104.5129388, 40.4041556], [-104.5131693, 40.4042796], [-104.5134281, 40.4043809], [-104.5136976, 40.4044657], [-104.513964, 40.4045422], [-104.5142195, 40.4046192], [-104.5144636, 40.4047033], [-104.5147026, 40.4047973], [-104.5149469, 40.4048997], [-104.5152084, 40.405004], [-104.5154967, 40.4051004], [-104.5158168, 40.4051775], [-104.5161675, 40.4052244], [-104.5165416, 40.405233], [-104.5169275, 40.4051993], [-104.5173121, 40.4051242], [-104.5176819, 40.4050134], [-104.5176814, 40.4050137], [-104.5174111, 40.4051227], [-104.5171321, 40.4052179], [-104.5168455, 40.405299], [-104.5165526, 40.4053656], [-104.5162547, 40.4054174], [-104.5159529, 40.4054542], [-104.5156486, 40.4054758], [-104.5153432, 40.4054822], [-104.5150378, 40.4054732], [-104.5147339, 40.4054491], [-104.5144327, 40.4054098], [-104.5141355, 40.4053555], [-104.5138436, 40.4052864], [-104.5135582, 40.4052029], [-104.5132805, 40.4051054], [-104.5130118, 40.4049941], [-104.5127533, 40.4048697], [-104.5125059, 40.4047326], [-104.5122707, 40.4045834], [-104.5120489, 40.4044227], [-104.5118412, 40.4042514], [-104.5116487, 40.40407], [-104.5114721, 40.4038794], [-104.5113121, 40.4036803], [-104.5111696, 40.4034737], [-104.511045, 40.4032604], [-104.510939, 40.4030413], [-104.5108519, 40.4028174], [-104.5107841, 40.4025896], [-104.510736, 40.4023589], [-104.5107078, 40.4021263], [-104.5106995, 40.4018928], [-104.5107112, 40.4016594], [-104.5107428, 40.4014271], [-104.5107942, 40.4011968]]]}}, {"type": "Feature", "id": 3, "properties": {"FARM": "Kersey", "FIELD": "KE-04", "ZONE_ID": "KE-04-C1", "CLASS": "C", "ACRES": 5.2, "SOIL": "Vona loamy sand", "AWC_IN_4FT": 4.6, "OM_PCT": 0.8, "PH": 7.4, "LIME": "None", "ECE": 0.4, "SLOPE_PCT": 3.1, "YLD_INDEX": 76, "LAYER_USE": "2027 corn"}, "geometry": {"type": "Polygon", "coordinates": [[[-104.5129017, 40.3990706], [-104.5129558, 40.399149], [-104.5130093, 40.3992215], [-104.5130675, 40.3992888], [-104.5131342, 40.3993535], [-104.5132104, 40.3994186], [-104.513294, 40.3994872], [-104.5133799, 40.3995613], [-104.513461, 40.3996415], [-104.5135296, 40.3997268], [-104.5135786, 40.3998146], [-104.5136032, 40.3999016], [-104.5136011, 40.3999842], [-104.5135734, 40.4000593], [-104.513524, 40.4001254], [-104.5134584, 40.4001822], [-104.5133827, 40.4002309], [-104.5133025, 40.4002738], [-104.5132217, 40.4003134], [-104.513142, 40.400352], [-104.5130633, 40.400391], [-104.5129836, 40.4004305], [-104.5129001, 40.4004693], [-104.5128101, 40.4005052], [-104.5127115, 40.4005354], [-104.5126037, 40.4005573], [-104.5124871, 40.4005686], [-104.5123635, 40.400568], [-104.5122353, 40.4005553], [-104.512105, 40.4005309], [-104.5119751, 40.4004959], [-104.5118476, 40.4004516], [-104.5117243, 40.4003992], [-104.5116066, 40.4003397], [-104.511496, 40.4002739], [-104.5113941, 40.4002025], [-104.5113179, 40.4001389], [-104.5113379, 40.4001106], [-104.5115007, 40.399913], [-104.5116801, 40.3997238], [-104.5118752, 40.3995441], [-104.5120853, 40.3993745], [-104.5123095, 40.3992157], [-104.5125467, 40.3990685], [-104.512796, 40.3989336], [-104.5128409, 40.3989869], [-104.5129017, 40.3990706]]]}}, {"type": "Feature", "id": 4, "properties": {"FARM": "Kersey", "FIELD": "KE-07", "ZONE_ID": "KE-07-A1", "CLASS": "A", "ACRES": 55.9, "SOIL": "Dacono clay loam", "AWC_IN_4FT": 8.6, "OM_PCT": 2.0, "PH": 7.7, "LIME": "Low", "ECE": 0.9, "SLOPE_PCT": 0.6, "YLD_INDEX": 111, "LAYER_USE": "2025 trial site"}, "geometry": {"type": "Polygon", "coordinates": [[[-104.5246127, 40.4090476], [-104.52464, 40.4086669], [-104.5246844, 40.4082858], [-104.5247487, 40.4079052], [-104.5248382, 40.4075288], [-104.524959, 40.4071639], [-104.5251163, 40.4068206], [-104.5253123, 40.406511], [-104.5255453, 40.4062465], [-104.5258096, 40.4060358], [-104.5260963, 40.4058829], [-104.5263678, 40.405795], [-104.5266023, 40.4058636], [-104.5268799, 40.4059611], [-104.5271486, 40.4060723], [-104.5274073, 40.4061967], [-104.5276547, 40.4063338], [-104.5278899, 40.406483], [-104.5281118, 40.4066436], [-104.5283195, 40.4068149], [-104.5285121, 40.4069963], [-104.5286887, 40.4071869], [-104.5288487, 40.4073859], [-104.5289913, 40.4075925], [-104.529116, 40.4078058], [-104.5292221, 40.4080248], [-104.5293092, 40.4082487], [-104.529377, 40.4084765], [-104.5294252, 40.4087072], [-104.5294535, 40.4089398], [-104.5294619, 40.4091733], [-104.5294503, 40.4094067], [-104.5294187, 40.409639], [-104.5293673, 40.4098693], [-104.5292964, 40.4100965], [-104.5292061, 40.4103197], [-104.5290969, 40.4105379], [-104.5289693, 40.4107501], [-104.5288238, 40.4109556], [-104.5286611, 40.4111533], [-104.5284817, 40.4113424], [-104.5282866, 40.4115222], [-104.5280765, 40.4116918], [-104.5278524, 40.4118506], [-104.5276151, 40.4119978], [-104.5273657, 40.4121329], [-104.5271054, 40.4122552], [-104.5268351, 40.4123642], [-104.526556, 40.4124594], [-104.5265503, 40.4124611], [-104.5263934, 40.4123633], [-104.5261598, 40.4122338], [-104.5259143, 40.4120963], [-104.5256645, 40.4119351], [-104.5254211, 40.4117381], [-104.5251967, 40.4114988], [-104.5250023, 40.4112168], [-104.524846, 40.4108975], [-104.5247308, 40.4105497], [-104.5246556, 40.4101835], [-104.5246153, 40.4098076], [-104.5246031, 40.409428], [-104.5246127, 40.4090476]]]}}, {"type": "Feature", "id": 5, "properties": {"FARM": "Kersey", "FIELD": "KE-07", "ZONE_ID": "KE-07-B1", "CLASS": "B", "ACRES": 29.3, "SOIL": "Olney fine sandy loam", "AWC_IN_4FT": 6.9, "OM_PCT": 1.5, "PH": 7.7, "LIME": "Low", "ECE": 0.6, "SLOPE_PCT": 1.2, "YLD_INDEX": 99, "LAYER_USE": "2025 trial site"}, "geometry": {"type": "Polygon", "coordinates": [[[-104.5230283, 40.4058489], [-104.5233149, 40.4057678], [-104.5236078, 40.4057012], [-104.5239057, 40.4056493], [-104.5242075, 40.4056125], [-104.5245117, 40.4055909], [-104.5248172, 40.4055845], [-104.5251225, 40.4055934], [-104.5254265, 40.4056175], [-104.5257277, 40.4056568], [-104.5260249, 40.4057111], [-104.5263169, 40.4057801], [-104.526602

… (the rest is in the original file)
```
