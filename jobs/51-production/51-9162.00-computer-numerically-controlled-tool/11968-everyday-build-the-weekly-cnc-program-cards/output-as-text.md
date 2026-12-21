# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## NC-F07\_WK17.xlsx

[Open the file](output/NC-F07_WK17.xlsx) · Excel workbook, 16 KB

**Sheet: VM3**

| ATWELLS SPRINKLER &amp; VALVE CO.   PROGRAM LOAD SHEET |   |   |   |   |   |   |   | Form NC-F07  Rev 2 |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Machine |   | VM3 | Control | FANUC 21i-MB |   | Week | 17   (04/20 to 04/24/2026) |   |   |   |
| Prepared by |   |   | Date | 04/16/2026 |   | Directory dated | 04/16/2026  06:41 |   |   |   |
| A.  CLEAR FIRST |   |   |   |   |   |   |   |   |   |   |
| Line | O-number | Part No | Op | Type | Version | Comment / description | Chars | Reason | Punch out first? (Y/N) | Done |
| 1 | O4362 | 781-0036 | 20 | MAIN | D-01 | BODY, INSP TEST VALVE 1 IN | 1769 | New version D-02 | N |   |
| 2 | O4113 | 722-0112 | 10 | MAIN | E-01 | CLAPPER 6 IN | 2011 | New version E-02 | N |   |
| 3 | O4115 | 722-0112 | 10 | SUB | E-01 | CLAPPER 6 IN | 156 | New version E-02 | N |   |
| 4 | O7210 | COMMON | -- | COMMON | A-01 | 1/4 NPT THD MILL | 190 | New version A-02 | N |   |
| 5 | O0017 | -- | -- | -- | -- | TEST CUT JL | 412 | Make room, loaded 11/02/23, not in library | Y |   |
| 6 | O4042 | 752-0042 | 20 | MAIN | B-01 | SEAT RING, BRONZE 3 IN | 1930 | Make room, loaded 03/12/24, edited | Y |   |
| 7 | O4116 | 722-0114 | 10 | MAIN | B-02 | CLAPPER 8 IN | 1880 | Make room, loaded 08/06/24 | N |   |
| 8 | O4118 | 722-0114 | 10 | SUB | B-02 | CLAPPER 8 IN | 149 | Make room, loaded 08/06/24 | N |   |
| 9 | O4117 | 722-0114 | 20 | MAIN | B-01 | CLAPPER 8 IN | 6733 | Make room, loaded 08/08/24 | N |   |
| B.  LOAD FROM CARD   (mains in run order, then subs by number) |   |   |   |   |   |   |   |   |   |   |
| Line | O-number | Part No | Op | Type | Version | Comment / description | Chars | Called by | Card file name | Done |
| 1 | O4110 | 722-0110 | 10 | MAIN | E-04 | CLAPPER 4 IN | 1809 | -- | O4110.NC |   |
| 2 | O4111 | 722-0110 | 20 | MAIN | E-02 | CLAPPER 4 IN | 3651 | -- | O4111.NC |   |
| 3 | O4320 | 790-0021 | 10 | MAIN | C-01 | GAUGE BLOCK, 2 PORT 1/4 NPT | 1401 | -- | O4320.NC |   |
| 4 | O4362 | 781-0036 | 20 | MAIN | D-02 | BODY, INSP TEST VALVE 1 IN | 1612 | -- | O4362.NC |   |
| 5 | O4113 | 722-0112 | 10 | MAIN | E-02 | CLAPPER 6 IN | 1841 | -- | O4113.NC |   |
| 6 | O4114 | 722-0112 | 20 | MAIN | E-01 | CLAPPER 6 IN | 5279 | -- | O4114.NC |   |
| 7 | O4112 | 722-0110 | 10 | SUB | E-04 | CLAPPER 4 IN | 150 | O4110 | O4112.NC |   |
| 8 | O4115 | 722-0112 | 10 | SUB | E-02 | CLAPPER 6 IN | 153 | O4113 | O4115.NC |   |
| 9 | O4321 | 790-0021 | 10 | SUB | C-01 | GAUGE BLOCK, 2 PORT 1/4 NPT | 84 | O4320 | O4321.NC |   |
| 10 | O4322 | 790-0021 | 10 | SUB | C-01 | GAUGE BLOCK, 2 PORT 1/4 NPT | 58 | O4320 | O4322.NC |   |
| 11 | O4323 | 790-0021 | 10 | SUB | C-01 | GAUGE BLOCK, 2 PORT 1/4 NPT | 99 | O4320 | O4323.NC |   |
| 12 | O7210 | COMMON | -- | COMMON | A-02 | 1/4 NPT THD MILL | 193 | O4323 | O7210.NC |   |
| C.  ALREADY ON CONTROL, LEAVE |   |   |   |   |   |   |   |   |   |   |
| Line | O-number | Part No | Op | Type | Version | Comment / description | Chars | Called by |   | OK |
| 1 | O4044 | 752-0044 | 20 | MAIN | B-02 | SEAT RING, BRONZE 4 IN | 1916 | -- |   |   |
| 2 | O4361 | 781-0036 | 10 | MAIN | D-01 | BODY, INSP TEST VALVE 1 IN | 2503 | -- |   |   |
| 3 | O7212 | COMMON | -- | COMMON | A-02 | 1/2 NPT THD MILL | 192 | O4362 |   |   |
| 4 | O7215 | COMMON | -- | COMMON | A-02 | 1 NPT THD MILL | 192 | O4361 |   |   |
| D.  MEMORY (characters) |   |   |   |   |   |   |   |   |   |   |
| Capacity |   |   | 64000 |   |   | Operator | Jorge |   |   |   |
| Used now |   |   | 56607 |   |   |   |   |   |   |   |
| Cleared |   |   | 15230 |   |   | Date / shift loaded |   |   |   |   |
| Loaded |   |   | 16330 |   |   |   |   |   |   |   |
| Used after |   |   | 57707 |   |   | Notes |   |   |   |   |
| Free after |   |   | 6293 |   |   | 1. Before you start, check the DNC directory: 41 programs, 56,607 used. If it differs, stop and call NC Programming. |   |   |   |   |
|   |   |   |   |   |   | 2. Punch O0017, O4042 out to HOLD over DNC before clearing. |   |   |   |   |
|   |   |   |   |   |   | 3. Clear every line in A before loading B. Replace is off, so an old number blocks the new one. |   |   |   |   |
|   |   |   |   |   |   | 4. O4044 (4 in seat rings, running) matches the library. Do not clear or reload it. |   |   |   |   |
|   |   |   |   |   |   | 5. Leave everything not listed in A, including all 8000 and 9000 numbers. |   |   |   |   |
|   |   |   |   |   |   | 6. When done, the directory should show 44 programs, 57,707 used. |   |   |   |   |

