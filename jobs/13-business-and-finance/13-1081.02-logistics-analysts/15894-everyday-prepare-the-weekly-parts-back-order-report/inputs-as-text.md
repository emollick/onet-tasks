# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MP-14\_back\_order\_report\_rev6.docx

[Open the file](inputs/MP-14_back_order_report_rev6.docx) · Word document, 39 KB

#### MP-14 Weekly Back Order Report

##### 1. Scope

Run every Monday, or Tuesday after a Monday holiday. It covers every line the shops have on back order from Central Stores (CS), Bedford Park. Wheelsets ship direct from the wheel shops and are not on it. A back order closes when the full quantity has shipped from CS.

##### 2. Priority

| Code | Meaning                                                     |
|------|-------------------------------------------------------------|
| 1    | Car is on a shop track and held only for parts ("car held") |
| 2    | Car or program car (PGM) with other work still under way    |
| 3    | Shop stock replenishment                                    |

##### 3. Allocation

Allocate by item. Lines are served in this order: priority, need date, order date, order number. Supply is used in this order: available stock, then dated supply by the date it can ship, then open PO quantity with no date. If two POs can ship the same day, use the lower PO number first.

- Available stock is on hand less reserved less QA hold. Reserved stock belongs to programs and is not used.

- Split lines and ship partials. A line takes the date of its last piece.

- Receipts during the week ship against the last report issued. Whatever is left over shows as available at the next run.

##### 4. Supply dates

- All dates count in business days, Monday to Friday, less company holidays (Labor Day, Thanksgiving and the day after, Christmas, New Year).

- Available stock ships the business day after the run.

- A PO promise date is the date on the CS dock. It ships 1 business day later, or 3 if the item is marked for receiving inspection.

- QA hold stock ships on its clear date. QA hold with no clear date is not supply.

- The buyers' Monday call-around overrides the promise date in the system.

- A PO promise earlier than the run date that the supplier has not renewed is not a date. The quantity still covers lines, but they show NO DATE.

- Projected arrival is ship date plus transit to the shop.

| Shop | Location              | Transit (business days) |
|------|-----------------------|-------------------------|
| GAL  | Galesburg, IL         | 1                       |
| HAM  | Hammond, IN           | 1                       |
| DEC  | Decatur, IL           | 1                       |
| FTM  | Fort Madison, IA      | 2                       |
| KCK  | Kansas City, KS       | 2                       |
| NLR  | North Little Rock, AR | 3                       |

##### 5. Line status

| Status  | Use when                                                                 |
|---------|--------------------------------------------------------------------------|
| RELEASE | The whole quantity ships from available stock at this run                |
| ON TIME | Dated, and arrives on or before the need date                            |
| LATE    | Dated, and arrives after the need date                                   |
| NO DATE | Some of the quantity rests on a PO with no date                          |
| NO PO   | Some of the quantity has no stock and no PO behind it (outranks NO DATE) |

##### 6. Options for held cars

For each Priority 1 line that is LATE, NO DATE or NO PO, check for another way to get the part, and put it in the comment. These are proposals. They do not change the allocation, because the shop managers have to agree to them.

- Approved alternate (stock status, Approved Alt) with available stock at CS. Ships and travels like any other release.

- Another shop holding more than its max. Only the quantity above max can be asked for. Shop-to-shop moves arrive 3 business days after the run date.

##### 7. Expedite List

Sorted by buyer, then by Priority 1 lines affected. One row for each:

- PO line with no valid date that any back order rests on

- PO line that makes a Priority 1 or 2 line late

- Item with quantity short and no PO, showing how many to buy

"Needed on Dock" is the earliest need date among the lines affected, less transit and receiving. Show "Now" if that date has passed.

##### 8. Age and movement

Age is calendar days from order date to run date, in buckets 0-7, 8-14, 15-30, 31-60 and over 60. Extended value is back order quantity at unit cost. Movement compares this run with the last report: opened, closed, cancelled. Keep last week's comment if it is still true, and replace it if not.

## back\_order\_report\_2026-09-08.xlsx

[Open the file](inputs/back_order_report_2026-09-08.xlsx) · Excel workbook, 37 KB

**Sheet: Summary**

| Back Order Report |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Stickney Western Railcar, Inc., Central Stores, Bedford Park |   |   |   |   |   |   |
| As of 09/08/2026 (Tuesday run, Labor Day week) |   |   |   |   |   |   |
|   | This week | Last week | Change |   |   |   |
| Open back order lines | 122 | 118 | 4 |   |   |   |
| Extended value (\$) | 116706 | 112935 | 3771.2 |   |   |   |
| Cars held (Priority 1) | 30 | 24 | 6 |   |   |   |
| Lines past need date | 49 | 45 | 4 |   |   |   |
| Lines with no date or no PO | 31 | 26 | 5 |   |   |   |
| Movement | Lines |   |   |   |   |   |
| Open last week | 118 |   |   |   |   |   |
| Opened | 47 |   |   |   |   |   |
| Closed (shipped complete) | -43 |   |   |   |   |   |
| Cancelled | 0 |   |   |   |   |   |
| Open this week | 122 |   |   |   |   |   |
| Status | P1 | P2 | P3 | Total | Value (\$) |   |
| RELEASE | 12 | 5 | 1 | 18 | 3036.6 |   |
| ON TIME | 6 | 12 | 9 | 27 | 30653.7 |   |
| LATE | 15 | 18 | 13 | 46 | 51553.4 |   |
| NO DATE | 6 | 9 | 7 | 22 | 22880.5 |   |
| NO PO | 0 | 3 | 6 | 9 | 8582 |   |
| Total | 39 | 47 | 36 | 122 | 116706 |   |
| Shop | 0-7 | 8-14 | 15-30 | 31-60 | Over 60 | Total |
| GAL | 9 | 15 | 13 | 2 | 0 | 39 |
| HAM | 8 | 5 | 2 | 4 | 0 | 19 |
| DEC | 10 | 7 | 1 | 3 | 0 | 21 |
| FTM | 3 | 5 | 3 | 2 | 1 | 14 |
| KCK | 9 | 2 | 8 | 2 | 0 | 21 |
| NLR | 0 | 3 | 2 | 3 | 0 | 8 |
| Total | 39 | 37 | 29 | 16 | 1 | 122 |
| Notes |   |   |   |   |   |   |
| 30 cars are held for parts this week, up from 24. 6 Priority 1 lines have no supplier date. |   |   |   |   |   |   |
| Ohio Valley Draft Gear is the worst of it. PO 447227 passed its 9/2 promise and two Kansas City cars are waiting on it. |   |   |   |   |   |   |
| Sauk Trail has missed on outlet gates and seal kits. The seal kits hold two Decatur cars. |   |   |   |   |   |   |
| Tri-Rivers is past due on F couplers, F yokes and F knuckles. The yoke holds HGTX 5698 at North Little Rock. |   |   |   |   |   |   |
| 18 lines ship complete from stock tomorrow, 12 of them Priority 1. |   |   |   |   |   |   |
| Hand brakes, handholds and vacuum relief valves need POs for the balance. See the Expedite List. |   |   |   |   |   |   |

**Sheet: Line Detail**

