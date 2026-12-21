# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Print\_standards\_race\_orders.docx

[Open the file](inputs/Print_standards_race_orders.docx) · Word document, 38 KB

Uncanoonuc Event Photography, Manchester, NH. Revised November 2025.

#### Items

| Item  | What is printed                                                                               | Roll                            | Resolution floor |
|-------|-----------------------------------------------------------------------------------------------|---------------------------------|------------------|
| P57   | 5x7                                                                                           | 5-inch, luster (L) or gloss (G) | 200 ppi          |
| P810  | 8x10                                                                                          | 8-inch, L or G                  | 200 ppi          |
| P812  | 8x12                                                                                          | 8-inch, L or G                  | 200 ppi          |
| W8    | One 8x10 sheet of eight 2.5x3.5 wallets                                                       | 8-inch, L or G                  | None             |
| P1114 | 11x14                                                                                         | 24-inch luster                  | 150 ppi          |
| P1620 | 16x20                                                                                         | 24-inch luster                  | 150 ppi          |
| P2030 | 20x30                                                                                         | 24-inch luster                  | 150 ppi          |
| PKA   | Racer Pack, one frame: one 8x10, two 5x7, one W8 sheet                                        | As above                        | As above         |
| PKB   | Two-Run Pack, two frames: two 5x7 of the run 1 frame; one 8x10 and two 5x7 of the run 2 frame | As above                        | As above         |
| PKC   | Grandparent Pack, one frame: four 5x7, two W8 sheets                                          | As above                        | As above         |
| DL    | Digital download, sent by the web shop                                                        | No print                        |                  |

Only lines with status Paid go to print.

#### Choosing the frame

If the customer gave a frame number, print that frame. Frame KB-1234 in the web gallery is file RS4_KB_1234.jpg.

If the customer left it to us, stay within the run or position asked for and take the frame with the most stars that clears the resolution floor at the largest size it is needed for. On a tie, take one not tagged TIGHT; if still tied, the one with more pixels. Frames labeled Red are rejects and are never printed.

Resolution is measured on the catalog width and height, which are after the photographer’s crop, as the frame fills the print.

If a frame the customer chose is under the floor at the size ordered, do not print that line and do not swap the frame. Put it on the hold list with the largest single print we sell that the frame will make. The other lines on the order go ahead.

#### Fill or fit

FILL is normal: the frame covers the paper and the overhang is cropped. Frames tagged TIGHT have skis, poles or people at the ends and cannot lose any length, so they go FIT, with a white border, on every size except 8x12 and 20x30, which are the frame’s own shape.

#### Queue files

One CSV for each roll code, named race_rollcode.csv, for example RS3_8G.csv. The printer software reads the columns in this order.

| Column    | Entry                                                             |
|-----------|-------------------------------------------------------------------|
| Seq       | 1, 2, 3 down the file                                             |
| Roll      | Roll number from the stock sheet                                  |
| Order     | Order number                                                      |
| Bib       | Bib; blank for team and podium frames                             |
| File      | Full file name                                                    |
| Size      | Paper size as 5x7, 8x10, 8x12, 11x14, 16x20, 20x30                |
| Layout    | SGL for single prints, W8 for a wallet sheet                      |
| Fit       | FILL or FIT                                                       |
| Qty       | Prints, or sheets for W8                                          |
| Profile   | From the stock sheet                                              |
| Backprint | Race, order, bib: RS3 4012 B19. Team and podium frames: RS3 C-029 |

One row for each frame, size and layout within an order. Add quantities together when an order has the same thing twice. Never combine two orders.

Minilab files run in order number so prints come off ready to bag: web and hill orders first, then club orders. Within an order, largest print first and wallets last. The 24-inch file follows the nest from the leading end of the roll.

#### Paper

A job is not split over two rolls. Use the shortest roll that will finish it. Allow a 12-inch leader for each roll loaded.

Minilab: each print uses its long side plus 1/4 inch of roll.

24-inch roll: 1/4 inch between prints, at both edges of the roll and at each end of the nest, for hand trimming. Turn prints whichever way uses least paper.

#### Run sheet

One PDF goes with the queue files. For each roll, in loading order: roll number, queue file, rows, prints, feet needed and feet left afterwards. Then a drawing of the 24-inch nest with each print marked by order, and the hold list.

## RS3\_8G.csv

[Open the file](inputs/RS3_8G.csv) · CSV table, 1 KB

