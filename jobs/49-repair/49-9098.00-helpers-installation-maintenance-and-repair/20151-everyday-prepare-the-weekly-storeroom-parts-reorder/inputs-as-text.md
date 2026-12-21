# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MS-07\_Storeroom\_Reorder.docx

[Open the file](inputs/MS-07_Storeroom_Reorder.docx) · Word document, 38 KB

#### MS-07 Storeroom Reorder

Crescent Bayou Healthcare Linen, Plant 2 Maintenance. Owner: Carolyn Taylor, Maintenance Storeroom Supervisor.

##### 1. What is available

- Work in the stock UOM shown on the Reorder Worksheet. Open purchase orders are in the buy UOM and have to be converted.

- Good on shelf is the latest shelf count, less damaged or tagged pieces, less anything drawn after the count.

- Due in is the open quantity on purchase orders, including backorders. Cancelled lines do not count.

- Reserved is the quantity still to issue on work orders scheduled in the four-week reservation report.

- Available = good on shelf + due in - reserved. It can be negative.

##### 2. What to order

- Order when Available is at or below Min. Order enough to bring Available up to Max.

- Round up to whole buy units. Belts that run in matched sets are ordered in whole sets. Going a little over Max because of rounding is acceptable.

- Do not add items or quantities to reach a free-freight amount or a price break.

- Use the primary vendor. If that vendor no longer supplies the part, use the alternate in the worksheet notes.

- Follow the worksheet notes on items marked do not reorder.

##### 3. Prices and part numbers

- Use the vendor's current price sheet, not the last price on the worksheet.

- If the current price is more than 10% above the last price, write "PRICE UP" and the percentage in Remarks. Purchasing will follow up with the vendor. Order the part anyway.

- If the vendor has replaced a part number with a direct fit, order the new number and write "Replaces" and the old number in Remarks.

##### 4. Dates and rush orders

- Purchasing places orders on the working day after the requisition is submitted. Vendor lead times run from that day. Working days are Monday to Friday, except company holidays (Labor Day, 09/07/2026).

- Parts for a work order must be in the storeroom at least one working day before the scheduled start.

- If the shelf and the purchase orders due by then will not cover a work order, and the normal lead time is too long, order that whole line by the vendor's rush service. Write "RUSH" and the work order number in Remarks, and enter the rush charge at the bottom of the requisition. The other lines ship the normal way.

##### 5. Purchase requisition, Form MS-20

- One requisition per vendor. Lines in item number order.

- Quantity and unit price are in the buy UOM. Expected date is the date the line is due at the storeroom.

- Standard freight is set by the merchandise subtotal under the vendor's terms. Do not enter sales tax. Purchasing adds it where it applies.

- Enter the approver who matches the requisition total, including freight and rush charges. Leave signatures and approval dates blank.

| Requisition total        | Approver                                         |
|--------------------------|--------------------------------------------------|
| Up to \$1,500.00         | Carolyn Taylor, Maintenance Storeroom Supervisor |
| \$1,500.01 to \$5,000.00 | Gerald Riley, Maintenance Manager                |
| Over \$5,000.00          | Theresa Tidwell, Director of Engineering         |

## MS-20\_Purchase\_Requisition.xlsx

[Open the file](inputs/MS-20_Purchase_Requisition.xlsx) · Excel workbook, 7 KB

**Sheet: MS-20**

| Crescent Bayou Healthcare Linen |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Purchase Requisition, Form MS-20 |   |   |   |   |   |   |   |   |   |   |   |
| Requisition no. |   |   |   |   |   |   | Vendor |   |   |   |   |
| Date submitted |   |   |   |   |   |   | Vendor no. |   |   |   |   |
| Requested by |   |   |   |   |   |   | Price sheet ref. |   |   |   |   |
| Department |   | Plant 2 Maintenance, cost center 2400 |   |   |   |   | Deliver to |   | Plant 2 Storeroom, Dock 3, 7315 Wallisville Rd, Houston, TX 77020 |   |   |
| Line | Item No. | Vendor cat. no. | Mfr part no. | Description | Acct | Qty | Buy UOM | Unit price | Extended | Expected date | Remarks |
| 1 |   |   |   |   |   |   |   |   |   |   |   |
| 2 |   |   |   |   |   |   |   |   |   |   |   |
| 3 |   |   |   |   |   |   |   |   |   |   |   |
| 4 |   |   |   |   |   |   |   |   |   |   |   |
| 5 |   |   |   |   |   |   |   |   |   |   |   |
| 6 |   |   |   |   |   |   |   |   |   |   |   |
| 7 |   |   |   |   |   |   |   |   |   |   |   |
| 8 |   |   |   |   |   |   |   |   |   |   |   |
| 9 |   |   |   |   |   |   |   |   |   |   |   |
| 10 |   |   |   |   |   |   |   |   |   |   |   |
| 11 |   |   |   |   |   |   |   |   |   |   |   |
| 12 |   |   |   |   |   |   |   |   |   |   |   |
| 13 |   |   |   |   |   |   |   |   |   |   |   |
| 14 |   |   |   |   |   |   |   |   |   |   |   |
| 15 |   |   |   |   |   |   |   |   |   |   |   |
| 16 |   |   |   |   |   |   |   |   |   |   |   |
| 17 |   |   |   |   |   |   |   |   |   |   |   |
| 18 |   |   |   |   |   |   |   |   |   |   |   |
| 19 |   |   |   |   |   |   |   |   |   |   |   |
| 20 |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   | Merchandise subtotal |   | 0 |   |   |
|   |   |   |   |   |   |   | Standard freight |   |   |   |   |
|   |   |   |   |   |   |   | Rush charges |   |   |   |   |
|   |   |   |   |   |   |   | Requisition total |   | 0 |   |   |
| Approver |   |   |   |   |   |   | Purchasing received |   |   |   |   |
| Approver signature |   |   |   |   |   |   | PO no. |   |   |   |   |
| Approval date |   |   |   |   |   |   |   |   |   |   |   |
| Sales tax is not entered on this form. Send to Purchasing, Soo-ah Stevens, purchasing@crescentbayoulinen.com |   |   |   |   |   |   |   |   |   |   |   |

## Open\_PO\_Report\_2026-08-24.csv

[Open the file](inputs/Open_PO_Report_2026-08-24.csv) · CSV table, 3 KB

