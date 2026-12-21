# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Brochure\_Map\_Standard.pdf

[Open the file](inputs/Brochure_Map_Standard.pdf) · PDF, 152 KB

```
--- page 1 of 2 ---
Elkhorn Valley Farm & Land Company, Omaha, Nebraska
Page 1
Sale Brochure Maps and Soils Tables
GIS and Mapping standard, revised January 12, 2026. Questions to Bernice McCoy.
1. Which acres to use
Figure
Source
Surveyed acres
The surveyor's figure, as on the listing sheet. Print to 0.01. Never replace it with a GIS
measurement.
Cropland acres
FSA common land units with class code 2, clipped to the sale tract. CRP ground is cropland
and counts here.
CRP acres
The part of the cropland under a CRP contract, shown as an "of which" figure.
Non-cropland acres
Surveyed acres less cropland acres. Takes in road, creek, timber, pasture and yard.
Soil acres
SSURGO map units clipped to the cropland of the tract.
Measure all GIS acres in NAD83 / Nebraska State Plane, US survey feet (EPSG 26852), at 43,560 square feet to the
acre. Measure the clipped shapes. The CALCACRES field is for the whole FSA field and is no use once a tract line
cuts through it.
Carry full precision through the work and round only for print: acres to 0.1, percentages to 0.1. Totals come from
the unrounded figures, so a printed column may miss its total by 0.1 or 0.2. Leave it that way.
2. Soils table
One table per tract, largest acreage first, one row for each map unit:
Symbol
Soil description
Acres
% of cropland
Class
NCCPI
MUSYM
Full map unit name
0.1
0.1
Non-irrigated
capability class and
subclass, such as 3e
Whole number, 0 to
100
The bottom row gives total cropland acres and the acre-weighted average NCCPI to one decimal. Work the average
from the unrounded acres and the three-decimal index (nccpi3all) in the county map unit file, times 100.
A map unit that would print as 0.0 acres is left off the printed table and the map labels. It stays in the total, the
average and the GIS layer.
3. Map sheets
Letter size, landscape, vector PDF, half-inch margins. White background with no imagery, because photos print
muddy behind the soil colors.
Tract map. The whole farm on one sheet:
• Tract lines in red, with the tract number and surveyed acres on each tract
• FSA field lines, field numbers and cropland shading, with CRP hatched
• Any excepted acreage, marked "Not included"
• Roads and streams with their names, section lines and section numbers
• A small table of surveyed, cropland, CRP and non-cropland acres by tract, with a total row
Soils map. One sheet per tract, with its soils table on the same sheet:
• Soils shown on the cropland only, with other ground in the tract left light gray
• One color for each map unit, the same on every sheet of the sale

--- page 2 of 2 ---
Elkhorn Valley Farm & Land Company, Omaha, Nebraska
Page 2
• Map unit symbol on each soil area large enough to hold it
• Tract line in red, and the roads and streams around it
Every sheet carries the logo, sale name and number, tract and legal description, county and state, auction date,
legend, north arrow, scale bar and written scale at a round number of feet to the inch, sheet number, map date, and
this note:
"Maps are for general reference and are not a survey. Surveyed acres are from the boundary survey. Cropland and
soil acres are approximate. Sources: USDA Farm Service Agency common land units, 2026; USDA NRCS SSURGO,
Burt County, September 2025." (Change the county and dates to suit the sale.)
4. Tables workbook
Excel, for Marketing and the listing agent. The first sheet, Summary, has a row for each tract and a whole-farm row:
surveyed acres, cropland acres, CRP acres, non-cropland acres and average NCCPI. After it comes one sheet per
tract with the soils table as printed.
5. GIS layer for the sale library
GeoPackage in EPSG 26852, one polygon layer of cropland soils split by tract and CRP, with one record for each
combination of tract, map unit and CRP status (multipart is fine).
Field
Type
Content
SALE_NO
Text
Sale number
TRACT
Integer
Sale tract number
MUSYM
Text
Map unit symbol
MUNAME
Text
Map unit name
CAPCLASS
Text
Non-irrigated class and subclass
NCCPI
Real
Index, 0 to 1, three decimals
CRP
Text
Y or N
ACRES
Real
Measured acres, three decimals
6. File names
Seller surname, sale number, then maps, tables or soils: for example Harms_25-112_maps.pdf,
Harms_25-112_tables.xlsx, Harms_25-112_soils.gpkg.
```

