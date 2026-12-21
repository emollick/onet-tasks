# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CR-OPS-004\_service\_and\_warehouse\_standards\_rev7.pdf

[Open the file](inputs/CR-OPS-004_service_and_warehouse_standards_rev7.pdf) · PDF, 7 KB

```
--- page 1 of 3 ---
CR-OPS-004  Service and Warehouse Standards  Rev. 7  Effective January 12, 2026
Page 1
Cibolo Ridge Animal Health Supply
Service and Warehouse Standards
Document CR-OPS-004, Rev. 7. Effective January 12, 2026. Approved by Theresa Jacobs, VP Operations.
San Antonio Distribution Center, 6140 Tejasco Parkway, San Antonio, TX
1. Who this covers
These standards apply to orders from veterinary clinics, shelters, ranch accounts and feed stores shipped from
the San Antonio DC, and to all product received and stored there. Sections 2 through 5 and section 8 are
shared with customers.
2. Business days and order cutoff
Business days are Monday through Friday, except days we are closed. Closed days for 2026: January 1, May
25, July 3, September 7, November 26, November 27, December 25.
Orders released to the warehouse by 3:00 p.m. Central on a business day ship that day. Orders released after
3:00 p.m., or on a weekend or closed day, ship the next business day. An order on credit or license hold is
released when the hold clears.
Refrigerated parcel orders. Parcel orders with a refrigerated item ship only when the following calendar day is
also a business day, normally Monday through Thursday. An order that would otherwise ship on a Friday or the
day before a closed day ships on the next day that qualifies. This rule does not apply to our own route trucks,
which are refrigerated.
3. Delivery
Method
Delivery commitment
Route truck (R1 to R8)
Next business day after shipment
UPS Ground
One to two business days after shipment, by ZIP Code
UPS Next Day Air
Next business day after shipment
Will-call
Ready at the counter the day the order would otherwise ship
Manufacturer drop shipment
Per manufacturer, normally within eight business days
The promised date is confirmed to the customer when the order releases. Drivers scan every stop at delivery. A
clinic that is closed on arrival is redelivered the next business day.
4. Fill and backorders
A line is filled when the full quantity ships on the first shipment. Short lines go on backorder unless the customer
declines, and release as a separate shipment under the original order number with the suffix -1. We contact the
customer before release if nothing on the order is in stock.

--- page 2 of 3 ---
CR-OPS-004  Service and Warehouse Standards  Rev. 7  Effective January 12, 2026
Page 2
5. Order accuracy and claims
Customers report problems to Customer Service within 10 calendar days of delivery. Each claim gets one code.
Code
Meaning
WRONG ITEM
Item received is not the item on the order
WRONG QTY
Quantity received does not match the pack slip
PACK DAMAGE
Damage or temperature problem traced to how we packed
WRONG LABEL
Box went to the wrong account or location because of our label
SHORT DATE
Product shipped with less than six months to expiry without the customer's agreement
CARRIER DAMAGE
Damage in UPS custody
PRICE
Price, promotion or freight charge in dispute
CUST ERROR
Customer ordered in error or changed their mind
DEFECTIVE
Manufacturer defect
6. Receiving and putaway
The clock starts when the truck is at the door and stops when the last line is scanned to its storage location.
Storage class
Putaway standard
Ambient (AMB)
By the end of the next business day after arrival
Cooler (COOL), 36 to 46 F
Within 2 hours of arrival
Vault (VAULT), DEA Schedules II to V
Same day as arrival
7. Cycle counts
Inventory Control counts locations every business day. When the first count does not match the system
quantity, a second person recounts before any adjustment is made. A location is accurate when the verified
count is within tolerance of the system quantity.
Class
Tolerance, plus or minus, as a percent of system quantity
A
0.5%
B
1%
C
3%
V (vault)
None. Must match exactly. Any difference goes to the DEA registrant in charge the same day.

--- page 3 of 3 ---
CR-OPS-004  Service and Warehouse Standards  Rev. 7  Effective January 12, 2026
Page 3
8. Published service levels
These are the levels we hold ourselves to with customers and, for receiving and inventory, with our
manufacturers.
Service
Level
Orders shipped on time
98.0%
Orders delivered on or before the promised date, truck or parcel
96.0%
Lines filled on the first shipment
95.0%
Orders with no warehouse error
99.50%
Ambient receipts put away within standard
95.0%
Cooler receipts put away within standard
98.0%
Vault receipts put away within standard
100.0%
Locations accurate within tolerance
97.0%
9. Questions
Distribution: Vincent Coleman, vcoleman@ciboloridgesupply.com. Customer Service: Liam Hunter,
lhunter@ciboloridgesupply.com. Inventory Control: Amy Burke, aburke@ciboloridgesupply.com.
```

## CiboloRidge\_measure\_setup\_template\_v3.1.xlsx

[Open the file](inputs/CiboloRidge_measure_setup_template_v3.1.xlsx) · Excel workbook, 16 KB

**Sheet: Read me**

| Measure setup workbook |   |
|---|---|
| Client | Cibolo Ridge Animal Health Supply, San Antonio DC |
| Prepared by | Olmos Data Partners |
| Template version | 3.1, issued 12/09/2026 |
| Register | One row per measure. Theresa signs this page, so write it in words, not field names, except in the Source column. |
| Targets | One row per measure and cut. 13-week baseline, then the June 30, 2027 target and the trip points. Theresa signs this page too. |
| Baseline weekly | One row per measure, cut and week. This is the load file. Keep the row order and column order as they are. |
| Extract fields | What the fields in the extracts mean. For reference, nothing to fill in. |
| Weeks | Monday to Sunday, labeled by the Monday. 13 weeks, 08/31/2026 through 11/29/2026. |
| Percentages | Enter as fractions (0.965). The cells are already formatted. |
| 13-week figures | Total numerator over total denominator. Not the average of the weekly percentages. |
| Best 4 weeks | Best four weeks in a row, also total over total. |
| Extra tabs | Add your own after Extract fields. I only load the named ones. |

**Sheet: Register**

| Measure register |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cibolo Ridge Animal Health Supply, San Antonio DC |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Measure | What it tells us | Numerator | Denominator | Left out | Source extract and fields | Week it lands in | Cuts | Unit | Better is | Owner | First move when red |
| M01 | On-time shipping |   |   |   |   |   |   | ALL | % |   |   |   |
| M02 | On-time delivery |   |   |   |   |   |   | ALL, ROUTE, PARCEL | % |   |   |   |
| M03 | Line fill rate |   |   |   |   |   |   | ALL | % |   |   |   |
| M04 | Order accuracy |   |   |   |   |   |   | ALL | % |   |   |   |
| M05 | Perfect order |   |   |   |   |   |   | ALL | % |   |   |   |
| M06 | Dock-to-stock within standard |   |   |   |   |   |   | ALL, AMB, COOL, VAULT | % |   |   |   |
| M07 | Inventory record accuracy |   |   |   |   |   |   | ALL | % |   |   |   |
| M08 | Lines per outbound labor hour |   |   |   |   |   |   | ALL | lines/hr |   |   |   |
|   | Approved: Theresa Jacobs, VP Operations |   | Signature: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |   | Date: \_\_\_\_\_\_\_\_\_\_\_\_ |   |   |   |   |   |   |   |

**Sheet: Targets**

| Baseline and targets |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Baseline 08/31/2026 through 11/29/2026. Target date June 30, 2027. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Measure | Cut | 13-week numerator | 13-week denominator | 13-week baseline | Best 4 weeks in a row | Best 4 weeks: first Monday | Worst week | Worst week: Monday | Published service level | Target 06/30/2027 | Green from | Red below | Basis for target and how we get there |
| M01 | On-time shipping | ALL |   |   |   |   |   |   |   |   |   |   |   |   |
| M02 | On-time delivery | ALL |   |   |   |   |   |   |   |   |   |   |   |   |
| M02 | On-time delivery | ROUTE |   |   |   |   |   |   |   |   |   |   |   |   |
| M02 | On-time delivery | PARCEL |   |   |   |   |   |   |   |   |   |   |   |   |
| M03 | Line fill rate | ALL |   |   |   |   |   |   |   |   |   |   |   |   |
| M04 | Order accuracy | ALL |   |   |   |   |   |   |   |   |   |   |   |   |
| M05 | Perfect order | ALL |   |   |   |   |   |   |   |   |   |   |   |   |
| M06 | Dock-to-stock within standard | ALL |   |   |   |   |   |   |   |   |   |   |   |   |
| M06 | Dock-to-stock within standard | AMB |   |   |   |   |   |   |   |   |   |   |   |   |
| M06 | Dock-to-stock within standard | COOL |   |   |   |   |   |   |   |   |   |   |   |   |
| M06 | Dock-to-stock within standard | VAULT |   |   |   |   |   |   |   |   |   |   |   |   |
| M07 | Inventory record accuracy | ALL |   |   |   |   |   |   |   |   |   |   |   |   |
| M08 | Lines per outbound labor hour | ALL |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Approved: Theresa Jacobs, VP Operations |   | Signature: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |   | Date: \_\_\_\_\_\_\_\_\_\_\_\_ |   |   |   |   |   |   |   |   |   |