| PO\_NO | PO\_DATE | VENDOR\_NO | VENDOR | LINE | ITEM\_NO | DESCRIPTION | BUY\_UOM | QTY\_ORDERED | QTY\_RECEIVED | QTY\_OPEN | UNIT\_PRICE | PROMISED | LINE\_STATUS | COMMENT |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 26-4702 | 07/06/2026 | V-1057 | Gulf Laundry Machinery Parts | 1 | 30-016 | Press membrane, 50 bar | EA | 1 | 0 | 1 | 3640.00 | 09/11/2026 | OPEN | Factory order |
| 26-4702 | 07/06/2026 | V-1057 | Gulf Laundry Machinery Parts | 2 | 30-017 | Press shuttle belt | EA | 1 | 1 | 0 | 865.00 | 08/03/2026 | CLOSED |   |
| 26-4739 | 07/13/2026 | V-1103 | Pasadena Fluid Power | 1 | 60-002 | Air cylinder, 2 bore x 12 stroke, double acting | EA | 2 | 0 | 2 | 124.00 | 10/02/2026 | OPEN | Backordered at mfr. Was 08/14, vendor confirms 10/02 |
| 26-4739 | 07/13/2026 | V-1103 | Pasadena Fluid Power | 2 | 60-005 | Solenoid coil, 24 VDC, with light | EA | 2 | 2 | 0 | 39.50 | 07/20/2026 | CLOSED |   |
| 26-4788 | 07/27/2026 | V-1088 | Magnolia Electric Supply | 1 | 50-015 | E-stop operator, red mushroom, twist release | EA | 4 | 0 | 0 | 34.25 | 08/05/2026 | CANCELLED | Vendor cancelled, entered in error at their end. Reorder if needed |
| 26-4788 | 07/27/2026 | V-1088 | Magnolia Electric Supply | 2 | 50-007 | Contactor, 43 A, 120 V coil | EA | 1 | 1 | 0 | 236.00 | 07/29/2026 | CLOSED |   |
| 26-4788 | 07/27/2026 | V-1088 | Magnolia Electric Supply | 3 | 50-004 | Fuse, 30 A, class RK5, 600 V | BX | 2 | 0 | 2 | 162.00 | 08/26/2026 | OPEN | Split shipment |
| 26-4803 | 08/03/2026 | V-1014 | Alden Bearing &amp; Drive Supply | 1 | 20-010 | Spherical roller bearing, 22215, C3 | EA | 3 | 0 | 3 | 187.00 | 09/04/2026 | OPEN |   |
| 26-4803 | 08/03/2026 | V-1014 | Alden Bearing &amp; Drive Supply | 2 | 10-008 | V-belt, 3VX500, cogged | EA | 8 | 8 | 0 | 16.80 | 08/05/2026 | CLOSED |   |
| 26-4803 | 08/03/2026 | V-1014 | Alden Bearing &amp; Drive Supply | 3 | 20-013 | Cam follower, 1-1/4 in, sealed | EA | 4 | 2 | 2 | 38.20 | 08/28/2026 | PARTIAL | 2 received 08/10 |
| 26-4821 | 08/10/2026 | V-1032 | Channelview Steam &amp; Valve | 1 | 40-004 | Repair kit, inverted bucket trap, 811, 125 psi | KT | 5 | 0 | 5 | 58.20 | 08/27/2026 | OPEN |   |
| 26-4821 | 08/10/2026 | V-1032 | Channelview Steam &amp; Valve | 2 | 40-010 | Spiral wound gasket, 4 in, class 150 | EA | 4 | 4 | 0 | 12.40 | 08/12/2026 | CLOSED |   |
| 26-4821 | 08/10/2026 | V-1032 | Channelview Steam &amp; Valve | 3 | 40-009 | Spiral wound gasket, 3 in, class 150 | EA | 4 | 4 | 0 | 9.85 | 08/12/2026 | CLOSED |   |
| 26-4826 | 08/10/2026 | V-1146 | Westpark Industrial Supply | 1 | 70-005 | Pleated air filter, 20 x 20 x 2, MERV 8 | CS | 3 | 1 | 2 | 67.80 | 08/28/2026 | PARTIAL | 1 CS received 08/13 |
| 26-4826 | 08/10/2026 | V-1146 | Westpark Industrial Supply | 2 | 70-004 | Hydraulic oil, AW 46, 5 gal pail | PL | 4 | 4 | 0 | 96.00 | 08/12/2026 | CLOSED |   |
| 26-4826 | 08/10/2026 | V-1146 | Westpark Industrial Supply | 3 | 70-009 | Nitrile gloves, 6 mil, large, box of 100 | CS | 2 | 2 | 0 | 142.00 | 08/12/2026 | CLOSED |   |
| 26-4844 | 08/17/2026 | V-1088 | Magnolia Electric Supply | 1 | 50-001 | Fuse, 30 A, class J, time delay | BX | 1 | 0 | 1 | 214.00 | 08/27/2026 | OPEN |   |
| 26-4844 | 08/17/2026 | V-1088 | Magnolia Electric Supply | 2 | 50-011 | Reflector, 84 mm round | EA | 6 | 6 | 0 | 8.20 | 08/19/2026 | CLOSED |   |
| 26-4851 | 08/17/2026 | V-1057 | Gulf Laundry Machinery Parts | 1 | 30-007 | Feeder belt, white urethane, 4 in x 158 in | EA | 4 | 0 | 4 | 28.90 | 08/28/2026 | OPEN |   |
| 26-4851 | 08/17/2026 | V-1057 | Gulf Laundry Machinery Parts | 2 | 30-019 | Dosing pump squeeze tube, 1/2 in ID | EA | 6 | 6 | 0 | 22.45 | 08/20/2026 | CLOSED |   |
| 26-4851 | 08/17/2026 | V-1057 | Gulf Laundry Machinery Parts | 3 |   | Gearbox, ironer roll drive, rebuilt exchange | EA | 1 | 0 | 1 | 2350.00 | 09/18/2026 | OPEN | Non-stock: IR-4 gearbox rebuild exchange, WO 88231 |

## Reorder\_Worksheet\_Plant2.xlsx

[Open the file](inputs/Reorder_Worksheet_Plant2.xlsx) · Excel workbook, 22 KB

**Sheet: Reorder Worksheet**

