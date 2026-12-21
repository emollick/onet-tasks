# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LPA\_Holdings\_2026-05-31.gpkg

[Open the file](output/LPA_Holdings_2026-05-31.gpkg) · map data, 548 KB

**Table: mission** (19 rows)

| fid | mission\_id | project\_no | client | mission\_name | acq\_type | sensor\_id | date\_start | date\_end | lines\_accepted | agl\_ft | ground\_elev\_ft | resolution\_val | resolution\_unit | native\_crs | frames\_total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | LPA-24-041 | 24-0962 | Central Plains Seed Growers | Phillips area field imagery | FRAME | UCE3-202402 | 2024-06-18 | 2024-06-18 | 4 | 12560 | 1830 | 6.01 | IN | EPSG:6343 | 64 |
| 2 | LPA-25-018 | 25-0207 | Merrick Valley Drainage District | Central City spring base imagery | FRAME | UCE3-202402 | 2025-04-09 | 2025-04-09 | 5 | 6280 | 1695 | 3 | IN | EPSG:6343 | 100 |
| 3 | LPA-25-022 | 25-0231 | Burr Oak Highway Engineers | US-30 Shelton to Wood River | FRAME | IXM1-202503 | 2025-04-24 | 2025-04-24 | 2 | 3990 | 1980 | 2 | IN | EPSG:6880 | 88 |
| 4 | LPA-25-027 | 25-0298 | Platte Forks Natural Resources Partnership | Platte channel survey, Doniphan reach | LIDAR | VQ15-202501 | 2025-03-27 | 2025-03-28 | 9 | 4100 | 1850 | 11.8 | PPSM | EPSG:6343 |   |
| 5 | LPA-25-029 | 25-0333 | Alda Sand &amp; Gravel Co. | Alda pit stockpiles, May 2025 | UAS | P1A-202502 | 2025-05-21 | 2025-05-21 |   | 400 | 1905 | 0.55 | IN | EPSG:6880 | 412 |
| 6 | LPA-25-031 | 25-0410 | Loup Basin Reservoir Association | North Loup valley, St. Paul | LIDAR | VQ15-202501 | 2025-11-12 | 2025-11-13 | 8 | 4300 | 1790 | 10 | PPSM | EPSG:6343 |   |
| 7 | LPA-25-036 | 25-0455 | Hamilton Flats Groundwater District | Hampton fall base imagery | FRAME | UCE3-202402 | 2025-11-05 | 2025-11-05 | 4 | 12560 | 1770 | 6 | IN | EPSG:6343 | 56 |
| 8 | LPA-26-001 | 25-0502 | Cairo Creek Watershed Board | Dry Creek and Cairo floodplain | LIDAR | VQ15-202601 | 2026-02-11 | 2026-02-11 | 8 | 3800 | 1925 | 14.2 | PPSM | EPSG:6343 |   |
| 9 | LPA-26-002 | 26-0018 | Alda Sand &amp; Gravel Co. | Alda pit stockpiles, year-end 2025 | UAS | P1A-202502 | 2026-01-14 | 2026-01-14 |   | 400 | 1905 | 0.55 | IN | EPSG:6880 | 418 |
| 10 | LPA-26-003 | 26-0044 | Burr Oak Highway Engineers | N-2 Cairo to Ravenna, east segment | FRAME | IXM1-202503 | 2026-03-18 | 2026-03-18 | 2 | 3990 | 1935 | 2 | IN | EPSG:6880 | 80 |
| 11 | LPA-26-004 | 26-0116 | Merrick Valley Drainage District | Silver Creek ditch corridor | LIDAR | VQ15-202601 | 2026-03-24 | 2026-03-24 | 7 | 3600 | 1715 | 16 | PPSM | EPSG:6343 |   |
| 12 | LPA-26-005 | 26-0071 | Doniphan Builders Supply | Doniphan borrow site pre-grade | UAS | P1A-202502 | 2026-03-30 | 2026-03-30 |   | 350 | 1935 | 0.48 | IN | EPSG:6880 | 233 |
| 13 | LPA-26-006 | 26-0083 | Loup Basin Reservoir Association | Sherman Reservoir shoreline | FRAME | UCE3-202402 | 2026-04-08 | 2026-04-08 | 4 | 6280 | 2170 | 3 | IN | EPSG:6343 | 84 |
| 14 | LPA-26-007 | 26-0090 | Hall Crossing Development Partners | Northwest subdivision grading, month 1 | UAS | P1A-202502 | 2026-04-15 | 2026-04-15 |   | 350 | 1880 | 0.48 | IN | EPSG:6880 | 301 |
| 15 | LPA-26-008 | 26-0102 | Hall Crossing Development Partners | Northwest Grand Island growth area | FRAME | IXM1-202503 | 2026-04-14 | 2026-04-14 | 6 | 5990 | 1875 | 3.01 | IN | EPSG:6880 | 90 |

