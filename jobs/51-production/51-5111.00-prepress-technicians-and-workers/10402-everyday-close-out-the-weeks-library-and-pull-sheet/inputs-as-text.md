# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PP-07\_plate\_art\_library.docx

[Open the file](inputs/PP-07_plate_art_library.docx) · Word document, 38 KB

#### 1. What is in it

- **Items.** One line per item, rev and die layout. CUR is what we run now. SUP is superseded; the line stays so the art can be found.

- **Plates.** One line per plate. A = active, in its bin. SCR = scrapped for wear or damage. OBS = pulled because the art or layout changed. SCR and OBS lines carry no bin. Dead lines are cleared out every January.

- **Bins.** One item per bin, all active plates together.

- **Dies.** Tooling keeps this sheet. Look, do not edit.

#### 2. Friday close-out

Work from the closed tickets, in job order.

- **Reprint.** Update Last job and Last run on the CUR line. Add the run to every plate used. If the pressroom changed a station and wants it kept, change it on the plate line.

- **New item.** Add the CUR line and the plate lines. Give it a bin.

- **Revision.** Add a CUR line for the new rev. Turn the old line to SUP and leave its last job and dates alone. Common plates keep their line, ID and count; change the Rev on the line. Replaced or dropped plates go OBS. The item stays in its bin.

- **Layout change.** Same as a revision, but the rev letter does not move. The plates are all new, so the old set goes OBS, its bin opens up, and the new set is binned by its own gear.

- **Scrapped plate.** Add the footage it ran, set it SCR, clear the bin. Scrapped is scrapped even if nothing has replaced it yet.

Put the reason and job number in Remarks on any plate that goes SCR or OBS, e.g. "Nick lane 2, J70644". Entered and By are for new lines only. Archive package and volume come off the weekly archive log.

#### 3. Impressions

One impression is one turn of the plate cylinder. Use gross feet, makeready included: feet x 12 / repeat, to the nearest 100. If a plate was changed mid-run, the remarks give the footage at the change. The old plate gets the feet up to there and the new one gets the rest.

#### 4. Distortion

Distortion % = 100 x (1 - K / repeat), two decimals. Gears are 1/8 CP.

| Plate | Presses | K     |
|-------|---------|-------|
| .067  | P2, P4  | 0.377 |
| .045  | P5      | 0.239 |

#### 5. Bins

| Row A  | Row B  | Row C   | Row D    |
|--------|--------|---------|----------|
| 64-79T | 80-95T | 96-111T | 112-128T |

New sets go in the lowest open bin in the row. Skip anything on HOLD.

#### 6. Weekly pull sheet

One line per order, in schedule order. Everything comes from the CUR line after close-out is in. Planned impressions are figured from planned gross feet, as in section 3.

- **P** Pull. Every station has an active plate with enough life left.

- **R** Pull, with a remake. One or more plates are scrapped or will run out of life. Name the stations in Remarks and list each plate on the Remake tab.

- **N** New item, or a rev we have not plated. Fill in the order columns only (run date through description) and the code. If there is a current rev, name it in Remarks.

If an item runs more than once in the week, judge life on the week's total. Code the first run R and list the plate once, against that job. Later runs that week are P.

Stations are written in press order, station, ink, anilox: 1 Yellow 1000/1.8 \| 2 Magenta 1000/1.8 \| 3 Cyan 1000/1.8 \| 4 Black 1000/1.8 \| 5 PMS 185 500/3.0

On the Remake tab, "Impr. after week" is the count to date plus everything planned for the week. Leave it blank on scrapped plates.

#### 7. Plate life

| Plate                     | Limit, impressions |
|---------------------------|--------------------|
| Screened (150 or 175 lpi) | 300,000            |
| Line                      | 500,000            |

If the count to date plus the planned run goes past the limit, remake the plate before the run.

## archive\_log\_wk07.txt

[Open the file](inputs/archive_log_wk07.txt) · text, 5 KB

```
CHOUTEAU LABEL & TAG   PREPRESS ARCHIVE
Weekly write log   Week 07   printed 02/13/2026 06:02
Scope: closed-job packages written 02/09/2026 - 02/12/2026
Straight reprints are not rewritten.

VOLUME ARC-118
------------------------------------------------------------------------------
02/09/2026 19:12   KRL-0612_A_D1032.zip             105.9 MB   job 71391   5 files
                     KRL-0612_A_1up.pdf                     18.4 MB
                     KRL-0612_A_88T_3x4.pdf                 35.9 MB
                     KRL-0612_A_1_Black.tif                 63.5 MB
                     KRL-0612_A_2_PMS300.tif                53.0 MB
                     ticket_71391.xml                        0.1 MB

02/10/2026 19:24   FBC-0807_B_D1294.zip             121.3 MB   job 71396   8 files
                     FBC-0807_B_1up.pdf                     25.7 MB
                     FBC-0807_B_88T_3x3.pdf                  9.7 MB
                     FBC-0807_B_1_Yellow.tif                20.9 MB
                     FBC-0807_B_2_Magenta.tif               31.4 MB
                     FBC-0807_B_3_Cyan.tif                  49.3 MB
                     FBC-0807_B_4_Black.tif                 10.8 MB
                     FBC-0807_B_5_PMS476.tif                47.8 MB
                     ticket_71396.xml                        0.1 MB

02/10/2026 19:44   GFD-0259_A_D1160.zip              69.3 MB   job 71401   5 files
                     GFD-0259_A_1up.pdf                     19.8 MB
                     GFD-0259_A_112T_2x3.pdf                11.6 MB
                     GFD-0259_A_1_Black.tif                 25.2 MB
                     GFD-0259_A_2_PMS185.tif                55.0 MB
                     ticket_71401.xml                        0.1 MB

02/10/2026 23:48   ARC-118 full, closed. Next volume ARC-119 mounted.

VOLUME ARC-119
------------------------------------------------------------------------------
02/11/2026 18:56   BBM-0532_C_D1380.zip             115.2 MB   job 71405   7 files
                     BBM-0532_C_1up.pdf                     14.6 MB
                     BBM-0532_C_108T_3x3.pdf                31.2 MB
                     BBM-0532_C_1_Yellow.tif                37.8 MB
                     BBM-0532_C_2_Magenta.tif               46.9 MB
                     BBM-0532_C_3_Cyan.tif                  25.9 MB
                     BBM-0532_C_4_Black.tif                 29.3 MB
                     ticket_71405.xml                        0.1 MB

02/11/2026 19:35   SGB-0190_B_D1168.zip             166.7 MB   job 71408   8 files
                     SGB-0190_B_1up.pdf                     22.0 MB
                     SGB-0190_B_100T_4x4.pdf                35.9 MB
                     SGB-0190_B_1_White.tif                 49.4 MB
                     SGB-0190_B_2_Yellow.tif                51.3 MB
                     SGB-0190_B_3_Magenta.tif               25.3 MB
                     SGB-0190_B_4_Cyan.tif                  30.7 MB
                     SGB-0190_B_5_Black.tif                 54.2 MB
                     ticket_71408.xml                        0.1 MB

02/11/2026 20:08   EWC-0127_A_D1155.zip             135.0 MB   job 71410   8 files
                     EWC-0127_A_1up.pdf                     27.0 MB
                     EWC-0127_A_96T_3x3.pdf                 18.0 MB
                     EWC-0127_A_1_White.tif                 17.7 MB
                     EWC-0127_A_2_Yellow.tif                27.1 MB
                     EWC-0127_A_3_Magenta.tif               54.1 MB
                     EWC-0127_A_4_Cyan.tif                  11.0 MB
                     EWC-0127_A_5_Black.tif                 62.7 MB
                     ticket_71410.xml                        0.1 MB

02/12/2026 19:12   MVH-0228_B_D1088.zip             126.4 MB   job 71415   7 files
                     MVH-0228_B_1up.pdf                      5.4 MB
                     MVH-0228_B_100T_3x3.pdf                16.4 MB
                     MVH-0228_B_1_Yellow.tif                58.4 MB
                     MVH-0228_B_2_Magenta.tif               39.2 MB
                     MVH-0228_B_3_Cyan.tif                  35.7 MB
                     MVH-0228_B_4_Black.tif                 48.6 MB
                     ticket_71415.xml                        0.1 MB

02/12/2026 19:39   HCS-0538_A_D1022.zip             101.4 MB   job 71420   6 files
                     HCS-0538_A_1up.pdf                     18.6 MB
                     HCS-0538_A_100T_2x2.pdf                 8.6 MB
                     HCS-0538_A_1_Black.tif                 57.0 MB
                     HCS-0538_A_2_PMS286.tif                37.3 MB
                     HCS-0538_A_3_PMS1505.tif               42.0 MB
                     ticket_71420.xml                        0.1 MB

8 packages written. 0 errors.
END OF LOG
```

## closed\_tickets\_wk07.pdf

[Open the file](inputs/closed_tickets_wk07.pdf) · PDF, 43 KB

