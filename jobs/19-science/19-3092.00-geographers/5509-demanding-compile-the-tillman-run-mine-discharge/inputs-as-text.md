# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CAM31\_control\_datasheet.txt

[Open the file](inputs/CAM31_control_datasheet.txt) · text, 1 KB

```
CAMBRIA COUNTY GIS - HORIZONTAL CONTROL DATA SHEET            RETRIEVED 10/28/2025
 ***********************************************************************
 DESIGNATION -  CAM 31
 STATE/COUNTY-  PA/CAMBRIA
 USGS QUAD   -  JOHNSTOWN (1993)
 ***********************************************************************
 * NAD 83(2011) POSITION-   40 16 21.07800 (N)   78 54 11.75212 (W)   ADJUSTED
 * NAVD 88 ORTHO HEIGHT -    364.61  (meters)   1196.2  (feet)  GPS OBS
 ***********************************************************************
 HORIZONTAL ORDER  -  LOCAL ACCURACY 1.8 CM
 STABILITY         -  B = PROBABLY HOLD POSITION WELL
 SATELLITE         -  SUITABLE FOR SATELLITE OBSERVATIONS - YES

;                    North         East      Units
;SPC PA S     -  104,922.871  501,917.205   MT
;SPC PA S     -   344,234.45  1,646,706.70  sFT
;UTM  17      -4,460,114.246  678,269.804   MT

 DESCRIBED BY CAMBRIA COUNTY GIS 2013
 BRASS DISK SET IN THE TOP OF THE NORTHEAST WINGWALL OF THE TOWNSHIP BRIDGE
 OVER TILLMAN RUN, 2.1 FT SOUTH OF THE GUIDE RAIL AND FLUSH WITH THE CONCRETE.
 RECOVERED 2019 GOOD   CUCD
 RECOVERED 2025 GOOD   CGOR
```

## CGOR\_discharge\_inventory\_standard\_v1.3.docx

[Open the file](inputs/CGOR_discharge_inventory_standard_v1.3.docx) · Word document, 37 KB

#### Discharge inventory standard

Conemaugh Gap Oxide Recovery, Inc. Version 1.3, 9 June 2025 D. Hill, I. Daniels

##### What the inventory is

One table per watershed, one row for each place where mine water comes out of the ground, or has come out at some time on record. It covers the whole watershed inside the drainage divide and nothing outside it. A site that has been sealed or has dried up keeps its row.

The inventory is used to choose pilot sites and size equipment, and we give copies to funders and landowners, so every position and every number has to be traceable to its source.

##### Columns

| Column                       | Content                                                                                                                                                                   |
|------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Site_ID                      | TLR-01 upward. Number from the mouth up the main stem, then North Branch, then Shale Hollow.                                                                              |
| Name                         | Common name, or a short description if it has none.                                                                                                                       |
| Source_IDs                   | Every identifier the site has in every source consulted.                                                                                                                  |
| Mine, Seam                   | As best known.                                                                                                                                                            |
| Lat_NAD83, Lon_NAD83         | Decimal degrees, NAD 83, five places. Best position available from any source.                                                                                            |
| Pos_source, Pos_accuracy_m   | Where the position came from and a realistic horizontal accuracy in meters.                                                                                               |
| Elev_ft                      | If known.                                                                                                                                                                 |
| Recv_stream, Stream_mile     | Receiving stream, and miles above the mouth of that stream, along the hydro line in the GIS file, to two places.                                                          |
| Status                       | Active: seen flowing in 2019 or later. Inactive, sealed. Inactive, dry: visited and found dry. Unverified: on record, but not confirmed either way by a visit since 2019. |
| Sample_date                  | Date of the flow and chemistry given in the row.                                                                                                                          |
| Flow_gpm, Flow_method        | US gallons per minute and how measured.                                                                                                                                   |
| pH_field                     |                                                                                                                                                                           |
| Fe_total, Mn_total, Al_total | mg/L.                                                                                                                                                                     |
| Net_acidity                  | mg/L as CaCO3. Negative for net alkaline water.                                                                                                                           |
| Fe_load_lb_day               | Total iron. Active sites only.                                                                                                                                            |
| Remarks                      | Anything the next person needs.                                                                                                                                           |

##### Rules for values

- Flow and chemistry in a row come from the same visit. Use the most recent visit that has both.

- If the only figures are historical, give them with their date. Do not estimate.

- Values describe the mine water as it leaves the ground.

- Inactive sites carry their last recorded flow and chemistry, with the date.

##### Second table

Keep a list of every source record that did not go into the inventory, with the reason. Anyone holding one of our sources should be able to find where each of its entries went.

## CUCD\_2019\_assessment.xlsx

[Open the file](inputs/CUCD_2019_assessment.xlsx) · Excel workbook, 14 KB

**Sheet: Stations**

| Cambria Uplands Conservation District - Tillman Run Assessment 2019 |   |   |   |   |
|---|---|---|---|---|
| Station locations, mapping-grade GPS, post-processed. PA State Plane South, NAD83, US survey feet |   |   |   |   |
| Station | Description | Easting (ft) | Northing (ft) | GPS date |
| TR-01 | Big orange discharge at old No. 1 tipple | 1,647,644.40 | 344580 | 2019-03-19 |
| TR-02 | Seep by brick fan house | 1,648,030.40 | 344760 | 2019-03-19 |
| TR-03 | Toe seep, township road fill, left descending bank | 1,649,093.30 | 344416 | 2019-03-19 |
| TR-04A | Twin relief pipes, upstream/north pipe | 1,650,765.40 | 344926 | 2019-03-19 |
| TR-04B | Twin relief pipes, south pipe nearest the run | 1,650,767.10 | 344876 | 2019-03-19 |
| TR-05 | No. 2 heading, at weir | 1652892 | 345399 | 2019-03-19 |
| TR-06 | Orange breakout from under rocks, N bank | 1,654,696.70 | 345743 | 2019-03-19 |
| TR-07 | Kissell, ditch at township road culvert | 1,655,947.20 | 345766 | 2019-03-19 |
| TR-08 | Crissey pond, outlet pipe | 1,657,894.60 | 346371 | 2019-03-19 |
| TR-09 | Crissey, 12 in. pipe into first cell | 1,658,150.50 | 346545 | 2019-03-19 |
| TR-10 | Walsh pump shaft, overflow pipe | 1,651,547.10 | 345157 | 2019-03-19 |
| TR-11 | Ott bank drain | 1,653,946.30 | 346412 | 2019-03-19 |
| TR-12 | Yoder drift | 1,654,924.30 | 347388 | 2019-03-19 |
| TR-13 | Haupt gob, seep at toe | 1,657,018.50 | 349337 | 2019-03-19 |
| TR-14 | Shale Hollow, lower drift | 1,657,512.50 | 345346 | 2019-03-19 |
| TR-15 | Shale Hollow, middle drift | 1,657,567.20 | 344089 | 2019-03-19 |
| TR-16 | Maple Ridge caved drift | 1,662,591.10 | 346660 | 2019-03-19 |
| TR-17 | Maple Ridge, north seep | 1,663,725.50 | 346832 | 2019-03-19 |
| TR-18 | Orange seep in alder swamp above Ott farm lane | 1,653,685.30 | 347091 | 2019-06-12 |
| TR-19 | Bantel, broken clay tile | 1,661,155.10 | 346486 | 2019-03-19 |
| TR-20 | Blough strip, toe drain | 1,661,295.20 | 346834 | 2019-03-19 |
| TR-S1 | Tillman Run 250 ft above mouth | 1,646,470.60 | 343972 | 2019-03-19 |
| TR-S2 | North Branch above confluence | 1,653,703.90 | 345516 | 2019-03-19 |
| TR-S3 | Shale Hollow at mouth | 1,657,186.20 | 345804 | 2019-03-19 |
| TR-S4 | Tillman Run at Bantel lane | 1,661,189.20 | 346392 | 2019-03-19 |

**Sheet: Results**

