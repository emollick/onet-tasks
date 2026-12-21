# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## L20\_class\_HCA\_MCA\_2026.geojson

[Open the file](output/L20_class_HCA_MCA_2026.geojson) · map data, 17 KB

```
{
"type": "FeatureCollection",
"name": "L20_class_HCA_MCA_2026",
"crs": {"type": "name", "properties": {"name": "urn:ogc:def:crs:EPSG::3438"}},
"features": [
{"type": "Feature", "properties": {"SEG_ID": "CL-1", "LAYER": "CLASS", "CLASS": 1, "FROM_STA": "0+00", "TO_STA": "66+76", "PIPE_FT": 6676, "REASON": "Fewer than 11 buildings in any mile", "CHANGE": "No change (2023 CL-1)", "PIPE": "P-01", "PIPE_CHECK": "GOOD", "DUE_DATE": null, "DATA_DATE": "2026-10-01"}, "geometry": {"type": "LineString", "coordinates": [[281240.0, 300870.0], [283284.77, 300205.61], [284904.82, 299232.19], [287015.11, 298292.63], [287337.1, 298241.63]]}},
{"type": "Feature", "properties": {"SEG_ID": "CL-2", "LAYER": "CLASS", "CLASS": 2, "FROM_STA": "66+76", "TO_STA": "148+99", "PIPE_FT": 8223, "REASON": "Class 2 cluster: 26 buildings, 178 Snake Hill Rd to 276 Harmony Hill Rd", "CHANGE": "No change (2023 CL-2)", "PIPE": "P-01, P-02", "PIPE_CHECK": "GOOD", "DUE_DATE": null, "DATA_DATE": "2026-10-01"}, "geometry": {"type": "LineString", "coordinates": [[287337.1, 298241.63], [288713.93, 298023.56], [290151.66, 297500.27], [292255.11, 295972.03], [293502.51, 295336.44], [294706.93, 294849.82]]}},
{"type": "Feature", "properties": {"SEG_ID": "CL-3", "LAYER": "CLASS", "CLASS": 1, "FROM_STA": "148+99", "TO_STA": "159+77", "PIPE_FT": 1078, "REASON": "No buildings within 660 ft", "CHANGE": "No change (2023 CL-3)", "PIPE": "P-02, P-03", "PIPE_CHECK": "GOOD", "DUE_DATE": null, "DATA_DATE": "2026-10-01"}, "geometry": {"type": "LineString", "coordinates": [[294706.93, 294849.82], [294707.85, 294849.45], [295294.22, 294681.32], [295717.47, 294483.95]]}},
{"type": "Feature", "properties": {"SEG_ID": "CL-4", "LAYER": "CLASS", "CLASS": 3, "FROM_STA": "159+77", "TO_STA": "169+67", "PIPE_FT": 990, "REASON": "Camp Waterman field and beach (OA-02), 116 ft from the pipe. 86 to 96 people, 5 days a week for exactly 10 weeks in 2026 (July 3 closure spoils one of the 11). Pipe within 300 ft only, no extension.", "CHANGE": "Was Class 1", "PIPE": "P-03", "PIPE_CHECK": "GOOD ON TEST, file confirmation", "DUE_DATE": "2028-08-28", "DATA_DATE": "2026-10-01"}, "geometry": {"type": "LineString", "coordinates": [[295717.47, 294483.95], [296227.72, 294246.02], [296585.83, 294013.46]]}},
{"type": "Feature", "properties": {"SEG_ID": "CL-5", "LAYER": "CLASS", "CLASS": 1, "FROM_STA": "169+67", "TO_STA": "187+15", "PIPE_FT": 1403, "REASON": "No buildings within 660 ft", "CHANGE": "No change (2023 CL-3)", "PIPE": "P-03, P-04", "PIPE_CHECK": "GOOD", "DUE_DATE": null, "DATA_DATE": "2026-10-01"}, "geometry": {"type": "LineString", "coordinates": [[296585.83, 294013.46], [296730.92, 293919.24], [297826.86, 293360.83]]}},
{"type": "Feature", "properties": {"SEG_ID": "CL-6", "LAYER": "CLASS", "CLASS": 2, "FROM_STA": "187+15", "TO_STA": "226+48", "PIPE_FT": 3933, "REASON": "Class 2 cluster: 11 buildings, 180 to 398 Absalona Hill Rd. The 11th is the garage apartment at 296 Absalona Hill Rd, Unit B, CO 8/22/2025.", "CHANGE": "Was Class 1", "PIPE": "P-04", "PIPE_CHECK": "GOOD ON TEST, file confirmation", "DUE_DATE": "2027-08-22", "DATA_DATE": "2026-10-01"}, "geometry": {"type": "LineString", "coordinates": [[297826.86, 293360.83], [298414.93, 293061.19], [300704.82, 292490.26], [301503.35, 292047.63]]}},
{"type": "Feature", "properties": {"SEG_ID": "CL-7", "LAYER": "CLASS", "CLASS": 1, "FROM_STA": "226+48", "TO_STA": "267+55", "PIPE_FT": 4107, "REASON": "No buildings within 660 ft", "CHANGE": "No change (2023 CL-3)", "PIPE": "P-04", "PIPE_CHECK": "GOOD", "DUE_DATE": null, "DATA_DATE": "2026-10-01"}, "geometry": {"type": "LineString", "coordinates": [[301503.35, 292047.63], [302900.12, 291273.39], [304633.74, 289918.93], [304902.21, 289763.93]]}},
{"type": "Feature", "properties": {"SEG_ID": "CL-8", "LAYER": "CLASS", "CLASS": 3, "FROM_STA": "267+55", "TO_STA": "328+76", "PIPE_FT": 6121, "REASON": "Class 3 cluster: 59 buildings, 292 to 193 Farnum Pike, including 20 units at Mill Pond Village", "CHANGE": "Was Class 2", "PIPE": "P-04, P-05, P-06", "PIPE_CHECK": "NOT GOOD: P-04 267+55 to 282+45 and P-06 307+45 to 328+76", "DUE_DATE": "2027-01-28", "DATA_DATE": "2026-10-01"}, "geometry": {"type": "LineString", "coordinates": [[304902.21, 289763.93], [306192.59, 289018.93], [307270.57, 288538.98], [308518.66, 288109.23], [310350.77, 287135.08], [310395.5, 287101.38]]}},
{"type": "Feature", "properties": {"SEG_ID": "CL-9", "LAYER": "CLASS", "CLASS": 2, "FROM_STA": "328+76", "TO_STA": "365+83", "PIPE_FT": 3707, "REASON": "Remainder of the Class 2 cluster that runs 267+55 to 365+83", "CHANGE": "No change (2023 CL-4)", "PIPE": "P-06", "PIPE_CHECK": "GOOD", "DUE_DATE": null, "DATA_DATE": "2026-10-01"}, "geometry": {"type": "LineString", "coordinates": [[310395.5, 287101.38], [311932.07, 285943.48], [313460.02, 285198.25], [313539.39, 285173.98]]}},
{"type": "Feature", "properties": {"SEG_ID": "CL-10", "LAYER": "CLASS", "CLASS": 1, "FROM_STA": "365+83", "TO_STA": "397+92 AH", "PIPE_FT": 3825, "REASON": "No buildings within 660 ft", "CHANGE": "No change in class (2023 CL-5). 2,219 ft of it is 2024 pipe on the new I-295 alignment.", "PIPE": "P-06, P-07, P-08", "PIPE_CHECK": "GOOD", "DUE_DATE": null, "DATA_DATE": "2026-10-01"}, "geometry": {"type": "LineString", "coordinates": [[313539.39, 285173.98], [314894.48, 284759.7], [315259.55, 284963.89], [315542.15, 285137.79], [316220.33, 284849.92], [316309.3, 284485.65], [316368.78, 284133.89], [316537.54, 284047.9]]}},
{"type": "Feature", "properties": {"SEG_ID": "CL-11", "LAYER": "CLASS", "CLASS": 2, "FROM_STA": "397+92 AH", "TO_STA": "489+35", "PIPE_FT": 9143, "REASON": "Class 2 cluster, Log Rd / Burlingame Rd / Deer Run. Two more occupied homes make it Class 3 (see Watch list).", "CHANGE": "No change (2023 CL-6)", "PIPE": "P-08, P-09", "PIPE_CHECK": "GOOD", "DUE_DATE": null, "DATA_DATE": "2026-10-01"}, "geometry": {"type": "LineString", "coordinates": [[316537.54, 284047.9], [317907.01, 283350.12], [320176.26, 282568.76], [321957.16, 281455.93], [323795.67, 279913.24], [324380.97, 279518.45]]}},
{"type": "Feature", "properties": {"SEG_ID": "CL-12", "LAYER": "CLASS", "CLASS": 3, "FROM_STA": "489+35", "TO_STA": "533+15", "PIPE_FT": 4380, "REASON": "Class 3 cluster: 54 buildings, including 48 at Pine Hollow", "CHANGE": "Was Class 2", "PIPE": "P-09, P-10, P-11", "PIPE_CHECK": "NOT GOOD: P-10 506+29 to 510+09. P-09, P-11 file confirmation", "DUE_DATE": "2027-06-11", "DATA_DATE": "2026-10-01"}, "geometry": {"type": "LineString", "coordinates": [[324380.97, 279518.45], [325785.36, 278571.18], [326100.39, 278358.68], [328184.9, 277386.66], [328189.76, 277383.13]]}},
{"type": "Feature", "properties": {"SEG_ID": "CL-13", "LAYER": "CLASS", "CLASS": 2, "FROM_STA": "533+15", "TO_STA": "552+49", "PIPE_FT": 1934, "REASON": "No buildings within 660 ft, but inside the Class 2 cluster that runs from 397+92 AH to the end of the line", "CHANGE": "No change (2023 CL-6)", "PIPE": "P-11, P-12", "PIPE_CHECK": "GOOD", "DUE_DATE": null, "DATA_DATE": "2026-10-01"}, "geometry": {"type": "LineString", "coordinates": [[328189.76, 277383.13], [329754.39, 276246.35]]}},
{"type": "Feature", "properties": {"SEG_ID": "CL-14", "LAYER": "CLASS", "CLASS": 3, "FROM_STA": "552+49", "TO_STA": "657+29", "PIPE_FT": 10480, "REASON": "Class 3 cluster: 365 buildings, 232 Greenville Ave to 542 Hopkins Ave. One 4-story building (hotel) does not make 4-story buildings prevalent, so not Class 4.", "CHANGE": "No change (2023 CL-7)", "PIPE": "P-12", "PIPE_CHECK": "GOOD", "DUE_DATE": null, "DATA_DATE": "2026-10-01"}, "geometry": {"type": "LineString", "coordinates": [[329754.39, 276246.35], [329819.11, 276199.33], [331897.57, 274999.33], [333894.79, 274350.4], [335556.57, 273429.26], [337292.4, 271920.32], [338718.14, 270994.44]]}},
{"type": "Feature", "properties": {"SEG_ID": "H-1", "LAYER": "HCA", "CLASS": null, "FROM_STA": "36+03", "TO_STA": "55+07", "PIPE_FT": 1904, "REASON": "Harvest Moon Farm event field (OA-01)", "CHANGE": "New", "PIPE": "P-01", "PIPE_CHECK": null, "DUE_DATE": null, "DATA_DATE": "2026-10-01"}, "geometry": {"type": "LineString", "coordinates": [[284530.24, 299457.26], [284904.82, 299232.19], [286244.99, 298635.51]]}},
{"type": "Feature", "properties": {"SEG_ID": "H-2", "LAYER": "HCA", "CLASS": null, "FROM_STA": "65+56", "TO_STA": "80+45", "PIPE_FT": 1489, "REASON": "Group home, 178 Snake Hill Rd (ST-20352)", "CHANGE": "New", "PIPE": "P-01", "PIPE_CHECK": null, "DUE_DATE": null, "DATA_DATE": "2026-10-01"}, "geometry": {"type": "LineString", "coordinates": [[287218.57, 298260.4], [288689.24, 298027.47]]}},
{"type": "Feature", "properties": {"SEG_ID": "H-3", "LAYER": "HCA", "CLASS": null, "FROM_STA": "154+25", "TO_STA": "178+65", "PIPE_FT": 2095, "REASON": "Camp Waterman field and waterfront (OA-02)", "CHANGE": "New", "PIPE": "P-03, P-04", "PIPE_CHECK": null, "DUE_DATE": null, "DATA_DATE": "2026-10-01"}, "geometry": {"type": "LineString", "coordinates": [[295212.52, 294704.75], [295294.22, 294681.32], [296227.72, 294246.02], [296730.92, 293919.24], [297069.51, 293746.72]]}},
{"type": "Feature", "properties": {"SEG_ID": "H-4", "LAYER": "HCA", "CLASS": null, "FROM_STA": "292+40", "TO_STA": "303+25", "PIPE_FT": 1085, "REASON": "Mill Pond Village, 20 or more buildings", "CHANGE": "New", "PIPE": "P-05", "PIPE_CHECK": null, "DUE_DATE": null, "DATA_DATE": "2026-10-01"}, "geometry": {"type": "LineString", "coordinates": [[307101.56, 288614.23], [307270.57, 288538.98], [308121.54, 288245.97]]}},
{"type": "Feature", "properties": {"SEG_ID": "H-5", "LAYER": "HCA", "CLASS": null, "FROM_STA": "406+41", "TO_STA": "423+48", "PIPE_FT": 1707, "REASON": "Stillwater Brewing beer garden (OA-04)", "CHANGE": "New", "PIPE": "P-08", "PIPE_CHECK": null, "DUE_DATE": null, "DATA_DATE": "2026-10-01"}, "geometry": {"type": "LineString", "coordinates": [[317294.01, 283662.46], [317907.01, 283350.12], [318870.5, 283018.37]]}},
{"type": "Feature", "properties": {"SEG_ID": "H-6", "LAYER": "HCA", "CLASS": null, "FROM_STA": "586+24", "TO_STA": "597+94", "PIPE_FT": 1170, "REASON": "Greenville Ave hotel (ST-22758)", "CHANGE": "No change (2023 H-2)", "PIPE": "P-12", "PIPE_CHECK": null, "DUE_DATE": null, "DATA_DATE": "2026-10-01"}, "geometry": {"type": "LineString", "coordinates": [[332748.77, 274722.76], [333861.51, 274361.21]]}},
{"type": "Feature", "properties": {"SEG_ID": "H-7", "LAYER": "HCA", "CLASS": null, "FROM_STA": "602+26", "TO_STA": "614+02", "PIPE_FT": 1176, "REASON": "Atwood Gardens, 20 or more buildings", "CHANGE": "No change (2023 H-3)", "PIPE": "P-12", "PIPE_CHECK": null, "DUE_DATE": null, "DATA_DATE": "2026-10-01"}, "geometry": {"type": "LineString", "coordinates": [[334242.02, 274157.93], [335270.57, 273587.79]]}},
{"type": "Feature", "properties": {"SEG_ID": "H-8", "LAYER": "HCA", "CLASS": null, "FROM_STA": "615+53", "TO_STA": "628+05", "PIPE_FT": 1252, "REASON": "Shun Pike warehouse (ST-23656)", "CHANGE": "No change (2023 H-4)", "PIPE": "P-12", "PIPE_CHECK": null, "DUE_DATE": null, "DATA_DATE": "2026-10-01"}, "geometry": {"type": "LineString", "coordinates": [[335402.64, 273514.58], [335556.57, 273429.26], [336368.64, 272723.34]]}},
{"type": "Feature", "properties": {"SEG_ID": "H-9", "LAYER": "HCA", "CLASS": null, "FROM_STA": "635+16", "TO_STA": "643+72", "PIPE_FT": 856, "REASON": "Hopkins Ave preschool (ST-24024)", "CHANGE": "No change (2023 H-5)", "PIPE": "P-12", "PIPE_CHECK": null, "DUE_DATE": null, "DATA_DATE": "2026-10-01"}, "geometry": {"type": "LineString", "coordinates": [[336905.24, 272256.88], [337292.4, 271920.32], [337580.07, 271733.51]]}},

… (the rest is in the original file)
```

