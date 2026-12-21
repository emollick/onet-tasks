# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HPWUA\_well\_register.xlsx

[Open the file](output/HPWUA_well_register.xlsx) · Excel workbook, 81 KB

**Sheet: Read me**

- Harbor Plain wells: register, source match and decisions
- Do not send this workbook outside the Association. It holds the positions of active public supply wells. Filter POSITION RELEASE on the Register sheet before giving out any position.
- If someone questions a well
- 1. Find it on the Register sheet by State number, or by any other name in ALT\_IDS. NOTES says what is unusual about it and gives decision numbers (D-01, D-02 and so on).
- 2. Look the decision up on the Decisions sheet. It gives what each source said, what was decided, why, and what would change it.
- 3. The Source match sheet shows every card, visit, survey point, list entry and permit, and the well each one belongs to.
- What is on each sheet
- Register: 115 wells, one row each, same fields as the wells layer, plus latitude, longitude and who may have the position.
- Source match: 85 cards, 36 visits, 52 survey points (44 wells and 8 check shots), 70 list entries and 28 permits.
- Decisions: 34 decisions.
- Fall 2025 levels: water level elevation for each measured well, with its accuracy, against sea level.
- DLSA sites: every well within 1,000 ft of a drywell site.
- Cerritos half mile: every well within half a mile of the terminal, with or without a level.
- Rover stops: the six stops for February 3.
- Adjustments: the corrections applied to coordinates and heights, with the checks on them.
- Count
- Status: ACTIVE 28, MONITORING 27, IDLE 10, ABANDONED 28, DESTROYED 22.
- Position class: 1 (3 ft) 47, 2 (25 ft) 47, 3 (100 ft) 8, 4 (worse) 13.
- Units
- E\_FT, N\_FT: NAD83 California Zone 5, US survey feet (EPSG:2229). Latitude and longitude: NAD83. Elevations: feet NAVD88. Depths: feet below ground. Casing: inches. Blank means no source supports a value.
- Where neither survey nor GPS exists, the position is only as good as the card. POS\_CLASS says how good.

**Sheet: Register**

| Well register |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per well ever drilled. Do not release outside the Association as it stands. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| WELL\_ID | ALT\_IDS | OWNER | OWNER\_WELL | STATUS | YEAR | DEPTH | CASING\_IN | PERF\_TOP | PERF\_BOT | AQUIFER | E\_FT | N\_FT | LAT | LON | POS\_SRC |
| 04S13W01H001S |   | Sepulveda Growers Cooperative | Block 9 (old) | ABANDONED | 1931 | 204 | 10 | 120 | 190 | Gage | 6505115 | 1768922 | 33.853 | -118.186 | Card 112, scaled from parcel map, NAD27 Zone 7 converted on the CB-1 marks |
| 04S13W01H002S |   | Sepulveda Growers Cooperative | Block 9 | ACTIVE | 2002 | 234 | 16 |   |   |   | 6,505,082.46 | 1,768,942.92 | 33.853 | -118.186 | 2019 survey point 205, RTK GNSS |
| 04S13W02F001S |   | Watson Land &amp; Cattle Co. | House well | DESTROYED | 1958 | 206 | 12 | 95 | 190 | Gage | 6497986 | 1768644 | 33.8522 | -118.21 | Card 157, scaled from USGS quad, NAD27 Zone 7 converted on the CB-1 marks |
| 04S13W02H001S |   | Bixby Slough Mutual Water Co. | Well 5 | ACTIVE | 1952 | 340 | 12 | 258 | 328 | Lynwood | 6,499,762.60 | 1,769,009.52 | 33.8532 | -118.204 | 2019 survey point 204, RTK GNSS |
| 04S13W03G001S |   | HPWUA | MW-5A | MONITORING | 1999 | 122 |   | 84 | 104 | Gaspur | 6,493,929.32 | 1,769,548.68 | 33.8546 | -118.223 | 2019 survey point 201, RTK GNSS |
| 04S13W03G002S |   | HPWUA | MW-5B | MONITORING | 1999 | 200 |   | 166 | 186 | Gage | 6,493,929.33 | 1,769,548.69 | 33.8546 | -118.223 | 2019 survey point 202, RTK GNSS |
| 04S13W03G003S |   | HPWUA | MW-5C | MONITORING | 1999 | 352 |   | 320 | 340 | Lynwood | 6,493,929.37 | 1,769,548.69 | 33.8546 | -118.223 | 2019 survey point 203, RTK GNSS |
| 04S13W03M001S |   | Union Packing Co. | Yard well | ABANDONED | 1944 | 234 | 10 | 140 | 222 | Gage | 6491681 | 1767338 | 33.8485 | -118.231 | Card 170, scaled from USGS quad, NAD27 Zone 7 converted on the CB-1 marks |
| 04S13W03Q001S |   | Dominguez Hills Golf | No. 2 | ACTIVE | 1981 | 402 | 12 | 290 | 390 | Lynwood | 6493079 | 1767043 | 33.8477 | -118.226 | Visit V002, 2023-05-16, GPS unit A |
| 04S13W04C001S |   | Sunny Acres Dairy | No. 1 | ABANDONED | 1937 | 246 | 12 | 131 | 226 | Gage | 6487082 | 1770567 | 33.8574 | -118.246 | Card 150, tract only, NAD27 Zone 7 converted on the CB-1 marks |
| 04S13W04G001S |   | Pacific Creosoting Co. | House well | ABANDONED | 1920 | 410 | 12 | 338 | 388 | Lynwood | 6488764 | 1769716 | 33.855 | -118.24 | Card 125, method not recorded, NAD27 Zone 7 converted on the CB-1 marks |
| 04S13W04H001S |   | Rancho Seco Nursery | House well | ABANDONED | 1924 | 340 | 12 | 261 | 326 | Lynwood | 6489718 | 1769236 | 33.8537 | -118.237 | Card 109, method not recorded, NAD27 Zone 7 converted on the CB-1 marks |
| 04S13W04K001S |   | HPWUA | MW-1A | MONITORING | 1997 | 142 |   | 106 | 126 | Gaspur | 6,487,987.13 | 1,768,111.67 | 33.8506 | -118.243 | 2019 survey point 206, RTK GNSS |
| 04S13W04K002S |   | HPWUA | MW-1B | MONITORING | 1997 | 220 |   | 190 | 210 | Gage | 6,487,987.17 | 1,768,111.67 | 33.8506 | -118.243 | 2019 survey point 207, RTK GNSS |
| 04S13W04K003S |   | HPWUA | MW-1C | MONITORING | 1997 | 370 |   | 330 | 350 | Lynwood | 6,487,987.19 | 1,768,111.65 | 33.8506 | -118.243 | 2019 survey point 208, RTK GNSS |
| 04S13W04L001S | Lot 4 | Harbor Plain Municipal Utilities | L-04 | ACTIVE | 1948 | 778 | 10 | 571 | 756 | Silverado | 6,487,513.98 | 1,768,435.61 | 33.8515 | -118.244 | 2019 survey point 401, RTK GNSS |
| 04S13W04N001S |   | Del Amo Truck Farms | No. 2 | DESTROYED | 1953 | 190 | 14 | 142 | 172 | Gage | 6486259 | 1766019 | 33.8449 | -118.248 | Card 149, scaled from parcel map, NAD27 Zone 7 converted on the CB-1 marks |
| 04S13W04P001S |   | Watson Land &amp; Cattle Co. | No. 1 | DESTROYED | 1935 | 212 | 10 | 144 | 194 | Gage | 6487343 | 1766418 | 33.846 | -118.245 | Card 113, scaled from parcel map, NAD27 Zone 7 converted on the CB-1 marks |
| 04S13W05C001S |   | Perry Street School Dist. | No. 2 | DESTROYED | 1929 | 590 | 14 | 459 | 574 | Silverado | 6481715 | 1770920 | 33.8583 | -118.263 | Card 132, scaled from parcel map, NAD27 Zone 7 converted on the CB-1 marks, two digits of the easting exchanged (D-06) |
| 04S13W05G001S |   | Figueroa Trailer Storage | No. 1 | ABANDONED | 1936 | 286 | 12 | 180 | 270 | Gage | 6483598 | 1769326 | 33.8539 | -118.257 | Visit V017, 2024-03-12, GPS unit B, datum shift removed (D-03) |
| 04S13W05G002S |   | Figueroa Trailer Storage | No. 2 | DESTROYED | 1951 | 410 | 14 | 330 | 396 | Lynwood | 6482946 | 1769018 | 33.8531 | -118.259 | Card 148, scaled from parcel map, NAD27 Zone 7 converted on the CB-1 marks |
| 04S13W05Q001S |   | HPWUA | MW-2A | MONITORING | 1998 | 148 |   | 106 | 126 | Gaspur | 6,482,783.50 | 1,766,290.10 | 33.8456 | -118.26 | 2019 survey point 402, RTK GNSS |
| 04S13W05Q002S |   | HPWUA | MW-2B | MONITORING | 1998 | 198 |   | 164 | 184 | Gage | 6,482,783.56 | 1,766,290.14 | 33.8456 | -118.26 | 2019 survey point 403, RTK GNSS |
| 04S13W05Q003S |   | HPWUA | MW-2C | MONITORING | 1998 | 330 |   | 296 | 316 | Lynwood | 6,482,783.52 | 1,766,290.13 | 33.8456 | -118.26 | 2019 survey point 404, RTK GNSS |
| 04S13W05R001S |   | Sunny Acres Dairy | No. 3 | ABANDONED | 1966 | 408 | 10 | 344 | 394 | Lynwood | 6484288 | 1766993 | 33.8475 | -118.255 | Card 171, scaled from parcel map, NAD27 Zone 7 converted on the CB-1 marks, two digits of the easting exchanged (D-06) |
| 04S13W06K001S |   | Perry Street School Dist. | Field well | ABANDONED | 1950 | 388 | 8 | 325 | 370 | Lynwood | 6477830 | 1767940 | 33.8501 | -118.276 | Card 162, tract only, NAD27 Zone 7 converted on the CB-1 marks |
| 04S13W07F001S |   | Sepulveda Growers Cooperative | North 1 | IDLE | 1978 | 200 | 12 | 134 | 184 | Gage | 6,476,705.09 | 1,764,413.85 | 33.8404 | -118.28 | 2019 survey point 209, RTK GNSS |
| 04S13W07N001S |   | Harbor Lumber Yards | Corral well | ABANDONED | 1922 | 236 | 8 | 179 | 214 | Gage | 6475130 | 1761343 | 33.8319 | -118.285 | Card 128, tract only, NAD27 Zone 7 converted on the CB-1 marks |
| 04S13W07N002S |   | Union Packing Co. | No. 2 | DESTROYED | 1963 | 358 | 8 | 288 | 338 | Lynwood | 6474835 | 1761709 | 33.8329 | -118.286 | Card 172, scaled from parcel map, NAD27 Zone 7 converted on the CB-1 marks |
| 04S13W08L001S | WL 11 | Watson Junction Refining Co. | WJ-1 | ACTIVE | 1941 | 386 | 16 | 328 | 368 | Lynwood | 6482060 | 1762964 | 33.8364 | -118.262 | Visit V016, 2024-03-12, GPS unit B, datum shift removed (D-03) |
| 04S13W09K001S |   | Harbor Plain Municipal Utilities | L-01 | IDLE | 1966 | 826 | 16 | 664 | 814 | Silverado | 6488605 | 1762168 | 33.8343 | -118.241 | Visit V030, 2024-10-08, GPS unit A |
| 04S13W10L001S | WL 16 | Watson Junction Refining Co. | WJ-6 | IDLE | 1950 | 576 | 12 | 419 | 564 | Silverado | 6492695 | 1762925 | 33.8364 | -118.227 | Visit V012, 2024-03-11, GPS unit B, datum shift removed (D-03) |
| 04S13W11A001S |   | Watson Land &amp; Cattle Co. | House well | ABANDONED | 1964 | 190 | 10 | 70 | 170 | Gage | 6500622 | 1765503 | 33.8435 | -118.201 | Card 151, scaled from parcel map, NAD27 Zone 7 converted on the CB-1 marks |
| 04S13W11J001S | WL 13 | Watson Junction Refining Co. | WJ-3 | ACTIVE | 1942 | 368 | 16 | 280 | 350 | Lynwood | 6,500,492.48 | 1,762,186.28 | 33.8344 | -118.201 | 2019 survey point 101, RTK GNSS |
| 04S13W11L001S | SGC Block 5 well | Sepulveda Growers Cooperative | House well | DESTROYED | 1929 | 240 | 10 | 150 | 228 | Gage | 6497800 | 1763016 | 33.8367 | -118.21 | Card 120, scaled from parcel map, NAD27 Zone 7 converted on the CB-1 marks |
| 04S13W11L002S |   | Sepulveda Growers Cooperative | Block 6 | ACTIVE | 1987 | 360 | 12 |   |   |   | 6496957 | 1762695 | 33.8358 | -118.213 | Visit V019, 2024-03-13, GPS unit B, datum shift removed (D-03) |
| 04S13W13E001S |   | Union Packing Co. | Well | ABANDONED | 1931 | 204 | 12 | 116 | 196 | Gage | 6501580 | 1758658 | 33.8247 | -118.198 | Card 147, tract only, NAD27 Zone 7 converted on the CB-1 marks |
| 04S13W13F001S | 4S/13W-13F3 | Dominguez Hills Golf | No. 3 | ACTIVE | 1952 | 414 | 14 | 296 | 406 | Lynwood | 6,502,672.01 | 1,758,867.02 | 33.8253 | -118.194 | 2019 survey point 301, RTK GNSS |
| 04S13W13Q001S |   | Carson Brick &amp; Tile | House well | DESTROYED | 1950 | 370 | 10 | 240 | 350 | Lynwood | 6503812 | 1755410 | 33.8158 | -118.191 | Card 116, scaled from parcel map, NAD27 Zone 7 converted on the CB-1 marks |
| 04S13W14B001S |   | HPWUA | MW-6 | MONITORING | 2001 | 194 |   | 156 | 176 | Gage | 6,499,248.55 | 1,759,836.33 | 33.828 | -118.206 | 2019 survey point 210, RTK GNSS |
| 04S13W14C001S |   | Pacific Creosoting Co. | House well | ABANDONED | 1941 | 246 | 12 | 150 | 230 | Gage | 6497441 | 1760022 | 33.8285 | -118.212 | Card 169, method not recorded, NAD27 Zone 7 converted on the CB-1 marks |
| 04S13W16C001S |   | Del Amo Truck Farms | North well | DESTROYED | 1953 | 214 | 8 | 96 | 196 | Gage | 6487134 | 1759893 | 33.828 | -118.245 | Card 177, scaled from USGS quad, NAD27 Zone 7 converted on the CB-1 marks |
| 04S13W16E001S |   | Sunny Acres Dairy | Well | ABANDONED | 1940 | 254 | 8 | 210 | 240 | Gage | 6485886 | 1758505 | 33.8242 | -118.249 | Visit V014, 2024-03-12, GPS unit B, datum shift removed (D-03) |
| 04S13W16H001S |   | Watson Junction Refining Co. | WJ-4 | ACTIVE | 1968 | 640 | 16 | 430 | 620 | Silverado | 6,490,188.21 | 1,758,022.86 | 33.8229 | -118.235 | 2019 survey point 102, RTK GNSS |
| 04S13W16K001S |   | Watson Land &amp; Cattle Co. | Field well | ABANDONED | 1926 | 265 | 12 | 160 | 250 | Gage | 6488361 | 1757325 | 33.821 | -118.241 | Card 127, method not recorded, NAD27 Zone 7 converted on the CB-1 marks |
| 04S13W16N001S |   | Union Packing Co. | No. 3 | ABANDONED | 1963 | 204 | 8 | 92 | 192 | Gage | 6485603 | 1755551 | 33.8161 | -118.25 | Card 164, scaled from USGS quad, NAD27 Zone 7 converted on the CB-1 marks |
| 04S13W17F001S | Lot 5 | Harbor Plain Municipal Utilities | L-05 | ACTIVE | 1961 | 616 | 14 | 384 | 594 | Silverado | 6481640 | 1759230 | 33.8262 | -118.263 | Visit V015, 2024-03-12, GPS unit B, datum shift removed (D-03) |
| 04S13W17J001S |   | Weston Dairy | House well | ABANDONED | 1936 | 194 | 8 | 136 | 176 | Gage | 6484166 | 1756979 | 33.82 | -118.255 | Visit V008, 2024-03-11, GPS unit B, datum shift removed (D-03) |
| 04S13W19G001S | old dye works well | Lomita Dye Works (in dissolution) | Plant well 1 | ABANDONED | 1938 | 640 | 12 | 420 | 615 | Silverado | 6477783 | 1752943 | 33.8089 | -118.276 | Visit V033, 2025-02-19, GPS unit A |
| 04S13W19G003S |   | Lomita Dye Works (in dissolution) | Plant well 2 | DESTROYED | 1971 | 310 | 8 | 230 | 298 | Lynwood | 6477826 | 1752989 | 33.809 | -118.276 | Card 174, scaled from parcel map, NAD27 Zone 7 converted on the CB-1 marks |
| 04S13W19Q001S |   | Harbor Plain Municipal Utilities | L-03 | IDLE |   | 370 |   | 235 | 350 | Lynwood | 6,478,958.80 | 1,751,125.62 | 33.8039 | -118.272 | 2019 survey point 406, RTK GNSS |
| 04S13W20C001S |   | Carson Brick &amp; Tile | Field well | ABANDONED | 1936 | 208 | 8 | 135 | 200 | Gage | 6481734 | 1754737 | 33.8138 | -118.263 | Card 140, method not recorded, NAD27 Zone 7 converted on the CB-1 marks |
| 04S13W20G001S |   | Union Packing Co. | Corral well | ABANDONED | 1925 | 238 | 8 | 125 | 220 | Gage | 6483068 | 1753398 | 33.8102 | -118.259 | Card 155, method not recorded, NAD27 Zone 7 converted on the CB-1 marks |
| 04S13W20L001S |   | Watson Land &amp; Cattle Co. | Well | ABANDONED | 1953 | 380 | 12 | 310 | 360 | Lynwood | 6482159 | 1752624 | 33.808 | -118.262 | Visit V020, 2024-03-14, GPS unit B, datum shift removed (D-03) |
| 04S13W21L001S |   | Green Meadows Memorial Park | GM-1 | ACTIVE | 1975 | 352 | 16 |   |   |   | 6,487,494.39 | 1,752,358.40 | 33.8073 | -118.244 | 2019 survey point 212, RTK GNSS |
| 04S13W21M001S | WL 17 | Watson Junction Refining Co. | WJ-7 | ACTIVE | 1948 | 368 | 14 | 263 | 348 | Lynwood | 6,486,298.19 | 1,751,668.79 | 33.8054 | -118.248 | 2019 survey point 213, RTK GNSS |
| 04S13W22H001S |   | Weston Dairy | No. 1 | ABANDONED | 1935 | 198 | 8 | 71 | 176 | Gage | 6494463 | 1753461 | 33.8104 | -118.221 | Visit V021, 2024-03-14, GPS unit B, datum shift removed (D-03) |