```
--- page 1 of 14 ---
CHOUTEAU LABEL & TAG CO.
FLEXO JOB TICKET
CLOSED
JOB NO.
71388
TYPE
REPRINT
ITEM
OGP-0428
REV
B
CUST PART NO.
OGP1346-02
CUSTOMER
Old Gravois Provisions
DESCRIPTION
BBQ Sauce Original 18 oz
CUST PO
28457
QTY ORDERED
160,000
CSR
Kavita Cunningham
PRESS
P4
RUN DATE
02/09/26
LAYOUT AND MATERIAL
ACROSS IN.
3.125
AROUND IN.
3.3125
CORNER RAD.
0.25
DIE
D1081
GEAR
84T
NO. ACROSS
3
NO. AROUND
3
UNWIND
#2
STOCK
2.6 mil white BOPP, perm
FINISH
UV gloss flood
PLATE THICKNESS
.067
PRINT STATIONS
Stn
Ink
Anilox lpi/bcm
Screen lpi
Plate ID
Source
Made
After run
1
Yellow
1000/1.8
150
P40685
REUSE
09/11/25
OK
2
Magenta
1000/1.8
150
P40686
REUSE
09/11/25
OK
3
Cyan
1000/1.8
150
P40700
REUSE
09/11/25
OK
4
Black
1000/1.8
150
P40701
REUSE
09/11/25
OK
5
PMS 1795
500/3.0
LINE
P40702
REUSE
09/11/25
OK
-
UV gloss flood
no plate
PRESS RUN
SHIFT
2nd
OPERATOR
A. Peters
GROSS FT (INCL. MAKEREADY)
18,400
GOOD LABELS
169,800
PRESSROOM REMARKS (KEYED AT PRESS)
Ran clean. No changes.
TICKET CLOSED BY
J. Fontenot, Pressroom
CLOSED
02/09/26
LIBRARY ENTERED BY
DATE
Week 07 closed tickets   Job 71388
1 of 14

--- page 2 of 14 ---
CHOUTEAU LABEL & TAG CO.
FLEXO JOB TICKET
CLOSED
JOB NO.
71391
TYPE
NEW ITEM
ITEM
KRL-0612
REV
A
CUST PART NO.
477776
CUSTOMER
Kessler Research Labs
DESCRIPTION
Elution Buffer 250 mL
CUST PO
PO-86792
QTY ORDERED
80,000
CSR
Kavita Cunningham
PRESS
P2
RUN DATE
02/09/26
LAYOUT AND MATERIAL
ACROSS IN.
2.875
AROUND IN.
2.5625
CORNER RAD.
0.125
DIE
D1032
GEAR
88T
NO. ACROSS
3
NO. AROUND
4
UNWIND
#4
STOCK
2.6 mil white BOPP, perm
FINISH
1.0 mil gloss lam
PLATE THICKNESS
.067
PRINT STATIONS
Stn
Ink
Anilox lpi/bcm
Screen lpi
Plate ID
Source
Made
After run
1
Black
800/2.2
LINE
P41214
NEW
02/05/26
OK
2
PMS 300
500/3.0
LINE
P41215
NEW
02/05/26
OK
-
1.0 mil gloss lam
no plate
PRESS RUN
SHIFT
1st
OPERATOR
W. Fowler
GROSS FT (INCL. MAKEREADY)
7,300
GOOD LABELS
81,000
PRESSROOM REMARKS (KEYED AT PRESS)
First run. Cust approved at press.
TICKET CLOSED BY
J. Fontenot, Pressroom
CLOSED
02/09/26
LIBRARY ENTERED BY
DATE
Week 07 closed tickets   Job 71391
2 of 14

--- page 3 of 14 ---
CHOUTEAU LABEL & TAG CO.
FLEXO JOB TICKET
CLOSED
JOB NO.
71394
TYPE
REPRINT
ITEM
DSD-0424
REV
D
CUST PART NO.
DS5121-12
CUSTOMER
Daly Spice & Dry Goods
DESCRIPTION
Ground Cumin 2.2 oz
CUST PO
PO 81062
QTY ORDERED
810,000
CSR
Evelyn Ferguson
PRESS
P4
RUN DATE
02/10/26
LAYOUT AND MATERIAL
ACROSS IN.
1.875
AROUND IN.
1.5625
CORNER RAD.
0.125
DIE
D1111
GEAR
112T
NO. ACROSS
6
NO. AROUND
8
UNWIND
#1
STOCK
60# semi-gloss, perm
FINISH
UV gloss flood
PLATE THICKNESS
.067
PRINT STATIONS
Stn
Ink
Anilox lpi/bcm
Screen lpi
Plate ID
Source
Made
After run
1
Yellow
1000/1.8
150
P40817
REUSE
09/29/25
OK
2
Magenta
1000/1.8
150
P40820
REUSE
09/29/25
OK
3
Cyan
1000/1.8
150
P40825
REUSE
09/29/25
OK
4
Black
1000/1.8
150
P40827
REUSE
09/29/25
SCRAP
4
Black
1000/1.8
150
P41228
NEW
02/10/26
OK
5
PMS 199
500/3.0
LINE
P40107
REUSE
03/17/25
OK
-
UV gloss flood
no plate
PRESS RUN
SHIFT
2nd
OPERATOR
A. Peters
GROSS FT (INCL. MAKEREADY)
22,600
GOOD LABELS
840,100
PRESSROOM REMARKS (KEYED AT PRESS)
Black split thru UPC at 9,800 ft. Scott remade same file, P41228. Ran balance of job on
new plate. Old black in scrap.
TICKET CLOSED BY
J. Fontenot, Pressroom
CLOSED
02/10/26
LIBRARY ENTERED BY
DATE
Week 07 closed tickets   Job 71394
3 of 14

--- page 4 of 14 ---
CHOUTEAU LABEL & TAG CO.
FLEXO JOB TICKET
CLOSED
JOB NO.
71396
TYPE
REVISION
ITEM
FBC-0807
REV
B
CUST PART NO.
FB9920-02
CUSTOMER
Fort Bellefontaine Coffee
DESCRIPTION
House Blend 12 oz
CUST PO
PO-11506
QTY ORDERED
140,000
CSR
Evelyn Ferguson
PRESS
P4
RUN DATE
02/10/26
LAYOUT AND MATERIAL
ACROSS IN.
3
AROUND IN.
3.5625
CORNER RAD.
0.125
DIE
D1294
GEAR
88T
NO. ACROSS
3
NO. AROUND
3
UNWIND
#1
STOCK
60# semi-gloss, perm
FINISH
UV matte flood
PLATE THICKNESS
.067
PRINT STATIONS
Stn
Ink
Anilox lpi/bcm
Screen lpi
Plate ID
Source
Made
After run
1
Yellow
1000/1.8
150
P40512
COMMON
08/06/25
OK
2
Magenta
1000/1.8
150
P40517
COMMON
08/06/25
OK
3
Cyan
1000/1.8
150
P40520
COMMON
08/06/25
OK
4
Black
1000/1.8
150
P41216
NEW
02/06/26
OK
5
PMS 476
500/3.0
LINE
P41219
NEW
02/06/26
OK
-
UV matte flood
no plate
PRESS RUN
SHIFT
2nd
OPERATOR
A. Peters
GROSS FT (INCL. MAKEREADY)
16,900
GOOD LABELS
148,400
PRESSROOM REMARKS (KEYED AT PRESS)
Rev B: new net wt + UPC, brown solid reshaped. Y M C common w/ rev A. Old black + PMS
pulled.
TICKET CLOSED BY
J. Fontenot, Pressroom
CLOSED
02/10/26
LIBRARY ENTERED BY
DATE
Week 07 closed tickets   Job 71396
4 of 14

--- page 5 of 14 ---
CHOUTEAU LABEL & TAG CO.
FLEXO JOB TICKET
CLOSED
JOB NO.
71399
TYPE
REPRINT
ITEM
RKB-0120
REV
A
CUST PART NO.
RRB1265-B
CUSTOMER
Rock Road Brewing
DESCRIPTION
Hazy IPA 16 oz Can
CUST PO
78025
QTY ORDERED
240,000
CSR
Evelyn Ferguson
PRESS
P5
RUN DATE
02/10/26
LAYOUT AND MATERIAL
ACROSS IN.
2.5
AROUND IN.
3.25
CORNER RAD.
0.125
DIE
D1073
GEAR
108T
NO. ACROSS
4
NO. AROUND
4
UNWIND
#2
STOCK
2.0 mil silver BOPP, perm
FINISH
UV gloss flood
PLATE THICKNESS
.045
PRINT STATIONS
Stn
Ink
Anilox lpi/bcm
Screen lpi
Plate ID
Source
Made
After run
1
White
300/5.5
LINE
P40660
REUSE
09/01/25
OK
2
Yellow
1000/1.8
175
P40939
REUSE
10/27/25
OK
3
Magenta
1000/1.8
175
P40948
REUSE
10/27/25
OK
4
Cyan
1000/1.8
175
P40949
REUSE
10/27/25
OK
5
Black
1000/1.8
175
P40954
REUSE
10/27/25
OK
6
PMS 185
500/3.0
LINE
P40663
REUSE
09/01/25
OK
-
UV gloss flood
no plate
PRESS RUN
SHIFT
2nd
OPERATOR
W. Fowler
GROSS FT (INCL. MAKEREADY)
19,500
GOOD LABELS
249,400
PRESSROOM REMARKS (KEYED AT PRESS)
White too thin off the 360. Went to 300/5.5, cust likes it. Keep the 300 for next time.
TICKET CLOSED BY
J. Fontenot, Pressroom
CLOSED
02/10/26
LIBRARY ENTERED BY
DATE
Week 07 closed tickets   Job 71399
5 of 14

--- page 6 of 14 ---
CHOUTEAU LABEL & TAG CO.
FLEXO JOB TICKET
CLOSED
JOB NO.
71401
TYPE
NEW ITEM
ITEM
GFD-0259
REV
A
CUST PART NO.
404428
CUSTOMER
Gasconade Freight & Distribution
DESCRIPTION
Customs Hold Tag
CUST PO
73063
QTY ORDERED
21,000
CSR
Kavita Cunningham
PRESS
P2
RUN DATE
02/10/26
LAYOUT AND MATERIAL
ACROSS IN.
3.375
AROUND IN.
4.5
CORNER RAD.
0.125
DIE
D1160
GEAR
112T
NO. ACROSS
2
NO. AROUND
3
UNWIND
#4
STOCK
10 pt C1S tag
FINISH
None
PLATE THICKNESS
.067
PRINT STATIONS
Stn
Ink
Anilox lpi/bcm
Screen lpi
Plate ID
Source
Made
After run
1
Black
800/2.2
LINE
P41220
NEW
02/09/26
OK
2
PMS 185
500/3.0
LINE
P41221
NEW
02/09/26
OK
PRESS RUN
SHIFT
1st
OPERATOR
W. Fowler
GROSS FT (INCL. MAKEREADY)
5,200
GOOD LABELS
21,800
PRESSROOM REMARKS (KEYED AT PRESS)
First run OK. Tag stock, no liner, rewind in 8 in. rolls.
TICKET CLOSED BY
J. Fontenot, Pressroom
CLOSED
02/10/26
LIBRARY ENTERED BY
DATE
Week 07 closed tickets   Job 71401
6 of 14

--- page 7 of 14 ---
CHOUTEAU LABEL & TAG CO.
FLEXO JOB TICKET
CLOSED
JOB NO.
71403
TYPE
REPRINT
ITEM
NVS-0779
REV
B
CUST PART NO.
NV3195-B
CUSTOMER
Northside Vitamin & Supplement
DESCRIPTION
Magnesium 90 ct
CUST PO
PO 30372
QTY ORDERED
260,000
CSR
Evelyn Ferguson
PRESS
P5
RUN DATE
02/11/26
LAYOUT AND MATERIAL
ACROSS IN.
2.875
AROUND IN.
3.875
CORNER RAD.
0.0625
DIE
D1260
GEAR
64T
NO. ACROSS
4
NO. AROUND
2
UNWIND
#3
STOCK
2.6 mil white BOPP, perm
FINISH
1.0 mil gloss lam
PLATE THICKNESS
.045
PRINT STATIONS
Stn
Ink
Anilox lpi/bcm
Screen lpi
Plate ID
Source
Made
After run
1
Yellow
1000/1.8
175
P40735
REUSE
09/12/25
OK
2
Magenta
1000/1.8
175
P40744
REUSE
09/12/25
SCRAP
3
Cyan
1000/1.8
175
P40749
REUSE
09/12/25
OK
4
Black
1000/1.8
175
P40750
REUSE
09/12/25
OK
5
PMS 872
500/3.0
LINE
P40755
REUSE
09/12/25
OK
-
1.0 mil gloss lam
no plate
PRESS RUN
SHIFT
2nd
OPERATOR
W. Fowler
GROSS FT (INCL. MAKEREADY)
24,600
GOOD LABELS
267,300
PRESSROOM REMARKS (KEYED AT PRESS)
Magenta nicked lane 3 at washup after the run. Labels good. Scrapped the plate, NOT
remade.
TICKET CLOSED BY
J. Fontenot, Pressroom
CLOSED
02/11/26
LIBRARY ENTERED BY
DATE
Week 07 closed tickets   Job 71403
7 of 14

--- page 8 of 14 ---
CHOUTEAU LABEL & TAG CO.
FLEXO JOB TICKET
CLOSED
JOB NO.
71405
TYPE
LAYOUT CHANGE
ITEM
BBM-0532
REV
C
CUST PART NO.
BB1659-A
CUSTOMER
Big Bend Meats
DESCRIPTION
Toasted Ravioli 24 ct
CUST PO
46315
QTY ORDERED
100,000
CSR
Evelyn Ferguson
PRESS
P4
RUN DATE
02/11/26
LAYOUT AND MATERIAL
ACROSS IN.
3.75
AROUND IN.
4.375
CORNER RAD.
0.125
DIE
D1380
GEAR
108T
NO. ACROSS
3
NO. AROUND
3
UNWIND
#3
STOCK
60# semi-gloss, freezer
FINISH
UV gloss flood
PLATE THICKNESS
.067
PRINT STATIONS
Stn
Ink
Anilox lpi/bcm
Screen lpi
Plate ID
Source
Made
After run
1
Yellow
1000/1.8
150
P41222
NEW
02/09/26
OK
2
Magenta
1000/1.8
150
P41223
NEW
02/09/26
OK
3
Cyan
1000/1.8
150
P41226
NEW
02/09/26
OK
4
Black
1000/1.8
150
P41227
NEW
02/09/26
OK
-
UV gloss flood
no plate
PRESS RUN
SHIFT
1st
OPERATOR
A. Peters
GROSS FT (INCL. MAKEREADY)
14,700
GOOD LABELS
104,600
PRESSROOM REMARKS (KEYED AT PRESS)
Moved off D1066 on P2 to new 3-wide die on P4. Art same, rev stays C. Whole new set at
108T. Old 72T set pulled.
TICKET CLOSED BY
J. Fontenot, Pressroom
CLOSED
02/11/26
LIBRARY ENTERED BY
DATE
Week 07 closed tickets   Job 71405
8 of 14

--- page 9 of 14 ---
CHOUTEAU LABEL & TAG CO.
FLEXO JOB TICKET
CLOSED
JOB NO.
71408
TYPE
REVISION
ITEM
SGB-0190
REV
B
CUST PART NO.
SG1065-B
CUSTOMER
Shaw Garden Botanicals
DESCRIPTION
Lavender Lotion 8 oz
CUST PO
PO 64085
QTY ORDERED
160,000
CSR
Kavita Cunningham
PRESS
P5
RUN DATE
02/11/26
LAYOUT AND MATERIAL
ACROSS IN.
2.5
AROUND IN.
2.9375
CORNER RAD.
0.0625
DIE
D1168
GEAR
100T
NO. ACROSS
4
NO. AROUND
4
UNWIND
#4
STOCK
2.0 mil clear BOPP, perm
FINISH
1.0 mil gloss lam
PLATE THICKNESS
.045
PRINT STATIONS
Stn
Ink
Anilox lpi/bcm
Screen lpi
Plate ID
Source
Made
After run
1
White
360/4.5
LINE
P40756
COMMON
09/16/25
OK
2
Yellow
1000/1.8
175
P40770
COMMON
09/16/25
OK
3
Magenta
1000/1.8
175
P40784
COMMON
09/16/25
OK
4
Cyan
1000/1.8
175
P40793
COMMON
09/16/25
OK
5
Black
1000/1.8
175
P41229
NEW
02/10/26
OK
-
1.0 mil gloss lam
no plate
PRESS RUN
SHIFT
1st
OPERATOR
W. Fowler
GROSS FT (INCL. MAKEREADY)
12,200
GOOD LABELS
165,100
PRESSROOM REMARKS (KEYED AT PRESS)
Rev B: ingredient copy only. Black new, rest common w/ rev A.
TICKET CLOSED BY
J. Fontenot, Pressroom
CLOSED
02/11/26
LIBRARY ENTERED BY
DATE
Week 07 closed tickets   Job 71408
9 of 14

--- page 10 of 14 ---
CHOUTEAU LABEL & TAG CO.
FLEXO JOB TICKET
CLOSED
JOB NO.
71410
TYPE
NEW ITEM
ITEM
EWC-0127
REV
A
CUST PART NO.
EW8321-01
CUSTOMER
Eads Water Co.
DESCRIPTION
Sparkling Peach 16.9 oz
CUST PO
PO-19097
QTY ORDERED
120,000
CSR
Kavita Cunningham
PRESS
P5
RUN DATE
02/11/26
LAYOUT AND MATERIAL
ACROSS IN.
3.25
AROUND IN.
3.875
CORNER RAD.
0.25
DIE
D1155
GEAR
96T
NO. ACROSS
3
NO. AROUND
3
UNWIND
#4
STOCK
2.0 mil clear BOPP, perm
FINISH
UV gloss flood
PLATE THICKNESS
.045
PRINT STATIONS
Stn
Ink
Anilox lpi/bcm
Screen lpi
Plate ID
Source
Made
After run
1
White
360/4.5
LINE
P41232
NEW
02/10/26
OK
2
Yellow
1000/1.8
175
P41235
NEW
02/10/26
OK
3
Magenta
1000/1.8
175
P41236
NEW
02/10/26
OK
4
Cyan
1000/1.8
175
P41237
NEW
02/10/26
OK
5
Black
1000/1.8
175
P41238
NEW
02/10/26
OK
-
UV gloss flood
no plate
PRESS RUN
SHIFT
1st
OPERATOR
W. Fowler
GROSS FT (INCL. MAKEREADY)
15,800
GOOD LABELS
126,800
PRESSROOM REMARKS (KEYED AT PRESS)
First run. Matched to Sparkling Lime.
TICKET CLOSED BY
J. Fontenot, Pressroom
CLOSED
02/11/26
LIBRARY ENTERED BY
DATE
Week 07 closed tickets   Job 71410
10 of 14

--- page 11 of 14 ---
CHOUTEAU LABEL & TAG CO.
FLEXO JOB TICKET
CLOSED
JOB NO.
71412
TYPE
REPRINT
ITEM
AUD-0596
REV
A
CUST PART NO.
AD5438-10
CUSTOMER
Auburn Dairy
DESCRIPTION
Whole Milk 1/2 gal
CUST PO
PO 63842
QTY ORDERED
330,000
CSR
Kavita Cunningham
PRESS
P4
RUN DATE
02/12/26
LAYOUT AND MATERIAL
ACROSS IN.
3.875
AROUND IN.
3.8125
CORNER RAD.
0.125
DIE
D1039
GEAR
64T
NO. ACROSS
3
NO. AROUND
2
UNWIND
#4
STOCK
2.6 mil white BOPP, perm
FINISH
UV gloss flood
PLATE THICKNESS
.067
PRINT STATIONS
Stn
Ink
Anilox lpi/bcm
Screen lpi
Plate ID
Source
Made
After run
1
Yellow
1000/1.8
150
P40329
REUSE
06/19/25
OK
2
Magenta
1000/1.8
150
P40331
REUSE
06/19/25
OK
3
Cyan
1000/1.8
150
P40332
REUSE
06/19/25
OK
4
Black
1000/1.8
150
P40337
REUSE
06/19/25
OK
-
UV gloss flood
no plate
PRESS RUN
SHIFT
1st
OPERATOR
A. Peters
GROSS FT (INCL. MAKEREADY)
41,600
GOOD LABELS
342,800
PRESSROOM REMARKS (KEYED AT PRESS)
Long run. Plates washed and back OK.
TICKET CLOSED BY
J. Fontenot, Pressroom
CLOSED
02/13/26
LIBRARY ENTERED BY
DATE
Week 07 closed tickets   Job 71412
11 of 14

--- page 12 of 14 ---
CHOUTEAU LABEL & TAG CO.
FLEXO JOB TICKET
CLOSED
JOB NO.
71415
TYPE
REVISION
ITEM
MVH-0228
REV
B
CUST PART NO.
MVH3227-02
CUSTOMER
Meramec Valley Honey Co.
DESCRIPTION
Hot Honey 16 oz
CUST PO
PO 33543
QTY ORDERED
90,000
CSR
Kavita Cunningham
PRESS
P4
RUN DATE
02/12/26
LAYOUT AND MATERIAL
ACROSS IN.
3.5
AROUND IN.
4.0625
CORNER RAD.
0.125
DIE
D1088
GEAR
100T
NO. ACROSS
3
NO. AROUND
3
UNWIND
#4
STOCK
60# semi-gloss, perm
FINISH
UV gloss flood
PLATE THICKNESS
.067
PRINT STATIONS
Stn
Ink
Anilox lpi/bcm
Screen lpi
Plate ID
Source
Made
After run
1
Yellow
1000/1.8
150
P41239
NEW
02/11/26
OK
2
Magenta
1000/1.8
150
P41242
NEW
02/11/26
OK
3
Cyan
1000/1.8
150
P40899
COMMON
10/23/25
OK
4
Black
1000/1.8
150
P40908
COMMON
10/23/25
OK
-
UV gloss flood
no plate
PRESS RUN
SHIFT
1st
OPERATOR
A. Peters
GROSS FT (INCL. MAKEREADY)
11,600
GOOD LABELS
88,000
PRESSROOM REMARKS (KEYED AT PRESS)
Rev B drops PMS 185, flame now built out of process. New yellow + magenta. Cyan and black
common w/ rev A. Old Y, M, PMS 185 pulled.
TICKET CLOSED BY
J. Fontenot, Pressroom
CLOSED
02/13/26
LIBRARY ENTERED BY
DATE
Week 07 closed tickets   Job 71415
12 of 14

--- page 13 of 14 ---
CHOUTEAU LABEL & TAG CO.
FLEXO JOB TICKET
CLOSED
JOB NO.
71417
TYPE
REPRINT
ITEM
CRW-0485
REV
B
CUST PART NO.
CW9028-12
CUSTOMER
Cuivre River Winery
DESCRIPTION
Vignoles 750 mL
CUST PO
60142
QTY ORDERED
100,000
CSR
Kavita Cunningham
PRESS
P2
RUN DATE
02/12/26
LAYOUT AND MATERIAL
ACROSS IN.
2.625
AROUND IN.
2.75
CORNER RAD.
0.125
DIE
D1363
GEAR
92T
NO. ACROSS
3
NO. AROUND
4
UNWIND
#4
STOCK
70# estate wine, perm
FINISH
UV matte flood
PLATE THICKNESS
.067
PRINT STATIONS
Stn
Ink
Anilox lpi/bcm
Screen lpi
Plate ID
Source
Made
After run
1
Black
800/2.2
LINE
P40375
REUSE
07/14/25
OK
2
PMS 425
500/3.0
LINE
P40376
REUSE
07/14/25
OK
3
PMS 123
500/3.0
LINE
P40703
REUSE
09/12/25
OK
-
UV matte flood
no plate
PRESS RUN
SHIFT
2nd
OPERATOR
W. Fowler
GROSS FT (INCL. MAKEREADY)
9,400
GOOD LABELS
102,000
PRESSROOM REMARKS (KEYED AT PRESS)
OK.
TICKET CLOSED BY
J. Fontenot, Pressroom
CLOSED
02/13/26
LIBRARY ENTERED BY
DATE
Week 07 closed tickets   Job 71417
13 of 14

--- page 14 of 14 ---
CHOUTEAU LABEL & TAG CO.
FLEXO JOB TICKET
CLOSED
JOB NO.
71420
TYPE
NEW ITEM
ITEM
HCS-0538
REV
A
CUST PART NO.
HC2433-01
CUSTOMER
Hollins Chemical Supply
DESCRIPTION
Floor Stripper 5 gal
CUST PO
54561
QTY ORDERED
35,000
CSR
Evelyn Ferguson
PRESS
P4
RUN DATE
02/12/26
LAYOUT AND MATERIAL
ACROSS IN.
4.75
AROUND IN.
6.125
CORNER RAD.
0.125
DIE
D1022
GEAR
100T
NO. ACROSS
2
NO. AROUND
2
UNWIND
#4
STOCK
3.4 mil white vinyl, perm
FINISH
1.0 mil gloss lam
PLATE THICKNESS
.067
PRINT STATIONS
Stn
Ink
Anilox lpi/bcm
Screen lpi
Plate ID
Source
Made
After run
1
Black
800/2.2
LINE
P41243
NEW
02/11/26
OK
2
PMS 286
500/3.0
LINE
P41244
NEW
02/11/26
OK
3
PMS 1505
500/3.0
LINE
P41245
NEW
02/11/26
OK
-
1.0 mil gloss lam
no plate
PRESS RUN
SHIFT
2nd
OPERATOR
A. Peters
GROSS FT (INCL. MAKEREADY)
10,900
GOOD LABELS
36,600
PRESSROOM REMARKS (KEYED AT PRESS)
First run. Matched to Degreaser 5 gal for density.
TICKET CLOSED BY
J. Fontenot, Pressroom
CLOSED
02/13/26
LIBRARY ENTERED BY
DATE
Week 07 closed tickets   Job 71420
14 of 14
```

