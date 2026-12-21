# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## README\_gis.txt

[Open the file](inputs/README_gis.txt) · text, 2 KB

```
PATTERSON RANCH GIS PACKAGE
Kayla Lawrence, Dry Creek Land & Range Management, March 11, 2026

patterson_ranch.gpkg      all vector layers, NAD83 / Oregon South (ft), EPSG:2270
patterson_dem_10m.tif     elevation in meters, 10 m cells, NAD83 / UTM 10N, EPSG:26910
ssurgo_tabular_OR632.xlsx soil tables, join on mukey or musym
field_et_monthly_2013_2025.csv   monthly actual ET by field, inches, April to October

LAYER                  SOURCE AND DATE
mgmt_units             Our GPS of fence lines, 2024. Covers the whole ranch, no gaps.
ssurgo_mupoly          NRCS Web Soil Survey, pulled 3/2/2026. Survey mapped at 1:24,000.
owrd_pou               Oregon Water Resources Dept water right mapping, pulled 3/2/2026.
                       State's note: drawn for reference, not the legal record. Acres of record are in the certificates.
irrigated_2025         I drew this from July 2025 imagery.
nwi_wetlands           US Fish & Wildlife Service. Source photos 1:58,000 color infrared, August 1982.
vpfs_critical_habitat  US Fish & Wildlife Service, vernal pool fairy shrimp, final.
fema_sfha              FEMA flood map, Zone AE.
easements_of_record    Title report, January 2026.
easement_draft_trlc    From Rachel Foster, 2/20/2026.
streams, stock_water, farm_lanes   Ours, 2024. Stock water status checked 10/2025.

ET is the satellite ensemble mean averaged over each whole unit. T2 is in there as a field that has never been watered.
Soil depths are in centimeters. A blank resdept_r_cm means no restrictive layer within 2 m.
The whole ranch is zoned Exclusive Farm Use. The farm lane crosses the ditch on the culvert at HQ.
```

## field\_et\_monthly\_2013\_2025.csv

[Open the file](inputs/field_et_monthly_2013_2025.csv) · CSV table, 11 KB

| unit\_id | year | month | et\_in |
|---|---|---|---|
| F1 | 2013 | 4 | 3.1 |
| F1 | 2013 | 5 | 4.63 |
| F1 | 2013 | 6 | 5.72 |
| F1 | 2013 | 7 | 6.86 |
| F1 | 2013 | 8 | 5.77 |
| F1 | 2013 | 9 | 3.65 |
| F1 | 2013 | 10 | 1.76 |
| F1 | 2014 | 4 | 2.85 |
| F1 | 2014 | 5 | 4.53 |
| F1 | 2014 | 6 | 6.11 |
| F1 | 2014 | 7 | 7.22 |
| F1 | 2014 | 8 | 5.97 |
| F1 | 2014 | 9 | 3.54 |
| F1 | 2014 | 10 | 1.67 |
| F1 | 2015 | 4 | 3.13 |
| F1 | 2015 | 5 | 4.86 |
| F1 | 2015 | 6 | 6.05 |
| F1 | 2015 | 7 | 6.72 |
| F1 | 2015 | 8 | 6.17 |
| F1 | 2015 | 9 | 3.55 |
| F1 | 2015 | 10 | 1.67 |
| F1 | 2016 | 4 | 2.95 |
| F1 | 2016 | 5 | 4.54 |
| F1 | 2016 | 6 | 5.63 |
| F1 | 2016 | 7 | 6.74 |
| F1 | 2016 | 8 | 6.08 |
| F1 | 2016 | 9 | 3.51 |
| F1 | 2016 | 10 | 1.68 |
| F1 | 2017 | 4 | 2.82 |
| F1 | 2017 | 5 | 4.58 |
| F1 | 2017 | 6 | 5.61 |
| F1 | 2017 | 7 | 6.61 |
| F1 | 2017 | 8 | 6.12 |
| F1 | 2017 | 9 | 3.57 |
| F1 | 2017 | 10 | 1.76 |
| F1 | 2018 | 4 | 2.92 |
| F1 | 2018 | 5 | 4.77 |
| F1 | 2018 | 6 | 5.86 |
| F1 | 2018 | 7 | 7.14 |
| F1 | 2018 | 8 | 6.24 |
| F1 | 2018 | 9 | 3.57 |
| F1 | 2018 | 10 | 1.73 |
| F1 | 2019 | 4 | 2.85 |
| F1 | 2019 | 5 | 4.58 |
| F1 | 2019 | 6 | 5.66 |
| F1 | 2019 | 7 | 7.22 |
| F1 | 2019 | 8 | 5.62 |
| F1 | 2019 | 9 | 3.68 |
| F1 | 2019 | 10 | 1.61 |
| F1 | 2020 | 4 | 2.99 |
| F1 | 2020 | 5 | 4.81 |
| F1 | 2020 | 6 | 6.09 |
| F1 | 2020 | 7 | 6.98 |
| F1 | 2020 | 8 | 6.2 |
| F1 | 2020 | 9 | 3.7 |
| F1 | 2020 | 10 | 1.65 |
| F1 | 2021 | 4 | 2.87 |
| F1 | 2021 | 5 | 4.78 |
| F1 | 2021 | 6 | 5.65 |

