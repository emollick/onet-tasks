# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FW\_ACC\_data\_request\_26-041.eml

[Open the file](inputs/FW_ACC_data_request_26-041.eml) · email, 2 KB

```
From: Tamika Munoz <tmunoz@kendrickpeakgas.com>
To: Marcus Anderson <manderson@kendrickpeakgas.com>
Cc: Regina Walker <rwalker@kendrickpeakgas.com>
Date: Mon, 04 May 2026 15:42:10 -0700
Subject: FW: ACC data request 26-041, Line 14

Marcus,

Pipeline Safety at the Corporation Commission will be in our office June 9 to 11. Their
pre-inspection request is below. Items 7 and 8 are yours. I need them in the binder by May 22
so Regina and I have time to go through them before anyone else sees them.

Tell me straight if there is something in there I am going to have to explain.

Tamika Munoz
Regulatory Compliance Manager
Kendrick Peak Gas Company

---- ACC Pipeline Safety Section, request 26-041, excerpt ----
 6. Cathodic protection survey records, Line 14, 2023 to date.
 7. Current class location and HCA maps, Line 14 (Winona Lateral), full length, with the
    structure data they are based on.
 8. For each segment where class location has changed since the last study: the limits, the
    date of the change, and the status of MAOP confirmation or revision.
 9. Damage prevention tickets, Line 14, last 24 months.

---- Regina Walker, Mon, 4 May 2026 14:05 ----
Tamika, Marcus,

For what it is worth, MAOP on Line 14 has not changed since 2021. It is 936 from the tap to
the regulator station and 650 from there to the city gate. The relocated pipe is in at 936
too. We normally run around 780 and 560.

No class changes have been opened on this line since the 2021 study, so there is no MAOP
work under way on it. If the maps turn one up I need to know as soon as you do.

The 1971 test charts are good. I pulled them last year and the pressures and durations in
the GIS pipe table match.

Regina Walker, P.E.
Pipeline Integrity
```

## GIS-07\_class\_location\_map\_sets.docx

[Open the file](inputs/GIS-07_class_location_map_sets.docx) · Word document, 37 KB

#### GIS-07 Class Location and HCA Map Sets

Kendrick Peak Gas Company Rev 3 Effective March 3, 2025 Owner: GIS & Records

##### 1. Scope

Applies to map sets for transmission lines regulated under 49 CFR Part 192. Class location is determined under §192.5. High consequence areas are determined under §192.903 using Method 2, which is the method elected in section 3.2 of the Integrity Management Plan.

##### 2. Alignment and stationing

- Show the pipe that is in service on the as-of date. Show abandoned pipe as a light dashed line, labeled.

- Report limits by pipeline station, to the nearest 10 ft. Show every station equation.

- Work in NAD83 Arizona Central Zone, international feet.

##### 3. Structures

- Measure from the pipe centerline to the nearest outside wall of the building. For an outside area, measure to the nearest edge of the area in use.

- Show every structure in the corridor. Use different symbols for those counted and those not counted. Give the unit count where it is more than one.

- The structure list must give a source and a date for each record, so a reader can trace it.

- Where nothing better exists, a patrol observation is an acceptable source. Cite its date.

##### 4. Sheets

- 11 x 17 landscape. One overview sheet, then strip sheets in order of station. Horizontal scale 1" = 400' to 1" = 600', the same on all strip sheets.

- Pipe runs left to right along the sheet. Match lines with station. At least 200 ft of overlap.

- Station ticks every 500 ft, labeled every 1,000 ft.

- Class bands: Class 1 green, Class 2 yellow, Class 3 orange, Class 4 red. HCAs shown as a separate band or hatch over the class band, with ID.

- Label the station at each class and HCA limit.

- A data band below the plan with class of record, current class, HCA, pipe size, wall, grade and MAOP.

- North arrow, graphic scale, legend, roads, section lines, sheet index, data sources, as-of date, draft or final status. Leave "Checked by" and "Approved by" blank for signature.

##### 5. HCA identification

Number HCAs by line, in order of station (14-H1, 14-H2). Do not reuse the number of a retired HCA.

##### 6. Records

Keep the working tables with the map set for the life of the line. A change in class is not official until Pipeline Integrity signs the set.

| Rev | Date       | By          | Change                                                              |
|-----|------------|-------------|---------------------------------------------------------------------|
| 1   | 2014-08-11 | M. Anderson | First issue                                                         |
| 2   | 2019-11-04 | M. Anderson | Method 2 elected; data band added                                   |
| 3   | 2025-03-03 | M. Anderson | Symbols for structures not counted; source and date on every record |

## KPG\_GIS\_extract\_20260504.gpkg

[Open the file](inputs/KPG_GIS_extract_20260504.gpkg) · map data, 104 KB

**Table: gas\_centerline** (2 rows)

| fid | geom | line\_no | line\_name | status | beg\_sta\_ft | end\_sta\_ft | source | last\_edit |
|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | 14 | WINONA LATERAL | IN SERVICE | 0 | 38997.3 | ALIGN SHTS 14-1 TO 14-6 REV 4 | 2023-02-14 |
| 2 | (binary) | 14 | WINONA LATERAL | IN SERVICE | 38997.3 | 48963.4 | ALIGN SHTS 14-6 TO 14-7 REV 4 | 2023-02-14 |

**Table: gas\_pipe\_segment** (5 rows)

| fid | seg\_id | line\_no | beg\_sta\_ft | end\_sta\_ft | od\_in | wall\_in | grade | smys\_psi | seam | install\_yr | test\_psig | test\_hrs | design\_psig | maop\_psig | normal\_op\_psig |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 14-010 | 14 | 0 | 14000 | 12.75 | 0.219 | API 5L X42 | 42000 | ERW | 1971 | 1180 | 24 | 1000 | 936 | 780 |
| 2 | 14-020 | 14 | 14000 | 20110 | 12.75 | 0.25 | API 5L X42 | 42000 | ERW | 1971 | 1250 | 24 | 1000 | 936 | 780 |
| 3 | 14-025 | 14 | 20110 | 20260 | 12.75 | 0.281 | API 5L X52 | 52000 | ERW | 2008 | 1480 | 8 | 1200 | 936 | 780 |
| 4 | 14-030 | 14 | 20260 | 38997.3 | 12.75 | 0.25 | API 5L X42 | 42000 | ERW | 1971 | 1250 | 24 | 1000 | 936 | 780 |
| 5 | 14-040 | 14 | 38997.3 | 48963.4 | 8.625 | 0.156 | API 5L GR B | 35000 | ERW | 1971 | 900 | 24 | 720 | 650 | 560 |

**Table: gas\_facility** (15 rows)

| fid | geom | fac\_id | fac\_type | sta\_ft | status |
|---|---|---|---|---|---|
| 1 | (binary) | TAP-14 | TAP VALVE SETTING / METER | 0 | ACTIVE |
| 2 | (binary) | MLV-14-1 | MAINLINE VALVE | 15120 | ACTIVE |
| 3 | (binary) | MLV-14-2 | MAINLINE VALVE | 27480 | ACTIVE |
| 4 | (binary) | REG-14R | REGULATOR STATION, 936 TO 650 PSIG | 38997.3 | ACTIVE |
| 5 | (binary) | MLV-14-3 | MAINLINE VALVE | 45547.3 | ACTIVE |
| 6 | (binary) | CG-FLG-E | FLAGSTAFF EAST CITY GATE | 48963.4 | ACTIVE |
| 7 | (binary) | CTS-01 | CATHODIC TEST STATION | 2600 | ACTIVE |
| 8 | (binary) | CTS-02 | CATHODIC TEST STATION | 7810 | ACTIVE |
| 9 | (binary) | CTS-03 | CATHODIC TEST STATION | 13020 | ACTIVE |
| 10 | (binary) | CTS-04 | CATHODIC TEST STATION | 18230 | ACTIVE |
| 11 | (binary) | CTS-05 | CATHODIC TEST STATION | 23440 | ACTIVE |
| 12 | (binary) | CTS-06 | CATHODIC TEST STATION | 28650 | ACTIVE |
| 13 | (binary) | CTS-07 | CATHODIC TEST STATION | 33860 | ACTIVE |
| 14 | (binary) | CTS-08 | CATHODIC TEST STATION | 39070 | ACTIVE |
| 15 | (binary) | CTS-09 | CATHODIC TEST STATION | 44280 | ACTIVE |

**Table: structure** (118 rows)

| fid | geom | structure\_id | type\_code | units | sta\_ft | offset\_ft | side | site\_addr | status | inv\_date | last\_patrol | remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | S-0001 | 10 | 1 | 902 | 382 | R | 14210 E WINONA TAP RD | ACTIVE | 2021-06-08 | 2025-09-11 |   |
| 2 | (binary) | S-0002 | 30 | 0 | 970 | 425 | R | 14210 E WINONA TAP RD | ACTIVE | 2021-06-18 | 2025-10-06 |   |
| 3 | (binary) | S-0003 | 10 | 1 | 2102 | 468 | L | 14055 E WINONA TAP RD | ACTIVE | 2021-06-16 | 2025-10-19 |   |
| 4 | (binary) | S-0004 | 30 | 0 | 3302 | 234 | R | 13890 E WINONA TAP RD | ACTIVE | 2021-06-08 | 2025-09-17 | open ramada, see patrol log |
| 5 | (binary) | S-0005 | 10 | 1 | 3902 | 521 | R | 13820 E WINONA TAP RD | ACTIVE | 2021-06-10 | 2025-10-19 |   |
| 6 | (binary) | S-0006 | 30 | 0 | 3970 | 565 | R | 13820 E WINONA TAP RD | ACTIVE | 2021-06-14 | 2025-09-07 |   |
| 7 | (binary) | S-0007 | 10 | 1 | 4302 | 258 | L | 13775 E WINONA TAP RD | ACTIVE | 2021-06-09 | 2025-10-19 |   |
| 8 | (binary) | S-0008 | 30 | 0 | 4370 | 345 | L | 13775 E WINONA TAP RD | ACTIVE | 2021-06-14 | 2025-10-07 |   |
| 9 | (binary) | S-0009 | 10 | 1 | 8802 | 411 | R | 12940 E JUNIPER WELLS RD | ACTIVE | 2021-06-07 | 2025-10-20 |   |
| 10 | (binary) | S-0010 | 30 | 0 | 8880 | 495 | R | 12940 E JUNIPER WELLS RD | ACTIVE | 2021-06-08 | 2025-09-20 |   |
| 11 | (binary) | S-0011 | 10 | 1 | 9502 | 251 | R | 12870 E JUNIPER WELLS RD | VACANT | 2021-06-12 | 2025-09-05 | for sale, see patrol 10/2023 |
| 12 | (binary) | S-0012 | 30 | 0 | 9580 | 295 | R | 12870 E JUNIPER WELLS RD | ACTIVE | 2021-06-14 | 2025-09-13 |   |
| 13 | (binary) | S-0013 | 10 | 1 | 9902 | 518 | L | 12833 E WELLS FARM LN | ACTIVE | 2021-06-17 | 2025-09-15 |   |
| 14 | (binary) | S-0014 | 30 | 0 | 9980 | 605 | L | 12833 E WELLS FARM LN | ACTIVE | 2021-06-07 | 2025-10-04 |   |
| 15 | (binary) | S-0015 | 10 | 1 | 10352 | 289 | L | 12785 E WELLS FARM LN | ACTIVE | 2021-06-12 | 2025-09-18 |   |

