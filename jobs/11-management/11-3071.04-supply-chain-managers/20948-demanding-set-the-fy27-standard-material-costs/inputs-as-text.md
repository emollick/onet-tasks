# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AC-06\_standard\_material\_cost\_rev\_D.docx

[Open the file](inputs/AC-06_standard_material_cost_rev_D.docx) · Word document, 37 KB

#### Standard material cost

Hueco Basin Cooler Co. Procedure AC-06, rev D, May 14, 2024 Owner: C. Nunez, controller

##### 1. What a standard is

The standard material cost of a purchased item is the average delivered price we expect to pay over the fiscal year, weighted by the quantity we expect to receive. One standard per item, set once a year, in the stock unit of measure.

The standard of a finished model is its bill of material at the item standards. Material only. Labor and overhead are set separately.

##### 2. Quantities

Use the released bill. Quantity needed = quantity per x (1 + loss %). Loss covers what the shop loses in normal running, as it runs today.

Steel is bought by the pound and issued by the sheet. The sheets in a made part come from the engineering nest list.

##### 3. When material arrives

We release once a month. Material for a month's build is received the month before. Stock on hand above the current month's need is used first.

##### 4. Price

Use the supplier's quote in force on the receipt date. If there is no quote for the year, use the last price paid on a regular order (type STD).

##### 5. Inbound freight

Freight we pay on material coming in is part of the standard. Use the average of regular freight for the year to date and spread it on whatever fills the truck for that supplier's goods.

##### 6. Not in the standard

Steel scrap sales (account 4900, other income). Cash discounts for early payment. Tooling. Supplier samples.

##### 7. The list

Show item, description, stock unit, old standard, new standard, percent change, and the basis of the price. Use cents, or tenths of a cent for items under one dollar. The list is loaded over the last weekend of the fiscal year.

## bom\_export\_2026-06-08.csv

[Open the file](inputs/bom_export_2026-06-08.csv) · CSV table, 34 KB

| PARENT | PARENT\_DESC | SEQ | COMPONENT | COMP\_DESC | SRC | QTY\_PER | UOM | LOSS\_PCT | BILL\_REV | EFF\_FROM |
|---|---|---|---|---|---|---|---|---|---|---|
| W28 | Window cooler 2,800 cfm | 10 | CAB-W28 | Cabinet assembly, W28 | M | 1 | EA | 0.0 | D | 2024-09-03 |
| W28 | Window cooler 2,800 cfm | 20 | BLA-28 | Blower assembly, size 28 | M | 1 | EA | 0.0 | D | 2024-09-03 |
| W28 | Window cooler 2,800 cfm | 30 | PFA-28 | Pad frame assembly, size 28 | M | 3 | EA | 0.0 | D | 2024-09-03 |
| W28 | Window cooler 2,800 cfm | 40 | WTR-28 | Water system, size 28 | M | 1 | EA | 0.0 | D | 2024-09-03 |
| W28 | Window cooler 2,800 cfm | 50 | MTR-13 | Motor, 1/3 hp 115V 1-spd | P | 1 | EA | 0.0 | D | 2024-09-03 |
| W28 | Window cooler 2,800 cfm | 60 | MPL-A | Motor pulley, adj, 1/2 bore | P | 1 | EA | 0.0 | D | 2024-09-03 |
| W28 | Window cooler 2,800 cfm | 70 | BLT-28 | V-belt, A36 | P | 1 | EA | 0.0 | D | 2024-09-03 |
| W28 | Window cooler 2,800 cfm | 80 | CRD-01 | Cord and plug set, 115V 14/3 | P | 1 | EA | 0.0 | D | 2024-09-03 |
| W28 | Window cooler 2,800 cfm | 90 | JBX-01 | Junction box w/ cover | P | 1 | EA | 0.0 | D | 2024-09-03 |
| W28 | Window cooler 2,800 cfm | 100 | GRL-28 | Grille, window unit, ABS | P | 1 | EA | 0.0 | D | 2024-09-03 |
| W28 | Window cooler 2,800 cfm | 110 | SWT-01 | Rotary switch, 2-spd/pump | P | 1 | EA | 0.0 | D | 2024-09-03 |
| W28 | Window cooler 2,800 cfm | 120 | CTN-28 | Carton, size 28 | P | 1 | EA | 0.0 | D | 2024-09-03 |
| W28 | Window cooler 2,800 cfm | 130 | SKD-S | Skid, 40 x 40 | P | 1 | EA | 0.0 | D | 2024-09-03 |
| W28 | Window cooler 2,800 cfm | 140 | FOM-01 | Corner foam | P | 4 | EA | 0.0 | D | 2024-09-03 |
| W28 | Window cooler 2,800 cfm | 150 | HDW-01 | Hardware bag, install | P | 1 | EA | 0.0 | D | 2024-09-03 |
| W28 | Window cooler 2,800 cfm | 160 | LBL-01 | Label set | P | 1 | EA | 0.0 | D | 2024-09-03 |
| W28 | Window cooler 2,800 cfm | 170 | MAN-01 | Owner manual | P | 1 | EA | 0.0 | D | 2024-09-03 |
| D35 | Down discharge 3,500 cfm | 10 | CAB-D35 | Cabinet assembly, D35 | M | 1 | EA | 0.0 | C | 2025-09-01 |
| D35 | Down discharge 3,500 cfm | 20 | BLA-35 | Blower assembly, size 35 | M | 1 | EA | 0.0 | C | 2025-09-01 |
| D35 | Down discharge 3,500 cfm | 30 | PFA-35 | Pad frame assembly, size 35 | M | 4 | EA | 0.0 | C | 2025-09-01 |
| D35 | Down discharge 3,500 cfm | 40 | WTR-35 | Water system, size 35 | M | 1 | EA | 0.0 | C | 2025-09-01 |
| D35 | Down discharge 3,500 cfm | 50 | MTR-13 | Motor, 1/3 hp 115V 1-spd | P | 1 | EA | 0.0 | C | 2025-09-01 |
| D35 | Down discharge 3,500 cfm | 60 | MPL-A | Motor pulley, adj, 1/2 bore | P | 1 | EA | 0.0 | C | 2025-09-01 |
| D35 | Down discharge 3,500 cfm | 70 | BLT-35 | V-belt, A41 | P | 1 | EA | 0.0 | C | 2025-09-01 |
| D35 | Down discharge 3,500 cfm | 80 | CRD-01 | Cord and plug set, 115V 14/3 | P | 1 | EA | 0.0 | C | 2025-09-01 |
| D35 | Down discharge 3,500 cfm | 90 | JBX-01 | Junction box w/ cover | P | 1 | EA | 0.0 | C | 2025-09-01 |
| D35 | Down discharge 3,500 cfm | 100 | CTN-35 | Carton, size 35 | P | 1 | EA | 0.0 | C | 2025-09-01 |
| D35 | Down discharge 3,500 cfm | 110 | SKD-S | Skid, 40 x 40 | P | 1 | EA | 0.0 | C | 2025-09-01 |
| D35 | Down discharge 3,500 cfm | 120 | FOM-01 | Corner foam | P | 4 | EA | 0.0 | C | 2025-09-01 |
| D35 | Down discharge 3,500 cfm | 130 | HDW-01 | Hardware bag, install | P | 1 | EA | 0.0 | C | 2025-09-01 |
| D35 | Down discharge 3,500 cfm | 140 | LBL-01 | Label set | P | 1 | EA | 0.0 | C | 2025-09-01 |
| D35 | Down discharge 3,500 cfm | 150 | MAN-01 | Owner manual | P | 1 | EA | 0.0 | C | 2025-09-01 |
| S35 | Side discharge 3,500 cfm | 10 | CAB-S35 | Cabinet assembly, S35 | M | 1 | EA | 0.0 | C | 2025-09-01 |
| S35 | Side discharge 3,500 cfm | 20 | BLA-35 | Blower assembly, size 35 | M | 1 | EA | 0.0 | C | 2025-09-01 |
| S35 | Side discharge 3,500 cfm | 30 | PFA-35 | Pad frame assembly, size 35 | M | 3 | EA | 0.0 | C | 2025-09-01 |
| S35 | Side discharge 3,500 cfm | 40 | WTR-35 | Water system, size 35 | M | 1 | EA | 0.0 | C | 2025-09-01 |
| S35 | Side discharge 3,500 cfm | 50 | MTR-13 | Motor, 1/3 hp 115V 1-spd | P | 1 | EA | 0.0 | C | 2025-09-01 |
| S35 | Side discharge 3,500 cfm | 60 | MPL-A | Motor pulley, adj, 1/2 bore | P | 1 | EA | 0.0 | C | 2025-09-01 |
| S35 | Side discharge 3,500 cfm | 70 | BLT-35 | V-belt, A41 | P | 1 | EA | 0.0 | C | 2025-09-01 |
| S35 | Side discharge 3,500 cfm | 80 | CRD-01 | Cord and plug set, 115V 14/3 | P | 1 | EA | 0.0 | C | 2025-09-01 |
| S35 | Side discharge 3,500 cfm | 90 | JBX-01 | Junction box w/ cover | P | 1 | EA | 0.0 | C | 2025-09-01 |
| S35 | Side discharge 3,500 cfm | 100 | CTN-35 | Carton, size 35 | P | 1 | EA | 0.0 | C | 2025-09-01 |
| S35 | Side discharge 3,500 cfm | 110 | SKD-S | Skid, 40 x 40 | P | 1 | EA | 0.0 | C | 2025-09-01 |
| S35 | Side discharge 3,500 cfm | 120 | FOM-01 | Corner foam | P | 4 | EA | 0.0 | C | 2025-09-01 |
| S35 | Side discharge 3,500 cfm | 130 | HDW-01 | Hardware bag, install | P | 1 | EA | 0.0 | C | 2025-09-01 |
| S35 | Side discharge 3,500 cfm | 140 | LBL-01 | Label set | P | 1 | EA | 0.0 | C | 2025-09-01 |
| S35 | Side discharge 3,500 cfm | 150 | MAN-01 | Owner manual | P | 1 | EA | 0.0 | C | 2025-09-01 |
| D45 | Down discharge 4,500 cfm | 10 | CAB-D45 | Cabinet assembly, D45 | M | 1 | EA | 0.0 | D | 2025-02-17 |
| D45 | Down discharge 4,500 cfm | 20 | BLA-45 | Blower assembly, size 45 | M | 1 | EA | 0.0 | D | 2025-02-17 |
| D45 | Down discharge 4,500 cfm | 30 | PFA-45 | Pad frame assembly, size 45 | M | 4 | EA | 0.0 | D | 2025-02-17 |
| D45 | Down discharge 4,500 cfm | 40 | WTR-45 | Water system, size 45 | M | 1 | EA | 0.0 | D | 2025-02-17 |
| D45 | Down discharge 4,500 cfm | 50 | MTR-12 | Motor, 1/2 hp 115V 2-spd | P | 1 | EA | 0.0 | D | 2025-02-17 |
| D45 | Down discharge 4,500 cfm | 60 | MPL-A | Motor pulley, adj, 1/2 bore | P | 1 | EA | 0.0 | D | 2025-02-17 |
| D45 | Down discharge 4,500 cfm | 70 | BLT-45 | V-belt, A48 | P | 1 | EA | 0.0 | D | 2025-02-17 |
| D45 | Down discharge 4,500 cfm | 80 | CRD-01 | Cord and plug set, 115V 14/3 | P | 1 | EA | 0.0 | D | 2025-02-17 |
| D45 | Down discharge 4,500 cfm | 90 | JBX-01 | Junction box w/ cover | P | 1 | EA | 0.0 | D | 2025-02-17 |
| D45 | Down discharge 4,500 cfm | 100 | CTN-45 | Carton, size 45 | P | 1 | EA | 0.0 | D | 2025-02-17 |
| D45 | Down discharge 4,500 cfm | 110 | SKD-S | Skid, 40 x 40 | P | 1 | EA | 0.0 | D | 2025-02-17 |
| D45 | Down discharge 4,500 cfm | 120 | FOM-01 | Corner foam | P | 4 | EA | 0.0 | D | 2025-02-17 |

