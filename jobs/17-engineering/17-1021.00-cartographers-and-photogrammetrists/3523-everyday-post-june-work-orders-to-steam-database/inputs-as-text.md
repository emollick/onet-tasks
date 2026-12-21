# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## GIS-STD-03\_Posting\_Standard\_rev4.docx

[Open the file](inputs/GIS-STD-03_Posting_Standard_rev4.docx) · Word document, 40 KB

GIS-STD-03, revision 4. Effective September 22, 2025. Riverbend District Energy Company, GIS & Records. Owner: Samantha Watkins.

#### 1. Scope

This standard covers how closed work orders are posted to the steam network GeoPackage. The network is loaded into the hydraulic model and used by dispatch and the underground locators, so connections and status matter as much as position.

Coordinates are NAD83(2011) Michigan South, international feet (EPSG:6499), stored to 0.01 ft. Elevations are NAVD88 feet. Geometry is 2D.

#### 2. Contents of the GeoPackage

| **Table**         | **Type** | **Holds**                                                            |
|-------------------|----------|----------------------------------------------------------------------|
| steam_structure   | Point    | Manholes and the plant header. The point is the center of the cover. |
| steam_main        | Line     | One record per main between two adjacent structures.                 |
| steam_valve       | Point    | Main valves inside structures. Service valves are not carried.       |
| steam_service     | Line     | Customer services, from the main or structure to the building wall.  |
| street_centerline | Line     | Reference only. Not edited here.                                     |
| edit_log          | Table    | One row per record changed, per work order.                          |
| id_sequence       | Table    | Next number to issue for each layer.                                 |
| release_log       | Table    | One row per monthly release.                                         |
| domain_values     | Table    | Allowed codes.                                                       |

Traps, expansion joints, anchors, repacking and other maintenance are kept in the maintenance system and are not posted. Gas, water and other utility crossings are not posted.

#### 3. Posting rules

##### 3.1 IDs

**a.** Take new IDs from id_sequence. Issue them in work order number order. Within a work order, issue them in the order met going downstream from the plant.

**b.** IDs are never reused. Update next_no when posting is finished.

##### 3.2 Structures

**a.** Place new structures at the MHC shot. The MHC elevation is the rim. Floor elevation is rim less the rim to floor depth on the form.

**b.** RIM shots update rim elevation only. The structure does not move.

**c.** When a work order corrects a structure's position, move everything connected there with it: main ends, valves, and services taken off inside the structure. Other vertices stay put.

**d.** Set loc_method to SUR when the position comes from survey.

##### 3.3 Mains

**a.** Draw mains in the direction of flow, from from_struct to to_struct. The end vertices match the structure points exactly.

**b.** Vertices between structures on new mains are the TOP shots, in order.

**c.** When a new structure goes in on an existing main, split the main at the structure. The upstream part keeps the ID. The downstream part gets a new ID. Both keep the original pipe attributes, install year and loc_method. Existing vertices are kept, and the structure point becomes the end of both parts.

**d.** length_ft is the 2D length of the stored line, to 0.1 ft.

##### 3.4 Valves

**a.** A valve sits at its structure's point. main_id is the main the valve is on.

**b.** A valve change-out is a retirement and a new record, even for the same size and place.

**c.** If a main is split, valves at the downstream end move to the new main_id.

##### 3.5 Services

**a.** A service tapped between structures has conn_type MAIN and conn_id set to the main. It does not split the main. Its first vertex is the tap, which lies on the main. Use the TAP shot, or the tie on the form if there is no shot, snapped to the main.

**b.** tap_meas_ft is the distance along the main from the from_struct end to the tap, to 0.1 ft.

**c.** A service taken off inside a structure has conn_type STRUCT, conn_id set to the structure, and no tap_meas_ft. Its first vertex is the structure point.

**d.** TOP shots are the vertices along the service. The BLDG shot is the end.

**e.** A service moved to a new main keeps its ID and its building end. Replace the first vertex with the new tap, and update conn_id, tap_meas_ft and length_ft.

**f.** When an existing main is split or its line changes, each tap goes to the nearest point on the line. Bring conn_id, tap_meas_ft and length_ft up to date.

##### 3.6 Retirement

**a.** Nothing is deleted. Set status to ABN (left in the ground) or REM (taken out), and set retire_date to the in service / complete date on the form.

**b.** Retired records keep their geometry, connections and other attributes as they last were.

##### 3.7 Stamps

**a.** Every record added, updated or retired gets last_wo, edited_by (your user name) and edit_date (the day you post it).

**b.** install_yr on new records is the year of the in service date.

**c.** Records that do not change are left alone.

#### 4. Edit log

Add one row per record per work order, continuing log_id. Action is ADD, UPD or RET. The change note says what changed, with old and new values for updates. Follow the existing rows.

#### 5. Checks before release

**1.** Every ID is unique, and every code is in domain_values.

**2.** Every from_struct, to_struct, structure_id, main_id and conn_id exists.

**3.** Active mains end at active structures. Active valves and services are on active mains or structures.

**4.** Main ends, valves and structure take-offs match the structure points. Taps fall on their main within 0.05 ft.

**5.** length_ft and tap_meas_ft agree with the geometry.

**6.** Counts of active records reconcile from the last release through the edit log.

#### 6. Release

Name the file RDE_SteamNetwork_YYYY-MM-DD.gpkg, using the last day of the month posted. Add the release_log row: work orders posted, count of active records in each layer, and total length of active main. The GIS & Records manager fills released_by on acceptance.

#### Appendix A. Survey codes

