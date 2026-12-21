# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## website\_sage\_field\_map\_and\_products.xlsx

[Open the file](output/website_sage_field_map_and_products.xlsx) · Excel workbook, 76 KB

**Sheet: Read first**

| Website and Sage connection: field map and product lines |   |   |
|---|---|---|
| Goes with the interface specification of April 17, 2026. Figures are from the Sage and website extracts taken after closing on Monday, April 13, 2026. |   |   |
| Settings used by the formulas on Products |   |   |
| Run date used for promotions | 2026-04-13 | Change it to see which promotions would load on another day. |
| Case discount | 0.05 | Jorge, April 9 meeting. Applies to case listings only. |
| Standard units kept back for the counter | 2 | Raul, April 9 meeting. Taken once per Sage item, before cases are counted. |
| Sheets |   |   |
| Products |   | All 166 listings. The Sage item each belongs to, and the price, quantity and Google values the connection would load. Columns A, E and H are also the starting table Chidi loads as the listing map. |
| Marked for action |   | What someone has to look at: duplicates, listings not in Sage, inactive items, UPC errors, missing pages, promotions. Floyd’s lines come first. |
| Field map |   | Every field that is written, where it comes from, the rule, and when. Also the fields that are never written. |
| Google refusals |   | The 32 listings Google is refusing, with the cause and what clears each one. |
| Counts (live from Products) |   |   |
| Listings on the website | 166 | All published. |
| Matched to a Sage item | 163 | 32 of these have an SKU that is not the Sage item code. The map goes by product ID, so no SKU has to be changed. |
| Not in Sage, left alone | 3 | Gift certificate, May school, starter bundle. |
| Listings whose selling price would change | 37 | 20 are the Brightwater increase entered April 9. |
| Stocked listings offered today with none to sell | 19 | The weekly figure adds Jerome and does not take off orders. Listed on Marked for action. |
| Inactive items still for sale today | 4 | A fifth inactive item, NP-PN2, already shows out of stock. |
| In the Google feed after the first load | 146 | Includes the starter bundle, which is sent as it is today. |
| Reading the Products sheet |   |   |
| Item codes, GTINs and part numbers are stored as text. If you copy them to another file, keep them as text or the leading zeros are lost. |   |   |
| “no price” means the price field on the website is emptied. “not tracked” means no quantity is kept: a drop-ship item can always be ordered, and a quotation item cannot be bought because it has no price. “no change” means the connection does not touch the field. |   |   |
| Web orders not keyed is 0 on every line because none were waiting on Monday. In use, the connection fills it from orders with status Processing. |   |   |
| For a case, the units left after hold-back are divided by the units in the case and rounded down. |   |   |

**Sheet: Products**

| Every product on the website, with what the connection would load |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One line per listing, in product ID order. Green columns are what the connection would write. Filter the Mark column to see what needs attention. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Listing and match |   |   |   |   |   |   |   |   |   | Price |   |   |   |   |   |
| Product ID | Title on website | Mark | SKU today | Sage item | How matched | Listing | Units per listing | Sage description | Rule that applies | Sage unit price | Promotion unit price | Promotion starts | Promotion ends | Regular price today | Sale price today |
| 1042 | 14 inch Hoof Nippers - Trimline | DUPLICATE | TRM742 | TL-NIP-14 | Manufacturer part number | Single | 1 | HOOF NIPPER 14IN | Stocked | 64 |   |   |   | 64 |   |
| 1053 | Goat Inflations One Piece Rubber (Pair) | DUPLICATE | 4540 | 004540 | Leading zeros lost | Single | 1 | LINER GOAT RBR 1PC PAIR | Stocked | 13.8 |   |   |   | 12.95 |   |
| 1059 | Brightwater 21 mm Round Rubber Milking Liners, Set of 4 |   | 004510 | 004510 | Exact | Single | 1 | LINER RBR 21MM RND STD SET/4 | Stocked | 21.4 |   |   |   | 20.5 |   |
| 1064 | Brightwater 21 mm Round Rubber Milking Liners, Set of 4 (Case of 6) |   | 004510-CS | 004510 | Exact, less -CS | Case | 6 | LINER RBR 21MM RND STD SET/4 | Stocked | 21.4 |   |   |   | 116.85 |   |
| 1068 | Brightwater 22 mm Round Rubber Milking Liners, Set of 4 |   | 004511 | 004511 | Exact | Single | 1 | LINER RBR 22MM RND STD SET/4 | Stocked | 21.4 |   |   |   | 20.5 |   |
| 1074 | Brightwater 22 mm Round Rubber Milking Liners, Set of 4 (Case of 6) |   | 004511-CS | 004511 | Exact, less -CS | Case | 6 | LINER RBR 22MM RND STD SET/4 | Stocked | 21.4 |   |   |   | 116.85 |   |
| 1092 | Brightwater 23 mm Round Rubber Milking Liners, Set of 4 |   | 004512 | 004512 | Exact | Single | 1 | LINER RBR 23MM RND STD SET/4 | Stocked | 21.9 |   |   |   | 20.95 |   |
| 1110 | Brightwater 21 mm Square Vented Milking Liners, Set of 4 |   | 4518 | 004518 | Leading zeros lost | Single | 1 | LINER RBR 21MM SQ VNTD SET/4 | Stocked | 24.75 |   |   |   | 23.7 |   |
| 1122 | Brightwater 22 mm Square Vented Milking Liners, Set of 4 | INACTIVE | 004519 | 004519 | Exact | Single | 1 | LINER RBR 22MM SQ VNTD SET/4 | Inactive | 24.75 |   |   |   | 24.75 |   |
| 1131 | Brightwater 20 mm Jersey Milking Liners, Set of 4 |   | 004524 | 004524 | Exact | Single | 1 | LINER RBR 20MM JERSEY SET/4 | Stocked | 23.1 |   |   |   | 22.1 |   |
| 1148 | Brightwater 21 mm Round Silicone Milking Liners, Set of 4 |   | 004530 | 004530 | Exact | Single | 1 | LINER SIL 21MM RND SET/4 | Stocked | 58.6 |   |   |   | 56.1 |   |
| 1156 | Brightwater 21 mm Round Silicone Milking Liners, Set of 4 (Case of 6) |   | 004530-CS | 004530 | Exact, less -CS | Case | 6 | LINER SIL 21MM RND SET/4 | Stocked | 58.6 |   |   |   | 319.77 |   |
| 1160 | Brightwater 22 mm Triangular Silicone Milking Liners, Set of 4 |   | 4531 | 004531 | Leading zeros lost | Single | 1 | LINER SIL 22MM TRI SET/4 | Stocked | 61.25 |   |   |   | 58.6 |   |
| 1172 | Brightwater Goat Milking Inflations, One-Piece, Pair | DUPLICATE | 004540 | 004540 | Exact | Single | 1 | LINER GOAT RBR 1PC PAIR | Stocked | 13.8 |   |   |   | 13.2 |   |
| 1186 | Brightwater Goat Silicone Milking Inflations, Pair |   | 004541 | 004541 | Exact | Single | 1 | LINER GOAT SIL PAIR | Stocked | 27.95 |   |   |   | 26.75 |   |
| 1199 | Norden 21-05 Triangular Vented Liners, Set of 4 |   | NL-2105 | NL-2105 | Exact | Single | 1 | LINER NORDEN 21-05 TRI VNT S/4 | Stocked | 29.95 |   |   |   | 29.95 |   |
| 1215 | Norden 21-07 Triangular Vented Liners, Set of 4 | UPC ERROR | NL-2107 | NL-2107 | Exact | Single | 1 | LINER NORDEN 21-07 TRI VNT S/4 | Stocked | 29.95 |   |   |   | 29.95 |   |
| 1224 | Norden Stainless Teat Cup Shell, 5-7/8 in |   | N2182-56 | NL-SHL-SS | Manufacturer part number | Single | 1 | SHELL SS STD 5-7/8 NORDEN | Stocked | 18.25 |   |   |   | 18.25 |   |
| 1231 | Norden Lightweight Stainless Teat Cup Shell, 5-7/8 in |   | N2195-87 | NL-SHL-LW | Manufacturer part number | Single | 1 | SHELL SS LTWT 5-7/8 NORDEN | Stocked | 21.6 |   |   |   | 21.6 |   |
| 1240 | Norden Double-Ended Liner Brush |   | NL-BRSH | NL-BRSH | Exact | Single | 1 | LINER BRUSH NORDEN DBL END | Stocked | 9.85 |   |   |   | 9.85 |   |
| 1248 | Brightwater Clear PVC Milk Hose, 5/8 in x 100 ft |   | 005110 | 005110 | Exact | Single | 1 | MILK TUBE CLR PVC 5/8 X 100FT | Stocked | 128.5 |   |   |   | 122.95 |   |
| 1267 | Brightwater Clear PVC Milk Hose, 9/16 in x 100 ft |   | 005111 | 005111 | Exact | Single | 1 | MILK TUBE CLR PVC 9/16 X 100FT | Stocked | 117.25 |   |   |   | 112.2 |   |
| 1283 | Brightwater Clear PVC Milk Hose, 3/4 in x 100 ft |   | 5112 | 005112 | Leading zeros lost | Single | 1 | MILK TUBE CLR PVC 3/4 X 100FT | Stocked | 162 |   |   |   | 155 |   |
| 1293 | Brightwater Silicone Milk Hose, 5/8 in x 50 ft |   | BW10740 | 005120 | Manufacturer part number | Single | 1 | MILK TUBE SIL 5/8 X 50FT | Stocked | 214 |   |   |   | 204.8 |   |
| 1305 | Brightwater Twin Pulsator Tubing, Black, 9/32 in x 100 ft |   | 5130 | 005130 | Leading zeros lost | Single | 1 | PULS TUBE TWIN BLK 9/32 X 100 | Stocked | 74.8 |   |   |   | 71.6 |   |
| 1322 | Brightwater Single Pulsator Tubing, Clear, 9/32 in x 100 ft |   | 005131 | 005131 | Exact | Single | 1 | PULS TUBE SNGL CLR 9/32 X 100 | Stocked | 46.9 |   |   |   | 44.9 |   |
| 1339 | Brightwater Rubber Vacuum Hose, 3/4 in x 50 ft |   | 005140 | 005140 | Exact | Single | 1 | VAC HOSE RBR 3/4 X 50FT | Stocked | 96.4 |   |   |   | 92.25 |   |
| 1342 | Rock Creek Short Air Tubes, Rubber, Set of 4 |   | RC-STA-4 | RC-STA-4 | Exact | Single | 1 | SHORT AIR TUBE RBR S/4 | Stocked | 7.6 |   |   |   | 7.6 |   |
| 1357 | Rock Creek Short Air Tubes, Silicone, Set of 4 |   | RC-STA-4S | RC-STA-4S | Exact | Single | 1 | SHORT AIR TUBE SIL S/4 | Stocked | 15.2 |   |   |   | 15.2 |   |
| 1366 | Rock Creek Stainless Hose Hanger, Single |   | RC-HH-1 | RC-HH-1 | Exact | Single | 1 | HOSE HANGER SS SNGL | Stocked | 11.4 |   |   |   | 11.4 |   |
| 1373 | Rock Creek Stainless Hose Hanger, Double |   | RC-HH-2 | RC-HH-2 | Exact | Single | 1 | HOSE HANGER SS DBL | Stocked | 16.9 |   |   |   | 16.9 |   |
| 1382 | Norden Electronic Pulsator, 60/40, 24 VDC |   | N2364-60 | NP-60E | Manufacturer part number | Single | 1 | PULSATOR ELEC 60/40 24VDC | Stocked | 118 |   |   |   | 118 |   |
| 1397 | Norden Electronic Pulsator, 65/35, 24 VDC |   | N2377-18 | NP-65E | Manufacturer part number | Single | 1 | PULSATOR ELEC 65/35 24VDC | Stocked | 118 |   |   |   | 118 |   |
| 1409 | Norden Pneumatic Pulsator, 2-Port, Adjustable | INACTIVE | NP-PN2 | NP-PN2 | Exact | Single | 1 | PULSATOR PNEU 2-PORT ADJ | Inactive | 94.5 |   |   |   | 94.5 |   |
| 1423 | Norden Pulsator Rebuild Kit for NP-60E and NP-65E |   | N2403-49 | NP-RK60 | Manufacturer part number | Single | 1 | PULSATOR REBUILD KIT NP-60/65 | Stocked | 19.75 |   |   |   | 19.75 |   |
| 1440 | Norden Pulsator Air Filters, 10-Pack |   | NP-FLT | NP-FLT | Exact | Single | 1 | PULSATOR AIR FILTER NORDEN 10PK | Stocked | 14.3 |   |   |   | 14.3 |   |
| 1444 | Norden Replacement Pulsator Coil, 24 VDC |   | NP-COIL | NP-COIL | Exact | Single | 1 | COIL 24VDC PULSATOR NORDEN | Stocked | 33.9 |   |   |   | 33.9 |   |
| 1452 | Norden 300 cc Milking Claw, Stainless and Polysulfone |   | N2442-66 | NC-300 | Manufacturer part number | Single | 1 | CLAW 300CC SS BOWL NORDEN | Stocked | 146 |   |   |   | 146 |   |
| 1468 | Norden 420 cc Milking Claw, Stainless and Polysulfone |   | N2455-66 | NC-420 | Manufacturer part number | Single | 1 | CLAW 420CC SS BOWL NORDEN | Stocked | 168.5 |   |   |   | 168.5 |   |
| 1479 | Norden Replacement Lower Bowl for 300 cc Claw |   | NC-300-BWL | NC-300-BWL | Exact | Single | 1 | CLAW BOWL LOWER 300CC CLR | Stocked | 28.4 |   |   |   | 28.4 |   |
| 1490 | Norden Replacement Lower Bowl for 420 cc Claw |   | NC-420-BWL | NC-420-BWL | Exact | Single | 1 | CLAW BOWL LOWER 420CC CLR | Stocked | 32.1 |   |   |   | 32.1 |   |
| 1500 | Norden Claw Gasket, fits 300 cc and 420 cc |   | N2494-15 | NC-GSK | Manufacturer part number | Single | 1 | CLAW GASKET NORDEN 300/420 | Stocked | 4.35 |   |   |   | 4.35 |   |
| 1511 | Norden Claw Shut-Off Valve Assembly |   | NC-VLV | NC-VLV | Exact | Single | 1 | CLAW SHUTOFF VALVE ASSY | Stocked | 12.8 |   |   |   | 12.8 |   |
| 1518 | Brightwater Pipeline Gasket, EPDM, 1-1/2 in |   | 006201 | 006201 | Exact | Single | 1 | GSKT PIPELINE 1-1/2 EPDM | Stocked | 1.85 |   |   |   | 1.85 |   |
| 1534 | Brightwater Pipeline Gasket, EPDM, 2 in |   | 006202 | 006202 | Exact | Single | 1 | GSKT PIPELINE 2 EPDM | Stocked | 2.1 |   |   |   | 2.1 |   |
| 1539 | Brightwater Pipeline Gasket, EPDM, 3 in |   | 006203 | 006203 | Exact | Single | 1 | GSKT PIPELINE 3 EPDM | Stocked | 3.25 |   |   |   | 3.25 |   |
| 1546 | Brightwater Tri-Clamp, 304 Stainless, 2 in |   | 6210 | 006210 | Leading zeros lost | Single | 1 | CLAMP TRI 2IN SS304 | Stocked | 9.7 |   |   |   | 9.7 |   |
| 1561 | Brightwater Tri-Clamp, 304 Stainless, 3 in |   | 6211 | 006211 | Leading zeros lost | Single | 1 | CLAMP TRI 3IN SS304 | Stocked | 12.4 |   |   |   | 12.4 |   |
| 1575 | Brightwater Milk Inlet, 2 in Line x 5/8 in Hose, Stainless |   | 006220 | 006220 | Exact | Single | 1 | MILK INLET 2IN X 5/8 SS | Stocked | 23.5 |   |   |   | 23.5 |   |
| 1594 | Brightwater Milk Pump Diaphragm, 6 in |   | 006230 | 006230 | Exact | Single | 1 | DIAPHRAGM MILK PUMP 6IN | Stocked | 41.75 |   |   |   | 41.75 |   |
| 1610 | Brightwater Centrifugal Milk Pump Seal Kit, 1.5 HP |   | BW11739 | 006231 | Manufacturer part number | Single | 1 | SEAL KIT MILK PUMP CTFGL 1.5HP | Stocked | 36.2 |   |   |   | 36.2 |   |
| 1628 | Pasturelle 0.5% Iodine Teat Dip, 1 gal |   | PD-101 | PD-101 | Exact | Single | 1 | DIP IODINE 0.5% 1GAL | Stocked | 24.8 |   |   |   | 24.8 |   |
| 1637 | Pasturelle 0.5% Iodine Teat Dip, 1 gal (Case of 4) |   | PD-101-CS | PD-101 | Exact, less -CS | Case | 4 | DIP IODINE 0.5% 1GAL | Stocked | 24.8 |   |   |   | 94.24 |   |
| 1647 | Pasturelle 1.0% Iodine Teat Dip, 1 gal |   | PD-102 | PD-102 | Exact | Single | 1 | DIP IODINE 1.0% 1GAL | Stocked | 29.6 |   |   |   | 28.4 |   |
| 1652 | Pasturelle 1.0% Iodine Teat Dip, 1 gal (Case of 4) |   | PD-102-CS | PD-102 | Exact, less -CS | Case | 4 | DIP IODINE 1.0% 1GAL | Stocked | 29.6 |   |   |   | 107.92 |   |
| 1655 | Pasturelle Barrier Iodine Teat Dip, 1 gal |   | PD-110 | PD-110 | Exact | Single | 1 | DIP IODINE BARRIER 1GAL | Stocked | 36.9 | 32.9 | 2026-04-01 | 2026-04-30 | 36.9 |   |

