# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AS-14\_Rootworm\_zoning\_standard.pdf

[Open the file](inputs/AS-14_Rootworm_zoning_standard.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
AS-14 Rev. 4  Corn rootworm: zoning at-plant insecticide
Page 1
Split Rock Milk Producers Cooperative
Agronomy Services, Burlington, Vermont
Standard AS-14, Rev. 4
In force 12 January 2026
Corn rootworm: zoning at-plant insecticide
Approved by R. Dixon, Manager. Agronomic review by P. Salazar, CCA. This standard sets how last season's trap
counts, root digs and flights become this season's planter prescription.
1. Fields that can be treated
A field is open to treatment only if it was in corn last year, will be in corn this year, and is going to a hybrid with no
rootworm trait. Rootworm eggs are laid in corn, so a field coming out of hay or alfalfa, or going into it, gets none. A
two-protein rootworm hybrid gets none unless a root dig in that field averaged 1.0 or more last year.
2. Trap value
Add western and northern beetles. Divide by the days that trap was out to get beetles per trap per day. Do this for
each week. The trap value is the highest single week. Skip a week with no count. Do not average weeks and do not
fill in a lost one.
3. Surface and threshold
Interpolate trap values one field at a time, using all the traps in that field and none from its neighbors: inverse
distance weighting, power 2, 5-meter cells, no search limit. Ground at 2.0 beetles per trap per day or more is
treated.
4. Lodging
A lodged area counts as rootworm damage when a root dig inside it averages 0.5 or more on the 0-3 node-injury
scale. Where it counts, treat the lodged area plus one planter pass (30 ft) all round, kept inside the field, whatever
the traps say. Other lodging is mapped but does not change the zone.
5. Clean-up
Join the trap zone and the lodging zone. Drop any treated piece under 1.0 acre. Fill any untreated piece under 1.0
acre. Then smooth the stair-steps so the operator sees a clean line. Smoothing must not move a field's treated
acres by more than 2 percent.
6. Setbacks
Take setbacks out last, after clean-up. No insecticide within 100 ft of a mapped stream line or a drilled well. This
distance has been checked against the product label and Vermont rules and is as wide as either or wider. The
planter keeps planting through the setback with the insecticide meters off.
7. Product, rate and order
Force 3G (tefluthrin 3 percent granule), in furrow, at 4.5 oz of product per 1,000 ft of row. Restricted use. One
rate wherever a zone is treated and zero everywhere else. Convert to pounds per acre for the row spacing in the
crop plan. Order the treated pounds for the whole farm plus 5 percent, rounded up to full 50-lb bags.

--- page 2 of 2 ---
AS-14 Rev. 4  Corn rootworm: zoning at-plant insecticide
Page 2
8. Prescription file
Shapefile, polygon, WGS84 latitude and longitude. One shapefile per treated field. Polygons cover the whole field
to the boundary, treated and untreated, with no gaps or overlaps. The planter display reads a missing area as an
error, so zero ground needs its own polygon. Measure acres in UTM zone 18N, not in degrees.
Column
Type
Content
FIELD_ID
Text 8
As in the boundary layer
ZONE
Text 8
TREAT or ZERO
RATE_LBAC
Number 6.2
Pounds of product per acre; 0.00 in ZERO
ACRES
Number 8.2
Acres of that polygon
File name: member farm, field, CRW and year, for example Hall_H-99_CRW_2026.shp.
9. Field sheet
One landscape letter page per treated field, readable when printed and carried in the cab. Show the boundary, the
treated zone, setbacks, trap sites with their trap values, lodging marked as rootworm or not, streams, wells and
roads nearby, north arrow and scale bar in feet. State field name and number, total acres, treated acres, rate in
pounds per acre, pounds needed, and target planting date.
```

## Hall\_CRW\_scouting\_2025.xlsx

[Open the file](inputs/Hall_CRW_scouting_2025.xlsx) · Excel workbook, 17 KB

**Sheet: Trap sites**

| Hall Farm SR-0417: corn rootworm trap sites 2025 |   |   |   |
|---|---|---|---|
| Unbaited yellow sticky traps at ear height. Handheld GPS, sub-meter, WGS84. Scout: N. Whitfield |   |   |   |
| No traps in H-06 (alfalfa in 2025) |   |   |   |
| Trap | Field | Latitude | Longitude |
| 01-1 | H-01 | 44.1456 | -73.3497 |
| 01-2 | H-01 | 44.1452 | -73.3479 |
| 01-3 | H-01 | 44.1451 | -73.3458 |
| 01-4 | H-01 | 44.1465 | -73.3493 |
| 01-5 | H-01 | 44.1463 | -73.3475 |
| 01-6 | H-01 | 44.1462 | -73.3454 |
| 01-7 | H-01 | 44.1476 | -73.3492 |
| 01-8 | H-01 | 44.1474 | -73.3474 |
| 01-9 | H-01 | 44.147 | -73.3453 |
| 02-1 | H-02 | 44.1443 | -73.3499 |
| 02-2 | H-02 | 44.1441 | -73.3481 |
| 02-3 | H-02 | 44.1439 | -73.3459 |
| 02-4 | H-02 | 44.1432 | -73.3501 |
| 02-5 | H-02 | 44.143 | -73.3481 |
| 02-6 | H-02 | 44.1427 | -73.3462 |
| 02-7 | H-02 | 44.1423 | -73.3492 |
| 02-8 | H-02 | 44.1421 | -73.3472 |
| 03-1 | H-03 | 44.1445 | -73.3517 |
| 03-2 | H-03 | 44.1446 | -73.3534 |
| 03-3 | H-03 | 44.1449 | -73.3552 |
| 03-4 | H-03 | 44.1436 | -73.3522 |
| 03-5 | H-03 | 44.1437 | -73.3539 |
| 03-6 | H-03 | 44.1438 | -73.3556 |
| 03-7 | H-03 | 44.1427 | -73.3529 |
| 03-8 | H-03 | 44.143 | -73.3548 |
| 04-1 | H-04 | 44.1456 | -73.3513 |
| 04-2 | H-04 | 44.1459 | -73.353 |
| 04-3 | H-04 | 44.146 | -73.355 |
| 04-4 | H-04 | 44.1468 | -73.3513 |
| 04-5 | H-04 | 44.1469 | -73.3529 |
| 04-6 | H-04 | 44.1473 | -73.3548 |
| 04-7 | H-04 | 44.1479 | -73.351 |
| 04-8 | H-04 | 44.1481 | -73.3527 |
| 04-9 | H-04 | 44.1483 | -73.3546 |
| 05-1 | H-05 | 44.145 | -73.3437 |
| 05-2 | H-05 | 44.145 | -73.3422 |
| 05-3 | H-05 | 44.1465 | -73.3434 |
| 05-4 | H-05 | 44.1464 | -73.3419 |
| 07-1 | H-07 | 44.1436 | -73.3441 |
| 07-2 | H-07 | 44.1432 | -73.342 |
| 07-3 | H-07 | 44.1422 | -73.3441 |
| 07-4 | H-07 | 44.142 | -73.3419 |
| 08-1 | H-08 | 44.1412 | -73.3512 |
| 08-2 | H-08 | 44.141 | -73.3492 |
| 08-3 | H-08 | 44.1408 | -73.3468 |
| 08-4 | H-08 | 44.1401 | -73.351 |
| 08-5 | H-08 | 44.1399 | -73.3488 |
| 08-6 | H-08 | 44.1396 | -73.3468 |
| 08-7 | H-08 | 44.1393 | -73.35 |
| 08-8 | H-08 | 44.139 | -73.3476 |

**Sheet: Trap counts**

| Hall Farm SR-0417: sticky trap counts 2025 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Beetles per trap for the whole exposure. WCR = western, NCR = northern corn rootworm adults. Traps replaced at every check |   |   |   |   |   |   |   |
| Labor Day moved the fourth check to Tuesday 2 September |   |   |   |   |   |   |   |
| Week | Trap | Field | Set | Checked | WCR | NCR | Notes |
| 1 | 01-1 | H-01 | 2025-08-04 | 2025-08-11 | 2 | 0 |   |
| 1 | 01-2 | H-01 | 2025-08-04 | 2025-08-11 | 7 | 2 |   |
| 1 | 01-3 | H-01 | 2025-08-04 | 2025-08-11 | 8 | 2 |   |
| 1 | 01-4 | H-01 | 2025-08-04 | 2025-08-11 | 5 | 0 |   |
| 1 | 01-5 | H-01 | 2025-08-04 | 2025-08-11 | 18 | 2 |   |
| 1 | 01-6 | H-01 | 2025-08-04 | 2025-08-11 | 21 | 2 |   |
| 1 | 01-7 | H-01 | 2025-08-04 | 2025-08-11 | 4 | 0 |   |
| 1 | 01-8 | H-01 | 2025-08-04 | 2025-08-11 | 17 | 1 |   |
| 1 | 01-9 | H-01 | 2025-08-04 | 2025-08-11 | 17 | 4 |   |
| 1 | 02-1 | H-02 | 2025-08-04 | 2025-08-11 | 9 | 0 |   |
| 1 | 02-2 | H-02 | 2025-08-04 | 2025-08-11 | 5 | 1 |   |
| 1 | 02-3 | H-02 | 2025-08-04 | 2025-08-11 | 3 | 0 |   |
| 1 | 02-4 | H-02 | 2025-08-04 | 2025-08-11 | 3 | 1 |   |
| 1 | 02-5 | H-02 | 2025-08-04 | 2025-08-11 | 1 | 1 |   |
| 1 | 02-6 | H-02 | 2025-08-04 | 2025-08-11 | 3 | 1 |   |
| 1 | 02-7 | H-02 | 2025-08-04 | 2025-08-11 | 1 | 0 |   |
| 1 | 02-8 | H-02 | 2025-08-04 | 2025-08-11 | 1 | 0 |   |
| 1 | 03-1 | H-03 | 2025-08-04 | 2025-08-11 | 10 | 1 |   |
| 1 | 03-2 | H-03 | 2025-08-04 | 2025-08-11 | 4 | 0 |   |
| 1 | 03-3 | H-03 | 2025-08-04 | 2025-08-11 | 3 | 0 |   |
| 1 | 03-4 | H-03 | 2025-08-04 | 2025-08-11 | 5 | 0 |   |
| 1 | 03-5 | H-03 | 2025-08-04 | 2025-08-11 | 6 | 0 |   |
| 1 | 03-6 | H-03 | 2025-08-04 | 2025-08-11 | 2 | 1 |   |
| 1 | 03-7 | H-03 | 2025-08-04 | 2025-08-11 | 2 | 1 |   |
| 1 | 03-8 | H-03 | 2025-08-04 | 2025-08-11 | 0 | 0 |   |
| 1 | 04-1 | H-04 | 2025-08-04 | 2025-08-11 | 3 | 0 |   |
| 1 | 04-2 | H-04 | 2025-08-04 | 2025-08-11 | 0 | 0 |   |
| 1 | 04-3 | H-04 | 2025-08-04 | 2025-08-11 | 2 | 0 |   |
| 1 | 04-4 | H-04 | 2025-08-04 | 2025-08-11 | 3 | 0 |   |
| 1 | 04-5 | H-04 | 2025-08-04 | 2025-08-11 | 4 | 0 |   |
| 1 | 04-6 | H-04 | 2025-08-04 | 2025-08-11 | 3 | 0 |   |
| 1 | 04-7 | H-04 | 2025-08-04 | 2025-08-11 | 2 | 1 |   |
| 1 | 04-8 | H-04 | 2025-08-04 | 2025-08-11 | 2 | 0 |   |
| 1 | 04-9 | H-04 | 2025-08-04 | 2025-08-11 | 0 | 0 |   |
| 1 | 05-1 | H-05 | 2025-08-04 | 2025-08-11 | 13 | 1 | Silks brown |
| 1 | 05-2 | H-05 | 2025-08-04 | 2025-08-11 | 8 | 1 |   |
| 1 | 05-3 | H-05 | 2025-08-04 | 2025-08-11 | 11 | 1 |   |
| 1 | 05-4 | H-05 | 2025-08-04 | 2025-08-11 | 8 | 0 |   |
| 1 | 07-1 | H-07 | 2025-08-04 | 2025-08-11 | 3 | 0 |   |
| 1 | 07-2 | H-07 | 2025-08-04 | 2025-08-11 | 2 | 0 |   |
| 1 | 07-3 | H-07 | 2025-08-04 | 2025-08-11 | 3 | 1 |   |
| 1 | 07-4 | H-07 | 2025-08-04 | 2025-08-11 | 1 | 0 |   |
| 1 | 08-1 | H-08 | 2025-08-04 | 2025-08-11 | 2 | 1 |   |
| 1 | 08-2 | H-08 | 2025-08-04 | 2025-08-11 | 2 | 1 |   |
| 1 | 08-3 | H-08 | 2025-08-04 | 2025-08-11 | 0 | 0 |   |
| 1 | 08-4 | H-08 | 2025-08-04 | 2025-08-11 | 1 | 0 |   |
| 1 | 08-5 | H-08 | 2025-08-04 | 2025-08-11 | 2 | 0 |   |
| 1 | 08-6 | H-08 | 2025-08-04 | 2025-08-11 | 0 | 0 |   |
| 1 | 08-7 | H-08 | 2025-08-04 | 2025-08-11 | 2 | 0 |   |
| 1 | 08-8 | H-08 | 2025-08-04 | 2025-08-11 | 2 | 0 |   |
| 2 | 01-1 | H-01 | 2025-08-11 | 2025-08-18 | 5 | 2 |   |
| 2 | 01-2 | H-01 | 2025-08-11 | 2025-08-18 | 11 | 1 |   |
| 2 | 01-3 | H-01 | 2025-08-11 | 2025-08-18 | 9 | 1 |   |
| 2 | 01-4 | H-01 | 2025-08-11 | 2025-08-18 | 6 | 1 |   |
| 2 | 01-5 | H-01 | 2025-08-11 | 2025-08-18 | 19 | 3 |   |
| 2 | 01-6 | H-01 | 2025-08-11 | 2025-08-18 | 27 | 3 | East side heavy, silks brown |

… (194 more rows in the original file)

**Sheet: Root digs**

| Hall Farm SR-0417: root digs 2025 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Five plants per site, washed and scored on the Iowa State 0-3 node-injury scale |   |   |   |   |   |   |   |   |   |   |
| Dig | Field | Date | Latitude | Longitude | Root 1 | Root 2 | Root 3 | Root 4 | Root 5 | Notes |
| RD-1 | H-01 | 2025-08-05 | 44.1465 | -73.3464 | 1.5 | 1 | 2 | 1.25 | 1 | In the goosenecked patch |
| RD-2 | H-01 | 2025-08-05 | 44.1459 | -73.3495 | 0.25 | 0.1 | 0.5 | 0.25 | 0.1 | West side, standing well |
| RD-3 | H-02 | 2025-08-05 | 44.1424 | -73.3505 | 0.05 | 0.1 | 0 | 0.1 | 0.05 | In the leaning patch. Full root mass, went over in the 26 July wind |
| RD-4 | H-02 | 2025-08-05 | 44.144 | -73.3472 | 0.25 | 0.5 | 0.25 | 0.1 | 0.25 | Standing |
| RD-5 | H-03 | 2025-08-05 | 44.1434 | -73.3552 | 0.75 | 1 | 0.5 | 1 | 0.75 | In the goosenecked patch, creek side |
| RD-6 | H-03 | 2025-08-05 | 44.1443 | -73.3535 | 0.1 | 0 | 0.05 | 0.1 | 0 | Standing |
| RD-7 | H-07 | 2025-08-06 | 44.1434 | -73.3438 | 0.05 | 0.1 | 0.1 | 0 | 0.05 | Standing |
| RD-8 | H-08 | 2025-08-06 | 44.1393 | -73.3475 | 0 | 0.05 | 0 | 0.1 | 0 | In the flat patch. Roots clean, 26 July wind |
| RD-9 | H-08 | 2025-08-06 | 44.1409 | -73.3492 | 0.1 | 0.05 | 0 | 0.1 | 0 | Standing |

## Hall\_GIS\_layers.zip

[Open the file](inputs/Hall_GIS_layers.zip) · ZIP archive, 7 KB

```
Field_Boundaries.cpg  (10 bytes)
Field_Boundaries.dbf  (938 bytes)
Field_Boundaries.prj  (145 bytes)
Field_Boundaries.shp  (1,364 bytes)
Field_Boundaries.shx  (164 bytes)
Layer_List.txt  (531 bytes)
Roads_Lanes.cpg  (10 bytes)
Roads_Lanes.dbf  (164 bytes)
Roads_Lanes.prj  (145 bytes)
Roads_Lanes.shp  (324 bytes)
Roads_Lanes.shx  (116 bytes)
Streams.cpg  (10 bytes)
Streams.dbf  (191 bytes)
Streams.prj  (145 bytes)
Streams.shp  (396 bytes)
Streams.shx  (108 bytes)
UAS_Lodging_2025.cpg  (10 bytes)
UAS_Lodging_2025.dbf  (610 bytes)
UAS_Lodging_2025.prj  (145 bytes)
UAS_Lodging_2025.shp  (2,052 bytes)
UAS_Lodging_2025.shx  (132 bytes)
Wells.cpg  (10 bytes)
Wells.dbf  (168 bytes)
Wells.prj  (145 bytes)
Wells.shp  (156 bytes)
Wells.shx  (116 bytes)
```

## Hall\_crop\_plan\_2026.xlsx

[Open the file](inputs/Hall_crop_plan_2026.xlsx) · Excel workbook, 8 KB

**Sheet: Rotation**

| Hall Farm SR-0417, Panton: rotation |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| P. Salazar with W. Hall, 24 February 2026 |   |   |   |   |   |   |   |
| CS = corn silage   ALF = alfalfa/grass   ALF-N = new alfalfa seeding   HAY = permanent grass hay |   |   |   |   |   |   |   |
| Field | Name | Acres | 2022 | 2023 | 2024 | 2025 | 2026 plan |
| H-01 | Home North | 41.8 | CS | CS | CS | CS | CS |
| H-02 | Home South | 36.3 | ALF | CS | CS | CS | CS |
| H-03 | Creek Piece | 29.4 | ALF | ALF | CS | CS | CS |
| H-04 | Town Line | 38.1 | HAY | HAY | HAY | CS | CS |
| H-05 | Knoll | 21.3 | CS | CS | CS | CS | ALF-N |
| H-06 | Goodrich | 31.5 | ALF-N | ALF | ALF | ALF | CS |
| H-07 | Barn Meadow | 23.8 | CS | CS | CS | CS | CS |
| H-08 | Lower Forty | 40.6 | ALF | ALF | CS | CS | CS |

**Sheet: 2025 corn**

| Hall Farm SR-0417: corn as planted 2025 |   |   |   |   |   |
|---|---|---|---|---|---|
| 50 percent silk dates from field visits |   |   |   |   |   |
| Field | Hybrid | RM (days) | Planted | 50% silk | Rootworm trait |
| H-01 | CSX 88-14 | 88 | 2025-05-06 | 2025-07-17 | None |
| H-02 | CSX 95-30 | 95 | 2025-05-20 | 2025-07-31 | None |
| H-03 | CSX 96-22 | 96 | 2025-05-22 | 2025-08-02 | None |
| H-04 | CSX 94-41 | 94 | 2025-06-07 | 2025-08-13 | None |
| H-05 | CSX 88-14 | 88 | 2025-05-08 | 2025-07-19 | None |
| H-07 | CSX 93-77 RW | 93 | 2025-05-14 | 2025-07-26 | Bt rootworm, 2 proteins |
| H-08 | CSX 95-30 | 95 | 2025-05-16 | 2025-07-29 | None |

**Sheet: 2026 corn**

| Hall Farm SR-0417: corn planting plan 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Custom planting by the cooperative, E. Baker. Dates are targets |   |   |   |   |   |   |
| Field | Hybrid | RM (days) | Rootworm trait | Planter | Target date | Seeds/ac |
| H-01 | CSX 92-18 | 92 | None | 12-row, 30 in | 2026-05-05 | 32000 |
| H-02 | CSX 95-30 | 95 | None | 12-row, 30 in | 2026-05-08 | 32000 |
| H-03 | CSX 95-30 | 95 | None | 12-row, 30 in | 2026-05-14 | 31000 |
| H-04 | CSX 94-41 | 94 | None | 12-row, 30 in | 2026-05-12 | 32000 |
| H-06 | CSX 92-18 | 92 | None | 12-row, 30 in | 2026-05-20 | 32000 |
| H-07 | CSX 93-77 RW | 93 | Bt rootworm, 2 proteins | 12-row, 30 in | 2026-05-09 | 32000 |
| H-08 | CSX 95-30 | 95 | None | 12-row, 30 in | 2026-05-16 | 32000 |
