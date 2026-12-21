# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AP-14\_nonmerch\_invoice\_processing.docx

[Open the file](inputs/AP-14_nonmerch_invoice_processing.docx) · Word document, 40 KB

#### AP-14 Non-Merchandise Invoice Processing

Covers supplies, equipment, services and utilities for stores and HQ departments. Goods for resale are handled by Merchandise Payables under AP-02.

##### 1. Batch and documents

- Work each scan packet as one batch. Number vouchers in packet order starting at 001. One voucher per invoice or credit memo.

- Vendor statements are not vouchered. Log them RS.

- Check every invoice against voucher history by vendor and invoice number. Ignore hyphens, spaces and leading zeros. A repeat of an invoice already vouchered is rejected, code RD.

- Utility bills have no invoice number. Use the account number, digits only, a hyphen, and the bill date as MMDDYY. Voucher current charges only. Check any balance forward to history. Current charges are the billed amount for batch control.

##### 2. PO invoices

- Match each line to the PO and to goods receipts or service entries. Quantity payable is quantity received less quantity already invoiced. Watch units of measure.

- Over-billed quantity: pay the quantity payable and short-pay the rest, code SQ. No tolerance on quantity.

- Price: pay as billed if the unit price is no more than 2% above the PO and the line difference is no more than \$50.00. Otherwise pay the PO price and short-pay the rest, code SP.

- Freight is payable only on POs marked ADD. On PPA orders short-pay it, code SF.

- Nothing received on the PO: hold the invoice, code HR. Held invoices are not vouchered.

- PO terms, cost center, account and project govern, except as stated in section 4.

- A short-pay stands until the vendor sends a credit or proof. Do not hold the rest of the invoice for it.

##### 3. Non-PO invoices

An approval in workflow is required for the full invoice amount, by someone with authority for it. If it is missing or short, hold the invoice, code HA, and refer it to the next level that has the authority. Utility bills run under standing authorization and need no approval.

| **Approver**                         | **Authority per invoice** |
|--------------------------------------|---------------------------|
| Store Manager                        | to \$1,000                |
| District Manager, department Manager | to \$5,000                |
| Director                             | to \$25,000               |
| Vice President                       | over \$25,000             |

##### 4. Coding

- One distribution line per PO line. On non-PO invoices, one line per cost center and account.

- Sales tax, freight and surcharges have no account of their own. Spread tax over the taxable lines, freight over all lines, and a surcharge over the charges it is figured on, in proportion to line amount. Put rounding on the last line.

- Equipment at \$2,500 or more per unit on a CAP project goes to 1580 with the project number, including its freight, tax and installation. Repairs and replacement components stay in R&M at any amount.

- Service billed in advance for more than three months, \$5,000 or more: code to 1410 even if the PO shows an expense account. General Accounting sets up the amortization.

- Code March services to expense as usual. Month-end accruals reverse automatically on day 1.

- Carry the 1099 type from the vendor master to every line of the voucher.

##### 5. Virginia sales and use tax

All Districts 1 and 2 stores and HQ are in 5.3% localities. The Taxable flag on the PO line governs PO purchases.

- Separately stated labor and freight are not taxable. Packaging that leaves the store with product is bought tax-exempt.

- Tax billed on a non-taxable line is short-paid, code ST. Where quantity or price is cut, cut the tax with it and report it under the same code as the cut.

- Taxable purchase with no tax billed: accrue use tax at 5.3% of the goods. Add it to the line and credit 2230, cost center 000, on the same voucher. The voucher total stays at what we owe the vendor.

- Contractors working on the building (HVAC, doors and locks, paving) are the taxable users of their materials. Do not accrue on their invoices.

##### 6. Terms and pay selection

- Runs are weekly, on Thursday. The run date is the payment date.

- Figure due and discount dates from the invoice date, not the received date. Utilities pay by the due date on the bill.

- Select a voucher if it is due before the next run date, or if its discount date is on or after this run date and before the next run date. Everything else waits.

- Take every discount still open on the run date. Figure it on vouchered goods and services before tax and freight.

- Credit memos carry no discount and go in the first run that pays the vendor.

- One payment per vendor, sent to the remit address in the vendor master.

- Remit address or bank details on an invoice differ from the master: voucher it with Pay Hold = Y, code HV, and leave it out of the run. Vendor Maintenance confirms the change by phone with the number on file.

##### 7. Reason codes

| **Code** | **Meaning**                               | **Refer to**                 |
|----------|-------------------------------------------|------------------------------|
| SQ       | Short-pay, quantity over receipt          | Purchasing                   |
| SP       | Short-pay, price over tolerance           | Purchasing                   |
| SF       | Short-pay, freight not allowed            | Purchasing                   |
| ST       | Short-pay, tax billed in error            | Vendor                       |
| HR       | Held, no receipt                          | Receiving store              |
| HA       | Held, approval missing or under authority | Next approver with authority |
| HV       | Vouchered on pay hold, vendor data change | Vendor Maintenance           |
| RD       | Rejected, duplicate                       | None, return to vendor       |
| RS       | Statement, no voucher                     | None, file                   |

##### 8. Batch workbook

- Voucher Upload: debits positive, credits negative. Lines add to the amount payable to the vendor before discount. Repeat the header fields on every line.

- Exceptions: one row per document and reason code. Billed and Vouchered are the full document amounts. Difference is the amount for that code.

- Payment Proposal: one row per voucher selected, grouped by vendor. Enter the payment total on the vendor's last row.

- Batch Control: must prove to zero before the batch is released.

## NM\_batch\_template.xlsx

[Open the file](inputs/NM_batch_template.xlsx) · Excel workbook, 15 KB

**Sheet: Voucher Upload**

| Tinker Creek Food Stores, Inc. – Non-Merchandise AP |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Voucher Upload |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Batch ID |   |   | NM-042026-01 |   |   |   |   |   |   |   |   |   |   |   |   |
| Run date |   |   | 2026-04-23 |   |   |   |   |   |   |   |   |   |   |   |   |
| Prepared by |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Voucher Seq | Packet Page | Vendor No | Vendor Name | Invoice No | Invoice Date | Doc Type (INV/CM) | PO No | PO Line | Cost Center | GL Account | Project | Line Description | Line Amount | Terms | Due Date |

… (more columns in the original file)

**Sheet: Exceptions**

| Tinker Creek Food Stores, Inc. – Non-Merchandise AP |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Exceptions – short-pays, holds and rejects |   |   |   |   |   |   |   |   |   |
| Batch ID |   | NM-042026-01 |   |   |   |   |   |   |   |
| Run date |   | 2026-04-23 |   |   |   |   |   |   |   |
| Prepared by |   |   |   |   |   |   |   |   |   |
| Packet Page | Vendor No | Vendor Name | Invoice No | Billed | Vouchered | Difference | Code | Explanation | Refer To |

**Sheet: Payment Proposal**

| Tinker Creek Food Stores, Inc. – Non-Merchandise AP |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Payment Proposal |   |   |   |   |   |   |   |   |   |   |   |
| Batch ID | NM-042026-01 |   |   |   |   |   |   |   |   |   |   |
| Run date | 2026-04-23 |   |   |   |   |   |   |   |   |   |   |
| Prepared by |   |   |   |   |   |   |   |   |   |   |   |
| Vendor No | Vendor Name | Pay Method | Remit To | Voucher Seq | Invoice No | Due Date | Disc Date | Gross | Discount | Net | Payment Total |

**Sheet: Batch Control**

| Tinker Creek Food Stores, Inc. – Non-Merchandise AP |   |   |
|---|---|---|
| Batch Control |   |   |
| Batch ID |   | NM-042026-01 |
| Run date |   | 2026-04-23 |
| Prepared by |   |   |
| Control | Count | Amount |
| Documents in packet, as billed |   |   |
| Less: statements (RS) |   |   |
| Less: duplicates rejected (RD) |   |   |
| Less: held, not vouchered (HR, HA) |   |   |
| Less: short-pays (SQ, SP, SF, ST) |   |   |
| Vouchers this batch |   |   |
| Total of Voucher Upload tab |   |   |
| Difference (must be zero) |   |   |
| Vouchers selected for this run, gross |   |   |
| Less: discounts taken |   |   |
| Net payments this run |   |   |
| ACH payments |   |   |
| Check payments |   |   |
| Vouchers on pay hold (HV) |   |   |
| Vouchers left for later runs |   |   |

## chart\_and\_cost\_centers.xlsx

[Open the file](inputs/chart_and_cost_centers.xlsx) · Excel workbook, 8 KB

**Sheet: GL Accounts**

| Chart of Accounts – Non-Merchandise AP extract |   |   |
|---|---|---|
| GL Account | Account Name | Use Note |
| 1410 | Prepaid Expenses | Carries the cost center of the department that will use the service |
| 1580 | Equipment &amp; Improvements in Process | CAP project number required on every line |
| 2010 | Accounts Payable – Trade | System posts. Do not key |
| 2230 | Use Tax Payable – Virginia | Cost center 000. Accruals key as a credit |
| 4950 | Cardboard &amp; Salvage Income | OCC and plastic film rebates, including rebates netted on hauler invoices. By store |
| 6110 | Store Supplies – Front End | Register paper, carryout and produce bags |
| 6120 | Store Supplies – Fresh Packaging | Trays, film, deli and bakery containers |
| 6130 | Cleaning &amp; Sanitation Supplies | Chemicals, liners, gloves, floor pads |
| 6210 | R&amp;M – Refrigeration | Parts and labor, cases, walk-ins and racks |
| 6220 | R&amp;M – Building &amp; HVAC | Includes doors, locks, plumbing, electrical |
| 6230 | R&amp;M – Store Equipment | Scales, slicers, balers, registers |
| 6240 | Grounds, Parking Lot &amp; Snow | Mowing, striping, patching, plowing |
| 6250 | Pest Control |   |
| 6310 | Waste &amp; Recycling Hauling | Compactor, roll-off, tonnage. Rebates go to 4950 |
| 6320 | Electricity |   |
| 6330 | Natural Gas |   |
| 6340 | Water &amp; Sewer |   |
| 6410 | Uniform, Linen &amp; Mat Rental | All rental items on the linen invoice, mats included |
| 6510 | Telecom &amp; Data | Enterprise circuits all to cost center 920, not by store |
| 6520 | Software Subscription &amp; Maintenance |   |
| 6610 | Small Equipment &amp; Carts | Units under \$2,500 |
| 6710 | Alarm &amp; Guard Service |   |
| 6720 | Armored Car Service | By store |
| 6810 | Signage &amp; Printing | Shelf tags, banners, point-of-sale |
| 6820 | Media &amp; Circulars | Cost center 940 |
| 6920 | Office Supplies &amp; Postage |   |

**Sheet: Cost Centers**

| Cost Centers – Districts 1 &amp; 2 and HQ Departments |   |   |   |   |   |
|---|---|---|---|---|---|
| Cost Center | Name | Street | City | Zip | District |
| 104 | Brambleton | 3870 Brambleton Ave SW | Roanoke | 24018 | 1 |
| 106 | Hershberger | 1525 Hershberger Rd NW | Roanoke | 24012 | 1 |
| 109 | Williamson Road | 4820 Williamson Rd NW | Roanoke | 24012 | 1 |
| 112 | Orange Avenue | 2240 Orange Ave NE | Roanoke | 24012 | 1 |
| 114 | West Main Salem | 1390 W Main St | Salem | 24153 | 1 |
| 115 | Electric Road | 1940 Electric Rd | Salem | 24153 | 1 |
| 118 | Vinton | 915 Washington Ave | Vinton | 24179 | 1 |
| 119 | Franklin Road | 3210 Franklin Rd SW | Roanoke | 24014 | 1 |
| 121 | Daleville | 1475 Roanoke Rd | Daleville | 24083 | 1 |
| 122 | Grandin | 1718 Grandin Rd SW | Roanoke | 24015 | 1 |
| 123 | Rocky Mount | 460 Tanyard Rd | Rocky Mount | 24151 | 1 |
| 126 | North Franklin | 2105 N Franklin St | Christiansburg | 24073 | 2 |
| 127 | South Main | 1480 S Main St | Blacksburg | 24060 | 2 |
| 129 | Radford | 1015 Tyler Ave | Radford | 24141 | 2 |
| 131 | Pulaski | 980 Bob White Blvd | Pulaski | 24301 | 2 |
| 133 | Peppers Ferry | 2780 Peppers Ferry Rd NW | Christiansburg | 24073 | 2 |
| 134 | Timberlake | 8120 Timberlake Rd | Lynchburg | 24502 | 2 |
| 136 | Boonsboro | 4630 Boonsboro Rd | Lynchburg | 24503 | 2 |
| 138 | Wards Road | 3345 Wards Rd | Lynchburg | 24502 | 2 |
| 139 | Bedford | 1210 Burks Hill Rd | Bedford | 24523 | 2 |
| 141 | Altavista | 1305 Main St | Altavista | 24517 | 2 |
| 144 | Moneta | 13120 Booker T Washington Hwy | Moneta | 24121 | 2 |
| 000 | Balance sheet (no cost center) |   |   |   | HQ |
| 910 | Facilities &amp; Maintenance |   |   |   | HQ |
| 920 | Information Technology |   |   |   | HQ |
| 930 | Store Operations Admin |   |   |   | HQ |
| 940 | Marketing &amp; Advertising |   |   |   | HQ |
| 950 | Salem Distribution Center |   |   |   | HQ |
| 960 | Finance &amp; Accounting |   |   |   | HQ |

