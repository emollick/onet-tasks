# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Cal\_std\_CS-118\_as\_built.pdf

[Open the file](inputs/Cal_std_CS-118_as_built.pdf) · PDF, 3 KB

```
SHEET
1 of 1
MADE / CHECKED
08-JAN-2024   K. Li
MATERIAL
3/4" OD x 0.049" C44300, same mill lot spec
TITLE
ET calibration tube CS-118
OWNER
Fall Line Condenser & Exchanger, Inc.
EDDY CURRENT CALIBRATION TUBE CS-118 - AS BUILT
END A
END B
A
3.0
B
5.0
C
7.0
D
9.0
E
11.0
F
13.0
G
15.0
H
17.0
J
19.0
K
21.0
L
24.0
inches from End A
overall 27.0
MARK
FROM A, in
FEATURE
DIA, in
DEPTH, % of wall (measured)
A
3.0
hole, through wall
0.052
100
B
5.0
flat-bottom hole, from OD
0.078
79
C
7.0
flat-bottom hole, from OD
0.109
61
D
9.0
flat-bottom hole, from OD
0.156
41
E
11.0
four flat-bottom holes, 90 deg apart, from OD
0.187
19
F
13.0
EDM pit, from ID
0.047
73
G
15.0
EDM pit, from ID
0.052
51
H
17.0
EDM pit, from ID
0.062
24
J
19.0
360 deg groove on OD, 0.125 wide
-
21
K
21.0
360 deg groove on ID, 0.062 wide
-
9
L
24.0
support ring on OD, carbon steel, 5/8 long, 49/64 bore
-
-
Wall at all marks 0.0490 to 0.0492. Depths by replica and depth micrometer.
```

## ET\_data\_sheet\_26-1187.docx

[Open the file](inputs/ET_data_sheet_26-1187.docx) · Word document, 37 KB

#### ET data sheet, job 26-1187

Fall Line Condenser & Exchanger, Inc. Rev 0 9 Nov 2026 Prepared by L. OBrien

##### Tube and channels

3/4 in. OD x 0.049 in. C44300, carbon steel supports. Bobbin coil. 13 kHz is about f90 for this tube.

| **Columns in export** | **Frequency** | **Mode**     |
|-----------------------|---------------|--------------|
| d26x, d26y            | 26 kHz        | differential |
| d13x, d13y            | 13 kHz        | differential |
| d06x, d06y            | 6.5 kHz       | differential |
| a13x, a13y            | 13 kHz        | absolute     |

##### Export file

- One CSV per calibration group. rec is the record number in the field log, smp is the sample count within the record. Samples are in the order they were recorded.

- Values are raw counts. No rotation, span or mix has been applied, and no process channels were stored on the instrument.

- Sample spacing is about 0.1 in. at 12 in/s pull speed. There is no encoder. Scale position between known landmarks.

- Each record runs from inside one tubesheet to inside the other.

- The calibration tube is pulled with End A toward the operator, so End B comes first.

##### Display convention

- Set each channel from the 0.052 in. through hole: 4.0 V peak to peak, 40 degrees.

- Phase is measured from the +x axis toward +y, on the line from the first lobe to the second, 0 to 180 degrees. Probe motion then lies along the x axis.

- Absolute channel: same hole, same setting, measured from the null point on sound tube.

## ET\_field\_log\_26-1187.xlsx

[Open the file](inputs/ET_field_log_26-1187.xlsx) · Excel workbook, 10 KB

**Sheet: Setup**

| Job | 26-1187  Bermuda Hundred Paperboard, SC-2 condenser |
|---|---|
| Date | Tue 10 Nov 2026 |
| Operator | J. Foster |
| Instrument | 4-freq ET, s/n 20871 |
| Probe | 0.610 bobbin, diff/abs, s/n 4417. Same probe all day |
| Extension cable | 50 ft |
| Cal standard | CS-118 |
| Cal runs | CALA1 09:05, CALA2 14:42, CALB1 18:51, CALB2 22:34 |
| Tube ID | Row from top, column from left, facing the tubesheet |
| Supports | Counted from the tubesheet I am standing at. "S2 +13.0" = 13.0 in past 2nd support |
| Pull | Push to far end, record on the pull back. About 12 in/s |
| Tubes | Sample picked with mill: spread over bundle plus air cooler and outer columns. 64 pulls |
| Field calls | Off the 13 kHz diff strip on the truck laptop, CALA1 and CALB1 curves. Quick look only |
| Water | Tubes blown down, not brushed |