| Station | Date | Flow | Flow units | Field pH | Sp. cond. (uS/cm) | Iron, total (mg/L) | Manganese, total (mg/L) | Aluminum, total (mg/L) | Mineral acidity, calc. (mg/L CaCO3) | Alkalinity (mg/L CaCO3) | Sulfate (mg/L) | Remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TR-01 | 2019-03-19 | 756 | gpm | 6.5 | 920 | 35.2 | 2.2 | 0.1 | 68 | 137 | 357 |   |
| TR-01 | 2019-06-12 | 536 | gpm | 6.4 | 1100 | 42.9 | 2.7 | 0.12 | 82 | 168 | 417 |   |
| TR-01 | 2019-09-18 | 292 | gpm | 6.4 | 1275 | 48.2 | 3.1 | 0.15 | 93 | 192 | 478 |   |
| TR-01 | 2019-12-11 | 496 | gpm | 6.6 | 1120 | 43.5 | 2.7 | 0.13 | 84 | 172 | 428 |   |
| TR-02 | 2019-03-19 | 28.7 | gpm | 6.2 | 720 | 14.6 | 1.7 | 0.16 | 30 | 64 | 284 |   |
| TR-02 | 2019-06-12 | 20.1 | gpm | 6.3 | 860 | 17.3 | 2.1 | 0.19 | 36 | 76 | 327 |   |
| TR-02 | 2019-09-18 | 11.7 | gpm | 6.2 | 1005 | 20.6 | 2.4 | 0.23 | 42 | 93 | 395 |   |
| TR-02 | 2019-12-11 | 18.9 | gpm | 6.2 | 880 | 17.4 | 2.2 | 0.19 | 36 | 79 | 338 |   |
| TR-03 | 2019-03-19 | 20 | gpm | 5.9 | 565 | 7.72 | 1.5 | 0.28 | 18 | 35 | 224 |   |
| TR-03 | 2019-06-12 | 13.5 | gpm | 5.8 | 675 | 9.26 | 1.8 | 0.32 | 22 | 41 | 276 |   |
| TR-03 | 2019-09-18 |   |   |   |   |   |   |   |   |   |   | Dry, no sample |
| TR-03 | 2019-12-11 | 13.5 | gpm | 5.9 | 690 | 9.61 | 1.8 | 0.34 | 22 | 42 | 287 |   |
| TR-04A | 2019-03-19 | 359 | gpm | 6.3 | 1015 | 51 | 2.4 | 0.13 | 96 | 144 | 420 |   |
| TR-04A | 2019-06-12 | 249 | gpm | 6.2 | 1215 | 61.8 | 2.9 | 0.15 | 117 | 171 | 521 |   |
| TR-04A | 2019-09-18 | 149 | gpm | 6.4 | 1415 | 70 | 3.3 | 0.17 | 132 | 194 | 608 |   |
| TR-04A | 2019-12-11 | 242 | gpm | 6.2 | 1240 | 64.1 | 3 | 0.15 | 121 | 169 | 537 |   |
| TR-04B | 2019-03-19 | 57 | gpm | 3.3 | 1680 | 92.9 | 7.2 | 19.06 | 311 | 0 | 906 |   |
| TR-04B | 2019-06-12 | 40.1 | gpm | 3.1 | 2010 | 108.6 | 8.2 | 22.59 | 375 | 0 | 1123 |   |
| TR-04B | 2019-09-18 | 21 | gpm | 3.1 | 2335 | 129.8 | 9.6 | 25.39 | 431 | 0 | 1302 |   |
| TR-04B | 2019-12-11 | 36.9 | gpm | 3.1 | 2050 | 113.5 | 8.9 | 22.71 | 385 | 0 | 1084 |   |
| TR-05 | 2019-03-19 | 1.42 | cfs | 6.5 | 870 | 30.2 | 1.7 | 0.08 | 58 | 121 | 310 |   |
| TR-05 | 2019-06-12 | 0.99 | cfs | 6.4 | 1040 | 34.9 | 2 | 0.09 | 67 | 140 | 366 |   |
| TR-05 | 2019-09-18 | 0.59 | cfs | 6.3 | 1210 | 41 | 2.4 | 0.11 | 78 | 165 | 430 |   |
| TR-05 | 2019-12-11 | 0.94 | cfs | 6.4 | 1060 | 36.2 | 2.1 | 0.1 | 69 | 148 | 381 |   |
| TR-06 | 2019-03-19 | 65 | gpm | 5.7 | 830 | 24.1 | 2.9 | 0.78 | 53 | 24 | 414 |   |
| TR-06 | 2019-06-12 | 44.9 | gpm | 5.6 | 990 | 28.1 | 3.5 | 0.93 | 62 | 29 | 482 |   |
| TR-06 | 2019-09-18 | 24.3 | gpm | 5.6 | 1150 | 33.4 | 4.1 | 1.05 | 73 | 32 | 566 |   |
| TR-06 | 2019-12-11 | 44.5 | gpm | 5.6 | 1010 | 28.5 | 3.5 | 0.97 | 63 | 28 | 487 |   |
| TR-07 | 2019-03-19 | 250 | gpm | 6 | 1045 | 50.3 | 2.6 | 0.32 | 96 | 73 | 462 | Water coming down ditch from both sides of ramp |
| TR-07 | 2019-06-12 | 186 | gpm | 5.9 | 1185 | 61.2 | 3.1 | 0.4 | 118 | 91 | 534 |   |
| TR-07 | 2019-09-18 | 101 | gpm | 6 | 1375 | 70.9 | 3.7 | 0.45 | 136 | 101 | 634 |   |
| TR-07 | 2019-12-11 | 172 | gpm | 6.1 | 1255 | 64.4 | 3.1 | 0.41 | 123 | 89 | 572 |   |
| TR-08 | 2019-03-19 | 217 | gpm | 7.2 | 1090 | 1.89 | 1.4 | 0.09 | 6 | 100 | 577 |   |
| TR-08 | 2019-06-12 | 153 | gpm | 7.1 | 1305 | 2.24 | 1.7 | 0.1 | 8 | 119 | 672 |   |
| TR-08 | 2019-09-18 | 85 | gpm | 7.3 | 1515 | 2.56 | 1.9 | 0.12 | 9 | 140 | 776 |   |
| TR-08 | 2019-12-11 | 154 | gpm | 7.3 | 1330 | 2.26 | 1.7 | 0.11 | 8 | 124 | 696 |   |
| TR-09 | 2019-03-19 | 212 | gpm | 5.5 | 1155 | 65.4 | 4.4 | 1.7 | 135 | 18 | 578 |   |
| TR-09 | 2019-06-12 | 153 | gpm | 5.6 | 1380 | 77.6 | 5.3 | 1.95 | 159 | 22 | 698 |   |
| TR-09 | 2019-09-18 | 85 | gpm | 5.6 | 1605 | 94.2 | 6.2 | 2.28 | 193 | 26 | 779 |   |
| TR-09 | 2019-12-11 | 138 | gpm | 5.7 | 1410 | 81.5 | 5.3 | 2.03 | 167 | 22 | 711 |   |
| TR-10 | 2019-03-19 | 283 | gpm | 6.1 | 1060 | 57.4 | 3.4 | 0.25 | 110 | 73 | 471 |   |
| TR-10 | 2019-06-12 | 209 | gpm | 6 | 1265 | 71.9 | 4.2 | 0.29 | 138 | 86 | 548 |   |
| TR-10 | 2019-09-18 | 114 | gpm | 6.2 | 1470 | 83.8 | 4.8 | 0.34 | 161 | 103 | 646 |   |
| TR-10 | 2019-12-11 | 209 | gpm | 6 | 1290 | 71.5 | 4.2 | 0.31 | 138 | 90 | 580 |   |
| TR-11 | 2019-03-19 | 49.9 | gpm | 6 | 625 | 13.3 | 1.7 | 0.35 | 29 | 53 | 266 |   |
| TR-11 | 2019-06-12 | 35.6 | gpm | 6.1 | 745 | 15.6 | 2.1 | 0.42 | 34 | 60 | 331 |   |
| TR-11 | 2019-09-18 | 19.4 | gpm | 5.9 | 865 | 18.7 | 2.4 | 0.5 | 41 | 72 | 378 |   |
| TR-11 | 2019-12-11 | 35.5 | gpm | 6.1 | 760 | 15.6 | 2.1 | 0.41 | 34 | 64 | 322 |   |
| TR-12 | 2019-03-19 | 94 | gpm | 6.1 | 740 | 34.1 | 1.9 | 0.16 | 65 | 106 | 301 |   |
| TR-12 | 2019-06-12 | 70 | gpm | 6.3 | 850 | 40.8 | 2.4 | 0.2 | 79 | 128 | 357 |   |
| TR-12 | 2019-09-18 | 35.4 | gpm | 6.3 | 955 | 47.6 | 2.7 | 0.23 | 91 | 148 | 414 | Bucket |
| TR-12 | 2019-12-11 |   |   | 6.2 | 875 | 43.4 | 2.4 | 0.2 | 83 | 131 | 370 | Pipe iced in, could not get a flow |
| TR-13 | 2019-03-19 | 0.14 | cfs | 5.9 | 535 | 9.58 | 1.4 | 0.25 | 21 | 47 | 193 |   |
| TR-13 | 2019-06-12 | 0.1 | cfs | 5.9 | 620 | 11.7 | 1.8 | 0.3 | 26 | 56 | 236 |   |
| TR-13 | 2019-09-18 | 0.06 | cfs | 5.9 | 705 | 13.1 | 2.1 | 0.35 | 29 | 66 | 281 |   |
| TR-13 | 2019-12-11 | 0.1 | cfs | 6 | 620 | 11.5 | 1.8 | 0.29 | 26 | 56 | 237 |   |
| TR-14 | 2019-03-19 | 46 | gpm | 4.6 | 650 | 10.1 | 3.3 | 2.97 | 42 | 2 | 303 |   |
| TR-14 | 2019-06-12 | 33.5 | gpm | 4.6 | 775 | 12 | 4 | 3.54 | 50 | 2 | 376 |   |
| TR-14 | 2019-09-18 | 18.2 | gpm | 4.6 | 900 | 14.4 | 4.7 | 4.09 | 58 | 2 | 430 |   |

… (39 more rows in the original file)

**Sheet: Notes**

- Sampling rounds: 3/19, 6/12, 9/18 and 12/11/2019. Two volunteers plus district staff.
- Flows by bucket, weir or meter depending on station. Weir and meter flows left in cfs.
- pH and conductivity read in the field. Metals are totals, acidified in field.
- Mineral acidity calculated from field pH and total Fe, Mn and Al. Alkalinity by titration to pH 4.5 at the lab.
- TR-07 was as close as we could get to Kissell without crossing the fence; landowner not home.
- S stations are stream stations for the mass balance, flows by wading meter.

