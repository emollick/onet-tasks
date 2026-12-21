# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## WolfCr\_load.xlsx

[Open the file](output/WolfCr_load.xlsx) · Excel workbook, 41 KB

**Sheet: LAYOUT**

| Cruise load file layout, version 6 (M. Stone, Jan 2026) |   |   |   |
|---|---|---|---|
| The loader reads PLOT, TREE and REGEN from row 2 down. Do not rename sheets, or add, drop or reorder columns. Values only, no formulas. |   |   |   |
| Blank means not measured or does not apply. Do not type 0, 99 or N/A for a missing value. |   |   |   |
| LOG and LAYOUT are not loaded. LOG is for people to read. |   |   |   |
| SHEET | FIELD | FORM | MEANING |
| PLOT | (rows) |   | One row for every plot on the grid list, whether or not it was put in. |
| PLOT | STAND, PLOT | integer | From the grid list. |
| PLOT | PLOT\_TYPE | M / C | Measure or count. |
| PLOT | PLOT\_STATUS | T / Z / X | T = plot put in, trees in.  Z = plot put in, no trees in.  X = no plot.  The compile divides by T + Z.  For X, leave the fields after this one blank, except REMARK. |
| PLOT | CRUISE\_DATE | date | Date of the cruise. |
| PLOT | CRUISER | 2 letters | Initials. |
| PLOT | BAF | number | Basal area factor the plot was cruised with, sq ft per acre per tree. |
| PLOT | SLOPE | integer | Percent. |
| PLOT | ASPECT | integer 1-360 | Degrees from true north. Blank if none was taken. |
| TREE | (rows) |   | In-trees only. No rows for Z or X plots. |
| TREE | TREE\_NO | integer | Line number on the card. Anything without its own line takes the next number after the last line used. On count plots number the rows 1, 2, 3. |
| TREE | REC\_TYPE | M / C | M = measured tree. C = count only. A plot can have both. Loader rejects an M row with no DBH. Loader rejects a C row with anything in DBH through AGE\_BH. |
| TREE | SPP | DF WH RC GF RA BM | Douglas-fir, western hemlock, western redcedar, grand fir, red alder, bigleaf maple. |
| TREE | STATUS | L / D | Live or dead. |
| TREE | TREE\_CNT | integer, 1 or more | Number of trees this row carries into the per-acre expansion. Never blank. On C rows use one row per species. |
| TREE | DBH | 0.0 | Inches. |
| TREE | HT | integer | Total height to the tip, feet. |
| TREE | HT\_BRK | integer | Height to the break on a broken-top tree, feet. |
| TREE | CR | integer | Crown ratio, percent. |
| TREE | DEFECT | integer | Percent. |
| TREE | DG10 | 0.0 | Diameter growth over the last 10 years at breast height, inside bark, inches. |
| TREE | AGE\_BH | integer | Ring count at breast height, bark to pith. |
| REGEN | (rows) |   | Measure plots with status T or Z. One row per species and size class with a tally. If the regen plot was empty, one row with SPP = NONE, SIZE blank, COUNT 0. |
| REGEN | SIZE | 1 / 2 | 1 = 0.5 to 4.5 ft tall.  2 = over 4.5 ft tall and under 5.5 in. DBH. |
| REGEN | COUNT | integer | Trees on the 1/100 acre plot. Not expanded. |

**Sheet: PLOT**

