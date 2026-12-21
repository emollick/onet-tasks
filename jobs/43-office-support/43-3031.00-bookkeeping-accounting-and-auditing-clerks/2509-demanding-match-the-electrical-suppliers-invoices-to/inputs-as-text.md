# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AP-12\_matching\_procedure.docx

[Open the file](inputs/AP-12_matching_procedure.docx) · Word document, 37 KB

#### AP-12 Matching supplier invoices to purchase orders

Ostrander Electric Group, Accounts Payable. Revision 6, effective 04/01/2025. Owner: L. Hudson.

##### 1. Matching

- An invoice is matched to the PO the goods were ordered on. Each PO is for one job and one delivery point.

- Work by invoice line. Where one line covers goods from two POs, split it into two rows.

- Only Purchasing can change the item, quantity or price on a PO. A signed change order or an email from the buyer is enough.

- Goods bought with no PO are not put on another PO. Status N, and Purchasing is asked for a confirming PO.

##### 2. Register

- One row for each invoice line. Freight and other charges get their own row, PO line FRT.

- Restate quantity and price in the PO unit of measure. Lot POs are the exception: show the invoice quantity and price, and put PO line 1.

- All amounts are before sales tax. Voucher entry works out the tax on what is released.

- Skip lines where nothing shipped.

- Documents in the packet that are not bills get one row, status X, no amounts.

- Credits are negative rows on the PO line they correct.

##### 3. What is released

- Release quantity is the least of: quantity billed, quantity open on the PO line, and quantity received and not already matched to an invoice. If two invoices compete for the same quantity, the earlier shipment takes it. Post credits first.

- Received means on the receiving log or on a signed field ticket.

- Price: if the billed price is over the PO price by 2% or less, and by \$75 or less on the line, release as billed. Otherwise release at the PO price and hold the whole difference. Billed under the PO price: release as billed.

- A line billing an item Purchasing did not order is held in full, unless the buyer has accepted it.

- Freight and other charges are released only where the PO terms make them ours, and only once the goods are in.

- Billed = released + held on every row.

##### 4. Status

- M released in full

- P released in part

- H matched to a PO, nothing released

- N no PO

- D already billed on another document

- X not a bill

##### 5. Period

- Goods go in the month title passes to us. Freight follows the goods. Services go in the month they are done.

- Fill in the period on held rows too. Leave it blank for D and X, and for services not yet done.

- A credit or rebill goes in the period of the original shipment while that period is still open.

##### 6. PO log

- One row for each priced PO line, including change orders. BOM lines under a lot price are not logged separately. Log a lot PO in dollars.

- Matched quantity is released quantity, net of credits. Held quantity stays open.

- Open \$ is open quantity at the current PO price.

- Received, not billed is what is on site with no invoice seen, at PO price.

- Freight is not logged.

## crestmont\_credit\_rebill.eml

[Open the file](inputs/crestmont_credit_rebill.eml) · email, 1 KB

```
From: Alejandra Franklin <afranklin@crestmontelectricsupply.com>
To: OEG Accounts Payable <ap@ostranderelectricgroup.com>
Date: Wed, 07 Jan 2026 10:42:00 -0800
Subject: S104-3812 and your December account

Hi,

S104-3812 was billed to the Crenshaw job but the truck went to the harbor. Credit S106-0117 and new invoice S106-0118 are in the mail to you, so please don't pay S104-3812.

I also have G207-0552 past 15 days with no payment. Our Gardena branch took over part of your account in December, so you will see some G numbers from now on. Can you get that one into this week's run?

The 12/31 statement is enclosed with the invoices. If you are missing anything on it let me know and I will send a copy.

Alejandra Franklin
Credit Dept, Crestmont Electric Supply Co.
```

## delroy\_48302\_xhhw.eml

[Open the file](inputs/delroy_48302_xhhw.eml) · email, 1 KB

```
From: James Lewis <jlewis@ostranderelectricgroup.com>
To: OEG Accounts Payable <ap@ostranderelectricgroup.com>
Cc: Billy Nichols <bnichols@ostranderelectricgroup.com>
Date: Tue, 16 Dec 2025 15:08:00 -0800
Subject: Delroy 48302 - #6

Delroy was out of #6 THHN for line 2 on 48302 and sent #6 XHHW-2 copper instead. Nichols is fine with it and so am I. Same price. This is only for line 2 on that PO.

James Lewis
Purchasing
```

## field\_tickets\_not\_keyed.pdf

[Open the file](inputs/field_tickets_not_keyed.pdf) · PDF, 828 KB

10 drawn or scanned pages (828 KB).

## invoice\_packet\_010926.pdf

[Open the file](inputs/invoice_packet_010926.pdf) · PDF, 1.2 MB

