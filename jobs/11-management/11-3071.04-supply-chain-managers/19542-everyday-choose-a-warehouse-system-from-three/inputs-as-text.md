# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Brevik Frostline proposal.pdf

[Open the file](inputs/Brevik%20Frostline%20proposal.pdf) · PDF, 47 KB

```
--- page 1 of 4 ---
Brevik Software, Inc.  |  Quote BRV-26-0418  |  Prepared for Shiretown Provision Co.
Page 1
Frostline WMS
Proposal to Shiretown Provision Co., Houlton, Maine
In response to RFP 2026-07 | September 10, 2026 | Quote BRV-26-0418
1. Summary
Brevik Software makes one product, a warehouse management system for food distributors. Frostline is used
in 96 warehouses, most of them between 40,000 and 200,000 square feet, handling dry, refrigerated and
frozen goods under one roof. Our office and support desk are in Minneapolis, Minnesota.
For Shiretown we propose Frostline as a hosted subscription for the Houlton distribution center and the Fort
Kent depot, connected to your Larkspur 9 system with our packaged connector. Go-live is 22 weeks after
kick-off, at a fixed implementation price.
2. How it would work for you
Receiving. Receivers open the Larkspur PO on a handheld and scan the case label. Item, lot and date fill from
the one scan. A pallet label prints at the dock and the system names the slot.
Night pick. Orders drop from Larkspur at cut-off and are split by zone. Dry, cooler and freezer picks come
together at a staging lane for each route, and are loaded in reverse stop order. Each scan checks the item and
the lot.
Freezer and Fort Kent. Handhelds hold up to eight hours of work when the signal drops and send it when they
reconnect. No step has to be repeated.
Recall. One search gives every customer, invoice and quantity for a lot, and exports to a spreadsheet.
3. Answers to your requirements
S = standard, C = configuration, X = extra at a price, N = not available.
ID
Requirement
Answer
Comment
R01
Scan a GS1-128 case label at receipt and fill item, lot
and use-by or pack date from the one scan
S
Full GS1-128 parsing, including AI 01, 10, 15, 17 and
13. Rules held by supplier where labels vary.
R02
Catch weights recorded at receipt, scanned from the
label or keyed
S
Reads AI 320x and 310x; keyed entry with high/low
tolerance by item.
R03
Receive against the Larkspur PO with over, short and
damage reasons
S
PO lines shown on the handheld. Reason codes are
yours to define.
R04
Print a pallet license-plate label at the dock
S
Zebra-compatible label formats included.
R05
Directed putaway by temperature zone (dry, cooler,
freezer)
S
Zone, then velocity, then nearest open slot.
R06
Trailer and product temperature recorded against the
receipt
S
Prompt at trailer open and by line; out-of-range
readings need a supervisor.
I01
Live on-hand by bin, lot and date
S
Updated with every scan.
I02
First-expired-first-out allocation, with minimum days
left by customer (schools, nursing homes)
S
FEFO by default. Minimum remaining days by
customer or customer class.
I03
Cycle counts by ABC class and zone without shutting
the building
S
Daily count tasks fed to handhelds between other
work.

--- page 2 of 4 ---
Brevik Software, Inc.  |  Quote BRV-26-0418  |  Prepared for Shiretown Provision Co.
Page 2
ID
Requirement
Answer
Comment
I04
Put a lot on hold and release it, with reason and name
S
Held lots cannot be allocated or picked.
I05
Short-dated product list, days set by category
S
Days by category; list on screen or by e-mail.
I06
Allergen storage rules (no nuts above open produce,
etc.)
C
Set up as storage rules by item attribute. We build the
first ten rules with you.
I07
Two sites with in-transit stock, Houlton to Fort Kent
C
Second site and in-transit location set up during
configuration.
P01
Scan-checked case picking that blocks a wrong item or
wrong lot
S
Wrong item or lot stops the pick with sound and
vibration.
P02
Catch weight taken by the case at pick and passed to
the invoice
S
Each case scanned or keyed; weights travel with the
shipment confirmation.
P03
Pick path by zone, with one order split across zones
and brought back together at the dock
S
Zone picks merge at a staging lane by route and stop.
P04
Broken-case picking (eaches)
S
Each-pick bins with replenishment from case stock.
P05
Scan to truck in reverse stop order
S
Load sequence by stop; a wrong-stop pallet is
refused.
P06
Shorts and substitutions recorded at the shelf
S
Reasons and approved substitutes offered at the
shelf.
T01
Lot trace both ways, supplier receipt to customer
invoice, in one query
S
One search by lot, item, supplier or customer, either
direction.
T02
Trace records exported to a sortable spreadsheet (FDA
requests)
S
Key data elements exported to .xlsx or .csv.
T03
Standard reports: inventory accuracy, fill rate, pick rate
by person
S
All three are in the standard set of 46 reports.
T04
Reports e-mailed on a schedule
S
Any report, any schedule.
T05
We can build and change our own reports
C
Report designer included; one day of training is in the
plan.
E01
Two-way interface with Larkspur ERP 9: items, POs,
sales orders, receipts, shipments, adjustments
C
Our packaged Larkspur 9 connector, in use at 14
sites. Set up and tested in weeks 5 to 12.
E02
Handhelds keep working when the connection drops
and catch up after (freezer aisles 14-16, Fort Kent)
S
Picks, counts and moves are held on the device for up
to 8 hours, then synced.
E03
Runs on standard Android devices we own
S
Android 11 and later.
E04
Single sign-on with Microsoft 365
X
Single sign-on add-on, $1,800 a year. See section 5.
E05
Permissions by role, and a log of who adjusted what
S
Nine roles supplied; every adjustment logged by user
and time.
E06
Daily backup, and all our data back in a usable format if
we leave
S
Nightly backup. Full export in .csv within 10 days of
notice, no charge.
V01
Phone support during night shift (4:00 pm to 12:30 am
Eastern)
S
24-hour phone line, 7 days, included in subscription.
V02
Vendor on site for go-live, at least five days
S
Two consultants on site for five working days, one of
them on nights.

--- page 3 of 4 ---
Brevik Software, Inc.  |  Quote BRV-26-0418  |  Prepared for Shiretown Provision Co.
Page 3
4. Implementation
With a kick-off on Monday, January 4, 2027, go-live is Monday, June 7, 2027.
Phase
Weeks
What happens
Your hours
Design
1 to 4
Site walk, process design, item file review
90
Set-up and connector
5 to 12
Rules, labels, roles, Larkspur connector and testing
150
Data and bins
9 to 16
Bin labels, item and GTIN load, opening stock
130
Training and trial nights
15 to 21
Train all shifts, three full trial nights
125
Go-live
End of week 22
Switch over on Monday, June 7, two consultants on site for
five days
25
Total
22 weeks
520
Your hours cover a project lead, warehouse leads, IT and trainees. The biggest influence on the date is the
condition of the item file. We ask for case GTINs on all active items by week 8.
Support. One phone number, 24 hours a day, seven days a week, answered by our own staff. Target response
for a stopped warehouse is 15 minutes.
5. Price
Subscription
Item
Qty
Per month each
Per month
Frostline platform, first site
1
$2,900
$2,900
Additional site under 15,000 sq ft
1
$650
$650
Named user, scanning
34
$46
$1,564
Named user, office
7
$70
$490
Subscription per month
$5,604
Single sign-on add-on (E04): $1,800 a year. The Larkspur connector, hosting, updates and 24-hour support are
included in the subscription.
All annual charges, including the add-on, rise 3% on each January 1 after the first year. Five-year term, billed
yearly in advance.
Implementation
Item
Basis
Amount
Implementation, all phases, connector set-up and training
Fixed price
$142,000
Travel
Estimate, billed at cost
$12,600

--- page 4 of 4 ---
Brevik Software, Inc.  |  Quote BRV-26-0418  |  Prepared for Shiretown Provision Co.
Page 4
Equipment
Equipment
Qty
Unit price
Amount
Android handheld, standard
15
$1,545
$23,175
Android handheld, freezer rated, heated screen
7
$2,310
$16,170
Truck-mounted Android unit with bracket
3
$3,420
$10,260
Industrial label printer
4
$1,380
$5,520
Cradles, spare batteries and holsters (lot)
1
$2,950
$2,950
Five-year repair cover, per handheld or truck unit
25
$265
$6,625
Equipment total
$64,700
6. Terms
Prices hold until November 30, 2026. Implementation is billed 30% at signature, 40% at the end of testing and
30% thirty days after go-live. If a go-live is moved by the customer with four weeks' notice there is no charge
for the first move. On ending the contract, Shiretown receives a full export in .csv within 10 days at no charge.
References: Kestrel Foodservice, Glens Falls, New York, and Tarrant Lake Provision, Wausau, Wisconsin.
Distribution Accounts Team, Brevik Software, Inc.
proposals@brevikfrostline.com
```