## invoice\_packet\_042026.pdf

[Open the file](inputs/invoice_packet_042026.pdf) · PDF, 1.5 MB

```
--- page 1 of 26 ---
S
Shenandoah Paper & Packaging Co.
P.O. Box 4417
Harrisonburg, VA 22803
(540) 555-0142
INVOICE
Invoice No:
SP-417655
Date:
04/13/2026
Your PO:
4500718114
Terms:
1% 10, Net 30
BILL TO
Tinker Creek Food Stores, Inc.
Accounts Payable – Non-Merchandise
P.O. Box 12640
Roanoke, VA 24027
SHIP TO
Tinker Creek #126 – North Franklin
2105 N Franklin St
Christiansburg, VA 24073
Description
Qty
UOM
Unit price
Amount
T-shirt carryout bag 1/6 HDPE, 1000/cs – Str 126
40
CS
28.90
1,156.00
T-shirt carryout bag 1/6 HDPE, 1000/cs – Str 129
30
CS
28.90
867.00
Thermal receipt paper 3-1/8 x 230, 50 rl/cs – Str 126
14
CS
64.80
907.20
Subtotal
2,930.20
VA sales tax 5.3%
48.08
TOTAL DUE
2,978.28
Freight prepaid and allowed. Claims for shortage within 10 days.
Remit to: Shenandoah Paper & Packaging Co., P.O. Box 4417, Harrisonburg, VA 22803
Page 1 of 1
RECEIVED – A/P
APR 14 2026

--- page 2 of 26 ---
S
Star City Uniform & Linen Service
P.O. Box 6022
Roanoke, VA 24017
(540) 555-0107
INVOICE
Invoice No:
1172046
Date:
03/31/2026
Period:
March 2026
Terms:
Net 10th Prox
BILL TO
Tinker Creek Food Stores, Inc.
Accounts Payable – Non-Merchandise
P.O. Box 12640
Roanoke, VA 24027
SERVICE AT
Multiple stores, see detail
Description
Qty
UOM
Unit price
Amount
Store 104 – uniforms, aprons & towels
4
WK
118.60
474.40
Store 104 – floor mats
4
WK
34.00
136.00
Store 106 – uniforms, aprons & towels
4
WK
102.40
409.60
Store 106 – floor mats
4
WK
34.00
136.00
Store 109 – uniforms, aprons & towels
4
WK
126.15
504.60
Store 109 – floor mats
4
WK
42.50
170.00
Store 114 – uniforms, aprons & towels
4
WK
109.25
437.00
Store 114 – floor mats
4
WK
34.00
136.00
Store 119 – uniforms, aprons & towels
4
WK
96.90
387.60
Store 119 – floor mats
4
WK
25.50
102.00
Subtotal
2,893.20
VA sales tax 5.3%
153.34
TOTAL DUE
3,046.54
Four deliveries in March: 3/4, 3/11, 3/18, 3/25.
Remit to: Star City Uniform & Linen Service, P.O. Box 6022, Roanoke, VA 24017
Page 1 of 1
RECEIVED – A/P
APR 13 2026

--- page 3 of 26 ---
Appalachian Refrigeration Services, Inc.
INVOICE
2716 Shenandoah Ave NW  |  Roanoke, VA 24017  |  (540) 555-0118
Invoice No:
AR-26-1187
Date:
04/09/2026
Your PO:
4500718046
Terms:
Net 15
BILL TO
Tinker Creek Food Stores, Inc.
Accounts Payable – Non-Merchandise
P.O. Box 12640
Roanoke, VA 24027
SHIP TO
Tinker Creek #112 – Orange Avenue
2240 Orange Ave NE
Roanoke, VA 24012
Description
Qty
UOM
Unit price
Amount
Semi-hermetic compressor, 10 HP, med temp rack B
1
EA
3,862.00
3,862.00
Refrigerant R-448A
48
LB
21.50
1,032.00
Labor – remove/replace compressor, evacuate, charge, start up
22
HR
118.00
2,596.00
Subtotal
7,490.00
VA sales tax 5.3%
396.97
TOTAL DUE
7,886.97
Work ticket 26-4418, completed 04/08/2026. 1 year warranty on compressor.
Remit to: Appalachian Refrigeration Services, Inc., 2716 Shenandoah Ave NW, Roanoke, VA 24017
Page 1 of 1
RECEIVED – A/P
APR 13 2026

--- page 4 of 26 ---
Blue Ridge Electric & Power Co.
Commercial service bill
Customer service (800) 555-0134
Account number
021-774-9083
Bill date
04/07/2026
Payment due
04/27/2026
Service address
4820 Williamson Rd NW, Roanoke, VA 24012
Customer
Tinker Creek Food Stores, Inc. #109
Meter readings
Meter
Read dates
Days
Previous
Current
Mult
kWh
E40718826
03/06 – 04/06
31
48,812
49,733
120
110,520
Current charges
Basic customer charge
127.50
Distribution energy, 110,520 kWh @ 0.01482
1,637.91
Generation energy, 110,520 kWh @ 0.05316
5,875.24
Demand, 214 kW @ 11.94
2,555.16
State and local consumption tax
161.90
Fuel factor rider
1,128.66
Total current charges
11,486.37
Account summary
Previous balance
11,204.18
Payments received through 04/07/2026
(11,204.18)
Balance forward
0.00
Current charges
11,486.37
Total amount due
11,486.37
Detach and return with payment
Blue Ridge Electric & Power Co.
P.O. Box 70311
Roanoke, VA 24008
Account 021-774-9083
Due 04/27/2026
Amount due  $11,486.37
RECEIVED – A/P
APR 13 2026

--- page 5 of 26 ---
Blue Ridge Cart & Fixture Co.
P.O. Box 890  •  Waynesboro, VA 22980  •  (540) 555-0176
INVOICE
Invoice No:
60418
Date:
04/06/2026
Your PO:
4500717670
Terms:
Net 20
BILL TO
Tinker Creek Food Stores, Inc.
Accounts Payable – Non-Merchandise
P.O. Box 12640
Roanoke, VA 24027
SHIP TO
Tinker Creek #121 – Daleville
1475 Roanoke Rd
Daleville, VA 24083
Description
Qty
UOM
Unit price
Amount
Shopping cart, 180 L, wire, green handle
75
EA
156.00
11,700.00
Child seat strap kit
75
EA
4.10
307.50
Subtotal
12,007.50
Freight
412.00
VA sales tax 5.3%
636.40
TOTAL DUE
13,055.90
Shipped 04/07 via common carrier, pro 771-40218. Freight prepaid and added.
Remit to: Blue Ridge Cart & Fixture Co., P.O. Box 890, Waynesboro, VA 22980
Page 1 of 1
RECEIVED – A/P
APR 13 2026

--- page 6 of 26 ---
C
Commonwealth Pest Management, Inc.
P.O. Box 5115
Salem, VA 24153
(540) 555-0181
INVOICE
Invoice No:
CPM-88214
Date:
03/13/2026
Period:
March 2026
Terms:
Net 30
Reprint:
04/13/2026
BILL TO
Tinker Creek Food Stores, Inc.
Accounts Payable – Non-Merchandise
P.O. Box 12640
Roanoke, VA 24027
SERVICE AT
Multiple stores, see detail
Description
Qty
UOM
Unit price
Amount
Monthly service – Store 104
1
MO
62.00
62.00
Monthly service – Store 106
1
MO
62.00
62.00
Monthly service – Store 109
1
MO
62.00
62.00
Monthly service – Store 112
1
MO
62.00
62.00
Monthly service – Store 114
1
MO
62.00
62.00
Monthly service – Store 115
1
MO
62.00
62.00
Monthly service – Store 118
1
MO
62.00
62.00
Monthly service – Store 119
1
MO
62.00
62.00
Subtotal
496.00
TOTAL DUE
496.00
License # on file. Service tickets left at each store.
Remit to: Commonwealth Pest Management, Inc., P.O. Box 5115, Salem, VA 24153
Page 1 of 1
PAST DUE – 2ND NOTICE
RECEIVED – A/P
APR 14 2026

--- page 7 of 26 ---
Highland Janitorial Supply, Inc.
1833 Campbell Ave SE
Roanoke, VA 24013
(540) 555-0163
INVOICE
Invoice No:
HJ-55310
Date:
03/25/2026
Your PO:
4500717647
Terms:
Net 30
BILL TO
Tinker Creek Food Stores, Inc.
Accounts Payable – Non-Merchandise
P.O. Box 12640
Roanoke, VA 24027
SHIP TO
Tinker Creek #109 – Williamson Road
4820 Williamson Rd NW
Roanoke, VA 24012
Description
Qty
UOM
Unit price
Amount
Food-contact sanitizer RTU, 32 oz spray
180
EA
4.20
756.00
Floor finish, high solids, 5 gal pail
6
EA
89.30
535.80
Can liner 40 x 46, 1.5 mil, 100/cs
30
CS
27.65
829.50
Nitrile glove, blue, L, 10 bx/cs – Str 106
20
CS
71.50
1,430.00
Subtotal
3,551.30
VA sales tax 5.3%
188.22
TOTAL DUE
3,739.52
Delivered our truck 3/24 and 3/25.
Remit to: Highland Janitorial Supply, Inc., 1833 Campbell Ave SE, Roanoke, VA 24013
Page 1 of 1
RECEIVED – A/P
APR 14 2026

--- page 8 of 26 ---


--- page 9 of 26 ---
Piedmont Scale & Food Equipment Co.
INVOICE
4105 Burlington Rd  |  Greensboro, NC 27405  |  (336) 555-0129
Invoice No:
PS-90577
Date:
04/10/2026
Your PO:
4500717774
Terms:
2% 15, Net 45
BILL TO
Tinker Creek Food Stores, Inc.
Accounts Payable – Non-Merchandise
P.O. Box 12640
Roanoke, VA 24027
SHIP TO
Tinker Creek #126 – North Franklin
2105 N Franklin St
Christiansburg, VA 24073
Description
Qty
UOM
Unit price
Amount
Automatic deli slicer, 13 in blade, NSF – Str 126, s/n 2608-1174
1
EA
4,385.00
4,385.00
Automatic deli slicer, 13 in blade, NSF – Str 133, s/n 2608-1181
1
EA
4,385.00
4,385.00
Subtotal
8,770.00
Freight
240.00
TOTAL DUE
9,010.00
Shipped from Greensboro, NC. Certificates of NSF listing enclosed. Not registered to collect VA tax.
Remit to: Piedmont Scale & Food Equipment Co., 4105 Burlington Rd, Greensboro, NC 27405
Page 1 of 1
RECEIVED – A/P
APR 14 2026

--- page 10 of 26 ---
R
Ridgeline Communications, LLC
P.O. Box 1180
Lynchburg, VA 24505
(434) 555-0123
INVOICE
Invoice No:
RC-2604-00918
Date:
04/01/2026
Period:
April 2026
Terms:
Net 25
BILL TO
Tinker Creek Food Stores, Inc.
Accounts Payable – Non-Merchandise
P.O. Box 12640
Roanoke, VA 24027
SERVICE TO
Information Technology
Tinker Creek support center
Description
Qty
UOM
Unit price
Amount
SD-WAN circuit, 100M, 22 store sites
22
EA
165.00
3,630.00
Regulatory recovery & telecom taxes
1
EA
334.20
334.20
Subtotal
3,964.20
TOTAL DUE
3,964.20
Autopay is not enabled on this account.
Remit to: Ridgeline Communications, LLC, P.O. Box 1180, Lynchburg, VA 24505
Page 1 of 1
RECEIVED – A/P
APR 13 2026

--- page 11 of 26 ---
S
Shenandoah Paper & Packaging Co.
P.O. Box 4417
Harrisonburg, VA 22803
(540) 555-0142
CREDIT MEMO
Credit No:
CM-20918
Date:
04/09/2026
Your PO:
4500717615
Orig. invoice:
SP-416904
BILL TO
Tinker Creek Food Stores, Inc.
Accounts Payable – Non-Merchandise
P.O. Box 12640
Roanoke, VA 24027
SHIP TO
Tinker Creek #119 – Franklin Road
3210 Franklin Rd SW
Roanoke, VA 24014
Description
Qty
UOM
Unit price
Amount
Thermal receipt paper 3-1/8 x 230, 50 rl/cs – water damaged, RMA
-2
CS
64.80
(129.60)
7716
Subtotal
(129.60)
VA sales tax 5.3%
(6.87)
TOTAL CREDIT
(136.47)
Credit will be applied to your account.
Page 1 of 1
RECEIVED – A/P
APR 14 2026

--- page 12 of 26 ---
Highland Janitorial Supply, Inc.
1833 Campbell Ave SE
Roanoke, VA 24013
(540) 555-0163
STATEMENT
Statement date:
04/10/2026
Customer:
TINKER01
Terms:
Net 30
BILL TO
Tinker Creek Food Stores, Inc.
Accounts Payable – Non-Merchandise
P.O. Box 12640
Roanoke, VA 24027
Date
Reference
Type
Charges
Payments
Balance
03/25/2026
HJ-55310
Invoice
3,739.52
3,739.52
04/03/2026
HJ-55402
Invoice
1,388.59
5,128.11
Current
5,128.11
31-60
0.00
61-90
0.00
Over 90
0.00
Total
5,128.11
This is a statement of open items. Please pay from invoices.
RECEIVED – A/P
APR 14 2026

--- page 13 of 26 ---
F
Franklin County Mechanical, Inc.
785 Pell Ave
Rocky Mount, VA 24151
(540) 555-0114
INVOICE
Invoice No:
FCM-4471
Date:
03/27/2026
Your PO:
4500717254
Terms:
Net 30
BILL TO
Tinker Creek Food Stores, Inc.
Accounts Payable – Non-Merchandise
P.O. Box 12640
Roanoke, VA 24027
SHIP TO
Tinker Creek #123 – Rocky Mount
460 Tanyard Rd
Rocky Mount, VA 24151
Description
Qty
UOM
Unit price
Amount
Furnish rooftop unit, 10 ton gas/electric, w/ curb adapter (RTU-3)
1
EA
11,980.00
11,980.00
Crane, set, connect, start-up and haul off old unit
1
LS
4,500.00
4,500.00
Subtotal
16,480.00
TOTAL DUE
16,480.00
Job completed 3/26/2026. Start-up sheet left with store. Our price includes all materials and taxes.
Remit to: Franklin County Mechanical, Inc., 785 Pell Ave, Rocky Mount, VA 24151
Page 1 of 1
RECEIVED – A/P
APR 14 2026

--- page 14 of 26 ---


--- page 15 of 26 ---
S
Shenandoah Paper & Packaging Co.
P.O. Box 4417
Harrisonburg, VA 22803
(540) 555-0142
INVOICE
Invoice No:
SP-417732
Date:
04/14/2026
Your PO:
4500718155
Terms:
1% 10, Net 30
BILL TO
Tinker Creek Food Stores, Inc.
Accounts Payable – Non-Merchandise
P.O. Box 12640
Roanoke, VA 24027
SHIP TO
Tinker Creek #104 – Brambleton
3870 Brambleton Ave SW
Roanoke, VA 24018
Description
Qty
UOM
Unit price
Amount
Thermal receipt paper 3-1/8 x 230, 50 rl/cs – Str 104
12
CS
64.80
777.60
Thermal receipt paper 3-1/8 x 230, 50 rl/cs – Str 112
10
CS
64.80
648.00
Produce roll bag 11 x 17, 4 rl/cs – Str 104
24
CS
41.25
990.00
Produce roll bag 11 x 17, 4 rl/cs – Str 112
20
CS
41.25
825.00
Subtotal
3,240.60
VA sales tax 5.3%
75.56
TOTAL DUE
3,316.16
Freight prepaid and allowed. Produce bags billed as exempt packaging.
Remit to: Shenandoah Paper & Packaging Co., P.O. Box 4417, Harrisonburg, VA 22803
Page 1 of 1
RECEIVED – A/P
APR 15 2026

--- page 16 of 26 ---


--- page 17 of 26 ---
Mid-Atlantic Food Packaging, Inc.
INVOICE
2900 Deepwater Terminal Rd  |  Richmond, VA 23234  |  (804) 555-0197
Invoice No:
MA-771045
Date:
04/08/2026
Your PO:
4500718005
Terms:
2% 10, Net 30
BILL TO
Tinker Creek Food Stores, Inc.
Accounts Payable – Non-Merchandise
P.O. Box 12640
Roanoke, VA 24027
SHIP TO
Tinker Creek #136 – Boonsboro
4630 Boonsboro Rd
Lynchburg, VA 24503
Description
Qty
UOM
Unit price
Amount
Foam tray 2S white, 500/cs – Str 136
18
CS
22.85
411.30
PVC meat film 18 in x 5000 ft – Str 136
8
RL
31.40
251.20
Hinged deli container 16 oz, 200/cs – Str 136
12
CS
36.75
441.00
Foam tray 2S white, 500/cs – Str 138
24
CS
22.85
548.40
PVC meat film 18 in x 5000 ft – Str 138
10
RL
31.40
314.00
Subtotal
1,965.90
TOTAL DUE
1,965.90
Meat and deli packaging for resale use. Freight allowed.
Remit to: Mid-Atlantic Food Packaging, Inc., 2900 Deepwater Terminal Rd, Richmond, VA 23234
Page 1 of 1
RECEIVED – A/P
APR 14 2026

--- page 18 of 26 ---


--- page 19 of 26 ---
Dominion Label & Sign Works, Inc.
INVOICE
1402 Kemper St  |  Lynchburg, VA 24501  |  (434) 555-0148
Invoice No:
DL-30962
Date:
04/07/2026
Your PO:
4500717484
Terms:
Net 15
BILL TO
Tinker Creek Food Stores, Inc.
Accounts Payable – Non-Merchandise
P.O. Box 12640
Roanoke, VA 24027
SHIP TO
Tinker Creek #138 – Wards Road
3345 Wards Rd
Lynchburg, VA 24502
Description
Qty
UOM
Unit price
Amount
Shelf tag stock, 10-up laser, 1000 sh/cs – Str 138
16
CS
38.40
614.40
Window banner 36 x 72, Spring Fresh – Str 138
8
EA
64.00
512.00
Shelf tag stock, 10-up laser, 1000 sh/cs – Str 139
14
CS
38.40
537.60
Subtotal
1,664.00
Freight
86.50
VA sales tax 5.3%
88.19
TOTAL DUE
1,838.69
Tag stock and balance of banner order.
Remit to: Dominion Label & Sign Works, Inc., 1402 Kemper St, Lynchburg, VA 24501
Page 1 of 1
RECEIVED – A/P
APR 15 2026

--- page 20 of 26 ---
Appalachian Refrigeration Services, Inc.
INVOICE
2716 Shenandoah Ave NW  |  Roanoke, VA 24017  |  (540) 555-0118
Invoice No:
AR-26-1203
Date:
04/13/2026
Terms:
Net 15
BILL TO
Tinker Creek Food Stores, Inc.
Accounts Payable – Non-Merchandise
P.O. Box 12640
Roanoke, VA 24027
SERVICE AT
Tinker Creek #118 – Vinton
915 Washington Ave
Vinton, VA 24179
Description
Qty
UOM
Unit price
Amount
Labor, after hours, Sat 4/11 – dairy case down, Store 118
5.5
HR
164.00
902.00
Trip charge
1
EA
95.00
95.00
Contactor, 3 pole, and TXV
1
LOT
388.40
388.40
Subtotal
1,385.40
VA sales tax 5.3%
20.59
TOTAL DUE
1,405.99
Work ticket 26-4431. Tech: R. Akers. Tax on parts only.
Remit to: Appalachian Refrigeration Services, Inc., 2716 Shenandoah Ave NW, Roanoke, VA 24017
Page 1 of 1
RECEIVED – A/P
APR 15 2026

--- page 21 of 26 ---
Southwest Virginia Gas Co.
Commercial service bill
Customer service (800) 555-0171
Account number
4407-1182-6
Bill date
04/08/2026
Payment due
04/28/2026
Service address
1390 W Main St, Salem, VA 24153
Customer
Tinker Creek Food Stores, Inc. #114
Meter readings
Meter
Read dates
Days
Previous
Current
Mult
Therms
G118204
03/11 – 04/06
26
21,406
23,711
1.034
2,383
Current charges
Customer charge
68.00
Distribution, 2,383 therms @ 0.3140
748.26
Gas supply, 2,383 therms @ 0.7725
1,840.87
State consumption tax
32.70
SAVE infrastructure rider
75.08
Total current charges
2,764.91
Account summary
Previous balance
3,118.42
Payments received through 04/08/2026
0.00
Balance forward
3,118.42
Current charges
2,764.91
Total amount due
5,883.33
Detach and return with payment
Southwest Virginia Gas Co.
P.O. Box 70640
Roanoke, VA 24008
Account 4407-1182-6
Due 04/28/2026
Amount due  $5,883.33
RECEIVED – A/P
APR 14 2026

--- page 22 of 26 ---
Shelfline Systems LLC
900 Perimeter Park Dr, Ste 410  •  Morrisville, NC 27560  •  (919) 555-0186
INVOICE
Invoice No:
SLS-2026-0448
Date:
04/01/2026
Your PO:
4500717815
Terms:
Net 30
BILL TO
Tinker Creek Food Stores, Inc.
Accounts Payable – Non-Merchandise
P.O. Box 12640
Roanoke, VA 24027
SERVICE TO
Information Technology
Tinker Creek support center
Description
Qty
UOM
Unit price
Amount
Planogram Cloud, 22 store licenses, annual subscription, term 5/1/2026 –
1
YR
11,400.00
11,400.00
4/30/2027
Subtotal
11,400.00
TOTAL DUE
11,400.00
Renewal of subscription 2025-0419. Electronic delivery, no tangible media.
Remit to: Shelfline Systems LLC, 900 Perimeter Park Dr, Ste 410, Morrisville, NC 27560
Page 1 of 1
RECEIVED – A/P
APR 14 2026

--- page 23 of 26 ---


--- page 24 of 26 ---
Highland Janitorial Supply, Inc.
1833 Campbell Ave SE
Roanoke, VA 24013
(540) 555-0163
INVOICE
Invoice No:
HJ-55402
Date:
04/03/2026
Your PO:
4500717919
Terms:
Net 30
BILL TO
Tinker Creek Food Stores, Inc.
Accounts Payable – Non-Merchandise
P.O. Box 12640
Roanoke, VA 24027
SHIP TO
Tinker Creek #134 – Timberlake
8120 Timberlake Rd
Lynchburg, VA 24502
Description
Qty
UOM
Unit price
Amount
Auto scrubber battery, 12V AGM 140Ah
2
EA
318.00
636.00
Floor pad, 20 in, red buff, 5/cs
12
CS
24.60
295.20
Neutral floor cleaner, 4 x 1 gal
10
CS
38.75
387.50
Subtotal
1,318.70
VA sales tax 5.3%
69.89
TOTAL DUE
1,388.59
Ships direct from manufacturer.
Remit to: Highland Janitorial Supply, Inc., 1833 Campbell Ave SE, Roanoke, VA 24013
Page 1 of 1
RECEIVED – A/P
APR 15 2026

--- page 25 of 26 ---
C
Commonwealth Pest Management, Inc.
P.O. Box 5115
Salem, VA 24153
(540) 555-0181
INVOICE
Invoice No:
CPM-89027
Date:
04/13/2026
Period:
April 2026
Terms:
Net 30
BILL TO
Tinker Creek Food Stores, Inc.
Accounts Payable – Non-Merchandise
P.O. Box 12640
Roanoke, VA 24027
SERVICE AT
Multiple stores, see detail
Description
Qty
UOM
Unit price
Amount
Monthly service – Store 104
1
MO
62.00
62.00
Monthly service – Store 106
1
MO
62.00
62.00
Monthly service – Store 109
1
MO
62.00
62.00
Monthly service – Store 112
1
MO
62.00
62.00
Monthly service – Store 114
1
MO
62.00
62.00
Monthly service – Store 115
1
MO
62.00
62.00
Monthly service – Store 118
1
MO
62.00
62.00
Monthly service – Store 119
1
MO
62.00
62.00
Rodent exclusion, receiving dock, 4/9 – Store 123
1
EA
145.00
145.00
Subtotal
641.00
TOTAL DUE
641.00
License # on file. Service tickets left at each store.
Remit to: Commonwealth Pest Management, Inc., P.O. Box 5115, Salem, VA 24153
Page 1 of 1
RECEIVED – A/P
APR 16 2026

--- page 26 of 26 ---
Piedmont Scale & Food Equipment Co.
INVOICE
4105 Burlington Rd  |  Greensboro, NC 27405  |  (336) 555-0129
Invoice No:
PS-90641
Date:
04/16/2026
Your PO:
4500716493
Terms:
2% 15, Net 45
BILL TO
Tinker Creek Food Stores, Inc.
Accounts Payable – Non-Merchandise
P.O. Box 12640
Roanoke, VA 24027
SERVICE AT
Multiple stores, see detail
Description
Qty
UOM
Unit price
Amount
Q2 scale calibration & seal, Store 104
1
EA
285.00
285.00
Q2 scale calibration & seal, Store 106
1
EA
285.00
285.00
Q2 scale calibration & seal, Store 109
1
EA
285.00
285.00
Q2 scale calibration & seal, Store 112
1
EA
285.00
285.00
Q2 scale calibration & seal, Store 114
1
EA
285.00
285.00
Q2 scale calibration & seal, Store 118
1
EA
285.00
285.00
Subtotal
1,710.00
TOTAL DUE
1,710.00
Seals and test reports left at each store. Visits 4/14 and 4/15.
Remit to: Piedmont Scale & Food Equipment Co., 4105 Burlington Rd, Greensboro, NC 27405
Page 1 of 1
RECEIVED – A/P
APR 17 2026
```