**Sheet: VM5**

| ATWELLS SPRINKLER &amp; VALVE CO.   PROGRAM LOAD SHEET |   |   |   |   |   |   |   | Form NC-F07  Rev 2 |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Machine |   | VM5 | Control | FANUC 0i-MD |   | Week | 17   (04/20 to 04/24/2026) |   |   |   |
| Prepared by |   |   | Date | 04/16/2026 |   | Directory dated | 04/16/2026  06:44 |   |   |   |
| A.  CLEAR FIRST |   |   |   |   |   |   |   |   |   |   |
| Line | O-number | Part No | Op | Type | Version | Comment / description | Chars | Reason | Punch out first? (Y/N) | Done |
| 1 | O4231 | 714-0231 | 10 | MAIN | D-03 | BODY, ALARM CHECK VALVE 4 IN | 1973 | Edited at control, same version | Y |   |
| 2 | O4232 | 714-0231 | 20 | MAIN | D-02 | BODY, ALARM CHECK VALVE 4 IN | 2715 | New version D-03 | N |   |
| 3 | O4234 | 714-0233 | 20 | MAIN | C-01 | BODY, ALARM CHECK VALVE 6 IN | 2719 | New version C-02 | N |   |
| 4 | O4512 | 765-0012 | 10 | MAIN | A-01 | COVER, RETARD CHAMBER | 2346 | New version A-02 | N |   |
| 5 | O7060 | COMMON | -- | COMMON | A-01 | 6IN CL150 8H 9.50BC | 244 | New version A-02 | N |   |
| 6 | O7140 | COMMON | -- | COMMON | A-01 | 4IN COVER 8H 7.00BC | 218 | New version A-02 | N |   |
| B.  LOAD FROM CARD   (mains in run order, then subs by number) |   |   |   |   |   |   |   |   |   |   |
| Line | O-number | Part No | Op | Type | Version | Comment / description | Chars | Called by | Card file name | Done |
| 1 | O4231 | 714-0231 | 10 | MAIN | D-03 | BODY, ALARM CHECK VALVE 4 IN | 1964 | -- | O4231.NC |   |
| 2 | O4232 | 714-0231 | 20 | MAIN | D-03 | BODY, ALARM CHECK VALVE 4 IN | 2583 | -- | O4232.NC |   |
| 3 | O4234 | 714-0233 | 20 | MAIN | C-02 | BODY, ALARM CHECK VALVE 6 IN | 2587 | -- | O4234.NC |   |
| 4 | O4512 | 765-0012 | 10 | MAIN | A-02 | COVER, RETARD CHAMBER | 2273 | -- | O4512.NC |   |
| 5 | O4507 | 731-0107 | 10 | MAIN | D-01 | COVER, DELUGE VALVE 6 IN | 2096 | -- | O4507.NC |   |
| 6 | O7060 | COMMON | -- | COMMON | A-02 | 6IN CL150 8H 9.50BC | 279 | O4233, O4234 | O7060.NC |   |
| 7 | O7140 | COMMON | -- | COMMON | A-02 | 4IN COVER 8H 7.00BC | 253 | O4505 | O7140.NC |   |
| 8 | O7160 | COMMON | -- | COMMON | A-02 | 6IN COVER 10H 9.25BC | 307 | O4507 | O7160.NC |   |
| 9 | O7213 | COMMON | -- | COMMON | A-01 | 3/4 NPT THD MILL | 193 | O4512 | O7213.NC |   |
| C.  ALREADY ON CONTROL, LEAVE |   |   |   |   |   |   |   |   |   |   |
| Line | O-number | Part No | Op | Type | Version | Comment / description | Chars | Called by |   | OK |
| 1 | O4505 | 731-0105 | 10 | MAIN | B-02 | COVER, DELUGE VALVE 4 IN | 2202 | -- |   |   |
| 2 | O4233 | 714-0233 | 10 | MAIN | C-01 | BODY, ALARM CHECK VALVE 6 IN | 1968 | -- |   |   |
| 3 | O7040 | COMMON | -- | COMMON | A-02 | 4IN CL150 8H 7.50BC | 279 | O4231, O4232 |   |   |
| 4 | O7210 | COMMON | -- | COMMON | A-02 | 1/4 NPT THD MILL | 193 | O4232, O4234 |   |   |
| 5 | O7212 | COMMON | -- | COMMON | A-02 | 1/2 NPT THD MILL | 192 | O4505, O4507, O4512 |   |   |
| D.  MEMORY (characters) |   |   |   |   |   |   |   |   |   |   |
| Capacity |   |   | 512000 |   |   | Operator | Austin |   |   |   |
| Used now |   |   | 47818 |   |   |   |   |   |   |   |
| Cleared |   |   | 10215 |   |   | Date / shift loaded |   |   |   |   |
| Loaded |   |   | 12535 |   |   |   |   |   |   |   |
| Used after |   |   | 50138 |   |   | Notes |   |   |   |   |
| Free after |   |   | 461862 |   |   | 1. Before you start, check the DNC directory: 34 programs, 47,818 used. If it differs, stop and call NC Programming. |   |   |   |   |
|   |   |   |   |   |   | 2. Punch O4231 out to HOLD over DNC before clearing. |   |   |   |   |
|   |   |   |   |   |   | 3. Clear every line in A before loading B. Replace is off, so an old number blocks the new one. |   |   |   |   |
|   |   |   |   |   |   | 4. O4231 runs first Monday. Somebody edited the old copy. Check with NC Programming before running OP10. |   |   |   |   |
|   |   |   |   |   |   | 5. Leave everything not listed in A, including all 8000 and 9000 numbers. |   |   |   |   |
|   |   |   |   |   |   | 6. When done, the directory should show 37 programs, 50,138 used. |   |   |   |   |