**Sheet: Baseline weekly**

| measure\_id | cut | week\_start | numerator | denominator | value | note |
|---|---|---|---|---|---|---|
| M01 | ALL | 2026-08-31 |   |   |   |   |
| M01 | ALL | 2026-09-07 |   |   |   |   |
| M01 | ALL | 2026-09-14 |   |   |   |   |
| M01 | ALL | 2026-09-21 |   |   |   |   |
| M01 | ALL | 2026-09-28 |   |   |   |   |
| M01 | ALL | 2026-10-05 |   |   |   |   |
| M01 | ALL | 2026-10-12 |   |   |   |   |
| M01 | ALL | 2026-10-19 |   |   |   |   |
| M01 | ALL | 2026-10-26 |   |   |   |   |
| M01 | ALL | 2026-11-02 |   |   |   |   |
| M01 | ALL | 2026-11-09 |   |   |   |   |
| M01 | ALL | 2026-11-16 |   |   |   |   |
| M01 | ALL | 2026-11-23 |   |   |   |   |
| M02 | ALL | 2026-08-31 |   |   |   |   |
| M02 | ALL | 2026-09-07 |   |   |   |   |
| M02 | ALL | 2026-09-14 |   |   |   |   |
| M02 | ALL | 2026-09-21 |   |   |   |   |
| M02 | ALL | 2026-09-28 |   |   |   |   |
| M02 | ALL | 2026-10-05 |   |   |   |   |
| M02 | ALL | 2026-10-12 |   |   |   |   |
| M02 | ALL | 2026-10-19 |   |   |   |   |
| M02 | ALL | 2026-10-26 |   |   |   |   |
| M02 | ALL | 2026-11-02 |   |   |   |   |
| M02 | ALL | 2026-11-09 |   |   |   |   |
| M02 | ALL | 2026-11-16 |   |   |   |   |
| M02 | ALL | 2026-11-23 |   |   |   |   |
| M02 | ROUTE | 2026-08-31 |   |   |   |   |
| M02 | ROUTE | 2026-09-07 |   |   |   |   |
| M02 | ROUTE | 2026-09-14 |   |   |   |   |
| M02 | ROUTE | 2026-09-21 |   |   |   |   |
| M02 | ROUTE | 2026-09-28 |   |   |   |   |
| M02 | ROUTE | 2026-10-05 |   |   |   |   |
| M02 | ROUTE | 2026-10-12 |   |   |   |   |
| M02 | ROUTE | 2026-10-19 |   |   |   |   |
| M02 | ROUTE | 2026-10-26 |   |   |   |   |
| M02 | ROUTE | 2026-11-02 |   |   |   |   |
| M02 | ROUTE | 2026-11-09 |   |   |   |   |
| M02 | ROUTE | 2026-11-16 |   |   |   |   |
| M02 | ROUTE | 2026-11-23 |   |   |   |   |
| M02 | PARCEL | 2026-08-31 |   |   |   |   |
| M02 | PARCEL | 2026-09-07 |   |   |   |   |
| M02 | PARCEL | 2026-09-14 |   |   |   |   |
| M02 | PARCEL | 2026-09-21 |   |   |   |   |
| M02 | PARCEL | 2026-09-28 |   |   |   |   |
| M02 | PARCEL | 2026-10-05 |   |   |   |   |
| M02 | PARCEL | 2026-10-12 |   |   |   |   |
| M02 | PARCEL | 2026-10-19 |   |   |   |   |
| M02 | PARCEL | 2026-10-26 |   |   |   |   |
| M02 | PARCEL | 2026-11-02 |   |   |   |   |
| M02 | PARCEL | 2026-11-09 |   |   |   |   |
| M02 | PARCEL | 2026-11-16 |   |   |   |   |
| M02 | PARCEL | 2026-11-23 |   |   |   |   |
| M03 | ALL | 2026-08-31 |   |   |   |   |
| M03 | ALL | 2026-09-07 |   |   |   |   |
| M03 | ALL | 2026-09-14 |   |   |   |   |
| M03 | ALL | 2026-09-21 |   |   |   |   |
| M03 | ALL | 2026-09-28 |   |   |   |   |
| M03 | ALL | 2026-10-05 |   |   |   |   |
| M03 | ALL | 2026-10-12 |   |   |   |   |

… (110 more rows in the original file)

**Sheet: Extract fields**

| Extract | Field | Meaning |
|---|---|---|
| orders\_shipped\_0831-1129.csv | (whole file) | Every order with a ship date 08/31/2026 through 11/29/2026. One row per order. Pulled from the WMS 12/08/2026. Times are Central. |
|   | order\_no | Sales order. A -1 on the end is the backorder release of that order. |
|   | order\_type | STD = original order. BO = backorder release. |
|   | entered\_at / released\_at | Order keyed or received / order dropped to the warehouse floor. Orders on credit or license hold release when the hold clears. |
|   | ship\_via | ROUTE = our trucks. UPS GND, UPS NDA = parcel. WILL CALL = customer pickup at the counter. DROP = manufacturer ships direct. |
|   | route | Truck route, where the order goes by truck. |
|   | cold\_item | Y = at least one refrigerated item on the order. |
|   | lines\_ordered | Lines on the order as entered. On a BO row, the lines released. |
|   | lines\_cancelled | Lines the customer cancelled before release. Still included in lines\_ordered. |
|   | lines\_shipped\_first | Lines shipped in full on this shipment. A line shipped part full is not counted here. |
|   | shipped\_at | Parcel manifest close or truck load close. Will-call: time picked up. Drop: date the manufacturer reports. |
|   | promised\_date | Delivery date confirmed to the customer when the order released. |
|   | delivered\_at | Driver or UPS delivery scan. Blank = no scan on file. |
| order\_claims\_log.xlsx | Claim code | As keyed by Customer Service. Codes are in section 5 of the standards book. Log is by date reported, 08/31 through 12/07, so the first few claims are on orders shipped before 08/31. |
| receipts\_0831-1129.csv | (whole file) | One row per receiver and storage class, by arrival date. |
|   | receipt\_type | PO = purchase order receipt. RMA = customer return. |
|   | storage\_class | AMB = ambient. COOL = cooler, 36 to 46 F. VAULT = controlled substances. |
|   | arrived\_at / checked\_in\_at / putaway\_done\_at | Truck at the door / receiver closed / last line scanned to its location. |
| cycle\_counts\_0831-1129.xlsx | First count / Recount | Recount is filled only where the first count did not match the system. The recount is the verified count. |
|   | Class | A, B, C by usage. V = vault item. |
| dc\_labor\_hours\_by\_week.xlsx | Hours columns | Regular, overtime and agency are hours worked. PTO / holiday is hours paid, not worked. |

## cycle\_counts\_0831-1129.xlsx

[Open the file](inputs/cycle_counts_0831-1129.xlsx) · Excel workbook, 104 KB

**Sheet: Counts**

