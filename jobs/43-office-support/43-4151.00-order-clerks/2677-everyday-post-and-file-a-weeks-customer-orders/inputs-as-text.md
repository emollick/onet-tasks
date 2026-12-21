# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## OD-04\_Posting\_and\_Filing\_Orders\_Rev7.docx

[Open the file](inputs/OD-04_Posting_and_Filing_Orders_Rev7.docx) · Word document, 39 KB

Harrisburg Ship Supply Co. \| Order Desk \| Rev. 7, effective January 5, 2026 \| Approved: Angela Tucker, Office Manager

#### 1. The register

The Order Register is the book of record. Every paper that comes over the order desk is stamped on receipt. The departments work from copies during the week. The following Monday the week's papers are scanned as one batch, posted to the register, and filed.

An order is a customer's instruction to supply. Anything else in the tray (quotation requests, vendor paperwork and so on) gets no order number and is not posted. It is set aside under section 6 and counted on the Batch Log.

#### 2. Order numbers

Numbers continue from the last number in the register. Issue them in received-stamp order, earliest first, however the tray was stacked. One customer PO for more than one vessel gets one number per vessel, consecutive, in the order the vessels appear on the PO. A follow-up paper never gets a number of its own.

#### 3. Posting an order

| **Column**                      | **Post**                                                                                                                                                                                                                |
|---------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Date Rec'd, Time, Via, Rec'd By | From the received stamp on the first paper for the order.                                                                                                                                                               |
| Acct, Bill To                   | The account to be invoiced, which is not always the party that sent the order. Codes are on the Accounts tab.                                                                                                           |
| Vessel                          | As spelled on the Vessels tab, no M/V or Tug. SHORE if the order is not for a vessel. A vessel we have not supplied before is added at the bottom of the Vessels tab, with its first order number and the posting date. |
| Cust PO / Req No                | Exactly as the customer writes it. Phone order with no PO: VERBAL/ and the caller's last name.                                                                                                                          |
| PO Date                         | Date on the customer's PO or requisition. Blank for a VERBAL. For a PO number given by phone or at the counter, the date of the call or visit.                                                                          |
| PROV to ENG                     | Number of item lines for each department (section 4). Count lines, not pieces. A delivery charge is not an item line. Leave a department blank if it has none.                                                          |
| Order Value                     | The order total on the paper, including any delivery charge shown. On a PO for several vessels, the vessel's own subtotal. Do not price an order. If there is no total leave the value blank and remark UNPRICED.       |
| Blanket                         | NVB, TMT or LDC if the paper says the order is against the blanket. Otherwise blank.                                                                                                                                    |
| Req'd, Deliver To               | Delivery date asked for, or the ETA if that is all the paper gives. Delivery point code from the Codes tab.                                                                                                             |
| Status                          | Every new order is posted OPEN. Only Dispatch moves an order to PART or DELVD.                                                                                                                                          |
| Papers, Folder                  | Papers on file for the order (ORIG, C1 ...) and the folder they are in (section 6).                                                                                                                                     |
| Posted By, Posted               | Your initials and the posting date. Leave them alone when a follow-up changes an earlier order.                                                                                                                         |

#### 4. Departments

The first two digits of the IMPA code decide the department, even if the description seems to belong elsewhere. Where the customer gives no code, post the line where that kind of item would fall. Tobacco, beer, wine and spirits are always BOND.

| **Dept** | **IMPA groups**                                                                                                                                                                                                                                                                                           |
|----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| PROV     | 00 Provisions, including drinking water                                                                                                                                                                                                                                                                   |
| BOND     | Tobacco, beer, wine, spirits (no IMPA group)                                                                                                                                                                                                                                                              |
| CABIN    | 11 Welfare; 15 Cloth and linen; 17 Tableware and galley; 39 Medical; 47 Stationery; 53 Lavatory; 55 Cleaning chemicals and soaps                                                                                                                                                                          |
| DECK     | 19 Clothing; 21 Rope and hawsers; 23 Rigging; 25 Marine paint; 27 Painting equipment; 31 Safety protective gear; 33 Safety equipment; 37 Nautical; 51 Brushes and mats                                                                                                                                    |
| ENG      | 35 Hose and couplings; 45 Petroleum products; 49 Hardware; 59 Power tools; 61 Hand tools; 63 Cutting tools; 65 Measuring tools; 67 Metal bar and sheet; 69 Screws and nuts; 71 Pipe; 73 Pipe fittings; 75 Valves and cocks; 77 Bearings; 79 Electrical; 81 Packing and jointing; 85 Welding; 87 Machinery |

#### 5. Follow-up papers

A follow-up changes the row of the order it belongs to, whichever week that order was posted. Add its code to Papers and a remark in the form shown. Dates are the stamp date of the follow-up. Separate remarks with a semicolon.

| **Paper**                                   | **Code** | **What changes on the row**                                                                                                                               | **Remark**                                    |
|---------------------------------------------|----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------|
| Confirmation of an order already taken      | C1       | Customer's PO number and date, value, and blanket if cited. Receipt date, time and via stay as first received. UNPRICED comes off once a value is posted. | CONF rec'd 5/4                                |
| Amendment or revision                       | A1       | Line counts, value and required date to the amended figures.                                                                                              | AMD1 rec'd 5/4: +2 DECK, -1 ENG, was 1,234.50 |
| Cancellation                                | X1       | Status to CANX. Line counts and value stay.                                                                                                               | CANX rec'd 5/4                                |
| Notice of new date, berth or delivery point | N1       | Req'd and Deliver To.                                                                                                                                     | NOTICE rec'd 5/4: req'd was 5/9, del was TB   |
| Second copy of a paper on file              | D1       | Nothing else.                                                                                                                                             | DUP rec'd 5/4                                 |

A further requisition for the same vessel under its own number is a new order, not an amendment.

Blanket ledgers. Every release is also posted to the customer's Blanket tab: REL for the release value, ADJ for the difference when a release is amended, CANX for the full value as a minus when it is cancelled. Date the line from the stamp on the paper that carries the amount, and keep the lines in stamp order. Carry the running balance. Never overwrite or delete a ledger line.

#### 6. Filing

Split the batch scan into one PDF per paper, pages in order. One folder per vessel, named as in the Vessel column. Shore orders go in a folder named SHORE - and the account code, for example SHORE - BCS.

File name: order number, account code and paper code with underscores, for example H25-1180_HSM_ORIG.pdf or H25-1180_HSM_A1.pdf. A PO for several vessels is filed complete under each order number, in each vessel's folder.

Papers that are not orders go in a folder named \_NOT ORDERS, named by stamp date, what it is, and who sent it, for example 2025-11-04_PRICE LIST_Acme.pdf.

#### 7. Closing the batch

Add one row to the Batch Log: pages in the scan, number of new orders with first and last numbers, item lines and order value of those new orders as they stand on the register at close, follow-up papers, papers that are not orders, initials and posting date. Accounts ties the invoice run to this row.

## OrderDesk\_Scan\_WE\_2026-05-15.pdf

[Open the file](inputs/OrderDesk_Scan_WE_2026-05-15.pdf) · PDF, 650 KB