| Seq | Roll | Order | Bib | File | Size | Layout | Fit | Qty | Profile | Backprint |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | R-113 | 4012 | 19 | RS3\_KB\_0711.jpg | 8x10 | SGL | FILL | 1 | UEP\_Minilab\_Gloss | RS3 4012 B19 |
| 2 | R-113 | 4012 | 19 | RS3\_KB\_0711.jpg | 8x10 | W8 | FILL | 2 | UEP\_Minilab\_Gloss | RS3 4012 B19 |
| 3 | R-113 | 4016 | 44 | RS3\_SE\_4420.jpg | 8x12 | SGL | FILL | 1 | UEP\_Minilab\_Gloss | RS3 4016 B44 |
| 4 | R-113 | 4021 | 8 | RS3\_SE\_4388.jpg | 8x10 | SGL | FIT | 2 | UEP\_Minilab\_Gloss | RS3 4021 B8 |
| 5 | R-113 | 4027 | 61 | RS3\_KB\_0846.jpg | 8x10 | SGL | FILL | 1 | UEP\_Minilab\_Gloss | RS3 4027 B61 |
| 6 | R-113 | 4027 | 61 | RS3\_SE\_4502.jpg | 8x10 | SGL | FILL | 1 | UEP\_Minilab\_Gloss | RS3 4027 B61 |
| 7 | R-113 | 4033 | 35 | RS3\_KB\_0790.jpg | 8x10 | W8 | FIT | 1 | UEP\_Minilab\_Gloss | RS3 4033 B35 |
| 8 | R-113 | C-029 |   | RS3\_SE\_4561.jpg | 8x10 | SGL | FILL | 3 | UEP\_Minilab\_Gloss | RS3 C-029 |

## RS4\_catalog.csv

[Open the file](inputs/RS4_catalog.csv) · CSV table, 43 KB