… (58 more rows and more columns in the original file)

**Sheet: Source match**

| Which well each source record belongs to |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Permit WD-22-0129 covers three wells and has three rows. Distance is after conversion to Zone 5, before any digit correction. |   |   |   |   |   |   |
| SOURCE | REFERENCE | AS WRITTEN | WELL\_ID | OWNER\_WELL | FT FROM REGISTER POSITION | HOW MATCHED |
| Card | 101 | 4S/13W-26H1; Dominguez Hills Country Club; No. 1; 1936 | 04S13W26H001S | No. 1 | 16 | State number |
| Card | 102 | 4S/14W-12P1; Bixby Slough Mutual Water Co.; Well 3; 1941 | 04S14W12P001S | Well 3 | 41 | State number |
| Card | 103 | 4S/14W-36B1; Sepulveda Growers Cooperative; Block 3; 1942 | 04S14W36B001S | Block 3 | 14 | State number |
| Card | 104 | 4S/13W-8L1; Watson Land &amp; Cattle Co.; WL 11; 1942 | 04S13W08L001S | WJ-1 | 7 | State number. Second card for the same well (D-04) |
| Card | 105 | 4S/13W-26A1; Bixby Slough Mutual Water Co.; Well 8; 1944 | 04S13W26A001S | Well 8 | 2 | State number |
| Card | 106 | 4S/13W-32J1; Pacific Creosoting Co.; No. 1; 1948 | 04S13W32J001S | No. 1 | 0 | State number |
| Card | 107 | 4S/13W-11J1; Watson Land &amp; Cattle Co.; WL 13; 1943 | 04S13W11J001S | WJ-3 | 60 | State number |
| Card | 108 | 4S/13W-21M1; Watson Land &amp; Cattle Co.; WL 17; 1949 | 04S13W21M001S | WJ-7 | 42 | State number |
| Card | 109 | 4S/13W-4H1; Rancho Seco Nursery; House well; 1950 | 04S13W04H001S | House well | 0 | State number |
| Card | 110 | 4S/13W-4L1; City Dept. of Water; Lot 4; 1949 | 04S13W04L001S | L-04 | 13 | State number |
| Card | 111 | 4S/13W-32L1; Harbor Cold Storage Co.; Deep well; 1946 | 04S13W32L001S | Deep well | 16 | State number |
| Card | 112 | 4S/13W-1H1; Sepulveda Growers Cooperative; Block 9 (old); 1950 | 04S13W01H001S | Block 9 (old) | 0 | State number |
| Card | 113 | 4S/13W-4P1; Watson Land &amp; Cattle Co.; No. 1; 1946 | 04S13W04P001S | No. 1 | 1 | State number |
| Card | 114 | 4S/13W-25C1; Weston Dairy; No. 3; 1950 | 04S13W25C001S | No. 3 | 8 | State number. Second card for the same well (D-04) |
| Card | 115 | 4S/13W-22H1; Weston Dairy; No. 1; 1948 | 04S13W22H001S | No. 1 | 6 | State number |
| Card | 116 | 4S/13W-13Q1; Carson Brick &amp; Tile; House well; 1952 | 04S13W13Q001S | House well | 0 | State number |
| Card | 117 | 4S/13W-32Q1; Harbor Cold Storage Co.; Old ice plant well; 1946 | 04S13W32Q001S | Old ice plant well | 8 | State number |
| Card | 118 | 5S/13W-3C1; Green Meadows Cemetery Assn.; GM-4; 1954 | 05S13W03C001S | GM-4 | 20 | State number. Second card for the same well (D-04) |
| Card | 119 | 4S/13W-2H1; Bixby Slough Mutual Water Co.; Well 5; 1953 | 04S13W02H001S | Well 5 | 4 | State number |
| Card | 120 | 4S/13W-11L1; Weston Dairy; House well; 1955 | 04S13W11L001S | House well | 0 | State number |
| Card | 121 | 5S/13W-4D1; Watson Junction Refining Co.; WJ-2; 1957 | 05S13W04D001S | WJ-2 | 16 | State number |
| Card | 122 | 4S/13W-13F3; Dominguez Hills Country Club; 1952 | 04S13W13F001S | No. 3 | 7 | Numbered 13F3 on the card; same construction and place as card 129 (D-04) |
| Card | 123 | 4S/13W-25F1; Rancho Seco Nursery; 1952 | 04S13W25F001S | Well | 58 | State number. Second card for the same well (D-04) |
| Card | 124 | 4S/13W-10L1; Watson Land &amp; Cattle Co.; WL 16; 1951 | 04S13W10L001S | WJ-6 | 31 | State number |
| Card | 125 | 4S/13W-4G1; Pacific Creosoting Co.; House well; 1956 | 04S13W04G001S | House well | 1 | State number |
| Card | 126 | 4S/13W-27K1; Pacific Creosoting Co.; Well; 1958 | 04S13W27K001S | Well | 0 | State number |
| Card | 127 | 4S/13W-16K1; Watson Land &amp; Cattle Co.; Field well; 1951 | 04S13W16K001S | Field well | 1 | State number |
| Card | 128 | 4S/13W-7N1; Harbor Lumber Yards; Corral well; 1958 | 04S13W07N001S | Corral well | 0 | State number |
| Card | 129 | 4S/13W-13F1; Dominguez Hills Country Club; No. 3; 1953 | 04S13W13F001S | No. 3 | 13 | State number. Second card for the same well (D-04) |
| Card | 130 | Moneta Poultry Assn.; No. 4; 1957 | None |   |   | Proposed 1957, never drilled. No record (D-05). |
| Card | 131 | 4S/14W-36K1; Perry Street School Dist.; No. 1; 1958 | 04S14W36K001S | No. 1 | 0 | State number |
| Card | 132 | 4S/13W-5C1; Perry Street School Dist.; No. 2; 1959 | 04S13W05C001S | No. 2 | 5400 | State number. As typed the card plots in the wrong section; easting digits exchanged (D-06) |
| Card | 133 | 4S/13W-24N1; Watson Land &amp; Cattle Co.; Well; 1958 | 04S13W24N001S | Well | 1 | State number |
| Card | 134 | 4S/13W-25F1; Moneta Poultry Assn.; Well; 1958 | 04S13W25F001S | Well | 50 | State number. Second card for the same well (D-04) |
| Card | 135 | 4S/14W-12J1; Del Amo Truck Farms; No. 1; 1962 | 04S14W12J001S | No. 1 | 0 | State number |
| Card | 136 | 4S/13W-35K1; Harbor Lumber Yards; Plant well; 1960 | 04S13W35K001S | Plant well | 1 | State number |
| Card | 137 | 5S/13W-1F1; Carson Brick &amp; Tile; No. 2; 1957 | 05S13W01F001S | No. 2 | 1 | State number |
| Card | 138 | 4S/13W-5G1; Sunny Acres Dairy; No. 1; 1962 | 04S13W05G001S | No. 1 | 11 | State number |
| Card | 139 | 4S/13W-25F2; Keystone Carpet Mills; Well; 1958 | 04S13W25F002S | Well | 0 | State number |
| Card | 140 | 4S/13W-20C1; Carson Brick &amp; Tile; Field well; 1963 | 04S13W20C001S | Field well | 0 | State number |
| Card | 141 | 4S/13W-8L1; Watson Junction Refining Co.; 1964 | 04S13W08L001S | WJ-1 | 14 | State number. Second card for the same well (D-04) |
| Card | 145 | 4S/13W-17F1; City Dept. of Water; Lot 5; 1962 | 04S13W17F001S | L-05 | 20 | State number |
| Card | 146 | 4S/13W-20L1; Watson Land &amp; Cattle Co.; Well; 1963 | 04S13W20L001S | Well | 17 | State number |
| Card | 147 | 4S/13W-13E1; Union Packing Co.; Well; 1969 | 04S13W13E001S | Well | 0 | State number |
| Card | 148 | 4S/13W-5G2; Sunny Acres Dairy; No. 2; 1970 | 04S13W05G002S | No. 2 | 0 | State number |
| Card | 149 | 4S/13W-4N1; Del Amo Truck Farms; No. 2; 1964 | 04S13W04N001S | No. 2 | 0 | State number |
| Card | 150 | 4S/13W-4C1; Sunny Acres Dairy; No. 1; 1968 | 04S13W04C001S | No. 1 | 1 | State number |
| Card | 151 | 4S/13W-11A1; Watson Land &amp; Cattle Co.; House well; 1967 | 04S13W11A001S | House well | 1 | State number |
| Card | 152 | 4S/13W-17J1; Weston Dairy; House well; 1968 | 04S13W17J001S | House well | 8 | State number |
| Card | 153 | 4S/13W-25C2; Keystone Carpet Mills; 1969 | 04S13W25C001S | No. 3 | 0 | Numbered 25C2 on the card; same construction and place as card 114 (D-04) |
| Card | 154 | 4S/13W-9K1; Harbor Plain Municipal Utilities; L-01; 1967 | 04S13W09K001S | L-01 | 16 | State number |
| Card | 155 | 4S/13W-20G1; Union Packing Co.; Corral well; 1967 | 04S13W20G001S | Corral well | 0 | State number |
| Card | 156 | 5S/13W-2D1; Watson Land &amp; Cattle Co.; No. 2; 1971 | 05S13W02D001S | No. 2 | 0 | State number |
| Card | 157 | 4S/13W-2F1; Watson Land &amp; Cattle Co.; House well; 1967 | 04S13W02F001S | House well | 1 | State number |
| Card | 158 | 4S/13W-33K1; Watson Junction Refining Co.; WJ-9; 1966 | 04S13W33K001S | WJ-9 | 13 | State number |
| Card | 159 | 4S/13W-35A1; Bixby Slough Mutual Water Co.; Well 6; 1972 | 04S13W35A001S | Well 6 | 5 | State number |
| Card | 160 | 4S/13W-7N2; Harbor Lumber Yards; 1966 | 04S13W07N002S | No. 2 | 7 | State number. Second card for the same well (D-04) |