**Sheet: Record log**

| Rec | Cal group | Tube | Start | Remarks |
|---|---|---|---|---|
| CALA1 | CG1 | CS-118 | 09:05 |   |
| 001 | CG1 | R01-C09 | 09:12 |   |
| 002 | CG1 | R02-C05 | 09:19 |   |
| 003 | CG1 | R04-C06 | 09:26 |   |
| 004 | CG1 | R03-C12 | 09:32 |   |
| - | CG1 | R03-C08 | 09:40 | no entry, plug fitted |
| 005 | CG1 | R06-C10 | 09:42 | rust water in tube |
| 006 | CG1 | R05-C01 | 09:50 |   |
| 007 | CG1 | R07-C01 | 09:57 |   |
| 008 | CG1 | R07-C02 | 10:03 |   |
| 009 | CG1 | R06-C20 | 10:09 |   |
| 010 | CG1 | R09-C24 | 10:15 |   |
| 011 | CG1 | R10-C12 | 10:23 |   |
| 012 | CG1 | R12-C03 | 10:32 |   |
| 013 | CG1 | R13-C05 | 10:39 |   |
| 014 | CG1 | R14-C04 | 10:45 | probe tight at entry, ok second try |
| 015 | CG1 | R14-C19 | 10:52 |   |
| 016 | CG1 | R16-C18 | 11:01 |   |
| 017 | CG1 | R16-C03 | 11:10 |   |
| 018 | CG1 | R19-C05 | 11:17 |   |
| 019 | CG1 | R20-C20 | 11:24 | lunch after this one |
| 020 | CG1 | R20-C08 | 12:48 |   |
| 021 | CG1 | R18-C12 | 12:54 |   |
| 022 | CG1 | R18-C16 | 13:01 |   |
| 023 | CG1 | R17-C06 | 13:08 |   |
| 024 | CG1 | R15-C10 | 13:14 |   |
| 025 | CG1 | R13-C21 | 13:21 |   |
| 026 | CG1 | R12-C07 | 13:28 |   |
| 027 | CG1 | R11-C13 | 13:35 |   |
| 028 | CG1 | R11-C02 | 13:42 |   |
| 029 | CG1 | R10-C19 | 13:49 |   |
| 030 | CG1 | R09-C01 | 13:56 |   |
| 031 | CG1 | R08-C16 | 14:03 |   |
| 032 | CG1 | R05-C22 | 14:09 |   |
| 033 | CG1 | R03-C20 | 14:18 | lost air pressure, re-pulled |
| 034 | CG1 | R02-C17 | 14:25 |   |
| CALA2 | CG1 | CS-118 | 14:42 |   |
| CALB1 | CG2 | CS-118 | 18:51 | cart moved at supper, gasket crew needed the space. New cal |
| 035 | CG2 | R01-C07 | 18:58 |   |
| 036 | CG2 | R02-C13 | 19:05 |   |
| 037 | CG2 | R04-C09 | 19:12 |   |
| 038 | CG2 | R05-C17 | 19:19 |   |
| 039 | CG2 | R06-C24 | 19:27 |   |
| 040 | CG2 | R06-C15 | 19:34 |   |
| 041 | CG2 | R07-C03 | 19:40 |   |
| 042 | CG2 | R08-C24 | 19:47 |   |
| 043 | CG2 | R08-C19 | 19:53 |   |
| - | CG2 | R09-C11 | 20:00 | no entry, plug fitted |
| 044 | CG2 | R09-C06 | 20:02 |   |
| 045 | CG2 | R10-C24 | 20:09 |   |
| 046 | CG2 | R10-C16 | 20:16 |   |
| 047 | CG2 | R11-C14 | 20:24 |   |
| 048 | CG2 | R12-C11 | 20:32 |   |
| 049 | CG2 | R12-C01 | 20:39 |   |
| 050 | CG2 | R13-C17 | 20:47 |   |
| 051 | CG2 | R13-C06 | 20:55 |   |
| 052 | CG2 | R14-C06 | 21:02 |   |
| 053 | CG2 | R14-C02 | 21:09 |   |
| 054 | CG2 | R15-C03 | 21:16 |   |

… (12 more rows in the original file)

**Sheet: Field calls**

