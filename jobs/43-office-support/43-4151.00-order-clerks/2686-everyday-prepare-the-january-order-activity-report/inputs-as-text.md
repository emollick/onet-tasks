# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## OD-14\_Monthly\_Order\_Activity\_Report\_Rev6.pdf

[Open the file](inputs/OD-14_Monthly_Order_Activity_Report_Rev6.pdf) · PDF, 64 KB

```
--- page 1 of 2 ---
Corliss Animal Health Supply  |  Distribution Operations
OD-14  Monthly Order Activity Report
Revision
Effective
Owner
Approved
Applies to
6
09/01/2025
Angela Fuller, Order Desk 
Supervisor, DC 14
Ingrid Simpson, Director of 
Customer Operations
Order desks at all 22 
DCs
1. Purpose and sources
The report tells Customer Operations and the DC manager how many orders the desk took, how well they were filled 
and shipped, and what went wrong. It covers one calendar month and is issued in the first week of the next.
Sources: OE4410 order extract, OE4475 open backorder list, the order adjustment log, order desk hours by pay code, 
and the monthly history workbook. All status is as of close of business on the last day of the month.
2. What counts as an order

Original orders. Sfx 00 of type SO, RU or DS. Sfx 01 and up are backorder releases against an order already counted. 
They are never new orders or new lines.

RA and IB. Left out of every measure in this report.

Orders received. Original orders, including those later cancelled, but not cancels coded DU. A duplicate was never a 
separate order.

Orders cancelled. Original orders with Stat CN and any reason but DU.

Net orders. Received less cancelled. Open and held orders are included.

Lines and booked dollars. Lines on net orders, less lines with LineSt CN. Booked dollars are QtyOrd x NetPrice on 
those lines, whether or not they have shipped.

Working days. Monday to Friday less company holidays (New Year's Day, Memorial Day, Independence Day, Labor 
Day, Thanksgiving, Christmas). Web and EDI orders received on other days count in the month's orders.
3. Service measures

Line fill rate. Stock lines filled / stock lines counted. Counted lines are the lines in section 2 on SO and RU orders 
with Stat SH or BO. A line is filled only if the full quantity went on the original shipment (QtyBO = 0). A partial is 
short. A later release or cancel of the backorder does not change the result.

Orders shipped complete. Of the same SO and RU orders, the share with every counted line filled.

On-time shipment. Of SO and RU originals with Stat SH, the share with ShipDt on or before PromShip. Orders with 
Stat BO are not in this measure; they show up in fill.

Open backorders. Every line on OE4475, whatever month it was ordered. Age is month-end date less OrdDt, in 
calendar days: 0-7, 8-14, 15-30, 31-60, 61 and over.
4. Order desk measures

Web + EDI share. Net orders on channels WB and ED / net orders.

Clerk-entered orders. Net orders with a clerk's user ID in EntBy.

Lines per desk hour. Lines on clerk-entered orders / hours on pay code 110. Other pay codes are not desk time.

Adjustments. Every entry on the log counts in the month it was reported, open or closed, whatever month the 
order was placed. Credits are those issued; open entries have none yet.

Order desk errors per 1,000. Adjustments coded E1 to E4 / clerk-entered orders x 1,000.
OD-14 Rev 6.   Page 1

--- page 2 of 2 ---
Group
Codes
Order desk
E1 Wrong item keyed; E2 Wrong quantity keyed; E3 Wrong account or ship-to; E4 Wrong price or 
contract
Warehouse
W1 Mispick; W2 Short in box
Carrier
C1 Damaged in transit; C2 Lost or late delivery; C3 Temperature in transit
Customer
K1 Customer ordered wrong item; K2 Customer no longer needs
Manufacturer
M1 Defective or short-dated
5. Targets, 2025 and 2026
Measure
Target
Web + EDI share of net orders
45.0% or more
Line fill rate
96.5% or more
Orders shipped complete
89.0% or more
On-time shipment
97.5% or more
Order desk errors per 1,000
8.0 or fewer
6. Layout

Highlights first, six bullets at most. Say what moved, by how much, and what drove it. Give a cause only where a 
code or a count in the files supports it.

Table 1 compares the month with the prior month and the same month last year. The other tables compare with 
the prior month where last month's report has the figure.

Tables 2 to 10 and the thirteen-month chart stay in the order and form of the last issued report. Requested extras 
go after Table 10 as Table 11.

Table 6 ranks items by short lines. Break ties by backordered dollars (QtyBO x NetPrice). Show the reason that 
accounts for most of the item's short lines.

Rates to one decimal. Compare rates in points, using the rounded figures. Compare counts and dollars in percent. 
Report dollars to the whole dollar.
7. Tie-outs before issue

Net orders, lines and booked dollars agree across Tables 1, 2 and 3.

Short lines agree across Tables 4 and 5. Adjustments agree between Tables 1 and 10.

Lines on OE4475 with an OrdDt in the month equal extract lines with LineSt BO.

The history workbook carries the same figures as Table 1.
OD-14 Rev 6.   Page 2
```

## OE4410\_Order\_Extract\_Jan2026.xlsx

[Open the file](inputs/OE4410_Order_Extract_Jan2026.xlsx) · Excel workbook, 1.1 MB

**Sheet: ORDHDR**

