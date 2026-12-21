# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LotHarbor\_Event\_Import\_Guide\_7.2.pdf

[Open the file](inputs/LotHarbor_Event_Import_Guide_7.2.pdf) · PDF, 12 KB

```
--- page 1 of 4 ---
LotHarbor Seller Guide: Event Import 7.2, rev. May 2026
1
LotHarbor Seller Guide
Event Import, version 7.2
This guide covers launching a timed online event from files: one lot import file (CSV) and one event settings file
(JSON). Events built this way go to review as soon as both files pass validation. Allow five business days
between submission and the opening of bidding.
1. The two files
Lot import file. UTF-8 CSV, comma separated, header row exactly as in the template, one row per lot. Put text
that contains commas or quotation marks in double quotes and double any inner quotation marks.
Event settings file. JSON using the keys in the template. Keys left as null take the default in section 11.
Unknown keys are rejected.
Photos and lot page text are attached by SKU from your media library after import and are not part of either file.
2. Lot import fields
Field
Required
Rule
lot_no
Yes
Whole number. Starts at 1, no gaps, in order of scheduled close across the whole
event.
sku
Yes
Your stock number. Each SKU may appear once.
title
Yes
80 characters or fewer, counting spaces. Longer titles are rejected, not trimmed.
category_code
Yes
Four-digit code from section 7.
quantity
Yes
Number of pieces. See section 3.
bid_basis
See section 3
LOT or EACH.
start_bid
Yes
Opening bid in whole dollars. Must sit on an increment from section 5. Shown to
bidders.
reserve_price
No
Whole dollars, not below start_bid. See section 6.
open_utc
Yes
When bidding opens, ISO 8601 with Z, for example 2026-05-04T14:00:00Z.
close_utc
Yes
Scheduled close, same format.
ship_profile
Yes
A, B, C or P. See section 8.
weight_lb
Yes, except P
Packed weight, one decimal.
3. Quantity and bid basis
With LOT, the bid is for everything in the lot. With EACH, the bid is per piece, the winner takes the full quantity,
and the invoice is the high bid multiplied by the quantity. If quantity is more than 1 and bid_basis is blank, the
lot runs as EACH. If quantity is 1 the field has no effect.
4. Open and close times
All times in the files are UTC. Bidder pages show the time zone set in the event settings. Bidding may run from
3 to 14 days.
Every lot has its own scheduled close. Scheduled closes must be at least one minute apart. Lots with the same
title may not be scheduled to close within 10 minutes of one another.

--- page 2 of 4 ---
LotHarbor Seller Guide: Event Import 7.2, rev. May 2026
2
Extended bidding. If a bid arrives in the last n minutes, where n is extension_minutes, the clock on that lot
resets to n minutes. This repeats until n minutes pass with no bid. Each lot extends on its own and does not
move the lots behind it.
Nightly stop. Bidding servers go down for housekeeping at 03:00 UTC during daylight time. Any lot still open
then closes to the current high bidder. Maintenance notices may set a different stop for a given night.
5. Bid increments
Table STD applies unless you have a custom table on file. Opening bids must be a multiple of the increment for
their range.
Current bid
Increment
Under $50
$5
$50 to $199
$10
$200 to $499
$25
$500 to $999
$50
$1,000 to $4,999
$100
$5,000 and up
$250
6. Reserves, no-reserve events and the house bidder
A reserve is a private minimum. Bidders see "Reserve not met" until bidding reaches it, and the lot does not sell
below it. If any lot in an event has a reserve, the event page reads "Reserves apply".
Set no_reserve_event to true to show the No Reserve badge on the event and every lot page. In a
no-reserve event, the import rejects any row with a reserve_price. The badge cannot be added or removed
once bidding opens.
house_bidder_id is optional. When a paddle number is entered, the system bids for that paddle against live
bidders, one increment at a time, until the reserve or the figure in house_bid_ceiling is reached. House
bids appear in the bid history like any other paddle. The seller is responsible for any notice to bidders.
7. Category codes
Code
Category
Code
Category
4110
Pottery and stoneware
6120
Cotton, farm and country store
4210
Paintings and drawings
6210
Decoys, calls, fishing and sporting
4220
Photographs
6310
Furniture, fixtures and coin-op
4230
Prints, maps, posters and cut paper
6410
Toys, dolls, games and comics
4240
Sculpture and carving
7110
Musical instruments
4310
Glass, china and figurines
7210
Music paper: window cards, sheet music,
ephemera
5110
Jewelry and watches
7310
Records, 78 rpm
5120
Coins
7320
Records, 45 rpm
5130
Sterling and dresser items
7330
Records, LP
5210
Quilts, textiles and clothing
5220
Baskets

--- page 3 of 4 ---
LotHarbor Seller Guide: Event Import 7.2, rev. May 2026
3
When an item could sit in two categories, pick the one a buyer would look in first. Reviewers do not reject for
category.
8. Shipping profiles
Profiles go by packed weight, longest side, and length plus girth. Length is the longest side. Girth is twice the
sum of the other two. Use the first profile that fits on every measure.
Profile
Max weight
Max longest side
Max length plus girth
Use
A
20 lb
48 in.
84 in.
Parcel
B
50 lb
96 in.
130 in.
Large parcel
C
150 lb
108 in.
165 in.
Oversize parcel
P
none
none
none
Pickup only. Use for anything over the
C limits and anything you do not ship.
9. Shipping performance
Every shipped lot must be in the carrier's hands by the end of the fifth business day after the day the lot closed.
A lot that closes on a Monday evening is due out by the following Monday. Weekends and postal holidays do
not count. The window is the same for all sellers and runs from the scheduled closing date. A seller that misses
the window on an event cannot schedule another for 60 days.
Pickup lots are released by appointment in the windows listed in the event settings.
10. Seller responsibilities
The seller warrants that it has authority to sell each lot and that each lot may lawfully be offered, sold and
delivered to a buyer in another state. LotHarbor does not screen listings. Firearms, ammunition, tobacco
products and live animals are not accepted on this site in any case.
Once the first bid is placed on a lot it may be withdrawn only through Seller Support, and the withdrawal is
shown on the event page.
11. Event settings
Key
Default
Notes
event_title
none
Up to 70 characters.
seller_id
none
Assigned by LotHarbor.
display_timezone
America/New_York
IANA time zone name.
open_utc
none
Earliest lot open.
first_close_utc, last_close_utc
none
Earliest and latest scheduled close in the lot file.
lot_count
none
Rows in the lot file.
no_reserve_event
false
true or false. Section 6.
extension_minutes
3
2 to 10.
increment_table
STD
buyers_premium_pct
0
Added to the high bid on the invoice.
card_charge_local_time
09:00
Local time on the morning after a lot closes.
handling_days
5
Cannot be set above 5.

--- page 4 of 4 ---
LotHarbor Seller Guide: Event Import 7.2, rev. May 2026
4
Key
Default
Notes
bidder_region
US
US48, US or INTL.
house_bidder_id, house_bid_ceiling
null
Section 6.
pickup_windows
[ ]
List of objects with date, start, end in local time.
terms_file
none
File name of the terms bidders must accept.
12. Common validation errors
Code
Meaning
E-104
Title over 80 characters
E-109
lot_no out of sequence with close_utc
E-112
Scheduled closes less than one minute apart
E-118
Same title within 10 minutes
E-127
start_bid not on an increment
E-133
ship_profile too small for weight or size (checked against the carton record when the label prints)
E-141
reserve_price present in a no-reserve event
E-150
Settings do not match the lot file (count, first or last close)
```