… (110 more rows and more columns in the original file)

**Sheet: Marked for action**

| Marked for action |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Dates are set so that everything is settled before acceptance testing on May 14. Nothing here stops the build from starting. |   |   |   |   |   |   |   |   |
| Who | By | Subject | Product ID | Sage item | Title or description | What was found | What to do | What the connection does meanwhile |
| Floyd | May 8 | Duplicate listing | 2330 | TL-NIP-14 | Trimline Hoof Nipper, 14 in | Same item as listing 1042. SKU TL-NIP-14. Price today 64.00, quantity 32. | Suggested keeper: its SKU is the Sage item code and its title follows the house style. Samir to check Google Ads history on both IDs before you retire the other. | Loads price and quantity; carries the GTIN. |
| Floyd | May 8 | Duplicate listing | 1042 | TL-NIP-14 | 14 inch Hoof Nippers - Trimline | Same item as listing 2330. SKU TRM742. Price today 64.00, quantity 33. | Suggested to retire. Once Samir agrees, unpublish it and add a 301 redirect to listing 2330. | Loads the same price and quantity; no GTIN; kept out of the Google feed. |
| Floyd | May 8 | Duplicate listing | 1172 | 004540 | Brightwater Goat Milking Inflations, One-Piece, Pair | Same item as listing 1053. SKU 004540. Price today 13.20, quantity 102. | Suggested keeper: its SKU is the Sage item code and its title follows the house style. Samir to check Google Ads history on both IDs before you retire the other. | Loads price and quantity; carries the GTIN. |
| Floyd | May 8 | Duplicate listing | 1053 | 004540 | Goat Inflations One Piece Rubber (Pair) | Same item as listing 1172. SKU 4540. Price today 12.95, quantity 106. | Suggested to retire. Once Samir agrees, unpublish it and add a 301 redirect to listing 1172. | Loads the same price and quantity; no GTIN; kept out of the Google feed. |
| Floyd | May 8 | No match in Sage | 2763 | none | Rock Creek Milker Supply Gift Certificate | Not in Sage. Your setup sheet says to leave it. | Nothing to fix. Confirm it stays outside the connection. | Never writes to it. |
| Floyd | May 8 | No match in Sage | 2776 | none | Parlor Maintenance School, Twin Falls, May 21, 2026 | Not in Sage. Your setup sheet says to leave it. | Nothing to fix. Confirm it stays outside the connection. | Never writes to it. |
| Floyd | May 8 | No match in Sage | 2791 | none | New Parlor Starter Bundle (Towels, Dip Cup, Gloves) | Not in Sage. Your setup sheet says to leave it. | Nothing to fix. Confirm it stays outside the connection. Its towels, cup and gloves come from shelf stock, so take them off in Sage when one is sold. | Never writes to it. |
| Floyd | On receipt | Inactive in Sage, page still up | 1122 | 004519 | Brightwater 22 mm Square Vented Milking Liners, Set of 4 | Inactive in Sage. Website quantity today: 4. | Set to out of stock now; do not wait for the connection. Page stays up with the line “No longer sold” and a link to its category. No redirect: the Sage extract shows no like-for-like replacement. | Quantity 0, out of stock, not in the Google feed. |
| Floyd | On receipt | Inactive in Sage, page still up | 1409 | NP-PN2 | Norden Pneumatic Pulsator, 2-Port, Adjustable | Inactive in Sage. Website quantity today: 0. | Page stays up with the line “No longer sold” and a link to its category. No redirect: the Sage extract shows no like-for-like replacement. | Quantity 0, out of stock, not in the Google feed. |
| Floyd | On receipt | Inactive in Sage, page still up | 1741 | PD-WIN | Pasturelle Winter Teat Dip Powder, 2 lb | Inactive in Sage. Website quantity today: 4. | Set to out of stock now; do not wait for the connection. Page stays up with the line “No longer sold” and a link to its category. No redirect: the Sage extract shows no like-for-like replacement. | Quantity 0, out of stock, not in the Google feed. |
| Floyd | On receipt | Inactive in Sage, page still up | 2232 | CR-WHSK | Calder Ridge Stainless Milk Replacer Whisk, 24 in | Inactive in Sage. Website quantity today: 18. | Set to out of stock now; do not wait for the connection. Page stays up with the line “No longer sold” and a link to its category. No redirect: the Sage extract shows no like-for-like replacement. | Quantity 0, out of stock, not in the Google feed. |
| Floyd | On receipt | Inactive in Sage, page still up | 2292 | 009205 | Brightwater Curved Inflation Brush | Inactive in Sage. Website quantity today: 2. Sage still shows 3 on hand. | Set to out of stock now; do not wait for the connection. Page stays up with the line “No longer sold” and a link to its category. No redirect: the Sage extract shows no like-for-like replacement. | Quantity 0, out of stock, not in the Google feed. |
| Floyd | On receipt | Promotion ended | 2206 | CR-COL-TB | Calder Ridge Colostrum Storage Bags, 4 qt, 25-Pack | The promotion ended March 31 in Sage. The website sale has no end date and is still selling at 49.95 instead of 58.75. | Remove the sale price now. | Clears the sale price on the first load. |
| Floyd | On receipt | Promotion not on website | 1655 | PD-110 | Pasturelle Barrier Iodine Teat Dip, 1 gal | Running in Sage at 32.9 until April 30, 2026. The website has no sale price. | Enter the sale price with both dates. It ends before go-live. | None before go-live. |
| Floyd | On receipt | Promotion not on website | 1992 | HW-N6-L | Handwell 6 mil Nitrile Milking Gloves, Blue, Large, Box of 100 | Running in Sage at 12.5 until April 25, 2026. The website has no sale price. | Enter the sale price with both dates. It ends before go-live. | None before go-live. |
| Floyd | On receipt | Offered with none to sell | 1156 | 004530 | Brightwater 21 mm Round Silicone Milking Liners, Set of 4 (Case of 6) | Website shows 3. Twin Falls has 9 on hand, 6 on sales order, 0 on back order; 2 are kept back; case of 6. | Check Twin Falls in Sage. If there is still none to sell, set the quantity to 0 until go-live. | Quantity 0, page stays up and says out of stock. |
| Floyd | On receipt | Offered with none to sell | 1267 | 005111 | Brightwater Clear PVC Milk Hose, 9/16 in x 100 ft | Website shows 2. Twin Falls has 1 on hand, 0 on sales order, 0 on back order; 2 are kept back. | Check Twin Falls in Sage. If there is still none to sell, set the quantity to 0 until go-live. | Quantity 0, page stays up and says out of stock. |
| Floyd | On receipt | Offered with none to sell | 1293 | 005120 | Brightwater Silicone Milk Hose, 5/8 in x 50 ft | Website shows 11. Twin Falls has 0 on hand, 2 on sales order, 0 on back order; 2 are kept back. | Check Twin Falls in Sage. If there is still none to sell, set the quantity to 0 until go-live. | Quantity 0, page stays up and says out of stock. |
| Floyd | On receipt | Offered with none to sell | 1397 | NP-65E | Norden Electronic Pulsator, 65/35, 24 VDC | Website shows 20. Twin Falls has 5 on hand, 4 on sales order, 0 on back order; 2 are kept back. | Check Twin Falls in Sage. If there is still none to sell, set the quantity to 0 until go-live. | Quantity 0, page stays up and says out of stock. |
| Floyd | On receipt | Offered with none to sell | 1468 | NC-420 | Norden 420 cc Milking Claw, Stainless and Polysulfone | Website shows 12. Twin Falls has 2 on hand, 1 on sales order, 0 on back order; 2 are kept back. | Check Twin Falls in Sage. If there is still none to sell, set the quantity to 0 until go-live. | Quantity 0, page stays up and says out of stock. |
| Floyd | On receipt | Offered with none to sell | 1594 | 006230 | Brightwater Milk Pump Diaphragm, 6 in | Website shows 15. Twin Falls has 2 on hand, 0 on sales order, 0 on back order; 2 are kept back. | Check Twin Falls in Sage. If there is still none to sell, set the quantity to 0 until go-live. | Quantity 0, page stays up and says out of stock. |
| Floyd | On receipt | Offered with none to sell | 1686 | PD-130 | Pasturelle Lactic Acid Pre and Post Dip, 1 gal | Website shows 13. Twin Falls has 3 on hand, 2 on sales order, 0 on back order; 2 are kept back. | Check Twin Falls in Sage. If there is still none to sell, set the quantity to 0 until go-live. | Quantity 0, page stays up and says out of stock. |
| Floyd | On receipt | Offered with none to sell | 1701 | PD-130 | Pasturelle Lactic Acid Pre and Post Dip, 1 gal (Case of 4) | Website shows 3. Twin Falls has 3 on hand, 2 on sales order, 0 on back order; 2 are kept back; case of 4. | Check Twin Falls in Sage. If there is still none to sell, set the quantity to 0 until go-live. | Quantity 0, page stays up and says out of stock. |
| Floyd | On receipt | Offered with none to sell | 1715 | PD-102-5 | Pasturelle 1.0% Iodine Teat Dip, 5 gal Pail | Website shows 2. Twin Falls has 0 on hand, 0 on sales order, 0 on back order; 2 are kept back. | Check Twin Falls in Sage. If there is still none to sell, set the quantity to 0 until go-live. | Quantity 0, page stays up and says out of stock. |
| Floyd | On receipt | Offered with none to sell | 1815 | 007302 | Brightwater Microfiber Udder Towels, Green, 16 x 16 in, 24-Pack (Case of 6) | Website shows 3. Twin Falls has 7 on hand, 0 on sales order, 0 on back order; 2 are kept back; case of 6. | Check Twin Falls in Sage. If there is still none to sell, set the quantity to 0 until go-live. | Quantity 0, page stays up and says out of stock. |
| Floyd | On receipt | Offered with none to sell | 1917 | 008110 | Brightwater Milk Filter Discs, 6-1/2 in, Box of 100 | Website shows 5. Twin Falls has 0 on hand, 0 on sales order, 14 on back order; 2 are kept back. | Check Twin Falls in Sage. If there is still none to sell, set the quantity to 0 until go-live. | Quantity 0, page stays up and says out of stock. |
| Floyd | On receipt | Offered with none to sell | 1960 | 008151 | Brightwater Stainless Milk Strainer, 10 qt | Website shows 6. Twin Falls has 2 on hand, 0 on sales order, 0 on back order; 2 are kept back. | Check Twin Falls in Sage. If there is still none to sell, set the quantity to 0 until go-live. | Quantity 0, page stays up and says out of stock. |
| Floyd | On receipt | Offered with none to sell | 2106 | CR-ESO-F | Calder Ridge Esophageal Calf Feeder, 2.5 qt, Stainless Probe | Website shows 13. Twin Falls has 2 on hand, 2 on sales order, 0 on back order; 2 are kept back. | Check Twin Falls in Sage. If there is still none to sell, set the quantity to 0 until go-live. | Quantity 0, page stays up and says out of stock. |
| Floyd | On receipt | Offered with none to sell | 2156 | CR-BAR-5 | Calder Ridge 5-Nipple Group Calf Feeder | Website shows 14. Twin Falls has 1 on hand, 1 on sales order, 0 on back order; 2 are kept back. | Check Twin Falls in Sage. If there is still none to sell, set the quantity to 0 until go-live. | Quantity 0, page stays up and says out of stock. |
| Floyd | On receipt | Offered with none to sell | 2175 | CR-JKT-S | Calder Ridge Insulated Calf Jacket, Small | Website shows 12. Twin Falls has 1 on hand, 0 on sales order, 0 on back order; 2 are kept back. | Check Twin Falls in Sage. If there is still none to sell, set the quantity to 0 until go-live. | Quantity 0, page stays up and says out of stock. |
| Floyd | On receipt | Offered with none to sell | 2244 | 009201 | Brightwater Long-Handle Bulk Tank Brush, 60 in | Website shows 3. Twin Falls has 0 on hand, 0 on sales order, 3 on back order; 2 are kept back. | Check Twin Falls in Sage. If there is still none to sell, set the quantity to 0 until go-live. | Quantity 0, page stays up and says out of stock. |
| Floyd | On receipt | Offered with none to sell | 2391 | TL-GLU | Trimline Hoof Block Adhesive, 200 ml Cartridge | Website shows 7. Twin Falls has 0 on hand, 0 on sales order, 5 on back order; 2 are kept back. | Check Twin Falls in Sage. If there is still none to sell, set the quantity to 0 until go-live. | Quantity 0, page stays up and says out of stock. |
| Floyd | On receipt | Offered with none to sell | 2426 | CR-TAG-APP | Calder Ridge Universal Ear Tag Applicator | Website shows 18. Twin Falls has 4 on hand, 3 on sales order, 0 on back order; 2 are kept back. | Check Twin Falls in Sage. If there is still none to sell, set the quantity to 0 until go-live. | Quantity 0, page stays up and says out of stock. |
| Floyd | On receipt | Offered with none to sell | 2510 | PT-CMT-RF | Pasturelle Mastitis Test Reagent Refill, 1 gal | Website shows 10. Twin Falls has 0 on hand, 0 on sales order, 2 on back order; 2 are kept back. | Check Twin Falls in Sage. If there is still none to sell, set the quantity to 0 until go-live. | Quantity 0, page stays up and says out of stock. |
| Floyd | May 8 | Approved in Sage, no page |   | 007341 | LAUNDRY BAG MESH TOWEL 30X40 | InternetEnabled is Y but nothing on the website belongs to it. Price 12.25, 58 available. | Leave at Y to receive a draft on the first load. Set InternetEnabled to N in Sage if you do not want a page. | Makes one unpublished draft. |
| Floyd | May 8 | Approved in Sage, no page |   | 009211 | SQUEEGEE PARLOR 24IN CURVED | InternetEnabled is Y but nothing on the website belongs to it. Price 38.60, 36 available. | Leave at Y to receive a draft on the first load. Set InternetEnabled to N in Sage if you do not want a page. | Makes one unpublished draft. |
| Floyd | May 8 | Approved in Sage, no page |   | CR-PAIL-8B | CALF PAIL 8QT FLAT BACK BLU | InternetEnabled is Y but nothing on the website belongs to it. Price 6.95, 35 available. | Leave at Y to receive a draft on the first load. Set InternetEnabled to N in Sage if you do not want a page. | Makes one unpublished draft. |
| Floyd | May 8 | Approved in Sage, no page |   | CR-TAG-WHT | TAG EAR LRG BLANK WHT 25CT | InternetEnabled is Y but nothing on the website belongs to it. Price 29.40, 100 available. | Leave at Y to receive a draft on the first load. Set InternetEnabled to N in Sage if you do not want a page. | Makes one unpublished draft. |
| Floyd | May 8 | Approved in Sage, no page |   | HW-N8-XL | GLOVE NITRILE 8MIL BLK XL 50 | InternetEnabled is Y but nothing on the website belongs to it. Price 15.75, 81 available. | Leave at Y to receive a draft on the first load. Set InternetEnabled to N in Sage if you do not want a page. | Makes one unpublished draft. |
| Floyd | May 8 | Approved in Sage, no page |   | NL-2205 | LINER NORDEN 22-05 OVAL S/4 | InternetEnabled is Y but nothing on the website belongs to it. Price 31.50, 43 available. | Leave at Y to receive a draft on the first load. Set InternetEnabled to N in Sage if you do not want a page. | Makes one unpublished draft. |
| Floyd | May 8 | Approved in Sage, no page |   | PT-VIAL | VIAL MILK SAMPLE 2OZ 100CT | InternetEnabled is Y but nothing on the website belongs to it. Price 36.90, 27 available. | Leave at Y to receive a draft on the first load. Set InternetEnabled to N in Sage if you do not want a page. | Makes one unpublished draft. |
| Floyd | May 8 | Approved in Sage, no page |   | RC-CUP-SD | DIP CUP SIDE DIP 8OZ | InternetEnabled is Y but nothing on the website belongs to it. Price 9.20, 192 available. | Leave at Y to receive a draft on the first load. Set InternetEnabled to N in Sage if you do not want a page. | Makes one unpublished draft. |
| Floyd | May 8 | Approved in Sage, no page |   | TL-DSC-7 | HOOF TRIM DISC 4.5IN 7-BLADE | InternetEnabled is Y but nothing on the website belongs to it. Price 132.00, 1 available. | Leave at Y to receive a draft on the first load. Set InternetEnabled to N in Sage if you do not want a page. | Makes one unpublished draft. |
| Dennis | May 8 | UPC error | 1215 | NL-2107 | Norden 21-07 Triangular Vented Liners, Set of 4 | UPC 640081105718 in Sage fails its check digit, so at least one digit is wrong. | Read the UPC from the package and correct UDF\_UPC. | Sends brand and part number without a GTIN. |
| Dennis | May 8 | UPC error | 1711 | PD-140 | Pasturelle Udder Wash Concentrate, 1 gal | UPC 733105122522 in Sage fails its check digit, so at least one digit is wrong. | Read the UPC from the package and correct UDF\_UPC. | Sends brand and part number without a GTIN. |
| Dennis | May 8 | UPC error | 1908 | 008104 | Brightwater Milk Filter Socks, 4-7/8 x 33-1/2 in, Box of 100 | UPC 851234130727 in Sage fails its check digit, so at least one digit is wrong. | Read the UPC from the package and correct UDF\_UPC. | Sends brand and part number without a GTIN. |
| Dennis | May 8 | UPC error | 2206 | CR-COL-TB | Calder Ridge Colostrum Storage Bags, 4 qt, 25-Pack | UPC 816650141795 in Sage fails its check digit, so at least one digit is wrong. | Read the UPC from the package and correct UDF\_UPC. | Sends brand and part number without a GTIN. |
| Dennis | May 8 | UPC error | 2372 | TL-WRP-4 | Trimline Cohesive Hoof Wrap, 4 in, Box of 18 | UPC 692047149175 in Sage fails its check digit, so at least one digit is wrong. | Read the UPC from the package and correct UDF\_UPC. | Sends brand and part number without a GTIN. |
| Dennis | May 8 | No UPC in Sage | 1440 | NP-FLT | Norden Pulsator Air Filters, 10-Pack | UDF\_UPC is blank. Google shows the listing less often without one. | Enter the UPC if the package has one. If it has none, leave it blank. | Sends brand and part number without a GTIN. |
| Dennis | May 8 | No UPC in Sage | 1444 | NP-COIL | Norden Replacement Pulsator Coil, 24 VDC | UDF\_UPC is blank. Google shows the listing less often without one. | Enter the UPC if the package has one. If it has none, leave it blank. | Sends brand and part number without a GTIN. |
| Dennis | May 8 | No UPC in Sage | 1500 | NC-GSK | Norden Claw Gasket, fits 300 cc and 420 cc | UDF\_UPC is blank. Google shows the listing less often without one. | Enter the UPC if the package has one. If it has none, leave it blank. | Sends brand and part number without a GTIN. |
| Dennis | May 8 | No UPC in Sage | 1511 | NC-VLV | Norden Claw Shut-Off Valve Assembly | UDF\_UPC is blank. Google shows the listing less often without one. | Enter the UPC if the package has one. If it has none, leave it blank. | Sends brand and part number without a GTIN. |
| Dennis | May 8 | No UPC in Sage | 1518 | 006201 | Brightwater Pipeline Gasket, EPDM, 1-1/2 in | UDF\_UPC is blank. Google shows the listing less often without one. | Enter the UPC if the package has one. If it has none, leave it blank. | Sends brand and part number without a GTIN. |
| Dennis | May 8 | No UPC in Sage | 1534 | 006202 | Brightwater Pipeline Gasket, EPDM, 2 in | UDF\_UPC is blank. Google shows the listing less often without one. | Enter the UPC if the package has one. If it has none, leave it blank. | Sends brand and part number without a GTIN. |
| Dennis | May 8 | No UPC in Sage | 1539 | 006203 | Brightwater Pipeline Gasket, EPDM, 3 in | UDF\_UPC is blank. Google shows the listing less often without one. | Enter the UPC if the package has one. If it has none, leave it blank. | Sends brand and part number without a GTIN. |
| Dennis | May 8 | No UPC in Sage | 1594 | 006230 | Brightwater Milk Pump Diaphragm, 6 in | UDF\_UPC is blank. Google shows the listing less often without one. | Enter the UPC if the package has one. If it has none, leave it blank. | Sends brand and part number without a GTIN. |
| Dennis | May 8 | No UPC in Sage | 1610 | 006231 | Brightwater Centrifugal Milk Pump Seal Kit, 1.5 HP | UDF\_UPC is blank. Google shows the listing less often without one. | Enter the UPC if the package has one. If it has none, leave it blank. | Sends brand and part number without a GTIN. |