| File | Captured | Photographer | Position | Run | Bib | Width | Height | Stars | Label | Tag | Caption |
|---|---|---|---|---|---|---|---|---|---|---|---|
| RS4\_KB\_1014.jpg | 2026-02-07 08:36:00 | Bergstrom | Team |   |   | 6048 | 4024 | 2 | Green |   | PAC team, two looking away |
| RS4\_KB\_1015.jpg | 2026-02-07 08:36:09 | Bergstrom | Team |   |   | 6048 | 4024 | 3 | Green |   | PAC team, banner cut off on the left |
| RS4\_KB\_1016.jpg | 2026-02-07 08:36:33 | Bergstrom | Team |   |   | 6048 | 4024 | 5 | Green | TIGHT | PAC team, all eyes front, whole banner, group runs edge to edge |
| RS4\_KB\_1019.jpg | 2026-02-07 08:36:43 | Bergstrom | Team |   |   | 6048 | 4024 | 3 | Green | TIGHT | PAC team, helmets on |
| RS4\_KB\_1022.jpg | 2026-02-07 08:39:04 | Bergstrom | Team |   |   | 6048 | 4024 | 3 | Green |   | AJR team |
| RS4\_KB\_1023.jpg | 2026-02-07 08:39:29 | Bergstrom | Team |   |   | 6048 | 4024 | 4 | Green | TIGHT | AJR team, all eyes front |
| RS4\_KB\_1026.jpg | 2026-02-07 08:39:48 | Bergstrom | Team |   |   | 6048 | 4024 | 2 | Green |   | AJR team, blinks |
| RS4\_KB\_1027.jpg | 2026-02-07 08:42:46 | Bergstrom | Team |   |   | 6048 | 4024 | 3 | Green |   | CVR team |
| RS4\_KB\_1028.jpg | 2026-02-07 08:43:04 | Bergstrom | Team |   |   | 6048 | 4024 | 4 | Green | TIGHT | CVR team, all eyes front |
| RS4\_KB\_1029.jpg | 2026-02-07 08:43:16 | Bergstrom | Team |   |   | 6048 | 4024 | 2 | Green |   | CVR team, blinks |
| RS4\_KB\_1030.jpg | 2026-02-07 08:46:06 | Bergstrom | Team |   |   | 6048 | 4024 | 3 | Green |   | DHS team |
| RS4\_KB\_1031.jpg | 2026-02-07 08:46:22 | Bergstrom | Team |   |   | 6048 | 4024 | 4 | Green | TIGHT | DHS team, all eyes front |
| RS4\_KB\_1032.jpg | 2026-02-07 08:46:37 | Bergstrom | Team |   |   | 6048 | 4024 | 2 | Green |   | DHS team, blinks |
| RS4\_KB\_1034.jpg | 2026-02-07 08:49:08 | Bergstrom | Team |   |   | 6048 | 4024 | 3 | Green |   | PSC team |
| RS4\_KB\_1035.jpg | 2026-02-07 08:49:21 | Bergstrom | Team |   |   | 6048 | 4024 | 4 | Green | TIGHT | PSC team, all eyes front |
| RS4\_KB\_1036.jpg | 2026-02-07 08:49:39 | Bergstrom | Team |   |   | 6048 | 4024 | 2 | Green |   | PSC team, blinks |
| RS4\_KB\_1037.jpg | 2026-02-07 08:52:11 | Bergstrom | Team |   |   | 6048 | 4024 | 3 | Green |   | SHR team |
| RS4\_KB\_1038.jpg | 2026-02-07 08:52:32 | Bergstrom | Team |   |   | 6048 | 4024 | 4 | Green | TIGHT | SHR team, all eyes front |
| RS4\_KB\_1039.jpg | 2026-02-07 08:52:42 | Bergstrom | Team |   |   | 6048 | 4024 | 2 | Green |   | SHR team, blinks |
| RS4\_KB\_1041.jpg | 2026-02-07 09:31:07 | Bergstrom | Gate 9 | 1 | 1 | 4024 | 6048 | 4 | Green |   |   |
| RS4\_KB\_1042.jpg | 2026-02-07 09:31:57 | Bergstrom | Gate 9 | 1 | 2 | 2808 | 4212 | 3 | Green |   |   |
| RS4\_KB\_1045.jpg | 2026-02-07 09:31:58 | Bergstrom | Gate 9 | 1 | 2 | 1872 | 1248 | 4 | Green |   |   |
| RS4\_KB\_1046.jpg | 2026-02-07 09:32:40 | Bergstrom | Gate 9 | 1 | 3 | 3196 | 4794 | 2 | Green |   | gate panel across face |
| RS4\_KB\_1047.jpg | 2026-02-07 09:33:32 | Bergstrom | Gate 9 | 1 | 4 | 4584 | 3056 | 3 | Green | TIGHT |   |
| RS4\_KB\_1049.jpg | 2026-02-07 09:33:33 | Bergstrom | Gate 9 | 1 | 4 | 6048 | 4024 | 3 | Green |   |   |
| RS4\_KB\_1050.jpg | 2026-02-07 09:34:27 | Bergstrom | Gate 9 | 1 | 5 | 3858 | 2572 | 3 | Green |   |   |
| RS4\_KB\_1051.jpg | 2026-02-07 09:34:28 | Bergstrom | Gate 9 | 1 | 5 | 2022 | 1348 | 4 | Green | TIGHT |   |
| RS4\_KB\_1052.jpg | 2026-02-07 09:35:15 | Bergstrom | Gate 9 | 1 | 6 | 2448 | 1632 | 4 | Green |   | big snow spray |
| RS4\_KB\_1054.jpg | 2026-02-07 09:35:16 | Bergstrom | Gate 9 | 1 | 6 | 4650 | 3100 | 1 | Red |   | late at the gate |
| RS4\_KB\_1055.jpg | 2026-02-07 09:36:01 | Bergstrom | Gate 9 | 1 | 7 | 3564 | 2376 | 2 | Green |   | eyes shut |
| RS4\_KB\_1057.jpg | 2026-02-07 09:36:02 | Bergstrom | Gate 9 | 1 | 7 | 4392 | 2928 | 2 | Green |   |   |
| RS4\_KB\_1058.jpg | 2026-02-07 09:36:46 | Bergstrom | Gate 9 | 1 | 8 | 4368 | 2912 | 3 | Green |   |   |
| RS4\_KB\_1061.jpg | 2026-02-07 09:36:47 | Bergstrom | Gate 9 | 1 | 8 | 5448 | 3632 | 4 | Green |   | clean at the panel |
| RS4\_KB\_1062.jpg | 2026-02-07 09:37:43 | Bergstrom | Gate 9 | 1 | 9 | 3036 | 2024 | 4 | Green |   |   |
| RS4\_KB\_1063.jpg | 2026-02-07 09:38:38 | Bergstrom | Gate 9 | 1 | 10 | 2472 | 1648 | 4 | Green |   | big snow spray |
| RS4\_KB\_1066.jpg | 2026-02-07 09:38:39 | Bergstrom | Gate 9 | 1 | 10 | 3456 | 2304 | 2 | Green |   |   |
| RS4\_KB\_1067.jpg | 2026-02-07 09:40:19 | Bergstrom | Gate 9 | 1 | 12 | 3774 | 2516 | 3 | Green |   |   |
| RS4\_KB\_1068.jpg | 2026-02-07 09:40:20 | Bergstrom | Gate 9 | 1 | 12 | 3324 | 2216 | 2 | Green |   |   |
| RS4\_KB\_1069.jpg | 2026-02-07 09:41:48 | Bergstrom | Gate 9 | 1 | 14 | 3680 | 5520 | 3 | Green |   |   |
| RS4\_KB\_1070.jpg | 2026-02-07 09:41:49 | Bergstrom | Gate 9 | 1 | 14 | 3714 | 2476 | 2 | Green |   | official in background |
| RS4\_KB\_1073.jpg | 2026-02-07 09:42:32 | Bergstrom | Gate 9 | 1 | 15 | 2994 | 1996 | 1 | Red |   | snow on lens |
| RS4\_KB\_1075.jpg | 2026-02-07 09:43:19 | Bergstrom | Gate 9 | 1 | 16 | 3468 | 2312 | 4 | Green |   | good edge angle |
| RS4\_KB\_1076.jpg | 2026-02-07 09:43:20 | Bergstrom | Gate 9 | 1 | 16 | 3816 | 2544 | 2 | Green |   | gate panel across face |
| RS4\_KB\_1077.jpg | 2026-02-07 09:44:04 | Bergstrom | Gate 9 | 1 | 17 | 3066 | 2044 | 3 | Green | TIGHT |   |
| RS4\_KB\_1078.jpg | 2026-02-07 09:44:05 | Bergstrom | Gate 9 | 1 | 17 | 3144 | 4716 | 1 | Green |   |   |
| RS4\_KB\_1079.jpg | 2026-02-07 09:45:01 | Bergstrom | Gate 9 | 1 | 18 | 3064 | 4596 | 1 | Red |   |   |
| RS4\_KB\_1080.jpg | 2026-02-07 09:45:02 | Bergstrom | Gate 9 | 1 | 18 | 6048 | 4024 | 3 | Green |   |   |
| RS4\_KB\_1082.jpg | 2026-02-07 09:45:52 | Bergstrom | Gate 9 | 1 | 19 | 6048 | 4024 | 1 | Red |   | official in background |
| RS4\_KB\_1084.jpg | 2026-02-07 09:45:53 | Bergstrom | Gate 9 | 1 | 19 | 4422 | 2948 | 3 | Green |   |   |
| RS4\_KB\_1085.jpg | 2026-02-07 09:46:44 | Bergstrom | Gate 9 | 1 | 20 | 6048 | 4024 | 1 | Green |   |   |
| RS4\_KB\_1086.jpg | 2026-02-07 09:46:45 | Bergstrom | Gate 9 | 1 | 20 | 1932 | 1288 | 3 | Green | TIGHT |   |
| RS4\_KB\_1087.jpg | 2026-02-07 09:47:37 | Bergstrom | Gate 9 | 1 | 21 | 1224 | 1836 | 2 | Green |   | gate panel across face |
| RS4\_KB\_1088.jpg | 2026-02-07 09:47:38 | Bergstrom | Gate 9 | 1 | 21 | 2586 | 1724 | 5 | Green |   |   |
| RS4\_KB\_1090.jpg | 2026-02-07 09:48:22 | Bergstrom | Gate 9 | 1 | 22 | 6048 | 4024 | 5 | Green |   |   |
| RS4\_KB\_1093.jpg | 2026-02-07 09:49:08 | Bergstrom | Gate 9 | 1 | 23 | 2908 | 4362 | 1 | Red |   | half out of the turn |
| RS4\_KB\_1094.jpg | 2026-02-07 09:49:09 | Bergstrom | Gate 9 | 1 | 23 | 3816 | 5724 | 4 | Green |   |   |
| RS4\_KB\_1095.jpg | 2026-02-07 09:49:53 | Bergstrom | Gate 9 | 1 | 24 | 5232 | 3488 | 2 | Green |   |   |
| RS4\_KB\_1096.jpg | 2026-02-07 09:49:54 | Bergstrom | Gate 9 | 1 | 24 | 3496 | 5244 | 3 | Green |   |   |
| RS4\_KB\_1099.jpg | 2026-02-07 09:50:46 | Bergstrom | Gate 9 | 1 | 25 | 4614 | 3076 | 3 | Green |   |   |

