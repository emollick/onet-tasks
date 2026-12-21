# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## bnct\_trackdb\_2026-09-21.gpkg

[Open the file](output/bnct_trackdb_2026-09-21.gpkg) · map data, 268 KB

**Table: track** (20 rows)

| fid | geom | track\_id | name | kind | from\_ms | to\_ms | length\_ft | start\_to | end\_to | status | valid\_from | valid\_to | src | remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | M1 | Main Track | MAIN | 0 | 7.43 | 39180 |   |   | IS | 2009-03-01 | 2026-07-26 | 2023 mobile lidar |   |
| 2 | (binary) | L1 | Stony Lead | LEAD | 0 | 0.7396 | 3905 | TO-001 |   | IS | 2009-03-01 |   | 2023 mobile lidar |   |
| 3 | (binary) | L2 | Elevator Lead | LEAD | 0 | 0.8924 | 4712 | TO-009 |   | IS | 2009-03-01 |   | 2023 mobile lidar |   |
| 4 | (binary) | L3 | Pullman Lead | LEAD | 0 | 0.4186 | 2210 | TO-002 |   | RM | 2009-03-01 | 2011-09-14 | VM digitizing |   |
| 5 | (binary) | S1 | 106th St Siding | SIDE | 0 | 0.2608 | 1377.1 | TO-025 | TO-004 | IS | 2009-03-01 |   | 2023 mobile lidar |   |
| 6 | (binary) | S2 | Republic Spur | SIDE | 0 | 0.3496 | 1846 |   |   | OS | 2009-03-01 |   | 2023 mobile lidar | Cut off from the main when TO-005 came out 2026-06-09 |
| 7 | (binary) | S2A | Republic Back Track | SIDE | 0 | 0.171 | 903 | TO-006 |   | OS | 2009-03-01 |   | 2023 mobile lidar | Cut off with S2 2026-06-09 |
| 8 | (binary) | S3 | Interstate Grain | SIDE | 0 | 0.2383 | 1258 | TO-008 |   | IS | 2009-03-01 |   | 2023 mobile lidar |   |
| 9 | (binary) | S4 | Pressed Steel Spur | SIDE | 0 | 0.1356 | 716 | TO-007 |   | RM | 2009-03-01 | 2026-07-29 | 2023 mobile lidar |   |
| 10 | (binary) | S5 | Calumet Cold Storage | SIDE | 0 | 0.2608 | 1377 | TO-010 |   | IS | 2009-03-01 |   | 2023 mobile lidar |   |
| 11 | (binary) | S6 | 138th St Runaround | SIDE | 0 | 0.3349 | 1768.1 | TO-013 | TO-014 | IS | 2009-03-01 |   | 2023 mobile lidar |   |
| 12 | (binary) | S7 | 134th St House Track | SIDE | 0 | 0.1396 | 737.2 | TO-011 | TO-012 | RM | 2009-03-01 | 2017-05-22 | VM digitizing |   |
| 13 | (binary) | Y1 | Yard 1 | YARD | 0 | 0.7006 | 3698.9 | TO-015 | TO-016 | IS | 2009-03-01 |   | 2023 mobile lidar |   |
| 14 | (binary) | Y2 | Yard 2 | YARD | 0 | 0.6324 | 3338.9 | TO-017 | TO-018 | IS | 2009-03-01 |   | 2023 mobile lidar |   |
| 15 | (binary) | Y3 | Yard 3 | YARD | 0 | 0.5642 | 2978.9 | TO-019 | TO-020 | IS | 2009-03-01 |   | 2023 mobile lidar |   |

… (5 more rows in the original file)

**Table: calib\_pt** (11 rows)

| fid | geom | track\_id | ms | kind | valid\_from | valid\_to | remarks |
|---|---|---|---|---|---|---|---|
| 1 | (binary) | M1 | 0 | BEGIN | 2009-03-01 |   |   |
| 2 | (binary) | M1 | 1 | POST | 2009-03-01 |   |   |
| 3 | (binary) | M1 | 2 | POST | 2009-03-01 |   |   |
| 4 | (binary) | M1 | 3 | POST | 2009-03-01 |   |   |
| 5 | (binary) | M1 | 4 | POST | 2009-03-01 |   |   |
| 6 | (binary) | M1 | 5 | POST | 2009-03-01 |   |   |
| 7 | (binary) | M1 | 6 | POST | 2009-03-01 |   |   |
| 8 | (binary) | M1 | 7 | POST | 2009-03-01 |   |   |
| 9 | (binary) | M1 | 7.43 | END | 2009-03-01 |   |   |
| 10 | (binary) | M1 | 3.142 | OTHER | 2026-07-26 |   | Tie-in N, 2026 realignment |
| 11 | (binary) | M1 | 3.868 | OTHER | 2026-07-26 |   | Tie-in S, 2026 realignment |

**Table: turnout** (29 rows)

| fid | geom | asset\_id | track\_id | ms | div\_track | frog\_no | hand | pts\_face | rail\_sec | yr\_in | frog\_yr | stand | status | pos\_q | valid\_from |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | TO-001 | M1 | 0.42 | L1 | 8 | RH | INC | 112RE | 1966 | 1966 | HTR | IS | A | 1966-06-01 |
| 2 | (binary) | TO-002 | M1 | 0.8 | L3 | 8 | RH | INC | 100ARA-A | 1948 | 1948 | HT | RM | A | 1948-06-01 |
| 3 | (binary) | TO-003 | M1 | 1.02 | S1 | 8 | LH | INC | 100ARA-A | 1957 | 1999 | HT | RM | A | 1957-06-01 |
| 4 | (binary) | TO-004 | M1 | 1.28 | S1 | 8 | RH | DEC | 115RE | 2003 | 2003 | HT | IS | A | 2003-06-01 |
| 5 | (binary) | TO-005 | M1 | 2.31 | S2 | 8 | RH | INC | 112RE | 1961 | 1961 | HT | RM | A | 1961-06-01 |
| 6 | (binary) | TO-006 | S2 | 0.14 | S2A | 7 | LH | INC | 100ARA-A | 1961 | 1961 | HT | OS | A | 1961-06-01 |
| 7 | (binary) | TO-007 | M1 | 3.26 | S4 | 8 | RH | INC | 112RE | 1954 | 1954 | HT | RM | A | 1954-06-01 |
| 8 | (binary) | TO-008 | M1 | 3.702 | S3 | 8 | RH | INC | 115RE | 1984 | 2012 | HT | IS | A | 1984-06-01 |
| 9 | (binary) | TO-009 | M1 | 4.32 | L2 | 10 | LH | INC | 115RE | 1992 | 2026 | HT | IS | A | 1992-06-01 |
| 10 | (binary) | TO-010 | L2 | 0.35 | S5 | 8 | RH | INC | 115RE | 1992 | 1992 | HT | IS | A | 1992-06-01 |
| 11 | (binary) | TO-011 | M1 | 4.9 | S7 | 8 | LH | INC | 100ARA-A | 1944 | 1944 | HT | RM | A | 1944-06-01 |
| 12 | (binary) | TO-012 | M1 | 5.04 | S7 | 8 | RH | DEC | 100ARA-A | 1944 | 1944 | HT | RM | A | 1944-06-01 |
| 13 | (binary) | TO-013 | M1 | 5.42 | S6 | 8 | RH | INC | 115RE | 1989 | 1989 | HT | OS | A | 1989-06-01 |
| 14 | (binary) | TO-014 | M1 | 5.76 | S6 | 8 | LH | DEC | 115RE | 1989 | 1989 | HT | IS | A | 1989-06-01 |
| 15 | (binary) | TO-015 | M1 | 6.52 | Y1 | 8 | LH | INC | 112RE | 1971 | 1971 | HT | IS | A | 1971-06-01 |

… (14 more rows and more columns in the original file)

**Table: crossing** (22 rows)

| fid | geom | asset\_id | dot\_no | track\_id | ms | street | warning | surface | width\_ft | status | pos\_q | valid\_from | valid\_to | remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | XR-001 | 326404H | M1 | 0.1872 | E 97th St | XB | TIMB | 28 | IS | B | 2009-03-01 |   |   |
| 2 | (binary) | XR-002 | 326407R | M1 | 0.5659 | E 100th St | GT | TIMB | 48 | IS | B | 2009-03-01 |   |   |
| 3 | (binary) | XR-003 | 326410Y | M1 | 0.9432 | E 103rd St | GT | CONC | 48 | IS | B | 2009-03-01 |   |   |
| 4 | (binary) | XR-004 | 326413G | M1 | 1.3176 | E 106th St | GT | CONC | 36 | IS | B | 2009-03-01 |   |   |
| 5 | (binary) | XR-005 | 326416P | M1 | 1.8166 | E 110th St | FL | TIMB | 44 | IS | B | 2009-03-01 |   |   |
| 6 | (binary) | XR-006 | 326419X | M1 | 2.3276 | E 114th St | GT | RUBR | 36 | IS | B | 2009-03-01 |   |   |
| 7 | (binary) | XR-007 | 326422F | M1 | 2.8359 | E 118th St | FL | TIMB | 44 | IS | B | 2009-03-01 |   |   |
| 8 | (binary) | XR-008 | 326425N | M1 | 3.3343 | E 122nd St | GT | CONC | 48 | RM | B | 2009-03-01 | 2026-07-26 | Panels out and paved over 2026-07-29 |
| 9 | (binary) | XR-009 | 326428W | M1 | 3.5829 | E 124th St | XB | ASPH | 28 | IS | B | 2009-03-01 | 2026-07-26 | Same asset continues on L4 |
| 10 | (binary) | XR-010 | 326431E | M1 | 3.9577 | E 127th St | FL | RUBR | 36 | IS | B | 2009-03-01 |   |   |
| 11 | (binary) | XR-011 | 326434M | M1 | 4.3345 | E 130th St | GT | TIMB | 48 | IS | B | 2009-03-01 |   |   |
| 12 | (binary) | XR-012 | 326437V | M1 | 4.8424 | E 134th St | XB | ASPH | 32 | IS | B | 2009-03-01 |   |   |
| 13 | (binary) | XR-013 | 326440D | M1 | 5.3581 | E 138th St | GT | ASPH | 36 | IS | B | 2009-03-01 |   |   |
| 14 | (binary) | XR-014 | 326443L | M1 | 5.874 | E 142nd St | GT | TIMB | 32 | IS | B | 2009-03-01 |   |   |
| 15 | (binary) | XR-015 | 326446U | M1 | 6.3819 | E 146th St | FL | CONC | 28 | IS | B | 2009-03-01 |   |   |