… (13 more rows in the original file)

**Sheet: Field map**

| Field map |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| N = nightly run, 2:15 AM. S = stock run, every 15 minutes from 6:45 AM to 6:00 PM, Monday to Saturday. API names are those of the WooCommerce REST API, wc/v3. |   |   |   |   |   |   |   |   |
| No. | From | Rule | To, as seen on screen | To, API or attribute name | Applies to | When | If blank or wrong | Example from Monday’s extracts |
| A. Listing map (custom fields on each product, kept by Floyd) |   |   |   |   |   |   |   |   |
| 1 | Products sheet, column E | Text, exactly as in Sage, with leading zeros and dashes. NONE for the three web-only listings. | Custom field | meta\_data: rcm\_sage\_item | All listings | First load, then by hand | Blank: listing is not touched and Floyd is emailed | 1110: 004518 |
| 2 | Products sheet, column H | Whole number. 1 for a single, the case pack for a case. | Custom field | meta\_data: rcm\_units | All but web-only | First load, then by hand | Blank or under 1: treated as unmapped | 1064: 6 |
| B. Sage to the website |   |   |   |   |   |   |   |   |
| 3 | CI\_Item.StandardUnitPrice | Single: the price. Case (rcm\_units over 1): price × units × 0.95. Round half up to the cent, with decimal arithmetic. | Regular price | regular\_price | All mapped | N | Zero: send an empty string, never 0.00 | 004510: 21.40. Case of 6: 121.98. HW-OB-100 case of 10: 107.83 |
| 4 | CI\_Item.SaleMethod, SalesPromotionPrice, SaleStartingDate, SaleEndingDate | If SaleMethod is P and the run date is from start through end, send the promotion price. Otherwise send an empty string. Never for a case. | Sale price | sale\_price | Singles | N | Promotion price zero or not below regular: do not send; email Floyd | HW-N6-L: 12.50. CR-COL-TB: emptied |
| 5 | CI\_Item.SaleStartingDate | Sent with the sale price, time 00:00:00. Emptied with it. | Sale price dates, from | date\_on\_sale\_from | Singles on promotion | N | Empty | HW-N6-L: 2026-04-06T00:00:00 |
| 6 | CI\_Item.SaleEndingDate | Sent with the sale price, time 23:59:59, because the end date is inclusive. Emptied with it. | Sale price dates, to | date\_on\_sale\_to | Singles on promotion | N | Empty | HW-N6-L: 2026-04-25T23:59:59 |
| 7 | IM\_ItemWarehouse, WarehouseCode 000: QuantityOnHand, QuantityOnSalesOrder, QuantityOnBackOrder | On hand − sales order − back order − web orders not keyed − 2, not below 0. Divide by rcm\_units and round down. | Quantity | stock\_quantity | Stocked and inactive | N, S | No row for warehouse 000: treat as 0 | 004510: 99 − 6 − 0 − 0 − 2 = 91. Case: 91 ÷ 6 = 15 |
| 8 | WooCommerce orders, status Processing | Sum over all lines of quantity × rcm\_units, by Sage item. Read before Sage is read. | (used in the quantity rule) | orders: line\_items | Stocked | N, S | Orders cannot be read: no quantities are sent | 0 on Monday |
| 9 | Result of the rules | yes for stocked and inactive, no for drop-ship and quotation. | Track stock quantity | manage\_stock | All mapped | N, S |   | NE-VP-5: no |
| 10 | Result of the rules | instock if quantity is over 0, or drop-ship, or quotation. Otherwise outofstock. | Stock status | stock\_status | All mapped | N, S |   | 009201: outofstock |
| 11 | Fixed value | no | Allow back orders | backorders | All mapped | N |   | no |
| 12 | CI\_Item.InactiveItem, InternetEnabled | InactiveItem Y or InternetEnabled N: quantity 0, out of stock. Page status is not changed. | Quantity and stock status | stock\_quantity, stock\_status | All mapped | N, S. Selling is stopped by either run and restarted only by the nightly run | Item no longer in Sage: same, and email Floyd | 004519: 0, outofstock |
| 13 | CI\_Item.UDF\_UPC | Strip spaces, pad with zeros to 12 digits, test the check digit. | GTIN, UPC, EAN, or ISBN | global\_unique\_id | Singles. Not cases and not the second of two duplicates: WooCommerce accepts a GTIN only once | N | Blank or fails: leave empty | HW-N6-M: 074219132364 |
| 14 | CI\_Item.ShipWeight | Text to number, × rcm\_units. | Weight (lbs) | weight | All mapped | N | Blank: keep what is on the website | 004510 case: 9.6. TL-MAT keeps 17 |
| C. Values the connection stores on the product for the Google feed |   |   |   |   |   |   |   |   |
| 15 | CI\_Item.UDF\_HAZMAT, StandardUnitPrice, InactiveItem, InternetEnabled; duplicate test | no if UDF\_HAZMAT is Y, price is zero, item is inactive or not approved, or the listing is the second of two duplicates. Otherwise yes. | Custom field | meta\_data: rcm\_google | All mapped | N |   | CC-ALK-5: no |
| 16 | CI\_Item.UDF\_UPC, or the GTIN field of a case listing | Single: same as global\_unique\_id. Case: the GTIN on the case listing if Floyd has entered one, otherwise the unit UPC. | Custom field | meta\_data: rcm\_gtin | All mapped | N | Empty | 004510 case: 851234101205 |
| 17 | rcm\_units | The number, on a case that has no GTIN of its own. Otherwise empty. | Custom field | meta\_data: rcm\_multipack | Cases | N | Empty | 004510 case: 6 |
| 18 | CI\_Item.UDF\_MFG\_PART | As it is. | Custom field | meta\_data: rcm\_mpn | All mapped | N | Empty | 004510: BW10037 |
| 19 | CI\_Item.UDF\_UPC, UDF\_MFG\_PART | no when both are blank. Otherwise empty; never no for a product that merely has its UPC missing. | Custom field | meta\_data: rcm\_identifier\_exists | Own label | N | Empty | RC-STA-4: no. 006201: empty |
| 20 | CI\_Item.UDF\_DROPSHIP | 7 and 10 when Y. Otherwise empty. | Two custom fields | meta\_data: rcm\_handling\_min, rcm\_handling\_max | Drop-ship | N | Empty | NE-VP-5: 7 and 10 |
| 21 | CI\_Item.SaleStartingDate, SaleEndingDate | Start 00:00 to end 23:59 with the Mountain Time offset of each date, written only while the sale price is loaded. | Custom field | meta\_data: rcm\_sale\_dates | Singles on promotion | N | Empty | HW-N6-L: 2026-04-06T00:00-06:00/ 2026-04-25T23:59-06:00 |
| D. Website to Google (set in Cart Feed Composer) |   |   |   |   |   |   |   |   |
| 22 | WooCommerce product ID | Unchanged. Ad history is held against it. | Google item ID | id | In feed | Feed, 3:30 AM |   | 1059 |
| 23 | Product name, short description, page address, main photo, category | Unchanged. |   | title, description, link, image\_link, product\_type | In feed | Feed, 3:30 AM |   |   |
| 24 | Regular price | Unchanged. |   | price | In feed | Feed, 3:30 AM | No price: listing is not in the feed | 21.40 USD |
| 25 | Sale price | Unchanged. |   | sale\_price | In feed | Feed, 3:30 AM | Omit | 12.50 USD |
| 26 | rcm\_sale\_dates | New. |   | sale\_price\_effective\_date | On promotion | Feed, 3:30 AM | Omit | as above |
| 27 | In stock box | Unchanged: ticked is in\_stock, otherwise out\_of\_stock. |   | availability | In feed | Feed, 3:30 AM |   | in\_stock |
| 28 | rcm\_gtin | New. |   | gtin | In feed | Feed, 3:30 AM | Omit | 851234101205 |
| 29 | rcm\_mpn | New. |   | mpn | In feed | Feed, 3:30 AM | Omit | BW10037 |
| 30 | rcm\_identifier\_exists | New. |   | identifier\_exists | Own label | Feed, 3:30 AM | Omit | no |
| 31 | rcm\_multipack | New. |   | multipack | Cases | Feed, 3:30 AM | Omit | 6 |
| 32 | rcm\_handling\_min, rcm\_handling\_max | New. |   | min\_handling\_time, max\_handling\_time | Drop-ship | Feed, 3:30 AM | Omit | 7, 10 |
| 33 | Brand; fixed value new; Weight (lbs) | Unchanged. |   | brand, condition, shipping\_weight | In feed | Feed, 3:30 AM |   | Brightwater; new; 1.6 lb |
| 34 | rcm\_google | New exclusion: leave the product out when the value is no. The existing exclusion of Gift Certificates &amp; Events stays. |   | (exclusion rule) | All | Feed, 3:30 AM | Blank: sent as today (starter bundle) |   |
| E. New drafts only (InternetEnabled Y, active, no listing) |   |   |   |   |   |   |   |   |
| 35 | CI\_Item.ItemCodeDesc | Placeholder for Floyd to replace. Never written again. | Product name | name | New draft | N, once |   | 007341: LAUNDRY BAG MESH TOWEL 30X40 |
| 36 | CI\_Item.ItemCode | Item code, with -CS added on a case draft. | SKU | sku | New draft | N, once | SKU already in use: no draft; email Floyd | HW-N8-XL, HW-N8-XL-CS |
| 37 | Fixed value | draft | Status | status | New draft | N, once |   | draft |
| 38 | CI\_Item.UDF\_HAZMAT, UDF\_DROPSHIP | pickup-only when hazmat, drop-ship-freight when drop-ship, otherwise none. | Shipping class | shipping\_class | New draft | N, once |   | none |
| 39 | CI\_Item.UDF\_WEB\_CASE (new field), SalesUMConvFctr | When UDF\_WEB\_CASE is Y and the factor is over 1, make a second draft for the case with rcm\_units set to the factor. | (second draft) | meta\_data: rcm\_units | New draft | N, once | Factor is 1: no case draft; email Dennis | 14 items are set to Y at the start: those with a case listing |
| F. Never written by the connection |   |   |   |   |   |   |   |   |
| 40 |   | Title, descriptions, photos, categories, tags, web address, SEO title and meta description, page status, shipping class, SKU, reviews |   |   | Existing listings | Never |   |   |
| 41 | IM\_PriceCode | Route and customer price levels. The read-only login cannot open this table. |   |   |   | Never read |   |   |
| 42 |   | Anything in Sage. |   |   |   | Never |   |   |