## nonPO\_approval\_log.csv

[Open the file](inputs/nonPO_approval_log.csv) · CSV table, 6 KB

| Workflow ID | Submitted | Vendor No | Vendor Name | Invoice No | Invoice Amt | Cost Center | Approver | Approver Title | Action | Action Date | Comment |
|---|---|---|---|---|---|---|---|---|---|---|---|
| WF-88310 | 03/02/2026 | 102330 | Alleghany Alarm &amp; Monitoring, Inc. | AAM220517 | 453.02 | 114 | William Padilla | Director, Facilities &amp; Maintenance | APPROVED | 03/03/2026 |   |
| WF-88314 | 03/03/2026 | 102194 | Hanging Rock Plumbing LLC | INV-6690 | 540.09 | 115 | Wanda Rivera | District Manager, Dist 1 | APPROVED | 03/04/2026 |   |
| WF-88318 | 03/03/2026 | 102365 | Botetourt Electric Contractors, Inc. | 26-192 | 2647.53 | 119 | William Padilla | Director, Facilities &amp; Maintenance | APPROVED | 03/04/2026 |   |
| WF-88322 | 03/03/2026 | 102640 | Catawba Valley Glass &amp; Mirror | 7792 | 724.09 | 104 | Wanda Rivera | District Manager, Dist 1 | APPROVED | 03/04/2026 |   |
| WF-88326 | 03/04/2026 | 102790 | Peaks Landscape Management LLC | PLM-984 | 857.04 | 126 | Harold Montgomery | District Manager, Dist 2 | APPROVED | 03/05/2026 |   |
| WF-88330 | 03/05/2026 | 102490 | Cloverdale Pallet &amp; Crate Co. | 14466 | 314.51 | 118 | William Padilla | Director, Facilities &amp; Maintenance | APPROVED | 03/06/2026 |   |
| WF-88334 | 03/09/2026 | 102790 | Peaks Landscape Management LLC | PLM-1001 | 538.66 | 131 | Harold Montgomery | District Manager, Dist 2 | APPROVED | 03/10/2026 |   |
| WF-88338 | 03/10/2026 | 102330 | Alleghany Alarm &amp; Monitoring, Inc. | AAM220539 | 600.78 | 114 | William Padilla | Director, Facilities &amp; Maintenance | APPROVED | 03/11/2026 |   |
| WF-88342 | 03/12/2026 | 102365 | Botetourt Electric Contractors, Inc. | 26-208 | 281.41 | 112 | William Padilla | Director, Facilities &amp; Maintenance | APPROVED | 03/13/2026 |   |
| WF-88346 | 03/12/2026 | 102490 | Cloverdale Pallet &amp; Crate Co. | 14492 | 932.99 | 109 | William Padilla | Director, Facilities &amp; Maintenance | APPROVED | 03/13/2026 |   |
| WF-88350 | 03/12/2026 | 103071 | New River Lawn &amp; Snow LLC | 1040 | 1480.00 | Multi | Harold Montgomery | District Manager, Dist 2 | APPROVED | 03/13/2026 | Feb plowing |
| WF-88354 | 03/13/2026 | 102640 | Catawba Valley Glass &amp; Mirror | 7812 | 578.05 | 114 | Wanda Rivera | District Manager, Dist 1 | APPROVED | 03/16/2026 |   |
| WF-88358 | 03/13/2026 | 102790 | Peaks Landscape Management LLC | PLM-1029 | 646.20 | 127 | Harold Montgomery | District Manager, Dist 2 | APPROVED | 03/16/2026 |   |
| WF-88362 | 03/16/2026 | 102330 | Alleghany Alarm &amp; Monitoring, Inc. | AAM220561 | 330.55 | 112 | William Padilla | Director, Facilities &amp; Maintenance | APPROVED | 03/17/2026 |   |
| WF-88366 | 03/17/2026 | 102194 | Hanging Rock Plumbing LLC | INV-6702 | 806.07 | 104 | Wanda Rivera | District Manager, Dist 1 | APPROVED | 03/18/2026 |   |
| WF-88370 | 03/17/2026 | 103102 | Commonwealth Pest Management, Inc. | CPM88214 | 496.00 | Multi | Wanda Rivera | District Manager, Dist 1 | APPROVED | 03/18/2026 |   |
| WF-88374 | 03/18/2026 | 102365 | Botetourt Electric Contractors, Inc. | 26-216 | 2550.39 | 115 | William Padilla | Director, Facilities &amp; Maintenance | APPROVED | 03/19/2026 |   |
| WF-88378 | 03/19/2026 | 102490 | Cloverdale Pallet &amp; Crate Co. | 14510 | 337.71 | 104 | William Padilla | Director, Facilities &amp; Maintenance | APPROVED | 03/20/2026 |   |
| WF-88382 | 03/24/2026 | 102330 | Alleghany Alarm &amp; Monitoring, Inc. | AAM220575 | 226.18 | 121 | William Padilla | Director, Facilities &amp; Maintenance | APPROVED | 03/25/2026 |   |
| WF-88386 | 03/25/2026 | 102490 | Cloverdale Pallet &amp; Crate Co. | 14523 | 662.13 | 119 | William Padilla | Director, Facilities &amp; Maintenance | APPROVED | 03/26/2026 |   |
| WF-88390 | 03/26/2026 | 102194 | Hanging Rock Plumbing LLC | INV-6728 | 721.64 | 119 | Wanda Rivera | District Manager, Dist 1 | APPROVED | 03/27/2026 |   |
| WF-88394 | 03/26/2026 | 102330 | Alleghany Alarm &amp; Monitoring, Inc. | AAM220579 | 136.43 | 123 | William Padilla | Director, Facilities &amp; Maintenance | APPROVED | 03/27/2026 |   |
| WF-88398 | 03/26/2026 | 102640 | Catawba Valley Glass &amp; Mirror | 7829 | 710.03 | 109 | Wanda Rivera | District Manager, Dist 1 | APPROVED | 03/27/2026 |   |
| WF-88402 | 03/27/2026 | 102365 | Botetourt Electric Contractors, Inc. | 26-239 | 2418.80 | 112 | William Padilla | Director, Facilities &amp; Maintenance | APPROVED | 03/30/2026 |   |
| WF-88406 | 03/30/2026 | 102790 | Peaks Landscape Management LLC | PLM-1044 | 971.36 | 126 | Harold Montgomery | District Manager, Dist 2 | APPROVED | 03/31/2026 |   |
| WF-88410 | 03/31/2026 | 102490 | Cloverdale Pallet &amp; Crate Co. | 14536 | 510.57 | 112 | William Padilla | Director, Facilities &amp; Maintenance | APPROVED | 04/01/2026 |   |
| WF-88414 | 04/02/2026 | 102194 | Hanging Rock Plumbing LLC | INV-6751 | 320.96 | 119 | Wanda Rivera | District Manager, Dist 1 | APPROVED | 04/03/2026 |   |
| WF-88418 | 04/02/2026 | 102365 | Botetourt Electric Contractors, Inc. | 26-259 | 1134.35 | 114 | William Padilla | Director, Facilities &amp; Maintenance | APPROVED | 04/03/2026 |   |
| WF-88422 | 04/02/2026 | 102411 | Appalachian Refrigeration Services, Inc. | AR-26-1160 | 684.10 | 106 | Wanda Rivera | District Manager, Dist 1 | APPROVED | 04/03/2026 | Ice machine |
| WF-88426 | 04/02/2026 | 102640 | Catawba Valley Glass &amp; Mirror | 7837 | 932.84 | 118 | Wanda Rivera | District Manager, Dist 1 | APPROVED | 04/03/2026 |   |
| WF-88430 | 04/13/2026 | 102834 | Star City Uniform &amp; Linen Service | 1172046 | 3046.54 | Multi | Wanda Rivera | District Manager, Dist 1 | APPROVED | 04/14/2026 | March rental, 5 stores |
| WF-88434 | 04/13/2026 | 102958 | Ridgeline Communications, LLC | RC-2604-00918 | 3964.20 | 920 | Samir Wallace | Manager, IT Infrastructure | APPROVED | 04/13/2026 | Contract rate, matches March |
| WF-88438 | 04/13/2026 | 103044 | Mountain View Paving &amp; Striping LLC | 2291 | 7850.00 | 126 | Harold Montgomery | District Manager, Dist 2 | APPROVED | 04/14/2026 | Work complete, looks good. Striping done 4/7 |
| WF-88442 | 04/13/2026 | 103138 | Sentinel Armored Services, Inc. | 448120 | 2583.24 | Multi | Wanda Rivera | District Manager, Dist 1 | APPROVED | 04/13/2026 | April |
| WF-88446 | 04/13/2026 | 103266 | Roanoke Lock &amp; Door Service | 3386 | 378.00 | 114 | Kenneth Ramirez | Store Manager, Str 114 | APPROVED | 04/14/2026 | Keys received |
| WF-88450 | 04/14/2026 | 102411 | Appalachian Refrigeration Services, Inc. | AR-26-1203 | 1405.99 | 118 | Wanda Rivera | District Manager, Dist 1 | APPROVED | 04/15/2026 | Emergency call Sat 4/11, dairy case down |
| WF-88454 | 04/14/2026 | 102877 | Valley Waste &amp; Recycling, Inc. | 0326-7719 | 7705.61 | Multi | William Padilla | Director, Facilities &amp; Maintenance | APPROVED | 04/15/2026 | Weights checked to tickets |
| WF-88458 | 04/14/2026 | 103071 | New River Lawn &amp; Snow LLC | 1048 | 2310.00 | Multi | Harold Montgomery | District Manager, Dist 2 | APPROVED | 04/15/2026 |   |
| WF-88462 | 04/16/2026 | 103102 | Commonwealth Pest Management, Inc. | CPM-89027 | 641.00 | Multi | Wanda Rivera | District Manager, Dist 1 | APPROVED | 04/16/2026 | Includes Rocky Mount dock work |

