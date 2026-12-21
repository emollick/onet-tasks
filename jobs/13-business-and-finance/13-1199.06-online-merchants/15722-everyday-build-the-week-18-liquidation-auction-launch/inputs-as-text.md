# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Auction\_Launch\_Standard\_AL-04\_RevF.docx

[Open the file](inputs/Auction_Launch_Standard_AL-04_RevF.docx) · Word document, 40 KB

Applies to every liquidation auction the center starts on LotBridge. Owner: Martha Elliott, Marketplace Operations. All times in this document are Memphis local time.

#### 1. What goes live

- Launch from the WMS export run on build day. Only pallets with status RELEASED go live.

- A pallet on any hold (QC HOLD, RECALL HOLD) or still IN PROCESS comes out of its lot and is recorded on the Not launched tab. The lot goes ahead with the pallets that remain. If none remain, the lot is not launched.

- A CONSOLIDATED pallet no longer exists. Its goods are on the surviving pallet and are already under that pallet ID in the export. It does not go on the Not launched tab.

- A truckload must have 20 to 26 pallets and weigh no more than 43,000 lb.

- When a lot launches with different pallets from the plan, say what changed in internal_note.

#### 2. Counts, retail and manifest

- Pallets, units, ext. retail and weight are for the lot as launched, not as planned. Weight is the sum of WMS gross weights.

- Lines with quantity 0 are count corrections. Leave them off the manifest.

- Lines with no retail on file stay on the manifest at 0.00 and their units count.

- Apply the current Vendor Relations restriction list to titles, featured brands and manifests. Featured brands are the top three by ext. retail in the lot, highest first, after masked brands are taken out.

#### 3. Titles

LTL: \[n\] Pallets – \[Category\], \[Condition\], \[units\] Units, Ext. Retail \$\[whole dollars\], Memphis, TN

Truckload: Truckload (\[n\] Pallets) – then as above. Use "1 Pallet" for a single. Round retail to the nearest dollar. No brands, no adjectives, no capitals for emphasis. Category and condition wording is in the table and on the LotBridge Valid values tab.

| **Condition code** | **Title wording** | **Description block** |
|--------------------|-------------------|-----------------------|
| NEW                | Overstock         | DB-OVS-03             |
| RET                | Customer Returns  | DB-RET-04             |
| SAL                | Salvage           | DB-SAL-02             |

Add these description blocks after the condition block, in this order, when they apply:

| **Block** | **When**                                                       |
|-----------|----------------------------------------------------------------|
| DB-FTL-01 | Truckload                                                      |
| DB-LIB-01 | Any unit in the lot contains a lithium battery (WMS haz = LIB) |
| DB-DOM-02 | Buyer group is US_ONLY                                         |

#### 4. Money

- Opening bid: approved percentage from the lot plan times ext. retail as launched, rounded down to a multiple of \$25.

- Reserve: truckloads only, same method with the approved reserve percentage. LTL lots run without a reserve.

| **Opening bid**    | **Bid increment** |
|--------------------|-------------------|
| Under \$500        | \$25              |
| \$500 to \$1,999   | \$50              |
| \$2,000 to \$4,999 | \$100             |
| \$5,000 and up     | \$250             |

#### 5. Buyers and freight

- Buyer group is ALL_APPROVED unless the lot holds a US-restricted brand or any lithium battery. Either one makes it US_ONLY.

- LTL lots offer platform LTL quote or dock pickup. Truckloads are buyer-arranged.

#### 6. Calendar

|                         | **Truckload**               | **LTL**                              |
|-------------------------|-----------------------------|--------------------------------------|
| Preview starts          | Tuesday 10:00 AM            | Wednesday 10:00 AM                   |
| Bidding opens           | Wednesday 10:00 AM          | Thursday 10:00 AM                    |
| Closes (following week) | Tue, Wed or Thu at 3:30 PM  | Tue, Wed or Thu, 11:00 AM to 3:15 PM |
| Auto-extend             | 5 minutes                   | 3 minutes                            |
| Removal deadline        | 5 business days after close | 7 business days after close          |

- Closes are set on the quarter hour, one lot to a slot, and no more than 8 a day. Keep the three days about even.

- One truckload a day at most. It is the last close of the day.

- Our buyers follow categories. Put lots in the same category (truckloads included) on different days. When a category has more lots than there are days, the ones that share a day close at least 60 minutes apart.

- The day of close does not count toward the removal deadline.

#### 7. Relists

- A relist is a new auction under a new lot reference. Fill relist_of with the LotBridge auction ID of the attempt that failed.

- Do not close a relist on the weekday it failed on.

- A lot that fails three times goes to the jobber list and is not planned again.

#### Revision history

| **Rev** | **Date**   | **Change**                                                                |
|---------|------------|---------------------------------------------------------------------------|
| D       | 06/02/2025 | Truckload reserve method added                                            |
| E       | 10/13/2025 | Lithium lots restricted to US buyers                                      |
| F       | 02/09/2026 | Same-category spacing raised from 30 to 60 minutes; Friday closes dropped |

## LotBridge\_auction\_import\_v6.xlsx

[Open the file](inputs/LotBridge_auction_import_v6.xlsx) · Excel workbook, 55 KB

**Sheet: Auctions**

| lot\_ref | auction\_type | title | category\_code | condition\_code | description\_blocks | photo\_album\_id | pallet\_count | unit\_count | ext\_retail | gross\_weight\_lb | featured\_brands | opening\_bid | bid\_increment | reserve\_price | buyer\_group |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

… (more columns in the original file)

**Sheet: Manifest**

| lot\_ref | line\_no | pallet\_id | sku | upc | model\_no | brand | description | condition\_code | qty | unit\_retail | ext\_retail | battery |
|---|---|---|---|---|---|---|---|---|---|---|---|---|

… (1,821 more rows in the original file)

**Sheet: Not launched**

| pallet\_id | planned\_lot\_ref | wms\_status | wms\_comment | units | ext\_retail |
|---|---|---|---|---|---|

**Sheet: Field guide**