| **Code** | **Meaning**                                                |
|----------|------------------------------------------------------------|
| MHC      | Manhole, center of cover                                   |
| RIM      | Rim of existing cover after adjustment                     |
| VC       | Vault outside corner (kept in the survey file, not posted) |
| TOP      | Top of steam pipe                                          |
| TAP      | Service tap on a main                                      |
| BLDG     | Service at the building wall                               |
| GAS, WTR | Other utility crossing                                     |
| CP       | Control point check                                        |

## HillGeomatics\_26-044\_June2026\_points.csv

[Open the file](inputs/HillGeomatics_26-044_June2026_points.csv) · CSV table, 3 KB

| # Hill Geomatics LLC | Detroit MI   Job 26-044   Client: Riverbend District Energy Company   Steam as-built locates | June 2026 |   |   |   |   |
|---|---|---|---|---|---|---|
| # NAD83(2011) Michigan South Zone (2113) | international feet; NAVD88 (GEOID18) | international feet. RTK GNSS / total station. L. Hill | PS |   |   |   |
| Point | Northing | Easting | Elevation | Code | Note | Date |
| 2001 | 305068.20 | 13479467.75 | 596.53 | CP | CP 14 X-CUT CHECK | 2026-06-09 |
| 2002 | 304555.82 | 13479350.54 | 586.22 | TOP | 12 HP AT E WALL | 2026-06-09 |
| 2003 | 304558.65 | 13479355.26 | 586.15 | TOP | 12 HP 45 EL | 2026-06-09 |
| 2004 | 304582.83 | 13479361.51 | 586.18 | TOP | 12 HP 45 EL | 2026-06-09 |
| 2005 | 304597.62 | 13479374.33 | 585.16 | GAS | 6 GAS XING | 2026-06-09 |
| 2006 | 304608.94 | 13479406.84 | 586.35 | TAP | SV-1106 | 2026-06-09 |
| 2007 | 304656.43 | 13479489.30 | 586.44 | TAP | SV-1107 | 2026-06-09 |
| 2008 | 304678.20 | 13479527.11 | 592.12 | MHC | NEW MH CTR OF COVER | 2026-06-09 |
| 2009 | 304680.03 | 13479520.28 | 590.84 | VC | VAULT COR | 2026-06-09 |
| 2010 | 304685.03 | 13479528.94 | 590.82 | VC | VAULT COR | 2026-06-09 |
| 2011 | 304676.37 | 13479533.94 | 590.85 | VC | VAULT COR | 2026-06-09 |
| 2012 | 304671.37 | 13479525.28 | 590.81 | VC | VAULT COR | 2026-06-09 |
| 2013 | 304716.76 | 13479593.36 | 586.56 | TAP | SV-1108 | 2026-06-11 |
| 2014 | 304725.17 | 13479607.85 | 584.43 | WTR | 16 WTR XING | 2026-06-11 |
| 2015 | 304737.25 | 13479628.58 | 586.36 | TOP | 12 HP 45 EL | 2026-06-11 |
| 2016 | 304729.17 | 13479653.80 | 586.14 | TOP | 12 HP 45 EL | 2026-06-11 |
| 2017 | 304731.80 | 13479658.75 | 586.21 | TOP | 12 HP AT W WALL | 2026-06-11 |
| 2018 | 305185.14 | 13478844.05 | 594.84 | TOP | 4 SVC 90 EL | 2026-06-12 |
| 2019 | 305190.06 | 13478852.18 | 594.81 | TOP | 4 SVC 90 EL | 2026-06-12 |
| 2020 | 305205.54 | 13478843.47 | 594.76 | BLDG | 4 SVC AT WALL | 2026-06-12 |
| 2021 | 304308.31 | 13478873.01 | 591.43 | CP | CP 11 MAG NAIL CHECK | 2026-06-17 |
| 2022 | 304473.69 | 13478425.96 | 595.56 | MHC | NEW MH CTR OF COVER | 2026-06-17 |
| 2023 | 304475.02 | 13478418.27 | 594.22 | VC | VAULT COR | 2026-06-17 |
| 2024 | 304481.02 | 13478428.66 | 594.26 | VC | VAULT COR | 2026-06-17 |
| 2025 | 304472.36 | 13478433.66 | 594.15 | VC | VAULT COR | 2026-06-17 |
| 2026 | 304466.36 | 13478423.27 | 594.27 | VC | VAULT COR | 2026-06-17 |
| 2027 | 304470.31 | 13478421.10 | 589.49 | TOP | 16 HP EXIST AT W WALL | 2026-06-17 |
| 2028 | 304476.40 | 13478431.45 | 589.46 | TOP | 16 HP EXIST AT E WALL | 2026-06-17 |
| 2029 | 305896.14 | 13479395.63 | 606.10 | CP | CP 17 MAG NAIL CHECK | 2026-06-19 |
| 2030 | 305908.92 | 13479373.60 | 600.29 | TOP | 8 HP AT N WALL | 2026-06-19 |
| 2031 | 305959.38 | 13479344.58 | 600.93 | TOP | 8 HP 45 EL | 2026-06-19 |
| 2032 | 305964.18 | 13479343.88 | 599.32 | WTR | 12 WTR TEE | 2026-06-19 |
| 2033 | 305962.20 | 13479335.66 | 600.85 | TOP | 8 HP 45 EL | 2026-06-19 |
| 2034 | 306055.11 | 13479281.79 | 602.18 | TOP | 8 HP ANCHOR | 2026-06-19 |
| 2035 | 306151.00 | 13479226.66 | 609.69 | MHC | NEW MH CTR OF COVER | 2026-06-19 |
| 2036 | 306152.46 | 13479221.20 | 608.46 | VC | VAULT COR | 2026-06-19 |
| 2037 | 306156.46 | 13479228.13 | 608.47 | VC | VAULT COR | 2026-06-19 |
| 2038 | 306149.53 | 13479232.13 | 608.55 | VC | VAULT COR | 2026-06-19 |
| 2039 | 306145.53 | 13479225.20 | 608.59 | VC | VAULT COR | 2026-06-19 |
| 2040 | 306166.81 | 13479217.65 | 603.69 | TOP | 6 SVC 90 EL | 2026-06-19 |
| 2041 | 306148.17 | 13479184.76 | 604.02 | BLDG | 6 SVC AT WALL | 2026-06-19 |
| 2042 | 304870.48 | 13478363.08 | 600.26 | RIM | MH-121 | 2026-06-24 |
| 2043 | 305037.49 | 13478653.07 | 600.77 | RIM | MH-122 | 2026-06-24 |
| 2044 | 305218.23 | 13478961.45 | 601.02 | RIM | MH-123 | 2026-06-24 |
| 2045 | 305309.90 | 13479119.90 | 601.14 | RIM | MH-224 | 2026-06-24 |
| 2046 | 305402.12 | 13479280.18 | 601.34 | RIM | MH-124 | 2026-06-24 |
| 2047 | 305566.93 | 13479568.85 | 601.94 | RIM | MH-125 | 2026-06-24 |
| 2048 | 305068.18 | 13479467.75 | 596.54 | CP | CP 14 X-CUT CHECK | 2026-06-25 |
| 2049 | 305089.76 | 13480263.38 | 592.22 | MHC | MH-108 CTR OF COVER | 2026-06-25 |