… (669 more rows in the original file)

## foster\_easement\_email\_2026-02-20.eml

[Open the file](inputs/foster_easement_email_2026-02-20.eml) · email, 2 KB

```
From: Rachel Foster <rfoster@tablerockslc.org>
To: Jacob Welch <jwelch@drycreekrangemgmt.com>
Cc: Betty Patterson <bpatterson@pattersonfamilytrust.com>
Date: Fri, 20 Feb 2026 14:37:10 -0800
Subject: Patterson Ranch easement, where we are

Jacob, Betty,

Thanks for walking the flats with us last week. The pools were full and the mounds were greening up. Here is where Table Rocks Land Conservancy stands going into your March meeting.

Draft area. I sent Kayla our draft line dated Feb 20. It takes in the three Flats, all of the hill pastures and the East Bench above the power line, about 1,007 acres. We drew it off fences and the power line from the office, so treat it as a starting point.

What we need to take this to our funder:
- At least 500 acres in one connected piece.
- All of the mound and swale ground on the Flats. That is the reason the funder is interested.
- Inside the line: no plowing, ripping, planting of crops, new irrigation or buildings, forever. Fences and stock water are fine.

Grazing. Our template starts from no cattle on the Flats at all. Our board is open on this one if you give us a reason and some terms. On the hills we only ask for a grazing plan.

Stream lease. The lease on Willow and Corral ran out October 31. It put 42 acres of water back into Quail Creek, and August is when the coho need it. We would like to renew both fields, for five years or for good. We can file for a one-year renewal this spring if that is all you can decide now.

What we can't do is come back later and take land out. Once the easement records, the line is the line.

Rachel

Rachel Foster
Conservation Director
Table Rocks Land Conservancy
Central Point, Oregon
```

## king\_vineyard\_proposal\_2026-01-30.pdf

[Open the file](inputs/king_vineyard_proposal_2026-01-30.pdf) · PDF, 3 KB

```
KINGBIRD VINEYARDS LLC
Ruben King, Managing Member
Lodi, California
January 30, 2026
Betty Patterson
Patterson Family Trust
Eagle Point, Oregon
Dear Betty,
Thank you for showing me the ranch. I would like to lease ground from the trust for 30 years and plant
wine grapes, mostly Tempranillo, Syrah and Pinot gris. This would be our first planting in the Rogue
Valley. Here is what I am after.
Acres. I want 60 acres of vines. I can make it work down to 40. Below that the crew and equipment do
not pencil and I would pass. These are net planted acres. After turn rows, lanes and edges we plant
about 85 percent of the gross. It can be in more than one block, but no block under 15 net acres.
Ground. Slope up to 20 percent. At least 30 inches of rooting depth, though hardpan does not scare
me because we rip it before planting. Well drained or moderately well drained. No more than 45
percent clay in the top two feet.
Where. My first choice is Home Meadow and Long Field. They are flat, the soil maps rate them class
2, and the pipe is already there. My second choice is East Flat plus whatever bench you want to give
me. The wetland map shows nothing on East Flat.
Water. We run drip on the planted acres only. Figure 12 inches a season, steady from late May to mid
September. If we are cut off in July or August we lose the crop and, in the first three years, the vines.
Your hay takes about three feet, so by my arithmetic the water off 20 acres of hay will carry all 60
acres of grapes. Edward would hardly notice.
Timing. I need to order grafted vines by June 1, 2026 to plant in April 2027. I would like a signed
lease by May 15.
I am glad to come up for the meeting if that helps.
Sincerely,
Ruben King
```

## li\_cattle\_hay\_records.xlsx

[Open the file](inputs/li_cattle_hay_records.xlsx) · Excel workbook, 7 KB

**Sheet: Hay and pasture**

| Li Cattle, Patterson Ranch lease. Tons dry matter off each field: hay put up plus pasture, est. from head-days |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Unit | Field | Acres watered and cut | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | Notes |
| F1 | Home Meadow | 42.6 | 207 | 217 | 213 | 183 | 219 | 224 | 219 | 219 | 3 to 4 cuttings |
| F2 | Long | 43.4 | 204 | 215 | 206 | 179 | 215 | 219 | 215 | 215 | Wheel line runs clear to the east fence. Reseeded alfalfa fall 2019 |
| F3 | Slough | 26.9 | 81 | 84 | 79 | 69 | 83 | 85 | 83 | 83 | Wet till June. One cutting then graze |
| F4 | Willow | 24.4 | 99 | 108 | 100 |   |   |   |   |   | In the stream lease starting 2021, not watered since |
| F5 | Flume |   |   |   |   |   |   |   |   |   | Nothing since 2016. Flume went out in the Feb 2017 high water and was never put back |
| F6 | West Meadow | 31.2 | 78 | 89 | 81 | 72 | 87 | 88 | 87 | 87 | Ditch rider shuts this one off early summer most years |
| F7 | Corral | 18.2 | 44 | 51 | 48 |   |   |   |   |   | In the stream lease starting 2021, not watered since |