| LotBridge bulk auction import, version 6 |   |   |   |   |   |
|---|---|---|---|---|---|
| Do not rename, reorder or delete columns. One failed row rejects the whole file. |   |   |   |   |   |
| Tab | Field | Required | Format | Notes | Example |
| Auctions | lot\_ref | Y | Text, 14 | Seller lot reference. One row per auction. | MEM-2616-07 |
| Auctions | auction\_type | Y | List | LTL or TRUCKLOAD. | LTL |
| Auctions | title | Y | Text, max 120 | Listing title shown to buyers. | 3 Pallets – Cookware &amp; Kitchenware, Customer Returns, 139 Units, Ext. Retail \$10,217, Memphis, TN |
| Auctions | category\_code | Y | List | See Valid values. | CKW |
| Auctions | condition\_code | Y | List | See Valid values. | RET |
| Auctions | description\_blocks | Y | Text | One or more saved description block IDs, separated by a semicolon, no spaces. Blocks print in the order given. | DB-XXX-01;DB-YYY-02 |
| Auctions | photo\_album\_id | Y | Text, 10 | ID of an album already in the seller library. | ALB-264150 |
| Auctions | pallet\_count | Y | Integer | Must equal the number of distinct pallet\_id values on the Manifest tab for the lot. | 3 |
| Auctions | unit\_count | Y | Integer | Must equal the sum of qty on the Manifest tab for the lot. | 139 |
| Auctions | ext\_retail | Y | Number, 2 dp | Must equal the sum of ext\_retail on the Manifest tab for the lot. | 10216.61 |
| Auctions | gross\_weight\_lb | Y | Integer | Total gross weight of the lot. | 1306 |
| Auctions | featured\_brands | N | Text, max 80 | Up to 3 brand names, separated by a comma and a space. Searchable by buyers. | Brand A, Brand B |
| Auctions | opening\_bid | Y | Integer, USD |   | 1000 |
| Auctions | bid\_increment | Y | List | Fixed for the life of the auction. | 50 |
| Auctions | reserve\_price | N | Integer, USD | Leave blank for no reserve. Must be above opening\_bid. |   |
| Auctions | buyer\_group | Y | List | Who can see and bid. | ALL\_APPROVED |
| Auctions | battery\_flag | Y | List | Y if any unit contains a lithium battery. | N |
| Auctions | shipping\_option | Y | List | See Valid values. | LTL\_QUOTE\_OR\_PICKUP |
| Auctions | preview\_start\_utc | Y | Text, UTC | Lot visible, bidding closed. YYYY-MM-DDTHH:MMZ, 24-hour, UTC. | 2026-04-08T15:00Z |
| Auctions | open\_utc | Y | Text, UTC | Bidding opens. Same format. Must be after preview\_start\_utc. | 2026-04-09T15:00Z |
| Auctions | close\_utc | Y | Text, UTC | Scheduled close. Same format. The platform does not convert from local time. | 2026-04-14T16:45Z |
| Auctions | auto\_extend\_min | Y | List | A bid in the last N minutes extends the close by N minutes. | 3 |
| Auctions | removal\_deadline | Y | Text, date | YYYY-MM-DD, seller local date. | 2026-04-23 |
| Auctions | relist\_of | N | Text, 10 | Platform auction\_id of the failed auction being relisted. | LB-7740000 |
| Auctions | internal\_note | N | Text, max 200 | Seller side only. Never shown to buyers. |   |
| Manifest | lot\_ref | Y | Text, 14 | Must exist on the Auctions tab. | MEM-2616-07 |
| Manifest | line\_no | Y | Integer | 1, 2, 3 … within the lot, no gaps. | 1 |
| Manifest | pallet\_id | Y | Text |   |   |
| Manifest | sku | Y | Text |   |   |
| Manifest | upc | N | Text, 12 digits | Store as text so leading zeros are kept. |   |
| Manifest | model\_no | N | Text |   |   |
| Manifest | brand | Y | Text, max 40 |   |   |
| Manifest | description | Y | Text, max 60 |   |   |
| Manifest | condition\_code | Y | List | See Valid values. | RET |
| Manifest | qty | Y | Integer, 1 or more |   |   |
| Manifest | unit\_retail | Y | Number, 2 dp | 0.00 accepted. |   |
| Manifest | ext\_retail | Y | Number, 2 dp | qty x unit\_retail. |   |
| Manifest | battery | Y | List | Y or N, by line. | N |
| Not launched | pallet\_id | Y | Text | Seller record tab. Not imported; kept with the load file. |   |
| Not launched | planned\_lot\_ref | Y | Text |   |   |
| Not launched | wms\_status | Y | Text |   |   |
| Not launched | wms\_comment | N | Text |   |   |
| Not launched | units | Y | Integer |   |   |
| Not launched | ext\_retail | Y | Number, 2 dp |   |   |

**Sheet: Valid values**

| Field | Value | Meaning |
|---|---|---|
| auction\_type | LTL | Less than a full trailer |
| auction\_type | TRUCKLOAD | Full trailer, one buyer |
| category\_code | SKA | Small Kitchen Appliances |
| category\_code | FLC | Floor Care |
| category\_code | CKW | Cookware &amp; Kitchenware |
| category\_code | BED | Bedding &amp; Bath |
| category\_code | DEC | Home Décor &amp; Lighting |
| category\_code | TLS | Power Tools &amp; Hardware |
| category\_code | OUT | Outdoor Living |
| category\_code | PCR | Personal Care |
| category\_code | HVC | Heating, Cooling &amp; Air |
| condition\_code | NEW | Overstock |
| condition\_code | RET | Customer Returns |
| condition\_code | SAL | Salvage |
| bid\_increment | 25 |   |
| bid\_increment | 50 |   |
| bid\_increment | 100 |   |
| bid\_increment | 250 |   |
| buyer\_group | ALL\_APPROVED | Every approved buyer, export included |
| buyer\_group | US\_ONLY | Approved buyers with a US ship-to; export blocked |
| battery\_flag | Y |   |
| battery\_flag | N |   |
| shipping\_option | LTL\_QUOTE\_OR\_PICKUP | Platform LTL quote at checkout, or dock pickup |
| shipping\_option | FTL\_BUYER\_ARRANGED | Buyer books own trailer |
| auto\_extend\_min | 3 |   |
| auto\_extend\_min | 5 |   |
| auto\_extend\_min | 10 |   |

## LotBridge\_maintenance\_Apr29.eml

[Open the file](inputs/LotBridge_maintenance_Apr29.eml) · email, 1 KB

```
From: Hiroshi Lockhart <hiroshi.lockhart@pruittvale.com>
To: Martha Elliott <martha.elliott@pruittvale.com>
Cc: Carmen Porter <carmen.porter@pruittvale.com>, Dwight Fields <dwight.fields@pruittvale.com>
Date: Thu, 16 Apr 2026 14:22:00 -0500
Subject: LotBridge maintenance Wed 4/29, 1:00-3:00 PM Central

Martha,

LotBridge confirmed the bidding engine will be down for an upgrade on
Wednesday, April 29, from 1:00 PM to 3:00 PM Central. Buyers can look at
lots during the window but cannot bid, and proxy bids will not process.

They ask sellers to keep scheduled closes at least 30 minutes clear of the
window on both sides. For us that means the last close before it is
12:30 PM and the first one after it is 3:30 PM. Auctions that are open but
not closing that afternoon are not affected.

Tuesday and Thursday are normal. The import tool is up all this week.

Hiroshi Lockhart
Marketplace Systems
Pruitt & Vale Stores, Inc.
```

## Vendor\_resale\_restrictions\_2026-03.pdf

[Open the file](inputs/Vendor_resale_restrictions_2026-03.pdf) · PDF, 3 KB