**Sheet: Google refusals**

| The 32 listings Google is refusing |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| From the Merchant Center item issues downloaded April 13. A further 145 listings are shown less often because no GTIN is sent; see the last rows. |   |   |   |   |   |   |   |
| Product ID | Title | Google’s reason | Value in feed | Value on page | Last detected | Cause | What clears it |
| 2075 | Calder Ridge Calf Bottle with Nipple, 2 qt | Mismatched product price | 7.03 USD | 7.40 USD | 2026-04-07 | Last seen on the day Floyd typed the week’s figures or the day after. Google still held the earlier feed. | Prices load at night just before the feed is built. Stock changes by day are picked up by automatic item updates. |
| 2091 | Calder Ridge Screw-On Calf Nipple, Red | Mismatched product price | 2.70 USD | 2.60 USD | 2026-04-07 | Last seen on the day Floyd typed the week’s figures or the day after. Google still held the earlier feed. | Prices load at night just before the feed is built. Stock changes by day are picked up by automatic item updates. |
| 2106 | Calder Ridge Esophageal Calf Feeder, 2.5 qt, Stainless Probe | Mismatched product price | 37.35 USD | 38.50 USD | 2026-04-07 | Last seen on the day Floyd typed the week’s figures or the day after. Google still held the earlier feed. | Prices load at night just before the feed is built. Stock changes by day are picked up by automatic item updates. |
| 2112 | Calder Ridge Esophageal Calf Feeder, 2.5 qt, Plastic Probe | Mismatched product price | 23.51 USD | 24.75 USD | 2026-04-08 | Last seen on the day Floyd typed the week’s figures or the day after. Google still held the earlier feed. | Prices load at night just before the feed is built. Stock changes by day are picked up by automatic item updates. |
| 2130 | Calder Ridge Flat-Back Calf Pail, 8 qt, Green | Mismatched product price | 7.23 USD | 6.95 USD | 2026-04-07 | Last seen on the day Floyd typed the week’s figures or the day after. Google still held the earlier feed. | Prices load at night just before the feed is built. Stock changes by day are picked up by automatic item updates. |
| 2206 | Calder Ridge Colostrum Storage Bags, 4 qt, 25-Pack | Mismatched product price | 58.75 USD | 49.95 USD | 2026-04-08 | Promotion ended March 31 in Sage; the website sale has no end date. | Nightly run clears the sale price. Remove it by hand on receipt. |
| 2261 | Brightwater Pipeline Brush, 2 in, Nylon | Mismatched product price | 13.10 USD | 13.65 USD | 2026-04-07 | Last seen on the day Floyd typed the week’s figures or the day after. Google still held the earlier feed. | Prices load at night just before the feed is built. Stock changes by day are picked up by automatic item updates. |
| 2312 | Trimline Hoof Knife, Right Hand | Mismatched product price | 19.21 USD | 19.80 USD | 2026-04-07 | Last seen on the day Floyd typed the week’s figures or the day after. Google still held the earlier feed. | Prices load at night just before the feed is built. Stock changes by day are picked up by automatic item updates. |
| 2372 | Trimline Cohesive Hoof Wrap, 4 in, Box of 18 | Mismatched product price | 28.71 USD | 29.60 USD | 2026-04-07 | Last seen on the day Floyd typed the week’s figures or the day after. Google still held the earlier feed. | Prices load at night just before the feed is built. Stock changes by day are picked up by automatic item updates. |
| 2395 | Trimline Footbath Mat, 36 x 72 in | Mismatched product price | 153.26 USD | 158.00 USD | 2026-04-08 | Last seen on the day Floyd typed the week’s figures or the day after. Google still held the earlier feed. | Prices load at night just before the feed is built. Stock changes by day are picked up by automatic item updates. |
| 2413 | Calder Ridge Numbered Calf Ear Tags, 1-25 | Mismatched product price | 31.44 USD | 32.75 USD | 2026-04-08 | Last seen on the day Floyd typed the week’s figures or the day after. Google still held the earlier feed. | Prices load at night just before the feed is built. Stock changes by day are picked up by automatic item updates. |
| 2452 | Calder Ridge Hook-and-Loop Leg Bands, Green, 10-Pack | Mismatched product price | 12.10 USD | 12.60 USD | 2026-04-08 | Last seen on the day Floyd typed the week’s figures or the day after. Google still held the earlier feed. | Prices load at night just before the feed is built. Stock changes by day are picked up by automatic item updates. |
| 2470 | Calder Ridge Tail Paint Sticks, Orange, Box of 12 | Mismatched product price | 25.90 USD | 24.90 USD | 2026-04-08 | Last seen on the day Floyd typed the week’s figures or the day after. Google still held the earlier feed. | Prices load at night just before the feed is built. Stock changes by day are picked up by automatic item updates. |
| 2474 | Calder Ridge Tail Paint Sticks, Green, Box of 12 | Mismatched product price | 23.90 USD | 24.90 USD | 2026-04-07 | Last seen on the day Floyd typed the week’s figures or the day after. Google still held the earlier feed. | Prices load at night just before the feed is built. Stock changes by day are picked up by automatic item updates. |
| 2081 | Calder Ridge Calf Bottle with Nipple, 3 qt | Mismatched product availability | out\_of\_stock | in\_stock | 2026-04-07 | Last seen on the day Floyd typed the week’s figures or the day after. Google still held the earlier feed. | Prices load at night just before the feed is built. Stock changes by day are picked up by automatic item updates. |
| 2103 | Calder Ridge Snap-On Calf Nipple, Black | Mismatched product availability | out\_of\_stock | in\_stock | 2026-04-08 | Last seen on the day Floyd typed the week’s figures or the day after. Google still held the earlier feed. | Prices load at night just before the feed is built. Stock changes by day are picked up by automatic item updates. |
| 2244 | Brightwater Long-Handle Bulk Tank Brush, 60 in | Mismatched product availability | out\_of\_stock | in\_stock | 2026-04-07 | Last seen on the day Floyd typed the week’s figures or the day after. Google still held the earlier feed. | Prices load at night just before the feed is built. Stock changes by day are picked up by automatic item updates. |
| 2330 | Trimline Hoof Nipper, 14 in | Mismatched product availability | out\_of\_stock | in\_stock | 2026-04-07 | Last seen on the day Floyd typed the week’s figures or the day after. Google still held the earlier feed. | Prices load at night just before the feed is built. Stock changes by day are picked up by automatic item updates. |
| 2358 | Trimline Wood Hoof Blocks, 10-Pack | Mismatched product availability | out\_of\_stock | in\_stock | 2026-04-08 | Last seen on the day Floyd typed the week’s figures or the day after. Google still held the earlier feed. | Prices load at night just before the feed is built. Stock changes by day are picked up by automatic item updates. |
| 2440 | Calder Ridge Hook-and-Loop Leg Bands, Red, 10-Pack | Mismatched product availability | out\_of\_stock | in\_stock | 2026-04-07 | Last seen on the day Floyd typed the week’s figures or the day after. Google still held the earlier feed. | Prices load at night just before the feed is built. Stock changes by day are picked up by automatic item updates. |
| 2528 | Pasturelle Mastitis Test Paddle, 4-Cup | Mismatched product availability | out\_of\_stock | in\_stock | 2026-04-07 | Last seen on the day Floyd typed the week’s figures or the day after. Google still held the earlier feed. | Prices load at night just before the feed is built. Stock changes by day are picked up by automatic item updates. |
| 2575 | Cascade Clean Chlorinated Alkaline Pipeline Cleaner, 5 gal | Missing shipping information |   |   | 2026-04-12 | Pickup only: no shipping rate exists for it. | Taken out of the feed. Not to be advertised, by decision of April 9. |
| 2582 | Cascade Clean Chlorinated Alkaline Pipeline Cleaner, 15 gal | Missing shipping information |   |   | 2026-04-12 | Pickup only: no shipping rate exists for it. | Taken out of the feed. Not to be advertised, by decision of April 9. |
| 2590 | Cascade Clean Acid Rinse, 5 gal | Missing shipping information |   |   | 2026-04-12 | Pickup only: no shipping rate exists for it. | Taken out of the feed. Not to be advertised, by decision of April 9. |
| 2597 | Cascade Clean Acid Rinse, 15 gal | Missing shipping information |   |   | 2026-04-12 | Pickup only: no shipping rate exists for it. | Taken out of the feed. Not to be advertised, by decision of April 9. |
| 2605 | Cascade Clean 12.5% Chlorine Sanitizer, 5 gal | Missing shipping information |   |   | 2026-04-12 | Pickup only: no shipping rate exists for it. | Taken out of the feed. Not to be advertised, by decision of April 9. |
| 2616 | Cascade Clean Peracetic Acid Sanitizer, 5 gal | Missing shipping information |   |   | 2026-04-12 | Pickup only: no shipping rate exists for it. | Taken out of the feed. Not to be advertised, by decision of April 9. |
| 2625 | Cascade Clean Milkstone Remover, 1 gal | Missing shipping information |   |   | 2026-04-12 | Pickup only: no shipping rate exists for it. | Taken out of the feed. Not to be advertised, by decision of April 9. |
| 2629 | Cascade Clean Chlorinated Alkaline Powder, 50 lb | Missing shipping information |   |   | 2026-04-12 | Pickup only: no shipping rate exists for it. | Taken out of the feed. Not to be advertised, by decision of April 9. |
| 2740 | Norden Parlor Control Panel, 8-Stall | Missing product price |   |   | 2026-04-12 | Sold by quotation: Sage price is zero. | Taken out of the feed. Google does not accept a listing without a price. |
| 2744 | Refurbished 600 gal Bulk Milk Tank | Missing product price |   |   | 2026-04-12 | Sold by quotation: Sage price is zero. | Taken out of the feed. Google does not accept a listing without a price. |
| 2754 | Norden Automatic Take-Off Retrofit, per Stall | Missing product price |   |   | 2026-04-12 | Sold by quotation: Sage price is zero. | Taken out of the feed. Google does not accept a listing without a price. |
| Missing GTIN, 145 listings |   |   |   |   |   |   |   |
| 118 | get a GTIN from the first load (104 singles with their own UPC, 14 cases with the unit UPC and a multipack count) |   |   |   |   |   |   |
| 7 | leave the feed (5 inactive, 2 duplicates) |   |   |   |   |   |   |
| 15 | have no UPC in Sage; brand and part number are sent, but Google may go on showing the notice |   |   |   |   |   |   |
| 5 | have a UPC in Sage that fails its check digit; the notice clears when Dennis corrects it |   |   |   |   |   |   |