## Corrigan Tallyhouse proposal.pdf

[Open the file](inputs/Corrigan%20Tallyhouse%20proposal.pdf) · PDF, 39 KB

```
--- page 1 of 3 ---
Corrigan Data Systems  |  Proposal 2026-1177
Page 1
Tallyhouse WMS for Shiretown
Provision Co.
Corrigan Data Systems, Manchester, New Hampshire
Proposal 2026-1177, September 11, 2026. Your reference: RFP 2026-07.
About us
Corrigan has been putting warehouse systems into New England distribution businesses since 2004.
Tallyhouse WMS runs in 140 warehouses handling building supplies, paper, parts, beverages and food. It is
simple to learn, quick to put in, and our customers tell us the reporting is the best they have used. We are a
day's drive from Houlton.
What we propose
Tallyhouse WMS, hosted by us, for two sites and 25 people logged in at once. We will build a two-way interface
to Larkspur 9 and fit our Catch Weight Pack to your pick and ship confirmation. The Route Loading module
covers reverse stop loading. Evening Support covers your night shift.
Receiving, putaway, picking and counting are done on Android handhelds, with an offline mode for areas with
a weak signal. Office staff see live stock, orders in progress and dashboards in a browser. Any office user can
build a report by dragging in the fields they want.
Requirements
Answers use your codes: S standard, C configuration, X extra at a price, N not available.
ID
Requirement
Answer
Comment
R01
Scan a GS1-128 case label at receipt and fill item, lot
and use-by or pack date from the one scan
S
GS1-128 scanning is a core feature.
R02
Catch weights recorded at receipt, scanned from the
label or keyed
C
Weight field switched on by item class; keyed or
scanned.
R03
Receive against the Larkspur PO with over, short and
damage reasons
S
Over, short and damaged codes as standard.
R04
Print a pallet license-plate label at the dock
S
Pallet ID labels from any receiving station.
R05
Directed putaway by temperature zone (dry, cooler,
freezer)
C
Zones set up as putaway groups.
R06
Trailer and product temperature recorded against the
receipt
N
Not offered. Most customers keep a separate
temperature log.
I01
Live on-hand by bin, lot and date
S
Live by bin, lot and date.
I02
First-expired-first-out allocation, with minimum days
left by customer (schools, nursing homes)
C
FEFO rule plus a customer shelf-life table we set up
with you.
I03
Cycle counts by ABC class and zone without shutting
the building
S
ABC or zone-based.
I04
Put a lot on hold and release it, with reason and name
S
Hold and release by lot or pallet.
I05
Short-dated product list, days set by category
S
Aging report with limits by category.
I06
Allergen storage rules (no nuts above open produce,
etc.)
N
Not offered.
I07
Two sites with in-transit stock, Houlton to Fort Kent
S
Multi-site with transfer orders.

--- page 2 of 3 ---
Corrigan Data Systems  |  Proposal 2026-1177
Page 2
ID
Requirement
Answer
Comment
P01
Scan-checked case picking that blocks a wrong item or
wrong lot
S
Scan of item and lot required before quantity.
P02
Catch weight taken by the case at pick and passed to
the invoice
X
Catch Weight Pack: a modification to pick and ship
confirmation, fixed price. See Pricing, table 2.
P03
Pick path by zone, with one order split across zones
and brought back together at the dock
C
Zone picking with consolidation lanes set up per
route.
P04
Broken-case picking (eaches)
S
Each, inner and case units.
P05
Scan to truck in reverse stop order
X
Route Loading module, annual subscription. See
Pricing, table 1.
P06
Shorts and substitutions recorded at the shelf
S
Short reasons and substitute list on the pick screen.
T01
Lot trace both ways, supplier receipt to customer
invoice, in one query
S
Lot history by item, lot or order.
T02
Trace records exported to a sortable spreadsheet (FDA
requests)
C
Export layout set up during implementation.
T03
Standard reports: inventory accuracy, fill rate, pick rate
by person
S
Included in the dashboard pack.
T04
Reports e-mailed on a schedule
S
Scheduler included.
T05
We can build and change our own reports
S
Drag-and-drop report designer for all office users.
E01
Two-way interface with Larkspur ERP 9: items, POs,
sales orders, receipts, shipments, adjustments
X
Custom two-way interface to Larkspur 9, fixed price.
See Pricing, table 2.
E02
Handhelds keep working when the connection drops
and catch up after (freezer aisles 14-16, Fort Kent)
S
Offline mode for pick, move and count.
E03
Runs on standard Android devices we own
S
Android 10 and later.
E04
Single sign-on with Microsoft 365
S
Microsoft 365 sign-on included.
E05
Permissions by role, and a log of who adjusted what
S
Role-based, with transaction log.
E06
Daily backup, and all our data back in a usable format
if we leave
S
Daily backup; export in .csv on request.
V01
Phone support during night shift (4:00 pm to 12:30 am
Eastern)
X
Standard hours are 8 am to 8 pm Eastern. Evening
Support runs to 1 am. See Pricing, table 1.
V02
Vendor on site for go-live, at least five days
S
One consultant, five days.
Project plan
Eighteen weeks from kick-off to go-live. With a kick-off on January 4, 2027 that is Monday, May 10, 2027.
Stage
Weeks
Corrigan hours
Shiretown hours
Kick-off and process review
1 to 3
70
110
Configuration
4 to 9
130
140
Interface and Catch Weight Pack (fixed price, hours not shown)
4 to 13
210
Testing with your data
12 to 16
110
190
Training and go-live
15 to 18
150
130
Total
18
460
780
Shiretown hours are higher than you may see elsewhere because your team writes and runs the test cases for
the interface and for catch weights.

--- page 3 of 3 ---
Corrigan Data Systems  |  Proposal 2026-1177
Page 3
Pricing
Table 1. Annual subscription
Item
Qty
Each per year
Per year
Tallyhouse WMS, main warehouse
1
$14,400
$14,400
Second site
1
$4,800
$4,800
Concurrent users, pack of five
5
$3,900
$19,500
Route Loading module (P05)
1
$5,400
$5,400
Evening Support, to 1 am Eastern (V01)
1
$6,600
$6,600
Total per year
$50,700
Table 1 prices are held for years 1 to 3. They go up once, by 5%, at the start of year 4 and are then held
through year 5.
Table 2. Modifications, one time
Item
Basis
Amount
Larkspur 9 two-way interface (E01)
Fixed price
$31,500
Catch Weight Pack (P02)
Fixed price
$22,000
Total modifications
$53,500
Upkeep on modifications is 18% of their price a year. The first year is under warranty, so upkeep starts in year
2. It does not increase.
Table 3. Implementation services
Item
Basis
Amount
Implementation, 460 hours at $185
By the hour, estimate
$85,100
Travel
Estimate, billed at cost
$8,700
Table 4. Equipment
Equipment
Qty
Unit price
Amount
Handheld computer, standard
15
$1,495
$22,425
Handheld computer, freezer rated
7
$2,260
$15,820
Truck-mount computer
3
$3,350
$10,050
Label printer
4
$1,325
$5,300
Cradles and spare batteries (lot)
1
$3,100
$3,100
Five-year repair cover, each handheld or truck mount
25
$280
$7,000
Equipment total
$63,695
Terms
Prices are good through December 31, 2026. Hours are billed monthly as worked. Modifications are billed half
at order and half on acceptance. Changes to the interface that are needed because of a new Larkspur release
are covered by upkeep; changes you ask for are quoted separately. References: Pemigewasset Paper &
Janitorial, Plymouth, New Hampshire, and Dunmore Dairy & Deli, Scranton, Pennsylvania.
Thank you for the chance to quote.
Corrigan Data Systems, Sales Office, sales@corrigandatasystems.com
```