| Back Order Report: Line Detail |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|   |   |   |   |   |   | As of | 2026-09-08 |   |   |   |   |   |   |   |   |
| Order | Ln | Shop | Pri | Car / Project | Item | Description | Order Date | Need Date | Qty B/O | Unit Cost | Ext Value | Age (days) | Age Bucket | Status | Covered By |
| W40474 | 4 | KCK | 1 | MWTX 27798 | 30-3120 | BRG ADAPTER, CL K, NARROW | 2026-08-10 | 2026-08-13 | 8 | 41.5 | 332 | 29 | 15-30 | LATE | PO 447659-1 (8) |
| W40638 | 3 | KCK | 1 | BRDX 61696 | 10-1260 | DRAFT GEAR, 24-5/8, M-901E | 2026-08-14 | 2026-08-19 | 2 | 386 | 772 | 25 | 15-30 | NO DATE | PO 447227-1 (2) |
| W40640 | 2 | FTM | 1 | KGLX 104867 | 20-2160 | AIR HOSE ASSY, 1-3/8 X 22 | 2026-08-14 | 2026-08-21 | 2 | 17.35 | 34.7 | 25 | 15-30 | RELEASE | Stock (2) |
| W40640 | 3 | FTM | 1 | KGLX 104867 | 30-3102 | ROLLER BRG, CL F 6-1/2 X 12, RECOND | 2026-08-14 | 2026-08-21 | 8 | 158 | 1264 | 25 | 15-30 | LATE | QA Hold (8) |
| W40804 | 2 | GAL | 1 | PRLX 8952 | 50-5110 | HATCH COVER, TROUGH, FRP, 14 FT | 2026-08-18 | 2026-08-21 | 4 | 287 | 1148 | 21 | 15-30 | LATE | PO 447266-2 (4) |
| W41027 | 1 | GAL | 1 | KGLX 104383 | 40-4121 | GASKET, MANWAY, 20 IN, EPDM | 2026-08-24 | 2026-08-27 | 1 | 31.4 | 31.4 | 15 | 15-30 | LATE | PO 447263-1 (1) |
| W41076 | 4 | GAL | 1 | MWTX 27878 | 40-4144 | EYEBOLT, MANWAY, 1 IN, W/NUT | 2026-08-25 | 2026-08-28 | 6 | 16.8 | 100.8 | 14 | 8-14 | RELEASE | Stock (6) |
| W40924 | 1 | GAL | 1 | CNEX 340238 | 30-3145 | SIDE BRG, CONST CONTACT, 5-1/16 (DELMAR) | 2026-08-21 | 2026-08-31 | 4 | 88 | 352 | 18 | 15-30 | NO DATE | PO 447245-1 (4) |
| W41058 | 2 | NLR | 1 | KGLX 104292 | 30-3101 | ROLLER BRG, CL K 6-1/2 X 9, RECOND | 2026-08-25 | 2026-08-31 | 2 | 164 | 328 | 14 | 8-14 | RELEASE | Stock (2) |
| W41104 | 4 | KCK | 1 | HGTX 5846 | 20-2160 | AIR HOSE ASSY, 1-3/8 X 22 | 2026-08-26 | 2026-08-31 | 2 | 17.35 | 34.7 | 13 | 8-14 | RELEASE | Stock (2) |
| W41120 | 3 | NLR | 1 | HGTX 5698 | 10-1245 | YOKE, Y45AE, GR E | 2026-08-26 | 2026-08-31 | 1 | 447 | 447 | 13 | 8-14 | NO DATE | PO 447212-5 (1) |
| W41128 | 4 | GAL | 1 | HGTX 5171 | 30-3150 | FRICTION WEDGE, SPLIT, DI | 2026-08-26 | 2026-08-31 | 8 | 34.2 | 273.6 | 13 | 8-14 | LATE | PO 448105-9 (8) |
| W41030 | 2 | KCK | 1 | KGLX 104019 | 30-3130 | ADAPTER PAD, POLYMER, CL K | 2026-08-24 | 2026-09-01 | 8 | 22.1 | 176.8 | 15 | 15-30 | RELEASE | Stock (8) |
| W41081 | 2 | DEC | 1 | PRLX 9075 | 50-5130 | SEAL KIT, OUTLET GATE | 2026-08-25 | 2026-09-01 | 2 | 44.75 | 89.5 | 14 | 8-14 | NO DATE | PO 447266-3 (2) |
| W41091 | 4 | DEC | 1 | BRDX 61657 | 50-5130 | SEAL KIT, OUTLET GATE | 2026-08-26 | 2026-09-02 | 2 | 44.75 | 89.5 | 13 | 8-14 | NO DATE | PO 447266-3 (2) |
| W41184 | 1 | GAL | 1 | CNEX 340134 | 30-3162 | SPRING, D5 OUTER | 2026-08-28 | 2026-09-02 | 4 | 21.6 | 86.4 | 11 | 8-14 | RELEASE | Stock (4) |
| W41208 | 4 | KCK | 1 | KGLX 104528 | 40-4102 | PRESS RELIEF VALVE, 165 PSI, SS | 2026-08-28 | 2026-09-02 | 1 | 1488 | 1488 | 11 | 8-14 | LATE | PO 448147-1 (1) |
| W41162 | 1 | NLR | 1 | PRLX 8276 | 10-1291 | DRAFT KEY, 1-1/2 X 6, W/RETAINER | 2026-08-27 | 2026-09-03 | 1 | 54.1 | 54.1 | 12 | 8-14 | RELEASE | Stock (1) |
| W41202 | 2 | HAM | 1 | PRLX 8834 | 50-5110 | HATCH COVER, TROUGH, FRP, 14 FT | 2026-08-28 | 2026-09-03 | 2 | 287 | 574 | 11 | 8-14 | LATE | PO 447266-2 (2) |
| W41205 | 3 | FTM | 1 | KGLX 104093 | 20-2105 | BRAKE SHOE, 2 IN COMP, H4 (KESSLER) | 2026-08-28 | 2026-09-03 | 8 | 6.85 | 54.8 | 11 | 8-14 | RELEASE | Stock (8) |
| W41205 | 4 | FTM | 1 | KGLX 104093 | 20-2204 | BRAKE BEAM, NO. 18, UNIT | 2026-08-28 | 2026-09-03 | 4 | 121 | 484 | 11 | 8-14 | LATE | PO 447212-6 (4) |
| W41186 | 1 | FTM | 1 | BRDX 61249 | 30-3181 | BOLSTER, 110T, 16 IN BOWL | 2026-08-28 | 2026-09-04 | 1 | 1730 | 1730 | 11 | 8-14 | LATE | PO 448105-11 (1) |
| W41291 | 3 | GAL | 1 | MWTX 27036 | 30-3120 | BRG ADAPTER, CL K, NARROW | 2026-08-31 | 2026-09-04 | 8 | 41.5 | 332 | 8 | 8-14 | LATE | PO 447659-1 (8) |
| W41291 | 4 | GAL | 1 | MWTX 27036 | 40-4110 | BTM OUTLET VALVE, 4 IN BALL, SS | 2026-08-31 | 2026-09-04 | 1 | 2140 | 2140 | 8 | 8-14 | LATE | PO 447258-2 (1) |
| W41355 | 3 | GAL | 1 | CNEX 340206 | 20-2155 | ANGLE COCK, 1-1/4, BALL | 2026-09-01 | 2026-09-04 | 1 | 46.8 | 46.8 | 7 | 0-7 | RELEASE | Stock (1) |
| W41292 | 3 | GAL | 1 | PRLX 9013 | 20-2105 | BRAKE SHOE, 2 IN COMP, H4 (KESSLER) | 2026-08-31 | 2026-09-08 | 8 | 6.85 | 54.8 | 8 | 8-14 | RELEASE | Stock (8) |
| W41292 | 4 | GAL | 1 | PRLX 9013 | 30-3102 | ROLLER BRG, CL F 6-1/2 X 12, RECOND | 2026-08-31 | 2026-09-08 | 2 | 158 | 316 | 8 | 8-14 | LATE | QA Hold (2) |
| W41388 | 3 | GAL | 1 | CNEX 340287 | 20-2171 | SLACK ADJUSTER, 24 IN TAKE-UP | 2026-09-02 | 2026-09-08 | 1 | 372 | 372 | 6 | 0-7 | LATE | PO 448126-5 (1) |
| W41476 | 1 | KCK | 1 | CNEX 340488 | 20-2204 | BRAKE BEAM, NO. 18, UNIT | 2026-09-04 | 2026-09-11 | 2 | 121 | 242 | 4 | 0-7 | ON TIME | PO 447212-6 (2) |
| W41481 | 2 | KCK | 1 | HGTX 5576 | 10-1260 | DRAFT GEAR, 24-5/8, M-901E | 2026-09-04 | 2026-09-11 | 1 | 386 | 386 | 4 | 0-7 | NO DATE | PO 447227-1 (1) |
| W41432 | 2 | HAM | 1 | PRLX 8237 | 20-2160 | AIR HOSE ASSY, 1-3/8 X 22 | 2026-09-03 | 2026-09-14 | 2 | 17.35 | 34.7 | 5 | 0-7 | ON TIME | PO 448126-4 (2) |
| W41432 | 3 | HAM | 1 | PRLX 8237 | 20-2171 | SLACK ADJUSTER, 24 IN TAKE-UP | 2026-09-03 | 2026-09-14 | 1 | 372 | 372 | 5 | 0-7 | LATE | PO 448126-5 (1) |
| W41432 | 4 | HAM | 1 | PRLX 8237 | 30-3175 | CTR PLATE LINER, 16 IN, HORIZ | 2026-09-03 | 2026-09-14 | 2 | 28.9 | 57.8 | 5 | 0-7 | LATE | PO 447245-2 (2) |
| W41458 | 3 | DEC | 1 | KGLX 104205 | 10-1172 | COUPLER, SBE60EE, BTM SHELF, GR E | 2026-09-04 | 2026-09-14 | 2 | 1038.5 | 2077 | 4 | 0-7 | ON TIME | PO 447212-1 (2) |
| W41458 | 4 | DEC | 1 | KGLX 104205 | 20-2236 | DIRT COLLECTOR W/CUTOUT COCK | 2026-09-04 | 2026-09-14 | 1 | 82.4 | 82.4 | 4 | 0-7 | RELEASE | Stock (1) |
| W41475 | 4 | GAL | 1 | BRDX 61706 | 10-1210 | KNUCKLE, E50BE, GR E | 2026-09-04 | 2026-09-15 | 2 | 118.75 | 237.5 | 4 | 0-7 | RELEASE | Stock (2) |
| W41477 | 1 | DEC | 1 | KGLX 104190 | 20-2105 | BRAKE SHOE, 2 IN COMP, H4 (KESSLER) | 2026-09-04 | 2026-09-15 | 8 | 6.85 | 54.8 | 4 | 0-7 | ON TIME | PO 447238-1 (8) |
| W41477 | 2 | DEC | 1 | KGLX 104190 | 20-2140 | CTRL VALVE, SERVICE PORTION, RECOND | 2026-09-04 | 2026-09-15 | 1 | 318 | 318 | 4 | 0-7 | ON TIME | PO 447236-1 (1) |
| W41477 | 3 | DEC | 1 | KGLX 104190 | 30-3120 | BRG ADAPTER, CL K, NARROW | 2026-09-04 | 2026-09-15 | 8 | 41.5 | 332 | 4 | 0-7 | ON TIME | PO 447659-1 (8) |
| W39238 | 1 | KCK | 2 | PGM 26-14 | 10-1210 | KNUCKLE, E50BE, GR E | 2026-07-10 | 2026-07-29 | 10 | 118.75 | 1187.5 | 60 | 31-60 | LATE | PO 447212-3 (10) |
| W39240 | 3 | DEC | 2 | KGLX 104743 | 20-2192 | HAND BRAKE, VERT WHEEL, NON-SPIN | 2026-07-10 | 2026-08-06 | 1 | 338 | 338 | 60 | 31-60 | NO DATE | PO 447236-5 (1) |
| W39381 | 1 | NLR | 2 | PGM 26-11 | 50-5110 | HATCH COVER, TROUGH, FRP, 14 FT | 2026-07-14 | 2026-08-07 | 7 | 287 | 2009 | 56 | 31-60 | LATE | PO 448166-2 (7) |
| W39789 | 4 | FTM | 2 | PGM 26-11 | 30-3101 | ROLLER BRG, CL K 6-1/2 X 9, RECOND | 2026-07-24 | 2026-08-07 | 16 | 164 | 2624 | 46 | 31-60 | LATE | PO 448116-1 (16) |
| W39809 | 3 | KCK | 2 | PGM 26-09 | 20-2192 | HAND BRAKE, VERT WHEEL, NON-SPIN | 2026-07-24 | 2026-08-17 | 5 | 338 | 1690 | 46 | 31-60 | NO PO | PO 447236-5 (4) |
| W39509 | 1 | GAL | 2 | HGTX 5359 | 30-3162 | SPRING, D5 OUTER | 2026-07-17 | 2026-08-18 | 4 | 21.6 | 86.4 | 53 | 31-60 | RELEASE | Stock (4) |
| W40341 | 1 | GAL | 2 | PGM 26-11 | 10-1245 | YOKE, Y45AE, GR E | 2026-08-07 | 2026-08-19 | 1 | 447 | 447 | 32 | 31-60 | NO DATE | PO 447212-5 (1) |
| W40646 | 3 | GAL | 2 | PGM 26-09 | 40-4130 | VACUUM RELIEF VALVE, 2-1/2 | 2026-08-14 | 2026-08-27 | 4 | 396 | 1584 | 25 | 15-30 | NO DATE | PO 447258-3 (4) |
| W40171 | 4 | DEC | 2 | CNEX 340607 | 10-1190 | COUPLER, F70DE, GR E | 2026-08-03 | 2026-08-31 | 1 | 1412 | 1412 | 36 | 31-60 | NO DATE | PO 447212-2 (1) |
| W40847 | 4 | KCK | 2 | HGTX 5164 | 10-1210 | KNUCKLE, E50BE, GR E | 2026-08-19 | 2026-09-01 | 1 | 118.75 | 118.75 | 20 | 15-30 | LATE | PO 447212-3 (1) |
| W40212 | 4 | NLR | 2 | PGM 26-11 | 50-5101 | OUTLET GATE, GRAVITY, 30 X 30 | 2026-08-04 | 2026-09-02 | 6 | 1095 | 6570 | 35 | 31-60 | LATE | PO 448166-1 (6) |
| W40466 | 3 | GAL | 2 | PRLX 8541 | 10-1210 | KNUCKLE, E50BE, GR E | 2026-08-10 | 2026-09-02 | 2 | 118.75 | 237.5 | 29 | 15-30 | LATE | PO 447212-3 (2) |
| W40814 | 1 | KCK | 2 | HGTX 5564 | 30-3181 | BOLSTER, 110T, 16 IN BOWL | 2026-08-19 | 2026-09-03 | 1 | 1730 | 1730 | 20 | 15-30 | LATE | PO 448105-11 (1) |
| W41054 | 1 | DEC | 2 | CNEX 340163 | 30-3180 | SIDE FRAME, 110T, CL K | 2026-08-25 | 2026-09-04 | 1 | 1265 | 1265 | 14 | 8-14 | LATE | PO 447212-9 (1) |
| W40619 | 1 | GAL | 2 | PGM 26-11 | 30-3101 | ROLLER BRG, CL K 6-1/2 X 9, RECOND | 2026-08-14 | 2026-09-08 | 24 | 164 | 3936 | 25 | 15-30 | LATE | PO 448116-1 (24) |
| W40762 | 2 | GAL | 2 | PGM 26-09 | 40-4121 | GASKET, MANWAY, 20 IN, EPDM | 2026-08-17 | 2026-09-08 | 18 | 31.4 | 565.2 | 22 | 15-30 | LATE | PO 447263-1 (18) |
| W40764 | 3 | KCK | 2 | MWTX 27386 | 60-6121 | HANDHOLD, 24 IN, BOLTED | 2026-08-17 | 2026-09-09 | 4 | 13.6 | 54.4 | 22 | 15-30 | NO PO | None |
| W40548 | 1 | HAM | 2 | PGM 26-14 | 30-3130 | ADAPTER PAD, POLYMER, CL K | 2026-08-12 | 2026-09-10 | 32 | 22.1 | 707.2 | 27 | 15-30 | LATE | PO 447218-2 (32) |