## auction\_terms\_2026.docx

[Open the file](inputs/auction_terms_2026.docx) · Word document, 37 KB

#### Online Auction Terms

Bogue Phalia Opportunity Industries, Inc., Leland, Mississippi. In effect from March 1, 2026. Bidders accept these terms when they register.

##### Who can bid

Anyone 18 or older with an address in the 48 contiguous states and a valid card on file. BPOI employees, board members and people living in their households may not bid.

##### Bidding

Lots close one at a time. A bid in the last five minutes extends that lot by five minutes from the time of the bid. Standard LotHarbor increments apply.

##### Opening bids and reserves

The opening bid is shown on every lot page. A lot with a reserve says so on its page.

##### Buyer's premium

12 percent of the high bid is added to every invoice.

##### Payment

The card on file is charged at 7:00 a.m. Central the morning after a lot closes. Sales tax is added where it applies.

##### Shipping

We ship to the 48 contiguous states. Lots closing over more than one night are packed and shipped night by night. Ask before bidding if you need lots combined.

##### Pickup

Pickup lots and local buyers: by appointment in the windows posted for each event. Bring help for furniture. Lots not picked up by the last window go back to stock.

##### Condition

Everything is used and sold as described and pictured. Come see it in person by appointment. Tell us within five days of delivery if a lot is not as described.

##### Withdrawn lots

We may withdraw a lot before bidding opens.

##### Problems

Write auctions@bogueindustries.org. Mississippi law applies.

## email\_delgado\_lotharbor.eml

[Open the file](inputs/email_delgado_lotharbor.eml) · email, 1 KB

```
From: Elizabeth Delgado <edelgado@lotharbor.com>
To: Auction desk <auctions@bogueindustries.org>
Cc: Tammy Whitfield <twhitfield@bogueindustries.org>
Date: Fri, 17 Jul 2026 15:12:00 -0500
Subject: Server move the week of August 10

Hi all,

Quick notice for anyone with an event running the week of August 10.

We are moving the bidding servers on Wednesday, August 12. Bidding stops at 9:00 p.m. Eastern that night and the site is read-only until about 4:00 a.m. Any lot still open at 9:00, including lots in extended bidding, closes to whoever is high at that moment. We can't hold it for single events. I asked.

Tuesday and Thursday are normal, with the usual nightly stop.

I have your August event penciled in for opening on the 3rd. Your seller ID is still BPOI-3876. Get me the files by the 27th and review will be done in time.

Elizabeth Delgado
Seller Success, LotHarbor
```

## email\_soto\_marketing.eml

[Open the file](inputs/email_soto_marketing.eml) · email, 1 KB

```
From: Sara Soto <ssoto@bogueindustries.org>
To: Auction desk <auctions@bogueindustries.org>
Cc: Tammy Whitfield <twhitfield@bogueindustries.org>
Date: Thu, 16 Jul 2026 11:40:00 -0500
Subject: Postcards are out + house paddle

Hey,

Postcards went out this morning, 9,400 of them, plus the same art on Facebook. Final PDF is in the shared folder so you have what people will be looking at. I'll do two emails to the bidder list, one on the 3rd and one on the 10th, so tell me if there's anything you want featured.

Other thing. Last spring we ran the house paddle (9001) on the slow big-ticket lots so they didn't just sit at the opening bid, and it got things moving. LotHarbor has a box for it in the settings now so nobody has to sit up and do it by hand. Can you fill that in this time? Same number.

Thanks!
Sara
```

## email\_yang\_packroom.eml

[Open the file](inputs/email_yang_packroom.eml) · email, 1 KB

```
From: Paul Yang <pyang@bogueindustries.org>
To: Auction desk <auctions@bogueindustries.org>
Cc: Tammy Whitfield <twhitfield@bogueindustries.org>
Date: Mon, 20 Jul 2026 08:05:00 -0500
Subject: RE: pack room in August

Morning. Here's what I've got for the week of the auction and the week after. The regular daily orders are already taken out of these.

Fragile bench: that's Jacob Jackson and only Jacob. 360 minutes a day, Monday to Friday. Anything marked F on the list goes across his table. He's off Monday the 17th and Tuesday the 18th, it's been on the calendar since spring and I'm not asking him to move it.

General bench: three people, about 1,100 minutes a day between them, every weekday. Anything marked G.

I'm not putting anybody else on fragile after what the temp did to us in April. And no overtime or outside packers, Terrence has that shut off through September.

Cards run at 7 in the morning so we can start on a night's lots the next day. We don't box anything before it sells. Folks are in here looking right up through Thursday and it has to be out on the shelves.

Pickups: I can do Saturday the 15th and Saturday the 22nd, 8 to noon. One every 20 minutes, so 12 each day.

Paul
```

## event\_settings\_template.json

[Open the file](inputs/event_settings_template.json) · JSON data, 1 KB

```
{
  "event_title": null,
  "seller_id": null,
  "display_timezone": null,
  "open_utc": null,
  "first_close_utc": null,
  "last_close_utc": null,
  "lot_count": null,
  "no_reserve_event": null,
  "extension_minutes": null,
  "increment_table": null,
  "buyers_premium_pct": null,
  "card_charge_local_time": null,
  "handling_days": null,
  "bidder_region": null,
  "house_bidder_id": null,
  "house_bid_ceiling": null,
  "pickup_windows": null,
  "terms_file": null
}
```

## gift\_and\_consignment\_file.pdf

[Open the file](inputs/gift_and_consignment_file.pdf) · PDF, 10 KB

