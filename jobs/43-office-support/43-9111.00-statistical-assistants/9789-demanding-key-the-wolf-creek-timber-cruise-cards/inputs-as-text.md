# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Cruise\_load\_v6\_WolfCr.xlsx

[Open the file](inputs/Cruise_load_v6_WolfCr.xlsx) · Excel workbook, 9 KB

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

**Sheet: TREE**

| STAND | PLOT | TREE\_NO | REC\_TYPE | SPP | STATUS | TREE\_CNT | DBH | HT | HT\_BRK | CR | DEFECT | DG10 | AGE\_BH | REMARK |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

**Sheet: REGEN**

| STAND | PLOT | SPP | SIZE | COUNT |
|---|---|---|---|---|

**Sheet: LOG**

| PLOT | TREE\_NO | FIELD | CARD SHOWS | ENTERED | WHY | FOLLOW-UP (who) |
|---|---|---|---|---|---|---|

## Fwd\_Wolf\_Creek\_cards\_turned\_in.eml

[Open the file](inputs/Fwd_Wolf_Creek_cards_turned_in.eml) · email, 2 KB

```
From: Raul Nichols <rnichols@longtomforest.example>
To: Marisol Bennett <mbennett@longtomforest.example>
Cc: Bobby Snyder <bsnyder@longtomforest.example>, Kelly McDonald <kmcdonald@longtomforest.example>, Jose Gomez <jgomez@longtomforest.example>
Date: Wed, 29 Apr 2026 07:52:11 -0700
Subject: Fwd: Wolf Creek cards turned in

Marisol,

Everything for Wolf Creek is in the scan folder. Three sets of measure cards,
the count sheets, and my three check cards from the 23rd (9, 21 and 55).
Notes from the crew are below. The cards have not been changed since they came
out of the woods.

Raul

---------- Kelly McDonald, Mon Apr 27, 4:38 PM ----------

22 is done. 20 plots. One thing. I cleaned out my vest on Friday and the prism
in it was the 20. The 40 was in the door pocket of the truck, where I left it
Wednesday night. So Thursday the 16th was all on the 20. It did seem like a lot
of trees. The cards and the sheet from that day still say 40.

Kelly

---------- Bobby Snyder, Mon Apr 27, 3:15 PM ----------

21 done, and my half of 23. Laser was in the shop so heights are off my
Suunto (the 66 ft topo / percent one), top reading over base reading. Scale and
how far back I stood are at the top of each card. Baselines are taped level.
Coffee got one card in the truck and rain got another. Sorry.

Bobby

---------- Jose Gomez, Mon Apr 27, 2:02 PM ----------

37-42 and all of 24. I could not get to 40. Creek was over the log both days.
I can pick it up in June when it drops if you want it. Beavers have the lower
road flooded at the culvert too, somebody should tell the road crew.

Jose
```

## WolfCr\_cards\_Nichols\_0423.pdf

[Open the file](inputs/WolfCr_cards_Nichols_0423.pdf) · PDF, 255 KB

3 drawn or scanned pages (255 KB).

## WolfCr\_count\_sheets.pdf

[Open the file](inputs/WolfCr_count_sheets.pdf) · PDF, 469 KB

6 drawn or scanned pages (469 KB).

## WolfCr\_cruise\_plan\_2026.docx

[Open the file](inputs/WolfCr_cruise_plan_2026.docx) · Word document, 38 KB

#### Wolf Creek Tract: 2026 Cruise Plan

Long Tom Forest Resources, Inc. \| Job 26-114 \| R. Nichols, April 3, 2026

Purpose: stand-level volume, stocking and growth for the Wolf Creek harvest schedule. 66 plots on four stands. Data goes to the office for entry and then to Minh Stone for the compile.

##### 1. Stands and prisms