## SL-188\_Tillman\_Run\_1972\_excerpt.pdf

[Open the file](inputs/SL-188_Tillman_Run_1972_excerpt.pdf) · PDF, 9 KB

```
--- page 1 of 5 ---
PROJECT SL-188
TILLMAN RUN
1
COMMONWEALTH OF PENNSYLVANIA
OPERATION SCARLIFT
TILLMAN RUN WATERSHED
MINE DRAINAGE POLLUTION ABATEMENT PROJECT
PROJECT NO. SL-188
EXCERPT: CHAPTER IV AND TABLES 6 AND 7
Field work        May - November 1971
Report submitted  February 1972
Prepared by       Hartzell & Moyer, Consulting Engineers
                  Johnstown, Pennsylvania
(Photocopy, CGOR file 71-3. Plates not copied.)

--- page 2 of 5 ---
PROJECT SL-188
TILLMAN RUN
41
IV.  SOURCES OF MINE DRAINAGE
Twenty-three sources were located on foot between May and November 1971 in the
Tillman Run watershed and along its divides. Each source was given a number
beginning at the mouth of Tillman Run and proceeding upstream, then up North
Branch, then up Shale Hollow. Sources close to the watershed line were logged
where found.
Each source was plotted in the field on the 7.5-minute topographic sheet and
its position scaled in the office to the nearest 0.05 inch. Table 6 gives the
position in inches north and inches west of the lower right-hand corner of the
sheet. Elevations were taken by altimeter and are considered good to 10 feet.
Samples were collected in August 1971 at low to moderate flow. Net acidity in
Table 7 is total acidity less alkalinity; a minus sign denotes alkaline water.
Iron is total iron.
A.  Tillman Run, main stem
Sources 1 and 2 drain the Tillman No. 1 mine, Lower Kittanning (B) seam.
Source 1 is the largest in the watershed. It is the gravity outlet for all
workings down dip of the tipple. Source 2 issues at the foundation of the
brick fan house.
Sources 3 and 4 are steel relief pipes drilled in 1969 to relieve head on the
No. 1 workings. They stand about 50 feet apart on the north bank. The waters
are entirely different. The north pipe intercepts the flooded main workings
and is nearly neutral. The south pipe, nearest the run, taps a partly flooded
section and is strongly acid.
Source 5 is the main heading of Tillman No. 2, Upper Kittanning (C') seam.
Source 6 is a brick-lined air course 400 feet to the east with a small acid
flow. Source 7 is the Left Main drift of No. 2, a timbered portal well up the
hillside on the old tram grade, elevation 1380. The acid water runs down the
bank to Tillman Run in a wooden trough.

--- page 3 of 5 ---
PROJECT SL-188
TILLMAN RUN
42
The Walsh shaft was being pumped to the No. 1 tipple at the time of this
survey and was not a source. When pumping is ended the pool may be expected to
overflow at the shaft.
Source 8 drains the Kissell mine, Lower Freeport (D) seam, on the uphill side
of the loading ramp. Source 9 is the Crissey mine, same seam. Source 10 is the
lower heading of the Blough mine, a terra cotta pipe under the north bank.
Water at the pipe is clear and alkaline.
Source 11 is the Bantel mine, a clay tile drain from a caved drift in the
Lower Freeport (D) seam, about 15 feet above stream level on the north bank.
The hillside above source 11 is undisturbed woodland. No other water was found
on this slope.
Source 12 is the main drift of Maple Ridge, Upper Freeport (E) seam, south
side. Source 13 drains stripping spoil at the head of the watershed.
B.  North Branch
Sources 14 and 15 are the Ott and Yoder country bank mines, Lower Freeport
(D). Source 16 is the Haupt drift, Upper Freeport (E), on the left bank close
to the water, caved but with a steady and substantial flow from a stone-lined
channel. Source 17 is an unnamed drift with two roof posts still standing,
flow small.
C.  Shale Hollow
Source 18 is a collapsed drift in the lower hollow. Source 19 is the middle
drift, Upper Freeport (E). Source 20 comes from under the stone culvert of the
old farm road above source 19.
D.  Others
Source 21 is a drift in the Ferncliff drainage. Source 22 was found while
walking the north divide. Source 23 is the outfall of the Village of Tillman
sewer and was sampled because of complaints of odor.

--- page 4 of 5 ---
PROJECT SL-188
TILLMAN RUN
58
TABLE 6.  LOCATION OF SOURCES
Sheets: JOHNSTOWN, PA. (1964) and GEISTOWN, PA. (1964), 7.5 minute, 1:24,000
Source  Name                           Sheet      In. N.  In. W.  Elev.
                                                                   ft.
------------------------------------------------------------------------
   1    Tillman No. 1, main drain      Johnstown   4.25    3.50   1230
   2    Tillman No. 1, fan house       Johnstown   4.40    3.35   1240
   3    Relief boreholes, north pipe   Johnstown   4.50    1.95   1275
   4    Relief boreholes, south pipe   Johnstown   4.45    1.95   1270
   5    Tillman No. 2, main heading    Johnstown   4.75    0.90   1320
   6    Tillman No. 2, air course      Johnstown   4.80    0.70   1330
   7    Tillman No. 2, Left Main       Geistown    4.95   17.35   1380
   8    Kissell                        Geistown    5.00   16.60   1395
   9    Crissey                        Geistown    5.30   15.75   1420
  10    Blough, lower heading          Geistown    5.15   15.00   1430
  11    Bantel                         Geistown    5.45   14.15   1450
  12    Maple Ridge, main drift        Geistown    5.40   13.50   1490
  13    Maple Ridge, stripping         Geistown    5.45   12.35   1530
  14    Ott                            Johnstown   5.25    0.35   1360
  15    Yoder                          Geistown    5.70   17.35   1410
  16    Haupt, drift                   Geistown    6.25   16.70   1460
  17    Upper branch drift             Geistown    7.15   15.80   1545
  18    Shale Hollow, lower            Geistown    4.70   16.00   1415
  19    Shale Hollow, middle           Geistown    4.10   16.00   1465
  20    Shale Hollow, road culvert     Geistown    3.70   15.90   1485
  21    Ferncliff                      Johnstown   2.90    2.05   1440
  22    Luther Road                    Geistown    7.30   12.65   1610
  23    Outfall, Village of Tillman    Johnstown   4.05    2.40   1290
------------------------------------------------------------------------
Photographs of 4-19-67 were consulted in plotting sources 1 to 13.

--- page 5 of 5 ---
PROJECT SL-188
TILLMAN RUN
59
TABLE 7.  QUALITY AND FLOW, AUGUST 1971
Source  Date    Flow     pH    Iron    Net acid.  Sulfate   Iron load
                gpm            mg/l    mg/l       mg/l      lb/day
------------------------------------------------------------------------
   1    8-10    610     6.2      64       -31       690      468.5
   2    8-11     38     5.8      29       -12       540       13.2
   3    8-12    330     5.9      96       -14       840      380.2
   4    8-13     70     2.9     176       610      1620      147.8
   5    8-13    560     5.9      71        -5       640      477.1
   6    8-14     12     3.4      22       118       470        3.2
   7    8-15     95     3.1      66       245       880       75.2
   8    8-16    150     5.6     120       108       910      216.0
   9    8-16    185     4.9     118       230       980      262.0
  10    8-17     90     6.0      63       -38       610       68.0
  11    8-18     60     3.1      58       262      1020       41.8
  12    8-19     85     3.2      31       164       640       31.6
  13    8-19     25     3.3      12       140       720        3.6
  14    8-20     50     5.8      24        -8       450       14.4
  15    8-21     80     5.9      73       -19       560       70.1
  16    8-22    130     3.5      44       176       690       68.6
  17    8-22     15     3.3      18       122       510        3.2
  18    8-23     45     3.7      26       134       600       14.0
  19    8-24     60     3.3      41       212       790       29.5
  20    8-25     20     3.4      27       151       620        6.5
  21    8-25     55     3.4      35       188       700       23.1
  22    8-26     30     3.6      14        96       480        5.0
  23    8-27     40     6.8     0.6      -140        62        0.3
------------------------------------------------------------------------
Net acidity as CaCO3.  Flows by weir or bucket.
```

## SVA\_lab\_EDD\_L25-6410\_6447\_6531.xlsx

[Open the file](inputs/SVA_lab_EDD_L25-6410_6447_6531.xlsx) · Excel workbook, 18 KB

**Sheet: EDD**