```
--- page 1 of 85 ---
Stanhope Switchgear & Controls
INVOICE
900 Foundry Rd, Florence, SC 29501   (843) 555-0163
SOLD TO
SHIP TO
OSTRANDER ELECTRIC GROUP
ACCOUNTS PAYABLE
2121 S ALAMEDA ST
LOS ANGELES, CA 90021
OSTRANDER ELECTRIC GROUP
HARBOR GATEWAY SITE
15580 S FIGUEROA ST, LOS ANGELES, CA 90248
INVOICE NO
SI-70338
DATE
12/09/25
CUST PO
048019
JOB
HARBOR GTWY DH2
SHIPPED
12/08/25
PKG SLIP
ST41100
SHIP VIA
FLATBED
FOB
FACTORY
TERMS
NET 30
PAGE
1 OF 1
ITEM
DESCRIPTION
QTY
UNIT PRICE
AMOUNT
17Q462
PNLBD LP 225A 42CKT 208Y/120
6
2,140.00
12,840.00
FREIGHT PPD & ADD
1,240.00
SUBTOTAL
12,840.00
FREIGHT/OTHER
1,240.00
SALES TAX 9.75%
1,251.90
TOTAL DUE
15,331.90
REMIT TO: Stanhope Switchgear & Controls, PO Box 30177, Charlotte, NC 28230
RECEIVED - A/P
DEC 12 2025

--- page 2 of 85 ---
CRESTMONT ELECTRIC SUPPLY CO.
CREDIT MEMO
3316 E Vernon Ave, Vernon, CA 90058   (323) 555-0142
SOLD TO
SHIP TO
OSTRANDER ELECTRIC GROUP
ACCOUNTS PAYABLE
2121 S ALAMEDA ST
LOS ANGELES, CA 90021
OSTRANDER ELECTRIC GROUP
CRENSHAW SITE
3910 CRENSHAW BLVD, LOS ANGELES, CA 90008
DOC NO
S106-0117
DATE
01/05/26
CUST PO
48205
JOB
CRENSHAW TERR
SHIPPED
PKG SLIP
88202
SHIP VIA
FOB
JOBSITE
TERMS
NET 30
PAGE
1 OF 1
ORD
SHP
B/O
UM
CATALOG NO
DESCRIPTION
PRICE
PER
EXTENSION
-3,000
-3,000
0
FT
40G1985
CND EMT 3/4
101.00
C
-3,030.00
-20,000
-20,000
0
FT
21A8054
THHN 12 STR CU 2500R
194.00
M
-3,880.00
CREDITS OUR INVOICE S104-3812 IN FULL - BILLED TO WRONG JOB. SEE S106-0118.
SUBTOTAL
-6,910.00
FREIGHT/OTHER
0.00
SALES TAX 9.75%
-673.73
CREDIT TOTAL
-7,583.73
REMIT TO: Crestmont Electric Supply Co., PO Box 51880, Los Angeles, CA 90051
Claims for shortage must be made within 5 days. Special order material is not returnable.
RECEIVED - A/P
JAN 08 2026

--- page 3 of 85 ---
CRESTMONT ELECTRIC SUPPLY CO.
INVOICE
3316 E Vernon Ave, Vernon, CA 90058   (323) 555-0142
SOLD TO
SHIP TO
OSTRANDER ELECTRIC GROUP
ACCOUNTS PAYABLE
2121 S ALAMEDA ST
LOS ANGELES, CA 90021
OSTRANDER ELECTRIC GROUP
BERTH 204
BERTH 204, WILMINGTON, CA 90744
INVOICE NO
S104-4285
DATE
12/29/25
CUST PO
048231
JOB
BERTH 204
SHIPPED
12/29/25
PKG SLIP
88474
SHIP VIA
OUR TRUCK
FOB
JOBSITE
TERMS
NET 30
PAGE
1 OF 1
ORD
SHP
B/O
UM
CATALOG NO
DESCRIPTION
PRICE
PER
EXTENSION
800
800
0
FT
52K2021
CND GALV RGD 1
312.00
C
2,496.00
150
150
0
EA
83O1399
CONN EMT 1 COMP STL
194.00
C
291.00
SUBTOTAL
2,787.00
FREIGHT/OTHER
0.00
SALES TAX 9.75%
271.73
TOTAL DUE
3,058.73
REMIT TO: Crestmont Electric Supply Co., PO Box 51880, Los Angeles, CA 90051
Claims for shortage must be made within 5 days. Special order material is not returnable.
RECEIVED - A/P
DEC 31 2025

--- page 4 of 85 ---


--- page 5 of 85 ---
CRESTMONT ELECTRIC SUPPLY CO.
INVOICE
3316 E Vernon Ave, Vernon, CA 90058   (323) 555-0142
SOLD TO
SHIP TO
OSTRANDER ELECTRIC GROUP
ACCOUNTS PAYABLE
2121 S ALAMEDA ST
LOS ANGELES, CA 90021
OSTRANDER ELECTRIC GROUP
OEG PREFAB SHOP
5920 S AVALON BLVD, LOS ANGELES, CA 90003
INVOICE NO
S104-4130
DATE
12/17/25
CUST PO
PO#48263
JOB
VERMONT MED PAV
SHIPPED
12/17/25
PKG SLIP
88396
SHIP VIA
OUR TRUCK
FOB
JOBSITE
TERMS
NET 30
PAGE
1 OF 1
ORD
SHP
B/O
UM
CATALOG NO
DESCRIPTION
PRICE
PER
EXTENSION
30,000
30,000
0
FT
21A8054
THHN 12 STR CU 2500R
194.00
M
5,820.00
30,000
30,000
0
FT
55Y6907
THHN 10 STR CU 2500R
310.00
M
9,300.00
3,000
3,000
0
FT
40G1985
CND EMT 3/4
99.50
C
2,985.00
1,000
1,000
0
EA
20G9276
CONN EMT 3/4 SS STL INS
78.00
C
780.00
1,000
1,000
0
EA
66T8926
CPLG EMT 3/4 SS STL
72.00
C
720.00
SUBTOTAL
19,605.00
FREIGHT/OTHER
0.00
SALES TAX 9.75%
1,911.49
TOTAL DUE
21,516.49
REMIT TO: Crestmont Electric Supply Co., PO Box 51880, Los Angeles, CA 90051
Claims for shortage must be made within 5 days. Special order material is not returnable.
RECEIVED - A/P
DEC 19 2025

--- page 6 of 85 ---
Lindero Lighting Group
INVOICE
2700 Commerce Pkwy, Grand Prairie, TX 75050   (972) 555-0119
SOLD TO
SHIP TO
OSTRANDER ELECTRIC GROUP
ACCOUNTS PAYABLE
2121 S ALAMEDA ST
LOS ANGELES, CA 90021
OSTRANDER ELECTRIC GROUP
BERTH 204
BERTH 204, WILMINGTON, CA 90744
INVOICE NO
LLG-20490
DATE
12/11/25
CUST PO
48188
JOB
BERTH 204
SHIPPED
12/10/25
PKG SLIP
LG6171
SHIP VIA
CENTRAL PLNS
FOB
FACTORY
TERMS
NET 45
PAGE
1 OF 1
TYPE
DESCRIPTION
QTY
UNIT PRICE
AMOUNT
-
LED FLOOD HM 1050W 480V
16
1,385.00
22,160.00
-
LED WALLPACK FCO 480V
20
268.00
5,360.00
-
PHOTOCELL TL 480V
44
41.50
1,826.00
SUBTOTAL
29,346.00
FREIGHT/OTHER
0.00
SALES TAX 9.75%
2,861.24
TOTAL DUE
32,207.24
REMIT TO: Lindero Lighting Group, PO Box 660418, Dallas, TX 75266
RECEIVED - A/P
DEC 16 2025

--- page 7 of 85 ---
Lindero Lighting Group
INVOICE
2700 Commerce Pkwy, Grand Prairie, TX 75050   (972) 555-0119
SOLD TO
SHIP TO
OSTRANDER ELECTRIC GROUP
ACCOUNTS PAYABLE
2121 S ALAMEDA ST
LOS ANGELES, CA 90021
OSTRANDER ELECTRIC GROUP
CRENSHAW SITE
3910 CRENSHAW BLVD, LOS ANGELES, CA 90008
INVOICE NO
LLG-20519
DATE
12/19/25
CUST PO
47986
JOB
CRENSHAW TERR
SHIPPED
12/18/25
PKG SLIP
LG6201
SHIP VIA
CENTRAL PLNS
FOB
FACTORY
TERMS
NET 45
PAGE
1 OF 1
TYPE
DESCRIPTION
QTY
UNIT PRICE
AMOUNT
J1
LSP-20-T4-40K  SITE POLE LIGHT, 20' W/ POLE
14
1,465.00
20,510.00
FREIGHT AND HANDLING
1,485.00
SUBTOTAL
20,510.00
FREIGHT/OTHER
1,485.00
SALES TAX 9.75%
1,999.73
TOTAL DUE
23,994.73
REMIT TO: Lindero Lighting Group, PO Box 660418, Dallas, TX 75266
RECEIVED - A/P
DEC 23 2025

--- page 8 of 85 ---
DELROY WIRE & CABLE CORP.
INVOICE
11840 Slauson Ave, Santa Fe Springs, CA 90670   (562) 555-0177
SOLD TO
SHIP TO
OSTRANDER ELECTRIC GROUP
ACCOUNTS PAYABLE
2121 S ALAMEDA ST
LOS ANGELES, CA 90021
OSTRANDER ELECTRIC GROUP
VERMONT YARD
1240 S VERMONT AVE, LOS ANGELES, CA 90006
INVOICE NO
772041
DATE
12/04/25
CUST PO
48302
JOB
VERMONT MED PAV
SHIPPED
12/04/25
DELIV TKT
DW30481
SHIP VIA
DELROY FLEET
FOB
DESTINATION / PREPAID
TERMS
NET 30
PAGE
1 OF 1
CATALOG NO
DESCRIPTION
QTY SHIPPED
UNIT
PRICE
/
AMOUNT
83W9948
THHN 250 MCM STR CU BLK
1,500
FT
7,060.00
/M
10,590.00
47R4626
THHN 4 STR CU GRN
2,000
FT
1,260.00
/M
2,520.00
SUBTOTAL
13,110.00
FREIGHT/OTHER
0.00
SALES TAX 9.75%
1,278.23
TOTAL DUE
14,388.23
REMIT TO: Delroy Wire & Cable Corp., PO Box 748211, Los Angeles, CA 90074
Cut lengths cannot be returned. Reels are non-returnable.
RECEIVED - A/P
DEC 09 2025

--- page 9 of 85 ---


--- page 10 of 85 ---


--- page 11 of 85 ---
CRESTMONT ELECTRIC SUPPLY CO.
INVOICE
3316 E Vernon Ave, Vernon, CA 90058   (323) 555-0142
SOLD TO
SHIP TO
OSTRANDER ELECTRIC GROUP
ACCOUNTS PAYABLE
2121 S ALAMEDA ST
LOS ANGELES, CA 90021
OSTRANDER ELECTRIC GROUP
CRENSHAW SITE
3910 CRENSHAW BLVD, LOS ANGELES, CA 90008
INVOICE NO
S104-4318
DATE
12/30/25
CUST PO
48322
JOB
CRENSHAW TERR
SHIPPED
12/30/25
PKG SLIP
88488
SHIP VIA
OUR TRUCK
FOB
JOBSITE
TERMS
NET 30
PAGE
1 OF 1
ORD
SHP
B/O
UM
CATALOG NO
DESCRIPTION
PRICE
PER
EXTENSION
800
800
0
FT
81U8302
CND EMT 1-1/2
287.00
C
2,296.00
400
400
0
FT
10I564
CND EMT 2
354.00
C
1,416.00
70
70
0
EA
32Q7991
CPLG EMT 2 SS DC
685.00
C
479.50
24
24
0
EA
66U9144
CONN EMT 4 SS STL
18.60
E
446.40
SUBTOTAL
4,637.90
FREIGHT/OTHER
0.00
SALES TAX 9.75%
452.20
TOTAL DUE
5,090.10
REMIT TO: Crestmont Electric Supply Co., PO Box 51880, Los Angeles, CA 90051
Claims for shortage must be made within 5 days. Special order material is not returnable.
RECEIVED - A/P
JAN 06 2026

--- page 12 of 85 ---
Arroyo Strut & Fastener
INVOICE
4410 W Buckeye Rd, Phoenix, AZ 85043   (602) 555-0128
SOLD TO
SHIP TO
OSTRANDER ELECTRIC GROUP
ACCOUNTS PAYABLE
2121 S ALAMEDA ST
LOS ANGELES, CA 90021
OSTRANDER ELECTRIC GROUP
HARBOR GATEWAY SITE
15580 S FIGUEROA ST, LOS ANGELES, CA 90248
INVOICE NO
A-30731
DATE
12/09/25
CUST PO
PO#48161
JOB
HARBOR GTWY DH2
SHIPPED
12/08/25
PKG SLIP
PL-6538
SHIP VIA
SWIFTLINE FRT
FOB
ORIGIN / COLLECT
TERMS
NET 30
PAGE
1 OF 1
QTY
UM
PART
DESCRIPTION
PRICE
PER
AMOUNT
800 FT
28A1573
CHNL 1-5/8X1-5/8 12GA SLTD PG
295.00
C
2,360.00
1,000 FT
36V1461
ROD THRD 3/8-16X10 ZN
49.00
C
490.00
1,000 EA
95M4749
NUT SPRG CHNL 3/8-16 ZN
62.00
C
620.00
2,000 EA
68P8824
NUT HEX 3/8-16 ZN
68.00
M
136.00
SUBTOTAL
3,606.00
FREIGHT/OTHER
0.00
SALES TAX 9.75%
351.59
TOTAL DUE
3,957.59
REMIT TO: Arroyo Strut & Fastener, 4410 W Buckeye Rd, Phoenix, AZ 85043
RECEIVED - A/P
DEC 15 2025

--- page 13 of 85 ---
Arroyo Strut & Fastener
INVOICE
4410 W Buckeye Rd, Phoenix, AZ 85043   (602) 555-0128
SOLD TO
SHIP TO
OSTRANDER ELECTRIC GROUP
ACCOUNTS PAYABLE
2121 S ALAMEDA ST
LOS ANGELES, CA 90021
OSTRANDER ELECTRIC GROUP
BERTH 204
BERTH 204, WILMINGTON, CA 90744
INVOICE NO
A-30763
DATE
12/11/25
CUST PO
048335
JOB
BERTH 204
SHIPPED
12/10/25
PKG SLIP
PL-6569
SHIP VIA
SWIFTLINE FRT
FOB
ORIGIN / COLLECT
TERMS
NET 30
PAGE
1 OF 1
QTY
UM
PART
DESCRIPTION
PRICE
PER
AMOUNT
1,000 FT
28A1573
CHNL 1-5/8X1-5/8 12GA SLTD PG
295.00
C
2,950.00
1,000 FT
64F1877
ROD THRD 1/2-13X10 ZN
88.00
C
880.00
800 EA
95M4749
NUT SPRG CHNL 3/8-16 ZN
62.00
C
496.00
SUBTOTAL
4,326.00
FREIGHT/OTHER
0.00
SALES TAX 9.75%
421.79
TOTAL DUE
4,747.79
REMIT TO: Arroyo Strut & Fastener, 4410 W Buckeye Rd, Phoenix, AZ 85043
RECEIVED - A/P
DEC 16 2025

--- page 14 of 85 ---
CRESTMONT ELECTRIC SUPPLY CO.
INVOICE
3316 E Vernon Ave, Vernon, CA 90058   (323) 555-0142
SOLD TO
SHIP TO
OSTRANDER ELECTRIC GROUP
ACCOUNTS PAYABLE
2121 S ALAMEDA ST
LOS ANGELES, CA 90021
OSTRANDER ELECTRIC GROUP
BERTH 204
BERTH 204, WILMINGTON, CA 90744
INVOICE NO
S106-0118
DATE
01/05/26
CUST PO
48205
JOB
BERTH 204
SHIPPED
12/02/25
PKG SLIP
88202
SHIP VIA
OUR TRUCK
FOB
JOBSITE
TERMS
NET 30
PAGE
1 OF 1
ORD
SHP
B/O
UM
CATALOG NO
DESCRIPTION
PRICE
PER
EXTENSION
3,000
3,000
0
FT
40G1985
CND EMT 3/4
101.00
C
3,030.00
20,000
20,000
0
FT
21A8054
THHN 12 STR CU 2500R
194.00
M
3,880.00
SUBTOTAL
6,910.00
FREIGHT/OTHER
0.00
SALES TAX 9.75%
673.73
TOTAL DUE
7,583.73
REMIT TO: Crestmont Electric Supply Co., PO Box 51880, Los Angeles, CA 90051
Claims for shortage must be made within 5 days. Special order material is not returnable.
RECEIVED - A/P
JAN 08 2026

--- page 15 of 85 ---
CRESTMONT ELECTRIC SUPPLY CO.
INVOICE
3316 E Vernon Ave, Vernon, CA 90058   (323) 555-0142
SOLD TO
SHIP TO
OSTRANDER ELECTRIC GROUP
ACCOUNTS PAYABLE
2121 S ALAMEDA ST
LOS ANGELES, CA 90021
OSTRANDER ELECTRIC GROUP
OEG PREFAB SHOP
5920 S AVALON BLVD, LOS ANGELES, CA 90003
INVOICE NO
S104-4040
DATE
12/15/25
CUST PO
48071
JOB
HARBOR GTWY DH2
SHIPPED
12/15/25
PKG SLIP
88353
SHIP VIA
OUR TRUCK
FOB
JOBSITE
TERMS
NET 30
PAGE
1 OF 1
ORD
SHP
B/O
UM
CATALOG NO
DESCRIPTION
PRICE
PER
EXTENSION
2,000
2,000
0
FT
42K3332
CND EMT 1/2
62.00
C
1,240.00
400
400
0
EA
19D3574
CONN EMT 1/2 SS STL INS
54.00
C
216.00
SUBTOTAL
1,456.00
FREIGHT/OTHER
0.00
SALES TAX 9.75%
141.96
TOTAL DUE
1,597.96
REMIT TO: Crestmont Electric Supply Co., PO Box 51880, Los Angeles, CA 90051
Claims for shortage must be made within 5 days. Special order material is not returnable.
RECEIVED - A/P
DEC 18 2025

--- page 16 of 85 ---
Arroyo Strut & Fastener
INVOICE
4410 W Buckeye Rd, Phoenix, AZ 85043   (602) 555-0128
SOLD TO
SHIP TO
OSTRANDER ELECTRIC GROUP
ACCOUNTS PAYABLE
2121 S ALAMEDA ST
LOS ANGELES, CA 90021
OSTRANDER ELECTRIC GROUP
CIVIC TOWER DOCK
417 S HILL ST, 14TH FL, LOS ANGELES, CA 90013
INVOICE NO
A-30791
DATE
12/18/25
CUST PO
48278
JOB
CIVIC TOWER TI
SHIPPED
12/18/25
PKG SLIP
PL-6592
SHIP VIA
SWIFTLINE FRT
FOB
ORIGIN / COLLECT
TERMS
NET 30
PAGE
1 OF 1
QTY
UM
PART
DESCRIPTION
PRICE
PER
AMOUNT
600 FT
94D8462
CHNL 1-5/8X13/16 14GA SLTD PG
189.00
C
1,134.00
50 EA
34U7114
CLMP BEAM 3/8 MI ZN
186.00
C
93.00
250 EA
77K5261
STRAP CHNL 2 EMT STL
104.00
C
260.00
1,000 EA
68P8824
NUT HEX 3/8-16 ZN
68.00
M
68.00
SUBTOTAL
1,555.00
FREIGHT/OTHER
0.00
SALES TAX 9.75%
151.61
TOTAL DUE
1,706.61
REMIT TO: Arroyo Strut & Fastener, 4410 W Buckeye Rd, Phoenix, AZ 85043
RECEIVED - A/P
DEC 22 2025

--- page 17 of 85 ---
CRESTMONT ELECTRIC SUPPLY CO.
INVOICE
3316 E Vernon Ave, Vernon, CA 90058   (323) 555-0142
SOLD TO
SHIP TO
OSTRANDER ELECTRIC GROUP
ACCOUNTS PAYABLE
2121 S ALAMEDA ST
LOS ANGELES, CA 90021
OSTRANDER ELECTRIC GROUP
BERTH 204
BERTH 204, WILMINGTON, CA 90744
INVOICE NO
S104-3954
DATE
12/10/25
CUST PO
48142
JOB
BERTH 204
SHIPPED
12/10/25
PKG SLIP
88296
SHIP VIA
OUR TRUCK
FOB
JOBSITE
TERMS
NET 30
PAGE
1 OF 1
ORD
SHP
B/O
UM
CATALOG NO
DESCRIPTION
PRICE
PER
EXTENSION
1,200
1,200
0
FT
38G1277
CND PVC40 4 BE
318.00
C
3,816.00
1,000
1,000
0
FT
78P3458
CND PVC40 2 BE
129.00
C
1,290.00
SUBTOTAL
5,106.00
FREIGHT/OTHER
0.00
SALES TAX 9.75%
497.84
TOTAL DUE
5,603.84
REMIT TO: Crestmont Electric Supply Co., PO Box 51880, Los Angeles, CA 90051
Claims for shortage must be made within 5 days. Special order material is not returnable.
RECEIVED - A/P
DEC 15 2025

--- page 18 of 85 ---
CRESTMONT ELECTRIC SUPPLY CO.
INVOICE
3316 E Vernon Ave, Vernon, CA 90058   (323) 555-0142
SOLD TO
SHIP TO
OSTRANDER ELECTRIC GROUP
ACCOUNTS PAYABLE
2121 S ALAMEDA ST
LOS ANGELES, CA 90021
OSTRANDER ELECTRIC GROUP
VERMONT YARD
1240 S VERMONT AVE, LOS ANGELES, CA 90006
INVOICE NO
S104-3984
DATE
12/11/25
CUST PO
VERBAL-BILLY N
JOB
VERMONT MED PAV
SHIPPED
12/11/25
PKG SLIP
88319
SHIP VIA
OUR TRUCK
FOB
JOBSITE
TERMS
NET 30
PAGE
1 OF 1
ORD
SHP
B/O
UM
CATALOG NO
DESCRIPTION
PRICE
PER
EXTENSION
30,000
30,000
0
FT
21A8054
THHN 12 STR CU 2500R
197.00
M
5,910.00
20,000
20,000
0
FT
55Y6907
THHN 10 STR CU 2500R
315.00
M
6,300.00
2,500
2,500
0
FT
40G1985
CND EMT 3/4
101.00
C
2,525.00
800
800
0
EA
20G9276
CONN EMT 3/4 SS STL INS
78.00
C
624.00
800
800
0
EA
66T8926
CPLG EMT 3/4 SS STL
72.00
C
576.00
SUBTOTAL
15,935.00
FREIGHT/OTHER
0.00
SALES TAX 9.75%
1,553.66
TOTAL DUE
17,488.66
REMIT TO: Crestmont Electric Supply Co., PO Box 51880, Los Angeles, CA 90051
Claims for shortage must be made within 5 days. Special order material is not returnable.
RECEIVED - A/P
DEC 15 2025

--- page 19 of 85 ---
BAYLINE INDUSTRIAL SUPPLY
INVOICE
7725 Scout Ave, Bell Gardens, CA 90201   (562) 555-0190
SOLD TO
SHIP TO
OSTRANDER ELECTRIC GROUP
ACCOUNTS PAYABLE
2121 S ALAMEDA ST
LOS ANGELES, CA 90021
OSTRANDER ELECTRIC GROUP
CRENSHAW SITE
3910 CRENSHAW BLVD, LOS ANGELES, CA 90008
INVOICE NO
BI5513900
DATE
12/10/25
CUST PO
PO 48317
JOB
CRENSHAW TERR
SHIPPED
12/10/25
PKG SLIP
B902265
SHIP VIA
UPS GROUND
FOB
DESTINATION / PREPAID
TERMS
NET 30
PAGE
1 OF 1
LN
PART NO
DESCRIPTION
QTY
U/M
UNIT PRICE
PER
EXT PRICE
1
99B3575
SEAL FIRESTOP INTUM 20OZ
84
EA
17.25
E
1,449.00
2
74R6660
GLOVE CUT A4 L/XL
48
PR
8.75
E
420.00
3
94J1392
TIE CBL 14IN 50LB UVBK
5,000
EA
71.00
M
355.00
SUBTOTAL
2,224.00
FREIGHT/OTHER
0.00
SALES TAX 9.75%
216.84
TOTAL DUE
2,440.84
REMIT TO: Bayline Industrial Supply, PO Box 31447, Los Angeles, CA 90031
Claims for shortage must be made within 5 days. Special order material is not returnable.
RECEIVED - A/P
DEC 15 2025

--- page 20 of 85 ---
DELROY WIRE & CABLE CORP.
INVOICE
11840 Slauson Ave, Santa Fe Springs, CA 90670   (562) 555-0177
SOLD TO
SHIP TO
OSTRANDER ELECTRIC GROUP
ACCOUNTS PAYABLE
2121 S ALAMEDA ST
LOS ANGELES, CA 90021
OSTRANDER ELECTRIC GROUP
HARBOR GATEWAY SITE
15580 S FIGUEROA ST, LOS ANGELES, CA 90248
INVOICE NO
772479
DATE
12/30/25
CUST PO
48288
JOB
HARBOR GTWY DH2
SHIPPED
12/30/25
DELIV TKT
DW30600
SHIP VIA
DELROY FLEET
FOB
DESTINATION / PREPAID
TERMS
NET 30
PAGE
1 OF 1
CATALOG NO
DESCRIPTION
QTY SHIPPED
UNIT
PRICE
/
AMOUNT
95Q6312
THHN 350 MCM STR CU BLK
1,500
FT
9,820.00
/M
14,730.00
FUEL SURCHARGE
185.00
SUBTOTAL
14,730.00
FREIGHT/OTHER
185.00
SALES TAX 9.75%
1,436.18
TOTAL DUE
16,351.18
REMIT TO: Delroy Wire & Cable Corp., PO Box 748211, Los Angeles, CA 90074
Cut lengths cannot be returned. Reels are non-returnable.
RECEIVED - A/P
JAN 06 2026

--- page 21 of 85 ---
Stanhope Switchgear & Controls
INVOICE
900 Foundry Rd, Florence, SC 29501   (843) 555-0163
SOLD TO
SHIP TO
OSTRANDER ELECTRIC GROUP
ACCOUNTS PAYABLE
2121 S ALAMEDA ST
LOS ANGELES, CA 90021
OSTRANDER ELECTRIC GROUP
HARBOR GATEWAY SITE
15580 S FIGUEROA ST, LOS ANGELES, CA 90248
INVOICE NO
SI-70362
DATE
12/30/25
CUST PO
48019
JOB
HARBOR GTWY DH2
SHIPPED
12/29/25
PKG SLIP
ST41119
SHIP VIA
FLATBED
FOB
FACTORY
TERMS
NET 30
PAGE
1 OF 1
ITEM
DESCRIPTION
QTY
UNIT PRICE
AMOUNT
87V9598
PNLBD DP 800A 480Y/277
4
7,850.00
31,400.00
85D2194
XFMR DRY 75KVA 480-208Y/120
3
5,380.00
16,140.00
FREIGHT PPD & ADD
3,860.00
SUBTOTAL
47,540.00
FREIGHT/OTHER
3,860.00
SALES TAX 9.75%
4,635.15
TOTAL DUE
56,035.15
REMIT TO: Stanhope Switchgear & Controls, PO Box 30177, Charlotte, NC 28230
RECEIVED - A/P
JAN 05 2026

--- page 22 of 85 ---
CRESTMONT ELECTRIC SUPPLY CO.
INVOICE
3316 E Vernon Ave, Vernon, CA 90058   (323) 555-0142
SOLD TO
SHIP TO
OSTRANDER ELECTRIC GROUP
ACCOUNTS PAYABLE
2121 S ALAMEDA ST
LOS ANGELES, CA 90021
OSTRANDER ELECTRIC GROUP
HARBOR GATEWAY SITE
15580 S FIGUEROA ST, LOS ANGELES, CA 90248
INVOICE NO
S104-3909
DATE
12/08/25
CUST PO
048271
JOB
HARBOR GTWY DH2
SHIPPED
12/08/25
PKG SLIP
88268
SHIP VIA
OUR TRUCK
FOB
JOBSITE
TERMS
NET 30
PAGE
1 OF 1
ORD
SHP
B/O
UM
CATALOG NO
DESCRIPTION
PRICE
PER
EXTENSION
17,500
17,500
0
FT
21A8054
THHN 12 STR CU 2500R
194.00
M
3,395.00
4,000
4,000
0
FT
83A1119
THHN 8 STR CU 1000R
543.00
M
2,172.00
SUBTOTAL
5,567.00
FREIGHT/OTHER
0.00
SALES TAX 9.75%
542.78
TOTAL DUE
6,109.78
REMIT TO: Crestmont Electric Supply Co., PO Box 51880, Los Angeles, CA 90051
Claims for shortage must be made within 5 days. Special order material is not returnable.
RECEIVED - A/P
DEC 10 2025

--- page 23 of 85 ---


--- page 24 of 85 ---
CRESTMONT ELECTRIC SUPPLY CO.
INVOICE
3316 E Vernon Ave, Vernon, CA 90058   (323) 555-0142
SOLD TO
SHIP TO
OSTRANDER ELECTRIC GROUP
ACCOUNTS PAYABLE
2121 S ALAMEDA ST
LOS ANGELES, CA 90021
OSTRANDER ELECTRIC GROUP
BERTH 204
BERTH 204, WILMINGTON, CA 90744
INVOICE NO
S104-4235
DATE
12/23/25
CUST PO
PO 48142
JOB
BERTH 204
SHIPPED
12/23/25
PKG SLIP
88446
SHIP VIA
OUR TRUCK
FOB
JOBSITE
TERMS
NET 30
PAGE
1 OF 1
ORD
SHP
B/O
UM
CATALOG NO
DESCRIPTION
PRICE
PER
EXTENSION
600
600
0
FT
21R4365
CND GALV RGD 2
684.00
C
4,104.00
3,780
3,780
0
FT
71E537
BARE 6 SOL SD CU 315C
700.00
M
2,646.00
SUBTOTAL
6,750.00
FREIGHT/OTHER
0.00
SALES TAX 9.75%
658.13
TOTAL DUE
7,408.13
REMIT TO: Crestmont Electric Supply Co., PO Box 51880, Los Angeles, CA 90051
Claims for shortage must be made within 5 days. Special order material is not returnable.
RECEIVED - A/P
DEC 26 2025

--- page 25 of 85 ---


--- page 26 of 85 ---
CRESTMONT ELECTRIC SUPPLY CO.
INVOICE
1415 W 178th St, Gardena, CA 90248   (310) 555-0155
GARDENA BRANCH
SOLD TO
SHIP TO
OSTRANDER ELECTRIC GROUP
ACCOUNTS PAYABLE
2121 S ALAMEDA ST
LOS ANGELES, CA 90021
OSTRANDER ELECTRIC GROUP
HARBOR GATEWAY SITE
15580 S FIGUEROA ST, LOS ANGELES, CA 90248
INVOICE NO
G207-0552
DATE
12/22/25
CUST PO
48176
JOB
HARBOR GTWY DH2
SHIPPED
11/18/25
PKG SLIP
88127-G
SHIP VIA
OUR TRUCK
FOB
JOBSITE
TERMS
NET 30
PAGE
1 OF 1
ORD
SHP
B/O
UM
CATALOG NO
DESCRIPTION
PRICE
PER
EXTENSION
300
300
0
EA
52C1655
CPLG EMT 1 SS STL
112.00
C
336.00
2,000
2,000
0
FT
40G1985
CND EMT 3/4
98.50
C
1,970.00
1,200
1,200
0
FT
47P9240
CND EMT 1
156.00
C
1,872.00
SUBTOTAL
4,178.00
FREIGHT/OTHER
0.00
SALES TAX 9.75%
407.36
TOTAL DUE
4,585.36
REMIT TO: Crestmont Electric Supply Co., PO Box 51880, Los Angeles, CA 90051
Claims for shortage must be made within 5 days. Special order material is not returnable.
RECEIVED - A/P
DEC 24 2025

--- page 27 of 85 ---
Lindero Lighting Group
INVOICE
2700 Commerce Pkwy, Grand Prairie, TX 75050   (972) 555-0119
SOLD TO
SHIP TO
OSTRANDER ELECTRIC GROUP
ACCOUNTS PAYABLE
2121 S ALAMEDA ST
LOS ANGELES, CA 90021
OSTRANDER ELECTRIC GROUP
CIVIC TOWER DOCK
417 S HILL ST, 14TH FL, LOS ANGELES, CA 90013
INVOICE NO
LLG-20494
DATE
12/12/25
CUST PO
48310
JOB
CIVIC TOWER TI
SHIPPED
12/11/25
PKG SLIP
LG6178
SHIP VIA
CENTRAL PLNS
FOB
FACTORY
TERMS
NET 45
PAGE
1 OF 1
TYPE
DESCRIPTION
QTY
UNIT PRICE
AMOUNT
-
LED UNDRCAB 24IN HW
20
97.00
1,940.00
-
LED DRVR 0-10V 50W
24
52.00
1,248.00
FREIGHT PPD & ADD
212.40
SUBTOTAL
3,188.00
FREIGHT/OTHER
212.40
SALES TAX 9.75%
310.83
TOTAL DUE
3,711.23
REMIT TO: Lindero Lighting Group, PO Box 660418, Dallas, TX 75266
RECEIVED - A/P
DEC 18 2025

--- page 28 of 85 ---
Stanhope Switchgear & Controls
INVOICE
900 Foundry Rd, Florence, SC 29501   (843) 555-0163
SOLD TO
SHIP TO
OSTRANDER ELECTRIC GROUP
ACCOUNTS PAYABLE

… (the rest is in the original file)
```