… (7 more rows in the original file)

**Table: structure** (22 rows)

| fid | geom | asset\_id | track\_id | ms | stype | material | size\_in | length\_ft | yr\_built | status | pos\_q | valid\_from | valid\_to | remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | ST-001 | M1 | 0.2352 | CV | CIP | 24 | 38 | 1911 | IS | B | 2009-03-01 |   | VM sht 2 |
| 2 | (binary) | ST-002 | M1 | 0.884 | BR | TPT |   | 56 | 1938 | IS | A | 2009-03-01 |   | 4-span ballasted timber pile trestle, ditch |
| 3 | (binary) | ST-003 | M1 | 1.447 | CV | VCP | 18 | 40 | 1911 | IS | D | 2009-03-01 |   | VM sht 3 |
| 4 | (binary) | ST-004 | M1 | 1.978 | CV | RCP | 36 | 44 | 1974 | IS | B | 2009-03-01 |   |   |
| 5 | (binary) | ST-005 | M1 | 2.4629 | CV | CIP | 24 | 36 | 1911 | IS | B | 2009-03-01 |   | VM sht 4 |
| 6 | (binary) | ST-006 | M1 | 2.7117 | CV | CMP | 30 | 42 | 1962 | IS | B | 2009-03-01 |   |   |
| 7 | (binary) | ST-007 | M1 | 3.301 | CV | CIP | 24 | 36 | 1911 | AB | B | 2009-03-01 | 2026-07-28 | Grouted and plugged 2026-07-28. STILL IN THE GROUND under the old main |
| 8 | (binary) | ST-008 | M1 | 3.79 | CV | RCP | 30 | 40 | 1958 | IS | B | 2009-03-01 | 2026-07-26 | Same asset continues on L4 |
| 9 | (binary) | ST-009 | M1 | 4.1434 | CV | VCP | 15 | 38 | 1911 | IS | B | 2009-03-01 |   | VM sht 6 |
| 10 | (binary) | ST-010 | M1 | 4.512 | CV | BRK | 30 | 46 | 1896 | IS | D | 2009-03-01 |   | arch, sandstone headwalls. VM sht 6 |
| 11 | (binary) | ST-011 | M1 | 4.933 | BR | DPG |   | 72 | 1927 | IS | A | 2009-03-01 |   | deck plate girder, 1 span, Cottage Cr |
| 12 | (binary) | ST-012 | M1 | 5.561 | CV | CMP | 24 | 40 | 1962 | IS | C | 2009-03-01 |   |   |
| 13 | (binary) | ST-013 | M1 | 5.88 | CV | RCP | 36 | 52 | 1988 | IS | A | 2009-03-01 |   |   |
| 14 | (binary) | ST-014 | M1 | 6.228 | CV | CIP | 18 | 36 | 1911 | IS | D | 2009-03-01 |   | VM sht 8 |
| 15 | (binary) | ST-015 | M1 | 6.704 | CV | RCP | 48 | 118 | 1971 | IS | A | 2009-03-01 |   | runs under yard also |

… (7 more rows in the original file)

**Table: defect** (238 rows)

| fid | geom | defect\_id | track\_id | ms | side | dtype | found\_date | found\_by | closed\_date | close\_code | src\_ref | remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | D-0212 | S3 | 0.1566 | B | XL | 2015-04-15 | SH | 2015-07-14 | RI |   |   |
| 2 | (binary) | D-0213 | S1 | 0.1794 | B | TI | 2015-04-28 | BS | 2015-05-31 | TI |   |   |
| 3 | (binary) | D-0214 | Y4 | 0.4255 | L | RJ | 2015-05-07 | KB | 2015-07-02 | RR |   |   |
| 4 | (binary) | D-0215 | Y4 | 0.4358 | B | XL | 2015-05-09 | BS | 2015-11-24 | RI |   |   |
| 5 | (binary) | D-0216 | L2 | 0.6935 | B | TI | 2015-07-31 | KB | 2016-03-12 | TI |   |   |
| 6 | (binary) | D-0217 | M1 | 5.9099 | L | RJ | 2015-08-01 | KB | 2016-03-06 | RR |   |   |
| 7 | (binary) | D-0218 | Y5 | 0.1816 | L | BR | 2015-08-08 | BS | 2016-02-18 | RR |   |   |
| 8 | (binary) | D-0219 | M1 | 3.3649 | R | RT | 2015-11-10 | SH | 2016-05-06 | RI |   |   |
| 9 | (binary) | D-0220 | S6 | 0.2237 | L | RJ | 2015-11-10 | SPERRY | 2016-02-03 | RR |   |   |
| 10 | (binary) | D-0221 | M1 | 5.2189 | B | GG | 2015-11-12 | SPERRY | 2016-01-26 | RI |   |   |
| 11 | (binary) | D-0222 | M1 | 7.2197 | L | RJ | 2015-11-25 | BS | 2016-05-30 | RI |   |   |
| 12 | (binary) | D-0223 | M1 | 1.0883 | B | GG | 2015-12-11 | BS | 2016-08-06 | RI |   |   |
| 13 | (binary) | D-0224 | M1 | 0.3971 | B | GG | 2015-12-16 | BS | 2016-01-01 | RI |   |   |
| 14 | (binary) | D-0225 | M1 | 1.4522 | B | TI | 2015-12-19 | BS | 2016-08-03 | TI |   |   |
| 15 | (binary) | D-0226 | M1 | 7.2089 | B | TI | 2015-12-31 | KB | 2016-02-19 | TI |   |   |

… (223 more rows in the original file)

**Table: control\_mon** (6 rows)

| fid | geom | mon\_id | easting | northing | elev\_navd88 | descr | established |
|---|---|---|---|---|---|---|---|
| 1 | (binary) | BM-1 | 1,194,391.95 | 1,840,507.28 | 586 | brass disk in N abut wall, retired signal fdn | 2023-10-12 GNSS static, OPUS, NAD83(2011) ep 2010.00 |
| 2 | (binary) | BM-2 | 1,194,708.71 | 1,834,722.18 | 588.59 | 5/8 rebar w/ cap, SW quad 106th St | 2023-10-12 GNSS static, OPUS, NAD83(2011) ep 2010.00 |
| 3 | (binary) | BM-3 | 1,195,603.93 | 1,826,792.29 | 583.385 | brass disk in conc, SE quad 118th St | 2023-10-12 GNSS static, OPUS, NAD83(2011) ep 2010.00 |
| 4 | (binary) | BM-4 | 1,195,490.93 | 1,825,365.53 | 586.05 | 5/8 rebar w/ cap, W R/W line | 2023-10-12 GNSS static, OPUS, NAD83(2011) ep 2010.00 |
| 5 | (binary) | BM-5 | 1,195,166.29 | 1,818,860.12 | 588.564 | brass disk in crossing signal fdn, 130th St | 2023-10-12 GNSS static, OPUS, NAD83(2011) ep 2010.00 |
| 6 | (binary) | BM-6 | 1,194,645.87 | 1,807,709.72 | 583.361 | mag nail &amp; washer, yard office walk | 2023-10-12 GNSS static, OPUS, NAD83(2011) ep 2010.00 |

**Table: rail\_seg** (98 rows)