| LAB\_SAMPLE\_ID | CLIENT\_SAMPLE\_ID | COLLECTED | RECEIVED | ANALYZED | ANALYTE | FRACTION | METHOD | RESULT | UNITS | RL | QUAL |
|---|---|---|---|---|---|---|---|---|---|---|---|
| L25-6410-01 | TR25-01 | 11/04/2025 08:50 | 11/05/2025 08:15 | 11/05/2025 | pH, laboratory | N/A | SM 4500-H+ B | 6.5 | SU |   | H |
| L25-6410-01 | TR25-01 | 11/04/2025 08:50 | 11/05/2025 08:15 | 11/09/2025 | Specific conductance | N/A | SM 2510 B | 1120 | umhos/cm | 5 |   |
| L25-6410-01 | TR25-01 | 11/04/2025 08:50 | 11/05/2025 08:15 | 11/09/2025 | Acidity, hot (as CaCO3) | Total | SM 2310 B | -89 | mg/L | 5 |   |
| L25-6410-01 | TR25-01 | 11/04/2025 08:50 | 11/05/2025 08:15 | 11/05/2025 | Alkalinity, total to pH 4.5 (as CaCO3) | Total | SM 2320 B | 168 | mg/L | 5 |   |
| L25-6410-01 | TR25-01 | 11/04/2025 08:50 | 11/05/2025 08:15 | 11/09/2025 | Sulfate | Dissolved | EPA 300.0 | 410 | mg/L | 2 |   |
| L25-6410-01 | TR25-01 | 11/04/2025 08:50 | 11/05/2025 08:15 | 11/09/2025 | Total suspended solids | Total | SM 2540 D | 29 | mg/L | 5 |   |
| L25-6410-01 | TR25-01 | 11/04/2025 08:50 | 11/05/2025 08:15 | 11/11/2025 | Iron | Total | EPA 200.7 | 41000 | ug/L | 50 |   |
| L25-6410-01 | TR25-01 | 11/04/2025 08:50 | 11/05/2025 08:15 | 11/11/2025 | Iron | Dissolved | EPA 200.7 | 33930 | ug/L | 50 |   |
| L25-6410-01 | TR25-01 | 11/04/2025 08:50 | 11/05/2025 08:15 | 11/11/2025 | Manganese | Total | EPA 200.7 | 2600 | ug/L | 10 |   |
| L25-6410-01 | TR25-01 | 11/04/2025 08:50 | 11/05/2025 08:15 | 11/11/2025 | Aluminum | Total | EPA 200.7 | 120 | ug/L | 100 |   |
| L25-6410-02 | TR25-02 | 11/04/2025 09:20 | 11/05/2025 08:15 | 11/05/2025 | pH, laboratory | N/A | SM 4500-H+ B | 6.1 | SU |   | H |
| L25-6410-02 | TR25-02 | 11/04/2025 09:20 | 11/05/2025 08:15 | 11/09/2025 | Specific conductance | N/A | SM 2510 B | 880 | umhos/cm | 5 |   |
| L25-6410-02 | TR25-02 | 11/04/2025 09:20 | 11/05/2025 08:15 | 11/09/2025 | Acidity, hot (as CaCO3) | Total | SM 2310 B | -46 | mg/L | 5 |   |
| L25-6410-02 | TR25-02 | 11/04/2025 09:20 | 11/05/2025 08:15 | 11/05/2025 | Alkalinity, total to pH 4.5 (as CaCO3) | Total | SM 2320 B | 84 | mg/L | 5 |   |
| L25-6410-02 | TR25-02 | 11/04/2025 09:20 | 11/05/2025 08:15 | 11/09/2025 | Sulfate | Dissolved | EPA 300.0 | 355 | mg/L | 2 |   |
| L25-6410-02 | TR25-02 | 11/04/2025 09:20 | 11/05/2025 08:15 | 11/09/2025 | Total suspended solids | Total | SM 2540 D | 34 | mg/L | 5 |   |
| L25-6410-02 | TR25-02 | 11/04/2025 09:20 | 11/05/2025 08:15 | 11/11/2025 | Iron | Total | EPA 200.7 | 18500 | ug/L | 50 |   |
| L25-6410-02 | TR25-02 | 11/04/2025 09:20 | 11/05/2025 08:15 | 11/11/2025 | Iron | Dissolved | EPA 200.7 | 16080 | ug/L | 50 |   |
| L25-6410-02 | TR25-02 | 11/04/2025 09:20 | 11/05/2025 08:15 | 11/11/2025 | Manganese | Total | EPA 200.7 | 2200 | ug/L | 10 |   |
| L25-6410-02 | TR25-02 | 11/04/2025 09:20 | 11/05/2025 08:15 | 11/11/2025 | Aluminum | Total | EPA 200.7 | 200 | ug/L | 100 |   |
| L25-6410-03 | TR25-03 | 11/04/2025 10:05 | 11/05/2025 08:15 | 11/05/2025 | pH, laboratory | N/A | SM 4500-H+ B | 5.8 | SU |   | H |
| L25-6410-03 | TR25-03 | 11/04/2025 10:05 | 11/05/2025 08:15 | 11/09/2025 | Specific conductance | N/A | SM 2510 B | 690 | umhos/cm | 5 |   |
| L25-6410-03 | TR25-03 | 11/04/2025 10:05 | 11/05/2025 08:15 | 11/09/2025 | Acidity, hot (as CaCO3) | Total | SM 2310 B | -18 | mg/L | 5 |   |
| L25-6410-03 | TR25-03 | 11/04/2025 10:05 | 11/05/2025 08:15 | 11/05/2025 | Alkalinity, total to pH 4.5 (as CaCO3) | Total | SM 2320 B | 41 | mg/L | 5 |   |
| L25-6410-03 | TR25-03 | 11/04/2025 10:05 | 11/05/2025 08:15 | 11/09/2025 | Sulfate | Dissolved | EPA 300.0 | 290 | mg/L | 2 |   |
| L25-6410-03 | TR25-03 | 11/04/2025 10:05 | 11/05/2025 08:15 | 11/09/2025 | Total suspended solids | Total | SM 2540 D | 9 | mg/L | 5 |   |
| L25-6410-03 | TR25-03 | 11/04/2025 10:05 | 11/05/2025 08:15 | 11/11/2025 | Iron | Total | EPA 200.7 | 9800 | ug/L | 50 |   |
| L25-6410-03 | TR25-03 | 11/04/2025 10:05 | 11/05/2025 08:15 | 11/11/2025 | Iron | Dissolved | EPA 200.7 | 7860 | ug/L | 50 |   |
| L25-6410-03 | TR25-03 | 11/04/2025 10:05 | 11/05/2025 08:15 | 11/11/2025 | Manganese | Total | EPA 200.7 | 1900 | ug/L | 10 |   |
| L25-6410-03 | TR25-03 | 11/04/2025 10:05 | 11/05/2025 08:15 | 11/11/2025 | Aluminum | Total | EPA 200.7 | 350 | ug/L | 100 |   |
| L25-6410-04 | TR25-04 | 11/04/2025 10:40 | 11/05/2025 08:15 | 11/05/2025 | pH, laboratory | N/A | SM 4500-H+ B | 3.3 | SU |   | H |
| L25-6410-04 | TR25-04 | 11/04/2025 10:40 | 11/05/2025 08:15 | 11/09/2025 | Specific conductance | N/A | SM 2510 B | 2050 | umhos/cm | 5 |   |
| L25-6410-04 | TR25-04 | 11/04/2025 10:40 | 11/05/2025 08:15 | 11/09/2025 | Acidity, hot (as CaCO3) | Total | SM 2310 B | 393 | mg/L | 5 |   |
| L25-6410-04 | TR25-04 | 11/04/2025 10:40 | 11/05/2025 08:15 | 11/05/2025 | Alkalinity, total to pH 4.5 (as CaCO3) | Total | SM 2320 B | &lt;5 | mg/L | 5 | U |
| L25-6410-04 | TR25-04 | 11/04/2025 10:40 | 11/05/2025 08:15 | 11/09/2025 | Sulfate | Dissolved | EPA 300.0 | 1180 | mg/L | 2 |   |
| L25-6410-04 | TR25-04 | 11/04/2025 10:40 | 11/05/2025 08:15 | 11/09/2025 | Total suspended solids | Total | SM 2540 D | 27 | mg/L | 5 |   |
| L25-6410-04 | TR25-04 | 11/04/2025 10:40 | 11/05/2025 08:15 | 11/11/2025 | Iron | Total | EPA 200.7 | 118000 | ug/L | 50 |   |
| L25-6410-04 | TR25-04 | 11/04/2025 10:40 | 11/05/2025 08:15 | 11/11/2025 | Iron | Dissolved | EPA 200.7 | 95100 | ug/L | 50 |   |
| L25-6410-04 | TR25-04 | 11/04/2025 10:40 | 11/05/2025 08:15 | 11/11/2025 | Manganese | Total | EPA 200.7 | 9100 | ug/L | 10 |   |
| L25-6410-04 | TR25-04 | 11/04/2025 10:40 | 11/05/2025 08:15 | 11/11/2025 | Aluminum | Total | EPA 200.7 | 24000 | ug/L | 100 |   |
| L25-6410-05 | TR25-05 | 11/04/2025 10:52 | 11/05/2025 08:15 | 11/05/2025 | pH, laboratory | N/A | SM 4500-H+ B | 6.5 | SU |   | H |
| L25-6410-05 | TR25-05 | 11/04/2025 10:52 | 11/05/2025 08:15 | 11/09/2025 | Specific conductance | N/A | SM 2510 B | 1240 | umhos/cm | 5 |   |
| L25-6410-05 | TR25-05 | 11/04/2025 10:52 | 11/05/2025 08:15 | 11/09/2025 | Acidity, hot (as CaCO3) | Total | SM 2310 B | -59 | mg/L | 5 |   |
| L25-6410-05 | TR25-05 | 11/04/2025 10:52 | 11/05/2025 08:15 | 11/05/2025 | Alkalinity, total to pH 4.5 (as CaCO3) | Total | SM 2320 B | 176 | mg/L | 5 |   |
| L25-6410-05 | TR25-05 | 11/04/2025 10:52 | 11/05/2025 08:15 | 11/09/2025 | Sulfate | Dissolved | EPA 300.0 | 520 | mg/L | 2 |   |
| L25-6410-05 | TR25-05 | 11/04/2025 10:52 | 11/05/2025 08:15 | 11/09/2025 | Total suspended solids | Total | SM 2540 D | 21 | mg/L | 5 |   |
| L25-6410-05 | TR25-05 | 11/04/2025 10:52 | 11/05/2025 08:15 | 11/11/2025 | Iron | Total | EPA 200.7 | 62000 | ug/L | 50 |   |
| L25-6410-05 | TR25-05 | 11/04/2025 10:52 | 11/05/2025 08:15 | 11/11/2025 | Iron | Dissolved | EPA 200.7 | 57580 | ug/L | 50 |   |
| L25-6410-05 | TR25-05 | 11/04/2025 10:52 | 11/05/2025 08:15 | 11/11/2025 | Manganese | Total | EPA 200.7 | 3000 | ug/L | 10 |   |
| L25-6410-05 | TR25-05 | 11/04/2025 10:52 | 11/05/2025 08:15 | 11/11/2025 | Aluminum | Total | EPA 200.7 | 150 | ug/L | 100 |   |
| L25-6410-06 | TR25-06 | 11/04/2025 11:35 | 11/05/2025 08:15 | 11/05/2025 | pH, laboratory | N/A | SM 4500-H+ B | 6.1 | SU |   | H |
| L25-6410-06 | TR25-06 | 11/04/2025 11:35 | 11/05/2025 08:15 | 11/09/2025 | Specific conductance | N/A | SM 2510 B | 1290 | umhos/cm | 5 |   |
| L25-6410-06 | TR25-06 | 11/04/2025 11:35 | 11/05/2025 08:15 | 11/09/2025 | Acidity, hot (as CaCO3) | Total | SM 2310 B | 48 | mg/L | 5 |   |
| L25-6410-06 | TR25-06 | 11/04/2025 11:35 | 11/05/2025 08:15 | 11/05/2025 | Alkalinity, total to pH 4.5 (as CaCO3) | Total | SM 2320 B | 88 | mg/L | 5 |   |
| L25-6410-06 | TR25-06 | 11/04/2025 11:35 | 11/05/2025 08:15 | 11/09/2025 | Sulfate | Dissolved | EPA 300.0 | 560 | mg/L | 2 |   |
| L25-6410-06 | TR25-06 | 11/04/2025 11:35 | 11/05/2025 08:15 | 11/09/2025 | Total suspended solids | Total | SM 2540 D | 5 | mg/L | 5 |   |
| L25-6410-06 | TR25-06 | 11/04/2025 11:35 | 11/05/2025 08:15 | 11/11/2025 | Iron | Total | EPA 200.7 | 71000 | ug/L | 50 |   |
| L25-6410-06 | TR25-06 | 11/04/2025 11:35 | 11/05/2025 08:15 | 11/11/2025 | Iron | Dissolved | EPA 200.7 | 55560 | ug/L | 50 |   |
| L25-6410-06 | TR25-06 | 11/04/2025 11:35 | 11/05/2025 08:15 | 11/11/2025 | Manganese | Total | EPA 200.7 | 4200 | ug/L | 10 |   |

