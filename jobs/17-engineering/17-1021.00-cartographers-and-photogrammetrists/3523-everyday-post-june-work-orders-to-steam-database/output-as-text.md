# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RDE\_SteamNetwork\_2026-06-30.gpkg

[Open the file](output/RDE_SteamNetwork_2026-06-30.gpkg) · map data, 124 KB

**Table: steam\_structure** (43 rows)

| fid | geom | structure\_id | struct\_type | loc\_desc | rim\_elev\_ft | floor\_elev\_ft | inside\_size | install\_yr | loc\_method | status | retire\_date | last\_wo | edited\_by | edit\_date |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | MH-101 | MH | W Congress St &amp; Third Ave | 590.22 | 579.9 | 7x9 | 1974 | SUR | ACT |   | 26-0205 | adaniels | 2026-05-05 |
| 2 | (binary) | MH-102 | MH | W Congress St &amp; Second Ave | 590.93 | 578.1 | 8x8 | 1962 | REC | ACT |   | 26-0205 | adaniels | 2026-05-05 |
| 3 | (binary) | MH-103 | MH | W Congress St &amp; First St | 590.79 | 581.1 | 8x12 | 1962 | REC | ACT |   | CONV-2019 | osullivan | 2019-11-06 |
| 4 | (binary) | MH-104 | MH | W Congress St &amp; Cass Ave | 591.32 | 580.8 | 7x9 | 1928 | REC | ACT |   | CONV-2019 | osullivan | 2019-11-12 |
| 5 | (binary) | MH-105 | MH | W Congress St &amp; Washington Blvd | 591.63 | 578.5 | 8x12 | 1974 | GPS | ACT |   | CONV-2019 | osullivan | 2019-11-13 |
| 6 | (binary) | MH-106 | MH | W Congress St &amp; Shelby St | 591.66 | 579.8 | 8x10 | 1936 | REC | ACT |   | CONV-2019 | osullivan | 2019-11-06 |
| 7 | (binary) | MH-107 | MH | W Congress St &amp; Griswold St | 592.46 | 580.7 | 10x10 | 1931 | REC | ACT |   | CONV-2019 | osullivan | 2019-11-06 |
| 8 | (binary) | MH-108 | MH | W Congress St &amp; Woodward Ave | 592.22 | 582.1 | 7x9 | 1936 | SUR | ACT |   | 26-0371 | adaniels | 2026-07-06 |
| 9 | (binary) | MH-111 | MH | W Fort St &amp; Third Ave | 594.86 | 583 | 10x10 | 1962 | SUR | ACT |   | CONV-2019 | osullivan | 2019-11-13 |
| 10 | (binary) | MH-112 | MH | W Fort St &amp; Second Ave | 595.09 | 584.4 | 8x12 | 1968 | REC | ACT |   | CONV-2019 | osullivan | 2019-11-05 |
| 11 | (binary) | MH-113 | MH | W Fort St &amp; First St | 595.79 | 583.1 | 7x9 | 1957 | SUR | ACT |   | CONV-2019 | osullivan | 2019-11-05 |
| 12 | (binary) | MH-114 | MH | W Fort St &amp; Cass Ave | 595.94 | 584.2 | 7x9 | 1968 | SUR | ACT |   | CONV-2019 | osullivan | 2019-11-05 |
| 13 | (binary) | MH-115 | MH | W Fort St &amp; Washington Blvd | 596.53 | 586.8 | 8x12 | 1928 | REC | ACT |   | CONV-2019 | osullivan | 2019-11-07 |
| 14 | (binary) | MH-116 | MH | W Fort St &amp; Shelby St | 596.65 | 586.7 | 7x9 | 1931 | REC | ACT |   | CONV-2019 | osullivan | 2019-11-05 |
| 15 | (binary) | MH-117 | MH | W Fort St &amp; Griswold St | 596.83 | 585.8 | 8x12 | 1949 | REC | ACT |   | CONV-2019 | osullivan | 2019-11-13 |

… (28 more rows in the original file)

**Table: steam\_main** (56 rows)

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
| 10 | (binary) | SM-0310 | MH-105 | MH-106 | W Congress St | 12 | CS-STD | TIL | 150 | 1958 | 366 | REC | ABN | 2026-06-12 | 26-0318 |
| 11 | (binary) | SM-0311 | MH-106 | MH-107 | W Congress St | 12 | CS-STD | TIL | 150 | 1958 | 336.7 | REC | ACT |   | CONV-2019 |
| 12 | (binary) | SM-0312 | MH-107 | MH-108 | W Congress St | 10 | CS-40 | CBX | 150 | 1938 | 360.5 | REC | ACT |   | 26-0371 |
| 13 | (binary) | SM-0313 | MH-111 | MH-112 | W Fort St | 20 | CS-STD | CBX | 150 | 1972 | 353 | REC | ACT |   | CONV-2019 |
| 14 | (binary) | SM-0314 | MH-112 | MH-237 | W Fort St | 16 | CS-STD | CBX | 150 | 1958 | 203.6 | REC | ACT |   | 26-0346 |
| 15 | (binary) | SM-0315 | MH-113 | MH-114 | W Fort St | 16 | CS-STD | CBX | 150 | 1966 | 334.3 | REC | ACT |   | CONV-2019 |