… (103 more rows in the original file)

**Table: d\_structure\_type** (6 rows)

| fid | type\_code | description |
|---|---|---|
| 1 | 10 | Dwelling |
| 2 | 11 | Manufactured home |
| 3 | 12 | Multi-family |
| 4 | 20 | Commercial / industrial |
| 5 | 30 | Barn, shop, shed, open structure |
| 6 | 40 | Assembly |

**Table: class\_location\_2021** (6 rows)

| fid | line\_no | beg\_sta\_ft | end\_sta\_ft | class\_loc | bldg\_count | study\_date |
|---|---|---|---|---|---|---|
| 1 | 14 | 0 | 20610 | 1 |   | 2021-06-30 |
| 2 | 14 | 20610 | 25940 | 2 | 14 | 2021-06-30 |
| 3 | 14 | 25940 | 28600 | 1 |   | 2021-06-30 |
| 4 | 14 | 28600 | 33550 | 2 | 29 | 2021-06-30 |
| 5 | 14 | 33550 | 39460 | 1 |   | 2021-06-30 |
| 6 | 14 | 39460 | 48963.4 | 2 | 26 | 2021-06-30 |

**Table: hca\_2021** (1 rows)

| fid | hca\_id | line\_no | beg\_sta\_ft | end\_sta\_ft | method | basis | study\_date |
|---|---|---|---|---|---|---|---|
| 1 | 14-H1 | 14 | 32310 | 33140 | 2 | 20+ BLDGS IN PIC, PONDEROSA COURT MHP | 2021-06-30 |

**Table: public\_place** (3 rows)

| fid | geom | place\_id | name | address | remarks |
|---|---|---|---|---|---|
| 1 | (binary) | PP-07 | CINDER HILLS BALLFIELDS (COUNTY PARKS) | 11610 E BALLFIELD RD | fence line; fields A and B plus bleachers |
| 2 | (binary) | PP-11 | COLORADO PLATEAU FIELD STATION RAMADA | 13890 E WINONA TAP RD | open sides, no walls |
| 3 | (binary) | PP-12 | CINDER HILLS COMMUNITY CHAPEL | 11480 E BALLFIELD RD |   |

**Table: road** (33 rows)

| fid | geom | name | class |
|---|---|---|---|
| 1 | (binary) | N COWPUNCHER TRL | LOCAL |
| 2 | (binary) | S WINDMILL RD | LOCAL |
| 3 | (binary) | N SCORIA RD | LOCAL |
| 4 | (binary) | S LAVA BED LN | LOCAL |
| 5 | (binary) | N FIRELINE DR | LOCAL |
| 6 | (binary) | N BUGLE CALL RD | LOCAL |
| 7 | (binary) | N BASALT AVE | LOCAL |
| 8 | (binary) | S TUFF RING RD | LOCAL |
| 9 | (binary) | S METER LN | LOCAL |
| 10 | (binary) | N TAP VIEW RD | LOCAL |
| 11 | (binary) | E WINONA TAP RD | LOCAL |
| 12 | (binary) | E JUNIPER WELLS RD | LOCAL |
| 13 | (binary) | E WELLS FARM LN | LOCAL |
| 14 | (binary) | E BALLFIELD RD | LOCAL |
| 15 | (binary) | E RIMROCK ACRES DR | LOCAL |

… (18 more rows in the original file)

**Table: wash** (4 rows)

| fid | geom | name | flow |
|---|---|---|---|
| 1 | (binary) | TAP WASH | INTERMITTENT |
| 2 | (binary) | ANTELOPE TANK WASH | INTERMITTENT |
| 3 | (binary) | ELK BASIN WASH | INTERMITTENT |
| 4 | (binary) | TUFF WASH | INTERMITTENT |

**Table: plss\_section** (20 rows)

| fid | geom | twp | rng | sec | label |
|---|---|---|---|---|---|
| 1 | (binary) | T21N | R9E | 4 | T21N R9E SEC 4 |
| 2 | (binary) | T21N | R9E | 5 | T21N R9E SEC 5 |
| 3 | (binary) | T21N | R9E | 6 | T21N R9E SEC 6 |
| 4 | (binary) | T21N | R9E | 7 | T21N R9E SEC 7 |
| 5 | (binary) | T21N | R9E | 8 | T21N R9E SEC 8 |
| 6 | (binary) | T21N | R9E | 9 | T21N R9E SEC 9 |
| 7 | (binary) | T21N | R8E | 1 | T21N R8E SEC 1 |
| 8 | (binary) | T21N | R8E | 2 | T21N R8E SEC 2 |
| 9 | (binary) | T21N | R8E | 3 | T21N R8E SEC 3 |
| 10 | (binary) | T21N | R8E | 4 | T21N R8E SEC 4 |
| 11 | (binary) | T21N | R8E | 5 | T21N R8E SEC 5 |
| 12 | (binary) | T21N | R8E | 6 | T21N R8E SEC 6 |
| 13 | (binary) | T21N | R8E | 7 | T21N R8E SEC 7 |
| 14 | (binary) | T21N | R8E | 8 | T21N R8E SEC 8 |
| 15 | (binary) | T21N | R8E | 9 | T21N R8E SEC 9 |

… (5 more rows in the original file)

## L14\_patrol\_observations.xlsx

[Open the file](inputs/L14_patrol_observations.xlsx) · Excel workbook, 11 KB

**Sheet: Patrol**