```
Pruitt & Vale Stores, Inc.  |  Vendor Relations  |  Internal
Page 1
Vendor resale restrictions: liquidation channel
Issue 2026-03, effective March 2, 2026. Replaces issue 2025-11. Owner: Charlotte Woods, Vendor Relations.
Brand
How it appears in WMS item
text
Code
Vendor agreement
In force from
Notes
Bexley Row
BEXLEY
MASK
VA-20931 §7.2
02/01/2025
Castellan
CASTELLAN
US
VA-18844 §11
06/15/2023
Brand may be shown.
Corvello
CORVELLO
NO-AUC
VA-22107 §4.1
01/05/2026
All returns go back to vendor (RTV).
Lumette
LUMETTE
US
VA-21560 §9.3
09/01/2024
Brand may be shown.
Maison Perrin
M PERRIN
MASK + US
VA-19772 §6
03/01/2024
Norvane
NRVN
MASK
VA-17015 §12.4
11/01/2022
Renewed 01/2026, terms unchanged.
Vale Basics
VALE BSC
MASK
Private label
Always
Our own label. Tags and cartons are
defaced at receiving.
Voltridge
VLTRDG, VOLTCORE
MASK
VA-20418 §8
07/01/2024
VOLTCORE is the battery platform name
and identifies the brand.
Codes
MASK: The goods may be sold, but the brand may not be advertised. Keep the brand out of titles, featured brands and photos. On the buyer manifest, show the brand as
"National Brand", take the brand wording (second column above) out of the item description, and leave UPC and model number blank.
US: No sale to export buyers. One unit in a lot restricts the whole lot.
NO-AUC: May not be sold through the marketplace at all. Receiving diverts these before palletizing.
Brands not listed have no restriction in this channel. Questions: charlotte.woods@pruittvale.com
```

## WK16\_auction\_results.csv

[Open the file](inputs/WK16_auction_results.csv) · CSV table, 4 KB

| auction\_id | lot\_ref | auction\_type | title | open\_utc | sched\_close\_utc | actual\_close\_utc | opening\_bid | reserve\_price | high\_bid | bid\_count | bidder\_count | times\_relisted | result |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LB-7741807 | MEM-2616-01 | TRUCKLOAD | Truckload (22 Pallets) – Floor Care, Customer Returns, 497 Units, Ext. Retail \$79,215, Memphis, TN | 2026-04-08T15:00Z | 2026-04-14T20:30Z | 2026-04-14T20:40Z | 7900 | 11875 | 12375 | 18 | 9 | 0 | SOLD |
| LB-7741811 | MEM-2616-02 | TRUCKLOAD | Truckload (24 Pallets) – Small Kitchen Appliances, Customer Returns, 958 Units, Ext. Retail \$71,388, Memphis, TN | 2026-04-08T15:00Z | 2026-04-16T20:30Z | 2026-04-16T20:35Z | 6050 | 9100 | 10350 | 24 | 7 | 0 | SOLD |
| LB-7741813 | MEM-2616-03 | LTL | 3 Pallets – Small Kitchen Appliances, Customer Returns, 121 Units, Ext. Retail \$8,845, Memphis, TN | 2026-04-09T15:00Z | 2026-04-14T16:00Z | 2026-04-14T16:00Z | 775 |   | 1175 | 11 | 9 | 0 | SOLD |
| LB-7741817 | MEM-2616-04 | LTL | 3 Pallets – Small Kitchen Appliances, Customer Returns, 118 Units, Ext. Retail \$9,874, Memphis, TN | 2026-04-09T15:00Z | 2026-04-15T16:30Z | 2026-04-15T16:30Z | 875 |   |   | 0 | 0 | 0 | NO SALE |
| LB-7741820 | MEM-2616-05 | LTL | 4 Pallets – Floor Care, Customer Returns, 79 Units, Ext. Retail \$14,102, Memphis, TN | 2026-04-09T15:00Z | 2026-04-15T17:15Z | 2026-04-15T17:15Z | 1400 |   | 1900 | 18 | 11 | 0 | SOLD |
| LB-7741824 | MEM-2616-06 | LTL | 3 Pallets – Floor Care, Salvage, 66 Units, Ext. Retail \$9,978, Memphis, TN | 2026-04-09T15:00Z | 2026-04-16T16:15Z | 2026-04-16T16:21Z | 375 |   | 650 | 10 | 4 | 0 | SOLD |
| LB-7741825 | MEM-2616-07 | LTL | 3 Pallets – Cookware &amp; Kitchenware, Customer Returns, 139 Units, Ext. Retail \$10,217, Memphis, TN | 2026-04-09T15:00Z | 2026-04-14T16:45Z | 2026-04-14T16:51Z | 1000 |   | 1500 | 29 | 9 | 0 | SOLD |
| LB-7741830 | MEM-2616-08 | LTL | 4 Pallets – Bedding &amp; Bath, Overstock, 322 Units, Ext. Retail \$13,161, Memphis, TN | 2026-04-09T15:00Z | 2026-04-15T18:00Z | 2026-04-15T18:12Z | 2100 |   | 2600 | 9 | 4 | 0 | SOLD |
| LB-7741835 | MEM-2616-09 | LTL | 3 Pallets – Bedding &amp; Bath, Customer Returns, 144 Units, Ext. Retail \$7,391, Memphis, TN | 2026-04-09T15:00Z | 2026-04-16T17:00Z | 2026-04-16T17:03Z | 650 |   | 1350 | 30 | 10 | 1 | SOLD |
| LB-7741837 | MEM-2616-10 | LTL | 4 Pallets – Home Décor &amp; Lighting, Customer Returns, 138 Units, Ext. Retail \$9,872, Memphis, TN | 2026-04-09T15:00Z | 2026-04-14T17:30Z | 2026-04-14T17:30Z | 675 |   | 1575 | 25 | 11 | 0 | SOLD |
| LB-7741842 | MEM-2616-11 | LTL | 5 Pallets – Home Décor &amp; Lighting, Salvage, 166 Units, Ext. Retail \$11,340, Memphis, TN | 2026-04-09T15:00Z | 2026-04-16T18:00Z | 2026-04-16T18:00Z | 225 |   |   | 0 | 0 | 2 | NO SALE |
| LB-7741843 | MEM-2616-12 | LTL | 3 Pallets – Power Tools &amp; Hardware, Customer Returns, 112 Units, Ext. Retail \$14,731, Memphis, TN | 2026-04-09T15:00Z | 2026-04-15T16:00Z | 2026-04-15T16:06Z | 2050 |   | 3850 | 30 | 10 | 0 | SOLD |
| LB-7741847 | MEM-2616-13 | LTL | 1 Pallet – Power Tools &amp; Hardware, Overstock, 38 Units, Ext. Retail \$4,620, Memphis, TN | 2026-04-09T15:00Z | 2026-04-16T19:00Z | 2026-04-16T19:12Z | 875 |   | 1125 | 16 | 5 | 0 | SOLD |
| LB-7741853 | MEM-2616-14 | LTL | 5 Pallets – Outdoor Living, Customer Returns, 126 Units, Ext. Retail \$10,089, Memphis, TN | 2026-04-09T15:00Z | 2026-04-14T18:45Z | 2026-04-14T18:45Z | 900 |   | 1500 | 19 | 4 | 0 | SOLD |
| LB-7741859 | MEM-2616-15 | LTL | 2 Pallets – Heating, Cooling &amp; Air, Overstock, 52 Units, Ext. Retail \$5,034, Memphis, TN | 2026-04-09T15:00Z | 2026-04-14T18:15Z | 2026-04-14T18:15Z | 850 |   |   | 0 | 0 | 0 | NO SALE |
| LB-7741863 | MEM-2616-16 | LTL | 4 Pallets – Heating, Cooling &amp; Air, Customer Returns, 125 Units, Ext. Retail \$10,912, Memphis, TN | 2026-04-09T15:00Z | 2026-04-16T19:45Z | 2026-04-16T19:48Z | 975 |   | 1875 | 38 | 10 | 0 | SOLD |
| LB-7741867 | MEM-2616-17 | LTL | 2 Pallets – Personal Care, Customer Returns, 391 Units, Ext. Retail \$21,877, Memphis, TN | 2026-04-09T15:00Z | 2026-04-15T19:15Z | 2026-04-15T19:21Z | 1750 |   | 2700 | 37 | 8 | 0 | SOLD |
| LB-7741871 | MEM-2616-18 | LTL | 2 Pallets – Cookware &amp; Kitchenware, Overstock, 128 Units, Ext. Retail \$9,912, Memphis, TN | 2026-04-09T15:00Z | 2026-04-15T19:45Z | 2026-04-15T19:48Z | 1775 |   | 2425 | 20 | 7 | 0 | SOLD |