## website\_sage\_interface\_specification.docx

[Open the file](output/website_sage_interface_specification.docx) · Word document, 172 KB

Rock Creek Milker Supply, Inc. \| April 17, 2026 \| For approval by Theresa Richardson  
Prepared by Samir Ortiz, Search Marketing. Goes with the workbook website_sage_field_map_and_products.xlsx

#### 1. Recommendation

**Approve the custom script quoted by Chidi Clark.** It costs **\$7,200 in the first twelve months and \$2,280 a year after that**, including Sanjay Hunter’s time in Sage. Both are within the limits of \$9,000 and \$3,600. It is the only one of the quoted methods that meets every requirement from the April 9 meeting and both cost limits. It can be live on Monday, May 18.

Once it is live, stock on the website is never more than about 17 minutes old during the hours Raul set, and prices entered by 5:00 PM are on the website and with Google before 6:00 AM. All 32 listings that Google is refusing are dealt with: 21 because the figures will agree, and 11 because they should not be advertised at all (eight pickup-only cleaners and three items sold by quotation).

#### 2. The methods compared

##### Cost

|                                  | **Northgate Standard** | **Northgate Professional** | **Visual Integrator export** | **Custom script** |
|----------------------------------|------------------------|----------------------------|------------------------------|-------------------|
| One-time work                    | \$2,900                | \$2,900                    | \$3,350                      | \$4,180           |
| Sanjay Hunter, at \$185 an hour  | \$555 (3 hours)        | \$555 (3 hours)            | in the line above            | \$740 (4 hours)   |
| Subscription, license or support | \$3,348                | \$5,868                    | \$299                        | \$2,280           |
| **First twelve months**          | **\$6,803**            | **\$9,323**                | **\$3,649**                  | **\$7,200**       |
| **Each year after**              | **\$3,348**            | **\$5,868**                | **\$1,039**                  | **\$2,280**       |
| Within \$9,000 and \$3,600?      | Yes                    | **No, neither**            | Yes                          | Yes               |