**Sheet: Cattle**

| Period | Where | Pairs |
|---|---|---|
| Apr 1 to Jun 15 | Flats, benches, hills | 140 |
| Jun 16 to Oct 14 | F3, F6, then aftermath on F1 and F2 | 140 |
| Oct 15 to Nov 15 | Flats, benches, hills | 140 |
| Nov 16 to Mar 31 | Feeding hay, HQ and F6 | 140 |
| Pairs by year |   |   |
| 2019 | 142 |   |
| 2020 | 140 |   |
| 2021 | 138 |   |
| 2022 | 140 |   |
| 2023 | 141 |   |
| 2024 | 140 |   |
| 2025 | 140 |   |
| Bought hay: 2021 46 tons, 2022 none, 2023 none, 2024 none, 2025 none |   |   |
| I think the hills carry them fine. They bunch on the benches by the trough and the back side hardly gets touched. Spring box quit in 2021. E. Li |   |   |

**Sheet: RDM Oct**

| Unit | 2023 lb/ac | 2024 lb/ac | 2025 lb/ac |
|---|---|---|---|
| T1 | 640 | 660 | 620 |
| T2 | 610 | 600 | 590 |
| T3 | 590 | 570 | 560 |
| B1 | 370 | 350 | 340 |
| B2 | 330 | 350 | 310 |
| B3 | 400 | 410 | 380 |
| H1 | 440 | 420 | 410 |
| H2 | 390 | 380 | 360 |
| H3 | 500 | 470 | 480 |
| H4 | 1180 | 1310 | 1240 |
| H5 | 1420 | 1350 | 1390 |
| H6 | 480 | 490 | 460 |
| Clipped by K. Lawrence, 3 plots per pasture, mid October |   |   |   |

## patterson\_dem\_10m.tif

[Open the file](inputs/patterson_dem_10m.tif) · picture, 171 KB

Picture, 332 x 300 pixels (171 KB).

## patterson\_ranch.gpkg

[Open the file](inputs/patterson_ranch.gpkg) · map data, 428 KB

**Table: mgmt\_units** (21 rows)

| fid | geom | unit\_id | unit\_name | current\_use | cover | gis\_acres |
|---|---|---|---|---|---|---|
| 1 | (binary) | HQ | Homestead | Buildings, corrals, shop |   | 8.8 |
| 2 | (binary) | R1 | Creek Corridor | Fenced creek strip | Willow, ash, alder, cottonwood | 30.6 |
| 3 | (binary) | F1 | Home Meadow | Irrigated hay | Grass-alfalfa | 44.3 |
| 4 | (binary) | F2 | Long Field | Irrigated hay | Alfalfa | 44.6 |
| 5 | (binary) | F3 | Slough Field | Irrigated hay / summer pasture | Fescue, sedge and rush in low spots | 28.4 |
| 6 | (binary) | F4 | Willow Field | Idle (instream lease 2021-25) | Grass, some teasel | 25.3 |
| 7 | (binary) | F5 | Flume Field | Dry pasture | Annual grass, starthistle | 24.4 |
| 8 | (binary) | F6 | West Meadow | Irrigated hay / summer pasture | Grass-clover | 32.1 |
| 9 | (binary) | F7 | Corral Field | Idle (instream lease 2021-25) | Grass | 19.2 |
| 10 | (binary) | T1 | West Flat | Spring and fall range | Annual grass, mound and swale ground | 69.2 |
| 11 | (binary) | T2 | Middle Flat | Spring and fall range | Annual grass, mound and swale ground | 73.2 |
| 12 | (binary) | T3 | East Flat | Spring and fall range | Annual grass, mound and swale ground | 63.9 |
| 13 | (binary) | B1 | Lower Bench | Spring and fall range | Annual grass, few scattered oak | 84.1 |
| 14 | (binary) | B2 | Middle Bench | Spring and fall range | Annual grass, medusahead | 60.5 |
| 15 | (binary) | B3 | East Bench | Spring and fall range | Annual grass, few scattered oak | 69.1 |

… (6 more rows in the original file)

**Table: ssurgo\_mupoly** (22 rows)