| fid | rec\_id | track\_id | side | from\_ms | to\_ms | section | roll\_yr | mill | laid\_yr | cond | valid\_from | valid\_to | remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | RS-0001 | M1 | L | 0 | 0.65 | 112RE | 1948 | USS | 1948 | N | 2009-03-01 |   |   |
| 2 | RS-0002 | M1 | L | 0.65 | 1.21 | 115RE | 1981 | BSC | 1981 | N | 2009-03-01 |   |   |
| 3 | RS-0003 | M1 | L | 1.21 | 1.74 | 112RE | 1953 | USS | 1953 | N | 2009-03-01 |   |   |
| 4 | RS-0004 | M1 | L | 1.74 | 2.02 | 115RE | 2006 | SDI | 2006 | N | 2009-03-01 | 2026-06-18 |   |
| 5 | RS-0005 | M1 | L | 2.02 | 2.64 | 115RE | 1981 | BSC | 1981 | N | 2009-03-01 | 2026-06-09 |   |
| 6 | RS-0006 | M1 | L | 2.64 | 3.05 | 112RE | 1953 | USS | 1953 | N | 2009-03-01 |   |   |
| 7 | RS-0007 | M1 | L | 3.05 | 3.52 | 115RE | 1994 | BSC | 1994 | N | 2009-03-01 | 2026-07-26 |   |
| 8 | RS-0008 | M1 | L | 3.52 | 4.18 | 115RE | 1978 | CFI | 1978 | N | 2009-03-01 | 2026-07-26 |   |
| 9 | RS-0009 | M1 | L | 4.18 | 4.71 | 112RE | 1951 | ILL | 1951 | N | 2009-03-01 |   |   |
| 10 | RS-0010 | M1 | L | 4.71 | 5.34 | 115RE | 1989 | BSC | 1989 | N | 2009-03-01 | 2026-06-11 |   |
| 11 | RS-0011 | M1 | L | 5.34 | 6.02 | 115RE | 1984 | CFI | 1984 | N | 2009-03-01 |   |   |
| 12 | RS-0012 | M1 | L | 6.02 | 6.55 | 112RE | 1951 | ILL | 1951 | N | 2009-03-01 | 2026-07-02 |   |
| 13 | RS-0013 | M1 | L | 6.55 | 7.43 | 100ARA-A | 1937 | ILL | 1962 | S | 2009-03-01 |   |   |
| 14 | RS-0014 | M1 | R | 0 | 0.58 | 112RE | 1948 | USS | 1948 | N | 2009-03-01 |   |   |
| 15 | RS-0015 | M1 | R | 0.58 | 1.36 | 115RE | 1981 | BSC | 1981 | N | 2009-03-01 |   |   |

… (83 more rows in the original file)

**Table: tie\_seg** (41 rows)

| fid | rec\_id | track\_id | from\_ms | to\_ms | tie\_type | spacing\_in | prog\_yr | valid\_from | valid\_to | remarks |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | TS-0001 | M1 | 0 | 0.9 | HW | 21 | 2012 | 2012-09-01 |   |   |
| 2 | TS-0002 | M1 | 0.9 | 1.85 | HW | 21 | 2019 | 2019-09-01 |   |   |
| 3 | TS-0003 | M1 | 1.85 | 2.7 | HW | 21 | 2016 | 2016-09-01 |   |   |
| 4 | TS-0004 | M1 | 2.7 | 3.4 | HW | 21 | 2009 | 2009-03-01 | 2026-06-22 |   |
| 5 | TS-0005 | M1 | 3.4 | 4.3 | HW | 21 | 2014 | 2014-09-01 | 2026-07-14 |   |
| 6 | TS-0006 | M1 | 4.3 | 5.1 | HW | 21 | 2008 | 2009-03-01 | 2026-07-14 |   |
| 7 | TS-0007 | M1 | 5.1 | 6 | HW | 21 | 2021 | 2021-09-01 |   |   |
| 8 | TS-0008 | M1 | 6 | 7.43 | HW | 21 | 2011 | 2011-09-01 |   |   |
| 9 | TS-0009 | L1 | 0 | 0.7396 | HW | 24 | 2006 | 2009-03-01 |   |   |
| 10 | TS-0010 | L2 | 0 | 0.8924 | HW | 24 | 2013 | 2013-09-01 | 2026-07-21 |   |
| 11 | TS-0011 | S1 | 0 | 0.2608 | HW | 24 | 2010 | 2010-09-01 |   |   |
| 12 | TS-0012 | S2 | 0 | 0.3496 | HW | 24 | 1998 | 2009-03-01 |   |   |
| 13 | TS-0013 | S2A | 0 | 0.171 | HW | 24 | 1989 | 2009-03-01 |   |   |
| 14 | TS-0014 | S3 | 0 | 0.2383 | HW | 24 | 2012 | 2012-09-01 |   |   |
| 15 | TS-0015 | S4 | 0 | 0.1356 | HW | 24 | 1996 | 2009-03-01 | 2026-07-29 |   |

… (26 more rows in the original file)

**Table: class\_seg** (19 rows)

| fid | rec\_id | track\_id | from\_ms | to\_ms | fra\_class | max\_mph | valid\_from | valid\_to | remarks |
|---|---|---|---|---|---|---|---|---|---|
| 1 | CS-0001 | M1 | 0 | 0.65 | 1 | 10 | 2014-01-01 |   |   |
| 2 | CS-0002 | M1 | 0.65 | 6.4 | 2 | 25 | 2014-01-01 |   |   |
| 3 | CS-0003 | M1 | 6.4 | 7.43 | 1 | 10 | 2014-01-01 |   |   |
| 4 | CS-0004 | L1 | 0 | 0.7396 | 1 | 10 | 2014-01-01 |   |   |
| 5 | CS-0005 | L2 | 0 | 0.8924 | 1 | 10 | 2014-01-01 |   |   |
| 6 | CS-0006 | S1 | 0 | 0.2608 | 1 | 10 | 2014-01-01 |   |   |
| 7 | CS-0007 | S2 | 0 | 0.3496 | 1 | 10 | 2014-01-01 |   |   |
| 8 | CS-0008 | S2A | 0 | 0.171 | 1 | 10 | 2014-01-01 |   |   |
| 9 | CS-0009 | S3 | 0 | 0.2383 | 1 | 10 | 2014-01-01 |   |   |
| 10 | CS-0010 | S4 | 0 | 0.1356 | 1 | 10 | 2014-01-01 | 2026-07-29 |   |
| 11 | CS-0011 | S5 | 0 | 0.2608 | 1 | 10 | 2014-01-01 |   |   |
| 12 | CS-0012 | S6 | 0 | 0.3349 | 1 | 10 | 2014-01-01 |   |   |
| 13 | CS-0013 | Y1 | 0 | 0.7006 | 1 | 10 | 2014-01-01 |   |   |
| 14 | CS-0014 | Y2 | 0 | 0.6324 | 1 | 10 | 2014-01-01 |   |   |
| 15 | CS-0015 | Y3 | 0 | 0.5642 | 1 | 10 | 2014-01-01 |   |   |

… (4 more rows in the original file)

**Table: curve** (12 rows)

| fid | curve\_id | track\_id | from\_ms | to\_ms | degree | delta | elev\_in | valid\_from | valid\_to | remarks |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | CU-01 | M1 | 0.7859 | 0.8427 | 3 | 9 | 1 | 2009-03-01 |   |   |
| 2 | CU-02 | M1 | 1.8667 | 1.9328 | 4 | 14 | 1.5 | 2009-03-01 |   |   |
| 3 | CU-03 | M1 | 2.5782 | 2.6605 | 3 | 13 | 1 | 2009-03-01 |   |   |
| 4 | CU-04 | M1 | 3.521 | 3.5775 | 2 | 6 | 0.5 | 2009-03-01 | 2026-07-26 | Same asset continues on L4 |
| 5 | CU-05 | M1 | 4.5512 | 4.6459 | 4 | 20 | 1.5 | 2009-03-01 |   |   |
| 6 | CU-06 | M1 | 5.0893 | 5.2741 | 2.5 | 24 | 1 | 2009-03-01 |   |   |
| 7 | CU-07 | M1 | 6.248 | 6.3426 | 2 | 10 | 0.5 | 2009-03-01 |   |   |
| 8 | CU-04 | L4 | 0.2923 | 0.3491 | 2 | 6 | 0.5 | 2026-07-26 |   | Was M1 3.5210 to 3.5775 |
| 9 | CU-08 | M1 | 3.142 | 3.2165 | 6 | 25 | 1 | 2026-07-26 |   | GCSM curve 4A |
| 10 | CU-09 | M1 | 3.3255 | 3.409 | 6 | 28 | 1 | 2026-07-26 |   | GCSM curve 4B |
| 11 | CU-10 | M1 | 3.6104 | 3.6938 | 6 | 28 | 1 | 2026-07-26 |   | GCSM curve 4C |
| 12 | CU-11 | M1 | 3.7935 | 3.868 | 6 | 25 | 1 | 2026-07-26 |   | GCSM curve 4D |

**Table: code\_list** (66 rows)

| fid | domain | code | meaning |
|---|---|---|---|
| 1 | status | IS | In service |
| 2 | status | OS | Out of service |
| 3 | status | RM | Removed |
| 4 | status | AB | Abandoned in place |
| 5 | track\_kind | MAIN | Main track |
| 6 | track\_kind | LEAD | Lead |
| 7 | track\_kind | SIDE | Siding, spur, runaround |
| 8 | track\_kind | YARD | Yard track |
| 9 | pos\_q | A | Survey, 0.5 ft or better |
| 10 | pos\_q | B | GNSS tablet, 2 ft or better |
| 11 | pos\_q | C | Orthophoto, 5 ft |
| 12 | pos\_q | D | Scaled from valuation map, 50 ft |
| 13 | side | L | Left rail facing increasing measure |
| 14 | side | R | Right rail facing increasing measure |
| 15 | side | B | Both / whole track |

… (51 more rows in the original file)

**Table: edit\_log** (271 rows)