## plate\_library.xlsx

[Open the file](inputs/plate_library.xlsx) · Excel workbook, 63 KB

**Sheet: Items**

| Flexo Plate &amp; Art Library: Items |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Active through jobs closed 02/06/26   \|   Procedure PP-07 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Rev | Status | Customer | Cust part no. | Description | Across in. | Around in. | Corner rad. | Die | Gear teeth | Repeat in. | No. across | No. around | Unwind | Stock |
| AUD-0596 | A | CUR | Auburn Dairy | AD5438-10 | Whole Milk 1/2 gal | 3.875 | 3.8125 | 0.125 | D1039 | 64 | 8 | 3 | 2 | 4 | 2.6 mil white BOPP, perm |
| AUD-0599 | D | CUR | Auburn Dairy | AD8877-02 | 2% Milk 1/2 gal | 3.875 | 3.8125 | 0.125 | D1039 | 64 | 8 | 3 | 2 | 4 | 2.6 mil white BOPP, perm |
| AUD-0600 | A | CUR | Auburn Dairy | AD2089-12 | Chocolate Milk 1/2 gal | 3.875 | 3.8125 | 0.125 | D1039 | 64 | 8 | 3 | 2 | 1 | 2.6 mil white BOPP, perm |
| AUD-0601 | B | CUR | Auburn Dairy | AD4451-02 | Buttermilk 1/2 gal | 3.875 | 3.8125 | 0.125 | D1039 | 64 | 8 | 3 | 2 | 1 | 2.6 mil white BOPP, perm |
| AUD-0602 | D | CUR | Auburn Dairy | AD3744-01 | Cottage Cheese Lid 16 oz | 3 | 1.9375 | 0.125 | D1062 | 100 | 12.5 | 3 | 6 | 4 | 2.6 mil white BOPP, perm |
| AUD-0603 | B | CUR | Auburn Dairy | AD7624-B | Sour Cream Lid 16 oz | 3 | 1.9375 | 0.125 | D1062 | 100 | 12.5 | 3 | 6 | 4 | 2.6 mil white BOPP, perm |
| BBM-0523 | D | CUR | Big Bend Meats | BB7791-B | Ground Beef 80/20 1 lb | 3.5 | 3.5 | 0.25 | D1302 | 88 | 11 | 2 | 3 | 4 | 60# semi-gloss, freezer |
| BBM-0524 | A | SUP | Big Bend Meats | BB6730-A | Ground Beef 90/10 1 lb | 3.5 | 3.5 | 0.25 | D1302 | 88 | 11 | 2 | 3 | 2 | 60# semi-gloss, freezer |
| BBM-0524 | B | CUR | Big Bend Meats | BB6730-A | Ground Beef 90/10 1 lb | 3.5 | 3.5 | 0.25 | D1302 | 88 | 11 | 2 | 3 | 2 | 60# semi-gloss, freezer |
| BBM-0525 | A | CUR | Big Bend Meats | BB8970-01 | Bratwurst 5 ct | 3.5 | 3.5 | 0.25 | D1302 | 88 | 11 | 2 | 3 | 4 | 60# semi-gloss, freezer |
| BBM-0528 | B | SUP | Big Bend Meats | BB7345-10 | Italian Sausage 5 ct | 3.5 | 3.5 | 0.25 | D1302 | 88 | 11 | 2 | 3 | 1 | 60# semi-gloss, freezer |
| BBM-0528 | C | CUR | Big Bend Meats | BB7345-10 | Italian Sausage 5 ct | 3.5 | 3.5 | 0.25 | D1302 | 88 | 11 | 2 | 3 | 1 | 60# semi-gloss, freezer |
| BBM-0530 | C | CUR | Big Bend Meats | BB8434-12 | Salsiccia Links | 3.375 | 4.5 | 0.125 | D1161 | 112 | 14 | 3 | 3 | 4 | 60# semi-gloss, freezer |
| BBM-0531 | B | CUR | Big Bend Meats | BB8290-10 | Pork Steaks | 3.375 | 4.5 | 0.125 | D1161 | 112 | 14 | 3 | 3 | 3 | 60# semi-gloss, freezer |
| BBM-0532 | C | CUR | Big Bend Meats | BB1659-A | Toasted Ravioli 24 ct | 3.75 | 4.375 | 0.125 | D1066 | 72 | 9 | 2 | 2 | 3 | 60# semi-gloss, freezer |
| CRW-0484 | D | CUR | Cuivre River Winery | CW3042-B | Norton 750 mL | 2.625 | 2.75 | 0.125 | D1363 | 92 | 11.5 | 3 | 4 | 3 | 70# estate wine, perm |
| CRW-0485 | A | SUP | Cuivre River Winery | CW9028-12 | Vignoles 750 mL | 2.625 | 2.75 | 0.125 | D1363 | 92 | 11.5 | 3 | 4 | 4 | 70# estate wine, perm |
| CRW-0485 | B | CUR | Cuivre River Winery | CW9028-12 | Vignoles 750 mL | 2.625 | 2.75 | 0.125 | D1363 | 92 | 11.5 | 3 | 4 | 4 | 70# estate wine, perm |
| CRW-0486 | C | CUR | Cuivre River Winery | CW3353-12 | Chambourcin 750 mL | 2.625 | 2.75 | 0.125 | D1363 | 92 | 11.5 | 3 | 4 | 4 | 70# estate wine, perm |
| CRW-0487 | A | CUR | Cuivre River Winery | CW2637-10 | Chardonel 750 mL | 2.625 | 2.75 | 0.125 | D1363 | 92 | 11.5 | 3 | 4 | 2 | 70# estate wine, perm |
| CRW-0490 | D | CUR | Cuivre River Winery | CW2660-12 | Harvest Red 750 mL | 3.125 | 3.375 | 0.125 | D1247 | 84 | 10.5 | 3 | 3 | 4 | 70# estate wine, perm |
| CRW-0491 | A | CUR | Cuivre River Winery | CW5438-A | Harvest White 750 mL | 3.125 | 3.375 | 0.125 | D1247 | 84 | 10.5 | 3 | 3 | 4 | 70# estate wine, perm |
| DSD-0424 | D | CUR | Daly Spice &amp; Dry Goods | DS5121-12 | Ground Cumin 2.2 oz | 1.875 | 1.5625 | 0.125 | D1111 | 112 | 14 | 6 | 8 | 1 | 60# semi-gloss, perm |
| DSD-0425 | A | SUP | Daly Spice &amp; Dry Goods | DS6879-01 | Smoked Paprika 2.4 oz | 1.875 | 1.5625 | 0.125 | D1111 | 112 | 14 | 6 | 8 | 4 | 60# semi-gloss, perm |
| DSD-0425 | B | CUR | Daly Spice &amp; Dry Goods | DS6879-01 | Smoked Paprika 2.4 oz | 1.875 | 1.5625 | 0.125 | D1111 | 112 | 14 | 6 | 8 | 4 | 60# semi-gloss, perm |
| DSD-0426 | A | CUR | Daly Spice &amp; Dry Goods | DS5000-02 | Garlic Powder 3 oz | 1.875 | 1.5625 | 0.125 | D1111 | 112 | 14 | 6 | 8 | 4 | 60# semi-gloss, perm |
| DSD-0427 | A | CUR | Daly Spice &amp; Dry Goods | DS8116-12 | Chili Powder 2.5 oz | 1.875 | 1.5625 | 0.125 | D1111 | 112 | 14 | 6 | 8 | 4 | 60# semi-gloss, perm |
| DSD-0428 | A | CUR | Daly Spice &amp; Dry Goods | DS6474-B | Cinnamon 2.4 oz | 1.875 | 1.5625 | 0.125 | D1111 | 112 | 14 | 6 | 8 | 4 | 60# semi-gloss, perm |
| DSD-0429 | A | SUP | Daly Spice &amp; Dry Goods | DS8829-02 | Oregano 0.8 oz | 1.875 | 1.5625 | 0.125 | D1111 | 112 | 14 | 6 | 8 | 4 | 60# semi-gloss, perm |
| DSD-0429 | B | CUR | Daly Spice &amp; Dry Goods | DS8829-02 | Oregano 0.8 oz | 1.875 | 1.5625 | 0.125 | D1111 | 112 | 14 | 6 | 8 | 4 | 60# semi-gloss, perm |
| DSD-0432 | A | CUR | Daly Spice &amp; Dry Goods | DS4495-01 | Black Pepper 2.6 oz | 1.875 | 1.5625 | 0.125 | D1111 | 112 | 14 | 6 | 8 | 4 | 60# semi-gloss, perm |
| DSD-0433 | D | CUR | Daly Spice &amp; Dry Goods | DS9582-12 | Rib Rub 12 oz | 3.5 | 3.3125 | 0.0625 | D1031 | 112 | 14 | 3 | 4 | 4 | 60# semi-gloss, perm |
| DSD-0435 | B | CUR | Daly Spice &amp; Dry Goods | DS7628-10 | Steak Seasoning 12 oz | 3.5 | 3.3125 | 0.0625 | D1031 | 112 | 14 | 3 | 4 | 3 | 60# semi-gloss, perm |
| EWC-0121 | B | SUP | Eads Water Co. | EW7758-10 | Spring Water 16.9 oz | 3.25 | 3.875 | 0.25 | D1155 | 96 | 12 | 3 | 3 | 2 | 2.0 mil clear BOPP, perm |
| EWC-0121 | C | CUR | Eads Water Co. | EW7758-10 | Spring Water 16.9 oz | 3.25 | 3.875 | 0.25 | D1155 | 96 | 12 | 3 | 3 | 2 | 2.0 mil clear BOPP, perm |
| EWC-0123 | D | CUR | Eads Water Co. | EW6088-10 | Spring Water 1 L | 3.25 | 3.875 | 0.25 | D1155 | 96 | 12 | 3 | 3 | 2 | 2.0 mil clear BOPP, perm |
| EWC-0125 | E | CUR | Eads Water Co. | EW3760-02 | Sparkling Lime 16.9 oz | 3.25 | 3.875 | 0.25 | D1155 | 96 | 12 | 3 | 3 | 2 | 2.0 mil clear BOPP, perm |
| EWC-0126 | E | CUR | Eads Water Co. | EW3875-01 | Sparkling Berry 16.9 oz | 3.25 | 3.875 | 0.25 | D1155 | 96 | 12 | 3 | 3 | 2 | 2.0 mil clear BOPP, perm |
| FBC-0807 | A | CUR | Fort Bellefontaine Coffee | FB9920-02 | House Blend 12 oz | 3 | 3.5625 | 0.125 | D1294 | 88 | 11 | 3 | 3 | 1 | 60# semi-gloss, perm |
| FBC-0810 | A | CUR | Fort Bellefontaine Coffee | FB3719-01 | French Roast 12 oz | 3 | 3.5625 | 0.125 | D1294 | 88 | 11 | 3 | 3 | 4 | 60# semi-gloss, perm |
| FBC-0811 | A | CUR | Fort Bellefontaine Coffee | FB4020-A | Decaf 12 oz | 3 | 3.5625 | 0.125 | D1294 | 88 | 11 | 3 | 3 | 4 | 60# semi-gloss, perm |
| FBC-0812 | B | CUR | Fort Bellefontaine Coffee | FB8941-A | Ethiopia 12 oz | 3 | 3.5625 | 0.125 | D1294 | 88 | 11 | 3 | 3 | 3 | 60# semi-gloss, perm |
| FBC-0813 | A | CUR | Fort Bellefontaine Coffee | FB4098-01 | Breakfast Blend 12 oz | 3 | 3.5625 | 0.125 | D1294 | 88 | 11 | 3 | 3 | 3 | 60# semi-gloss, perm |
| FBC-0814 | B | CUR | Fort Bellefontaine Coffee | FB5984-A | Grind Sticker Whole Bean | 1.5 | 1.5 | 0.125 | D1237 | 80 | 10 | 5 | 6 | 4 | 60# semi-gloss, perm |
| FBC-0815 | C | CUR | Fort Bellefontaine Coffee | FB4705-10 | Grind Sticker Drip | 1.5 | 1.5 | 0.125 | D1237 | 80 | 10 | 5 | 6 | 4 | 60# semi-gloss, perm |
| FBC-0816 | B | CUR | Fort Bellefontaine Coffee | FB2205-A | Roast Date Sticker | 1.5 | 1.5 | 0.125 | D1237 | 80 | 10 | 5 | 6 | 3 | 60# semi-gloss, perm |
| GFD-0250 | C | CUR | Gasconade Freight &amp; Distribution | 404932 | Bin Tag | 3.375 | 4.5 | 0.125 | D1160 | 112 | 14 | 2 | 3 | 4 | 10 pt C1S tag |
| GFD-0251 | B | CUR | Gasconade Freight &amp; Distribution | 497765 | Hold Tag Yellow | 3.375 | 4.5 | 0.125 | D1160 | 112 | 14 | 2 | 3 | 4 | 10 pt C1S tag |
| GFD-0253 | A | CUR | Gasconade Freight &amp; Distribution | 434531 | Return Tag | 3.375 | 4.5 | 0.125 | D1160 | 112 | 14 | 2 | 3 | 4 | 10 pt C1S tag |
| GFD-0255 | C | CUR | Gasconade Freight &amp; Distribution | 423027 | Fragile Label | 4.25 | 7.3125 | 0.125 | D1217 | 120 | 15 | 2 | 2 | 4 | 60# semi-gloss, perm |
| GFD-0256 | A | CUR | Gasconade Freight &amp; Distribution | 469706 | This Side Up Label | 4.25 | 7.3125 | 0.125 | D1217 | 120 | 15 | 2 | 2 | 3 | 60# semi-gloss, perm |
| GFD-0257 | A | CUR | Gasconade Freight &amp; Distribution | 499023 | Heavy Lift Label | 4.25 | 7.3125 | 0.125 | D1217 | 120 | 15 | 2 | 2 | 1 | 60# semi-gloss, perm |
| HCS-0525 | A | CUR | Hollins Chemical Supply | HC8944-02 | Degreaser 5 gal | 4.75 | 6.125 | 0.125 | D1022 | 100 | 12.5 | 2 | 2 | 4 | 3.4 mil white vinyl, perm |
| HCS-0528 | A | CUR | Hollins Chemical Supply | HC2626-B | Caustic Cleaner 5 gal | 4.75 | 6.125 | 0.125 | D1022 | 100 | 12.5 | 2 | 2 | 4 | 3.4 mil white vinyl, perm |
| HCS-0530 | B | CUR | Hollins Chemical Supply | HC5990-12 | Descaler 5 gal | 4.75 | 6.125 | 0.125 | D1022 | 100 | 12.5 | 2 | 2 | 4 | 3.4 mil white vinyl, perm |
| HCS-0533 | A | CUR | Hollins Chemical Supply | HC7073-01 | Drum GHS Panel 55 gal | 4.75 | 6.125 | 0.125 | D1022 | 100 | 12.5 | 2 | 2 | 4 | 3.4 mil white vinyl, perm |
| HCS-0534 | A | CUR | Hollins Chemical Supply | HC9611-02 | Degreaser 1 qt | 3 | 3.0625 | 0.125 | D1320 | 104 | 13 | 3 | 4 | 3 | 3.4 mil white vinyl, perm |