… (65 more rows and more columns in the original file)

**Sheet: Release List**

| Release List: pull Wednesday 09/09/26 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Bin | Item | Description | Qty to Ship | Order | Ln | Shop | Pri | Car / Project | Ship Date | Arrive | Left on B/O |
| B04-4 | 50-5116 | GASKET, TROUGH HATCH, 48 FT RL | 3 | W40927 | 2 | HAM | 3 | SHOP STOCK | 2026-09-09 | 2026-09-10 | 0 |
| C07-2 | 30-3162 | SPRING, D5 OUTER | 4 | W41184 | 1 | GAL | 1 | CNEX 340134 | 2026-09-09 | 2026-09-10 | 0 |
| C07-2 | 30-3162 | SPRING, D5 OUTER | 4 | W39509 | 1 | GAL | 2 | HGTX 5359 | 2026-09-09 | 2026-09-10 | 0 |
| C10-5 | 20-2236 | DIRT COLLECTOR W/CUTOUT COCK | 1 | W41458 | 4 | DEC | 1 | KGLX 104205 | 2026-09-09 | 2026-09-10 | 0 |
| C10-5 | 20-2236 | DIRT COLLECTOR W/CUTOUT COCK | 1 | W41488 | 2 | KCK | 2 | KGLX 104423 | 2026-09-09 | 2026-09-11 | 0 |
| C16-3 | 20-2105 | BRAKE SHOE, 2 IN COMP, H4 (KESSLER) | 8 | W41205 | 3 | FTM | 1 | KGLX 104093 | 2026-09-09 | 2026-09-11 | 0 |
| C16-3 | 20-2105 | BRAKE SHOE, 2 IN COMP, H4 (KESSLER) | 8 | W41292 | 3 | GAL | 1 | PRLX 9013 | 2026-09-09 | 2026-09-10 | 0 |
| D11-2 | 30-3130 | ADAPTER PAD, POLYMER, CL K | 8 | W41030 | 2 | KCK | 1 | KGLX 104019 | 2026-09-09 | 2026-09-11 | 0 |
| D23-2 | 30-3101 | ROLLER BRG, CL K 6-1/2 X 9, RECOND | 2 | W41058 | 2 | NLR | 1 | KGLX 104292 | 2026-09-09 | 2026-09-14 | 0 |
| E14-1 | 10-1240 | YOKE, Y40AE, GR E | 1 | W41301 | 1 | HAM | 2 | HGTX 5941 | 2026-09-09 | 2026-09-10 | 0 |
| E22-3 | 10-1280 | FOLLOWER BLOCK, E TYPE | 8 | W41110 | 2 | FTM | 2 | PGM 26-14 | 2026-09-09 | 2026-09-11 | 0 |
| F20-4 | 10-1291 | DRAFT KEY, 1-1/2 X 6, W/RETAINER | 1 | W41162 | 1 | NLR | 1 | PRLX 8276 | 2026-09-09 | 2026-09-14 | 0 |
| G11-5 | 20-2155 | ANGLE COCK, 1-1/4, BALL | 1 | W41355 | 3 | GAL | 1 | CNEX 340206 | 2026-09-09 | 2026-09-10 | 0 |
| G17-3 | 20-2160 | AIR HOSE ASSY, 1-3/8 X 22 | 2 | W40640 | 2 | FTM | 1 | KGLX 104867 | 2026-09-09 | 2026-09-11 | 0 |
| G17-3 | 20-2160 | AIR HOSE ASSY, 1-3/8 X 22 | 2 | W41104 | 4 | KCK | 1 | HGTX 5846 | 2026-09-09 | 2026-09-11 | 0 |
| G21-4 | 10-1210 | KNUCKLE, E50BE, GR E | 2 | W41475 | 4 | GAL | 1 | BRDX 61706 | 2026-09-09 | 2026-09-10 | 0 |
| G28-3 | 40-4144 | EYEBOLT, MANWAY, 1 IN, W/NUT | 6 | W41076 | 4 | GAL | 1 | MWTX 27878 | 2026-09-09 | 2026-09-10 | 0 |
| G28-3 | 40-4144 | EYEBOLT, MANWAY, 1 IN, W/NUT | 7 | W41203 | 1 | GAL | 2 | PGM 26-09 | 2026-09-09 | 2026-09-10 | 0 |

**Sheet: Expedite List**

| Expedite List: by buyer |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Buyer | Supplier | PO | Ln | Item | Description | PO Qty Open | Promise Date | Qty Owed to B/O | P1 Lines | P2 Lines | Cars Waiting (P1) | Needed on Dock | Ask |
| S. Mensah | Marlow Air Brake | 448126 | 5 | 20-2171 | SLACK ADJUSTER, 24 IN TAKE-UP | 8 | 2026-10-16 | 4 | 2 | 1 | CNEX 340287, PRLX 8237 | Now | Pull in, or ship 3 ahead |
| S. Mensah | Sauk Trail Hatch &amp; Gate | 447266 | 2 | 50-5110 | HATCH COVER, TROUGH, FRP, 14 FT | 6 | 2026-09-08 | 6 | 2 | 0 | PRLX 8952, PRLX 8834 | Now | Pull in, or ship 6 ahead |
| S. Mensah | Sauk Trail Hatch &amp; Gate | 447266 | 3 | 50-5130 | SEAL KIT, OUTLET GATE | 12 | 2026-08-25 | 10 | 2 | 0 | PRLX 9075, BRDX 61657 | Now | Promise passed. Get a firm ship date |
| S. Mensah | Great Bend Gasket | 447263 | 1 | 40-4121 | GASKET, MANWAY, 20 IN, EPDM | 24 | 2026-09-08 | 24 | 1 | 1 | KGLX 104383 | Now | Pull in, or ship 19 ahead |
| S. Mensah | Lindqvist Valve &amp; Fitting | 448147 | 1 | 40-4102 | PRESS RELIEF VALVE, 165 PSI, SS | 6 | 2026-10-09 | 5 | 1 | 1 | KGLX 104528 | Now | Pull in, or ship 3 ahead |
| S. Mensah | Lindqvist Valve &amp; Fitting | 447258 | 2 | 40-4110 | BTM OUTLET VALVE, 4 IN BALL, SS | 2 | 2026-09-10 | 2 | 1 | 0 | MWTX 27036 | Now | Pull in, or ship 1 ahead |
| S. Mensah | Sauk Trail Hatch &amp; Gate | 448166 | 1 | 50-5101 | OUTLET GATE, GRAVITY, 30 X 30 | 8 | 2026-10-13 | 8 | 0 | 3 |   | Now | Pull in, or ship 8 ahead |
| S. Mensah | Marlow Air Brake | 447236 | 5 | 20-2192 | HAND BRAKE, VERT WHEEL, NON-SPIN | 5 | 2026-08-14 | 5 | 0 | 2 |   | Now | Promise passed. Get a firm ship date |
| S. Mensah | Peoria Forge &amp; Fastener | None |   | 60-6121 | HANDHOLD, 24 IN, BOLTED |   |   | 10 | 0 | 2 |   | Now | Place PO for 10 short |
| S. Mensah | Lindqvist Valve &amp; Fitting | 448147 | 3 | 40-4110 | BTM OUTLET VALVE, 4 IN BALL, SS | 4 | 2026-10-30 | 2 | 0 | 1 |   | 2026-09-17 | Pull in, or ship 1 ahead |
| S. Mensah | Lindqvist Valve &amp; Fitting | 447258 | 3 | 40-4130 | VACUUM RELIEF VALVE, 2-1/2 | 4 | 2026-08-21 | 4 | 0 | 1 |   | Now | Promise passed. Get a firm ship date |
| S. Mensah | Marlow Air Brake | None |   | 20-2192 | HAND BRAKE, VERT WHEEL, NON-SPIN |   |   | 4 | 0 | 1 |   | Now | Place PO for 4 short |
| S. Mensah | Sauk Trail Hatch &amp; Gate | 447266 | 1 | 50-5101 | OUTLET GATE, GRAVITY, 30 X 30 | 6 | 2026-08-28 | 6 | 0 | 1 |   | 2026-09-09 | Promise passed. Get a firm ship date |
| S. Mensah | Sauk Trail Hatch &amp; Gate | 448166 | 2 | 50-5110 | HATCH COVER, TROUGH, FRP, 14 FT | 12 | 2026-09-22 | 11 | 0 | 1 |   | Now | Pull in, or ship 7 ahead |
| S. Mensah | Lindqvist Valve &amp; Fitting | None |   | 40-4130 | VACUUM RELIEF VALVE, 2-1/2 |   |   | 3 | 0 | 0 |   | Now | Place PO for 3 short |
| S. Mensah | Marlow Air Brake | None |   | 20-2140 | CTRL VALVE, SERVICE PORTION, RECOND |   |   | 6 | 0 | 0 |   | 2026-09-28 | Place PO for 6 short |
| S. Mensah | Marlow Air Brake | None |   | 20-2180 | EMPTY/LOAD DEVICE, 50 PCT |   |   | 2 | 0 | 0 |   | 2026-09-17 | Place PO for 2 short |
| Y. Gomez | Ohio Valley Draft Gear | 447227 | 1 | 10-1260 | DRAFT GEAR, 24-5/8, M-901E | 20 | 2026-09-02 | 10 | 2 | 1 | BRDX 61696, HGTX 5576 | Now | Promise passed. Get a firm ship date |
| Y. Gomez | Tri-Rivers Steel Castings | 447659 | 1 | 30-3120 | BRG ADAPTER, CL K, NARROW | 24 | 2026-09-09 | 24 | 2 | 0 | MWTX 27798, MWTX 27036 | Now | Pull in, or ship 16 ahead |
| Y. Gomez | Delmar Spring &amp; Forge | 447245 | 1 | 30-3145 | SIDE BRG, CONST CONTACT, 5-1/16 (DELMAR) | 16 | 2026-08-31 | 16 | 1 | 1 | CNEX 340238 | Now | Promise passed. Get a firm ship date |
| Y. Gomez | Delmar Spring &amp; Forge | 447245 | 2 | 30-3175 | CTR PLATE LINER, 16 IN, HORIZ | 12 | 2026-09-18 | 4 | 1 | 1 | PRLX 8237 | 2026-09-10 | Pull in, or ship 4 ahead |
| Y. Gomez | Tri-Rivers Steel Castings | 447212 | 5 | 10-1245 | YOKE, Y45AE, GR E | 2 | 2026-09-03 | 2 | 1 | 1 | HGTX 5698 | Now | Promise passed. Get a firm ship date |
| Y. Gomez | Tri-Rivers Steel Castings | 448105 | 11 | 30-3181 | BOLSTER, 110T, 16 IN BOWL | 2 | 2026-10-01 | 2 | 1 | 1 | BRDX 61249 | Now | Pull in, or ship 2 ahead |
| Y. Gomez | Tri-Rivers Steel Castings | 447212 | 6 | 20-2204 | BRAKE BEAM, NO. 18, UNIT | 6 | 2026-09-08 | 6 | 1 | 0 | KGLX 104093 | Now | Pull in, or ship 4 ahead |
| Y. Gomez | Tri-Rivers Steel Castings | 448105 | 9 | 30-3150 | FRICTION WEDGE, SPLIT, DI | 40 | 2026-09-22 | 8 | 1 | 0 | HGTX 5171 | Now | Pull in, or ship 8 ahead |
| Y. Gomez | Hollis Bearing Co. | 448116 | 1 | 30-3101 | ROLLER BRG, CL K 6-1/2 X 9, RECOND | 48 | 2026-09-25 | 48 | 0 | 3 |   | Now | Pull in, or ship 42 ahead |
| Y. Gomez | Tri-Rivers Steel Castings | 447212 | 3 | 10-1210 | KNUCKLE, E50BE, GR E | 24 | 2026-09-10 | 22 | 0 | 3 |   | Now | Pull in, or ship 13 ahead |
| Y. Gomez | Tri-Rivers Steel Castings | 447212 | 2 | 10-1190 | COUPLER, F70DE, GR E | 4 | 2026-09-04 | 3 | 0 | 2 |   | Now | Promise passed. Get a firm ship date |
| Y. Gomez | Hollis Bearing Co. | 447218 | 2 | 30-3130 | ADAPTER PAD, POLYMER, CL K | 40 | 2026-09-11 | 32 | 0 | 1 |   | 2026-09-08 | Pull in, or ship 32 ahead |
| Y. Gomez | Tri-Rivers Steel Castings | 447212 | 4 | 10-1211 | KNUCKLE, F51AE, GR E | 12 | 2026-08-28 | 10 | 0 | 1 |   | 2026-09-08 | Promise passed. Get a firm ship date |
| Y. Gomez | Tri-Rivers Steel Castings | 448105 | 4 | 10-1240 | YOKE, Y40AE, GR E | 10 | 2026-09-17 | 4 | 0 | 1 |   | 2026-09-11 | Pull in, or ship 1 ahead |
| Y. Gomez | Tri-Rivers Steel Castings | 447212 | 9 | 30-3180 | SIDE FRAME, 110T, CL K | 2 | 2026-09-11 | 2 | 0 | 1 |   | Now | Pull in, or ship 1 ahead |
| Y. Gomez | Delmar Spring &amp; Forge | None |   | 30-3145 | SIDE BRG, CONST CONTACT, 5-1/16 (DELMAR) |   |   | 6 | 0 | 0 |   | 2026-09-29 | Place PO for 6 short |
| Y. Gomez | Hollis Bearing Co. | 447218 | 1 | 30-3101 | ROLLER BRG, CL K 6-1/2 X 9, RECOND | 48 | 2026-09-04 | 2 | 0 | 0 |   | Now | Promise passed. Get a firm ship date and tracking |
| Y. Gomez | Tri-Rivers Steel Castings | None |   | 10-1245 | YOKE, Y45AE, GR E |   |   | 2 | 0 | 0 |   | 2026-09-17 | Place PO for 2 short |

