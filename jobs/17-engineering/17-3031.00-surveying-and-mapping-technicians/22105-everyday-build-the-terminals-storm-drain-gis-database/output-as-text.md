# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## EBMT\_Storm.gpkg

[Open the file](output/EBMT_Storm.gpkg) · map data, 412 KB

**Table: structures** (70 rows)

| fid | geom | structure\_id | old\_no | structure\_type | status | removed\_month | rim\_elev | outfall\_invert\_elev | bottom\_elev | bottom\_md\_ft | bottom\_md\_raw | shot\_elev | shot\_basis | survey\_pt | survey\_date |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | OF-001 |   | OF | active |   |   | -0.86 |   |   |   | -0.86 | outfall\_invert | 1002 | 2026-09-14 |
| 2 | (binary) | S1-02 | CB-1 | DI | active |   | 7.95 |   | 2.8 | 5.15 | 5.15 | 7.95 | rim | 1003 | 2026-09-14 |
| 3 | (binary) | S1-01 | MH-1 | MH | active |   | 8.26 |   | -0.89 | 9.15 | 9.15 | 8.26 | rim | 1004 | 2026-09-14 |
| 4 | (binary) | S1-05 | CB-3 | DI | active |   | 8.57 |   | 4.07 | 4.5 | 4.5 | 8.57 | rim | 1006 | 2026-09-14 |
| 5 | (binary) | S1-03 | MH-2 | MH | active |   | 8.79 |   | -0.16 | 8.95 | 8.95 | 8.79 | rim | 1007 | 2026-09-14 |
| 6 | (binary) | S1-04 | CB-2 | DI | active |   | 8.53 |   | 4.08 | 4.45 | 4.45 | 8.53 | rim | 1008 | 2026-09-14 |
| 7 | (binary) | S1-06 | MH-3 | MH | active |   | 9.39 |   | 0.69 | 8.7 | 8.7 | 9.39 | rim | 1009 | 2026-09-14 |
| 8 | (binary) | S1-07 | CB-4 | DI | active |   | 9.03 |   | 4.38 | 4.65 | 4.65 | 9.03 | rim | 1011 | 2026-09-14 |
| 9 | (binary) | S1-08 | CB-5 | DI | active |   | 9.32 |   | 3.72 | 5.6 | 5.6 | 9.32 | rim | 1012 | 2026-09-14 |
| 10 | (binary) | S1-09 | CB-6 | DI | active |   | 9.86 |   | 5.16 | 4.7 | 4.7 | 9.86 | rim | 1013 | 2026-09-14 |
| 11 | (binary) | S1-10 | CB-7 | DI | active |   | 9.92 |   | 5.52 | 4.4 | 4.4 | 9.92 | rim | 1014 | 2026-09-14 |
| 12 | (binary) | S1-11 | CB-8 | DI | active |   | 10.29 |   | 6.84 | 3.45 | 3.45 | 10.29 | rim | 1016 | 2026-09-14 |
| 13 | (binary) | OF-002 |   | OF | active |   |   | -1.12 |   |   |   | -1.12 | outfall\_invert | 2002 | 2026-09-15 |
| 14 | (binary) | S2-02 | CB-9 | DI | active |   | 8.16 |   | 3.16 | 5 | 5 | 8.16 | rim | 2003 | 2026-09-15 |
| 15 | (binary) | S2-01 | MH-4 | MH | active |   | 8.41 |   | -1.09 | 9.5 | 9.5 | 8.41 | rim | 2004 | 2026-09-15 |

… (55 more rows and more columns in the original file)

**Table: pipes** (63 rows)

| fid | geom | pipe\_id | up\_structure\_id | dn\_structure\_id | status | size\_in | span\_in | dn\_size\_in | material | size\_basis | up\_invert\_elev | dn\_invert\_elev | length\_ft | fall\_ft | slope\_pct |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | S1-02\_S1-01 | S1-02 | S1-01 | active | 15 |   |   | RCP | both\_ends | 3.95 | 3.21 | 134.7 | 0.74 | 0.55 |
| 2 | (binary) | S1-01\_OF-001 | S1-01 | OF-001 | active | 30 |   |   | RCP | both\_ends | -0.74 | -0.86 | 44.8 | 0.12 | 0.27 |
| 3 | (binary) | S1-05\_S1-03 | S1-05 | S1-03 | active | 15 |   |   | RCP | both\_ends | 5.02 | 3.79 | 146.8 | 1.23 | 0.84 |
| 4 | (binary) | S1-03\_S1-01 | S1-03 | S1-01 | active | 30 |   |   | RCP | both\_ends | -0.01 | -0.64 | 250 | 0.63 | 0.25 |
| 5 | (binary) | S1-04\_S1-03 | S1-04 | S1-03 | active | 15 |   |   | RCP | both\_ends | 4.78 | 4.14 | 143.6 | 0.64 | 0.45 |
| 6 | (binary) | S1-06\_S1-03 | S1-06 | S1-03 | active | 24 |   |   | RCP | both\_ends | 0.74 | 0.04 | 263.3 | 0.7 | 0.27 |
| 7 | (binary) | S1-07\_S1-06 | S1-07 | S1-06 | active | 15 |   |   | RCP | both\_ends | 5.03 | 5.39 | 161.1 | -0.36 | -0.22 |
| 8 | (binary) | S1-08\_S1-06 | S1-08 | S1-06 | active | 18 |   |   | RCP | both\_ends | 4.42 | 3.29 | 143.6 | 1.13 | 0.79 |
| 9 | (binary) | S1-09\_S1-08 | S1-09 | S1-08 | active | 18 |   |   | RCP | both\_ends | 5.71 | 4.52 | 199.6 | 1.19 | 0.6 |
| 10 | (binary) | S1-10\_S1-09 | S1-10 | S1-09 | active | 15 |   |   | CMP | both\_ends | 6.57 | 5.81 | 146.6 | 0.76 | 0.52 |
| 11 | (binary) | S1-11\_S1-09 | S1-11 | S1-09 | active | 15 |   |   | CMP | both\_ends | 7.74 | 5.81 | 217.5 | 1.93 | 0.89 |
| 12 | (binary) | S2-02\_S2-01 | S2-02 | S2-01 | active | 15 |   |   | RCP | both\_ends | 3.96 | 2.91 | 144.7 | 1.05 | 0.73 |
| 13 | (binary) | S2-01\_OF-002 | S2-01 | OF-002 | active | 36 |   |   | RCP | both\_ends | -0.99 | -1.12 | 45.5 | 0.13 | 0.29 |
| 14 | (binary) | S2-03\_S2-01 | S2-03 | S2-01 | active | 15 |   |   | RCP | both\_ends | 4.01 | 3.31 | 140.7 | 0.7 | 0.5 |
| 15 | (binary) | S2-05\_S2-04 | S2-05 | S2-04 | active | 15 |   |   | RCP | both\_ends | 4.39 | 4.85 | 160.3 | -0.46 | -0.29 |