## WK18\_lot\_plan.xlsx

[Open the file](inputs/WK18_lot_plan.xlsx) · Excel workbook, 11 KB

**Sheet: Lots**

| Memphis Recommerce Center – Weekly lot plan |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Auction week 18 (closings Tue Apr 28 – Thu Apr 30, 2026)   \|   Plan cut Fri 04/17/2026 4:10 PM   \|   Allocation: Carmen Porter |   |   |   |   |   |   |   |   |   |   |   |
| Opening bid and reserve percentages approved by Isabella Richards, Recovery Pricing, 04/17/2026. Percentages apply to the ext. retail of the lot as launched. |   |   |   |   |   |   |   |   |   |   |   |
| Photo albums uploaded and cleared against the restriction list by Opal Perez, 04/17/2026. |   |   |   |   |   |   |   |   |   |   |   |
| Lot ref | Type | Dept | Cond | Pallets | Units | Ext. retail | Opening bid<br>% of retail | Reserve<br>% of retail | Photo album ID | Relist of lot | Allocation note |
| MEM-2618-01 | TRUCKLOAD | SKA | RET | 24 | 935 | 70050.7 | 0.085 | 0.13 | ALB-264410 |   | Mixed countertop, all returns doors |
| MEM-2618-02 | TRUCKLOAD | BED | NEW | 22 | 1788 | 72417.1 | 0.16 | 0.22 | ALB-264414 |   | Spring reset pull-down, case-packed |
| MEM-2618-03 | LTL | SKA | RET | 4 | 167 | 11998.3 | 0.09 |   | ALB-264421 |   |   |
| MEM-2618-04 | LTL | SKA | NEW | 2 | 91 | 5634.09 | 0.17 |   | ALB-264430 |   |   |
| MEM-2618-05 | LTL | SKA | RET | 3 | 118 | 9873.82 | 0.07 |   | ALB-264193 | MEM-2616-04 | WK16 no sale, opening cut from 9% |
| MEM-2618-06 | LTL | FLC | RET | 4 | 84 | 15424.2 | 0.1 |   | ALB-264444 |   |   |
| MEM-2618-07 | LTL | FLC | RET | 3 | 63 | 9204.37 | 0.1 |   | ALB-264449 |   |   |
| MEM-2618-08 | LTL | FLC | SAL | 4 | 91 | 14219.1 | 0.04 |   | ALB-264457 |   | As-is, parts/repair |
| MEM-2618-09 | LTL | CKW | NEW | 2 | 133 | 10088.7 | 0.18 |   | ALB-264468 |   |   |
| MEM-2618-10 | LTL | CKW | RET | 3 | 92 | 9174.08 | 0.1 |   | ALB-264472 |   |   |
| MEM-2618-11 | LTL | BED | RET | 3 | 138 | 7178.62 | 0.09 |   | ALB-264482 |   |   |
| MEM-2618-12 | LTL | DEC | NEW | 3 | 102 | 7428.98 | 0.14 |   | ALB-264488 |   |   |
| MEM-2618-13 | LTL | DEC | RET | 5 | 171 | 12478.3 | 0.07 |   | ALB-264495 |   |   |
| MEM-2618-14 | LTL | TLS | RET | 2 | 82 | 9814.18 | 0.14 |   | ALB-264501 |   |   |
| MEM-2618-15 | LTL | TLS | RET | 3 | 119 | 15858.8 | 0.14 |   | ALB-264505 |   |   |
| MEM-2618-16 | LTL | OUT | NEW | 4 | 143 | 9503.57 | 0.15 |   | ALB-264514 |   | Planogram change, unopened |
| MEM-2618-17 | LTL | OUT | RET | 6 | 153 | 11673.5 | 0.09 |   | ALB-264519 |   |   |
| MEM-2618-18 | LTL | PCR | NEW | 1 | 202 | 12468 | 0.18 |   | ALB-264527 |   | Display-case overstock |
| MEM-2618-19 | LTL | HVC | RET | 4 | 121 | 10408.8 | 0.09 |   | ALB-264533 |   |   |
| MEM-2618-20 | LTL | HVC | NEW | 2 | 52 | 5034.48 | 0.13 |   | ALB-264208 | MEM-2616-15 | WK16 no sale, opening cut from 17% |
| MEM-2618-21 | LTL | PCR | RET | 1 | 62 | 4199.38 | 0.08 |   | ALB-264552 |   | Single pallet, goes alone |
| Total |   |   |   | 105 | 4907 | 334131 |   |   |   |   |   |

**Sheet: Pallets**