## RDE\_SteamNetwork\_2026-05-31.gpkg

[Open the file](inputs/RDE_SteamNetwork_2026-05-31.gpkg) · map data, 112 KB

**Table: steam\_structure** (40 rows)

| fid | geom | structure\_id | struct\_type | loc\_desc | rim\_elev\_ft | floor\_elev\_ft | inside\_size | install\_yr | loc\_method | status | retire\_date | last\_wo | edited\_by | edit\_date |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | MH-101 | MH | W Congress St &amp; Third Ave | 590.22 | 579.9 | 7x9 | 1974 | SUR | ACT |   | 26-0205 | adaniels | 2026-05-05 |
| 2 | (binary) | MH-102 | MH | W Congress St &amp; Second Ave | 590.93 | 578.1 | 8x8 | 1962 | REC | ACT |   | 26-0205 | adaniels | 2026-05-05 |
| 3 | (binary) | MH-103 | MH | W Congress St &amp; First St | 590.79 | 581.1 | 8x12 | 1962 | REC | ACT |   | CONV-2019 | osullivan | 2019-11-06 |
| 4 | (binary) | MH-104 | MH | W Congress St &amp; Cass Ave | 591.32 | 580.8 | 7x9 | 1928 | REC | ACT |   | CONV-2019 | osullivan | 2019-11-12 |
| 5 | (binary) | MH-105 | MH | W Congress St &amp; Washington Blvd | 591.63 | 578.5 | 8x12 | 1974 | GPS | ACT |   | CONV-2019 | osullivan | 2019-11-13 |
| 6 | (binary) | MH-106 | MH | W Congress St &amp; Shelby St | 591.66 | 579.8 | 8x10 | 1936 | REC | ACT |   | CONV-2019 | osullivan | 2019-11-06 |
| 7 | (binary) | MH-107 | MH | W Congress St &amp; Griswold St | 592.46 | 580.7 | 10x10 | 1931 | REC | ACT |   | CONV-2019 | osullivan | 2019-11-06 |
| 8 | (binary) | MH-108 | MH | W Congress St &amp; Woodward Ave | 592.33 | 582.1 | 7x9 | 1936 | REC | ACT |   | CONV-2019 | osullivan | 2019-11-07 |
| 9 | (binary) | MH-111 | MH | W Fort St &amp; Third Ave | 594.86 | 583 | 10x10 | 1962 | SUR | ACT |   | CONV-2019 | osullivan | 2019-11-13 |
| 10 | (binary) | MH-112 | MH | W Fort St &amp; Second Ave | 595.09 | 584.4 | 8x12 | 1968 | REC | ACT |   | CONV-2019 | osullivan | 2019-11-05 |
| 11 | (binary) | MH-113 | MH | W Fort St &amp; First St | 595.79 | 583.1 | 7x9 | 1957 | SUR | ACT |   | CONV-2019 | osullivan | 2019-11-05 |
| 12 | (binary) | MH-114 | MH | W Fort St &amp; Cass Ave | 595.94 | 584.2 | 7x9 | 1968 | SUR | ACT |   | CONV-2019 | osullivan | 2019-11-05 |
| 13 | (binary) | MH-115 | MH | W Fort St &amp; Washington Blvd | 596.53 | 586.8 | 8x12 | 1928 | REC | ACT |   | CONV-2019 | osullivan | 2019-11-07 |
| 14 | (binary) | MH-116 | MH | W Fort St &amp; Shelby St | 596.65 | 586.7 | 7x9 | 1931 | REC | ACT |   | CONV-2019 | osullivan | 2019-11-05 |
| 15 | (binary) | MH-117 | MH | W Fort St &amp; Griswold St | 596.83 | 585.8 | 8x12 | 1949 | REC | ACT |   | CONV-2019 | osullivan | 2019-11-13 |

… (25 more rows in the original file)

**Table: steam\_main** (52 rows)