```
--- page 1 of 38 ---
OriEL SHip MANAGEMENT LTD. 
HARRISBURG SHIP SUPPLY Co. 
44 Spyrou Araouzou, 3036 Limassol, Cyprus 
supplies@orielship.cy 
RECEIVED 
MAY 
15 
2026 
04:41 
PM 
viaAE 
sy TM 
Purchase Order 
Messrs. Harrisburg Ship Supply Co., 6120 Harrisburg Blvd, Houston, TX 77011 
Dear Sirs, kindly supply the undermentioned stores: 
PO Ref.: 
OSM-DLT-0526-03 
Date: 
15-May-2026 
Vessel: 
M/T ORIEL DELTA 
IMO: 
9766190 
(tanker) 
Deliver to: 
Port Freeport, TX 
ETA / delivery: 
26-May-2026 
Line 
IMPA 
Description 
Qty 
Unit 
Unit price 
Amount 
1 
330214 
Fire hose, 2-1/2 in x 15 m, w/ couplings 
6 | Igth 
128.00 
768.00 
2 
331507 
Breathing air cylinder, spare, 6 ltr 
2 | pes 
385.00: 
770.00 
3 
370812 
Binoculars, 7 x 50 
2 | pes 
146.00 
292.00 
4 
230812 
Pilot ladder step, spare, rubber 
6 | pes 
24.50 
147.00 
5 
510322 
Wire brush, 4-row 
24 | pes 
3.60 
86.40 
6 
450804 
Penetrating oil, spray, 400 ml 
24 | can 
7.90 
189.60 
7 
730608 
Union, malleable, galv. 1 in 
12 | pes 
6.95 
83.40 
8 
753018 
Cock, gauge, bronze 1/2 in 
8 | pcs 
17.80 
142.40 
9 
813025 
Tape, PTFE, 12 mm x10 m 
50 | roll 
0.95 
47.50 
10 
390227 
Eye wash station, refill 1 ltr 
6 | btl 
21.40 
128.40 
TOTAL USD 
2,654.70 
For and on behalf of 
Oriel Ship Management Ltd. 
Supply Department 
Oriel Ship Management Ltd. OSM-DLT-0526-03 
Page 1 of 1

--- page 2 of 38 ---
Hanse-Sund Reederei GmbH & Co. KG 
Elbchaussee 211, 22605 Hamburg 
Fax +49 40 555 018 22 
BESTELLUNG / PURCHASE ORDER 
Order No: 
_HS-4418-26 
Date: 
15.05.2026 
Vessel: 
M/V HANSE TRAVE 
IMO: 
9249075 
(container ship) 
Deliver 
to: Barbours Cut Terminal, Houston 
Delivery: 
21.05.2026 
HARRISBURG SHIP SUPPLY CO. 
RECEIVED 
MAY 15 2026 
03:30 PM 
vAE 
syMD 
Supplier 
Harrisburg Ship Supply Co. 
6120 Harrisburg Blvd, Houston, TX 77011 
Line 
IMPA 
Description 
Qty 
Unit 
Unit price 
Amount 
1 
150231 
Bed sheet, white, single 
60 
pcs 
9.70 
582.00 
2 
150248 
Mattress cover, waterproof, single 
24 
pes 
17.20 
412.80 
3 
170551 
Ladle, stainless, 
8 oz 
4 
pes 
9.30 
37.20 
4 
174221 
Glass, drinking, 10 oz 
48 
pcs 
2.15 
103.20 
5 
471251 
Log book, engine, 
1 month 
6 
pcs 
14.20 
85.20 
6 
551104 
Disinfectant, sanitary, 5 
ltr 
12 
can 
18.60 
223.20 
TOTAL USD 
1,443.60 
Purchasing Department 
Hanse-Sund Reederei GmbH & Co. KG 
Hanse-Sund Reederei GmbH & Co. KG HS-4418-26 
Page 1 of 1

--- page 3 of 38 ---
AEGEOS SHIPMANAGEMENT S.A. 
HARRISBURG SHIP SUPPLY CO. 
97 Akti Miaouli, 185 38 Piraeus, Greece 
RECEIVED 
MAY 
15 
2026 
11:05 
AM 
vaE 
syMD 
ORDER FOR STORES 
Messrs. Harrisburg Ship Supply Co., 6120 Harrisburg Blvd, Houston, TX 77011 
Dear Sirs, kindly supply the undermentioned stores: 
Order No: 
KD-042/26 
Date: 
14/05/2026 
Vessel: 
M/V KYMA DAWN 
IMO: 
9567805 
(bulk carrier} 
Deliver to: 
Galveston, Bolivar Roads anchorage - supply by launch 
Delivery: 
23/05/2026 
Line 
IMPA 
Description 
Qty 
Unit 
Unit price 
Amount 
1 
000105 
Beef, chuck roll, boneless, frozen 
40 | kg 
9.85 
394.00 
2 
000322 
Lamb leg, bone in, frozen 
30 | kg 
12.60 
378.00 
3 
000420 
Squid, whole, frozen 
20 | kg 
6.85 
137.00 
4 
000618 
Cheese, feta, in brine, tin 14 kg 
2 | tin 
148.00 
296.00 
5 
000819 
Tomatoes, fresh 
30 | kg 
3.10 
93.00 
6 
000838 
Aubergine, fresh 
15 | kg 
3.45 
51.75 
7 
001024 
Oil, olive, 5 ltr 
8 | tin 
46.00 
368.00 
8 
471003 
Toner cartridge, HP 26A 
2 | pes 
119.00 
238.00 
9 
550127 
Dishwashing liquid, 5 ltr 
6 | can 
15.90 
95.40 
10 
190413 
Boiler suit, cotton, orange, size L 
10 | pes 
34.90 
349.00 
11 
311054 
Gloves, rubber coated, size L 
48 | prs 
3.95 
189.60 
12 
351207 
Coupling, hose, Storz 65 mm 
4} 
pcs 
39.00 
156.00 
13 
650304 
Caliper, vernier, 150 mm 
1| 
pes 
44.00 
44.00 
14 
690312 
Bolt w/ nut, hex M16 x 70, galv. 
80 | pcs 
1.35 
108.00 
15 
794018 
Lamp, LED, E27, 10 W 
48 | pcs 
4.10 
196.80 
16 
(871118 
Filter element, air, main compressor 
4| 
pes 
57.00 
228.00 
TOTAL USD 
3,322.55 
Launch hire for agent account. 
Aegeos Shipmanagement S.A. KD-042/26 
Page 1 of 2

--- page 4 of 38 ---
For and on behalf of 
Aegeos Shipmanagement S.A. 
Supply Department 
Aegeos Shipmanagement S.A. KD-042/26 
. 
Page 2 of 2

--- page 5 of 38 ---
Van der Meij Scheepvaart B.V. 
Maasboulevard 120, 3063 NS Rotterdam 
Inkooporder / Purchase Order 
Order no.: 
VM 26-0377 
Date: 
14-05-2026 
Vessel: 
M/V MEIJ ROTTERDAM 
IMO: 
9760354 
(general cargo) 
Deliver to: 
Barbours Cut, Morgans Point 
ETA / delivery: 
17-05-2026 
HARRISBURG SHIP SUPPLY CO. 
RECEIVED 
MAY 15 2026 
10:15 AM 
vaE 
syMD 
Supplier 
Harrisburg Ship Supply Co. 
6120 Harrisburg Blvd, Houston, TX 77011 
Line 
IMPA 
Description 
Qty 
Unit 
Unit price 
Amount 
1 
350118 
Hose, cargo/water, layflat 
4inx 15m 
° 
2 
Igth 
142.00 
284.00 
2 
617502 
Torque wrench, 3/4 in drive 
1 
pes 
236.00 
236.00 
3 
690817 
Stud bolt, M20 x 120, w/ 2 nuts 
60 
pcs 
3.85 
231.00 
4 
793211 
Plug, watertight, 32 A 3-pin 
6 
pcs 
46.50 
279.00 
5 
232161 
Shackle, bow, screw pin, galv. 25 mm 
16 
pes 
14.80 
236.80 
6 
235017 
Lashing chain, 13 mm x 6 m, w/ lever 
© 
10 
set 
88.00 
880.00 
7 
310704 
Coverall, disposable, XL, ctn of 25 
3 
ctn 
71.00 
213.00 
8 
150234 
Pillow, polyester, w/ case 
20 
pcs 
10.90 
218.00 
9 
530113 
Shower curtain, w/ hooks 
10 
pcs 
12.35 
123.50 
TOTAL USD 
2,701.30 
Purchasing Department 
Van der Meij Scheepvaart B.V. 
Van der Meij Scheepvaart B.V. VM 26-0377 
Page 1 of 1

--- page 6 of 38 ---
Nordvik Bulk AS 
HARRISBURG SHIP SUPPLY CO. 
Strandkaien 18, 5013 Bergen, Norway 
RECEIVED 
stores@nordvikbulk.no 
MAY 
15 2026 
08:40 AM 
vaE 
syTM 
STORES RELEASE ORDER - REVISION 1 
Release No: 
NVB-26-RO09 
Supplier 
Date: 
15.05.2026 
Harrisburg Ship Supply Co. 
Vessel: 
M/V NORDVIK SKUA 
6120 Harrisburg Blvd, Houston, TX 77011 
IMO: 
9291482 
(bulk carrier) 
Deliver to: 
Galveston, Pier 30 
ETA / delivery: 
22.05.2026 
Agreement: 
NVB-ASA-2026 
Line 
Action 
IMPA 
Description 
Qty 
Unit 
Unit price 
Amount 
3 
Delete 
617015 
Puller, gear, 3-arm, 200 mm 
1 
pcs 
118.00 
118.00 
41 
Add 
232161 
Shackle, bow, screw pin, galv. 25 mm 
16 
pes 
14.80 
236.80 
12 
Add 
331118 
Extinguisher, dry powder, 6 kg 
2 
pcs 
72.00 
144.00 
Release total, original 
2,736.85 
Release total, Rev. 1, USD 
2,999.65 
Lines 1-2 and 4-10 unchanged. Agreement prices apply. 
Purchasing Department 
Nordvik Bulk AS 
Nordvik Bulk AS NVB-26-RO9 
Page 1 of 1

--- page 7 of 38 ---
Corvo Butk & Reefer Lda. 
Rua do Arsenal 60, 1100-038 Lisboa, Portugal 
compras@corvobulk.pt 
HARRISBURG SHIP SUPPLY CO. 
RECEIVED 
MAY 
15 
2026 
07:58 
AM 
vaE 
syTM 
PURCHASE ORDER 
Messrs. Harrisburg Ship Supply Co., 6120 Harrisburg Blvd, Houston, TX 77011 
Dear Sirs, kindly supply the undermentioned stores: 
Order ref.: 
CBR/26/211 
Date: 
14/05/2026 
Vessel: 
M/V CORVO ATLANTICO 
IMO: 
9399789 
(bulk carrier) 
Deliver to: 
Houston, Turning Basin - City Dock 16 
ETA / delivery: 
20/05/2026 
Line 
IMPA 
Description 
Qty 
| 
Unit 
Unit price 
Amount 
1 
000301 
Chicken, whole, frozen 
60 | kg 
3.15 
189.00 
2 
000402 
Fish fillet, pollock, frozen 
50 | kg 
7.60 
380.00 
3 
000409 
Cod, salted, dried 
20 | kg 
18.90 
378.00 
4 
000701 
Rice, jasmine, 25 kg 
6 | bag 
29.50 
177.00 
5 
000804 
Onions, yellow, fresh 
AO | kg 
1.20 
48.00 
6 
001024 
Oil, olive, 5 ltr 
6 | tin 
46.00 
276.00 
7 
- 
Wine, red, 750 ml, case of 12, duty free 
Alcs 
62.00 
248.00 
8 
232161 
Shackle, bow, screw pin, galv. 25 mm 
10 | pcs 
14.80 
148.00 
9 
370118 
Flashlight signal lamp, portable, 24 V 
1] 
pcs 
218.00 
218.00 
10 
450607 
Grease, lithium EP-2, 400 g cartridge 
36 | pcs 
5.85 
210.60 
11 
651902 
Sounding tape, brass bob, 30 m 
pcs 
79.00 
158.00 
12 
812214 
Packing, gland, PTFE 10 mm 
kg 
58.00 
174.00 
TOTAL USD 
2,604.60 
Vessel is first call Houston with your company. Invoice to Owners, Lisbon. 
For and on behalf of 
Corvo Bulk & Reefer Lda. 
Supply Department 
Corvo Bulk & Reefer Lda. CBR/26/211 
Page 1of 1

--- page 8 of 38 ---
Order Desk 
HARRISBURG SHIP SUPPLY CO. 
RECEIVED 
MAY 
14 2026 
03:15 
PM 
vaE 
sYTM 
From: 
Boarding <boarding@bolivarroadsagencies.com> 
Sent: 
Thursday, May 14, 2026 03:09 PM 
To: 
orders @harrisburgshipsupply.com 
Subject: M/V ORIEL CRESCENT - berth and ETA change 
All concerned, 
Please note M/V ORIEL CRESCENT (IMO 9461958) will no longer berth at City Docks Wharf 31 on May 17. Revised 
schedule: 
Berth: Jacintoport No. 2 
ETA: May 19, 2026, 0600 
Stores on Owners' PO OSM-CRS-0526-07 to be delivered at the new berth on May 19. No change to the items 
ordered. 
Thank you, 
Boarding Department 
Bolivar Roads Agencies, Inc., as agents only 
Galveston, TX

--- page 9 of 38 ---
Pu rchase Order 
HARRISBURG SHIP SUPPLY CO. 
Meridian Bay Tankers LLC 
MAY RE CEIv ED 
1200 Smith Street, Suite 1640, Houston, TX 77002 
2026 
02:44 PM 
stores@meridianbaytankers.com 
vaE 
syMD 
VENDOR: Harrisburg Ship Supply Co., 6120 Harrisburg Blvd, Houston, TX 77011 
PO #: MB-10956 
IMO: 9565596 
(tanker) 
Date: 05/14/2026 
Deliver to: Deer Park, TX - ship dock 3 (tank terminal) 
Vessel: M/T MERIDIAN TRINITY 
ETA / delivery: 05/19/2026 
Unit price 
1 
000104 
Beef, ribeye, boneless, frozen 
30] 
kg 
22.80 
684.00 
2 
oooTl2 
Beef, ground, 80/20, frozen 
30 | kg 
, 
8.10 
243.00 
3 
000204 
Pork loin, boneless, frozen 
30 | kg 
6.40 
192.00 
4 
000217 
Bacon, sliced, frozen 
20 | kg 
9.20 
184.00 
Ss 
000303 
Chicken breast, boneless, frozen 
45} 
kg 
6.95 
312.75 
6 
000415 
Shrimp, 31/40, headless, frozen 
15 | kg 
13.90 
208.50 
7 
000426 
Catfish fillet, frozen 
20 | kg 
9.10 
. 
182.00 
8 
000510 
Eggs, large, case of 30 doz 
, 
3}es 
78.00 
234.00 
9g 
000603 
Milk, fresh, whole, gallon 
24 | gal 
4.30 
103.20 
10 
oo006n 
Butter, salted, 454 g 
24 | pkt 
4.95 
18.80 
1 
000641 
Ice crear, vanilla, 
3 gal tub 
4 | tub 
28.50 
114.00 
12 
000703 
Rice, long grain, 25 Ib 
6 | bag 
16.90 
101.40 
13 
00073) 
Bread, white, sliced, 24 oz 
40 | loaf 
2.85 
114.00 
4 
000801 
Potatoes, fresh 
60 | kg 
135 
81.00 
18 
000819 
Tomatoes, fresh 
20 | kg 
3.10 
62.00 
16 
000833 
Lettuce, iceberg, fresh 
24 | hd 
2.30 
55.20 
17 
000901 
Apples, fresh 
25 | kg 
2.95 
73.75 
18 
001001 
Coffee, ground, 2 lb can 
24 | can 
13.40 
321.60 
19 
001051 
Hot sauce, 12 0z 
12 | btl 
3.15 
37.80 
20 
001063 
Water, drinking, 16 0z, case of 24 
80 | cs 
5.25 
420.00 
21 
M004 
Playing cards, deck 
24 | pcs 
2.10 
50.40 
22 
150219 
Blanket, flame retardant, single 
12 | pes 
27.40 
328.80 
23 
170408 
Knife, chef, 10 in 
3] 
pcs 
24.60 
73.80 
24 
470113 
Paper, copy, letter, box SOOO sht 
4 | box 
46.00 
184.00 
25 
530471 
Toilet paper, roll, case of 96 
6| 
cs 
52.00 
312.00 
Meridian Bay Tankers LLC MB-10956 
Page 1 of 2

--- page 10 of 38 ---
Line 
IMPA 
Description 
Qty 
Unit 
Unit price 
Am 
26 
550118 
Laundry powder, 10 kg 
S| 
bag 
23.80 
119,00 
27 
190408 
Coverall, FR, navy, size L 
12 | pes 
68.00 
816.00 
28 
211277 
Rope, polyester, 8-strand 28 mm x 200 m 
1} 
coil 
742.00 
742.00 
29 
232488 
Thimble, galv., 25 mm 
12 | pes 
6.30 
75.60 
30 
31? 
Gloves, chemical resistant, nitrile, pr 
48 | prs 
6.75 
324.00 
3 
330902 
Absorbent pads, ail only, bale 100 
10 | bale 
49.00 
490.00 
32 
370601 
Chart correction tape, roll 
6 | pcs 
5.80 
34.80 
33 
450612 
Grease, food grade, 400 g cartridge 
12 | pes 
9.80 
117.60 
34 
612208 
Screwdriver set, insulated, 7 pc 
2 | set 
48.50 
97.00 
35 
731SO7 
Flange, slip-on, 150#, 3 in 
8 | pes 
23.70 
189.60 
36 
752306 
Valve, ball, SS316, threaded 3/4 in 
6] 
pes 
38.40 
230.40 
37 
795221 
Flashlight, intrinsically safe, 
3 AA 
8 | pcs 
42.00 
336.00 
38 
850811 
Welding glass, shade T1 
12 | pes 
2.60 
31.20 
TOTAL USD 
8,395.20 
TWiC-escorted delivery through terminal gate. Call vessel agent 24 hours ahead. 
Authorized by: 
Purchasing 
Show our order number on all delivery notes and invoices. 
Meridian Bay Tankers LLC MB-10956 
Page 2 of 2

--- page 11 of 38 ---
Nordvik Bulk AS 
Strandkaien 18, 5013 Bergen, Norway 
stores@nordvikbulk.no 
STORES RELEASE ORDER 
Release No: 
NVB-26-RO9 
Date: 
13.05.2026 
Vessel: 
M/V NORDVIK SKUA 
IMO: 
9291482 
(bulk carrier} 
Deliver to: 
Galveston, Pier 30 
ETA / delivery: 22.05.2026 
Agreement: 
NVB-ASA-2026 
HARRISBURG SHIP SUPPLY Co. 
RECEIVED 
MAY 14 2026 
08:10 AM 
vAE 
spyTM 
Supplier 
Harrisburg Ship Supply Co. 
6120 Harrisburg Blvd, Houston, TX 77011 
Line 
IMPA 
Description 
Qty 
Unit 
Unit price 
Amount 
1 
450811 
Degreaser, solvent type, 200 ltr 
1 
drum 
486.00 
486.00 
2 
590302 
Grinder, angle, electric 5 in, 110 V 
1 
pes 
94.50 
94.50 
3 
617015 
Puller, gear, 3-arm, 200 mm 
1 
pes 
118.00 
118.00 
4 
670512 
Bar, flat, steel, 50x 
6mmx6m 
6 
pes 
39.00 
234.00 
5 
794518 
Switch, limit, watertight 
3 
pcs 
74.25 
222.75 
6 
211263 
Rope, polypropylene 3-strand 32 mm x 220 m 
2 
coil 
524.00 
1,048.00 
7 
311210 
Goggles, safety, clear, anti-fog 
24 
pcs 
5.40 
129.60 
8 
510614 
Deck scrubbing brush w/ long handle 
12 
pcs 
11.25 
135.00 
9 
550205 
Detergent, general purpose, 20 Itr 
5 
can 
41.00 
205.00 
10 
110312 
Dart board, bristle, w/ darts 
1 
set 
64.00 
64,00 
TOTAL USD 
2,736.85 
Release under our Annual Stores Agreement. Agreement prices apply. 
Purchasing Department 
Nordvik Bulk AS 
Nordvik Bulk AS NVB-26-RO9 
Page 1 of 1

--- page 12 of 38 ---
PURCHASE ORDER 
Petrel Tankers Pte. Ltd. 
8 Shenton Way #21-04, Singapore 068811 
purchasing@petreltankers.sg 
HARRISBURG SHIP SUPPLY CO. 
RECEIVED 
MAY 
13 2026 
04:20 
PM 
vaE 
syMD 
VENDOR: Harrisburg Ship Supply Co., 6120 Harrisburg Blvd, Houston, TX 77011 
P.O. No.: PTIARW/26/0094 
Date: 13 May 2026 
Vessel: MIT PETREL ARROW 
IMO: 9492402 
(tanker) 
Deliver to: Deer Park, Houston Ship Channel (tank terminal) 
ETA/ delivery: 16 May 2026 
Line 
IMPA 
Description 
Qty 
Unit 
Unit price 
Amount 
1 
350311 
Hose, air, rubber, 3/4 in x 20 m, w/ couplings 
2 | Igth 
87.00 
174.00 
2 
652215 
Thermometer, engine, straight, 0-200 C 
6 | pcs 
29.40 
176.40 
3 
812307 
Gasket, spiral wound, 4 in 150# 
20 | pes 
7.85 
157.00 
4 
330518 
Safety harness, full body, w/ lanyard 
pes 
96.00 
384.00 
5 
210608 
Rope, mooring tail, nylon, 11 m 
2} 
pcs 
585.00 
1,170.00 
TOTAL USD 
2,061.40 
Supplementary requisition from vessel. Separate order: do not combine with PT/ARW/26/0093 (provisions). 
Authorized by: 
Purchasing 
Show our order number on all delivery notes and invoices. 
Petrel Tankers Pte. Ltd. PT/ARW/26/0094 
Page 1 of 1

--- page 13 of 38 ---
. 
HARRISBURG 
S 
Request for Quotation 
RG 
SHIP SUPPLY CO. 
Meridian 
Bay 
Tankers 
LLC 
RECEIVED 
leridian 
Bay 
Tankers 
. 
1200 Smith Street, Suite 1640, Houston, TX 77002 
MAY 13 2026 
11:30 AM 
stores@meridianbaytankers.com 
vaE 
syMD 
VENDOR: Harrisburg Ship Supply Co., 6120 Harrisburg Blvd, Houston, TX 77011 
RFQ #: RFQ-26-0418 
IMO: 9247106 
(tanker) 
Date: 05/13/2026 
Deliver to: Deer Park, TX 
Vessel: M/T MERIDIAN BRAZOS 
ETA / delivery: 06/09/2026 
Line 
IMPA 
Description 
Qty 
Unit 
1 
250231 
Paint, epoxy, red brown RAL 30M), 20 Itr set 
20 | set 
2 
250806 
Thinner no. 17, 20 ltr 
8] 
can 
3 
211277 
Rope, polyester, 8-strand 28 mm x 200 m 
coil 
4 
330214 
Fire hose, 2-1/2 in x 15 m, w/ couplings 
10 | Igth 
Ss 
550205 
Detergent, general purpose, 20 Itr 
12 | can 
Please quote best price and availability for the above by May 20, 2026. This is not an order. A purchase order will follow if your 
offer is accepted. 
Authorized by: 
Purchasing 
Show RFQ number on your quotation. 
Meridian Bay Tankers LLC RFQ-26-0418 
Pagelof1

--- page 14 of 38 ---
Tarpon Marine Towing LLC 
1410 Market Street Rd, Channelview, TX 77530 
Purchasing 281-555-0117 
BLANKET RELEASE 
PO./Release: 
26-018-R18 
Date: 
05/13/2026 
Vessel: 
Tug TARPON HAWK 
O.N.: 
1072759 
(tug) 
Deliver to: 
TMT Dock, Old River, Channelview TX 
Deliver by: 
05/14/2026 
Against blanket: 
BPO 26-018 
Supplier 
HARRISBURG SHIP SUPPLY CO. 
RECEIVED 
MAY 
13 
2026 
10:12 
AM 
vaE 
sByYTM 
Harrisburg Ship Supply Co. 
6120 Harrisburg Blvd, Houston, TX 77011 
Line 
Description 
Qty 
Unit 
Unit price 
Amount 
1 
Lube oil filter, spin-on, Cat 1R-1808 
24 
ea 
18.90 
453.60 
2 
Pump impeller kit, 2 in raw water 
2 
ea 
143.00 
286.00 
3 
V-belt, B-75 
6 
ea 
14.25 
85.50 
4 
Gasket sheet, 1/8 in neoprene, 36 x 36 
2 
ea 
52.00 
104,00 
5 
Fender chain, 1/2 in galy, per ft 
80 
ft 
4.35 
348.00 
6 
Deck brush, 10 in, w/ handle 
6 
ea 
12.80 
76.80. 
7 
Life ring, 30 in orange 
2 
ea 
81.00 
162.00. 
TOTAL USD 
1,515.90 
Purchasing Department 
Tarpon Marine Towing LLC

--- page 15 of 38 ---
Danneskov Tankers A/S 
HARRISBURG SHIP SUPPLY CO. 
Sundkrogsgade 14, 2100 Copenhagen 
RECEIVED 
procurement@danneskov.dk 
MAY 
13 
2026 
09:20 
AM 
vaE 
BYTM 
Purchase Order Amendment No. 1 
PO no.: 
DT-26-1187 
Supplier 
Date: 
13-05-2026 
Harrisburg Ship Supply Co. 
Vessel: 
M/T DANNESKOV IDUN 
6120 Harrisburg Blvd, Houston, TX 77011 
IMO: 
9540780 
(tanker) 
Deliver to: 
Texas City, Dock 11 
Delivery date: 
18-05-2026 
Line 
Action 
IMPA 
Description 
Qty 
Unit 
Unit price 
Amount 
12 
DELETE 
812211 
Packing, gland, graphited 12 mm 
4 
kg 
46.00 
184.00 
18 
ADD 
250231 
Paint, epoxy, red brown RAL 3011, 20 ltr set 
2 
set 
221.00 
442.00 
19 
ADD 
330902 
Absorbent pads, oil only, bale 100 
6 
bale 
49.00 
294.00 
20 
ADD 
471012 
Pen, ball point, black, box 50 
2 
box 
11.60 
23.20 
Order total before amendment, USD 
7,412.30 
Deleted 
-184.00 
Added 
759.20 
Revised order total, USD 
7,987.50 
Original order dated 05-05-2026. Ail other lines unchanged. 
Purchasing Department 
Danneskov Tankers A/S 
Danneskov Tankers A/S DT-26-1187 
Page 1of 1

--- page 16 of 38 ---
Danneskov Tankers A/S 
Sundkrogsgade 14, 2100 Copenhagen 
procurement@danneskov.dk 
Purchase Order 
PO no.: 
DT-26-1203 
Date: 
12-05-2026 
Vessel: 
M/T DANNESKOV FREJA 
IMO: 
9702168 
(tanker) 
Deliver to: 
Texas City, Dock 11 
Delivery date: 
21-05-2026 
HARRISBURG SHIP SUPPLY CO. 
RECEIVED 
MAY 13 2026 
07:40 AM 
vaE 
sy TM 
Supplier 
Harrisburg Ship Supply Co. 
6120 Harrisburg Blvd, Houston, TX 77011 
Line 
IMPA 
Description 
Qty 
Unit 
Unit price 
Amount 
1 
250231 
Paint, epoxy, red brown RAL 3011, 20 ltr set 
12 
set 
221.00 
2,652.00 
“2 
250244 
Paint, epoxy, green RAL 6005, 20 ltr set 
6 
set 
221.00 
1,326.00 
3 
250115 
Paint, alkyd, signal red, 20 Itr 
2 
can 
139.00 
278.00 
“4 
250119 
Paint, alkyd, white, 20 ltr 
can 
131.00 
655.00. 
‘5 
250806 
Thinner no. 17, 20 ltr 
6 
can 
97.50 
585.00. 
6 
270134 
Paint brush, flat, 75 mm 
48 
pcs 
4.60 
220.80 
7 
270141 
Paint brush, radiator, 50 mm 
24 
pcs 
410 
98.40 
8 
270818 
Roller cover, 9 in, 1/2 in nap 
100 
pes 
3.25 
325.00 
9 
270825 
Roller frame, 9 in 
15 
pcs 
5.70 
85.50 
“10 
270891 
Paint tray, metal, 9 in 
10 
pcs 
4.95 
49.50 
n 
331022 
Respirator, half mask, w/ A2P3 filters 
6 
pes 
37.80 
226.80 
12 
§90411 
Needle scaler, pneumatic 
pes 
268.00 
536.00 
13 
592043 
Needles for scaler, 3 mm, set of 28 
10 
set 
12.20 
122.00 
TOTAL USD 
7,160.00 
SDS to accompany all paint deliveries. 
Purchasing Department 
Danneskov Tankers A/S 
Danneskov Tankers A/S DT-26-1203 
Page 1of 1

--- page 17 of 38 ---
ORIEL Sup MANAGEMENT LTD. 
HARRISBURG SHIP SUPPLY CO. 
upvilest onelshipey 
Limassol, Cyprus 
RECEIVE D 
MAY 
12 
2026 
03:48 
PM 
vaE 
syTM 
Purchase Order 
Messrs. Harrisburg Ship Supply Co., 6120 Harrisburg Blvd, Houston, TX 77011 
Dear Sirs, kindly supply the undermentioned stores: 
PO Ref.: 
OSM-CRS-0526-07 
Date: 
12-May-2026 
Vessel: 
M/V ORIEL CRESCENT 
IMO: 
9461958 
(bulk carrier) 
Deliver to: 
Houston City Docks, Wharf 31 (Turning Basin) 
ETA / delivery: 
17-May-2026 
Line 
IMPA 
Description 
Qty 
Unit 
Unit price 
Amount 
1 
000108 
Beef, rump, boneless, frozen 
50 | kg 
11.20 
560.00 
2 
000217 
Bacon, sliced, frozen 
15 | kg 
9,20 
138.00 
3 
000231 
Pork sausage, frozen 
20 | kg 
7.35 
147.00 
4 
000301 
| Chicken, whole, frozen 
70 | ke 
3.15 
220.50 
5 
000322 
Lamb leg, bone in, frozen 
25 | kg 
12.60 
315.00 
6 
000402 
Fish fillet, pollock, frozen 
35 | kg 
7.60 
266.00 
7 
000510 
Eggs, large, case of 30 doz 
3 | cs 
78.00 
234.00 
8 
000618 
Cheese, cheddar, block 
15 | kg 
10.40 
156.00 
9 
000625 
Yoghurt, natural, 
1 kg tub 
24 | tub 
485 
116.40 
10 
000715 
Spaghetti, 500 g 
60 | pkt 
145 
87.00 
i 
000801 
Potatoes, fresh 
100 | kg 
135 
135.00 
12 
000804 
Onions, yellow, fresh 
60 | kg 
120 
72.00 
13 
000833 
Lettuce, iceberg, fresh 
24 | hd 
2.30 
55.20 
14 
000905 
Bananas, fresh 
30 | kg 
L75 
52.50 
15 
000911 
Lemons, fresh 
10 | kg 
3.40 
34.00 
16 
oooh 
Tea bags, box of 100 
12 | box 
6.20 
74.40 
7 
001042 
Juice, orange, 1 ltr, ctn of 12 
10 | ctn 
26.40 
264.00 
18 
- 
Cigarettes, Winston, ctn of 10 pkt, in bond 
25 | ctn 
22.50 
562,50 
1 
- 
Whisky, Johnnie Walker Red, 1 ltr, in bond 
6 | btl 
21.00 
126.00 
Oriel Ship Management Ltd. OSM-CRS-0526-07 
Page 1 of 2

--- page 18 of 38 ---
Line 
IMPA 
Description 
Qty 
Unit 
Unit price 
Amount 
20 
- 
Beer, Corona 355 ml, case of 24, in bond 
30 | cs 
21.75 
652.50 
TOTAL USD 
4,268.00 
Bonded stores to be sealed on board in presence of Master. 
For and on behalf of 
Oriel Ship Management Ltd. 
Supply Department 
Oriel Ship Management Ltd. OSM-CRS-0526-07 
Page 2 of 2

--- page 19 of 38 ---
PURCHASE ORDER 
Setonami Kisen Co., Ltd. 
2-1-8 Tenpozan-cho, Imabari, Ehime, Japan 
HARRISBURG SHIP SUPPLY CO. 
RECEIVED 
MAY 12 2026 
11:10 AM 
viaE 
syMD 
VENDOR: Harrisburg Ship Supply Co., 6120 Harrisburg Blvd, Houston, TX 77011 
P/O No.: SKK-2605-031 
Date: 2026/05/12 
Vessel: MiV SETO HARRIER 
IMO: 9459668 
(bulk carrier) 
Deliver to: Port Freeport, Texas 
ETA 
/ delivery: 2026/05/20 
Line 
IMPA 
Description 
Qty 
Unit 
Unit price 
Amount 
1 
211405 
Rope, manila, 3-strand, 16 mm x 200 m 
1| 
coil 
186.00 
186.00 
2 
232475 
Wire rope clip, galv., 16 mm 
40 | pes 
, 
3.10 
124.00 
3 
250211 
Paint, epoxy primer, grey, 20 ltr set 
6 | set 
214.00 
1,284.00 
4 
250803 
Thinner, epoxy, 20 ltr 
4} 
can 
96.00 
384.00 
5 
270522 
Scraper, long handle, 100 mm blade 
10 | pes 
13.40 
134.00 
6 
510201 
Broom, deck, coconut fibre 
12 | pes 
9.85 
118.20 
7 
450602 
Grease, wire rope, 15 kg 
4 | pail 
102.00 
408.00 
8 
490501 
Hinge, brass, 100 mm 
12 | pes 
8.40 
100.80 
9 
610653 
Hammer, ball peen, 2 Ib 
4| 
pes 
19.50 
78.00 
10 
611804 
Wrench, pipe, 450 mm 
2| 
pes 
41.75 
83.50 
11 
650811 
Gauge, pressure, 0-1.0 MPa, 100 mm 
6 | pcs 
33.60 
201.60 
12 
710223 
Pipe, steel, seamless, galv. 50A x 5.5m 
4| 
pcs 
118.00 
472.00 
13 
770304 
Bearing, ball, 6309ZZ 
6 | pes 
24.90 
149.40 
14 
811315 
O-ring assortment kit, metric 
1| 
kit 
67.50 
67.50 
15 
170551 
Ladle, stainless, 8 oz 
3] 
pcs 
9.30 
27.90 
16 
551027 
Descaler, liquid, 25 ltr 
3} 
can 
84.00 
252.00 
17 
150701 
Curtain, port hole, flame retardant 
8] 
pcs 
31.25 
250.00 
18 
471012 
Pen, ball point, black, box 50 
4 | box 
11.60 
46.40 
TOTAL USD 
4,367.30 
Please confirm receipt of this order by return. 
Authorized by: 
Purchasing 
Show our order number on all delivery notes and invoices. 
Setonami Kisen Co. SKK-2605-031 
Page lofi

--- page 20 of 38 ---
Tarpon Marine Towing LLC 
1410 Market Street Rd, Channelview, TX 77530 
Purchasing 281-555-0117 
BLANKET RELEASE 
HARRISBURG SHIP SUPPLY CO. 
RECEIVED 
MAY 
12 
2026 
10:02 
AM 
vaE 
syYTM 
CONFIRMING PHONE ORDER OF 05/11/2026, G. HUDSON - DO NOT DUPLICATE 
P.O. /Release: 
26-018-R17 
Date: 
05/11/2026 
Vessel: 
Tug TARPON EAGLE 
O.N.: 
602629 
(tug) 
Deliver to: 
TMT dock, Old River, Channelview 
Deliver by: 
05/12/2026 
Against blanket: 
BPO 26-018 
Supplier 
Harrisburg Ship Supply Co. 
6120 Harrisburg Blvd, Houston, TX 77011 
Line 
Description 
Qty 
Unit 
Unit price 
Amount 
1 
Grease cartridges, EP-2, moly 
40 
ea 
6.10 
244.00 
2 
Shackles, 1-1/4 galv screw pin 
& 
ea 
38.75 
232.50 
3 
Hyd hose assy 3/4 in x 6 ft, JIC both ends 
2 
ea 
118.40 
236.80 
4 
Nylon line, 2 in dbl braid, 300 ft 
1 
coil 
1,065.00 
1,065.00 
5 
Fuel filter elements, Racor 2020 
12 
ea 
21.85 
262.20 
TOTAL USD 
2,040.50 
Purchasing Department 
Tarpon Marine Towing LLC

--- page 21 of 38 ---
Order Desk 
HARRISBURG SHIP SUPPLY CO, 
RECEIVED 
MAY 
11 2026 
02:05 
PM 
vaE 
syMD 
From: 
Operations <ops@pelicanpointagency.com> 
Sent: 
Monday, May 11, 2026 01:58 PM 
To: 
orders@harrisburgshipsupply.com 
Subject: M/V SETO BREEZE - stores for Galveston, vessel req. $B-045 
Good afternoon, 
As agents only for Owners of M/V SETO BREEZE (IMO 9660528), please supply the following per vessel requisition 
SB-045 dated May 11, 2026. Vessel ETA Galveston, Pier 35/36, May 16. 
6box 
Copy paper, A4, 80 gsm, box of 5 reams 
40 pcs 
Bath towel, white 
10 bag Laundry detergent powder, 5 kg 
3case 
Toilet paper, case 
20 pcs 
Paint roller with cover, 9 inch 
4pcs_ 
Heaving line, 
8 mm x 30 m, with float 
10 pcs 
Safety helmet, white, with chin strap 
72 pcs 
Dry battery, size D, 1.5 V 
PN aN 
WN PE 
Please invoice to: 
Master and Owners of M/V SETO BREEZE 
c/o Setonami Kisen Co., Ltd., Imabari, Japan 
Do not invoice this agency. 
Regards, 
Operations Desk 
Pelican Point Ship Agency LLC, as agents only 
Houston, TX

--- page 22 of 38 ---
PURCHASE ORDER 
San Jacinto Barge & Fleeting, Inc. 
900 Lakeside Dr, Channelview, TX 77530 
281-555-0183 
HARRISBURG SHIP SUPPLY CO. 
RECEIVED 
MAY 
11 2026 
01:10 
PM 
vaE 
syMD 
CONFIRMATION OF VERBAL ORDER - L. FLORES 05/07/2026 
VENDOR: Harrisburg Ship Supply Co., 6120 Harrisburg Blvd, Houston, TX 77011 
PO No.: 26-2291 
Date: 05/07/2026 
Deliver to: SJB fleet office, Channelview 
Required: 05/08/2026 
De 
ptio 
0 
0 
A 
O 
1 
Shackle, 1 in galv, bolt type 
6]ea 
26.40 
158.40 
2 
Wire rope, 1 in IWRC, 35 ft w/ eyes 
2)ea 
192.00 
384.00 
3 
Hard hat, full brim, white 
6]ea 
18.40 
110.40 
4 
Life ring, 24 in, w/ 90 ft line 
3|ea 
88.00 
264.00 
5 
Grease, EP-2, 35 Ib pail 
2/ea 
84.50 
169.00 
TOTAL USD 
1,085.80 
Material already ordered by phone. Please do not ship again. 
Authorized by: 
Purchasing 
Show our order number on all delivery notes and invoices. 
San Jacinto Barge & Fleeting 26-2291 
Page 1 of 1

--- page 23 of 38 ---
PURCHASE ORDER 
HARRISBURG SHIP SUPPLY CO. 
Petrel Tankers Pte. Ltd. 
RECEIVED 
8 Shenton Way #21-04, Singapore 068811 
MAY 
11 2026 
09:15 AM 
purchasing@petreltankers.sg 
vaE 
spyMD 
VENDOR: Harrisburg Ship Supply Co., 6120 Harrisburg Blvd, Houston, TX 77011 
P.O. No.: PTIARW/26/0093 
IMO: 9492402 
(tanker) 
Date: 09 May 2026 
Deliver to: Deer Park, Houston Ship Channel (tank terminal) 
Vessel: MIT PETREL ARROW 
ETA 
/ delivery: 16 May 2026 
Description 
Qty 
Unit 
Unit price 
1 
000105 
Beef, chuck roll, boneless, frozen 
60 | kg 
9.85 
2 
000112 
Beef, ground, 80/20, frozen 
40 | kg 
8.10 
324.00 
3 
000204 
Pork loin, boneless, frozen 
50 | kg 
6.40 
320.00 
4 
000301 
Chicken, whole, frozen 
80 | kg 
3.15 
252.00 
5 
000308 =| Chicken leg quarters, frozen 
60 | kg 
2.35 
141.00 
6 
000402 =| Fish fillet, pollock, frozen 
40 | kg 
7.60 
304.00 
7 
000415 
Shrimp, 31/40, headless, frozen 
20 | kg 
13.90 
278.00 
8 
000510 
Eggs, large, case of 30 doz 
4} 
cs 
78.00 
312.00 
9 
000602 
Milk, UHT, 1 
Itr, ctn of 12 
: 
15 | ctn 
19.80 
297.00 
10 
000611 
Butter, salted, 454 g 
30 | pkt 
4.95 
148.50 
42 
000701 
Rice, jasmine, 25 kg 
12 | bag 
29.50 
354.00 
12 
000709 
Flour, wheat, all purpose, 25 kg 
4 | bag 
18.75 
75.00 
13 
000722 
Noodles, instant, ctn of 30 
20 | ctn 
12.40 
248.00 
14 
000801 
Potatoes, fresh 
75 | kg 
1.35 
101.25 
15 
000804 
| Onions, yellow, fresh 
50 | kg 
1.20 
60.00 
16 
000811 
Cabbage, fresh 
40 | kg 
1.45 
58.00 
17 
000814 
Carrots, fresh 
30 | kg 
1.60 
48.00 
18 
000819 
| Tomatoes, fresh 
25 | kg 
3.10 
77.50 
19 
000826 
Garlic, fresh 
8 | kg 
7.25 
58.00 
20 
000901 
| Apples, fresh 
40 | kg 
2.95 
118.00 
21 
000903 
| Oranges, fresh 
40 | kg 
2.40 
96.00 
22 
001004 
| Coffee, instant, 200 g jar 
24 | jar 
8.65 
207.60 
23 
001021 
| Oil, cooking, vegetable, 17 ltr 
5 | tin 
44.00 
220.00 
24 
001033 
‘| Sugar, white, 25 kg 
2 | bag 
27.50 
55.00 
Petrel Tankers Pte. Ltd. PT/ARW/26/0093 
Page 1 of 2

--- page 24 of 38 ---
Line 
IMPA 
Description 
Qty 
Unit 
Unit price 
Amount 
25 
- 
Cigarettes, Marlboro Red, ctn of 10 pkt, duty free 
30 | ctn 
24.00 
720.00 
26 
- 
Cigarettes, Marlboro Gold, ctn of 10 pkt, duty free 
20 | ctn 
24.00 
480.00 
27 
- 
Beer, Heineken 330 ml can, case of 24, duty free 
40} 
cs 
19.50 
780.00 
28 
§50118 
Laundry powder, 10 kg 
6 | bag 
23.80 
142.80 
29 
530471 
| Toilet paper, roll, case of 96 
4)cs 
52.00 
208.00 
TOTAL USD 
7,074.65 
All duty free items to be delivered sealed, with bonded stores declaration. Frozen goods below -18 C on delivery. 
Authorized by: 
Purchasing 
Show our order number on all delivery notes and invoices. 
Petrel Tankers Pte. Ltd. PT/ARW/26/0093 
Page 2 of 2

--- page 25 of 38 ---
Nordvik Bulk AS 
Strandkaien 18, 5013 Bergen, Norway 
stores@nordvikbulk.no 
STORES RELEASE ORDER 
Release No: 
NVB-26-RO8 
Date: 
10.05.2026 
Vessel: 
M/V NORDVIK TERN 
IMO: 
9268801 
(bulk carrier} 
Deliver to: 
Jacintoport, Houston 
- Berth 2 
ETA 
/ delivery: 
15.05.2026 
Supplier 
HARRISBURG SHIP SUPPLY CO. 
RECEIVED 
MAY 11 2026 
07:52 AM 
viaAE 
sy TM 
Harrisburg Ship Supply Co. 
6120 Harrisburg Blvd, Houston, TX 77011 
Agreement: 
NVB-ASA-2026 
Line 
IMPA 
Description 
Qty 
Unit 
Unit price 
Amount 
1 
232161 
Shackle, bow, screw pin, galv. 25 mm 
12 
pcs 
14.80 
177.60 
2 
211252 
Rope, polypropylene 3-strand 24 mm x 220 m 
2 
coil 
318.00 
636.00 
3 
510614 
Deck scrubbing brush w/ long handle 
10 
pcs 
11.25 
112.50 
4 
270134 
Paint brush, flat, 75 mm 
24 
pcs 
4.60 
110.40 
5 
311054 
Gloves, rubber coated, size L 
60 
prs 
3.95 
237.00 
6 
450607 
Grease, lithium EP-2, 400 g cartridge 
48 
pcs 
5.85 
280.80 
7 
750523 
Valve, globe, cast iron flanged JIS 5K-50A 
2 
pcs 
146.00 
292.00 
8 
811143 
Gasket sheet, non-asbestos 1.5 mm 
3 
sht 
88.50 
265,50 
9 
614081 
Wrench, combination, metric set 8-32 mm 
1 
set 
164.00 
164,00 
10 
792104 
Lamp, fluorescent 18 W G13 
50 
pcs 
3.40 
170.00 
11 
690312 
Bolt w/ nut, hex M16 x 70, galv. 
100 
pcs 
1.35 
135.00 
12 
550205 
Detergent, general purpose, 20 ltr 
4 
can 
41.00 
164.00 
13 
174221 
Glass, drinking, 10 oz 
24 
pcs 
2.15 
51.60 
14 
150231 
Bed sheet, white, single 
30 
pcs 
9.70 
291.00 
TOTAL USD 
3,087.40 
Release under our Annual Stores Agreement. Agreement prices apply. 
Purchasing Department 
Nordvik Bulk AS 
Nordvik Bulk AS NVB-26-RO8 
Page 1 of 1

--- page 26 of 38 ---
05/15/2026 
13:44 
FROM: 
LYNCHBURG DREDGING 
281 
555 
0166 
TO: 
+1 
713 
555 
0142 
P.01/01 
BLANKET RELEASE 
Lynchburg Dredging Co. 
3300 Cedar Bayou Rd, Baytown, TX 77520 
Fax 281-555-0166 
HARRISBURG SHIP SUPPLY CO. 
RECEIVED 
MAY 
15 2026 
01:50 
PM 
viaaF 
syTM 
VENDOR: Harrisburg Ship Supply Co., 6120 Harrisburg Blvd, Houston, TX 77011 
Release No.: LDC-B-2604-10 
Date: 05/15/2026 
Vessel: Dredge LYNCHBURG VI 
O.N.: 761371 
(dredge) 
Deliver to: LDC Yard, Cedar Bayou, Baytown TX 
Required: 05/19/2026 
Against blanket: LDC-B-2604 
Line 
Description 
Qty 
Unit 
Unit price 
Amount 
1 
Grease, EP-2, 35 |b pail 
6] 
ea 
84.50 
507.00 
2 
Flange gasket, 14 in, 1/4 in red rubber 
24 | ea 
19.80 
475.20 
3 
Hex bolt w/ nut, 1-1/8 x 6, gr 5 
120 | ea 
4.95 
594.00 
4 
Pipe nipple, 2 in x 6, sch 80 
12] 
ea 
9.60 
115.20 
5 
Wire rope, 7/8 in 6x36 IWRC, per ft 
250 | ft 
3.72 
930.00 
6 
Coveralls, cotton, navy, L 
8] 
ea 
36.00 
288.00 
TOTAL USD 
2,909.40 
Authorized by: 
Purchasing 
Show our order number on all delivery notes and invoices.

--- page 27 of 38 ---
05/14/2026 
11:22 
FROM: 
VAN 
DER 
MEIJ 
+31 
10 
555 
0127 
Van der Meij Scheepvaart B.V. 
Maasboulevard 120, 3063 NS Rotterdam 
Inkooporder / Purchase Order 
Order no.: 
VM 26-0377 
Date: 
14-05-2026 
Vessel: 
M/V MEI) ROTTERDAM 
IMO: 
9760354 
(general cargo} 
Deliver to: 
Barbours Cut, Morgans Point 
ETA / delivery: 
17-05-2026 
Supplier 
TO: 
+1 
713 
555 
0142 
P.61/01 
HARRISBURG SHIP SUPPLY CO. 
RECEIVED 
MAY 
14 2026 
11:27 
AM 
viaF 
syTM 
Harrisburg Ship Supply Co. 
6120 Harrisburg Blvd, Houston, TX 77011 
Line 
IMPA 
Description 
Qty 
Unit 
Unit price 
Amount 
1 
350118 
Hose, cargo/water, layflat 4 in x 15m 
2 
Igth 
142.00 
284.00 
2 
617502 
Torque wrench, 3/4 in drive 
1 
pes 
236.00 
236.00 
“3 
690817 
Stud bolt, M20 x 120, w/ 2 nuts 
60 
pcs 
3.85 
231.00 
“4 
793211 
Plug, watertight, 32 A 3-pin 
6 
pcs 
46.50 
279.00 
5 
232161 
Shackle, bow, screw pin, galv. 25 mm 
16 
pcs 
14.80 
236.80 
6 
235017 
Lashing chain, 13 mm x 6 m, w/ lever 
10 
set 
88.00 
880.00 
7 
310704 
Coverall, disposable, XL, ctn of 25 
3 
ctn 
71.00 
213.00 
“8 
150234 
Pillow, polyester, w/ case 
20 
pcs 
10.90 
218.00 
9 
530113 
Shower curtain, w/ hooks 
10 
pcs 
12.35 
123.50 
Purchasing Department 
Van der Meij Scheepvaart B.V. 
Van der Meij Scheepvaart B.V. VM 26-0377 
TOTAL USD 
2,701.30 
Page lof1

--- page 28 of 38 ---
05/13/2026 
08:49 
FROM: 
BOSPHOR DENIZCILIK 
+90 
212 
555 
0139 
TO: 
+1 713 
555 
0142 
P.01/01 
HARRISBURG SHIP SUPPLY CO. 
BOSPHOR DENIZCILIK A.S. 
RECEIVED = AM 
RIHTIM CAD. 
NO 62, 
KARAKOY, ISTANBUL 
MAY 13 2026 
08:5 
viaF 
syMD 
SHIP STORES ORDER 
ORDER 
NO 
> 
BP-2026/44 
DATE 
> 
12.05.2026 
VESSEL 
> 
M/V BOSPHOR PRIDE 
IMO 
> 
9656321 
(general cargo) 
DELIVER TO 
> 
GREENS 
BAYOU, 
HOUSTON 
DELIVERY 
> 
16.05.2026 
VENDOR 
: 
HARRISBURG 
SHIP SUPPLY 
CO, 
HOUSTON 
TX 
LN 
IMPA 
DESCRIPTION 
QTY 
UNIT 
1 
450607 
GREASE 
LITHIUM 
EP2 CARTRIDGE 
400 
GR 
24 
PCS 
2 
691140 
SPLIT 
PIN ASSORTMENT, 
STEEL 
2 
BOX 
3 
750811 
VALVE 
GATE 
BRONZE THREADED 
1 
INCH 
4 
PCS 
4 
790512 
CABLE, 
3 
CORE 
2.5 
MM2 
100 
MTR 
5 
871203 
V-BELT 
B-68 
6 
PCS 
6 
230104 
CHAIN 
BLOCK 
2 
TON, 
3 
MTR 
LIFT 
1 
Pcs 
7 
310115 
SAFETY 
SHOES, 
SIZE 
43 
8 
PRS 
8 
170302 
PAN, 
FRYING, 
36 
CM 
2 
PCS 
9 
550314 
BLEACH, 
LIQUID, 
1 GALLON 
12 
BIL 
PRICES AS PER YOUR CURRENT PRICE 
LIST. 
PAYMENT 
BY MASTER 
ON 
DELIVERY. 
Bosphor Denizcilik A.S. 
BP-2026/44 
Page 
1 
of 2

--- page 29 of 38 ---
05/12/2026 
15:58 
FROM: 
TARPON 
MARINE 
281 
555 
0118 
TO: 
+1 
713 
555 
0142 
P.@1/01 
Tarpon Marine Towing LLC 
HARRISBURG SHIP SUPPLY CO. 
1410 Market Street Rd, Channelview, TX 77530 
RECEIVED 
Purchasing 281-555-0117 
MAY 
12 2026 
04:05 
PM 
viaF 
sy TM 
CANCELLATION OF RELEASE 
To: 
Harrisburg Ship Supply Co., Order Desk 
Date: 
05/12/2026 
Release: 
26-018-R16 dated 05/05/2026 
Blanket: 
BPO 26-018 
Tug: 
TARPON OSPREY 
Amount: 
$2,318.40 
Please cancel the above release in full, all 7 lines. Tug is going to the shipyard early and the yard is furnishing the 
material. Nothing has been delivered. 
Credit the full amount back to the blanket. 
Gerald Hudson 
Port Captain

--- page 30 of 38 ---
05/12/2026 
08:00 
FROM: 
HANSE-SUND REEDERET 
Hanse-Sund Reederei GmbH & Co. KG 
Elbchaussee 211, 22605 Hamburg 
Fax +49 40 555 018 22 
BESTELLUNG / PURCHASE ORDER 
Order No: 
HS-4410-26 
Date: 
11.05.2026 
Vessels: 
MV HANSE ELBE, MV HANSE WESER 
+49 
40 
555 01822 
TO: 
+1 
713 
555 
0142 
P.01/01 
HARRISBURG SHIP SUPPLY CO. 
RECEIVED 
MAY 12 2026 
08:05 AM 
viaF 
syTM 
Harrisburg Ship Supply Co. 
6120 Harrisburg Blvd, Houston, TX 77011 
A. 
MV HANSE ELBE 
IMO 9358711 
| 
Barbours Cut Terminal, berth C4 
| 
Delivery 15.05.2026 
Line 
IMPA 
Description 
Qty 
Unit 
Unit price 
Amount 
1 
471251 
Log book, deck, 
1 month 
6 
pcs 
14.20 
85.20 
2 
470113 
Paper, copy, A4, 80 g, box 2500 sht 
8 
box 
39.50 
316.00 
3 
174705 
Plate, dinner, porcelain, 10 in 
36 
pcs 
6.15 
221.40 
4 
190413 
Boiler suit, cotton, orange, size XL 
12 
pes 
34.90 
418.80 
5 
330177 
Lifebuoy, SOLAS, 2.5 kg 
2 
pcs 
78.00 
156.00 
6 
490318 
Padlock, brass, 50 mm, keyed alike 
20 
pcs 
13.75 
275.00 
7 
794018 
Lamp, LED, E27, 10 W 
60 
pcs 
4.10 
246.00 
Subtotal HANSE ELBE USD 
1,718.40 
B. 
MV HANSE WESER 
IMO 9380867 
| 
Bayport Terminal, berth 5 
| 
Delivery 18.05.2026 
Line 
IMPA 
* Description 
Qty 
Unit 
Unit price 
Amount 
1 
471251 
Log book, deck, 
1 month 
6 
pes 
14.20 
85.20 
2 
390212 
First aid refill kit, category C 
1 
set 
212.00 
212.00 
3 
232161 
Shackle, bow, screw pin, galv. 25 mm 
20 
pes 
14.80 
296.00 
4 
270818 
Roller cover, 9 in, 1/2 in nap 
40 
pcs 
3.25 
130.00 
5 
450804 
Penetrating oil, spray, 400 ml 
24 
can 
7.90 
189.60 
Deliver and invoice separately for each vessel. 
Purchasing Department 
Hanse-Sund Reederei 
Hanse-Sund Reederei HS-4410-26 
Subtotal HANSE WESER USD 
912.80 
ORDER TOTAL A+B 
USD 2,631.20 
Page 
1 of 1

--- page 31 of 38 ---
95/11/2026 
10:36 
FROM: 
AEGEOS SHIPMGMT 
+30 
210 
555 
0164 
TO: 
+1 
713 
555 
9142 
P,O01/61 
AEGEOS SHIPMANAGEMENT S.A. 
HARRISBURG SHIP SUPPLY CO. 
97 Akti Miaouli, 185 38 Piraeus, Greece 
RECEIVED 
MAY 
11 2026 
10:41 AM 
vaF 
spyTM 
ORDER FOR STORES 
Messrs. Harrisburg Ship Supply Co., 6120 Harrisburg Blvd, Houston, TX 77011 
Dear Sirs, kindly supply the undermentioned stores: 
Order No: 
KS-118/26 
Date: 
09/05/2026 
Vessel: 
M/V KYMA STAR 
IMO: 
9332042 
(bulk carrier) 
Deliver to: 
City Dock 27, Turning Basin, Houston 
Delivery: 
14/05/2026 
Line 
|| 
IMPA 
Description 
Qty 
Unit 
Unit price 
Amount 
1 
850106 
Welding electrode, mild steel, 3.2 mm, 5 kg 
8 | pkt 
27.40 
219.20 
2 
850463 
Gouging rod, carbon, 8 mm 
50 | pcs 
1.95 
97.50 
3 
630517 
Drill bit, HSS, set 1-13 mm 
1 | set 
86.00 
86.00 
4 
590302 
Grinder, angle, electric 5 in, 110 V 
2 | pes 
94.50 
189.00 
5 
630781 
Cutting disc, 125 mm 
100 | pes 
2.10 
210.00 
6 
730211 
Elbow, 90 deg, galv. threaded 2 in 
12 | pes 
8.85 
106.20 
7 
812211 
Packing, gland, graphited 12 mm 
5 | kg 
46.00 
230.00 
8 
331118 
Extinguisher, dry powder, 6 kg 
4| 
pes 
72.00 
288.00 
9 
232903 
Turnbuckle, hook & eye, 16 mm 
8 | pes 
12.60 
100.80 
10 
250115 
Paint, marine, alkyd, signal red, 20 ltr 
3 | can 
139.00 
417.00 
11 
370204 
Flag, national, U.S.A., 4 ft x 6 ft 
2 | pes 
28.50 
57.00 
TOTAL USD 
2,000.70 
Ordered by Master. Invoice to Owners, Piraeus. 
For and on behalf of 
Aegeos Shipmanagement S.A. 
Supply Department 
Aegeos Shipmanagement S.A. KS-118/26 
Page 
1 of 1

--- page 32 of 38 ---
Harrisburg Ship Supply Co. 
HARRISBURG SHIP SUPPLY CO. 
6120 Harrisburg Blvd, Houston, TX 77011 
RECEIVED 
Order Desk 713-555-0140 
MAY 
15 
2026 
09:35 
AM 
PHONE / COUNTER ORDER 
slip 4475 
viaP 
sy TM 
Phone 
L] Counter 
Customer 
. 
. 
Caller 
/ Name 
Tarpon Marine Towing 
Gerald Hudson 
Vessel 
/ Job 
Customer PO No. 
Tug Tarpon Eagle 
none - verbal 
Deliver to 
Wanted 
TMT dock, Old River, Channelview 
Mon 5/18 
Qty 
Unit 
Item 
Price 
Amount 
4 
ea 
| Epoxy primer, gray, 5gal kit 
48 
ea 
| Roller covers, 9 in, 1/2 nap 
12 
pr 
| Respirator cartridges, OV/P100, pair 
TOTAL 
Notes 
Haul-out job. NOT on the blanket. PO 
to follow.

--- page 33 of 38 ---
Harrisburg Ship Supply Co. 
HARRISBURG SHIP SUPPLY CO. 
6120 Harrisburg Blvd, Houston, TX 77011 
RECEIVED 
Order Desk 713-555-0140 
MAY 
13 2026 
01:35 
PM 
PHONE / COUNTER ORDER 
sip 4474 
viaP 
syTM 
Phone 
O Counter 
Customer 
Caller 
/ Name 
Morgans Point Maritime Agency 
Josiah Espinoza 
Vessel / Job 
Customer PO No. 
MV Luzon Crest 
none - verbal 
Deliver to 
Wanted 
Bolivar Roads anch, - launch 0900 Thu 
Thu 5/14 
Qty 
Unit 
Item 
Price 
Amount 
60 
cs 
| Drinking water, 16 oz btl, case of 24 
4 
bx, 
| Fresh fruit: apples & oranges, 40 lb box 
25 
| 
ctn | Cigarettes, Marlboro Red, duty free 
TOTAL 
Notes 
Bill Morgans Point Agency, not owners. PO later.

--- page 34 of 38 ---
Harrisburg Ship Supply Co. 
6120 Harrisburg Blvd, Houston, TX 77011 
Order Desk 713-555-0140 
PHONE / COUNTER ORDER 
ésiip 4473 
[_] Phone 
Counter 
HARRISBURG SHIP SUPPLY CO. 
RECEIVED 
MAY 12 2026 
01:22 PM 
viaW 
syMD 
Customer 
San Jacinto Barge ey Fleeting 
Caller 
/ Name 
Counter - $9B yard driver 
Vessel / Job 
Customer PO No. 
-- (yard) 
26-2304 
Deliver to 
Wanted 
Will call 
Tue 5/12 
Qty 
Unit 
Item 
Price 
Amount 
8 
ea 
| Shackle, 1 in galv, bolt type 
26.40| 

… (the rest is in the original file)
```