| Stand | Type                 | Plots | Count | Prism (BAF) | Acres |
|-------|----------------------|-------|-------|-------------|-------|
| 21    | Mature Douglas-fir   | 1-16  | 16    | 40          | 26    |
| 22    | DF / hemlock / cedar | 17-36 | 20    | 40          | 32    |
| 23    | Young plantation     | 37-50 | 14    | 20          | 22    |
| 24    | Older mixed conifer  | 51-66 | 16    | 54.4        | 26    |

Plots are on a 4 x 4 chain grid, numbered back and forth across the rows. Coordinates (UTM 10, meters) are in the plot grid file. Odd plots are measure plots. Even plots are count plots. Do not move a plot center. If a plot lands in a road or opening, it stays there and you record what is there.

Crew: Bobby Snyder (BS) plots 1-16 and 43-50; Kelly McDonald (KM) 17-36; Jose Gomez (JG) 37-42 and 51-66.

##### 2. Measure plots (card LT-12)

- Work clockwise from north. One line per tree. Trees 5.5 in. DBH and up, live and standing dead.

- DBH to the tenth for every stem the prism takes in.

- Height on the first tree and at least half of the rest. Total height to the tip. On a broken top, shoot the break and write BT in remarks. Laser or clinometer, your choice. Note which at the top of the card.

- Crown ratio and defect to the nearest 10 and 5 percent. No crown ratio on dead trees.

- Increment core on the first tree and one other if time allows. Breast-height ring count, and radial wood for the last 10 years read on the 20ths scale. If the core does not reach the pith, count what you have and put a + after it.

- Borderline trees: do not stand there working it out. Measure DBH, tape the slope distance from plot center to the center of the stem at breast height, take the percent slope along the tape, and put both in the Chk columns. Fill in the rest of the line as usual. The office settles in or out from the limiting distance.

- A tree you settle as out yourself gets a line through it.

- Regen: 1/100 acre plot on the same center. Live trees under 5.5 in. DBH, tallied by species in two size classes.

##### 3. Count plots (sheet LT-13)

Live in-trees only, tallied by species. No measurements and no regen. Check borderlines with the tape and the table in your vest before you tally. If nothing is in, dash it.

##### 4. Tract boundary

We are using the walkthrough method (Ducey, Gove and Valentine) along the tract line, not mirage and not half plots. For every in or borderline tree near the line, go from plot center to the tree and the same distance again past it. If that point is off the tract, mark W. On count sheets, list the W trees by species in the W column. Nothing is needed at lines between our own stands. If plot center itself is off the tract there is no plot.

##### 5. Compass and slope

Declination is 15 degrees east. Set your compass before you start. Slope is percent. Aspect is the downhill azimuth.

##### 6. Check cruise

I will re-measure three measure plots the week after, on the same card, keeping the crew's tree order. I expect DBH within 0.2 in. and heights within 5 percent of mine.

##### 7. Paperwork

Cards and sheets to the front office by April 27. They get scanned in the order you hand them over. Originals go in the job folder.

## WolfCr\_measure\_cards\_Gomez.pdf

[Open the file](inputs/WolfCr_measure_cards_Gomez.pdf) · PDF, 972 KB

11 drawn or scanned pages (972 KB).

## WolfCr\_measure\_cards\_McDonald.pdf

[Open the file](inputs/WolfCr_measure_cards_McDonald.pdf) · PDF, 870 KB

10 drawn or scanned pages (870 KB).

## WolfCr\_measure\_cards\_Snyder.pdf

[Open the file](inputs/WolfCr_measure_cards_Snyder.pdf) · PDF, 1.1 MB

12 drawn or scanned pages (1,093 KB).

## WolfCr\_plot\_grid.csv

[Open the file](inputs/WolfCr_plot_grid.csv) · CSV table, 2 KB