| Count date | Location | Item no | Class | System qty | First count | Recount | Counted by |
|---|---|---|---|---|---|---|---|
| 2026-08-31 | C11-17-3 | 608871 | A | 781 | 781 |   | E187 |
| 2026-08-31 | C09-23-4 | 911994 | A | 248 | 248 |   | E240 |
| 2026-08-31 | F11-18-1 | 483075 | B | 255 | 255 |   | E231 |
| 2026-08-31 | J01-08-3 | 925257 | C | 45 | 44 | 44 | E240 |
| 2026-08-31 | E01-17-4 | 851323 | B | 269 | 269 |   | E187 |
| 2026-08-31 | A03-20-2 | 539339 | A | 718 | 718 |   | E240 |
| 2026-08-31 | D11-03-3 | 317776 | B | 369 | 369 |   | E187 |
| 2026-08-31 | A13-13-1 | 620349 | A | 189 | 189 |   | E231 |
| 2026-08-31 | V07-21-5 | 807876 | V | 39 | 39 |   | E240 |
| 2026-08-31 | A14-22-3 | 663778 | A | 89 | 89 |   | E240 |
| 2026-08-31 | A16-04-3 | 270667 | A | 90 | 90 |   | E240 |
| 2026-08-31 | A02-20-5 | 669594 | A | 594 | 594 |   | E214 |
| 2026-08-31 | D04-24-3 | 925419 | B | 271 | 271 |   | E240 |
| 2026-08-31 | F04-10-1 | 867704 | B | 125 | 125 |   | E214 |
| 2026-08-31 | E10-10-4 | 545132 | B | 314 | 316 | 316 | E214 |
| 2026-08-31 | F10-16-5 | 550807 | B | 269 | 269 |   | E214 |
| 2026-08-31 | F06-04-1 | 109706 | B | 178 | 178 |   | E187 |
| 2026-08-31 | J14-10-2 | 148771 | C | 101 | 91 | 101 | E187 |
| 2026-08-31 | D08-23-5 | 320657 | B | 50 | 50 |   | E187 |
| 2026-08-31 | D03-21-5 | 333891 | B | 320 | 320 |   | E240 |
| 2026-08-31 | B08-03-4 | 663947 | A | 131 | 131 |   | E231 |
| 2026-08-31 | F17-16-2 | 447524 | B | 37 | 37 |   | E231 |
| 2026-08-31 | B03-02-2 | 587818 | A | 816 | 816 |   | E231 |
| 2026-08-31 | K02-21-4 | 776837 | C | 70 | 70 |   | E214 |
| 2026-08-31 | V06-14-4 | 677340 | V | 77 | 77 |   | E187 |
| 2026-08-31 | D10-08-4 | 485297 | B | 224 | 224 |   | E231 |
| 2026-08-31 | A15-15-3 | 218564 | A | 340 | 337 | 337 | E240 |
| 2026-08-31 | E02-13-1 | 396610 | B | 394 | 394 |   | E231 |
| 2026-08-31 | J14-12-5 | 672086 | C | 12 | 10 | 10 | E187 |
| 2026-08-31 | B15-10-3 | 481876 | A | 134 | 134 |   | E240 |
| 2026-08-31 | V11-13-2 | 367133 | V | 83 | 83 |   | E214 |
| 2026-08-31 | G01-13-5 | 903138 | C | 200 | 190 | 190 | E187 |
| 2026-08-31 | F06-20-2 | 443836 | B | 141 | 141 |   | E240 |
| 2026-08-31 | F08-19-2 | 445884 | B | 356 | 356 |   | E240 |
| 2026-08-31 | H16-22-3 | 622451 | C | 169 | 169 |   | E240 |
| 2026-08-31 | C09-01-1 | 183062 | A | 192 | 192 |   | E240 |
| 2026-08-31 | E06-09-3 | 943864 | B | 196 | 196 |   | E231 |
| 2026-08-31 | H17-10-4 | 145489 | C | 195 | 195 |   | E231 |
| 2026-08-31 | A18-03-2 | 103435 | A | 566 | 566 |   | E231 |
| 2026-08-31 | J04-05-4 | 207051 | C | 186 | 186 |   | E231 |
| 2026-08-31 | D13-17-5 | 208927 | B | 247 | 244 | 244 | E231 |
| 2026-08-31 | A12-03-4 | 362245 | A | 781 | 781 |   | E240 |
| 2026-09-01 | B17-01-1 | 841429 | A | 410 | 410 |   | E187 |
| 2026-09-01 | B11-06-5 | 894165 | A | 855 | 855 |   | E187 |
| 2026-09-01 | K18-09-4 | 247306 | C | 38 | 44 | 44 | E231 |
| 2026-09-01 | E03-13-2 | 770621 | B | 283 | 284 | 283 | E214 |
| 2026-09-01 | F15-24-5 | 717950 | B | 186 | 192 | 192 | E214 |
| 2026-09-01 | E13-05-1 | 813584 | B | 122 | 122 |   | E214 |
| 2026-09-01 | C09-20-2 | 947432 | A | 467 | 467 |   | E214 |
| 2026-09-01 | C04-01-3 | 103435 | A | 670 | 670 |   | E214 |
| 2026-09-01 | B14-19-1 | 440792 | A | 475 | 475 |   | E214 |
| 2026-09-01 | B13-14-3 | 789297 | A | 718 | 711 | 711 | E231 |
| 2026-09-01 | F04-02-3 | 352696 | B | 57 | 57 |   | E214 |
| 2026-09-01 | C07-02-1 | 284099 | A | 283 | 283 |   | E231 |
| 2026-09-01 | A12-09-1 | 647972 | A | 147 | 147 |   | E187 |
| 2026-09-01 | A12-01-1 | 357205 | A | 144 | 144 |   | E187 |
| 2026-09-01 | H08-21-2 | 646190 | C | 56 | 56 |   | E187 |
| 2026-09-01 | K11-23-5 | 873509 | C | 36 | 36 |   | E240 |
| 2026-09-01 | V07-15-1 | 497988 | V | 82 | 82 |   | E240 |

… (2,653 more rows in the original file)

## dc\_labor\_hours\_by\_week.xlsx

[Open the file](inputs/dc_labor_hours_by_week.xlsx) · Excel workbook, 9 KB

**Sheet: Hours**

| Distribution center hours by department |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Payroll weeks ending 09/06/2026 through 11/29/2026. Agency hours from weekly timesheets. |   |   |   |   |   |   |
| Week ending | Dept | Dept name | Regular hrs worked | Overtime hrs worked | Agency hrs worked | PTO / holiday hrs paid |
| 2026-09-06 | 410 | Receiving | 196.25 | 6.75 | 0 | 8 |
| 2026-09-06 | 420 | Putaway &amp; Replenishment | 204.75 | 9.75 | 13.75 | 8 |
| 2026-09-06 | 430 | Order Picking | 176.25 | 5 | 44.75 | 40 |
| 2026-09-06 | 440 | Pack &amp; Ship | 118 | 2.75 | 20 | 0 |
| 2026-09-06 | 445 | Route Loading | 55.75 | 2.5 | 0 | 0 |
| 2026-09-06 | 450 | Inventory Control | 115 | 2.75 | 0 | 16 |
| 2026-09-06 | 460 | Warehouse Supervision | 160.5 | 0 | 0 | 16 |
| 2026-09-06 | 470 | Route Drivers | 404 | 16.25 | 0 | 0 |
| 2026-09-13 | 410 | Receiving | 144.25 | 7 | 0 | 64 |
| 2026-09-13 | 420 | Putaway &amp; Replenishment | 160 | 11.25 | 15 | 56 |
| 2026-09-13 | 430 | Order Picking | 142.75 | 4 | 37.25 | 64 |
| 2026-09-13 | 440 | Pack &amp; Ship | 99 | 2.5 | 15.5 | 72 |
| 2026-09-13 | 445 | Route Loading | 46.75 | 1.75 | 0 | 16 |
| 2026-09-13 | 450 | Inventory Control | 91.75 | 5.75 | 0 | 24 |
| 2026-09-13 | 460 | Warehouse Supervision | 128.5 | 0 | 0 | 48 |
| 2026-09-13 | 470 | Route Drivers | 313.5 | 9.75 | 0 | 120 |
| 2026-09-20 | 410 | Receiving | 193 | 9.5 | 0 | 16 |
| 2026-09-20 | 420 | Putaway &amp; Replenishment | 200 | 8.75 | 21.25 | 0 |
| 2026-09-20 | 430 | Order Picking | 176.75 | 13 | 44.5 | 0 |
| 2026-09-20 | 440 | Pack &amp; Ship | 121 | 6.75 | 21 | 24 |
| 2026-09-20 | 445 | Route Loading | 60.5 | 2.5 | 0 | 0 |
| 2026-09-20 | 450 | Inventory Control | 108.75 | 4.75 | 0 | 8 |
| 2026-09-20 | 460 | Warehouse Supervision | 153.5 | 0 | 0 | 0 |
| 2026-09-20 | 470 | Route Drivers | 393.25 | 14.25 | 0 | 8 |
| 2026-09-27 | 410 | Receiving | 184.25 | 7.25 | 0 | 40 |
| 2026-09-27 | 420 | Putaway &amp; Replenishment | 212.25 | 10 | 14.25 | 0 |
| 2026-09-27 | 430 | Order Picking | 182.5 | 9.25 | 33 | 8 |
| 2026-09-27 | 440 | Pack &amp; Ship | 119 | 4 | 16 | 8 |
| 2026-09-27 | 445 | Route Loading | 57.75 | 1.75 | 0 | 16 |
| 2026-09-27 | 450 | Inventory Control | 116.75 | 4 | 0 | 0 |
| 2026-09-27 | 460 | Warehouse Supervision | 159 | 0 | 0 | 8 |
| 2026-09-27 | 470 | Route Drivers | 399.5 | 16.5 | 0 | 0 |
| 2026-10-04 | 410 | Receiving | 185.25 | 10.25 | 0 | 8 |
| 2026-10-04 | 420 | Putaway &amp; Replenishment | 208 | 6.5 | 13.75 | 16 |
| 2026-10-04 | 430 | Order Picking | 173.75 | 10 | 24 | 16 |
| 2026-10-04 | 440 | Pack &amp; Ship | 109 | 2.75 | 17 | 0 |
| 2026-10-04 | 445 | Route Loading | 50.75 | 3 | 0 | 24 |
| 2026-10-04 | 450 | Inventory Control | 108.75 | 5.25 | 0 | 0 |
| 2026-10-04 | 460 | Warehouse Supervision | 156.5 | 0 | 0 | 40 |
| 2026-10-04 | 470 | Route Drivers | 370.25 | 22.75 | 0 | 0 |
| 2026-10-11 | 410 | Receiving | 183.75 | 10 | 0 | 8 |
| 2026-10-11 | 420 | Putaway &amp; Replenishment | 194.75 | 12 | 22.25 | 0 |
| 2026-10-11 | 430 | Order Picking | 176.75 | 4.75 | 36.25 | 8 |
| 2026-10-11 | 440 | Pack &amp; Ship | 115.5 | 6.5 | 15 | 8 |
| 2026-10-11 | 445 | Route Loading | 55.25 | 2.25 | 0 | 24 |
| 2026-10-11 | 450 | Inventory Control | 109.5 | 6.75 | 0 | 24 |
| 2026-10-11 | 460 | Warehouse Supervision | 162 | 0 | 0 | 8 |
| 2026-10-11 | 470 | Route Drivers | 374.5 | 21.75 | 0 | 8 |
| 2026-10-18 | 410 | Receiving | 192.25 | 7.25 | 0 | 0 |
| 2026-10-18 | 420 | Putaway &amp; Replenishment | 204.5 | 9.5 | 23.75 | 8 |
| 2026-10-18 | 430 | Order Picking | 186.5 | 16 | 26 | 0 |
| 2026-10-18 | 440 | Pack &amp; Ship | 107.5 | 12.25 | 21.75 | 24 |
| 2026-10-18 | 445 | Route Loading | 58.75 | 1 | 0 | 0 |
| 2026-10-18 | 450 | Inventory Control | 114.25 | 5.5 | 0 | 0 |
| 2026-10-18 | 460 | Warehouse Supervision | 159 | 0 | 0 | 8 |
| 2026-10-18 | 470 | Route Drivers | 383 | 20.25 | 0 | 16 |
| 2026-10-25 | 410 | Receiving | 188 | 3 | 0 | 40 |