## open\_backorders\_2026-09-14.xlsx

[Open the file](inputs/open_backorders_2026-09-14.xlsx) · Excel workbook, 16 KB

**Sheet: BO\_OPEN**

| MMS-240  OPEN BACK ORDER LINES   SHIP FROM: CS BEDFORD PARK |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RUN 09/14/2026 06:15   SEL: STATUS=B   ALL SHOPS |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Order | Ln | Shop | Pri | Car / Project | Item | Description | UM | Order Dt | Need Dt | Qty Ord | Qty Shp | Qty B/O | Unit Cost |
| W39149 | 1 | FTM | 3 | SHOP STOCK | 20-2192 | HAND BRAKE, VERT WHEEL, NON-SPIN | EA | 2026-07-08 | 2026-07-29 | 3 | 0 | 3 | 338 |
| W39238 | 1 | KCK | 2 | PGM 26-14 | 10-1210 | KNUCKLE, E50BE, GR E | EA | 2026-07-10 | 2026-07-29 | 10 | 0 | 10 | 118.75 |
| W39240 | 3 | DEC | 2 | KGLX 104743 | 20-2192 | HAND BRAKE, VERT WHEEL, NON-SPIN | EA | 2026-07-10 | 2026-08-06 | 1 | 0 | 1 | 338 |
| W39248 | 3 | HAM | 3 | SHOP STOCK | 20-2171 | SLACK ADJUSTER, 24 IN TAKE-UP | EA | 2026-07-10 | 2026-07-31 | 1 | 0 | 1 | 372 |
| W39381 | 1 | NLR | 2 | PGM 26-11 | 50-5110 | HATCH COVER, TROUGH, FRP, 14 FT | EA | 2026-07-14 | 2026-08-07 | 7 | 0 | 7 | 287 |
| W39785 | 3 | DEC | 3 | SHOP STOCK | 60-6102 | SILL STEP, STD, BOLTED | EA | 2026-07-24 | 2026-08-21 | 7 | 0 | 7 | 26.9 |
| W39789 | 4 | FTM | 2 | PGM 26-11 | 30-3101 | ROLLER BRG, CL K 6-1/2 X 9, RECOND | EA | 2026-07-24 | 2026-08-07 | 16 | 0 | 16 | 164 |
| W39801 | 4 | HAM | 3 | SHOP STOCK | 40-4130 | VACUUM RELIEF VALVE, 2-1/2 | EA | 2026-07-24 | 2026-08-07 | 3 | 0 | 3 | 396 |
| W39809 | 3 | KCK | 2 | PGM 26-09 | 20-2192 | HAND BRAKE, VERT WHEEL, NON-SPIN | EA | 2026-07-24 | 2026-08-17 | 5 | 0 | 5 | 338 |
| W40060 | 3 | HAM | 3 | SHOP STOCK | 20-2236 | DIRT COLLECTOR W/CUTOUT COCK | EA | 2026-07-31 | 2026-08-14 | 6 | 0 | 6 | 82.4 |
| W40171 | 4 | DEC | 2 | CNEX 340607 | 10-1190 | COUPLER, F70DE, GR E | EA | 2026-08-03 | 2026-08-31 | 1 | 0 | 1 | 1412 |
| W40212 | 4 | NLR | 2 | PGM 26-11 | 50-5101 | OUTLET GATE, GRAVITY, 30 X 30 | EA | 2026-08-04 | 2026-09-02 | 6 | 0 | 6 | 1095 |
| W40315 | 2 | NLR | 3 | SHOP STOCK | 60-6140 | LOCKBOLT, 7/8 X 3, W/COLLAR | EA | 2026-08-06 | 2026-08-27 | 100 | 0 | 100 | 2.18 |
| W40341 | 1 | GAL | 2 | PGM 26-11 | 10-1245 | YOKE, Y45AE, GR E | EA | 2026-08-07 | 2026-08-19 | 1 | 0 | 1 | 447 |
| W40349 | 1 | HAM | 3 | SHOP STOCK | 30-3145 | SIDE BRG, CONST CONTACT, 5-1/16 (DELMAR) | EA | 2026-08-07 | 2026-08-28 | 6 | 0 | 6 | 88 |
| W40466 | 3 | GAL | 2 | PRLX 8541 | 10-1210 | KNUCKLE, E50BE, GR E | EA | 2026-08-10 | 2026-09-02 | 2 | 0 | 2 | 118.75 |
| W40482 | 4 | KCK | 3 | SHOP STOCK | 40-4110 | BTM OUTLET VALVE, 4 IN BALL, SS | EA | 2026-08-10 | 2026-08-31 | 1 | 0 | 1 | 2140 |
| W40548 | 1 | HAM | 2 | PGM 26-14 | 30-3130 | ADAPTER PAD, POLYMER, CL K | EA | 2026-08-12 | 2026-09-10 | 32 | 0 | 32 | 22.1 |
| W40584 | 4 | KCK | 3 | SHOP STOCK | 10-1211 | KNUCKLE, F51AE, GR E | EA | 2026-08-13 | 2026-09-11 | 3 | 0 | 3 | 131.2 |
| W40619 | 1 | GAL | 2 | PGM 26-11 | 30-3101 | ROLLER BRG, CL K 6-1/2 X 9, RECOND | EA | 2026-08-14 | 2026-09-08 | 24 | 0 | 24 | 164 |
| W40624 | 3 | NLR | 2 | PGM 26-09 | 10-1240 | YOKE, Y40AE, GR E | EA | 2026-08-14 | 2026-09-17 | 1 | 0 | 1 | 412 |
| W40638 | 3 | KCK | 1 | BRDX 61696 | 10-1260 | DRAFT GEAR, 24-5/8, M-901E | EA | 2026-08-14 | 2026-08-19 | 2 | 0 | 2 | 386 |
| W40646 | 3 | GAL | 2 | PGM 26-09 | 40-4130 | VACUUM RELIEF VALVE, 2-1/2 | EA | 2026-08-14 | 2026-08-27 | 4 | 0 | 4 | 396 |
| W40647 | 1 | GAL | 3 | SHOP STOCK | 40-4102 | PRESS RELIEF VALVE, 165 PSI, SS | EA | 2026-08-14 | 2026-08-28 | 2 | 0 | 2 | 1488 |
| W40764 | 3 | KCK | 2 | MWTX 27386 | 60-6121 | HANDHOLD, 24 IN, BOLTED | EA | 2026-08-17 | 2026-09-09 | 4 | 0 | 4 | 13.6 |
| W40771 | 1 | GAL | 3 | SHOP STOCK | 30-3101 | ROLLER BRG, CL K 6-1/2 X 9, RECOND | EA | 2026-08-18 | 2026-09-09 | 8 | 0 | 8 | 164 |
| W40776 | 1 | GAL | 2 | CNEX 340025 | 10-1260 | DRAFT GEAR, 24-5/8, M-901E | EA | 2026-08-18 | 2026-09-16 | 1 | 0 | 1 | 386 |
| W40814 | 1 | KCK | 2 | HGTX 5564 | 30-3181 | BOLSTER, 110T, 16 IN BOWL | EA | 2026-08-19 | 2026-09-03 | 1 | 0 | 1 | 1730 |
| W40847 | 4 | KCK | 2 | HGTX 5164 | 10-1210 | KNUCKLE, E50BE, GR E | EA | 2026-08-19 | 2026-09-01 | 1 | 0 | 1 | 118.75 |
| W40850 | 1 | DEC | 3 | SHOP STOCK | 50-5101 | OUTLET GATE, GRAVITY, 30 X 30 | EA | 2026-08-20 | 2026-09-11 | 5 | 0 | 5 | 1095 |
| W40891 | 4 | NLR | 2 | BRDX 61179 | 30-3175 | CTR PLATE LINER, 16 IN, HORIZ | EA | 2026-08-21 | 2026-09-22 | 2 | 0 | 2 | 28.9 |
| W40892 | 4 | FTM | 3 | SHOP STOCK | 20-2141 | CTRL VALVE, EMERG PORTION, RECOND | EA | 2026-08-21 | 2026-09-14 | 6 | 2 | 4 | 296 |
| W40908 | 4 | GAL | 3 | SHOP STOCK | 60-6102 | SILL STEP, STD, BOLTED | EA | 2026-08-21 | 2026-09-14 | 6 | 0 | 6 | 26.9 |
| W40924 | 1 | GAL | 1 | CNEX 340238 | 30-3145 | SIDE BRG, CONST CONTACT, 5-1/16 (DELMAR) | EA | 2026-08-21 | 2026-08-31 | 4 | 0 | 4 | 88 |
| W40928 | 4 | GAL | 3 | SHOP STOCK | 10-1260 | DRAFT GEAR, 24-5/8, M-901E | EA | 2026-08-21 | 2026-09-14 | 6 | 0 | 6 | 386 |
| W41054 | 1 | DEC | 2 | CNEX 340163 | 30-3180 | SIDE FRAME, 110T, CL K | EA | 2026-08-25 | 2026-09-04 | 1 | 0 | 1 | 1265 |
| W41073 | 2 | GAL | 3 | SHOP STOCK | 20-2105 | BRAKE SHOE, 2 IN COMP, H4 (KESSLER) | EA | 2026-08-25 | 2026-09-09 | 176 | 0 | 176 | 6.85 |
| W41081 | 2 | DEC | 1 | PRLX 9075 | 50-5130 | SEAL KIT, OUTLET GATE | KT | 2026-08-25 | 2026-09-01 | 2 | 0 | 2 | 44.75 |
| W41091 | 4 | DEC | 1 | BRDX 61657 | 50-5130 | SEAL KIT, OUTLET GATE | KT | 2026-08-26 | 2026-09-02 | 2 | 0 | 2 | 44.75 |
| W41120 | 3 | NLR | 1 | HGTX 5698 | 10-1245 | YOKE, Y45AE, GR E | EA | 2026-08-26 | 2026-08-31 | 1 | 0 | 1 | 447 |
| W41133 | 2 | HAM | 2 | BRDX 61581 | 30-3145 | SIDE BRG, CONST CONTACT, 5-1/16 (DELMAR) | EA | 2026-08-27 | 2026-09-28 | 4 | 0 | 4 | 88 |
| W41143 | 3 | GAL | 2 | PGM 26-14 | 20-2155 | ANGLE COCK, 1-1/4, BALL | EA | 2026-08-27 | 2026-09-24 | 13 | 0 | 13 | 46.8 |
| W41170 | 2 | GAL | 3 | SHOP STOCK | 20-2180 | EMPTY/LOAD DEVICE, 50 PCT | EA | 2026-08-28 | 2026-09-21 | 2 | 0 | 2 | 524 |
| W41186 | 1 | FTM | 1 | BRDX 61249 | 30-3181 | BOLSTER, 110T, 16 IN BOWL | EA | 2026-08-28 | 2026-09-04 | 1 | 0 | 1 | 1730 |
| W41190 | 1 | GAL | 2 | BRDX 61626 | 50-5101 | OUTLET GATE, GRAVITY, 30 X 30 | EA | 2026-08-28 | 2026-09-23 | 1 | 0 | 1 | 1095 |
| W41192 | 3 | DEC | 2 | KGLX 104356 | 10-1211 | KNUCKLE, F51AE, GR E | EA | 2026-08-28 | 2026-10-02 | 1 | 0 | 1 | 131.2 |
| W41195 | 3 | GAL | 3 | SHOP STOCK | 10-1291 | DRAFT KEY, 1-1/2 X 6, W/RETAINER | EA | 2026-08-28 | 2026-09-21 | 3 | 0 | 3 | 54.1 |
| W41198 | 1 | DEC | 3 | SHOP STOCK | 10-1211 | KNUCKLE, F51AE, GR E | EA | 2026-08-28 | 2026-09-28 | 6 | 0 | 6 | 131.2 |
| W41202 | 2 | HAM | 1 | PRLX 8834 | 50-5110 | HATCH COVER, TROUGH, FRP, 14 FT | EA | 2026-08-28 | 2026-09-03 | 2 | 0 | 2 | 287 |
| W41208 | 4 | KCK | 1 | KGLX 104528 | 40-4102 | PRESS RELIEF VALVE, 165 PSI, SS | EA | 2026-08-28 | 2026-09-02 | 1 | 0 | 1 | 1488 |
| W41209 | 4 | FTM | 2 | MWTX 27253 | 40-4110 | BTM OUTLET VALVE, 4 IN BALL, SS | EA | 2026-08-28 | 2026-09-18 | 1 | 0 | 1 | 2140 |
| W41291 | 3 | GAL | 1 | MWTX 27036 | 30-3120 | BRG ADAPTER, CL K, NARROW | EA | 2026-08-31 | 2026-09-04 | 8 | 0 | 8 | 41.5 |
| W41291 | 4 | GAL | 1 | MWTX 27036 | 40-4110 | BTM OUTLET VALVE, 4 IN BALL, SS | EA | 2026-08-31 | 2026-09-04 | 1 | 0 | 1 | 2140 |
| W41302 | 3 | DEC | 3 | SHOP STOCK | 60-6102 | SILL STEP, STD, BOLTED | EA | 2026-08-31 | 2026-09-15 | 8 | 0 | 8 | 26.9 |
| W41318 | 2 | HAM | 3 | SHOP STOCK | 10-1240 | YOKE, Y40AE, GR E | EA | 2026-08-31 | 2026-09-29 | 3 | 0 | 3 | 412 |
| W41320 | 2 | DEC | 2 | PGM 26-11 | 30-3180 | SIDE FRAME, 110T, CL K | EA | 2026-08-31 | 2026-09-23 | 1 | 0 | 1 | 1265 |
| W41332 | 3 | HAM | 2 | PGM 26-11 | 10-1190 | COUPLER, F70DE, GR E | EA | 2026-09-01 | 2026-10-05 | 2 | 0 | 2 | 1412 |