## match\_register\_blank.xlsx

[Open the file](inputs/match_register_blank.xlsx) · Excel workbook, 7 KB

**Sheet: Register**

| Document no. | Document type | Document date | Ship date | Supplier | PO on document | PO matched | PO line | Job | Item | PO UOM | Qty billed (PO UOM) | Price billed (PO UOM) | PO price (PO UOM) | Billed \$ | Qty released |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

… (more columns in the original file)

**Sheet: PO Log**

| PO | PO line | Supplier | Job | Item | UOM | Qty ordered (current) | PO price (current) | Matched before this packet | Matched this packet | Qty open | Open \$ | Received, not billed (qty) | Received, not billed \$ | Line status (O/C) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

**Sheet: Summary**

| Packet of 01/09/2026 |   |   |   |   |
|---|---|---|---|---|
| By status | Rows | Billed \$ | Released \$ | Held \$ |
| M |   |   |   |   |
| P |   |   |   |   |
| H |   |   |   |   |
| N |   |   |   |   |
| D |   |   |   |   |
| X |   |   |   |   |
| Total |   |   |   |   |
| By period | Rows | Billed \$ | Released \$ | Held \$ |
| 2025-12 |   |   |   |   |
| 2026-01 |   |   |   |   |
| No period |   |   |   |   |
| Total |   |   |   |   |
| Open PO \$ after this packet |   |   |   |   |
| Received, not billed \$ |   |   |   |   |