## Order\_Register\_2026.xlsx

[Open the file](inputs/Order_Register_2026.xlsx) · Excel workbook, 86 KB

**Sheet: Register**

| HARRISBURG SHIP SUPPLY CO.  -  ORDER REGISTER 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Post per OD-04. One row per order number. Item lines by department in columns K-O. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Order No | Date Rec'd | Time | Via | Rec'd By | Acct | Bill To | Vessel | Cust PO / Req No | PO Date | PROV | BOND | CABIN | DECK | ENG | Total Lines |
| H26-0001 | 2026-01-02 | 08:27 | E | TM | MBT | Meridian Bay Tankers LLC | MERIDIAN COLORADO | MB-10615 | 2026-01-01 | 13 | 4 | 4 |   |   | 21 |
| H26-0002 | 2026-01-05 | 08:21 | M | TM | GBT | Greens Bayou Bulk Terminal LP | SHORE | 0018714 | 2026-01-01 |   |   | 3 | 6 | 3 | 12 |
| H26-0003 | 2026-01-05 | 08:24 | P | MD | SJB | San Jacinto Barge &amp; Fleeting, Inc. | SHORE | 26-2217 | 2026-01-05 |   |   | 1 | 4 | 1 | 6 |
| H26-0004 | 2026-01-05 | 08:39 | F | MD | BOS | Bosphor Denizcilik A.S. | BOSPHOR PRIDE | BP-2026/03 | 2026-01-05 |   |   | 3 | 5 | 5 | 13 |
| H26-0005 | 2026-01-05 | 09:06 | E | MD | PTR | Petrel Tankers Pte. Ltd. | PETREL ARROW | PT/ARW/26/0013 | 2026-01-05 |   |   | 5 | 3 | 9 | 17 |
| H26-0006 | 2026-01-05 | 10:09 | E | TM | MBT | Meridian Bay Tankers LLC | MERIDIAN TRINITY | MB-10628 | 2026-01-05 | 17 | 2 | 2 | 4 | 7 | 32 |
| H26-0007 | 2026-01-05 | 10:17 | E | TM | DAN | Danneskov Tankers A/S | DANNESKOV THYRA | DT-26-1026 | 2026-01-03 | 14 | 2 | 4 | 7 | 2 | 29 |
| H26-0008 | 2026-01-05 | 12:07 | E | MD | PTR | Petrel Tankers Pte. Ltd. | PETREL SABRE | PT/SBR/26/0017 | 2026-01-04 |   |   |   | 2 | 9 | 11 |
| H26-0009 | 2026-01-05 | 16:43 | E | TM | BOS | Bosphor Denizcilik A.S. | BOSPHOR PRIDE | BP-2026/06 | 2026-01-05 | 8 | 2 | 4 | 2 | 5 | 21 |
| H26-0010 | 2026-01-05 | 16:56 | E | LM | PTR | Petrel Tankers Pte. Ltd. | PETREL ARROW | PT/ARW/26/0020 | 2026-01-03 | 20 | 2 | 4 | 7 | 4 | 37 |
| H26-0011 | 2026-01-06 | 10:35 | E | MD | JOF | Jacinto Offshore Boats LLC | JACINTO RANGER | J26-102 | 2026-01-05 |   |   |   | 3 | 5 | 8 |
| H26-0012 | 2026-01-06 | 13:31 | E | MD | SKK | Setonami Kisen Co., Ltd. | SETO BREEZE | SKK-2601-007 | 2026-01-06 |   |   | 1 | 7 | 5 | 13 |
| H26-0013 | 2026-01-06 | 14:07 | E | TM | MBT | Meridian Bay Tankers LLC | MERIDIAN COLORADO | MB-10638 | 2026-01-05 |   |   | 4 | 3 | 7 | 14 |
| H26-0014 | 2026-01-06 | 16:09 | E | TM | HSM | Hanse-Sund Reederei GmbH &amp; Co. KG | HANSE ELBE | HS-4315-26 | 2026-01-06 |   |   | 3 | 6 | 5 | 14 |
| H26-0015 | 2026-01-07 | 11:52 | F | MD | AEG | Aegeos Shipmanagement S.A. | KYMA SPIRIT | KP-010/26 | 2026-01-06 |   |   | 3 | 9 | 5 | 17 |
| H26-0016 | 2026-01-07 | 12:47 | P | TM | MPA | Morgans Point Maritime Agency | LUZON CREST | MPA-26-023 | 2026-01-07 | 9 | 3 | 2 | 8 | 8 | 30 |
| H26-0017 | 2026-01-07 | 14:57 | F | MD | ORI | Oriel Ship Management Ltd. | ORIEL CRESCENT | OSM-CRS-0126-01 | 2026-01-06 |   |   | 4 | 2 | 5 | 11 |
| H26-0018 | 2026-01-08 | 08:11 | E | TM | VDM | Van der Meij Scheepvaart B.V. | MEIJ ROTTERDAM | VM 26-0120 | 2026-01-07 | 14 |   | 4 | 7 | 6 | 31 |
| H26-0019 | 2026-01-08 | 08:17 | E | MD | NVB | Nordvik Bulk AS | NORDVIK GANNET | NVB-26-R01 | 2026-01-08 |   |   | 1 | 6 | 3 | 10 |
| H26-0020 | 2026-01-08 | 08:18 | E | TM | VDM | Van der Meij Scheepvaart B.V. | MEIJ ROTTERDAM | VM 26-0131 | 2026-01-07 | 26 | 4 | 4 |   |   | 34 |
| H26-0021 | 2026-01-08 | 16:43 | E | TM | CBR | Corvo Bulk &amp; Reefer Lda. | CORVO DOURO | CBR/26/120 | 2026-01-08 |   |   |   | 9 | 5 | 14 |
| H26-0022 | 2026-01-08 | 16:45 | E | MD | BOS | Bosphor Denizcilik A.S. | BOSPHOR PRIDE | BP-2026/10 | 2026-01-08 |   |   | 1 | 4 | 3 | 8 |
| H26-0023 | 2026-01-09 | 07:05 | E | TM | MBT | Meridian Bay Tankers LLC | MERIDIAN COLORADO | MB-10650 | 2026-01-09 | 21 | 3 | 3 |   |   | 27 |
| H26-0024 | 2026-01-09 | 08:53 | E | TM | CBR | Corvo Bulk &amp; Reefer Lda. | CORVO MINHO | CBR/26/125 | 2026-01-09 |   |   | 1 | 5 | 2 | 8 |
| H26-0025 | 2026-01-09 | 09:54 | E | MD | BOS | Bosphor Denizcilik A.S. | BOSPHOR PRIDE | BP-2026/13 | 2026-01-08 | 10 | 1 | 1 |   |   | 12 |
| H26-0026 | 2026-01-09 | 14:34 | E | MD | SJB | San Jacinto Barge &amp; Fleeting, Inc. | SHORE | 26-2219 | 2026-01-07 |   |   |   | 6 | 2 | 8 |
| H26-0027 | 2026-01-09 | 15:35 | E | LM | PTR | Petrel Tankers Pte. Ltd. | PETREL SABRE | PT/SBR/26/0022 | 2026-01-09 |   |   | 5 | 2 | 5 | 12 |
| H26-0028 | 2026-01-12 | 08:31 | E | MD | ORI | Oriel Ship Management Ltd. | ORIEL HARP | OSM-HRP-0126-01 | 2026-01-12 |   |   |   | 5 | 4 | 9 |
| H26-0029 | 2026-01-12 | 13:39 | W | MD | SJB | San Jacinto Barge &amp; Fleeting, Inc. | SHORE | 26-2222 | 2026-01-11 |   |   |   | 3 | 6 | 9 |
| H26-0030 | 2026-01-12 | 13:54 | E | TM | TMT | Tarpon Marine Towing LLC | TARPON OSPREY | T-4411 | 2026-01-11 |   |   |   | 2 | 1 | 3 |
| H26-0031 | 2026-01-12 | 14:24 | E | TM | ORI | Oriel Ship Management Ltd. | ORIEL DELTA | OSM-DLT-0126-01 | 2026-01-12 |   |   | 3 | 5 | 7 | 15 |
| H26-0032 | 2026-01-12 | 16:44 | E | TM | JOF | Jacinto Offshore Boats LLC | JACINTO SCOUT | J26-105 | 2026-01-12 |   |   | 1 | 6 | 2 | 9 |
| H26-0033 | 2026-01-13 | 08:16 | E | TM | SKK | Setonami Kisen Co., Ltd. | SETO BREEZE | SKK-2601-009 | 2026-01-13 | 8 |   | 5 | 5 | 5 | 23 |
| H26-0034 | 2026-01-13 | 09:48 | E | TM | TMT | Tarpon Marine Towing LLC | TARPON KESTREL | T-4415 | 2026-01-13 |   |   |   | 3 | 1 | 4 |
| H26-0035 | 2026-01-13 | 10:01 | F | MD | SKK | Setonami Kisen Co., Ltd. | SETO HARRIER | SKK-2601-015 | 2026-01-13 |   |   | 2 | 2 | 3 | 7 |
| H26-0036 | 2026-01-13 | 10:17 | P | MD | LDC | Lynchburg Dredging Co. | LYNCHBURG VI | VERBAL/Cole |   |   |   |   | 2 | 1 | 3 |
| H26-0037 | 2026-01-13 | 15:23 | P | MD | SJB | San Jacinto Barge &amp; Fleeting, Inc. | SHORE | 26-2225 | 2026-01-13 |   |   |   | 4 | 1 | 5 |
| H26-0038 | 2026-01-13 | 15:26 | F | MD | CBR | Corvo Bulk &amp; Reefer Lda. | CORVO DOURO | CBR/26/132 | 2026-01-13 | 25 | 1 | 1 |   |   | 27 |
| H26-0039 | 2026-01-13 | 15:30 | E | TM | CBR | Corvo Bulk &amp; Reefer Lda. | CORVO DOURO | CBR/26/138 | 2026-01-12 | 20 | 3 |   |   |   | 23 |
| H26-0040 | 2026-01-14 | 09:12 | E | TM | PTR | Petrel Tankers Pte. Ltd. | PETREL ARROW | PT/ARW/26/0026 | 2026-01-12 | 21 | 1 |   |   |   | 22 |
| H26-0041 | 2026-01-14 | 14:05 | E | TM | BOS | Bosphor Denizcilik A.S. | BOSPHOR PRIDE | BP-2026/17 | 2026-01-13 | 23 | 3 | 3 |   | 2 | 31 |
| H26-0042 | 2026-01-14 | 14:43 | W | MD | BCS | Buffalo Bayou Stevedores, Inc. | SHORE | BBS 50216 | 2026-01-14 |   |   |   | 6 |   | 6 |
| H26-0043 | 2026-01-14 | 14:54 | E | TM | ORI | Oriel Ship Management Ltd. | ORIEL HARP | OSM-HRP-0126-02 | 2026-01-14 | 21 |   | 4 |   |   | 25 |
| H26-0044 | 2026-01-15 | 08:13 | E | TM | BCS | Buffalo Bayou Stevedores, Inc. | SHORE | BBS 50223 | 2026-01-15 |   |   | 2 | 6 | 2 | 10 |
| H26-0045 | 2026-01-15 | 11:37 | E | TM | PTR | Petrel Tankers Pte. Ltd. | PETREL SABRE | PT/SBR/26/0030 | 2026-01-15 | 12 | 1 | 4 | 4 | 2 | 23 |
| H26-0046 | 2026-01-15 | 13:02 | E | MD | LDC | Lynchburg Dredging Co. | LYNCHBURG VI | LDC-B-2604-01 | 2026-01-13 |   |   | 2 | 4 | 4 | 10 |
| H26-0047 | 2026-01-15 | 14:12 | E | TM | SKK | Setonami Kisen Co., Ltd. | SETO BREEZE | SKK-2601-017 | 2026-01-13 | 8 | 3 | 1 |   |   | 12 |
| H26-0048 | 2026-01-15 | 14:38 | F | TM | JOF | Jacinto Offshore Boats LLC | JACINTO SCOUT | J26-109 | 2026-01-14 |   |   |   | 1 | 6 | 7 |
| H26-0049 | 2026-01-15 | 16:47 | E | TM | TMT | Tarpon Marine Towing LLC | TARPON EAGLE | T-4417 | 2026-01-15 |   |   |   | 3 | 7 | 10 |
| H26-0050 | 2026-01-16 | 08:04 | W | MD | GCL | Gulf Coast Launch Service LLC | BOLIVAR RUNNER | GL-303 | 2026-01-15 |   |   |   | 4 | 4 | 8 |
| H26-0051 | 2026-01-16 | 09:41 | E | TM | TMT | Tarpon Marine Towing LLC | TARPON OSPREY | 26-018-R01 | 2026-01-15 |   |   |   | 3 | 4 | 7 |
| H26-0052 | 2026-01-16 | 11:34 | P | TM | TMT | Tarpon Marine Towing LLC | TARPON KESTREL | T-4420 | 2026-01-16 |   |   |   | 3 | 5 | 8 |
| H26-0053 | 2026-01-19 | 07:46 | E | MD | GCL | Gulf Coast Launch Service LLC | BOLIVAR RUNNER | GL-307 | 2026-01-19 |   |   |   | 4 | 1 | 5 |
| H26-0054 | 2026-01-19 | 10:04 | F | TM | JOF | Jacinto Offshore Boats LLC | JACINTO RANGER | J26-112 | 2026-01-19 |   |   |   | 3 | 3 | 6 |
| H26-0055 | 2026-01-19 | 14:24 | P | MD | SJB | San Jacinto Barge &amp; Fleeting, Inc. | SHORE | 26-2227 | 2026-01-19 |   |   |   | 4 | 4 | 8 |
| H26-0056 | 2026-01-20 | 11:57 | F | TM | JOF | Jacinto Offshore Boats LLC | JACINTO SCOUT | J26-115 | 2026-01-20 |   |   |   | 5 | 7 | 12 |
| H26-0057 | 2026-01-20 | 13:06 | E | MD | PPA | Pelican Point Ship Agency LLC | STRAND VIKING | PPA-26-062 | 2026-01-20 |   |   | 1 | 6 | 6 | 13 |