… (171 more rows in the original file)

**Sheet: Case narrative**

- Stonycreek Valley Analytical, Johnstown PA    Report group L25-6410 / 6447 / 6531
- Client: Conemaugh Gap Oxide Recovery, Inc.   Project: Tillman Run
- 23 samples received on ice, 2.1 to 3.8 C. Containers intact, preservation checked on receipt.
- H = pH analyzed past the 15 minute hold time.   U = not detected at the reporting limit.
- Total metals digested by EPA 200.2. Dissolved metals field filtered at 0.45 um by client.
- All batch QC within limits. No corrective action required.

## Walsh\_Coal\_folio12\_coordinate\_tabulation.pdf

[Open the file](inputs/Walsh_Coal_folio12_coordinate_tabulation.pdf) · PDF, 4 KB

```
--- page 1 of 2 ---
WALSH COAL COMPANY    TILLMAN NOS. 1 AND 2    MAP FOLIO 12
Folio 12, tabulation sheet 1 of 2
TABULATION OF CONTROL AND SURFACE OPENINGS
Drawn 3-14-51   A.R.D.     Revised 6-22-66   J.H.M.      Map scale 1 in. = 100 ft.
Mine co-ordinates: feet, origin 5000 N, 5000 E at No. 1 office. Mine north as turned in 1922.
State co-ordinates: Pennsylvania system, South zone, feet. By traverse June 1966.
Monument mine co-ordinates carried forward from the 1951 survey.
SURVEY MONUMENTS
              MINE CO-ORDINATES              STATE CO-ORDINATES
Mon.          North         East             North           East          Description
--------------------------------------------------------------------------------------------------------
M-1           6718.0        471.3          344312.4       1678663.9       Brass cap in bridge abutment
M-2           6558.4       3001.6          345494.0       1680906.9       Iron pin in conc., tipple road
M-3           4171.1       4765.0          344375.2       1683656.2       Iron pin in conc., S hillside
M-4           4851.7       6828.9          345873.4       1685204.7       Iron pin in conc., E shoulder new haul road
M-5           3903.7       9034.9          346370.2       1687439.2       Brass cap in ledge

--- page 2 of 2 ---
SURFACE OPENINGS AND BOREHOLES    CONDITION AS OF JUNE 1966
Folio 12, tabulation sheet 2 of 2
                              MINE CO-ORDINATES  Elev.
Opening                        North     East    ft.   Condition
------------------------------------------------------------------------------------------------------------
No. 1 main drift                6731      944   1229   Drains. Gravity outlet, No. 1
No. 1 fan drift                 6681     1365   1241   Drains, small
No. 1 man-way                   6573     1910   1262   Dry
No. 1 supply slope              6380     2589   1288   Dry. Planked over
Walsh shaft                     5190     4576   1296   Pumped to No. 1 tipple
No. 2 main heading              4695     5848   1318   Drains
No. 2 air course                4584     6211   1331   Drains, small
No. 2 Left Main drift           4301     7987   1378   Drains
BH-1                            5546     5007   1372   Test hole. Plugged with cement 1957
BH-2                            5357     5590   1391   Test hole. Plugged with cement 1957
BH-3                            4138     5767   1349   Test hole. Dry, 88 ft.
BH-4                            3531     6506   1371   Test hole. Plugged with cement 1957
BH-5                            5007     7011   1404   Test hole. Caved, dry
BH-6                            4386     5235   1322   Test hole, casing left open. Flows at collar, abt. 6 gpm, iron stain
Country bank, owner unknown     3247     8186   1401   Old drift on D seam outcrop, not ours. Water to run, abt. 10 gpm, red
Openings numbered BH drilled 1949 to 1957.  Elevations at collar or sill.
Seams: No. 1 works the Lower Kittanning or B.  No. 2 works the Upper Kittanning or C prime.
```

## field\_notes\_Nov2025\_AReid.docx

[Open the file](inputs/field_notes_Nov2025_AReid.docx) · Word document, 39 KB

#### Tillman Run field notes, November 2025

A. Reid. Typed up from field book 7, pp. 31 to 58. Positions are as read off the unit. pH and SC from the pocket meter, calibrated each morning (4/7/10, 1413).

##### Tuesday 4 November 2025. 41 F, overcast, dry since Saturday

With Igor until lunch. My Garmin. BM check at the bridge, CAM 31, two minute average: 17T 678270 E 4460117 N.

**08:50 Old No. 1 tipple, main drain**

17T 678554 E 4460229 N

Brick-lined drain, no head on it. Channel below the drain is clean and even so did a float: width 3.2 ft, average depth 0.38 ft from five points, orange over 10 ft of surface in 9.6, 9.2, 9.5, 9.3, 9.4 s. pH 6.5, SC 1115. Bottle TR25-01.

**09:20 Fan house seep**

17T 678666 E 4460288 N

Foundation is mostly gone. 5 gal pail in 14.2 s. pH 6.2, SC 880. TR25-02.

**10:05 Seep at toe of township road**

17T 678997 E 4460197 N

South side, low in the fill. Pail in 23 s with a sheet of flashing to catch it. pH 5.9, SC 695. TR25-03.

**10:40 Twin pipes, north pipe**

17T 679500 E 4460367 N

30 gal tub fills in 7.0 s, did it three times. Warm, no scum, orange only where it hits the air. pH 6.3, SC 1235. TR25-04.

**10:52 Twin pipes, south pipe**

17T 679503 E 4460355 N

Other pipe, 15 paces toward the run. Pail in 8.6 s. Clear and yellowish, white crust on the rocks. pH 3.2, SC 2060. TR25-05. My boots hate this one.

**11:35 Walsh shaft**

17T 679735 E 4460449 N

Concrete cap, water comes over the lip into a flume. Igor put the meter in the flume, 190 gpm. Gassy, smells of eggs, turns orange within a few yards. pH 6.1, SC 1290. TR25-06. Looked over the run for the old BH-6 casing the folio mentions but the south bank was too thick and we were short on time.

**12:30 No. 2 main heading**

17T 680140 E 4460539 N