| fid | edit\_date | editor | table\_name | rec\_id | action | fields | source |
|---|---|---|---|---|---|---|---|
| 1 | 2023-11-04 | LE | defect | D-0317 | C | closed\_date,close\_code | per foreman sheet |
| 2 | 2023-11-14 | BS | structure | ST-008 | C | pos\_q | re-shot |
| 3 | 2023-11-21 | NG | defect | D-0327 | C | closed\_date,close\_code | per foreman sheet |
| 4 | 2023-12-01 | BS | defect | D-0274 | A | (all) | from inspection sheet |
| 5 | 2023-12-03 | NG | structure | ST-011 | C | pos\_q | re-shot |
| 6 | 2024-02-05 | NG | rail\_seg | RS-0003 | C | mill | brand read in field |
| 7 | 2024-02-09 | NG | defect | D-0227 | C | closed\_date,close\_code | per foreman sheet |
| 8 | 2024-02-14 | BS | defect | D-0233 | C | closed\_date,close\_code | per foreman sheet |
| 9 | 2024-02-22 | LE | crossing | XR-002 | C | surface | crossing rehab |
| 10 | 2024-05-03 | NG | rail\_seg | RS-0003 | C | mill | brand read in field |
| 11 | 2024-05-26 | BS | rail\_seg | RS-0054 | C | mill | brand read in field |
| 12 | 2024-06-07 | BS | structure | ST-017 | C | pos\_q | re-shot |
| 13 | 2024-06-10 | NG | structure | ST-014 | C | pos\_q | re-shot |
| 14 | 2024-07-21 | BS | rail\_seg | RS-0021 | C | mill | brand read in field |
| 15 | 2024-07-23 | BS | crossing | XR-013 | C | surface | crossing rehab |

… (256 more rows in the original file)

## WO\_26-067\_change\_list.xlsx

[Open the file](output/WO_26-067_change_list.xlsx) · Excel workbook, 142 KB

**Sheet: Change list**

