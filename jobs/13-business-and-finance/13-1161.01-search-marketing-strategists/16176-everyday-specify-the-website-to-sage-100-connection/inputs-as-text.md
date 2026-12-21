# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-04-09\_web\_sage\_meeting\_notes.docx

[Open the file](inputs/2026-04-09_web_sage_meeting_notes.docx) · Word document, 38 KB

#### Meeting Notes: Connecting the Website to Sage 100

Thursday, April 9, 2026, 1:30 PM, Kimberly Road conference room  
Present: Theresa Richardson (General Manager), Glenda McDonald (Controller, notes), Jorge Franklin (Sales and Pricing), Raul West (Warehouse), Dennis Soto (Office Systems), Floyd Reynolds (Web Store), Samir Ortiz (Search Marketing)

##### Purpose

Prices and stock on the website are typed in once a week and are wrong between times. Customers have ordered items we did not have, and Google turns listings down when its figures and ours differ. It was agreed that Sage will be the source for price and stock and that the website will be brought into line with it automatically.

##### Price (Jorge)

- The web price is the counter list price in Sage. Route and customer price levels must never appear on the website.

- A case listing is the single-unit price times the units in the case, less 5 percent, rounded to the cent.

- Promotions in Sage apply to the single unit only. The case listing stays at its regular case price. A promotion shows on the website from its start date through its end date.

- Prices are entered in Sage up to 5:00 PM. They must be right on the website, and in what Google holds, by 6:00 AM the next day.

- A price of zero in Sage means the item is sold by quotation. The page stays up with no price and cannot be bought online.

- The Brightwater increase on liners and hose went into Sage today.

##### Stock (Raul)

- Only Twin Falls stock may be offered. Stock already on a sales order or back order is spoken for.

- Two standard units of every stocked item are kept back for the counter. Cases are offered in whole cases from what is left.

- No back orders on the website. When an item runs out the page stays up and says so.

- Stock on the website should be no more than 30 minutes old from 7:00 AM to 6:00 PM, Monday to Saturday.

- Drop-ship equipment can always be ordered and shows no quantity. It leaves the manufacturer 7 to 10 business days after the order.

- Corrosive and oxidizing cleaners are for pickup or the route truck only. They stay on the website for pickup and are not to be advertised on Google Shopping.

##### Listings (Floyd, Samir)

- The connection must not touch the titles, descriptions, photos, categories or web addresses. The Sage descriptions are for pick tickets.

- When Dennis marks an item inactive it must stop selling on the website the same day. Samir will decide what becomes of the page.

- A newly approved Sage item should reach Floyd as an unpublished draft so that the page can be written before it goes live.

##### Systems (Dennis)

- Nothing inbound through the firewall, and no extra user seat taken during working hours.

- Nothing is to write to Sage this year. Web orders will still be keyed by Floyd. Theresa would like orders to come across automatically in 2027, so the method should leave room for that.

- Someone must be told by email when the connection fails. Dennis for the Sage side, Floyd for the website side.

##### Cost and dates (Glenda, Theresa)

- All costs in the first twelve months: no more than \$9,000. Each year after that: no more than \$3,600.

- Three methods have been quoted or will be by Monday: the Northgate packaged connector, a Visual Integrator export by Sanjay Hunter, and a custom script by Chidi Clark.

- The connection should be live by Monday, May 18, 2026.

- Samir will write the specification. Theresa approves it.

## interface\_method\_quotes.pdf