… (330 more rows in the original file)

## build\_plan\_FY27.xlsx

[Open the file](inputs/build_plan_FY27.xlsx) · Excel workbook, 12 KB

**Sheet: FY27 build plan**

| FY27 build plan by model, units completed |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R. Watkins / A. Park, issued 06/04/2026. FY27 = Sep 1, 2026 to Aug 31, 2027. Sep-27 is FY28 and preliminary. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Model | Description | Sep-26 | Oct-26 | Nov-26 | Dec-26 | Jan-27 | Feb-27 | Mar-27 | Apr-27 | May-27 | Jun-27 | Jul-27 | Aug-27 | FY27 total | Sep-27 |
| W28 | Window cooler 2,800 cfm | 55 | 60 | 70 | 95 | 130 | 145 | 165 | 155 | 140 | 110 | 65 | 55 | 1245 | 55 |
| D35 | Down discharge 3,500 cfm | 50 | 55 | 60 | 80 | 110 | 120 | 135 | 140 | 115 | 95 | 55 | 40 | 1055 | 50 |
| S35 | Side discharge 3,500 cfm | 30 | 35 | 40 | 50 | 70 | 80 | 100 | 95 | 80 | 65 | 35 | 25 | 705 | 30 |
| D45 | Down discharge 4,500 cfm | 100 | 120 | 120 | 185 | 235 | 280 | 340 | 320 | 275 | 220 | 120 | 95 | 2410 | 105 |
| S45 | Side discharge 4,500 cfm | 60 | 60 | 75 | 105 | 125 | 165 | 165 | 160 | 140 | 115 | 65 | 50 | 1285 | 60 |
| D55 | Down discharge 5,500 cfm | 55 | 60 | 65 | 85 | 120 | 135 | 155 | 150 | 130 | 100 | 60 | 45 | 1160 | 55 |
| S55 | Side discharge 5,500 cfm | 30 | 30 | 35 | 45 | 65 | 75 | 85 | 90 | 70 | 55 | 30 | 30 | 640 | 30 |
| D65 | Down discharge 6,500 cfm | 55 | 65 | 75 | 100 | 130 | 155 | 160 | 165 | 140 | 110 | 65 | 50 | 1270 | 55 |
| S65 | Side discharge 6,500 cfm | 25 | 30 | 30 | 40 | 55 | 70 | 80 | 70 | 65 | 50 | 30 | 20 | 565 | 25 |
| M45 | Rigid media single inlet 4,500 cfm | 30 | 30 | 35 | 35 | 35 | 35 | 40 | 40 | 40 | 40 | 35 | 30 | 425 | 30 |
| M65 | Rigid media single inlet 6,500 cfm | 40 | 35 | 40 | 40 | 45 | 50 | 50 | 50 | 50 | 45 | 45 | 35 | 525 | 40 |
| M80 | Rigid media single inlet 8,000 cfm | 15 | 15 | 15 | 15 | 20 | 20 | 20 | 20 | 20 | 20 | 15 | 15 | 210 | 15 |
| Total |   | 545 | 595 | 660 | 875 | 1140 | 1330 | 1495 | 1455 | 1265 | 1025 | 620 | 490 | 11495 | 550 |

**Sheet: FY26 builds**

| FY26 units completed, September 2025 to May 2026 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Model | Sep-25 | Oct-25 | Nov-25 | Dec-25 | Jan-26 | Feb-26 | Mar-26 | Apr-26 | May-26 | Total |
| W28 | 51 | 65 | 70 | 86 | 130 | 148 | 153 | 167 | 142 | 1012 |
| D35 | 44 | 51 | 52 | 81 | 109 | 131 | 127 | 141 | 109 | 845 |
| S35 | 32 | 31 | 38 | 46 | 71 | 85 | 85 | 80 | 81 | 549 |
| D45 | 96 | 108 | 129 | 180 | 228 | 279 | 286 | 310 | 273 | 1889 |
| S45 | 51 | 61 | 68 | 94 | 133 | 157 | 156 | 165 | 148 | 1033 |
| D55 | 48 | 60 | 63 | 76 | 120 | 143 | 153 | 152 | 133 | 948 |
| S55 | 29 | 33 | 33 | 49 | 67 | 74 | 80 | 78 | 66 | 509 |
| D65 | 57 | 59 | 68 | 94 | 114 | 158 | 157 | 169 | 142 | 1018 |
| S65 | 22 | 28 | 30 | 39 | 49 | 62 | 65 | 69 | 59 | 423 |
| M45 | 29 | 27 | 30 | 31 | 33 | 39 | 35 | 40 | 35 | 299 |
| M65 | 38 | 34 | 35 | 42 | 41 | 42 | 46 | 43 | 50 | 371 |
| M80 | 13 | 13 | 16 | 17 | 18 | 20 | 21 | 17 | 18 | 153 |
| Total | 510 | 570 | 632 | 835 | 1113 | 1338 | 1364 | 1431 | 1256 | 9049 |

**Sheet: Dealer net prices**

| Dealer net price, book no. 41, in force since 10/01/2025 |   |   |
|---|---|---|
| F.O.B. El Paso, pallet quantity. A. Park |   |   |
| Model | Description | Dealer net (\$) |
| W28 | Window cooler 2,800 cfm | 529 |
| D35 | Down discharge 3,500 cfm | 579 |
| S35 | Side discharge 3,500 cfm | 589 |
| D45 | Down discharge 4,500 cfm | 659 |
| S45 | Side discharge 4,500 cfm | 679 |
| D55 | Down discharge 5,500 cfm | 779 |
| S55 | Side discharge 5,500 cfm | 799 |
| D65 | Down discharge 6,500 cfm | 909 |
| S65 | Side discharge 6,500 cfm | 919 |
| M45 | Rigid media single inlet 4,500 cfm | 899 |
| M65 | Rigid media single inlet 6,500 cfm | 1239 |
| M80 | Rigid media single inlet 8,000 cfm | 1629 |

## engineering\_changes\_2026.pdf

[Open the file](inputs/engineering_changes_2026.pdf) · PDF, 6 KB

```
--- page 1 of 3 ---
Hueco Basin Cooler Co.
Engineering change order 26-14
Title
M-series: change from belt drive to direct-drive plug fan
Status
RELEASED 05/19/2026
Effective
Units completed from January 4, 2027. No mixed builds. Service parts for older units stay active.
Reason. Belt service calls on rooftop M units, and dealers asking for variable speed.
Change. On M45, M65 and M80 take out the blower assembly complete (BLA), the motor, the motor pulley and
the belt. Put in the plug fan and motor assembly and one fan plate. The fan has its own speed control and plugs
into the present cord and junction box. Cabinet, media, water system and packing do not change.
Model
Remove
Add
Add, made here
M45
BLA-45, MTR-12, MPL-A, BLT-45
FDD-45, 1 ea
M45-230 fan plate, 1 ea
M65
BLA-65, MTR-10, MPL-B, BLT-65
FDD-65, 1 ea
M65-230 fan plate, 1 ea
M80
BLA-80, MTR-15, MPL-B, BLT-80
FDD-80, 1 ea
M80-230 fan plate, 1 ea
Part
Gauge
Blank (in)
Parts per sheet
Paint
M45-230
18 ga
24 x 30
8
N
M65-230
18 ga
30 x 36
4
N
M80-230
18 ga
36 x 40
3
N
R. Hamilton, engineering. R. Watkins, production. 05/19/2026

--- page 2 of 3 ---
Hueco Basin Cooler Co.
Engineering change order 26-17
Title
Cabinet powder: T10 replaced by S65
Status
RELEASED 05/28/2026
Effective
Units completed from September 1, 2026, all models.
Reason. T10 (TGIC polyester, specific gravity 1.42) chalks in about three summers on west walls. S65 holds
gloss about twice as long. Purchasing also gets a lower price per pound.
Change. Replace PWD-T10 with PWD-S65 on every cabinet bill (CAB). Color is the same. Film stays at 2.5 mils
average, both sides, same guns and settings.
Trial. 40 cabinets shot April 22. Adhesion, cure and coverage of corners good. No change in overspray seen by
the painters. Powder was not weighed.
Disposition. Use up T10. First S65 arrives late August: 2,250 lb, for September. Bills to be updated when the
change takes effect.
R. Hamilton, engineering. 05/28/2026

--- page 3 of 3 ---
Hueco Basin Cooler Co.
Engineering change order 26-19
Title
65 series: bottom pan from 22 ga to 20 ga
Status
HOLD. Not released. Waiting on rack test.
Effective
To be set
Reason. Two pans oil-canned on a Midland job.
Change. 65-110 and M65-110 from STL-22G to STL-20G. Same blank, same nest.
Open. Randy wants the rack test with a full sump before this goes further. Test slot not booked.
R. Hamilton, engineering. 06/01/2026
```

## inbound\_freight\_FY26.csv

[Open the file](inputs/inbound_freight_FY26.csv) · CSV table, 7 KB