| Rec | Tube | Origin | Depth % | Location | Note |
|---|---|---|---|---|---|
| 001 | R01-C09 | OD | 15 | S2 +6.5 | big signal |
| 005 | R06-C10 | ID | 52 | S2 +13.0 |   |
| 012 | R12-C03 | OD | 45 | S1 +16.0 |   |
| 018 | R19-C05 | ID | 38 | S1 +13.0 |   |
| 021 | R18-C12 | OD | 30 | S3 +10.0 |   |
| 025 | R13-C21 | DSS |   | S3 | distorted support |
| 026 | R12-C07 | ID | 60 | S1 +10.0 |   |
| 027 | R11-C13 | ID | 98 | S3 +13.5 | suspected leaker |
| 031 | R08-C16 | OD | 92 | S3 +20.0 | deep. suspected leaker |
| 034 | R02-C17 | ID | 25 | S2 +14.0 | big signal |
| 035 | R01-C07 | OD | 15 | S3 +13.0 | big signal |
| 040 | R06-C15 | ID | 50 | S2 +11.0 |   |
| 041 | R07-C03 | ID | 63 | S1 +21.0 |   |
| 046 | R10-C16 | ID | 45 | S4 +8.0 |   |
| 048 | R12-C11 | DSS |   | S4 | distorted support |
| 054 | R15-C03 | DSS |   | S2 | distorted support |
| 056 | R16-C04 | DSS |   | S2 | distorted support, big. suspected leaker |
| 064 | R20-C10 | OD | 45 | S2 +13.0 |   |
| all others |   | NDD |   |   |   |

## ET\_raw\_CG1.csv

[Open the file](inputs/ET_raw_CG1.csv) · CSV table, 1.3 MB