| STAND | PLOT | PLOT\_TYPE | PLOT\_STATUS | CRUISE\_DATE | CRUISER | BAF | SLOPE | ASPECT | REMARK |
|---|---|---|---|---|---|---|---|---|---|
| 21 | 1 | M | T | 2026-04-13 | BS | 40 | 20 | 130 |   |
| 21 | 2 | C | T | 2026-04-13 | BS | 40 | 35 | 278 |   |
| 21 | 3 | M | T | 2026-04-13 | BS | 40 | 35 | 215 |   |
| 21 | 4 | C | T | 2026-04-13 | BS | 40 | 2 |   |   |
| 21 | 5 | M | T | 2026-04-13 | BS | 40 | 55 | 185 |   |
| 21 | 6 | C | T | 2026-04-13 | BS | 40 | 35 | 353 |   |
| 21 | 7 | M | T | 2026-04-13 | BS | 40 | 20 | 352 |   |
| 21 | 8 | C | T | 2026-04-13 | BS | 40 | 15 | 264 | on skid rd |
| 21 | 9 | M | T | 2026-04-14 | BS | 40 | 50 | 141 |   |
| 21 | 10 | C | T | 2026-04-14 | BS | 40 | 60 | 186 |   |
| 21 | 11 | M | T | 2026-04-14 | BS | 40 | 35 | 256 |   |
| 21 | 12 | C | Z | 2026-04-14 | BS | 40 | 60 | 345 | landing. nothing in |
| 21 | 13 | M | T | 2026-04-14 | BS | 40 | 15 | 59 |   |
| 21 | 14 | C | T | 2026-04-14 | BS | 40 | 65 | 62 |   |
| 21 | 15 | M | T | 2026-04-14 | BS | 40 | 3 |   |   |
| 21 | 16 | C | T | 2026-04-14 | BS | 40 | 25 | 51 |   |
| 22 | 17 | M | T | 2026-04-14 | KM | 40 | 35 | 59 |   |
| 22 | 18 | C | T | 2026-04-14 | KM | 40 | 50 | 214 |   |
| 22 | 19 | M | T | 2026-04-14 | KM | 40 | 25 | 107 |   |
| 22 | 20 | C | T | 2026-04-14 | KM | 40 | 40 | 179 |   |
| 22 | 21 | M | T | 2026-04-14 | KM | 40 | 55 | 319 |   |
| 22 | 22 | C | T | 2026-04-14 | KM | 40 | 30 | 181 |   |
| 22 | 23 | M | T | 2026-04-15 | KM | 40 | 15 | 111 |   |
| 22 | 24 | C | T | 2026-04-15 | KM | 40 | 65 | 174 |   |
| 22 | 25 | M | T | 2026-04-15 | KM | 40 | 65 | 200 |   |
| 22 | 26 | C | T | 2026-04-15 | KM | 40 | 25 | 6 |   |
| 22 | 27 | M | T | 2026-04-15 | KM | 40 | 65 | 188 |   |
| 22 | 28 | C | T | 2026-04-16 | KM | 20 | 20 | 80 | BAF 20 used, sheet says 40 |
| 22 | 29 | M | T | 2026-04-16 | KM | 20 | 45 | 244 | BAF 20 used, card says 40 |
| 22 | 30 | C | T | 2026-04-16 | KM | 20 | 45 | 238 | windthrow; BAF 20 used, sheet says 40 |
| 22 | 31 | M | T | 2026-04-16 | KM | 20 | 30 | 332 | Card is numbered 29; plot 31 by GPS and elevation; BAF 20 used, card says 40 |
| 22 | 32 | C | T | 2026-04-16 | KM | 20 | 50 | 176 | BAF 20 used, sheet says 40 |
| 22 | 33 | M | T | 2026-04-16 | KM | 20 | 20 | 284 | BAF 20 used, card says 40 |
| 22 | 34 | C | T | 2026-04-16 | KM | 20 | 25 | 169 | BAF 20 used, sheet says 40 |
| 22 | 35 | M | T | 2026-04-16 | KM | 20 | 50 | 160 | BAF 20 used, card says 40 |
| 22 | 36 | C | T | 2026-04-16 | KM | 20 | 50 | 127 | BAF 20 used, sheet says 40 |
| 23 | 37 | M | T | 2026-04-20 | JG | 20 | 30 | 120 |   |
| 23 | 38 | C | T | 2026-04-20 | JG | 20 | 45 | 293 |   |
| 23 | 39 | M | T | 2026-04-20 | JG | 20 | 55 | 61 |   |
| 23 | 40 | C | X |   |   |   |   |   | Not done, creek too high to cross |
| 23 | 41 | M | T | 2026-04-20 | JG | 20 | 65 | 87 |   |
| 23 | 42 | C | T | 2026-04-20 | JG | 20 | 20 | 246 |   |
| 23 | 43 | M | T | 2026-04-15 | BS | 20 | 60 | 170 |   |
| 23 | 44 | C | T | 2026-04-15 | BS | 20 | 50 | 18 |   |
| 23 | 45 | M | T | 2026-04-15 | BS | 20 | 25 | 296 |   |
| 23 | 46 | C | T | 2026-04-15 | BS | 20 | 45 | 37 |   |
| 23 | 47 | M | Z | 2026-04-15 | BS | 20 | 15 | 164 | No in trees. Salmonberry opening. |
| 23 | 48 | C | T | 2026-04-15 | BS | 20 | 20 | 109 |   |
| 23 | 49 | M | T | 2026-04-15 | BS | 20 | 30 | 218 |   |
| 23 | 50 | C | T | 2026-04-15 | BS | 20 | 15 | 126 |   |
| 24 | 51 | M | T | 2026-04-21 | JG | 54.4 | 65 | 129 |   |
| 24 | 52 | C | T | 2026-04-21 | JG | 54.4 | 20 | 314 |   |
| 24 | 53 | M | T | 2026-04-21 | JG | 54.4 | 15 | 7 |   |
| 24 | 54 | C | T | 2026-04-21 | JG | 54.4 | 65 | 144 |   |
| 24 | 55 | M | T | 2026-04-21 | JG | 54.4 | 30 | 259 |   |
| 24 | 56 | C | T | 2026-04-21 | JG | 54.4 | 40 | 73 |   |
| 24 | 57 | M | T | 2026-04-21 | JG | 54.4 | 25 | 29 |   |
| 24 | 58 | C | Z | 2026-04-21 | JG | 54.4 | 60 | 3 |   |
| 24 | 59 | M | T | 2026-04-22 | JG | 54.4 | 50 | 298 |   |