## open\_PO\_and\_receipts\_041726.xlsx

[Open the file](inputs/open_PO_and_receipts_041726.xlsx) · Excel workbook, 19 KB

**Sheet: PO Lines**

| Non-Merchandise Open PO Lines – Districts 1 &amp; 2 and HQ Departments |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Run 04/17/2026 17:42   Freight: PPA = prepaid &amp; allowed, ADD = prepay &amp; add, N/A = service   Qty Invoiced to Date excludes the 4/20 batch |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| PO No | PO Date | Vendor No | Vendor Name | Terms | Freight | Buyer | Line | Cost Center | Item | Description | UOM | Qty Ordered | Unit Price | Ext Amount | Taxable |
| 4500716493 | 2026-01-06 | 102673 | Piedmont Scale &amp; Food Equipment Co. | 2% 15, Net 45 | N/A | T. Overfelt | 1 | 104 | SVC | Scale calibration &amp; seal, Q1 visit (6 stores) | LS | 1 | 1710 | 1710 | N |
| 4500716493 | 2026-01-06 | 102673 | Piedmont Scale &amp; Food Equipment Co. | 2% 15, Net 45 | N/A | T. Overfelt | 2 | 104 | SVC | Scale calibration &amp; seal, Q2 visit, Store 104 | EA | 1 | 285 | 285 | N |
| 4500716493 | 2026-01-06 | 102673 | Piedmont Scale &amp; Food Equipment Co. | 2% 15, Net 45 | N/A | T. Overfelt | 3 | 106 | SVC | Scale calibration &amp; seal, Q2 visit, Store 106 | EA | 1 | 285 | 285 | N |
| 4500716493 | 2026-01-06 | 102673 | Piedmont Scale &amp; Food Equipment Co. | 2% 15, Net 45 | N/A | T. Overfelt | 4 | 109 | SVC | Scale calibration &amp; seal, Q2 visit, Store 109 | EA | 1 | 285 | 285 | N |
| 4500716493 | 2026-01-06 | 102673 | Piedmont Scale &amp; Food Equipment Co. | 2% 15, Net 45 | N/A | T. Overfelt | 5 | 112 | SVC | Scale calibration &amp; seal, Q2 visit, Store 112 | EA | 1 | 285 | 285 | N |
| 4500716493 | 2026-01-06 | 102673 | Piedmont Scale &amp; Food Equipment Co. | 2% 15, Net 45 | N/A | T. Overfelt | 6 | 114 | SVC | Scale calibration &amp; seal, Q2 visit, Store 114 | EA | 1 | 285 | 285 | N |
| 4500716493 | 2026-01-06 | 102673 | Piedmont Scale &amp; Food Equipment Co. | 2% 15, Net 45 | N/A | T. Overfelt | 7 | 118 | SVC | Scale calibration &amp; seal, Q2 visit, Store 118 | EA | 1 | 285 | 285 | N |
| 4500717254 | 2026-02-17 | 103203 | Franklin County Mechanical, Inc. | Net 30 | N/A | T. Overfelt | 1 | 123 | RTU-10T | Furnish rooftop unit RTU-3, 10 ton gas/elec | EA | 1 | 11980 | 11980 | N |
| 4500717254 | 2026-02-17 | 103203 | Franklin County Mechanical, Inc. | Net 30 | N/A | T. Overfelt | 2 | 123 | SVC | Crane, set, connect, start-up, haul off | LS | 1 | 4500 | 4500 | N |
| 4500717484 | 2026-03-02 | 103177 | Dominion Label &amp; Sign Works, Inc. | Net 15 | PPA | J. Mabry | 1 | 138 | TAG-10UP | Shelf tag stock, 10-up laser, 1000 sh/cs | CS | 16 | 38.4 | 614.4 | Y |
| 4500717484 | 2026-03-02 | 103177 | Dominion Label &amp; Sign Works, Inc. | Net 15 | PPA | J. Mabry | 2 | 138 | BNR-3672 | Window banner 36 x 72, Spring Fresh | EA | 12 | 64 | 768 | Y |
| 4500717484 | 2026-03-02 | 103177 | Dominion Label &amp; Sign Works, Inc. | Net 15 | PPA | J. Mabry | 3 | 139 | TAG-10UP | Shelf tag stock, 10-up laser, 1000 sh/cs | CS | 14 | 38.4 | 537.6 | Y |
| 4500717532 | 2026-03-04 | 102719 | Highland Janitorial Supply, Inc. | Net 30 | PPA | T. Overfelt | 1 | 109 | NFC-4G | Neutral floor cleaner, 4 x 1 gal | CS | 16 | 38.75 | 620 | Y |
| 4500717532 | 2026-03-04 | 102719 | Highland Janitorial Supply, Inc. | Net 30 | PPA | T. Overfelt | 2 | 106 | GLV-NBL-L | Nitrile glove, blue, L, 10 bx/cs | CS | 4 | 71.5 | 286 | Y |
| 4500717532 | 2026-03-04 | 102719 | Highland Janitorial Supply, Inc. | Net 30 | PPA | T. Overfelt | 3 | 109 | SAN-32RTU | Food-contact sanitizer RTU, 32 oz, 12/cs | CS | 16 | 50.4 | 806.4 | Y |
| 4500717549 | 2026-03-05 | 102238 | Shenandoah Paper &amp; Packaging Co. | 1% 10, Net 30 | PPA | J. Mabry | 1 | 112 | TSB-16H | T-shirt carryout bag 1/6 HDPE, 1000/cs | CS | 20 | 28.9 | 578 | N |
| 4500717549 | 2026-03-05 | 102238 | Shenandoah Paper &amp; Packaging Co. | 1% 10, Net 30 | PPA | J. Mabry | 2 | 133 | TRP-318230 | Thermal receipt paper 3-1/8 x 230, 50 rl/cs | CS | 8 | 64.8 | 518.4 | Y |
| 4500717549 | 2026-03-05 | 102238 | Shenandoah Paper &amp; Packaging Co. | 1% 10, Net 30 | PPA | J. Mabry | 3 | 112 | PRB-1117 | Produce roll bag 11 x 17, 4 rl/cs | CS | 20 | 41.25 | 825 | N |
| 4500717615 | 2026-03-09 | 102238 | Shenandoah Paper &amp; Packaging Co. | 1% 10, Net 30 | PPA | J. Mabry | 1 | 119 | TRP-318230 | Thermal receipt paper 3-1/8 x 230, 50 rl/cs | CS | 16 | 64.8 | 1036.8 | Y |
| 4500717615 | 2026-03-09 | 102238 | Shenandoah Paper &amp; Packaging Co. | 1% 10, Net 30 | PPA | J. Mabry | 2 | 119 | PRB-1117 | Produce roll bag 11 x 17, 4 rl/cs | CS | 10 | 41.25 | 412.5 | N |
| 4500717620 | 2026-03-09 | 103240 | Mid-Atlantic Food Packaging, Inc. | 2% 10, Net 30 | PPA | J. Mabry | 1 | 118 | HDC-16 | Hinged deli container 16 oz, 200/cs | CS | 6 | 36.75 | 220.5 | N |
| 4500717621 | 2026-03-09 | 102755 | Tri-State Register &amp; POS Supply | Net 30 | ADD | J. Mabry | 1 | 126 | SCN-HH | Handheld scanner, 2D, corded | EA | 10 | 189 | 1890 | Y |
| 4500717621 | 2026-03-09 | 102755 | Tri-State Register &amp; POS Supply | Net 30 | ADD | J. Mabry | 2 | 144 | PAD-SIG | Signature pad overlay, 10/pk | PK | 4 | 46 | 184 | Y |
| 4500717647 | 2026-03-11 | 102719 | Highland Janitorial Supply, Inc. | Net 30 | PPA | J. Mabry | 1 | 109 | SAN-32RTU | Food-contact sanitizer RTU, 32 oz, 12/cs | CS | 15 | 50.4 | 756 | Y |
| 4500717647 | 2026-03-11 | 102719 | Highland Janitorial Supply, Inc. | Net 30 | PPA | J. Mabry | 2 | 109 | FLF-5HS | Floor finish, high solids, 5 gal pail | EA | 6 | 88 | 528 | Y |
| 4500717647 | 2026-03-11 | 102719 | Highland Janitorial Supply, Inc. | Net 30 | PPA | J. Mabry | 3 | 109 | LNR-4046 | Can liner 40 x 46, 1.5 mil, 100/cs | CS | 30 | 27.65 | 829.5 | Y |
| 4500717647 | 2026-03-11 | 102719 | Highland Janitorial Supply, Inc. | Net 30 | PPA | J. Mabry | 4 | 106 | GLV-NBL-L | Nitrile glove, blue, L, 10 bx/cs | CS | 20 | 71.5 | 1430 | Y |
| 4500717659 | 2026-03-11 | 102150 | Western Virginia Office Products | Net 30 | PPA | J. Mabry | 1 | 112 | OFP-8511 | Copy paper 8.5 x 11, 10 rm/cs | CS | 6 | 43.2 | 259.2 | Y |
| 4500717659 | 2026-03-11 | 102150 | Western Virginia Office Products | Net 30 | PPA | J. Mabry | 2 | 131 | TNR-58X | Laser toner, high yield | EA | 10 | 118.5 | 1185 | Y |
| 4500717670 | 2026-03-12 | 102562 | Blue Ridge Cart &amp; Fixture Co. | Net 20 | ADD | T. Overfelt | 1 | 121 | CART-180W | Shopping cart, 180 L, wire, green handle | EA | 75 | 148 | 11100 | Y |
| 4500717670 | 2026-03-12 | 102562 | Blue Ridge Cart &amp; Fixture Co. | Net 20 | ADD | T. Overfelt | 2 | 121 | CART-STRAP | Child seat strap kit | EA | 75 | 4.1 | 307.5 | Y |
| 4500717672 | 2026-03-12 | 103025 | Interstate Dock &amp; Door, Inc. | Net 30 | ADD | T. Overfelt | 1 | 129 | DKS-9 | Dock seal replacement, 9 ft, door 2 | EA | 1 | 1640 | 1640 | N |
| 4500717747 | 2026-03-16 | 102287 | Lynchburg Baler &amp; Compactor Repair | Net 30 | N/A | J. Mabry | 1 | 122 | SVC | Baler ram seal rebuild | LS | 1 | 1385 | 1385 | N |
| 4500717748 | 2026-03-16 | 102993 | Salem Printing &amp; Mailing Co. | Net 30 | N/A | T. Overfelt | 1 | 106 | CIR-NH | New hire packet printing, 500 ct | LOT | 1 | 412 | 412 | Y |
| 4500717774 | 2026-03-18 | 102673 | Piedmont Scale &amp; Food Equipment Co. | 2% 15, Net 45 | ADD | T. Overfelt | 1 | 126 | SLC-13A | Automatic deli slicer, 13 in, NSF | EA | 1 | 4385 | 4385 | Y |
| 4500717774 | 2026-03-18 | 102673 | Piedmont Scale &amp; Food Equipment Co. | 2% 15, Net 45 | ADD | T. Overfelt | 2 | 133 | SLC-13A | Automatic deli slicer, 13 in, NSF | EA | 1 | 4385 | 4385 | Y |
| 4500717785 | 2026-03-18 | 103177 | Dominion Label &amp; Sign Works, Inc. | Net 15 | PPA | J. Mabry | 1 | 121 | BNR-3672 | Window banner 36 x 72 | EA | 4 | 64 | 256 | Y |
| 4500717785 | 2026-03-18 | 103177 | Dominion Label &amp; Sign Works, Inc. | Net 15 | PPA | J. Mabry | 2 | 118 | TAG-10UP | Shelf tag stock, 10-up laser, 1000 sh/cs | CS | 12 | 38.4 | 460.8 | Y |
| 4500717798 | 2026-03-19 | 102719 | Highland Janitorial Supply, Inc. | Net 30 | PPA | T. Overfelt | 1 | 122 | SAN-32RTU | Food-contact sanitizer RTU, 32 oz, 12/cs | CS | 4 | 50.4 | 201.6 | Y |
| 4500717815 | 2026-03-20 | 103016 | Shelfline Systems LLC | Net 30 | N/A | T. Overfelt | 1 | 920 | SVC | Planogram Cloud annual subscription, 22 stores, e-delivered | YR | 1 | 11400 | 11400 | N |
| 4500717871 | 2026-03-23 | 102238 | Shenandoah Paper &amp; Packaging Co. | 1% 10, Net 30 | PPA | J. Mabry | 1 | 138 | TSB-16H | T-shirt carryout bag 1/6 HDPE, 1000/cs | CS | 4 | 28.9 | 115.6 | N |
| 4500717871 | 2026-03-23 | 102238 | Shenandoah Paper &amp; Packaging Co. | 1% 10, Net 30 | PPA | J. Mabry | 2 | 118 | TRP-318230 | Thermal receipt paper 3-1/8 x 230, 50 rl/cs | CS | 12 | 64.8 | 777.6 | Y |
| 4500717871 | 2026-03-23 | 102238 | Shenandoah Paper &amp; Packaging Co. | 1% 10, Net 30 | PPA | J. Mabry | 3 | 138 | PRB-1117 | Produce roll bag 11 x 17, 4 rl/cs | CS | 6 | 41.25 | 247.5 | N |
| 4500717872 | 2026-03-23 | 103240 | Mid-Atlantic Food Packaging, Inc. | 2% 10, Net 30 | PPA | J. Mabry | 1 | 134 | HDC-16 | Hinged deli container 16 oz, 200/cs | CS | 8 | 36.75 | 294 | N |
| 4500717872 | 2026-03-23 | 103240 | Mid-Atlantic Food Packaging, Inc. | 2% 10, Net 30 | PPA | J. Mabry | 2 | 126 | FLM-18 | PVC meat film 18 in x 5000 ft | RL | 16 | 31.4 | 502.4 | N |
| 4500717872 | 2026-03-23 | 103240 | Mid-Atlantic Food Packaging, Inc. | 2% 10, Net 30 | PPA | J. Mabry | 3 | 134 | TRY-2SW | Foam tray 2S white, 500/cs | CS | 6 | 22.85 | 137.1 | N |
| 4500717906 | 2026-03-25 | 102755 | Tri-State Register &amp; POS Supply | Net 30 | ADD | T. Overfelt | 1 | 121 | PAD-SIG | Signature pad overlay, 10/pk | PK | 24 | 46 | 1104 | Y |
| 4500717906 | 2026-03-25 | 102755 | Tri-State Register &amp; POS Supply | Net 30 | ADD | T. Overfelt | 2 | 131 | SCN-HH | Handheld scanner, 2D, corded | EA | 12 | 189 | 2268 | Y |
| 4500717919 | 2026-03-26 | 102719 | Highland Janitorial Supply, Inc. | Net 30 | PPA | J. Mabry | 1 | 134 | BAT-12140 | Auto scrubber battery, 12V AGM 140Ah | EA | 2 | 318 | 636 | Y |
| 4500717919 | 2026-03-26 | 102719 | Highland Janitorial Supply, Inc. | Net 30 | PPA | J. Mabry | 2 | 134 | PAD-20R | Floor pad, 20 in, red buff, 5/cs | CS | 12 | 24.6 | 295.2 | Y |
| 4500717919 | 2026-03-26 | 102719 | Highland Janitorial Supply, Inc. | Net 30 | PPA | J. Mabry | 3 | 134 | NFC-4G | Neutral floor cleaner, 4 x 1 gal | CS | 10 | 38.75 | 387.5 | Y |
| 4500717924 | 2026-03-26 | 102150 | Western Virginia Office Products | Net 30 | PPA | J. Mabry | 1 | 123 | TNR-58X | Laser toner, high yield | EA | 8 | 118.5 | 948 | Y |
| 4500717924 | 2026-03-26 | 102150 | Western Virginia Office Products | Net 30 | PPA | J. Mabry | 2 | 144 | OFP-8511 | Copy paper 8.5 x 11, 10 rm/cs | CS | 20 | 43.2 | 864 | Y |
| 4500717997 | 2026-03-30 | 102287 | Lynchburg Baler &amp; Compactor Repair | Net 30 | N/A | T. Overfelt | 1 | 144 | SVC | Baler ram seal rebuild | LS | 1 | 1385 | 1385 | N |
| 4500717999 | 2026-03-30 | 103025 | Interstate Dock &amp; Door, Inc. | Net 30 | ADD | J. Mabry | 1 | 131 | DKS-9 | Dock seal replacement, 9 ft, door 2 | EA | 1 | 1640 | 1640 | N |
| 4500718005 | 2026-03-31 | 103240 | Mid-Atlantic Food Packaging, Inc. | 2% 10, Net 30 | PPA | J. Mabry | 1 | 136 | TRY-2SW | Foam tray 2S white, 500/cs | CS | 18 | 22.85 | 411.3 | N |
| 4500718005 | 2026-03-31 | 103240 | Mid-Atlantic Food Packaging, Inc. | 2% 10, Net 30 | PPA | J. Mabry | 2 | 136 | FLM-18 | PVC meat film 18 in x 5000 ft | RL | 8 | 31.4 | 251.2 | N |