The district's weir is still in and sound, 90 degree V-notch, sharp edge. Head 0.71 ft on the staff, which is about 4 ft back of the plate. pH 6.4, SC 1060. TR25-07. Igor left after this.

**13:30 No. 2 air course**

17T 680253 E 4460570 N

Found the brick ring, fallen in. Dry to the bottom, leaves in it, old orange staining on the brick and none below. No water anywhere on this bank.

**14:00 No. 2 Left Main, the sealed drift**

17T 680750 E 4460799 N

Concrete bulkhead with 1979 cast in it. Tight and dry, grass growing at the foot.

**14:20 Breakout below Left Main**

17T 680685 E 4460659 N

Comes out from under big rocks right by the run, well down the hill from the bulkhead. Orange fan about the size of a truck. Pail in 6.4 s off a piece of pipe. pH 5.7, SC 1010. TR25-08.

14:45 filled the DI blank at the truck, TR25-09. Dropped the cooler at Stonycreek Valley next morning.

##### Thursday 6 November 2025. 36 F, clear, frost till ten

On my own. Garmin would not take a charge so I have the old yellow eTrex out of the truck box. BM check at the bridge, CAM 31, two minute average: 17T 678252 E 4459900 N.

**09:25 Kissell, lower drain**

17T 681129 E 4460537 N

Mr. Kissell let me through the fence. Two separate waters, one each side of the loading ramp, and they run together in the road ditch before the culvert. This is the one on the downhill side. Pail in 5.0 s. pH 6.1, SC 1090. TR25-10.

**09:45 Kissell, upper drain**

17T 681160 E 4460544 N

Uphill side of the ramp, from a stone arch. The strong one. Pail in 2.7 s, average of five. pH 6.0, SC 1345. TR25-11.

**10:40 Crissey, raw water at the 12 in. inlet**

17T 681708 E 4460733 N

Trust keeps a totalizer on it, reading 150 gpm steady. pH 5.6, SC 1405. TR25-12.

**11:00 Crissey, pond outlet**

17T 681637 E 4460677 N

Pond looks healthy. Same flow as the inlet near enough. pH 7.2, SC 1325. TR25-13.

**11:50 Blough lower heading**

17T 682160 E 4460619 N

8 in. terra cotta under the north bank, good strong pipe. Small 90 degree V-notch plate in the channel, head 0.34 ft. Water and channel are as clean as you like here, nothing to see until you are down near the old fence line. pH 6.4, SC 1130. TR25-14, and a second set from the same pipe for Igor's QC, TR25-15.

**13:30 Shale Hollow, lower drift**

17T 681532 E 4460360 N

Caved in, water finds its way through. Pail in 9.5 s. pH 4.6, SC 790. TR25-16.

**14:05 Shale Hollow, middle drift**

17T 681561 E 4459980 N

Running well. There is an old grassed ditch above it, dry. Pail in 7.8 s. pH 3.9, SC 1080. TR25-17. The old culvert further up is posted on both sides and I could not raise anybody, so I went round by the road.

**14:50 Seep below Ridge Road**

17T 681727 E 4459623 N

Small. Pail in 31 s. pH 5.4, SC 430. TR25-18.

**15:50 Haupt drift, '71 book no. 16**

Dana plotted the old book numbers for me and has this one at 681114 E 4461494 N in UTM. Walked in off the lane until the unit said exactly that. Laurel and dry leaves. No portal, no channel, no stain, no sound of water, and the branch itself is a good way down the slope from here. Looked 40 m round in every direction. I think we can call this one gone.

##### Wednesday 12 November 2025. 44 F, light rain Monday night

Garmin is back with a new battery. BM check at the bridge, CAM 31, two minute average: 17T 678270 E 4460115 N.

**09:10 Ott bank drain**

17T 680452 E 4460856 N

Pail in 8.1 s. pH 6.0, SC 760. TR25-19.

**09:50 Orange seep in the alders above the Ott lane**

17T 680362 E 4461061 N

District had this one too. Flat wet ground, no slope behind it to speak of. Orange fluff on the bottom of the pools and an oily looking film that cracks like a plate when you poke it. Trickle, guess 2 gpm. pH 6.4, SC 165. TR25-20.

**10:20 Yoder**

Gate chained and no answer at the house. Did not get in.

**10:35 Haupt gob**

17T 681350 E 4461784 N

Seep at the toe, pail in 6.8 s. pH 6.0, SC 610. Cracked the bottle on a rock and it was the last spare, so no sample.

**11:00 Upper Branch drift, '71 book no. 17**

17T 681658 E 4462039 N

Dana's number is 681649 E 4462056 N. Found it. Two rotted roof posts just like the book says, hard orange crust on the ground and bone dry. Mr. Ott says it quit in the nineties.

**11:45 Bantel, clay tile**

17T 682649 E 4460963 N

Broken tile in the bank a few steps above the run. Pail in 6.9 s. pH 3.4, SC 1565. TR25-21.

**12:15 Blough strip, toe drain**

17T 682685 E 4461070 N

Straight up the hill from the tile, at the foot of the regraded spoil. Black crust on the stones, hardly any orange. Pail in 11 s. pH 4.9, SC 1480. TR25-22.

**13:10 Maple Ridge caved drift**

17T 683083 E 4461029 N

South side. Pail in 4.6 s. pH 3.6, SC 940. TR25-23.

**13:50 Maple Ridge strip, head of the run**

17T 683785 E 4461071 N

All graded and in grass, spruce about head high. Walked the whole toe. No water, no stain. The run starts below here now.

Light was going and I skipped the north seep at Maple Ridge. Ate lunch at the ball field both days, the red dog lot there is the only dry place to park.

## ortho\_2024\_tile\_TLR07.jgw

[Open the file](inputs/ortho_2024_tile_TLR07.jgw) · JGW file, 1 KB

```
1.5000000000
0.0000000000
0.0000000000
-1.5000000000
1657769.7500
347627.2500
```

## ortho\_2024\_tile\_TLR07.jpg

[Open the file](inputs/ortho_2024_tile_TLR07.jpg) · picture, 698 KB

Picture, 2400 x 1650 pixels (698 KB).

## ortho\_2024\_tile\_TLR07\_readme.txt

[Open the file](inputs/ortho_2024_tile_TLR07_readme.txt) · text, 1 KB

```
TILE              TLR07   (1 of 12 in order; only tile delivered free as the sample)
PRODUCT           Orthophoto, natural color, 8 bit, leaf-off
VENDOR            Allegheny Plateau Air Survey LLC, job 24-0311
PHOTO DATE        9 April 2024, 10:40 to 11:25 local
PIXEL             1.5 ft
SIZE              2400 columns x 1650 rows
COORDINATES       PA State Plane South, NAD 83 (2011), US survey feet
WORLD FILE        ortho_2024_tile_TLR07.jgw
STATED ACCURACY   5.0 ft RMSE horizontal
RAINFALL          None in the 4 days before the flight
```

## state\_aml\_extract\_2025-12.csv

[Open the file](inputs/state_aml_extract_2025-12.csv) · CSV table, 4 KB