## L20\_class\_HCA\_MCA\_study\_2026.xlsx

[Open the file](output/L20_class_HCA_MCA_study_2026.xlsx) · Excel workbook, 120 KB

**Sheet: Summary**

| Line 20 class, HCA and MCA study, data as of October 1, 2026 |   |   |
|---|---|---|
| Chepachet Take Station 0+00 to Thornton Gate Station 657+29. 66,000 ft of pipe. Method: OM-14 Rev. 6 and 49 CFR 192.5, 192.611, 192.903 (Method 2) and 192.3. |   |   |
| Prepared by: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_     Reviewed by: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_     Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_ |   |   |
| Item | Value | Where |
| Class 1 pipe, ft | 17089 | Class |
| Class 2 pipe, ft | 26940 | Class |
| Class 3 pipe, ft | 21971 | Class |
| HCA pipe, ft | 12734 | HCA |
| MCA pipe, ft | 13269 | MCA |
| Pipe that does not qualify for its class at current MAOP, ft | 4001 | Pipe check |
| First deadline | January 28, 2027: CL-8, Mill Pond Village, 3,621 ft of P-04 and P-06 | Pipe check |
| Buildings counted within 660 ft | 567 | Buildings |
| Stations | Current as-built stationing. Two equations: 171+40.0 BK = 174+85.0 AH (345 ft of station numbers that do not exist) and 402+18.6 BK = 396+02.6 AH (616 ft of station numbers that occur twice, marked BK or AH). Take footage from the "Pipe ft" column, not by subtracting stations. |   |
| Pipe footage | Distance along in-service pipe from Chepachet. Station = footage up to 17,140; footage + 345 up to 39,873.6; footage - 271 beyond that. All 14 control points check to the centerline within 0.01 ft. |   |
| Centerline used | L20-01, -02, -03, -04, -05. The pipe abandoned in 1998 (L20-02X) and removed in 2024 (L20-04X) is left out. |   |
| Class count | Every mile of pipe that starts at a building was tested. Buildings whose nearest edge is within 660 ft count. Each dwelling unit is one; a non-residential building is one whatever its number of suites. | Class, Buildings |
| Potential impact radius | 0.69 x sqrt(936 x 20 x 20) = 422.2 ft above Cedar Swamp Regulator (482+29); 0.69 x sqrt(600 x 16 x 16) = 270.4 ft below it. | HCA, MCA |
| Method check | The same routine run at June 30, 2023 reproduces the 2023 study: same segments, same counts, stations within 1 ft. | 2023 check |
| CO dates | A building is counted from its certificate of occupancy. Where a permit shows no CO, the building is not counted. Existing buildings with no new-construction permit since 2021 are taken as occupied throughout. | Buildings, Not counted |
| Map layer | L20\_class\_HCA\_MCA\_2026.geojson, EPSG 3438, same segment numbers as here. Filter on the LAYER field: CLASS, HCA, MCA. |   |

**Sheet: Class**

| Class location by station |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Count columns are live formulas on the Buildings sheet. The mile shown is the one with the most buildings among those that take in a building on the segment; Class 1 counts stay inside the segment. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ref | From station | To station | Pipe ft | Class | Most buildings in one mile | That mile starts at (pipe footage) | Buildings on this segment | What sets it | Change since 2023 | Date class changed | What tipped it | From (pipe footage) | To (pipe footage) |
| CL-1 | 0+00 | 66+76 | 6676 | 1 | 5 |   | 5 | Fewer than 11 buildings in any mile | No change (2023 CL-1) |   |   | 0 | 6676 |
| CL-2 | 66+76 | 148+99 | 8223 | 2 | 24 | 9908.1 | 26 | Class 2 cluster: 26 buildings, 178 Snake Hill Rd to 276 Harmony Hill Rd | No change (2023 CL-2) |   |   | 6676 | 14899 |
| CL-3 | 148+99 | 159+77 | 1078 | 1 | 0 |   | 0 | No buildings within 660 ft | No change (2023 CL-3) |   |   | 14899 | 15977 |
| CL-4 | 159+77 | 169+67 | 990 | 3 | 0 |   | 0 | Camp Waterman field and beach (OA-02), 116 ft from the pipe. 86 to 96 people, 5 days a week for exactly 10 weeks in 2026 (July 3 closure spoils one of the 11). Pipe within 300 ft only, no extension. | Was Class 1 | 2026-08-28 | 10th full week of the 2026 camp season | 15977 | 16967 |
| CL-5 | 169+67 | 187+15 | 1403 | 1 | 0 |   | 0 | No buildings within 660 ft | No change (2023 CL-3) |   |   | 16967 | 18370 |
| CL-6 | 187+15 | 226+48 | 3933 | 2 | 11 | 19030 | 11 | Class 2 cluster: 11 buildings, 180 to 398 Absalona Hill Rd. The 11th is the garage apartment at 296 Absalona Hill Rd, Unit B, CO 8/22/2025. | Was Class 1 | 2025-08-22 | CO, 296 Absalona Hill Rd Unit B: count 10 to 11 | 18370 | 22303 |
| CL-7 | 226+48 | 267+55 | 4107 | 1 | 0 |   | 0 | No buildings within 660 ft | No change (2023 CL-3) |   |   | 22303 | 26410 |
| CL-8 | 267+55 | 328+76 | 6121 | 3 | 59 | 27070.5 | 59 | Class 3 cluster: 59 buildings, 292 to 193 Farnum Pike, including 20 units at Mill Pond Village | Was Class 2 | 2025-01-28 | CO, 20 Mill Pond Village Ct, 4 units: count 43 to 47 | 26410 | 32531 |
| CL-9 | 328+76 | 365+83 | 3707 | 2 | 30 | 29464.5 | 2 | Remainder of the Class 2 cluster that runs 267+55 to 365+83 | No change (2023 CL-4) |   |   | 32531 | 36238 |
| CL-10 | 365+83 | 397+92 AH | 3825 | 1 | 0 |   | 0 | No buildings within 660 ft | No change in class (2023 CL-5). 2,219 ft of it is 2024 pipe on the new I-295 alignment. |   |   | 36238 | 40063 |
| CL-11 | 397+92 AH | 489+35 | 9143 | 2 | 44 | 40723.5 | 45 | Class 2 cluster, Log Rd / Burlingame Rd / Deer Run. Two more occupied homes make it Class 3 (see Watch list). | No change (2023 CL-6) |   |   | 40063 | 49206 |
| CL-12 | 489+35 | 533+15 | 4380 | 3 | 54 | 49866.3 | 54 | Class 3 cluster: 54 buildings, including 48 at Pine Hollow | Was Class 2 | 2025-06-11 | COs, Pine Hollow lots 40 and 41: count 45 to 47 | 49206 | 53586 |
| CL-13 | 533+15 | 552+49 | 1934 | 2 | 0 |   | 0 | No buildings within 660 ft, but inside the Class 2 cluster that runs from 397+92 AH to the end of the line | No change (2023 CL-6) |   |   | 53586 | 55520 |
| CL-14 | 552+49 | 657+29 | 10480 | 3 | 276 | 59721.3 | 365 | Class 3 cluster: 365 buildings, 232 Greenville Ave to 542 Hopkins Ave. One 4-story building (hotel) does not make 4-story buildings prevalent, so not Class 4. | No change (2023 CL-7) |   |   | 55520 | 66000 |
| Total |   |   | 66000 |   |   |   |   |   |   |   |   |   |   |