Each first-year figure counts a full twelve months of subscription or support. Only Mr. Clark’s estimate includes the changes to the Google feed; with either of the others they would cost about \$285 more (3 hours at \$95).

##### Requirements

| **Requirement**                                                           | **Northgate Standard**             | **Northgate Professional** | **Visual Integrator export**                                          | **Custom script**                  |
|---------------------------------------------------------------------------|------------------------------------|----------------------------|-----------------------------------------------------------------------|------------------------------------|
| Stock no more than 30 minutes old, 7:00 AM to 6:00 PM, Monday to Saturday | Yes                                | Yes                        | **No.** Needs a free seat each run; all 14 are in use most of the day | Yes                                |
| No extra user seat in working hours                                       | Yes                                | Yes                        | **No**                                                                | Yes                                |
| Single and case listings from one Sage item                               | **No.** One listing per item       | Yes                        | Yes, from a list                                                      | Yes                                |
| Case price less 5 percent                                                 | **No**                             | Yes                        | Yes                                                                   | Yes                                |
| Pages show new figures at once, not after the 10-hour page cache          | Yes                                | Yes                        | **Doubtful.** The cache is not cleared by the CSV importer            | Yes                                |
| Brand, part number, UPC, chemical and drop-ship fields                    | **No.** 3 custom fields; we need 5 | Yes                        | Yes                                                                   | Yes                                |
| New items arrive as drafts                                                | Not stated                         | Not stated                 | Not quoted                                                            | Yes                                |
| Nothing inbound through the firewall                                      | Yes                                | Yes                        | Yes                                                                   | Yes                                |
| Failure emails                                                            | Yes                                | Yes                        | Not quoted                                                            | Yes                                |
| Room for web orders into Sage later                                       | Yes, included                      | Yes, included              | Yes, separate estimate                                                | Yes, separate estimate             |
| Live by May 18                                                            | About 4 weeks                      | About 4 weeks              | Two weeks from April 27                                               | Two and a half weeks from April 27 |