| fid | geom | areasymbol | musym | mukey |
|---|---|---|---|---|
| 1 | (binary) | OR632 | 108D | 1520507 |
| 2 | (binary) | OR632 | 113G | 1520729 |
| 3 | (binary) | OR632 | 127A | 1520433 |
| 4 | (binary) | OR632 | 127A | 1520433 |
| 5 | (binary) | OR632 | 147D | 1520470 |
| 6 | (binary) | OR632 | 147D | 1520470 |
| 7 | (binary) | OR632 | 17E | 1520692 |
| 8 | (binary) | OR632 | 196E | 1520766 |
| 9 | (binary) | OR632 | 19A | 1520248 |
| 10 | (binary) | OR632 | 26G | 1520803 |
| 11 | (binary) | OR632 | 26G | 1520803 |
| 12 | (binary) | OR632 | 26G | 1520803 |
| 13 | (binary) | OR632 | 27D | 1520618 |
| 14 | (binary) | OR632 | 28E | 1520655 |
| 15 | (binary) | OR632 | 31A | 1520396 |

… (7 more rows in the original file)

**Table: owrd\_pou** (9 rows)

| fid | geom | cert\_nbr | priority | wr\_type | source | use\_desc | unit\_id |
|---|---|---|---|---|---|---|---|
| 1 | (binary) | 9417 | 1898-05-14 | SW | QUAIL CREEK | IRRIGATION | F1 |
| 2 | (binary) | 9417 | 1898-05-14 | SW | QUAIL CREEK | IRRIGATION | F2 |
| 3 | (binary) | 9417 | 1898-05-14 | SW | QUAIL CREEK | IRRIGATION | F3 |
| 4 | (binary) | 9417 | 1898-05-14 | SW | QUAIL CREEK | IRRIGATION | F4 |
| 5 | (binary) | 9417 | 1898-05-14 | SW | QUAIL CREEK | IRRIGATION | F5 |
| 6 | (binary) | 38806 | 1957-03-22 | SW | QUAIL CREEK | IRRIGATION | F6 |
| 7 | (binary) | 38806 | 1957-03-22 | SW | QUAIL CREEK | IRRIGATION | F7 |
| 8 | (binary) | 52214 | 1969-10-06 | ST | PATTERSON RESERVOIR | SUPPLEMENTAL IRRIGATION | F6 |
| 9 | (binary) | 52214 | 1969-10-06 | ST | PATTERSON RESERVOIR | SUPPLEMENTAL IRRIGATION | F1 |

**Table: irrigated\_2025** (4 rows)

| fid | geom | unit\_id | method | crop | gis\_acres |
|---|---|---|---|---|---|
| 1 | (binary) | F1 | Wheel line | Grass-alfalfa hay | 42.6 |
| 2 | (binary) | F2 | Wheel line | Alfalfa hay | 43.4 |
| 3 | (binary) | F3 | Flood | Grass hay / pasture | 26.9 |
| 4 | (binary) | F6 | Wheel line | Grass hay / pasture | 31.2 |

**Table: nwi\_wetlands** (5 rows)

| fid | geom | attribute | wetland\_type | acres |
|---|---|---|---|---|
| 1 | (binary) | PEM1C | Freshwater Emergent Wetland | 4.18 |
| 2 | (binary) | PEM1C | Freshwater Emergent Wetland | 1.22 |
| 3 | (binary) | PEM1C | Freshwater Emergent Wetland | 2.19 |
| 4 | (binary) | PEM1A | Freshwater Emergent Wetland | 0.8 |
| 5 | (binary) | R3UBH | Riverine | 6.02 |

**Table: vpfs\_critical\_habitat** (1 rows)

| fid | geom | comname | status |
|---|---|---|---|
| 1 | (binary) | Vernal pool fairy shrimp | Final |

**Table: fema\_sfha** (1 rows)

| fid | geom | fld\_zone |
|---|---|---|
| 1 | (binary) | AE |

**Table: easements\_of\_record** (1 rows)

| fid | geom | type | holder | doc\_no | width\_ft | terms |
|---|---|---|---|---|---|---|
| 1 | (binary) | Electric transmission line | Pacific Power | OR 71-04418 | 100 | No buildings, trees, trellis or other fixed structures. Grazing, crops under 4 ft and farm lanes allowed. |

**Table: easement\_draft\_trlc** (1 rows)

| fid | geom | name | version | gis\_acres |
|---|---|---|---|---|
| 1 | (binary) | Patterson Ranch conservation easement, draft area | 2026-02-20 | 1007.2 |

**Table: streams** (3 rows)

| fid | geom | name | flow | fish\_use |
|---|---|---|---|---|
| 1 | (binary) | Quail Creek | perennial | yes - coho, steelhead |
| 2 | (binary) | Tarweed Gulch | intermittent | no |
| 3 | (binary) | Patterson Ditch | ditch | no |

**Table: stock\_water** (5 rows)

| fid | geom | wp\_id | descr | status |
|---|---|---|---|---|
| 1 | (binary) | WP-1 | Terrace trough (ditch lateral) | working |
| 2 | (binary) | WP-2 | Bench trough (ditch lateral) | working |
| 3 | (binary) | WP-3 | Hill spring box | not working since 2021 |
| 4 | (binary) | WP-4 | Creek crossing | working |
| 5 | (binary) | WP-5 | Willow crossing | working |

**Table: farm\_lanes** (1 rows)

| fid | geom | surface |
|---|---|---|
| 1 | (binary) | gravel |