… (4 more rows and more columns in the original file)

**Table: sensor** (6 rows)

| fid | sensor\_id | sensor\_type | make\_model | serial\_no | focal\_mm | pix\_across | pix\_along | pixel\_um | cal\_date | cal\_report | status | remarks | posted\_date | edited\_date |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | UCE3-202402 | FRAME | Vexcel UltraCam Eagle Mark 3 | 431S91027X | 100.5 | 26460 | 17004 | 4 | 2024-02-14 | CAL-UCE3-2402 | CURRENT |   | 2024-03-05 |   |
| 2 | IXM1-202503 | FRAME | Phase One iXM-RS150F / RS 90 mm | MN011846 | 90.0482 | 14204 | 10652 | 3.76 | 2025-03-11 | CAL-IXM1-2503 | RETIRED |   | 2025-03-31 | 2026-06-05 |
| 3 | VQ15-202501 | LIDAR | RIEGL VQ-1560 II | S2224617 |   |   |   |   | 2025-01-22 | CAL-VQ15-2501 | RETIRED | Boresight redone after IMU swap | 2025-02-28 | 2026-01-30 |
| 4 | VQ15-202601 | LIDAR | RIEGL VQ-1560 II | S2224617 |   |   |   |   | 2026-01-19 | CAL-VQ15-2601 | CURRENT |   | 2026-01-30 |   |
| 5 | P1A-202502 | UAS | DJI Zenmuse P1 35 mm on M350 RTK | 5ELX0248A | 35 | 8192 | 5460 | 4.4 | 2025-02-10 | CAL-P1A-2502 | CURRENT | Self-calibrated per project | 2025-02-28 |   |
| 6 | IXM1-202604 | FRAME | Phase One iXM-RS150F / RS 90 mm | MN011846 | 90.3514 | 14204 | 10652 | 3.76 | 2026-04-21 | CAL-IXM1-2604 | CURRENT | Lens unit replaced and recalibrated. In service from 1 May 2026. Replaces CAL-IXM1-2503. | 2026-06-05 |   |

**Table: frame\_footprint** (880 rows)