… (27 more rows and more columns in the original file)

**Sheet: Receipts**

| Goods Receipts and Service Entries posted through 04/17/2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Receipt No | Receipt Date | PO No | PO Line | Cost Center | Item | Qty Received | UOM | Received By | Note |
| 5000388155 | 2026-01-22 | 4500716493 | 1 | 104 | SVC | 1 | LS | Facilities |   |
| 5000388185 | 2026-03-12 | 4500717532 | 1 | 109 | NFC-4G | 16 | CS | RCV109 |   |
| 5000388207 | 2026-03-17 | 4500717549 | 1 | 112 | TSB-16H | 20 | CS | RCV112 |   |
| 5000388207 | 2026-03-17 | 4500717549 | 3 | 112 | PRB-1117 | 20 | CS | RCV112 |   |
| 5000388225 | 2026-03-17 | 4500717615 | 1 | 119 | TRP-318230 | 16 | CS | RCV119 | 2 cs wet, returned to driver 3/24 |
| 5000388233 | 2026-03-18 | 4500717484 | 2 | 138 | BNR-3672 | 4 | EA | RCV138 |   |
| 5000388292 | 2026-03-18 | 4500717532 | 3 | 109 | SAN-32RTU | 16 | CS | RCV109 |   |
| 5000388336 | 2026-03-20 | 4500717659 | 2 | 131 | TNR-58X | 10 | EA | RCV131 |   |
| 5000388341 | 2026-03-23 | 4500717620 | 1 | 118 | HDC-16 | 6 | CS | RCV118 |   |
| 5000388360 | 2026-03-23 | 4500717621 | 1 | 126 | SCN-HH | 10 | EA | RCV126 |   |
| 5000388412 | 2026-03-23 | 4500717659 | 1 | 112 | OFP-8511 | 6 | CS | RCV112 |   |
| 5000388432 | 2026-03-24 | 4500717647 | 1 | 109 | SAN-32RTU | 15 | CS | RCV109 |   |
| 5000388432 | 2026-03-24 | 4500717647 | 2 | 109 | FLF-5HS | 6 | EA | RCV109 |   |
| 5000388432 | 2026-03-24 | 4500717647 | 3 | 109 | LNR-4046 | 30 | CS | RCV109 |   |
| 5000388438 | 2026-03-24 | 4500717672 | 1 | 129 | DKS-9 | 1 | EA | RCV129 |   |
| 5000388456 | 2026-03-24 | 4500717747 | 1 | 122 | SVC | 1 | LS | Facilities |   |
| 5000388501 | 2026-03-24 | 4500717748 | 1 | 106 | CIR-NH | 1 | LOT | RCV106 |   |
| 5000388533 | 2026-03-25 | 4500717647 | 4 | 106 | GLV-NBL-L | 20 | CS | RCV106 |   |
| 5000388542 | 2026-03-26 | 4500717254 | 1 | 123 | RTU-10T | 1 | EA | Facilities |   |
| 5000388542 | 2026-03-26 | 4500717254 | 2 | 123 | SVC | 1 | LS | Facilities | Start-up sheet on file |
| 5000388547 | 2026-03-30 | 4500717785 | 1 | 121 | BNR-3672 | 4 | EA | RCV121 |   |
| 5000388579 | 2026-03-31 | 4500717798 | 1 | 122 | SAN-32RTU | 4 | CS | RCV122 |   |
| 5000388632 | 2026-03-31 | 4500717871 | 3 | 138 | PRB-1117 | 6 | CS | RCV138 |   |
| 5000388639 | 2026-03-31 | 4500717872 | 3 | 134 | TRY-2SW | 6 | CS | RCV134 |   |
| 5000388651 | 2026-04-01 | 4500717871 | 1 | 138 | TSB-16H | 2 | CS | RCV138 |   |
| 5000388660 | 2026-04-02 | 4500717815 | 1 | 920 | SVC | 1 | YR | IT Infrastructure |   |
| 5000388672 | 2026-04-02 | 4500717906 | 1 | 121 | PAD-SIG | 12 | PK | RCV121 |   |
| 5000388715 | 2026-04-02 | 4500717906 | 2 | 131 | SCN-HH | 12 | EA | RCV131 |   |
| 5000388733 | 2026-04-03 | 4500717924 | 2 | 144 | OFP-8511 | 20 | CS | RCV144 |   |
| 5000388787 | 2026-04-06 | 4500717871 | 2 | 118 | TRP-318230 | 12 | CS | RCV118 |   |
| 5000388831 | 2026-04-06 | 4500717872 | 1 | 134 | HDC-16 | 8 | CS | RCV134 |   |
| 5000388851 | 2026-04-08 | 4500717484 | 1 | 138 | TAG-10UP | 16 | CS | RCV138 |   |
| 5000388851 | 2026-04-08 | 4500717484 | 2 | 138 | BNR-3672 | 8 | EA | RCV138 |   |
| 5000388879 | 2026-04-08 | 4500717670 | 1 | 121 | CART-180W | 75 | EA | RCV121 | Count OK |
| 5000388879 | 2026-04-08 | 4500717670 | 2 | 121 | CART-STRAP | 75 | EA | RCV121 |   |
| 5000388903 | 2026-04-08 | 4500717999 | 1 | 131 | DKS-9 | 1 | EA | RCV131 |   |
| 5000388913 | 2026-04-08 | 4500718046 | 1 | 112 | PART | 1 | EA | Facilities |   |
| 5000388913 | 2026-04-08 | 4500718046 | 2 | 112 | PART | 48 | LB | Facilities |   |
| 5000388913 | 2026-04-08 | 4500718046 | 3 | 112 | LABOR | 22 | HR | Facilities | 22 hr per signed work ticket |
| 5000388973 | 2026-04-09 | 4500717484 | 3 | 139 | TAG-10UP | 14 | CS | RCV139 |   |
| 5000388981 | 2026-04-09 | 4500717924 | 1 | 123 | TNR-58X | 8 | EA | RCV123 |   |
| 5000389011 | 2026-04-09 | 4500718032 | 1 | 109 | CIR-NH | 1 | LOT | RCV109 |   |
| 5000389056 | 2026-04-10 | 4500718005 | 1 | 136 | TRY-2SW | 18 | CS | RCV136 |   |
| 5000389056 | 2026-04-10 | 4500718005 | 2 | 136 | FLM-18 | 8 | RL | RCV136 |   |
| 5000389056 | 2026-04-10 | 4500718005 | 3 | 136 | HDC-16 | 12 | CS | RCV136 |   |
| 5000389078 | 2026-04-10 | 4500718005 | 4 | 138 | TRY-2SW | 24 | CS | RCV138 |   |
| 5000389078 | 2026-04-10 | 4500718005 | 5 | 138 | FLM-18 | 10 | RL | RCV138 |   |
| 5000389084 | 2026-04-13 | 4500717774 | 1 | 126 | SLC-13A | 1 | EA | RCV126 |   |
| 5000389131 | 2026-04-13 | 4500717774 | 2 | 133 | SLC-13A | 1 | EA | RCV133 |   |
| 5000389192 | 2026-04-13 | 4500717997 | 1 | 144 | SVC | 1 | LS | Facilities |   |
| 5000389246 | 2026-04-13 | 4500718051 | 1 | 115 | TAG-10UP | 4 | CS | RCV115 |   |
| 5000389277 | 2026-04-14 | 4500718051 | 2 | 131 | BNR-3672 | 4 | EA | RCV131 |   |
| 5000389337 | 2026-04-14 | 4500718114 | 1 | 126 | TSB-16H | 40 | CS | RCV126 |   |
| 5000389363 | 2026-04-14 | 4500718114 | 2 | 129 | TSB-16H | 30 | CS | RCV129 |   |
| 5000389366 | 2026-04-14 | 4500718114 | 3 | 126 | TRP-318230 | 10 | CS | RCV126 | 10 of 14 cs on truck. Driver noted short on BOL |
| 5000389377 | 2026-04-14 | 4500718126 | 2 | 112 | TSB-16H | 4 | CS | RCV112 |   |
| 5000389379 | 2026-04-14 | 4500718127 | 1 | 129 | LNR-4046 | 10 | CS | RCV129 |   |
| 5000389435 | 2026-04-15 | 4500716493 | 2 | 104 | SVC | 1 | EA | Facilities |   |