| Line 14 Winona Lateral - patrol observations, Sept 2021 to April 2026 |   |   |   |   |
|---|---|---|---|---|
| DATE | PATROLLER | STA | CATEGORY | OBSERVATION |
| 2021-09-08 | E. Garcia | 204+47 | ROUTINE | Elk carcass on ROW. |
| 2021-09-08 | M. Anderson | 233+92 | ROUTINE | Brush over 6 ft, schedule mowing. |
| 2021-11-07 | E. Garcia | 246+45 | LEAK SURVEY | Leak survey complete, no indications. |
| 2021-11-07 | E. Garcia | 9+80 | ROUTINE | Elk carcass on ROW. |
| 2021-12-14 | M. Anderson | 447+16 | ROUTINE | Marker post down, reset. |
| 2021-12-14 | M. Anderson | 483+82 | ROUTINE | Elk carcass on ROW. |
| 2022-01-13 | E. Garcia | 263+35 | ROUTINE | Washout over pipe, about 8 in of cover lost. Referred to ops. |
| 2022-01-13 | E. Garcia | 14+19 | ROUTINE | Cattle on ROW, gate left open, closed it. |
| 2022-01-13 | M. Anderson | 392+75 | ROUTINE | ROW clear, markers good. |
| 2022-02-20 | E. Garcia | 386+36 | ROUTINE | Two-track crossing getting deeper. Watch. |
| 2022-02-20 | E. Garcia | 229+51 | LEAK SURVEY | Leak survey complete, no indications. |
| 2022-02-20 | E. Garcia | 379+08 | ROUTINE | Brush over 6 ft, schedule mowing. |
| 2022-02-20 | M. Anderson | 62+03 | ROUTINE | Aerial patrol, nothing to report. |
| 2022-04-01 | M. Anderson | 447+96 | ROUTINE | Pothole work on Cinder Basin Rd, stood by. |
| 2022-04-01 | M. Anderson | 143+73 | ROUTINE | Locked gate, new lock put on chain. |
| 2022-04-01 | M. Anderson | 156+25 | ROUTINE | Aerial patrol, nothing to report. |
| 2022-05-16 | M. Anderson | 405+04 | ROUTINE | Two-track crossing getting deeper. Watch. |
| 2022-06-13 | E. Garcia | 36+79 | ROUTINE | Horse trailer parked on ROW, owner moved it. |
| 2022-06-13 | E. Garcia | 278+47 | ROUTINE | Snow on ROW, vehicle patrol from road only. |
| 2022-06-13 | E. Garcia | 90+08 | ROUTINE | Two-track crossing getting deeper. Watch. |
| 2022-07-06 | E. Garcia | 223+00 | ENCROACH/DAMAGE | Antelope Tank Fire went through Rimrock Acres 6/12. No damage to pipe, markers or CP. Burned posts replaced 226+00 to 242+00. Several houses gone, will update inventory when the road opens. |
| 2022-08-01 | E. Garcia | 370+21 | ROUTINE | Fence contractor near line, 811 ticket checked, OK. |
| 2022-08-01 | E. Garcia | 52+77 | ROUTINE | Cattle on ROW, gate left open, closed it. |
| 2022-08-01 | E. Garcia | 377+52 | ROUTINE | Dumped trash at crossing, reported to county. |
| 2022-08-31 | M. Anderson | 436+17 | LEAK SURVEY | Leak survey complete, no indications. |
| 2022-08-31 | E. Garcia | 445+37 | ROUTINE | Two-track crossing getting deeper. Watch. |
| 2022-08-31 | M. Anderson | 428+68 | ROUTINE | Aerial patrol, nothing to report. |
| 2022-08-31 | M. Anderson | 271+46 | ROUTINE | Cattle on ROW, gate left open, closed it. |
| 2022-09-13 | E. Garcia | 223+00 | STRUCTURE | Rimrock: 10812, 10713 and 10885 burned down, coded DESTROYED. Big metal shop behind 10812 survived. |
| 2022-10-12 | E. Garcia | 189+44 | STRUCTURE | New chapel open on Ballfield Rd. Ronald Phillips (pastor): Sunday service 10 to 12, about 70 people. Wednesday supper, about 35. Locked the rest of the week. No school, no day care. |
| 2022-10-24 | E. Garcia | 30+68 | ROUTINE | Fence contractor near line, 811 ticket checked, OK. |
| 2022-10-24 | E. Garcia | 414+29 | ROUTINE | Fence contractor near line, 811 ticket checked, OK. |
| 2022-10-24 | M. Anderson | 205+22 | ROUTINE | Two-track crossing getting deeper. Watch. |
| 2022-11-25 | E. Garcia | 278+85 | ROUTINE | Aerial patrol, nothing to report. |
| 2022-11-25 | M. Anderson | 124+56 | ROUTINE | Horse trailer parked on ROW, owner moved it. |
| 2022-11-25 | E. Garcia | 16+64 | ROUTINE | Brush over 6 ft, schedule mowing. |
| 2023-01-01 | E. Garcia | 386+36 | ROUTINE | Aerial patrol, nothing to report. |
| 2023-01-01 | E. Garcia | 69+89 | OPERATIONS | Valve exercised, OK. |
| 2023-01-01 | M. Anderson | 373+29 | ROUTINE | ROW clear, markers good. |
| 2023-02-06 | E. Garcia | 130+45 | ROUTINE | Snow on ROW, vehicle patrol from road only. |
| 2023-04-01 | M. Anderson | 271+20 | ROUTINE | Washout over pipe, about 8 in of cover lost. Referred to ops. |
| 2023-04-01 | M. Anderson | 48+27 | ROUTINE | ROW clear, markers good. |
| 2023-04-01 | E. Garcia | 381+92 | ROUTINE | Cattle on ROW, gate left open, closed it. |
| 2023-05-17 | E. Garcia | 238+40 | STRUCTURE | Rimrock: lot at 10660 cleared, nothing on it. Not coded last year, missed it. |
| 2023-05-17 | M. Anderson | 149+54 | ROUTINE | Snow on ROW, vehicle patrol from road only. |
| 2023-05-17 | E. Garcia | 241+04 | LEAK SURVEY | Leak survey complete, no indications. |
| 2023-06-25 | E. Garcia | 416+31 | ROUTINE | Brush over 6 ft, schedule mowing. |
| 2023-06-25 | E. Garcia | 127+86 | ROUTINE | Marker post down, reset. |
| 2023-08-16 | E. Garcia | 419+67 | ROUTINE | Sign faded, replaced. |
| 2023-08-16 | E. Garcia | 414+84 | LEAK SURVEY | Leak survey complete, no indications. |
| 2023-08-16 | E. Garcia | 467+64 | ROUTINE | Snow on ROW, vehicle patrol from road only. |
| 2023-09-28 | M. Anderson | 78+27 | ROUTINE | Fence contractor near line, 811 ticket checked, OK. |
| 2023-09-28 | E. Garcia | 460+04 | ROUTINE | Washout over pipe, about 8 in of cover lost. Referred to ops. |
| 2023-09-28 | E. Garcia | 247+95 | ROUTINE | Snow on ROW, vehicle patrol from road only. |
| 2023-10-18 | E. Garcia | 95+00 | STRUCTURE | 12870 E Juniper Wells vacant, for sale sign, power still on. Sound house, windows good. Coded VACANT. |
| 2023-11-13 | E. Garcia | 256+42 | ROUTINE | Pothole work on Cinder Basin Rd, stood by. |
| 2023-11-13 | E. Garcia | 33+71 | ROUTINE | Snow on ROW, vehicle patrol from road only. |
| 2023-11-13 | M. Anderson | 174+21 | ROUTINE | Snow on ROW, vehicle patrol from road only. |

… (68 more rows in the original file)

## WO25-118\_asbuilt.dxf

[Open the file](inputs/WO25-118_asbuilt.dxf) · CAD drawing (DXF), 25 KB

```
Drawing with 42 objects on the layers 0, Defpoints, C-PIPE-ASBUILT, C-PIPE-IFC-REVB, C-PIPE-EXIST-ABAND, C-PIPE-EXIST, V-TIE-IN, V-STA-TEXT, C-ROW, G-NOTES
Text in the drawing:
TIE-IN E  STA 286+53.7
TIE-IN W  STA 354+43.0 BK = 369+37.6 AH
290+00
295+00
300+00
305+00
310+00
315+00
320+00
325+00
330+00
335+00
340+00
345+00
350+00
KENDRICK PEAK GAS COMPANY  -  LINE 14 RELOCATION  -  WO25-118
AS-BUILT, ELK BASIN DETENTION PROJECT      DWG 14-R-201 REV 0   11/21/2025
COORDINATES AND DISTANCES ARE GROUND, INTL FEET.
BASIS: NAD83(2011) AZ CENTRAL ZONE GRID.  CSF 0.99960815 ABOUT ORIGIN 0,0.  GRID = GROUND X CSF.
12.750 X 0.250 X52 ERW FBE.  SURVEYED BY PLATEAU LINE & GRADE, S. RODRIGUEZ RLS.
```

## WO25-118\_closeout\_letter.pdf

[Open the file](inputs/WO25-118_closeout_letter.pdf) · PDF, 4 KB

```
PLATEAU LINE & GRADE SURVEYING, PLLC
Flagstaff, Arizona
November 21, 2025
Kendrick Peak Gas Company
Attn: Regina Walker, Pipeline Integrity
RE: WO25-118, Line 14 relocation at Elk Basin detention project. Survey closeout.
Regina,
Field survey of the relocated pipe is complete and drawing 14-R-201 Rev 0 (DXF) goes with this letter.
Shots were taken on top of pipe in open ditch before backfill. The contractor moved off the IFC Rev B
alignment near PI-2 to get around basalt. The as-built layer is what is in the ground. I left the IFC line in the
drawing so your engineers can see the difference.
The new line was gassed in on November 6, 2025. The old pipe between the tie-ins was purged, capped and
abandoned in place the same day. Stationing runs continuous from the east tie-in along the new pipe. At the
west tie-in we hold your original stationing so nothing downstream has to be renumbered:
STA 354+43.0 BK = STA 369+37.6 AH
As-built points of intersection, project ground coordinates, international feet:
Point
Northing (ground)
Easting (ground)
Station
Tie-in E
1,527,448.53
820,771.62
286+53.7
PI-1
1,527,288.47
819,671.19
297+65.7
PI-2
1,527,548.57
817,420.31
320+31.5
PI-3
1,526,748.26
815,619.60
340+02.1
Tie-in W
1,526,230.05
814,275.07
354+43.0 BK
Project ground coordinates are NAD83(2011) Arizona Central Zone grid divided by a combined scale factor
of 0.99960815, scaled about the zone origin (0,0). There is no truncation or added offset.
Pipe and test data from your inspector's book, for your records:
Item
Value
Pipe
12.750 in OD x 0.250 in wall, API 5L X52, ERW, FBE
Hydrostatic test
1,450 psig, 8 hours, October 29, 2025
MAOP
936 psig, same as adjoining pipe
Design class
Class 2, full length between tie-ins
Abandoned pipe
STA 286+53.7 to STA 369+37.6, original stationing
Please let me know when the centerline has been posted on your side and I will close my file.
Scott Rodriguez, RLS
Plateau Line & Grade Surveying, PLLC
```

## cinder\_hills\_field\_bookings.csv

[Open the file](inputs/cinder_hills_field_bookings.csv) · CSV table, 9 KB