… (7 more rows in the original file)

**Sheet: TREE**

| STAND | PLOT | TREE\_NO | REC\_TYPE | SPP | STATUS | TREE\_CNT | DBH | HT | HT\_BRK | CR | DEFECT | DG10 | AGE\_BH | REMARK |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 21 | 1 | 1 | M | DF | L | 1 | 28.2 | 132 |   | 20 | 0 | 1.3 | 65 |   |
| 21 | 1 | 2 | M | WH | L | 2 | 26.1 | 132 |   | 40 | 0 |   |   | W, counted twice |
| 21 | 1 | 3 | M | WH | L | 1 | 23.9 | 128 |   | 40 | 0 |   |   |   |
| 21 | 1 | 5 | M | DF | L | 1 | 16.8 | 116 |   | 30 | 5 |   |   |   |
| 21 | 1 | 6 | M | DF | L | 1 | 22.1 | 128 |   | 30 | 5 |   |   |   |
| 21 | 1 | 7 | M | WH | L | 1 | 30.4 |   |   | 60 | 0 |   |   |   |
| 21 | 1 | 8 | M | DF | L | 2 | 19.8 |   |   | 50 | 0 |   |   | borderline, in; W, counted twice |
| 21 | 1 | 9 | M | DF | L | 1 | 33 |   |   | 40 | 0 | 0.9 | 55 |   |
| 21 | 2 | 1 | C | DF | L | 6 |   |   |   |   |   |   |   | 1 of 5 is walkthrough, counted twice |
| 21 | 2 | 2 | C | WH | L | 1 |   |   |   |   |   |   |   |   |
| 21 | 2 | 3 | C | RA | L | 1 |   |   |   |   |   |   |   |   |
| 21 | 3 | 1 | M | DF | L | 1 | 27.1 | 134 |   | 40 | 0 | 1.8 | 59 |   |
| 21 | 3 | 2 | M | DF | L | 1 | 20.8 | 124 |   | 50 | 5 |   |   |   |
| 21 | 3 | 3 | M | DF | L | 1 | 17.6 | 116 |   | 60 | 5 |   |   |   |
| 21 | 3 | 4 | M | WH | L | 1 | 22.9 | 126 |   | 40 | 0 |   |   |   |
| 21 | 3 | 5 | M | DF | L | 1 | 16.1 |   |   | 40 | 0 | 1.6 | 58 |   |
| 21 | 3 | 6 | M | WH | L | 1 | 32.4 | 154 |   | 20 | 0 |   |   |   |
| 21 | 3 | 7 | M | WH | L | 1 | 21.1 |   |   | 60 | 0 |   |   |   |
| 21 | 3 | 8 | M | DF | L | 1 | 17.6 |   |   | 30 | 0 |   |   | borderline, in |
| 21 | 4 | 1 | C | DF | L | 4 |   |   |   |   |   |   |   |   |
| 21 | 5 | 1 | M | DF | L | 1 | 19.8 | 108 |   | 30 | 0 | 1.1 | 61 |   |
| 21 | 5 | 2 | M | RA | L | 1 | 16.5 | 82 |   | 50 | 0 |   |   |   |
| 21 | 5 | 3 | M | GF | L | 1 | 24.9 | 128 |   | 40 | 0 | 1 | 61 |   |
| 21 | 5 | 5 | M | DF | L | 1 | 19.9 |   |   | 40 | 5 |   |   |   |
| 21 | 5 | 6 | M | DF | L | 1 | 23.5 |   |   | 40 | 0 |   |   |   |
| 21 | 5 | 7 | M | DF | D | 1 | 23.1 | 144 |   |   | 20 |   |   |   |
| 21 | 6 | 1 | C | DF | L | 4 |   |   |   |   |   |   |   |   |
| 21 | 6 | 2 | C | WH | L | 1 |   |   |   |   |   |   |   |   |
| 21 | 7 | 1 | M | DF | L | 1 | 29.8 | 139 |   | 40 | 20 | 1.2 | 61 |   |
| 21 | 7 | 2 | M | DF | L | 1 | 18.2 | 116 |   | 30 | 0 |   |   |   |
| 21 | 7 | 3 | M | DF | L | 1 | 18.1 |   |   | 60 | 0 |   |   |   |
| 21 | 7 | 4 | M | BM | L | 1 | 17.9 | 78 |   | 50 | 0 |   |   |   |
| 21 | 7 | 5 | M | DF | L | 1 | 14.3 | 94 |   | 50 | 0 |   |   |   |
| 21 | 7 | 6 | M | DF | L | 1 | 18.4 |   | 72 | 30 | 0 |   |   | BT |
| 21 | 7 | 7 | M | DF | L | 1 | 19.6 | 120 |   | 50 | 0 |   |   |   |
| 21 | 7 | 8 | M | WH | L | 1 | 24.5 | 119 |   | 60 | 0 |   |   |   |
| 21 | 8 | 1 | C | DF | L | 5 |   |   |   |   |   |   |   |   |
| 21 | 8 | 2 | C | WH | L | 1 |   |   |   |   |   |   |   |   |
| 21 | 9 | 1 | M | DF | L | 1 | 14.8 | 110 |   | 20 | 5 | 1.5 | 63 |   |
| 21 | 9 | 2 | M | DF | L | 1 | 15.5 | 102 |   | 20 | 0 |   |   |   |
| 21 | 9 | 3 | M | DF | L | 1 | 18.4 |   |   | 60 | 0 |   |   |   |
| 21 | 9 | 4 | M | DF | L | 1 | 22.1 | 122 |   | 30 | 15 | 1.6 | 61 |   |
| 21 | 9 | 5 | M | DF | L | 1 | 25.5 | 128 |   | 60 | 15 |   |   |   |
| 21 | 9 | 6 | M | DF | L | 1 | 21 | 127 |   | 40 | 0 |   |   |   |
| 21 | 9 | 7 | M | RA | L | 1 | 20.7 | 98 |   | 30 | 10 |   |   |   |
| 21 | 10 | 1 | C | DF | L | 1 |   |   |   |   |   |   |   |   |
| 21 | 10 | 2 | C | WH | L | 1 |   |   |   |   |   |   |   |   |
| 21 | 10 | 3 | C | GF | L | 3 |   |   |   |   |   |   |   |   |
| 21 | 10 | 4 | C | RA | L | 1 |   |   |   |   |   |   |   |   |
| 21 | 11 | 1 | M | DF | L | 1 | 19.7 | 126 |   | 30 | 5 | 1.3 | 59 |   |
| 21 | 11 | 2 | M | DF | L | 1 | 20.7 | 135 |   | 40 | 0 |   |   |   |
| 21 | 11 | 3 | M | DF | L | 1 | 19.1 |   |   | 30 | 0 |   |   |   |
| 21 | 11 | 4 | M | DF | L | 1 | 19.6 | 123 |   | 40 | 0 |   |   |   |
| 21 | 11 | 5 | M | DF | L | 1 | 25.9 |   |   | 60 | 15 |   |   |   |
| 21 | 11 | 7 | M | DF | L | 1 | 25.6 | 141 |   | 60 | 0 | 1.5 |   | age 52+, rot, core short of pith |
| 21 | 13 | 1 | M | DF | L | 1 | 24.1 | 120 |   | 20 | 0 | 1.3 | 64 |   |
| 21 | 13 | 2 | M | DF | L | 1 | 25.7 | 141 |   | 40 | 10 |   |   |   |
| 21 | 13 | 3 | M | DF | L | 1 | 29.5 | 159 |   | 30 | 0 |   |   |   |
| 21 | 13 | 4 | M | DF | D | 1 | 20 | 126 |   |   | 15 |   |   |   |