| WO 26-067: track database changes, May 29 to September 11, 2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 185 records, one line each, in order of work date. 100 added, 19 changed, 56 closed, 10 added and then closed over the summer. To save time, filter "Check" to Work. "Split only" is paperwork: a run of rail or ties gets cut into pieces when work is done in the middle of it. "Moved to L4" is old main … |   |   |   |   |   |   |   |   |   |   |   |
| Line | Work date | Did what | Kind | Record | Where | What it was | What it is now | Where I got it | Check | Why, and notes | Bradley OK |
| 1 | 2026-06-03 | Added | Defect | D-0425 | Main, MP 5 + 779 ft (5.1500), west rail (R) | Not on file | Open. Rail head (RH), found 6/3/2026 by BS. "head flattened, 10 in" | Tablet T2603 | Work | Low rail in C6. The relay on 6/11 was the high rail only, so this stays open. |   |
| 2 | 2026-06-03 | Added, then closed | Defect | D-0426 | Main, MP 5 + 1,065 ft (5.2050), east rail (L) | Not on file | Rail head (RH), found 6/3/2026 by BS. "shelly spot abt 6 in". Closed 6/11/2026, rail changed (RR) | Tablet T2604; WO 26-041; daily 121 | Work | High rail in C6, found 8 days before the relay. |   |
| 3 | 2026-06-04 | Closed | Defect | D-0380 | Main, MP 0 + 1,637 ft (0.3100), west rail (R) | Open. Joint (RJ), found 4/14/2025 by SPERRY | Closed 6/4/2026, rail changed (RR) | Track work log, Defects tab | Work | 16 ft plug |   |
| 4 | 2026-06-08 | Added | Defect | D-0427 | L4 Grain Lead, 1,423 ft (0.2696), east rail (R) | Not on file | Open. Joint (RJ), found 6/8/2026 by BS. "loose bolts 2 of 4". Found at M1 3.6000, east rail; see note | Tablet T2606; WO 26-052; dailies 151, 154 | Work | Found on the old main. Moves to the Grain Lead on 7/26. Has not moved. Old main there is the Grain Lead now. Same rail; left and right swap on L4. |   |
| 5 | 2026-06-08 | Added, then closed | Defect | D-0428 | Main, MP 3 + 1,328 ft (3.2500), west rail (R) | Not on file | Joint (RJ), found 6/8/2026 by BS. "bar cracked, top". Closed 7/26/2026, track taken up (TR) | Tablet T2608; WO 26-052; dailies 151, 154 | Work | On the piece of old main that was later taken up. On the old main between the N tie-in and the bumper, which is gone. |   |
| 6 | 2026-06-09 | Added | Defect | D-0429 | Main, MP 1 + 4,894 ft (1.9250), east rail (L) | Not on file | Open. Joint (RJ), found 6/9/2026 by BS. "batter". Found on the west rail; see note | Tablet T2609; WO 26-044; daily 124 | Work | Found 6/9 on the west rail, before C2 was transposed. Nothing was cropped out, so the defect went across with its rail. Same footage, other side. Still open. |   |
| 7 | 2026-06-09 | Closed | Switch | TO-005 | Main, MP 2 + 1,633 ft (2.3100) | No. 8 RH, 112RE, put in 1961, hand throw stand, southbound trains meet the points first (INC), goes to S2, in service | Closed 6/9/2026, removed | WO 26-040; daily 118 | Work | Switch taken out, main straight railed. |   |
| 8 | 2026-06-09 | Changed | Track | S2 | S2 Republic Spur, whole track | Status in service; starts at TO-005 | Status out of service; starts at blank | WO 26-040; daily 118 | Work | No way in by rail with the switch gone. Derail and stop sign set. Track is still there. |   |
| 9 | 2026-06-09 | Changed | Track | S2A | S2A Back Track, whole track | Status in service | Status out of service | WO 26-040; daily 118 | Work | Only reached through S2. |   |
| 10 | 2026-06-09 | Changed | Switch | TO-006 | S2 Republic Spur, 739 ft (0.1400) | Status in service | Status out of service | WO 26-040; daily 118 | Work | Switch is still there but nothing can get to it. Marked out of service with S2 (my call). |   |
| 11 | 2026-06-09 | Closed | Rail | RS-0005 | Main, MP 2 + 105 ft to MP 2 + 3,372 ft (2.0200 to 2.6400), east rail (L) | 115RE, rolled 1981 Beth. Steelton, laid 1981 new | Closed 6/9/2026. See the RS-0057, RS-0058, RS-0059 lines | WO 26-040; daily 118 | Split only |   |   |
| 12 | 2026-06-09 | Added | Rail | RS-0057 | Main, MP 2 + 105 ft to MP 2 + 1,625 ft (2.0200 to 2.3085), east rail (L) | Part of RS-0005 | 115RE, rolled 1981 Beth. Steelton, laid 1981 new | WO 26-040; daily 118 | Split only | What is left of RS-0005 north of the work. Material not changed. |   |
| 13 | 2026-06-09 | Added | Rail | RS-0058 | Main, MP 2 + 1,625 ft to MP 2 + 1,721 ft (2.3085 to 2.3267), east rail (L) | RS-0005: 115RE, rolled 1981 Beth. Steelton, laid 1981 new | 115RE, rolled 1988 Beth. Steelton, laid 2026 relay | WO 26-040; daily 118 | Work | 96 ft of relay rail, from 8 ft north of the old points. |   |
| 14 | 2026-06-09 | Added | Rail | RS-0059 | Main, MP 2 + 1,721 ft to MP 2 + 3,372 ft (2.3267 to 2.6400), east rail (L) | Part of RS-0005 | 115RE, rolled 1981 Beth. Steelton, laid 1981 new | WO 26-040; daily 118 | Split only | What is left of RS-0005 south of the work. Material not changed. |   |
| 15 | 2026-06-09 | Closed | Rail | RS-0018 | Main, MP 2 + 1,106 ft to MP 2 + 4,741 ft (2.2100 to 2.9000), west rail (R) | 115RE, rolled 1981 Beth. Steelton, laid 1981 new | Closed 6/9/2026. See the RS-0060, RS-0061, RS-0062 lines | WO 26-040; daily 118 | Split only |   |   |
| 16 | 2026-06-09 | Added | Rail | RS-0060 | Main, MP 2 + 1,106 ft to MP 2 + 1,625 ft (2.2100 to 2.3085), west rail (R) | Part of RS-0018 | 115RE, rolled 1981 Beth. Steelton, laid 1981 new | WO 26-040; daily 118 | Split only | What is left of RS-0018 north of the work. Material not changed. |   |
| 17 | 2026-06-09 | Added | Rail | RS-0061 | Main, MP 2 + 1,625 ft to MP 2 + 1,721 ft (2.3085 to 2.3267), west rail (R) | RS-0018: 115RE, rolled 1981 Beth. Steelton, laid 1981 new | 115RE, rolled 1988 Beth. Steelton, laid 2026 relay | WO 26-040; daily 118 | Work | 96 ft of relay rail, from 8 ft north of the old points. |   |
| 18 | 2026-06-09 | Added | Rail | RS-0062 | Main, MP 2 + 1,721 ft to MP 2 + 4,741 ft (2.3267 to 2.9000), west rail (R) | Part of RS-0018 | 115RE, rolled 1981 Beth. Steelton, laid 1981 new | WO 26-040; daily 118 | Split only | What is left of RS-0018 south of the work. Material not changed. |   |
| 19 | 2026-06-10 | Added | Defect | D-0430 | L1 Stony Lead, 1,220 ft (0.2310), right rail (R) | Not on file | Open. Joint (RJ), found 6/10/2026 by KB. "1 bolt missing" | Tablet T2612 | Work | Not the same as D-0419, which is 111 ft north on the other rail. |   |
| 20 | 2026-06-11 | Closed | Rail | RS-0010 | Main, MP 4 + 3,748 ft to MP 5 + 1,767 ft (4.7100 to 5.3400), east rail (L) | 115RE, rolled 1989 Beth. Steelton, laid 1989 new | Closed 6/11/2026. See the RS-0063, RS-0064, RS-0065 lines | WO 26-041; daily 121 | Split only |   |   |
| 21 | 2026-06-11 | Added | Rail | RS-0063 | Main, MP 4 + 3,748 ft to MP 5 + 312 ft (4.7100 to 5.0600), east rail (L) | Part of RS-0010 | 115RE, rolled 1989 Beth. Steelton, laid 1989 new | WO 26-041; daily 121 | Split only | What is left of RS-0010 north of the work. Material not changed. |   |
| 22 | 2026-06-11 | Added | Rail | RS-0064 | Main, MP 5 + 312 ft to MP 5 + 1,610 ft (5.0600 to 5.3099), east rail (L) | RS-0010: 115RE, rolled 1989 Beth. Steelton, laid 1989 new | 115RE, rolled 2025 Steel Dynamics, laid 2026 new | WO 26-041; daily 121 | Work | 1,298 ft. High rail in C6 is the east rail (curve turns right going south). |   |
| 23 | 2026-06-11 | Added | Rail | RS-0065 | Main, MP 5 + 1,610 ft to MP 5 + 1,767 ft (5.3099 to 5.3400), east rail (L) | Part of RS-0010 | 115RE, rolled 1989 Beth. Steelton, laid 1989 new | WO 26-041; daily 121 | Split only | What is left of RS-0010 south of the work. Material not changed. |   |
| 24 | 2026-06-11 | Closed | Defect | D-0393 | Main, MP 5 + 613 ft (5.1180), east rail (L) | Open. Rail head (RH), found 7/3/2025 by SPERRY | Closed 6/11/2026, rail changed (RR) | WO 26-041; daily 121 | Work |   |   |
| 25 | 2026-06-11 | Closed | Defect | D-0372 | Main, MP 5 + 1,257 ft (5.2420), east rail (L) | Open. Rail head (RH), found 2/11/2025 by BS | Closed 6/11/2026, rail changed (RR) | WO 26-041; daily 121 | Work |   |   |
| 26 | 2026-06-11 | Closed | Defect | D-0365 | Main, MP 5 + 1,598 ft (5.3075), east rail (L) | Open. Rail head (RH), found 11/22/2024 by BS | Closed 6/11/2026, rail changed (RR) | WO 26-041; daily 121 | Work | At MP 5 + 1,598 ft, which is 12 ft inside the south end of the relay. (MP 5 to MP 6 is 5,196 ft, not 5,280.) |   |
| 27 | 2026-06-11 | Closed | Defect | D-0419 | L1 Stony Lead, 1,109 ft (0.2100), left rail (L) | Open. Joint (RJ), found 3/11/2026 by BS | Closed 6/11/2026, rail changed (RR) | Track work log, Defects tab | Work | 18 ft plug |   |
| 28 | 2026-06-16 | Added | Defect | D-0431 | Y2, 420 ft (0.0796), east rail (L) | Not on file | Open. Rail head (RH), found 6/16/2026 by BS. "engine burn" | Tablet T2614 | Work |   |   |
| 29 | 2026-06-16 | Added, then closed | Defect | D-0432 | Y3, 300 ft (0.0569), east rail (L) | Not on file | Joint (RJ), found 6/16/2026 by BS. "batter, both ends". Closed 8/20/2026, rail changed (RR) | Tablet T2615; WO 26-060; daily 166 | Work | Inside the 120 to 620 ft later relaid. |   |
| 30 | 2026-06-16 | Added | Defect | D-0433 | Y3, 910 ft (0.1724), west rail (R) | Not on file | Open. Joint (RJ), found 6/16/2026 by BS. "cracked bar" | Tablet T2618 | Work | South of the Y3 relay, so it stays open. |   |
| 31 | 2026-06-16 | Changed | Crossing | XR-003 | Main, MP 0 + 4,980 ft (0.9432), E 103rd St | Surface rubber panel; width (ft) 44 | Surface concrete panel; width (ft) 48 | WO 26-043 | Work |   |   |
| 32 | 2026-06-18 | Closed | Rail | RS-0004 | Main, MP 1 + 3,915 ft to MP 2 + 105 ft (1.7400 to 2.0200), east rail (L) | 115RE, rolled 2006 Steel Dynamics, laid 2006 new | Closed 6/18/2026. See the RS-0066, RS-0067, RS-0068 lines | WO 26-044; daily 124 | Split only |   |   |
| 33 | 2026-06-18 | Added | Rail | RS-0066 | Main, MP 1 + 3,915 ft to MP 1 + 4,586 ft (1.7400 to 1.8667), east rail (L) | Part of RS-0004 | 115RE, rolled 2006 Steel Dynamics, laid 2006 new | WO 26-044; daily 124 | Split only | What is left of RS-0004 north of the work. Material not changed. |   |
| 34 | 2026-06-18 | Added | Rail | RS-0067 | Main, MP 1 + 4,586 ft to MP 1 + 4,935 ft (1.8667 to 1.9328), east rail (L) | RS-0004: 115RE, rolled 2006 Steel Dynamics, laid 2006 new | 115RE, rolled 1987 Beth. Steelton, laid 2026 relay | WO 26-044; daily 124 | Work | C2 transposed. This is the old west rail, now on the east side. |   |
| 35 | 2026-06-18 | Added | Rail | RS-0068 | Main, MP 1 + 4,935 ft to MP 2 + 105 ft (1.9328 to 2.0200), east rail (L) | Part of RS-0004 | 115RE, rolled 2006 Steel Dynamics, laid 2006 new | WO 26-044; daily 124 | Split only | What is left of RS-0004 south of the work. Material not changed. |   |
| 36 | 2026-06-18 | Closed | Rail | RS-0017 | Main, MP 1 + 4,233 ft to MP 2 + 1,106 ft (1.8000 to 2.2100), west rail (R) | 115RE, rolled 1987 Beth. Steelton, laid 1987 new | Closed 6/18/2026. See the RS-0069, RS-0070, RS-0071 lines | WO 26-044; daily 124 | Split only |   |   |
| 37 | 2026-06-18 | Added | Rail | RS-0069 | Main, MP 1 + 4,233 ft to MP 1 + 4,586 ft (1.8000 to 1.8667), west rail (R) | Part of RS-0017 | 115RE, rolled 1987 Beth. Steelton, laid 1987 new | WO 26-044; daily 124 | Split only | What is left of RS-0017 north of the work. Material not changed. |   |
| 38 | 2026-06-18 | Added | Rail | RS-0070 | Main, MP 1 + 4,586 ft to MP 1 + 4,935 ft (1.8667 to 1.9328), west rail (R) | RS-0017: 115RE, rolled 1987 Beth. Steelton, laid 1987 new | 115RE, rolled 2006 Steel Dynamics, laid 2026 relay | WO 26-044; daily 124 | Work | C2 transposed. This is the old east rail, now on the west side. |   |
| 39 | 2026-06-18 | Added | Rail | RS-0071 | Main, MP 1 + 4,935 ft to MP 2 + 1,106 ft (1.9328 to 2.2100), west rail (R) | Part of RS-0017 | 115RE, rolled 1987 Beth. Steelton, laid 1987 new | WO 26-044; daily 124 | Split only | What is left of RS-0017 south of the work. Material not changed. |   |
| 40 | 2026-06-18 | Changed | Defect | D-0358 | Main, MP 1 + 4,683 ft (1.8850), east rail (L) | Open. Rail head (RH), found 8/24/2024 by SPERRY. At Main, MP 1 + 4,683 ft (1.8850), west rail (R) | Open. At Main, MP 1 + 4,683 ft (1.8850), east rail (L) | WO 26-044; daily 124 | Work | Nothing was cropped out, so the defect went across with its rail. Same footage, other side. Still open. |   |
| 41 | 2026-06-18 | Changed | Defect | D-0378 | Main, MP 1 + 4,825 ft (1.9120), west rail (R) | Open. Joint (RJ), found 3/28/2025 by KB. At Main, MP 1 + 4,825 ft (1.9120), east rail (L) | Open. At Main, MP 1 + 4,825 ft (1.9120), west rail (R) | WO 26-044; daily 124 | Work | Nothing was cropped out, so the defect went across with its rail. Same footage, other side. Still open. |   |
| 42 | 2026-06-22 | Closed | Ties | TS-0004 | Main, MP 2 + 3,688 ft to MP 3 + 2,125 ft (2.7000 to 3.4000) | Hardwood, 21 in centers, last renewed 2009 | Closed 6/22/2026. See the TS-0023, TS-0024, TS-0025 lines | WO 26-045 | Split only |   |   |
| 43 | 2026-06-22 | Added | Ties | TS-0023 | Main, MP 2 + 3,688 ft to MP 2 + 4,100 ft (2.7000 to 2.7783) | Part of TS-0004 | Hardwood, 21 in centers, last renewed 2009 | WO 26-045 | Split only | What is left of TS-0004 north of the work. Material not changed. |   |
| 44 | 2026-06-22 | Added | Ties | TS-0024 | Main, MP 2 + 4,100 ft to MP 3 + 600 ft (2.7783 to 3.1130) | TS-0004: Hardwood, 21 in centers, last renewed 2009 | Hardwood, 21 in centers, last renewed 2026 | WO 26-045 | Work | 520 ties. |   |
| 45 | 2026-06-22 | Added, then closed | Ties | TS-0025 | Main, MP 3 + 600 ft to MP 3 + 2,125 ft (3.1130 to 3.4000) | Part of TS-0004 | Hardwood, 21 in centers, last renewed 2009. Closed 7/26/2026 | WO 26-045; WO 26-052; Grand Crossing 26-118 drawing | Split only | What is left of TS-0004 south of the work. Material not changed. Ran through the realignment. |   |
| 46 | 2026-06-22 | Closed | Defect | D-0385 | Main, MP 2 + 5,005 ft (2.9500) | Open. Ties (TI), found 5/21/2025 by SH | Closed 6/22/2026, ties renewed (TI) | WO 26-045 | Work |   |   |
| 47 | 2026-06-23 | Closed | Defect | D-0383 | Main, MP 5 + 3,429 ft (5.6600), west rail (R) | Open. Joint (RJ), found 5/4/2025 by BS | Closed 6/23/2026, rail changed (RR) | Track work log, Defects tab | Work | 19 ft 6 in plug |   |
| 48 | 2026-06-24 | Added | Defect | D-0434 | Main, MP 1 + 2,275 ft (1.4300), west rail (R) | Not on file | Open. Rail head (RH), found 6/24/2026 by BS. "shell, 2 spots 1 ft apart" | Tablet T2620 | Work | North of where the steel ran out (relay starts at MP 1 + 2,430 ft), so it stays open. |   |
| 49 | 2026-06-24 | Added | Defect | D-0435 | Main, MP 5 + 520 ft (5.1000), east rail (L) | Not on file | Open. Joint (RJ), found 6/24/2026 by BS. "new rail, bolts need retorque" | Tablet T2621 | Work | On the new C6 high rail. |   |
| 50 | 2026-06-24 | Added, then closed | Defect | D-0436 | Main, MP 1 + 3,174 ft (1.5999), west rail (R) | Not on file | Rail head (RH), found 6/24/2026 by BS. "shell". Closed 7/1/2026, rail changed (RR) | Tablet T2622; WO 26-047; dailies 130, 133 | Work | Inside the part of the MP 1 relay that was done. |   |
| 51 | 2026-06-25 | Closed | Switch | TO-003 | Main, MP 1 + 106 ft (1.0200) | No. 8 LH, 100ARA-A, put in 1957, hand throw stand, southbound trains meet the points first (INC), goes to S1, in service | Closed 6/25/2026, removed | WO 26-046; daily 127 | Work | Old No. 8 out as a panel. |   |
| 52 | 2026-06-25 | Added | Switch | TO-025 | Main, MP 1 + 106 ft (1.0200) | Not on file | No. 10 LH, 115RE, put in 2026, low profile stand, southbound trains meet the points first (INC), goes to S1, in service | WO 26-046; daily 127 | Work | Points on the old mark, so same measure. |   |
| 53 | 2026-06-25 | Changed | Track | S1 | S1 106th St Siding, whole track | Starts at TO-003 | Starts at TO-025 | WO 26-046; daily 127 | Work | North switch has a new number. |   |
| 54 | 2026-07-01 | Closed | Rail | RS-0016 | Main, MP 1 + 1,905 ft to MP 1 + 4,233 ft (1.3600 to 1.8000), west rail (R) | 112RE, rolled 1953 US Steel, laid 1953 new | Closed 7/1/2026. See the RS-0072, RS-0073, RS-0074 lines | WO 26-047; dailies 130, 133 | Split only |   |   |
| 55 | 2026-07-01 | Added | Rail | RS-0072 | Main, MP 1 + 1,905 ft to MP 1 + 2,430 ft (1.3600 to 1.4593), west rail (R) | Part of RS-0016 | 112RE, rolled 1953 US Steel, laid 1953 new | WO 26-047; dailies 130, 133 | Split only | What is left of RS-0016 north of the work. Material not changed. |   |
| 56 | 2026-07-01 | Added | Rail | RS-0073 | Main, MP 1 + 2,430 ft to MP 1 + 3,300 ft (1.4593 to 1.6237), west rail (R) | RS-0016: 112RE, rolled 1953 US Steel, laid 1953 new | 115RE, rolled 2025 Steel Dynamics, laid 2026 new | WO 26-047; dailies 130, 133 | Work | 870 ft, worked north from + 3,300. The plan was 1,300 ft; + 2,000 to + 2,430 was not done. |   |
| 57 | 2026-07-01 | Added | Rail | RS-0074 | Main, MP 1 + 3,300 ft to MP 1 + 4,233 ft (1.6237 to 1.8000), west rail (R) | Part of RS-0016 | 112RE, rolled 1953 US Steel, laid 1953 new | WO 26-047; dailies 130, 133 | Split only | What is left of RS-0016 south of the work. Material not changed. |   |