| BOOKING\_ID | DATE | DAY | FIELD | START | END | GROUP | HEADCOUNT | STATUS |
|---|---|---|---|---|---|---|---|---|
| CHB-5012 | 2025-04-01 | Tue | A | 10:00 | 11:30 | Vintage base ball club | 8 | CONFIRMED |
| CHB-5014 | 2025-04-03 | Thu | A | 10:00 | 11:30 | Girls softball 14U | 9 | CONFIRMED |
| CHB-5016 | 2025-04-13 | Sun | A | 10:00 | 11:30 | Company outing | 17 | CONFIRMED |
| CHB-5018 | 2025-05-01 | Thu | A | 10:00 | 11:30 | Girls softball 14U | 14 | CONFIRMED |
| CHB-5020 | 2025-05-04 | Sun | A | 10:00 | 11:30 | Kickball league | 11 | CONFIRMED |
| CHB-5022 | 2025-05-10 | Sat | B | 17:30 | 20:00 | Church picnic | 25 | CANCELLED |
| CHB-5024 | 2025-05-11 | Sun | B | 17:30 | 20:00 | Umpire clinic | 63 | CONFIRMED |
| CHB-5026 | 2025-05-13 | Tue | A | 17:30 | 20:00 | Little league playoffs | 23 | CONFIRMED |
| CHB-5028 | 2025-05-15 | Thu | B | 17:30 | 20:00 | Flag football | 36 | CANCELLED |
| CHB-5030 | 2025-05-17 | Sat | B | 16:00 | 17:30 | Vintage base ball club | 13 | CONFIRMED |
| CHB-5032 | 2025-05-17 | Sat | B | 18:00 | 19:30 | Little league playoffs | 14 | CONFIRMED |
| CHB-5034 | 2025-05-18 | Sun | A | 17:30 | 19:00 | Church picnic | 9 | CONFIRMED |
| CHB-5036 | 2025-05-20 | Tue | B | 16:00 | 17:30 | Church picnic | 16 | CONFIRMED |
| CHB-5038 | 2025-05-20 | Tue | B | 18:00 | 19:30 | Company outing | 14 | CONFIRMED |
| CHB-5040 | 2025-05-22 | Thu | B | 17:30 | 20:00 | Flag football | 54 | CONFIRMED |
| CHB-5042 | 2025-05-22 | Thu | A | 18:00 | 19:30 | Girls softball 14U | 15 | CONFIRMED |
| CHB-5044 | 2025-05-24 | Sat | B | 17:30 | 20:00 | Umpire clinic | 40 | CONFIRMED |
| CHB-5046 | 2025-05-24 | Sat | A | 18:00 | 19:30 | Little league playoffs | 15 | CONFIRMED |
| CHB-5048 | 2025-05-25 | Sun | B | 17:30 | 19:00 | Adult coed softball | 18 | CONFIRMED |
| CHB-5050 | 2025-05-27 | Tue | B | 17:30 | 20:00 | T-ball | 48 | CONFIRMED |
| CHB-5052 | 2025-05-27 | Tue | A | 18:00 | 19:30 | Youth baseball U10 | 15 | CONFIRMED |
| CHB-5054 | 2025-05-29 | Thu | B | 17:30 | 19:00 | Umpire clinic | 13 | CONFIRMED |
| CHB-5056 | 2025-05-31 | Sat | B | 17:30 | 19:00 | Church picnic | 12 | CONFIRMED |
| CHB-5058 | 2025-06-01 | Sun | A | 17:30 | 19:30 | Vintage base ball club | 16 | CONFIRMED |
| CHB-5060 | 2025-06-01 | Sun | B | 18:00 | 20:00 | Umpire clinic | 17 | CONFIRMED |
| CHB-5062 | 2025-06-05 | Thu | A | 17:30 | 19:00 | Umpire clinic | 10 | CONFIRMED |
| CHB-5064 | 2025-06-07 | Sat | B | 17:30 | 20:00 | Flag football | 27 | CONFIRMED |
| CHB-5066 | 2025-06-08 | Sun | A | 17:30 | 20:00 | Flag football | 47 | CONFIRMED |
| CHB-5068 | 2025-06-08 | Sun | B | 18:00 | 19:30 | Softball practice | 12 | CONFIRMED |
| CHB-5070 | 2025-06-10 | Tue | B | 17:30 | 20:00 | Church picnic | 37 | CANCELLED |
| CHB-5072 | 2025-06-12 | Thu | B | 17:30 | 20:00 | Softball practice | 51 | CONFIRMED |
| CHB-5074 | 2025-06-14 | Sat | B | 17:30 | 20:00 | Youth baseball U12 | 32 | CONFIRMED |
| CHB-5076 | 2025-06-15 | Sun | A | 17:30 | 19:30 | Softball practice | 16 | CONFIRMED |
| CHB-5078 | 2025-06-15 | Sun | B | 18:00 | 20:00 | Kickball league | 12 | CONFIRMED |
| CHB-5080 | 2025-06-17 | Tue | B | 17:30 | 20:00 | Company outing | 42 | CANCELLED |
| CHB-5082 | 2025-06-19 | Thu | A | 17:30 | 19:00 | Little league playoffs | 9 | CONFIRMED |
| CHB-5084 | 2025-06-24 | Tue | A | 17:30 | 19:00 | Youth baseball U12 | 14 | CONFIRMED |
| CHB-5086 | 2025-06-26 | Thu | A | 17:30 | 20:00 | Flag football | 23 | CONFIRMED |
| CHB-5088 | 2025-06-26 | Thu | B | 18:00 | 19:30 | Softball practice | 9 | CONFIRMED |
| CHB-5090 | 2025-06-28 | Sat | B | 17:30 | 19:00 | Girls softball 14U | 10 | CONFIRMED |
| CHB-5092 | 2025-06-29 | Sun | A | 17:30 | 19:30 | Girls softball 14U | 18 | CONFIRMED |
| CHB-5094 | 2025-06-29 | Sun | B | 18:00 | 20:00 | Church picnic | 13 | CONFIRMED |
| CHB-5096 | 2025-07-03 | Thu | B | 17:30 | 20:00 | Umpire clinic | 53 | CONFIRMED |
| CHB-5098 | 2025-07-03 | Thu | A | 18:00 | 19:30 | Company outing | 9 | CONFIRMED |
| CHB-5100 | 2025-07-06 | Sun | B | 17:30 | 19:00 | Company outing | 14 | CONFIRMED |
| CHB-5102 | 2025-07-08 | Tue | B | 16:00 | 17:30 | Family reunion | 16 | CONFIRMED |
| CHB-5104 | 2025-07-08 | Tue | B | 18:00 | 19:30 | Adult coed softball | 13 | CONFIRMED |
| CHB-5106 | 2025-07-10 | Thu | B | 17:30 | 20:00 | Vintage base ball club | 45 | CANCELLED |
| CHB-5108 | 2025-07-12 | Sat | A | 17:30 | 19:30 | Youth baseball U10 | 17 | CONFIRMED |
| CHB-5110 | 2025-07-12 | Sat | B | 18:00 | 20:00 | Umpire clinic | 15 | CONFIRMED |
| CHB-5112 | 2025-07-15 | Tue | B | 16:00 | 17:30 | T-ball | 17 | CONFIRMED |
| CHB-5114 | 2025-07-15 | Tue | B | 18:00 | 19:30 | T-ball | 11 | CONFIRMED |
| CHB-5116 | 2025-07-17 | Thu | A | 17:30 | 20:00 | Girls softball 14U | 54 | CONFIRMED |
| CHB-5118 | 2025-07-19 | Sat | B | 17:30 | 20:00 | Kickball league | 27 | CONFIRMED |
| CHB-5120 | 2025-07-22 | Tue | A | 17:30 | 19:00 | Softball practice | 17 | CONFIRMED |
| CHB-5122 | 2025-07-24 | Thu | A | 17:30 | 20:00 | Flag football | 55 | CONFIRMED |
| CHB-5124 | 2025-07-26 | Sat | A | 16:00 | 17:30 | Adult coed softball | 13 | CONFIRMED |
| CHB-5126 | 2025-07-26 | Sat | A | 18:00 | 19:30 | T-ball | 14 | CONFIRMED |
| CHB-5128 | 2025-07-27 | Sun | B | 16:00 | 17:30 | Company outing | 14 | CONFIRMED |

… (75 more rows in the original file)

## county\_address\_points.csv

[Open the file](inputs/county_address_points.csv) · CSV table, 31 KB