| PROB\_ID | PROB\_NAME | PROB\_TYPE | STATUS | SURVEY\_YR | COUNTY | MUNICIPALITY | QUAD\_24K | LAT\_DMS | LON\_DMS | HORIZ\_DATUM | LOC\_METHOD | RECV\_STREAM | REMARKS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PA-3307-02 | Tillman No. 1 Discharge | PWAI | Unfunded | 2004 | Cambria | Stonycreek Twp | Johnstown | 40 16 24.2 | 78 53 59.5 | NAD83 | GPS-CODE | Tillman Run | Large iron discharge at valley floor below old tipple. Orange to mouth. |
| PA-3307-03 | Twin Pipes | PWAI | Unfunded | 2004 | Cambria | Stonycreek Twp | Johnstown | 40 16 28.8 | 78 53 20.1 | NAD83 | MAP-INTERP | Tillman Run | Two steel relief pipes side by side. Entered as one problem. |
| PA-3307-05 | Tillman No. 2 Main Heading | PWAI | Unfunded | 2004 | Cambria | Geistown Boro | Johnstown | 40 16 33.9 | 78 52 52.5 | NAD83 | GPS-CODE | Tillman Run | Discharges through former main heading to channel with weir. |
| PA-3307-07 | Tillman No. 2 Left Main | PWAI | Completed | 1980 | Cambria | Richland Twp | Geistown | 40 16 40.9 | 78 52 26.6 | NAD27 | MAP-INTERP | Tillman Run | Hydraulic seal installed 1979 under SL-188-3. No flow at final inspection 6/80. |
| PA-3307-09 | Geistown Edge Subsidence | S | Unfunded | 2011 | Cambria | Geistown Boro | Johnstown | 40 16 16.3 | 78 52 51.7 | NAD83 | GPS-CODE | Tillman Run | Two sinkholes, 6-8 ft dia., in yard. Dry. |
| PA-3307-11 | Kissell Mine | PWAI | Unfunded | 2004 | Cambria | Richland Twp | Geistown | 40 16 39.5 | 78 52 08.5 | NAD83 | GPS-CODE | Tillman Run | Iron drainage both sides of old loading ramp, collects in road ditch. |
| PA-3307-12 | Crissey Passive Treatment System | PWAI | Completed | 2003 | Cambria | Richland Twp | Geistown | 40 16 43.8 | 78 51 47.6 | NAD83 | GPS-CODE | Tillman Run | VFP and settling pond on line 2003. Point taken at pond outfall. |
| PA-3307-14 | Crissey Red Dog Pile | GO | Unfunded | 2004 | Cambria | Richland Twp | Geistown | 40 16 36.5 | 78 51 32.7 | NAD83 | GPS-CODE | Tillman Run | Burned refuse, about 2 ac., part graded for parking by ball field. |
| PA-3307-15 | Blough Strip Highwall | DH | Completed | 1996 | Cambria | Richland Twp | Geistown | 40 16 52.1 | 78 51 13.6 | NAD83 | PHOTO-INTERP | Tillman Run | 600 LF backfilled. Pit mined 1984-87, Upper Freeport (E) seam only. |
| PA-3307-16 | Blough Strip Toe Drain | PWAI | Unfunded | 2004 | Cambria | Richland Twp | Geistown | 40 16 49.0 | 78 51 03.6 | NAD83 | GPS-CODE | Tillman Run | Came in after Blough pit was backfilled. High manganese. |
| PA-3307-21 | Haupt Mine | PWAI | Unfunded | 1988 | Cambria | Richland Twp | Geistown | 40 17 03.8 | 78 52 12.2 | NAD27 | MAP-INTERP | N Br Tillman Run | Drift, steady flow to North Branch. Not revisited since original survey. |
| PA-3307-22 | Haupt Man-way | P | Completed | 1988 | Cambria | Richland Twp | Geistown | 40 16 58.6 | 78 52 10.3 | NAD27 | MAP-INTERP | N Br Tillman Run | Dry opening, backfilled. |
| PA-3307-23 | Shale Hollow Lower | PWAI | Unfunded | 2004 | Cambria | Richland Twp | Geistown | 40 16 33.1 | 78 51 52.2 | NAD83 | GPS-CODE | Shale Hollow | Acid discharge, collapsed drift. |
| PA-3307-31 | Shale Hollow No. 1 | PWAI | Unfunded | 1988 | Cambria | Richland Twp | Geistown | 40 16 33.8 | 78 51 54.3 | NAD27 | MAP-INTERP | Shale Hollow | Collapsed drift, east bank near mouth of hollow. Red water. |
| PA-3307-32 | Shale Hollow Middle | PWAI | Completed | 1988 | Cambria | Richland Twp | Geistown | 40 16 21.3 | 78 51 53.1 | NAD27 | MAP-INTERP | Shale Hollow | Abated. Diversion ditch constructed 1988, flow eliminated. |
| PA-3307-33 | Ridge Road Seep | PWAI | Unfunded | 1988 | Cambria | Richland Twp | Geistown | 40 16 09.1 | 78 51 45.5 | NAD27 | MAP-INTERP | Shale Hollow | Small discharge below Ridge Road. |
| PA-3307-34 | Lower Ferncliff | PWAI | Unfunded | 2004 | Cambria | Stonycreek Twp | Johnstown | 40 15 58.0 | 78 53 16.0 | NAD83 | GPS-CODE | Ferncliff Run | Drift discharge to Ferncliff Run. |
| PA-3307-36 | Maple Ridge Mine | PWAI | Unfunded | 2004 | Cambria | Richland Twp | Geistown | 40 16 47.4 | 78 58 46.9 | NAD83 | GPS-CODE | Tillman Run | Acid drainage from caved drift, S side of run. |
| PA-3307-37 | Maple Ridge North | PWAI | Unfunded | 2004 | Cambria | Richland Twp | Geistown | 40 16 48.6 | 78 50 32.9 | NAD83 | GPS-CODE | Tillman Run | Seep zone in old haul road cut. |
| PA-3307-38 | Maple Ridge Strip Spoil | PWAI | Completed | 1995 | Cambria | Richland Twp | Geistown | 40 16 48.0 | 78 50 16.9 | NAD83 | GPS-CODE | Tillman Run | Spoil regraded, limed, seeded 1994. |
| PA-3307-40 | Elton Pike Seeps | PWAI | Unfunded | 2004 | Cambria | Adams Twp | Geistown | 40 16 34.7 | 78 49 33.0 | NAD83 | GPS-CODE | UNT South Fork | Three seeps to tributary of South Fork. |
| PA-3307-44 | No. 1 Tipple Bank | DPE | Unfunded | 2004 | Cambria | Stonycreek Twp | Johnstown | 40 16 32.2 | 78 53 42.9 | NAD83 | GPS-CODE | Tillman Run | Steep refuse bank over township road. |

## tillman\_run\_hydro.geojson

[Open the file](inputs/tillman_run_hydro.geojson) · map data, 9 KB

