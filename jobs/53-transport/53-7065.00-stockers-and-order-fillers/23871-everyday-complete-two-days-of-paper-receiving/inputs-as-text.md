# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## WH-07\_receipt\_guide.docx

[Open the file](inputs/WH-07_receipt_guide.docx) · Word document, 37 KB

#### Completing a Receipt from Paper

Form WH-07 guide, rev. 4, March 2026. Inventory Control, Lafayette warehouse. For days when the handhelds are down and the dock is working off tally sheets.

##### Which receipts, which numbers

- One receipt per PO per packing slip. If one slip covers two POs, write two receipts.

- Take the next numbers from the Register, in the order the trucks came in. On a two-PO slip the lower PO goes first.

- Copy the Blank Receipt tab for each one and name the tab with the receipt number. Add a Register row for each.

##### Which lines

- List every PO line that was still open when the truck got here, in PO line order, even if none came. Leave off lines already received in full or closed out on an earlier receipt.

- Prev Rec'd is everything accepted on earlier receipts for that PO, including ones not posted to the system yet.

##### Quantities and value

- All quantities go in the PO unit of measure. Convert the slip if the vendor bills in something else.

- Dock Count is everything that came off the truck. Accepted is Dock Count less Refused / Held. We never accept more than was open on the PO; extra goes to the HOLD rack.

- Catch weight items (ordered by the case, priced by the pound): enter the total of the case tags for the cases we accepted. Pay weight is tag weight, not slip weight.

- Extended is at PO cost: accepted quantity, or catch weight on catch weight items.

- Buyer-approved subs are received on the original PO line at PO cost. Say in Remarks what came and who OK'd it.

- Lot / Use-by: dairy, meat and seafood only. Copy what the dock wrote.

##### Line codes (one per line)

| Code | Meaning                                                                                                                                                        |
|------|----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| C    | Complete. Nothing left open on the line.                                                                                                                       |
| B    | Short, balance stays open. Only on POs marked B/O OK = Y.                                                                                                      |
| K    | Short, balance closed out. Use when the PO is B/O OK = N, or when the vendor cancelled the balance. Balance Open is 0; put the quantity closed out in Remarks. |

##### Exception codes (as many as apply, blank if none)

| Code | Meaning                                                                   |
|------|---------------------------------------------------------------------------|
| SH   | Slip shows less than was open on the PO, or the line is not on the slip   |
| CT   | Dock counted less than the slip                                           |
| OV   | Dock counted more than the slip or the PO, extra held                     |
| RF   | Refused: damaged, poor quality, short dated, leaking                      |
| WR   | Wrong item sent, held for return                                          |
| SB   | Approved substitute                                                       |
| WT   | Tag weight for all cases on the truck does not agree with the slip weight |

##### Finishing up

- Refused or held goods count as not received. The balance follows the B or K rule like any other short.

- PO Status is OPEN if any line still has a balance open after this receipt, otherwise CLOSED.

- Notes box: list what AP needs credit for (on the slip but not accepted, with quantity and reason) and what is still to come. Write "None" if there is nothing.

- Exc. Lines in the Register is the number of lines with at least one exception code.

## dock\_tally\_sheets\_oct13-14.pdf

[Open the file](inputs/dock_tally_sheets_oct13-14.pdf) · PDF, 1.2 MB

8 drawn or scanned pages (1,253 KB).

## open\_po\_lines\_2026-10-15.xlsx

[Open the file](inputs/open_po_lines_2026-10-15.xlsx) · Excel workbook, 15 KB

**Sheet: Open PO Lines**