| BILL\_DATE | PRO\_NO | CARRIER | SHIPPER | ORIGIN | SERVICE | CHARGE\_BASIS | WEIGHT\_LB | CUBE\_CUFT | LINEHAUL | FUEL | TOTAL | REMARK |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 09/17/2025 | 480565 | Four Corners Transport | San Juan Excelsior &amp; Media | Cortez, CO | TL | TRUCK | 2672 | 1527 | 1640.00 | 343.93 | 1983.93 |   |
| 09/18/2025 | 480922 | Ozark Plains Freight | Kessler-Dunn Motor | Fort Smith, AR | LTL | CWT | 9590 |   | 1744.58 | 329.43 | 2074.01 |   |
| 09/22/2025 | 480993 | Ozark Plains Freight | Kessler-Dunn Motor | Fort Smith, AR | LTL | CWT | 10098 |   | 1792.20 | 333.16 | 2125.36 |   |
| 09/22/2025 | 481410 | Four Corners Transport | San Juan Excelsior &amp; Media | Cortez, CO | TL | TRUCK | 2737 | 1564 | 1595.00 | 308.00 | 1903.00 |   |
| 10/10/2025 | 481764 | Four Corners Transport | San Juan Excelsior &amp; Media | Cortez, CO | TL | TRUCK | 2846 | 1626 | 1620.00 | 317.01 | 1937.01 |   |
| 10/20/2025 | 482014 | Ozark Plains Freight | Kessler-Dunn Motor | Fort Smith, AR | LTL | CWT | 10406 |   | 1867.37 | 333.85 | 2201.22 |   |
| 10/20/2025 | 482176 | Ozark Plains Freight | Kessler-Dunn Motor | Fort Smith, AR | LTL | CWT | 10427 |   | 1817.89 | 342.69 | 2160.58 |   |
| 10/27/2025 | 482575 | Four Corners Transport | San Juan Excelsior &amp; Media | Cortez, CO | TL | TRUCK | 3010 | 1720 | 1620.00 | 336.27 | 1956.27 |   |
| 11/13/2025 | 482877 | Four Corners Transport | San Juan Excelsior &amp; Media | Cortez, CO | TL | TRUCK | 4051 | 2315 | 1580.00 | 322.94 | 1902.94 |   |
| 11/17/2025 | 482926 | Four Corners Transport | San Juan Excelsior &amp; Media | Cortez, CO | TL | TRUCK | 3806 | 2175 | 1640.00 | 341.47 | 1981.47 |   |
| 11/18/2025 | 483327 | Ozark Plains Freight | Trinity Air Wheel | Fort Worth, TX | LTL | CWT | 1150 |   | 305.00 | 61.00 | 366.00 | billed to us in error, credited 12/04 |
| 11/19/2025 | 483388 | Ozark Plains Freight | Kessler-Dunn Motor | Fort Smith, AR | LTL | CWT | 14164 |   | 2580.21 | 495.11 | 3075.32 |   |
| 11/25/2025 | 483552 | Ozark Plains Freight | Kessler-Dunn Motor | Fort Smith, AR | LTL | CWT | 14204 |   | 2510.24 | 440.42 | 2950.66 |   |
| 12/05/2025 | 483790 | Four Corners Transport | San Juan Excelsior &amp; Media | Cortez, CO | TL | TRUCK | 3325 | 1900 | 1640.00 | 326.56 | 1966.56 |   |
| 12/15/2025 | 483807 | Ozark Plains Freight | Kessler-Dunn Motor | Fort Smith, AR | LTL | CWT | 12710 |   | 2242.44 | 422.74 | 2665.18 |   |
| 12/19/2025 | 483953 | Four Corners Transport | San Juan Excelsior &amp; Media | Cortez, CO | TL | TRUCK | 3505 | 2003 | 1620.00 | 329.04 | 1949.04 |   |
| 12/22/2025 | 484065 | Ozark Plains Freight | Kessler-Dunn Motor | Fort Smith, AR | LTL | CWT | 12112 |   | 2095.03 | 389.58 | 2484.61 |   |
| 12/22/2025 | 484269 | Ozark Plains Freight | Kessler-Dunn Motor | Fort Smith, AR | LTL | CWT | 11549 |   | 2110.61 | 390.67 | 2501.28 |   |
| 12/26/2025 | 484488 | Four Corners Transport | San Juan Excelsior &amp; Media | Cortez, CO | TL | TRUCK | 3416 | 1952 | 1640.00 | 341.52 | 1981.52 |   |
| 01/05/2026 | 484643 | Ozark Plains Freight | Kessler-Dunn Motor | Fort Smith, AR | LTL | CWT | 15153 |   | 2734.79 | 520.24 | 3255.03 |   |
| 01/06/2026 | 484874 | Four Corners Transport | San Juan Excelsior &amp; Media | Cortez, CO | TL | TRUCK | 3885 | 2220 | 1620.00 | 326.68 | 1946.68 |   |
| 01/09/2026 | 485221 | Ozark Plains Freight | Kessler-Dunn Motor | Fort Smith, AR | LTL | CWT | 14024 |   | 2533.68 | 474.87 | 3008.55 |   |
| 01/15/2026 | 485572 | Four Corners Transport | San Juan Excelsior &amp; Media | Cortez, CO | TL | TRUCK | 4014 | 2294 | 1620.00 | 332.26 | 1952.26 |   |
| 01/16/2026 | 485793 | Four Corners Transport | San Juan Excelsior &amp; Media | Cortez, CO | TL | TRUCK | 3948 | 2256 | 1640.00 | 321.98 | 1961.98 |   |
| 01/19/2026 | 485828 | Ozark Plains Freight | Kessler-Dunn Motor | Fort Smith, AR | LTL | CWT | 15519 |   | 2680.42 | 549.08 | 3229.50 |   |
| 02/06/2026 | 486196 | Four Corners Transport | San Juan Excelsior &amp; Media | Cortez, CO | TL | TRUCK | 4370 | 2497 | 1595.00 | 287.80 | 1882.80 |   |
| 02/09/2026 | 486469 | Lone Star Hot Shot | Kessler-Dunn Motor | Fort Smith, AR | HOTSHOT | FLAT | 2900 |   | 2850.00 | 570.00 | 3420.00 | expedite, line down on 1/2 hp |
| 02/12/2026 | 486496 | Four Corners Transport | San Juan Excelsior &amp; Media | Cortez, CO | TL | TRUCK | 4002 | 2287 | 1620.00 | 338.87 | 1958.87 |   |
| 02/13/2026 | 486850 | Ozark Plains Freight | Kessler-Dunn Motor | Fort Smith, AR | LTL | CWT | 15959 |   | 2756.11 | 560.21 | 3316.32 |   |
| 02/13/2026 | 487223 | Four Corners Transport | San Juan Excelsior &amp; Media | Cortez, CO | TL | TRUCK | 4198 | 2399 | 1580.00 | 329.30 | 1909.30 |   |
| 02/16/2026 | 487513 | Ozark Plains Freight | Kessler-Dunn Motor | Fort Smith, AR | LTL | CWT | 15487 |   | 2739.49 | 501.07 | 3240.56 |   |
| 02/23/2026 | 487836 | Ozark Plains Freight | Kessler-Dunn Motor | Fort Smith, AR | LTL | CWT | 15955 |   | 2790.45 | 490.25 | 3280.70 |   |
| 03/12/2026 | 487853 | Ozark Plains Freight | Kessler-Dunn Motor | Fort Smith, AR | LTL | CWT | 26464 |   | 4660.47 | 903.37 | 5563.84 |   |
| 03/12/2026 | 488247 | Four Corners Transport | San Juan Excelsior &amp; Media | Cortez, CO | TL | TRUCK | 4277 | 2444 | 1595.00 | 300.86 | 1895.86 |   |
| 03/17/2026 | 488510 | Ozark Plains Freight | Kessler-Dunn Motor | Fort Smith, AR | LTL | CWT | 25481 |   | 4475.97 | 821.26 | 5297.23 |   |
| 03/23/2026 | 488535 | Four Corners Transport | San Juan Excelsior &amp; Media | Cortez, CO | TL | TRUCK | 4228 | 2416 | 1580.00 | 290.77 | 1870.77 |   |
| 03/24/2026 | 488786 | Ozark Plains Freight | Kessler-Dunn Motor | Fort Smith, AR | LTL | CWT | 24744 |   | 4249.27 | 829.80 | 5079.07 |   |
| 03/24/2026 | 489184 | Four Corners Transport | San Juan Excelsior &amp; Media | Cortez, CO | TL | TRUCK | 4316 | 2466 | 1620.00 | 310.82 | 1930.82 |   |
| 03/24/2026 | 489212 | Sky Harbor Air Cargo | Kessler-Dunn Motor | Fort Smith, AR | AIR | CWT | 820 |   | 2190.00 | 438.00 | 2628.00 | expedite |
| 04/08/2026 | 489241 | Four Corners Transport | San Juan Excelsior &amp; Media | Cortez, CO | TL | TRUCK | 3729 | 2131 | 1595.00 | 290.72 | 1885.72 |   |
| 04/13/2026 | 489651 | Ozark Plains Freight | Kessler-Dunn Motor | Fort Smith, AR | LTL | CWT | 13344 |   | 2386.43 | 438.82 | 2825.25 |   |
| 04/13/2026 | 489721 | Four Corners Transport | San Juan Excelsior &amp; Media | Cortez, CO | TL | TRUCK | 3990 | 2280 | 1580.00 | 318.14 | 1898.14 |   |
| 04/14/2026 | 489803 | Lone Star Hot Shot | San Juan Excelsior &amp; Media | Cortez, CO | HOTSHOT | FLAT | 510 | 290 | 1975.00 | 395.00 | 2370.00 | expedite, media after roof leak |
| 04/17/2026 | 490057 | Four Corners Transport | San Juan Excelsior &amp; Media | Cortez, CO | TL | TRUCK | 3768 | 2153 | 1580.00 | 293.15 | 1873.15 |   |
| 04/21/2026 | 490337 | Ozark Plains Freight | Las Cruces dealer | Las Cruces, NM | LTL | CWT | 640 |   | 188.50 | 37.70 | 226.20 | warranty return, 4 units |
| 04/24/2026 | 490674 | Ozark Plains Freight | Kessler-Dunn Motor | Fort Smith, AR | LTL | CWT | 13233 |   | 2315.64 | 447.97 | 2763.61 |   |
| 04/27/2026 | 490710 | Ozark Plains Freight | Kessler-Dunn Motor | Fort Smith, AR | LTL | CWT | 14707 |   | 2554.51 | 478.18 | 3032.69 |   |
| 05/08/2026 | 490803 | Ozark Plains Freight | Kessler-Dunn Motor | Fort Smith, AR | LTL | CWT | 13387 |   | 2392.01 | 488.26 | 2880.27 |   |
| 05/11/2026 | 490922 | Four Corners Transport | San Juan Excelsior &amp; Media | Cortez, CO | TL | TRUCK | 3607 | 2061 | 1580.00 | 313.09 | 1893.09 |   |
| 05/12/2026 | 491179 | Ozark Plains Freight | Roswell dealer | Roswell, NM | LTL | CWT | 480 |   | 231.00 | 46.20 | 277.20 | warranty return, 3 units |
| 05/13/2026 | 491207 | Ozark Plains Freight | Kessler-Dunn Motor | Fort Smith, AR | LTL | CWT | 12087 |   | 2102.32 | 374.16 | 2476.48 |   |
| 05/14/2026 | 491306 | Four Corners Transport | San Juan Excelsior &amp; Media | Cortez, CO | TL | TRUCK | 3500 | 2000 | 1595.00 | 313.49 | 1908.49 |   |
| 05/22/2026 | 491349 | Ozark Plains Freight | Kessler-Dunn Motor | Fort Smith, AR | LTL | CWT | 12537 |   | 2208.69 | 403.73 | 2612.42 |   |
| 05/25/2026 | 491516 | Four Corners Transport | San Juan Excelsior &amp; Media | Cortez, CO | TL | TRUCK | 3407 | 1947 | 1580.00 | 296.41 | 1876.41 |   |