… (128 more rows in the original file)

**Sheet: Looked at, no change**

| Log entries and tablet shots that did not change the database |   |   |   |
|---|---|---|---|
| So you can see nothing was skipped. Everything else in the log, the dailies and the tablet export is on the Change list. |   |   |   |
| From | Item | What it says | What I did with it |
| Work log | WO 26-042 | Surfaced C6, 1,500 ft | Surfacing is not kept in the database. D-0403 (gage) in C6 stays open until it is rechecked. |
| Work log | WO 26-048 | Bridge MP 4.93, 6 walkway planks | No field for it. ST-011 not changed. |
| Work log | WO 26-052 (Misc) | 10 mph slow order on new main, lifted 8/14 | Temporary slow orders do not change the class. New main is Class 2, 25 mph, same as before. |
| Work log | WO 26-056 | Brush, MP 6.0 to 6.5 | Not kept in the database. |
| Work log | WO 26-059 | Y2 N switch (TO-017) surfaced, 14 switch ties | No field for switch ties. |
| Work log | WO 26-062 | 134th St flangeways cleaned | Nothing to change. Clears tablet photo T2629. |
| Work log | WO 26-065 | Weed spray, yard | Not kept in the database. |
| Work log | WO 26-066 | 10 mph slow order, MP 3.95 to 4.05 | Temporary slow order. On the counter that is MP 3 + 5,251 ft to MP 4 + 264 ft. |
| Daily 142 | Siding S switch | 62 ft north of plan | Agrees with the surveyor's field shot (point 217), to the foot. The drawing and DXF still show the plan spot. |
| Daily 169 | Shelly rail past MP 4, both ways | "next few hundred feet" | No footage, so no new defects opened. Only D-0408 (4.0120, west rail) is on file there. Needs shots. |
| Tablet | T2616 | Gage 57 3/8, Y4 | Same spot as D-0422 (4 ft away), already on the books. |
| Tablet | T2632 | "D-0360, no worse" | Already on the books as D-0360. |
| Tablet | T2653 | Joint batter, MP 2.87 east rail | Same spot and rail as D-0364 (4 ft away), already on the books. |
| Tablet | T2650 | 36 in concrete pipe under trees | This is ST-013. Tablet was only good to 14 ft there. ST-013 is already at survey grade, so it was left alone. |
| Tablet | T2662 | Looked for ST-014, brush too thick | Not found. ST-014 stays where the old map puts it, good to about 50 ft. |
| Tablet | T2605 (photo) | Bridge approach low, "watch", MP 4.933 | A photo, not a defect shot. Not opened. Sandra to decide. |
| Tablet | T2610 (photo) | Crossbuck hit, E 100th St, NE | Signs are not kept in the database. |
| Tablet | T2611 | Sign missing, Frontage Rd crossing on L1 (XR-017) | Signs are not kept in the database. |
| Tablet | T2648 (photo) | Stop sign faded, S Muskegon Ave on L2 (XR-019) | Signs are not kept in the database. |
| Tablet | T2619 | S2 switch gone, stop sign OK | Agrees with WO 26-040. |
| Tablet | T2634 | New S1 N switch, wants oil | Agrees with WO 26-046. |
| Tablet | T2637, T2661 | 122nd new panels OK; 124th bell test OK | Agree with the surveyor's crossing points. |
| Tablet | T2638, T2639 | Bumper; south siding switch | Within 5 ft of the surveyor's points. The survey is better, so I used that. |
| Tablet | T2641 | Grain switch, plates dry | Agrees with TO-008. |
| Tablet | T2644 | S6 N points clamped | Agrees with WO 26-057. |
| Tablet | T2607, T2617, T2631, T2654, T2657, T2629 | S4 gate, derail locked, fouling paint, brush, standing water, 134th flangeway | Notes only. |
| Tablet | T2601, T2602, T2613, T2623, T2626, T2640, T2647, T2656, T2660 | Check shots on our monuments | Used to prove the tablet correction. Raw shots read 3.1 ft west and 2.9 ft north of the monuments. After correction every one is inside 0.7 ft. |

**Sheet: Open defects**