**Sheet: VM7**

| ATWELLS SPRINKLER &amp; VALVE CO.   PROGRAM LOAD SHEET |   |   |   |   |   |   |   | Form NC-F07  Rev 2 |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Machine |   | VM7 | Control | HAAS NGC |   | Week | 17   (04/20 to 04/24/2026) |   |   |   |
| Prepared by |   |   | Date | 04/16/2026 |   | Directory dated | 04/16/2026  06:47 |   |   |   |
| A.  CLEAR FIRST |   |   |   |   |   |   |   |   |   |   |
| Line | O-number | Part No | Op | Type | Version | Comment / description | Chars | Reason | Punch out first? (Y/N) | Done |
| 1 | O14235 | 714-0235 | 10 | MAIN | B-01 | BODY, ALARM CHECK VALVE 8 IN | 2008 | New version B-02 | N |   |
| 2 | O14236 | 714-0235 | 20 | MAIN | B-01 | BODY, ALARM CHECK VALVE 8 IN | 2674 | New version B-02 | N |   |
| 3 | O14612 | 760-0018 | 20 | MAIN | G-01 | MANIFOLD, TEST AND DRAIN 2 IN | 1925 | New version G-02, edited at control | Y |   |
| 4 | O07080 | COMMON | -- | COMMON | A-01 | 8IN CL150 8H 11.75BC | 246 | New version A-02 | N |   |
| B.  LOAD FROM CARD   (mains in run order, then subs by number) |   |   |   |   |   |   |   |   |   |   |
| Line | O-number | Part No | Op | Type | Version | Comment / description | Chars | Called by | Card file name | Done |
| 1 | O14235 | 714-0235 | 10 | MAIN | B-02 | BODY, ALARM CHECK VALVE 8 IN | 1920 | -- | O14235.nc |   |
| 2 | O14236 | 714-0235 | 20 | MAIN | B-02 | BODY, ALARM CHECK VALVE 8 IN | 2534 | -- | O14236.nc |   |
| 3 | O14509 | 731-0109 | 10 | MAIN | C-01 | COVER, DELUGE VALVE 8 IN | 2116 | -- | O14509.nc |   |
| 4 | O14612 | 760-0018 | 20 | MAIN | G-02 | MANIFOLD, TEST AND DRAIN 2 IN | 1770 | -- | O14612.nc |   |
| 5 | O14709 | 770-0009 | 10 | MAIN | A-01 | HEADER, PUMP TEST 4 OUTLET | 3933 | -- | O14709.nc |   |
| 6 | O14710 | 770-0009 | 20 | MAIN | A-01 | HEADER, PUMP TEST 4 OUTLET | 1923 | -- | O14710.nc |   |
| 7 | O07025 | COMMON | -- | COMMON | A-01 | 2.5IN CL150 4H 5.50BC | 179 | O14709 | O07025.nc |   |
| 8 | O07080 | COMMON | -- | COMMON | A-02 | 8IN CL150 8H 11.75BC | 281 | O14235, O14236 | O07080.nc |   |
| 9 | O07180 | COMMON | -- | COMMON | A-01 | 8IN COVER 12H 11.5BC | 284 | O14237, O14509 | O07180.nc |   |
| C.  ALREADY ON CONTROL, LEAVE |   |   |   |   |   |   |   |   |   |   |
| Line | O-number | Part No | Op | Type | Version | Comment / description | Chars | Called by |   | OK |
| 1 | O14237 | 714-0235 | 30 | MAIN | B-01 | BODY, ALARM CHECK VALVE 8 IN | 1459 | -- |   |   |
| 2 | O14610 | 760-0018 | 10 | MAIN | G-01 | MANIFOLD, TEST AND DRAIN 2 IN | 1697 | -- |   |   |
| 3 | O07060 | COMMON | -- | COMMON | A-02 | 6IN CL150 8H 9.50BC | 280 | O14710 |   |   |
| 4 | O07210 | COMMON | -- | COMMON | A-02 | 1/4 NPT THD MILL | 194 | O14236, O14610 |   |   |
| 5 | O07212 | COMMON | -- | COMMON | A-02 | 1/2 NPT THD MILL | 193 | O14509, O14610 |   |   |
| 6 | O14611 | 760-0018 | 10 | SUB | G-01 | MANIFOLD, TEST AND DRAIN 2 IN | 82 | O14610 |   |   |
| D.  MEMORY (characters) |   |   |   |   |   |   |   |   |   |   |
| Capacity |   |   | 1000000000 |   |   | Operator | Anna |   |   |   |
| Used now |   |   | 37606 |   |   |   |   |   |   |   |
| Cleared |   |   | 6853 |   |   | Date / shift loaded |   |   |   |   |
| Loaded |   |   | 14940 |   |   |   |   |   |   |   |
| Used after |   |   | 45693 |   |   | Notes |   |   |   |   |
| Free after |   |   | 999954307 |   |   | 1. Before you start, check the DNC directory: 32 programs, 37,606 used. If it differs, stop and call NC Programming. |   |   |   |   |
|   |   |   |   |   |   | 2. Punch O14612 out to HOLD over DNC before clearing. |   |   |   |   |
|   |   |   |   |   |   | 3. Clear every line in A before loading B. Replace is off, so an old number blocks the new one. |   |   |   |   |
|   |   |   |   |   |   | 4. O14612 runs Thursday. Somebody edited the old copy. Check with NC Programming before running OP20. |   |   |   |   |
|   |   |   |   |   |   | 5. Leave everything not listed in A, including all 8000 and 9000 numbers. |   |   |   |   |
|   |   |   |   |   |   | 6. When done, the directory should show 37 programs, 45,693 used. |   |   |   |   |