| OrderNo | Sfx | EntDt | EntTm | EntBy | Chan | Typ | CustNo | CustName | City | St | Cls | ShipVia | PromShip | ShipDt | Stat |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3168430 | 01 | 2026-01-12 | 05:30 | BOREL | WB | SO | 44287 | Prairie Animal Clinic - Marysville | Marysville | KS | MX | UPSG | 2026-01-12 | 2026-01-12 | SH |
| 3168546 | 01 | 2026-01-15 | 05:30 | BOREL | WB | SO | 43426 | Topeka Vet Clinic PA | Topeka | KS | MX | UPSG | 2026-01-15 | 2026-01-15 | SH |
| 3170250 | 01 | 2026-01-22 | 05:30 | BOREL | WB | SO | 45255 | Rolling Hills Veterinary Service - Emporia | Emporia | KS | MX | RTE | 2026-01-22 | 2026-01-22 | SH |
| 3171608 | 01 | 2026-01-30 | 05:30 | BOREL | WB | SO | 48957 | Countryside Vet Clinic PA - Beloit | Beloit | KS | MX | UPSG | 2026-01-30 | 2026-01-30 | SH |
| 3171791 | 01 | 2026-01-13 | 05:30 | BOREL | ED | SO | 40219 | Parkway Veterinary Hospital - El Dorado | El Dorado | KS | SA | RTE | 2026-01-13 | 2026-01-13 | SH |
| 3172392 | 01 | 2026-01-13 | 05:30 | BOREL | EM | SO | 40127 | Hays Horse &amp; Hound Vet | Hays | KS | EQ | RTE | 2026-01-13 | 2026-01-13 | SH |
| 3172428 | 01 | 2026-01-14 | 05:30 | BOREL | WB | SO | 46528 | Cross Timbers Animal Clinic - McPherson | McPherson | KS | MX | UPSG | 2026-01-14 | 2026-01-14 | SH |
| 3172514 | 01 | 2026-01-12 | 05:30 | BOREL | FX | SO | 48062 | Wichita Veterinary Service | Wichita | KS | MX | UPSG | 2026-01-12 | 2026-01-12 | SH |
| 3172738 | 01 | 2026-01-14 | 05:30 | BOREL | WB | SO | 45273 | Parkway Pet Clinic | Wichita | KS | SA | UPSG | 2026-01-14 | 2026-01-14 | SH |
| 3172867 | 01 | 2026-01-07 | 05:30 | BOREL | PH | SO | 47018 | Hutchinson Dairy LLC | Hutchinson | KS | DR | RTE | 2026-01-07 | 2026-01-07 | SH |
| 3173015 | 01 | 2026-01-13 | 05:30 | BOREL | WB | RU | 40411 | Four Corners Vet Clinic PA | Hastings | NE | MX | UPSG | 2026-01-13 | 2026-01-13 | SH |
| 3173048 | 01 | 2026-01-06 | 05:30 | BOREL | WB | SO | 46921 | Four Corners Veterinary Clinic - Abilene | Abilene | KS | MX | UPSG | 2026-01-06 | 2026-01-06 | SH |
| 3173251 | 01 | 2026-01-08 | 05:30 | BOREL | EM | SO | 48942 | Lindsborg Animal Clinic | Lindsborg | KS | MX | UPSG | 2026-01-08 | 2026-01-08 | SH |
| 3173280 | 01 | 2026-01-12 | 05:30 | BOREL | EM | SO | 45753 | Rolling Hills Animal Clinic - Manhattan | Manhattan | KS | MX | RTE | 2026-01-12 | 2026-01-12 | SH |
| 3173528 | 01 | 2026-01-09 | 05:30 | BOREL | ED | SO | 44793 | Garden City Animal Hospital | Garden City | KS | SA | UPSG | 2026-01-09 | 2026-01-09 | SH |
| 3173534 | 01 | 2026-01-08 | 05:30 | BOREL | WB | SO | 47915 | Cross Timbers Animal Clinic - Hastings | Hastings | NE | MX | RTE | 2026-01-08 | 2026-01-08 | SH |
| 3173614 | 01 | 2026-01-12 | 05:30 | BOREL | FX | SO | 48784 | Four Corners Animal Clinic - Grand Island | Grand Island | NE | MX | UPSG | 2026-01-12 | 2026-01-12 | SH |
| 3173684 | 01 | 2026-01-12 | 05:30 | BOREL | WB | SO | 48942 | Lindsborg Animal Clinic | Lindsborg | KS | MX | RTE | 2026-01-12 | 2026-01-12 | SH |
| 3173751 | 02 | 2026-01-05 | 05:30 | BOREL | PH | SO | 42406 | Salina Cattle &amp; Vet Supply | Salina | KS | LA | RTE | 2026-01-05 | 2026-01-05 | SH |
| 3173773 | 02 | 2026-01-13 | 05:30 | BOREL | EM | SO | 49069 | Cedar Street Pet Clinic - Broken Bow | Broken Bow | NE | SA | UPSG | 2026-01-13 | 2026-01-13 | SH |
| 3174046 | 01 | 2026-01-05 | 05:30 | BOREL | PH | SO | 44816 | Prairie Veterinary Service | Abilene | KS | MX | RTE | 2026-01-05 | 2026-01-05 | SH |
| 3174049 | 01 | 2026-01-14 | 05:30 | BOREL | PH | SO | 43351 | Rolling Hills Veterinary Service - Seneca | Seneca | KS | MX | UPSG | 2026-01-14 | 2026-01-14 | SH |
| 3174072 | 01 | 2026-01-07 | 05:30 | BOREL | WB | SO | 44182 | Abilene Feedyard | Abilene | KS | FY | RTE | 2026-01-07 | 2026-01-07 | SH |
| 3174165 | 01 | 2026-01-13 | 05:30 | BOREL | ED | SO | 42576 | Countryside Vet Clinic PA - Wichita | Wichita | KS | MX | UPSG | 2026-01-13 | 2026-01-13 | SH |
| 3174204 | 01 | 2026-01-15 | 05:30 | BOREL | PH | SO | 49524 | Triple T Cattle &amp; Vet Supply - Lamar | Lamar | CO | LA | UPSG | 2026-01-15 | 2026-01-15 | SH |
| 3174239 | 01 | 2026-01-08 | 05:30 | BOREL | EM | SO | 48664 | Larned Large Animal Service | Larned | KS | LA | UPSG | 2026-01-08 | 2026-01-08 | SH |
| 3174339 | 01 | 2026-01-15 | 05:30 | BOREL | EM | SO | 42202 | Beaver Crk Feedyard - Great Bend | Great Bend | KS | FY | RTE | 2026-01-15 | 2026-01-15 | SH |
| 3174383 | 01 | 2026-01-15 | 05:30 | BOREL | WB | SO | 48863 | Prairie Vet Clinic PA - Liberal | Liberal | KS | MX | UPSG | 2026-01-15 | 2026-01-15 | SH |
| 3174461 | 01 | 2026-01-21 | 05:30 | BOREL | WB | SO | 47080 | Cross Timbers Veterinary Service - Wichita | Wichita | KS | MX | UPSG | 2026-01-21 | 2026-01-21 | SH |
| 3174475 | 01 | 2026-01-19 | 05:30 | BOREL | PH | SO | 49489 | Sunup Dairy Farms | Ponca City | OK | DR | RTE | 2026-01-19 | 2026-01-19 | SH |
| 3174495 | 01 | 2026-01-14 | 05:30 | BOREL | ED | SO | 48212 | Companion Small Animal Clinic - El Dorado | El Dorado | KS | SA | UPSG | 2026-01-14 | 2026-01-14 | SH |
| 3174522 | 01 | 2026-01-21 | 05:30 | BOREL | EM | SO | 45606 | Pawnee Fork Cattle Feeders LLC | Emporia | KS | FY | RTE | 2026-01-21 | 2026-01-21 | SH |
| 3174549 | 01 | 2026-01-20 | 05:30 | BOREL | PH | SO | 48170 | Norton Veterinary Clinic | Norton | KS | MX | UPSG | 2026-01-20 | 2026-01-20 | SH |
| 3174579 | 01 | 2026-01-05 | 05:30 | BOREL | WB | SO | 41074 | Wray Veterinary Associates | Wray | CO | MX | UPSG | 2026-01-05 | 2026-01-05 | SH |
| 3174580 | 01 | 2026-01-02 | 05:30 | BOREL | WB | SO | 44578 | Companion Veterinary Hospital - Hutchinson | Hutchinson | KS | SA | UPSG | 2026-01-02 | 2026-01-02 | SH |
| 3174581 | 02 | 2026-01-06 | 05:30 | BOREL | WB | SO | 44232 | Four Corners Veterinary Service - Hutchinson | Hutchinson | KS | MX | RTE | 2026-01-06 | 2026-01-06 | SH |
| 3174676 | 01 | 2026-01-19 | 05:30 | BOREL | FX | SO | 49245 | Countryside Vet Clinic PA | Salina | KS | MX | UPSG | 2026-01-19 | 2026-01-19 | SH |
| 3174729 | 01 | 2026-01-13 | 05:30 | BOREL | WB | SO | 46976 | Westside Cat &amp; Dog Clinic | Russell | KS | SA | RTE | 2026-01-13 | 2026-01-13 | SH |
| 3174815 | 02 | 2026-01-09 | 05:30 | BOREL | PH | SO | 42392 | Guymon Veterinary Associates | Guymon | OK | MX | UPSG | 2026-01-09 | 2026-01-09 | SH |
| 3174845 | 01 | 2026-01-15 | 05:30 | BOREL | EM | SO | 48863 | Prairie Vet Clinic PA - Liberal | Liberal | KS | MX | UPSG | 2026-01-15 | 2026-01-15 | SH |
| 3174854 | 01 | 2026-01-15 | 05:30 | BOREL | WB | SO | 44287 | Prairie Animal Clinic - Marysville | Marysville | KS | MX | UPSG | 2026-01-15 | 2026-01-15 | SH |
| 3174862 | 01 | 2026-01-29 | 05:30 | BOREL | PH | RU | 48143 | Triple T Large Animal Service - Hays | Hays | KS | LA | UPSG | 2026-01-29 | 2026-01-29 | SH |
| 3174905 | 01 | 2026-01-20 | 05:30 | BOREL | PH | SO | 43851 | Goodland Cattle &amp; Vet Supply | Goodland | KS | LA | UPSG | 2026-01-20 | 2026-01-20 | SH |
| 3174951 | 01 | 2026-01-14 | 05:30 | BOREL | PH | SO | 40126 | Prairie Animal Clinic - Colby | Colby | KS | MX | UPSG | 2026-01-14 | 2026-01-14 | SH |
| 3175037 | 01 | 2026-01-08 | 05:30 | BOREL | PH | SO | 48284 | Western Large Animal Service | Phillipsburg | KS | LA | UPSG | 2026-01-08 | 2026-01-08 | SH |
| 3175053 | 01 | 2026-01-07 | 05:30 | BOREL | WB | SO | 48017 | Northgate Veterinary Hospital - Newton | Newton | KS | SA | UPSG | 2026-01-07 | 2026-01-07 | SH |
| 3175057 | 01 | 2026-01-14 | 05:30 | BOREL | WB | SO | 43272 | Three Gaits Horse &amp; Hound Vet - Manhattan | Manhattan | KS | EQ | UPSG | 2026-01-14 | 2026-01-14 | SH |
| 3175061 | 01 | 2026-01-09 | 05:30 | BOREL | WB | SO | 40236 | Companion Small Animal Clinic - Salina | Salina | KS | SA | RTE | 2026-01-09 | 2026-01-09 | SH |
| 3175132 | 01 | 2026-01-22 | 05:30 | BOREL | WB | SO | 40134 | Northgate Pet Clinic - Russell | Russell | KS | SA | UPSG | 2026-01-22 | 2026-01-22 | SH |
| 3175229 | 01 | 2026-01-02 | 05:30 | BOREL | PH | SO | 48268 | Countryside Vet Clinic PA - Abilene | Abilene | KS | MX | RTE | 2026-01-02 | 2026-01-02 | SH |
| 3175263 | 01 | 2026-01-20 | 05:30 | BOREL | ED | SO | 49736 | Rolling Hills Vet Clinic PA - Manhattan | Manhattan | KS | MX | RTE | 2026-01-20 | 2026-01-20 | SH |
| 3175300 | 01 | 2026-01-07 | 05:30 | BOREL | WB | SO | 47915 | Cross Timbers Animal Clinic - Hastings | Hastings | NE | MX | UPSG | 2026-01-07 | 2026-01-07 | SH |
| 3175312 | 01 | 2026-01-13 | 05:30 | BOREL | PH | SO | 46779 | Wheatland Dairy LLC - Kearney | Kearney | NE | DR | RTE | 2026-01-13 | 2026-01-13 | SH |
| 3175393 | 01 | 2026-01-14 | 05:30 | BOREL | PH | SO | 44959 | McPherson Veterinary Associates | McPherson | KS | MX | RTE | 2026-01-14 | 2026-01-14 | SH |
| 3175416 | 01 | 2026-01-09 | 05:30 | BOREL | EM | SO | 41346 | Parkway Small Animal Clinic | Garden City | KS | SA | UPSG | 2026-01-09 | 2026-01-09 | SH |
| 3175433 | 01 | 2026-01-20 | 05:30 | BOREL | WB | SO | 43223 | Countryside Veterinary Associates - Hutchinson | Hutchinson | KS | MX | UPSG | 2026-01-20 | 2026-01-20 | SH |
| 3175454 | 01 | 2026-01-02 | 05:30 | BOREL | EM | SO | 48143 | Triple T Large Animal Service - Hays | Hays | KS | LA | RTE | 2026-01-02 | 2026-01-02 | SH |
| 3175466 | 02 | 2026-01-06 | 05:30 | BOREL | WB | SO | 46727 | Grand Island Dairy LLC | Grand Island | NE | DR | UPSG | 2026-01-06 | 2026-01-06 | SH |
| 3175516 | 01 | 2026-01-14 | 05:30 | BOREL | PH | SO | 44205 | Countryside Veterinary Service - Liberal | Liberal | KS | MX | WCL | 2026-01-14 | 2026-01-14 | SH |

… (3,739 more rows and more columns in the original file)

**Sheet: ORDLIN**