| Lot ref | Pallet ID | Dept | Cond | Sealed |
|---|---|---|---|---|
| MEM-2618-01 | P-0618590 | SKA | RET | 2026-04-10 |
| MEM-2618-01 | P-0618596 | SKA | RET | 2026-04-17 |
| MEM-2618-01 | P-0618603 | SKA | RET | 2026-04-16 |
| MEM-2618-01 | P-0618612 | SKA | RET | 2026-04-17 |
| MEM-2618-01 | P-0618616 | SKA | RET | 2026-04-10 |
| MEM-2618-01 | P-0618625 | SKA | RET | 2026-04-15 |
| MEM-2618-01 | P-0618628 | SKA | RET | 2026-04-10 |
| MEM-2618-01 | P-0618632 | SKA | RET | 2026-04-17 |
| MEM-2618-01 | P-0618635 | SKA | RET | 2026-04-17 |
| MEM-2618-01 | P-0618639 | SKA | RET | 2026-04-13 |
| MEM-2618-01 | P-0618642 | SKA | RET | 2026-04-14 |
| MEM-2618-01 | P-0618651 | SKA | RET | 2026-04-17 |
| MEM-2618-01 | P-0618660 | SKA | RET | 2026-04-17 |
| MEM-2618-01 | P-0618662 | SKA | RET | 2026-04-15 |
| MEM-2618-01 | P-0618669 | SKA | RET | 2026-04-09 |
| MEM-2618-01 | P-0618676 | SKA | RET | 2026-04-13 |
| MEM-2618-01 | P-0618679 | SKA | RET | 2026-04-09 |
| MEM-2618-01 | P-0618687 | SKA | RET | 2026-04-13 |
| MEM-2618-01 | P-0618695 | SKA | RET | 2026-04-17 |
| MEM-2618-01 | P-0618697 | SKA | RET | 2026-04-16 |
| MEM-2618-01 | P-0618705 | SKA | RET | 2026-04-09 |
| MEM-2618-01 | P-0618714 | SKA | RET | 2026-04-16 |
| MEM-2618-01 | P-0618718 | SKA | RET | 2026-04-15 |
| MEM-2618-01 | P-0618724 | SKA | RET | 2026-04-10 |
| MEM-2618-02 | P-0618464 | BED | NEW | 2026-04-13 |
| MEM-2618-02 | P-0618472 | BED | NEW | 2026-04-17 |
| MEM-2618-02 | P-0618478 | BED | NEW | 2026-04-10 |
| MEM-2618-02 | P-0618485 | BED | NEW | 2026-04-10 |
| MEM-2618-02 | P-0618490 | BED | NEW | 2026-04-10 |
| MEM-2618-02 | P-0618494 | BED | NEW | 2026-04-09 |
| MEM-2618-02 | P-0618503 | BED | NEW | 2026-04-09 |
| MEM-2618-02 | P-0618509 | BED | NEW | 2026-04-13 |
| MEM-2618-02 | P-0618518 | BED | NEW | 2026-04-16 |
| MEM-2618-02 | P-0618520 | BED | NEW | 2026-04-13 |
| MEM-2618-02 | P-0618527 | BED | NEW | 2026-04-09 |
| MEM-2618-02 | P-0618529 | BED | NEW | 2026-04-15 |
| MEM-2618-02 | P-0618531 | BED | NEW | 2026-04-16 |
| MEM-2618-02 | P-0618533 | BED | NEW | 2026-04-15 |
| MEM-2618-02 | P-0618539 | BED | NEW | 2026-04-16 |
| MEM-2618-02 | P-0618541 | BED | NEW | 2026-04-09 |
| MEM-2618-02 | P-0618543 | BED | NEW | 2026-04-17 |
| MEM-2618-02 | P-0618544 | BED | NEW | 2026-04-16 |
| MEM-2618-02 | P-0618548 | BED | NEW | 2026-04-13 |
| MEM-2618-02 | P-0618551 | BED | NEW | 2026-04-16 |
| MEM-2618-02 | P-0618554 | BED | NEW | 2026-04-09 |
| MEM-2618-02 | P-0618560 | BED | NEW | 2026-04-16 |
| MEM-2618-03 | P-0618297 | SKA | RET | 2026-04-16 |
| MEM-2618-03 | P-0618300 | SKA | RET | 2026-04-13 |
| MEM-2618-03 | P-0618304 | SKA | RET | 2026-04-16 |
| MEM-2618-03 | P-0618311 | SKA | RET | 2026-04-14 |
| MEM-2618-04 | P-0618729 | SKA | NEW | 2026-04-13 |
| MEM-2618-04 | P-0618736 | SKA | NEW | 2026-04-15 |
| MEM-2618-05 | P-0618224 | SKA | RET | 2026-04-02 |
| MEM-2618-05 | P-0618227 | SKA | RET | 2026-04-01 |
| MEM-2618-05 | P-0618230 | SKA | RET | 2026-04-02 |
| MEM-2618-06 | P-0618236 | FLC | RET | 2026-04-17 |
| MEM-2618-06 | P-0618244 | FLC | RET | 2026-04-17 |
| MEM-2618-06 | P-0618247 | FLC | RET | 2026-04-17 |
| MEM-2618-06 | P-0618256 | FLC | RET | 2026-04-10 |

… (46 more rows in the original file)

## WMS\_manifest\_lines\_20260420.csv

[Open the file](inputs/WMS_manifest_lines_20260420.csv) · CSV table, 164 KB