## patterson\_trust\_letter\_2026-02-23.docx

[Open the file](inputs/patterson_trust_letter_2026-02-23.docx) · Word document, 37 KB

Patterson Family Trust  
PO Box 1184, Eagle Point, OR 97524

February 23, 2026

Jacob Welch  
Dry Creek Land & Range Management  
Medford, Oregon

Dear Jacob,

The trustees met on the 19th and agreed we are ready for one plan for the whole ranch instead of answering each person who calls. Right now there are three proposals on the table and nobody has laid them on top of each other.

You have Mr. King's letter about the vineyard, Rachel Foster's note about the conservation easement, and I have asked Edward to send you his hay and cattle records. Edward has leased the place since 2012 and runs 140 pairs.

What we care about, in this order:

1.  The ranch stays in one piece. No land is sold and no water is sold off the place.

2.  Nothing we sign should put the water rights in jeopardy. My father fought for that 1898 water. The appraiser's summary from 2019 says we have 249 acres of water rights and I would like to know we will still have them in twenty years.

3.  Edward stays. We would like to keep him at 140 pairs if the ground will do it. If it will not, we would rather hear it now.

4.  The vineyard, at the 60 acres Mr. King wants if we can get there. It is the only new income anyone has offered us.

5.  The conservation easement, if it fits with the rest. My sister feels strongly about the flats in spring and the oaks. We have no set acreage in mind.

I know these may not all fit. If they don't, please tell us what you would give up and why, not just that it is hard. We vote at the meeting on Thursday, March 26. Two of the five trustees have never farmed, so plain words, please.

We are not looking for cost figures at this meeting. Our accountant will take the plan from there.

Sincerely,

Betty Patterson  
Trustee

## ssurgo\_tabular\_OR632.xlsx

[Open the file](inputs/ssurgo_tabular_OR632.xlsx) · Excel workbook, 11 KB

**Sheet: mapunit**

| musym | mukey | muname | farmlndcl | drclassdcd | niccdcd | iccdcd | brockdepmin\_cm | hydclprs |
|---|---|---|---|---|---|---|---|---|
| 108D | 1520507 | Manita loam, 7 to 20 percent slopes | Farmland of statewide importance | Well drained | 4e | 3e | 132 | 0 |
| 113G | 1520729 | McMullin-Rock outcrop complex, 35 to 60 percent slopes | Not prime farmland | Well drained | 7e | 7e | 0 | 0 |
| 127A | 1520433 | Medford silty clay loam, 0 to 3 percent slopes | All areas are prime farmland if irrigated | Moderately well drained | 2w | 2w |   | 8 |
| 147D | 1520470 | Ruch gravelly silt loam, 7 to 20 percent slopes | Farmland of statewide importance | Well drained | 4e | 3e |   | 0 |
| 17E | 1520692 | Brader-Debenger loams, 15 to 40 percent slopes | Not prime farmland | Well drained | 6e | 6e | 36 | 0 |
| 196E | 1520766 | Vannoy silt loam, 12 to 35 percent south slopes | Not prime farmland | Well drained | 6e | 6e | 81 | 0 |
| 19A | 1520248 | Camas gravelly sandy loam, 0 to 3 percent slopes | Not prime farmland | Excessively drained | 4w | 4w |   | 12 |
| 26G | 1520803 | Caris-Offenbacher gravelly loams, 50 to 75 percent slopes | Not prime farmland | Well drained | 7e | 7e | 76 | 0 |
| 27D | 1520618 | Carney clay, 5 to 20 percent slopes | Not prime farmland | Moderately well drained | 4e | 4e | 89 | 5 |
| 28E | 1520655 | Carney cobbly clay, 20 to 35 percent slopes | Not prime farmland | Moderately well drained | 6e | 6e | 86 | 0 |
| 31A | 1520396 | Central Point sandy loam, 0 to 3 percent slopes | All areas are prime farmland if irrigated | Well drained | 3s | 2s |   | 6 |
| 33A | 1520322 | Cove clay, 0 to 3 percent slopes | Not prime farmland | Poorly drained | 4w | 4w |   | 95 |
| 44C | 1520544 | Debenger-Brader loams, 1 to 15 percent slopes | Not prime farmland | Well drained | 4e | 4e | 38 | 0 |
| 55A | 1520285 | Evans loam, 0 to 3 percent slopes | All areas are prime farmland | Well drained | 2w | 2w |   | 6 |
| 6B | 1520581 | Agate-Winlo complex, 0 to 5 percent slopes | Not prime farmland | Well drained | 6s | 4s |   | 41 |
| 97A | 1520359 | Kubli loam, 0 to 3 percent slopes | Farmland of statewide importance | Somewhat poorly drained | 3w | 3w |   | 10 |
| W | 1520211 | Water | Not prime farmland |   |   |   |   | 0 |

**Sheet: component**