| OrderNo | Sfx | Ln | ItemNo | Description | Cat | Vendor | UM | QtyOrd | QtyShp | QtyBO | NetPrice | LineSt | BORsn |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3168430 | 01 | 2 | KB36062 | IBR/BVD/PI3/BRSV MLV 50 ds | BIO | Kestrel Biologicals | VL | 3 | 3 | 0 | 113.13 | SH |   |
| 3168546 | 01 | 3 | RP82419 | Dexamethasone 2 mg/mL 100 mL | PHR | Ridgeline Pharma | BT | 2 | 2 | 0 | 9.41 | SH |   |
| 3170250 | 01 | 2 | RP24156 | Phenylbutazone Paste 20 g | PHR | Ridgeline Pharma | TU | 5 | 5 | 0 | 9.94 | SH |   |
| 3171608 | 01 | 4 | KB75817 | Feline FVRCP 25x1 ds | BIO | Kestrel Biologicals | TR | 1 | 1 | 0 | 118.85 | SH |   |
| 3171791 | 01 | 1 | AS13703 | LRS 1000 mL 12 ct | SUR | Aldine Surgical | CS | 2 | 2 | 0 | 43.9 | SH |   |
| 3172392 | 01 | 3 | AS13703 | LRS 1000 mL 12 ct | SUR | Aldine Surgical | CS | 1 | 1 | 0 | 44.81 | SH |   |
| 3172428 | 01 | 5 | AS13703 | LRS 1000 mL 12 ct | SUR | Aldine Surgical | CS | 1 | 1 | 0 | 44.81 | SH |   |
| 3172514 | 01 | 1 | RP36431 | Carprofen Chew Tab 75 mg 180 ct | PHR | Ridgeline Pharma | BT | 1 | 1 | 0 | 82.48 | SH |   |
| 3172738 | 01 | 2 | AS13703 | LRS 1000 mL 12 ct | SUR | Aldine Surgical | CS | 1 | 1 | 0 | 44.81 | SH |   |
| 3172867 | 01 | 2 | AS85642 | Needle 18x1 Alum Hub 100 ct | SUR | Aldine Surgical | BX | 3 | 3 | 0 | 18.54 | SH |   |
| 3173015 | 01 | 1 | AS13703 | LRS 1000 mL 12 ct | SUR | Aldine Surgical | CS | 1 | 1 | 0 | 45.73 | SH |   |
| 3173048 | 01 | 2 | NV79795 | Heartworm/Flea Chew Dog 24.1-60 lb 6 ct | PAR | Norvane Animal Hlth | BX | 4 | 4 | 0 | 64.4 | SH |   |
| 3173251 | 01 | 4 | AS79822 | Surgical Glove Sterile 7.5 50 pr | SUR | Aldine Surgical | BX | 1 | 1 | 0 | 47 | SH |   |
| 3173280 | 01 | 2 | AS13703 | LRS 1000 mL 12 ct | SUR | Aldine Surgical | CS | 2 | 2 | 0 | 45.73 | SH |   |
| 3173528 | 01 | 3 | AS73838 | Syringe 35 mL LL 30 ct | SUR | Aldine Surgical | BX | 1 | 1 | 0 | 15.72 | SH |   |
| 3173534 | 01 | 1 | MP12598 | Balling Gun Calf | EQP | Merrow &amp; Pike Equip | EA | 1 | 1 | 0 | 14.28 | SH |   |
| 3173614 | 01 | 4 | AS13703 | LRS 1000 mL 12 ct | SUR | Aldine Surgical | CS | 2 | 2 | 0 | 45.73 | SH |   |
| 3173684 | 01 | 1 | AS13703 | LRS 1000 mL 12 ct | SUR | Aldine Surgical | CS | 1 | 1 | 0 | 45.73 | SH |   |
| 3173751 | 02 | 3 | RP76694 | Penicillin G Procaine 300M IU/mL 100 mL | PHR | Ridgeline Pharma | BT | 1 | 1 | 0 | 13.06 | SH |   |
| 3173773 | 02 | 6 | AS13703 | LRS 1000 mL 12 ct | SUR | Aldine Surgical | CS | 3 | 3 | 0 | 45.73 | SH |   |
| 3174046 | 01 | 2 | RP70655 | Enrofloxacin Tab 68 mg 50 ct | PHR | Ridgeline Pharma | BT | 1 | 1 | 0 | 55.23 | SH |   |
| 3174049 | 01 | 2 | AS13703 | LRS 1000 mL 12 ct | SUR | Aldine Surgical | CS | 2 | 2 | 0 | 44.81 | SH |   |
| 3174072 | 01 | 4 | RP80188 | Lidocaine HCl 2% 100 mL | PHR | Ridgeline Pharma | BT | 9 | 9 | 0 | 7.29 | SH |   |
| 3174165 | 01 | 5 | RP80188 | Lidocaine HCl 2% 100 mL | PHR | Ridgeline Pharma | BT | 3 | 3 | 0 | 7.44 | SH |   |
| 3174204 | 01 | 2 | NV35513 | 7-Way Clostridial Bacterin 50 ds | BIO | Norvane Animal Hlth | BT | 2 | 2 | 0 | 40.85 | SH |   |
| 3174239 | 01 | 13 | KB32833 | Clostridium C&amp;D/Tetanus Antitoxin 50 mL | BIO | Kestrel Biologicals | VL | 2 | 2 | 0 | 30.66 | SH |   |
| 3174339 | 01 | 1 | RP44325 | Oxytocin 20 USP/mL 100 mL | PHR | Ridgeline Pharma | BT | 14 | 14 | 0 | 10.63 | SH |   |
| 3174383 | 01 | 1 | RP39769 | CMPK 500 mL | PHR | Ridgeline Pharma | BT | 4 | 4 | 0 | 6.92 | SH |   |
| 3174461 | 01 | 1 | RP61128 | Oxytetracycline LA 200 mg/mL 500 mL | PHR | Ridgeline Pharma | BT | 3 | 3 | 0 | 37.93 | SH |   |
| 3174475 | 01 | 2 | RP61128 | Oxytetracycline LA 200 mg/mL 500 mL | PHR | Ridgeline Pharma | BT | 9 | 9 | 0 | 37.93 | SH |   |
| 3174495 | 01 | 3 | AS13703 | LRS 1000 mL 12 ct | SUR | Aldine Surgical | CS | 1 | 1 | 0 | 43.9 | SH |   |
| 3174522 | 01 | 4 | RP61128 | Oxytetracycline LA 200 mg/mL 500 mL | PHR | Ridgeline Pharma | BT | 10 | 10 | 0 | 36.39 | SH |   |
| 3174549 | 01 | 5 | MP19473 | Thermometer Digital Fast Read | EQP | Merrow &amp; Pike Equip | EA | 2 | 2 | 0 | 9.51 | SH |   |
| 3174579 | 01 | 2 | TV20598 | Ophth Triple Antibiotic Oint 3.5 g | PHR | Tamarack Vet Prod | TU | 3 | 3 | 0 | 7.98 | SH |   |
| 3174580 | 01 | 3 | SN74277 | Urinary Diet Feline Dry 8.5 lb | NUT | Sandhill Nutrition | BG | 2 | 2 | 0 | 44.95 | SH |   |
| 3174581 | 02 | 3 | NV79631 | Doramectin Inj 1% 500 mL | PAR | Norvane Animal Hlth | BT | 1 | 1 | 0 | 210.6 | SH |   |
| 3174676 | 01 | 3 | RP61128 | Oxytetracycline LA 200 mg/mL 500 mL | PHR | Ridgeline Pharma | BT | 4 | 4 | 0 | 38.71 | SH |   |
| 3174729 | 01 | 4 | AS27976 | Cohesive Bandage 4 in 18 ct | SUR | Aldine Surgical | BX | 1 | 1 | 0 | 24.18 | SH |   |
| 3174815 | 02 | 5 | MP12598 | Balling Gun Calf | EQP | Merrow &amp; Pike Equip | EA | 2 | 2 | 0 | 14.28 | SH |   |
| 3174845 | 01 | 2 | AS41644 | LRS 5 L 2 ct | SUR | Aldine Surgical | CS | 7 | 7 | 0 | 37.78 | SH |   |
| 3174854 | 01 | 1 | CP72103 | Flea/Tick Topical Cat 6 ct | PAR | Cobalt Pet Care | BX | 1 | 1 | 0 | 53.7 | SH |   |
| 3174862 | 01 | 5 | SN57130 | Probiotic Paste Bovine 15 g | NUT | Sandhill Nutrition | TU | 6 | 6 | 0 | 5.46 | SH |   |
| 3174905 | 01 | 1 | RP61128 | Oxytetracycline LA 200 mg/mL 500 mL | PHR | Ridgeline Pharma | BT | 14 | 14 | 0 | 38.71 | SH |   |
| 3174951 | 01 | 5 | CP31872 | Chlorhex/Keto Shampoo 8 oz | PET | Cobalt Pet Care | BT | 2 | 2 | 0 | 11.07 | SH |   |
| 3175037 | 01 | 4 | SN17046 | Milk Replacer 22/20 NM 50 lb | NUT | Sandhill Nutrition | BG | 11 | 11 | 0 | 82.14 | SH |   |
| 3175053 | 01 | 1 | RP36431 | Carprofen Chew Tab 75 mg 180 ct | PHR | Ridgeline Pharma | BT | 1 | 1 | 0 | 80.84 | SH |   |
| 3175057 | 01 | 3 | AS13703 | LRS 1000 mL 12 ct | SUR | Aldine Surgical | CS | 1 | 1 | 0 | 45.73 | SH |   |
| 3175061 | 01 | 2 | KB75817 | Feline FVRCP 25x1 ds | BIO | Kestrel Biologicals | TR | 1 | 1 | 0 | 116.48 | SH |   |
| 3175132 | 01 | 3 | RP21627 | Flunixin Meglumine 50 mg/mL 100 mL | PHR | Ridgeline Pharma | BT | 2 | 2 | 0 | 29.72 | SH |   |
| 3175229 | 01 | 1 | KB48515 | Mannheimia/Pasteurella Bacterin 50 ds | BIO | Kestrel Biologicals | VL | 2 | 2 | 0 | 125.77 | SH |   |
| 3175263 | 01 | 11 | RP61128 | Oxytetracycline LA 200 mg/mL 500 mL | PHR | Ridgeline Pharma | BT | 2 | 2 | 0 | 37.16 | SH |   |
| 3175300 | 01 | 2 | TV19621 | Vitamin B Complex Fortified 250 mL | PHR | Tamarack Vet Prod | BT | 2 | 2 | 0 | 15.05 | SH |   |
| 3175312 | 01 | 1 | AS13703 | LRS 1000 mL 12 ct | SUR | Aldine Surgical | CS | 9 | 9 | 0 | 45.73 | SH |   |
| 3175393 | 01 | 1 | MP12665 | Clipper Blade #40 | EQP | Merrow &amp; Pike Equip | EA | 2 | 2 | 0 | 22.65 | SH |   |
| 3175416 | 01 | 1 | KB72621 | Canine DA2PP 1 yr 25x1 ds | BIO | Kestrel Biologicals | TR | 1 | 1 | 0 | 132.58 | SH |   |
| 3175433 | 01 | 2 | RP61128 | Oxytetracycline LA 200 mg/mL 500 mL | PHR | Ridgeline Pharma | BT | 3 | 3 | 0 | 38.71 | SH |   |
| 3175454 | 01 | 15 | AS85642 | Needle 18x1 Alum Hub 100 ct | SUR | Aldine Surgical | BX | 3 | 3 | 0 | 18.91 | SH |   |
| 3175466 | 02 | 2 | AS13703 | LRS 1000 mL 12 ct | SUR | Aldine Surgical | CS | 3 | 3 | 0 | 44.81 | SH |   |
| 3175516 | 01 | 1 | MP48871 | Esophageal Tube Feeder Calf 2.5 L | EQP | Merrow &amp; Pike Equip | EA | 4 | 4 | 0 | 18.91 | SH |   |

… (11,735 more rows in the original file)

**Sheet: CODES**

| Field | Code | Meaning |
|---|---|---|
| Typ | SO | Standard order, stock |
| Typ | RU | Rush order, stock |
| Typ | DS | Drop ship, manufacturer ships direct |
| Typ | RA | Return authorization |
| Typ | IB | Interbranch transfer to another DC |
| Chan | PH | Phone |
| Chan | FX | Fax |
| Chan | EM | Email |
| Chan | ML | Mail |
| Chan | WB | Web store |
| Chan | ED | EDI |
| EntBy | WEBORD / EDIORD | Order loaded by system, no clerk entry |
| EntBy | BOREL | Backorder release, created by system |
| Cls | SA | Small animal clinic |
| Cls | MX | Mixed practice |
| Cls | LA | Large animal practice / cattle vet |
| Cls | EQ | Equine practice |
| Cls | FY | Feedyard |
| Cls | DR | Dairy |
| Cls | GV | Shelter, college, government |
| Cls | IB | Corliss DC |
| Stat | SH | Original shipped, complete or partial (DS: manufacturer confirmed) |
| Stat | BO | Nothing shipped on original, every line backordered. Stays BO after the release ships |
| Stat | OP | Open, not yet shipped |
| Stat | HD | Held, not yet shipped |
| Stat | CN | Cancelled |
| Stat | CL | Closed (RA, IB) |
| CanRsn | CU | Customer cancelled |
| CanRsn | CR | Credit refused |
| CanRsn | LC | License or Rx not on file |
| CanRsn | NS | Cancelled for no stock |
| CanRsn | DU | Duplicate entry of another order |
| LateRsn | WX | Weather, carrier or route suspended |
| LateRsn | WH | Warehouse backlog |
| LateRsn | CA | Carrier missed pickup |
| LateRsn | CR | Credit hold |
| LateRsn | LC | License hold |
| LineSt | SH | Shipped complete |
| LineSt | BO | Short on original, backorder still open |
| LineSt | BR | Short on original, backorder since released |
| LineSt | BC | Short on original, backorder since cancelled |
| LineSt | OP | Not yet shipped |
| LineSt | CN | Line cancelled before shipment |
| LineSt | CL | Closed (RA, IB) |
| QtyBO |   | Quantity short on the original shipment. Not reduced when released |
| BORsn | MB | Manufacturer backorder |
| BORsn | AL | Manufacturer allocation |
| BORsn | WS | Warehouse stock-out |
| Cat | BIO | Biologicals |
| Cat | PHR | Pharmaceuticals |
| Cat | PAR | Parasiticides |
| Cat | NUT | Nutrition |
| Cat | SUR | Surgical and disposables |
| Cat | DIA | Diagnostics |
| Cat | EQP | Equipment and instruments |
| Cat | PET | Pet care |

**Sheet: RUNINFO**

| Report | OE4410 Order Activity Extract |
|---|---|
| DC | 14 Salina |
| Records created | 01/01/2026 - 01/31/2026 |
| Status as of | close of business 01/31/2026 |
| Run | 02/01/2026 04:15 |
| ORDHDR records | 3798 |
| ORDLIN records | 11794 |