**Sheet: HCA**

| High consequence areas by station |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Method 2. Radius 422.2 ft above 482+29, 270.4 ft below. Each area runs from the outer edge of the first qualifying circle to the outer edge of the last, along the pipe. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ref | From station | To station | Pipe ft | What makes it one | Evidence | Nearest edge to pipe, ft | First circle center | Last circle center | Radius, ft | Pipe | Class segments | Since 2023 | First met | From (pipe footage) | To (pipe footage) |
| H-1 | 36+03 | 55+07 | 1904 | Harvest Moon Farm event field (OA-01) | Outside area: 20 or more people on 52 days, Oct 2025 to Sep 2026. Threshold is 50. | 205 | 40+25 | 50+85 | 422.2 | P-01 | CL-1 | New | 50th day reached Sep 24, 2026 | 3603 | 5507 |
| H-2 | 65+56 | 80+45 | 1489 | Group home, 178 Snake Hill Rd (ST-20352) | Six residents, all in wheelchairs: facility for people of impaired mobility. No head count needed. | 310 | 69+78 | 76+23 | 422.2 | P-01 | CL-1, CL-2 | New | Opened March 2024 | 6556 | 8045 |
| H-3 | 154+25 | 178+65 | 2095 | Camp Waterman field and waterfront (OA-02) | Outside area: 20 or more people on 54 days in 2026 (40 in 2025). | 116.1 | 158+47 | 170+97 | 422.2 | P-03, P-04 | CL-3, CL-4, CL-5 | New | 50th day of the 2026 season: Aug 24, 2026 | 15425 | 17520 |
| H-4 | 292+40 | 303+25 | 1085 | Mill Pond Village, 20 or more buildings | 21 buildings in one circle, 16 of them condominium units. |   | 296+63 | 299+03 | 422.2 | P-05 | CL-8 | New | CO, 50 Mill Pond Village Ct: May 15, 2026 | 28895 | 29980 |
| H-5 | 406+41 | 423+48 | 1707 | Stillwater Brewing beer garden (OA-04) | Outside area: 25 to 56 people outdoors on each Fri, Sat and Sun counted; 80 such days May 1 to Oct 31. | 117.9 | 410+64 | 419+26 | 422.2 | P-08 | CL-11 | New | About Aug 23, 2025, if the 2025 season ran like 2026 | 40912 | 42619 |
| H-6 | 586+24 | 597+94 | 1170 | Greenville Ave hotel (ST-22758) | Building: about 82 people every night of the year. | 150 | 588+94 | 595+24 | 270.4 | P-12 | CL-14 | No change (2023 H-2) |   | 58895 | 60065 |
| H-7 | 602+26 | 614+02 | 1176 | Atwood Gardens, 20 or more buildings | 41 buildings in one circle: 36 apartments plus houses. | 118 | 604+97 | 611+32 | 270.4 | P-12 | CL-14 | No change (2023 H-3) |   | 60497 | 61673 |
| H-8 | 615+53 | 628+05 | 1252 | Shun Pike warehouse (ST-23656) | Building: 35 on days and 28 on evenings, Mon to Fri. | 125 | 618+24 | 625+35 | 270.4 | P-12 | CL-14 | No change (2023 H-4) |   | 61824 | 63076 |
| H-9 | 635+16 | 643+72 | 856 | Hopkins Ave preschool (ST-24024) | Day care: 38 children and 7 staff, Mon to Fri all year. | 235 | 637+86 | 641+02 | 270.4 | P-12 | CL-14 | No change (2023 H-5) |   | 63787 | 64643 |
| Total |   |   | 12734 |   |   |   |   |   |   |   |   |   |   |   |   |
| Gone | 305+65 | 320+44 | 1479 | 2023 H-1, Farnum Manor nursing home | Closed; license surrendered Nov 17, 2023; empty since. No longer an identified site. If it reopens as a care facility the HCA comes back. | 345 |   |   |   |   |   | Dropped |   |   |   |

**Sheet: MCA**

| Moderate consequence areas by station |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Circles with 5 or more buildings, or any paved part of an interstate or a principal arterial with 4 or more lanes, less what is already HCA. |   |   |   |   |   |   |   |   |   |   |
| Ref | From station | To station | Pipe ft | What makes it one | Most buildings in a circle reaching it (fewer than 20) | Pipe | Class segments | Since 2023 | From (pipe footage) | To (pipe footage) |
| M-1 | 286+23 | 292+40 | 617 | 5 or more buildings | 17 | P-05 | CL-8 | Was 2023 M-1 from 290+66. Now starts farther west; middle became H-4. | 28278 | 28895 |
| M-2 | 303+25 | 317+41 | 1416 | 5 or more buildings | 17 | P-05, P-06 | CL-8 | Pieces of 2023 M-1 and of 2023 H-1 (Farnum Manor) | 29980 | 31396 |
| M-3 | 342+02 | 357+31 | 1529 | Putnam Pike (US 44), 4 lanes | n/a, road only | P-06 | CL-9 | No change (2023 M-2) | 33857 | 35386 |
| M-4 | 379+87 | 400+37 BK | 2050 | I-295 northbound; I-295 southbound | n/a, road only | P-06, P-07 | CL-10 | 2023 M-3, moved onto the 2024 alignment | 37642 | 39692 |
| M-5 | 405+63 | 406+41 | 78 | 5 or more buildings | 5 | P-08 | CL-11 | What is left of 2023 M-4 west of the beer garden HCA | 40834 | 40912 |
| M-6 | 423+48 | 444+50 | 2102 | 5 or more buildings | 6 | P-08 | CL-11 | What is left of 2023 M-4 east of the beer garden HCA | 42619 | 44721 |
| M-7 | 498+22 | 507+72 | 950 | 5 or more buildings | 7 | P-09, P-10 | CL-12 | No change (2023 M-5) | 50093 | 51043 |
| M-8 | 508+35 | 519+18 | 1083 | 5 or more buildings | 8 | P-10, P-11 | CL-12 | No change (2023 M-6) | 51106 | 52189 |
| M-9 | 578+31 | 586+24 | 793 | 5 or more buildings | 9 | P-12 | CL-14 | No change (2023 M-7) | 58102 | 58895 |
| M-10 | 597+94 | 602+26 | 432 | 5 or more buildings | 9 | P-12 | CL-14 | No change (2023 M-8) | 60065 | 60497 |
| M-11 | 614+02 | 615+53 | 151 | 5 or more buildings | 13 | P-12 | CL-14 | No change (2023 M-9) | 61673 | 61824 |
| M-12 | 628+05 | 635+16 | 711 | 5 or more buildings | 17 | P-12 | CL-14 | No change (2023 M-10) | 63076 | 63787 |
| M-13 | 643+72 | 657+29 | 1357 | 5 or more buildings; Hartford Ave (US 6), 4 lanes | 15 | P-12 | CL-14 | No change (2023 M-11) | 64643 | 66000 |
| Total |   |   | 13269 |   |   |   |   |   |   |   |
| Roads looked at and left out: Putnam Pike in Glocester (principal arterial, 2 lanes) and RI 5 (4 lanes, but a minor arterial). |   |   |   |   |   |   |   |   |   |   |

**Sheet: Pipe check**