| musym | mukey | compname | comppct\_r | majcompflag | hydricrating | drainagecl | slope\_l | slope\_h | reskind | resdept\_r\_cm | clay\_0\_60cm\_pct | ksat\_class | nirrcapcl | irrcapcl | hydgrp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 108D | 1520507 | Manita | 85 | Yes | No | Well drained | 7 | 20 | Paralithic bedrock | 132 | 33 | Moderately slow | 4e | 3e | C |
| 108D | 1520507 | Vannoy | 8 | No | No | Well drained | 12 | 20 | Paralithic bedrock | 81 | 30 | Moderately slow | 4e | 4e | C |
| 108D | 1520507 | Selmac | 7 | No | No | Moderately well drained | 7 | 15 | None |   | 34 | Very slow | 3e | 3e | C |
| 113G | 1520729 | McMullin | 60 | Yes | No | Well drained | 35 | 60 | Lithic bedrock | 33 | 24 | Moderate | 7e | 7e | D |
| 113G | 1520729 | Rock outcrop | 25 | Yes | No |   | 35 | 60 | Lithic bedrock | 0 |   |   | 8 | 8 | D |
| 113G | 1520729 | Medco | 10 | No | No | Moderately well drained | 35 | 50 | Paralithic bedrock | 79 | 46 | Very slow | 7e | 7e | D |
| 113G | 1520729 | Other | 5 | No | Unranked |   |   |   |   |   |   |   |   |   |   |
| 127A | 1520433 | Medford | 85 | Yes | No | Moderately well drained | 0 | 3 | None |   | 36 | Moderately slow | 2w | 2w | C |
| 127A | 1520433 | Cove | 8 | No | Yes | Poorly drained | 0 | 3 | None |   | 52 | Very slow | 4w | 4w | D |
| 127A | 1520433 | Central Point | 7 | No | No | Well drained | 0 | 3 | None |   | 15 | Moderately rapid | 3s | 2s | B |
| 147D | 1520470 | Ruch | 85 | Yes | No | Well drained | 7 | 20 | None |   | 26 | Moderate | 4e | 3e | B |
| 147D | 1520470 | Manita | 8 | No | No | Well drained | 7 | 20 | Paralithic bedrock | 132 | 33 | Moderately slow | 4e | 3e | C |
| 147D | 1520470 | Vannoy | 7 | No | No | Well drained | 12 | 20 | Paralithic bedrock | 81 | 30 | Moderately slow | 4e | 4e | C |
| 17E | 1520692 | Brader | 50 | Yes | No | Well drained | 15 | 40 | Paralithic bedrock | 36 | 24 | Moderate | 6e | 6e | D |
| 17E | 1520692 | Debenger | 30 | Yes | No | Well drained | 15 | 40 | Paralithic bedrock | 79 | 27 | Moderate | 6e | 6e | C |
| 17E | 1520692 | Carney | 12 | No | No | Moderately well drained | 15 | 35 | Paralithic bedrock | 86 | 54 | Very slow | 6e | 6e | D |
| 17E | 1520692 | Rock outcrop | 8 | No | No |   | 15 | 40 | Lithic bedrock | 0 |   |   | 8 | 8 | D |
| 196E | 1520766 | Vannoy | 75 | Yes | No | Well drained | 12 | 35 | Paralithic bedrock | 81 | 30 | Moderately slow | 6e | 6e | C |
| 196E | 1520766 | Voorhies | 12 | No | No | Well drained | 12 | 35 | Paralithic bedrock | 84 | 31 | Moderately slow | 6e | 6e | C |
| 196E | 1520766 | McMullin | 8 | No | No | Well drained | 12 | 35 | Lithic bedrock | 36 | 25 | Moderate | 7e | 7e | D |
| 196E | 1520766 | Other | 5 | No | Unranked |   |   |   |   |   |   |   |   |   |   |
| 19A | 1520248 | Camas | 80 | Yes | No | Excessively drained | 0 | 3 | None |   | 8 | Rapid | 4w | 4w | A |
| 19A | 1520248 | Riverwash | 12 | No | Yes |   | 0 | 3 | None |   | 2 | Very rapid | 8w | 8w | A |
| 19A | 1520248 | Newberg | 8 | No | No | Somewhat excessively drained | 0 | 3 | None |   | 11 | Moderately rapid | 2w | 2w | A |
| 26G | 1520803 | Caris | 50 | Yes | No | Well drained | 50 | 75 | Lithic bedrock | 76 | 24 | Moderate | 7e | 7e | C |
| 26G | 1520803 | Offenbacher | 35 | Yes | No | Well drained | 50 | 75 | Paralithic bedrock | 81 | 23 | Moderate | 7e | 7e | C |
| 26G | 1520803 | Rock outcrop | 8 | No | No |   | 50 | 75 | Lithic bedrock | 0 |   |   | 8 | 8 | D |
| 26G | 1520803 | Other | 7 | No | Unranked |   |   |   |   |   |   |   |   |   |   |
| 27D | 1520618 | Carney | 85 | Yes | No | Moderately well drained | 5 | 20 | Paralithic bedrock | 89 | 54 | Very slow | 4e | 4e | D |
| 27D | 1520618 | Brader | 7 | No | No | Well drained | 5 | 20 | Paralithic bedrock | 38 | 24 | Moderate | 6e | 6e | D |
| 27D | 1520618 | Cove | 5 | No | Yes | Poorly drained | 5 | 8 | None |   | 52 | Very slow | 4w | 4w | D |
| 27D | 1520618 | Other | 3 | No | Unranked |   |   |   |   |   |   |   |   |   |   |
| 28E | 1520655 | Carney, cobbly | 80 | Yes | No | Moderately well drained | 20 | 35 | Paralithic bedrock | 86 | 52 | Very slow | 6e | 6e | D |
| 28E | 1520655 | McMullin | 12 | No | No | Well drained | 20 | 35 | Lithic bedrock | 36 | 25 | Moderate | 6e | 6e | D |
| 28E | 1520655 | Other | 8 | No | Unranked |   |   |   |   |   |   |   |   |   |   |
| 31A | 1520396 | Central Point | 85 | Yes | No | Well drained | 0 | 3 | None |   | 15 | Moderately rapid | 3s | 2s | B |
| 31A | 1520396 | Medford | 9 | No | No | Moderately well drained | 0 | 3 | None |   | 36 | Moderately slow | 2w | 2w | C |
| 31A | 1520396 | Gregory | 6 | No | Yes | Poorly drained | 0 | 3 | None |   | 38 | Slow | 4w | 4w | D |
| 33A | 1520322 | Cove | 85 | Yes | Yes | Poorly drained | 0 | 3 | None |   | 52 | Very slow | 4w | 4w | D |
| 33A | 1520322 | Cove, seasonally ponded | 10 | No | Yes | Very poorly drained | 0 | 2 | None |   | 55 | Very slow | 5w | 5w | D |
| 33A | 1520322 | Evans | 5 | No | No | Well drained | 0 | 3 | None |   | 17 | Moderate | 2w | 2w | B |
| 44C | 1520544 | Debenger | 50 | Yes | No | Well drained | 1 | 15 | Paralithic bedrock | 84 | 27 | Moderate | 4e | 4e | C |
| 44C | 1520544 | Brader | 35 | Yes | No | Well drained | 1 | 15 | Paralithic bedrock | 38 | 24 | Moderate | 6e | 6e | D |
| 44C | 1520544 | Carney | 9 | No | No | Moderately well drained | 5 | 15 | Paralithic bedrock | 91 | 54 | Very slow | 4e | 4e | D |
| 44C | 1520544 | Langellain | 6 | No | No | Moderately well drained | 1 | 15 | Paralithic bedrock | 79 | 42 | Very slow | 4w | 4w | D |
| 55A | 1520285 | Evans | 85 | Yes | No | Well drained | 0 | 3 | None |   | 17 | Moderate | 2w | 2w | B |
| 55A | 1520285 | Newberg | 9 | No | No | Somewhat excessively drained | 0 | 3 | None |   | 11 | Moderately rapid | 2w | 2w | A |
| 55A | 1520285 | Cove | 6 | No | Yes | Poorly drained | 0 | 3 | None |   | 52 | Very slow | 4w | 4w | D |
| 6B | 1520581 | Agate | 55 | Yes | No | Well drained | 0 | 5 | Duripan | 66 | 22 | Moderately slow | 6s | 4s | C |
| 6B | 1520581 | Winlo | 35 | Yes | Yes | Somewhat poorly drained | 0 | 3 | Duripan | 28 | 27 | Slow | 6w | 6w | D |
| 6B | 1520581 | Padigan | 6 | No | Yes | Poorly drained | 0 | 3 | None |   | 48 | Very slow | 4w | 4w | D |
| 6B | 1520581 | Other | 4 | No | Unranked |   |   |   |   |   |   |   |   |   |   |
| 97A | 1520359 | Kubli | 80 | Yes | No | Somewhat poorly drained | 0 | 3 | None |   | 24 | Very slow | 3w | 3w | D |
| 97A | 1520359 | Gregory | 10 | No | Yes | Poorly drained | 0 | 3 | None |   | 38 | Slow | 4w | 4w | D |
| 97A | 1520359 | Central Point | 10 | No | No | Well drained | 0 | 3 | None |   | 15 | Moderately rapid | 3s | 2s | B |
| W | 1520211 | Water | 100 | Yes | Unranked |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