## matched\_invoice\_history.csv

[Open the file](inputs/matched_invoice_history.csv) · CSV table, 19 KB

| posted | supplier\_no | supplier | invoice\_no | invoice\_date | po | po\_line | item | qty | uom | unit\_price | amount | period |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10/09/25 | 12015 | Bayline Industrial Supply | BI5510786 | 10/02/25 | 48008 | 2 | Wire pulling lube, 5 gal pail | 2 | EA | 61.40 | 122.80 | 2025-10 |
| 10/09/25 | 12015 | Bayline Industrial Supply | BI5510786 | 10/02/25 | 48008 | 3 | Pull line, poly, 6500' bucket | 6 | EA | 32.80 | 196.80 | 2025-10 |
| 10/09/25 | 12015 | Bayline Industrial Supply | BI5510786 | 10/02/25 | 48008 | 4 | Firestop sealant, intumescent, 20 oz sausage | 36 | EA | 17.25 | 621.00 | 2025-10 |
| 10/14/25 | 10442 | Crestmont Electric Supply Co. | S104-3529 | 10/07/25 | 48038 | 1 | 1" GRC conduit, hot-dip galv, w/ cplg | 260 | STK | 31.20 | 8112.00 | 2025-10 |
| 10/14/25 | 10442 | Crestmont Electric Supply Co. | S104-3529 | 10/07/25 | 48038 | 2 | 2" GRC conduit, hot-dip galv, w/ cplg | 120 | STK | 68.40 | 8208.00 | 2025-10 |
| 10/14/25 | 10442 | Crestmont Electric Supply Co. | S104-3529 | 10/07/25 | 48038 | 4 | Ground rod, 3/4" x 10', copper-bonded | 20 | EA | 31.60 | 632.00 | 2025-10 |
| 10/23/25 | 10442 | Crestmont Electric Supply Co. | S104-3543 | 10/14/25 | 48071 | 1 | 4" sq x 1-1/2" deep box, comb KO | 500 | EA | 1.95 | 975.00 | 2025-10 |
| 10/23/25 | 10442 | Crestmont Electric Supply Co. | S104-3543 | 10/14/25 | 48071 | 2 | 1G mud ring, 4" sq, 5/8" raised | 400 | EA | 1.18 | 472.00 | 2025-10 |
| 10/23/25 | 10442 | Crestmont Electric Supply Co. | S104-3543 | 10/14/25 | 48071 | 4 | 1/2" EMT connector, set screw, steel, insul throat | 600 | EA | 0.54 | 324.00 | 2025-10 |
| 10/23/25 | 10442 | Crestmont Electric Supply Co. | S104-3543 | 10/14/25 | 48071 | 5 | 1/2" EMT conduit, galv steel | 300 | STK | 6.20 | 1860.00 | 2025-10 |
| 10/24/25 | 10518 | Delroy Wire &amp; Cable Corp. | 771814 | 10/16/25 | 48092 | 2 | #1/0 THHN/THWN-2 copper, black | 1200 | FT | 3.04 | 3648.00 | 2025-10 |
| 10/24/25 | 10518 | Delroy Wire &amp; Cable Corp. | 771814 | 10/16/25 | 48092 | 3 | #6 THHN/THWN-2 copper, black | 2500 | FT | 0.82 | 2050.00 | 2025-10 |
| 10/24/25 | 10442 | Crestmont Electric Supply Co. | S104-3564 | 10/16/25 | 48117 | 1 | #12 THHN/THWN-2 copper, stranded, 2500' reel | 14 | RL | 462.50 | 6475.00 | 2025-10 |
| 10/24/25 | 10442 | Crestmont Electric Supply Co. | S104-3564 | 10/16/25 | 48117 | 2 | #10 THHN/THWN-2 copper, stranded, 2500' reel | 12 | RL | 740.00 | 8880.00 | 2025-10 |
| 10/24/25 | 10442 | Crestmont Electric Supply Co. | S104-3564 | 10/16/25 | 48117 | 3 | 3/4" EMT conduit, galv steel | 350 | STK | 9.60 | 3360.00 | 2025-10 |
| 10/24/25 | 10442 | Crestmont Electric Supply Co. | S104-3564 | 10/16/25 | 48117 | 4 | 3/4" EMT connector, set screw, steel, insul throat | 800 | EA | 0.74 | 592.00 | 2025-10 |
| 10/24/25 | 10442 | Crestmont Electric Supply Co. | S104-3564 | 10/16/25 | 48117 | 5 | 3/4" EMT coupling, set screw, steel | 800 | EA | 0.69 | 552.00 | 2025-10 |
| 10/27/25 | 11207 | Lindero Lighting Group | LLG-20432 | 10/21/25 | 47986 | 1 | Type A1 | 200 | EA | 118.00 | 23600.00 | 2025-10 |
| 10/27/25 | 11207 | Lindero Lighting Group | LLG-20432 | 10/21/25 | 47986 | 1 | Type B1 | 540 | EA | 62.00 | 33480.00 | 2025-10 |
| 10/27/25 | 11207 | Lindero Lighting Group | LLG-20432 | 10/21/25 | 47986 | 1 | Type G1 | 210 | EA | 88.00 | 18480.00 | 2025-10 |
| 10/29/25 | 12015 | Bayline Industrial Supply | BI5511278 | 10/21/25 | 48133 | 1 | Vinyl electrical tape, 3/4" x 66', black | 150 | RL | 1.42 | 213.00 | 2025-10 |
| 10/29/25 | 12015 | Bayline Industrial Supply | BI5511278 | 10/21/25 | 48133 | 2 | Cut-resistant gloves, A4, L/XL | 60 | PR | 8.75 | 525.00 | 2025-10 |
| 10/29/25 | 12015 | Bayline Industrial Supply | BI5511278 | 10/21/25 | 48133 | 3 | Recip saw blade, 9" 14 TPI, 5-pack | 30 | PK | 13.90 | 417.00 | 2025-10 |
| 10/29/25 | 12015 | Bayline Industrial Supply | BI5511278 | 10/21/25 | 48133 | 5 | Cable tie, 14", 50 lb, UV black | 3000 | EA | 0.071 | 213.00 | 2025-10 |
| 10/31/25 | 10876 | Arroyo Strut &amp; Fastener | A-30661 | 10/27/25 | 48161 | 1 | Strut 1-5/8" x 1-5/8" 12 ga slotted, pre-galv, 10' | 120 | STK | 29.50 | 3540.00 | 2025-10 |
| 10/31/25 | 10876 | Arroyo Strut &amp; Fastener | A-30661 | 10/27/25 | 48161 | 2 | Threaded rod, 3/8"-16 x 10', zinc | 200 | STK | 4.90 | 980.00 | 2025-10 |
| 10/31/25 | 10876 | Arroyo Strut &amp; Fastener | A-30661 | 10/27/25 | 48161 | 3 | Strut spring nut, 3/8"-16, zinc | 1500 | EA | 0.62 | 930.00 | 2025-10 |
| 10/31/25 | 10876 | Arroyo Strut &amp; Fastener | A-30661 | 10/27/25 | 48161 | 4 | Hex nut, 3/8"-16, zinc | 5000 | EA | 0.068 | 340.00 | 2025-10 |
| 10/31/25 | 10876 | Arroyo Strut &amp; Fastener | A-30661 | 10/27/25 | 48161 | 5 | Fender washer, 3/8" x 1-1/2", zinc | 2000 | EA | 0.094 | 188.00 | 2025-10 |
| 11/10/25 | 10442 | Crestmont Electric Supply Co. | S104-3587 | 10/29/25 | 48142 | 1 | 4" PVC Sch 40 conduit, belled end | 160 | STK | 31.80 | 5088.00 | 2025-10 |
| 11/10/25 | 10442 | Crestmont Electric Supply Co. | S104-3587 | 10/29/25 | 48142 | 2 | 2" PVC Sch 40 conduit, belled end | 120 | STK | 12.90 | 1548.00 | 2025-10 |
| 11/10/25 | 10442 | Crestmont Electric Supply Co. | S104-3587 | 10/29/25 | 48142 | 3 | 2" GRC conduit, hot-dip galv, w/ cplg | 60 | STK | 68.40 | 4104.00 | 2025-10 |
| 11/11/25 | 10442 | Crestmont Electric Supply Co. | S104-3615 | 11/05/25 | 48038 | 2 | 2" GRC conduit, hot-dip galv, w/ cplg | 60 | STK | 68.40 | 4104.00 | 2025-11 |
| 11/11/25 | 10442 | Crestmont Electric Supply Co. | S104-3615 | 11/05/25 | 48038 | 3 | 1" EMT connector, compression, steel | 100 | EA | 1.94 | 194.00 | 2025-11 |
| 11/11/25 | 10442 | Crestmont Electric Supply Co. | S104-3615 | 11/05/25 | 48038 | 5 | Ground rod clamp, 3/4", bronze | 30 | EA | 3.95 | 118.50 | 2025-11 |
| 11/13/25 | 12015 | Bayline Industrial Supply | BI5511875 | 11/04/25 | 48008 | 1 | Recip saw blade, 9" 14 TPI, 5-pack | 20 | PK | 13.90 | 278.00 | 2025-11 |
| 11/13/25 | 12015 | Bayline Industrial Supply | BI5511875 | 11/04/25 | 48008 | 2 | Wire pulling lube, 5 gal pail | 4 | EA | 61.40 | 245.60 | 2025-11 |
| 11/13/25 | 12015 | Bayline Industrial Supply | BI5511875 | 11/04/25 | 48008 | 3 | Pull line, poly, 6500' bucket | 4 | EA | 32.80 | 131.20 | 2025-11 |
| 11/13/25 | 12015 | Bayline Industrial Supply | BI5511875 | 11/04/25 | 48008 | 4 | Firestop sealant, intumescent, 20 oz sausage | 36 | EA | 17.25 | 621.00 | 2025-11 |
| 11/14/25 | 10442 | Crestmont Electric Supply Co. | S104-3603 | 11/04/25 | 48117 | 1 | #12 THHN/THWN-2 copper, stranded, 2500' reel | 18 | RL | 462.50 | 8325.00 | 2025-11 |
| 11/14/25 | 10442 | Crestmont Electric Supply Co. | S104-3603 | 11/04/25 | 48117 | 2 | #10 THHN/THWN-2 copper, stranded, 2500' reel | 12 | RL | 740.00 | 8880.00 | 2025-11 |
| 11/14/25 | 10442 | Crestmont Electric Supply Co. | S104-3603 | 11/04/25 | 48117 | 3 | 3/4" EMT conduit, galv steel | 400 | STK | 9.60 | 3840.00 | 2025-11 |
| 11/14/25 | 10442 | Crestmont Electric Supply Co. | S104-3603 | 11/04/25 | 48117 | 4 | 3/4" EMT connector, set screw, steel, insul throat | 1000 | EA | 0.74 | 740.00 | 2025-11 |
| 11/14/25 | 10442 | Crestmont Electric Supply Co. | S104-3603 | 11/04/25 | 48117 | 5 | 3/4" EMT coupling, set screw, steel | 1000 | EA | 0.69 | 690.00 | 2025-11 |
| 11/14/25 | 10442 | Crestmont Electric Supply Co. | S104-3624 | 11/07/25 | 48205 | 1 | 3/4" EMT conduit, galv steel | 250 | STK | 10.10 | 2525.00 | 2025-11 |
| 11/14/25 | 10442 | Crestmont Electric Supply Co. | S104-3624 | 11/07/25 | 48205 | 2 | 3/4" EMT connector, set screw, steel, insul throat | 1000 | EA | 0.78 | 780.00 | 2025-11 |
| 11/14/25 | 10442 | Crestmont Electric Supply Co. | S104-3624 | 11/07/25 | 48205 | 3 | 4" sq x 1-1/2" deep box, comb KO | 400 | EA | 1.95 | 780.00 | 2025-11 |
| 11/14/25 | 10442 | Crestmont Electric Supply Co. | S104-3624 | 11/07/25 | 48205 | 4 | #12 THHN/THWN-2 copper, stranded, 2500' reel | 8 | RL | 485.00 | 3880.00 | 2025-11 |
| 11/17/25 | 11207 | Lindero Lighting Group | LLG-20443 | 11/06/25 | 47986 | 1 | Type A2 | 268 | EA | 104.00 | 27872.00 | 2025-11 |
| 11/17/25 | 11207 | Lindero Lighting Group | LLG-20443 | 11/06/25 | 47986 | 1 | Type C1 | 186 | EA | 71.00 | 13206.00 | 2025-11 |
| 11/17/25 | 11207 | Lindero Lighting Group | LLG-20443 | 11/06/25 | 47986 | 1 | Type E1 | 96 | EA | 58.50 | 5616.00 | 2025-11 |
| 11/17/25 | 11207 | Lindero Lighting Group | LLG-20443 | 11/06/25 | 47986 | 1 | Type F1 | 84 | EA | 46.00 | 3864.00 | 2025-11 |
| 11/17/25 | 10442 | Crestmont Electric Supply Co. | S104-3639 | 11/10/25 | 48198 | 1 | 4" EMT conduit, galv steel | 70 | STK | 96.50 | 6755.00 | 2025-11 |
| 11/17/25 | 10442 | Crestmont Electric Supply Co. | S104-3639 | 11/10/25 | 48198 | 2 | 4" EMT connector, set screw, steel | 20 | EA | 18.60 | 372.00 | 2025-11 |
| 11/17/25 | 10442 | Crestmont Electric Supply Co. | S104-3639 | 11/10/25 | 48198 | 3 | 4" EMT coupling, set screw, steel | 60 | EA | 19.75 | 1185.00 | 2025-11 |
| 11/19/25 | 10518 | Delroy Wire &amp; Cable Corp. | 771872 | 11/07/25 | 48167 | 1 | Tray cable 18/2 shielded, TC-ER, gray | 10000 | FT | 0.29 | 2900.00 | 2025-11 |
| 11/19/25 | 10518 | Delroy Wire &amp; Cable Corp. | 771872 | 11/07/25 | 48167 | 2 | 250 kcmil THHN/THWN-2 copper, black | 1500 | FT | 7.06 | 10590.00 | 2025-11 |
| 11/19/25 | 10518 | Delroy Wire &amp; Cable Corp. | 771872 | 11/07/25 | 48167 | 3 | #4 THHN/THWN-2 copper, green | 1200 | FT | 1.26 | 1512.00 | 2025-11 |
| 11/19/25 | 10876 | Arroyo Strut &amp; Fastener | A-30674 | 11/13/25 | 48210 | 1 | Strut 1-5/8" x 13/16" 14 ga slotted, pre-galv, 10' | 180 | STK | 18.90 | 3402.00 | 2025-11 |