… (454 more rows in the original file)

## RS4\_club\_orders.pdf

[Open the file](inputs/RS4_club_orders.pdf) · PDF, 4 KB

```
--- page 1 of 2 ---
Uncanoonuc Event Photography
Club and series order
Order
C-031
Race
RS4 Shirley Hill giant slalom, February 7, 2026
For
Piscataquog Alpine Club (PAC)
Ordered by
Nancy Henderson, team manager
Date
February 12, 2026
Handover
RS5, one packet to the club tent
Status
Paid
Item
Surface
Picture
How many
P57
Luster
PAC team picture
One for each of our racers on the start list,
and three for the coaches
P1620
PAC team picture
One, for the clubhouse
Notes
Please use the picture where everyone is looking at the camera and the whole banner is showing, the same one for
both sizes. The racers who were entered but did not start were in the team picture that morning, so they get a print
too.

--- page 2 of 2 ---
Uncanoonuc Event Photography
Club and series order
Order
C-032
Race
RS4 Shirley Hill giant slalom, February 7, 2026
For
Merrimack Valley Junior Race Series
Ordered by
Ronald Contreras, series secretary
Date
February 13, 2026
Handover
RS5, race office
Status
Paid
Item
Surface
Picture
How many
P57
Luster
Podium picture, all six classes
One of their own class for each racer on
the steps
P810
Gloss
Podium picture, all six classes
One of each class, for the series album
Notes
Three racers on the steps in each class except U16 Boys, where there was a tie for third and four racers are in the
picture. The choice of picture is yours; the same one for both sizes, please.
```