| Pipe in the ground against its class at the established MAOP |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every class segment split at pipe changes. Blue figures are from the pipe book; the rest are formulas. Joint and temperature factors 1.0. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Good by design: MAOP is at or under the design pressure for the class (factor 0.72, 0.60, 0.50). Good on test: 192.611(a)(1), tested in place 8 hours or more, MAOP at or under 0.8 (Class 2) or 0.667 (Class 3) of test, hoop stress at or under 72% (Class 2) or 60% (Class 3) of SMYS. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Class ref | Pipe | From station | To station | Pipe ft | Class | OD, in | Wall, in | SMYS, psi | MAOP, psig | Hoop stress, % SMYS | Design pressure for class, psig | Test ref | Test, psig | Hours | In place |
| CL-1 | P-01 | 0+00 | 66+76 | 6676 | 1 | 20 | 0.281 | 52000 | 936 | 0.6406 | 1052.06 | T-01 | 1185 | 8.5 | Y |
| CL-2 | P-01 | 66+76 | 96+00 | 2924 | 2 | 20 | 0.281 | 52000 | 936 | 0.6406 | 876.72 | T-01 | 1185 | 8.5 | Y |
| CL-2 | P-02 | 96+00 | 148+99 | 5299 | 2 | 20 | 0.312 | 52000 | 936 | 0.5769 | 973.44 | T-02 | 1420 | 8 | Y |
| CL-3 | P-02 | 148+99 | 149+00 | 1 | 1 | 20 | 0.312 | 52000 | 936 | 0.5769 | 1168.13 | T-02 | 1420 | 8 | Y |
| CL-3 | P-03 | 149+00 | 159+77 | 1077 | 1 | 20 | 0.312 | 52000 | 936 | 0.5769 | 1168.13 | T-03 | 1425 | 8.25 | Y |
| CL-4 | P-03 | 159+77 | 169+67 | 990 | 3 | 20 | 0.312 | 52000 | 936 | 0.5769 | 811.2 | T-03 | 1425 | 8.25 | Y |
| CL-5 | P-03 | 169+67 | 171+40 | 173 | 1 | 20 | 0.312 | 52000 | 936 | 0.5769 | 1168.13 | T-03 | 1425 | 8.25 | Y |
| CL-5 | P-04 | 174+85 | 187+15 | 1230 | 1 | 20 | 0.281 | 52000 | 936 | 0.6406 | 1052.06 | T-01 | 1185 | 8.5 | Y |
| CL-6 | P-04 | 187+15 | 226+48 | 3933 | 2 | 20 | 0.281 | 52000 | 936 | 0.6406 | 876.72 | T-01 | 1185 | 8.5 | Y |
| CL-7 | P-04 | 226+48 | 267+55 | 4107 | 1 | 20 | 0.281 | 52000 | 936 | 0.6406 | 1052.06 | T-01 | 1185 | 8.5 | Y |
| CL-8 | P-04 | 267+55 | 282+45 | 1490 | 3 | 20 | 0.281 | 52000 | 936 | 0.6406 | 730.6 | T-01 | 1185 | 8.5 | Y |
| CL-8 | P-05 | 282+45 | 307+45 | 2500 | 3 | 20 | 0.375 | 60000 | 936 | 0.416 | 1125 | T-05 | 1505 | 8 | Y |
| CL-8 | P-06 | 307+45 | 328+76 | 2131 | 3 | 20 | 0.281 | 52000 | 936 | 0.6406 | 730.6 | T-01 | 1185 | 8.5 | Y |
| CL-9 | P-06 | 328+76 | 365+83 | 3707 | 2 | 20 | 0.281 | 52000 | 936 | 0.6406 | 876.72 | T-01 | 1185 | 8.5 | Y |
| CL-10 | P-06 | 365+83 | 380+00 | 1417 | 1 | 20 | 0.281 | 52000 | 936 | 0.6406 | 1052.06 | T-01 | 1185 | 8.5 | Y |
| CL-10 | P-07 | 380+00 | 402+19 BK | 2219 | 1 | 20 | 0.375 | 65000 | 936 | 0.384 | 1755 | T-07 | 1560 | 8.5 | Y |
| CL-10 | P-08 | 396+03 AH | 397+92 AH | 189 | 1 | 20 | 0.281 | 52000 | 936 | 0.6406 | 1052.06 | T-01 | 1185 | 8.5 | Y |
| CL-11 | P-08 | 397+92 AH | 482+29 | 8437 | 2 | 20 | 0.281 | 52000 | 936 | 0.6406 | 876.72 | T-01 | 1185 | 8.5 | Y |
| CL-11 | P-09 | 482+29 | 489+35 | 706 | 2 | 16 | 0.219 | 42000 | 600 | 0.5219 | 689.85 | T-09 | 905 | 8.25 | Y |
| CL-12 | P-09 | 489+35 | 506+29 | 1694 | 3 | 16 | 0.219 | 42000 | 600 | 0.5219 | 574.875 | T-09 | 905 | 8.25 | Y |
| CL-12 | P-10 | 506+29 | 510+09 | 380 | 3 | 16 | 0.219 | 42000 | 600 | 0.5219 | 574.875 | T-10 | 925 | 4 | N |
| CL-12 | P-11 | 510+09 | 533+15 | 2306 | 3 | 16 | 0.219 | 42000 | 600 | 0.5219 | 574.875 | T-09 | 905 | 8.25 | Y |
| CL-13 | P-11 | 533+15 | 551+29 | 1814 | 2 | 16 | 0.219 | 42000 | 600 | 0.5219 | 689.85 | T-09 | 905 | 8.25 | Y |
| CL-13 | P-12 | 551+29 | 552+49 | 120 | 2 | 16 | 0.25 | 42000 | 600 | 0.4571 | 787.5 | T-12 | 905 | 8.5 | Y |
| CL-14 | P-12 | 552+49 | 657+29 | 10480 | 3 | 16 | 0.25 | 42000 | 600 | 0.4571 | 656.25 | T-12 | 905 | 8.5 | Y |
| Confirming on an old test also takes a finding that the pipe is in satisfactory physical condition. That comes from Integrity's ILI and CP records, which are not in this study. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T-01 covers four spreads and the pipe book lists the lowest, 1,185 psig. If the 1988 charts show a higher pressure on the spread through CL-8, a limit above 790 (up to 876) may be supportable. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Taking the high side down to 790 psig from upstream of 267+55 to Cedar Swamp Regulator would cover CL-8, and also Deer Run (P-08, same pipe and test) when it becomes Class 3. Gas Control would need to confirm 790 carries the load; normal operating is 860 to 910. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Any change in MAOP calls for a restudy (OM-14, 2.1) and changes the potential impact radius. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| These results do not rely on any integrity-management alternative to 192.611. PHMSA has had a rulemaking on that; its current status was not checked. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Changes since 2023**

| What changed, June 30, 2023 to October 1, 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Stations are current as-built. Where a boundary is unchanged, differences of 1 ft from the 2023 workbook are rounding. |   |   |   |   |   |   |
| Type | From station | To station | Pipe ft | 2023 | 2026 | Why |
| Class | 159+77 | 169+67 | 990 | Class 1 | Class 3 (CL-4) | Camp Waterman went from 8 weeks in 2025 to 11 in 2026. |
| Class | 187+15 | 226+48 | 3933 | Class 1, 10 buildings | Class 2 (CL-6), 11 buildings | Garage converted to an apartment at 296 Absalona Hill Rd, CO Aug 22, 2025. |
| Class | 267+55 | 328+76 | 6121 | Class 2, 39 buildings | Class 3 (CL-8), 59 buildings | Mill Pond Village: 5 of 6 condominium buildings occupied, 20 units. Passed 46 on Jan 28, 2025. |
| Class | 489+35 | 533+15 | 4380 | Class 2, 40 buildings | Class 3 (CL-12), 54 buildings | Pine Hollow went from 34 to 48 manufactured homes. Passed 46 on June 11, 2025. |
| HCA | 36+03 | 55+07 | 1904 | None | H-1 | Harvest Moon Farm: first season of Friday food truck nights took the field past 50 days. No 2023 counts in the file to compare. |
| HCA | 65+56 | 80+45 | 1489 | None | H-2 | Group home opened March 2024 in an existing house. |
| HCA | 154+25 | 178+65 | 2095 | None | H-3 | Camp Waterman: longer season. |
| HCA | 292+40 | 303+25 | 1085 | MCA (M-1) | H-4 | Mill Pond Village: 20th building in a circle came with building 50, CO May 15, 2026. |
| HCA | 406+41 | 423+48 | 1707 | MCA (M-4) | H-5 | Stillwater beer garden: 2026 is its second full season. |
| HCA | 305+65 | 320+44 | 1479 | H-1 Farnum Manor | MCA M-2 to 317+41, nothing beyond | Nursing home closed in November 2023. |
| MCA | 286+23 | 290+66 | 443 | None | M-1 | More buildings at the west end of Mill Pond Village. |
| MCA | 379+87 | 400+37 BK | 2050 | M-3, 378+52 to 397+22 | M-4 | Same highway, new pipe alignment (WO 24-031). |
| Pipe | 380+00 | 402+19 BK | 2219 | 1,602.6 ft of 1988 pipe | 2,218.6 ft of 2024 pipe (P-07) | I-295 relocation. Line is 616 ft longer. Stations east of the equation did not change. |
| Everything not listed is the same as in 2023: HCAs H-6 to H-9 (2023 H-2 to H-5), MCAs M-3 and M-7 to M-13, and the other class segments. |   |   |   |   |   |   |

**Sheet: Watch list**

| Places close to changing |   |   |   |   |   |
|---|---|---|---|---|---|
| Nearest first. "Would become" assumes nothing else changes. |   |   |   |   |   |
| Place | Stations | Where it stands Oct 1, 2026 | What tips it | Would become | Suggested step |
| Deer Run Estates, Log Rd / Burlingame Rd | 397+92 AH to 449+13 (5,121 ft) | 44 buildings in the mile; Class 3 is 46. 19 Deer Run Ln: all rough and finish inspections passed, final booked Oct 14, 2026. 21 Deer Run Ln: insulation passed Sep 22, 2026. 23 Deer Run Ln: framing. | 19 makes 45. 21 makes 46. | Class 3 on 5,121 ft of P-08. That pipe is the same as at Mill Pond (0.281 in. X52, test T-01), so it would not be good at 936 psig either. 24 months runs from the CO on number 21. | Ask the Smithfield building office to tell us the day either CO is issued. Start P-08 engineering with the Mill Pond job. |
| Bright Harbor Adult Day Health, 151 Burlingame Rd | Near 431+75. HCA would run about 427+42 to 436+08, or a little wider | 433.1 ft from the mapped centerline; the radius is 422.2 ft. 14 frail or wheelchair participants, so it is an identified site as soon as a circle reaches it. The 1988 centerline is only good to 25 ft. | Pipe found 11 ft or more closer to the building than mapped | HCA, about 870 to 1,140 ft. No class change: 19 people, and more than 300 ft away. | Locate and survey the pipe here now. |
| Log Road Plaza, 99 Log Rd | 421+45 to 427+51 within 300 ft (Class 3); about 415+69 to 433+28 (HCA) | Up to 17 people at once, 215 ft from the pipe. One of six suites is empty. | 20 or more people, 5 days a week for 10 weeks | Class 3 and HCA | Recount when the empty suite is let. |
| Ridgeline Engineering, 208 Log Rd | 435+30 to 440+45 within 300 ft | 20 or more on Tue, Wed and Thu only (24 to 30). Mon and Fri are 8 to 12. 31 on the payroll. 240 ft from the pipe. | Return to a full office week | Class 3 and HCA | Ask for badge counts each year. |
| Stillwater taproom, 524 Log Rd | 412+86 to 418+70 within 300 ft | 20 or more indoors on Fri, Sat and Sun. Wed and Thu are 8 to 14. 165 ft from the pipe. | 20 or more indoors on Wed and Thu as well, for 10 weeks | Class 3 by assembly | Ask again each September. |
| Harvest Moon Farm event field | 36+03 to 55+07 (H-1) | 52 days against a threshold of 50, so a rainy season could drop it. At most 4 days a week, so not Class 3. 205 ft from the pipe. | A fifth weekly event for 10 weeks | Class 3 on 41+76 to 49+32 | Get the gate book and the Friday book every October. |
| Absalona Hill Rd | 187+15 to 226+48 (CL-6) | 11 buildings, the least that makes Class 2 | One home demolished | Back to Class 1 | File the confirmation anyway; do not wait on this. |
| Camp Waterman | 159+77 to 169+67 (CL-4) | Exactly 10 full weeks. Registration is open for the same 11 weeks in 2027. | A shorter season | Back to Class 1, and out of HCA under 50 days | Get 2027 dates and closures from the director. |
| Farnum Manor, 114 Farnum Pike | About 305+65 to 320+44 | Empty and for sale. 345 ft from the pipe. | Reopens as nursing, assisted living or similar | HCA again | Watch for a change-of-use permit in Smithfield. |
| Mill Pond Village building 6 | In CL-8 | Foundation only. 4 units. | CO, likely 2027 | Count goes to 63. No change in class or HCA limits. | None. |