… (41 more rows and more columns in the original file)

**Table: steam\_valve** (65 rows)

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
| 10 | (binary) | V-0610 | MH-105 | SM-0310 | GATE | 12 | Walworth | NO | 1958 | REM | 2026-06-12 | 26-0318 | adaniels | 2026-07-06 |
| 11 | (binary) | V-0611 | MH-106 | SM-0310 | GATE | 12 | Crane | NO | 1958 | REM | 2026-06-12 | 26-0318 | adaniels | 2026-07-06 |
| 12 | (binary) | V-0612 | MH-106 | SM-0311 | GATE | 12 | Crane | NO | 1958 | ACT |   | CONV-2019 | osullivan | 2019-11-13 |
| 13 | (binary) | V-0613 | MH-107 | SM-0312 | GATE | 10 | Powell | NO | 1938 | ACT |   | CONV-2019 | osullivan | 2019-11-07 |
| 14 | (binary) | V-0614 | MH-108 | SM-0312 | GATE | 10 | Walworth | NO | 1938 | ACT |   | 26-0371 | adaniels | 2026-07-06 |
| 15 | (binary) | V-0615 | MH-111 | SM-0313 | GATE | 20 | Walworth | NO | 1972 | ACT |   | CONV-2019 | osullivan | 2019-11-07 |

… (50 more rows in the original file)

**Table: steam\_service** (58 rows)

| fid | geom | service\_id | acct\_no | premise\_name | address | conn\_type | conn\_id | tap\_meas\_ft | nom\_dia\_in | conn\_load\_pph | install\_yr | length\_ft | status | retire\_date | last\_wo |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | SV-1101 | 40117 | Kessling Building | 647 W Congress St | MAIN | SM-0306 | 81.8 | 3 | 3100 | 2012 | 43.1 | ACT |   | CONV-2019 |
| 2 | (binary) | SV-1102 | 40126 | Marlowe Tower | 541 W Congress St | MAIN | SM-0308 | 101.8 | 4 | 6600 | 1979 | 42 | ACT |   | CONV-2019 |
| 3 | (binary) | SV-1103 | 40134 | Fenwick Garage | 498 W Congress St | MAIN | SM-0308 | 244.3 | 4 | 5400 | 1979 | 22.4 | ACT |   | CONV-2019 |
| 4 | (binary) | SV-1104 | 40150 | Hotel Aubrey | 430 W Congress St | MAIN | SM-0309 | 141.5 | 6 | 14750 | 2012 | 21.6 | ACT |   | CONV-2019 |
| 5 | (binary) | SV-1105 | 40165 | Detroit Guild Hall | 389 W Congress St | MAIN | SM-0309 | 283.1 | 6 | 7500 | 1985 | 43.4 | ACT |   | CONV-2019 |
| 6 | (binary) | SV-1106 | 40192 | Cadwell Building | 345 W Congress St | MAIN | SM-0353 | 88.3 | 4 | 3900 | 2012 | 24.7 | ACT |   | 26-0318 |
| 7 | (binary) | SV-1107 | 40215 | Ostrander Lofts | 316 W Congress St | MAIN | SM-0353 | 183.5 | 6 | 10250 | 2012 | 41.1 | ACT |   | 26-0318 |
| 8 | (binary) | SV-1108 | 40219 | Ewald Annex | 283 W Congress St | MAIN | SM-0354 | 76.7 | 4 | 7200 | 1958 | 25.1 | ACT |   | 26-0318 |
| 9 | (binary) | SV-1111 | 40228 | Brannock Center | 229 W Congress St | MAIN | SM-0311 | 117.8 | 4 | 7600 | 1987 | 43.5 | ACT |   | CONV-2019 |
| 10 | (binary) | SV-1112 | 40232 | Pallister Trust Building | 194 W Congress St | MAIN | SM-0311 | 235.7 | 3 | 3100 | 2012 | 22.5 | ACT |   | CONV-2019 |
| 11 | (binary) | SV-1113 | 40251 | Vernor Exchange | 143 W Congress St | MAIN | SM-0312 | 74 | 6 | 14250 | 1951 | 43.8 | ACT |   | CONV-2019 |
| 12 | (binary) | SV-1114 | 40279 | Harrow &amp; Lind Building | 82 W Congress St | MAIN | SM-0312 | 280.9 | 6 | 13500 | 1979 | 26.1 | ACT |   | 26-0371 |
| 13 | (binary) | SV-1115 | 40300 | Wolverine Title Building | 644 W Fort St | MAIN | SM-0314 | 83.5 | 3 | 1200 | 1958 | 38.1 | ACT |   | CONV-2019 |
| 14 | (binary) | SV-1116 | 40323 | Trenholm Apartments | 599 W Fort St | MAIN | SM-0355 | 43.4 | 4 | 3400 | 1979 | 57.4 | ACT |   | 26-0346 |
| 15 | (binary) | SV-1117 | 40348 | Standish Building | 580 W Fort St | MAIN | SM-0355 | 102.5 | 6 | 9250 | 1958 | 37.8 | ACT |   | 26-0346 |