## RS4\_orders\_lab\_copy.xlsx

[Open the file](inputs/RS4_orders_lab_copy.xlsx) · Excel workbook, 10 KB

**Sheet: RS4 orders**

| RS4 Shirley Hill giant slalom, February 7, 2026: orders, lab copy |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Exported 2026-02-18 08:05. Customer names and addresses left off. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Order | Placed | Source | Status | Bib | Item | Description | Qty | Surface | Frame | Frame 2 | Lab choice | Customer note | Handover |
| 4101 | 2026-02-07 09:12 | Hill table | Paid | 31 | PKA | Racer Pack | 1 | L |   |   | Best, run 1 | Paid cash | RS5 pickup |
| 4102 | 2026-02-07 09:40 | Hill table | Paid | 22 | PKB | Two-Run Pack | 1 | L |   |   | Best of each run |   | RS5 pickup |
| 4102 | 2026-02-07 09:40 | Hill table | Paid | 22 | W8 | Wallets, set of 8 | 2 | L |   |   | Best, run 2 | Same shot as the 8x10 please | RS5 pickup |
| 4103 | 2026-02-07 10:05 | Hill table | Paid | 7 | P810 | 8x10 print | 2 | G |   |   | Best, run 2 |   | RS5 pickup |
| 4104 | 2026-02-07 10:21 | Hill table | Paid | 45 | PKA | Racer Pack | 1 | G |   |   | Best, either run |   | RS5 pickup |
| 4105 | 2026-02-07 10:33 | Hill table | Paid | 16 | P57 | 5x7 print | 3 | L |   |   | Best at finish, either run |   | RS5 pickup |
| 4106 | 2026-02-07 10:58 | Hill table | Paid | 72 | P810 | 8x10 print | 1 | L |   |   | Best, run 1 |   | RS5 pickup |
| 4106 | 2026-02-07 10:58 | Hill table | Paid | 72 | P810 | 8x10 print | 1 | L |   |   | Best, run 2 |   | RS5 pickup |
| 4107 | 2026-02-07 11:30 | Hill table | Paid | 53 | PKC | Grandparent Pack | 1 | L |   |   | Best, either run |   | Mail |
| 4108 | 2026-02-07 12:02 | Hill table | Paid | 9 | PKA | Racer Pack | 1 | L |   |   | Best, run 1 |   | RS5 pickup |
| 4109 | 2026-02-07 12:17 | Hill table | Paid | 62 | P1114 | 11x14 enlargement | 1 |   |   |   | Best, either run |   | RS5 pickup |
| 4109 | 2026-02-07 12:17 | Hill table | Paid | 62 | P57 | 5x7 print | 2 | L |   |   | Best, either run |   | RS5 pickup |
| 4110 | 2026-02-07 13:26 | Hill table | Paid | 36 | P57 | 5x7 print | 2 | G |   |   | Best, run 2 | Went out at gate 25, anything before that | RS5 pickup |
| 4111 | 2026-02-07 14:10 | Hill table | Paid | 58 | PKA | Racer Pack | 2 | L |   |   | Best, either run | One pack for each household | RS5 pickup |
| 4112 | 2026-02-07 14:55 | Hill table | Paid | 27 | PKB | Two-Run Pack | 1 | L |   |   | Best of each run |   | RS5 pickup |
| 4113 | 2026-02-09 18:44 | Web | Paid | 40 | P2030 | 20x30 poster | 1 |   | KB-1137 |   |   |   | RS5 pickup |
| 4113 | 2026-02-09 18:44 | Web | Paid | 40 | P57 | 5x7 print | 4 | L | KB-1137 |   |   |   | RS5 pickup |
| 4114 | 2026-02-09 19:02 | Web | Paid | 3 | PKA | Racer Pack | 1 | L | SE-5209 |   |   |   | RS5 pickup |
| 4114 | 2026-02-09 19:02 | Web | Paid | 3 | P57 | 5x7 print | 3 | L | SE-5209 |   |   |   | RS5 pickup |
| 4115 | 2026-02-09 19:31 | Web | Paid | 65 | P810 | 8x10 print | 1 | G | SE-5546 |   |   |   | RS5 pickup |
| 4115 | 2026-02-09 19:31 | Web | Paid | 65 | DL | Digital download | 1 |   | SE-5546 |   |   |   | RS5 pickup |
| 4116 | 2026-02-09 20:15 | Web | Paid | 17 | P812 | 8x12 print | 1 | L | KB-1077 |   |   |   | RS5 pickup |
| 4117 | 2026-02-09 21:08 | Web | Cancelled | 12 | P810 | 8x10 print | 1 | L | KB-1243 |   |   | Reordered as 4126 | RS5 pickup |
| 4118 | 2026-02-10 07:50 | Web | Paid | 5 | P57 | 5x7 print | 2 | L | SE-5412 |   |   |   | RS5 pickup |
| 4118 | 2026-02-10 07:50 | Web | Paid | 5 | W8 | Wallets, set of 8 | 1 | L | SE-5412 |   |   |   | RS5 pickup |
| 4119 | 2026-02-10 12:20 | Web | Paid | 41 | P1620 | 16x20 enlargement | 1 |   | SE-5494 |   |   |   | Mail |
| 4120 | 2026-02-10 17:36 | Web | Paid | 56 | PKB | Two-Run Pack | 1 | G | KB-1170 | KB-1340 |   |   | RS5 pickup |
| 4121 | 2026-02-10 19:49 | Web | Paid | 33 | P1114 | 11x14 enlargement | 2 |   | SE-5284 |   |   |   | RS5 pickup |
| 4121 | 2026-02-10 19:49 | Web | Paid | 33 | P810 | 8x10 print | 1 | L | SE-5284 |   |   |   | RS5 pickup |
| 4122 | 2026-02-10 20:33 | Web | Paid | 66 | DL | Digital download | 1 |   | KB-1198 |   |   |   | RS5 pickup |
| 4123 | 2026-02-11 08:11 | Web | Paid | 64 | P810 | 8x10 print | 1 | L | KB-1354 |   |   |   | RS5 pickup |
| 4123 | 2026-02-11 08:11 | Web | Paid | 64 | P57 | 5x7 print | 2 | L | KB-1354 |   |   |   | RS5 pickup |
| 4124 | 2026-02-11 16:27 | Web | Paid | 2 | P810 | 8x10 print | 1 | L | KB-1045 |   |   | Love this one! | RS5 pickup |
| 4124 | 2026-02-11 16:27 | Web | Paid | 2 | P57 | 5x7 print | 2 | L | KB-1045 |   |   |   | RS5 pickup |
| 4125 | 2026-02-11 18:52 | Web | Paid | 28 | PKA | Racer Pack | 1 | L | KB-1272 |   |   |   | RS5 pickup |
| 4126 | 2026-02-11 19:20 | Web | Paid | 12 | P812 | 8x12 print | 1 | G | KB-1243 |   |   |   | RS5 pickup |
| 4126 | 2026-02-11 19:20 | Web | Paid | 12 | P57 | 5x7 print | 2 | G | KB-1067 |   |   |   | RS5 pickup |
| 4127 | 2026-02-11 21:04 | Web | Paid | 48 | P57 | 5x7 print | 4 | L |   |   | Best at finish, either run |   | RS5 pickup |
| 4128 | 2026-02-12 09:15 | Web | Paid | 70 | P1114 | 11x14 enlargement | 1 |   | SE-5388 |   |   |   | RS5 pickup |
| 4129 | 2026-02-12 12:41 | Web | Paid | 24 | PKC | Grandparent Pack | 2 | L | SE-5453 |   |   |   | Mail |
| 4130 | 2026-02-12 18:03 | Web | Paid | 37 | P1620 | 16x20 enlargement | 1 |   | KB-1297 |   |   | For the den, birthday on the 28th | RS5 pickup |
| 4130 | 2026-02-12 18:03 | Web | Paid | 37 | W8 | Wallets, set of 8 | 1 | L | KB-1297 |   |   |   | RS5 pickup |
| 4131 | 2026-02-12 20:22 | Web | Paid | 60 | P810 | 8x10 print | 1 | L | SE-5533 |   |   |   | RS5 pickup |
| 4131 | 2026-02-12 20:22 | Web | Paid | 60 | P57 | 5x7 print | 1 | L | KB-1346 |   |   |   | RS5 pickup |
| 4131 | 2026-02-12 20:22 | Web | Paid | 63 | P810 | 8x10 print | 1 | L | SE-5538 |   |   |   | RS5 pickup |
| 4131 | 2026-02-12 20:22 | Web | Paid | 63 | P57 | 5x7 print | 1 | L | SE-5364 |   |   |   | RS5 pickup |
| 4132 | 2026-02-13 07:33 | Web | Paid | 44 | P812 | 8x12 print | 2 | L | SE-5498 |   |   |   | RS5 pickup |
| 4133 | 2026-02-13 16:50 | Web | Paid | 1 | PKA | Racer Pack | 1 | G | KB-1041 |   |   |   | RS5 pickup |
| 4134 | 2026-02-13 19:18 | Web | Paid | 49 | P2030 | 20x30 poster | 1 |   | SE-5323 |   |   |   | Mail |
| 4134 | 2026-02-13 19:18 | Web | Paid | 49 | P810 | 8x10 print | 1 | L | SE-5509 |   |   |   | Mail |
| 4135 | 2026-02-14 10:06 | Web | Paid | 20 | P57 | 5x7 print | 2 | L |   |   | Best, run 2 |   | RS5 pickup |
| 4136 | 2026-02-14 11:47 | Web | Paid | 73 | P810 | 8x10 print | 1 | L | SE-5395 |   |   |   | RS5 pickup |
| 4136 | 2026-02-14 11:47 | Web | Paid | 73 | W8 | Wallets, set of 8 | 2 | L | SE-5395 |   |   |   | RS5 pickup |
| 4137 | 2026-02-14 15:29 | Web | Paid | 30 | PKB | Two-Run Pack | 1 | L |   |   | Best of each run |   | RS5 pickup |
| 4138 | 2026-02-14 20:55 | Web | Refunded | 8 | P810 | 8x10 print | 2 | L | SE-5225 |   |   | Wrong bib, wanted 18 | RS5 pickup |
| 4139 | 2026-02-14 21:10 | Web | Paid | 18 | P810 | 8x10 print | 2 | L | KB-1080 |   |   |   | RS5 pickup |
| 4140 | 2026-02-15 08:38 | Web | Paid | 67 | P812 | 8x12 print | 1 | L | KB-1201 |   |   |   | RS5 pickup |