| pallet\_id | line | sku | upc | model\_no | brand | item\_desc | dept | cond | qty | unit\_retail | ext\_retail | unit\_lb | haz |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P-0618210 | 1 | 4131654 | 086213222736 | PG-1360B | PureGale | PUREGALE HEPA AIR PURIF SM BLK | HVC | NEW | 5 | 99.99 | 499.95 | 8.4 |   |
| P-0618210 | 2 | 4130257 | 085170670116 | TH-5291G | Thermora | THERMORA ULTRA HUMIDIF 1.5G GRY | HVC | NEW | 4 | 54.99 | 219.96 | 6.1 |   |
| P-0618210 | 3 | 4131745 | 072918872796 | HD-5828R | Halden | HALDEN 42IN TOWER FAN RED | HVC | NEW | 4 | 84.99 | 339.96 | 11.4 |   |
| P-0618210 | 4 | 4131916 | 072918776001 | HD-3352N | Halden | HALDEN DEHUMID 35PT NVY | HVC | NEW | 2 | 224.99 | 449.98 | 38 |   |
| P-0618210 | 5 | 4130019 | 085170386208 | TH-4958N | Thermora | THERMORA 20IN BOX FAN NVY | HVC | NEW | 2 | 29.99 | 59.98 | 9.2 |   |
| P-0618210 | 6 | 4130527 | 085170053780 | TH-1582S | Thermora | THERMORA PEDESTAL FAN 16IN SS | HVC | NEW | 4 | 44.99 | 179.96 | 10.2 |   |
| P-0618210 | 7 | 4132225 | 072918887691 | HD-5258R | Halden | HALDEN CERAMIC HTR 1500W RED | HVC | NEW | 7 | 44.99 | 314.93 | 5.2 |   |
| P-0618210 | 8 | 4130122 | 085170678488 | TH-1745R | Thermora | THERMORA DEHUMID 35PT RED | HVC | NEW | 1 | 234.99 | 234.99 | 38 |   |
| P-0618219 | 1 | 4130122 | 085170678488 | TH-1745R | Thermora | THERMORA DEHUMID 35PT RED | HVC | NEW | 2 | 234.99 | 469.98 | 38 |   |
| P-0618219 | 2 | 4131518 | 086213856603 | PG-9730G | PureGale | PUREGALE WINDOW AC 6K BTU GRY | HVC | NEW | 2 | 214.99 | 429.98 | 42 |   |
| P-0618219 | 3 | 4130592 | 085170894031 | TH-7696B | Thermora | THERMORA CERAMIC HTR 1500W BLK | HVC | NEW | 9 | 39.99 | 359.91 | 5.2 |   |
| P-0618219 | 4 | 4131166 | 086213819509 | PG-4655S | PureGale | PUREGALE OIL FILLED RAD HTR SS | HVC | NEW | 3 | 89.99 | 269.97 | 17.6 |   |
| P-0618219 | 5 | 4130148 | 085170006052 | TH-8256R | Thermora | THERMORA OIL FILLED RAD HTR RED | HVC | NEW | 2 | 89.99 | 179.98 | 17.6 |   |
| P-0618219 | 6 | 4131940 | 072918586594 | HD-9097B | Halden | HALDEN DEHUMID 35PT BLK | HVC | NEW | 2 | 219.99 | 439.98 | 38 |   |
| P-0618219 | 7 | 4130883 | 086213218029 | PG-8039G | PureGale | PUREGALE HEPA AIR PURIF LG GRY | HVC | NEW | 3 | 194.99 | 584.97 | 17.2 |   |
| P-0618224 | 1 | 4108533 | 049301356386 | VB-2257B | Vale Basics | VALE BSC FULL BLENDER 64OZ BLK | SKA | RET | 2 | 54.99 | 109.98 | 8.9 |   |
| P-0618224 | 2 | 4106258 | 072918008539 | HD-8140R | Halden | HALDEN HAND MIXER 5SPD RED | SKA | RET | 3 | 29.99 | 89.97 | 2.8 |   |
| P-0618224 | 3 | 4109044 | 049301151837 | VB-1982R | Vale Basics | VALE BSC WAFFLE MKR FLIP RED | SKA | RET | 2 | 29.99 | 59.98 | 7.2 |   |
| P-0618224 | 4 | 4108384 | 049301535828 | VB-1979R | Vale Basics | VALE BSC STND MIXER 4.5QT RED | SKA | RET | 1 | 139.99 | 139.99 | 24 |   |
| P-0618224 | 5 | 4106522 | 085170859979 | TH-5202S | Thermora | THERMORA 6QT AIR FRYER DIGITAL SS | SKA | RET | 1 | 99.99 | 99.99 | 12.8 |   |
| P-0618224 | 6 | 4108912 | 049301394098 | VB-1400R | Vale Basics | VALE BSC ELEC KETTLE 1.7L RED | SKA | RET | 3 | 19.99 | 59.97 | 3.1 |   |
| P-0618224 | 7 | 4105532 | 072918519776 | HD-9879B | Halden | HALDEN 6QT AIR FRYER DIGITAL BLK | SKA | RET | 1 | 109.99 | 109.99 | 12.8 |   |
| P-0618224 | 8 | 4107324 | 069377435860 | QL-1193B | Quillon | QUILLON SS 4-SL TOASTER BLK | SKA | RET | 1 | 44.99 | 44.99 | 5.2 |   |
| P-0618224 | 9 | 4104677 | 081942469476 | NV-7518N | Norvane | NRVN STND MIXER 4.5QT NVY | SKA | RET | 2 | 314.99 | 629.98 | 24 |   |
| P-0618224 | 10 | 4107453 | 069377304661 | QL-1538B | Quillon | QUILLON 6QT AIR FRYER DIGITAL BLK | SKA | RET | 4 | 89.99 | 359.96 | 12.8 |   |
| P-0618224 | 11 | 4105721 | 072918891148 | HD-9355W | Halden | HALDEN FULL BLENDER 64OZ WHT | SKA | RET | 1 | 79.99 | 79.99 | 8.9 |   |
| P-0618224 | 12 | 4105547 | 072918843123 | HD-5272G | Halden | HALDEN STND MIXER 4.5QT GRY | SKA | RET | 3 | 244.99 | 734.97 | 24 |   |
| P-0618224 | 13 | 4104970 | 081942261322 | NV-8373W | Norvane | NRVN CTOP OVEN CONVECT WHT | SKA | RET | 3 | 179.99 | 539.97 | 19.5 |   |
| P-0618224 | 14 | 4106647 | 085170778645 | TH-4767B | Thermora | THERMORA PERS BLENDER 24OZ BLK | SKA | RET | 3 | 39.99 | 119.97 | 3.6 |   |
| P-0618224 | 15 | 4106709 | 085170107926 | TH-2010G | Thermora | CTOP OVEN CONVECT THERMORA GRY | SKA | RET | 2 | 124.99 | 249.98 | 19.5 |   |
| P-0618224 | 16 | 4107535 | 069377961604 | QL-4015B | Quillon | QUILLON PERS BLENDER 24OZ BLK | SKA | RET | 1 | 29.99 | 29.99 | 3.6 |   |
| P-0618224 | 17 | 4108170 | 049301461127 | VB-8837S | Vale Basics | VALE BSC SS 4-SL TOASTER SS | SKA | RET | 4 | 34.99 | 139.96 | 5.2 |   |
| P-0618227 | 1 | 4104970 | 081942261322 | NV-8373W | Norvane | NRVN CTOP OVEN CONVECT WHT | SKA | RET | 4 | 179.99 | 719.96 | 19.5 |   |
| P-0618227 | 2 | 4106709 | 085170107926 | TH-2010G | Thermora | CTOP OVEN CONVECT THERMORA GRY | SKA | RET | 1 | 124.99 | 124.99 | 19.5 |   |
| P-0618227 | 3 | 4108170 | 049301461127 | VB-8837S | Vale Basics | VALE BSC SS 4-SL TOASTER SS | SKA | RET | 3 | 34.99 | 104.97 | 5.2 |   |
| P-0618227 | 4 | 4107535 | 069377961604 | QL-4015B | Quillon | QUILLON PERS BLENDER 24OZ BLK | SKA | RET | 3 | 29.99 | 89.97 | 3.6 |   |
| P-0618227 | 5 | 4107078 | 085170329472 | TH-1124R | Thermora | THERMORA HAND MIXER 5SPD RED | SKA | RET | 2 | 29.99 | 59.98 | 2.8 |   |
| P-0618227 | 6 | 4104636 | 081942166047 | NV-1120N | Norvane | SS 4-SL TOASTER NRVN NVY | SKA | RET | 4 | 64.99 | 259.96 | 5.2 |   |
| P-0618227 | 7 | 4104787 | 081942077138 | NV-2105G | Norvane | NRVN PERS BLENDER 24OZ GRY | SKA | RET | 1 | 54.99 | 54.99 | 3.6 |   |
| P-0618227 | 8 | 4108932 | 049301356423 | VB-3982B | Vale Basics | VALE BSC FOOD PROC 10C BLK | SKA | RET | 1 | 64.99 | 64.99 | 11.4 |   |
| P-0618227 | 9 | 4108002 | 069377237839 | QL-8311W | Quillon | QUILLON HAND MIXER 5SPD WHT | SKA | RET | 5 | 24.99 | 124.95 | 2.8 |   |
| P-0618227 | 10 | 4106647 | 085170778645 | TH-4767B | Thermora | THERMORA PERS BLENDER 24OZ BLK | SKA | RET | 4 | 39.99 | 159.96 | 3.6 |   |
| P-0618227 | 11 | 4109687 | 074426507535 | BK-7894R | Brookmere | BROOKMERE WAFFLE MKR FLIP RED | SKA | RET | 1 | 49.99 | 49.99 | 7.2 |   |
| P-0618227 | 12 | 4104895 | 081942972396 | NV-8630S | Norvane | NRVN CTOP OVEN CONVECT SS | SKA | RET | 2 | 189.99 | 379.98 | 19.5 |   |
| P-0618227 | 13 | 4109530 | 074426661329 | BK-6360B | Brookmere | BROOKMERE PERS BLENDER 24OZ BLK | SKA | RET | 2 | 44.99 | 89.98 | 3.6 |   |
| P-0618227 | 14 | 4106630 | 085170093335 | TH-4538R | Thermora | THERMORA STND MIXER 4.5QT RED | SKA | RET | 1 | 229.99 | 229.99 | 24 |   |
| P-0618227 | 15 | 4105721 | 072918891148 | HD-9355W | Halden | HALDEN FULL BLENDER 64OZ WHT | SKA | RET | 1 | 79.99 | 79.99 | 8.9 |   |
| P-0618227 | 16 | 4104547 | 081942803935 | NV-7987G | Norvane | NRVN 12C DRIP COFFEEMKR GRY | SKA | RET | 1 | 79.99 | 79.99 | 6.5 |   |
| P-0618227 | 17 | 4107514 | 069377082217 | QL-5659N | Quillon | QUILLON STND MIXER 4.5QT NVY | SKA | RET | 2 | 184.99 | 369.98 | 24 |   |
| P-0618230 | 1 | 4108400 | 049301042074 | VB-8820R | Vale Basics | VALE BSC PERS BLENDER 24OZ RED | SKA | RET | 3 | 24.99 | 74.97 | 3.6 |   |
| P-0618230 | 2 | 4109433 | 074426296538 | BK-4096S | Brookmere | BROOKMERE STND MIXER 4.5QT SS | SKA | RET | 1 | 249.99 | 249.99 | 24 |   |
| P-0618230 | 3 | 4106829 | 085170023974 | TH-2236W | Thermora | THERMORA ELEC KETTLE 1.7L WHT | SKA | RET | 3 | 29.99 | 89.97 | 3.1 |   |
| P-0618230 | 4 | 4106255 | 072918346327 | HD-1928N | Halden | HALDEN HAND MIXER 5SPD NVY | SKA | RET | 2 | 29.99 | 59.98 | 2.8 |   |
| P-0618230 | 5 | 4107589 | 069377439592 | QL-5942W | Quillon | QUILLON 6QT SLOW COOKER WHT | SKA | RET | 3 | 39.99 | 119.97 | 12.5 |   |
| P-0618230 | 6 | 4106682 | 085170809295 | TH-6625N | Thermora | 6QT SLOW COOKER THERMORA NVY | SKA | RET | 2 | 39.99 | 79.98 | 12.5 |   |
| P-0618230 | 7 | 4109788 | 074426906185 | BK-5357W | Brookmere | BROOKMERE MULTICOOKER 8QT WHT | SKA | RET | 2 | 129.99 | 259.98 | 15.2 |   |
| P-0618230 | 8 | 4107918 | 069377378952 | QL-2164R | Quillon | QUILLON MULTICOOKER 8QT RED | SKA | RET | 1 | 109.99 | 109.99 | 15.2 |   |
| P-0618230 | 9 | 4109530 | 074426661329 | BK-6360B | Brookmere | BROOKMERE PERS BLENDER 24OZ BLK | SKA | RET | 2 | 44.99 | 89.98 | 3.6 |   |
| P-0618230 | 10 | 4106709 | 085170107926 | TH-2010G | Thermora | CTOP OVEN CONVECT THERMORA GRY | SKA | RET | 2 | 124.99 | 249.98 | 19.5 |   |