```
--- page 1 of 5 ---
BPOI Gift Acceptance. Copy for E-Commerce, July 14, 2026
1
Gift and consignment file: August auction
Pulled by Adaeze Khoury, Donor Relations, July 14, 2026. Covers open files with items on or near the auction
shelves. Store donations are not listed.
File
Donor
Received
Items
Deed of gift
Form 8283
Conditions
2023-044
Deer Creek
Planting Co., Inc.
6/2/2023
Records and
papers. Patton 78
held back for a
music sale.
Signed
6/2/2023
Section B signed
by BPOI
6/20/2023,
appraised $5,900
None
2024-009
Steele Bayou Land
Company, LLC
2/9/2024
One painting on tin
Signed
2/9/2024
Section B signed
by BPOI 3/1/2024,
appraised $7,500
None
2025-061
Hollandale Music
Study Club
8/4/2025
Upright piano,
sheet music
Signed
None requested
Piano placed
at Store 09
2025-088
Sidon Amusement
Co., Inc.
10/7/2025
Jukebox, route 45s
Signed
10/7/2025
Section A only,
$1,900. No BPOI
signature needed
None
2025-112
Quiver River
Farms, Inc.
11/18/2025
National resonator
guitar with case
Signed
11/18/2025
Section B signed
by BPOI
12/4/2025,
appraised $6,800
None
2026-006
Moorhead
Women's Circle
2/11/2026
Table linens, 4
cartons
Signed
None requested
Sold in
stores
2026-019
Estate, through
Hushpuckena Law
Group
5/12/2026
Two quilts; sterling
flatware
Custody
receipt only
n/a
See letter
6/30/2026
2026-022
Shelby
Consolidated
Alumni
5/20/2026
Yearbooks,
trophies
Signed
None requested
Yearbooks to
library
2026-031
Rolling Fork
Garden Club
6/8/2026
Glass and china, 6
lots
Signed
6/8/2026
None requested
See
agreement
C-2026-03
Jorge Schmidt,
Greenville
(consignor)
6/15/2026
5 items
n/a,
consignment
n/a
See
agreement,
Schedule A

--- page 2 of 5 ---
BPOI Gift Acceptance. Copy for E-Commerce, July 14, 2026
2
Gift agreement 2026-031
Rolling Fork Garden Club ("the Club") and Bogue Phalia Opportunity Industries, Inc. ("BPOI"), June 8,
2026.
1. The Club is closing its books and gives BPOI the glass and china listed in its inventory of June 1, 2026
(six lots as arranged by BPOI).
2. BPOI will offer the items at online auction and will send the net proceeds to the Rolling Fork Library
Children's Room Fund.
3. The Club's charter ends August 31, 2026. BPOI will sell the items on or before that date. Anything
unsold after August 31, 2026 goes back to the Club's trustees, and this gift is void as to those items.
4. BPOI sets lots, opening bids and the method of sale. The Club asks for no reserve.
(signed) President, for the Club
(signed) Adaeze Khoury, Donor Relations, for
BPOI

--- page 3 of 5 ---
BPOI Gift Acceptance. Copy for E-Commerce, July 14, 2026
3
HUSHPUCKENA LAW GROUP, PLLC
Cleveland, Mississippi
June 30, 2026
Adaeze Khoury, Donor Relations
Bogue Phalia Opportunity Industries, Inc.
Leland, Mississippi
Re: Household items delivered May 12, 2026 (your file 2026-019)
Dear Ms. Khoury:
Thank you for the custody receipt and for storing the two quilts and the chest of sterling while we clear the
house for sale.
The family still intends for BPOI to have them. The petition to admit the will and appoint an executor is set
for hearing in chancery court on August 26, 2026. We expect no contest. Once letters issue, the executor
will sign your deed of gift and we will send it over the same week.
Please call if you need the storage space before then and we will make other arrangements.
Sincerely,
(signed)
For the firm

--- page 4 of 5 ---
BPOI Gift Acceptance. Copy for E-Commerce, July 14, 2026
4
Deed of gift 2025-112
Quiver River Farms, Inc. gives Bogue Phalia Opportunity Industries, Inc. full title to the following,
without condition, on November 18, 2025: National Style O resonator guitar, nickel-plated brass body,
palm tree etching, 1931, with case (SKU D26-1452).
BPOI may keep, use, sell or otherwise dispose of the property as it sees fit.
File note. Donor's appraisal: $6,800. Form 8283, Section B, donee acknowledgment signed for BPOI
December 4, 2025. Copy in Finance, attention Terrence Washington.
(signed) for the donor
(signed) Adaeze Khoury, for BPOI
Deed of gift 2024-009
Steele Bayou Land Company, LLC gives Bogue Phalia Opportunity Industries, Inc. full title to the
following, without condition, on February 9, 2024: Self-taught painting on tin, "Baptizing at Moon Lake",
house paint, 30 x 24 in. (SKU D26-1354).
BPOI may keep, use, sell or otherwise dispose of the property as it sees fit.
File note. Donor's appraisal: $7,500. Form 8283, Section B, donee acknowledgment signed for BPOI
March 1, 2024. Copy in Finance, attention Terrence Washington.
(signed) for the donor
(signed) Adaeze Khoury, for BPOI
Deed of gift 2023-044
Deer Creek Planting Co., Inc. gives Bogue Phalia Opportunity Industries, Inc. full title to the following,
without condition, on June 2, 2023: Records and papers in 3 cartons, including Charley Patton "Pony
Blues" / "Banty Rooster Blues", Paramount 12792, 78 (SKU D26-1335).
BPOI may keep, use, sell or otherwise dispose of the property as it sees fit.
File note. Donor's appraisal: $5,900 (the Patton record). Form 8283, Section B, donee acknowledgment
signed for BPOI June 20, 2023. Copy in Finance, attention Terrence Washington.
(signed) for the donor
(signed) Adaeze Khoury, for BPOI

--- page 5 of 5 ---
BPOI Gift Acceptance. Copy for E-Commerce, July 14, 2026
5
Consignment agreement C-2026-03
Jorge Schmidt, Greenville, Mississippi ("Consignor") and Bogue Phalia Opportunity Industries, Inc.
("BPOI"), June 15, 2026.
1. Consignor owns the items in Schedule A and leaves them with BPOI for sale at online auction.
2. BPOI keeps 25 percent of the hammer price. The buyer's premium belongs to BPOI. BPOI pays
Consignor within 30 days of sale.
3. No item will be sold at a hammer price below its reserve in Schedule A. Schedule A may be changed
only in writing signed by both parties.
4. BPOI sets the sale date, the order of sale, the opening bids and the terms of sale. Neither Consignor nor
anyone acting for him will bid.
5. This agreement runs through September 15, 2026. Items unsold on that date are returned to Consignor at
BPOI's expense.
Schedule A
SKU
Item
Reserve
D26-1225
George Ohr pinched and twisted vase, gunmetal glaze, Biloxi, Miss., 4 in.
$2,200
D26-1532
Newcomb College Pottery matte-glaze vase, carved live oaks and moss, 6 in.
$1,300
D26-1371
Gibson L-00 flat-top guitar, sunburst, 1934, two repaired top cracks, original bridge,
with later hard case
$1,800
D26-1570
Mason Decoy Factory Premier grade mallard drake, original paint
$1,100
D26-1579
Porcelain enamel sign, "Cotton Gin - Custom Ginning", double sided, 42 x 30 in., with
hanging bracket
$1,200
(signed) Jorge Schmidt
(signed) Tammy Whitfield, for BPOI
```

## lot\_import\_template.csv

[Open the file](inputs/lot_import_template.csv) · CSV table, 1 KB

| lot\_no | sku | title | category\_code | quantity | bid\_basis | start\_bid | reserve\_price | open\_utc | close\_utc | ship\_profile | weight\_lb |
|---|---|---|---|---|---|---|---|---|---|---|---|

## lot\_master\_aug2026.xlsx

[Open the file](inputs/lot_master_aug2026.xlsx) · Excel workbook, 38 KB

**Sheet: Lots**