… (14 more rows in the original file)

## RS4\_start\_list.pdf

[Open the file](inputs/RS4_start_list.pdf) · PDF, 4 KB

```
Merrimack Valley Junior Race Series
Race 4, giant slalom, Shirley Hill Ski Area. Saturday February 7, 2026. First run 9:30.
Start list with finish status, photographers’ copy. Racers’ names withheld under the series juniors policy.
Bib
Class
Club
Status
1
U12 Girls
AJR
2
U12 Girls
SHR
3
U12 Girls
AJR
4
U12 Girls
PAC
5
U12 Girls
CVR
DNF 2
6
U12 Girls
PSC
7
U12 Girls
DHS
8
U12 Girls
CVR
9
U12 Girls
PAC
10
U12 Girls
PAC
11
U12 Girls
CVR
DNS
12
U12 Girls
CVR
13
U12 Boys
PAC
DNS
14
U12 Boys
PAC
15
U12 Boys
SHR
16
U12 Boys
DHS
17
U12 Boys
AJR
18
U12 Boys
PSC
19
U12 Boys
CVR
20
U12 Boys
SHR
21
U12 Boys
CVR
DNF 1
22
U12 Boys
AJR
23
U12 Boys
PSC
24
U12 Boys
PSC
25
U12 Boys
CVR
Bib
Class
Club
Status
26
U14 Girls
DHS
27
U14 Girls
PAC
28
U14 Girls
PSC
29
U14 Girls
SHR
30
U14 Girls
CVR
31
U14 Girls
DHS
DNF 1
32
U14 Girls
SHR
33
U14 Girls
DHS
34
U14 Girls
DHS
35
U14 Girls
AJR
36
U14 Girls
AJR
DNF 2
37
U14 Girls
SHR
38
U14 Girls
SHR
39
U14 Boys
PAC
40
U14 Boys
SHR
41
U14 Boys
PAC
42
U14 Boys
SHR
DNS
43
U14 Boys
PAC
44
U14 Boys
AJR
45
U14 Boys
DHS
46
U14 Boys
PAC
DNS
47
U14 Boys
CVR
48
U14 Boys
DHS
49
U14 Boys
DHS
50
U14 Boys
PSC
Bib
Class
Club
Status
51
U14 Boys
DHS
52
U14 Boys
SHR
DNF 2
53
U16 Girls
DHS
54
U16 Girls
AJR
55
U16 Girls
CVR
56
U16 Girls
SHR
57
U16 Girls
AJR
58
U16 Girls
PSC
59
U16 Girls
AJR
DNF 1
60
U16 Girls
PAC
61
U16 Girls
PSC
62
U16 Girls
SHR
63
U16 Boys
PAC
64
U16 Boys
AJR
65
U16 Boys
DHS
66
U16 Boys
CVR
67
U16 Boys
SHR
68
U16 Boys
PAC
69
U16 Boys
PSC
DNF 1
70
U16 Boys
SHR
71
U16 Boys
SHR
72
U16 Boys
AJR
73
U16 Boys
PAC
74
U16 Boys
AJR
Clubs
PAC  Piscataquog Alpine Club
AJR  Amoskeag Junior Racing
CVR  Contoocook Valley Racers
DHS  Derry Hill Ski Team
PSC  Pawtuckaway Ski Club
SHR  Shirley Hill Race Team
DNS: did not start.  DNF 1, DNF 2: did not finish that run. Racers who did not finish run 1 did not take run 2.
74 racers on the list.
```