## Demo scores and notes.xlsx

[Open the file](inputs/Demo%20scores%20and%20notes.xlsx) · Excel workbook, 10 KB

**Sheet: Brevik**

| Brevik Software, Frostline WMS |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Demo in the Houlton training room, Tuesday, September 22, 2026. Same script for all three. 1 = poor, 5 = excellent. |   |   |   |   |   |   |
| Scenario | Opal | Logan | Julia | Christine | Roy | Notes |
| 1  Receive a mixed pallet (GS1-128 labels, two catch-weight items) | 5 | 4 | 4 | 5 | 5 | One scan filled item, lot and use-by. Roy tried one of our own chicken labels and it read. |
| 2  Put away and move between bins | 4 | 4 | 4 | 4 | 4 | Fine. Screen text is small for gloves but the buttons are big. |
| 3  Pick a three-stop route across dry, cooler and freezer | 5 | 5 | 4 | 4 | 4 | Zones merged at the lane the way we'd want. Logan: "I could teach this in a night." |
| 4  Catch-weight pick through to the invoice | 5 | 4 | 4 | 4 | 5 | Weights were on the test invoice within a minute. |
| 5  Switch the connection off in the middle of a pick, then back on | 5 | 5 | 5 | 4 | 4 | Kept picking with no signal, caught up in about 20 seconds. |
| 6  Recall: supplier lot to customer list | 4 | 4 | 4 | 5 | 4 | Supplier lot to customer list in one search, under a minute. Christine asked for it twice. |
| 7  Cycle count and adjustment | 4 | 4 | 4 | 4 | 3 | Good. Roy would like the last count shown. |
| 8  Short-dated list and daily reports | 3 | 4 | 3 | 4 | 4 | Reports are all there, but there are a lot of them and the menu is busy. |