## EVFL\_logo.png

[Open the file](inputs/EVFL_logo.png) · picture, 90 KB

Picture, 1363 x 420 pixels (90 KB).

## Fuller\_26-041.gpkg

[Open the file](inputs/Fuller_26-041.gpkg) · map data, 124 KB

**Table: sale\_tracts** (3 rows)

| fid | geom | SALE\_NO | TRACT | LEGAL | SURV\_AC |
|---|---|---|---|---|---|
| 1 | (binary) | 26-041 | 1 | NW1/4 Sec 8-T21N-R9E | 160.3 |
| 2 | (binary) | 26-041 | 2 | W1/2 NE1/4 Sec 8-T21N-R9E | 80.18 |
| 3 | (binary) | 26-041 | 3 | E1/2 NE1/4 Sec 8-T21N-R9E, exc. surveyed acreage | 74.07 |

**Table: excepted\_acreage** (1 rows)

| fid | geom | SALE\_NO | NOTE | SURV\_AC |
|---|---|---|---|---|
| 1 | (binary) | 26-041 | Not included in sale | 6.08 |

**Table: fsa\_clu** (11 rows)

| fid | geom | STATECD | COUNTYCD | FARMNBR | TRACTNBR | CLUNBR | CLUCLSCD | HELTYPECD | CRPCONTR | CALCACRES | COMMENTS |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | 31 | 021 | 3318 | 1207 | 1 | 2 | HEL |   | 51.13 | DRY CORN/SB |
| 2 | (binary) | 31 | 021 | 3318 | 1207 | 2 | 2 | HEL |   | 77.85 | DRY CORN/SB |
| 3 | (binary) | 31 | 021 | 3318 | 1207 | 3 | 2 | HEL |   | 88.38 | DRY CORN/SB |
| 4 | (binary) | 31 | 021 | 3318 | 1207 | 4 | 2 | NHEL |   | 33.35 | DRY CORN/SB |
| 5 | (binary) | 31 | 021 | 3318 | 1207 | 5 | 2 | HEL |   | 18.16 | DRY CORN/SB |
| 6 | (binary) | 31 | 021 | 3318 | 1207 | 6 | 2 | HEL | 11482B | 8.8 | CP21 EXP 9/30/2031 |
| 7 | (binary) | 31 | 021 | 3318 | 1207 | 7 | 2 | HEL | 11482B | 8.45 | CP21 EXP 9/30/2031 |
| 8 | (binary) | 31 | 021 | 3318 | 1207 | 8 | 4 |   |   | 13.73 | CREEK/TIMBER |
| 9 | (binary) | 31 | 021 | 3318 | 1207 | 9 | 3 |   |   | 8.43 | PASTURE |
| 10 | (binary) | 31 | 021 | 3318 | 1207 | 10 | 10 |   |   | 4.41 | FARMSTEAD |
| 11 | (binary) | 31 | 021 | 3318 | 1207 | 11 | 5 |   |   | 1.11 | POND |

**Table: ssurgo\_mupoly** (38 rows)

| fid | geom | AREASYMBOL | SPATIALVER | MUSYM | MUKEY |
|---|---|---|---|---|---|
| 1 | (binary) | NE021 | 7 | 6778 | 2725233 |
| 2 | (binary) | NE021 | 7 | 7234 | 2725492 |
| 3 | (binary) | NE021 | 7 | 7234 | 2725492 |
| 4 | (binary) | NE021 | 7 | 6813 | 2725307 |
| 5 | (binary) | NE021 | 7 | 7050 | 2725381 |
| 6 | (binary) | NE021 | 7 | 6767 | 2725196 |
| 7 | (binary) | NE021 | 7 | 6603 | 2725048 |
| 8 | (binary) | NE021 | 7 | 6778 | 2725233 |
| 9 | (binary) | NE021 | 7 | 6603 | 2725048 |
| 10 | (binary) | NE021 | 7 | 6813 | 2725307 |
| 11 | (binary) | NE021 | 7 | 6811 | 2725270 |
| 12 | (binary) | NE021 | 7 | 7234 | 2725492 |
| 13 | (binary) | NE021 | 7 | 6767 | 2725196 |
| 14 | (binary) | NE021 | 7 | 6813 | 2725307 |
| 15 | (binary) | NE021 | 7 | 6778 | 2725233 |