… (397 more rows and more columns in the original file)

**Sheet: Blanket NVB**

| Nordvik Bulk AS  -  Annual Stores Agreement NVB-ASA-2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Agreement No | NVB-ASA-2026 |   |   |   |   |   |   |
| Period | 1/1/2026 - 12/31/2026 |   |   |   |   |   |   |
| Limit (USD) | 85000 |   |   |   |   |   |   |
| Scope | All Nordvik Bulk vessels, Texas ports |   |   |   |   |   |   |
| Date Rec'd | Order No | Release No | Vessel | Type | Amount (USD) | Balance (USD) | Posted By |
| 2026-01-01 |   |   |   | OPEN |   | 85000 |   |
| 2026-01-08 | H26-0019 | NVB-26-R01 | NORDVIK GANNET | REL | 1734.87 | 83265.1 | LM |
| 2026-01-30 | H26-0103 | NVB-26-R02 | NORDVIK SKUA | REL | 2797.11 | 80468 | LM |
| 2026-02-09 | H26-0137 | NVB-26-R03 | NORDVIK TERN | REL | 4069.23 | 76398.8 | LM |
| 2026-03-05 | H26-0220 | NVB-26-R04 | NORDVIK GANNET | REL | 3854.72 | 72544.1 | LM |
| 2026-03-17 | H26-0263 | NVB-26-R05 | NORDVIK GANNET | REL | 2678.91 | 69865.2 | MB |
| 2026-04-08 | H26-0339 | NVB-26-R06 | NORDVIK EIDER | REL | 3998.74 | 65866.4 | LM |
| 2026-04-27 | H26-0408 | NVB-26-R07 | NORDVIK TERN | REL | 2484.23 | 63382.2 | LM |