… (71 more rows and more columns in the original file)

**Sheet: Plates**

| Flexo Plate &amp; Art Library: Plates |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Active through jobs closed 02/06/26   \|   Procedure PP-07 |   |   |   |   |   |   |   |   |   |   |   |   |
| Plate ID | Item | Rev | Stn | Ink | Anilox lpi/bcm | Screen lpi | Plate thk | Bin | Made | Impr. to date | Status | Remarks |
| P40329 | AUD-0596 | A | 1 | Yellow | 1000/1.8 | 150 | 0.067 | A-13 | 2025-06-19 | 220400 | A |   |
| P40331 | AUD-0596 | A | 2 | Magenta | 1000/1.8 | 150 | 0.067 | A-13 | 2025-06-19 | 220400 | A |   |
| P40332 | AUD-0596 | A | 3 | Cyan | 1000/1.8 | 150 | 0.067 | A-13 | 2025-06-19 | 220400 | A |   |
| P40337 | AUD-0596 | A | 4 | Black | 1000/1.8 | 150 | 0.067 | A-13 | 2025-06-19 | 220400 | A |   |
| P39886 | AUD-0599 | D | 1 | Yellow | 1000/1.8 | 150 | 0.067 | A-06 | 2025-01-21 | 90900 | A |   |
| P39876 | AUD-0599 | D | 2 | Magenta | 1000/1.8 | 150 | 0.067 | A-06 | 2025-01-20 | 90900 | A |   |
| P39885 | AUD-0599 | D | 3 | Cyan | 1000/1.8 | 150 | 0.067 | A-06 | 2025-01-20 | 90900 | A |   |
| P39895 | AUD-0599 | D | 4 | Black | 1000/1.8 | 150 | 0.067 | A-06 | 2025-01-21 | 90900 | A |   |
| P40918 | AUD-0600 | A | 1 | Yellow | 1000/1.8 | 150 | 0.067 | A-02 | 2025-10-24 | 21500 | A |   |
| P40929 | AUD-0600 | A | 2 | Magenta | 1000/1.8 | 150 | 0.067 | A-02 | 2025-10-27 | 21500 | A |   |
| P40934 | AUD-0600 | A | 3 | Cyan | 1000/1.8 | 150 | 0.067 | A-02 | 2025-10-27 | 21500 | A |   |
| P40919 | AUD-0600 | A | 4 | Black | 1000/1.8 | 150 | 0.067 |   | 2025-10-24 | 21500 | SCR | Edge lift, torn, J71328 |
| P41208 | AUD-0600 | A | 4 | Black | 1000/1.8 | 150 | 0.067 | A-02 | 2026-01-29 | 27000 | A |   |
| P40104 | AUD-0601 | B | 1 | Yellow | 1000/1.8 | 150 | 0.067 | A-18 | 2025-03-17 | 126000 | A |   |
| P40133 | AUD-0601 | B | 2 | Magenta | 1000/1.8 | 150 | 0.067 | A-18 | 2025-03-19 | 126000 | A |   |
| P40110 | AUD-0601 | B | 3 | Cyan | 1000/1.8 | 150 | 0.067 | A-18 | 2025-03-18 | 126000 | A |   |
| P40138 | AUD-0601 | B | 4 | Black | 1000/1.8 | 150 | 0.067 | A-18 | 2025-03-19 | 126000 | A |   |
| P40208 | AUD-0602 | D | 1 | Yellow | 1000/1.8 | 150 | 0.067 | C-10 | 2025-04-14 | 145200 | A |   |
| P40198 | AUD-0602 | D | 2 | Magenta | 1000/1.8 | 150 | 0.067 | C-10 | 2025-04-11 | 145200 | A |   |
| P40222 | AUD-0602 | D | 3 | Cyan | 1000/1.8 | 150 | 0.067 | C-10 | 2025-04-14 | 145200 | A |   |
| P40207 | AUD-0602 | D | 4 | Black | 1000/1.8 | 150 | 0.067 | C-10 | 2025-04-11 | 145200 | A |   |
| P40081 | AUD-0603 | B | 1 | Yellow | 1000/1.8 | 150 | 0.067 | C-24 | 2025-03-13 | 118100 | A |   |
| P40083 | AUD-0603 | B | 2 | Magenta | 1000/1.8 | 150 | 0.067 | C-24 | 2025-03-14 | 118100 | A |   |
| P40084 | AUD-0603 | B | 3 | Cyan | 1000/1.8 | 150 | 0.067 | C-24 | 2025-03-14 | 118100 | A |   |
| P40098 | AUD-0603 | B | 4 | Black | 1000/1.8 | 150 | 0.067 | C-24 | 2025-03-14 | 118100 | A |   |
| P39116 | BBM-0523 | D | 1 | Black | 800/2.2 | LINE | 0.067 | B-32 | 2023-08-08 | 212100 | A |   |
| P39117 | BBM-0523 | D | 2 | PMS 185 | 500/3.0 | LINE | 0.067 | B-32 | 2023-08-09 | 212100 | A |   |
| P39122 | BBM-0523 | D | 3 | PMS 355 | 500/3.0 | LINE | 0.067 | B-32 | 2023-08-10 | 212100 | A |   |
| P40068 | BBM-0524 | B | 1 | Black | 800/2.2 | LINE | 0.067 | B-22 | 2025-03-03 | 54000 | A |   |
| P40078 | BBM-0524 | B | 2 | PMS 7406 | 500/3.0 | LINE | 0.067 | B-22 | 2025-03-06 | 54000 | A |   |
| P40069 | BBM-0524 | B | 3 | PMS 7421 | 500/3.0 | LINE | 0.067 | B-22 | 2025-03-03 | 54000 | A |   |
| P40799 | BBM-0525 | A | 1 | Black | 800/2.2 | LINE | 0.067 | B-21 | 2025-09-19 | 106500 | A |   |
| P40800 | BBM-0525 | A | 2 | PMS 3435 | 500/3.0 | LINE | 0.067 | B-21 | 2025-09-19 | 106500 | A |   |
| P40814 | BBM-0525 | A | 3 | PMS 185 | 500/3.0 | LINE | 0.067 | B-21 | 2025-09-19 | 106500 | A |   |
| P39382 | BBM-0528 | C | 1 | Black | 800/2.2 | LINE | 0.067 | B-39 | 2024-01-12 | 173600 | A |   |
| P39383 | BBM-0528 | C | 2 | PMS 7406 | 500/3.0 | LINE | 0.067 | B-39 | 2024-01-12 | 173600 | A |   |
| P39384 | BBM-0528 | B | 3 | PMS 300 | 500/3.0 | LINE | 0.067 |   | 2024-01-12 | 173600 | OBS | Repl by rev C, J71332 |
| P41207 | BBM-0528 | C | 3 | PMS 300 | 500/3.0 | LINE | 0.067 | B-39 | 2026-01-27 | 18500 | A |   |
| P40179 | BBM-0530 | C | 1 | Yellow | 1000/1.8 | 150 | 0.067 | D-30 | 2025-04-01 | 46400 | A |   |
| P40173 | BBM-0530 | C | 2 | Magenta | 1000/1.8 | 150 | 0.067 | D-30 | 2025-03-28 | 46400 | A |   |
| P40176 | BBM-0530 | C | 3 | Cyan | 1000/1.8 | 150 | 0.067 | D-30 | 2025-03-28 | 46400 | A |   |
| P40184 | BBM-0530 | C | 4 | Black | 1000/1.8 | 150 | 0.067 | D-30 | 2025-04-01 | 46400 | A |   |
| P39874 | BBM-0531 | B | 1 | Yellow | 1000/1.8 | 150 | 0.067 | D-23 | 2024-12-30 | 94300 | A |   |
| P39863 | BBM-0531 | B | 2 | Magenta | 1000/1.8 | 150 | 0.067 | D-23 | 2024-12-27 | 94300 | A |   |
| P39864 | BBM-0531 | B | 3 | Cyan | 1000/1.8 | 150 | 0.067 | D-23 | 2024-12-27 | 94300 | A |   |
| P39875 | BBM-0531 | B | 4 | Black | 1000/1.8 | 150 | 0.067 | D-23 | 2024-12-30 | 94300 | A |   |
| P40405 | BBM-0532 | C | 1 | Yellow | 1000/1.8 | 150 | 0.067 | A-20 | 2025-07-25 | 188900 | A |   |
| P40408 | BBM-0532 | C | 2 | Magenta | 1000/1.8 | 150 | 0.067 | A-20 | 2025-07-25 | 188900 | A |   |
| P40422 | BBM-0532 | C | 3 | Cyan | 1000/1.8 | 150 | 0.067 | A-20 | 2025-07-25 | 188900 | A |   |
| P40920 | BBM-0532 | C | 4 | Black | 1000/1.8 | 150 | 0.067 | A-20 | 2025-10-24 | 61300 | A |   |
| P39654 | CRW-0484 | D | 1 | Black | 800/2.2 | LINE | 0.067 | B-15 | 2024-06-21 | 219200 | A |   |
| P39657 | CRW-0484 | D | 2 | PMS 1795 | 500/3.0 | LINE | 0.067 | B-15 | 2024-06-21 | 219200 | A |   |
| P39659 | CRW-0484 | D | 3 | PMS 123 | 500/3.0 | LINE | 0.067 | B-15 | 2024-06-21 | 219200 | A |   |
| P40375 | CRW-0485 | B | 1 | Black | 800/2.2 | LINE | 0.067 | B-20 | 2025-07-14 | 205100 | A |   |
| P40376 | CRW-0485 | B | 2 | PMS 425 | 500/3.0 | LINE | 0.067 | B-20 | 2025-07-14 | 205100 | A |   |
| P40703 | CRW-0485 | B | 3 | PMS 123 | 500/3.0 | LINE | 0.067 | B-20 | 2025-09-12 | 118700 | A |   |
| P40483 | CRW-0486 | C | 1 | Black | 800/2.2 | LINE | 0.067 | B-18 | 2025-08-04 | 181300 | A |   |