| rec | smp | d26x | d26y | d13x | d13y | d06x | d06y | a13x | a13y |
|---|---|---|---|---|---|---|---|---|---|
| CALA1 | 0 | -3 | 1 | 0 | 1 | -9 | -3 | -9 | 1 |
| CALA1 | 1 | -7 | 5 | -6 | -8 | 0 | -8 | -5 | -1 |
| CALA1 | 2 | -6 | 6 | -1 | -3 | 1 | -1 | -12 | -3 |
| CALA1 | 3 | 0 | 5 | -5 | -6 | 17 | -12 | -2 | -1 |
| CALA1 | 4 | -3 | 3 | -12 | 1 | 4 | -4 | -14 | -11 |
| CALA1 | 5 | 2 | 4 | -3 | -1 | 12 | -8 | -7 | -7 |
| CALA1 | 6 | -10 | 5 | -8 | -6 | -1 | 0 | 0 | -3 |
| CALA1 | 7 | 5 | 7 | -3 | 7 | 9 | 1 | 0 | -9 |
| CALA1 | 8 | 7 | 3 | -5 | 10 | 7 | -7 | 2 | -7 |
| CALA1 | 9 | -1 | 3 | -3 | 7 | 3 | -1 | 2 | -3 |
| CALA1 | 10 | -12 | 5 | -2 | -3 | 9 | 2 | -3 | -7 |
| CALA1 | 11 | -2 | -3 | 6 | 4 | 22 | 19 | 6 | -1 |
| CALA1 | 12 | -7 | -12 | 23 | 5 | 25 | 41 | 2 | -11 |
| CALA1 | 13 | 3 | -20 | 33 | 23 | 41 | 62 | 2 | -5 |
| CALA1 | 14 | 13 | -32 | 59 | 28 | 91 | 106 | 5 | -6 |
| CALA1 | 15 | 23 | -43 | 92 | 36 | 140 | 187 | 3 | -8 |
| CALA1 | 16 | 35 | -54 | 143 | 71 | 192 | 295 | 2 | -2 |
| CALA1 | 17 | 49 | -41 | 143 | 148 | 159 | 473 | 3 | -6 |
| CALA1 | 18 | 84 | 3 | 71 | 298 | -68 | 780 | 11 | 16 |
| CALA1 | 19 | 115 | 119 | -140 | 555 | -621 | 1229 | 29 | 77 |
| CALA1 | 20 | 152 | 275 | -448 | 899 | -1437 | 1782 | 80 | 239 |
| CALA1 | 21 | 174 | 418 | -736 | 1144 | -2152 | 2163 | 178 | 570 |
| CALA1 | 22 | 159 | 470 | -819 | 1167 | -2322 | 2152 | 310 | 994 |
| CALA1 | 23 | 129 | 365 | -650 | 900 | -1810 | 1621 | 417 | 1372 |
| CALA1 | 24 | 58 | 167 | -299 | 417 | -842 | 757 | 483 | 1585 |
| CALA1 | 25 | -15 | -46 | 87 | -135 | 272 | -246 | 504 | 1634 |
| CALA1 | 26 | -95 | -266 | 476 | -665 | 1342 | -1199 | 461 | 1504 |
| CALA1 | 27 | -151 | -417 | 759 | -1068 | 2135 | -1940 | 373 | 1211 |
| CALA1 | 28 | -177 | -452 | 806 | -1210 | 2328 | -2226 | 248 | 784 |
| CALA1 | 29 | -155 | -360 | 603 | -1039 | 1852 | -2021 | 119 | 396 |
| CALA1 | 30 | -122 | -191 | 281 | -729 | 1038 | -1517 | 50 | 150 |
| CALA1 | 31 | -94 | -53 | 14 | -423 | 317 | -988 | 13 | 36 |
| CALA1 | 32 | -56 | 29 | -102 | -210 | -77 | -615 | 10 | 0 |
| CALA1 | 33 | -44 | 47 | -140 | -109 | -185 | -365 | 14 | -4 |
| CALA1 | 34 | -26 | 43 | -119 | -53 | -172 | -227 | 5 | -7 |
| CALA1 | 35 | -8 | 21 | -81 | -25 | -114 | -139 | 6 | -3 |
| CALA1 | 36 | -11 | 20 | -43 | -19 | -65 | -85 | 12 | -5 |
| CALA1 | 37 | -3 | 5 | -25 | -11 | -41 | -46 | 8 | -15 |
| CALA1 | 38 | 2 | 8 | -20 | -18 | -15 | -31 | 19 | -4 |
| CALA1 | 39 | -4 | 12 | -12 | -8 | -6 | -7 | 13 | -6 |
| CALA1 | 40 | -5 | 11 | -5 | 1 | 12 | -13 | 9 | -14 |
| CALA1 | 41 | 0 | 13 | -10 | -7 | -6 | -15 | 21 | -7 |
| CALA1 | 42 | -4 | 9 | -10 | -12 | 2 | -8 | 16 | -11 |
| CALA1 | 43 | -4 | 14 | -4 | 0 | 6 | -10 | 19 | -15 |
| CALA1 | 44 | 1 | 14 | -13 | -12 | 1 | -8 | 22 | -12 |
| CALA1 | 45 | -6 | 6 | -8 | -18 | 3 | -18 | 22 | -15 |
| CALA1 | 46 | -5 | 11 | -14 | -6 | 6 | -18 | 21 | -12 |
| CALA1 | 47 | -10 | 16 | -22 | -19 | 0 | -10 | 21 | -10 |
| CALA1 | 48 | -5 | 17 | -16 | -11 | 9 | -16 | 29 | -18 |
| CALA1 | 49 | -12 | 9 | -7 | -8 | -1 | -14 | 46 | -27 |
| CALA1 | 50 | 20 | -35 | 28 | 25 | 0 | 11 | 99 | -42 |
| CALA1 | 51 | 100 | -240 | 146 | 129 | -65 | 103 | 242 | -94 |
| CALA1 | 52 | 255 | -634 | 394 | 359 | -166 | 277 | 462 | -177 |
| CALA1 | 53 | 314 | -790 | 493 | 449 | -216 | 352 | 723 | -274 |
| CALA1 | 54 | 92 | -226 | 145 | 124 | -64 | 91 | 879 | -333 |
| CALA1 | 55 | -249 | 609 | -384 | -350 | 171 | -285 | 829 | -321 |
| CALA1 | 56 | -332 | 811 | -529 | -465 | 233 | -383 | 602 | -230 |
| CALA1 | 57 | -184 | 457 | -302 | -282 | 135 | -216 | 349 | -128 |
| CALA1 | 58 | -57 | 156 | -100 | -89 | 50 | -85 | 159 | -64 |

… (41,109 more rows in the original file)

## ET\_raw\_CG2.csv

[Open the file](inputs/ET_raw_CG2.csv) · CSV table, 1.1 MB