| fid | geom | frame\_id | mission\_id | line\_no | frame\_no | exposure\_utc | pc\_e\_ft | pc\_n\_ft | pc\_h\_ft | omega\_deg | phi\_deg | kappa\_deg | gsd\_in | file\_name | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | LPA-24-041\_L001\_0001 | LPA-24-041 | L001 | 1 | 2024-06-18T16:52:10.000Z | 2,108,001.16 | 409029 | 14390.5 |   |   |   | 6 | LPA-24-041\_L001\_0001.tif | ACCEPTED |
| 2 | (binary) | LPA-24-041\_L001\_0002 | LPA-24-041 | L001 | 2 | 2024-06-18T16:52:25.540Z | 2,111,371.97 | 409073 | 14384.4 |   |   |   | 6 | LPA-24-041\_L001\_0002.tif | ACCEPTED |
| 3 | (binary) | LPA-24-041\_L001\_0003 | LPA-24-041 | L001 | 3 | 2024-06-18T16:52:41.158Z | 2,114,786.56 | 409108 | 14401.1 |   |   |   | 6 | LPA-24-041\_L001\_0003.tif | ACCEPTED |
| 4 | (binary) | LPA-24-041\_L001\_0004 | LPA-24-041 | L001 | 4 | 2024-06-18T16:52:56.772Z | 2,118,194.91 | 409174 | 14382 |   |   |   | 5.99 | LPA-24-041\_L001\_0004.tif | ACCEPTED |
| 5 | (binary) | LPA-24-041\_L001\_0005 | LPA-24-041 | L001 | 5 | 2024-06-18T16:53:12.384Z | 2,121,577.22 | 409229 | 14396.2 |   |   |   | 6 | LPA-24-041\_L001\_0005.tif | ACCEPTED |
| 6 | (binary) | LPA-24-041\_L001\_0006 | LPA-24-041 | L001 | 6 | 2024-06-18T16:53:27.926Z | 2,124,994.39 | 409260 | 14392.9 |   |   |   | 6 | LPA-24-041\_L001\_0006.tif | ACCEPTED |
| 7 | (binary) | LPA-24-041\_L001\_0007 | LPA-24-041 | L001 | 7 | 2024-06-18T16:53:43.494Z | 2,128,418.96 | 409278 | 14382.6 |   |   |   | 6 | LPA-24-041\_L001\_0007.tif | ACCEPTED |
| 8 | (binary) | LPA-24-041\_L001\_0008 | LPA-24-041 | L001 | 8 | 2024-06-18T16:53:59.114Z | 2,131,816.76 | 409318 | 14388.5 |   |   |   | 6 | LPA-24-041\_L001\_0008.tif | ACCEPTED |
| 9 | (binary) | LPA-24-041\_L001\_0009 | LPA-24-041 | L001 | 9 | 2024-06-18T16:54:14.696Z | 2,135,206.20 | 409378 | 14398.9 |   |   |   | 6 | LPA-24-041\_L001\_0009.tif | ACCEPTED |
| 10 | (binary) | LPA-24-041\_L001\_0010 | LPA-24-041 | L001 | 10 | 2024-06-18T16:54:30.235Z | 2,138,600.42 | 409428 | 14387.8 |   |   |   | 6 | LPA-24-041\_L001\_0010.tif | ACCEPTED |
| 11 | (binary) | LPA-24-041\_L001\_0011 | LPA-24-041 | L001 | 11 | 2024-06-18T16:54:45.864Z | 2,142,025.65 | 409440 | 14384 |   |   |   | 6 | LPA-24-041\_L001\_0011.tif | ACCEPTED |
| 12 | (binary) | LPA-24-041\_L001\_0012 | LPA-24-041 | L001 | 12 | 2024-06-18T16:55:01.398Z | 2,145,422.26 | 409492 | 14385.3 |   |   |   | 6 | LPA-24-041\_L001\_0012.tif | ACCEPTED |
| 13 | (binary) | LPA-24-041\_L001\_0013 | LPA-24-041 | L001 | 13 | 2024-06-18T16:55:17.004Z | 2,148,818.72 | 409518 | 14392.7 |   |   |   | 6 | LPA-24-041\_L001\_0013.tif | ACCEPTED |
| 14 | (binary) | LPA-24-041\_L001\_0014 | LPA-24-041 | L001 | 14 | 2024-06-18T16:55:32.581Z | 2,152,227.91 | 409568 | 14383.7 |   |   |   | 6 | LPA-24-041\_L001\_0014.tif | ACCEPTED |
| 15 | (binary) | LPA-24-041\_L001\_0015 | LPA-24-041 | L001 | 15 | 2024-06-18T16:55:48.098Z | 2,155,639.01 | 409592 | 14383.7 |   |   |   | 6 | LPA-24-041\_L001\_0015.tif | ACCEPTED |

… (865 more rows and more columns in the original file)

**Table: lidar\_tile** (286 rows)