… (235 more rows in the original file)

**Sheet: REGEN**

| STAND | PLOT | SPP | SIZE | COUNT |
|---|---|---|---|---|
| 21 | 1 | DF | 1 | 3 |
| 21 | 1 | WH | 1 | 13 |
| 21 | 1 | WH | 2 | 5 |
| 21 | 1 | GF | 2 | 1 |
| 21 | 3 | BM | 1 | 3 |
| 21 | 3 | DF | 2 | 3 |
| 21 | 3 | WH | 2 | 4 |
| 21 | 3 | BM | 2 | 3 |
| 21 | 5 | NONE |   | 0 |
| 21 | 7 | DF | 1 | 8 |
| 21 | 7 | WH | 1 | 16 |
| 21 | 7 | GF | 1 | 11 |
| 21 | 7 | BM | 1 | 5 |
| 21 | 9 | DF | 1 | 3 |
| 21 | 9 | WH | 1 | 10 |
| 21 | 9 | BM | 1 | 3 |
| 21 | 11 | DF | 1 | 8 |
| 21 | 11 | GF | 1 | 9 |
| 21 | 11 | BM | 1 | 1 |
| 21 | 13 | WH | 1 | 23 |
| 21 | 13 | GF | 1 | 8 |
| 21 | 13 | BM | 1 | 3 |
| 21 | 15 | DF | 1 | 8 |
| 21 | 15 | WH | 1 | 15 |
| 21 | 15 | GF | 1 | 8 |
| 21 | 15 | BM | 1 | 10 |
| 21 | 15 | DF | 2 | 1 |
| 21 | 15 | WH | 2 | 11 |
| 21 | 15 | GF | 2 | 2 |
| 22 | 17 | DF | 1 | 3 |
| 22 | 17 | RC | 1 | 10 |
| 22 | 17 | RA | 1 | 4 |
| 22 | 17 | DF | 2 | 2 |
| 22 | 17 | WH | 2 | 9 |
| 22 | 19 | WH | 1 | 25 |
| 22 | 19 | RC | 1 | 14 |
| 22 | 19 | RA | 1 | 2 |
| 22 | 19 | DF | 2 | 1 |
| 22 | 21 | DF | 1 | 6 |
| 22 | 21 | WH | 1 | 36 |
| 22 | 21 | RC | 1 | 11 |
| 22 | 21 | RA | 1 | 4 |
| 22 | 23 | DF | 1 | 3 |
| 22 | 23 | WH | 1 | 19 |
| 22 | 23 | RC | 1 | 10 |
| 22 | 23 | RA | 1 | 3 |
| 22 | 23 | WH | 2 | 15 |
| 22 | 25 | DF | 1 | 4 |
| 22 | 25 | WH | 1 | 12 |
| 22 | 25 | RC | 1 | 4 |
| 22 | 25 | RA | 1 | 3 |
| 22 | 25 | WH | 2 | 6 |
| 22 | 27 | NONE |   | 0 |
| 22 | 29 | DF | 1 | 1 |
| 22 | 29 | WH | 1 | 23 |
| 22 | 29 | RC | 1 | 10 |
| 22 | 29 | RA | 1 | 5 |
| 22 | 29 | DF | 2 | 2 |
| 22 | 29 | RC | 2 | 3 |