**Sheet: Blanket TMT**

| Tarpon Marine Towing LLC  -  Blanket Purchase Order BPO 26-018 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Agreement No | BPO 26-018 |   |   |   |   |   |   |
| Period | 1/1/2026 - 12/31/2026 |   |   |   |   |   |   |
| Limit (USD) | 60000 |   |   |   |   |   |   |
| Scope | Tugs, deck and engine stores |   |   |   |   |   |   |
| Date Rec'd | Order No | Release No | Vessel | Type | Amount (USD) | Balance (USD) | Posted By |
| 2026-01-01 |   |   |   | OPEN |   | 60000 |   |
| 2026-01-16 | H26-0051 | 26-018-R01 | TARPON OSPREY | REL | 1074.86 | 58925.1 | LM |
| 2026-01-21 | H26-0065 | 26-018-R02 | TARPON HAWK | REL | 1791.81 | 57133.3 | LM |
| 2026-01-30 | H26-0104 | 26-018-R03 | TARPON OSPREY | REL | 1324.94 | 55808.4 | LM |
| 2026-02-13 | H26-0147 | 26-018-R04 | TARPON KESTREL | REL | 798.53 | 55009.9 | LM |
| 2026-02-13 | H26-0152 | 26-018-R05 | TARPON KESTREL | REL | 799.68 | 54210.2 | LM |
| 2026-02-19 | H26-0176 | 26-018-R06 | TARPON OSPREY | REL | 1224.07 | 52986.1 | LM |
| 2026-02-20 | H26-0176 | 26-018-R06 | TARPON OSPREY | ADJ | 187.6 | 52798.5 | LM |
| 2026-02-25 | H26-0187 | 26-018-R07 | TARPON EAGLE | REL | 1618.77 | 51179.7 | LM |
| 2026-03-06 | H26-0218 | 26-018-R08 | TARPON OSPREY | REL | 1052.99 | 50126.8 | LM |
| 2026-03-17 | H26-0267 | 26-018-R09 | TARPON EAGLE | REL | 1687.32 | 48439.4 | MB |
| 2026-03-20 | H26-0277 | 26-018-R10 | TARPON EAGLE | REL | 1130.67 | 47308.8 | MB |
| 2026-03-27 | H26-0305 | 26-018-R11 | TARPON OSPREY | REL | 1037.19 | 46271.6 | LM |
| 2026-04-02 | H26-0322 | 26-018-R12 | TARPON HAWK | REL | 535.85 | 45735.7 | LM |
| 2026-04-03 | H26-0327 | 26-018-R13 | TARPON EAGLE | REL | 1211.34 | 44524.4 | LM |
| 2026-04-07 | H26-0333 | 26-018-R14 | TARPON HAWK | REL | 2381.02 | 42143.4 | LM |
| 2026-04-14 | H26-0363 | 26-018-R15 | TARPON HAWK | REL | 1919.28 | 40224.1 | LM |
| 2026-05-05 | H26-0436 | 26-018-R16 | TARPON OSPREY | REL | 2318.4 | 37905.7 | LM |

