# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## bank\_ach\_guide\_and\_line\_letter.pdf

[Open the file](inputs/bank_ach_guide_and_line_letter.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
First Loosahatchie Bank
Business Online: importing an ACH payment file
Rev. 01/2026. For customers with ACH origination. Company ID for Nonconnah Produce Co., Inc.:
1620448127.
Timing
A file approved by 2:00 p.m. Central on a banking day can carry effective dates from the next
banking day through the fifth banking day after approval. One file may carry several effective dates.
Your account is debited on each effective date.
A file is approved once, as a whole. If any row fails, the whole file is rejected. Rows fail when the
effective date is not a banking day or is outside the window, when a routing number is not valid, or
when the trailer does not agree.
Layout
Plain comma-separated text. No heading row. One D row per payee per effective date, then one T
row at the end. Every row has nine fields.
Field
Detail row
Trailer row
1
D
T
2
Effective date, YYYYMMDD
Number of D rows
3
Payee name, capital letters, digits and spaces only, 22
characters at most
Total dollars, two decimals
4
Routing number, 9 digits
Entry hash (see below)
5
Account number, digits only, up to 17
empty
6
C for checking, S for savings
empty
7
Amount, two decimals, no dollar sign or commas
empty
8
Your vendor number, 15 characters at most
empty
9
Remittance text, 80 characters at most, no commas
empty
Entry hash: add up the first eight digits of the routing number on every D row. If the sum has more
than ten digits, keep the ten on the right.
File name: NPC_YYYYMMDD_nn.csv, where the date is the day the file will be approved and nn is
01, 02 and so on.
Example, not real accounts:
D,20260312,SAMPLE SUPPLY CO,123456780,000111222,C,1250.00,SAMPLE,INV 100 INV 101
T,1,1250.00,12345678,,,,,
Wires: $30 each, same day if approved by 3:00 p.m. Central on a banking day.

--- page 2 of 2 ---
First Loosahatchie Bank
Commercial Lending, 5050 Summer Grove Plaza, Memphis, TN 38122
June 12, 2026
Nonconnah Produce Co., Inc.
Attention: Douglas Turner and Theresa Singh
Revolving line of credit, loan 60-11874: weekly availability
This is what your May 31 borrowing base supports for the week of June 15 and the week of June
22.
Borrowing base
$150,000.00
Less principal outstanding
$110,000.00
Available to draw
$40,000.00
Rate, variable, actual days over 360
8.25%
Draws and paydowns are in multiples of $5,000. A draw request signed by both authorized signers
and received by noon on a banking day is funded that day. You may send a signed request up to
three banking days ahead of the funding date.
Please remember that section 6.3 of the loan agreement calls for at least $25,000 in the operating
account at the end of every day. We do not fund draws while an account is below it, and we treat a
shortfall as a default.
The next borrowing base certificate is due July 10. Call me with any questions at 901-555-0114.
Sandra Whitfield
Vice President, Commercial Lending
```

## bills\_folder.pdf

[Open the file](inputs/bills_folder.pdf) · PDF, 183 KB

```
--- page 1 of 63 ---
Rio Concho Onion Co.
PO Box 1180  |  San Angelo, TX 76902  |  325-555-0171
INVOICE
Invoice no.
44107
Date
05/06/2026
Customer PO
26-1098
Terms
Per agreement
PACA license
19930277
Bill to
Nonconnah Produce Co., Inc.
1880 Tolliver Avenue
Memphis, TN 38106
Ship to: same, dock 2   FOB shipping point
Description
Qty
Unit
Price
Amount
560
sk
16.90
9,464.00
Onions, yellow, jumbo, 50 lb sack
Total due
$9,464.00
The perishable agricultural commodities listed on this invoice are sold subject to the statutory trust authorized by section 5(c) of the Perishable Agricultural
Commodities Act, 1930 (7 U.S.C. 499e(c)). The seller of these commodities retains a trust claim over these commodities, all inventories of food or other
products derived from these commodities, and any receivables or proceeds from the sale of these commodities until full payment is received.
MATCHED TO PO / RECEIVER
06/12/26   SG / JH
KEYED
06/12/26  LD

--- page 2 of 63 ---
GU
Gateway Uniform & Linen
1401 Thomas Siding, Memphis, TN 38107  901-555-0173
Invoice
Invoice no.
G-77102
Date
May 19, 2026
Terms
Net 30
Bill to
Nonconnah Produce Co., Inc.
1880 Tolliver Avenue
Memphis, TN 38106
Description
Qty
Unit
Price
Amount
22
ea
6.75
148.50
Uniform rental, 22 employees, weekly
1
50.50
50.50
Dock mats and shop towels
Subtotal
199.00
Sales tax 9.75%
19.40
Total due
$218.40
Service agreement 2207. Questions: route office.
BILL CHECKED
06/12/26   SG
KEYED
06/12/26  LD

--- page 3 of 63 ---
Rio Concho Onion Co.
PO Box 1180  |  San Angelo, TX 76902  |  325-555-0171
INVOICE
Invoice no.
44672
Date
05/20/2026
Customer PO
26-1141
Terms
Per agreement
PACA license
19930277
Bill to
Nonconnah Produce Co., Inc.
1880 Tolliver Avenue
Memphis, TN 38106
Ship to: same, dock 2   FOB shipping point
Description
Qty
Unit
Price
Amount
420
sk
16.00
6,720.00
Onions, yellow, jumbo, 50 lb sack
300
sk
10.60
3,180.00
Onions, red, jumbo, 25 lb sack
Total due
$9,900.00
The perishable agricultural commodities listed on this invoice are sold subject to the statutory trust authorized by section 5(c) of the Perishable Agricultural
Commodities Act, 1930 (7 U.S.C. 499e(c)). The seller of these commodities retains a trust claim over these commodities, all inventories of food or other
products derived from these commodities, and any receivables or proceeds from the sale of these commodities until full payment is received.
MATCHED TO PO / RECEIVER
06/12/26   SG / JH
KEYED
06/12/26  LD

--- page 4 of 63 ---
RB
River Bend Container Co.
3300 Harbor Chute Road, West Memphis, AR 72301  870-555-0112
Invoice
Invoice no.
RB-29984
Date
May 20, 2026
Customer PO
26-1132
Terms
2% 10 days, net 30
Bill to
Nonconnah Produce Co., Inc.
1880 Tolliver Avenue
Memphis, TN 38106
Description
Qty
Unit
Price
Amount
3,000
ea
2.04
6,120.00
Wax-alternative produce carton, 1-1/9 bu, printed
Subtotal
6,120.00
Freight (no discount)
300.00
Total due
$6,420.00
Discount applies to merchandise only, not freight. Payment must reach us by the tenth day from invoice date. 1.5% per month on
balances more than 30 days past due.
MATCHED TO PO / RECEIVER
06/12/26   SG / JH
KEYED
06/12/26  LD

--- page 5 of 63 ---
Overton Mutual Insurance Co.
PO Box 11920, Nashville, TN 37222
615-555-0116   billing@overtonmutual.com
Installment notice
Invoice no.
OM-77140-06
Date
May 18, 2026
Terms
Due 6/3
Bill to
Nonconnah Produce Co., Inc.
1880 Tolliver Avenue
Memphis, TN 38106
Description
Qty
Unit
Price
Amount
1
9,412.00
9,412.00
Commercial package and auto, policy NPC-77140, installment 6 of
10
Total due
$9,412.00
KEYED
06/12/26  LD

--- page 6 of 63 ---
Overton Mutual Insurance Co.
PO Box 11920, Nashville, TN 37222   615-555-0116
June 8, 2026
Nonconnah Produce Co., Inc.
1880 Tolliver Avenue
Memphis, TN 38106
Notice of cancellation for nonpayment of premium
Policy
NPC-77140, commercial package and business auto
Installment
6 of 10, invoice OM-77140-06, due June 3, 2026
Amount past due
$9,412.00
Cancellation takes effect
12:01 a.m. Central, June 23, 2026
We have not received the installment shown above. If the full amount is received in our account or at our
Nashville office before the cancellation takes effect, the policy will continue without a lapse and you may
disregard this notice.
If it is not, coverage ends on the date and time shown. Reinstatement after that date is at the company's
option and requires a signed statement of no losses.
Premium Accounting

--- page 7 of 63 ---
DELTA GUARD PEST CONTROL
2219 GETWELL COURT
MEMPHIS, TN 38118
PH 901-555-0127
INVOICE
INV NO
33071
DATE
05/21/2026
TERMS
Net 30
BILL TO
Nonconnah Produce Co., Inc.
1880 Tolliver Avenue
Memphis, TN 38106
Description
Qty
Unit
Price
Amount
1
mo
285.00
285.00
Monthly service, warehouse and dock, May
Total due
$285.00
TN charter 4471.
BILL CHECKED
06/12/26   SG
KEYED
06/12/26  LD

--- page 8 of 63 ---
Mid-River Food Labs Inc.
920 Marshall Annex, Memphis, TN 38103
901-555-0181   invoices@midriverlabs.com
Invoice
Invoice no.
MR-6618
Date
May 27, 2026
Customer PO
26-1156
Terms
Net 30
Bill to
Nonconnah Produce Co., Inc.
1880 Tolliver Avenue
Memphis, TN 38106
Description
Qty
Unit
Price
Amount
16
ea
42.00
672.00
Listeria environmental swab, composite
14
ea
32.00
448.00
Generic E. coli, finished product
Total due
$1,120.00
Results were released to your QA contact.
MATCHED TO PO / RECEIVER
06/12/26   SG
KEYED
06/12/26  LD

--- page 9 of 63 ---
GU
Gateway Uniform & Linen
1401 Thomas Siding, Memphis, TN 38107  901-555-0173
Invoice
Invoice no.
G-77240
Date
May 26, 2026
Terms
Net 30
Bill to
Nonconnah Produce Co., Inc.
1880 Tolliver Avenue
Memphis, TN 38106
Description
Qty
Unit
Price
Amount
22
ea
6.75
148.50
Uniform rental, 22 employees, weekly
1
50.50
50.50
Dock mats and shop towels
Subtotal
199.00
Sales tax 9.75%
19.40
Total due
$218.40
Service agreement 2207. Questions: route office.
BILL CHECKED
06/12/26   SG
KEYED
06/12/26  LD

--- page 10 of 63 ---
Coy Creek Waste Haulers
6100 Holmes Landing Road  |  Memphis, TN 38118  |  901-555-0192
INVOICE
Invoice no.
C-5518
Date
05/26/2026
Terms
Net 30
Bill to
Nonconnah Produce Co., Inc.
1880 Tolliver Avenue
Memphis, TN 38106
Description
Qty
Unit
Price
Amount
3
pull
410.00
1,230.00
30 yd open top, haul and dispose, organics
1
mo
145.00
145.00
Cardboard baler rental
Total due
$1,375.00
Tonnage over 8 tons billed at $46.
BILL CHECKED
06/12/26   SG
KEYED
06/12/26  LD

--- page 11 of 63 ---
Big Creek Refrigeration Service
5521 Crenshaw Lane, Millington, TN 38053
901-555-0184
INVOICE
Invoice no.
0619
Date
05/26/26
Customer PO
26-1152
Terms
Net 30
Bill to
Nonconnah Produce Co., Inc.
1880 Tolliver Avenue
Memphis, TN 38106
Description
Qty
Unit
Price
Amount
26
hr
95.00
2,470.00
Labor: cooler 2 compressor swap, 26 hrs
1
lot
1,360.00
1,360.00
Contactor, capacitor, refrigerant R-448A
2
ea
85.00
170.00
Service calls
Subtotal
4,000.00
Sales tax 9.75%
390.00
Total due
$4,390.00
Sole proprietorship. Make checks payable to Big Creek Refrigeration Service.
MATCHED TO PO / RECEIVER
06/12/26   SG
KEYED
06/12/26  LD

--- page 12 of 63 ---
YAZOO COLD PACK FOODS INC.
901 COMPRESS ROAD
YAZOO CITY, MS 39194
PH 662-555-0155
INVOICE
INV NO
088123
DATE
05/28/2026
CUST PO
26-1166
PACA license
20070918
BILL TO
Nonconnah Produce Co., Inc.
1880 Tolliver Avenue
Memphis, TN 38106
Ship to: same, dock 2   Delivered
Description
Qty
Unit
Price
Amount
160
cs
27.40
4,384.00
IQF broccoli florets, 12 x 2 lb
110
cs
58.50
6,435.00
IQF blueberries, 30 lb bulk
90
cs
22.60
2,034.00
IQF cut okra, 12 x 2 lb
Total due
$12,853.00
The perishable agricultural commodities listed on this invoice are sold subject to the statutory trust authorized by section
5(c) of the Perishable Agricultural Commodities Act, 1930 (7 U.S.C. 499e(c)). The seller of these commodities retains a trust
claim over these commodities, all inventories of food or other products derived from these commodities, and any receivables or
proceeds from the sale of these commodities until full payment is received.
MATCHED TO PO / RECEIVER
06/12/26   SG / JH
KEYED
06/12/26  LD

--- page 13 of 63 ---
Kemway Sanitation Supply
4040 Distriplex Cove  |  Memphis, TN 38118  |  901-555-0158
INVOICE
Invoice no.
K-90412
Date
05/25/2026
Customer PO
26-1148
Terms
Net 30
Bill to
Nonconnah Produce Co., Inc.
1880 Tolliver Avenue
Memphis, TN 38106
Description
Qty
Unit
Price
Amount
6
drum
198.00
1,188.00
Peroxyacetic acid sanitizer, 15 gal
12
pk
11.60
139.20
Chlorine test strips, 100 ct
8
pail
55.50
444.00
Foaming degreaser, 5 gal
Subtotal
1,771.20
Sales tax 9.75%
172.69
Total due
$1,943.89
SDS sheets at request.
MATCHED TO PO / RECEIVER
06/12/26   SG / JH
KEYED
06/12/26  LD

--- page 14 of 63 ---
Southaven Poly & Film Inc.
1245 Stateline Industrial Cove, Southaven, MS 38671
662-555-0190
INVOICE
Invoice no.
7690
Date
05/27/26
Customer PO
26-1158
Terms
1% 10, Net 30
Bill to
Nonconnah Produce Co., Inc.
1880 Tolliver Avenue
Memphis, TN 38106
Description
Qty
Unit
Price
Amount
180
cs
38.00
6,840.00
Clamshell, PET, 16 oz, 300/cs
70
roll
52.00
3,640.00
Lidding film, anti-fog, 14 in roll
Total due
$10,480.00
Discount of 1% on merchandise if received within 10 days of invoice date. Late charge 1.5% per month, assessed on accounts over 30 days
past due.
MATCHED TO PO / RECEIVER
06/12/26   SG / JH
KEYED
06/12/26  LD

--- page 15 of 63 ---
Blue Levee Trucking LLC
1090 Riverport Loop  |  Memphis, TN 38109  |  901-555-0103
INVOICE
Invoice no.
BL-2307
Date
05/27/2026
Customer PO
26-1141
Terms
Net 30
Bill to
Nonconnah Produce Co., Inc.
1880 Tolliver Avenue
Memphis, TN 38106
Description
Qty
Unit
Price
Amount
1
load
3,140.00
3,140.00
Linehaul, San Angelo TX - Memphis TN, reefer, PO 26-1141
1
410.00
410.00
Fuel surcharge
2
hr
45.00
90.00
Detention, 2 hrs
Total due
$3,640.00
This invoice has been assigned to, and is payable only to, Crestline Receivables Funding LLC, PO Box 2206, Birmingham, AL
35201.
MATCHED TO PO / RECEIVER
06/12/26   SG
KEYED
06/12/26  LD

--- page 16 of 63 ---
Blue Levee Trucking LLC
1090 Riverport Loop  |  Memphis, TN 38109  |  901-555-0103
INVOICE
Invoice no.
BL-2291
Date
05/26/2026
Customer PO
26-1129
Terms
Net 30
Bill to
Nonconnah Produce Co., Inc.
1880 Tolliver Avenue
Memphis, TN 38106
Description
Qty
Unit
Price
Amount
1
load
3,350.00
3,350.00
Linehaul, Nogales AZ - Memphis TN, reefer, PO 26-1129
1
500.00
500.00
Fuel surcharge
Total due
$3,850.00
This invoice has been assigned to, and is payable only to, Crestline Receivables Funding LLC, PO Box 2206, Birmingham, AL
35201.
MATCHED TO PO / RECEIVER
06/12/26   SG
KEYED
06/12/26  LD

--- page 17 of 63 ---
Cotton Row Carriers Inc.
266 Florida Yard Street, Memphis, TN 38106
901-555-0151   dispatch@cottonrowcarriers.com
Invoice
Invoice no.
CR-1188
Date
May 26, 2026
Customer PO
26-1150
Terms
Net 30
Bill to
Nonconnah Produce Co., Inc.
1880 Tolliver Avenue
Memphis, TN 38106
Description
Qty
Unit
Price
Amount
1
load
3,600.00
3,600.00
Linehaul, Salinas CA - Memphis TN, reefer, PO 26-1150
1
550.00
550.00
Fuel surcharge
Total due
$4,150.00
Please include our invoice number with payment.
MATCHED TO PO / RECEIVER
06/12/26   SG
KEYED
06/12/26  LD

--- page 18 of 63 ---
Tallahatchie Sweet Potato Co.
4420 Highway 8 West, Vardaman, MS 38878
662-555-0109   billing@tallahatchiesweets.com
Invoice
Invoice no.
TS-1190
Date
May 26, 2026
Customer PO
26-1159
Terms
Per agreement
PACA license
20020645
Bill to
Nonconnah Produce Co., Inc.
1880 Tolliver Avenue
Memphis, TN 38106
Ship to: same, dock 2   Delivered
Description
Qty
Unit
Price
Amount
420
ctn
18.00
7,560.00
Sweet potatoes, US No. 1, 40 lb ctn
Total due
$7,560.00
The perishable agricultural commodities listed on this invoice are sold subject to the statutory trust authorized by section 5(c) of the Perishable Agricultural Commodities
Act, 1930 (7 U.S.C. 499e(c)). The seller of these commodities retains a trust claim over these commodities, all inventories of food or other products derived from these
commodities, and any receivables or proceeds from the sale of these commodities until full payment is received.
MATCHED TO PO / RECEIVER
06/12/26   SG / JH
KEYED
06/12/26  LD

--- page 19 of 63 ---
RB
River Bend Container Co.
3300 Harbor Chute Road, West Memphis, AR 72301  870-555-0112
CREDIT MEMO
Credit no.
CM-0412
Date
May 29, 2026
Customer PO
26-1132
Bill to
Nonconnah Produce Co., Inc.
1880 Tolliver Avenue
Memphis, TN 38106
Description
Qty
Unit
Price
Amount
-300
ea
2.04
(612.00)
Return: cartons, misprinted, 1-1/9 bu (ref. RB-29984)
Total credit
(612.00)
Discount applies to merchandise only, not freight. Payment must reach us by the tenth day from invoice date. 1.5% per month on
balances more than 30 days past due.

--- page 20 of 63 ---
SY
Santa Ynez Berry Shippers Inc.
2250 Foxen Grade Road, Santa Maria, CA 93454  805-555-0163
Invoice
Invoice no.
SI-107718
Date
June 1, 2026
Customer PO
26-1192
PACA license
19980436
Bill to
Nonconnah Produce Co., Inc.
1880 Tolliver Avenue
Memphis, TN 38106
Ship to: same, dock 2   FOB shipping point
Description
Qty
Unit
Price
Amount
760
flat
18.80
14,288.00
Strawberries, 8 x 1 lb clam
Total due
$14,288.00
The perishable agricultural commodities listed on this invoice are sold subject to the statutory trust authorized by section 5(c) of the Perishable Agricultural Commodities
Act, 1930 (7 U.S.C. 499e(c)). The seller of these commodities retains a trust claim over these commodities, all inventories of food or other products derived from these
commodities, and any receivables or proceeds from the sale of these commodities until full payment is received.
MATCHED TO PO / RECEIVER
06/12/26   SG / JH
KEYED
06/12/26  LD

--- page 21 of 63 ---
Big Creek Refrigeration Service
5521 Crenshaw Lane, Millington, TN 38053
901-555-0184
INVOICE
Invoice no.
0624
Date
05/28/26
Customer PO
26-1161
Terms
Net 30
Bill to
Nonconnah Produce Co., Inc.
1880 Tolliver Avenue
Memphis, TN 38106
Description
Qty
Unit
Price
Amount
8
hr
95.00
760.00
Labor: dock door air curtain, 8 hrs
1
lot
400.00
400.00
Motor and belt
Subtotal
1,160.00
Sales tax 9.75%
113.10
Total due
$1,273.10
Sole proprietorship. Make checks payable to Big Creek Refrigeration Service.
MATCHED TO PO / RECEIVER
06/12/26   SG
KEYED
06/12/26  LD

--- page 22 of 63 ---
Ozark Ridge Orchards LP
PO Box 219, Clarksville, AR 72830
479-555-0128
INVOICE
Invoice no.
OR-3107
Date
06/01/26
Customer PO
26-1185
Order date
05/29/26
PACA license
20110309
Bill to
Nonconnah Produce Co., Inc.
1880 Tolliver Avenue
Memphis, TN 38106
Ship to: same, dock 2   Delivered
Description
Qty
Unit
Price
Amount
380
box
23.50
8,930.00
Peaches, yellow flesh, 25 lb box, 2-1/2 up
Total due
$8,930.00
The perishable agricultural commodities listed on this invoice are sold subject to the statutory trust authorized by section 5(c) of the Perishable Agricultural Commodities Act,
1930 (7 U.S.C. 499e(c)). The seller of these commodities retains a trust claim over these commodities, all inventories of food or other products derived from these
commodities, and any receivables or proceeds from the sale of these commodities until full payment is received.
MATCHED TO PO / RECEIVER
06/12/26   SG / JH
KEYED
06/12/26  LD

--- page 23 of 63 ---
Plateau Greens Cooperative
388 Old Mill Pike, Crossville, TN 38555
931-555-0117   ar@plateaugreens.coop
Invoice
Invoice no.
5512
Date
Jun 2, 2026
Customer PO
26-1195
PACA license
20161122
Bill to
Nonconnah Produce Co., Inc.
1880 Tolliver Avenue
Memphis, TN 38106
Ship to: same, dock 2   Delivered
Description
Qty
Unit
Price
Amount
130
ctn
13.50
1,755.00
Collards, 24 bunch
110
ctn
13.25
1,457.50
Kale, green curly, 24 bunch
Total due
$3,212.50
The perishable agricultural commodities listed on this invoice are sold subject to the statutory trust authorized by section 5(c) of the Perishable Agricultural Commodities
Act, 1930 (7 U.S.C. 499e(c)). The seller of these commodities retains a trust claim over these commodities, all inventories of food or other products derived from these
commodities, and any receivables or proceeds from the sale of these commodities until full payment is received.
Checks: 388 Old Mill Pike, Crossville, TN 38555. ACH: Obed River Savings Bank, account ending 3184.
MATCHED TO PO / RECEIVER
06/12/26   SG / JH
KEYED
06/12/26  LD

--- page 24 of 63 ---
Valle Dorado Growers LLC
PO Box 4417  |  Nogales, AZ 85628  |  520-555-0142
INVOICE
Invoice no.
VD-20871
Date
05/31/2026
Customer PO
26-1187
Terms
PACA
PACA license
20040871
Bill to
Nonconnah Produce Co., Inc.
1880 Tolliver Avenue
Memphis, TN 38106
Ship to: same, dock 2   FOB shipping point
Description
Qty
Unit
Price
Amount
320
ctn
14.50
4,640.00
Tomato, Roma, 25 lb ctn, XL
210
ctn
17.75
3,727.50
Pepper, green bell, 1-1/9 bu, XL
200
ctn
14.25
2,850.00
Cucumber, 1-1/9 bu, super select
Total due
$11,217.50
The perishable agricultural commodities listed on this invoice are sold subject to the statutory trust authorized by section 5(c) of the Perishable Agricultural
Commodities Act, 1930 (7 U.S.C. 499e(c)). The seller of these commodities retains a trust claim over these commodities, all inventories of food or other
products derived from these commodities, and any receivables or proceeds from the sale of these commodities until full payment is received.
Remit to PO Box 4417, Nogales, AZ 85628 or ACH per enrollment.
MATCHED TO PO / RECEIVER
06/12/26   SG / JH
KEYED
06/12/26  LD

--- page 25 of 63 ---
Wolf Chase Truck Leasing Inc.
7700 Transfer Station Drive, Bartlett, TN 38133
901-555-0122
INVOICE
Invoice no.
L-0626
Date
06/01/26
Terms
Due 6/24
Bill to
Nonconnah Produce Co., Inc.
1880 Tolliver Avenue
Memphis, TN 38106
Description
Qty
Unit
Price
Amount
4
unit
2,162.50
8,650.00
Full-service lease, 24 ft reefer box, units 411-414
Total due
$8,650.00
Master lease 1187. Thank you for your business.
KEYED
06/12/26  LD

--- page 26 of 63 ---
Precision Scale & Balance
2755 Brooks Spur Road, Memphis, TN 38132
901-555-0145
INVOICE
Invoice no.
20618
Date
06/01/26
Customer PO
26-1178
Terms
Net 30
Bill to
Nonconnah Produce Co., Inc.
1880 Tolliver Avenue
Memphis, TN 38106
Description
Qty
Unit
Price
Amount
8
ea
80.00
640.00
Quarterly calibration, floor and bench scales
Total due
$640.00
Certificates are with the units.
MATCHED TO PO / RECEIVER
06/12/26   SG
KEYED
06/12/26  LD

--- page 27 of 63 ---
IMPERIAL ROW LETTUCE CO.
1515 ABBOTT SPUR, SUITE C
SALINAS, CA 93901
PH 831-555-0120
INVOICE
INV NO
66120
DATE
06/02/2026
CUST PO
26-1196
TERMS
PACA terms
PACA license
19890102
BILL TO
Nonconnah Produce Co., Inc.
1880 Tolliver Avenue
Memphis, TN 38106
Ship to: same, dock 2   FOB shipping point
Description
Qty
Unit
Price
Amount
290
ctn
19.75
5,727.50
Lettuce, romaine, 24 ct
260
ctn
17.50
4,550.00
Lettuce, iceberg, 24 ct liner
Subtotal
10,277.50
Temperature recorder
28.50
Total due
$10,306.00
The perishable agricultural commodities listed on this invoice are sold subject to the statutory trust authorized by section
5(c) of the Perishable Agricultural Commodities Act, 1930 (7 U.S.C. 499e(c)). The seller of these commodities retains a trust
claim over these commodities, all inventories of food or other products derived from these commodities, and any receivables or
proceeds from the sale of these commodities until full payment is received.
MATCHED TO PO / RECEIVER
06/12/26   SG / JH
KEYED
06/12/26  LD

--- page 28 of 63 ---
LOOP LINE FIBER & VOICE
PO BOX 771204
MEMPHIS, TN 38177
PH 901-555-0106
INVOICE
INV NO
0617-3382
DATE
06/01/2026
TERMS
Due 6/22
BILL TO
Nonconnah Produce Co., Inc.
1880 Tolliver Avenue
Memphis, TN 38106
Description
Qty
Unit
Price
Amount
1
489.12
489.12
Fiber 500 Mbps and 12 voice lines, June
Total due
$489.12
Late fee $15 if received after due date.
KEYED
06/12/26  LD

--- page 29 of 63 ---
GU
Gateway Uniform & Linen
1401 Thomas Siding, Memphis, TN 38107  901-555-0173
Invoice
Invoice no.
G-77391
Date
June 2, 2026
Terms
Net 30
Bill to
Nonconnah Produce Co., Inc.
1880 Tolliver Avenue
Memphis, TN 38106
Description
Qty
Unit
Price
Amount
22
ea
6.75
148.50
Uniform rental, 22 employees, weekly
1
50.50
50.50
Dock mats and shop towels
Subtotal
199.00

… (the rest is in the original file)
```

## cash\_and\_receipts.xlsx

[Open the file](inputs/cash_and_receipts.xlsx) · Excel workbook, 8 KB

**Sheet: Balance**

| Operating account, First Loosahatchie Bank, acct ending 2081 |   |
|---|---|
| Bank balance, close of business Fri 6/12 | 127904 |
| Deposit made Fri 6/12 after cutoff, posts 6/15 | 1288.35 |
| Outstanding checks: see next tab |   |

**Sheet: Outstanding checks**

| Check | Date | Payee | Amount |
|---|---|---|---|
| 40871 | 2026-04-28 | Gateway Uniform &amp; Linen | 218.4 |
| 40902 | 2026-05-19 | Delta Guard Pest Control | 285 |
| 40911 | 2026-05-29 | Sunflower River Melons | 2744 |
| 40914 | 2026-06-03 | Summer Avenue Tire &amp; Alignment | 1107.38 |
| 40917 | 2026-06-09 | Loop Line Fiber &amp; Voice | 489.12 |
| 40918 | 2026-06-10 | Precision Scale &amp; Balance | 640 |
| 40919 | 2026-06-11 | Beacon Office Supply | 166.71 |
| 40920 | 2026-06-11 | Memphis Dock &amp; Door | 1905.5 |

**Sheet: Automatic debits**

| What | Amount | When | Notes |
|---|---|---|---|
| Payroll, biweekly, taxes included | 56412.4 | Payday Fri 6/19 | Paywell pulls the money two banking days before it lands in people's accounts. If payday is not a banking day it lands the banking day before. |
| Health premium, Volunteer Benefit Trust | 7215 | 2026-06-18 |   |
| Mid-South Power &amp; Water, May usage | 7846.33 | 2026-06-22 |   |
| Wolf Chase Truck Leasing, June | 8650 | 2026-06-24 | Units 411-414 |
| Term loan payment, First Loosahatchie | 3480 | 2026-06-25 |   |

**Sheet: Money coming in**

| Expected | Customer | Amount | Notes |
|---|---|---|---|
| 2026-06-15 | Mulberry Street Catering | 9418.6 | Check, in hand, going to the bank today |
| 2026-06-16 | Cooper-Vance Grill Group | 13206.2 | ACH, remittance received |
| 2026-06-17 | St. Columba Hospital Dining | 16752.1 | ACH, remittance received |
| 2026-06-17 | Midtown Commissary Kitchens | 8128.3 | ACH, regular, Wednesdays |
| 2026-06-18 | Tri-County School Nutrition Assn. | 40087.4 | ACH, remittance received, May part 1 |
| 2026-06-18 | Front Street Hospitality Group | 38940.2 | Past due since 5/21. Said 6/4, then 6/11, now says "for sure the 18th" |
| 2026-06-19 | Delta Crossing Markets | 31640.8 | ACH, pays every Friday |
| 2026-06-19 | Germantown Fresh Markets | 17385.2 | ACH, pays every Friday |
| 2026-06-19 | Harahan Hotel Group | 10112.9 | ACH, pays every Friday |
| 2026-06-22 | Mulberry Street Catering | 8964.35 | ACH from now on, first one scheduled |
| 2026-06-22 | Riverside Casino Dining | 13890 | ACH, remittance received |
| 2026-06-23 | Cooper-Vance Grill Group | 12715.6 | ACH, regular, Tuesdays |
| 2026-06-23 | Chester County Schools | 11240 | ACH, remittance received |
| 2026-06-24 | Tri-County School Nutrition Assn. | 59874.2 | ACH, remittance received, May part 2 |
| 2026-06-24 | Midtown Commissary Kitchens | 8306.55 | ACH, regular, Wednesdays |
| 2026-06-25 | St. Columba Hospital Dining | 17410.8 | ACH, regular, every other week plus special order |
| 2026-06-25 | Riverside Casino Dining | 17625 | ACH, remittance received |
| 2026-06-26 | Delta Crossing Markets | 19880.4 | ACH, pays every Friday |
| 2026-06-26 | Germantown Fresh Markets | 15902.6 | ACH, pays every Friday |

## email\_blue\_levee\_payments.eml

[Open the file](inputs/email_blue_levee_payments.eml) · email, 1 KB

```
From: Josiah Stewart <jstewart@blueleveetrucking.com>
To: Linda Daniels <linda@nonconnahproduce.com>
Date: Wed, 10 Jun 2026 14:20:09 -0500
Subject: Payments to Blue Levee

Linda,

We quit using Crestline at the end of May, they were eating us alive on
fees. Go ahead and send everything you have open with us straight to our
own account, same one at Chucalissa Community you had before March. That's
2291, 2307 and 2330.

I told them we were done. If anybody over there calls you just send them
to me.

Appreciate y'all,
Josiah Stewart
Blue Levee Trucking LLC
901-555-0103
```

## email\_plateau\_greens\_bank.eml

[Open the file](inputs/email_plateau_greens_bank.eml) · email, 1 KB

```
From: Linda Daniels <linda@nonconnahproduce.com>
To: Beatriz Smith <ar@plateaugreens-coop.com>
Date: Tue, 09 Jun 2026 09:12:44 -0500
Subject: RE: Updated banking for Plateau Greens

Hi Beatriz,

All set, I've put the new account on our vendor list and the next payments will go there.

Linda Daniels
Nonconnah Produce Co.

> From: Beatriz Smith <ar@plateaugreens-coop.com>
> Sent: Monday, June 8, 2026 4:51 PM
> To: Linda Daniels
> Subject: Updated banking for Plateau Greens
>
> Good afternoon Linda,
>
> We are moving our receivables to a new bank and our old account is
> being closed this week. Please use the account below for invoices 5512,
> 5530 and everything after.
>
> Bluestem Online Bank
> Routing 031176495
> Account 889104426731 (checking)
>
> Please let me know once it is updated and when we can expect the
> payment for 5512. I am in meetings most of this week so email is best.
>
> Beatriz Smith
> Accounts Receivable, Plateau Greens Cooperative
> 388 Old Mill Pike, Crossville, TN 38555
```

## email\_santa\_ynez\_berries.eml

[Open the file](inputs/email_santa_ynez_berries.eml) · email, 1 KB

```
From: Accounts Receivable <ar@syberryshippers.com>
To: Svetlana Garrett <svetlana@nonconnahproduce.com>
Date: Wed, 10 Jun 2026 11:38:52 -0700
Subject: RE: SI-107765 blueberries

Svetlana,

I passed your photos to our sales desk. We can't agree to the $2,304.00.
The berries shipped in good order and the recorder shows 33 to 35 degrees
the whole way. You unloaded the full 384 flats and no inspection was
called. We are showing SI-107765 at $18,432.00. If you have more on the
condition at arrival, send it and we will look at it.

Accounts Receivable
Santa Ynez Berry Shippers Inc.

> From: Svetlana Garrett
> Sent: Tuesday, June 9, 2026 2:40 PM
> Subject: SI-107765 blueberries
>
> Hi, 96 of the 384 flats of blues on today's load were soft, pictures
> attached. I'm taking 96 x $24.00 = $2,304.00 off this one. Strawberries
> were beautiful.
>
> Svetlana
```

## email\_valle\_dorado\_credit.eml

[Open the file](inputs/email_valle_dorado_credit.eml) · email, 1 KB

```
From: Accounts Receivable <ar@valledoradogrowers.com>
To: Svetlana Garrett <svetlana@nonconnahproduce.com>
Date: Mon, 08 Jun 2026 10:05:31 -0700
Subject: RE: zucchini on VD-20902

Svetlana,

Thanks for the pictures. We agree to a credit for the 75 cartons of
zucchini on VD-20902 at $15.20, $1,140.00. Please take it when you pay the
invoice. We won't be issuing a separate credit memo.

Also, 20871 and 20902 are both still open on our side. Can you tell us
when to look for them?

Accounts Receivable
Valle Dorado Growers LLC

> From: Svetlana Garrett
> Sent: Friday, June 5, 2026 1:17 PM
> Subject: zucchini on VD-20902
>
> Hey, 75 of the 240 zucchini came in scuffed and bruised, see attached.
> Can you help us on those?
```

## open\_bills\_register.xlsx

[Open the file](inputs/open_bills_register.xlsx) · Excel workbook, 10 KB

**Sheet: Open bills**

| Nonconnah Produce Co.  Open bills register |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Printed 6/12/2026 4:48 PM   Due date = bill date + vendor terms |   |   |   |   |   |   |   |   |   |   |   |
| Reg no. | Vendor no. | Vendor | Bill no. | Bill date | Terms | Due date | Amount | PO | Checked | Keyed | Remarks |
| 6120 | BEASOF | Beacon Office Supply | BO-11873 | 2026-06-04 | N30 | 2026-07-04 | 213.76 | 26-1204 | SG 6/12 | LD 6/12 |   |
| 6121 | BIGCRK | Big Creek Refrigeration Service | 0619 | 2026-05-26 | N30 | 2026-06-25 | 4390 | 26-1152 | SG 6/12 | LD 6/12 |   |
| 6122 | BIGCRK | Big Creek Refrigeration Service | 0624 | 2026-05-28 | N30 | 2026-06-27 | 1273.1 | 26-1161 | SG 6/12 | LD 6/12 |   |
| 6123 | BLULEV | Blue Levee Trucking LLC | BL-2291 | 2026-05-26 | N30 | 2026-06-25 | 3850 | 26-1129 | SG 6/12 | LD 6/12 | New bank on vendor list |
| 6124 | BLULEV | Blue Levee Trucking LLC | BL-2307 | 2026-05-27 | N30 | 2026-06-26 | 3640 | 26-1141 | SG 6/12 | LD 6/12 | New bank on vendor list |
| 6125 | BLULEV | Blue Levee Trucking LLC | BL-2330 | 2026-06-05 | N30 | 2026-07-05 | 3900 | 26-1192 | SG 6/12 | LD 6/12 | New bank on vendor list |
| 6126 | COTROW | Cotton Row Carriers Inc. | CR-1188 | 2026-05-26 | N30 | 2026-06-25 | 4150 | 26-1150 | SG 6/12 | LD 6/12 |   |
| 6127 | COYWAS | Coy Creek Waste Haulers | C-5518 | 2026-05-26 | N30 | 2026-06-25 | 1375 |   | SG 6/12 | LD 6/12 |   |
| 6128 | DELPES | Delta Guard Pest Control | 33071 | 2026-05-21 | N30 | 2026-06-20 | 285 |   | SG 6/12 | LD 6/12 |   |
| 6129 | GATUNI | Gateway Uniform &amp; Linen | G-77102 | 2026-05-19 | N30 | 2026-06-18 | 218.4 |   | SG 6/12 | LD 6/12 |   |
| 6130 | GATUNI | Gateway Uniform &amp; Linen | G-77240 | 2026-05-26 | N30 | 2026-06-25 | 218.4 |   | SG 6/12 | LD 6/12 |   |
| 6131 | GATUNI | Gateway Uniform &amp; Linen | G-77391 | 2026-06-02 | N30 | 2026-07-02 | 218.4 |   | SG 6/12 | LD 6/12 |   |
| 6132 | GATUNI | Gateway Uniform &amp; Linen | G-77528 | 2026-06-09 | N30 | 2026-07-09 | 218.4 |   | SG 6/12 | LD 6/12 |   |
| 6133 | HATCHB | Hatchie Bottom Farms | 903 | 2026-06-03 | N14 | 2026-06-17 | 4872 | 26-1198 | SG 6/12 | LD 6/12 |   |
| 6134 | HATCHB | Hatchie Bottom Farms | 917 | 2026-06-10 | N14 | 2026-06-24 | 4519.2 | 26-1228 | SG 6/12 | LD 6/12 |   |
| 6135 | IMPROW | Imperial Row Lettuce Co. | 66120 | 2026-06-02 | N21 | 2026-06-23 | 10306 | 26-1196 | SG 6/12 | LD 6/12 |   |
| 6136 | IMPROW | Imperial Row Lettuce Co. | 66195 | 2026-06-07 | N21 | 2026-06-28 | 11076 | 26-1220 | SG 6/12 | LD 6/12 |   |
| 6137 | IMPROW | Imperial Row Lettuce Co. | 66248 | 2026-06-10 | N21 | 2026-07-01 | 10348.5 | 26-1237 | SG 6/12 | LD 6/12 |   |
| 6138 | KEMSAN | Kemway Sanitation Supply | K-90412 | 2026-05-25 | N30 | 2026-06-24 | 1943.89 | 26-1148 | SG 6/12 | LD 6/12 |   |
| 6139 | LAMPAL | Lamar Corridor Pallet LLC | 5561 | 2026-06-01 | N15 | 2026-06-16 | 3780 | 26-1189 | SG 6/12 | LD 6/12 |   |
| 6140 | LOOPFI | Loop Line Fiber &amp; Voice | 0617-3382 | 2026-06-01 | DUE | 2026-06-22 | 489.12 |   | SG 6/12 | LD 6/12 |   |
| 6141 | MAGFLD | Magnolia Field Flowers LLC | MF2210 | 2026-06-04 | N14 | 2026-06-18 | 2964 | 26-1202 | SG 6/12 | LD 6/12 |   |
| 6142 | MIDLAB | Mid-River Food Labs Inc. | MR-6618 | 2026-05-27 | N30 | 2026-06-26 | 1120 | 26-1156 | SG 6/12 | LD 6/12 |   |
| 6143 | MSPOWR | Mid-South Power &amp; Water | 4400-8812-06 | 2026-06-04 | DUE | 2026-06-22 | 7846.33 |   | SG 6/12 | LD 6/12 |   |
| 6144 | OVERTN | Overton Mutual Insurance Co. | OM-77140-06 | 2026-05-18 | DUE | 2026-06-03 | 9412 |   | SG 6/12 | LD 6/12 | Notice behind the bill |
| 6145 | OZARKR | Ozark Ridge Orchards LP | OR-3107 | 2026-06-01 | N30 | 2026-07-01 | 8930 | 26-1185 | SG 6/12 | LD 6/12 | Net 30 now, new agreement |
| 6146 | OZARKR | Ozark Ridge Orchards LP | OR-3121 | 2026-06-09 | N30 | 2026-07-09 | 9300 | 26-1213 | SG 6/12 | LD 6/12 | Net 30 now, new agreement |
| 6147 | OZARKR | Ozark Ridge Orchards LP | OR-3134 | 2026-06-11 | N30 | 2026-07-11 | 8280 | 26-1230 | SG 6/12 | LD 6/12 | Net 30 now, new agreement |
| 6148 | PLATGR | Plateau Greens Cooperative | 5512 | 2026-06-02 | N21 | 2026-06-23 | 3212.5 | 26-1195 | SG 6/12 | LD 6/12 | New bank on vendor list |
| 6149 | PLATGR | Plateau Greens Cooperative | 5530 | 2026-06-07 | N21 | 2026-06-28 | 2860 | 26-1214 | SG 6/12 | LD 6/12 | New bank on vendor list |
| 6150 | PLATGR | Plateau Greens Cooperative | 5547 | 2026-06-11 | N21 | 2026-07-02 | 3082.5 | 26-1234 | SG 6/12 | LD 6/12 | New bank on vendor list |
| 6151 | PRESCA | Precision Scale &amp; Balance | 20618 | 2026-06-01 | N30 | 2026-07-01 | 640 | 26-1178 | SG 6/12 | LD 6/12 |   |
| 6152 | RALSTF | Raleigh Ready Staffing Inc. | RR-40817 | 2026-06-08 | N7 | 2026-06-15 | 5815.04 |   | SG 6/12 | LD 6/12 |   |
| 6153 | RIOCON | Rio Concho Onion Co. | 44107 | 2026-05-06 | N21 | 2026-05-27 | 9464 | 26-1098 | SG 6/12 | LD 6/12 |   |
| 6154 | RIOCON | Rio Concho Onion Co. | 44672 | 2026-05-20 | N21 | 2026-06-10 | 9900 | 26-1141 | SG 6/12 | LD 6/12 |   |
| 6155 | RIOCON | Rio Concho Onion Co. | 45023 | 2026-06-03 | N21 | 2026-06-24 | 9425 | 26-1201 | SG 6/12 | LD 6/12 |   |
| 6156 | RIVBND | River Bend Container Co. | RB-29984 | 2026-05-20 | 2/10N30 | 2026-06-19 | 6420 | 26-1132 | SG 6/12 | LD 6/12 | JM called 6/10, 6/12 |
| 6157 | RIVBND | River Bend Container Co. | RB-30155 | 2026-06-08 | 2/10N30 | 2026-07-08 | 15100 | 26-1199 | SG 6/12 | LD 6/12 |   |
| 6158 | RIVBND | River Bend Container Co. | RB-30188 | 2026-06-12 | 2/10N30 | 2026-07-12 | 11400 | 26-1222 | SG 6/12 | LD 6/12 |   |
| 6159 | SYBERR | Santa Ynez Berry Shippers Inc. | SI-107718 | 2026-06-01 | N21 | 2026-06-22 | 14288 | 26-1192 | SG 6/12 | LD 6/12 |   |
| 6160 | SYBERR | Santa Ynez Berry Shippers Inc. | SI-107765 | 2026-06-06 | N21 | 2026-06-27 | 18432 | 26-1218 | SG 6/12 | LD 6/12 | HOLD - quality, per SG |
| 6161 | SYBERR | Santa Ynez Berry Shippers Inc. | SI-107803 | 2026-06-09 | N21 | 2026-06-30 | 13320 | 26-1231 | SG 6/12 | LD 6/12 |   |
| 6162 | SHIMUS | Shiloh Mushroom Farm LLC | 0652 | 2026-06-05 | N21 | 2026-06-26 | 1845 | 26-1205 | SG 6/12 | LD 6/12 |   |
| 6163 | SHIMUS | Shiloh Mushroom Farm LLC | 0659 | 2026-06-08 | N21 | 2026-06-29 | 1661 | 26-1216 | SG 6/12 | LD 6/12 |   |
| 6164 | SHIMUS | Shiloh Mushroom Farm LLC | 0667 | 2026-06-12 | N21 | 2026-07-03 | 1870 | 26-1235 | SG 6/12 | LD 6/12 |   |
| 6165 | SOPOLY | Southaven Poly &amp; Film Inc. | 7690 | 2026-05-27 | 1/10N30 | 2026-06-26 | 10480 | 26-1158 | SG 6/12 | LD 6/12 |   |
| 6166 | SOPOLY | Southaven Poly &amp; Film Inc. | 7741 | 2026-06-10 | 1/10N30 | 2026-07-10 | 8700 | 26-1221 | SG 6/12 | LD 6/12 |   |
| 6167 | SUMTIR | Summer Avenue Tire &amp; Alignment | 118204 | 2026-06-03 | N30 | 2026-07-03 | 2214.75 | 26-1194 | SG 6/12 | LD 6/12 |   |
| 6168 | TALLSP | Tallahatchie Sweet Potato Co. | TS-1190 | 2026-05-26 | N21 | 2026-06-16 | 7560 | 26-1159 | SG 6/12 | LD 6/12 |   |
| 6169 | TALLSP | Tallahatchie Sweet Potato Co. | TS-1204 | 2026-06-02 | N21 | 2026-06-23 | 10585 | 26-1190 | SG 6/12 | LD 6/12 |   |
| 6170 | TALLSP | Tallahatchie Sweet Potato Co. | TS-1219 | 2026-06-10 | N21 | 2026-07-01 | 7847.5 | 26-1226 | SG 6/12 | LD 6/12 |   |
| 6171 | TRIFUE | Tri-State Fleet Fuel | F-260610 | 2026-06-10 | N7 | 2026-06-17 | 6874 |   | SG 6/12 | LD 6/12 |   |
| 6172 | VALDOR | Valle Dorado Growers LLC | VD-20871 | 2026-05-31 | N21 | 2026-06-21 | 11217.5 | 26-1187 | SG 6/12 | LD 6/12 |   |
| 6173 | VALDOR | Valle Dorado Growers LLC | VD-20902 | 2026-06-03 | N21 | 2026-06-24 | 9853 | 26-1203 | SG 6/12 | LD 6/12 | See SG note on bill |
| 6174 | VALDOR | Valle Dorado Growers LLC | VD-20944 | 2026-06-07 | N21 | 2026-06-28 | 12375 | 26-1219 | SG 6/12 | LD 6/12 |   |
| 6175 | VALDOR | Valle Dorado Growers LLC | VD-20981 | 2026-06-11 | N21 | 2026-07-02 | 10975 | 26-1236 | SG 6/12 | LD 6/12 |   |
| 6176 | WOLFLE | Wolf Chase Truck Leasing Inc. | L-0626 | 2026-06-01 | DUE | 2026-06-24 | 8650 |   | SG 6/12 | LD 6/12 |   |

… (3 more rows in the original file)

## paying\_bills\_procedure.docx

[Open the file](inputs/paying_bills_procedure.docx) · Word document, 37 KB

Nonconnah Produce Co. Douglas Turner, controller. Last changed February 20, 2026

##### Who signs

- Up to \$10,000 to one payee in one day: Theresa or Douglas.

- More than \$10,000 to one payee in one day, by any method: Theresa and Douglas, both. Add up everything going to that payee that day. Do not split a payment to get under the limit.

- Any draw on the line of credit: both. A paydown: either one.

- Signers can approve ahead for a later date, within what the bank allows. Checks may be signed ahead and held in the safe until the day they are mailed.

##### Cash

- Plan on our own balance, not the bank's. A check counts against cash on the day we mail it. An ACH or wire counts on the day it settles.

- Customer money counts on the day it settles in our account.

##### Dates

- A bill is paid on the day an ACH or wire settles, or the day a check goes in the mail.

- If a due date falls on a day the bank is closed, pay the banking day before.

- If we cannot pay someone on time, we say so before the due date if we can, and give a date.

- The register works out due dates from the bill date and the terms code on the vendor list. The code for new produce vendors was set to N21 when we changed software in 2024.

##### How we pay

- ACH for anyone enrolled. Checks for everyone else. Wires cost \$30 and are for emergencies.

- Some bills are drafted from our account. They stay in the register until the draft posts.

##### Vendor changes

- A change to a vendor's bank details is confirmed by calling the number we already had for them. Note the date and who you talked to on the vendor list.

- Any terms we have agreed in writing with a vendor are in the vendor folder. If it is not there, there isn't one.

##### Credits and discounts

- Take a credit once we have it from the vendor in writing, against the bill it belongs to.

- Work out early pay discounts from the vendor's own wording on the bill.

##### W-9s

- We need one from anyone we might send a 1099. Linda keeps the file.

## receiving\_log.csv

[Open the file](inputs/receiving_log.csv) · CSV table, 15 KB

| PO | Supplier | Order date | Item | Qty ordered | Qty received | Unit | Accepted | Time | Pulp temp F | Dock | By | Remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 26-1040 | Rio Concho Onion Co. | 04/20/2026 | Onions, yellow, jumbo, 50 lb sack | 490 | 490 | sk | 04/24/2026 | 5:43 AM | 55 | 2 | JH |   |
| 26-1042 | Valle Dorado Growers LLC | 04/21/2026 | Tomato, Roma, 25 lb ctn, XL | 320 | 320 | ctn | 04/24/2026 | 8:27 AM | 34 | 2 | temp/JH |   |
| 26-1042 | Valle Dorado Growers LLC | 04/21/2026 | Pepper, green bell, 1-1/9 bu, XL | 220 | 220 | ctn | 04/24/2026 | 8:27 AM | 38 | 2 | temp/JH |   |
| 26-1042 | Valle Dorado Growers LLC | 04/21/2026 | Cucumber, 1-1/9 bu, super select | 160 | 160 | ctn | 04/24/2026 | 8:27 AM | 42 | 2 | temp/JH |   |
| 26-1046 | Yazoo Cold Pack Foods Inc. | 04/21/2026 | IQF broccoli florets, 12 x 2 lb | 140 | 140 | cs | 04/28/2026 | 6:32 AM | 2 | 1 | JH |   |
| 26-1046 | Yazoo Cold Pack Foods Inc. | 04/21/2026 | IQF blueberries, 30 lb bulk | 110 | 110 | cs | 04/28/2026 | 6:32 AM | -3 | 1 | JH |   |
| 26-1046 | Yazoo Cold Pack Foods Inc. | 04/21/2026 | IQF cut okra, 12 x 2 lb | 70 | 70 | cs | 04/28/2026 | 6:32 AM | -4 | 1 | JH |   |
| 26-1048 | Plateau Greens Cooperative | 04/27/2026 | Collards, 24 bunch | 100 | 100 | ctn | 04/28/2026 | 9:48 AM | 43 | 2 | JH |   |
| 26-1048 | Plateau Greens Cooperative | 04/27/2026 | Kale, green curly, 24 bunch | 80 | 80 | ctn | 04/28/2026 | 9:48 AM | 39 | 2 | JH |   |
| 26-1053 | Imperial Row Lettuce Co. | 04/23/2026 | Lettuce, romaine, 24 ct | 270 | 270 | ctn | 04/28/2026 | 11:01 AM | 38 | 1 | JH |   |
| 26-1053 | Imperial Row Lettuce Co. | 04/23/2026 | Lettuce, iceberg, 24 ct liner | 200 | 200 | ctn | 04/28/2026 | 11:01 AM | 37 | 1 | JH |   |
| 26-1045 | River Bend Container Co. | 04/20/2026 | Wax-alternative produce carton, 1-1/9 bu, printed | 2620 | 2620 | ea | 04/29/2026 | 4:15 AM |   | 1 | JH |   |
| 26-1051 | Santa Ynez Berry Shippers Inc. | 04/24/2026 | Strawberries, 8 x 1 lb clam | 730 | 730 | flat | 04/29/2026 | 11:52 AM | 36 | 1 | JH |   |
| 26-1055 | Tallahatchie Sweet Potato Co. | 04/27/2026 | Sweet potatoes, US No. 1, 40 lb ctn | 400 | 398 | ctn | 04/29/2026 | 11:35 AM | 59 | 2 | JH |   |
| 26-1060 | Hatchie Bottom Farms | 04/27/2026 | Shell eggs, large, grade A, loose, 15 dz case | 140 | 140 | cs | 04/29/2026 | 10:13 AM | 40 | 2 | JH |   |
| 26-1050 | Shiloh Mushroom Farm LLC | 04/28/2026 | Mushrooms, white button, 10 lb | 70 | 68 | ctn | 04/30/2026 | 9:28 AM | 37 | 3 | JH |   |
| 26-1050 | Shiloh Mushroom Farm LLC | 04/28/2026 | Mushrooms, portabella, 5 lb | 50 | 50 | ctn | 04/30/2026 | 9:28 AM | 37 | 3 | JH |   |
| 26-1061 | Valle Dorado Growers LLC | 04/27/2026 | Tomato, Roma, 25 lb ctn, XL | 320 | 318 | ctn | 04/30/2026 | 5:21 AM | 43 | 1 | JH |   |
| 26-1061 | Valle Dorado Growers LLC | 04/27/2026 | Pepper, green bell, 1-1/9 bu, XL | 160 | 160 | ctn | 04/30/2026 | 5:21 AM | 37 | 1 | JH |   |
| 26-1061 | Valle Dorado Growers LLC | 04/27/2026 | Cucumber, 1-1/9 bu, super select | 140 | 140 | ctn | 04/30/2026 | 5:21 AM | 34 | 1 | JH |   |
| 26-1070 | Southaven Poly &amp; Film Inc. | 04/29/2026 | Clamshell, PET, 16 oz, 300/cs | 170 | 168 | cs | 05/04/2026 | 5:45 AM |   | 1 | JH |   |
| 26-1070 | Southaven Poly &amp; Film Inc. | 04/29/2026 | Lidding film, anti-fog, 14 in roll | 80 | 80 | roll | 05/04/2026 | 5:45 AM |   | 1 | JH |   |
| 26-1077 | Imperial Row Lettuce Co. | 04/30/2026 | Lettuce, romaine, 24 ct | 240 | 238 | ctn | 05/05/2026 | 5:57 AM | 35 | 1 | JH |   |
| 26-1077 | Imperial Row Lettuce Co. | 04/30/2026 | Lettuce, iceberg, 24 ct liner | 210 | 210 | ctn | 05/05/2026 | 5:57 AM | 42 | 1 | JH |   |
| 26-1079 | Plateau Greens Cooperative | 05/04/2026 | Collards, 24 bunch | 130 | 130 | ctn | 05/05/2026 | 7:17 AM | 42 | 3 | JH |   |
| 26-1079 | Plateau Greens Cooperative | 05/04/2026 | Kale, green curly, 24 bunch | 110 | 108 | ctn | 05/05/2026 | 7:17 AM | 36 | 3 | JH |   |
| 26-1083 | Santa Ynez Berry Shippers Inc. | 05/01/2026 | Strawberries, 8 x 1 lb clam | 550 | 550 | flat | 05/06/2026 | 11:15 AM | 37 | 3 | temp/JH |   |
| 26-1082 | Magnolia Field Flowers LLC | 05/04/2026 | Mixed cut-flower bouquet, sleeved, 12 stem | 400 | 400 | ea | 05/07/2026 | 5:06 AM | 40 | 3 | JH |   |
| 26-1087 | Valle Dorado Growers LLC | 05/04/2026 | Tomato, Roma, 25 lb ctn, XL | 260 | 258 | ctn | 05/07/2026 | 10:29 AM | 34 | 1 | JH |   |
| 26-1087 | Valle Dorado Growers LLC | 05/04/2026 | Pepper, green bell, 1-1/9 bu, XL | 200 | 198 | ctn | 05/07/2026 | 10:29 AM | 40 | 1 | JH |   |
| 26-1087 | Valle Dorado Growers LLC | 05/04/2026 | Cucumber, 1-1/9 bu, super select | 160 | 158 | ctn | 05/07/2026 | 10:29 AM | 39 | 1 | JH |   |
| 26-1089 | Shiloh Mushroom Farm LLC | 05/06/2026 | Mushrooms, white button, 10 lb | 50 | 50 | ctn | 05/08/2026 | 5:15 AM | 42 | 2 | JH |   |
| 26-1089 | Shiloh Mushroom Farm LLC | 05/06/2026 | Mushrooms, portabella, 5 lb | 40 | 40 | ctn | 05/08/2026 | 5:15 AM | 41 | 2 | JH |   |
| 26-1098 | Rio Concho Onion Co. | 05/04/2026 | Onions, yellow, jumbo, 50 lb sack | 560 | 560 | sk | 05/08/2026 | 6:27 AM | 58 | 2 | JH |   |
| 26-1085 | Yazoo Cold Pack Foods Inc. | 05/04/2026 | IQF broccoli florets, 12 x 2 lb | 130 | 130 | cs | 05/11/2026 | 7:55 AM | 2 | 1 | temp/JH |   |
| 26-1085 | Yazoo Cold Pack Foods Inc. | 05/04/2026 | IQF blueberries, 30 lb bulk | 110 | 110 | cs | 05/11/2026 | 7:55 AM | -5 | 1 | temp/JH |   |
| 26-1085 | Yazoo Cold Pack Foods Inc. | 05/04/2026 | IQF cut okra, 12 x 2 lb | 90 | 90 | cs | 05/11/2026 | 7:55 AM | -6 | 1 | temp/JH |   |
| 26-1106 | Plateau Greens Cooperative | 05/11/2026 | Collards, 24 bunch | 100 | 100 | ctn | 05/12/2026 | 4:05 AM | 40 | 2 | JH |   |
| 26-1106 | Plateau Greens Cooperative | 05/11/2026 | Kale, green curly, 24 bunch | 80 | 80 | ctn | 05/12/2026 | 4:05 AM | 41 | 2 | JH |   |
| 26-1096 | Hatchie Bottom Farms | 05/11/2026 | Shell eggs, large, grade A, loose, 15 dz case | 110 | 110 | cs | 05/13/2026 | 11:13 AM | 36 | 3 | JH |   |
| 26-1099 | Tallahatchie Sweet Potato Co. | 05/08/2026 | Sweet potatoes, US No. 1, 40 lb ctn | 370 | 368 | ctn | 05/13/2026 | 10:00 AM | 58 | 3 | JH |   |
| 26-1108 | Imperial Row Lettuce Co. | 05/08/2026 | Lettuce, romaine, 24 ct | 310 | 310 | ctn | 05/13/2026 | 8:27 AM | 37 | 3 | JH |   |
| 26-1108 | Imperial Row Lettuce Co. | 05/08/2026 | Lettuce, iceberg, 24 ct liner | 210 | 210 | ctn | 05/13/2026 | 8:27 AM | 38 | 3 | JH |   |
| 26-1110 | Santa Ynez Berry Shippers Inc. | 05/08/2026 | Strawberries, 8 x 1 lb clam | 800 | 800 | flat | 05/13/2026 | 7:03 AM | 34 | 1 | JH |   |
| 26-1109 | Valle Dorado Growers LLC | 05/11/2026 | Tomato, Roma, 25 lb ctn, XL | 280 | 280 | ctn | 05/14/2026 | 4:37 AM | 34 | 3 | JH |   |
| 26-1109 | Valle Dorado Growers LLC | 05/11/2026 | Pepper, green bell, 1-1/9 bu, XL | 200 | 200 | ctn | 05/14/2026 | 4:37 AM | 42 | 3 | JH |   |
| 26-1109 | Valle Dorado Growers LLC | 05/11/2026 | Cucumber, 1-1/9 bu, super select | 210 | 210 | ctn | 05/14/2026 | 4:37 AM | 35 | 3 | JH |   |
| 26-1115 | Shiloh Mushroom Farm LLC | 05/13/2026 | Mushrooms, white button, 10 lb | 50 | 50 | ctn | 05/15/2026 | 6:04 AM | 40 | 1 | JH |   |
| 26-1115 | Shiloh Mushroom Farm LLC | 05/13/2026 | Mushrooms, portabella, 5 lb | 40 | 38 | ctn | 05/15/2026 | 6:04 AM | 35 | 1 | JH |   |
| 26-1137 | Plateau Greens Cooperative | 05/18/2026 | Collards, 24 bunch | 140 | 138 | ctn | 05/19/2026 | 7:37 AM | 40 | 1 | JH |   |
| 26-1137 | Plateau Greens Cooperative | 05/18/2026 | Kale, green curly, 24 bunch | 120 | 120 | ctn | 05/19/2026 | 7:37 AM | 44 | 1 | JH |   |
| 26-1132 | River Bend Container Co. | 05/12/2026 | Wax-alternative produce carton, 1-1/9 bu, printed | 3000 | 3000 | ea | 05/20/2026 | 9:59 AM |   | 2 | JH |   |
| 26-1136 | Santa Ynez Berry Shippers Inc. | 05/15/2026 | Strawberries, 8 x 1 lb clam | 820 | 820 | flat | 05/20/2026 | 9:15 AM | 36 | 2 | temp/JH |   |
| 26-1143 | Hatchie Bottom Farms | 05/18/2026 | Shell eggs, large, grade A, loose, 15 dz case | 120 | 120 | cs | 05/20/2026 | 8:29 AM | 34 | 2 | JH |   |
| 26-1129 | Valle Dorado Growers LLC | 05/18/2026 | Tomato, Roma, 25 lb ctn, XL | 320 | 320 | ctn | 05/21/2026 | 11:39 AM | 42 | 1 | JH |   |
| 26-1129 | Valle Dorado Growers LLC | 05/18/2026 | Pepper, green bell, 1-1/9 bu, XL | 170 | 170 | ctn | 05/21/2026 | 11:39 AM | 37 | 1 | JH |   |
| 26-1129 | Valle Dorado Growers LLC | 05/18/2026 | Cucumber, 1-1/9 bu, super select | 230 | 230 | ctn | 05/21/2026 | 11:39 AM | 42 | 1 | JH |   |
| 26-1139 | Magnolia Field Flowers LLC | 05/18/2026 | Mixed cut-flower bouquet, sleeved, 12 stem | 370 | 370 | ea | 05/21/2026 | 8:08 AM | 37 | 2 | JH |   |
| 26-1150 | Imperial Row Lettuce Co. | 05/16/2026 | Lettuce, romaine, 24 ct | 310 | 310 | ctn | 05/21/2026 | 9:18 AM | 42 | 2 | temp/JH |   |

… (67 more rows in the original file)

## vendor\_folder\_scans.pdf

[Open the file](inputs/vendor_folder_scans.pdf) · PDF, 124 KB

```
--- page 1 of 30 ---
Vendor folder, scanned 6/12/26
Payment paperwork for active vendors. LD
A. Signed terms agreements (3): Ozark Ridge, Rio Concho, Tallahatchie. These are the only ones we have.
B. ACH enrollment forms, one per vendor paid by ACH, as first signed
C. Freight: assignment notices and letters (Blue Levee, Cotton Row)
D. W-9 follow-up: Big Creek

--- page 2 of 30 ---
Payment Terms Agreement
Between Ozark Ridge Orchards LP, PO Box 219, Clarksville, AR 72830 ("Seller") and Nonconnah Produce
Co., Inc., 1880 Tolliver Avenue, Memphis, TN 38106 ("Buyer").
1. Payment terms. Buyer will pay for produce bought from Seller within 30 days from the day the produce is
accepted at Buyer's dock.
2. This agreement covers orders placed on or after the date it is signed by both parties. Nothing here changes
the terms of any earlier order.
3. Seller keeps its trust rights to the extent the law allows.
4. Either party may end this agreement for future orders with 15 days written notice.
Ozark Ridge Orchards LP
Sales manager
Date:  June 8, 2026
Nonconnah Produce Co., Inc.
Theresa Singh, President
Date:  June 8, 2026

--- page 3 of 30 ---
Agreement on Terms of Sale
Between Rio Concho Onion Co., PO Box 1180, San Angelo, TX 76902 ("Seller") and Nonconnah Produce
Co., Inc., 1880 Tolliver Avenue, Memphis, TN 38106 ("Buyer").
Buyer and Seller agree, for all onion orders placed after the date below, that payment is due forty-five (45)
days from the day each load is accepted by Buyer.
Seller has been told and understands that agreeing to more than thirty (30) days affects its eligibility for trust
protection.
This agreement continues until either side cancels it in writing. Cancellation does not affect loads already
ordered.
Rio Concho Onion Co.
Sales manager
Date:  February 3, 2026
Nonconnah Produce Co., Inc.
Theresa Singh, President
Date:  February 3, 2026

--- page 4 of 30 ---
Written Agreement: Time of Payment
Between Tallahatchie Sweet Potato Co., 4420 Highway 8 West, Vardaman, MS 38878 ("Seller") and
Nonconnah Produce Co., Inc., 1880 Tolliver Avenue, Memphis, TN 38106 ("Buyer").
For sweet potato orders placed on or after the date of signing, Buyer shall pay Seller in full within 21 days
after the date of acceptance of each shipment.
Both parties will keep a copy of this agreement with their records of the transactions it covers.
Prices and grades are set order by order.
Tallahatchie Sweet Potato Co.
Sales manager
Date:  January 12, 2026
Nonconnah Produce Co., Inc.
Theresa Singh, President
Date:  January 12, 2026

--- page 5 of 30 ---
Nonconnah Produce Co.
Vendor ACH enrollment
Vendor no.
BLULEV
Legal name
Blue Levee Trucking LLC
Address
1090 Riverport Loop, Memphis, TN 38109
Accounts receivable phone
901-555-0103
Remittance email
jstewart@blueleveetrucking.com
Bank
Chucalissa Community Bank
Routing number (9 digits)
084005636
Account number
7755120938
Account type
Checking
We authorize Nonconnah Produce Co., Inc. to send payments to the account above. This stays in force until we cancel it in
writing. A voided check or bank letter is attached.
Authorized signer
Date  4/19/2024
Blue Levee Trucking LLC
Memphis, TN 38109
Chucalissa Community Bank
|:084005636|:   7755120938||'  2512
VOID

--- page 6 of 30 ---
Nonconnah Produce Co.
Vendor ACH enrollment
Vendor no.
COYWAS
Legal name
Coy Creek Waste Haulers
Address
6100 Holmes Landing Road, Memphis, TN 38118
Accounts receivable phone
901-555-0192
Remittance email
ar@coycreekwaste.com
Bank
Chucalissa Community Bank
Routing number (9 digits)
084 008 455
Account number
4402017
Account type
Checking
We authorize Nonconnah Produce Co., Inc. to send payments to the account above. This stays in force until we cancel it in
writing. A voided check or bank letter is attached.
Authorized signer
Date  3/12/2024
Coy Creek Waste Haulers
Memphis, TN 38118
Chucalissa Community Bank
|:084008455|:   4402017||'  3243
VOID

--- page 7 of 30 ---
Nonconnah Produce Co.
Vendor ACH enrollment
Vendor no.
HATCHB
Legal name
Hatchie Bottom Farms
Address
2905 Sunk Lake Road, Ripley, TN 38063
Accounts receivable phone
731-555-0148
Remittance email
hatchiebottomfarms@hatchiebottom.com
Bank
Forked Deer Bank & Trust
Routing number (9 digits)
084302818
Account number
30077152
Account type
Checking
We authorize Nonconnah Produce Co., Inc. to send payments to the account above. This stays in force until we cancel it in
writing. A voided check or bank letter is attached.
Authorized signer
Date  8/21/2024
Hatchie Bottom Farms
Ripley, TN 38063
Forked Deer Bank & Trust
|:084302818|:   30077152||'  3386
VOID

--- page 8 of 30 ---
Nonconnah Produce Co.
Vendor ACH enrollment
Vendor no.
IMPROW
Legal name
Imperial Row Lettuce Co.
Address
1515 Abbott Spur, Suite C, Salinas, CA 93901
Accounts receivable phone
831-555-0120
Remittance email
ar@imperialrowlettuce.com
Bank
Gabilan Growers Bank
Routing number (9 digits)
121148278
Account number
5508830146
Account type
Checking
We authorize Nonconnah Produce Co., Inc. to send payments to the account above. This stays in force until we cancel it in
writing. A voided check or bank letter is attached.
Authorized signer
Date  2/20/2022
Imperial Row Lettuce Co.
Salinas, CA 93901
Gabilan Growers Bank
|:121148278|:   5508830146||'  3306
VOID

--- page 9 of 30 ---
Nonconnah Produce Co.
Vendor ACH enrollment
Vendor no.
KEMSAN
Legal name
Kemway Sanitation Supply
Address
4040 Distriplex Cove, Memphis, TN 38118
Accounts receivable phone
901-555-0158
Remittance email
ar@kemwaysupply.com
Bank
First Frayser Bank
Routing number (9 digits)
084004585
Account number
7718203
Account type
Checking
We authorize Nonconnah Produce Co., Inc. to send payments to the account above. This stays in force until we cancel it in
writing. A voided check or bank letter is attached.
Authorized signer
Date  8/9/2024
Kemway Sanitation Supply
Memphis, TN 38118
First Frayser Bank
|:084004585|:   7718203||'  9313
VOID

--- page 10 of 30 ---
Nonconnah Produce Co.
Vendor ACH enrollment
Vendor no.
LAMPAL
Legal name
Lamar Corridor Pallet LLC
Address
4818 Shed Road, Memphis, TN 38118
Accounts receivable phone
901-555-0176
Remittance email
office@lamarcorridorpallet.com
Bank
Mound City Bank
Routing number (9 digits)
084007919
Account number
60218834
Account type
Checking
We authorize Nonconnah Produce Co., Inc. to send payments to the account above. This stays in force until we cancel it in
writing. A voided check or bank letter is attached.
Authorized signer
Date  4/7/2025
Lamar Corridor Pallet LLC
Memphis, TN 38118
Mound City Bank
|:084007919|:   60218834||'  8558
VOID

--- page 11 of 30 ---
Nonconnah Produce Co.
Vendor ACH enrollment
Vendor no.
MAGFLD
Legal name
Magnolia Field Flowers LLC
Address
618 Byhalia Creek Road, Byhalia, MS 38611
Accounts receivable phone
662-555-0137
Remittance email
orders@magnoliafieldflowers.com
Bank
Coldwater Community Bank
Routing number (9 digits)
084209335
Account number
118840067
Account type
Checking
We authorize Nonconnah Produce Co., Inc. to send payments to the account above. This stays in force until we cancel it in
writing. A voided check or bank letter is attached.
Authorized signer
Date  8/18/2024
Magnolia Field Flowers LLC
Byhalia, MS 38611
Coldwater Community Bank
|:084209335|:   118840067||'  3806
VOID

--- page 12 of 30 ---
Nonconnah Produce Co.
Vendor ACH enrollment
Vendor no.
MIDLAB
Legal name
Mid-River Food Labs Inc.
Address
920 Marshall Annex, Memphis, TN 38103
Accounts receivable phone
901-555-0181
Remittance email
invoices@midriverlabs.com
Bank
Mound City Bank
Routing number (9 digits)
084007223
Account number
3300192846
Account type
Checking
We authorize Nonconnah Produce Co., Inc. to send payments to the account above. This stays in force until we cancel it in
writing. A voided check or bank letter is attached.
Authorized signer
Date  8/13/2025
Mid-River Food Labs Inc.
Memphis, TN 38103
Mound City Bank
|:084007223|:   3300192846||'  9345
VOID

--- page 13 of 30 ---
Nonconnah Produce Co.
Vendor ACH enrollment
Vendor no.
OVERTN
Legal name
Overton Mutual Insurance Co.
Address
PO Box 11920, Nashville, TN 37222
Accounts receivable phone
615-555-0116
Remittance email
billing@overtonmutual.com
Bank
Harpeth National Bank
Routing number (9 digits)
064 102 779
Account number
1000338465
Account type
Checking
We authorize Nonconnah Produce Co., Inc. to send payments to the account above. This stays in force until we cancel it in
writing. A voided check or bank letter is attached.
Authorized signer
Date  3/8/2025
Overton Mutual Insurance Co.
Nashville, TN 37222
Harpeth National Bank
|:064102779|:   1000338465||'  7257
VOID

--- page 14 of 30 ---
Nonconnah Produce Co.
Vendor ACH enrollment
Vendor no.
OZARKR
Legal name
Ozark Ridge Orchards LP
Address
PO Box 219, Clarksville, AR 72830
Accounts receivable phone
479-555-0128
Remittance email
office@ozarkridgeorchards.com
Bank
Big Piney State Bank
Routing number (9 digits)
082908719
Account number
1150047716
Account type
Checking
We authorize Nonconnah Produce Co., Inc. to send payments to the account above. This stays in force until we cancel it in
writing. A voided check or bank letter is attached.
Authorized signer
Date  3/28/2024
Ozark Ridge Orchards LP
Clarksville, AR 72830
Big Piney State Bank
|:082908719|:   1150047716||'  4273
VOID

--- page 15 of 30 ---
Nonconnah Produce Co.
Vendor ACH enrollment
Vendor no.
PLATGR
Legal name
Plateau Greens Cooperative
Address
388 Old Mill Pike, Crossville, TN 38555
Accounts receivable phone
931-555-0117
Remittance email
ar@plateaugreens.coop
Bank
Obed River Savings Bank
Routing number (9 digits)
064105925
Account number
70033184
Account type
Checking
We authorize Nonconnah Produce Co., Inc. to send payments to the account above. This stays in force until we cancel it in
writing. A voided check or bank letter is attached.
Authorized signer
Date  7/24/2022
Plateau Greens Cooperative
Crossville, TN 38555
Obed River Savings Bank
|:064105925|:   70033184||'  7067
VOID

--- page 16 of 30 ---
Nonconnah Produce Co.
Vendor ACH enrollment
Vendor no.
RALSTF
Legal name
Raleigh Ready Staffing Inc.
Address
3180 Austin Peay Service Road, Memphis, TN 38128
Accounts receivable phone
901-555-0139
Remittance email
billing@raleighready.com
Bank
First Frayser Bank
Routing number (9 digits)
084 003 175
Account number
5004471286
Account type
Checking
We authorize Nonconnah Produce Co., Inc. to send payments to the account above. This stays in force until we cancel it in
writing. A voided check or bank letter is attached.
Authorized signer
Date  11/25/2022
Raleigh Ready Staffing Inc.
Memphis, TN 38128
First Frayser Bank
|:084003175|:   5004471286||'  1656
VOID

--- page 17 of 30 ---
Nonconnah Produce Co.
Vendor ACH enrollment
Vendor no.
RIOCON
Legal name
Rio Concho Onion Co.
Address
PO Box 1180, San Angelo, TX 76902
Accounts receivable phone
325-555-0171
Remittance email
ar@rioconchoonion.com
Bank
Concho Stockmens Bank
Routing number (9 digits)
111322651
Account number
6620318
Account type
Checking
We authorize Nonconnah Produce Co., Inc. to send payments to the account above. This stays in force until we cancel it in
writing. A voided check or bank letter is attached.
Authorized signer
Date  3/25/2024
Rio Concho Onion Co.
San Angelo, TX 76902
Concho Stockmens Bank
|:111322651|:   6620318||'  1036
VOID

--- page 18 of 30 ---
Nonconnah Produce Co.
Vendor ACH enrollment
Vendor no.
RIVBND
Legal name
River Bend Container Co.
Address
3300 Harbor Chute Road, West Memphis, AR 72301
Accounts receivable phone
870-555-0112
Remittance email
jmarquez@riverbendcontainer.com
Bank
Crittenden Commercial Bank
Routing number (9 digits)
082 904 467
Account number
4471902260
Account type
Checking
We authorize Nonconnah Produce Co., Inc. to send payments to the account above. This stays in force until we cancel it in
writing. A voided check or bank letter is attached.
Authorized signer
Date  1/10/2022
River Bend Container Co.
West Memphis, AR 72301
Crittenden Commercial Bank
|:082904467|:   4471902260||'  1046
VOID

--- page 19 of 30 ---
Nonconnah Produce Co.
Vendor ACH enrollment
Vendor no.
SHIMUS
Legal name
Shiloh Mushroom Farm LLC
Address
77 Pickwick Bend Lane, Savannah, TN 38372
Accounts receivable phone
731-555-0134
Remittance email
farmoffice@shilohmushroom.com
Bank
Hardin County Merchants Bank
Routing number (9 digits)
084 309 552
Account number
880214475
Account type
Checking
We authorize Nonconnah Produce Co., Inc. to send payments to the account above. This stays in force until we cancel it in
writing. A voided check or bank letter is attached.
Authorized signer
Date  5/16/2024
Shiloh Mushroom Farm LLC
Savannah, TN 38372
Hardin County Merchants Bank
|:084309552|:   880214475||'  3406
VOID

--- page 20 of 30 ---
Nonconnah Produce Co.
Vendor ACH enrollment
Vendor no.
SOPOLY
Legal name
Southaven Poly & Film Inc.
Address
1245 Stateline Industrial Cove, Southaven, MS 38671
Accounts receivable phone
662-555-0190
Remittance email
ar@southavenpoly.com
Bank
DeSoto Trust Bank
Routing number (9 digits)
065 302 183
Account number
9023341177
Account type
Checking
We authorize Nonconnah Produce Co., Inc. to send payments to the account above. This stays in force until we cancel it in
writing. A voided check or bank letter is attached.
Authorized signer
Date  12/13/2025
Southaven Poly & Film Inc.
Southaven, MS 38671
DeSoto Trust Bank
|:065302183|:   9023341177||'  4305
VOID

--- page 21 of 30 ---
Nonconnah Produce Co.
Vendor ACH enrollment
Vendor no.
SYBERR
Legal name
Santa Ynez Berry Shippers Inc.
Address
2250 Foxen Grade Road, Santa Maria, CA 93454
Accounts receivable phone
805-555-0163
Remittance email
ar@syberryshippers.com
Bank
Los Alamos Pacific Bank
Routing number (9 digits)
122243965
Account number
0098814420
Account type
Checking
We authorize Nonconnah Produce Co., Inc. to send payments to the account above. This stays in force until we cancel it in
writing. A voided check or bank letter is attached.
Authorized signer
Date  7/13/2025
Santa Ynez Berry Shippers Inc.
Santa Maria, CA 93454
Los Alamos Pacific Bank
|:122243965|:   0098814420||'  1810
VOID

--- page 22 of 30 ---
Nonconnah Produce Co.
Vendor ACH enrollment
Vendor no.
TALLSP
Legal name
Tallahatchie Sweet Potato Co.
Address
4420 Highway 8 West, Vardaman, MS 38878
Accounts receivable phone
662-555-0109
Remittance email
billing@tallahatchiesweets.com
Bank
Skuna River Bank
Routing number (9 digits)
084206176
Account number
3140055262
Account type
Checking
We authorize Nonconnah Produce Co., Inc. to send payments to the account above. This stays in force until we cancel it in
writing. A voided check or bank letter is attached.
Authorized signer
Date  10/15/2023
Tallahatchie Sweet Potato Co.
Vardaman, MS 38878
Skuna River Bank
|:084206176|:   3140055262||'  9370
VOID

--- page 23 of 30 ---
Nonconnah Produce Co.
Vendor ACH enrollment
Vendor no.
TRIFUE
Legal name
Tri-State Fleet Fuel
Address
PO Box 30551, Memphis, TN 38130
Accounts receivable phone
901-555-0198
Remittance email
billing@tristatefleetfuel.com
Bank
Mound City Bank
Routing number (9 digits)
084006347
Account number
2100094471
Account type
Checking
We authorize Nonconnah Produce Co., Inc. to send payments to the account above. This stays in force until we cancel it in
writing. A voided check or bank letter is attached.
Authorized signer
Date  6/4/2022
Tri-State Fleet Fuel
Memphis, TN 38130
Mound City Bank
|:084006347|:   2100094471||'  8909
VOID

--- page 24 of 30 ---
Nonconnah Produce Co.
Vendor ACH enrollment
Vendor no.
VALDOR
Legal name
Valle Dorado Growers LLC
Address
PO Box 4417, Nogales, AZ 85628
Accounts receivable phone
520-555-0142
Remittance email
ar@valledoradogrowers.com
Bank
Pimeria Valley Bank
Routing number (9 digits)
122104185
Account number
4410092237
Account type
Checking
We authorize Nonconnah Produce Co., Inc. to send payments to the account above. This stays in force until we cancel it in
writing. A voided check or bank letter is attached.
Authorized signer
Date  3/16/2023
Valle Dorado Growers LLC
Nogales, AZ 85628
Pimeria Valley Bank
|:122104185|:   4410092237||'  6534
VOID

--- page 25 of 30 ---
Nonconnah Produce Co.
Vendor ACH enrollment
Vendor no.
YAZCOL
Legal name
Yazoo Cold Pack Foods Inc.
Address
901 Compress Road, Yazoo City, MS 39194
Accounts receivable phone
662-555-0155
Remittance email
receivables@yazoocoldpack.com
Bank
Delta Planters Bank
Routing number (9 digits)
065307340
Account number
2207718893
Account type
Checking
We authorize Nonconnah Produce Co., Inc. to send payments to the account above. This stays in force until we cancel it in
writing. A voided check or bank letter is attached.
Authorized signer
Date  5/22/2024
Yazoo Cold Pack Foods Inc.
Yazoo City, MS 39194
Delta Planters Bank
|:065307340|:   2207718893||'  9666
VOID

--- page 26 of 30 ---
Crestline Receivables Funding LLC
PO Box 2206, Birmingham, AL 35201   205-555-0119
March 9, 2026
Nonconnah Produce Co., Inc., Accounts Payable
1880 Tolliver Avenue
Memphis, TN 38106
Notice of assignment: Blue Levee Trucking LLC
Blue Levee Trucking LLC has sold and assigned to Crestline Receivables Funding LLC all of its present and
future accounts, including every amount you owe or will owe it for freight.
Please send all payments on Blue Levee invoices to Crestline from now on. By check: PO Box 2206,
Birmingham, AL 35201. By ACH: Cahaba Commercial Bank, routing 062008370, checking account
1806644290.
This notice stays in effect until Crestline withdraws it in writing. Please note your records and return a signed
copy.
Acknowledged and agreed, Blue Levee Trucking LLC, by its owner Josiah Stewart, March 9, 2026.
Client Services, Crestline Receivables Funding LLC

--- page 27 of 30 ---
Harbor Town Factors
44 Wharf Row, Suite 210, Mobile, AL 36602   251-555-0168
August 14, 2025
Nonconnah Produce Co., Inc., Accounts Payable
1880 Tolliver Avenue
Memphis, TN 38106
Notice of assignment: Cotton Row Carriers Inc.
All accounts of Cotton Row Carriers Inc. have been assigned to Harbor Town Factors. Please remit by ACH to
routing 041008825, account 3399017745, or by check to the address above.
Payment to anyone else will not satisfy the account. This instruction can be changed only by a letter from
Harbor Town Factors.
Portfolio Manager, Harbor Town Factors

--- page 28 of 30 ---
Harbor Town Factors
44 Wharf Row, Suite 210, Mobile, AL 36602   251-555-0168
May 29, 2026
Nonconnah Produce Co., Inc., Accounts Payable
1880 Tolliver Avenue
Memphis, TN 38106
Release of assignment: Cotton Row Carriers Inc.
Our factoring agreement with Cotton Row Carriers Inc. ended May 29, 2026 and all balances have been
settled. We withdraw our notice of August 14, 2025.
Harbor Town Factors claims no interest in any invoice unpaid as of today, including CR-1188. Please pay
those and all later invoices directly to Cotton Row Carriers Inc. at 266 Florida Yard Street, Memphis, TN
38106.
Portfolio Manager, Harbor Town Factors

--- page 29 of 30 ---
Nonconnah Produce Co., Inc.
1880 Tolliver Avenue, Memphis, TN 38106
May 4, 2026
Big Creek Refrigeration Service
5521 Crenshaw Lane
Millington, TN 38053
Please send us a completed and signed Form W-9 for your business. We set you up in February and it is still
missing from our file.
You can drop it off at the office or email a scan.
Linda Daniels, Office Manager

--- page 30 of 30 ---
Nonconnah Produce Co., Inc.
1880 Tolliver Avenue, Memphis, TN 38106
May 21, 2026
Big Creek Refrigeration Service
5521 Crenshaw Lane
Millington, TN 38053
Second request. We still do not have your Form W-9. Please complete, sign and return the enclosed blank
form. We have no taxpayer number for you.
You can drop it off at the office or email a scan.
Linda Daniels, Office Manager
```

## vendor\_list.xlsx

[Open the file](inputs/vendor_list.xlsx) · Excel workbook, 10 KB

**Sheet: Vendors**

| Vendor no. | Name | Address | City | Phone | Email | Type | Terms | Pay by | Bank | Routing | Account | W-9 on file | Paid in 2026 | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BEASOF | Beacon Office Supply | 188 Madison Arcade | Memphis, TN 38103 | 901-555-0130 | orders@beaconofficesupply.com | Office | N30 | CHECK |   |   |   | Y | 1276.55 |   |
| BIGCRK | Big Creek Refrigeration Service | 5521 Crenshaw Lane | Millington, TN 38053 | 901-555-0184 | bigcreekrefrig@bigcreekrefrig.com | Repairs | N30 | CHECK |   |   |   | N | 3212 | Sole prop. W-9 requested 5/4, 5/21 |
| BLULEV | Blue Levee Trucking LLC | 1090 Riverport Loop | Memphis, TN 38109 | 901-555-0103 | jstewart@blueleveetrucking.com | Freight | N30 | ACH | Chucalissa Community Bank | 84005636 | 7755120938 | Y | 80767.3 | Bank updated 6/11 LD per J. Stewart email |
| CHERCI | Cherokee Citrus Sales | PO Box 88 | Fort Pierce, FL 34954 | 772-555-0150 | sales@cherokeecitrus.com | Produce | N21 | CHECK |   |   |   | Y | 18240 | Winter only |
| COTROW | Cotton Row Carriers Inc. | 266 Florida Yard Street | Memphis, TN 38106 | 901-555-0151 | dispatch@cottonrowcarriers.com | Freight | N30 | ACH | Harbor Town Factors (assignee) | 41008825 | 3399017745 | Y | 73388.3 | Pays to Harbor Town Factors, assignment 8/2025 |
| COYWAS | Coy Creek Waste Haulers | 6100 Holmes Landing Road | Memphis, TN 38118 | 901-555-0192 | ar@coycreekwaste.com | Facility | N30 | ACH | Chucalissa Community Bank | 84008455 | 4402017 | Y | 6524.06 |   |
| DELPES | Delta Guard Pest Control | 2219 Getwell Court | Memphis, TN 38118 | 901-555-0127 | office@deltaguardpest.com | Facility | N30 | CHECK |   |   |   | Y | 1317.28 |   |
| GATUNI | Gateway Uniform &amp; Linen | 1401 Thomas Siding | Memphis, TN 38107 | 901-555-0173 | billing@gatewayuniform.com | Facility | N30 | CHECK |   |   |   | Y | 961.58 |   |
| HATCHB | Hatchie Bottom Farms | 2905 Sunk Lake Road | Ripley, TN 38063 | 731-555-0148 | hatchiebottomfarms@hatchiebottom.com | Produce | N14 | ACH | Forked Deer Bank &amp; Trust | 84302818 | 30077152 | Y | 109716 |   |
| IMPROW | Imperial Row Lettuce Co. | 1515 Abbott Spur, Suite C | Salinas, CA 93901 | 831-555-0120 | ar@imperialrowlettuce.com | Produce | N21 | ACH | Gabilan Growers Bank | 121184278 | 5508830146 | Y | 230082 |   |
| KEMSAN | Kemway Sanitation Supply | 4040 Distriplex Cove | Memphis, TN 38118 | 901-555-0158 | ar@kemwaysupply.com | Facility | N30 | ACH | First Frayser Bank | 84004585 | 7718203 | Y | 10473.5 |   |
| LAMPAL | Lamar Corridor Pallet LLC | 4818 Shed Road | Memphis, TN 38118 | 901-555-0176 | office@lamarcorridorpallet.com | Packaging | N15 | ACH | Mound City Bank | 84007919 | 60218834 | Y | 79682.7 |   |
| LOOPFI | Loop Line Fiber &amp; Voice | PO Box 771204 | Memphis, TN 38177 | 901-555-0106 | billing@looplinefiber.com | Utilities | DUE | CHECK |   |   |   | Y | 2316.05 |   |
| MAGFLD | Magnolia Field Flowers LLC | 618 Byhalia Creek Road | Byhalia, MS 38611 | 662-555-0137 | orders@magnoliafieldflowers.com | Produce | N14 | ACH | Coldwater Community Bank | 84209335 | 118840067 | Y | 54313.9 |   |
| MEMDOC | Memphis Dock &amp; Door | 3344 Winbrook Siding | Memphis, TN 38116 | 901-555-0187 | office@memphisdockdoor.com | Repairs | N30 | CHECK |   |   |   | Y | 1905.5 |   |
| MIDLAB | Mid-River Food Labs Inc. | 920 Marshall Annex | Memphis, TN 38103 | 901-555-0181 | invoices@midriverlabs.com | Facility | N30 | ACH | Mound City Bank | 84007223 | 3300192846 | Y | 5155.05 |   |
| MSPOWR | Mid-South Power &amp; Water | PO Box 430 | Memphis, TN 38101 | 901-555-0100 | business@midsouthpw.org | Utilities | DUE | AUTO DEBIT |   |   |   | Y | 44531.3 |   |
| OVERTN | Overton Mutual Insurance Co. | PO Box 11920 | Nashville, TN 37222 | 615-555-0116 | billing@overtonmutual.com | Insurance | DUE | ACH | Harpeth National Bank | 64102779 | 1000338465 | Y | 43816.3 |   |
| OZARKR | Ozark Ridge Orchards LP | PO Box 219 | Clarksville, AR 72830 | 479-555-0128 | office@ozarkridgeorchards.com | Produce | N30 | ACH | Big Piney State Bank | 82908719 | 1150047716 | Y | 208825 | Terms N21 &gt; N30 6/8 LD, new agreement |
| PAYWEL | Paywell Payroll | PO Box 640 | Nashville, TN 37202 | 615-555-0199 | support@paywellhq.com | Payroll | DUE | AUTO DEBIT |   |   |   | Y | 0 |   |
| PLATGR | Plateau Greens Cooperative | 388 Old Mill Pike | Crossville, TN 38555 | 931-555-0117 | ar@plateaugreens.coop | Produce | N21 | ACH | Bluestem Online Bank | 31176495 | 889104426731 | Y | 68196.9 | Bank updated 6/9 LD per B. Smith email |
| PRESCA | Precision Scale &amp; Balance | 2755 Brooks Spur Road | Memphis, TN 38132 | 901-555-0145 | service@precisionscalememphis.com | Repairs | N30 | CHECK |   |   |   | Y | 3708.32 |   |
| RALSTF | Raleigh Ready Staffing Inc. | 3180 Austin Peay Service Road | Memphis, TN 38128 | 901-555-0139 | billing@raleighready.com | Labor | N7 | ACH | First Frayser Bank | 84003175 | 5004471286 | Y | 32710.5 |   |
| RIOCON | Rio Concho Onion Co. | PO Box 1180 | San Angelo, TX 76902 | 325-555-0171 | ar@rioconchoonion.com | Produce | N21 | ACH | Concho Stockmens Bank | 111322651 | 6620318 | Y | 225541 |   |
| RIVBND | River Bend Container Co. | 3300 Harbor Chute Road | West Memphis, AR 72301 | 870-555-0112 | jmarquez@riverbendcontainer.com | Packaging | 2/10N30 | ACH | Crittenden Commercial Bank | 82904467 | 4471902260 | Y | 166403 |   |
| SYBERR | Santa Ynez Berry Shippers Inc. | 2250 Foxen Grade Road | Santa Maria, CA 93454 | 805-555-0163 | ar@syberryshippers.com | Produce | N21 | ACH | Los Alamos Pacific Bank | 122243965 | 0098814420 | Y | 348204 |   |
| SHIMUS | Shiloh Mushroom Farm LLC | 77 Pickwick Bend Lane | Savannah, TN 38372 | 731-555-0134 | farmoffice@shilohmushroom.com | Produce | N21 | ACH | Hardin County Merchants Bank | 84309552 | 880214475 | Y | 36879.3 |   |
| SOPOLY | Southaven Poly &amp; Film Inc. | 1245 Stateline Industrial Cove | Southaven, MS 38671 | 662-555-0190 | ar@southavenpoly.com | Packaging | 1/10N30 | ACH | DeSoto Trust Bank | 65302183 | 9023341177 | Y | 183918 |   |
| SUMTIR | Summer Avenue Tire &amp; Alignment | 3971 Macon Cutoff | Memphis, TN 38122 | 901-555-0165 | shop@summeravetire.com | Fleet | N30 | CHECK |   |   |   | Y | 12992.1 |   |
| SUNFLR | Sunflower River Melons | 1612 Friars Point Road | Clarksdale, MS 38614 | 662-555-0186 | sales@sunflowerrivermelons.com | Produce | N21 | CHECK |   |   |   | Y | 2744 |   |
| TALLSP | Tallahatchie Sweet Potato Co. | 4420 Highway 8 West | Vardaman, MS 38878 | 662-555-0109 | billing@tallahatchiesweets.com | Produce | N21 | ACH | Skuna River Bank | 84206176 | 3140055262 | Y | 154098 |   |
| TRIFUE | Tri-State Fleet Fuel | PO Box 30551 | Memphis, TN 38130 | 901-555-0198 | billing@tristatefleetfuel.com | Fleet | N7 | ACH | Mound City Bank | 84006347 | 2100094471 | Y | 32629.3 |   |
| VALDOR | Valle Dorado Growers LLC | PO Box 4417 | Nogales, AZ 85628 | 520-555-0142 | ar@valledoradogrowers.com | Produce | N21 | ACH | Pimeria Valley Bank | 122104185 | 4410092237 | Y | 239722 |   |
| WOLFLE | Wolf Chase Truck Leasing Inc. | 7700 Transfer Station Drive | Bartlett, TN 38133 | 901-555-0122 | leases@wolfchasetruck.com | Fleet | DUE | AUTO DEBIT |   |   |   | Y | 41928 |   |
| YAZCOL | Yazoo Cold Pack Foods Inc. | 901 Compress Road | Yazoo City, MS 39194 | 662-555-0155 | receivables@yazoocoldpack.com | Frozen / grocery | N30 | ACH | Delta Planters Bank | 65307340 | 2207718893 | Y | 265154 |   |