| rec | smp | d26x | d26y | d13x | d13y | d06x | d06y | a13x | a13y |
|---|---|---|---|---|---|---|---|---|---|
| CALB1 | 0 | -26 | -6 | 4 | 26 | -6 | -19 | 5 | -6 |
| CALB1 | 1 | -25 | -13 | 2 | 37 | -15 | -21 | 12 | -7 |
| CALB1 | 2 | -23 | -10 | 9 | 28 | -17 | -16 | 12 | 6 |
| CALB1 | 3 | -22 | -5 | 6 | 13 | -8 | -16 | 13 | -5 |
| CALB1 | 4 | -19 | -5 | 7 | 17 | -12 | -13 | 12 | -8 |
| CALB1 | 5 | -12 | -7 | -5 | 7 | -8 | -1 | 9 | -9 |
| CALB1 | 6 | -6 | -6 | 1 | 5 | -2 | 4 | 12 | -10 |
| CALB1 | 7 | -2 | 2 | -2 | -4 | -1 | -3 | 10 | 2 |
| CALB1 | 8 | 13 | -8 | -2 | 0 | 2 | 7 | 9 | -2 |
| CALB1 | 9 | 15 | 10 | -7 | -6 | 6 | 16 | 4 | 5 |
| CALB1 | 10 | 20 | 8 | 1 | -14 | 22 | 11 | 14 | 2 |
| CALB1 | 11 | 22 | 10 | -6 | -30 | 25 | 9 | 10 | 3 |
| CALB1 | 12 | 28 | 11 | -6 | -30 | 45 | 21 | 8 | -3 |
| CALB1 | 13 | 26 | 5 | -20 | -53 | 88 | 9 | 11 | 2 |
| CALB1 | 14 | 40 | 15 | -29 | -61 | 141 | 1 | 6 | -1 |
| CALB1 | 15 | 34 | 21 | -34 | -99 | 223 | 3 | 7 | 0 |
| CALB1 | 16 | 58 | 33 | -44 | -143 | 345 | 33 | 6 | 1 |
| CALB1 | 17 | 39 | 58 | -8 | -205 | 483 | 152 | -2 | -4 |
| CALB1 | 18 | 2 | 77 | 138 | -242 | 577 | 492 | -3 | -6 |
| CALB1 | 19 | -112 | 102 | 423 | -284 | 595 | 1197 | -39 | -59 |
| CALB1 | 20 | -277 | 131 | 855 | -289 | 514 | 2190 | -128 | -194 |
| CALB1 | 21 | -438 | 149 | 1248 | -276 | 364 | 3068 | -305 | -472 |
| CALB1 | 22 | -494 | 151 | 1385 | -231 | 223 | 3319 | -539 | -859 |
| CALB1 | 23 | -409 | 125 | 1133 | -169 | 146 | 2693 | -756 | -1214 |
| CALB1 | 24 | -215 | 66 | 596 | -92 | 79 | 1423 | -895 | -1431 |
| CALB1 | 25 | 24 | -9 | -42 | -4 | 1 | -107 | -947 | -1489 |
| CALB1 | 26 | 253 | -63 | -675 | 87 | -72 | -1619 | -884 | -1407 |
| CALB1 | 27 | 434 | -118 | -1187 | 157 | -134 | -2813 | -725 | -1154 |
| CALB1 | 28 | 506 | -150 | -1382 | 223 | -244 | -3325 | -503 | -794 |
| CALB1 | 29 | 428 | -146 | -1219 | 263 | -389 | -2948 | -267 | -427 |
| CALB1 | 30 | 259 | -118 | -792 | 272 | -522 | -2011 | -110 | -164 |
| CALB1 | 31 | 99 | -99 | -372 | 255 | -597 | -1048 | -31 | -45 |
| CALB1 | 32 | 13 | -72 | -106 | 210 | -561 | -413 | -5 | -3 |
| CALB1 | 33 | -21 | -49 | 13 | 166 | -447 | -107 | -7 | 0 |
| CALB1 | 34 | -34 | -13 | 37 | 109 | -314 | -9 | 0 | 4 |
| CALB1 | 35 | -13 | -21 | 36 | 66 | -208 | 16 | 8 | -1 |
| CALB1 | 36 | -5 | -12 | 31 | 21 | -125 | 30 | 3 | 8 |
| CALB1 | 37 | -2 | -2 | 8 | 11 | -54 | 19 | -5 | -1 |
| CALB1 | 38 | 14 | 4 | -1 | -5 | -32 | 19 | 4 | -1 |
| CALB1 | 39 | 16 | 8 | 0 | -21 | -5 | 11 | 2 | 4 |
| CALB1 | 40 | 24 | 11 | 3 | -21 | -1 | 23 | 1 | 2 |
| CALB1 | 41 | 27 | 6 | -8 | -25 | 2 | 19 | 1 | -4 |
| CALB1 | 42 | 21 | 12 | -4 | -12 | 9 | 14 | 11 | -6 |
| CALB1 | 43 | 22 | 10 | -5 | -22 | 4 | 14 | 8 | 5 |
| CALB1 | 44 | 12 | 8 | 3 | -20 | 11 | 21 | 4 | -2 |
| CALB1 | 45 | 19 | 4 | 1 | -21 | 14 | 15 | 5 | 4 |
| CALB1 | 46 | 22 | 9 | 4 | -19 | 4 | 19 | 1 | 4 |
| CALB1 | 47 | 22 | 4 | -4 | -14 | 6 | 21 | -1 | 10 |
| CALB1 | 48 | 17 | 4 | -2 | -15 | 5 | 19 | -6 | -3 |
| CALB1 | 49 | 20 | 11 | -1 | -19 | 5 | 17 | -10 | 8 |
| CALB1 | 50 | 44 | 23 | -6 | -35 | 12 | 20 | -46 | 40 |
| CALB1 | 51 | 189 | 81 | -6 | -157 | 43 | 100 | -151 | 117 |
| CALB1 | 52 | 548 | 257 | -21 | -446 | 99 | 273 | -342 | 243 |
| CALB1 | 53 | 843 | 379 | -21 | -668 | 149 | 422 | -569 | 418 |
| CALB1 | 54 | 473 | 215 | -14 | -375 | 84 | 242 | -741 | 543 |
| CALB1 | 55 | -410 | -194 | 14 | 338 | -71 | -214 | -748 | 542 |
| CALB1 | 56 | -845 | -389 | 35 | 685 | -147 | -429 | -595 | 425 |
| CALB1 | 57 | -579 | -263 | 22 | 468 | -103 | -297 | -350 | 261 |
| CALB1 | 58 | -207 | -100 | 4 | 174 | -45 | -107 | -166 | 122 |