… (216 more rows in the original file)

**Sheet: Decisions**

| Decisions where sources disagreed or fell short |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Short well numbers are in Township 4 South, Range 13 West unless stated. |   |   |   |   |   |   |   |
| NO. | WELLS | QUESTION | WHAT THE SOURCES SAY | DECISION | WHY | HOW SURE | WHAT WOULD CHANGE IT |
| D-01 | All wells placed from cards before 1992 | Card coordinates are on NAD27 Zone 7, not Zone 5. | Card Key; control sheet CB-1 gives eight marks on both systems. | Converted with a four-parameter fit to the eight CB-1 marks. | The fit misses no mark by more than 0.06 ft; leaving each mark out in turn, the worst miss is 0.09 ft. Of 28 parcel-map cards that can be tested against a survey or GPS position, 27 land within 20 ft of it after conversion and one within 29 ft. | Certain | Nothing foreseeable. |
| D-02 | 13F1, 26H1, 33F1 (CST-4), 33K1, 4D1 in 5S/13W | Survey Day 3 heights are all about -90 to -105 ft. The report says project heights are NAVD88. | 2019 survey Day 3 was run in its own job file from BIXBY 2. Its check shot on BIXBY 2 reads -95.57; CB-1 gives that mark an ellipsoid height of -95.60 and NAVD88 22.34. | Day 3 heights are ellipsoid heights. NAVD88 = height + 117.8 to 118.1 ft, using a geoid surface fitted to CB-1. | The fitted surface matches all eight marks to 0.003 ft. Converted ground heights agree with levelled card elevations. | Certain | A corrected Day 3 table from Watkins Land Surveying. Worth asking for, so the file copy is right. |
| D-03 | V008 to V025: 18 visits, March 11 to 14, 2024 | GPS unit B logged every position about 274 ft too far east on these four days. | Daily log check shots on BIXBY 2 and CARSON 3 are 272 to 275 ft east of the marks. On March 27 the log says the unit was reloaded from unit A, and the check is back within 2 ft. | Took off each day's own check-mark error (272 to 275 ft west, 2 to 7 ft north). Positions kept at class 2. | The size and direction match NAD27 latitude and longitude logged as NAD83. After correction the visits fall within 20 ft of parcel-map cards and 2 ft of the survey point at GM-1. | Certain | Nothing foreseeable. The raw coordinates are in the visits file and must not be mapped as they stand. |
| D-04 | 8L1, 13F1, 25C1, 25F1, 7N2, 3C1 in 5S/13W | Twelve cards describe six wells. | Cards 104/141, 122/129, 114/153, 123/134, 160/172 and 118/173. In each pair year, depth, casing and perforations are identical and the points are within 10 ft. Card 122 says 13F3 and card 129 says 13F1; card 114 says 25C1 and card 153 says 25C2. | One record each. 13F1 and 25C1 kept as WELL\_ID; 13F3 and 25C2 in ALT\_IDS. | The office wrote a new card when land changed hands (card Key). The 2019 survey and the golf club's list both use 13F1. 25C1 is the older number. | Certain for five; high for 25C1 | For 25C: two casings found on the ground. |
| D-05 | Card 130, Moneta Poultry Assn. No. 4 | Does a proposed well get a record? | Card 130: "Proposed 1957. Never drilled, owner sold." | No record in the layer. | Standard 3 gives a record to each well that has ever been drilled. | Certain | A driller's log showing it was drilled. |
| D-06 | 5R1 (card 171) and 5C1 (card 132) | Card coordinates plot 0.9 to 1.2 miles from the tract in the State number. | Card 171 easting 4218004 plots in section 3. Card 132 easting 4202818 plots in section 6. Permit WD-96-0202 also says 5C01. | Read as 4210804 and 4208218. Class 4 until the original card is seen. | Exchanging two neighboring digits puts each in its own tract; no other neighboring exchange does. Every other card plots in its tract or within scaling error of it. As typed, 5R1 would be 769 ft from DLSA site DL-6, and as corrected it is nowhere near a site, so no DLSA answer turns on it. | High | Pull the two cards from the steel cabinet. If the swap is a typing slip, both become class 2. |
| D-07 | All elevations taken from cards | Card elevations are on the 1929 datum, and the south of the area has settled since many were levelled. | CB-1 shows 1946 to 1978 settlement of 2.20 ft at SLIP 5, 0.93 at PCH 14, 7.29 at ANAHEIM 7 and 0.45 at BIXBY 2, and none at the other four. It stopped by about 1969. | Levelled: added 2.47 to 2.59 ft to reach NAVD88, and took off modelled settlement since the levelling year. Quad contour: added the same shift only, accuracy 5 ft, or more where the ground settled. | A smooth bowl fitted to CB-1 matches the marks to 0.02 ft. It predicts the settlement seen between cards and the 2019 survey at 26H1, 21M1 and 4D1 to about 0.1 ft. Settlement before 1946 is unknown, so pre-1946 levelling near the bowl carries 2 ft. The MW-4 nest (1996) is taken as 1929 datum … | High away from the harbor; moderate near it | A survey height. Any well surveyed in 2019 uses that instead. |
| D-08 | 32Q1 (Old ice plant well) and 32B1 (Wilmington Salvage MW-1) | Is fall 2025 water above or below sea level? | 32Q1: levelled 1946, settlement about 3.2 ft since, water works out at 2.9 ft NAVD88 plus or minus 1. 32B1: ground read off quad contours, water works out at 4.3 ft plus or minus 7. | Cannot say for either. Cerritos letter says so. Rover stops 3 and 4. | Sea level is about 2.6 ft NAVD88 (D-30), inside both error bands. | Certain that we cannot say | The February 3 survey. |
| D-09 | 33M1 (CST-5) | The wellhead was rebuilt after the survey. | 2019 survey: stickup 2.75 ft, reference point 17.39 ft. V028, July 18, 2024: stickup 0.35 ft, "casing much shorter than on the survey sheet". | Reference point is 2019 ground 14.64 plus 0.35 = 14.99 ft, accuracy 0.3. October 2025 water is 1.51 ft NAVD88, below sea level. | Both 2025 readings came after the rebuild. The old reference point would give 3.91 ft and put the well on the wrong side. | High | Ground beside the casing raised or lowered in the rebuild. Rover stop 5. |
| D-10 | 33P1 (CST-6) | What is the October 2025 reading measured from? | 2019 reference point 18.45 ft. V035, June 11, 2025: casing just cut down, no stickup taken. Depth to water went from 15.39 (April) to 13.84 (October) while neighboring wells got 0.2 to 1.1 ft deeper. | Reference point left null. No October elevation. April stands at 3.06 ft NAVD88 on the old reference point. | The reading was taken from a top nobody has measured. | Certain that we cannot say | As-built height from the terminal's contractor, or rover stop 6. |
| D-11 | 5G1 and 5G2, DLSA site DL-1 | Was the trailer yard well destroyed? | WD-98-0211 (5G2: 14 in., 410 ft, 1951) is finaled. WD-09-0417 (5G1: 12 in., 286 ft, 1936) is EXPIRED with no final inspection. V017 found 12 in. casing with a plate tack-welded on, "matches card for 5G1". | 5G1 is ABANDONED, not destroyed. 5G2 is DESTROYED. DL-1 is not clear. | V017, corrected, falls 11 ft from card 138 and 721 ft from 5G2. A welded plate is not a destruction. | Certain | A finaled county permit for 5G1. |
| D-12 | 19G1 and 19G3, DLSA site DL-4 | Which Lomita Dye Works well was destroyed in 2017? | 2025 list: 19G1 "destroyed 2017 under county permit". WD-17-0302 has no State number; it describes 8 in., 310 ft, 1971. Card 174 (19G3) is 8 in., 310 ft, 1971. Card 166 (19G1) is 12 in., 640 ft, 1938. V033, February 2025: open 12 in. casing, sounded to 212 ft. | 19G3 is DESTROYED. 19G1 is ABANDONED, not destroyed. DL-4 is not clear. | The permit matches 19G3 on all three figures. The casing seen in 2025 is 12 in. and 13 ft from the 19G1 card point. | Certain | A finaled county permit for 19G1. |
| D-13 | 3M1, DLSA site DL-6 | Is the Union Packing yard well inside 500 ft, and is it destroyed? | Card 170: scaled from the quad sheet, not used since 1968. No permit, visit or list entry. | ABANDONED. 478 ft from the boundary, good to 100 ft, so it could be inside or outside. Answer to DLSA is not clear. | Where a known, undestroyed well may be inside 500 ft, the safe answer is no. | Certain that we cannot clear it | Rover stop 1. |
| D-14 | 16K1, DLSA site DL-3 | Can DL-3 be called clear? | Card 127 gives coordinates but no method. They plot 692 ft from the boundary. Tract 16K comes within 30 ft of the site. No permit, visit or list entry. | Not confirmed clear. Position class 4. | Standard 3 class 4 is worse than 100 ft with no upper limit. One other no-method card (22H1) proved good to 6 ft, but one case is not enough to clear a site on. | Certain that we cannot clear it | Rover stop 2. |
| D-15 | 11L1, 11L2 (Block 6) and 24G1 (GM-2); DLSA sites DL-2 and DL-5 | Two wells in use look inside 500 ft on one source and outside on another. | 11L2: 389 ft from DL-2 as logged by unit B, 661 ft corrected. 24G1: 465 ft from DL-5 on the card (quad sheet), 561 ft by the 2019 survey. 11L1: permit WD-03-0088 says "SGC Block 5, near old house"; 10 in., 240 ft, 1929 matches card 120. | Both wells in use are outside. 11L1 is DESTROYED. DL-2 and DL-5 are clear. | The survey is good to 3 ft and the margin is 61 ft. The corrected visit is good to 25 ft and the margin is 161 ft. | Certain | DLSA moving either boundary. |
| D-16 | 25Q1 (GM-3), 5S/13W-3C1 (GM-4), 36B1 (Block 3), 7F1 (North 1), 21M1 (WJ-7) | State numbers wrong or missing on members' lists. | Green Meadows: GM-3 "4S/13W-25O1", GM-4 "4S/13W-3C1". Blank for Block 3, North 1, WJ-7. | Matched to the wells shown at left. The two misprints are kept in ALT\_IDS. | The State does not use tract letter O; the survey has GM-3 at 25Q1. GM-4's year and depth match card 118 in Township 5, and V029 is there. The three blanks match cards 103, 179 and 108 on name, year, depth and casing. | Certain | Nothing foreseeable. |
| D-17 | 24N1 and 27K1 | Does "filled by owner" count as destroyed? | Card 133: filled with rubble and dirt by owner, 1957. Card 126: filled by owner, date not known. No permit for either. | ABANDONED, with the fill noted. | Standard 3 defines ABANDONED as out of use, not destroyed. Rubble fill is not a sealed destruction and no agency recorded one. | High | A county or State destruction record. |
| D-18 | Wells known only from old cards and visits, with no destruction permit | What status? | Cards say not used, capped, pump pulled, no pump, or nothing. Five were seen with casing in place in March 2024. None is on a 2025 list. | ABANDONED. | No sign anyone is keeping them for use, and no record that they were destroyed. Our permit extract starts in 1988, so an earlier destruction could be missing from it. | Moderate for any single well | County records before 1988, or an owner's word backed by paper. |
| D-19 | 1H1 and 1H2 | One well or two? V026 falls 39 ft from the 1H1 card point. | Card 112: 10 in., 204 ft, 1931, "Replaced, new well alongside". Permit WC-02-0054 and list: 16 in., 234 ft, 2002. V026: 16 in. | Two wells. V026 and survey point 205 are 1H2. 1H1 is ABANDONED. | Casing, depth and year all differ. No destruction permit for 1H1. | High | A destruction record for 1H1. |
| D-20 | 19Q1 (L-03) and 5S/13W-4D1 (WJ-2) | Plotted point is not in the tract named in the number. | L-03 surveys in tract 19R; the utility says the number is off by a tract and the State will not change it. Card 121 for WJ-2 plots a few feet over the section line. | State numbers kept. Survey positions used. | The number is a name, not a position. For WJ-2 the survey point is in 4D. | Certain | Nothing foreseeable. |
| D-21 | Thirteen Bixby Slough and Harbor Plain Municipal wells | Which wells are public supply, and who may have their positions? | Standard 3 section 4. Members' lists do not say which wells feed a drinking water system. | PUBLIC\_SUPPLY = Y for all wells of the two water suppliers except the L-02 observation well. N for the rest: irrigation, industrial and monitoring wells, and wells out of use. Cerritos Slip gets section, township and range only for Well 11 and L-07. DLSA holds DSA-24-07, and no public supply well … | Both owners supply drinking water. Membership is not an agreement. The State number contains the tract letter, so it is withheld as well. Being in the Cerritos table at all says a well is within half a mile; that could not be avoided while answering her question, and levels are open to anyone. | High | An owner telling us a well does not feed the system. The standard restricts ACTIVE wells; for the three on standby or out of service (L-01, L-03, Well 6) ask the owner first. |
| D-22 | L-01, L-03, North 1, 35A1 (Bixby Well 6) | ACTIVE, IDLE or ABANDONED? | L-01 and L-03: in service "N". North 1: running "N". Well 6: standby on the 2025 list, pump running at V001 in May 2023. | IDLE. | All are on a current owner's list with wellhead and sounding access kept up. The 2025 list is later than the 2023 visit, and a standby pump does run at times. | Moderate | The owner saying a well is retired. |
| D-23 | 33B1 (Wilmington wash rack) | Is it destroyed? | WD-25-0201: APPLIED, no issue date, no inspection. Owner: "Not used, would like it gone." V006: casing there, cap rusted on. | ABANDONED. | An application is not a destruction. | Certain | Final inspection on WD-25-0201. |
| D-24 | Cerritos half-mile test | Which wells are inside 2,640 ft? | 32F1 (South 2) is 2,790 ft out, corrected; as logged by unit B it would be about 2,515. 33J1 (L-02 obs) is 2,572 ft on the card and 2,512 ft by corrected visit. | South 2 out, L-02 obs in. Eighteen wells have a fall 2025 level. | Distances run from the property line described by her six corners to the register position. | Certain | A different property line. |
| D-25 | 33C1 (Well 11), 4L1 (L-04), 17F1 (L-05), 26A1 (Well 8) | October readings coded P (pumping). | Well 11 was read again on October 28, static, "off since 10/26". The other three have only the pumping reading. | Well 11 uses October 28. The other three have no fall 2025 static level. | A pumping level is not the static level and can be tens of feet lower. | Certain | A later static reading. |
| D-26 | 29Q1, 29C1, 19Q1, 36C1 (14W), 31Q1; nulls elsewhere | Aquifer not stated in any source. | Lists give perforations for these five. For eight other wells there are no perforations either. | Inferred for the five from the depths at which card wells are assigned: Silverado for L-07, WJ-5 and WJ-8; Lynwood for L-03 and L-06. Null where no perforations are known, including Bixby Well 11 (780 ft deep). | Card wells perforated between about 230 and 400 ft are Lynwood; those starting below about 370 ft are Silverado. | Moderate | A driller's log. |
| D-27 | Cards 142, 143, 144, and well L-02 | Are we missing wells? | Card numbers run 101 to 188 with 142 to 144 absent. V023 calls 33J1 an "Obs well in L-02 yard", but no source records a well L-02. | No records made. Raised in the memo. | There is nothing to support a position or a description. | Open | Looking in the steel cabinet; asking Harbor Plain Municipal Utilities about L-02. If L-02 is an active supply well, the coordinates of L-02 obs (33J1) should not go to Cerritos Slip. |
| D-28 | 11L2, 32F1, 5S/13W-2B1, MW-8, MW-9, MW-10, MW-11 | No elevation in any source. | None of the seven is on a card or in the 2019 survey. All seven have 2025 water levels. | Elevation fields left null. Their levels cannot be given as elevations. | Standard 3: leave a field null where nothing supports a value. | Certain | A survey height. |
| D-29 | 16E1, 19G1, 20L1, 22H1, 25F1 | Sounded depth is much less than drilled depth. | Sounded 88, 212, 88, 143 and 88 ft against 254, 640, 380, 198 and 190 ft drilled. | DEPTH keeps the drilled depth. Sounding is in NOTES. | The field is depth of the well below ground. A short sounding means fill or an obstruction, not a different well; casing and position match. | High | A camera log. |
| D-30 | Cerritos reply | What is sea level on NAVD88? | Our sources give no tide datum. CB-1 puts the zero of the 1929 sea level datum at 2.49 to 2.58 ft NAVD88. | Local mean sea level taken as 2.6 ft NAVD88. | Published figure for the NOAA Los Angeles tide station, 9410660 (1983 to 2001 epoch), quoted from general knowledge, not from our files. CB-1 supports it within about 0.1 ft. Zero NAVD88 is not sea level: CST-1, CST-2, CST-5 and the Harbor Cold cooling well stand between the two. | High | Check the NOAA page. The nearest wells to the line are CST-2 (0.7 ft below) and MW-7A (0.9 ft above), so 2.5 or 2.8 changes nothing. |
| D-31 | All positions | Which source wins, and what class? | Survey, visits, cards. | Survey first (class 1), then visit (class 2), then card. Cards: surveyed = 1, parcel map = 2, quad sheet = 3, tract only or no method = 4. | Where they can be tested, parcel-map cards miss by 2 to 20 ft (one by 29 ft) and quad-sheet cards by 17 to 96 ft. | High | A survey shot. |
| D-32 | Owners of older wells | Who is the present or last known owner? | Cards, 2025 lists, permit applicants. Several permits name only a type of applicant, such as "Warehouse developer". | 2025 list first, then a permit that names an owner (5G1, 5G2, 32J1, 11L1), then the latest card. | A type of applicant is not an owner. The last named owner is more use to the next person. | Moderate for wells not on a 2025 list | Assessor records. |
| D-33 | DLSA sites | Which boundary? | The DXF holds both R1 and R2 for DL-2 and DL-6. Ms. Lewis says R2 replaces R1. | R2 for all six. | On R1, Block 6 would be inside DL-2's 500 ft and 3M1 would be about 796 ft from DL-6, apparently clear. | Certain | An R3. |
| D-34 | 24F1, 24F2, 24F3 (MW-4 nest), DLSA site DL-5 | Were all three casings destroyed? | WD-22-0129: "4S/13W-24F01 thru F03", 3 casings, 110/220/370 ft, finaled September 21, 2022. Our list says destroyed. | All three DESTROYED. Each keeps its own record. | Depths match the three casings on cards 186 to 188. | Certain | Nothing foreseeable. |