| fid | geom | main\_id | from\_struct | to\_struct | street | nom\_dia\_in | material | conduit | design\_psig | install\_yr | length\_ft | loc\_method | status | retire\_date | last\_wo |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | SM-0301 | PLT-01 | MH-141 | W Jefferson Ave / Third Ave | 24 | CS-STD | CBX | 150 | 1929 | 316.3 | REC | ACT |   | CONV-2019 |
| 2 | (binary) | SM-0302 | MH-141 | MH-101 | Third Ave | 24 | CS-STD | CBX | 150 | 1972 | 340.8 | REC | ACT |   | CONV-2019 |
| 3 | (binary) | SM-0303 | MH-101 | MH-212 | Third Ave | 20 | CS-STD | CBX | 150 | 1951 | 201.1 | REC | ACT |   | CONV-2019 |
| 4 | (binary) | SM-0304 | MH-212 | MH-111 | Third Ave | 20 | CS-STD | TIL | 150 | 1951 | 186.7 | REC | ACT |   | CONV-2019 |
| 5 | (binary) | SM-0305 | MH-101 | MH-102 | W Congress St | 20 | CS-STD | CBX | 150 | 1985 | 355.6 | REC | ACT |   | CONV-2019 |
| 6 | (binary) | SM-0306 | MH-102 | MH-215 | W Congress St | 20 | CS-STD | TIL | 150 | 1966 | 163.6 | REC | ACT |   | CONV-2019 |
| 7 | (binary) | SM-0307 | MH-215 | MH-103 | W Congress St | 20 | CS-STD | CBX | 150 | 1938 | 182.5 | REC | ACT |   | CONV-2019 |
| 8 | (binary) | SM-0308 | MH-103 | MH-104 | W Congress St | 16 | CS-STD | TIL | 150 | 1966 | 339.3 | REC | ACT |   | CONV-2019 |
| 9 | (binary) | SM-0309 | MH-104 | MH-105 | W Congress St | 16 | CS-STD | CBX | 150 | 1985 | 353.8 | REC | ACT |   | CONV-2019 |
| 10 | (binary) | SM-0310 | MH-105 | MH-106 | W Congress St | 12 | CS-STD | TIL | 150 | 1958 | 366 | REC | ACT |   | CONV-2019 |
| 11 | (binary) | SM-0311 | MH-106 | MH-107 | W Congress St | 12 | CS-STD | TIL | 150 | 1958 | 336.7 | REC | ACT |   | CONV-2019 |
| 12 | (binary) | SM-0312 | MH-107 | MH-108 | W Congress St | 10 | CS-40 | CBX | 150 | 1938 | 369.8 | REC | ACT |   | CONV-2019 |
| 13 | (binary) | SM-0313 | MH-111 | MH-112 | W Fort St | 20 | CS-STD | CBX | 150 | 1972 | 353 | REC | ACT |   | CONV-2019 |
| 14 | (binary) | SM-0314 | MH-112 | MH-113 | W Fort St | 16 | CS-STD | CBX | 150 | 1958 | 347.9 | REC | ACT |   | CONV-2019 |
| 15 | (binary) | SM-0315 | MH-113 | MH-114 | W Fort St | 16 | CS-STD | CBX | 150 | 1966 | 334.3 | REC | ACT |   | CONV-2019 |

… (37 more rows and more columns in the original file)

**Table: steam\_valve** (59 rows)

| fid | geom | valve\_id | structure\_id | main\_id | valve\_type | size\_in | mfr | normal\_pos | install\_yr | status | retire\_date | last\_wo | edited\_by | edit\_date |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | V-0601 | PLT-01 | SM-0301 | GATE | 24 | Walworth | NO | 1929 | ACT |   | CONV-2019 | osullivan | 2019-11-12 |
| 2 | (binary) | V-0602 | MH-141 | SM-0302 | GATE | 24 | Crane | NO | 1972 | ACT |   | CONV-2019 | osullivan | 2019-11-05 |
| 3 | (binary) | V-0603 | MH-101 | SM-0303 | GATE | 20 | Walworth | NO | 1951 | ACT |   | CONV-2019 | osullivan | 2019-11-04 |
| 4 | (binary) | V-0604 | MH-101 | SM-0305 | GATE | 20 | Powell | NO | 1985 | ACT |   | CONV-2019 | osullivan | 2019-11-07 |
| 5 | (binary) | V-0605 | MH-102 | SM-0305 | GATE | 20 | Crane | NO | 1985 | ACT |   | CONV-2019 | osullivan | 2019-11-12 |
| 6 | (binary) | V-0606 | MH-102 | SM-0306 | GATE | 20 | Crane | NO | 1966 | ACT |   | CONV-2019 | osullivan | 2019-11-13 |
| 7 | (binary) | V-0607 | MH-103 | SM-0308 | GATE | 16 | Powell | NO | 1966 | REM | 2026-02-12 | 26-0061 | osullivan | 2026-03-04 |
| 8 | (binary) | V-0608 | MH-104 | SM-0308 | GATE | 16 | Crane | NO | 1966 | ACT |   | CONV-2019 | osullivan | 2019-11-04 |
| 9 | (binary) | V-0609 | MH-104 | SM-0309 | GATE | 16 | Powell | NO | 1985 | ACT |   | CONV-2019 | osullivan | 2019-11-12 |
| 10 | (binary) | V-0610 | MH-105 | SM-0310 | GATE | 12 | Walworth | NO | 1958 | ACT |   | CONV-2019 | osullivan | 2019-11-07 |
| 11 | (binary) | V-0611 | MH-106 | SM-0310 | GATE | 12 | Crane | NO | 1958 | ACT |   | CONV-2019 | osullivan | 2019-11-07 |
| 12 | (binary) | V-0612 | MH-106 | SM-0311 | GATE | 12 | Crane | NO | 1958 | ACT |   | CONV-2019 | osullivan | 2019-11-13 |
| 13 | (binary) | V-0613 | MH-107 | SM-0312 | GATE | 10 | Powell | NO | 1938 | ACT |   | CONV-2019 | osullivan | 2019-11-07 |
| 14 | (binary) | V-0614 | MH-108 | SM-0312 | GATE | 10 | Walworth | NO | 1938 | ACT |   | CONV-2019 | osullivan | 2019-11-07 |
| 15 | (binary) | V-0615 | MH-111 | SM-0313 | GATE | 20 | Walworth | NO | 1972 | ACT |   | CONV-2019 | osullivan | 2019-11-07 |