| Tortue Offshore Catering, Inc. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PO-210 Open Purchase Order Lines  \|  Whse 01 Lafayette  \|  Run 10/15/2026 7:48 AM |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rcvd To Date reflects receipts posted through RR-26-1410. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| PO No | PO Date | Vendor No | Vendor | Buyer | Due | B/O OK | Ln | Item No | Vendor Item | Description | Pack | UOM | Qty Ord | Rcvd To Date | Unit Cost |
| 48097 | 2026-09-24 | V-0420 | Southern Galley Supply | Jessica Castillo | 2026-10-14 | Y | 1 | GS-7004 | LN-TFW | SHEET TWIN FLAT WHITE T180 | EA | EA | 72 | 0 | 6.85 |
| 48097 | 2026-09-24 | V-0420 | Southern Galley Supply | Jessica Castillo | 2026-10-14 | Y | 2 | GS-7005 | LN-TTW | SHEET TWIN FITTED WHITE T180 | EA | EA | 72 | 0 | 7.1 |
| 48097 | 2026-09-24 | V-0420 | Southern Galley Supply | Jessica Castillo | 2026-10-14 | Y | 3 | GS-7008 | LN-PCW | PILLOWCASE STANDARD WHITE | EA | EA | 144 | 0 | 1.95 |
| 48097 | 2026-09-24 | V-0420 | Southern Galley Supply | Jessica Castillo | 2026-10-14 | Y | 4 | GS-7012 | LN-BT48 | TOWEL BATH 24X48 WHITE | EA | EA | 120 | 0 | 3.85 |
| 48097 | 2026-09-24 | V-0420 | Southern Galley Supply | Jessica Castillo | 2026-10-14 | Y | 5 | GS-7031 | PN-FS18 | PAN SHEET FULL SIZE 18 GA | EA | EA | 24 | 0 | 13.4 |
| 48097 | 2026-09-24 | V-0420 | Southern Galley Supply | Jessica Castillo | 2026-10-14 | Y | 6 | GS-7036 | PN-HF4 | PAN STEAM TABLE FULL 4 IN | EA | EA | 12 | 0 | 21.75 |
| 48097 | 2026-09-24 | V-0420 | Southern Galley Supply | Jessica Castillo | 2026-10-14 | Y | 7 | GS-7044 | KN-F08W | KNIFE FRENCH 8 IN WHITE HDL | EA | EA | 6 | 0 | 24.9 |
| 48097 | 2026-09-24 | V-0420 | Southern Galley Supply | Jessica Castillo | 2026-10-14 | Y | 8 | GS-7049 | CB-1824R | BOARD CUTTING 18X24 RED | EA | EA | 4 | 0 | 27.6 |
| 48097 | 2026-09-24 | V-0420 | Southern Galley Supply | Jessica Castillo | 2026-10-14 | Y | 9 | GS-7053 | TH-DG1 | THERMOMETER DIGITAL POCKET | EA | EA | 12 | 0 | 14.25 |
| 48097 | 2026-09-24 | V-0420 | Southern Galley Supply | Jessica Castillo | 2026-10-14 | Y | 10 | GS-7060 | BK-FR1 | BASKET FRY TWIN 13 IN | EA | EA | 6 | 0 | 19.8 |
| 48162 | 2026-10-01 | V-0311 | Atchafalaya Paper &amp; Chemical | Jessica Castillo | 2026-10-07 | Y | 1 | JN-6002 | M4000W | TOWEL MULTIFOLD WHITE | 4000 CT | CS | 30 | 30 | 24.15 |
| 48162 | 2026-10-01 | V-0311 | Atchafalaya Paper &amp; Chemical | Jessica Castillo | 2026-10-07 | Y | 2 | JN-6005 | BT9602 | TISSUE TOILET 2-PLY 96 RL | 96 RL | CS | 40 | 22 | 46.8 |
| 48162 | 2026-10-01 | V-0311 | Atchafalaya Paper &amp; Chemical | Jessica Castillo | 2026-10-07 | Y | 3 | JN-6009 | CL4046X | LINER CAN 40X46 BLACK | 100 CT | CS | 25 | 25 | 27.35 |
| 48162 | 2026-10-01 | V-0311 | Atchafalaya Paper &amp; Chemical | Jessica Castillo | 2026-10-07 | Y | 4 | JN-6013 | GN10-L | GLOVE NITRILE BLUE LARGE | 10 BX/100 | CS | 12 | 4 | 48.5 |
| 48162 | 2026-10-01 | V-0311 | Atchafalaya Paper &amp; Chemical | Jessica Castillo | 2026-10-07 | Y | 5 | JN-6014 | GN10-XL | GLOVE NITRILE BLUE XL | 10 BX/100 | CS | 8 | 0 | 48.5 |
| 48162 | 2026-10-01 | V-0311 | Atchafalaya Paper &amp; Chemical | Jessica Castillo | 2026-10-07 | Y | 6 | JN-6020 | DD-441 | DETERGENT DISH LIQUID | 4/1 GAL | CS | 10 | 10 | 38.95 |
| 48162 | 2026-10-01 | V-0311 | Atchafalaya Paper &amp; Chemical | Jessica Castillo | 2026-10-07 | Y | 7 | JN-6024 | DG-447 | DEGREASER HEAVY DUTY | 4/1 GAL | CS | 8 | 0 | 44.6 |
| 48162 | 2026-10-01 | V-0311 | Atchafalaya Paper &amp; Chemical | Jessica Castillo | 2026-10-07 | Y | 8 | JN-6028 | BL-406 | BLEACH GERMICIDAL 8.25% | 6/1 GAL | CS | 12 | 12 | 21.9 |
| 48162 | 2026-10-01 | V-0311 | Atchafalaya Paper &amp; Chemical | Jessica Castillo | 2026-10-07 | Y | 9 | JN-6033 | HC12-K | CUP HOT PAPER 12 OZ | 1000 CT | CS | 20 | 0 | 57.25 |
| 48162 | 2026-10-01 | V-0311 | Atchafalaya Paper &amp; Chemical | Jessica Castillo | 2026-10-07 | Y | 10 | JN-6037 | FH1850 | FOIL WRAP HD 18 IN X 500 FT | 1 RL | EA | 12 | 12 | 33.8 |
| 48162 | 2026-10-01 | V-0311 | Atchafalaya Paper &amp; Chemical | Jessica Castillo | 2026-10-07 | Y | 11 | JN-6040 | LP-550 | DETERGENT LAUNDRY POWDER | 50 LB PAIL | EA | 10 | 0 | 64.75 |
| 48188 | 2026-10-07 | V-0208 | Gulf Parishes Foodservice Distributors | Jessica Castillo | 2026-10-13 | Y | 1 | GR-3001 | 118830 | RICE LONG GRAIN PARBOILED | 50 LB | BG | 20 | 0 | 27.4 |
| 48188 | 2026-10-07 | V-0208 | Gulf Parishes Foodservice Distributors | Jessica Castillo | 2026-10-13 | Y | 2 | GR-3006 | 104416 | FLOUR ALL PURPOSE BLEACHED | 50 LB | BG | 10 | 0 | 19.85 |
| 48188 | 2026-10-07 | V-0208 | Gulf Parishes Foodservice Distributors | Jessica Castillo | 2026-10-13 | Y | 3 | GR-3010 | 104702 | SUGAR GRANULATED EXTRA FINE | 50 LB | BG | 10 | 0 | 38.6 |
| 48188 | 2026-10-07 | V-0208 | Gulf Parishes Foodservice Distributors | Jessica Castillo | 2026-10-13 | Y | 4 | GR-3018 | 130265 | OIL FRY SOYBEAN CLEAR | 35 LB | EA | 24 | 0 | 36.9 |
| 48188 | 2026-10-07 | V-0208 | Gulf Parishes Foodservice Distributors | Jessica Castillo | 2026-10-13 | Y | 5 | GR-3025 | 141207 | TOMATO DICED IN JUICE | 6/#10 | CS | 18 | 0 | 34.75 |
| 48188 | 2026-10-07 | V-0208 | Gulf Parishes Foodservice Distributors | Jessica Castillo | 2026-10-13 | Y | 6 | GR-3027 | 141530 | BEAN GREEN CUT BLUE LAKE | 6/#10 | CS | 12 | 0 | 33.2 |
| 48188 | 2026-10-07 | V-0208 | Gulf Parishes Foodservice Distributors | Jessica Castillo | 2026-10-13 | Y | 7 | GR-3029 | 141544 | CORN WHOLE KERNEL | 6/#10 | CS | 12 | 0 | 35.1 |
| 48188 | 2026-10-07 | V-0208 | Gulf Parishes Foodservice Distributors | Jessica Castillo | 2026-10-13 | Y | 8 | GR-3034 | 119072 | BEAN RED KIDNEY DRY | 20 LB | CS | 8 | 0 | 24.6 |
| 48188 | 2026-10-07 | V-0208 | Gulf Parishes Foodservice Distributors | Jessica Castillo | 2026-10-13 | Y | 9 | GR-3041 | 160318 | COFFEE DARK ROAST FRAC PACK | 64/2.5 OZ | CS | 15 | 0 | 92.4 |
| 48188 | 2026-10-07 | V-0208 | Gulf Parishes Foodservice Distributors | Jessica Castillo | 2026-10-13 | Y | 10 | GR-3048 | 170925 | SEASONING CREOLE | 6/32 OZ | CS | 4 | 0 | 48.3 |
| 48188 | 2026-10-07 | V-0208 | Gulf Parishes Foodservice Distributors | Jessica Castillo | 2026-10-13 | Y | 11 | GR-3052 | 171140 | SAUCE HOT CAYENNE | 4/1 GAL | CS | 4 | 0 | 39.95 |
| 48188 | 2026-10-07 | V-0208 | Gulf Parishes Foodservice Distributors | Jessica Castillo | 2026-10-13 | Y | 12 | GR-3060 | 118211 | PASTA SPAGHETTI 10 IN | 20 LB | CS | 10 | 0 | 23.45 |
| 48188 | 2026-10-07 | V-0208 | Gulf Parishes Foodservice Distributors | Jessica Castillo | 2026-10-13 | Y | 13 | GR-3066 | 150604 | CEREAL ASSORTED BOWL | 96 CT | CS | 6 | 0 | 54.8 |
| 48188 | 2026-10-07 | V-0208 | Gulf Parishes Foodservice Distributors | Jessica Castillo | 2026-10-13 | Y | 14 | GR-3071 | 172218 | PEANUT BUTTER CREAMY | 6/5 LB | CS | 3 | 0 | 72.15 |
| 48205 | 2026-10-09 | V-0208 | Gulf Parishes Foodservice Distributors | Jessica Castillo | 2026-10-13 | Y | 1 | FZ-4003 | 310122 | FRIES 3/8 STRAIGHT CUT | 6/5 LB | CS | 15 | 0 | 41.3 |
| 48205 | 2026-10-09 | V-0208 | Gulf Parishes Foodservice Distributors | Jessica Castillo | 2026-10-13 | Y | 2 | FZ-4008 | 310190 | HASH BROWN PATTY 2.25 OZ | 120 CT | CS | 10 | 0 | 33.75 |
| 48205 | 2026-10-09 | V-0208 | Gulf Parishes Foodservice Distributors | Jessica Castillo | 2026-10-13 | Y | 3 | FZ-4012 | 325047 | CHICKEN BREAST BREADED 4 OZ | 2/5 LB | CS | 12 | 0 | 46.2 |
| 48205 | 2026-10-09 | V-0208 | Gulf Parishes Foodservice Distributors | Jessica Castillo | 2026-10-13 | Y | 4 | FZ-4017 | 340815 | BISCUIT DOUGH SOUTHERN 2.2 OZ | 216 CT | CS | 12 | 0 | 44.9 |
| 48205 | 2026-10-09 | V-0208 | Gulf Parishes Foodservice Distributors | Jessica Castillo | 2026-10-13 | Y | 5 | FZ-4021 | 312604 | OKRA CUT IQF | 20 LB | CS | 8 | 0 | 36.55 |
| 48205 | 2026-10-09 | V-0208 | Gulf Parishes Foodservice Distributors | Jessica Castillo | 2026-10-13 | Y | 6 | FZ-4024 | 312311 | BROCCOLI FLORET IQF | 12/2 LB | CS | 6 | 0 | 42.1 |
| 48205 | 2026-10-09 | V-0208 | Gulf Parishes Foodservice Distributors | Jessica Castillo | 2026-10-13 | Y | 7 | FZ-4030 | 350077 | ICE CREAM VANILLA TUB | 3 GAL | EA | 10 | 0 | 29.85 |
| 48205 | 2026-10-09 | V-0208 | Gulf Parishes Foodservice Distributors | Jessica Castillo | 2026-10-13 | Y | 8 | FZ-4036 | 342290 | PIE PECAN BAKED 10 IN | 6 CT | CS | 5 | 0 | 63.4 |
| 48205 | 2026-10-09 | V-0208 | Gulf Parishes Foodservice Distributors | Jessica Castillo | 2026-10-13 | Y | 9 | FZ-4041 | 341022 | BREAD FRENCH PARBAKED 22 IN | 24 CT | CS | 14 | 0 | 31.15 |
| 48209 | 2026-10-09 | V-0215 | Vermilion Coffee &amp; Beverage Service | Jessica Castillo | 2026-10-19 | Y | 1 | BV-8001 | TEA-1G | TEA ICED BREW 1 GAL FILTER | 96/1 OZ | CS | 10 | 0 | 41.6 |
| 48209 | 2026-10-09 | V-0215 | Vermilion Coffee &amp; Beverage Service | Jessica Castillo | 2026-10-19 | Y | 2 | BV-8004 | LMD-BB | LEMONADE BAG-IN-BOX | 5 GAL | EA | 6 | 0 | 78.25 |
| 48209 | 2026-10-09 | V-0215 | Vermilion Coffee &amp; Beverage Service | Jessica Castillo | 2026-10-19 | Y | 3 | BV-8007 | COL-BB | COLA BAG-IN-BOX | 5 GAL | EA | 12 | 0 | 96.4 |
| 48209 | 2026-10-09 | V-0215 | Vermilion Coffee &amp; Beverage Service | Jessica Castillo | 2026-10-19 | Y | 4 | BV-8012 | SPT-20 | SPORTS DRINK ASSORTED | 24/20 OZ | CS | 40 | 0 | 19.35 |
| 48209 | 2026-10-09 | V-0215 | Vermilion Coffee &amp; Beverage Service | Jessica Castillo | 2026-10-19 | Y | 5 | BV-8015 | HCC-50 | HOT COCOA PACKET | 6/50 CT | CS | 4 | 0 | 52.8 |
| 48213 | 2026-10-09 | V-0117 | Cypress Prairie Dairy Co. | Jessica Castillo | 2026-10-13 | N | 1 | DA-1010 | 20104 | MILK 2% REDUCED FAT | 4/1 GAL | CS | 24 | 0 | 16.85 |
| 48213 | 2026-10-09 | V-0117 | Cypress Prairie Dairy Co. | Jessica Castillo | 2026-10-13 | N | 2 | DA-1012 | 20101 | MILK WHOLE VIT D | 4/1 GAL | CS | 12 | 0 | 17.4 |
| 48213 | 2026-10-09 | V-0117 | Cypress Prairie Dairy Co. | Jessica Castillo | 2026-10-13 | N | 3 | DA-1020 | 20377 | CREAMER HALF &amp; HALF PC | 360/.375 OZ | CS | 10 | 0 | 14.95 |
| 48213 | 2026-10-09 | V-0117 | Cypress Prairie Dairy Co. | Jessica Castillo | 2026-10-13 | N | 4 | DA-1031 | 21512 | BUTTER SOLID SALTED AA | 36/1 LB | CS | 6 | 0 | 118.8 |
| 48213 | 2026-10-09 | V-0117 | Cypress Prairie Dairy Co. | Jessica Castillo | 2026-10-13 | N | 5 | DA-1044 | 21840 | SOUR CREAM CULTURED | 4/5 LB | CS | 8 | 0 | 31.6 |
| 48213 | 2026-10-09 | V-0117 | Cypress Prairie Dairy Co. | Jessica Castillo | 2026-10-13 | N | 6 | DA-1052 | 22415 | CHEESE CHEDDAR MILD SHRED | 4/5 LB | CS | 10 | 0 | 58.4 |
| 48213 | 2026-10-09 | V-0117 | Cypress Prairie Dairy Co. | Jessica Castillo | 2026-10-13 | N | 7 | DA-1057 | 22460 | CHEESE AMERICAN SLICED 160 CT | 4/5 LB | CS | 8 | 0 | 61.25 |