… (48 more rows and more columns in the original file)

**Table: drainage\_areas** (5 rows)

| fid | geom | drainage\_area\_id | outfall\_id | area\_ac | area\_ac\_calc | impervious\_pct | industrial\_activity | revised\_date |
|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | DA-001 | OF-001 | 15 | 15 | 88 | Breakbulk storage, Warehouse 1 | 2026-09-28 |
| 2 | (binary) | DA-002 | OF-002 | 15.2 | 15.25 | 95 | Container yard, reefer racks | 2026-09-28 |
| 3 | (binary) | DA-003 | OF-003 | 21 | 20.96 | 93 | Equipment shop, wash pad, fuel rack, container yard | 2026-09-28 |
| 4 | (binary) | DA-004 | OF-004 | 14.8 | 14.77 | 96 | Berth 2, Sheds 2 and 3, transload | 2026-09-28 |
| 5 | (binary) | DA-005 | OF-005 | 10.9 | 10.88 | 81 | Main gate, scale house, employee parking | 2026-09-28 |

**Table: outfalls** (5 rows)

| fid | outfall\_id | receiving\_water | sampling | sampling\_note | swppp\_lat | swppp\_lon |
|---|---|---|---|---|---|---|
| 1 | OF-001 | Elizabeth River, Eastern Branch | not\_sampled | Substantially identical to 002 | 36.8359 | -76.2595 |
| 2 | OF-002 | Elizabeth River, Eastern Branch | semiannual |   | 36.8357 | -76.2576 |
| 3 | OF-003 | Elizabeth River, Eastern Branch | semiannual |   | 36.8354 | -76.2555 |
| 4 | OF-004 | Elizabeth River, Eastern Branch | semiannual |   | 36.8351 | -76.2534 |
| 5 | OF-005 | Elizabeth River, Eastern Branch | semiannual |   | 36.8349 | -76.2519 |

**Table: connections** (7 rows)

| fid | connection\_id | structure\_id | connection\_type | compass\_side | size\_in | material | invert\_elev | remarks |
|---|---|---|---|---|---|---|---|---|
| 1 | S1-08\_C | S1-08 | roof\_leader | W | 8 | PVC | 6.22 | Warehouse 1, S downspouts |
| 2 | S1-09\_D | S1-09 | roof\_leader | W | 8 | PVC | 6.56 | Warehouse 1, N downspouts |
| 3 | S2-06\_B | S2-06 | plugged\_stub | E | 15 | CMP | 4.34 | brick &amp; mortar plug, dry. Old line to pier shed? |
| 4 | S3-14\_B | S3-14 | roof\_leader | E | 10 | PVC | 6.94 | Equip. shop |
| 5 | S3-19\_B | S3-19 | city\_line | N | 24 | RCP | 2.07 | from City MH in street, not ours, not opened. Trickle flow |
| 6 | S4-08\_B | S4-08 | roof\_leader | S | 8 | PVC | 6.43 | Shed 2 |
| 7 | S4-09\_B | S4-09 | roof\_leader | S | 8 | PVC | 6.67 | Shed 3 |

**Table: pipe\_measurements** (133 rows)

| fid | measurement\_id | structure\_id | pipe\_id | connection\_id | pipe\_direction | compass\_side | size\_raw | material\_raw | md\_raw | md\_ft | invert\_elev | to\_from\_raw | remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | OF-001\_A | OF-001 | S1-01\_OF-001 |   | IN | N | 30 | RCP | shot |   | -0.86 | S1-01 | inv is pt 1002 |
| 2 | S1-02\_A | S1-02 | S1-02\_S1-01 |   | OUT | E | 15 | RCP | 4 | 4 | 3.95 | S1-01 |   |
| 3 | S1-01\_A | S1-01 | S1-01\_OF-001 |   | OUT | S | 30 | RCP | 9 | 9 | -0.74 | OF-001 |   |
| 4 | S1-01\_B | S1-01 | S1-02\_S1-01 |   | IN | W | 15 | RCP | 5.05 | 5.05 | 3.21 | S1-02 |   |
| 5 | S1-01\_C | S1-01 | S1-03\_S1-01 |   | IN | N | 30 | RCP | 8.9 | 8.9 | -0.64 | S1-03 |   |
| 6 | S1-05\_A | S1-05 | S1-05\_S1-03 |   | OUT | E | 15 | RCP | 3.55 | 3.55 | 5.02 | S1-03 |   |
| 7 | S1-03\_A | S1-03 | S1-03\_S1-01 |   | OUT | S | 30 | RCP | 8.8 | 8.8 | -0.01 | S1-01 |   |
| 8 | S1-03\_B | S1-03 | S1-04\_S1-03 |   | IN | E | 15 | rcp | 4.65 | 4.65 | 4.14 | S1-04 |   |
| 9 | S1-03\_C | S1-03 | S1-05\_S1-03 |   | IN | W | 15 | RCP | 5 | 5 | 3.79 | S1-05 |   |
| 10 | S1-03\_D | S1-03 | S1-06\_S1-03 |   | IN | N | 24 | RCP | 8.75 | 8.75 | 0.04 | S1-06 |   |
| 11 | S1-04\_A | S1-04 | S1-04\_S1-03 |   | OUT | W | 15 | RCP | 3.75 | 3.75 | 4.78 | S1-03 |   |
| 12 | S1-06\_A | S1-06 | S1-06\_S1-03 |   | OUT | S | 24 | RCP | 8.65 | 8.65 | 0.74 | S1-03 |   |
| 13 | S1-06\_B | S1-06 | S1-07\_S1-06 |   | IN | E | 15 | RCP | 4 | 4 | 5.39 | S1-07 |   |
| 14 | S1-06\_C | S1-06 | S1-08\_S1-06 |   | IN | N | 18 | RCP | 6.1 | 6.1 | 3.29 | S1-08 |   |
| 15 | S1-07\_A | S1-07 | S1-07\_S1-06 |   | OUT | W | 15 | RCP | 4 | 4 | 5.03 | S1-06 | standing water in pipe, looks like it falls the wrong way |