**Sheet: Blanket LDC**

| Lynchburg Dredging Co.  -  Blanket Purchase Order LDC-B-2604 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Agreement No | LDC-B-2604 |   |   |   |   |   |   |
| Period | 1/1/2026 - 12/31/2026 |   |   |   |   |   |   |
| Limit (USD) | 40000 |   |   |   |   |   |   |
| Scope | Dredges and attendant plant |   |   |   |   |   |   |
| Date Rec'd | Order No | Release No | Vessel | Type | Amount (USD) | Balance (USD) | Posted By |
| 2026-01-01 |   |   |   | OPEN |   | 40000 |   |
| 2026-01-15 | H26-0046 | LDC-B-2604-01 | LYNCHBURG VI | REL | 1864.53 | 38135.5 | LM |
| 2026-01-21 | H26-0067 | LDC-B-2604-02 | LYNCHBURG VI | REL | 1212.92 | 36922.6 | LM |
| 2026-01-29 | H26-0099 | LDC-B-2604-03 | LYNCHBURG VI | REL | 2056.36 | 34866.2 | LM |
| 2026-03-13 | H26-0249 | LDC-B-2604-04 | LYNCHBURG VI | REL | 1269.95 | 33596.2 | LM |
| 2026-03-13 | H26-0249 | LDC-B-2604-04 | LYNCHBURG VI | CANX | -1269.95 | 34866.2 | LM |
| 2026-03-20 | H26-0274 | LDC-B-2604-05 | LYNCHBURG IV | REL | 344.45 | 34521.7 | MB |
| 2026-03-20 | H26-0276 | LDC-B-2604-06 | LYNCHBURG VI | REL | 2597.85 | 31923.9 | MB |
| 2026-04-14 | H26-0362 | LDC-B-2604-07 | CEDAR POINT | REL | 686.17 | 31237.7 | LM |
| 2026-04-21 | H26-0388 | LDC-B-2604-08 | LYNCHBURG VI | REL | 1524.65 | 29713.1 | LM |
| 2026-05-01 | H26-0428 | LDC-B-2604-09 | LYNCHBURG IV | REL | 2628.15 | 27084.9 | LM |