**Sheet: Fall 2025 levels**

| Water levels, 2025, as elevations |   |   |   |   |   |   |   |   |   |   | Sea level, ft NAVD88 (D-30) | 2.6 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Fall water elevation = reference point elevation less depth. S static, P pumping. The sea level figure in M1 drives the last test. |   |   |   |   |   |   |   |   |   |   |   |   |
| WELL\_ID | OWNER\_WELL | AQUIFER | SPRING DATE | SPRING DEPTH, FT | FALL DATE | FALL DEPTH, FT | CODE | RPE\_88, FT | FALL WATER ELEV, FT NAVD88 | ACCURACY, +/- FT | AGAINST SEA LEVEL | REMARK |
| 04S13W01H002S | Block 9 |   | 2025-04-09 | 54.5 | 2025-10-15 | 54.6 | S | 41.64 | -12.96 | 0.1 | Below |   |
| 04S13W02H001S | Well 5 | Lynwood | 2025-04-09 | 65.2 | 2025-10-14 | 64.8 | S | 36.93 | -27.87 | 0.1 | Below |   |
| 04S13W03G001S | MW-5A | Gaspur | 2025-04-07 | 37.85 | 2025-10-13 | 37.26 | S | 37.1 | -0.16 | 0.1 | Below |   |
| 04S13W03G002S | MW-5B | Gage | 2025-04-08 | 49.83 | 2025-10-15 | 49.59 | S | 37 | -12.59 | 0.1 | Below |   |
| 04S13W03G003S | MW-5C | Lynwood | 2025-04-08 | 72.47 | 2025-10-15 | 72.52 | S | 36.91 | -35.61 | 0.1 | Below |   |
| 04S13W03Q001S | No. 2 | Lynwood | 2025-04-08 | 62.3 | 2025-10-15 | 62.1 | S | 39.4 | -22.7 | 0.3 | Below |   |
| 04S13W04K001S | MW-1A | Gaspur | 2025-04-10 | 39.08 | 2025-10-15 | 39.05 | S | 40.04 | 0.99 | 0.1 | Below |   |
| 04S13W04K002S | MW-1B | Gage | 2025-04-11 | 59.67 | 2025-10-15 | 61.08 | S | 39.98 | -21.1 | 0.1 | Below |   |
| 04S13W04K003S | MW-1C | Lynwood | 2025-04-07 | 63.05 | 2025-10-13 | 63.41 | S | 39.93 | -23.48 | 0.1 | Below |   |
| 04S13W04L001S | L-04 | Silverado | 2025-04-07 | 93.3 | 2025-10-14 | 112.5 | P | 41.77 |   | 0.1 |   | Pumping when read; no static reading (D-25) |
| 04S13W05Q001S | MW-2A | Gaspur | 2025-04-10 | 38.74 | 2025-10-14 | 39.91 | S | 33.92 | -5.99 | 0.1 | Below |   |
| 04S13W05Q002S | MW-2B | Gage | 2025-04-11 | 41.28 | 2025-10-17 | 42.84 | S | 33.87 | -8.97 | 0.1 | Below |   |
| 04S13W05Q003S | MW-2C | Lynwood | 2025-04-09 | 59.15 | 2025-10-13 | 60.27 | S | 33.77 | -26.5 | 0.1 | Below |   |
| 04S13W07F001S | North 1 | Gage | 2025-04-09 | 44.7 | 2025-10-13 | 45.2 | S | 35.55 | -9.65 | 0.1 | Below |   |
| 04S13W08L001S | WJ-1 | Lynwood | 2025-04-07 | 50.72 | 2025-10-13 | 51.7 | S | 30.7 | -21 | 0.3 | Below |   |
| 04S13W09K001S | L-01 | Silverado | 2025-04-07 | 93.9 | 2025-10-16 | 94.7 | S | 34.9 | -59.8 | 0.3 | Below |   |
| 04S13W10L001S | WJ-6 | Silverado | 2025-04-11 | 66.54 | 2025-10-17 | 66.11 | S | 33.6 | -32.51 | 0.3 | Below |   |
| 04S13W11J001S | WJ-3 | Lynwood | 2025-04-10 | 61.74 | 2025-10-16 | 61.59 | S | 30.21 | -31.38 | 0.1 | Below |   |
| 04S13W11L002S | Block 6 |   | 2025-04-10 | 57.4 | 2025-10-16 | 57.9 | S |   |   |   |   | No elevation for this well (D-28) |
| 04S13W13F001S | No. 3 | Lynwood | 2025-04-07 | 52.3 | 2025-10-15 | 52.1 | S | 30.19 | -21.91 | 0.2 | Below |   |
| 04S13W14B001S | MW-6 | Gage | 2025-04-10 | 33.54 | 2025-10-16 | 33.75 | S | 24.73 | -9.02 | 0.1 | Below |   |
| 04S13W16H001S | WJ-4 | Silverado | 2025-04-08 | 76.59 | 2025-10-14 | 77.04 | S | 32.79 | -44.25 | 0.1 | Below |   |
| 04S13W17F001S | L-05 | Silverado | 2025-04-09 | 76.2 | 2025-10-17 | 90.2 | P | 26.1 |   | 0.3 |   | Pumping when read; no static reading (D-25) |
| 04S13W19Q001S | L-03 | Lynwood | 2025-04-10 | 37.4 | 2025-10-15 | 38.5 | S | 20.68 | -17.82 | 0.1 | Below |   |
| 04S13W21L001S | GM-1 |   | 2025-04-11 | 55.7 | 2025-10-15 | 57.1 | S | 26.98 | -30.12 | 0.1 | Below |   |
| 04S13W21M001S | WJ-7 | Lynwood | 2025-04-09 | 54.5 | 2025-10-13 | 55.22 | S | 25.76 | -29.46 | 0.1 | Below |   |
| 04S13W24G001S | GM-2 | Silverado | 2025-04-08 | 67.7 | 2025-10-13 | 68.8 | S | 29.79 | -39.01 | 0.1 | Below |   |
| 04S13W24J001S | Well 9 | Silverado | 2025-04-11 | 66.7 | 2025-10-15 | 67.7 | S | 27.98 | -39.72 | 0.1 | Below |   |
| 04S13W25B001S | Block 1 |   | 2025-04-10 | 76 | 2025-10-15 | 76.7 | S | 22.97 | -53.73 | 0.1 | Below |   |
| 04S13W25Q001S | GM-3 |   | 2025-04-11 | 39.6 | 2025-10-15 | 39.8 | S | 22.55 | -17.25 | 0.1 | Below |   |
| 04S13W26A001S | Well 8 | Silverado | 2025-04-09 | 67.7 | 2025-10-14 | 85.4 | P | 18.5 |   | 5 |   | Pumping when read; no static reading (D-25) |
| 04S13W26H001S | No. 1 | Gage | 2025-04-07 | 32.2 | 2025-10-17 | 32.5 | S | 16.37 | -16.13 | 0.2 | Below |   |
| 04S13W28N001S | Cooling well | Gage | 2025-04-08 | 17.24 | 2025-10-16 | 17.79 | S | 19 | 1.21 | 0.3 | Below |   |
| 04S13W29C001S | L-06 | Lynwood | 2025-04-10 | 52.3 | 2025-10-13 | 53.7 | S | 18.42 | -35.28 | 0.1 | Below |   |
| 04S13W29Q001S | L-07 | Silverado | 2025-04-08 | 44.3 | 2025-10-15 | 44.5 | S | 18.68 | -25.82 | 0.1 | Below |   |
| 04S13W31C001S | MW-3 | Gage | 2025-04-09 | 33.51 | 2025-10-13 | 33.26 | S | 18.83 | -14.43 | 0.1 | Below |   |
| 04S13W31Q001S | WJ-8 | Silverado | 2025-04-07 | 67.23 | 2025-10-14 | 67.53 | S | 15.43 | -52.1 | 0.1 | Below |   |
| 04S13W32A001S | CST-1 | Gaspur | 2025-04-10 | 18.02 | 2025-10-13 | 18.59 | S | 19.92 | 1.33 | 0.1 | Below |   |
| 04S13W32B001S | MW-1 | Gaspur | 2025-04-10 | 14.56 | 2025-10-17 | 15.09 | S | 19.4 | 4.31 | 7 | Cannot say | Elevation too uncertain to call (D-08) |
| 04S13W32F001S | South 2 |   | 2025-04-07 | 35.3 | 2025-10-14 | 35.1 | S |   |   |   |   | No elevation for this well (D-28) |
| 04S13W32G001S | CST-3 | Gaspur | 2025-04-07 | 13.9 | 2025-10-15 | 14.12 | S | 18.22 | 4.1 | 0.1 | Above |   |
| 04S13W32L001S | Deep well | Silverado | 2025-04-08 | 52.42 | 2025-10-14 | 52.98 | S | 14.3 | -38.68 | 2 | Below |   |
| 04S13W32Q001S | Old ice plant well | Gage | 2025-04-07 | 9.79 | 2025-10-17 | 9.97 | S | 12.9 | 2.93 | 1 | Cannot say | Elevation too uncertain to call (D-08) |
| 04S13W33C001S | Well 11 |   | 2025-04-08 | 50 | 2025-10-28 | 49.7 | S | 22.42 | -27.28 | 0.1 | Below | October 14 reading was pumping; October 28 used (D-25) |
| 04S13W33D001S | MW-7A | Gaspur | 2025-04-11 | 14.47 | 2025-10-17 | 14.69 | S | 18.16 | 3.47 | 0.1 | Above |   |
| 04S13W33D002S | MW-7B | Gage | 2025-04-10 | 26.09 | 2025-10-14 | 26.82 | S | 18.12 | -8.7 | 0.1 | Below |   |
| 04S13W33D003S | MW-7C | Silverado | 2025-04-07 | 48.17 | 2025-10-17 | 49.24 | S | 18.04 | -31.2 | 0.1 | Below |   |
| 04S13W33E001S | CST-2 | Gage | 2025-04-08 | 18.86 | 2025-10-14 | 19.05 | S | 20.94 | 1.89 | 0.1 | Below |   |
| 04S13W33F001S | CST-4 | Gaspur | 2025-04-10 | 17.87 | 2025-10-17 | 18.43 | S | 22.14 | 3.71 | 0.2 | Above |   |
| 04S13W33J001S | L-02 obs | Gage | 2025-04-07 | 27.25 | 2025-10-13 | 27.89 | S | 21.7 | -6.19 | 0.3 | Below |   |
| 04S13W33K001S | WJ-9 | Lynwood | 2025-04-11 | 31.85 | 2025-10-13 | 32.58 | S | 19.98 | -12.6 | 0.2 | Below |   |
| 04S13W33M001S | CST-5 | Gage | 2025-04-07 | 13.27 | 2025-10-16 | 13.48 | S | 14.99 | 1.51 | 0.3 | Below | Reference point after the rebuild (D-09) |
| 04S13W33P001S | CST-6 | Gaspur | 2025-04-11 | 15.39 | 2025-10-16 | 13.84 | S |   |   |   |   | Reference point cut down in June 2025 and not measured since (D-10) |
| 04S13W35A001S | Well 6 | Silverado | 2025-04-11 | 54.9 | 2025-10-13 | 55.3 | S | 18.28 | -37.02 | 0.1 | Below |   |
| 04S14W12P001S | Well 3 | Silverado | 2025-04-08 | 81.1 | 2025-10-15 | 80.6 | S | 33.2 | -47.4 | 0.3 | Below |   |
| 04S14W36B001S | Block 3 | Lynwood | 2025-04-11 | 48.2 | 2025-10-16 | 47.8 | S | 23.7 | -24.1 | 0.3 | Below |   |
| 04S14W36C001S | WJ-5 | Silverado | 2025-04-11 | 79.38 | 2025-10-15 | 78.79 | S | 22.21 | -56.58 | 0.1 | Below |   |