## item\_master\_and\_stock.xlsx

[Open the file](inputs/item_master_and_stock.xlsx) · Excel workbook, 14 KB

**Sheet: Items**

| Hueco Basin Cooler Co.  -  Item master, purchased items and finished goods |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Run 06/08/2026 14:51   Std = FY26 standard material cost, loaded 09/01/2025 |   |   |   |   |   |   |   |   |
| Item | Description | Type | Stock UoM | Supplier | Status | Std wt (lb/UoM) | Cube (cu ft) | FY26 std (\$/UoM) |
| BLT-28 | V-belt, A36 | PUR | EA | Zaragoza Industrial Supply | A | 0.3 |   | 2.45 |
| BLT-35 | V-belt, A41 | PUR | EA | Zaragoza Industrial Supply | A | 0.3 |   | 2.7 |
| BLT-45 | V-belt, A48 | PUR | EA | Zaragoza Industrial Supply | A | 0.4 |   | 3.05 |
| BLT-55 | V-belt, A55 | PUR | EA | Zaragoza Industrial Supply | A | 0.4 |   | 3.45 |
| BLT-65 | V-belt, A62 | PUR | EA | Zaragoza Industrial Supply | A | 0.5 |   | 3.9 |
| BLT-80 | V-belt, B75 | PUR | EA | Zaragoza Industrial Supply | A | 0.8 |   | 6.8 |
| BPL-07 | Blower pulley, 7 in | PUR | EA | Trinity Air Wheel | A | 2 |   | 4.45 |
| BPL-09 | Blower pulley, 9 in | PUR | EA | Trinity Air Wheel | A | 3 |   | 6.1 |
| BPL-10 | Blower pulley, 10 in | PUR | EA | Trinity Air Wheel | A | 3.5 |   | 7.35 |
| BPL-12 | Blower pulley, 12 in | PUR | EA | Trinity Air Wheel | A | 4.4 |   | 9.2 |
| BRG-10 | Bearing, pillow block, 1 | PUR | EA | Trinity Air Wheel | A | 1.1 |   | 3.7 |
| BRG-34 | Bearing, pillow block, 3/4 | PUR | EA | Trinity Air Wheel | A | 0.8 |   | 2.85 |
| BWH-28 | Blower wheel, galv, size 28 | PUR | EA | Trinity Air Wheel | A | 6 |   | 15.1 |
| BWH-35 | Blower wheel, galv, size 35 | PUR | EA | Trinity Air Wheel | A | 8 |   | 18.05 |
| BWH-40 | Blower wheel, galv, size 40 | PUR | EA | Trinity Air Wheel | I | 9.5 |   | 20.35 |
| BWH-45 | Blower wheel, galv, size 45 | PUR | EA | Trinity Air Wheel | A | 11 |   | 22.6 |
| BWH-55 | Blower wheel, galv, size 55 | PUR | EA | Trinity Air Wheel | A | 14 |   | 27.4 |
| BWH-65 | Blower wheel, galv, size 65 | PUR | EA | Trinity Air Wheel | A | 18 |   | 33.5 |
| BWH-80 | Blower wheel, galv, size 80 | PUR | EA | Trinity Air Wheel | A | 31 |   | 61 |
| CLP-01 | Pad clip, spring | PUR | EA | Zaragoza Industrial Supply | A | 0.02 |   | 0.062 |
| CRD-01 | Cord and plug set, 115V 14/3 | PUR | EA | Alameda Wire &amp; Cord | A | 1.2 |   | 5.85 |
| CRD-02 | Whip, 230V 12/3 | PUR | EA | Alameda Wire &amp; Cord | A | 1.6 |   | 9.6 |
| CTN-28 | Carton, size 28 | PUR | EA | Ysleta Container | A | 5 |   | 6.35 |
| CTN-35 | Carton, size 35 | PUR | EA | Ysleta Container | A | 6 |   | 7.6 |
| CTN-45 | Carton, size 45 | PUR | EA | Ysleta Container | A | 8 |   | 9.45 |
| CTN-55 | Carton, size 55 | PUR | EA | Ysleta Container | A | 9 |   | 10.95 |
| CTN-65 | Carton, size 65 | PUR | EA | Ysleta Container | A | 11 |   | 13.2 |
| CTN-80 | Carton, size 80 | PUR | EA | Ysleta Container | A | 16 |   | 19.8 |
| DRN-01 | Overflow drain, nylon | PUR | EA | Bombas del Valle | A | 0.1 |   | 0.71 |
| DST-L | Water distributor, 3-4 way, large | PUR | EA | Bombas del Valle | A | 0.9 |   | 3.7 |
| DST-M | Distribution header, rigid media | PUR | EA | Bombas del Valle | A | 1.4 |   | 7.85 |
| DST-S | Water distributor, 3-4 way, small | PUR | EA | Bombas del Valle | A | 0.7 |   | 3.05 |
| FLV-01 | Float valve, brass stem | PUR | EA | Bombas del Valle | A | 0.3 |   | 2.62 |
| FOM-01 | Corner foam | PUR | EA | Ysleta Container | A | 0.1 |   | 0.34 |
| FST-10 | Screw, #10 hex washer TEK, galv | PUR | EA | Zaragoza Industrial Supply | A | 0.01 |   | 0.021 |
| GRL-28 | Grille, window unit, ABS | PUR | EA | Santa Teresa Molding | A | 2.5 |   | 9.4 |
| HDW-01 | Hardware bag, install | PUR | EA | Zaragoza Industrial Supply | A | 0.5 |   | 1.62 |
| JBX-01 | Junction box w/ cover | PUR | EA | Alameda Wire &amp; Cord | A | 0.8 |   | 2.28 |
| LBL-01 | Label set | PUR | EA | Cotton Street Press | A | 0.02 |   | 0.58 |
| MAN-01 | Owner manual | PUR | EA | Cotton Street Press | A | 0.1 |   | 0.47 |
| MED-45 | Rigid media, 34 x 36 x 8 | PUR | EA | San Juan Excelsior &amp; Media | A | 13 | 5.667 | 86.4 |
| MED-65 | Rigid media, 42 x 42 x 8 | PUR | EA | San Juan Excelsior &amp; Media | A | 19 | 8.167 | 124.5 |
| MED-80 | Rigid media, 54 x 46 x 8 | PUR | EA | San Juan Excelsior &amp; Media | A | 27 | 11.5 | 175.3 |
| MPL-A | Motor pulley, adj, 1/2 bore | PUR | EA | Trinity Air Wheel | A | 0.9 |   | 2.95 |
| MPL-B | Motor pulley, adj, 5/8 bore | PUR | EA | Trinity Air Wheel | A | 1.2 |   | 3.6 |
| MTR-10 | Motor, 1 hp 115V 2-spd | PUR | EA | Kessler-Dunn Motor | A | 41 |   | 107.6 |
| MTR-12 | Motor, 1/2 hp 115V 2-spd | PUR | EA | Kessler-Dunn Motor | A | 29 |   | 71.35 |
| MTR-13 | Motor, 1/3 hp 115V 1-spd | PUR | EA | Kessler-Dunn Motor | A | 24 |   | 59.8 |
| MTR-15 | Motor, 1-1/2 hp 230V 2-spd | PUR | EA | Kessler-Dunn Motor | A | 54 |   | 155.2 |
| MTR-25 | Motor, 1/4 hp 115V 1-spd | PUR | EA | Kessler-Dunn Motor | I | 21 |   | 54.1 |
| MTR-34 | Motor, 3/4 hp 115V 2-spd | PUR | EA | Kessler-Dunn Motor | A | 35 |   | 90.1 |
| PAD-28 | Aspen pad, 24 x 24 | PUR | EA | San Juan Excelsior &amp; Media | A | 1.1 | 0.75 | 4.02 |
| PAD-35 | Aspen pad, 27 x 30 | PUR | EA | San Juan Excelsior &amp; Media | A | 1.4 | 0.98 | 4.95 |
| PAD-40 | Aspen pad, 30 x 30 | PUR | EA | San Juan Excelsior &amp; Media | I | 1.6 | 1.12 | 5.4 |
| PAD-45 | Aspen pad, 33 x 32 | PUR | EA | San Juan Excelsior &amp; Media | A | 1.8 | 1.25 | 5.92 |
| PAD-55 | Aspen pad, 35 x 38 | PUR | EA | San Juan Excelsior &amp; Media | A | 2.3 | 1.55 | 7.22 |
| PAD-65 | Aspen pad, 41 x 40 | PUR | EA | San Juan Excelsior &amp; Media | A | 2.8 | 1.9 | 8.6 |

… (31 more rows in the original file)

**Sheet: On hand 8-31-26**