| Crescent Bayou Healthcare Linen, Plant 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Maintenance Storeroom Reorder Worksheet |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Count date: |   |   | Prepared by: |   |   | Date prepared: |   |   |   |   |   |   |   |   |   |
| Item No. | Bin | Description | Mfr | Mfr Part No. | Used on | Stock UOM | Min | Max | Primary vendor | Acct | Last price | Buy UOM | Stock units per buy unit | Notes | Good on shelf |
| 10-001 | A-01-1 | V-belt, B75, classical | Gates | B75 | DR-01 to DR-06 basket drive | EA | 9 | 18 | Alden Bearing &amp; Drive Supply | 6410 | 14.85 | EA | 1 | Runs in matched sets of 3 |   |
| 10-002 | A-01-2 | V-belt, BX68, cogged | Gates | BX68 | SC-1 to SC-3 soil conveyors | EA | 3 | 6 | Alden Bearing &amp; Drive Supply | 6410 | 19.4 | EA | 1 |   |   |
| 10-003 | A-01-3 | V-belt, 5VX800, cogged | Gates | 5VX800 | LC-1, LC-2 lint collector fans | EA | 4 | 12 | Alden Bearing &amp; Drive Supply | 6410 | 38.6 | EA | 1 | Runs in matched sets of 4 |   |
| 10-004 | A-01-4 | V-belt, 5VX1000, cogged | Gates | 5VX1000 | Roof exhaust EF-1 to EF-4 | EA | 4 | 8 | Alden Bearing &amp; Drive Supply | 6410 | 47.1 | EA | 1 | Runs in matched sets of 2 |   |
| 10-005 | A-01-5 | V-belt, A42, classical | Gates | A42 | SP-1 to SP-4 small-piece folders | EA | 4 | 10 | Alden Bearing &amp; Drive Supply | 6410 | 8.95 | EA | 1 |   |   |
| 10-006 | A-02-1 | V-belt, B60, classical | Gates | B60 | FL-1, FL-3, FL-4 folders | EA | 3 | 8 | Alden Bearing &amp; Drive Supply | 6410 | 12.3 | EA | 1 |   |   |
| 10-007 | A-02-2 | V-belt, B112, classical | Gates | B112 | DR-07 to DR-10 basket drive | EA | 6 | 12 | Alden Bearing &amp; Drive Supply | 6410 | 21.7 | EA | 1 | Runs in matched sets of 3 |   |
| 10-008 | A-02-3 | V-belt, 3VX500, cogged | Gates | 3VX500 | DR-01 to DR-10 blower | EA | 8 | 20 | Alden Bearing &amp; Drive Supply | 6410 | 16.8 | EA | 1 | Runs in matched sets of 2 |   |
| 10-009 | A-02-4 | Timing belt, 800-8M-30 | Gates | 800-8M-30 | FL-1, FL-3, FL-4 cross-fold | EA | 2 | 4 | Alden Bearing &amp; Drive Supply | 6410 | 41.25 | EA | 1 |   |   |
| 10-010 | A-02-5 | Timing belt, 1120-8M-50 | Gates | 1120-8M-50 | IR-1, IR-3, IR-4 feeder drive | EA | 1 | 3 | Alden Bearing &amp; Drive Supply | 6410 | 78.5 | EA | 1 |   |   |
| 10-011 | A-03-1 | Roller chain, #40, 10 ft box | Tsubaki | RS40RB-10 | SP folders, SC conveyors | BX | 2 | 4 | Alden Bearing &amp; Drive Supply | 6410 | 46 | BX | 1 | 1 box = 10 ft |   |
| 10-012 | A-03-2 | Connecting link, #40 | Tsubaki | RS40CL | SP folders, SC conveyors | EA | 6 | 20 | Alden Bearing &amp; Drive Supply | 6410 | 1.35 | EA | 1 |   |   |
| 10-013 | A-03-3 | Roller chain, #50, 10 ft box | Tsubaki | RS50RB-10 | IR roll drives, CV lifts | BX | 2 | 5 | Alden Bearing &amp; Drive Supply | 6410 | 58.75 | BX | 1 | 1 box = 10 ft |   |
| 10-014 | A-03-4 | Connecting link, #50 | Tsubaki | RS50CL | IR roll drives, CV lifts | EA | 6 | 20 | Alden Bearing &amp; Drive Supply | 6410 | 1.7 | EA | 1 |   |   |
| 10-015 | A-03-5 | Roller chain, #60, 10 ft box | Tsubaki | RS60RB-10 | PR-1, PR-2 shuttle | BX | 1 | 3 | Alden Bearing &amp; Drive Supply | 6410 | 79.9 | BX | 1 | 1 box = 10 ft |   |
| 10-016 | A-04-1 | Jaw coupling spider, L100, Buna-N | Lovejoy | L100-NBR | SC gearmotors, WX drain pumps | EA | 3 | 8 | Alden Bearing &amp; Drive Supply | 6410 | 11.6 | EA | 1 |   |   |
| 10-017 | A-04-2 | Jaw coupling spider, L150, Buna-N | Lovejoy | L150-NBR | TW-1, TW-2 recirc pumps | EA | 2 | 5 | Alden Bearing &amp; Drive Supply | 6410 | 21.35 | EA | 1 |   |   |
| 10-018 | A-04-3 | QD bushing, SDS x 1-3/8 | Dodge | SDS-1-3/8 | DR blower shafts | EA | 1 | 3 | Alden Bearing &amp; Drive Supply | 6410 | 24.1 | EA | 1 |   |   |
| 10-019 | A-04-4 | QD bushing, SK x 1-7/8 | Dodge | SK-1-7/8 | LC fan shafts | EA | 1 | 2 | Alden Bearing &amp; Drive Supply | 6410 | 33.8 | EA | 1 |   |   |
| 10-020 | A-04-5 | Taper-Lock bushing, 2012 x 1-1/2 | Dodge | 2012-1-1/2 | DR basket jackshaft | EA | 1 | 3 | Alden Bearing &amp; Drive Supply | 6410 | 29.45 | EA | 1 |   |   |
| 20-001 | A-05-1 | Ball bearing, 6205, 2 rubber seals | SKF | 6205-2RSH | FL rollers, SP rollers | EA | 6 | 16 | Alden Bearing &amp; Drive Supply | 6410 | 13.9 | EA | 1 |   |   |
| 20-002 | A-05-2 | Ball bearing, 6206, 2 rubber seals | SKF | 6206-2RS1 | IR feeder rolls | EA | 6 | 12 | Alden Bearing &amp; Drive Supply | 6410 | 17.25 | EA | 1 |   |   |
| 20-003 | A-05-3 | Ball bearing, 6208, 2 rubber seals | SKF | 6208-2RS1 | DR blower motors | EA | 2 | 6 | Alden Bearing &amp; Drive Supply | 6410 | 26.8 | EA | 1 |   |   |
| 20-004 | A-05-4 | Ball bearing, 6308, 2 rubber seals | SKF | 6308-2RS1 | SC gearmotors, pumps | EA | 2 | 6 | Alden Bearing &amp; Drive Supply | 6410 | 39.1 | EA | 1 |   |   |
| 20-005 | A-06-1 | Pillow block, 1 in bore, set screw | Dodge | P2B-SC-100 | FL exit conveyors | EA | 2 | 6 | Alden Bearing &amp; Drive Supply | 6410 | 44.6 | EA | 1 |   |   |
| 20-006 | A-06-2 | Pillow block, 2 in bore, set screw | Dodge | P2B-SC-200 | LC fan shafts | EA | 2 | 4 | Alden Bearing &amp; Drive Supply | 6410 | 96.3 | EA | 1 |   |   |
| 20-007 | A-06-3 | Flange bearing, 4-bolt, 1-1/4 in bore | Dodge | F4B-SC-104 | SC conveyors tail pulley | EA | 2 | 6 | Alden Bearing &amp; Drive Supply | 6410 | 52.4 | EA | 1 |   |   |
| 20-008 | A-06-4 | Flange bearing, 4-bolt, 1-1/2 in bore | Dodge | F4B-SC-108 | DR basket jackshaft, CV lifts | EA | 3 | 8 | Alden Bearing &amp; Drive Supply | 6410 | 61.15 | EA | 1 |   |   |
| 20-009 | A-06-5 | Flange bearing, 2-bolt, 3/4 in bore | Dodge | F2B-SC-012 | SP folder rollers | EA | 2 | 6 | Alden Bearing &amp; Drive Supply | 6410 | 31.75 | EA | 1 |   |   |
| 20-010 | A-07-1 | Spherical roller bearing, 22215, C3 | SKF | 22215 E/C3 | IR-1, IR-3, IR-4 roll journal | EA | 2 | 4 | Alden Bearing &amp; Drive Supply | 6410 | 187 | EA | 1 |   |   |
| 20-011 | A-07-2 | Oil seal, 45 x 62 x 8 mm | SKF | 45X62X8 HMSA10 RG | IR roll gearbox | EA | 3 | 8 | Alden Bearing &amp; Drive Supply | 6410 | 9.8 | EA | 1 |   |   |
| 20-012 | A-07-3 | Oil seal, 2.000 x 3.000 x 0.375 in | SKF | 19992 | PR-1, PR-2 pump shaft | EA | 2 | 6 | Alden Bearing &amp; Drive Supply | 6410 | 12.65 | EA | 1 |   |   |
| 20-013 | A-07-4 | Cam follower, 1-1/4 in, sealed | McGill | CF 1 1/4 SB | FL-1, FL-3, FL-4 fold knife | EA | 2 | 6 | Alden Bearing &amp; Drive Supply | 6410 | 38.2 | EA | 1 |   |   |
| 30-001 | B-01-1 | Ironer roll pad, polyester needlefelt, 800 mm roll | Gulf Laundry | GL-3108 | IR-1, IR-3, IR-4 (3 per ironer) | EA | 2 | 6 | Gulf Laundry Machinery Parts | 6415 | 412 | EA | 1 |   |   |
| 30-002 | B-01-2 | Ironer wax cloth, 126 in | Gulf Laundry | GL-3140 | IR-1, IR-3, IR-4 | EA | 1 | 3 | Gulf Laundry Machinery Parts | 6415 | 88.5 | EA | 1 |   |   |
| 30-003 | B-01-3 | Ironer guide tape, Nomex, 3/4 in x 100 yd | Gulf Laundry | GL-3165 | IR-1, IR-3, IR-4 | RL | 4 | 8 | Gulf Laundry Machinery Parts | 6415 | 63.4 | RL | 1 |   |   |
| 30-004 | B-01-4 | Ironer wax, granular, 25 lb pail | Gulf Laundry | GL-3171 | IR-1, IR-3, IR-4 | PL | 2 | 5 | Gulf Laundry Machinery Parts | 6415 | 97.2 | PL | 1 |   |   |
| 30-005 | B-02-1 | Feeder clamp assembly, left hand | Gulf Laundry | GL-4402L | IR spreader-feeders | EA | 2 | 6 | Gulf Laundry Machinery Parts | 6415 | 54.8 | EA | 1 |   |   |
| 30-006 | B-02-2 | Feeder clamp assembly, right hand | Gulf Laundry | GL-4402R | IR spreader-feeders | EA | 2 | 6 | Gulf Laundry Machinery Parts | 6415 | 54.8 | EA | 1 |   |   |
| 30-007 | B-02-3 | Feeder belt, white urethane, 4 in x 158 in | Gulf Laundry | GL-4417 | IR spreader-feeders | EA | 6 | 16 | Gulf Laundry Machinery Parts | 6415 | 28.9 | EA | 1 |   |   |
| 30-008 | B-02-4 | Dryer door gasket, 10 ft | Gulf Laundry | GL-7702 | DR-01 to DR-10 | EA | 2 | 6 | Gulf Laundry Machinery Parts | 6415 | 46.15 | EA | 1 |   |   |
| 30-009 | B-03-1 | Dryer lint screen panel | Gulf Laundry | GL-7714 | DR-01 to DR-10 | EA | 4 | 10 | Gulf Laundry Machinery Parts | 6415 | 71.3 | EA | 1 |   |   |
| 30-010 | B-03-2 | Dryer basket support roller, 8 in | Gulf Laundry | GL-7731 | DR-01 to DR-10 | EA | 4 | 8 | Gulf Laundry Machinery Parts | 6415 | 118.6 | EA | 1 |   |   |
| 30-011 | B-03-3 | Dryer ignition electrode | Gulf Laundry | GL-7750 | DR-01 to DR-10 | EA | 3 | 8 | Gulf Laundry Machinery Parts | 6415 | 36.4 | EA | 1 |   |   |
| 30-012 | B-03-4 | Dryer flame sensor rod | Gulf Laundry | GL-7752 | DR-01 to DR-10 | EA | 3 | 8 | Gulf Laundry Machinery Parts | 6415 | 31.9 | EA | 1 |   |   |
| 30-013 | B-04-1 | Washer-extractor door gasket | Gulf Laundry | GL-5210 | WX-1 to WX-4 | EA | 1 | 3 | Gulf Laundry Machinery Parts | 6415 | 134 | EA | 1 |   |   |
| 30-014 | B-04-2 | Drain valve diaphragm, 3 in | Gulf Laundry | GL-5226 | WX-1 to WX-4, TW-1, TW-2 | EA | 2 | 6 | Gulf Laundry Machinery Parts | 6415 | 42.7 | EA | 1 |   |   |
| 30-015 | B-04-3 | Tunnel washer compartment seal kit | Gulf Laundry | GL-6015 | TW-1, TW-2 | KT | 1 | 2 | Gulf Laundry Machinery Parts | 6415 | 388 | KT | 1 |   |   |
| 30-016 | B-05-1 | Press membrane, 50 bar | Gulf Laundry | GL-6130 | PR-1, PR-2 | EA | 0 | 1 | Gulf Laundry Machinery Parts | 6415 | 3640 | EA | 1 | Critical spare |   |
| 30-017 | B-05-2 | Press shuttle belt | Gulf Laundry | GL-6144 | PR-1, PR-2 | EA | 0 | 1 | Gulf Laundry Machinery Parts | 6415 | 865 | EA | 1 | Critical spare |   |
| 30-018 | B-05-3 | Folder air-jet nozzle | Gulf Laundry | GL-8021 | FL-1, FL-3, FL-4 | EA | 4 | 12 | Gulf Laundry Machinery Parts | 6415 | 14.6 | EA | 1 |   |   |
| 30-019 | B-05-4 | Dosing pump squeeze tube, 1/2 in ID | Gulf Laundry | GL-9005 | TW-1, TW-2, WX chemical pumps | EA | 6 | 18 | Gulf Laundry Machinery Parts | 6415 | 22.45 | EA | 1 |   |   |
| 30-020 | B-06-1 | Rail trolley wheel, nylon, 2 in | Gulf Laundry | GL-9210 | CV overhead rail | EA | 20 | 60 | Gulf Laundry Machinery Parts | 6415 | 48.5 | PK | 10 | Count and min/max are in EA. Last price is per PK of 10 |   |
| 30-021 | B-06-2 | Ironer chest joint seal, IR-2 pattern | Gulf Laundry | GL-3090 | IR-2 | EA | 1 | 2 | Gulf Laundry Machinery Parts | 6415 | 146 | EA | 1 | IR-2 removed 05/2026. Use up stock, do not reorder |   |
| 40-001 | C-01-1 | Steam trap, inverted bucket, 3/4 NPT, 125 psi | Armstrong | 811-3/4-125 | IR-1, IR-3, IR-4 chests, DR coils | EA | 4 | 10 | Channelview Steam &amp; Valve | 6420 | 168 | EA | 1 |   |   |
| 40-002 | C-01-2 | Steam trap, thermodynamic, 1/2 NPT | Spirax Sarco | TD52-1/2 | Steam main drips | EA | 2 | 6 | Channelview Steam &amp; Valve | 6420 | 139 | EA | 1 |   |   |