| OBJECTID | FULL\_ADDR | UNIT | CITY | ZIP | APN | PLACE\_TYPE | STATUS | LATITUDE | LONGITUDE | EDIT\_DATE |
|---|---|---|---|---|---|---|---|---|---|---|
| 41200 | 11480 E BALLFIELD RD |   | FLAGSTAFF | 86004 | 303-20-022 | ASSEMBLY | CURRENT | 35.1951148 | -111.4817445 | 2022-05-20 |
| 41203 | 11610 E BALLFIELD RD |   | FLAGSTAFF | 86004 | 303-20-023 | PARK / RECREATION | CURRENT | 35.1975584 | -111.4775425 | 2020-06-08 |
| 41206 | 11725 E BALLFIELD RD |   | FLAGSTAFF | 86004 | 303-20-021C | RESIDENTIAL | CURRENT | 35.1960315 | -111.4739584 | 2020-08-09 |
| 41209 | 11780 E BALLFIELD RD |   | FLAGSTAFF | 86004 | 303-20-020 | RESIDENTIAL | CURRENT | 35.1966361 | -111.4718757 | 2020-07-28 |
| 41212 | 7262 E CITY GATE RD |   | FLAGSTAFF | 86004 | 303-21-055 | RESIDENTIAL | CURRENT | 35.1914434 | -111.5725676 | 2020-08-31 |
| 41215 | 7350 E CITY GATE RD |   | FLAGSTAFF | 86004 | 303-21-054 | RESIDENTIAL | CURRENT | 35.1903217 | -111.5690693 | 2019-05-06 |
| 41218 | 7405 E CITY GATE RD |   | FLAGSTAFF | 86004 | 303-21-053B | RESIDENTIAL | CURRENT | 35.1927353 | -111.5680499 | 2020-03-14 |
| 41221 | 8790 E ELK BASIN RD |   | FLAGSTAFF | 86004 | 303-24-025A | UTILITY | CURRENT | 35.1933209 | -111.5363252 | 2020-03-27 |
| 41224 | 9071 E ELK BASIN RD |   | FLAGSTAFF | 86004 | 303-20-051 | RESIDENTIAL | CURRENT | 35.1968061 | -111.5278275 | 2019-11-22 |
| 41227 | 9093 E ELK BASIN RD |   | FLAGSTAFF | 86004 | 303-20-050 | RESIDENTIAL | CURRENT | 35.1959949 | -111.5267163 | 2020-08-19 |
| 41230 | 9140 E ELK BASIN RD |   | FLAGSTAFF | 86004 | 303-20-048 | RESIDENTIAL | CURRENT | 35.1965120 | -111.5252837 | 2020-04-15 |
| 41233 | 9187 E ELK BASIN RD |   | FLAGSTAFF | 86004 | 303-24-018 | RESIDENTIAL | RESERVED | 35.1970219 | -111.5233132 | 2019-09-17 |
| 41236 | 9204 E ELK BASIN RD |   | FLAGSTAFF | 86004 | 303-20-047 | RESIDENTIAL | CURRENT | 35.1965036 | -111.5228824 | 2020-07-03 |
| 41239 | 9250 E ELK BASIN RD |   | FLAGSTAFF | 86004 | 303-20-045C | RESIDENTIAL | CURRENT | 35.1970254 | -111.5211977 | 2020-10-10 |
| 41242 | 9297 E ELK BASIN RD |   | FLAGSTAFF | 86004 | 303-20-043 | RESIDENTIAL | CURRENT | 35.1961929 | -111.5197171 | 2020-10-25 |
| 41245 | 9318 E ELK BASIN RD |   | FLAGSTAFF | 86004 | 303-20-042 | RESIDENTIAL | CURRENT | 35.1961300 | -111.5190760 | 2020-10-03 |
| 41248 | 9362 E ELK BASIN RD |   | FLAGSTAFF | 86004 | 303-20-040 | RESIDENTIAL | CURRENT | 35.1959815 | -111.5175639 | 2020-11-25 |
| 41251 | 9410 E ELK BASIN RD |   | FLAGSTAFF | 86004 | 303-20-038 | RESIDENTIAL | CURRENT | 35.1966105 | -111.5161359 | 2019-08-25 |
| 41254 | 12520 E JUNIPER WELLS RD |   | FLAGSTAFF | 86004 | 303-20-019 | RESIDENTIAL | CURRENT | 35.1990430 | -111.4622874 | 2019-01-15 |
| 41257 | 12580 E JUNIPER WELLS RD |   | FLAGSTAFF | 86004 | 303-24-014 | RESIDENTIAL | RESERVED | 35.1984881 | -111.4604603 | 2019-09-19 |
| 41260 | 12602 E JUNIPER WELLS RD |   | FLAGSTAFF | 86004 | 303-20-017B | RESIDENTIAL | CURRENT | 35.1979337 | -111.4599695 | 2019-06-27 |
| 41263 | 12690 E JUNIPER WELLS RD |   | FLAGSTAFF | 86004 | 303-20-015 | RESIDENTIAL | CURRENT | 35.1975084 | -111.4569013 | 2020-08-30 |
| 41266 | 12718 E JUNIPER WELLS RD |   | FLAGSTAFF | 86004 | 303-24-012 | RESIDENTIAL | RESERVED | 35.1974747 | -111.4560435 | 2019-12-14 |
| 41269 | 12750 E JUNIPER WELLS RD |   | FLAGSTAFF | 86004 | 303-24-011 | RESIDENTIAL | RESERVED | 35.1971400 | -111.4546631 | 2020-07-13 |
| 41272 | 12772 E JUNIPER WELLS RD |   | FLAGSTAFF | 86004 | 303-20-013A | RESIDENTIAL | CURRENT | 35.1976419 | -111.4539943 | 2020-04-19 |
| 41275 | 12808 E JUNIPER WELLS RD |   | FLAGSTAFF | 86004 | 303-20-011 | RESIDENTIAL | CURRENT | 35.1963249 | -111.4533336 | 2022-06-14 |
| 41278 | 12870 E JUNIPER WELLS RD |   | FLAGSTAFF | 86004 | 303-20-009C | RESIDENTIAL | CURRENT | 35.1960634 | -111.4511469 | 2020-11-06 |
| 41281 | 12940 E JUNIPER WELLS RD |   | FLAGSTAFF | 86004 | 303-20-007 | RESIDENTIAL | CURRENT | 35.1952560 | -111.4489254 | 2020-10-19 |
| 41284 | 7911 E OBSIDIAN LOOP |   | FLAGSTAFF | 86004 | 303-24-021C | RESIDENTIAL | RESERVED | 35.1928884 | -111.5602696 | 2019-02-19 |
| 41287 | 7925 E OBSIDIAN LOOP |   | FLAGSTAFF | 86004 | 303-24-019 | RESIDENTIAL | RESERVED | 35.1930420 | -111.5597667 | 2020-09-16 |
| 41290 | 8050 E OBSIDIAN LOOP |   | FLAGSTAFF | 86004 | 303-21-045C | RESIDENTIAL | CURRENT | 35.1927345 | -111.5592408 | 2020-04-03 |
| 41293 | 8064 E OBSIDIAN LOOP |   | FLAGSTAFF | 86004 | 303-21-044 | RESIDENTIAL | CURRENT | 35.1933696 | -111.5579104 | 2019-01-04 |
| 41296 | 8093 E OBSIDIAN LOOP |   | FLAGSTAFF | 86004 | 303-21-042 | RESIDENTIAL | CURRENT | 35.1930517 | -111.5565610 | 2019-07-05 |
| 41299 | 8118 E OBSIDIAN LOOP |   | FLAGSTAFF | 86004 | 303-21-040 | RESIDENTIAL | CURRENT | 35.1936759 | -111.5556827 | 2019-05-13 |
| 41302 | 8146 E OBSIDIAN LOOP |   | FLAGSTAFF | 86004 | 303-21-038 | RESIDENTIAL | CURRENT | 35.1942729 | -111.5548597 | 2019-12-14 |
| 41305 | 8171 E OBSIDIAN LOOP |   | FLAGSTAFF | 86004 | 303-21-036 | RESIDENTIAL | CURRENT | 35.1939719 | -111.5535887 | 2019-12-11 |
| 41308 | 8184 E OBSIDIAN LOOP |   | FLAGSTAFF | 86004 | 303-21-047 | RESIDENTIAL | CURRENT | 35.1945140 | -111.5535898 | 2022-09-23 |
| 41311 | 8221 E OBSIDIAN LOOP |   | FLAGSTAFF | 86004 | 303-21-033C | RESIDENTIAL | CURRENT | 35.1942258 | -111.5528200 | 2019-12-19 |
| 41314 | 8263 E OBSIDIAN LOOP |   | FLAGSTAFF | 86004 | 303-21-030 | RESIDENTIAL | CURRENT | 35.1943187 | -111.5512422 | 2019-10-03 |
| 41317 | 8269 E OBSIDIAN LOOP |   | FLAGSTAFF | 86004 | 303-21-046 | RESIDENTIAL | CURRENT | 35.1938870 | -111.5510136 | 2021-11-04 |
| 41320 | 8274 E OBSIDIAN LOOP |   | FLAGSTAFF | 86004 | 303-21-029B | RESIDENTIAL | CURRENT | 35.1935231 | -111.5507331 | 2019-12-19 |
| 41323 | 8285 E OBSIDIAN LOOP |   | FLAGSTAFF | 86004 | 303-21-028 | RESIDENTIAL | CURRENT | 35.1940242 | -111.5499659 | 2020-08-26 |
| 41326 | 8303 E OBSIDIAN LOOP |   | FLAGSTAFF | 86004 | 303-21-027 | RESIDENTIAL | CURRENT | 35.1936018 | -111.5493774 | 2019-03-15 |
| 41329 | 8314 E OBSIDIAN LOOP |   | FLAGSTAFF | 86004 | 303-21-026 | RESIDENTIAL | CURRENT | 35.1939382 | -111.5486014 | 2020-06-05 |
| 41332 | 8328 E OBSIDIAN LOOP |   | FLAGSTAFF | 86004 | 303-21-025A | RESIDENTIAL | CURRENT | 35.1931045 | -111.5482776 | 2020-01-05 |
| 41335 | 8342 E OBSIDIAN LOOP |   | FLAGSTAFF | 86004 | 303-21-024 | RESIDENTIAL | CURRENT | 35.1933905 | -111.5474571 | 2019-06-08 |
| 41338 | 8353 E OBSIDIAN LOOP |   | FLAGSTAFF | 86004 | 303-21-023 | RESIDENTIAL | CURRENT | 35.1937037 | -111.5467883 | 2019-04-11 |
| 41341 | 8371 E OBSIDIAN LOOP |   | FLAGSTAFF | 86004 | 303-21-022 | RESIDENTIAL | CURRENT | 35.1930059 | -111.5464823 | 2020-03-23 |
| 41344 | 8385 E OBSIDIAN LOOP |   | FLAGSTAFF | 86004 | 303-21-021C | RESIDENTIAL | CURRENT | 35.1933248 | -111.5458725 | 2019-10-21 |
| 41347 | 7904 E PINYON TERRACE DR |   | FLAGSTAFF | 86004 | 303-24-022 | RESIDENTIAL | RESERVED | 35.1944369 | -111.5610851 | 2020-05-16 |
| 41350 | 7918 E PINYON TERRACE DR |   | FLAGSTAFF | 86004 | 303-24-020 | RESIDENTIAL | RESERVED | 35.1945116 | -111.5605531 | 2020-03-17 |
| 41353 | 8059 E PINYON TERRACE DR |   | FLAGSTAFF | 86004 | 303-21-049A | RESIDENTIAL | CURRENT | 35.1948333 | -111.5591269 | 2024-08-02 |
| 41356 | 8082 E PINYON TERRACE DR |   | FLAGSTAFF | 86004 | 303-21-043 | RESIDENTIAL | CURRENT | 35.1954195 | -111.5580726 | 2019-06-26 |
| 41359 | 8099 E PINYON TERRACE DR |   | FLAGSTAFF | 86004 | 303-21-048 | RESIDENTIAL | CURRENT | 35.1958195 | -111.5572167 | 2023-06-09 |
| 41362 | 8104 E PINYON TERRACE DR |   | FLAGSTAFF | 86004 | 303-21-041B | RESIDENTIAL | CURRENT | 35.1953546 | -111.5568849 | 2020-08-08 |
| 41365 | 8132 E PINYON TERRACE DR |   | FLAGSTAFF | 86004 | 303-21-039 | RESIDENTIAL | CURRENT | 35.1961174 | -111.5560095 | 2019-11-04 |
| 41368 | 8160 E PINYON TERRACE DR |   | FLAGSTAFF | 86004 | 303-21-037A | RESIDENTIAL | CURRENT | 35.1960011 | -111.5548516 | 2019-05-06 |
| 41371 | 8189 E PINYON TERRACE DR |   | FLAGSTAFF | 86004 | 303-21-035 | RESIDENTIAL | CURRENT | 35.1968452 | -111.5541005 | 2020-04-01 |
| 41374 | 8207 E PINYON TERRACE DR |   | FLAGSTAFF | 86004 | 303-21-034 | RESIDENTIAL | CURRENT | 35.1959630 | -111.5529263 | 2020-08-26 |

… (227 more rows in the original file)

## county\_building\_footprints.geojson

[Open the file](inputs/county_building_footprints.geojson) · map data, 131 KB