## OE4475\_Open\_Backorders\_013126.xlsx

[Open the file](inputs/OE4475_Open_Backorders_013126.xlsx) · Excel workbook, 34 KB

**Sheet: OPEN BO**

| OrderNo | OrdDt | CustNo | CustName | Ln | ItemNo | Description | Cat | Vendor | UM | QtyBO | NetPrice | ExtAmt | BORsn | ExpRecpt | Remark |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3168910 | 2025-10-15 | 47438 | High Plains Bovine Vet Service - North Platte | 1 | MP14872 | Elastrator Band 100 ct | EQP | Merrow &amp; Pike Equip | PK | 6 | 2.88 | 17.28 | AL | 2026-02-04 |   |
| 3171265 | 2025-11-05 | 42247 | Manhattan Veterinary Service | 1 | AS29521 | Exam Glove Nitrile PF Med 100 ct | SUR | Aldine Surgical | BX | 12 | 9.36 | 112.32 | WS | 2026-02-05 |   |
| 3171460 | 2025-11-06 | 40127 | Hays Horse &amp; Hound Vet | 12 | RP80188 | Lidocaine HCl 2% 100 mL | PHR | Ridgeline Pharma | BT | 4 | 7.6 | 30.4 | WS | 2026-02-10 |   |
| 3171746 | 2025-11-10 | 40134 | Northgate Pet Clinic - Russell | 1 | RP23286 | Amox/Clav Tab 250 mg 210 ct | PHR | Ridgeline Pharma | BT | 1 | 105.11 | 105.11 | MB | TBA | Cust will wait |
| 3171799 | 2025-11-11 | 41149 | Seneca Animal Shelter | 1 | RP80814 | Gabapentin Cap 300 mg 500 ct | PHR | Ridgeline Pharma | BT | 1 | 36.17 | 36.17 | MB | 2026-03-03 |   |
| 3172348 | 2025-11-16 | 47261 | Wichita Cat &amp; Dog Clinic | 4 | AS13703 | LRS 1000 mL 12 ct | SUR | Aldine Surgical | CS | 1 | 45.73 | 45.73 | AL | 2026-02-27 |   |
| 3173436 | 2025-11-26 | 45753 | Rolling Hills Animal Clinic - Manhattan | 4 | NV85814 | Maropitant Inj 10 mg/mL 20 mL | PHR | Norvane Animal Hlth | VL | 1 | 96.23 | 96.23 | MB | 2026-03-04 | Sub declined |
| 3173493 | 2025-11-26 | 48733 | Countryside Veterinary Service | 1 | RP21703 | Doxycycline Tab 100 mg 500 ct | PHR | Ridgeline Pharma | BT | 1 | 47.68 | 47.68 | MB | 2026-02-17 |   |
| 3173997 | 2025-12-02 | 47698 | Wheatland Dairy Farms | 3 | KB41721 | IBR/BVD/PI3/BRSV MLV 10 ds | BIO | Kestrel Biologicals | VL | 3 | 28.42 | 85.26 | MB | TBA |   |
| 3174239 | 2025-12-04 | 48664 | Larned Large Animal Service | 1 | AS21756 | IV Admin Set 15 gtt 50 ct | SUR | Aldine Surgical | CS | 1 | 95.06 | 95.06 | WS | 2026-02-19 |   |
| 3174865 | 2025-12-10 | 48032 | Burlington Humane Society | 3 | AS13703 | LRS 1000 mL 12 ct | SUR | Aldine Surgical | CS | 1 | 45.73 | 45.73 | AL | TBA |   |
| 3174959 | 2025-12-11 | 44816 | Prairie Veterinary Service | 4 | CP72103 | Flea/Tick Topical Cat 6 ct | PAR | Cobalt Pet Care | BX | 1 | 52.6 | 52.6 | WS | 2026-02-27 |   |
| 3175125 | 2025-12-13 | 44287 | Prairie Animal Clinic - Marysville | 10 | TV19621 | Vitamin B Complex Fortified 250 mL | PHR | Tamarack Vet Prod | BT | 1 | 15.05 | 15.05 | MB | 2026-03-10 |   |
| 3175215 | 2025-12-15 | 46720 | Western Large Animal Service - Larned | 2 | MP64596 | Calf Nipple Snap-On Red | EQP | Merrow &amp; Pike Equip | EA | 12 | 1.77 | 21.24 | WS | 2026-03-10 |   |
| 3175615 | 2025-12-18 | 48268 | Countryside Vet Clinic PA - Abilene | 4 | SN75187 | Oral Calcium Bolus 4 ct | NUT | Sandhill Nutrition | BX | 1 | 32.27 | 32.27 | AL | 2026-02-02 |   |
| 3176362 | 2025-12-26 | 44816 | Prairie Veterinary Service | 6 | RP37066 | Calcium Gluconate 23% 500 mL | PHR | Ridgeline Pharma | BT | 3 | 6.16 | 18.48 | MB | 2026-02-05 |   |
| 3176370 | 2025-12-26 | 45331 | Westside Pet Clinic - Hutchinson | 2 | KB83324 | Canine DA2PP/Lepto4 25x1 ds | BIO | Kestrel Biologicals | TR | 1 | 230.26 | 230.26 | AL | 2026-02-03 |   |
| 3176389 | 2025-12-26 | 46651 | High Plains Bovine Vet Service - Hutchinson | 4 | RP35264 | Penicillin G Procaine 300M IU/mL 250 mL | PHR | Ridgeline Pharma | BT | 2 | 23.25 | 46.5 | MB | 2026-03-04 |   |
| 3176421 | 2025-12-27 | 45500 | Cedar Street Veterinary Hospital - McCook | 1 | CP60571 | Urine Odor Remover 32 oz | PET | Cobalt Pet Care | BT | 7 | 8.28 | 57.96 | WS | TBA |   |
| 3176509 | 2025-12-29 | 45641 | Manhattan Bovine Vet Service | 4 | RP35264 | Penicillin G Procaine 300M IU/mL 250 mL | PHR | Ridgeline Pharma | BT | 3 | 22.79 | 68.37 | MB | 2026-03-04 | Sub declined |
| 3176572 | 2025-12-29 | 42073 | High Plains Cattle &amp; Vet Supply - Wray | 3 | RP37066 | Calcium Gluconate 23% 500 mL | PHR | Ridgeline Pharma | BT | 2 | 6.29 | 12.58 | MB | 2026-02-03 |   |
| 3176704 | 2025-12-30 | 46727 | Grand Island Dairy LLC | 7 | RP35264 | Penicillin G Procaine 300M IU/mL 250 mL | PHR | Ridgeline Pharma | BT | 18 | 22.79 | 410.22 | MB | 2026-03-04 |   |
| 3176709 | 2025-12-30 | 41880 | Concordia Herd Health LLC | 4 | RP35264 | Penicillin G Procaine 300M IU/mL 250 mL | PHR | Ridgeline Pharma | BT | 1 | 23.25 | 23.25 | MB | 2026-03-04 |   |
| 3176726 | 2025-12-30 | 45813 | Cimarron Feedyard | 3 | RP35264 | Penicillin G Procaine 300M IU/mL 250 mL | PHR | Ridgeline Pharma | BT | 7 | 21.86 | 153.02 | MB | 2026-03-04 |   |
| 3176799 | 2025-12-31 | 44781 | Garden City Veterinary Clinic | 2 | RP20200 | Trazodone Tab 100 mg 500 ct | PHR | Ridgeline Pharma | BT | 1 | 27.38 | 27.38 | MB | 2026-02-03 |   |
| 3176851 | 2026-01-02 | 45500 | Cedar Street Veterinary Hospital - McCook | 7 | RP35264 | Penicillin G Procaine 300M IU/mL 250 mL | PHR | Ridgeline Pharma | BT | 2 | 22.9 | 45.8 | MB | 2026-03-04 |   |
| 3176938 | 2026-01-02 | 41597 | Triple T Bovine Vet Service - Dodge City | 2 | RP35264 | Penicillin G Procaine 300M IU/mL 250 mL | PHR | Ridgeline Pharma | BT | 2 | 23.85 | 47.7 | MB | 2026-03-04 |   |
| 3176939 | 2026-01-02 | 48143 | Triple T Large Animal Service - Hays | 2 | RP35264 | Penicillin G Procaine 300M IU/mL 250 mL | PHR | Ridgeline Pharma | BT | 16 | 23.85 | 381.6 | MB | 2026-03-04 |   |
| 3176976 | 2026-01-03 | 49207 | Western Bovine Vet Service | 1 | RP35264 | Penicillin G Procaine 300M IU/mL 250 mL | PHR | Ridgeline Pharma | BT | 7 | 23.85 | 166.95 | MB | 2026-03-04 |   |
| 3177026 | 2026-01-05 | 49355 | Broken Bow Veterinary Service | 2 | AS44478 | Chlorhexidine Scrub 4% 1 gal | SUR | Aldine Surgical | JG | 1 | 28.4 | 28.4 | MB | 2026-02-04 |   |
| 3177064 | 2026-01-05 | 45641 | Manhattan Bovine Vet Service | 2 | RP35264 | Penicillin G Procaine 300M IU/mL 250 mL | PHR | Ridgeline Pharma | BT | 1 | 23.37 | 23.37 | MB | 2026-03-04 |   |
| 3177099 | 2026-01-05 | 41462 | Countryside Vet Clinic PA - Phillipsburg | 3 | RP35264 | Penicillin G Procaine 300M IU/mL 250 mL | PHR | Ridgeline Pharma | BT | 4 | 23.85 | 95.4 | MB | 2026-03-04 |   |
| 3177104 | 2026-01-05 | 47018 | Hutchinson Dairy LLC | 1 | RP35264 | Penicillin G Procaine 300M IU/mL 250 mL | PHR | Ridgeline Pharma | BT | 2 | 23.37 | 46.74 | MB | 2026-03-04 |   |
| 3177183 | 2026-01-05 | 41208 | Larned Animal Clinic | 1 | RP35264 | Penicillin G Procaine 300M IU/mL 250 mL | PHR | Ridgeline Pharma | BT | 4 | 23.85 | 95.4 | MB | 2026-03-04 | Cust will wait |
| 3177189 | 2026-01-05 | 45367 | Rolling Hills Veterinary Clinic - Topeka | 3 | RP35264 | Penicillin G Procaine 300M IU/mL 250 mL | PHR | Ridgeline Pharma | BT | 2 | 23.85 | 47.7 | MB | 2026-03-04 |   |
| 3177237 | 2026-01-06 | 46720 | Western Large Animal Service - Larned | 2 | MP14872 | Elastrator Band 100 ct | EQP | Merrow &amp; Pike Equip | PK | 18 | 2.89 | 52.02 | MB | 2026-02-10 | Sub declined |
| 3177239 | 2026-01-06 | 40503 | Western Herd Health LLC - Great Bend | 8 | RP35264 | Penicillin G Procaine 300M IU/mL 250 mL | PHR | Ridgeline Pharma | BT | 13 | 23.85 | 310.05 | MB | 2026-03-04 | Cust will wait |
| 3177303 | 2026-01-06 | 41277 | High Plains Bovine Vet Service | 1 | RP76694 | Penicillin G Procaine 300M IU/mL 100 mL | PHR | Ridgeline Pharma | BT | 3 | 13.4 | 40.2 | MB | 2026-03-04 |   |
| 3177333 | 2026-01-06 | 48585 | Four Corners Animal Clinic - Russell | 1 | CP77098 | Dental Chew Sm Dog 30 ct | PET | Cobalt Pet Care | BG | 6 | 15.26 | 91.56 | AL | 2026-02-12 |   |
| 3177381 | 2026-01-07 | 40654 | Enid Cat &amp; Dog Clinic | 1 | RP35264 | Penicillin G Procaine 300M IU/mL 250 mL | PHR | Ridgeline Pharma | BT | 3 | 22.9 | 68.7 | MB | 2026-03-04 |   |
| 3177396 | 2026-01-07 | 42202 | Beaver Crk Feedyard - Great Bend | 1 | RP76694 | Penicillin G Procaine 300M IU/mL 100 mL | PHR | Ridgeline Pharma | BT | 1 | 12.6 | 12.6 | MB | 2026-03-04 |   |
| 3177501 | 2026-01-07 | 47320 | Cedar Street Veterinary Hospital - Larned | 3 | RP76694 | Penicillin G Procaine 300M IU/mL 100 mL | PHR | Ridgeline Pharma | BT | 1 | 12.86 | 12.86 | MB | 2026-03-04 |   |
| 3177501 | 2026-01-07 | 47320 | Cedar Street Veterinary Hospital - Larned | 6 | BD75934 | FeLV/FIV Combo Test 15 ct | DIA | Brightwater Diag | KT | 1 | 286.08 | 286.08 | WS | 2026-02-26 | Sub declined |
| 3177522 | 2026-01-08 | 40210 | Cross Timbers Veterinary Clinic | 6 | RP76694 | Penicillin G Procaine 300M IU/mL 100 mL | PHR | Ridgeline Pharma | BT | 1 | 13.4 | 13.4 | MB | 2026-03-04 |   |
| 3177563 | 2026-01-08 | 42392 | Guymon Veterinary Associates | 1 | KB52917 | Calf Scours Vacc, Rota/Corona/E coli 10 ds | BIO | Kestrel Biologicals | VL | 3 | 53.7 | 161.1 | MB | 2026-02-19 |   |
| 3177565 | 2026-01-08 | 44590 | High Plains Herd Health LLC - Salina | 2 | AS64657 | Needle 16x3/4 Alum Hub 100 ct | SUR | Aldine Surgical | BX | 6 | 19.01 | 114.06 | AL | 2026-02-17 |   |
| 3177579 | 2026-01-08 | 43388 | Oakley Veterinary Hospital | 4 | RP35264 | Penicillin G Procaine 300M IU/mL 250 mL | PHR | Ridgeline Pharma | BT | 1 | 23.37 | 23.37 | MB | 2026-03-04 |   |
| 3177591 | 2026-01-08 | 46614 | Broken Bow Small Animal Clinic | 5 | AS22235 | Syringe 3 mL LL 22x3/4 100 ct | SUR | Aldine Surgical | BX | 3 | 12.1 | 36.3 | MB | 2026-02-03 | Sub declined |
| 3177625 | 2026-01-08 | 42202 | Beaver Crk Feedyard - Great Bend | 1 | RP35264 | Penicillin G Procaine 300M IU/mL 250 mL | PHR | Ridgeline Pharma | BT | 3 | 22.42 | 67.26 | MB | 2026-03-04 |   |
| 3177652 | 2026-01-08 | 43084 | Sand Draw Cattle Feeders LLC | 5 | SN28332 | Colostrum Replacer 100 g IgG 470 g | NUT | Sandhill Nutrition | PK | 12 | 23.41 | 280.92 | AL | 2026-03-04 |   |
| 3177665 | 2026-01-08 | 42451 | Parkway Animal Hospital - Enid | 1 | SN28332 | Colostrum Replacer 100 g IgG 470 g | NUT | Sandhill Nutrition | PK | 6 | 24.9 | 149.4 | AL | 2026-03-04 |   |
| 3177667 | 2026-01-08 | 46866 | Countryside Animal Clinic | 2 | RP35264 | Penicillin G Procaine 300M IU/mL 250 mL | PHR | Ridgeline Pharma | BT | 4 | 23.85 | 95.4 | MB | 2026-03-04 |   |
| 3177681 | 2026-01-08 | 41541 | Countryside Veterinary Clinic | 6 | RP35264 | Penicillin G Procaine 300M IU/mL 250 mL | PHR | Ridgeline Pharma | BT | 3 | 23.37 | 70.11 | MB | 2026-03-04 |   |
| 3177714 | 2026-01-09 | 49545 | Four Corners Veterinary Clinic - Ellsworth | 1 | SN28332 | Colostrum Replacer 100 g IgG 470 g | NUT | Sandhill Nutrition | PK | 8 | 24.9 | 199.2 | AL | 2026-03-04 |   |
| 3177723 | 2026-01-09 | 41546 | Western Cattle &amp; Vet Supply | 1 | AS22235 | Syringe 3 mL LL 22x3/4 100 ct | SUR | Aldine Surgical | BX | 3 | 12.1 | 36.3 | MB | 2026-02-18 |   |
| 3177751 | 2026-01-09 | 43247 | Beaver Crk Feeders Inc | 2 | RP76694 | Penicillin G Procaine 300M IU/mL 100 mL | PHR | Ridgeline Pharma | BT | 6 | 12.6 | 75.6 | MB | 2026-03-04 | Sub declined |
| 3177762 | 2026-01-09 | 44959 | McPherson Veterinary Associates | 5 | RP35264 | Penicillin G Procaine 300M IU/mL 250 mL | PHR | Ridgeline Pharma | BT | 6 | 23.37 | 140.22 | MB | 2026-03-04 |   |
| 3177767 | 2026-01-09 | 40751 | Cimarron Feedyard - Hutchinson | 7 | KB43325 | Calf Scours Vacc, Rota/Corona/E coli 50 ds | BIO | Kestrel Biologicals | VL | 1 | 218.55 | 218.55 | MB | 2026-03-04 |   |
| 3177787 | 2026-01-09 | 42293 | Beloit Large Animal Service | 9 | KB43325 | Calf Scours Vacc, Rota/Corona/E coli 50 ds | BIO | Kestrel Biologicals | VL | 2 | 232.5 | 465 | MB | 2026-03-04 |   |