… (66 more rows and more columns in the original file)

## Shelf\_Count\_2026-08-22.pdf

[Open the file](inputs/Shelf_Count_2026-08-22.pdf) · PDF, 12 KB

```
--- page 1 of 3 ---
Form MS-12 Shelf Count Sheet
Page 1
Crescent Bayou Healthcare Linen, Plant 2
Maintenance Storeroom Shelf Count
Counted by:
Jeanette Vega
Date:
Sat 08/22/2026
Start / finish:
1:15 PM / 5:10 PM
Count everything in the bin in the stock UOM. Write damaged or tagged pieces in Remarks.
Bin
Item No.
Description
UOM
Count
Remarks
A-01-1
10-001
V-belt, B75, classical
EA
14
A-01-2
10-002
V-belt, BX68, cogged
EA
2
A-01-3
10-003
V-belt, 5VX800, cogged
EA
4
A-01-4
10-004
V-belt, 5VX1000, cogged
EA
6
A-01-5
10-005
V-belt, A42, classical
EA
7
A-02-1
10-006
V-belt, B60, classical
EA
5
A-02-2
10-007
V-belt, B112, classical
EA
7
A-02-3
10-008
V-belt, 3VX500, cogged
EA
12
A-02-4
10-009
Timing belt, 800-8M-30
EA
3
A-02-5
10-010
Timing belt, 1120-8M-50
EA
1
A-03-1
10-011
Roller chain, #40, 10 ft box
BX
3
A-03-2
10-012
Connecting link, #40
EA
11
A-03-3
10-013
Roller chain, #50, 10 ft box
BX
2
One box opened, about 3 ft gone.
Counted 2 full only.
A-03-4
10-014
Connecting link, #50
EA
6
A-03-5
10-015
Roller chain, #60, 10 ft box
BX
2
A-04-1
10-016
Jaw coupling spider, L100, Buna-N
EA
5
A-04-2
10-017
Jaw coupling spider, L150, Buna-N
EA
2
A-04-3
10-018
QD bushing, SDS x 1-3/8
EA
2
A-04-4
10-019
QD bushing, SK x 1-7/8
EA
2
A-04-5
10-020
Taper-Lock bushing, 2012 x 1-1/2
EA
1
Light rust in bore, still usable.
A-05-1
20-001
Ball bearing, 6205, 2 rubber seals
EA
8
A-05-2
20-002
Ball bearing, 6206, 2 rubber seals
EA
7
A-05-3
20-003
Ball bearing, 6208, 2 rubber seals
EA
4
A-05-4
20-004
Ball bearing, 6308, 2 rubber seals
EA
3
A-06-1
20-005
Pillow block, 1 in bore, set screw
EA
4
A-06-2
20-006
Pillow block, 2 in bore, set screw
EA
2
A-06-3
20-007
Flange bearing, 4-bolt, 1-1/4 in bore
EA
4
A-06-4
20-008
Flange bearing, 4-bolt, 1-1/2 in bore
EA
5
1 of the 5 has a cracked flange.
Red-tagged, not usable.
A-06-5
20-009
Flange bearing, 2-bolt, 3/4 in bore
EA
3
A-07-1
20-010
Spherical roller bearing, 22215, C3
EA
1
A-07-2
20-011
Oil seal, 45 x 62 x 8 mm
EA
4
A-07-3
20-012
Oil seal, 2.000 x 3.000 x 0.375 in
EA
3
A-07-4
20-013
Cam follower, 1-1/4 in, sealed
EA
2
B-01-1
30-001
Ironer roll pad, polyester needlefelt, 800 mm roll
EA
2
B-01-2
30-002
Ironer wax cloth, 126 in
EA
2
B-01-3
30-003
Ironer guide tape, Nomex, 3/4 in x 100 yd
RL
9
B-01-4
30-004
Ironer wax, granular, 25 lb pail
PL
3
B-02-1
30-005
Feeder clamp assembly, left hand
EA
4
B-02-2
30-006
Feeder clamp assembly, right hand
EA
2
B-02-3
30-007
Feeder belt, white urethane, 4 in x 158 in
EA
6

--- page 2 of 3 ---
Form MS-12 Shelf Count Sheet
Page 2
Bin
Item No.
Description
UOM
Count
Remarks
B-02-4
30-008
Dryer door gasket, 10 ft
EA
3
B-03-1
30-009
Dryer lint screen panel
EA
3
B-03-2
30-010
Dryer basket support roller, 8 in
EA
6
B-03-3
30-011
Dryer ignition electrode
EA
5
B-03-4
30-012
Dryer flame sensor rod
EA
3
B-04-1
30-013
Washer-extractor door gasket
EA
2
B-04-2
30-014
Drain valve diaphragm, 3 in
EA
2
B-04-3
30-015
Tunnel washer compartment seal kit
KT
2
B-05-1
30-016
Press membrane, 50 bar
EA
0
Bin empty.
B-05-2
30-017
Press shuttle belt
EA
1
B-05-3
30-018
Folder air-jet nozzle
EA
9
B-05-4
30-019
Dosing pump squeeze tube, 1/2 in ID
EA
12
B-06-1
30-020
Rail trolley wheel, nylon, 2 in
EA
24
B-06-2
30-021
Ironer chest joint seal, IR-2 pattern
EA
1
C-01-1
40-001
Steam trap, inverted bucket, 3/4 NPT, 125 psi
EA
8
C-01-2
40-002
Steam trap, thermodynamic, 1/2 NPT
EA
4
C-01-3
40-003
Steam trap, float and thermostatic, 1 in, 15 psi
EA
2
C-01-4
40-004
Repair kit, inverted bucket trap, 811, 125 psi
KT
3
C-02-1
40-005
Y-strainer, 3/4 NPT, cast iron, 250 psi
EA
3
C-02-2
40-006
Ball valve, 3/4 NPT, 150 psi steam
EA
4
C-02-3
40-007
Ball valve, 1 NPT, 150 psi steam
EA
2
C-02-4
40-008
Spiral wound gasket, 2 in, class 150
EA
7
C-02-5
40-009
Spiral wound gasket, 3 in, class 150
EA
4
C-02-6
40-010
Spiral wound gasket, 4 in, class 150
EA
6
C-03-1
40-011
Handhole gasket, 3-1/2 x 4-1/2 x 3/4, elliptical
EA
20
C-03-2
40-012
Manway gasket, 12 x 16 x 1-1/4, elliptical
EA
3
C-03-3
40-013
Gauge glass, 5/8 x 18 in, red line
EA
3
C-03-4
40-014
Gauge glass washer and ring set, 5/8 in
ST
6
C-03-5
40-015
Pressure gauge, 0-200 psi, 4-1/2 in, 1/4 NPT
EA
2
C-04-1
40-016
Rotary steam joint seal kit, 2 in
KT
2
C-04-2
40-017
Braided steam hose, stainless, 1 in x 24 in
EA
4
C-04-3
40-018
Vacuum breaker, 1/2 NPT
EA
2
D-01-1
50-001
Fuse, 30 A, class J, time delay
EA
18
1 full box and 8 loose.
D-01-2
50-002
Fuse, 60 A, class J, time delay
EA
15
D-01-3
50-003
Fuse, 5 A, class CC, time delay
EA
34
D-01-4
50-004
Fuse, 30 A, class RK5, 600 V
EA
20
D-01-5
50-005
Fuse, 2 A, 5 x 20 mm, fast acting
EA
9
D-02-1
50-006
Contactor, 23 A, 120 V coil
EA
2
D-02-2
50-007
Contactor, 43 A, 120 V coil
EA
2
D-02-3
50-008
Relay, 4PDT, 24 VDC coil, plug-in
EA
5
D-02-4
50-009
Relay socket, 14-pin, DIN rail
EA
6
D-03-1
50-010
Photo-eye, 18 mm, polarized retroreflective, PNP
EA
4
1 of the 4 is bad (no output, tagged by
electrician). Do not issue.
D-03-2
50-011
Reflector, 84 mm round
EA
8
D-03-3
50-012
Proximity switch, M12, PNP NO, 4 mm
EA
7
D-03-4
50-013
Cordset, M12 4-pin, straight, 5 m
EA
4

--- page 3 of 3 ---
Form MS-12 Shelf Count Sheet
Page 3
Bin
Item No.
Description
UOM
Count
Remarks
D-03-5
50-014
Contact block, NO, screw terminal
EA
7
D-03-6
50-015
E-stop operator, red mushroom, twist release
EA
2
D-04-1
50-016
Power supply, 24 VDC, 5 A, DIN rail
EA
1
D-04-2
50-017
VFD, 5 HP, 480 V, open
EA
0
Bin empty.
D-04-3
50-018
LED tube, T8, 4 ft, 4000 K, direct wire
EA
31
E-01-1
60-001
Air cylinder, 1-1/2 bore x 6 stroke, double acting
EA
3
E-01-2
60-002
Air cylinder, 2 bore x 12 stroke, double acting
EA
2
E-01-3
60-003
Seal kit, 1-1/2 bore cylinder
KT
4
E-01-4
60-004
Solenoid valve, 5/2, 24 VDC, 1/4 NPT
EA
3
E-01-5
60-005
Solenoid coil, 24 VDC, with light
EA
4
E-02-1
60-006
Push-in fitting, male, 1/4 tube x 1/4 NPT
EA
17
E-02-2
60-007
Push-in fitting, male, 3/8 tube x 3/8 NPT
EA
26
E-02-3
60-008
Push-in union tee, 1/4 tube
EA
14
E-02-4
60-009
Polyurethane tubing, 1/4 OD, blue
FT
110
1 full roll plus cut piece, about 45 ft.
E-02-5
60-010
Polyurethane tubing, 3/8 OD, blue
FT
130
E-03-1
60-011
Air filter element, 5 micron, 1/2 in FRL
EA
8
E-03-2
60-012
Coalescing filter element, AC outlet
EA
3
E-03-3
60-013
Regulator, 1/2 NPT, 0-125 psi, with gauge
EA
2
E-03-4
60-014
Speed control, elbow, 1/4 tube x 1/8 NPT
EA
9
E-03-5
60-015
Hydraulic return filter element
EA
4
F-01-1
70-001
Grease, EP2 lithium, 14 oz tube
EA
26
F-01-2
70-002
Grease, high temperature, 14 oz tube
EA
12
F-01-3
70-003
Chain oil, high temperature, 1 gal
GL
3
F-01-4
70-004
Hydraulic oil, AW 46, 5 gal pail
PL
6
F-02-1
70-005
Pleated air filter, 20 x 20 x 2, MERV 8
EA
44
F-02-2
70-006
Pleated air filter, 20 x 25 x 2, MERV 8
EA
36
F-02-3
70-007
Compressor intake filter element
EA
2
F-02-4
70-008
Compressor oil filter
EA
2
F-03-1
70-009
Nitrile gloves, 6 mil, large, box of 100
BX
11
F-03-2
70-010
Anti-seize, nickel, 8 oz brush top
EA
3
F-03-3
70-011
Threadlocker, medium, blue, 50 ml
EA
2
F-03-4
70-012
PTFE thread tape, 1/2 in x 520 in
EA
16
F-03-5
70-013
Brake and parts cleaner, non-chlorinated, 14 oz
EA
12
F-03-6
70-014
Penetrating oil, 11 oz aerosol
EA
10
F-04-1
70-015
Cable tie, 8 in, black, 50 lb
BG
3
F-04-2
70-016
Hex cap screw, 3/8-16 x 1, grade 5, zinc, box of 100
BX
2
F-04-3
70-017
Lockout tag, "Do Not Operate"
EA
35
```