… (23 more rows in the original file)

**Table: roads** (3 rows)

| fid | geom | NAME | SURFACE | OWNER |
|---|---|---|---|---|
| 1 | (binary) | County Road K | Gravel | County |
| 2 | (binary) | County Road 19 | Gravel | County |
| 3 | (binary) | Farmstead lane | Gravel | Private |

**Table: streams** (4 rows)

| fid | geom | NAME | TYPE |
|---|---|---|---|
| 1 | (binary) | Elm Creek | Perennial |
| 2 | (binary) |   | Intermittent |
| 3 | (binary) |   | Intermittent |
| 4 | (binary) |   | Intermittent |

**Table: plss\_sections** (9 rows)

| fid | geom | SECTION | TWP\_N | RNG\_E |
|---|---|---|---|---|
| 1 | (binary) | 5 | 21 | 9 |
| 2 | (binary) | 4 | 21 | 9 |
| 3 | (binary) | 6 | 21 | 9 |
| 4 | (binary) | 7 | 21 | 9 |
| 5 | (binary) | 8 | 21 | 9 |
| 6 | (binary) | 9 | 21 | 9 |
| 7 | (binary) | 18 | 21 | 9 |
| 8 | (binary) | 17 | 21 | 9 |
| 9 | (binary) | 16 | 21 | 9 |

## Listing\_Sheet\_26-041.docx

[Open the file](inputs/Listing_Sheet_26-041.docx) · Word document, 125 KB

(picture)

**Listing Sheet: Sale 26-041**

| **Sale name**     | Nancy Fuller Trust Farm                                                                                        |
|-------------------|----------------------------------------------------------------------------------------------------------------|
| **Seller**        | Nancy Fuller Trust, Regina Rice, Trustee                                                                       |
| **Location**      | Burt County, Nebraska, about 3 miles northwest of Craig. Southwest corner of County Road K and County Road 19. |
| **Sale type**     | Public auction, three tracts, offered individually. Tracts will not be combined.                               |
| **Auction**       | Thursday, June 11, 2026, 10:00 a.m., Craig Community Hall, Craig, NE                                           |
| **Listing agent** | Hector Lane, Farm Manager and Real Estate Sales, Omaha office                                                  |
| **Marketing**     | Crystal Richards                                                                                               |
| **Prepared**      | April 14, 2026                                                                                                 |

**Tracts**

| **Tract** | **Legal description (Burt County, Nebraska)**                               | **Surveyed acres** | **2025 taxes** |
|-----------|-----------------------------------------------------------------------------|--------------------|----------------|
| 1         | NW¼ of Section 8, T21N, R9E of the 6th P.M.                                 | 160.30             | \$10,981.44    |
| 2         | W½ NE¼ of Section 8, T21N, R9E of the 6th P.M.                              | 80.18              | \$5,398.62     |
| 3         | E½ NE¼ of Section 8, T21N, R9E of the 6th P.M., except the surveyed acreage | 74.07              | \$5,061.18     |
| Total     |                                                                             | 314.55             | \$21,441.24    |

Surveyed acres are from the boundary survey by Mason Lawrence, RLS, completed April 2, 2026, and include road right-of-way to the section line.

The farmstead (6.08 acres, house, shop and bins at the north end of the E½ NE¼) stays with the family and is not part of the sale. The survey line for the acreage runs a little outside the old yard fence and takes in a strip of Field 4.

**FSA information**

| **Item** | **Farm 3318, Tract 1207**                                                                   |
|----------|---------------------------------------------------------------------------------------------|
| Farmland | 313.80 acres                                                                                |
| Cropland | 286.12 acres                                                                                |
| CRP      | 17.25 acres, CP21 filter strip along Elm Creek, contract 11482B, expires September 30, 2031 |
| HEL      | Fields 1, 2, 3, 5, 6 and 7. Conservation system is being actively applied.                  |
| Wetlands | No determination on file                                                                    |

FSA figures are for the whole farm, including the farmstead acreage. FSA will split the records by tract after closing. Field 3 crosses the line between Tracts 2 and 3, and buyers will set their own field line there.

**Terms and possession**

- Ten percent down on sale day, balance at closing on or before July 16, 2026.