… (49 more rows in the original file)

**Sheet: LOG**

| PLOT | TREE\_NO | FIELD | CARD SHOWS | ENTERED | WHY | FOLLOW-UP (who) |
|---|---|---|---|---|---|---|
| A. Judgment calls, exceptions and corrections |   |   |   |   |   |   |
| 1 | 2 | TREE\_CNT | W | 2 | Walkthrough tree on the tract line. Same distance past the tree is off the tract, so it counts twice. |   |
| 1 | 4 | (row) | DF L 15.6, line struck through | no row | Cruiser settled this tree as out (plan section 2). Line number left unused. |   |
| 1 | 8 | (row) | Chk dist 28.6, chk slp 45 | row kept | DBH 19.8 x 1.375 (BAF 40) = limiting distance 27.23 ft. 28.6 ft at 45% = 26.08 ft level. In. |   |
| 1 | 8 | TREE\_CNT | W | 2 | Walkthrough tree on the tract line. Same distance past the tree is off the tract, so it counts twice. |   |
| 2 | 1 | TREE\_CNT | DF tally 5; W column 1 DF | 6 | Walkthrough tree on the tract line counts twice. The W tree is already in the tally once, so 5 + 1 = 6. |   |
| 3 | 8 | (row) | Chk dist 25.1, chk slp 40 | row kept | DBH 17.6 x 1.375 (BAF 40) = limiting distance 24.20 ft. 25.1 ft at 40% = 23.30 ft level. In. |   |
| 4 |   | ASPECT | - | blank | No aspect taken on near-flat ground. Blank, not 0. |   |
| 5 | 4 | (row) | DF L 23.3, line struck through, "out" | no row | Cruiser settled this tree as out (plan section 2). Line number left unused. |   |
| 5 |   | REGEN | Line drawn through the regen grid | SPP NONE, SIZE blank, COUNT 0 | Regen plot was put in and was empty. |   |
| 7 | 6 | HT, HT\_BRK | 55/-5, BT | HT blank, HT\_BRK 72 | Broken top: the cruiser shot the break (plan section 2), so this is not total height. Suunto percent scale at 120 ft (card header), baseline level. (55 - (-5)) x 120/100 = 72 ft. |   |
| 9 | 3 | DBH | 1\_.4, middle digit under a coffee smudge | 18.4 | The 1 and the .4 read clearly. Nichols's check card has 18.5 for this tree on Apr 23, and only 18.4 is within his 0.2 in. The visible curve at the top fits an 8. |   |
| 11 | 6 | (row) | Chk dist 30.9, chk slp 15 | no row | DBH 21.3 x 1.375 (BAF 40) = limiting distance 29.29 ft. 30.9 ft at 15% = 30.56 ft level. Out. Not keyed. |   |
| 11 | 7 | AGE\_BH | 52+, "rot" | blank | Core did not reach the pith, so 52 is a minimum, not a bark-to-pith count. Kept in REMARK. DG10 is not affected. |   |
| 12 |   | PLOT\_STATUS | Line through all species; "landing. nothing in" | Z | Plot was put in and no tree was in. Counts in the divisor. No TREE rows. |   |
| 13 | 2 | DBH | 27.5 struck out, 25.7 written beside it | 25.7 | Cruiser corrected the entry on the card. |   |
| 15 |   | ASPECT | - | blank | No aspect taken on near-flat ground. Blank, not 0. |   |
| 15 | 2 | (row) | One DBH, "fk 22'" | 1 row | Fork is above breast height (4.5 ft), so it is one tree. |   |
| 17 | 3 | TREE\_CNT | W | 2 | Walkthrough tree on the tract line. Same distance past the tree is off the tract, so it counts twice. |   |
| 17 | 6 | DBH | 27.2 struck out, 22.7 written beside it | 22.7 | Cruiser corrected the entry on the card. |   |
| 18 | 2 | TREE\_CNT | WH tally 3; W column 1 WH | 4 | Walkthrough tree on the tract line counts twice. The W tree is already in the tally once, so 3 + 1 = 4. |   |
| 19 | 5 | TREE\_CNT | W | 2 | Walkthrough tree on the tract line. Same distance past the tree is off the tract, so it counts twice. |   |
| 20 | 1 | TREE\_CNT | DF tally 3; W column 1 DF | 4 | Walkthrough tree on the tract line counts twice. The W tree is already in the tally once, so 3 + 1 = 4. |   |
| 21 | 5 | (row) | Chk dist 20.4, chk slp 20 | no row | DBH 14.1 x 1.375 (BAF 40) = limiting distance 19.39 ft. 20.4 ft at 20% = 20.00 ft level. Out. Not keyed. Nichols's check card of Apr 23 also leaves this tree off. |   |
| 23 | 5, 7 | (rows) | One line: 11.9/9.8, 85/78, 50/40, 0/0, fk 3' | 2 rows, trees 5 and 7 | Fork is below breast height (4.5 ft), so each stem is its own tree with its own DBH. Both were recorded, so the prism took both in (plan section 2). First stem keeps line 5, second takes 7, the next number after the last line used. |   |
| 25 | 4 | (row) | RC L 15.4, line struck through, "out" | no row | Cruiser settled this tree as out (plan section 2). Line number left unused. |   |
| 27 | 3 | HT, HT\_BRK | 69, BT | HT blank, HT\_BRK 69 | Broken top: the cruiser shot the break (plan section 2), so this is not total height. Laser height, straight copy. |   |
| 27 |   | REGEN | Line drawn through the regen grid | SPP NONE, SIZE blank, COUNT 0 | Regen plot was put in and was empty. |   |
| 28 |   | BAF | 40 | 20 | Card says 40. McDonald note of Apr 27: every plot on Thu Apr 16 was cruised with the 20 prism (the 40 was left in the truck). |   |
| 29 |   | PLOT | 29 | 29 | Second of the two cards numbered 29 (1:49). GPS 458798 / 4873780, elev 920 matches grid plot 29 (458795 / 4873785, 920). Number stands. |   |
| 29 |   | BAF | 40 | 20 | Card says 40. McDonald note of Apr 27: every plot on Thu Apr 16 was cruised with the 20 prism (the 40 was left in the truck). |   |
| 29 | 4 | HT | 58 struck out, 85 written beside it | 85 | Cruiser corrected the entry on the card. |   |
| 30 |   | BAF | 40 | 20 | Card says 40. McDonald note of Apr 27: every plot on Thu Apr 16 was cruised with the 20 prism (the 40 was left in the truck). |   |
| 31 |   | PLOT | 29 | 31 | Two McDonald cards are numbered 29. This one (11:45) reads GPS 458959 / 4873786, elev 950, which is grid plot 31 (458956 / 4873785, 950). It also falls between 33 (10:06) and 29 (1:49) in her walking order. |   |
| 31 |   | BAF | 40 | 20 | Card says 40. McDonald note of Apr 27: every plot on Thu Apr 16 was cruised with the 20 prism (the 40 was left in the truck). |   |
| 31 | 10 | (row) | Chk dist 33.4, chk slp 25 | no row | DBH 16.0 x 1.945 (BAF 20) = limiting distance 31.11 ft. 33.4 ft at 25% = 32.40 ft level. Out. Not keyed. |   |
| 32 |   | BAF | 40 | 20 | Card says 40. McDonald note of Apr 27: every plot on Thu Apr 16 was cruised with the 20 prism (the 40 was left in the truck). |   |
| 32 | 1 | TREE\_CNT | DF tally 5; W column 2 DF | 7 | Walkthrough tree on the tract line counts twice. The W tree is already in the tally once, so 5 + 2 = 7. |   |
| 33 |   | BAF | 40 | 20 | Card says 40. McDonald note of Apr 27: every plot on Thu Apr 16 was cruised with the 20 prism (the 40 was left in the truck). |   |
| 33 | 5 | (row) | Chk dist 26.3, chk slp 30 | row kept | DBH 13.2 x 1.945 (BAF 20) = limiting distance 25.67 ft. 26.3 ft at 30% = 25.19 ft level. In. It would be out with a 40, so this rests on the BAF 20 entry. |   |
| 33 | 8, 10 | (rows) | One line: 23.2/17.5, 96/90, 50/40, 0/0, fk 4' | 2 rows, trees 8 and 10 | Fork is below breast height (4.5 ft), so each stem is its own tree with its own DBH. Both were recorded, so the prism took both in (plan section 2). First stem keeps line 8, second takes 10, the next number after the last line used. |   |
| 34 |   | BAF | 40 | 20 | Card says 40. McDonald note of Apr 27: every plot on Thu Apr 16 was cruised with the 20 prism (the 40 was left in the truck). |   |
| 35 |   | BAF | 40 | 20 | Card says 40. McDonald note of Apr 27: every plot on Thu Apr 16 was cruised with the 20 prism (the 40 was left in the truck). |   |
| 35 | 4 | DBH | 16.7 struck out, 17.6 written beside it | 17.6 | Cruiser corrected the entry on the card. |   |
| 35 | 8 | (row) | Chk dist 22.9, chk slp 35 | row kept | DBH 11.7 x 1.945 (BAF 20) = limiting distance 22.75 ft. 22.9 ft at 35% = 21.61 ft level. In. It would be out with a 40, so this rests on the BAF 20 entry. |   |
| 36 |   | BAF | 40 | 20 | Card says 40. McDonald note of Apr 27: every plot on Thu Apr 16 was cruised with the 20 prism (the 40 was left in the truck). |   |
| 37 | 3 | (row) | DF L 10.4, line struck through, "out" | no row | Cruiser settled this tree as out (plan section 2). Line number left unused. |   |
| 37 | 5 | TREE\_CNT | W | 2 | Walkthrough tree on the tract line. Same distance past the tree is off the tract, so it counts twice. |   |
| 39 | 7 | (row) | One DBH, "fk 9'" | 1 row | Fork is above breast height (4.5 ft), so it is one tree. |   |
| 40 |   | PLOT\_STATUS | "not done, creek"; row blank | X | Plot not put in. Fields after PLOT\_STATUS left blank per LAYOUT. Not in the divisor. Gomez offers to pick it up in June. | J. Gomez |
| 41 | 7 | (row) | Chk dist 19.6, chk slp 30 | no row | DBH 9.4 x 1.945 (BAF 20) = limiting distance 18.28 ft. 19.6 ft at 30% = 18.77 ft level. Out. Not keyed. |   |
| 43 | 6 | (row) | DF L 7.9, line struck through, "out" | no row | Cruiser settled this tree as out (plan section 2). Line number left unused. |   |
| 44 | 1 | TREE\_CNT | DF tally 5; W column 1 DF | 6 | Walkthrough tree on the tract line counts twice. The W tree is already in the tally once, so 5 + 1 = 6. |   |
| 45 | 4 | REC\_TYPE | DF L, DBH blotted out (starts with a 1), Ht 59/-5, CR 20, Def 0 | C | In-tree with no readable DBH. Loader rejects M with no DBH. Keyed as a count tree (TREE\_CNT 1) so its basal area stays in. No DBH was guessed. | M. Bennett (original card), then B. Snyder |
| 45 | 4 | DBH to AGE\_BH | Ht 59/-5 (64 ft), CR 20, Def 0 | blank | Loader rejects a C row with anything in these fields. Values kept in REMARK. | M. Bennett (original card), then B. Snyder |
| 47 |   | PLOT\_STATUS | No tree lines; "No in trees. Salmonberry opening." | Z | Plot was put in and no tree was in. Counts in the divisor. Regen was tallied and is keyed. |   |
| 49 | 3 | DBH | 19.0 struck out, 14.0 written beside it | 14.0 | Cruiser corrected the entry on the card. |   |
| 49 | 5 | (row) | Chk dist 20.8, chk slp 35 | row kept | DBH 10.3 x 1.945 (BAF 20) = limiting distance 20.03 ft. 20.8 ft at 35% = 19.63 ft level. In. |   |
| 51 | 1 | TREE\_CNT | W | 2 | Walkthrough tree on the tract line. Same distance past the tree is off the tract, so it counts twice. |   |