| Open defects as of September 11, 2026: 39 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Feet are from the MP sign along the main, or from the switch points on other tracks. On the Grain Lead (L4) that is from the lead switch, going north. S2 is out of service. |   |   |   |   |   |   |   |   |   |
| Defect | Track | Where | Measure | Rail | Type | Found | By | Since May | Remarks |
| D-0366 | Main | MP 0 + 4,066 ft | 0.77 | east rail (L) | Rail head | 2024-11-25 | SPERRY | No change |   |
| D-0379 | Main | MP 1 + 2,169 ft | 1.41 | west rail (R) | Rail head | 2025-04-04 | BS | No change |   |
| D-0434 | Main | MP 1 + 2,275 ft | 1.43 | west rail (R) | Rail head | 2026-06-24 | BS | New this summer | shell, 2 spots 1 ft apart |
| D-0358 | Main | MP 1 + 4,683 ft | 1.885 | east rail (L) | Rail head | 2024-08-24 | SPERRY | Changed rails at C2 | Found on west rail; rail rolled to east side 2026-06-18 |
| D-0440 | Main | MP 1 + 4,762 ft | 1.9 | east rail (L) | Joint | 2026-07-20 | BS | New this summer | loose, 1 bolt |
| D-0378 | Main | MP 1 + 4,825 ft | 1.912 | west rail (R) | Joint | 2025-03-28 | KB | Changed rails at C2 | Found on east rail; rail rolled to west side 2026-06-18 |
| D-0429 | Main | MP 1 + 4,894 ft | 1.925 | east rail (L) | Joint | 2026-06-09 | BS | New this summer (changed rails at C2) | batter. Found on west rail; rail rolled to east side 2026-06-18 |
| D-0447 | Main | MP 2 + 948 ft | 2.18 | east rail (L) | Rail head | 2026-09-02 | BS | New this summer | engine burn |
| D-0375 | Main | MP 2 + 1,896 ft | 2.36 | - | Ties | 2025-03-04 | SPERRY | No change |   |
| D-0364 | Main | MP 2 + 4,583 ft | 2.87 | east rail (L) | Joint | 2024-11-14 | BS | No change |   |
| D-0441 | Main | MP 3 + 2,284 ft | 3.4155 | - | Crosslevel | 2026-08-06 | BS | New this summer | low spot N of siding switch, 7/8 |
| D-0443 | Main | MP 3 + 3,455 ft | 3.6247 | west rail (R) | Joint | 2026-08-12 | BS | New this summer | bolts |
| D-0449 | Main | MP 3 + 4,405 ft | 3.7945 | east rail (L) | Joint | 2026-09-09 | BS | New this summer | comp bar, 1 bolt loose |
| D-0444 | Main | MP 3 + 4,880 ft | 3.88 | west rail (R) | Rail head | 2026-08-19 | BS | New this summer | shell, 4 in |
| D-0398 | Main | MP 3 + 5,251 ft | 3.95 | east rail (L) | Rail head | 2025-09-07 | BS | No change |   |
| D-0408 | Main | MP 4 + 63 ft | 4.012 | west rail (R) | Rail head | 2025-12-04 | BS | No change |   |
| D-0402 | Main | MP 4 + 3,167 ft | 4.6 | - | Crosslevel | 2025-10-23 | SH | No change |   |
| D-0435 | Main | MP 5 + 520 ft | 5.1 | east rail (L) | Joint | 2026-06-24 | BS | New this summer | new rail, bolts need retorque |
| D-0425 | Main | MP 5 + 779 ft | 5.15 | west rail (R) | Rail head | 2026-06-03 | BS | New this summer | head flattened, 10 in |
| D-0403 | Main | MP 5 + 831 ft | 5.16 | - | Gage | 2025-11-07 | BS | No change |   |
| D-0421 | Main | MP 5 + 972 ft | 5.187 | west rail (R) | Rail head | 2026-03-19 | BS | No change |   |
| D-0439 | Main | MP 6 + 1,479 ft | 6.2799 | east rail (L) | Joint | 2026-07-15 | BS | New this summer | weld gap not ground |
| D-0360 | Main | MP 6 + 4,808 ft | 6.91 | west rail (R) | Joint | 2024-08-27 | BS | No change |   |
| D-0430 | L1 Stony Lead | 1,220 ft | 0.231 | right rail (R) | Joint | 2026-06-10 | KB | New this summer | 1 bolt missing |
| D-0438 | L2 Elevator Lead | 2,351 ft | 0.4452 | - | Ties | 2026-07-07 | BS | New this summer | cluster of 4 |
| D-0389 | L2 Elevator Lead | 2,746 ft | 0.52 | right rail (R) | Joint | 2025-06-08 | KB | No change |   |
| D-0388 | L4 Grain Lead | 308 ft | 0.0584 | - | Gage | 2025-06-06 | KB | Track renamed, not moved | Was M1 3.8100 B until 2026-07-26 |
| D-0423 | L4 Grain Lead | 653 ft | 0.1237 | - | Ties | 2026-05-11 | BS | Track renamed, not moved | Was M1 3.7450 B until 2026-07-26 |
| D-0442 | L4 Grain Lead | 900 ft | 0.1704 | east rail (R) | Joint | 2026-08-12 | BS | New this summer | cracked bar |
| D-0406 | L4 Grain Lead | 1,105 ft | 0.2093 | east rail (R) | Joint | 2025-11-29 | BS | Track renamed, not moved | Was M1 3.6600 L until 2026-07-26 |
| D-0427 | L4 Grain Lead | 1,423 ft | 0.2696 | east rail (R) | Joint | 2026-06-08 | BS | New this summer (moved to L4) | loose bolts 2 of 4. Was M1 3.6000 L until 2026-07-26 |
| D-0405 | L4 Grain Lead | 2,088 ft | 0.3954 | west rail (L) | Rail head | 2025-11-26 | BS | Track renamed, not moved | Was M1 3.4750 R until 2026-07-26 |
| D-0446 | S1 106th St Siding | 640 ft | 0.1212 | east rail (L) | Joint | 2026-08-26 | KB | New this summer | batter |
| D-0416 | S2 Republic Spur | 581 ft | 0.11 | right rail (R) | Joint | 2026-02-07 | SPERRY | No change |   |
| D-0448 | Y1 | 1,151 ft | 0.2179 | west rail (R) | Joint | 2026-09-09 | BS | New this summer | loose |
| D-0431 | Y2 | 420 ft | 0.0796 | east rail (L) | Rail head | 2026-06-16 | BS | New this summer | engine burn |
| D-0400 | Y3 | 792 ft | 0.15 | east rail (L) | Joint | 2025-10-15 | BS | No change |   |
| D-0433 | Y3 | 910 ft | 0.1724 | west rail (R) | Joint | 2026-06-16 | BS | New this summer | cracked bar |
| D-0422 | Y4 | 1,056 ft | 0.2 | - | Gage | 2026-03-23 | KB | No change |   |

**Sheet: MP 3 to MP 4**

| MP 3 to MP 4: counter feet to measure |   |   |   |
|---|---|---|---|
| Zero the counter at the MP 3 sign and run down the main. Call it as MP 3 plus feet; key the measure. Do not divide by 5,280. The signs are 5,517 ft apart now. |   |   |   |
| Feet past MP 3 sign | Measure to key | Landmark |   |
| 0 | 3 | MP 3 sign |   |
| 100 | 3.0188 |   |   |
| 200 | 3.0377 |   |   |
| 300 | 3.0565 |   |   |
| 400 | 3.0753 |   |   |
| 500 | 3.0941 |   |   |
| 600 | 3.113 |   |   |
| 700 | 3.1318 |   |   |
| 754 | 3.142 | N tie-in |   |
| 800 | 3.1502 |   |   |
| 900 | 3.168 |   |   |
| 1000 | 3.1859 |   |   |
| 1100 | 3.2038 |   |   |
| 1200 | 3.2217 |   |   |
| 1300 | 3.2395 |   |   |
| 1394 | 3.2564 | 36 in pipe (ST-019) | On the Grain Lead (L4), call feet from the lead switch going north: |
| 1400 | 3.2574 |   | 414 ft   30 in pipe (ST-008) |
| 1500 | 3.2753 |   | 882 ft   Grain switch (TO-008) |
| 1600 | 3.2932 |   | 1,514 ft   E 124th St, old crossing (XR-009) |
| 1700 | 3.311 |   | 2,327 ft   Bumper |
| 1800 | 3.3289 |   |   |
| 1851 | 3.3381 | E 122nd St | Rule between the tie-ins (754 to 4,816 ft): |
| 1900 | 3.3468 |   | measure = 3.1420 + (feet - 754.3) x 0.726 / 4,061.6      About 56 ft to each 0.01. |
| 2000 | 3.3647 |   | North of 754 ft: measure = 3 + feet / 5,312.      South of 4,816 ft: measure = 4 - (5,517 - feet) / 5,312. |
| 2100 | 3.3825 |   |   |
| 2200 | 3.4004 |   |   |
| 2300 | 3.4183 |   |   |
| 2314 | 3.4208 | Siding N switch |   |
| 2400 | 3.4362 |   |   |
| 2500 | 3.454 |   |   |
| 2600 | 3.4719 |   |   |
| 2700 | 3.4898 |   |   |
| 2800 | 3.5077 |   |   |
| 2900 | 3.5255 |   |   |
| 3000 | 3.5434 |   |   |
| 3063 | 3.5546 | Siding S switch |   |
| 3100 | 3.5613 |   |   |
| 3180 | 3.5756 | E 124th St |   |
| 3200 | 3.5792 |   |   |
| 3300 | 3.597 |   |   |
| 3400 | 3.6149 |   |   |
| 3500 | 3.6328 |   |   |
| 3600 | 3.6507 |   |   |
| 3700 | 3.6685 |   |   |
| 3800 | 3.6864 |   |   |
| 3900 | 3.7043 |   |   |
| 4000 | 3.7222 |   |   |
| 4065 | 3.7337 | 48 in pipe (ST-020) |   |
| 4100 | 3.74 |   |   |
| 4200 | 3.7579 |   |   |
| 4300 | 3.7758 |   |   |
| 4400 | 3.7937 |   |   |
| 4500 | 3.8115 |   |   |
| 4600 | 3.8294 |   |   |
| 4700 | 3.8473 |   |   |
| 4800 | 3.8652 |   |   |
| 4816 | 3.868 | Lead switch (S tie-in) |   |