```
{
"type": "FeatureCollection",
"name": "tillman_run_hydro",
"crs": {
"type": "name",
"properties": {
"name": "urn:ogc:def:crs:EPSG::4269"
}
},
"features": [
{
"type": "Feature",
"properties": {
"FTYPE": "StreamRiver",
"GNIS_NAME": "Tillman Run",
"FCODE": 46006
},
"geometry": {
"type": "LineString",
"coordinates": [
[
-78.831756,
40.282271
],
[
-78.832139,
40.282184
],
[
-78.832486,
40.282022
],
[
-78.832836,
40.281861
],
[
-78.833227,
40.281766
],
[
-78.833594,
40.281624
],
[
-78.834004,
40.28155
],
[
-78.834442,
40.281523
],
[
-78.834798,
40.28135
],
[
-78.835137,
40.281144
],
[
-78.835523,
40.281019
],
[
-78.835882,
40.280844
],
[
-78.836255,
40.280692
],
[
-78.836703,
40.280686
],
[
-78.837124,
40.280634
],
[
-78.837495,
40.280483
],
[
-78.837892,
40.28039
],
[
-78.838273,
40.280261
],
[
-78.838629,
40.280059
],
[
-78.839038,
40.279996
],
[
-78.839468,
40.280022
],
[
-78.839872,
40.279968
],
[
-78.840281,
40.279956
],
[
-78.840691,
40.279971
],
[
-78.841085,
40.279845
],
[
-78.841493,
40.279742
],
[
-78.841906,
40.279784
],
[
-78.842319,
40.2798
],
[
-78.842732,
40.279834
],
[
-78.843132,
40.279977
],
[
-78.843543,
40.280021
],
[
-78.843969,
40.279948
],
[
-78.844385,
40.279958
],
[
-78.844799,
40.279966
],
[
-78.845214,
40.279925
],
[
-78.845618,
40.280016
],
[
-78.846025,
40.280136
],
[
-78.846435,
40.280103
],
[
-78.84684,
40.280062
],
[
-78.847245,
40.280029
],
[
-78.847622,
40.279874
],
[
-78.848004,
40.279768
],
[
-78.848429,
40.279794
],
[
-78.848838,
40.279749
],
[
-78.849234,
40.279662
],
[
-78.849656,
40.279625
],
[
-78.85003,
40.279473
],
[
-78.850363,
40.279242
],
[
-78.850758,
40.279134
],
[
-78.851167,
40.27905
],
[
-78.851554,
40.278921
],
[
-78.851991,
40.278887
],
[
-78.852419,
40.278839
],
[
-78.85277,
40.27864
],
[
-78.853138,
40.278473
],
[
-78.853537,
40.278372
],
[
-78.853911,
40.278216
],
[
-78.854318,
40.278145
],
[
-78.854759,
40.278197
],
[
-78.85516,
40.27815
],
[
-78.855546,
40.278051
],
[
-78.855946,
40.278025
],
[
-78.856342,
40.277936
],
[
-78.856749,
40.277837
],
[
-78.857154,
40.27792
],
[
-78.857551,
40.278029
],
[
-78.857956,
40.278061
],
[
-78.858352,
40.278157
],
[
-78.858756,
40.278219
],
[
-78.859194,
40.278147
],
[
-78.859614,
40.278155
],
[
-78.860012,
40.278263
],
[
-78.860423,
40.278305
],
[
-78.860827,
40.27839
],
[
-78.86123,
40.278528
],
[
-78.861651,
40.278503
],
[
-78.862068,
40.278408
],
[
-78.86248,
40.278401
],
[
-78.862888,
40.278347
],
[
-78.863291,
40.278282
],
[
-78.86372,
40.278352
],
[
-78.864148,
40.278371
],
[
-78.864541,
40.278249
],
[
-78.864943,
40.27816
],
[
-78.865333,
40.278043
],
[
-78.865677,
40.277831
],
[
-78.866069,
40.277725
],
[
-78.866511,
40.277701
],
[
-78.866903,
40.277582
],
[
-78.867296,
40.277467
],
[
-78.867703,
40.277383
],
[
-78.868038,
40.277174
],
[
-78.868376,
40.276964
],
[
-78.868786,
40.276905
],
[
-78.869188,
40.276844
],
[
-78.869586,
40.276787
],
[
-78.87,
40.276854
],
[
-78.870395,
40.276862
],
[
-78.870805,
40.276759
],
[
-78.871222,
40.276753
],
[
-78.871639,
40.276788
],
[
-78.872066,
40.276775
],
[
-78.87247,
40.276883
],
[
-78.872869,
40.277038
],
[
-78.873288,
40.277034
],
[
-78.873701,
40.276997
],
[
-78.874107,
40.27698
],
[
-78.874481,
40.276838
],
[
-78.874843,
40.276711
],
[
-78.875268,
40.27671
],
[
-78.875676,
40.27664
],
[
-78.876052,
40.276501
],
[
-78.87646,
40.27641
],
[
-78.876817,
40.276238
],
[
-78.877125,
40.275984
],
[
-78.877514,
40.27586
],
[
-78.87793,
40.275804
],
[
-78.878324,
40.275712
],
[
-78.878743,
40.275725
],
[
-78.879155,
40.275764
],
[
-78.879553,
40.275653
],
[
-78.879963,
40.275565
],
[
-78.88038,
40.275573
],
[
-78.880795,
40.275526
],
[
-78.881208,
40.275529
],
[
-78.88163,
40.275646
],
[
-78.882049,
40.275644
],
[
-78.882446,
40.275531
],
[
-78.882848,
40.27546
],
[
-78.88322,
40.275313
],
[
-78.883559,
40.275111
],
[
-78.883974,
40.275044
],
[
-78.884409,
40.274997
],
[
-78.884784,
40.274852
],
[
-78.88518,
40.274747
],
[
-78.885567,
40.274638
],
[
-78.885894,
40.274413
],
[
-78.886268,
40.274268
],
[
-78.886688,
40.274271
],
[
-78.887093,
40.274252
],
[
-78.887501,
40.274286
],
[
-78.887897,
40.274413
],
[
-78.888314,
40.274417
],
[
-78.888749,
40.274349
],
[
-78.889163,
40.274386
],
[
-78.889574,
40.274399
],
[
-78.889976,
40.274371
],
[
-78.890386,
40.274451
],
[
-78.890814,
40.274472
],
[
-78.891189,
40.274319
],
[
-78.891565,
40.274178
],
[
-78.891941,
40.274033
],
[
-78.892265,
40.273802
],
[
-78.89265,
40.273665
],
[
-78.893097,
40.273643
],
[
-78.89349,
40.273548
],
[
-78.893874,
40.273455
],
[
-78.89427,
40.273437
],
[
-78.894655,
40.27333
],
[
-78.895073,
40.273231
],
[
-78.895485,
40.273312
],
[
-78.895892,
40.273405
],
[
-78.896306,
40.273463
],
[
-78.896701,
40.273608
],
[
-78.897114,
40.273676
],
[
-78.897533,
40.273576
],
[
-78.897924,
40.273517
],
[
-78.898312,
40.273481
],
[
-78.898676,
40.273359
],
[
-78.899077,
40.273306
],
[
-78.899522,
40.273292
],
[
-78.899887,
40.273126
],
[
-78.900224,
40.272918
],
[
-78.900599,
40.272759
],
[
-78.900923,
40.272529
],
[
-78.901265,
40.272321
],
[
-78.90171,
40.272266
],
[
-78.902129,
40.272193
],
[
-78.902504,
40.27206
],
[
-78.902908,
40.272005
],
[
-78.903296,
40.271915
],
[
-78.903695,
40.271764
],
[
-78.904127,
40.271794
],
[
-78.904555,
40.271894
],
[
-78.905,
40.272
]
]
}
},
{
"type": "Feature",
"properties": {
"FTYPE": "StreamRiver",
"GNIS_NAME": "North Branch Tillman Run",
"FCODE": 46006
},
"geometry": {
"type": "LineString",
"coordinates": [
[
-78.857305,
40.293251
],
[
-78.857414,
40.292864
],
[
-78.857484,
40.292493
],
[
-78.857668,
40.292169
],
[
-78.857858,
40.291865
],
[
-78.858168,
40.291635
],
[
-78.858476,
40.291429
],
[
-78.858667,
40.291143
],
[
-78.858966,
40.290933
],
[
-78.859253,
40.290705
],
[
-78.859615,
40.290552
],
[
-78.860042,
40.29049
],
[
-78.860385,
40.290313
],
[
-78.860761,
40.290176
],
[
-78.861107,
40.289982
],
[
-78.861461,
40.289796
],
[
-78.861897,
40.289754
],
[
-78.862287,
40.289633
],
[
-78.862693,
40.28954
],
[
-78.863058,
40.289384
],
[
-78.863351,
40.289135
],
[
-78.863721,
40.289005
],
[
-78.864056,
40.288835
],
[
-78.864421,
40.288696
],
[
-78.864782,
40.288538
],
[
-78.864971,
40.288246
],
[
-78.865213,
40.287997
],
[
-78.86541,
40.28772
],
[
-78.865649,
40.287463
],
[
-78.866001,
40.287255
],
[
-78.866187,
40.286965
],
[
-78.866401,
40.28669
],
[
-78.866569,
40.286394
],
[
-78.86673,
40.286091
],
[
-78.86708,
40.285899
],
[
-78.867365,
40.28568
],
[
-78.867683,
40.285494
],
[
-78.867987,
40.285299
],
[
-78.868226,
40.285021
],
[
-78.868593,
40.284876
],
[
-78.868958,
40.284728
],
[
-78.869353,
40.28462
],
[
-78.86977,
40.284545
],
[
-78.870091,
40.284319
],
[
-78.870453,
40.284156
],
[
-78.870808,
40.283985
],
[
-78.871171,
40.283832
],
[
-78.871608,
40.283777
],
[
-78.871941,
40.283586
],
[
-78.872262,
40.283388
],
[
-78.872546,
40.283159
],
[
-78.872776,
40.282891
],
[
-78.873151,
40.282739
],
[
-78.87346,
40.28253
],
[
-78.873758,
40.282309
],
[
-78.874035,
40.282071
],
[
-78.874173,
40.281747
],
[
-78.874449,
40.281508
],
[
-78.874726,
40.281269
],
[
-78.875016,
40.281036
],
[
-78.875358,
40.280835
],
[
-78.875519,
40.280528
],
[
-78.875734,
40.280253
],
[
-78.875961,
40.279988
],
[
-78.876188,
40.279724
],
[
-78.876553,
40.279535
],
[
-78.876768,
40.279266
],
[
-78.876956,
40.278987
],
[
-78.877131,
40.278704
],
[
-78.877225,
40.278391
],
[
-78.877505,
40.278154
],
[
-78.877719,
40.277888
],
[
-78.877886,
40.277603
],
[
-78.878043,
40.277313
],
[
-78.878006,
40.276978
],
[
-78.878117,
40.276676
],
[
-78.878233,
40.276367
],
[
-78.878299,
40.276045
],
[
-78.878324,
40.275712
]
]
}
},
{
"type": "Feature",
"properties": {
"FTYPE": "StreamRiver",
"GNIS_NAME": "Shale Hollow",
"FCODE": 46006
},
"geometry": {
"type": "LineString",
"coordinates": [
[
-78.861755,
40.267514
],
[
-78.861764,
40.267826
],
[
-78.861811,
40.268134
],
[
-78.861974,
40.268419
],
[
-78.862246,
40.268663
],
[
-78.862413,
40.268956
],
[
-78.862656,
40.269223
],
[
-78.862821,
40.269543
],
[
-78.863128,
40.26978
],
[
-78.863445,
40.270008
],
[
-78.863705,
40.270263
],
[
-78.863948,
40.270521
],
[
-78.864009,
40.27084
],
[
-78.864181,
40.271099
],
[
-78.864279,
40.271373
],
[
-78.864385,
40.271658
],
[
-78.864387,
40.271964
],
[
-78.864194,
40.272252
],
[
-78.864092,
40.272559
],
[
-78.863924,
40.272856
],
[
-78.863932,
40.273187
],
[
-78.863893,
40.273495
],
[
-78.863813,
40.273788
],
[
-78.863813,
40.274082
],
[
-78.863798,
40.274392
],
[
-78.864035,
40.274649
],
[
-78.864229,
40.274918
],
[
-78.864463,
40.275176
],
[
-78.864646,
40.275466
],
[
-78.864779,
40.275787
],
[
-78.865061,
40.276035
],
[
-78.86528,
40.276311
],
[
-78.865578,
40.276552
],
[
-78.865705,
40.276857
],
[
-78.865778,
40.277165
],
[
-78.865867,
40.277462
],
[
-78.865901,
40.27777
]
]
}
},
{
"type": "Feature",
"properties": {
"FTYPE": "DrainageDivide",
"GNIS_NAME": "Tillman Run",
"AREA_SQMI": 3.79
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
-78.905478,
40.271738
],
[
-78.90039,
40.268944
],
[
-78.892143,
40.269424
],
[
-78.88271,
40.270243
],
[
-78.873281,
40.270881
],
[
-78.867449,
40.269377
],
[
-78.86278,
40.268255
],
[
-78.858682,
40.267684
],
[
-78.855705,
40.268845
],
[
-78.852037,
40.273281
],
[
-78.843738,
40.275378
],
[
-78.834262,
40.277453
],
[
-78.827682,
40.280933
],
[
-78.82814,
40.284996
],
[
-78.838735,
40.284744
],
[
-78.846935,
40.285797
],
[
-78.849101,
40.291693
],
[
-78.852471,
40.29671
],
[
-78.858364,
40.296369
],
[
-78.865547,
40.292448
],
[
-78.871581,
40.287605
],
[
-78.877586,
40.283661
],
[
-78.883576,
40.280168
],
[
-78.893064,
40.277639
],
[
-78.901376,
40.275087
],
[
-78.905336,
40.272547
],
[
-78.905478,
40.271738
]
]
]
}
}
]
}
```