## stocking\_planning\_sheet\_rev2025-01.docx

[Open the file](inputs/stocking_planning_sheet_rev2025-01.docx) · Word document, 37 KB

#### Stocking and feed planning sheet

Dry Creek Land & Range Management. Foothill cow-calf ranches, Bear Creek and Little Butte Creek valleys. Revised January 2025. Use these figures unless the file has measured numbers for the ranch.

##### Dry range

Start from normal-year range production in the soil survey, in lb per acre air-dry. For a map unit with more than one component, weight by component percent. Rock and unlisted components count as zero.

Harvest efficiency is 25 percent. One AUM is 915 lb.

Reduce for slope by the acres in each slope class, not by the average slope of the pasture:

| Slope                 | Usable share |
|-----------------------|--------------|
| 0 to 10 percent       | 100 percent  |
| over 10 to 30 percent | 70 percent   |
| over 30 to 60 percent | 40 percent   |
| over 60 percent       | 0            |

Then reduce for distance to working stock water, straight line:

| Distance          | Usable share |
|-------------------|--------------|
| up to 1 mile      | 100 percent  |
| over 1 to 2 miles | 50 percent   |
| over 2 miles      | 0            |

Count dry range pastures only. Do not count yards, fenced creek strips or irrigated fields. Ground coming out of irrigation or out of an idle lease counts as zero until a dryland stand is established, normally three years.