… (118 more rows in the original file)

**Table: inspections** (68 rows)

| fid | structure\_id | inspection\_date | inspected\_by | opened | condition | sediment\_in | remarks |
|---|---|---|---|---|---|---|---|
| 1 | OF-001 | 2026-09-14 | L. Boyd, P. Vasquez | 1 | 3 |   | Through bulkhead, sheet pile |
| 2 | S1-02 | 2026-09-14 | L. Boyd, P. Vasquez | 1 | 2 | 0 |   |
| 3 | S1-01 | 2026-09-14 | L. Boyd, P. Vasquez | 1 | 2 | 0 |   |
| 4 | S1-05 | 2026-09-14 | L. Boyd, P. Vasquez | 1 | 2 | 3 |   |
| 5 | S1-03 | 2026-09-14 | L. Boyd, P. Vasquez | 1 | 3 | 0 |   |
| 6 | S1-04 | 2026-09-14 | L. Boyd, P. Vasquez | 1 | 3 | 6 |   |
| 7 | S1-06 | 2026-09-14 | L. Boyd, P. Vasquez | 1 | 1 | 0 |   |
| 8 | S1-07 | 2026-09-14 | L. Boyd, P. Vasquez | 1 | 4 | 2 | Grate 2/3 blocked w/ dunnage |
| 9 | S1-08 | 2026-09-14 | L. Boyd, P. Vasquez | 1 | 2 | 6 |   |
| 10 | S1-09 | 2026-09-14 | L. Boyd, P. Vasquez | 1 | 2 | 6 |   |
| 11 | S1-10 | 2026-09-14 | L. Boyd, P. Vasquez | 1 | 5 | 2 | Frame loose |
| 12 | S1-11 | 2026-09-14 | L. Boyd, P. Vasquez | 1 | 4 | 10 | Sed. up to pipe invert |
| 13 | OF-002 | 2026-09-15 | L. Boyd, P. Vasquez | 1 | 1 |   |   |
| 14 | S2-02 | 2026-09-15 | L. Boyd, P. Vasquez | 1 | 3 | 1 |   |
| 15 | S2-01 | 2026-09-15 | L. Boyd, P. Vasquez | 1 | 3 | 0 |   |

… (53 more rows in the original file)

**Table: cleaning\_log** (180 rows)

| fid | work\_order | work\_date | work\_type | structure\_id | pipe\_id | depth\_in | crew | remarks | structure\_raw | match\_basis | match\_note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | W24-0104 | 2024-02-14 | VAC | S3-10 |   | 10 | Vac-Tek | pumped out, manifest on file | OWS-1 | matched |   |
| 2 | W24-0108 | 2024-03-06 | VAC | S1-02 |   | 7 | RT/MB |   | CB1 | matched |   |
| 3 | W24-0110 | 2024-03-07 | VAC | S1-07 |   | 7 | GS/RT |   | CB-4 | matched |   |
| 4 | W24-0114 | 2024-03-12 | VAC | S1-08 |   | 6 | Vac-Tek |   | CB-5 | matched |   |
| 5 | W24-0117 | 2024-03-13 | VAC | S1-11 |   | 5 | GS/RT |   | CB-8 | matched |   |
| 6 | W24-0120 | 2024-03-14 | VAC | S1-04 |   | 7 | GS/MB | leaves | CB 2 | matched |   |
| 7 | W24-0124 | 2024-03-14 | VAC | S1-05 |   | 7 | GS/RT | pallet scraps | CB3 | matched |   |
| 8 | W24-0126 | 2024-03-14 | VAC | S1-10 |   | 4 | RT/MB |   | CB7 | matched |   |
| 9 | W24-0129 | 2024-03-14 | VAC | S2-05 |   | 4 | Vac-Tek |   | CB 11 | matched |   |
| 10 | W24-0132 | 2024-03-14 | VAC | S2-11 |   | 6 | Vac-Tek |   | CB 15 | matched |   |
| 11 | W24-0136 | 2024-03-15 | VAC | S2-06 |   | 3 | GS/MB |   | CB-12 | matched |   |
| 12 | W24-0140 | 2024-03-15 | VAC | S2-12 |   | 9 | GS/MB | pallet scraps | cb-16 | matched |   |
| 13 | W24-0144 | 2024-03-15 | VAC | S2-13 |   | 4 | Vac-Tek | strapping &amp; plastic | CB-16A | matched |   |
| 14 | W24-0146 | 2024-03-19 | VAC | S2-14 |   | 9 | Vac-Tek |   | cb-17 | matched |   |
| 15 | W24-0147 | 2024-03-20 | VAC | S2-08 |   | 7 | GS/RT |   | CB 13 | matched |   |

… (165 more rows in the original file)

**Table: cleaning\_intervals** (7 rows)

| fid | structure\_type | interval\_months | counts\_as\_cleaned |
|---|---|---|---|
| 1 | DI | 12 | Vacuumed to hard bottom (VAC) |
| 2 | MH |   |   |
| 3 | JB |   |   |
| 4 | TD | 12 | Vacuumed to hard bottom (VAC) |
| 5 | OWS | 6 | Pumped out (VAC) |
| 6 | WQ | 6 | Pumped out (VAC) |
| 7 | OF |   |   |

**Table: report\_settings** (1 rows)

| fid | as\_of\_date | note |
|---|---|---|
| 1 | 2026-10-01 | Overdue list is run as of this date. Change it each quarter. |

**Table: survey\_shots** (73 rows)