| fid | geom | tile\_key | mission\_id | tile\_name | version | pts\_total | pts\_ground | last\_dens\_ppsm | las\_version | vert\_datum | file\_name | file\_mb | status | supersedes | posted\_date |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | LPA-25-027\_541\_4510\_v1 | LPA-25-027 | 541\_4510 | 1 | 357549 | 154582 | 10.7 | LAS 1.4 | NAVD88 (GEOID18) | LPA-25-027\_541\_4510.laz | 2.5 | CURRENT |   | 2025-04-30 |
| 2 | (binary) | LPA-25-027\_542\_4508\_v1 | LPA-25-027 | 542\_4508 | 1 | 665420 | 386270 | 12 | LAS 1.4 | NAVD88 (GEOID18) | LPA-25-027\_542\_4508.laz | 4.7 | CURRENT |   | 2025-04-30 |
| 3 | (binary) | LPA-25-027\_542\_4509\_v1 | LPA-25-027 | 542\_4509 | 1 | 7836615 | 4231818 | 12.2 | LAS 1.4 | NAVD88 (GEOID18) | LPA-25-027\_542\_4509.laz | 55.6 | CURRENT |   | 2025-04-30 |
| 4 | (binary) | LPA-25-027\_542\_4510\_v1 | LPA-25-027 | 542\_4510 | 1 | 12208821 | 6111091 | 11.6 | LAS 1.4 | NAVD88 (GEOID18) | LPA-25-027\_542\_4510.laz | 86.7 | CURRENT |   | 2025-04-30 |
| 5 | (binary) | LPA-25-027\_542\_4511\_v1 | LPA-25-027 | 542\_4511 | 1 | 658733 | 343858 | 11.7 | LAS 1.4 | NAVD88 (GEOID18) | LPA-25-027\_542\_4511.laz | 4.7 | CURRENT |   | 2025-04-30 |
| 6 | (binary) | LPA-25-027\_543\_4508\_v1 | LPA-25-027 | 543\_4508 | 1 | 12182293 | 5680894 | 12.1 | LAS 1.4 | NAVD88 (GEOID18) | LPA-25-027\_543\_4508.laz | 86.5 | CURRENT |   | 2025-04-30 |
| 7 | (binary) | LPA-25-027\_543\_4509\_v1 | LPA-25-027 | 543\_4509 | 1 | 15676871 | 7517829 | 12.1 | LAS 1.4 | NAVD88 (GEOID18) | LPA-25-027\_543\_4509.laz | 111.3 | CURRENT |   | 2025-04-30 |
| 8 | (binary) | LPA-25-027\_543\_4510\_v1 | LPA-25-027 | 543\_4510 | 1 | 13218838 | 6210500 | 10.9 | LAS 1.4 | NAVD88 (GEOID18) | LPA-25-027\_543\_4510.laz | 93.9 | CURRENT |   | 2025-04-30 |
| 9 | (binary) | LPA-25-027\_543\_4511\_v1 | LPA-25-027 | 543\_4511 | 1 | 9101446 | 4794204 | 13.8 | LAS 1.4 | NAVD88 (GEOID18) | LPA-25-027\_543\_4511.laz | 64.6 | CURRENT |   | 2025-04-30 |
| 10 | (binary) | LPA-25-027\_544\_4508\_v1 | LPA-25-027 | 544\_4508 | 1 | 5469738 | 2317395 | 11.3 | LAS 1.4 | NAVD88 (GEOID18) | LPA-25-027\_544\_4508.laz | 38.8 | CURRENT |   | 2025-04-30 |
| 11 | (binary) | LPA-25-027\_544\_4509\_v1 | LPA-25-027 | 544\_4509 | 1 | 14605893 | 6850058 | 11.6 | LAS 1.4 | NAVD88 (GEOID18) | LPA-25-027\_544\_4509.laz | 103.7 | CURRENT |   | 2025-04-30 |
| 12 | (binary) | LPA-25-027\_544\_4510\_v1 | LPA-25-027 | 544\_4510 | 1 | 14323887 | 7227502 | 12 | LAS 1.4 | NAVD88 (GEOID18) | LPA-25-027\_544\_4510.laz | 101.7 | CURRENT |   | 2025-04-30 |
| 13 | (binary) | LPA-25-027\_544\_4511\_v1 | LPA-25-027 | 544\_4511 | 1 | 14829687 | 8254860 | 11.6 | LAS 1.4 | NAVD88 (GEOID18) | LPA-25-027\_544\_4511.laz | 105.3 | CURRENT |   | 2025-04-30 |
| 14 | (binary) | LPA-25-027\_544\_4512\_v1 | LPA-25-027 | 544\_4512 | 1 | 2154814 | 1194813 | 11.7 | LAS 1.4 | NAVD88 (GEOID18) | LPA-25-027\_544\_4512.laz | 15.3 | CURRENT |   | 2025-04-30 |
| 15 | (binary) | LPA-25-027\_545\_4509\_v1 | LPA-25-027 | 545\_4509 | 1 | 11892972 | 7251216 | 12.8 | LAS 1.4 | NAVD88 (GEOID18) | LPA-25-027\_545\_4509.laz | 84.4 | CURRENT |   | 2025-04-30 |

… (271 more rows and more columns in the original file)

**Table: mission\_coverage** (19 rows)

| fid | geom | mission\_id | acq\_type | area\_sqmi | source | posted\_date | edited\_date |
|---|---|---|---|---|---|---|---|
| 1 | (binary) | LPA-24-041 | FRAME | 88.091 | frames | 2024-07-31 |   |
| 2 | (binary) | LPA-25-018 | FRAME | 33.052 | frames | 2025-04-30 |   |
| 3 | (binary) | LPA-25-022 | FRAME | 4.714 | frames | 2025-04-30 |   |
| 4 | (binary) | LPA-25-027 | LIDAR | 20.057 | tiles | 2025-04-30 |   |
| 5 | (binary) | LPA-25-029 | UAS | 0.113 | boundary | 2025-05-30 |   |
| 6 | (binary) | LPA-25-031 | LIDAR | 16.955 | tiles | 2025-11-26 |   |
| 7 | (binary) | LPA-25-036 | FRAME | 77.896 | frames | 2025-11-26 |   |
| 8 | (binary) | LPA-26-001 | LIDAR | 13.637 | tiles | 2026-02-27 |   |
| 9 | (binary) | LPA-26-002 | UAS | 0.113 | boundary | 2026-01-30 |   |
| 10 | (binary) | LPA-26-003 | FRAME | 4.297 | frames | 2026-03-31 |   |
| 11 | (binary) | LPA-26-004 | LIDAR | 8.095 | tiles | 2026-03-31 |   |
| 12 | (binary) | LPA-26-005 | UAS | 0.048 | boundary | 2026-03-31 |   |
| 13 | (binary) | LPA-26-006 | FRAME | 27.421 | frames | 2026-04-30 | 2026-06-05 |
| 14 | (binary) | LPA-26-007 | UAS | 0.08 | boundary | 2026-04-30 |   |
| 15 | (binary) | LPA-26-008 | FRAME | 10.132 | frames | 2026-04-30 |   |