… (8 more rows in the original file)

**Sheet: DLSA sites**

| Wells within 1,000 ft of the DLSA drywell sites, R2 boundaries |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Distance from the site boundary to the register position. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| SITE | SITE ANSWER | WELL\_ID | OWNER | OWNER\_WELL | STATUS | DEPTH | PERF\_TOP | E\_FT | N\_FT | POS\_CLASS | FT FROM BOUNDARY | INSIDE 500 FT | RANGE ALLOWING FOR POSITION, FT |
| DL-1 | Not clear | 04S13W05G002S | Figueroa Trailer Storage | No. 2 | DESTROYED | 410 | 330 | 6482946 | 1769018 | 2 | 197 | Yes | 172 to 222 |
| DL-1 | Not clear | 04S13W05G001S | Figueroa Trailer Storage | No. 1 | ABANDONED | 286 | 180 | 6483598 | 1769326 | 2 | 333 | Yes | 308 to 358 |
| DL-2 | Clear | 04S13W11L001S | Sepulveda Growers Cooperative | House well | DESTROYED | 240 | 150 | 6497800 | 1763016 | 2 | 129 | Yes | 104 to 154 |
| DL-2 | Clear | 04S13W11L002S | Sepulveda Growers Cooperative | Block 6 | ACTIVE | 360 |   | 6496957 | 1762695 | 2 | 661 | No | 636 to 686 |
| DL-3 | Not confirmed | 04S13W16K001S | Watson Land &amp; Cattle Co. | Field well | ABANDONED | 265 | 160 | 6488361 | 1757325 | 4 | 692 | No | Not known |
| DL-3 | Not confirmed | 04S13W16H001S | Watson Junction Refining Co. | WJ-4 | ACTIVE | 640 | 430 | 6,490,188.21 | 1,758,022.86 | 1 | 940 | No | 937 to 943 |
| DL-4 | Not clear | 04S13W19G001S | Lomita Dye Works (in dissolution) | Plant well 1 | ABANDONED | 640 | 420 | 6477783 | 1752943 | 2 | 291 | Yes | 266 to 316 |
| DL-4 | Not clear | 04S13W19G003S | Lomita Dye Works (in dissolution) | Plant well 2 | DESTROYED | 310 | 230 | 6477826 | 1752989 | 2 | 307 | Yes | 282 to 332 |
| DL-5 | Clear | 04S13W24F001S | HPWUA | MW-4A | DESTROYED | 110 | 80 | 6502944 | 1753539 | 1 | 237 | Yes | 234 to 240 |
| DL-5 | Clear | 04S13W24F002S | HPWUA | MW-4B | DESTROYED | 220 | 190 | 6502944 | 1753539 | 1 | 237 | Yes | 234 to 240 |
| DL-5 | Clear | 04S13W24F003S | HPWUA | MW-4C | DESTROYED | 370 | 340 | 6502944 | 1753539 | 1 | 237 | Yes | 234 to 240 |
| DL-5 | Clear | 04S13W24G001S | Green Meadows Memorial Park | GM-2 | ACTIVE | 590 | 400 | 6,504,006.60 | 1,753,519.89 | 1 | 561 | No | 558 to 564 |
| DL-6 | Not clear | 04S13W03M001S | Union Packing Co. | Yard well | ABANDONED | 234 | 140 | 6491681 | 1767338 | 3 | 478 | Yes | 378 to 578 |
| DL-6 | Not clear | 04S13W03Q001S | Dominguez Hills Golf | No. 2 | ACTIVE | 402 | 290 | 6493079 | 1767043 | 2 | 760 | No | 735 to 785 |