| fid | survey\_pt | northing\_ft | easting\_ft | elev\_ft | description\_raw | structure\_id | shot\_role |
|---|---|---|---|---|---|---|---|
| 1 | 1002 | 3,471,590.46 | 12,138,557.37 | -0.86 | SDOF INV OF-001 | OF-001 | location |
| 2 | 1003 | 3,471,664.37 | 12,138,433.88 | 7.95 | SDDI S1-02 | S1-02 | location |
| 3 | 1004 | 3,471,634.56 | 12,138,565.24 | 8.26 | SDMH S1-01 | S1-01 | location |
| 4 | 1006 | 3,471,912.23 | 12,138,460.01 | 8.57 | SDDI S1-05 | S1-05 | location |
| 5 | 1007 | 3,471,881.56 | 12,138,603.56 | 8.79 | SDMH S1-03 | S1-03 | location |
| 6 | 1008 | 3,471,856.76 | 12,138,744.99 | 8.53 | SDDI S1-04 | S1-04 | location |
| 7 | 1009 | 3,472,142.60 | 12,138,637.65 | 9.39 | SDMH S1-06 | S1-06 | location |
| 8 | 1011 | 3,472,114.63 | 12,138,796.33 | 9.03 | SDDI S1-07 | S1-07 | location |
| 9 | 1012 | 3,472,276.72 | 12,138,688.84 | 9.32 | SDDI S1-08 | S1-08 | location |
| 10 | 1013 | 3,472,474.29 | 12,138,717.22 | 9.86 | SDDI S1-09 | S1-09 | location |
| 11 | 1014 | 3,472,458.20 | 12,138,862.97 | 9.92 | SDDI S1-10 | S1-10 | location |
| 12 | 1016 | 3,472,690.72 | 12,138,738.92 | 10.29 | SDDI S1-11 | S1-11 | location |
| 13 | 2002 | 3,471,517.68 | 12,139,102.53 | -1.12 | SDOF INV OF-002 | OF-002 | location |
| 14 | 2003 | 3,471,594.43 | 12,138,969.97 | 8.16 | SDDI S2-02 | S2-02 | location |
| 15 | 2004 | 3,471,562.34 | 12,139,111.03 | 8.41 | SDMH S2-01 | S2-01 | location |

… (58 more rows in the original file)

**Table: layer\_styles** (10 rows)

| id | f\_table\_catalog | f\_table\_schema | f\_table\_name | f\_geometry\_column | styleName | styleQML | styleSLD | useAsDefault | description | owner | ui | update\_time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 |   |   | structures | geom | default | &lt;!DOCTYPE qgis PUBLIC 'http://mrcc.com/qgis.dtd' 'SYSTEM'&gt;&lt;qgis version="3.28.0" labelsEnabled="1" styleCategories="Symbology\|Labeling\|Fields"&gt;&lt;renderer-v2 type="categorizedSymbol" attr="structure\_type" symbollevels="0" enableorderby="0" … |   | 1 | Default style |   |   | 2026-12-11T17:26:21.255Z |
| 2 |   |   | v\_outfall\_structures | geom | default | &lt;!DOCTYPE qgis PUBLIC 'http://mrcc.com/qgis.dtd' 'SYSTEM'&gt;&lt;qgis version="3.28.0" labelsEnabled="1" styleCategories="Symbology\|Labeling\|Fields"&gt;&lt;renderer-v2 type="categorizedSymbol" attr="structure\_type" symbollevels="0" enableorderby="0" … |   | 1 | Default style |   |   | 2026-12-11T17:26:21.256Z |
| 3 |   |   | pipes | geom | default | &lt;!DOCTYPE qgis PUBLIC 'http://mrcc.com/qgis.dtd' 'SYSTEM'&gt;&lt;qgis version="3.28.0" labelsEnabled="0" styleCategories="Symbology\|Labeling\|Fields"&gt;&lt;renderer-v2 type="singleSymbol" symbollevels="0" enableorderby="0" forceraster="0"&gt;&lt;symbols&gt;&lt;symbol type="line" name="0" … |   | 1 | Default style |   |   | 2026-12-11T17:26:21.256Z |
| 4 |   |   | v\_outfall\_pipes | geom | default | &lt;!DOCTYPE qgis PUBLIC 'http://mrcc.com/qgis.dtd' 'SYSTEM'&gt;&lt;qgis version="3.28.0" labelsEnabled="0" styleCategories="Symbology\|Labeling\|Fields"&gt;&lt;renderer-v2 type="singleSymbol" symbollevels="0" enableorderby="0" forceraster="0"&gt;&lt;symbols&gt;&lt;symbol type="line" name="0" … |   | 1 | Default style |   |   | 2026-12-11T17:26:21.257Z |
| 5 |   |   | v\_pipe\_slopes | geom | default | &lt;!DOCTYPE qgis PUBLIC 'http://mrcc.com/qgis.dtd' 'SYSTEM'&gt;&lt;qgis version="3.28.0" labelsEnabled="0" styleCategories="Symbology\|Labeling\|Fields"&gt;&lt;renderer-v2 type="singleSymbol" symbollevels="0" enableorderby="0" forceraster="0"&gt;&lt;symbols&gt;&lt;symbol type="line" name="0" … |   | 1 | Default style |   |   | 2026-12-11T17:26:21.257Z |
| 6 |   |   | v\_pipes\_wrong\_way | geom | default | &lt;!DOCTYPE qgis PUBLIC 'http://mrcc.com/qgis.dtd' 'SYSTEM'&gt;&lt;qgis version="3.28.0" labelsEnabled="1" styleCategories="Symbology\|Labeling\|Fields"&gt;&lt;renderer-v2 type="singleSymbol" symbollevels="0" enableorderby="0" forceraster="0"&gt;&lt;symbols&gt;&lt;symbol type="line" name="0" … |   | 1 | Default style |   |   | 2026-12-11T17:26:21.257Z |
| 7 |   |   | drainage\_areas | geom | default | &lt;!DOCTYPE qgis PUBLIC 'http://mrcc.com/qgis.dtd' 'SYSTEM'&gt;&lt;qgis version="3.28.0" labelsEnabled="1" styleCategories="Symbology\|Labeling\|Fields"&gt;&lt;renderer-v2 type="singleSymbol" symbollevels="0" enableorderby="0" forceraster="0"&gt;&lt;symbols&gt;&lt;symbol type="fill" name="0" … |   | 1 | Default style |   |   | 2026-12-11T17:26:21.258Z |
| 8 |   |   | v\_outfall\_summary | geom | default | &lt;!DOCTYPE qgis PUBLIC 'http://mrcc.com/qgis.dtd' 'SYSTEM'&gt;&lt;qgis version="3.28.0" labelsEnabled="1" styleCategories="Symbology\|Labeling\|Fields"&gt;&lt;renderer-v2 type="singleSymbol" symbollevels="0" enableorderby="0" forceraster="0"&gt;&lt;symbols&gt;&lt;symbol type="fill" name="0" … |   | 1 | Default style |   |   | 2026-12-11T17:26:21.258Z |
| 9 |   |   | v\_overdue\_cleaning | geom | default | &lt;!DOCTYPE qgis PUBLIC 'http://mrcc.com/qgis.dtd' 'SYSTEM'&gt;&lt;qgis version="3.28.0" labelsEnabled="1" styleCategories="Symbology\|Labeling\|Fields"&gt;&lt;renderer-v2 type="singleSymbol" symbollevels="0" enableorderby="0" forceraster="0"&gt;&lt;symbols&gt;&lt;symbol type="marker" name="0" … |   | 1 | Default style |   |   | 2026-12-11T17:26:21.258Z |
| 10 |   |   | v\_cleaning\_status | geom | default | &lt;!DOCTYPE qgis PUBLIC 'http://mrcc.com/qgis.dtd' 'SYSTEM'&gt;&lt;qgis version="3.28.0" labelsEnabled="1" styleCategories="Symbology\|Labeling\|Fields"&gt;&lt;renderer-v2 type="singleSymbol" symbollevels="0" enableorderby="0" forceraster="0"&gt;&lt;symbols&gt;&lt;symbol type="marker" name="0" … |   | 1 | Default style |   |   | 2026-12-11T17:26:21.258Z |