… (255 more rows in the original file)

## OrderDesk\_Monthly\_History.xlsx

[Open the file](inputs/OrderDesk_Monthly_History.xlsx) · Excel workbook, 13 KB

**Sheet: HISTORY**

| DC 14 Order Desk - Monthly History (OD-14 measures) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per month. Add the new month at the bottom. Percentages and averages are formulas; keep them. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Working days | Orders received | Orders cancelled | Net orders | Lines | Booked \$ | Web+EDI orders | Web+EDI share | Net orders per working day | Stock lines counted | Lines filled | Line fill rate | Stock orders counted | Orders shipped complete | Complete % |
| 2024-01-01 | 22 | 2886 | 48 | 2838 | 9442 | 1477159 | 1144 | 0.4031 | 129 | 8934 | 8647 | 0.9679 | 2605 | 2341 | 0.8987 |
| 2024-02-01 | 21 | 2858 | 47 | 2811 | 9227 | 1465376 | 1150 | 0.4091 | 133.857 | 8740 | 8454 | 0.9673 | 2572 | 2307 | 0.897 |
| 2024-03-01 | 21 | 3070 | 53 | 3017 | 10199 | 1624385 | 1228 | 0.407 | 143.667 | 9721 | 9453 | 0.9724 | 2767 | 2527 | 0.9133 |
| 2024-04-01 | 22 | 3028 | 56 | 2972 | 9889 | 1456316 | 1247 | 0.4196 | 135.091 | 9450 | 9147 | 0.9679 | 2734 | 2458 | 0.899 |
| 2024-05-01 | 22 | 2994 | 68 | 2926 | 9808 | 1448549 | 1209 | 0.4132 | 133 | 9312 | 9067 | 0.9737 | 2684 | 2462 | 0.9173 |
| 2024-06-01 | 20 | 2818 | 47 | 2771 | 9416 | 1343302 | 1155 | 0.4168 | 138.55 | 8933 | 8708 | 0.9748 | 2546 | 2344 | 0.9207 |
| 2024-07-01 | 22 | 2787 | 46 | 2741 | 9036 | 1336880 | 1166 | 0.4254 | 124.591 | 8636 | 8429 | 0.976 | 2505 | 2316 | 0.9246 |
| 2024-08-01 | 22 | 2768 | 46 | 2722 | 9211 | 1308481 | 1163 | 0.4273 | 123.727 | 8725 | 8479 | 0.9718 | 2500 | 2278 | 0.9112 |
| 2024-09-01 | 20 | 2950 | 63 | 2887 | 9629 | 1423932 | 1236 | 0.4281 | 144.35 | 9114 | 8827 | 0.9685 | 2651 | 2388 | 0.9008 |
| 2024-10-01 | 23 | 3129 | 53 | 3076 | 10230 | 1564780 | 1323 | 0.4301 | 133.739 | 9747 | 9427 | 0.9672 | 2811 | 2520 | 0.8965 |
| 2024-11-01 | 20 | 2533 | 56 | 2477 | 8233 | 1194799 | 1083 | 0.4372 | 123.85 | 7815 | 7595 | 0.9718 | 2263 | 2062 | 0.9112 |
| 2024-12-01 | 21 | 2656 | 52 | 2604 | 8833 | 1272317 | 1126 | 0.4324 | 124 | 8350 | 8099 | 0.9699 | 2381 | 2156 | 0.9055 |
| 2025-01-01 | 22 | 3042 | 57 | 2985 | 10069 | 1580679 | 1314 | 0.4402 | 135.682 | 9609 | 9313 | 0.9692 | 2730 | 2465 | 0.9029 |
| 2025-02-01 | 20 | 2938 | 66 | 2872 | 9527 | 1509630 | 1274 | 0.4436 | 143.6 | 9061 | 8761 | 0.9669 | 2629 | 2355 | 0.8958 |
| 2025-03-01 | 21 | 3257 | 71 | 3186 | 10474 | 1645765 | 1414 | 0.4438 | 151.714 | 10013 | 9708 | 0.9695 | 2907 | 2628 | 0.904 |
| 2025-04-01 | 22 | 3184 | 61 | 3123 | 10423 | 1566603 | 1402 | 0.4489 | 141.954 | 9953 | 9628 | 0.9673 | 2866 | 2571 | 0.8971 |
| 2025-05-01 | 21 | 3102 | 58 | 3044 | 10137 | 1566168 | 1374 | 0.4514 | 144.952 | 9673 | 9384 | 0.9701 | 2794 | 2531 | 0.9059 |
| 2025-06-01 | 21 | 2958 | 59 | 2899 | 9782 | 1468105 | 1297 | 0.4474 | 138.048 | 9307 | 9079 | 0.9755 | 2664 | 2458 | 0.9227 |
| 2025-07-01 | 22 | 2916 | 56 | 2860 | 9611 | 1432837 | 1289 | 0.4507 | 130 | 9106 | 8870 | 0.9741 | 2629 | 2414 | 0.9182 |
| 2025-08-01 | 21 | 2871 | 47 | 2824 | 9534 | 1438468 | 1290 | 0.4568 | 134.476 | 9047 | 8810 | 0.9738 | 2586 | 2373 | 0.9176 |
| 2025-09-01 | 21 | 3072 | 63 | 3009 | 10177 | 1566824 | 1385 | 0.4603 | 143.286 | 9684 | 9404 | 0.9711 | 2751 | 2500 | 0.9088 |
| 2025-10-01 | 23 | 3220 | 66 | 3154 | 10401 | 1705871 | 1457 | 0.462 | 137.13 | 9890 | 9576 | 0.9683 | 2898 | 2608 | 0.8999 |
| 2025-11-01 | 19 | 2661 | 44 | 2617 | 8503 | 1243414 | 1215 | 0.4643 | 137.737 | 7948 | 7723 | 0.9717 | 2364 | 2149 | 0.9091 |
| 2025-12-01 | 22 | 2880 | 64 | 2816 | 9446 | 1452780 | 1307 | 0.4641 | 128 | 8991 | 8705 | 0.9682 | 2586 | 2320 | 0.8971 |