… (83 more rows in the original file)

## po\_change\_orders\_Q4.pdf

[Open the file](inputs/po_change_orders_Q4.pdf) · PDF, 6 KB

```
--- page 1 of 5 ---
OSTRANDER ELECTRIC GROUP
PURCHASE ORDER CHANGE
PO
48088
Change no.
1
Date issued
11/20/2025
Supplier
Stanhope Switchgear & Controls
Job
25-142  Crenshaw Terrace Residences
Buyer
Minh Sims
Change
Add line 4: Enclosed circuit breaker, 225A 3P, NEMA 1, qty 2 EA at $1,240.00 EA.
Issued by Purchasing:  /s/ Minh Sims
This change is part of the purchase order. Supplier to reference PO and change number on all documents.

--- page 2 of 5 ---
OSTRANDER ELECTRIC GROUP
PURCHASE ORDER CHANGE
PO
47986
Change no.
1
Date issued
11/24/2025
Supplier
Lindero Lighting Group
Job
25-142  Crenshaw Terrace Residences
Buyer
Minh Sims
Change
Add fixture type S2, stair fixture 4' with integral occupancy sensor, qty 60.
Add to lot price: $11,460.00
All other terms unchanged. Lindero quote LQ-5127 rev D.
Issued by Purchasing:  /s/ Minh Sims
This change is part of the purchase order. Supplier to reference PO and change number on all documents.

--- page 3 of 5 ---
OSTRANDER ELECTRIC GROUP
PURCHASE ORDER CHANGE
PO
48198
Change no.
1
Date issued
12/09/2025
Supplier
Crestmont Electric Supply Co.
Job
25-131  Harbor Gateway Data Hall 2
Buyer
James Lewis
Change
Line 1  4" EMT: reduce quantity from 200 STK to 140 STK. Balance cancelled, duct bank
rerouted.
Supplier advised by phone and email 12/09/25.
Issued by Purchasing:  /s/ James Lewis
This change is part of the purchase order. Supplier to reference PO and change number on all documents.

--- page 4 of 5 ---
OSTRANDER ELECTRIC GROUP
PURCHASE ORDER CHANGE
PO
48214
Change no.
1
Date issued
12/10/2025
Supplier
Delroy Wire & Cable Corp.
Job
25-142  Crenshaw Terrace Residences
Buyer
James Lewis
Change
Copper adjustment per Delroy letter of 12/05/25.
Line 1  #3/0 THHN/THWN-2 copper, black: from $4.72 to $5.05 per FT
Line 2  #2 THHN/THWN-2 copper, black: from $1.94 to $2.08 per FT
Lines 3 and 4: no change.
Applies to material shipped on or after 12/15/25.
Issued by Purchasing:  /s/ James Lewis
This change is part of the purchase order. Supplier to reference PO and change number on all documents.

--- page 5 of 5 ---
OSTRANDER ELECTRIC GROUP
PURCHASE ORDER CHANGE
PO
48226
Change no.
1
Date issued
12/11/2025
Supplier
Crestmont Electric Supply Co.
Job
24-097  Civic Tower Tenant Improvements
Buyer
James Lewis
Change
Line 1  1" EMT: increase quantity from 260 STK to 320 STK at PO price.
Line 5  1" GRC: increase quantity from 60 STK to 120 STK at PO price.
Issued by Purchasing:  /s/ James Lewis
This change is part of the purchase order. Supplier to reference PO and change number on all documents.
```