**Sheet: Corrigan**

| Corrigan Data Systems, Tallyhouse WMS |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Demo in the Houlton training room, Thursday, September 24, 2026. Same script for all three. 1 = poor, 5 = excellent. |   |   |   |   |   |   |
| Scenario | Opal | Logan | Julia | Christine | Roy | Notes |
| 1  Receive a mixed pallet (GS1-128 labels, two catch-weight items) | 3 | 3 | 3 | 3 | 2 | Item and lot came in from the scan, the use-by date didn't. Roy had to key it. |
| 2  Put away and move between bins | 4 | 4 | 4 | 4 | 4 | Clean and quick. |
| 3  Pick a three-stop route across dry, cooler and freezer | 4 | 3 | 4 | 4 | 4 | Works. A few more screens per stop than Brevik's. |
| 4  Catch-weight pick through to the invoice | 3 | 2 | 3 | 3 | 3 | They showed the catch-weight pack on slides and a mock-up, since it's built per customer. |
| 5  Switch the connection off in the middle of a pick, then back on | 4 | 4 | 4 | 4 | 4 | Offline worked for pick and move. |
| 6  Recall: supplier lot to customer list | 3 | 3 | 3 | 2 | 3 | Two reports, receipts by lot and then orders by lot, matched up in Excel. About six minutes. |
| 7  Cycle count and adjustment | 4 | 4 | 4 | 4 | 4 | Good. |
| 8  Short-dated list and daily reports | 4 | 4 | 5 | 4 | 4 | Best looking reports of the three. Julia built one herself in the session. |

**Sheet: Larkspur**

| Larkspur Business Systems, Warehouse Mobile |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Demo in the Houlton training room, Tuesday, September 29, 2026. Same script for all three. 1 = poor, 5 = excellent. |   |   |   |   |   |   |
| Scenario | Opal | Logan | Julia | Christine | Roy | Notes |
| 1  Receive a mixed pallet (GS1-128 labels, two catch-weight items) | 3 |   | 4 | 3 | 3 | Read our labels once the supplier rule was switched on. Feels like the desktop squeezed onto a phone. |
| 2  Put away and move between bins | 4 |   | 3 | 4 | 4 | Fine, and everyone knows the bin codes already. |
| 3  Pick a three-stop route across dry, cooler and freezer | 2 |   | 3 | 3 | 3 | One order at a time, bin order. No zone split, so freezer cases would sit while dry is picked. |
| 4  Catch-weight pick through to the invoice | 4 |   | 4 | 4 | 4 | Best of the three here. Straight to a real invoice. |
| 5  Switch the connection off in the middle of a pick, then back on | 1 |   | 1 | 1 | 1 | Stopped at "Reconnecting". The open pick line was lost and had to be started again. |
| 6  Recall: supplier lot to customer list | 4 |   | 4 | 4 | 4 | Good. Lot Inquiry is what Christine uses now, only with better data in it. |
| 7  Cycle count and adjustment | 3 |   | 4 | 4 | 4 | Fine. |
| 8  Short-dated list and daily reports | 3 |   | 3 | 3 | 3 | Pick rate by person wasn't in the list. They said it can be set up from the user log. |
| Logan was covering the night shift and missed this one. |   |   |   |   |   |   |

**Sheet: Differs from proposal**

| Where the demo differed from the proposal |   |   |   |   |
|---|---|---|---|---|
| Opal, after going back over the recordings with Julia. Everything else matched what they wrote. |   |   |   |   |
| Vendor | Req. ID | They answered | We saw | What happened |
| Corrigan | R01 | S | C | Use-by date didn't fill from the scan. They need to set up a parsing rule for each supplier's label. |
| Corrigan | T01 | S | C | Two reports, not one query. They can set up a combined one in the report designer. |
| Brevik | P06 | S | C | Shorts were fine. Substitutes needed a supervisor release at the desktop, which they can switch off by role. |
| Larkspur | T03 | S | C | Accuracy and fill rate are standard. Pick rate by person has to be set up. |