… (76 more rows in the original file)

## open\_po\_lines\_2026-09-14.csv

[Open the file](inputs/open_po_lines_2026-09-14.csv) · CSV table, 8 KB

| PO | Ln | Supplier | Buyer | Item | Description | Placed | Orig Promise | Promise Dt | Qty Ord | Qty Rcvd | Qty Open | Dock |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 447212 | 2 | Tri-Rivers Steel Castings | Y. Gomez | 10-1190 | COUPLER, F70DE, GR E | 06/24/2026 | 08/14/2026 | 09/04/2026 | 6 | 2 | 4 | CS |
| 447212 | 3 | Tri-Rivers Steel Castings | Y. Gomez | 10-1210 | KNUCKLE, E50BE, GR E | 06/24/2026 | 09/10/2026 | 09/10/2026 | 40 | 32 | 8 | CS |
| 447212 | 4 | Tri-Rivers Steel Castings | Y. Gomez | 10-1211 | KNUCKLE, F51AE, GR E | 06/24/2026 | 08/28/2026 | 08/28/2026 | 12 | 0 | 12 | CS |
| 447212 | 5 | Tri-Rivers Steel Castings | Y. Gomez | 10-1245 | YOKE, Y45AE, GR E | 06/24/2026 | 09/03/2026 | 09/03/2026 | 8 | 6 | 2 | CS |
| 447212 | 6 | Tri-Rivers Steel Castings | Y. Gomez | 20-2204 | BRAKE BEAM, NO. 18, UNIT | 06/24/2026 | 08/17/2026 | 09/08/2026 | 24 | 22 | 2 | CS |
| 447227 | 1 | Ohio Valley Draft Gear | Y. Gomez | 10-1260 | DRAFT GEAR, 24-5/8, M-901E | 06/26/2026 | 08/12/2026 | 09/02/2026 | 20 | 0 | 20 | CS |
| 447236 | 3 | Marlow Air Brake | S. Mensah | 20-2171 | SLACK ADJUSTER, 24 IN TAKE-UP | 06/29/2026 | 08/26/2026 | 08/26/2026 | 8 | 5 | 3 | CS |
| 447236 | 4 | Marlow Air Brake | S. Mensah | 20-2180 | EMPTY/LOAD DEVICE, 50 PCT | 06/29/2026 | 09/16/2026 | 09/16/2026 | 4 | 0 | 4 | CS |
| 447236 | 5 | Marlow Air Brake | S. Mensah | 20-2192 | HAND BRAKE, VERT WHEEL, NON-SPIN | 06/29/2026 | 08/14/2026 | 08/14/2026 | 8 | 3 | 5 | CS |
| 447236 | 7 | Marlow Air Brake | S. Mensah | 20-2230 | RETAINING VALVE, 3 POS | 06/29/2026 | 08/20/2026 | 09/03/2026 | 12 | 0 | 12 | CS |
| 447238 | 1 | Kessler Friction Products | S. Mensah | 20-2105 | BRAKE SHOE, 2 IN COMP, H4 (KESSLER) | 06/24/2026 | 08/25/2026 | 09/09/2026 | 720 | 480 | 240 | CS |
| 447245 | 1 | Delmar Spring &amp; Forge | Y. Gomez | 30-3145 | SIDE BRG, CONST CONTACT, 5-1/16 (DELMAR) | 06/25/2026 | 08/17/2026 | 08/31/2026 | 16 | 0 | 16 | CS |
| 447245 | 2 | Delmar Spring &amp; Forge | Y. Gomez | 30-3175 | CTR PLATE LINER, 16 IN, HORIZ | 06/25/2026 | 09/11/2026 | 09/18/2026 | 12 | 0 | 12 | CS |
| 447258 | 2 | Lindqvist Valve &amp; Fitting | S. Mensah | 40-4110 | BTM OUTLET VALVE, 4 IN BALL, SS | 06/26/2026 | 09/10/2026 | 09/10/2026 | 4 | 2 | 2 | CS |
| 447258 | 3 | Lindqvist Valve &amp; Fitting | S. Mensah | 40-4130 | VACUUM RELIEF VALVE, 2-1/2 | 06/26/2026 | 08/21/2026 | 08/21/2026 | 4 | 0 | 4 | CS |
| 447258 | 4 | Lindqvist Valve &amp; Fitting | S. Mensah | 40-4150 | CAP, BTM OUTLET, 4 IN, W/CHAIN | 06/26/2026 | 08/12/2026 | 09/02/2026 | 10 | 0 | 10 | CS |
| 447263 | 2 | Great Bend Gasket | S. Mensah | 40-4122 | GASKET, MANWAY, 20 IN, PTFE ENV | 06/29/2026 | 09/11/2026 | 09/11/2026 | 50 | 0 | 50 | CS |
| 447266 | 1 | Sauk Trail Hatch &amp; Gate | S. Mensah | 50-5101 | OUTLET GATE, GRAVITY, 30 X 30 | 06/24/2026 | 08/14/2026 | 08/28/2026 | 8 | 2 | 6 | CS |
| 447266 | 2 | Sauk Trail Hatch &amp; Gate | S. Mensah | 50-5110 | HATCH COVER, TROUGH, FRP, 14 FT | 06/24/2026 | 08/24/2026 | 09/08/2026 | 16 | 14 | 2 | CS |
| 447266 | 3 | Sauk Trail Hatch &amp; Gate | S. Mensah | 50-5130 | SEAL KIT, OUTLET GATE | 06/24/2026 | 08/25/2026 | 08/25/2026 | 12 | 0 | 12 | CS |
| 447659 | 1 | Tri-Rivers Steel Castings | Y. Gomez | 30-3120 | BRG ADAPTER, CL K, NARROW | 07/15/2026 | 09/09/2026 | 09/09/2026 | 24 | 0 | 24 | CS |
| 448105 | 1 | Tri-Rivers Steel Castings | Y. Gomez | 10-1160 | COUPLER, SE60EE, DBL SHELF, GR E | 08/06/2026 | 10/09/2026 | 10/09/2026 | 6 | 0 | 6 | CS |
| 448105 | 2 | Tri-Rivers Steel Castings | Y. Gomez | 10-1172 | COUPLER, SBE60EE, BTM SHELF, GR E | 08/06/2026 | 08/28/2026 | 09/21/2026 | 8 | 0 | 8 | CS |
| 448105 | 3 | Tri-Rivers Steel Castings | Y. Gomez | 10-1210 | KNUCKLE, E50BE, GR E | 08/06/2026 | 10/02/2026 | 10/09/2026 | 60 | 0 | 60 | CS |
| 448105 | 4 | Tri-Rivers Steel Castings | Y. Gomez | 10-1240 | YOKE, Y40AE, GR E | 08/06/2026 | 08/26/2026 | 09/17/2026 | 10 | 0 | 10 | CS |
| 448105 | 5 | Tri-Rivers Steel Castings | Y. Gomez | 10-1280 | FOLLOWER BLOCK, E TYPE | 08/06/2026 | 09/11/2026 | 10/02/2026 | 12 | 0 | 12 | CS |
| 448105 | 6 | Tri-Rivers Steel Castings | Y. Gomez | 20-2204 | BRAKE BEAM, NO. 18, UNIT | 08/06/2026 | 09/21/2026 | 09/28/2026 | 24 | 0 | 24 | CS |
| 448105 | 7 | Tri-Rivers Steel Castings | Y. Gomez | 20-2205 | BRAKE BEAM, NO. 24, UNIT | 08/06/2026 | 09/21/2026 | 10/12/2026 | 12 | 0 | 12 | CS |
| 448105 | 8 | Tri-Rivers Steel Castings | Y. Gomez | 30-3120 | BRG ADAPTER, CL K, NARROW | 08/06/2026 | 09/28/2026 | 10/05/2026 | 48 | 0 | 48 | CS |
| 448105 | 9 | Tri-Rivers Steel Castings | Y. Gomez | 30-3150 | FRICTION WEDGE, SPLIT, DI | 08/06/2026 | 08/31/2026 | 09/22/2026 | 40 | 0 | 40 | CS |
| 448105 | 10 | Tri-Rivers Steel Castings | Y. Gomez | 30-3180 | SIDE FRAME, 110T, CL K | 08/06/2026 | 10/02/2026 | 10/23/2026 | 4 | 0 | 4 | CS |
| 448105 | 11 | Tri-Rivers Steel Castings | Y. Gomez | 30-3181 | BOLSTER, 110T, 16 IN BOWL | 08/06/2026 | 09/17/2026 | 10/01/2026 | 2 | 0 | 2 | CS |
| 448116 | 1 | Hollis Bearing Co. | Y. Gomez | 30-3101 | ROLLER BRG, CL K 6-1/2 X 9, RECOND | 08/07/2026 | 09/25/2026 | 09/25/2026 | 48 | 0 | 48 | CS |
| 448116 | 2 | Hollis Bearing Co. | Y. Gomez | 30-3102 | ROLLER BRG, CL F 6-1/2 X 12, RECOND | 08/07/2026 | 09/16/2026 | 09/16/2026 | 32 | 0 | 32 | CS |
| 448116 | 3 | Hollis Bearing Co. | Y. Gomez | 30-3103 | ROLLER BRG, CL E 6 X 11, RECOND | 08/07/2026 | 09/23/2026 | 10/14/2026 | 32 | 0 | 32 | CS |
| 448116 | 4 | Hollis Bearing Co. | Y. Gomez | 30-3130 | ADAPTER PAD, POLYMER, CL K | 08/07/2026 | 09/09/2026 | 09/23/2026 | 96 | 0 | 96 | CS |
| 448116 | 5 | Hollis Bearing Co. | Y. Gomez | 30-3146 | SIDE BRG, CONST CONTACT, 5-1/16 (HOLLIS) | 08/07/2026 | 10/12/2026 | 10/12/2026 | 24 | 0 | 24 | CS |
| 448122 | 1 | Ohio Valley Draft Gear | Y. Gomez | 10-1264 | DRAFT GEAR, 24-5/8, M-901G | 08/10/2026 | 09/25/2026 | 09/25/2026 | 12 | 0 | 12 | CS |
| 448126 | 1 | Marlow Air Brake | S. Mensah | 20-2106 | BRAKE SHOE, 2 IN COMP, H4 (MARLOW) | 08/11/2026 | 09/22/2026 | 10/06/2026 | 240 | 0 | 240 | CS |
| 448126 | 2 | Marlow Air Brake | S. Mensah | 20-2141 | CTRL VALVE, EMERG PORTION, RECOND | 08/11/2026 | 09/03/2026 | 09/18/2026 | 10 | 0 | 10 | CS |
| 448126 | 5 | Marlow Air Brake | S. Mensah | 20-2171 | SLACK ADJUSTER, 24 IN TAKE-UP | 08/11/2026 | 10/16/2026 | 10/16/2026 | 8 | 0 | 8 | CS |
| 448126 | 6 | Marlow Air Brake | S. Mensah | 20-2218 | BRAKE CYL, 10 X 12, BODY MTD | 08/11/2026 | 09/23/2026 | 09/30/2026 | 6 | 0 | 6 | CS |
| 448126 | 7 | Marlow Air Brake | S. Mensah | 20-2236 | DIRT COLLECTOR W/CUTOUT COCK | 08/11/2026 | 09/08/2026 | 09/15/2026 | 12 | 0 | 12 | CS |
| 448139 | 1 | Kessler Friction Products | S. Mensah | 20-2105 | BRAKE SHOE, 2 IN COMP, H4 (KESSLER) | 08/06/2026 | 09/08/2026 | 09/29/2026 | 480 | 0 | 480 | CS |
| 448139 | 2 | Kessler Friction Products | S. Mensah | 20-2110 | BRAKE SHOE, 1-1/2 IN COMP, H3 | 08/06/2026 | 09/17/2026 | 09/24/2026 | 320 | 0 | 320 | CS |
| 448144 | 1 | Delmar Spring &amp; Forge | Y. Gomez | 30-3162 | SPRING, D5 OUTER | 08/07/2026 | 09/09/2026 | 09/30/2026 | 72 | 0 | 72 | CS |
| 448144 | 2 | Delmar Spring &amp; Forge | Y. Gomez | 30-3163 | SPRING, D5 INNER | 08/07/2026 | 09/23/2026 | 09/30/2026 | 72 | 0 | 72 | CS |
| 448147 | 1 | Lindqvist Valve &amp; Fitting | S. Mensah | 40-4102 | PRESS RELIEF VALVE, 165 PSI, SS | 08/10/2026 | 09/25/2026 | 10/09/2026 | 6 | 0 | 6 | CS |
| 448147 | 2 | Lindqvist Valve &amp; Fitting | S. Mensah | 40-4103 | PRESS RELIEF VALVE, 75 PSI, SS | 08/10/2026 | 10/09/2026 | 10/09/2026 | 4 | 0 | 4 | CS |
| 448147 | 3 | Lindqvist Valve &amp; Fitting | S. Mensah | 40-4110 | BTM OUTLET VALVE, 4 IN BALL, SS | 08/10/2026 | 10/23/2026 | 10/30/2026 | 4 | 0 | 4 | CS |
| 448166 | 1 | Sauk Trail Hatch &amp; Gate | S. Mensah | 50-5101 | OUTLET GATE, GRAVITY, 30 X 30 | 08/06/2026 | 10/06/2026 | 10/13/2026 | 8 | 0 | 8 | CS |
| 448166 | 2 | Sauk Trail Hatch &amp; Gate | S. Mensah | 50-5110 | HATCH COVER, TROUGH, FRP, 14 FT | 08/06/2026 | 09/15/2026 | 09/22/2026 | 12 | 0 | 12 | CS |
| 448166 | 3 | Sauk Trail Hatch &amp; Gate | S. Mensah | 50-5124 | BATTEN, HATCH LOCK | 08/06/2026 | 10/06/2026 | 10/13/2026 | 24 | 0 | 24 | CS |
| 448173 | 1 | Peoria Forge &amp; Fastener | S. Mensah | 40-4144 | EYEBOLT, MANWAY, 1 IN, W/NUT | 08/07/2026 | 09/15/2026 | 09/22/2026 | 100 | 0 | 100 | CS |
| 448173 | 2 | Peoria Forge &amp; Fastener | S. Mensah | 60-6110 | LADDER TREAD, 18 IN | 08/07/2026 | 09/22/2026 | 09/22/2026 | 100 | 0 | 100 | CS |
| 448173 | 3 | Peoria Forge &amp; Fastener | S. Mensah | 60-6140 | LOCKBOLT, 7/8 X 3, W/COLLAR | 08/07/2026 | 09/02/2026 | 09/17/2026 | 1000 | 0 | 1000 | CS |
| 448173 | 4 | Peoria Forge &amp; Fastener | S. Mensah | 60-6170 | REFL SHEETING, 4 X 18, YEL, PK 50 | 08/07/2026 | 09/25/2026 | 09/25/2026 | 20 | 0 | 20 | CS |
| 448450 | 1 | Sauk Trail Hatch &amp; Gate | S. Mensah | 50-5110 | HATCH COVER, TROUGH, FRP, 14 FT | 08/20/2026 | 11/04/2026 | 11/04/2026 | 10 | 0 | 10 | CS |
| 448612 | 1 | Tri-Rivers Steel Castings | Y. Gomez | 10-1211 | KNUCKLE, F51AE, GR E | 09/09/2026 | 10/02/2026 | 10/02/2026 | 12 | 0 | 12 | CS |