## Roll\_stock\_2026-02-18.xlsx

[Open the file](inputs/Roll_stock_2026-02-18.xlsx) · Excel workbook, 6 KB

**Sheet: Roll stock**

| Roll stock, counted Wednesday February 18, 2026 (M. Stewart) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Roll | Printer | Roll code | Width (in) | Surface | Feet left | Profile | Where |
| R-121 | Minilab | 5L | 5 | Luster | 96 | UEP\_Minilab\_Luster | Shelf |
| R-128 | Minilab | 5L | 5 | Luster | 213 | UEP\_Minilab\_Luster | Sealed |
| R-109 | Minilab | 5G | 5 | Gloss | 9 | UEP\_Minilab\_Gloss | Shelf, short end |
| R-122 | Minilab | 5G | 5 | Gloss | 71 | UEP\_Minilab\_Gloss | Shelf |
| R-118 | Minilab | 8L | 8 | Luster | 64 | UEP\_Minilab\_Luster | On the machine |
| R-126 | Minilab | 8L | 8 | Luster | 213 | UEP\_Minilab\_Luster | Sealed |
| R-113 | Minilab | 8G | 8 | Gloss | 14 | UEP\_Minilab\_Gloss | Shelf, short end |
| R-124 | Minilab | 8G | 8 | Gloss | 102 | UEP\_Minilab\_Gloss | Shelf |
| R-105 | Minilab | 6L | 6 | Luster | 140 | UEP\_Minilab\_Luster | Shelf, hockey 4x6 only |
| R-117 | Wide-format | 24L | 24 | Luster | 10 | UEP\_Wide\_Luster | Shelf, short end |
| R-125 | Wide-format | 24L | 24 | Luster | 58 | UEP\_Wide\_Luster | Shelf |
| R-098 | Wide-format | 24M | 24 | Matte | 35 | UEP\_Wide\_Matte | On the machine |