**Sheet: Judgment calls**

| Calls made, and what turns on them |   |   |   |
|---|---|---|---|
| Question | Call | Why | If it went the other way |
| Is Log Road Plaza one building or six? | One | The rule splits out dwelling units, not business suites. | Log Rd / Deer Run would count 49 now and be Class 3 already, on 5,121 ft of pipe that does not qualify. |
| When does the 24-month clock start? | The CO date, or the last day needed, that tipped the class | 192.611(d) runs from the change in class, not from the study. | Dates would move to 2028 if run from this study. Not recommended. |
| Can test T-10 (P-10, brook crossing) confirm Class 3? | No | It was a 4-hour yard test. 192.611(a)(1) asks for 8 hours in place. | P-10 would need only paperwork: 0.667 x 925 = 617 psig. |
| Bright Harbor, 10.9 ft outside the radius | Not in the HCA table | OM-14 measures to the mapped centerline and makes no allowance for map error. The gap is smaller than the 25 ft map accuracy. | One more HCA, about 870 to 1,140 ft. |
| Three homes finished after the April 11 flight (Pine Hollow lots 47 and 48; 17 Deer Run Ln) | Counted | They have COs. No footprints exist, so a neighbor's footprint was set at each 911 point. | Pine Hollow would still be Class 3 (52). Deer Run would read 43 instead of 44. |
| 117 Log Rd, in the footprint layer but razed | Not counted after July 22, 2026 | Permit list governs. Date is the final site inspection. | Deer Run would read 45 now, and number 19 would make it Class 3. |
| 296 Absalona Hill Rd Unit B, coded as a garage | Counted as a dwelling from Aug 22, 2025 | CO issued for an accessory dwelling; it has its own 911 address. | 10 buildings, still Class 1, no confirmation needed. |
| Farnum Manor, empty | Counted as a building; not an identified site | OM-14 4.3 for the count. No one is confined or cared for there now. | Class is the same either way. The 2023 H-1 would stay. |
| Camp Waterman, July 3 closure | 10 full weeks, which meets "5 days a week for 10 weeks" | 11 weeks less the one with four days. 2025 ran 8 weeks. | 990 ft would stay Class 1. Still an HCA at 54 days. |
| Harvest Moon Farm day count | 52 separate days | 43 gate days plus 9 Fridays. Two events on one date count once; days under 20 people are out. | Adding events instead of days gives 55. Without the Fridays it is 43 and not an HCA. |
| Stillwater beer garden season | 80 days a year at 20 or more outdoors | The nine Fri to Sun counts on file (Aug and Sep 2026) run 25 to 56. May, June, July and October were not counted. | If fewer than 50 days reached 20 people, H-5 becomes MCA. |
| Atwood Gardens apartments | HCA by building count, as in 2023 | No head counts by building. | Treating each apartment building as a place with 20 or more people would carry H-7 east to 615+69 and join it to H-8. |
| Whipple Field soccer complex | Not an HCA | Busy enough (88 days a year) but 505 ft away, outside the 422.2 ft radius. | n/a |
| Harmony Chapel | Not an identified site | 20 or more on two days a week, not five. | n/a |
| 4-story hotel | Class 3, not Class 4 | One such building is not "prevalent". | n/a |

**Sheet: Buildings**

| Buildings counted, October 1, 2026: nearest edge within 660 ft of the pipe |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One line per dwelling unit or non-residential building, in order along the pipe. X and Y are the nearest edge, EPSG 3438. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Building ID | Address | Unit | Town | Use code | Counted as | Distance to pipe, ft | Station | Pipe footage | Class segment | Within impact radius of the pipe | CO date if built since 2021 | Permit | Source | Note |
| 1 | ST-20104 | 139 Snake Hill Rd |   | Glocester | RES | Dwelling unit | 505 | 7+96 | 795.8 | CL-1 | No |   |   | STEREO-2026 |   |
| 2 | ST-20188 | 268 Snake Hill Rd |   | Glocester | RES | Dwelling unit | 340 | 23+71 | 2371.1 | CL-1 | Yes |   |   | STEREO-2026 |   |
| 3 | ST-20172 | 368 Chestnut Oak Rd |   | Glocester | RES | Dwelling unit | 420 | 38+77 | 3877 | CL-1 | Yes |   |   | STEREO-2026 |   |
| 4 | ST-20272 | 459 Chestnut Oak Rd |   | Glocester | RES | Dwelling unit | 470 | 50+09 | 5008.9 | CL-1 | No |   |   | STEREO-2026 |   |
| 5 | ST-20244 | 515 Chestnut Oak Rd |   | Glocester | RES | Dwelling unit | 560 | 56+09 | 5609.1 | CL-1 | No |   |   | STEREO-2026 |   |
| 6 | ST-20352 | 178 Snake Hill Rd |   | Glocester | RES | Dwelling unit | 310 | 73+36 | 7336.4 | CL-2 | Yes |   |   | STEREO-2026 | Licensed group home, site S-02 |
| 7 | ST-20350 | 229 Snake Hill Rd |   | Glocester | RES | Dwelling unit | 455 | 79+50 | 7949.6 | CL-2 | No |   |   | STEREO-2022 CARRIED |   |
| 8 | ST-20430 | 361 Sawmill Rd |   | Glocester | RES | Dwelling unit | 150 | 99+08 | 9908.1 | CL-2 | Yes |   |   | STEREO-2026 |   |
| 9 | ST-20448 | 386 Sawmill Rd |   | Glocester | RES | Dwelling unit | 190 | 102+68 | 10268.4 | CL-2 | Yes |   |   | STEREO-2026 |   |
| 10 | ST-20452 | 453 Harmony Hill Rd |   | Glocester | RES | Dwelling unit | 430 | 103+51 | 10350.5 | CL-2 | No |   |   | STEREO-2026 |   |
| 11 | ST-20412 | 419 Sawmill Rd |   | Glocester | RES | Dwelling unit | 160 | 105+89 | 10589.3 | CL-2 | Yes |   |   | STEREO-2026 |   |
| 12 | ST-20434 | 486 Harmony Hill Rd |   | Glocester | RES | Dwelling unit | 440 | 107+61 | 10761.3 | CL-2 | No |   |   | STEREO-2026 |   |
| 13 | ST-20500 | 448 Sawmill Rd |   | Glocester | RES | Dwelling unit | 175 | 109+61 | 10960.5 | CL-2 | Yes |   |   | STEREO-2026 |   |
| 14 | ST-20436 | 515 Harmony Hill Rd |   | Glocester | RES | Dwelling unit | 455 | 111+49 | 11149.2 | CL-2 | No |   |   | STEREO-2022 CARRIED |   |
| 15 | ST-20466 | 475 Sawmill Rd |   | Glocester | RES | Dwelling unit | 205 | 112+65 | 11264.9 | CL-2 | Yes |   |   | STEREO-2026 |   |
| 16 | ST-20416 | 544 Harmony Hill Rd |   | Glocester | RES | Dwelling unit | 470 | 114+51 | 11451.2 | CL-2 | No |   |   | STEREO-2026 |   |
| 17 | ST-20490 | 504 Sawmill Rd |   | Glocester | RES | Dwelling unit | 140 | 116+16 | 11615.8 | CL-2 | Yes |   |   | STEREO-2026 |   |
| 18 | ST-20508 | 571 Harmony Hill Rd |   | Glocester | RES | Dwelling unit | 390 | 118+25 | 11825.2 | CL-2 | Yes |   |   | STEREO-2026 |   |
| 19 | ST-20488 | 582 Harmony Hill Rd | 1 | Glocester | RES | Dwelling unit | 530 | 119+93 | 11993.2 | CL-2 | No |   |   | STEREO-2026 | Two units by 911 addresses |
| 20 | ST-20488 | 582 Harmony Hill Rd | 2 | Glocester | RES | Dwelling unit | 530 | 119+93 | 11993.2 | CL-2 | No |   |   | STEREO-2026 | Two units by 911 addresses |
| 21 | ST-20592 | 71 Sawmill Rd |   | Glocester | RES | Dwelling unit | 170 | 124+74 | 12474.2 | CL-2 | Yes |   |   | STEREO-2026 |   |
| 22 | ST-20484 | 138 Harmony Hill Rd |   | Glocester | RES | Dwelling unit | 520 | 126+24 | 12623.9 | CL-2 | No |   |   | STEREO-2026 |   |
| 23 | ST-20626 | 96 Sawmill Rd |   | Glocester | RES | Dwelling unit | 230 | 127+34 | 12734.4 | CL-2 | Yes |   |   | STEREO-2026 |   |
| 24 | ST-20604 | 113 Sawmill Rd |   | Glocester | REL | Non-residential | 262 | 129+11 | 12911.3 | CL-2 | Yes |   |   | STEREO-2026 |   |
| 25 | ST-20602 | 171 Harmony Hill Rd |   | Glocester | RES | Dwelling unit | 420 | 129+72 | 12972.2 | CL-2 | Yes |   |   | STEREO-2026 |   |
| 26 | ST-20544 | 133 Sawmill Rd |   | Glocester | RES | Dwelling unit | 145 | 131+60 | 13160.4 | CL-2 | Yes |   |   | STEREO-2026 |   |
| 27 | ST-20610 | 206 Harmony Hill Rd |   | Glocester | RES | Dwelling unit | 415 | 134+07 | 13407.3 | CL-2 | Yes |   |   | STEREO-2026 |   |
| 28 | ST-20526 | 164 Sawmill Rd |   | Glocester | RES | Dwelling unit | 160 | 136+00 | 13600 | CL-2 | Yes |   |   | STEREO-2026 |   |
| 29 | ST-20568 | 239 Harmony Hill Rd |   | Glocester | RES | Dwelling unit | 505 | 137+90 | 13790.2 | CL-2 | No |   |   | STEREO-2026 |   |
| 30 | ST-20566 | 203 Sawmill Rd |   | Glocester | RES | Dwelling unit | 170.1 | 140+49 | 14048.8 | CL-2 | Yes |   |   | STEREO-2026 |   |
| 31 | ST-20638 | 276 Harmony Hill Rd |   | Glocester | RES | Dwelling unit | 300 | 142+39 | 14238.7 | CL-2 | Yes |   |   | STEREO-2026 |   |
| 32 | ST-20680 | 180 Absalona Hill Rd |   | Glocester | RES | Dwelling unit | 280 | 193+75 | 19030 | CL-6 | Yes |   |   | STEREO-2026 |   |
| 33 | ST-20700 | 209 Absalona Hill Rd |   | Glocester | RES | Dwelling unit | 190 | 197+10 | 19365.5 | CL-6 | Yes |   |   | STEREO-2026 |   |
| 34 | ST-20694 | 240 Absalona Hill Rd |   | Glocester | RES | Dwelling unit | 350 | 200+94 | 19748.9 | CL-6 | Yes |   |   | STEREO-2026 |   |
| 35 | ST-20670 | 269 Absalona Hill Rd |   | Glocester | RES | Dwelling unit | 240 | 203+76 | 20030.5 | CL-6 | Yes |   |   | STEREO-2026 |   |
| 36 | ST-20704 | 296 Absalona Hill Rd |   | Glocester | RES | Dwelling unit | 160 | 207+05 | 20359.7 | CL-6 | Yes |   |   | STEREO-2026 |   |
| 37 | ST-20724 | 296 Absalona Hill Rd | B | Glocester | GAR | Dwelling unit | 228 | 207+76 | 20431.2 | CL-6 | Yes | 2025-08-22 | G-25-0035 | STEREO-2026 | Coded garage; converted to accessory dwelling, own 911 address |
| 38 | ST-20742 | 318 Absalona Hill Rd |   | Glocester | RES | Dwelling unit | 480.1 | 210+23 | 20678.5 | CL-6 | No |   |   | STEREO-2026 |   |
| 39 | ST-20760 | 343 Absalona Hill Rd |   | Glocester | RES | Dwelling unit | 330 | 212+49 | 20903.7 | CL-6 | Yes |   |   | STEREO-2026 |   |
| 40 | ST-20814 | 368 Absalona Hill Rd |   | Glocester | RES | Dwelling unit | 210 | 215+45 | 21199.5 | CL-6 | Yes |   |   | STEREO-2026 |   |
| 41 | ST-20794 | 383 Absalona Hill Rd |   | Glocester | RES | Dwelling unit | 410 | 217+35 | 21390 | CL-6 | Yes |   |   | STEREO-2026 |   |
| 42 | ST-20818 | 398 Absalona Hill Rd |   | Glocester | RES | Dwelling unit | 370 | 219+88 | 21643.2 | CL-6 | Yes |   |   | STEREO-2026 |   |
| 43 | ST-21048 | 292 Farnum Pike |   | Smithfield | RES | Dwelling unit | 250 | 274+15 | 27070.5 | CL-8 | Yes |   |   | STEREO-2026 |   |
| 44 | ST-20944 | 321 Limerock Rd |   | Smithfield | RES | Dwelling unit | 420 | 275+02 | 27157.2 | CL-8 | Yes |   |   | STEREO-2026 |   |
| 45 | ST-20988 | 330 Limerock Rd |   | Smithfield | RES | Dwelling unit | 520 | 276+74 | 27329.1 | CL-8 | No |   |   | STEREO-2026 |   |
| 46 | ST-20994 | 319 Farnum Pike |   | Smithfield | RES | Dwelling unit | 190 | 277+95 | 27449.9 | CL-8 | Yes |   |   | STEREO-2026 |   |
| 47 | ST-21024 | 357 Limerock Rd |   | Smithfield | RES | Dwelling unit | 450 | 279+72 | 27626.7 | CL-8 | No |   |   | STEREO-2022 CARRIED |   |
| 48 | ST-20946 | 346 Farnum Pike |   | Smithfield | RES | Dwelling unit | 220 | 281+35 | 27790.3 | CL-8 | Yes |   |   | STEREO-2026 |   |
| 49 | ST-20940 | 382 Limerock Rd |   | Smithfield | RES | Dwelling unit | 480 | 282+62 | 27917.5 | CL-8 | No |   |   | STEREO-2026 |   |
| 50 | ST-21004 | 375 Farnum Pike |   | Smithfield | RES | Dwelling unit | 260 | 284+61 | 28116.3 | CL-8 | Yes |   |   | STEREO-2026 |   |
| 51 | ST-21076 | 407 Limerock Rd |   | Smithfield | RES | Dwelling unit | 504.9 | 285+76 | 28230.7 | CL-8 | No |   |   | STEREO-2022 CARRIED |   |
| 52 | ST-21010 | 394 Farnum Pike |   | Smithfield | RES | Dwelling unit | 180 | 286+52 | 28306.9 | CL-8 | Yes |   |   | STEREO-2026 |   |
| 53 | ST-21094 | 428 Limerock Rd |   | Smithfield | RES | Dwelling unit | 465 | 288+48 | 28502.9 | CL-8 | No |   |   | STEREO-2026 |   |
| 54 | ST-21046 | 417 Farnum Pike |   | Smithfield | RES | Dwelling unit | 170 | 289+70 | 28624.6 | CL-8 | Yes |   |   | STEREO-2026 |   |
| 55 | ST-21096 | 431 Farnum Pike |   | Smithfield | RES | Dwelling unit | 455 | 290+82 | 28736.9 | CL-8 | No |   |   | STEREO-2026 |   |
| 56 | ST-21088 | 430 Mill Pond Ln |   | Smithfield | RES | Dwelling unit | 480 | 291+52 | 28806.5 | CL-8 | No |   |   | STEREO-2026 |   |
| 57 | ST-21030 | 440 Mill Pond Ln |   | Smithfield | RES | Dwelling unit | 200 | 292+29 | 28884.2 | CL-8 | Yes |   |   | STEREO-2026 |   |