… (4 more rows in the original file)

**Table: posting\_log** (68 rows)

| fid | log\_id | post\_date | mission\_id | table\_name | action | n\_rows | source\_ref | posted\_by | remarks |
|---|---|---|---|---|---|---|---|---|---|
| 1 | PL-24-001 | 2024-03-05 |   | sensor | ADD | 1 | CAL-UCE3-2402 | AL |   |
| 2 | PL-24-002 | 2024-07-31 | LPA-24-041 | mission | ADD | 1 | LPA-24-041\_EO | AL |   |
| 3 | PL-24-003 | 2024-07-31 | LPA-24-041 | frame\_footprint | ADD | 64 | LPA-24-041\_EO | AL |   |
| 4 | PL-24-004 | 2024-07-31 | LPA-24-041 | mission\_coverage | ADD | 1 | LPA-24-041\_EO | AL |   |
| 5 | PL-25-001 | 2025-02-28 |   | sensor | ADD | 1 | CAL-VQ15-2501 | AL |   |
| 6 | PL-25-002 | 2025-02-28 |   | sensor | ADD | 1 | CAL-P1A-2502 | AL |   |
| 7 | PL-25-003 | 2025-03-31 |   | sensor | ADD | 1 | CAL-IXM1-2503 | AL |   |
| 8 | PL-25-004 | 2025-04-30 | LPA-25-018 | mission | ADD | 1 | LPA-25-018\_EO | AL |   |
| 9 | PL-25-005 | 2025-04-30 | LPA-25-018 | frame\_footprint | ADD | 100 | LPA-25-018\_EO | AL |   |
| 10 | PL-25-006 | 2025-04-30 | LPA-25-018 | mission\_coverage | ADD | 1 | LPA-25-018\_EO | AL |   |
| 11 | PL-25-007 | 2025-04-30 | LPA-25-022 | mission | ADD | 1 | LPA-25-022\_EO | AL |   |
| 12 | PL-25-008 | 2025-04-30 | LPA-25-022 | frame\_footprint | ADD | 88 | LPA-25-022\_EO | AL |   |
| 13 | PL-25-009 | 2025-04-30 | LPA-25-022 | mission\_coverage | ADD | 1 | LPA-25-022\_EO | AL |   |
| 14 | PL-25-010 | 2025-04-30 | LPA-25-027 | mission | ADD | 1 | LPA-25-027\_TileIndex | AL |   |
| 15 | PL-25-011 | 2025-04-30 | LPA-25-027 | lidar\_tile | ADD | 78 | LPA-25-027\_TileIndex | AL |   |

… (53 more rows in the original file)

**Table: code\_domain** (22 rows)

| fid | domain | code | description |
|---|---|---|---|
| 1 | acq\_type | FRAME | Nadir frame camera, crewed aircraft |
| 2 | acq\_type | LIDAR | Airborne LiDAR |
| 3 | acq\_type | UAS | Small UAS photogrammetry |
| 4 | mission\_status | ACTIVE | Data on primary storage |
| 5 | mission\_status | ARCHIVED | Data on archive storage |
| 6 | frame\_status | ACCEPTED | Passed image QC |
| 7 | frame\_status | REJECTED | Not for use; reject\_code required |
| 8 | tile\_status | CURRENT | Latest delivered version |
| 9 | tile\_status | SUPERSEDED | Replaced by a later version |
| 10 | sensor\_status | CURRENT | In service under this calibration |
| 11 | sensor\_status | RETIRED | Calibration replaced or sensor disposed of |
| 12 | reject\_code | CLD | Cloud |
| 13 | reject\_code | SHD | Cloud shadow |
| 14 | reject\_code | SMK | Smoke or haze |
| 15 | reject\_code | BLR | Image motion or blur |

… (7 more rows in the original file)