… (43 more rows and more columns in the original file)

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

**Table: edit\_log** (56 rows)

| fid | log\_id | wo\_no | layer | feature\_id | action | change\_note | edited\_by | edit\_date |
|---|---|---|---|---|---|---|---|---|
| 1 | 1398 | 26-0061 | steam\_valve | V-0607 | RET | 16 in GATE removed; status ACT to REM | osullivan | 2026-03-04 |
| 2 | 1399 | 26-0061 | steam\_valve | V-0659 | ADD | 16 in TOB at MH-103 on SM-0308, replaces V-0607 | osullivan | 2026-03-04 |
| 3 | 1400 | 26-0139 | steam\_service | SV-1161 | ADD | 4 in service to Garrison Lofts, tap on SM-0315 | osullivan | 2026-04-02 |
| 4 | 1401 | 26-0205 | steam\_structure | MH-101 | UPD | rim\_elev\_ft 590.04 to 590.22 | adaniels | 2026-05-05 |
| 5 | 1402 | 26-0205 | steam\_structure | MH-102 | UPD | rim\_elev\_ft 590.72 to 590.93 | adaniels | 2026-05-05 |
| 6 | 1403 | 26-0248 | steam\_service | SV-1147 | RET | Cut and capped at main; status ACT to ABN | adaniels | 2026-06-03 |
| 7 | 1404 | 26-0262 | steam\_service | SV-1162 | ADD | 3 in service to Birchard Building, tap on SM-0309 | adaniels | 2026-06-03 |
| 8 | 1405 | 26-0318 | steam\_structure | MH-236 | ADD | 10x10 manhole, W Congress St btwn Washington &amp; Shelby | adaniels | 2026-07-06 |
| 9 | 1406 | 26-0318 | steam\_main | SM-0310 | RET | Cut at both manhole walls, ends plated; status ACT to ABN | adaniels | 2026-07-06 |
| 10 | 1407 | 26-0318 | steam\_main | SM-0353 | ADD | 12 in main MH-105 to MH-236, replaces part of SM-0310 | adaniels | 2026-07-06 |
| 11 | 1408 | 26-0318 | steam\_main | SM-0354 | ADD | 12 in main MH-236 to MH-106, replaces part of SM-0310 | adaniels | 2026-07-06 |
| 12 | 1409 | 26-0318 | steam\_valve | V-0610 | RET | 12 in GATE removed; status ACT to REM | adaniels | 2026-07-06 |
| 13 | 1410 | 26-0318 | steam\_valve | V-0611 | RET | 12 in GATE removed; status ACT to REM | adaniels | 2026-07-06 |
| 14 | 1411 | 26-0318 | steam\_valve | V-0660 | ADD | 12 in TOB at MH-105 on SM-0353, replaces V-0610 | adaniels | 2026-07-06 |
| 15 | 1412 | 26-0318 | steam\_valve | V-0661 | ADD | 12 in TOB at MH-236 on SM-0354 | adaniels | 2026-07-06 |

… (41 more rows in the original file)

**Table: id\_sequence** (4 rows)

| fid | layer | prefix | next\_no |
|---|---|---|---|
| 1 | steam\_structure | MH- | 239 |
| 2 | steam\_main | SM- | 357 |
| 3 | steam\_valve | V- | 666 |
| 4 | steam\_service | SV- | 1165 |

**Table: release\_log** (7 rows)

| fid | data\_through | wo\_posted | structures\_act | mains\_act | main\_ft\_act | valves\_act | services\_act | prepared\_by | released\_by |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2025-12-31 | 0 | 40 | 48 | 15081.6 | 56 | 54 | osullivan | swatkins |
| 2 | 2026-01-31 | 0 | 40 | 48 | 15081.6 | 56 | 54 | osullivan | swatkins |
| 3 | 2026-02-28 | 1 | 40 | 48 | 15081.6 | 56 | 54 | osullivan | swatkins |
| 4 | 2026-03-31 | 1 | 40 | 48 | 15081.6 | 56 | 55 | osullivan | swatkins |
| 5 | 2026-04-30 | 1 | 40 | 48 | 15081.6 | 56 | 55 | adaniels | swatkins |
| 6 | 2026-05-31 | 2 | 40 | 48 | 15081.6 | 56 | 55 | adaniels | swatkins |
| 7 | 2026-06-30 | 9 | 42 | 50 | 15040 | 58 | 55 | adaniels |   |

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