… (38 more rows and more columns in the original file)

## packing\_slips\_oct13-14.pdf

[Open the file](inputs/packing_slips_oct13-14.pdf) · PDF, 20 KB

```
--- page 1 of 8 ---
Cypress Prairie Dairy Co.
1806 W. Landry St, Opelousas, LA 70570
(337) 555-0142
DELIVERY TICKET
No. CPD-660914
Ship to
Cust PO
48213
Tortue Offshore Catering - Warehouse
Account
T-2280
3120 NE Evangeline Thruway, Dock 2
Ship date
10/13/2026
Lafayette, LA 70507
Via
Our truck 6
Ln
Item
Description
Unit
Ordered
Shipped
Status
1
20101
WHOLE MILK GAL
GAL
48
48
2
20104
2% RED FAT MILK GAL
GAL
96
96
3
20377
H&H CREAMER PC 360CT
CS
10
10
4
21512
BUTTER SLTD 1# PRINT AA
CS
6
6
5
21840
SOUR CREAM 5# TUB
TUB
32
32
6
22415
CHED MILD SHRD 5#
CS
10
8
OUT 2
7
22460
AMER SLI 160CT 5#
CS
8
8
8
22631
CRM CHS LOAF 3#
CS
3
3
9
23055
YOGURT ASST 4OZ 48CT
CS
12
12
10
24015
EGGS LG WHT LOOSE
DZ
450
450
GAL, TUB and DZ shipped loose-billed. 4 gal per crate, 15 dz per case of eggs. Please return empty crates.
Received by (print): Christian Kelly    Date: 10/13/2026    Subject to count, see dock tally

--- page 2 of 8 ---
Cankton Produce Co.
455 Cankton Hwy, Carencro, LA 70520
(337) 555-0168
PACKING LIST
No. 118842
SHIP TO
Cust PO
48217
Tortue Offshore Catering - Warehouse
Account
0417
3120 NE Evangeline Thruway, Dock 2
Ship date
10/13/2026
Lafayette, LA 70507
Via
Our truck 2
Ln
Item
Description
Unit
Ordered
Shipped
Status
1
1042
POTATO RUSSET 80CT 50#
CS
20
20
2
1071
SWEET POTATO #1 40#
CS
6
6
3
1110
ONION YEL JBO 50#
BG
12
12
4
1121
GARLIC PEELED 4/5#
CS
2
2
5
1223
PEPPER GRN CHOICE 25#
CS
8
8
6
1251
CELERY 24S
CS
6
6
7
1262
CUKE SELECT 24S
CS
5
5
8
1288
ONION GREEN ICELESS 4/2#
CS
3
3
9
1305
LETTUCE ICEBERG 24S
CS
8
8
10
1318
LETTUCE ROMAINE HRT 12/3
CS
10
10
11
1410
TOMATO 6X6 BULK 25# *SUB*
CS
10
10
SUB FOR 1406
12
1502
BANANA TURNING 40#
CS
12
12
13
1533
APPLE RED DEL 113S
CS
6
6
14
1547
ORANGE VAL 88S
CS
6
6
15
1580
CANTALOUPE 12S
CS
5
0
OUT
Claims on produce must be noted at time of delivery.
Received by (print): Christian Kelly    Date: 10/13/2026    Subject to count, see dock tally

--- page 3 of 8 ---
Gulf Parishes Foodservice Distributors
9100 Choctaw Dr, Baton Rouge, LA 70815
(225) 555-0119
PACKING SLIP
No. 7731406
Ship to
Cust PO
48188 / 48205
Tortue Offshore Catering - Warehouse
Account
60-118422
3120 NE Evangeline Thruway, Dock 2
Ship date
10/13/2026
Lafayette, LA 70507
Via
Our truck 41
CUSTOMER PO 48188 - DRY GROCERY
Ln
Item
Description
Unit
Ordered
Shipped
Status
1
104416
FLOUR AP BLCHD 50#
BG
10
10
2
104702
SUGAR GRAN XF 50#
BG
10
10
3
118211
PASTA SPAGHETTI 10IN 20#
CS
10
10
4
118830
RICE LG PARBOILED 50#
BG
20
12
B/O 8
5
119072
BEAN RED KIDNEY DRY 20#
CS
8
8
6
130265
OIL FRY SOY CLR 35# JUG
EA
24
24
7
141207
TOMATO DICED 6/10
CS
18
8
B/O 10
8
141530
BEAN GRN CUT BL 6/10
CS
12
12
9
141544
CORN WK 6/10
CS
12
12
10
150604
CEREAL ASST BOWL 96CT
CS
6
6
11
160318
COFFEE DK RST FRAC 2.5Z
CS
15
5
CANCELLED 10
12
170925
SEASONING CREOLE 32Z
CS
4
4
13
171140
SAUCE HOT CAYENNE GAL
CS
4
4
14
172218
PEANUT BTR CRMY 5#
CS
3
3
CUSTOMER PO 48205 - FROZEN
Ln
Item
Description
Unit
Ordered
Shipped
Status
1
310122
FRIES 3/8 SC 6/5#
CS
15
15
2
310190
HASHBRN PATTY 2.25Z
CS
10
10
3
312604
OKRA CUT IQF 20#
CS
8
5
CANCELLED 3
4
312311
BROCCOLI FLRT IQF 2#
CS
6
6
5
325047
CHIX BRST BRD 4Z 2/5#
CS
12
12
6
340815
BISCUIT DGH STHRN 2.2Z
CS
12
12
7
341022
BREAD FRENCH PARBK 22IN
CS
14
14
8
342290
PIE PECAN 10IN 6CT
CS
5
5
9
350077
ICE CRM VAN 3 GAL TUB
EA
10
10
B/O items ship on next available truck. CANCELLED items will not be backordered; please reorder.
Received by (print): Christian Kelly    Date: 10/13/2026    Subject to count, see dock tally

--- page 4 of 8 ---
Atchafalaya Paper & Chemical
720 S. Main St, Breaux Bridge, LA 70517
(337) 555-0157
PACKING SLIP
No. APC-204471-2
Ship to
Cust PO
48162
Tortue Offshore Catering - Warehouse
Account
TOC100
3120 NE Evangeline Thruway, Dock 2
Ship date
10/13/2026
Lafayette, LA 70507
Via
Our truck 3
Ref
Shipment 2 of order APC-204471
Ln
Item
Description
Unit
Ordered
Prev shp
Shipped
Status
1
BT9602
TISSUE TOILET 2PLY 96RL/CS
CS
40
22
18
2
GN10-L
GLOVE NITRILE BLU L 100/BX
BX
120
40
80
3
GN10-XL
GLOVE NITRILE BLU XL 100/BX
BX
80
0
80
4
DG-447
DEGREASER HD 4/1 GAL
CS
8
0
8
5
HC12-K
CUP HOT 12OZ KRAFT 1M/CS
CS
20
0
20
6
LP-550
DETERGENT LNDRY PWD 50# PAIL
EA
10
0
0
B/O ETA 10/21
Gloves billed by the box, 10 boxes per case.
Received by (print): Christian Kelly    Date: 10/13/2026    Subject to count, see dock tally

--- page 5 of 8 ---
Pointe Coupee Packing Co.
3340 Hospital Rd, New Roads, LA 70760
(225) 555-0136
SHIPPING TICKET
No. 35582
SHIP TO
Cust PO
48220
Tortue Offshore Catering - Warehouse
Account
2216
3120 NE Evangeline Thruway, Dock 2
Ship date
10/14/2026
Lafayette, LA 70507
Via
Our truck 11
Ln
Item
Description
Unit
Ordered
Shipped
Net wt lb
Status
1
R112A
112A RIBEYE BI LIP ON CH
CS
5
5
327.72
2
R169
169 TOP ROUND INSIDE CH
CS
4
4
258.70
3
G8020
GRND BEEF 80/20 10# CHUB
CS
6
6
480.00
4
P413
413 PORK LOIN BNLS CC
CS
6
6
288.75
5
P406
406 PORK BUTT B/I
CS
6
6
396.55
6
C4LQ
CHIX LEG QTR 40#
CS
10
10
400.00
7
C4TB
CHIX THIGH B/S 40#
CS
8
6
240.00
OUT 2
8
S610
SMK PORK LINK 10#
CS
12
12
120.00
9
S622
ANDOUILLE ROPE 10#
CS
6
6
60.00
10
B1822
BACON LAYFLAT 18/22 15#
CS
10
10
150.00
11
T201
TURKEY BRST CKD
CS
3
3
56.92
Net weights are scale weights at time of packing. Keep refrigerated at or below 40 F.
Received by (print): Roy Petrov    Date: 10/14/2026    Subject to count, see dock tally

--- page 6 of 8 ---
Delcambre Dock Seafood, LLC
212 E. Main St, Delcambre, LA 70528
(337) 555-0183
DELIVERY TICKET
No. 90277
Ship to
Cust PO
48224
Tortue Offshore Catering - Warehouse
Account
TORTUE
3120 NE Evangeline Thruway, Dock 2
Ship date
10/14/2026
Lafayette, LA 70507
Via
Our truck 1
Ln
Item
Description
Unit
Ordered
Shipped
Net wt lb
Status
1
SH2630
SHRIMP P&D 26/30 10/5#
CS
3
3
150.0
2
CF57
CATFISH FIL 5/7 15#
CS
6
6
90.0
3
CRT1
CRAWFISH TAILS LA 24/1#
CS
2
2
48.0
4
CBC1
CRAB CLAW PAST 12/1#
CS
2
2
5
DRF10
DRUM FIL FRESH 10#
CS
4
4
40.0
6
OYG
OYSTER SEL SHUCKED GAL
EA
4
4
Harvester and dealer tags on file. Case packs: shrimp 50 lb, catfish 15 lb, crawfish 24 lb, crab claw 12 tubs, drum 10 lb.
Received by (print): Roy Petrov    Date: 10/14/2026    Subject to count, see dock tally

--- page 7 of 8 ---
Southern Galley Supply
5015 Jefferson Hwy, Harahan, LA 70123
(504) 555-0174
PACKING LIST
No. SGS-51793
Ship to
Cust PO
48097
Tortue Offshore Catering - Warehouse
Account
C-30977
3120 NE Evangeline Thruway, Dock 2
Ship date
10/12/2026
Lafayette, LA 70507
Via
Evangeline Freight, PRO 4408172
Ln
Item
Description
Unit
Ordered
Shipped
Status
1
LN-TFW
TWIN FLAT T180 WHT
DZ
6
6
2
LN-TTW
TWIN FITTED T180 WHT
DZ
6
6
3
LN-PCW
PILLOWCASE STD WHT
DZ
12
12
4
LN-BT48
BATH TOWEL 24X48 WHT
DZ
10
10
5
PN-FS18
SHEET PAN FULL 18GA
EA
24
24
6
PN-HF4
STEAM PAN FULL 4IN
EA
12
12
7
KN-F08W
FRENCH KNIFE 8IN WHT
EA
6
6
8
CB-1824R
CUTTING BD 18X24 RED
EA
4
4
9
TH-DG1
THERMOMETER DGTL PKT
EA
12
12
10
BK-FR1
FRY BASKET TWIN 13IN
EA
6
6
Linens packed by the dozen. 10 cartons total. Returns need authorization within 30 days.
Received by (print): Roy Petrov    Date: 10/14/2026    Subject to count, see dock tally

--- page 8 of 8 ---
Gulf Parishes Foodservice Distributors
9100 Choctaw Dr, Baton Rouge, LA 70815
(225) 555-0119
PACKING SLIP
No. 7731588
Ship to
Cust PO
48188
Tortue Offshore Catering - Warehouse
Account
60-118422
3120 NE Evangeline Thruway, Dock 2
Ship date
10/14/2026
Lafayette, LA 70507
Via
Our truck 38
Ref
BACKORDER RELEASE, orig. slip 7731406
Ln
Item
Description
Unit
Ordered
Shipped
Status
1
118830
RICE LG PARBOILED 50#
BG
8
8
2
141207
TOMATO DICED 6/10
CS
10
10
3
141544
CORN WK 6/10
CS
1
1
REPL
Ships against open backorders. Remaining credits will show on your next statement.
Received by (print): Roy Petrov    Date: 10/14/2026    Subject to count, see dock tally
```