… (44 more rows in the original file)

**Table: steam\_service** (56 rows)

| fid | geom | service\_id | acct\_no | premise\_name | address | conn\_type | conn\_id | tap\_meas\_ft | nom\_dia\_in | conn\_load\_pph | install\_yr | length\_ft | status | retire\_date | last\_wo |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | SV-1101 | 40117 | Kessling Building | 647 W Congress St | MAIN | SM-0306 | 81.8 | 3 | 3100 | 2012 | 43.1 | ACT |   | CONV-2019 |
| 2 | (binary) | SV-1102 | 40126 | Marlowe Tower | 541 W Congress St | MAIN | SM-0308 | 101.8 | 4 | 6600 | 1979 | 42 | ACT |   | CONV-2019 |
| 3 | (binary) | SV-1103 | 40134 | Fenwick Garage | 498 W Congress St | MAIN | SM-0308 | 244.3 | 4 | 5400 | 1979 | 22.4 | ACT |   | CONV-2019 |
| 4 | (binary) | SV-1104 | 40150 | Hotel Aubrey | 430 W Congress St | MAIN | SM-0309 | 141.5 | 6 | 14750 | 2012 | 21.6 | ACT |   | CONV-2019 |
| 5 | (binary) | SV-1105 | 40165 | Detroit Guild Hall | 389 W Congress St | MAIN | SM-0309 | 283.1 | 6 | 7500 | 1985 | 43.4 | ACT |   | CONV-2019 |
| 6 | (binary) | SV-1106 | 40192 | Cadwell Building | 345 W Congress St | MAIN | SM-0310 | 80.5 | 4 | 3900 | 2012 | 44.1 | ACT |   | CONV-2019 |
| 7 | (binary) | SV-1107 | 40215 | Ostrander Lofts | 316 W Congress St | MAIN | SM-0310 | 175.7 | 6 | 10250 | 2012 | 21 | ACT |   | CONV-2019 |
| 8 | (binary) | SV-1108 | 40219 | Ewald Annex | 283 W Congress St | MAIN | SM-0310 | 296.5 | 4 | 7200 | 1958 | 45.6 | ACT |   | CONV-2019 |
| 9 | (binary) | SV-1111 | 40228 | Brannock Center | 229 W Congress St | MAIN | SM-0311 | 117.8 | 4 | 7600 | 1987 | 43.5 | ACT |   | CONV-2019 |
| 10 | (binary) | SV-1112 | 40232 | Pallister Trust Building | 194 W Congress St | MAIN | SM-0311 | 235.7 | 3 | 3100 | 2012 | 22.5 | ACT |   | CONV-2019 |
| 11 | (binary) | SV-1113 | 40251 | Vernor Exchange | 143 W Congress St | MAIN | SM-0312 | 74 | 6 | 14250 | 1951 | 43.8 | ACT |   | CONV-2019 |
| 12 | (binary) | SV-1114 | 40279 | Harrow &amp; Lind Building | 82 W Congress St | MAIN | SM-0312 | 281 | 6 | 13500 | 1979 | 21.6 | ACT |   | CONV-2019 |
| 13 | (binary) | SV-1115 | 40300 | Wolverine Title Building | 644 W Fort St | MAIN | SM-0314 | 83.5 | 3 | 1200 | 1958 | 38.1 | ACT |   | CONV-2019 |
| 14 | (binary) | SV-1116 | 40323 | Trenholm Apartments | 599 W Fort St | MAIN | SM-0314 | 247 | 4 | 3400 | 1979 | 57.7 | ACT |   | CONV-2019 |
| 15 | (binary) | SV-1117 | 40348 | Standish Building | 580 W Fort St | MAIN | SM-0314 | 306.2 | 6 | 9250 | 1958 | 37.7 | ACT |   | CONV-2019 |

… (41 more rows and more columns in the original file)

**Table: street\_centerline** (15 rows)

| fid | geom | street\_name |
|---|---|---|
| 1 | (binary) | Woodward Ave |
| 2 | (binary) | Griswold St |
| 3 | (binary) | Shelby St |
| 4 | (binary) | Washington Blvd |
| 5 | (binary) | Cass Ave |
| 6 | (binary) | First St |
| 7 | (binary) | Second Ave |
| 8 | (binary) | Third Ave |
| 9 | (binary) | W Jefferson Ave |
| 10 | (binary) | W Larned St |
| 11 | (binary) | W Congress St |
| 12 | (binary) | W Fort St |
| 13 | (binary) | W Lafayette Blvd |
| 14 | (binary) | Michigan Ave |
| 15 | (binary) | State St |

**Table: edit\_log** (7 rows)