| Projected raw and purchased stock at close of 08/31/2026 |   |   |   |
|---|---|---|---|
| T. Black, warehouse, 06/05/2026. June-August receipts and builds already worked in. No WIP or finished units carried here. |   |   |   |
| Item | Stock UoM | Projected on hand | Remark |
| BLT-28 | EA | 66 |   |
| BLT-35 | EA | 84 |   |
| BLT-45 | EA | 204 |   |
| BLT-55 | EA | 100 |   |
| BLT-65 | EA | 125 |   |
| BLT-80 | EA | 16 |   |
| BPL-07 | EA | 139 |   |
| BPL-09 | EA | 231 |   |
| BPL-10 | EA | 91 |   |
| BPL-12 | EA | 152 |   |
| BRG-10 | EA | 483 |   |
| BRG-34 | EA | 791 |   |
| BWH-28 | EA | 59 |   |
| BWH-35 | EA | 85 |   |
| BWH-45 | EA | 199 |   |
| BWH-55 | EA | 88 |   |
| BWH-65 | EA | 129 |   |
| BWH-80 | EA | 16 |   |
| CLP-01 | EA | 12000 |   |
| CRD-01 | EA | 607 |   |
| CRD-02 | EA | 17 |   |
| CTN-28 | EA | 60 |   |
| CTN-35 | EA | 89 |   |
| CTN-45 | EA | 201 |   |
| CTN-55 | EA | 97 |   |
| CTN-65 | EA | 125 |   |
| CTN-80 | EA | 16 |   |
| DRN-01 | EA | 572 |   |
| DST-L | EA | 338 |   |
| DST-M | EA | 102 |   |
| DST-S | EA | 152 |   |
| FLV-01 | EA | 630 |   |
| FOM-01 | EA | 2564 |   |
| FST-10 | EA | 30000 |   |
| GRL-28 | EA | 58 |   |
| HDW-01 | EA | 660 |   |
| JBX-01 | EA | 598 |   |
| LBL-01 | EA | 607 |   |
| MAN-01 | EA | 610 |   |
| MED-45 | EA | 33 |   |
| MED-65 | EA | 44 |   |
| MED-80 | EA | 16 |   |
| MPL-A | EA | 386 |   |
| MPL-B | EA | 244 |   |
| MTR-10 | EA | 276 |   |
| MTR-12 | EA | 1095 | Includes the extra truck Bobby took in March ahead of the price change |
| MTR-13 | EA | 139 |   |
| MTR-15 | EA | 17 |   |
| MTR-34 | EA | 223 |   |
| PAD-28 | EA | 211 |   |
| PAD-35 | EA | 370 |   |
| PAD-45 | EA | 674 |   |
| PAD-55 | EA | 399 |   |
| PAD-65 | EA | 371 |   |
| PMP-10 | EA | 164 |   |
| PMP-20 | EA | 416 |   |
| PMP-30 | EA | 68 |   |

… (16 more rows in the original file)

## nest\_list\_rev\_H.xlsx

[Open the file](inputs/nest_list_rev_H.xlsx) · Excel workbook, 11 KB

**Sheet: Nest list**

| Nest list, rev H - turret and shear, galvanized parts |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| R. Hamilton, 02/17/2026. One part per nest, all from 48 x 120 stock. Skeleton and drop go to the scrap bin. |   |   |   |   |   |   |   |   |
| Add 2% sheets for start-up and rejects. Paint: Y = powder coated both sides, N = left galvanized. |   |   |   |   |   |   |   |   |
| Part no. | Description | Gauge | Stock item | Blank width (in) | Blank length (in) | Parts per sheet | Paint | Program |
| 28-110 | Bottom pan | 22 ga | STL-22G | 28 | 31 | 4 | Y | T4118 |
| 28-120 | Top panel | 24 ga | STL-24G | 24 | 27 | 8 | Y | T4121 |
| 28-130 | Corner post | 20 ga | STL-20G | 4.5 | 26 | 40 | Y | T4124 |
| 28-140 | Pad frame face, louvered | 26 ga | STL-26G | 24 | 24.5 | 8 | Y | T4127 |
| 28-145 | Pad frame trough | 26 ga | STL-26G | 5 | 24 | 48 | N | T4130 |
| 28-150 | Blower housing side | 24 ga | STL-24G | 18 | 18 | 12 | N | T4133 |
| 28-160 | Blower housing wrap | 26 ga | STL-26G | 12 | 61.25 | 4 | N | T4136 |
| 28-170 | Motor mount | 18 ga | STL-18G | 10 | 14 | 36 | N | T4139 |
| 28-180 | Blower support rail | 18 ga | STL-18G | 4 | 22 | 60 | N | T4142 |
| 28-190 | Discharge collar | 22 ga | STL-22G | 6 | 56 | 16 | N | T4145 |
| 28-200 | Side panel, discharge | 24 ga | STL-24G | 26 | 26.5 | 4 | Y | T4148 |
| 35-110 | Bottom pan | 22 ga | STL-22G | 34 | 34 | 3 | Y | T4151 |
| 35-120 | Top panel | 24 ga | STL-24G | 30 | 30 | 4 | Y | T4154 |
| 35-130 | Corner post | 20 ga | STL-20G | 4.5 | 32 | 30 | Y | T4157 |
| 35-140 | Pad frame face, louvered | 26 ga | STL-26G | 27 | 30.5 | 4 | Y | T4160 |
| 35-145 | Pad frame trough | 26 ga | STL-26G | 5 | 27 | 36 | N | T4163 |
| 35-150 | Blower housing side | 24 ga | STL-24G | 20 | 20 | 12 | N | T4166 |
| 35-160 | Blower housing wrap | 26 ga | STL-26G | 14 | 68 | 3 | N | T4169 |
| 35-170 | Motor mount | 18 ga | STL-18G | 10 | 14 | 36 | N | T4172 |
| 35-180 | Blower support rail | 18 ga | STL-18G | 4 | 28 | 48 | N | T4175 |
| 35-190 | Discharge collar | 22 ga | STL-22G | 6 | 64 | 8 | N | T4178 |
| 35-200 | Side panel, discharge | 24 ga | STL-24G | 29 | 32.5 | 4 | Y | T4181 |
| 45-110 | Bottom pan | 22 ga | STL-22G | 40 | 40 | 3 | Y | T4184 |
| 45-120 | Top panel | 24 ga | STL-24G | 36 | 36 | 3 | Y | T4187 |
| 45-130 | Corner post | 20 ga | STL-20G | 4.5 | 34 | 30 | Y | T4190 |
| 45-140 | Pad frame face, louvered | 26 ga | STL-26G | 32.5 | 33 | 3 | Y | T4193 |
| 45-145 | Pad frame trough | 26 ga | STL-26G | 5 | 33 | 27 | N | T4196 |
| 45-150 | Blower housing side | 24 ga | STL-24G | 23 | 23 | 10 | N | T4199 |
| 45-160 | Blower housing wrap | 26 ga | STL-26G | 16 | 78.25 | 3 | N | T4202 |
| 45-170 | Motor mount | 18 ga | STL-18G | 10 | 14 | 36 | N | T4205 |
| 45-180 | Blower support rail | 18 ga | STL-18G | 4 | 34 | 36 | N | T4208 |
| 45-190 | Discharge collar | 22 ga | STL-22G | 6 | 74 | 8 | N | T4211 |
| 45-200 | Side panel, discharge | 24 ga | STL-24G | 34.5 | 35 | 3 | Y | T4214 |
| 55-110 | Bottom pan | 22 ga | STL-22G | 42 | 42 | 2 | Y | T4217 |
| 55-120 | Top panel | 24 ga | STL-24G | 38 | 38 | 3 | Y | T4220 |
| 55-130 | Corner post | 20 ga | STL-20G | 4.5 | 40 | 30 | Y | T4223 |
| 55-140 | Pad frame face, louvered | 26 ga | STL-26G | 35 | 38.5 | 3 | Y | T4226 |
| 55-145 | Pad frame trough | 26 ga | STL-26G | 5 | 35 | 27 | N | T4229 |
| 55-150 | Blower housing side | 24 ga | STL-24G | 24 | 24 | 10 | N | T4232 |
| 55-160 | Blower housing wrap | 26 ga | STL-26G | 18 | 81.5 | 2 | N | T4235 |
| 55-170 | Motor mount | 18 ga | STL-18G | 10 | 14 | 36 | N | T4238 |
| 55-180 | Blower support rail | 18 ga | STL-18G | 4 | 36 | 36 | N | T4241 |
| 55-190 | Discharge collar | 22 ga | STL-22G | 6 | 80 | 8 | N | T4244 |
| 55-200 | Side panel, discharge | 24 ga | STL-24G | 37 | 40.5 | 3 | Y | T4247 |
| 65-110 | Bottom pan | 22 ga | STL-22G | 48 | 48 | 2 | Y | T4250 |
| 65-120 | Top panel | 24 ga | STL-24G | 44 | 44 | 2 | Y | T4253 |
| 65-130 | Corner post | 20 ga | STL-20G | 4.5 | 42 | 26 | Y | T4256 |
| 65-140 | Pad frame face, louvered | 26 ga | STL-26G | 40.5 | 41 | 2 | Y | T4259 |
| 65-145 | Pad frame trough | 26 ga | STL-26G | 5 | 41 | 24 | N | T4262 |
| 65-150 | Blower housing side | 24 ga | STL-24G | 28 | 28 | 4 | N | T4265 |
| 65-160 | Blower housing wrap | 26 ga | STL-26G | 20 | 95.25 | 2 | N | T4268 |
| 65-170 | Motor mount | 18 ga | STL-18G | 10 | 14 | 36 | N | T4271 |
| 65-180 | Blower support rail | 18 ga | STL-18G | 4 | 42 | 30 | N | T4274 |
| 65-190 | Discharge collar | 22 ga | STL-22G | 6 | 92 | 8 | N | T4277 |
| 65-200 | Side panel, discharge | 24 ga | STL-24G | 42.5 | 43 | 2 | Y | T4280 |
| 80-150 | Blower housing side | 24 ga | STL-24G | 33 | 33 | 3 | N | T4283 |

… (27 more rows in the original file)

## po\_receipts\_FY26.csv

[Open the file](inputs/po_receipts_FY26.csv) · CSV table, 50 KB