… (402 more rows in the original file)

**Sheet: Bins**

| Flexo Plate &amp; Art Library: Bins |   |   |
|---|---|---|
| Row A 64-79T   Row B 80-95T   Row C 96-111T   Row D 112-128T |   |   |
| Bin | Item | Remarks |
| A-01 | NVS-0782 |   |
| A-02 | AUD-0600 |   |
| A-03 |   |   |
| A-04 | MVH-0216 |   |
| A-05 | MVH-0219 |   |
| A-06 | AUD-0599 |   |
| A-07 |   |   |
| A-08 | NVS-0780 |   |
| A-09 | OGP-0436 |   |
| A-10 |   |   |
| A-11 | NVS-0786 |   |
| A-12 | NVS-0779 |   |
| A-13 | AUD-0596 |   |
| A-14 | RKB-0126 |   |
| A-15 |   |   |
| A-16 | RKB-0129 |   |
| A-17 |   |   |
| A-18 | AUD-0601 |   |
| A-19 |   |   |
| A-20 | BBM-0532 |   |
| A-21 |   |   |
| A-22 |   |   |
| A-23 | NVS-0784 |   |
| A-24 | MVH-0220 |   |
| A-25 |   |   |
| A-26 | NVS-0778 |   |
| A-27 | OGP-0437 |   |
| A-28 |   |   |
| A-29 |   |   |
| A-30 |   |   |
| A-31 |   |   |
| A-32 |   |   |
| A-33 |   |   |
| A-34 |   |   |
| A-35 |   |   |
| A-36 |   |   |
| A-37 |   |   |
| A-38 |   |   |
| A-39 |   |   |
| A-40 |   |   |
| A-41 |   |   |
| A-42 |   |   |
| A-43 |   |   |
| A-44 |   |   |
| B-01 | OGP-0429 |   |
| B-02 | WLD-0378 |   |
| B-03 | FBC-0807 |   |
| B-04 | KRL-0609 |   |
| B-05 | FBC-0816 |   |
| B-06 | FBC-0815 |   |
| B-07 | OGP-0431 |   |
| B-08 | FBC-0814 |   |
| B-09 | CRW-0487 |   |
| B-10 | FBC-0813 |   |
| B-11 | KRL-0604 |   |
| B-12 |   |   |
| B-13 | SGB-0198 |   |