… (510 more rows and more columns in the original file)

**Sheet: Sites**

| Places where people gather, tested for class and HCA |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Class 3: 20 or more people, 5 days a week for 10 weeks, within 300 ft. HCA: outside area 20 or more on 50 days; building 20 or more on 5 days a week for 10 weeks; or people confined, of impaired mobility or hard to evacuate. |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | Name | Map ID | Nearest edge to pipe, ft | Nearest station | Radius there, ft | Use | Class 3 occupancy? | Within 300 ft? | Identified-site occupancy? | Circle reaches it? | Result | Contacted |
| S-01 | Harvest Moon Farm, event field | OA-01 | 205 | 43+95 | 422.2 | 52 days at 20 or more, at most 4 in a week | No | Yes | Yes, 50 days | Yes | HCA H-1 | 2026-09-28 |
| S-02 | Group home, 178 Snake Hill Rd | ST-20352 | 310 | 73+36 | 422.2 | Six residents in wheelchairs, 2 staff | No | No | Yes, impaired mobility | Yes | HCA H-2 | 2026-09-09 |
| S-03 | Harmony Chapel | ST-20604 | 262 | 129+11 | 422.2 | Sunday 140, Tuesday 30, Wednesday 15 | No, 2 days a week | Yes | No | Yes | Counts as one building | 2026-09-10 |
| S-04 | Camp Waterman day camp | OA-02 | 116.1 | 165+40 | 422.2 | 86 to 96 people, 54 days, 10 full weeks in 2026 | Yes | Yes | Yes, 50 days | Yes | Class 3 CL-4; HCA H-3 | 2026-09-11 |
| S-05 | Whipple Field soccer complex | OA-03 | 505 | 233+95 | 422.2 | 60 to 150 people, 4 days a week, 22 weeks | No, 4 days a week | No | Yes, 88 days | No | None, too far | 2026-09-14 |
| S-06 | Farnum Manor, former nursing home | ST-21204 | 345 | 312+30 | 422.2 | Empty since November 2023 | No | No | No | Yes | Counts as one building | 2026-09-15 |
| S-07 | Stillwater Brewing taproom | ST-21606 | 165 | 416+19 | 422.2 | 20 or more on Fri, Sat, Sun; 8 to 14 on Wed, Thu | No, 3 days a week | Yes | No | Yes | Counts as one building | 2026-09-18 |
| S-07 | Stillwater Brewing beer garden | OA-04 | 117.9 | 414+59 | 422.2 | 25 to 56 on Fri, Sat, Sun, May 1 to Oct 31 (80 days) | No, 3 days a week | Yes | Yes, 50 days | Yes | HCA H-5 | 2026-09-18 |
| S-08 | Log Road Plaza | ST-21570 | 215 | 423+55 | 422.2 | Most at once 17 | No | Yes | No | Yes | Counts as one building | 2026-09-18 |
| S-09 | Fire Station 4 | ST-21558 | 345 | 421+88 | 422.2 | Four on shift; 22 on Monday drill night | No | No | No | Yes | Counts as one building | 2026-09-18 |
| S-10 | Bright Harbor Adult Day Health | ST-21576 | 433.1 | 431+75 | 422.2 | 14 frail participants and 5 staff, Mon to Fri | No, 19 people | No | Yes, impaired mobility | No | Not HCA by 10.9 ft. See Watch list. | 2026-09-21 |
| S-11 | Ridgeline Engineering, office | ST-21810 | 240 | 437+63 | 422.2 | 24 to 30 on Tue, Wed, Thu; 8 to 12 on Mon, Fri | No, 3 days a week | Yes | No | Yes | Counts as one building | 2026-09-21 |
| S-12 | Greenville Ave hotel | ST-22758 | 150 | 592+99 | 270.4 | About 82 people every night | Yes | Yes | Yes, 20 or more | Yes | HCA H-6 (already Class 3) | 2026-09-22 |
| S-13 | Cedarcrest Assisted Living | ST-22668 | 305 | 599+98 | 270.4 | 62 residents, 24-hour staff | Yes | No | Yes, impaired mobility | No | Not HCA: 34.6 ft outside the radius | 2026-09-22 |
| S-14 | Atwood Gardens apartments | ST-22878, ST-23014, ST-23064 | 118 | 609+21 | 270.4 | 36 apartments, full | Not counted | Yes | By building count | Yes | HCA H-7 (already Class 3) | 2026-09-22 |
| S-15 | Shun Pike warehouse | ST-23656 | 125 | 622+95 | 270.4 | 35 on days, 28 on evenings, Mon to Fri | Yes | Yes | Yes, 20 or more | Yes | HCA H-8 (already Class 3) | 2026-09-23 |
| S-16 | Greenville Ave elementary school | ST-23430 | 900 | 613+59 | 270.4 | 410 pupils | Yes | No | Yes | No | None, 900 ft away | 2026-09-23 |
| S-17 | Hopkins Ave preschool | ST-24024 | 235 | 639+87 | 270.4 | 38 children, 7 staff | Yes | Yes | Yes, day care | Yes | HCA H-9 (already Class 3) | 2026-09-23 |

**Sheet: Site day counts**