```
{"type":"FeatureCollection","name":"county_building_footprints","features":[{"type":"Feature","properties":{"BLDG_ID":"CB70113","APN":"303-20-052","IMP_DESC":"COMMERCIAL - WAREHOUSE SHELL","SQFT":30000,"EDIT_DATE":"2025-10-14","SOURCE":"PERMIT UPDATE"},"geometry":{"type":"Polygon","coordinates":[[[-111.52397176,35.19550925],[-111.52463646,35.19557448],[-111.52469606,35.19516526],[-111.52403137,35.19510003],[-111.52397176,35.19550925]]]}},{"type":"Feature","properties":{"BLDG_ID":"CB70115","APN":"303-23-001A","IMP_DESC":"DETACHED GARAGE","SQFT":936,"EDIT_DATE":"2020-11-03","SOURCE":"ORTHO 2020"},"geometry":{"type":"Polygon","coordinates":[[[-111.52748999,35.19884609],[-111.52759664,35.19880006],[-111.52755614,35.19873683],[-111.52744948,35.19878287],[-111.52748999,35.19884609]]]}},{"type":"Feature","properties":{"BLDG_ID":"CB70123","APN":"303-23-017B","IMP_DESC":"SINGLE FAMILY RESIDENCE","SQFT":1769,"EDIT_DATE":"2025-10-14","SOURCE":"PERMIT UPDATE"},"geometry":{"type":"Polygon","coordinates":[[[-111.55192221,35.19812331],[-111.55211626,35.1981185],[-111.55211283,35.19802513],[-111.5520158,35.19802753],[-111.55201651,35.19804676],[-111.55191948,35.19804916],[-111.55192221,35.19812331]]]}},{"type":"Feature","properties":{"BLDG_ID":"CB70124","APN":"303-21-037A","IMP_DESC":"SINGLE FAMILY RESIDENCE","SQFT":1482,"EDIT_DATE":"2020-11-03","SOURCE":"ORTHO 2020"},"geometry":{"type":"Polygon","coordinates":[[[-111.55476236,35.19604487],[-111.55493331,35.19601803],[-111.55491319,35.19593167],[-111.55482771,35.19594509],[-111.55483211,35.19596398],[-111.55474664,35.1959774],[-111.55476236,35.19604487]]]}},{"type":"Feature","properties":{"BLDG_ID":"CB70126","APN":"303-23-002","IMP_DESC":"DETACHED GARAGE","SQFT":936,"EDIT_DATE":"2020-11-03","SOURCE":"ORTHO 2020"},"geometry":{"type":"Polygon","coordinates":[[[-111.52813654,35.19933175],[-111.52824684,35.19929193],[-111.52821181,35.19922654],[-111.5281015,35.19926636],[-111.52813654,35.19933175]]]}},{"type":"Feature","properties":{"BLDG_ID":"CB70134","APN":"303-21-048","IMP_DESC":"SINGLE FAMILY RESIDENCE","SQFT":1482,"EDIT_DATE":"2023-10-09","SOURCE":"PERMIT UPDATE"},"geometry":{"type":"Polygon","coordinates":[[[-111.55716351,35.19589239],[-111.55732618,35.19584158],[-111.55728809,35.19575941],[-111.55720675,35.19578481],[-111.55721509,35.19580279],[-111.55713375,35.19582819],[-111.55716351,35.19589239]]]}},{"type":"Feature","properties":{"BLDG_ID":"CB70136","APN":"303-20-005B","IMP_DESC":"DETACHED GARAGE","SQFT":936,"EDIT_DATE":"2020-11-03","SOURCE":"ORTHO 2020"},"geometry":{"type":"Polygon","coordinates":[[[-111.43441692,35.19410525],[-111.43453554,35.1940879],[-111.43452029,35.19401758],[-111.43440166,35.19403492],[-111.43441692,35.19410525]]]}},{"type":"Feature","properties":{"BLDG_ID":"CB70139","APN":"303-20-010","IMP_DESC":"SINGLE FAMILY RESIDENCE","SQFT":1769,"EDIT_DATE":"2020-11-03","SOURCE":"ORTHO 2020"},"geometry":{"type":"Polygon","coordinates":[[[-111.45304864,35.19436211],[-111.45323481,35.19440726],[-111.45326705,35.19431767],[-111.45317396,35.19429509],[-111.45316733,35.19431354],[-111.45307424,35.19429097],[-111.45304864,35.19436211]]]}},{"type":"Feature","properties":{"BLDG_ID":"CB70145","APN":"303-23-013A","IMP_DESC":"DETACHED GARAGE","SQFT":936,"EDIT_DATE":"2020-11-03","SOURCE":"ORTHO 2020"},"geometry":{"type":"Polygon","coordinates":[[[-111.5492812,35.19862983],[-111.54939687,35.19865755],[-111.54942126,35.19858897],[-111.54930559,35.19856126],[-111.5492812,35.19862983]]]}},{"type":"Feature","properties":{"BLDG_ID":"CB70151","APN":"303-23-024","IMP_DESC":"SINGLE FAMILY RESIDENCE","SQFT":1769,"EDIT_DATE":"2020-11-03","SOURCE":"ORTHO 2020"},"geometry":{"type":"Polygon","coordinates":[[[-111.55815638,35.19806964],[-111.55832646,35.1979928],[-111.55827158,35.19791096],[-111.55818654,35.19794938],[-111.55819784,35.19796623],[-111.5581128,35.19800466],[-111.55815638,35.19806964]]]}},{"type":"Feature","properties":{"BLDG_ID":"CB70152","APN":"303-23-046","IMP_DESC":"SINGLE FAMILY RESIDENCE","SQFT":1769,"EDIT_DATE":"2020-11-03","SOURCE":"ORTHO 2020"},"geometry":{"type":"Polygon","coordinates":[[[-111.55279971,35.19210851],[-111.55274351,35.19195598],[-111.55263459,35.19198302],[-111.55266269,35.19205929],[-111.55268511,35.19205372],[-111.55271321,35.19212999],[-111.55279971,35.19210851]]]}},{"type":"Feature","properties":{"BLDG_ID":"CB70153","APN":"303-20-047","IMP_DESC":"SINGLE FAMILY RESIDENCE","SQFT":1769,"EDIT_DATE":"2020-11-03","SOURCE":"ORTHO 2020"},"geometry":{"type":"Polygon","coordinates":[[[-111.52268481,35.19673053],[-111.52287757,35.19674945],[-111.52289109,35.19665669],[-111.5227947,35.19664723],[-111.52279192,35.19666633],[-111.52269554,35.19665687],[-111.52268481,35.19673053]]]}},{"type":"Feature","properties":{"BLDG_ID":"CB70162","APN":"303-20-011","IMP_DESC":"SINGLE FAMILY RESIDENCE","SQFT":1769,"EDIT_DATE":"2023-10-09","SOURCE":"PERMIT UPDATE"},"geometry":{"type":"Polygon","coordinates":[[[-111.45307362,35.19671739],[-111.4532598,35.19676253],[-111.45329204,35.19667294],[-111.45319895,35.19665037],[-111.45319231,35.19666882],[-111.45309922,35.19664625],[-111.45307362,35.19671739]]]}},{"type":"Feature","properties":{"BLDG_ID":"CB70164","APN":"303-21-050","IMP_DESC":"MULTI-FAMILY","SQFT":5568,"EDIT_DATE":"2025-10-14","SOURCE":"PERMIT UPDATE"},"geometry":{"type":"Polygon","coordinates":[[[-111.54664114,35.19546785],[-111.54695731,35.19551489],[-111.54699194,35.19535809],[-111.54667576,35.19531104],[-111.54664114,35.19546785]]]}},{"type":"Feature","properties":{"BLDG_ID":"CB70172","APN":"303-22-005B","IMP_DESC":"STORAGE SHED","SQFT":936,"EDIT_DATE":"2020-11-03","SOURCE":"ORTHO 2020"},"geometry":{"type":"Polygon","coordinates":[[[-111.46043525,35.20024088],[-111.46055292,35.20026221],[-111.46057169,35.20019246],[-111.46045402,35.20017113],[-111.46043525,35.20024088]]]}},{"type":"Feature","properties":{"BLDG_ID":"CB70174","APN":"303-21-055","IMP_DESC":"MANUFACTURED HOME","SQFT":1769,"EDIT_DATE":"2020-11-03","SOURCE":"ORTHO 2020"},"geometry":{"type":"Polygon","coordinates":[[[-111.57247254,35.19150451],[-111.5726632,35.19147454],[-111.5726418,35.19138279],[-111.57254647,35.19139777],[-111.57255088,35.19141666],[-111.57245555,35.19143165],[-111.57247254,35.19150451]]]}},{"type":"Feature","properties":{"BLDG_ID":"CB70177","APN":"303-20-042","IMP_DESC":"SINGLE FAMILY RESIDENCE","SQFT":1769,"EDIT_DATE":"2020-11-03","SOURCE":"ORTHO 2020"},"geometry":{"type":"Polygon","coordinates":[[[-111.51891701,35.19654233],[-111.51911035,35.19652795],[-111.51910008,35.19643491],[-111.51900341,35.1964421],[-111.51900552,35.19646126],[-111.51890885,35.19646845],[-111.51891701,35.19654233]]]}},{"type":"Feature","properties":{"BLDG_ID":"CB70183","APN":"303-22-017B","IMP_DESC":"SINGLE FAMILY RESIDENCE","SQFT":1769,"EDIT_DATE":"2020-11-03","SOURCE":"ORTHO 2020"},"geometry":{"type":"Polygon","coordinates":[[[-111.46375619,35.19479202],[-111.4639356,35.19485287],[-111.46397906,35.19476654],[-111.46388935,35.19473611],[-111.46388041,35.19475389],[-111.4637907,35.19472346],[-111.46375619,35.19479202]]]}},{"type":"Feature","properties":{"BLDG_ID":"CB70184","APN":"303-22-031","IMP_DESC":"SINGLE FAMILY RESIDENCE","SQFT":1769,"EDIT_DATE":"2020-11-03","SOURCE":"ORTHO 2020"},"geometry":{"type":"Polygon","coordinates":[[[-111.49522272,35.19215156],[-111.49541279,35.19218399],[-111.49543594,35.19209252],[-111.49534091,35.19207631],[-111.49533614,35.19209514],[-111.49524111,35.19207893],[-111.49522272,35.19215156]]]}},{"type":"Feature","properties":{"BLDG_ID":"CB70188","APN":"303-21-019","IMP_DESC":"MANUFACTURED HOME","SQFT":500,"EDIT_DATE":"2020-11-03","SOURCE":"ORTHO 2020"},"geometry":{"type":"Polygon","coordinates":[[[-111.52349835,35.18921382],[-111.52348101,35.18910484],[-111.52342791,35.18911054],[-111.52343658,35.18916503],[-111.52345981,35.18916253],[-111.52346848,35.18921702],[-111.52349835,35.18921382]]]}},{"type":"Feature","properties":{"BLDG_ID":"CB70197","APN":"303-23-051","IMP_DESC":"MANUFACTURED HOME","SQFT":1769,"EDIT_DATE":"2020-11-03","SOURCE":"ORTHO 2020"},"geometry":{"type":"Polygon","coordinates":[[[-111.55584428,35.19137262],[-111.55578808,35.19122009],[-111.55567915,35.19124714],[-111.55570726,35.1913234],[-111.55572968,35.19131783],[-111.55575778,35.1913941],[-111.55584428,35.19137262]]]}},{"type":"Feature","properties":{"BLDG_ID":"CB70202","APN":"303-20-026","IMP_DESC":"LOAFING SHED","SQFT":936,"EDIT_DATE":"2020-11-03","SOURCE":"ORTHO 2020"},"geometry":{"type":"Polygon","coordinates":[[[-111.49189624,35.19328938],[-111.49201563,35.1933027],[-111.49202735,35.19323192],[-111.49190796,35.19321859],[-111.49189624,35.19328938]]]}},{"type":"Feature","properties":{"BLDG_ID":"CB70209","APN":"303-20-024","IMP_DESC":"SINGLE FAMILY RESIDENCE","SQFT":1769,"EDIT_DATE":"2020-11-03","SOURCE":"ORTHO 2020"},"geometry":{"type":"Polygon","coordinates":[[[-111.48981295,35.19372747],[-111.49000302,35.1937599],[-111.49002618,35.19366844],[-111.48993115,35.19365222],[-111.48992638,35.19367105],[-111.48983134,35.19365483],[-111.48981295,35.19372747]]]}},{"type":"Feature","properties":{"BLDG_ID":"CB70213","APN":"303-20-020","IMP_DESC":"DETACHED GARAGE","SQFT":936,"EDIT_DATE":"2020-11-03","SOURCE":"ORTHO 2020"},"geometry":{"type":"Polygon","coordinates":[[[-111.47186896,35.1959875],[-111.4719887,35.1959764],[-111.47197893,35.19590542],[-111.47185919,35.19591652],[-111.47186896,35.1959875]]]}},{"type":"Feature","properties":{"BLDG_ID":"CB70222","APN":"303-24-002","IMP_DESC":"SINGLE FAMILY RESIDENCE","SQFT":1769,"EDIT_DATE":"2020-11-03","SOURCE":"ORTHO 2020"},"geometry":{"type":"Polygon","coordinates":[[[-111.56731159,35.18898952],[-111.56749739,35.18894336],[-111.56746443,35.18885395],[-111.56737153,35.18887703],[-111.56737832,35.18889544],[-111.56728542,35.18891852],[-111.56731159,35.18898952]]]}},{"type":"Feature","properties":{"BLDG_ID":"CB70226","APN":"303-22-040","IMP_DESC":"SINGLE FAMILY RESIDENCE","SQFT":1769,"EDIT_DATE":"2020-11-03","SOURCE":"ORTHO 2020"},"geometry":{"type":"Polygon","coordinates":[[[-111.49095054,35.19760704],[-111.49114061,35.19763947],[-111.49116377,35.19754801],[-111.49106874,35.19753179],[-111.49106397,35.19755062],[-111.49096893,35.19753441],[-111.49095054,35.19760704]]]}},{"type":"Feature","properties":{"BLDG_ID":"CB70228","APN":"303-23-020","IMP_DESC":"STORAGE SHED","SQFT":936,"EDIT_DATE":"2020-11-03","SOURCE":"ORTHO 2020"},"geometry":{"type":"Polygon","coordinates":[[[-111.55527158,35.1980595],[-111.55537715,35.1980118],[-111.55533518,35.19794922],[-111.55522962,35.19799691],[-111.55527158,35.1980595]]]}},{"type":"Feature","properties":{"BLDG_ID":"CB70229","APN":"303-24-004","IMP_DESC":null,"SQFT":1769,"EDIT_DATE":"2020-11-03","SOURCE":"ORTHO 2020"},"geometry":{"type":"Polygon","coordinates":[[[-111.56979328,35.18763091],[-111.56997907,35.18758475],[-111.56994611,35.18749534],[-111.56985321,35.18751842],[-111.56986,35.18753683],[-111.5697671,35.18755991],[-111.56979328,35.18763091]]]}},{"type":"Feature","properties":{"BLDG_ID":"CB70233","APN":"303-22-006","IMP_DESC":"DETACHED GARAGE","SQFT":936,"EDIT_DATE":"2020-11-03","SOURCE":"ORTHO 2020"},"geometry":{"type":"Polygon","coordinates":[[[-111.46091032,35.20124181],[-111.46102799,35.20126314],[-111.46104675,35.20119338],[-111.46092908,35.20117206],[-111.46091032,35.20124181]]]}},{"type":"Feature","properties":{"BLDG_ID":"CB70236","APN":"303-22-022","IMP_DESC":"LOAFING SHED","SQFT":936,"EDIT_DATE":"2020-11-03","SOURCE":"ORTHO 2020"},"geometry":{"type":"Polygon","coordinates":[[[-111.47941962,35.20083019],[-111.47952932,35.20078925],[-111.4794933,35.20072422],[-111.4793836,35.20076515],[-111.47941962,35.20083019]]]}},{"type":"Feature","properties":{"BLDG_ID":"CB70241","APN":"303-22-057C","IMP_DESC":"MANUFACTURED HOME","SQFT":1769,"EDIT_DATE":"2020-11-03","SOURCE":"ORTHO 2020"},"geometry":{"type":"Polygon","coordinates":[[[-111.52128046,35.19986254],[-111.52147381,35.19984816],[-111.52146353,35.19975512],[-111.52136685,35.19976231],[-111.52136897,35.19978147],[-111.52127229,3

… (the rest is in the original file)
```