**Sheet: Cerritos half mile**

| Wells near the Cerritos Slip Terminals property line |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| For our use only. The distances for Well 11 and L-07 must not go to Cerritos Slip. |   |   |   |   |   |   |   |   |   |   |
| WELL\_ID | OWNER\_WELL | OWNER | STATUS | FT FROM PROPERTY LINE | INSIDE 2,640 FT | FALL 2025 STATIC LEVEL | WATER ELEV, FT NAVD88 | ACCURACY, +/- FT | AGAINST SEA LEVEL | POSITION RELEASE |
| 04S13W33E001S | CST-2 | Cerritos Slip Terminals LLC | MONITORING | 240 | Yes | Yes | 1.89 | 0.1 | Below | Anyone |
| 04S13W32J001S | No. 1 | Cerritos Slip Terminals LLC | DESTROYED | 481 | Yes | No |   |   |   | Anyone |
| 04S13W32A001S | CST-1 | Cerritos Slip Terminals LLC | MONITORING | 610 | Yes | Yes | 1.33 | 0.1 | Below | Anyone |
| 04S13W33M001S | CST-5 | Cerritos Slip Terminals LLC | MONITORING | 700 | Yes | Yes | 1.51 | 0.3 | Below | Anyone |
| 04S13W33F001S | CST-4 | Cerritos Slip Terminals LLC | MONITORING | 820 | Yes | Yes | 3.71 | 0.2 | Above | Anyone |
| 04S13W33P001S | CST-6 | Cerritos Slip Terminals LLC | MONITORING | 900 | Yes | Yes |   |   | Cannot say | Anyone |
| 04S13W33D001S | MW-7A | HPWUA | MONITORING | 1050 | Yes | Yes | 3.47 | 0.1 | Above | Anyone |
| 04S13W33D002S | MW-7B | HPWUA | MONITORING | 1050 | Yes | Yes | -8.7 | 0.1 | Below | Anyone |
| 04S13W33D003S | MW-7C | HPWUA | MONITORING | 1050 | Yes | Yes | -31.2 | 0.1 | Below | Anyone |
| 04S13W32G001S | CST-3 | Cerritos Slip Terminals LLC | MONITORING | 1180 | Yes | Yes | 4.1 | 0.1 | Above | Anyone |
| 04S13W33C001S | Well 11 | Bixby Slough Mutual Water Co. | ACTIVE | 1450 | Yes | Yes | -27.28 | 0.1 | Below | Agreement holders only |
| 04S13W33K001S | WJ-9 | Watson Junction Refining Co. | IDLE | 1500 | Yes | Yes | -12.6 | 0.2 | Below | Anyone |
| 04S13W32Q001S | Old ice plant well | Harbor Cold Storage Co. | MONITORING | 1648 | Yes | Yes | 2.93 | 1 | Cannot say | Anyone |
| 04S13W28N001S | Cooling well | Harbor Cold Storage Co. | IDLE | 1701 | Yes | Yes | 1.21 | 0.3 | Below | Anyone |
| 05S13W04D001S | WJ-2 | Watson Junction Refining Co. | IDLE | 2050 | Yes | Yes | -14.9 | 0.2 | Below | Anyone |
| 04S13W32B001S | MW-1 | Wilmington Salvage &amp; Scrap | MONITORING | 2175 | Yes | Yes | 4.31 | 7 | Cannot say | Anyone |
| 04S13W32L001S | Deep well | Harbor Cold Storage Co. | IDLE | 2249 | Yes | Yes | -38.68 | 2 | Below | Anyone |
| 04S13W33B001S | Wash rack | Wilmington Salvage &amp; Scrap | ABANDONED | 2301 | Yes | No |   |   |   | Anyone |
| 04S13W29Q001S | L-07 | Harbor Plain Municipal Utilities | ACTIVE | 2330 | Yes | Yes | -25.82 | 0.1 | Below | Agreement holders only |
| 04S13W33J001S | L-02 obs | Harbor Plain Municipal Utilities | MONITORING | 2512 | Yes | Yes | -6.19 | 0.3 | Below | Anyone |
| 04S13W32F001S | South 2 | Sepulveda Growers Cooperative | ACTIVE | 2791 | No | Yes |   |   |   | Anyone |

**Sheet: Rover stops**

| Rover stops, Tuesday, February 3, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| North to south, so the two DLSA searches come first. Rover on NAD83 Zone 5 and NAVD88 with the geoid model loaded; shoot a CB-1 mark at the start and end of the day. |   |   |   |   |   |   |   |   |   |   |   |   |
| STOP | WELL\_ID | OWNER\_WELL | FOR | E\_FT | N\_FT | LAT | LON | POS\_CLASS | DO | SETTLES | IF NOT FOUND OR NOT DONE | ACCESS |
| 1 | 04S13W03M001S | Yard well | DLSA site DL-6 | 6491681 | 1767338 | 33.8485 | -118.231 | 3 | Find the casing. Allow an hour. Shoot it, or record the search area if not found. | More than 500 ft from the R2 boundary: DL-6 is clear. Inside: not clear until destroyed. | DL-6 stays not clear. | Former Union Packing yard. Get the owner's permission first. Bring a magnetic locator. |
| 2 | 04S13W16K001S | Field well | DLSA site DL-3 | 6488361 | 1757325 | 33.821 | -118.241 | 4 | Search the strip of tract 16K within 500 ft of the site first (it lies west of DL-3), then the card point. Allow an hour. | More than 500 ft from the boundary: DL-3 is clear. Inside: not clear until destroyed. | DL-3 stays unconfirmed. | Covered or buried casing likely; no pump since 1951. Bring the locator. |
| 3 | 04S13W32B001S | MW-1 | Cerritos question | 6482729 | 1744338 | 33.7853 | -118.26 | 2 | Shoot the reference point and the ground. Tape the stickup. Take a water level. | Replaces a quad-contour elevation good to 7 ft. Says whether October water was above or below sea level. | Stays cannot say. | Wilmington Salvage. Dogs in the yard (log, September 21, 2023). Call ahead. |
| 4 | 04S13W32Q001S | Old ice plant well | Cerritos question | 6483003 | 1740605 | 33.775 | -118.259 | 2 | Shoot the sounding tube lip and the ground. Tape the stickup. Take a water level. | Replaces a 1946 elevation corrected for about 3 ft of settlement. Says above or below, and puts the monthly record since 1946 on a sound footing. | Stays cannot say. | Harbor Cold escort was 45 minutes late on September 20, 2023. Fix a time. |
| 5 | 04S13W33M001S | CST-5 | Cerritos question | 6,485,130.58 | 1,740,877.49 | 33.7758 | -118.252 | 1 | Shoot the new reference point and the new pad. | Confirms that CST-5 stands below sea level. The present figure rests on a taped 0.35 ft stickup. | Present figure stands, +/- 0.3 ft. | Terminal safety briefing takes an hour (log, June 11, 2025). One briefing covers stops 5 and 6. |
| 6 | 04S13W33P001S | CST-6 | Cerritos question | 6,486,511.57 | 1,740,687.04 | 33.7753 | -118.247 | 1 | Shoot the new reference point and the new pad. | Turns the October 13.84 ft reading into an elevation. Says above or below. | Stays cannot say unless the contractor has an as-built height. | Same briefing as stop 5. Ask for the contractor's as-built sheet. |

**Sheet: Adjustments**

| Corrections applied, and the checks on them |   |   |   |
|---|---|---|---|
| CORRECTION | WHERE | FIGURE | DECISION |
| Zone 7 to Zone 5 | CARSON 3 | Easting miss -0.03 ft, northing miss -0.01 ft | D-01 |
| Zone 7 to Zone 5 | BIXBY 2 | Easting miss -0.03 ft, northing miss -0.00 ft | D-01 |
| Zone 7 to Zone 5 | DEL AMO | Easting miss 0.03 ft, northing miss 0.05 ft | D-01 |
| Zone 7 to Zone 5 | LOMITA | Easting miss 0.00 ft, northing miss -0.05 ft | D-01 |
| Zone 7 to Zone 5 | ALAMEDA RR | Easting miss 0.02 ft, northing miss -0.04 ft | D-01 |
| Zone 7 to Zone 5 | PCH 14 | Easting miss 0.01 ft, northing miss -0.01 ft | D-01 |
| Zone 7 to Zone 5 | SLIP 5 | Easting miss 0.03 ft, northing miss 0.04 ft | D-01 |
| Zone 7 to Zone 5 | ANAHEIM 7 | Easting miss -0.03 ft, northing miss 0.03 ft | D-01 |
| Zone 7 to Zone 5 | Formula | E5 = 1.00004787 dE - (-0.00330191) dN + 6488287.999; N5 = -0.00330191 dE + 1.00004787 dN + 1752621.599; dE = E7 - 4214850.966, dN = N7 - 4042571.171 | D-01 |
| Geoid height, 2015 | CARSON 3 | From CB-1 -117.66 ft, fitted surface -117.66 ft | D-02 |
| Geoid height, 2015 | BIXBY 2 | From CB-1 -117.94 ft, fitted surface -117.94 ft | D-02 |
| Geoid height, 2015 | DEL AMO | From CB-1 -117.50 ft, fitted surface -117.50 ft | D-02 |
| Geoid height, 2015 | LOMITA | From CB-1 -117.80 ft, fitted surface -117.80 ft | D-02 |
| Geoid height, 2015 | ALAMEDA RR | From CB-1 -117.77 ft, fitted surface -117.77 ft | D-02 |
| Geoid height, 2015 | PCH 14 | From CB-1 -117.95 ft, fitted surface -117.95 ft | D-02 |
| Geoid height, 2015 | SLIP 5 | From CB-1 -118.11 ft, fitted surface -118.11 ft | D-02 |
| Geoid height, 2015 | ANAHEIM 7 | From CB-1 -118.08 ft, fitted surface -118.08 ft | D-02 |
| Day 3 height | 04S13W13F001S | RP as tabled -87.63, less geoid -117.82 = 30.19 ft NAVD88 | D-02 |
| Day 3 height | 04S13W26H001S | RP as tabled -101.69, less geoid -118.06 = 16.37 ft NAVD88 | D-02 |
| Day 3 height | 04S13W33F001S | RP as tabled -95.93, less geoid -118.07 = 22.14 ft NAVD88 | D-02 |
| Day 3 height | 04S13W33K001S | RP as tabled -98.13, less geoid -118.11 = 19.98 ft NAVD88 | D-02 |
| Day 3 height | 05S13W04D001S | RP as tabled -103.82, less geoid -118.14 = 14.32 ft NAVD88 | D-02 |
| GPS check shot | 2023-05-16, unit A | BIXBY 2: 2.9 ft east, 2.0 ft north of the mark. No correction | D-03 |
| GPS check shot | 2023-09-20, unit A | CARSON 3: -3.3 ft east, 1.2 ft north of the mark. No correction | D-03 |
| GPS check shot | 2023-09-21, unit A | BIXBY 2: 3.2 ft east, 1.8 ft north of the mark. No correction | D-03 |
| GPS check shot | 2024-03-11, unit B | BIXBY 2: 274.2 ft east, -6.6 ft north of the mark. Removed from that day's visits | D-03 |
| GPS check shot | 2024-03-12, unit B | CARSON 3: 272.3 ft east, -2.9 ft north of the mark. Removed from that day's visits | D-03 |
| GPS check shot | 2024-03-13, unit B | CARSON 3: 272.2 ft east, -2.4 ft north of the mark. Removed from that day's visits | D-03 |
| GPS check shot | 2024-03-14, unit B | BIXBY 2: 275.0 ft east, -6.2 ft north of the mark. Removed from that day's visits | D-03 |
| GPS check shot | 2024-03-27, unit B | CARSON 3: 1.5 ft east, 1.5 ft north of the mark. No correction | D-03 |
| GPS check shot | 2024-07-18, unit A | CARSON 3: -1.7 ft east, 2.2 ft north of the mark. No correction | D-03 |
| GPS check shot | 2024-10-08, unit A | CARSON 3: -0.9 ft east, 1.5 ft north of the mark. No correction | D-03 |
| GPS check shot | 2025-02-19, unit A | BIXBY 2: 3.6 ft east, 0.8 ft north of the mark. No correction | D-03 |
| GPS check shot | 2025-02-20, unit B | BIXBY 2: -2.9 ft east, -0.9 ft north of the mark. No correction | D-03 |
| GPS check shot | 2025-06-11, unit A | CARSON 3: 1.1 ft east, -1.2 ft north of the mark. No correction | D-03 |
| 1929 datum to NAVD88 | CARSON 3 | 2.53 ft (1978 levelling to 2015) | D-07 |
| 1929 datum to NAVD88 | BIXBY 2 | 2.54 ft (1978 levelling to 2015) | D-07 |
| 1929 datum to NAVD88 | DEL AMO | 2.58 ft (1978 levelling to 2015) | D-07 |
| 1929 datum to NAVD88 | LOMITA | 2.49 ft (1978 levelling to 2015) | D-07 |
| 1929 datum to NAVD88 | ALAMEDA RR | 2.56 ft (1978 levelling to 2015) | D-07 |
| 1929 datum to NAVD88 | PCH 14 | 2.51 ft (1978 levelling to 2015) | D-07 |
| 1929 datum to NAVD88 | SLIP 5 | 2.49 ft (1978 levelling to 2015) | D-07 |
| 1929 datum to NAVD88 | ANAHEIM 7 | 2.50 ft (1978 levelling to 2015) | D-07 |
| Settlement 1946 to 1978 | CARSON 3 | Levelled 0.00 ft, model 0.00 ft | D-07 |
| Settlement 1946 to 1978 | BIXBY 2 | Levelled 0.45 ft, model 0.45 ft | D-07 |
| Settlement 1946 to 1978 | DEL AMO | Levelled 0.00 ft, model 0.00 ft | D-07 |
| Settlement 1946 to 1978 | LOMITA | Levelled -0.01 ft, model 0.01 ft | D-07 |
| Settlement 1946 to 1978 | ALAMEDA RR | Levelled 0.00 ft, model 0.00 ft | D-07 |
| Settlement 1946 to 1978 | PCH 14 | Levelled 0.93 ft, model 0.93 ft | D-07 |
| Settlement 1946 to 1978 | SLIP 5 | Levelled 2.20 ft, model 2.20 ft | D-07 |
| Settlement 1946 to 1978 | ANAHEIM 7 | Levelled 7.29 ft, model 7.29 ft | D-07 |
| Settlement 1946 to 1978 | Formula | 9.16 ft at center E 6489767, N 1739962, falling off as a Gaussian with radius 4705 ft. Share still to come: all in 1946, 58% in 1955, 1% in 1969, none from 1978 | D-07 |