| fid | log\_id | wo\_no | layer | feature\_id | action | change\_note | edited\_by | edit\_date |
|---|---|---|---|---|---|---|---|---|
| 1 | 1398 | 26-0061 | steam\_valve | V-0607 | RET | 16 in GATE removed; status ACT to REM | osullivan | 2026-03-04 |
| 2 | 1399 | 26-0061 | steam\_valve | V-0659 | ADD | 16 in TOB at MH-103 on SM-0308, replaces V-0607 | osullivan | 2026-03-04 |
| 3 | 1400 | 26-0139 | steam\_service | SV-1161 | ADD | 4 in service to Garrison Lofts, tap on SM-0315 | osullivan | 2026-04-02 |
| 4 | 1401 | 26-0205 | steam\_structure | MH-101 | UPD | rim\_elev\_ft 590.04 to 590.22 | adaniels | 2026-05-05 |
| 5 | 1402 | 26-0205 | steam\_structure | MH-102 | UPD | rim\_elev\_ft 590.72 to 590.93 | adaniels | 2026-05-05 |
| 6 | 1403 | 26-0248 | steam\_service | SV-1147 | RET | Cut and capped at main; status ACT to ABN | adaniels | 2026-06-03 |
| 7 | 1404 | 26-0262 | steam\_service | SV-1162 | ADD | 3 in service to Birchard Building, tap on SM-0309 | adaniels | 2026-06-03 |

**Table: id\_sequence** (4 rows)

| fid | layer | prefix | next\_no |
|---|---|---|---|
| 1 | steam\_structure | MH- | 236 |
| 2 | steam\_main | SM- | 353 |
| 3 | steam\_valve | V- | 660 |
| 4 | steam\_service | SV- | 1163 |

**Table: release\_log** (6 rows)

| fid | data\_through | wo\_posted | structures\_act | mains\_act | main\_ft\_act | valves\_act | services\_act | prepared\_by | released\_by |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2025-12-31 | 0 | 40 | 48 | 15081.6 | 56 | 54 | osullivan | swatkins |
| 2 | 2026-01-31 | 0 | 40 | 48 | 15081.6 | 56 | 54 | osullivan | swatkins |
| 3 | 2026-02-28 | 1 | 40 | 48 | 15081.6 | 56 | 54 | osullivan | swatkins |
| 4 | 2026-03-31 | 1 | 40 | 48 | 15081.6 | 56 | 55 | osullivan | swatkins |
| 5 | 2026-04-30 | 1 | 40 | 48 | 15081.6 | 56 | 55 | adaniels | swatkins |
| 6 | 2026-05-31 | 2 | 40 | 48 | 15081.6 | 56 | 55 | adaniels | swatkins |

**Table: domain\_values** (22 rows)

| fid | field\_name | code | description |
|---|---|---|---|
| 1 | status | ACT | Active |
| 2 | status | ABN | Retired, abandoned in place |
| 3 | status | REM | Retired, removed from the ground |
| 4 | struct\_type | MH | Manhole |
| 5 | struct\_type | PLT | Plant header |
| 6 | loc\_method | SUR | Ground survey |
| 7 | loc\_method | GPS | Mapping-grade GPS |
| 8 | loc\_method | REC | Scaled or digitized from record drawing |
| 9 | material | CS-40 | Carbon steel, Schedule 40 |
| 10 | material | CS-STD | Carbon steel, standard weight |
| 11 | conduit | CBX | Concrete box |
| 12 | conduit | TIL | Clay tile |
| 13 | conduit | PPC | Prefabricated pressure-tight conduit |
| 14 | valve\_type | GATE | OS&amp;Y gate |
| 15 | valve\_type | TOB | Triple-offset butterfly |

… (7 more rows in the original file)

## WO\_Closeout\_Packet\_June2026.pdf

[Open the file](inputs/WO_Closeout_Packet_June2026.pdf) · PDF, 65 KB