… (186 more rows in the original file)

## WolfCr\_note\_to\_Minh.docx

[Open the file](output/WolfCr_note_to_Minh.docx) · Word document, 38 KB

#### Wolf Creek load file: what to allow for in the compile

**To:** Minh Stone **From:** Kenneth Allen **Date:** May 8, 2026 **File:** WolfCr_load.xlsx

The file is ready for Monday. Divide by **16, 20, 13 and 15** plots. Stand 22 was cruised with two prisms, so it has to be expanded with each plot’s own BAF, not the 40 in the cruise plan.

##### Plots to divide by

| **Stand** | **On grid** | **T** | **Z**       | **X**                       | **Divide by** | **Measure plots in that** | **BAF**                              | **Live BA, sq ft/ac\*** |
|-----------|-------------|-------|-------------|-----------------------------|---------------|---------------------------|--------------------------------------|-------------------------|
| 21        | 16          | 15    | 1 (plot 12) | 0                           | **16**        | 8                         | 40                                   | 247.5                   |
| 22        | 20          | 20    | 0           | 0                           | **20**        | 10                        | 40 on plots 17-27, 20 on plots 28-36 | 236.0                   |
| 23        | 14          | 12    | 1 (plot 47) | 1 (plot 40, creek too high) | **13**        | 7                         | 20                                   | 141.5                   |
| 24        | 16          | 14    | 1 (plot 58) | 1 (plot 61, center on BLM)  | **15**        | 7                         | 54.4                                 | 344.5                   |