## Larkspur Warehouse Mobile proposal.pdf

[Open the file](inputs/Larkspur%20Warehouse%20Mobile%20proposal.pdf) · PDF, 51 KB

```
--- page 1 of 3 ---
Larkspur Business Systems  |  LBS-Q-60733  |  Account SHI-2291
Page 1
Larkspur Warehouse Mobile
Quotation for an existing customer
Customer
Account
Quotation
Date
Shiretown Provision Co., Houlton, ME
SHI-2291 (Larkspur 9, since 2011)
LBS-Q-60733
September 9,
2026
Thank you for including us in RFP 2026-07. Warehouse Mobile is the handheld module for Larkspur 9. It
works on the items, customers, purchase orders and lots you already have. There is no second database and no
interface to look after, and your office staff will see warehouse activity in the screens they use now.
The module is in use at 61 Larkspur customers. It covers receiving, putaway, moves, picking, counting and lot
status. It is sold as a one-time license with annual maintenance, like the rest of your Larkspur system.
Responses to requirements
S standard, C configuration, X extra at a price, N not available.
ID
Requirement
Answer
Comment
R01
Scan a GS1-128 case label at receipt and fill item, lot
and use-by or pack date from the one scan
C
Label parsing rules are set up by supplier in your
existing item file.
R02
Catch weights recorded at receipt, scanned from the
label or keyed
S
Uses the catch-weight fields you already have in
Larkspur 9.
R03
Receive against the Larkspur PO with over, short and
damage reasons
S
Same PO, same screen logic as your desktop.
R04
Print a pallet license-plate label at the dock
C
Label templates set up during installation.
R05
Directed putaway by temperature zone (dry, cooler,
freezer)
C
Preferred zone by item, with manual override.
R06
Trailer and product temperature recorded against the
receipt
N
Not available.
I01
Live on-hand by bin, lot and date
S
Live in the Larkspur database.
I02
First-expired-first-out allocation, with minimum days
left by customer (schools, nursing homes)
C
FEFO allocation setting; minimum days held on the
customer record.
I03
Cycle counts by ABC class and zone without shutting
the building
S
Count sheets by class or zone sent to handhelds.
I04
Put a lot on hold and release it, with reason and name
S
Lot status codes as in Larkspur 9 today.
I05
Short-dated product list, days set by category
C
Days by category set up in the date-code table.
I06
Allergen storage rules (no nuts above open produce,
etc.)
N
Not available.
I07
Two sites with in-transit stock, Houlton to Fort Kent
S
Both of your branches already exist in Larkspur 9.
P01
Scan-checked case picking that blocks a wrong item
or wrong lot
S
Item and lot check on every pick.
P02
Catch weight taken by the case at pick and passed to
the invoice
S
Weights post straight to the invoice.

--- page 2 of 3 ---
Larkspur Business Systems  |  LBS-Q-60733  |  Account SHI-2291
Page 2
ID
Requirement
Answer
Comment
P03
Pick path by zone, with one order split across zones
and brought back together at the dock
N
Picks follow bin order. Zone split is not available.
P04
Broken-case picking (eaches)
S
Follows your existing units of measure.
P05
Scan to truck in reverse stop order
N
Not available. Route sheets print in stop order.
P06
Shorts and substitutions recorded at the shelf
S
Short codes as on your desktop.
T01
Lot trace both ways, supplier receipt to customer
invoice, in one query
S
Lot Inquiry covers purchase to invoice.
T02
Trace records exported to a sortable spreadsheet
(FDA requests)
S
Export from Lot Inquiry to Excel.
T03
Standard reports: inventory accuracy, fill rate, pick
rate by person
S
Standard warehouse report group.
T04
Reports e-mailed on a schedule
C
Through the Larkspur job scheduler.
T05
We can build and change our own reports
X
Larkspur Report Writer, annual charge. See item 4
in the price schedule.
E01
Two-way interface with Larkspur ERP 9: items, POs,
sales orders, receipts, shipments, adjustments
S
Same database. No interface needed.
E02
Handhelds keep working when the connection drops
and catch up after (freezer aisles 14-16, Fort Kent)
N
The handheld needs a live connection.
Store-and-forward is planned for Release 10, now
targeted for late 2027. This is a plan and not a
commitment to deliver.
E03
Runs on standard Android devices we own
S
Android 11 and later.
E04
Single sign-on with Microsoft 365
C
Through your existing Larkspur sign-on settings.
E05
Permissions by role, and a log of who adjusted what
S
Uses your existing Larkspur user roles and audit file.
E06
Daily backup, and all our data back in a usable format
if we leave
S
Sits in your own Larkspur database and backup.
V01
Phone support during night shift (4:00 pm to 12:30
am Eastern)
X
Help desk is 8 am to 8 pm Eastern. After-Hours
On-Call covers 8 pm to 8 am. See item 5 in the price
schedule.
V02
Vendor on site for go-live, at least five days
S
One installer, five days.
Installation plan
Fourteen weeks. Starting on January 4, 2027, go-live would be Monday, April 12, 2027.
Step
Weeks
Shiretown hours
Install module, review item file and bins
1 to 4
80
Label, zone and date settings
4 to 8
90
Handheld set-up and testing
7 to 11
85
Training, trial night and go-live
11 to 14
85
Total
14
340

--- page 3 of 3 ---
Larkspur Business Systems  |  LBS-Q-60733  |  Account SHI-2291
Page 3
Warehouse Mobile needs a live connection to your Larkspur server at all times. We recommend a wireless
survey of cooler and freezer areas before installation.
Price schedule
Item
Basis
Amount
1
Warehouse Mobile license, up to three branches
One time
$48,000
2
Device license, 25 at $650
One time
$16,250
3
Annual maintenance on items 1 and 2, at 20%
Per year, from year 1
$12,850
4
Report Writer (T05)
Per year
$2,400
5
After-Hours On-Call, 8 pm to 8 am Eastern (V01)
Per year
$4,800
6
Installation, settings and training
Fixed price
$46,500
7
Travel
Estimate, billed at cost
$5,200
Maintenance (item 3) rises 4% a year, starting in year 2. Items 4 and 5 are fixed for five years.
Equipment
Equipment
Qty
Unit price
Amount
Rugged handheld, standard
15
$1,610
$24,150
Rugged handheld, freezer rated
7
$2,395
$16,765
Truck-mounted terminal
3
$3,540
$10,620
Label printer
4
$1,410
$5,640
Cradles and batteries (lot)
1
$3,250
$3,250
Five-year repair cover, each handheld or terminal
25
$290
$7,250
Equipment total
$67,675
Terms
Quotation valid to December 31, 2026. Licenses are invoiced on delivery, installation on completion,
maintenance each January. Release plans described in this quotation are for information and may change.
References: Ossipee Grocers Supply, Rochester, New Hampshire, and Beaudry Frozen Foods, Barre,
Vermont.
Customer Accounts, Larkspur Business Systems, Grand Rapids, Michigan
accounts@larkspurbusinesssystems.com
```

