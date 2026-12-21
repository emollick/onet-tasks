# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Charge\_Guide\_Rev\_2026-01.pdf

[Open the file](inputs/Charge_Guide_Rev_2026-01.pdf) · PDF, 65 KB

```
--- page 1 of 2 ---
Central Procurement Charge Guide
Larkhaven Hospitality Management, Inc.  |  Property Accounting and Procurement  |  Rev. January 5, 2026
Use this guide to charge consolidated purchases to the hotels. Each hotel belongs to a separate owner, so cost 
has to land on the hotel that received the goods, at what they actually cost us delivered.
1. Account string
HHH-DD-NNNN: hotel number, department, natural account. Example: 119-10-5330 is cleaning supplies, Rooms, 
Friendly Avenue. The entity code goes in its own field and comes from the Property List.
Dept
Name
Req Dept on receiving log
00
Balance sheet
(used with 1560, 1870 and 2235 only)
10
Rooms
RMS
20
Food & Beverage
F&B
35
Spa
SPA
60
Administrative & General
CORP
70
Property Operations & Maintenance
POM
The requesting department decides the department. The same item can be charged to two departments.
2. Natural accounts
Natural
Name
What goes here
1560
FF&E
Furniture, fixtures and equipment with a unit price of $1,000 or 
more. Dept 00.
1870
Pre-opening costs
See section 4. Dept 00.
2235
Accrued use tax
See section 3. Dept 00.
5310
Linen
Bed and bath linen, pool towels, shower curtains, robes, table linen, 
kitchen towels.
5320
Guest supplies
Anything left for or used up by the guest: bath amenities, tissue, 
cups, slippers, treatment lotions, in-room notepads and pens.
5330
Cleaning supplies
Chemicals, warewashing, can liners, roll towels, gloves.
5340
Operating supplies
Key cards and sleeves, door hangers, other department supplies not 
listed elsewhere.
5410
China and glassware
Plates, cups, stemware.
5420
Flatware
Forks, knives, spoons.
5430
Kitchen and banquet smallwares
Pans, chafers, utensils under $1,000 each.
5610
Electrical and lighting
Lamps, tubes, ballasts.
5620
HVAC
Filters, belts, PTAC parts.
5640
Locks and keys
Lock parts and lock batteries. Key cards go to 5340.
3. Costing

Quantity. Charge each hotel for what it received, not what it ordered. Back-orders are charged when they 
ship and bill.

--- page 2 of 2 ---

Discounts. A discount on the face of the invoice reduces the cost of the lines it applies to. Ignore prompt-
payment terms (2% 10 and the like); Corporate Treasury takes those.

Freight and delivery. Freight is part of the cost of the goods and goes to the same account. If the vendor bills 
it by location or by stop, each hotel gets its own billed amount. If the vendor bills one amount for the whole 
invoice, spread it by cartons received. Within a hotel, spread by cartons.

Sales tax. Tax is part of cost and follows the goods and freight it was charged on, at the rate for the delivery 
county.

Use tax. If a vendor did not charge tax, self-assess it on goods plus freight at the delivery county rate. Charge 
it to the same account as the goods and credit HHH-00-2235 for the same hotel, one credit row per hotel.

Returns and credit memos. Credit the account the item was charged to, including its discount and tax.

Pennies. Round to the cent on each distribution row. If an invoice is then off by pennies, adjust its largest 
row. On use tax, the 2235 credit equals the sum of that hotel's rounded tax rows.
4. Special locations

Hotels not yet open. Everything received before the opening date on the Property List goes to HHH-00-
1870, whatever the item or department. FF&E of $1,000 or more per unit still goes to HHH-00-1560.

Corporate office (900). Samples and standards-room stock go to 900-60-5340, whatever the item.

Reflagged hotels. Some vendors still ship under an old code. Use the former code column on the Property 
List and charge the current hotel number.
5. Who to ask
Charge rules and the upload: Russell Ortiz, Property Accounting. Vendors, POs and receipts: Evelyn Wells, Central 
Procurement.
```

## Charge\_Workbook\_Template.xlsx

[Open the file](inputs/Charge_Workbook_Template.xlsx) · Excel workbook, 9 KB

**Sheet: Field Notes**

| Central Procurement - Charge Workbook (form PCB-2, rev. 01/2026) |   |
|---|---|
| Cost Detail | One row per receiving log line, including RTV lines. Amounts in dollars. Net = merchandise after any discount on the invoice. Landed Cost = Net + Freight + Tax. Tax includes use tax where we self-assess. |
| Distribution | Upload layout. Do not rename, move or add columns. One row per invoice, PO and account. Credits are negative. Period as YYYY-MM, dates as MM/DD/YYYY. Line Amount = Net Merchandise + Freight + Tax. |
|   | 2235 use tax rows: put the negative amount in Tax, leave Net Merchandise and Freight at 0.00. |
|   | For each invoice the sum of Line Amount must equal the invoice total. The import rejects the whole batch if any invoice is off. |
|   | Line Desc: up to 30 characters, e.g. LINEN MAR BUY. |
| Hotel Summary | One row per hotel and account, with a subtotal for each hotel and a grand total. This is what the hotel controllers receive. Cost accounts only: leave off the 2235 rows. |
| Tie-Out | One row per invoice or credit memo, plus a batch total. Differences must be 0.00. |
| Batch ID | PCB-YYMM-nn. First batch of the month is 01. |

**Sheet: Cost Detail**

| Invoice No | PO No | Receipt No | Item No | Item Description | Hotel No | Req Dept | Account | Qty Rec | Price UOM | Qty in Price UOM | Unit Price | Merchandise | Discount | Net | Freight |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

… (more columns in the original file)

**Sheet: Distribution**