\* My figure from the keyed rows, for checking your load. TREE has 294 rows and TREE_CNT adds to 461. REGEN has 108 rows.

##### Allow for these

- **Two prisms in stand 22.** The cards for plots 28-36 (April 16) say 40, but Kelly McDonald reports she had the 20 that day. I keyed 20. With 40 throughout, the same rows would give live basal area of 336 instead of 236. If you apply stand averages from measured trees to the count trees, weight those averages by BAF.

- **Tract-line trees.** Walkthrough trees are already counted twice in TREE_CNT, on measured rows as well as count rows. Expand every row by TREE_CNT and add no other edge correction.

- **Dead trees and regen.** Only the measure plots recorded them. Divide those by 8, 10, 7 and 7. Dividing by all plots cuts them by about half.

- **In-trees with no measurements on two measure plots.** Plot 45 tree 4 and plot 63 trees 6 and 7 (five stems) are C rows. They carry basal area, but need averages for trees per acre and volume.

- **Broken tops.** Plot 7 tree 6, plot 27 tree 3 and plot 55 tree 5 have HT_BRK and a blank HT. Keep them out of the height curve.

- **Two blank ages.** The cores on plot 11 tree 7 and plot 65 tree 1 stopped at rot. At least 52 and 71 rings. Their DG10 is good.