##### Herd needs

| Per pair, per year                               | Amount              | Where it comes from                                |
|--------------------------------------------------|---------------------|----------------------------------------------------|
| Spring and fall, 3.5 months                      | 4.2 AUM             | Dry range                                          |
| Summer, 4 months, and winter feeding, 4.5 months | 4.2 tons dry matter | Irrigated pasture and hay, including feeding waste |

Bulls and replacements are built into the per-pair figures. Both seasons have to balance. Hill feed is gone by mid June and does not carry into summer.

##### Residue check

Clip or photo-estimate residual dry matter (RDM) in October before the rains. Minimum 500 lb per acre on slopes to 30 percent, 700 lb per acre on steeper ground.

## water\_rights\_file.pdf

[Open the file](inputs/water_rights_file.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Patterson Ranch water right file, March 6, 2026
Page 1
Patterson Ranch water right file
Prepared by Graciela Wang, Dry Creek Land & Range Management, March 6, 2026. Abstracts of the recorded
documents. Copies of the originals are in the fire safe, drawer 3. Owner of record on all certificates: Patterson
Family Trust.
1. Certificates
Certificate 9417
Priority date
May 14, 1898
Source
Quail Creek, tributary to Antelope Creek
Point of diversion
Patterson Ditch headgate, 1,150 ft upstream of the east ranch line
Use and season
Irrigation, April 1 to October 31
Rate and duty
1/80 cubic foot per second per acre. 4.5 acre-feet per acre per season
Acres
152.0 acres, listed below
Unit
Field
Acres of record
F1
Home Meadow
42.0
F2
Long Field
36.0
F3
Slough Field
27.0
F4
Willow Field
24.0
F5
Flume Field
23.0
Total
152.0
Certificate 38806
Priority date
March 22, 1957
Source
Quail Creek, tributary to Antelope Creek
Point of diversion
Patterson Ditch headgate
Use and season
Irrigation, April 1 to October 31
Rate and duty
1/80 cubic foot per second per acre. 4.5 acre-feet per acre per season
Acres
F6 West Meadow 31.0, F7 Corral Field 18.0. Total 49.0 acres
Certificate 52214
Priority date
October 6, 1969
Source
Patterson Reservoir (off channel, filled from Quail Creek in winter), 52 acre-feet
Use and season
Supplemental irrigation, April 1 to October 31
Limits
Use under this right and the primary right together may not exceed 4.5 acre-feet per acre
Acres
F6 West Meadow 31.0, F1 Home Meadow 17.0 (west end). Total 48.0 acres
No transfers have been filed on any of the three. No orders of cancellation are on file.

--- page 2 of 2 ---
Patterson Ranch water right file, March 6, 2026
Page 2
2. Instream lease
Lease
IL-1874, approved by the Oregon Water Resources Department April 9, 2021
Lessor and lessee
Patterson Family Trust. Table Rocks Land Conservancy
Term
Irrigation seasons 2021 through 2025. Ended October 31, 2025
Rights leased
Certificate 9417, Willow Field (F4), 24.0 acres
Certificate 38806, Corral Field (F7), 18.0 acres
Reach
Quail Creek from the Patterson Ditch headgate to the mouth
Conditions
No irrigation of the leased acres under any right during the term
This is the only lease in the file. Renewal has been asked for and not answered.
3. Quail Creek regulation log
From the watermaster's notices to ditch users, compiled by G. Wang. The date is the first day that season a right
was shut off for a senior call downstream. Once off, rights stayed off through September unless noted.
Season
1957 right (Cert. 38806) off
1898 right (Cert. 9417)
2016
August 2
None
2017
August 14
None
2018
July 5
None
2019
July 29
None
2020
July 3
None
2021
June 11
August 23: users rotated at about 60 percent of rate to
September 20
2022
July 9
None
2023
July 17
None
2024
July 12
None
2025
June 30
None
4. Notes to file
The reservoir usually empties onto West Meadow in the three to four weeks after the 1957 right goes off. It has
not been used on Home Meadow since the wheel line went in.
2019 appraisal, page 14: "Water rights: 249 acres irrigated." No breakdown given.
```