## county\_extract\_readme.txt

[Open the file](inputs/county_extract_readme.txt) · text, 1 KB

```
COUNTY GIS DATA EXTRACT - README
Request no. GIS-2026-0418      Run date 05/01/2026
Requested by: Kendrick Peak Gas Company

FILES
  county_building_footprints.geojson   building outlines
  county_address_points.csv            site address points
  county_permits_2021_2026.xlsx        Community Development permit activity

COORDINATES
  Footprints and address points are geographic, NAD83, decimal degrees.

FOOTPRINTS
  Roof outlines digitized from the 2020 ortho flight. New construction added
  from permit plans in Oct 2023 and Oct 2025. Anything finished after the last
  update is not in the layer. Outlines are removed only when a new building on
  the same lot is drawn; EDIT_DATE is the last edit of that outline.
  IMP_DESC comes from the assessor improvement record at the time of the edit.
  It can be blank and it lags changes in use. +/- 3 ft typical.

ADDRESS POINTS
  One point per assigned address or unit. Points are on the building where
  staff could see one from the ortho; on rural lots some are at the driveway.
  Match to the building on APN. STATUS CURRENT = in use for 911.
  RESERVED = number assigned to a lot, nothing built yet.

  Data are provided as is. The county makes no warranty of accuracy.
```

## county\_permits\_2021\_2026.xlsx

[Open the file](inputs/county_permits_2021_2026.xlsx) · Excel workbook, 15 KB

**Sheet: Permits**