## po\_export\_010926.xlsx

[Open the file](inputs/po_export_010926.xlsx) · Excel workbook, 19 KB

**Sheet: PO Headers**

| Purchase order export - electrical suppliers |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Run 01/09/2026 07:05. As originally issued. Change orders are kept in Purchasing and are not in this export. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| PO | PO Date | Supplier No | Supplier | Type | Job | Job Name | Deliver To | Delivery Address | FOB | Freight | Terms | Buyer | Requested By | Note |
| 47986 | 2025-09-16 | 11207 | Lindero Lighting Group | Lot | 25-142 | Crenshaw Terrace Residences | Crenshaw site | 3910 Crenshaw Blvd, Los Angeles, CA 90008 | FOB Factory | FFA | Net 45 | M. Sims | A. Vasquez |   |
| 48008 | 2025-09-22 | 12015 | Bayline Industrial Supply | Standard | 24-097 | Civic Tower Tenant Improvements | Civic Tower dock | 417 S Hill St, 14th Fl, Los Angeles, CA 90013 | FOB Destination | Prepaid | Net 30 | J. Lewis | B. Nichols |   |
| 48019 | 2025-09-22 | 11390 | Stanhope Switchgear &amp; Controls | Standard | 25-131 | Harbor Gateway Data Hall 2 | Harbor Gateway site | 15580 S Figueroa St, Los Angeles, CA 90248 | FOB Factory | PPD &amp; ADD | Net 30 | M. Sims | T. Cook | MSB-2 release 10/03/25 |
| 48038 | 2025-09-25 | 10442 | Crestmont Electric Supply Co. | Standard | 25-150 | Berth 204 Terminal Lighting | Berth 204 | Berth 204, Wilmington, CA 90744 | FOB Jobsite | Prepaid | Net 30 | J. Lewis | T. Cook |   |
| 48059 | 2025-09-29 | 11207 | Lindero Lighting Group | Lot | 25-131 | Harbor Gateway Data Hall 2 | Harbor Gateway site | 15580 S Figueroa St, Los Angeles, CA 90248 | FOB Factory | FFA | Net 45 | M. Sims | T. Cook |   |
| 48071 | 2025-10-01 | 10442 | Crestmont Electric Supply Co. | Standard | 25-131 | Harbor Gateway Data Hall 2 | Harbor Gateway site | 15580 S Figueroa St, Los Angeles, CA 90248 | FOB Jobsite | Prepaid | Net 30 | J. Lewis | T. Cook |   |
| 48088 | 2025-10-06 | 11390 | Stanhope Switchgear &amp; Controls | Standard | 25-142 | Crenshaw Terrace Residences | Crenshaw site | 3910 Crenshaw Blvd, Los Angeles, CA 90008 | FOB Factory | PPD &amp; ADD | Net 30 | M. Sims | A. Vasquez |   |
| 48092 | 2025-10-06 | 10518 | Delroy Wire &amp; Cable Corp. | Standard | 25-150 | Berth 204 Terminal Lighting | Berth 204 | Berth 204, Wilmington, CA 90744 | FOB Destination | Prepaid | Net 30 | J. Lewis | T. Cook |   |
| 48117 | 2025-10-09 | 10442 | Crestmont Electric Supply Co. | Standard | 25-114 | Vermont Medical Pavilion | Vermont yard | 1240 S Vermont Ave, Los Angeles, CA 90006 | FOB Jobsite | Prepaid | Net 30 | J. Lewis | B. Nichols | Per quote 77412 |
| 48133 | 2025-10-13 | 12015 | Bayline Industrial Supply | Standard | 25-131 | Harbor Gateway Data Hall 2 | Harbor Gateway site | 15580 S Figueroa St, Los Angeles, CA 90248 | FOB Destination | Prepaid | Net 30 | J. Lewis | T. Cook |   |
| 48142 | 2025-10-15 | 10442 | Crestmont Electric Supply Co. | Standard | 25-150 | Berth 204 Terminal Lighting | Berth 204 | Berth 204, Wilmington, CA 90744 | FOB Jobsite | Prepaid | Net 30 | J. Lewis | T. Cook | Per quote 77561 |
| 48155 | 2025-10-20 | 10442 | Crestmont Electric Supply Co. | Standard | 25-142 | Crenshaw Terrace Residences | Crenshaw site | 3910 Crenshaw Blvd, Los Angeles, CA 90008 | FOB Jobsite | Prepaid | Net 30 | J. Lewis | A. Vasquez | Per quote 77590 |
| 48161 | 2025-10-20 | 10876 | Arroyo Strut &amp; Fastener | Standard | 25-131 | Harbor Gateway Data Hall 2 | Harbor Gateway site | 15580 S Figueroa St, Los Angeles, CA 90248 | FOB Origin | Collect | Net 30 | J. Lewis | T. Cook |   |
| 48167 | 2025-10-21 | 10518 | Delroy Wire &amp; Cable Corp. | Standard | 25-131 | Harbor Gateway Data Hall 2 | Harbor Gateway site | 15580 S Figueroa St, Los Angeles, CA 90248 | FOB Destination | Prepaid | Net 30 | J. Lewis | T. Cook |   |
| 48176 | 2025-10-23 | 10442 | Crestmont Electric Supply Co. | Standard | 25-131 | Harbor Gateway Data Hall 2 | Harbor Gateway site | 15580 S Figueroa St, Los Angeles, CA 90248 | FOB Jobsite | Prepaid | Net 30 | J. Lewis | T. Cook | Per quote 77655 |
| 48188 | 2025-10-27 | 11207 | Lindero Lighting Group | Standard | 25-150 | Berth 204 Terminal Lighting | Berth 204 | Berth 204, Wilmington, CA 90744 | FOB Factory | FFA | Net 45 | M. Sims | T. Cook |   |
| 48198 | 2025-10-28 | 10442 | Crestmont Electric Supply Co. | Standard | 25-131 | Harbor Gateway Data Hall 2 | Harbor Gateway site | 15580 S Figueroa St, Los Angeles, CA 90248 | FOB Jobsite | Prepaid | Net 30 | J. Lewis | T. Cook | Per quote 77702 |
| 48205 | 2025-10-30 | 10442 | Crestmont Electric Supply Co. | Standard | 25-142 | Crenshaw Terrace Residences | Crenshaw site | 3910 Crenshaw Blvd, Los Angeles, CA 90008 | FOB Jobsite | Prepaid | Net 30 | J. Lewis | A. Vasquez | Per quote 77730 |
| 48210 | 2025-10-31 | 10876 | Arroyo Strut &amp; Fastener | Standard | 25-114 | Vermont Medical Pavilion | Vermont yard | 1240 S Vermont Ave, Los Angeles, CA 90006 | FOB Origin | Collect | Net 30 | J. Lewis | B. Nichols |   |
| 48214 | 2025-11-03 | 10518 | Delroy Wire &amp; Cable Corp. | Standard | 25-142 | Crenshaw Terrace Residences | Crenshaw site | 3910 Crenshaw Blvd, Los Angeles, CA 90008 | FOB Destination | Prepaid | Net 30 | J. Lewis | A. Vasquez |   |
| 48221 | 2025-11-03 | 11390 | Stanhope Switchgear &amp; Controls | Standard | 25-150 | Berth 204 Terminal Lighting | Berth 204 | Berth 204, Wilmington, CA 90744 | FOB Factory | PPD &amp; ADD | Net 30 | M. Sims | T. Cook |   |
| 48226 | 2025-11-04 | 10442 | Crestmont Electric Supply Co. | Standard | 24-097 | Civic Tower Tenant Improvements | Civic Tower dock | 417 S Hill St, 14th Fl, Los Angeles, CA 90013 | FOB Jobsite | Prepaid | Net 30 | J. Lewis | B. Nichols |   |
| 48231 | 2025-11-05 | 10442 | Crestmont Electric Supply Co. | Standard | 25-150 | Berth 204 Terminal Lighting | Berth 204 | Berth 204, Wilmington, CA 90744 | FOB Jobsite | Prepaid | Net 30 | J. Lewis | T. Cook | Per quote 77841 |
| 48239 | 2025-11-07 | 10442 | Crestmont Electric Supply Co. | Standard | 25-131 | Harbor Gateway Data Hall 2 | OEG Prefab Shop | 5920 S Avalon Blvd, Los Angeles, CA 90003 | FOB Jobsite | Prepaid | Net 30 | J. Lewis | M. Dunn | Prefab device assemblies |
| 48244 | 2025-11-10 | 10876 | Arroyo Strut &amp; Fastener | Standard | 25-142 | Crenshaw Terrace Residences | Crenshaw site | 3910 Crenshaw Blvd, Los Angeles, CA 90008 | FOB Origin | Collect | Net 30 | J. Lewis | A. Vasquez |   |
| 48247 | 2025-11-10 | 10518 | Delroy Wire &amp; Cable Corp. | Standard | 25-131 | Harbor Gateway Data Hall 2 | OEG Prefab Shop | 5920 S Avalon Blvd, Los Angeles, CA 90003 | FOB Destination | Prepaid | Net 30 | J. Lewis | M. Dunn |   |
| 48254 | 2025-11-11 | 12015 | Bayline Industrial Supply | Standard | 25-114 | Vermont Medical Pavilion | Vermont yard | 1240 S Vermont Ave, Los Angeles, CA 90006 | FOB Destination | Prepaid | Net 30 | J. Lewis | B. Nichols |   |
| 48263 | 2025-11-13 | 10442 | Crestmont Electric Supply Co. | Standard | 25-114 | Vermont Medical Pavilion | OEG Prefab Shop | 5920 S Avalon Blvd, Los Angeles, CA 90003 | FOB Jobsite | Prepaid | Net 30 | J. Lewis | M. Dunn | Per quote 77958. Prefab racks L5-L8 |
| 48271 | 2025-11-17 | 10442 | Crestmont Electric Supply Co. | Standard | 25-131 | Harbor Gateway Data Hall 2 | Harbor Gateway site | 15580 S Figueroa St, Los Angeles, CA 90248 | FOB Jobsite | Prepaid | Net 30 | J. Lewis | T. Cook |   |
| 48278 | 2025-11-17 | 10876 | Arroyo Strut &amp; Fastener | Standard | 24-097 | Civic Tower Tenant Improvements | Civic Tower dock | 417 S Hill St, 14th Fl, Los Angeles, CA 90013 | FOB Origin | Collect | Net 30 | J. Lewis | B. Nichols |   |
| 48288 | 2025-11-20 | 10518 | Delroy Wire &amp; Cable Corp. | Standard | 25-131 | Harbor Gateway Data Hall 2 | Harbor Gateway site | 15580 S Figueroa St, Los Angeles, CA 90248 | FOB Destination | Prepaid | Net 30 | J. Lewis | T. Cook | Feeders DP-1, DP-2. Copper only |
| 48298 | 2025-11-24 | 10442 | Crestmont Electric Supply Co. | Standard | 25-114 | Vermont Medical Pavilion | Vermont yard | 1240 S Vermont Ave, Los Angeles, CA 90006 | FOB Jobsite | Prepaid | Net 30 | J. Lewis | B. Nichols | Hospital grade only, no substitutes |
| 48302 | 2025-11-24 | 10518 | Delroy Wire &amp; Cable Corp. | Standard | 25-114 | Vermont Medical Pavilion | Vermont yard | 1240 S Vermont Ave, Los Angeles, CA 90006 | FOB Destination | Prepaid | Net 30 | J. Lewis | B. Nichols |   |
| 48310 | 2025-11-26 | 11207 | Lindero Lighting Group | Standard | 24-097 | Civic Tower Tenant Improvements | Civic Tower dock | 417 S Hill St, 14th Fl, Los Angeles, CA 90013 | FOB Factory | PPD &amp; ADD | Net 45 | M. Sims | B. Nichols |   |
| 48317 | 2025-12-01 | 12015 | Bayline Industrial Supply | Standard | 25-142 | Crenshaw Terrace Residences | Crenshaw site | 3910 Crenshaw Blvd, Los Angeles, CA 90008 | FOB Destination | Prepaid | Net 30 | J. Lewis | A. Vasquez |   |
| 48322 | 2025-12-01 | 10442 | Crestmont Electric Supply Co. | Standard | 25-142 | Crenshaw Terrace Residences | Crenshaw site | 3910 Crenshaw Blvd, Los Angeles, CA 90008 | FOB Jobsite | Prepaid | Net 30 | J. Lewis | A. Vasquez |   |
| 48329 | 2025-12-02 | 10518 | Delroy Wire &amp; Cable Corp. | Standard | 24-097 | Civic Tower Tenant Improvements | Civic Tower dock | 417 S Hill St, 14th Fl, Los Angeles, CA 90013 | FOB Destination | Prepaid | Net 30 | J. Lewis | B. Nichols |   |
| 48335 | 2025-12-04 | 10876 | Arroyo Strut &amp; Fastener | Standard | 25-150 | Berth 204 Terminal Lighting | Berth 204 | Berth 204, Wilmington, CA 90744 | FOB Origin | Collect | Net 30 | J. Lewis | T. Cook |   |
| 48340 | 2025-12-05 | 10442 | Crestmont Electric Supply Co. | Standard | 25-114 | Vermont Medical Pavilion | Vermont yard | 1240 S Vermont Ave, Los Angeles, CA 90006 | FOB Jobsite | Prepaid | Net 30 | J. Lewis | B. Nichols | Per quote 78203 |
| 48345 | 2025-12-08 | 12015 | Bayline Industrial Supply | Standard | 25-131 | Harbor Gateway Data Hall 2 | OEG Prefab Shop | 5920 S Avalon Blvd, Los Angeles, CA 90003 | FOB Destination | Prepaid | Net 30 | J. Lewis | M. Dunn |   |
| 48351 | 2025-12-09 | 10442 | Crestmont Electric Supply Co. | Standard | 24-097 | Civic Tower Tenant Improvements | Civic Tower dock | 417 S Hill St, 14th Fl, Los Angeles, CA 90013 | FOB Jobsite | Prepaid | Net 30 | J. Lewis | B. Nichols |   |
| 48363 | 2025-12-15 | 10442 | Crestmont Electric Supply Co. | Standard | 25-150 | Berth 204 Terminal Lighting | Berth 204 | Berth 204, Wilmington, CA 90744 | FOB Jobsite | Prepaid | Net 30 | J. Lewis | T. Cook |   |
| 48366 | 2025-12-15 | 10876 | Arroyo Strut &amp; Fastener | Standard | 25-114 | Vermont Medical Pavilion | Vermont yard | 1240 S Vermont Ave, Los Angeles, CA 90006 | FOB Origin | Collect | Net 30 | J. Lewis | B. Nichols |   |