… (8 more rows in the original file)

## WO\_26-067\_note.docx

[Open the file](output/WO_26-067_note.docx) · Word document, 148 KB

**To:** Sandra Allen, Roadmaster **Date:** September 18, 2026 **Current through:** September 11, 2026

The database is current and passes the checks in Noah's standard, with two things left: I don't have QGIS here, so **Lori needs to open it in QGIS before she swaps it in Monday,** and the editor initials in the edit log are blank for whoever signs for this. 39 defects are open, down from 42: I closed 22 of those, and opened 25 from the tablets, 6 of which the work had already fixed. Bradley's list has 185 lines; 118 are marked Work, and those are the ones worth his time.

#### Track miles for Betty

| **In service** | **Last year** | **Now**   | **Why**                                                                            |
|----------------|---------------|-----------|------------------------------------------------------------------------------------|
| Class 1        | 7.88          | 7.81      | Added Grain Lead 0.44 and new siding 0.14. Took off S2 0.35, S2A 0.17 and S4 0.14. |
| Class 2        | 5.74          | 5.78      | New main is 205 ft longer than the old.                                            |
| **Total**      | **13.62**     | **13.59** |                                                                                    |

Measured along the track, not milepost math. The same method on the May file gives last year's numbers exactly. S6 is counted because you can still get in from the south end.

#### Calling out a location between MP 3 and MP 4

**Call it as MP 3 plus feet:** zero the counter at the MP 3 sign and run down the main. The signs did not move, but they are 5,517 ft apart now instead of 5,312. **On the tablet, key the measure, not feet divided by 5,280.** At the lead switch that would be off by about 230 ft. Landmarks are on the sketch, and the change list has a table every 100 ft.

(picture)

Black: feet past the MP 3 sign and the measure to key. Green: feet from the lead switch.

Between the tie-ins, 0.01 is about 56 ft. Everything north of the N tie-in and south of the lead switch keeps the measure it always had. The old main still in use is **Grain Lead (L4). Call it in feet from the lead switch, going north.** Left and right are swapped on it, so have them say east rail or west rail. Any paper from before July 26 with a measure between 3.142 and 3.868 means the old main, not the new one. The 10 mph order at MP 3.95 to 4.05 is south of all this and has not shifted: MP 3 + 5,251 ft to MP 4 + 264 ft.

#### Calls I made

- **Surveyor's file is in a different foot.** It is in international feet and ours is US survey feet, which puts it 4.4 ft off. I converted it; it hits our monuments within 0.03 ft.

- **Tablets read 4.3 ft off our map** (about 3 ft west, 3 ft north) because the receivers are on the satellite datum. I corrected every shot against the check shots. They will keep doing it until Kathleen sets the output to NAD 83 (2011).

- **South siding switch** is where Bradley put it, 62 ft north of the drawing. The surveyor's own shot agrees. Their drawing needs a revision.

- **MP 1 west rail:** only 870 ft is in, from + 2,430 to + 3,300. D-0379 and D-0434 are north of that and stay open.

- **C6 is not all clear.** The new rail is the east (high) side. D-0425 and D-0421 on the low rail and gage defect D-0403 are still open. D-0365 closed: it was 12 ft inside the south end of the new rail.

- **C2 transposed:** the defects went across with the rail. D-0358 and D-0429 are now on the east rail, D-0378 on the west.

- **S2 and S2A are out of service,** and so is the switch between them. S6 north switch is out of service, S6 is not.

- **ST-007** (grouted 24 in pipe) is closed as abandoned in place. The record and position are kept, but the tablets only show live records, so it won't be on their map. Check the database before anyone digs there.

- **D-0420** was in the rail that went to Y3. I closed it because the log says that rail was cropped and tested.

- **The new siding needed a name.** I put 124th St Siding (S8). Change it if you like.

#### Needs somebody to go look

- **Loose joints on the new main:** D-0443 (MP 3 + 3,455 ft, west) and D-0449 (MP 3 + 4,405 ft, east). Low spot D-0441 at the siding N switch, 7/8 in.

- **Shelly rail past MP 4, both ways** (Bradley, 8/27). No footage given, so only D-0408 is on file there. Needs tablet shots.

- **Bridge at MP 4.93:** Bradley's 6/3 photo says the approach is low, "watch." I did not open a defect. Your call.

- **The terminal's storm drain** is in as ST-021 at MP 4 + 2,725 ft: 18 in corrugated, dry. Steve's brick arch, ST-010, is a different pipe about 22 ft away. We need the drain's drawings, and whether it is metal or plastic. I put metal and 2019.

- **Culverts still placed off the old maps, good to 50 ft:** ST-003, ST-010 and ST-014. Kathleen could not find ST-014 in the brush on 9/9.

- **Crossing signs:** crossbuck hit at 100th St, sign missing at Frontage Rd, stop sign faded at Muskegon Ave.

#### Open defects (39)

| **Defect** | **Where**       | **Measure** | **Rail** | **Type**   | **Defect** | **Where**       | **Measure** | **Rail** | **Type**  |
|------------|-----------------|-------------|----------|------------|------------|-----------------|-------------|----------|-----------|
| D-0366     | MP 0 + 4,066 ft | 0.7700      | East     | Rail head  | D-0421     | MP 5 + 972 ft   | 5.1870      | West     | Rail head |
| D-0379     | MP 1 + 2,169 ft | 1.4100      | West     | Rail head  | D-0439\*   | MP 6 + 1,479 ft | 6.2799      | East     | Joint     |
| D-0434\*   | MP 1 + 2,275 ft | 1.4300      | West     | Rail head  | D-0360     | MP 6 + 4,808 ft | 6.9100      | West     | Joint     |
| D-0358†    | MP 1 + 4,683 ft | 1.8850      | East     | Rail head  | D-0430\*   | L1, 1,220 ft    | 0.2310      | Right    | Joint     |
| D-0440\*   | MP 1 + 4,762 ft | 1.9000      | East     | Joint      | D-0438\*   | L2, 2,351 ft    | 0.4452      | \-       | Ties      |
| D-0378†    | MP 1 + 4,825 ft | 1.9120      | West     | Joint      | D-0389     | L2, 2,746 ft    | 0.5200      | Right    | Joint     |
| D-0429\*   | MP 1 + 4,894 ft | 1.9250      | East     | Joint      | D-0388†    | L4, 308 ft      | 0.0584      | \-       | Gage      |
| D-0447\*   | MP 2 + 948 ft   | 2.1800      | East     | Rail head  | D-0423†    | L4, 653 ft      | 0.1237      | \-       | Ties      |
| D-0375     | MP 2 + 1,896 ft | 2.3600      | \-       | Ties       | D-0442\*   | L4, 900 ft      | 0.1704      | East     | Joint     |
| D-0364     | MP 2 + 4,583 ft | 2.8700      | East     | Joint      | D-0406†    | L4, 1,105 ft    | 0.2093      | East     | Joint     |
| D-0441\*   | MP 3 + 2,284 ft | 3.4155      | \-       | Crosslevel | D-0427\*   | L4, 1,423 ft    | 0.2696      | East     | Joint     |
| D-0443\*   | MP 3 + 3,455 ft | 3.6247      | West     | Joint      | D-0405†    | L4, 2,088 ft    | 0.3954      | West     | Rail head |
| D-0449\*   | MP 3 + 4,405 ft | 3.7945      | East     | Joint      | D-0446\*   | S1, 640 ft      | 0.1212      | East     | Joint     |
| D-0444\*   | MP 3 + 4,880 ft | 3.8800      | West     | Rail head  | D-0416     | S2, 581 ft      | 0.1100      | Right    | Joint     |
| D-0398     | MP 3 + 5,251 ft | 3.9500      | East     | Rail head  | D-0448\*   | Y1, 1,151 ft    | 0.2179      | West     | Joint     |
| D-0408     | MP 4 + 63 ft    | 4.0120      | West     | Rail head  | D-0431\*   | Y2, 420 ft      | 0.0796      | East     | Rail head |
| D-0402     | MP 4 + 3,167 ft | 4.6000      | \-       | Crosslevel | D-0400     | Y3, 792 ft      | 0.1500      | East     | Joint     |
| D-0435\*   | MP 5 + 520 ft   | 5.1000      | East     | Joint      | D-0433\*   | Y3, 910 ft      | 0.1724      | West     | Joint     |
| D-0425\*   | MP 5 + 779 ft   | 5.1500      | West     | Rail head  | D-0422     | Y4, 1,056 ft    | 0.2000      | \-       | Gage      |
| D-0403     | MP 5 + 831 ft   | 5.1600      | \-       | Gage       |            |                 |             |          |           |

\* New this summer. † Already on file, changed rails at C2 or now on the Grain Lead. No letter in front: main track, feet past the MP sign. L1, L2, L4, S1, S2, Y: feet from the switch points. L4 runs north from the lead switch.