## Vendor\_Price\_Sheets\_Aug2026.pdf

[Open the file](inputs/Vendor_Price_Sheets_Aug2026.pdf) · PDF, 22 KB

```
--- page 1 of 6 ---
Page 1
Alden Bearing & Drive Supply
6120 Clinton Drive, Houston, TX 77020
Customer price sheet Q-20817
Customer: Crescent Bayou Healthcare Linen, Plant 2 (your vendor no. V-1014)
Prices good 08/01/2026 through 10/31/2026. Sales tax not included.
Cat. no.
Mfr part no.
Mfr
Description
Sold by
1-9
10+
Lead time
AB20232
F4B-SC-108
Dodge
Flange bearing, 4-bolt, 1-1/2 in bore
EA
68.90
63.40
Stock
AB20696
F2B-SC-012
Dodge
Flange bearing, 2-bolt, 3/4 in bore
EA
32.45
29.85
Stock
AB21718
L100-NBR
Lovejoy
Jaw coupling spider, L100, Buna-N
EA
11.95
11.00
Stock
AB23801
5VX1000
Gates
V-belt, 5VX1000, cogged
EA
48.30
44.40
3 days
AB26796
B112
Gates
V-belt, B112, classical
EA
22.25
20.40
Stock
AB29428
6208-2RS1
SKF
Ball bearing, 6208, 2 rubber seals
EA
27.40
25.20
Stock
AB33365
RS50CL
Tsubaki
Connecting link, #50
EA
1.75
1.55
Stock
AB34838
800-8M-30
Gates
Timing belt, 800-8M-30
EA
42.10
38.70
3 days
AB36606
P2B-SC-200
Dodge
Pillow block, 2 in bore, set screw
EA
98.70
90.80
Stock
AB37333
F4B-SC-104
Dodge
Flange bearing, 4-bolt, 1-1/4 in bore
EA
53.60
49.30
Stock
AB38188
6308-2RS1
SKF
Ball bearing, 6308, 2 rubber seals
EA
39.95
36.75
Stock
AB40558
3VX500
Gates
V-belt, 3VX500, cogged
EA
17.20
15.80
Stock
AB40919
6206-2RS1
SKF
Ball bearing, 6206, 2 rubber seals
EA
17.65
16.25
Stock
AB41739
19992
SKF
Oil seal, 2.000 x 3.000 x 0.375 in
EA
12.95
11.90
Stock
AB41821
CF 1 1/4 SB
McGill
Cam follower, 1-1/4 in, sealed
EA
39.10
35.95
3 days
AB43865
2012-1-1/2
Dodge
Taper-Lock bushing, 2012 x 1-1/2
EA
30.10
27.70
Stock
AB47453
22215 E/C3
SKF
Spherical roller bearing, 22215, C3
EA
191.50
176.20
5 days
AB48243
45X62X8 HMSA10 RG
SKF
Oil seal, 45 x 62 x 8 mm
EA
10.05
9.25
Stock
AB48407
L150-NBR
Lovejoy
Jaw coupling spider, L150, Buna-N
EA
24.90
22.90
Stock
AB52318
RS40CL
Tsubaki
Connecting link, #40
EA
1.40
1.25
Stock
AB52643
B60
Gates
V-belt, B60, classical
EA
12.60
11.55
Stock
AB52680
RS60RB-10
Tsubaki
Roller chain, #60, 10 ft box
BX 10 ft
81.75
75.20
Stock
AB53481
B75
Gates
V-belt, B75, classical
EA
15.20
13.95
Stock
AB56632
SK-1-7/8
Dodge
QD bushing, SK x 1-7/8
EA
34.50
31.75
3 days
AB66993
BX68
Gates
V-belt, BX68, cogged
EA
19.90
18.25
Stock
AB68731
1120-8M-50
Gates
Timing belt, 1120-8M-50
EA
80.20
73.75
3 days
AB69906
RS50RB-10
Tsubaki
Roller chain, #50, 10 ft box
BX 10 ft
60.10
55.25
Stock
AB71044
6205-2RSH
SKF
Ball bearing, 6205, 2 rubber seals
EA
14.20
13.05
Stock
AB73497
SDS-1-3/8
Dodge
QD bushing, SDS x 1-3/8
EA
24.60
22.60
Stock
AB78305
P2B-SC-100
Dodge
Pillow block, 1 in bore, set screw
EA
45.70
42.05
Stock
AB81030
A42
Gates
V-belt, A42, classical
EA
9.15
8.40
Stock
AB81481
RS40RB-10
Tsubaki
Roller chain, #40, 10 ft box
BX 10 ft
47.10
43.30
Stock
AB89473
5VX800
Gates
V-belt, 5VX800, cogged
EA
39.75
36.50
Stock
AB90112
B81
Gates
V-belt, B81, classical
EA
16.10
14.80
Stock
AB90119
6207-2RS1
SKF
Ball bearing, 6207, 2 rubber seals
EA
21.85
20.10
Stock
AB90126
RS80RB-10
Tsubaki
Roller chain, #80, 10 ft box
BX 10 ft
131.00
120.50
3 days
Ordering terms
• Prices per selling unit. The 10+ price applies to 10 or more of the same part number on one order.
• Free local delivery on orders of $250.00 or more. Under $250.00, delivery is $18.00.
• Rush: 2nd working day on any item, $30.00 per line, any quantity.
• Terms net 30.
• "Stock" means delivery the next working day. Other lead times are working days from the day the order is placed.

--- page 2 of 6 ---
Page 2
Channelview Steam & Valve
1540 Sheldon Road, Channelview, TX 77530
Customer price sheet CSV-26-1193
Customer: Crescent Bayou Healthcare Linen, Plant 2 (your vendor no. V-1032)
Prices good 08/01/2026 through 10/31/2026. Sales tax not included.
Cat. no.
Mfr part no.
Mfr
Description
Sold by
Price
Lead time
211-89
N36-1/2
Watts
Vacuum breaker, 1/2 NPT
EA
46.00
Stock
223-68
GGW-58
Conbraco
Gauge glass washer and ring set, 5/8 in
ST
4.40
Stock
229-97
3.5X4.5X.75E
Topog-E
Handhole gasket, 3-1/2 x 4-1/2 x 3/4,
elliptical
PK of 6
48.00
Stock
274-71
CG-3-150
Flexitallic
Spiral wound gasket, 3 in, class 150
EA
10.10
Stock
430-84
CG-2-150
Flexitallic
Spiral wound gasket, 2 in, class 150
EA
8.10
Stock
442-18
11M-3/4
Mueller Steam
Y-strainer, 3/4 NPT, cast iron, 250 psi
EA
37.80
Stock
535-78
CG-4-150
Flexitallic
Spiral wound gasket, 4 in, class 150
EA
12.75
Stock
601-16
TD52-1/2
Spirax Sarco
Steam trap, thermodynamic, 1/2 NPT
EA
142.00
Stock
613-91
811-RK-125
Armstrong
Repair kit, inverted bucket trap, 811, 125
psi
KT
59.75
Stock
665-76
811-3/4-125
Armstrong
Steam trap, inverted bucket, 3/4 NPT, 125
psi
EA
172.50
Stock
668-77
12X16X1.25E
Topog-E
Manway gasket, 12 x 16 x 1-1/4, elliptical
EA
39.50
Stock
679-96
J2-SK
Johnson
Rotary steam joint seal kit, 2 in
KT
198.00
5 days
693-30
AF4550-1-24
Hose Master
Braided steam hose, stainless, 1 in x 24 in
EA
94.80
3 days
729-91
GG-58-18RL
Conbraco
Gauge glass, 5/8 x 18 in, red line
EA
23.30
Stock
748-96
45-1279-200
Ashcroft
Pressure gauge, 0-200 psi, 4-1/2 in, 1/4
NPT
EA
121.00
3 days
819-36
77C-14501
Apollo
Ball valve, 1 NPT, 150 psi steam
EA
58.10
Stock
830-12
FTI-15-1
Spirax Sarco
Steam trap, float and thermostatic, 1 in, 15
psi
EA
271.00
5 days
830-74
77C-14401
Apollo
Ball valve, 3/4 NPT, 150 psi steam
EA
42.25
Stock
910-11
800-1/2-125
Armstrong
Steam trap, inverted bucket, 1/2 NPT, 125
psi
EA
158.00
Stock
910-12
T-134-2
Nibco
Gate valve, 2 NPT, bronze, class 150
EA
187.00
3 days
Ordering terms
• Free delivery in Harris County on orders of $500.00 or more. Under $500.00, delivery is $35.00.
• Rush: 2nd working day, $45.00 per line, any quantity.
• Terms net 30.
• "Stock" means delivery the next working day. Other lead times are working days from the day the order is placed.

--- page 3 of 6 ---
Page 3
Gulf Laundry Machinery Parts
Ships from Beaumont, TX
Customer price sheet 2026-B / Acct 40771
Customer: Crescent Bayou Healthcare Linen, Plant 2 (your vendor no. V-1057)
Prices good 08/01/2026 through 10/31/2026. Sales tax not included.
Cat. no.
Mfr part no.
Mfr
Description
Sold by
Price
Lead time
GL-3090
GL-3090
Gulf Laundry
Ironer chest joint seal, IR-2 pattern
EA
Obsolete, no longer made.
GL-3108
GL-3108
Gulf Laundry
Ironer roll pad, polyester needlefelt, 800
mm roll
EA
424.00
10 days
GL-3122
GL-3122
Gulf Laundry
Ironer roll spring pack, 800 mm
EA
298.00
10 days
GL-3140
GL-3140
Gulf Laundry
Ironer wax cloth, 126 in
EA
91.00
Stock
GL-3165
GL-3165
Gulf Laundry
Ironer guide tape, Nomex, 3/4 in x 100 yd
RL 100 yd
64.75
Stock
GL-3171
GL-3171
Gulf Laundry
Ironer wax, granular, 25 lb pail
PL
99.00
Stock
GL-4402L
GL-4402L
Gulf Laundry
Feeder clamp assembly, left hand
EA
56.25
3 days
GL-4402R
GL-4402R
Gulf Laundry
Feeder clamp assembly, right hand
EA
56.25
3 days
GL-4417
GL-4417
Gulf Laundry
Feeder belt, white urethane, 4 in x 158 in
EA
29.60
3 days
GL-5210
GL-5210
Gulf Laundry
Washer-extractor door gasket
EA
137.00
3 days
GL-5226
GL-5226
Gulf Laundry
Drain valve diaphragm, 3 in
EA
43.80
Stock
GL-6015
GL-6015
Gulf Laundry
Tunnel washer compartment seal kit
KT
398.00
10 days
GL-6130
GL-6130
Gulf Laundry
Press membrane, 50 bar
EA
3,725.00
15 days
GL-6144
GL-6144
Gulf Laundry
Press shuttle belt
EA
885.00
15 days
GL-7702
GL-7702
Gulf Laundry
Dryer door gasket, 10 ft
EA
47.20
Stock
GL-7709
GL-7709
Gulf Laundry
Dryer door hinge kit
KT
64.00
3 days
GL-7714
GL-7714
Gulf Laundry
Dryer lint screen panel
EA
Replaced by GL-7714-2.
Direct fit.
GL-7714-2
GL-7714-2
Gulf Laundry
Dryer lint screen panel
EA
74.80
3 days
GL-7731
GL-7731
Gulf Laundry
Dryer basket support roller, 8 in
EA
121.50
3 days
GL-7750
GL-7750
Gulf Laundry
Dryer ignition electrode
EA
37.25
Stock
GL-7752
GL-7752
Gulf Laundry
Dryer flame sensor rod
EA
36.70
Stock
GL-8021
GL-8021
Gulf Laundry
Folder air-jet nozzle
EA
15.00
Stock
GL-9005
GL-9005
Gulf Laundry
Dosing pump squeeze tube, 1/2 in ID
EA
23.00
Stock
GL-9210
GL-9210
Gulf Laundry
Rail trolley wheel, nylon, 2 in
PK of 10
49.50
Stock
Ordering terms
• Freight prepaid on orders of $1,500.00 or more. Under $1,500.00, flat freight $95.00.
• Rush: 2nd working day, $85.00 per line, any quantity. Available on all ironer, dryer and feeder parts.
• Terms net 30.
• "Stock" means delivery the next working day. Other lead times are working days from the day the order is placed.

--- page 4 of 6 ---
Page 4
Magnolia Electric Supply
3025 Telephone Road, Houston, TX 77023
Customer price sheet MES-88140
Customer: Crescent Bayou Healthcare Linen, Plant 2 (your vendor no. V-1088)
Prices good 08/01/2026 through 10/31/2026. Sales tax not included.
Cat. no.
Mfr part no.
Mfr
Description
Sold by
Price
Lead time
ME-24801
25B-D010N104
Allen-Bradley
VFD, 5 HP, 480 V, open
EA
702.00
5 days
ME-26124
LPJ-60SP
Bussmann
Fuse, 60 A, class J, time delay
BX of 10
356.00
Stock
ME-34162
800F-X10
Allen-Bradley
Contact block, NO, screw terminal
EA
11.40
Stock
ME-35600
GMA-2-R
Bussmann
Fuse, 2 A, 5 x 20 mm, fast acting
PK of 5
5.75
Stock
ME-43713
FNQ-R-5
Bussmann
Fuse, 5 A, class CC, time delay
BX of 10
190.50
Stock
ME-45758
FRS-R-30
Bussmann
Fuse, 30 A, class RK5, 600 V
BX of 10
166.00
Stock
ME-52255
100-C23D10
Allen-Bradley
Contactor, 23 A, 120 V coil
EA
115.00
Stock
ME-52885
NBB4-12GM50-E2-V1
Pepperl+Fuchs
Proximity switch, M12, PNP NO, 4 mm
EA
59.60
Stock
ME-58779
QUINT4-PS/1AC/24DC
/5
Phoenix
Contact
Power supply, 24 VDC, 5 A, DIN rail
EA
201.00
3 days
ME-65138
MY4N-DC24
Omron
Relay, 4PDT, 24 VDC coil, plug-in
EA
9.95
Stock
ME-66503
QS18VP6LPQ8
Banner
Photo-eye, 18 mm, polarized
retroreflective, PNP
EA
99.80
Stock
ME-68142
800FP-MT44
Allen-Bradley
E-stop operator, red mushroom, twist
release
EA
35.00
Stock
ME-76751
KT-LED15T8-48G-840-
D
Keystone
LED tube, T8, 4 ft, 4000 K, direct wire
CS of 25
197.50
Stock
ME-79352
LPJ-30SP
Bussmann
Fuse, 30 A, class J, time delay
BX of 10
219.50
Stock
ME-80582
100-C43D10
Allen-Bradley
Contactor, 43 A, 120 V coil
EA
242.00
Stock
ME-80666
RK 4.4T-5
Turck
Cordset, M12 4-pin, straight, 5 m
EA
Discontinued. No
replacement stocked.
ME-87173
PYF14A-N
Omron
Relay socket, 14-pin, DIN rail
EA
6.60
Stock
ME-88773
BRT-84
Banner
Reflector, 84 mm round
EA
8.40
Stock
ME-91200
LPJ-15SP
Bussmann
Fuse, 15 A, class J, time delay
BX of 10
212.00
Stock
ME-91203
100-C09D10
Allen-Bradley
Contactor, 9 A, 120 V coil
EA
78.00
Stock
Ordering terms
• Free counter and truck delivery, no minimum.
• Rush: 2nd working day on factory items, $25.00 per line, any quantity.
• Terms net 30.
• "Stock" means delivery the next working day. Other lead times are working days from the day the order is placed.

--- page 5 of 6 ---
Page 5
Pasadena Fluid Power
2208 Red Bluff Road, Pasadena, TX 77506
Customer price sheet PFP-0826-311
Customer: Crescent Bayou Healthcare Linen, Plant 2 (your vendor no. V-1103)
Prices good 08/01/2026 through 10/31/2026. Sales tax not included.
Cat. no.
Mfr part no.
Mfr
Description
Sold by
Price
Lead time
PFP60130
10CU35-130
Parker
Coalescing filter element, AC outlet
EA
149.50
5 days
PFP39512
937399Q
Parker
Hydraulic return filter element
EA
90.25
3 days
-
AF40P-060S
SMC
Air filter element, 5 micron, 1/2 in FRL
EA
Replaced by AF40P-090S.
Direct fit.
PFP61523
AF40P-090S
SMC
Air filter element, 5 micron, 1/2 in FRL
EA
13.20
Stock
PFP43262
AR40-N04BG-Z
SMC
Regulator, 1/2 NPT, 0-125 psi, with gauge
EA
71.50
Stock
PFP30249
AS2201F-N01-07SA
SMC
Speed control, elbow, 1/4 tube x 1/8 NPT
EA
11.15
Stock
PFP39424
KQ2H07-35AS
SMC
Push-in fitting, male, 1/4 tube x 1/4 NPT
PK of 10
31.80
Stock
PFP64559
KQ2H11-36AS
SMC
Push-in fitting, male, 3/8 tube x 3/8 NPT
PK of 10
44.60
Stock
PFP91044
KQ2L07-35AS
SMC
Push-in fitting, elbow, 1/4 tube x 1/4 NPT
PK of 10
36.40
Stock
PFP56133
KQ2T07-00A
SMC
Push-in union tee, 1/4 tube
PK of 10
39.10
Stock
PFP31951
NCDGBN40-0600
SMC
Air cylinder, 1-1/2 bore x 6 stroke, double
acting
EA
88.50
3 days
PFP47326
NCDGBN50-1200
SMC
Air cylinder, 2 bore x 12 stroke, double
acting
EA
127.00
5 days
PFP64661
NCG40-PS
SMC
Seal kit, 1-1/2 bore cylinder
KT
19.15
3 days
PFP67530
P2E-KV32C1
Parker
Solenoid coil, 24 VDC, with light
EA
40.50
Stock
PFP87224
SY7120-5DZ-N11T
SMC
Solenoid valve, 5/2, 24 VDC, 1/4 NPT
EA
76.75
Stock
PFP32068
TIUB07BU-65
SMC
Polyurethane tubing, 1/4 OD, blue
RL 65 ft
44.00
Stock
PFP60953
TIUB11BU-65
SMC
Polyurethane tubing, 3/8 OD, blue
RL 65 ft
73.40
Stock
Ordering terms
• Freight allowed on orders of $1,500.00 or more. Under $1,500.00, freight is $24.00.
• Rush: 2nd working day, $40.00 per line, any quantity.
• Terms net 30.
• "Stock" means delivery the next working day. Other lead times are working days from the day the order is placed.

--- page 6 of 6 ---
Page 6
Westpark Industrial Supply
10450 Westpark Drive, Houston, TX 77042
Customer price sheet WIS 41826
Customer: Crescent Bayou Healthcare Linen, Plant 2 (your vendor no. V-1146)
Prices good 08/01/2026 through 10/31/2026. Sales tax not included.
Cat. no.
Mfr part no.
Mfr
Description
Sold by
Price
Lead time
24171
250025-526
Sullair
Compressor oil filter
EA
46.90
3 days
24288
455004
Brighton-Best
Hex cap screw, 3/8-16 x 1, grade 5, zinc
BX of 100
14.55
Stock
26363
DTE-25-5
Mobil
Hydraulic oil, AW 46, 5 gal pail
PL
98.50
Stock
27301
PLT2S-C0
Panduit
Cable tie, 8 in, black, 50 lb
BG of 100
22.10
Stock
30611
80055.022020
Flanders
Pleated air filter, 20 x 20 x 2, MERV 8
CS of 12
69.60
Stock
39087
KS132
Kroil
Penetrating oil, 11 oz aerosol
CS of 12
142.80
Stock
41171
SL35420
CRC
Chain oil, high temperature, 1 gal
GL
58.75
3 days
51108
93-850-L
Ansell
Nitrile gloves, 6 mil, large
CS of 10
145.00
Stock
52795
24231
Loctite
Threadlocker, medium, blue, 50 ml
EA
35.50
Stock
60541
MOBILUX EP2-14
Mobil
Grease, EP2 lithium, 14 oz tube
CS of 10
64.00
Stock
61874
RK 4.4T-5
Turck
Cordset, M12 4-pin, straight, 5 m
EA
20.40
Stock
65066
51007
Loctite
Anti-seize, nickel, 8 oz brush top
EA
30.00
Stock
73200
02250135-155
Sullair
Compressor intake filter element
EA
80.25
3 days
75280
05088
CRC
Brake and parts cleaner, non-chlorinated,
14 oz
CS of 12
60.00
Stock
79724
31403
Oatey
PTFE thread tape, 1/2 in x 520 in
EA
1.50
Stock
83411
POLYREX EM-14
Mobil
Grease, high temperature, 14 oz tube
CS of 10
112.00
Stock
84692
65520
Brady
Lockout tag, "Do Not Operate"
PK of 25
25.50
Stock
89930
80055.022025
Flanders
Pleated air filter, 20 x 25 x 2, MERV 8
CS of 12
78.00
Stock
91300
80055.021620
Flanders
Pleated air filter, 16 x 20 x 2, MERV 8
CS of 12
62.40
Stock
91309
SB1810ST
Pyramex
Safety glasses, clear, anti-fog
EA
3.10
Stock
Ordering terms
• Free delivery on orders of $200.00 or more. Under $200.00, delivery is $15.00.
• Rush: 2nd working day, $30.00 per line, any quantity.
• Terms net 30.
• "Stock" means delivery the next working day. Other lead times are working days from the day the order is placed.
```