… (36,326 more rows in the original file)

## Helium\_leak\_log\_26-1187.pdf

[Open the file](inputs/Helium_leak_log_26-1187.pdf) · PDF, 4 KB

```
Fall Line Condenser & Exchanger, Inc. Helium leak test log
Job 26-1187. Bermuda Hundred Paperboard, SC-2. Wed 11 Nov 2026. Operator P. Daniels.
Shell side under vacuum on the mill vacuum pump, 2.1 in. HgA. Detector on the pump exhaust. Background 2.0E-07 mbar L/s, peaks are net of background. Both waterboxes open. Tube numbers per
SC2-101.
Time
Where helium went
Tube condition
Time on,
s
Peak, mbar
L/s
Lag, s
Remarks
08:20
Calibrated leak 1.0E-06 at shell
-
1.1E-06
22
System OK
08:35
Front tubesheet, R01-R10, C01-C12
tubes open
60
4.3E-06
26
Response
08:41
Front tubesheet, R01-R10, C13-C24
tubes open
60
none
08:47
Front tubesheet, R11-R20, C01-C12
tubes open
60
none
08:53
Front tubesheet, R11-R20, C13-C24
tubes open
60
2.9E-05
24
Response
09:10
Return tubesheet, same four blocks
tubes open
60 each
2.6E-05
31
Only block R11-R20, C13-C24 responded
09:35
All four plugs, hooded, both ends
plugged
45 each
none
R03-C08, R09-C14, R15-C20, R17-C22
09:50
Front, narrowed by row then tube in upper left block
tubes open
20 each
4.4E-06
24
R04-C06
10:02
Front, R04-C05, R04-C07, R03-C06, R05-C06
tubes open
30 each
none
10:20
Front, narrowed by row then tube in lower right block
tubes open
20 each
3.1E-05
23
R16-C21
10:31
Front, R16-C20
tubes open
30
8.0E-07
38
Repeated after 5 min pump down: none
10:38
Front, R15-C21, R17-C21, R16-C22
tubes open
30 each
none
10:55
R16-C21, bore filled through stopper, vented far end
stoppered
60
3.3E-05
22
11:04
R16-C21, spray front face
stoppered both ends, bore
purged with air
60
none
11:10
R16-C21, spray return face
stoppered both ends, bore
purged with air
60
none
11:30
R04-C06, bore filled through stopper, vented far end
stoppered
180
none
Held 3 min
11:41
R04-C06, spray front face
stoppered both ends, bore
purged with air
60
4.2E-06
25
Repeated twice, 4.2 and 4.4
11:52
R04-C06, spray return face
stoppered both ends, bore
purged with air
60
none
13:15
R11-C13, bore filled, vented far end
stoppered
180
none
On Jordan's suspect list
13:24
R08-C16, bore filled, vented far end
stoppered
180
none
On Jordan's suspect list
13:33
R16-C04, bore filled, vented far end
stoppered
180
none
On Jordan's suspect list
13:50
Calibrated leak 1.0E-06 at shell
-
1.0E-06
23
System OK
```