… (11 more rows in the original file)

## vendor\_master\_extract.csv

[Open the file](inputs/vendor_master_extract.csv) · CSV table, 4 KB

| Vendor No | Vendor Name | Remit Address | Remit City/St/Zip | Phone | Terms | Pay Method | 1099 Type | Status | Last Maint |
|---|---|---|---|---|---|---|---|---|---|
| 102150 | Western Virginia Office Products | P.O. Box 1466 | Roanoke, VA 24007 | (540) 555-0103 | Net 30 | ACH |   | A | 08/23/2022 |
| 102194 | Hanging Rock Plumbing LLC | 2055 Thompson Memorial Dr | Salem, VA 24153 | (540) 555-0151 | Net 15 | CHK | NEC | A | 08/22/2023 |
| 102238 | Shenandoah Paper &amp; Packaging Co. | P.O. Box 4417 | Harrisonburg, VA 22803 | (540) 555-0142 | 1% 10, Net 30 | ACH |   | A | 09/04/2021 |
| 102287 | Lynchburg Baler &amp; Compactor Repair | 5501 Fort Ave | Lynchburg, VA 24502 | (434) 555-0160 | Net 30 | CHK | NEC | A | 10/15/2024 |
| 102330 | Alleghany Alarm &amp; Monitoring, Inc. | P.O. Box 909 | Covington, VA 24426 | (540) 555-0133 | Net 30 | ACH |   | A | 03/12/2021 |
| 102365 | Botetourt Electric Contractors, Inc. | 88 Commerce St | Fincastle, VA 24090 | (540) 555-0144 | Net 30 | CHK |   | A | 09/10/2023 |
| 102411 | Appalachian Refrigeration Services, Inc. | 2716 Shenandoah Ave NW | Roanoke, VA 24017 | (540) 555-0118 | Net 15 | ACH |   | A | 10/05/2021 |
| 102490 | Cloverdale Pallet &amp; Crate Co. | P.O. Box 277 | Cloverdale, VA 24077 | (540) 555-0190 | Net 30 | CHK |   | A | 07/04/2021 |
| 102518 | Western Virginia Regional Water | P.O. Box 70890 | Roanoke, VA 24008 | (540) 555-0110 | Per bill | CHK |   | A | 06/16/2024 |
| 102562 | Blue Ridge Cart &amp; Fixture Co. | P.O. Box 890 | Waynesboro, VA 22980 | (540) 555-0176 | Net 20 | ACH |   | A | 06/28/2023 |
| 102604 | Montgomery County Utilities Service | P.O. Box 2201 | Christiansburg, VA 24068 | (540) 555-0157 | Per bill | CHK |   | A | 03/05/2022 |
| 102640 | Catawba Valley Glass &amp; Mirror | 3419 Melrose Ave NW | Roanoke, VA 24017 | (540) 555-0168 | Net 15 | CHK | NEC | A | 10/21/2023 |
| 102673 | Piedmont Scale &amp; Food Equipment Co. | 4105 Burlington Rd | Greensboro, NC 27405 | (336) 555-0129 | 2% 15, Net 45 | ACH |   | A | 04/04/2024 |
| 102719 | Highland Janitorial Supply, Inc. | 1833 Campbell Ave SE | Roanoke, VA 24013 | (540) 555-0163 | Net 30 | ACH |   | A | 01/20/2021 |
| 102755 | Tri-State Register &amp; POS Supply | 1660 Volunteer Pkwy | Bristol, TN 37620 | (423) 555-0121 | Net 30 | ACH |   | A | 06/12/2021 |
| 102790 | Peaks Landscape Management LLC | 1130 Moneta Rd | Bedford, VA 24523 | (540) 555-0174 | Net 15 | CHK | NEC | A | 11/15/2021 |
| 102834 | Star City Uniform &amp; Linen Service | P.O. Box 6022 | Roanoke, VA 24017 | (540) 555-0107 | Net 10th Prox | CHK |   | A | 09/24/2025 |
| 102877 | Valley Waste &amp; Recycling, Inc. | P.O. Box 2250 | Christiansburg, VA 24068 | (540) 555-0155 | Net 30 | ACH |   | A | 05/27/2023 |
| 102905 | Blue Ridge Electric &amp; Power Co. | P.O. Box 70311 | Roanoke, VA 24008 | (800) 555-0134 | Per bill | ACH |   | A | 12/03/2023 |
| 102911 | Southwest Virginia Gas Co. | P.O. Box 70640 | Roanoke, VA 24008 | (800) 555-0171 | Per bill | CHK |   | A | 01/18/2023 |
| 102958 | Ridgeline Communications, LLC | P.O. Box 1180 | Lynchburg, VA 24505 | (434) 555-0123 | Net 25 | ACH |   | A | 12/04/2023 |
| 102993 | Salem Printing &amp; Mailing Co. | 27 College Ave | Salem, VA 24153 | (540) 555-0136 | Net 30 | CHK |   | A | 10/24/2025 |
| 103016 | Shelfline Systems LLC | 900 Perimeter Park Dr, Ste 410 | Morrisville, NC 27560 | (919) 555-0186 | Net 30 | ACH |   | A | 10/05/2021 |
| 103025 | Interstate Dock &amp; Door, Inc. | 4710 Lanier Dr | Wytheville, VA 24382 | (276) 555-0119 | Net 30 | ACH |   | A | 07/18/2024 |
| 103044 | Mountain View Paving &amp; Striping LLC | 6240 Riner Rd | Riner, VA 24149 | (540) 555-0192 | Net 30 | CHK | NEC | A | 09/27/2021 |
| 103071 | New River Lawn &amp; Snow LLC | P.O. Box 318 | Radford, VA 24143 | (540) 555-0139 | Net 15 | CHK | NEC | A | 12/07/2023 |
| 103102 | Commonwealth Pest Management, Inc. | P.O. Box 5115 | Salem, VA 24153 | (540) 555-0181 | Net 30 | ACH |   | A | 01/17/2022 |
| 103138 | Sentinel Armored Services, Inc. | P.O. Box 33807 | Richmond, VA 23233 | (804) 555-0165 | Net 20 | ACH |   | A | 01/11/2024 |
| 103177 | Dominion Label &amp; Sign Works, Inc. | 1402 Kemper St | Lynchburg, VA 24501 | (434) 555-0148 | Net 15 | CHK |   | A | 09/07/2024 |
| 103203 | Franklin County Mechanical, Inc. | 785 Pell Ave | Rocky Mount, VA 24151 | (540) 555-0114 | Net 30 | CHK |   | A | 11/24/2023 |
| 103240 | Mid-Atlantic Food Packaging, Inc. | 2900 Deepwater Terminal Rd | Richmond, VA 23234 | (804) 555-0197 | 2% 10, Net 30 | ACH |   | A | 12/20/2024 |
| 103266 | Roanoke Lock &amp; Door Service | 1217 Patterson Ave SW | Roanoke, VA 24016 | (540) 555-0126 | Net 10 | CHK | NEC | A | 11/13/2022 |