… (4 more rows in the original file)

## stock\_status\_2026-09-14.xlsx

[Open the file](inputs/stock_status_2026-09-14.xlsx) · Excel workbook, 22 KB

**Sheet: Central Stores**

| MMS-310  STOCK STATUS   CS BEDFORD PARK |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RUN 09/14/2026 06:20   AVAIL = ON HAND - RESERVED - QA HOLD |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Description | UM | Bin | Supplier | Buyer | Lead Time (cal days) | Recv Insp | Approved Alt | On Hand | Reserved | QA Hold | QA Clear Dt | Avail | QA Note |
| 10-1160 | COUPLER, SE60EE, DBL SHELF, GR E | EA | A10-1 | Tri-Rivers Steel Castings | Y. Gomez | 63 | N |   | 3 | 0 | 0 |   | 3 |   |
| 10-1172 | COUPLER, SBE60EE, BTM SHELF, GR E | EA | G19-2 | Tri-Rivers Steel Castings | Y. Gomez | 63 | N | 10-1160 | 4 | 4 | 0 |   | 0 |   |
| 10-1190 | COUPLER, F70DE, GR E | EA | C05-1 | Tri-Rivers Steel Castings | Y. Gomez | 63 | N |   | 0 | 0 | 0 |   | 0 |   |
| 10-1210 | KNUCKLE, E50BE, GR E | EA | G21-4 | Tri-Rivers Steel Castings | Y. Gomez | 63 | N |   | 56 | 40 | 0 |   | 16 |   |
| 10-1211 | KNUCKLE, F51AE, GR E | EA | C18-3 | Tri-Rivers Steel Castings | Y. Gomez | 63 | N |   | 0 | 0 | 0 |   | 0 |   |
| 10-1225 | PIN, KNUCKLE, C10 | EA | F06-3 | Peoria Forge &amp; Fastener | S. Mensah | 21 | N |   | 64 | 0 | 0 |   | 64 |   |
| 10-1240 | YOKE, Y40AE, GR E | EA | E14-1 | Tri-Rivers Steel Castings | Y. Gomez | 63 | N |   | 0 | 0 | 0 |   | 0 |   |
| 10-1245 | YOKE, Y45AE, GR E | EA | C03-1 | Tri-Rivers Steel Castings | Y. Gomez | 63 | N |   | 0 | 0 | 0 |   | 0 |   |
| 10-1260 | DRAFT GEAR, 24-5/8, M-901E | EA | C19-1 | Ohio Valley Draft Gear | Y. Gomez | 56 | N | 10-1264 | 0 | 0 | 0 |   | 0 |   |
| 10-1264 | DRAFT GEAR, 24-5/8, M-901G | EA | E18-3 | Ohio Valley Draft Gear | Y. Gomez | 56 | N |   | 14 | 0 | 0 |   | 14 |   |
| 10-1280 | FOLLOWER BLOCK, E TYPE | EA | E22-3 | Tri-Rivers Steel Castings | Y. Gomez | 63 | N |   | 0 | 0 | 0 |   | 0 |   |
| 10-1291 | DRAFT KEY, 1-1/2 X 6, W/RETAINER | EA | F20-4 | Peoria Forge &amp; Fastener | S. Mensah | 21 | N |   | 20 | 0 | 0 |   | 20 |   |
| 20-2105 | BRAKE SHOE, 2 IN COMP, H4 (KESSLER) | EA | C16-3 | Kessler Friction Products | S. Mensah | 28 | N | 20-2106 | 320 | 320 | 0 |   | 0 |   |
| 20-2106 | BRAKE SHOE, 2 IN COMP, H4 (MARLOW) | EA | C16-5 | Marlow Air Brake | S. Mensah | 42 | N |   | 64 | 0 | 0 |   | 64 |   |
| 20-2110 | BRAKE SHOE, 1-1/2 IN COMP, H3 | EA | G17-2 | Kessler Friction Products | S. Mensah | 28 | N |   | 176 | 0 | 0 |   | 176 |   |
| 20-2140 | CTRL VALVE, SERVICE PORTION, RECOND | EA | D10-4 | Marlow Air Brake | S. Mensah | 42 | N |   | 0 | 0 | 0 |   | 0 |   |
| 20-2141 | CTRL VALVE, EMERG PORTION, RECOND | EA | F04-1 | Marlow Air Brake | S. Mensah | 42 | N |   | 0 | 0 | 0 |   | 0 |   |
| 20-2155 | ANGLE COCK, 1-1/4, BALL | EA | G11-5 | Marlow Air Brake | S. Mensah | 42 | N |   | 40 | 0 | 0 |   | 40 |   |
| 20-2160 | AIR HOSE ASSY, 1-3/8 X 22 | EA | G17-3 | Marlow Air Brake | S. Mensah | 42 | N |   | 74 | 24 | 0 |   | 50 |   |
| 20-2171 | SLACK ADJUSTER, 24 IN TAKE-UP | EA | F03-1 | Marlow Air Brake | S. Mensah | 42 | N |   | 0 | 0 | 0 |   | 0 |   |
| 20-2180 | EMPTY/LOAD DEVICE, 50 PCT | EA | E04-5 | Marlow Air Brake | S. Mensah | 42 | N |   | 0 | 0 | 0 |   | 0 |   |
| 20-2192 | HAND BRAKE, VERT WHEEL, NON-SPIN | EA | D24-1 | Marlow Air Brake | S. Mensah | 42 | N |   | 0 | 0 | 0 |   | 0 |   |
| 20-2204 | BRAKE BEAM, NO. 18, UNIT | EA | E11-3 | Tri-Rivers Steel Castings | Y. Gomez | 63 | N |   | 0 | 0 | 0 |   | 0 |   |
| 20-2205 | BRAKE BEAM, NO. 24, UNIT | EA | G06-4 | Tri-Rivers Steel Castings | Y. Gomez | 63 | N |   | 10 | 0 | 0 |   | 10 |   |
| 20-2218 | BRAKE CYL, 10 X 12, BODY MTD | EA | E10-3 | Marlow Air Brake | S. Mensah | 42 | N |   | 0 | 0 | 0 |   | 0 |   |
| 20-2230 | RETAINING VALVE, 3 POS | EA | E13-2 | Marlow Air Brake | S. Mensah | 42 | N |   | 15 | 0 | 0 |   | 15 |   |
| 20-2236 | DIRT COLLECTOR W/CUTOUT COCK | EA | C10-5 | Marlow Air Brake | S. Mensah | 42 | N |   | 0 | 0 | 0 |   | 0 |   |
| 30-3101 | ROLLER BRG, CL K 6-1/2 X 9, RECOND | EA | D23-2 | Hollis Bearing Co. | Y. Gomez | 35 | Y |   | 112 | 64 | 48 | 2026-09-15 | 0 | In receiving insp |
| 30-3102 | ROLLER BRG, CL F 6-1/2 X 12, RECOND | EA | E15-3 | Hollis Bearing Co. | Y. Gomez | 35 | Y |   | 0 | 0 | 0 |   | 0 |   |
| 30-3103 | ROLLER BRG, CL E 6 X 11, RECOND | EA | C20-5 | Hollis Bearing Co. | Y. Gomez | 35 | Y |   | 40 | 0 | 16 | 2026-09-16 | 24 | In receiving insp |
| 30-3120 | BRG ADAPTER, CL K, NARROW | EA | G07-2 | Tri-Rivers Steel Castings | Y. Gomez | 63 | N |   | 0 | 0 | 0 |   | 0 |   |
| 30-3121 | BRG ADAPTER, CL F, NARROW | EA | C03-5 | Tri-Rivers Steel Castings | Y. Gomez | 63 | N |   | 56 | 16 | 0 |   | 40 |   |
| 30-3130 | ADAPTER PAD, POLYMER, CL K | EA | D11-2 | Hollis Bearing Co. | Y. Gomez | 35 | N |   | 40 | 0 | 0 |   | 40 |   |
| 30-3145 | SIDE BRG, CONST CONTACT, 5-1/16 (DELMAR) | EA | G19-5 | Delmar Spring &amp; Forge | Y. Gomez | 49 | N | 30-3146 | 0 | 0 | 0 |   | 0 |   |
| 30-3146 | SIDE BRG, CONST CONTACT, 5-1/16 (HOLLIS) | EA | E07-4 | Hollis Bearing Co. | Y. Gomez | 35 | N |   | 6 | 0 | 0 |   | 6 |   |
| 30-3150 | FRICTION WEDGE, SPLIT, DI | EA | A02-3 | Tri-Rivers Steel Castings | Y. Gomez | 63 | N |   | 4 | 0 | 0 |   | 4 |   |
| 30-3162 | SPRING, D5 OUTER | EA | C07-2 | Delmar Spring &amp; Forge | Y. Gomez | 49 | N |   | 0 | 0 | 0 |   | 0 |   |
| 30-3163 | SPRING, D5 INNER | EA | C14-5 | Delmar Spring &amp; Forge | Y. Gomez | 49 | N |   | 66 | 0 | 0 |   | 66 |   |
| 30-3175 | CTR PLATE LINER, 16 IN, HORIZ | EA | A19-1 | Delmar Spring &amp; Forge | Y. Gomez | 49 | N |   | 6 | 6 | 0 |   | 0 |   |
| 30-3180 | SIDE FRAME, 110T, CL K | EA | F07-3 | Tri-Rivers Steel Castings | Y. Gomez | 63 | Y |   | 2 | 0 | 2 | 2026-09-16 | 0 | In receiving insp |
| 30-3181 | BOLSTER, 110T, 16 IN BOWL | EA | A03-3 | Tri-Rivers Steel Castings | Y. Gomez | 63 | Y |   | 1 | 0 | 1 |   | 0 | NCR 26-118 cracked at NDT, supplier disposition pending |
| 40-4102 | PRESS RELIEF VALVE, 165 PSI, SS | EA | D26-2 | Lindqvist Valve &amp; Fitting | S. Mensah | 70 | Y |   | 3 | 0 | 0 |   | 3 |   |
| 40-4103 | PRESS RELIEF VALVE, 75 PSI, SS | EA | A19-1 | Lindqvist Valve &amp; Fitting | S. Mensah | 70 | Y |   | 3 | 0 | 0 |   | 3 |   |
| 40-4110 | BTM OUTLET VALVE, 4 IN BALL, SS | EA | E27-4 | Lindqvist Valve &amp; Fitting | S. Mensah | 70 | Y |   | 0 | 0 | 0 |   | 0 |   |
| 40-4121 | GASKET, MANWAY, 20 IN, EPDM | EA | G10-5 | Great Bend Gasket | S. Mensah | 21 | N |   | 12 | 12 | 0 |   | 0 |   |
| 40-4122 | GASKET, MANWAY, 20 IN, PTFE ENV | EA | F12-2 | Great Bend Gasket | S. Mensah | 21 | N |   | 0 | 0 | 0 |   | 0 |   |
| 40-4130 | VACUUM RELIEF VALVE, 2-1/2 | EA | A15-4 | Lindqvist Valve &amp; Fitting | S. Mensah | 70 | Y |   | 0 | 0 | 0 |   | 0 |   |
| 40-4144 | EYEBOLT, MANWAY, 1 IN, W/NUT | EA | G28-3 | Peoria Forge &amp; Fastener | S. Mensah | 21 | N |   | 0 | 0 | 0 |   | 0 |   |
| 40-4150 | CAP, BTM OUTLET, 4 IN, W/CHAIN | EA | C27-1 | Lindqvist Valve &amp; Fitting | S. Mensah | 70 | N |   | 7 | 0 | 0 |   | 7 |   |
| 50-5101 | OUTLET GATE, GRAVITY, 30 X 30 | EA | E15-5 | Sauk Trail Hatch &amp; Gate | S. Mensah | 45 | N |   | 0 | 0 | 0 |   | 0 |   |
| 50-5110 | HATCH COVER, TROUGH, FRP, 14 FT | EA | C01-2 | Sauk Trail Hatch &amp; Gate | S. Mensah | 45 | N |   | 0 | 0 | 0 |   | 0 |   |
| 50-5116 | GASKET, TROUGH HATCH, 48 FT RL | RL | B04-4 | Great Bend Gasket | S. Mensah | 21 | N |   | 20 | 0 | 0 |   | 20 |   |
| 50-5124 | BATTEN, HATCH LOCK | EA | F28-1 | Sauk Trail Hatch &amp; Gate | S. Mensah | 45 | N |   | 22 | 0 | 0 |   | 22 |   |
| 50-5130 | SEAL KIT, OUTLET GATE | KT | D27-5 | Sauk Trail Hatch &amp; Gate | S. Mensah | 45 | N |   | 0 | 0 | 0 |   | 0 |   |
| 60-6102 | SILL STEP, STD, BOLTED | EA | C28-4 | Peoria Forge &amp; Fastener | S. Mensah | 21 | N |   | 30 | 0 | 0 |   | 30 |   |
| 60-6110 | LADDER TREAD, 18 IN | EA | F07-5 | Peoria Forge &amp; Fastener | S. Mensah | 21 | N |   | 84 | 0 | 0 |   | 84 |   |
| 60-6121 | HANDHOLD, 24 IN, BOLTED | EA | E24-1 | Peoria Forge &amp; Fastener | S. Mensah | 21 | N |   | 0 | 0 | 0 |   | 0 |   |