- Farm is leased on crop share for 2026. The tenant, Arjun Johnston, will harvest the 2026 crop. Full possession March 1, 2027.

- Buyer takes over the CRP contract on the acres in the tract purchased. The October 2026 payment stays with the seller.

- All cropland is dryland. No registered wells.

- Mineral rights owned by the seller pass to the buyer.

**Brochure pages**

| **Page** | **Content**                                   | **From**    |
|----------|-----------------------------------------------|-------------|
| 1        | Cover, photo and sale details                 | Marketing   |
| 2        | Terms and farm information                    | Hector Lane |
| 3        | Tract map                                     | GIS         |
| 4 to 6   | Soils map and soils table, one page per tract | GIS         |
| 7        | Photos                                        | Marketing   |
| 8        | Location map and contact                      | Marketing   |

## NE021\_mapunits.csv

[Open the file](inputs/NE021_mapunits.csv) · CSV table, 2 KB

| areasymbol | musym | mukey | muname | mukind | slope\_r | drclassdcd | nirrcapcl | nirrcapscl | irrcapcl | nccpi3all |
|---|---|---|---|---|---|---|---|---|---|---|
| NE021 | 6545 | 2725011 | Steinauer clay loam, 17 to 30 percent slopes | Consociation | 22 | Well drained | 6 | e |   | 0.298 |
| NE021 | 6603 | 2725048 | Alcester silty clay loam, 2 to 6 percent slopes | Consociation | 4 | Well drained | 2 | e |   | 0.852 |
| NE021 | 6628 | 2725085 | Belfore silty clay loam, 0 to 2 percent slopes | Consociation | 1 | Well drained | 1 |   |   | 0.748 |
| NE021 | 6681 | 2725122 | Crofton silt loam, 11 to 17 percent slopes, eroded | Consociation | 14 | Well drained | 4 | e |   | 0.489 |
| NE021 | 6756 | 2725159 | Nora silt loam, 2 to 6 percent slopes | Consociation | 4 | Well drained | 2 | e |   | 0.722 |
| NE021 | 6767 | 2725196 | Nora silty clay loam, 6 to 11 percent slopes, eroded | Consociation | 9 | Well drained | 3 | e |   | 0.627 |
| NE021 | 6778 | 2725233 | Nora-Crofton complex, 11 to 17 percent slopes, eroded | Complex | 14 | Well drained | 4 | e |   | 0.513 |
| NE021 | 6811 | 2725270 | Moody silty clay loam, 2 to 6 percent slopes | Consociation | 4 | Well drained | 2 | e |   | 0.736 |
| NE021 | 6813 | 2725307 | Moody silty clay loam, 6 to 11 percent slopes, eroded | Consociation | 8 | Well drained | 3 | e |   | 0.664 |
| NE021 | 6859 | 2725344 | Crofton-Nora complex, 17 to 30 percent slopes, eroded | Complex | 22 | Well drained | 6 | e |   | 0.316 |
| NE021 | 7050 | 2725381 | Kennebec silt loam, occasionally flooded | Consociation | 1 | Moderately well drained | 2 | w |   | 0.889 |
| NE021 | 7099 | 2725418 | Zook silty clay loam, occasionally flooded | Consociation | 1 | Poorly drained | 2 | w |   | 0.764 |
| NE021 | 7231 | 2725455 | Judson silt loam, 0 to 2 percent slopes | Consociation | 1 | Well drained | 1 |   |   | 0.893 |
| NE021 | 7234 | 2725492 | Judson silt loam, 2 to 6 percent slopes | Consociation | 4 | Well drained | 2 | e |   | 0.876 |
| NE021 | 7750 | 2725529 | Nodaway silt loam, occasionally flooded | Consociation | 1 | Moderately well drained | 2 | w |   | 0.858 |
| NE021 | 7867 | 2725566 | Nodaway silt loam, channeled, frequently flooded | Consociation | 1 | Moderately well drained | 6 | w |   | 0.342 |
| NE021 | 9971 | 2725603 | Arents, earthen dam | Consociation |   |   |   |   |   |   |
| NE021 | 9986 | 2725640 | Miscellaneous water, sewage lagoon | Miscellaneous area |   |   |   |   |   |   |
| NE021 | W | 2725677 | Water | Miscellaneous area |   |   | 8 | w |   |   |