… (119 more rows in the original file)

**Sheet: Dies**

| Die List (tooling keeps this sheet) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| 1/8 CP gears |   |   |   |   |   |   |   |   |   |
| Die | Across in. | Around in. | Corner rad. | Gear teeth | Repeat in. | No. across | No. around | Web in. | Status |
| D1019 | 3.875 | 4.0625 | 0.25 | 68 | 8.5 | 2 | 2 | 8.625 | OK |
| D1021 | 4.75 | 6.125 | 0.125 | 100 | 12.5 | 1 | 2 | 5.5 | OK |
| D1022 | 4.75 | 6.125 | 0.125 | 100 | 12.5 | 2 | 2 | 10.375 | OK |
| D1029 | 2.875 | 2.8125 | 0.125 | 120 | 15 | 3 | 5 | 9.625 | OK |
| D1030 | 2.75 | 3.0625 | 0.25 | 76 | 9.5 | 3 | 3 | 9.25 | OK |
| D1031 | 3.5 | 3.3125 | 0.0625 | 112 | 14 | 3 | 4 | 11.5 | OK |
| D1032 | 2.875 | 2.5625 | 0.125 | 88 | 11 | 3 | 4 | 9.625 | OK |
| D1037 | 3.875 | 3.8125 | 0.25 | 64 | 8 | 2 | 2 | 8.625 | OK |
| D1039 | 3.875 | 3.8125 | 0.125 | 64 | 8 | 3 | 2 | 12.625 | OK |
| D1041 | 1.75 | 1.6875 | 0.125 | 72 | 9 | 6 | 5 | 11.875 | OK |
| D1050 | 2.25 | 1.875 | 0.25 | 96 | 12 | 3 | 6 | 7.75 | OK |
| D1055 | 2.75 | 2.3125 | 0.25 | 120 | 15 | 4 | 6 | 12.125 | OK |
| D1062 | 3 | 1.9375 | 0.125 | 100 | 12.5 | 3 | 6 | 10 | OK |
| D1066 | 3.75 | 4.375 | 0.125 | 72 | 9 | 2 | 2 | 8.375 | OK |
| D1067 | 3 | 1.9375 | 0.125 | 100 | 12.5 | 3 | 6 | 10 | OK |
| D1068 | 1.75 | 1.75 | 0.125 | 108 | 13.5 | 6 | 7 | 11.875 | OK |
| D1073 | 2.5 | 3.25 | 0.125 | 108 | 13.5 | 4 | 4 | 11.125 | OK |
| D1080 | 3.75 | 5.125 | 0.125 | 84 | 10.5 | 2 | 2 | 8.375 | OK |
| D1081 | 3.125 | 3.3125 | 0.25 | 84 | 10.5 | 3 | 3 | 10.375 | OK |
| D1084 | 3.5 | 2.8125 | 0.25 | 96 | 12 | 2 | 4 | 7.875 | OK |
| D1085 | 2.5 | 2.5 | 0.0625 | 64 | 8 | 3 | 3 | 8.5 | OK |
| D1088 | 3.5 | 4.0625 | 0.125 | 100 | 12.5 | 3 | 3 | 11.5 | OK |
| D1095 | 2.25 | 2.4375 | 0.0625 | 84 | 10.5 | 3 | 4 | 7.75 | OK |
| D1097 | 4.5 | 6.375 | 0.125 | 104 | 13 | 2 | 2 | 9.875 | OK |
| D1100 | 4.5 | 6.375 | 0.25 | 104 | 13 | 2 | 2 | 9.875 | OK |
| D1107 | 2.75 | 3.0625 | 0.125 | 128 | 16 | 3 | 5 | 9.25 | OK |
| D1108 | 5.25 | 4.875 | 0.125 | 80 | 10 | 1 | 2 | 6 | OK |
| D1111 | 1.875 | 1.5625 | 0.125 | 112 | 14 | 6 | 8 | 12.625 | OK |
| D1118 | 3.625 | 4.625 | 0.0625 | 76 | 9.5 | 3 | 2 | 11.875 | OK |
| D1123 | 3 | 1.8125 | 0.25 | 108 | 13.5 | 3 | 7 | 10 | OK |
| D1128 | 3.125 | 3.125 | 0.125 | 104 | 13 | 2 | 4 | 7.125 | OK |
| D1130 | 3.125 | 3.125 | 0.0625 | 104 | 13 | 3 | 4 | 10.375 | OK |
| D1137 | 2.875 | 3 | 0.25 | 76 | 9.5 | 3 | 3 | 9.625 | OK |
| D1140 | 2.625 | 1.625 | 0.125 | 72 | 9 | 4 | 5 | 11.625 | OK |
| D1143 | 4.625 | 5.5625 | 0.125 | 92 | 11.5 | 1 | 2 | 5.375 | OK |
| D1144 | 2.5 | 1.6875 | 0.125 | 104 | 13 | 4 | 7 | 11.125 | OK |
| D1149 | 6 | 7.8125 | 0.125 | 64 | 8 | 1 | 1 | 6.75 | OK |
| D1150 | 3.25 | 3.875 | 0.25 | 96 | 12 | 2 | 3 | 7.375 | OK |
| D1155 | 3.25 | 3.875 | 0.25 | 96 | 12 | 3 | 3 | 10.75 | OK |
| D1160 | 3.375 | 4.5 | 0.125 | 112 | 14 | 2 | 3 | 7.625 | OK |
| D1161 | 3.375 | 4.5 | 0.125 | 112 | 14 | 3 | 3 | 11.125 | OK |
| D1168 | 2.5 | 2.9375 | 0.0625 | 100 | 12.5 | 4 | 4 | 11.125 | OK |
| D1171 | 3 | 1.9375 | 0.25 | 68 | 8.5 | 3 | 4 | 10 | OK |
| D1173 | 2.25 | 2.375 | 0.125 | 80 | 10 | 3 | 4 | 7.75 | OK |
| D1178 | 2.25 | 2.375 | 0.0625 | 80 | 10 | 5 | 4 | 12.5 | OK |
| D1183 | 2.5 | 2.375 | 0.125 | 120 | 15 | 3 | 6 | 8.5 | OK |
| D1190 | 2.5 | 2.375 | 0.125 | 120 | 15 | 4 | 6 | 11.125 | OK |
| D1197 | 3.875 | 3.5625 | 0.0625 | 120 | 15 | 3 | 4 | 12.625 | OK |
| D1199 | 2.125 | 2.6875 | 0.125 | 68 | 8.5 | 5 | 3 | 11.875 | OK |
| D1202 | 2.25 | 1.5 | 0.125 | 92 | 11.5 | 3 | 7 | 7.75 | OK |
| D1205 | 2.25 | 1.5 | 0.125 | 92 | 11.5 | 5 | 7 | 12.5 | OK |
| D1208 | 2.875 | 2.6875 | 0.125 | 92 | 11.5 | 3 | 4 | 9.625 | OK |
| D1215 | 2.875 | 2.6875 | 0.125 | 92 | 11.5 | 4 | 4 | 12.625 | OK |
| D1217 | 4.25 | 7.3125 | 0.125 | 120 | 15 | 2 | 2 | 9.375 | OK |
| D1224 | 4.25 | 7.3125 | 0.125 | 120 | 15 | 2 | 2 | 9.375 | OK |
| D1229 | 2.625 | 4.125 | 0.125 | 68 | 8.5 | 3 | 2 | 8.875 | OK |
| D1236 | 2.625 | 4.125 | 0.125 | 68 | 8.5 | 4 | 2 | 11.625 | OK |