| Batch ID | Period | Entity | Vendor No | Invoice No | Invoice Date | PO No | Account | Net Merchandise | Freight | Tax | Line Amount | Line Desc |
|---|---|---|---|---|---|---|---|---|---|---|---|---|

**Sheet: Hotel Summary**

| Hotel No | Property | Account | Account Name | Net Merchandise | Freight | Tax | Total Charged |
|---|---|---|---|---|---|---|---|

**Sheet: Tie-Out**

| Invoice No | Vendor | Invoice Merch. Net of Discount | Invoice Freight | Invoice Tax | Invoice Total | Distributed Net Merch. | Distributed Freight | Distributed Tax | Distributed Total | Difference | Use Tax Accrued (2235) |
|---|---|---|---|---|---|---|---|---|---|---|---|

## Invoice\_Packet\_March\_2026.pdf

[Open the file](inputs/Invoice_Packet_March_2026.pdf) · PDF, 170 KB

```
--- page 1 of 8 ---
MATCHED TO PO / RCPT
OK TO CHARGE  E.W.  3/20/26
Piedmont Hospitality Textiles, Inc.
2140 Linwood Road, Gastonia, NC 28052 | (704) 555-0142 | AR@piedmonthosptextiles.com
BILL TO
Larkhaven Hospitality Management, Inc.
Attn: Central Procurement
1120 S Tryon St, Suite 700
Charlotte, NC 28203
SHIP TO: Drop ship, 13 locations (see recap)
INVOICE
Number
884213
Date
03/09/2026
Your P.O.
CP-260211
Terms
2% 10, Net 30
Ship via
Saia LTL / prepaid & add
Item
Description
Pack
Ord CS
Ship CS
B/O
Qty
U/M
Price
Dsc
Extension
BT2754-17W
Bath towel 27x54 17.0# white dobby
3 DZ
119
119
357
DZ
62.40
P
22,276.80
HT1630-45W
Hand towel 16x30 4.5# white dobby
10 DZ
40
40
400
DZ
17.85
P
7,140.00
WC1313-15W
Wash cloth 13x13 1.5# white
25 DZ
31
31
775
DZ
6.35
P
4,921.25
BM2030-07W
Bath mat 20x30 7.0# white
5 DZ
25
25
125
DZ
31.20
P
3,900.00
PT3060-12S
Pool towel 30x60 12.0# blue cabana stripe
2 DZ
25
23
2
46
DZ
74.50
P
3,427.00
SF108110-K
Sheet flat king 108x110 T250 white
2 DZ
49
49
98
DZ
148.00
P
14,504.00
SC788015-K
Sheet fitted king 78x80x15 T250 white
2 DZ
51
51
102
DZ
139.50
P
14,229.00
SF094110-Q
Sheet flat queen 94x110 T250 white
2 DZ
52
52
104
DZ
131.00
P
13,624.00
PC4236-STD
Pillowcase std 42x36 T250 white
12 DZ
29
29
348
DZ
22.60
P
7,864.80
SHC7174-HK
Shower curtain 71x74 hookless white
12 EA
25
25
300
EA
21.40
N
6,420.00
NAP20-SPBK
Napkin 20x20 spun poly black
20 DZ
33
33
660
DZ
8.90
P
5,874.00
TC9090-WHT
Tablecloth 90x90 spun poly white
1 DZ
37
36
1
36
DZ
118.00
P
4,248.00
BMP1619-GS
Bar mop 16x19 gold stripe
30 DZ
20
20
600
DZ
5.60
P
3,360.00
RB-KIM-TAN
Robe kimono waffle weave one size tan
12 EA
5
5
60
EA
24.75
N
1,485.00
Dsc: P = 2026 Program item, 4% volume discount applies. N = net price, no discount.
Merchandise
113,273.85
Less 4% program discount (P items)
(4,214.75)
Freight, prepaid & add
2,318.40
Sales tax (see recap)
7,803.48
INVOICE TOTAL
119,180.98

--- page 2 of 8 ---
MATCHED TO PO / RCPT
OK TO CHARGE  E.W.  3/20/26
Piedmont Hospitality Textiles, Inc. - Invoice 884213 - page 2
Ship-to recap
Location
City
Cartons
The Dunmore Uptown
Charlotte, NC
59
Arrowood Suites Charlotte South
Charlotte, NC
23
University Place Inn & Suites
Charlotte, NC
29
Speedway Gateway Hotel
Concord, NC
43
Bull City Commons Hotel
Durham, NC
41
Crabtree Station Suites
Raleigh, NC
25
Friendly Avenue Hotel
Greensboro, NC
25
Reems Creek Lodge & Spa
Weaverville, NC
75
Cape Fear Landing Hotel
Wilmington, NC
55
Twin City Arts Hotel
Winston-Salem, NC
93
Riverwalk Inn Rock Hill
Rock Hill, SC
21
Reedy River Hotel
Greenville, SC
47
Corporate Office - Charlotte
Charlotte, NC
2
Total
538
Sales tax recap (taxable amount = goods net of discount, plus freight)
Tax jurisdiction
Rate
Taxable amount
Tax
Buncombe Co., NC
7.00%
15,318.33
1,072.28
Cabarrus Co., NC
7.00%
8,331.19
583.18
Durham Co., NC
7.50%
8,473.00
635.48
Forsyth Co., NC
7.00%
19,201.79
1,344.13
Guilford Co., NC
6.75%
5,489.78
370.56
Mecklenburg Co., NC
7.25%
23,681.65
1,716.92
New Hanover Co., NC
7.00%
11,174.24
782.20
Wake Co., NC
7.25%
5,416.15
392.67
Greenville Co., SC
6.00%
9,434.14
566.05
York Co., SC
7.00%
4,857.23
340.01
Total tax
7,803.48
Back-ordered goods ship and bill separately. Claims for shortage within 10 days of receipt. No returns without an RA number.

--- page 3 of 8 ---
MATCHED TO PO / RCPT
OK TO CHARGE  E.W.  3/20/26
Ferncliff Guest Amenities, Inc.
70 Moonachie Avenue, Moonachie, NJ 07074 · 800-555-0177 · billing@ferncliffamenities.com
BILL TO
Larkhaven Hospitality Management, Inc.
Attn: Central Procurement
1120 S Tryon St, Suite 700
Charlotte, NC 28203
SHIP TO: See location freight recap
Invoice
Number
FGA-0617733
Date
03/06/2026
Your P.O.
CP-260212; CP-260218 (spa)
Terms
Net 30
Ship via
FedEx Freight / Ground
Item
Description
P.O.
Ordered
Shipped
B/O
U/M
Unit price
Amount
FC-1101
Bar soap 1.0 oz wrapped oatmeal, 500/cs
260212
61
61
CS
58.75
3,583.75
FC-2204
Shampoo dispenser refill 4/1 gal
260212
57
57
CS
71.20
4,058.40
FC-2205
Conditioner dispenser refill 4/1 gal
260212
44
42
2
CS
74.60
3,133.20
FC-2206
Body wash dispenser refill 4/1 gal
260212
55
55
CS
69.80
3,839.00
FC-3310
Body lotion 1 oz tube, 300/cs
260212
27
27
CS
66.40
1,792.80
FC-4012
Vanity kit boxed, 500/cs
260212
15
15
CS
47.25
708.75
FC-5120
Cup paper hot 10 oz individually wrapped, 900/cs
260212
36
36
CS
54.30
1,954.80
FC-5508
Laundry bag poly drawstring, 500/cs
260212
13
13
CS
38.90
505.70
FC-7701
Slipper spa closed toe terry, 100 pr/cs
260218
4
4
CS
132.00
528.00
FC-7714
Massage lotion unscented 4/1 gal
260218
3
3
CS
118.50
355.50
Merchandise
20,459.90
Freight (recap below)
1,743.05
NC / SC sales tax
1,560.42
Amount due
23,763.37
Freight by location
Ctns
Freight
The Dunmore Uptown (CLTUP)
35
179.05
Arrowood Suites Charlotte South (CLTAR)
24
139.04
Harris Boulevard Inn (CLTHB)
23
136.67
Speedway Gateway Hotel (USAGW)
25
150.75
Bull City Commons Hotel (RDUBC)
24
139.04
Crabtree Station Suites (RDUCS)
21
132.08
Friendly Avenue Hotel (GSOFA)
18
94.52
Reems Creek Lodge & Spa (AVLRC)
38
182.40
Cape Fear Landing Hotel (ILMCF)
27
160.04
Twin City Arts Hotel (INTTC)
33
172.31
Riverwalk Inn Rock Hill (RKHRW)
19
122.55
Reedy River Hotel (GSPRR)
25
119.75
Corporate Office - Charlotte (CORP)
1
14.85
Total
313
1,743.05
Tax jurisdiction
Rate
Taxable
Tax
Buncombe, NC
7.00%
3,062.85
214.40
Cabarrus, NC
7.00%
1,768.05
123.76
Durham, NC
7.50%
1,667.59
125.07
Forsyth, NC
7.00%
2,245.26
157.17
Guilford, NC
6.75%
1,245.12
84.05
Mecklenburg, NC
7.25%
5,816.01
421.66
New Hanover, NC
7.00%
1,851.49
129.60
Wake, NC
7.25%
1,489.48
107.99
Greenville, SC
6.00%
1,728.60
103.72
York, SC
7.00%
1,328.50
93.00
Total
1,560.42

--- page 4 of 8 ---
MATCHED TO PO / RCPT
OK TO CHARGE  E.W.  3/20/26
Metrolina Janitorial & Paper Supply Co.
4801 Wilkinson Blvd, Charlotte, NC 28208 704-555-0119
BILL TO
Larkhaven Hospitality Management, Inc.
Attn: Central Procurement
1120 S Tryon St, Suite 700
Charlotte, NC 28203
DELIVER TO: 12 PROPERTIES PER ROUTE SHEET
INVOICE
Number
2603-40418
Date
03/11/2026
Your P.O.
CP-260213
Terms
1% 10, Net 30
Route
OUR TRUCK
Cust #
LARKH01
ITEM
DESCRIPTION
SHP
U/M
PRICE
AMOUNT
TT-96500
Toilet tissue 2-ply 500 sht, 96 rl/cs
100
CS
52.40
5,240.00
FT-30100
Facial tissue 2-ply flat box, 30/cs
67
CS
27.85
1,865.95
RT-12350
Roll towel hardwound white 350 ft, 12/cs
29
CS
41.30
1,197.70
LN-2433N
Can liner 24x33 8 mic natural, 1000/cs
43
CS
24.60
1,057.80
LN-3858B
Can liner 38x58 1.5 mil black, 100/cs
48
CS
33.75
1,620.00
CH-NDQ4
Disinfectant cleaner neutral quat 4/1 gal
39
CS
43.20
1,684.80
CH-BTH4
Bathroom cleaner non-acid 4/1 gal
31
CS
39.95
1,238.45
CH-DMD4
Dish machine detergent solid 4/8 lb
24
CS
96.40
2,313.60
CH-SAN2
Sanitizer quat 2/2.5 gal
12
CS
58.10
697.20
GL-NIT-L
Glove nitrile pwd free large, 10/100
32
CS
61.50
1,968.00
MERCHANDISE
18,883.50
DELIVERY 12 STOPS @ 22.50
270.00
SALES TAX
1,340.59
TOTAL DUE
20,494.09
Tax jurisdiction
Rate
Taxable amount
Tax
Buncombe Co., NC
7.00%
2,047.15
143.30
Cabarrus Co., NC
7.00%
2,076.25
145.34
Durham Co., NC
7.50%
1,936.30
145.22
Forsyth Co., NC
7.00%
1,384.60
96.92
Guilford Co., NC
6.75%
842.00
56.84
Mecklenburg Co., NC
7.25%
4,834.40
350.49
New Hanover Co., NC
7.00%
2,317.40
162.22
Wake Co., NC
7.25%
795.60
57.68
Greenville Co., SC
6.00%
2,181.00
130.86
York Co., SC
7.00%
738.80
51.72
Total tax
1,340.59
DELIVERY CHARGE IS TAXABLE. ALL ITEMS SHIPPED COMPLETE.

--- page 5 of 8 ---
MATCHED TO PO / RCPT
OK TO CHARGE  E.W.  3/20/26
Sandhills Hotel & Restaurant Supply
1609 Spring Garden Street, Greensboro, NC 27403 | Tel 336.555.0163 | ar@sandhillshrs.com
BILL TO
Larkhaven Hospitality Management, Inc.
Attn: Central Procurement
1120 S Tryon St, Suite 700
Charlotte, NC 28203
SHIP TO: Drop ship to properties per PO
SALES INVOICE
Number
SI-117906
Date
03/12/2026
Your P.O.
CP-260214
Terms
Net 30
Salesperson
House
Ship via
R+L Carriers
Item no.
Description
Pack
Ctns
Qty
UOM
Unit price
Line total
CH-DP1025
Plate dinner 10-1/4" rolled edge bright white
1 DZ
67
67
DZ
88.20
5,909.40
CH-CUP75
Cup coffee 7.5 oz stacking bright white
3 DZ
13
39
DZ
46.80
1,825.20
GW-GOB12
Goblet water 12 oz stemmed
2 DZ
42
84
DZ
39.60
3,326.40
GW-WIN14
Glass wine 14 oz tall stem
2 DZ
26
52
DZ
57.90
3,010.80
FW-DF188
Fork dinner 18/8 stainless
3 DZ
23
69
DZ
31.45
2,170.05
FW-TS188
Teaspoon 18/8 stainless
6 DZ
16
96
DZ
19.80
1,900.80
SW-SP1826
Sheet pan full size 18 ga alum
12 EA
11
132
EA
13.95
1,841.40
SW-CHF8R
Chafer 8 qt rectangular roll top stainless
1 EA
17
17
EA
268.00
4,556.00
LC-BC48BR
Luggage cart birdcage 48" brushed stainless
1 EA
5
5
EA
1,385.00
6,925.00
Subtotal
31,465.05
Freight (220 ctns)
684.25
Sales tax
2,243.63
Invoice total
34,392.93
Tax jurisdiction
Rate
Taxable amount
Tax
Buncombe Co., NC
7.00%
3,881.78
271.72
Cabarrus Co., NC
7.00%
3,506.79
245.48
Durham Co., NC
7.50%
2,385.30
178.90
Forsyth Co., NC
7.00%
9,610.37
672.73
Mecklenburg Co., NC
7.25%
6,316.04
457.91
New Hanover Co., NC
7.00%
2,994.86
209.64
Greenville Co., SC
6.00%
3,454.16
207.25
Total tax
2,243.63
Open stock china and flatware ship in full inner packs. Inspect cartons for breakage before signing the delivery receipt.

--- page 6 of 8 ---
MATCHED TO PO / RCPT
OK TO CHARGE  E.W.  3/20/26
Queen City Lamp & Filter Supply
3317 N Graham St, Charlotte, NC 28206 - 704-555-0188 - Lamps / Ballasts / Filters
BILL TO
Larkhaven Hospitality Management, Inc.
Attn: Central Procurement
1120 S Tryon St, Suite 700
Charlotte, NC 28203
SHIP TO: Properties per PO schedule
INVOICE
Number
QC 55082
Date
03/10/2026
Your P.O.
CP-260215
Terms
Net 30
F.O.B.
Destination, freight included
Catalog no.
Description
Ord
Shp
B/O
U/M
Price
Amount
LED9A19-27K
Lamp LED A19 9W 2700K E26, 24/cs
34
34
CS
51.60
1,754.40
LED11P30-30
Lamp LED PAR30 11W 3000K, 12/cs
12
12
CS
74.40
892.80
LED15T8-40K
Tube LED T8 15W 4000K bypass, 25/cs
11
11
CS
118.75
1,306.25
FLT-PTAC15
Filter PTAC washable 15-1/4 x 7-1/2, 10/cs
46
43
3
CS
36.50
1,569.50
FLT-20202
Filter pleated 20x20x2 MERV 8, 12/cs
31
31
CS
58.20
1,804.20
BAT-AALK144
Battery AA alkaline industrial (door locks), 144/cs
13
13
CS
62.64
814.32
Merchandise
8,141.47
Freight
Included
Sales tax
572.49
PLEASE PAY
8,713.96
Tax jurisdiction
Rate
Taxable amount
Tax
Buncombe Co., NC
7.00%
895.70
62.70
Cabarrus Co., NC
7.00%
820.69
57.45
Durham Co., NC
7.50%
554.24
41.57
Forsyth Co., NC
7.00%
621.39
43.50
Guilford Co., NC
6.75%
502.64
33.93
Mecklenburg Co., NC
7.25%
2,272.40
164.75
New Hanover Co., NC
7.00%
1,019.04
71.33
Wake Co., NC
7.25%
452.59
32.81
Greenville Co., SC
6.00%
574.54
34.47
York Co., SC
7.00%
428.24
29.98
Total tax
572.49

--- page 7 of 8 ---
MATCHED TO PO / RCPT
OK TO CHARGE  E.W.  3/20/26
Green Mountain Card & Print
88 Pine Street, Burlington, VT 05401 | 802-555-0126 | orders@greenmtncard.com
BILL TO
Larkhaven Hospitality Management, Inc.
Attn: Central Procurement
1120 S Tryon St, Suite 700
Charlotte, NC 28203
SHIP TO: UPS Ground to properties per PO list
INVOICE
Number
26-1194
Date
03/13/2026
Your P.O.
CP-260216
Terms
Net 30
Job ref
LHM-SPRING-26
Item
Description
Pack/ctn
Ctns
Qty
Unit
Price
Amount
KC-RFID-LH
Key card RFID 2-sided Larkhaven art
2 M
19
38
M
318.00
12,084.00
KS-2PKT
Key card sleeve 2-pocket printed
2 M
16
32
M
74.50
2,384.00
DH-DNDSVC
Door hanger DND / service, 500/cs
500 EA
15
15
CS
96.00
1,440.00
NP-4055
Notepad guest room 4x5.5 25 sht, 500/cs
500 EA
22
22
CS
142.00
3,124.00
PN-LHSTK
Pen stick guest room imprinted, 1000/cs
1000 EA
14
14
CS
187.00
2,618.00
Subtotal
21,650.00
UPS Ground (86 ctns)
412.80
Sales tax
0.00
Total
22,062.80
M = per thousand. Sales tax is collected on Vermont deliveries only. We are not registered to collect tax in NC or SC; any use tax due is the
responsibility of the purchaser.

--- page 8 of 8 ---
MATCHED TO PO / RCPT
OK TO CHARGE  E.W.  3/20/26
Piedmont Hospitality Textiles, Inc.
2140 Linwood Road, Gastonia, NC 28052 | (704) 555-0142 | AR@piedmonthosptextiles.com
BILL TO
Larkhaven Hospitality Management, Inc.
Attn: Central Procurement
1120 S Tryon St, Suite 700
Charlotte, NC 28203
RETURNED FROM: Reems Creek Lodge & Spa,
75 Parker Cove Rd, Weaverville, NC
CREDIT MEMO
Number
CM-30952
Date
03/13/2026
Your P.O.
CP-260142
Terms
Apply to account
Orig. invoice
881046 (02/10/2026)
RA no.
5517
Item
Description
Pack
CS ret.
Qty
U/M
Price
Dsc
Credit
SC788015-K
Sheet fitted king 78x80x15 T250 white
2 DZ
4
8
DZ
139.50
P
(1,116.00)
Merchandise
(1,116.00)
4% program discount reversed
44.64
Sales tax, Buncombe Co., NC 7.00%
(75.00)
TOTAL CREDIT
(1,146.36)
Reason: fitted king shipped with wrong pocket depth. Goods received at Gastonia 03/13/2026 in saleable condition, no restocking charge. Pickup at
our expense.
```