## HPWUA\_wells.gpkg

[Open the file](output/HPWUA_wells.gpkg) · map data, 92 KB

**Table: wells** (115 rows)

| fid | geom | WELL\_ID | ALT\_IDS | OWNER | OWNER\_WELL | STATUS | YEAR | DEPTH | CASING\_IN | PERF\_TOP | PERF\_BOT | AQUIFER | E\_FT | N\_FT | POS\_SRC |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | 04S13W01H001S |   | Sepulveda Growers Cooperative | Block 9 (old) | ABANDONED | 1931 | 204 | 10 | 120 | 190 | Gage | 6,505,115.00 | 1,768,922.00 | Card 112, scaled from parcel map, NAD27 Zone 7 converted on the CB-1 marks |
| 2 | (binary) | 04S13W01H002S |   | Sepulveda Growers Cooperative | Block 9 | ACTIVE | 2002 | 234 | 16 |   |   |   | 6,505,082.46 | 1,768,942.92 | 2019 survey point 205, RTK GNSS |
| 3 | (binary) | 04S13W02F001S |   | Watson Land &amp; Cattle Co. | House well | DESTROYED | 1958 | 206 | 12 | 95 | 190 | Gage | 6,497,986.00 | 1,768,644.00 | Card 157, scaled from USGS quad, NAD27 Zone 7 converted on the CB-1 marks |
| 4 | (binary) | 04S13W02H001S |   | Bixby Slough Mutual Water Co. | Well 5 | ACTIVE | 1952 | 340 | 12 | 258 | 328 | Lynwood | 6,499,762.60 | 1,769,009.52 | 2019 survey point 204, RTK GNSS |
| 5 | (binary) | 04S13W03G001S |   | HPWUA | MW-5A | MONITORING | 1999 | 122 |   | 84 | 104 | Gaspur | 6,493,929.32 | 1,769,548.68 | 2019 survey point 201, RTK GNSS |
| 6 | (binary) | 04S13W03G002S |   | HPWUA | MW-5B | MONITORING | 1999 | 200 |   | 166 | 186 | Gage | 6,493,929.33 | 1,769,548.69 | 2019 survey point 202, RTK GNSS |
| 7 | (binary) | 04S13W03G003S |   | HPWUA | MW-5C | MONITORING | 1999 | 352 |   | 320 | 340 | Lynwood | 6,493,929.37 | 1,769,548.69 | 2019 survey point 203, RTK GNSS |
| 8 | (binary) | 04S13W03M001S |   | Union Packing Co. | Yard well | ABANDONED | 1944 | 234 | 10 | 140 | 222 | Gage | 6,491,681.00 | 1,767,338.00 | Card 170, scaled from USGS quad, NAD27 Zone 7 converted on the CB-1 marks |
| 9 | (binary) | 04S13W03Q001S |   | Dominguez Hills Golf | No. 2 | ACTIVE | 1981 | 402 | 12 | 290 | 390 | Lynwood | 6,493,079.00 | 1,767,043.00 | Visit V002, 2023-05-16, GPS unit A |
| 10 | (binary) | 04S13W04C001S |   | Sunny Acres Dairy | No. 1 | ABANDONED | 1937 | 246 | 12 | 131 | 226 | Gage | 6,487,082.00 | 1,770,567.00 | Card 150, tract only, NAD27 Zone 7 converted on the CB-1 marks |
| 11 | (binary) | 04S13W04G001S |   | Pacific Creosoting Co. | House well | ABANDONED | 1920 | 410 | 12 | 338 | 388 | Lynwood | 6,488,764.00 | 1,769,716.00 | Card 125, method not recorded, NAD27 Zone 7 converted on the CB-1 marks |
| 12 | (binary) | 04S13W04H001S |   | Rancho Seco Nursery | House well | ABANDONED | 1924 | 340 | 12 | 261 | 326 | Lynwood | 6,489,718.00 | 1,769,236.00 | Card 109, method not recorded, NAD27 Zone 7 converted on the CB-1 marks |
| 13 | (binary) | 04S13W04K001S |   | HPWUA | MW-1A | MONITORING | 1997 | 142 |   | 106 | 126 | Gaspur | 6,487,987.13 | 1,768,111.67 | 2019 survey point 206, RTK GNSS |
| 14 | (binary) | 04S13W04K002S |   | HPWUA | MW-1B | MONITORING | 1997 | 220 |   | 190 | 210 | Gage | 6,487,987.17 | 1,768,111.67 | 2019 survey point 207, RTK GNSS |
| 15 | (binary) | 04S13W04K003S |   | HPWUA | MW-1C | MONITORING | 1997 | 370 |   | 330 | 350 | Lynwood | 6,487,987.19 | 1,768,111.65 | 2019 survey point 208, RTK GNSS |

… (100 more rows and more columns in the original file)

## Letter\_Cerritos\_Slip\_groundwater.docx

[Open the file](output/Letter_Cerritos_Slip_groundwater.docx) · Word document, 40 KB

**Harbor Plain Water Users Association**

January 21, 2026

Beatriz Esposito, Environmental Manager

Cerritos Slip Terminals LLC

By email: besposito@cerritosslip.com

**Groundwater levels within half a mile of the terminal, fall 2025**

Dear Beatriz:

**Budget for chloride sampling at 12 wells, and hold money for 3 more.** Eighteen wells within half a mile of your property line have a fall 2025 water level. Twelve stand below sea level, three stand above it, and three we cannot call yet. The table on the next page gives all eighteen.

**Sea level is not zero on NAVD88.** Around the harbor, mean sea level is about 2.6 feet NAVD88. A well reading plus 1.3 feet is therefore below sea level. Four of the twelve read between zero and 2.6: your CST-1, CST-2 and CST-5, and Harbor Cold’s cooling well. Please use the last two columns of the table, not the plus or minus sign.

**The three we cannot call:**

- **CST-6 (yours).** Your contractor cut the casing down in June 2025. The October depth was measured from the new top, and we have no height for that top. In April, before the work, the water stood about half a foot above sea level.

- **Harbor Cold, old ice plant well.** The water works out at 2.9 feet, very close to sea level. The elevation dates from 1946 and the ground has settled about 3 feet since, so it could be off by a foot.

- **Wilmington Salvage, MW-1.** The ground elevation was read off a map and could be off by 7 feet.

Our crew will survey all three on Tuesday, February 3, and I will send you the answers by Friday, February 6. **If your contractor measured the finished casing heights at CST-5 and CST-6, send them to me now.** That would settle CST-6 before your budget meeting. Please also arrange entry and the safety briefing that day for Kimberly Alvarado’s crew.

**Who owns the twelve.** Three are yours. The other nine belong to Harbor Cold (2), Watson Junction Refining (2), Harbor Plain Municipal Utilities (2), Bixby Slough Mutual Water Co. (1) and us (2). You will need each owner’s permission to sample.

**Two locations are withheld.** Bixby Slough’s Well 11 and Harbor Plain Municipal’s L-07 are active public supply wells. We give their positions only to holders of a signed data sharing agreement, and membership in the Association is not one. The table gives their levels in full and their location by section. Write to me if you want to start an agreement.

Sincerely,

Susan Sorensen

GIS and Records Manager

Harbor Plain Water Users Association

**Wells within half a mile of Cerritos Slip Terminals with a fall 2025 static water level**

Levels were measured October 13 to 28, 2025, with pumps off. Elevations are feet NAVD88. Sea level is taken as 2.6 feet NAVD88. Latitude and longitude are NAD83.

| **Well**                               | **State well number** | **Owner**                        | **Aquifer**                | **Latitude**          | **Longitude** | **Position good to, ft** | **Read, 2025** | **Water elev., ft** | **Good to, ft** | **From sea level, ft** | **Sample in 2026?** |
|----------------------------------------|-----------------------|----------------------------------|----------------------------|-----------------------|---------------|--------------------------|----------------|---------------------|-----------------|------------------------|---------------------|
| **Below sea level: 12 wells**          |                       |                                  |                            |                       |               |                          |                |                     |                 |                        |                     |
| **CST-1**                              | 04S13W32A001S         | Cerritos Slip Terminals LLC      | Gaspur                     | 33.783579             | -118.253074   | 3                        | Oct 13         | 1.3                 | 0.1             | 1.3 below              | Sample              |
| **CST-2**                              | 04S13W33E001S         | Cerritos Slip Terminals LLC      | Gage                       | 33.782853             | -118.249250   | 3                        | Oct 14         | 1.9                 | 0.1             | 0.7 below              | Sample              |
| **CST-5**                              | 04S13W33M001S         | Cerritos Slip Terminals LLC      | Gage                       | 33.775776             | -118.251836   | 3                        | Oct 16         | 1.5                 | 0.3             | 1.1 below              | Sample              |
| **MW-7B**                              | 04S13W33D002S         | HPWUA (us)                       | Gage                       | 33.785127             | -118.250538   | 3                        | Oct 14         | -8.7                | 0.1             | 11.3 below             | Sample              |
| **MW-7C**                              | 04S13W33D003S         | HPWUA (us)                       | Silverado                  | 33.785128             | -118.250538   | 3                        | Oct 17         | -31.2               | 0.1             | 33.8 below             | Sample              |
| **Cooling well**                       | 04S13W28N001S         | Harbor Cold Storage Co.          | Gage                       | 33.78694              | -118.25204    | 25                       | Oct 16         | 1.2                 | 0.3             | 1.4 below              | Sample              |
| **Deep well**                          | 04S13W32L001S         | Harbor Cold Storage Co.          | Silverado                  | 33.77734              | -118.26189    | 25                       | Oct 14         | -38.7               | 2               | 41.3 below             | Sample              |
| **WJ-9**                               | 04S13W33K001S         | Watson Junction Refining Co.     | Lynwood                    | 33.777327             | -118.241957   | 3                        | Oct 13         | -12.6               | 0.2             | 15.2 below             | Sample              |
| **WJ-2**                               | 05S13W04D001S         | Watson Junction Refining Co.     | Gage/Lynwood               | 33.772020             | -118.248832   | 3                        | Oct 15         | -14.9               | 0.2             | 17.5 below             | Sample              |
| **L-07**                               | Number withheld       | Harbor Plain Municipal Utilities | Silverado                  | Section 29, T4S, R13W |               | Section only             | Oct 15         | -25.8               | 0.1             | 28.4 below             | Sample              |
| **L-02 obs**                           | 04S13W33J001S         | Harbor Plain Municipal Utilities | Gage                       | 33.77906              | -118.23825    | 25                       | Oct 13         | -6.2                | 0.3             | 8.8 below              | Sample              |
| **Well 11**                            | Number withheld       | Bixby Slough Mutual Water Co.    | Not on record; 780 ft deep | Section 33, T4S, R13W |               | Section only             | Oct 28         | -27.3               | 0.1             | 29.9 below             | Sample              |
| **Cannot say until surveyed: 3 wells** |                       |                                  |                            |                       |               |                          |                |                     |                 |                        |                     |
| **CST-6**                              | 04S13W33P001S         | Cerritos Slip Terminals LLC      | Gaspur                     | 33.775262             | -118.247290   | 3                        | Oct 16         | Not known           |                 | Cannot say             | Hold                |
| **Old ice plant well**                 | 04S13W32Q001S         | Harbor Cold Storage Co.          | Gage                       | 33.77501              | -118.25883    | 25                       | Oct 17         | 2.9                 | 1               | Cannot say             | Hold                |
| **MW-1**                               | 04S13W32B001S         | Wilmington Salvage & Scrap       | Gaspur                     | 33.78527              | -118.25977    | 25                       | Oct 17         | 4.3                 | 7               | Cannot say             | Hold                |
| **Above sea level: 3 wells**           |                       |                                  |                            |                       |               |                          |                |                     |                 |                        |                     |
| **CST-3**                              | 04S13W32G001S         | Cerritos Slip Terminals LLC      | Gaspur                     | 33.781659             | -118.258417   | 3                        | Oct 15         | 4.1                 | 0.1             | 1.5 above              | No                  |
| **CST-4**                              | 04S13W33F001S         | Cerritos Slip Terminals LLC      | Gaspur                     | 33.781407             | -118.243899   | 3                        | Oct 17         | 3.7                 | 0.2             | 1.1 above              | No                  |
| **MW-7A**                              | 04S13W33D001S         | HPWUA (us)                       | Gaspur                     | 33.785127             | -118.250538   | 3                        | Oct 17         | 3.5                 | 0.1             | 0.9 above              | No                  |