… (47 more rows in the original file)

## measures\_session\_notes\_2026-12-03.docx

[Open the file](inputs/measures_session_notes_2026-12-03.docx) · Word document, 38 KB

#### Distribution measures: working session notes

Cibolo Ridge Animal Health Supply, DC conference room  
Thursday, December 3, 2026, 1:00 to 2:40 p.m.  
Notes by Soo-ah Ryan, Olmos Data Partners

##### In the room

| Theresa Jacobs  | VP Operations                                        |
|-----------------|------------------------------------------------------|
| Vincent Coleman | Distribution Manager                                 |
| Paul Wheeler    | Receiving and Putaway Supervisor                     |
| Terry Lynch     | Outbound Supervisor (pick, pack, load)               |
| Yolanda Reyes   | Route Fleet Supervisor; also handles the UPS account |
| Amy Burke       | Inventory Control Lead                               |
| Marvin Morris   | Purchasing Manager                                   |
| Liam Hunter     | Customer Service Manager                             |

##### Why we are doing this

Theresa: every department has its own number and they do not agree. Customer Service says deliveries run about 90 percent on time, the fleet says 97. She wants eight measures, one definition each, reviewed every Tuesday at 8:30, starting January 5.

##### The eight

On-time shipping, on-time delivery, line fill, order accuracy, perfect order, dock-to-stock, inventory record accuracy, lines per outbound labor hour. Cost per order was raised and dropped for now; Finance does not close by week.

##### What we settled

- Weeks run Monday to Sunday. Everything outbound goes in the week the order shipped. Receipts go by arrival date, counts by count date.

- On-time shipping runs against the cutoff rules in the standards book. The clock starts at release, not entry. Terry: holds are not the floor's doing. Shipping early counts as on time.

- On-time delivery is against the promised date, by the day, not the hour. No delivery scan counts as a miss. Yolanda agreed to that, since it is the only way scans get fixed. She wants trucks and parcel shown separately as well as together.

- Will-call and manufacturer drop shipments stay out of both on-time measures. We do not control when a customer walks in, and drops never touch our floor.

- Line fill is lines shipped in full on the first shipment over lines the customer still wanted at release, so cancelled lines come out. Marvin asked to take out items on manufacturer allocation. Liam: the clinic does not care why. They stay in. Will-call counts here, drop shipments do not.

- Order accuracy covers everything that leaves our floor, including will-call and backorder releases. An order with a claim coded WRONG ITEM, WRONG QTY, PACK DAMAGE, WRONG LABEL or SHORT DATE is a bad order. Two claims on one order is still one bad order. The other codes are not the warehouse's.

- Perfect order: delivered on time, complete on the first shipment, no warehouse-coded claim. Same orders as on-time delivery.

- Backorder releases (the -1 orders) stay out of on-time shipping, on-time delivery, line fill and perfect order. The original order already took the hit.

- Dock-to-stock is the percent of PO receipts put away inside the standard for their storage class, from arrival to last scan. Paul wants ambient, cooler and vault each on their own line, plus the total. Customer returns stay out.

- Inventory record accuracy is the percent of locations counted that are within the book's tolerance for the class. Amy: use the recount where there is one. A miscount is not an inventory error.

- Lines per labor hour is all lines shipped off our floor (will-call and backorder releases included) over hours worked in picking, pack and ship, and route loading. Agency and overtime hours count. Supervision, inventory control and drivers do not.

##### Baseline

- Thirteen weeks, August 31 through November 29.

- Yolanda asked to drop the week of October 12, when trucks 4 and 7 were both in the shop and those routes ran a day behind. Theresa: leave it in and put a note on it. Same for short weeks (Labor Day, Thanksgiving) and for November 9 to 22, when two vaccine makers had us on allocation.

##### Targets

- Theresa: one target per measure, and one for each of the truck/parcel and storage class lines. A target is where we will be by June 30, 2027.

- No target sits below a service level we already publish in the standards book.

- She does not want numbers off a slide. If we have held it for four weeks running, it is fair to ask for it. If we have not, write down what gets us there.

- Perfect order has to make sense next to the measures that feed it.

- Red means the owner brings the cause and the fix to the Tuesday meeting. She does not want a light that is red every week from noise, or one that never comes on. Vincent sets the trip points.

- One named owner per measure, from the people in this room. Vincent to assign.

##### Parked for phase 2

- Time on hold (entry to release). Liam wants to see it.

- Orders where nothing was in stock. Customer Service substitutes or cancels those before release, so they are not in the extract.

- Cost per order and cost per stop.

##### Next

- Soo-ah pulls the extracts and issues the setup template by December 9.

- Vincent completes the template. Theresa signs the Register and Targets pages December 16.

- Soo-ah builds and tests against the baseline weeks December 17 to 30. First live review January 5, 2027.

## order\_claims\_log.xlsx

[Open the file](inputs/order_claims_log.xlsx) · Excel workbook, 16 KB

**Sheet: Claims**