| SKU | Dept | Title | Qty | Cataloger notes | Packed L (in) | Packed W (in) | Packed H (in) | Packed wt (lb) | Pack class | Pack min | Est low | Est high | Start (approved) | Reserve | Source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D26-1206 | GLS | Cut glass pickle castor in silverplate frame with tongs | 1 |   | 14 | 13 | 11 | 6.7 | F | 24 | 170 | 240 | 70 |   | Store 24 Grenada |
| D26-1207 | QLT | Choctaw rivercane basket, dyed red and black, double weave, 9 in., with maker's tag, Philadelphia, Miss. | 1 | No breaks. | 15 | 14 | 11 | 7.8 | G | 9 | 340 | 470 | 140 |   | Store 12 Greenwood |
| D26-1208 | POT | Shearwater Pottery cobalt candlestick, 6 in. | 1 |   | 8 | 8 | 7 | 3.1 | F | 12 | 60 | 85 | 25 |   | Store 28 Southaven |
| D26-1209 | GLS | Fenton cranberry opalescent hobnail lamp, electrified, 21 in. | 1 | Works. Cord replaced. | 21 | 17 | 13 | 15.8 | F | 36 | 270 | 360 | 110 |   | Store 05 Greenville |
| D26-1211 | REC | Muddy Waters "At Newport 1960", Chess LP 1449, LP, black label | 1 |   | 14 | 13 | 3 | 2.9 | G | 6 | 70 | 100 | 30 |   | Store 30 Pine Bluff AR |
| D26-1212 | SPT | Carved tupelo wood duck drake decoy, signed and dated 1986 | 1 | All wood, relief-carved feathers. | 9 | 9 | 6 | 3.2 | G | 9 | 140 | 200 | 60 |   | Store 07 Cleveland |
| D26-1213 | JWL | Men's railroad pocket watch, 21 jewel, gold-filled case | 1 | Running. | 8 | 6 | 4 | 1.2 | G | 4 | 280 | 390 | 110 |   | Store 28 Southaven |
| D26-1214 | QLT | Hooked rug, bird dog, 26 x 40 in. | 1 |   | 18 | 15 | 6 | 6.3 | G | 7 | 90 | 130 | 35 |   | Store 12 Greenwood |
| D26-1215 | TOY | Horseshoe pitching set, stakes, wooden box | 1 |   | 15 | 13 | 11 | 5.8 | G | 8 | 40 | 60 | 15 |   | Store 02 Leland |
| D26-1218 | TOY | Handmade doll, cotton stuffed, 1930s | 1 |   | 16 | 14 | 12 | 6 | G | 7 | 110 | 160 | 45 |   | Store 05 Greenville |
| D26-1219 | INS | Homemade one-string diddley bow on cypress plank, bottle bridge | 1 |   | 44 | 8 | 7 | 6.3 | G | 11 | 130 | 190 | 50 |   | Store 12 Greenwood |
| D26-1220 | REC | Elvis Presley "That's All Right" / "Blue Moon of Kentucky", Sun 209, 45 | 1 | Push marks present. VG. Checked by Jason 6/30. | 2 | 8 | 9 | 1.1 | G | 9 | 750 | 1000 | 300 |   | Store 12 Greenwood |
| D26-1221 | AGR | Cotton classer's trays with staple samples, group of 8 | 8 |   | 21 | 15 | 14 | 16 | G | 10 | 120 | 170 | 50 |   | Store 28 Southaven |
| D26-1222 | REC | Gospel 78s, quartets, Peacock and Specialty labels, group of 25 | 25 |   | 17 | 15 | 13 | 42 | G | 13 | 150 | 210 | 60 |   | Store 22 Batesville |
| D26-1223 | JWL | "French ivory" dresser set, monogram, 9 pieces | 9 | Even parallel lines in the grain, very light in weight. Mirror uncracked. | 16 | 14 | 11 | 7.8 | G | 9 | 60 | 90 | 25 |   | Store 17 Helena AR |
| D26-1225 | POT | George Ohr pinched and twisted vase, gunmetal glaze, Biloxi, Miss., 4 in. | 1 | Impressed G.E. OHR, Biloxi, Miss. Provenance letter in file. | 9 | 9 | 7 | 3.4 | F | 22 | 2600 | 3600 | 1000 | 2200 | Consign C-2026-03 |
| D26-1228 | JWL | Costume jewelry, signed, Trifari and Coro, group of 20 | 20 |   | 10 | 7 | 7 | 2.7 | G | 6 | 120 | 170 | 50 |   | Store 11 Clarksdale |
| D26-1230 | GLS | Blenko tangerine floor vase, 22 in. | 1 |   | 20 | 17 | 13 | 18.2 | F | 28 | 180 | 250 | 70 |   | Store 09 Indianola |
| D26-1232 | GLS | Pressed glass flower frogs and bud vases, group of 14 | 14 | Garden club gift. | 14 | 13 | 12 | 7.1 | F | 32 | 40 | 60 | 15 |   | Gift 2026-031 |
| D26-1234 | SPT | Herter's Model 72 decoys, balsa, group of 6 | 6 |   | 17 | 15 | 22 | 16.5 | G | 11 | 130 | 180 | 50 |   | Store 14 Yazoo City |
| D26-1236 | JWL | Costume jewelry, unsigned, 6 lb. bag | 1 |   | 9 | 9 | 8 | 2.6 | G | 7 | 60 | 90 | 25 |   | Store 24 Grenada |
| D26-1239 | INS | Radio station WROX Clarksdale rate cards and letterhead, 1950s, folder | 1 |   | 14 | 13 | 3 | 2.4 | G | 7 | 60 | 90 | 25 |   | Store 24 Grenada |
| D26-1240 | GLS | American brilliant cut glass punch bowl on stand, 12 in. | 1 | Minor nicks on sawtooth rim. | 27 | 21 | 17 | 30.4 | F | 40 | 450 | 620 | 180 |   | Store 24 Grenada |
| D26-1242 | POT | Bauer-style ringware mixing bowls, nesting set of 4 | 4 | Unmarked. | 20 | 16 | 14 | 19.6 | F | 25 | 90 | 130 | 35 |   | Store 14 Yazoo City |
| D26-1243 | POT | Shearwater Pottery wisteria-glaze low bowl, 10 in. | 1 |   | 14 | 13 | 12 | 6 | F | 17 | 150 | 220 | 60 |   | Store 05 Greenville |
| D26-1245 | GLS | Wedgwood blue jasperware group, 11 pieces | 11 |   | 14 | 11 | 13 | 7.7 | F | 34 | 150 | 210 | 60 |   | Store 30 Pine Bluff AR |
| D26-1246 | SPT | Creek Chub and South Bend wooden lures, tray lot of 22 | 22 |   | 9 | 7 | 7 | 3.4 | G | 8 | 190 | 270 | 80 |   | Store 24 Grenada |
| D26-1249 | SPT | Bird mount, crested drake, on cypress knee | 1 | Tag on base: "Moon Lake, Dec. 1974." Good color, one loose tail feather. | 15 | 12 | 12 | 7.4 | G | 14 | 90 | 140 | 35 |   | Store 17 Helena AR |
| D26-1250 | AGR | Mule collar, hames and trace chains | 1 |   | 27 | 19 | 18 | 30.5 | G | 11 | 60 | 90 | 25 |   | Store 28 Southaven |
| D26-1252 | GLS | Cobalt apothecary and medicine bottles, empty, group of 18 | 18 | Dug bottles, some sick glass. | 21 | 16 | 13 | 15.2 | F | 36 | 80 | 130 | 30 |   | Store 14 Yazoo City |
| D26-1254 | GLS | Lladro figurines, group of 4 | 4 |   | 21 | 17 | 13 | 17.1 | F | 34 | 200 | 280 | 80 |   | Store 24 Grenada |
| D26-1256 | GLS | Figural duck decanter, glazed ceramic, 1974, with original carton | 1 | Paper strip stamp runs unbroken over the stopper. Sloshes when you tip it. | 11 | 14 | 16 | 7.8 | F | 24 | 40 | 60 | 15 |   | Store 17 Helena AR |
| D26-1258 | POT | Salt-glaze jug, 1 gal., incised band, maker unknown | 1 |   | 15 | 14 | 10 | 5.8 | F | 17 | 90 | 130 | 35 |   | Store 17 Helena AR |
| D26-1259 | AGR | Cotton seed sacks, printed, "Deltapine", unused | 1 |   | 15 | 15 | 3 | 2.7 | G | 6 | 20 | 30 | 10 |   | Store 09 Indianola |
| D26-1261 | FUR | Cypress pie safe, punched tin panels, Delta, c. 1880 | 1 |   |   |   |   |   | P |   | 650 | 900 | 250 |   | Store 19 Lake Village AR |
| D26-1262 | POT | McCarty Pottery nutmeg covered casserole, river line, 2 qt | 1 | Lid sits flat, no chips. | 14 | 13 | 10 | 7.5 | F | 21 | 140 | 200 | 60 |   | Store 17 Helena AR |
| D26-1264 | POT | Peter's Pottery bayou blue praying-hands figure | 1 |   | 10 | 8 | 6 | 3.4 | F | 12 | 50 | 75 | 20 |   | Store 02 Leland |
| D26-1265 | REC | B.B. King "Live at the Regal", ABC-509, LP, mono | 1 |   | 13 | 14 | 3 | 3.5 | G | 8 | 60 | 90 | 25 |   | Store 24 Grenada |
| D26-1266 | POT | Niloak Mission swirl vase, 6 in., Benton, Arkansas | 1 | Impressed mark. | 8 | 8 | 8 | 2.6 | F | 14 | 110 | 160 | 45 |   | Store 30 Pine Bluff AR |
| D26-1268 | ART | Framed 1909 map of the Yazoo-Mississippi Delta, levee board survey, linen backed, black oak frame | 1 | Linen-backed. Two old folds. | 35 | 28 | 5 | 11.3 | F | 25 | 260 | 360 | 100 |   | Store 17 Helena AR |
| D26-1270 | QLT | Usher board uniforms and ribbons, 1950s, group | 12 |   | 16 | 12 | 12 | 5.9 | G | 6 | 60 | 90 | 25 |   | Store 07 Cleveland |
| D26-1271 | JWL | Turquoise and silver cuff, stamped | 1 |   | 8 | 6 | 4 | 1.1 | G | 6 | 180 | 250 | 70 |   | Store 22 Batesville |
| D26-1274 | ART | Framed plat of Sunflower County, 1915, hand tinted | 1 |   | 36 | 29 | 7 | 13.7 | F | 24 | 130 | 180 | 50 |   | Store 02 Leland |
| D26-1275 | GLS | Depression glass berry set, green, Florentine No. 2, 7 pieces | 7 | Garden club gift. | 11 | 13 | 16 | 8.2 | F | 30 | 50 | 70 | 20 |   | Gift 2026-031 |
| D26-1276 | GLS | Waterford Lismore water goblets, set of 8 | 8 | Acid-etched mark on all. | 20 | 16 | 14 | 14.9 | F | 34 | 360 | 480 | 140 |   | Store 24 Grenada |
| D26-1279 | INS | Accordion, 120 bass, pearl celluloid, with case | 1 |   | 20 | 17 | 14 | 13.7 | G | 15 | 110 | 160 | 45 |   | Store 02 Leland |
| D26-1280 | POT | Shearwater Pottery horn-player figure, hand painted, 7 in. | 1 | Old repair to the horn, shows under UV. | 10 | 7 | 7 | 2.5 | F | 15 | 160 | 240 | 60 |   | Store 30 Pine Bluff AR |
| D26-1281 | POT | Shearwater Pottery pelican figurine, hand painted | 1 |   | 8 | 9 | 7 | 3.2 | F | 14 | 140 | 200 | 60 |   | Store 22 Batesville |
| D26-1283 | AGR | Countertop seed display jars, glass, lids, set of 4 | 4 |   | 21 | 15 | 13 | 16.1 | F | 26 | 180 | 250 | 70 |   | Store 19 Lake Village AR |
| D26-1285 | REC | Bobbie Gentry "Ode to Billie Joe", Capitol ST 2830, LP | 1 |   | 14 | 3 | 13 | 3.2 | G | 7 | 25 | 40 | 10 |   | Store 17 Helena AR |
| D26-1287 | AGR | John Deere toolbox lids, cast, group of 4 | 4 |   | 15 | 14 | 11 | 7.5 | G | 12 | 90 | 130 | 35 |   | Store 12 Greenwood |
| D26-1289 | REC | Jackie Brenston "Rocket 88", Chess 1458, 78 | 1 | V+ | 14 | 13 | 3 | 2.1 | G | 9 | 130 | 190 | 50 |   | Store 22 Batesville |
| D26-1291 | REC | Leroy Carr "How Long, How Long Blues", Vocalion 1191, 78 | 1 | V- | 13 | 13 | 3 | 1.8 | G | 8 | 50 | 75 | 20 |   | Store 17 Helena AR |
| D26-1292 | REC | Bessie Smith "Empty Bed Blues", Columbia 14312-D, 78 | 1 | V | 14 | 3 | 14 | 1.8 | G | 9 | 40 | 60 | 15 |   | Store 30 Pine Bluff AR |
| D26-1294 | POT | Pisgah Forest turquoise vase, 5 in., dated 1941 | 1 |   | 10 | 8 | 7 | 2.9 | F | 13 | 70 | 100 | 30 |   | Store 24 Grenada |
| D26-1295 | SPT | Crow calls and goose calls, mixed makers, group of 7 | 7 |   | 10 | 9 | 7 | 2.9 | G | 7 | 70 | 100 | 30 |   | Store 30 Pine Bluff AR |
| D26-1298 | REC | Mississippi John Hurt "Today!", Vanguard VSD-79220, LP | 1 |   | 14 | 13 | 3 | 2.6 | G | 6 | 35 | 50 | 15 |   | Store 12 Greenwood |
| D26-1299 | GLS | Bone china demitasse cups and saucers, mixed English makers, 10 sets | 20 | Garden club gift. | 21 | 15 | 13 | 20.4 | F | 38 | 80 | 120 | 30 |   | Gift 2026-031 |
| D26-1300 | AGR | Farm implement manuals, cotton pickers, 1948-1965, group of 30 | 30 |   | 15 | 13 | 12 | 7.8 | G | 8 | 80 | 120 | 30 |   | Store 24 Grenada |