## Property\_List.xlsx

[Open the file](inputs/Property_List.xlsx) · Excel workbook, 7 KB

**Sheet: Properties**

| Property List - Purchasing |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Maintained by Property Accounting. Updated 03/02/2026. Tax rate = combined state and local general rate at the delivery address. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hotel No | Ship-To Code | Former Ship-To Code | Property | Formerly | Entity | Owner Entity | Delivery Address | City | State | County | Sales/Use Tax Rate | Rooms | F&amp;B | Spa | Status |
| 101 | CLTUP |   | The Dunmore Uptown |   | LH01 | Dunmore Uptown Owner LLC | 214 W 5th St | Charlotte | NC | Mecklenburg | 0.0725 | 246 | Y | N | Open |
| 104 | CLTAR |   | Arrowood Suites Charlotte South |   | LH04 | Arrowood Lodging Partners LLC | 8810 Red Oak Blvd | Charlotte | NC | Mecklenburg | 0.0725 | 128 | N | N | Open |
| 107 | CLTUN | CLTHB | University Place Inn &amp; Suites | Harris Boulevard Inn (reflagged 10/01/2025) | LH07 | Harris Blvd Hotel Associates LLC | 9205 J M Keynes Dr | Charlotte | NC | Mecklenburg | 0.0725 | 142 | N | N | Open |
| 110 | USAGW |   | Speedway Gateway Hotel |   | LH10 | Gateway Concord Hotel LLC | 5460 Bruton Smith Blvd | Concord | NC | Cabarrus | 0.07 | 168 | Y | N | Open |
| 113 | RDUBC |   | Bull City Commons Hotel |   | LH13 | Triangle Hospitality Owner II LLC | 318 Blackwell St | Durham | NC | Durham | 0.075 | 154 | Y | N | Open |
| 116 | RDUCS |   | Crabtree Station Suites |   | LH13 | Triangle Hospitality Owner II LLC | 4420 Creedmoor Rd | Raleigh | NC | Wake | 0.0725 | 136 | N | N | Open |
| 119 | GSOFA |   | Friendly Avenue Hotel |   | LH19 | Friendly Avenue Lodging LLC | 3302 W Friendly Ave | Greensboro | NC | Guilford | 0.0675 | 118 | N | N | Open |
| 122 | AVLRC |   | Reems Creek Lodge &amp; Spa |   | LH22 | Reems Creek Resort Holdings LLC | 75 Parker Cove Rd | Weaverville | NC | Buncombe | 0.07 | 212 | Y | Y | Open |
| 125 | ILMCF |   | Cape Fear Landing Hotel |   | LH25 | Cape Fear Landing Owner LLC | 110 Nutt St | Wilmington | NC | New Hanover | 0.07 | 186 | Y | N | Open |
| 128 | INTTC |   | Twin City Arts Hotel |   | LH28 | Twin City Arts Hotel Owner LLC | 601 N Trade St | Winston-Salem | NC | Forsyth | 0.07 | 132 | Y | N | Pre-opening - opens 04/21/2026 |
| 201 | RKHRW |   | Riverwalk Inn Rock Hill |   | LH51 | Riverwalk Lodging LLC | 655 Herrons Ferry Rd | Rock Hill | SC | York | 0.07 | 110 | N | N | Open |
| 204 | GSPRR |   | Reedy River Hotel |   | LH54 | Reedy River Hotel Owner LLC | 220 S Main St | Greenville | SC | Greenville | 0.06 | 174 | Y | N | Open |
| 900 | CORP |   | Corporate Office - Charlotte |   | LH00 | Larkhaven Hospitality Management, Inc. | 1120 S Tryon St, Suite 700 | Charlotte | NC | Mecklenburg | 0.0725 |   | N | N | Office |