## Reference calls.docx

[Open the file](inputs/Reference%20calls.docx) · Word document, 38 KB

#### Reference calls, warehouse system

Calls by Julia Lindqvist and Opal Pierce, October 6 to 9, 2026. Two references per vendor, about 30 minutes each. We asked everyone for the same four ratings out of 10.

##### Brevik Software (Frostline WMS)

###### Kestrel Foodservice, Glens Falls, NY

October 6, 2026. Spoke to the warehouse director. Foodservice distributor, 71,000 sq ft, one site. Live since March 2025. On Larkspur 9.

| Went live on time and on budget | Support when you need it | Easy for warehouse staff to learn | Would you buy it again |
|---------------------------------|--------------------------|-----------------------------------|------------------------|
| 7                               | 9                        | 9                                 | 9                      |

- Went live three weeks later than planned. Their own item file was the cause: about 600 items had missing or wrong case GTINs. "Start cleaning your item file before they turn up."

- Implementation stayed at the fixed price. Travel came in about \$1,900 over the estimate.

- Inventory accuracy went from 93% to 98.9% within five months. Credits for wrong items are down by about half.

- Night support answers in a few minutes. They've called it maybe ten times.

###### Tarrant Lake Provision, Wausau, WI

October 7, 2026. Spoke to the operations manager. Meat and foodservice distributor, two sites. Live since October 2023. On Larkspur 9.

| Went live on time and on budget | Support when you need it | Easy for warehouse staff to learn | Would you buy it again |
|---------------------------------|--------------------------|-----------------------------------|------------------------|
| 8                               | 9                        | 8                                 | 9                      |

- On time. The Larkspur connector worked from the second week of testing. Unit-of-measure mapping took the most effort.

- About 900 catch-weight items with no trouble at pick or invoice.

- Price has gone up 3% each year, as the contract says.

- Wishes they had sent more of the night crew to training.

##### Corrigan Data Systems (Tallyhouse WMS)

###### Pemigewasset Paper & Janitorial, Plymouth, NH

October 7, 2026. Spoke to the warehouse manager. Paper and cleaning supply distributor, one site, no food. Live since 2022. Different ERP.

| Went live on time and on budget | Support when you need it | Easy for warehouse staff to learn | Would you buy it again |
|---------------------------------|--------------------------|-----------------------------------|------------------------|
| 8                               | 7                        | 8                                 | 8                      |

- On time, about 9% over the hours estimate.

- Happy with it. Reports are the best part.

- No lots or dates to speak of, so couldn't help us there.

###### Dunmore Dairy & Deli, Scranton, PA

October 8, 2026. Spoke to the distribution manager. Dairy and deli distributor, one site. Live since January 2025. On Larkspur 9, with the Catch Weight Pack.

| Went live on time and on budget | Support when you need it | Easy for warehouse staff to learn | Would you buy it again |
|---------------------------------|--------------------------|-----------------------------------|------------------------|
| 5                               | 6                        | 8                                 | 7                      |

- Seven weeks late. The Larkspur interface was the hold-up, mostly catch weights not matching at the invoice.

- Ran 14% over on hours. The interface itself stayed at the fixed price.

- Runs well now. They re-test the interface every time Larkspur puts out an update.

- Evening support is one person on call. Usually a call back within half an hour.

##### Larkspur Business Systems (Warehouse Mobile)

###### Ossipee Grocers Supply, Rochester, NH

October 8, 2026. Spoke to the IT manager. Small grocery wholesaler, one site, dry goods only. Live since 2024.

| Went live on time and on budget | Support when you need it | Easy for warehouse staff to learn | Would you buy it again |
|---------------------------------|--------------------------|-----------------------------------|------------------------|
| 9                               | 7                        | 7                                 | 7                      |

- Easiest project they've done. No interface to worry about.

- Good Wi-Fi throughout, so dropped connections haven't been an issue.

- Pickers find the screens slow.

###### Beaudry Frozen Foods, Barre, VT