| Order claims log - Customer Service |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Claims reported 08/31/2026 through 12/07/2026 |   |   |   |   |   |   |   |
| Claim no | Reported | Order no | Cust no | Claim code | Lines affected | Comment | Resolution |
| C26-3318 | 2026-08-31 | SO620411 | 11419 | PACK DAMAGE | 1 | Loose in tote, caps cracked | Reship |
| C26-3319 | 2026-08-31 | SO620880 | 14266 | WRONG QTY | 1 | Over 1 bx, will keep + bill | Bill customer |
| C26-3320 | 2026-08-31 | SO620915 | 15787 | WRONG QTY | 2 | Rec'd 2 cs, ordered 1 | Reship |
| C26-3321 | 2026-08-31 | SO621174 | 10799 | PACK DAMAGE | 2 | Bottle leaked, no divider | Reship |
| C26-3322 | 2026-08-31 | SO621219 | 13885 | WRONG ITEM | 3 | Sent 10 mL, ordered 50 mL | Reship |
| C26-3323 | 2026-08-31 | SO621856 | 15295 | CUST ERROR | 1 | Dup order by front desk | RMA |
| C26-3324 | 2026-09-01 | SO621485 | 17036 | CUST ERROR | 3 | Ordered wrong size, RMA | RMA |
| C26-3325 | 2026-09-01 | SO621861 | 15622 | WRONG QTY | 1 | Short 1 bx, pack slip shows full | Credit |
| C26-3326 | 2026-09-01 | SO621939 | 12513 | CUST ERROR | 2 | Dup order by front desk | RMA |
| C26-3327 | 2026-09-01 | SO621998 | 14166 | CUST ERROR | 1 | No longer needed | RMA |
| C26-3328 | 2026-09-01 | SO622411 | 18213 | WRONG QTY | 2 | Short 1 bx, pack slip shows full | Credit |
| C26-3329 | 2026-09-02 | SO622581 | 17003 | WRONG QTY | 3 | Short 1 btl, credit only | Credit |
| C26-3330 | 2026-09-03 | SO622897 | 10966 | WRONG QTY | 3 | Short 1 bx, pack slip shows full | Credit |
| C26-3331 | 2026-09-04 | SO619182-1 | 18864 | SHORT DATE | 1 | Vaccine dated &lt; 90 days | Credit |
| C26-3332 | 2026-09-04 | SO621077-1 | 12154 | WRONG QTY | 2 | Rec'd 2 cs, ordered 1 | Reship |
| C26-3333 | 2026-09-04 | SO621403 | 18485 | CUST ERROR | 2 | Ordered wrong size, RMA | RMA |
| C26-3334 | 2026-09-04 | SO621734 | 17242 | PACK DAMAGE | 1 | Loose in tote, caps cracked | Reship |
| C26-3335 | 2026-09-04 | SO621817 | 13237 | WRONG QTY | 2 | Short 1 btl, credit only | Credit |
| C26-3336 | 2026-09-04 | SO621981 | 17225 | CUST ERROR | 1 | Dup order by front desk | RMA |
| C26-3337 | 2026-09-04 | SO622221 | 12154 | PRICE | 2 | Promo not applied | Credit |
| C26-3338 | 2026-09-08 | SO620409-1 | 12376 | WRONG QTY | 1 | Short 2 ea | Reship |
| C26-3339 | 2026-09-08 | SO620409-1 | 12376 | WRONG QTY | 2 | Rec'd 2 cs, ordered 1 | Reship |
| C26-3340 | 2026-09-08 | SO620968 | 17563 | CUST ERROR | 2 | No longer needed | RMA |
| C26-3341 | 2026-09-08 | SO621715-1 | 11000 | CUST ERROR | 1 | Dup order by front desk | RMA |
| C26-3342 | 2026-09-08 | SO621796 | 15983 | WRONG ITEM | 1 | Wrong strength tabs | Credit |
| C26-3343 | 2026-09-08 | SO621912 | 10280 | CUST ERROR | 1 | No longer needed | RMA |
| C26-3344 | 2026-09-08 | SO622254 | 15807 | WRONG QTY | 3 | Rec'd 2 cs, ordered 1 | Reship |
| C26-3345 | 2026-09-08 | SO622411 | 18213 | WRONG QTY | 2 | Rec'd 2 cs, ordered 1 | Credit |
| C26-3346 | 2026-09-08 | SO622496 | 11479 | WRONG ITEM | 3 | Sent 10 mL, ordered 50 mL | Reship |
| C26-3347 | 2026-09-08 | SO622613 | 11996 | SHORT DATE | 1 | Exp Jan 27, newer lot on shelf | Credit |
| C26-3348 | 2026-09-08 | SO622627 | 10799 | WRONG QTY | 1 | Short 1 bx, pack slip shows full | Credit |
| C26-3349 | 2026-09-08 | SO622863 | 14274 | CUST ERROR | 1 | Dup order by front desk | RMA |
| C26-3350 | 2026-09-08 | SO623031 | 14555 | PRICE | 2 | Contract price wrong | Credit |
| C26-3351 | 2026-09-09 | SO623033 | 15807 | WRONG QTY | 3 | Short 1 bx, pack slip shows full | Credit |
| C26-3352 | 2026-09-09 | SO623371 | 14190 | WRONG LABEL | 1 | Label for other location of same practice | Reship |
| C26-3353 | 2026-09-10 | SO623197 | 15889 | DEFECTIVE | 1 | Pump DOA, mfr RMA | Mfr RMA |
| C26-3354 | 2026-09-11 | SO623579 | 14839 | CUST ERROR | 2 | No longer needed | RMA |
| C26-3355 | 2026-09-14 | SO623038 | 13577 | CUST ERROR | 2 | No longer needed | RMA |
| C26-3356 | 2026-09-14 | SO623303 | 15983 | PRICE | 2 | Promo not applied | Credit |
| C26-3357 | 2026-09-14 | SO623563 | 13577 | PRICE | 1 | Promo not applied | Credit |
| C26-3358 | 2026-09-15 | SO623696 | 11657 | CUST ERROR | 1 | Dup order by front desk | RMA |
| C26-3359 | 2026-09-15 | SO624253 | 16246 | WRONG QTY | 2 | Short 2 ea | Reship |
| C26-3360 | 2026-09-15 | SO624487 | 14996 | WRONG ITEM | 2 | Sent 22g needles, ordered 20g | Credit |
| C26-3361 | 2026-09-16 | SO622864 | 18012 | PACK DAMAGE | 3 | No ice pack, product warm | Reship |
| C26-3362 | 2026-09-16 | SO622864 | 18012 | WRONG QTY | 2 | Rec'd 2 cs, ordered 1 | Reship |
| C26-3363 | 2026-09-16 | SO623932 | 11144 | CUST ERROR | 1 | Ordered wrong size, RMA | RMA |
| C26-3364 | 2026-09-16 | SO624169 | 17561 | PACK DAMAGE | 2 | Loose in tote, caps cracked | Reship |
| C26-3365 | 2026-09-16 | SO624537 | 14915 | CARRIER DAMAGE | 2 | UPS dmg, claim filed | Reship / carrier claim |
| C26-3366 | 2026-09-16 | SO624662 | 12656 | WRONG QTY | 2 | Rec'd 2 cs, ordered 1 | Credit |
| C26-3367 | 2026-09-18 | SO622732-1 | 16679 | PRICE | 3 | Promo not applied | Credit |
| C26-3368 | 2026-09-18 | SO623821 | 14985 | PRICE | 1 | Contract price wrong | Credit |
| C26-3369 | 2026-09-18 | SO624131 | 11844 | PRICE | 1 | Billed freight, shd be free | Credit |
| C26-3370 | 2026-09-18 | SO624645 | 14209 | WRONG QTY | 1 | Short 1 btl, credit only | Credit |
| C26-3371 | 2026-09-18 | SO624999 | 10220 | PACK DAMAGE | 3 | Fluids box crushed under canned diet | Reship |
| C26-3372 | 2026-09-18 | SO625200 | 17785 | SHORT DATE | 1 | Exp Jan 27, newer lot on shelf | Credit |
| C26-3373 | 2026-09-21 | SO623273 | 15747 | CUST ERROR | 3 | No longer needed | RMA |
| C26-3374 | 2026-09-21 | SO624197 | 16906 | PRICE | 2 | Billed freight, shd be free | Credit |

… (185 more rows in the original file)

## orders\_shipped\_0831-1129.csv

[Open the file](inputs/orders_shipped_0831-1129.csv) · CSV table, 1.6 MB