| PLOT | STAND | TYPE | UTM\_E | UTM\_N | ELEV\_FT |
|---|---|---|---|---|---|
| 1 | 21 | M | 458312 | 4873946 | 780 |
| 2 | 21 | C | 458392 | 4873946 | 780 |
| 3 | 21 | M | 458473 | 4873946 | 810 |
| 4 | 21 | C | 458553 | 4873946 | 820 |
| 5 | 21 | M | 458553 | 4873866 | 860 |
| 6 | 21 | C | 458473 | 4873866 | 840 |
| 7 | 21 | M | 458392 | 4873866 | 840 |
| 8 | 21 | C | 458312 | 4873866 | 820 |
| 9 | 21 | M | 458312 | 4873785 | 860 |
| 10 | 21 | C | 458392 | 4873785 | 860 |
| 11 | 21 | M | 458473 | 4873785 | 880 |
| 12 | 21 | C | 458553 | 4873785 | 900 |
| 13 | 21 | M | 458553 | 4873705 | 920 |
| 14 | 21 | C | 458473 | 4873705 | 920 |
| 15 | 21 | M | 458392 | 4873705 | 900 |
| 16 | 21 | C | 458312 | 4873705 | 890 |
| 17 | 22 | M | 458634 | 4873946 | 830 |
| 18 | 22 | C | 458714 | 4873946 | 830 |
| 19 | 22 | M | 458795 | 4873946 | 850 |
| 20 | 22 | C | 458875 | 4873946 | 860 |
| 21 | 22 | M | 458956 | 4873946 | 870 |
| 22 | 22 | C | 458956 | 4873866 | 920 |
| 23 | 22 | M | 458875 | 4873866 | 890 |
| 24 | 22 | C | 458795 | 4873866 | 870 |
| 25 | 22 | M | 458714 | 4873866 | 880 |
| 26 | 22 | C | 458634 | 4873866 | 870 |
| 27 | 22 | M | 458634 | 4873785 | 900 |
| 28 | 22 | C | 458714 | 4873785 | 900 |
| 29 | 22 | M | 458795 | 4873785 | 920 |
| 30 | 22 | C | 458875 | 4873785 | 940 |
| 31 | 22 | M | 458956 | 4873785 | 950 |
| 32 | 22 | C | 458956 | 4873705 | 990 |
| 33 | 22 | M | 458875 | 4873705 | 980 |
| 34 | 22 | C | 458795 | 4873705 | 960 |
| 35 | 22 | M | 458714 | 4873705 | 950 |
| 36 | 22 | C | 458634 | 4873705 | 940 |
| 37 | 23 | M | 458312 | 4873624 | 940 |
| 38 | 23 | C | 458392 | 4873624 | 930 |
| 39 | 23 | M | 458473 | 4873624 | 950 |
| 40 | 23 | C | 458553 | 4873624 | 960 |
| 41 | 23 | M | 458634 | 4873624 | 970 |
| 42 | 23 | C | 458714 | 4873624 | 990 |
| 43 | 23 | M | 458795 | 4873624 | 1000 |
| 44 | 23 | C | 458795 | 4873544 | 1030 |
| 45 | 23 | M | 458714 | 4873544 | 1020 |
| 46 | 23 | C | 458634 | 4873544 | 1020 |
| 47 | 23 | M | 458553 | 4873544 | 1020 |
| 48 | 23 | C | 458473 | 4873544 | 980 |
| 49 | 23 | M | 458392 | 4873544 | 990 |
| 50 | 23 | C | 458312 | 4873544 | 980 |
| 51 | 24 | M | 458312 | 4873463 | 1000 |
| 52 | 24 | C | 458392 | 4873463 | 1020 |
| 53 | 24 | M | 458473 | 4873463 | 1020 |
| 54 | 24 | C | 458553 | 4873463 | 1040 |
| 55 | 24 | M | 458634 | 4873463 | 1050 |
| 56 | 24 | C | 458714 | 4873463 | 1070 |
| 57 | 24 | M | 458795 | 4873463 | 1080 |
| 58 | 24 | C | 458875 | 4873463 | 1090 |
| 59 | 24 | M | 458875 | 4873383 | 1120 |

… (7 more rows in the original file)