October 9, 2026. Spoke to the warehouse supervisor. Frozen distributor, one site. Live since spring 2025.

| Went live on time and on budget | Support when you need it | Easy for warehouse staff to learn | Would you buy it again |
|---------------------------------|--------------------------|-----------------------------------|------------------------|
| 8                               | 6                        | 6                                 | 5                      |

- On time and on budget.

- Handhelds drop out in the freezer a few times a night and the pick line has to be redone. They put in more access points and it helped, but it didn't cure it.

- Asked Larkspur about offline working in 2025 and was told it was coming in the next release.

## WMS requirements and scoring guide.xlsx

[Open the file](inputs/WMS%20requirements%20and%20scoring%20guide.xlsx) · Excel workbook, 9 KB

**Sheet: Requirements**

| Warehouse system: what we need |   |   |   |   |   |
|---|---|---|---|---|---|
| Shiretown Provision Co.  \|  Sent to vendors August 14, 2026 (RFP 2026-07)  \|  M = must have, W = want  \|  Weight 1 to 5 |   |   |   |   |   |
| ID | Area | Requirement | M / W | Weight | Asked for by |
| R01 | Receiving and putaway | Scan a GS1-128 case label at receipt and fill item, lot and use-by or pack date from the one scan | M | 5 | Roy |
| R02 | Receiving and putaway | Catch weights recorded at receipt, scanned from the label or keyed | M | 5 | Roy |
| R03 | Receiving and putaway | Receive against the Larkspur PO with over, short and damage reasons | W | 3 | Roy |
| R04 | Receiving and putaway | Print a pallet license-plate label at the dock | W | 3 | Roy |
| R05 | Receiving and putaway | Directed putaway by temperature zone (dry, cooler, freezer) | W | 3 | Opal |
| R06 | Receiving and putaway | Trailer and product temperature recorded against the receipt | W | 2 | Christine |
| I01 | Inventory control | Live on-hand by bin, lot and date | M | 5 | Opal |
| I02 | Inventory control | First-expired-first-out allocation, with minimum days left by customer (schools, nursing homes) | M | 5 | Christine |
| I03 | Inventory control | Cycle counts by ABC class and zone without shutting the building | M | 4 | Opal |
| I04 | Inventory control | Put a lot on hold and release it, with reason and name | W | 3 | Christine |
| I05 | Inventory control | Short-dated product list, days set by category | W | 4 | Opal |
| I06 | Inventory control | Allergen storage rules (no nuts above open produce, etc.) | W | 2 | Christine |
| I07 | Inventory control | Two sites with in-transit stock, Houlton to Fort Kent | W | 3 | Opal |
| P01 | Picking and loading | Scan-checked case picking that blocks a wrong item or wrong lot | M | 5 | Logan |
| P02 | Picking and loading | Catch weight taken by the case at pick and passed to the invoice | M | 5 | Logan |
| P03 | Picking and loading | Pick path by zone, with one order split across zones and brought back together at the dock | W | 4 | Logan |
| P04 | Picking and loading | Broken-case picking (eaches) | W | 3 | Logan |
| P05 | Picking and loading | Scan to truck in reverse stop order | W | 4 | Logan |
| P06 | Picking and loading | Shorts and substitutions recorded at the shelf | W | 3 | Logan |
| T01 | Tracing and reporting | Lot trace both ways, supplier receipt to customer invoice, in one query | M | 5 | Christine |
| T02 | Tracing and reporting | Trace records exported to a sortable spreadsheet (FDA requests) | M | 4 | Christine |
| T03 | Tracing and reporting | Standard reports: inventory accuracy, fill rate, pick rate by person | W | 4 | Opal |
| T04 | Tracing and reporting | Reports e-mailed on a schedule | W | 3 | Opal |
| T05 | Tracing and reporting | We can build and change our own reports | W | 2 | Julia |
| E01 | Systems | Two-way interface with Larkspur ERP 9: items, POs, sales orders, receipts, shipments, adjustments | M | 5 | Julia |
| E02 | Systems | Handhelds keep working when the connection drops and catch up after (freezer aisles 14-16, Fort Kent) | M | 4 | Julia |
| E03 | Systems | Runs on standard Android devices we own | W | 3 | Julia |
| E04 | Systems | Single sign-on with Microsoft 365 | W | 2 | Julia |
| E05 | Systems | Permissions by role, and a log of who adjusted what | W | 3 | Julia |
| E06 | Systems | Daily backup, and all our data back in a usable format if we leave | W | 3 | Julia |
| V01 | Vendor support | Phone support during night shift (4:00 pm to 12:30 am Eastern) | M | 4 | Logan |
| V02 | Vendor support | Vendor on site for go-live, at least five days | W | 3 | Opal |

**Sheet: Scoring guide**

| How we agreed to score |   |   |
|---|---|---|
| Project group meeting, August 12, 2026: Sanjay, Opal, Julia, Christine, Logan, Roy, Hassan |   |   |
| Part | Share of total | How it is scored (each part out of 100) |
| Fit to requirements | 0.4 | Points for the answer x weight, added up for all 32, divided by the most possible (4 x total weight). |
| Demo | 0.2 | Average of all the scores given (1 to 5), divided by 5. Blank means the person wasn't there; leave blanks out. |
| Five-year cost | 0.2 | Lowest five-year cost of the three, divided by this vendor's five-year cost. |
| References | 0.1 | Average of all the ratings from that vendor's two calls, divided by 10. |
| Implementation and support | 0.1 | Sanjay scores 1 to 5 from the proposal and the calls, divided by 5. Scale below. |
| Vendor answer | Points | Meaning |
| S | 4 | Standard. In the product today |
| C | 3 | Can be set up by configuration, no programming |
| X | 2 | Extra. Needs an add-on or a modification at a price |
| N | 0 | Not available |
| Implementation and support | Score | What it looks like |
|   | 5 | Go-live fits between busy periods with a month or more to spare, fixed price, night shift support included, references clean |
|   | 3 | Workable, with one or two real concerns on dates, price basis or support |
|   | 1 | Dates, price or support would put the go-live at risk |
|   | 2 or 4 | In between |
| Rules |   |   |
| A must-have answered N knocks a vendor out, unless they commit in writing to deliver it before our go-live. Keep the vendor in the tables so the leadership team can see why. |   |   |
| If what we saw in the demo differs from the proposal, score what we saw. Opal keeps the list. |   |   |
| All three vendors are scored, knocked out or not. |   |   |