**Sheet: PO Lines**

| PO | Line | Item | Qty | UOM | Unit Price | Price Per | Line Total |
|---|---|---|---|---|---|---|---|
| 47986 | 1 | Lighting fixture package per Lindero quote LQ-5127 rev C | 1 | LOT | 214800 | LOT | 214800 |
| 47986 |   | Type A1  2x4 LED troffer, 4000K | 412 | EA | incl | LOT |   |
| 47986 |   | Type A2  2x2 LED troffer, 4000K | 268 | EA | incl | LOT |   |
| 47986 |   | Type B1  6" LED downlight | 540 | EA | incl | LOT |   |
| 47986 |   | Type C1  4' LED strip | 186 | EA | incl | LOT |   |
| 47986 |   | Type D1  Corridor wall sconce | 148 | EA | incl | LOT |   |
| 47986 |   | Type E1  LED exit sign | 96 | EA | incl | LOT |   |
| 47986 |   | Type F1  Emergency twin head | 84 | EA | incl | LOT |   |
| 47986 |   | Type G1  Garage vaportight, 4' | 210 | EA | incl | LOT |   |
| 47986 |   | Type H1  LED bollard, 42" | 22 | EA | incl | LOT |   |
| 47986 |   | Type J1  Site pole light, 20' w/ pole | 14 | EA | incl | LOT |   |
| 47986 |   | Type K1  Lobby pendant, 60" ring | 6 | EA | incl | LOT |   |
| 48008 | 1 | Recip saw blade, 9" 14 TPI, 5-pack | 40 | PK | 13.9 | PK | 556 |
| 48008 | 2 | Wire pulling lube, 5 gal pail | 10 | EA | 61.4 | EA | 614 |
| 48008 | 3 | Pull line, poly, 6500' bucket | 16 | EA | 32.8 | EA | 524.8 |
| 48008 | 4 | Firestop sealant, intumescent, 20 oz sausage | 120 | EA | 17.25 | EA | 2070 |
| 48019 | 1 | MSB-2 main switchboard, 4000A 480/277V 3PH 4W, 65kAIC | 1 | EA | 186400 | EA | 186400 |
| 48019 | 2 | Distribution panel 800A, DP series, 480/277V | 4 | EA | 7850 | EA | 31400 |
| 48019 | 3 | Lighting/receptacle panel 225A, 42 ckt, 208/120V | 12 | EA | 2140 | EA | 25680 |
| 48019 | 4 | Dry-type transformer, 75 kVA, 480-208Y/120, TP-1 | 3 | EA | 5380 | EA | 16140 |
| 48019 | 5 | Field startup and commissioning, MSB-2, 2 days on site | 1 | LS | 6500 | LS | 6500 |
| 48038 | 1 | 1" GRC conduit, hot-dip galv, w/ cplg | 260 | STK | 31.2 | STK | 8112 |
| 48038 | 2 | 2" GRC conduit, hot-dip galv, w/ cplg | 180 | STK | 68.4 | STK | 12312 |
| 48038 | 3 | 1" EMT connector, compression, steel | 200 | EA | 1.94 | EA | 388 |
| 48038 | 4 | Ground rod, 3/4" x 10', copper-bonded | 60 | EA | 31.6 | EA | 1896 |
| 48038 | 5 | Ground rod clamp, 3/4", bronze | 60 | EA | 3.95 | EA | 237 |
| 48059 | 1 | Lighting fixture package per Lindero quote LQ-5190 | 1 | LOT | 92568 | LOT | 92568 |
| 48059 |   | Type AA  High-bay LED, 18,000 lm | 164 | EA | incl | LOT |   |
| 48059 |   | Type BB  Aisle LED strip, 8' | 320 | EA | incl | LOT |   |
| 48059 |   | Type CC  Exterior wall pack | 38 | EA | incl | LOT |   |
| 48059 |   | Type DD  LED exit/emergency combo | 72 | EA | incl | LOT |   |
| 48059 |   | Type EE  Office 2x4 troffer | 110 | EA | incl | LOT |   |
| 48071 | 1 | 4" sq x 1-1/2" deep box, comb KO | 1500 | EA | 1.95 | EA | 2925 |
| 48071 | 2 | 1G mud ring, 4" sq, 5/8" raised | 1200 | EA | 1.18 | EA | 1416 |
| 48071 | 3 | 4" sq blank cover, flat | 900 | EA | 0.62 | EA | 558 |
| 48071 | 4 | 1/2" EMT connector, set screw, steel, insul throat | 1600 | EA | 0.54 | EA | 864 |
| 48071 | 5 | 1/2" EMT conduit, galv steel | 900 | STK | 6.2 | STK | 5580 |
| 48071 | 6 | Occupancy sensor, ceiling, dual tech, 24V | 120 | EA | 71.5 | EA | 8580 |
| 48088 | 1 | Lighting/receptacle panel 225A, 42 ckt, 208/120V | 14 | EA | 2140 | EA | 29960 |
| 48088 | 2 | Dry-type transformer, 45 kVA, 480-208Y/120, TP-1 | 4 | EA | 3920 | EA | 15680 |
| 48088 | 3 | Safety switch, 100A 3P 600V, NEMA 3R, fused | 18 | EA | 486 | EA | 8748 |
| 48092 | 1 | #2 THHN/THWN-2 copper, black | 4800 | FT | 1.94 | FT | 9312 |
| 48092 | 2 | #1/0 THHN/THWN-2 copper, black | 2800 | FT | 3.04 | FT | 8512 |
| 48092 | 3 | #6 THHN/THWN-2 copper, black | 6000 | FT | 0.82 | FT | 4920 |
| 48117 | 1 | #12 THHN/THWN-2 copper, stranded, 2500' reel | 40 | RL | 462.5 | RL | 18500 |
| 48117 | 2 | #10 THHN/THWN-2 copper, stranded, 2500' reel | 24 | RL | 740 | RL | 17760 |
| 48117 | 3 | 3/4" EMT conduit, galv steel | 900 | STK | 9.6 | STK | 8640 |
| 48117 | 4 | 3/4" EMT connector, set screw, steel, insul throat | 1800 | EA | 0.74 | EA | 1332 |
| 48117 | 5 | 3/4" EMT coupling, set screw, steel | 1800 | EA | 0.69 | EA | 1242 |
| 48133 | 1 | Vinyl electrical tape, 3/4" x 66', black | 600 | RL | 1.42 | RL | 852 |
| 48133 | 2 | Cut-resistant gloves, A4, L/XL | 144 | PR | 8.75 | PR | 1260 |
| 48133 | 3 | Recip saw blade, 9" 14 TPI, 5-pack | 80 | PK | 13.9 | PK | 1112 |
| 48133 | 4 | Wire pulling lube, 5 gal pail | 24 | EA | 61.4 | EA | 1473.6 |
| 48133 | 5 | Cable tie, 14", 50 lb, UV black | 12000 | EA | 71 | M | 852 |
| 48142 | 1 | 4" PVC Sch 40 conduit, belled end | 480 | STK | 31.8 | STK | 15264 |
| 48142 | 2 | 2" PVC Sch 40 conduit, belled end | 360 | STK | 12.9 | STK | 4644 |
| 48142 | 3 | 2" GRC conduit, hot-dip galv, w/ cplg | 120 | STK | 68.4 | STK | 8208 |
| 48142 | 4 | #6 bare copper, solid, soft drawn, 315' coil | 12 | CL | 220.5 | CL | 2646 |
| 48155 | 1 | Duplex receptacle, 20A 125V, spec grade, ivory | 1200 | EA | 3.15 | EA | 3780 |