| RECEIPT\_DATE | PO\_NO | SUPPLIER | ITEM | QTY\_RECEIVED | QTY\_UOM | UNIT\_PRICE | PRICE\_UOM | ORDER\_TYPE | EXTENDED | REMARK |
|---|---|---|---|---|---|---|---|---|---|---|
| 09/03/2025 | P26111 | Valverde Pallet | SKD-L | 227 | EA | 7.75 | EA | STD | 1759.25 |   |
| 09/03/2025 | P26111 | Valverde Pallet | SKD-S | 343 | EA | 5.5 | EA | STD | 1886.50 |   |
| 09/03/2025 | P26115 | Zaragoza Industrial Supply | BLT-28 | 65 | EA | 2.41 | EA | STD | 156.65 |   |
| 09/03/2025 | P26115 | Zaragoza Industrial Supply | BLT-35 | 82 | EA | 2.66 | EA | STD | 218.12 |   |
| 09/03/2025 | P26115 | Zaragoza Industrial Supply | BLT-45 | 196 | EA | 3.01 | EA | STD | 589.96 |   |
| 09/03/2025 | P26115 | Zaragoza Industrial Supply | BLT-55 | 93 | EA | 3.4 | EA | STD | 316.20 |   |
| 09/03/2025 | P26115 | Zaragoza Industrial Supply | BLT-65 | 121 | EA | 3.85 | EA | STD | 465.85 |   |
| 09/03/2025 | P26115 | Zaragoza Industrial Supply | BLT-80 | 13 | EA | 6.7 | EA | STD | 87.10 |   |
| 09/03/2025 | P26115 | Zaragoza Industrial Supply | CLP-01 | 12000 | EA | 0.061 | EA | STD | 732.00 |   |
| 09/03/2025 | P26115 | Zaragoza Industrial Supply | FST-10 | 30000 | EA | 0.0205 | EA | STD | 615.00 |   |
| 09/03/2025 | P26115 | Zaragoza Industrial Supply | HDW-01 | 570 | EA | 1.6 | EA | STD | 912.00 |   |
| 09/03/2025 | P26115 | Zaragoza Industrial Supply | SEA-01 | 144 | TUBE | 4.8 | TUBE | STD | 691.20 |   |
| 09/04/2025 | P26119 | Alameda Wire &amp; Cord | CRD-01 | 557 | EA | 5.79 | EA | STD | 3225.03 |   |
| 09/04/2025 | P26119 | Alameda Wire &amp; Cord | CRD-02 | 13 | EA | 9.52 | EA | STD | 123.76 |   |
| 09/04/2025 | P26119 | Alameda Wire &amp; Cord | JBX-01 | 570 | EA | 2.25 | EA | STD | 1282.50 |   |
| 09/04/2025 | P26119 | Alameda Wire &amp; Cord | SWT-01 | 65 | EA | 4.3 | EA | STD | 279.50 |   |
| 09/04/2025 | P26123 | Santa Teresa Molding | GRL-28 | 65 | EA | 9.4 | EA | STD | 611.00 |   |
| 09/08/2025 | P26125 | Bombas del Valle | DRN-01 | 600 | EA | 0.709 | EA | STD | 425.40 |   |
| 09/08/2025 | P26125 | Bombas del Valle | DST-L | 349 | EA | 3.69 | EA | STD | 1287.81 |   |
| 09/08/2025 | P26125 | Bombas del Valle | DST-M | 74 | EA | 7.76 | EA | STD | 574.24 |   |
| 09/08/2025 | P26125 | Bombas del Valle | DST-S | 147 | EA | 3.02 | EA | STD | 443.94 |   |
| 09/08/2025 | P26125 | Bombas del Valle | FLV-01 | 600 | EA | 2.62 | EA | STD | 1572.00 |   |
| 09/08/2025 | P26125 | Bombas del Valle | PMP-10 | 147 | EA | 8.96 | EA | STD | 1317.12 |   |
| 09/08/2025 | P26125 | Bombas del Valle | PMP-20 | 376 | EA | 11.35 | EA | STD | 4267.60 |   |
| 09/08/2025 | P26125 | Bombas del Valle | PMP-30 | 47 | EA | 24.14 | EA | STD | 1134.58 |   |
| 09/08/2025 | P26126 | Franklin Range Steel Service | STL-22G | 16760 | LB | 54.55 | CWT | STD | 9142.58 |   |
| 09/08/2025 | P26127 | San Juan Excelsior &amp; Media | MED-45 | 28 | EA | 82.45 | EA | STD | 2308.60 |   |
| 09/08/2025 | P26127 | San Juan Excelsior &amp; Media | MED-65 | 36 | EA | 118.83 | EA | STD | 4277.88 |   |
| 09/08/2025 | P26127 | San Juan Excelsior &amp; Media | MED-80 | 14 | EA | 167.33 | EA | STD | 2342.62 |   |
| 09/08/2025 | P26127 | San Juan Excelsior &amp; Media | PAD-28 | 209 | EA | 3.27 | EA | STD | 683.43 |   |
| 09/08/2025 | P26127 | San Juan Excelsior &amp; Media | PAD-35 | 318 | EA | 3.99 | EA | STD | 1268.82 |   |
| 09/08/2025 | P26127 | San Juan Excelsior &amp; Media | PAD-45 | 659 | EA | 4.74 | EA | STD | 3123.66 |   |
| 09/08/2025 | P26127 | San Juan Excelsior &amp; Media | PAD-55 | 363 | EA | 5.75 | EA | STD | 2087.25 |   |
| 09/08/2025 | P26127 | San Juan Excelsior &amp; Media | PAD-65 | 343 | EA | 6.78 | EA | STD | 2325.54 |   |
| 09/08/2025 | P26128 | Ysleta Container | CTN-28 | 65 | EA | 6.34 | EA | STD | 412.10 |   |
| 09/08/2025 | P26128 | Ysleta Container | CTN-35 | 82 | EA | 7.59 | EA | STD | 622.38 |   |
| 09/08/2025 | P26128 | Ysleta Container | CTN-45 | 196 | EA | 9.45 | EA | STD | 1852.20 |   |
| 09/08/2025 | P26128 | Ysleta Container | CTN-55 | 93 | EA | 10.94 | EA | STD | 1017.42 |   |
| 09/08/2025 | P26128 | Ysleta Container | CTN-65 | 121 | EA | 13.19 | EA | STD | 1595.99 |   |
| 09/08/2025 | P26128 | Ysleta Container | CTN-80 | 13 | EA | 19.78 | EA | STD | 257.14 |   |
| 09/08/2025 | P26128 | Ysleta Container | FOM-01 | 2500 | EA | 0.337 | EA | STD | 842.50 |   |
| 09/12/2025 | P26129 | Franklin Range Steel Service | STL-20G | 6035 | LB | 54.05 | CWT | STD | 3261.92 |   |
| 09/15/2025 | P26133 | Cotton Street Press | LBL-01 | 750 | EA | 0.57 | EA | STD | 427.50 |   |
| 09/15/2025 | P26133 | Cotton Street Press | MAN-01 | 750 | EA | 0.46 | EA | STD | 345.00 |   |
| 09/15/2025 | P26136 | Llano Powder Coatings | PWD-T10 | 2250 | LB | 3.98 | LB | STD | 8955.00 |   |
| 09/16/2025 | P26138 | Trinity Air Wheel | BPL-07 | 147 | EA | 4.41 | EA | STD | 648.27 |   |
| 09/16/2025 | P26138 | Trinity Air Wheel | BPL-09 | 196 | EA | 6.04 | EA | STD | 1183.84 |   |
| 09/16/2025 | P26138 | Trinity Air Wheel | BPL-10 | 93 | EA | 7.28 | EA | STD | 677.04 |   |
| 09/16/2025 | P26138 | Trinity Air Wheel | BPL-12 | 134 | EA | 9.15 | EA | STD | 1226.10 |   |
| 09/16/2025 | P26138 | Trinity Air Wheel | BRG-10 | 454 | EA | 3.69 | EA | STD | 1675.26 |   |
| 09/16/2025 | P26138 | Trinity Air Wheel | BRG-34 | 686 | EA | 2.83 | EA | STD | 1941.38 |   |
| 09/16/2025 | P26138 | Trinity Air Wheel | BWH-28 | 65 | EA | 15.85 | EA | STD | 1030.25 |   |
| 09/16/2025 | P26138 | Trinity Air Wheel | BWH-35 | 82 | EA | 19.0 | EA | STD | 1558.00 |   |
| 09/16/2025 | P26138 | Trinity Air Wheel | BWH-45 | 196 | EA | 23.78 | EA | STD | 4660.88 |   |
| 09/16/2025 | P26138 | Trinity Air Wheel | BWH-55 | 93 | EA | 28.75 | EA | STD | 2673.75 |   |
| 09/16/2025 | P26138 | Trinity Air Wheel | BWH-65 | 121 | EA | 35.34 | EA | STD | 4276.14 |   |
| 09/16/2025 | P26138 | Trinity Air Wheel | BWH-80 | 13 | EA | 63.41 | EA | STD | 824.33 |   |
| 09/16/2025 | P26138 | Trinity Air Wheel | MPL-A | 343 | EA | 2.92 | EA | STD | 1001.56 |   |
| 09/16/2025 | P26138 | Trinity Air Wheel | MPL-B | 227 | EA | 3.54 | EA | STD | 803.58 |   |

… (618 more rows in the original file)

## steel\_offer\_FR-26-0718.pdf

[Open the file](inputs/steel_offer_FR-26-0718.pdf) · PDF, 3 KB

```
Franklin Range Steel Service, Inc.
4410 Doniphan Drive, El Paso, TX 79922  |  915-555-0142
June 3, 2026     Quote FR-26-0718
Hueco Basin Cooler Co.
1180 Horizon Industrial Pkwy
El Paso, TX 79928
Attention: Bobby Freeman
Galvanized sheet, program year September 1, 2026 to August 31, 2027
Bobby, here are the two ways we can write next year. Same material and same service on both: ASTM A653 CS
Type B, G90, chem treat, 48 x 120, cut to length in our shop and delivered to your dock.
Option A, index. Base price each month is the Sunbelt hot-dip galvanized monthly average for the month before
we ship. This is how we have billed you since 2024. No volume commitment.
Option B, fixed base. Base price $54.75 per cwt on every shipment in the program year. You commit to take
1,550,000 lb between September 1 and August 31, all gauges together. Any shortfall at August 31 is billed at
$12.00 per cwt on the pounds not taken. Pounds over the commitment ship at the same fixed base.
Extras, $ per cwt, both options
Gauge
Gauge extra
G90 coating
Cut to length and delivery
18 ga
1.80
2.75
2.40
20 ga
2.10
2.75
2.40
22 ga
2.60
2.75
2.40
24 ga
3.40
2.75
2.40
26 ga
4.90
2.75
2.40
All sheet is billed on actual scale weight. We release once a month or more often, as you need it. Terms net 30.
Small lots and other widths quoted on request.
Option B is open until 5:00 p.m. June 30, 2026. After that it depends on what the mill will give us. If you pick B,
sign and send back this page. If we do not hear from you we keep going on Option A.
Steven Brown
Account manager
Option accepted: A ____ B ____     Signed ______________________    Date ____________
```

## sunbelt\_metals\_bulletin\_2026-06.pdf

[Open the file](inputs/sunbelt_metals_bulletin_2026-06.pdf) · PDF, 4 KB