… (3 more rows in the original file)

**Sheet: Shop Stock**

| MMS-315  SHOP STOCK BY LOCATION |   |   |   |   |   |
|---|---|---|---|---|---|
| RUN 09/14/2026 06:20 |   |   |   |   |   |
| Shop | Item | Description | Min | Max | On Hand |
| GAL | 10-1172 | COUPLER, SBE60EE, BTM SHELF, GR E | 2 | 4 | 2 |
| GAL | 10-1190 | COUPLER, F70DE, GR E | 1 | 2 | 1 |
| GAL | 10-1210 | KNUCKLE, E50BE, GR E | 5 | 10 | 0 |
| GAL | 10-1211 | KNUCKLE, F51AE, GR E | 3 | 6 | 3 |
| GAL | 10-1225 | PIN, KNUCKLE, C10 | 24 | 48 | 36 |
| GAL | 10-1240 | YOKE, Y40AE, GR E | 2 | 4 | 1 |
| GAL | 10-1245 | YOKE, Y45AE, GR E | 2 | 4 | 0 |
| GAL | 10-1260 | DRAFT GEAR, 24-5/8, M-901E | 3 | 6 | 0 |
| GAL | 10-1264 | DRAFT GEAR, 24-5/8, M-901G | 2 | 4 | 4 |
| GAL | 10-1280 | FOLLOWER BLOCK, E TYPE | 3 | 6 | 5 |
| GAL | 10-1291 | DRAFT KEY, 1-1/2 X 6, W/RETAINER | 5 | 10 | 4 |
| GAL | 20-2105 | BRAKE SHOE, 2 IN COMP, H4 (KESSLER) | 80 | 160 | 0 |
| GAL | 20-2106 | BRAKE SHOE, 2 IN COMP, H4 (MARLOW) | 64 | 128 | 96 |
| GAL | 20-2110 | BRAKE SHOE, 1-1/2 IN COMP, H3 | 32 | 64 | 16 |
| GAL | 20-2140 | CTRL VALVE, SERVICE PORTION, RECOND | 4 | 8 | 3 |
| GAL | 20-2141 | CTRL VALVE, EMERG PORTION, RECOND | 4 | 8 | 4 |
| GAL | 20-2155 | ANGLE COCK, 1-1/4, BALL | 8 | 16 | 0 |
| GAL | 20-2160 | AIR HOSE ASSY, 1-3/8 X 22 | 20 | 40 | 10 |
| GAL | 20-2171 | SLACK ADJUSTER, 24 IN TAKE-UP | 2 | 4 | 0 |
| GAL | 20-2180 | EMPTY/LOAD DEVICE, 50 PCT | 2 | 4 | 1 |
| GAL | 20-2192 | HAND BRAKE, VERT WHEEL, NON-SPIN | 2 | 4 | 2 |
| GAL | 20-2204 | BRAKE BEAM, NO. 18, UNIT | 6 | 12 | 0 |
| GAL | 20-2218 | BRAKE CYL, 10 X 12, BODY MTD | 2 | 4 | 0 |
| GAL | 20-2230 | RETAINING VALVE, 3 POS | 3 | 6 | 6 |
| GAL | 20-2236 | DIRT COLLECTOR W/CUTOUT COCK | 2 | 4 | 4 |
| GAL | 30-3101 | ROLLER BRG, CL K 6-1/2 X 9, RECOND | 8 | 16 | 0 |
| GAL | 30-3103 | ROLLER BRG, CL E 6 X 11, RECOND | 8 | 16 | 8 |
| GAL | 30-3120 | BRG ADAPTER, CL K, NARROW | 16 | 32 | 0 |
| GAL | 30-3130 | ADAPTER PAD, POLYMER, CL K | 16 | 32 | 0 |
| GAL | 30-3145 | SIDE BRG, CONST CONTACT, 5-1/16 (DELMAR) | 6 | 12 | 0 |
| GAL | 30-3146 | SIDE BRG, CONST CONTACT, 5-1/16 (HOLLIS) | 5 | 10 | 4 |
| GAL | 30-3162 | SPRING, D5 OUTER | 18 | 36 | 24 |
| GAL | 30-3163 | SPRING, D5 INNER | 18 | 36 | 36 |
| GAL | 30-3180 | SIDE FRAME, 110T, CL K | 2 | 4 | 2 |
| GAL | 30-3181 | BOLSTER, 110T, 16 IN BOWL | 1 | 2 | 2 |
| GAL | 40-4102 | PRESS RELIEF VALVE, 165 PSI, SS | 2 | 4 | 0 |
| GAL | 40-4110 | BTM OUTLET VALVE, 4 IN BALL, SS | 1 | 2 | 0 |
| GAL | 40-4122 | GASKET, MANWAY, 20 IN, PTFE ENV | 6 | 12 | 11 |
| GAL | 40-4130 | VACUUM RELIEF VALVE, 2-1/2 | 2 | 4 | 0 |
| GAL | 40-4144 | EYEBOLT, MANWAY, 1 IN, W/NUT | 14 | 28 | 16 |
| GAL | 40-4150 | CAP, BTM OUTLET, 4 IN, W/CHAIN | 2 | 4 | 1 |
| GAL | 50-5101 | OUTLET GATE, GRAVITY, 30 X 30 | 2 | 4 | 0 |
| GAL | 50-5110 | HATCH COVER, TROUGH, FRP, 14 FT | 3 | 6 | 0 |
| GAL | 50-5116 | GASKET, TROUGH HATCH, 48 FT RL | 4 | 8 | 8 |
| GAL | 50-5124 | BATTEN, HATCH LOCK | 6 | 12 | 9 |
| GAL | 50-5130 | SEAL KIT, OUTLET GATE | 5 | 10 | 5 |
| GAL | 60-6102 | SILL STEP, STD, BOLTED | 5 | 10 | 0 |
| GAL | 60-6110 | LADDER TREAD, 18 IN | 10 | 20 | 16 |
| GAL | 60-6121 | HANDHOLD, 24 IN, BOLTED | 10 | 20 | 10 |
| GAL | 60-6140 | LOCKBOLT, 7/8 X 3, W/COLLAR | 200 | 400 | 350 |
| GAL | 60-6155 | CROSSOVER BOARD, 48 IN, GALV | 2 | 4 | 3 |
| GAL | 60-6170 | REFL SHEETING, 4 X 18, YEL, PK 50 | 2 | 4 | 4 |
| HAM | 10-1160 | COUPLER, SE60EE, DBL SHELF, GR E | 2 | 4 | 2 |
| HAM | 10-1172 | COUPLER, SBE60EE, BTM SHELF, GR E | 2 | 4 | 0 |
| HAM | 10-1190 | COUPLER, F70DE, GR E | 1 | 2 | 0 |
| HAM | 10-1210 | KNUCKLE, E50BE, GR E | 5 | 10 | 4 |
| HAM | 10-1211 | KNUCKLE, F51AE, GR E | 3 | 6 | 4 |