## EBMT\_Storm\_data\_dictionary.xlsx

[Open the file](output/EBMT_Storm_data_dictionary.xlsx) · Excel workbook, 29 KB

**Sheet: Tables**

| EBMT\_Storm.gpkg: tables and views |   |   |   |   |   |
|---|---|---|---|---|---|
| Coordinates are NAD83(2011) Virginia South, US survey feet, EPSG:6595. Elevations are NAVD88 feet. |   |   |   |   |   |
| Unknown is null. A 0 is a real measured zero. |   |   |   |   |   |
| Views (names starting v\_) are the saved lists. They update themselves and cannot be edited. |   |   |   |   |   |
| To run the overdue list for a new quarter: enter new log rows in cleaning\_log, change as\_of\_date in report\_settings, open v\_overdue\_cleaning. |   |   |   |   |   |
| To record a new inspection: add a row to inspections. Do not edit last year's row. |   |   |   |   |   |
| Pick lists are stored in the file and also enforced by it: a value that is not on the list is refused. To add a value, add a row to gpkg\_data\_column\_constraints. QGIS needs GDAL 3.3 or newer to show them as drop-downs. |   |   |   |   |   |
| A tag or pipe ID must exist in structures or pipes before anything else can refer to it. |   |   |   |   |   |
| Table | Kind | Geometry | What it holds | Source | Rows |
| structures | Table | Point | Every storm structure and outfall, one point each. Trench drains are located at the outlet end. Removed structures have no point because they were never located. | Survey points and field log, September 2026 | 70 |
| pipes | Table | Line | Every pipe in the network, one straight line each from center of upstream structure to center of downstream structure. | Field log Pipes tab, located from survey points | 63 |
| drainage\_areas | Table | Polygon | Drainage area to each outfall, revised September 28, 2026. | EBMT\_drainage\_areas\_2026-09-28.dxf | 5 |
| outfalls | Table | None | Permit facts about each regulated outfall. The points are in structures. | SWPPP Table 3-1 | 5 |
| connections | Table | None | Roof leaders, the City line and plugged stubs, kept with the structure they come into. Not pipes in the network. | Field log, Pipes tab | 7 |
| pipe\_measurements | Table | None | The original measure-downs. One row per line of the field log Pipes tab, so each network pipe is here twice. | Field log, Pipes tab | 133 |
| inspections | Table | None | One row per structure per inspection visit. Add new rows each year; never write over old ones. The September 2026 survey is the first round. | Field log, Structures tab | 68 |
| cleaning\_log | Table | None | Maintenance's cleaning log since January 2024, one row per work order. Jetting sits with the pipe, everything else with the structure. | storm\_cleaning\_log\_2024-2026.csv | 180 |
| cleaning\_intervals | Table | None | Required cleaning interval for each structure type. The overdue list reads from here. | SWPPP Table 3-2 | 7 |
| report\_settings | Table | None | One row. The date the overdue list is run as of. Change it each quarter. | Meeting notes, October 1, 2026 | 1 |
| survey\_shots | Table | None | Storm shots from the September survey as collected, including the rejected shot and trench drain far ends. | EBMT\_storm\_pts\_Sept2026.csv | 73 |
| View | For | Geometry | What it shows | Built from | Rows |
| v\_outfall\_summary | Peggy | Polygon | One row per outfall: drainage area, acres, impervious percent, industrial activity, and how much system is upstream. | structures, pipes, drainage\_areas, outfalls, connections | 5 |
| v\_outfall\_structures | Peggy | Point | Every structure that drains to each outfall, traced up through the pipes. Filter outfall\_id to pick one. | structures, pipes, drainage\_areas | 68 |
| v\_outfall\_pipes | Peggy | Line | Every pipe that drains to each outfall. Filter outfall\_id to pick one. | structures, pipes | 63 |
| v\_outfall\_connections | Peggy | None | Roof leaders, the City line and stubs that come into the system above each outfall. | structures, pipes, connections | 7 |
| v\_overdue\_cleaning | Peggy | Point | Structures overdue for cleaning on the date in report\_settings, by outfall. Only VAC counts; no cleaning record counts as overdue. A cleaning due on the as-of date is not yet overdue. | v\_cleaning\_status | 14 |
| v\_cleaning\_status | Peggy | Point | Same calculation for every structure that has a cleaning interval, overdue or not, with the next due date. | structures, pipes, inspections, cleaning\_log, cleaning\_intervals, report\_settings | 45 |
| v\_number\_lookup | Gerald | None | Old number to new tag and back. Filter on either column. | structures | 65 |
| v\_structure\_history | Gerald | None | Cleaning history under each structure, newest first, including the two removed ones. | structures, cleaning\_log | 169 |
| v\_pipe\_history | Gerald | None | Line jetting history under each pipe, newest first. | structures, pipes, cleaning\_log | 10 |
| v\_pipe\_slopes | Fatima | Line | Every pipe with size, material, inverts, length, fall and slope. | structures, pipes | 63 |
| v\_pipes\_wrong\_way | Fatima | Line | Pipes whose downstream invert is higher than the upstream invert. | structures, pipes | 3 |
| v\_measure\_down\_check | Fatima | None | Each measure-down next to the rim and the invert it gives. difference\_ft should be 0. | structures, pipes, connections, pipe\_measurements | 133 |
| Other |   |   | What it is |   |   |
| layer\_styles | QGIS | None | Default symbols and labels QGIS applies when a layer is opened. Column names are set by QGIS. | Generated | 10 |
| gpkg\_\*, rtree\_\* | System | None | GeoPackage housekeeping: coordinate system, field descriptions, pick lists, spatial index. | Generated |   |