… (1,466 more rows in the original file)

## WMS\_pallet\_status\_20260420.csv

[Open the file](inputs/WMS_pallet_status_20260420.csv) · CSV table, 7 KB

| pallet\_id | dept | cond | sealed\_date | location | status | gross\_lb | length\_in | width\_in | height\_in | comment |
|---|---|---|---|---|---|---|---|---|---|---|
| P-0618210 | HVC | NEW | 2026-04-01 | C26-07-C | RELEASED | 372 | 48 | 40 | 58 |   |
| P-0618219 | HVC | NEW | 2026-04-07 | E20-34-B | RELEASED | 466 | 48 | 40 | 65 |   |
| P-0618224 | SKA | RET | 2026-04-02 | E29-41-C | RELEASED | 468 | 48 | 40 | 70 |   |
| P-0618227 | SKA | RET | 2026-04-01 | F19-36-B | RELEASED | 379 | 48 | 40 | 58 |   |
| P-0618230 | SKA | RET | 2026-04-02 | E15-39-B | RELEASED | 447 | 48 | 40 | 65 |   |
| P-0618236 | FLC | RET | 2026-04-17 | F33-01-B | RELEASED | 340 | 48 | 40 | 62 |   |
| P-0618244 | FLC | RET | 2026-04-17 | D25-22-A | RELEASED | 314 | 48 | 40 | 58 |   |
| P-0618247 | FLC | RET | 2026-04-17 | D27-08-B | RELEASED | 366 | 48 | 40 | 66 |   |
| P-0618256 | FLC | RET | 2026-04-10 | E11-20-A | RELEASED | 349 | 48 | 40 | 65 |   |
| P-0618261 | TLS | RET | 2026-04-17 | F20-18-A | RELEASED | 630 | 48 | 40 | 72 |   |
| P-0618262 | TLS | RET | 2026-04-17 | E32-37-B | RELEASED | 630 | 48 | 40 | 66 |   |
| P-0618269 | TLS | RET | 2026-04-10 | E21-37-A | RELEASED | 585 | 48 | 40 | 66 |   |
| P-0618270 | PCR | NEW | 2026-04-10 | E17-18-C | RELEASED | 504 | 48 | 40 | 67 |   |
| P-0618276 | OUT | NEW | 2026-04-16 | C28-08-C | RELEASED | 510 | 48 | 40 | 65 |   |
| P-0618279 | OUT | NEW | 2026-04-15 | E18-36-A | RELEASED | 425 | 48 | 40 | 66 |   |
| P-0618287 | OUT | NEW | 2026-04-14 | E14-23-C | RELEASED | 479 | 48 | 40 | 72 |   |
| P-0618288 | OUT | NEW | 2026-04-09 | D37-13-C | RELEASED | 497 | 48 | 40 | 66 |   |
| P-0618297 | SKA | RET | 2026-04-16 | C17-27-C | RELEASED | 431 | 48 | 40 | 66 |   |
| P-0618300 | SKA | RET | 2026-04-13 | D31-26-B | RELEASED | 459 | 48 | 40 | 70 |   |
| P-0618304 | SKA | RET | 2026-04-16 | D23-19-A | RELEASED | 450 | 48 | 40 | 63 |   |
| P-0618311 | SKA | RET | 2026-04-14 | D14-42-A | RELEASED | 444 | 48 | 40 | 69 |   |
| P-0618318 | OUT | RET | 2026-04-10 | D33-13-A | RELEASED | 338 | 48 | 40 | 60 |   |
| P-0618326 | OUT | RET | 2026-04-10 | F35-28-C | RELEASED | 394 | 48 | 40 | 62 |   |
| P-0618335 | OUT | RET | 2026-04-14 | F36-36-C | RELEASED | 382 | 48 | 40 | 63 |   |
| P-0618336 | OUT | RET | 2026-04-16 | E24-05-A | RELEASED | 418 | 48 | 40 | 66 |   |
| P-0618340 | OUT | RET | 2026-04-09 | E24-21-B | RELEASED | 396 | 48 | 40 | 59 |   |
| P-0618347 | OUT | RET | 2026-04-09 | D15-31-C | RELEASED | 360 | 48 | 40 | 59 |   |
| P-0618352 | HVC | RET | 2026-04-15 | C26-30-C | RELEASED | 466 | 48 | 40 | 68 |   |
| P-0618356 | HVC | RET | 2026-04-15 | D20-03-A | RELEASED | 440 | 48 | 40 | 65 |   |
| P-0618365 | HVC | RET | 2026-04-14 | F17-26-C | RECALL HOLD | 384 | 48 | 40 | 59 | CPSC RECALL SKU 4471902 - DO NOT SHIP |
| P-0618370 | HVC | RET | 2026-04-15 | D20-35-B | RELEASED | 448 | 48 | 40 | 70 |   |
| P-0618372 | DEC | RET | 2026-04-14 | C37-31-A | RELEASED | 316 | 48 | 40 | 61 |   |
| P-0618378 | DEC | RET | 2026-04-10 | D24-14-C | RELEASED | 350 | 48 | 40 | 65 |   |
| P-0618385 | DEC | RET | 2026-04-13 | C19-01-A | RELEASED | 359 | 48 | 40 | 63 |   |
| P-0618389 | DEC | RET | 2026-04-13 | D21-15-A | RELEASED | 339 | 48 | 40 | 68 |   |
| P-0618390 | DEC | RET | 2026-04-10 | C23-04-C | RELEASED | 340 | 48 | 40 | 61 |   |
| P-0618392 | TLS | RET | 2026-04-17 | C32-08-C | RELEASED | 584 | 48 | 40 | 65 |   |
| P-0618394 | TLS | RET | 2026-04-09 | C30-14-A | RELEASED | 592 | 48 | 40 | 67 |   |
| P-0618402 | FLC | RET | 2026-04-13 | E13-17-C | RELEASED | 343 | 48 | 40 | 64 |   |
| P-0618407 | FLC | RET | 2026-04-09 | F25-12-B | RELEASED | 361 | 48 | 40 | 66 |   |
| P-0618416 | FLC | RET | 2026-04-13 | E23-36-C | RELEASED | 337 | 48 | 40 | 60 |   |
| P-0618425 | DEC | NEW | 2026-04-10 | E38-10-C | RELEASED | 293 | 48 | 40 | 61 |   |
| P-0618428 | DEC | NEW | 2026-04-14 | D33-34-B | RELEASED | 312 | 48 | 40 | 63 |   |
| P-0618429 | DEC | NEW | 2026-04-10 | E26-14-B | RELEASED | 353 | 48 | 40 | 62 |   |
| P-0618432 | PCR | RET | 2026-04-13 | C24-02-C | QC HOLD | 208 | 48 | 40 | 38 | HYGIENE REVIEW - OPENED PCR UNITS |
| P-0618441 | CKW | NEW | 2026-04-16 | E13-20-B | RELEASED | 580 | 48 | 40 | 64 |   |
| P-0618442 | CKW | NEW | 2026-04-13 | E27-10-B | RELEASED | 728 | 48 | 40 | 63 |   |
| P-0618448 | CKW | RET | 2026-04-15 | F11-17-A | RELEASED | 477 | 48 | 40 | 57 |   |
| P-0618456 | CKW | RET | 2026-04-15 | C36-32-C | RELEASED | 650 | 48 | 40 | 64 |   |
| P-0618460 | CKW | RET | 2026-04-16 |   | CONSOLIDATED | 0 | 48 | 40 | 0 | MERGED TO P-0618456 04/18 |
| P-0618464 | BED | NEW | 2026-04-13 | F14-15-C | RELEASED | 399 | 48 | 40 | 65 |   |
| P-0618472 | BED | NEW | 2026-04-17 | E13-41-C | RELEASED | 479 | 48 | 40 | 64 |   |
| P-0618478 | BED | NEW | 2026-04-10 | D15-40-B | RELEASED | 353 | 48 | 40 | 69 |   |
| P-0618485 | BED | NEW | 2026-04-10 | C29-32-B | RELEASED | 478 | 48 | 40 | 61 |   |
| P-0618490 | BED | NEW | 2026-04-10 | D17-08-A | RELEASED | 437 | 48 | 40 | 69 |   |
| P-0618494 | BED | NEW | 2026-04-09 | D16-25-A | RELEASED | 387 | 48 | 40 | 66 |   |
| P-0618503 | BED | NEW | 2026-04-09 | C30-06-A | RELEASED | 449 | 48 | 40 | 58 |   |
| P-0618509 | BED | NEW | 2026-04-13 | D14-26-C | RELEASED | 395 | 48 | 40 | 65 |   |
| P-0618518 | BED | NEW | 2026-04-16 | E12-21-B | RELEASED | 460 | 48 | 40 | 63 |   |

… (54 more rows in the original file)