… (more columns in the original file)

## Order\_Activity\_Report\_Dec2025.docx

[Open the file](inputs/Order_Activity_Report_Dec2025.docx) · Word document, 86 KB

**Corliss Animal Health Supply**

Monthly Order Activity Report

DC 14 Salina Order Desk \| December 2025 \| Issued 1/7/2026  
To: Ingrid Simpson, Dennis Woods Cc: Angela Fuller Prepared by: Delia Grant

#### Highlights

- Net orders were 2,816, or 128.0 per working day, down 7.1% per day from November and up 3.2% per day from December 2024. December 24, 26 and 31 were the slow days, averaging 84 orders.

- Booked dollars were \$1,452,780, up 16.8% on November. Feedyard orders account for \$71,270 of the \$209,366 increase.

- Line fill was 96.8%, above the 96.5% target but down 0.4 points from November. Five items, led by LRS 1000 mL on allocation, account for 101 of the 286 short lines.

- On-time shipment was 98.1% against a 97.5% target. Credit holds were the largest single reason for late orders, 21 of 48.

- Open backorders closed the month at 161 lines, against 155 at the end of November.

- Order desk errors were 7.3 per 1,000 clerk-entered orders, inside the 8.0 limit.

#### Table 1. Summary

| **Measure**                     | **Dec 2025** | **Nov 2025** | **Change** | **Dec 2024** | **Change** | **Target** |
|---------------------------------|--------------|--------------|------------|--------------|------------|------------|
| Working days                    | 22           | 19           |            | 21           |            |            |
| Orders received                 | 2,880        | 2,661        | +8.2%      | 2,656        | +8.4%      |            |
| Orders cancelled                | 64           | 44           | +45.5%     | 52           | +23.1%     |            |
| Net orders                      | 2,816        | 2,617        | +7.6%      | 2,604        | +8.1%      |            |
| Net orders per working day      | 128.0        | 137.7        | -7.1%      | 124.0        | +3.2%      |            |
| Lines                           | 9,446        | 8,503        | +11.1%     | 8,833        | +6.9%      |            |
| Lines per order                 | 3.4          | 3.2          | +3.2%      | 3.4          | -1.1%      |            |
| Booked dollars                  | \$1,452,780  | \$1,243,414  | +16.8%     | \$1,272,317  | +14.2%     |            |
| Average order                   | \$516        | \$475        | +8.6%      | \$489        | +5.6%      |            |
| Web + EDI share of net orders   | 46.4%        | 46.4%        | 0.0 pt     | 43.2%        | +3.2 pt    | 45.0%      |
| Line fill rate                  | 96.8%        | 97.2%        | -0.4 pt    | 97.0%        | -0.2 pt    | 96.5%      |
| Orders shipped complete         | 89.7%        | 90.9%        | -1.2 pt    | 90.6%        | -0.9 pt    | 89.0%      |
| On-time shipment                | 98.1%        | 98.2%        | -0.1 pt    | 97.9%        | +0.2 pt    | 97.5%      |
| Open backorder lines, month-end | 161          | 155          | +3.9%      | 143          | +12.6%     |            |
| Adjustments logged              | 71           | 60           | +18.3%     | 67           | +6.0%      |            |
| Order desk errors per 1,000     | 7.3          | 7.1          | +2.2%      | 6.8          | +7.7%      | 8.0 max    |
| Lines per desk hour             | 6.8          | 6.5          | +5.2%      | 7.2          | -5.5%      |            |

#### Table 2. Net orders by channel

| **Channel** | **Orders** | **Share**  | **Nov 2025 share** | **Lines** | **Booked \$**   |
|-------------|------------|------------|--------------------|-----------|-----------------|
| Phone       | 907        | 32.2%      | 33.1%              | 3,051     | \$455,272       |
| Email       | 417        | 14.8%      | 13.6%              | 1,624     | \$260,843       |
| Fax         | 155        | 5.5%       | 5.9%               | 619       | \$97,974        |
| Mail        | 30         | 1.1%       | 0.9%               | 91        | \$19,996        |
| Web store   | 1,054      | 37.4%      | 37.3%              | 3,006     | \$390,934       |
| EDI         | 253        | 9.0%       | 9.2%               | 1,055     | \$227,761       |
| **Total**   | **2,816**  | **100.0%** | **100.0%**         | **9,446** | **\$1,452,780** |

#### Table 3. Net orders by customer class

| **Customer class**           | **Orders** | **Lines** | **Booked \$**   | **Share of \$** | **Nov 2025 \$** | **Change** |
|------------------------------|------------|-----------|-----------------|-----------------|-----------------|------------|
| Small animal clinic          | 703        | 2,387     | \$211,058       | 14.5%           | \$217,406       | -2.9%      |
| Mixed practice               | 1,102      | 3,653     | \$408,374       | 28.1%           | \$357,859       | +14.1%     |
| Large animal practice        | 420        | 1,365     | \$240,183       | 16.5%           | \$175,266       | +37.0%     |
| Equine practice              | 115        | 399       | \$26,551        | 1.8%            | \$23,895        | +11.1%     |
| Feedyard                     | 307        | 1,062     | \$452,480       | 31.1%           | \$381,210       | +18.7%     |
| Dairy                        | 137        | 475       | \$104,629       | 7.2%            | \$78,295        | +33.6%     |
| Shelter, college, government | 32         | 105       | \$9,504         | 0.7%            | \$9,484         | +0.2%      |
| **Total**                    | **2,816**  | **9,446** | **\$1,452,780** | **100.0%**      | **\$1,243,414** | **+16.8%** |

#### Table 4. Line fill by product category

| **Category**              | **Lines counted** | **Filled** | **Short** | **Fill rate** | **Nov 2025** |
|---------------------------|-------------------|------------|-----------|---------------|--------------|
| Biologicals               | 1,000             | 977        | 23        | 97.7%         | 98.0%        |
| Pharmaceuticals           | 2,286             | 2,177      | 109       | 95.2%         | 96.2%        |
| Parasiticides             | 451               | 435        | 16        | 96.5%         | 97.6%        |
| Nutrition                 | 797               | 779        | 18        | 97.7%         | 97.8%        |
| Surgical and disposables  | 2,490             | 2,404      | 86        | 96.5%         | 96.8%        |
| Diagnostics               | 637               | 630        | 7         | 98.9%         | 97.9%        |
| Equipment and instruments | 952               | 930        | 22        | 97.7%         | 98.3%        |
| Pet care                  | 378               | 373        | 5         | 98.7%         | 97.7%        |
| **Total**                 | **8,991**         | **8,705**  | **286**   | **96.8%**     | **97.2%**    |

#### Table 5. Short lines by reason

| **Reason**              | **Short lines** | **Share**  | **Nov 2025** |
|-------------------------|-----------------|------------|--------------|
| Manufacturer backorder  | 128             | 44.8%      | 87           |
| Manufacturer allocation | 49              | 17.1%      | 46           |
| Warehouse stock-out     | 109             | 38.1%      | 92           |
| **Total**               | **286**         | **100.0%** | **225**      |

#### Table 6. Ten most-shorted items

| **\#** | **Item** | **Description**                         | **Vendor**          | **Lines** | **Short** | **Fill** | **Reason** |
|--------|----------|-----------------------------------------|---------------------|-----------|-----------|----------|------------|
| 1      | AS13703  | LRS 1000 mL 12 ct                       | Aldine Surgical     | 79        | 31        | 60.8%    | AL         |
| 2      | NV85814  | Maropitant Inj 10 mg/mL 20 mL           | Norvane Animal Hlth | 82        | 23        | 72.0%    | MB         |
| 3      | RP61128  | Oxytetracycline LA 200 mg/mL 500 mL     | Ridgeline Pharma    | 90        | 19        | 78.9%    | MB         |
| 4      | RP23286  | Amox/Clav Tab 250 mg 210 ct             | Ridgeline Pharma    | 69        | 18        | 73.9%    | MB         |
| 5      | RP35264  | Penicillin G Procaine 300M IU/mL 250 mL | Ridgeline Pharma    | 121       | 10        | 91.7%    | MB         |
| 6      | AS31728  | OB Lube Non-Spermicidal 1 gal           | Aldine Surgical     | 114       | 4         | 96.5%    | WS         |
| 7      | CP72103  | Flea/Tick Topical Cat 6 ct              | Cobalt Pet Care     | 29        | 4         | 86.2%    | WS         |
| 8      | AS21756  | IV Admin Set 15 gtt 50 ct               | Aldine Surgical     | 45        | 4         | 91.1%    | WS         |
| 9      | SN74277  | Urinary Diet Feline Dry 8.5 lb          | Sandhill Nutrition  | 39        | 4         | 89.7%    | AL         |
| 10     | RP21627  | Flunixin Meglumine 50 mg/mL 100 mL      | Ridgeline Pharma    | 74        | 4         | 94.6%    | MB         |

#### Table 7. Late shipments by reason

| **Reason**            | **Late orders** | **Nov 2025** |
|-----------------------|-----------------|--------------|
| Weather               | 0               | 0            |
| Warehouse backlog     | 10              | 22           |
| Carrier missed pickup | 9               | 8            |
| Credit hold           | 21              | 7            |
| License hold          | 8               | 5            |
| Total late            | 48              | 42           |
| Originals shipped     | 2,566           | 2,346        |

#### Table 8. Open backorders at month-end, by age

| **Age from order date** | **Lines** | **Dollars**  | **Nov 2025 lines** | **Nov 2025 \$** |
|-------------------------|-----------|--------------|--------------------|-----------------|
| 0-7 days                | 55        | \$5,746      | 48                 | \$4,237         |
| 8-14 days               | 36        | \$3,309      | 49                 | \$5,717         |
| 15-30 days              | 44        | \$5,614      | 35                 | \$3,440         |
| 31-60 days              | 22        | \$1,562      | 17                 | \$2,075         |
| 61+ days                | 4         | \$425        | 6                  | \$236           |
| **Total**               | **161**   | **\$16,655** | **155**            | **\$15,706**    |

#### Table 9. Clerk-entered orders

| **Clerk**     | **Orders** | **Lines** | **Booked \$** | **Desk hours** | **Lines per hour** |
|---------------|------------|-----------|---------------|----------------|--------------------|
| Miguel Arnold | 247        | 925       | \$147,247     | 123.75         | 7.5                |
| Ethan Bennett | 233        | 894       | \$151,730     | 143.00         | 6.3                |
| Delia Grant   | 235        | 829       | \$119,124     | 119.00         | 7.0                |
| Rosa Hansen   | 289        | 1,017     | \$168,813     | 137.75         | 7.4                |
| Joe Hill      | 281        | 927       | \$129,234     | 134.00         | 6.9                |
| Jose Medina   | 224        | 793       | \$117,936     | 131.00         | 6.1                |
| **Total**     | **1,509**  | **5,385** | **\$834,085** | **788.50**     | **6.8**            |