## WO\_Parts\_Reservations\_Aug31-Sep27.xlsx

[Open the file](inputs/WO_Parts_Reservations_Aug31-Sep27.xlsx) · Excel workbook, 9 KB

**Sheet: Parts Reservations**

| Work Order Parts Reservations, Plant 2 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Scheduled start 08/31/2026 through 09/27/2026. Run 08/24/2026 6:05 AM |   |   |   |   |   |   |   |   |   |   |   |
| WO No. | Sched. start | Asset | Work description | Item No. | Part description | Stock UOM | Qty required | Qty issued | Issue date | Still to issue | Comment |
| 88174 | 2026-08-31 | DR-01 | Dryer 500-hr PM, belts and rollers | 10-001 | V-belt, B75, classical | EA | 3 | 0 |   | 3 |   |
| 88174 | 2026-08-31 | DR-01 | Dryer 500-hr PM, belts and rollers | 10-008 | V-belt, 3VX500, cogged | EA | 2 | 0 |   | 2 |   |
| 88174 | 2026-08-31 | DR-01 | Dryer 500-hr PM, belts and rollers | 30-008 | Dryer door gasket, 10 ft | EA | 1 | 0 |   | 1 |   |
| 88175 | 2026-08-31 | DR-02 | Dryer 500-hr PM, belts and rollers | 10-001 | V-belt, B75, classical | EA | 3 | 0 |   | 3 |   |
| 88175 | 2026-08-31 | DR-02 | Dryer 500-hr PM, belts and rollers | 10-008 | V-belt, 3VX500, cogged | EA | 2 | 0 |   | 2 |   |
| 88180 | 2026-09-02 | IR-3 | Re-pad all 3 rolls, change guide tape | 30-001 | Ironer roll pad, polyester needlefelt, 800 mm roll | EA | 3 | 0 |   | 3 |   |
| 88180 | 2026-09-02 | IR-3 | Re-pad all 3 rolls, change guide tape | 30-003 | Ironer guide tape, Nomex, 3/4 in x 100 yd | RL | 2 | 0 |   | 2 |   |
| 88180 | 2026-09-02 | IR-3 | Re-pad all 3 rolls, change guide tape | 30-002 | Ironer wax cloth, 126 in | EA | 1 | 0 |   | 1 |   |
| 88180 | 2026-09-02 | IR-3 | Re-pad all 3 rolls, change guide tape | 70-002 | Grease, high temperature, 14 oz tube | EA | 2 | 0 |   | 2 |   |
| 88186 | 2026-09-04 | LC-1 | Lint collector fan belt change | 10-003 | V-belt, 5VX800, cogged | EA | 4 | 4 | 2026-08-21 | 0 | Issued parts staged at job cart |
| 88190 | 2026-09-06 | BL-1 | Annual waterside inspection | 40-011 | Handhole gasket, 3-1/2 x 4-1/2 x 3/4, elliptical | EA | 14 | 0 |   | 14 |   |
| 88190 | 2026-09-06 | BL-1 | Annual waterside inspection | 40-012 | Manway gasket, 12 x 16 x 1-1/4, elliptical | EA | 2 | 0 |   | 2 |   |
| 88190 | 2026-09-06 | BL-1 | Annual waterside inspection | 40-013 | Gauge glass, 5/8 x 18 in, red line | EA | 1 | 0 |   | 1 |   |
| 88190 | 2026-09-06 | BL-1 | Annual waterside inspection | 40-014 | Gauge glass washer and ring set, 5/8 in | ST | 2 | 0 |   | 2 |   |
| 88190 | 2026-09-06 | BL-1 | Annual waterside inspection | 70-010 | Anti-seize, nickel, 8 oz brush top | EA | 1 | 0 |   | 1 |   |
| 88197 | 2026-09-08 | SC-2 | Soil conveyor quarterly PM | 10-002 | V-belt, BX68, cogged | EA | 1 | 0 |   | 1 |   |
| 88197 | 2026-09-08 | SC-2 | Soil conveyor quarterly PM | 20-007 | Flange bearing, 4-bolt, 1-1/4 in bore | EA | 1 | 0 |   | 1 |   |
| 88197 | 2026-09-08 | SC-2 | Soil conveyor quarterly PM | 10-016 | Jaw coupling spider, L100, Buna-N | EA | 1 | 0 |   | 1 |   |
| 88201 | 2026-09-09 | FL-1 | Folder quarterly PM | 10-006 | V-belt, B60, classical | EA | 2 | 0 |   | 2 |   |
| 88201 | 2026-09-09 | FL-1 | Folder quarterly PM | 10-009 | Timing belt, 800-8M-30 | EA | 1 | 0 |   | 1 |   |
| 88201 | 2026-09-09 | FL-1 | Folder quarterly PM | 60-003 | Seal kit, 1-1/2 bore cylinder | KT | 2 | 0 |   | 2 |   |
| 88201 | 2026-09-09 | FL-1 | Folder quarterly PM | 30-018 | Folder air-jet nozzle | EA | 2 | 0 |   | 2 |   |
| 88204 | 2026-09-10 | Plant | Compressed air FRL element change, all drops | 60-011 | Air filter element, 5 micron, 1/2 in FRL | EA | 8 | 0 |   | 8 |   |
| 88209 | 2026-09-13 | IR-1 | Roll 2 journal bearing change | 20-010 | Spherical roller bearing, 22215, C3 | EA | 2 | 0 |   | 2 |   |
| 88209 | 2026-09-13 | IR-1 | Roll 2 journal bearing change | 20-011 | Oil seal, 45 x 62 x 8 mm | EA | 2 | 0 |   | 2 |   |
| 88209 | 2026-09-13 | IR-1 | Roll 2 journal bearing change | 70-002 | Grease, high temperature, 14 oz tube | EA | 2 | 0 |   | 2 |   |
| 88209 | 2026-09-13 | IR-1 | Roll 2 journal bearing change | 10-014 | Connecting link, #50 | EA | 2 | 0 |   | 2 |   |
| 88212 | 2026-09-14 | PR-1 | Press hydraulic PM | 60-015 | Hydraulic return filter element | EA | 1 | 0 |   | 1 |   |
| 88212 | 2026-09-14 | PR-1 | Press hydraulic PM | 70-004 | Hydraulic oil, AW 46, 5 gal pail | PL | 3 | 0 |   | 3 |   |
| 88212 | 2026-09-14 | PR-1 | Press hydraulic PM | 20-012 | Oil seal, 2.000 x 3.000 x 0.375 in | EA | 1 | 0 |   | 1 |   |
| 88215 | 2026-09-15 | MAU-1 to 3 | Make-up air filter change | 70-005 | Pleated air filter, 20 x 20 x 2, MERV 8 | EA | 24 | 0 |   | 24 |   |
| 88216 | 2026-09-15 | RTU-1 to 6 | Rooftop unit filter change | 70-006 | Pleated air filter, 20 x 25 x 2, MERV 8 | EA | 24 | 12 | 2026-08-20 | 12 | Issued parts staged at job cart |
| 88220 | 2026-09-17 | DR-07 | Dryer 1000-hr PM, belts and seals | 10-007 | V-belt, B112, classical | EA | 3 | 0 |   | 3 |   |
| 88220 | 2026-09-17 | DR-07 | Dryer 1000-hr PM, belts and seals | 30-009 | Dryer lint screen panel | EA | 2 | 0 |   | 2 |   |
| 88220 | 2026-09-17 | DR-07 | Dryer 1000-hr PM, belts and seals | 30-010 | Dryer basket support roller, 8 in | EA | 2 | 0 |   | 2 |   |
| 88220 | 2026-09-17 | DR-07 | Dryer 1000-hr PM, belts and seals | 30-011 | Dryer ignition electrode | EA | 1 | 0 |   | 1 |   |
| 88224 | 2026-09-20 | IR-4 | Steam trap survey repairs | 40-001 | Steam trap, inverted bucket, 3/4 NPT, 125 psi | EA | 2 | 0 |   | 2 |   |
| 88224 | 2026-09-20 | IR-4 | Steam trap survey repairs | 40-004 | Repair kit, inverted bucket trap, 811, 125 psi | KT | 2 | 0 |   | 2 |   |
| 88224 | 2026-09-20 | IR-4 | Steam trap survey repairs | 40-008 | Spiral wound gasket, 2 in, class 150 | EA | 4 | 0 |   | 4 |   |
| 88224 | 2026-09-20 | IR-4 | Steam trap survey repairs | 40-006 | Ball valve, 3/4 NPT, 150 psi steam | EA | 1 | 0 |   | 1 |   |
| 88228 | 2026-09-22 | AC-2 | Compressor 2000-hr service | 70-007 | Compressor intake filter element | EA | 1 | 0 |   | 1 |   |
| 88228 | 2026-09-22 | AC-2 | Compressor 2000-hr service | 70-008 | Compressor oil filter | EA | 1 | 0 |   | 1 |   |
| 88228 | 2026-09-22 | AC-2 | Compressor 2000-hr service | 60-012 | Coalescing filter element, AC outlet | EA | 1 | 0 |   | 1 |   |
| 88231 | 2026-09-23 | IR-4 | Roll 1 gearbox exchange | NON-STK | Gearbox, ironer roll drive, rebuilt exchange | EA | 1 | 0 |   | 1 | Direct purchase, PO 26-4851 |
| 88231 | 2026-09-23 | IR-4 | Roll 1 gearbox exchange | 20-011 | Oil seal, 45 x 62 x 8 mm | EA | 2 | 0 |   | 2 |   |
| 88231 | 2026-09-23 | IR-4 | Roll 1 gearbox exchange | 10-013 | Roller chain, #50, 10 ft box | BX | 1 | 0 |   | 1 |   |
| 88236 | 2026-09-25 | TW-1 | Tunnel washer monthly PM | 10-017 | Jaw coupling spider, L150, Buna-N | EA | 1 | 0 |   | 1 |   |
| 88236 | 2026-09-25 | TW-1 | Tunnel washer monthly PM | 30-014 | Drain valve diaphragm, 3 in | EA | 1 | 0 |   | 1 |   |
| 88236 | 2026-09-25 | TW-1 | Tunnel washer monthly PM | 30-019 | Dosing pump squeeze tube, 1/2 in ID | EA | 4 | 0 |   | 4 |   |