```
--- page 1 of 10 ---
June 2026 Steam Work Order Closeouts
Riverbend District Energy Company
Transmittal to GIS & Records
From: Mei Scott, Field Inspection, Distribution Construction
To: GIS & Records
Date: July 1, 2026
These are the steam work orders closed in June that change the network record. Forms are signed off and in service as dated. Survey
points are in Hill Geomatics file 26-044.
WO
Title
Location
In service /
complete
Survey points
26-0318
Replace 12 in main, new manhole
W Congress St, Washington Blvd to Shelby St
2026-06-12
2002 to 2017
26-0327
Change out 12 in valve
MH-114, W Fort St & Cass Ave
2026-06-10
None
26-0334
New 4 in service
W Lafayette Blvd, Cass Ave to Washington Blvd
2026-06-15
2018 to 2020
26-0341
Cut and cap service
Michigan Ave, Washington Blvd to Shelby St
2026-06-15
None
26-0346
New manhole and valve on existing 16 in
main
W Fort St, Second Ave to First St
2026-06-18
2022 to 2028
26-0352
Abandon 8 in leg
W Larned St, Shelby St to Griswold St
2026-06-18
None
26-0359
Extend 8 in main, new 6 in service
Griswold St north of Michigan Ave
2026-06-22
2030 to 2041
26-0363
Adjust covers for resurfacing
W Lafayette Blvd, First St to Griswold St
2026-06-24
2042 to 2047
26-0371
Record corrections from June field checks
Various
2026-06-25
2049
Form SD-14 rev. 2023-02
Packet page 1 of 10

--- page 2 of 10 ---
Work Order Closeout   26-0318
Riverbend District Energy Company
Form SD-14, Steam Distribution
Title
Replace 12 in main, new manhole
Location
W Congress St, Washington Blvd to Shelby
St
Started
2026-06-08
In service / complete
2026-06-12
Foreman
Yolanda Reed
Inspector
Mei Scott
Survey points
2002 to 2017
Approved
B. Choi, 2026-06-16
Action
Item
At
Detail
Installed
Main
MH-105 to new MH
12 in, carbon steel std wt, PPC conduit, 250 psig design. Flow east.
Installed
Main
New MH to MH-106
Same as above.
Installed
Manhole
W Congress St btwn
Washington & Shelby
Precast 10x10 inside. Rim to floor 11.4 ft.
Installed
Valve
MH-105
12 in triple-offset butterfly, Adams, normally open. On first new main.
Replaces V-0610.
Installed
Valve
New MH
12 in triple-offset butterfly, Adams, normally open. On second new main.
Installed
Valve
MH-106
12 in triple-offset butterfly, Adams, normally open. On second new main.
Replaces V-0611.
Transferred
Services
SV-1106, SV-1107, SV-1108
Reconnected to new main at surveyed taps. Existing pipe from curb to
building reused.
Abandoned
Main
SM-0310
Drained, cut at both manhole walls, ends plated, left in place.
Removed
Valves
V-0610, V-0611
Scrapped.
Inspector notes
Both end manholes reused. New main runs north of centerline to clear the old tile conduit, with 45s at each end to get back to the
existing wall sleeves. Traps and expansion joints are entered in the maintenance system.
W CONGRESS ST
Washington Blvd
Shelby St
SV-1106
SV-1107
SV-1108
NEW MH
MH-105
MH-106
SM-0310 12 in ABANDONED IN PLACE
12 in NEW
12 in NEW
227 ft along pipe
155 ft along pipe
N
Red = new or changed.  Black = existing.   Scale approx. 1 in = 62 ft
Form SD-14 rev. 2023-02
Packet page 2 of 10

--- page 3 of 10 ---
Work Order Closeout   26-0327
Riverbend District Energy Company
Form SD-14, Steam Distribution
Title
Change out 12 in valve
Location
MH-114, W Fort St & Cass Ave
Started
2026-06-10
In service / complete
2026-06-10
Foreman
Yolanda Reed
Inspector
Mei Scott
Survey points
None
Approved
B. Choi, 2026-06-12
Action
Item
At
Detail
Removed
Valve
MH-114
V-0622, 12 in OS&Y gate on SM-0316. Stem bent, would not seat.
Installed
Valve
MH-114
12 in triple-offset butterfly, Adams, on SM-0316. Normally open. Same
location in manhole.
Serviced
Valve
MH-114
Repacked V-0621, 16 in gate. Stays in service.
Inspector notes
Outage 06:10 to 14:40, coordinated with Ann Pena in dispatch. No excavation, no survey. New valve tag to be hung once GIS issues
the number.
Form SD-14 rev. 2023-02
Packet page 3 of 10

--- page 4 of 10 ---
Work Order Closeout   26-0334
Riverbend District Energy Company
Form SD-14, Steam Distribution
Title
New 4 in service
Location
W Lafayette Blvd, Cass Ave to Washington
Blvd
Started
2026-06-11
In service / complete
2026-06-15
Foreman
Yolanda Reed
Inspector
Mei Scott
Survey points
2018 to 2020
Approved
B. Choi, 2026-06-17
Action
Item
At
Detail
Installed
Service
Tapped on SM-0325
4 in. Tap is on the main between manholes.
Customer
Halyard Center
Acct 41208. 455 W Lafayette Blvd. Connected load 6,400 lb/hr.
Inspector notes
Tap was backfilled the same night, before the surveyor got there. I taped it: 118.5 ft west of MH-123, measured along the main from
center of cover. Survey picked up the two 90s and the wall entry.
W LAFAYETTE BLVD
Cass Ave
Washington Blvd
4 in NEW
HALYARD CENTER
MH-122
MH-123
SM-0325 12 in
118.5 ft
N
Red = new or changed.  Black = existing.   Scale approx. 1 in = 63 ft
Form SD-14 rev. 2023-02
Packet page 4 of 10

--- page 5 of 10 ---
Work Order Closeout   26-0341
Riverbend District Energy Company
Form SD-14, Steam Distribution
Title
Cut and cap service
Location
Michigan Ave, Washington Blvd to Shelby St
Started
2026-06-15
In service / complete
2026-06-15
Foreman
Yolanda Reed
Inspector
Mei Scott
Survey points
None
Approved
B. Choi, 2026-06-17
Action
Item
At
Detail
Abandoned
Service
SV-1137
4 in, Union Carriage Lofts, 333 Michigan Ave, acct 40601. Cut at the main
and tap plugged. Pipe left in place.
Inspector notes
Building is coming down, account closed by owner. SM-0333 stays in service. SV-1138 on the same block was not affected.
MICHIGAN AVE
Washington Blvd
Shelby St
SV-1137
CUT AND PLUGGED AT MAIN
UNION CARRIAGE LOFTS
SV-1138
MH-132
MH-133
SM-0333 8 in
N
Red = cut and abandoned.  Black = existing.   Scale approx. 1 in = 67 ft
Form SD-14 rev. 2023-02
Packet page 5 of 10

--- page 6 of 10 ---
Work Order Closeout   26-0346
Riverbend District Energy Company
Form SD-14, Steam Distribution
Title
New manhole and valve on existing 16 in main
Location
W Fort St, Second Ave to First St
Started
2026-06-12
In service / complete
2026-06-18
Foreman
Yolanda Reed
Inspector
Mei Scott
Survey points
2022 to 2028
Approved
B. Choi, 2026-06-22
Action
Item
At
Detail
Installed
Manhole
W Fort St btwn Second & First
Cast in place 10x12 inside, built around the existing 16 in main. Rim to floor
12.8 ft.
Installed
Valve
New MH
16 in triple-offset butterfly, Adams, normally open. On the First St side of the
manhole (downstream).
Existing
Main
SM-0314
16 in stays in service both sides. No pipe replaced outside the vault.
Inspector notes
Sectionalizing valve after the April leak. SV-1115 taps the main west of the new manhole. SV-1116 and SV-1117 tap east of it. No taps
were moved.
W FORT ST
Second Ave
First St
NEW MH
16 in TOB valve
SV-1115
SV-1116
SV-1117
MH-112
MH-113
SM-0314 16 in
V-0618
N
Red = new or changed.  Black = existing.   Scale approx. 1 in = 59 ft
Form SD-14 rev. 2023-02
Packet page 6 of 10

--- page 7 of 10 ---
Work Order Closeout   26-0352
Riverbend District Energy Company
Form SD-14, Steam Distribution
Title
Abandon 8 in leg
Location
W Larned St, Shelby St to Griswold St
Started
2026-06-16
In service / complete
2026-06-18
Foreman
Yolanda Reed
Inspector
Mei Scott
Survey points
None
Approved
B. Choi, 2026-06-22
Action
Item
At
Detail
Abandoned
Main
SM-0342
8 in. Drained, both ends plated, left in place.
Abandoned
Service
SV-1146
4 in, Tri-County Credit Union, acct 40750. Customer now on own boilers.
Pipe left in place.
Removed
Manhole
MH-147
Frame, cover, walls and floor broken out, hole backfilled and paved.
Removed
Valve
MH-146
V-0645, 8 in gate. Blind flange left on the stub inside the manhole.
Inspector notes
Last customer on this leg is off. SV-1147 was already cut and capped in May under WO 26-0248. MH-146 stays in service for the
Larned main.
W LARNED ST
Shelby St
Griswold St
SV-1146 ABANDONED
MH-147 REMOVED
MH-146
V-0645 out, blind flange
SM-0342 8 in ABANDONED IN PLACE
N
Red = abandoned or removed.  Black = existing.   Scale approx. 1 in = 58 ft
Form SD-14 rev. 2023-02
Packet page 7 of 10

--- page 8 of 10 ---
Work Order Closeout   26-0359
Riverbend District Energy Company
Form SD-14, Steam Distribution
Title
Extend 8 in main, new 6 in service
Location
Griswold St north of Michigan Ave
Started
2026-06-15
In service / complete
2026-06-22
Foreman
Yolanda Reed
Inspector
Mei Scott
Survey points
2030 to 2041
Approved
B. Choi, 2026-06-25
Action
Item
At
Detail
Installed
Main
MH-134 to new MH
8 in, carbon steel Schedule 40, PPC conduit, 250 psig design. Flow north.
Installed
Manhole
Griswold St btwn Michigan &
State
Precast 8x8 inside. Rim to floor 9.6 ft.
Installed
Valve
MH-134
8 in triple-offset butterfly, Adams, normally open. On the new main.
Installed
Service
Taken off inside new MH
6 in. Runs north out of the manhole, then west to the building.
Customer
Hotel Marchetti
Acct 41215. 1208 Griswold St. Connected load 14,500 lb/hr.
Inspector notes
Two 45s just north of Michigan to miss a 12 in water tee. New manhole is the end of the line for now, north wall sleeve plated for a
future run.
MICHIGAN AVE
GRISWOLD ST
12 in water tee
NEW MH
MH-134
8 in NEW
HOTEL
MARCHETTI
6 in
292 ft along pipe
N
Red = new or changed.  Black = existing.   Scale approx. 1 in = 64 ft
Form SD-14 rev. 2023-02
Packet page 8 of 10

--- page 9 of 10 ---
Work Order Closeout   26-0363
Riverbend District Energy Company
Form SD-14, Steam Distribution
Title
Adjust covers for resurfacing
Location
W Lafayette Blvd, First St to Griswold St
Started
2026-06-23
In service / complete
2026-06-24
Foreman
Yolanda Reed
Inspector
Mei Scott
Survey points
2042 to 2047
Approved
B. Choi, 2026-06-26
Action
Item
At
Detail
Raised
Cover
MH-121
W Lafayette Blvd & First St
Raised
Cover
MH-122
W Lafayette Blvd & Cass Ave
Raised
Cover
MH-123
W Lafayette Blvd & Washington Blvd
Raised
Cover
MH-224
W Lafayette Blvd btwn Washington & Shelby
Raised
Cover
MH-124
W Lafayette Blvd & Shelby St
Raised
Cover
MH-125
W Lafayette Blvd & Griswold St
Inspector notes
City mill and overlay. Frames reset on new adjusting rings ahead of the final course. New rims are surveyed with code RIM. Nothing
inside the manholes was touched.
Form SD-14 rev. 2023-02
Packet page 9 of 10

--- page 10 of 10 ---
Work Order Closeout   26-0371
Riverbend District Energy Company
Form SD-14, Steam Distribution
Title
Record corrections from June field checks
Location
Various
Started
2026-06-25
In service / complete
2026-06-25
Foreman
Yolanda Reed
Inspector
Mei Scott
Survey points
2049
Approved
B. Choi, 2026-06-29
Action
Item
At
Detail
Correct
Manhole
position
MH-108
W Congress St & Woodward Ave. Mapped in the wrong place. Cover
surveyed, use that point for position and rim.
Correct
Main size
SM-0348
Recorded as 8 in. Measured 6-5/8 in OD in both manholes, so 6 in nominal.
The valves are right in the record.
Correct
Valve position
V-0657
8 in at MH-117. Recorded normally open. It is kept closed. Confirmed with
Ann Pena in dispatch, 2026-06-25.
Correct
Customer name
SV-1141
Ferrand Building, acct 40658, is now Corktown Mutual Building. Same
account and address.
Inspector notes
Corrections only, no construction. MH-108 has two mains, two valves and one service connected inside it, and they all belong at the
corrected point.
W CONGRESS ST
WOODWARD AVE
SURVEYED
MH-108 as mapped
Off by 12 ft
N
Red = new or changed.  Black = existing.   Scale approx. 1 in = 42 ft
Form SD-14 rev. 2023-02
Packet page 10 of 10
```