**Sheet: Fields**

| Every table, view and field |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Table or view | Field | Type | Units | Pick list | Description | Source |
| structures | fid | integer |   |   | Row number. GeoPackage needs one in every table; do not use it as an ID. | Generated |
| structures | geom | point | US survey ft, EPSG:6595 |   | Point location. Null for removed structures. | EBMT\_storm\_pts\_Sept2026.csv, point named in Rim Pt |
| structures | structure\_id | text |   |   | The crew's tag, such as S1-03 or OF-001. Structures removed before tagging use their old number. Required. | Field log, Structures tab, Tag |
| structures | old\_no | text |   |   | Old number Maintenance uses, such as CB-14. Null for outfalls and structures not on the old list. | Field log, Structures tab, Old No. |
| structures | structure\_type | text |   | structure\_type | Type of structure. Required. | Field log, Structures tab, Type |
| structures | status | text |   | asset\_status | In service or removed. Removed structures stay out of the outfall and overdue views. Required. | Meeting notes, October 1, 2026 |
| structures | removed\_month | text | YYYY-MM |   | Month the structure was removed. Day is not known. | Meeting notes, October 1, 2026 |
| structures | rim\_elev | real | ft, NAVD88 |   | Elevation of the lid or grate. Null for outfalls and for S3-07, which is under pavement. | EBMT\_storm\_pts\_Sept2026.csv, Z |
| structures | outfall\_invert\_elev | real | ft, NAVD88 |   | Outfalls only: invert of the pipe at the outfall. | EBMT\_storm\_pts\_Sept2026.csv, Z |
| structures | bottom\_elev | real | ft, NAVD88 |   | Elevation of hard bottom, rim\_elev minus bottom\_md\_ft. | Calculated |
| structures | bottom\_md\_ft | real | US survey ft |   | Measure-down from rim to hard bottom, decimal feet. | Field log, Structures tab, MD bottom, converted |
| structures | bottom\_md\_raw | text | as written |   | Measure-down to hard bottom exactly as the crew wrote it. | Field log, Structures tab, MD bottom |
| structures | shot\_elev | real | ft, NAVD88 |   | Elevation of the survey shot, whatever it was taken on (see shot\_basis). | EBMT\_storm\_pts\_Sept2026.csv, Z |
| structures | shot\_basis | text |   | shot\_basis | What the survey shot was taken on. | Field log, Structures tab, Remarks; Crew notes tab |
| structures | survey\_pt | integer |   |   | Survey point number used for this structure. | Field log, Structures tab, Rim Pt |
| structures | survey\_date | date | date |   | Date the structure was measured. | Field log, Structures tab, Date |
| structures | cover\_type | text |   | cover\_type | Type of cover. | Field log, Structures tab, Cover |
| structures | cover\_count | integer | count |   | Number of lids or hatches, where written. | Field log, Structures tab, Cover |
| structures | cover\_size\_in | real | in |   | Diameter of solid lids. | Field log, Structures tab, Cover |
| structures | load\_rating | text |   | load\_rating | H25 where the crew wrote it. Null means not recorded. | Field log, Structures tab, Cover |
| structures | inside\_dia\_in | real | in |   | Inside diameter of round structures. | Field log, Structures tab, Inside size |
| structures | inside\_width\_ft | real | ft |   | Inside width, first number written. | Field log, Structures tab, Inside size |
| structures | inside\_length\_ft | real | ft |   | Inside length, second number written. | Field log, Structures tab, Inside size |
| structures | wall\_material | text |   | wall\_material | Wall material. | Field log, Structures tab, Wall |
| structures | remarks | text |   |   | Lasting facts about the structure. What was seen on the day is in inspections. | Field log, Structures tab, Remarks; Cheyenne Johnson meeting notes |
| pipes | fid | integer |   |   | Row number. GeoPackage needs one in every table; do not use it as an ID. | Generated |
| pipes | geom | linestring | US survey ft, EPSG:6595 |   | Line drawn upstream to downstream. | Built from structure points |
| pipes | pipe\_id | text |   |   | Upstream tag, underscore, downstream tag, such as S1-03\_S1-01. Required. | Built from the two tags |
| pipes | up\_structure\_id | text |   |   | Upstream structure. Required. | Field log, Pipes tab, Tag on the OUT row |
| pipes | dn\_structure\_id | text |   |   | Downstream structure. Required. | Field log, Pipes tab, To / From on the OUT row |
| pipes | status | text |   | asset\_status | In service or removed. Removed pipes stay out of the outfall views. Required. | Set while loading |
| pipes | size\_in | real | in |   | Diameter, or rise for elliptical pipe. At the upstream end where both ends were read. | Field log, Pipes tab, Size |
| pipes | span\_in | real | in |   | Span, elliptical pipe only. | Field log, Pipes tab, Size |
| pipes | dn\_size\_in | real | in |   | Filled only where the downstream end measured a different size. | Field log, Pipes tab, Size on the IN row |
| pipes | material | text |   | pipe\_material | Pipe material. | Field log, Pipes tab, Mat |
| pipes | size\_basis | text |   | size\_basis | Which ends the size and material were read at. | Set while loading |
| pipes | up\_invert\_elev | real | ft, NAVD88 |   | Invert at the upstream end. Null where the structure was not opened. | Calculated: rim minus measure-down |
| pipes | dn\_invert\_elev | real | ft, NAVD88 |   | Invert at the downstream end. At outfalls this is the survey shot. | Calculated: rim minus measure-down, or shot |
| pipes | length\_ft | real | US survey ft |   | Center to center, grid length. Re-enter if an end is moved (the saved layer style is set to do this; check it after a move). | Calculated from structure points |
| pipes | fall\_ft | real | US survey ft |   | up\_invert\_elev minus dn\_invert\_elev. Negative means it falls the wrong way. The file recalculates it when an invert changes. | Calculated |
| pipes | slope\_pct | real | percent |   | fall\_ft over length\_ft. The file recalculates it when an invert or the length changes. | Calculated |
| pipes | remarks | text |   |   | Crew remarks from both ends. | Field log, Pipes tab, Remarks |
| drainage\_areas | fid | integer |   |   | Row number. GeoPackage needs one in every table; do not use it as an ID. | Generated |
| drainage\_areas | geom | polygon | US survey ft, EPSG:6595 |   | Drainage area boundary. | EBMT\_drainage\_areas\_2026-09-28.dxf, layer C-STRM-DA |
| drainage\_areas | drainage\_area\_id | text |   |   | Drainage area label, such as DA-001. Required. | EBMT\_drainage\_areas\_2026-09-28.dxf, layer C-STRM-DA-TEXT |
| drainage\_areas | outfall\_id | text |   |   | Outfall it drains to. Required. | EBMT\_drainage\_areas\_2026-09-28.dxf, label text |
| drainage\_areas | area\_ac | real | acres |   | Area as published in the SWPPP. | SWPPP Table 3-1 |
| drainage\_areas | area\_ac\_calc | real | acres |   | Area measured from the polygon, for checking. | Calculated |
| drainage\_areas | impervious\_pct | real | percent |   | Impervious cover. | SWPPP Table 3-1 |
| drainage\_areas | industrial\_activity | text |   |   | Industrial activity in the area. | SWPPP Table 3-1 |
| drainage\_areas | revised\_date | date | date |   | Date the boundary was last revised. | EBMT\_drainage\_areas\_2026-09-28.dxf, note |
| outfalls | fid | integer |   |   | Row number. GeoPackage needs one in every table; do not use it as an ID. | Generated |
| outfalls | outfall\_id | text |   |   | Outfall tag, same as structure\_id. Required. | SWPPP Table 3-1 |
| outfalls | receiving\_water | text |   |   | Water body it discharges to. | SWPPP Table 3-1 |
| outfalls | sampling | text |   | sampling | Sampling frequency. | SWPPP Table 3-1 |
| outfalls | sampling\_note | text |   |   | Reason where not sampled. | SWPPP Table 3-1 |
| outfalls | swppp\_lat | real | deg, NAD83(2011) |   | Latitude as published. All five agree with the survey within 2 ft. | SWPPP Table 3-1 |
| outfalls | swppp\_lon | real | deg, NAD83(2011) |   | Longitude as published. | SWPPP Table 3-1 |