- **Northgate Standard** cannot serve our 14 case listings, because it allows one listing for each Sage item and has no price formulas.

- **Northgate Professional** does what we need but is \$323 over the first-year limit and \$2,268 a year over the limit after that.

- **The Visual Integrator export** is the cheapest, but it would miss most of its runs from 8:00 AM to 5:30 PM, which is when stock moves.

- **The custom script** depends on one developer. To limit that, the code and setup notes are kept in a repository that belongs to Rock Creek, and the rules are written out in this document. The yearly limit leaves \$1,320 for extra hours.

#### 3. How the connection works

(picture)

Sage is the source for price and stock. A script on RCM-SAGE01 reads Sage, works out what each listing should show, compares that with the website and sends only what differs. The website then supplies Google through the existing feed. Sage is never written to. The workbook’s Field map sheet lists every field; this document gives the rules.

##### Timetable (Mountain Time)

| **When**                                                 | **What runs**                                                                       | **Why then**                                                                                                                                               |
|----------------------------------------------------------|-------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Every 15 minutes, 6:45 AM to 6:00 PM, Monday to Saturday | **Stock run:** quantities, stock status, and stopping the sale of inactive items    | One missed run still leaves stock inside the 30 minutes                                                                                                    |
| 2:15 AM every day. If it fails, again at 2:35 and 2:55   | **Nightly run:** everything, including prices, promotions, Google values and drafts | After the nightly backup (11:00 PM to 12:30 AM) and Sunday maintenance (to 2:00 AM), and after midnight, so that promotions start and end on the right day |
| 3:30 AM every day                                        | Cart Feed Composer builds the feed (now 2:00 AM)                                    | After the last retry                                                                                                                                       |
| 4:00 AM every day                                        | Merchant Center fetches the feed (now 3:00 AM)                                      | Leaves two hours before 6:00 AM                                                                                                                            |

**Prices change only in the nightly run.** A price changed on the page during the day would disagree with Google until the next fetch, which is what happens now when prices are typed in on Tuesday mornings. Dennis can start the nightly run by hand, outside the backup hours, if a wrong price must be corrected at once.

#### 4. Which listing belongs to which Sage item

The website SKU is not used to find the Sage item, because 32 of the 163 SKUs that should be item codes are not. Each product carries two custom fields instead:

- **rcm_sage_item:** the Sage item code as text, with its leading zeros. For the three web-only listings it holds NONE.

- **rcm_units:** how many Sage standard units the listing contains. 1 for a single, the case pack for a case.

Chidi loads both fields once from the Products sheet (columns A, E and H), using the WooCommerce product ID. After that Floyd keeps them on the product page. SKUs, product IDs and web addresses do not change.

- A listing with **no map** is not touched, and Floyd is emailed.

- A listing marked **NONE** is never touched. These are the gift certificate, the May school and the starter bundle.

- If **two listings have the same item and units**, both receive the same price and quantity. The main one is the listing whose SKU equals the Sage item code or, failing that, the one with the lower product ID. The other gets no GTIN, is kept out of the Google feed, and is reported to Floyd. There are two such pairs today.

- If rcm_units on a case differs from **SalesUMConvFctr** in Sage, the listing is left as it is and Floyd and Dennis are emailed.

#### 5. Rules for price, promotion and stock

##### Which rule applies

Take the first line that is true. “Today” is the number of listings as of April 13.

| **Condition in Sage**                                       | **Today** | **Price on website**                          | **Quantity and stock status**  | **Google feed**                                                            |
|-------------------------------------------------------------|-----------|-----------------------------------------------|--------------------------------|----------------------------------------------------------------------------|
| Map says NONE                                               | 3         | Not touched                                   | Not touched                    | As now                                                                     |
| InactiveItem = Y, or InternetEnabled = N, or item not found | 5         | From Sage; left as it is if not found         | 0, out of stock. Page stays up | Left out                                                                   |
| StandardUnitPrice = 0 (sold by quotation)                   | 3         | Empty, so it cannot be bought. **Never 0.00** | In stock, quantity not tracked | Left out                                                                   |
| UDF_DROPSHIP = Y                                            | 8         | From Sage                                     | In stock, quantity not tracked | Sent, handling 7 to 10 business days                                       |
| All others (stocked)                                        | 147       | From Sage                                     | By the stock rule below        | Sent, unless UDF_HAZMAT = Y (8 listings) or second of a duplicate pair (2) |

##### Price

- **Single:** StandardUnitPrice.

- **Case:** StandardUnitPrice × rcm_units × 0.95, rounded half up to the cent. Use decimal arithmetic. HW-OB-100 by the case is 11.35 × 10 × 0.95 = 107.825, which must come out as 107.83; ordinary floating-point rounding gives 107.82.

- Only the counter list price is read. The Sage login has no access to IM_PriceCode, so route and customer prices cannot reach the website.

##### Promotion

- Applies when SaleMethod is P and today is from SaleStartingDate through SaleEndingDate, both days included. Singles only. On any other day the sale price and its dates are emptied, so an old promotion left in Sage has no effect.

- Send the sale price with a start time of 00:00:00 and an end time of 23:59:59. Do not load a promotion before its first day.

- **On the first day of a promotion and on the day after its last day, the nightly run must save the product even if nothing differs.** WooCommerce ends a sale by itself at midnight, but only a save clears the page from the cache. Without this the old price can stay on the page for up to 10 hours.

- A promotion therefore appears at about 2:15 AM on its first day.

##### Stock

> Units available = QuantityOnHand − QuantityOnSalesOrder − QuantityOnBackOrder − web orders not keyed − 2, and never below 0. All from IM_ItemWarehouse, **WarehouseCode 000 only**.

- **Single:** quantity = units available. **Case:** quantity = units available ÷ rcm_units, rounded down. The 2 units are taken once per Sage item.

- **Web orders not keyed** are the orders with status Processing. For each Sage item, add up quantity × rcm_units over all its listings. Without this step, each run would put back on sale what had just been sold.

- Example: 004510 has 99 on hand and 6 on sales order. 99 − 6 − 0 − 0 − 2 = 91 singles, or 15 cases of 6.

- Back orders are off. WooCommerce must be set to show out-of-stock products, so that the page stays up and says so.

A single and its case draw on the same stock. If both are bought within the same 15 minutes, or the counter sells the last one, an order could still exceed stock. The next run corrects the figures.

**Floyd:** set each order to Keyed straight after entering it in Sage, never before. Between the two steps the order is counted twice, which is safe. The other way round it is not counted at all.

#### 6. What each run does

1\. Take the run lock. If another run is still going, stop. Do not start between 10:55 PM and 12:30 AM, or before 2:00 AM on Sunday.

2\. Read all products from the website, published and draft, with their map fields (GET products, 100 per page).

3\. Read the Processing orders. **This must come before Sage is read**, so that an order keyed in between is counted twice rather than missed.

4\. Read CI_Item and IM_ItemWarehouse (warehouse 000) through ODBC.

5\. Make the safety checks in section 9. If one fails, send nothing and email.

6\. Work out the values by the rules in sections 5 and 7.

7\. Read the Processing orders again. Add any that are new and work out those items again.

8\. Compare with the website. Send only the differences, at most 100 products per batch call, always through the REST API because that clears the page cache. Check the result of every product in the reply; a batch can succeed while one product in it fails.

9\. Write the log and report success to the website (section 9).

A stock run sends only quantity, stock tracking and stock status. An item made inactive stops selling at the next stock run. An item made active again returns with the nightly run, when its price is loaded too.

#### 7. From the website to Google

Keep Cart Feed Composer, the single XML file, the scheduled fetch and the **id attribute (WooCommerce product ID)**. Changing the id would lose the ad history. Make these changes:

| **Google attribute or setting**      | **Filled from**                    | **Rule**                                                                                                                                                                      |
|--------------------------------------|------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| gtin                                 | rcm_gtin                           | Single: UDF_UPC padded with zeros to 12 digits. Not sent if the check digit is wrong. Case: see below                                                                         |
| mpn                                  | rcm_mpn                            | UDF_MFG_PART                                                                                                                                                                  |
| identifier_exists                    | rcm_identifier_exists              | “no” only when Sage has neither UPC nor part number, which today means Rock Creek own label. A branded item with no UPC is sent with brand and mpn and without this attribute |
| multipack                            | rcm_multipack                      | Units in the case, for cases only                                                                                                                                             |
| sale_price_effective_date            | rcm_sale_dates                     | First day 00:00 to last day 23:59, with the Mountain Time offset                                                                                                              |
| min_handling_time, max_handling_time | rcm_handling_min, rcm_handling_max | 7 and 10 for drop-ship; otherwise not sent                                                                                                                                    |
| Products left out                    | rcm_google                         | New exclusion when the value is “no”. Keep the exclusion of Gift Certificates & Events                                                                                        |
| Automatic item updates               | Merchant Center                    | Turn on for price and availability. Google then corrects itself from the page when stock changes during the day                                                               |