## Warehouse facts and costing basis.xlsx

[Open the file](inputs/Warehouse%20facts%20and%20costing%20basis.xlsx) · Excel workbook, 9 KB

**Sheet: Warehouse facts**

| Warehouse facts |   |   |
|---|---|---|
| Updated October 12, 2026 |   |   |
| Item | Figure | Note |
| Houlton distribution center | 58000 | sq ft. Dry 32,000, cooler 11,000, freezer 15,000 |
| Fort Kent depot | 6500 | sq ft. Cross-dock and small stock, 3 staff |
| Employees, whole company | 124 |   |
| Active items | 4860 | of which 310 are catch weight |
| Average cases picked per night | 8400 | Sunday to Thursday nights |
| Customers | 1140 | Schools, hospitals and nursing homes, restaurants, camps and lodges, small groceries |
| Routes | 19 | 14 from Houlton, 5 from Fort Kent |
| Bin and item accuracy, August 2026 count | 0.941 | Right item, right quantity, right bin |
| Last mock recall, June 2026 | 6 h 40 min | One lot of sliced turkey, 3 people, paper receiving log and route sheets |
| ERP | Larkspur 9 | Stays in place. Holds items, POs, orders, invoicing |
| Users and equipment to price |   |   |
| Item | Count | Note |
| Named users, scanning | 34 | 22 night pick and load, 9 day receiving and stock, 3 Fort Kent |
| Named users, office | 7 | Inventory, purchasing, QA, IT |
| Most logged in at once | 25 | 21 scanning and 4 office, about 9 pm |
| Handhelds, standard | 15 |   |
| Handhelds, freezer rated | 7 |   |
| Truck-mounted units | 3 | Reach trucks |
| Label printers | 4 | 3 Houlton, 1 Fort Kent |
| Calendar |   |   |
| Item | Date | Note |
| Project kick-off, any vendor | January 4, 2027 | First day of the 2027 budget |
| No go-live | Feb 8 to Mar 7, 2027 | Snowmobile season peak |
| No go-live | Jun 14 to Sep 6, 2027 | Summer camps and lodges, through Labor Day |
| No go-live | Nov 8, 2027 to Jan 3, 2028 | Holidays |
| First Monday open after summer | September 13, 2027 | A go-live is always on a Monday |

**Sheet: Costing rules**

| Costing rules |   |
|---|---|
| Hassan, October 13, 2026. So the three can be compared on the same footing. |   |
| No. | Rule |
| 1 | Five years, calendar 2027 to 2031. Subscriptions and maintenance start in January 2027 and are charged for all five years, unless the vendor says otherwise. |
| 2 | Use the counts on the Warehouse facts tab. |
| 3 | Apply each vendor's own price increases as written in the proposal. No other inflation, and no discounting. |
| 4 | Include the price of every item the vendor answered X. We want like for like. |
| 5 | Implementation quoted by the hour: add 15% to the labor. Nothing added to fixed prices. |
| 6 | Travel at the vendor's estimate. |
| 7 | Buy the equipment outright in 2027, from the vendor's own price list, including five-year repair cover. |
| 8 | Our own people's time on the project: the hours in the proposal at \$36.00 an hour, all in 2027. |
| 9 | Leave out sales tax. Leave out freezer Wi-Fi, which is already paid for in the 2026 capital budget (six access points, installed September). |
| 10 | The draft 2027 budget has \$315,000 for the first year, everything above included. |

**Sheet: Savings**

| Savings we agreed to count |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Fiscal 2026 actuals (year ended September 26, 2026) and the share Hassan and Opal are comfortable with. Same for all three vendors. |   |   |   |   |   |   |
| Line | Volume | Unit | Rate (\$) | FY2026 cost (\$) | Expected reduction | Source |
| Credits for mispicks and shorts |   |   |   | 168400 | 0.45 | Credit memo register, reason codes 11, 12 and 14. 4,587 credits |
| Redelivery runs after a mispick | 412 | runs | 64 | 26368 | 0.45 | Dispatch log |
| Out-of-date product written off |   |   |   | 96700 | 0.3 | Larkspur adjustment code OD |
| Paper receiving log and lot keying | 2392 | hours | 28.5 | 68172 | 0.6 | 46 hours a week, 52 weeks |
| Quarterly full counts | 1240 | hours | 39 | 48360 | 0.75 | 4 counts, 310 hours each, weekend overtime rate |
| When savings start |   |   |   |   |   |   |
| None until the first full month after go-live. Half rate for the first three months, then full rate. One month is one-twelfth of the year. |   |   |   |   |   |   |
| Payback is the calendar year when savings to date pass cost to date. |   |   |   |   |   |   |
| We have not put a dollar figure on faster recalls. |   |   |   |   |   |   |