| order\_no | order\_type | cust\_no | channel | entered\_at | released\_at | ship\_via | route | cold\_item | lines\_ordered | lines\_cancelled | lines\_shipped\_first | shipped\_at | promised\_date | delivered\_at |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SO621972 | STD | 15360 | WEB | 2026-08-28 22:47 | 2026-08-28 22:53 | WILL CALL |   | N | 1 | 0 | 1 | 2026-08-31 08:27 | 2026-08-31 | 2026-08-31 08:27 |
| SO621649 | STD | 12384 | WEB | 2026-08-27 12:37 | 2026-08-27 12:40 | DROP |   | N | 4 | 0 | 4 | 2026-08-31 11:11 | 2026-09-09 | 2026-09-03 12:59 |
| SO622114 | STD | 10411 | PHONE | 2026-08-31 11:24 | 2026-08-31 12:23 | UPS NDA |   | Y | 1 | 0 | 1 | 2026-08-31 13:03 | 2026-09-01 | 2026-09-01 17:21 |
| SO622090 | STD | 10499 | REP | 2026-08-31 09:56 | 2026-08-31 10:35 | WILL CALL |   | N | 2 | 0 | 2 | 2026-08-31 13:17 | 2026-08-31 | 2026-08-31 13:17 |
| SO622068 | STD | 13681 | WEB | 2026-08-31 09:02 | 2026-08-31 09:26 | UPS GND |   | N | 8 | 0 | 8 | 2026-08-31 13:18 | 2026-09-02 | 2026-09-02 13:01 |
| SO621493 | STD | 15977 | PHONE | 2026-08-26 15:24 | 2026-08-26 16:06 | DROP |   | Y | 1 | 0 | 1 | 2026-08-31 13:25 | 2026-09-08 | 2026-09-04 11:23 |
| SO622076 | STD | 10329 | REP | 2026-08-31 09:16 | 2026-08-31 09:51 | WILL CALL |   | N | 13 | 0 | 13 | 2026-08-31 13:26 | 2026-08-31 | 2026-08-31 13:26 |
| SO618789-1 | BO | 13718 | SYS | 2026-08-12 08:34 | 2026-08-31 10:30 | UPS GND |   | N | 4 | 0 | 4 | 2026-08-31 13:32 | 2026-09-02 | 2026-09-02 13:12 |
| SO620482 | STD | 15916 | WEB | 2026-08-20 17:06 | 2026-08-20 17:19 | DROP |   | N | 1 | 0 | 1 | 2026-08-31 13:32 | 2026-09-01 | 2026-09-04 12:06 |
| SO622015 | STD | 18811 | WEB | 2026-08-30 18:39 | 2026-08-30 19:03 | UPS GND |   | N | 13 | 0 | 13 | 2026-08-31 13:32 | 2026-09-02 | 2026-09-02 09:49 |
| SO621933 | STD | 12829 | REP | 2026-08-28 16:16 | 2026-08-28 16:46 | UPS GND |   | N | 9 | 0 | 9 | 2026-08-31 13:35 | 2026-09-02 | 2026-09-02 10:56 |
| SO621958 | STD | 18886 | WEB | 2026-08-28 18:00 | 2026-08-28 18:24 | WILL CALL |   | Y | 1 | 0 | 1 | 2026-08-31 13:40 | 2026-08-31 | 2026-08-31 13:40 |
| SO622006 | STD | 14988 | WEB | 2026-08-30 13:30 | 2026-08-30 13:43 | WILL CALL |   | N | 4 | 0 | 4 | 2026-08-31 13:47 | 2026-08-31 | 2026-08-31 13:47 |
| SO622070 | STD | 16583 | WEB | 2026-08-31 09:03 | 2026-08-31 09:05 | UPS GND |   | N | 7 | 0 | 7 | 2026-08-31 13:51 | 2026-09-02 | 2026-09-02 13:01 |
| SO622119 | STD | 18624 | WEB | 2026-08-31 11:32 | 2026-08-31 11:54 | UPS NDA |   | Y | 8 | 0 | 8 | 2026-08-31 13:58 | 2026-09-01 | 2026-09-01 11:09 |
| SO621944 | STD | 14446 | WEB | 2026-08-28 16:42 | 2026-08-28 16:57 | UPS NDA |   | Y | 3 | 0 | 3 | 2026-08-31 14:00 | 2026-09-01 | 2026-09-01 10:33 |
| SO622060 | STD | 12902 | WEB | 2026-08-31 08:50 | 2026-08-31 08:58 | UPS GND |   | N | 3 | 0 | 3 | 2026-08-31 14:00 | 2026-09-01 | 2026-09-01 14:13 |
| SO621830 | STD | 14458 | WEB | 2026-08-28 11:16 | 2026-08-28 11:18 | UPS NDA |   | Y | 3 | 0 | 3 | 2026-08-31 14:04 | 2026-09-01 | 2026-09-01 15:20 |
| SO621736 | STD | 12344 | PHONE | 2026-08-27 17:10 | 2026-08-27 17:43 | UPS NDA |   | Y | 8 | 0 | 8 | 2026-08-31 14:07 | 2026-09-01 | 2026-09-01 10:56 |
| SO619289-1 | BO | 12061 | SYS | 2026-08-14 07:58 | 2026-08-31 12:28 | UPS GND |   | N | 5 | 0 | 5 | 2026-08-31 14:10 | 2026-09-02 | 2026-09-02 10:46 |
| SO621436 | STD | 15273 | EDI | 2026-08-26 13:12 | 2026-08-26 13:32 | WILL CALL |   | Y | 3 | 0 | 3 | 2026-08-31 14:15 | 2026-08-26 | 2026-08-31 14:15 |
| SO621627 | STD | 17896 | WEB | 2026-08-27 11:40 | 2026-08-27 11:52 | UPS NDA |   | Y | 5 | 1 | 4 | 2026-08-31 14:15 | 2026-08-28 | 2026-09-01 12:18 |
| SO621988 | STD | 12177 | WEB | 2026-08-29 15:56 | 2026-08-29 16:12 | UPS GND |   | N | 12 | 0 | 12 | 2026-08-31 14:17 | 2026-09-02 | 2026-09-02 17:57 |
| SO621948 | STD | 14209 | PHONE | 2026-08-28 17:03 | 2026-08-28 17:56 | UPS GND |   | N | 1 | 0 | 1 | 2026-08-31 14:18 | 2026-09-01 | 2026-09-01 14:50 |
| SO621720 | STD | 17872 | WEB | 2026-08-27 16:09 | 2026-08-27 16:32 | UPS NDA |   | Y | 1 | 0 | 1 | 2026-08-31 14:21 | 2026-09-01 | 2026-09-01 17:38 |
| SO621719 | STD | 13718 | REP | 2026-08-27 16:06 | 2026-08-27 16:59 | UPS NDA |   | Y | 1 | 0 | 1 | 2026-08-31 14:24 | 2026-09-01 | 2026-09-01 11:53 |
| SO621181-1 | BO | 12177 | SYS | 2026-08-25 13:07 | 2026-08-31 09:16 | UPS GND |   | N | 2 | 0 | 2 | 2026-08-31 14:28 | 2026-09-01 | 2026-09-01 12:18 |
| SO622108 | STD | 16765 | EDI | 2026-08-31 11:09 | 2026-08-31 11:31 | UPS GND |   | N | 13 | 0 | 13 | 2026-08-31 14:30 | 2026-09-01 | 2026-09-01 14:28 |
| SO621918 | STD | 18481 | PHONE | 2026-08-28 15:33 | 2026-08-28 16:33 | UPS GND |   | N | 5 | 0 | 5 | 2026-08-31 14:33 | 2026-09-02 | 2026-09-02 10:39 |
| SO622142 | STD | 13890 | WEB | 2026-08-31 12:17 | 2026-08-31 12:34 | UPS GND |   | N | 9 | 0 | 9 | 2026-08-31 14:34 | 2026-09-02 | 2026-09-02 15:43 |
| SO621827 | STD | 15924 | PHONE | 2026-08-28 11:07 | 2026-08-28 11:12 | UPS NDA |   | Y | 11 | 0 | 11 | 2026-08-31 14:35 | 2026-09-01 | 2026-09-01 16:31 |
| SO621974 | STD | 13718 | WEB | 2026-08-28 22:56 | 2026-08-28 23:11 | UPS NDA |   | Y | 4 | 0 | 4 | 2026-08-31 14:38 | 2026-09-01 | 2026-09-01 09:12 |
| SO622012 | STD | 16765 | WEB | 2026-08-30 16:27 | 2026-08-30 16:52 | UPS GND |   | N | 4 | 0 | 4 | 2026-08-31 14:40 | 2026-09-02 | 2026-09-02 09:37 |
| SO621899 | STD | 18240 | WEB | 2026-08-28 14:50 | 2026-08-28 14:56 | UPS NDA |   | Y | 15 | 0 | 15 | 2026-08-31 14:41 | 2026-09-01 | 2026-09-01 14:27 |
| SO622031 | STD | 15717 | REP | 2026-08-31 07:25 | 2026-08-31 08:19 | UPS GND |   | N | 8 | 0 | 8 | 2026-08-31 14:44 | 2026-09-02 | 2026-09-02 17:01 |
| SO621824 | STD | 13327 | WEB | 2026-08-28 10:54 | 2026-08-28 11:03 | UPS GND |   | N | 2 | 0 | 2 | 2026-08-31 14:48 | 2026-09-01 | 2026-09-02 10:42 |
| SO621154 | STD | 17445 | REP | 2026-08-25 11:44 | 2026-08-25 11:52 | DROP |   | N | 2 | 0 | 2 | 2026-08-31 14:49 | 2026-09-04 | 2026-09-02 10:52 |
| SO621847 | STD | 18799 | WEB | 2026-08-28 12:15 | 2026-08-28 12:20 | UPS NDA |   | Y | 2 | 0 | 2 | 2026-08-31 14:52 | 2026-09-01 | 2026-09-01 10:07 |
| SO622098 | STD | 13433 | EDI | 2026-08-31 10:31 | 2026-08-31 10:55 | UPS GND |   | N | 11 | 0 | 11 | 2026-08-31 14:56 | 2026-09-02 | 2026-09-02 14:11 |
| SO622057 | STD | 12305 | WEB | 2026-08-31 08:38 | 2026-08-31 08:48 | UPS GND |   | N | 1 | 0 | 1 | 2026-08-31 15:01 | 2026-09-01 | 2026-09-01 09:41 |
| SO622175 | STD | 10687 | WEB | 2026-08-31 13:13 | 2026-08-31 13:27 | UPS GND |   | N | 5 | 0 | 5 | 2026-08-31 15:05 | 2026-09-01 | 2026-09-01 10:42 |
| SO622120 | STD | 17872 | REP | 2026-08-31 11:41 | 2026-08-31 12:25 | UPS GND |   | N | 24 | 0 | 24 | 2026-08-31 15:06 | 2026-09-01 | 2026-09-01 15:23 |
| SO622043 | STD | 15717 | WEB | 2026-08-31 07:41 | 2026-08-31 08:02 | UPS NDA |   | Y | 3 | 0 | 3 | 2026-08-31 15:07 | 2026-09-01 | 2026-09-01 13:18 |
| SO620719 | STD | 17242 | WEB | 2026-08-21 16:34 | 2026-08-21 16:43 | DROP |   | N | 2 | 0 | 2 | 2026-08-31 15:10 | 2026-09-02 | 2026-09-04 16:50 |
| SO621874 | STD | 16371 | WEB | 2026-08-28 13:11 | 2026-08-28 13:30 | UPS NDA |   | Y | 5 | 0 | 5 | 2026-08-31 15:10 | 2026-09-01 | 2026-09-01 13:30 |
| SO622112 | STD | 12540 | WEB | 2026-08-31 11:20 | 2026-08-31 11:30 | UPS GND |   | N | 3 | 0 | 3 | 2026-08-31 15:10 | 2026-09-02 | 2026-09-02 11:24 |
| SO622182 | STD | 18491 | WEB | 2026-08-31 13:21 | 2026-08-31 13:37 | UPS GND |   | N | 19 | 0 | 19 | 2026-08-31 15:13 | 2026-09-01 | 2026-09-01 13:40 |
| SO621791 | STD | 16906 | WEB | 2026-08-28 08:26 | 2026-08-28 08:38 | UPS NDA |   | Y | 3 | 0 | 2 | 2026-08-31 15:24 | 2026-09-01 | 2026-09-01 17:08 |
| SO622122 | STD | 10774 | WEB | 2026-08-31 11:46 | 2026-08-31 11:55 | WILL CALL |   | N | 2 | 0 | 2 | 2026-08-31 15:26 | 2026-08-31 | 2026-08-31 15:26 |
| SO620801-1 | BO | 11900 | SYS | 2026-08-24 07:41 | 2026-08-31 08:15 | UPS GND |   | N | 1 | 0 | 1 | 2026-08-31 15:29 | 2026-09-01 | 2026-09-01 10:24 |
| SO621919 | STD | 14446 | PHONE | 2026-08-28 15:38 | 2026-08-28 16:04 | UPS GND |   | N | 5 | 0 | 5 | 2026-08-31 15:30 | 2026-09-02 | 2026-09-02 12:53 |
| SO621014-1 | BO | 13718 | SYS | 2026-08-24 16:46 | 2026-08-31 11:07 | UPS NDA |   | Y | 1 | 0 | 1 | 2026-08-31 15:33 | 2026-09-01 | 2026-09-01 17:50 |
| SO622153 | STD | 17055 | EDI | 2026-08-31 12:41 | 2026-08-31 12:44 | UPS GND |   | N | 6 | 0 | 6 | 2026-08-31 15:34 | 2026-09-01 | 2026-09-01 11:16 |
| SO622155 | STD | 14691 | WEB | 2026-08-31 12:42 | 2026-08-31 12:59 | UPS NDA |   | Y | 13 | 0 | 7 | 2026-08-31 15:37 | 2026-09-01 | 2026-09-01 11:09 |
| SO621859 | STD | 10687 | WEB | 2026-08-28 12:33 | 2026-08-28 12:52 | UPS NDA |   | Y | 16 | 0 | 16 | 2026-08-31 15:39 | 2026-09-01 | 2026-09-03 11:12 |
| SO622151 | STD | 11932 | WEB | 2026-08-31 12:33 | 2026-08-31 12:45 | UPS GND |   | N | 4 | 0 | 4 | 2026-08-31 15:40 | 2026-09-02 | 2026-09-02 13:26 |
| SO621837 | STD | 10738 | WEB | 2026-08-28 11:46 | 2026-08-28 11:55 | UPS NDA |   | Y | 6 | 0 | 6 | 2026-08-31 15:43 | 2026-09-01 | 2026-09-01 10:08 |
| SO621952 | STD | 14215 | WEB | 2026-08-28 17:12 | 2026-08-28 17:30 | UPS NDA |   | Y | 7 | 0 | 7 | 2026-08-31 15:45 | 2026-09-01 | 2026-09-01 10:01 |
| SO621975 | STD | 10411 | WEB | 2026-08-29 08:20 | 2026-08-29 08:33 | UPS GND |   | N | 1 | 0 | 1 | 2026-08-31 15:45 | 2026-09-02 | 2026-09-02 11:21 |