## IRIS\_and\_videoscope\_26-1187.xlsx

[Open the file](inputs/IRIS_and_videoscope_26-1187.xlsx) · Excel workbook, 7 KB

**Sheet: IRIS setup**

| Job | 26-1187  BHP SC-2 |
|---|---|
| Date | Wed 11 Nov 2026 |
| Operator | K. Li |
| Probe | 15 MHz immersion, 0.600 turbine, water coupled |
| Sound velocity | 0.2330 in/us |
| Setup check | Step block SB-2, 1018 steel: 0.100 step reads 0.100, 0.050 step reads 0.050 |
| Nominal wall | 0.049 in |
| Access | Front waterbox. Tube numbers and inches per SC2-101, inches from front tubesheet |
| Pull speed | 2 in/s |
| Tubes | Six, picked by Jordan and me off the ET field calls plus outer column and one clean tube |

**Sheet: IRIS readings**

| Tube | Span read, in | At, in | Wall in sound area, in | Min wall, in | Loss vs nominal | Remark |
|---|---|---|---|---|---|---|
| R02-C12 | full length |   | 0.0616 | 0.0611 | 0 | NDD |
| R05-C01 | 74 to 90 | 81.5 | 0.0618 | 0.0481 | 0.018 | OD side. NDD, under 5% |
| R07-C01 | 74 to 91 | 82 | 0.0615 | 0.0421 | 0.141 | OD side, long and smooth |
| R06-C10 | 55 to 59 | 57 | 0.0619 | 0.0308 | 0.371 | ID pit |
| R08-C16 | 86 to 90 | 88 | 0.0616 | 0.0612 | 0 | NDD. Lost signal for 2 or 3 revs at 88, came back |
| R14-C19 | 42 to 46 | 44.4 | 0.0617 | 0.036 | 0.265 | OD, next to S2, return side of plate |
| R14-C19 | 66 to 70 | 67.6 | 0.0617 | 0.0281 | 0.427 | OD, next to S3, front side of plate |

**Sheet: Videoscope**

| Tube | At, in from front tubesheet | What I saw |
|---|---|---|
| R02-C17 | 58 | Smooth inward bump, about 1/2 in long. No pit, no break in the surface |
| R04-C06 | full length | ID clean and bright. Nothing to see at either tube end |
| R06-C10 | 57 | Brown nodule about 3/16 in, bottom of tube. Pit under it after brushing |
| R07-C01 | 74 to 90 | ID clean, normal thin brown film |
| R08-C16 | 88 | Nodule about 1/8 in, bottom of tube. Brushed off, dark pinhead hole under it, could not see the bottom |
| R11-C13 | 81 to 82 | Nodule, bottom of tube. Pit under it |
| R12-C03 | 36 | ID clean |
| R14-C19 | 44 and 68 | ID clean at both places |
| R19-C05 | 33 | Nodule, bottom of tube |

## Mendez\_SC-2\_background\_11Nov.eml

[Open the file](inputs/Mendez_SC-2_background_11Nov.eml) · email, 2 KB