… (188 more rows and more columns in the original file)

**Sheet: Key**

| Column | What it means |
|---|---|
| Dept | POT pottery; ART framed art and photographs; GLS glass, china, figurines; REC records; INS instruments and music paper; SPT duck and sporting; AGR cotton and farm; QLT quilts, textiles, baskets; JWL jewelry, watches, coins, silver; FUR furniture and fixtures; TOY toys |
| Qty | Physical pieces in the lot. |
| Cataloger notes | Whatever the person at the table wrote down. Condition points also go on the lot page. |
| Packed L / W / H / wt | Size and weight of the carton as it will ship. Measured by the pack room, not always longest side first. |
| Pack class | F = fragile bench. G = general bench. P = pickup only, we do not ship it. |
| Pack min | Bench time to pack the lot, from the pack room time study, March 2026. |
| Est low / high | Jason Woods, appraisal table. For the whole lot. |
| Start (approved) | Approved opening bid. For the whole lot unless the note says otherwise. |
| Reserve | Reserve amount where one was set. For the whole lot. |
| Source | Store that took the donation, or the gift or consignment file number. |
| Photos | Finished images in the SKU folder. All lots on this list are written up and photographed. |

## postcard\_aug2026\_final.pdf

[Open the file](inputs/postcard_aug2026_final.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
BOGUE PHALIA OPPORTUNITY INDUSTRIES
The August
Delta Auction
Blues records. Folk art. Pottery. Decoys.
Two hundred lots and then some, all online.
NO RESERVES.
Highest bidder takes it home. Every lot.
Closing August 11, 12 and 13
Every sale supports job training. 1,100 employees, 31 stores across the Delta.

--- page 2 of 2 ---
On the block
1931 National resonator guitar
Sells Thursday night
George Ohr pinched vase
Biloxi, about 1900
Cotton-boll quilt
Hand quilted, about 1890
Charley Patton on Paramount
"Pony Blues," 1929
"Baptizing at Moon Lake"
Painted on tin
How it works
Bidding opens Monday, August 3, at 9 a.m. Central.
Lots close one at a time from 6 p.m. Central on Tuesday,
Wednesday and Thursday, August 11 to 13.
Come look in person by appointment, Leland warehouse.
Bid at bogueindustries.org/auction
NONPROFIT
U.S. POSTAGE
PAID
LELAND MS
Bogue Phalia
Opportunity Industries
E-Commerce, Leland, Mississippi
```

## spring2026\_bid\_log.csv

[Open the file](inputs/spring2026_bid_log.csv) · CSV table, 77 KB

| bid\_id | lot\_no | paddle | bid\_time\_utc | amount |
|---|---|---|---|---|
| 880100 | 97 | 2305 | 2026-04-06T16:37:36Z | 20 |
| 880103 | 4 | 2700 | 2026-04-06T17:34:57Z | 30 |
| 880106 | 55 | 2895 | 2026-04-06T19:47:21Z | 100 |
| 880109 | 9 | 2550 | 2026-04-06T20:14:11Z | 35 |
| 880112 | 25 | 2154 | 2026-04-06T20:14:21Z | 60 |
| 880115 | 106 | 2144 | 2026-04-06T22:09:46Z | 15 |
| 880118 | 176 | 2241 | 2026-04-06T22:10:36Z | 30 |
| 880121 | 87 | 2810 | 2026-04-06T22:11:54Z | 60 |
| 880124 | 155 | 2850 | 2026-04-06T22:28:52Z | 60 |
| 880127 | 148 | 2244 | 2026-04-06T22:59:08Z | 35 |
| 880130 | 138 | 2081 | 2026-04-07T01:41:47Z | 30 |
| 880133 | 201 | 2631 | 2026-04-07T01:45:24Z | 60 |
| 880136 | 199 | 2216 | 2026-04-07T01:46:05Z | 30 |
| 880139 | 100 | 2520 | 2026-04-07T01:52:13Z | 60 |
| 880142 | 4 | 2627 | 2026-04-07T02:49:07Z | 35 |
| 880145 | 114 | 2638 | 2026-04-07T04:04:53Z | 60 |
| 880148 | 126 | 2127 | 2026-04-07T04:47:22Z | 45 |
| 880151 | 10 | 2956 | 2026-04-07T05:16:35Z | 60 |
| 880154 | 33 | 2722 | 2026-04-07T05:34:55Z | 45 |
| 880157 | 136 | 2938 | 2026-04-07T05:54:40Z | 150 |
| 880160 | 23 | 2048 | 2026-04-07T06:10:59Z | 15 |
| 880163 | 64 | 2579 | 2026-04-07T06:15:11Z | 800 |
| 880166 | 168 | 2868 | 2026-04-07T06:56:36Z | 100 |
| 880169 | 143 | 2130 | 2026-04-07T07:02:19Z | 60 |
| 880172 | 179 | 2218 | 2026-04-07T07:40:42Z | 60 |
| 880175 | 172 | 2656 | 2026-04-07T08:21:18Z | 45 |
| 880178 | 186 | 2129 | 2026-04-07T09:27:37Z | 150 |
| 880181 | 63 | 2520 | 2026-04-07T09:28:44Z | 35 |
| 880184 | 8 | 2295 | 2026-04-07T09:30:14Z | 100 |
| 880187 | 178 | 2298 | 2026-04-07T10:17:07Z | 30 |
| 880190 | 71 | 2639 | 2026-04-07T10:22:43Z | 450 |
| 880193 | 49 | 2571 | 2026-04-07T10:44:34Z | 30 |
| 880196 | 64 | 2722 | 2026-04-07T12:47:14Z | 850 |
| 880199 | 147 | 2600 | 2026-04-07T13:18:30Z | 45 |
| 880202 | 156 | 2455 | 2026-04-07T13:46:24Z | 20 |
| 880205 | 45 | 2677 | 2026-04-07T13:58:39Z | 70 |
| 880208 | 164 | 2797 | 2026-04-07T14:01:26Z | 45 |
| 880211 | 113 | 2237 | 2026-04-07T14:06:58Z | 150 |
| 880214 | 62 | 2902 | 2026-04-07T14:23:29Z | 25 |
| 880217 | 189 | 2786 | 2026-04-07T14:24:32Z | 50 |
| 880220 | 18 | 2214 | 2026-04-07T14:39:44Z | 70 |
| 880223 | 49 | 2262 | 2026-04-07T15:38:57Z | 35 |
| 880226 | 138 | 2695 | 2026-04-07T16:01:08Z | 40 |
| 880229 | 160 | 2514 | 2026-04-07T16:31:13Z | 90 |
| 880232 | 7 | 2044 | 2026-04-07T16:31:42Z | 60 |
| 880235 | 116 | 2722 | 2026-04-07T16:32:24Z | 100 |
| 880238 | 46 | 2678 | 2026-04-07T16:59:58Z | 130 |
| 880241 | 163 | 2151 | 2026-04-07T17:09:34Z | 130 |
| 880244 | 98 | 2407 | 2026-04-07T17:28:39Z | 60 |
| 880247 | 96 | 2176 | 2026-04-07T17:33:15Z | 90 |
| 880250 | 189 | 2880 | 2026-04-07T19:00:38Z | 60 |
| 880253 | 19 | 2871 | 2026-04-07T19:05:26Z | 90 |
| 880256 | 82 | 2132 | 2026-04-07T19:38:08Z | 130 |
| 880259 | 31 | 2550 | 2026-04-07T19:59:09Z | 100 |
| 880262 | 62 | 2030 | 2026-04-07T20:09:36Z | 30 |
| 880265 | 50 | 2087 | 2026-04-07T20:15:23Z | 60 |
| 880268 | 125 | 2546 | 2026-04-07T20:55:33Z | 70 |
| 880271 | 97 | 2250 | 2026-04-07T22:04:17Z | 25 |
| 880274 | 128 | 2229 | 2026-04-07T22:22:03Z | 90 |

… (1,849 more rows in the original file)

## spring2026\_results.csv

[Open the file](inputs/spring2026_results.csv) · CSV table, 22 KB

| lot\_no | dept | title | est\_low | est\_high | start\_bid | reserve | scheduled\_close\_utc | actual\_close\_utc | bid\_count | bidder\_count | hammer | winning\_paddle | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | SPT | Duck call, Reelfoot walnut | 50 | 70 | 20 |   | 2026-04-14T23:00:00Z | 2026-04-14T23:13:30Z | 7 | 2 | 50 | 2678 | sold |
| 2 | GLS | Fenton lamp, boxed | 90 | 130 | 35 |   | 2026-04-14T23:01:00Z | 2026-04-14T23:03:20Z | 2 | 2 | 45 | 2294 | sold |
| 3 | QLT | Feed sacks, group of 12 | 140 | 200 | 60 |   | 2026-04-14T23:02:00Z | 2026-04-14T23:02:00Z | 10 | 5 | 150 | 2746 | sold - unpaid, relisted |
| 4 | QLT | Quilt, log cabin, clean | 80 | 110 | 30 |   | 2026-04-14T23:03:00Z | 2026-04-14T23:07:58Z | 10 | 2 | 105 | 2627 | sold |
| 5 | QLT | Basket, rivercane, clean | 70 | 100 | 30 |   | 2026-04-14T23:04:00Z | 2026-04-14T23:04:00Z | 5 | 4 | 70 | 2786 | sold |
| 6 | GLS | China dinner service, rose sprays | 60 | 90 | 25 |   | 2026-04-14T23:05:00Z | 2026-04-14T23:05:00Z | 2 | 2 | 30 | 2767 | sold |
| 7 | QLT | Feed sacks, group of 12, with wear | 160 | 225 | 60 |   | 2026-04-14T23:06:00Z | 2026-04-14T23:15:33Z | 11 | 3 | 190 | 2106 | sold |
| 8 | GLS | Fenton basket | 260 | 375 | 100 |   | 2026-04-14T23:07:00Z | 2026-04-14T23:07:00Z | 3 | 3 | 130 | 2019 | sold |
| 9 | SPT | Duck call, Olt A-50 | 90 | 130 | 35 |   | 2026-04-14T23:08:00Z | 2026-04-14T23:14:45Z | 8 | 2 | 120 | 2586 | sold |
| 10 | REC | Sun 45, Perkins, second example | 160 | 225 | 60 |   | 2026-04-14T23:09:00Z | 2026-04-14T23:09:00Z | 15 | 6 | 250 | 2719 | sold |
| 11 | GLS | Figurines, group of 8 | 150 | 225 | 60 |   | 2026-04-14T23:10:00Z | 2026-04-14T23:10:00Z | 2 | 2 | 80 | 2262 | sold |
| 12 | SPT | Shell boxes, empty, group of 14 | 50 | 70 | 20 |   | 2026-04-14T23:11:00Z | 2026-04-14T23:11:00Z | 7 | 4 | 60 | 2020 | sold |
| 13 | REC | Trumpet 78, Elmore James | 40 | 60 | 15 |   | 2026-04-14T23:12:00Z | 2026-04-14T23:20:44Z | 8 | 3 | 60 | 2310 | sold |
| 14 | REC | Sun 45, Cash | 220 | 300 | 90 |   | 2026-04-14T23:13:00Z | 2026-04-14T23:17:20Z | 12 | 4 | 275 | 2455 | sold |
| 15 | SPT | Duck call, Reelfoot walnut, larger | 70 | 100 | 30 |   | 2026-04-14T23:14:00Z | 2026-04-14T23:25:56Z | 11 | 4 | 120 | 2110 | sold |
| 16 | SPT | Decoy, cork pintail | 180 | 250 | 70 |   | 2026-04-14T23:15:00Z | 2026-04-14T23:15:00Z | 10 | 5 | 190 | 2703 | sold |
| 17 | GLS | Fostoria stemware, 12 pieces | 50 | 70 | 20 |   | 2026-04-14T23:16:00Z | 2026-04-14T23:18:01Z | 2 | 2 | 25 | 2147 | sold |
| 18 | SPT | Lures, Heddon group | 180 | 250 | 70 |   | 2026-04-14T23:17:00Z | 2026-04-14T23:17:00Z | 11 | 2 | 250 | 2214 | sold |
| 19 | GLS | Waterford tumblers, boxed | 220 | 300 | 90 |   | 2026-04-14T23:18:00Z | 2026-04-14T23:18:00Z | 3 | 3 | 120 | 2262 | sold |
| 20 | REC | Trumpet 78, Willie Love | 180 | 250 | 70 |   | 2026-04-14T23:19:00Z | 2026-04-14T23:22:49Z | 11 | 3 | 250 | 2790 | sold |
| 21 | SPT | Hunting camp ledger | 70 | 100 | 30 |   | 2026-04-14T23:20:00Z | 2026-04-14T23:25:54Z | 7 | 3 | 100 | 2697 | sold |
| 22 | QLT | Basket, white oak | 160 | 225 | 60 |   | 2026-04-14T23:21:00Z | 2026-04-14T23:23:36Z | 11 | 3 | 160 | 2243 | sold |
| 23 | QLT | Quilt, string | 40 | 60 | 15 |   | 2026-04-14T23:22:00Z | 2026-04-14T23:22:00Z | 7 | 3 | 50 | 2717 | sold |
| 24 | REC | Paramount 78, Skip James, worn | 1100 | 1500 | 450 | 900 | 2026-04-14T23:23:00Z | 2026-04-14T23:45:54Z | 17 | 7 | 1400 | 2775 | sold |
| 25 | SPT | Shell boxes, empty, group of 8 | 140 | 200 | 60 |   | 2026-04-14T23:24:00Z | 2026-04-14T23:32:59Z | 12 | 5 | 190 | 2154 | sold |
| 26 | REC | Vocalion 78, string band | 220 | 300 | 90 |   | 2026-04-14T23:25:00Z | 2026-04-14T23:30:06Z | 13 | 2 | 250 | 2914 | sold |
| 27 | GLS | Waterford bowl | 90 | 130 | 35 |   | 2026-04-14T23:26:00Z | 2026-04-14T23:26:00Z | 2 | 2 | 40 | 2728 | sold |
| 28 | QLT | Feed sacks, group of 20, larger | 110 | 160 | 45 |   | 2026-04-14T23:27:00Z | 2026-04-14T23:29:25Z | 7 | 4 | 115 | 2947 | sold |
| 29 | GLS | Depression glass, amber bowls | 180 | 250 | 70 |   | 2026-04-14T23:28:00Z | 2026-04-14T23:29:41Z | 2 | 2 | 80 | 2846 | sold |
| 30 | REC | Blues LP, Vanguard | 160 | 225 | 60 |   | 2026-04-14T23:29:00Z | 2026-04-14T23:37:24Z | 10 | 3 | 180 | 2449 | sold |
| 31 | SPT | Duck call, Reelfoot walnut, smaller | 260 | 375 | 100 |   | 2026-04-14T23:30:00Z | 2026-04-14T23:30:00Z | 13 | 4 | 350 | 2093 | sold |
| 32 | REC | Paramount 78, piano blues | 50 | 70 | 20 |   | 2026-04-14T23:31:00Z | 2026-04-14T23:31:00Z | 7 | 3 | 70 | 2839 | sold |
| 33 | REC | Trumpet 78, Sonny Boy Williamson | 110 | 160 | 45 |   | 2026-04-14T23:32:00Z | 2026-04-14T23:32:00Z | 9 | 4 | 135 | 2659 | sold |
| 34 | GLS | Depression glass, green plates | 50 | 70 | 20 |   | 2026-04-14T23:33:00Z | 2026-04-14T23:33:00Z | 2 | 2 | 25 | 2019 | sold |
| 35 | GLS | Fenton ruffled bowl, boxed | 320 | 450 | 130 |   | 2026-04-14T23:34:00Z | 2026-04-14T23:36:57Z | 2 | 2 | 150 | 2295 | sold |
| 36 | SPT | Hunting camp sign | 220 | 300 | 90 |   | 2026-04-14T23:35:00Z | 2026-04-14T23:42:02Z | 11 | 4 | 250 | 2587 | sold |
| 37 | REC | Chess 78, Little Walter, another | 110 | 160 | 45 |   | 2026-04-14T23:36:00Z | 2026-04-14T23:40:28Z | 9 | 5 | 130 | 2070 | sold |
| 38 | GLS | Milk glass compote pair, with wear | 220 | 300 | 90 |   | 2026-04-14T23:37:00Z | 2026-04-14T23:42:00Z | 3 | 3 | 110 | 2117 | sold |
| 39 | GLS | Figurines, bisque pair | 150 | 225 | 60 |   | 2026-04-14T23:38:00Z | 2026-04-14T23:46:11Z | 3 | 3 | 80 | 2255 | sold |
| 40 | QLT | Quilt, improvisational | 180 | 250 | 70 |   | 2026-04-14T23:39:00Z | 2026-04-14T23:44:37Z | 13 | 2 | 235 | 2044 | sold |
| 41 | SPT | Duck stamps, 1950s run, smaller | 120 | 170 | 50 |   | 2026-04-14T23:40:00Z | 2026-04-14T23:49:28Z | 11 | 5 | 170 | 2975 | sold |
| 42 | REC | Trumpet 78, Sonny Boy Williamson, smaller | 50 | 70 | 20 |   | 2026-04-14T23:41:00Z | 2026-04-14T23:46:05Z | 9 | 6 | 80 | 2729 | sold |
| 43 | GLS | Fostoria stemware, 18 pieces, another | 120 | 170 | 50 |   | 2026-04-14T23:42:00Z | 2026-04-14T23:42:00Z | 2 | 2 | 60 | 2604 | sold |
| 44 | SPT | Duck call, Olt A-50, another | 90 | 130 | 35 |   | 2026-04-14T23:43:00Z | 2026-04-14T23:45:17Z | 7 | 5 | 90 | 2120 | sold |
| 45 | REC | Vocalion 78, guitar blues | 180 | 250 | 70 |   | 2026-04-14T23:44:00Z | 2026-04-14T23:47:34Z | 12 | 4 | 260 | 2899 | sold |
| 46 | SPT | Duck call, Arkansas cedar, second example | 320 | 450 | 130 |   | 2026-04-14T23:45:00Z | 2026-04-14T23:49:51Z | 13 | 3 | 350 | 2187 | sold |
| 47 | GLS | Fenton lamp | 70 | 100 | 30 |   | 2026-04-14T23:46:00Z | 2026-04-14T23:46:00Z | 3 | 2 | 45 | 2308 | sold |
| 48 | GLS | China dinner service, blue willow | 80 | 110 | 30 |   | 2026-04-14T23:47:00Z | 2026-04-14T23:49:05Z | 2 | 2 | 35 | 2096 | sold |
| 49 | GLS | Milk glass group of 7 | 80 | 110 | 30 |   | 2026-04-14T23:48:00Z | 2026-04-14T23:48:00Z | 3 | 2 | 40 | 2571 | sold |
| 50 | GLS | China dinner service, gold rim | 150 | 225 | 60 |   | 2026-04-14T23:49:00Z | 2026-04-14T23:51:58Z | 2 | 2 | 80 | 2411 | sold |
| 51 | REC | Vocalion 78, string band, another | 60 | 90 | 25 |   | 2026-04-14T23:50:00Z | 2026-04-14T23:56:15Z | 9 | 2 | 95 | 2902 | sold |
| 52 | REC | 45s box lot, gospel | 320 | 450 | 130 |   | 2026-04-14T23:51:00Z | 2026-04-14T23:56:10Z | 12 | 2 | 425 | 2864 | sold |
| 53 | GLS | Fenton ruffled bowl | 220 | 300 | 90 |   | 2026-04-14T23:52:00Z | 2026-04-14T23:54:49Z | 3 | 2 | 110 | 2767 | sold |
| 54 | SPT | Lures, Creek Chub pair, larger | 90 | 130 | 35 |   | 2026-04-14T23:53:00Z | 2026-04-14T23:57:50Z | 11 | 3 | 130 | 2470 | sold |
| 55 | SPT | Lures, Creek Chub pair | 260 | 375 | 100 |   | 2026-04-14T23:54:00Z | 2026-04-14T23:54:00Z | 13 | 3 | 285 | 2550 | sold |
| 56 | GLS | Waterford tumblers, with wear | 260 | 375 | 100 |   | 2026-04-14T23:55:00Z | 2026-04-14T23:57:16Z | 2 | 2 | 110 | 2846 | sold |
| 57 | SPT | Shell boxes, empty, group of 8, clean | 40 | 60 | 15 |   | 2026-04-14T23:56:00Z | 2026-04-15T00:00:05Z | 8 | 4 | 60 | 2860 | sold |
| 58 | GLS | Depression glass, pink tumblers | 60 | 90 | 25 |   | 2026-04-14T23:57:00Z | 2026-04-15T00:00:17Z | 2 | 2 | 30 | 2530 | sold |
| 59 | QLT | Feed sacks, group of 20 | 260 | 375 | 100 |   | 2026-04-14T23:58:00Z | 2026-04-14T23:59:43Z | 13 | 3 | 350 | 2106 | sold |

… (144 more rows in the original file)