## voucher\_history\_90day.csv

[Open the file](inputs/voucher_history_90day.csv) · CSV table, 26 KB

| Voucher No | Entered | Vendor No | Vendor Name | Invoice No | Invoice Date | PO No | Gross Amt | Disc Taken | Due Date | Pay Date | Pay Ref | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| NM2601207 | 01/20/2026 | 103102 | Commonwealth Pest Management, Inc. | CPM-86650 | 01/13/2026 |   | 496.00 | 0.00 | 02/12/2026 | 02/12/2026 | ACH0212-102 | PAID |
| NM2601210 | 01/27/2026 | 102194 | Hanging Rock Plumbing LLC | INV-6636 | 01/20/2026 |   | 601.07 | 0.00 | 02/04/2026 | 01/29/2026 | CK611206 | PAID |
| NM2601213 | 01/27/2026 | 102238 | Shenandoah Paper &amp; Packaging Co. | SP-415345 | 01/23/2026 | 4500716616 | 1964.83 | 19.65 | 02/22/2026 | 01/29/2026 | ACH0129-238 | PAID |
| NM2601216 | 01/27/2026 | 103240 | Mid-Atlantic Food Packaging, Inc. | MA-769540 | 01/23/2026 | 4500716617 | 2497.26 | 49.95 | 02/22/2026 | 01/29/2026 | ACH0129-240 | PAID |
| NM2601219 | 01/30/2026 | 102365 | Botetourt Electric Contractors, Inc. | 26-144 | 01/26/2026 |   | 2752.77 | 0.00 | 02/25/2026 | 02/19/2026 | CK611208 | PAID |
| NM2601222 | 01/30/2026 | 102673 | Piedmont Scale &amp; Food Equipment Co. | PS-90114 | 01/23/2026 | 4500716493 | 1710.00 | 34.20 | 03/09/2026 | 02/05/2026 | ACH0205-673 | PAID |
| NM2601225 | 02/02/2026 | 102150 | Western Virginia Office Products | 8816878 | 01/26/2026 | 4500716670 | 438.05 | 0.00 | 02/25/2026 | 02/19/2026 | ACH0219-150 | PAID |
| NM2601228 | 02/02/2026 | 102287 | Lynchburg Baler &amp; Compactor Repair | 5870 | 01/26/2026 |   | 907.08 | 0.00 | 02/25/2026 | 02/19/2026 | CK611214 | PAID |
| NM2601231 | 02/02/2026 | 102330 | Alleghany Alarm &amp; Monitoring, Inc. | AAM220434 | 01/26/2026 |   | 234.71 | 0.00 | 02/25/2026 | 02/19/2026 | ACH0219-330 | PAID |
| NM2601234 | 02/02/2026 | 102790 | Peaks Landscape Management LLC | PLM-903 | 01/26/2026 |   | 1433.88 | 0.00 | 02/10/2026 | 02/05/2026 | CK611223 | PAID |
| NM2601237 | 02/03/2026 | 102834 | Star City Uniform &amp; Linen Service | 1170988 | 01/31/2026 |   | 3058.11 | 0.00 | 02/10/2026 | 02/05/2026 | CK611225 | PAID |
| NM2601240 | 02/03/2026 | 103240 | Mid-Atlantic Food Packaging, Inc. | MA-769660 | 01/29/2026 | 4500716726 | 1341.13 | 26.82 | 02/28/2026 | 02/05/2026 | ACH0205-240 | PAID |
| NM2601243 | 02/04/2026 | 102993 | Salem Printing &amp; Mailing Co. | 18902 | 01/29/2026 | 4500716724 | 407.22 | 0.00 | 02/28/2026 | 02/26/2026 | CK611234 | PAID |
| NM2601246 | 02/04/2026 | 103025 | Interstate Dock &amp; Door, Inc. | IDD-40678 | 01/29/2026 | 4500716726 | 1359.14 | 0.00 | 02/28/2026 | 02/26/2026 | ACH0226-025 | PAID |
| NM2601249 | 02/05/2026 | 102194 | Hanging Rock Plumbing LLC | INV-6650 | 01/29/2026 |   | 704.47 | 0.00 | 02/13/2026 | 02/12/2026 | CK611238 | PAID |
| NM2601252 | 02/05/2026 | 102490 | Cloverdale Pallet &amp; Crate Co. | 14419 | 01/29/2026 |   | 869.93 | 0.00 | 02/28/2026 | 02/26/2026 | CK611244 | PAID |
| NM2601255 | 02/05/2026 | 102640 | Catawba Valley Glass &amp; Mirror | 7730 | 01/29/2026 |   | 466.82 | 0.00 | 02/13/2026 | 02/12/2026 | CK611248 | PAID |
| NM2601258 | 02/05/2026 | 102755 | Tri-State Register &amp; POS Supply | TSR32886 | 01/29/2026 | 4500716726 | 720.56 | 0.00 | 02/28/2026 | 02/26/2026 | ACH0226-755 | PAID |
| NM2601261 | 02/06/2026 | 102330 | Alleghany Alarm &amp; Monitoring, Inc. | AAM220459 | 01/30/2026 |   | 409.41 | 0.00 | 03/01/2026 | 02/26/2026 | ACH0226-330 | PAID |
| NM2601264 | 02/06/2026 | 102719 | Highland Janitorial Supply, Inc. | HJ-54579 | 01/29/2026 | 4500716726 | 975.87 | 0.00 | 02/28/2026 | 02/26/2026 | ACH0226-719 | PAID |
| NM2601267 | 02/06/2026 | 102958 | Ridgeline Communications, LLC | RC-2602-00871 | 02/01/2026 |   | 3964.20 | 0.00 | 02/26/2026 | 02/26/2026 | ACH0226-958 | PAID |
| NM2601270 | 02/09/2026 | 102287 | Lynchburg Baler &amp; Compactor Repair | 5891 | 02/04/2026 |   | 1542.76 | 0.00 | 03/06/2026 | 03/05/2026 | CK611249 | PAID |
| NM2601273 | 02/09/2026 | 103138 | Sentinel Armored Services, Inc. | 446905 | 02/01/2026 |   | 2578.30 | 0.00 | 02/21/2026 | 02/19/2026 | ACH0219-138 | PAID |
| NM2601276 | 02/10/2026 | 102150 | Western Virginia Office Products | 8817068 | 02/05/2026 | 4500716850 | 272.56 | 0.00 | 03/07/2026 | 03/05/2026 | ACH0305-150 | PAID |
| NM2601279 | 02/10/2026 | 102238 | Shenandoah Paper &amp; Packaging Co. | SP-415692 | 02/04/2026 | 4500716833 | 1044.17 | 10.44 | 03/06/2026 | 02/12/2026 | ACH0212-238 | PAID |
| NM2601282 | 02/10/2026 | 102877 | Valley Waste &amp; Recycling, Inc. | 0126-7402 | 02/02/2026 |   | 7581.94 | 0.00 | 03/04/2026 | 02/26/2026 | ACH0226-877 | PAID |
| NM2601285 | 02/10/2026 | 103240 | Mid-Atlantic Food Packaging, Inc. | MA-769781 | 02/04/2026 | 4500716834 | 1603.29 | 32.07 | 03/06/2026 | 02/12/2026 | ACH0212-240 | PAID |
| NM2601288 | 02/12/2026 | 102490 | Cloverdale Pallet &amp; Crate Co. | 14448 | 02/04/2026 |   | 492.18 | 0.00 | 03/06/2026 | 03/05/2026 | CK611255 | PAID |
| NM2601291 | 02/12/2026 | 102640 | Catawba Valley Glass &amp; Mirror | 7738 | 02/04/2026 |   | 743.50 | 0.00 | 02/19/2026 | 02/19/2026 | CK611262 | PAID |
| NM2601294 | 02/12/2026 | 102905 | Blue Ridge Electric &amp; Power Co. | 0217749083-020626 | 02/06/2026 |   | 11862.77 | 0.00 | 02/26/2026 | 02/26/2026 | ACH0226-905 | PAID |
| NM2601297 | 02/12/2026 | 102905 | Blue Ridge Electric &amp; Power Co. | 0217140336-020726 | 02/07/2026 |   | 9868.20 | 0.00 | 02/27/2026 | 02/26/2026 | ACH0226-905 | PAID |
| NM2601300 | 02/13/2026 | 102365 | Botetourt Electric Contractors, Inc. | 26-162 | 02/05/2026 |   | 947.09 | 0.00 | 03/07/2026 | 03/05/2026 | CK611268 | PAID |
| NM2601303 | 02/13/2026 | 102755 | Tri-State Register &amp; POS Supply | TSR32964 | 02/10/2026 | 4500716941 | 160.92 | 0.00 | 03/12/2026 | 03/12/2026 | ACH0312-755 | PAID |
| NM2601306 | 02/13/2026 | 102905 | Blue Ridge Electric &amp; Power Co. | 0217823576-020726 | 02/07/2026 |   | 15214.64 | 0.00 | 02/27/2026 | 02/26/2026 | ACH0226-905 | PAID |
| NM2601309 | 02/13/2026 | 102905 | Blue Ridge Electric &amp; Power Co. | 0217839414-020926 | 02/09/2026 |   | 12741.94 | 0.00 | 03/01/2026 | 02/26/2026 | ACH0226-905 | PAID |
| NM2601312 | 02/13/2026 | 102905 | Blue Ridge Electric &amp; Power Co. | 0217886928-020726 | 02/07/2026 |   | 9628.14 | 0.00 | 02/27/2026 | 02/26/2026 | ACH0226-905 | PAID |
| NM2601315 | 02/13/2026 | 102905 | Blue Ridge Electric &amp; Power Co. | 0217902766-020926 | 02/09/2026 |   | 13742.14 | 0.00 | 03/01/2026 | 02/26/2026 | ACH0226-905 | PAID |
| NM2601318 | 02/13/2026 | 102905 | Blue Ridge Electric &amp; Power Co. | 0217910685-021026 | 02/10/2026 |   | 14714.17 | 0.00 | 03/02/2026 | 02/26/2026 | ACH0226-905 | PAID |
| NM2601321 | 02/13/2026 | 102905 | Blue Ridge Electric &amp; Power Co. | 0217934442-020926 | 02/09/2026 |   | 9590.97 | 0.00 | 03/01/2026 | 02/26/2026 | ACH0226-905 | PAID |
| NM2601324 | 02/13/2026 | 102905 | Blue Ridge Electric &amp; Power Co. | 0217958199-020826 | 02/08/2026 |   | 15213.08 | 0.00 | 02/28/2026 | 02/26/2026 | ACH0226-905 | PAID |
| NM2601327 | 02/13/2026 | 102905 | Blue Ridge Electric &amp; Power Co. | 0217997794-020926 | 02/09/2026 |   | 10475.38 | 0.00 | 03/01/2026 | 02/26/2026 | ACH0226-905 | PAID |
| NM2601330 | 02/13/2026 | 102905 | Blue Ridge Electric &amp; Power Co. | 0217021551-020826 | 02/08/2026 |   | 14207.20 | 0.00 | 02/28/2026 | 02/26/2026 | ACH0226-905 | PAID |
| NM2601333 | 02/13/2026 | 102905 | Blue Ridge Electric &amp; Power Co. | 0217061146-020926 | 02/09/2026 |   | 8867.84 | 0.00 | 03/01/2026 | 02/26/2026 | ACH0226-905 | PAID |
| NM2601336 | 02/13/2026 | 102905 | Blue Ridge Electric &amp; Power Co. | 0217076984-020726 | 02/07/2026 |   | 10089.93 | 0.00 | 02/27/2026 | 02/26/2026 | ACH0226-905 | PAID |
| NM2601339 | 02/13/2026 | 102905 | Blue Ridge Electric &amp; Power Co. | 0217116579-020826 | 02/08/2026 |   | 12041.91 | 0.00 | 02/28/2026 | 02/26/2026 | ACH0226-905 | PAID |
| NM2601342 | 02/16/2026 | 102640 | Catawba Valley Glass &amp; Mirror | 7746 | 02/10/2026 |   | 835.20 | 0.00 | 02/25/2026 | 02/19/2026 | CK611262 | PAID |
| NM2601345 | 02/16/2026 | 102719 | Highland Janitorial Supply, Inc. | HJ-54739 | 02/10/2026 | 4500716940 | 274.88 | 0.00 | 03/12/2026 | 03/12/2026 | ACH0312-719 | PAID |
| NM2601348 | 02/16/2026 | 102905 | Blue Ridge Electric &amp; Power Co. | 0217942361-021026 | 02/10/2026 |   | 9509.55 | 0.00 | 03/02/2026 | 02/26/2026 | ACH0226-905 | PAID |
| NM2601351 | 02/16/2026 | 102905 | Blue Ridge Electric &amp; Power Co. | 0217966118-020926 | 02/09/2026 |   | 14154.07 | 0.00 | 03/01/2026 | 02/26/2026 | ACH0226-905 | PAID |
| NM2601354 | 02/16/2026 | 102905 | Blue Ridge Electric &amp; Power Co. | 0217037389-021026 | 02/10/2026 |   | 13287.91 | 0.00 | 03/02/2026 | 02/26/2026 | ACH0226-905 | PAID |
| NM2601357 | 02/16/2026 | 102905 | Blue Ridge Electric &amp; Power Co. | 0217053227-020826 | 02/08/2026 |   | 9173.87 | 0.00 | 02/28/2026 | 02/26/2026 | ACH0226-905 | PAID |
| NM2601360 | 02/16/2026 | 102911 | Southwest Virginia Gas Co. | 440763752-021126 | 02/11/2026 |   | 2719.30 | 0.00 | 03/03/2026 | 02/26/2026 | CK611272 | PAID |
| NM2601363 | 02/16/2026 | 103071 | New River Lawn &amp; Snow LLC | 1031 | 02/09/2026 |   | 3120.00 | 0.00 | 02/24/2026 | 02/19/2026 | CK611280 | PAID |
| NM2601366 | 02/17/2026 | 102238 | Shenandoah Paper &amp; Packaging Co. | SP-415952 | 02/13/2026 | 4500716995 | 3242.55 | 32.43 | 03/15/2026 | 02/19/2026 | ACH0219-238 | PAID |
| NM2601369 | 02/17/2026 | 102790 | Peaks Landscape Management LLC | PLM-933 | 02/10/2026 |   | 533.33 | 0.00 | 02/25/2026 | 02/19/2026 | CK611285 | PAID |
| NM2601372 | 02/17/2026 | 102905 | Blue Ridge Electric &amp; Power Co. | 0217092822-020926 | 02/09/2026 |   | 12851.80 | 0.00 | 03/01/2026 | 02/26/2026 | ACH0226-905 | PAID |
| NM2601375 | 02/17/2026 | 102911 | Southwest Virginia Gas Co. | 440711826-021126 | 02/11/2026 |   | 3640.55 | 0.00 | 03/03/2026 | 02/26/2026 | CK611272 | PAID |
| NM2601378 | 02/17/2026 | 102911 | Southwest Virginia Gas Co. | 440764978-021126 | 02/11/2026 |   | 1940.93 | 0.00 | 03/03/2026 | 02/26/2026 | CK611272 | PAID |
| NM2601381 | 02/17/2026 | 102911 | Southwest Virginia Gas Co. | 440768656-021126 | 02/11/2026 |   | 3333.80 | 0.00 | 03/03/2026 | 02/26/2026 | CK611272 | PAID |

… (136 more rows in the original file)
