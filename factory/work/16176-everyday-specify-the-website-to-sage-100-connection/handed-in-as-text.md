# What the team of AIs handed in, as text

[Back](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Web\_Sage\_Field\_Map\_and\_Listings.xlsx

[Open the file](output/Web_Sage_Field_Map_and_Listings.xlsx) · Excel workbook, 158 KB

**Sheet: Read me**

| Website and Sage 100 connection: field map and listings |   |   |
|---|---|---|
| Goes with the interface specification of April 17, 2026. Figures come from the Sage and website extracts taken after closing on Monday, April 13. |   |   |
| Settings used by the formulas |   |   |
| Date the promotions are tested against | 2026-04-13 | Change it and the sale prices change. On May 1, for example, the calf hutch promotion starts and the Pasturelle one is over. |
| Single units held back for the counter | 2 | Raul, April 9 |
| Case discount | 0.05 | Jorge, April 9 |
| Warehouse offered on the website | 000 | Twin Falls only. Raul, April 9 |
| What is in the workbook |   |   |
| Map Sage to website |   | Each website field the connection sets, the Sage field behind it, the rule and an example. |
| Map website to Google |   | Each Google attribute, where it is filled from, and the feed settings to change. |
| Listings |   | All 166 website products with the Sage item and the price and quantity that would be loaded. Formulas read the two Sage sheets, so any figure can be traced. |
| To do |   | Duplicates, listings not in Sage, inactive items, wrong UPCs, barcodes on the case cartons, wrong promotions: who does what. |
| New drafts |   | Nine approved Sage items that have no page yet. |
| Google issues |   | The 32 refusals, one by one. |
| Sage items, Sage stock |   | Monday's Sage extracts, unchanged, with helper columns at the right. |
| Count of the listings |   |   |
| Products on the website | 166 |   |
| Matched to a Sage item | 163 | 131 by an exact SKU, 18 where zeros, dashes or letter case had been lost, 14 by manufacturer part number. Every match was checked against the Sage description, brand and weight. |
| No match in Sage | 3 | Gift certificate, maintenance school, starter bundle. All three are the known web-only listings. |
| Listings that share an item with another | 4 | Two pairs: 1042 and 2330, 1053 and 1172. Both of a pair show the same price and quantity here. I propose keeping 2330 and 1172. Check 12 months of Shopping clicks and sales first: if the older ID carries the history, keep that ID and give it the better name and SKU instead. The link (rcm\_sage\_item) … |
| Inactive in Sage but still on the website | 5 |   |
| Sold by the case | 14 |   |
| Drop-ship | 8 |   |
| Sold by quotation | 3 |   |
| Pickup only (corrosive or oxidizer) | 8 |   |
| Price on the website differs from Sage | 37 | 35 regular prices, and the sale prices of three items (one listing is in both groups). |
| Offered on the website Monday, but nothing to sell | 23 | 19 active listings with nothing free in Twin Falls after orders and the two held back (2 of them are cases, with less than a full case free), and 4 inactive items. |
| Google after the change |   |   |
| Listings in the feed | 146 | 164 today. Counts the starter bundle, which stays in as it is. |
| ... with a good GTIN | 104 | All are single listings. 145 listings carry the "Missing GTIN" warning today. |
| ... with brand and part number, but no GTIN | 20 | 15 have no UPC in Sage and 5 have a wrong one. Some of these may keep a warning until a code is found. |
| ... Rock Creek own label, no identifier | 7 | Sent as identifier\_exists = no. |
| ... sealed cases, no code yet | 14 | Sent with the brand only. The single unit's UPC and part number do not identify a case. Raul reads the cartons: see "To do". |
| How to read "Listings" |   |   |
| no price |   | The regular price field is emptied. The page stays up and the item cannot be bought online. |
| none shown |   | Quantity tracking is switched off. Drop-ship items can always be ordered; quotation items have no price. |
| leave as is |   | Web-only listing. The connection does not touch it. |
| Colors |   | Green: what would be loaded. Yellow: needs attention or changes. Red: duplicate, or out of stock. |

**Sheet: Map Sage to website**

| Field map 1: Sage 100 to the website |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Field names on the right are those of the WooCommerce REST API (wc/v3). meta: marks a custom field on the product. Runs are in section 7 of the specification. |   |   |   |   |   |   |
| No. | What it sets on the website | Sage field | Rule | WooCommerce field | Run | Example from Monday, or note |
| 1 | Which Sage item | (none: set once by us) | Links the listing to its Sage item. Loaded once from column D of "Listings", then kept by Floyd. Left empty on the two retired duplicates (1042 and 1053). Holds WEB-ONLY for the three listings that are not in Sage. The connection finds a listing by its website ID and this field, never by its SKU. … | meta: rcm\_sage\_item | Read every run | ID 1293, SKU BW10740, holds 005120. Text: keep the leading zeros. |
| 2 | Single or case | (none: set once by us) | UNIT or CASE. Loaded once from column E of "Listings". | meta: rcm\_sell\_as | Read every run | ID 1664 holds PD-110 and CASE. |
| 3 | Case pack the listing was written for | (none: set once by us)<br>Compared with CI\_Item.SalesUMConvFctr | Case listings only. Loaded once from column U of "Listings"; after that only Floyd changes it, when he has corrected the title and photo. While it differs from SalesUMConvFctr the case is held out of stock. When they agree again, the next run puts the case back on sale and sends its price with the … | meta: rcm\_case\_pack | Read every run; filled only on a new case draft | ID 1664 holds 4. If Sage changes to 6, the case goes out of stock until Floyd types 6. |
| 4 | Regular price, single | CI\_Item.StandardUnitPrice | As it stands in Sage. Sent as text with two decimals. | regular\_price | Price run | ID 1655, PD-110: "36.90" |
| 5 | Regular price, case | CI\_Item.StandardUnitPrice<br>CI\_Item.SalesUMConvFctr | Unit price x units in the case x 0.95, rounded to the cent, half a cent up. Use decimal arithmetic, not floating point. Never taken from the promotion price. | regular\_price | Price run; also the run that puts a case back on sale after a pack change | ID 2043, HW-OB-100-CS: 11.35 x 10 x 0.95 = 107.825, loads "107.83" |
| 6 | No price (sold by quotation) | CI\_Item.StandardUnitPrice = 0 | Send an empty string, never "0". A zero would make the item free. With no price, the website shows no Add to cart button. This price change does not wait for the night. | regular\_price = ""<br>sale\_price = "" | Stock run and price run | ID 2740, NE-PLC-8 |
| 7 | Sale price | CI\_Item.SaleMethod<br>CI\_Item.SalesPromotionPrice | Single listings only. Sent when SaleMethod = P, today is within the two dates, and the promotion price is above zero and below the regular price. Otherwise send an empty string, which clears any old sale. | sale\_price | Price run; date change run | ID 1655: "32.90". ID 2206 (colostrum bags): "", because the promotion ended March 31. |
| 8 | Sale start date | CI\_Item.SaleStartingDate | Date at 00:00:00. Empty string when there is no sale. | date\_on\_sale\_from | Price run; date change run | ID 1655: 2026-04-01T00:00:00 |
| 9 | Sale end date | CI\_Item.SaleEndingDate | Date at 23:59:59, because the last day counts. Empty string when there is no sale. | date\_on\_sale\_to | Price run; date change run | ID 1655: 2026-04-30T23:59:59 |
| 10 | Quantity, single | IM\_ItemWarehouse.QuantityOnHand, QuantityOnSalesOrder, QuantityOnBackOrder, WarehouseCode = 000 | On hand - on sales order - on back order - 2 held back - units on website orders in status Processing. Not below zero. Whole numbers. | stock\_quantity | Stock run and price run | ID 1655: 50 - 4 - 0 - 2 = 44. No web orders were waiting on Monday. |
| 11 | Quantity, case | As above, and CI\_Item.SalesUMConvFctr | The single quantity above divided by the units in the case, whole cases only. 0 while the case pack the listing was written for (No. 3) differs from Sage, or while the pack in Sage is 1. | stock\_quantity | Stock run and price run | ID 1664: 44 / 4 = 11 |
| 12 | Stock kept by the website | CI\_Item.UDF\_DROPSHIP<br>CI\_Item.StandardUnitPrice | True for stocked items. False for drop-ship and quotation items, which show no quantity. | manage\_stock | Stock run and price run | ID 2666, NE-VP-5: false |
| 13 | In stock or out of stock | As for quantity, and CI\_Item.InactiveItem, CI\_Item.InternetEnabled | Stocked items: WooCommerce sets this from the quantity. Drop-ship and quotation items: send "instock". Inactive items, and items no longer approved for the web: manage\_stock true, quantity 0. | stock\_status | Stock run and price run | ID 2292, 009205: 3 on hand but inactive, so quantity 0 |
| 14 | Back orders | (fixed) | Always "no". | backorders | Stock run and price run |   |
| 15 | Barcode | CI\_Item.UDF\_UPC | Single listings only. Pad with zeros on the left to 12 digits, test the check digit, and send only if it is right. Leave case listings empty: the code belongs to the single unit, and WooCommerce refuses the same code on two products. | global\_unique\_id | Price run | HW-N6-L: 74219132777 is sent as 074219132777. NL-2107: check digit wrong, not sent. |
| 16 | Show on Google | CI\_Item.UDF\_HAZMAT<br>CI\_Item.StandardUnitPrice<br>CI\_Item.InactiveItem, InternetEnabled | "no" if the item is corrosive or an oxidizer, is sold by quotation, is inactive or is no longer approved. Otherwise "yes". | meta: rcm\_google\_show | Price run | ID 2575, CC-ALK-5: no |
| 17 | GTIN for Google | CI\_Item.UDF\_UPC | Single listings: the padded and tested code; empty if there is no good code. Case listings: the connection neither fills nor clears it, because the code in Sage belongs to the single unit. Floyd types the case's own barcode here if the carton has one. | meta: rcm\_google\_gtin | Price run | ID 1655 holds 733105121294. ID 1664, the case, is empty. |
| 18 | Multipack for Google | (none) | Empty on every listing; the connection never fills it. Google accepts it only for packs the retailer makes up, and ours are sealed cases. If we do pack a case ourselves, Floyd types the number of units here and the single unit's UPC in rcm\_google\_gtin. | meta: rcm\_google\_multipack | Not sent | ID 1664: empty |
| 19 | MPN for Google | CI\_Item.UDF\_MFG\_PART | Single listings: as it stands in Sage. Empty for Rock Creek own label. Case listings: neither filled nor cleared, because the number in Sage is that of the single unit. | meta: rcm\_google\_mpn | Price run | ID 1655: PAS-110. ID 1664: empty. |
| 20 | Identifier exists, for Google | CI\_Item.UDF\_UPC, UDF\_MFG\_PART | "no" only when the item has neither a UPC nor a manufacturer part number. Otherwise empty. | meta: rcm\_google\_identifier\_exists | Price run | ID 1767, RC-CUP-NR: no |
| 21 | Sale dates for Google | CI\_Item.SaleStartingDate, SaleEndingDate | Start and end in one value with the Mountain Time offset for each date (-0600 in summer, -0700 in winter). Empty when there is no sale. | meta: rcm\_google\_sale\_dates | Price run; date change run | ID 1655: 2026-04-01T00:00-0600/2026-04-30T23:59-0600 |
| 22 | Handling days for Google | CI\_Item.UDF\_DROPSHIP | Drop-ship items: 7 and 10. Others: empty. | meta: rcm\_google\_min\_handling<br>meta: rcm\_google\_max\_handling | Price run | ID 2710, CR-HUT-S: 7 and 10 |
| 23 | New listing, as a draft | CI\_Item.InternetEnabled = Y, InactiveItem = N, ItemType = 1 | If no listing in any status holds this item as UNIT, create one with status "draft". (An unpublished listing counts here, though it is never a duplicate.) Name: the Sage description, as a placeholder. SKU: the item code. Shipping class: pickup-only if UDF\_HAZMAT = Y, drop-ship-freight if … | POST products<br>status = "draft" | Stock run | Nine on the first run: see "New drafts". |
| 24 | New case listing, as a draft | CI\_Item.UDF\_WEB\_CASE = Y (new field) | As above for CASE, with "-CS" after the SKU, and rcm\_case\_pack = CI\_Item.SalesUMConvFctr. The barcode and the GTIN, MPN and multipack for Google stay empty. Needed because 31 approved items have a case pack in Sage but only 14 are sold by the case on the website. | POST products<br>status = "draft" | Stock run | Floyd sets Y on the 14 items that have a case listing now. |
| 25 | Weight, on new drafts only | CI\_Item.ShipWeight | Text in Sage; convert to a number. Times the units in the case for case drafts. If it is blank, leave the weight empty and name the item in the notice. Never sent to an existing listing. | weight | Stock run, drafts only | Sage has no weight for 4 items now on the website (006220, NC-VLV, CR-THRM, TL-MAT). The website weights stay. |
| Never sent to an existing listing |   |   |   |   |   |   |
|   | Website field | Sage field | Why |   |   |   |
|   | Name, descriptions, SEO title and meta description | CI\_Item.ItemCodeDesc | Written by Samir and Floyd for search. The Sage text is for pick tickets. |   |   |   |
|   | Photos, categories, tags, web address | (none) | Written by Samir and Floyd for search. |   |   |   |
|   | SKU | CI\_Item.ItemCode | The connection does not need it. 32 listings carry a SKU that differs from the Sage code; Floyd may correct them at leisure without harm to the connection or to Google. |   |   |   |
|   | Brand, shipping class, weight | UDF\_BRAND, UDF\_HAZMAT, ShipWeight | Already right on the website. Set only on a new draft (brand is left to Floyd). |   |   |   |
|   | Customer and route price levels | IM\_PriceCode | Never read. The ODBC login is not to be given this table. |   |   |   |
|   | Stock in Jerome and on the trucks | IM\_ItemWarehouse, warehouses 001, 101, 102 | Never read. Nothing ships to web customers from there. |   |   |   |

**Sheet: Map website to Google**

| Field map 2: the website to Google Merchant Center |   |   |   |   |
|---|---|---|---|---|
| Set in the Cart Feed Composer plugin. Leave a product out of the feed when rcm\_google\_show = "no", and keep leaving out the Gift Certificates &amp; Events category. |   |   |   |   |
| Google attribute | Filled from today | To be filled from | Change? | Rule or note |
| id | WooCommerce product ID | WooCommerce product ID | No | Must never change. The ad history is held against these numbers. |
| title, description, link, image\_link | Product name, short description, page address, main photo | Same | No |   |
| price | Regular price | Same | No | The regular price, also while a sale is on. |
| sale\_price | Sale price | Same | No | Empty when no promotion is in force. |
| sale\_price\_effective\_date | Not sent | rcm\_google\_sale\_dates | Add | Lets Google start and end the sale price on the right day. |
| availability | In stock box | Same | No | in\_stock or out\_of\_stock. Correct once the connection sets the box. Drop-ship items are in\_stock, with handling days. |
| gtin | Not sent | rcm\_google\_gtin | Add | Single listings: only codes that pass the check digit. Case listings: empty, unless Floyd has typed in the barcode from the carton. |
| mpn | Not sent | rcm\_google\_mpn | Add | Sent with the brand, on single listings. It identifies the 20 advertised items that have a maker's number but no usable UPC. Empty on case listings. |
| identifier\_exists | Not sent | rcm\_google\_identifier\_exists | Add | "no" on the seven Rock Creek own-label items only. Never use it for a branded item whose code is missing or wrong. |
| multipack | Not sent | rcm\_google\_multipack | Add | Empty on every listing today. Google accepts it only for packs the retailer makes up, and our pages call our cases sealed. Use it, with the single unit's UPC, only for a case that we pack ourselves. |
| min\_handling\_time, max\_handling\_time | Not sent | rcm\_google\_min\_handling, rcm\_google\_max\_handling | Add | 7 and 10 business days on drop-ship items. Empty on the rest, which use the Merchant Center setting. |
| brand | Brand | Same | No |   |
| condition | Fixed value: new | Same | No | If the refurbished tank (ID 2744) is ever given a price, it must be sent as refurbished. It is out of the feed while it has none. |
| shipping\_weight | Weight (lbs) | Same | No |   |
| product\_type | Category | Same | No |   |
| google\_product\_category | Not sent | Not sent | No | Google assigns one itself. None of the 32 refusals comes from this. |
| Feed and Merchant Center settings |   |   |   |   |
| Setting | Now | Change to | Change? | Why |
| Feed built | Daily, 2:00 AM | Daily, 3:30 AM | Change | After the price run at 3:05 AM and its two retries. Changed on May 14. |
| Merchant Center fetch | Daily, 3:00 AM | Daily, 4:00 AM Mountain | Change | Two hours to spare before 6:00 AM. Changed on May 14. |
| Automatic item updates: price and availability | Off | On | Change | Google fetches the file once a day, but stock changes all day. With this on, Google corrects itself from the product page between fetches. Turned on by April 20. |
| Products in the feed | All but Gift Certificates &amp; Events (164) | Also leave out rcm\_google\_show = "no" (146 remain) | Change | Takes out 8 pickup-only cleaners, 3 quotation items and 5 inactive items. The 2 duplicates go when Floyd retires them. The cleaners and quotation items are left out from April 20. |

**Sheet: Listings**

| Every product on the website: its Sage item and what the connection would load |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One line per website product (166). Green columns are what would be loaded, from Monday's extracts. Prices as of the date in "Read me". Filter on "Mark for Floyd" to see the problem listings. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| LISTING AND SAGE ITEM |   |   |   |   |   |   | WHAT THE CONNECTION WOULD LOAD |   |   |   |   |   | ON THE WEBSITE MONDAY |   |   |
| Website ID | Website SKU | Website name | Sage item | Sells as | Kind | Mark for Floyd | Regular price to load | Sale price to load | Sale starts | Sale ends | Quantity to load | Stock status to load | Website regular price now | Website sale price now | Website quantity now |
| 1042 | TRM742 | 14 inch Hoof Nippers - Trimline | TL-NIP-14 | UNIT | Stocked | DUPLICATE of 2330 (same Sage item TL-NIP-14). Retire this one; do not load its link. | 64 |   |   |   | 30 | in stock | 64 |   | 33 |
| 1053 | 4540 | Goat Inflations One Piece Rubber (Pair) | 004540 | UNIT | Stocked | DUPLICATE of 1172 (same Sage item 004540). Retire this one; do not load its link. | 13.8 |   |   |   | 92 | in stock | 12.95 |   | 106 |
| 1059 | 004510 | Brightwater 21 mm Round Rubber Milking Liners, Set of 4 | 004510 | UNIT | Stocked |   | 21.4 |   |   |   | 91 | in stock | 20.5 |   | 104 |
| 1064 | 004510-CS | Brightwater 21 mm Round Rubber Milking Liners, Set of 4 (Case of 6) | 004510 | CASE | Stocked |   | 121.98 |   |   |   | 15 | in stock | 116.85 |   | 17 |
| 1068 | 004511 | Brightwater 22 mm Round Rubber Milking Liners, Set of 4 | 004511 | UNIT | Stocked |   | 21.4 |   |   |   | 117 | in stock | 20.5 |   | 119 |
| 1074 | 004511-CS | Brightwater 22 mm Round Rubber Milking Liners, Set of 4 (Case of 6) | 004511 | CASE | Stocked |   | 121.98 |   |   |   | 19 | in stock | 116.85 |   | 20 |
| 1092 | 004512 | Brightwater 23 mm Round Rubber Milking Liners, Set of 4 | 004512 | UNIT | Stocked |   | 21.9 |   |   |   | 118 | in stock | 20.95 |   | 132 |
| 1110 | 4518 | Brightwater 21 mm Square Vented Milking Liners, Set of 4 | 004518 | UNIT | Stocked |   | 24.75 |   |   |   | 92 | in stock | 23.7 |   | 105 |
| 1122 | 004519 | Brightwater 22 mm Square Vented Milking Liners, Set of 4 | 004519 | UNIT | Inactive | INACTIVE IN SAGE. Page stays up, sold out, until Samir decides. | 24.75 |   |   |   | 0 | out of stock | 24.75 |   | 4 |
| 1131 | 004524 | Brightwater 20 mm Jersey Milking Liners, Set of 4 | 004524 | UNIT | Stocked |   | 23.1 |   |   |   | 96 | in stock | 22.1 |   | 109 |
| 1148 | 004530 | Brightwater 21 mm Round Silicone Milking Liners, Set of 4 | 004530 | UNIT | Stocked |   | 58.6 |   |   |   | 1 | in stock | 56.1 |   | 24 |
| 1156 | 004530-CS | Brightwater 21 mm Round Silicone Milking Liners, Set of 4 (Case of 6) | 004530 | CASE | Stocked |   | 334.02 |   |   |   | 0 | out of stock | 319.77 |   | 3 |
| 1160 | 4531 | Brightwater 22 mm Triangular Silicone Milking Liners, Set of 4 | 004531 | UNIT | Stocked |   | 61.25 |   |   |   | 29 | in stock | 58.6 |   | 54 |
| 1172 | 004540 | Brightwater Goat Milking Inflations, One-Piece, Pair | 004540 | UNIT | Stocked | DUPLICATE of 1053 (same Sage item 004540). Keep this one. | 13.8 |   |   |   | 92 | in stock | 13.2 |   | 102 |
| 1186 | 004541 | Brightwater Goat Silicone Milking Inflations, Pair | 004541 | UNIT | Stocked |   | 27.95 |   |   |   | 1 | in stock | 26.75 |   | 11 |
| 1199 | NL-2105 | Norden 21-05 Triangular Vented Liners, Set of 4 | NL-2105 | UNIT | Stocked |   | 29.95 |   |   |   | 110 | in stock | 29.95 |   | 114 |
| 1215 | NL-2107 | Norden 21-07 Triangular Vented Liners, Set of 4 | NL-2107 | UNIT | Stocked |   | 29.95 |   |   |   | 55 | in stock | 29.95 |   | 59 |
| 1224 | N2182-56 | Norden Stainless Teat Cup Shell, 5-7/8 in | NL-SHL-SS | UNIT | Stocked |   | 18.25 |   |   |   | 116 | in stock | 18.25 |   | 128 |
| 1231 | N2195-87 | Norden Lightweight Stainless Teat Cup Shell, 5-7/8 in | NL-SHL-LW | UNIT | Stocked |   | 21.6 |   |   |   | 69 | in stock | 21.6 |   | 72 |
| 1240 | NL-BRSH | Norden Double-Ended Liner Brush | NL-BRSH | UNIT | Stocked |   | 9.85 |   |   |   | 134 | in stock | 9.85 |   | 140 |
| 1248 | 005110 | Brightwater Clear PVC Milk Hose, 5/8 in x 100 ft | 005110 | UNIT | Stocked |   | 128.5 |   |   |   | 4 | in stock | 122.95 |   | 12 |
| 1267 | 005111 | Brightwater Clear PVC Milk Hose, 9/16 in x 100 ft | 005111 | UNIT | Stocked |   | 117.25 |   |   |   | 0 | out of stock | 112.2 |   | 2 |
| 1283 | 5112 | Brightwater Clear PVC Milk Hose, 3/4 in x 100 ft | 005112 | UNIT | Stocked |   | 162 |   |   |   | 12 | in stock | 155 |   | 33 |
| 1293 | BW10740 | Brightwater Silicone Milk Hose, 5/8 in x 50 ft | 005120 | UNIT | Stocked |   | 214 |   |   |   | 0 | out of stock | 204.8 |   | 11 |
| 1305 | 5130 | Brightwater Twin Pulsator Tubing, Black, 9/32 in x 100 ft | 005130 | UNIT | Stocked |   | 74.8 |   |   |   | 16 | in stock | 71.6 |   | 28 |
| 1322 | 005131 | Brightwater Single Pulsator Tubing, Clear, 9/32 in x 100 ft | 005131 | UNIT | Stocked |   | 46.9 |   |   |   | 31 | in stock | 44.9 |   | 33 |
| 1339 | 005140 | Brightwater Rubber Vacuum Hose, 3/4 in x 50 ft | 005140 | UNIT | Stocked |   | 96.4 |   |   |   | 15 | in stock | 92.25 |   | 34 |
| 1342 | RC-STA-4 | Rock Creek Short Air Tubes, Rubber, Set of 4 | RC-STA-4 | UNIT | Stocked |   | 7.6 |   |   |   | 217 | in stock | 7.6 |   | 227 |
| 1357 | RC-STA-4S | Rock Creek Short Air Tubes, Silicone, Set of 4 | RC-STA-4S | UNIT | Stocked |   | 15.2 |   |   |   | 88 | in stock | 15.2 |   | 93 |
| 1366 | RC-HH-1 | Rock Creek Stainless Hose Hanger, Single | RC-HH-1 | UNIT | Stocked |   | 11.4 |   |   |   | 86 | in stock | 11.4 |   | 90 |
| 1373 | RC-HH-2 | Rock Creek Stainless Hose Hanger, Double | RC-HH-2 | UNIT | Stocked |   | 16.9 |   |   |   | 121 | in stock | 16.9 |   | 131 |
| 1382 | N2364-60 | Norden Electronic Pulsator, 60/40, 24 VDC | NP-60E | UNIT | Stocked |   | 118 |   |   |   | 15 | in stock | 118 |   | 19 |
| 1397 | N2377-18 | Norden Electronic Pulsator, 65/35, 24 VDC | NP-65E | UNIT | Stocked |   | 118 |   |   |   | 0 | out of stock | 118 |   | 20 |
| 1409 | NP-PN2 | Norden Pneumatic Pulsator, 2-Port, Adjustable | NP-PN2 | UNIT | Inactive | INACTIVE IN SAGE. Page stays up, sold out, until Samir decides. | 94.5 |   |   |   | 0 | out of stock | 94.5 |   | 0 |
| 1423 | N2403-49 | Norden Pulsator Rebuild Kit for NP-60E and NP-65E | NP-RK60 | UNIT | Stocked |   | 19.75 |   |   |   | 94 | in stock | 19.75 |   | 104 |
| 1440 | NP-FLT | Norden Pulsator Air Filters, 10-Pack | NP-FLT | UNIT | Stocked |   | 14.3 |   |   |   | 120 | in stock | 14.3 |   | 135 |
| 1444 | NP-COIL | Norden Replacement Pulsator Coil, 24 VDC | NP-COIL | UNIT | Stocked |   | 33.9 |   |   |   | 8 | in stock | 33.9 |   | 10 |
| 1452 | N2442-66 | Norden 300 cc Milking Claw, Stainless and Polysulfone | NC-300 | UNIT | Stocked |   | 146 |   |   |   | 5 | in stock | 146 |   | 7 |
| 1468 | N2455-66 | Norden 420 cc Milking Claw, Stainless and Polysulfone | NC-420 | UNIT | Stocked |   | 168.5 |   |   |   | 0 | out of stock | 168.5 |   | 12 |
| 1479 | NC-300-BWL | Norden Replacement Lower Bowl for 300 cc Claw | NC-300-BWL | UNIT | Stocked |   | 28.4 |   |   |   | 133 | in stock | 28.4 |   | 136 |
| 1490 | NC-420-BWL | Norden Replacement Lower Bowl for 420 cc Claw | NC-420-BWL | UNIT | Stocked |   | 32.1 |   |   |   | 30 | in stock | 32.1 |   | 32 |
| 1500 | N2494-15 | Norden Claw Gasket, fits 300 cc and 420 cc | NC-GSK | UNIT | Stocked |   | 4.35 |   |   |   | 194 | in stock | 4.35 |   | 209 |
| 1511 | NC-VLV | Norden Claw Shut-Off Valve Assembly | NC-VLV | UNIT | Stocked |   | 12.8 |   |   |   | 56 | in stock | 12.8 |   | 72 |
| 1518 | 006201 | Brightwater Pipeline Gasket, EPDM, 1-1/2 in | 006201 | UNIT | Stocked |   | 1.85 |   |   |   | 104 | in stock | 1.85 |   | 106 |
| 1534 | 006202 | Brightwater Pipeline Gasket, EPDM, 2 in | 006202 | UNIT | Stocked |   | 2.1 |   |   |   | 123 | in stock | 2.1 |   | 125 |
| 1539 | 006203 | Brightwater Pipeline Gasket, EPDM, 3 in | 006203 | UNIT | Stocked |   | 3.25 |   |   |   | 162 | in stock | 3.25 |   | 165 |
| 1546 | 6210 | Brightwater Tri-Clamp, 304 Stainless, 2 in | 006210 | UNIT | Stocked |   | 9.7 |   |   |   | 88 | in stock | 9.7 |   | 98 |
| 1561 | 6211 | Brightwater Tri-Clamp, 304 Stainless, 3 in | 006211 | UNIT | Stocked |   | 12.4 |   |   |   | 57 | in stock | 12.4 |   | 59 |
| 1575 | 006220 | Brightwater Milk Inlet, 2 in Line x 5/8 in Hose, Stainless | 006220 | UNIT | Stocked |   | 23.5 |   |   |   | 46 | in stock | 23.5 |   | 52 |
| 1594 | 006230 | Brightwater Milk Pump Diaphragm, 6 in | 006230 | UNIT | Stocked |   | 41.75 |   |   |   | 0 | out of stock | 41.75 |   | 15 |
| 1610 | BW11739 | Brightwater Centrifugal Milk Pump Seal Kit, 1.5 HP | 006231 | UNIT | Stocked |   | 36.2 |   |   |   | 53 | in stock | 36.2 |   | 61 |
| 1628 | PD-101 | Pasturelle 0.5% Iodine Teat Dip, 1 gal | PD-101 | UNIT | Stocked |   | 24.8 |   |   |   | 103 | in stock | 24.8 |   | 122 |
| 1637 | PD-101-CS | Pasturelle 0.5% Iodine Teat Dip, 1 gal (Case of 4) | PD-101 | CASE | Stocked |   | 94.24 |   |   |   | 25 | in stock | 94.24 |   | 30 |
| 1647 | PD-102 | Pasturelle 1.0% Iodine Teat Dip, 1 gal | PD-102 | UNIT | Stocked |   | 29.6 |   |   |   | 63 | in stock | 28.4 |   | 77 |
| 1652 | PD-102-CS | Pasturelle 1.0% Iodine Teat Dip, 1 gal (Case of 4) | PD-102 | CASE | Stocked |   | 112.48 |   |   |   | 15 | in stock | 107.92 |   | 18 |
| 1655 | PD-110 | Pasturelle Barrier Iodine Teat Dip, 1 gal | PD-110 | UNIT | Stocked |   | 36.9 | 32.9 | 2026-04-01 | 2026-04-30 | 44 | in stock | 36.9 |   | 61 |

… (110 more rows and more columns in the original file)

**Sheet: To do**

| Listings that need a person |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Everything the connection cannot settle by itself. Dates are the last day that keeps the first load on Thursday, May 14. |   |   |   |   |   |   |   |
| What is wrong | Website ID | Website SKU | Website name | Sage item | What to do | Who | By |
| Two listings, one item | 1042 | TRM742 | 14 inch Hoof Nippers - Trimline | TL-NIP-14 | Unpublish, and add a 301 redirect to the page of ID 2330. Samir checks the ad history of both IDs first (see "Read me"). Leave rcm\_sage\_item empty on the one retired; Chidi does not load it. | Floyd, Samir | April 24 |
| Two listings, one item | 2330 | TL-NIP-14 | Trimline Hoof Nipper, 14 in | TL-NIP-14 | Keep. Its name and SKU follow our pattern. | Floyd | April 24 |
| Two listings, one item | 1053 | 4540 | Goat Inflations One Piece Rubber (Pair) | 004540 | Unpublish, and add a 301 redirect to the page of ID 1172. Samir checks the ad history of both IDs first. It is also priced 25 cents below its twin. Leave rcm\_sage\_item empty on the one retired; Chidi does not load it. | Floyd, Samir | April 24 |
| Two listings, one item | 1172 | 004540 | Brightwater Goat Milking Inflations, One-Piece, Pair | 004540 | Keep. Its name and SKU follow our pattern. | Floyd | April 24 |
| No match in Sage | 2763 | GIFT-CERT | Rock Creek Milker Supply Gift Certificate | none | Web only. Leave as it is. Chidi loads WEB-ONLY in rcm\_sage\_item. | Chidi | May 11 |
| No match in Sage | 2776 | SCHOOL-2026 | Parlor Maintenance School, Twin Falls, May 21, 2026 | none | Web only. Leave as it is. Chidi loads WEB-ONLY in rcm\_sage\_item. Take the page down after May 21. | Chidi | May 11 |
| No match in Sage | 2791 | BW-STARTER | New Parlor Starter Bundle (Towels, Dip Cup, Gloves) | none | Web only. Leave as it is. Chidi loads WEB-ONLY in rcm\_sage\_item. Selling one takes nothing off the stock of its parts until the order is keyed. | Chidi | May 11 |
| Inactive in Sage, still published | 1122 | 004519 | Brightwater 22 mm Square Vented Milking Liners, Set of 4 | 004519 | The connection sets it to sold out and takes it off Google. Proposed for the page: Keep the page. No other square vented liner comes in 22 mm, so link to 004518 (21 mm square) and 004511 (22 mm round) rather than redirect. | Samir | May 12 |
| Inactive in Sage, still published | 1409 | NP-PN2 | Norden Pneumatic Pulsator, 2-Port, Adjustable | NP-PN2 | The connection sets it to sold out and takes it off Google. Proposed for the page: Keep the page. Link to the Pulsators category; the electronic models are not a direct substitute. | Samir | May 12 |
| Inactive in Sage, still published | 1741 | PD-WIN | Pasturelle Winter Teat Dip Powder, 2 lb | PD-WIN | The connection sets it to sold out and takes it off Google. Proposed for the page: Keep the page if the powder may return next winter. Otherwise redirect to Teat Dips &amp; Balms. | Samir | May 12 |
| Inactive in Sage, still published | 2232 | CR-WHSK | Calder Ridge Stainless Milk Replacer Whisk, 24 in | CR-WHSK | The connection sets it to sold out and takes it off Google. Proposed for the page: Redirect to Calf Care if the page brings no searches. | Samir | May 12 |
| Inactive in Sage, still published | 2292 | 009205 | Brightwater Curved Inflation Brush | 009205 | The connection sets it to sold out and takes it off Google. Proposed for the page: Redirect to the Norden Liner Brush (ID 1240) if the page brings no searches. Sage still shows 3 on hand in Twin Falls: Dennis to confirm the item is meant to be inactive. | Samir | May 12 |
| UPC in Sage fails its check digit | 1215 | NL-2107 | Norden 21-07 Triangular Vented Liners, Set of 4 | NL-2107 | Read the code from the package and correct UDF\_UPC in Sage. It is now 640081105718. Until then Google gets brand and part number only. | Dennis | May 8 |
| UPC in Sage fails its check digit | 1711 | PD-140 | Pasturelle Udder Wash Concentrate, 1 gal | PD-140 | Read the code from the package and correct UDF\_UPC in Sage. It is now 733105122522. Until then Google gets brand and part number only. | Dennis | May 8 |
| UPC in Sage fails its check digit | 1908 | 008104 | Brightwater Milk Filter Socks, 4-7/8 x 33-1/2 in, Box of 100 | 008104 | Read the code from the package and correct UDF\_UPC in Sage. It is now 851234130727. Until then Google gets brand and part number only. | Dennis | May 8 |
| UPC in Sage fails its check digit | 2206 | CR-COL-TB | Calder Ridge Colostrum Storage Bags, 4 qt, 25-Pack | CR-COL-TB | Read the code from the package and correct UDF\_UPC in Sage. It is now 816650141795. Until then Google gets brand and part number only. | Dennis | May 8 |
| UPC in Sage fails its check digit | 2372 | TL-WRP-4 | Trimline Cohesive Hoof Wrap, 4 in, Box of 18 | TL-WRP-4 | Read the code from the package and correct UDF\_UPC in Sage. It is now 692047149175. Until then Google gets brand and part number only. | Dennis | May 8 |
| Sealed case, no barcode held | 1064 | 004510-CS | Brightwater 21 mm Round Rubber Milking Liners, Set of 4 (Case of 6) | 004510 | Raul reads the barcode on the carton, not the one on the units inside, and says whether the maker or we pack the case. If none is on the shelf, ask the maker. Floyd types the code in rcm\_google\_gtin by May 13. | Raul, Floyd | May 8 |
| Sealed case, no barcode held | 1074 | 004511-CS | Brightwater 22 mm Round Rubber Milking Liners, Set of 4 (Case of 6) | 004511 | Raul reads the barcode on the carton, not the one on the units inside, and says whether the maker or we pack the case. If none is on the shelf, ask the maker. Floyd types the code in rcm\_google\_gtin by May 13. | Raul, Floyd | May 8 |
| Sealed case, no barcode held | 1156 | 004530-CS | Brightwater 21 mm Round Silicone Milking Liners, Set of 4 (Case of 6) | 004530 | Raul reads the barcode on the carton, not the one on the units inside, and says whether the maker or we pack the case. If none is on the shelf, ask the maker. Floyd types the code in rcm\_google\_gtin by May 13. | Raul, Floyd | May 8 |
| Sealed case, no barcode held | 1637 | PD-101-CS | Pasturelle 0.5% Iodine Teat Dip, 1 gal (Case of 4) | PD-101 | Raul reads the barcode on the carton, not the one on the units inside, and says whether the maker or we pack the case. If none is on the shelf, ask the maker. Floyd types the code in rcm\_google\_gtin by May 13. | Raul, Floyd | May 8 |
| Sealed case, no barcode held | 1652 | PD-102-CS | Pasturelle 1.0% Iodine Teat Dip, 1 gal (Case of 4) | PD-102 | Raul reads the barcode on the carton, not the one on the units inside, and says whether the maker or we pack the case. If none is on the shelf, ask the maker. Floyd types the code in rcm\_google\_gtin by May 13. | Raul, Floyd | May 8 |
| Sealed case, no barcode held | 1664 | PD-110-CS | Pasturelle Barrier Iodine Teat Dip, 1 gal (Case of 4) | PD-110 | Raul reads the barcode on the carton, not the one on the units inside, and says whether the maker or we pack the case. If none is on the shelf, ask the maker. Floyd types the code in rcm\_google\_gtin by May 13. | Raul, Floyd | May 8 |
| Sealed case, no barcode held | 1701 | PD-130-CS | Pasturelle Lactic Acid Pre and Post Dip, 1 gal (Case of 4) | PD-130 | Raul reads the barcode on the carton, not the one on the units inside, and says whether the maker or we pack the case. If none is on the shelf, ask the maker. Floyd types the code in rcm\_google\_gtin by May 13. | Raul, Floyd | May 8 |
| Sealed case, no barcode held | 1802 | 007301-CS | Brightwater Microfiber Udder Towels, Blue, 16 x 16 in, 24-Pack (Case of 6) | 007301 | Raul reads the barcode on the carton, not the one on the units inside, and says whether the maker or we pack the case. If none is on the shelf, ask the maker. Floyd types the code in rcm\_google\_gtin by May 13. | Raul, Floyd | May 8 |
| Sealed case, no barcode held | 1815 | 007302-CS | Brightwater Microfiber Udder Towels, Green, 16 x 16 in, 24-Pack (Case of 6) | 007302 | Raul reads the barcode on the carton, not the one on the units inside, and says whether the maker or we pack the case. If none is on the shelf, ask the maker. Floyd types the code in rcm\_google\_gtin by May 13. | Raul, Floyd | May 8 |
| Sealed case, no barcode held | 1895 | 008103-CS | Brightwater Milk Filter Socks, 4-7/8 x 24 in, Box of 100 (Case of 10) | 008103 | Raul reads the barcode on the carton, not the one on the units inside, and says whether the maker or we pack the case. If none is on the shelf, ask the maker. Floyd types the code in rcm\_google\_gtin by May 13. | Raul, Floyd | May 8 |
| Sealed case, no barcode held | 1929 | 008110-CS | Brightwater Milk Filter Discs, 6-1/2 in, Box of 100 (Case of 10) | 008110 | Raul reads the barcode on the carton, not the one on the units inside, and says whether the maker or we pack the case. If none is on the shelf, ask the maker. Floyd types the code in rcm\_google\_gtin by May 13. | Raul, Floyd | May 8 |
| Sealed case, no barcode held | 1974 | HW-N6-M-CS | Handwell 6 mil Nitrile Milking Gloves, Blue, Medium, Box of 100 (Case of 10) | HW-N6-M | Raul reads the barcode on the carton, not the one on the units inside, and says whether the maker or we pack the case. If none is on the shelf, ask the maker. Floyd types the code in rcm\_google\_gtin by May 13. | Raul, Floyd | May 8 |
| Sealed case, no barcode held | 2000 | HW-N6-L-CS | Handwell 6 mil Nitrile Milking Gloves, Blue, Large, Box of 100 (Case of 10) | HW-N6-L | Raul reads the barcode on the carton, not the one on the units inside, and says whether the maker or we pack the case. If none is on the shelf, ask the maker. Floyd types the code in rcm\_google\_gtin by May 13. | Raul, Floyd | May 8 |
| Sealed case, no barcode held | 2043 | HW-OB-100-CS | Handwell Shoulder-Length OB Sleeves, 36 in, Box of 100 (Case of 10) | HW-OB-100 | Raul reads the barcode on the carton, not the one on the units inside, and says whether the maker or we pack the case. If none is on the shelf, ask the maker. Floyd types the code in rcm\_google\_gtin by May 13. | Raul, Floyd | May 8 |
| Promotion wrong today | 2206 | CR-COL-TB | Calder Ridge Colostrum Storage Bags, 4 qt, 25-Pack | CR-COL-TB | The website still sells at 49.95. The promotion ended in Sage on March 31, so it should be 58.75. Remove the sale price. | Floyd | April 20 |
| Promotion wrong today | 1655 | PD-110 | Pasturelle Barrier Iodine Teat Dip, 1 gal | PD-110 | Sage promotion 32.90, April 1 to April 30, is not on the website. Enter it, with its end date. | Floyd | April 20 |
| Promotion wrong today | 1992 | HW-N6-L | Handwell 6 mil Nitrile Milking Gloves, Blue, Large, Box of 100 | HW-N6-L | Sage promotion 12.50, April 6 to April 25, is not on the website. Enter it, with its end date, and the regular price of 13.90. | Floyd | April 20 |
| Prices and stock until the connection is live. Use this workbook to find the listings, not for the figures, which are from April 13: 37 listings had a price that differs from Sage (filter "Price changes?" = Yes in "Listings"), and 23 were offered for sale although nothing is free to sell or the … |   |   |   |   |   |   |   |

**Sheet: New drafts**

| Approved in Sage, but not on the website |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| The first run would create these nine as unpublished drafts. Floyd writes each page and publishes it, or sets InternetEnabled to N in Sage if it is not wanted. |   |   |   |   |   |   |   |
| Sage item | Sage description | Price | Quantity | Case pack in Sage | Weight (lbs) | UPC, 12 digits | Note |
| 007341 | LAUNDRY BAG MESH TOWEL 30X40 | 12.25 | 58 | 1 | 0.4 | 851234129087 |   |
| 009211 | SQUEEGEE PARLOR 24IN CURVED | 38.6 | 36 | 1 | 3.9 | 851234145896 |   |
| CR-PAIL-8B | CALF PAIL 8QT FLAT BACK BLU | 6.95 | 35 | 1 | 0.9 | 816650139331 | Blue version of ID 2130 (green). |
| CR-TAG-WHT | TAG EAR LRG BLANK WHT 25CT | 29.4 | 100 | 1 | 0.6 | 816650150817 | White version of ID 2408 (yellow). |
| HW-N8-XL | GLOVE NITRILE 8MIL BLK XL 50 | 15.75 | 81 | 10 | 1.5 | 074219134009 | XL of ID 2029. Case of 10 in Sage; no case draft unless UDF\_WEB\_CASE is set to Y. |
| NL-2205 | LINER NORDEN 22-05 OVAL S/4 | 31.5 | 43 | 1 | 1.6 | 640081106125 |   |
| PT-VIAL | VIAL MILK SAMPLE 2OZ 100CT | 36.9 | 27 | 1 | 2.7 | 733105155329 |   |
| RC-CUP-SD | DIP CUP SIDE DIP 8OZ | 9.2 | 192 | 1 | 0.3 |   |   |
| TL-DSC-7 | HOOF TRIM DISC 4.5IN 7-BLADE | 132 | 1 | 1 | 1.1 | 692047147949 |   |

**Sheet: Google issues**

| The 32 listings Google is refusing, and what clears each one |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| From the Merchant Center list of April 13. The 145 "Missing GTIN" warnings are not refusals; they are counted in "Read me". The hand steps of April 20 (section 11 of the specification) should clear most of them sooner, before the connection is live. |   |   |   |   |   |   |   |
| Website ID | Title | Google's reason | Google holds | Page shows | Sage gives | Which is right | What clears it |
| 2081 | Calder Ridge Calf Bottle with Nipple, 3 qt | Mismatched product availability | out of stock | in stock | in stock | The page | Stock from Sage every 10 minutes, and automatic item updates. |
| 2103 | Calder Ridge Snap-On Calf Nipple, Black | Mismatched product availability | out of stock | in stock | in stock | The page | Stock from Sage every 10 minutes, and automatic item updates. |
| 2244 | Brightwater Long-Handle Bulk Tank Brush, 60 in | Mismatched product availability | out of stock | in stock | out of stock | Google | None on hand in Twin Falls and 3 on back order; the 3 the website counts are in Jerome. The page will say out of stock, as Google does. |
| 2330 | Trimline Hoof Nipper, 14 in | Mismatched product availability | out of stock | in stock | in stock | The page | Stock from Sage every 10 minutes, and automatic item updates. |
| 2358 | Trimline Wood Hoof Blocks, 10-Pack | Mismatched product availability | out of stock | in stock | in stock | The page | Stock from Sage every 10 minutes, and automatic item updates. |
| 2440 | Calder Ridge Hook-and-Loop Leg Bands, Red, 10-Pack | Mismatched product availability | out of stock | in stock | in stock | The page | Stock from Sage every 10 minutes, and automatic item updates. |
| 2528 | Pasturelle Mastitis Test Paddle, 4-Cup | Mismatched product availability | out of stock | in stock | in stock | The page | Stock from Sage every 10 minutes, and automatic item updates. |
| 2075 | Calder Ridge Calf Bottle with Nipple, 2 qt | Mismatched product price | 7.03 | 7.4 | 7.4 | The page | One price run just before the feed, so page and file agree. Automatic item updates cover the hours between. |
| 2091 | Calder Ridge Screw-On Calf Nipple, Red | Mismatched product price | 2.7 | 2.6 | 2.6 | The page | One price run just before the feed, so page and file agree. Automatic item updates cover the hours between. |
| 2106 | Calder Ridge Esophageal Calf Feeder, 2.5 qt, Stainless Probe | Mismatched product price | 37.35 | 38.5 | 38.5 | The page | One price run just before the feed, so page and file agree. Automatic item updates cover the hours between. |
| 2112 | Calder Ridge Esophageal Calf Feeder, 2.5 qt, Plastic Probe | Mismatched product price | 23.51 | 24.75 | 24.75 | The page | One price run just before the feed, so page and file agree. Automatic item updates cover the hours between. |
| 2130 | Calder Ridge Flat-Back Calf Pail, 8 qt, Green | Mismatched product price | 7.23 | 6.95 | 6.95 | The page | One price run just before the feed, so page and file agree. Automatic item updates cover the hours between. |
| 2206 | Calder Ridge Colostrum Storage Bags, 4 qt, 25-Pack | Mismatched product price | 58.75 | 49.95 | 58.75 | Google | The promotion ended March 31 but the website still applies it. The connection ends it; Floyd should end it by hand now. |
| 2261 | Brightwater Pipeline Brush, 2 in, Nylon | Mismatched product price | 13.1 | 13.65 | 13.65 | The page | One price run just before the feed, so page and file agree. Automatic item updates cover the hours between. |
| 2312 | Trimline Hoof Knife, Right Hand | Mismatched product price | 19.21 | 19.8 | 19.8 | The page | One price run just before the feed, so page and file agree. Automatic item updates cover the hours between. |
| 2372 | Trimline Cohesive Hoof Wrap, 4 in, Box of 18 | Mismatched product price | 28.71 | 29.6 | 29.6 | The page | One price run just before the feed, so page and file agree. Automatic item updates cover the hours between. |
| 2395 | Trimline Footbath Mat, 36 x 72 in | Mismatched product price | 153.26 | 158 | 158 | The page | One price run just before the feed, so page and file agree. Automatic item updates cover the hours between. |
| 2413 | Calder Ridge Numbered Calf Ear Tags, 1-25 | Mismatched product price | 31.44 | 32.75 | 32.75 | The page | One price run just before the feed, so page and file agree. Automatic item updates cover the hours between. |
| 2452 | Calder Ridge Hook-and-Loop Leg Bands, Green, 10-Pack | Mismatched product price | 12.1 | 12.6 | 12.6 | The page | One price run just before the feed, so page and file agree. Automatic item updates cover the hours between. |
| 2470 | Calder Ridge Tail Paint Sticks, Orange, Box of 12 | Mismatched product price | 25.9 | 24.9 | 24.9 | The page | One price run just before the feed, so page and file agree. Automatic item updates cover the hours between. |
| 2474 | Calder Ridge Tail Paint Sticks, Green, Box of 12 | Mismatched product price | 23.9 | 24.9 | 24.9 | The page | One price run just before the feed, so page and file agree. Automatic item updates cover the hours between. |
| 2740 | Norden Parlor Control Panel, 8-Stall | Missing product price |   |   | no price |   | Left out of the feed. Sold by quotation; Google requires a price. Stays on the website. |
| 2744 | Refurbished 600 gal Bulk Milk Tank | Missing product price |   |   | no price |   | Left out of the feed. Sold by quotation; Google requires a price. Stays on the website. |
| 2754 | Norden Automatic Take-Off Retrofit, per Stall | Missing product price |   |   | no price |   | Left out of the feed. Sold by quotation; Google requires a price. Stays on the website. |
| 2575 | Cascade Clean Chlorinated Alkaline Pipeline Cleaner, 5 gal | Missing shipping information |   |   | pickup only |   | Left out of the feed. Corrosive or oxidizing: pickup or route truck only, not to be advertised. Stays on the website. |
| 2582 | Cascade Clean Chlorinated Alkaline Pipeline Cleaner, 15 gal | Missing shipping information |   |   | pickup only |   | Left out of the feed. Corrosive or oxidizing: pickup or route truck only, not to be advertised. Stays on the website. |
| 2590 | Cascade Clean Acid Rinse, 5 gal | Missing shipping information |   |   | pickup only |   | Left out of the feed. Corrosive or oxidizing: pickup or route truck only, not to be advertised. Stays on the website. |
| 2597 | Cascade Clean Acid Rinse, 15 gal | Missing shipping information |   |   | pickup only |   | Left out of the feed. Corrosive or oxidizing: pickup or route truck only, not to be advertised. Stays on the website. |
| 2605 | Cascade Clean 12.5% Chlorine Sanitizer, 5 gal | Missing shipping information |   |   | pickup only |   | Left out of the feed. Corrosive or oxidizing: pickup or route truck only, not to be advertised. Stays on the website. |
| 2616 | Cascade Clean Peracetic Acid Sanitizer, 5 gal | Missing shipping information |   |   | pickup only |   | Left out of the feed. Corrosive or oxidizing: pickup or route truck only, not to be advertised. Stays on the website. |
| 2625 | Cascade Clean Milkstone Remover, 1 gal | Missing shipping information |   |   | pickup only |   | Left out of the feed. Corrosive or oxidizing: pickup or route truck only, not to be advertised. Stays on the website. |
| 2629 | Cascade Clean Chlorinated Alkaline Powder, 50 lb | Missing shipping information |   |   | pickup only |   | Left out of the feed. Corrosive or oxidizing: pickup or route truck only, not to be advertised. Stays on the website. |

**Sheet: Sage items**

| Sage CI\_Item extract, April 13, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| As received from Dennis. The last two columns are worked out here: the UPC padded to 12 digits, and whether its check digit is right. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ItemCode | ItemCodeDesc | ItemType | ProductLine | InactiveItem | InternetEnabled | StandardUnitOfMeasure | SalesUnitOfMeasure | SalesUMConvFctr | StandardUnitPrice | SaleMethod | SalesPromotionPrice | SaleStartingDate | SaleEndingDate | ShipWeight | DefaultWarehouseCode |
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

… (135 more rows and more columns in the original file)

**Sheet: Sage stock**

| Sage IM\_ItemWarehouse extract, April 13, 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| As received from Dennis, all warehouses. The last column is a lookup key. The connection reads warehouse 000 only. |   |   |   |   |   |   |   |   |
| ItemCode | WarehouseCode | QuantityOnHand | QuantityOnSalesOrder | QuantityOnBackOrder | QuantityOnPurchaseOrder | ReorderPointQty | BinLocation | Key (item \| warehouse) |
| 004510 | 000 | 99 | 6 | 0 | 36 | 4 | E08-5 | 004510\|000 |
| 004510 | 001 | 3 | 0 | 0 | 0 | 2 | J5-2 | 004510\|001 |
| 004511 | 000 | 119 | 0 | 0 | 0 | 4 | F13-1 | 004511\|000 |
| 004512 | 000 | 122 | 2 | 0 | 0 | 10 | E08-5 | 004512\|000 |
| 004512 | 001 | 9 | 0 | 0 | 0 | 2 | J1-4 | 004512\|001 |
| 004518 | 000 | 104 | 10 | 0 | 0 | 12 | C08-2 | 004518\|000 |
| 004518 | 101 | 6 | 0 | 0 | 0 | 0 |   | 004518\|101 |
| 004518 | 102 | 5 | 0 | 0 | 0 | 0 |   | 004518\|102 |
| 004519 | 000 | 0 | 0 | 0 | 0 | 10 | D08-2 | 004519\|000 |
| 004519 | 101 | 5 | 0 | 0 | 0 | 0 |   | 004519\|101 |
| 004519 | 102 | 1 | 0 | 0 | 0 | 0 |   | 004519\|102 |
| 004524 | 000 | 110 | 12 | 0 | 0 | 10 | E14-4 | 004524\|000 |
| 004530 | 000 | 9 | 6 | 0 | 0 | 4 | C11-2 | 004530\|000 |
| 004530 | 001 | 13 | 0 | 0 | 0 | 2 | J1-1 | 004530\|001 |
| 004530 | 101 | 8 | 0 | 0 | 0 | 0 |   | 004530\|101 |
| 004530 | 102 | 9 | 0 | 0 | 0 | 0 |   | 004530\|102 |
| 004531 | 000 | 41 | 10 | 0 | 36 | 12 | D13-5 | 004531\|000 |
| 004531 | 001 | 13 | 0 | 0 | 0 | 2 | J5-1 | 004531\|001 |
| 004540 | 000 | 98 | 4 | 0 | 12 | 4 | F02-3 | 004540\|000 |
| 004540 | 001 | 4 | 0 | 0 | 0 | 2 | J6-4 | 004540\|001 |
| 004541 | 000 | 3 | 0 | 0 | 12 | 6 | C11-5 | 004541\|000 |
| 004541 | 001 | 9 | 0 | 0 | 0 | 2 | J1-1 | 004541\|001 |
| 005110 | 000 | 6 | 0 | 0 | 36 | 6 | B03-2 | 005110\|000 |
| 005110 | 001 | 5 | 1 | 0 | 0 | 2 | J5-3 | 005110\|001 |
| 005110-FT | 000 | 101 | 0 | 0 | 0 | 6 | C03-1 | 005110-FT\|000 |
| 005111 | 000 | 1 | 0 | 0 | 24 | 10 | D11-1 | 005111\|000 |
| 005111 | 001 | 2 | 0 | 0 | 0 | 2 | J1-4 | 005111\|001 |
| 005112 | 000 | 16 | 2 | 0 | 0 | 12 | A04-5 | 005112\|000 |
| 005112 | 001 | 13 | 1 | 0 | 0 | 2 | J5-1 | 005112\|001 |
| 005120 | 000 | 0 | 2 | 0 | 36 | 12 | E06-4 | 005120\|000 |
| 005120 | 001 | 10 | 0 | 0 | 0 | 2 | J2-1 | 005120\|001 |
| 005130 | 000 | 21 | 3 | 0 | 0 | 4 | A09-1 | 005130\|000 |
| 005130 | 001 | 8 | 0 | 0 | 0 | 2 | J1-3 | 005130\|001 |
| 005131 | 000 | 33 | 0 | 0 | 24 | 4 | F01-2 | 005131\|000 |
| 005140 | 000 | 17 | 0 | 0 | 0 | 4 | C09-2 | 005140\|000 |
| 005140 | 001 | 13 | 0 | 0 | 0 | 2 | J4-3 | 005140\|001 |
| 005140-FT | 000 | 98 | 6 | 0 | 36 | 6 | A11-1 | 005140-FT\|000 |
| 006201 | 000 | 106 | 0 | 0 | 36 | 6 | C13-5 | 006201\|000 |
| 006201 | 101 | 8 | 0 | 0 | 0 | 0 |   | 006201\|101 |
| 006201 | 102 | 1 | 0 | 0 | 0 | 0 |   | 006201\|102 |
| 006202 | 000 | 125 | 0 | 0 | 0 | 4 | C08-3 | 006202\|000 |
| 006202 | 102 | 5 | 0 | 0 | 0 | 0 |   | 006202\|102 |
| 006203 | 000 | 164 | 0 | 0 | 24 | 12 | F08-2 | 006203\|000 |
| 006203 | 101 | 1 | 0 | 0 | 0 | 0 |   | 006203\|101 |
| 006203 | 102 | 2 | 0 | 0 | 0 | 0 |   | 006203\|102 |
| 006210 | 000 | 98 | 8 | 0 | 36 | 12 | A10-3 | 006210\|000 |
| 006211 | 000 | 60 | 1 | 0 | 24 | 12 | C01-2 | 006211\|000 |
| 006220 | 000 | 52 | 4 | 0 | 12 | 6 | C02-5 | 006220\|000 |
| 006230 | 000 | 2 | 0 | 0 | 0 | 4 | A14-4 | 006230\|000 |
| 006230 | 001 | 13 | 0 | 0 | 0 | 2 | J4-3 | 006230\|001 |
| 006231 | 000 | 59 | 4 | 0 | 24 | 6 | A06-5 | 006231\|000 |
| 006290 | 000 | 75 | 1 | 0 | 36 | 6 | A09-1 | 006290\|000 |
| 006291 | 000 | 97 | 3 | 0 | 36 | 10 | A04-3 | 006291\|000 |
| 006291 | 001 | 5 | 0 | 0 | 0 | 2 | J3-2 | 006291\|001 |
| 006291 | 101 | 7 | 0 | 0 | 0 | 0 |   | 006291\|101 |
| 006291 | 102 | 8 | 0 | 0 | 0 | 0 |   | 006291\|102 |
| 006295 | 000 | 78 | 1 | 0 | 0 | 6 | D02-5 | 006295\|000 |

… (259 more rows in the original file)

## Web\_Sage\_Interface\_Specification.docx

[Open the file](output/Web_Sage_Interface_Specification.docx) · Word document, 153 KB

**Connecting Sage 100 to the website, and the website to Google Merchant Center**

Rock Creek Milker Supply, Inc. \| April 17, 2026 \| For approval by Theresa Richardson  
Prepared by Samir Ortiz, Search Marketing, from the meeting of April 9, 2026. Goes with the workbook Web_Sage_Field_Map_and_Listings.xlsx.

#### 1. Decision

**I recommend the custom script by Chidi Clark.** It is the only one of the three methods that meets every requirement from April 9 within both cost limits.

|                                  | **Cost** | **Limit** | **Room left** |
|----------------------------------|----------|-----------|---------------|
| First twelve months from go-live | \$7,200  | \$9,000   | \$1,800       |
| Each year after that             | \$2,280  | \$3,600   | \$1,320       |

- **What it does.** A small program on the Sage server reads prices and stock from Sage, works out what each web listing should show, and sends only the differences to the website. Stock is refreshed every 10 minutes in business hours. Prices go over once a night, just before Google collects our product file, so that the page and Google agree.

- **What it corrects.** In Monday's extracts, 37 of our 166 listings show a price that differs from Sage, and 23 are offered for sale although the item is inactive or Twin Falls has nothing free to sell (for two case listings, less than a full case).

- **The 32 refused listings.** 21 are refused because Google and the page disagree. The other 11 (8 cleaners we may not ship, 3 items sold by quotation) should never have been sent, and are taken out of the Google file. They stay on the website. The hand steps of April 20 (section 11) should clear most of the 32 before the connection is live. The new timetable and one Google setting then keep the disagreements from coming back.

- **When.** First load on Thursday, May 14, and live by Monday, May 18, if Chidi and Sanjay have their orders by Monday, April 20, and Sanjay does his four hours of work by Friday, May 1.

Your signature on the last page approves the method, the cost and the rules below.

#### 2. The methods compared

Northgate quoted two plans, so there are four columns. "Not stated" means the quotation is silent.

| **Requirement**                                                     | **Northgate LedgerLink Standard**                                        | **Northgate LedgerLink Professional** | **Visual Integrator export (Sanjay Hunter)**                                                                          | **Custom script (Chidi Clark)** |
|---------------------------------------------------------------------|--------------------------------------------------------------------------|---------------------------------------|-----------------------------------------------------------------------------------------------------------------------|---------------------------------|
| Stock no more than 30 minutes old, 7 AM to 6 PM, Monday to Saturday | Yes, every 15 minutes                                                    | Yes, every 15 minutes                 | No. Each run needs a free seat; all 14 are in use from 8:00 to 5:30                                                   | Yes, every 10 minutes           |
| No Sage user seat in working hours                                  | Yes                                                                      | Yes                                   | No. One seat for about 5 minutes a run                                                                                | Yes                             |
| Prices right by 6:00 AM, on the page as well as in the database     | Yes, hourly                                                              | Yes, hourly                           | Possible with a run soon after 5:30 PM. The import does not clear the page cache, so pages are right by about 4:00 AM | Yes                             |
| Case listings: two listings on one Sage item, at 5 percent off      | No. One listing per item and no price formulas; we have 14 case listings | Yes                                   | Yes                                                                                                                   | Yes                             |
| Sage custom fields (we need at least 4)                             | No. Up to 3                                                              | Yes, up to 25                         | Yes                                                                                                                   | Yes                             |
| New item arrives as a draft                                         | Not stated                                                               | Not stated                            | Not stated                                                                                                            | Yes                             |
| Failure emails                                                      | Yes                                                                      | Yes                                   | Not stated                                                                                                            | Yes                             |
| Nothing inbound, nothing written to Sage                            | Yes                                                                      | Yes                                   | Yes                                                                                                                   | Yes                             |
| Web orders into Sage later                                          | Yes, included                                                            | Yes, included                         | Yes, separate estimate                                                                                                | Yes, separate estimate          |
| First twelve months, limit \$9,000                                  | \$6,803                                                                  | No. \$9,323                           | \$3,649                                                                                                               | \$7,200                         |
| Each later year, limit \$3,600                                      | \$3,348                                                                  | No. \$5,868                           | \$1,039                                                                                                               | \$2,280                         |
| Ready by May 18                                                     | Yes, if ordered now                                                      | Yes, if ordered now                   | Yes                                                                                                                   | Yes                             |
| **Result**                                                          | Fails on cases and fields                                                | Fails on both cost limits             | Fails on stock and seats                                                                                              | **Meets all**                   |

##### How the costs are made up

|                                              | **Northgate Standard** | **Northgate Professional** | **Visual Integrator**       | **Custom script**    |
|----------------------------------------------|------------------------|----------------------------|-----------------------------|----------------------|
| Build or onboarding                          | \$2,900                | \$2,900                    | \$2,590 + \$760             | \$4,180              |
| Sanjay's time at \$185                       | 3 h, \$555             | 3 h, \$555                 | in the build                | 4 h, \$740           |
| Subscription, license or support, first year | 12 x \$279 = \$3,348   | 12 x \$489 = \$5,868       | \$299                       | 12 x \$190 = \$2,280 |
| **First twelve months**                      | **\$6,803**            | **\$9,323**                | **\$3,649**                 | **\$7,200**          |
| **Each later year**                          | **\$3,348**            | **\$5,868**                | \$740 + \$299 = **\$1,039** | **\$2,280**          |

Visual Integrator is much the cheapest. It could carry nightly prices, but not stock during the day, which is where customers have been let down. Northgate Professional would do the work, but even if the first-year excess of \$323 were negotiated away, it would still cost \$2,268 a year more than the limit.

**The risk in the script** is that we depend on one developer. The code and setup notes are therefore kept in a repository that belongs to Rock Creek (Chidi's estimate provides for this), and anyone who knows Python and WooCommerce can take it over.

#### 3. How the connection works

(picture)

- The script runs on RCM-SAGE01 from Windows Task Scheduler, in Python 3.12, under its own service account.

- It reads Sage through the ODBC driver. It has no means of writing to Sage.

- It reads and writes the website only through the WooCommerce REST API. It must never write to the website database directly or use the CSV importer, because neither clears the page cache.

- It sets price, stock and the product codes and flags that Google needs. It never changes a title, description, photo, category, SEO field or web address on an existing listing.

**Order entry is not part of this specification.** Web orders are keyed by hand this year. The method allows for automatic orders in 2027: an import on the Sage side, such as a Visual Integrator job, can be added without changing what is built now, and the listing links in section 4 already give the Sage item for every order line. It would be quoted separately, and would need a Sage seat while it runs.

#### 4. Linking each listing to its Sage item

The website SKU cannot be used as the link: 32 listings carry a SKU that is not the Sage item code. The link is held on the listing itself, in three custom fields that Floyd can see and edit on the product screen:

| **Custom field** | **Holds**                                                                                | **Set by**                                                                                                                                          |
|------------------|------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|
| rcm_sage_item    | The Sage item code as text, with its leading zeros, or WEB-ONLY                          | Chidi, once, from the "Listings" sheet, matched on website ID. Floyd after that. The script on new drafts.                                          |
| rcm_sell_as      | UNIT or CASE                                                                             | As above                                                                                                                                            |
| rcm_case_pack    | Case listings only: the number of single units that the title and photo were written for | Chidi, once, from column U of "Listings". After that only Floyd changes it. The script fills it in on a new case draft and otherwise only reads it. |

- **163 of the 166 listings have a Sage item.** 161 are linked, because two are duplicates that Floyd retires (next point). Three are not in Sage (gift certificate, maintenance school, starter bundle); they hold WEB-ONLY, and the script leaves them alone.

- **Two items have two listings each:** 1042 and 2330 (hoof nipper), 1053 and 1172 (goat inflations). Floyd retires one of each pair before the first load; 1042 and 1053 are proposed. rcm_sage_item is left empty on the two he retires, and Chidi does not load it there.

- **Only published listings count as duplicates.** If two published listings hold the same item and the same rcm_sell_as, both get the same price and stock. The script names them in its morning notice and leaves their barcode and Google fields alone.

- **An unpublished listing never makes a published one a duplicate,** even if it still holds the same link. The published one is filled in completely and the unpublished one is sent nothing. The unpublished one does count as holding the item when the script looks for new items (5.4), so that no second draft is made.

- A published listing with an empty rcm_sage_item is not touched, and is named in the morning notice.

#### 5. Rules

##### 5.1 What kind of listing it is

Test in this order and stop at the first that applies.

|     | **Test in Sage**                                                                                          | **On the website**                                                                                                            | **On Google**                            |
|-----|-----------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------|------------------------------------------|
| 1   | Inactive (InactiveItem = Y), or no longer approved (InternetEnabled not Y), or the item code is not found | Page stays up. Quantity 0, out of stock, cannot be bought. Price still kept correct.                                          | Left out                                 |
| 2   | Quotation: StandardUnitPrice = 0                                                                          | Page stays up. Price field **emptied, never set to 0**, which would make the item free. No quantity. Cannot be bought online. | Left out                                 |
| 3   | Drop-ship: UDF_DROPSHIP = Y                                                                               | Price shown. Always in stock, no quantity.                                                                                    | In stock, handling 7 to 10 business days |
| 4   | Pickup only: UDF_HAZMAT = Y                                                                               | Price and quantity as for a stocked item. Sold for pickup, as now.                                                            | Left out                                 |
| 5   | Stocked: everything else                                                                                  | Price and quantity by the rules below.                                                                                        | Sent                                     |

Samir decides what becomes of an inactive item's page. The script only stops the sale. Five listings are in this state today; what is proposed for each is in the "To do" sheet.

##### 5.2 Price

- **Single:** StandardUnitPrice. The price level table IM_PriceCode is never read.

- **Case:** StandardUnitPrice x SalesUMConvFctr x 0.95, rounded to the cent, with half a cent rounded up. Use Python's Decimal with ROUND_HALF_UP. Example: 11.35 x 10 x 0.95 = 107.825, which is \$107.83.

- **Promotion:** single listings only, when SaleMethod = P and today is on or between the start and end dates. The regular price stays in place and the promotion goes in the sale price, with both dates. At any other time the sale price and dates are emptied, so that an old promotion cannot linger. The case keeps its regular price.

- If a promotion price is zero, or is not below the regular price, it is not sent and is named in the morning notice.

##### 5.3 Stock

[TABLE]

**Example, barrier dip PD-110 on Monday:** 50 on hand, 4 on sales orders, none on back order, 2 held back. Free = 44 jugs, so the single listing shows 44 and the case of 4 shows 11.

**Unkeyed web orders must be taken off.** When an order is paid, the website lowers its own count, but Sage does not know of the order until Floyd keys it at 10:00 AM or 3:00 PM. Without this step the next run would put the goods back on sale. The rule needs two things:

- Floyd enters the order in Sage first and sets it to Keyed straight afterwards, as he does now. The goods may be counted twice for a minute or two, which is the safe side.

- The script reads the website orders **before** it reads Sage, and reads them again just before it sends. An order for a case counts as the number of single units in it (rcm_case_pack). If a new status is ever added for paid orders not yet in Sage, it goes in the script's settings.

Back orders are always set to "no". The website settings must leave out-of-stock products visible and keep the out-of-stock threshold at 0.

##### 5.4 New items

When an item is approved in Sage (InternetEnabled = Y, active, item type 1) and no listing holds it, the script creates an unpublished draft with the price, stock, codes and shipping class filled in and the Sage description as a placeholder name, and emails Floyd. He writes the page and publishes it. The first run will create nine; they are in the "New drafts" sheet.

**The one new Sage field:** UDF_WEB_CASE on CI_Item, one character, Y or N, default N. Y means "also sell by the case on the website" and makes the script create a case draft. It is needed because 31 approved items have a case pack in Sage but only 14 are sold by the case. Sanjay adds the field; Floyd sets Y on those 14.

**If the case pack changes in Sage** after a case listing is live, its title and photo describe the wrong quantity, so the sale must stop until Floyd has corrected them:

- In every stock run and price run the script compares rcm_case_pack with SalesUMConvFctr. While they differ, or the pack in Sage is 1, the case listing is held at quantity 0, out of stock. The single listing is not affected. The script emails Floyd once and notes that it is holding the listing.

- Floyd corrects the title and photo, then types the new pack in rcm_case_pack. The next run finds the two equal and puts the listing back on sale. It sends the new case price together with the quantity, so that the new pack is never sold at the old price.

- If the item is no longer sold by the case, Floyd unpublishes the listing.

#### 6. From the website to Google

The Cart Feed Composer plugin still makes the file and Google still fetches it. The product ID remains the Google id, because the ad history is held against it. Four settings change, and seven attributes are added. Automatic item updates and the products left out are set by April 20; the times and attributes are changed on May 14, just before the first price run (section 11). The full table is in the workbook.

| **Setting**                                  | **Now**                    | **Change to**                                                                                                                   |
|----------------------------------------------|----------------------------|---------------------------------------------------------------------------------------------------------------------------------|
| Feed built                                   | 2:00 AM                    | 3:30 AM daily, after the price run                                                                                              |
| Merchant Center fetch                        | 3:00 AM                    | 4:00 AM Mountain, daily                                                                                                         |
| Automatic item updates (price, availability) | Off                        | On. Google fetches the file once a day while our stock changes all day; with this on, it corrects itself from the product page. |
| Products left out                            | Gift Certificates & Events | Also any product with rcm_google_show = no                                                                                      |

| **Added attribute**                  | **Filled from**                                  | **Rule**                                                                                                                                                                                                     |
|--------------------------------------|--------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| gtin                                 | rcm_google_gtin                                  | Single listings: UPC padded on the left to 12 digits and sent only if its check digit is right. 104 single listings qualify; 5 items have a wrong code in Sage and are in "To do". Case listings: see below. |
| multipack                            | rcm_google_multipack                             | Empty on every listing, unless we pack a case ourselves: see below.                                                                                                                                          |
| mpn                                  | rcm_google_mpn                                   | Single listings: manufacturer part number. Case listings: see below.                                                                                                                                         |
| identifier_exists                    | rcm_google_identifier_exists                     | "no" only for our own label, which has no UPC and no part number (7 items).                                                                                                                                  |
| sale_price_effective_date            | rcm_google_sale_dates                            | Start and end of the promotion, with the Mountain Time offset.                                                                                                                                               |
| min_handling_time, max_handling_time | rcm_google_min_handling, rcm_google_max_handling | 7 and 10 for drop-ship items; otherwise empty.                                                                                                                                                               |

**Case listings go to Google without the single unit's codes.** The UPC and part number in Sage identify one unit, and our pages describe all 14 cases as sealed cases. Google does not accept the multipack attribute for a pack made up by the manufacturer. So on a case listing the script neither fills nor clears rcm_google_gtin, rcm_google_mpn and rcm_google_multipack. They start empty, and change only by hand:

- Raul reads the 14 cartons ("To do"). Where a carton has its own barcode, Floyd types it in rcm_google_gtin.

- If we pack a case ourselves, and only then, Floyd types the single unit's UPC there and the number of units in rcm_google_multipack.

- Until a code is found the case keeps its present "Missing GTIN" warning, which is not a refusal.

**On the website itself,** the UPC goes in the WooCommerce GTIN field of the single listing only. The code belongs to one unit, and WooCommerce refuses the same code on two products. The theme then puts it in the page markup.

##### What becomes of the 32 refusals

| **Google's reason**   | **Listings** | **Cause**                                                                                                                                           | **What clears it**                                                                                                                                    |
|-----------------------|--------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|
| Price mismatch        | 14           | Prices typed on Tuesday morning, after Google's 3:00 AM fetch. One (colostrum bags) is a promotion that ended March 31 but is still on the website. | By hand from April 20: corrected prices, with the feed rebuilt and fetched the same day. Then: price run just before the feed; automatic item updates |
| Availability mismatch | 7            | The same gap. For one (bulk tank brush) Google is right and we are wrong: our only 3 are in Jerome.                                                 | By hand from April 20: Twin Falls stock, with the feed rebuilt and fetched the same day. Then: stock every 10 minutes; automatic item updates         |
| Missing shipping      | 8            | Corrosive and oxidizing cleaners, which cannot be shipped                                                                                           | Left out of the feed, from April 20                                                                                                                   |
| Missing price         | 3            | Sold by quotation                                                                                                                                   | Left out of the feed, from April 20                                                                                                                   |

#### 7. When it runs

All times are Mountain Time. Sage files are locked from 11:00 PM to 12:30 AM every night and from 12:30 to 2:00 AM on Sunday. The script must not try to read Sage in those hours.

| **Run**         | **When**                                                                                                                      | **What it does**                                                                                                                                                                               |
|-----------------|-------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Stock run       | Every 10 minutes, 6:40 AM to 6:00 PM, Monday to Saturday. Hourly, 7:00 to 10:00 PM those days and 7:00 AM to 10:00 PM Sunday. | Quantities and stock status; items made inactive, unapproved or quotation; cases held or put back on sale after a pack change, with their price (5.4); new drafts. **No other price changes.** |
| Date change run | 12:05 AM daily                                                                                                                | Starts promotions that begin today and ends those that ended yesterday, from the values read at the last run. Does not read Sage, which is locked.                                             |
| Price run       | 3:05 AM daily. If it fails, again at 3:15 and 3:25, then every 10 minutes until 5:55.                                         | All prices, promotions, stock, codes and Google fields                                                                                                                                         |
| Feed built      | 3:30 AM daily                                                                                                                 | Plugin writes the file                                                                                                                                                                         |
| Google fetch    | 4:00 AM daily                                                                                                                 | Two hours to spare before 6:00 AM                                                                                                                                                              |
| Morning notice  | 6:15 AM daily, only if there is something to do                                                                               | Email to Floyd: see section 9                                                                                                                                                                  |

- **Why prices wait for the night.** If a price changed on the page at 10:00 AM, Google would hold the old one until the next fetch and might refuse the listing again. Jorge's rule (entered by 5:00 PM, right by 6:00 AM) allows the wait. There are two exceptions: a price set to zero takes the item off sale at the next stock run, and a case put back on sale after a pack change gets its new price at once.

- **Why every 10 minutes.** A run takes under 2 minutes. One failed run still leaves the stock less than 30 minutes old.

- **Why 3:05 AM.** It clears the Sunday maintenance, and it avoids the hour that does not exist when the clocks go forward.

- **If the price run succeeds only after 3:25 AM,** the email asks Floyd to rebuild the feed and press "fetch now" in Merchant Center.

#### 8. Building it

##### 8.1 Sage side (Sanjay Hunter)

- Read-only ODBC login on DSN SOTAMAS90 for the service account, limited if possible to CI_Item and IM_ItemWarehouse. It must not include IM_PriceCode.

- Field UDF_WEB_CASE on CI_Item, added one evening between 6:00 and 10:30 PM with everyone out of Sage.

The script reads only this:

[TABLE]

Item codes, UPCs and weights are text. Do not let any step turn 004510 into 4510. A price that cannot be read is an error, not a zero.

##### 8.2 Website side (Chidi Clark)

Each run, in this order:

1.  Take the run lock. If another run holds it, stop. A lock older than 15 minutes is cleared.

2.  Read all products from the website, in **every status** (section 4 says how unpublished ones are treated), and the orders in status Processing (GET products, GET orders?status=processing, 100 to a page).

3.  Read the two Sage tables. Check them (section 9).

4.  Work out what each linked listing should hold.

5.  Compare with the **live website values**, not only with the values last sent, so that a hand change to a price or a quantity is put right. If nothing differs, send nothing: each save clears the page from the cache.

6.  Read the Processing orders again, allow for any new ones, and send the differences with POST products/batch, up to 100 at a time.

7.  Check the answer for **each product** in the batch. WooCommerce can accept the batch and still refuse one product in it. Try a refused or timed-out product three times.

8.  Save what was read and sent, write the log, send the heartbeat, release the lock.

What is sent for PD-110 (ID 1655, single) in a price run, using Monday's figures, and the two special cases:

[TABLE]

When there is no sale, send the sale price and both dates as empty strings. Every field is listed with its rule in the "Map Sage to website" sheet.

##### Settings and passwords

Keep these in one settings file, not in the code: warehouse (000), units held back (2), case discount (5 percent), order statuses to take off (processing), run limits and email addresses. Keep the ODBC password and the REST key in Windows Credential Manager under the service account. The REST key needs read and write; the script does not store customer names or addresses.

Two modes are needed for testing: **report only**, which lists what would change and sends nothing, and **from file**, which reads Monday's extracts with a chosen date in place of live Sage. Those extracts have no UDF_WEB_CASE column; from file, treat it as N.

#### 9. Failures and alerts

The rule in every failure is to **change nothing**. The website keeps its last good values, and the next run starts afresh.

| **What happens**                                                                                                                                                                                              | **What the script does**                                                                                                                                | **Who is emailed**                                                                                 |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------|
| Sage cannot be read, or returns fewer than 90 percent of the items it did last time                                                                                                                           | Stops before sending anything                                                                                                                           | Dennis, after two failed runs in a row (20 minutes), and at once if the price run fails at 3:25 AM |
| Website does not answer, refuses the key, or refuses a product after three tries                                                                                                                              | Skips it and goes on; tries again next run                                                                                                              | Floyd, after two failed runs in a row                                                              |
| A run would put more than 20 listings out of stock at once                                                                                                                                                    | Holds the whole run and sends nothing except the heartbeat, until Floyd or Dennis releases it: see below. The limit is switched off for the first load. | Dennis and Floyd, at once and then every hour in stock hours, with the list of listings            |
| No heartbeat for 25 minutes in stock hours, or none by 3:40 AM                                                                                                                                                | Nothing: the script, the server or the office line is down. **A check on the web host** (its 5-minute WP-Cron) sends this one.                          | Dennis and Floyd                                                                                   |
| Things for a person to look at: published duplicates, listings with no link, UPCs with a wrong check digit, bad promotions, new drafts, cases held after a pack change, price changes of more than 25 percent | Carries on                                                                                                                                              | Floyd, in the 6:15 AM notice                                                                       |

One email when a fault starts and one when it clears, not one per run; only a held run is repeated, hourly. The office firewall passes only HTTPS and SFTP, so the script cannot send ordinary SMTP mail; it must use our email provider's HTTPS sending service, which Dennis is to set up. Logs are kept for 90 days.

**To release a held run,** Dennis or Floyd first checks the emailed list against Sage. If it is right, he starts the task "RCM Release held run" in Task Scheduler on RCM-SAGE01. That runs the held stock run or price run at once, without the limit, for that one time. Dennis gives Floyd the right to start this task. Until then every later run makes the same check and waits as well, so the website's stock grows old and the release should not be left. If the list is wrong, the fault is put right in Sage, and the next run finds no more than 20 and goes ahead by itself.

**To stop the connection,** disable its tasks in Task Scheduler. Prices and stock stay as last sent, and Floyd can type them again, rebuilding the feed and pressing "fetch now" each time. Chidi takes a full product export before the first load, so that it can be reversed.

#### 10. Acceptance tests

Tests 1 to 16 are run on the staging site with Monday's extracts and the date April 13 unless another is given. The connection is accepted when all 20 have passed.

[TABLE]

#### 11. Work plan

| **By**                       | **Who**            | **What**                                                                                                                                                                                                                                                                                                                                                                                                                                           |
|------------------------------|--------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Fri, April 17                | Theresa            | Sign this specification                                                                                                                                                                                                                                                                                                                                                                                                                            |
| Mon, April 20                | Glenda             | Orders to Chidi (\$4,180 and \$190 a month) and Sanjay (\$740)                                                                                                                                                                                                                                                                                                                                                                                     |
| Mon, April 20                | Samir              | **Do now, without waiting for the script:** turn on automatic item updates. Leave out of the feed the pickup-only class and any product with rcm_google_show = no, and type that value by hand on the 3 quotation items.                                                                                                                                                                                                                           |
| Mon, April 20                | Floyd              | **Do now, without waiting for the script:** end the colostrum bag sale. Enter the two missing promotions with their end dates. Correct the listings marked in the workbook, with figures from a fresh Sage report and not the workbook's, which are from April 13: prices from Sage, and stock for warehouse 000 only, on hand less sales orders, back orders and the 2 held back. Then rebuild the feed and press "fetch now" in Merchant Center. |

… (the rest is in the original file)