… (more columns in the original file)

## Receiving\_Log\_March\_2026.xlsx

[Open the file](inputs/Receiving_Log_March_2026.xlsx) · Excel workbook, 41 KB

**Sheet: Receipts**

| Receiving Log - Central Procurement POs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Export from BuyDesk  \|  receipt dates 03/05/2026 - 03/20/2026  \|  run 03/20/2026 4:12 PM |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Receipt No | Type | Rec Date | PO No | PO Line | Vendor No | Vendor | Item No | Item Description | Ship-To | Req Dept | Qty Ord | Qty Rec | Rec UOM | Ctns | Note |
| R26311 | RCPT | 2026-03-09 | CP-260212 | 10 | V10544 | Ferncliff Guest Amenities, Inc. | FC-1101 | Bar soap 1.0 oz wrapped oatmeal, 500/cs | CLTUP | RMS | 8 | 8 | CS | 8 |   |
| R26311 | RCPT | 2026-03-09 | CP-260212 | 20 | V10544 | Ferncliff Guest Amenities, Inc. | FC-2204 | Shampoo dispenser refill 4/1 gal | CLTUP | RMS | 8 | 8 | CS | 8 |   |
| R26311 | RCPT | 2026-03-09 | CP-260212 | 30 | V10544 | Ferncliff Guest Amenities, Inc. | FC-2205 | Conditioner dispenser refill 4/1 gal | CLTUP | RMS | 5 | 5 | CS | 5 |   |
| R26311 | RCPT | 2026-03-09 | CP-260212 | 40 | V10544 | Ferncliff Guest Amenities, Inc. | FC-2206 | Body wash dispenser refill 4/1 gal | CLTUP | RMS | 8 | 8 | CS | 8 |   |
| R26311 | RCPT | 2026-03-09 | CP-260212 | 70 | V10544 | Ferncliff Guest Amenities, Inc. | FC-5120 | Cup paper hot 10 oz individually wrapped, 900/cs | CLTUP | RMS | 4 | 4 | CS | 4 |   |
| R26311 | RCPT | 2026-03-09 | CP-260212 | 80 | V10544 | Ferncliff Guest Amenities, Inc. | FC-5508 | Laundry bag poly drawstring, 500/cs | CLTUP | RMS | 2 | 2 | CS | 2 |   |
| R26312 | RCPT | 2026-03-09 | CP-260212 | 10 | V10544 | Ferncliff Guest Amenities, Inc. | FC-1101 | Bar soap 1.0 oz wrapped oatmeal, 500/cs | CLTAR | RMS | 5 | 5 | CS | 5 |   |
| R26312 | RCPT | 2026-03-09 | CP-260212 | 20 | V10544 | Ferncliff Guest Amenities, Inc. | FC-2204 | Shampoo dispenser refill 4/1 gal | CLTAR | RMS | 4 | 4 | CS | 4 |   |
| R26312 | RCPT | 2026-03-09 | CP-260212 | 30 | V10544 | Ferncliff Guest Amenities, Inc. | FC-2205 | Conditioner dispenser refill 4/1 gal | CLTAR | RMS | 3 | 3 | CS | 3 |   |
| R26312 | RCPT | 2026-03-09 | CP-260212 | 40 | V10544 | Ferncliff Guest Amenities, Inc. | FC-2206 | Body wash dispenser refill 4/1 gal | CLTAR | RMS | 4 | 4 | CS | 4 |   |
| R26312 | RCPT | 2026-03-09 | CP-260212 | 50 | V10544 | Ferncliff Guest Amenities, Inc. | FC-3310 | Body lotion 1 oz tube, 300/cs | CLTAR | RMS | 3 | 3 | CS | 3 |   |
| R26312 | RCPT | 2026-03-09 | CP-260212 | 60 | V10544 | Ferncliff Guest Amenities, Inc. | FC-4012 | Vanity kit boxed, 500/cs | CLTAR | RMS | 1 | 1 | CS | 1 |   |
| R26312 | RCPT | 2026-03-09 | CP-260212 | 70 | V10544 | Ferncliff Guest Amenities, Inc. | FC-5120 | Cup paper hot 10 oz individually wrapped, 900/cs | CLTAR | RMS | 3 | 3 | CS | 3 |   |
| R26312 | RCPT | 2026-03-09 | CP-260212 | 80 | V10544 | Ferncliff Guest Amenities, Inc. | FC-5508 | Laundry bag poly drawstring, 500/cs | CLTAR | RMS | 1 | 1 | CS | 1 |   |
| R26313 | RCPT | 2026-03-09 | CP-260212 | 10 | V10544 | Ferncliff Guest Amenities, Inc. | FC-1101 | Bar soap 1.0 oz wrapped oatmeal, 500/cs | CLTHB | RMS | 4 | 4 | CS | 4 |   |
| R26313 | RCPT | 2026-03-09 | CP-260212 | 20 | V10544 | Ferncliff Guest Amenities, Inc. | FC-2204 | Shampoo dispenser refill 4/1 gal | CLTHB | RMS | 4 | 4 | CS | 4 |   |
| R26313 | RCPT | 2026-03-09 | CP-260212 | 30 | V10544 | Ferncliff Guest Amenities, Inc. | FC-2205 | Conditioner dispenser refill 4/1 gal | CLTHB | RMS | 3 | 3 | CS | 3 |   |
| R26313 | RCPT | 2026-03-09 | CP-260212 | 40 | V10544 | Ferncliff Guest Amenities, Inc. | FC-2206 | Body wash dispenser refill 4/1 gal | CLTHB | RMS | 4 | 4 | CS | 4 |   |
| R26313 | RCPT | 2026-03-09 | CP-260212 | 50 | V10544 | Ferncliff Guest Amenities, Inc. | FC-3310 | Body lotion 1 oz tube, 300/cs | CLTHB | RMS | 3 | 3 | CS | 3 |   |
| R26313 | RCPT | 2026-03-09 | CP-260212 | 60 | V10544 | Ferncliff Guest Amenities, Inc. | FC-4012 | Vanity kit boxed, 500/cs | CLTHB | RMS | 2 | 2 | CS | 2 |   |
| R26313 | RCPT | 2026-03-09 | CP-260212 | 70 | V10544 | Ferncliff Guest Amenities, Inc. | FC-5120 | Cup paper hot 10 oz individually wrapped, 900/cs | CLTHB | RMS | 3 | 3 | CS | 3 |   |
| R26314 | RCPT | 2026-03-09 | CP-260212 | 10 | V10544 | Ferncliff Guest Amenities, Inc. | FC-1101 | Bar soap 1.0 oz wrapped oatmeal, 500/cs | USAGW | RMS | 6 | 6 | CS | 6 |   |
| R26314 | RCPT | 2026-03-09 | CP-260212 | 20 | V10544 | Ferncliff Guest Amenities, Inc. | FC-2204 | Shampoo dispenser refill 4/1 gal | USAGW | RMS | 4 | 4 | CS | 4 |   |
| R26314 | RCPT | 2026-03-09 | CP-260212 | 30 | V10544 | Ferncliff Guest Amenities, Inc. | FC-2205 | Conditioner dispenser refill 4/1 gal | USAGW | RMS | 4 | 4 | CS | 4 |   |
| R26314 | RCPT | 2026-03-09 | CP-260212 | 40 | V10544 | Ferncliff Guest Amenities, Inc. | FC-2206 | Body wash dispenser refill 4/1 gal | USAGW | RMS | 5 | 5 | CS | 5 |   |
| R26314 | RCPT | 2026-03-09 | CP-260212 | 50 | V10544 | Ferncliff Guest Amenities, Inc. | FC-3310 | Body lotion 1 oz tube, 300/cs | USAGW | RMS | 3 | 3 | CS | 3 |   |
| R26314 | RCPT | 2026-03-09 | CP-260212 | 60 | V10544 | Ferncliff Guest Amenities, Inc. | FC-4012 | Vanity kit boxed, 500/cs | USAGW | RMS | 2 | 2 | CS | 2 |   |
| R26314 | RCPT | 2026-03-09 | CP-260212 | 80 | V10544 | Ferncliff Guest Amenities, Inc. | FC-5508 | Laundry bag poly drawstring, 500/cs | USAGW | RMS | 1 | 1 | CS | 1 |   |
| R26315 | RCPT | 2026-03-09 | CP-260212 | 10 | V10544 | Ferncliff Guest Amenities, Inc. | FC-1101 | Bar soap 1.0 oz wrapped oatmeal, 500/cs | RKHRW | RMS | 4 | 4 | CS | 4 |   |
| R26315 | RCPT | 2026-03-09 | CP-260212 | 20 | V10544 | Ferncliff Guest Amenities, Inc. | FC-2204 | Shampoo dispenser refill 4/1 gal | RKHRW | RMS | 4 | 4 | CS | 4 |   |
| R26315 | RCPT | 2026-03-09 | CP-260212 | 30 | V10544 | Ferncliff Guest Amenities, Inc. | FC-2205 | Conditioner dispenser refill 4/1 gal | RKHRW | RMS | 2 | 2 | CS | 2 |   |
| R26315 | RCPT | 2026-03-09 | CP-260212 | 40 | V10544 | Ferncliff Guest Amenities, Inc. | FC-2206 | Body wash dispenser refill 4/1 gal | RKHRW | RMS | 3 | 3 | CS | 3 |   |
| R26315 | RCPT | 2026-03-09 | CP-260212 | 50 | V10544 | Ferncliff Guest Amenities, Inc. | FC-3310 | Body lotion 1 oz tube, 300/cs | RKHRW | RMS | 2 | 2 | CS | 2 |   |
| R26315 | RCPT | 2026-03-09 | CP-260212 | 60 | V10544 | Ferncliff Guest Amenities, Inc. | FC-4012 | Vanity kit boxed, 500/cs | RKHRW | RMS | 1 | 1 | CS | 1 |   |
| R26315 | RCPT | 2026-03-09 | CP-260212 | 70 | V10544 | Ferncliff Guest Amenities, Inc. | FC-5120 | Cup paper hot 10 oz individually wrapped, 900/cs | RKHRW | RMS | 2 | 2 | CS | 2 |   |
| R26315 | RCPT | 2026-03-09 | CP-260212 | 80 | V10544 | Ferncliff Guest Amenities, Inc. | FC-5508 | Laundry bag poly drawstring, 500/cs | RKHRW | RMS | 1 | 1 | CS | 1 |   |
| R26316 | RCPT | 2026-03-09 | CP-260212 | 20 | V10544 | Ferncliff Guest Amenities, Inc. | FC-2204 | Shampoo dispenser refill 4/1 gal | CORP | CORP | 1 | 1 | CS | 1 |   |
| R26317 | RCPT | 2026-03-10 | CP-260211 | 10 | V10227 | Piedmont Hospitality Textiles, Inc. | BT2754-17W | Bath towel 27x54 17.0# white dobby | CLTUP | RMS | 13 | 9 | CS | 9 | Partial, bal. on 2nd pallet |
| R26317 | RCPT | 2026-03-10 | CP-260211 | 20 | V10227 | Piedmont Hospitality Textiles, Inc. | HT1630-45W | Hand towel 16x30 4.5# white dobby | CLTUP | RMS | 4 | 4 | CS | 4 |   |
| R26317 | RCPT | 2026-03-10 | CP-260211 | 30 | V10227 | Piedmont Hospitality Textiles, Inc. | WC1313-15W | Wash cloth 13x13 1.5# white | CLTUP | RMS | 3 | 3 | CS | 3 |   |
| R26317 | RCPT | 2026-03-10 | CP-260211 | 40 | V10227 | Piedmont Hospitality Textiles, Inc. | BM2030-07W | Bath mat 20x30 7.0# white | CLTUP | RMS | 4 | 4 | CS | 4 |   |
| R26317 | RCPT | 2026-03-10 | CP-260211 | 60 | V10227 | Piedmont Hospitality Textiles, Inc. | SF108110-K | Sheet flat king 108x110 T250 white | CLTUP | RMS | 6 | 6 | CS | 6 |   |
| R26317 | RCPT | 2026-03-10 | CP-260211 | 70 | V10227 | Piedmont Hospitality Textiles, Inc. | SC788015-K | Sheet fitted king 78x80x15 T250 white | CLTUP | RMS | 6 | 6 | CS | 6 |   |
| R26317 | RCPT | 2026-03-10 | CP-260211 | 80 | V10227 | Piedmont Hospitality Textiles, Inc. | SF094110-Q | Sheet flat queen 94x110 T250 white | CLTUP | RMS | 5 | 5 | CS | 5 |   |
| R26317 | RCPT | 2026-03-10 | CP-260211 | 90 | V10227 | Piedmont Hospitality Textiles, Inc. | PC4236-STD | Pillowcase std 42x36 T250 white | CLTUP | RMS | 4 | 4 | CS | 4 |   |
| R26317 | RCPT | 2026-03-10 | CP-260211 | 110 | V10227 | Piedmont Hospitality Textiles, Inc. | NAP20-SPBK | Napkin 20x20 spun poly black | CLTUP | F&amp;B | 4 | 4 | CS | 4 |   |
| R26317 | RCPT | 2026-03-10 | CP-260211 | 120 | V10227 | Piedmont Hospitality Textiles, Inc. | TC9090-WHT | Tablecloth 90x90 spun poly white | CLTUP | F&amp;B | 6 | 6 | CS | 6 |   |
| R26317 | RCPT | 2026-03-10 | CP-260211 | 130 | V10227 | Piedmont Hospitality Textiles, Inc. | BMP1619-GS | Bar mop 16x19 gold stripe | CLTUP | F&amp;B | 4 | 4 | CS | 4 |   |
| R26318 | RCPT | 2026-03-10 | CP-260211 | 10 | V10227 | Piedmont Hospitality Textiles, Inc. | BT2754-17W | Bath towel 27x54 17.0# white dobby | CLTAR | RMS | 7 | 7 | CS | 7 |   |
| R26318 | RCPT | 2026-03-10 | CP-260211 | 20 | V10227 | Piedmont Hospitality Textiles, Inc. | HT1630-45W | Hand towel 16x30 4.5# white dobby | CLTAR | RMS | 2 | 2 | CS | 2 |   |
| R26318 | RCPT | 2026-03-10 | CP-260211 | 30 | V10227 | Piedmont Hospitality Textiles, Inc. | WC1313-15W | Wash cloth 13x13 1.5# white | CLTAR | RMS | 2 | 2 | CS | 2 |   |
| R26318 | RCPT | 2026-03-10 | CP-260211 | 40 | V10227 | Piedmont Hospitality Textiles, Inc. | BM2030-07W | Bath mat 20x30 7.0# white | CLTAR | RMS | 2 | 2 | CS | 2 |   |
| R26318 | RCPT | 2026-03-10 | CP-260211 | 70 | V10227 | Piedmont Hospitality Textiles, Inc. | SC788015-K | Sheet fitted king 78x80x15 T250 white | CLTAR | RMS | 2 | 2 | CS | 2 |   |
| R26318 | RCPT | 2026-03-10 | CP-260211 | 80 | V10227 | Piedmont Hospitality Textiles, Inc. | SF094110-Q | Sheet flat queen 94x110 T250 white | CLTAR | RMS | 4 | 4 | CS | 4 |   |
| R26318 | RCPT | 2026-03-10 | CP-260211 | 90 | V10227 | Piedmont Hospitality Textiles, Inc. | PC4236-STD | Pillowcase std 42x36 T250 white | CLTAR | RMS | 2 | 2 | CS | 2 |   |
| R26318 | RCPT | 2026-03-10 | CP-260211 | 100 | V10227 | Piedmont Hospitality Textiles, Inc. | SHC7174-HK | Shower curtain 71x74 hookless white | CLTAR | RMS | 2 | 2 | CS | 2 |   |
| R26319 | RCPT | 2026-03-10 | CP-260211 | 10 | V10227 | Piedmont Hospitality Textiles, Inc. | BT2754-17W | Bath towel 27x54 17.0# white dobby | CLTUN | RMS | 8 | 8 | CS | 8 |   |

… (444 more rows in the original file)