| Day counts behind the site calls |   |   |   |   |   |
|---|---|---|---|---|---|
| Harvest Moon Farm: one line per date with 20 or more on the field at once. Gate tally plus Dana Hughes's Friday book (email of September 30, 2026). |   |   |   |   |   |
| Day no. | Date | Day | Most on field at once | Events that day | Source |
| 1 | 2025-10-04 | Sat | 118 | Corn maze | Gate tally |
| 2 | 2025-10-05 | Sun | 72 | Corn maze | Gate tally |
| 3 | 2025-10-11 | Sat | 118 | Corn maze | Gate tally |
| 4 | 2025-10-12 | Sun | 135 | Corn maze | Gate tally |
| 5 | 2025-10-18 | Sat | 88 | Corn maze | Gate tally |
| 6 | 2025-10-25 | Sat | 78 | Corn maze | Gate tally |
| 7 | 2025-10-26 | Sun | 88 | Corn maze | Gate tally |
| 8 | 2026-06-04 | Thu | 36 | Farmers market | Gate tally |
| 9 | 2026-06-11 | Thu | 67 | Farmers market | Gate tally |
| 10 | 2026-06-18 | Thu | 35 | Farmers market | Gate tally |
| 11 | 2026-06-25 | Thu | 53 | Farmers market | Gate tally |
| 12 | 2026-06-26 | Fri | 85 | Friday food trucks | Friday book |
| 13 | 2026-07-02 | Thu | 42 | Farmers market | Gate tally |
| 14 | 2026-07-03 | Fri | 60 | Friday food trucks | Friday book |
| 15 | 2026-07-05 | Sun | 217 | Sunday concert | Gate tally |
| 16 | 2026-07-10 | Fri | 110 | Friday food trucks | Friday book |
| 17 | 2026-07-11 | Sat | 46 | Pick your own | Gate tally |
| 18 | 2026-07-12 | Sun | 112 | Sunday concert | Gate tally |
| 19 | 2026-07-16 | Thu | 54 | Farmers market | Gate tally |
| 20 | 2026-07-17 | Fri | 95 | Friday food trucks | Friday book |
| 21 | 2026-07-18 | Sat | 130 | Pick your own; Private wedding | Gate tally |
| 22 | 2026-07-19 | Sun | 250 | Sunday concert | Gate tally |
| 23 | 2026-07-23 | Thu | 62 | Farmers market | Gate tally |
| 24 | 2026-07-25 | Sat | 48 | Pick your own | Gate tally |
| 25 | 2026-07-26 | Sun | 171 | Sunday concert | Gate tally |
| 26 | 2026-07-30 | Thu | 66 | Farmers market | Gate tally |
| 27 | 2026-07-31 | Fri | 120 | Friday food trucks | Friday book |
| 28 | 2026-08-01 | Sat | 26 | Pick your own | Gate tally |
| 29 | 2026-08-02 | Sun | 151 | Sunday concert | Gate tally |
| 30 | 2026-08-06 | Thu | 33 | Farmers market | Gate tally |
| 31 | 2026-08-07 | Fri | 130 | Friday food trucks | Friday book |
| 32 | 2026-08-09 | Sun | 191 | Sunday concert | Gate tally |
| 33 | 2026-08-13 | Thu | 67 | Farmers market | Gate tally |
| 34 | 2026-08-14 | Fri | 90 | Friday food trucks | Friday book |
| 35 | 2026-08-20 | Thu | 70 | Farmers market | Gate tally |
| 36 | 2026-08-21 | Fri | 105 | Friday food trucks | Friday book |
| 37 | 2026-08-23 | Sun | 153 | Sunday concert | Gate tally |
| 38 | 2026-08-27 | Thu | 31 | Farmers market | Gate tally |
| 39 | 2026-08-28 | Fri | 75 | Friday food trucks | Friday book |
| 40 | 2026-08-30 | Sun | 167 | Sunday concert | Gate tally |
| 41 | 2026-09-03 | Thu | 39 | Farmers market | Gate tally |
| 42 | 2026-09-05 | Sat | 77 | Corn maze | Gate tally |
| 43 | 2026-09-06 | Sun | 71 | Corn maze | Gate tally |
| 44 | 2026-09-10 | Thu | 57 | Farmers market | Gate tally |
| 45 | 2026-09-12 | Sat | 62 | Corn maze | Gate tally |
| 46 | 2026-09-13 | Sun | 88 | Corn maze; Harvest supper | Gate tally |
| 47 | 2026-09-17 | Thu | 43 | Farmers market | Gate tally |
| 48 | 2026-09-19 | Sat | 105 | Corn maze | Gate tally |
| 49 | 2026-09-20 | Sun | 170 | Closing concert; Corn maze | Gate tally |
| 50 | 2026-09-24 | Thu | 32 | Farmers market | Gate tally |
| 51 | 2026-09-26 | Sat | 137 | Corn maze | Gate tally |
| 52 | 2026-09-27 | Sun | 79 | Corn maze | Gate tally |
| Left out, under 20 people: Oct 19, 2025 (Corn maze, 12); Jul 9, 2026 (Farmers market, 9); Jul 24, 2026 (Friday food trucks, 15); Aug 16, 2026 (Sunday concert, 0). |   |   |   |   |   |
| Most days in any one week: 4. Class 3 needs 5. |   |   |   |   |   |
| Camp Waterman 2026: June 15 to August 28, Mon to Fri, closed July 3. 11 weeks x 5 - 1 = 54 days. Weeks with all 5 days: 10. 2025: June 30 to August 22, 8 weeks, 40 days at most. |   |   |   |   |   |
| Stillwater beer garden 2026: Fridays, Saturdays and Sundays from May 1 to October 31 = 80 days; 66 of them by October 1. Outdoor counts on file: Fri 32, 33, 28; Sat 53, 52, 56; Sun 25, 25, 28. |   |   |   |   |   |
| Stillwater taproom, indoors: Wed 9, 8, 11; Thu 12, 14, 13; Fri 30, 34, 30; Sat 59, 58, 61; Sun 26, 27, 30. |   |   |   |   |   |

… (2 more rows in the original file)

**Sheet: Not counted**

| Structures within 660 ft that were not counted |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Permitted buildings without a CO and razed buildings first, then garages, sheds, barns and the like. |   |   |   |   |   |   |   |   |   |
| Building ID | Address | Unit | Town | Use code | Distance to pipe, ft | Station | Why not counted | Permit | Note |
| ST-21148 | 60 Mill Pond Village Ct | 1 | Smithfield | RES-MF | 470 | 300+99 | No certificate of occupancy | SB-26-0018 | Foundation only, shell delayed to spring |
| ST-21148 | 60 Mill Pond Village Ct | 2 | Smithfield | RES-MF | 470 | 300+99 | No certificate of occupancy | SB-26-0018 | Foundation only, shell delayed to spring |
| ST-21148 | 60 Mill Pond Village Ct | 3 | Smithfield | RES-MF | 470 | 300+99 | No certificate of occupancy | SB-26-0018 | Foundation only, shell delayed to spring |
| ST-21148 | 60 Mill Pond Village Ct | 4 | Smithfield | RES-MF | 470 | 300+99 | No certificate of occupancy | SB-26-0018 | Foundation only, shell delayed to spring |
| ST-21682 | 23 Deer Run Ln |   | Smithfield | RES | 610 | 411+21 | No certificate of occupancy | SB-26-0050 | Foundation backfilled; framing under way |
| ST-21552 | 19 Deer Run Ln |   | Smithfield | RES | 420 | 412+38 | No certificate of occupancy | SB-26-0026 | All rough and finish inspections passed; final booked 10/14/2026 |
| ST-21546 | 21 Deer Run Ln |   | Smithfield | RES | 590 | 413+95 | No certificate of occupancy | SB-26-0030 | Insulation passed 9/22/2026 |
| ST-21664 | 117 Log Rd |   | Smithfield | RES | 330 | 427+06 | Razed before the data date | SB-26-0039 | Razed; final site inspection 7/22/2026 |
| ST-20292 |   |   | Glocester | AGR | 455 | 48+08 | Barn or farm building, no public use |   |   |
| ST-20314 |   |   | Glocester | AGR | 330 | 48+73 | Barn or farm building, no public use |   |   |
| ST-20266 |   |   | Glocester | AGR | 610 | 50+19 | Barn or farm building, no public use |   |   |
| ST-20250 |   |   | Glocester | AGR | 390 | 50+91 | Barn or farm building, no public use |   |   |
| ST-20106 |   |   | Glocester | GAR | 530.8 | 7+43 | Garage, not a dwelling |   |   |
| ST-20254 |   |   | Glocester | GAR | 595.8 | 55+68 | Garage, not a dwelling |   |   |
| ST-20460 |   |   | Glocester | GAR | 451.4 | 107+40 | Garage, not a dwelling |   |   |
| ST-20506 |   |   | Glocester | GAR | 564.9 | 119+08 | Garage, not a dwelling |   |   |
| ST-20616 |   |   | Glocester | GAR | 206.4 | 123+79 | Garage, not a dwelling |   |   |
| ST-20464 |   |   | Glocester | GAR | 529.2 | 126+51 | Garage, not a dwelling |   |   |
| ST-20578 |   |   | Glocester | GAR | 415.3 | 135+00 | Garage, not a dwelling |   |   |
| ST-20520 |   |   | Glocester | GAR | 542.7 | 137+70 | Garage, not a dwelling |   |   |
| ST-20580 |   |   | Glocester | GAR | 197.6 | 139+55 | Garage, not a dwelling |   |   |
| ST-20712 |   |   | Glocester | GAR | 375.4 | 201+29 | Garage, not a dwelling |   |   |
| ST-20682 |   |   | Glocester | GAR | 258.8 | 203+58 | Garage, not a dwelling |   |   |
| ST-20766 |   |   | Glocester | GAR | 354.6 | 212+04 | Garage, not a dwelling |   |   |
| ST-21052 |   |   | Smithfield | GAR | 520.9 | 277+09 | Garage, not a dwelling |   |   |
| ST-20970 |   |   | Smithfield | GAR | 242.2 | 281+86 | Garage, not a dwelling |   |   |
| ST-21034 |   |   | Smithfield | GAR | 265.6 | 283+83 | Garage, not a dwelling |   |   |
| ST-21066 |   |   | Smithfield | GAR | 187.9 | 289+93 | Garage, not a dwelling |   |   |
| ST-21016 |   |   | Smithfield | GAR | 463.5 | 290+60 | Garage, not a dwelling |   |   |
| ST-20950 |   |   | Smithfield | GAR | 225.1 | 293+01 | Garage, not a dwelling |   |   |
| ST-21078 |   |   | Smithfield | GAR | 212.5 | 296+31 | Garage, not a dwelling |   |   |
| ST-21210 |   |   | Smithfield | GAR | 200.9 | 303+60 | Garage, not a dwelling |   |   |
| ST-21208 |   |   | Smithfield | GAR | 416.4 | 311+90 | Garage, not a dwelling |   |   |
| ST-21280 |   |   | Smithfield | GAR | 514.4 | 315+45 | Garage, not a dwelling |   |   |
| ST-21334 |   |   | Smithfield | GAR | 321.3 | 323+22 | Garage, not a dwelling |   |   |
| ST-21402 |   |   | Smithfield | GAR | 427.6 | 359+84 | Garage, not a dwelling |   |   |
| ST-21496 |   |   | Smithfield | GAR | 224.7 | 406+79 | Garage, not a dwelling |   |   |
| ST-21684 |   |   | Smithfield | GAR | 503.2 | 408+47 | Garage, not a dwelling |   |   |
| ST-21636 |   |   | Smithfield | GAR | 359.4 | 410+56 | Garage, not a dwelling |   |   |
| ST-21676 |   |   | Smithfield | GAR | 482.6 | 420+76 | Garage, not a dwelling |   |   |
| ST-21666 |   |   | Smithfield | GAR | 489.3 | 423+82 | Garage, not a dwelling |   |   |
| ST-21610 |   |   | Smithfield | GAR | 225.5 | 427+05 | Garage, not a dwelling |   |   |
| ST-21642 |   |   | Smithfield | GAR | 530.3 | 427+81 | Garage, not a dwelling |   |   |
| ST-21724 |   |   | Smithfield | GAR | 277.5 | 431+99 | Garage, not a dwelling |   |   |
| ST-21754 |   |   | Smithfield | GAR | 200 | 438+74 | Garage, not a dwelling |   |   |
| ST-21816 |   |   | Smithfield | GAR | 358.5 | 441+28 | Garage, not a dwelling |   |   |
| ST-21880 |   |   | Johnston | GAR | 486.2 | 498+50 | Garage, not a dwelling |   |   |
| ST-22102 |   |   | Johnston | GAR | 499.9 | 523+39 | Garage, not a dwelling |   |   |
| ST-22126 |   |   | Johnston | GAR | 355.6 | 526+76 | Garage, not a dwelling |   |   |
| ST-22204 |   |   | Johnston | GAR | 364.2 | 570+99 | Garage, not a dwelling |   |   |
| ST-22380 |   |   | Johnston | GAR | 223.5 | 580+17 | Garage, not a dwelling |   |   |
| ST-22366 |   |   | Johnston | GAR | 108.3 | 581+36 | Garage, not a dwelling |   |   |
| ST-22374 |   |   | Johnston | GAR | 99.8 | 582+68 | Garage, not a dwelling |   |   |
| ST-22384 |   |   | Johnston | GAR | 482.2 | 582+81 | Garage, not a dwelling |   |   |
| ST-22396 |   |   | Johnston | GAR | 368.1 | 582+99 | Garage, not a dwelling |   |   |
| ST-22410 |   |   | Johnston | GAR | 215.9 | 583+62 | Garage, not a dwelling |   |   |
| ST-22320 |   |   | Johnston | GAR | 366.5 | 584+11 | Garage, not a dwelling |   |   |