All other attributes stay as they are. An attribute whose field is empty must be left out of the XML, not sent empty.

**GTIN on the product page.** The nightly run also writes the GTIN to WooCommerce’s own GTIN field on singles, from which the theme fills the page markup. WooCommerce accepts a GTIN only once, so it is not written to a case or to the second of a duplicate pair.

**Cases.** We hold no separate codes for cases, so a case is sent with the GTIN of the single and a multipack count. Google intends multipack for packs a merchant makes up. If a sealed case carries its own barcode, Floyd types that code into the GTIN field of the case listing; the script then sends that code and no multipack count. The script never writes to this field on a case.

**Result.** After the first load 146 listings are in the feed. Of the 145 listings Google shows less often for a missing GTIN, 118 get one and 7 leave the feed. The remaining 20 are for Dennis to look up: 15 have no UPC in Sage, and 5 have a UPC with a typing error.

#### 8. New, inactive and changed items

- **New item.** When an active item has InternetEnabled = Y and no listing, the nightly run makes one unpublished draft with the Sage description as a placeholder title, plus SKU, price, quantity, weight, GTIN, shipping class and map. The script records that it did so and does not make another if Floyd deletes it. The first load will make nine, listed in the workbook.

- **New case.** The new Sage field UDF_WEB_CASE says whether the item is also sold by the case on the website. If it is Y, a second draft is made for the case. Set it to Y at the start for the 14 items that have a case listing.

- **Inactive item.** The script stops the sale and leaves the page published. I will decide about the page: if there is a like-for-like replacement, a 301 redirect to it; otherwise the page stays, marked “No longer sold”, with a link to its category. None of the five inactive items today has a like-for-like replacement in the extract.

- **Never written on an existing listing:** title, descriptions, photos, categories, web address, SEO fields, SKU, shipping class and page status. If UDF_HAZMAT is Y and the shipping class is not pickup-only, Floyd is emailed.

- **Weight** is written when Sage has one. If it is blank, the weight on the website is kept.

#### 9. Failures and safety checks

| **Event**                                                                                                      | **What the script does**                                     | **Who is emailed**                                                    |
|----------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------|-----------------------------------------------------------------------|
| Sage cannot be read, or login fails                                                                            | Sends nothing. Next run tries again                          | Dennis                                                                |
| Sage returns fewer than 90 percent of the items in the last good run                                           | Sends nothing                                                | Dennis                                                                |
| Website cannot be reached or refuses the key                                                                   | Three tries, then stops                                      | Floyd                                                                 |
| One product is refused                                                                                         | Sends the rest                                               | Floyd                                                                 |
| More than 25 prices would change by over 15 percent, or more than 30 listings would go out of stock in one run | Sends nothing until Dennis or Floyd releases it by a command | Dennis and Floyd                                                      |
| One price would change by over 50 percent                                                                      | Holds that listing                                           | Floyd                                                                 |
| Listing with no map, duplicate, wrong case pack, bad UPC                                                       | Follows its rule                                             | Floyd, or Dennis for Sage data. One list a day, after the nightly run |
| No successful run for 35 minutes in stock hours, or no nightly run by 3:15 AM                                  | Found by the website, not by the script                      | Dennis and Floyd                                                      |

- The same failure is emailed once, then every four hours until it clears, then once more when it has cleared.

- The last line matters most. If the server or the script stops, the script cannot send an email. Each good run therefore writes its time to the website, and a small WP-Cron task there raises the alarm when that time is too old.

- The firewall allows outbound HTTPS and SFTP only, so the script cannot use ordinary SMTP mail. It must send through our mail provider’s HTTPS interface (see section 13).

- The limits are in a settings file, with the 5 percent, the 2 units and the run times. They are my proposals and are switched off for the first load. The log is kept for 90 days.

#### 10. What each person sets up

[TABLE]

The script must be able to read Monday’s extract files in place of ODBC, take a run date, and run without sending (report only). The tests depend on this.

Fields to read. The WHERE clause is the Twin Falls rule:

> SELECT ItemCode, ItemCodeDesc, ItemType, InactiveItem, InternetEnabled, SalesUMConvFctr, StandardUnitPrice, SaleMethod, SalesPromotionPrice, SaleStartingDate, SaleEndingDate, ShipWeight, UDF_BRAND, UDF_MFG_PART, UDF_UPC, UDF_HAZMAT, UDF_DROPSHIP, UDF_WEB_CASE FROM CI_Item
>
> SELECT ItemCode, QuantityOnHand, QuantityOnSalesOrder, QuantityOnBackOrder FROM IM_ItemWarehouse WHERE WarehouseCode = '000'

#### 11. Dates

| **Date**                     | **Step**                                                                                                                                                                                                                                                                                                       | **Who**             |
|------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|
| Mon, April 20                | Approval signed; both estimates accepted                                                                                                                                                                                                                                                                       | Theresa, Glenda     |
| By Fri, April 24             | Service account, website key and mail provider ready. Leave pickup-only products (by shipping class) and the three quotation items (custom field rcm_google set to no by hand) out of the feed now, and turn on automatic item updates. This should clear 11 of the 32 refusals before the connection is built | Dennis, Floyd       |
| Mon, April 27                | Build starts, on the staging site                                                                                                                                                                                                                                                                              | Chidi               |
| Wed, April 29, after 5:30 PM | ODBC login and new Sage field. UDF_WEB_CASE set to Y on the 14 case items (filter Listing on the Products sheet)                                                                                                                                                                                               | Sanjay, Dennis      |
| Fri, May 8                   | Marked lines in the workbook settled                                                                                                                                                                                                                                                                           | Floyd, Dennis       |
| Wed, May 13                  | Build finished on staging                                                                                                                                                                                                                                                                                      | Chidi               |
| Thu, May 14                  | Acceptance tests                                                                                                                                                                                                                                                                                               | Samir, Floyd, Chidi |
| Fri, May 15                  | Report-only run against live Sage and the live website; differences checked                                                                                                                                                                                                                                    | Samir, Floyd        |
| Sat, May 16, after 6:00 PM   | Map loaded from the Products sheet, then the first load, watched. Feed times changed                                                                                                                                                                                                                           | Chidi, Floyd        |
| **Mon, May 18**              | **Live.** Stock runs begin at 6:45 AM. Weekly typing stops                                                                                                                                                                                                                                                     | All                 |

Until then, Floyd goes on typing on Tuesdays, but from Twin Falls only and less orders and the 2 units kept back. A manual fetch in Merchant Center straight after typing will prevent most new refusals.

#### 12. Acceptance tests

| **No.** | **Test**                                                                                                              | **Passes when**                                                                                            |
|---------|-----------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------|
| 1       | Run on the April 13 extracts with run date April 13, report only                                                      | All 163 mapped listings match the green columns of the Products sheet                                      |
| 2       | Same extracts, run dates April 25 and 26                                                                              | HW-N6-L is 12.50 on the 25th and back to 13.90 on the 26th. The case stays at 132.05 on both               |
| 3       | Same extracts, run dates April 30, May 1 and June 1                                                                   | CR-HUT-S is 428.00, then 389.00, then 428.00                                                               |
| 4       | Quotation item NE-PLC-8                                                                                               | Page has no price and no buy button; not in the feed                                                       |
| 5       | Paid test order on staging for one case of 004510                                                                     | Next run shows 6 fewer singles and one fewer case; still right after the order is keyed                    |
| 6       | Item set to inactive during the day                                                                                   | Out of stock within 17 minutes; page still opens                                                           |
| 7       | Price changed in Sage at 4:55 PM                                                                                      | Right on the page, in the page markup and in Merchant Center by 6:00 AM                                    |
| 8       | A promotion that starts, and one that ends, at midnight                                                               | A page opened the evening before shows the right price after the nightly run                               |
| 9       | New item approved, then its draft deleted                                                                             | One draft appears; it does not come back                                                                   |
| 10      | Task switched off for 40 minutes in stock hours; then the website key withdrawn                                       | Dennis and Floyd are emailed in the first case, Floyd in the second                                        |
| 11      | Run while all 14 seats are in use, and during the backup                                                              | First completes and takes no seat; second does not start                                                   |
| 12      | Titles, descriptions, photos, categories, web addresses, SEO fields and SKUs exported before and after the first load | No difference on any of the 166 listings                                                                   |
| 13      | First feed after the first load                                                                                       | 146 listings, ids unchanged, no refusals for price, availability or shipping after Google has processed it |

#### 13. Assumptions and points to confirm

| **Point**                                                | **Assumed here**                                                                                                                           | **Who confirms**                  |
|----------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------|
| Extra parts in the 44 hours                              | The alarm on the website and the stored Google values fit the estimate. If not, \$1,800 is left under the first-year limit, about 18 hours | Chidi, before April 27            |
| Sanjay’s 4 hours                                         | His note says what will be billed but is an allowance, not a fixed price                                                                   | Glenda                            |
| Mail provider                                            | It accepts mail over HTTPS. If not, Dennis must allow one outbound rule for SMTP                                                           | Dennis, by April 24               |
| Case barcodes                                            | None known. One carton of each of the 14 cases should be checked                                                                           | Floyd, by May 8                   |
| Google’s rules for gtin, multipack and identifier_exists | As I know them; not checked against Google’s current help pages while writing this                                                         | Samir, before the feed is changed |
| Order statuses                                           | Every paid order not yet in Sage has status Processing                                                                                     | Floyd                             |
| InternetEnabled changed to N                             | Means stop selling, the same as inactive                                                                                                   | Floyd                             |
| Duplicate listings                                       | 2330 and 1172 are kept, 1042 and 1053 retired, unless the ad history says otherwise                                                        | Samir, by May 8                   |

##### Web orders in 2027

The method allows for it. Every listing will carry its Sage item code and unit count, which is what an order import needs. The Sage side would be a Visual Integrator import. It takes a user seat while it runs, so it would have to run outside working hours or with a seat set aside. It is not in the cost above and needs its own estimate.

#### Approval

I approve the custom script as the method, at \$7,200 in the first twelve months and \$2,280 a year after that, to be built as set out here and live by May 18, 2026.

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_  
Theresa Richardson, General Manager Date