```
From: Leilani Mendez <lmendez@bermudahundredboard.com>
To: Debra Herrera <dherrera@falllinecx.com>
Cc: Jordan Foster <jfoster@falllinecx.com>
Date: Wed, 11 Nov 2026 17:48:12 -0500
Subject: SC-2 condenser, what I need before Tuesday

Debra,

Thanks for getting the crew in on short notice. Here is the background you asked for, and what I have to decide.

History
- Retubed 1998. Two tubes plugged in 2019, then two more in September 2025 (R15-C20, R17-C22). Nobody looked into why at the time, we just plugged them.
- Sodium in the hotwell started climbing on 19 October. It was up to 48 ppb by the time we came down on the 6th. Normal is under 3.
- The vacuum pump has been running harder since early summer. We found and fixed one leaking LP gland in August, and air in-leakage is still about 14 scfm against a normal 4.
- In April 2025 we dropped the old oxygen scavenger and went to a higher amine feed to hold condensate pH at 9.4 to 9.6. Before that we ran 8.8 to 9.0. Ammonia in the condensate went from about 0.2 ppm to 0.9 ppm. The vacuum pump seal water drain tested at 60 ppm last month.
- The river side went from chlorine to a non-oxidizing biocide in July 2026. We have seen more brown deposit in the waterboxes since.
- The HP drip line has come into the condenser at N7 since February 2024.

Our water treatment vendor says this is pitting under deposits from the river side, because of the July change. He has quoted $86,000 for an acid clean this outage plus going back to chlorine. I have to say yes or no by Tuesday noon.

Jordan told me last night that he has deep pits in R11-C13 and R08-C16 that could be through, and bad signals at the supports on both sides of the bundle, right side in the morning and left side in the evening. Is that still where you are? If both sides are going, I need to start the conversation about a retube.

We can pull two tubes on Tuesday. We have one tube puller and it will be at the front end. Pulled lengths can go to the lab the same day. Tell me which two.

We restart on the 21st.

Leilani Mendez
Utilities Maintenance Superintendent
Bermuda Hundred Paperboard LLC
```

## SC2-101\_Rev\_D\_condenser\_tube\_layout.pdf

[Open the file](inputs/SC2-101_Rev_D_condenser_tube_layout.pdf) · PDF, 27 KB

```
SCALE
Not to scale
DRAWN / DATE
T.R.W. 14-MAY-1987    Rev D 02-MAR-2024
DRAWING
SC2-101   Sheet 1 of 1   Rev D
TITLE
Tube layout and support plate arrangement
EQUIPMENT
No. 2 Turbine Surface Condenser, SC-2
OWNER
Bermuda Hundred Paperboard LLC, Chester, VA
TUBE LAYOUT - VIEWED FROM FRONT (INLET/OUTLET) WATERBOX, LOOKING TOWARD RETURN WATERBOX
R01
R02
R03
R04
R05
R06
R07
R08
R09
R10
R11
R12
R13
R14
R15
R16
R17
R18
R19
R20
C01
C02
C03
C04
C05
C06
C07
C08
C09
C10
C11
C12
C13
C14
C15
C16
C17
C18
C19
C20
C21
C22
C23
C24
N3 air off-take
(from air cooler)
AIR COOLER SECTION
R13-R18, C18-C23
N7  3" HP
drip return
2nd pass (outlet) R01-R10
1st pass (inlet) R11-R20
exhaust steam from above
tube plugged (both ends): R03-C08, R09-C14, R15-C20, R17-C22   - as of Sept 2025 outage
LONGITUDINAL ELEVATION - LOOKING AT RIGHT (N3) SIDE, FRONT WATERBOX AT LEFT
S1
S2
S3
S4
N7 (far side)
FRONT
W-BOX
RETURN
W-BOX
20"
24"
24"
28"
22"
82" to CL N7
118" between tubesheet inside faces
NOTES
1. Tubes: 480, 3/4" OD x 0.049" average wall, admiralty brass,
    ASTM B111 C44300, annealed. 120-1/8" long.
2. Tubesheets: 1" Muntz metal. Tubes roller expanded both ends,
    no seal weld. Return end flush.
3. Support plates S1-S4: 5/8" carbon steel, drilled 49/64".
4. Dimensions to support plate centerlines.
5. Tubes numbered by row from top and column from left,
    as viewed from front waterbox.
6. Shell side: exhaust steam, 2.5 in. HgA. Tube side: river water,
    two pass, 6.5 ft/s design.
7. Air cooler section enclosed by steel shroud, open at bottom.
REVISIONS
A   14-MAY-87   Issued for construction
B   22-OCT-98   Bundle retubed in kind, C44300
C   30-SEP-19   Plugged R09-C14, R03-C08
D   02-MAR-24   Added N7, 3" HP heater drip return, tie-in during
                          Feb outage. No internal baffle fitted.
D1  18-SEP-25   Plugged R15-C20, R17-C22 (redline)
```