… (252 more rows in the original file)

## supplier\_call\_around\_2026-09-14.eml

[Open the file](inputs/supplier_call_around_2026-09-14.eml) · email, 2 KB

```
From: Yolanda Gomez <ygomez@stickneywestern.com>
To: Helen Haddad <hhaddad@stickneywestern.com>, Logistics Analysis <logistics.analysis@stickneywestern.com>
Cc: Sean Mensah <smensah@stickneywestern.com>, Ryan Aguilar <raguilar@stickneywestern.com>
Date: Mon, 14 Sep 2026 10:47:00 -0500
Subject: Call-around 9/14, mine and Sean's

Everyone we got hold of this morning. All dates are on the dock at Bedford Park.

MINE

Tri-Rivers, PO 447212
  Ln 2  F couplers: all 4 on 9/24
  Ln 3  E knuckles: last 8 on 9/18
  Ln 4  F knuckles: no date. They are putting the new PO (448612) through first and 10/2 on that one is good.
  Ln 5  F yokes: both on 9/16
  Ln 6  No. 18 beams: last 2 on 9/17
Tri-Rivers, PO 447659
  Ln 1  K adapters: no date on the 24. The 48 on 448105 are still good for 10/5.
Ohio Valley, PO 447227
  Ln 1  M-901E gears: heat treat furnace is down. They won't commit to anything, not even a partial.
Hollis, PO 448116
  Ln 2  F bearings: splitting it. 16 on 9/16 as promised, the other 16 on 10/7.
Delmar, PO 447245
  Ln 1  side bearings: 10 on 9/30. They are dropping the other 6 and I am closing the PO at 10. Tell me how many we are short and I will place it somewhere else.

SEAN'S

Marlow, PO 447236
  Ln 3  slack adjusters: all 3 on 9/25
  Ln 5  hand brakes: all 5 on 9/22
Kessler, PO 447238
  Ln 1  H4 shoes: on a truck, all 240 here tomorrow 9/15
Lindqvist, PO 447258
  Ln 2  outlet valves: one on 9/17, one on 9/24. Test stand is backed up.
  Ln 3  vacuum reliefs: no date, waiting on seats
Lindqvist, PO 448147
  Ln 3  outlet valves: pulled in from 10/30. All 4 on 10/16.
Great Bend, PO 447263
  Ln 2  PTFE manway gaskets: all 50 on 9/21
Sauk Trail, PO 447266
  Ln 2  hatch covers: last 2 on 9/22
  Ln 1 and Ln 3  gates and seal kits: no call back. Sean left messages Thursday and again today.

If it's not listed here the date in the system stands, unless it has already gone by. Those have no date.
We have not keyed any of this yet.

Yolanda

Yolanda Gomez
Senior Buyer, Stickney Western Railcar
```