… (35 more rows in the original file)

## press\_schedule\_wk08.xlsx

[Open the file](inputs/press_schedule_wk08.xlsx) · Excel workbook, 8 KB

**Sheet: Wk 08**

| Flexo Press Schedule: Week 08, Feb 16-20, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Issued 02/13/26 11:20 AM   H. Patterson, Scheduling |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run date | Press | Seq | Job | Item | Cust part no. | Customer | Description | Rev | Art | Cust PO | Order qty | Planned gross ft | Ship | CSR | Notes |
| 2026-02-16 | P2 | 1 | 71434 | GFD-0255 | 423027 | Gasconade Freight &amp; Distribution | Fragile Label | C | REPEAT | 67193 | 24000 | 8700 | 2026-02-17 | K. Cunningham |   |
| 2026-02-16 | P2 | 2 | 71424 | FBC-0815 | FB4705-10 | Fort Bellefontaine Coffee | Grind Sticker Drip | C | REPEAT | PO-86223 | 150000 | 5100 | 2026-02-17 | E. Ferguson |   |
| 2026-02-16 | P4 | 1 | 71454 | FBC-0807 | FB9920-02 | Fort Bellefontaine Coffee | House Blend 12 oz | B | REPEAT | 11550 | 160000 | 18100 | 2026-02-18 | E. Ferguson |   |
| 2026-02-16 | P4 | 2 | 71453 | OGP-0431 | OGP6252-10 | Old Gravois Provisions | BBQ Sauce Smoky 18 oz | B | REPEAT | PO 25305 | 240000 | 25600 | 2026-02-17 | K. Cunningham |   |
| 2026-02-16 | P5 | 1 | 71460 | SGB-0193 | SG8422-B | Shaw Garden Botanicals | Rosemary Mint Lotion 8 oz | D | REPEAT | PO-39386 | 230000 | 16700 | 2026-02-17 | K. Cunningham |   |
| 2026-02-17 | P2 | 1 | 71431 | CRW-0486 | CW3353-12 | Cuivre River Winery | Chambourcin 750 mL | C | REPEAT | 53812 | 110000 | 10000 | 2026-02-18 | K. Cunningham |   |
| 2026-02-17 | P4 | 1 | 71429 | AUD-0596 | AD5438-10 | Auburn Dairy | Whole Milk 1/2 gal | A | REPEAT | PO-83370 | 270000 | 32800 | 2026-02-18 | K. Cunningham | Dock by 2 pm Wed |
| 2026-02-17 | P5 | 1 | 71425 | NVS-0779 | NV3195-B | Northside Vitamin &amp; Supplement | Magnesium 90 ct | B | REPEAT | PO 20800 | 240000 | 22000 | 2026-02-18 | E. Ferguson |   |
| 2026-02-17 | P5 | 2 | 71457 | SGB-0190 | SG1065-B | Shaw Garden Botanicals | Lavender Lotion 8 oz | B | REPEAT | 56829 | 190000 | 13900 | 2026-02-18 | K. Cunningham |   |
| 2026-02-18 | P2 | 1 | 71449 |   | 451808 | Kessler Research Labs | Buffer B 500 mL | D | REPEAT | 70611 | 140000 | 12100 | 2026-02-19 | K. Cunningham | Came in on cust no. |
| 2026-02-18 | P4 | 1 | 71456 | DSD-0435 | DS7628-10 | Daly Spice &amp; Dry Goods | Steak Seasoning 12 oz | B | REPEAT | PO-40355 | 230000 | 24600 | 2026-02-20 | E. Ferguson |   |
| 2026-02-18 | P4 | 2 | 71437 | BBM-0532 | BB1659-A | Big Bend Meats | Toasted Ravioli 24 ct | C | REPEAT | PO-44713 | 130000 | 18000 | 2026-02-19 | E. Ferguson | New layout, 3 wide |
| 2026-02-18 | P5 | 1 | 71447 | RKB-0120 | RRB1265-B | Rock Road Brewing | Hazy IPA 16 oz Can | A | REPEAT | 30608 | 290000 | 22500 | 2026-02-20 | E. Ferguson |   |
| 2026-02-18 | P5 | 2 | 71442 | WLD-0377 | WL7526-02 | Weldon Lubricants | 5W-20 1 qt | B | REVISED | 49616 | 140000 | 14500 | 2026-02-19 | K. Cunningham | Art at cust for approval |
| 2026-02-19 | P2 | 1 | 71433 | BBM-0525 | BB8970-01 | Big Bend Meats | Bratwurst 5 ct | A | REPEAT | PO 31520 | 60000 | 10500 | 2026-02-20 | E. Ferguson |   |
| 2026-02-19 | P4 | 1 | 71440 | HCS-0530 | HC5990-12 | Hollins Chemical Supply | Descaler 5 gal | B | REPEAT | PO-62782 | 100000 | 28500 | 2026-02-20 | E. Ferguson |   |
| 2026-02-19 | P4 | 2 | 71432 | SGO-0203 | SGO1102-01 | Ste. Genevieve Orchards | Pumpkin Butter 18 oz | A | NEW | PO 58077 | 80000 | 9600 | 2026-02-20 | K. Cunningham | Proof out 2/12 |
| 2026-02-19 | P4 | 3 | 71436 | OGP-0431 | OGP6252-10 | Old Gravois Provisions | BBQ Sauce Smoky 18 oz | B | REPEAT | PO 94239 | 280000 | 29800 | 2026-02-20 | K. Cunningham | Add-on, promo |
| 2026-02-19 | P5 | 1 | 71452 |   | EW6088-10 | Eads Water Co. | Spring Water 1 L | D | REPEAT | 16775 | 200000 | 24400 | 2026-02-20 | K. Cunningham | Came in on cust no. |
| 2026-02-20 | P2 | 1 | 71427 | RKB-0129 | RRB3201-01 | Rock Road Brewing | Saison 22 oz | D | REPEAT | PO-25816 | 70000 | 9000 | 2026-02-23 | E. Ferguson |   |
| 2026-02-20 | P4 | 1 | 71439 | DSD-0432 | DS4495-01 | Daly Spice &amp; Dry Goods | Black Pepper 2.6 oz | A | REPEAT | PO 36149 | 560000 | 15200 | 2026-02-23 | E. Ferguson |   |
| 2026-02-20 | P4 | 2 | 71459 | PFP-0484 | PF6154-01 | Prairie Fork Pet Foods | Puppy Formula 15 lb | C | REVISED | PO 14400 | 90000 | 22000 | 2026-02-23 | E. Ferguson | New feeding chart |
| 2026-02-20 | P4 | 3 | 71458 | MVH-0221 | MVH1692-02 | Meramec Valley Honey Co. | Clover Honey 32 oz | B | REPEAT | PO-28553 | 100000 | 13000 | 2026-02-23 | K. Cunningham |   |
| 2026-02-20 | P5 | 1 | 71445 | PFP-0486 | PF9731-02 | Prairie Fork Pet Foods | Salmon Treats 6 oz | A | REPEAT | 55864 | 140000 | 17300 | 2026-02-23 | E. Ferguson |   |

## pull\_sheet\_blank.xlsx

[Open the file](inputs/pull_sheet_blank.xlsx) · Excel workbook, 9 KB

**Sheet: Pull**

| Weekly Pull Sheet |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Code: P = pull, plates ready   R = pull, remake listed plates   N = new art, nothing to pull |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Week: |   |   | Pulled by: |   |   | Date: |   |   |   |   |   |   |   |   |   |
| Run date | Press | Seq | Job | Item | Rev | Customer | Description | Die | Gear teeth | No. across | No. around | Unwind | Stock | Archive package | Archive vol. |

… (more columns in the original file)

**Sheet: Remake**

| Plates to Remake |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Reason: L = life   S = scrapped |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Week: |   |   | Pulled by: |   |   | Date: |   |   |   |   |   |   |   |   |   |
| For job | Run date | Press | Item | Rev | Stn | Ink | Screen lpi | Old plate ID | Impr. to date | Impr. after week | Reason | Plate thk | Distortion % | Archive package | Archive vol. |