… (197 more rows in the original file)

**Sheet: Pick lists**

| Pick list values |   |   |   |   |
|---|---|---|---|---|
| Pick list | Value | Meaning | Used by | Source |
| structure\_type | DI | Drop inlet | structures.structure\_type, cleaning\_intervals.structure\_type | Field log, Codes tab |
| structure\_type | MH | Storm manhole |   |   |
| structure\_type | JB | Junction box, no surface opening |   |   |
| structure\_type | TD | Trench drain |   |   |
| structure\_type | OWS | Oil/water separator |   |   |
| structure\_type | WQ | Water quality unit (hydrodynamic separator) |   |   |
| structure\_type | OF | Outfall |   |   |
| asset\_status | active | In service | structures.status, pipes.status | Meeting notes, October 1, 2026 |
| asset\_status | removed | Removed, kept for history |   |   |
| shot\_basis | rim | Lid or grate, at center | structures.shot\_basis | Field log, Crew notes tab |
| shot\_basis | paint\_mark | Paint mark on pavement over a buried structure |   |   |
| shot\_basis | outfall\_invert | Pipe invert at an outfall |   |   |
| cover\_type | grate | Grate | structures.cover\_type | Field log, Cover column |
| cover\_type | slotted\_grate | Slotted grate |   |   |
| cover\_type | solid | Solid lid |   |   |
| cover\_type | hatch | Hatch |   |   |
| load\_rating | H25 | H25 | structures.load\_rating | Field log, Cover column |
| wall\_material | PC | Precast | structures.wall\_material | Field log, Codes tab |
| wall\_material | BRK | Brick |   |   |
| pipe\_material | RCP | Reinforced concrete pipe | pipes.material, connections.material | Field log, Codes tab |
| pipe\_material | RCEP | Reinforced concrete elliptical pipe, size is rise x span |   |   |
| pipe\_material | CMP | Corrugated metal pipe |   |   |
| pipe\_material | HDPE | Corrugated plastic pipe (the crew also writes N12) |   |   |
| pipe\_material | PVC | PVC |   |   |
| pipe\_material | DIP | Ductile iron pipe |   |   |
| size\_basis | both\_ends | Both ends | pipes.size\_basis | Field log, Pipes tab |
| size\_basis | upstream\_end | Upstream end only, other end not opened |   |   |
| size\_basis | downstream\_end | Downstream end only, other end not opened |   |   |
| compass\_side | N | North | connections.compass\_side, pipe\_measurements.compass\_side | Field log, Crew notes tab |
| compass\_side | NE | Northeast |   |   |
| compass\_side | E | East |   |   |
| compass\_side | SE | Southeast |   |   |
| compass\_side | S | South |   |   |
| compass\_side | SW | Southwest |   |   |
| compass\_side | W | West |   |   |
| compass\_side | NW | Northwest |   |   |
| pipe\_direction | IN | Flows into the structure | pipe\_measurements.pipe\_direction | Field log, Pipes tab |
| pipe\_direction | OUT | Flows out of the structure |   |   |
| connection\_type | roof\_leader | Roof leader | connections.connection\_type | Field log, Codes tab |
| connection\_type | city\_line | City of Norfolk line from off site |   |   |
| connection\_type | plugged\_stub | Plugged stub |   |   |
| condition | 1 | New / like new | inspections.condition | Field log, Codes tab |
| condition | 2 | Good |   |   |
| condition | 3 | Fair, wear but working |   |   |
| condition | 4 | Poor, needs repair |   |   |
| condition | 5 | Failed or failing |   |   |
| work\_type | VAC | Vacuumed to hard bottom / pumped out (counts as cleaned) | cleaning\_log.work\_type | Cleaning log; VAC defined in SWPPP Table 3-2. The other three meanings are read from the remarks. |
| work\_type | JET | Line jetting |   |   |
| work\_type | GRATE | Grate or frame work |   |   |
| work\_type | INSP | Looked at, not cleaned |   |   |
| match\_basis | matched | Old number matches the field log | cleaning\_log.match\_basis | Set while loading |
| match\_basis | assumed | Matched by judgment, see match\_note |   |   |
| match\_basis | unmatched | No match found |   |   |
| shot\_role | location | Locates the structure | survey\_shots.shot\_role | Set while loading |
| shot\_role | trench\_far\_end | Far end of a trench drain |   |   |
| shot\_role | rejected | Bad shot, not used |   |   |
| sampling | semiannual | Sampled twice a year | outfalls.sampling | SWPPP Table 3-1 |
| sampling | not\_sampled | Not sampled |   |   |