| Coconino County Community Development - permit activity, Line 14 search area |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Permits issued or finaled 05/01/2021 through 04/30/2026. Run 05/01/2026. FINAL\_CO\_DATE is the certificate of occupancy date on permits that need one. |   |   |   |   |   |   |   |   |   |   |
| PERMIT\_NO | TYPE | SITE\_ADDRESS | APN | WORK\_DESC | ISSUED | STATUS | FINAL\_CO\_DATE | OCC\_GROUP | OCC\_LOAD | REMARKS |
| BP20-0116 | NEW RES | 1878 S WINDMILL RD | 303-22-014 | NEW SFR | 2020-09-05 | FINALED | 2021-08-27 | R-3 |   |   |
| BP20-0132 | NEW RES | 1892 S WINDMILL RD | 303-22-015 | NEW SFR, 4BR | 2020-10-29 | FINALED | 2021-08-13 | R-3 |   |   |
| BP20-0140 | NEW RES | 3152 N BASALT AVE | 303-23-009C | NEW SFR, 4BR | 2020-11-20 | FINALED | 2021-09-24 | R-3 |   |   |
| BP21-0115 | NEW RES | 8269 E OBSIDIAN LOOP | 303-21-046 | NEW MFG HOME ON PERM FOUNDATION | 2021-01-06 | FINALED | 2021-11-04 | R-3 |   |   |
| BP21-0129 | NEW RES | 2514 S METER LN | 303-23-060 | NEW SFR | 2021-04-07 | FINALED | 2022-03-05 | R-3 |   |   |
| BP21-0141 | ACCESSORY | 3126 N BASALT AVE | 303-23-007 | DETACHED GARAGE 24X30 | 2021-05-25 | FINALED | 2021-06-24 |   |   |   |
| BP21-0159 | NEW COMM | 11480 E BALLFIELD RD | 303-20-022 | CHAPEL, 120 SEATS | 2021-06-19 | FINALED | 2022-05-20 | A-3 | 142 |   |
| BP21-0175 | GRADING | 12772 E JUNIPER WELLS RD | 303-20-013A | DRIVEWAY &amp; CULVERT | 2021-07-05 | EXPIRED |   |   |   |   |
| BP21-0178 | MECH | 4379 N COWPUNCHER TRL | 303-22-002 | FURNACE REPLACEMENT | 2021-07-14 | FINALED | 2021-10-05 |   |   |   |
| BP21-0181 | NEW RES | 12808 E JUNIPER WELLS RD | 303-20-011 | NEW SFR | 2021-07-24 | FINALED | 2022-06-14 | R-3 |   |   |
| BP21-0196 | ADDITION | 8093 E OBSIDIAN LOOP | 303-21-042 | BEDROOM ADDITION 280 SF | 2021-08-14 | FINALED | 2021-10-02 |   |   |   |
| BP21-0208 | NEW RES | 3913 N BUGLE CALL RD | 303-22-051 | NEW SFR 3BR/2BA W/ ATT GARAGE | 2021-09-04 | FINALED | 2022-08-31 | R-3 |   |   |
| BP21-0217 | RE-ROOF | 12772 E JUNIPER WELLS RD | 303-20-013A | TEAR OFF &amp; RE-ROOF | 2021-09-04 | FINALED | 2022-02-14 |   |   |   |
| BP21-0227 | SOLAR | 11780 E BALLFIELD RD | 303-20-020 | ROOF MT PV 7.2 KW | 2021-09-09 | EXPIRED |   |   |   |   |
| BP21-0232 | ACCESSORY | 8353 E OBSIDIAN LOOP | 303-21-023 | STORAGE BLDG 12X20 | 2021-09-09 | FINALED | 2021-10-13 |   |   |   |
| BP21-0245 | NEW RES | 8184 E OBSIDIAN LOOP | 303-21-047 | NEW SFR | 2021-09-24 | FINALED | 2022-09-23 | R-3 |   |   |
| BP21-0258 | SOLAR | 14055 E WINONA TAP RD | 303-20-003 | ROOF MT PV 7.2 KW | 2021-09-27 | FINALED | 2022-01-18 |   |   |   |
| BP21-0265 | NEW RES | 2900 S TUFF RING RD | 303-23-031 | NEW SFR | 2021-10-05 | FINALED | 2022-07-21 | R-3 |   |   |
| BP21-0271 | SOLAR | 5240 N TAP VIEW RD | 303-24-009C | ROOF MT PV 7.2 KW | 2021-11-15 | FINALED | 2022-04-19 |   |   |   |
| BP21-0274 | RE-ROOF | 5200 N TAP VIEW RD | 303-24-006 | TEAR OFF &amp; RE-ROOF | 2021-11-18 | FINALED | 2022-03-03 |   |   |   |
| BP21-0293 | ADDITION | 8274 E OBSIDIAN LOOP | 303-21-029B | COVERED DECK | 2021-11-27 | FINALED | 2022-04-14 |   |   |   |
| BP21-0304 | ADDITION | 3200 S TUFF RING RD | 303-23-054 | COVERED DECK | 2021-12-04 | FINALED | 2022-04-02 |   |   |   |
| BP22-0121 | RE-ROOF | 7262 E CITY GATE RD | 303-21-055 | TEAR OFF &amp; RE-ROOF | 2022-01-08 | FINALED | 2022-03-29 |   |   |   |
| BP22-0130 | SEPTIC | 8221 E OBSIDIAN LOOP | 303-21-033C | SEPTIC REPLACEMENT | 2022-01-17 | FINALED | 2022-07-01 |   |   |   |
| BP22-0141 | ACCESSORY | 2417 S LAVA BED LN | 303-22-036 | STORAGE BLDG 12X20 | 2022-01-29 | FINALED | 2022-07-14 |   |   |   |
| BP22-0157 | NEW RES | 3218 N BASALT AVE | 303-23-014 | NEW SFR | 2022-03-27 | FINALED | 2022-12-30 | R-3 |   |   |
| BP22-0165 | SEPTIC | 2352 S LAVA BED LN | 303-22-031 | SEPTIC REPLACEMENT | 2022-03-27 | FINALED | 2022-05-21 |   |   |   |
| BP22-0183 | NEW RES | 3251 S TUFF RING RD | 303-23-058 | NEW SFR 3BR/2BA W/ ATT GARAGE | 2022-04-03 | FINALED | 2022-12-09 | R-3 |   |   |
| BP22-0202 | MECH | 4679 N SCORIA RD | 303-22-024 | FURNACE REPLACEMENT | 2022-04-24 | EXPIRED |   |   |   |   |
| BP22-0210 | RE-ROOF | 8050 E OBSIDIAN LOOP | 303-21-045C | TEAR OFF &amp; RE-ROOF | 2022-05-10 | FINALED | 2022-08-05 |   |   |   |
| BP22-0219 | MECH | 1853 S WINDMILL RD | 303-22-012 | GAS LINE / LP CONVERSION | 2022-05-22 | FINALED | 2022-08-01 |   |   |   |
| BP22-0238 | RE-ROOF | 2992 S TUFF RING RD | 303-23-038 | TEAR OFF &amp; RE-ROOF | 2022-06-12 | FINALED | 2022-11-22 |   |   |   |
| BP22-0251 | NEW RES | 2553 S METER LN | 303-24-003 | NEW SFR | 2022-07-04 | FINALED | 2023-06-16 | R-3 |   |   |
| BP22-0268 | ADDITION | 3205 N BASALT AVE | 303-23-013A | COVERED DECK | 2022-07-09 | FINALED | 2022-10-04 |   |   |   |
| BP22-0286 | SEPTIC | 2514 S METER LN | 303-23-060 | SEPTIC REPLACEMENT | 2022-07-16 | EXPIRED |   |   |   |   |
| BP22-0299 | NEW RES | 8099 E PINYON TERRACE DR | 303-21-048 | NEW SFR 3BR/2BA W/ ATT GARAGE | 2022-07-24 | FINALED | 2023-06-09 | R-3 |   |   |
| BP22-0318 | MECH | 2514 S METER LN | 303-23-060 | FURNACE REPLACEMENT | 2022-07-25 | FINALED | 2022-09-30 |   |   |   |
| BP22-0321 | DEMO | 10660 E RIMROCK ACRES DR | 303-20-032 | DEMO FIRE-DAMAGED RESIDENCE, ANTELOPE TANK FIRE | 2022-08-06 | FINALED | 2022-10-09 |   |   |   |
| BP22-0339 | DEMO | 10885 E RIMROCK ACRES DR | 303-20-025A | DEMO FIRE-DAMAGED RESIDENCE, ANTELOPE TANK FIRE | 2022-08-10 | FINALED | 2022-10-14 |   |   |   |
| BP22-0348 | DEMO | 10812 E RIMROCK ACRES DR | 303-20-027 | DEMO FIRE-DAMAGED RESIDENCE, ANTELOPE TANK FIRE | 2022-08-15 | FINALED | 2022-10-11 |   |   |   |
| BP22-0365 | DEMO | 10713 E RIMROCK ACRES DR | 303-20-030 | DEMO FIRE-DAMAGED RESIDENCE, ANTELOPE TANK FIRE | 2022-08-24 | FINALED | 2022-10-14 |   |   |   |
| BP22-0380 | NEW RES | 4339 N COWPUNCHER TRL | 303-21-059 | NEW MFG HOME ON PERM FOUNDATION | 2022-08-27 | FINALED | 2023-08-01 | R-3 |   |   |
| BP22-0386 | NEW RES | 12641 E WELLS FARM LN | 303-20-016 | NEW SFR | 2022-10-11 | FINALED | 2023-08-18 | R-3 |   |   |
| BP22-0390 | GRADING | 11780 E BALLFIELD RD | 303-20-020 | DRIVEWAY &amp; CULVERT | 2022-10-15 | FINALED | 2023-02-13 |   |   |   |
| BP22-0394 | MECH | 4070 N BUGLE CALL RD | 303-23-003 | GAS LINE / LP CONVERSION | 2022-11-01 | FINALED | 2023-03-17 |   |   |   |
| BP23-0116 | NEW RES | 4192 N FIRELINE DR | 303-22-046 | NEW MFG HOME ON PERM FOUNDATION | 2023-01-02 | FINALED | 2023-10-15 | R-3 |   |   |
| BP23-0134 | ADDITION | 3200 S TUFF RING RD | 303-23-054 | COVERED DECK | 2023-01-02 | FINALED | 2023-04-21 |   |   |   |
| BP23-0144 | ACCESSORY | 3927 N BUGLE CALL RD | 303-22-052 | DETACHED GARAGE 24X30 | 2023-01-03 | FINALED | 2023-02-15 |   |   |   |
| BP23-0159 | NEW RES | 10885 E RIMROCK ACRES DR | 303-20-025A | REBUILD SFR AFTER FIRE, 3BR | 2023-01-05 | FINALED | 2023-11-09 | R-3 |   |   |
| BP23-0171 | GRADING | 2926 S TUFF RING RD | 303-23-033C | DRIVEWAY &amp; CULVERT | 2023-02-04 | FINALED | 2023-03-01 |   |   |   |
| BP23-0175 | ACCESSORY | 3239 S TUFF RING RD | 303-23-057C | STORAGE BLDG 12X20 | 2023-03-04 | FINALED | 2023-07-01 |   |   |   |
| BP23-0194 | MECH | 3126 N BASALT AVE | 303-23-007 | GAS LINE / LP CONVERSION | 2023-03-07 | FINALED | 2023-06-23 |   |   |   |
| BP23-0200 | NEW RES | 2430 S LAVA BED LN | 303-22-037A | NEW SFR | 2023-04-02 | FINALED | 2024-02-06 | R-3 |   |   |
| BP23-0211 | NEW COMM | 2140 N CALDERA WAY | 303-21-050 | CALDERA WAY APTS LEASING OFFICE/CLUBHOUSE | 2023-04-14 | FINALED | 2024-02-16 | B | 38 | STAFFED OFFICE M-SAT |
| BP23-0221 | MECH | 8160 E PINYON TERRACE DR | 303-21-037A | FURNACE REPLACEMENT | 2023-04-26 | FINALED | 2023-09-14 |   |   |   |
| BP23-0229 | NEW MULTI | 2150 N CALDERA WAY | 303-21-050 | CALDERA WAY APTS BLDG A, 2-STORY, 4 UNITS | 2023-05-12 | FINALED | 2024-02-16 | R-2 |   |   |
| BP23-0237 | NEW RES | 4301 N COWPUNCHER TRL | 303-21-056 | NEW MFG HOME ON PERM FOUNDATION | 2023-05-14 | FINALED | 2024-06-03 | R-3 |   |   |

… (86 more rows in the original file)