#### Table 10. Adjustments by cause

| **Cause group** | **Code**                       | **Entries** | **Credits issued** | **Nov 2025** |
|-----------------|--------------------------------|-------------|--------------------|--------------|
| Order desk      | E1 Wrong item keyed            | 5           | \$655              | 4            |
| Order desk      | E2 Wrong quantity keyed        | 3           | \$1,147            | 3            |
| Order desk      | E3 Wrong account or ship-to    | 2           | \$344              | 1            |
| Order desk      | E4 Wrong price or contract     | 1           | \$3                | 2            |
| Warehouse       | W1 Mispick                     | 12          | \$3,790            | 10           |
| Warehouse       | W2 Short in box                | 9           | \$1,077            | 10           |
| Carrier         | C1 Damaged in transit          | 11          | \$640              | 9            |
| Carrier         | C2 Lost or late delivery       | 7           | \$1,274            | 4            |
| Carrier         | C3 Temperature in transit      | 2           | \$553              | 0            |
| Customer        | K1 Customer ordered wrong item | 8           | \$624              | 8            |
| Customer        | K2 Customer no longer needs    | 9           | \$725              | 6            |
| Manufacturer    | M1 Defective or short-dated    | 2           | \$80               | 3            |
| **Total**       |                                | **71**      | **\$10,911**       | **60**       |

#### Chart. Thirteen-month trend

(picture)

## Order\_Adjustment\_Log\_Jan2026.xlsx

[Open the file](inputs/Order_Adjustment_Log_Jan2026.xlsx) · Excel workbook, 13 KB

**Sheet: Jan 2026**

| Order Adjustment Log - DC 14 Order Desk - reported January 2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LogNo | Reported | TakenBy | OrderNo | CustNo | CustName | ItemNo | Code | Description | CreditAmt | CreditMemo | Status |
| 26-0001 | 2026-01-02 | JHILL | 3176105 | 42310 | North Platte Bovine Vet Service | RP25575 | K1 | Cust ordered 250 mL in error, wanted 100 mL | 153.54 | CM70419 | CLSD |
| 26-0002 | 2026-01-02 | JHILL | 3176124 | 43517 | Triple T Cattle &amp; Vet Supply | RP39769 | E3 | Keyed to wrong acct, cust has 2 locations | 18.5 | CM70421 | CLSD |
| 26-0003 | 2026-01-02 | EBENNETT | 3176378 | 41070 | Cimarron Feeders Inc - Hays | RP25575 | K2 | No longer needed | 384.81 | CM70423 | CLSD |
| 26-0004 | 2026-01-02 | EBENNETT | 3176620 | 45273 | Parkway Pet Clinic | RP88229 | K1 | Cust ordered 100 mg in error, wanted 300 mg | 18.19 | CM70425 | CLSD |
| 26-0005 | 2026-01-02 | JMEDINA | 3176681 | 44287 | Prairie Animal Clinic - Marysville | KB52917 | K2 | Overstocked, OK to return | 133.52 | CM70426 | CLSD |
| 26-0006 | 2026-01-05 | DGRANT | 3176303 | 41998 | Countryside Veterinary Associates | SN76262 | C2 | 1 ctn missing from shipment | 41.95 | CM70428 | CLSD |
| 26-0007 | 2026-01-05 | EBENNETT | 3176526 | 43388 | Oakley Veterinary Hospital | MP28723 | K1 | Cust ordered #10 in error, wanted #40 | 37.2 | CM70431 | CLSD |
| 26-0008 | 2026-01-05 | DGRANT | 3176802 | 40441 | Four Corners Veterinary Associates | RP35324 | E3 | Ship-to not changed, went to clinic s/b farm call addr | 24.75 | CM70432 | CLSD |
| 26-0009 | 2026-01-06 | EBENNETT | 3176430 | 45641 | Manhattan Bovine Vet Service | RP25575 | W1 | Picked 100 mL, inv shows 250 mL | 236 | CM70433 | CLSD |
| 26-0010 | 2026-01-06 | MARNOLD | 3176750 | 40409 | Hastings Feeders Inc | RP80188 | C1 | 4 BT broken/leaking on arrival | 29.16 | CM70434 | CLSD |
| 26-0011 | 2026-01-06 | JHILL | 3176896 | 41862 | Hutchinson Veterinary Hospital | RP67562 | M1 | 2 BT label missing | 59.9 | CM70435 | CLSD |
| 26-0012 | 2026-01-07 | MARNOLD | 3176517 | 40503 | Western Herd Health LLC - Great Bend | AS85642 | W2 | Inv'd 28 BX, rec'd 24 | 75.64 | CM70437 | CLSD |
| 26-0013 | 2026-01-07 | EBENNETT | 3176654 | 49287 | Countryside Veterinary Clinic - Ellsworth | AS29750 | C1 | 2 BT broken/leaking on arrival | 26.52 | CM70438 | CLSD |
| 26-0014 | 2026-01-07 | DGRANT | 3176878 | 48062 | Wichita Veterinary Service | RP61128 | W1 | Picked 250 mL, inv shows 500 mL | 158.8 | CM70440 | CLSD |
| 26-0015 | 2026-01-08 | DGRANT | 3176354 | 47318 | Abilene Veterinary Associates | RP21627 | C2 | Left at wrong address, not recovered | 272.88 | CM70443 | CLSD |
| 26-0016 | 2026-01-08 | MARNOLD | 3176709 | 41880 | Concordia Herd Health LLC | RP35264 | M1 | 1 BT label missing | 23.25 | CM70446 | CLSD |
| 26-0017 | 2026-01-09 | EBENNETT | 3176651 | 41672 | Sand Draw Feedyard - Pratt | KB36062 | E3 | Ship-to not changed, went to clinic s/b farm call addr | 18.5 | CM70447 | CLSD |
| 26-0018 | 2026-01-09 | JMEDINA | 3176917 | 44691 | Cedar Street Veterinary Hospital - Concordia | BD88988 | K1 | Cust ordered EDTA 3 mL in error, wanted SST 5 mL | 19.86 | CM70449 | CLSD |
| 26-0019 | 2026-01-09 | MARNOLD | 3177412 | 49256 | Norton Dairy Farms | KB36062 | E1 | Cust ordered 10 ds, keyed 50 ds. PU &amp; reship | 592 | CM70451 | CLSD |
| 26-0020 | 2026-01-12 | DGRANT | 3176447 | 44959 | McPherson Veterinary Associates | BD85770 | C1 | 1 BX crushed, refused | 32.1 | CM70452 | CLSD |
| 26-0021 | 2026-01-12 | JMEDINA | 3176499 | 49839 | Three Gaits Equine Clinic | RP80188 | W1 | Picked 250 mL, inv shows 100 mL | 15.5 | CM70455 | CLSD |
| 26-0022 | 2026-01-12 | DGRANT | 3176566 | 40783 | Four Corners Vet Clinic PA - Kearney | AS49290 | E2 | Keyed 4 BX, cust wanted 2 | 18.72 | CM70458 | CLSD |
| 26-0023 | 2026-01-12 | EBENNETT | 3176803 | 48585 | Four Corners Animal Clinic - Russell | NV25281 | W1 | Picked 50 ds, inv shows 250 ds | 340.46 | CM70459 | CLSD |
| 26-0024 | 2026-01-12 | DGRANT | 3176862 | 47633 | Cedar Street Veterinary Hospital - El Dorado | AS22235 | W2 | Inv'd 3 BX, rec'd 2 | 12.1 | CM70460 | CLSD |
| 26-0025 | 2026-01-12 | EBENNETT | 3176923 | 42151 | Garden City Animal Clinic | MP87773 | W1 | Picked Calf Numbered 1-25, inv shows Lg Blank Yellow 25 ct | 1243.32 | CM70462 | CLSD |
| 26-0026 | 2026-01-12 | JMEDINA | 3176943 | 46528 | Cross Timbers Animal Clinic - McPherson | TV20598 | C2 | Not del'd, tracer opened | 57.26 | CM70463 | CLSD |
| 26-0027 | 2026-01-12 | EBENNETT | 3177522 | 40210 | Cross Timbers Veterinary Clinic | BD74362 | C2 | 1 ctn missing from shipment | 21.3 | CM70465 | CLSD |
| 26-0028 | 2026-01-13 | EBENNETT | 3177026 | 49355 | Broken Bow Veterinary Service | RP80188 | W1 | Picked 250 mL, inv shows 100 mL | 7.95 | CM70466 | CLSD |
| 26-0029 | 2026-01-13 | EBENNETT | 3177229 | 46277 | Cedar Street Cat &amp; Dog Clinic - Hays | AS12450 | C1 | 1 BX crushed, refused | 14.1 | CM70468 | CLSD |
| 26-0030 | 2026-01-14 | EBENNETT | 3176939 | 48143 | Triple T Large Animal Service - Hays | AS31371 | W2 | Inv'd 2 BT, rec'd 1 | 18.3 | CM70470 | CLSD |
| 26-0031 | 2026-01-14 | DGRANT | 3177039 | 42902 | Circle 6 Cattle Feeders LLC | AS12450 | C1 | 4 BX crushed, refused | 53 | CM70471 | CLSD |
| 26-0032 | 2026-01-14 | JHILL | 3177129 | 48268 | Countryside Vet Clinic PA - Abilene | MP28723 | E1 | Cust ordered #40, keyed #10. PU &amp; reship | 68.7 | CM70472 | CLSD |
| 26-0033 | 2026-01-14 | JMEDINA | 3177393 | 41308 | Sand Draw Feedyard | AS29521 | K1 | Cust ordered Med in error, wanted Lg | 322.01 | CM70473 | CLSD |
| 26-0034 | 2026-01-14 | EBENNETT | 3177475 | 40870 | McCook Veterinary Clinic | AS23715 | W2 | Inv'd 12 PK, rec'd 7 | 20.75 | CM70476 | CLSD |
| 26-0035 | 2026-01-14 | JHILL | 3177709 | 41287 | Westside Animal Hospital - Burlington | RP80188 | K1 | Cust ordered 100 mL in error, wanted 250 mL | 6.76 | CM70477 | CLSD |
| 26-0036 | 2026-01-15 | JHILL | 3177095 | 41043 | Russell Feedyard | AS31728 | C1 | 2 JG broken/leaking on arrival | 28.58 | CM70479 | CLSD |
| 26-0037 | 2026-01-15 | DGRANT | 3177735 | 45698 | Woodward Dairy LLC | SN28332 | C2 | Left at wrong address, not recovered | 49.8 | CM70480 | CLSD |
| 26-0038 | 2026-01-15 | JMEDINA | 3177833 | 42517 | Rolling Hills Animal Clinic - McPherson | RP36431 | W1 | Picked 100 mg, inv shows 75 mg | 84.6 | CM70481 | CLSD |
| 26-0039 | 2026-01-15 | JMEDINA | 3178121 | 43216 | Four Corners Animal Clinic | AS41644 | W2 | Inv'd 4 CS, rec'd 3 | 38.75 | CM70484 | CLSD |
| 26-0040 | 2026-01-16 | EBENNETT | 3177077 | 40134 | Northgate Pet Clinic - Russell | RP80188 | M1 | 2 BT label missing | 15.58 | CM70485 | CLSD |
| 26-0041 | 2026-01-16 | JMEDINA | 3177451 | 47633 | Cedar Street Veterinary Hospital - El Dorado | RP67562 | C1 | 1 BT broken/leaking on arrival | 29.35 | CM70486 | CLSD |
| 26-0042 | 2026-01-16 | RHANSEN | 3177837 | 42151 | Garden City Animal Clinic | NV79795 | C1 | 1 BX crushed, refused | 66.05 | CM70489 | CLSD |
| 26-0043 | 2026-01-16 | MARNOLD | 3178326 | 48143 | Triple T Large Animal Service - Hays | SN28332 | E2 | Keyed 12 PK, cust wanted 1 | 273.9 | CM70490 | CLSD |
| 26-0044 | 2026-01-19 | JMEDINA | 3176955 | 42122 | Parkway Veterinary Hospital - Garden City | RP80814 | K1 | Cust ordered 300 mg in error, wanted 100 mg | 31.54 | CM70491 | CLSD |
| 26-0045 | 2026-01-19 | MARNOLD | 3177463 | 42073 | High Plains Cattle &amp; Vet Supply - Wray | SN14800 | E1 | Cust ordered Powder 4 oz 24 ct, keyed w/ Psyllium 25 lb. PU &amp; reship | 176.8 | CM70493 | CLSD |
| 26-0046 | 2026-01-19 | EBENNETT | 3177801 | 40568 | Parkway Pet Clinic - Hastings | RP83613 | C1 | 1 BT broken/leaking on arrival | 94.28 | CM70496 | CLSD |
| 26-0047 | 2026-01-19 | DGRANT | 3177958 | 49326 | Prairie Veterinary Associates - Garden City | SN57130 | W1 | Picked Equine 34 g, inv shows Bovine 15 g | 33.6 | CM70498 | CLSD |
| 26-0048 | 2026-01-19 | EBENNETT | 3178336 | 40221 | Rolling Hills Veterinary Associates | RP83613 | W1 | Picked 75 mg, inv shows 100 mg | 94.28 | CM70499 | CLSD |
| 26-0049 | 2026-01-20 | RHANSEN | 3177911 | 44697 | Four Corners Veterinary Clinic - Junction City | MP87773 | E1 | Cust ordered Calf Numbered 1-25, keyed Lg Blank Yellow 25 ct. PU &amp; reship | 97.6 | CM70501 | CLSD |
| 26-0050 | 2026-01-20 | JHILL | 3177959 | 46727 | Grand Island Dairy LLC | RP25575 | W2 | Inv'd 2 BT, rec'd 1 | 60.52 | CM70504 | CLSD |
| 26-0051 | 2026-01-20 | MARNOLD | 3177980 | 41171 | Colby Feeders Inc | RP82419 | E4 | Contract price not applied at entry | 6.11 | CM70507 | CLSD |
| 26-0052 | 2026-01-20 | JHILL | 3178180 | 44054 | Cross Timbers Veterinary Service | AS29750 | C1 | 1 BT broken/leaking on arrival | 13.33 | CM70510 | CLSD |
| 26-0053 | 2026-01-20 | DGRANT | 3178181 | 48585 | Four Corners Animal Clinic - Russell | AS29521 | E2 | Keyed 12 BX, cust wanted 6 | 57.6 | CM70511 | CLSD |
| 26-0054 | 2026-01-20 | MARNOLD | 3178358 | 40657 | Countryside Veterinary Clinic - Woodward | RP80188 | C1 | 1 BT broken/leaking on arrival | 7.95 | CM70512 | CLSD |
| 26-0055 | 2026-01-20 | JMEDINA | 3178392 | 46492 | Cross Timbers Veterinary Associates - Garden City | RP35264 | C2 | Left at wrong address, not recovered | 47.7 | CM70513 | CLSD |
| 26-0056 | 2026-01-20 | DGRANT | 3178488 | 45756 | Dodge City Bovine Vet Service | RP37066 | E2 | Keyed 24 BT, cust wanted 12 | 77.4 | CM70514 | CLSD |
| 26-0057 | 2026-01-20 | JMEDINA | 3178593 | 42522 | Sunup Dairy LLC | KB41721 | C3 | Vacc frozen on arrival | 58.3 | CM70516 | CLSD |
| 26-0058 | 2026-01-21 | JHILL | 3177503 | 46895 | Countryside Veterinary Associates - North Platte | RP88229 | W1 | Picked 300 mg, inv shows 100 mg | 44.8 | CM70518 | CLSD |