[Open the file](inputs/interface_method_quotes.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
NORTHGATE COMMERCE CONNECTORS
Spokane, Washington
Quotation Q-26-0418: LedgerLink for Sage 100 and WooCommerce
Prepared for: Glenda McDonald, Rock Creek Milker Supply, Inc., Twin Falls, ID
Date: April 8, 2026. Valid for 45 days.
LedgerLink is a hosted service. A small agent on your Sage server reads Sage through ODBC and sends changes to
our cloud over outbound HTTPS. Our cloud updates your store through the WooCommerce REST API. The agent
does not take a Sage user seat.
Feature
Standard
Professional
Stock update
Every 15 minutes
Every 15 minutes
Price and promotion update
Hourly
Hourly
Choose warehouses; hold-back quantity
Yes
Yes
Listings per Sage item
One
Any number, with unit-of-measure
conversion
Price formulas (for example, case discounts)
No
Yes
Choose which fields are written to the store
Yes
Yes
Custom (UDF) fields
Up to 3
Up to 25
Web orders into Sage sales orders
Included, may be switched on
later
Included, may be switched on later
Failure alerts by email
Yes
Yes
Subscription per month
$279.00
$489.00
One-time charge
Amount
Onboarding, mapping and testing, either plan (about 4 weeks)
$2,900.00
The subscription is billed yearly in advance for a twelve-month term, starting at go-live. Installing the agent on your
server is done by your Sage consultant and is not included; allow 3 hours. Prices are fixed for 36 months. Tax not
included; none applies in Idaho to this service.
Elaine Prescott, Account Manager

--- page 2 of 3 ---
SAWTOOTH BUSINESS SYSTEMS
Sage 100 sales and support, Boise, Idaho
Estimate 2611: Scheduled Visual Integrator export to website
To: Glenda McDonald and Dennis Soto, Rock Creek Milker Supply
From: Sanjay Hunter, Senior Consultant
Date: April 10, 2026
We would build two Visual Integrator export jobs, one for items and prices and one for warehouse quantities. Each
writes a CSV file. A Windows task then sends the file by SFTP to your web host, where an import plugin loads it into
WooCommerce.
Item
Hours or quantity
Rate
Amount
Build and test two export jobs, calculated fields, task and SFTP
script
14 hours
$185.00
$2,590.00
Import plugin and field setup on the website (Chidi Clark)
8 hours
$95.00
$760.00
Import plugin license, per year
1
$299.00
$299.00
After the first year, allow 4 hours a year of our time at $185.00 for changes, and the plugin license.
Please note
• A job needs a free Sage user seat each time it runs, for about 5 minutes. If no seat is free the run is skipped. It can
run as often as you have a seat for it.
• The calculated fields can work out case prices and available quantity. I would need the list of case listings.
• The import plugin loads the whole file each time. With your number of products that is about 6 minutes.
• Web orders could come in later through a Visual Integrator import job. That would be a separate estimate.
• I have assumed that the website SKU and the Sage item code are the same. Where they are not, a cross-reference
must be supplied.
If one of the other two methods is chosen, our time is billed at the same $185.00 an hour: 3 hours to install the
Northgate agent, or 4 hours to set up a read-only ODBC login and one new item field for the script.
We could start the week of April 27 and finish in two weeks.

--- page 3 of 3 ---
Clark Web Services
Chidi Clark, web developer, Twin Falls, Idaho
Estimate for Sage to WooCommerce script
For: Rock Creek Milker Supply, attention Glenda McDonald
April 12, 2026
A Python script on your Sage server, started by Task Scheduler. It reads Sage through the ODBC driver, works out
what each listing should show, compares that with the website, and sends only the differences through the
WooCommerce REST API over HTTPS. No Sage user seat is used. Sage is never written to.
Work
Hours
Read Sage tables, hold last-sent values, compare
12
Rules: cases, promotions, stock held back, drop-ship, inactive
10
REST API updates, retries, draft products
9
Log, email alerts, run lock
5
Feed plugin changes for Google
3
Testing on the staging site and first load
5
Total: 44 hours at $95.00
$4,180.00
Support from go-live: 2 hours a month at $95.00, billed monthly. This covers WordPress, WooCommerce and Sage
updates that affect the script, and small rule changes.
Sanjay Hunter must first set up a read-only ODBC login and one new item field. His time is on his own estimate.
Notes
• I can run it as often as every 10 minutes. A full comparison of your catalog takes under 2 minutes.
• One Sage item can feed any number of listings, provided I have a table that says which is which.
• Code and setup notes would be kept in a repository that belongs to Rock Creek.
• Bringing web orders into Sage is not included. It would need a Visual Integrator import or similar on the Sage side
and could be added to this design later.
• I could start April 27 and would need about two and a half weeks, including testing.
```

## merchant\_center\_item\_issues\_2026-04-13.csv

[Open the file](inputs/merchant_center_item_issues_2026-04-13.csv) · CSV table, 20 KB

| Item ID | Title | Issue | Attribute | Status | Value in product data | Value on landing page | Country | Last detected |
|---|---|---|---|---|---|---|---|---|
| 2081 | Calder Ridge Calf Bottle with Nipple, 3 qt | Mismatched product availability | availability | Disapproved | out\_of\_stock | in\_stock | US | 2026-04-07 |
| 2103 | Calder Ridge Snap-On Calf Nipple, Black | Mismatched product availability | availability | Disapproved | out\_of\_stock | in\_stock | US | 2026-04-08 |
| 2244 | Brightwater Long-Handle Bulk Tank Brush, 60 in | Mismatched product availability | availability | Disapproved | out\_of\_stock | in\_stock | US | 2026-04-07 |
| 2330 | Trimline Hoof Nipper, 14 in | Mismatched product availability | availability | Disapproved | out\_of\_stock | in\_stock | US | 2026-04-07 |
| 2358 | Trimline Wood Hoof Blocks, 10-Pack | Mismatched product availability | availability | Disapproved | out\_of\_stock | in\_stock | US | 2026-04-08 |
| 2440 | Calder Ridge Hook-and-Loop Leg Bands, Red, 10-Pack | Mismatched product availability | availability | Disapproved | out\_of\_stock | in\_stock | US | 2026-04-07 |
| 2528 | Pasturelle Mastitis Test Paddle, 4-Cup | Mismatched product availability | availability | Disapproved | out\_of\_stock | in\_stock | US | 2026-04-07 |
| 2075 | Calder Ridge Calf Bottle with Nipple, 2 qt | Mismatched product price | price | Disapproved | 7.03 USD | 7.40 USD | US | 2026-04-07 |
| 2091 | Calder Ridge Screw-On Calf Nipple, Red | Mismatched product price | price | Disapproved | 2.70 USD | 2.60 USD | US | 2026-04-07 |
| 2106 | Calder Ridge Esophageal Calf Feeder, 2.5 qt, Stainless Probe | Mismatched product price | price | Disapproved | 37.35 USD | 38.50 USD | US | 2026-04-07 |
| 2112 | Calder Ridge Esophageal Calf Feeder, 2.5 qt, Plastic Probe | Mismatched product price | price | Disapproved | 23.51 USD | 24.75 USD | US | 2026-04-08 |
| 2130 | Calder Ridge Flat-Back Calf Pail, 8 qt, Green | Mismatched product price | price | Disapproved | 7.23 USD | 6.95 USD | US | 2026-04-07 |
| 2206 | Calder Ridge Colostrum Storage Bags, 4 qt, 25-Pack | Mismatched product price | price | Disapproved | 58.75 USD | 49.95 USD | US | 2026-04-08 |
| 2261 | Brightwater Pipeline Brush, 2 in, Nylon | Mismatched product price | price | Disapproved | 13.10 USD | 13.65 USD | US | 2026-04-07 |
| 2312 | Trimline Hoof Knife, Right Hand | Mismatched product price | price | Disapproved | 19.21 USD | 19.80 USD | US | 2026-04-07 |
| 2372 | Trimline Cohesive Hoof Wrap, 4 in, Box of 18 | Mismatched product price | price | Disapproved | 28.71 USD | 29.60 USD | US | 2026-04-07 |
| 2395 | Trimline Footbath Mat, 36 x 72 in | Mismatched product price | price | Disapproved | 153.26 USD | 158.00 USD | US | 2026-04-08 |
| 2413 | Calder Ridge Numbered Calf Ear Tags, 1-25 | Mismatched product price | price | Disapproved | 31.44 USD | 32.75 USD | US | 2026-04-08 |
| 2452 | Calder Ridge Hook-and-Loop Leg Bands, Green, 10-Pack | Mismatched product price | price | Disapproved | 12.10 USD | 12.60 USD | US | 2026-04-08 |
| 2470 | Calder Ridge Tail Paint Sticks, Orange, Box of 12 | Mismatched product price | price | Disapproved | 25.90 USD | 24.90 USD | US | 2026-04-08 |
| 2474 | Calder Ridge Tail Paint Sticks, Green, Box of 12 | Mismatched product price | price | Disapproved | 23.90 USD | 24.90 USD | US | 2026-04-07 |
| 2740 | Norden Parlor Control Panel, 8-Stall | Missing product price | price | Disapproved |   |   | US | 2026-04-12 |
| 2744 | Refurbished 600 gal Bulk Milk Tank | Missing product price | price | Disapproved |   |   | US | 2026-04-12 |
| 2754 | Norden Automatic Take-Off Retrofit, per Stall | Missing product price | price | Disapproved |   |   | US | 2026-04-12 |
| 2575 | Cascade Clean Chlorinated Alkaline Pipeline Cleaner, 5 gal | Missing shipping information | shipping | Disapproved |   |   | US | 2026-04-12 |
| 2582 | Cascade Clean Chlorinated Alkaline Pipeline Cleaner, 15 gal | Missing shipping information | shipping | Disapproved |   |   | US | 2026-04-12 |
| 2590 | Cascade Clean Acid Rinse, 5 gal | Missing shipping information | shipping | Disapproved |   |   | US | 2026-04-12 |
| 2597 | Cascade Clean Acid Rinse, 15 gal | Missing shipping information | shipping | Disapproved |   |   | US | 2026-04-12 |
| 2605 | Cascade Clean 12.5% Chlorine Sanitizer, 5 gal | Missing shipping information | shipping | Disapproved |   |   | US | 2026-04-12 |
| 2616 | Cascade Clean Peracetic Acid Sanitizer, 5 gal | Missing shipping information | shipping | Disapproved |   |   | US | 2026-04-12 |
| 2625 | Cascade Clean Milkstone Remover, 1 gal | Missing shipping information | shipping | Disapproved |   |   | US | 2026-04-12 |
| 2629 | Cascade Clean Chlorinated Alkaline Powder, 50 lb | Missing shipping information | shipping | Disapproved |   |   | US | 2026-04-12 |
| 1042 | 14 inch Hoof Nippers - Trimline | Missing GTIN | gtin | Limited visibility |   |   | US | 2026-04-12 |
| 1053 | Goat Inflations One Piece Rubber (Pair) | Missing GTIN | gtin | Limited visibility |   |   | US | 2026-04-12 |
| 1059 | Brightwater 21 mm Round Rubber Milking Liners, Set of 4 | Missing GTIN | gtin | Limited visibility |   |   | US | 2026-04-12 |
| 1064 | Brightwater 21 mm Round Rubber Milking Liners, Set of 4 (Case of 6) | Missing GTIN | gtin | Limited visibility |   |   | US | 2026-04-12 |
| 1068 | Brightwater 22 mm Round Rubber Milking Liners, Set of 4 | Missing GTIN | gtin | Limited visibility |   |   | US | 2026-04-12 |
| 1074 | Brightwater 22 mm Round Rubber Milking Liners, Set of 4 (Case of 6) | Missing GTIN | gtin | Limited visibility |   |   | US | 2026-04-12 |
| 1092 | Brightwater 23 mm Round Rubber Milking Liners, Set of 4 | Missing GTIN | gtin | Limited visibility |   |   | US | 2026-04-12 |
| 1110 | Brightwater 21 mm Square Vented Milking Liners, Set of 4 | Missing GTIN | gtin | Limited visibility |   |   | US | 2026-04-12 |
| 1122 | Brightwater 22 mm Square Vented Milking Liners, Set of 4 | Missing GTIN | gtin | Limited visibility |   |   | US | 2026-04-12 |
| 1131 | Brightwater 20 mm Jersey Milking Liners, Set of 4 | Missing GTIN | gtin | Limited visibility |   |   | US | 2026-04-12 |
| 1148 | Brightwater 21 mm Round Silicone Milking Liners, Set of 4 | Missing GTIN | gtin | Limited visibility |   |   | US | 2026-04-12 |
| 1156 | Brightwater 21 mm Round Silicone Milking Liners, Set of 4 (Case of 6) | Missing GTIN | gtin | Limited visibility |   |   | US | 2026-04-12 |
| 1160 | Brightwater 22 mm Triangular Silicone Milking Liners, Set of 4 | Missing GTIN | gtin | Limited visibility |   |   | US | 2026-04-12 |
| 1172 | Brightwater Goat Milking Inflations, One-Piece, Pair | Missing GTIN | gtin | Limited visibility |   |   | US | 2026-04-12 |
| 1186 | Brightwater Goat Silicone Milking Inflations, Pair | Missing GTIN | gtin | Limited visibility |   |   | US | 2026-04-12 |
| 1199 | Norden 21-05 Triangular Vented Liners, Set of 4 | Missing GTIN | gtin | Limited visibility |   |   | US | 2026-04-12 |
| 1215 | Norden 21-07 Triangular Vented Liners, Set of 4 | Missing GTIN | gtin | Limited visibility |   |   | US | 2026-04-12 |
| 1224 | Norden Stainless Teat Cup Shell, 5-7/8 in | Missing GTIN | gtin | Limited visibility |   |   | US | 2026-04-12 |
| 1231 | Norden Lightweight Stainless Teat Cup Shell, 5-7/8 in | Missing GTIN | gtin | Limited visibility |   |   | US | 2026-04-12 |
| 1240 | Norden Double-Ended Liner Brush | Missing GTIN | gtin | Limited visibility |   |   | US | 2026-04-12 |
| 1248 | Brightwater Clear PVC Milk Hose, 5/8 in x 100 ft | Missing GTIN | gtin | Limited visibility |   |   | US | 2026-04-12 |
| 1267 | Brightwater Clear PVC Milk Hose, 9/16 in x 100 ft | Missing GTIN | gtin | Limited visibility |   |   | US | 2026-04-12 |
| 1283 | Brightwater Clear PVC Milk Hose, 3/4 in x 100 ft | Missing GTIN | gtin | Limited visibility |   |   | US | 2026-04-12 |
| 1293 | Brightwater Silicone Milk Hose, 5/8 in x 50 ft | Missing GTIN | gtin | Limited visibility |   |   | US | 2026-04-12 |
| 1305 | Brightwater Twin Pulsator Tubing, Black, 9/32 in x 100 ft | Missing GTIN | gtin | Limited visibility |   |   | US | 2026-04-12 |
| 1322 | Brightwater Single Pulsator Tubing, Clear, 9/32 in x 100 ft | Missing GTIN | gtin | Limited visibility |   |   | US | 2026-04-12 |
| 1339 | Brightwater Rubber Vacuum Hose, 3/4 in x 50 ft | Missing GTIN | gtin | Limited visibility |   |   | US | 2026-04-12 |

… (118 more rows in the original file)

## sage100\_item\_extract\_2026-04-13.xlsx

[Open the file](inputs/sage100_item_extract_2026-04-13.xlsx) · Excel workbook, 38 KB

**Sheet: CI\_Item**

| ItemCode | ItemCodeDesc | ItemType | ProductLine | InactiveItem | InternetEnabled | StandardUnitOfMeasure | SalesUnitOfMeasure | SalesUMConvFctr | StandardUnitPrice | SaleMethod | SalesPromotionPrice | SaleStartingDate | SaleEndingDate | ShipWeight | DefaultWarehouseCode |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 004510 | LINER RBR 21MM RND STD SET/4 | 1 | LINR | N | Y | SET | CASE | 6 | 21.4 |   |   |   |   | 1.6 | 000 |
| 004511 | LINER RBR 22MM RND STD SET/4 | 1 | LINR | N | Y | SET | CASE | 6 | 21.4 |   |   |   |   | 1.6 | 000 |
| 004512 | LINER RBR 23MM RND STD SET/4 | 1 | LINR | N | Y | SET | CASE | 6 | 21.9 |   |   |   |   | 1.7 | 000 |
| 004518 | LINER RBR 21MM SQ VNTD SET/4 | 1 | LINR | N | Y | SET | CASE | 6 | 24.75 |   |   |   |   | 1.7 | 000 |
| 004519 | LINER RBR 22MM SQ VNTD SET/4 | 1 | LINR | Y | Y | SET | CASE | 6 | 24.75 |   |   |   |   | 1.7 | 000 |
| 004524 | LINER RBR 20MM JERSEY SET/4 | 1 | LINR | N | Y | SET | CASE | 6 | 23.1 |   |   |   |   | 1.5 | 000 |
| 004530 | LINER SIL 21MM RND SET/4 | 1 | LINR | N | Y | SET | CASE | 6 | 58.6 |   |   |   |   | 1.4 | 000 |
| 004531 | LINER SIL 22MM TRI SET/4 | 1 | LINR | N | Y | SET | CASE | 6 | 61.25 |   |   |   |   | 1.4 | 000 |
| 004540 | LINER GOAT RBR 1PC PAIR | 1 | LINR | N | Y | SET | CASE | 6 | 13.8 |   |   |   |   | 0.5 | 000 |
| 004541 | LINER GOAT SIL PAIR | 1 | LINR | N | Y | SET | CASE | 6 | 27.95 |   |   |   |   | 0.5 | 000 |
| 005110 | MILK TUBE CLR PVC 5/8 X 100FT | 1 | TUBE | N | Y | ROLL | ROLL | 1 | 128.5 |   |   |   |   | 22 | 000 |
| 005110-FT | MILK TUBE PVC 5/8 CUT PER FT | 1 | TUBE | N | N | FOOT | FOOT | 1 | 1.65 |   |   |   |   |   | 000 |
| 005111 | MILK TUBE CLR PVC 9/16 X 100FT | 1 | TUBE | N | Y | ROLL | ROLL | 1 | 117.25 |   |   |   |   | 20 | 000 |
| 005112 | MILK TUBE CLR PVC 3/4 X 100FT | 1 | TUBE | N | Y | ROLL | ROLL | 1 | 162 |   |   |   |   | 27 | 000 |
| 005120 | MILK TUBE SIL 5/8 X 50FT | 1 | TUBE | N | Y | ROLL | ROLL | 1 | 214 |   |   |   |   | 12 | 000 |
| 005130 | PULS TUBE TWIN BLK 9/32 X 100 | 1 | TUBE | N | Y | ROLL | ROLL | 1 | 74.8 |   |   |   |   | 11 | 000 |
| 005131 | PULS TUBE SNGL CLR 9/32 X 100 | 1 | TUBE | N | Y | ROLL | ROLL | 1 | 46.9 |   |   |   |   | 6 | 000 |
| 005140 | VAC HOSE RBR 3/4 X 50FT | 1 | TUBE | N | Y | ROLL | ROLL | 1 | 96.4 |   |   |   |   | 19 | 000 |
| 005140-FT | VAC HOSE RBR 3/4 CUT PER FT | 1 | TUBE | N | N | FOOT | FOOT | 1 | 2.35 |   |   |   |   |   | 000 |
| 006201 | GSKT PIPELINE 1-1/2 EPDM | 1 | PART | N | Y | EACH | EACH | 1 | 1.85 |   |   |   |   | 0.1 | 000 |
| 006202 | GSKT PIPELINE 2 EPDM | 1 | PART | N | Y | EACH | EACH | 1 | 2.1 |   |   |   |   | 0.1 | 000 |
| 006203 | GSKT PIPELINE 3 EPDM | 1 | PART | N | Y | EACH | EACH | 1 | 3.25 |   |   |   |   | 0.1 | 000 |
| 006210 | CLAMP TRI 2IN SS304 | 1 | PART | N | Y | EACH | EACH | 1 | 9.7 |   |   |   |   | 0.5 | 000 |
| 006211 | CLAMP TRI 3IN SS304 | 1 | PART | N | Y | EACH | EACH | 1 | 12.4 |   |   |   |   | 0.7 | 000 |
| 006220 | MILK INLET 2IN X 5/8 SS | 1 | PART | N | Y | EACH | EACH | 1 | 23.5 |   |   |   |   |   | 000 |
| 006230 | DIAPHRAGM MILK PUMP 6IN | 1 | PART | N | Y | EACH | EACH | 1 | 41.75 |   |   |   |   | 0.6 | 000 |
| 006231 | SEAL KIT MILK PUMP CTFGL 1.5HP | 1 | PART | N | Y | EACH | EACH | 1 | 36.2 |   |   |   |   | 0.3 | 000 |
| 006290 | FERRULE WELD 2IN SS | 1 | PART | N | N | EACH | EACH | 1 | 7.4 |   |   |   |   |   | 000 |
| 006291 | FERRULE WELD 3IN SS | 1 | PART | N | N | EACH | EACH | 1 | 9.85 |   |   |   |   |   | 000 |
| 006295 | ELBOW 2IN 90DEG WELD SS | 1 | PART | N | N | EACH | EACH | 1 | 16.7 |   |   |   |   |   | 000 |
| 007301 | TOWEL MICROFBR BLUE 16X16 24PK | 1 | TOWL | N | Y | PACK | CASE | 6 | 34.6 |   |   |   |   | 3.2 | 000 |
| 007302 | TOWEL MICROFBR GRN 16X16 24PK | 1 | TOWL | N | Y | PACK | CASE | 6 | 34.6 |   |   |   |   | 3.2 | 000 |
| 007310 | TOWEL TERRY WHT 12X12 48PK | 1 | TOWL | N | Y | PACK | CASE | 6 | 39.95 |   |   |   |   | 4.1 | 000 |
| 007320 | TOWEL PAPER BRN SNGL 2500CT | 1 | TOWL | N | Y | PACK | CASE | 6 | 31.8 |   |   |   |   | 14 | 000 |
| 007330 | WIPE UDDER MOIST 500CT TUB | 1 | TOWL | N | Y | PACK | CASE | 6 | 28.7 |   |   |   |   | 7.5 | 000 |
| 007340 | DISPENSER WIPE TUB WALL MNT SS | 1 | TOWL | N | Y | EACH | EACH | 1 | 44.5 |   |   |   |   | 3.6 | 000 |
| 007341 | LAUNDRY BAG MESH TOWEL 30X40 | 1 | TOWL | N | Y | EACH | EACH | 1 | 12.25 |   |   |   |   | 0.4 | 000 |
| 008101 | FILTER SOCK 2-1/4X24 100CT | 1 | FILT | N | Y | BOX | CASE | 10 | 22.75 |   |   |   |   | 2.4 | 000 |
| 008102 | FILTER SOCK 4-7/8X17 100CT | 1 | FILT | N | Y | BOX | CASE | 10 | 26.4 |   |   |   |   | 2.8 | 000 |
| 008103 | FILTER SOCK 4-7/8X24 100CT | 1 | FILT | N | Y | BOX | CASE | 10 | 31.15 |   |   |   |   | 3.4 | 000 |
| 008104 | FILTER SOCK 4-7/8X33.5 100CT | 1 | FILT | N | Y | BOX | CASE | 10 | 38.9 |   |   |   |   | 4.5 | 000 |
| 008110 | FILTER DISC 6-1/2 100CT | 1 | FILT | N | Y | BOX | CASE | 10 | 11.6 |   |   |   |   | 1.1 | 000 |
| 008150 | FILTER SPRING SS 24IN | 1 | FILT | N | Y | EACH | EACH | 1 | 19.4 |   |   |   |   | 0.8 | 000 |
| 008151 | STRAINER SS 10QT | 1 | FILT | N | Y | EACH | EACH | 1 | 86 |   |   |   |   | 3.5 | 000 |
| 008190 | FILTER SOCK SPEC LEN CUT | 1 | FILT | N | N | BOX | BOX | 1 | 44 |   |   |   |   |   | 000 |
| 009201 | BRUSH TANK LNG HDL 60IN NYL | 1 | BRSH | N | Y | EACH | EACH | 1 | 32.4 |   |   |   |   | 2.8 | 000 |
| 009202 | BRUSH PIPELINE 2IN NYL | 1 | BRSH | N | Y | EACH | EACH | 1 | 13.65 |   |   |   |   | 0.4 | 000 |
| 009203 | BRUSH PIPELINE 3IN NYL | 1 | BRSH | N | Y | EACH | EACH | 1 | 16.1 |   |   |   |   | 0.5 | 000 |
| 009204 | BRUSH UTILITY GONG BLU | 1 | BRSH | N | Y | EACH | EACH | 1 | 8.4 |   |   |   |   | 0.6 | 000 |
| 009205 | BRUSH INFLATION CURVED | 1 | BRSH | Y | Y | EACH | EACH | 1 | 6.75 |   |   |   |   | 0.2 | 000 |
| 009206 | BRUSH VALVE SET 4PC | 1 | BRSH | N | Y | EACH | EACH | 1 | 17.9 |   |   |   |   | 0.5 | 000 |
| 009210 | SPONGE PIPELINE SWAB 2IN 10PK | 1 | BRSH | N | Y | EACH | EACH | 1 | 15.25 |   |   |   |   | 0.3 | 000 |
| 009211 | SQUEEGEE PARLOR 24IN CURVED | 1 | BRSH | N | Y | EACH | EACH | 1 | 38.6 |   |   |   |   | 3.9 | 000 |
| 009290 | BRUSH CIP ROBOT SPARE | 1 | BRSH | N | N | EACH | EACH | 1 | 57 |   |   |   |   |   | 000 |
| BW-OLD-18 | LINER RBR 18MM OBS STYLE S/4 | 1 | LINR | Y | N | SET | SET | 1 | 19.1 |   |   |   |   |   | 000 |
| CC-ACD-15 | CIP ACID RINSE 15GAL | 1 | CHEM | N | Y | EACH | EACH | 1 | 186 |   |   |   |   | 162 | 000 |
| CC-ACD-5 | CIP ACID RINSE 5GAL | 1 | CHEM | N | Y | EACH | EACH | 1 | 71.5 |   |   |   |   | 54 | 000 |
| CC-ACD-55 | CIP ACID RINSE 55GAL | 1 | CHEM | N | N | DRUM | DRUM | 1 | 610 |   |   |   |   |   | 000 |
| CC-ALK-15 | CIP CHLOR ALK LIQ 15GAL | 1 | CHEM | N | Y | EACH | EACH | 1 | 158 |   |   |   |   | 165 | 000 |

… (133 more rows and more columns in the original file)

**Sheet: IM\_ItemWarehouse**

| ItemCode | WarehouseCode | QuantityOnHand | QuantityOnSalesOrder | QuantityOnBackOrder | QuantityOnPurchaseOrder | ReorderPointQty | BinLocation |
|---|---|---|---|---|---|---|---|
| 004510 | 000 | 99 | 6 | 0 | 36 | 4 | E08-5 |
| 004510 | 001 | 3 | 0 | 0 | 0 | 2 | J5-2 |
| 004511 | 000 | 119 | 0 | 0 | 0 | 4 | F13-1 |
| 004512 | 000 | 122 | 2 | 0 | 0 | 10 | E08-5 |
| 004512 | 001 | 9 | 0 | 0 | 0 | 2 | J1-4 |
| 004518 | 000 | 104 | 10 | 0 | 0 | 12 | C08-2 |
| 004518 | 101 | 6 | 0 | 0 | 0 | 0 |   |
| 004518 | 102 | 5 | 0 | 0 | 0 | 0 |   |
| 004519 | 000 | 0 | 0 | 0 | 0 | 10 | D08-2 |
| 004519 | 101 | 5 | 0 | 0 | 0 | 0 |   |
| 004519 | 102 | 1 | 0 | 0 | 0 | 0 |   |
| 004524 | 000 | 110 | 12 | 0 | 0 | 10 | E14-4 |
| 004530 | 000 | 9 | 6 | 0 | 0 | 4 | C11-2 |
| 004530 | 001 | 13 | 0 | 0 | 0 | 2 | J1-1 |
| 004530 | 101 | 8 | 0 | 0 | 0 | 0 |   |
| 004530 | 102 | 9 | 0 | 0 | 0 | 0 |   |
| 004531 | 000 | 41 | 10 | 0 | 36 | 12 | D13-5 |
| 004531 | 001 | 13 | 0 | 0 | 0 | 2 | J5-1 |
| 004540 | 000 | 98 | 4 | 0 | 12 | 4 | F02-3 |
| 004540 | 001 | 4 | 0 | 0 | 0 | 2 | J6-4 |
| 004541 | 000 | 3 | 0 | 0 | 12 | 6 | C11-5 |
| 004541 | 001 | 9 | 0 | 0 | 0 | 2 | J1-1 |
| 005110 | 000 | 6 | 0 | 0 | 36 | 6 | B03-2 |
| 005110 | 001 | 5 | 1 | 0 | 0 | 2 | J5-3 |
| 005110-FT | 000 | 101 | 0 | 0 | 0 | 6 | C03-1 |
| 005111 | 000 | 1 | 0 | 0 | 24 | 10 | D11-1 |
| 005111 | 001 | 2 | 0 | 0 | 0 | 2 | J1-4 |
| 005112 | 000 | 16 | 2 | 0 | 0 | 12 | A04-5 |
| 005112 | 001 | 13 | 1 | 0 | 0 | 2 | J5-1 |
| 005120 | 000 | 0 | 2 | 0 | 36 | 12 | E06-4 |
| 005120 | 001 | 10 | 0 | 0 | 0 | 2 | J2-1 |
| 005130 | 000 | 21 | 3 | 0 | 0 | 4 | A09-1 |
| 005130 | 001 | 8 | 0 | 0 | 0 | 2 | J1-3 |
| 005131 | 000 | 33 | 0 | 0 | 24 | 4 | F01-2 |
| 005140 | 000 | 17 | 0 | 0 | 0 | 4 | C09-2 |
| 005140 | 001 | 13 | 0 | 0 | 0 | 2 | J4-3 |
| 005140-FT | 000 | 98 | 6 | 0 | 36 | 6 | A11-1 |
| 006201 | 000 | 106 | 0 | 0 | 36 | 6 | C13-5 |
| 006201 | 101 | 8 | 0 | 0 | 0 | 0 |   |
| 006201 | 102 | 1 | 0 | 0 | 0 | 0 |   |
| 006202 | 000 | 125 | 0 | 0 | 0 | 4 | C08-3 |
| 006202 | 102 | 5 | 0 | 0 | 0 | 0 |   |
| 006203 | 000 | 164 | 0 | 0 | 24 | 12 | F08-2 |
| 006203 | 101 | 1 | 0 | 0 | 0 | 0 |   |
| 006203 | 102 | 2 | 0 | 0 | 0 | 0 |   |
| 006210 | 000 | 98 | 8 | 0 | 36 | 12 | A10-3 |
| 006211 | 000 | 60 | 1 | 0 | 24 | 12 | C01-2 |
| 006220 | 000 | 52 | 4 | 0 | 12 | 6 | C02-5 |
| 006230 | 000 | 2 | 0 | 0 | 0 | 4 | A14-4 |
| 006230 | 001 | 13 | 0 | 0 | 0 | 2 | J4-3 |
| 006231 | 000 | 59 | 4 | 0 | 24 | 6 | A06-5 |
| 006290 | 000 | 75 | 1 | 0 | 36 | 6 | A09-1 |
| 006291 | 000 | 97 | 3 | 0 | 36 | 10 | A04-3 |
| 006291 | 001 | 5 | 0 | 0 | 0 | 2 | J3-2 |
| 006291 | 101 | 7 | 0 | 0 | 0 | 0 |   |
| 006291 | 102 | 8 | 0 | 0 | 0 | 0 |   |
| 006295 | 000 | 78 | 1 | 0 | 0 | 6 | D02-5 |
| 007301 | 000 | 69 | 0 | 0 | 24 | 6 | C11-4 |
| 007301 | 001 | 10 | 2 | 0 | 0 | 2 | J3-3 |

… (257 more rows in the original file)

## sage100\_system\_sheet.docx

[Open the file](inputs/sage100_system_sheet.docx) · Word document, 39 KB

#### Sage 100 System Sheet

Rock Creek Milker Supply, Inc., 1840 Kimberly Road, Twin Falls, ID 83301  
Kept by Dennis Soto, Office Systems. Revision 14, April 13, 2026.

##### Installation

| **Item**           | **Detail**                                                                                                                                     |
|--------------------|------------------------------------------------------------------------------------------------------------------------------------------------|
| Product            | Sage 100 Advanced 2023, on premises. Company code RCM.                                                                                         |
| Server             | RCM-SAGE01, Windows Server 2019, in the Kimberly Road office. Mountain Time.                                                                   |
| Modules            | General Ledger, AR, AP, Inventory Management, Sales Order, Purchase Order, Bar Code, Visual Integrator.                                        |
| User seats         | 14\. All 14 are normally in use from 8:00 AM to 5:30 PM, Monday to Friday, and most of Saturday morning.                                       |
| ODBC               | Sage 100 ODBC driver, DSN "SOTAMAS90", 32- and 64-bit. Read only. Reading through ODBC does not take a user seat.                              |
| Visual Integrator  | Licensed. Jobs can be started from Windows Task Scheduler. A job takes one user seat while it runs and stops with an error if no seat is free. |
| Web services / API | Not installed. There is no plan to install them.                                                                                               |
| Backup             | Every night 11:00 PM to 12:30 AM. Data files are locked and nothing can read them during that time.                                            |
| Sunday maintenance | 12:30 AM to 2:00 AM Sunday, files locked again for rebuilds.                                                                                   |
| Internet           | Fiber, static address. The firewall allows outbound HTTPS and SFTP. No inbound ports are open and none will be opened.                         |
| Script host        | Task Scheduler and Python 3.12 are on RCM-SAGE01. Service accounts can be made on request.                                                     |

##### Warehouses

| **Code** | **Location**              | **Remarks**                                            |
|----------|---------------------------|--------------------------------------------------------|
| 000      | Twin Falls, Kimberly Road | Counter and all parcel shipping                        |
| 001      | Jerome                    | Route stock. Nothing ships to web customers from here. |
| 101, 102 | Route trucks 1 and 2      | Loaded each morning, counted Fridays                   |

##### Fields in the item extract

The extract has two sheets, named for the Sage tables. CI_Item has every item in the product lines we sell on the web, whether or not the item itself is on the web. Service and charge items are in there because they share the product lines.

| **Table.Field**                                                           | **Meaning here**                                                                                                                                                                                 |
|---------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| CI_Item.ItemCode                                                          | Text, up to 30 characters. Older Brightwater items are six digits and start with zeros.                                                                                                          |
| CI_Item.ItemCodeDesc                                                      | Counter description. Abbreviated so that it fits pick tickets.                                                                                                                                   |
| CI_Item.ItemType                                                          | 1 = regular item, 5 = miscellaneous charge or service                                                                                                                                            |
| CI_Item.InactiveItem                                                      | Y = no longer sold. Set by Dennis.                                                                                                                                                               |
| CI_Item.InternetEnabled                                                   | Y = approved for the website. Set by Floyd.                                                                                                                                                      |
| CI_Item.StandardUnitOfMeasure                                             | The unit that stock is counted in and that StandardUnitPrice is for. A liner SET is four liners; a glove BOX is one box.                                                                         |
| CI_Item.SalesUnitOfMeasure, SalesUMConvFctr                               | Larger selling unit, and the number of standard units in it. CASE and 6 means six standard units to the case. 1 = no case pack.                                                                  |
| CI_Item.StandardUnitPrice                                                 | Counter list price for one standard unit. Customer and route price levels are in IM_PriceCode, which is not in the extract.                                                                      |
| CI_Item.SaleMethod, SalesPromotionPrice, SaleStartingDate, SaleEndingDate | Promotion. P = promotional price for one standard unit. Both dates are inclusive. Old promotions are left on the item until they are overwritten.                                                |
| CI_Item.ShipWeight                                                        | Pounds for one standard unit. Stored as text. Blank on a few items.                                                                                                                              |
| CI_Item.UDF_BRAND, UDF_MFG_PART                                           | Brand and manufacturer part number. Rock Creek is our own label and has no manufacturer number.                                                                                                  |
| CI_Item.UDF_UPC                                                           | UPC-A of one standard unit, typed in from the package. Some were typed without the leading zero and some may have typing errors. Own-label items have none. We hold no separate codes for cases. |
| CI_Item.UDF_HAZMAT                                                        | Y = corrosive or oxidizer, not sent by parcel                                                                                                                                                    |
| CI_Item.UDF_DROPSHIP                                                      | Y = ships from the manufacturer. We hold no stock.                                                                                                                                               |
| CI_Item.DateUpdated                                                       | Last change to the item record                                                                                                                                                                   |
| IM_ItemWarehouse                                                          | One row per item and warehouse. All quantities are in the standard unit. QuantityOnSalesOrder and QuantityOnBackOrder are separate figures and neither has been taken off QuantityOnHand.        |

New user-defined fields can be added to CI_Item. Sanjay Hunter does this for us and it takes him under an hour per field, with everyone out of Sage.

## website\_and\_merchant\_center\_setup.docx

[Open the file](inputs/website_and_merchant_center_setup.docx) · Word document, 39 KB

#### Website and Google Merchant Center Setup

www.rockcreekmilker.com  
Prepared by Floyd Reynolds, Web Store Coordinator, with Chidi Clark, Clark Web Services. April 13, 2026.

##### Store

| **Item**                                                | **Detail**                                                                                                                                                                                                        |
|---------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Platform                                                | WordPress 6.9, WooCommerce 10.4, PHP 8.3 on a managed host. Time zone set to Mountain Time.                                                                                                                       |
| API                                                     | WooCommerce REST API (wc/v3) is on, over HTTPS. No keys are issued at present. Batch updates take up to 100 products per call.                                                                                    |
| Files                                                   | SFTP account available. WP-Cron is run from the host every 5 minutes.                                                                                                                                             |
| Products                                                | 166 published. All are Simple products. A case is its own listing, with "-CS" after the item code.                                                                                                                |
| SKUs                                                    | Entered by three different people since 2022. Most are the Sage item code. Some lost their dashes or leading zeros, and some are the manufacturer part number.                                                    |
| Web-only listings                                       | Gift certificate, the May maintenance school and the starter bundle. These are not in Sage and should be left as they are.                                                                                        |
| Titles, descriptions, photos, categories, web addresses | Written by Samir and Floyd for search. SEO titles and meta descriptions are in the SEO plugin.                                                                                                                    |
| GTIN field                                              | WooCommerce has one on the Inventory tab of each product. We have never filled it in.                                                                                                                             |
| Prices and stock                                        | Typed in on Tuesday mornings by Floyd from the Sage Stock Status report, which adds Twin Falls and Jerome together.                                                                                               |
| Page cache                                              | Product pages are kept for 10 hours. A page is cleared when its product is saved in the admin screens or through the REST API. It is not cleared when the database is written to directly or by the CSV importer. |
| Page markup                                             | Product structured data (JSON-LD) is produced by the theme from the WooCommerce price, sale price, stock status, SKU and GTIN fields.                                                                             |
| Redirects                                               | Redirect plugin installed. 301s can be added by hand or by CSV.                                                                                                                                                   |
| Shipping classes                                        | pickup-only (cleaning chemicals), drop-ship-freight (equipment), oversize, and none. No shipping rate exists for pickup-only.                                                                                     |

##### Order statuses

| **Status** | **When it is set**                                                                                                  |
|------------|---------------------------------------------------------------------------------------------------------------------|
| Processing | Paid on the website, not yet in Sage                                                                                |
| Keyed      | Our own status. Floyd sets it when he has entered the order in Sage, at about 10:00 AM and 3:00 PM on working days. |
| Completed  | Shipped or picked up                                                                                                |

WooCommerce takes the quantity off its own stock figure when the order is paid. On average there are 9 web orders a day.

##### Product feed to Google

The feed is made by the Cart Feed Composer plugin (version 3.2). It writes one XML file. It can be set to run hourly, twice a day or daily at a chosen time. It can fill an attribute from any product field or custom field, use a fixed value, and leave products out by shipping class, category or custom field.

| **Setting**                                  | **Now**                                                               |
|----------------------------------------------|-----------------------------------------------------------------------|
| Feed built                                   | Daily, 2:00 AM                                                        |
| Merchant Center fetch                        | Daily, 3:00 AM Mountain. Scheduled fetch, primary source.             |
| Products in feed                             | All published products except the Gift Certificates & Events category |
| Automatic item updates (price, availability) | Off                                                                   |
| Shipping                                     | Set up in Merchant Center by weight. Ground, continental U.S.         |
| Used for                                     | Shopping ads (since 2023) and free listings                           |

Attributes sent today:

| **Google attribute**                                                             | **Filled from**                                                   |
|----------------------------------------------------------------------------------|-------------------------------------------------------------------|
| id                                                                               | WooCommerce product ID. Ad history is held against these numbers. |
| title, description, link, image_link                                             | Product name, short description, page address, main photo         |
| price                                                                            | Regular price                                                     |
| sale_price                                                                       | Sale price. The sale dates are not sent.                          |
| availability                                                                     | In stock box: ticked = in_stock, otherwise out_of_stock           |
| brand                                                                            | Brand                                                             |
| condition                                                                        | Fixed value: new                                                  |
| shipping_weight                                                                  | Weight (lbs)                                                      |
| product_type                                                                     | Category                                                          |
| gtin, mpn, identifier_exists, multipack, google_product_category, handling times | Not sent                                                          |

Item issues as of April 13 are in the separate CSV, downloaded from Merchant Center.

## woocommerce\_product\_export\_2026-04-13.csv

[Open the file](inputs/woocommerce_product_export_2026-04-13.csv) · CSV table, 52 KB

| ID | Type | SKU | GTIN, UPC, EAN, or ISBN | Name | Published | Is featured? | Visibility in catalog | Short description | Date sale price starts | Date sale price ends | Tax status | Tax class | In stock? | Stock | Low stock amount |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1042 | simple | TRM742 |   | 14 inch Hoof Nippers - Trimline | 1 | 0 | visible | Used by professional trimmers across the Magic Valley. |   |   | taxable |   | 1 | 33 |   |
| 1053 | simple | 4540 |   | Goat Inflations One Piece Rubber (Pair) | 1 | 0 | visible | Stocked in Twin Falls. |   |   | taxable |   | 1 | 106 |   |
| 1059 | simple | 004510 |   | Brightwater 21 mm Round Rubber Milking Liners, Set of 4 | 1 | 0 | visible | Fits standard 5-7/8 in shells unless noted. Replace every 1,200 milkings for rubber, 2,500 for silicone. |   |   | taxable |   | 1 | 104 |   |
| 1064 | simple | 004510-CS |   | Brightwater 21 mm Round Rubber Milking Liners, Set of 4 (Case of 6) | 1 | 0 | visible | Sealed case of 6. Fits standard 5-7/8 in shells unless noted. Replace every 1,200 milkings for rubber, 2,500 for silicone. |   |   | taxable |   | 1 | 17 |   |
| 1068 | simple | 004511 |   | Brightwater 22 mm Round Rubber Milking Liners, Set of 4 | 1 | 0 | visible | Fits standard 5-7/8 in shells unless noted. Replace every 1,200 milkings for rubber, 2,500 for silicone. |   |   | taxable |   | 1 | 119 |   |
| 1074 | simple | 004511-CS |   | Brightwater 22 mm Round Rubber Milking Liners, Set of 4 (Case of 6) | 1 | 0 | visible | Sealed case of 6. Fits standard 5-7/8 in shells unless noted. Replace every 1,200 milkings for rubber, 2,500 for silicone. |   |   | taxable |   | 1 | 20 |   |
| 1092 | simple | 004512 |   | Brightwater 23 mm Round Rubber Milking Liners, Set of 4 | 1 | 0 | visible | Fits standard 5-7/8 in shells unless noted. Replace every 1,200 milkings for rubber, 2,500 for silicone. |   |   | taxable |   | 1 | 132 |   |
| 1110 | simple | 4518 |   | Brightwater 21 mm Square Vented Milking Liners, Set of 4 | 1 | 0 | visible | Fits standard 5-7/8 in shells unless noted. Replace every 1,200 milkings for rubber, 2,500 for silicone. |   |   | taxable |   | 1 | 105 |   |
| 1122 | simple | 004519 |   | Brightwater 22 mm Square Vented Milking Liners, Set of 4 | 1 | 0 | visible | Fits standard 5-7/8 in shells unless noted. Replace every 1,200 milkings for rubber, 2,500 for silicone. |   |   | taxable |   | 1 | 4 |   |
| 1131 | simple | 004524 |   | Brightwater 20 mm Jersey Milking Liners, Set of 4 | 1 | 0 | visible | Fits standard 5-7/8 in shells unless noted. Replace every 1,200 milkings for rubber, 2,500 for silicone. |   |   | taxable |   | 1 | 109 |   |
| 1148 | simple | 004530 |   | Brightwater 21 mm Round Silicone Milking Liners, Set of 4 | 1 | 0 | visible | Fits standard 5-7/8 in shells unless noted. Replace every 1,200 milkings for rubber, 2,500 for silicone. |   |   | taxable |   | 1 | 24 |   |
| 1156 | simple | 004530-CS |   | Brightwater 21 mm Round Silicone Milking Liners, Set of 4 (Case of 6) | 1 | 0 | visible | Sealed case of 6. Fits standard 5-7/8 in shells unless noted. Replace every 1,200 milkings for rubber, 2,500 for silicone. |   |   | taxable |   | 1 | 3 |   |
| 1160 | simple | 4531 |   | Brightwater 22 mm Triangular Silicone Milking Liners, Set of 4 | 1 | 0 | visible | Fits standard 5-7/8 in shells unless noted. Replace every 1,200 milkings for rubber, 2,500 for silicone. |   |   | taxable |   | 1 | 54 |   |
| 1172 | simple | 004540 |   | Brightwater Goat Milking Inflations, One-Piece, Pair | 1 | 0 | visible | Stocked in Twin Falls. |   |   | taxable |   | 1 | 102 |   |
| 1186 | simple | 004541 |   | Brightwater Goat Silicone Milking Inflations, Pair | 1 | 0 | visible | Stocked in Twin Falls. |   |   | taxable |   | 1 | 11 |   |
| 1199 | simple | NL-2105 |   | Norden 21-05 Triangular Vented Liners, Set of 4 | 1 | 0 | visible | Fits standard 5-7/8 in shells unless noted. Replace every 1,200 milkings for rubber, 2,500 for silicone. |   |   | taxable |   | 1 | 114 |   |
| 1215 | simple | NL-2107 |   | Norden 21-07 Triangular Vented Liners, Set of 4 | 1 | 0 | visible | Fits standard 5-7/8 in shells unless noted. Replace every 1,200 milkings for rubber, 2,500 for silicone. |   |   | taxable |   | 1 | 59 |   |
| 1224 | simple | N2182-56 |   | Norden Stainless Teat Cup Shell, 5-7/8 in | 1 | 0 | visible | Stocked in Twin Falls. |   |   | taxable |   | 1 | 128 |   |
| 1231 | simple | N2195-87 |   | Norden Lightweight Stainless Teat Cup Shell, 5-7/8 in | 1 | 0 | visible | Stocked in Twin Falls. |   |   | taxable |   | 1 | 72 |   |
| 1240 | simple | NL-BRSH |   | Norden Double-Ended Liner Brush | 1 | 0 | visible | Stocked in Twin Falls. |   |   | taxable |   | 1 | 140 |   |
| 1248 | simple | 005110 |   | Brightwater Clear PVC Milk Hose, 5/8 in x 100 ft | 1 | 0 | visible | Food-grade where used for milk. Ships in full rolls only. |   |   | taxable |   | 1 | 12 |   |
| 1267 | simple | 005111 |   | Brightwater Clear PVC Milk Hose, 9/16 in x 100 ft | 1 | 0 | visible | Food-grade where used for milk. Ships in full rolls only. |   |   | taxable |   | 1 | 2 |   |
| 1283 | simple | 5112 |   | Brightwater Clear PVC Milk Hose, 3/4 in x 100 ft | 1 | 0 | visible | Food-grade where used for milk. Ships in full rolls only. |   |   | taxable |   | 1 | 33 |   |
| 1293 | simple | BW10740 |   | Brightwater Silicone Milk Hose, 5/8 in x 50 ft | 1 | 0 | visible | Food-grade where used for milk. Ships in full rolls only. |   |   | taxable |   | 1 | 11 |   |
| 1305 | simple | 5130 |   | Brightwater Twin Pulsator Tubing, Black, 9/32 in x 100 ft | 1 | 0 | visible | Food-grade where used for milk. Ships in full rolls only. |   |   | taxable |   | 1 | 28 |   |
| 1322 | simple | 005131 |   | Brightwater Single Pulsator Tubing, Clear, 9/32 in x 100 ft | 1 | 0 | visible | Food-grade where used for milk. Ships in full rolls only. |   |   | taxable |   | 1 | 33 |   |
| 1339 | simple | 005140 |   | Brightwater Rubber Vacuum Hose, 3/4 in x 50 ft | 1 | 0 | visible | Food-grade where used for milk. Ships in full rolls only. |   |   | taxable |   | 1 | 34 |   |
| 1342 | simple | RC-STA-4 |   | Rock Creek Short Air Tubes, Rubber, Set of 4 | 1 | 0 | visible | Food-grade where used for milk. Ships in full rolls only. |   |   | taxable |   | 1 | 227 |   |
| 1357 | simple | RC-STA-4S |   | Rock Creek Short Air Tubes, Silicone, Set of 4 | 1 | 0 | visible | Food-grade where used for milk. Ships in full rolls only. |   |   | taxable |   | 1 | 93 |   |
| 1366 | simple | RC-HH-1 |   | Rock Creek Stainless Hose Hanger, Single | 1 | 0 | visible | Food-grade where used for milk. Ships in full rolls only. |   |   | taxable |   | 1 | 90 |   |
| 1373 | simple | RC-HH-2 |   | Rock Creek Stainless Hose Hanger, Double | 1 | 0 | visible | Food-grade where used for milk. Ships in full rolls only. |   |   | taxable |   | 1 | 131 |   |
| 1382 | simple | N2364-60 |   | Norden Electronic Pulsator, 60/40, 24 VDC | 1 | 0 | visible | 24 VDC units work with most parlor controllers. Filter and coil sold separately. |   |   | taxable |   | 1 | 19 |   |
| 1397 | simple | N2377-18 |   | Norden Electronic Pulsator, 65/35, 24 VDC | 1 | 0 | visible | 24 VDC units work with most parlor controllers. Filter and coil sold separately. |   |   | taxable |   | 1 | 20 |   |
| 1409 | simple | NP-PN2 |   | Norden Pneumatic Pulsator, 2-Port, Adjustable | 1 | 0 | visible | 24 VDC units work with most parlor controllers. Filter and coil sold separately. |   |   | taxable |   | 0 | 0 |   |
| 1423 | simple | N2403-49 |   | Norden Pulsator Rebuild Kit for NP-60E and NP-65E | 1 | 0 | visible | 24 VDC units work with most parlor controllers. Filter and coil sold separately. |   |   | taxable |   | 1 | 104 |   |
| 1440 | simple | NP-FLT |   | Norden Pulsator Air Filters, 10-Pack | 1 | 0 | visible | 24 VDC units work with most parlor controllers. Filter and coil sold separately. |   |   | taxable |   | 1 | 135 |   |
| 1444 | simple | NP-COIL |   | Norden Replacement Pulsator Coil, 24 VDC | 1 | 0 | visible | 24 VDC units work with most parlor controllers. Filter and coil sold separately. |   |   | taxable |   | 1 | 10 |   |
| 1452 | simple | N2442-66 |   | Norden 300 cc Milking Claw, Stainless and Polysulfone | 1 | 0 | visible | Replacement parts stocked in Twin Falls. |   |   | taxable |   | 1 | 7 |   |
| 1468 | simple | N2455-66 |   | Norden 420 cc Milking Claw, Stainless and Polysulfone | 1 | 0 | visible | Replacement parts stocked in Twin Falls. |   |   | taxable |   | 1 | 12 |   |
| 1479 | simple | NC-300-BWL |   | Norden Replacement Lower Bowl for 300 cc Claw | 1 | 0 | visible | Replacement parts stocked in Twin Falls. |   |   | taxable |   | 1 | 136 |   |
| 1490 | simple | NC-420-BWL |   | Norden Replacement Lower Bowl for 420 cc Claw | 1 | 0 | visible | Replacement parts stocked in Twin Falls. |   |   | taxable |   | 1 | 32 |   |
| 1500 | simple | N2494-15 |   | Norden Claw Gasket, fits 300 cc and 420 cc | 1 | 0 | visible | Replacement parts stocked in Twin Falls. |   |   | taxable |   | 1 | 209 |   |
| 1511 | simple | NC-VLV |   | Norden Claw Shut-Off Valve Assembly | 1 | 0 | visible | Replacement parts stocked in Twin Falls. |   |   | taxable |   | 1 | 72 |   |
| 1518 | simple | 006201 |   | Brightwater Pipeline Gasket, EPDM, 1-1/2 in | 1 | 0 | visible | Replacement parts stocked in Twin Falls. |   |   | taxable |   | 1 | 106 |   |
| 1534 | simple | 006202 |   | Brightwater Pipeline Gasket, EPDM, 2 in | 1 | 0 | visible | Replacement parts stocked in Twin Falls. |   |   | taxable |   | 1 | 125 |   |
| 1539 | simple | 006203 |   | Brightwater Pipeline Gasket, EPDM, 3 in | 1 | 0 | visible | Replacement parts stocked in Twin Falls. |   |   | taxable |   | 1 | 165 |   |
| 1546 | simple | 6210 |   | Brightwater Tri-Clamp, 304 Stainless, 2 in | 1 | 0 | visible | Replacement parts stocked in Twin Falls. |   |   | taxable |   | 1 | 98 |   |
| 1561 | simple | 6211 |   | Brightwater Tri-Clamp, 304 Stainless, 3 in | 1 | 0 | visible | Replacement parts stocked in Twin Falls. |   |   | taxable |   | 1 | 59 |   |
| 1575 | simple | 006220 |   | Brightwater Milk Inlet, 2 in Line x 5/8 in Hose, Stainless | 1 | 0 | visible | Replacement parts stocked in Twin Falls. |   |   | taxable |   | 1 | 52 |   |
| 1594 | simple | 006230 |   | Brightwater Milk Pump Diaphragm, 6 in | 1 | 0 | visible | Replacement parts stocked in Twin Falls. |   |   | taxable |   | 1 | 15 |   |
| 1610 | simple | BW11739 |   | Brightwater Centrifugal Milk Pump Seal Kit, 1.5 HP | 1 | 0 | visible | Replacement parts stocked in Twin Falls. |   |   | taxable |   | 1 | 61 |   |
| 1628 | simple | PD-101 |   | Pasturelle 0.5% Iodine Teat Dip, 1 gal | 1 | 0 | visible | Store between 40 and 90 degrees F. Follow label directions. |   |   | taxable |   | 1 | 122 |   |
| 1637 | simple | PD-101-CS |   | Pasturelle 0.5% Iodine Teat Dip, 1 gal (Case of 4) | 1 | 0 | visible | Sealed case of 4. Store between 40 and 90 degrees F. Follow label directions. |   |   | taxable |   | 1 | 30 |   |
| 1647 | simple | PD-102 |   | Pasturelle 1.0% Iodine Teat Dip, 1 gal | 1 | 0 | visible | Store between 40 and 90 degrees F. Follow label directions. |   |   | taxable |   | 1 | 77 |   |
| 1652 | simple | PD-102-CS |   | Pasturelle 1.0% Iodine Teat Dip, 1 gal (Case of 4) | 1 | 0 | visible | Sealed case of 4. Store between 40 and 90 degrees F. Follow label directions. |   |   | taxable |   | 1 | 18 |   |
| 1655 | simple | PD-110 |   | Pasturelle Barrier Iodine Teat Dip, 1 gal | 1 | 0 | visible | Store between 40 and 90 degrees F. Follow label directions. |   |   | taxable |   | 1 | 61 |   |
| 1664 | simple | PD-110-CS |   | Pasturelle Barrier Iodine Teat Dip, 1 gal (Case of 4) | 1 | 0 | visible | Sealed case of 4. Store between 40 and 90 degrees F. Follow label directions. |   |   | taxable |   | 1 | 14 |   |
| 1667 | simple | PD-120 |   | Pasturelle Chlorhexidine Teat Dip, 1 gal | 1 | 0 | visible | Store between 40 and 90 degrees F. Follow label directions. |   |   | taxable |   | 1 | 45 |   |
| 1686 | simple | PD-130 |   | Pasturelle Lactic Acid Pre and Post Dip, 1 gal | 1 | 0 | visible | Store between 40 and 90 degrees F. Follow label directions. |   |   | taxable |   | 1 | 13 |   |

… (107 more rows and more columns in the original file)