… (129 more rows in the original file)

## receiving\_log\_100125\_010926.csv

[Open the file](inputs/receiving_log_100125_010926.csv) · CSV table, 28 KB

| rcvd\_date | location | job | supplier | slip\_no | po\_on\_slip | item\_as\_written | qty | unit | by |
|---|---|---|---|---|---|---|---|---|---|
| 10/06/2025 | Civic Tower dock | 24-097 | Bayline | B902224 | 48008 | pull lube 5g | 2 | ea | BN |
| 10/06/2025 | Civic Tower dock | 24-097 | Bayline | B902224 | 48008 | pull string bkt | 6 | ea | BN |
| 10/06/2025 | Civic Tower dock | 24-097 | Bayline | B902224 | 48008 | firestop tubes | 36 | ea | BN |
| 10/07/2025 | Berth 204 | 25-150 | Crestmont | 88054 | 48038 | 1 rigid | 260 | stk | TC |
| 10/07/2025 | Berth 204 | 25-150 | Crestmont | 88054 | 48038 | 2 rigid | 120 | stk | TC |
| 10/07/2025 | Berth 204 | 25-150 | Crestmont | 88054 | 48038 | ground rods | 20 | ea | TC |
| 10/14/2025 | Harbor Gateway site | 25-131 | Crestmont | 88059 | 48071 | 4sq box | 500 | ea | TC |
| 10/14/2025 | Harbor Gateway site | 25-131 | Crestmont | 88059 | 48071 | 1g mud ring | 400 | ea | TC |
| 10/14/2025 | Harbor Gateway site | 25-131 | Crestmont | 88059 | 48071 | 1/2 ss conn | 600 | ea | TC |
| 10/14/2025 | Harbor Gateway site | 25-131 | Crestmont | 88059 | 48071 | 1/2 emt | 300 | stk | TC |
| 10/16/2025 | Vermont yard | 25-114 | Crestmont | 88066 | 48117 | #12 thhn 2500 rl | 14 | rl | BN |
| 10/16/2025 | Vermont yard | 25-114 | Crestmont | 88066 | 48117 | #10 thhn 2500 rl | 12 | rl | BN |
| 10/16/2025 | Vermont yard | 25-114 | Crestmont | 88066 | 48117 | 3/4 emt | 350 | stk | BN |
| 10/16/2025 | Vermont yard | 25-114 | Crestmont | 88066 | 48117 | 3/4 ss conn | 800 | ea | BN |
| 10/16/2025 | Vermont yard | 25-114 | Crestmont | 88066 | 48117 | 3/4 ss cplg | 800 | ea | BN |
| 10/17/2025 | Berth 204 | 25-150 | Delroy | DW30423 | 48092 | 1/0 blk | 1200 | ft | TC |
| 10/17/2025 | Berth 204 | 25-150 | Delroy | DW30423 | 48092 | #6 blk | 2500 | ft | TC |
| 10/23/2025 | Harbor Gateway site | 25-131 | Bayline |   | 48133 | blk tape | 150 | rl | TC |
| 10/23/2025 | Harbor Gateway site | 25-131 | Bayline |   | 48133 | cut gloves | 60 | pr | TC |
| 10/23/2025 | Harbor Gateway site | 25-131 | Bayline |   | 48133 | sawzall blades | 30 | pk | TC |
| 10/23/2025 | Harbor Gateway site | 25-131 | Bayline |   | 48133 | 14in ties | 3000 | ea | TC |
| 10/28/2025 | Crenshaw site | 25-142 | Lindero | LG6131 | 47986 | type A1 2x4 | 200 | ea | AV |
| 10/28/2025 | Crenshaw site | 25-142 | Lindero | LG6131 | 47986 | type B1 6in cans | 540 | ea | AV |
| 10/28/2025 | Crenshaw site | 25-142 | Lindero | LG6131 | 47986 | type G1 vaportites | 210 | ea | AV |
| 10/29/2025 | Berth 204 | 25-150 | Crestmont | 88077 | 48142 | 4 pvc | 160 | stk | TC |
| 10/29/2025 | Berth 204 | 25-150 | Crestmont | 88077 | 48142 | 2 pvc | 120 | stk | TC |
| 10/29/2025 | Berth 204 | 25-150 | Crestmont | 88077 | 48142 | 2 rigid | 60 | stk | TC |
| 10/30/2025 | Harbor Gateway site | 25-131 | Arroyo | PL-6494 | 48161 | deep strut 10ft | 120 | stk | TC |
| 10/30/2025 | Harbor Gateway site | 25-131 | Arroyo | PL-6494 | 48161 | 3/8 rod | 200 | stk | TC |
| 10/30/2025 | Harbor Gateway site | 25-131 | Arroyo | PL-6494 | 48161 | 3/8 spring nuts | 1500 | ea | TC |
| 10/30/2025 | Harbor Gateway site | 25-131 | Arroyo | PL-6494 | 48161 | 3/8 hex nuts | 5000 | ea | TC |
| 10/30/2025 | Harbor Gateway site | 25-131 | Arroyo | PL-6494 | 48161 | 3/8 fender wash | 2000 | ea | TC |
| 11/04/2025 | Vermont yard | 25-114 | Crestmont | 88086 | 48117 | #12 thhn 2500 rl | 18 | rl | BN |
| 11/04/2025 | Vermont yard | 25-114 | Crestmont | 88086 | 48117 | #10 thhn 2500 rl | 12 | rl | BN |
| 11/04/2025 | Vermont yard | 25-114 | Crestmont | 88086 | 48117 | 3/4 emt | 400 | stk | BN |
| 11/04/2025 | Vermont yard | 25-114 | Crestmont | 88086 | 48117 | 3/4 ss conn | 1000 | ea | BN |
| 11/04/2025 | Vermont yard | 25-114 | Crestmont | 88086 | 48117 | 3/4 ss cplg | 1000 | ea | BN |
| 11/05/2025 | Berth 204 | 25-150 | Crestmont | 88093 | 48038 | 2 rigid | 60 | stk | TC |
| 11/05/2025 | Berth 204 | 25-150 | Crestmont | 88093 | 48038 | 1 comp conn | 100 | ea | TC |
| 11/05/2025 | Berth 204 | 25-150 | Crestmont | 88093 | 48038 | rod clamps | 30 | ea | TC |
| 11/05/2025 | Civic Tower dock | 24-097 | Bayline | B902236 | 48008 | sawzall blades | 20 | pk | BN |
| 11/05/2025 | Civic Tower dock | 24-097 | Bayline | B902236 | 48008 | pull lube 5g | 4 | ea | BN |
| 11/05/2025 | Civic Tower dock | 24-097 | Bayline | B902236 | 48008 | pull string bkt | 4 | ea | BN |
| 11/05/2025 | Civic Tower dock | 24-097 | Bayline | B902236 | 48008 | firestop tubes | 36 | ea | BN |
| 11/07/2025 | Crenshaw site | 25-142 | Crestmont | 88104 | 48205 | 3/4 emt | 250 | stk | AV |
| 11/07/2025 | Crenshaw site | 25-142 | Crestmont | 88104 | 48205 | 3/4 ss conn | 1000 | ea | AV |
| 11/07/2025 | Crenshaw site | 25-142 | Crestmont | 88104 | 48205 | 4sq box | 400 | ea | AV |
| 11/07/2025 | Crenshaw site | 25-142 | Crestmont | 88104 | 48205 | #12 thhn 2500 rl | 8 | rl | AV |
| 11/10/2025 | Harbor Gateway site | 25-131 | Crestmont |   | 48198 | 4 emt | 70 | stk | TC |
| 11/10/2025 | Harbor Gateway site | 25-131 | Crestmont |   | 48198 | 4 ss conn | 20 | ea | TC |
| 11/10/2025 | Harbor Gateway site | 25-131 | Crestmont |   | 48198 | 4 ss cplg | 60 | ea | TC |
| 11/10/2025 | Harbor Gateway site | 25-131 | Delroy | DW30437 | 48167 | 18/2 shld | 10000 | ft | TC |
| 11/10/2025 | Harbor Gateway site | 25-131 | Delroy | DW30437 | 48167 | 250 blk | 1500 | ft | TC |
| 11/10/2025 | Harbor Gateway site | 25-131 | Delroy | DW30437 | 48167 | #4 grn | 1200 | ft | TC |
| 11/12/2025 | Crenshaw site | 25-142 | Crestmont | 88114 | 48155 | 20a duplex ivory | 400 | ea | AV |
| 11/12/2025 | Crenshaw site | 25-142 | Crestmont | 88114 | 48155 | gfci ivory | 80 | ea | AV |
| 11/12/2025 | Crenshaw site | 25-142 | Crestmont | 88114 | 48155 | 1p switch | 200 | ea | AV |
| 11/12/2025 | Crenshaw site | 25-142 | Crestmont | 88114 | 48155 | 1g plates | 600 | ea | AV |
| 11/13/2025 | Crenshaw site | 25-142 | Lindero | LG6134 | 47986 | type A2 2x2 | 268 | ea | AV |

… (301 more rows in the original file)

## stanhope\_switchboard.eml

[Open the file](inputs/stanhope_switchboard.eml) · email, 1 KB

```
From: Minh Sims <msims@ostranderelectricgroup.com>
To: Leilani Hudson <lhudson@ostranderelectricgroup.com>
Date: Fri, 09 Jan 2026 09:17:00 -0800
Subject: Stanhope MSB-2

Leilani,

Stanhope is asking about SI-70372. The board left their dock on the 30th and is sitting at the carrier's terminal in Phoenix with an axle permit problem. Site expects it the week of the 19th. They want to know when they will see money.

Minh Sims
Purchasing
```