… (14,076 more rows in the original file)

## receipts\_0831-1129.csv

[Open the file](inputs/receipts_0831-1129.csv) · CSV table, 139 KB

| receiver\_no | receipt\_type | ref\_no | vendor | storage\_class | lines | arrived\_at | checked\_in\_at | putaway\_done\_at |
|---|---|---|---|---|---|---|---|---|
| RC88411 | PO | PO42054 | Dorado Surgical | AMB | 19 | 2026-08-31 07:26 | 2026-08-31 08:56 | 2026-08-31 11:24 |
| RC88412 | PO | PO42976 | Trinity Vet Pharma | AMB | 11 | 2026-08-31 07:38 | 2026-08-31 09:06 | 2026-08-31 14:06 |
| RC88413 | PO | PO41512 | Westbrook Pharmacal | AMB | 10 | 2026-08-31 08:07 | 2026-08-31 09:02 | 2026-09-02 10:39 |
| RC88414 | PO | PO41408 | Dorado Surgical | VAULT | 1 | 2026-08-31 08:31 | 2026-08-31 09:26 | 2026-08-31 10:28 |
| RC88415 | PO | PO42752 | Trinity Vet Pharma | VAULT | 4 | 2026-08-31 09:01 | 2026-08-31 09:12 | 2026-08-31 11:01 |
| RC88416 | PO | PO43461 | Lakeland Parenterals | AMB | 7 | 2026-08-31 09:40 | 2026-08-31 12:01 | 2026-09-01 15:19 |
| RC88417 | PO | PO41615 | Gulf Syringe &amp; Needle | AMB | 9 | 2026-08-31 09:56 | 2026-08-31 10:53 | 2026-09-01 12:49 |
| RC88418 | PO | PO45891 | Trinity Vet Pharma | COOL | 15 | 2026-08-31 10:16 | 2026-08-31 10:34 | 2026-08-31 14:24 |
| RC88419 | PO | PO45615 | Norvale Animal Health | AMB | 21 | 2026-08-31 10:19 | 2026-08-31 10:50 | 2026-08-31 17:59 |
| RC88420 | PO | PO44606 | Keystone Diagnostics | AMB | 2 | 2026-08-31 10:28 | 2026-08-31 11:21 | 2026-08-31 13:48 |
| RC88421 | PO | PO43802 | Harmon Biologicals | AMB | 2 | 2026-08-31 10:54 | 2026-08-31 11:10 | 2026-08-31 17:47 |
| RC88422 | PO | PO40432 | Keystone Diagnostics | AMB | 2 | 2026-08-31 11:05 | 2026-08-31 12:16 | 2026-09-01 11:23 |
| RC88423 | PO | PO46261 | Prairie Nutrition | COOL | 6 | 2026-08-31 11:25 | 2026-08-31 11:37 | 2026-08-31 12:07 |
| RC88424 | PO | PO44619 | Dorado Surgical | AMB | 2 | 2026-08-31 11:31 | 2026-08-31 13:29 | 2026-08-31 17:37 |
| RC88425 | PO | PO45450 | Gulf Syringe &amp; Needle | VAULT | 7 | 2026-08-31 11:46 | 2026-08-31 12:04 | 2026-08-31 13:01 |
| RC88426 | PO | PO44803 | Westbrook Pharmacal | COOL | 12 | 2026-08-31 12:00 | 2026-08-31 12:24 | 2026-08-31 12:36 |
| RC88427 | RMA | RMA7320 | (customer return) | AMB | 3 | 2026-08-31 12:04 | 2026-08-31 12:44 | 2026-09-09 15:37 |
| RC88428 | PO | PO42250 | Beacon Orthopedic | COOL | 4 | 2026-08-31 12:08 | 2026-08-31 12:45 | 2026-08-31 14:04 |
| RC88429 | RMA | RMA7447 | (customer return) | AMB | 2 | 2026-08-31 13:12 | 2026-08-31 13:52 | 2026-09-08 12:06 |
| RC88430 | PO | PO43276 | Dorado Surgical | AMB | 3 | 2026-08-31 13:46 | 2026-08-31 16:10 | 2026-09-01 17:10 |
| RC88431 | PO | PO41933 | Norvale Animal Health | AMB | 8 | 2026-08-31 14:08 | 2026-08-31 15:08 | 2026-09-01 10:32 |
| RC88432 | PO | PO42884 | Redbird Pet Products | AMB | 2 | 2026-08-31 14:45 | 2026-08-31 15:59 | 2026-09-01 12:32 |
| RC88433 | PO | PO42801 | Harmon Biologicals | AMB | 4 | 2026-08-31 14:57 | 2026-08-31 17:26 | 2026-09-01 10:38 |
| RC88434 | RMA | RMA7629 | (customer return) | AMB | 2 | 2026-08-31 15:00 | 2026-08-31 15:40 | 2026-09-01 15:01 |
| RC88435 | PO | PO46404 | Redbird Pet Products | COOL | 6 | 2026-08-31 15:26 | 2026-08-31 15:40 | 2026-08-31 16:36 |
| RC88436 | PO | PO41686 | Dorado Surgical | AMB | 1 | 2026-09-01 07:26 | 2026-09-01 07:56 | 2026-09-02 07:32 |
| RC88437 | PO | PO42037 | Trinity Vet Pharma | VAULT | 4 | 2026-09-01 07:42 | 2026-09-01 08:28 | 2026-09-01 08:46 |
| RC88438 | PO | PO41660 | Redbird Pet Products | AMB | 2 | 2026-09-01 08:15 | 2026-09-01 09:34 | 2026-09-02 13:50 |
| RC88439 | PO | PO41545 | Trinity Vet Pharma | AMB | 9 | 2026-09-01 08:51 | 2026-09-01 10:41 | 2026-09-02 09:58 |
| RC88440 | PO | PO44493 | Beacon Orthopedic | AMB | 4 | 2026-09-01 08:52 | 2026-09-01 10:05 | 2026-09-01 16:22 |
| RC88441 | PO | PO43672 | Sandhill Compounding | AMB | 1 | 2026-09-01 08:59 | 2026-09-01 09:18 | 2026-09-01 14:52 |
| RC88442 | PO | PO43012 | Keystone Diagnostics | AMB | 1 | 2026-09-01 09:04 | 2026-09-01 11:20 | 2026-09-01 14:20 |
| RC88443 | PO | PO46657 | Redbird Pet Products | AMB | 16 | 2026-09-01 09:07 | 2026-09-01 11:32 | 2026-09-02 13:53 |
| RC88444 | PO | PO41312 | Harmon Biologicals | COOL | 1 | 2026-09-01 09:34 | 2026-09-01 10:23 | 2026-09-01 11:06 |
| RC88445 | PO | PO41296 | Lakeland Parenterals | AMB | 8 | 2026-09-01 10:09 | 2026-09-01 12:08 | 2026-09-01 13:27 |
| RC88446 | PO | PO46905 | Sandhill Compounding | AMB | 8 | 2026-09-01 10:22 | 2026-09-01 12:07 | 2026-09-01 18:22 |
| RC88447 | PO | PO41025 | Lakeland Parenterals | AMB | 16 | 2026-09-01 11:08 | 2026-09-01 13:15 | 2026-09-02 16:17 |
| RC88448 | PO | PO40594 | Sandhill Compounding | AMB | 4 | 2026-09-01 11:26 | 2026-09-01 12:27 | 2026-09-01 17:50 |
| RC88449 | PO | PO44416 | Lakeland Parenterals | AMB | 1 | 2026-09-01 11:27 | 2026-09-01 12:22 | 2026-09-02 11:21 |
| RC88450 | RMA | RMA7822 | (customer return) | AMB | 2 | 2026-09-01 13:18 | 2026-09-01 13:58 | 2026-09-08 11:30 |
| RC88451 | PO | PO41746 | Norvale Animal Health | AMB | 3 | 2026-09-01 13:23 | 2026-09-01 14:53 | 2026-09-02 12:15 |
| RC88452 | PO | PO40624 | Beacon Orthopedic | COOL | 7 | 2026-09-01 13:27 | 2026-09-01 13:41 | 2026-09-01 15:04 |
| RC88453 | PO | PO40769 | Lakeland Parenterals | COOL | 32 | 2026-09-01 13:27 | 2026-09-01 13:57 | 2026-09-01 15:03 |
| RC88454 | PO | PO43032 | Gulf Syringe &amp; Needle | AMB | 3 | 2026-09-01 13:50 | 2026-09-01 14:32 | 2026-09-02 11:44 |
| RC88455 | PO | PO43809 | Westbrook Pharmacal | COOL | 1 | 2026-09-01 14:21 | 2026-09-01 14:36 | 2026-09-01 15:28 |
| RC88456 | PO | PO46044 | Keystone Diagnostics | AMB | 4 | 2026-09-01 14:54 | 2026-09-01 16:55 | 2026-09-02 11:19 |
| RC88457 | PO | PO41738 | Harmon Biologicals | AMB | 5 | 2026-09-01 15:07 | 2026-09-01 16:19 | 2026-09-02 08:18 |
| RC88458 | PO | PO43197 | Sandhill Compounding | AMB | 2 | 2026-09-01 15:25 | 2026-09-01 17:37 | 2026-09-02 17:31 |
| RC88459 | PO | PO43034 | Prairie Nutrition | AMB | 6 | 2026-09-02 07:17 | 2026-09-02 09:03 | 2026-09-02 14:05 |
| RC88460 | PO | PO41651 | Redbird Pet Products | COOL | 3 | 2026-09-02 07:52 | 2026-09-02 08:42 | 2026-09-02 12:17 |
| RC88461 | PO | PO41332 | Gulf Syringe &amp; Needle | AMB | 7 | 2026-09-02 08:17 | 2026-09-02 08:35 | 2026-09-02 11:16 |
| RC88462 | PO | PO42457 | Redbird Pet Products | AMB | 13 | 2026-09-02 08:28 | 2026-09-02 10:36 | 2026-09-04 13:30 |
| RC88463 | PO | PO43081 | Prairie Nutrition | AMB | 2 | 2026-09-02 09:36 | 2026-09-02 10:30 | 2026-09-03 09:37 |
| RC88464 | RMA | RMA7884 | (customer return) | AMB | 1 | 2026-09-02 09:45 | 2026-09-02 10:25 | 2026-09-03 14:56 |
| RC88465 | PO | PO44933 | Beacon Orthopedic | AMB | 13 | 2026-09-02 09:53 | 2026-09-02 12:01 | 2026-09-03 13:32 |
| RC88466 | PO | PO44340 | Norvale Animal Health | AMB | 3 | 2026-09-02 11:48 | 2026-09-02 14:15 | 2026-09-03 16:36 |
| RC88467 | PO | PO40505 | Dorado Surgical | COOL | 8 | 2026-09-02 11:49 | 2026-09-02 12:34 | 2026-09-02 12:46 |
| RC88468 | PO | PO45316 | Trinity Vet Pharma | COOL | 13 | 2026-09-02 11:55 | 2026-09-02 12:05 | 2026-09-02 13:06 |
| RC88469 | PO | PO46499 | Sandhill Compounding | AMB | 14 | 2026-09-02 12:02 | 2026-09-02 12:33 | 2026-09-03 07:31 |

… (1,416 more rows in the original file)