**Sheet: Vessels**

| Vessel | IMO / O.N. | Type | Acct | First Order No | Added |
|---|---|---|---|---|---|
| BOLIVAR RUNNER | O.N. 758118 | launch | GCL | H25-0379 |   |
| BOSPHOR PRIDE | IMO 9656321 | general cargo | BOS | H21-0557 |   |
| CEDAR POINT | O.N. 1049758 | survey boat | LDC | H24-1045 |   |
| CORVO DOURO | IMO 9401946 | bulk carrier | CBR | H21-0563 |   |
| CORVO MINHO | IMO 9526318 | reefer | CBR | H22-0045 |   |
| DANNESKOV FREJA | IMO 9702168 | tanker | DAN | H21-0543 |   |
| DANNESKOV IDUN | IMO 9540780 | tanker | DAN | H21-1151 |   |
| DANNESKOV THYRA | IMO 9279501 | tanker | DAN | H25-0348 |   |
| HANSE ELBE | IMO 9358711 | container ship | HSM | H21-0431 |   |
| HANSE TRAVE | IMO 9249075 | container ship | HSM | H25-0938 |   |
| HANSE WESER | IMO 9380867 | container ship | HSM | H25-0725 |   |
| JACINTO RANGER | O.N. 622618 | offshore supply | JOF | H24-0168 |   |
| JACINTO SCOUT | O.N. 1183499 | crew boat | JOF | H25-0178 |   |
| KYMA DAWN | IMO 9567805 | bulk carrier | AEG | H22-1047 |   |
| KYMA GLORY | IMO 9827346 | bulk carrier | AEG | H22-0514 |   |
| KYMA SPIRIT | IMO 9278507 | general cargo | AEG | H25-0151 |   |
| KYMA STAR | IMO 9332042 | bulk carrier | AEG | H25-1119 |   |
| LUZON CREST | IMO 9288540 | bulk carrier | MPA | H23-1214 |   |
| LYNCHBURG IV | O.N. 1237008 | dredge | LDC | H21-0784 |   |
| LYNCHBURG VI | O.N. 761371 | dredge | LDC | H25-1200 |   |
| MARIGOT BAY | IMO 9281310 | reefer | BRA | H24-0408 |   |
| MEIJ ROTTERDAM | IMO 9760354 | general cargo | VDM | H22-0188 |   |
| MERIDIAN BRAZOS | IMO 9247106 | tanker | MBT | H22-0884 |   |
| MERIDIAN COLORADO | IMO 9889461 | tanker | MBT | H21-1209 |   |
| MERIDIAN TRINITY | IMO 9565596 | tanker | MBT | H24-0920 |   |
| NORDVIK EIDER | IMO 9889930 | bulk carrier | NVB | H25-0630 |   |
| NORDVIK GANNET | IMO 9484015 | bulk carrier | NVB | H22-0722 |   |
| NORDVIK SKUA | IMO 9291482 | bulk carrier | NVB | H22-0196 |   |
| NORDVIK TERN | IMO 9268801 | bulk carrier | NVB | H23-0650 |   |
| ORIEL CRESCENT | IMO 9461958 | bulk carrier | ORI | H22-0495 |   |
| ORIEL DELTA | IMO 9766190 | tanker | ORI | H24-1020 |   |
| ORIEL HARP | IMO 9517276 | bulk carrier | ORI | H24-0617 |   |
| PELICAN RUNNER | O.N. 1131646 | launch | GCL | H21-0281 |   |
| PETREL ARROW | IMO 9492402 | tanker | PTR | H23-1036 |   |
| PETREL LANCE | IMO 9256743 | tanker | PTR | H24-1024 |   |
| PETREL SABRE | IMO 9521265 | tanker | PTR | H25-0833 |   |
| SETO BREEZE | IMO 9660528 | bulk carrier | SKK | H25-0102 |   |
| SETO HARRIER | IMO 9459668 | bulk carrier | SKK | H22-1103 |   |
| SETO PIONEER | IMO 9237838 | car carrier | SKK | H22-1228 |   |
| STOREGGA | IMO 9637636 | bulk carrier | BRA | H21-0772 |   |
| STRAND VIKING | IMO 9314624 | car carrier | PPA | H21-0930 |   |
| TARPON EAGLE | O.N. 602629 | tug | TMT | H24-0736 |   |
| TARPON FALCON | O.N. 902556 | tug | TMT | H21-0464 |   |
| TARPON HAWK | O.N. 1072759 | tug | TMT | H23-0588 |   |
| TARPON KESTREL | O.N. 994980 | tug | TMT | H25-0910 |   |
| TARPON OSPREY | O.N. 916728 | tug | TMT | H21-0114 |   |
| VISAYAN CREST | IMO 9885506 | bulk carrier | MPA | H26-0060 | 2026-01-26 |
| MEIJ DORDRECHT | IMO 9537680 | general cargo | VDM | H26-0096 | 2026-02-02 |
| CALA FIGUERA | IMO 9300544 | general cargo | PPA | H26-0113 | 2026-02-09 |
| BOSPHOR LALE | IMO 9774472 | general cargo | BOS | H26-0326 | 2026-04-06 |