## receipt\_form\_and\_register.xlsx

[Open the file](inputs/receipt_form_and_register.xlsx) · Excel workbook, 10 KB

**Sheet: Blank Receipt**

| TORTUE OFFSHORE CATERING, INC.  -  RECEIVING RECEIPT |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3120 NE Evangeline Thruway, Lafayette, LA 70507     Form WH-07 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Receipt No. |   |   |   |   | Packing Slip No. |   |   |   |   |   |   |   |   | Received By (dock) |   |
| PO No. |   |   |   |   | Date Received |   |   |   |   |   |   |   |   | Completed By |   |
| PO Date |   |   |   |   | Arrival Time |   |   |   |   |   |   |   |   | Date Completed |   |
| Vendor No. |   |   |   |   | Carrier / Truck |   |   |   |   |   |   |   |   | PO Status |   |
| Vendor |   |   |   |   | Cooler / Freezer Temp |   |   |   |   |   |   |   |   | Buyer |   |
| PO Ln | Item No | Description | Pack | UOM | Ordered | Prev Rec'd | Slip Qty | Dock Count | Refused / Held | Accepted | Balance Open | Line Code | Exc. Code | Catch Wt (lb) | Unit Cost |
| LINES ON RECEIPT |   |   |   |   |   |   |   |   |   |   |   |   |   | TOTAL RECEIVED VALUE |   |
| NOTES FOR PURCHASING / AP (credits due, still to come) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Register**