```
Sunbelt Metal Buyers Bulletin
Member issue 2026-06, published June 5, 2026. For members of the cooperative only.
Hot-dip galvanized sheet, base, monthly average, $ per cwt FOB mill
Month
$/cwt
Month
$/cwt
Month
$/cwt
Sep 2024
46.10
Apr 2025
49.35
Nov 2025
48.70
Oct 2024
45.60
May 2025
48.60
Dec 2025
49.55
Nov 2024
46.35
Jun 2025
47.75
Jan 2026
50.40
Dec 2024
47.20
Jul 2025
47.10
Feb 2026
51.10
Jan 2025
47.90
Aug 2025
46.80
Mar 2026
51.35
Feb 2025
48.85
Sep 2025
46.95
Apr 2026
50.90
Mar 2025
49.70
Oct 2025
47.60
May 2026
50.45
May averaged $50.45, down 45 cents from April. Lead times at the southern mills are five to six weeks, against
seven in March. Service center stocks are 2.4 months, about normal for this time of year.
Outlook, monthly average, $ per cwt
Month
Low
Base
High
Jun 2026
49.60
50.20
51.00
Jul 2026
48.78
49.80
51.22
Aug 2026
48.61
50.05
52.09
Sep 2026
49.09
50.95
53.61
Oct 2026
50.42
52.70
55.98
Nov 2026
52.40
55.10
59.00
Dec 2026
54.48
57.60
62.12
Jan 2027
55.86
59.40
64.54
Feb 2027
56.14
60.10
65.86
Mar 2027
54.52
58.90
65.28
Apr 2027
50.90
55.70
62.70
May 2027
46.90
52.10
59.70
Jun 2027
44.60
49.80
57.40
Jul 2027
43.50
48.70
56.30
Aug 2027
43.20
48.40
56.00
Base case. Summer is soft. We expect the fourth quarter to tighten as two galvanizing lines go down for planned
work in October and November and buyers restock for spring. Prices should top out in January and February and
give it back by summer as the lines return and imports land. Over the last eight issues, the base case for the
period four to nine months out has missed by an average of 5 percent, about as often high as low.
High case. The outages run long or zinc goes up with them. Low case. Construction starts stay weak and mills
chase orders.
The low and high columns are the editors' view of a one-in-six chance on each side. They are not a forward price and nobody is
offering to sell at them.
```

## supplier\_quotes\_FY27.pdf

[Open the file](inputs/supplier_quotes_FY27.pdf) · PDF, 10 KB

```
--- page 1 of 4 ---
Kessler-Dunn Motor Company
2900 Wheeler Avenue, Fort Smith, AR 72901  |  479-555-0118
May 27, 2026
Hueco Basin Cooler Co.
1180 Horizon Industrial Pkwy
El Paso, TX 79928
Evaporative cooler motors, program year September 1, 2026 to August 31, 2027
Your item
Our number
Description
Price each ($)
MTR-13
KD5K433E
Motor, 1/3 hp 115V 1-spd
57.20
MTR-12
KD5K512T
Motor, 1/2 hp 115V 2-spd
68.40
MTR-34
KD5K734T
Motor, 3/4 hp 115V 2-spd
86.75
MTR-10
KD5K110T
Motor, 1 hp 115V 2-spd
103.90
MTR-15
KD6K152T
Motor, 1-1/2 hp 230V 2-spd
151.60
Prices above hold for shipments through December 31, 2026. Shipments on and after January 1, 2027 carry an
increase of 5.5 percent on every model. Copper and lamination steel are the reason.
Volume credit. When your net invoiced motor purchases for the program year reach $800,000, we credit 4.0
percent on all of them, back to the first dollar. The credit is issued in October after the year closes. Freight is not
counted. Purchases are counted by ship date.
FOB Fort Smith. Freight prepaid and added. Standard pack is 36 to the pallet for 1/3 and 1/2 hp, 24 for the rest,
and we will mix pallets. Lead time three weeks. Terms net 45.
We have valued your business since 2011 and look forward to next year.
Joseph Bell
Regional sales

--- page 2 of 4 ---
Trinity Air Wheel, Inc.
Fort Worth, TX  |  817-555-0173  |  Quotation 61184-R1  |  May 29, 2026
For Hueco Basin Cooler Co., attn. purchasing. Firm September 1, 2026 to August 31, 2027. Delivered El Paso,
freight included. Net 30.
Galvanized blower wheels, price each ($), by pieces on one release
Item
Description
1 to 599
600 to 1,199
1,200 and up
BWH-28
Blower wheel, galv, size 28
17.90
16.60
15.40
BWH-35
Blower wheel, galv, size 35
21.50
19.90
18.45
BWH-45
Blower wheel, galv, size 45
26.80
24.90
23.10
BWH-55
Blower wheel, galv, size 55
32.40
30.10
27.90
BWH-65
Blower wheel, galv, size 65
39.90
37.00
34.30
BWH-80
Blower wheel, galv, size 80
71.50
66.40
61.90
All wheel sizes on the release count together toward the break. The break applies to that release only. One release a month.
Shafts, bearings, pulleys, price each ($)
Item
Description
Each
SHF-28
Shaft, 3/4 x 18
4.30
SHF-45
Shaft, 3/4 x 23
5.15
SHF-55
Shaft, 1 x 26
7.70
SHF-65
Shaft, 1 x 29
8.40
SHF-80
Shaft, 1 x 36
10.65
BRG-34
Bearing, pillow block, 3/4
2.95
BRG-10
Bearing, pillow block, 1
3.85
BPL-07
Blower pulley, 7 in
4.60
BPL-09
Blower pulley, 9 in
6.30
BPL-10
Blower pulley, 10 in
7.60
BPL-12
Blower pulley, 12 in
9.55
MPL-A
Motor pulley, adj, 1/2 bore
3.05
MPL-B
Motor pulley, adj, 5/8 bore
3.70
Direct-drive plug fan with electronic motor, mounted and balanced (new, for your ECO 26-14), price each
($)
Item
Description
Each
FDD-45
Plug fan and motor assembly, 115V, M45
206.00
FDD-65
Plug fan and motor assembly, 115V, M65
268.00
FDD-80
Plug fan and motor assembly, 230V, M80
384.00
First shipment of plug fans can be made the week of November 30, 2026. Wheel breaks do not include plug fans.

--- page 3 of 4 ---
San Juan Excelsior & Media
Cortez, CO 81321  |  970-555-0126
Price sheet no. 27-14    June 1, 2026
Hueco Basin Cooler Co., El Paso. Good for orders shipped September 1, 2026 through August 31, 2027. FOB
our dock, Cortez. Freight collect or we will arrange the truck and bill it through.
Item
Description
Price each ($)
PAD-28
Aspen pad, 24 x 24, shredded aspen in poly net
3.42
PAD-35
Aspen pad, 27 x 30, shredded aspen in poly net
4.18
PAD-45
Aspen pad, 33 x 32, shredded aspen in poly net
4.96
PAD-55
Aspen pad, 35 x 38, shredded aspen in poly net
6.02
PAD-65
Aspen pad, 41 x 40, shredded aspen in poly net
7.10
Rigid cellulose media, 45/15 flute, 8 in deep, cut to size and edge coated: $15.20 per cubic foot of finished
block, all sizes. Your sizes: 34 x 36 x 8 (MED-45), 42 x 42 x 8 (MED-65), 54 x 46 x 8 (MED-80).
Pads are baled and the media is crated. Both fill the trailer long before they make weight. Terms 1 percent 10,
net 30.
Bombas del Valle, S.A. de C.V.
Parque Industrial, Cd. Juárez, Chih.  |  Cotización 2026-0447  |  May 22, 2026
All prices U.S. dollars, delivered your dock El Paso, duty and broker paid by us. Firm for shipments September
2026 to August 2027.
Item
Description
Price each ($)
PMP-10
Pump, 115V, 300 gph
9.35
PMP-20
Pump, 115V, 550 gph
11.85
PMP-30
Pump, 115V, 1,100 gph
25.20
DST-S
Water distributor, 3-4 way, small
3.15
DST-L
Water distributor, 3-4 way, large
3.85
DST-M
Distribution header, rigid media
8.10
FLV-01
Float valve, brass stem
2.74
DRN-01
Overflow drain, nylon
0.74

--- page 4 of 4 ---
Ysleta Container Corp.
El Paso, TX  |  915-555-0187  |  Quote 11902  |  June 2, 2026
Printed RSC cartons, 275# double wall, and corner foam. Delivered. Firm 12 months from September 1, 2026. 2
percent 10, net 30.
Item
Description
Price each ($)
CTN-28
Carton, size 28
6.62
CTN-35
Carton, size 35
7.92
CTN-45
Carton, size 45
9.86
CTN-55
Carton, size 55
11.42
CTN-65
Carton, size 65
13.77
CTN-80
Carton, size 80
20.65
FOM-01
Corner foam
0.352
Llano Powder Coatings
Grand Prairie, TX  |  972-555-0160  |  Quote L-5530  |  June 4, 2026
S65 Superdurable polyester, desert tan (your item PWD-S65): $3.62 per lb, releases of 1,000 lb and up,
delivered, 55 lb drums. Firm September 1, 2026 to August 31, 2027. Final price on T10 for the balance of your
current year stays at $3.98 per lb.
Technical data, S65
Property
Value
Chemistry
Superdurable polyester, TGIC-free
Specific gravity
1.68 +/- 0.03
Recommended film
2.0 to 3.0 mils
Cure
10 min at 390 F metal temperature
Gloss, 60 degree
35 +/- 5
Salt spray, ASTM B117
1,500 h over G90 with pretreatment
Shelf life
12 months below 80 F
```

## usage\_vs\_bill\_FY26.xlsx

[Open the file](inputs/usage_vs_bill_FY26.xlsx) · Excel workbook, 15 KB

**Sheet: Usage by month**