**Sheet: Accounts**

| Acct | Name | Location | Type | Terms | Blanket |
|---|---|---|---|---|---|
| AEG | Aegeos Shipmanagement S.A. | Piraeus, Greece | Manager | Net 30 |   |
| BCS | Buffalo Bayou Stevedores, Inc. | Houston, TX | Shore | Net 30 |   |
| BOS | Bosphor Denizcilik A.S. | Istanbul, Turkiye | Owner | Cash on delivery |   |
| BRA | Bolivar Roads Agencies, Inc. | Galveston, TX | Agent | Net 15 |   |
| CBR | Corvo Bulk &amp; Reefer Lda. | Lisbon, Portugal | Owner | Net 30 |   |
| DAN | Danneskov Tankers A/S | Copenhagen, Denmark | Owner | Net 45 |   |
| GBT | Greens Bayou Bulk Terminal LP | Houston, TX | Shore | Net 30 |   |
| GCL | Gulf Coast Launch Service LLC | Galveston, TX | Owner | Net 15 |   |
| HSM | Hanse-Sund Reederei GmbH &amp; Co. KG | Hamburg, Germany | Manager | Net 30 |   |
| JOF | Jacinto Offshore Boats LLC | Freeport, TX | Owner | Net 30 |   |
| LDC | Lynchburg Dredging Co. | Baytown, TX | Owner | Net 30 | LDC-B-2604 |
| MBT | Meridian Bay Tankers LLC | Houston, TX | Owner | Net 30 |   |
| MPA | Morgans Point Maritime Agency | La Porte, TX | Agent | Net 15 |   |
| NVB | Nordvik Bulk AS | Bergen, Norway | Owner | Net 45 | NVB-ASA-2026 |
| ORI | Oriel Ship Management Ltd. | Limassol, Cyprus | Manager | Net 30 |   |
| PPA | Pelican Point Ship Agency LLC | Houston, TX | Agent | Net 15 |   |
| PTR | Petrel Tankers Pte. Ltd. | Singapore | Owner | Net 45 |   |
| SJB | San Jacinto Barge &amp; Fleeting, Inc. | Channelview, TX | Shore | Net 30 |   |
| SKK | Setonami Kisen Co., Ltd. | Imabari, Japan | Owner | Net 45 |   |
| TMT | Tarpon Marine Towing LLC | Channelview, TX | Owner | Net 30 | BPO 26-018 |
| VDM | Van der Meij Scheepvaart B.V. | Rotterdam, Netherlands | Owner | Net 30 |   |

**Sheet: Codes**

| Field | Code | Meaning |
|---|---|---|
| Via | E | E-mail |
| Via | F | Fax |
| Via | P | Phone |
| Via | M | Mail |
| Via | W | Walk-in / counter |
| Deliver To | TB | Turning Basin / Houston City Docks |
| Deliver To | BCC | Barbours Cut Terminal, Morgans Point |
| Deliver To | BPT | Bayport Terminal, Seabrook |
| Deliver To | JAC | Jacintoport / Care Terminal |
| Deliver To | GRN | Greens Bayou docks |
| Deliver To | DPK | Deer Park tank terminals |
| Deliver To | BTN | Baytown / Cedar Bayou |
| Deliver To | CHV | Channelview / Old River fleets and docks |
| Deliver To | TXC | Texas City docks |
| Deliver To | GAL | Galveston piers |
| Deliver To | FPT | Port Freeport |
| Deliver To | ANC | Bolivar Roads and offshore anchorages, by launch |
| Deliver To | WC | Will call, our counter |
| Status | OPEN | On order, not fully delivered |
| Status | PART | Part delivered (Dispatch sets) |
| Status | DELVD | Delivered, signed note in (Dispatch sets) |
| Status | CANX | Cancelled by customer |
| Papers | ORIG | First paper received for the order |
| Papers | C1, C2 | Confirmation of an order already received |
| Papers | A1, A2 | Amendment / revision |
| Papers | X1 | Cancellation |
| Papers | N1, N2 | Notice: change of date, berth or delivery point |
| Papers | D1, D2 | Second copy of a paper already on file |

**Sheet: Batch Log**

| Week Ending | Scan File | Pages in Scan | New Orders | First No | Last No | Item Lines, New Orders | Order Value, New Orders (USD) | Follow-up Papers | Not Orders | Posted By | Posted |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-01-09 | OrderDesk\_Scan\_WE\_2026-01-09.pdf | 42 | 27 | H26-0001 | H26-0027 | 470 | 80960.9 | 4 | 3 | LM | 2026-01-12 |
| 2026-01-16 | OrderDesk\_Scan\_WE\_2026-01-16.pdf | 40 | 25 | H26-0028 | H26-0052 | 316 | 44585.9 | 3 | 1 | LM | 2026-01-19 |
| 2026-01-23 | OrderDesk\_Scan\_WE\_2026-01-23.pdf | 59 | 28 | H26-0053 | H26-0080 | 415 | 66002.3 | 16 | 4 | LM | 2026-01-26 |
| 2026-01-30 | OrderDesk\_Scan\_WE\_2026-01-30.pdf | 44 | 26 | H26-0081 | H26-0106 | 445 | 65183.9 | 3 | 3 | LM | 2026-02-02 |
| 2026-02-06 | OrderDesk\_Scan\_WE\_2026-02-06.pdf | 39 | 28 | H26-0107 | H26-0134 | 511 | 96897.5 | 3 | 1 | LM | 2026-02-09 |
| 2026-02-13 | OrderDesk\_Scan\_WE\_2026-02-13.pdf | 42 | 23 | H26-0135 | H26-0157 | 304 | 48208.6 | 7 | 1 | LM | 2026-02-16 |
| 2026-02-20 | OrderDesk\_Scan\_WE\_2026-02-20.pdf | 37 | 27 | H26-0158 | H26-0184 | 430 | 70075.9 | 4 | 0 | LM | 2026-02-23 |
| 2026-02-27 | OrderDesk\_Scan\_WE\_2026-02-27.pdf | 32 | 21 | H26-0185 | H26-0205 | 357 | 49473.8 | 3 | 3 | LM | 2026-03-02 |
| 2026-03-06 | OrderDesk\_Scan\_WE\_2026-03-06.pdf | 32 | 22 | H26-0206 | H26-0227 | 351 | 59975.6 | 2 | 2 | LM | 2026-03-09 |
| 2026-03-13 | OrderDesk\_Scan\_WE\_2026-03-13.pdf | 51 | 28 | H26-0228 | H26-0255 | 439 | 82662.1 | 7 | 4 | LM | 2026-03-16 |
| 2026-03-20 | OrderDesk\_Scan\_WE\_2026-03-20.pdf | 32 | 22 | H26-0256 | H26-0277 | 385 | 65591.6 | 3 | 0 | MB | 2026-03-23 |
| 2026-03-27 | OrderDesk\_Scan\_WE\_2026-03-27.pdf | 40 | 28 | H26-0278 | H26-0305 | 497 | 87754.5 | 3 | 3 | LM | 2026-03-30 |
| 2026-04-03 | OrderDesk\_Scan\_WE\_2026-04-03.pdf | 32 | 22 | H26-0306 | H26-0327 | 384 | 69246.7 | 3 | 3 | LM | 2026-04-06 |
| 2026-04-10 | OrderDesk\_Scan\_WE\_2026-04-10.pdf | 37 | 27 | H26-0328 | H26-0354 | 408 | 73989.3 | 4 | 0 | LM | 2026-04-13 |
| 2026-04-17 | OrderDesk\_Scan\_WE\_2026-04-17.pdf | 35 | 23 | H26-0355 | H26-0377 | 360 | 69344.3 | 3 | 1 | LM | 2026-04-20 |
| 2026-04-24 | OrderDesk\_Scan\_WE\_2026-04-24.pdf | 40 | 26 | H26-0378 | H26-0403 | 389 | 69822.8 | 3 | 4 | LM | 2026-04-27 |
| 2026-05-01 | OrderDesk\_Scan\_WE\_2026-05-01.pdf | 48 | 28 | H26-0404 | H26-0431 | 525 | 76370.9 | 7 | 1 | LM | 2026-05-04 |
| 2026-05-08 | OrderDesk\_Scan\_WE\_2026-05-08.pdf | 31 | 23 | H26-0432 | H26-0454 | 338 | 73279.1 | 1 | 2 | LM | 2026-05-11 |