… (235 more rows in the original file)

… (2 more sheets in the original file: Count history, 2023 check)

## L20\_class\_HCA\_memo\_2026.docx

[Open the file](output/L20_class_HCA_memo_2026.docx) · Word document, 112 KB

**Memo**

**To:** Victoria Ward, Pipeline Integrity Manager **From:** GIS **Cc:** Opal Gray **Date:** October 7, 2026

**Subject:** Line 20 class and HCA refresh, data as of October 1, 2026

Four stretches of Line 20 have gone up in class since 2023. On two of them, 4,001 ft in all, the pipe is not good for the new class at the MAOP we run. No deadline has passed yet. The first is **January 28, 2027, at Mill Pond Village in Smithfield**, and that is the one I would go after first. We have also gained five HCAs and lost one. The workbook has the full station tables and the building and site lists.

(picture)

The line by station. Bold is changed since 2023. The I-295 relocation in CL-10 added 616 ft of pipe; stations east of it did not change.

| **Ref**  | **Stations**         | **Pipe ft** | **Class** | **Most in a mile** | **Ref**   | **Stations**         | **Pipe ft** | **Class** | **Most in a mile**      |
|----------|----------------------|-------------|-----------|--------------------|-----------|----------------------|-------------|-----------|-------------------------|
| CL-1     | 0+00 to 66+76        | 6,676       | 1         | 5                  | **CL-8**  | **267+55 to 328+76** | 6,121       | **3**     | 59                      |
| CL-2     | 66+76 to 148+99      | 8,223       | 2         | 24                 | CL-9      | 328+76 to 365+83     | 3,707       | 2         | 30                      |
| CL-3     | 148+99 to 159+77     | 1,078       | 1         | 0                  | CL-10     | 365+83 to 397+92 AH  | 3,825       | 1         | 0                       |
| **CL-4** | **159+77 to 169+67** | 990         | **3**     | 0; camp            | CL-11     | 397+92 AH to 489+35  | 9,143       | 2         | 44                      |
| CL-5     | 169+67 to 187+15     | 1,403       | 1         | 0                  | **CL-12** | **489+35 to 533+15** | 4,380       | **3**     | 54                      |
| **CL-6** | **187+15 to 226+48** | 3,933       | **2**     | 11                 | CL-13     | 533+15 to 552+49     | 1,934       | 2         | 0, in a Class 2 cluster |
| CL-7     | 226+48 to 267+55     | 4,107       | 1         | 0                  | CL-14     | 552+49 to 657+29     | 10,480      | 3         | 276                     |

##### Where class went up, and what squares it up

[TABLE]

Dates are 24 months from the day the class changed, not from this study. The rest of the line keeps its 2023 class, and its pipe is good for it. Each confirmation also needs your finding that the pipe is in satisfactory condition.

##### Start with Mill Pond

It has the nearest date, and no new test can fix it. At 936 psig this pipe runs at 64% of SMYS, and the rule stops at 60% for a Class 3 confirmation. The 1988 test supports 790 psig. The most any new test could support is 876. (The 790 uses the lowest of four test spreads. Pull the 1988 charts; if the spread through here was higher, the number may come up.) I doubt 3,621 ft can be replaced by January 28, so I would **set MAOP at 790 by then and replace the pipe afterward**. We normally run 860 to 910, so Gas Control needs to tell us now whether the line can carry the winter at 790. Cutting the high side from above 267+55 down to Cedar Swamp would also cover Deer Run, below, which has the same pipe and test. I did not count on any relief from PHMSA's work on the class change rule, and I could not check where that stands.

At Pine Hollow, P-10 was tested for 4 hours in the yard before it went in. Confirming Class 3 takes 8 hours in place. The other ways out are to replace the 380 ft with 0.250 in. wall or better, or to lower MAOP to 574 psig; the regulator is set at 585 today.

##### HCAs and MCAs

| **Ref** | **Stations**     | **Pipe ft** | **What makes it an HCA**                                           | **Since 2023** |
|---------|------------------|-------------|--------------------------------------------------------------------|----------------|
| H-1     | 36+03 to 55+07   | 1,904       | Harvest Moon Farm field: 20 or more people on 52 days; 50 makes it | New            |
| H-2     | 65+56 to 80+45   | 1,489       | Group home, 178 Snake Hill Rd: six residents, all in wheelchairs   | New            |
| H-3     | 154+25 to 178+65 | 2,095       | Camp Waterman field and beach: 54 days                             | New            |
| H-4     | 292+40 to 303+25 | 1,085       | Mill Pond Village: 21 buildings in one circle                      | New; was MCA   |
| H-5     | 406+41 to 423+48 | 1,707       | Stillwater Brewing beer garden: about 80 days a season             | New; was MCA   |
| H-6     | 586+24 to 597+94 | 1,170       | Greenville Ave hotel                                               | Same           |
| H-7     | 602+26 to 614+02 | 1,176       | Atwood Gardens: 36 apartments plus houses                          | Same           |
| H-8     | 615+53 to 628+05 | 1,252       | Shun Pike warehouse                                                | Same           |
| H-9     | 635+16 to 643+72 | 856         | Hopkins Ave preschool                                              | Same           |

Farnum Manor (305+65 to 320+44) is no longer an HCA. It closed in November 2023. The five new HCAs need to go into the integrity management plan within a year.

There are 13 MCAs, 13,269 ft in all. M-1, M-2, M-5 and M-6 are what is left around the HCA changes, and M-4 moved with the 2024 relocation. The other eight are as they were in 2023.

| **Ref** | **Stations**        | **Pipe ft** | **What makes it one** | **Ref** | **Stations**     | **Pipe ft** | **What makes it one**          |
|---------|---------------------|-------------|-----------------------|---------|------------------|-------------|--------------------------------|
| M-1     | 286+23 to 292+40    | 617         | 5 or more buildings   | M-8     | 508+35 to 519+18 | 1,083       | 5 or more buildings            |
| M-2     | 303+25 to 317+41    | 1,416       | 5 or more buildings   | M-9     | 578+31 to 586+24 | 793         | 5 or more buildings            |
| M-3     | 342+02 to 357+31    | 1,529       | Putnam Pike (US 44)   | M-10    | 597+94 to 602+26 | 432         | 5 or more buildings            |
| M-4     | 379+87 to 400+37 BK | 2,050       | I-295, both roadways  | M-11    | 614+02 to 615+53 | 151         | 5 or more buildings            |
| M-5     | 405+63 to 406+41    | 78          | 5 or more buildings   | M-12    | 628+05 to 635+16 | 711         | 5 or more buildings            |
| M-6     | 423+48 to 444+50    | 2,102       | 5 or more buildings   | M-13    | 643+72 to 657+29 | 1,357       | Buildings; Hartford Ave (US 6) |
| M-7     | 498+22 to 507+72    | 950         | 5 or more buildings   |         |                  |             |                                |

##### Close to changing

- **Deer Run, 397+92 AH to 449+13 (5,121 ft).** 44 buildings; 46 makes it Class 3. The final inspection at 19 Deer Run Ln is booked for October 14, and number 21 is past insulation. When both have their certificates it is Class 3, on pipe that is not good at 936 psig, with 24 months to fix it. I would scope it with the Mill Pond job and ask Smithfield to tell us the day either is issued.

- **Bright Harbor Adult Day Health, near 431+75.** Frail clients, 433.1 ft from the mapped pipe against a 422.2 ft radius. The map there is only good to 25 ft. I left it out of the HCA table, but I would have the pipe located and surveyed before November 5. If it is 11 ft closer, we have another HCA of roughly 870 to 1,140 ft.

- **Log Road Plaza, Ridgeline Engineering and the Stillwater taproom, 412+86 to 440+45.** Each would turn Class 3 with 20 people inside five days a week for ten weeks. The plaza peaks at 17 with a suite empty. The other two pass 20 three days a week.

##### Judgment calls

- **The plaza counts as one building, not six suites.** The rule splits out dwellings only. Counting suites would make Deer Run Class 3 today.

- **Absalona Hill Rd is Class 2 by one.** The photo layer calls the 11th building a garage, but the town issued a certificate for it as an apartment.

- **Camp Waterman is exactly at the line.** July 3 was closed, which leaves ten full weeks, and ten is the test. It plans the same season in 2027.

- **The beer garden rests on nine counts from August and September.** I took the rest of the May to October season as similar.

- **Three homes finished after the April flight are counted** from their certificates and 911 points. 117 Log Rd, razed in July, is not. Farnum Manor still counts as a building because it is standing.