**Sheet: Exceptions and calls**

| What would not load, and where a call was made |   |   |   |   |
|---|---|---|---|---|
| No. | Record | What the source says | What was done | Still to settle |
| Would not load, or loaded only in part |   |   |   |   |
| 1 | W25-0199, 9/3/2025 | "wheel wash sump", VAC, 18 in, "not on the list". | Kept in cleaning\_log with no structure. It shows under no structure and is not on the overdue list. | Gerald: where is it? Peggy: does it belong in the SWPPP? |
| 2 | CB-31, CB-32 | Removed March 2025, never located. Five log entries. | In structures as removed, no point, no outfall, history attached. They have no crew tag, so structure\_id is the old number. Type DI taken from the CB prefix. |   |
| 3 | S3-07 junction box | Paved over, not opened. The shot is on the paint mark. | Rim, bottom and condition are null. Pavement elevation 9.44 is in shot\_elev. Its four pipes have no invert at this end, so no slope. Size and material come from the other end. | Needs opening. No annual inspection this year. |
| 4 | S5-04 (MH-17) | Lid seized, not opened, yet the log gives 48 in inside diameter and precast. | Rim kept. Bottom, condition and three inverts are null, so those three pipes have no slope. The 48 in and precast are kept as logged. | Needs opening. No annual inspection this year. Lawrence or Pamela: where did the 48 in come from? |
| Judgment calls |   |   |   |   |
| 5 | W24-0211, 5/14/2024 | "basin by scale house, no number", VAC. | Put under S5-03, the only unnumbered inlet behind the scale house. Marked assumed. S5-03 is overdue with or without it. | Gerald: is S5-03 the basin? |
| 6 | Overdue rule | At least once every 12 or 6 months. Only VAC counts. No record is overdue. | Due date is last VAC plus the interval. Overdue means the due date is before the as-of date. JET, GRATE and INSP do not count. Five INSP visits (CB-4, CB-19, CB-22, CB-27, TD-2) did not clean anything, and all five are overdue. |   |
| 7 | Cleaning log cut-off | Last entry is 8/12/2026. | The October 1 list assumes nothing was cleaned from 8/13 to 10/1. | Gerald: any work orders since 8/12? |
| 8 | S2-11 (CB-15) | Old plan shows it going to the 002 line. Dye test on 9/16 shows it going to S3-09. | Connected to S3-09, so it is listed under OF-003 even though its tag starts S2. The drainage area drawing agrees. |   |
| 9 | S2-09 (MH-7) | Point 2016 was a float (11.55 ft). Reshot as 6002 (10.18 ft). | Used 6002 for location, rim and inverts. 2016 is in survey\_shots as rejected. |   |
| 10 | S4 tags, 9/17/2026 | Measure-downs are feet and inches, such as 15'-0 1/2". | Converted to decimal feet. Original text kept in the \_raw fields. |   |
| 11 | S3-05\_S3-04 | 18 in at S3-05, 24 in at S3-04, no structure found between. | One pipe. size\_in 18, dn\_size\_in 24. | Fatima: is there a buried joint? |
| 12 | S3-11, S3-12 (TD-1, TD-2) | Log says 12 ft long. The two end shots are 6.0 ft apart on both. | Kept 12 ft as logged and both shots. The outlet end is the point, so pipes are not affected. | Lawrence or Pamela: which is right? |
| 13 | S5-01 (CB-34) | Maintenance log, 9/10/2025: "new grate, H25". Field log: "grate", no H25. | load\_rating left null. H25 is only filled where the field log has it. | Check the grate. |
| 14 | Trench drains | Both ends were shot. | The outlet end is the point in structures. The far end is in survey\_shots. |   |
| 15 | Spelling | Old numbers written several ways (CB1, cb-16, TD 1). Pipe material rcp and N12. | Matched to the standard old number on 91 log rows. N12 loaded as HDPE. What was written is kept in the \_raw fields. |   |
| Left out on purpose |   |   |   |   |
| 16 | 28 survey points | SSMH (5), LP (7), FH (2), WV (2), CHK (12). | Sanitary, light poles, hydrants, valves and control checks are not loaded. |   |