… (31 more rows in the original file)

## Order\_Desk\_Hours\_Jan2026.csv

[Open the file](inputs/Order_Desk_Hours_Jan2026.csv) · CSV table, 5 KB

| EmpID | Employee | UserID | WeekEnding | PayCode | PayCodeDesc | Hours |
|---|---|---|---|---|---|---|
| 27733 | Arnold, Miguel | MARNOLD | 01/02/2026 | 200 | PTO | 8.00 |
| 27733 | Arnold, Miguel | MARNOLD | 01/02/2026 | 210 | Holiday | 8.00 |
| 27733 | Arnold, Miguel | MARNOLD | 01/09/2026 | 110 | Order desk | 26.25 |
| 27733 | Arnold, Miguel | MARNOLD | 01/09/2026 | 130 | Returns desk | 9.75 |
| 27733 | Arnold, Miguel | MARNOLD | 01/09/2026 | 150 | Training/meeting | 4.00 |
| 27733 | Arnold, Miguel | MARNOLD | 01/16/2026 | 110 | Order desk | 27.25 |
| 27733 | Arnold, Miguel | MARNOLD | 01/16/2026 | 130 | Returns desk | 9.75 |
| 27733 | Arnold, Miguel | MARNOLD | 01/16/2026 | 150 | Training/meeting | 3.00 |
| 27733 | Arnold, Miguel | MARNOLD | 01/23/2026 | 110 | Order desk | 35.25 |
| 27733 | Arnold, Miguel | MARNOLD | 01/23/2026 | 130 | Returns desk | 4.75 |
| 27733 | Arnold, Miguel | MARNOLD | 01/30/2026 | 110 | Order desk | 30.25 |
| 27733 | Arnold, Miguel | MARNOLD | 01/30/2026 | 130 | Returns desk | 8.25 |
| 27733 | Arnold, Miguel | MARNOLD | 01/30/2026 | 150 | Training/meeting | 1.50 |
| 35192 | Bennett, Ethan | EBENNETT | 01/02/2026 | 110 | Order desk | 5.00 |
| 35192 | Bennett, Ethan | EBENNETT | 01/02/2026 | 130 | Returns desk | 1.00 |
| 35192 | Bennett, Ethan | EBENNETT | 01/02/2026 | 150 | Training/meeting | 2.00 |
| 35192 | Bennett, Ethan | EBENNETT | 01/02/2026 | 210 | Holiday | 8.00 |
| 35192 | Bennett, Ethan | EBENNETT | 01/09/2026 | 110 | Order desk | 34.50 |
| 35192 | Bennett, Ethan | EBENNETT | 01/09/2026 | 130 | Returns desk | 4.50 |
| 35192 | Bennett, Ethan | EBENNETT | 01/09/2026 | 150 | Training/meeting | 1.00 |
| 35192 | Bennett, Ethan | EBENNETT | 01/16/2026 | 110 | Order desk | 32.50 |
| 35192 | Bennett, Ethan | EBENNETT | 01/16/2026 | 130 | Returns desk | 6.00 |
| 35192 | Bennett, Ethan | EBENNETT | 01/16/2026 | 150 | Training/meeting | 1.50 |
| 35192 | Bennett, Ethan | EBENNETT | 01/23/2026 | 110 | Order desk | 19.50 |
| 35192 | Bennett, Ethan | EBENNETT | 01/23/2026 | 130 | Returns desk | 4.50 |
| 35192 | Bennett, Ethan | EBENNETT | 01/23/2026 | 200 | PTO | 16.00 |
| 35192 | Bennett, Ethan | EBENNETT | 01/30/2026 | 110 | Order desk | 33.00 |
| 35192 | Bennett, Ethan | EBENNETT | 01/30/2026 | 130 | Returns desk | 5.50 |
| 35192 | Bennett, Ethan | EBENNETT | 01/30/2026 | 150 | Training/meeting | 1.50 |
| 24460 | Grant, Delia | DGRANT | 01/02/2026 | 110 | Order desk | 5.00 |
| 24460 | Grant, Delia | DGRANT | 01/02/2026 | 130 | Returns desk | 1.00 |
| 24460 | Grant, Delia | DGRANT | 01/02/2026 | 160 | Reporting | 2.00 |
| 24460 | Grant, Delia | DGRANT | 01/02/2026 | 210 | Holiday | 8.00 |
| 24460 | Grant, Delia | DGRANT | 01/09/2026 | 110 | Order desk | 29.50 |
| 24460 | Grant, Delia | DGRANT | 01/09/2026 | 130 | Returns desk | 5.50 |
| 24460 | Grant, Delia | DGRANT | 01/09/2026 | 150 | Training/meeting | 1.00 |
| 24460 | Grant, Delia | DGRANT | 01/09/2026 | 160 | Reporting | 4.00 |
| 24460 | Grant, Delia | DGRANT | 01/16/2026 | 110 | Order desk | 33.50 |
| 24460 | Grant, Delia | DGRANT | 01/16/2026 | 130 | Returns desk | 5.50 |
| 24460 | Grant, Delia | DGRANT | 01/16/2026 | 150 | Training/meeting | 1.00 |
| 24460 | Grant, Delia | DGRANT | 01/23/2026 | 110 | Order desk | 32.00 |
| 24460 | Grant, Delia | DGRANT | 01/23/2026 | 130 | Returns desk | 5.50 |
| 24460 | Grant, Delia | DGRANT | 01/23/2026 | 150 | Training/meeting | 2.50 |
| 24460 | Grant, Delia | DGRANT | 01/30/2026 | 110 | Order desk | 33.50 |
| 24460 | Grant, Delia | DGRANT | 01/30/2026 | 130 | Returns desk | 6.50 |
| 18209 | Hansen, Rosa | RHANSEN | 01/02/2026 | 200 | PTO | 8.00 |
| 18209 | Hansen, Rosa | RHANSEN | 01/02/2026 | 210 | Holiday | 8.00 |
| 18209 | Hansen, Rosa | RHANSEN | 01/09/2026 | 110 | Order desk | 34.25 |
| 18209 | Hansen, Rosa | RHANSEN | 01/09/2026 | 130 | Returns desk | 5.75 |
| 18209 | Hansen, Rosa | RHANSEN | 01/16/2026 | 110 | Order desk | 25.50 |
| 18209 | Hansen, Rosa | RHANSEN | 01/16/2026 | 130 | Returns desk | 6.50 |
| 18209 | Hansen, Rosa | RHANSEN | 01/16/2026 | 200 | PTO | 8.00 |
| 18209 | Hansen, Rosa | RHANSEN | 01/23/2026 | 110 | Order desk | 31.75 |
| 18209 | Hansen, Rosa | RHANSEN | 01/23/2026 | 130 | Returns desk | 7.25 |
| 18209 | Hansen, Rosa | RHANSEN | 01/23/2026 | 150 | Training/meeting | 1.00 |
| 18209 | Hansen, Rosa | RHANSEN | 01/30/2026 | 110 | Order desk | 32.75 |
| 18209 | Hansen, Rosa | RHANSEN | 01/30/2026 | 130 | Returns desk | 6.25 |
| 18209 | Hansen, Rosa | RHANSEN | 01/30/2026 | 150 | Training/meeting | 1.00 |
| 21847 | Hill, Joe | JHILL | 01/02/2026 | 110 | Order desk | 7.00 |

… (25 more rows in the original file)