##### Not settled

The crew is out of reach until May 18, so Monday’s run has to use what I entered.

| **Question**                                                                                           | **What I entered**           | **What it could change**                                    | **Who can settle it**                                      |
|--------------------------------------------------------------------------------------------------------|------------------------------|-------------------------------------------------------------|------------------------------------------------------------|
| Plot 55 tree 4, 28.0 in.: Jose’s card says cedar, Raul’s check card says hemlock                       | WH, the check cruiser’s call | 3.6 sq ft/ac in stand 24 moves from WH to RC                | Raul Nichols, with Jose Gomez                              |
| Plot 63: were the five stems tallied in the hail all live? Card does not say                           | Live (3 DF, 2 WH)            | Up to 18.1 sq ft/ac of live BA in stand 24                  | Jose Gomez                                                 |
| Plots 28, 30, 32, 34, 36: did Kelly check borderline trees with the BAF 40 table while holding the 20? | Her tallies as written       | If so, stand 22 is low by 1 sq ft/ac for each tree left out | Kelly McDonald                                             |
| Plot 45 tree 4: DBH is under a coffee blot. It starts with a 1                                         | DF count tree, no DBH        | Trees per acre and volume in stand 23, slightly             | Marisol Bennett, from the original card; then Bobby Snyder |
| Plot 40: not put in. Jose can do it in June                                                            | X                            | Stand 23 divisor becomes 14 if it is done                   | Jose Gomez                                                 |