Every well shown as below or above sea level comes out the same on our April 2025 reading. CST-5 uses the height of its rebuilt casing, taped by our crew in July 2024. The Gaspur is the shallowest aquifer, then the Gage, Lynwood and Silverado. WJ-2 is open to two. L-07’s aquifer is inferred from its depth. Well 11 was pumping on October 14, so we used the October 28 reading, two days after it was shut off.

## Letter\_DLSA\_drywell\_sites.docx

[Open the file](output/Letter_DLSA_drywell_sites.docx) · Word document, 39 KB

**Harbor Plain Water Users Association**

January 21, 2026

Danielle Lewis, PE, Program Engineer

Dominguez Lateral Stormwater Authority

By email: dlewis@dominguezlateral.org

**Wells within 500 feet of drywell sites DL-1 to DL-6 (agreement DSA-24-07)**

Dear Danielle:

**DL-2 and DL-5 are clear. The other four are not clear today, so you have two sites, not three.** DL-3 and DL-6 could still become clear. Our crew will look for the well in question at each on Tuesday, February 3, and I will send you the result by Friday, February 6, before your packet closes on February 12.

| **Site** | **Answer**    | **Why**                                                                                                                                                                                                                                                                     |
|----------|---------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **DL-1** | Not clear     | Well 04S13W05G001S is about 333 feet from the boundary and has not been destroyed. The 2009 destruction permit expired without a final inspection. In March 2024 our crew found the casing with a plate welded over it. The second well in that yard was destroyed in 1998. |
| **DL-2** | Clear         | The one well inside 500 feet was destroyed in 2003. The nearest well still in place is about 661 feet away.                                                                                                                                                                 |
| **DL-3** | Not confirmed | No well plots inside 500 feet. But a 1926 well, 04S13W16K001S, plots 692 feet away, and our card does not say how it was located. It could be much closer. We have no record that it was destroyed.                                                                         |
| **DL-4** | Not clear     | Well 04S13W19G001S is about 291 feet away: an open 12-inch casing, seen in February 2025. The owner told us it was destroyed in 2017. The county permit describes the other well on that lot, 04S13W19G003S.                                                                |
| **DL-5** | Clear         | The three casings inside 500 feet were destroyed together in 2022. The nearest well still in place is 561 feet away by survey.                                                                                                                                              |
| **DL-6** | Not clear     | Well 04S13W03M001S, unused since 1968, plots 478 feet away. That position is good only to 100 feet, so it could be inside or outside. We have no record that it was destroyed.                                                                                              |

**What the February 3 visit can change.** If the crew finds the well at DL-3 or DL-6 and it measures more than 500 feet from your boundary, that site is clear. If it measures inside, or the crew cannot find it, the site stays as it is above. Please do not order a rig for either site until you have my second letter.

**DL-1 and DL-4** can be used only after the well is destroyed under a county permit and the county signs the final inspection.

**What “clear” means.** Every well in our records within 500 feet of your R2 boundary has been destroyed, with a county final inspection. It does not rule out a well that nobody recorded. Have your crew walk each site before drilling, and stop if they find casing.

The table on the next page lists every well inside 500 feet, and the three just outside that bear on an answer.

Sincerely,

Susan Sorensen

GIS and Records Manager

Harbor Plain Water Users Association

**Wells within 500 feet of the drywell site boundaries**

Boundaries: DLSA_drywell_sites_R2.dxf, R2 layer. Distance is from the site boundary. Coordinates are NAD83 California Zone 5, US survey feet. “Good to” is how far the position, and so the distance, could be off.

| **Site**                                                      | **State well number** | **Owner, and owner’s name for the well**  | **Depth, ft** | **Top perf., ft** | **Status**                        | **Easting** | **Northing** | **Distance, ft** | **Good to, ft** |
|---------------------------------------------------------------|-----------------------|-------------------------------------------|---------------|-------------------|-----------------------------------|-------------|--------------|------------------|-----------------|
| **Inside 500 feet**                                           |                       |                                           |               |                   |                                   |             |              |                  |                 |
| **DL-1**                                                      | 04S13W05G002S         | Figueroa Trailer Storage, No. 2           | 410           | 330               | Destroyed 1998, permit WD-98-0211 | 6,482,946   | 1,769,018    | 197              | 25              |
| **DL-1**                                                      | 04S13W05G001S         | Figueroa Trailer Storage, No. 1           | 286           | 180               | Abandoned, not destroyed          | 6,483,598   | 1,769,326    | 333              | 25              |
| **DL-2**                                                      | 04S13W11L001S         | Sepulveda Growers Cooperative, House well | 240           | 150               | Destroyed 2003, permit WD-03-0088 | 6,497,800   | 1,763,016    | 129              | 25              |
| **DL-4**                                                      | 04S13W19G001S         | Lomita Dye Works, Plant well 1            | 640           | 420               | Abandoned, not destroyed          | 6,477,783   | 1,752,943    | 291              | 25              |
| **DL-4**                                                      | 04S13W19G003S         | Lomita Dye Works, Plant well 2            | 310           | 230               | Destroyed 2017, permit WD-17-0302 | 6,477,826   | 1,752,989    | 307              | 25              |
| **DL-5**                                                      | 04S13W24F001S         | HPWUA, MW-4A                              | 110           | 80                | Destroyed 2022, permit WD-22-0129 | 6,502,944   | 1,753,539    | 237              | 3               |
| **DL-5**                                                      | 04S13W24F002S         | HPWUA, MW-4B                              | 220           | 190               | Destroyed 2022, permit WD-22-0129 | 6,502,944   | 1,753,539    | 237              | 3               |
| **DL-5**                                                      | 04S13W24F003S         | HPWUA, MW-4C                              | 370           | 340               | Destroyed 2022, permit WD-22-0129 | 6,502,944   | 1,753,539    | 237              | 3               |
| **DL-6**                                                      | 04S13W03M001S         | Union Packing Co., Yard well              | 234           | 140               | Abandoned, not destroyed          | 6,491,681   | 1,767,338    | 478              | 100             |
| **Outside 500 feet, listed because the answer turns on them** |                       |                                           |               |                   |                                   |             |              |                  |                 |
| **DL-2**                                                      | 04S13W11L002S         | Sepulveda Growers Cooperative, Block 6    | 360           | Not on record     | Active                            | 6,496,957   | 1,762,695    | 661              | 25              |
| **DL-3**                                                      | 04S13W16K001S         | Watson Land & Cattle Co., Field well      | 265           | 160               | Abandoned, not destroyed          | 6,488,361   | 1,757,325    | 692              | Not known       |
| **DL-5**                                                      | 04S13W24G001S         | Green Meadows Memorial Park, GM-2         | 590           | 400               | Active                            | 6,504,007   | 1,753,520    | 561              | 3               |

04S13W19G001S was drilled to 640 feet. Our crew could sound it only to 212 feet in February 2025. No well plots inside 500 feet of DL-3. Coordinates and distances are rounded to the foot.

## Memo\_wells\_and\_replies.docx

[Open the file](output/Memo_wells_and_replies.docx) · Word document, 38 KB

**Memo**

**To:** Susan Sorensen, GIS and Records Manager **From:** GIS Analyst **Date:** January 21, 2026

**Subject:** Wells layer, and the DLSA and Cerritos Slip replies

Both letters are ready to sign after the three checks below. DLSA gets two clear sites, DL-2 and DL-5, and needs three. Cerritos Slip gets 12 wells below sea level, 3 above and 3 we cannot call. The layer holds 115 wells, one record each.

##### What I am sure of

- DL-1 and DL-4 each have an undestroyed well inside 500 feet. The 5G1 permit expired unused. The 2017 Lomita permit fits Plant well 2, not Plant well 1, which the owner believes is gone.

- DL-2 and DL-5 are clear on every record we hold. Two wells in use looked too close until I corrected them: GPS unit B ran 274 feet east from March 11 to 14, 2024, and the GM-2 card is 96 feet off the survey.

- The 12 wells below sea level and the 3 above come out the same on the April and October readings.

##### What I am not sure of

- DL-3 and DL-6. Each has an old well with no destruction record and a position too poor to rule it in or out.

- CST-6, the old ice plant well and Wilmington MW-1. Their elevations are missing or too rough.

- Whether we hold every well. Cards 142 to 144 are missing from the typed index, and no source records the well our crew called L-02.

- 22 old wells are marked ABANDONED only because nothing shows them in use or destroyed. Our county permits start in 1988.

##### Before you sign

- **Pull cards 142 to 144 from the steel cabinet.** If one is a well within 500 feet of DL-2 or DL-5, the DLSA letter is wrong. Pull 132 and 171 too; I think two digits are swapped on each (neither affects a letter).

- **Check the sea level figure, 2.6 feet NAVD88.** It is NOAA’s for the Los Angeles tide station (9410660), quoted from general knowledge because our files have none. Our control sheet supports it to about 0.1 foot. Using zero instead would put four wells on the wrong side.

- **Ask Harbor Plain Municipal whether L-02 is in service.** The Cerritos table gives coordinates for L-02 obs, which our crew found in the “L-02 yard”. If L-02 is an active supply well, take those coordinates out.

##### What else you should know

- Cerritos Slip has no data sharing agreement, so Well 11 and L-07 are shown by section only. Their being in the table still tells her they are within half a mile. I saw no way to answer her without that.

- Both letters promise results by Friday, February 6. The Cerritos budget date, January 23, falls before the survey.

- Lomita Plant well 1 is an open casing under a loose plate, and its owner is dissolving. The county should be told.

- The layer and the workbook show public supply well positions. Keep both inside the Association.

##### Kimberly’s six stops, Tuesday, February 3

|       | **Well**                             | **What the stop settles**                                                                         |
|-------|--------------------------------------|---------------------------------------------------------------------------------------------------|
| **1** | 3M1, Union Packing yard well         | **DL-6.** Found more than 500 ft from the boundary: clear. Inside, or not found: stays not clear. |
| **2** | 16K1, Watson field well              | **DL-3.** Same test. Search the strip just west of the site first, then the card point.           |
| **3** | 32B1, Wilmington Salvage MW-1        | Above or below sea level. Replaces an elevation read off a map.                                   |
| **4** | 32Q1, Harbor Cold old ice plant well | Above or below sea level. Replaces a 1946 elevation; the ground has settled about 3 ft.           |
| **5** | 33M1, CST-5                          | Confirms below sea level. The present figure rests on a taped casing height.                      |
| **6** | 33P1, CST-6                          | Above or below sea level. Gives the cut-down casing a height, so October’s reading can be used.   |

This runs north to south, with the two DLSA searches first because they have the February 12 deadline. Allow an hour for each search. Book the yard owners, the Harbor Cold escort and the terminal’s one-hour briefing now. All six are in 4S/13W; coordinates are on the workbook’s Rover stops sheet.