| RECEIPT REGISTER - OCTOBER 2026 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Receipt No. | Date Received | PO No. | Vendor No. | Vendor | Packing Slip No. | Lines | Received Value | Exc. Lines | PO Status | Completed By |
| RR-26-1387 | 2026-10-01 | 48121 | V-0117 | Cypress Prairie Dairy Co. | CPD-660512 | 9 | 3868.2 | 1 | CLOSED | Grace Nguyen |
| RR-26-1388 | 2026-10-01 | 48124 | V-0123 | Cankton Produce Co. | 118407 | 14 | 2744.35 | 2 | CLOSED | Grace Nguyen |
| RR-26-1389 | 2026-10-01 | 48109 | V-0208 | Gulf Parishes Foodservice Distributors | 7727915 | 16 | 5120.65 | 0 | CLOSED | Grace Nguyen |
| RR-26-1390 | 2026-10-02 | 48127 | V-0131 | Pointe Coupee Packing Co. | 35461 | 10 | 9874.12 | 1 | CLOSED | Grace Nguyen |
| RR-26-1391 | 2026-10-02 | 48129 | V-0136 | Delcambre Dock Seafood, LLC | 90203 | 5 | 2918.4 | 0 | CLOSED | Grace Nguyen |
| RR-26-1392 | 2026-10-02 | 48112 | V-0215 | Vermilion Coffee &amp; Beverage Service | VC-22841 | 5 | 2406.1 | 0 | CLOSED | Grace Nguyen |
| RR-26-1393 | 2026-10-05 | 48135 | V-0123 | Cankton Produce Co. | 118533 | 13 | 2615.8 | 1 | CLOSED | Chidi Martin |
| RR-26-1394 | 2026-10-05 | 48118 | V-0420 | Southern Galley Supply | SGS-51602 | 4 | 842.35 | 0 | CLOSED | Chidi Martin |
| RR-26-1395 | 2026-10-06 | 48141 | V-0117 | Cypress Prairie Dairy Co. | CPD-660688 | 10 | 4102.75 | 0 | CLOSED | Chidi Martin |
| RR-26-1396 | 2026-10-06 | 48138 | V-0208 | Gulf Parishes Foodservice Distributors | 7729604 | 18 | 6233.9 | 2 | CLOSED | Chidi Martin |
| RR-26-1397 | 2026-10-06 | 48139 | V-0208 | Gulf Parishes Foodservice Distributors | 7729604 | 8 | 2987.45 | 0 | CLOSED | Chidi Martin |
| RR-26-1398 | 2026-10-07 | 48162 | V-0311 | Atchafalaya Paper &amp; Chemical | APC-204471-1 | 11 | 3689.75 | 6 | OPEN | Chidi Martin |
| RR-26-1399 | 2026-10-07 | 48147 | V-0131 | Pointe Coupee Packing Co. | 35507 | 11 | 10642.6 | 2 | CLOSED | Chidi Martin |
| RR-26-1400 | 2026-10-07 | 48149 | V-0136 | Delcambre Dock Seafood, LLC | 90231 | 6 | 3204.75 | 1 | CLOSED | Chidi Martin |
| RR-26-1401 | 2026-10-08 | 48155 | V-0123 | Cankton Produce Co. | 118690 | 15 | 2931.15 | 1 | CLOSED | Grace Nguyen |
| RR-26-1402 | 2026-10-08 | 48143 | V-0215 | Vermilion Coffee &amp; Beverage Service | VC-22907 | 6 | 2812.6 | 0 | CLOSED | Grace Nguyen |
| RR-26-1403 | 2026-10-09 | 48168 | V-0117 | Cypress Prairie Dairy Co. | CPD-660801 | 9 | 3790.45 | 1 | CLOSED | Grace Nguyen |
| RR-26-1404 | 2026-10-09 | 48159 | V-0208 | Gulf Parishes Foodservice Distributors | 7730522 | 15 | 4876.2 | 0 | CLOSED | Grace Nguyen |
| RR-26-1405 | 2026-10-09 | 48171 | V-0131 | Pointe Coupee Packing Co. | 35549 | 8 | 8015.66 | 0 | CLOSED | Grace Nguyen |
| RR-26-1406 | 2026-10-09 | 48173 | V-0136 | Delcambre Dock Seafood, LLC | 90258 | 5 | 2740.9 | 0 | CLOSED | Grace Nguyen |
| RR-26-1407 | 2026-10-12 | 48176 | V-0123 | Cankton Produce Co. | 118779 | 14 | 2688.05 | 2 | CLOSED | Chidi Martin |
| RR-26-1408 | 2026-10-12 | 48165 | V-0433 | Bayou Linen &amp; Mattress Co. | BLM-8816 | 3 | 1954.8 | 0 | CLOSED | Chidi Martin |
| RR-26-1409 | 2026-10-12 | 48184 | V-0117 | Cypress Prairie Dairy Co. | CPD-660877 | 6 | 1866.3 | 0 | CLOSED | Chidi Martin |
| RR-26-1410 | 2026-10-12 | 48181 | V-0215 | Vermilion Coffee &amp; Beverage Service | VC-22960 | 4 | 1588.4 | 0 | CLOSED | Chidi Martin |