## WK17\_CARDS.zip

[Open the file](output/WK17_CARDS.zip) · ZIP archive, 17 KB

```
VM3/O4110.NC  (1,813 bytes)
VM3/O4111.NC  (3,655 bytes)
VM3/O4320.NC  (1,405 bytes)
VM3/O4362.NC  (1,616 bytes)
VM3/O4113.NC  (1,845 bytes)
VM3/O4114.NC  (5,283 bytes)
VM3/O4112.NC  (154 bytes)
VM3/O4115.NC  (157 bytes)
VM3/O4321.NC  (88 bytes)
VM3/O4322.NC  (62 bytes)
VM3/O4323.NC  (103 bytes)
VM3/O7210.NC  (197 bytes)
VM5/O4231.NC  (1,968 bytes)
VM5/O4232.NC  (2,587 bytes)
VM5/O4234.NC  (2,591 bytes)
VM5/O4512.NC  (2,277 bytes)
VM5/O4507.NC  (2,100 bytes)
VM5/O7060.NC  (283 bytes)
VM5/O7140.NC  (257 bytes)
VM5/O7160.NC  (311 bytes)
VM5/O7213.NC  (197 bytes)
VM7/O14235.nc  (2,034 bytes)
VM7/O14236.nc  (2,678 bytes)
VM7/O14509.nc  (2,252 bytes)
VM7/O14612.nc  (1,875 bytes)
VM7/O14709.nc  (4,163 bytes)
VM7/O14710.nc  (2,037 bytes)
VM7/O07025.nc  (193 bytes)
VM7/O07080.nc  (300 bytes)
VM7/O07180.nc  (306 bytes)
```