| Material usage against bill, FY26 September to May |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Std = units built x bill quantity, loss % included, steel converted at the item master weight. Actual = opening stock + receipts - closing stock (steel and powder by billed and scale pounds). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Description | UoM | Line | Sep-25 | Oct-25 | Nov-25 | Dec-25 | Jan-26 | Feb-26 | Mar-26 | Apr-26 | May-26 | FY26 YTD |
| STL-18G | Sheet, galv G90, 18 ga, 48 x 120 | LB | Std | 3407 | 3787 | 4204 | 5552 | 7330 | 8841 | 9020 | 9448 | 8312 | 59901 |
| STL-18G | Sheet, galv G90, 18 ga, 48 x 120 | LB | Actual | 3657 | 4076 | 4552 | 5951 | 7952 | 9548 | 9737 | 10216 | 8910 | 64599 |
|   |   |   | Var % | 0.0734 | 0.0763 | 0.0828 | 0.0719 | 0.0849 | 0.08 | 0.0795 | 0.0813 | 0.0719 | 0.0784 |
| STL-20G | Sheet, galv G90, 20 ga, 48 x 120 | LB | Std | 5122 | 5523 | 6120 | 7901 | 10140 | 12115 | 12343 | 12835 | 11463 | 83562 |
| STL-20G | Sheet, galv G90, 20 ga, 48 x 120 | LB | Actual | 5619 | 6118 | 6768 | 8743 | 11250 | 13337 | 13567 | 14268 | 12582 | 92252 |
|   |   |   | Var % | 0.097 | 0.1077 | 0.1059 | 0.1066 | 0.1095 | 0.1009 | 0.0992 | 0.1116 | 0.0976 | 0.104 |
| STL-22G | Sheet, galv G90, 22 ga, 48 x 120 | LB | Std | 13301 | 14770 | 16335 | 21573 | 28526 | 34416 | 35183 | 36696 | 32281 | 233081 |
| STL-22G | Sheet, galv G90, 22 ga, 48 x 120 | LB | Actual | 14956 | 16632 | 18480 | 24110 | 32158 | 38460 | 39524 | 41320 | 36465 | 262105 |
|   |   |   | Var % | 0.1244 | 0.1261 | 0.1313 | 0.1176 | 0.1273 | 0.1175 | 0.1234 | 0.126 | 0.1296 | 0.1245 |
| STL-24G | Sheet, galv G90, 24 ga, 48 x 120 | LB | Std | 19484 | 20819 | 23012 | 29451 | 37157 | 44301 | 45300 | 46765 | 42248 | 308537 |
| STL-24G | Sheet, galv G90, 24 ga, 48 x 120 | LB | Actual | 22423 | 24195 | 26521 | 34064 | 43323 | 51560 | 52155 | 53787 | 48610 | 356638 |
|   |   |   | Var % | 0.1508 | 0.1622 | 0.1525 | 0.1566 | 0.1659 | 0.1639 | 0.1513 | 0.1502 | 0.1506 | 0.1559 |
| STL-26G | Sheet, galv G90, 26 ga, 48 x 120 | LB | Std | 23243 | 26317 | 29330 | 39632 | 52935 | 64961 | 66285 | 69775 | 60538 | 433016 |
| STL-26G | Sheet, galv G90, 26 ga, 48 x 120 | LB | Actual | 28116 | 31503 | 35480 | 47957 | 64064 | 78749 | 80014 | 84453 | 72984 | 523320 |
|   |   |   | Var % | 0.2097 | 0.1971 | 0.2097 | 0.2101 | 0.2102 | 0.2123 | 0.2071 | 0.2104 | 0.2056 | 0.2085 |
| PWD-T10 | Powder coat, desert tan, TGIC polyester T10 | LB | Std | 1721 | 1899 | 2107 | 2770 | 3618 | 4376 | 4473 | 4664 | 4116 | 29744 |
| PWD-T10 | Powder coat, desert tan, TGIC polyester T10 | LB | Actual | 2003 | 2182 | 2446 | 3246 | 4186 | 6238 | 5152 | 5407 | 4778 | 35638 |
|   |   |   | Var % | 0.1639 | 0.149 | 0.1609 | 0.1718 | 0.157 | 0.4255 | 0.1518 | 0.1593 | 0.1608 | 0.1982 |
| PAD-28 | Aspen pad, 24 x 24 | EA | Std | 156 | 199 | 214 | 263 | 398 | 453 | 468 | 511 | 435 | 3097 |
| PAD-28 | Aspen pad, 24 x 24 | EA | Actual | 164 | 208 | 224 | 275 | 418 | 478 | 490 | 537 | 456 | 3250 |
|   |   |   | Var % | 0.0513 | 0.0452 | 0.0467 | 0.0456 | 0.0503 | 0.0552 | 0.047 | 0.0509 | 0.0483 | 0.0494 |
| PAD-35 | Aspen pad, 27 x 30 | EA | Std | 277 | 303 | 328 | 471 | 662 | 795 | 778 | 820 | 693 | 5127 |
| PAD-35 | Aspen pad, 27 x 30 | EA | Actual | 290 | 319 | 343 | 495 | 699 | 831 | 818 | 858 | 728 | 5381 |
|   |   |   | Var % | 0.0469 | 0.0528 | 0.0457 | 0.051 | 0.0559 | 0.0453 | 0.0514 | 0.0463 | 0.0505 | 0.0495 |
| PAD-45 | Aspen pad, 33 x 32 | EA | Std | 548 | 627 | 734 | 1022 | 1337 | 1619 | 1644 | 1770 | 1567 | 10868 |
| PAD-45 | Aspen pad, 33 x 32 | EA | Actual | 573 | 659 | 774 | 1069 | 1401 | 1693 | 1718 | 1863 | 1653 | 11403 |
|   |   |   | Var % | 0.0456 | 0.051 | 0.0545 | 0.046 | 0.0479 | 0.0457 | 0.045 | 0.0525 | 0.0549 | 0.0492 |
| PAD-55 | Aspen pad, 35 x 38 | EA | Std | 285 | 346 | 358 | 460 | 695 | 810 | 869 | 859 | 745 | 5427 |
| PAD-55 | Aspen pad, 35 x 38 | EA | Actual | 299 | 363 | 375 | 481 | 734 | 850 | 915 | 899 | 778 | 5694 |
|   |   |   | Var % | 0.0491 | 0.0491 | 0.0475 | 0.0457 | 0.0561 | 0.0494 | 0.0529 | 0.0466 | 0.0443 | 0.0492 |
| PAD-65 | Aspen pad, 41 x 40 | EA | Std | 300 | 326 | 369 | 503 | 615 | 834 | 839 | 901 | 760 | 5447 |
| PAD-65 | Aspen pad, 41 x 40 | EA | Actual | 312 | 341 | 387 | 527 | 646 | 877 | 885 | 948 | 799 | 5722 |
|   |   |   | Var % | 0.04 | 0.046 | 0.0488 | 0.0477 | 0.0504 | 0.0516 | 0.0548 | 0.0522 | 0.0513 | 0.0505 |
| MED-45 | Rigid media, 34 x 36 x 8 | EA | Std | 30 | 28 | 31 | 32 | 34 | 40 | 36 | 41 | 36 | 308 |
| MED-45 | Rigid media, 34 x 36 x 8 | EA | Actual | 30 | 28 | 31 | 32 | 34 | 40 | 67 | 41 | 36 | 339 |
|   |   |   | Var % | 0 | 0 | 0 | 0 | 0 | 0 | 0.8611 | 0 | 0 | 0.1006 |
| MED-65 | Rigid media, 42 x 42 x 8 | EA | Std | 39 | 35 | 36 | 43 | 42 | 43 | 47 | 44 | 52 | 381 |
| MED-65 | Rigid media, 42 x 42 x 8 | EA | Actual | 39 | 35 | 36 | 43 | 42 | 43 | 70 | 44 | 52 | 404 |
|   |   |   | Var % | 0 | 0 | 0 | 0 | 0 | 0 | 0.4894 | 0 | 0 | 0.0604 |
| MED-80 | Rigid media, 54 x 46 x 8 | EA | Std | 13 | 13 | 16 | 18 | 19 | 21 | 22 | 18 | 19 | 159 |
| MED-80 | Rigid media, 54 x 46 x 8 | EA | Actual | 13 | 13 | 16 | 18 | 19 | 21 | 31 | 18 | 19 | 168 |
|   |   |   | Var % | 0 | 0 | 0 | 0 | 0 | 0 | 0.4091 | 0 | 0 | 0.0566 |
| MTR-12 | Motor, 1/2 hp 115V 2-spd | EA | Std | 176 | 196 | 227 | 305 | 394 | 475 | 477 | 515 | 456 | 3221 |
| MTR-12 | Motor, 1/2 hp 115V 2-spd | EA | Actual | 176 | 198 | 226 | 305 | 393 | 477 | 477 | 515 | 455 | 3222 |
|   |   |   | Var % | 0 | 0.0102 | -0.0044 | 0 | -0.0025 | 0.0042 | 0 | 0 | -0.0022 | 0.0003 |
| MTR-10 | Motor, 1 hp 115V 2-spd | EA | Std | 117 | 121 | 133 | 175 | 204 | 262 | 268 | 281 | 251 | 1812 |
| MTR-10 | Motor, 1 hp 115V 2-spd | EA | Actual | 118 | 123 | 132 | 175 | 204 | 261 | 269 | 280 | 251 | 1813 |
|   |   |   | Var % | 0.0085 | 0.0165 | -0.0075 | 0 | 0 | -0.0038 | 0.0037 | -0.0036 | 0 | 0.0006 |
| BWH-45 | Blower wheel, galv, size 45 | EA | Std | 176 | 196 | 227 | 305 | 394 | 475 | 477 | 515 | 456 | 3221 |
| BWH-45 | Blower wheel, galv, size 45 | EA | Actual | 177 | 197 | 228 | 305 | 393 | 474 | 477 | 514 | 456 | 3221 |
|   |   |   | Var % | 0.0057 | 0.0051 | 0.0044 | 0 | -0.0025 | -0.0021 | 0 | -0.0019 | 0 | 0 |
| CTN-45 | Carton, size 45 | EA | Std | 176 | 196 | 227 | 305 | 394 | 475 | 477 | 515 | 456 | 3221 |
| CTN-45 | Carton, size 45 | EA | Actual | 176 | 197 | 227 | 305 | 396 | 475 | 478 | 514 | 457 | 3225 |
|   |   |   | Var % | 0 | 0.0051 | 0 | 0 | 0.0051 | 0 | 0.0021 | -0.0019 | 0.0022 | 0.0012 |
| CTN-65 | Carton, size 65 | EA | Std | 117 | 121 | 133 | 175 | 204 | 262 | 268 | 281 | 251 | 1812 |
| CTN-65 | Carton, size 65 | EA | Actual | 116 | 121 | 135 | 175 | 204 | 264 | 268 | 280 | 253 | 1816 |
|   |   |   | Var % | -0.0085 | 0 | 0.015 | 0 | 0 | 0.0076 | 0 | -0.0036 | 0.008 | 0.0022 |

**Sheet: Floor notes**

| Notes from R. Watkins, 06/05/2026 |   |
|---|---|
| Steel | Over every month on every gauge. I put it down to over-shearing and bad first hits. For next year I would add 14% loss across the steel and be done with it. |
| Powder | Booth filter bank collapsed February 11. We swept out and dumped 1,140 lb, contaminated. New filters in, booth has been normal since. |
| Powder | We spray to waste. The booth has no reclaim and there is no plan to buy one for FY27. |
| Aspen pads | Pads shed and tear going into the frames. About the same every month whatever we try. Stacking them flat did not help. |
| Rigid media | Roof leak over the media rack in March. 63 blocks soaked and thrown out. Roof was repaired March 30. |
| Everything else | Motors, wheels, cartons, pumps and belts run right on the bill. Not listed here unless I was asked. |
